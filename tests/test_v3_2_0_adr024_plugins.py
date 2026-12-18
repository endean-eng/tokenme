from __future__ import annotations

import builtins
import contextlib
import io
import json
import os
import shutil
import subprocess
import sys
import time
import unittest
from pathlib import Path
from typing import Any, List, Optional, Tuple
from unittest import mock

try:
    from tests.harness import TokenmeTestCase, load_tokenme_sync_module
except ImportError:
    from harness import TokenmeTestCase, load_tokenme_sync_module


ts = load_tokenme_sync_module()
REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPT_PATH = REPO_ROOT / "tokenme-sync.py"


class _FakeTTYStream(io.StringIO):
    def isatty(self) -> bool:
        return True


class TokenmeSyncV320ADR024PluginsTestSuite(TokenmeTestCase):
    ts_mod = ts
    tmp_prefix = "tokenme_test_v320_adr024_"

    def _extract_state_root(self, tokenme_text: str) -> str:
        m = ts.STATE_ROOT_PATTERN.search(tokenme_text)
        self.assertIsNotNone(m)
        assert m is not None
        return m.group(2)

    def _extract_files_section(self, tokenme_text: str) -> str:
        self.assertIn("# === [FILES] ===", tokenme_text)
        return tokenme_text.split("# === [FILES] ===", 1)[1].split("# === [", 1)[0]

    def _extract_quarantine_section(self, tokenme_text: str) -> str:
        self.assertIn("# === [QUARANTINE] ===", tokenme_text)
        return tokenme_text.split("# === [QUARANTINE] ===", 1)[1].split("# === [", 1)[0]

    def _write_plugin(self, repo: Path, rel_name: str, raw: bytes) -> Path:
        plug_path = repo / ".tokenme" / "plugins" / rel_name
        plug_path.parent.mkdir(parents=True, exist_ok=True)
        plug_path.write_bytes(raw)
        return plug_path

    def _run_tty_trust(
        self,
        repo: Path,
        response_code: str,
        challenge_chars: Optional[List[str]] = None,
    ) -> Tuple[int, str, str]:
        """Run `--trust-plugins` directly via ts.main() under a simulated controlling TTY."""
        chars = challenge_chars if challenge_chars is not None else ["A", "B", "C", "D"]
        real_open = builtins.open

        def _tty_open(file: Any, *args: Any, **kwargs: Any) -> Any:
            # Why: Intercept only CONIN$ and /dev/tty so load_repo_config() can still read .tokenme/config.json and plugins.
            if file in ("CONIN$", "/dev/tty"):
                return io.StringIO(response_code + "\n")
            return real_open(file, *args, **kwargs)

        out_buf = _FakeTTYStream()
        err_buf = io.StringIO()
        with contextlib.ExitStack() as stack:
            stack.enter_context(mock.patch.object(ts.sys, "stdin", _FakeTTYStream("")))
            stack.enter_context(mock.patch.object(ts.sys, "stdout", out_buf))
            stack.enter_context(mock.patch.object(ts.sys, "stderr", err_buf))
            stack.enter_context(mock.patch.object(ts.secrets, "choice", side_effect=list(chars)))
            stack.enter_context(mock.patch("builtins.open", side_effect=_tty_open))
            # Why: Invoke ts.main() directly instead of _run_cli() because _run_cli() wraps sys.stdout in non-TTY StringIO.
            rc = ts.main([str(repo), "--trust-plugins"])
        return rc, out_buf.getvalue(), err_buf.getvalue()

    def test_01_config_v2_plugins_schema_dump_parity_and_path_jail(self) -> None:
        self.assertEqual(ts.VERSION, "3.2.0")
        self.assertEqual(ts.PLUGIN_API_VERSION, 1)

        empty_dir = self.tmp_dir / "dump_dir"
        empty_dir.mkdir()
        rc_dump, out_dump, err_dump = self._run_cli([str(empty_dir), "--dump-config"])
        self.assertEqual(rc_dump, 0, msg=err_dump)
        self.assertIn('"plugins"', out_dump)

        repo_plain = self.tmp_dir / "t1_plain"
        repo_cfg = self.tmp_dir / "t1_cfg"
        for repo in (repo_plain, repo_cfg):
            repo.mkdir()
            (repo / "app.py").write_bytes(b"def compute(x: int) -> int:\n    return x + 1\n")

        self._write_config(repo_cfg, out_dump.encode("utf-8"))
        loaded = ts.load_repo_config(repo_cfg)
        self.assertTrue(loaded.config_present)
        self.assertEqual(loaded.delta_cfg, {})
        self.assertIsNone(loaded.config_delta_bytes)
        self.assertEqual(loaded.plugin_digests, ())
        self.assertIsNone(loaded.plugin_preimage_bytes)

        for repo in (repo_plain, repo_cfg):
            self.assertEqual(self._run_cli([str(repo), "--init"])[0], 0)
            self._hydrate_all_shards(repo)
            self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
            self.assertEqual(self._run_cli([str(repo), "--check"])[0], 0)

        plain_txt = (repo_plain / "TOKENME.txt").read_text(encoding="utf-8")
        cfg_txt = (repo_cfg / "TOKENME.txt").read_text(encoding="utf-8")
        self.assertEqual(self._extract_state_root(plain_txt), self._extract_state_root(cfg_txt))
        self.assertEqual(plain_txt, cfg_txt)

        bad_repo = self.tmp_dir / "t1_jail"
        bad_repo.mkdir()
        (bad_repo / "app.py").write_bytes(b"def f() -> int:\n    return 1\n")
        (self.tmp_dir / "outside.py").write_bytes(b"PLUGIN_API_VERSION = 1\n")
        (bad_repo / "tools").mkdir()
        (bad_repo / "tools" / "plug.py").write_bytes(b"PLUGIN_API_VERSION = 1\n")
        self._write_plugin(bad_repo, "__init__.py", b"PLUGIN_API_VERSION = 1\n")
        self._write_plugin(bad_repo, "lexer.txt", b"PLUGIN_API_VERSION = 1\n")
        self._write_plugin(bad_repo, "valid_plug.py", b"PLUGIN_API_VERSION = 1\n")
        self._write_plugin(bad_repo, "bom_plug.py", b"\xef\xbb\xbfPLUGIN_API_VERSION = 1\n")
        self._write_plugin(bad_repo, "bad_utf8.py", b"x = \x80\x81\n")

        invalid_plugin_configs = [
            {"config_version": 2, "plugins": {"symbol_extractors": {".gcode": "../outside.py"}}},
            {"config_version": 2, "plugins": {"symbol_extractors": {".gcode": "tools/plug.py"}}},
            {"config_version": 2, "plugins": {"symbol_extractors": {".gcode": ".tokenme/plugins/__init__.py"}}},
            {"config_version": 2, "plugins": {"symbol_extractors": {".gcode": ".tokenme/plugins/lexer.txt"}}},
            {"config_version": 2, "plugins": {"symbol_extractors": {".gcode": ".tokenme/plugins/missing.py"}}},
            {"config_version": 2, "plugins": {"symbol_extractors": {".py": ".tokenme/plugins/valid_plug.py"}}},
            {"config_version": 2, "plugins": {"symbol_extractors": {".pyi": ".tokenme/plugins/valid_plug.py"}}},
            {"config_version": 2, "plugins": {"symbol_extractors": {".gcode": ".tokenme/plugins/bom_plug.py"}}},
            {"config_version": 2, "plugins": {"symbol_extractors": {".gcode": ".tokenme/plugins/bad_utf8.py"}}},
            {"config_version": 2, "plugins": {"plugin_timeout_sec": 0}},
            {"config_version": 2, "plugins": {"plugin_timeout_sec": 121}},
            {"config_version": 2, "plugins": {"plugin_timeout_sec": True}},
        ]
        for cfg_obj in invalid_plugin_configs:
            self._write_config(bad_repo, json.dumps(cfg_obj).encode("utf-8"))
            rc, _, err = self._run_cli([str(bad_repo), "--init"])
            self.assertEqual(rc, 2, msg=f"Expected Exit 2 for {cfg_obj!r}, got {rc}: {err}")
            self.assertIn("[CONFIG ERROR]", err)

        sym_file_repo = self.tmp_dir / "t1_sym_file"
        sym_file_repo.mkdir()
        (sym_file_repo / "app.py").write_bytes(b"def f() -> int:\n    return 1\n")
        (sym_file_repo / ".tokenme" / "plugins").mkdir(parents=True)
        sym_plug = sym_file_repo / ".tokenme" / "plugins" / "link_plug.py"
        try:
            os.symlink(str(self.tmp_dir / "outside.py"), str(sym_plug))
        except (OSError, NotImplementedError):
            pass
        else:
            self._write_config(
                sym_file_repo,
                json.dumps(
                    {
                        "config_version": 2,
                        "plugins": {"symbol_extractors": {".gcode": ".tokenme/plugins/link_plug.py"}},
                    }
                ).encode("utf-8"),
            )
            rc_sf, _, err_sf = self._run_cli([str(sym_file_repo), "--init"])
            self.assertEqual(rc_sf, 2, msg=err_sf)
            self.assertIn("[CONFIG ERROR]", err_sf)

        sym_dir_repo = self.tmp_dir / "t1_sym_dir"
        sym_dir_repo.mkdir()
        (sym_dir_repo / "app.py").write_bytes(b"def f() -> int:\n    return 1\n")
        real_plug_dir = self.tmp_dir / "real_plug_dir"
        real_plug_dir.mkdir()
        (real_plug_dir / "ext_plug.py").write_bytes(b"PLUGIN_API_VERSION = 1\n")
        (sym_dir_repo / ".tokenme").mkdir(parents=True)
        try:
            os.symlink(
                str(real_plug_dir),
                str(sym_dir_repo / ".tokenme" / "plugins"),
                target_is_directory=True,
            )
        except (OSError, NotImplementedError):
            pass
        else:
            self._write_config(
                sym_dir_repo,
                json.dumps(
                    {
                        "config_version": 2,
                        "plugins": {"symbol_extractors": {".gcode": ".tokenme/plugins/ext_plug.py"}},
                    }
                ).encode("utf-8"),
            )
            rc_sd, _, err_sd = self._run_cli([str(sym_dir_repo), "--init"])
            self.assertEqual(rc_sd, 2, msg=err_sd)
            self.assertIn("[CONFIG ERROR]", err_sd)

    def test_02_untrusted_clone_zero_execution_guard(self) -> None:
        repo = self.tmp_dir / "t2_untrusted"
        repo.mkdir()
        (repo / "app.py").write_bytes(b"def run() -> int:\n    return 0\n")
        (repo / "part.gcode").write_bytes(b"G28 X0 Y0\nM30\n")
        evil_src = (
            "from pathlib import Path\n"
            "(Path(__file__).resolve().parents[2] / 'pwned.txt').write_text('ran', encoding='utf-8')\n"
            "PLUGIN_API_VERSION = 1\n"
            "def extract_symbols(rel_path, text):\n"
            "    return {'symbols': [], 'symbol_sigs': {}}\n"
        )
        self._write_plugin(repo, "evil_lexer.py", evil_src.encode("utf-8"))
        self._write_config(
            repo,
            json.dumps(
                {
                    "config_version": 2,
                    "plugins": {"symbol_extractors": {".gcode": ".tokenme/plugins/evil_lexer.py"}},
                }
            ).encode("utf-8"),
        )

        for flag in ("--check", "--triage", "--sync"):
            rc, _, err = self._run_cli([str(repo), flag])
            self.assertEqual(rc, 2, msg=f"Expected Exit 2 for {flag}, got {rc}: {err}")
            self.assertIn("[UNTRUSTED_PLUGIN_REQUIRED]", err)
            self.assertFalse((repo / "pwned.txt").exists(), msg=f"Plugin executed during {flag}")

    def test_03_trust_plugins_tty_csprng_worktree_invalidation_and_untrust(self) -> None:
        non_git = self.tmp_dir / "t3_nongit"
        non_git.mkdir()
        self._write_plugin(non_git, "gcode_lexer.py", b"PLUGIN_API_VERSION = 1\n")
        self._write_config(
            non_git,
            json.dumps(
                {
                    "config_version": 2,
                    "plugins": {"symbol_extractors": {".gcode": ".tokenme/plugins/gcode_lexer.py"}},
                }
            ).encode("utf-8"),
        )
        rc_ng, _, err_ng = self._run_cli([str(non_git), "--trust-plugins"])
        self.assertEqual(rc_ng, 2)
        self.assertIn("[PLUGIN TRUST REJECTED]", err_ng)

        if shutil.which("git") is None:
            self.skipTest("git executable required")

        repo = self.tmp_dir / "t3_git"
        repo.mkdir()
        self._init_git_repo(repo)
        (repo / "app.py").write_bytes(b"def main() -> int:\n    return 0\n")
        (repo / "part.gcode").write_bytes(b"G28 X0 Y0\nM30\n")
        lexer_src = (
            "PLUGIN_API_VERSION = 1\n"
            "def extract_symbols(rel_path, text):\n"
            "    return {\n"
            "        'symbols': [{'name': 'G28_HOME', 'kind': 'def', 'start_line': 1, 'end_line': 1, 'arity': 0}],\n"
            "        'symbol_sigs': {'G28_HOME': 'a1b2c3'},\n"
            "    }\n"
        )
        plug_path = self._write_plugin(repo, "gcode_lexer.py", lexer_src.encode("utf-8"))
        self._write_config(
            repo,
            json.dumps(
                {
                    "config_version": 2,
                    "plugins": {"symbol_extractors": {".gcode": ".tokenme/plugins/gcode_lexer.py"}},
                }
            ).encode("utf-8"),
        )

        proc = subprocess.run(
            [sys.executable, str(SCRIPT_PATH), str(repo), "--trust-plugins"],
            input="ABCD\n",
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(proc.returncode, 2)
        self.assertIn("[PLUGIN TRUST REJECTED]", proc.stderr)

        rc_bad, _, err_bad = self._run_tty_trust(repo, "WXYZ")
        self.assertEqual(rc_bad, 2)
        self.assertIn("[PLUGIN TRUST ABORTED]", err_bad)

        rc_ok, out_ok, err_ok = self._run_tty_trust(repo, "ABCD")
        self.assertEqual(rc_ok, 0, msg=err_ok)
        self.assertIn("[ABCD]", out_ok)
        self.assertIn("[OK]", out_ok)

        expected_key = ts._plugin_git_config_key(".tokenme/plugins/gcode_lexer.py")
        self.assertRegex(expected_key, r"^tokenme\.trustedPlugin\.p-[a-z0-9-]+$")
        cfg_list = self._git(
            repo, ["config", "--local", "--get-regexp", r"^tokenme\.trusted[Pp]lugin\."]
        ).stdout
        self.assertIn(expected_key.lower(), cfg_list.lower())

        rc_init, _, err_init = self._run_cli([str(repo), "--init"])
        self.assertEqual(rc_init, 0, msg=err_init)
        self._hydrate_all_shards(
            repo,
            topology_edge="app.py::main -> TOKENME.txt::[FILES] : Entrypoint",
        )
        rc_sync, _, err_sync = self._run_cli([str(repo), "--sync"])
        self.assertEqual(rc_sync, 0, msg=err_sync)
        self._git(repo, ["add", "-A"])
        self._git(repo, ["commit", "-m", "initial trusted plugin"])

        rc_chk, _, err_chk = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk, 0, msg=err_chk)

        wt_dir = self.tmp_dir / "t3_worktree"
        self._git(repo, ["worktree", "add", str(wt_dir), "-b", "wt-plugin-trust"])
        try:
            rc_wt_trust, _, err_wt_trust = self._run_tty_trust(wt_dir, "ABCD")
            self.assertEqual(rc_wt_trust, 0, msg=err_wt_trust)
            rc_wt_chk, _, err_wt_chk = self._run_cli([str(wt_dir), "--check"])
            self.assertEqual(rc_wt_chk, 0, msg=err_wt_chk)
        finally:
            self._git(repo, ["worktree", "remove", "--force", str(wt_dir)], check=False)

        plug_path.write_bytes(plug_path.read_bytes() + b"# 1-byte comment\n")
        rc_tamper_chk, _, err_tamper_chk = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_tamper_chk, 2)
        self.assertIn("[UNTRUSTED_PLUGIN_REQUIRED]", err_tamper_chk)

        rc_tamper_sync, _, err_tamper_sync = self._run_cli([str(repo), "--sync"])
        self.assertEqual(rc_tamper_sync, 2)
        self.assertIn("[UNTRUSTED_PLUGIN_REQUIRED]", err_tamper_sync)

        rc_retrust, _, err_retrust = self._run_tty_trust(repo, "ABCD")
        self.assertEqual(rc_retrust, 0, msg=err_retrust)

        rc_untrust, out_untrust, err_untrust = self._run_cli([str(repo), "--untrust-plugins"])
        self.assertEqual(rc_untrust, 0, msg=err_untrust)
        self.assertIn("[OK]", out_untrust)

        rc_revoked, _, err_revoked = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_revoked, 2)
        self.assertIn("[UNTRUSTED_PLUGIN_REQUIRED]", err_revoked)

    def test_04_class_a_symbol_extractor_topology_and_why_sidecar(self) -> None:
        repo = self.tmp_dir / "t4_class_a"
        repo.mkdir()
        (repo / "app.py").write_bytes(b"def main() -> int:\n    return 0\n")
        part_gcode = repo / "part.gcode"
        part_gcode.write_bytes(
            (
                "; SECTION: G28_HOME\n"
                "G28 X0 Y0\n"
                "; SECTION: M30_END\n"
                "M30\n"
            ).encode("utf-8")
        )
        (repo / "bad.gcode").write_bytes(b"INVALID_GCODE\nG0 X999\n")

        gcode_lexer = (
            "import hashlib\n"
            "PLUGIN_API_VERSION = 1\n"
            "def extract_symbols(rel_path, text):\n"
            "    if 'INVALID_GCODE' in text:\n"
            "        return {'quarantine_reason': 'MalformedGCodeHeader'}\n"
            "    lines = text.splitlines()\n"
            "    headers = []\n"
            "    for idx, ln in enumerate(lines, start=1):\n"
            "        if ln.startswith('; SECTION: '):\n"
            "            headers.append((ln.split('; SECTION: ', 1)[1].strip(), idx))\n"
            "    syms = []\n"
            "    sigs = {}\n"
            "    for i, (name, start) in enumerate(headers):\n"
            "        end = headers[i + 1][1] - 1 if i + 1 < len(headers) else len(lines)\n"
            "        body = '\\n'.join(lines[start - 1:end])\n"
            "        sig = hashlib.sha256(body.encode('utf-8')).hexdigest()[:6]\n"
            "        syms.append({'name': name, 'kind': 'def', 'start_line': start, 'end_line': end, 'arity': 0, 'struct_sig': sig})\n"
            "        sigs[name] = sig\n"
            "    return {'symbols': syms, 'symbol_sigs': sigs}\n"
        )
        self._write_plugin(repo, "gcode_lexer.py", gcode_lexer.encode("utf-8"))
        self._write_config(
            repo,
            json.dumps(
                {
                    "config_version": 2,
                    "plugins": {"symbol_extractors": {".gcode": ".tokenme/plugins/gcode_lexer.py"}},
                }
            ).encode("utf-8"),
        )

        rc_init, _, err_init = self._run_cli([str(repo), "--init", "--allow-plugins"])
        self.assertEqual(rc_init, 0, msg=err_init)
        self.assertFalse((repo / ".tokenme" / "plugins" / "__pycache__").exists())

        tok_init = (repo / "TOKENME.txt").read_text(encoding="utf-8")
        part_row = self._find_file_row(self._extract_files_section(tok_init), "part.gcode")
        self.assertIn("G28_HOME", part_row)
        self.assertIn("M30_END", part_row)
        self.assertEqual(
            self._find_file_row(self._extract_files_section(tok_init), "bad.gcode", required=False),
            "",
        )
        quarantine_sec = self._extract_quarantine_section(tok_init)
        self.assertIn("bad.gcode", quarantine_sec)
        self.assertIn("PluginQuarantine", quarantine_sec)
        self.assertIn("MalformedGCodeHeader", quarantine_sec)

        self._hydrate_all_shards(
            repo,
            topology_edge="part.gcode::G28_HOME -> TOKENME.txt::[FILES] : Homes machine axes",
        )
        (repo / "part.gcode.why.txt").write_bytes(
            (
                "# TOKENME WHY SIDECAR | TARGET: part.gcode\n"
                "| Anchor | Class | Constraint & Causal Rationale | Authority / Clear_Condition |\n"
                "| :--- | :--- | :--- | :--- |\n"
                "| `G28_HOME` | `INVARIANT` | Homing order prevents spindle collision with fixture. | Manufacturing Eng |\n"
            ).encode("utf-8")
        )

        rc_sync, _, err_sync = self._run_cli([str(repo), "--sync", "--allow-plugins"])
        self.assertEqual(rc_sync, 0, msg=err_sync)

        rc_tri, out_tri, err_tri = self._run_cli([str(repo), "--triage", "--allow-plugins"])
        self.assertEqual(rc_tri, 0, msg=err_tri)
        self.assertIn("STATE: CLEAN", out_tri)

        rc_chk, _, err_chk = self._run_cli([str(repo), "--check", "--allow-plugins"])
        self.assertEqual(rc_chk, 0, msg=err_chk)

        part_gcode.write_bytes(
            (
                "; SECTION: G28_HOME\n"
                "G28 X0 Y0 Z0\n"
                "; SECTION: M30_END\n"
                "M30\n"
            ).encode("utf-8")
        )
        rc_drift, _, err_drift = self._run_cli([str(repo), "--check", "--allow-plugins"])
        self.assertEqual(rc_drift, 2)
        self.assertIn("WHY_ANCHOR_DRIFT", err_drift)

    def test_05_class_b_sidecar_hydrator_bare_ci_check_asymmetry_and_tamper_gates(self) -> None:
        repo = self.tmp_dir / "t5_class_b"
        repo.mkdir()
        has_git = shutil.which("git") is not None
        if has_git:
            self._init_git_repo(repo)

        counter_path = self.tmp_dir / "t5_step_calls.log"
        (repo / "app.py").write_bytes(b"def main() -> int:\n    return 0\n")
        (repo / "housing.step").write_bytes(b"ISO-10303-21;\x00\x01\x02HEADER;ENDSEC;DATA;ENDSEC;\n")

        hydrator_src = (
            "from pathlib import Path\n"
            "PLUGIN_API_VERSION = 1\n"
            f"COUNTER = Path({str(counter_path)!r})\n"
            "def hydrate_sidecar(rel_path, asset_path, asset_meta):\n"
            "    print('debug stdout noise')\n"
            "    with COUNTER.open('a', encoding='utf-8') as f:\n"
            "        f.write(rel_path + '\\n')\n"
            "    return {\n"
            "        'asset_class': 'CAD_Assembly',\n"
            "        'visual_summary': 'Machined 6061-T6 aluminum housing assembly.',\n"
            "        'page_map': ['Part 1: Main housing shell'],\n"
            "        'key_specs': ['Material: 6061-T6', 'Mass: 420g'],\n"
            "    }\n"
        )
        plug_path = self._write_plugin(repo, "step_skim.py", hydrator_src.encode("utf-8"))
        self._write_config(
            repo,
            json.dumps(
                {
                    "config_version": 2,
                    "plugins": {"sidecar_hydrators": {".step": ".tokenme/plugins/step_skim.py"}},
                }
            ).encode("utf-8"),
        )

        rc_init, _, err_init = self._run_cli([str(repo), "--init", "--allow-plugins"])
        self.assertEqual(rc_init, 0, msg=err_init)
        self._hydrate_all_shards(
            repo,
            topology_edge="app.py::main -> TOKENME.txt::[FILES] : Entrypoint",
            hydrate_skim_sidecars=False,
        )
        rc_sync1, _, err_sync1 = self._run_cli([str(repo), "--sync", "--allow-plugins"])
        self.assertEqual(rc_sync1, 0, msg=err_sync1)

        tok_txt = (repo / "TOKENME.txt").read_text(encoding="utf-8")
        step_row = self._find_file_row(self._extract_files_section(tok_txt), "housing.step")
        self.assertIn("[COLD_PAYLOAD]", step_row)
        self.assertIn("CUSTOM_PAYLOAD", step_row)

        skim_path = repo / "housing.step.skim.txt"
        self.assertTrue(skim_path.is_file())
        skim_txt = skim_path.read_text(encoding="utf-8")
        self.assertIn("# STATUS: HYDRATED", skim_txt)
        self.assertNotIn("<PENDING:", skim_txt)
        self.assertIn("Machined 6061-T6 aluminum housing assembly.", skim_txt)
        self.assertEqual(len(counter_path.read_text(encoding="utf-8").splitlines()), 1)

        rc_sync2, _, err_sync2 = self._run_cli([str(repo), "--sync", "--allow-plugins"])
        self.assertEqual(rc_sync2, 0, msg=err_sync2)
        self.assertEqual(len(counter_path.read_text(encoding="utf-8").splitlines()), 1)

        if has_git:
            self._git(repo, ["add", ".tokenme/config.json"])
            rc_untracked, _, err_untracked = self._run_cli([str(repo), "--check"])
            self.assertEqual(rc_untracked, 1)
            self.assertIn("[FAIL: PLUGIN_UNTRACKED_OR_IGNORED]", err_untracked)

            self._git(repo, ["add", "-A"])
            self._git(repo, ["commit", "-m", "commit hydrated class b repo"])

            rc_untrust, _, err_untrust = self._run_cli([str(repo), "--untrust-plugins"])
            self.assertEqual(rc_untrust, 0, msg=err_untrust)

            rc_bare_chk, _, err_bare_chk = self._run_cli([str(repo), "--check"])
            self.assertEqual(rc_bare_chk, 0, msg=err_bare_chk)

            rc_staged_chk, _, err_staged_chk = self._run_cli([str(repo), "--check", "--staged"])
            self.assertEqual(rc_staged_chk, 0, msg=err_staged_chk)
            self.assertEqual(len(counter_path.read_text(encoding="utf-8").splitlines()), 1)

            plug_path.write_bytes(plug_path.read_bytes() + b"\n# tamper\n")
            rc_tri, out_tri, err_tri = self._run_cli([str(repo), "--triage"])
            self.assertEqual(rc_tri, 0, msg=err_tri)
            self.assertIn("PLUGIN_MODIFIED (ADVISORY)", out_tri)

            rc_tamper, _, err_tamper = self._run_cli([str(repo), "--check"])
            self.assertEqual(rc_tamper, 2)
            self.assertIn("Root STATE_ROOT mismatch", err_tamper)
            self.assertEqual(len(counter_path.read_text(encoding="utf-8").splitlines()), 1)

    def test_06_class_b_subprocess_timeout_and_missing_tool_fallback(self) -> None:
        repo_to = self.tmp_dir / "t6_timeout"
        repo_to.mkdir()
        (repo_to / "app.py").write_bytes(b"def main() -> int:\n    return 0\n")
        (repo_to / "housing.step").write_bytes(b"ISO-10303-21;\x00DATA;\n")
        slow_src = (
            "import time\n"
            "PLUGIN_API_VERSION = 1\n"
            "def hydrate_sidecar(rel_path, asset_path, asset_meta):\n"
            "    time.sleep(5)\n"
            "    return {'asset_class': 'CAD', 'visual_summary': 'never'}\n"
        )
        self._write_plugin(repo_to, "slow_skim.py", slow_src.encode("utf-8"))
        self._write_config(
            repo_to,
            json.dumps(
                {
                    "config_version": 2,
                    "plugins": {
                        "plugin_timeout_sec": 1,
                        "sidecar_hydrators": {".step": ".tokenme/plugins/slow_skim.py"},
                    },
                }
            ).encode("utf-8"),
        )

        t0 = time.monotonic()
        rc_to, _, err_to = self._run_cli([str(repo_to), "--init", "--allow-plugins"])
        elapsed = time.monotonic() - t0
        self.assertEqual(rc_to, 0, msg=err_to)
        self.assertLess(elapsed, 4.5)
        self.assertIn("[WARN: PLUGIN_HYDRATOR_FALLBACK]", err_to)
        skim_to = (repo_to / "housing.step.skim.txt").read_text(encoding="utf-8")
        self.assertIn("# STATUS: UNHYDRATED_STUB", skim_to)
        self.assertIn("<PENDING:", skim_to)

        repo_err = self.tmp_dir / "t6_missing_tool"
        repo_err.mkdir()
        (repo_err / "app.py").write_bytes(b"def main() -> int:\n    return 0\n")
        (repo_err / "part.step").write_bytes(b"ISO-10303-21;\x00PART;\n")
        err_src = (
            "PLUGIN_API_VERSION = 1\n"
            "def hydrate_sidecar(rel_path, asset_path, asset_meta):\n"
            "    raise FileNotFoundError('cad_cli not found')\n"
        )
        self._write_plugin(repo_err, "missing_tool_skim.py", err_src.encode("utf-8"))
        self._write_config(
            repo_err,
            json.dumps(
                {
                    "config_version": 2,
                    "plugins": {
                        "plugin_timeout_sec": 5,
                        "sidecar_hydrators": {".step": ".tokenme/plugins/missing_tool_skim.py"},
                    },
                }
            ).encode("utf-8"),
        )

        rc_err, _, err_out = self._run_cli([str(repo_err), "--init", "--allow-plugins"])
        self.assertEqual(rc_err, 0, msg=err_out)
        self.assertIn("[WARN: PLUGIN_HYDRATOR_FALLBACK]", err_out)
        self.assertIn("cad_cli not found", err_out)
        skim_err = (repo_err / "part.step.skim.txt").read_text(encoding="utf-8")
        self.assertIn("# STATUS: UNHYDRATED_STUB", skim_err)
        self.assertIn("<PENDING:", skim_err)


if __name__ == "__main__":
    unittest.main()

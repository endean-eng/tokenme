from __future__ import annotations

import builtins
import contextlib
import io
import json
import os
import re
import shutil
import unittest
from pathlib import Path
from typing import Any, List, Optional, Tuple
from unittest import mock

import tokenme
from tests.harness import TokenmeTestCase, hydrate_all_shards, load_tokenme_sync_module

REPO_ROOT = Path(__file__).resolve().parent.parent
ts = load_tokenme_sync_module(REPO_ROOT)


class _FakeTTYStream(io.StringIO):
    def isatty(self) -> bool:
        return True


class TokenmeSyncV330ADR025LocalOverlayTestSuite(TokenmeTestCase):
    ts_mod = ts
    tmp_prefix = "tokenme_test_v330_adr025_"

    def _require_git(self) -> None:
        if shutil.which("git") is None:
            self.skipTest("git executable is required for this test.")

    def _extract_state_root(self, text: str) -> str:
        m = ts.STATE_ROOT_PATTERN.search(text)
        self.assertIsNotNone(m, msg="Missing # STATE_ROOT header")
        assert m is not None
        return m.group(2)

    def _extract_local_state_root(self, text: str) -> str:
        m = ts.LOCAL_STATE_ROOT_PATTERN.search(text)
        self.assertIsNotNone(m, msg="Missing # LOCAL_STATE_ROOT header")
        assert m is not None
        return m.group(2)

    def _write_local_config(self, repo_dir: Path, raw: bytes) -> Path:
        cfg_dir = repo_dir / ".tokenme"
        cfg_dir.mkdir(parents=True, exist_ok=True)
        cfg_path = cfg_dir / "config.local.json"
        cfg_path.write_bytes(raw)
        return cfg_path

    def _hydrate_local_shards(
        self,
        root: Path,
        topology_edge: Optional[str] = None,
        role_text: str = "Private internal reference document.",
        hydrate_adr_touchpoints: bool = True,
    ) -> None:
        local_shards = [
            p
            for p in sorted(root.rglob("TOKENME.local*.txt"))
            if p.is_file() and not p.is_symlink()
        ]
        edge_line = (
            topology_edge
            if topology_edge is not None
            else "TOKENME.local.txt::[FILES] -> TOKENME.txt::[FILES] : Local overlay references public map"
        )
        hydrate_all_shards(
            ts,
            root,
            topology_edge=edge_line,
            role_text=role_text,
            hydrate_adr_touchpoints=hydrate_adr_touchpoints,
            hydrate_skim_sidecars=False,
            shards=local_shards,
            adr_touchpoint_text="TOKENME.local.txt",
            purpose_lines=(
                "SYSTEM: Local private overlay workspace index.",
                "BOUNDARY: Gitignored local notes and IDRs -> Local overlay manifest.",
                "RUNTIME: Python >= 3.9 Standard Library Only",
            ),
        )

    def _replace_row_role(self, manifest_path: Path, rel_path: str, new_role: str) -> None:
        text = manifest_path.read_text(encoding="utf-8")
        row = self._find_file_row(text, rel_path)
        cells = [c.strip() for c in row[1:-1].split("|")]
        cells[4] = new_role
        updated = "| " + " | ".join(cells[:5]) + " |"
        manifest_path.write_bytes(text.replace(row, updated, 1).encode("utf-8"))

    def _run_tty_override(
        self, repo: Path, targets: List[str], response_code: str = "ABCD"
    ) -> Tuple[int, str, str]:
        chars = list(response_code)
        real_open = builtins.open

        def _tty_open(file: Any, *args: Any, **kwargs: Any) -> Any:
            if file in ("CONIN$", "/dev/tty"):
                return io.StringIO(response_code + "\n")
            return real_open(file, *args, **kwargs)

        out_buf = _FakeTTYStream()
        err_buf = io.StringIO()
        with contextlib.ExitStack() as stack:
            stack.enter_context(mock.patch.object(ts.sys, "stdin", _FakeTTYStream("")))
            stack.enter_context(mock.patch.object(ts.sys, "stdout", out_buf))
            stack.enter_context(mock.patch.object(ts.sys, "stderr", err_buf))
            stack.enter_context(mock.patch.object(ts.secrets, "choice", side_effect=chars * max(1, len(targets))))
            stack.enter_context(mock.patch("builtins.open", side_effect=_tty_open))
            rc = ts.main([str(repo), "--override-budget", *targets])
        return rc, out_buf.getvalue(), err_buf.getvalue()

    def _seed_public_git_repo(self, repo: Path) -> None:
        repo.mkdir(parents=True, exist_ok=True)
        self._init_git_repo(repo)
        (repo / ".gitignore").write_bytes(b"*.pyc\n__pycache__/\n")
        (repo / "app.py").write_bytes(
            b"def compute(x: int) -> int:\n    return x + 1\n\ndef helper() -> str:\n    return 'ok'\n"
        )
        rc_init, _, err_init = self._run_cli([str(repo), "--init"])
        self.assertEqual(rc_init, 0, msg=err_init)
        self._hydrate_all_shards(
            repo,
            topology_edge="app.py::compute -> TOKENME.txt::[FILES] : Public compute entrypoint",
        )
        rc_sync, _, err_sync = self._run_cli([str(repo), "--sync"])
        self.assertEqual(rc_sync, 0, msg=err_sync)
        self._git(repo, ["add", "-A"])
        self._git(repo, ["commit", "-m", "init public"])

    def test_01_version_parity_agents_template_and_clean_public_baseline(self) -> None:
        pyproject_text = (REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8")
        m_ver = re.search(r'^version\s*=\s*"([^"]+)"', pyproject_text, re.MULTILINE)
        self.assertIsNotNone(m_ver)
        assert m_ver is not None
        self.assertEqual(m_ver.group(1), "3.3.1")
        self.assertEqual(ts.VERSION, "3.3.1")
        self.assertEqual(tokenme.VERSION, "3.3.1")
        self.assertEqual(ts.SPEC_VERSION, "3.0")

        self.assertIn("TOKENME.local.txt", ts.DEFAULT_AGENTS_MD_TEMPLATE)
        self.assertIn("TOKENME.local.decisions.txt", ts.DEFAULT_AGENTS_MD_TEMPLATE)
        self.assertIn(".tokenme/config.local.json", ts.DEFAULT_AGENTS_MD_TEMPLATE)
        self.assertNotIn("<!--", ts.DEFAULT_AGENTS_MD_TEMPLATE)

        repo = self.tmp_dir / "t1_clean_public"
        repo.mkdir()
        (repo / "app.py").write_bytes(b"def main() -> int:\n    return 0\n")
        rc_init, _, err_init = self._run_cli([str(repo), "--init"])
        self.assertEqual(rc_init, 0, msg=err_init)
        self._hydrate_all_shards(
            repo, topology_edge="app.py::main -> TOKENME.txt::[FILES] : Entrypoint"
        )
        rc_sync, _, err_sync = self._run_cli([str(repo), "--sync"])
        self.assertEqual(rc_sync, 0, msg=err_sync)
        rc_tri, out_tri, err_tri = self._run_cli([str(repo), "--triage"])
        self.assertEqual(rc_tri, 0, msg=err_tri)
        self.assertIn("STATE: CLEAN", out_tri)
        rc_chk, out_chk, err_chk = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk, 0, msg=err_chk)
        self.assertIn("CLEAN", out_chk)
        self.assertFalse((repo / "TOKENME.local.txt").exists())
        self.assertFalse((repo / ".tokenme" / "config.local.json").exists())

    def test_02_init_local_info_exclude_and_linked_worktree(self) -> None:
        self._require_git()
        repo = self.tmp_dir / "t2_main_repo"
        self._seed_public_git_repo(repo)
        gi_before = (repo / ".gitignore").read_bytes()
        pub_sr_before = self._extract_state_root((repo / "TOKENME.txt").read_text(encoding="utf-8"))

        rc1, out1, err1 = self._run_cli([str(repo), "--init-local"])
        self.assertEqual(rc1, 0, msg=err1)
        self.assertIn("LOCAL_STATE_ROOT:", out1)
        self.assertEqual((repo / ".gitignore").read_bytes(), gi_before)
        self.assertEqual(
            self._extract_state_root((repo / "TOKENME.txt").read_text(encoding="utf-8")),
            pub_sr_before,
        )

        excl_path = repo / ".git" / "info" / "exclude"
        self.assertTrue(excl_path.is_file())
        excl_text1 = excl_path.read_text(encoding="utf-8")
        self.assertIn("/.tokenme/config.local.json", excl_text1)
        self.assertIn("TOKENME.local*.txt", excl_text1)

        rc2, _, err2 = self._run_cli([str(repo), "--init-local"])
        self.assertEqual(rc2, 0, msg=err2)
        excl_text2 = excl_path.read_text(encoding="utf-8")
        self.assertEqual(excl_text2.count("/.tokenme/config.local.json"), 1)
        self.assertEqual(excl_text2.count("TOKENME.local*.txt"), 1)

        rc_chk, _, err_chk = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk, 0, msg=err_chk)
        rc_tri, out_tri, err_tri = self._run_cli([str(repo), "--triage"])
        self.assertEqual(rc_tri, 0, msg=err_tri)
        self.assertIn("STATE: CLEAN", out_tri)

        wt_dir = self.tmp_dir / "t2_linked_wt"
        self._git(repo, ["worktree", "add", "-b", "wt-local-overlay", str(wt_dir), "HEAD"])
        try:
            self.assertTrue((wt_dir / ".git").is_file())
            excl_path.write_bytes(b"# cleared exclude\n")
            rc_wt, _, err_wt = self._run_cli([str(wt_dir), "--init-local"])
            self.assertEqual(rc_wt, 0, msg=err_wt)
            self.assertEqual((wt_dir / ".gitignore").read_bytes(), gi_before)
            wt_excl_text = excl_path.read_text(encoding="utf-8")
            self.assertIn("/.tokenme/config.local.json", wt_excl_text)
            self.assertIn("TOKENME.local*.txt", wt_excl_text)
            rc_wt_chk, _, err_wt_chk = self._run_cli([str(wt_dir), "--check"])
            self.assertEqual(rc_wt_chk, 0, msg=err_wt_chk)
        finally:
            self._git(repo, ["worktree", "remove", "--force", str(wt_dir)], check=False)

    def test_03_init_local_flags_gitignore_and_optional_blocks(self) -> None:
        self._require_git()
        repo = self.tmp_dir / "t3_flags_repo"
        repo.mkdir()
        self._init_git_repo(repo)
        (repo / "app.py").write_bytes(b"def main() -> int:\n    return 0\n")
        self.assertEqual(self._run_cli([str(repo), "--init"])[0], 0)
        self._hydrate_all_shards(
            repo, topology_edge="app.py::main -> TOKENME.txt::[FILES] : Entrypoint"
        )
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)

        for bad_args in (
            [str(repo), "--topology"],
            [str(repo), "--purpose"],
            [str(repo), "--gitignore"],
            [str(repo), "--init-local", "--sync"],
            [str(repo), "--init-local", "--public-only"],
            [str(repo), "--public-only", "--init"],
            [str(repo), "--public-only", "--ack", "app.py"],
        ):
            rc_bad, _, err_bad = self._run_cli(bad_args)
            self.assertEqual(rc_bad, 1, msg=f"Expected Exit 1 for {bad_args}, got {rc_bad}: {err_bad}")

        self.assertFalse((repo / ".gitignore").exists())
        rc_no_gi, _, err_no_gi = self._run_cli([str(repo), "--init-local", "--gitignore"])
        self.assertEqual(rc_no_gi, 1, msg=err_no_gi)
        self.assertFalse((repo / ".gitignore").exists())

        (repo / ".gitignore").write_bytes(b"*.log\n")
        rc_gi, _, err_gi = self._run_cli([str(repo), "--init-local", "--gitignore"])
        self.assertEqual(rc_gi, 0, msg=err_gi)
        gi_text = (repo / ".gitignore").read_text(encoding="utf-8")
        self.assertIn("/.tokenme/config.local.json", gi_text)
        self.assertIn("TOKENME.local*.txt", gi_text)
        local_bare = (repo / "TOKENME.local.txt").read_text(encoding="utf-8")
        self.assertNotIn("# === [PURPOSE] ===", local_bare)
        self.assertNotIn("# === [TOPOLOGY] ===", local_bare)
        self.assertNotIn("[BOOTSTRAP_REQUIRED", local_bare)
        self.assertEqual(self._run_cli([str(repo), "--check"])[0], 0)
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        self._hydrate_all_shards(
            repo, topology_edge="app.py::main -> TOKENME.txt::[FILES] : Entrypoint"
        )
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        rc_tri, out_tri, _ = self._run_cli([str(repo), "--triage"])
        self.assertEqual(rc_tri, 0)
        self.assertIn("STATE: CLEAN", out_tri)

        rc_tp, _, err_tp = self._run_cli([str(repo), "--init-local", "--topology", "--purpose"])
        self.assertEqual(rc_tp, 0, msg=err_tp)
        cfg_data = json.loads((repo / ".tokenme" / "config.local.json").read_text(encoding="utf-8"))
        self.assertTrue(cfg_data["include_topology"])
        self.assertTrue(cfg_data["include_purpose"])
        local_tp = (repo / "TOKENME.local.txt").read_text(encoding="utf-8")
        self.assertIn("# === [PURPOSE] ===", local_tp)
        self.assertIn("# === [TOPOLOGY] ===", local_tp)

        (repo / "TOKENME.local.txt").unlink()
        rc_regen, _, err_regen = self._run_cli([str(repo), "--sync"])
        self.assertEqual(rc_regen, 0, msg=err_regen)
        local_regen = (repo / "TOKENME.local.txt").read_text(encoding="utf-8")
        self.assertIn("# === [PURPOSE] ===", local_regen)
        self.assertIn("# === [TOPOLOGY] ===", local_regen)

    def test_04_local_config_schema_validation_jsonc_and_schema_invariance(self) -> None:
        self._require_git()
        repo = self.tmp_dir / "t4_schema_repo"
        self._seed_public_git_repo(repo)
        self.assertEqual(self._run_cli([str(repo), "--init-local"])[0], 0)

        invalid_payloads = [
            b'{"config_version": 2, "unknown_key": true}\n',
            b'{"config_version": 2, "plugins": {}}\n',
            b'{"config_version": 2, "sharding": {"hop0_split_tokens": 1500}}\n',
            b'{"config_version": 1}\n',
            b'{"config_version": true}\n',
            b'\xef\xbb\xbf{"config_version": 2}\n',
            b'{"config_version": 2, "include_paths": ["/abs/path"]}\n',
            b'{"config_version": 2, "include_paths": ["../escape"]}\n',
            b'{"config_version": 2, "include_paths": [".git/config"]}\n',
            b'{"config_version": 2, "include_paths": [".tokenme/config.json"]}\n',
            b'{"config_version": 2, "include_paths": ["TOKENME.txt"]}\n',
            b'{"config_version": 2, "include_paths": ["TOKENME.local.txt"]}\n',
            b'{"config_version": 2, "include_globs": ["**/*.skim.txt"]}\n',
            b'{"config_version": 2, "include_globs": ["**/*.why.txt"]}\n',
            b'{"config_version": 2, "include_globs": ["**/*.l3.txt"]}\n',
            b'{"config_version": 2, "include_topology": "yes"}\n',
            b'{"config_version": 2, "config_version": 2}\n',
        ]
        for payload in invalid_payloads:
            self._write_local_config(repo, payload)
            rc, _, err = self._run_cli([str(repo), "--check"])
            self.assertEqual(rc, 2, msg=f"Expected Exit 2 for {payload!r}, got {rc}: {err}")
            self.assertIn("[CONFIG ERROR]", err)

        sym_repo = self.tmp_dir / "t4_sym_repo"
        sym_repo.mkdir()
        (sym_repo / ".tokenme").mkdir()
        target_outside = self.tmp_dir / "external_local.json"
        target_outside.write_bytes(b'{"config_version": 2}\n')
        sym_cfg = sym_repo / ".tokenme" / "config.local.json"
        try:
            os.symlink(str(target_outside), str(sym_cfg))
        except (OSError, NotImplementedError):
            pass
        else:
            with self.assertRaises(ts.ConfigValidationError):
                ts.load_local_config(sym_repo)

        jsonc_a = (
            "{\n"
            "  // line comment\n"
            '  "$schema": "https://example.org/schema-a.json",\n'
            "  /* block comment */\n"
            '  "config_version": 2,\n'
            '  "include_paths": [],\n'
            '  "include_topology": false,\n'
            '  "include_purpose": false\n'
            "}\n"
        ).encode("utf-8")
        self._write_local_config(repo, jsonc_a)
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        lsr_a = self._extract_local_state_root((repo / "TOKENME.local.txt").read_text(encoding="utf-8"))

        jsonc_b = (
            "{\n"
            '  "$schema": "https://example.org/schema-b.json",\n'
            '  "config_version": 2,\n'
            '  "include_paths": []\n'
            "}\n"
        ).encode("utf-8")
        self._write_local_config(repo, jsonc_b)
        rc_chk_b, _, err_chk_b = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk_b, 0, msg=err_chk_b)
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        lsr_b = self._extract_local_state_root((repo / "TOKENME.local.txt").read_text(encoding="utf-8"))
        self.assertEqual(lsr_a, lsr_b)

    def test_05_fail_closed_gitignore_gate_orphan_tripwire_and_public_only(self) -> None:
        self._require_git()
        repo = self.tmp_dir / "t5_gate_repo"
        self._seed_public_git_repo(repo)
        self.assertEqual(self._run_cli([str(repo), "--init-local"])[0], 0)

        (repo / "docs" / "internal").mkdir(parents=True)
        (repo / "docs" / "internal" / "secret.md").write_bytes(b"# Secret\nInternal design note.\n")
        self._write_local_config(
            repo,
            json.dumps({"config_version": 2, "include_paths": ["docs/internal"]}).encode("utf-8"),
        )
        for flag in ("--sync", "--check", "--triage"):
            rc, _, err = self._run_cli([str(repo), flag])
            self.assertEqual(rc, 2, msg=f"Expected Exit 2 for {flag}: {err}")
            self.assertIn("PRIVATE_PATH_NOT_GITIGNORED", err)

        self._write_local_config(
            repo,
            json.dumps({"config_version": 2, "include_paths": ["app.py"]}).encode("utf-8"),
        )
        rc_trk, _, err_trk = self._run_cli([str(repo), "--sync"])
        self.assertEqual(rc_trk, 2, msg=err_trk)
        self.assertIn("PRIVATE_PATH_NOT_GITIGNORED", err_trk)

        (repo / "docs" / "decisions").mkdir(parents=True, exist_ok=True)
        (repo / "docs" / "decisions" / "ADR-001_2026-12-01_Public.md").write_bytes(
            b"# ADR-001: Public\n\n* **Status:** Implemented\n* **Touchpoints:** `app.py`\n\n## Context\nPublic.\n"
        )
        (repo / ".gitignore").write_bytes(b"*.pyc\n__pycache__/\ndocs/internal/\n*[Ii][Dd][Rr]*.md\n")
        self._git(repo, ["add", ".gitignore", "docs/decisions/ADR-001_2026-12-01_Public.md"])
        self._git(repo, ["commit", "-m", "add public adr and idr ignore"])

        (repo / "docs" / "decisions" / "IDR-001_2026-12-21_Note.md").write_bytes(
            b"# IDR-001: Internal Note\n\n* **Status:** Implemented\n* **Touchpoints:** `docs/internal/secret.md`\n\n## Context\nPrivate.\n"
        )
        self._write_local_config(
            repo,
            json.dumps(
                {
                    "config_version": 2,
                    "include_paths": ["docs/internal"],
                    "decision_globs": ["docs/decisions/*[Ii][Dd][Rr]*.md"],
                }
            ).encode("utf-8"),
        )
        rc_mix, _, err_mix = self._run_cli([str(repo), "--sync"])
        self.assertEqual(rc_mix, 0, msg=err_mix)
        self._hydrate_local_shards(repo)
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        self.assertEqual(self._run_cli([str(repo), "--ack", ".gitignore"])[0], 0)
        self.assertEqual(self._run_cli([str(repo), "--check"])[0], 0)

        (repo / "docs" / "decisions" / "IDR-001_2026-12-21_Note.md.why.txt").write_bytes(
            b"# TOKENME WHY SIDECAR | TARGET: docs/decisions/IDR-001_2026-12-21_Note.md\n"
            b"| Anchor | Class | Constraint & Causal Rationale | Authority / Clear_Condition |\n"
            b"| :--- | :--- | :--- | :--- |\n"
            b"| `*` | `INVARIANT` | Retain local decision context. | Internal policy |\n"
        )
        rc_why_unign, _, err_why_unign = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_why_unign, 2, msg=err_why_unign)
        self.assertIn("PRIVATE_PATH_NOT_GITIGNORED", err_why_unign)

        (repo / ".gitignore").write_bytes(
            b"*.pyc\n__pycache__/\ndocs/internal/\n*[Ii][Dd][Rr]*.md\n*[Ii][Dd][Rr]*.md.why.txt\n"
        )
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        self.assertEqual(self._run_cli([str(repo), "--ack", ".gitignore"])[0], 0)
        self.assertEqual(self._run_cli([str(repo), "--check"])[0], 0)

        (repo / ".tokenme" / "config.local.json").unlink()
        for flag in ("--sync", "--check", "--triage"):
            rc_orp, _, err_orp = self._run_cli([str(repo), flag])
            self.assertEqual(rc_orp, 2, msg=f"Expected Exit 2 orphan tripwire for {flag}: {err_orp}")
            self.assertIn("ORPHANED_LOCAL_MANIFEST", err_orp)

        for flags in (["--sync", "--public-only"], ["--check", "--public-only"], ["--triage", "--public-only"]):
            rc_po, _, err_po = self._run_cli([str(repo), *flags])
            self.assertEqual(rc_po, 0, msg=f"Expected Exit 0 for {flags}: {err_po}")
        self.assertTrue((repo / "TOKENME.local.txt").is_file())

    def test_06_decoupled_local_state_root_and_asymmetric_topology_and_why_check(self) -> None:
        self._require_git()
        repo = self.tmp_dir / "t6_decoupled_repo"
        self._seed_public_git_repo(repo)
        (repo / ".gitignore").write_bytes(b"*.pyc\n__pycache__/\ndocs/internal/\n")
        (repo / "docs" / "internal").mkdir(parents=True)
        (repo / "docs" / "internal" / "note.md").write_bytes(b"# Note\nTracks app compute.\n")
        (repo / "docs" / "internal" / "note.md.why.txt").write_bytes(
            b"# TOKENME WHY SIDECAR | TARGET: docs/internal/note.md\n"
            b"| Anchor | Class | Constraint & Causal Rationale | Authority / Clear_Condition |\n"
            b"| :--- | :--- | :--- | :--- |\n"
            b"| `*` | `TRANSIENT` | Watch upstream compute helper. | `Check: app.py::helper` |\n"
        )
        self.assertEqual(self._run_cli([str(repo), "--init-local", "--topology", "--purpose"])[0], 0)
        self._write_local_config(
            repo,
            json.dumps(
                {
                    "config_version": 2,
                    "include_paths": ["docs/internal"],
                    "include_topology": True,
                    "include_purpose": True,
                }
            ).encode("utf-8"),
        )
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        self._hydrate_local_shards(
            repo,
            topology_edge="docs/internal/note.md::* -> app.py::compute : Documents compute contract",
        )
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        self.assertEqual(self._run_cli([str(repo), "--ack", ".gitignore"])[0], 0)
        rc_chk0, _, err_chk0 = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk0, 0, msg=err_chk0)

        pub_sr0 = self._extract_state_root((repo / "TOKENME.txt").read_text(encoding="utf-8"))
        loc_sr0 = self._extract_local_state_root((repo / "TOKENME.local.txt").read_text(encoding="utf-8"))

        agents_p = repo / "AGENTS.md"
        agents_p.write_bytes(agents_p.read_bytes() + b"\n- Extra governance note.\n")
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        self.assertEqual(self._run_cli([str(repo), "--ack", "AGENTS.md"])[0], 0)
        pub_sr1 = self._extract_state_root((repo / "TOKENME.txt").read_text(encoding="utf-8"))
        loc_sr1 = self._extract_local_state_root((repo / "TOKENME.local.txt").read_text(encoding="utf-8"))
        self.assertNotEqual(pub_sr1, pub_sr0)
        self.assertEqual(loc_sr1, loc_sr0)

        (repo / "docs" / "internal" / "extra.md").write_bytes(b"# Extra\nLocal addition.\n")
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        self._hydrate_local_shards(repo)
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        pub_sr2 = self._extract_state_root((repo / "TOKENME.txt").read_text(encoding="utf-8"))
        loc_sr2 = self._extract_local_state_root((repo / "TOKENME.local.txt").read_text(encoding="utf-8"))
        self.assertEqual(pub_sr2, pub_sr1)
        self.assertNotEqual(loc_sr2, loc_sr1)
        self.assertEqual(self._run_cli([str(repo), "--check"])[0], 0)

        (repo / "app.py").write_bytes(
            b"def compute(x: int, y: int = 2) -> int:\n    return x * y\n\ndef helper(flag: bool = True) -> str:\n    return str(flag)\n"
        )
        rc_chk_before, _, err_chk_before = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk_before, 2, msg=err_chk_before)
        self.assertIn("SIG_DRIFT", err_chk_before)
        self.assertIn("TRANSIENT_CHECK_TRIGGERED", err_chk_before)

        self.assertEqual(self._run_cli([str(repo), "--sync", "--public-only"])[0], 0)
        rc_chk_after_po, _, err_chk_after_po = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk_after_po, 2, msg=err_chk_after_po)
        self.assertIn("SIG_DRIFT", err_chk_after_po)

        rc_ack_app, _, err_ack_app = self._run_cli([str(repo), "--ack", "app.py"])
        self.assertEqual(rc_ack_app, 0, msg=err_ack_app)
        rc_chk_clean, _, err_chk_clean = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk_clean, 0, msg=err_chk_clean)

        pub_txt = (repo / "TOKENME.txt").read_text(encoding="utf-8")
        leaked_pub = pub_txt.replace(
            "# === [TOPOLOGY] ===\n",
            "# === [TOPOLOGY] ===\napp.py::compute -> TOKENME.local.txt::[FILES] : Forbidden leak\napp.py::compute -> docs/internal/note.md::* : Forbidden file leak\n",
            1,
        )
        (repo / "TOKENME.txt").write_bytes(leaked_pub.encode("utf-8"))
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        synced_leaked = (repo / "TOKENME.txt").read_text(encoding="utf-8")
        self.assertIn("Anchor 'TOKENME.local.txt::[FILES]' missing", synced_leaked)
        self.assertIn("Anchor 'docs/internal/note.md::*' missing", synced_leaked)
        rc_leak_chk, _, err_leak_chk = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_leak_chk, 2, msg=err_leak_chk)

    def test_07_local_idr_sharding_subdir_shards_ack_override_staged_and_non_git(self) -> None:
        self._require_git()
        repo = self.tmp_dir / "t7_full_repo"
        self._seed_public_git_repo(repo)
        (repo / ".gitignore").write_bytes(
            b"*.pyc\n__pycache__/\ndocs/internal/\ndocs/decisions/internal/\nprivate_mod/\n"
        )
        self._git(repo, ["add", ".gitignore"])
        self._git(repo, ["commit", "-m", "add private ignore rules"])

        (repo / "docs" / "internal").mkdir(parents=True)
        (repo / "docs" / "internal" / "guide.md").write_bytes(b"# Guide\nInitial private guide.\n")
        (repo / "docs" / "decisions" / "internal").mkdir(parents=True)
        for idx in range(1, 22):
            idr_p = repo / "docs" / "decisions" / "internal" / f"IDR-{idx:03d}_2026-12-21_Item-{idx:02d}.md"
            idr_p.write_bytes(
                (
                    f"# IDR-{idx:03d}: Item {idx:02d}\n\n"
                    f"* **Status:** Implemented\n"
                    f"* **Touchpoints:** `docs/internal/guide.md`\n\n"
                    f"## Context\nDecision body {idx:02d}.\n"
                ).encode("utf-8")
            )

        (repo / "private_mod").mkdir()
        big_py = "\n".join(f"def fn_{i:02d}(x: int) -> int:\n    return x + {i}\n" for i in range(80)) + "\n"
        (repo / "private_mod" / "engine.py").write_bytes(big_py.encode("utf-8"))
        (repo / "private_mod" / "helper.py").write_bytes(b"def ping() -> int:\n    return 1\n")

        self.assertEqual(self._run_cli([str(repo), "--init-local", "--purpose"])[0], 0)
        self._write_local_config(
            repo,
            json.dumps(
                {
                    "config_version": 2,
                    "include_paths": ["docs/internal", "private_mod"],
                    "decision_paths": ["docs/decisions/internal"],
                    "include_purpose": True,
                }
            ).encode("utf-8"),
        )
        rc_sync1, _, err_sync1 = self._run_cli([str(repo), "--sync"])
        self.assertEqual(rc_sync1, 0, msg=err_sync1)
        self.assertTrue((repo / "TOKENME.local.decisions.txt").is_file())
        sub_local_shard = repo / "private_mod" / "TOKENME.local.private_mod.txt"
        self.assertTrue(sub_local_shard.is_file())
        local_root_txt = (repo / "TOKENME.local.txt").read_text(encoding="utf-8")
        self.assertIn("# DECISIONS_SHARD: ./TOKENME.local.decisions.txt (total=21, active=21)", local_root_txt)

        self._hydrate_local_shards(
            repo,
            topology_edge="private_mod/helper.py::ping -> app.py::compute : Local shard calls public compute",
        )
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        self.assertEqual(self._run_cli([str(repo), "--ack", ".gitignore"])[0], 0)
        rc_chk1, _, err_chk1 = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk1, 0, msg=err_chk1)

        self.assertEqual(self._run_cli([str(repo), "--sync", "--public-only"])[0], 0)
        self.assertTrue(sub_local_shard.is_file())
        self.assertTrue((repo / "TOKENME.local.decisions.txt").is_file())

        pub_sr_before_loc_ack = self._extract_state_root((repo / "TOKENME.txt").read_text(encoding="utf-8"))
        (repo / "docs" / "internal" / "guide.md").write_bytes(
            b"# Guide\n## Section Two\nUpdated private guide.\n"
        )
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        self.assertIn("[SIG_DRIFT:", (repo / "TOKENME.local.txt").read_text(encoding="utf-8"))
        rc_ack_loc, _, err_ack_loc = self._run_cli([str(repo), "--ack", "docs/internal/guide.md"])
        self.assertEqual(rc_ack_loc, 0, msg=err_ack_loc)
        self.assertEqual(
            self._extract_state_root((repo / "TOKENME.txt").read_text(encoding="utf-8")),
            pub_sr_before_loc_ack,
        )
        self.assertEqual(self._run_cli([str(repo), "--check"])[0], 0)

        long_role = "Extended private role description exceeding the compact byte ceiling for override lock verification."
        self._replace_row_role(repo / "TOKENME.local.txt", "docs/internal/guide.md", long_role)
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        rc_ov, out_ov, err_ov = self._run_tty_override(
            repo, ["docs/internal/guide.md", "TOKENME.local.txt:PURPOSE"]
        )
        self.assertEqual(rc_ov, 0, msg=err_ov)
        self.assertIn("[#ovrd:", out_ov)
        self.assertIn("[#ovrd:", self._find_file_row((repo / "TOKENME.local.txt").read_text(encoding="utf-8"), "docs/internal/guide.md"))
        self.assertEqual(
            self._extract_state_root((repo / "TOKENME.txt").read_text(encoding="utf-8")),
            pub_sr_before_loc_ack,
        )
        self.assertEqual(self._run_cli([str(repo), "--check"])[0], 0)

        pub_bytes_before_ov_fail = (repo / "TOKENME.txt").read_bytes()
        loc_bytes_before_ov_fail = (repo / "TOKENME.local.txt").read_bytes()
        with mock.patch.object(
            ts,
            "_verify_new_local_overlay_paths",
            return_value="[ERR: PRIVATE_PATH_NOT_GITIGNORED] simulated unignored shard",
        ):
            rc_ov_fail, _, err_ov_fail = self._run_tty_override(
                repo, ["app.py", "docs/internal/guide.md"]
            )
        self.assertEqual(rc_ov_fail, 2, msg=err_ov_fail)
        self.assertIn("PRIVATE_PATH_NOT_GITIGNORED", err_ov_fail)
        self.assertEqual((repo / "TOKENME.txt").read_bytes(), pub_bytes_before_ov_fail)
        self.assertEqual((repo / "TOKENME.local.txt").read_bytes(), loc_bytes_before_ov_fail)

        self._git(repo, ["add", "TOKENME.txt", "AGENTS.md"])
        rc_stg_ok, _, err_stg_ok = self._run_cli([str(repo), "--check", "--staged"])
        self.assertEqual(rc_stg_ok, 0, msg=err_stg_ok)

        for forbidden_rel in (".tokenme/config.local.json", "TOKENME.local.txt", "docs/internal/guide.md"):
            self._git(repo, ["add", "-f", forbidden_rel])
            rc_stg_bad, _, err_stg_bad = self._run_cli([str(repo), "--check", "--staged"])
            self.assertEqual(rc_stg_bad, 2, msg=f"Expected Exit 2 on staged {forbidden_rel}: {err_stg_bad}")
            self.assertIn("PRIVATE_ARTIFACT_STAGED", err_stg_bad)
            self._git(repo, ["rm", "--cached", forbidden_rel])

        rc_stg_clean, _, err_stg_clean = self._run_cli([str(repo), "--check", "--staged"])
        self.assertEqual(rc_stg_clean, 0, msg=err_stg_clean)

        (repo / "private_mod" / "engine.py").write_bytes(b"def fn_00(x: int) -> int:\n    return x\n")
        self.assertEqual(self._run_cli([str(repo), "--compact"])[0], 0)
        self.assertFalse(sub_local_shard.exists())
        self.assertTrue((repo / "TOKENME.txt").is_file())

        non_git = self.tmp_dir / "t7_non_git"
        non_git.mkdir()
        (non_git / "app.py").write_bytes(b"def run() -> int:\n    return 1\n")
        (non_git / "docs" / "internal").mkdir(parents=True)
        (non_git / "docs" / "internal" / "memo.md").write_bytes(b"# Memo\nLocal non-git note.\n")
        self.assertEqual(self._run_cli([str(non_git), "--init"])[0], 0)
        self._hydrate_all_shards(
            non_git, topology_edge="app.py::run -> TOKENME.txt::[FILES] : Non-git entrypoint"
        )
        self.assertEqual(self._run_cli([str(non_git), "--sync"])[0], 0)
        self.assertEqual(self._run_cli([str(non_git), "--init-local"])[0], 0)
        self._write_local_config(
            non_git,
            json.dumps({"config_version": 2, "include_paths": ["docs/internal"]}).encode("utf-8"),
        )
        self.assertEqual(self._run_cli([str(non_git), "--sync"])[0], 0)
        self._hydrate_local_shards(non_git)
        self.assertEqual(self._run_cli([str(non_git), "--sync"])[0], 0)
        pub_ng = (non_git / "TOKENME.txt").read_text(encoding="utf-8")
        loc_ng = (non_git / "TOKENME.local.txt").read_text(encoding="utf-8")
        self.assertNotIn("docs/internal/memo.md", pub_ng)
        self.assertIn("docs/internal/memo.md", loc_ng)
        self.assertNotIn("app.py", loc_ng)
        self.assertEqual(self._run_cli([str(non_git), "--check"])[0], 0)
        rc_ng_tri, out_ng_tri, err_ng_tri = self._run_cli([str(non_git), "--triage"])
        self.assertEqual(rc_ng_tri, 0, msg=err_ng_tri)
        self.assertIn("STATE: CLEAN", out_ng_tri)


if __name__ == "__main__":
    unittest.main()

from __future__ import annotations

import contextlib
import io
import json
import os
import re
import struct
import sys
import unittest
from pathlib import Path
from typing import List, Tuple
from unittest import mock

REPO_ROOT = Path(__file__).resolve().parent.parent
if not sys.path or sys.path[0] != str(REPO_ROOT):
    sys.path.insert(0, str(REPO_ROOT))

import tokenme
from tests.harness import TokenmeTestCase, load_tokenme_sync_module

ts = load_tokenme_sync_module(REPO_ROOT)


class TokenmeSyncV330CLIHelpAndScaffoldersTestSuite(TokenmeTestCase):
    ts_mod = ts
    tmp_prefix = "tokenme_test_v330_cli_"

    def _run_main_direct(self, argv: List[str]) -> Tuple[int, str, str]:
        out_buf = io.StringIO()
        err_buf = io.StringIO()
        with contextlib.redirect_stdout(out_buf), contextlib.redirect_stderr(err_buf):
            rc = ts.main(argv)
        return rc, out_buf.getvalue(), err_buf.getvalue()

    def _extract_state_root(self, tokenme_text: str) -> str:
        m = ts.STATE_ROOT_PATTERN.search(tokenme_text)
        self.assertIsNotNone(m)
        assert m is not None
        return m.group(2)

    def _extract_row_content_hash(self, row: str) -> str:
        cells = [c.strip() for c in row[1:-1].split("|")]
        hash_cell = cells[2].strip("`")
        return hash_cell.split(":", 1)[0]

    def _write_flat_pdf(self, path: Path, pages: int = 6, tag: bytes = b"body") -> Path:
        path.parent.mkdir(parents=True, exist_ok=True)
        payload = b"%PDF-1.4\n" + (b"/Type /Page\n" * pages) + b"% " + tag + b"\n%%EOF\n"
        path.write_bytes(payload)
        return path

    def _write_svg(self, path: Path, title: str = "Power Bus") -> Path:
        path.parent.mkdir(parents=True, exist_ok=True)
        svg = f'<svg xmlns="http://www.w3.org/2000/svg"><title>{title}</title><text id="t1">24V</text></svg>\n'
        path.write_bytes(svg.encode("utf-8"))
        return path

    def _write_png(self, path: Path, width: int, height: int, min_bytes: int = 600) -> Path:
        path.parent.mkdir(parents=True, exist_ok=True)
        hdr = (
            b"\x89PNG\r\n\x1a\n"
            + struct.pack(">I", 13)
            + b"IHDR"
            + struct.pack(">II", width, height)
            + b"\x08\x02\x00\x00\x00"
            + b"\x00\x00\x00\x00"
        )
        pad = b"\x00" * max(0, min_bytes - len(hdr))
        path.write_bytes(hdr + pad)
        return path

    def _write_plugin(self, repo: Path, rel_name: str, raw: bytes) -> Path:
        plug_path = repo / ".tokenme" / "plugins" / rel_name
        plug_path.parent.mkdir(parents=True, exist_ok=True)
        plug_path.write_bytes(raw)
        return plug_path

    def test_01_version_flag_and_pyproject_parity(self) -> None:
        pyproject_text = (REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8")
        m_ver = re.search(r'^version\s*=\s*"([^"]+)"', pyproject_text, re.MULTILINE)
        self.assertIsNotNone(m_ver)
        assert m_ver is not None
        self.assertEqual(m_ver.group(1), "3.3.0")
        self.assertEqual(ts.VERSION, "3.3.0")
        self.assertEqual(tokenme.VERSION, "3.3.0")
        self.assertEqual(ts.SPEC_VERSION, "3.0")

        for flag in ("--version", "-V"):
            rc_direct, out_direct, err_direct = self._run_main_direct([flag])
            self.assertEqual(rc_direct, 0, msg=err_direct)
            self.assertIn("3.3.0", out_direct)
            self.assertIn("TOKENME Spec v3.0", out_direct)
            self.assertEqual(err_direct, "")

            rc_cli, out_cli, err_cli = self._run_cli([flag])
            self.assertEqual(rc_cli, 0, msg=err_cli)
            self.assertIn("3.3.0", out_cli)
            self.assertIn("TOKENME Spec v3.0", out_cli)

            out_entry = io.StringIO()
            err_entry = io.StringIO()
            with mock.patch.object(sys, "argv", ["tokenme", flag]):
                with contextlib.redirect_stdout(out_entry), contextlib.redirect_stderr(err_entry):
                    with self.assertRaises(SystemExit) as cm:
                        ts.cli_entry()
            self.assertEqual(cm.exception.code, 0)
            self.assertIn("3.3.0", out_entry.getvalue())
            self.assertIn("TOKENME Spec v3.0", out_entry.getvalue())

    def test_02_grouped_help_ascii_zero_adr_citations_and_suppressed_override(self) -> None:
        rc, out, err = self._run_main_direct(["--help"])
        self.assertEqual(rc, 0, msg=err)
        self.assertEqual(err, "")

        for heading in (
            "Core Workflow & Verification Modes",
            "Sidecar, Config & Migration Utilities",
            "Local Private Overlay (TOKENME.local.txt)",
            "Plugin Execution Trust (.tokenme/plugins/)",
            "Execution Modifiers & Threshold Overrides",
        ):
            self.assertIn(heading, out)

        self.assertIn("Exit Codes:", out)
        self.assertIn("Common 3.x Workflows:", out)
        for token in (
            "-V, --version",
            "--init-config",
            "--init-why",
            "--init-skim",
            "--init-local",
            "  0 ",
            "  1 ",
            "  2 ",
        ):
            self.assertIn(token, out)

        out.encode("ascii")
        self.assertNotIn("(ADR-", out)
        self.assertNotIn("\x1b", out)
        self.assertNotIn("--override-budget", out)

    def test_03_init_config_utf8_no_bom_clobber_force_dry_run_and_symlink_guards(self) -> None:
        repo_plain = self.tmp_dir / "t3_plain"
        repo_cfg = self.tmp_dir / "t3_cfg"
        for repo in (repo_plain, repo_cfg):
            repo.mkdir()
            (repo / "app.py").write_bytes(b"def compute(x: int) -> int:\n    return x + 1\n")

        rc_dry, out_dry, err_dry = self._run_cli([str(repo_cfg), "--init-config", "--dry-run"])
        self.assertEqual(rc_dry, 0, msg=err_dry)
        self.assertIn("[DRY-RUN]", out_dry)
        self.assertFalse((repo_cfg / ".tokenme").exists())

        rc_ic, out_ic, err_ic = self._run_cli([str(repo_cfg), "--init-config"])
        self.assertEqual(rc_ic, 0, msg=err_ic)
        self.assertIn("[OK]", out_ic)
        cfg_path = repo_cfg / ".tokenme" / "config.json"
        self.assertTrue(cfg_path.is_file())
        raw = cfg_path.read_bytes()
        self.assertFalse(raw.startswith(b"\xef\xbb\xbf"))
        self.assertNotIn(b"\r\n", raw)

        loaded = ts.load_repo_config(repo_cfg)
        self.assertTrue(loaded.config_present)
        self.assertEqual(loaded.config_version, 2)
        self.assertEqual(loaded.delta_cfg, {})
        self.assertIsNone(loaded.config_delta_bytes)

        for repo in (repo_plain, repo_cfg):
            self.assertEqual(self._run_cli([str(repo), "--init"])[0], 0)
            self._hydrate_all_shards(
                repo, topology_edge="app.py::compute -> TOKENME.txt::[FILES] : Entrypoint"
            )
            self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
            self.assertEqual(self._run_cli([str(repo), "--check"])[0], 0)

        self.assertEqual(
            self._extract_state_root((repo_plain / "TOKENME.txt").read_text(encoding="utf-8")),
            self._extract_state_root((repo_cfg / "TOKENME.txt").read_text(encoding="utf-8")),
        )

        rc_clobber, _, err_clobber = self._run_cli([str(repo_cfg), "--init-config"])
        self.assertEqual(rc_clobber, 1)
        self.assertIn("[ABORT]", err_clobber)

        cfg_path.write_bytes(b"\xef\xbb\xbf{ broken bom config")
        with self.assertRaises(ts.ConfigValidationError):
            ts.load_repo_config(repo_cfg)

        rc_bom_no_force, _, err_bom_no_force = self._run_cli([str(repo_cfg), "--init-config"])
        self.assertEqual(rc_bom_no_force, 1)
        self.assertIn("[ABORT]", err_bom_no_force)

        rc_force, out_force, err_force = self._run_cli([str(repo_cfg), "--init-config", "--force"])
        self.assertEqual(rc_force, 0, msg=err_force)
        self.assertIn("[OK]", out_force)
        repaired_raw = cfg_path.read_bytes()
        self.assertFalse(repaired_raw.startswith(b"\xef\xbb\xbf"))
        self.assertEqual(ts.load_repo_config(repo_cfg).delta_cfg, {})

        ext_dir = self.tmp_dir / "t3_ext_dir"
        ext_dir.mkdir()
        ext_file = ext_dir / "ext_cfg.json"
        ext_file.write_bytes(b'{"config_version": 2}\n')

        sym_dir_repo = self.tmp_dir / "t3_sym_dir"
        sym_dir_repo.mkdir()
        try:
            os.symlink(str(ext_dir), str(sym_dir_repo / ".tokenme"), target_is_directory=True)
        except (OSError, NotImplementedError):
            pass
        else:
            rc_sd, _, err_sd = self._run_cli([str(sym_dir_repo), "--init-config", "--force"])
            self.assertEqual(rc_sd, 2)
            self.assertIn("[CONFIG ERROR]", err_sd)

        sym_file_repo = self.tmp_dir / "t3_sym_file"
        (sym_file_repo / ".tokenme").mkdir(parents=True)
        try:
            os.symlink(str(ext_file), str(sym_file_repo / ".tokenme" / "config.json"))
        except (OSError, NotImplementedError):
            pass
        else:
            rc_sf, _, err_sf = self._run_cli([str(sym_file_repo), "--init-config", "--force"])
            self.assertEqual(rc_sf, 2)
            self.assertIn("[CONFIG ERROR]", err_sf)

    def test_04_missing_target_and_invalid_target_diagnostics(self) -> None:
        repo = self.tmp_dir / "t4_diag"
        repo.mkdir()
        (repo / "app.py").write_bytes(b"def main() -> int:\n    return 0\n")
        (repo / "data.json").write_bytes(b'{"baud": 115200}\n')
        (repo / "empty.json").write_bytes(b"")
        (repo / "subdir").mkdir()
        (repo / "TOKENME.txt").write_bytes(b"# TOKENME_VERSION: 3.0\n")
        (repo / "AGENTS.md").write_bytes(b"# AGENTS\n")
        (repo / ".tokenme").mkdir()
        (repo / ".tokenme" / "config.json").write_bytes(b'{"config_version": 2}\n')
        (repo / "data.json.why.txt").write_bytes(b"# TOKENME WHY SIDECAR | TARGET: data.json\n")
        self._write_flat_pdf(repo / "manual.pdf", pages=6)
        (repo / "manual.pdf.skim.txt").write_bytes(b"# TOKENME SKIM SIDECAR\n")
        self._write_png(repo / "icon.png", 32, 32, min_bytes=600)
        (repo / "tiny.svg").write_bytes(b"<svg></svg>")
        (self.tmp_dir / "outside.json").write_bytes(b'{"k": 1}\n')

        for missing_argv in (
            ["--init-why"],
            [str(repo), "--init-why"],
            ["--init-why", "--force"],
            ["--init-skim"],
            [str(repo), "--init-skim"],
            ["--init-skim", "--force"],
        ):
            rc_m, _, err_m = self._run_main_direct(missing_argv)
            self.assertEqual(rc_m, 2, msg=f"Expected Exit 2 for {missing_argv}, got {rc_m}: {err_m}")
            self.assertIn("Usage:", err_m)
            self.assertIn("Example:", err_m)

        (repo / "data.json.why.txt").unlink()
        (repo / "manual.pdf.skim.txt").unlink()

        invalid_why_targets = [
            "ghost.json",
            "subdir",
            "../outside.json",
            "TOKENME.txt",
            "AGENTS.md",
            ".tokenme/config.json",
            "empty.json",
            "data.json.why.txt",
            "manual.pdf.skim.txt",
        ]
        for bad_t in invalid_why_targets:
            rc_w, _, err_w = self._run_cli([str(repo), "--init-why", bad_t])
            self.assertEqual(rc_w, 1, msg=f"Expected Exit 1 for --init-why {bad_t}, got {rc_w}: {err_w}")
            self.assertIn("[ERROR]", err_w)

        rc_mix_w, _, err_mix_w = self._run_cli([str(repo), "--init-why", "data.json", "ghost.json"])
        self.assertEqual(rc_mix_w, 1, msg=err_mix_w)
        self.assertFalse((repo / "data.json.why.txt").exists())

        rc_py_s, _, err_py_s = self._run_cli([str(repo), "--init-skim", "app.py"])
        self.assertEqual(rc_py_s, 1)
        self.assertIn("[ERROR]", err_py_s)
        self.assertIn("--init-why", err_py_s)

        invalid_skim_targets = [
            "ghost.pdf",
            "subdir",
            "../outside.json",
            "icon.png",
            "tiny.svg",
            "ghost.pdf.ch1.skim.txt",
            "manual.pdf.ch1.sec2.skim.txt",
            "manual.pdf.ch@1.skim.txt",
            "TOKENME.txt",
            "AGENTS.md",
            ".tokenme/config.json",
        ]
        for bad_s in invalid_skim_targets:
            rc_s, _, err_s = self._run_cli([str(repo), "--init-skim", bad_s])
            self.assertEqual(rc_s, 1, msg=f"Expected Exit 1 for --init-skim {bad_s}, got {rc_s}: {err_s}")
            self.assertIn("[ERROR]", err_s)

        rc_mix_s, _, err_mix_s = self._run_cli([str(repo), "--init-skim", "manual.pdf", "app.py"])
        self.assertEqual(rc_mix_s, 1, msg=err_mix_s)
        self.assertFalse((repo / "manual.pdf.skim.txt").exists())

        sym_json = repo / "link.json"
        sym_pdf = repo / "link.pdf"
        try:
            os.symlink(str(self.tmp_dir / "outside.json"), str(sym_json))
            os.symlink(str(repo / "manual.pdf"), str(sym_pdf))
        except (OSError, NotImplementedError):
            pass
        else:
            rc_sw, _, err_sw = self._run_cli([str(repo), "--init-why", "link.json"])
            self.assertEqual(rc_sw, 2, msg=err_sw)
            self.assertIn("[SECURITY ERROR]", err_sw)
            rc_ss, _, err_ss = self._run_cli([str(repo), "--init-skim", "link.pdf"])
            self.assertEqual(rc_ss, 2, msg=err_ss)
            self.assertIn("[SECURITY ERROR]", err_ss)

    def test_05_init_why_lifecycle_anchor_discovery_and_check_gates(self) -> None:
        repo = self.tmp_dir / "t5_why_lifecycle"
        repo.mkdir()
        (repo / "app.py").write_bytes(b"def run() -> int:\n    return 0\n")
        (repo / "config").mkdir()
        (repo / "config" / "pinmap.json").write_bytes(
            b'{"tx_pin": 14, "rx_pin": 15, "baud": 115200}\n'
        )

        self.assertEqual(self._run_cli([str(repo), "--init"])[0], 0)
        self._hydrate_all_shards(
            repo, topology_edge="app.py::run -> TOKENME.txt::[FILES] : Entrypoint"
        )
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        self.assertEqual(self._run_cli([str(repo), "--check"])[0], 0)

        why_path = repo / "config" / "pinmap.json.why.txt"
        rc_dry, out_dry, err_dry = self._run_cli(
            [str(repo), "--init-why", "config/pinmap.json", "--dry-run"]
        )
        self.assertEqual(rc_dry, 0, msg=err_dry)
        self.assertIn("[DRY-RUN]", out_dry)
        self.assertFalse(why_path.exists())

        rc_iw, out_iw, err_iw = self._run_cli([str(repo), "--init-why", "config/pinmap.json"])
        self.assertEqual(rc_iw, 0, msg=err_iw)
        self.assertIn("[OK]", out_iw)
        self.assertTrue(why_path.is_file())
        stub_txt = why_path.read_text(encoding="utf-8")
        self.assertIn("# TOKENME WHY SIDECAR | TARGET: config/pinmap.json", stub_txt)
        self.assertIn("# Available anchors:", stub_txt)
        for key_tok in ("`baud`", "`rx_pin`", "`tx_pin`"):
            self.assertIn(key_tok, stub_txt)
        self.assertIn("[BOOTSTRAP_REQUIRED]", stub_txt)

        rc_dup, _, err_dup = self._run_cli([str(repo), "--init-why", "config/pinmap.json"])
        self.assertEqual(rc_dup, 1)
        self.assertIn("[ABORT]", err_dup)

        rc_chk_unhyd, _, err_chk_unhyd = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk_unhyd, 2, msg=err_chk_unhyd)

        why_path.write_bytes(
            (
                "# TOKENME WHY SIDECAR | TARGET: config/pinmap.json\n"
                "| Anchor | Class | Constraint & Causal Rationale | Authority / Clear_Condition |\n"
                "| :--- | :--- | :--- | :--- |\n"
                "| `tx_pin` | `INVARIANT` | GPIO 14 is wired to UART0 TX on Rev C PCB; remapping breaks telemetry. | Hardware Spec Rev C |\n"
            ).encode("utf-8")
        )
        rc_sync, _, err_sync = self._run_cli([str(repo), "--sync"])
        self.assertEqual(rc_sync, 0, msg=err_sync)
        stamped_txt = why_path.read_text(encoding="utf-8")
        self.assertRegex(stamped_txt, r"`tx_pin` `\[#sig:[0-9a-f]{6}\]`")

        tok_txt = (repo / "TOKENME.txt").read_text(encoding="utf-8")
        pin_row = self._find_file_row(tok_txt, "config/pinmap.json")
        self.assertIn("[+why]", pin_row)

        rc_chk_ok, out_chk_ok, err_chk_ok = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk_ok, 0, msg=err_chk_ok)
        self.assertIn("CLEAN", out_chk_ok)

        rc_tri, out_tri, err_tri = self._run_cli([str(repo), "--triage"])
        self.assertEqual(rc_tri, 0, msg=err_tri)
        self.assertIn("STATE: CLEAN", out_tri)

        rc_force, _, err_force = self._run_cli(
            [str(repo), "--init-why", "config/pinmap.json", "--force"]
        )
        self.assertEqual(rc_force, 0, msg=err_force)
        self.assertIn("[BOOTSTRAP_REQUIRED]", why_path.read_text(encoding="utf-8"))

    def test_06_init_skim_primary_inline_cold_multistage_and_class_b_hydrator(self) -> None:
        repo = self.tmp_dir / "t6_skim_lifecycle"
        repo.mkdir()
        (repo / "app.py").write_bytes(b"def main() -> int:\n    return 0\n")
        self._write_svg(repo / "diagram.svg")
        self._write_png(repo / "plot.png", 320, 240, min_bytes=600)
        self._write_flat_pdf(repo / "manual.pdf", pages=6, tag=b"manual_v1")

        rc_dry, out_dry, err_dry = self._run_cli(
            [
                str(repo),
                "--init-skim",
                "diagram.svg",
                "plot.png",
                "manual.pdf",
                "manual.pdf.ch1.skim.txt",
                "--dry-run",
            ]
        )
        self.assertEqual(rc_dry, 0, msg=err_dry)
        self.assertIn("[DRY-RUN]", out_dry)
        self.assertFalse((repo / "diagram.svg.skim.txt").exists())
        self.assertFalse((repo / "manual.pdf.ch1.skim.txt").exists())

        rc_sk, out_sk, err_sk = self._run_cli(
            [
                str(repo),
                "--init-skim",
                "diagram.svg",
                "plot.png",
                "manual.pdf",
                "manual.pdf.ch1.skim.txt",
            ]
        )
        self.assertEqual(rc_sk, 0, msg=err_sk)
        self.assertIn("[OK]", out_sk)
        for p in (
            repo / "diagram.svg.skim.txt",
            repo / "plot.png.skim.txt",
            repo / "manual.pdf.skim.txt",
            repo / "manual.pdf.ch1.skim.txt",
        ):
            self.assertTrue(p.is_file(), msg=f"Missing scaffolded sidecar {p.name}")

        primary_txt = (repo / "manual.pdf.skim.txt").read_text(encoding="utf-8")
        self.assertIn("# TOKENME SKIM SIDECAR", primary_txt)
        self.assertIn("manual.pdf.ch1.skim.txt", primary_txt)

        ch1_txt = (repo / "manual.pdf.ch1.skim.txt").read_text(encoding="utf-8")
        self.assertIn("# TOKENME SKIM SUB-SIDECAR", ch1_txt)
        self.assertIn("# PARENT_SKIM_FILE: manual.pdf.skim.txt", ch1_txt)
        self.assertIn("# PAYLOAD_FILE: manual.pdf", ch1_txt)
        self.assertIn("# STATUS: UNHYDRATED_STUB", ch1_txt)

        rc_dup, _, err_dup = self._run_cli([str(repo), "--init-skim", "manual.pdf"])
        self.assertEqual(rc_dup, 1)
        self.assertIn("[ABORT]", err_dup)

        rc_ch2, _, err_ch2 = self._run_cli([str(repo), "--init-skim", "manual.pdf.ch2.skim.txt"])
        self.assertEqual(rc_ch2, 0, msg=err_ch2)
        self.assertTrue((repo / "manual.pdf.ch2.skim.txt").is_file())
        self.assertIn("manual.pdf.ch2.skim.txt", (repo / "manual.pdf.skim.txt").read_text(encoding="utf-8"))

        self.assertEqual(self._run_cli([str(repo), "--init"])[0], 0)
        self._hydrate_all_shards(
            repo,
            topology_edge="app.py::main -> TOKENME.txt::[FILES] : Entrypoint",
            hydrate_skim_sidecars=False,
        )
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        rc_chk_unhyd, _, err_chk_unhyd = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk_unhyd, 2, msg=err_chk_unhyd)
        self.assertIn("UNHYDRATED_STUB", err_chk_unhyd)

        self._hydrate_all_shards(
            repo,
            topology_edge="app.py::main -> TOKENME.txt::[FILES] : Entrypoint",
            hydrate_skim_sidecars=True,
        )
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        rc_chk_ok, out_chk_ok, err_chk_ok = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk_ok, 0, msg=err_chk_ok)
        self.assertIn("CLEAN", out_chk_ok)

        tok1 = (repo / "TOKENME.txt").read_text(encoding="utf-8")
        self.assertIn("`[INLINE_ASSET]`", self._find_file_row(tok1, "diagram.svg"))
        self.assertIn("`[INLINE_ASSET]`", self._find_file_row(tok1, "plot.png"))
        manual_row1 = self._find_file_row(tok1, "manual.pdf")
        self.assertIn("`[COLD_PAYLOAD]`", manual_row1)
        coupled_h1 = self._extract_row_content_hash(manual_row1)

        ch1_path = repo / "manual.pdf.ch1.skim.txt"
        ch1_path.write_bytes(
            (ch1_path.read_text(encoding="utf-8") + "Updated torque table: 12 Nm.\n").encode("utf-8")
        )
        rc_drift, _, err_drift = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_drift, 2, msg=err_drift)
        self.assertIn("Coupled skim digest drift", err_drift)

        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        coupled_h2 = self._extract_row_content_hash(
            self._find_file_row((repo / "TOKENME.txt").read_text(encoding="utf-8"), "manual.pdf")
        )
        self.assertNotEqual(coupled_h1, coupled_h2)
        self.assertEqual(self._run_cli([str(repo), "--check"])[0], 0)

        repo_cb = self.tmp_dir / "t6_class_b"
        repo_cb.mkdir()
        (repo_cb / "app.py").write_bytes(b"def main() -> int:\n    return 0\n")
        (repo_cb / "housing.step").write_bytes(b"ISO-10303-21;\x00\x01HEADER;ENDSEC;DATA;ENDSEC;\n")
        good_hyd = (
            "PLUGIN_API_VERSION = 1\n"
            "def hydrate_sidecar(rel_path, asset_path, asset_meta):\n"
            "    return {\n"
            "        'asset_class': 'CAD_Assembly',\n"
            "        'visual_summary': 'CNC 6061-T6 aluminum bracket assembly.',\n"
            "        'page_map': ['Part 1: Base housing'],\n"
            "        'key_specs': ['Material: 6061-T6'],\n"
            "    }\n"
        )
        plug_p = self._write_plugin(repo_cb, "step_skim.py", good_hyd.encode("utf-8"))
        self._write_config(
            repo_cb,
            json.dumps(
                {
                    "config_version": 2,
                    "plugins": {"sidecar_hydrators": {".step": ".tokenme/plugins/step_skim.py"}},
                }
            ).encode("utf-8"),
        )

        rc_untrusted, _, err_untrusted = self._run_cli([str(repo_cb), "--init-skim", "housing.step"])
        self.assertEqual(rc_untrusted, 2)
        self.assertIn("[UNTRUSTED_PLUGIN_REQUIRED]", err_untrusted)
        self.assertFalse((repo_cb / "housing.step.skim.txt").exists())

        rc_cb_ok, _, err_cb_ok = self._run_cli(
            [str(repo_cb), "--init-skim", "housing.step", "--allow-plugins"]
        )
        self.assertEqual(rc_cb_ok, 0, msg=err_cb_ok)
        step_skim = (repo_cb / "housing.step.skim.txt").read_text(encoding="utf-8")
        self.assertIn("# STATUS: HYDRATED", step_skim)
        self.assertNotIn("<PENDING:", step_skim)
        self.assertIn("CNC 6061-T6 aluminum bracket assembly.", step_skim)

        bad_hyd = (
            "PLUGIN_API_VERSION = 1\n"
            "def hydrate_sidecar(rel_path, asset_path, asset_meta):\n"
            "    raise RuntimeError('cad_cli unavailable')\n"
        )
        plug_p.write_bytes(bad_hyd.encode("utf-8"))
        rc_fb, _, err_fb = self._run_cli(
            [str(repo_cb), "--init-skim", "housing.step", "--force", "--allow-plugins"]
        )
        self.assertEqual(rc_fb, 0, msg=err_fb)
        self.assertIn("[WARN: PLUGIN_HYDRATOR_FALLBACK]", err_fb)
        self.assertIn("cad_cli unavailable", err_fb)
        fb_skim = (repo_cb / "housing.step.skim.txt").read_text(encoding="utf-8")
        self.assertIn("# STATUS: UNHYDRATED_STUB", fb_skim)
        self.assertIn("<PENDING:", fb_skim)

    def test_07_primary_mode_mutual_exclusion_and_modifier_hygiene(self) -> None:
        repo = self.tmp_dir / "t7_modes"
        repo.mkdir()
        (repo / "app.py").write_bytes(b"def main() -> int:\n    return 0\n")
        (repo / "a.json").write_bytes(b'{"k": 1}\n')
        self._write_flat_pdf(repo / "a.pdf", pages=6)

        self.assertEqual(self._run_cli([str(repo), "--init"])[0], 0)
        self._hydrate_all_shards(
            repo, topology_edge="app.py::main -> TOKENME.txt::[FILES] : Entrypoint"
        )
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        self.assertEqual(self._run_cli([str(repo), "--check"])[0], 0)

        conflicting_cases = [
            [str(repo), "--init", "--check"],
            [str(repo), "--sync", "--check"],
            [str(repo), "--compact", "--triage"],
            [str(repo), "--init-config", "--sync"],
            [str(repo), "--init-why", "a.json", "--check"],
            [str(repo), "--init-skim", "a.pdf", "--triage"],
            [str(repo), "--ack", "app.py", "--sync"],
            [str(repo), "--dump-config", "--check"],
            [str(repo), "--force", "--check"],
            [str(repo), "--force", "--sync"],
        ]
        for bad_argv in conflicting_cases:
            rc_bad, _, err_bad = self._run_cli(bad_argv)
            self.assertEqual(rc_bad, 1, msg=f"Expected Exit 1 for {bad_argv}, got {rc_bad}: {err_bad}")
            self.assertIn("[ERROR]", err_bad)

        for ok_argv in (
            [str(repo), "--triage", "--check"],
            [str(repo), "--sync", "--compact"],
            [str(repo), "--migrate-v3", "--compact"],
        ):
            rc_ok, _, err_ok = self._run_cli(ok_argv)
            self.assertEqual(rc_ok, 0, msg=f"Expected Exit 0 for {ok_argv}, got {rc_ok}: {err_ok}")


if __name__ == "__main__":
    unittest.main()

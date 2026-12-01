"""
Zero-dependency standard-library unit and integration test suite for tokenme-sync.py (v2.2.0)
verifying ADR-018 polyglot manifest registry, GOVERNANCE archetype, string-safe comment stripping,
stateless [SIG_DRIFT: s0->s1] locks, single-table [ADRS] ownership, and empty shard evacuation.
"""

from __future__ import annotations

import re
import shutil
import tempfile
import unittest
from pathlib import Path
from typing import Dict, List, Optional, Tuple

try:
    from tests.harness import hydrate_all_shards, load_tokenme_sync_module, run_cli
except ImportError:
    from harness import hydrate_all_shards, load_tokenme_sync_module, run_cli


ts = load_tokenme_sync_module()


class TokenmeSyncV220TestSuite(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp_dir = Path(tempfile.mkdtemp(prefix="tokenme_test_v220_"))

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp_dir, ignore_errors=True)

    def _run_cli(self, args: List[str]) -> Tuple[int, str, str]:
        return run_cli(ts, args)

    def _hydrate_all_shards(
        self,
        root: Path,
        topology_edge: str,
        role_text: str = "Core deterministic module.",
    ) -> None:
        hydrate_all_shards(ts, root, topology_edge=topology_edge, role_text=role_text)

    def _find_file_row(self, tokenme_text: str, rel_path: str) -> str:
        prefix = f"| `{rel_path}` "
        for line in tokenme_text.splitlines():
            if line.startswith(prefix):
                return line
        return ""

    def _seed_gas_fixture(
        self,
        role_text: str = "Core deterministic module.",
        extra_files: Optional[Dict[str, str]] = None,
    ) -> Tuple[Path, Path]:
        src_dir = self.tmp_dir / "src"
        src_dir.mkdir(parents=True, exist_ok=True)
        bootstrap = src_dir / "Bootstrap.gs"
        bootstrap.write_text(
            "function bootstrapControlPlane() {\n"
            '  const u = "https://mail.google.com//v1";\n'
            "  return loadConfig_();\n"
            "}\n",
            encoding="utf-8",
        )
        (src_dir / "Parameters.gs").write_text(
            "function loadConfig_() {\n  return { ok: true };\n}\n",
            encoding="utf-8",
        )
        if extra_files:
            for rel_path, content in extra_files.items():
                dest = self.tmp_dir / rel_path
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_text(content, encoding="utf-8")

        rc_init, _, err_init = self._run_cli([str(self.tmp_dir), "--init"])
        self.assertEqual(rc_init, 0, msg=err_init)

        self._hydrate_all_shards(
            self.tmp_dir,
            topology_edge="src/Bootstrap.gs::bootstrapControlPlane -> src/Parameters.gs::loadConfig_ : Hydrates config",
            role_text=role_text,
        )
        t_path = self.tmp_dir / "TOKENME.txt"
        lines = []
        for ln in t_path.read_text(encoding="utf-8").splitlines():
            if ln.startswith("| `src/Bootstrap.gs` "):
                ln = ln.replace("`[AGENT_POPULATE_SYMBOLS]`", "`syms=[bootstrapControlPlane]`")
            elif ln.startswith("| `src/Parameters.gs` "):
                ln = ln.replace("`[AGENT_POPULATE_SYMBOLS]`", "`syms=[loadConfig_]`")
            lines.append(ln)
        t_path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
        return t_path, bootstrap

    def test_01_polyglot_syms_preservation_governance_and_compound_json(self) -> None:
        t_path, _ = self._seed_gas_fixture(
            extra_files={
                ".claspignore": "# local build\ndist/\n*.log\n",
                ".clasp.json.example": '{"scriptId": "abc123", "rootDir": "src"}\n',
                ".clasp-template.json.example": '{"scriptId": <PLACEHOLDER>, "rootDir": "src"}\n',
                "LICENSE": "MIT License\n\nCopyright (c) 2026 TOKENME\n",
            }
        )

        rc_s1, _, err_s1 = self._run_cli([str(self.tmp_dir), "--sync"])
        self.assertEqual(rc_s1, 0, msg=err_s1)
        rc_s2, _, err_s2 = self._run_cli([str(self.tmp_dir), "--sync"])
        self.assertEqual(rc_s2, 0, msg=err_s2)

        synced = t_path.read_text(encoding="utf-8")
        self.assertIn("`syms=[bootstrapControlPlane]`", synced)
        self.assertIn("`syms=[loadConfig_]`", synced)
        self.assertNotIn("[STALE_EDGE", synced)

        clasp_row = self._find_file_row(synced, ".claspignore")
        self.assertIn("`GOVERNANCE`", clasp_row)
        self.assertIn("`ignore_rules=2`", clasp_row)

        lic_row = self._find_file_row(synced, "LICENSE")
        self.assertIn("`GOVERNANCE`", lic_row)
        self.assertIn("`license=[MIT License]`", lic_row)

        valid_json_row = self._find_file_row(synced, ".clasp.json.example")
        self.assertIn("`BUILD_CONFIG`", valid_json_row)
        self.assertIn("`json_keys=[scriptId, rootDir]`", valid_json_row)

        tpl_json_row = self._find_file_row(synced, ".clasp-template.json.example")
        self.assertIn("`BUILD_CONFIG`", tpl_json_row)
        self.assertIn("`config_template`", tpl_json_row)

        rc_chk, out_chk, err_chk = self._run_cli([str(self.tmp_dir), "--check"])
        self.assertEqual(rc_chk, 0, msg=err_chk)
        self.assertIn("CLEAN", out_chk)

        stripped_gs = ts.strip_comments_preserving_strings(
            'const u = "https://mail.google.com//v1"; // trailing comment\n/* block */\n',
            "src/Bootstrap.gs",
        )
        self.assertIn('"https://mail.google.com//v1"', stripped_gs)
        self.assertNotIn("trailing comment", stripped_gs)
        self.assertNotIn("block", stripped_gs)

        stripped_ps = ts.strip_comments_preserving_strings(
            '<# block #>\n$h = @"\n# keep in here-string\n"@\n# strip line\n$x = "http://a#b"\n',
            "scripts/deploy.ps1",
        )
        self.assertIn("# keep in here-string", stripped_ps)
        self.assertIn('"http://a#b"', stripped_ps)
        self.assertNotIn("strip line", stripped_ps)

        stripped_vba = ts.strip_comments_preserving_strings(
            "Rem module comment\nSub Main()\n  s = \"a'b\" ' inline\nEnd Sub\n",
            "mod/Main.bas",
        )
        self.assertIn("\"a'b\"", stripped_vba)
        self.assertNotIn("module comment", stripped_vba)
        self.assertNotIn("inline", stripped_vba)

    def test_02_non_blocking_agent_populate_symbols_advisory(self) -> None:
        scripts_dir = self.tmp_dir / "scripts"
        scripts_dir.mkdir(parents=True)
        (scripts_dir / "helper.mjs").write_text(
            "export function ping() {\n  return 1;\n}\n",
            encoding="utf-8",
        )
        rc_init, _, err_init = self._run_cli([str(self.tmp_dir), "--init"])
        self.assertEqual(rc_init, 0, msg=err_init)

        self._hydrate_all_shards(
            self.tmp_dir,
            topology_edge="scripts/helper.mjs::* -> TOKENME.txt::[FILES] : Helper entrypoint",
        )
        rc_sync, _, err_sync = self._run_cli([str(self.tmp_dir), "--sync"])
        self.assertEqual(rc_sync, 0, msg=err_sync)
        self.assertIn("[ADVISORY: UNPOPULATED_SYMBOLS]", err_sync)

        rc_chk, out_chk, err_chk = self._run_cli([str(self.tmp_dir), "--check"])
        self.assertEqual(rc_chk, 0, msg=err_chk)
        self.assertIn("CLEAN", out_chk)
        self.assertIn("[ADVISORY: UNPOPULATED_SYMBOLS]", err_chk)

        rc_tri, out_tri, _ = self._run_cli([str(self.tmp_dir), "--triage"])
        self.assertEqual(rc_tri, 0)
        self.assertIn("STATE: CLEAN | ITEMS: 0", out_tri)

    def test_03_deterministic_sandwich_sig_drift_and_single_table_adrs(self) -> None:
        t_path, bootstrap = self._seed_gas_fixture(role_text="Bootstraps control plane.")

        self._run_cli([str(self.tmp_dir), "--sync"])
        rc_base_chk, _, err_base_chk = self._run_cli([str(self.tmp_dir), "--check"])
        self.assertEqual(rc_base_chk, 0, msg=err_base_chk)

        base_row = self._find_file_row(t_path.read_text(encoding="utf-8"), "src/Bootstrap.gs")
        m_s0 = re.search(r"`[0-9a-f]{8}:([0-9a-f]{6})`", base_row)
        self.assertIsNotNone(m_s0)
        s0 = m_s0.group(1)

        bootstrap.write_text(
            "function bootstrapControlPlane() {\n"
            '  const u = "https://mail.google.com//v1";\n'
            "  const retries = 3;\n"
            "  return loadConfig_(retries);\n"
            "}\n",
            encoding="utf-8",
        )
        rc_s3a, _, err_s3a = self._run_cli([str(self.tmp_dir), "--sync"])
        self.assertEqual(rc_s3a, 0, msg=err_s3a)

        after_3a = t_path.read_text(encoding="utf-8")
        row_3a = self._find_file_row(after_3a, "src/Bootstrap.gs")
        m_s1 = re.search(r"`[0-9a-f]{8}:([0-9a-f]{6})`", row_3a)
        self.assertIsNotNone(m_s1)
        s1 = m_s1.group(1)
        self.assertNotEqual(s0, s1)
        self.assertIn(f"[SIG_DRIFT: {s0}->{s1}]", row_3a)

        rc_tri, out_tri, _ = self._run_cli([str(self.tmp_dir), "--triage"])
        self.assertEqual(rc_tri, 0)
        self.assertIn("STALE_HASH", out_tri)
        self.assertIn("src/Bootstrap.gs", out_tri)

        rc_chk_3a, _, err_chk_3a = self._run_cli([str(self.tmp_dir), "--check"])
        self.assertEqual(rc_chk_3a, 2)
        self.assertIn("[SIG_DRIFT:]", err_chk_3a)

        bootstrap.write_text(
            "/**\n"
            " * JSDoc comment added in headless docs pass.\n"
            " */\n"
            "function bootstrapControlPlane() {\n"
            '  const u = "https://mail.google.com//v1";\n'
            "  // why comment added in headless docs pass\n"
            "  const retries = 3;\n"
            "  return loadConfig_(retries);\n"
            "}\n",
            encoding="utf-8",
        )

        cleaned_lines: List[str] = []
        for ln in after_3a.splitlines():
            if ln.strip().startswith("# [SIG_DRIFT:"):
                continue
            if ln.startswith("src/Bootstrap.gs::bootstrapControlPlane ->"):
                ln = re.sub(r"\s*\[#sig:[0-9a-fA-F]{6}\]\s*$", "", ln)
            if ln.startswith("| `src/Bootstrap.gs` "):
                ln = ln.replace(f"[SIG_DRIFT: {s0}->{s1}] Bootstraps control plane.", "Bootstraps control plane with retries.")
            cleaned_lines.append(ln)
        t_path.write_text("\n".join(cleaned_lines) + "\n", encoding="utf-8", newline="\n")

        dec_dir = self.tmp_dir / "docs" / "decisions"
        dec_dir.mkdir(parents=True)
        adr_file = dec_dir / "ADR-018_2026-12-01_Test-Record.md"
        adr_file.write_text(
            "# ADR-018: Test Record\n"
            "**Status:** Implemented\n"
            "\n"
            "## Context\n"
            "Verifies single-table ADR ownership.\n",
            encoding="utf-8",
        )

        legacy_docs_shard = self.tmp_dir / "docs" / "TOKENME.docs.txt"
        legacy_docs_shard.write_text(
            "# TOKENME_VERSION: 2.1\n"
            "# STATE_ROOT: 00000000\n"
            "# ADR_COUNT: 1\n\n"
            "# === [PURPOSE] ===\n"
            "SYSTEM: Legacy docs shard.\n"
            "BOUNDARY: Docs -> Shard.\n"
            "RUNTIME: Docs [#sig:abcdef]\n\n"
            "# === [TOPOLOGY] ===\n"
            "docs/decisions/ADR-018_2026-12-01_Test-Record.md::* -> docs/TOKENME.docs.txt::* : Legacy self edge\n\n"
            "# === [FILES] ===\n"
            "| Path & Span | Archetype & Budget | Hash (`content:struct`) | Deterministic AST / Structural Signature | Declarative Role & Invariants |\n"
            "| :--- | :--- | :--- | :--- | :--- |\n",
            encoding="utf-8",
            newline="\n",
        )

        rc_s4, _, err_s4 = self._run_cli([str(self.tmp_dir), "--sync"])
        self.assertEqual(rc_s4, 0, msg=err_s4)

        final_txt = t_path.read_text(encoding="utf-8")
        self.assertNotIn("[SIG_DRIFT:", final_txt)
        final_boot_row = self._find_file_row(final_txt, "src/Bootstrap.gs")
        self.assertIn("`[L1-L9]`", final_boot_row)
        self.assertIn(f":{s1}`", final_boot_row)
        self.assertIn("Bootstraps control plane with retries.", final_boot_row)

        self.assertIn(
            "`docs/decisions/ADR-018_2026-12-01_Test-Record.md` `[L1-L5]`",
            final_txt,
        )
        files_section = final_txt.split("# === [FILES] ===", 1)[1]
        self.assertNotIn("ADR-018_2026-12-01_Test-Record.md", files_section)
        self.assertFalse(legacy_docs_shard.exists())

        rc_chk_4, out_chk_4, err_chk_4 = self._run_cli([str(self.tmp_dir), "--check"])
        self.assertEqual(rc_chk_4, 0, msg=err_chk_4)
        self.assertIn("CLEAN", out_chk_4)

    def test_04_column4_backtick_migration_immunity(self) -> None:
        (self.tmp_dir / "README.md").write_text(
            "# Intro to `--triage` CLI\n\nOverview prose.\n",
            encoding="utf-8",
        )
        self._run_cli([str(self.tmp_dir), "--init"])
        self._hydrate_all_shards(
            self.tmp_dir,
            topology_edge="README.md::* -> TOKENME.txt::[FILES] : Docs index",
        )
        t_path = self.tmp_dir / "TOKENME.txt"
        lines = []
        for ln in t_path.read_text(encoding="utf-8").splitlines():
            if ln.startswith("| `README.md` "):
                ln = (
                    "| `README.md` `[L1-L50]` | `SPEC_DOC` (<=140 B) | `12345678:abcdef` | "
                    "`secs=Intro to `--triage` CLI` | Existing hydrated role summary. |"
                )
            lines.append(ln)
        t_path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

        rc_sync, _, err_sync = self._run_cli([str(self.tmp_dir), "--sync"])
        self.assertEqual(rc_sync, 0, msg=err_sync)

        readme_row = self._find_file_row(t_path.read_text(encoding="utf-8"), "README.md")
        self.assertIn("Existing hydrated role summary.", readme_row)
        self.assertIn("`secs=Intro to --triage CLI`", readme_row)
        self.assertNotIn("`--triage`", readme_row)

    def test_05_governance_strict_hashing_vs_spec_doc_skeleton_auto_ack(self) -> None:
        readme_p = self.tmp_dir / "README.md"
        readme_p.write_text("# Project Title\n\nInitial prose sentence.\n", encoding="utf-8")

        self._run_cli([str(self.tmp_dir), "--init"])
        self._hydrate_all_shards(
            self.tmp_dir,
            topology_edge="README.md::* -> TOKENME.txt::[FILES] : Docs index",
            role_text="Core project document.",
        )
        self._run_cli([str(self.tmp_dir), "--sync"])
        rc_chk1, _, err_chk1 = self._run_cli([str(self.tmp_dir), "--check"])
        self.assertEqual(rc_chk1, 0, msg=err_chk1)

        agents_p = self.tmp_dir / "AGENTS.md"
        agents_txt = agents_p.read_text(encoding="utf-8")
        agents_p.write_text(agents_txt.replace("clean manifests", "clean shards"), encoding="utf-8")
        readme_p.write_text("# Project Title\n\nUpdated prose sentence.\n", encoding="utf-8")

        rc_sync, _, err_sync = self._run_cli([str(self.tmp_dir), "--sync"])
        self.assertEqual(rc_sync, 0, msg=err_sync)

        synced = (self.tmp_dir / "TOKENME.txt").read_text(encoding="utf-8")
        agents_row = self._find_file_row(synced, "AGENTS.md")
        readme_row = self._find_file_row(synced, "README.md")
        self.assertIn("`GOVERNANCE`", agents_row)
        self.assertIn("[SIG_DRIFT:", agents_row)
        self.assertIn("`SPEC_DOC`", readme_row)
        self.assertNotIn("[SIG_DRIFT:", readme_row)

        rc_ack, _, err_ack = self._run_cli([str(self.tmp_dir), "--ack", "AGENTS.md"])
        self.assertEqual(rc_ack, 0, msg=err_ack)
        rc_chk2, out_chk2, err_chk2 = self._run_cli([str(self.tmp_dir), "--check"])
        self.assertEqual(rc_chk2, 0, msg=err_chk2)
        self.assertIn("CLEAN", out_chk2)


if __name__ == "__main__":
    unittest.main(verbosity=2)

"""
Zero-dependency standard-library unit and integration test suite for tokenme-sync.py (v2.2.0)
verifying ADR-018 polyglot manifest registry, GOVERNANCE archetype, string-safe comment stripping,
stateless [SIG_DRIFT: s0->s1] locks, single-table [ADRS] ownership, empty shard evacuation,
CompiledIgnoreSpec parity, single-pass ADR anchor resolution, and AST/Stage-0 pruning invariance.
"""

from __future__ import annotations

import ast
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

    def test_06_compiled_ignore_spec_equivalence_and_root_anchoring(self) -> None:
        (self.tmp_dir / ".gitignore").write_text(
            "# comment line\n"
            "\n"
            "!keep.py\n"
            "*.min.js\n"
            "package-lock.json\n"
            "*IDR*.md\n"
            "*.py[cod]\n"
            ".agents/decisions-internal/*\n"
            "/build\n"
            "/release_out/\n",
            encoding="utf-8",
        )
        patterns = ts.load_ignore_patterns(self.tmp_dir)
        self.assertEqual(len(patterns), len(set(patterns)))
        self.assertIn("/build", patterns)
        self.assertIn("/release_out", patterns)
        self.assertIn("*IDR*.md", patterns)
        self.assertIn("*.py[cod]", patterns)
        self.assertIn(".agents/decisions-internal/*", patterns)
        self.assertFalse(any(p.startswith("#") or p.startswith("!") for p in patterns))

        spec = ts.compile_ignore_spec(patterns)
        self.assertIsInstance(spec, ts.CompiledIgnoreSpec)
        self.assertNotIn("*/assets/icons/*", ts.DEFAULT_IGNORE_PATTERNS)
        self.assertIsNotNone(spec.path_regex)
        self.assertEqual(spec.path_regex.pattern.count("thumbnails"), 1)
        self.assertEqual(spec.path_regex.pattern.count("raw_dataset"), 1)
        self.assertIn("package-lock.json", spec.exact_names)
        self.assertIn(".min.js", spec.suffixes)
        self.assertIn(".l3.txt", spec.suffixes)

        cases = [
            ("package-lock.json", "package-lock.json", False, True),
            ("web/app.min.js", "app.min.js", False, True),
            ("docs/manual.pdf.l3.txt", "manual.pdf.l3.txt", False, True),
            ("docs/IDR-018_test.md", "IDR-018_test.md", False, True),
            ("docs/TOKENME.docs.txt", "TOKENME.docs.txt", False, True),
            ("pkg/mod.pyc", "mod.pyc", False, True),
            ("pkg/mod.pyo", "mod.pyo", False, True),
            ("pkg/mod.pyd", "mod.pyd", False, True),
            (".agents/decisions-internal/IDR-018.md", "IDR-018.md", False, True),
            (".agents/decisions-internal/note.txt", "note.txt", False, True),
            ("sub/assets/icons/logo.svg", "logo.svg", False, True),
            ("build", "build", False, True),
            ("nested/build", "build", False, False),
            ("release_out", "release_out", True, True),
            ("nested/release_out", "release_out", True, False),
            ("src/app.py", "app.py", False, False),
            ("pkg/mod.py", "mod.py", False, False),
            (".github", ".github", True, False),
            (".github/workflows/ci.yml", "ci.yml", False, False),
        ]
        for rel_path, name, is_dir, expected in cases:
            compiled_res = ts.is_ignored(rel_path, name, is_dir, spec)
            raw_res = ts.is_ignored(rel_path, name, is_dir, patterns)
            self.assertEqual(compiled_res, expected, msg=f"compiled mismatch for {rel_path}")
            self.assertEqual(raw_res, expected, msg=f"raw sequence mismatch for {rel_path}")

    def test_07_single_pass_adr_anchor_resolution_in_topology(self) -> None:
        dec_dir = self.tmp_dir / "docs" / "decisions"
        dec_dir.mkdir(parents=True)
        adr_rel = "docs/decisions/ADR-018_2026-12-01_Anchor-Test.md"
        (self.tmp_dir / adr_rel).write_text(
            "# ADR-018: Anchor Test\n"
            "**Status:** Implemented\n"
            "\n"
            "## 1. Context & Problem Statement\n"
            "Verifies single-pass ADR anchor resolution.\n",
            encoding="utf-8",
        )
        src_dir = self.tmp_dir / "src"
        src_dir.mkdir(parents=True)
        (src_dir / "core.py").write_text(
            "def run(value: int) -> int:\n"
            "    return value + 1\n",
            encoding="utf-8",
        )

        adrs_with_sigs = ts.discover_adr_records(self.tmp_dir, leaf_len=6, include_sigs=True)
        self.assertEqual(len(adrs_with_sigs), 1)
        self.assertIn("[1. Context & Problem Statement]", adrs_with_sigs[0].anchor_sigs)
        self.assertIn("*", adrs_with_sigs[0].anchor_sigs)

        adrs_without_sigs = ts.discover_adr_records(self.tmp_dir, leaf_len=6, include_sigs=False)
        self.assertEqual(len(adrs_without_sigs), 1)
        self.assertEqual(adrs_without_sigs[0].anchor_sigs, {})

        recs, _, _, sig_map = ts.scan_repository(
            self.tmp_dir,
            max_size_bytes=1024 * 1024,
            leaf_len=6,
            dry_run=True,
            adr_records=adrs_with_sigs,
        )
        self.assertNotIn(adr_rel, [r.rel_path for r in recs])
        self.assertIn(adr_rel, sig_map)
        self.assertIn("[1. Context & Problem Statement]", sig_map[adr_rel])
        self.assertEqual(sig_map[adr_rel], adrs_with_sigs[0].anchor_sigs)

        rc_init, _, err_init = self._run_cli([str(self.tmp_dir), "--init"])
        self.assertEqual(rc_init, 0, msg=err_init)
        edge = f"src/core.py::run -> {adr_rel}::[1. Context & Problem Statement] : Implements spec"
        self._hydrate_all_shards(self.tmp_dir, topology_edge=edge)

        rc_sync, _, err_sync = self._run_cli([str(self.tmp_dir), "--sync"])
        self.assertEqual(rc_sync, 0, msg=err_sync)

        tokenme_txt = (self.tmp_dir / "TOKENME.txt").read_text(encoding="utf-8")
        self.assertNotIn("[STALE_EDGE", tokenme_txt)
        self.assertRegex(
            tokenme_txt,
            r"src/core\.py::run -> docs/decisions/ADR-018_2026-12-01_Anchor-Test\.md::\[1\. Context & Problem Statement\] : Implements spec \[#sig:[0-9a-f]{6}\]",
        )
        files_section = tokenme_txt.split("# === [FILES] ===", 1)[1]
        self.assertNotIn("ADR-018_2026-12-01_Anchor-Test.md", files_section)

        rc_chk, out_chk, err_chk = self._run_cli([str(self.tmp_dir), "--check"])
        self.assertEqual(rc_chk, 0, msg=err_chk)
        self.assertIn("CLEAN", out_chk)

    def test_08_python_ast_short_circuit_stage0_pruning_and_sig_invariance(self) -> None:
        small_v1 = (
            "class W:\n"
            "    # @bound ADR-006\n"
            "    def __init__(self, rate: int) -> None:\n"
            "        def inner_init() -> int:\n"
            "            return 1\n"
            "        class LocalBox:\n"
            "            pass\n"
            "        self.rate = rate + inner_init()\n"
            "    def _h(self, x: int) -> int:\n"
            "        def nested_fn(y: int) -> int:\n"
            "            return y\n"
            "        return nested_fn(x)\n"
            "    def r(self, v: int) -> int:\n"
            "        return abs(v)\n"
            "def f(a: int) -> int:\n"
            "    def local_calc() -> int:\n"
            "        return 42\n"
            "    return a + local_calc()\n"
        )
        small_v2 = (
            "# revised header comment\n"
            "class W:\n"
            '    """Updated class docstring."""\n'
            "    # @bound ADR-006\n"
            "    def __init__(self, rate: int) -> None:\n"
            '        """Updated init docstring."""\n'
            "        def inner_init() -> int:\n"
            "            return 999\n"
            "        class LocalBox:\n"
            "            pass\n"
            "        self.rate = rate + inner_init()\n"
            "    def _h(self, x: int) -> int:\n"
            "        # internal comment\n"
            "        def nested_fn(y: int) -> int:\n"
            "            return y\n"
            "        return nested_fn(x)\n"
            "    def r(self, v: int) -> int:\n"
            "        return abs(v)\n"
            "def f(a: int) -> int:\n"
            "    def local_calc() -> int:\n"
            "        return 7\n"
            "    return a + local_calc()\n"
        )

        res_v1 = ts.extract_python_native_symbols("pkg/w.py", small_v1)
        res_v1_pre = ts.extract_python_native_symbols(
            "pkg/w.py", small_v1, precomputed_lines=small_v1.splitlines()
        )
        self.assertEqual(res_v1, res_v1_pre)

        sym_names = [s.name for s in res_v1.symbols]
        self.assertEqual(sym_names, ["W", "W.__init__", "W._h", "W.r", "f"])
        for nested in (
            "inner_init",
            "W.__init__.inner_init",
            "LocalBox",
            "W.__init__.LocalBox",
            "nested_fn",
            "W._h.nested_fn",
            "local_calc",
            "f.local_calc",
        ):
            self.assertNotIn(nested, sym_names)
            self.assertNotIn(nested, res_v1.symbol_sigs)

        init_sym = [s for s in res_v1.symbols if s.name == "W.__init__"][0]
        self.assertEqual(init_sym.bound_adr, "ADR-006")

        tree = ast.parse(small_v1)
        w_node = [n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == "W"][0]
        f_node = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "f"][0]
        self.assertEqual(res_v1.symbol_sigs["W"], ts._compute_ast_node_structural_sig(w_node))
        self.assertEqual(res_v1.symbol_sigs["f"], ts._compute_ast_node_structural_sig(f_node))

        res_v2 = ts.extract_python_native_symbols("pkg/w.py", small_v2)
        self.assertEqual(res_v1.symbol_sigs, res_v2.symbol_sigs)
        self.assertLess(res_v1.effective_loc, 150)
        self.assertIn("._h/1", res_v1.column4_signature)
        self.assertIn(".__init__/1[ADR-006]", res_v1.column4_signature)

        filler = "\n".join(f"    acc = a + {i}" for i in range(155))
        large_py = (
            "class W:\n"
            "    # @bound ADR-006\n"
            "    def __init__(self, rate: int) -> None:\n"
            "        self.rate = rate\n"
            "    def __call__(self) -> int:\n"
            "        return self.rate\n"
            "    def _h(self, x: int) -> int:\n"
            "        return x\n"
            "    def r(self, v: int) -> int:\n"
            "        return abs(v)\n"
            "def f(a: int) -> int:\n"
            f"{filler}\n"
            "    return acc\n"
        )
        res_large = ts.extract_python_native_symbols("pkg/large_w.py", large_py)
        self.assertGreaterEqual(res_large.effective_loc, 150)
        self.assertNotIn("._h", res_large.column4_signature)
        self.assertIn(".__init__/1[ADR-006]", res_large.column4_signature)
        self.assertIn(".__call__/0", res_large.column4_signature)
        self.assertIn(".r/1", res_large.column4_signature)

        all_pub_syms = [
            ts.SymbolSpan(kind="class", name="Svc", start_line=1, end_line=80, arity=0),
            ts.SymbolSpan(kind="def", name="Svc.__init__", start_line=2, end_line=10, arity=0),
            ts.SymbolSpan(kind="def", name="Svc.m1", start_line=11, end_line=20, arity=0),
            ts.SymbolSpan(kind="def", name="Svc.m2", start_line=21, end_line=30, arity=0),
            ts.SymbolSpan(kind="def", name="Svc.m3", start_line=31, end_line=40, arity=0),
            ts.SymbolSpan(kind="def", name="Svc.m4", start_line=41, end_line=50, arity=0),
        ]
        self.assertEqual(
            ts.format_pruned_ast_column(all_pub_syms, b_target=30, effective_loc=80),
            "classes=Svc[5m]",
        )
        many_funcs = [
            ts.SymbolSpan(kind="def", name=f"fn_{i}", start_line=i + 1, end_line=i + 2, arity=1)
            for i in range(10)
        ]
        folded_fns = ts.format_pruned_ast_column(many_funcs, b_target=90, effective_loc=200)
        self.assertIn("+2_more", folded_fns)
        self.assertNotIn(":1-2", folded_fns)

    def test_09_no_tech_debt_concession_banners_and_single_pass_guards(self) -> None:
        sync_src = (Path(__file__).resolve().parent.parent / "tokenme-sync.py").read_text(encoding="utf-8")
        self.assertNotIn("TECH_DEBT_CONCESSION", sync_src)

        root_sh = self.tmp_dir / "TOKENME.txt"
        stale_sh = self.tmp_dir / "sub" / "TOKENME.sub.txt"
        unlisted_sh = self.tmp_dir / "other" / "TOKENME.other.txt"
        stale_sh.parent.mkdir(parents=True, exist_ok=True)
        unlisted_sh.parent.mkdir(parents=True, exist_ok=True)
        root_sh.write_text("# TOKENME_VERSION: 2.2\n", encoding="utf-8")
        stale_sh.write_text("# TOKENME_VERSION: 2.2\n", encoding="utf-8")
        unlisted_sh.write_text("# TOKENME_VERSION: 2.2\n", encoding="utf-8")

        ts.atomic_commit_outputs(
            self.tmp_dir,
            {root_sh: "# TOKENME_VERSION: 2.2\n"},
            clean_stale_shards=True,
            known_existing_shards=[root_sh, stale_sh],
        )
        self.assertTrue(root_sh.is_file())
        self.assertFalse(stale_sh.exists())
        self.assertTrue(unlisted_sh.is_file())

        check_root = self.tmp_dir / "repo_check"
        check_root.mkdir(parents=True)
        (check_root / "app.py").write_text("def main() -> int:\n    return 0\n", encoding="utf-8")
        self.assertEqual(self._run_cli([str(check_root), "--init"])[0], 0)
        self._hydrate_all_shards(
            check_root,
            topology_edge="app.py::main -> TOKENME.txt::[FILES] : Entrypoint",
        )
        self.assertEqual(self._run_cli([str(check_root), "--sync"])[0], 0)
        self.assertEqual(ts.run_integrity_check(check_root, leaf_len=6, root_len=8)[0], 0)

        agents_p = check_root / "AGENTS.md"
        agents_p.write_text(
            agents_p.read_text(encoding="utf-8") + "\n<!-- dormant comment -->\n",
            encoding="utf-8",
        )
        code, errs = ts.run_integrity_check(check_root, leaf_len=6, root_len=8)
        self.assertEqual(code, 2)
        self.assertTrue(any("ADR-014 Single-State Isolation violation" in e for e in errs))

        ignored_dir = check_root / "ignored_sub"
        ignored_dir.mkdir()
        (ignored_dir / "TOKENME.ignored.txt").write_text("# TOKENME_VERSION: 2.2\n", encoding="utf-8")
        (check_root / ".gitignore").write_text("ignored_sub/\n", encoding="utf-8")
        found_shards: List[Path] = []
        ts.scan_repository(
            check_root,
            max_size_bytes=1024 * 1024,
            leaf_len=6,
            dry_run=True,
            discovered_shards=found_shards,
        )
        self.assertEqual(found_shards, [check_root / "TOKENME.txt"])
        harvested_sh, _ = ts.harvest_existing_shards(check_root, shard_paths=found_shards)
        self.assertEqual(list(harvested_sh.keys()), ["TOKENME.txt"])
        walked_shards, _ = ts._find_shards_and_sidecars(check_root, include_sidecars=False)
        self.assertEqual(walked_shards, [check_root / "TOKENME.txt"])


if __name__ == "__main__":
    unittest.main(verbosity=2)

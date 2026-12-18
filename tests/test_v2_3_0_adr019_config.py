from __future__ import annotations

import json
import os
import shutil
import unittest
from pathlib import Path

try:
    from tests.harness import TokenmeTestCase, load_tokenme_sync_module
except ImportError:
    from harness import TokenmeTestCase, load_tokenme_sync_module


ts = load_tokenme_sync_module()


class TokenmeSyncV230ADR019ConfigTestSuite(TokenmeTestCase):
    """Zero-dependency unittest suite verifying ADR-019 .tokenme/config.json control-plane invariants."""

    ts_mod = ts
    tmp_prefix = "tokenme_test_v230_adr019_"

    def _extract_state_root(self, tokenme_text: str) -> str:
        m = ts.STATE_ROOT_PATTERN.search(tokenme_text)
        self.assertIsNotNone(m)
        assert m is not None
        return m.group(2)

    def _extract_adrs_section(self, tokenme_text: str) -> str:
        self.assertIn("# === [ADRS] ===", tokenme_text)
        return tokenme_text.split("# === [ADRS] ===", 1)[1].split("# === [", 1)[0]

    def _extract_files_section(self, tokenme_text: str) -> str:
        self.assertIn("# === [FILES] ===", tokenme_text)
        return tokenme_text.split("# === [FILES] ===", 1)[1].split("# === [", 1)[0]

    def _extract_quarantine_section(self, tokenme_text: str) -> str:
        self.assertIn("# === [QUARANTINE] ===", tokenme_text)
        return tokenme_text.split("# === [QUARANTINE] ===", 1)[1].split("# === [", 1)[0]

    def _find_file_row(
        self, tokenme_text: str, rel_path: str, required: bool = True
    ) -> str:
        return super()._find_file_row(
            self._extract_files_section(tokenme_text), rel_path, required=required
        )

    def test_01_dump_config_roundtrip_and_zero_churn_state_root(self) -> None:
        empty_dir = self.tmp_dir / "empty_uninit"
        empty_dir.mkdir()
        rc_dump, out_dump, err_dump = self._run_cli([str(empty_dir), "--dump-config"])
        self.assertEqual(rc_dump, 0, msg=err_dump)
        self.assertFalse((empty_dir / "TOKENME.txt").exists())
        self.assertFalse((empty_dir / ".tokenme").exists())

        rc_bad_combo, _, _ = self._run_cli([str(empty_dir), "--check", "--staged", "--dump-config"])
        self.assertEqual(rc_bad_combo, 1)

        repo_plain = self.tmp_dir / "repo_plain"
        repo_cfg = self.tmp_dir / "repo_cfg"
        for repo in (repo_plain, repo_cfg):
            repo.mkdir()
            (repo / "app.py").write_bytes(b"def compute(x: int) -> int:\n    return x + 1\n")

        self._write_config(repo_cfg, out_dump.encode("utf-8"))
        loaded = ts.load_repo_config(repo_cfg)
        self.assertTrue(loaded.config_present)
        self.assertEqual(loaded.delta_cfg, {})
        self.assertIsNone(loaded.config_delta_bytes)

        for repo in (repo_plain, repo_cfg):
            rc_init, _, err_init = self._run_cli([str(repo), "--init"])
            self.assertEqual(rc_init, 0, msg=err_init)
            self._hydrate_all_shards(repo)
            rc_sync, _, err_sync = self._run_cli([str(repo), "--sync"])
            self.assertEqual(rc_sync, 0, msg=err_sync)
            rc_chk, _, err_chk = self._run_cli([str(repo), "--check"])
            self.assertEqual(rc_chk, 0, msg=err_chk)

        self.assertFalse((repo_plain / ".tokenme").exists())
        plain_txt = (repo_plain / "TOKENME.txt").read_text(encoding="utf-8")
        cfg_txt = (repo_cfg / "TOKENME.txt").read_text(encoding="utf-8")
        self.assertEqual(self._extract_state_root(plain_txt), self._extract_state_root(cfg_txt))
        self.assertEqual(plain_txt, cfg_txt)

        reformatted_default = (
            "/* block comment header */\n"
            "{\n"
            "  // reordered keys with extra whitespace\n"
            '  "archetypes": {},\n'
            '  "discovery": {"max_file_size_kb": 1024},\n'
            '  "config_version": 2\n'
            "}\n"
        )
        self._write_config(repo_cfg, reformatted_default.encode("utf-8"))
        rc_chk2, _, err_chk2 = self._run_cli([str(repo_cfg), "--check"])
        self.assertEqual(rc_chk2, 0, msg=err_chk2)

        override_v1 = (
            "{\n"
            '  "config_version": 2,\n'
            '  "sharding": {"hop0_split_tokens": 2000, "root_line_ceiling": 180}\n'
            "}\n"
        )
        self._write_config(repo_cfg, override_v1.encode("utf-8"))
        rc_sync_o1, _, err_sync_o1 = self._run_cli([str(repo_cfg), "--sync"])
        self.assertEqual(rc_sync_o1, 0, msg=err_sync_o1)
        sr_o1 = self._extract_state_root((repo_cfg / "TOKENME.txt").read_text(encoding="utf-8"))

        override_v2 = (
            "{\n"
            "  /* multi-line\n     reformatted comment */\n"
            '  "sharding": {\n'
            '    "root_line_ceiling": 180, // inline note\n'
            '    "hop0_split_tokens": 2000\n'
            "  },\n"
            '  "config_version": 2\n'
            "}\n"
        )
        self._write_config(repo_cfg, override_v2.encode("utf-8"))
        rc_chk_o2, _, err_chk_o2 = self._run_cli([str(repo_cfg), "--check"])
        self.assertEqual(rc_chk_o2, 0, msg=err_chk_o2)
        rc_sync_o2, _, err_sync_o2 = self._run_cli([str(repo_cfg), "--sync"])
        self.assertEqual(rc_sync_o2, 0, msg=err_sync_o2)
        sr_o2 = self._extract_state_root((repo_cfg / "TOKENME.txt").read_text(encoding="utf-8"))
        self.assertEqual(sr_o1, sr_o2)

    def test_02_double_quote_jsonc_lexer_and_fail_closed_syntax_gates(self) -> None:
        """Verify JSONC comment stripping, newline preservation, and fail-closed syntax gates.

        Why not assert a trailing-comma line number: CPython <= 3.12 reports
        the closing '}' line (line 6) whereas CPython 3.13 reports the trailing
        ',' line (line 5). An explicit invalid token ('"sharding": @') on line 6
        isolates newline-count preservation across Python 3.9--3.14+.
        """
        tricky_jsonc = (
            "{\n"
            '  "url": "https://example.com//path", // trailing line comment\n'
            '  "block_in_str": "/* keep */",\n'
            '  "hash_in_str": "#hash",\n'
            '  "single_in_str": "\'single\'",\n'
            '  "escaped_quote": "escaped \\" // quote"\n'
            "}\n"
        )
        parsed = ts.parse_jsonc_config_text(tricky_jsonc)
        self.assertEqual(parsed["url"], "https://example.com//path")
        self.assertEqual(parsed["block_in_str"], "/* keep */")
        self.assertEqual(parsed["hash_in_str"], "#hash")
        self.assertEqual(parsed["single_in_str"], "'single'")
        self.assertEqual(parsed["escaped_quote"], 'escaped " // quote')

        bad_line6_jsonc = (
            "{\n"
            "  /* line 2\n"
            "     line 3\n"
            "     line 4 */\n"
            '  "config_version": 2,\n'
            '  "sharding": @\n'
            "}\n"
        )
        with self.assertRaises(ts.ConfigValidationError) as ctx_ln:
            ts.parse_jsonc_config_text(bad_line6_jsonc)
        self.assertIn("line 6", str(ctx_ln.exception))

        with self.assertRaises(ts.ConfigValidationError):
            ts.parse_jsonc_config_text('{"config_version": 2,}\n')

        repo = self.tmp_dir / "syntax_repo"
        repo.mkdir()
        (repo / "mod.py").write_bytes(b"def f() -> int:\n    return 1\n")

        bad_payloads = [
            b'\xef\xbb\xbf{"config_version": 2}\n',
            b'{\n  /* unterminated comment\n  "config_version": 2\n}\n',
            b'{\n  # shell comment\n  "config_version": 2\n}\n',
            b"{'config_version': 2}\n",
            b'{"config_version": 2,}\n',
            b'{"sharding": {"hop_relaxation_alpha": NaN}}\n',
            b'{"sharding": {"hop_relaxation_alpha": Infinity}}\n',
            b'{"config_version": 2, "config_version": 2}\n',
        ]
        for payload in bad_payloads:
            self._write_config(repo, payload)
            rc, _, err = self._run_cli([str(repo), "--init"])
            self.assertEqual(rc, 2, msg=f"Expected Exit 2 for payload {payload!r}, got {rc}: {err}")
            self.assertIn("[CONFIG ERROR]", err)

        sym_repo = self.tmp_dir / "sym_repo"
        sym_repo.mkdir()
        (sym_repo / "mod.py").write_bytes(b"def f() -> int:\n    return 1\n")
        target_cfg = self.tmp_dir / "outside_config.json"
        target_cfg.write_bytes(b'{"config_version": 2}\n')
        (sym_repo / ".tokenme").mkdir()
        link_cfg = sym_repo / ".tokenme" / "config.json"
        try:
            os.symlink(str(target_cfg), str(link_cfg))
        except (OSError, NotImplementedError):
            pass
        else:
            rc_sym_f, _, err_sym_f = self._run_cli([str(sym_repo), "--init"])
            self.assertEqual(rc_sym_f, 2, msg=err_sym_f)

        sym_dir_repo = self.tmp_dir / "sym_dir_repo"
        sym_dir_repo.mkdir()
        (sym_dir_repo / "mod.py").write_bytes(b"def f() -> int:\n    return 1\n")
        real_ctrl = self.tmp_dir / "real_ctrl_dir"
        real_ctrl.mkdir()
        (real_ctrl / "config.json").write_bytes(b'{"config_version": 2}\n')
        try:
            os.symlink(str(real_ctrl), str(sym_dir_repo / ".tokenme"), target_is_directory=True)
        except (OSError, NotImplementedError):
            pass
        else:
            rc_sym_d, _, err_sym_d = self._run_cli([str(sym_dir_repo), "--init"])
            self.assertEqual(rc_sym_d, 2, msg=err_sym_d)

    def test_03_schema_allowlist_type_guards_and_tier_b_deadbands(self) -> None:
        repo = self.tmp_dir / "schema_repo"
        repo.mkdir()
        (repo / "mod.py").write_bytes(b"def f() -> int:\n    return 1\n")

        invalid_configs = [
            {"config_version": 1},
            {"config_version": 3},
            {"config_version": True},
            {"sharding": {"root_line_celing": 150}},
            {"bytes_per_token_safe": 2.8},
            {"plugins": []},
            {"plugins": {"bad_hook": {}}},
            {"remote_manifest": {}},
            {"archetypes": {"state_tiers": {"ROOT_ROUTER": {"unknown_key": 10}}}},
            {"sharding": {"hop0_split_tokens": "1500"}},
            {"sharding": {"hop0_split_tokens": True}},
            {"$schema": 123},
            {"discovery": {"adr_dirs": ["../outside"]}},
            {"discovery": {"adr_dirs": ["/abs"]}},
            {"discovery": {"adr_dirs": [""]}},
            {"discovery": {"extra_ignore_dirs": ["a/b"]}},
            {"discovery": {"max_file_size_kb": 8}},
            {"control_loop": {"hysteresis_merge_ratio": 0.55, "parent_absorption_ratio": 0.65}},
        ]
        for cfg_obj in invalid_configs:
            self._write_config(repo, json.dumps(cfg_obj).encode("utf-8"))
            rc, _, err = self._run_cli([str(repo), "--init"])
            self.assertEqual(rc, 2, msg=f"Expected Exit 2 for {cfg_obj!r}, got {rc}: {err}")
            self.assertIn("[CONFIG ERROR]", err)

        boundary_cfg = {
            "$schema": "https://example.com/tokenme-config.v2.schema.json",
            "config_version": 2,
            "control_loop": {
                "hysteresis_merge_ratio": 0.20,
                "parent_absorption_ratio": 0.35,
            },
        }
        self._write_config(repo, json.dumps(boundary_cfg).encode("utf-8"))
        loaded = ts.load_repo_config(repo)
        self.assertAlmostEqual(loaded.control_loop.hysteresis_merge_ratio, 0.20)
        self.assertAlmostEqual(loaded.control_loop.parent_absorption_ratio, 0.35)
        self.assertNotIn("$schema", loaded.delta_cfg)
        self.assertNotIn("config_version", loaded.delta_cfg)
        self.assertEqual(
            loaded.delta_cfg,
            {"control_loop": {"hysteresis_merge_ratio": 0.2, "parent_absorption_ratio": 0.35}},
        )

    def test_04_longest_suffix_extension_map_interception_and_struct_6hex_coupling(self) -> None:
        repo = self.tmp_dir / "ext_repo"
        repo.mkdir()
        cfg = {
            "config_version": 2,
            "archetypes": {
                "extension_map": {
                    ".schema.json": "DATA_SCHEMA",
                    ".json": "BUILD_CONFIG",
                    ".qmd": "SPEC_DOC",
                    ".policy": "GOVERNANCE",
                    ".txt": "SPEC_DOC",
                    ".md": "DOMAIN_CODE",
                }
            },
        }
        self._write_config(repo, json.dumps(cfg).encode("utf-8"))

        (repo / "api.schema.json").write_bytes(b'{"type": "object", "properties": {"id": {"type": "string"}}}\n')
        (repo / "settings.json").write_bytes(b'{"env": "prod"}\n')
        (repo / "report.qmd").write_bytes(b"# Overview\n\nInitial methodology prose.\n")
        (repo / "rules.policy").write_bytes(b"# Policy\n\nInitial governance clause.\n")
        (repo / "docs" / "decisions").mkdir(parents=True)
        (repo / "docs" / "decisions" / "ADR-001_2026-12-01_Sample.md").write_bytes(
            b"# ADR-001\n\n* **Status:** Accepted\n"
        )
        manual_pdf = repo / "docs" / "manual.pdf"
        manual_pdf.write_bytes(b"%PDF-1.4\n/Type /Page\n%%EOF\n")
        manual_hash = ts.stream_sha256_hex(manual_pdf, length=12)
        (repo / "docs" / "manual.pdf.skim.txt").write_bytes(
            (
                "# TOKENME SKIM SIDECAR\n"
                "# PAYLOAD_FILE: docs/manual.pdf\n"
                f"# PAYLOAD_HASH: {manual_hash}\n"
                "# PAYLOAD_BYTES: 28 | EST_PAGES: 1 | MODALITY: FLAT_PDF\n"
                "# STATUS: HYDRATED\n"
            ).encode("utf-8")
        )

        rc_init, _, err_init = self._run_cli([str(repo), "--init"])
        self.assertEqual(rc_init, 0, msg=err_init)
        self._hydrate_all_shards(
            repo,
            topology_edge="api.schema.json::* -> settings.json::* : Validates runtime schema",
        )
        rc_sync, _, err_sync = self._run_cli([str(repo), "--sync"])
        self.assertEqual(rc_sync, 0, msg=err_sync)
        rc_chk, _, err_chk = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk, 0, msg=err_chk)

        tok_text = (repo / "TOKENME.txt").read_text(encoding="utf-8")
        self.assertIn("`DATA_SCHEMA`", self._find_file_row(tok_text, "api.schema.json"))
        self.assertIn("`BUILD_CONFIG`", self._find_file_row(tok_text, "settings.json"))
        qmd_row_before = self._find_file_row(tok_text, "report.qmd")
        pol_row_before = self._find_file_row(tok_text, "rules.policy")
        self.assertIn("`SPEC_DOC`", qmd_row_before)
        self.assertIn("`GOVERNANCE`", pol_row_before)

        self.assertIn("ADR-001_2026-12-01_Sample.md", tok_text)
        self.assertEqual(
            self._find_file_row(tok_text, "docs/decisions/ADR-001_2026-12-01_Sample.md", required=False),
            "",
        )
        self.assertEqual(self._find_file_row(tok_text, "TOKENME.txt", required=False), "")
        self.assertEqual(self._find_file_row(tok_text, "docs/manual.pdf.skim.txt", required=False), "")
        self.assertEqual(self._find_file_row(tok_text, ".tokenme/config.json", required=False), "")

        (repo / "report.qmd").write_bytes(b"# Overview\n\nExpanded explanatory prose without heading changes.\n")
        (repo / "rules.policy").write_bytes(b"# Policy\n\nAmended mandatory governance clause.\n")
        rc_sync2, _, err_sync2 = self._run_cli([str(repo), "--sync"])
        self.assertEqual(rc_sync2, 0, msg=err_sync2)

        tok_after = (repo / "TOKENME.txt").read_text(encoding="utf-8")
        qmd_row_after = self._find_file_row(tok_after, "report.qmd")
        pol_row_after = self._find_file_row(tok_after, "rules.policy")
        self.assertNotIn("[SIG_DRIFT:", qmd_row_after)
        self.assertNotEqual(qmd_row_before, qmd_row_after)
        self.assertIn("[SIG_DRIFT:", pol_row_after)

    def test_05_partial_state_tiers_budgets_merge_and_bootstrap_propagation(self) -> None:
        repo = self.tmp_dir / "tiers_repo"
        repo.mkdir()
        cfg = {
            "config_version": 2,
            "archetypes": {
                "state_tiers": {
                    "MONOLITHIC_MANIFEST": {
                        "topology_max_edges": 12,
                        "topology_max_bytes": 1000,
                    }
                },
                "budgets": {
                    "DOMAIN_CODE": [40, 20, 150],
                },
            },
        }
        self._write_config(repo, json.dumps(cfg).encode("utf-8"))

        loaded = ts.load_repo_config(repo)
        mono_spec = loaded.archetypes.state_tiers["MONOLITHIC_MANIFEST"]
        self.assertEqual(mono_spec.purpose_max_bytes, 360)
        self.assertEqual(mono_spec.topology_min_edges, 4)
        self.assertEqual(mono_spec.topology_max_edges, 12)
        self.assertEqual(mono_spec.topology_max_bytes, 1000)

        mod_lines = [f"def fn_{i}(v: int) -> int:\n    return v + {i}\n" for i in range(10)]
        (repo / "mod.py").write_bytes("\n".join(mod_lines).encode("utf-8"))
        (repo / "sink.py").write_bytes(b"def run(v: int) -> int:\n    return v * 2\n")

        rc_init, _, err_init = self._run_cli([str(repo), "--init"])
        self.assertEqual(rc_init, 0, msg=err_init)
        init_txt = (repo / "TOKENME.txt").read_text(encoding="utf-8")
        self.assertIn("TARGET_EDGES=4..12 | MAX_BYTES=1000", init_txt)
        self.assertIn("`DOMAIN_CODE` (<=140 B)", self._find_file_row(init_txt, "mod.py"))

        ten_edges = "\n".join(
            f"mod.py::fn_{i} -> sink.py::run : Dispatches pipeline step {i}" for i in range(10)
        )
        self._hydrate_all_shards(repo, topology_edge=ten_edges)

        rc_sync, out_sync, err_sync = self._run_cli([str(repo), "--sync"])
        self.assertEqual(rc_sync, 0, msg=err_sync)
        self.assertNotIn("BUDGET_OVERAGE", out_sync + err_sync)

        rc_tri, out_tri, err_tri = self._run_cli([str(repo), "--triage"])
        self.assertEqual(rc_tri, 0, msg=err_tri)
        self.assertNotIn("BUDGET_OVERAGE", out_tri + err_tri)

        rc_chk, out_chk, err_chk = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk, 0, msg=err_chk)
        self.assertNotIn("BUDGET_OVERAGE", out_chk + err_chk)

    def test_06_sharding_line_ceilings_additive_ignores_and_cli_precedence(self) -> None:
        """Verify sharding thresholds, additive ignore rules, and --adr-dir CLI precedence.

        Why not assert ADR membership against the whole manifest text: Markdown
        files outside active ADR directories legitimately index as SPEC_DOC rows
        inside '# === [FILES] ===', so ADR assertions must slice '# === [ADRS] ==='.
        """
        shard_repo = self.tmp_dir / "shard_repo"
        shard_repo.mkdir()
        self._write_config(
            shard_repo,
            json.dumps(
                {
                    "config_version": 2,
                    "sharding": {
                        "shard_trigger_symbols": 12,
                        "dir_projected_line_ceiling": 25,
                    },
                    "discovery": {
                        "extra_ignore_dirs": ["scratch"],
                        "extra_ignore_patterns": ["*.tmp"],
                    },
                }
            ).encode("utf-8"),
        )
        (shard_repo / "pkg_sym").mkdir()
        (shard_repo / "pkg_sym" / "a.py").write_bytes(
            "\n".join(f"def fa_{i}() -> int:\n    return {i}\n" for i in range(8)).encode("utf-8")
        )
        (shard_repo / "pkg_sym" / "b.py").write_bytes(
            "\n".join(f"def fb_{i}() -> int:\n    return {i}\n" for i in range(8)).encode("utf-8")
        )
        (shard_repo / "pkg_lines").mkdir()
        for i in range(26):
            (shard_repo / "pkg_lines" / f"f_{i:02d}.txt").write_bytes(
                f"line item {i}\n".encode("utf-8")
            )
        (shard_repo / "scratch").mkdir()
        (shard_repo / "scratch" / "ignored_mod.py").write_bytes(b"def skip() -> int:\n    return 0\n")
        (shard_repo / "src").mkdir()
        (shard_repo / "src" / "scratch").write_bytes(b"keep regular file matching ignored dir name\n")
        (shard_repo / "notes.tmp").write_bytes(b"temporary file excluded by pattern\n")

        rc_init, _, err_init = self._run_cli([str(shard_repo), "--init"])
        self.assertEqual(rc_init, 0, msg=err_init)
        self.assertTrue((shard_repo / "pkg_sym" / "TOKENME.pkg_sym.txt").is_file())
        self.assertTrue((shard_repo / "pkg_lines" / "TOKENME.pkg_lines.txt").is_file())

        root_txt = (shard_repo / "TOKENME.txt").read_text(encoding="utf-8")
        self.assertIn("SYMBOL_COUNT(16)", root_txt)
        self.assertIn("DIR_LINE_CEILING(26L)", root_txt)
        self.assertNotEqual(self._find_file_row(root_txt, "src/scratch", required=False), "")
        self.assertEqual(self._find_file_row(root_txt, "scratch/ignored_mod.py", required=False), "")
        self.assertEqual(self._find_file_row(root_txt, "notes.tmp", required=False), "")
        self.assertEqual(self._find_file_row(root_txt, ".tokenme/config.json", required=False), "")

        cli_repo = self.tmp_dir / "cli_prec_repo"
        cli_repo.mkdir()
        self._write_config(
            cli_repo,
            json.dumps(
                {
                    "config_version": 2,
                    "discovery": {
                        "max_file_size_kb": 32,
                        "adr_dirs": ["decisions/arch", "decisions/sec"],
                    },
                }
            ).encode("utf-8"),
        )
        (cli_repo / "decisions" / "arch").mkdir(parents=True)
        (cli_repo / "decisions" / "sec").mkdir(parents=True)
        (cli_repo / "alt_adrs").mkdir()
        (cli_repo / "decisions" / "arch" / "ADR-001_2026-12-01_Arch.md").write_bytes(
            b"# ADR-001\n\n* **Status:** Accepted\n"
        )
        (cli_repo / "decisions" / "sec" / "ADR-002_2026-12-02_Sec.md").write_bytes(
            b"# ADR-002\n\n* **Status:** Accepted\n"
        )
        (cli_repo / "alt_adrs" / "ADR-003_2026-12-03_Alt.md").write_bytes(
            b"# ADR-003\n\n* **Status:** Accepted\n"
        )
        (cli_repo / "medium.txt").write_bytes(("x" * 6144 + "\n").encode("utf-8"))

        rc_ci, _, err_ci = self._run_cli([str(cli_repo), "--init"])
        self.assertEqual(rc_ci, 0, msg=err_ci)
        ci_txt = (cli_repo / "TOKENME.txt").read_text(encoding="utf-8")
        ci_adrs = self._extract_adrs_section(ci_txt)
        self.assertIn("# ADR_COUNT: 2", ci_txt)
        self.assertIn("ADR-001_2026-12-01_Arch.md", ci_adrs)
        self.assertIn("ADR-002_2026-12-02_Sec.md", ci_adrs)
        self.assertNotIn("ADR-003_2026-12-03_Alt.md", ci_adrs)
        self.assertNotEqual(
            self._find_file_row(ci_txt, "alt_adrs/ADR-003_2026-12-03_Alt.md", required=False),
            "",
        )
        self.assertNotEqual(self._find_file_row(ci_txt, "medium.txt", required=False), "")

        delta_before = ts.load_repo_config(cli_repo).delta_cfg
        rc_co, _, err_co = self._run_cli(
            [str(cli_repo), "--sync", "--max-size-kb", "4", "--adr-dir", "alt_adrs"]
        )
        self.assertEqual(rc_co, 0, msg=err_co)
        co_txt = (cli_repo / "TOKENME.txt").read_text(encoding="utf-8")
        co_adrs = self._extract_adrs_section(co_txt)
        self.assertIn("# ADR_COUNT: 1", co_txt)
        self.assertIn("ADR-003_2026-12-03_Alt.md", co_adrs)
        self.assertNotIn("ADR-001_2026-12-01_Arch.md", co_adrs)
        self.assertNotIn("ADR-002_2026-12-02_Sec.md", co_adrs)
        self.assertNotEqual(
            self._find_file_row(co_txt, "decisions/arch/ADR-001_2026-12-01_Arch.md", required=False),
            "",
        )
        self.assertEqual(self._find_file_row(co_txt, "medium.txt", required=False), "")
        co_quarantine = self._extract_quarantine_section(co_txt)
        self.assertIn("medium.txt", co_quarantine)
        self.assertIn("OversizeText", co_quarantine)
        self.assertEqual(ts.load_repo_config(cli_repo).delta_cfg, delta_before)

        def_adr_repo = self.tmp_dir / "default_adr_priority"
        (def_adr_repo / "docs" / "adr").mkdir(parents=True)
        (def_adr_repo / "docs" / "decisions").mkdir(parents=True)
        (def_adr_repo / "docs" / "adr" / "ADR-001_2026-12-01_Primary.md").write_bytes(
            b"# ADR-001\n\n* **Status:** Accepted\n"
        )
        (def_adr_repo / "docs" / "decisions" / "ADR-002_2026-12-02_Fallback.md").write_bytes(
            b"# ADR-002\n\n* **Status:** Accepted\n"
        )
        (def_adr_repo / "app.py").write_bytes(b"def main() -> int:\n    return 0\n")
        self._write_config(
            def_adr_repo,
            json.dumps({"discovery": {"adr_dirs": ["docs/adr", "docs/decisions"]}}).encode("utf-8"),
        )
        rc_da, _, err_da = self._run_cli([str(def_adr_repo), "--init"])
        self.assertEqual(rc_da, 0, msg=err_da)
        da_txt = (def_adr_repo / "TOKENME.txt").read_text(encoding="utf-8")
        da_adrs = self._extract_adrs_section(da_txt)
        self.assertIn("# ADR_COUNT: 1", da_txt)
        self.assertIn("ADR-001_2026-12-01_Primary.md", da_adrs)
        self.assertNotIn("ADR-002_2026-12-02_Fallback.md", da_adrs)
        self.assertNotEqual(
            self._find_file_row(da_txt, "docs/decisions/ADR-002_2026-12-02_Fallback.md", required=False),
            "",
        )

    def test_07_semantic_delta_state_root_drift_detection(self) -> None:
        norm_repo = self.tmp_dir / "mb_norm_repo"
        norm_repo.mkdir()
        self._write_config(
            norm_repo,
            b'{"config_version": 2, "discovery": {"cold_flat_pdf_max_mb": 5.0}}\n',
        )
        norm_cfg = ts.load_repo_config(norm_repo)
        self.assertEqual(norm_cfg.delta_cfg, {})
        self.assertIsNone(norm_cfg.config_delta_bytes)

        repo = self.tmp_dir / "drift_repo"
        repo.mkdir()
        (repo / "app.py").write_bytes(b"def run(v: int) -> int:\n    return v + 1\n")
        self._write_config(
            repo,
            json.dumps({"config_version": 2, "sharding": {"hop0_split_tokens": 2000}}).encode("utf-8"),
        )
        self.assertEqual(self._run_cli([str(repo), "--init"])[0], 0)
        self._hydrate_all_shards(repo)
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        self.assertEqual(self._run_cli([str(repo), "--check"])[0], 0)

        self._write_config(
            repo,
            json.dumps({"config_version": 2, "sharding": {"hop0_split_tokens": 2200}}).encode("utf-8"),
        )
        rc_drift, _, err_drift = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_drift, 2, msg=err_drift)
        self.assertIn("Root STATE_ROOT mismatch", err_drift)

        rc_reseal, _, err_reseal = self._run_cli([str(repo), "--sync"])
        self.assertEqual(rc_reseal, 0, msg=err_reseal)
        rc_clean, _, err_clean = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_clean, 0, msg=err_clean)

    def test_08_git_tracking_exit1_gate_and_dirty_config_triage_advisory(self) -> None:
        nogit_repo = self.tmp_dir / "nogit_repo"
        nogit_repo.mkdir()
        (nogit_repo / "app.py").write_bytes(b"def run() -> int:\n    return 1\n")
        self._write_config(
            nogit_repo,
            json.dumps({"config_version": 2, "sharding": {"hop0_split_tokens": 2000}}).encode("utf-8"),
        )
        rc_ng_i, _, err_ng_i = self._run_cli([str(nogit_repo), "--init"])
        self.assertEqual(rc_ng_i, 0, msg=err_ng_i)
        self._hydrate_all_shards(nogit_repo)
        rc_ng_s, _, err_ng_s = self._run_cli([str(nogit_repo), "--sync"])
        self.assertEqual(rc_ng_s, 0, msg=err_ng_s)
        self.assertNotIn("CONFIG_UNTRACKED", err_ng_s)
        self.assertNotIn("CONFIG_GITIGNORED", err_ng_s)
        rc_ng_c, _, err_ng_c = self._run_cli([str(nogit_repo), "--check"])
        self.assertEqual(rc_ng_c, 0, msg=err_ng_c)

        if shutil.which("git") is None:
            self.skipTest("git executable not available in environment.")

        git_repo = self.tmp_dir / "git_cfg_repo"
        git_repo.mkdir()
        self._init_git_repo(git_repo)
        (git_repo / "app.py").write_bytes(b"def run() -> int:\n    return 1\n")
        self._git(git_repo, ["add", "app.py"])
        self._git(git_repo, ["commit", "-m", "initial"])

        cfg_bytes = json.dumps(
            {"config_version": 2, "sharding": {"hop0_split_tokens": 2000}}, indent=2
        ).encode("utf-8") + b"\n"
        self._write_config(git_repo, cfg_bytes)

        rc_gi, _, err_gi = self._run_cli([str(git_repo), "--init"])
        self.assertEqual(rc_gi, 0, msg=err_gi)
        self._hydrate_all_shards(git_repo)

        rc_gs_untr, _, err_gs_untr = self._run_cli([str(git_repo), "--sync"])
        self.assertEqual(rc_gs_untr, 0, msg=err_gs_untr)
        self.assertIn("[WARN: CONFIG_UNTRACKED]", err_gs_untr)

        rc_gc_untr, _, err_gc_untr = self._run_cli([str(git_repo), "--check"])
        self.assertEqual(rc_gc_untr, 1, msg=err_gc_untr)
        self.assertIn("[FAIL: CONFIG_UNTRACKED_OR_IGNORED]", err_gc_untr)

        (git_repo / ".gitignore").write_bytes(b".tokenme/\n")
        rc_gs_ign, _, err_gs_ign = self._run_cli([str(git_repo), "--sync"])
        self.assertEqual(rc_gs_ign, 0, msg=err_gs_ign)
        self.assertIn("[WARN: CONFIG_GITIGNORED]", err_gs_ign)

        rc_gc_ign, _, err_gc_ign = self._run_cli([str(git_repo), "--check"])
        self.assertEqual(rc_gc_ign, 1, msg=err_gc_ign)
        self.assertIn("[FAIL: CONFIG_UNTRACKED_OR_IGNORED]", err_gc_ign)

        (git_repo / ".gitignore").write_bytes(b"*.log\n")
        self._git(git_repo, ["add", ".gitignore", ".tokenme/config.json"])
        rc_gs_prep, _, err_gs_prep = self._run_cli([str(git_repo), "--sync"])
        self.assertEqual(rc_gs_prep, 0, msg=err_gs_prep)
        self.assertNotIn("[WARN: CONFIG_", err_gs_prep)
        self._hydrate_all_shards(git_repo)
        rc_gs_ok, _, err_gs_ok = self._run_cli([str(git_repo), "--sync"])
        self.assertEqual(rc_gs_ok, 0, msg=err_gs_ok)
        self.assertNotIn("[WARN: CONFIG_", err_gs_ok)
        self._git(git_repo, ["add", ".gitignore", ".tokenme/config.json", "AGENTS.md", "TOKENME.txt"])
        self._git(git_repo, ["commit", "-m", "track config and manifests"])

        rc_gc_ok, _, err_gc_ok = self._run_cli([str(git_repo), "--check"])
        self.assertEqual(rc_gc_ok, 0, msg=err_gc_ok)
        rc_tri_clean, out_tri_clean, err_tri_clean = self._run_cli([str(git_repo), "--triage"])
        self.assertEqual(rc_tri_clean, 0, msg=err_tri_clean)
        self.assertNotIn("CONFIG_MODIFIED (ADVISORY)", out_tri_clean)

        self._write_config(git_repo, b"// local unstaged edit\n" + cfg_bytes)
        rc_tri_dirty, out_tri_dirty, err_tri_dirty = self._run_cli([str(git_repo), "--triage"])
        self.assertEqual(rc_tri_dirty, 0, msg=err_tri_dirty)
        self.assertIn("CONFIG_MODIFIED (ADVISORY)", out_tri_dirty)


if __name__ == "__main__":
    unittest.main(verbosity=2)

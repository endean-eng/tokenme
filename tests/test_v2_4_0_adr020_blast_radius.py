"""Zero-dependency unittest suite verifying ADR-020 v2.4.0 blast-radius indexing and sharding."""

from __future__ import annotations

import json
import shutil
import unittest
from pathlib import Path
from typing import List, Tuple

try:
    from tests.harness import TokenmeTestCase, load_tokenme_sync_module
except ImportError:
    from harness import TokenmeTestCase, load_tokenme_sync_module


ts = load_tokenme_sync_module()


class TokenmeSyncV240ADR020BlastRadiusTestSuite(TokenmeTestCase):
    ts_mod = ts
    tmp_prefix = "tokenme_test_v240_adr020_"

    def _find_adr_row(self, text: str, rel_posix: str) -> str:
        prefix = f"{rel_posix} | "
        for line in text.splitlines():
            stripped = line.strip()
            if stripped.startswith(prefix):
                return stripped
        self.fail(f"Could not locate ADR row for `{rel_posix}` in manifest.")
        return ""

    def _split_adr_row(self, row: str) -> List[str]:
        parts = [c.strip() for c in row.split("|", 4)]
        self.assertEqual(len(parts), 5, msg=f"Expected 5 columns in ADR row: {row}")
        return parts

    def test_01_tier1_multidialect_scraping_and_header_precedence(self) -> None:
        repo = self.tmp_dir / "t1_repo"
        dec_dir = repo / "docs" / "decisions"
        dec_dir.mkdir(parents=True)
        (repo / "app.py").write_bytes(b"def main() -> int:\n    return 0\n")

        (dec_dir / "ADR-001_2026-12-01_Bullet-Dialect.md").write_bytes(
            (
                "# ADR-001: Bullet Dialect\n\n"
                "* **Status:** Implemented\n"
                "* **Supersedes / Refines:** Preserves ADR-000; Extends ADR-002\n"
                "* **Touchpoints:** `tokenme-sync.py`, `STATE_ROOT`, `--check`\n\n"
                "### 1. Context & Problem Statement\n"
                "* **Touchpoints:** `body_ignored.py`\n"
            ).encode("utf-8")
        )
        (dec_dir / "ADR-002_2026-12-02_Table-Dialect.md").write_bytes(
            (
                "# ADR-002: Table Dialect\n\n"
                "| Field | Value |\n"
                "| :--- | :--- |\n"
                "| **Status** | Accepted |\n"
                "| **Supersedes** | ADR-001 |\n"
                "| **Touchpoints** | `src/engine.py`, `Engine.run()` |\n\n"
                "## 1. Context\n"
                "Table metadata specimen.\n"
            ).encode("utf-8")
        )
        (dec_dir / "ADR-003_2026-12-03_Yaml-Inline.md").write_bytes(
            (
                "---\n"
                "status: Proposed\n"
                "supersedes: [ADR-001]\n"
                "extends: [002]\n"
                'touchpoints: [src/router.py, "--triage"]\n'
                "---\n"
                "# ADR-003: YAML Inline\n"
            ).encode("utf-8")
        )
        (dec_dir / "ADR-004_2026-12-04_Yaml-List.md").write_bytes(
            (
                "---\n"
                "status: Accepted\n"
                "extends:\n"
                "  - ADR-002\n"
                "touchpoints:\n"
                "  - .tokenme/config.json\n"
                "  - load_repo_config()\n"
                "---\n"
                "# ADR-004: YAML List\n"
            ).encode("utf-8")
        )
        (dec_dir / "ADR-005_2026-12-05_Nygard-Classic.md").write_bytes(
            (
                "# 5. Classic Nygard Record\n\n"
                "## Status\n\n"
                "Accepted\n\n"
                "Superseded by ADR-0007\n\n"
                "## Context\n\n"
                "Historic record.\n"
            ).encode("utf-8")
        )

        rc_i, _, err_i = self._run_cli([str(repo), "--init"])
        self.assertEqual(rc_i, 0, msg=err_i)
        self._hydrate_all_shards(
            repo,
            topology_edge="app.py::main -> TOKENME.txt::[FILES] : Entrypoint",
            hydrate_adr_touchpoints=False,
        )
        rc_s, _, err_s = self._run_cli([str(repo), "--sync"])
        self.assertEqual(rc_s, 0, msg=err_s)
        rc_c, out_c, err_c = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_c, 0, msg=err_c)
        self.assertIn("CLEAN", out_c)

        tok_txt = (repo / "TOKENME.txt").read_text(encoding="utf-8")
        self.assertNotIn("[AGENT_POPULATE_TOUCHPOINTS]", tok_txt)
        self.assertNotIn("ADR_TOUCHPOINTS", tok_txt)

        r1 = self._split_adr_row(self._find_adr_row(tok_txt, "docs/decisions/ADR-001_2026-12-01_Bullet-Dialect.md"))
        self.assertEqual(len(r1[1]), 8)
        self.assertEqual(r1[2], "Implemented")
        self.assertEqual(r1[3], "Ext:002;Pres:000")
        self.assertEqual(r1[4], "tokenme-sync.py, STATE_ROOT, --check")

        r2 = self._split_adr_row(self._find_adr_row(tok_txt, "docs/decisions/ADR-002_2026-12-02_Table-Dialect.md"))
        self.assertEqual(r2[2], "Accepted")
        self.assertEqual(r2[3], "Sup:001")
        self.assertEqual(r2[4], "src/engine.py, Engine.run()")

        r3 = self._split_adr_row(self._find_adr_row(tok_txt, "docs/decisions/ADR-003_2026-12-03_Yaml-Inline.md"))
        self.assertEqual(r3[2], "Proposed")
        self.assertEqual(r3[3], "Sup:001;Ext:002")
        self.assertEqual(r3[4], "src/router.py, --triage")

        r4 = self._split_adr_row(self._find_adr_row(tok_txt, "docs/decisions/ADR-004_2026-12-04_Yaml-List.md"))
        self.assertEqual(r4[2], "Accepted")
        self.assertEqual(r4[3], "Ext:002")
        self.assertEqual(r4[4], ".tokenme/config.json, load_repo_config()")

        r5 = self._split_adr_row(self._find_adr_row(tok_txt, "docs/decisions/ADR-005_2026-12-05_Nygard-Classic.md"))
        self.assertEqual(r5[2], "Superseded")
        self.assertEqual(r5[3], "SupBy:0007")
        self.assertEqual(r5[4], "[INACTIVE -> ADR-0007]")

        adr6 = dec_dir / "ADR-006_2026-12-06_Precedence.md"
        adr6.write_bytes(b"# ADR-006: Precedence\n\n* **Status:** Accepted\n\n## 1. Context\nLegacy body.\n")
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        t_path = repo / "TOKENME.txt"
        t_path.write_bytes(
            t_path.read_text(encoding="utf-8")
            .replace("[AGENT_POPULATE_TOUCHPOINTS]", "cached/old.py")
            .encode("utf-8")
        )
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        r6_cached = self._split_adr_row(
            self._find_adr_row(t_path.read_text(encoding="utf-8"), "docs/decisions/ADR-006_2026-12-06_Precedence.md")
        )
        self.assertEqual(r6_cached[4], "cached/old.py")

        adr6.write_bytes(
            b"# ADR-006: Precedence\n\n* **Status:** Accepted\n* **Touchpoints:** `header/new.py`, `NEW_CONST`\n\n## 1. Context\nLegacy body.\n"
        )
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        r6_hdr = self._split_adr_row(
            self._find_adr_row(t_path.read_text(encoding="utf-8"), "docs/decisions/ADR-006_2026-12-06_Precedence.md")
        )
        self.assertEqual(r6_hdr[4], "header/new.py, NEW_CONST")
        self.assertEqual(self._run_cli([str(repo), "--check"])[0], 0)

    def test_02_b_strip_touchpoint_invariance_and_body_sensitivity(self) -> None:
        repo = self.tmp_dir / "t2_repo"
        dec_dir = repo / "docs" / "decisions"
        dec_dir.mkdir(parents=True)
        (repo / "app.py").write_bytes(b"def run() -> int:\n    return 1\n")

        adr_a = dec_dir / "ADR-001_2026-12-01_Dialect-A.md"
        adr_b = dec_dir / "ADR-002_2026-12-02_Dialect-B.md"
        adr_a.write_bytes(
            (
                "# ADR-001: Dialect A\n\n"
                "* **Status:** Accepted\n"
                "* **Touchpoints:** `src/a.py`, `LIMIT_A`\n\n"
                "## 1. Context\n"
                "Guardband requires x <= 10.\n\n"
                "## 2. Example\n"
                "* **Touchpoints:** `body_example_v1.py`\n"
            ).encode("utf-8")
        )
        adr_b.write_bytes(
            (
                "---\n"
                "status: Accepted\n"
                "touchpoints:\n"
                "  - src/b.py\n"
                "  - LIMIT_B\n"
                "---\n"
                "# ADR-002: Dialect B\n\n"
                "## 1. Context\n"
                "Stable decision text.\n"
            ).encode("utf-8")
        )

        self.assertEqual(self._run_cli([str(repo), "--init"])[0], 0)
        self._hydrate_all_shards(
            repo,
            topology_edge="app.py::run -> TOKENME.txt::[FILES] : Entrypoint",
            hydrate_adr_touchpoints=False,
        )
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)

        t_path = repo / "TOKENME.txt"
        txt0 = t_path.read_text(encoding="utf-8")
        ra0 = self._split_adr_row(self._find_adr_row(txt0, "docs/decisions/ADR-001_2026-12-01_Dialect-A.md"))
        rb0 = self._split_adr_row(self._find_adr_row(txt0, "docs/decisions/ADR-002_2026-12-02_Dialect-B.md"))
        self.assertEqual(len(ra0[1]), 8)
        self.assertEqual(len(rb0[1]), 8)

        adr_a.write_bytes(
            (
                "# ADR-001: Dialect A\n\n"
                "* **Status:** Accepted\n"
                "* **Touchpoints:** `src/a.py`, `src/a2.py`, `LIMIT_A`\n\n"
                "## 1. Context\n"
                "Guardband requires x <= 10.\n\n"
                "## 2. Example\n"
                "* **Touchpoints:** `body_example_v1.py`\n"
            ).encode("utf-8")
        )
        adr_b.write_bytes(
            (
                "---\n"
                "status: Accepted\n"
                "touchpoints:\n"
                "  - src/b.py\n"
                "  - src/b2.py\n"
                "  - LIMIT_B\n"
                "---\n"
                "# ADR-002: Dialect B\n\n"
                "## 1. Context\n"
                "Stable decision text.\n"
            ).encode("utf-8")
        )
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        txt1 = t_path.read_text(encoding="utf-8")
        ra1 = self._split_adr_row(self._find_adr_row(txt1, "docs/decisions/ADR-001_2026-12-01_Dialect-A.md"))
        rb1 = self._split_adr_row(self._find_adr_row(txt1, "docs/decisions/ADR-002_2026-12-02_Dialect-B.md"))
        self.assertEqual(ra1[1], ra0[1])
        self.assertEqual(rb1[1], rb0[1])
        self.assertEqual(ra1[4], "src/a.py, src/a2.py, LIMIT_A")
        self.assertEqual(rb1[4], "src/b.py, src/b2.py, LIMIT_B")

        adr_a.write_bytes(
            (
                "# ADR-001: Dialect A\n\n"
                "* **Status:** Accepted\n"
                "* **Touchpoints:** `src/a.py`, `src/a2.py`, `LIMIT_A`\n\n"
                "## 1. Context\n"
                "Guardband requires x < 10.\n\n"
                "## 2. Example\n"
                "* **Touchpoints:** `body_example_v1.py`\n"
            ).encode("utf-8")
        )
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        ra2 = self._split_adr_row(
            self._find_adr_row(t_path.read_text(encoding="utf-8"), "docs/decisions/ADR-001_2026-12-01_Dialect-A.md")
        )
        self.assertNotEqual(ra2[1], ra1[1])

        adr_a.write_bytes(
            (
                "# ADR-001: Dialect A\n\n"
                "* **Status:** Accepted\n"
                "* **Touchpoints:** `src/a.py`, `src/a2.py`, `LIMIT_A`\n\n"
                "## 1. Context\n"
                "Guardband requires x < 10.\n\n"
                "## 2. Example\n"
                "* **Touchpoints:** `body_example_v2.py`\n"
            ).encode("utf-8")
        )
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        ra3 = self._split_adr_row(
            self._find_adr_row(t_path.read_text(encoding="utf-8"), "docs/decisions/ADR-001_2026-12-01_Dialect-A.md")
        )
        self.assertNotEqual(ra3[1], ra2[1])

    def test_03_tier2_fallback_cache_hit_adr_drift_triage_and_ack(self) -> None:
        repo = self.tmp_dir / "t3_repo"
        adr_dir = repo / "docs" / "adr"
        adr_dir.mkdir(parents=True)
        (repo / "app.py").write_bytes(b"def auth() -> bool:\n    return True\n")
        legacy_adr = adr_dir / "0007-legacy-jwt.md"
        legacy_rel = "docs/adr/0007-legacy-jwt.md"
        legacy_adr.write_bytes(
            b"# 7. Legacy JWT Rotation\n\n## Status\n\nAccepted\n\n## Context\n\nRotate keys every 24h.\n"
        )

        self.assertEqual(self._run_cli([str(repo), "--init"])[0], 0)
        self._hydrate_all_shards(
            repo,
            topology_edge="app.py::auth -> TOKENME.txt::[FILES] : Auth hook",
            hydrate_adr_touchpoints=False,
        )
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)

        t_path = repo / "TOKENME.txt"
        cold_txt = t_path.read_text(encoding="utf-8")
        self.assertIn("[AGENT_POPULATE_TOUCHPOINTS]", cold_txt)
        self.assertIn("# [BOOTSTRAP_REQUIRED: ADR_TOUCHPOINTS", cold_txt)

        rc_t1, out_t1, err_t1 = self._run_cli([str(repo), "--triage"])
        self.assertEqual(rc_t1, 0, msg=err_t1)
        self.assertIn("UNFILLED_BOOTSTRAP", out_t1)
        self.assertIn(legacy_rel, out_t1)

        rc_bad_ack, _, err_bad_ack = self._run_cli([str(repo), "--ack", legacy_rel])
        self.assertEqual(rc_bad_ack, 2)
        self.assertIn("[ACK REJECTED]", err_bad_ack)

        rc_chk1, _, err_chk1 = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk1, 1, msg=err_chk1)
        self.assertIn("[FAIL: UNFILLED_ADR_TOUCHPOINTS]", err_chk1)

        t_path.write_bytes(
            cold_txt.replace("[AGENT_POPULATE_TOUCHPOINTS]", "src/auth/jwt.py, AUTH_TTL").encode("utf-8")
        )
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        hydrated_txt = t_path.read_text(encoding="utf-8")
        self.assertNotIn("ADR_TOUCHPOINTS", hydrated_txt)
        r_hyd = self._split_adr_row(self._find_adr_row(hydrated_txt, legacy_rel))
        old_hash = r_hyd[1]
        self.assertEqual(r_hyd[4], "src/auth/jwt.py, AUTH_TTL")
        self.assertEqual(self._run_cli([str(repo), "--check"])[0], 0)

        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        r_hyd2 = self._split_adr_row(self._find_adr_row(t_path.read_text(encoding="utf-8"), legacy_rel))
        self.assertEqual(r_hyd2[4], "src/auth/jwt.py, AUTH_TTL")
        self.assertEqual(self._run_cli([str(repo), "--check"])[0], 0)

        legacy_adr.write_bytes(
            b"# 7. Legacy JWT Rotation\n\n## Status\n\nAccepted\n\n## Context\n\nRotate keys every 12h.\n"
        )
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        drifted_txt = t_path.read_text(encoding="utf-8")
        r_drift = self._split_adr_row(self._find_adr_row(drifted_txt, legacy_rel))
        new_hash = r_drift[1]
        self.assertNotEqual(old_hash, new_hash)
        self.assertEqual(r_drift[4], f"[ADR_DRIFT: {old_hash}->{new_hash}] src/auth/jwt.py, AUTH_TTL")

        rc_t2, out_t2, err_t2 = self._run_cli([str(repo), "--triage"])
        self.assertEqual(rc_t2, 0, msg=err_t2)
        self.assertIn("ADR_DRIFT", out_t2)
        self.assertIn(legacy_rel, out_t2)

        rc_chk2, _, err_chk2 = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk2, 1, msg=err_chk2)
        self.assertIn("[FAIL: ADR_DRIFT]", err_chk2)

        rc_ack, out_ack, err_ack = self._run_cli([str(repo), "--ack", legacy_rel])
        self.assertEqual(rc_ack, 0, msg=err_ack)
        self.assertIn("Acknowledged 1 file(s)", out_ack)

        acked_txt = t_path.read_text(encoding="utf-8")
        self.assertNotIn("[ADR_DRIFT:", acked_txt)
        r_ack = self._split_adr_row(self._find_adr_row(acked_txt, legacy_rel))
        self.assertEqual(r_ack[1], new_hash)
        self.assertEqual(r_ack[4], "src/auth/jwt.py, AUTH_TTL")

        rc_chk3, out_chk3, err_chk3 = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk3, 0, msg=err_chk3)
        self.assertIn("CLEAN", out_chk3)

        rc_t3, out_t3, err_t3 = self._run_cli([str(repo), "--triage"])
        self.assertEqual(rc_t3, 0, msg=err_t3)
        self.assertIn("STATE: CLEAN", out_t3)

    def test_04_lexical_anti_prose_check_exit1_gates(self) -> None:
        repo = self.tmp_dir / "t4_repo"
        dec_dir = repo / "docs" / "decisions"
        dec_dir.mkdir(parents=True)
        (repo / "app.py").write_bytes(b"def run() -> int:\n    return 0\n")
        adr_p = dec_dir / "ADR-001_2026-12-01_Grammar.md"

        def _set_tp_and_check(tp_str: str) -> Tuple[int, str]:
            adr_p.write_bytes(
                f"# ADR-001: Grammar\n\n* **Status:** Accepted\n* **Touchpoints:** {tp_str}\n\n## 1. Context\nBody.\n".encode(
                    "utf-8"
                )
            )
            rc_s, _, err_s = self._run_cli([str(repo), "--sync"])
            self.assertEqual(rc_s, 0, msg=err_s)
            rc_c, _, err_c = self._run_cli([str(repo), "--check"])
            return rc_c, err_c

        adr_p.write_bytes(
            b"# ADR-001: Grammar\n\n* **Status:** Accepted\n* **Touchpoints:** `app.py`\n\n## 1. Context\nBody.\n"
        )
        self.assertEqual(self._run_cli([str(repo), "--init"])[0], 0)
        self._hydrate_all_shards(
            repo,
            topology_edge="app.py::run -> TOKENME.txt::[FILES] : Entrypoint",
            hydrate_adr_touchpoints=False,
        )
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)

        for verb_case in ("Adds JSONC config", "Enforces deadband math", "Prevents oscillation"):
            rc, err = _set_tp_and_check(verb_case)
            self.assertEqual(rc, 1, msg=f"Expected Exit 1 for {verb_case!r}, got {rc}: {err}")
            self.assertIn("[FAIL: ADR_TOUCHPOINT_PROSE_DETECTED]", err)

        grammar_cases = [
            "tokenme-sync.py. extra",
            "tokenme-sync.py.",
            "section:key",
            "part_a; part_b",
            ", ".join(f"item_{i}_long_identifier_name" for i in range(6)),
            ", ".join(f"t{i}" for i in range(9)),
            "x" * 49,
            "one two three four",
        ]
        for bad_tp in grammar_cases:
            rc, err = _set_tp_and_check(bad_tp)
            self.assertEqual(rc, 1, msg=f"Expected Exit 1 for {bad_tp!r}, got {rc}: {err}")
            self.assertIn("[FAIL: ADR_TOUCHPOINT_GRAMMAR]", err)

        valid_tp = "POST /api/v1/auth, .tokenme/config.json, classify_archetype(), # === [ADRS] ==="
        rc_ok, err_ok = _set_tp_and_check(valid_tp)
        self.assertEqual(rc_ok, 0, msg=err_ok)

        self._write_config(
            repo,
            json.dumps({"config_version": 1, "discovery": {"adr_touchpoints_max_bytes": 48}}).encode("utf-8"),
        )
        rc_cap, err_cap = _set_tp_and_check(valid_tp)
        self.assertEqual(rc_cap, 1, msg=err_cap)
        self.assertIn("[FAIL: ADR_TOUCHPOINT_GRAMMAR]", err_cap)

        v_empty = ts.validate_adr_touchpoints_cell("docs/decisions/ADR-001.md", "Accepted", "a.py, , b.py")
        self.assertIsNotNone(v_empty)
        assert v_empty is not None
        self.assertEqual(v_empty[0], "ADR_TOUCHPOINT_GRAMMAR")
        v_trail = ts.validate_adr_touchpoints_cell("docs/decisions/ADR-001.md", "Accepted", "a.py,")
        self.assertIsNotNone(v_trail)
        assert v_trail is not None
        self.assertEqual(v_trail[0], "ADR_TOUCHPOINT_GRAMMAR")

    def test_05_superseded_and_deprecated_inactive_compaction(self) -> None:
        repo = self.tmp_dir / "t5_repo"
        dec_dir = repo / "docs" / "decisions"
        dec_dir.mkdir(parents=True)
        (repo / "app.py").write_bytes(b"def run() -> int:\n    return 0\n")

        (dec_dir / "ADR-001_2026-12-01_Superseded-Rule.md").write_bytes(
            (
                "# ADR-001: Superseded\n\n"
                "* **Status:** Superseded by ADR-0007\n"
                "* **Touchpoints:** `stale/a.py`, `stale/b.py`\n\n"
                "## 1. Context\nObsolete.\n"
            ).encode("utf-8")
        )
        (dec_dir / "ADR-002_2026-12-02_Deprecated-Rule.md").write_bytes(
            (
                "# ADR-002: Deprecated\n\n"
                "* **Status:** Deprecated\n"
                "* **Touchpoints:** `stale/c.py`\n\n"
                "## 1. Context\nRetired.\n"
            ).encode("utf-8")
        )

        self.assertEqual(self._run_cli([str(repo), "--init"])[0], 0)
        self._hydrate_all_shards(
            repo,
            topology_edge="app.py::run -> TOKENME.txt::[FILES] : Entrypoint",
            hydrate_adr_touchpoints=False,
        )
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)

        tok_txt = (repo / "TOKENME.txt").read_text(encoding="utf-8")
        r1 = self._split_adr_row(self._find_adr_row(tok_txt, "docs/decisions/ADR-001_2026-12-01_Superseded-Rule.md"))
        r2 = self._split_adr_row(self._find_adr_row(tok_txt, "docs/decisions/ADR-002_2026-12-02_Deprecated-Rule.md"))
        self.assertEqual(r1[2], "Superseded")
        self.assertEqual(r1[3], "SupBy:0007")
        self.assertEqual(r1[4], "[INACTIVE -> ADR-0007]")
        self.assertEqual(r2[2], "Deprecated")
        self.assertEqual(r2[4], "[INACTIVE]")
        self.assertNotIn("stale/a.py", tok_txt)
        self.assertNotIn("stale/c.py", tok_txt)

        rc_chk, out_chk, err_chk = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk, 0, msg=err_chk)
        self.assertIn("CLEAN", out_chk)

    def test_06_decisions_shard_ejection_pinning_hysteresis_and_compact(self) -> None:
        repo = self.tmp_dir / "t6_repo"
        dec_dir = repo / "docs" / "decisions"
        dec_dir.mkdir(parents=True)
        has_git = shutil.which("git") is not None
        if has_git:
            self._init_git_repo(repo)

        (repo / "app.py").write_bytes(b"def main() -> int:\n    return 0\n")
        self._write_config(
            repo,
            json.dumps({"config_version": 1, "discovery": {"pinned_adrs": ["ADR-001"]}}).encode("utf-8"),
        )

        adr_paths: List[Path] = []
        for idx in range(1, 22):
            if idx == 1:
                status_line = "Implemented"
            elif idx == 20:
                status_line = "Superseded by ADR-021"
            elif idx == 21:
                status_line = "Proposed"
            else:
                status_line = "Accepted"
            p = dec_dir / f"ADR-{idx:03d}_2026-12-01_Record-{idx:02d}.md"
            p.write_bytes(
                (
                    f"# ADR-{idx:03d}: Record {idx:02d}\n\n"
                    f"* **Status:** {status_line}\n"
                    f"* **Touchpoints:** `mod_{idx:02d}.py`, `SYM_{idx:02d}`\n\n"
                    f"## 1. Context\n"
                    f"Unique architectural decision body #{idx:02d}.\n"
                ).encode("utf-8")
            )
            adr_paths.append(p)

        self.assertEqual(self._run_cli([str(repo), "--init"])[0], 0)
        self._hydrate_all_shards(
            repo,
            topology_edge="app.py::main -> TOKENME.txt::[FILES] : Entrypoint",
            hydrate_adr_touchpoints=False,
        )
        rc_s1, _, err_s1 = self._run_cli([str(repo), "--sync"])
        self.assertEqual(rc_s1, 0, msg=err_s1)

        dec_shard = repo / "TOKENME.decisions.txt"
        self.assertTrue(dec_shard.is_file())
        dec_txt = dec_shard.read_text(encoding="utf-8")
        self.assertNotIn("# === [PURPOSE] ===", dec_txt)
        self.assertNotIn("# === [TOPOLOGY] ===", dec_txt)
        for idx in range(1, 22):
            self.assertIn(f"docs/decisions/ADR-{idx:03d}_2026-12-01_Record-{idx:02d}.md |", dec_txt)

        m_dec_sr = ts.STATE_ROOT_PATTERN.search(dec_txt)
        self.assertIsNotNone(m_dec_sr)
        assert m_dec_sr is not None
        dec_sr = m_dec_sr.group(2)

        root_txt = (repo / "TOKENME.txt").read_text(encoding="utf-8")
        self.assertIn("`./TOKENME.decisions.txt`", root_txt)
        self.assertIn(f"`{dec_sr}`", root_txt)
        self.assertIn("# L2_DECISIONS_SHARD: ./TOKENME.decisions.txt (total=21, active=20)", root_txt)
        self.assertIn("docs/decisions/ADR-001_2026-12-01_Record-01.md |", root_txt)
        self.assertIn("docs/decisions/ADR-021_2026-12-01_Record-21.md |", root_txt)
        self.assertNotIn("docs/decisions/ADR-002_2026-12-01_Record-02.md |", root_txt)
        self.assertNotIn("docs/decisions/ADR-020_2026-12-01_Record-20.md |", root_txt)

        if has_git:
            self._git(repo, ["add", "-A"])
            rc_chk_s, out_chk_s, err_chk_s = self._run_cli([str(repo), "--check", "--staged"])
            self.assertEqual(rc_chk_s, 0, msg=err_chk_s)
            self.assertIn("CLEAN", out_chk_s)
        rc_chk1, _, err_chk1 = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk1, 0, msg=err_chk1)

        for idx in range(15, 20):
            adr_paths[idx - 1].unlink()
        rc_ret_cmp, _, err_ret_cmp = self._run_cli([str(repo), "--sync", "--compact"])
        self.assertEqual(rc_ret_cmp, 0, msg=err_ret_cmp)
        self.assertTrue(dec_shard.is_file())
        self.assertIn("HYSTERESIS_RETENTION(16>13)", (repo / "TOKENME.txt").read_text(encoding="utf-8"))
        if has_git:
            self._git(repo, ["add", "-A"])
        self.assertEqual(self._run_cli([str(repo), "--check"])[0], 0)

        for idx in range(12, 15):
            adr_paths[idx - 1].unlink()
        rc_warn, _, err_warn = self._run_cli([str(repo), "--sync"])
        self.assertEqual(rc_warn, 0, msg=err_warn)
        self.assertIn("[WARN: COMPACT_ELIGIBLE]", err_warn)
        self.assertTrue(dec_shard.is_file())

        rc_cmp, _, err_cmp = self._run_cli([str(repo), "--sync", "--compact"])
        self.assertEqual(rc_cmp, 0, msg=err_cmp)
        self.assertFalse(dec_shard.exists())
        merged_root = (repo / "TOKENME.txt").read_text(encoding="utf-8")
        self.assertNotIn("L2_DECISIONS_SHARD", merged_root)
        self.assertIn("docs/decisions/ADR-002_2026-12-01_Record-02.md |", merged_root)
        if has_git:
            self._git(repo, ["add", "-A"])
        rc_chk_final, out_chk_final, err_chk_final = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk_final, 0, msg=err_chk_final)
        self.assertIn("CLEAN", out_chk_final)

    def test_07_config_schema_parity_and_bounds(self) -> None:
        empty_dir = self.tmp_dir / "t7_dump"
        empty_dir.mkdir()
        rc_dump, out_dump, err_dump = self._run_cli([str(empty_dir), "--dump-config"])
        self.assertEqual(rc_dump, 0, msg=err_dump)
        self.assertIn('"adr_shard_count_threshold"', out_dump)
        self.assertIn('"adr_touchpoints_max_bytes"', out_dump)
        self.assertIn('"pinned_adrs"', out_dump)

        self._write_config(empty_dir, out_dump.encode("utf-8"))
        loaded_default = ts.load_repo_config(empty_dir)
        self.assertEqual(loaded_default.delta_cfg, {})
        self.assertIsNone(loaded_default.config_delta_bytes)

        repo = self.tmp_dir / "t7_bounds"
        repo.mkdir()
        (repo / "mod.py").write_bytes(b"def f() -> int:\n    return 1\n")

        bad_configs = [
            {"config_version": 1, "sharding": {"adr_shard_count_threshold": 3}},
            {"config_version": 1, "sharding": {"adr_shard_count_threshold": 101}},
            {"config_version": 1, "sharding": {"adr_shard_count_threshold": True}},
            {"config_version": 1, "discovery": {"adr_touchpoints_max_bytes": 40}},
            {"config_version": 1, "discovery": {"adr_touchpoints_max_bytes": 500}},
            {"config_version": 1, "discovery": {"adr_touchpoints_max_bytes": False}},
            {
                "config_version": 1,
                "discovery": {
                    "pinned_adrs": ["ADR-001", "ADR-002", "ADR-003", "ADR-004", "ADR-005", "ADR-006"]
                },
            },
            {
                "config_version": 1,
                "discovery": {
                    "pinned_adrs": ["ADR-001", "ADR-001", "ADR-001", "ADR-001", "ADR-001", "ADR-001"]
                },
            },
            {"config_version": 1, "discovery": {"pinned_adrs": ["BAD_ID"]}},
            {"config_version": 1, "discovery": {"pinned_adrs": [" ADR-001 "]}},
            {"config_version": 1, "discovery": {"pinned_adrs": "ADR-001"}},
        ]
        for bad_cfg in bad_configs:
            self._write_config(repo, json.dumps(bad_cfg).encode("utf-8"))
            rc, _, err = self._run_cli([str(repo), "--init"])
            self.assertEqual(rc, 2, msg=f"Expected Exit 2 for {bad_cfg!r}, got {rc}: {err}")
            self.assertIn("[CONFIG ERROR]", err)

        self._write_config(
            repo,
            json.dumps({"config_version": 1, "discovery": {"pinned_adrs": ["adr-001", "ADR-001"]}}).encode("utf-8"),
        )
        loaded_pin = ts.load_repo_config(repo)
        self.assertEqual(loaded_pin.discovery.pinned_adrs, ("ADR-001",))
        self.assertEqual(loaded_pin.delta_cfg, {"discovery": {"pinned_adrs": ["ADR-001"]}})


if __name__ == "__main__":
    unittest.main(verbosity=2)

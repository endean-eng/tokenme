from __future__ import annotations

import json
import shutil
import unittest
from pathlib import Path
from typing import Dict

try:
    from tests.harness import TokenmeTestCase, load_tokenme_sync_module
except ImportError:
    from harness import TokenmeTestCase, load_tokenme_sync_module


ts = load_tokenme_sync_module()


class TokenmeSyncV300ADR022TestSuite(TokenmeTestCase):
    ts_mod = ts
    tmp_prefix = "tokenme_test_v300_adr022_"

    def _extract_state_root(self, tokenme_text: str) -> str:
        m = ts.STATE_ROOT_PATTERN.search(tokenme_text)
        self.assertIsNotNone(m)
        assert m is not None
        return m.group(2)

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

    def _seed_adrs(self, repo: Path, count: int) -> None:
        dec_dir = repo / "docs" / "decisions"
        dec_dir.mkdir(parents=True, exist_ok=True)
        for idx in range(1, count + 1):
            p = dec_dir / f"ADR-{idx:03d}_2026-12-01_Record-{idx:02d}.md"
            p.write_bytes(
                (
                    f"# ADR-{idx:03d}: Record {idx:02d}\n\n"
                    f"* **Status:** Implemented\n"
                    f"* **Touchpoints:** `app.py`\n\n"
                    f"## 1. Context\n"
                    f"Decision body #{idx:02d}.\n"
                ).encode("utf-8")
            )

    def test_01_v3_role_nomenclature_and_config_v2_dump_roundtrip(self) -> None:
        self.assertEqual(ts.VERSION, "3.3.0")
        self.assertEqual(ts.SPEC_VERSION, "3.0")
        self.assertEqual(
            set(ts.STATE_TIERS.keys()),
            {"MONOLITHIC_MANIFEST", "ROOT_ROUTER", "DOMAIN_SHARD"},
        )

        repo = self.tmp_dir / "t1_repo"
        repo.mkdir()
        (repo / "app.py").write_bytes(b"def main() -> int:\n    return 0\n")
        self._write_svg(repo / "diagram.svg")
        self._write_flat_pdf(repo / "manual.pdf", pages=6)
        self._seed_adrs(repo, 21)

        rc_init, _, err_init = self._run_cli([str(repo), "--init"])
        self.assertEqual(rc_init, 0, msg=err_init)
        self._hydrate_all_shards(
            repo,
            topology_edge="app.py::main -> TOKENME.txt::[FILES] : Entrypoint",
            hydrate_adr_touchpoints=False,
        )
        rc_sync, _, err_sync = self._run_cli([str(repo), "--sync"])
        self.assertEqual(rc_sync, 0, msg=err_sync)
        rc_chk, out_chk, err_chk = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk, 0, msg=err_chk)
        self.assertIn("CLEAN", out_chk)

        root_txt = (repo / "TOKENME.txt").read_text(encoding="utf-8")
        self.assertIn("# TOKENME_VERSION: 3.0", root_txt)
        self.assertIn("# DECISIONS_SHARD: ./TOKENME.decisions.txt (total=21, active=21)", root_txt)
        self.assertIn("`[INLINE_ASSET]`", self._find_file_row(root_txt, "diagram.svg"))
        self.assertIn("`[COLD_PAYLOAD]`", self._find_file_row(root_txt, "manual.pdf"))
        self.assertNotIn("[OPAQUE_L3]", root_txt)
        self.assertNotIn("[L4_DEMOTED]", root_txt)
        self.assertNotIn("# L2_DECISIONS_SHARD:", root_txt)

        sr_before = self._extract_state_root(root_txt)
        rc_dump, out_dump, err_dump = self._run_cli([str(repo), "--dump-config"])
        self.assertEqual(rc_dump, 0, msg=err_dump)
        self.assertIn('"config_version": 2', out_dump)
        self.assertIn('"cold_flat_pdf_max_pages": 5', out_dump)
        self.assertIn('"cold_raster_max_mb": 10', out_dump)
        self.assertIn("MONOLITHIC_MANIFEST, ROOT_ROUTER, DOMAIN_SHARD", out_dump)

        self._write_config(repo, out_dump.encode("utf-8"))
        loaded = ts.load_repo_config(repo)
        self.assertEqual(loaded.config_version, 2)
        self.assertEqual(loaded.delta_cfg, {})
        self.assertIsNone(loaded.config_delta_bytes)

        rc_sync2, _, err_sync2 = self._run_cli([str(repo), "--sync"])
        self.assertEqual(rc_sync2, 0, msg=err_sync2)
        rc_chk2, _, err_chk2 = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk2, 0, msg=err_chk2)
        sr_after = self._extract_state_root((repo / "TOKENME.txt").read_text(encoding="utf-8"))
        self.assertEqual(sr_before, sr_after)

    def test_02_exact_compound_suffix_skim_isolation(self) -> None:
        repo = self.tmp_dir / "t2_repo"
        repo.mkdir()
        cfg_obj = {
            "config_version": 2,
            "archetypes": {"extension_map": {".txt": "SPEC_DOC"}},
        }
        self._write_config(repo, json.dumps(cfg_obj).encode("utf-8"))
        (repo / "requirements.txt").write_bytes(b"pytest==8.0.0\n")
        (repo / "CMakeLists.txt").write_bytes(b"cmake_minimum_required(VERSION 3.20)\n")
        (repo / "docs").mkdir()
        (repo / "docs" / "notes.txt").write_bytes(b"Engineering design notes.\n")
        self._write_flat_pdf(repo / "manual.pdf", pages=6)

        loaded = ts.load_repo_config(repo)
        self.assertEqual(ts.classify_archetype("manual.pdf.skim.txt", cfg=loaded), "OPAQUE_ASSET")
        self.assertEqual(ts.classify_archetype("manual.pdf.ch01.skim.txt", cfg=loaded), "OPAQUE_ASSET")
        self.assertEqual(ts.classify_archetype("TOKENME.txt", cfg=loaded), "GOVERNANCE")

        rc_init, _, err_init = self._run_cli([str(repo), "--init"])
        self.assertEqual(rc_init, 0, msg=err_init)
        self._hydrate_all_shards(
            repo,
            topology_edge="requirements.txt::* -> TOKENME.txt::[FILES] : Tracks dependencies",
        )
        primary_skim = repo / "manual.pdf.skim.txt"
        primary_skim.write_bytes(
            (
                primary_skim.read_text(encoding="utf-8")
                + "  - Chapter 1: manual.pdf.ch01.skim.txt\n"
            ).encode("utf-8")
        )
        (repo / "manual.pdf.ch01.skim.txt").write_bytes(
            (
                "# TOKENME SKIM SUB-SIDECAR\n"
                "# PARENT_SKIM_FILE: manual.pdf.skim.txt\n"
                "# PAYLOAD_FILE: manual.pdf\n"
                "# STATUS: HYDRATED\n\n"
                "Pages 1-3: Hydraulic valve pinouts.\n"
            ).encode("utf-8")
        )

        rc_sync, _, err_sync = self._run_cli([str(repo), "--sync"])
        self.assertEqual(rc_sync, 0, msg=err_sync)
        rc_chk, out_chk, err_chk = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk, 0, msg=err_chk)
        self.assertIn("CLEAN", out_chk)

        root_txt = (repo / "TOKENME.txt").read_text(encoding="utf-8")
        self.assertNotEqual(self._find_file_row(root_txt, "requirements.txt", required=False), "")
        self.assertNotEqual(self._find_file_row(root_txt, "CMakeLists.txt", required=False), "")
        self.assertNotEqual(self._find_file_row(root_txt, "docs/notes.txt", required=False), "")
        self.assertNotEqual(self._find_file_row(root_txt, "manual.pdf", required=False), "")
        self.assertEqual(self._find_file_row(root_txt, "manual.pdf.skim.txt", required=False), "")
        self.assertEqual(self._find_file_row(root_txt, "manual.pdf.ch01.skim.txt", required=False), "")

    def test_03_multistage_skim_telescoping_coupled_hash_and_disambiguation(self) -> None:
        repo = self.tmp_dir / "t3_repo"
        repo.mkdir()
        has_git = shutil.which("git") is not None
        if has_git:
            self._init_git_repo(repo)
        (repo / "app.py").write_bytes(b"def main() -> int:\n    return 0\n")
        pdf_path = self._write_flat_pdf(repo / "manual.pdf", pages=6, tag=b"manual_v1")
        pdf_hash_12 = ts.stream_sha256_hex(pdf_path, length=12)

        rc_init, _, err_init = self._run_cli([str(repo), "--init"])
        self.assertEqual(rc_init, 0, msg=err_init)
        primary_skim = repo / "manual.pdf.skim.txt"
        self.assertTrue(primary_skim.is_file())
        stub_txt = primary_skim.read_text(encoding="utf-8")
        self.assertIn("# TOKENME SKIM SIDECAR", stub_txt)
        self.assertIn("# PAYLOAD_FILE: manual.pdf", stub_txt)
        self.assertIn(f"# PAYLOAD_HASH: {pdf_hash_12}", stub_txt)
        self.assertIn("# PAYLOAD_BYTES:", stub_txt)

        self._hydrate_all_shards(
            repo,
            topology_edge="app.py::main -> TOKENME.txt::[FILES] : Entrypoint",
            hydrate_skim_sidecars=False,
        )
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)

        rc_t1, out_t1, err_t1 = self._run_cli([str(repo), "--triage"])
        self.assertEqual(rc_t1, 0, msg=err_t1)
        self.assertIn("UNFILLED_BOOTSTRAP", out_t1)
        self.assertIn("manual.pdf.skim.txt", out_t1)

        rc_c1, _, err_c1 = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_c1, 2)
        self.assertIn("manual.pdf.skim.txt", err_c1)

        self._hydrate_all_shards(repo, hydrate_skim_sidecars=True)
        hydrated_primary = (
            primary_skim.read_text(encoding="utf-8")
            + "  - Sub-sidecar ch01: manual.pdf.ch01.skim.txt\n"
        )
        primary_skim.write_bytes(hydrated_primary.encode("utf-8"))
        ch01_path = repo / "manual.pdf.ch01.skim.txt"
        ch01_base = (
            "# TOKENME SKIM SUB-SIDECAR\n"
            "# PARENT_SKIM_FILE: manual.pdf.skim.txt\n"
            "# PAYLOAD_FILE: manual.pdf\n"
            f"# PAYLOAD_HASH: {pdf_hash_12}\n"
            "# STATUS: HYDRATED\n\n"
            "Pages 1-3: Mechanical tolerances.\n"
        )
        ch01_path.write_bytes(ch01_base.encode("utf-8"))

        rc_s2, _, err_s2 = self._run_cli([str(repo), "--sync"])
        self.assertEqual(rc_s2, 0, msg=err_s2)
        expected_coupled = ts.compute_coupled_skim_hash(pdf_hash_12, primary_skim, [ch01_path])
        tok_txt = (repo / "TOKENME.txt").read_text(encoding="utf-8")
        self.assertIn(f"`{expected_coupled}:", self._find_file_row(tok_txt, "manual.pdf"))

        rc_c2, out_c2, err_c2 = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_c2, 0, msg=err_c2)
        self.assertIn("CLEAN", out_c2)

        if has_git:
            self._git(repo, ["add", "-A"])
            rc_st, out_st, err_st = self._run_cli([str(repo), "--check", "--staged"])
            self.assertEqual(rc_st, 0, msg=err_st)
            self.assertIn("CLEAN", out_st)

        ch01_path.write_bytes((ch01_base + "Pages 4-6: Torque specs.\n").encode("utf-8"))
        rc_drift_chk, _, err_drift_chk = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_drift_chk, 2)
        self.assertIn("Coupled skim digest drift", err_drift_chk)
        rc_drift_tri, out_drift_tri, _ = self._run_cli([str(repo), "--triage"])
        self.assertEqual(rc_drift_tri, 0)
        self.assertIn("STALE_HASH", out_drift_tri)
        self.assertIn("manual.pdf", out_drift_tri)
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        self.assertEqual(self._run_cli([str(repo), "--check"])[0], 0)

        primary_skim.write_bytes(
            (hydrated_primary + "  - Missing child: manual.pdf.ch02.skim.txt\n").encode("utf-8")
        )
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        rc_miss_c, _, err_miss_c = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_miss_c, 2)
        self.assertIn("manual.pdf.ch02.skim.txt", err_miss_c)
        rc_miss_t, out_miss_t, _ = self._run_cli([str(repo), "--triage"])
        self.assertEqual(rc_miss_t, 0)
        self.assertIn("ORPHANED_ENTRY", out_miss_t)
        primary_skim.write_bytes(hydrated_primary.encode("utf-8"))
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)

        orphan_child = repo / "manual.pdf.orphan.skim.txt"
        orphan_child.write_bytes(
            (
                "# TOKENME SKIM SUB-SIDECAR\n"
                "# PARENT_SKIM_FILE: manual.pdf.skim.txt\n"
                "# PAYLOAD_FILE: manual.pdf\n"
                "# STATUS: HYDRATED\n\n"
                "Unreferenced notes.\n"
            ).encode("utf-8")
        )
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        rc_orp_c, _, err_orp_c = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_orp_c, 2)
        self.assertIn("manual.pdf.orphan.skim.txt", err_orp_c)
        rc_orp_t, out_orp_t, _ = self._run_cli([str(repo), "--triage"])
        self.assertEqual(rc_orp_t, 0)
        self.assertIn("ORPHANED_ENTRY", out_orp_t)
        orphan_child.unlink()
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)

        ch01_path.write_bytes((ch01_base + "<PENDING: fill pinout>\n").encode("utf-8"))
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        rc_pend_c, _, err_pend_c = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_pend_c, 2)
        self.assertIn("manual.pdf.ch01.skim.txt", err_pend_c)
        rc_pend_t, out_pend_t, _ = self._run_cli([str(repo), "--triage"])
        self.assertEqual(rc_pend_t, 0)
        self.assertIn("UNFILLED_BOOTSTRAP", out_pend_t)
        ch01_path.write_bytes(ch01_base.encode("utf-8"))
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        self.assertEqual(self._run_cli([str(repo), "--check"])[0], 0)

        dis_repo = self.tmp_dir / "t3_disambig"
        dis_repo.mkdir()
        (dis_repo / "app.py").write_bytes(b"def run() -> int:\n    return 1\n")
        spec_a = self._write_flat_pdf(dis_repo / "spec.pdf", pages=6, tag=b"spec_a")
        spec_b = self._write_flat_pdf(dis_repo / "spec.ch01.pdf", pages=6, tag=b"spec_b")

        p_map, c_map, o_list = ts._partition_directory_skim_files(
            ["spec.pdf", "spec.ch01.pdf"],
            ["spec.pdf.skim.txt", "spec.ch01.pdf.skim.txt"],
        )
        self.assertEqual(
            p_map,
            {"spec.pdf": "spec.pdf.skim.txt", "spec.ch01.pdf": "spec.ch01.pdf.skim.txt"},
        )
        self.assertEqual(c_map, {})
        self.assertEqual(o_list, [])

        self.assertEqual(self._run_cli([str(dis_repo), "--init"])[0], 0)
        self._hydrate_all_shards(
            dis_repo,
            topology_edge="app.py::run -> TOKENME.txt::[FILES] : Entrypoint",
        )
        self.assertEqual(self._run_cli([str(dis_repo), "--sync"])[0], 0)
        rc_dis_chk, _, err_dis_chk = self._run_cli([str(dis_repo), "--check"])
        self.assertEqual(rc_dis_chk, 0, msg=err_dis_chk)

        dis_tok = (dis_repo / "TOKENME.txt").read_text(encoding="utf-8")
        exp_a = ts.compute_coupled_skim_hash(
            ts.stream_sha256_hex(spec_a, length=12), dis_repo / "spec.pdf.skim.txt", []
        )
        exp_b = ts.compute_coupled_skim_hash(
            ts.stream_sha256_hex(spec_b, length=12), dis_repo / "spec.ch01.pdf.skim.txt", []
        )
        self.assertIn(f"`{exp_a}:", self._find_file_row(dis_tok, "spec.pdf"))
        self.assertIn(f"`{exp_b}:", self._find_file_row(dis_tok, "spec.ch01.pdf"))

    def test_04_fail_closed_legacy_v2_guard(self) -> None:
        base = self.tmp_dir / "t4_base"
        base.mkdir()
        (base / "app.py").write_bytes(b"def main() -> int:\n    return 0\n")
        self.assertEqual(self._run_cli([str(base), "--init"])[0], 0)
        self._hydrate_all_shards(
            base,
            topology_edge="app.py::main -> TOKENME.txt::[FILES] : Entrypoint",
            role_text="Verifies [OPAQUE_L3], [L4_DEMOTED], and *.l3.txt fail-closed guards.",
        )
        self.assertEqual(self._run_cli([str(base), "--sync"])[0], 0)
        self.assertEqual(self._run_cli([str(base), "--check"])[0], 0)

        clean_tok = (base / "TOKENME.txt").read_text(encoding="utf-8")

        def _make_clone(name: str) -> Path:
            dest = self.tmp_dir / name
            shutil.copytree(base, dest)
            return dest

        v2_hdr = _make_clone("legacy_hdr")
        (v2_hdr / "TOKENME.txt").write_bytes(
            clean_tok.replace("# TOKENME_VERSION: 3.0", "# TOKENME_VERSION: 2.4").encode("utf-8")
        )

        v2_opaque = _make_clone("legacy_opaque")
        (v2_opaque / "TOKENME.txt").write_bytes(
            (
                clean_tok
                + "| `diagram.svg` `[OPAQUE_L3]` | `OPAQUE_ASSET` (<=90 B) | `12345678:abcdef` | `VECTOR_SVG` | Legacy inline. |\n"
            ).encode("utf-8")
        )

        v2_cold = _make_clone("legacy_cold")
        (v2_cold / "TOKENME.txt").write_bytes(
            (
                clean_tok
                + "| `manual.pdf` `[L4_DEMOTED]` | `OPAQUE_ASSET` (<=90 B) | `12345678:abcdef` | `FLAT_PDF` | Legacy cold. |\n"
            ).encode("utf-8")
        )

        v2_dec = _make_clone("legacy_dec")
        (v2_dec / "TOKENME.txt").write_bytes(
            (
                clean_tok
                + "\n# === [ADRS] ===\n# L2_DECISIONS_SHARD: ./TOKENME.decisions.txt (total=1, active=1)\n"
            ).encode("utf-8")
        )

        v2_l3 = _make_clone("legacy_l3")
        self._write_flat_pdf(v2_l3 / "manual.pdf", pages=6)
        (v2_l3 / "manual.pdf.l3.txt").write_bytes(
            b"# TOKENME L3 SURROGATE STUB\n# L4_SOURCE_FILE: manual.pdf\n# L4_SOURCE_HASH: 000000000000\n"
        )

        v2_cfg_ver = _make_clone("legacy_cfg_ver")
        self._write_config(v2_cfg_ver, b'{"config_version": 1}\n')

        v2_cfg_tier = _make_clone("legacy_cfg_tier")
        self._write_config(
            v2_cfg_tier,
            b'{"archetypes": {"state_tiers": {"L1_ROOT": {"purpose_max_bytes": 400}}}}\n',
        )

        v2_cfg_disc = _make_clone("legacy_cfg_disc")
        self._write_config(
            v2_cfg_disc,
            b'{"discovery": {"l4_flat_pdf_max_pages": 3}}\n',
        )

        for target in (
            v2_hdr,
            v2_opaque,
            v2_cold,
            v2_dec,
            v2_l3,
            v2_cfg_ver,
            v2_cfg_tier,
            v2_cfg_disc,
        ):
            for flag in ("--sync", "--check", "--triage"):
                rc, _, err = self._run_cli([str(target), flag])
                self.assertEqual(rc, 2, msg=f"Expected Exit 2 for {target.name} {flag}, got {rc}: {err}")
                self.assertIn("--migrate-v3", err, msg=f"Missing --migrate-v3 hint for {target.name} {flag}")

        self.assertFalse((v2_l3 / "manual.pdf.skim.txt").exists())

        for bad_combo in (
            [str(base), "--migrate-v3", "--check"],
            [str(base), "--migrate-v3", "--triage"],
            [str(base), "--migrate-v3", "--init"],
            [str(base), "--migrate-v3", "--staged"],
            [str(base), "--migrate-v3", "--dump-config"],
            [str(base), "--migrate-v3", "--ack", "app.py"],
        ):
            rc_bad, _, err_bad = self._run_cli(bad_combo)
            self.assertEqual(rc_bad, 1, msg=f"Expected Exit 1 for {bad_combo}, got {rc_bad}: {err_bad}")
            self.assertIn("--migrate-v3", err_bad)

    def test_05_atomic_migrate_v3_end_to_end_and_idempotency(self) -> None:
        repo = self.tmp_dir / "t5_migrate_repo"
        repo.mkdir()
        has_git = shutil.which("git") is not None
        if has_git:
            self._init_git_repo(repo)

        (repo / "app.py").write_bytes(b"def main() -> int:\n    return 0\n")
        self._write_svg(repo / "diagram.svg")
        pdf_path = self._write_flat_pdf(repo / "manual.pdf", pages=6, tag=b"migrate_v24")
        pdf_hash_12 = ts.stream_sha256_hex(pdf_path, length=12)
        self._seed_adrs(repo, 21)

        agents_v24 = (
            "# AGENTS.md — Agentic Governance & Epistemic Routing Laws\n\n"
            "### Epistemic State & Declarative Sync (`TOKENME` v2.4)\n"
            "- Read `./TOKENME.txt` before searching.\n"
            "- Inspect `[OPAQUE_L3]` inline and read `.l3.txt` (`L4_SOURCE_HASH`) for `[L4_DEMOTED]` payloads.\n"
            "- Follow `# L2_DECISIONS_SHARD:` when mounted.\n"
        )
        (repo / "AGENTS.md").write_bytes(agents_v24.encode("utf-8"))

        self.assertEqual(self._run_cli([str(repo), "--init"])[0], 0)
        self._hydrate_all_shards(
            repo,
            topology_edge=(
                "app.py::main -> AGENTS.md::* : Enforces governance rules\n"
                "app.py::main -> TOKENME.txt::[FILES] : Indexes repository state"
            ),
            hydrate_adr_touchpoints=False,
        )
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)

        skim_p = repo / "manual.pdf.skim.txt"
        l3_p = repo / "manual.pdf.l3.txt"
        l3_text = (
            "# TOKENME L3 SURROGATE STUB\n"
            "# L4_SOURCE_FILE: manual.pdf\n"
            f"# L4_SOURCE_HASH: {pdf_hash_12}\n"
            f"# L4_BYTES: {pdf_path.stat().st_size} | EST_PAGES: 6 | MODALITY: FLAT_PDF\n"
            "# STATUS: HYDRATED\n\n"
            "[AGENT_HYDRATION_REQUIRED]\n"
            "Asset_Class: Manual\n"
            "Visual_Or_Content_Summary: Preserved turbine service manual summary.\n"
            "Page_Map_And_TOC:\n"
            "  - Pages 1-6: Service procedures\n"
            "Key_Specs_And_OCR:\n"
            "  - NONE\n"
        )
        l3_p.write_bytes(l3_text.encode("utf-8"))
        skim_p.unlink()

        root_tok = repo / "TOKENME.txt"
        dec_tok = repo / "TOKENME.decisions.txt"
        v2_root = root_tok.read_text(encoding="utf-8")
        v2_root = v2_root.replace("# TOKENME_VERSION: 3.0", "# TOKENME_VERSION: 2.4")
        v2_root = v2_root.replace("# DECISIONS_SHARD:", "# L2_DECISIONS_SHARD:")
        v2_root = v2_root.replace("`[INLINE_ASSET]`", "`[OPAQUE_L3]`")
        v2_root = v2_root.replace("`[COLD_PAYLOAD]`", "`[L4_DEMOTED]`")
        old_pdf_row = self._find_file_row(v2_root, "manual.pdf")
        old_pdf_cells = [c.strip() for c in old_pdf_row[1:-1].split("|")]
        old_sig = old_pdf_cells[2].strip("`").split(":")[1]
        old_pdf_cells[2] = f"`{pdf_hash_12[:8]}:{old_sig}`"
        v2_root = v2_root.replace(old_pdf_row, "| " + " | ".join(old_pdf_cells) + " |")
        root_tok.write_bytes(v2_root.encode("utf-8"))

        v2_dec = dec_tok.read_text(encoding="utf-8").replace(
            "# TOKENME_VERSION: 3.0", "# TOKENME_VERSION: 2.4"
        )
        dec_tok.write_bytes(v2_dec.encode("utf-8"))

        cfg_v1_jsonc = (
            "{\n"
            "  // Preserve this JSONC comment across v3 migration\n"
            '  "config_version": 1,\n'
            '  "discovery": {\n'
            '    "l4_flat_pdf_max_pages": 3\n'
            "  },\n"
            '  "archetypes": {\n'
            '    "state_tiers": {\n'
            '      "L1_ROOT": {\n'
            '        "purpose_max_bytes": 400\n'
            "      }\n"
            "    }\n"
            "  }\n"
            "}\n"
        )
        self._write_config(repo, cfg_v1_jsonc.encode("utf-8"))

        if has_git:
            self._git(repo, ["add", "-A"])
            self._git(repo, ["commit", "-m", "v2.4 baseline"])

        rc_pre, _, err_pre = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_pre, 2)
        self.assertIn("--migrate-v3", err_pre)

        rc_mig, out_mig, err_mig = self._run_cli([str(repo), "--migrate-v3"])
        self.assertEqual(rc_mig, 0, msg=err_mig)
        self.assertIn("Migrated repository to TOKENME v3.0", out_mig)

        self.assertFalse(l3_p.exists())
        self.assertTrue(skim_p.is_file())
        migrated_skim = skim_p.read_text(encoding="utf-8")
        self.assertIn("# TOKENME SKIM SIDECAR", migrated_skim)
        self.assertIn("# PAYLOAD_FILE: manual.pdf", migrated_skim)
        self.assertIn(f"# PAYLOAD_HASH: {pdf_hash_12}", migrated_skim)
        self.assertIn("# PAYLOAD_BYTES:", migrated_skim)
        self.assertIn("Preserved turbine service manual summary.", migrated_skim)

        migrated_cfg = (repo / ".tokenme" / "config.json").read_text(encoding="utf-8")
        self.assertIn("// Preserve this JSONC comment across v3 migration", migrated_cfg)
        self.assertIn('"config_version": 2', migrated_cfg)
        self.assertIn('"cold_flat_pdf_max_pages": 3', migrated_cfg)
        self.assertIn('"ROOT_ROUTER"', migrated_cfg)
        self.assertNotIn('"L1_ROOT"', migrated_cfg)
        self.assertNotIn('"l4_flat_pdf_max_pages"', migrated_cfg)

        migrated_agents = (repo / "AGENTS.md").read_text(encoding="utf-8")
        self.assertIn("v3.0", migrated_agents)
        self.assertIn(".skim.txt", migrated_agents)
        self.assertIn("[INLINE_ASSET]", migrated_agents)
        self.assertIn("[COLD_PAYLOAD]", migrated_agents)
        self.assertIn("PAYLOAD_HASH", migrated_agents)
        self.assertNotIn(".l3.txt", migrated_agents)

        migrated_root = root_tok.read_text(encoding="utf-8")
        migrated_dec = dec_tok.read_text(encoding="utf-8")
        self.assertIn("# TOKENME_VERSION: 3.0", migrated_root)
        self.assertIn("# TOKENME_VERSION: 3.0", migrated_dec)
        self.assertIn("# DECISIONS_SHARD: ./TOKENME.decisions.txt (total=21, active=21)", migrated_root)
        self.assertIn("`[INLINE_ASSET]`", self._find_file_row(migrated_root, "diagram.svg"))
        self.assertIn("`[COLD_PAYLOAD]`", self._find_file_row(migrated_root, "manual.pdf"))
        self.assertNotIn("[SIG_DRIFT:", migrated_root)
        self.assertNotIn("[BOOTSTRAP_REQUIRED", migrated_root)

        rc_post_chk, out_post_chk, err_post_chk = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_post_chk, 0, msg=err_post_chk)
        self.assertIn("CLEAN", out_post_chk)

        rc_post_tri, _, err_post_tri = self._run_cli([str(repo), "--triage", "--check"])
        self.assertEqual(rc_post_tri, 0, msg=err_post_tri)

        if has_git:
            self._git(repo, ["add", "-A"])
            rc_post_st, out_post_st, err_post_st = self._run_cli([str(repo), "--check", "--staged"])
            self.assertEqual(rc_post_st, 0, msg=err_post_st)
            self.assertIn("CLEAN", out_post_st)

        tracked_paths = (
            repo / ".tokenme" / "config.json",
            repo / "AGENTS.md",
            skim_p,
            root_tok,
            dec_tok,
        )
        snap_before: Dict[Path, bytes] = {p: p.read_bytes() for p in tracked_paths}
        sr_before = self._extract_state_root(migrated_root)

        rc_mig2, _, err_mig2 = self._run_cli([str(repo), "--migrate-v3"])
        self.assertEqual(rc_mig2, 0, msg=err_mig2)
        for p, before_bytes in snap_before.items():
            self.assertEqual(p.read_bytes(), before_bytes, msg=f"Idempotency diff on {p.name}")
        self.assertEqual(self._extract_state_root(root_tok.read_text(encoding="utf-8")), sr_before)

        l3_p.write_bytes(l3_text.encode("utf-8"))
        rc_col, _, err_col = self._run_cli([str(repo), "--migrate-v3"])
        self.assertEqual(rc_col, 2)
        self.assertIn("already exists alongside legacy", err_col)


if __name__ == "__main__":
    unittest.main(verbosity=2)

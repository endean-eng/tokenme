from __future__ import annotations

import os
import re
import unittest
from unittest import mock

try:
    from tests.harness import TokenmeTestCase, load_tokenme_sync_module
except ImportError:
    from harness import TokenmeTestCase, load_tokenme_sync_module


ts = load_tokenme_sync_module()


class TokenmeSyncV320HardeningRegressionsTestSuite(TokenmeTestCase):
    ts_mod = ts
    tmp_prefix = "tokenme_test_v320_hardening_"

    def test_01_why_check_watch_traversal_and_symlink_confinement(self) -> None:
        parent_dir = self.tmp_dir / "why_watch_confinement"
        parent_dir.mkdir()
        outside_src = "def secret_vault_op() -> str:\n    return 'classified'\n"
        outside_file = parent_dir / "outside_secret.py"
        outside_file.write_bytes(outside_src.encode("utf-8"))
        outside_res = ts.extract_python_native_symbols(
            "outside_secret.py", outside_src, cfg=ts.DEFAULT_EFFECTIVE_CONFIG
        )
        outside_sig = outside_res.symbol_sigs["secret_vault_op"]
        bogus_sig = "111111" if outside_sig == "000000" else "000000"

        repo = parent_dir / "repo"
        repo.mkdir()
        (repo / "app.py").write_bytes(b"def run() -> int:\n    return 1\n")
        (repo / "prices.csv").write_bytes(b"sku,price\nSKU-410,\n")

        self.assertEqual(self._run_cli([str(repo), "--init"])[0], 0)
        self._hydrate_all_shards(
            repo,
            topology_edge="app.py::run -> TOKENME.txt::[FILES] : Entrypoint",
            role_text="Short module summary.",
        )

        why_path = repo / "prices.csv.why.txt"
        why_path.write_bytes(
            (
                "# TOKENME WHY SIDECAR | TARGET: prices.csv\n"
                "| Anchor | Class | Constraint & Causal Rationale | Authority / Clear_Condition |\n"
                "| :--- | :--- | :--- | :--- |\n"
                f"| `@SKU-410` | `TRANSIENT` | External watch traversal probe. | `Check: ../outside_secret.py::secret_vault_op` `[#check_sig:{bogus_sig}]` |\n"
            ).encode("utf-8")
        )

        rc_sync, _, err_sync = self._run_cli([str(repo), "--sync"])
        self.assertEqual(rc_sync, 0, msg=err_sync)

        rc_chk, _, err_chk = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk, 2)
        self.assertIn("ORPHANED_WHY_ANCHOR", err_chk)
        self.assertNotIn("TRANSIENT_CHECK_TRIGGERED", err_chk)
        self.assertNotIn(outside_sig, err_chk)

        rc_tri, out_tri, err_tri = self._run_cli([str(repo), "--triage"])
        self.assertEqual(rc_tri, 0, msg=err_tri)
        self.assertIn("ORPHANED_WHY_ANCHOR", out_tri)
        self.assertNotIn("TRANSIENT_CHECK_TRIGGERED", out_tri)
        self.assertNotIn(outside_sig, out_tri)
        self.assertNotIn(outside_sig, err_tri)

        self.assertIsNone(
            ts._extract_single_file_anchor_sigs(
                repo, "../outside_secret.py", ts.DEFAULT_EFFECTIVE_CONFIG
            )
        )
        self.assertIsNone(
            ts._extract_single_file_anchor_sigs(
                repo, str(outside_file), ts.DEFAULT_EFFECTIVE_CONFIG
            )
        )
        (repo / "sub").mkdir()
        self.assertIsNone(
            ts._extract_single_file_anchor_sigs(
                repo, "sub/../../outside_secret.py", ts.DEFAULT_EFFECTIVE_CONFIG
            )
        )
        in_repo_sigs = ts._extract_single_file_anchor_sigs(
            repo, "app.py", ts.DEFAULT_EFFECTIVE_CONFIG
        )
        self.assertIsNotNone(in_repo_sigs)
        assert in_repo_sigs is not None
        self.assertIn("run", in_repo_sigs)

        ext_link = repo / "ext_link"
        leaf_link = repo / "leaf_link.py"
        try:
            os.symlink(parent_dir, ext_link, target_is_directory=True)
            os.symlink(outside_file, leaf_link)
        except (OSError, NotImplementedError):
            return
        self.assertIsNone(
            ts._extract_single_file_anchor_sigs(
                repo, "ext_link/outside_secret.py", ts.DEFAULT_EFFECTIVE_CONFIG
            )
        )
        self.assertIsNone(
            ts._extract_single_file_anchor_sigs(
                repo, "leaf_link.py", ts.DEFAULT_EFFECTIVE_CONFIG
            )
        )

    def test_02_deleted_or_symlinked_mounted_domain_shard_fails_check(self) -> None:
        repo = self.tmp_dir / "mounted_shard_repo"
        repo.mkdir()
        (repo / "app.py").write_bytes(b"def entry() -> int:\n    return 0\n")
        pkg_dir = repo / "pkg"
        pkg_dir.mkdir()
        mod_a_src = "".join(
            f"def fn_a_{i}() -> int:\n    return {i}\n\n" for i in range(40)
        )
        mod_b_src = "".join(
            f"def fn_b_{i}() -> int:\n    return {i}\n\n" for i in range(40)
        )
        (pkg_dir / "mod_a.py").write_bytes(mod_a_src.encode("utf-8"))
        (pkg_dir / "mod_b.py").write_bytes(mod_b_src.encode("utf-8"))

        self.assertEqual(self._run_cli([str(repo), "--init"])[0], 0)
        self._hydrate_all_shards(
            repo,
            topology_edge="app.py::entry -> TOKENME.txt::[FILES] : Entrypoint",
            role_text="Short module summary.",
        )
        rc_sync, _, err_sync = self._run_cli([str(repo), "--sync"])
        self.assertEqual(rc_sync, 0, msg=err_sync)

        shard_path = pkg_dir / "TOKENME.pkg.txt"
        self.assertTrue(shard_path.is_file())
        self.assertIn(
            "./pkg/TOKENME.pkg.txt", (repo / "TOKENME.txt").read_text(encoding="utf-8")
        )

        rc_base, _, err_base = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_base, 0, msg=err_base)

        shard_bytes = shard_path.read_bytes()
        shard_path.unlink()
        rc_del, _, err_del = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_del, 2)
        self.assertIn("./pkg/TOKENME.pkg.txt", err_del)
        self.assertIn("missing or symlinked", err_del)

        shard_path.write_bytes(shard_bytes)
        rc_restored, _, err_restored = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_restored, 0, msg=err_restored)

        ext_shard = self.tmp_dir / "external_pkg_shard.txt"
        ext_shard.write_bytes(shard_bytes)
        shard_path.unlink()
        try:
            os.symlink(ext_shard, shard_path)
        except (OSError, NotImplementedError):
            shard_path.write_bytes(shard_bytes)
            return
        rc_sym, _, err_sym = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_sym, 2)
        self.assertIn("./pkg/TOKENME.pkg.txt", err_sym)
        self.assertIn("missing or symlinked", err_sym)

    def test_03_reversed_character_ranges_in_gitignore_and_dockerignore(self) -> None:
        repo = self.tmp_dir / "reversed_ranges_repo"
        repo.mkdir()
        (repo / ".gitignore").write_bytes(
            b"docs/archive_[2026-01]/\narchive_[2026-01]/\n*.py[cod]\n"
        )
        (repo / ".dockerignore").write_bytes(b"build_[9-0]/\n")
        (repo / "app.py").write_bytes(b"def main() -> int:\n    return 0\n")

        archived_dir = repo / "docs" / "archive_[2026-01]"
        archived_dir.mkdir(parents=True)
        (archived_dir / "ignored_stub.py").write_bytes(
            b"def stub() -> int:\n    return 1\n"
        )
        base_dir = repo / "archive_[2026-01]"
        base_dir.mkdir()
        (base_dir / "ignored_base.py").write_bytes(
            b"def base_stub() -> int:\n    return 2\n"
        )
        docker_dir = repo / "build_[9-0]"
        docker_dir.mkdir()
        (docker_dir / "ignored_build.py").write_bytes(
            b"def build_stub() -> int:\n    return 3\n"
        )

        with mock.patch.object(ts, "_GIT_EXECUTABLE", "__nonexistent_git_binary__"):
            rc_init, _, err_init = self._run_cli([str(repo), "--init"])
            self.assertEqual(rc_init, 0, msg=err_init)
            self._hydrate_all_shards(
                repo,
                topology_edge="app.py::main -> TOKENME.txt::[FILES] : Entrypoint",
                role_text="Short module summary.",
            )
            rc_sync, _, err_sync = self._run_cli([str(repo), "--sync"])
            self.assertEqual(rc_sync, 0, msg=err_sync)

            rc_tri, out_tri, err_tri = self._run_cli([str(repo), "--triage"])
            self.assertEqual(rc_tri, 0, msg=err_tri)
            self.assertIn("STATE: CLEAN", out_tri)

            rc_chk, out_chk, err_chk = self._run_cli([str(repo), "--check"])
            self.assertEqual(rc_chk, 0, msg=err_chk)
            self.assertIn("CLEAN", out_chk)

            (repo / ".git").mkdir()
            recs, q_log, _, _ = ts.scan_repository(
                repo, max_size_bytes=1024 * 1024, leaf_len=6, dry_run=True
            )
            self.assertEqual(
                [r.rel_path for r in recs],
                [".dockerignore", ".gitignore", "AGENTS.md", "app.py"],
            )
            self.assertEqual(q_log, [])

        tok_txt = (repo / "TOKENME.txt").read_text(encoding="utf-8")
        self.assertNotEqual(self._find_file_row(tok_txt, "app.py", required=False), "")
        self.assertEqual(
            self._find_file_row(
                tok_txt, "docs/archive_[2026-01]/ignored_stub.py", required=False
            ),
            "",
        )
        self.assertEqual(
            self._find_file_row(
                tok_txt, "archive_[2026-01]/ignored_base.py", required=False
            ),
            "",
        )
        self.assertEqual(
            self._find_file_row(
                tok_txt, "build_[9-0]/ignored_build.py", required=False
            ),
            "",
        )

        matcher = ts._ScopedIgnoreMatcher(repo)
        self.assertTrue(
            matcher.is_entry_ignored(
                "docs/archive_[2026-01]", "archive_[2026-01]", is_dir=True
            )
        )
        self.assertTrue(
            matcher.is_entry_ignored(
                "archive_[2026-01]", "archive_[2026-01]", is_dir=True
            )
        )
        self.assertTrue(
            matcher.is_entry_ignored(
                "nested/archive_[2026-01]", "archive_[2026-01]", is_dir=True
            )
        )
        self.assertTrue(matcher.is_entry_ignored("mod.pyc", "mod.pyc", is_dir=False))
        self.assertTrue(matcher.is_entry_ignored("mod.pyo", "mod.pyo", is_dir=False))
        self.assertTrue(matcher.is_entry_ignored("mod.pyd", "mod.pyd", is_dir=False))
        self.assertFalse(matcher.is_entry_ignored("mod.pyz", "mod.pyz", is_dir=False))

        spec = ts.compile_ignore_spec(
            [
                "*.py[cod]",
                "build_[9-0]/",
                "docs/archive_[2026-01]/",
                "archive_[2026-01]/",
                "tag_[!a-z][0-9]",
            ]
        )
        self.assertTrue(ts.is_ignored("mod.pyd", "mod.pyd", False, spec))
        self.assertTrue(ts.is_ignored("build_[9-0]", "build_[9-0]", True, spec))
        self.assertTrue(
            ts.is_ignored("docs/archive_[2026-01]", "archive_[2026-01]", True, spec)
        )
        self.assertTrue(
            ts.is_ignored("archive_[2026-01]", "archive_[2026-01]", True, spec)
        )
        self.assertTrue(ts.is_ignored("tag_97", "tag_97", False, spec))
        self.assertFalse(ts.is_ignored("tag_a7", "tag_a7", False, spec))
        self.assertFalse(ts.is_ignored("mod.pyz", "mod.pyz", False, spec))

        with mock.patch.object(ts, "_CASE_FOLD_FS", False):
            cs_spec = ts.compile_ignore_spec(["tag_[!a-z][0-9]"])
            self.assertTrue(ts.is_ignored("tag_A7", "tag_A7", False, cs_spec))
            self.assertFalse(ts.is_ignored("tag_a7", "tag_a7", False, cs_spec))

        tag_re = re.compile(ts._translate_fnmatch_safe("tag_[!a-z][0-9]"))
        self.assertIsNotNone(tag_re.match("tag_A7"))
        self.assertIsNone(tag_re.match("tag_a7"))
        leading_close_re = re.compile(ts._translate_fnmatch_safe("[]a]"))
        self.assertIsNotNone(leading_close_re.match("]"))
        self.assertIsNotNone(leading_close_re.match("a"))
        self.assertIsNone(leading_close_re.match("b"))
        neg_leading_close_re = re.compile(ts._translate_fnmatch_safe("[!]a]"))
        self.assertIsNone(neg_leading_close_re.match("]"))
        self.assertIsNone(neg_leading_close_re.match("a"))
        self.assertIsNotNone(neg_leading_close_re.match("b"))
        caret_re = re.compile(ts._translate_fnmatch_safe("[^]"))
        self.assertIsNotNone(caret_re.match("^"))
        self.assertIsNone(caret_re.match("a"))
        self.assertEqual(
            ts._translate_glob_body("**/*.log", star_crosses_slash=True),
            r".*/.*\.log",
        )
        self.assertEqual(
            ts._translate_glob_body("a***b", star_crosses_slash=False),
            r"a[^/]*b",
        )
        self.assertEqual(
            ts._translate_glob_body("[]", star_crosses_slash=True),
            r"\[\]",
        )
        self.assertEqual(
            ts._translate_glob_body("[a][b", star_crosses_slash=True),
            r"[a]\[b",
        )
        unclosed_pat = "[" * 500
        self.assertEqual(
            ts._translate_glob_body(unclosed_pat, star_crosses_slash=True),
            r"\[" * 500,
        )

    def test_04_ack_preserves_malformed_and_ovrd_topology_edges(self) -> None:
        repo = self.tmp_dir / "ack_malformed_topo_repo"
        repo.mkdir()
        a_path = repo / "a.py"
        b_path = repo / "b.py"
        a_path.write_bytes(b"def alpha() -> int:\n    return 1\n")
        b_path.write_bytes(b"def beta() -> int:\n    return 2\n")

        self.assertEqual(self._run_cli([str(repo), "--init"])[0], 0)
        self._hydrate_all_shards(
            repo,
            topology_edge="a.py::alpha -> b.py::beta : Calls beta",
            role_text="Short module summary.",
        )
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        self.assertEqual(self._run_cli([str(repo), "--check"])[0], 0)

        tok_path = repo / "TOKENME.txt"
        tok_txt = tok_path.read_text(encoding="utf-8")
        tok_with_bad = tok_txt.replace(
            "# === [TOPOLOGY] ===\n",
            "# === [TOPOLOGY] ===\nmalformed_edge_missing_arrow_and_colon\n",
            1,
        )
        tok_path.write_bytes(tok_with_bad.encode("utf-8"))
        b_path.write_bytes(b"def beta(x: int = 1) -> int:\n    return abs(x)\n")

        rc_sync, _, err_sync = self._run_cli([str(repo), "--sync"])
        self.assertEqual(rc_sync, 0, msg=err_sync)
        tok_pre_ack = tok_path.read_text(encoding="utf-8")
        self.assertIn("# [STALE_EDGE:", tok_pre_ack)
        self.assertIn("malformed_edge_missing_arrow_and_colon", tok_pre_ack)
        self.assertEqual(self._run_cli([str(repo), "--check"])[0], 2)

        rc_ack, _, err_ack = self._run_cli([str(repo), "--ack", "b.py"])
        self.assertEqual(rc_ack, 0, msg=err_ack)
        tok_post_ack = tok_path.read_text(encoding="utf-8")
        self.assertIn("malformed_edge_missing_arrow_and_colon", tok_post_ack)
        self.assertIn("# [STALE_EDGE:", tok_post_ack)
        self.assertNotIn("[SIG_DRIFT:", tok_post_ack)
        self.assertEqual(self._run_cli([str(repo), "--check"])[0], 2)

        self.assertIn("\nmalformed_edge_missing_arrow_and_colon\n", tok_post_ack)
        tok_targeted = tok_post_ack.replace(
            "\nmalformed_edge_missing_arrow_and_colon\n",
            "\nb.py::beta -> broken_target_missing_colon\n",
            1,
        )
        tok_path.write_bytes(tok_targeted.encode("utf-8"))
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        tok_synced_target = tok_path.read_text(encoding="utf-8")
        self.assertIn(
            "\nb.py::beta -> broken_target_missing_colon\n", tok_synced_target
        )
        tok_snap = tok_path.read_bytes()
        rc_rej, _, err_rej = self._run_cli([str(repo), "--ack", "b.py"])
        self.assertEqual(rc_rej, 2)
        self.assertIn("[ACK REJECTED]", err_rej)
        self.assertEqual(tok_path.read_bytes(), tok_snap)

        repo_ovrd = self.tmp_dir / "ack_ovrd_topo_repo"
        repo_ovrd.mkdir()
        (repo_ovrd / "a.py").write_bytes(b"def alpha() -> int:\n    return 1\n")
        b_ovrd = repo_ovrd / "b.py"
        b_ovrd.write_bytes(b"def beta() -> int:\n    return 2\n")
        long_mech = "m" * 150
        bare_edge = f"a.py::alpha -> b.py::beta : {long_mech}"

        self.assertEqual(self._run_cli([str(repo_ovrd), "--init"])[0], 0)
        self._hydrate_all_shards(
            repo_ovrd,
            topology_edge=bare_edge,
            role_text="Short module summary.",
        )
        self.assertEqual(self._run_cli([str(repo_ovrd), "--sync"])[0], 0)

        tok_ovrd_path = repo_ovrd / "TOKENME.txt"
        tok_ovrd_txt = tok_ovrd_path.read_text(encoding="utf-8")
        edge_lines_before = [
            ln for ln in tok_ovrd_txt.splitlines() if ln.startswith(bare_edge)
        ]
        self.assertEqual(len(edge_lines_before), 1)
        m_sig_before = ts.RE_SIG_TAG.search(edge_lines_before[0])
        self.assertIsNotNone(m_sig_before)
        assert m_sig_before is not None
        sig_before = m_sig_before.group(1).lower()
        ovrd_tag = ts.compute_ovrd_sig(bare_edge)

        tok_inline_ovrd = tok_ovrd_txt.replace(
            edge_lines_before[0],
            f"{edge_lines_before[0]} [#ovrd:{ovrd_tag}]",
            1,
        )
        tok_ovrd_path.write_bytes(tok_inline_ovrd.encode("utf-8"))
        b_ovrd.write_bytes(b"def beta() -> int:\n    return abs(2)\n")

        rc_ack_ovrd, _, err_ack_ovrd = self._run_cli([str(repo_ovrd), "--ack", "b.py"])
        self.assertEqual(rc_ack_ovrd, 0, msg=err_ack_ovrd)
        tok_after_ovrd = tok_ovrd_path.read_text(encoding="utf-8")
        edge_lines_after = [
            ln for ln in tok_after_ovrd.splitlines() if ln.startswith(bare_edge)
        ]
        self.assertEqual(len(edge_lines_after), 1)
        m_sig_after = ts.RE_SIG_TAG.search(edge_lines_after[0])
        self.assertIsNotNone(m_sig_after)
        assert m_sig_after is not None
        sig_after = m_sig_after.group(1).lower()
        self.assertNotEqual(sig_after, sig_before)
        self.assertIn(f"# [#ovrd:{ovrd_tag}]", tok_after_ovrd)

        rc_chk_ovrd, _, err_chk_ovrd = self._run_cli([str(repo_ovrd), "--check"])
        self.assertEqual(rc_chk_ovrd, 0, msg=err_chk_ovrd)

    def test_05_deep_svg_iterative_traversal_and_geometry_hash_parity(self) -> None:
        """Verify iterative SVG traversal handles >=1000 nested <g>/<tspan> nodes and preserves geometry hashes."""
        repo = self.tmp_dir / "svg_deep_repo"
        repo.mkdir()
        (repo / "app.py").write_bytes(b"def run() -> int:\n    return 1\n")

        depth = 1500
        tspan_depth = 1200
        nested_text = (
            '<text id="lbl_deep">Start '
            + "<tspan>" * tspan_depth
            + "Core"
            + "</tspan>" * (tspan_depth - 1)
            + " inner</tspan> end</text>"
        )
        open_groups = "".join(f'<g id="layer_{i}">' for i in range(depth))
        close_groups = "</g>" * depth
        leaf_path = '<path id="deep_cut" d="M0 0 L10 0 L10 5 Z"/>'
        base_svg = (
            '<svg xmlns="http://www.w3.org/2000/svg" width="100" height="50">\n'
            "  <title>Deep Assembly</title>\n"
            f"  {nested_text}\n"
            f"  {open_groups}{leaf_path}{close_groups}\n"
            "</svg>\n"
        )
        svg_path = repo / "deep.svg"
        svg_path.write_bytes(base_svg.encode("utf-8"))

        # Why not deep.svg::#deep_cut in [TOPOLOGY]: RE_TOPOLOGY_EDGE forbids leading '#' in src_sym/dst_sym, so [TOPOLOGY] uses bare id while *.why.txt locks #deep_cut.
        edge_prefix = "deep.svg::deep_cut -> TOKENME.txt::[FILES] : Locks deep SVG leaf geometry"
        rc_init, _, err_init = self._run_cli([str(repo), "--init"])
        self.assertEqual(rc_init, 0, msg=err_init)
        self._hydrate_all_shards(
            repo,
            topology_edge=edge_prefix,
            role_text="Short module summary.",
        )

        why_path = repo / "deep.svg.why.txt"
        why_path.write_bytes(
            (
                "# TOKENME WHY SIDECAR | TARGET: deep.svg\n"
                "| Anchor | Class | Constraint & Causal Rationale | Authority / Clear_Condition |\n"
                "| :--- | :--- | :--- | :--- |\n"
                "| `*` | `INVARIANT` | Deep nested SVG envelope locked to fixture. | Mechanical engineering lead |\n"
                "| `#deep_cut` | `INVARIANT` | Kerf-compensated leaf cut at depth 1500. | Mechanical engineering lead |\n"
            ).encode("utf-8")
        )

        rc_sync, _, err_sync = self._run_cli([str(repo), "--sync"])
        self.assertEqual(rc_sync, 0, msg=err_sync)

        tok_before = (repo / "TOKENME.txt").read_text(encoding="utf-8")
        svg_row_before = self._find_file_row(tok_before, "deep.svg")
        self.assertIn("`[INLINE_ASSET]`", svg_row_before)
        self.assertIn("[+why]", svg_row_before)
        self.assertIn("Deep Assembly ; Start Core inner end", svg_row_before)

        edge_lines_before = [
            ln for ln in tok_before.splitlines() if ln.startswith(edge_prefix)
        ]
        self.assertEqual(len(edge_lines_before), 1)
        m_edge_before = ts.RE_SIG_TAG.search(edge_lines_before[0])
        self.assertIsNotNone(m_edge_before)
        assert m_edge_before is not None
        edge_sig_before = m_edge_before.group(1).lower()

        why_before = why_path.read_text(encoding="utf-8")
        m_star_before = re.search(r"\| `\*` `\[#sig:([0-9a-f]{6})\]` \|", why_before)
        m_cut_before = re.search(r"\| `#deep_cut` `\[#sig:([0-9a-f]{6})\]` \|", why_before)
        self.assertIsNotNone(m_star_before)
        self.assertIsNotNone(m_cut_before)
        assert m_star_before is not None
        assert m_cut_before is not None
        star_sig_before = m_star_before.group(1)
        cut_sig_before = m_cut_before.group(1)

        rc_tri0, out_tri0, err_tri0 = self._run_cli([str(repo), "--triage"])
        self.assertEqual(rc_tri0, 0, msg=err_tri0)
        self.assertIn("STATE: CLEAN", out_tri0)
        rc_chk0, out_chk0, err_chk0 = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk0, 0, msg=err_chk0)
        self.assertIn("CLEAN", out_chk0)

        churned_text = nested_text.replace(
            '<text id="lbl_deep">', '<text id="lbl_deep" xml:space="preserve">', 1
        )
        churned_leaf = leaf_path.replace("/>", ' inkscape:label="leaf_cut"/>')
        churned_svg = (
            '<svg xmlns="http://www.w3.org/2000/svg"\n'
            '     xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape"\n'
            '     xmlns:sodipodi="http://sodipodi.sourceforge.net/DTD/sodipodi-0.dtd"\n'
            '     xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"\n'
            '     xmlns:dc="http://purl.org/dc/elements/1.1/"\n'
            '     width="100" height="50"\n'
            '     inkscape:zoom="2.5"\n'
            '     sodipodi:docname="deep.svg">\n'
            "  <!-- Exported from Inkscape 1.3 -->\n"
            "  <title>Deep Assembly</title>\n"
            "  <desc>Cosmetic viewport revision</desc>\n"
            '  <sodipodi:namedview id="base" inkscape:cx="50" inkscape:cy="25"/>\n'
            "  <metadata><rdf:RDF><dc:title>Deep</dc:title></rdf:RDF></metadata>\n"
            f"  {churned_text}\n"
            f"  {open_groups}{churned_leaf}{close_groups}\n"
            "</svg>\n"
        )
        svg_path.write_bytes(churned_svg.encode("utf-8"))

        sigs_churned = ts.compute_svg_geometry_sigs(churned_svg)
        self.assertEqual(sigs_churned["*"], star_sig_before)
        self.assertEqual(sigs_churned["#deep_cut"], cut_sig_before)
        self.assertEqual(sigs_churned["deep_cut"], cut_sig_before)

        rc_tri1, out_tri1, err_tri1 = self._run_cli([str(repo), "--triage"])
        self.assertEqual(rc_tri1, 0, msg=err_tri1)
        self.assertIn("STATE: CLEAN", out_tri1)
        rc_chk1, out_chk1, err_chk1 = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk1, 0, msg=err_chk1)
        self.assertIn("CLEAN", out_chk1)

        rc_sync1, _, err_sync1 = self._run_cli([str(repo), "--sync"])
        self.assertEqual(rc_sync1, 0, msg=err_sync1)
        self.assertNotIn("[SIG_DRIFT:", (repo / "TOKENME.txt").read_text(encoding="utf-8"))
        self.assertEqual(self._run_cli([str(repo), "--check"])[0], 0)

        mutated_svg = churned_svg.replace("M0 0 L10 0 L10 5 Z", "M0 0 L14 0 L14 5 Z")
        svg_path.write_bytes(mutated_svg.encode("utf-8"))

        rc_sync2, _, err_sync2 = self._run_cli([str(repo), "--sync"])
        self.assertEqual(rc_sync2, 0, msg=err_sync2)
        tok_drifted = (repo / "TOKENME.txt").read_text(encoding="utf-8")
        self.assertIn("[SIG_DRIFT:", self._find_file_row(tok_drifted, "deep.svg"))
        self.assertIn("# [SIG_DRIFT:", tok_drifted)

        rc_tri2, out_tri2, err_tri2 = self._run_cli([str(repo), "--triage"])
        self.assertEqual(rc_tri2, 0, msg=err_tri2)
        self.assertIn("WHY_ANCHOR_DRIFT", out_tri2)

        rc_chk2, _, err_chk2 = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk2, 2)
        self.assertIn("WHY_ANCHOR_DRIFT", err_chk2)

        rc_ack, _, err_ack = self._run_cli([str(repo), "--ack", "deep.svg"])
        self.assertEqual(rc_ack, 0, msg=err_ack)

        tok_acked = (repo / "TOKENME.txt").read_text(encoding="utf-8")
        self.assertNotIn("[SIG_DRIFT:", tok_acked)
        edge_lines_after = [
            ln for ln in tok_acked.splitlines() if ln.startswith(edge_prefix)
        ]
        self.assertEqual(len(edge_lines_after), 1)
        m_edge_after = ts.RE_SIG_TAG.search(edge_lines_after[0])
        self.assertIsNotNone(m_edge_after)
        assert m_edge_after is not None
        self.assertNotEqual(m_edge_after.group(1).lower(), edge_sig_before)

        why_acked = why_path.read_text(encoding="utf-8")
        m_star_after = re.search(r"\| `\*` `\[#sig:([0-9a-f]{6})\]` \|", why_acked)
        m_cut_after = re.search(r"\| `#deep_cut` `\[#sig:([0-9a-f]{6})\]` \|", why_acked)
        self.assertIsNotNone(m_star_after)
        self.assertIsNotNone(m_cut_after)
        assert m_star_after is not None
        assert m_cut_after is not None
        self.assertNotEqual(m_star_after.group(1), star_sig_before)
        self.assertNotEqual(m_cut_after.group(1), cut_sig_before)

        rc_chk3, out_chk3, err_chk3 = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk3, 0, msg=err_chk3)
        self.assertIn("CLEAN", out_chk3)

    def test_06_oversize_svg_cold_payload_demotion_skips_xml_parse(self) -> None:
        """Verify SVGs exceeding cold_raster_max_mb demote to [COLD_PAYLOAD], skip XML parsing, and bind '*' to source_hash."""
        repo = self.tmp_dir / "svg_oversize_repo"
        repo.mkdir()
        (repo / "app.py").write_bytes(b"def run() -> int:\n    return 1\n")
        self._write_config(
            repo,
            b'{"config_version": 2, "discovery": {"cold_raster_max_mb": 1}}\n',
        )

        header = '<svg xmlns="http://www.w3.org/2000/svg"><title>Large Fabrication Layout</title>\n'
        row_chunk = '<g id="cell_0"><path d="M0 0 L100 0 L100 100 L0 100 Z"/></g>\n'
        repeat_count = (1_048_576 // len(row_chunk)) + 64
        oversize_svg_bytes = (header + (row_chunk * repeat_count) + "</svg>\n").encode("utf-8")
        self.assertGreater(len(oversize_svg_bytes), 1_048_576)
        svg_path = repo / "oversize.svg"
        svg_path.write_bytes(oversize_svg_bytes)

        cfg = ts.load_repo_config(repo)
        with mock.patch.object(
            ts,
            "_analyze_svg_tree",
            side_effect=AssertionError("_analyze_svg_tree must not execute on COLD_PAYLOAD SVG"),
        ):
            info = ts.inspect_opaque_candidate(svg_path, "oversize.svg", cfg=cfg)
            self.assertIsNotNone(info)
            assert info is not None
            self.assertTrue(info.is_cold_payload)
            self.assertEqual(info.sidecar_rel_path, "oversize.svg.skim.txt")
            self.assertEqual(info.pre_scraped_meta, "Large Fabrication Layout")
            self.assertEqual(info.svg_anchor_sigs, {"*": ts.short_sig_hex(info.source_hash)})

            rc_init, _, err_init = self._run_cli([str(repo), "--init"])
            self.assertEqual(rc_init, 0, msg=err_init)
            self._hydrate_all_shards(
                repo,
                topology_edge="app.py::run -> TOKENME.txt::[FILES] : Entrypoint",
                role_text="Short module summary.",
            )
            rc_sync, _, err_sync = self._run_cli([str(repo), "--sync"])
            self.assertEqual(rc_sync, 0, msg=err_sync)
            rc_tri, out_tri, err_tri = self._run_cli([str(repo), "--triage"])
            self.assertEqual(rc_tri, 0, msg=err_tri)
            self.assertIn("STATE: CLEAN", out_tri)
            rc_chk, out_chk, err_chk = self._run_cli([str(repo), "--check"])
            self.assertEqual(rc_chk, 0, msg=err_chk)
            self.assertIn("CLEAN", out_chk)

        tok_txt = (repo / "TOKENME.txt").read_text(encoding="utf-8")
        self.assertIn("`oversize.svg` `[COLD_PAYLOAD]`", tok_txt)

        direct_svg = (
            '<svg xmlns="http://www.w3.org/2000/svg"><title>Direct Cap Check</title>'
            + ("<path d='M0 0 L10 10'/>" * 40)
            + "</svg>"
        )
        self.assertGreater(len(direct_svg.encode("utf-8")), 512)
        with mock.patch.object(
            ts.ET,
            "fromstring",
            side_effect=AssertionError("ET.fromstring must not run above max_xml_bytes"),
        ):
            fb_sigs, fb_meta = ts._analyze_svg_tree(
                direct_svg, collect_meta=True, max_xml_bytes=512
            )
        self.assertEqual(set(fb_sigs.keys()), {"*"})
        self.assertRegex(fb_sigs["*"], r"^[0-9a-f]{6}$")
        self.assertEqual(fb_sigs["*"], ts.short_sig_hex(" ".join(direct_svg.split())))
        self.assertEqual(fb_meta, "Direct Cap Check")

        big_ws_svg = "  <svg>\n\t" + ("<g id='a'>  x\r\n" * 5000) + "</svg>  "
        self.assertGreater(len(big_ws_svg), ts.STREAM_CHUNK_BYTES)
        self.assertEqual(
            ts._svg_whitespace_norm_sig(big_ws_svg),
            ts.short_sig_hex(" ".join(big_ws_svg.split())),
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)

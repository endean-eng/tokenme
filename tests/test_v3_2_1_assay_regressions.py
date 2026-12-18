from __future__ import annotations

import os
import unittest

try:
    from tests.harness import TokenmeTestCase, load_tokenme_sync_module
except ImportError:
    from harness import TokenmeTestCase, load_tokenme_sync_module


ts = load_tokenme_sync_module()


class TokenmeSyncV321AssayRegressionsTestSuite(TokenmeTestCase):
    ts_mod = ts
    tmp_prefix = "tokenme_test_v321_assay_"

    def test_01_cand_f02_why_check_watch_traversal_and_symlink_confinement(self) -> None:
        parent_dir = self.tmp_dir / "cand_f02"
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

    def test_02_cand_f03_deleted_or_symlinked_mounted_domain_shard_fails_check(self) -> None:
        repo = self.tmp_dir / "cand_f03_repo"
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

    def test_03_cand_f04_reversed_character_ranges_in_gitignore_and_dockerignore(self) -> None:
        repo = self.tmp_dir / "cand_f04_repo"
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
        self.assertTrue(matcher.is_entry_ignored("mod.pyc", "mod.pyc", is_dir=False))
        self.assertTrue(matcher.is_entry_ignored("mod.pyo", "mod.pyo", is_dir=False))
        self.assertTrue(matcher.is_entry_ignored("mod.pyd", "mod.pyd", is_dir=False))
        self.assertFalse(matcher.is_entry_ignored("mod.pyz", "mod.pyz", is_dir=False))

        spec = ts.compile_ignore_spec(
            ["*.py[cod]", "build_[9-0]/", "docs/archive_[2026-01]/"]
        )
        self.assertTrue(ts.is_ignored("mod.pyd", "mod.pyd", False, spec))
        self.assertTrue(ts.is_ignored("build_[9-0]", "build_[9-0]", True, spec))
        self.assertTrue(
            ts.is_ignored("docs/archive_[2026-01]", "archive_[2026-01]", True, spec)
        )
        self.assertFalse(ts.is_ignored("mod.pyz", "mod.pyz", False, spec))

    def test_04_cand_f05_ack_preserves_malformed_and_ovrd_topology_edges(self) -> None:
        repo = self.tmp_dir / "cand_f05_repo"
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

        tok_targeted = tok_post_ack.replace(
            "malformed_edge_missing_arrow_and_colon",
            "b.py::beta -> broken_target_missing_colon",
            1,
        )
        tok_path.write_bytes(tok_targeted.encode("utf-8"))
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        tok_snap = tok_path.read_bytes()
        rc_rej, _, err_rej = self._run_cli([str(repo), "--ack", "b.py"])
        self.assertEqual(rc_rej, 2)
        self.assertIn("[ACK REJECTED]", err_rej)
        self.assertEqual(tok_path.read_bytes(), tok_snap)

        repo_ovrd = self.tmp_dir / "cand_f05_ovrd_repo"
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


if __name__ == "__main__":
    unittest.main(verbosity=2)

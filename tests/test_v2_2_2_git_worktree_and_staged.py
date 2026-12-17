from __future__ import annotations

import shutil
import subprocess
import unittest
from pathlib import Path
from typing import List
from unittest import mock

try:
    from tests.harness import TokenmeTestCase, load_tokenme_sync_module
except ImportError:
    from harness import TokenmeTestCase, load_tokenme_sync_module


ts = load_tokenme_sync_module()


class TokenmeSyncV222WorktreeAndStagedTestSuite(TokenmeTestCase):

    ts_mod = ts
    tmp_prefix = "tokenme_test_v222_"

    def _require_git(self) -> None:
        if shutil.which("git") is None:
            self.skipTest("git executable not available in environment.")

    def _git(
        self, cwd: Path, args: List[str], check: bool = True
    ) -> subprocess.CompletedProcess:
        proc = subprocess.run(
            ["git"] + args,
            cwd=str(cwd),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=False,
        )
        if check and proc.returncode != 0:
            self.fail(
                f"git {' '.join(args)} failed ({proc.returncode}): {proc.stderr or proc.stdout}"
            )
        return proc

    def _init_git_repo(self, repo_dir: Path) -> None:
        self._git(repo_dir, ["init"])
        self._git(repo_dir, ["config", "user.email", "test@tokenme.local"])
        self._git(repo_dir, ["config", "user.name", "Tokenme Test"])
        self._git(repo_dir, ["config", "core.autocrlf", "false"])

    def test_01_worktree_git_pointer_file_exclusion_and_merkle_parity(self) -> None:
        dir_repo = self.tmp_dir / "dir_repo"
        wt_repo = self.tmp_dir / "wt_repo"
        dir_repo.mkdir()
        wt_repo.mkdir()

        sample_code = "def compute(value: int) -> int:\n    return value * 2\n"
        (dir_repo / "app.py").write_bytes(sample_code.encode("utf-8"))
        (wt_repo / "app.py").write_bytes(sample_code.encode("utf-8"))

        (dir_repo / ".git").mkdir()
        (wt_repo / ".git").write_bytes(b"gitdir: /nonexistent/worktrees/agent\n")

        self.assertIsNone(ts.resolve_git_info_exclude_fallback(wt_repo))
        self.assertTrue(ts.is_ignored(".git", ".git", False, []))
        self.assertTrue(ts.is_ignored(".GIT", ".GIT", False, []))

        for repo in (dir_repo, wt_repo):
            rc_init, _, err_init = self._run_cli([str(repo), "--init"])
            self.assertEqual(rc_init, 0, msg=err_init)
            self._hydrate_all_shards(repo)
            rc_sync, _, err_sync = self._run_cli([str(repo), "--sync"])
            self.assertEqual(rc_sync, 0, msg=err_sync)
            rc_chk, _, err_chk = self._run_cli([str(repo), "--check"])
            self.assertEqual(rc_chk, 0, msg=err_chk)

        dir_bytes = (dir_repo / "TOKENME.txt").read_bytes()
        wt_bytes = (wt_repo / "TOKENME.txt").read_bytes()
        self.assertNotIn(b"| `.git` ", dir_bytes)
        self.assertNotIn(b"| `.git` ", wt_bytes)
        self.assertEqual(dir_bytes, wt_bytes)

    def test_02_polluted_manifest_dot_git_self_heal(self) -> None:
        (self.tmp_dir / "app.py").write_bytes(
            b"def run(x: int) -> int:\n    return x + 1\n"
        )
        (self.tmp_dir / ".git").write_bytes(b"gitdir: /nonexistent/worktrees/agent\n")

        rc_init, _, err_init = self._run_cli([str(self.tmp_dir), "--init"])
        self.assertEqual(rc_init, 0, msg=err_init)
        self._hydrate_all_shards(self.tmp_dir)
        rc_sync1, _, err_sync1 = self._run_cli([str(self.tmp_dir), "--sync"])
        self.assertEqual(rc_sync1, 0, msg=err_sync1)

        t_path = self.tmp_dir / "TOKENME.txt"
        raw_txt = t_path.read_text(encoding="utf-8")
        polluted_row = (
            "| `.git` `[L1-L1]` | `DOMAIN_CODE` (<=88 B) | `deadbeef:cafe01` | "
            "`module_script` | Polluted git pointer entry. |"
        )
        polluted_txt = raw_txt.rstrip() + "\n" + polluted_row + "\n"
        stamped_polluted, _ = ts.stamp_state_root_in_text(
            polluted_txt, self.tmp_dir / "AGENTS.md"
        )
        t_path.write_bytes(stamped_polluted.encode("utf-8"))
        self.assertIn("| `.git` ", t_path.read_text(encoding="utf-8"))

        rc_sync2, _, err_sync2 = self._run_cli([str(self.tmp_dir), "--sync"])
        self.assertEqual(rc_sync2, 0, msg=err_sync2)
        healed_txt = t_path.read_text(encoding="utf-8")
        self.assertNotIn("| `.git` ", healed_txt)
        self.assertIn("| `app.py` ", healed_txt)

        rc_chk, out_chk, err_chk = self._run_cli([str(self.tmp_dir), "--check"])
        self.assertEqual(rc_chk, 0, msg=err_chk)
        self.assertIn("CLEAN", out_chk)

    def test_03_submodule_boundary_pruning_and_160000_gitlink_staged_immunity(self) -> None:
        self._require_git()
        repo = self.tmp_dir / "main_repo"
        submod_backing = self.tmp_dir / "submod_backing"
        repo.mkdir()
        submod_backing.mkdir()

        self._init_git_repo(submod_backing)
        (submod_backing / "mod.py").write_bytes(b"def sub_fn() -> int:\n    return 1\n")
        self._git(submod_backing, ["add", "-A"])
        self._git(submod_backing, ["commit", "-m", "submod init"])

        self._init_git_repo(repo)
        (repo / "app.py").write_bytes(b"def main_fn() -> int:\n    return 2\n")
        submod_dir = repo / "ext_mods" / "submod"
        submod_dir.mkdir(parents=True)
        (submod_dir / ".git").write_bytes(
            f"gitdir: {(submod_backing / '.git').as_posix()}\n".encode("utf-8")
        )
        (submod_dir / "mod.py").write_bytes(b"def nested_fn() -> int:\n    return 3\n")

        tokenme_dir = repo / ".tokenme"
        tokenme_dir.mkdir()
        (tokenme_dir / "local.json").write_bytes(b'{"local_cache": true}\n')
        (tokenme_dir / "config.json").write_bytes(b'{"profile": "A"}\n')

        recs_git, q_git, _, _ = ts.scan_repository(
            repo, max_size_bytes=1024 * 1024, leaf_len=6, dry_run=True
        )
        self.assertEqual([r.rel_path for r in recs_git], ["app.py"])
        self.assertEqual(q_git, [])

        with mock.patch.object(ts, "_GIT_EXECUTABLE", "__nonexistent_git_binary__"):
            recs_py, q_py, _, _ = ts.scan_repository(
                repo, max_size_bytes=1024 * 1024, leaf_len=6, dry_run=True
            )
        self.assertEqual([r.rel_path for r in recs_py], ["app.py"])
        self.assertEqual(q_py, [])

        rc_init, _, err_init = self._run_cli([str(repo), "--init"])
        self.assertEqual(rc_init, 0, msg=err_init)
        self._hydrate_all_shards(
            repo,
            topology_edge="app.py::* -> TOKENME.txt::[FILES] : Indexes core module",
        )
        rc_sync, _, err_sync = self._run_cli([str(repo), "--sync"])
        self.assertEqual(rc_sync, 0, msg=err_sync)

        manifest_txt = (repo / "TOKENME.txt").read_text(encoding="utf-8")
        self.assertNotIn("ext_mods/submod", manifest_txt)
        self.assertNotIn(".tokenme/", manifest_txt)

        self._git(repo, ["add", "AGENTS.md", "TOKENME.txt", "app.py"])
        self._git(
            repo,
            [
                "update-index",
                "--add",
                "--cacheinfo",
                "160000,1111111111111111111111111111111111111111,ext_mods/submod",
            ],
        )
        self._git(repo, ["add", "-f", ".tokenme/local.json"])

        rc_cfg_miss, _, err_cfg_miss = self._run_cli([str(repo), "--check", "--staged"])
        self.assertEqual(rc_cfg_miss, 2)
        self.assertIn("UNSTAGED_INDEXED_FILE", err_cfg_miss)
        self.assertIn(".tokenme/config.json", err_cfg_miss)

        self._git(repo, ["add", "-f", ".tokenme/config.json"])
        rc_ok, out_ok, err_ok = self._run_cli([str(repo), "--check", "--staged"])
        self.assertEqual(rc_ok, 0, msg=err_ok)
        self.assertIn("CLEAN", out_ok)

    def test_04_linked_worktree_commondir_info_exclude_and_nested_gitignore_parity(self) -> None:
        self._require_git()
        primary = self.tmp_dir / "primary"
        wt = self.tmp_dir / "linked_wt"
        primary.mkdir()
        self._init_git_repo(primary)
        (primary / "app.py").write_bytes(b"def core() -> int:\n    return 10\n")
        self._git(primary, ["add", "-A"])
        self._git(primary, ["commit", "-m", "primary init"])

        self._git(primary, ["worktree", "add", "-b", "wt-parity", str(wt)])
        self.addCleanup(
            lambda: subprocess.run(
                ["git", "-C", str(primary), "worktree", "remove", "--force", str(wt)],
                capture_output=True,
                check=False,
            )
        )

        excl_file = primary / ".git" / "info" / "exclude"
        excl_file.parent.mkdir(parents=True, exist_ok=True)
        excl_file.write_bytes(b"scratch_bench.py\ndocs/decisions/ADR-999*.md\n")

        self.assertTrue((wt / ".git").is_file())
        self.assertEqual(ts.resolve_git_info_exclude_fallback(wt), excl_file.resolve())

        (wt / "scratch_bench.py").write_bytes(b"def bench() -> None:\n    pass\n")
        dec_dir = wt / "docs" / "decisions"
        dec_dir.mkdir(parents=True)
        (dec_dir / "ADR-001_2026-12-17_Keep-Record.md").write_bytes(
            b"# ADR-001: Keep Record\n**Status:** Accepted\n\nBody.\n"
        )
        (dec_dir / "ADR-999_2026-12-17_Local-Scratch.md").write_bytes(
            b"# ADR-999: Local Scratch\n**Status:** Proposed\n\nScratch.\n"
        )
        pkg_dir = wt / "pkg"
        pkg_dir.mkdir()
        (pkg_dir / ".gitignore").write_bytes(b"*.py\n!keep.py\n")
        (pkg_dir / "drop.py").write_bytes(b"def dropped() -> int:\n    return 0\n")
        (pkg_dir / "keep.py").write_bytes(b"def kept() -> int:\n    return 1\n")

        rc_init, _, err_init = self._run_cli([str(wt), "--init"])
        self.assertEqual(rc_init, 0, msg=err_init)
        self._hydrate_all_shards(
            wt,
            topology_edge="app.py::* -> TOKENME.txt::[FILES] : Indexes linked worktree module",
        )
        rc_sync_git, _, err_sync_git = self._run_cli([str(wt), "--sync"])
        self.assertEqual(rc_sync_git, 0, msg=err_sync_git)
        rc_chk_git, _, err_chk_git = self._run_cli([str(wt), "--check"])
        self.assertEqual(rc_chk_git, 0, msg=err_chk_git)

        txt_git = (wt / "TOKENME.txt").read_text(encoding="utf-8")
        self.assertIn("# ADR_COUNT: 1", txt_git)
        self.assertIn("ADR-001_2026-12-17_Keep-Record.md", txt_git)
        self.assertNotIn("ADR-999_2026-12-17_Local-Scratch.md", txt_git)
        self.assertIn("| `app.py` ", txt_git)
        self.assertIn("| `pkg/keep.py` ", txt_git)
        self.assertNotIn("scratch_bench.py", txt_git)
        self.assertNotIn("pkg/drop.py", txt_git)
        self.assertNotIn("| `.git` ", txt_git)

        with mock.patch.object(ts, "_GIT_EXECUTABLE", "__nonexistent_git_binary__"):
            rc_sync_py, _, err_sync_py = self._run_cli([str(wt), "--sync"])
            self.assertEqual(rc_sync_py, 0, msg=err_sync_py)
            rc_chk_py, _, err_chk_py = self._run_cli([str(wt), "--check"])
            self.assertEqual(rc_chk_py, 0, msg=err_chk_py)

        txt_py = (wt / "TOKENME.txt").read_text(encoding="utf-8")
        self.assertEqual(txt_py, txt_git)

    def test_05_untracked_indexed_files_non_blocking_advisory(self) -> None:
        self._require_git()
        self._init_git_repo(self.tmp_dir)
        (self.tmp_dir / "app.py").write_bytes(b"def run() -> int:\n    return 1\n")

        rc_init, _, err_init = self._run_cli([str(self.tmp_dir), "--init"])
        self.assertEqual(rc_init, 0, msg=err_init)
        self._hydrate_all_shards(self.tmp_dir)
        rc_sync0, _, err_sync0 = self._run_cli([str(self.tmp_dir), "--sync"])
        self.assertEqual(rc_sync0, 0, msg=err_sync0)
        self._git(self.tmp_dir, ["add", "-A"])
        self._git(self.tmp_dir, ["commit", "-m", "baseline"])

        (self.tmp_dir / "notes.py").write_bytes(b"def note() -> str:\n    return 'ok'\n")

        rc_sync1, _, err_sync1 = self._run_cli([str(self.tmp_dir), "--sync"])
        self.assertEqual(rc_sync1, 0, msg=err_sync1)
        self.assertIn("[ADVISORY: UNTRACKED_INDEXED_FILES]", err_sync1)
        self.assertIn("notes.py", err_sync1)

        self._hydrate_all_shards(self.tmp_dir)
        rc_sync2, _, err_sync2 = self._run_cli([str(self.tmp_dir), "--sync"])
        self.assertEqual(rc_sync2, 0, msg=err_sync2)
        self.assertIn("[ADVISORY: UNTRACKED_INDEXED_FILES]", err_sync2)
        self.assertIn("notes.py", err_sync2)

        rc_tri, out_tri, err_tri = self._run_cli([str(self.tmp_dir), "--triage"])
        self.assertEqual(rc_tri, 0, msg=err_tri)
        self.assertIn("STATE: CLEAN | ADVISORIES: 1", out_tri)
        self.assertIn("UNTRACKED_INDEXED_FILES (ADVISORY)", out_tri)
        self.assertIn("[ADVISORY: UNTRACKED_INDEXED_FILES]", out_tri)
        self.assertIn("notes.py", out_tri)

        rc_tri_chk, _, err_tri_chk = self._run_cli([str(self.tmp_dir), "--triage", "--check"])
        self.assertEqual(rc_tri_chk, 0, msg=err_tri_chk)

    def test_06_partial_staging_unstaged_indexed_file_gate(self) -> None:
        self._require_git()
        self._init_git_repo(self.tmp_dir)
        (self.tmp_dir / "app.py").write_bytes(b"def run() -> int:\n    return 1\n")

        self._run_cli([str(self.tmp_dir), "--init"])
        self._hydrate_all_shards(self.tmp_dir)
        self._run_cli([str(self.tmp_dir), "--sync"])
        self._git(self.tmp_dir, ["add", "-A"])
        self._git(self.tmp_dir, ["commit", "-m", "baseline"])

        (self.tmp_dir / "new_mod.py").write_bytes(b"def helper() -> int:\n    return 42\n")
        self._run_cli([str(self.tmp_dir), "--sync"])
        self._hydrate_all_shards(self.tmp_dir)
        self._run_cli([str(self.tmp_dir), "--sync"])
        self._git(self.tmp_dir, ["add", "TOKENME.txt"])

        rc_plain, _, err_plain = self._run_cli([str(self.tmp_dir), "--check"])
        self.assertEqual(rc_plain, 0, msg=err_plain)

        rc_staged, _, err_staged = self._run_cli([str(self.tmp_dir), "--check", "--staged"])
        self.assertEqual(rc_staged, 2)
        self.assertIn("UNSTAGED_INDEXED_FILE", err_staged)
        self.assertIn("new_mod.py", err_staged)

    def test_07_late_stage_addition_and_worktree_index_mismatch_gates(self) -> None:
        self._require_git()
        self._init_git_repo(self.tmp_dir)
        app_path = self.tmp_dir / "app.py"
        app_path.write_bytes(b"def run() -> int:\n    return 1\n")

        self._run_cli([str(self.tmp_dir), "--init"])
        self._hydrate_all_shards(self.tmp_dir)
        self._run_cli([str(self.tmp_dir), "--sync"])
        self._git(self.tmp_dir, ["add", "-A"])
        self._git(self.tmp_dir, ["commit", "-m", "baseline"])

        rc_base, _, err_base = self._run_cli([str(self.tmp_dir), "--check", "--staged"])
        self.assertEqual(rc_base, 0, msg=err_base)

        (self.tmp_dir / ".gitkeep").write_bytes(b"")
        self._git(self.tmp_dir, ["add", ".gitkeep"])
        rc_keep, _, err_keep = self._run_cli([str(self.tmp_dir), "--check", "--staged"])
        self.assertEqual(rc_keep, 0, msg=err_keep)

        (self.tmp_dir / "extra.py").write_bytes(b"def extra() -> int:\n    return 9\n")
        self._git(self.tmp_dir, ["add", "extra.py"])
        rc_unidx, _, err_unidx = self._run_cli([str(self.tmp_dir), "--check", "--staged"])
        self.assertEqual(rc_unidx, 2)
        self.assertIn("UNINDEXED_STAGED_FILE", err_unidx)
        self.assertIn("extra.py", err_unidx)

        self._git(self.tmp_dir, ["rm", "-f", "extra.py"])
        rc_restored, _, err_restored = self._run_cli([str(self.tmp_dir), "--check", "--staged"])
        self.assertEqual(rc_restored, 0, msg=err_restored)

        app_path.write_bytes(b"# comment delta 1\ndef run() -> int:\n    return 1\n")
        rc_wt1, _, err_wt1 = self._run_cli([str(self.tmp_dir), "--check", "--staged"])
        self.assertEqual(rc_wt1, 2)
        self.assertIn("WORKTREE_INDEX_MISMATCH", err_wt1)
        self.assertIn("app.py", err_wt1)

        rc_sync1, _, err_sync1 = self._run_cli([str(self.tmp_dir), "--sync"])
        self.assertEqual(rc_sync1, 0, msg=err_sync1)
        self._git(self.tmp_dir, ["add", "app.py"])
        rc_wt2, _, err_wt2 = self._run_cli([str(self.tmp_dir), "--check", "--staged"])
        self.assertEqual(rc_wt2, 2)
        self.assertIn("WORKTREE_INDEX_MISMATCH", err_wt2)
        self.assertIn("TOKENME.txt", err_wt2)

        self._git(self.tmp_dir, ["add", "TOKENME.txt"])
        rc_clean2, _, err_clean2 = self._run_cli([str(self.tmp_dir), "--check", "--staged"])
        self.assertEqual(rc_clean2, 0, msg=err_clean2)

        app_path.write_bytes(b"# comment delta 2\ndef run() -> int:\n    return 1\n")
        self._git(self.tmp_dir, ["add", "app.py"])
        rc_wt3, _, err_wt3 = self._run_cli([str(self.tmp_dir), "--check", "--staged"])
        self.assertEqual(rc_wt3, 2)
        self.assertIn("WORKTREE_INDEX_MISMATCH", err_wt3)
        self.assertIn("app.py", err_wt3)

        rc_sync2, _, err_sync2 = self._run_cli([str(self.tmp_dir), "--sync"])
        self.assertEqual(rc_sync2, 0, msg=err_sync2)
        self._git(self.tmp_dir, ["add", "-A"])
        rc_final, out_final, err_final = self._run_cli([str(self.tmp_dir), "--check", "--staged"])
        self.assertEqual(rc_final, 0, msg=err_final)
        self.assertIn("staged Git index parity verified CLEAN", out_final)

    def test_08_cli_flag_misuse_parent_escape_guard_and_crlf_size_parity(self) -> None:
        for bad_args in (
            [str(self.tmp_dir), "--staged"],
            [str(self.tmp_dir), "--sync", "--staged"],
            [str(self.tmp_dir), "--triage", "--check", "--staged"],
        ):
            rc_bad, _, err_bad = self._run_cli(bad_args)
            self.assertEqual(rc_bad, 1, msg=f"expected exit 1 for {bad_args}")
            self.assertIn("--staged", err_bad)

        if shutil.which("git") is not None:
            outer = self.tmp_dir / "outer_git"
            nested = outer / "standalone_sub"
            nested.mkdir(parents=True)
            self._init_git_repo(outer)
            mod_p = nested / "mod.py"
            mod_p.write_bytes(b"def alpha(x: int) -> int:\n    return x + 1\n")
            self._run_cli([str(nested), "--init"])
            self._hydrate_all_shards(nested)
            self._run_cli([str(nested), "--sync"])

            self.assertFalse(ts._has_own_git_marker(nested))
            rc_non_git, _, err_non_git = self._run_cli([str(nested), "--check", "--staged"])
            self.assertEqual(rc_non_git, 1)
            self.assertIn(".git not found", err_non_git)

            mod_p.write_bytes(b"def alpha(x: int, y: int) -> int:\n    return x + y\n")
            with mock.patch.object(
                ts.subprocess, "run", wraps=ts.subprocess.run
            ) as mock_run:
                rc_tri, _, err_tri = self._run_cli([str(nested), "--triage"])
            self.assertEqual(rc_tri, 0, msg=err_tri)
            mock_run.assert_not_called()

        lf_dir = self.tmp_dir / "lf_repo"
        crlf_dir = self.tmp_dir / "crlf_repo"
        lf_dir.mkdir()
        crlf_dir.mkdir()

        lf_bytes = ("a = 123\n" * 500).encode("utf-8")
        crlf_bytes = ("a = 123\r\n" * 500).encode("utf-8")
        self.assertEqual(len(lf_bytes), 4000)
        self.assertEqual(len(crlf_bytes), 4500)

        (lf_dir / "data.py").write_bytes(lf_bytes)
        (crlf_dir / "data.py").write_bytes(crlf_bytes)

        lf_recs, lf_q, _, _ = ts.scan_repository(
            lf_dir, max_size_bytes=4096, leaf_len=6, dry_run=True
        )
        crlf_recs, crlf_q, _, _ = ts.scan_repository(
            crlf_dir, max_size_bytes=4096, leaf_len=6, dry_run=True
        )
        self.assertEqual(lf_q, [])
        self.assertEqual(crlf_q, [])
        self.assertEqual(len(lf_recs), 1)
        self.assertEqual(len(crlf_recs), 1)
        self.assertEqual(lf_recs[0].content_hash, crlf_recs[0].content_hash)
        self.assertEqual(lf_recs[0].byte_size, 4000)
        self.assertEqual(crlf_recs[0].byte_size, 4000)

        for repo in (lf_dir, crlf_dir):
            rc_init, _, err_init = self._run_cli([str(repo), "--init", "--max-size-kb", "4"])
            self.assertEqual(rc_init, 0, msg=err_init)
            self._hydrate_all_shards(repo)
            rc_sync, _, err_sync = self._run_cli([str(repo), "--sync", "--max-size-kb", "4"])
            self.assertEqual(rc_sync, 0, msg=err_sync)
            rc_chk, _, err_chk = self._run_cli([str(repo), "--check"])
            self.assertEqual(rc_chk, 0, msg=err_chk)

        self.assertEqual(
            (lf_dir / "TOKENME.txt").read_bytes(),
            (crlf_dir / "TOKENME.txt").read_bytes(),
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)

from __future__ import annotations

import ast
import contextlib
import importlib.metadata
import importlib.util
import io
import os
import re
import shutil
import subprocess
import sys
import unittest
import venv
from pathlib import Path
from typing import Any, Dict, List, Tuple
from unittest import mock

REPO_ROOT = Path(__file__).resolve().parent.parent
if not sys.path or sys.path[0] != str(REPO_ROOT):
    sys.path.insert(0, str(REPO_ROOT))

from tests.harness import TokenmeTestCase, load_tokenme_sync_module

ts = load_tokenme_sync_module(REPO_ROOT)
import tokenme


def _parse_toml_value(raw_val: str) -> Any:
    val = raw_val.strip()
    if val == "true":
        return True
    if val == "false":
        return False
    if val.startswith("{") or (val.startswith("[") and "{" in val):
        converted = re.sub(
            r'("(?:\\.|[^"\\])*")|(\b[A-Za-z0-9_-]+)\s*=',
            lambda m: m.group(1) if m.group(1) is not None else f'"{m.group(2)}":',
            val,
        )
        return ast.literal_eval(converted)
    return ast.literal_eval(val)


def _parse_pyproject_toml(text: str) -> Dict[str, Any]:
    root: Dict[str, Any] = {}
    current = root
    lines = text.splitlines()
    idx = 0
    while idx < len(lines):
        line = lines[idx].strip()
        idx += 1
        if not line or line.startswith("#"):
            continue
        if line.startswith("[") and line.endswith("]"):
            current = root
            for part in line[1:-1].strip().split("."):
                current = current.setdefault(part.strip(), {})
            continue
        key, raw_val = line.split("=", 1)
        val_buf = raw_val.strip()
        depth = val_buf.count("[") - val_buf.count("]")
        while depth > 0 and idx < len(lines):
            nxt = lines[idx].strip()
            idx += 1
            val_buf += "\n" + nxt
            depth += nxt.count("[") - nxt.count("]")
        current[key.strip()] = _parse_toml_value(val_buf)
    return root


class TokenmeSyncV241ADR021PackagingTestSuite(TokenmeTestCase):
    ts_mod = ts
    tmp_prefix = "tokenme_test_v241_adr021_"

    def _run_subprocess(
        self,
        cmd: List[str],
        cwd: Path,
        env: Dict[str, str],
    ) -> subprocess.CompletedProcess:
        return subprocess.run(
            cmd,
            cwd=str(cwd),
            env=env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=False,
        )

    def _run_cli_with_argv0(self, argv0: str, args: List[str]) -> Tuple[int, str, str]:
        out_buf = io.StringIO()
        err_buf = io.StringIO()
        with mock.patch.object(sys, "argv", [argv0] + args):
            with contextlib.redirect_stdout(out_buf), contextlib.redirect_stderr(err_buf):
                try:
                    rc = ts.main()
                except SystemExit as exc:
                    rc = int(exc.code) if exc.code is not None else 0
        return rc, out_buf.getvalue(), err_buf.getvalue()

    def test_01_pyproject_metadata_version_parity_and_inline_sharding(self) -> None:
        pyproject_path = REPO_ROOT / "pyproject.toml"
        raw_bytes = pyproject_path.read_bytes()
        self.assertFalse(raw_bytes.startswith(b"\xef\xbb\xbf"))
        raw_text = raw_bytes.decode("utf-8")
        data = _parse_pyproject_toml(raw_text)
        if sys.version_info >= (3, 11):
            import tomllib

            self.assertEqual(data, tomllib.loads(raw_text))

        self.assertEqual(data["build-system"]["requires"], ["setuptools>=64.0"])
        self.assertEqual(data["build-system"]["build-backend"], "setuptools.build_meta")

        proj = data["project"]
        self.assertEqual(proj["name"], "tokenme")
        self.assertEqual(proj["version"], "3.2.0")
        self.assertEqual(proj["version"], ts.VERSION)
        self.assertEqual(proj["version"], tokenme.VERSION)
        self.assertEqual(ts.SPEC_VERSION, "3.0")
        self.assertEqual(tokenme.SPEC_VERSION, "3.0")
        self.assertEqual(proj["requires-python"], ">=3.9")
        self.assertEqual(proj["dependencies"], [])
        self.assertEqual(proj["license"], {"text": "MIT AND CC-BY-4.0"})
        self.assertFalse(any(c.startswith("License ::") for c in proj["classifiers"]))

        urls = proj["urls"]
        self.assertTrue(urls)
        for url in urls.values():
            self.assertTrue(url.startswith("https://"), msg=f"Invalid URL: {url}")
            for bad_ch in ("[", "]", "(", ")"):
                self.assertNotIn(bad_ch, url)

        scripts = proj["scripts"]
        self.assertEqual(scripts["tokenme"], "tokenme_sync:cli_entry")
        self.assertEqual(scripts["tokenme-sync"], "tokenme_sync:cli_entry")

        st_cfg = data["tool"]["setuptools"]
        self.assertEqual(st_cfg["py-modules"], ["tokenme_sync"])
        self.assertEqual(st_cfg["packages"], ["tokenme"])
        self.assertIs(st_cfg["include-package-data"], False)

        engine_src = (REPO_ROOT / "tokenme_sync.py").read_text(encoding="utf-8")
        self.assertNotIn("TECH_DEBT_CONCESSION", engine_src)
        self.assertEqual(ts.classify_archetype("tokenme_sync.py"), "ORCHESTRATOR")

        records, _, _, _ = ts.scan_repository(
            REPO_ROOT,
            max_size_bytes=1024 * 1024,
            leaf_len=6,
            dry_run=True,
        )
        pkg_records = [r for r in records if r.subsystem == "tokenme"]
        self.assertEqual(len(pkg_records), 2)
        self.assertEqual(
            ts.evaluate_subdir_shard_trigger(pkg_records),
            (False, "INLINE_IN_ROOT"),
        )

    def test_02_cli_entry_exit_codes_and_module_cwd_parity(self) -> None:
        with mock.patch.object(sys, "argv", ["tokenme", "--dump-config"]):
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as cm_ok:
                    ts.cli_entry()
        self.assertEqual(cm_ok.exception.code, 0)

        missing_dir = self.tmp_dir / "does_not_exist"
        with mock.patch.object(sys, "argv", ["tokenme", str(missing_dir), "--check"]):
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as cm_missing:
                    ts.cli_entry()
        self.assertEqual(cm_missing.exception.code, 1)

        with mock.patch.object(sys, "argv", ["tokenme", "--staged"]):
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as cm_staged:
                    ts.cli_entry()
        self.assertEqual(cm_staged.exception.code, 1)

        cold_dir = self.tmp_dir / "cold_exit2"
        cold_dir.mkdir()
        (cold_dir / "app.py").write_bytes(b"def ping() -> int:\n    return 1\n")
        self.assertEqual(self._run_cli([str(cold_dir), "--init"])[0], 0)
        with mock.patch.object(sys, "argv", ["tokenme", str(cold_dir), "--check"]):
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as cm_dirty:
                    ts.cli_entry()
        self.assertEqual(cm_dirty.exception.code, 2)

        ext_dir = self.tmp_dir / "ext_cwd_repo"
        ext_dir.mkdir()
        (ext_dir / "worker.py").write_bytes(b"def run(val: int) -> int:\n    return val + 1\n")
        env = os.environ.copy()
        env["PYTHONPATH"] = str(REPO_ROOT)

        p_init = self._run_subprocess([sys.executable, "-m", "tokenme", "--init"], ext_dir, env)
        self.assertEqual(p_init.returncode, 0, msg=p_init.stderr or p_init.stdout)
        self.assertTrue((ext_dir / "TOKENME.txt").is_file())
        self.assertTrue((ext_dir / "AGENTS.md").is_file())

        self._hydrate_all_shards(ext_dir)
        p_sync = self._run_subprocess([sys.executable, "-m", "tokenme", "--sync"], ext_dir, env)
        self.assertEqual(p_sync.returncode, 0, msg=p_sync.stderr or p_sync.stdout)

        p_chk = self._run_subprocess([sys.executable, "-m", "tokenme", "--check"], ext_dir, env)
        self.assertEqual(p_chk.returncode, 0, msg=p_chk.stderr or p_chk.stdout)
        self.assertIn("CLEAN", p_chk.stdout)

    def test_03_static_state_root_invariance_and_cli_cmd_hint(self) -> None:
        fix_a = self.tmp_dir / "fix_a"
        fix_b = self.tmp_dir / "fix_b"
        fix_a.mkdir()
        fix_b.mkdir()
        sample = b"def compute(x: int) -> int:\n    return x * 2\n"
        (fix_a / "app.py").write_bytes(sample)
        (fix_b / "app.py").write_bytes(sample)

        env_a = os.environ.copy()
        env_a["PYTHONPATH"] = str(REPO_ROOT)
        env_b = os.environ.copy()
        env_b.pop("PYTHONPATH", None)

        pa = self._run_subprocess([sys.executable, "-m", "tokenme", "--init"], fix_a, env_a)
        pb = self._run_subprocess(
            [sys.executable, str(REPO_ROOT / "tokenme-sync.py"), "--init"], fix_b, env_b
        )
        self.assertEqual(pa.returncode, 0, msg=pa.stderr or pa.stdout)
        self.assertEqual(pb.returncode, 0, msg=pb.stderr or pb.stdout)

        agents_a = (fix_a / "AGENTS.md").read_bytes()
        agents_b = (fix_b / "AGENTS.md").read_bytes()
        tok_a = (fix_a / "TOKENME.txt").read_bytes()
        tok_b = (fix_b / "TOKENME.txt").read_bytes()
        self.assertEqual(agents_a, agents_b)
        self.assertEqual(tok_a, tok_b)

        cases = [
            ("/usr/local/bin/tokenme", "tokenme"),
            (r"C:\Python39\Scripts\tokenme-sync.exe", "tokenme-sync"),
            ("tokenme-script.py", "tokenme"),
            ("/repo/tokenme/__main__.py", "python -m tokenme"),
            ("tokenme-sync.py", "python tokenme-sync.py"),
        ]
        for argv0, expected_hint in cases:
            with mock.patch.object(sys, "argv", [argv0]):
                self.assertEqual(ts._cli_cmd_hint(), expected_hint)

            rc_t, out_t, err_t = self._run_cli_with_argv0(argv0, [str(fix_a), "--triage"])
            self.assertEqual(rc_t, 0, msg=err_t)
            self.assertIn(f"run `{expected_hint}`", out_t)

            rc_a, _, err_a = self._run_cli_with_argv0(
                argv0, [str(fix_a), "--ack", "untracked.py"]
            )
            self.assertEqual(rc_a, 2)
            self.assertIn("[ACK REJECTED]", err_a)
            self.assertIn(f"run `{expected_hint}` first", err_a)

        self.assertEqual((fix_a / "AGENTS.md").read_bytes(), agents_a)
        self.assertEqual((fix_a / "TOKENME.txt").read_bytes(), tok_a)

    def test_04_packaging_artifact_ignore_hygiene(self) -> None:
        repo = self.tmp_dir / "pkg_hygiene"
        (repo / "tokenme.egg-info").mkdir(parents=True)
        (repo / "build" / "lib").mkdir(parents=True)
        (repo / "dist").mkdir(parents=True)

        (repo / "app.py").write_bytes(b"def run() -> int:\n    return 42\n")
        (repo / "tokenme.egg-info" / "PKG-INFO").write_bytes(b"Metadata-Version: 2.1\nName: tokenme\n")
        (repo / "tokenme.egg-info" / "SOURCES.txt").write_bytes(b"pyproject.toml\ntokenme_sync.py\n")
        (repo / "tokenme.egg-info" / "entry_points.txt").write_bytes(
            b"[console_scripts]\ntokenme = tokenme_sync:cli_entry\n"
        )
        (repo / "build" / "lib" / "tokenme_sync.py").write_bytes(b"VERSION = '2.4.1'\n")
        (repo / "dist" / "tokenme-2.4.1-py3-none-any.whl").write_bytes(b"PK\x03\x04wheelbytes")
        (repo / "dist" / "tokenme-2.4.1.egg").write_bytes(b"PK\x03\x04eggbytes")

        rc_init, _, err_init = self._run_cli([str(repo), "--init"])
        self.assertEqual(rc_init, 0, msg=err_init)
        self._hydrate_all_shards(repo)

        rc_sync, _, err_sync = self._run_cli([str(repo), "--sync"])
        self.assertEqual(rc_sync, 0, msg=err_sync)

        rc_tri, out_tri, err_tri = self._run_cli([str(repo), "--triage"])
        self.assertEqual(rc_tri, 0, msg=err_tri)
        self.assertIn("STATE: CLEAN | ITEMS: 0", out_tri)

        rc_chk, out_chk, err_chk = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk, 0, msg=err_chk)
        self.assertIn("CLEAN", out_chk)

        tokenme_txt = (repo / "TOKENME.txt").read_text(encoding="utf-8")
        self.assertIn("`app.py`", tokenme_txt)
        for forbidden in (
            "egg-info",
            "PKG-INFO",
            "SOURCES.txt",
            "entry_points.txt",
            "build/lib",
            ".whl",
            ".egg",
            "[QUARANTINE]",
        ):
            self.assertNotIn(forbidden, tokenme_txt)
            self.assertNotIn(forbidden, out_tri)

        if shutil.which("git") is not None:
            self._init_git_repo(repo)
            self._git(repo, ["add", "app.py", "AGENTS.md", "TOKENME.txt"])
            self._git(repo, ["add", "-f", "tokenme.egg-info/PKG-INFO"])
            rc_st, out_st, err_st = self._run_cli([str(repo), "--check", "--staged"])
            self.assertEqual(rc_st, 0, msg=err_st)
            self.assertIn("CLEAN", out_st)

    def test_05_safepath_worktree_shim_and_standalone_fail_closed(self) -> None:
        safe_flags = ["-P"] if sys.version_info >= (3, 11) else []

        env_safe = os.environ.copy()
        env_safe["PYTHONSAFEPATH"] = "1"
        env_safe.pop("PYTHONPATH", None)
        p_dump = self._run_subprocess(
            [sys.executable, *safe_flags, str(REPO_ROOT / "tokenme-sync.py"), "--dump-config"],
            self.tmp_dir,
            env_safe,
        )
        self.assertEqual(p_dump.returncode, 0, msg=p_dump.stderr or p_dump.stdout)
        self.assertIn('"config_version": 2', p_dump.stdout)

        decoy_dir = self.tmp_dir / "decoy_site"
        decoy_dir.mkdir()
        (decoy_dir / "tokenme_sync.py").write_bytes(
            b"def main(argv=None):\n    raise RuntimeError('DECOY_IMPORTED')\n"
        )
        env_shadow = os.environ.copy()
        env_shadow["PYTHONPATH"] = str(decoy_dir)
        env_shadow.pop("PYTHONSAFEPATH", None)
        p_shadow = self._run_subprocess(
            [sys.executable, *safe_flags, str(REPO_ROOT / "tokenme-sync.py"), "--dump-config"],
            self.tmp_dir,
            env_shadow,
        )
        self.assertEqual(p_shadow.returncode, 0, msg=p_shadow.stderr or p_shadow.stdout)
        self.assertNotIn("DECOY_IMPORTED", p_shadow.stderr)
        self.assertIn('"config_version": 2', p_shadow.stdout)

        iso_dir = self.tmp_dir / "raw_download"
        iso_dir.mkdir()
        shutil.copy2(REPO_ROOT / "tokenme-sync.py", iso_dir / "tokenme-sync.py")
        p_iso = self._run_subprocess(
            [sys.executable, "-S", *safe_flags, str(iso_dir / "tokenme-sync.py"), "--check"],
            iso_dir,
            env_safe,
        )
        self.assertEqual(p_iso.returncode, 2, msg=p_iso.stderr or p_iso.stdout)
        self.assertIn("releases/latest/download/tokenme-sync.py", p_iso.stderr)
        self.assertIn("uvx", p_iso.stderr)
        self.assertNotIn("[https://", p_iso.stderr)

    def test_06_offline_editable_venv_console_scripts(self) -> None:
        """Verify offline editable installation and console_scripts execution in a venv.

        Why not pass raw self.tmp_dir directly to venv.EnvBuilder: Windows %TEMP%
        frequently supplies 8.3 short paths (e.g. RUNNER~1) that emit stderr
        path-redirect warnings; resolving Path(self.tmp_dir).resolve() first
        canonicalizes the path across Python 3.9--3.14 on Windows CI.
        """
        if importlib.util.find_spec("pip") is None:
         self.skipTest("setuptools>=64.0 and pip are required for offline editable venv smoke test.")
        try:
            st_version = importlib.metadata.version("setuptools")
        except importlib.metadata.PackageNotFoundError:
            self.skipTest("setuptools>=64.0 and pip are required for offline editable venv smoke test.")
        m_major = re.match(r"^(\d+)", st_version.strip())
        if m_major is None or int(m_major.group(1)) < 64:
         self.skipTest(
             f"PEP 660 setuptools>=64.0 is required for offline editable venv smoke test (found {st_version})."
         )
        st_build_meta = importlib.import_module("setuptools.build_meta")
        if not hasattr(st_build_meta, "build_editable"):
            self.skipTest("PEP 660 setuptools>=64.0 (build_editable) is required for offline editable venv smoke test.")
        
        base_tmp = Path(self.tmp_dir).resolve()
        pkg_src = base_tmp / "pkg_src"
        pkg_src.mkdir()
        for fname in ("pyproject.toml", "README.md", "LICENSE", "tokenme_sync.py", "tokenme-sync.py"):
            shutil.copy2(REPO_ROOT / fname, pkg_src / fname)
        shutil.copytree(
            REPO_ROOT / "tokenme",
            pkg_src / "tokenme",
            ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
        )

        venv_dir = base_tmp / "venv"
        venv.EnvBuilder(system_site_packages=True, with_pip=False).create(str(venv_dir))
        bin_dir = venv_dir / ("Scripts" if os.name == "nt" else "bin")
        venv_py = bin_dir / ("python.exe" if os.name == "nt" else "python")
        self.assertTrue(venv_py.is_file(), msg=f"Missing venv python at {venv_py}")

        install_env = os.environ.copy()
        install_env.pop("PYTHONPATH", None)
        p_inst = self._run_subprocess(
            [
                str(venv_py),
                "-m",
                "pip",
                "install",
                "--no-build-isolation",
                "--no-deps",
                "--force-reinstall",
                "--editable",
                str(pkg_src),
            ],
            pkg_src,
            install_env,
        )
        self.assertEqual(p_inst.returncode, 0, msg=p_inst.stderr or p_inst.stdout)

        exe_suffix = ".exe" if os.name == "nt" else ""
        tokenme_bin = bin_dir / f"tokenme{exe_suffix}"
        tokenme_sync_bin = bin_dir / f"tokenme-sync{exe_suffix}"
        if os.name == "nt" and not tokenme_bin.is_file():
            tokenme_bin = bin_dir / "tokenme"
        if os.name == "nt" and not tokenme_sync_bin.is_file():
            tokenme_sync_bin = bin_dir / "tokenme-sync"
        self.assertTrue(tokenme_bin.is_file(), msg=f"Missing console script: {tokenme_bin}")
        self.assertTrue(tokenme_sync_bin.is_file(), msg=f"Missing console script: {tokenme_sync_bin}")

        target_cwd = base_tmp / "venv_target"
        target_cwd.mkdir()
        (target_cwd / "app.py").write_bytes(b"def double(n: int) -> int:\n    return n * 2\n")

        p_init = self._run_subprocess([str(tokenme_bin), "--init"], target_cwd, install_env)
        self.assertEqual(p_init.returncode, 0, msg=p_init.stderr or p_init.stdout)

        self._hydrate_all_shards(target_cwd)

        p_sync = self._run_subprocess([str(tokenme_sync_bin), "--sync"], target_cwd, install_env)
        self.assertEqual(p_sync.returncode, 0, msg=p_sync.stderr or p_sync.stdout)

        p_chk = self._run_subprocess([str(tokenme_bin), "--check"], target_cwd, install_env)
        self.assertEqual(p_chk.returncode, 0, msg=p_chk.stderr or p_chk.stdout)
        self.assertIn("CLEAN", p_chk.stdout)

        p_tri = self._run_subprocess(
            [str(tokenme_bin), "--triage", "--check"], target_cwd, install_env
        )
        self.assertEqual(p_tri.returncode, 0, msg=p_tri.stderr or p_tri.stdout)
        self.assertIn("STATE: CLEAN", p_tri.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)

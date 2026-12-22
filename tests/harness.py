"""Shared test harness utilities for loading tokenme-sync.py, running CLI commands, and hydrating shards."""

from __future__ import annotations

import contextlib
import importlib.util
import io
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from typing import Any, List, Optional, Sequence, Tuple


def load_tokenme_sync_module(base_dir: Optional[Path] = None) -> Any:
    """Load and cache the canonical tokenme_sync module from the repository root or CWD."""
    cached = sys.modules.get("tokenme_sync")
    if cached is not None:
        return cached
    root_dir = base_dir if base_dir is not None else Path(__file__).resolve().parent.parent
    candidates = [
        root_dir / "tokenme_sync.py",
        root_dir / "tokenme-sync.py",
        root_dir / "tokenme-sync-v2.1.1.py",
        root_dir / "tokenme-sync-v2.1.1.txt",
        Path.cwd() / "tokenme_sync.py",
        Path.cwd() / "tokenme-sync.py",
        Path.cwd() / "tokenme-sync-v2.1.1.txt",
    ]
    for cand in candidates:
        if cand.is_file():
            spec = importlib.util.spec_from_file_location("tokenme_sync", str(cand))
            if spec and spec.loader:
                mod = importlib.util.module_from_spec(spec)
                sys.modules["tokenme_sync"] = mod
                spec.loader.exec_module(mod)
                return mod
    raise FileNotFoundError(
        "Could not locate `tokenme-sync.py` (or `tokenme-sync-v2.1.1.txt`) in the current directory."
    )


def run_cli(ts_mod: Any, args: List[str]) -> Tuple[int, str, str]:
    """Invoke ts_mod.main() in-process with captured stdout/stderr and return (exit_code, stdout, stderr)."""
    out_buf = io.StringIO()
    err_buf = io.StringIO()
    old_argv = sys.argv
    try:
        sys.argv = ["tokenme-sync.py"] + args
        with contextlib.redirect_stdout(out_buf), contextlib.redirect_stderr(err_buf):
            try:
                rc = ts_mod.main()
            except SystemExit as exc:
                rc = int(exc.code) if exc.code is not None else 0
    finally:
        sys.argv = old_argv
    return rc, out_buf.getvalue(), err_buf.getvalue()


def hydrate_all_shards(
    ts_mod: Any,
    root: Path,
    topology_edge: Optional[str] = None,
    role_text: str = "Core deterministic module enforcing domain invariants.",
    hydrate_adr_touchpoints: bool = True,
    hydrate_skim_sidecars: bool = True,
    shards: Optional[Sequence[Path]] = None,
    adr_touchpoint_text: str = "TOKENME.txt",
    purpose_lines: Optional[Tuple[str, str, str]] = None,
) -> None:
    """Hydrate bootstrap placeholders across TOKENME shards, optionally filling ADR touchpoint stubs."""
    if topology_edge is None:
        first_py_file = None
        for p in sorted(root.rglob("*.py")):
            rel = p.relative_to(root).as_posix()
            if not rel.startswith("."):
                first_py_file = rel
                break
        target_endpoint = f"{first_py_file}::*" if first_py_file else "TOKENME.txt::[FILES]"
        edge_line = f"{target_endpoint} -> TOKENME.txt::[FILES] : Synchronizes AST coordinates and dual hashes"
    else:
        edge_line = topology_edge

    eff_purpose_lines = (
        purpose_lines
        if purpose_lines is not None
        else (
            "SYSTEM: Deterministic epistemic state compiler and repository router.",
            "BOUNDARY: Source AST and opaque assets -> Cryptographically locked TOKENME shards.",
            "RUNTIME: Python >= 3.9 Standard Library Only",
        )
    )

    if shards is None:
        target_shards, sidecar_paths = ts_mod._find_shards_and_sidecars(
            root, include_sidecars=hydrate_skim_sidecars
        )
    else:
        target_shards = list(shards)
        sidecar_paths = []

    for shard in target_shards:
        lines = shard.read_text(encoding="utf-8").splitlines()
        new_lines: List[str] = []
        i = 0
        while i < len(lines):
            line = lines[i]
            if line.strip().startswith("# [BOOTSTRAP_REQUIRED: POPULATE_PURPOSE"):
                new_lines.extend(eff_purpose_lines)
                i += 4
                continue
            if line.strip().startswith("# [BOOTSTRAP_REQUIRED: POPULATE_TOPOLOGY"):
                new_lines.append(edge_line)
                i += 1
                continue
            if hydrate_adr_touchpoints and line.strip().startswith("# [BOOTSTRAP_REQUIRED: ADR_TOUCHPOINTS"):
                i += 1
                continue
            if "| [BOOTSTRAP_REQUIRED] |" in line:
                line = line.replace("| [BOOTSTRAP_REQUIRED] |", f"| {role_text} |")
            if hydrate_adr_touchpoints and "[AGENT_POPULATE_TOUCHPOINTS]" in line:
                line = line.replace("[AGENT_POPULATE_TOUCHPOINTS]", adr_touchpoint_text)
            new_lines.append(line)
            i += 1
        shard.write_bytes(("\n".join(new_lines) + "\n").encode('utf-8'))

    if hydrate_skim_sidecars:
        for skim_path in sidecar_paths:
            raw_skim = skim_path.read_text(encoding="utf-8").replace("\r\n", "\n")
            skim_lines: List[str] = []
            for sline in raw_skim.splitlines():
                if sline.strip() == "# STATUS: UNHYDRATED_STUB":
                    skim_lines.append("# STATUS: HYDRATED")
                elif sline.startswith("Asset_Class:") and "<PENDING:" in sline:
                    skim_lines.append("Asset_Class: Manual")
                elif sline.startswith("Visual_Or_Content_Summary:") and "<PENDING:" in sline:
                    skim_lines.append("Visual_Or_Content_Summary: Hydrated schematic and table-of-contents summary.")
                elif "<PENDING: Map page ranges" in sline:
                    skim_lines.append("  - Pages 1-5: Overview and safety specifications")
                elif "<PENDING: Critical extracted tables" in sline:
                    skim_lines.append("  - NONE")
                elif "<PENDING:" in sline:
                    skim_lines.append(re.sub(r"<PENDING:[^>]*>", "Hydrated.", sline))
                else:
                    skim_lines.append(sline)
            skim_path.write_bytes(("\n".join(skim_lines) + "\n").encode("utf-8"))


def find_file_row(tokenme_text: str, rel_path: str) -> str:
    """Return the stripped `# === [FILES] ===` table row for `rel_path`, or an empty string if absent."""
    prefix = f"| `{rel_path}` "
    for line in tokenme_text.splitlines():
        stripped = line.strip()
        if stripped.startswith(prefix):
            return stripped
    return ""


class TokenmeTestCase(unittest.TestCase):
    """Base TestCase providing isolated temporary repositories, CLI invocation, and shard hydration helpers."""

    ts_mod: Any = None
    tmp_prefix: str = "tokenme_test_"
    default_role_text: str = "Core deterministic module enforcing domain invariants."

    def setUp(self) -> None:
        self.tmp_dir = Path(tempfile.mkdtemp(prefix=self.tmp_prefix))

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp_dir, ignore_errors=True)

    def _run_cli(self, args: List[str]) -> Tuple[int, str, str]:
        return run_cli(self.ts_mod or load_tokenme_sync_module(), args)

    def _hydrate_all_shards(
        self,
        root: Path,
        topology_edge: Optional[str] = None,
        role_text: Optional[str] = None,
        hydrate_adr_touchpoints: bool = True,
        hydrate_skim_sidecars: bool = True,
    ) -> None:
        hydrate_all_shards(
            self.ts_mod or load_tokenme_sync_module(),
            root,
            topology_edge=topology_edge,
            role_text=self.default_role_text if role_text is None else role_text,
            hydrate_adr_touchpoints=hydrate_adr_touchpoints,
            hydrate_skim_sidecars=hydrate_skim_sidecars,
        )

    def _write_config(self, repo_dir: Path, raw: bytes) -> Path:
        cfg_dir = repo_dir / ".tokenme"
        cfg_dir.mkdir(parents=True, exist_ok=True)
        cfg_path = cfg_dir / "config.json"
        cfg_path.write_bytes(raw)
        return cfg_path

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
        self._git(repo_dir, ["config", "user.email", "ci@tokenme.test"])
        self._git(repo_dir, ["config", "user.name", "TOKENME CI"])
        self._git(repo_dir, ["config", "core.autocrlf", "false"])
        self._git(repo_dir, ["config", "commit.gpgsign", "false"])

    def _find_file_row(
        self, tokenme_text: str, rel_path: str, required: bool = True
    ) -> str:
        row = find_file_row(tokenme_text, rel_path)
        if required and not row:
            self.fail(f"Could not locate row for `{rel_path}` in TOKENME.txt")
        return row

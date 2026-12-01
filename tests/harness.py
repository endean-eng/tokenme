"""Shared test harness utilities for loading tokenme-sync.py, running CLI commands, and hydrating shards."""

from __future__ import annotations

import contextlib
import importlib.util
import io
import sys
from pathlib import Path
from typing import Any, List, Optional, Tuple


def load_tokenme_sync_module(base_dir: Optional[Path] = None) -> Any:
    cached = sys.modules.get("tokenme_sync")
    if cached is not None:
        return cached
    root_dir = base_dir if base_dir is not None else Path(__file__).resolve().parent.parent
    candidates = [
        root_dir / "tokenme-sync.py",
        root_dir / "tokenme-sync-v2.1.1.py",
        root_dir / "tokenme-sync-v2.1.1.txt",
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
) -> None:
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

    for shard in ts_mod.find_existing_tokenme_shards(root):
        lines = shard.read_text(encoding="utf-8").splitlines()
        new_lines: List[str] = []
        i = 0
        while i < len(lines):
            line = lines[i]
            if line.strip().startswith("# [BOOTSTRAP_REQUIRED: POPULATE_PURPOSE"):
                new_lines.append("SYSTEM: Deterministic epistemic state compiler and repository router.")
                new_lines.append("BOUNDARY: Source AST and opaque assets -> Cryptographically locked TOKENME shards.")
                new_lines.append("RUNTIME: Python >= 3.9 Standard Library Only")
                i += 4
                continue
            if line.strip().startswith("# [BOOTSTRAP_REQUIRED: POPULATE_TOPOLOGY"):
                new_lines.append(edge_line)
                i += 1
                continue
            if "| [BOOTSTRAP_REQUIRED] |" in line:
                line = line.replace("| [BOOTSTRAP_REQUIRED] |", f"| {role_text} |")
            new_lines.append(line)
            i += 1
        shard.write_text("\n".join(new_lines) + "\n", encoding="utf-8", newline="\n")

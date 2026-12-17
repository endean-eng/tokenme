"""Backward-compatible CLI wrapper delegating `python tokenme-sync.py` to co-located `tokenme_sync`."""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Optional, Sequence

# Why: Python 3.11+ PYTHONSAFEPATH=1 (-P) omits the script directory from sys.path[0],
# which would otherwise resolve an editable install from another Git worktree instead of co-located tokenme_sync.py.
_HERE = str(Path(__file__).resolve().parent)
if not sys.path or sys.path[0] != _HERE:
    sys.path.insert(0, _HERE)

try:
    import tokenme_sync
except ModuleNotFoundError as exc:
    if exc.name != "tokenme_sync":
        raise
    sys.stderr.write(
        "[ERROR] Exit 2: Co-located 'tokenme_sync.py' module not found alongside 'tokenme-sync.py'.\n"
        "For a standalone single-file script, download the release asset:\n"
        "  curl -sSLO https://github.com/endean-eng/tokenme/releases/latest/download/tokenme-sync.py\n"
        "Or run zero-install via uvx:\n"
        "  uvx --from git+https://github.com/endean-eng/tokenme tokenme --check\n"
    )
    raise SystemExit(2) from exc


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Delegate legacy `python tokenme-sync.py` execution to co-located `tokenme_sync.main()`."""
    return tokenme_sync.main(argv)


if __name__ == "__main__":
    raise SystemExit(main())

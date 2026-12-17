"""Enable `python -m tokenme <args>` execution with exact POSIX exit-code parity."""

from __future__ import annotations

from tokenme_sync import cli_entry

if __name__ == "__main__":
    cli_entry()

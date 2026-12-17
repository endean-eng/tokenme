"""Package namespace re-exporting the zero-dependency tokenme_sync reference engine."""

from __future__ import annotations

from tokenme_sync import SPEC_VERSION, VERSION, cli_entry, main

__all__ = ["SPEC_VERSION", "VERSION", "cli_entry", "main"]

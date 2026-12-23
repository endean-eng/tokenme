#!/usr/bin/env python3
"""
tokenme_sync.py (v3.3.1)
Zero-dependency, fail-closed structural reference scaffolder, polymorphic AST/polyglot
signature locker, hop-distance sharding & hysteresis engine, deterministic agent triage
dispatcher, and Multi-Tier Merkle state synchronizer for the TOKENME (v3.0) specification.

Implements & Harmonizes:
  - ADR-001..010: Context Triad, .txt Coordinate Grammar, Mipmap Shards, AST & Opaque Sidecars
  - ADR-011: Self-Consuming Bootstrap Prompts, Polymorphic [#sig:xxxxxx] & Archetype Token Budgets
  - ADR-012: Clamped Hop-Distance Threshold Relaxation & Cascade Sharding Guards
  - ADR-013: Hysteresis-Gated --compact Coalescing & UTF-8 Byte-Bounded Guardbands
  - ADR-014: Declarative Maintenance Execution Profiles (Profile A Default / Profile B Opt-In)
  - ADR-015: Deterministic Agent Triage Queue (--triage) & Zero-Edit Hash Acknowledgment (--ack)
  - ADR-016: v2.1 Specification Harmonization, Unified # === [FILES] === Schema & Errata
  - ADR-017: Non-Blocking UTF-8 Byte Budget Advisories & Cryptographic Overage Locks
  - ADR-018: Polyglot Manifest Registry, GOVERNANCE Archetype, Single-Table ADRs & [SIG_DRIFT] Locks
  - ADR-019: Declarative .tokenme/config.json Control Plane, 3-Tier Guardbands & Semantic STATE_ROOT
  - ADR-020: Hybrid # === [ADRS] === Blast-Radius Indexing, Multi-Dialect Scraping & TOKENME.decisions.txt Sharding
  - ADR-021: PEP 621 Global CLI Packaging, Dual-Surface Entrypoints, and Static Artifact Invariance
  - ADR-022: Depth-Agnostic Role Nomenclature, Multi-Stage *.skim.txt Sidecars, and Atomic --migrate-v3
  - ADR-023: Opt-In Causal *.why.txt Write-Gate Sidecars, HUMAN_LOCKED TTY Ack Gates, and Stdlib .svg Geometry Normalization
  - ADR-024: Scoped .tokenme/plugins/ Hook Architecture, Untrusted-Clone Execution Guards, and Class A/B Check Asymmetry
  - ADR-025: Gitignored Local Overlay Manifest (TOKENME.local.txt), Untracked Selector Config, and LOCAL_STATE_ROOT

Changelog (v3.3.0):
  - Added gitignored local overlay manifest (TOKENME.local.txt), untracked .tokenme/config.local.json (config_version: 2) selector, and decoupled # LOCAL_STATE_ROOT Merkle verification.
  - Added tokenme --init-local (--topology, --purpose, --gitignore) scaffolding with <git-common-dir>/info/exclude default wiring and --public-only execution filter.
  - Added batched fail-closed Git isolation checks (PRIVATE_PATH_NOT_GITIGNORED, ORPHANED_LOCAL_MANIFEST, STAGED_LOCAL_OVERLAY_ARTIFACT), asymmetric S_pub U S_loc [TOPOLOGY] validation, and transparent --ack / --override-budget routing.
  - Restructured CLI --help into 5 pure-ASCII groups with exit-code/workflow epilog, suppressed --override-budget, -V/--version, UTF-8 No-BOM --init-config, explicit --init-why / --init-skim scaffolders with missing/invalid-target diagnostics, and unified primary-mode mutual-exclusion guards.

Changelog (v3.2.0):
  - Added opt-in .tokenme/plugins/ Class A symbol_extractors (importlib.util with sys.dont_write_bytecode) and subprocess-bounded Class B sidecar_hydrators (PLUGIN_API_VERSION = 1) with custom [COLD_PAYLOAD] routing and UNHYDRATED_STUB timeout fallback.
  - Added tracked C_plug canonical 64-hex LF SHA-256 coupling into root # STATE_ROOT, batched Git tracking probes, and --check --staged index parity for declared plugins.
  - Added untracked git config --local interactive TTY CSPRNG execution trust (--trust-plugins, --untrust-plugins), --allow-plugins CI opt-in, and asymmetric Class A vs. Class B --check enforcement.

Changelog (v3.1.0):
  - Added opt-in co-located *.why.txt causal write-gate sidecar parsing, [+why] Column 5 parent badging (insulated from byte budgets and [#ovrd] locks), and conditional shard/root # STATE_ROOT Merkle coupling.
  - Added anchor-locked [#sig:6hex] / [#check_sig:6hex] validation, TRANSIENT advisories, cross-file Check: upstream watches, and interactive TTY CSPRNG gating for HUMAN_LOCKED --ack confirmations.
  - Added stdlib xml.etree.ElementTree .svg geometry normalization isolating cut/schematic anchors from Inkscape/Sodipodi/RDF metadata churn.

Changelog (v3.0.0):
  - Retired L0-L4 schema tokens in favor of depth-agnostic role names (MONOLITHIC_MANIFEST, ROOT_ROUTER, DOMAIN_SHARD, # DECISIONS_SHARD:, [INLINE_ASSET], [COLD_PAYLOAD], PAYLOAD_*).
  - Replaced *.l3.txt with exact compound-suffix *.skim.txt sidecars and co-located <asset>.<part>.skim.txt multi-stage coupled-hash rollup.
  - Bumped .tokenme/config.json to config_version: 2 (cold_* caps, role state_tiers) and added fail-closed Exit 2 legacy v2 detection.
  - Added atomic, idempotent --migrate-v3 upgrader for v2.x configs, *.l3.txt sidecars, AGENTS.md, and TOKENME*.txt shards.

Changelog (v2.4.1):
  - Relocated canonical engine to root `tokenme_sync.py`, added `tokenme/` package shims (`__init__.py`, `__main__.py`), `cli_entry()`, and `PYTHONSAFEPATH=1`-safe `tokenme-sync.py` wrapper.
  - Added PEP 621 zero-dependency `pyproject.toml` (`setuptools>=61.0`) exposing `tokenme` and `tokenme-sync` console entrypoints.
  - Added `_cli_cmd_hint()` for ephemeral terminal diagnostics while keeping persisted disk templates 100% `sys.argv[0]`-invariant.
  - Added `*.egg-info`, `*.egg-info/*`, `*.whl`, and `*.egg` pruning to `DEFAULT_IGNORE_PATTERNS`.

Changelog (v2.4.0):
  - Replaced legacy ADR slug/span rows with 5-column # === [ADRS] === blast-radius index (path | hash_8hex | status | lineage | touchpoints).
  - Added Tier-1 multi-dialect stdlib header scraping (AADR v1.0 bullets/tables, YAML/MADR frontmatter, Nygard ## Status) and B_strip touchpoint-stripped hashing.
  - Added Tier-2 [AGENT_POPULATE_TOUCHPOINTS] hydration, stateless [ADR_DRIFT] triage/--ack lifecycle, and Exit 1 lexical anti-prose --check validation.
  - Added hysteresis-gated TOKENME.decisions.txt modality ejection, Proposed/pinned_adrs root pinning, and config_version: 1 ADR keys.

Changelog (v2.3.0):
  - Added opt-in double-quote JSONC .tokenme/config.json control-plane loader and fail-closed 3-tier schema validator.
  - Added --dump-config self-documenting canonical JSONC catalog with zero-churn semantic-delta STATE_ROOT coupling.
  - Threaded effective config across sharding, line ceilings, hysteresis, discovery, L4 limits, longest-suffix archetypes, and --triage.
  - Added root-anchored Git tracking enforcement for .tokenme/config.json (--check Exit 1) and dirty-config --triage advisories.

Changelog (v2.2.2):
  - Excluded .git entries and pruned nested submodule .git boundaries across worktrees, shards, and ADR discovery.
  - Added ENOTDIR-safe <common-dir>/info/exclude and nested .gitignore pure-Python fallback layered with root-anchored Git discovery.
  - Enforced cross-OS CRLF/LF text-size threshold parity against max_size_bytes.
  - Added non-blocking [ADVISORY: UNTRACKED_INDEXED_FILES] reporting in --sync and --triage.
  - Added bi-directional --check --staged pre-commit Git index and worktree parity gate.

Changelog (v2.2.1):
  - Replaced in-band [BUDGET_EXCEEDED] mutations with non-blocking stderr [WARN: BUDGET_OVERAGE] advisories.
  - Added content-bound [#ovrd:xxxxxx] SHA-256 verification and auto-stripping across [PURPOSE], [TOPOLOGY], and [FILES].
  - Excluded [#sig:xxxxxx], [#ovrd:xxxxxx], and [SIG_DRIFT: s0->s1] tags from prose UTF-8 byte measurements.
  - Retired the unverified Column-3 overage_lock regex group in favor of strict content_8hex:struct_6hex.
  - Partitioned --triage into blocking items vs. non-blocking BUDGET_OVERAGE (ADVISORY) items (Exit 0).
  - Added hidden (argparse.SUPPRESS) TTY- and CSPRNG-gated --override-budget <target> CLI workflow.

Changelog (v2.2.0):
  - Added SYMBOL_EXTRACTORS extension registry preserving ADR-006 Python-only native AST parsing.
  - Added string-literal-aware polyglot comment stripper (strip_comments_preserving_strings).
  - Formalized GOVERNANCE as the 9th archetype and fail-closed compound JSON template routing.
  - Replaced backtick regex row parsing with pipe-delimited harvesting and Column 4 sanitization.
  - Added stateless [SIG_DRIFT: s0->s1] Column 5 locking, single-table [ADRS] ownership, and empty shard evacuation.

Requires: Python >= 3.9 (Standard Library Only)
License: MIT / CC-BY 4.0
Repository: https://github.com/endean-eng/tokenme
"""

from __future__ import annotations

import argparse
import ast
import csv
import datetime
import hashlib
import importlib.util
import io
import json
import math
import os
import re
import secrets
import stat
import struct
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Dict, FrozenSet, Iterator, List, NoReturn, Optional, Sequence, Set, Tuple, Union

VERSION = "3.3.1"  # Why not importlib.metadata/pyproject.toml: breaks standalone tokenme-sync.py execution outside an installed package or checkout (ADR-006, ADR-021 Sec 2.2/2.4).
SPEC_VERSION = "3.0"
LOCAL_CONFIG_REL_PATH = ".tokenme/config.local.json"
LOCAL_ROOT_MANIFEST_NAME = "TOKENME.local.txt"
LOCAL_DECISIONS_SHARD_FILENAME = "TOKENME.local.decisions.txt"
LOCAL_SHARD_PREFIX = "TOKENME.local"
LOCAL_STATE_ROOT_KEY = "LOCAL_STATE_ROOT"
LOCAL_OVERLAY_IGNORE_PATTERNS: Tuple[str, str] = (
    "/.tokenme/config.local.json",
    "TOKENME.local*.txt",
)
LOCAL_STATE_ROOT_PATTERN = re.compile(
    r"^(#\s*LOCAL_STATE_ROOT:\s*)([0-9a-fA-F]{6,64}|PENDING|MASKED_LOCAL_STATE_ROOT)(\s*)$",
    re.MULTILINE,
)
_LOCAL_CONFIG_KEYS: FrozenSet[str] = frozenset(
    {
        "$schema",
        "config_version",
        "include_paths",
        "include_globs",
        "decision_paths",
        "decision_globs",
        "exclude_globs",
        "include_topology",
        "include_purpose",
    }
)
PLUGIN_API_VERSION = 1
DEFAULT_PLUGIN_TIMEOUT_SEC = 15
MIN_PLUGIN_TIMEOUT_SEC = 1
MAX_PLUGIN_TIMEOUT_SEC = 120
_RE_HEX6 = re.compile(r"^[0-9a-fA-F]{6}$")

# --- ADR-013 & ADR-016 HC-03 Conservative UTF-8 Byte-to-Token Divisor ---
BYTES_PER_TOKEN_SAFE = 2.8             # k_safe = 2.8 UTF-8 bytes per token (Zero tiktoken)
HARD_BYTE_GUARDBAND = 1.25             # B_hard = ceil(1.25 * B_target)

# --- ADR-012, ADR-013 & ADR-016 HC-04 Hop-Distance & Hysteresis Constants ---
HOP_BASE_TOKENS_S0 = 1500              # d=0 Sharded Root Router ceiling (4,200 B / 150 lines)
MONOLITH_MAX_TOKENS = 3000             # d=0 Unsharded Monolithic ceiling (8,400 B / 250 lines)
HOP_RELAXATION_ALPHA = 0.50            # +50% per hop step
HOP_ASYMPTOTIC_CAP_SMAX = 4000         # d>=4 Clamped Terminal Leaf ceiling (11,200 B)
HYSTERESIS_MERGE_RATIO = 0.35          # Reverse merge floor: <= 35% of T_split(d)
PARENT_ABSORPTION_RATIO = 0.65         # Parent post-merge cap: <= 65% of T_split(d-1)
MIN_SPLIT_SECTIONS = 2                 # ADR-012 Gate 1: Minimum split groups required
MIN_CHILD_VIABILITY_RATIO = 0.25       # ADR-012 Gate 2: Child >= 25% of S_0 (375 tok)
ROOT_LINE_CEILING = 150
SINGLE_OVERFLOW_CEILING_LINES = 250
DIR_PROJECTED_LINE_CEILING = 100
OPAQUE_SHARD_COUNT_THRESHOLD = 8       # Pass 1 trigger: >= 8 qualifying opaque assets
OPAQUE_LINES_PER_ASSET = 5
SHARD_TRIGGER_SYMBOLS = 75             # Pass 1 trigger: > 75 extracted symbols
DIFF_EFFICIENCY_GATE = 0.60            # ADR-015: rho_diff <= 0.60 uses git diff; > 0.60 reads file
DEFAULT_ADR_DIRS: Tuple[str, str] = ("docs/adr", "docs/decisions")

# --- ADR-006 & ADR-010 HC-06 Fail-Closed Quarantine Constants ---
DEFAULT_MAX_FILE_SIZE_KB = 1024        # 1 MiB ceiling for text/source pipeline
BINARY_SNIFF_BYTES = 8192
STREAM_CHUNK_BYTES = 65536             # 64 KiB streaming chunk for opaque/L4 hashing

# --- ADR-009 Opaque, Vector & L4 Demotion Constants ---
OPAQUE_EXTENSIONS: Set[str] = {
    ".png", ".jpg", ".jpeg", ".tiff", ".tif", ".bmp", ".webp", ".gif", ".svg", ".pdf"
}
RASTER_CAD_EXTENSIONS: Set[str] = {
    ".png", ".jpg", ".jpeg", ".tiff", ".tif", ".bmp", ".webp", ".gif"
}
MIN_RASTER_BYTES = 512
MIN_RASTER_DIM_PX = 128
MIN_SVG_ICON_BYTES = 2048
FLAT_PDF_PAGE_LIMIT = 5
FLAT_PDF_BYTE_LIMIT = 5 * 1024 * 1024        # 5 MB
NATIVE_PDF_PAGE_LIMIT = 15
NATIVE_PDF_BYTE_LIMIT = 10 * 1024 * 1024     # 10 MB
RASTER_CAD_BYTE_LIMIT = 10 * 1024 * 1024     # 10 MB

# --- ADR-008, ADR-011 & ADR-016 Merkle & Signature Constants ---
DEFAULT_LEAF_HASH_LEN = 6
DEFAULT_ADR_HASH_LEN = 8
DEFAULT_ROOT_HASH_LEN = 8
FILE_CONTENT_HASH_LEN = 8
STRUCT_SIG_HASH_LEN = 6
ADR_SHARD_COUNT_THRESHOLD = 20
ADR_HYSTERESIS_MERGE_RATIO = 0.65
ADR_ROOT_PRESSURE_RATIO = 0.30
DEFAULT_ADR_TOUCHPOINTS_MAX_BYTES = 140
ADR_TOUCHPOINT_ITEM_MAX_BYTES = 48
ADR_TOUCHPOINT_ITEM_MAX_TOKENS = 3
ADR_TOUCHPOINT_MAX_ITEMS = 8
ADR_PINNED_MAX_COUNT = 5
DECISIONS_SHARD_FILENAME = "TOKENME.decisions.txt"
ADR_UNFILLED_TOUCHPOINTS_STUB = "[AGENT_POPULATE_TOUCHPOINTS]"
LINEAGE_BUCKET_ORDER: Tuple[str, ...] = ("Sup", "SupBy", "Ext", "Pres", "AmBy")
FORBIDDEN_ADR_SUMMARY_VERBS: FrozenSet[str] = frozenset({
    "adds", "uses", "defines", "enforces", "replaces", "implements",
    "allows", "prevents", "requires", "introduces", "removes", "updates",
})

STATE_ROOT_PATTERN = re.compile(
    r"^(#\s*STATE_ROOT:\s*)([0-9a-fA-F]{6,64}|PENDING|MASKED_STATE_ROOT)(\s*)$",
    re.MULTILINE,
)
ADVISORY_ID_PATTERN = re.compile(r"^([a-zA-Z0-9-]+)_")
CANONICAL_3TUPLE_PATTERN = re.compile(
    r"^((?:ADR|IDR)-[A-Za-z0-9]{3,6})_(\d{4}-\d{2}-\d{2})_([A-Za-z0-9-]+)\.md$"
)
IGNORED_DECISION_FILES: Set[str] = {"readme.md", "template.md"}

# ADR-011 & ADR-016 Polymorphic Topology Edge Grammar
RE_TOPOLOGY_EDGE = re.compile(
    r"^(?P<src_file>[a-zA-Z0-9_./-]+)::(?P<src_sym>[a-zA-Z0-9_$][a-zA-Z0-9_$.-]*|@[a-zA-Z0-9_.-]+|\[[a-zA-Z0-9_.: &-]+\]|\*)"
    r"\s*->\s*"
    r"(?P<dst_file>[a-zA-Z0-9_./-]+)::(?P<dst_sym>[a-zA-Z0-9_$][a-zA-Z0-9_$.-]*|@[a-zA-Z0-9_.-]+|\[[a-zA-Z0-9_.: &-]+\]|\*)"
    r"\s*:\s*(?P<mech>.{1,160}?)(?:\s*\[#sig:(?P<sig>[0-9a-fA-F]{6})\])?$"
)
RE_SIG_TAG = re.compile(r"\s*\[#sig:([0-9a-fA-F]{6})\]")
RE_OVRD_TAG = re.compile(r"\s*\[#ovrd:([0-9a-fA-F]{6})\]")
RE_WHY_BADGE = re.compile(r"\s*\[\+why\]")
RE_TOPOLOGY_OVRD_LINE = re.compile(r"^#\s*\[#ovrd:([0-9a-fA-F]{6})\]\s*$")
RE_LEGACY_FILE_BUDGET_PREFIX = re.compile(r"^\[BUDGET_EXCEEDED:\s*[^\]]+\]\s*")
RE_COL2_BUDGET_BYTES = re.compile(r"\(<=\s*(\d+)\s*B\)")
_CHALLENGE_ALPHABET = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"

# ADR-012 Atomic Monolith Directive Detector
ATOMIC_MONOLITH_PATTERN = re.compile(
    r"(?:<!--\s*TOKENME:ATOMIC_MONOLITH=true\s*-->|^#\s*ATOMIC_MONOLITH:\s*true\b)",
    re.IGNORECASE | re.MULTILINE,
)

_RE_ADR_STATUS = re.compile(
    r"(?:^\*\s*\*\*Status:\*\*\s*|^\*\*Status:\*\*\s*|^\|\s*\*\*Status\*\*\s*\|\s*|^status:\s*)([^|\n]+)",
    re.MULTILINE | re.IGNORECASE,
)
_RE_ADR_ISO_DATE = re.compile(r"(\d{4}-\d{2}-\d{2})")
SKIM_SIDECAR_SUFFIX = ".skim.txt"
WHY_SIDECAR_SUFFIX = ".why.txt"
WHY_CLASSES: FrozenSet[str] = frozenset({"INVARIANT", "TOMBSTONE", "TRANSIENT"})
_RE_WHY_HEADER = re.compile(r"^#\s*TOKENME\s+WHY\s+SIDECAR\s*\|\s*TARGET:\s*(.+?)\s*$")
_RE_WHY_ANCHOR_CELL = re.compile(
    r"^(?:`([^`]+)`|([^\s`\[]+|\[[^\]]+\]))(?:\s*`?\[#sig:([0-9a-fA-F]{6})\]`?)?$"
)
_RE_WHY_CHECK = re.compile(
    r"(`?Check:\s*(?P<file>[A-Za-z0-9_./-]+)::(?P<anchor>\[[^\]]+\]|[^\s`\]]+)`?)"
    r"(?:\s*`?\[#check_sig:(?P<csig>[0-9a-fA-F]{6})\]`?)?"
)
_RE_WHY_HUMAN_LOCKED = re.compile(r"\bHUMAN_LOCKED\b")
_RE_PIPE_SEP_CELL = re.compile(r"^:?-{3,}:?$")
_SVG_IGNORED_NS_SUBSTRINGS: Tuple[str, ...] = (
    "inkscape.org",
    "sodipodi.sourceforge.net",
    "purl.org/dc",
    "creativecommons.org/ns",
    "w3.org/1999/02/22-rdf-syntax-ns",
)
_SVG_IGNORED_LOCAL_TAGS: FrozenSet[str] = frozenset({"metadata", "namedview", "title", "desc"})
_SVG_IGNORED_LOCAL_ATTRS: FrozenSet[str] = frozenset({"space"})
_SVG_TEXT_RENDER_TAGS: FrozenSet[str] = frozenset({"text", "tspan", "textpath"})
LEGACY_L3_SIDECAR_SUFFIX = ".l3.txt"
_RE_SKIM_PART_SLUG = re.compile(r"^[A-Za-z0-9_-]+$")
_RE_L4_SRC_FILE = re.compile(r"^#\s*L4_SOURCE_FILE:\s*(.+)$", re.MULTILINE)
_RE_L4_SRC_HASH = re.compile(r"^#\s*L4_SOURCE_HASH:\s*([0-9a-fA-F]+)$", re.MULTILINE)
_RE_PAYLOAD_FILE = re.compile(r"^#\s*PAYLOAD_FILE:\s*(.+)$", re.MULTILINE)
_RE_PAYLOAD_HASH = re.compile(r"^#\s*PAYLOAD_HASH:\s*([0-9a-fA-F]+)$", re.MULTILINE)
_RE_PAYLOAD_BYTES = re.compile(r"^#\s*PAYLOAD_BYTES:\s*(.+)$", re.MULTILINE)
_RE_PARENT_SKIM_FILE = re.compile(r"^#\s*PARENT_SKIM_FILE:\s*(.+)$", re.MULTILINE)
_RE_SIDECAR_STATUS = re.compile(r"^#\s*STATUS:\s*(\S+)", re.MULTILINE)
_RE_BOUND_ADR = re.compile(r"@bound\s+((?:ADR|IDR)-[A-Za-z0-9]{3,6})")
_RE_MD_HEADING = re.compile(r"^(#{1,4})\s+(.+)$")
_RE_SLUG_NON_ALNUM = re.compile(r"[^a-z0-9]+")
_RE_SUBSYSTEM_SLUG = re.compile(r"[^a-zA-Z0-9_-]")
_RE_PNG_TEXT = re.compile(b"tEXt([A-Za-z0-9_ -]{1,32})\x00([\x20-\x7e]{1,120})")
_RE_SVG_TITLE = re.compile(r"<title[^>]*>(.*?)</title>", re.IGNORECASE | re.DOTALL)
_RE_SVG_TEXT = re.compile(r"<text[^>]*>(.*?)</text>", re.IGNORECASE | re.DOTALL)
_RE_SVG_TAG = re.compile(r"<[^>]+>")
_RE_PDF_PAGE = re.compile(rb"/Type\s*/Page\b")
_RE_PDF_ASCII = re.compile(rb"\(([\x20-\x7e]{4,200})\)")
_RE_PINNED_ADR_ID = re.compile(r"^(?:ADR|IDR|DEC)-[A-Za-z0-9]{1,8}$", re.IGNORECASE)
_RE_PREAMBLE_BODY_HEADING = re.compile(r"^#{2,3}\s+(?!Status\b)", re.IGNORECASE)
_RE_NYGARD_STATUS_HEADING = re.compile(r"^#{2,3}\s+Status\s*$", re.IGNORECASE)
_RE_ANY_MD_HEADING = re.compile(r"^#{1,6}\s+")
_RE_YAML_TP_KEY = re.compile(r"^[ \t]*(?:touchpoints|applies[-_]to)\s*:(.*)$", re.IGNORECASE)
_RE_YAML_LIST_ITEM = re.compile(r"^[ \t]+-\s+(.*)$")
_RE_YAML_KV = re.compile(r"^[ \t]*([A-Za-z0-9_-]+)\s*:\s*(.*)$")
_RE_MD_TP_LINE = re.compile(
    r"^(?:(?:[*-]\s+)?\*\*(?:Touchpoints|Applies[-_ ]To):\*\*[ \t]*(.*)|\|\s*(?:\*\*)?(?:Touchpoints|Applies[-_ ]To)(?:\*\*)?\s*\|\s*([^|]*)\|?)\s*$",
    re.IGNORECASE,
)
_RE_MD_META_BULLET = re.compile(r"^(?:[*-]\s+)?\*\*([^*:]+):\*\*[ \t]*(.+)$")
_RE_MD_META_TABLE_ROW = re.compile(r"^\|\s*\*\*([^*|]+)\*\*\s*\|\s*([^|]+?)\s*\|?\s*$")
_RE_LEADING_ALPHA = re.compile(r"^([A-Za-z]+)")
_RE_NYGARD_SUPERSEDED_LINE = re.compile(r"^(?:superseded|replaced|obsoleted)\b", re.IGNORECASE)
_RE_LINEAGE_TOKEN = re.compile(
    r"(?P<verb>partially\s+superseded\s+by|superseded\s+by|replaced\s+by|amended\s+by|ammended\s+by|supersedes|preserves|harmonizes(?:\s+with)?|extends|refines|amends|dependencies)"
    r"|\b(?:(?P<prefix>ADR|IDR)-?(?P<id1>[0-9]{1,6}[A-Za-z]?)|DEC-(?P<id2>[0-9]{1,6}[A-Za-z]?))\b",
    re.IGNORECASE,
)
_RE_SELF_ADR_DIGITS = re.compile(r"^(?:(?:ADR|IDR|DEC)-?)?([0-9]{1,6}[A-Za-z]?)(?:$|[-_])", re.IGNORECASE)
_RE_BARE_ID_TOKEN = re.compile(r"^([0-9]{1,6}[A-Za-z]?)$")
_RE_INACTIVE_TP = re.compile(r"^\[INACTIVE(?:\s*->\s*(?:ADR|IDR|DEC)-[A-Za-z0-9]{1,8})?\]$")
_RE_INLINE_ADR_DRIFT = re.compile(r"^\[ADR_DRIFT:\s*([0-9a-fA-F]{6,64})->([0-9a-fA-F]{6,64})\]\s*")
_RE_SECTION_BANNER_TOKEN = re.compile(r"^#\s*===\s*\[[A-Za-z0-9_-]+\]\s*===$")
_RE_DECISIONS_PTR = re.compile(
    r"^#\s*DECISIONS_SHARD:\s*\./(TOKENME(?:\.local)?\.decisions\.txt)\s*\(total=(\d+),\s*active=(\d+)\)\s*$"
)
_RE_LEGACY_V2_VERSION_HDR = re.compile(r"^#\s*TOKENME_VERSION:\s*2\.", re.MULTILINE)
_RE_LEGACY_V2_DECISIONS_PTR = re.compile(r"^#\s*L2_DECISIONS_SHARD:", re.MULTILINE)
_RE_LEGACY_V2_SPAN_CELL = re.compile(
    r"^\|[^|\n]*`\[(?:OPAQUE_L3|L4_DEMOTED)\]`\s*\|", re.MULTILINE
)
_RE_UPGRADE_V2_VERSION = re.compile(r"^#\s*TOKENME_VERSION:\s*2\..*$", re.MULTILINE)
_RE_UPGRADE_V2_DECISIONS = re.compile(r"^#\s*L2_DECISIONS_SHARD:\s*(.*)$", re.MULTILINE)
_RE_UPGRADE_V2_OPAQUE_L3 = re.compile(r"^(\|[^|\n]*)`\[OPAQUE_L3\]`(\s*\|)", re.MULTILINE)
_RE_UPGRADE_V2_L4_DEMOTED = re.compile(r"^(\|[^|\n]*)`\[L4_DEMOTED\]`(\s*\|)", re.MULTILINE)
_RE_AGENTS_TOKENME_V2 = re.compile(r"(`?TOKENME`?\s+)v2\.\d+(?:\.\d+)?")
_RE_ADR_HEX_HASH = re.compile(r"^[0-9a-fA-F]{6,64}$")
_RE_ADR_COUNT_HDR = re.compile(r"^#\s*ADR_COUNT:\s*(\d+)", re.MULTILINE)

UNFILLED_ROLE_PLACEHOLDERS: Tuple[str, ...] = (
    "[BOOTSTRAP_REQUIRED",
    "[TODO: AGENT_FILL",
    "[NEEDS_HYDRATION",
    "<PENDING:",
    "[TODO]",
)
UNFILLED_PLACEHOLDER_PATTERNS: Tuple[str, ...] = UNFILLED_ROLE_PLACEHOLDERS

DEFAULT_AGENTS_MD_TEMPLATE = """# AGENTS.md — Agentic Governance & Epistemic Routing Laws

### Epistemic State & Declarative Sync (`TOKENME` v3.0)
- Read `./TOKENME.txt` (and `./TOKENME.local.txt` if present, plus any mounted child shards relevant to your scope) BEFORE executing broad directory searches (`grep`, `find`) or full-file reads. Use `[Lstart-Lend]` coordinates for surgical line-range reads.
- Treat `# === [ADRS] ===` (and `./TOKENME.decisions.txt` or `./TOKENME.local.decisions.txt` when mounted) strictly as a blast-radius routing index: whenever a task touches a file, symbol, CLI flag, section, or parent ADR listed in an active (`Proposed`, `Accepted`, or `Implemented`) row's `touchpoints` or `lineage`, read that full ADR `.md` file before proposing or writing mutations. Keep ADR `touchpoints` strictly noun-only (zero summary verbs or sentence punctuation).
- For `[INLINE_ASSET]` entries, inspect the rendered asset with its pre-scraped metadata and summarize inline; for `[COLD_PAYLOAD]` entries, read the co-located `*.skim.txt` sidecar (and any `<asset>.<part>.skim.txt` sub-sidecar) first before slicing the cold binary.
- Run `python tokenme-sync.py --triage` to locate `[BOOTSTRAP_REQUIRED]`, `[STALE_EDGE]`, `[SIG_DRIFT]` (including inline `[SIG_DRIFT: s0->s1]` in `[FILES]` Column 5), or `STALE_HASH` items across shards without reading clean manifests.
- Resolve `[SIG_DRIFT: s0->s1]` in `[FILES]` Column 5 by updating or verifying the declarative summary and deleting the `[SIG_DRIFT: ...]` prefix (or run `python tokenme-sync.py --ack <path>` when shell execution is permitted and the contract is unchanged).
- For non-Python files referenced by `[TOPOLOGY]` anchors, replace `[AGENT_POPULATE_SYMBOLS]` in `[FILES]` Column 4 with `syms=[fnA, Class.method]` or `keys=[k1, k2]`; unreferenced `[AGENT_POPULATE_SYMBOLS]` stubs are non-blocking advisories.
- Never write freeform prose in `[PURPOSE]` or `[TOPOLOGY]`; strictly obey the inline `SYSTEM:`/`BOUNDARY:`/`RUNTIME:` and `<File::Anchor> -> <File::Anchor> : <Mechanism>` grammars. Never manually write `[#sig:xxxxxx]` tags; let `python tokenme-sync.py` auto-stamp cryptographic locks.
- Treat `.tokenme/` (`.tokenme/config.json`, `.tokenme/config.local.json`, and `.tokenme/plugins/`) as human-governed and read-only; never create, modify, or run `--trust-plugins` / `--allow-plugins` on `.tokenme/` artifacts to alter thresholds, ignore rules, or plugin hooks.
- Enforce Comment-First Precedence: keep localized rationale and tombstones in inline comments on hand-maintained source code; reserve opt-in `<filename>.<ext>.why.txt` sidecars for comment-hostile/regenerated artifacts (`.json`, `.csv`, `.svg`, `.step`, binaries) and whole-file invariants. Before mutating, interpolating, or deleting any file badged `[+why]` (or any non-code asset edited directly), check for and read any adjacent `<filename>.<ext>.why.txt` sidecar.
"""

DEFAULT_IGNORE_DIRS: Set[str] = {
    ".git", ".hg", ".svn", ".idea", ".vscode", ".roo", ".cursor", ".tokenme",
    "node_modules", "bower_components", "jspm_packages",
    "venv", ".venv", "env", ".env", "__pycache__", ".pytest_cache",
    ".mypy_cache", ".ruff_cache", ".tox", "site-packages",
    "dist", "build", "out", "target", "bin", "obj", "coverage",
    ".next", ".nuxt", ".svelte-kit", ".vercel", ".output", "vendor",
    "thumbnails", "raw_dataset",
}

DEFAULT_IGNORE_PATTERNS: List[str] = [
    "assets/icons/*", "icons/*", "*/thumbnails/*", "*/raw_dataset/*",
    "*.min.js", "*.min.css", "*.map", "*.lock", "package-lock.json",
    "yarn.lock", "pnpm-lock.yaml", "poetry.lock", "Cargo.lock",
    "*.pyc", "*.pyo", "*.pyd", "*.so", "*.dll", "*.dylib", "*.exe",
    "*.o", "*.a", "*.lib", "*.class", "*.jar", "*.war", "*.ear",
    "*.zip", "*.tar", "*.gz", "*.tgz", "*.bz2", "*.7z", "*.rar",
    "*.ico", "*.mp3", "*.mp4", "*.wav", "*.avi", "*.mov", "*.doc",
    "*.docx", "*.xls", "*.xlsx", "*.ppt", "*.pptx", "*.woff", "*.woff2",
    "*.ttf", "*.eot", "*.otf", "*.db", "*.sqlite", "*.sqlite3",
    "TOKENME*.txt", "*/TOKENME*.txt", "*.skim.txt", "*.why.txt", "llms*.txt",
    ".DS_Store", "Thumbs.db", ".tokenme-sync.*.tmp",
    "*.egg-info", "*.egg-info/*", "*.whl", "*.egg",
]

_ALLOWED_DOT_DIRS: FrozenSet[str] = frozenset({".github", ".eslintrc.js"})
_GLOB_META_CHARS: FrozenSet[str] = frozenset({"*", "?", "["})
_CASE_FOLD_FS: bool = os.name == "nt"
_GIT_EXECUTABLE = "git"

RUNTIME_MANIFESTS: Dict[str, str] = {
    "package.json": "Node.js / JavaScript / TypeScript",
    "tsconfig.json": "TypeScript",
    "pyproject.toml": "Python (pyproject)",
    "requirements.txt": "Python (pip)",
    "setup.py": "Python (setuptools)",
    "Cargo.toml": "Rust (Cargo)",
    "go.mod": "Go (Modules)",
    "pom.xml": "Java (Maven)",
    "build.gradle": "Java / Kotlin (Gradle)",
    "Gemfile": "Ruby (Bundler)",
    "composer.json": "PHP (Composer)",
    "CMakeLists.txt": "C / C++ (CMake)",
    "Makefile": "Make / Native Build",
    "Dockerfile": "Docker Container",
}

PYTHON_AST_EXTS: Set[str] = {".py", ".pyi"}


# --- ADR-011 & ADR-016 HC-04 / HC-05 Tier & Archetype Specifications ---

@dataclass(frozen=True)
class StateTierSpec:
    tier_id: str
    purpose_max_bytes: int
    topology_min_edges: int
    topology_max_edges: int
    topology_max_bytes: int


STATE_TIERS: Dict[str, StateTierSpec] = {
    "MONOLITHIC_MANIFEST": StateTierSpec("MONOLITHIC_MANIFEST", purpose_max_bytes=360, topology_min_edges=4, topology_max_edges=8, topology_max_bytes=672),
    "ROOT_ROUTER": StateTierSpec("ROOT_ROUTER", purpose_max_bytes=360, topology_min_edges=3, topology_max_edges=6, topology_max_bytes=504),
    "DOMAIN_SHARD": StateTierSpec("DOMAIN_SHARD", purpose_max_bytes=270, topology_min_edges=2, topology_max_edges=6, topology_max_bytes=504),
}


@dataclass(frozen=True)
class ArchetypeSpec:
    name: str
    base_tok: int
    k_factor: int
    max_tok: int


ARCHETYPES: Dict[str, ArchetypeSpec] = {
    "ORCHESTRATOR": ArchetypeSpec("ORCHESTRATOR", base_tok=35, k_factor=20, max_tok=140),
    "DOMAIN_CODE":  ArchetypeSpec("DOMAIN_CODE",  base_tok=25, k_factor=16, max_tok=110),
    "DATA_SCHEMA":  ArchetypeSpec("DATA_SCHEMA",  base_tok=20, k_factor=14, max_tok=90),
    "SPEC_DOC":     ArchetypeSpec("SPEC_DOC",     base_tok=25, k_factor=12, max_tok=85),
    "GOVERNANCE":   ArchetypeSpec("GOVERNANCE",   base_tok=22, k_factor=12, max_tok=75),
    "BUILD_CONFIG": ArchetypeSpec("BUILD_CONFIG", base_tok=15, k_factor=8,  max_tok=55),
    "TEST_SUITE":   ArchetypeSpec("TEST_SUITE",   base_tok=15, k_factor=10, max_tok=60),
    "BARREL_INIT":  ArchetypeSpec("BARREL_INIT",  base_tok=12, k_factor=6,  max_tok=40),
    "OPAQUE_ASSET": ArchetypeSpec("OPAQUE_ASSET", base_tok=25, k_factor=10, max_tok=75),
}


class ConfigValidationError(ValueError):
    pass


class PluginExecutionError(RuntimeError):
    pass


@dataclass(frozen=True)
class ShardingConfig:
    hop0_split_tokens: int = HOP_BASE_TOKENS_S0
    monolith_max_tokens: int = MONOLITH_MAX_TOKENS
    hop_relaxation_alpha: float = HOP_RELAXATION_ALPHA
    shard_max_tokens_cap: int = HOP_ASYMPTOTIC_CAP_SMAX
    min_split_sections: int = MIN_SPLIT_SECTIONS
    min_child_viability_ratio: float = MIN_CHILD_VIABILITY_RATIO
    root_line_ceiling: int = ROOT_LINE_CEILING
    single_overflow_ceiling_lines: int = SINGLE_OVERFLOW_CEILING_LINES
    dir_projected_line_ceiling: int = DIR_PROJECTED_LINE_CEILING
    shard_trigger_symbols: int = SHARD_TRIGGER_SYMBOLS
    opaque_shard_count_threshold: int = OPAQUE_SHARD_COUNT_THRESHOLD
    opaque_lines_per_asset: int = OPAQUE_LINES_PER_ASSET
    adr_shard_count_threshold: int = ADR_SHARD_COUNT_THRESHOLD


@dataclass(frozen=True)
class ControlLoopConfig:
    hysteresis_merge_ratio: float = HYSTERESIS_MERGE_RATIO
    parent_absorption_ratio: float = PARENT_ABSORPTION_RATIO
    hard_byte_guardband: float = HARD_BYTE_GUARDBAND
    diff_efficiency_gate: float = DIFF_EFFICIENCY_GATE


@dataclass(frozen=True)
class DiscoveryConfig:
    max_file_size_kb: int = DEFAULT_MAX_FILE_SIZE_KB
    opaque_icon_min_px: int = MIN_RASTER_DIM_PX
    cold_flat_pdf_max_pages: int = FLAT_PDF_PAGE_LIMIT
    cold_flat_pdf_max_mb: Union[int, float] = 5
    cold_native_pdf_max_pages: int = NATIVE_PDF_PAGE_LIMIT
    cold_native_pdf_max_mb: Union[int, float] = 10
    cold_raster_max_mb: Union[int, float] = 10
    adr_dirs: Tuple[str, ...] = DEFAULT_ADR_DIRS
    adr_dirs_overridden: bool = False
    extra_ignore_dirs: Tuple[str, ...] = ()
    extra_ignore_patterns: Tuple[str, ...] = ()
    adr_touchpoints_max_bytes: int = DEFAULT_ADR_TOUCHPOINTS_MAX_BYTES
    pinned_adrs: Tuple[str, ...] = ()


@dataclass(frozen=True)
class ArchetypesConfig:
    extension_map: Dict[str, str] = field(default_factory=dict)
    sorted_extension_rules: Tuple[Tuple[str, str], ...] = ()
    budgets: Dict[str, ArchetypeSpec] = field(default_factory=lambda: dict(ARCHETYPES))
    state_tiers: Dict[str, StateTierSpec] = field(default_factory=lambda: dict(STATE_TIERS))


@dataclass(frozen=True)
class PluginsConfig:
    plugin_timeout_sec: int = DEFAULT_PLUGIN_TIMEOUT_SEC
    symbol_extractors: Tuple[Tuple[str, str], ...] = ()
    sidecar_hydrators: Tuple[Tuple[str, str], ...] = ()


@dataclass(frozen=True)
class EffectiveConfig:
    config_present: bool = False
    config_version: int = 2
    sharding: ShardingConfig = field(default_factory=ShardingConfig)
    control_loop: ControlLoopConfig = field(default_factory=ControlLoopConfig)
    discovery: DiscoveryConfig = field(default_factory=DiscoveryConfig)
    archetypes: ArchetypesConfig = field(default_factory=ArchetypesConfig)
    plugins: PluginsConfig = field(default_factory=PluginsConfig)
    delta_cfg: Dict[str, object] = field(default_factory=dict)
    config_delta_bytes: Optional[bytes] = None
    plugin_digests: Tuple[Tuple[str, str], ...] = ()
    plugin_preimage_bytes: Optional[bytes] = None


@dataclass(frozen=True)
class LocalOverlayConfig:
    """Validated .tokenme/config.local.json (config_version: 2) selector configuration."""

    config_present: bool = False
    config_version: int = 2
    schema_url: Optional[str] = None
    include_paths: Tuple[str, ...] = ()
    include_globs: Tuple[str, ...] = ()
    decision_paths: Tuple[str, ...] = ()
    decision_globs: Tuple[str, ...] = ()
    exclude_globs: Tuple[str, ...] = ()
    include_topology: bool = False
    include_purpose: bool = False


DEFAULT_EFFECTIVE_CONFIG = EffectiveConfig()

DUMP_CONFIG_TEMPLATE: str = """{
  "config_version": 2,

  // Tier A: Sharding, Hop-Relaxation & Root Ejection Thresholds
  "sharding": {
    "hop0_split_tokens": 1500,             // valid: >= 500, <= monolith_max_tokens
    "monolith_max_tokens": 3000,           // valid: >= hop0_split_tokens
    "hop_relaxation_alpha": 0.50,          // valid: 0.00..2.00
    "shard_max_tokens_cap": 4000,          // valid: >= hop0_split_tokens
    "min_split_sections": 2,               // valid: >= 2
    "min_child_viability_ratio": 0.25,     // valid: 0.05..0.50
    "root_line_ceiling": 150,              // valid: 50..single_overflow_ceiling_lines
    "single_overflow_ceiling_lines": 250,  // valid: >= root_line_ceiling
    "dir_projected_line_ceiling": 100,     // valid: >= 25
    "shard_trigger_symbols": 75,           // valid: >= 10
    "opaque_shard_count_threshold": 8,     // valid: >= 1
    "opaque_lines_per_asset": 5,           // valid: >= 1
    "adr_shard_count_threshold": 20        // valid: 5..100
  },

  // Tier B: Coupled Hysteresis, Guardband & Triage Efficiency Ratios
  "control_loop": {
    "hysteresis_merge_ratio": 0.35,        // valid: 0.05..0.70 (requires parent - merge >= 0.15)
    "parent_absorption_ratio": 0.65,       // valid: 0.20..0.85 (requires parent - merge >= 0.15)
    "hard_byte_guardband": 1.25,           // valid: 1.00..2.00
    "diff_efficiency_gate": 0.60           // valid: 0.05..1.50
  },

  // Tier A: Discovery, Cold Payload Demotion & Additive Ignore Rules
  "discovery": {
    "max_file_size_kb": 1024,              // valid: >= 16 (source/text pipeline ceiling)
    "opaque_icon_min_px": 128,             // valid: >= 16
    "cold_flat_pdf_max_pages": 5,          // valid: >= 1
    "cold_flat_pdf_max_mb": 5,             // valid: >= 1
    "cold_native_pdf_max_pages": 15,       // valid: >= 1
    "cold_native_pdf_max_mb": 10,          // valid: >= 1
    "cold_raster_max_mb": 10,              // valid: >= 1
    "adr_dirs": ["docs/adr", "docs/decisions"], // valid: non-empty list of relative POSIX paths
    "extra_ignore_dirs": [],               // additive directory names unioned with built-in defaults
    "extra_ignore_patterns": [],           // additive fnmatch globs unioned with built-in defaults
    "adr_touchpoints_max_bytes": 140,      // valid: 48..280
    "pinned_adrs": []                      // optional up to 5 ADR IDs pinned inline when sharded
  },

  // Custom Extension-to-Archetype Routing & Optional Budget Overrides
  "archetypes": {
    "extension_map": {},                   // e.g. {".qmd": "SPEC_DOC", ".schema.json": "DATA_SCHEMA"}
    "budgets": {},                         // optional per-archetype [base_tok, k_factor, max_tok]
    "state_tiers": {}                      // optional partial overrides for MONOLITHIC_MANIFEST, ROOT_ROUTER, DOMAIN_SHARD
  },

  // Optional Repository-Scoped Plugins (Untrusted by default; see ADR-024)
  "plugins": {
    "plugin_timeout_sec": 15,            // valid: 1..120 (wall-clock timeout for Class B hydrators)
    "symbol_extractors": {},             // Class A: {".gcode": ".tokenme/plugins/gcode_lexer.py"}
    "sidecar_hydrators": {}              // Class B: {".step": ".tokenme/plugins/step_skim.py"}
  }
}"""

_RE_JSONC_TOKEN = re.compile(
    r'(?P<str>"(?:\\[\s\S]|[^"\\\n])*")'
    r"|(?P<block>/\*[\s\S]*?\*/)"
    r"|(?P<unclosed>/\*[\s\S]*$)"
    r"|(?P<line>//[^\n]*)"
)
_RE_DRIVE_PREFIX = re.compile(r"^[A-Za-z]:")
_BOM_PREFIXES: Tuple[bytes, ...] = (
    b"\xef\xbb\xbf",
    b"\xff\xfe\x00\x00",
    b"\x00\x00\xfe\xff",
    b"\xff\xfe",
    b"\xfe\xff",
)
_ROOT_CONFIG_KEYS: FrozenSet[str] = frozenset(
    {"$schema", "config_version", "sharding", "control_loop", "discovery", "archetypes", "plugins"}
)
_PLUGINS_CONFIG_KEYS: FrozenSet[str] = frozenset(
    {"plugin_timeout_sec", "symbol_extractors", "sidecar_hydrators"}
)
_SHARDING_CONFIG_KEYS: FrozenSet[str] = frozenset(
    {
        "hop0_split_tokens",
        "monolith_max_tokens",
        "hop_relaxation_alpha",
        "shard_max_tokens_cap",
        "min_split_sections",
        "min_child_viability_ratio",
        "root_line_ceiling",
        "single_overflow_ceiling_lines",
        "dir_projected_line_ceiling",
        "shard_trigger_symbols",
        "opaque_shard_count_threshold",
        "opaque_lines_per_asset",
        "adr_shard_count_threshold",
    }
)
_CONTROL_LOOP_CONFIG_KEYS: FrozenSet[str] = frozenset(
    {
        "hysteresis_merge_ratio",
        "parent_absorption_ratio",
        "hard_byte_guardband",
        "diff_efficiency_gate",
    }
)
_DISCOVERY_CONFIG_KEYS: FrozenSet[str] = frozenset(
    {
        "max_file_size_kb",
        "opaque_icon_min_px",
        "cold_flat_pdf_max_pages",
        "cold_flat_pdf_max_mb",
        "cold_native_pdf_max_pages",
        "cold_native_pdf_max_mb",
        "cold_raster_max_mb",
        "adr_dirs",
        "extra_ignore_dirs",
        "extra_ignore_patterns",
        "adr_touchpoints_max_bytes",
        "pinned_adrs",
    }
)
_LEGACY_V1_DISCOVERY_KEY_MAP: Dict[str, str] = {
    "l4_flat_pdf_max_pages": "cold_flat_pdf_max_pages",
    "l4_flat_pdf_max_mb": "cold_flat_pdf_max_mb",
    "l4_native_pdf_max_pages": "cold_native_pdf_max_pages",
    "l4_native_pdf_max_mb": "cold_native_pdf_max_mb",
    "l4_raster_max_mb": "cold_raster_max_mb",
}
_LEGACY_V1_STATE_TIER_KEY_MAP: Dict[str, str] = {
    "L1_MONO": "MONOLITHIC_MANIFEST",
    "L1_ROOT": "ROOT_ROUTER",
    "L2_SHARD": "DOMAIN_SHARD",
}
_LEGACY_V1_DISCOVERY_KEYS: FrozenSet[str] = frozenset(_LEGACY_V1_DISCOVERY_KEY_MAP.keys())
_LEGACY_V1_STATE_TIER_KEYS: FrozenSet[str] = frozenset(_LEGACY_V1_STATE_TIER_KEY_MAP.keys())
_V1_TO_V2_JSON_KEY_MAP: Dict[str, str] = {
    **_LEGACY_V1_DISCOVERY_KEY_MAP,
    **_LEGACY_V1_STATE_TIER_KEY_MAP,
}
_ARCHETYPES_CONFIG_KEYS: FrozenSet[str] = frozenset(
    {"extension_map", "budgets", "state_tiers"}
)
_STATE_TIER_FIELD_KEYS: FrozenSet[str] = frozenset(
    {"purpose_max_bytes", "topology_min_edges", "topology_max_edges", "topology_max_bytes"}
)


def strip_jsonc_comments(raw_text: str) -> str:
    """Strip // and /* */ comments outside double-quoted JSON strings while preserving line numbers.

    # Why not reuse strip_comments_preserving_strings(..., '.json') / GENERIC_HYBRID:
    # GENERIC_HYBRID strips '#' comments and treats single-quoted '...' spans as string literals,
    # which masks invalid '#' syntax and misparses apostrophes before '//'.
    """
    norm = raw_text.replace("\r\n", "\n").replace("\r", "\n")

    def _replace(m: re.Match) -> str:
        grp = m.lastgroup
        if grp == "str":
            return m.group(0)
        if grp == "block":
            return "\n" * m.group(0).count("\n")
        if grp == "unclosed":
            line_no = norm.count("\n", 0, m.start()) + 1
            raise ConfigValidationError(
                f"Unterminated block comment '/*' starting at line {line_no}."
            )
        return ""

    return _RE_JSONC_TOKEN.sub(_replace, norm)


def _reject_duplicate_json_keys(pairs: List[Tuple[str, object]]) -> Dict[str, object]:
    out: Dict[str, object] = {}
    for k, v in pairs:
        if k in out:
            raise ConfigValidationError(
                f"Duplicate JSON key '{k}' in '.tokenme/config.json'."
            )
        out[k] = v
    return out


def _reject_nonfinite_json_constant(token: str) -> object:
    raise ConfigValidationError(
        f"Non-finite JSON constant '{token}' is not permitted in '.tokenme/config.json'."
    )


def parse_jsonc_config_text(
    raw_text: str, source_label: str = ".tokenme/config.json"
) -> Dict[str, object]:
    """Parse stripped JSONC configuration text while rejecting duplicate keys and non-finite constants."""
    stripped = strip_jsonc_comments(raw_text)

    def _dup_hook(pairs: List[Tuple[str, object]]) -> Dict[str, object]:
        out: Dict[str, object] = {}
        for k, v in pairs:
            if k in out:
                raise ConfigValidationError(
                    f"Duplicate JSON key '{k}' in '{source_label}'."
                )
            out[k] = v
        return out

    def _nonfinite_hook(token: str) -> object:
        raise ConfigValidationError(
            f"Non-finite JSON constant '{token}' is not permitted in '{source_label}'."
        )

    try:
        parsed = json.loads(
            stripped,
            object_pairs_hook=_dup_hook,
            parse_constant=_nonfinite_hook,
        )
    except json.JSONDecodeError as exc:
        raise ConfigValidationError(
            f"Invalid JSONC syntax in '{source_label}' at line {exc.lineno}, column {exc.colno}: {exc.msg}"
        ) from exc
    if not isinstance(parsed, dict):
        raise ConfigValidationError(
            f"Top-level value in '{source_label}' must be a JSON object."
        )
    return parsed


def _require_cfg_int(val: object, key_path: str) -> int:
    if isinstance(val, bool) or not isinstance(val, int):
        raise ConfigValidationError(f"Config key '{key_path}' must be an integer.")
    return val


def _require_cfg_number(val: object, key_path: str) -> float:
    if isinstance(val, bool) or not isinstance(val, (int, float)):
        raise ConfigValidationError(f"Config key '{key_path}' must be a finite number.")
    fval = float(val)
    if not math.isfinite(fval):
        raise ConfigValidationError(f"Config key '{key_path}' must be a finite number.")
    return fval


def _require_cfg_dict(val: object, key_path: str) -> Dict[str, object]:
    if not isinstance(val, dict):
        raise ConfigValidationError(f"Config section '{key_path}' must be a JSON object.")
    return val


def _check_cfg_allowlist(obj: Dict[str, object], allowed: FrozenSet[str], section: str) -> None:
    unknown = sorted(k for k in obj if k not in allowed)
    if unknown:
        raise ConfigValidationError(
            f"Unknown key(s) in '{section}': {', '.join(unknown)}."
        )


def _normalize_mb_value(val: object, key_path: str) -> Union[int, float]:
    fval = _require_cfg_number(val, key_path)
    if fval < 1.0:
        raise ConfigValidationError(f"Config key '{key_path}' must be >= 1.")
    return int(fval) if fval.is_integer() else fval


def _validate_sharding_section(raw_sec: Dict[str, object]) -> Tuple[ShardingConfig, Dict[str, object]]:
    _check_cfg_allowlist(raw_sec, _SHARDING_CONFIG_KEYS, "sharding")
    defs = DEFAULT_EFFECTIVE_CONFIG.sharding
    hop0 = _require_cfg_int(raw_sec["hop0_split_tokens"], "sharding.hop0_split_tokens") if "hop0_split_tokens" in raw_sec else defs.hop0_split_tokens
    mono = _require_cfg_int(raw_sec["monolith_max_tokens"], "sharding.monolith_max_tokens") if "monolith_max_tokens" in raw_sec else defs.monolith_max_tokens
    alpha = _require_cfg_number(raw_sec["hop_relaxation_alpha"], "sharding.hop_relaxation_alpha") if "hop_relaxation_alpha" in raw_sec else defs.hop_relaxation_alpha
    cap = _require_cfg_int(raw_sec["shard_max_tokens_cap"], "sharding.shard_max_tokens_cap") if "shard_max_tokens_cap" in raw_sec else defs.shard_max_tokens_cap
    min_sec = _require_cfg_int(raw_sec["min_split_sections"], "sharding.min_split_sections") if "min_split_sections" in raw_sec else defs.min_split_sections
    min_viab = _require_cfg_number(raw_sec["min_child_viability_ratio"], "sharding.min_child_viability_ratio") if "min_child_viability_ratio" in raw_sec else defs.min_child_viability_ratio
    root_lines = _require_cfg_int(raw_sec["root_line_ceiling"], "sharding.root_line_ceiling") if "root_line_ceiling" in raw_sec else defs.root_line_ceiling
    single_lines = _require_cfg_int(raw_sec["single_overflow_ceiling_lines"], "sharding.single_overflow_ceiling_lines") if "single_overflow_ceiling_lines" in raw_sec else defs.single_overflow_ceiling_lines
    dir_lines = _require_cfg_int(raw_sec["dir_projected_line_ceiling"], "sharding.dir_projected_line_ceiling") if "dir_projected_line_ceiling" in raw_sec else defs.dir_projected_line_ceiling
    trig_syms = _require_cfg_int(raw_sec["shard_trigger_symbols"], "sharding.shard_trigger_symbols") if "shard_trigger_symbols" in raw_sec else defs.shard_trigger_symbols
    opaque_cnt = _require_cfg_int(raw_sec["opaque_shard_count_threshold"], "sharding.opaque_shard_count_threshold") if "opaque_shard_count_threshold" in raw_sec else defs.opaque_shard_count_threshold
    opaque_lines = _require_cfg_int(raw_sec["opaque_lines_per_asset"], "sharding.opaque_lines_per_asset") if "opaque_lines_per_asset" in raw_sec else defs.opaque_lines_per_asset
    adr_shard_cnt = _require_cfg_int(raw_sec["adr_shard_count_threshold"], "sharding.adr_shard_count_threshold") if "adr_shard_count_threshold" in raw_sec else defs.adr_shard_count_threshold

    if hop0 < 500:
        raise ConfigValidationError("sharding.hop0_split_tokens must be >= 500.")
    if mono < hop0:
        raise ConfigValidationError("sharding.monolith_max_tokens must be >= sharding.hop0_split_tokens.")
    if cap < hop0:
        raise ConfigValidationError("sharding.shard_max_tokens_cap must be >= sharding.hop0_split_tokens.")
    if not (0.0 <= alpha <= 2.0):
        raise ConfigValidationError("sharding.hop_relaxation_alpha must be within 0.0..2.0.")
    if min_sec < 2:
        raise ConfigValidationError("sharding.min_split_sections must be >= 2.")
    if not (0.05 <= min_viab <= 0.50):
        raise ConfigValidationError("sharding.min_child_viability_ratio must be within 0.05..0.50.")
    if root_lines < 50:
        raise ConfigValidationError("sharding.root_line_ceiling must be >= 50.")
    if single_lines < root_lines:
        raise ConfigValidationError("sharding.single_overflow_ceiling_lines must be >= sharding.root_line_ceiling.")
    if dir_lines < 25:
        raise ConfigValidationError("sharding.dir_projected_line_ceiling must be >= 25.")
    if trig_syms < 10:
        raise ConfigValidationError("sharding.shard_trigger_symbols must be >= 10.")
    if opaque_cnt < 1:
        raise ConfigValidationError("sharding.opaque_shard_count_threshold must be >= 1.")
    if opaque_lines < 1:
        raise ConfigValidationError("sharding.opaque_lines_per_asset must be >= 1.")
    if not (5 <= adr_shard_cnt <= 100):
        raise ConfigValidationError("sharding.adr_shard_count_threshold must be within 5..100.")

    eff = ShardingConfig(
        hop0_split_tokens=hop0,
        monolith_max_tokens=mono,
        hop_relaxation_alpha=alpha,
        shard_max_tokens_cap=cap,
        min_split_sections=min_sec,
        min_child_viability_ratio=min_viab,
        root_line_ceiling=root_lines,
        single_overflow_ceiling_lines=single_lines,
        dir_projected_line_ceiling=dir_lines,
        shard_trigger_symbols=trig_syms,
        opaque_shard_count_threshold=opaque_cnt,
        opaque_lines_per_asset=opaque_lines,
        adr_shard_count_threshold=adr_shard_cnt,
    )
    delta: Dict[str, object] = {}
    for k in sorted(_SHARDING_CONFIG_KEYS):
        val = getattr(eff, k)
        if val != getattr(defs, k):
            delta[k] = val
    return eff, delta


def _validate_control_loop_section(
    raw_sec: Dict[str, object],
) -> Tuple[ControlLoopConfig, Dict[str, object]]:
    _check_cfg_allowlist(raw_sec, _CONTROL_LOOP_CONFIG_KEYS, "control_loop")
    defs = DEFAULT_EFFECTIVE_CONFIG.control_loop
    merge_r = _require_cfg_number(raw_sec["hysteresis_merge_ratio"], "control_loop.hysteresis_merge_ratio") if "hysteresis_merge_ratio" in raw_sec else defs.hysteresis_merge_ratio
    parent_r = _require_cfg_number(raw_sec["parent_absorption_ratio"], "control_loop.parent_absorption_ratio") if "parent_absorption_ratio" in raw_sec else defs.parent_absorption_ratio
    guardband = _require_cfg_number(raw_sec["hard_byte_guardband"], "control_loop.hard_byte_guardband") if "hard_byte_guardband" in raw_sec else defs.hard_byte_guardband
    diff_gate = _require_cfg_number(raw_sec["diff_efficiency_gate"], "control_loop.diff_efficiency_gate") if "diff_efficiency_gate" in raw_sec else defs.diff_efficiency_gate

    if not (0.05 <= merge_r < parent_r <= 0.85) or ((parent_r - merge_r) + 1e-9 < 0.15):
        raise ConfigValidationError(
            "control_loop hysteresis bounds violated: require 0.05 <= hysteresis_merge_ratio < parent_absorption_ratio <= 0.85 and (parent_absorption_ratio - hysteresis_merge_ratio) >= 0.15."
        )
    if not (1.00 <= guardband <= 2.00):
        raise ConfigValidationError("control_loop.hard_byte_guardband must be within 1.00..2.00.")
    if not (0.05 <= diff_gate <= 1.50):
        raise ConfigValidationError("control_loop.diff_efficiency_gate must be within 0.05..1.50.")

    eff = ControlLoopConfig(
        hysteresis_merge_ratio=merge_r,
        parent_absorption_ratio=parent_r,
        hard_byte_guardband=guardband,
        diff_efficiency_gate=diff_gate,
    )
    delta: Dict[str, object] = {}
    for k in sorted(_CONTROL_LOOP_CONFIG_KEYS):
        val = getattr(eff, k)
        if val != getattr(defs, k):
            delta[k] = val
    return eff, delta


def _validate_discovery_section(
    raw_sec: Dict[str, object],
) -> Tuple[DiscoveryConfig, Dict[str, object]]:
    _check_cfg_allowlist(raw_sec, _DISCOVERY_CONFIG_KEYS, "discovery")
    defs = DEFAULT_EFFECTIVE_CONFIG.discovery
    max_kb = _require_cfg_int(raw_sec["max_file_size_kb"], "discovery.max_file_size_kb") if "max_file_size_kb" in raw_sec else defs.max_file_size_kb
    min_px = _require_cfg_int(raw_sec["opaque_icon_min_px"], "discovery.opaque_icon_min_px") if "opaque_icon_min_px" in raw_sec else defs.opaque_icon_min_px
    flat_p = _require_cfg_int(raw_sec["cold_flat_pdf_max_pages"], "discovery.cold_flat_pdf_max_pages") if "cold_flat_pdf_max_pages" in raw_sec else defs.cold_flat_pdf_max_pages
    flat_mb = _normalize_mb_value(raw_sec["cold_flat_pdf_max_mb"], "discovery.cold_flat_pdf_max_mb") if "cold_flat_pdf_max_mb" in raw_sec else defs.cold_flat_pdf_max_mb
    nat_p = _require_cfg_int(raw_sec["cold_native_pdf_max_pages"], "discovery.cold_native_pdf_max_pages") if "cold_native_pdf_max_pages" in raw_sec else defs.cold_native_pdf_max_pages
    nat_mb = _normalize_mb_value(raw_sec["cold_native_pdf_max_mb"], "discovery.cold_native_pdf_max_mb") if "cold_native_pdf_max_mb" in raw_sec else defs.cold_native_pdf_max_mb
    rast_mb = _normalize_mb_value(raw_sec["cold_raster_max_mb"], "discovery.cold_raster_max_mb") if "cold_raster_max_mb" in raw_sec else defs.cold_raster_max_mb
    adr_tp_max = _require_cfg_int(raw_sec["adr_touchpoints_max_bytes"], "discovery.adr_touchpoints_max_bytes") if "adr_touchpoints_max_bytes" in raw_sec else defs.adr_touchpoints_max_bytes

    if max_kb < 16:
        raise ConfigValidationError("discovery.max_file_size_kb must be >= 16.")
    if min_px < 16:
        raise ConfigValidationError("discovery.opaque_icon_min_px must be >= 16.")
    if flat_p < 1:
        raise ConfigValidationError("discovery.cold_flat_pdf_max_pages must be >= 1.")
    if nat_p < 1:
        raise ConfigValidationError("discovery.cold_native_pdf_max_pages must be >= 1.")
    if not (48 <= adr_tp_max <= 280):
        raise ConfigValidationError("discovery.adr_touchpoints_max_bytes must be within 48..280.")

    if "adr_dirs" in raw_sec:
        raw_adrs = raw_sec["adr_dirs"]
        if not isinstance(raw_adrs, list) or not raw_adrs:
            raise ConfigValidationError("discovery.adr_dirs must be a non-empty list of relative POSIX paths.")
        cleaned_adrs: List[str] = []
        for entry in raw_adrs:
            if not isinstance(entry, str) or entry != entry.strip():
                raise ConfigValidationError("discovery.adr_dirs entries must be trimmed strings.")
            if "\x00" in entry or "\\" in entry or entry.startswith("/") or _RE_DRIVE_PREFIX.match(entry):
                raise ConfigValidationError(f"Invalid relative POSIX path in discovery.adr_dirs: '{entry}'.")
            trimmed = entry.rstrip("/")
            if not trimmed or any(seg in ("", ".", "..") for seg in trimmed.split("/")):
                raise ConfigValidationError(f"Unsafe or empty path segment in discovery.adr_dirs: '{entry}'.")
            cleaned_adrs.append(trimmed)
        adr_dirs_tuple = tuple(dict.fromkeys(cleaned_adrs))
        adr_dirs_overridden = adr_dirs_tuple != DEFAULT_ADR_DIRS
    else:
        adr_dirs_tuple = DEFAULT_ADR_DIRS
        adr_dirs_overridden = False

    if "extra_ignore_dirs" in raw_sec:
        raw_ign_dirs = raw_sec["extra_ignore_dirs"]
        if not isinstance(raw_ign_dirs, list):
            raise ConfigValidationError("discovery.extra_ignore_dirs must be a list of directory names.")
        cleaned_dirs: List[str] = []
        for entry in raw_ign_dirs:
            if not isinstance(entry, str):
                raise ConfigValidationError("discovery.extra_ignore_dirs entries must be strings.")
            s = entry.strip()
            if not s or "/" in s or "\\" in s or "\x00" in s or s in (".", ".."):
                raise ConfigValidationError(f"Invalid directory name in discovery.extra_ignore_dirs: '{entry}'.")
            cleaned_dirs.append(s)
        extra_dirs_tuple = tuple(sorted(set(cleaned_dirs)))
    else:
        extra_dirs_tuple = ()

    if "extra_ignore_patterns" in raw_sec:
        raw_ign_pats = raw_sec["extra_ignore_patterns"]
        if not isinstance(raw_ign_pats, list):
            raise ConfigValidationError("discovery.extra_ignore_patterns must be a list of glob strings.")
        cleaned_pats: List[str] = []
        for entry in raw_ign_pats:
            if not isinstance(entry, str):
                raise ConfigValidationError("discovery.extra_ignore_patterns entries must be strings.")
            s = entry.strip()
            if not s or "\x00" in s:
                raise ConfigValidationError(f"Invalid pattern in discovery.extra_ignore_patterns: '{entry}'.")
            cleaned_pats.append(s)
        extra_pats_tuple = tuple(sorted(set(cleaned_pats)))
    else:
        extra_pats_tuple = ()

    if "pinned_adrs" in raw_sec:
        raw_pinned = raw_sec["pinned_adrs"]
        if not isinstance(raw_pinned, list):
            raise ConfigValidationError("discovery.pinned_adrs must be a list of ADR IDs.")
        if len(raw_pinned) > ADR_PINNED_MAX_COUNT:
            raise ConfigValidationError(
                f"discovery.pinned_adrs must contain at most {ADR_PINNED_MAX_COUNT} entries."
            )
        cleaned_pinned: List[str] = []
        for entry in raw_pinned:
            if not isinstance(entry, str) or entry != entry.strip() or not _RE_PINNED_ADR_ID.fullmatch(entry):
                raise ConfigValidationError(f"Invalid ADR ID in discovery.pinned_adrs: '{entry}'.")
            cleaned_pinned.append(entry.upper())
        pinned_tuple = tuple(dict.fromkeys(cleaned_pinned))
    else:
        pinned_tuple = ()

    eff = DiscoveryConfig(
        max_file_size_kb=max_kb,
        opaque_icon_min_px=min_px,
        cold_flat_pdf_max_pages=flat_p,
        cold_flat_pdf_max_mb=flat_mb,
        cold_native_pdf_max_pages=nat_p,
        cold_native_pdf_max_mb=nat_mb,
        cold_raster_max_mb=rast_mb,
        adr_dirs=adr_dirs_tuple,
        adr_dirs_overridden=adr_dirs_overridden,
        extra_ignore_dirs=extra_dirs_tuple,
        extra_ignore_patterns=extra_pats_tuple,
        adr_touchpoints_max_bytes=adr_tp_max,
        pinned_adrs=pinned_tuple,
    )
    delta: Dict[str, object] = {}
    for k in (
        "max_file_size_kb",
        "opaque_icon_min_px",
        "cold_flat_pdf_max_pages",
        "cold_flat_pdf_max_mb",
        "cold_native_pdf_max_pages",
        "cold_native_pdf_max_mb",
        "cold_raster_max_mb",
        "adr_touchpoints_max_bytes",
    ):
        val = getattr(eff, k)
        if val != getattr(defs, k):
            delta[k] = val
    if adr_dirs_tuple != DEFAULT_ADR_DIRS:
        delta["adr_dirs"] = list(adr_dirs_tuple)
    if extra_dirs_tuple:
        delta["extra_ignore_dirs"] = list(extra_dirs_tuple)
    if extra_pats_tuple:
        delta["extra_ignore_patterns"] = list(extra_pats_tuple)
    if pinned_tuple:
        delta["pinned_adrs"] = list(pinned_tuple)
    return eff, delta


def _validate_archetypes_section(
    raw_sec: Dict[str, object],
) -> Tuple[ArchetypesConfig, Dict[str, object]]:
    _check_cfg_allowlist(raw_sec, _ARCHETYPES_CONFIG_KEYS, "archetypes")
    norm_ext_map: Dict[str, str] = {}
    if "extension_map" in raw_sec:
        ext_dict = _require_cfg_dict(raw_sec["extension_map"], "archetypes.extension_map")
        for k, v in ext_dict.items():
            if not isinstance(k, str) or k != k.strip():
                raise ConfigValidationError(f"Invalid suffix key in archetypes.extension_map: '{k}'.")
            k_low = k.lower()
            if (
                not k_low.startswith(".")
                or len(k_low) < 2
                or k_low.endswith(".")
                or "/" in k_low
                or "\\" in k_low
                or "\x00" in k_low
            ):
                raise ConfigValidationError(f"Invalid suffix key in archetypes.extension_map: '{k}'.")
            if k_low in norm_ext_map:
                raise ConfigValidationError(
                    f"Case-insensitive collision in archetypes.extension_map for '{k}'."
                )
            if not isinstance(v, str) or v not in ARCHETYPES:
                raise ConfigValidationError(
                    f"Unknown archetype '{v}' in archetypes.extension_map['{k}']."
                )
            norm_ext_map[k_low] = v
    sorted_ext_rules = tuple(sorted(norm_ext_map.items(), key=lambda kv: (-len(kv[0]), kv[0])))

    eff_budgets = dict(ARCHETYPES)
    budgets_delta: Dict[str, List[int]] = {}
    if "budgets" in raw_sec:
        b_dict = _require_cfg_dict(raw_sec["budgets"], "archetypes.budgets")
        for arch_name, raw_tuple in b_dict.items():
            if arch_name not in ARCHETYPES:
                raise ConfigValidationError(f"Unknown archetype '{arch_name}' in archetypes.budgets.")
            if not isinstance(raw_tuple, list) or len(raw_tuple) != 3:
                raise ConfigValidationError(
                    f"archetypes.budgets.{arch_name} must be a 3-element integer list [base_tok, k_factor, max_tok]."
                )
            base_tok = _require_cfg_int(raw_tuple[0], f"archetypes.budgets.{arch_name}[0]")
            k_factor = _require_cfg_int(raw_tuple[1], f"archetypes.budgets.{arch_name}[1]")
            max_tok = _require_cfg_int(raw_tuple[2], f"archetypes.budgets.{arch_name}[2]")
            if not (5 <= base_tok <= max_tok <= 500) or not (0 <= k_factor <= 100):
                raise ConfigValidationError(
                    f"Out-of-range budget tuple for archetypes.budgets.{arch_name}: {[base_tok, k_factor, max_tok]}."
                )
            eff_budgets[arch_name] = ArchetypeSpec(
                arch_name, base_tok=base_tok, k_factor=k_factor, max_tok=max_tok
            )
            def_b = ARCHETYPES[arch_name]
            if (base_tok, k_factor, max_tok) != (def_b.base_tok, def_b.k_factor, def_b.max_tok):
                budgets_delta[arch_name] = [base_tok, k_factor, max_tok]

    eff_tiers = dict(STATE_TIERS)
    tiers_delta: Dict[str, Dict[str, int]] = {}
    if "state_tiers" in raw_sec:
        st_dict = _require_cfg_dict(raw_sec["state_tiers"], "archetypes.state_tiers")
        for tier_id, raw_tier in st_dict.items():
            if tier_id not in STATE_TIERS:
                raise ConfigValidationError(f"Unknown state tier '{tier_id}' in archetypes.state_tiers.")
            tier_obj = _require_cfg_dict(raw_tier, f"archetypes.state_tiers.{tier_id}")
            _check_cfg_allowlist(tier_obj, _STATE_TIER_FIELD_KEYS, f"archetypes.state_tiers.{tier_id}")
            def_t = STATE_TIERS[tier_id]
            p_max = _require_cfg_int(tier_obj["purpose_max_bytes"], f"archetypes.state_tiers.{tier_id}.purpose_max_bytes") if "purpose_max_bytes" in tier_obj else def_t.purpose_max_bytes
            t_min = _require_cfg_int(tier_obj["topology_min_edges"], f"archetypes.state_tiers.{tier_id}.topology_min_edges") if "topology_min_edges" in tier_obj else def_t.topology_min_edges
            t_max = _require_cfg_int(tier_obj["topology_max_edges"], f"archetypes.state_tiers.{tier_id}.topology_max_edges") if "topology_max_edges" in tier_obj else def_t.topology_max_edges
            t_bytes = _require_cfg_int(tier_obj["topology_max_bytes"], f"archetypes.state_tiers.{tier_id}.topology_max_bytes") if "topology_max_bytes" in tier_obj else def_t.topology_max_bytes
            if not (90 <= p_max <= 2000):
                raise ConfigValidationError(f"archetypes.state_tiers.{tier_id}.purpose_max_bytes must be within 90..2000.")
            if not (1 <= t_min <= t_max <= 32):
                raise ConfigValidationError(f"archetypes.state_tiers.{tier_id} requires 1 <= topology_min_edges <= topology_max_edges <= 32.")
            if not (120 <= t_bytes <= 4096):
                raise ConfigValidationError(f"archetypes.state_tiers.{tier_id}.topology_max_bytes must be within 120..4096.")
            eff_tiers[tier_id] = StateTierSpec(
                tier_id,
                purpose_max_bytes=p_max,
                topology_min_edges=t_min,
                topology_max_edges=t_max,
                topology_max_bytes=t_bytes,
            )
            td: Dict[str, int] = {}
            if p_max != def_t.purpose_max_bytes:
                td["purpose_max_bytes"] = p_max
            if t_min != def_t.topology_min_edges:
                td["topology_min_edges"] = t_min
            if t_max != def_t.topology_max_edges:
                td["topology_max_edges"] = t_max
            if t_bytes != def_t.topology_max_bytes:
                td["topology_max_bytes"] = t_bytes
            if td:
                tiers_delta[tier_id] = td

    eff = ArchetypesConfig(
        extension_map=norm_ext_map,
        sorted_extension_rules=sorted_ext_rules,
        budgets=eff_budgets,
        state_tiers=eff_tiers,
    )
    delta: Dict[str, object] = {}
    if norm_ext_map:
        delta["extension_map"] = dict(sorted(norm_ext_map.items()))
    if budgets_delta:
        delta["budgets"] = budgets_delta
    if tiers_delta:
        delta["state_tiers"] = tiers_delta
    return eff, delta


def _validate_plugins_section(
    raw_sec: Dict[str, object],
    root: Optional[Path] = None,
) -> Tuple[PluginsConfig, Dict[str, object], Tuple[Tuple[str, str], ...]]:
    _check_cfg_allowlist(raw_sec, _PLUGINS_CONFIG_KEYS, "plugins")
    timeout_sec = (
        _require_cfg_int(raw_sec["plugin_timeout_sec"], "plugins.plugin_timeout_sec")
        if "plugin_timeout_sec" in raw_sec
        else DEFAULT_PLUGIN_TIMEOUT_SEC
    )
    if not (MIN_PLUGIN_TIMEOUT_SEC <= timeout_sec <= MAX_PLUGIN_TIMEOUT_SEC):
        raise ConfigValidationError(
            f"plugins.plugin_timeout_sec must be within {MIN_PLUGIN_TIMEOUT_SEC}..{MAX_PLUGIN_TIMEOUT_SEC}."
        )
    digest_by_rel: Dict[str, str] = {}

    def _validate_plugin_map(
        raw_obj: object, map_name: str, forbid_python_ast: bool
    ) -> Tuple[Tuple[Tuple[str, str], ...], Dict[str, str]]:
        raw_map = _require_cfg_dict(raw_obj, f"plugins.{map_name}")
        norm_map: Dict[str, str] = {}
        for raw_ext, raw_val in raw_map.items():
            if not isinstance(raw_ext, str) or raw_ext != raw_ext.strip() or not raw_ext:
                raise ConfigValidationError(
                    f"plugins.{map_name} extension key must be a trimmed non-empty string."
                )
            ext_low = raw_ext.lower()
            if (
                not ext_low.startswith(".")
                or len(ext_low) < 2
                or ext_low.endswith(".")
                or "/" in ext_low
                or "\\" in ext_low
                or "\x00" in ext_low
                or any(ch.isspace() for ch in ext_low)
            ):
                raise ConfigValidationError(
                    f"Invalid extension key '{raw_ext}' in plugins.{map_name}."
                )
            if ext_low in norm_map:
                raise ConfigValidationError(
                    f"Duplicate case-insensitive suffix '{ext_low}' in plugins.{map_name}."
                )
            if forbid_python_ast and ext_low in PYTHON_AST_EXTS:
                raise ConfigValidationError(
                    "plugins.symbol_extractors cannot override built-in Python AST extensions ('.py', '.pyi')."
                )
            if (
                not isinstance(raw_val, str)
                or raw_val != raw_val.strip()
                or not raw_val
                or "\x00" in raw_val
            ):
                raise ConfigValidationError(
                    f"plugins.{map_name}['{raw_ext}'] must be a trimmed non-empty relative path."
                )
            if raw_val.startswith("/") or raw_val.startswith("\\") or _RE_DRIVE_PREFIX.match(raw_val):
                raise ConfigValidationError(
                    f"plugins.{map_name}['{raw_ext}'] must be a relative path inside '.tokenme/plugins/'."
                )
            rel = raw_val.replace("\\", "/").removeprefix("./")
            if not rel.startswith(".tokenme/plugins/") or not rel.endswith(".py"):
                raise ConfigValidationError(
                    f"Declared plugin '{raw_val}' must reside inside '.tokenme/plugins/' and end with '.py'."
                )
            parts = rel.split("/")
            if len(parts) < 3 or any(seg in ("", ".", "..") for seg in parts) or parts[-1].lower() == "__init__.py":
                raise ConfigValidationError(
                    f"Invalid plugin path '{raw_val}' in plugins.{map_name}."
                )
            if root is None:
                raise ConfigValidationError(
                    f"Repository root is required to validate declared plugin '{rel}'."
                )
            if rel not in digest_by_rel:
                cur = root
                for seg in parts:
                    cur = cur / seg
                    if not os.path.lexists(cur):
                        raise ConfigValidationError(
                            f"Declared plugin '{rel}' does not exist on disk."
                        )
                    if os.path.islink(cur):
                        raise ConfigValidationError(
                            f"Symlinks are prohibited inside '.tokenme/plugins/' ('{rel}')."
                        )
                if not cur.is_file():
                    raise ConfigValidationError(
                        f"Declared plugin '{rel}' must be a regular file."
                    )
                try:
                    raw_b = cur.read_bytes()
                except OSError as exc:
                    raise ConfigValidationError(
                        f"Failed to read declared plugin '{rel}': {exc}"
                    ) from exc
                if raw_b.startswith(_BOM_PREFIXES):
                    raise ConfigValidationError(
                        f"Declared plugin '{rel}' must be UTF-8 without BOM."
                    )
                try:
                    raw_b.decode("utf-8", errors="strict")
                except UnicodeDecodeError as exc:
                    raise ConfigValidationError(
                        f"Declared plugin '{rel}' is not valid UTF-8: {exc}"
                    ) from exc
                digest_by_rel[rel] = hashlib.sha256(raw_b.replace(b"\r\n", b"\n").strip()).hexdigest()
            norm_map[ext_low] = rel
        sorted_rules = tuple(sorted(norm_map.items(), key=lambda kv: (-len(kv[0]), kv[0])))
        return sorted_rules, norm_map

    sym_rules, sym_map = _validate_plugin_map(
        raw_sec["symbol_extractors"] if "symbol_extractors" in raw_sec else {},
        "symbol_extractors",
        forbid_python_ast=True,
    )
    hyd_rules, hyd_map = _validate_plugin_map(
        raw_sec["sidecar_hydrators"] if "sidecar_hydrators" in raw_sec else {},
        "sidecar_hydrators",
        forbid_python_ast=False,
    )
    eff = PluginsConfig(
        plugin_timeout_sec=timeout_sec,
        symbol_extractors=sym_rules,
        sidecar_hydrators=hyd_rules,
    )
    delta: Dict[str, object] = {}
    if timeout_sec != DEFAULT_PLUGIN_TIMEOUT_SEC:
        delta["plugin_timeout_sec"] = timeout_sec
    if sym_map:
        delta["symbol_extractors"] = dict(sorted(sym_map.items()))
    if hyd_map:
        delta["sidecar_hydrators"] = dict(sorted(hyd_map.items()))
    plugin_digests = tuple(sorted(digest_by_rel.items()))
    return eff, delta, plugin_digests


def _validate_config_object(
    raw_cfg: Dict[str, object],
    root: Optional[Path] = None,
) -> EffectiveConfig:
    _check_cfg_allowlist(raw_cfg, _ROOT_CONFIG_KEYS, ".tokenme/config.json")
    if "$schema" in raw_cfg and not isinstance(raw_cfg["$schema"], str):
        raise ConfigValidationError("Config key '$schema' must be a string.")
    cfg_ver = _require_cfg_int(raw_cfg["config_version"], "config_version") if "config_version" in raw_cfg else 2
    raw_disc = raw_cfg.get("discovery")
    has_legacy_disc = isinstance(raw_disc, dict) and any(k in _LEGACY_V1_DISCOVERY_KEYS for k in raw_disc)
    raw_arch = raw_cfg.get("archetypes")
    raw_tiers = raw_arch.get("state_tiers") if isinstance(raw_arch, dict) else None
    has_legacy_tiers = isinstance(raw_tiers, dict) and any(k in _LEGACY_V1_STATE_TIER_KEYS for k in raw_tiers)
    if cfg_ver == 1 or has_legacy_disc or has_legacy_tiers:
        raise ConfigValidationError(
            f"Legacy TOKENME v2 configuration key/version detected in '.tokenme/config.json'; run `{_cli_cmd_hint()} --migrate-v3` to upgrade to config_version: 2."
        )
    if cfg_ver != 2:
        raise ConfigValidationError(f"Unsupported config_version '{cfg_ver}'; expected 2.")

    sharding_cfg, sharding_delta = _validate_sharding_section(
        _require_cfg_dict(raw_cfg["sharding"], "sharding") if "sharding" in raw_cfg else {}
    )
    control_cfg, control_delta = _validate_control_loop_section(
        _require_cfg_dict(raw_cfg["control_loop"], "control_loop") if "control_loop" in raw_cfg else {}
    )
    discovery_cfg, discovery_delta = _validate_discovery_section(
        _require_cfg_dict(raw_cfg["discovery"], "discovery") if "discovery" in raw_cfg else {}
    )
    archetypes_cfg, archetypes_delta = _validate_archetypes_section(
        _require_cfg_dict(raw_cfg["archetypes"], "archetypes") if "archetypes" in raw_cfg else {}
    )
    plugins_cfg, plugins_delta, plugin_digests = _validate_plugins_section(
        _require_cfg_dict(raw_cfg["plugins"], "plugins") if "plugins" in raw_cfg else {},
        root=root,
    )

    delta_cfg: Dict[str, object] = {}
    if sharding_delta:
        delta_cfg["sharding"] = sharding_delta
    if control_delta:
        delta_cfg["control_loop"] = control_delta
    if discovery_delta:
        delta_cfg["discovery"] = discovery_delta
    if archetypes_delta:
        delta_cfg["archetypes"] = archetypes_delta
    if plugins_delta:
        delta_cfg["plugins"] = plugins_delta

    config_delta_bytes = (
        json.dumps(delta_cfg, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8")
        if delta_cfg
        else None
    )
    plugin_preimage_bytes = serialize_plugin_digests_preimage(plugin_digests)
    return EffectiveConfig(
        config_present=True,
        config_version=cfg_ver,
        sharding=sharding_cfg,
        control_loop=control_cfg,
        discovery=discovery_cfg,
        archetypes=archetypes_cfg,
        plugins=plugins_cfg,
        delta_cfg=delta_cfg,
        config_delta_bytes=config_delta_bytes,
        plugin_digests=plugin_digests,
        plugin_preimage_bytes=plugin_preimage_bytes,
    )


def _read_repo_config_text(root: Path, filename: str = "config.json") -> Optional[str]:
    """Read raw UTF-8 .tokenme/config.json text after enforcing symlink and BOM guards."""
    control_dir = root / ".tokenme"
    rel_label = f".tokenme/{filename}"
    cfg_path = control_dir / filename
    if os.path.lexists(control_dir) and os.path.islink(control_dir):
        raise ConfigValidationError("Control-plane directory '.tokenme' cannot be a symlink.")
    if not os.path.lexists(cfg_path):
        return None
    if os.path.islink(cfg_path) or not cfg_path.is_file():
        raise ConfigValidationError(f"'{rel_label}' must be a regular non-symlink file.")
    try:
        raw_bytes = cfg_path.read_bytes()
    except OSError as exc:
        raise ConfigValidationError(f"Failed to read '{rel_label}': {exc}") from exc
    if raw_bytes.startswith(_BOM_PREFIXES):
        raise ConfigValidationError(f"'{rel_label}' must be UTF-8 without BOM.")
    try:
        return raw_bytes.decode("utf-8", errors="strict")
    except UnicodeDecodeError as exc:
        raise ConfigValidationError(f"'{rel_label}' is not valid UTF-8: {exc}") from exc


def load_repo_config(root: Path) -> EffectiveConfig:
    """Load and validate optional .tokenme/config.json against ADR-019 Tier A/B rules, or return defaults."""
    raw_text = _read_repo_config_text(root)
    if raw_text is None:
        return DEFAULT_EFFECTIVE_CONFIG
    parsed = parse_jsonc_config_text(raw_text)
    return _validate_config_object(parsed, root=root)


def is_local_overlay_manifest(path_or_name: str) -> bool:
    """Return True if path_or_name is TOKENME.local.txt or a TOKENME.local.*.txt overlay shard."""
    name = path_or_name.replace("\\", "/").rsplit("/", 1)[-1]
    low = name.lower()
    return low == "tokenme.local.txt" or (
        low.startswith("tokenme.local.") and low.endswith(".txt")
    )


is_local_manifest_filename = is_local_overlay_manifest


def _validate_local_selector_list(raw_val: object, key_name: str) -> Tuple[str, ...]:
    """Validate and deduplicate relative POSIX path/glob selectors for config.local.json."""
    # Why: Rejecting .git, .tokenme, TOKENME*.txt, and *.skim/*.why.txt prevents selector loops and self-referential manifests.
    if not isinstance(raw_val, list):
        raise ConfigValidationError(
            f"Config key '{key_name}' in '{LOCAL_CONFIG_REL_PATH}' must be a list of strings."
        )
    cleaned: List[str] = []
    for entry in raw_val:
        if not isinstance(entry, str) or not entry or entry != entry.strip():
            raise ConfigValidationError(
                f"Entries in '{key_name}' must be non-empty trimmed strings."
            )
        if (
            "\x00" in entry
            or "\\" in entry
            or entry.startswith("/")
            or _RE_DRIVE_PREFIX.match(entry) is not None
            or Path(entry).is_absolute()
        ):
            raise ConfigValidationError(
                f"Invalid relative POSIX selector in '{key_name}': '{entry}'."
            )
        trimmed = entry.rstrip("/")
        if not trimmed:
            raise ConfigValidationError(
                f"Empty selector after trimming in '{key_name}': '{entry}'."
            )
        segs = trimmed.split("/")
        if any(seg in ("", ".", "..") or seg.lower() in (".git", ".tokenme") for seg in segs):
            raise ConfigValidationError(
                f"Forbidden path segment in '{key_name}': '{entry}'."
            )
        last_low = segs[-1].lower()
        if (
            (last_low.startswith("tokenme") and last_low.endswith(".txt"))
            or last_low.endswith(".skim.txt")
            or last_low.endswith(".why.txt")
            or last_low.endswith(".l3.txt")
        ):
            raise ConfigValidationError(
                f"Forbidden manifest or sidecar target in '{key_name}': '{entry}'."
            )
        cleaned.append(trimmed)
    return tuple(dict.fromkeys(cleaned))


def load_local_config(root: Path) -> Optional[LocalOverlayConfig]:
    """Load and validate optional .tokenme/config.local.json against ADR-025 rules, or return None."""
    raw_text = _read_repo_config_text(root, filename="config.local.json")
    if raw_text is None:
        return None
    raw_cfg = parse_jsonc_config_text(raw_text, source_label=LOCAL_CONFIG_REL_PATH)
    _check_cfg_allowlist(raw_cfg, _LOCAL_CONFIG_KEYS, LOCAL_CONFIG_REL_PATH)
    schema_url: Optional[str] = None
    if "$schema" in raw_cfg:
        if not isinstance(raw_cfg["$schema"], str):
            raise ConfigValidationError(
                f"Config key '$schema' in '{LOCAL_CONFIG_REL_PATH}' must be a string."
            )
        schema_url = raw_cfg["$schema"]
    cfg_ver = (
        _require_cfg_int(raw_cfg["config_version"], "config_version")
        if "config_version" in raw_cfg
        else 2
    )
    if cfg_ver != 2:
        raise ConfigValidationError(
            f"Unsupported config_version '{cfg_ver}' in '{LOCAL_CONFIG_REL_PATH}'; expected 2."
        )
    inc_topo = raw_cfg.get("include_topology", False)
    if not isinstance(inc_topo, bool):
        raise ConfigValidationError(
            f"Config key 'include_topology' in '{LOCAL_CONFIG_REL_PATH}' must be a boolean."
        )
    inc_purp = raw_cfg.get("include_purpose", False)
    if not isinstance(inc_purp, bool):
        raise ConfigValidationError(
            f"Config key 'include_purpose' in '{LOCAL_CONFIG_REL_PATH}' must be a boolean."
        )
    include_paths = (
        _validate_local_selector_list(raw_cfg["include_paths"], "include_paths")
        if "include_paths" in raw_cfg
        else ()
    )
    include_globs = (
        _validate_local_selector_list(raw_cfg["include_globs"], "include_globs")
        if "include_globs" in raw_cfg
        else ()
    )
    decision_paths = (
        _validate_local_selector_list(raw_cfg["decision_paths"], "decision_paths")
        if "decision_paths" in raw_cfg
        else ()
    )
    decision_globs = (
        _validate_local_selector_list(raw_cfg["decision_globs"], "decision_globs")
        if "decision_globs" in raw_cfg
        else ()
    )
    exclude_globs = (
        _validate_local_selector_list(raw_cfg["exclude_globs"], "exclude_globs")
        if "exclude_globs" in raw_cfg
        else ()
    )
    return LocalOverlayConfig(
        config_present=True,
        config_version=cfg_ver,
        schema_url=schema_url,
        include_paths=include_paths,
        include_globs=include_globs,
        decision_paths=decision_paths,
        decision_globs=decision_globs,
        exclude_globs=exclude_globs,
        include_topology=inc_topo,
        include_purpose=inc_purp,
    )


def canonical_local_config_bytes(cfg: LocalOverlayConfig) -> bytes:
    """Serialize normalized LocalOverlayConfig (excluding $schema) for LOCAL_STATE_ROOT hashing."""
    payload = {
        "config_version": cfg.config_version,
        "decision_globs": list(cfg.decision_globs),
        "decision_paths": list(cfg.decision_paths),
        "exclude_globs": list(cfg.exclude_globs),
        "include_globs": list(cfg.include_globs),
        "include_paths": list(cfg.include_paths),
        "include_purpose": cfg.include_purpose,
        "include_topology": cfg.include_topology,
    }
    return json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8")


def _probe_git_paths_status(
    root: Path,
    rel_paths: Sequence[str],
    preloaded_tracked: Optional[Set[str]] = None,
) -> Dict[str, str]:
    """Batch-probe Git tracking and ignore status for repo-relative paths in O(1) subprocesses."""
    # Why: Passing all paths to single `git ls-files -z` and `git check-ignore --stdin -z` calls avoids per-plugin subprocess overhead.
    unique_paths = list(dict.fromkeys(rel_paths))
    if not unique_paths or not _has_own_git_marker(root):
        return {}
    tracked: Set[str] = set()
    if preloaded_tracked is not None:
        tracked = set(preloaded_tracked)
    else:
        try:
            ls_proc = subprocess.run(
                [_GIT_EXECUTABLE, "-C", str(root), "ls-files", "-z", "--"] + unique_paths,
                capture_output=True,
                timeout=5,
                check=False,
            )
        except (OSError, subprocess.SubprocessError):
            return {rel: "GIT_UNAVAILABLE" for rel in unique_paths}
        if ls_proc.returncode != 0:
            return {rel: "GIT_UNAVAILABLE" for rel in unique_paths}
        if ls_proc.stdout:
            for tok in ls_proc.stdout.decode("utf-8", errors="replace").split("\0"):
                norm_tok = tok.replace("\\", "/").lstrip("/")
                if norm_tok:
                    tracked.add(norm_tok)
    statuses: Dict[str, str] = {}
    untracked: List[str] = []
    for rel in unique_paths:
        if rel in tracked:
            statuses[rel] = "TRACKED"
        else:
            untracked.append(rel)
    if not untracked:
        return statuses
    try:
        ign_proc = subprocess.run(
            [_GIT_EXECUTABLE, "-C", str(root), "check-ignore", "--stdin", "-z"],
            input=("\0".join(untracked) + "\0").encode("utf-8"),
            capture_output=True,
            timeout=5,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        for rel in untracked:
            statuses[rel] = "GIT_UNAVAILABLE"
        return statuses
    if ign_proc.returncode not in (0, 1):
        for rel in untracked:
            statuses[rel] = "GIT_UNAVAILABLE"
        return statuses
    ignored: Set[str] = set()
    if ign_proc.returncode == 0 and ign_proc.stdout:
        for tok in ign_proc.stdout.decode("utf-8", errors="replace").split("\0"):
            norm_tok = tok.replace("\\", "/").lstrip("/")
            if norm_tok:
                ignored.add(norm_tok)
    for rel in untracked:
        statuses[rel] = "GITIGNORED" if rel in ignored else "UNTRACKED"
    return statuses


def _probe_control_plane_git_statuses(
    root: Path,
    cfg: EffectiveConfig,
    preloaded_config_tracked: Optional[bool] = None,
    preloaded_plugins_tracked: Optional[Set[str]] = None,
) -> Tuple[str, Dict[str, str]]:
    """Probe Git tracking status for .tokenme/config.json and declared .tokenme/plugins/*.py in one batch."""
    declared = [rel for rel, _ in cfg.plugin_digests]
    if not _has_own_git_marker(root) or (not cfg.config_present and not declared):
        return "ABSENT", {}
    if (preloaded_config_tracked is None) == (preloaded_plugins_tracked is None):
        probe_paths: List[str] = []
        tracked_set: Optional[Set[str]] = (
            set(preloaded_plugins_tracked) if preloaded_plugins_tracked is not None else None
        )
        if cfg.config_present:
            probe_paths.append(".tokenme/config.json")
            if tracked_set is not None and preloaded_config_tracked:
                tracked_set.add(".tokenme/config.json")
        probe_paths.extend(declared)
        statuses = _probe_git_paths_status(root, probe_paths, preloaded_tracked=tracked_set)
        cfg_status = (
            statuses.get(".tokenme/config.json", "GIT_UNAVAILABLE")
            if cfg.config_present
            else "ABSENT"
        )
        plugin_statuses = {rel: statuses.get(rel, "GIT_UNAVAILABLE") for rel in declared}
        return cfg_status, plugin_statuses
    cfg_status = probe_config_git_status(root, cfg, preloaded_tracked=preloaded_config_tracked)
    plugin_statuses = probe_declared_plugins_git_status(
        root, cfg, preloaded_tracked=preloaded_plugins_tracked
    )
    return cfg_status, plugin_statuses


def probe_config_git_status(
    root: Path,
    cfg: EffectiveConfig,
    preloaded_tracked: Optional[bool] = None,
) -> str:
    """Probe root-anchored Git tracking/ignore status for .tokenme/config.json without escaping to parent repos."""
    if not cfg.config_present or not _has_own_git_marker(root):
        return "ABSENT"
    if preloaded_tracked is True:
        return "TRACKED"
    preloaded_set: Optional[Set[str]] = set() if preloaded_tracked is False else None
    statuses = _probe_git_paths_status(
        root, [".tokenme/config.json"], preloaded_tracked=preloaded_set
    )
    return statuses.get(".tokenme/config.json", "GIT_UNAVAILABLE")


def probe_declared_plugins_git_status(
    root: Path,
    cfg: EffectiveConfig,
    preloaded_tracked: Optional[Set[str]] = None,
) -> Dict[str, str]:
    if not cfg.plugin_digests or not _has_own_git_marker(root):
        return {}
    declared = [rel for rel, _ in cfg.plugin_digests]
    return _probe_git_paths_status(root, declared, preloaded_tracked=preloaded_tracked)


def _emit_config_git_advisory(root: Path, cfg: EffectiveConfig) -> None:
    status, plugin_statuses = _probe_control_plane_git_statuses(root, cfg)
    if status == "GITIGNORED":
        print(
            "[WARN: CONFIG_GITIGNORED] .tokenme/config.json is ignored by Git; commit it or add '!.tokenme/' to .gitignore to prevent multi-machine shard drift.",
            file=sys.stderr,
        )
    elif status == "UNTRACKED":
        print(
            "[WARN: CONFIG_UNTRACKED] .tokenme/config.json is untracked by Git; stage it via 'git add .tokenme/config.json' so CI evaluates identical shard thresholds.",
            file=sys.stderr,
        )
    for rel_plug, p_status in sorted(plugin_statuses.items()):
        if p_status == "GITIGNORED":
            print(
                f"[WARN: PLUGIN_GITIGNORED] {rel_plug} is ignored by Git; commit it or add '!.tokenme/' to .gitignore so all machines run identical plugin code.",
                file=sys.stderr,
            )
        elif p_status == "UNTRACKED":
            print(
                f"[WARN: PLUGIN_UNTRACKED] {rel_plug} is untracked by Git; stage it via 'git add {rel_plug}' so CI evaluates identical plugin hashes.",
                file=sys.stderr,
            )


# --- Core Math, Token, Byte & Hash Helpers ---

def utf8_byte_len(text: str) -> int:
    return len(text.encode("utf-8"))


def estimate_tokens(text: str) -> int:
    """ADR-013 & ADR-016 HC-03: Deterministic UTF-8 byte-bounded token equivalent (k_safe = 2.8)."""
    if not text:
        return 0
    return max(1, math.ceil(utf8_byte_len(text) / BYTES_PER_TOKEN_SAFE))


def _estimate_tokens_from_bytes(byte_len: int) -> int:
    if byte_len <= 0:
        return 0
    return max(1, math.ceil(byte_len / BYTES_PER_TOKEN_SAFE))


def hop_split_token_ceiling(
    hop_depth: int, is_monolith: bool = False, cfg: Optional[EffectiveConfig] = None
) -> int:
    """ADR-012 & ADR-016 HC-04: Clamped hop-distance threshold S_trigger(d)."""
    sh = (cfg if cfg is not None else DEFAULT_EFFECTIVE_CONFIG).sharding
    if hop_depth <= 0 and is_monolith:
        return sh.monolith_max_tokens
    raw = math.floor(sh.hop0_split_tokens * (1.0 + sh.hop_relaxation_alpha * max(0, hop_depth)))
    return min(sh.shard_max_tokens_cap, raw)


def hop_split_byte_ceiling(
    hop_depth: int, is_monolith: bool = False, cfg: Optional[EffectiveConfig] = None
) -> int:
    return math.ceil(BYTES_PER_TOKEN_SAFE * hop_split_token_ceiling(hop_depth, is_monolith, cfg=cfg))


def hop_merge_token_floor(hop_depth: int, cfg: Optional[EffectiveConfig] = None) -> int:
    """ADR-013 & ADR-016 HC-04: Reverse hysteresis merge floor (35% of T_split(d))."""
    active_cfg = cfg if cfg is not None else DEFAULT_EFFECTIVE_CONFIG
    return math.floor(
        active_cfg.control_loop.hysteresis_merge_ratio
        * hop_split_token_ceiling(max(1, hop_depth), cfg=active_cfg)
    )


def canonical_bytes(path: Path) -> bytes:
    """ADR-008 Sec 2.1: Normalizes CRLF to LF and strips outer whitespace for cross-OS invariance."""
    return path.read_bytes().replace(b"\r\n", b"\n").strip()


def _compute_content_hash_8hex_from_bytes(raw_bytes: bytes) -> str:
    return hashlib.sha256(raw_bytes.replace(b"\r\n", b"\n").strip()).hexdigest()[:FILE_CONTENT_HASH_LEN]


def compute_content_hash_8hex(path: Path) -> str:
    """ADR-015 & ADR-016 HC-02: 8-hex lowercase SHA-256 of LF-normalized file content."""
    return _compute_content_hash_8hex_from_bytes(path.read_bytes())


def stream_sha256_hex(path: Path, length: int = 12) -> str:
    """ADR-009 Part C: Computes streaming SHA-256 over binary files in 64 KiB chunks."""
    h = hashlib.sha256()
    with path.open("rb") as f:
        while True:
            chunk = f.read(STREAM_CHUNK_BYTES)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()[:length]


def short_sig_hex(payload: str, length: int = STRUCT_SIG_HASH_LEN) -> str:
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:length]


GOVERNANCE_LICENSE_NAMES: Set[str] = {"license", "copying", "notice"}
GOVERNANCE_LICENSE_PREFIXES: Tuple[str, ...] = (
    "license.", "license-", "copying.", "notice.", "notice-",
)
GOVERNANCE_MD_NAMES: Set[str] = {
    "agents.md", "claude.md", "security.md", "contributing.md", "code_of_conduct.md",
}
BARREL_INIT_NAMES: Set[str] = {"__init__.py", "index.ts", "index.js", "mod.rs", "lib.rs"}
TEST_SUITE_EXTS: Set[str] = {".py", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".gs", ".go", ".rs", ".ps1"}
BUILD_CONFIG_EXTS: Set[str] = {".toml", ".yaml", ".yml", ".json", ".jsonc", ".ini", ".cfg"}
BUILD_CONFIG_NAMES: Set[str] = {"makefile", "dockerfile", "citation.cff", ".editorconfig", ".gitattributes"}
SPEC_DOC_EXTS: Set[str] = {".md", ".rst", ".adoc", ".txt"}
DATA_SCHEMA_EXTS: Set[str] = {".sql", ".proto", ".graphql"}
ORCHESTRATOR_NAMES: Set[str] = {"main.py", "cli.py", "app.py", "tokenme-sync.py", "tokenme_sync.py"}


def _is_ignore_filename(lower_name: str) -> bool:
    return lower_name.endswith("ignore")


def _is_license_filename(lower_name: str) -> bool:
    return lower_name in GOVERNANCE_LICENSE_NAMES or lower_name.startswith(GOVERNANCE_LICENSE_PREFIXES)


def _match_extension_map_archetype(rel_path: str, cfg: EffectiveConfig) -> Optional[str]:
    if not cfg.archetypes.sorted_extension_rules:
        return None
    rel_norm = rel_path.replace("\\", "/").lower()
    for sfx, target_arch in cfg.archetypes.sorted_extension_rules:
        if rel_norm.endswith(sfx):
            return target_arch
    return None


def is_skim_sidecar_filename(name: str) -> bool:
    """Return True only for exact non-empty <asset>.skim.txt compound suffixes (never bare .txt)."""
    return len(name) > len(SKIM_SIDECAR_SUFFIX) and name.lower().endswith(SKIM_SIDECAR_SUFFIX)


def is_why_sidecar_filename(name: str) -> bool:
    return len(name) > len(WHY_SIDECAR_SUFFIX) and name.lower().endswith(WHY_SIDECAR_SUFFIX)


_WHY_TABLE_HEADER_CELLS: Tuple[str, str, str, str] = (
    "anchor",
    "class",
    "constraint & causal rationale",
    "authority / clear_condition",
)


def parse_why_sidecar_bytes(rel_why: str, raw_bytes: bytes) -> ParsedWhySidecar:
    """Parse and validate a *.why.txt causal sidecar header and 4-column pipe table."""
    expected_target = rel_why[: -len(WHY_SIDECAR_SUFFIX)]
    try:
        text = raw_bytes.decode("utf-8", errors="strict")
    except UnicodeDecodeError:
        return ParsedWhySidecar(
            rel_why=rel_why,
            expected_target=expected_target,
            declared_target=None,
            leading_lines=[],
            rows=[],
            syntax_errors=[(1, "Invalid UTF-8 in *.why.txt sidecar.")],
            raw_bytes=raw_bytes,
        )

    norm_text = text.replace("\r\n", "\n").replace("\r", "\n")
    lines = norm_text.splitlines()
    syntax_errors: List[Tuple[int, str]] = []
    leading_lines: List[str] = []
    rows: List[WhySidecarRow] = []
    declared_target: Optional[str] = None

    idx = 0
    n_lines = len(lines)
    while idx < n_lines and not lines[idx].strip():
        idx += 1

    if idx >= n_lines:
        return ParsedWhySidecar(
            rel_why=rel_why,
            expected_target=expected_target,
            declared_target=None,
            leading_lines=[],
            rows=[],
            syntax_errors=[(1, "Empty *.why.txt sidecar.")],
            raw_bytes=raw_bytes,
        )

    m_hdr = _RE_WHY_HEADER.match(lines[idx].strip())
    if m_hdr is None:
        syntax_errors.append(
            (idx + 1, "Missing required '# TOKENME WHY SIDECAR | TARGET: <path>' header.")
        )
        leading_lines.append(lines[idx].strip())
    else:
        declared_target = _norm_sidecar_rel_path(m_hdr.group(1))
        leading_lines.append(f"# TOKENME WHY SIDECAR | TARGET: {declared_target}")
    idx += 1

    table_hdr_idx: Optional[int] = None
    while idx < n_lines:
        stripped = lines[idx].strip()
        if not stripped or stripped.startswith("#"):
            leading_lines.append(lines[idx])
            idx += 1
            continue
        if stripped.startswith("|") and stripped.endswith("|"):
            table_hdr_idx = idx
            break
        syntax_errors.append((idx + 1, "Unexpected non-comment line before why-sidecar table header."))
        idx += 1

    if table_hdr_idx is None:
        syntax_errors.append((max(1, n_lines), "Missing 4-column why-sidecar Markdown table header."))
        return ParsedWhySidecar(
            rel_why=rel_why,
            expected_target=expected_target,
            declared_target=declared_target,
            leading_lines=leading_lines,
            rows=[],
            syntax_errors=syntax_errors,
            raw_bytes=raw_bytes,
        )

    hdr_cells = [c.strip() for c in lines[table_hdr_idx].strip()[1:-1].split("|")]
    if len(hdr_cells) != 4 or tuple(c.lower() for c in hdr_cells) != _WHY_TABLE_HEADER_CELLS:
        syntax_errors.append(
            (
                table_hdr_idx + 1,
                "Invalid why-sidecar table header; expected '| Anchor | Class | Constraint & Causal Rationale | Authority / Clear_Condition |'.",
            )
        )

    sep_idx = table_hdr_idx + 1
    if sep_idx >= n_lines:
        syntax_errors.append((table_hdr_idx + 1, "Missing why-sidecar table alignment separator row."))
        return ParsedWhySidecar(
            rel_why=rel_why,
            expected_target=expected_target,
            declared_target=declared_target,
            leading_lines=leading_lines,
            rows=[],
            syntax_errors=syntax_errors,
            raw_bytes=raw_bytes,
        )

    sep_stripped = lines[sep_idx].strip()
    sep_cells = (
        [c.strip() for c in sep_stripped[1:-1].split("|")]
        if sep_stripped.startswith("|") and sep_stripped.endswith("|")
        else []
    )
    if len(sep_cells) != 4 or not all(_RE_PIPE_SEP_CELL.match(c) for c in sep_cells):
        syntax_errors.append((sep_idx + 1, "Invalid 4-column why-sidecar table alignment separator."))

    for row_idx in range(sep_idx + 1, n_lines):
        line_no = row_idx + 1
        stripped = lines[row_idx].strip()
        if not stripped:
            continue
        if not (stripped.startswith("|") and stripped.endswith("|")):
            syntax_errors.append((line_no, "Expected pipe-delimited 4-column why-sidecar table row."))
            continue
        cells = [c.strip() for c in stripped[1:-1].split("|")]
        if len(cells) != 4:
            syntax_errors.append((line_no, f"Why-sidecar row must have exactly 4 cells (found {len(cells)})."))
            continue

        col1, col2, col3, col4 = cells
        m_anc = _RE_WHY_ANCHOR_CELL.match(col1)
        if m_anc is None:
            syntax_errors.append((line_no, f"Invalid anchor cell syntax: `{col1}`."))
            continue
        g1 = m_anc.group(1)
        g2 = m_anc.group(2)
        anchor = (g1 if g1 is not None else (g2 or "")).strip()
        g3 = m_anc.group(3)
        recorded_sig = g3.lower() if g3 is not None else None
        if not anchor or anchor.startswith("[#sig:"):
            syntax_errors.append((line_no, f"Missing anchor identifier in Column 1: `{col1}`."))
            continue

        if len(col2) >= 2 and col2.startswith("`") and col2.endswith("`"):
            cls_name = col2[1:-1].strip()
        else:
            cls_name = col2
        if cls_name not in WHY_CLASSES:
            syntax_errors.append(
                (line_no, f"Invalid why class `{cls_name}`; expected one of INVARIANT, TOMBSTONE, TRANSIENT.")
            )
            continue

        if not col3 or any(tok in col3 for tok in UNFILLED_ROLE_PLACEHOLDERS):
            syntax_errors.append((line_no, "Column 3 rationale must be non-empty and hydrated."))
            continue

        if not col4 or any(tok in col4 for tok in UNFILLED_ROLE_PLACEHOLDERS):
            syntax_errors.append((line_no, "Column 4 authority / clear condition must be non-empty and hydrated."))
            continue

        is_human_locked = bool(_RE_WHY_HUMAN_LOCKED.search(col4))
        m_chk = _RE_WHY_CHECK.search(col4)
        watch_prefix: Optional[str] = None
        watch_file: Optional[str] = None
        watch_anchor: Optional[str] = None
        check_sig: Optional[str] = None
        watch_span: Optional[Tuple[int, int]] = None
        if m_chk is not None:
            watch_prefix = m_chk.group(1)
            watch_file = _norm_sidecar_rel_path(m_chk.group("file"))
            watch_anchor = m_chk.group("anchor").strip()
            raw_csig = m_chk.group("csig")
            check_sig = raw_csig.lower() if raw_csig is not None else None
            watch_span = m_chk.span()

        rows.append(
            WhySidecarRow(
                line_no=line_no,
                anchor=anchor,
                recorded_sig=recorded_sig,
                cls_name=cls_name,
                rationale=col3,
                authority_raw=col4,
                is_human_locked=is_human_locked,
                watch_prefix=watch_prefix,
                watch_file=watch_file,
                watch_anchor=watch_anchor,
                check_sig=check_sig,
                watch_span=watch_span,
            )
        )

    if not rows and not syntax_errors:
        syntax_errors.append((table_hdr_idx + 1, "Why-sidecar table must contain at least one constraint row."))

    return ParsedWhySidecar(
        rel_why=rel_why,
        expected_target=expected_target,
        declared_target=declared_target,
        leading_lines=leading_lines,
        rows=rows,
        syntax_errors=syntax_errors,
        raw_bytes=raw_bytes,
    )


def _render_why_sidecar_text(
    parsed: ParsedWhySidecar,
    row_sigs: Sequence[Tuple[Optional[str], Optional[str]]],
) -> str:
    out_lines: List[str] = list(parsed.leading_lines)
    out_lines.append("| Anchor | Class | Constraint & Causal Rationale | Authority / Clear_Condition |")
    out_lines.append("| :--- | :--- | :--- | :--- |")
    for row, (sig, csig) in zip(parsed.rows, row_sigs):
        col1_out = f"`{row.anchor}` `[#sig:{sig}]`" if sig is not None else f"`{row.anchor}`"
        col2_out = f"`{row.cls_name}`"
        col3_out = row.rationale
        if row.watch_span is not None and row.watch_prefix is not None:
            start_i, end_i = row.watch_span
            replacement = (
                f"{row.watch_prefix} `[#check_sig:{csig}]`"
                if csig is not None
                else row.watch_prefix
            )
            col4_out = row.authority_raw[:start_i] + replacement + row.authority_raw[end_i:]
        else:
            col4_out = row.authority_raw
        out_lines.append(f"| {col1_out} | {col2_out} | {col3_out} | {col4_out} |")
    return "\n".join(out_lines) + "\n"


def sync_why_sidecars(
    root: Path,
    discovered_why_sidecars: Sequence[Path],
    records: Sequence[FileRecord],
    workspace_sig_map: Dict[str, Dict[str, str]],
    valid_targets: Optional[Set[str]] = None,
) -> Tuple[Dict[Path, str], Dict[str, bytes]]:
    """Stamp unstamped [#sig] / [#check_sig] locks on valid *.why.txt sidecars and badge parent FileRecords."""
    # Why: Never overwrite existing drifted [#sig] or [#check_sig] locks during --sync; only --ack updates drifted locks.
    rec_map = {r.rel_path: r for r in records}
    why_writes: Dict[Path, str] = {}
    why_bytes_by_rel: Dict[str, bytes] = {}
    for wp in sorted(discovered_why_sidecars, key=lambda p: p.as_posix()):
        rel_why = wp.relative_to(root).as_posix()
        try:
            raw_b = wp.read_bytes()
        except OSError:
            continue
        parsed = parse_why_sidecar_bytes(rel_why, raw_b)
        target_rec = rec_map.get(parsed.expected_target)
        if target_rec is not None:
            target_rec.has_why_sidecar = True
        target_known = target_rec is not None or (
            valid_targets is not None and parsed.expected_target in valid_targets
        )
        if (
            not parsed.syntax_errors
            and parsed.declared_target == parsed.expected_target
            and target_known
        ):
            target_sigs = workspace_sig_map.get(parsed.expected_target, {})
            row_sigs: List[Tuple[Optional[str], Optional[str]]] = []
            changed = False
            for row in parsed.rows:
                out_sig = row.recorded_sig
                if out_sig is None and row.anchor in target_sigs:
                    out_sig = target_sigs[row.anchor]
                    changed = True
                out_csig = row.check_sig
                if (
                    row.watch_file is not None
                    and row.watch_anchor is not None
                    and out_csig is None
                ):
                    watch_sigs = workspace_sig_map.get(row.watch_file, {})
                    if row.watch_anchor in watch_sigs:
                        out_csig = watch_sigs[row.watch_anchor]
                        changed = True
                row_sigs.append((out_sig, out_csig))
            if changed:
                rendered = _render_why_sidecar_text(parsed, row_sigs)
                why_writes[wp] = rendered
                raw_b = rendered.encode("utf-8")
        why_bytes_by_rel[rel_why] = raw_b
    return why_writes, why_bytes_by_rel


def _load_why_sidecars_readonly(
    root: Path,
    discovered_why_sidecars: Sequence[Path],
    records: Sequence[FileRecord],
) -> Dict[str, bytes]:
    rec_map = {r.rel_path: r for r in records}
    why_bytes_by_rel: Dict[str, bytes] = {}
    for wp in sorted(discovered_why_sidecars, key=lambda p: p.as_posix()):
        rel_why = wp.relative_to(root).as_posix()
        try:
            raw_b = wp.read_bytes()
        except OSError:
            continue
        expected_target = rel_why[: -len(WHY_SIDECAR_SUFFIX)]
        target_rec = rec_map.get(expected_target)
        if target_rec is not None:
            target_rec.has_why_sidecar = True
        why_bytes_by_rel[rel_why] = raw_b
    return why_bytes_by_rel


def _is_confined_repo_rel_posix(rel_path: str) -> bool:
    if (
        not isinstance(rel_path, str)
        or not rel_path
        or rel_path != rel_path.strip()
        or "\x00" in rel_path
        or "\\" in rel_path
        or rel_path.startswith("/")
        or _RE_DRIVE_PREFIX.match(rel_path) is not None
        or Path(rel_path).is_absolute()
    ):
        return False
    return all(seg not in ("", ".", "..") for seg in rel_path.split("/"))


def _resolve_confined_repo_file(
    root: Path,
    rel_file: str,
    root_real: Optional[Path] = None,
) -> Optional[Tuple[Path, os.stat_result]]:
    """Resolve a repo-relative POSIX file path without traversing symlinks or escaping root.

    # Why not leaf-only os.lstat(root / rel_file) or stripping '..' in _norm_sidecar_rel_path:
    # Leaf lstat traverses '..' segments, intermediate symlinks, and Windows directory junctions,
    # while stripping '..' silently rewrites external Check: ../app.py::run watches into in-repo targets.
    """
    if not _is_confined_repo_rel_posix(rel_file):
        return None
    if root_real is None:
        try:
            root_real = root.resolve()
        except (OSError, RuntimeError):
            return None
    cur = root_real
    st_seg: Optional[os.stat_result] = None
    for seg in rel_file.split("/"):
        cur = cur / seg
        try:
            st_seg = os.lstat(cur)
        except OSError:
            return None
        if stat.S_ISLNK(st_seg.st_mode):
            return None
    if st_seg is None or not stat.S_ISREG(st_seg.st_mode) or st_seg.st_size == 0:
        return None
    if os.name == "nt":
        try:
            cur_real = cur.resolve()
        except (OSError, RuntimeError):
            return None
        if cur_real == root_real:
            return None
        try:
            cur_real.relative_to(root_real)
        except ValueError:
            return None
    return cur, st_seg


def _extract_single_file_anchor_sigs(
    root: Path,
    rel_file: str,
    cfg: EffectiveConfig,
    harvested_row: Optional[HarvestedRow] = None,
    opaque_hashes_out: Optional[Dict[str, str]] = None,
    class_a_extractors: Optional[Dict[str, Callable[[str, str], object]]] = None,
    root_real: Optional[Path] = None,
    pre_resolved: Optional[Tuple[Path, os.stat_result]] = None,
) -> Optional[Dict[str, str]]:
    """Extract live structural anchor signatures for a single file referenced by *.why.txt."""
    # Why: Targeted per-file extraction avoids full-repo AST walks during --check, preserving < 2.0 ms hot-path latency.
    resolved = (
        pre_resolved
        if pre_resolved is not None
        else _resolve_confined_repo_file(root, rel_file, root_real=root_real)
    )
    if resolved is None:
        return None
    fpath, st = resolved
    ext = fpath.suffix.lower()
    if ext in OPAQUE_EXTENSIONS:
        opaque_info = inspect_opaque_candidate(fpath, rel_file, cfg=cfg)
        if opaque_info is None:
            return None
        if opaque_hashes_out is not None:
            opaque_hashes_out[rel_file] = opaque_info.source_hash
        if opaque_info.modality == "VECTOR_SVG" and opaque_info.svg_anchor_sigs is not None:
            return dict(opaque_info.svg_anchor_sigs)
        s_sig = short_sig_hex(
            f"{opaque_info.modality}:{opaque_info.dimensions}:{opaque_info.pre_scraped_meta}"
        )
        return {"*": s_sig}
    matched_hyd = _match_plugin_rule(rel_file, cfg.plugins.sidecar_hydrators)
    if matched_hyd is not None:
        try:
            src_hash = stream_sha256_hex(fpath, length=12)
        except OSError:
            return None
        if opaque_hashes_out is not None:
            opaque_hashes_out[rel_file] = src_hash
        s_sig = short_sig_hex(f"CUSTOM_PAYLOAD:{st.st_size}B:CUSTOM_PAYLOAD:{matched_hyd[0]}")
        return {"*": s_sig}
    max_size_bytes = cfg.discovery.max_file_size_kb * 1024
    if st.st_size > max_size_bytes * 2:
        return None
    read_limit = max_size_bytes * 2 + 1
    sniff_len = min(BINARY_SNIFF_BYTES, read_limit)
    try:
        with fpath.open("rb") as f_in:
            head_bytes = f_in.read(sniff_len)
            if not head_bytes or b"\x00" in head_bytes:
                return None
            if len(head_bytes) < sniff_len:
                raw_bytes = head_bytes
            else:
                rem = read_limit - len(head_bytes)
                raw_bytes = head_bytes + f_in.read(rem) if rem > 0 else head_bytes
    except OSError:
        return None
    if len(raw_bytes) > max_size_bytes * 2:
        return None
    utf8_norm_len = len(raw_bytes) - raw_bytes.count(b"\r\n")
    if utf8_norm_len > max_size_bytes:
        return None
    try:
        text = raw_bytes.decode("utf-8", errors="strict")
    except UnicodeDecodeError:
        return None
    if "\r" in text:
        text = text.replace("\r\n", "\n").replace("\r", "\n")
    lines = text.splitlines()
    if not lines:
        return None
    extractor = SYMBOL_EXTRACTORS.get(ext)
    if extractor is not None:
        try:
            if extractor is extract_python_native_symbols:
                res = extract_python_native_symbols(
                    rel_file, text, precomputed_lines=lines, cfg=cfg
                )
            else:
                res = extractor(rel_file, text)
        except SyntaxError:
            return None
        return dict(res.symbol_sigs)
    matched_cls_a = _match_plugin_rule(rel_file, cfg.plugins.symbol_extractors)
    if matched_cls_a is not None and class_a_extractors is not None:
        plug_fn = class_a_extractors.get(matched_cls_a[1])
        if plug_fn is not None:
            res_a, q_reason = _invoke_class_a_extractor(
                matched_cls_a[1], plug_fn, rel_file, text, lines, cfg
            )
            if q_reason is not None or res_a is None:
                return None
            return dict(res_a.symbol_sigs)
    arch = classify_archetype(rel_file, is_opaque=False, source_text=text, cfg=cfg)
    sigs, _ = scan_non_python_structural_sigs(
        rel_file,
        text,
        archetype=arch,
        precomputed_lines=lines,
        cfg=cfg,
    )
    if harvested_row is not None and harvested_row.ast_signature:
        clean_col4 = sanitize_table_code_cell(harvested_row.ast_signature)
        m_syms = RE_AGENT_DECLARED_SYMS.match(clean_col4)
        if m_syms is not None:
            wildcard_sig = sigs.get("*", "000000")
            for tok in m_syms.group("body_list").split(","):
                tok_clean = tok.strip()
                if tok_clean and tok_clean.lower() not in {"none", "side-effect", "side-effect-only"}:
                    sigs[tok_clean] = wildcard_sig
    return sigs


def _compute_coupled_skim_hash_from_bytes(
    payload_source_hash: str,
    primary_bytes: bytes,
    ordered_child_bytes: Sequence[bytes] = (),
    digest_len: int = FILE_CONTENT_HASH_LEN,
) -> str:
    """Compute coupled SHA-256 digest from preloaded primary and sorted child sidecar bytes."""
    # Why: Accepting already-read bytes avoids redundant disk reads during --check and --sync.
    h = hashlib.sha256(payload_source_hash.strip().lower().encode("ascii"))
    h.update(b"\n---\n")
    h.update(primary_bytes.replace(b"\r\n", b"\n").strip())
    for cb in ordered_child_bytes:
        h.update(b"\n---\n")
        h.update(cb.replace(b"\r\n", b"\n").strip())
    return h.hexdigest()[:digest_len]


def compute_coupled_skim_hash(
    payload_source_hash: str,
    primary_skim: Union[Path, bytes],
    child_skims: Sequence[Path] = (),
    digest_len: int = FILE_CONTENT_HASH_LEN,
) -> str:
    """ADR-022 Sec 2.3: Compute coupled SHA-256 digest across payload hash, primary, and child skim files."""
    primary_bytes = (
        bytes(primary_skim)
        if isinstance(primary_skim, (bytes, bytearray))
        else primary_skim.read_bytes()
    )
    ordered_child_bytes = [
        sp.read_bytes() for sp in sorted(child_skims, key=lambda p: p.name)
    ]
    return _compute_coupled_skim_hash_from_bytes(
        payload_source_hash,
        primary_bytes,
        ordered_child_bytes,
        digest_len=digest_len,
    )


def _partition_directory_skim_files(
    asset_names: Sequence[str],
    skim_names: Sequence[str],
) -> Tuple[Dict[str, str], Dict[str, List[str]], List[str]]:
    """Partition directory-local *.skim.txt files into primary, child, and orphan sets via exact/longest stem match."""
    # Why: Exact stem lookup ahead of rpartition(".") prevents spec.ch01.pdf.skim.txt from binding to spec.pdf.
    primary_by_asset: Dict[str, str] = {}
    children_by_asset: Dict[str, List[str]] = {}
    orphan_skims: List[str] = []
    asset_by_cmp: Dict[str, str] = {}
    if _CASE_FOLD_FS:
        for name in asset_names:
            key = name.lower()
            prev = asset_by_cmp.get(key)
            if prev is None or name < prev:
                asset_by_cmp[key] = name
    else:
        for name in asset_names:
            asset_by_cmp[name] = name
    sfx_len = len(SKIM_SIDECAR_SUFFIX)
    for sf_name in sorted(skim_names):
        stem = sf_name[:-sfx_len]
        stem_cmp = stem.lower() if _CASE_FOLD_FS else stem
        matched_primary = asset_by_cmp.get(stem_cmp)
        if matched_primary is not None:
            primary_by_asset[matched_primary] = sf_name
            continue
        base, sep, part_slug = stem.rpartition(".")
        if sep and _RE_SKIM_PART_SLUG.fullmatch(part_slug):
            base_cmp = base.lower() if _CASE_FOLD_FS else base
            matched_child = asset_by_cmp.get(base_cmp)
            if matched_child is not None:
                children_by_asset.setdefault(matched_child, []).append(sf_name)
                continue
        orphan_skims.append(sf_name)
    return primary_by_asset, children_by_asset, orphan_skims


def _norm_sidecar_rel_path(raw: str) -> str:
    s = raw.strip().replace("\\", "/")
    while s.startswith("./"):
        s = s[2:]
    return s.lstrip("/")


def _format_legacy_v2_error(reason: str) -> str:
    return (
        f"[V3 MIGRATION REQUIRED] Exit 2: Legacy TOKENME v2 artifact(s) detected ({reason}); "
        f"run '{_cli_cmd_hint()} --migrate-v3' to upgrade to TOKENME v3.0."
    )


def _detect_legacy_v2_artifacts(
    root: Path,
    shard_paths: Sequence[Path],
    legacy_l3_paths: Sequence[Path],
    preloaded_texts: Optional[Dict[str, str]] = None,
) -> Optional[str]:
    """Detect un-migrated v2 artifacts (*.l3.txt or anchored v2 shard headers/Col-1 span tags)."""
    # Why: Anchoring strictly to headers and Col-1 span cells avoids false positives on ADR/prose mentions of v2 tokens.
    if legacy_l3_paths:
        first_l3 = sorted(p.relative_to(root).as_posix() for p in legacy_l3_paths)[0]
        return f"legacy sidecar '{first_l3}'"
    for sp in sorted(shard_paths, key=lambda p: p.relative_to(root).as_posix()):
        rel_sh = sp.relative_to(root).as_posix()
        txt = preloaded_texts.get(rel_sh) if preloaded_texts is not None else None
        if txt is None:
            try:
                txt = sp.read_text(encoding="utf-8", errors="ignore").replace("\r\n", "\n")
            except OSError:
                continue
            if preloaded_texts is not None:
                preloaded_texts[rel_sh] = txt
        if _RE_LEGACY_V2_VERSION_HDR.search(txt):
            return f"legacy v2 version header in '{rel_sh}'"
        if _RE_LEGACY_V2_DECISIONS_PTR.search(txt):
            return f"legacy '# L2_DECISIONS_SHARD:' directive in '{rel_sh}'"
        if _RE_LEGACY_V2_SPAN_CELL.search(txt):
            return f"legacy v2 opaque span tag in '{rel_sh}'"
    return None


def classify_archetype(
    rel_path: str,
    is_opaque: bool = False,
    source_text: str = "",
    cfg: Optional[EffectiveConfig] = None,
) -> str:
    if is_opaque:
        return "OPAQUE_ASSET"
    p = Path(rel_path)
    raw_name = p.name
    if is_skim_sidecar_filename(raw_name):
        return "OPAQUE_ASSET"
    if is_why_sidecar_filename(raw_name):
        return "GOVERNANCE"
    if raw_name.startswith("TOKENME") and raw_name.endswith(".txt"):
        return "GOVERNANCE"
    active_cfg = cfg if cfg is not None else DEFAULT_EFFECTIVE_CONFIG
    mapped_arch = _match_extension_map_archetype(rel_path, active_cfg)
    if mapped_arch is not None:
        return mapped_arch
    fname = raw_name.lower()
    ext = p.suffix.lower()

    if _is_ignore_filename(fname) or _is_license_filename(fname) or fname in GOVERNANCE_MD_NAMES:
        return "GOVERNANCE"
    if fname in BARREL_INIT_NAMES:
        return "BARREL_INIT"
    rel_lower = f"/{rel_path.lower()}/"
    if any(seg in rel_lower for seg in ("/tests/", "/test/", "/__tests__/")) or (
        ext in TEST_SUITE_EXTS
        and (
            fname.startswith("test_")
            or fname.endswith(f"_test{ext}")
            or fname.endswith(f".test{ext}")
            or ".spec." in fname
            or fname.endswith(".tests.ps1")
        )
    ):
        return "TEST_SUITE"
    if (
        p.name in RUNTIME_MANIFESTS
        or ext in BUILD_CONFIG_EXTS
        or ".json." in fname
        or fname in BUILD_CONFIG_NAMES
    ):
        if "schema" in fname:
            return "DATA_SCHEMA"
        return "BUILD_CONFIG"
    if ext in SPEC_DOC_EXTS or ext.startswith(".doc"):
        return "SPEC_DOC"
    if ext in DATA_SCHEMA_EXTS or "schema" in fname or "models" in fname:
        return "DATA_SCHEMA"
    if fname in ORCHESTRATOR_NAMES or "argparse" in source_text or "if __name__" in source_text:
        return "ORCHESTRATOR"
    return "DOMAIN_CODE"


def compute_file_budget_bytes(
    archetype_name: str,
    effective_loc: int,
    cfg: Optional[EffectiveConfig] = None,
) -> Tuple[int, int, int]:
    """
    ADR-016 HC-05: Returns (T_target_tok, B_target_bytes, B_hard_bytes) for a file.
    """
    active_cfg = cfg if cfg is not None else DEFAULT_EFFECTIVE_CONFIG
    budgets = active_cfg.archetypes.budgets
    spec = budgets.get(archetype_name, budgets["DOMAIN_CODE"])
    ratio = max(1.0, effective_loc / 50.0)
    t_target = min(spec.max_tok, spec.base_tok + math.floor(spec.k_factor * math.log2(ratio)))
    b_target = math.ceil(BYTES_PER_TOKEN_SAFE * t_target)
    b_hard = math.ceil(active_cfg.control_loop.hard_byte_guardband * b_target)
    return t_target, b_target, b_hard


# --- Data Structures ---

@dataclass
class SymbolSpan:
    kind: str
    name: str
    start_line: int
    end_line: int
    arity: int = 0
    struct_sig: str = "000000"
    bound_adr: Optional[str] = None


@dataclass
class OpaqueAssetInfo:
    modality: str
    source_hash: str
    est_pages: int = 1
    dimensions: Optional[str] = None
    pre_scraped_meta: str = "NONE"
    is_cold_payload: bool = False
    sidecar_rel_path: Optional[str] = None
    child_skim_rel_paths: Tuple[str, ...] = ()
    sidecar_status: str = "UNHYDRATED_STUB"
    sidecar_leaf_hash: Optional[str] = None
    asset_class: str = "[BOOTSTRAP_REQUIRED]"
    visual_summary: str = "[BOOTSTRAP_REQUIRED]"
    pending_stub_bytes: Optional[bytes] = None
    svg_anchor_sigs: Optional[Dict[str, str]] = None

    @property
    def is_l4_demoted(self) -> bool:
        return self.is_cold_payload


@dataclass
class FileRecord:
    rel_path: str
    parent_dir: str
    subsystem: str
    byte_size: int
    line_count: int
    effective_loc: int
    tokens_est: int
    archetype: str
    b_target: int
    b_hard: int
    content_hash: str
    struct_sig: str
    ast_signature_str: str
    anchor_sigs: Dict[str, str] = field(default_factory=dict)
    is_python: bool = False
    is_opaque: bool = False
    is_atomic_monolith: bool = False
    opaque_info: Optional[OpaqueAssetInfo] = None
    symbols: List[SymbolSpan] = field(default_factory=list)
    fault_status: Optional[str] = None
    role_summary: str = "[BOOTSTRAP_REQUIRED]"
    assigned_shard: str = "TOKENME.txt"
    has_why_sidecar: bool = False


@dataclass
class WhySidecarRow:
    line_no: int
    anchor: str
    recorded_sig: Optional[str]
    cls_name: str
    rationale: str
    authority_raw: str
    is_human_locked: bool
    watch_prefix: Optional[str] = None
    watch_file: Optional[str] = None
    watch_anchor: Optional[str] = None
    check_sig: Optional[str] = None
    watch_span: Optional[Tuple[int, int]] = None


@dataclass
class ParsedWhySidecar:
    rel_why: str
    expected_target: str
    declared_target: Optional[str]
    leading_lines: List[str]
    rows: List[WhySidecarRow]
    syntax_errors: List[Tuple[int, str]]
    raw_bytes: bytes


@dataclass
class ADRRecord:
    rel_posix: str
    record_id: str
    iso_date: str
    title_slug: str
    status: str
    leaf_hash: str
    line_count: int = 1
    anchor_sigs: Dict[str, str] = field(default_factory=dict)
    canonical_status: str = "Unknown"
    lineage: str = "-"
    scraped_touchpoints: Optional[str] = None
    superseded_by: Optional[str] = None
    effective_touchpoints: str = ADR_UNFILLED_TOUCHPOINTS_STUB
    has_tier1_touchpoints: bool = False
    has_adr_drift: bool = False


@dataclass
class HarvestedADRRow:
    rel_posix: str
    hash_8hex: str
    status: str
    lineage: str
    touchpoints: str
    shard_rel_posix: str
    line_number: int
    raw_row: str


@dataclass(frozen=True)
class CompiledIgnoreSpec:
    """Immutable pre-partitioned ignore matcher preserving OS case-folding parity with fnmatch."""

    exact_names: FrozenSet[str]
    suffixes: Tuple[str, ...]
    name_regex: Optional[re.Pattern]
    path_regex: Optional[re.Pattern]
    extra_dir_names: FrozenSet[str] = frozenset()


@dataclass
class QuarantineEntry:
    rel_path: str
    reason: str


@dataclass
class HarvestedRow:
    rel_path: str
    old_line_count: int
    content_hash: str
    struct_sig: str
    role_summary: str
    shard_rel_posix: str
    line_number: int
    raw_row: str
    ast_signature: str = ""
    b_hard: Optional[int] = None
    span_tag: str = ""


@dataclass(frozen=True)
class NativeExtractionResult:
    symbol_sigs: Dict[str, str]
    unpruned_symbols: Set[str]
    column4_signature: str
    effective_loc: int
    symbols: Tuple[SymbolSpan, ...] = ()
    archetype: Optional[str] = None
    b_target: Optional[int] = None
    b_hard: Optional[int] = None


NativeExtractorFn = Callable[[str, str], NativeExtractionResult]


@dataclass
class HarvestedShardState:
    """In-memory representation of a harvested TOKENME shard's blocks, rows, and marker positions."""

    rel_shard_posix: str
    is_atomic_monolith: bool = False
    rows: Dict[str, HarvestedRow] = field(default_factory=dict)
    purpose_entries: List[Tuple[int, str]] = field(default_factory=list)
    topology_entries: List[Tuple[int, str]] = field(default_factory=list)
    bootstrap_blocks: List[Tuple[int, int, str, str]] = field(default_factory=list)
    directive_alerts: List[Tuple[int, str]] = field(default_factory=list)
    legacy_budget_lines: List[Tuple[int, str, str]] = field(default_factory=list)
    legacy_budget_any_lines: List[int] = field(default_factory=list)
    check_marker_hits: List[Tuple[int, str]] = field(default_factory=list)
    sig_drift_lines: List[int] = field(default_factory=list)
    adr_entries: Set[Tuple[str, str]] = field(default_factory=set)
    adr_rows: List[HarvestedADRRow] = field(default_factory=list)
    adr_row_map: Dict[str, HarvestedADRRow] = field(default_factory=dict)
    decisions_ptr: Optional[Tuple[int, int]] = None
    decisions_ptr_target: Optional[str] = None
    has_purpose_section: bool = False
    has_topology_section: bool = False
    has_adr_bootstrap_header: bool = False
    shard_roots: Dict[str, str] = field(default_factory=dict)
    file_rows: List[HarvestedRow] = field(default_factory=list)


@dataclass(frozen=True)
class _BlockInspectionFindings:
    invalid_ovrds: List[Tuple[str, int, str]]
    budget_overages: List[Tuple[str, str, str]]


@dataclass
class TriageItem:
    item_type: str
    target_shard: str
    line_anchor: str
    tracked_file: Optional[str] = None
    block_id: Optional[str] = None
    current_text: Optional[str] = None
    disk_hash: Optional[str] = None
    hash_delta: Optional[str] = None
    diff_metrics: Optional[str] = None
    current_row: Optional[str] = None
    git_diff_cmd: Optional[str] = None
    recommended_action: str = ""


# --- ADR-011 & ADR-016 Polymorphic Structural Hashing & 3-Stage AST Pruning ---

def _collect_subtree_calls_and_effects(node: ast.AST) -> Tuple[Set[str], Set[str]]:
    """Collect outgoing call names and side-effect markers across an AST node subtree."""
    calls: Set[str] = set()
    effects: Set[str] = set()
    for child in ast.walk(node):
        if isinstance(child, ast.Call):
            if isinstance(child.func, ast.Name):
                calls.add(child.func.id)
            elif isinstance(child.func, ast.Attribute):
                calls.add(child.func.attr)
        elif isinstance(child, ast.Global):
            effects.add(f"global:{','.join(sorted(child.names))}")
        elif isinstance(child, (ast.Yield, ast.YieldFrom)):
            effects.add("yield")
        elif isinstance(child, ast.Await):
            effects.add("await")
        elif isinstance(child, ast.Raise):
            effects.add("raise")
    return calls, effects


def _format_ast_node_structural_sig(
    node: ast.AST, calls: Set[str], effects: Set[str]
) -> str:
    """Format canonical AST node metadata, calls, and effects into a 6-hex structural digest."""
    parts: List[str] = [type(node).__name__]
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
        args = [a.arg for a in node.args.posonlyargs + node.args.args + node.args.kwonlyargs]
        if node.args.vararg:
            args.append(f"*{node.args.vararg.arg}")
        if node.args.kwarg:
            args.append(f"**{node.args.kwarg.arg}")
        parts.append(f"args=({','.join(args)})")
        if node.returns:
            try:
                parts.append(f"ret={ast.unparse(node.returns)}")
            except Exception:
                parts.append(f"ret={type(node.returns).__name__}")
        decs = []
        for d in node.decorator_list:
            try:
                decs.append(ast.unparse(d))
            except Exception:
                decs.append(type(d).__name__)
        if decs:
            parts.append(f"dec={','.join(decs)}")
    elif isinstance(node, ast.ClassDef):
        bases = []
        for b in node.bases:
            try:
                bases.append(ast.unparse(b))
            except Exception:
                bases.append(type(b).__name__)
        parts.append(f"bases=({','.join(bases)})")

    if calls:
        parts.append(f"calls={','.join(sorted(calls))}")
    if effects:
        parts.append(f"fx={','.join(sorted(effects))}")
    return short_sig_hex("|".join(parts))


def _compute_ast_node_structural_sig(node: ast.AST) -> str:
    """
    ADR-011 Sec 2.2: Computes a 6-hex structural signature over an AST node that is invariant
    to comments, docstrings, and constant literal values, capturing args, return annotations,
    decorators, outgoing call names, and state effects.
    """
    calls, effects = _collect_subtree_calls_and_effects(node)
    return _format_ast_node_structural_sig(node, calls, effects)


class PolymorphicPythonScanner(ast.NodeVisitor):
    """Extracts symbols, arities, structural signatures, and @bound ADR tags in one pass."""

    def __init__(self, source_lines: List[str]) -> None:
        self.symbols: List[SymbolSpan] = []
        self.anchor_sigs: Dict[str, str] = {}
        self._class_stack: List[str] = []
        self._acc_stack: List[Tuple[Set[str], Set[str]]] = []
        self._source_lines = source_lines

    def _find_bound_tag(self, start_line: int) -> Optional[str]:
        for idx in range(max(0, start_line - 2), min(len(self._source_lines), start_line + 4)):
            m = _RE_BOUND_ADR.search(self._source_lines[idx])
            if m:
                return m.group(1)
        return None

    def visit_ClassDef(self, node: ast.ClassDef) -> None:
        qual_name = ".".join(self._class_stack + [node.name])
        start = getattr(node, "lineno", 1)
        end = getattr(node, "end_lineno", start) or start
        span = SymbolSpan(
            kind="class",
            name=qual_name,
            start_line=start,
            end_line=end,
            arity=len(node.bases),
            struct_sig="",
            bound_adr=self._find_bound_tag(start),
        )
        self.symbols.append(span)
        class_calls: Set[str] = set()
        class_effects: Set[str] = set()
        self._acc_stack.append((class_calls, class_effects))
        self._class_stack.append(node.name)
        self.generic_visit(node)
        self._class_stack.pop()
        self._acc_stack.pop()
        sig = _format_ast_node_structural_sig(node, class_calls, class_effects)
        span.struct_sig = sig
        self.anchor_sigs[qual_name] = sig
        if self._acc_stack:
            parent_calls, parent_effects = self._acc_stack[-1]
            parent_calls.update(class_calls)
            parent_effects.update(class_effects)

    def _handle_func(self, node: ast.AST, kind: str, name: str, args_obj: ast.arguments) -> None:
        qual_name = ".".join(self._class_stack + [name])
        start = getattr(node, "lineno", 1)
        end = getattr(node, "end_lineno", start) or start
        raw_args = [a.arg for a in args_obj.posonlyargs + args_obj.args + args_obj.kwonlyargs if a.arg not in ("self", "cls")]
        arity = len(raw_args) + (1 if args_obj.vararg else 0) + (1 if args_obj.kwarg else 0)
        calls, effects = _collect_subtree_calls_and_effects(node)
        sig = _format_ast_node_structural_sig(node, calls, effects)
        self.anchor_sigs[qual_name] = sig
        self.symbols.append(
            SymbolSpan(
                kind=kind,
                name=qual_name,
                start_line=start,
                end_line=end,
                arity=arity,
                struct_sig=sig,
                bound_adr=self._find_bound_tag(start),
            )
        )
        if self._acc_stack:
            parent_calls, parent_effects = self._acc_stack[-1]
            parent_calls.update(calls)
            parent_effects.update(effects)

    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        self._handle_func(node, "def", node.name, node.args)

    def visit_AsyncFunctionDef(self, node: ast.AsyncFunctionDef) -> None:
        self._handle_func(node, "async def", node.name, node.args)

    def visit_Call(self, node: ast.Call) -> None:
        if self._acc_stack:
            if isinstance(node.func, ast.Name):
                self._acc_stack[-1][0].add(node.func.id)
            elif isinstance(node.func, ast.Attribute):
                self._acc_stack[-1][0].add(node.func.attr)
            self.generic_visit(node)

    def visit_Global(self, node: ast.Global) -> None:
        if self._acc_stack:
            self._acc_stack[-1][1].add(f"global:{','.join(sorted(node.names))}")

    def visit_Yield(self, node: ast.Yield) -> None:
        if self._acc_stack:
            self._acc_stack[-1][1].add("yield")
            self.generic_visit(node)

    def visit_YieldFrom(self, node: ast.YieldFrom) -> None:
        if self._acc_stack:
            self._acc_stack[-1][1].add("yield")
            self.generic_visit(node)

    def visit_Await(self, node: ast.Await) -> None:
        if self._acc_stack:
            self._acc_stack[-1][1].add("await")
            self.generic_visit(node)

    def visit_Raise(self, node: ast.Raise) -> None:
        if self._acc_stack:
            self._acc_stack[-1][1].add("raise")
            self.generic_visit(node)


def format_pruned_ast_column(symbols: List[SymbolSpan], b_target: int, effective_loc: int) -> str:
    """
    ADR-011 Sec 3 & ADR-016 HC-05: 3-Stage Progressive AST Pruning to fit within B_target bytes.
    """
    if not symbols:
        return "module_script (no top-level class/def)"

    def _render_stage(syms: List[SymbolSpan], fold_methods: bool) -> str:
        classes: List[SymbolSpan] = []
        top_funcs: List[SymbolSpan] = []
        methods_by_cls: Dict[str, List[SymbolSpan]] = {}
        for s in syms:
            if s.kind == "class":
                classes.append(s)
            elif "." not in s.name:
                top_funcs.append(s)
            else:
                cls_prefix = s.name.rsplit(".", 1)[0]
                methods_by_cls.setdefault(cls_prefix, []).append(s)

        parts: List[str] = []
        if classes:
            cls_strs: List[str] = []
            for c in classes:
                m_list = methods_by_cls.get(c.name, [])
                if fold_methods and len(m_list) > 4:
                    cls_strs.append(f"{c.name}[{len(m_list)}m]")
                elif m_list:
                    m_names = ",".join(
                        f".{m.name.split('.')[-1]}/{m.arity}" + (f"[{m.bound_adr}]" if m.bound_adr else "")
                        for m in m_list[:6]
                    )
                    if len(m_list) > 6:
                        m_names += ",..."
                    cls_strs.append(f"{c.name}({m_names})")
                else:
                    cls_strs.append(f"{c.name}:{c.start_line}-{c.end_line}")
            parts.append("classes=" + ", ".join(cls_strs))

        if top_funcs:
            if fold_methods and len(top_funcs) > 8:
                fn_strs = [f"{f.name}/{f.arity}" for f in top_funcs[:8]] + [f"+{len(top_funcs) - 8}_more"]
            else:
                fn_strs = [
                    f"{f.name}/{f.arity}:{f.start_line}-{f.end_line}" + (f"[{f.bound_adr}]" if f.bound_adr else "")
                    for f in top_funcs
                ]
            parts.append("defs=" + ", ".join(fn_strs))
        return " ; ".join(parts) if parts else "module_script"

    if effective_loc < 150:
        s0: Optional[str] = _render_stage(symbols, fold_methods=False)
        if utf8_byte_len(s0) <= b_target:
            return s0
    else:
        s0 = None

    pub_syms = [
        s for s in symbols
        if not (tail := s.name.rsplit(".", 1)[-1]).startswith("_") or tail in ("__init__", "__call__")
    ]
    active_syms = pub_syms or symbols
    if not (s0 is not None and len(active_syms) == len(symbols)):
        s1 = _render_stage(active_syms, fold_methods=False)
        if utf8_byte_len(s1) <= b_target:
            return s1

    s2 = _render_stage(active_syms, fold_methods=True)
    if utf8_byte_len(s2) <= b_target:
        return s2
    return s2[: max(32, b_target - 3)] + "..."


C_LIKE_COMMENT_EXTS: Set[str] = {
    ".js", ".mjs", ".cjs", ".jsx", ".ts", ".tsx", ".gs",
    ".c", ".cpp", ".cc", ".cxx", ".h", ".hpp", ".go", ".rs",
    ".java", ".cs", ".kt", ".swift", ".scala", ".css", ".scss", ".jsonc",
}
POWERSHELL_COMMENT_EXTS: Set[str] = {".ps1", ".psm1", ".psd1"}
VBA_COMMENT_EXTS: Set[str] = {".bas", ".cls", ".frm", ".vbs"}
HASH_COMMENT_EXTS: Set[str] = {
    ".sh", ".bash", ".zsh", ".yml", ".yaml", ".toml", ".ini",
    ".conf", ".cfg", ".rb", ".r", ".pl", ".py", ".pyi",
}


def _select_comment_family(rel_path: str) -> str:
    p = Path(rel_path)
    ext = p.suffix.lower()
    lower_name = p.name.lower()
    if ext in C_LIKE_COMMENT_EXTS or ".jsonc" in lower_name:
        return "C_LIKE"
    if ext in POWERSHELL_COMMENT_EXTS:
        return "POWERSHELL"
    if ext in VBA_COMMENT_EXTS:
        return "VBA"
    if ext in HASH_COMMENT_EXTS or lower_name in {"dockerfile", "makefile", "rakefile"}:
        return "HASH"
    return "GENERIC_HYBRID"


_RE_STRIP_C_LIKE = re.compile(
    r'(?P<keep>"(?:\\[\s\S]|[^"\\\n])*"?'
    r"|'(?:\\[\s\S]|[^'\\\n])*'?"
    r'|`(?:\\[\s\S]|[^`\\])*`?)'
    r"|(?P<block>/\*[\s\S]*?(?:\*/|$))"
    r"|//[^\n]*"
)
_RE_STRIP_POWERSHELL = re.compile(
    r'(?P<keep>(?<![^ \t=(\r\n])@"[\s\S]*?(?:\n"@|$)'
    r"|(?<![^ \t=(\r\n])@'[\s\S]*?(?:\n'@|$)"
    r'|"(?:`[\s\S]|[^`"])*"?'
    r"|'(?:''|[^'])*'?)"
    r"|(?P<block><#[\s\S]*?(?:#>|$))"
    r"|#[^\n]*"
)
_RE_STRIP_VBA = re.compile(
    r'(?P<keep>"(?:""|[^"])*"?)'
    r"|(?P<prefix>(?:^|[\r\n:])[ \t]*)[Rr][Ee][Mm](?:[ \t\r][^\n]*|(?=\n|$))"
    r"|'[^\n]*"
)
_RE_STRIP_HASH = re.compile(
    r'(?P<keep>"(?:\\[\s\S]|[^"\\\n])*"?'
    r"|'(?:\\[\s\S]|[^'\\\n])*'?)"
    r"|#[^\n]*"
)
_RE_STRIP_GENERIC_HYBRID = re.compile(
    r'(?P<keep>"(?:\\[\s\S]|[^"\\\n])*"?'
    r"|'(?:\\[\s\S]|[^'\\\n])*'?)"
    r"|(?P<block>/\*[\s\S]*?(?:\*/|$))"
    r"|(?://|#)[^\n]*"
)
_FAMILY_COMMENT_PATTERNS: Dict[str, re.Pattern] = {
    "C_LIKE": _RE_STRIP_C_LIKE,
    "POWERSHELL": _RE_STRIP_POWERSHELL,
    "VBA": _RE_STRIP_VBA,
    "HASH": _RE_STRIP_HASH,
    "GENERIC_HYBRID": _RE_STRIP_GENERIC_HYBRID,
}


def _replace_comment_match(m: re.Match) -> str:
    group = m.lastgroup
    if group == "keep":
        return m.group(0)
    if group == "block":
        return "\n" * m.group(0).count("\n")
    if group == "prefix":
        return m.group("prefix")
    return ""


def strip_comments_preserving_strings(text: str, rel_path: str) -> str:
    """Strip single-line and block comments while preserving string literals and line counts."""
    return _FAMILY_COMMENT_PATTERNS[_select_comment_family(rel_path)].sub(_replace_comment_match, text)


def _normalize_stripped_lines(stripped_src: str) -> Tuple[str, int]:
    norm_lines: List[str] = []
    for raw_ln in stripped_src.splitlines():
        compact = " ".join(raw_ln.split())
        if compact:
            norm_lines.append(compact)
    return "\n".join(norm_lines), len(norm_lines)


def compute_normalized_code_skeleton(text: str, rel_path: str) -> Tuple[str, int]:
    """Return whitespace-normalized comment-stripped code skeleton and effective line count."""
    return _normalize_stripped_lines(strip_comments_preserving_strings(text, rel_path))


def sanitize_table_code_cell(val: str) -> str:
    """Strip backticks, pipes, and control newlines from Column 4 table cell values."""
    cleaned = val.replace("`", "").replace("|", ";").replace("\r", " ").replace("\n", " ")
    return " ".join(cleaned.split()).strip()


def extract_python_native_symbols(
    rel_path: str,
    text: str,
    precomputed_lines: Optional[List[str]] = None,
    cfg: Optional[EffectiveConfig] = None,
) -> NativeExtractionResult:
    """Extract Python AST symbols, structural signatures, and Column 4 summary for SYMBOL_EXTRACTORS."""
    lines = precomputed_lines if precomputed_lines is not None else text.splitlines()
    tree = ast.parse(text)
    scanner = PolymorphicPythonScanner(lines)
    scanner.visit(tree)
    syms = scanner.symbols
    anchor_sigs = scanner.anchor_sigs
    eff_loc = max(1, sum(1 for ln in lines if (s := ln.lstrip()) and not s.startswith("#")))
    arch = classify_archetype(rel_path, is_opaque=False, source_text=text, cfg=cfg)
    _, b_target, b_hard = compute_file_budget_bytes(arch, eff_loc, cfg=cfg)
    wildcard_sig = short_sig_hex(
        "|".join(f"{k}:{v}" for k, v in sorted(anchor_sigs.items())) if anchor_sigs else "empty_py"
    )
    anchor_sigs["*"] = wildcard_sig
    col4 = format_pruned_ast_column(syms, b_target=b_target, effective_loc=eff_loc)
    return NativeExtractionResult(
        symbol_sigs=anchor_sigs,
        unpruned_symbols=set(anchor_sigs.keys()),
        column4_signature=col4,
        effective_loc=eff_loc,
        symbols=tuple(syms),
        archetype=arch,
        b_target=b_target,
        b_hard=b_hard,
    )


SYMBOL_EXTRACTORS: Dict[str, NativeExtractorFn] = {
    ".py": extract_python_native_symbols,
    ".pyi": extract_python_native_symbols,
}


def _match_plugin_rule(
    rel_path: str,
    rules: Tuple[Tuple[str, str], ...],
) -> Optional[Tuple[str, str]]:
    if not rules:
        return None
    rel_low = rel_path.replace("\\", "/").lower()
    for ext, rel_plugin in rules:
        if rel_low.endswith(ext):
            return ext, rel_plugin
    return None


def load_trusted_class_a_extractors(
    root: Path,
    cfg: EffectiveConfig,
) -> Dict[str, Callable[[str, str], object]]:
    if not cfg.plugins.symbol_extractors:
        return {}
    loaded: Dict[str, Callable[[str, str], object]] = {}
    unique_paths = list(dict.fromkeys(rel_plug for _, rel_plug in cfg.plugins.symbol_extractors))
    for rel_plug in unique_paths:
        plug_path = root / rel_plug
        mod_digest = hashlib.sha256(str(plug_path).encode("utf-8")).hexdigest()[:12]
        mod_name = f"_tokenme_plugin_{mod_digest}"
        spec = importlib.util.spec_from_file_location(mod_name, str(plug_path))
        if spec is None or spec.loader is None:
            raise PluginExecutionError(
                f"Failed to build import spec for Class A plugin '{rel_plug}'."
            )
        mod = importlib.util.module_from_spec(spec)
        prev_dont_write = sys.dont_write_bytecode
        sys.dont_write_bytecode = True
        try:
            spec.loader.exec_module(mod)
        except Exception as exc:
            raise PluginExecutionError(
                f"Failed to import Class A plugin '{rel_plug}': {exc}"
            ) from exc
        finally:
            sys.dont_write_bytecode = prev_dont_write
        api_ver = getattr(mod, "PLUGIN_API_VERSION", None)
        if isinstance(api_ver, bool) or not isinstance(api_ver, int) or api_ver != PLUGIN_API_VERSION:
            raise PluginExecutionError(
                f"Class A plugin '{rel_plug}' must define PLUGIN_API_VERSION = {PLUGIN_API_VERSION}."
            )
        extract_fn = getattr(mod, "extract_symbols", None)
        if not callable(extract_fn):
            raise PluginExecutionError(
                f"Class A plugin '{rel_plug}' must define callable extract_symbols(rel_path, text)."
            )
        loaded[rel_plug] = extract_fn
    return loaded


def _invoke_class_a_extractor(
    rel_plugin: str,
    extract_fn: Callable[[str, str], object],
    rel_file: str,
    text: str,
    lines: List[str],
    cfg: EffectiveConfig,
) -> Tuple[Optional[NativeExtractionResult], Optional[str]]:
    try:
        raw_out = extract_fn(rel_file, text)
    except Exception as exc:
        raise PluginExecutionError(
            f"Class A plugin '{rel_plugin}' failed on '{rel_file}': {exc}"
        ) from exc
    if not isinstance(raw_out, dict):
        raise PluginExecutionError(
            f"Class A plugin '{rel_plugin}' on '{rel_file}' must return a dict."
        )
    if "quarantine_reason" in raw_out and raw_out["quarantine_reason"] is not None:
        q_raw = raw_out["quarantine_reason"]
        if not isinstance(q_raw, str) or not q_raw.strip():
            raise PluginExecutionError(
                f"Class A plugin '{rel_plugin}' returned invalid quarantine_reason on '{rel_file}'."
            )
        q_clean = sanitize_table_code_cell(q_raw)
        if not q_clean:
            raise PluginExecutionError(
                f"Class A plugin '{rel_plugin}' returned empty quarantine_reason on '{rel_file}'."
            )
        return None, q_clean

    max_line = max(1, len(lines))
    raw_syms = raw_out.get("symbols", [])
    if not isinstance(raw_syms, list):
        raise PluginExecutionError(
            f"Class A plugin '{rel_plugin}' 'symbols' must be a list on '{rel_file}'."
        )
    spans: List[SymbolSpan] = []
    for idx, item in enumerate(raw_syms):
        if not isinstance(item, dict):
            raise PluginExecutionError(
                f"Class A plugin '{rel_plugin}' symbols[{idx}] must be a dict on '{rel_file}'."
            )
        s_name = item.get("name")
        if not isinstance(s_name, str) or not s_name.strip():
            raise PluginExecutionError(
                f"Class A plugin '{rel_plugin}' symbols[{idx}].name must be a non-empty string on '{rel_file}'."
            )
        s_name_clean = s_name.strip()
        s_kind = item.get("kind", "def")
        if not isinstance(s_kind, str) or not s_kind.strip():
            raise PluginExecutionError(
                f"Class A plugin '{rel_plugin}' symbols[{idx}].kind must be a non-empty string on '{rel_file}'."
            )
        s_kind_clean = s_kind.strip()
        s_start = item.get("start_line")
        s_end = item.get("end_line")
        if (
            isinstance(s_start, bool)
            or not isinstance(s_start, int)
            or isinstance(s_end, bool)
            or not isinstance(s_end, int)
            or not (1 <= s_start <= s_end <= max_line)
        ):
            raise PluginExecutionError(
                f"Class A plugin '{rel_plugin}' symbols[{idx}] line span ({s_start}..{s_end}) out of range 1..{max_line} on '{rel_file}'."
            )
        s_arity = item.get("arity", 0)
        if isinstance(s_arity, bool) or not isinstance(s_arity, int) or s_arity < 0:
            raise PluginExecutionError(
                f"Class A plugin '{rel_plugin}' symbols[{idx}].arity must be a non-negative integer on '{rel_file}'."
            )
        raw_sig = item.get("struct_sig")
        if raw_sig is None:
            s_sig = short_sig_hex(f"{s_kind_clean}:{s_name_clean}:{s_arity}")
        elif isinstance(raw_sig, str) and _RE_HEX6.fullmatch(raw_sig.strip()):
            s_sig = raw_sig.strip().lower()
        else:
            raise PluginExecutionError(
                f"Class A plugin '{rel_plugin}' symbols[{idx}].struct_sig must be a 6-hex string on '{rel_file}'."
            )
        raw_adr = item.get("bound_adr")
        if raw_adr is not None and not isinstance(raw_adr, str):
            raise PluginExecutionError(
                f"Class A plugin '{rel_plugin}' symbols[{idx}].bound_adr must be a string or None on '{rel_file}'."
            )
        spans.append(
            SymbolSpan(
                kind=s_kind_clean,
                name=s_name_clean,
                start_line=s_start,
                end_line=s_end,
                arity=s_arity,
                struct_sig=s_sig,
                bound_adr=raw_adr.strip() if isinstance(raw_adr, str) and raw_adr.strip() else None,
            )
        )

    sig_map: Dict[str, str] = {s.name: s.struct_sig for s in spans}
    raw_sigs = raw_out.get("symbol_sigs")
    if raw_sigs is not None:
        if not isinstance(raw_sigs, dict):
            raise PluginExecutionError(
                f"Class A plugin '{rel_plugin}' 'symbol_sigs' must be a dict on '{rel_file}'."
            )
        for k, v in raw_sigs.items():
            if not isinstance(k, str) or not k.strip():
                raise PluginExecutionError(
                    f"Class A plugin '{rel_plugin}' symbol_sigs key must be a non-empty string on '{rel_file}'."
                )
            if not isinstance(v, str) or not _RE_HEX6.fullmatch(v.strip()):
                raise PluginExecutionError(
                    f"Class A plugin '{rel_plugin}' symbol_sigs['{k}'] must be a 6-hex string on '{rel_file}'."
                )
            sig_map[k.strip()] = v.strip().lower()
    if "*" not in sig_map:
        if sig_map:
            sig_map["*"] = short_sig_hex("|".join(f"{k}:{v}" for k, v in sorted(sig_map.items())))
        else:
            sig_map["*"] = short_sig_hex(compute_normalized_code_skeleton(text, rel_file)[0])

    raw_eff_loc = raw_out.get("effective_loc")
    if raw_eff_loc is None:
        eff_loc = max(1, sum(1 for ln in lines if ln.strip()))
    elif not isinstance(raw_eff_loc, bool) and isinstance(raw_eff_loc, int) and raw_eff_loc >= 1:
        eff_loc = raw_eff_loc
    else:
        raise PluginExecutionError(
            f"Class A plugin '{rel_plugin}' 'effective_loc' must be an integer >= 1 on '{rel_file}'."
        )

    raw_arch = raw_out.get("archetype")
    if raw_arch is not None:
        if not isinstance(raw_arch, str) or raw_arch not in ARCHETYPES:
            raise PluginExecutionError(
                f"Class A plugin '{rel_plugin}' returned unknown archetype '{raw_arch}' on '{rel_file}'."
            )
    mapped_arch = _match_extension_map_archetype(rel_file, cfg)
    arch = mapped_arch or raw_arch or classify_archetype(rel_file, is_opaque=False, source_text=text, cfg=cfg)
    _, b_target, b_hard = compute_file_budget_bytes(arch, eff_loc, cfg=cfg)

    raw_col4 = raw_out.get("column4_signature")
    if raw_col4 is not None:
        if not isinstance(raw_col4, str) or not raw_col4.strip():
            raise PluginExecutionError(
                f"Class A plugin '{rel_plugin}' 'column4_signature' must be a non-empty string on '{rel_file}'."
            )
        col4 = sanitize_table_code_cell(raw_col4)
    elif spans:
        col4 = sanitize_table_code_cell(
            format_pruned_ast_column(spans, b_target=b_target, effective_loc=eff_loc)
        )
    else:
        col4 = "[AGENT_POPULATE_SYMBOLS]"

    return (
        NativeExtractionResult(
            symbol_sigs=sig_map,
            unpruned_symbols=set(sig_map.keys()),
            column4_signature=col4,
            effective_loc=eff_loc,
            symbols=tuple(spans),
            archetype=arch,
            b_target=b_target,
            b_hard=b_hard,
        ),
        None,
    )


_CLASS_B_WORKER_SCRIPT = (
    "import importlib.util, json, sys\n"
    "req = json.loads(sys.stdin.read())\n"
    "orig_stdout = sys.stdout\n"
    "sys.stdout = sys.stderr\n"
    "try:\n"
    "    spec = importlib.util.spec_from_file_location('_tokenme_hydrator', req['plugin_path'])\n"
    "    if spec is None or spec.loader is None:\n"
    "        raise RuntimeError('Failed to create module spec')\n"
    "    mod = importlib.util.module_from_spec(spec)\n"
    "    spec.loader.exec_module(mod)\n"
    "    api_ver = getattr(mod, 'PLUGIN_API_VERSION', None)\n"
    "    if isinstance(api_ver, bool) or not isinstance(api_ver, int) or api_ver != 1:\n"
    "        raise RuntimeError('PLUGIN_API_VERSION must equal 1')\n"
    "    fn = getattr(mod, 'hydrate_sidecar', None)\n"
    "    if not callable(fn):\n"
    "        raise RuntimeError('hydrate_sidecar callable not found')\n"
    "    out = fn(req['rel_path'], req['asset_path'], req['asset_meta'])\n"
    "    if not isinstance(out, dict):\n"
    "        raise RuntimeError('hydrate_sidecar must return a dict')\n"
    "    payload = json.dumps(out, ensure_ascii=True)\n"
    "finally:\n"
    "    sys.stdout = orig_stdout\n"
    "orig_stdout.write(payload)\n"
    "orig_stdout.flush()\n"
)


def _format_hydrator_bullets(val: object, field_name: str) -> Tuple[Optional[List[str]], Optional[str]]:
    if isinstance(val, str):
        items = [ln.strip() for ln in val.splitlines() if ln.strip()]
        if not items:
            return None, f"'{field_name}' cannot be empty"
        return [f"  - {it}" for it in items], None
    if isinstance(val, list):
        if not val:
            return None, f"'{field_name}' list cannot be empty"
        out: List[str] = []
        for el in val:
            if not isinstance(el, str) or not el.strip():
                return None, f"'{field_name}' elements must be non-empty strings"
            out.append(f"  - {el.strip()}")
        return out, None
    return None, f"'{field_name}' must be a string or list of strings"


def invoke_class_b_sidecar_hydrator(
    root: Path,
    rel_plugin: str,
    rec: FileRecord,
    info: OpaqueAssetInfo,
    header_lines: Sequence[str],
    cfg: EffectiveConfig,
) -> Tuple[Optional[bytes], Optional[str]]:
    """Run a trusted Class B sidecar_hydrators plugin in an isolated, timeout-bounded child Python subprocess."""
    req_obj = {
        "plugin_path": str(root / rel_plugin),
        "rel_path": rec.rel_path,
        "asset_path": str(root / rec.rel_path),
        "asset_meta": {
            "modality": info.modality,
            "source_hash": info.source_hash,
            "byte_size": rec.byte_size,
            "est_pages": info.est_pages,
            "dimensions": info.dimensions,
            "pre_scraped_meta": info.pre_scraped_meta,
        },
    }
    req_json = json.dumps(req_obj, ensure_ascii=True)
    child_env = dict(os.environ)
    # Why: Python 3.9/3.10 reject `-P` on the CLI, so enforce safe-path isolation via PYTHONSAFEPATH=1 in env.
    child_env["PYTHONDONTWRITEBYTECODE"] = "1"
    child_env["PYTHONSAFEPATH"] = "1"
    try:
        proc = subprocess.run(
            [sys.executable, "-B", "-c", _CLASS_B_WORKER_SCRIPT],
            input=req_json,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            env=child_env,
            timeout=cfg.plugins.plugin_timeout_sec,
            check=False,
        )
    except subprocess.TimeoutExpired:
        return None, f"timeout after {cfg.plugins.plugin_timeout_sec}s"
    except (OSError, subprocess.SubprocessError) as exc:
        return None, str(exc)

    if proc.returncode != 0:
        err_lines = [ln.strip() for ln in (proc.stderr or "").splitlines() if ln.strip()]
        detail = err_lines[-1] if err_lines else f"exit code {proc.returncode}"
        return None, detail

    try:
        res_obj = json.loads(proc.stdout)
    except json.JSONDecodeError as exc:
        return None, f"invalid JSON output: {exc}"
    if not isinstance(res_obj, dict):
        return None, "plugin output must be a JSON object"

    if "body_text" in res_obj and res_obj["body_text"] is not None:
        raw_body = res_obj["body_text"]
        if not isinstance(raw_body, str) or not raw_body.strip():
            return None, "'body_text' must be a non-empty string"
        body_norm = raw_body.replace("\r\n", "\n").strip()
        full_text = "\n".join(list(header_lines) + ["# STATUS: HYDRATED", "", body_norm]) + "\n"
    else:
        ext_meta = res_obj.get("extracted_metadata", info.pre_scraped_meta)
        if not isinstance(ext_meta, str) or not ext_meta.strip():
            return None, "'extracted_metadata' must be a non-empty string"
        asset_cls = res_obj.get("asset_class")
        if not isinstance(asset_cls, str) or not asset_cls.strip():
            return None, "'asset_class' must be a non-empty string"
        vis_sum = res_obj.get("visual_summary")
        if not isinstance(vis_sum, str) or not vis_sum.strip():
            return None, "'visual_summary' must be a non-empty string"
        page_map_lines, pm_err = _format_hydrator_bullets(
            res_obj.get("page_map", ["Page 1: Full asset"]), "page_map"
        )
        if pm_err is not None or page_map_lines is None:
            return None, pm_err
        key_specs_lines, ks_err = _format_hydrator_bullets(
            res_obj.get("key_specs", ["NONE"]), "key_specs"
        )
        if ks_err is not None or key_specs_lines is None:
            return None, ks_err
        body_lines = list(header_lines) + [
            "# STATUS: HYDRATED",
            "",
            "[DETERMINISTIC_PRE_SCRAPE]",
            f"Extracted_Metadata: {ext_meta.strip()}",
            "",
            "[PLUGIN_HYDRATED_SUMMARY]",
            f"Asset_Class: {asset_cls.strip()}",
            f"Visual_Or_Content_Summary: {vis_sum.strip()}",
            "Page_Map_And_TOC:",
            *page_map_lines,
            "Key_Specs_And_OCR:",
            *key_specs_lines,
        ]
        full_text = "\n".join(body_lines) + "\n"

    if "<PENDING:" in full_text or "UNHYDRATED_STUB" in full_text:
        return None, "hydrated output contains '<PENDING:' or 'UNHYDRATED_STUB' placeholder"
    return full_text.encode("utf-8"), None


def scan_non_python_structural_sigs(
    rel_path: str,
    text: str,
    archetype: Optional[str] = None,
    precomputed_skeleton: Optional[str] = None,
    precomputed_stripped: Optional[str] = None,
    precomputed_lines: Optional[List[str]] = None,
    cfg: Optional[EffectiveConfig] = None,
) -> Tuple[Dict[str, str], str]:
    arch = archetype or classify_archetype(rel_path, is_opaque=False, source_text=text, cfg=cfg)
    p = Path(rel_path)
    lower_name = p.name.lower()
    ext = p.suffix.lower()
    sigs: Dict[str, str] = {}

    if _is_ignore_filename(lower_name):
        src_lines = precomputed_lines if precomputed_lines is not None else text.splitlines()
        rule_lines = [
            ln.strip() for ln in src_lines
            if ln.strip() and not ln.lstrip().startswith("#")
        ]
        sigs["*"] = short_sig_hex("\n".join(rule_lines) if rule_lines else "EMPTY_IGNORE")
        return sigs, f"ignore_rules={len(rule_lines)}"

    if _is_license_filename(lower_name):
        src_lines = precomputed_lines if precomputed_lines is not None else text.splitlines()
        first_line = next((ln.strip().lstrip("#").strip() for ln in src_lines if ln.strip()), "Document")
        header_preview = sanitize_table_code_cell(first_line)[:40]
        full_norm = " ".join(text.split())
        sigs["*"] = short_sig_hex(full_norm if full_norm else "EMPTY_LICENSE")
        return sigs, f"license=[{header_preview}]"

    if ext in (".md", ".txt", ".rst", ".adoc") or arch in ("SPEC_DOC", "GOVERNANCE"):
        current_skel: List[str] = []
        section_skeletons: Dict[str, List[str]] = {"[ROOT]": current_skel}
        heading_order: List[str] = []
        in_fence = False
        src_lines = precomputed_lines if precomputed_lines is not None else text.splitlines()

        for raw_line in src_lines:
            stripped = raw_line.strip()
            if stripped.startswith("```") or stripped.startswith("~~~"):
                in_fence = not in_fence
                current_skel.append(stripped[:20])
                continue
            if not in_fence:
                m_h = _RE_MD_HEADING.match(stripped)
                if m_h:
                    raw_title = sanitize_table_code_cell(m_h.group(2).strip())
                    bracket_anchor = f"[{raw_title}]"
                    slug = "[" + _RE_SLUG_NON_ALNUM.sub("-", raw_title.lower()).strip("-") + "]"
                    heading_order.append(raw_title[:28])
                    current_skel = section_skeletons.setdefault(bracket_anchor, [])
                    section_skeletons.setdefault(slug, current_skel)
                    continue
                if stripped.startswith("|") or stripped.startswith("$$") or stripped.startswith("# ==="):
                    current_skel.append(stripped)
            else:
                current_skel.append(stripped)

        skel_sig_cache: Dict[int, str] = {}
        for anchor, skel in section_skeletons.items():
            if skel:
                skel_id = id(skel)
                cached = skel_sig_cache.get(skel_id)
                if cached is None:
                    cached = short_sig_hex("\n".join(skel))
                    skel_sig_cache[skel_id] = cached
                sigs[anchor] = cached
            else:
                sigs[anchor] = short_sig_hex(anchor)

        if arch == "GOVERNANCE":
            full_norm = " ".join(text.split())
            sigs["*"] = short_sig_hex(full_norm if full_norm else "EMPTY_GOV")
        else:
            sigs["*"] = short_sig_hex("|".join(f"{k}:{v}" for k, v in sorted(sigs.items())))

        summary_col = (
            "secs=" + ", ".join(heading_order[:5]) + ("..." if len(heading_order) > 5 else "")
            if heading_order
            else "doc_text"
        )
        return sigs, summary_col.strip()

    if ext in (".json", ".jsonc") or ".json." in lower_name:
        if ext == ".jsonc" or ".jsonc" in lower_name:
            json_candidate = (
                precomputed_stripped
                if precomputed_stripped is not None
                else strip_comments_preserving_strings(text, rel_path)
            )
        else:
            json_candidate = text
        try:
            obj = json.loads(json_candidate)
            if isinstance(obj, dict):
                preview_keys: List[str] = []
                for k, v in obj.items():
                    clean_k = sanitize_table_code_cell(str(k))
                    sigs[clean_k] = short_sig_hex(json.dumps(v, sort_keys=True))
                    if len(preview_keys) < 6:
                        preview_keys.append(clean_k)
                sigs["*"] = short_sig_hex("|".join(f"{k}:{v}" for k, v in sorted(sigs.items())))
                keys_preview = ", ".join(preview_keys)
                if len(obj) > 6:
                    keys_preview += "..."
                return sigs, f"json_keys=[{keys_preview}]"
            if isinstance(obj, list):
                sigs["*"] = short_sig_hex(json.dumps(obj, sort_keys=True))
                return sigs, f"json_array=[len={len(obj)}]"
        except Exception:
            if precomputed_skeleton is not None:
                norm_body = precomputed_skeleton
            elif precomputed_stripped is not None:
                norm_body = _normalize_stripped_lines(precomputed_stripped)[0]
            else:
                norm_body = compute_normalized_code_skeleton(text, rel_path)[0]
            sigs["*"] = short_sig_hex(norm_body)
            return sigs, "config_template"

    if ext in (".csv", ".tsv"):
        delim = "\t" if ext == ".tsv" else ","
        try:
            reader = csv.reader(io.StringIO(text), delimiter=delim)
            rows = list(reader)
            if rows:
                headers = [sanitize_table_code_cell(h.strip()) for h in rows[0] if h.strip()]
                for h in headers:
                    sigs[h] = short_sig_hex(h)
                for r in rows[1:]:
                    if r and r[0].strip():
                        row_id = f"@{sanitize_table_code_cell(r[0].strip())}"
                        sigs[row_id] = short_sig_hex("|".join(c.strip() for c in r))
                sigs["*"] = short_sig_hex("|".join(f"{k}:{v}" for k, v in sorted(sigs.items())))
                return sigs, f"cols=[{', '.join(headers[:5])}] ({max(0, len(rows) - 1)} rows)"
        except Exception:
            pass

    norm_body = (
        precomputed_skeleton
        if precomputed_skeleton is not None
        else compute_normalized_code_skeleton(text, rel_path)[0]
    )
    sigs["*"] = short_sig_hex(norm_body)
    return sigs, "[AGENT_POPULATE_SYMBOLS]"


# --- ADR-009 & ADR-010 Opaque & Vector Inspection Pipeline ---

def _split_xml_qname(qname: str) -> Tuple[str, str]:
    if qname.startswith("{") and "}" in qname:
        idx = qname.find("}")
        return qname[1:idx], qname[idx + 1 :]
    return "", qname


_SVG_WS_SPLIT_COMPLEMENT_RE = re.compile(r"[^\s\x1c-\x1f]+")


def _svg_whitespace_norm_sig(raw_svg: str) -> str:
    """Compute a 6-hex whitespace-normalized SHA-256 signature for fallback SVG hashing."""
    # Why: Streaming regex token matches above 64 KiB keeps auxiliary memory O(1) while matching " ".join(raw_svg.split()).
    if len(raw_svg) <= STREAM_CHUNK_BYTES:
        return short_sig_hex(" ".join(raw_svg.split()))
    h = hashlib.sha256()
    first = True
    for m in _SVG_WS_SPLIT_COMPLEMENT_RE.finditer(raw_svg):
        if not first:
            h.update(b" ")
        h.update(m.group(0).encode("utf-8"))
        first = False
    return h.hexdigest()[:STRUCT_SIG_HASH_LEN]


def _scrape_svg_fallback_meta(svg_prefix: str) -> str:
    """Extract up to 2 <title> and 4 <text> snippets from the first 64 KiB SVG prefix."""
    sample = svg_prefix[:STREAM_CHUNK_BYTES]
    raw_items: List[str] = []
    t_count = 0
    for m in _RE_SVG_TITLE.finditer(sample):
        raw_items.append(m.group(1))
        t_count += 1
        if t_count >= 2:
            break
    x_count = 0
    for m in _RE_SVG_TEXT.finditer(sample):
        raw_items.append(m.group(1))
        x_count += 1
        if x_count >= 4:
            break
    cleaned_fb: List[str] = []
    for item in raw_items:
        c = " ".join(_RE_SVG_TAG.sub(" ", item).split())
        if c:
            cleaned_fb.append(c[:60])
    return " ; ".join(cleaned_fb) if cleaned_fb else "SVG_PATHS_ONLY"


def _collect_svg_elem_text(root_elem: ET.Element) -> str:
    """Collect normalized inner text for an SVG element using an explicit iterative stack."""
    # Why not elem.itertext(): stdlib ElementTree.itertext() recurses via yield from and raises RecursionError on >=1000 nested <tspan> nodes.
    if not isinstance(root_elem.tag, str) and root_elem.tag is not None:
        return ""
    chunks: List[str] = []
    if root_elem.text:
        chunks.append(root_elem.text)
    stack: List[Tuple[ET.Element, int, bool]] = [(root_elem, 0, False)]
    while stack:
        cur_node, idx, include_tail = stack[-1]
        if idx < len(cur_node):
            child = cur_node[idx]
            stack[-1] = (cur_node, idx + 1, include_tail)
            if not isinstance(child.tag, str) and child.tag is not None:
                if child.tail:
                    chunks.append(child.tail)
                continue
            if child.text:
                chunks.append(child.text)
            stack.append((child, 0, True))
        else:
            stack.pop()
            if include_tail and cur_node.tail:
                chunks.append(cur_node.tail)
    return " ".join(" ".join(chunks).split())


# Why not List[object]/@dataclass/NamedTuple: List[object] widens slots to object (16 Pylance errors), while @dataclass/NamedTuple._replace() adds per-node allocation/dispatch overhead over freelist-cached fixed tuples.
_SvgStackFrame = Tuple[ET.Element, str, str, str, int, List[str], bool]


def _analyze_svg_tree(
    raw_svg: str,
    collect_meta: bool = False,
    max_xml_bytes: int = RASTER_CAD_BYTE_LIMIT,
) -> Tuple[Dict[str, str], Optional[str]]:
    """Normalize an SVG XML tree via stdlib ElementTree to extract geometry-only anchor hashes."""
    # Why: Stripping Inkscape/Sodipodi/RDF metadata and comments prevents cosmetic editor saves from tripping HUMAN_LOCKED blocks.
    is_oversize = max_xml_bytes > 0 and (
        len(raw_svg) > max_xml_bytes
        or (
            not raw_svg.isascii()
            and len(raw_svg) * 4 > max_xml_bytes
            and utf8_byte_len(raw_svg) > max_xml_bytes
        )
    )
    if is_oversize:
        return (
            {"*": _svg_whitespace_norm_sig(raw_svg)},
            _scrape_svg_fallback_meta(raw_svg) if collect_meta else None,
        )
    try:
        root_elem = ET.fromstring(raw_svg)
    except (ET.ParseError, ValueError, RecursionError):
        return (
            {"*": _svg_whitespace_norm_sig(raw_svg)},
            _scrape_svg_fallback_meta(raw_svg) if collect_meta else None,
        )

    sigs: Dict[str, str] = {}
    titles: List[str] = []
    texts: List[str] = []

    def _enter_elem(elem: ET.Element, in_text: bool) -> Optional[_SvgStackFrame]:
        if not isinstance(elem.tag, str):
            return None
        ns_uri, local_name = _split_xml_qname(elem.tag)
        ns_low = ns_uri.lower()
        local_low = local_name.lower()
        if (
            ns_low
            and ns_low != "http://www.w3.org/2000/svg"
            and any(sub in ns_low for sub in _SVG_IGNORED_NS_SUBSTRINGS)
        ):
            return None
        if local_low in _SVG_IGNORED_LOCAL_TAGS:
            if collect_meta and local_low == "title" and len(titles) < 2:
                title_txt = _collect_svg_elem_text(elem)
                if title_txt:
                    titles.append(title_txt[:60])
            return None
        is_text = local_low == "text"
        if collect_meta and is_text and not in_text and len(texts) < 4:
            text_txt = _collect_svg_elem_text(elem)
            if text_txt:
                texts.append(text_txt[:60])
        child_digests_init: List[str] = []
        return (elem, ns_uri, local_name, local_low, 0, child_digests_init, in_text or is_text)

    root_frame = _enter_elem(root_elem, False)
    root_digest: Optional[str] = None
    if root_frame is not None:
        # Why not eager reversed-child push: advancing a per-frame next_child_idx cursor preserves exact DFS pre-order for titles[:2]/texts[:4] and left-to-right post-order for child digests.
        stack: List[_SvgStackFrame] = [root_frame]
        while stack:
            elem, ns_uri, local_name, local_low, idx, child_digests, frame_in_text = stack[-1]
            if idx < len(elem):
                child = elem[idx]
                stack[-1] = (elem, ns_uri, local_name, local_low, idx + 1, child_digests, frame_in_text)
                child_frame = _enter_elem(child, frame_in_text)
                if child_frame is not None:
                    stack.append(child_frame)
                continue
            stack.pop()
            retained_attrs: List[Tuple[str, str]] = []
            for attr_qname, attr_val in elem.attrib.items():
                a_ns, a_local = _split_xml_qname(attr_qname)
                if a_ns and any(sub in a_ns.lower() for sub in _SVG_IGNORED_NS_SUBSTRINGS):
                    continue
                a_local_low = a_local.lower()
                if (
                    a_local_low in _SVG_IGNORED_LOCAL_ATTRS
                    or a_local_low == "xmlns"
                    or attr_qname.lower().startswith("xmlns:")
                ):
                    continue
                canon_attr = a_local if (not a_ns or a_ns == ns_uri) else f"{{{a_ns}}}{a_local}"
                norm_val = " ".join(attr_val.split())
                retained_attrs.append((canon_attr, norm_val))
            retained_attrs.sort()
            attrs_str = ",".join(f"{k}={v}" for k, v in retained_attrs)

            text_part = " ".join((elem.text or "").split()) if local_low in _SVG_TEXT_RENDER_TAGS else ""
            node_payload = f"{local_name}({attrs_str})[{text_part}|{','.join(child_digests)}]"
            node_digest = hashlib.sha256(node_payload.encode("utf-8")).hexdigest()

            raw_id = elem.attrib.get("id")
            if raw_id is not None:
                elem_id = raw_id.strip()
                if elem_id:
                    elem_sig = node_digest[:STRUCT_SIG_HASH_LEN]
                    sigs[elem_id] = elem_sig
                    sigs[f"#{elem_id}"] = elem_sig
            if stack:
                stack[-1][5].append(node_digest)
            else:
                root_digest = node_digest

    sigs["*"] = root_digest[:STRUCT_SIG_HASH_LEN] if root_digest is not None else short_sig_hex("")
    if not collect_meta:
        return sigs, None
    cleaned = titles + texts
    meta_str = " ; ".join(cleaned) if cleaned else "SVG_PATHS_ONLY"
    return sigs, meta_str


def compute_svg_geometry_sigs(raw_svg: str) -> Dict[str, str]:
    """Return normalized SVG geometry signatures keyed by '*' and element id / #id anchors."""
    return _analyze_svg_tree(raw_svg, collect_meta=False)[0]


def _parse_raster_dimensions_and_meta(hdr: bytes, ext: str, size: int) -> Tuple[Optional[Tuple[int, int]], str]:
    dims: Optional[Tuple[int, int]] = None
    meta_items: List[str] = []
    if ext == ".png" and size >= 24 and len(hdr) >= 24:
        if hdr[:8] == b"\x89PNG\r\n\x1a\n" and hdr[12:16] == b"IHDR":
            w, h = struct.unpack(">II", hdr[16:24])
            dims = (w, h)
        for m in _RE_PNG_TEXT.finditer(hdr):
            k = m.group(1).decode("ascii", errors="ignore").strip()
            v = m.group(2).decode("ascii", errors="ignore").strip()
            if k and v:
                meta_items.append(f"{k}={v}")
    elif ext == ".gif" and size >= 10 and len(hdr) >= 10:
        if hdr[:6] in (b"GIF87a", b"GIF89a"):
            w, h = struct.unpack("<HH", hdr[6:10])
            dims = (w, h)
    elif ext in (".jpg", ".jpeg") and size >= 4 and hdr[:2] == b"\xff\xd8":
        buf = hdr[2:]
        idx = 0
        while idx < len(buf) - 8:
            if buf[idx] != 0xFF:
                idx += 1
                continue
            marker = buf[idx + 1]
            if marker == 0xFF:
                idx += 1
                continue
            if marker in (0xC0, 0xC1, 0xC2, 0xC3):
                h, w = struct.unpack(">HH", buf[idx + 5 : idx + 9])
                dims = (w, h)
                break
            if marker in (0xD8, 0xD9) or (0xD0 <= marker <= 0xD7):
                idx += 2
                continue
            seg_len = struct.unpack(">H", buf[idx + 2 : idx + 4])[0]
            if seg_len < 2:
                break
            idx += 2 + seg_len
    return dims, ("; ".join(meta_items[:3]) if meta_items else "NONE")


def inspect_opaque_candidate(
    filepath: Path, rel_file: str, cfg: Optional[EffectiveConfig] = None
) -> Optional[OpaqueAssetInfo]:
    """Inspect an opaque raster, vector, or PDF asset and classify L3 vs. L4_DEMOTED modality."""
    ext = filepath.suffix.lower()
    if (
        ext not in OPAQUE_EXTENSIONS
        or is_skim_sidecar_filename(filepath.name)
        or is_why_sidecar_filename(filepath.name)
        or filepath.name.lower().endswith(LEGACY_L3_SIDECAR_SUFFIX)
    ):
        return None
    try:
        size = filepath.stat().st_size
    except OSError:
        return None
    disc = (cfg if cfg is not None else DEFAULT_EFFECTIVE_CONFIG).discovery
    min_raster_dim_px = disc.opaque_icon_min_px
    raster_byte_limit = int(disc.cold_raster_max_mb * 1024 * 1024)
    flat_pdf_page_limit = disc.cold_flat_pdf_max_pages
    flat_pdf_byte_limit = int(disc.cold_flat_pdf_max_mb * 1024 * 1024)
    native_pdf_page_limit = disc.cold_native_pdf_max_pages
    native_pdf_byte_limit = int(disc.cold_native_pdf_max_mb * 1024 * 1024)

    if ext in RASTER_CAD_EXTENSIONS:
        if size < MIN_RASTER_BYTES:
            return None
        prefix_limit = 65538 if ext in (".jpg", ".jpeg") else (4096 if ext in (".png", ".gif") else 0)
        try:
            with filepath.open("rb") as f:
                hdr = f.read(prefix_limit) if prefix_limit else b""
                dims, png_meta = _parse_raster_dimensions_and_meta(hdr, ext, size)
                if dims is not None:
                    w, h = dims
                    if w < min_raster_dim_px and h < min_raster_dim_px:
                        return None
                    dim_str = f"{w}x{h}px"
                else:
                    dim_str = "unknown_dim"
                h_obj = hashlib.sha256(hdr)
                while True:
                    chunk = f.read(STREAM_CHUNK_BYTES)
                    if not chunk:
                        break
                    h_obj.update(chunk)
        except OSError:
            return None
        src_hash = h_obj.hexdigest()[:12]
        demoted = size > raster_byte_limit
        return OpaqueAssetInfo(
            modality="RASTER_IMAGE",
            source_hash=src_hash,
            est_pages=1,
            dimensions=dim_str,
            pre_scraped_meta=png_meta,
            is_cold_payload=demoted,
            sidecar_rel_path=f"{rel_file}{SKIM_SIDECAR_SUFFIX}" if demoted else None,
        )

    if ext == ".svg":
        if size <= 0:
            return None
        # Why: Gate .svg reads on raster_byte_limit before ET.fromstring() to match 64 KiB raster/PDF streaming on [COLD_PAYLOAD] files.
        raw_bytes = b""
        head_chunk = b""
        h_obj = None
        try:
            with filepath.open("rb") as f:
                if size > raster_byte_limit:
                    head_chunk = f.read(STREAM_CHUNK_BYTES)
                    h_obj = hashlib.sha256(head_chunk)
                else:
                    raw_bytes = f.read(raster_byte_limit + 1)
                    if len(raw_bytes) > raster_byte_limit:
                        head_chunk = raw_bytes[:STREAM_CHUNK_BYTES]
                        h_obj = hashlib.sha256(raw_bytes)
                        raw_bytes = b""
                if h_obj is not None:
                    while True:
                        chunk = f.read(STREAM_CHUNK_BYTES)
                        if not chunk:
                            break
                        h_obj.update(chunk)
        except OSError:
            return None
        if h_obj is not None:
            src_hash = h_obj.hexdigest()[:12]
            meta_str = _scrape_svg_fallback_meta(head_chunk.decode("utf-8", errors="ignore"))
            # Why not svg_anchor_sigs=None: leaving it None falls back to static "VECTOR_SVG:vector:<meta>" hashing and blinds *.svg.why.txt "*" anchors to mutations past 64 KiB.
            return OpaqueAssetInfo(
                modality="VECTOR_SVG",
                source_hash=src_hash,
                est_pages=1,
                dimensions="vector",
                pre_scraped_meta=meta_str,
                is_cold_payload=True,
                sidecar_rel_path=f"{rel_file}{SKIM_SIDECAR_SUFFIX}",
                svg_anchor_sigs={"*": short_sig_hex(src_hash)},
            )
        raw_svg = raw_bytes.decode("utf-8", errors="ignore")
        if len(raw_bytes) < MIN_SVG_ICON_BYTES and "<text" not in raw_svg and "id=" not in raw_svg:
            return None
        svg_sigs, extracted_meta = _analyze_svg_tree(
            raw_svg, collect_meta=True, max_xml_bytes=0
        )
        meta_str = extracted_meta if extracted_meta is not None else "SVG_PATHS_ONLY"
        src_hash = hashlib.sha256(raw_bytes).hexdigest()[:12]
        return OpaqueAssetInfo(
            modality="VECTOR_SVG",
            source_hash=src_hash,
            est_pages=1,
            dimensions="vector",
            pre_scraped_meta=meta_str,
            is_cold_payload=False,
            sidecar_rel_path=None,
            svg_anchor_sigs=svg_sigs,
        )

    if ext == ".pdf":
        sample_limit = 4 * 1024 * 1024
        h_obj = hashlib.sha256()
        sample_chunks: List[bytes] = []
        sampled = 0
        try:
            with filepath.open("rb") as f:
                while True:
                    chunk = f.read(STREAM_CHUNK_BYTES)
                    if not chunk:
                        break
                    h_obj.update(chunk)
                    if sampled < sample_limit:
                        rem = sample_limit - sampled
                        part = chunk if len(chunk) <= rem else chunk[:rem]
                        sample_chunks.append(part)
                        sampled += len(part)
        except OSError:
            return None
        src_hash = h_obj.hexdigest()[:12]
        sample = b"".join(sample_chunks)
        page_count = max(1, sum(1 for _ in _RE_PDF_PAGE.finditer(sample)))
        ascii_chars = sum(len(m.group(1)) for m in _RE_PDF_ASCII.finditer(sample))
        is_flat = (ascii_chars / max(1, page_count)) < 50
        modality = "FLAT_PDF" if is_flat else "NATIVE_PDF"
        demoted = (
            (page_count > flat_pdf_page_limit or size > flat_pdf_byte_limit)
            if is_flat
            else (page_count > native_pdf_page_limit or size > native_pdf_byte_limit)
        )
        return OpaqueAssetInfo(
            modality=modality,
            source_hash=src_hash,
            est_pages=page_count,
            dimensions=f"{page_count}p",
            pre_scraped_meta=f"{modality}:{page_count}p",
            is_cold_payload=demoted,
            sidecar_rel_path=f"{rel_file}{SKIM_SIDECAR_SUFFIX}" if demoted else None,
        )
    return None


def _render_primary_skim_sidecar(
    root: Path,
    rel_asset: str,
    byte_size: int,
    info: OpaqueAssetInfo,
    cfg: EffectiveConfig,
    *,
    matched_hyd: Optional[Tuple[str, str]] = None,
    rec: Optional[FileRecord] = None,
    child_fnames: Sequence[str] = (),
    run_hydrator: bool = True,
) -> Tuple[bytes, Optional[str]]:
    """Render primary *.skim.txt sidecar bytes via Class B hydrator or canonical UNHYDRATED_STUB."""
    header_lines = [
        "# TOKENME SKIM SIDECAR",
        f"# PAYLOAD_FILE: {rel_asset}",
        f"# PAYLOAD_HASH: {info.source_hash}",
        f"# PAYLOAD_BYTES: {byte_size} | EST_PAGES: {info.est_pages} | MODALITY: {info.modality}",
    ]
    fallback_warn: Optional[str] = None
    if matched_hyd is not None and run_hydrator:
        hyd_rec = (
            rec
            if rec is not None
            else FileRecord(
                rel_asset,
                "",
                "",
                byte_size,
                info.est_pages,
                info.est_pages,
                0,
                "OPAQUE_ASSET",
                0,
                0,
                "",
                "",
                "",
                is_opaque=True,
                opaque_info=info,
            )
        )
        hydrated_bytes, fallback_err = invoke_class_b_sidecar_hydrator(
            root, matched_hyd[1], hyd_rec, info, header_lines, cfg
        )
        if hydrated_bytes is not None:
            if child_fnames:
                hyd_text = hydrated_bytes.decode("utf-8", errors="replace").replace("\r\n", "\n")
                hyd_text = _ensure_parent_skim_references_children(hyd_text, child_fnames)
                return hyd_text.encode("utf-8"), None
            return hydrated_bytes, None
        fallback_warn = (
            f"[WARN: PLUGIN_HYDRATOR_FALLBACK] Class B hydrator '{matched_hyd[1]}' "
            f"failed on '{rel_asset}' ({fallback_err}); falling back to UNHYDRATED_STUB."
        )
    page_map_lines = [
        "  - <PENDING: Map page ranges to section headers so cold payload can be queried by page slice>"
    ]
    for cf in child_fnames:
        page_map_lines.append(f"  - Sub-sidecar: {cf}")
    stub_lines = header_lines + [
        "# STATUS: UNHYDRATED_STUB",
        "",
        "[DETERMINISTIC_PRE_SCRAPE]",
        f"Extracted_Metadata: {info.pre_scraped_meta}",
        "",
        "[AGENT_HYDRATION_REQUIRED]",
        "Asset_Class: <PENDING: CAD_Render | Datasheet_Scan | Field_Photo | Manual | Receipt_Invoice | Schematic>",
        "Visual_Or_Content_Summary: <PENDING: 1-3 dense engineering sentence summary>",
        "Page_Map_And_TOC:",
        *page_map_lines,
        "Key_Specs_And_OCR:",
        "  - <PENDING: Critical extracted tables, pinouts, part numbers, or torque specs (`NONE` if non-text photo)>",
    ]
    return ("\n".join(stub_lines) + "\n").encode("utf-8"), fallback_warn


def sync_skim_sidecar_file(
    root: Path,
    rec: FileRecord,
    leaf_len: int,
    dry_run: bool,
    child_skim_paths: Sequence[Path] = (),
    cfg: Optional[EffectiveConfig] = None,
    allow_class_b_hydration: bool = False,
    advisories: Optional[List[str]] = None,
) -> None:
    """Scaffold or preserve primary *.skim.txt sidecar and bind coupled multi-stage digest onto FileRecord."""
    info = rec.opaque_info
    if not info or not info.sidecar_rel_path:
        return
    active_cfg = cfg if cfg is not None else DEFAULT_EFFECTIVE_CONFIG
    matched_hyd = (
        _match_plugin_rule(rec.rel_path, active_cfg.plugins.sidecar_hydrators)
        if (allow_class_b_hydration and info.is_cold_payload)
        else None
    )
    sidecar_path = root / info.sidecar_rel_path
    sorted_children = tuple(
        sorted(
            (p for p in child_skim_paths if p.is_file() and not p.is_symlink()),
            key=lambda p: p.name,
        )
    )
    info.child_skim_rel_paths = tuple(p.relative_to(root).as_posix() for p in sorted_children)
    primary_skim_source: Optional[Union[Path, bytes]] = None
    info.pending_stub_bytes = None
    if sidecar_path.is_file() and not sidecar_path.is_symlink():
        try:
            raw_bytes = sidecar_path.read_bytes()
            norm_bytes = raw_bytes.replace(b"\r\n", b"\n")
            existing_text = norm_bytes.decode("utf-8", errors="ignore")
            old_hash_m = _RE_PAYLOAD_HASH.search(existing_text)
            old_hash = old_hash_m.group(1).strip().lower() if old_hash_m else ""
            if old_hash == info.source_hash.lower() or not info.is_cold_payload:
                m_st = _RE_SIDECAR_STATUS.search(existing_text)
                st_val = m_st.group(1).strip().upper() if m_st else ""
                is_still_unhydrated = (st_val == "UNHYDRATED_STUB") or ("<PENDING:" in existing_text)
                if not (is_still_unhydrated and matched_hyd is not None):
                    primary_skim_source = norm_bytes
        except OSError:
            pass

    if primary_skim_source is None:
        out_bytes, fallback_warn = _render_primary_skim_sidecar(
            root,
            rec.rel_path,
            rec.byte_size,
            info,
            active_cfg,
            matched_hyd=matched_hyd,
            rec=rec,
        )
        if fallback_warn is not None and advisories is not None:
            advisories.append(fallback_warn)
        if not dry_run:
            try:
                sidecar_path.write_bytes(out_bytes)
            except OSError:
                pass
        else:
            info.pending_stub_bytes = out_bytes
        primary_skim_source = out_bytes

    coupled_digest = compute_coupled_skim_hash(
        info.source_hash,
        primary_skim_source,
        sorted_children,
        digest_len=max(FILE_CONTENT_HASH_LEN, leaf_len),
    )
    rec.content_hash = coupled_digest[:FILE_CONTENT_HASH_LEN]
    info.sidecar_leaf_hash = coupled_digest[:leaf_len]


def _flush_pending_skim_stubs(root: Path, records: Sequence[FileRecord]) -> None:
    """Write deferred in-memory *.skim.txt stubs to disk after passing the legacy v2 guard."""
    for rec in records:
        info = rec.opaque_info
        if (
            info is not None
            and info.is_cold_payload
            and info.sidecar_rel_path
            and info.pending_stub_bytes is not None
        ):
            try:
                (root / info.sidecar_rel_path).write_bytes(info.pending_stub_bytes)
            except OSError:
                pass
            info.pending_stub_bytes = None


# --- ADR-007, ADR-008, ADR-010 HC-03 & ADR-016 Decision Record Discovery ---

def resolve_decisions_dirs(
    root: Path,
    custom_dir: Optional[str] = None,
    cfg: Optional[EffectiveConfig] = None,
) -> List[Path]:
    """
    ADR-010 HC-03 & ADR-016 HC-06: Scans docs/adr/ as primary and falls back to
    docs/decisions/ only if docs/adr/ is absent (or when overridden via --adr-dir).
    """
    if custom_dir:
        p = root / custom_dir
        return [p] if p.is_dir() else []
    active_cfg = cfg if cfg is not None else DEFAULT_EFFECTIVE_CONFIG
    if active_cfg.discovery.adr_dirs_overridden:
        return [p for rel_d in active_cfg.discovery.adr_dirs if (p := root / rel_d).is_dir()]
    primary = root / "docs" / "adr"
    if primary.is_dir():
        return [primary]
    fallback = root / "docs" / "decisions"
    return [fallback] if fallback.is_dir() else []


_MD_LINEAGE_KEY_MAP: Dict[str, str] = {
    "supersedes / refines": "Ext",
    "supersedes": "Sup",
    "superseded by": "SupBy",
    "extends": "Ext",
    "refines": "Ext",
    "amends": "Ext",
    "preserves": "Pres",
    "dependencies": "Ext",
}
_YAML_LINEAGE_KEY_MAP: Dict[str, str] = {
    "supersedes": "Sup",
    "superseded-by": "SupBy",
    "superseded_by": "SupBy",
    "extends": "Ext",
    "refines": "Ext",
    "amends": "Ext",
    "dependencies": "Ext",
    "preserves": "Pres",
}
_STATUS_CANONICAL_MAP: Dict[str, str] = {
    "proposed": "Proposed",
    "draft": "Proposed",
    "pending": "Proposed",
    "accepted": "Accepted",
    "approved": "Accepted",
    "active": "Accepted",
    "implemented": "Implemented",
    "ratified": "Implemented",
    "superseded": "Superseded",
    "replaced": "Superseded",
    "obsoleted": "Superseded",
    "deprecated": "Deprecated",
    "retired": "Deprecated",
    "rejected": "Deprecated",
}
_VALID_CANONICAL_ADR_STATUSES: FrozenSet[str] = frozenset(
    {"Proposed", "Accepted", "Implemented", "Superseded", "Deprecated"}
)


def _resolve_adr_hash_len(leaf_len: int, adr_hash_len: Optional[int]) -> int:
    """Resolve the ADR digest length while keeping sidecar DEFAULT_LEAF_HASH_LEN (6) decoupled."""
    # Why: Sidecar callers pass leaf_len=6 explicitly; ADR rows default to 8 hex chars unless overridden.
    if adr_hash_len is not None:
        return adr_hash_len
    return leaf_len if leaf_len != DEFAULT_LEAF_HASH_LEN else DEFAULT_ADR_HASH_LEN


def _clean_tp_item(raw: str) -> str:
    item = raw.strip()
    while len(item) >= 2 and item[0] == item[-1] and item[0] in ("`", '"', "'"):
        item = item[1:-1].strip()
    return item.replace("|", ";").strip()


def _parse_touchpoint_inline_items(raw_val: str) -> List[str]:
    s = raw_val.strip()
    if len(s) >= 2 and s.startswith("[") and s.endswith("]"):
        s = s[1:-1].strip()
    if not s:
        return []
    out: List[str] = []
    for part in s.split(","):
        cleaned = _clean_tp_item(part)
        if cleaned:
            out.append(cleaned)
    return out


def _normalize_canonical_adr_status(raw_status: Optional[str]) -> str:
    if not raw_status:
        return "Unknown"
    cleaned = raw_status.strip().lstrip("`\"'* ")
    m = _RE_LEADING_ALPHA.match(cleaned)
    if not m:
        return "Unknown"
    return _STATUS_CANONICAL_MAP.get(m.group(1).lower(), "Unknown")


def _lineage_sort_key(tok: str) -> Tuple[int, str, str]:
    if tok and tok[-1].isalpha():
        return (int(tok[:-1]), tok[-1].upper(), tok)
    return (int(tok), "", tok)


def _extract_adr_lineage(
    record_id: str,
    canonical_status: str,
    clauses: Sequence[Tuple[str, str]],
) -> Tuple[str, Optional[str]]:
    m_self = _RE_SELF_ADR_DIGITS.match(record_id.strip())
    self_norm = (m_self.group(1).lstrip("0") or "0").upper() if m_self else None
    buckets: Dict[str, Dict[str, str]] = {b: {} for b in LINEAGE_BUCKET_ORDER}

    for default_bucket, clause_text in clauses:
        if not clause_text:
            continue
        cur = default_bucket
        for m in _RE_LINEAGE_TOKEN.finditer(clause_text):
            verb = m.group("verb")
            if verb is not None:
                v_low = " ".join(verb.lower().split())
                if v_low == "partially superseded by":
                    cur = "SupBy" if canonical_status == "Superseded" else "AmBy"
                elif v_low in ("superseded by", "replaced by"):
                    cur = "SupBy"
                elif v_low in ("amended by", "ammended by"):
                    cur = "SupBy" if canonical_status == "Superseded" else "AmBy"
                elif v_low == "supersedes":
                    cur = "Sup"
                elif v_low == "preserves":
                    cur = "Pres"
                else:
                    cur = "Ext"
                continue
            tok = m.group("id1") or m.group("id2")
            if not tok:
                continue
            norm_k = (tok.lstrip("0") or "0").upper()
            if self_norm is not None and norm_k == self_norm:
                continue
            bmap = buckets[cur]
            prev = bmap.get(norm_k)
            if prev is None or len(tok) > len(prev):
                bmap[norm_k] = tok

    ordered_buckets: Dict[str, List[str]] = {
        b: sorted(buckets[b].values(), key=_lineage_sort_key) for b in LINEAGE_BUCKET_ORDER
    }
    superseded_by = ordered_buckets["SupBy"][0] if ordered_buckets["SupBy"] else None
    lineage_parts = [f"{b}:{','.join(ordered_buckets[b])}" for b in LINEAGE_BUCKET_ORDER if ordered_buckets[b]]
    return (";".join(lineage_parts) if lineage_parts else "-"), superseded_by


def _normalize_yaml_lineage_clause(raw_items: Sequence[str]) -> str:
    tokens: List[str] = []
    for raw in raw_items:
        cleaned = _clean_tp_item(raw)
        if not cleaned:
            continue
        if _RE_BARE_ID_TOKEN.fullmatch(cleaned):
            tokens.append(f"ADR-{cleaned}")
        else:
            tokens.append(cleaned)
    return ", ".join(tokens)


def parse_adr_metadata(
    adr_path: Path, root: Path, leaf_len: int, include_sigs: bool = True
) -> ADRRecord:
    """Parse ADR metadata, leaf hash, and optional heading anchor_sigs from a single read_bytes() buffer."""
    rel_posix = adr_path.relative_to(root).as_posix()
    fname = adr_path.name
    m_3tuple = CANONICAL_3TUPLE_PATTERN.match(fname)
    if m_3tuple:
        rec_id, iso_date, title_slug = m_3tuple.group(1), m_3tuple.group(2), m_3tuple.group(3)
    else:
        m_adv = ADVISORY_ID_PATTERN.match(adr_path.stem)
        rec_id = m_adv.group(1) if m_adv else adr_path.stem
        iso_date = "N/A"
        title_slug = adr_path.stem[len(rec_id) + 1 :] if m_adv else adr_path.stem

    status_val = "Unknown"
    canonical_status = "Unknown"
    lineage = "-"
    scraped_tp: Optional[str] = None
    superseded_by: Optional[str] = None
    effective_tp = ADR_UNFILLED_TOUCHPOINTS_STUB
    has_tier1_tp = False
    line_count = 1
    anchor_sigs: Dict[str, str] = {}
    raw_bytes = b""
    try:
        raw_bytes = adr_path.read_bytes()
    except OSError:
        pass

    if not raw_bytes:
        digest = hashlib.sha256(b"").hexdigest()[:leaf_len]
        return ADRRecord(
            rel_posix=rel_posix,
            record_id=rec_id,
            iso_date=iso_date,
            title_slug=title_slug,
            status=status_val,
            leaf_hash=digest,
            line_count=line_count,
            anchor_sigs=anchor_sigs,
            canonical_status=canonical_status,
            lineage=lineage,
            scraped_touchpoints=scraped_tp,
            superseded_by=superseded_by,
            effective_touchpoints=effective_tp,
            has_tier1_touchpoints=has_tier1_tp,
            has_adr_drift=False,
        )

    text = raw_bytes.decode("utf-8", errors="ignore")
    if "\r" in text:
        text = text.replace("\r\n", "\n").replace("\r", "\n")
    lines = text.splitlines()
    line_count = max(1, len(lines))

    has_yaml = False
    yaml_end = 0
    if lines and lines[0].strip() == "---":
        for idx in range(1, min(len(lines), 60)):
            if lines[idx].strip() in ("---", "..."):
                has_yaml = True
                yaml_end = idx
                break

    md_start = yaml_end + 1 if has_yaml else 0
    first_body_heading_idx = len(lines)
    # Why: Stop preamble scraping at the first non-Status H2/H3 heading so body examples (e.g. ADR-007 H3) never strip from B_strip.
    for idx in range(md_start, len(lines)):
        if _RE_PREAMBLE_BODY_HEADING.match(lines[idx].strip()):
            first_body_heading_idx = idx
            break
    md_preamble_end = min(len(lines), 60, first_body_heading_idx)

    omitted_indices: Set[int] = set()
    yaml_status: Optional[str] = None
    yaml_tp_items: List[str] = []
    yaml_lineage_clauses: List[Tuple[str, str]] = []

    if has_yaml:
        idx = 1
        while idx < yaml_end:
            ln = lines[idx]
            m_ytp = _RE_YAML_TP_KEY.match(ln)
            if m_ytp:
                omitted_indices.add(idx)
                inline_val = m_ytp.group(1).strip()
                if inline_val:
                    yaml_tp_items.extend(_parse_touchpoint_inline_items(inline_val))
                    idx += 1
                    continue
                j = idx + 1
                while j < yaml_end:
                    m_li = _RE_YAML_LIST_ITEM.match(lines[j])
                    if m_li:
                        omitted_indices.add(j)
                        cleaned = _clean_tp_item(m_li.group(1))
                        if cleaned:
                            yaml_tp_items.append(cleaned)
                        j += 1
                    elif not lines[j].strip():
                        k = j + 1
                        while k < yaml_end and not lines[k].strip():
                            k += 1
                        if k < yaml_end and _RE_YAML_LIST_ITEM.match(lines[k]):
                            j += 1
                        else:
                            break
                    else:
                        break
                idx = j
                continue

            m_ykv = _RE_YAML_KV.match(ln)
            if m_ykv:
                yk = m_ykv.group(1).strip().lower()
                yv = m_ykv.group(2).strip()
                if yk == "status" and yv and yaml_status is None:
                    yaml_status = _clean_tp_item(yv)
                    idx += 1
                    continue
                if yk in _YAML_LINEAGE_KEY_MAP:
                    bkt = _YAML_LINEAGE_KEY_MAP[yk]
                    raw_l_items: List[str] = []
                    if yv:
                        if len(yv) >= 2 and yv.startswith("[") and yv.endswith("]"):
                            raw_l_items.extend(p.strip() for p in yv[1:-1].split(",") if p.strip())
                        else:
                            raw_l_items.append(yv)
                        idx += 1
                    else:
                        j = idx + 1
                        while j < yaml_end:
                            m_li = _RE_YAML_LIST_ITEM.match(lines[j])
                            if m_li:
                                raw_l_items.append(m_li.group(1).strip())
                                j += 1
                            elif not lines[j].strip():
                                k = j + 1
                                while k < yaml_end and not lines[k].strip():
                                    k += 1
                                if k < yaml_end and _RE_YAML_LIST_ITEM.match(lines[k]):
                                    j += 1
                                else:
                                    break
                            else:
                                break
                        idx = j
                    clause_s = _normalize_yaml_lineage_clause(raw_l_items)
                    if clause_s:
                        yaml_lineage_clauses.append((bkt, clause_s))
                    continue
            idx += 1

    md_status: Optional[str] = None
    md_tp_items: List[str] = []
    md_lineage_clauses: List[Tuple[str, str]] = []
    for idx in range(md_start, md_preamble_end):
        s_ln = lines[idx].strip()
        m_mtp = _RE_MD_TP_LINE.match(s_ln)
        if m_mtp:
            omitted_indices.add(idx)
            raw_tp = (m_mtp.group(1) if m_mtp.group(1) is not None else (m_mtp.group(2) or "")).strip()
            md_tp_items.extend(_parse_touchpoint_inline_items(raw_tp))
            continue
        m_meta = _RE_MD_META_BULLET.match(s_ln) or _RE_MD_META_TABLE_ROW.match(s_ln)
        if m_meta is not None:
            raw_k = m_meta.group(1).strip().lower()
            raw_v = m_meta.group(2).strip()
            norm_k = " ".join(raw_k.split())
            if norm_k == "status" and md_status is None:
                md_status = raw_v.strip().strip("`").strip()
            elif norm_k in _MD_LINEAGE_KEY_MAP:
                md_lineage_clauses.append((_MD_LINEAGE_KEY_MAP[norm_k], raw_v))

    nygard_status: Optional[str] = None
    nygard_superseded_override = False
    nygard_lines: List[str] = []
    for idx in range(md_start, min(len(lines), 80)):
        if _RE_NYGARD_STATUS_HEADING.match(lines[idx].strip()):
            for j in range(idx + 1, len(lines)):
                s_j = lines[j].strip()
                if _RE_ANY_MD_HEADING.match(s_j) or s_j in ("---", "***", "___"):
                    break
                if s_j:
                    if nygard_status is None:
                        nygard_status = s_j
                    if _RE_NYGARD_SUPERSEDED_LINE.match(s_j):
                        nygard_superseded_override = True
                    nygard_lines.append(s_j)
            break

    stripped_text = "\n".join(
        ln.rstrip(" \t") for idx, ln in enumerate(lines) if idx not in omitted_indices
    ).strip()
    digest = hashlib.sha256(stripped_text.encode("utf-8")).hexdigest()[:leaf_len]

    raw_status = md_status if md_status is not None else (yaml_status if yaml_status is not None else nygard_status)
    status_val = raw_status if raw_status else "Unknown"
    canonical_status = _normalize_canonical_adr_status(raw_status)
    if md_status is None and yaml_status is None and nygard_superseded_override:
        canonical_status = "Superseded"

    lineage_clauses: List[Tuple[str, str]] = []
    if raw_status:
        lineage_clauses.append(("SupBy" if canonical_status == "Superseded" else "AmBy", raw_status))
    lineage_clauses.extend(md_lineage_clauses)
    lineage_clauses.extend(yaml_lineage_clauses)
    if nygard_lines:
        ny_bkt = "SupBy" if nygard_superseded_override else "Ext"
        for ny_ln in nygard_lines:
            lineage_clauses.append((ny_bkt, ny_ln))
    lineage, superseded_by = _extract_adr_lineage(rec_id, canonical_status, lineage_clauses)

    final_tp_items = md_tp_items if md_tp_items else yaml_tp_items
    if final_tp_items:
        scraped_tp = ", ".join(final_tp_items)
        has_tier1_tp = True

    if canonical_status in ("Superseded", "Deprecated"):
        effective_tp = f"[INACTIVE -> ADR-{superseded_by}]" if superseded_by else "[INACTIVE]"
    elif has_tier1_tp and scraped_tp is not None:
        effective_tp = scraped_tp
    else:
        effective_tp = ADR_UNFILLED_TOUCHPOINTS_STUB

    if iso_date == "N/A":
        m_date = _RE_ADR_ISO_DATE.search(text)
        if m_date:
            iso_date = m_date.group(1)
    if include_sigs:
        anchor_sigs, _ = scan_non_python_structural_sigs(
            rel_posix, text, archetype="SPEC_DOC", precomputed_lines=lines
        )

    return ADRRecord(
        rel_posix=rel_posix,
        record_id=rec_id,
        iso_date=iso_date,
        title_slug=title_slug,
        status=status_val,
        leaf_hash=digest,
        line_count=line_count,
        anchor_sigs=anchor_sigs,
        canonical_status=canonical_status,
        lineage=lineage,
        scraped_touchpoints=scraped_tp,
        superseded_by=superseded_by,
        effective_touchpoints=effective_tp,
        has_tier1_touchpoints=has_tier1_tp,
        has_adr_drift=False,
    )


def discover_adr_records(
    root: Path,
    leaf_len: int = DEFAULT_ADR_HASH_LEN,
    custom_dir: Optional[str] = None,
    include_sigs: bool = True,
    ignore_ctx: Optional[_WorkspaceIgnoreContext] = None,
    cfg: Optional[EffectiveConfig] = None,
    excluded_rel_paths: Optional[Set[str]] = None,
) -> List[ADRRecord]:
    """Discover ADR files, enforce unique ID/leaf-hash gates, and optionally extract anchor_sigs."""
    if not (6 <= leaf_len <= 64):
        raise ValueError("leaf_len must be between 6 and 64 hex characters.")
    active_cfg = cfg if cfg is not None else DEFAULT_EFFECTIVE_CONFIG
    dirs = resolve_decisions_dirs(root, custom_dir, cfg=active_cfg)
    if not dirs:
        return []

    ctx = ignore_ctx if ignore_ctx is not None else _build_workspace_ignore_context(root, cfg=active_cfg)
    candidate_paths: List[Path] = []
    for d in dirs:
        rel_d = d.relative_to(root).as_posix()
        if rel_d == ".":
            rel_d = ""
        if rel_d:
            if ctx.is_hard_excluded_rel_path(rel_d, True):
                continue
            if (ctx.git_visible_dirs is None or rel_d not in ctx.git_visible_dirs) and (
                ctx.scoped_matcher.is_path_ignored_with_ancestors(rel_d, is_dir=True)
            ):
                continue
        for p in d.iterdir():
            if p.is_file() and not p.is_symlink() and p.suffix.lower() == ".md" and p.name.lower() not in IGNORED_DECISION_FILES:
                rel_posix = p.relative_to(root).as_posix()
                if excluded_rel_paths is not None and rel_posix in excluded_rel_paths:
                    continue
                if ctx.is_file_excluded(rel_posix, p.name):
                    continue
                candidate_paths.append(p)

    return _parse_and_validate_adr_files(root, candidate_paths, leaf_len, include_sigs=include_sigs)


def _parse_and_validate_adr_files(
    root: Path,
    candidate_paths: Sequence[Path],
    leaf_len: int,
    include_sigs: bool = True,
) -> List[ADRRecord]:
    if not (6 <= leaf_len <= 64):
        raise ValueError("leaf_len must be between 6 and 64 hex characters.")
    records: List[ADRRecord] = []
    seen_hashes: Dict[str, str] = {}
    seen_ids: Dict[str, str] = {}
    for path in sorted(candidate_paths, key=lambda p: p.relative_to(root).as_posix()):
        rec = parse_adr_metadata(path, root, leaf_len, include_sigs=include_sigs)
        if rec.record_id in seen_ids:
            raise RuntimeError(
                f"Duplicate ADR record_id collision ({rec.record_id}) between "
                f"{seen_ids[rec.record_id]} and {rec.rel_posix}."
            )
        seen_ids[rec.record_id] = rec.rel_posix
        if rec.leaf_hash in seen_hashes:
            raise RuntimeError(
                f"Leaf hash collision detected ({rec.leaf_hash}) between "
                f"{seen_hashes[rec.leaf_hash]} and {rec.rel_posix}."
            )
        seen_hashes[rec.leaf_hash] = rec.rel_posix
        records.append(rec)
    return records


def discover_local_adr_records(
    root: Path,
    decision_files: Sequence[Path],
    leaf_len: int = DEFAULT_ADR_HASH_LEN,
    include_sigs: bool = True,
) -> List[ADRRecord]:
    filtered = [p for p in decision_files if p.is_file() and not p.is_symlink()]
    return _parse_and_validate_adr_files(root, filtered, leaf_len, include_sigs=include_sigs)


def serialize_plugin_digests_preimage(
    plugin_digests: Sequence[Tuple[str, str]],
) -> Optional[bytes]:
    if not plugin_digests:
        return None
    return "\n".join(f"{rel}:{sha64}" for rel, sha64 in sorted(plugin_digests)).encode("utf-8")


def serialize_why_sidecars_preimage(
    entries: Sequence[Tuple[str, bytes]],
) -> Optional[bytes]:
    """Serialize shard-owned *.why.txt payloads into a canonical sorted preimage for STATE_ROOT."""
    # Why: Returning None when empty keeps # STATE_ROOT preimages bit-for-bit identical to v3.0.0.
    if not entries:
        return None
    sorted_entries = sorted(entries, key=lambda item: item[0])
    parts: List[bytes] = []
    for rel_why, raw_b in sorted_entries:
        norm_b = raw_b.replace(b"\r\n", b"\n").strip()
        parts.append(rel_why.encode("utf-8") + b"\n" + norm_b)
    return b"\n".join(parts)


def compute_merkle_state_root_from_text(
    tokenme_text: str,
    agents_path: Optional[Path],
    root_len: int = DEFAULT_ROOT_HASH_LEN,
    agents_bytes: Optional[bytes] = None,
    config_delta_bytes: Optional[bytes] = None,
    why_sidecars_bytes: Optional[bytes] = None,
    plugin_preimage_bytes: Optional[bytes] = None,
) -> str:
    """Compute coupled Merkle STATE_ROOT over AGENTS.md (or pre-read agents_bytes) and masked TOKENME text."""
    if not (8 <= root_len <= 64):
        raise ValueError("root_len must be between 8 and 64 hex characters.")
    norm_tokenme = tokenme_text.replace("\r\n", "\n").strip()
    masked_tokenme = STATE_ROOT_PATTERN.sub(r"\g<1>MASKED_STATE_ROOT\g<3>", norm_tokenme).encode("utf-8")
    if agents_bytes is not None:
        agents_payload = agents_bytes
    else:
        agents_payload = canonical_bytes(agents_path) if (agents_path and agents_path.is_file()) else b""
    parts: List[bytes] = [agents_payload]
    if config_delta_bytes:
        parts.append(config_delta_bytes)
    if plugin_preimage_bytes:
        parts.append(plugin_preimage_bytes)
    if why_sidecars_bytes is not None:
        parts.append(why_sidecars_bytes)
    parts.append(masked_tokenme)
    combined = b"\n---\n".join(parts)
    return hashlib.sha256(combined).hexdigest()[:root_len]


def stamp_state_root_in_text(
    tokenme_text: str,
    agents_path: Optional[Path],
    root_len: int = DEFAULT_ROOT_HASH_LEN,
    config_delta_bytes: Optional[bytes] = None,
    why_sidecars_bytes: Optional[bytes] = None,
    plugin_preimage_bytes: Optional[bytes] = None,
) -> Tuple[str, str]:
    digest = compute_merkle_state_root_from_text(
        tokenme_text,
        agents_path,
        root_len=root_len,
        config_delta_bytes=config_delta_bytes,
        why_sidecars_bytes=why_sidecars_bytes,
        plugin_preimage_bytes=plugin_preimage_bytes,
    )
    stamped = STATE_ROOT_PATTERN.sub(rf"\g<1>{digest}\g<3>", tokenme_text)
    return stamped, digest


def compute_local_merkle_state_root_from_text(
    tokenme_text: str,
    root_len: int = DEFAULT_ROOT_HASH_LEN,
    local_config_bytes: Optional[bytes] = None,
    why_sidecars_bytes: Optional[bytes] = None,
) -> str:
    if not (8 <= root_len <= 64):
        raise ValueError("root_len must be between 8 and 64 hex characters.")
    norm_tokenme = tokenme_text.replace("\r\n", "\n").strip()
    masked_tokenme = LOCAL_STATE_ROOT_PATTERN.sub(
        r"\g<1>MASKED_LOCAL_STATE_ROOT\g<3>", norm_tokenme
    ).encode("utf-8")
    parts: List[bytes] = [local_config_bytes if local_config_bytes is not None else b""]
    if why_sidecars_bytes is not None:
        parts.append(why_sidecars_bytes)
    parts.append(masked_tokenme)
    combined = b"\n---\n".join(parts)
    return hashlib.sha256(combined).hexdigest()[:root_len]


def stamp_local_state_root_in_text(
    tokenme_text: str,
    root_len: int = DEFAULT_ROOT_HASH_LEN,
    local_config_bytes: Optional[bytes] = None,
    why_sidecars_bytes: Optional[bytes] = None,
) -> Tuple[str, str]:
    digest = compute_local_merkle_state_root_from_text(
        tokenme_text,
        root_len=root_len,
        local_config_bytes=local_config_bytes,
        why_sidecars_bytes=why_sidecars_bytes,
    )
    stamped = LOCAL_STATE_ROOT_PATTERN.sub(rf"\g<1>{digest}\g<3>", tokenme_text)
    return stamped, digest


# --- Repository Scanning & Polymorphic Extraction ---

def _has_own_git_marker(root: Path) -> bool:
    """Return True iff root/.git exists as a directory, regular pointer file, or symlink."""
    try:
        return os.path.lexists(root / ".git")
    except OSError:
        return False


def _is_nested_git_boundary(dir_path: Path) -> bool:
    try:
        return os.path.lexists(dir_path / ".git")
    except OSError:
        return False


def _has_nested_git_ancestor(root: Path, rel_posix: str) -> bool:
    clean = rel_posix.strip("/")
    if not clean:
        return False
    parts = [p for p in clean.split("/") if p]
    for i in range(1, len(parts) + 1):
        if _is_nested_git_boundary(root.joinpath(*parts[:i])):
            return True
    return False


def _resolve_git_common_dir(root: Path) -> Optional[Path]:
    try:
        dot_git = root / ".git"
        if not os.path.lexists(dot_git):
            return None
        if dot_git.is_dir():
            git_dir = dot_git
        elif dot_git.is_file():
            raw_text = dot_git.read_text(encoding="utf-8", errors="replace")
            first_line = next((ln.strip() for ln in raw_text.splitlines() if ln.strip()), "")
            if not first_line.lower().startswith("gitdir:"):
                return None
            target_str = first_line.split(":", 1)[1].strip()
            if not target_str:
                return None
            target = Path(target_str)
            git_dir = (target if target.is_absolute() else (root / target)).resolve()
            if not git_dir.is_dir():
                return None
        else:
            return None

        common_dir = git_dir
        commondir_ptr = git_dir / "commondir"
        if commondir_ptr.is_file():
            rel_common = next(
                (ln.strip() for ln in commondir_ptr.read_text(encoding="utf-8", errors="replace").splitlines() if ln.strip()),
                "",
            )
            if rel_common:
                c_path = Path(rel_common)
                resolved_common = (c_path if c_path.is_absolute() else (git_dir / c_path)).resolve()
                if resolved_common.is_dir():
                    common_dir = resolved_common
        return common_dir
    except OSError:
        return None


def resolve_git_info_exclude_fallback(root: Path) -> Optional[Path]:
    """Resolve <common-dir>/info/exclude in pure Python without triggering POSIX ENOTDIR."""
    try:
        common_dir = _resolve_git_common_dir(root)
        if common_dir is None:
            return None
        excl = common_dir / "info" / "exclude"
        return excl if excl.is_file() and not excl.is_symlink() else None
    except OSError:
        return None


def _resolve_git_info_exclude_write_path(root: Path) -> Optional[Path]:
    """Resolve <git-common-dir>/info/exclude via git rev-parse --git-path or pure-Python fallback."""
    if not _has_own_git_marker(root):
        return None
    try:
        proc = subprocess.run(
            [_GIT_EXECUTABLE, "-C", str(root), "rev-parse", "--git-path", "info/exclude"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=5,
            check=False,
        )
        if proc.returncode == 0 and proc.stdout and proc.stdout.strip():
            raw_p = Path(proc.stdout.strip())
            return (raw_p if raw_p.is_absolute() else (root / raw_p)).resolve()
    except (OSError, subprocess.SubprocessError):
        pass
    common_dir = _resolve_git_common_dir(root)
    return (common_dir / "info" / "exclude") if common_dir is not None else None


def _ensure_ignore_patterns_in_file(
    ignore_path: Path,
    patterns_to_add: Sequence[str],
    dry_run: bool = False,
) -> bool:
    """Idempotently append missing generic local-overlay ignore patterns in UTF-8 LF format."""
    if os.path.lexists(ignore_path) and os.path.islink(ignore_path):
        raise ConfigValidationError(f"Ignore file '{ignore_path}' cannot be a symlink.")
    if os.path.lexists(ignore_path) and not ignore_path.is_file():
        raise ConfigValidationError(f"Ignore path '{ignore_path}' is not a regular file.")
    existing_text = ""
    if ignore_path.is_file():
        try:
            raw_b = ignore_path.read_bytes()
        except OSError as exc:
            raise ConfigValidationError(f"Failed to read ignore file '{ignore_path}': {exc}") from exc
        if raw_b.startswith(b"\xef\xbb\xbf"):
            raw_b = raw_b[3:]
        existing_text = raw_b.decode("utf-8", errors="replace").replace("\r\n", "\n").replace("\r", "\n")
    active_lines = {
        ln.strip()
        for ln in existing_text.splitlines()
        if ln.strip() and not ln.strip().startswith("#")
    }
    missing: List[str] = []
    for pat in patterns_to_add:
        if pat == "/.tokenme/config.local.json":
            if "/.tokenme/config.local.json" in active_lines or ".tokenme/config.local.json" in active_lines:
                continue
        elif pat in active_lines:
            continue
        if pat not in missing:
            missing.append(pat)
    if not missing:
        return False
    if not dry_run:
        prefix = existing_text
        if prefix and not prefix.endswith("\n"):
            prefix += "\n"
        if prefix and not prefix.endswith("\n\n"):
            prefix += "\n"
        header = "# --- TOKENME Local Overlay (ADR-025) ---"
        block_lines = [] if header in existing_text else [header]
        block_lines.extend(missing)
        new_content = prefix + "\n".join(block_lines) + "\n"
        atomic_commit_outputs(
            ignore_path.parent, {ignore_path: new_content}, clean_stale_shards=False
        )
    return True


def _collect_ignore_patterns(
    ignore_paths: Sequence[Path], extra_patterns: Sequence[str] = ()
) -> List[str]:
    patterns: List[str] = []
    seen: Set[str] = set()
    for pat in (*DEFAULT_IGNORE_PATTERNS, *extra_patterns):
        clean = pat.rstrip("/")
        if clean and clean not in seen:
            seen.add(clean)
            patterns.append(clean)
    for p in ignore_paths:
        if not (p.is_file() and not p.is_symlink()):
            continue
        try:
            for raw_line in p.read_text(encoding="utf-8", errors="ignore").splitlines():
                line = raw_line.strip()
                if not line or line.startswith("#") or line.startswith("!"):
                    continue
                clean = line.rstrip("/")
                if clean and clean not in seen:
                    seen.add(clean)
                    patterns.append(clean)
        except OSError:
            pass
    return patterns


def load_ignore_patterns(root: Path, cfg: Optional[EffectiveConfig] = None) -> List[str]:
    active_cfg = cfg if cfg is not None else DEFAULT_EFFECTIVE_CONFIG
    ignore_paths: List[Path] = []
    excl_path = resolve_git_info_exclude_fallback(root)
    if excl_path is not None:
        ignore_paths.append(excl_path)
    for ignore_file in (".gitignore", ".rooignore", ".dockerignore"):
        ignore_paths.append(root / ignore_file)
    return _collect_ignore_patterns(
        ignore_paths, extra_patterns=active_cfg.discovery.extra_ignore_patterns
    )


def _translate_glob_body(pat: str, star_crosses_slash: bool) -> str:
    """Translate glob wildcards and bracket classes into regex syntax without CPython 3.10+ range stripping.

    # Why not fnmatch.translate(pat): CPython >= 3.10 fnmatch.translate() silently deletes reversed
    # sub-ranges inside non-empty [...] classes (turning 'archive_[2026-01]' into 'archive_[2021]'
    # without raising re.error), causing literal bracketed directory names to evade ignore rules;
    # collapsing consecutive '*' and scanning brackets via rfind/find avoids ReDoS backtracking.
    """
    star_tok = ".*" if star_crosses_slash else "[^/]*"
    qmark_tok = "." if star_crosses_slash else "[^/]"
    out: List[str] = []
    i = 0
    n = len(pat)
    last_close: Optional[int] = None
    while i < n:
        ch = pat[i]
        i += 1
        if ch == "*":
            while i < n and pat[i] == "*":
                i += 1
            out.append(star_tok)
        elif ch == "?":
            out.append(qmark_tok)
        elif ch == "[":
            if last_close is None:
                last_close = pat.rfind("]")
            j = i
            if j < n and pat[j] == "!":
                j += 1
            if j < n and pat[j] == "]":
                j += 1
            j = -1 if j > last_close else pat.find("]", j)
            if j < 0:
                out.append(r"\[")
            else:
                raw_inner = pat[i:j]
                if raw_inner.startswith("!"):
                    prefix, rest = "^", raw_inner[1:]
                elif raw_inner.startswith("^"):
                    prefix, rest = r"\^", raw_inner[1:]
                else:
                    prefix, rest = "", raw_inner
                escaped_rest = (
                    rest.replace("\\", r"\\")
                    .replace("[", r"\[")
                    .replace("&", r"\&")
                    .replace("~", r"\~")
                    .replace("|", r"\|")
                )
                candidate_cls = f"[{prefix}{escaped_rest}]"
                try:
                    re.compile(candidate_cls)
                except re.error:
                    out.append(re.escape(f"[{raw_inner}]"))
                else:
                    out.append(candidate_cls)
                i = j + 1
        else:
            out.append(re.escape(ch))
    return "".join(out)


def _translate_fnmatch_safe(pat: str) -> str:
    """Translate a glob pattern into a compiled-validated regex group for compile_ignore_spec."""
    body = _translate_glob_body(pat, star_crosses_slash=True)
    candidate = f"(?s:{body})\\Z"
    try:
        re.compile(candidate)
        return f"(?:{candidate})"
    except re.error:
        return f"(?:(?s:{re.escape(pat)})\\Z)"


def compile_ignore_spec(
    patterns: Sequence[str], extra_ignore_dirs: Sequence[str] = ()
) -> CompiledIgnoreSpec:
    """Partition deduplicated ignore patterns into O(1) exact sets, suffix tuples, and compiled regexes.

    # Why not fold extra_ignore_dirs into exact_names:
    # exact_names matches regular files (is_dir=False) as well as directories; storing them in
    # extra_dir_names ensures is_ignored() evaluates them strictly inside the is_dir=True guard.
    """
    exact: Set[str] = set()
    suffix_list: List[str] = []
    seen_suffixes: Set[str] = set()
    name_globs: List[str] = []
    seen_name_globs: Set[str] = set()
    path_globs: List[str] = []
    seen_path_globs: Set[str] = set()

    for raw_pat in patterns:
        pat = raw_pat.strip().rstrip("/")
        if not pat:
            continue
        if _CASE_FOLD_FS:
            pat = pat.lower()
        while pat.startswith("./"):
            pat = pat[2:]
        if not pat:
            continue
        if "/" in pat:
            if pat.startswith("/"):
                rooted = pat.lstrip("/")
                if rooted and rooted not in seen_path_globs:
                    seen_path_globs.add(rooted)
                    path_globs.append(_translate_fnmatch_safe(rooted))
            else:
                candidates = (pat,) if pat.startswith("*/") else (pat, f"*/{pat}")
                for candidate in candidates:
                    if candidate not in seen_path_globs:
                        seen_path_globs.add(candidate)
                        path_globs.append(_translate_fnmatch_safe(candidate))
        else:
            if not any(ch in _GLOB_META_CHARS for ch in pat):
                exact.add(pat)
            elif pat.startswith("*") and len(pat) > 1 and not any(ch in _GLOB_META_CHARS for ch in pat[1:]):
                sfx = pat[1:]
                if sfx not in seen_suffixes:
                    seen_suffixes.add(sfx)
                    suffix_list.append(sfx)
            else:
                if pat not in seen_name_globs:
                    seen_name_globs.add(pat)
                    name_globs.append(_translate_fnmatch_safe(pat))

    name_re = re.compile("|".join(name_globs)) if name_globs else None
    path_re = re.compile("|".join(path_globs)) if path_globs else None
    extra_dirs = frozenset(d for raw in extra_ignore_dirs for d in (raw, raw.lower()))
    return CompiledIgnoreSpec(
        exact_names=frozenset(exact),
        suffixes=tuple(suffix_list),
        name_regex=name_re,
        path_regex=path_re,
        extra_dir_names=extra_dirs,
    )


def is_ignored(
    rel_path: str,
    name: str,
    is_dir: bool,
    ignore_spec: Union[CompiledIgnoreSpec, Sequence[str]],
) -> bool:
    """Check ignore status using a CompiledIgnoreSpec or raw pattern sequence for backward compatibility."""
    name_lower = name.lower()
    if name_lower == ".git":
        return True
    spec = (
        ignore_spec
        if isinstance(ignore_spec, CompiledIgnoreSpec)
        else compile_ignore_spec(ignore_spec)
    )
    if is_dir and (
        name in DEFAULT_IGNORE_DIRS
        or name_lower in DEFAULT_IGNORE_DIRS
        or name in spec.extra_dir_names
        or name_lower in spec.extra_dir_names
        or (name.startswith(".") and name not in _ALLOWED_DOT_DIRS)
    ):
        return True
    norm_name = name_lower if _CASE_FOLD_FS else name
    if norm_name in spec.exact_names:
        return True
    if spec.suffixes and norm_name.endswith(spec.suffixes):
        return True
    if spec.name_regex is not None and spec.name_regex.match(norm_name):
        return True
    if spec.path_regex is not None:
        norm_rel = rel_path.lower() if _CASE_FOLD_FS else rel_path
        if spec.path_regex.match(norm_rel):
            return True
    return False


def _compile_hard_ignore_spec(
    root: Path, cfg: Optional[EffectiveConfig] = None
) -> CompiledIgnoreSpec:
    """Compile hard TOKENME exclusions from .rooignore and .dockerignore only.

    # Why not feed .gitignore or info/exclude into hard_spec / load_ignore_patterns:
    # _collect_ignore_patterns strips '!' negations, which would clobber re-included files.
    """
    active_cfg = cfg if cfg is not None else DEFAULT_EFFECTIVE_CONFIG
    return compile_ignore_spec(
        _collect_ignore_patterns(
            (root / ".rooignore", root / ".dockerignore"),
            extra_patterns=active_cfg.discovery.extra_ignore_patterns,
        ),
        extra_ignore_dirs=active_cfg.discovery.extra_ignore_dirs,
    )


def _is_hard_excluded_rel_path(
    root: Path,
    rel_posix: str,
    is_dir: bool,
    hard_spec: CompiledIgnoreSpec,
    dir_cache: Optional[Dict[str, bool]] = None,
) -> bool:
    clean = rel_posix.strip("/")
    if not clean:
        return True
    parts = [seg for seg in clean.split("/") if seg]
    if not parts or parts[-1].lower() == ".git":
        return True
    dir_count = len(parts) if is_dir else len(parts) - 1
    if dir_cache is not None and dir_count > 0:
        target_dir = "/".join(parts[:dir_count])
        cached_target = dir_cache.get(target_dir)
        if cached_target is not None:
            if cached_target:
                return True
            if is_dir:
                return False
            return is_ignored(clean, parts[-1], False, hard_spec)
    for i in range(1, dir_count + 1):
        dir_rel = "/".join(parts[:i])
        if dir_cache is not None:
            cached = dir_cache.get(dir_rel)
            if cached is not None:
                if cached:
                    for j in range(i + 1, dir_count + 1):
                        dir_cache["/".join(parts[:j])] = True
                    return True
                continue
        seg = parts[i - 1]
        excluded = (
            is_ignored(dir_rel, seg, True, hard_spec)
            or _is_nested_git_boundary(root.joinpath(*parts[:i]))
        )
        if dir_cache is not None:
            dir_cache[dir_rel] = excluded
        if excluded:
            if dir_cache is not None:
                for j in range(i + 1, dir_count + 1):
                    dir_cache["/".join(parts[:j])] = True
            return True
    if not is_dir and is_ignored(clean, parts[-1], False, hard_spec):
        return True
    return False


@dataclass(frozen=True)
class _ScopedIgnoreRule:
    scope_dir: str
    negated: bool
    dir_only: bool
    basename_only: bool
    regex: re.Pattern


def _translate_gitignore_segment(seg: str) -> str:
    """Translate a single .gitignore path segment without allowing '*' to cross '/'."""
    return _translate_glob_body(seg, star_crosses_slash=False)


def _compile_posix_glob_regex(pat: str, *, basename_only: bool) -> re.Pattern:
    """Compile a POSIX glob pattern into a case-aware regex shared by ignore rules and local selectors."""
    flags = re.IGNORECASE if _CASE_FOLD_FS else 0
    if not basename_only and pat == "**":
        return re.compile(r"^.*\Z", flags)
    if basename_only or "/" not in pat:
        seg_body = _translate_gitignore_segment(pat)
        try:
            return re.compile(f"^{seg_body}\\Z", flags)
        except re.error:
            return re.compile(f"^{re.escape(pat)}\\Z", flags)
    clean_pat = pat.lstrip("/")
    raw_segs = [s for s in clean_pat.split("/") if s]
    segs: List[str] = []
    for s in raw_segs:
        if s == "**" and segs and segs[-1] == "**":
            continue
        segs.append(s)
    if not segs or segs == ["**"]:
        regex_body = ".*"
    else:
        regex_parts: List[str] = []
        last_idx = len(segs) - 1
        for idx, seg in enumerate(segs):
            if seg == "**":
                if idx == 0:
                    regex_parts.append(r"(?:.+/)?")
                elif idx == last_idx:
                    regex_parts.append(r"/.+")
                else:
                    regex_parts.append(r"/(?:.+/)?")
            else:
                if idx > 0 and segs[idx - 1] != "**":
                    regex_parts.append("/")
                regex_parts.append(_translate_gitignore_segment(seg))
        regex_body = "".join(regex_parts)
    try:
        return re.compile(f"^{regex_body}\\Z", flags)
    except re.error:
        return re.compile(f"^{re.escape(clean_pat)}\\Z", flags)


def _parse_scoped_gitignore_lines(
    lines: Sequence[str], scope_dir: str
) -> List[_ScopedIgnoreRule]:
    rules: List[_ScopedIgnoreRule] = []
    for raw_line in lines:
        stripped = raw_line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        negated = stripped.startswith("!")
        if negated:
            pat = stripped[1:]
        elif stripped.startswith(r"\#") or stripped.startswith(r"\!"):
            pat = stripped[1:]
        else:
            pat = stripped
        dir_only = pat.endswith("/")
        pat = pat.rstrip("/")
        while pat.startswith("./"):
            pat = pat[2:]
        if not pat:
            continue
        if "/" not in pat:
            rules.append(
                _ScopedIgnoreRule(
                    scope_dir=scope_dir,
                    negated=negated,
                    dir_only=dir_only,
                    basename_only=True,
                    regex=_compile_posix_glob_regex(pat, basename_only=True),
                )
            )
            continue
        pat = pat.lstrip("/")
        if not pat:
            continue
        rules.append(
            _ScopedIgnoreRule(
                scope_dir=scope_dir,
                negated=negated,
                dir_only=dir_only,
                basename_only=False,
                regex=_compile_posix_glob_regex(pat, basename_only=False),
            )
        )
    return rules


def _ancestor_scopes(rel_posix: str) -> List[str]:
    parts = [p for p in rel_posix.strip("/").split("/") if p]
    scopes: List[str] = [""]
    for i in range(1, len(parts)):
        scopes.append("/".join(parts[:i]))
    return scopes


def _read_scoped_rules(path: Path, scope_dir: str) -> List[_ScopedIgnoreRule]:
    if not (path.is_file() and not path.is_symlink()):
        return []
    try:
        return _parse_scoped_gitignore_lines(
            path.read_text(encoding="utf-8", errors="ignore").splitlines(),
            scope_dir,
        )
    except OSError:
        return []


class _ScopedIgnoreMatcher:
    def __init__(self, root: Path) -> None:
        self.root = root
        self._dir_rules: Dict[str, List[_ScopedIgnoreRule]] = {}
        root_rules: List[_ScopedIgnoreRule] = []
        excl_path = resolve_git_info_exclude_fallback(root)
        if excl_path is not None:
            root_rules.extend(_read_scoped_rules(excl_path, ""))
        root_rules.extend(_read_scoped_rules(root / ".gitignore", ""))
        self._dir_rules[""] = root_rules

    def _ensure_dir_loaded(self, rel_dir: str) -> None:
        if rel_dir in self._dir_rules:
            return
        self._dir_rules[rel_dir] = _read_scoped_rules(
            self.root / rel_dir / ".gitignore", rel_dir
        )

    def is_entry_ignored(self, rel_posix: str, name: str, is_dir: bool) -> bool:
        clean = rel_posix.strip("/")
        if not clean:
            return False
        ignored = False
        for scope_dir in _ancestor_scopes(clean):
            self._ensure_dir_loaded(scope_dir)
            rules = self._dir_rules[scope_dir]
            if not rules:
                continue
            rel_in_scope = clean[len(scope_dir) + 1 :] if scope_dir else clean
            for rule in rules:
                if rule.dir_only and not is_dir:
                    continue
                target = name if rule.basename_only else rel_in_scope
                if rule.regex.match(target):
                    ignored = not rule.negated
        return ignored

    def is_path_ignored_with_ancestors(self, rel_posix: str, is_dir: bool) -> bool:
        clean = rel_posix.strip("/")
        if not clean:
            return False
        parts = [p for p in clean.split("/") if p]
        if not parts:
            return False
        for i in range(1, len(parts)):
            anc_rel = "/".join(parts[:i])
            if self.is_entry_ignored(anc_rel, parts[i - 1], is_dir=True):
                return True
        return self.is_entry_ignored(clean, parts[-1], is_dir=is_dir)


def _collect_visible_dirs(visible_files: Set[str]) -> FrozenSet[str]:
    visible_dirs_set: Set[str] = set()
    for norm in visible_files:
        parent = norm
        while "/" in parent:
            parent = parent.rsplit("/", 1)[0]
            if parent in visible_dirs_set:
                break
            visible_dirs_set.add(parent)
    return frozenset(visible_dirs_set)


def _query_git_visible_paths(
    root: Path,
) -> Optional[Tuple[FrozenSet[str], FrozenSet[str]]]:
    """Query root-anchored Git-visible files and ancestor dirs via git ls-files.

    # Why not call git -C <root> without os.path.lexists(root / '.git'):
    # Unmarked temp/nested directories would escape upward into an outer Git repo.
    """
    if not _has_own_git_marker(root):
        return None
    try:
        proc = subprocess.run(
            [_GIT_EXECUTABLE, "-C", str(root), "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
            capture_output=True,
            timeout=5,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    if proc.returncode != 0:
        return None
    raw_out = proc.stdout.decode("utf-8", errors="replace") if proc.stdout else ""
    visible_files_set: Set[str] = set()
    for entry in raw_out.split("\0"):
        if not entry:
            continue
        norm = entry.replace("\\", "/").lstrip("/")
        if norm:
            visible_files_set.add(norm)
    return frozenset(visible_files_set), _collect_visible_dirs(visible_files_set)


@dataclass(frozen=True)
class _WorkspaceIgnoreContext:
    root: Path
    hard_spec: CompiledIgnoreSpec
    scoped_matcher: _ScopedIgnoreMatcher
    git_visible_files: Optional[FrozenSet[str]]
    git_visible_dirs: Optional[FrozenSet[str]]
    hard_dir_cache: Dict[str, bool] = field(default_factory=dict)

    def is_hard_excluded_rel_path(self, rel_posix: str, is_dir: bool) -> bool:
        return _is_hard_excluded_rel_path(
            self.root, rel_posix, is_dir, self.hard_spec, self.hard_dir_cache
        )

    def is_dir_excluded(self, rel_d: str, name: str, full_d: Path) -> bool:
        cached_hard = self.hard_dir_cache.get(rel_d)
        if cached_hard is True:
            return True
        if cached_hard is None:
            if is_ignored(rel_d, name, True, self.hard_spec) or _is_nested_git_boundary(full_d):
                self.hard_dir_cache[rel_d] = True
                return True
            parent_rel = rel_d.rsplit("/", 1)[0] if "/" in rel_d else ""
            if not parent_rel or self.hard_dir_cache.get(parent_rel) is False:
                self.hard_dir_cache[rel_d] = False
        if self.git_visible_dirs is not None and rel_d in self.git_visible_dirs:
            return False
        return self.scoped_matcher.is_entry_ignored(rel_d, name, is_dir=True)

    def is_file_excluded(self, rel_file: str, name: str) -> bool:
        if is_ignored(rel_file, name, False, self.hard_spec):
            return True
        if self.git_visible_files is not None:
            return rel_file not in self.git_visible_files
        return self.scoped_matcher.is_entry_ignored(rel_file, name, is_dir=False)


def _build_workspace_ignore_context(
    root: Path,
    allow_git_subprocess: bool = True,
    preloaded_git_visible: Optional[Tuple[FrozenSet[str], FrozenSet[str]]] = None,
    cfg: Optional[EffectiveConfig] = None,
) -> _WorkspaceIgnoreContext:
    hard_spec = _compile_hard_ignore_spec(root, cfg=cfg)
    scoped_matcher = _ScopedIgnoreMatcher(root)
    git_visible_files: Optional[FrozenSet[str]] = None
    git_visible_dirs: Optional[FrozenSet[str]] = None
    if preloaded_git_visible is not None:
        git_visible_files, git_visible_dirs = preloaded_git_visible
    elif allow_git_subprocess:
        queried = _query_git_visible_paths(root)
        if queried is not None:
            git_visible_files, git_visible_dirs = queried
    return _WorkspaceIgnoreContext(
        root=root,
        hard_spec=hard_spec,
        scoped_matcher=scoped_matcher,
        git_visible_files=git_visible_files,
        git_visible_dirs=git_visible_dirs,
    )


def detect_runtimes(root: Path) -> List[str]:
    found: Set[str] = set()
    try:
        for item in sorted(root.iterdir(), key=lambda p: p.name):
            if item.is_file() and not item.is_symlink() and item.name in RUNTIME_MANIFESTS:
                found.add(RUNTIME_MANIFESTS[item.name])
    except OSError:
        pass
    return sorted(found)


_LOCAL_HARD_JUNK_PATTERNS: Tuple[str, ...] = tuple(
    p
    for p in DEFAULT_IGNORE_PATTERNS
    if p not in ("TOKENME*.txt", "*/TOKENME*.txt", "*.skim.txt", "*.why.txt")
)


@dataclass
class LocalOverlayDiscovery:
    decision_paths: List[Path]
    file_paths: List[Path]
    local_shards: List[Path]
    skim_sidecars: List[Path]
    why_sidecars: List[Path]
    quarantine_entries: List[QuarantineEntry]
    guard_rel_paths: List[str]
    all_local_rel_set: Set[str]


def _matches_prefix_paths(rel_posix: str, prefixes: Tuple[str, ...]) -> bool:
    if not prefixes:
        return False
    rel_cmp = rel_posix.lower() if _CASE_FOLD_FS else rel_posix
    for p in prefixes:
        p_cmp = p.lower() if _CASE_FOLD_FS else p
        if rel_cmp == p_cmp or rel_cmp.startswith(p_cmp + "/"):
            return True
    return False


def _matches_compiled_globs(
    rel_posix: str,
    fname: str,
    compiled_globs: Sequence[Tuple[bool, re.Pattern]],
) -> bool:
    for basename_only, rx in compiled_globs:
        target = fname if basename_only else rel_posix
        if rx.match(target):
            return True
    return False


def discover_local_overlay_targets(
    root: Path,
    local_cfg: LocalOverlayConfig,
    cfg: Optional[EffectiveConfig] = None,
) -> LocalOverlayDiscovery:
    """Walk the workspace with followlinks=False to partition local decisions, files, shards, and sidecars."""
    # Why not reuse _WorkspaceIgnoreContext.is_dir_excluded():
    # Public ignore contexts prune gitignored and unlisted dot-directories, which would drop configured private folders.
    junk_spec = compile_ignore_spec(_LOCAL_HARD_JUNK_PATTERNS)
    compiled_inc_globs: List[Tuple[bool, re.Pattern]] = [
        (False, _compile_posix_glob_regex(pat, basename_only=False))
        for pat in local_cfg.include_globs
    ]
    compiled_dec_globs: List[Tuple[bool, re.Pattern]] = [
        (False, _compile_posix_glob_regex(pat, basename_only=False))
        for pat in local_cfg.decision_globs
    ]
    compiled_excludes: List[Tuple[bool, re.Pattern]] = [
        ("/" not in pat, _compile_posix_glob_regex(pat, basename_only="/" not in pat))
        for pat in local_cfg.exclude_globs
    ]

    explicit_dir_prefixes: Set[str] = set()
    for p in (*local_cfg.include_paths, *local_cfg.decision_paths):
        segs = p.split("/")
        for i in range(1, len(segs) + 1):
            key = "/".join(segs[:i])
            explicit_dir_prefixes.add(key.lower() if _CASE_FOLD_FS else key)
    for g in (*local_cfg.include_globs, *local_cfg.decision_globs):
        acc: List[str] = []
        for seg in g.split("/"):
            if any(ch in _GLOB_META_CHARS for ch in seg):
                break
            acc.append(seg)
            key = "/".join(acc)
            explicit_dir_prefixes.add(key.lower() if _CASE_FOLD_FS else key)

    decision_paths: List[Path] = []
    file_paths: List[Path] = []
    local_shards: List[Path] = []
    why_sidecars: List[Path] = []
    skim_sidecars: List[Path] = []
    quarantine_entries: List[QuarantineEntry] = []
    quarantined_symlink_rels: List[str] = []

    for dirpath, dirnames, filenames in os.walk(root, topdown=True, followlinks=False):
        rel_dir = os.path.relpath(dirpath, root).replace("\\", "/")
        if rel_dir == ".":
            rel_dir = ""

        kept_dirs: List[str] = []
        for d in sorted(dirnames):
            d_low = d.lower()
            rel_d = f"{rel_dir}/{d}".lstrip("/")
            full_d = Path(dirpath) / d
            if d_low in (".git", ".tokenme") or _is_nested_git_boundary(full_d):
                continue
            if full_d.is_symlink():
                if not _matches_compiled_globs(rel_d, d, compiled_excludes) and (
                    _matches_prefix_paths(rel_d, local_cfg.include_paths)
                    or _matches_prefix_paths(rel_d, local_cfg.decision_paths)
                    or _matches_compiled_globs(rel_d, d, compiled_inc_globs)
                    or _matches_compiled_globs(rel_d, d, compiled_dec_globs)
                ):
                    quarantine_entries.append(
                        QuarantineEntry(rel_path=f"{rel_d}/", reason="[UNPARSEABLE: SkippedSymlinkDir]")
                    )
                    quarantined_symlink_rels.append(rel_d)
                continue
            cmp_d = rel_d.lower() if _CASE_FOLD_FS else rel_d
            is_default_hidden = (
                d in DEFAULT_IGNORE_DIRS
                or d_low in DEFAULT_IGNORE_DIRS
                or (d.startswith(".") and d not in _ALLOWED_DOT_DIRS)
            )
            if is_default_hidden and cmp_d not in explicit_dir_prefixes:
                continue
            kept_dirs.append(d)
        dirnames[:] = kept_dirs

        dir_p = Path(dirpath)
        dir_why_by_key: Dict[str, str] = {}
        dir_skim_names: List[str] = []
        dir_non_sidecar_names: List[str] = []
        dir_matched_why_parents: List[str] = []
        dir_local_fnames: Set[str] = set()
        dir_known_regular: Set[str] = set()
        dir_known_symlink: Set[str] = set()

        for fname in sorted(filenames):
            rel_file = f"{rel_dir}/{fname}".lstrip("/")
            fpath = dir_p / fname
            if is_local_overlay_manifest(fname):
                if fpath.is_file() and not fpath.is_symlink():
                    local_shards.append(fpath)
                continue
            if fname.startswith("TOKENME") and fname.endswith(".txt"):
                continue
            if is_skim_sidecar_filename(fname):
                dir_skim_names.append(fname)
                continue
            if is_why_sidecar_filename(fname):
                dir_why_by_key[fname.lower() if _CASE_FOLD_FS else fname] = fname
                continue
            if fname.lower().endswith(LEGACY_L3_SIDECAR_SUFFIX):
                continue
            dir_non_sidecar_names.append(fname)
            if _matches_compiled_globs(rel_file, fname, compiled_excludes):
                continue
            is_dec_match = (
                fpath.suffix.lower() == ".md"
                and fname.lower() not in IGNORED_DECISION_FILES
                and (
                    _matches_prefix_paths(rel_file, local_cfg.decision_paths)
                    or _matches_compiled_globs(rel_file, fname, compiled_dec_globs)
                )
            )
            is_inc_match = _matches_prefix_paths(
                rel_file, local_cfg.include_paths
            ) or _matches_compiled_globs(rel_file, fname, compiled_inc_globs)
            if not (is_dec_match or is_inc_match):
                continue
            if fpath.is_symlink():
                dir_known_symlink.add(fname)
                quarantine_entries.append(
                    QuarantineEntry(rel_path=rel_file, reason="[UNPARSEABLE: SkippedSymlinkFile]")
                )
                quarantined_symlink_rels.append(rel_file)
                continue
            if is_dec_match:
                dir_known_regular.add(fname)
                decision_paths.append(fpath)
                dir_matched_why_parents.append(fname)
            else:
                if is_ignored(rel_file, fname, False, junk_spec):
                    continue
                dir_known_regular.add(fname)
                file_paths.append(fpath)
                dir_matched_why_parents.append(fname)
                dir_local_fnames.add(fname)

        if dir_why_by_key and dir_matched_why_parents:
            for parent_nm in dir_matched_why_parents:
                why_key = f"{parent_nm}{WHY_SIDECAR_SUFFIX}"
                actual_why = dir_why_by_key.get(why_key.lower() if _CASE_FOLD_FS else why_key)
                if actual_why is not None:
                    why_p = dir_p / actual_why
                    if why_p.is_file() and not why_p.is_symlink():
                        why_sidecars.append(why_p)

        if dir_skim_names and dir_local_fnames:
            valid_skims = [
                nm
                for nm in dir_skim_names
                if (dir_p / nm).is_file() and not (dir_p / nm).is_symlink()
            ]
            if valid_skims:
                valid_non_sidecars = [
                    nm
                    for nm in dir_non_sidecar_names
                    if nm in dir_known_regular
                    or (
                        nm not in dir_known_symlink
                        and (dir_p / nm).is_file()
                        and not (dir_p / nm).is_symlink()
                    )
                ]
                prim_by_asset, children_by_asset, _ = _partition_directory_skim_files(
                    valid_non_sidecars, valid_skims
                )
                for lfn in sorted(dir_local_fnames):
                    prim = prim_by_asset.get(lfn)
                    if prim is not None:
                        skim_sidecars.append(dir_p / prim)
                    for cn in children_by_asset.get(lfn, []):
                        skim_sidecars.append(dir_p / cn)

    why_sidecars.sort(key=lambda p: p.relative_to(root).as_posix())
    skim_sidecars.sort(key=lambda p: p.relative_to(root).as_posix())
    local_shards.sort(key=lambda p: p.relative_to(root).as_posix())
    decision_paths.sort(key=lambda p: p.relative_to(root).as_posix())
    file_paths.sort(key=lambda p: p.relative_to(root).as_posix())

    shard_rels = [p.relative_to(root).as_posix() for p in local_shards]
    dec_rels = [p.relative_to(root).as_posix() for p in decision_paths]
    file_rels = [p.relative_to(root).as_posix() for p in file_paths]
    skim_rels = [p.relative_to(root).as_posix() for p in skim_sidecars]
    why_rels = [p.relative_to(root).as_posix() for p in why_sidecars]

    guard_rel_paths = list(
        dict.fromkeys(
            [
                LOCAL_CONFIG_REL_PATH,
                LOCAL_ROOT_MANIFEST_NAME,
                *shard_rels,
                *dec_rels,
                *file_rels,
                *skim_rels,
                *why_rels,
                *sorted(quarantined_symlink_rels),
            ]
        )
    )
    all_local_rel_set: Set[str] = set(dec_rels) | set(file_rels) | set(skim_rels) | set(why_rels) | set(shard_rels)
    return LocalOverlayDiscovery(
        decision_paths=decision_paths,
        file_paths=file_paths,
        local_shards=local_shards,
        skim_sidecars=skim_sidecars,
        why_sidecars=why_sidecars,
        quarantine_entries=quarantine_entries,
        guard_rel_paths=guard_rel_paths,
        all_local_rel_set=all_local_rel_set,
    )


def _normalize_guard_key(rel_path: str) -> str:
    norm = rel_path.replace("\\", "/").lstrip("/")
    return norm.lower() if _CASE_FOLD_FS else norm


def _verify_new_local_overlay_paths(
    root: Path,
    candidate_rel_paths: Sequence[str],
    already_verified: Optional[Set[str]] = None,
) -> Optional[str]:
    """Verify newly planned local shard or sidecar paths not yet covered by the initial Git isolation pass."""
    if already_verified is None:
        return _verify_local_overlay_git_isolation(root, candidate_rel_paths)
    unverified = [
        p
        for p in candidate_rel_paths
        if p and _normalize_guard_key(p) not in already_verified
    ]
    if not unverified:
        return None
    return _verify_local_overlay_git_isolation(root, unverified)


def _verify_local_overlay_git_isolation(
    root: Path, guard_rel_paths: Sequence[str]
) -> Optional[str]:
    """Batch-verify via git ls-files and git check-ignore that all local overlay artifacts are untracked and ignored."""
    # Why: Batching all guard paths into single O(1) Git subprocess calls avoids per-file O(N) subprocess overhead.
    if not _has_own_git_marker(root):
        return None
    unique_paths = list(
        dict.fromkeys(p.replace("\\", "/").lstrip("/") for p in guard_rel_paths if p)
    )
    if not unique_paths:
        return None
    try:
        ls_proc = subprocess.run(
            [_GIT_EXECUTABLE, "-C", str(root), "ls-files", "--cached", "-z"],
            capture_output=True,
            timeout=5,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        ls_proc = None
    if ls_proc is not None and ls_proc.returncode == 0:
        tracked_set: Set[str] = set()
        if ls_proc.stdout:
            for tok in ls_proc.stdout.decode("utf-8", errors="replace").split("\0"):
                norm_tok = tok.replace("\\", "/").lstrip("/")
                if norm_tok:
                    tracked_set.add(norm_tok.lower() if _CASE_FOLD_FS else norm_tok)
        for rel in unique_paths:
            cmp_rel = rel.lower() if _CASE_FOLD_FS else rel
            if cmp_rel in tracked_set:
                return (
                    f"[ERR: PRIVATE_PATH_NOT_GITIGNORED] '{rel}' is Git-tracked or not ignored by Git; "
                    f"ignore it before indexing in {LOCAL_ROOT_MANIFEST_NAME}."
                )
        try:
            ign_proc = subprocess.run(
                [_GIT_EXECUTABLE, "-C", str(root), "check-ignore", "--stdin", "-z"],
                input=("\0".join(unique_paths) + "\0").encode("utf-8"),
                capture_output=True,
                timeout=5,
                check=False,
            )
        except (OSError, subprocess.SubprocessError):
            ign_proc = None
        if ign_proc is not None and ign_proc.returncode in (0, 1):
            ignored_set: Set[str] = set()
            if ign_proc.returncode == 0 and ign_proc.stdout:
                for tok in ign_proc.stdout.decode("utf-8", errors="replace").split("\0"):
                    norm_tok = tok.replace("\\", "/").lstrip("/")
                    if norm_tok:
                        ignored_set.add(norm_tok.lower() if _CASE_FOLD_FS else norm_tok)
            for rel in unique_paths:
                cmp_rel = rel.lower() if _CASE_FOLD_FS else rel
                if cmp_rel not in ignored_set:
                    return (
                        f"[ERR: PRIVATE_PATH_NOT_GITIGNORED] '{rel}' is Git-tracked or not ignored by Git; "
                        f"ignore it before indexing in {LOCAL_ROOT_MANIFEST_NAME}."
                    )
            return None
    matcher = _ScopedIgnoreMatcher(root)
    for rel in unique_paths:
        if not matcher.is_path_ignored_with_ancestors(rel, is_dir=False):
            return (
                f"[ERR: PRIVATE_PATH_NOT_GITIGNORED] '{rel}' is Git-tracked or not ignored by Git; "
                f"ignore it before indexing in {LOCAL_ROOT_MANIFEST_NAME}."
            )
    return None


def scan_repository(
    root: Path,
    max_size_bytes: int,
    leaf_len: int,
    dry_run: bool,
    governed_adr_paths: Optional[Set[str]] = None,
    adr_records: Optional[List[ADRRecord]] = None,
    discovered_shards: Optional[List[Path]] = None,
    ignore_ctx: Optional[_WorkspaceIgnoreContext] = None,
    cfg: Optional[EffectiveConfig] = None,
    discovered_skim_sidecars: Optional[List[Path]] = None,
    discovered_legacy_l3: Optional[List[Path]] = None,
    discovered_why_sidecars: Optional[List[Path]] = None,
    allow_class_b_hydration: bool = False,
    advisories: Optional[List[str]] = None,
    class_a_extractors: Optional[Dict[str, Callable[[str, str], object]]] = None,
    is_local_overlay: bool = False,
    local_shards_out: Optional[List[Path]] = None,
    excluded_rel_paths: Optional[Set[str]] = None,
    explicit_files: Optional[Sequence[Path]] = None,
    explicit_skim_sidecars: Optional[Sequence[Path]] = None,
    explicit_why_sidecars: Optional[Sequence[Path]] = None,
) -> Tuple[List[FileRecord], List[QuarantineEntry], List[str], Dict[str, Dict[str, str]]]:
    """
    Scans the repository, building FileRecords and the global workspace_sig_map[rel_path][anchor] = 6-hex.
    """
    active_cfg = cfg if cfg is not None else DEFAULT_EFFECTIVE_CONFIG
    ctx = (
        None
        if explicit_files is not None
        else (ignore_ctx if ignore_ctx is not None else _build_workspace_ignore_context(root, cfg=active_cfg))
    )
    records: List[FileRecord] = []
    quarantine_log: List[QuarantineEntry] = []
    workspace_sig_map: Dict[str, Dict[str, str]] = {}

    governed_set: Set[str] = set(governed_adr_paths) if governed_adr_paths else set()
    preloaded_adr_set: Set[str] = set()
    if adr_records:
        for adr in adr_records:
            governed_set.add(adr.rel_posix)
            preloaded_adr_set.add(adr.rel_posix)
            if adr.anchor_sigs:
                workspace_sig_map[adr.rel_posix] = adr.anchor_sigs

    def _iter_scan_dirs() -> Iterator[Tuple[str, str, List[str], Dict[str, str], Dict[str, List[str]]]]:
        if explicit_files is not None:
            if discovered_why_sidecars is not None and explicit_why_sidecars is not None:
                discovered_why_sidecars.extend(explicit_why_sidecars)
            files_by_dir: Dict[Path, List[Path]] = {}
            for fp in explicit_files:
                files_by_dir.setdefault(fp.parent, []).append(fp)
            skims_by_dir: Dict[Path, List[Path]] = {}
            if explicit_skim_sidecars is not None:
                for sp in explicit_skim_sidecars:
                    skims_by_dir.setdefault(sp.parent, []).append(sp)
            for dir_p in sorted(files_by_dir.keys(), key=lambda p: p.as_posix()):
                dirpath = str(dir_p)
                rel_dir = os.path.relpath(dirpath, root).replace("\\", "/")
                if rel_dir == ".":
                    rel_dir = ""
                sorted_fnames = sorted(p.name for p in files_by_dir[dir_p])
                dir_skim_paths = sorted(skims_by_dir.get(dir_p, []), key=lambda p: p.name)
                if discovered_skim_sidecars is not None and dir_skim_paths:
                    discovered_skim_sidecars.extend(dir_skim_paths)
                dir_skim_names = [p.name for p in dir_skim_paths]
                if dir_skim_names:
                    dir_primary_skims, dir_child_skims, _ = _partition_directory_skim_files(
                        sorted_fnames, dir_skim_names
                    )
                else:
                    dir_primary_skims, dir_child_skims = {}, {}
                yield dirpath, rel_dir, sorted_fnames, dir_primary_skims, dir_child_skims
            return

        assert ctx is not None
        for dirpath, dirnames, filenames in os.walk(root, topdown=True, followlinks=False):
            rel_dir = os.path.relpath(dirpath, root).replace("\\", "/")
            if rel_dir == ".":
                rel_dir = ""

            kept_dirs: List[str] = []
            for d in sorted(dirnames):
                rel_d = f"{rel_dir}/{d}".lstrip("/")
                full_d = Path(dirpath) / d
                if ctx.is_dir_excluded(rel_d, d, full_d):
                    continue
                if full_d.is_symlink():
                    if (
                        ctx.git_visible_files is not None
                        and rel_d not in ctx.git_visible_files
                        and (ctx.git_visible_dirs is None or rel_d not in ctx.git_visible_dirs)
                    ):
                        continue
                    quarantine_log.append(QuarantineEntry(rel_path=f"{rel_d}/", reason="[UNPARSEABLE: SkippedSymlinkDir]"))
                    continue
                kept_dirs.append(d)
            dirnames[:] = kept_dirs

            sorted_fnames = sorted(filenames)
            dir_skim_names = []
            dir_non_sidecar_names: List[str] = []
            for fn in sorted_fnames:
                rel_f = f"{rel_dir}/{fn}".lstrip("/")
                if fn.startswith("TOKENME") and fn.endswith(".txt"):
                    continue
                if excluded_rel_paths is not None and rel_f in excluded_rel_paths:
                    continue
                if is_skim_sidecar_filename(fn):
                    is_git_vis = ctx.git_visible_files is not None and rel_f in ctx.git_visible_files
                    if is_git_vis or not ctx.scoped_matcher.is_entry_ignored(rel_f, fn, is_dir=False):
                        fp = Path(dirpath) / fn
                        if fp.is_file() and not fp.is_symlink():
                            dir_skim_names.append(fn)
                            if discovered_skim_sidecars is not None:
                                discovered_skim_sidecars.append(fp)
                    continue
                if is_why_sidecar_filename(fn):
                    is_git_vis = ctx.git_visible_files is not None and rel_f in ctx.git_visible_files
                    if is_git_vis or not ctx.scoped_matcher.is_entry_ignored(rel_f, fn, is_dir=False):
                        fp = Path(dirpath) / fn
                        if fp.is_file() and not fp.is_symlink() and discovered_why_sidecars is not None:
                            discovered_why_sidecars.append(fp)
                    continue
                if fn.lower().endswith(LEGACY_L3_SIDECAR_SUFFIX):
                    is_git_vis = ctx.git_visible_files is not None and rel_f in ctx.git_visible_files
                    if is_git_vis or not ctx.scoped_matcher.is_entry_ignored(rel_f, fn, is_dir=False):
                        fp = Path(dirpath) / fn
                        if fp.is_file() and not fp.is_symlink() and discovered_legacy_l3 is not None:
                            discovered_legacy_l3.append(fp)
                    continue
                dir_non_sidecar_names.append(fn)

            if dir_skim_names:
                dir_primary_skims, dir_child_skims, _ = _partition_directory_skim_files(
                    dir_non_sidecar_names, dir_skim_names
                )
            else:
                dir_primary_skims, dir_child_skims = {}, {}
            yield dirpath, rel_dir, sorted_fnames, dir_primary_skims, dir_child_skims

    for dirpath, rel_dir, sorted_fnames, dir_primary_skims, dir_child_skims in _iter_scan_dirs():
        for fname in sorted_fnames:
            rel_file = f"{rel_dir}/{fname}".lstrip("/")
            if fname.startswith("TOKENME") and fname.endswith(".txt"):
                fpath = Path(dirpath) / fname
                if fpath.is_file() and not fpath.is_symlink():
                    is_loc = is_local_overlay_manifest(fname)
                    if is_loc and local_shards_out is not None:
                        local_shards_out.append(fpath)
                    if discovered_shards is not None and is_loc == is_local_overlay:
                        discovered_shards.append(fpath)
                continue
            if excluded_rel_paths is not None and rel_file in excluded_rel_paths:
                continue
            if fname.lower().endswith(LEGACY_L3_SIDECAR_SUFFIX) and discovered_legacy_l3 is not None:
                continue
            if is_why_sidecar_filename(fname):
                continue
            if ctx is not None and ctx.is_file_excluded(rel_file, fname):
                continue
            fpath = Path(dirpath) / fname
            if fpath.is_symlink():
                quarantine_log.append(QuarantineEntry(rel_path=rel_file, reason="[UNPARSEABLE: SkippedSymlinkFile]"))
                continue
            if rel_file in preloaded_adr_set:
                continue

            try:
                st = fpath.stat()
            except OSError as exc:
                quarantine_log.append(QuarantineEntry(rel_path=rel_file, reason=f"[UNPARSEABLE: StatError ({exc.__class__.__name__})]"))
                continue

            byte_size = st.st_size
            if byte_size == 0:
                continue

            parts = rel_file.split("/")
            subsystem = parts[0] if len(parts) > 1 else "root"
            ext = fpath.suffix.lower()

            # Branch 1: Opaque / Vector / PDF Pipeline
            matched_hyd = (
                _match_plugin_rule(rel_file, active_cfg.plugins.sidecar_hydrators)
                if (ext not in OPAQUE_EXTENSIONS and rel_file not in governed_set)
                else None
            )
            if ext in OPAQUE_EXTENSIONS or matched_hyd is not None:
                if ext in OPAQUE_EXTENSIONS:
                    opaque_info = inspect_opaque_candidate(fpath, rel_file, cfg=active_cfg)
                else:
                    assert matched_hyd is not None
                    try:
                        src_hash = stream_sha256_hex(fpath, length=12)
                    except OSError as exc:
                        quarantine_log.append(
                            QuarantineEntry(
                                rel_path=rel_file,
                                reason=f"[UNPARSEABLE: ReadError ({exc.__class__.__name__})]",
                            )
                        )
                        continue
                    opaque_info = OpaqueAssetInfo(
                        modality="CUSTOM_PAYLOAD",
                        source_hash=src_hash,
                        est_pages=1,
                        dimensions=f"{byte_size}B",
                        pre_scraped_meta=f"CUSTOM_PAYLOAD:{matched_hyd[0]}",
                        is_cold_payload=True,
                        sidecar_rel_path=f"{rel_file}{SKIM_SIDECAR_SUFFIX}",
                    )
                if opaque_info is None:
                    continue
                arch = "OPAQUE_ASSET"
                _, b_target, b_hard = compute_file_budget_bytes(
                    arch, opaque_info.est_pages * 25, cfg=active_cfg
                )
                c_hash = opaque_info.source_hash[:FILE_CONTENT_HASH_LEN]
                if opaque_info.modality == "VECTOR_SVG" and opaque_info.svg_anchor_sigs is not None:
                    anchor_sigs_map = dict(opaque_info.svg_anchor_sigs)
                    s_sig = anchor_sigs_map["*"]
                else:
                    s_sig = short_sig_hex(f"{opaque_info.modality}:{opaque_info.dimensions}:{opaque_info.pre_scraped_meta}")
                    anchor_sigs_map = {"*": s_sig}
                ast_col = f"{opaque_info.modality} ({opaque_info.dimensions}) ; meta={opaque_info.pre_scraped_meta}"
                rec = FileRecord(
                    rel_path=rel_file,
                    parent_dir=rel_dir,
                    subsystem=subsystem,
                    byte_size=byte_size,
                    line_count=opaque_info.est_pages,
                    effective_loc=opaque_info.est_pages,
                    tokens_est=45,
                    archetype=arch,
                    b_target=b_target,
                    b_hard=b_hard,
                    content_hash=c_hash,
                    struct_sig=s_sig,
                    ast_signature_str=ast_col,
                    anchor_sigs=anchor_sigs_map,
                    is_python=False,
                    is_opaque=True,
                    opaque_info=opaque_info,
                )
                opt_in_primary = dir_primary_skims.get(fname)
                child_names = dir_child_skims.get(fname, [])
                child_paths = [Path(dirpath) / cn for cn in child_names]
                if opaque_info.is_cold_payload:
                    sync_skim_sidecar_file(
                        root,
                        rec,
                        leaf_len=leaf_len,
                        dry_run=dry_run,
                        child_skim_paths=child_paths,
                        cfg=active_cfg,
                        allow_class_b_hydration=allow_class_b_hydration,
                        advisories=advisories,
                    )
                elif opt_in_primary is not None:
                    opaque_info.sidecar_rel_path = f"{rel_dir}/{opt_in_primary}".lstrip("/")
                    sync_skim_sidecar_file(
                        root,
                        rec,
                        leaf_len=leaf_len,
                        dry_run=dry_run,
                        child_skim_paths=child_paths,
                        cfg=active_cfg,
                        allow_class_b_hydration=False,
                        advisories=advisories,
                    )
                workspace_sig_map[rel_file] = anchor_sigs_map
                records.append(rec)
                continue

            if byte_size > max_size_bytes * 2:
                try:
                    with fpath.open("rb") as f_sniff:
                        head_bytes = f_sniff.read(BINARY_SNIFF_BYTES)
                except OSError as exc:
                    quarantine_log.append(QuarantineEntry(rel_path=rel_file, reason=f"[UNPARSEABLE: ReadError ({exc.__class__.__name__})]"))
                    continue
                if b"\x00" in head_bytes:
                    quarantine_log.append(QuarantineEntry(rel_path=rel_file, reason=f"[UNPARSEABLE: BinaryNullByte ({byte_size:,} B)]"))
                else:
                    quarantine_log.append(
                        QuarantineEntry(
                            rel_path=rel_file,
                            reason=f"[UNPARSEABLE: OversizeText ({byte_size // 1024:,} KiB > {max_size_bytes // 1024:,} KiB)]",
                        )
                    )
                continue

            try:
                raw_bytes = fpath.read_bytes()
                if b"\x00" in raw_bytes[:BINARY_SNIFF_BYTES]:
                    quarantine_log.append(QuarantineEntry(rel_path=rel_file, reason=f"[UNPARSEABLE: BinaryNullByte ({byte_size:,} B)]"))
                    continue
                utf8_norm_len = len(raw_bytes) - raw_bytes.count(b"\r\n")
                if utf8_norm_len > max_size_bytes:
                    quarantine_log.append(
                        QuarantineEntry(
                            rel_path=rel_file,
                            reason=f"[UNPARSEABLE: OversizeText ({utf8_norm_len // 1024:,} KiB > {max_size_bytes // 1024:,} KiB)]",
                        )
                    )
                    continue
                text = raw_bytes.decode("utf-8", errors="strict")
                if "\r" in text:
                    text = text.replace("\r\n", "\n").replace("\r", "\n")
            except UnicodeDecodeError:
                quarantine_log.append(QuarantineEntry(rel_path=rel_file, reason="[UNPARSEABLE: UnicodeDecodeError]"))
                continue
            except OSError as exc:
                quarantine_log.append(QuarantineEntry(rel_path=rel_file, reason=f"[UNPARSEABLE: ReadError ({exc.__class__.__name__})]"))
                continue

            lines = text.splitlines()
            if rel_file in governed_set:
                anchor_sigs, _ = scan_non_python_structural_sigs(
                    rel_file, text, archetype="SPEC_DOC", precomputed_lines=lines
                )
                workspace_sig_map[rel_file] = anchor_sigs
                continue
            if not lines:
                continue

            c_hash = _compute_content_hash_8hex_from_bytes(raw_bytes)
            tokens_est = _estimate_tokens_from_bytes(utf8_norm_len)
            is_atomic = bool(ATOMIC_MONOLITH_PATTERN.search(text))

            extractor = SYMBOL_EXTRACTORS.get(ext)
            if extractor is not None:
                try:
                    if extractor is extract_python_native_symbols:
                        res = extract_python_native_symbols(
                            rel_file, text, precomputed_lines=lines, cfg=active_cfg
                        )
                    else:
                        res = extractor(rel_file, text)
                except SyntaxError as exc:
                    fault = f"[UNPARSEABLE: SyntaxError at L{exc.lineno or 1}]"
                    quarantine_log.append(QuarantineEntry(rel_path=rel_file, reason=fault))
                    continue
                eff_loc = max(1, res.effective_loc)
                if extractor is extract_python_native_symbols:
                    arch = res.archetype or classify_archetype(
                        rel_file, is_opaque=False, source_text=text, cfg=active_cfg
                    )
                    if res.b_target is not None and res.b_hard is not None:
                        b_target, b_hard = res.b_target, res.b_hard
                    else:
                        _, b_target, b_hard = compute_file_budget_bytes(arch, eff_loc, cfg=active_cfg)
                elif active_cfg.config_present:
                    mapped_arch = _match_extension_map_archetype(rel_file, active_cfg)
                    arch = mapped_arch or res.archetype or classify_archetype(
                        rel_file, is_opaque=False, source_text=text, cfg=active_cfg
                    )
                    _, b_target, b_hard = compute_file_budget_bytes(arch, eff_loc, cfg=active_cfg)
                else:
                    arch = res.archetype or classify_archetype(
                        rel_file, is_opaque=False, source_text=text, cfg=active_cfg
                    )
                    if res.b_target is not None and res.b_hard is not None:
                        b_target, b_hard = res.b_target, res.b_hard
                    else:
                        _, b_target, b_hard = compute_file_budget_bytes(arch, eff_loc, cfg=active_cfg)
                anchor_sigs = res.symbol_sigs
                ast_col = res.column4_signature
                is_python = ext in PYTHON_AST_EXTS
                symbols = list(res.symbols)
            elif (
                class_a_extractors is not None
                and (matched_cls_a := _match_plugin_rule(rel_file, active_cfg.plugins.symbol_extractors)) is not None
                and (plug_fn := class_a_extractors.get(matched_cls_a[1])) is not None
            ):
                res_a, q_reason = _invoke_class_a_extractor(
                    matched_cls_a[1], plug_fn, rel_file, text, lines, active_cfg
                )
                if q_reason is not None or res_a is None:
                    quarantine_log.append(
                        QuarantineEntry(
                            rel_path=rel_file,
                            reason=f"[UNPARSEABLE: PluginQuarantine ({q_reason})]",
                        )
                    )
                    continue
                eff_loc = max(1, res_a.effective_loc)
                arch = res_a.archetype or classify_archetype(
                    rel_file, is_opaque=False, source_text=text, cfg=active_cfg
                )
                if res_a.b_target is not None and res_a.b_hard is not None:
                    b_target, b_hard = res_a.b_target, res_a.b_hard
                else:
                    _, b_target, b_hard = compute_file_budget_bytes(arch, eff_loc, cfg=active_cfg)
                anchor_sigs = res_a.symbol_sigs
                ast_col = res_a.column4_signature
                is_python = False
                symbols = list(res_a.symbols)
            else:
                arch = classify_archetype(rel_file, is_opaque=False, source_text=text, cfg=active_cfg)
                lower_fname = fname.lower()
                is_jsonc = ext == ".jsonc" or ".jsonc" in lower_fname
                is_plain_json = ext == ".json" or (".json." in lower_fname and not is_jsonc)
                precomputed_skeleton: Optional[str] = None
                precomputed_stripped: Optional[str] = None
                if _is_ignore_filename(lower_fname):
                    eff_loc = sum(1 for l in lines if l.strip() and not l.lstrip().startswith("#"))
                elif (
                    ext in (".md", ".rst", ".adoc", ".txt", ".csv", ".tsv")
                    or is_plain_json
                    or arch in ("SPEC_DOC", "GOVERNANCE")
                    or _is_license_filename(lower_fname)
                ):
                    eff_loc = sum(1 for l in lines if l.strip())
                elif is_jsonc:
                    precomputed_stripped = strip_comments_preserving_strings(text, rel_file)
                    eff_loc = sum(1 for l in precomputed_stripped.splitlines() if l.strip())
                else:
                    precomputed_skeleton, eff_loc = compute_normalized_code_skeleton(text, rel_file)
                eff_loc = max(1, eff_loc)
                _, b_target, b_hard = compute_file_budget_bytes(arch, eff_loc, cfg=active_cfg)
                anchor_sigs, ast_col = scan_non_python_structural_sigs(
                    rel_file,
                    text,
                    archetype=arch,
                    precomputed_skeleton=precomputed_skeleton,
                    precomputed_stripped=precomputed_stripped,
                    precomputed_lines=lines,
                    cfg=active_cfg,
                )
                is_python = False
                symbols = []

            wildcard_sig = anchor_sigs.get("*", "000000")
            workspace_sig_map[rel_file] = anchor_sigs
            records.append(
                FileRecord(
                    rel_path=rel_file,
                    parent_dir=rel_dir,
                    subsystem=subsystem,
                    byte_size=utf8_norm_len,
                    line_count=len(lines),
                    effective_loc=eff_loc,
                    tokens_est=tokens_est,
                    archetype=arch,
                    b_target=b_target,
                    b_hard=b_hard,
                    content_hash=c_hash,
                    struct_sig=wildcard_sig,
                    ast_signature_str=ast_col,
                    anchor_sigs=anchor_sigs,
                    is_python=is_python,
                    is_atomic_monolith=is_atomic,
                    symbols=symbols,
                )
            )

    return records, quarantine_log, detect_runtimes(root), workspace_sig_map


# --- State Harvesting & Dual-Hash Auto-Ack (ADR-016 HC-01 & HC-02) ---

RE_PATH_AND_SPAN_CELL = re.compile(
    r"^`([^`]+)`\s*`\[(L1-L(\d+)|INLINE_ASSET|COLD_PAYLOAD)\]`$"
)
RE_HASH_CELL = re.compile(
    r"^`([0-9a-fA-F]{6,12})(?::([0-9a-fA-F]{6}))?`$"
)
RE_AGENT_DECLARED_SYMS = re.compile(
    r"^(?P<kind>syms|keys)=\[\s*(?P<body_list>[A-Za-z0-9_.$@,\s-]*)\s*\]$"
)
RE_INLINE_SIG_DRIFT = re.compile(
    r"^\[SIG_DRIFT:\s*([0-9a-fA-F]{6})->([0-9a-fA-F]{6})\]\s*"
)


def parse_files_table_row(
    stripped: str, rel_shard: str, line_no: int
) -> Optional[HarvestedRow]:
    if not (stripped.startswith("|") and stripped.endswith("|")):
        return None
    raw_cells = [c.strip() for c in stripped[1:-1].split("|")]
    if len(raw_cells) < 5:
        return None
    if raw_cells[0].startswith(":---") or raw_cells[0].lower().startswith("path"):
        return None

    m_path = RE_PATH_AND_SPAN_CELL.match(raw_cells[0])
    m_hash = RE_HASH_CELL.match(raw_cells[2])
    if m_path is None or m_hash is None:
        return None

    f_path = m_path.group(1).strip()
    span_tag = m_path.group(2).strip()
    old_lc = int(m_path.group(3)) if m_path.group(3) else 1
    c_hash = m_hash.group(1).strip()
    s_sig = (m_hash.group(2) or "000000").strip()
    m_col2 = RE_COL2_BUDGET_BYTES.search(raw_cells[1])
    b_hard_val = int(m_col2.group(1)) if m_col2 else None

    col4_raw = raw_cells[3].strip()
    if col4_raw.startswith("`") and col4_raw.endswith("`") and len(col4_raw) >= 2:
        col4_raw = col4_raw[1:-1].strip()

    role_val = "; ".join(raw_cells[4:]).strip()
    return HarvestedRow(
        rel_path=f_path,
        old_line_count=old_lc,
        content_hash=c_hash,
        struct_sig=s_sig,
        role_summary=role_val,
        shard_rel_posix=rel_shard,
        line_number=line_no,
        raw_row=stripped,
        ast_signature=col4_raw,
        b_hard=b_hard_val,
        span_tag=span_tag,
    )


def _find_shards_and_sidecars(
    root: Path,
    include_sidecars: bool = True,
    ignore_spec: Optional[CompiledIgnoreSpec] = None,
    ignore_ctx: Optional[_WorkspaceIgnoreContext] = None,
    legacy_l3_out: Optional[List[Path]] = None,
    strict_legacy_l3: bool = False,
    why_sidecars_out: Optional[List[Path]] = None,
    shard_mode: str = "public",
    local_shards_out: Optional[List[Path]] = None,
    excluded_rel_paths: Optional[Set[str]] = None,
) -> Tuple[List[Path], List[Path]]:
    """Walk the repository once to discover TOKENME shards, *.skim.txt, legacy *.l3.txt, and *.why.txt sidecars."""
    # Why not return a 3-tuple: tests/harness.py:L82 and tests/test_v2_2_0_tokenme_sync.py:L648 unpack a 2-tuple (shards, skim_sidecars).
    ctx = (
        None
        if ignore_spec is not None
        else (
            ignore_ctx
            if ignore_ctx is not None
            else _build_workspace_ignore_context(root, allow_git_subprocess=False)
        )
    )
    shards: List[Path] = []
    sidecars: List[Path] = []
    for dirpath, dirnames, filenames in os.walk(root, topdown=True, followlinks=False):
        rel_dir = os.path.relpath(dirpath, root).replace("\\", "/")
        if rel_dir == ".":
            rel_dir = ""
        kept_dirs: List[str] = []
        for d in sorted(dirnames):
            rel_d = f"{rel_dir}/{d}".lstrip("/")
            full_d = Path(dirpath) / d
            if ignore_spec is not None:
                if d.lower() == ".git" or _is_nested_git_boundary(full_d) or is_ignored(rel_d, d, True, ignore_spec):
                    continue
            elif ctx is not None and ctx.is_dir_excluded(rel_d, d, full_d):
                continue
            if full_d.is_symlink():
                continue
            kept_dirs.append(d)
        dirnames[:] = kept_dirs
        for fname in sorted(filenames):
            rel_file = f"{rel_dir}/{fname}".lstrip("/")
            if fname.startswith("TOKENME") and fname.endswith(".txt"):
                p = Path(dirpath) / fname
                if p.is_file() and not p.is_symlink():
                    if is_local_overlay_manifest(fname):
                        if local_shards_out is not None:
                            local_shards_out.append(p)
                        if shard_mode in ("local", "all"):
                            shards.append(p)
                    else:
                        if shard_mode in ("public", "all"):
                            shards.append(p)
                continue
            if excluded_rel_paths is not None and rel_file in excluded_rel_paths:
                continue
            if is_skim_sidecar_filename(fname):
                if include_sidecars:
                    is_git_vis = (
                        ctx is not None
                        and ctx.git_visible_files is not None
                        and rel_file in ctx.git_visible_files
                    )
                    if ctx is None or is_git_vis or not ctx.scoped_matcher.is_entry_ignored(rel_file, fname, is_dir=False):
                        p = Path(dirpath) / fname
                        if p.is_file() and not p.is_symlink():
                            sidecars.append(p)
            elif is_why_sidecar_filename(fname):
                if why_sidecars_out is not None:
                    is_git_vis = (
                        ctx is not None
                        and ctx.git_visible_files is not None
                        and rel_file in ctx.git_visible_files
                    )
                    if ctx is None or is_git_vis or not ctx.scoped_matcher.is_entry_ignored(rel_file, fname, is_dir=False):
                        p = Path(dirpath) / fname
                        if p.is_file() and not p.is_symlink():
                            why_sidecars_out.append(p)
            elif fname.lower().endswith(LEGACY_L3_SIDECAR_SUFFIX):
                if legacy_l3_out is not None:
                    is_git_vis = (
                        ctx is not None
                        and ctx.git_visible_files is not None
                        and rel_file in ctx.git_visible_files
                    )
                    if ctx is None or is_git_vis or not ctx.scoped_matcher.is_entry_ignored(rel_file, fname, is_dir=False):
                        p = Path(dirpath) / fname
                        if p.is_symlink() or not p.is_file():
                            if strict_legacy_l3:
                                raise ValueError(
                                    f"Legacy sidecar '{rel_file}' must be a regular non-symlink file."
                                )
                        else:
                            legacy_l3_out.append(p)
    return shards, sidecars


def find_existing_tokenme_shards(root: Path) -> List[Path]:
    return _find_shards_and_sidecars(root, include_sidecars=False)[0]


_CHECK_FATAL_MARKERS: Tuple[str, ...] = (
    "# [BOOTSTRAP_REQUIRED",
    "# [STALE_EDGE:",
    "| [BOOTSTRAP_REQUIRED] |",
    "| `[BOOTSTRAP_REQUIRED]` |",
)


def parse_adr_table_row(
    stripped: str, rel_shard: str, line_no: int
) -> Optional[HarvestedADRRow]:
    if not stripped or stripped.startswith("#"):
        return None
    if stripped.startswith("|") and stripped.endswith("|"):
        candidate = stripped[1:-1].strip()
    else:
        candidate = stripped
    parts = [c.strip() for c in candidate.split("|", 4)]
    if len(parts) < 5:
        return None
    for i in range(4):
        if len(parts[i]) >= 2 and parts[i].startswith("`") and parts[i].endswith("`"):
            parts[i] = parts[i][1:-1].strip()
    if (
        not parts[0]
        or parts[0].startswith(":---")
        or parts[0].lower() in ("path", "record id")
        or not parts[0].lower().endswith(".md")
    ):
        return None
    if not _RE_ADR_HEX_HASH.fullmatch(parts[1]):
        return None
    return HarvestedADRRow(
        rel_posix=parts[0],
        hash_8hex=parts[1].lower(),
        status=parts[2],
        lineage=parts[3],
        touchpoints=parts[4],
        shard_rel_posix=rel_shard,
        line_number=line_no,
        raw_row=stripped,
    )


def strip_adr_drift_prefix(tp: str) -> Tuple[Optional[Tuple[str, str]], str]:
    s = tp.strip()
    if not s.startswith("[ADR_DRIFT:"):
        return None, s
    m = _RE_INLINE_ADR_DRIFT.match(s)
    if not m:
        return None, s
    return (m.group(1).lower(), m.group(2).lower()), s[m.end() :].strip()


def _collect_harvested_adr_map(
    shard_states: Dict[str, HarvestedShardState],
    root_manifest_name: str = "TOKENME.txt",
    decisions_shard_name: str = DECISIONS_SHARD_FILENAME,
) -> Dict[str, HarvestedADRRow]:
    prior_adrs: Dict[str, HarvestedADRRow] = {}
    dec_st = shard_states.get(decisions_shard_name)
    if dec_st is not None:
        prior_adrs.update(dec_st.adr_row_map)
    root_st = shard_states.get(root_manifest_name)
    if root_st is not None:
        for rel_posix, h_row in root_st.adr_row_map.items():
            existing = prior_adrs.get(rel_posix)
            if existing is None:
                prior_adrs[rel_posix] = h_row
            else:
                ex_unfilled = (
                    ADR_UNFILLED_TOUCHPOINTS_STUB in existing.touchpoints
                    or "[ADR_DRIFT:" in existing.touchpoints
                )
                rt_clean = (
                    ADR_UNFILLED_TOUCHPOINTS_STUB not in h_row.touchpoints
                    and "[ADR_DRIFT:" not in h_row.touchpoints
                )
                if ex_unfilled and rt_clean:
                    prior_adrs[rel_posix] = h_row
    return prior_adrs


def merge_harvested_adr_rows(
    adr_records: Sequence[ADRRecord],
    shard_states: Dict[str, HarvestedShardState],
    ack_targets: Optional[Set[str]] = None,
    root_manifest_name: str = "TOKENME.txt",
    decisions_shard_name: str = DECISIONS_SHARD_FILENAME,
) -> None:
    """Merge Tier-1 ADR metadata with cached manifest touchpoints and lock [ADR_DRIFT] on body edits."""
    prior_adrs = _collect_harvested_adr_map(
        shard_states,
        root_manifest_name=root_manifest_name,
        decisions_shard_name=decisions_shard_name,
    )
    for adr in adr_records:
        if adr.canonical_status in ("Superseded", "Deprecated"):
            adr.has_adr_drift = False
            continue
        if adr.has_tier1_touchpoints and adr.scraped_touchpoints is not None:
            adr.effective_touchpoints = adr.scraped_touchpoints
            adr.has_adr_drift = False
            continue
        prior = prior_adrs.get(adr.rel_posix)
        if prior is None:
            adr.effective_touchpoints = ADR_UNFILLED_TOUCHPOINTS_STUB
            adr.has_adr_drift = False
            continue
        prior_drift, bare_tp = strip_adr_drift_prefix(prior.touchpoints)
        if adr.canonical_status == "Unknown" and prior.status in _VALID_CANONICAL_ADR_STATUSES:
            adr.canonical_status = prior.status
            if adr.canonical_status in ("Superseded", "Deprecated"):
                adr.effective_touchpoints = (
                    f"[INACTIVE -> ADR-{adr.superseded_by}]" if adr.superseded_by else "[INACTIVE]"
                )
                adr.has_adr_drift = False
                continue
        if adr.lineage == "-" and prior.lineage and prior.lineage != "-":
            adr.lineage = prior.lineage
        if (
            not bare_tp
            or bare_tp == "-"
            or ADR_UNFILLED_TOUCHPOINTS_STUB in bare_tp
            or bare_tp.startswith("[INACTIVE")
            or any(tok in bare_tp for tok in UNFILLED_ROLE_PLACEHOLDERS)
        ):
            adr.effective_touchpoints = ADR_UNFILLED_TOUCHPOINTS_STUB
            adr.has_adr_drift = False
            continue
        if ack_targets and adr.rel_posix in ack_targets:
            adr.effective_touchpoints = bare_tp
            adr.has_adr_drift = False
            continue
        live_h = adr.leaf_hash.lower()
        prior_h = prior.hash_8hex.lower()
        if prior_h == live_h:
            if prior_drift is not None:
                adr.effective_touchpoints = f"[ADR_DRIFT: {prior_drift[0]}->{live_h}] {bare_tp}"
                adr.has_adr_drift = True
            else:
                adr.effective_touchpoints = bare_tp
                adr.has_adr_drift = False
        else:
            orig_h = prior_drift[0].lower() if prior_drift is not None else prior_h
            if live_h == orig_h:
                adr.effective_touchpoints = bare_tp
                adr.has_adr_drift = False
            else:
                adr.effective_touchpoints = f"[ADR_DRIFT: {orig_h}->{live_h}] {bare_tp}"
                adr.has_adr_drift = True


def validate_adr_touchpoints_cell(
    rel_posix: str,
    status: str,
    raw_touchpoints: str,
    max_bytes: int = DEFAULT_ADR_TOUCHPOINTS_MAX_BYTES,
) -> Optional[Tuple[str, str]]:
    """Enforce noun-only ADR touchpoint coordinates, arity/byte bounds, and inactive compaction rules."""
    tp = raw_touchpoints.strip()
    if status in ("Superseded", "Deprecated"):
        if _RE_INACTIVE_TP.fullmatch(tp):
            return None
        return (
            "ADR_TOUCHPOINT_GRAMMAR",
            f"Inactive ADR `{rel_posix}` must carry `[INACTIVE]` or `[INACTIVE -> ADR-NNN]`, got `{tp}`.",
        )
    if tp.startswith("[ADR_DRIFT:") or "[ADR_DRIFT:" in tp:
        return ("ADR_DRIFT", f"Unacknowledged `[ADR_DRIFT]` on `{rel_posix}`: `{tp}`.")
    if (
        not tp
        or tp == "-"
        or ADR_UNFILLED_TOUCHPOINTS_STUB in tp
        or any(tok in tp for tok in UNFILLED_ROLE_PLACEHOLDERS)
    ):
        return (
            "UNFILLED_ADR_TOUCHPOINTS",
            f"Active ADR `{rel_posix}` has unfilled touchpoints `{tp or '-'}`.",
        )
    if ";" in tp or ":" in tp or ". " in tp or tp.endswith("."):
        return (
            "ADR_TOUCHPOINT_GRAMMAR",
            f"Forbidden sentence punctuation (`. `, trailing `.`, `:`, or `;`) in `{rel_posix}` touchpoints `{tp}`.",
        )
    tp_bytes = utf8_byte_len(tp)
    if tp_bytes > max_bytes:
        return (
            "ADR_TOUCHPOINT_GRAMMAR",
            f"`{rel_posix}` touchpoints length ({tp_bytes} B) exceeds {max_bytes} B ceiling.",
        )
    raw_items = tp.split(",")
    if not (1 <= len(raw_items) <= ADR_TOUCHPOINT_MAX_ITEMS) or any(not seg.strip() for seg in raw_items):
        return (
            "ADR_TOUCHPOINT_GRAMMAR",
            f"`{rel_posix}` touchpoints must contain 1..{ADR_TOUCHPOINT_MAX_ITEMS} non-empty comma-separated coordinates.",
        )
    for seg in raw_items:
        item = seg.strip()
        if len(item) >= 2 and item.startswith("`") and item.endswith("`"):
            item = item[1:-1].strip()
        if not item or utf8_byte_len(item) > ADR_TOUCHPOINT_ITEM_MAX_BYTES:
            return (
                "ADR_TOUCHPOINT_GRAMMAR",
                f"`{rel_posix}` touchpoint item `{item}` exceeds {ADR_TOUCHPOINT_ITEM_MAX_BYTES} B limit.",
            )
        words = item.split()
        if len(words) >= 2 and words[0].lower().rstrip(".,;:") in FORBIDDEN_ADR_SUMMARY_VERBS:
            return (
                "ADR_TOUCHPOINT_PROSE_DETECTED",
                f"`{rel_posix}` touchpoint `{item}` begins with prohibited summary verb `{words[0]}`.",
            )
        if not _RE_SECTION_BANNER_TOKEN.fullmatch(item) and len(words) > ADR_TOUCHPOINT_ITEM_MAX_TOKENS:
            return (
                "ADR_TOUCHPOINT_GRAMMAR",
                f"`{rel_posix}` touchpoint `{item}` has {len(words)} whitespace tokens (max {ADR_TOUCHPOINT_ITEM_MAX_TOKENS}).",
            )
    return None


def _scan_shard_lines(
    rel_shard: str,
    lines: Sequence[str],
    collect_root_tables: bool = False,
    collect_check_gates: bool = False,
) -> HarvestedShardState:
    st = HarvestedShardState(rel_shard_posix=rel_shard)
    section = ""
    n_lines = len(lines)
    bootstrap_skip_until = 0

    for idx, raw_line in enumerate(lines, start=1):
        stripped = raw_line.strip()
        if stripped.startswith("# === ["):
            if stripped.startswith("# === [PURPOSE] ==="):
                section = "PURPOSE"
                st.has_purpose_section = True
            elif stripped.startswith("# === [TOPOLOGY] ==="):
                section = "TOPOLOGY"
                st.has_topology_section = True
            elif stripped.startswith("# === [FILES] ==="):
                section = "FILES"
            elif stripped.startswith("# === [ADRS] ==="):
                section = "ADRS"
            elif collect_root_tables and stripped.startswith("# === [SHARDS] ==="):
                section = "SHARDS"
            else:
                section = "OTHER"
            continue

        # Why: Short-circuit ADR_TOUCHPOINTS bootstrap comments so they route to Exit 1 instead of Exit 2 TOPOLOGY fatal markers.
        if stripped.startswith("# [BOOTSTRAP_REQUIRED") and "ADR_TOUCHPOINTS" in stripped:
            st.has_adr_bootstrap_header = True
            continue

        if collect_check_gates:
            for marker in _CHECK_FATAL_MARKERS:
                if marker in raw_line:
                    st.check_marker_hits.append((idx, marker))
            if "[BUDGET_EXCEEDED:" in raw_line:
                st.legacy_budget_any_lines.append(idx)
            if "[SIG_DRIFT:" in raw_line:
                st.sig_drift_lines.append(idx)

        if stripped.startswith("# [BOOTSTRAP_REQUIRED"):
            if stripped.startswith("# [BOOTSTRAP_REQUIRED:") and idx > bootstrap_skip_until:
                end_line = idx
                block_id = "PURPOSE" if "POPULATE_PURPOSE" in stripped else "TOPOLOGY"
                while (
                    end_line < n_lines
                    and lines[end_line].strip()
                    and not lines[end_line].strip().startswith("# === [")
                ):
                    end_line += 1
                st.bootstrap_blocks.append((idx, end_line, block_id, stripped))
                bootstrap_skip_until = end_line
            continue

        if stripped.startswith("# [STALE_EDGE:") or stripped.startswith("# [SIG_DRIFT:"):
            st.directive_alerts.append((idx, stripped))
            if section == "TOPOLOGY":
                st.topology_entries.append((idx, stripped))
            continue

        if stripped.startswith("# [BUDGET_EXCEEDED:"):
            st.legacy_budget_lines.append((idx, section, stripped))
            if section == "TOPOLOGY":
                st.topology_entries.append((idx, stripped))
            continue

        if section == "PURPOSE":
            if stripped and not stripped.startswith("#"):
                st.purpose_entries.append((idx, stripped))
        elif section == "TOPOLOGY":
            if stripped:
                st.topology_entries.append((idx, stripped))
        elif section == "FILES":
            h_row = parse_files_table_row(stripped, rel_shard, idx)
            if h_row is not None:
                if collect_check_gates:
                    st.file_rows.append(h_row)
                else:
                    st.rows[h_row.rel_path] = h_row
        elif section == "ADRS":
            if stripped.startswith("#"):
                m_ptr = _RE_DECISIONS_PTR.match(stripped)
                if m_ptr:
                    st.decisions_ptr_target = m_ptr.group(1)
                    st.decisions_ptr = (int(m_ptr.group(2)), int(m_ptr.group(3)))
                continue
            h_adr = parse_adr_table_row(stripped, rel_shard, idx)
            if h_adr is not None:
                st.adr_rows.append(h_adr)
                st.adr_row_map[h_adr.rel_posix] = h_adr
            elif collect_root_tables and stripped.startswith("|") and stripped.endswith("|"):
                cells = [c.strip() for c in stripped[1:-1].split("|")]
                if len(cells) >= 5 and cells[0] and not cells[0].startswith(":---") and cells[0].lower() != "record id":
                    st.adr_entries.add((cells[3], cells[4]))
        elif collect_root_tables and section == "SHARDS":
            if stripped.startswith("|") and stripped.endswith("|"):
                cells = [c.strip() for c in stripped[1:-1].split("|")]
                if cells and not cells[0].startswith(":---"):
                    if len(cells) >= 6 and cells[1].startswith("`./"):
                        st.shard_roots[cells[1]] = cells[5]

    return st


def harvest_existing_shards(
    root: Path,
    shard_paths: Optional[Sequence[Path]] = None,
    preloaded_texts: Optional[Dict[str, str]] = None,
) -> Tuple[Dict[str, HarvestedShardState], Dict[str, HarvestedRow]]:
    shard_states: Dict[str, HarvestedShardState] = {}
    all_rows: Dict[str, HarvestedRow] = {}

    targets = shard_paths if shard_paths is not None else find_existing_tokenme_shards(root)
    for shard_path in targets:
        rel_shard = shard_path.relative_to(root).as_posix()
        raw_text = preloaded_texts.get(rel_shard) if preloaded_texts is not None else None
        if raw_text is None:
            try:
                raw_text = shard_path.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue
        lines = raw_text.splitlines()

        st = _scan_shard_lines(rel_shard, lines)
        st.is_atomic_monolith = bool(ATOMIC_MONOLITH_PATTERN.search(raw_text))
        all_rows.update(st.rows)
        shard_states[rel_shard] = st
    return shard_states, all_rows


def strip_sig_drift_prefix(role_summary: str) -> Tuple[Optional[Tuple[str, str]], str]:
    """Extract optional (orig_s0, prev_s1) drift tuple and return the clean role summary."""
    s = role_summary.strip()
    if not s.startswith("[SIG_DRIFT:"):
        return None, s
    m = RE_INLINE_SIG_DRIFT.match(s)
    if not m:
        return None, s
    return (m.group(1).lower(), m.group(2).lower()), s[m.end() :].strip()


def _strip_role_prefixes(
    text: str, sanitize_pipes: bool = False
) -> Tuple[Optional[Tuple[str, str]], str]:
    cleaned = text.replace("|", ";").strip() if sanitize_pipes else text.strip()
    if cleaned.startswith("[BUDGET_EXCEEDED:"):
        cleaned = RE_LEGACY_FILE_BUDGET_PREFIX.sub("", cleaned).strip()
    prior_drift, bare_role = strip_sig_drift_prefix(cleaned)
    if bare_role.startswith("[BUDGET_EXCEEDED:"):
        bare_role = RE_LEGACY_FILE_BUDGET_PREFIX.sub("", bare_role).strip()
    return prior_drift, bare_role


def _hash_ovrd_clean(text: str) -> str:
    norm = " ".join(text.split())
    return hashlib.sha256(f"TOKENME_OVRD_V1:{norm}".encode("utf-8")).hexdigest()[:STRUCT_SIG_HASH_LEN]


def normalize_for_ovrd(text: str) -> str:
    _, cleaned = _strip_role_prefixes(text)
    if "[+why]" in cleaned:
        cleaned = RE_WHY_BADGE.sub("", cleaned)
    if "[#sig:" in cleaned:
        cleaned = RE_SIG_TAG.sub("", cleaned)
    if "[#ovrd:" in cleaned:
        cleaned = RE_OVRD_TAG.sub("", cleaned)
    return " ".join(cleaned.split())


def compute_ovrd_sig(text: str) -> str:
    return _hash_ovrd_clean(normalize_for_ovrd(text))


def _resolve_shard_tier(rel_shard: str, has_child_shards: bool) -> str:
    if rel_shard not in ("TOKENME.txt", LOCAL_ROOT_MANIFEST_NAME):
        return "DOMAIN_SHARD"
    return "ROOT_ROUTER" if has_child_shards else "MONOLITHIC_MANIFEST"


def _normalize_repo_rel_path(root: Path, raw_path: str) -> Optional[str]:
    norm_p = Path(raw_path)
    if norm_p.is_absolute():
        try:
            return norm_p.resolve().relative_to(root).as_posix()
        except ValueError:
            return None
    rel = raw_path.replace("\\", "/")
    while rel.startswith("./"):
        rel = rel.removeprefix("./")
    return rel.lstrip("/")


def _parse_topology_block_lines(
    entries: Sequence[Union[str, Tuple[int, str]]],
) -> Tuple[List[Tuple[int, str]], List[Tuple[int, str]]]:
    edges: List[Tuple[int, str]] = []
    ovrds: List[Tuple[int, str]] = []
    for item in entries:
        if isinstance(item, tuple):
            line_no, raw_line = item
        else:
            line_no, raw_line = 0, item
        stripped = raw_line.strip()
        if not stripped:
            continue
        if stripped.startswith("#"):
            if "[#ovrd:" in stripped:
                m_ov_line = RE_TOPOLOGY_OVRD_LINE.match(stripped)
                if m_ov_line:
                    ovrds.append((line_no, m_ov_line.group(1).lower()))
            continue
        if "[#ovrd:" in stripped:
            for m_in_ov in RE_OVRD_TAG.finditer(stripped):
                ovrds.append((line_no, m_in_ov.group(1).lower()))
            edge_clean = RE_OVRD_TAG.sub("", stripped).strip()
        else:
            edge_clean = stripped
        if edge_clean:
            edges.append((line_no, edge_clean))
    return edges, ovrds


def _extract_purpose_state(
    entries: Sequence[Union[str, Tuple[int, str]]],
    compute_expected_always: bool = False,
) -> Tuple[List[str], str, int, str, List[Tuple[int, str]], bool]:
    ovrds: List[Tuple[int, str]] = []
    cleaned: List[str] = []
    for item in entries[:3]:
        if isinstance(item, tuple):
            ln_no, s = item
        else:
            ln_no, s = 0, item
        if "[#ovrd:" in s:
            for m_ov in RE_OVRD_TAG.finditer(s):
                ovrds.append((ln_no, m_ov.group(1).lower()))
            s = RE_OVRD_TAG.sub("", s)
        if "[#sig:" in s:
            s = RE_SIG_TAG.sub("", s)
        cleaned.append(s.strip())
    joined = "\n".join(cleaned)
    expected = _hash_ovrd_clean(joined) if (ovrds or compute_expected_always) else ""
    valid = len(ovrds) == 1 and ovrds[0][1] == expected
    return cleaned, joined, utf8_byte_len(joined), expected, ovrds, valid


def _verify_file_role_ovrd(
    role_summary: str,
    compute_expected_always: bool = False,
) -> Tuple[Optional[Tuple[str, str]], str, str, List[str], bool]:
    prior_drift, bare_role = _strip_role_prefixes(role_summary, sanitize_pipes=True)
    if "[+why]" in bare_role:
        bare_role = RE_WHY_BADGE.sub("", bare_role).strip()
    if "[#ovrd:" in bare_role:
        row_ovrds = [m.group(1).lower() for m in RE_OVRD_TAG.finditer(bare_role)]
        prose_only = RE_OVRD_TAG.sub("", bare_role).strip()
    else:
        row_ovrds = []
        prose_only = bare_role
    if not row_ovrds and not compute_expected_always:
        return prior_drift, prose_only, "", [], False
    clean_for_sig = RE_SIG_TAG.sub("", prose_only) if "[#sig:" in prose_only else prose_only
    expected = _hash_ovrd_clean(clean_for_sig)
    valid = len(row_ovrds) == 1 and row_ovrds[0] == expected
    return prior_drift, prose_only, expected, row_ovrds, valid


def _extract_topology_ovrd_state(
    topology_edges: Sequence[Union[str, Tuple[int, str]]],
    topology_ovrds: Sequence[Tuple[int, str]],
    compute_expected_always: bool = False,
) -> Tuple[List[str], int, str, bool]:
    bare_edges = [
        RE_SIG_TAG.sub("", edge_txt).strip() if "[#sig:" in edge_txt else edge_txt
        for edge_txt in (e[1] if isinstance(e, tuple) else e for e in topology_edges)
    ]
    payload = "\n".join(bare_edges)
    if bare_edges and (topology_ovrds or compute_expected_always):
        expected = _hash_ovrd_clean(payload)
    else:
        expected = ""
    valid = bool(bare_edges) and len(topology_ovrds) == 1 and topology_ovrds[0][1] == expected
    return bare_edges, utf8_byte_len(payload), expected, valid


def _inspect_shard_blocks(
    st: HarvestedShardState, tier_spec: StateTierSpec
) -> _BlockInspectionFindings:
    invalid_ovrds: List[Tuple[str, int, str]] = []
    budget_overages: List[Tuple[str, str, str]] = []

    if st.purpose_entries and not any("[BOOTSTRAP_REQUIRED" in ln for _, ln in st.purpose_entries):
        _, _, p_bytes, p_expected, p_ovrds, p_valid_ovrd = _extract_purpose_state(st.purpose_entries)
        if p_ovrds and not p_valid_ovrd:
            bad_p = [item for item in p_ovrds if item[1] != p_expected] or p_ovrds[1:]
            for ov_ln_no, tag in bad_p:
                invalid_ovrds.append(("PURPOSE", ov_ln_no, tag))
        if p_bytes > tier_spec.purpose_max_bytes and not p_valid_ovrd:
            p_anchor = (
                f"Lines {st.purpose_entries[0][0]}-{st.purpose_entries[-1][0]}"
                if len(st.purpose_entries) > 1
                else f"Line {st.purpose_entries[0][0]}"
            )
            budget_overages.append(
                ("PURPOSE", p_anchor, f"is {p_bytes} B > {tier_spec.purpose_max_bytes} B ceiling.")
            )

    topology_edges, topology_ovrds = _parse_topology_block_lines(st.topology_entries)
    if topology_edges or topology_ovrds:
        bare_edges, t_bytes, t_expected, t_valid_ovrd = _extract_topology_ovrd_state(
            topology_edges, topology_ovrds
        )
        if topology_ovrds and not t_valid_ovrd:
            bad_t = [item for item in topology_ovrds if item[1] != t_expected] or topology_ovrds[1:]
            for ov_ln_no, tag in bad_t:
                invalid_ovrds.append(("TOPOLOGY", ov_ln_no, tag))
        if (
            topology_edges
            and (len(bare_edges) > tier_spec.topology_max_edges or t_bytes > tier_spec.topology_max_bytes)
            and not t_valid_ovrd
        ):
            t_anchor = (
                f"Lines {topology_edges[0][0]}-{topology_edges[-1][0]}"
                if len(topology_edges) > 1
                else f"Line {topology_edges[0][0]}"
            )
            budget_overages.append(
                (
                    "TOPOLOGY",
                    t_anchor,
                    f"has {len(bare_edges)} edges ({t_bytes} B); "
                    f"ceiling is {tier_spec.topology_max_edges} edges ({tier_spec.topology_max_bytes} B).",
                )
            )

    return _BlockInspectionFindings(invalid_ovrds=invalid_ovrds, budget_overages=budget_overages)


def _format_unpopulated_symbols_advisory(paths: List[str]) -> str:
    preview = ", ".join(paths[:4]) + (
        f" (+{len(paths) - 4} more)" if len(paths) > 4 else ""
    )
    return (
        f"[ADVISORY: UNPOPULATED_SYMBOLS] {len(paths)} non-Python file(s) carry "
        f"[AGENT_POPULATE_SYMBOLS] in Column 4 ({preview}). Populate syms=[...] or keys=[...] "
        f"if referenced by [TOPOLOGY] anchors."
    )


def _is_allowed_manifest_endpoint(
    file_path: str, *, allow_local_manifests: bool = False
) -> bool:
    name = file_path.replace("\\", "/").rsplit("/", 1)[-1]
    if not (name.startswith("TOKENME") and name.endswith(".txt")):
        return False
    if is_local_overlay_manifest(name):
        return allow_local_manifests
    return True


def _anchor_exists(
    file_path: str,
    sym: str,
    workspace_sig_map: Dict[str, Dict[str, str]],
    allow_local_manifests: bool = False,
) -> bool:
    return _is_allowed_manifest_endpoint(
        file_path, allow_local_manifests=allow_local_manifests
    ) or (sym in workspace_sig_map.get(file_path, {}))


def merge_harvested_rows_and_hydrate_symbols(
    records: List[FileRecord],
    all_rows: Dict[str, HarvestedRow],
    workspace_sig_map: Dict[str, Dict[str, str]],
    advisories: Optional[List[str]] = None,
    ack_targets: Optional[Set[str]] = None,
) -> None:
    """Preserve valid Column 4 syms/keys, hydrate workspace_sig_map, and lock [SIG_DRIFT: s0->s1] on structural edits."""
    unpopulated_non_py: List[str] = []

    for rec in records:
        h = all_rows.get(rec.rel_path)

        if rec.ast_signature_str == "[AGENT_POPULATE_SYMBOLS]":
            if h and h.ast_signature and h.ast_signature != "[AGENT_POPULATE_SYMBOLS]":
                clean_col4 = sanitize_table_code_cell(h.ast_signature)
                m_syms = RE_AGENT_DECLARED_SYMS.match(clean_col4)
                if m_syms:
                    rec.ast_signature_str = clean_col4
                    raw_tokens = [
                        t.strip() for t in m_syms.group("body_list").split(",") if t.strip()
                    ]
                    sig_bucket = workspace_sig_map.setdefault(rec.rel_path, {"*": rec.struct_sig})
                    for tok in raw_tokens:
                        if tok.lower() not in {"none", "side-effect", "side-effect-only"}:
                            sig_bucket[tok] = rec.struct_sig
                else:
                    if advisories is not None:
                        advisories.append(
                            f"[WARN: INVALID_COL4_SYNTAX] '{rec.rel_path}' had invalid Column 4 "
                            f"'{h.ast_signature}'; expected syms=[...] or keys=[...]. Resetting stub."
                        )
                    unpopulated_non_py.append(rec.rel_path)
            else:
                unpopulated_non_py.append(rec.rel_path)

        if not h:
            continue

        if any(tok in h.role_summary for tok in UNFILLED_ROLE_PLACEHOLDERS):
            continue

        prior_drift, prose_only, expected_ovrd, ovrd_tags, has_valid_ovrd = _verify_file_role_ovrd(
            h.role_summary
        )
        if ovrd_tags:
            if has_valid_ovrd:
                bare_role = f"{prose_only} [#ovrd:{expected_ovrd}]"
            else:
                bad_tag = next((t for t in ovrd_tags if t != expected_ovrd), ovrd_tags[0])
                bare_role = prose_only
                if advisories is not None:
                    advisories.append(
                        f"[WARN: INVALID_OVRD_STRIPPED] '{rec.rel_path}' had invalid/stale [#ovrd:{bad_tag}]; lock stripped."
                    )
        else:
            bare_role = prose_only

        if advisories is not None and not has_valid_ovrd:
            role_bytes = utf8_byte_len(prose_only)
            if role_bytes > rec.b_hard:
                advisories.append(
                    f"[WARN: BUDGET_OVERAGE] '{rec.rel_path}' role summary is {role_bytes} B > {rec.b_hard} B ceiling (target <={rec.b_target} B)."
                )

        if ack_targets and rec.rel_path in ack_targets:
            rec.role_summary = bare_role
            continue

        s0 = h.struct_sig.lower()
        s1 = rec.struct_sig.lower()

        if prior_drift is not None:
            orig_s0, _prev_s1 = prior_drift
            if s1 == orig_s0:
                rec.role_summary = bare_role
            else:
                rec.role_summary = f"[SIG_DRIFT: {orig_s0}->{s1}] {bare_role}"
        else:
            if s0 == s1 or s0 == "000000":
                rec.role_summary = bare_role
            else:
                rec.role_summary = f"[SIG_DRIFT: {s0}->{s1}] {bare_role}"

    if unpopulated_non_py and advisories is not None:
        advisories.append(_format_unpopulated_symbols_advisory(unpopulated_non_py))


# --- ADR-011 & ADR-016 Purpose & Topology Validation & Locking ---

def render_and_lock_purpose_block(
    tier_id: str,
    existing_purpose_lines: Sequence[Union[str, Tuple[int, str]]],
    default_runtime_str: str,
    scope_label: str,
    advisories: Optional[List[str]] = None,
    shard_rel_posix: str = "TOKENME.txt",
    cfg: Optional[EffectiveConfig] = None,
) -> List[str]:
    active_cfg = cfg if cfg is not None else DEFAULT_EFFECTIVE_CONFIG
    spec = active_cfg.archetypes.state_tiers[tier_id]
    out: List[str] = ["# === [PURPOSE] ==="]

    if not existing_purpose_lines or any(
        "[BOOTSTRAP_REQUIRED" in (item[1] if isinstance(item, tuple) else item)
        for item in existing_purpose_lines
    ):
        out.append(
            f"# [BOOTSTRAP_REQUIRED: POPULATE_PURPOSE | SCOPE={scope_label} | MAX_BYTES={spec.purpose_max_bytes} | "
            "Write 3 lines: SYSTEM:, BOUNDARY:, RUNTIME: then run `python tokenme-sync.py` to lock [#sig] and self-consume this prompt]"
        )
        out.append("SYSTEM: [BOOTSTRAP_REQUIRED]")
        out.append("BOUNDARY: [BOOTSTRAP_REQUIRED]")
        out.append(f"RUNTIME: {default_runtime_str}")
        out.append("")
        return out

    cleaned, joined, byte_len, expected_ovrd, ovrd_entries, has_valid_ovrd = _extract_purpose_state(
        existing_purpose_lines
    )
    sig = short_sig_hex(joined)
    if ovrd_entries and not has_valid_ovrd:
        bad_tag = next((t for _, t in ovrd_entries if t != expected_ovrd), ovrd_entries[0][1])
        if advisories is not None:
            advisories.append(
                f"[WARN: INVALID_OVRD_STRIPPED] {shard_rel_posix}:[PURPOSE] had invalid/stale [#ovrd:{bad_tag}]; lock stripped."
            )
    if byte_len > spec.purpose_max_bytes and not has_valid_ovrd and advisories is not None:
        advisories.append(
            f"[WARN: BUDGET_OVERAGE] {shard_rel_posix}:[PURPOSE] is {byte_len} B > {spec.purpose_max_bytes} B ceiling."
        )
    for idx, l in enumerate(cleaned):
        if idx == len(cleaned) - 1:
            if has_valid_ovrd:
                out.append(f"{l} [#sig:{sig}] [#ovrd:{expected_ovrd}]")
            else:
                out.append(f"{l} [#sig:{sig}]")
        else:
            out.append(l)
    out.append("")
    return out


def validate_and_lock_topology_block(
    tier_id: str,
    existing_topology_lines: Sequence[Union[str, Tuple[int, str]]],
    workspace_sig_map: Dict[str, Dict[str, str]],
    scope_label: str,
    advisories: Optional[List[str]] = None,
    shard_rel_posix: str = "TOKENME.txt",
    cfg: Optional[EffectiveConfig] = None,
    allow_local_manifests: bool = False,
) -> List[str]:
    active_cfg = cfg if cfg is not None else DEFAULT_EFFECTIVE_CONFIG
    spec = active_cfg.archetypes.state_tiers[tier_id]
    out: List[str] = ["# === [TOPOLOGY] ==="]

    raw_edge_entries, ovrd_entries = _parse_topology_block_lines(existing_topology_lines)

    if not raw_edge_entries:
        if ovrd_entries and advisories is not None:
            advisories.append(
                f"[WARN: INVALID_OVRD_STRIPPED] {shard_rel_posix}:[TOPOLOGY] had invalid/stale [#ovrd:{ovrd_entries[0][1]}]; lock stripped."
            )
        out.append(
            f"# [BOOTSTRAP_REQUIRED: POPULATE_TOPOLOGY | SCOPE={scope_label} | "
            f"TARGET_EDGES={spec.topology_min_edges}..{spec.topology_max_edges} | MAX_BYTES={spec.topology_max_bytes} | "
            "Format: `<src_file>::<anchor> -> <dst_file>::<anchor> : <mechanism>`]"
        )
        out.append("")
        return out

    valid_rendered: List[str] = []
    bare_edges: List[str] = []
    for _, line in raw_edge_entries:
        m = RE_TOPOLOGY_EDGE.match(line)
        if not m:
            out.append(f"# [STALE_EDGE: Malformed topology edge syntax: {line}]")
            out.append(line)
            continue

        src_f, src_s = m.group("src_file"), m.group("src_sym")
        dst_f, dst_s = m.group("dst_file"), m.group("dst_sym")
        mech = m.group("mech").strip()
        old_sig = m.group("sig")

        src_map = workspace_sig_map.get(src_f, {})
        dst_map = workspace_sig_map.get(dst_f, {})

        # Allow TOKENME*.txt section targets
        src_sig = (
            "tokenme"
            if _is_allowed_manifest_endpoint(src_f, allow_local_manifests=allow_local_manifests)
            else src_map.get(src_s)
        )
        dst_sig = (
            "tokenme"
            if _is_allowed_manifest_endpoint(dst_f, allow_local_manifests=allow_local_manifests)
            else dst_map.get(dst_s)
        )

        if src_sig is None or dst_sig is None:
            missing = f"{src_f}::{src_s}" if src_sig is None else f"{dst_f}::{dst_s}"
            out.append(f"# [STALE_EDGE: Anchor '{missing}' missing from workspace AST/structure. Update or remove edge.]")
            out.append(line)
            continue

        bare_edge = f"{src_f}::{src_s} -> {dst_f}::{dst_s} : {mech}"
        bare_edges.append(bare_edge)
        live_edge_sig = short_sig_hex(f"{src_f}::{src_s}={src_sig}->{dst_f}::{dst_s}={dst_sig}")
        if old_sig and old_sig.lower() != live_edge_sig.lower():
            out.append(
                f"# [SIG_DRIFT: Structural signature shifted ({old_sig} -> {live_edge_sig}). "
                "Verify edge accuracy, then run `--ack` or delete [#sig:old] to re-lock.]"
            )
            valid_rendered.append(f"{bare_edge} [#sig:{old_sig}]")
        else:
            valid_rendered.append(f"{bare_edge} [#sig:{live_edge_sig}]")

    _, total_bytes, expected_ovrd, has_valid_ovrd = _extract_topology_ovrd_state(
        bare_edges, ovrd_entries
    )
    if ovrd_entries and not has_valid_ovrd and advisories is not None:
        bad_tag = next((t for _, t in ovrd_entries if t != expected_ovrd), ovrd_entries[0][1])
        advisories.append(
            f"[WARN: INVALID_OVRD_STRIPPED] {shard_rel_posix}:[TOPOLOGY] had invalid/stale [#ovrd:{bad_tag}]; lock stripped."
        )

    out.extend(valid_rendered)
    if has_valid_ovrd:
        out.append(f"# [#ovrd:{expected_ovrd}]")
    if (
        (len(valid_rendered) > spec.topology_max_edges or total_bytes > spec.topology_max_bytes)
        and not has_valid_ovrd
        and advisories is not None
    ):
        advisories.append(
            f"[WARN: BUDGET_OVERAGE] {shard_rel_posix}:[TOPOLOGY] has {len(valid_rendered)} edges ({total_bytes} B); "
            f"ceiling is {spec.topology_max_edges} edges ({spec.topology_max_bytes} B)."
        )
    out.append("")
    return out

# --- ADR-016 HC-01 Section Renderers ---

def render_merkle_header_block(
    adr_count: int,
    state_root: str = "PENDING",
    state_root_key: str = "STATE_ROOT",
) -> List[str]:
    return [
        f"# TOKENME_VERSION: {SPEC_VERSION}",
        f"# {state_root_key}: {state_root}",
        f"# ADR_COUNT: {adr_count}",
        "",
    ]


def _render_adr_row(adr: ADRRecord) -> str:
    return (
        f"{adr.rel_posix} | {adr.leaf_hash} | {adr.canonical_status} | "
        f"{adr.lineage} | {adr.effective_touchpoints}"
    )


def _is_pinned_adr(adr: ADRRecord, pinned_set: FrozenSet[str]) -> bool:
    if adr.canonical_status == "Proposed":
        return True
    if not pinned_set:
        return False
    if adr.record_id.upper() in pinned_set:
        return True
    m = _RE_SELF_ADR_DIGITS.match(adr.record_id.strip())
    if m and f"ADR-{m.group(1).upper()}" in pinned_set:
        return True
    return False


def render_adr_section(
    adr_records: Sequence[ADRRecord],
    max_tp_bytes: int = DEFAULT_ADR_TOUCHPOINTS_MAX_BYTES,
) -> List[str]:
    if not adr_records:
        return []
    out: List[str] = ["# === [ADRS] ==="]
    if any(
        a.canonical_status not in ("Superseded", "Deprecated")
        and a.effective_touchpoints == ADR_UNFILLED_TOUCHPOINTS_STUB
        for a in adr_records
    ):
        out.append(
            f"# [BOOTSTRAP_REQUIRED: ADR_TOUCHPOINTS | Populate noun-only coordinates (1..8 comma-separated items, <={max_tp_bytes} B, <=3 tokens/item, zero prose verbs) for [AGENT_POPULATE_TOUCHPOINTS] rows, then run 'python tokenme-sync.py --sync']"
        )
    out.append("# path | hash_8hex | status | lineage | touchpoints")
    for adr in adr_records:
        out.append(_render_adr_row(adr))
    out.append("")
    return out


_FILES_TABLE_HEADER: Tuple[str, ...] = (
    "# === [FILES] ===",
    "| Path & Span | Archetype & Budget | Hash (`content:struct`) | Deterministic AST / Structural Signature | Declarative Role & Invariants |",
    "| :--- | :--- | :--- | :--- | :--- |",
)
_FILES_TABLE_HEADER_BYTES = utf8_byte_len("\n".join(_FILES_TABLE_HEADER)) + 1


def _render_file_table_row(rec: FileRecord) -> str:
    """Render a 5-column # === [FILES] === row, appending [+why] outside budget/ovrd locks when badged."""
    # Why: Never append [+why] onto unfilled [BOOTSTRAP_REQUIRED] cells so exact placeholder checks still match.
    if rec.is_opaque and rec.opaque_info:
        span_tag = "[COLD_PAYLOAD]" if rec.opaque_info.is_cold_payload else "[INLINE_ASSET]"
    else:
        span_tag = f"[L1-L{rec.line_count}]"

    drift_pair, bare_role = _strip_role_prefixes(rec.role_summary, sanitize_pipes=True)
    if "[+why]" in bare_role:
        bare_role = RE_WHY_BADGE.sub("", bare_role).strip()
    if drift_pair is not None:
        role_clean = f"[SIG_DRIFT: {drift_pair[0]}->{drift_pair[1]}] {bare_role}"
    else:
        role_clean = bare_role
    if rec.has_why_sidecar and not any(tok in bare_role for tok in UNFILLED_ROLE_PLACEHOLDERS):
        role_clean = f"{role_clean} [+why]"

    hash_cell = f"{rec.content_hash}:{rec.struct_sig}"
    ast_clean = sanitize_table_code_cell(rec.ast_signature_str)
    return (
        f"| `{rec.rel_path}` `{span_tag}` | `{rec.archetype}` (<={rec.b_hard} B) | "
        f"`{hash_cell}` | `{ast_clean}` | {role_clean} |"
    )


def render_files_table_section(
    records: List[FileRecord], row_cache: Optional[Dict[str, str]] = None
) -> List[str]:
    """ADR-016 HC-01: Unified 5-Column GFM Pipe Table for # === [FILES] ===."""
    if not records:
        return []
    out: List[str] = list(_FILES_TABLE_HEADER)
    if row_cache is not None:
        for rec in records:
            cached = row_cache.get(rec.rel_path)
            out.append(cached if cached is not None else _render_file_table_row(rec))
    else:
        for rec in records:
            out.append(_render_file_table_row(rec))
    out.append("")
    return out


def render_quarantine_section(quarantine_log: List[QuarantineEntry]) -> List[str]:
    if not quarantine_log:
        return []
    out: List[str] = [
        "# === [QUARANTINE] ===",
        "| File / Path | Isolation Reason |",
        "| :--- | :--- |",
    ]
    for q in quarantine_log[:40]:
        out.append(f"| `{q.rel_path}` | `{q.reason}` |")
    out.append("")
    return out


# --- ADR-012, ADR-013 & ADR-016 HC-04 / HC-06 Hop-Distance Sharding & Compaction ---

def _estimate_root_manifest_lines(
    n_unsharded: int,
    n_adrs: int,
    n_shards: int,
    n_quarantine: int,
    n_topology_edges: int,
    is_atomic: bool,
) -> int:
    lines = 4 + (2 if is_atomic else 0) + 5 + (2 + max(1, n_topology_edges))
    if n_shards > 0:
        lines += 4 + n_shards
    if n_adrs > 0:
        lines += 4 + n_adrs
    if n_unsharded > 0:
        lines += 4 + n_unsharded
    if n_quarantine > 0:
        lines += 4 + min(40, n_quarantine)
    return max(1, lines - 1)


@dataclass
class _SubShardCandidate:
    sub_name: str
    sub_recs: List[FileRecord]
    sub_row_bytes: int
    rel_shard_posix: str
    prev_shard_state: Optional[HarvestedShardState]
    hop_d: int
    sub_table_tok: int
    should_shard: bool
    reason: str
    is_atomic: bool = False


def evaluate_subdir_shard_trigger(
    subdir_records: List[FileRecord],
    hop_depth: int = 1,
    is_atomic_override: bool = False,
    precomputed_table_tokens: Optional[int] = None,
    cfg: Optional[EffectiveConfig] = None,
) -> Tuple[bool, str]:
    """
    Evaluates ADR-012 / ADR-016 forward sharding gates with Multi-Modal Splitability check,
    ATOMIC_MONOLITH override, and R_max=1 single-pass child overflow warning.
    """
    active_cfg = cfg if cfg is not None else DEFAULT_EFFECTIVE_CONFIG
    sh = active_cfg.sharding
    if is_atomic_override or any(r.is_atomic_monolith for r in subdir_records):
        return False, "ATOMIC_MONOLITH"
    if len(subdir_records) < sh.min_split_sections:
        return False, "ATOMIC_MONOLITH"

    n_opaque = sum(1 for r in subdir_records if r.is_opaque)
    total_syms = sum(len(r.symbols) for r in subdir_records)
    if precomputed_table_tokens is not None:
        est_tok = precomputed_table_tokens
    else:
        table_preview = "\n".join(render_files_table_section(subdir_records))
        est_tok = estimate_tokens(table_preview)
    min_viable_tok = math.ceil(sh.min_child_viability_ratio * sh.hop0_split_tokens)

    parent_split_ceiling = hop_split_token_ceiling(
        max(0, hop_depth - 1), is_monolith=False, cfg=active_cfg
    )
    child_split_ceiling = hop_split_token_ceiling(hop_depth, is_monolith=False, cfg=active_cfg)
    overflow_suffix = ":SHARD_OVERFLOW_WARN" if est_tok > child_split_ceiling else ""

    if n_opaque >= sh.opaque_shard_count_threshold:
        return True, f"OPAQUE_DENSITY({n_opaque}){overflow_suffix}"
    if total_syms > sh.shard_trigger_symbols:
        return True, f"SYMBOL_COUNT({total_syms}){overflow_suffix}"
    projected_lines = (len(subdir_records) - n_opaque) + sh.opaque_lines_per_asset * n_opaque
    if projected_lines > sh.dir_projected_line_ceiling:
        return True, f"DIR_LINE_CEILING({projected_lines}L){overflow_suffix}"
    if est_tok > parent_split_ceiling and est_tok >= min_viable_tok:
        return True, f"HOP_BUDGET_SPLIT({est_tok}t){overflow_suffix}"
    return False, "INLINE_IN_ROOT"


def build_documents(
    root: Path,
    records: List[FileRecord],
    adr_records: List[ADRRecord],
    quarantine_log: List[QuarantineEntry],
    runtimes: List[str],
    harvested_shards: Dict[str, HarvestedShardState],
    workspace_sig_map: Dict[str, Dict[str, str]],
    root_len: int = DEFAULT_ROOT_HASH_LEN,
    force_single: bool = False,
    compact_mode: bool = False,
    advisories: Optional[List[str]] = None,
    cfg: Optional[EffectiveConfig] = None,
    why_sidecars_by_rel: Optional[Dict[str, bytes]] = None,
    is_local_overlay: bool = False,
    local_cfg: Optional[LocalOverlayConfig] = None,
    local_config_bytes: Optional[bytes] = None,
) -> Dict[Path, str]:
    active_cfg = cfg if cfg is not None else DEFAULT_EFFECTIVE_CONFIG
    sh = active_cfg.sharding
    runtime_str = ", ".join(runtimes) if runtimes else "Python >= 3.9 (Standard Library Only)"
    root_manifest_name = LOCAL_ROOT_MANIFEST_NAME if is_local_overlay else "TOKENME.txt"
    decisions_shard_name = (
        LOCAL_DECISIONS_SHARD_FILENAME if is_local_overlay else DECISIONS_SHARD_FILENAME
    )
    state_root_key = LOCAL_STATE_ROOT_KEY if is_local_overlay else "STATE_ROOT"
    outputs: Dict[Path, str] = {}
    mounted_shards: List[Tuple[str, str, str, int, int, str]] = []

    def _should_include_blocks(
        target_recs: Sequence[FileRecord],
        prev_st: Optional[HarvestedShardState],
    ) -> Tuple[bool, bool]:
        if not is_local_overlay:
            return True, True
        has_code = any(r.archetype in ("DOMAIN_CODE", "ORCHESTRATOR") for r in target_recs)
        inc_p = bool(
            (local_cfg is not None and local_cfg.include_purpose)
            or (prev_st is not None and prev_st.has_purpose_section)
            or has_code
        )
        inc_t = bool(
            (local_cfg is not None and local_cfg.include_topology)
            or (prev_st is not None and prev_st.has_topology_section)
            or has_code
        )
        return inc_p, inc_t

    row_cache: Dict[str, str] = {}
    row_line_bytes: Dict[str, int] = {}
    for r in records:
        rendered_row = _render_file_table_row(r)
        row_cache[r.rel_path] = rendered_row
        row_line_bytes[r.rel_path] = utf8_byte_len(rendered_row) + 1

    by_subsystem: Dict[str, List[FileRecord]] = {}
    for r in records:
        by_subsystem.setdefault(r.subsystem, []).append(r)

    root_only_records: List[FileRecord] = []
    unsharded_row_bytes = 0
    promoted_topology_edges: List[str] = []
    visited_child_shards: Set[str] = set()

    prev_root = harvested_shards.get(root_manifest_name)
    root_atomic_monolith = bool(prev_root and prev_root.is_atomic_monolith)
    n_root_topo = (
        sum(1 for _, ln in prev_root.topology_entries if not ln.strip().startswith("#"))
        if prev_root
        else 1
    )
    min_viable_tok = math.ceil(sh.min_child_viability_ratio * sh.hop0_split_tokens)

    full_table_bytes = (_FILES_TABLE_HEADER_BYTES + sum(row_line_bytes.values())) if records else 0
    full_table_tok = _estimate_tokens_from_bytes(full_table_bytes) + 250
    full_root_lines = _estimate_root_manifest_lines(
        len(records),
        len(adr_records),
        0,
        len(quarantine_log),
        n_root_topo,
        root_atomic_monolith,
    )
    monolith_exceeded = (
        full_table_tok > hop_split_token_ceiling(0, is_monolith=True, cfg=active_cfg)
        or full_root_lines > sh.single_overflow_ceiling_lines
    )

    sub_candidates: List[_SubShardCandidate] = []
    for sub_name, sub_recs in sorted(by_subsystem.items()):
        if not sub_recs:
            continue
        sub_row_bytes = sum(row_line_bytes[r.rel_path] for r in sub_recs)
        if sub_name == "root" or force_single or root_atomic_monolith:
            root_only_records.extend(sub_recs)
            unsharded_row_bytes += sub_row_bytes
            continue

        slug = _RE_SUBSYSTEM_SLUG.sub("-", sub_name.lower())
        rel_shard_posix = (
            f"{sub_name}/{LOCAL_SHARD_PREFIX}.{slug}.txt"
            if is_local_overlay
            else f"{sub_name}/TOKENME.{slug}.txt"
        )
        visited_child_shards.add(rel_shard_posix)
        prev_shard_state = harvested_shards.get(rel_shard_posix)

        max_rel_depth = max(1, max(len(r.rel_path.split("/")) - 1 for r in sub_recs))
        hop_d = min(4, max_rel_depth)
        sub_table_tok = _estimate_tokens_from_bytes(_FILES_TABLE_HEADER_BYTES + sub_row_bytes)

        is_atomic = bool(prev_shard_state and prev_shard_state.is_atomic_monolith) or any(
            r.is_atomic_monolith for r in sub_recs
        )
        should_shard, reason = evaluate_subdir_shard_trigger(
            sub_recs,
            hop_depth=hop_d,
            is_atomic_override=is_atomic,
            precomputed_table_tokens=sub_table_tok,
            cfg=active_cfg,
        )

        if not should_shard and monolith_exceeded and len(sub_recs) >= sh.min_split_sections:
            if sub_table_tok >= min_viable_tok:
                should_shard = True
                reason = f"MONOLITH_EJECT({sub_table_tok}t)"

        sub_candidates.append(
            _SubShardCandidate(
                sub_name=sub_name,
                sub_recs=sub_recs,
                sub_row_bytes=sub_row_bytes,
                rel_shard_posix=rel_shard_posix,
                prev_shard_state=prev_shard_state,
                hop_d=hop_d,
                sub_table_tok=sub_table_tok,
                should_shard=should_shard,
                reason=reason,
                is_atomic=is_atomic,
            )
        )

    sharded_sub_names: Set[str] = {
        c.sub_name for c in sub_candidates if c.should_shard or c.prev_shard_state is not None
    }
    unsharded_count = len(root_only_records)
    inline_candidates: List[_SubShardCandidate] = []
    sharded_candidates: List[_SubShardCandidate] = []
    parent_headroom_cap = math.floor(
        active_cfg.control_loop.parent_absorption_ratio
        * hop_split_token_ceiling(0, is_monolith=False, cfg=active_cfg)
    )
    merge_pct = int(round(active_cfg.control_loop.hysteresis_merge_ratio * 100))

    for cand in sub_candidates:
        if cand.prev_shard_state is not None and not cand.should_shard:
            est_shard_tok = cand.sub_table_tok + 160
            merge_floor = hop_merge_token_floor(cand.hop_d, cfg=active_cfg)
            root_preview_tok = (
                _estimate_tokens_from_bytes(
                    _FILES_TABLE_HEADER_BYTES + unsharded_row_bytes + cand.sub_row_bytes
                )
                + 250
            )
            other_shards = len(sharded_sub_names) - (1 if cand.sub_name in sharded_sub_names else 0)
            post_merge_lines = _estimate_root_manifest_lines(
                unsharded_count + len(cand.sub_recs),
                len(adr_records),
                other_shards,
                len(quarantine_log),
                n_root_topo,
                root_atomic_monolith,
            )
            line_cap = (
                sh.root_line_ceiling if other_shards >= 1 else sh.single_overflow_ceiling_lines
            )
            fits_parent = root_preview_tok <= parent_headroom_cap and post_merge_lines <= line_cap

            if est_shard_tok <= merge_floor and fits_parent:
                if not compact_mode:
                    print(
                        f"[WARN: COMPACT_ELIGIBLE] Shard '{cand.rel_shard_posix}' is at <={merge_pct}% capacity ({est_shard_tok}t <= {merge_floor}t) "
                        f"and fits within parent headroom ({root_preview_tok}t <= {parent_headroom_cap}t). Run with '--compact' to coalesce.",
                        file=sys.stderr,
                    )
                    cand.should_shard = True
                    cand.reason = f"HYSTERESIS_RETENTION({est_shard_tok}t<={merge_floor}t)"
                else:
                    sharded_sub_names.discard(cand.sub_name)
                    sub_rec_by_path = {r.rel_path: r for r in cand.sub_recs}
                    mutated_paths: Set[str] = set()
                    for _, edge_line in cand.prev_shard_state.topology_entries:
                        m_e = RE_TOPOLOGY_EDGE.match(edge_line.strip())
                        if m_e:
                            sf, df, ds = m_e.group("src_file"), m_e.group("dst_file"), m_e.group("dst_sym")
                            if not df.startswith(f"{cand.sub_name}/"):
                                promoted_topology_edges.append(edge_line)
                            else:
                                target_rec = sub_rec_by_path.get(sf)
                                if target_rec is not None and f"-> {df}::{ds}" not in target_rec.role_summary:
                                    clean_base = RE_WHY_BADGE.sub("", RE_OVRD_TAG.sub("", target_rec.role_summary)).strip()
                                    target_rec.role_summary = f"{clean_base} [Coupling: -> {df}::{ds}]"
                                    mutated_paths.add(sf)
                    for m_path in mutated_paths:
                        updated_row = _render_file_table_row(sub_rec_by_path[m_path])
                        updated_bytes = utf8_byte_len(updated_row) + 1
                        cand.sub_row_bytes += updated_bytes - row_line_bytes[m_path]
                        row_cache[m_path] = updated_row
                        row_line_bytes[m_path] = updated_bytes
            else:
                cand.should_shard = True
                cand.reason = f"HYSTERESIS_RETENTION({est_shard_tok}t>{merge_floor}t)"

        if not cand.should_shard:
            inline_candidates.append(cand)
            unsharded_count += len(cand.sub_recs)
            unsharded_row_bytes += cand.sub_row_bytes
        else:
            sharded_candidates.append(cand)

    if sharded_candidates and not force_single and not root_atomic_monolith:
        inline_candidates.sort(key=lambda c: (-len(c.sub_recs), -c.sub_table_tok, c.sub_name))
        proj_lines = _estimate_root_manifest_lines(
            unsharded_count,
            len(adr_records),
            len(sharded_candidates),
            len(quarantine_log),
            n_root_topo,
            root_atomic_monolith,
        )
        if proj_lines > sh.root_line_ceiling:
            remaining_inline: List[_SubShardCandidate] = []
            for ic in inline_candidates:
                if (
                    proj_lines > sh.root_line_ceiling
                    and len(ic.sub_recs) >= sh.min_split_sections
                    and ic.sub_table_tok >= min_viable_tok
                    and not ic.is_atomic
                ):
                    ic.should_shard = True
                    ic.reason = f"ROOT_LINE_CEILING({proj_lines}L)"
                    unsharded_count -= len(ic.sub_recs)
                    sharded_candidates.append(ic)
                    proj_lines = _estimate_root_manifest_lines(
                        unsharded_count,
                        len(adr_records),
                        len(sharded_candidates),
                        len(quarantine_log),
                        n_root_topo,
                        root_atomic_monolith,
                    )
                else:
                    remaining_inline.append(ic)
            inline_candidates = remaining_inline

    unsharded_records: List[FileRecord] = list(root_only_records)
    for ic in inline_candidates:
        unsharded_records.extend(ic.sub_recs)

    for r in unsharded_records:
        r.assigned_shard = root_manifest_name
    for sc_cand in sharded_candidates:
        for r in sc_cand.sub_recs:
            r.assigned_shard = sc_cand.rel_shard_posix

    shard_why_map: Dict[str, List[Tuple[str, bytes]]] = {}
    if why_sidecars_by_rel:
        rec_by_path = {r.rel_path: r for r in records}
        for rel_why, raw_b in sorted(why_sidecars_by_rel.items()):
            expected_target = rel_why[: -len(WHY_SIDECAR_SUFFIX)]
            owner_rec = rec_by_path.get(expected_target)
            owner_shard = owner_rec.assigned_shard if owner_rec is not None else root_manifest_name
            shard_why_map.setdefault(owner_shard, []).append((rel_why, raw_b))

    for sc_cand in sorted(sharded_candidates, key=lambda c: c.sub_name):
        for r in sc_cand.sub_recs:
            r.assigned_shard = sc_cand.rel_shard_posix

        shard_lines = render_merkle_header_block(
            adr_count=len(adr_records),
            state_root="PENDING",
            state_root_key=state_root_key,
        )
        inc_child_purpose, inc_child_topology = _should_include_blocks(
            sc_cand.sub_recs, sc_cand.prev_shard_state
        )
        if inc_child_purpose:
            shard_lines.extend(
                render_and_lock_purpose_block(
                    "DOMAIN_SHARD",
                    sc_cand.prev_shard_state.purpose_entries if sc_cand.prev_shard_state else (),
                    runtime_str,
                    scope_label=f"{sc_cand.sub_name}/",
                    advisories=advisories,
                    shard_rel_posix=sc_cand.rel_shard_posix,
                    cfg=active_cfg,
                )
            )
        if inc_child_topology:
            shard_lines.extend(
                validate_and_lock_topology_block(
                    "DOMAIN_SHARD",
                    sc_cand.prev_shard_state.topology_entries if sc_cand.prev_shard_state else (),
                    workspace_sig_map,
                    scope_label=f"{sc_cand.sub_name}/",
                    advisories=advisories,
                    shard_rel_posix=sc_cand.rel_shard_posix,
                    cfg=active_cfg,
                    allow_local_manifests=is_local_overlay,
                )
            )
        shard_lines.extend(render_files_table_section(sc_cand.sub_recs, row_cache=row_cache))

        raw_shard_text = "\n".join(shard_lines).rstrip() + "\n"
        child_why_bytes = serialize_why_sidecars_preimage(
            shard_why_map.get(sc_cand.rel_shard_posix, ())
        )
        if is_local_overlay:
            stamped_shard_text, child_root = stamp_local_state_root_in_text(
                raw_shard_text,
                root_len=root_len,
                local_config_bytes=None,
                why_sidecars_bytes=child_why_bytes,
            )
        else:
            local_agents = root / sc_cand.sub_name / "AGENTS.md"
            stamped_shard_text, child_root = stamp_state_root_in_text(
                raw_shard_text,
                local_agents,
                root_len=root_len,
                config_delta_bytes=None,
                why_sidecars_bytes=child_why_bytes,
            )
        outputs[root / sc_cand.rel_shard_posix] = stamped_shard_text
        mounted_shards.append(
            (
                f"{sc_cand.sub_name}/",
                sc_cand.rel_shard_posix,
                sc_cand.reason,
                len(sc_cand.sub_recs),
                estimate_tokens(stamped_shard_text),
                child_root,
            )
        )

    n_adrs = len(adr_records)
    n_split = sh.adr_shard_count_threshold
    n_merge = math.floor(ADR_HYSTERESIS_MERGE_RATIO * n_split)
    prev_decisions_exists = decisions_shard_name in harvested_shards
    has_unfilled_adr = any(
        a.canonical_status not in ("Superseded", "Deprecated")
        and a.effective_touchpoints == ADR_UNFILLED_TOUCHPOINTS_STUB
        for a in adr_records
    )
    full_adr_lines = (2 + n_adrs + (1 if has_unfilled_adr else 0)) if n_adrs > 0 else 0
    proj_inline_root_lines = _estimate_root_manifest_lines(
        len(unsharded_records),
        n_adrs,
        len(sharded_candidates),
        len(quarantine_log),
        n_root_topo,
        root_atomic_monolith,
    )
    should_eject_adrs = False
    adr_reason = ""
    if n_adrs > 0 and not force_single and not root_atomic_monolith:
        if n_adrs > n_split:
            should_eject_adrs = True
            adr_reason = f"ADR_COUNT({n_adrs}>{n_split})"
        elif (
            full_adr_lines > math.floor(ADR_ROOT_PRESSURE_RATIO * sh.root_line_ceiling)
            and proj_inline_root_lines > sh.root_line_ceiling
        ):
            should_eject_adrs = True
            adr_reason = f"ADR_ROOT_LINE_PRESSURE({full_adr_lines}L)"
        elif prev_decisions_exists:
            if n_adrs <= n_merge:
                if not compact_mode:
                    print(
                        f"[WARN: COMPACT_ELIGIBLE] Shard '{decisions_shard_name}' has {n_adrs} ADR(s) (<= {n_merge} merge floor). Run with '--compact' to coalesce.",
                        file=sys.stderr,
                    )
                    should_eject_adrs = True
                    adr_reason = f"HYSTERESIS_RETENTION({n_adrs}<={n_merge})"
                else:
                    should_eject_adrs = False
            else:
                should_eject_adrs = True
                adr_reason = f"HYSTERESIS_RETENTION({n_adrs}>{n_merge})"

    if should_eject_adrs:
        visited_child_shards.add(decisions_shard_name)
        dec_lines = render_merkle_header_block(
            adr_count=n_adrs,
            state_root="PENDING",
            state_root_key=state_root_key,
        )
        dec_lines.extend(
            render_adr_section(
                adr_records, max_tp_bytes=active_cfg.discovery.adr_touchpoints_max_bytes
            )
        )
        raw_dec_text = "\n".join(dec_lines).rstrip() + "\n"
        if is_local_overlay:
            stamped_dec_text, dec_root = stamp_local_state_root_in_text(
                raw_dec_text,
                root_len=root_len,
                local_config_bytes=None,
            )
        else:
            stamped_dec_text, dec_root = stamp_state_root_in_text(
                raw_dec_text, root / "AGENTS.md", root_len=root_len, config_delta_bytes=None
            )
        outputs[root / decisions_shard_name] = stamped_dec_text
        mounted_shards.append(
            (
                "decisions",
                decisions_shard_name,
                adr_reason,
                n_adrs,
                estimate_tokens(stamped_dec_text),
                dec_root,
            )
        )

    for rel_shard_posix, prev_st in sorted(harvested_shards.items()):
        if rel_shard_posix == root_manifest_name or rel_shard_posix in visited_child_shards:
            continue
        for _, edge_line in prev_st.topology_entries:
            m_e = RE_TOPOLOGY_EDGE.match(edge_line.strip())
            if not m_e:
                continue
            sf, ss = m_e.group("src_file"), m_e.group("src_sym")
            df, ds = m_e.group("dst_file"), m_e.group("dst_sym")
            if sf == rel_shard_posix or df == rel_shard_posix:
                continue
            if _anchor_exists(
                sf, ss, workspace_sig_map, allow_local_manifests=is_local_overlay
            ) and _anchor_exists(
                df, ds, workspace_sig_map, allow_local_manifests=is_local_overlay
            ):
                promoted_topology_edges.append(edge_line)

    unsharded_records.sort(key=lambda r: r.rel_path)
    root_tier = _resolve_shard_tier(root_manifest_name, bool(mounted_shards))
    combined_root_edges = [ln for _, ln in prev_root.topology_entries] if prev_root else []
    seen_edges = set(combined_root_edges)
    active_edge_count = sum(1 for l in combined_root_edges if not l.startswith("#"))
    max_root_edges = active_cfg.archetypes.state_tiers[root_tier].topology_max_edges
    for pe in promoted_topology_edges:
        if pe not in seen_edges and active_edge_count < max_root_edges:
            combined_root_edges.append(pe)
            seen_edges.add(pe)
            active_edge_count += 1

    root_lines = render_merkle_header_block(
        adr_count=len(adr_records),
        state_root="PENDING",
        state_root_key=state_root_key,
    )
    if root_atomic_monolith:
        root_lines.append("# ATOMIC_MONOLITH: true")
        root_lines.append("")
    inc_root_purpose, inc_root_topology = _should_include_blocks(unsharded_records, prev_root)
    if promoted_topology_edges:
        inc_root_topology = True
    if inc_root_purpose:
        root_lines.extend(
            render_and_lock_purpose_block(
                root_tier,
                prev_root.purpose_entries if prev_root else (),
                runtime_str,
                scope_label="root",
                advisories=advisories,
                shard_rel_posix=root_manifest_name,
                cfg=active_cfg,
            )
        )
    if inc_root_topology:
        root_lines.extend(
            validate_and_lock_topology_block(
                root_tier,
                combined_root_edges,
                workspace_sig_map,
                scope_label="root",
                advisories=advisories,
                shard_rel_posix=root_manifest_name,
                cfg=active_cfg,
                allow_local_manifests=is_local_overlay,
            )
        )

    if mounted_shards:
        root_lines.extend([
            "# === [SHARDS] ===",
            f"| Scope | Shard Mount Path | Trigger Reason | Files | Est. Tokens | Child `{state_root_key}` |",
            "| :--- | :--- | :--- | :--- | :--- | :--- |",
        ])
        for sc, rel_sh, rsn, f_cnt, tok_cnt, c_root in mounted_shards:
            root_lines.append(f"| `{sc}` | `./{rel_sh}` | `{rsn}` | {f_cnt} | ~{tok_cnt}t | `{c_root}` |")
        root_lines.append("")

    if should_eject_adrs:
        active_count = sum(
            1 for a in adr_records if a.canonical_status not in ("Superseded", "Deprecated")
        )
        pinned_set = frozenset(active_cfg.discovery.pinned_adrs)
        pinned_records = [a for a in adr_records if _is_pinned_adr(a, pinned_set)]
        root_lines.append("# === [ADRS] ===")
        root_lines.append(
            f"# DECISIONS_SHARD: ./{decisions_shard_name} (total={n_adrs}, active={active_count})"
        )
        if pinned_records:
            root_lines.append("# path | hash_8hex | status | lineage | touchpoints")
            for a in pinned_records:
                root_lines.append(_render_adr_row(a))
        root_lines.append("")
    else:
        root_lines.extend(
            render_adr_section(
                adr_records, max_tp_bytes=active_cfg.discovery.adr_touchpoints_max_bytes
            )
        )
    root_lines.extend(render_files_table_section(unsharded_records, row_cache=row_cache))
    root_lines.extend(render_quarantine_section(quarantine_log))

    raw_root_text = "\n".join(root_lines).rstrip() + "\n"
    root_why_bytes = serialize_why_sidecars_preimage(shard_why_map.get(root_manifest_name, ()))
    if is_local_overlay:
        stamped_root_text, _ = stamp_local_state_root_in_text(
            raw_root_text,
            root_len=root_len,
            local_config_bytes=local_config_bytes,
            why_sidecars_bytes=root_why_bytes,
        )
    else:
        stamped_root_text, _ = stamp_state_root_in_text(
            raw_root_text,
            root / "AGENTS.md",
            root_len=root_len,
            config_delta_bytes=active_cfg.config_delta_bytes,
            why_sidecars_bytes=root_why_bytes,
            plugin_preimage_bytes=active_cfg.plugin_preimage_bytes,
        )
    outputs[root / root_manifest_name] = stamped_root_text
    return outputs


# --- ADR-015 & ADR-016 HC-02 / HC-06 Triage Dispatcher (--triage) & Atomic Ack (--ack) ---

def _query_git_porcelain_status(
    root: Path,
) -> Optional[Tuple[Dict[str, str], Set[str]]]:
    if not _has_own_git_marker(root):
        return None
    try:
        proc = subprocess.run(
            [_GIT_EXECUTABLE, "-C", str(root), "status", "--porcelain=v1", "-z", "--untracked-files=all"],
            capture_output=True,
            timeout=5,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    if proc.returncode != 0:
        return None
    raw_out = proc.stdout.decode("utf-8", errors="replace") if proc.stdout else ""
    porcelain_xy: Dict[str, str] = {}
    untracked_paths: Set[str] = set()
    tokens = raw_out.split("\0")
    tok_idx = 0
    while tok_idx < len(tokens):
        entry = tokens[tok_idx]
        tok_idx += 1
        if len(entry) < 4:
            continue
        xy = entry[:2]
        path_str = entry[3:].replace("\\", "/").lstrip("/")
        if "R" in xy or "C" in xy:
            tok_idx += 1
        if path_str:
            porcelain_xy[path_str] = xy
            if xy == "??":
                untracked_paths.add(path_str)
    return porcelain_xy, untracked_paths


def _collect_untracked_indexed_paths(
    records: Sequence[FileRecord],
    adr_records: Sequence[ADRRecord],
    untracked_git_paths: Set[str],
) -> List[str]:
    if not untracked_git_paths:
        return []
    indexed_paths = {r.rel_path for r in records} | {a.rel_posix for a in adr_records}
    return sorted(indexed_paths & untracked_git_paths)


def _cli_cmd_hint() -> str:
    """Resolve runnable CLI command string strictly for ephemeral terminal diagnostics.

    Why: Persisted disk templates (AGENTS.md, TOKENME*.txt) must remain 100% sys.argv[0]-invariant
    so # STATE_ROOT never varies across `tokenme`, `python -m tokenme`, and `python tokenme-sync.py`.
    """
    argv0 = sys.argv[0] if sys.argv else ""
    if not argv0:
        return "tokenme"
    parts = [seg for seg in argv0.replace("\\", "/").split("/") if seg]
    if not parts:
        return "tokenme"
    name = parts[-1]
    parent_name = parts[-2].lower() if len(parts) >= 2 else ""
    lower_name = name.lower()
    if lower_name == "__main__.py" and parent_name == "tokenme":
        return "python -m tokenme"
    if lower_name in ("tokenme-script.py", "tokenme-sync-script.py"):
        return lower_name[:-10]
    if lower_name.endswith(".py"):
        return f"python {name}"
    stem = Path(lower_name).stem if lower_name.endswith((".exe", ".cmd", ".bat")) else lower_name
    if stem in ("tokenme", "tokenme-sync"):
        return stem
    return "tokenme"


def _format_untracked_indexed_advisory(paths: Sequence[str]) -> str:
    preview = ", ".join(paths[:5]) + (f" (+{len(paths) - 5} more)" if len(paths) > 5 else "")
    return (
        f"[ADVISORY: UNTRACKED_INDEXED_FILES] {len(paths)} unignored untracked Git file(s) "
        f"indexed into TOKENME manifests ({preview}). Stage via `git add` before committing "
        f"or exclude scratch files, then verify with `{_cli_cmd_hint()} --check --staged`."
    )


def _resolve_batched_git_diff_metrics(
    root: Path,
    stale_targets: List[Tuple[str, str, int]],
    preloaded_porcelain: Optional[Tuple[Dict[str, str], Set[str]]] = None,
) -> Dict[str, Tuple[Optional[int], Optional[int], Optional[float], Optional[str]]]:
    results: Dict[str, Tuple[Optional[int], Optional[int], Optional[float], Optional[str]]] = {}
    if not stale_targets or not _has_own_git_marker(root):
        return results
    try:
        porcelain_state = (
            preloaded_porcelain
            if preloaded_porcelain is not None
            else _query_git_porcelain_status(root)
        )
        if porcelain_state is None:
            return results
        porcelain_xy, _ = porcelain_state
        dirty_paths: Set[str] = set(porcelain_xy.keys())

        shard_commit_cache: Dict[str, str] = {}
        batches: Dict[str, List[Tuple[str, int, str]]] = {}

        for rel_file, shard_rel_posix, file_line_count in stale_targets:
            if rel_file in dirty_paths:
                diff_base = "HEAD"
                git_cmd = f"git diff HEAD -- {rel_file}"
            else:
                if shard_rel_posix not in shard_commit_cache:
                    log_proc = subprocess.run(
                        [_GIT_EXECUTABLE, "-C", str(root), "log", "-n", "1", "--format=%H", "--", shard_rel_posix],
                        capture_output=True,
                        text=True,
                        encoding="utf-8",
                        errors="replace",
                        timeout=5,
                    )
                    shard_commit_cache[shard_rel_posix] = (
                        log_proc.stdout.strip() if log_proc.returncode == 0 else ""
                    )
                shard_commit = shard_commit_cache[shard_rel_posix]
                if not shard_commit:
                    results[rel_file] = (None, None, None, None)
                    continue
                diff_base = f"{shard_commit}..HEAD"
                git_cmd = f"git diff {diff_base} -- {rel_file}"
            batches.setdefault(diff_base, []).append((rel_file, file_line_count, git_cmd))

        chunk_size = 100
        for diff_base, entries in batches.items():
            for start in range(0, len(entries), chunk_size):
                chunk = entries[start : start + chunk_size]
                chunk_paths = [item[0] for item in chunk]
                num_proc = subprocess.run(
                    [_GIT_EXECUTABLE, "-C", str(root), "diff", "--no-renames", "--relative", "--numstat", "-z", diff_base, "--"]
                    + chunk_paths,
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    errors="replace",
                    timeout=10,
                )
                parsed_numstat: Dict[str, Tuple[str, str]] = {}
                if num_proc.returncode == 0 and num_proc.stdout:
                    for raw_entry in num_proc.stdout.split("\0"):
                        if not raw_entry:
                            continue
                        parts = raw_entry.split("\t", 2)
                        if len(parts) == 3:
                            parsed_numstat[parts[2].replace("\\", "/")] = (parts[0], parts[1])

                for rel_file, file_line_count, git_cmd in chunk:
                    stat_pair = parsed_numstat.get(rel_file)
                    if stat_pair is None:
                        results[rel_file] = (0, 0, 0.0, git_cmd)
                        continue
                    a_str, d_str = stat_pair
                    if a_str == "-" or d_str == "-":
                        results[rel_file] = (None, None, 1.0, None)
                        continue
                    added, deleted = int(a_str), int(d_str)
                    ratio = (added + deleted) / max(1, file_line_count)
                    results[rel_file] = (added, deleted, ratio, git_cmd)
    except Exception:
        return results
    return results


def _resolve_git_diff_metrics(
    root: Path, rel_file: str, shard_rel_posix: str, file_line_count: int
) -> Tuple[Optional[int], Optional[int], Optional[float], Optional[str]]:
    """
    ADR-015 Sec 2.3 & ADR-016 HC-06 Edge Case 4 Fix:
    Resolves GIT_DIFF_CMD across working tree or last shard commit, guarding against '-' binary numstat.
    """
    return _resolve_batched_git_diff_metrics(
        root, [(rel_file, shard_rel_posix, file_line_count)]
    ).get(rel_file, (None, None, None, None))


def _validate_skim_sidecars(
    root: Path,
    sidecar_paths: Sequence[Path],
    precomputed_payload_hashes: Optional[Dict[str, str]] = None,
    compute_coupled_digest: bool = False,
) -> Tuple[
    List[str],
    List[Tuple[str, str, Optional[str], str]],
    Dict[str, str],
]:
    """Validate primary/child *.skim.txt headers, bidirectional links, hydration state, and coupled digests."""
    # Why: Reuses precomputed payload hashes and pre-read sidecar bytes to avoid redundant disk I/O across --check/--triage.
    check_errors: List[str] = []
    triage_findings: List[Tuple[str, str, Optional[str], str]] = []
    asset_coupled_digests: Dict[str, str] = {}

    skims_by_dir: Dict[Path, List[Path]] = {}
    for sp in sidecar_paths:
        skims_by_dir.setdefault(sp.parent, []).append(sp)

    for dir_path in sorted(skims_by_dir.keys(), key=lambda p: p.as_posix()):
        dir_skims = skims_by_dir[dir_path]
        asset_names: List[str] = []
        try:
            for entry in dir_path.iterdir():
                nm = entry.name
                if (
                    entry.is_file()
                    and not entry.is_symlink()
                    and not is_skim_sidecar_filename(nm)
                    and not is_why_sidecar_filename(nm)
                    and not nm.lower().endswith(LEGACY_L3_SIDECAR_SUFFIX)
                    and not (nm.startswith("TOKENME") and nm.endswith(".txt"))
                ):
                    asset_names.append(nm)
        except OSError:
            pass

        primary_by_asset, children_by_asset, orphan_skims = _partition_directory_skim_files(
            asset_names, [p.name for p in dir_skims]
        )
        for orphan_name in orphan_skims:
            rel_orphan = (dir_path / orphan_name).relative_to(root).as_posix()
            msg = f"Orphaned skim sidecar `{rel_orphan}` does not match any sibling asset on disk."
            check_errors.append(msg)
            triage_findings.append(("ORPHANED_ENTRY", rel_orphan, None, msg))

        all_assets_in_dir = sorted(set(primary_by_asset.keys()) | set(children_by_asset.keys()))
        for asset_name in all_assets_in_dir:
            asset_path = dir_path / asset_name
            rel_asset = asset_path.relative_to(root).as_posix()
            primary_name = primary_by_asset.get(asset_name)
            child_names = sorted(children_by_asset.get(asset_name, []))
            child_paths = [dir_path / cn for cn in child_names]
            expected_primary_rel = f"{rel_asset}{SKIM_SIDECAR_SUFFIX}"

            cached_payload_hex = (
                precomputed_payload_hashes.get(rel_asset, "")
                if precomputed_payload_hashes is not None
                else ""
            )
            streamed_full = False

            def _resolve_payload_hex(req_len: int) -> str:
                nonlocal cached_payload_hex, streamed_full
                if len(cached_payload_hex) >= req_len or streamed_full:
                    return cached_payload_hex[:req_len]
                streamed_full = True
                try:
                    cached_payload_hex = stream_sha256_hex(asset_path, length=64)
                except OSError:
                    cached_payload_hex = ""
                return cached_payload_hex[:req_len]

            primary_raw: Optional[bytes] = None
            primary_text: Optional[str] = None
            seen_refs: Set[str] = set()
            if primary_name is not None:
                primary_path = dir_path / primary_name
                rel_primary = primary_path.relative_to(root).as_posix()
                try:
                    primary_raw = primary_path.read_bytes()
                    primary_text = primary_raw.decode("utf-8", errors="ignore").replace("\r\n", "\n")
                except OSError as exc:
                    msg = f"Failed to read skim sidecar `{rel_primary}`: {exc}"
                    check_errors.append(msg)
                    triage_findings.append(("STALE_HASH", rel_primary, rel_asset, msg))
                    primary_text = ""

                first_nonempty = next((ln.strip() for ln in primary_text.splitlines() if ln.strip()), "")
                if first_nonempty != "# TOKENME SKIM SIDECAR":
                    msg = f"Skim sidecar `{rel_primary}` missing required header `# TOKENME SKIM SIDECAR`."
                    check_errors.append(msg)
                    triage_findings.append(("STALE_HASH", rel_primary, rel_asset, msg))

                m_pf = _RE_PAYLOAD_FILE.search(primary_text)
                pf_norm = _norm_sidecar_rel_path(m_pf.group(1)) if m_pf else ""
                if not m_pf or pf_norm != rel_asset:
                    msg = f"Skim sidecar `{rel_primary}` has invalid or mismatched `# PAYLOAD_FILE:` (expected `{rel_asset}`, got `{pf_norm or 'MISSING'}`)."
                    check_errors.append(msg)
                    triage_findings.append(("STALE_HASH", rel_primary, rel_asset, msg))

                m_ph = _RE_PAYLOAD_HASH.search(primary_text)
                if not m_ph:
                    msg = f"Skim sidecar `{rel_primary}` is missing `# PAYLOAD_HASH:` header."
                    check_errors.append(msg)
                    triage_findings.append(("STALE_HASH", rel_primary, rel_asset, msg))
                else:
                    expected_h = m_ph.group(1).strip().lower()
                    live_h = _resolve_payload_hex(len(expected_h))
                    if not live_h or live_h != expected_h:
                        msg = f"Skim sidecar `{rel_primary}` PAYLOAD_HASH drift (recorded `{expected_h}` != live `{live_h}`)."
                        check_errors.append(msg)
                        triage_findings.append(("STALE_HASH", rel_primary, rel_asset, msg))

                m_st = _RE_SIDECAR_STATUS.search(primary_text)
                is_unhydrated = (
                    m_st is not None and m_st.group(1).strip().upper() == "UNHYDRATED_STUB"
                ) or ("<PENDING:" in primary_text)
                if is_unhydrated:
                    msg = f"Unhydrated skim sidecar `{rel_primary}` contains `UNHYDRATED_STUB` or `<PENDING:` placeholder."
                    check_errors.append(msg)
                    triage_findings.append(("UNFILLED_BOOTSTRAP", rel_primary, rel_asset, msg))

                child_ref_re = re.compile(
                    r"(?<![A-Za-z0-9_.-])"
                    + re.escape(asset_name)
                    + r"\.([A-Za-z0-9_-]+)\.skim\.txt(?![A-Za-z0-9_.-])"
                )
                for m_ref in child_ref_re.finditer(primary_text):
                    ref_name = m_ref.group(0)
                    if ref_name in seen_refs:
                        continue
                    seen_refs.add(ref_name)
                    ref_path = dir_path / ref_name
                    if not (ref_path.is_file() and not ref_path.is_symlink()):
                        rel_ref = ref_path.relative_to(root).as_posix()
                        msg = f"Skim sidecar `{rel_primary}` references missing child sub-sidecar `{rel_ref}`."
                        check_errors.append(msg)
                        triage_findings.append(("ORPHANED_ENTRY", rel_primary, rel_ref, msg))

            child_raw_bytes: List[bytes] = []
            child_read_failed = False
            for cp in child_paths:
                rel_child = cp.relative_to(root).as_posix()
                try:
                    c_raw = cp.read_bytes()
                    child_text = c_raw.decode("utf-8", errors="ignore").replace("\r\n", "\n")
                except OSError as exc:
                    msg = f"Failed to read child skim sub-sidecar `{rel_child}`: {exc}"
                    check_errors.append(msg)
                    triage_findings.append(("STALE_HASH", rel_child, rel_asset, msg))
                    child_read_failed = True
                    continue
                child_raw_bytes.append(c_raw)

                first_c = next((ln.strip() for ln in child_text.splitlines() if ln.strip()), "")
                if first_c != "# TOKENME SKIM SUB-SIDECAR":
                    msg = f"Child skim sub-sidecar `{rel_child}` missing required header `# TOKENME SKIM SUB-SIDECAR`."
                    check_errors.append(msg)
                    triage_findings.append(("STALE_HASH", rel_child, rel_asset, msg))

                m_par = _RE_PARENT_SKIM_FILE.search(child_text)
                par_norm = _norm_sidecar_rel_path(m_par.group(1)) if m_par else ""
                if not m_par or par_norm != expected_primary_rel:
                    msg = f"Child skim sub-sidecar `{rel_child}` has invalid or mismatched `# PARENT_SKIM_FILE:` (expected `{expected_primary_rel}`, got `{par_norm or 'MISSING'}`)."
                    check_errors.append(msg)
                    triage_findings.append(("STALE_HASH", rel_child, rel_asset, msg))

                m_cpf = _RE_PAYLOAD_FILE.search(child_text)
                cpf_norm = _norm_sidecar_rel_path(m_cpf.group(1)) if m_cpf else ""
                if not m_cpf or cpf_norm != rel_asset:
                    msg = f"Child skim sub-sidecar `{rel_child}` has invalid or mismatched `# PAYLOAD_FILE:` (expected `{rel_asset}`, got `{cpf_norm or 'MISSING'}`)."
                    check_errors.append(msg)
                    triage_findings.append(("STALE_HASH", rel_child, rel_asset, msg))

                m_cph = _RE_PAYLOAD_HASH.search(child_text)
                if m_cph:
                    exp_ch = m_cph.group(1).strip().lower()
                    live_ch = _resolve_payload_hex(len(exp_ch))
                    if not live_ch or live_ch != exp_ch:
                        msg = f"Child skim sub-sidecar `{rel_child}` PAYLOAD_HASH drift (recorded `{exp_ch}` != live `{live_ch}`)."
                        check_errors.append(msg)
                        triage_findings.append(("STALE_HASH", rel_child, rel_asset, msg))

                if primary_text is None:
                    msg = f"Child skim sub-sidecar `{rel_child}` is missing parent primary sidecar `{expected_primary_rel}`."
                    check_errors.append(msg)
                    triage_findings.append(("ORPHANED_ENTRY", rel_child, expected_primary_rel, msg))
                elif cp.name not in seen_refs:
                    msg = f"Orphaned child skim sub-sidecar `{rel_child}` is not referenced in parent `{expected_primary_rel}`."
                    check_errors.append(msg)
                    triage_findings.append(("ORPHANED_ENTRY", rel_child, expected_primary_rel, msg))

                m_cst = _RE_SIDECAR_STATUS.search(child_text)
                c_unhydrated = (
                    m_cst is not None and m_cst.group(1).strip().upper() == "UNHYDRATED_STUB"
                ) or ("<PENDING:" in child_text)
                if c_unhydrated:
                    msg = f"Unhydrated child skim sub-sidecar `{rel_child}` contains `UNHYDRATED_STUB` or `<PENDING:` placeholder."
                    check_errors.append(msg)
                    triage_findings.append(("UNFILLED_BOOTSTRAP", rel_child, rel_asset, msg))

            if primary_name is not None:
                coupled_hex = ""
                if compute_coupled_digest and primary_raw is not None and not child_read_failed:
                    live_payload_12 = _resolve_payload_hex(12)
                    if live_payload_12:
                        coupled_hex = _compute_coupled_skim_hash_from_bytes(
                            live_payload_12,
                            primary_raw,
                            child_raw_bytes,
                            digest_len=64,
                        )
                asset_coupled_digests[rel_asset] = coupled_hex

    return check_errors, triage_findings, asset_coupled_digests


def _validate_why_sidecars(
    root: Path,
    why_paths: Sequence[Path],
    all_rows: Dict[str, HarvestedRow],
    live_sigs_by_file: Dict[str, Dict[str, str]],
    cli_cmd: str,
    preloaded_parsed: Optional[Sequence[ParsedWhySidecar]] = None,
    valid_targets: Optional[Set[str]] = None,
) -> Tuple[List[str], List[TriageItem], List[TriageItem]]:
    """Validate *.why.txt sidecars, anchor locks, Check: watches, and [+why] parity for --check and --triage."""
    # Why: Sharing one validator between --check and --triage with preloaded_parsed prevents rule drift and duplicate disk reads.
    check_errors: List[str] = []
    blocking_items: List[TriageItem] = []
    advisory_items: List[TriageItem] = []

    parsed_list: List[ParsedWhySidecar]
    if preloaded_parsed is not None:
        parsed_list = list(preloaded_parsed)
    else:
        parsed_list = []
        for wp in sorted(why_paths, key=lambda p: p.as_posix()):
            rel_why = wp.relative_to(root).as_posix()
            try:
                raw_b = wp.read_bytes()
            except OSError as exc:
                check_errors.append(f"Failed to read why sidecar `{rel_why}`: {exc}")
                blocking_items.append(
                    TriageItem(
                        item_type="WHY_SYNTAX_ERROR",
                        target_shard=rel_why,
                        line_anchor="Line 1",
                        current_text=f"Failed to read why sidecar: {exc}",
                        recommended_action=f"Repair readability of `{rel_why}` and run `{cli_cmd} --sync`.",
                    )
                )
                continue
            parsed_list.append(parse_why_sidecar_bytes(rel_why, raw_b))

    why_targets_present: Set[str] = set()
    for pw in parsed_list:
        rel_why = pw.rel_why
        why_targets_present.add(pw.expected_target)
        if pw.syntax_errors:
            for ln_no, err_msg in pw.syntax_errors:
                check_errors.append(f"Why sidecar `{rel_why}` Line {ln_no}: {err_msg}")
                blocking_items.append(
                    TriageItem(
                        item_type="WHY_SYNTAX_ERROR",
                        target_shard=rel_why,
                        line_anchor=f"Line {ln_no}",
                        tracked_file=pw.expected_target,
                        current_text=err_msg,
                        recommended_action=f"Fix 4-column table grammar at Line {ln_no} in `{rel_why}` and run `{cli_cmd} --sync`.",
                    )
                )
            continue

        if pw.declared_target != pw.expected_target:
            check_errors.append(
                f"Why sidecar `{rel_why}` TARGET mismatch: declared `{pw.declared_target}` != expected `{pw.expected_target}`."
            )
            blocking_items.append(
                TriageItem(
                    item_type="ORPHANED_WHY_ANCHOR",
                    target_shard=rel_why,
                    line_anchor="Line 1",
                    tracked_file=pw.expected_target,
                    current_text=f"Declared TARGET `{pw.declared_target}` != expected `{pw.expected_target}`.",
                    recommended_action=f"Update `# TOKENME WHY SIDECAR | TARGET:` in `{rel_why}` or retire orphaned sidecar.",
                )
            )
            continue

        target_known = (
            pw.expected_target in valid_targets
            if valid_targets is not None
            else pw.expected_target in all_rows
        )
        if not target_known:
            check_errors.append(
                f"Orphaned why sidecar `{rel_why}`: parent `{pw.expected_target}` is not indexed in TOKENME manifests."
            )
            blocking_items.append(
                TriageItem(
                    item_type="ORPHANED_WHY_ANCHOR",
                    target_shard=rel_why,
                    line_anchor="Line 1",
                    tracked_file=pw.expected_target,
                    current_text=f"Parent target `{pw.expected_target}` does not exist on disk.",
                    recommended_action=f"Update `# TOKENME WHY SIDECAR | TARGET:` in `{rel_why}` or retire orphaned sidecar.",
                )
            )
            continue

        target_sigs = live_sigs_by_file.get(pw.expected_target)
        if target_sigs is None:
            check_errors.append(
                f"Orphaned why sidecar `{rel_why}`: parent `{pw.expected_target}` is missing or unreadable on disk."
            )
            blocking_items.append(
                TriageItem(
                    item_type="ORPHANED_WHY_ANCHOR",
                    target_shard=rel_why,
                    line_anchor="Line 1",
                    tracked_file=pw.expected_target,
                    current_text=f"Parent target `{pw.expected_target}` is missing or unreadable on disk.",
                    recommended_action=f"Update `# TOKENME WHY SIDECAR | TARGET:` in `{rel_why}` or retire orphaned sidecar.",
                )
            )
            continue

        for wrow in pw.rows:
            row_clean = True
            if wrow.anchor not in target_sigs:
                row_clean = False
                check_errors.append(
                    f"ORPHANED_WHY_ANCHOR in `{rel_why}` Line {wrow.line_no}: anchor `{wrow.anchor}` missing from `{pw.expected_target}`."
                )
                blocking_items.append(
                    TriageItem(
                        item_type="ORPHANED_WHY_ANCHOR",
                        target_shard=rel_why,
                        line_anchor=f"Line {wrow.line_no}",
                        tracked_file=pw.expected_target,
                        current_text=f"Anchor `{wrow.anchor}` not found in `{pw.expected_target}` ({wrow.rationale})",
                        recommended_action=f"Update or retire deleted anchor `{wrow.anchor}` at Line {wrow.line_no} in `{rel_why}`.",
                    )
                )
            else:
                live_sig = target_sigs[wrow.anchor]
                if wrow.recorded_sig is None:
                    row_clean = False
                    check_errors.append(
                        f"Unstamped why anchor `{wrow.anchor}` in `{rel_why}` Line {wrow.line_no}; run `{cli_cmd} --sync`."
                    )
                    blocking_items.append(
                        TriageItem(
                            item_type="WHY_ANCHOR_DRIFT",
                            target_shard=rel_why,
                            line_anchor=f"Line {wrow.line_no}",
                            tracked_file=pw.expected_target,
                            current_text=f"Unstamped anchor `{wrow.anchor}`: {wrow.rationale}",
                            hash_delta=f"NONE -> {live_sig}",
                            recommended_action=f"Run `{cli_cmd} --sync` to stamp initial `[#sig:{live_sig}]` lock.",
                        )
                    )
                elif wrow.recorded_sig != live_sig:
                    row_clean = False
                    drift_kind = "VERIFY_WHY_INVARIANT" if wrow.is_human_locked else "WHY_ANCHOR_DRIFT"
                    check_errors.append(
                        f"{drift_kind} in `{rel_why}` Line {wrow.line_no}: anchor `{wrow.anchor}` drifted (`{wrow.recorded_sig}` != `{live_sig}`)."
                    )
                    if wrow.is_human_locked:
                        rec_act = (
                            f"HUMAN_LOCKED invariant violated on `{pw.expected_target}::{wrow.anchor}`. "
                            f"Revert change or have a human run `{cli_cmd} --ack {pw.expected_target}` in an interactive TTY."
                        )
                    else:
                        rec_act = (
                            f"Verify rationale at Line {wrow.line_no} in `{rel_why}`; "
                            f"run `{cli_cmd} --ack {pw.expected_target}` if mutation is intentional."
                        )
                    blocking_items.append(
                        TriageItem(
                            item_type=drift_kind,
                            target_shard=rel_why,
                            line_anchor=f"Line {wrow.line_no}",
                            tracked_file=pw.expected_target,
                            current_text=wrow.rationale,
                            hash_delta=f"{wrow.recorded_sig} -> {live_sig}",
                            recommended_action=rec_act,
                        )
                    )

            if wrow.watch_file is not None and wrow.watch_anchor is not None:
                watch_sigs = (
                    live_sigs_by_file.get(wrow.watch_file)
                    if _is_confined_repo_rel_posix(wrow.watch_file)
                    else None
                )
                if watch_sigs is None or wrow.watch_anchor not in watch_sigs:
                    row_clean = False
                    check_errors.append(
                        f"ORPHANED_WHY_ANCHOR in `{rel_why}` Line {wrow.line_no}: watched target `{wrow.watch_file}::{wrow.watch_anchor}` is missing."
                    )
                    blocking_items.append(
                        TriageItem(
                            item_type="ORPHANED_WHY_ANCHOR",
                            target_shard=rel_why,
                            line_anchor=f"Line {wrow.line_no}",
                            tracked_file=pw.expected_target,
                            current_text=f"Watched anchor `{wrow.watch_file}::{wrow.watch_anchor}` not found ({wrow.rationale})",
                            recommended_action=f"Repair or retire broken `Check:` directive at Line {wrow.line_no} in `{rel_why}`.",
                        )
                    )
                else:
                    live_csig = watch_sigs[wrow.watch_anchor]
                    if wrow.check_sig is None:
                        row_clean = False
                        check_errors.append(
                            f"Unstamped Check watch `{wrow.watch_file}::{wrow.watch_anchor}` in `{rel_why}` Line {wrow.line_no}; run `{cli_cmd} --sync`."
                        )
                        blocking_items.append(
                            TriageItem(
                                item_type="WHY_ANCHOR_DRIFT",
                                target_shard=rel_why,
                                line_anchor=f"Line {wrow.line_no}",
                                tracked_file=pw.expected_target,
                                current_text=f"Unstamped Check watch `{wrow.watch_file}::{wrow.watch_anchor}`: {wrow.rationale}",
                                hash_delta=f"NONE -> {live_csig}",
                                recommended_action=f"Run `{cli_cmd} --sync` to stamp initial `[#check_sig:{live_csig}]` watch.",
                            )
                        )
                    elif wrow.check_sig != live_csig:
                        row_clean = False
                        check_errors.append(
                            f"TRANSIENT_CHECK_TRIGGERED in `{rel_why}` Line {wrow.line_no}: watched `{wrow.watch_file}::{wrow.watch_anchor}` drifted (`{wrow.check_sig}` != `{live_csig}`)."
                        )
                        blocking_items.append(
                            TriageItem(
                                item_type="TRANSIENT_CHECK_TRIGGERED",
                                target_shard=rel_why,
                                line_anchor=f"Line {wrow.line_no}",
                                tracked_file=pw.expected_target,
                                current_text=f"Upstream `{wrow.watch_file}::{wrow.watch_anchor}` changed: {wrow.rationale}",
                                hash_delta=f"{wrow.check_sig} -> {live_csig}",
                                recommended_action=(
                                    f"Review upstream `{wrow.watch_file}::{wrow.watch_anchor}`; "
                                    f"resolve hold and retire row in `{rel_why}`, or run `{cli_cmd} --ack {pw.expected_target}`."
                                ),
                            )
                        )

            if row_clean and wrow.cls_name == "TRANSIENT":
                advisory_items.append(
                    TriageItem(
                        item_type="ACTIVE_TRANSIENT_HOLD (ADVISORY)",
                        target_shard=rel_why,
                        line_anchor=f"Line {wrow.line_no}",
                        tracked_file=pw.expected_target,
                        current_text=f"{wrow.anchor}: {wrow.rationale} | Clear: {wrow.authority_raw}",
                        recommended_action=(
                            f"Optional advisory (non-blocking): Review clear condition at Line {wrow.line_no} in `{rel_why}` and retire row once resolved."
                        ),
                    )
                )

    for rel_p, h_row in sorted(all_rows.items()):
        has_badge = "[+why]" in h_row.role_summary
        has_sidecar = rel_p in why_targets_present
        if has_sidecar and not has_badge:
            check_errors.append(
                f"Missing `[+why]` badge on `{rel_p}` in `{h_row.shard_rel_posix}`; run `{cli_cmd} --sync`."
            )
            blocking_items.append(
                TriageItem(
                    item_type="WHY_ANCHOR_DRIFT",
                    target_shard=h_row.shard_rel_posix,
                    line_anchor=f"Line {h_row.line_number}",
                    tracked_file=rel_p,
                    current_text=f"Parent row `{rel_p}` is missing `[+why]` badge for `{rel_p}{WHY_SIDECAR_SUFFIX}`.",
                    recommended_action=f"Run `{cli_cmd} --sync` to stamp `[+why]` badge and couple `# STATE_ROOT`.",
                )
            )
        elif has_badge and not has_sidecar:
            check_errors.append(
                f"Stale `[+why]` badge on `{rel_p}` in `{h_row.shard_rel_posix}` (missing `{rel_p}{WHY_SIDECAR_SUFFIX}`); run `{cli_cmd} --sync`."
            )
            blocking_items.append(
                TriageItem(
                    item_type="WHY_ANCHOR_DRIFT",
                    target_shard=h_row.shard_rel_posix,
                    line_anchor=f"Line {h_row.line_number}",
                    tracked_file=rel_p,
                    current_text=f"Stale `[+why]` badge on `{rel_p}` after `{rel_p}{WHY_SIDECAR_SUFFIX}` removal.",
                    recommended_action=f"Run `{cli_cmd} --sync` to strip stale `[+why]` badge and reseal `# STATE_ROOT`.",
                )
            )

    return check_errors, blocking_items, advisory_items


def _format_orphaned_local_manifest_error(
    root: Path, orphaned_local_shards: Sequence[Path]
) -> str:
    first_rel = sorted(p.relative_to(root).as_posix() for p in orphaned_local_shards)[0]
    return (
        f"[ERR: ORPHANED_LOCAL_MANIFEST] Found local overlay manifest '{first_rel}' "
        f"without '{LOCAL_CONFIG_REL_PATH}'."
    )


def _scan_local_overlay_tree(
    root: Path,
    local_disc: LocalOverlayDiscovery,
    active_cfg: EffectiveConfig,
    *,
    max_size_bytes: int,
    leaf_len: int,
    eff_adr_len: int,
    class_a_extractors: Dict[str, Callable[[str, str], object]],
    allow_class_b_hydration: bool = False,
    advisories: Optional[List[str]] = None,
    adr_err_prefix: str = "[ERROR]",
    adr_err_code: int = 1,
) -> Tuple[
    int,
    Optional[str],
    List[ADRRecord],
    List[FileRecord],
    List[QuarantineEntry],
    Dict[str, Dict[str, str]],
]:
    try:
        local_adr_records = discover_local_adr_records(
            root, local_disc.decision_paths, leaf_len=eff_adr_len, include_sigs=True
        )
    except Exception as exc:
        return adr_err_code, f"{adr_err_prefix} Local ADR discovery failed: {exc}", [], [], [], {}
    try:
        local_records, local_quarantine_scan, _, local_sig_map = scan_repository(
            root,
            max_size_bytes=max_size_bytes,
            leaf_len=leaf_len,
            dry_run=True,
            adr_records=local_adr_records,
            cfg=active_cfg,
            allow_class_b_hydration=allow_class_b_hydration,
            advisories=advisories,
            class_a_extractors=class_a_extractors,
            is_local_overlay=True,
            explicit_files=local_disc.file_paths,
            explicit_skim_sidecars=local_disc.skim_sidecars,
            explicit_why_sidecars=local_disc.why_sidecars,
        )
    except PluginExecutionError as exc:
        return 2, f"[PLUGIN ERROR] Exit 2: {exc}", [], [], [], {}
    local_quarantine = list(local_disc.quarantine_entries) + local_quarantine_scan
    return 0, None, local_adr_records, local_records, local_quarantine, local_sig_map


def _compile_local_overlay_pass(
    root: Path,
    local_cfg: LocalOverlayConfig,
    local_disc: LocalOverlayDiscovery,
    active_cfg: EffectiveConfig,
    max_size_bytes: int,
    sidecar_leaf_len: int,
    adr_hash_len: int,
    root_len: int,
    runtimes: List[str],
    public_sig_map: Dict[str, Dict[str, str]],
    class_a_extractors: Dict[str, Callable[[str, str], object]],
    force_single: bool,
    compact_mode: bool,
    preserve_harvested: bool,
    advisories: List[str],
    check_git_isolation: bool = True,
    verified_guard_paths: Optional[Set[str]] = None,
) -> Tuple[int, Optional[str], Dict[Path, str], Dict[Path, str], List[FileRecord]]:
    (
        scan_code,
        scan_err,
        local_adr_records,
        local_records,
        local_quarantine,
        local_sig_map,
    ) = _scan_local_overlay_tree(
        root,
        local_disc,
        active_cfg,
        max_size_bytes=max_size_bytes,
        leaf_len=sidecar_leaf_len,
        eff_adr_len=adr_hash_len,
        class_a_extractors=class_a_extractors,
        allow_class_b_hydration=True,
        advisories=advisories,
    )
    if scan_code != 0:
        return scan_code, scan_err, {}, {}, []

    combined_sig_map: Dict[str, Dict[str, str]] = {**public_sig_map, **local_sig_map}
    local_harvested: Dict[str, HarvestedShardState] = {}
    if preserve_harvested and local_disc.local_shards:
        local_harvested, local_all_rows = harvest_existing_shards(
            root, shard_paths=local_disc.local_shards
        )
        merge_harvested_rows_and_hydrate_symbols(
            local_records, local_all_rows, combined_sig_map, advisories
        )
        merge_harvested_adr_rows(
            local_adr_records,
            local_harvested,
            root_manifest_name=LOCAL_ROOT_MANIFEST_NAME,
            decisions_shard_name=LOCAL_DECISIONS_SHARD_FILENAME,
        )

    local_valid_why_targets = {r.rel_path for r in local_records} | {
        a.rel_posix for a in local_adr_records
    }
    local_why_writes, local_why_bytes = sync_why_sidecars(
        root,
        local_disc.why_sidecars,
        local_records,
        combined_sig_map,
        valid_targets=local_valid_why_targets,
    )
    local_outputs = build_documents(
        root=root,
        records=local_records,
        adr_records=local_adr_records,
        quarantine_log=local_quarantine,
        runtimes=runtimes,
        harvested_shards=local_harvested,
        workspace_sig_map=combined_sig_map,
        root_len=root_len,
        force_single=force_single,
        compact_mode=compact_mode,
        advisories=advisories,
        cfg=active_cfg,
        why_sidecars_by_rel=local_why_bytes,
        is_local_overlay=True,
        local_cfg=local_cfg,
        local_config_bytes=canonical_local_config_bytes(local_cfg),
    )
    if check_git_isolation:
        planned_skims = [
            rec.opaque_info.sidecar_rel_path
            for rec in local_records
            if rec.opaque_info is not None
            and rec.opaque_info.is_cold_payload
            and rec.opaque_info.sidecar_rel_path
            and rec.opaque_info.pending_stub_bytes is not None
        ]
        planned_shards = [p.relative_to(root).as_posix() for p in local_outputs]
        iso_err = _verify_new_local_overlay_paths(
            root, planned_skims + planned_shards, verified_guard_paths
        )
        if iso_err is not None:
            return 2, iso_err, {}, {}, []
    return 0, None, local_outputs, local_why_writes, local_records


def _serialize_local_config_file(cfg: LocalOverlayConfig) -> str:
    payload: Dict[str, object] = {}
    if cfg.schema_url is not None:
        payload["$schema"] = cfg.schema_url
    payload["config_version"] = cfg.config_version
    payload["include_paths"] = list(cfg.include_paths)
    payload["include_globs"] = list(cfg.include_globs)
    payload["decision_paths"] = list(cfg.decision_paths)
    payload["decision_globs"] = list(cfg.decision_globs)
    payload["exclude_globs"] = list(cfg.exclude_globs)
    payload["include_topology"] = cfg.include_topology
    payload["include_purpose"] = cfg.include_purpose
    return json.dumps(payload, indent=2, ensure_ascii=True) + "\n"


def run_init_local(
    root: Path,
    *,
    include_topology: bool,
    include_purpose: bool,
    use_gitignore: bool,
    force: bool,
    max_size_kb: Optional[int],
    leaf_len: Optional[int],
    root_len: int,
    force_single: bool,
    dry_run: bool,
    allow_plugins: bool,
    cfg: Optional[EffectiveConfig] = None,
) -> int:
    cli_cmd = _cli_cmd_hint()
    if cfg is None:
        try:
            active_cfg = load_repo_config(root)
        except ConfigValidationError as exc:
            print(f"[CONFIG ERROR] Exit 2: {exc}", file=sys.stderr)
            return 2
    else:
        active_cfg = cfg

    trust_err = verify_required_plugin_trust(
        root,
        active_cfg,
        allow_plugins=allow_plugins,
        mode_label="--init-local",
        require_class_b=True,
    )
    if trust_err is not None:
        print(trust_err, file=sys.stderr)
        return 2

    if use_gitignore:
        gi_path = root / ".gitignore"
        if not (gi_path.is_file() and not os.path.islink(gi_path)):
            print(
                "[ERROR] '--init-local --gitignore' requires an existing regular '.gitignore' file; "
                "omit '--gitignore' to use '<git-common-dir>/info/exclude' or create '.gitignore' first.",
                file=sys.stderr,
            )
            return 1

    try:
        existing_local_cfg = load_local_config(root)
    except ConfigValidationError as exc:
        print(f"[CONFIG ERROR] Exit 2: {exc}", file=sys.stderr)
        return 2

    if existing_local_cfg is not None and not force:
        eff_local_cfg = LocalOverlayConfig(
            config_present=True,
            config_version=2,
            schema_url=existing_local_cfg.schema_url,
            include_paths=existing_local_cfg.include_paths,
            include_globs=existing_local_cfg.include_globs,
            decision_paths=existing_local_cfg.decision_paths,
            decision_globs=existing_local_cfg.decision_globs,
            exclude_globs=existing_local_cfg.exclude_globs,
            include_topology=existing_local_cfg.include_topology or include_topology,
            include_purpose=existing_local_cfg.include_purpose or include_purpose,
        )
        config_needs_write = eff_local_cfg != existing_local_cfg
    else:
        eff_local_cfg = LocalOverlayConfig(
            config_present=True,
            config_version=2,
            include_topology=include_topology,
            include_purpose=include_purpose,
        )
        config_needs_write = True

    if use_gitignore:
        try:
            _ensure_ignore_patterns_in_file(
                root / ".gitignore", LOCAL_OVERLAY_IGNORE_PATTERNS, dry_run=dry_run
            )
        except ConfigValidationError as exc:
            print(f"[CONFIG ERROR] Exit 2: {exc}", file=sys.stderr)
            return 2
    elif _has_own_git_marker(root):
        probe_items = [
            LOCAL_CONFIG_REL_PATH,
            LOCAL_ROOT_MANIFEST_NAME,
            "_probe_dir/TOKENME.local._probe.txt",
        ]
        covered: Set[str] = set()
        git_probe_ok = False
        try:
            p_ign = subprocess.run(
                [_GIT_EXECUTABLE, "-C", str(root), "check-ignore", "--stdin", "-z"],
                input=("\0".join(probe_items) + "\0").encode("utf-8"),
                capture_output=True,
                timeout=5,
                check=False,
            )
            if p_ign.returncode in (0, 1):
                git_probe_ok = True
                if p_ign.returncode == 0 and p_ign.stdout:
                    for tok in p_ign.stdout.decode("utf-8", errors="replace").split("\0"):
                        norm_tok = tok.replace("\\", "/").lstrip("/")
                        if norm_tok:
                            covered.add(norm_tok.lower() if _CASE_FOLD_FS else norm_tok)
        except (OSError, subprocess.SubprocessError):
            git_probe_ok = False
        if not git_probe_ok:
            matcher = _ScopedIgnoreMatcher(root)
            for item in probe_items:
                if matcher.is_path_ignored_with_ancestors(item, is_dir=False):
                    covered.add(item.lower() if _CASE_FOLD_FS else item)
        missing_pats: List[str] = []
        if (LOCAL_CONFIG_REL_PATH.lower() if _CASE_FOLD_FS else LOCAL_CONFIG_REL_PATH) not in covered:
            missing_pats.append("/.tokenme/config.local.json")
        probe_root_key = LOCAL_ROOT_MANIFEST_NAME.lower() if _CASE_FOLD_FS else LOCAL_ROOT_MANIFEST_NAME
        probe_sub_key = (
            "_probe_dir/tokenme.local._probe.txt"
            if _CASE_FOLD_FS
            else "_probe_dir/TOKENME.local._probe.txt"
        )
        if probe_root_key not in covered or probe_sub_key not in covered:
            missing_pats.append("TOKENME.local*.txt")
        if missing_pats:
            excl_path = _resolve_git_info_exclude_write_path(root)
            if excl_path is None:
                print(
                    "[CONFIG ERROR] Exit 2: Could not resolve '<git-common-dir>/info/exclude' for '--init-local'.",
                    file=sys.stderr,
                )
                return 2
            try:
                _ensure_ignore_patterns_in_file(excl_path, missing_pats, dry_run=dry_run)
            except ConfigValidationError as exc:
                print(f"[CONFIG ERROR] Exit 2: {exc}", file=sys.stderr)
                return 2

    effective_max_size_kb = (
        max_size_kb if max_size_kb is not None else active_cfg.discovery.max_file_size_kb
    )
    max_size_bytes = max(1, effective_max_size_kb) * 1024
    sidecar_leaf_len = leaf_len if leaf_len is not None else DEFAULT_LEAF_HASH_LEN
    adr_hash_len = leaf_len if leaf_len is not None else DEFAULT_ADR_HASH_LEN

    local_disc = discover_local_overlay_targets(root, eff_local_cfg, cfg=active_cfg)
    verified_local_guard: Optional[Set[str]] = None
    if not dry_run:
        iso_err = _verify_local_overlay_git_isolation(root, local_disc.guard_rel_paths)
        if iso_err is not None:
            print(iso_err, file=sys.stderr)
            return 2
        verified_local_guard = {_normalize_guard_key(p) for p in local_disc.guard_rel_paths}

    try:
        class_a_extractors = load_trusted_class_a_extractors(root, active_cfg)
    except PluginExecutionError as exc:
        print(f"[PLUGIN ERROR] Exit 2: {exc}", file=sys.stderr)
        return 2

    public_sig_map: Dict[str, Dict[str, str]] = {}
    runtimes: List[str] = detect_runtimes(root)
    if local_disc.local_shards or local_disc.why_sidecars:
        ignore_ctx = _build_workspace_ignore_context(root, cfg=active_cfg)
        try:
            pub_adrs = discover_adr_records(
                root,
                leaf_len=adr_hash_len,
                include_sigs=True,
                ignore_ctx=ignore_ctx,
                cfg=active_cfg,
                excluded_rel_paths=local_disc.all_local_rel_set,
            )
        except Exception:
            pub_adrs = []
        pub_shards: List[Path] = []
        try:
            pub_records, _, runtimes, public_sig_map = scan_repository(
                root,
                max_size_bytes=max_size_bytes,
                leaf_len=sidecar_leaf_len,
                dry_run=True,
                adr_records=pub_adrs,
                discovered_shards=pub_shards,
                ignore_ctx=ignore_ctx,
                cfg=active_cfg,
                class_a_extractors=class_a_extractors,
                excluded_rel_paths=local_disc.all_local_rel_set,
            )
        except PluginExecutionError as exc:
            print(f"[PLUGIN ERROR] Exit 2: {exc}", file=sys.stderr)
            return 2
        if pub_shards:
            _, pub_all_rows = harvest_existing_shards(root, shard_paths=pub_shards)
            merge_harvested_rows_and_hydrate_symbols(pub_records, pub_all_rows, public_sig_map, None)

    advisories: List[str] = []
    loc_code, loc_err, local_outputs, local_why_writes, local_records = _compile_local_overlay_pass(
        root=root,
        local_cfg=eff_local_cfg,
        local_disc=local_disc,
        active_cfg=active_cfg,
        max_size_bytes=max_size_bytes,
        sidecar_leaf_len=sidecar_leaf_len,
        adr_hash_len=adr_hash_len,
        root_len=root_len,
        runtimes=runtimes,
        public_sig_map=public_sig_map,
        class_a_extractors=class_a_extractors,
        force_single=force_single,
        compact_mode=False,
        preserve_harvested=not force,
        advisories=advisories,
        check_git_isolation=not dry_run,
        verified_guard_paths=verified_local_guard,
    )
    if loc_code != 0:
        if loc_err:
            print(loc_err, file=sys.stderr)
        return loc_code

    for adv in dict.fromkeys(advisories):
        print(adv, file=sys.stderr)

    if not dry_run:
        if config_needs_write:
            atomic_commit_outputs(
                root,
                {root / LOCAL_CONFIG_REL_PATH: _serialize_local_config_file(eff_local_cfg)},
                clean_stale_shards=False,
            )
        _flush_pending_skim_stubs(root, local_records)
        atomic_commit_outputs(
            root,
            {**local_why_writes, **local_outputs},
            clean_stale_shards=True,
            known_existing_shards=local_disc.local_shards,
        )

    local_root_doc = local_outputs.get(root / LOCAL_ROOT_MANIFEST_NAME, "")
    m_lsr = LOCAL_STATE_ROOT_PATTERN.search(local_root_doc)
    lsr_str = m_lsr.group(2) if m_lsr else "UNKNOWN"
    prefix = "[DRY-RUN] " if dry_run else ""
    print(
        f"[OK] {prefix}{cli_cmd} v{VERSION} initialized local overlay ({len(local_records)} files across "
        f"{len(local_outputs)} shard(s)) | LOCAL_STATE_ROOT: {lsr_str}"
    )
    return 0


def _hydrate_declared_col4_sigs(
    all_rows: Dict[str, HarvestedRow],
    disk_map: Dict[str, FileRecord],
    sig_map: Dict[str, Dict[str, str]],
) -> None:
    for rel_p, h_row in all_rows.items():
        rec = disk_map.get(rel_p)
        if rec is not None and h_row.ast_signature:
            clean_col4 = sanitize_table_code_cell(h_row.ast_signature)
            m_syms = RE_AGENT_DECLARED_SYMS.match(clean_col4)
            if m_syms is not None:
                sig_bucket = sig_map.setdefault(rel_p, {"*": rec.struct_sig})
                for tok in m_syms.group("body_list").split(","):
                    tok_clean = tok.strip()
                    if tok_clean and tok_clean.lower() not in {"none", "side-effect", "side-effect-only"}:
                        sig_bucket[tok_clean] = rec.struct_sig


def _triage_shard_blocks(
    shard_states: Dict[str, HarvestedShardState],
    *,
    root_manifest_name: str,
    active_cfg: EffectiveConfig,
    cli_cmd: str,
    budget_advisory_action: str,
    blocking_items: List[TriageItem],
    advisory_items: List[TriageItem],
    live_topology_sig_map: Optional[Dict[str, Dict[str, str]]] = None,
    allow_local_manifests: bool = False,
) -> None:
    has_child_shards = any(k != root_manifest_name for k in shard_states)
    for rel_shard, st in sorted(shard_states.items()):
        for start_line, end_line, block_id, header_text in st.bootstrap_blocks:
            anchor_str = f"Lines {start_line}-{end_line}" if end_line > start_line else f"Line {start_line}"
            blocking_items.append(
                TriageItem(
                    item_type="UNFILLED_BOOTSTRAP",
                    target_shard=rel_shard,
                    line_anchor=anchor_str,
                    block_id=block_id,
                    current_text=header_text,
                    recommended_action=f"Populate {block_id} block at {anchor_str} in {rel_shard} and run `{cli_cmd}`.",
                )
            )

        alerted_lines: Set[int] = set()
        for ln_no, alert_text in st.directive_alerts:
            alerted_lines.add(ln_no)
            blocking_items.append(
                TriageItem(
                    item_type="TOPOLOGY_OR_BUDGET_ALERT",
                    target_shard=rel_shard,
                    line_anchor=f"Line {ln_no}",
                    block_id="HEADER_DIRECTIVE",
                    current_text=alert_text,
                    recommended_action=f"Resolve directive at Line {ln_no} in {rel_shard} and run `{cli_cmd}`.",
                )
            )

        if live_topology_sig_map is not None:
            raw_edges, _ = _parse_topology_block_lines(st.topology_entries)
            for ln_no, edge_clean in raw_edges:
                if (ln_no - 1) in alerted_lines:
                    continue
                m = RE_TOPOLOGY_EDGE.match(edge_clean)
                if m is None:
                    blocking_items.append(
                        TriageItem(
                            item_type="TOPOLOGY_OR_BUDGET_ALERT",
                            target_shard=rel_shard,
                            line_anchor=f"Line {ln_no}",
                            block_id="TOPOLOGY",
                            current_text=f"[STALE_EDGE] Malformed topology edge syntax: {edge_clean}",
                            recommended_action=f"Fix malformed [TOPOLOGY] edge at Line {ln_no} in {rel_shard} and run `{cli_cmd}`.",
                        )
                    )
                    continue
                sf, ss = m.group("src_file"), m.group("src_sym")
                df, ds = m.group("dst_file"), m.group("dst_sym")
                old_sig = m.group("sig")
                src_sig = (
                    "tokenme"
                    if _is_allowed_manifest_endpoint(sf, allow_local_manifests=allow_local_manifests)
                    else live_topology_sig_map.get(sf, {}).get(ss)
                )
                dst_sig = (
                    "tokenme"
                    if _is_allowed_manifest_endpoint(df, allow_local_manifests=allow_local_manifests)
                    else live_topology_sig_map.get(df, {}).get(ds)
                )
                if src_sig is None or dst_sig is None:
                    missing = f"{sf}::{ss}" if src_sig is None else f"{df}::{ds}"
                    blocking_items.append(
                        TriageItem(
                            item_type="TOPOLOGY_OR_BUDGET_ALERT",
                            target_shard=rel_shard,
                            line_anchor=f"Line {ln_no}",
                            block_id="TOPOLOGY",
                            current_text=f"[STALE_EDGE] Anchor '{missing}' missing from workspace AST/structure.",
                            recommended_action=f"Update or remove stale [TOPOLOGY] edge at Line {ln_no} in {rel_shard} and run `{cli_cmd}`.",
                        )
                    )
                    continue
                live_edge_sig = short_sig_hex(f"{sf}::{ss}={src_sig}->{df}::{ds}={dst_sig}")
                if not old_sig or old_sig.lower() != live_edge_sig.lower():
                    blocking_items.append(
                        TriageItem(
                            item_type="TOPOLOGY_OR_BUDGET_ALERT",
                            target_shard=rel_shard,
                            line_anchor=f"Line {ln_no}",
                            block_id="TOPOLOGY",
                            current_text=f"[SIG_DRIFT: {old_sig or 'NONE'}->{live_edge_sig}] {edge_clean}",
                            recommended_action=f"Verify [TOPOLOGY] edge at Line {ln_no} in {rel_shard}, then run `{cli_cmd} --ack` or delete `[#sig:old]`.",
                        )
                    )

        legacy_budget_sections: Set[str] = set()
        for ln_no, sec_name, budget_text in st.legacy_budget_lines:
            if sec_name:
                legacy_budget_sections.add(sec_name)
            advisory_items.append(
                TriageItem(
                    item_type="BUDGET_OVERAGE (ADVISORY)",
                    target_shard=rel_shard,
                    line_anchor=f"Line {ln_no}",
                    block_id=sec_name or "HEADER_DIRECTIVE",
                    current_text=budget_text,
                    recommended_action=budget_advisory_action,
                )
            )

        tier_spec = active_cfg.archetypes.state_tiers[_resolve_shard_tier(rel_shard, has_child_shards)]
        block_findings = _inspect_shard_blocks(st, tier_spec)
        for block_id, ov_ln_no, tag in block_findings.invalid_ovrds:
            blocking_items.append(
                TriageItem(
                    item_type="INVALID_OVRD_LOCK",
                    target_shard=rel_shard,
                    line_anchor=f"Line {ov_ln_no}",
                    block_id=block_id,
                    current_text=f"[#ovrd:{tag}]",
                    recommended_action=f"Run `{cli_cmd} --sync` to strip invalid [#ovrd] lock.",
                )
            )
        for block_id, anchor_str, detail in block_findings.budget_overages:
            if block_id in legacy_budget_sections:
                continue
            advisory_items.append(
                TriageItem(
                    item_type="BUDGET_OVERAGE (ADVISORY)",
                    target_shard=rel_shard,
                    line_anchor=anchor_str,
                    block_id=block_id,
                    current_text=f"{block_id} {detail}",
                    recommended_action=budget_advisory_action,
                )
            )


def _triage_tracked_rows(
    all_rows: Dict[str, HarvestedRow],
    disk_map: Dict[str, FileRecord],
    *,
    strict_bytes: bool,
    cli_cmd: str,
    budget_advisory_action: str,
    blocking_items: List[TriageItem],
    advisory_items: List[TriageItem],
    stale_rows_out: Optional[List[Tuple[str, HarvestedRow, FileRecord, Optional[Tuple[str, str]]]]] = None,
) -> None:
    for rel_path, h_row in sorted(all_rows.items()):
        rec = disk_map.get(rel_path)
        if rec is None:
            blocking_items.append(
                TriageItem(
                    item_type="ORPHANED_ENTRY",
                    target_shard=h_row.shard_rel_posix,
                    line_anchor=f"Line {h_row.line_number}",
                    tracked_file=rel_path,
                    current_row=h_row.raw_row,
                    recommended_action=f"Run `{cli_cmd}` to prune deleted file {rel_path} from {h_row.shard_rel_posix}.",
                )
            )
            continue
        if any(tok in h_row.role_summary for tok in UNFILLED_ROLE_PLACEHOLDERS):
            blocking_items.append(
                TriageItem(
                    item_type="UNFILLED_BOOTSTRAP",
                    target_shard=h_row.shard_rel_posix,
                    line_anchor=f"Line {h_row.line_number}",
                    tracked_file=rel_path,
                    current_row=h_row.raw_row,
                    recommended_action=f"Inspect {rel_path} and populate Declarative Role at Line {h_row.line_number} in {h_row.shard_rel_posix}.",
                )
            )
            continue

        prior_drift, prose_only, expected_ovrd, row_ovrds, has_valid_ovrd = _verify_file_role_ovrd(
            h_row.role_summary
        )
        is_non_skim_svg = (
            rec.opaque_info is not None
            and rec.opaque_info.modality == "VECTOR_SVG"
            and not rec.opaque_info.sidecar_rel_path
        )
        has_live_drift = h_row.content_hash.lower() != rec.content_hash.lower() and (
            (rec.is_opaque and not is_non_skim_svg)
            or h_row.struct_sig.lower() != rec.struct_sig.lower()
            or strict_bytes
        )
        if prior_drift is not None or has_live_drift:
            if stale_rows_out is not None:
                stale_rows_out.append((rel_path, h_row, rec, prior_drift))
            else:
                if prior_drift is not None:
                    delta_str = (
                        f"{prior_drift[0]} -> {rec.struct_sig} "
                        f"({h_row.content_hash}:{h_row.struct_sig} manifest -> {rec.content_hash}:{rec.struct_sig} disk)"
                    )
                else:
                    delta_str = f"{h_row.content_hash}:{h_row.struct_sig} (manifest) -> {rec.content_hash}:{rec.struct_sig} (disk)"
                blocking_items.append(
                    TriageItem(
                        item_type="STALE_HASH (MAJOR_DELTA)",
                        target_shard=h_row.shard_rel_posix,
                        line_anchor=f"Line {h_row.line_number}",
                        tracked_file=rel_path,
                        hash_delta=delta_str,
                        diff_metrics=f"File Total: {rec.line_count} lines | Ratio: N/A (local overlay)",
                        current_row=h_row.raw_row,
                        recommended_action=f"READ_FILE_DIRECTLY. Inspect {rel_path} and update Line {h_row.line_number} in {h_row.shard_rel_posix} or run `{cli_cmd} --ack {rel_path}`.",
                    )
                )

        if row_ovrds and not has_valid_ovrd:
            bad_tag = next((t for t in row_ovrds if t != expected_ovrd), row_ovrds[0])
            blocking_items.append(
                TriageItem(
                    item_type="INVALID_OVRD_LOCK",
                    target_shard=h_row.shard_rel_posix,
                    line_anchor=f"Line {h_row.line_number}",
                    tracked_file=rel_path,
                    current_row=h_row.raw_row,
                    current_text=f"[#ovrd:{bad_tag}]",
                    recommended_action=f"Run `{cli_cmd} --sync` to strip invalid [#ovrd] lock.",
                )
            )
        role_bytes = utf8_byte_len(prose_only)
        if not has_valid_ovrd and role_bytes > rec.b_hard:
            advisory_items.append(
                TriageItem(
                    item_type="BUDGET_OVERAGE (ADVISORY)",
                    target_shard=h_row.shard_rel_posix,
                    line_anchor=f"Line {h_row.line_number}",
                    tracked_file=rel_path,
                    current_row=h_row.raw_row,
                    current_text=f"Role summary is {role_bytes} B > {rec.b_hard} B ceiling (target <={rec.b_target} B).",
                    recommended_action=budget_advisory_action,
                )
            )


def _triage_untracked_and_skims(
    root: Path,
    records: Sequence[FileRecord],
    disk_map: Dict[str, FileRecord],
    all_rows: Dict[str, HarvestedRow],
    shard_states: Dict[str, HarvestedShardState],
    skim_paths: Sequence[Path],
    *,
    root_manifest_name: str,
    shard_prefix: str,
    cli_cmd: str,
    blocking_items: List[TriageItem],
) -> None:
    for rel_path, rec in sorted(disk_map.items()):
        if rel_path not in all_rows:
            slug = _RE_SUBSYSTEM_SLUG.sub("-", rec.subsystem.lower())
            candidate_shard = f"{rec.subsystem}/{shard_prefix}.{slug}.txt"
            owning_shard = candidate_shard if candidate_shard in shard_states else root_manifest_name
            blocking_items.append(
                TriageItem(
                    item_type="UNTRACKED_ARTIFACT",
                    target_shard=owning_shard,
                    line_anchor="APPEND_ROW",
                    tracked_file=rel_path,
                    disk_hash=f"{rec.content_hash}:{rec.struct_sig}",
                    hash_delta=f"NONE -> {rec.content_hash}:{rec.struct_sig}",
                    recommended_action=(
                        f"Read first 30 lines of {rel_path}, run `{cli_cmd}` to scaffold row in "
                        f"{owning_shard}, and populate its Declarative Role."
                    ),
                )
            )

    cold_assets = [r.rel_path for r in records if r.opaque_info and r.opaque_info.is_cold_payload]
    precomputed_payload_hashes = {
        r.rel_path: r.opaque_info.source_hash
        for r in records
        if r.opaque_info is not None
    }
    _, skim_triage_findings, asset_coupled_digests = _validate_skim_sidecars(
        root,
        skim_paths,
        precomputed_payload_hashes=precomputed_payload_hashes,
    )
    for stype, target_skim, tracked_asset, detail in skim_triage_findings:
        if stype == "UNFILLED_BOOTSTRAP":
            rec_act = (
                f"Inspect {tracked_asset or target_skim}, hydrate {target_skim} "
                f"(remove UNHYDRATED_STUB and <PENDING:), and run `{cli_cmd} --sync`."
            )
        elif stype == "ORPHANED_ENTRY":
            rec_act = f"Remove or link {target_skim} in its parent primary skim sidecar and run `{cli_cmd} --sync`."
        else:
            rec_act = f"Re-sync or fix headers in {target_skim} and run `{cli_cmd} --sync`."
        blocking_items.append(
            TriageItem(
                item_type=stype,
                target_shard=target_skim,
                line_anchor="Line 1",
                tracked_file=tracked_asset,
                current_text=detail,
                recommended_action=rec_act,
            )
        )
    for rel_cold in sorted(cold_assets):
        if rel_cold not in asset_coupled_digests:
            expected_skim = f"{rel_cold}{SKIM_SIDECAR_SUFFIX}"
            blocking_items.append(
                TriageItem(
                    item_type="UNFILLED_BOOTSTRAP",
                    target_shard=expected_skim,
                    line_anchor="Line 1",
                    tracked_file=rel_cold,
                    current_text=f"COLD_PAYLOAD asset `{rel_cold}` is missing primary skim sidecar `{expected_skim}`.",
                    recommended_action=f"Run `{cli_cmd} --sync` to scaffold `{expected_skim}`, then hydrate it.",
                )
            )


def _triage_adr_ledger(
    shard_states: Dict[str, HarvestedShardState],
    live_adr_map: Dict[str, ADRRecord],
    *,
    root_manifest_name: str,
    decisions_shard_name: str,
    active_cfg: EffectiveConfig,
    cli_cmd: str,
    blocking_items: List[TriageItem],
    stale_adrs_out: Optional[List[Tuple[str, HarvestedADRRow, ADRRecord, Optional[Tuple[str, str]]]]] = None,
) -> None:
    auth_adr_shard = (
        decisions_shard_name
        if decisions_shard_name in shard_states
        else root_manifest_name
    )
    harvested_adrs = shard_states[auth_adr_shard].adr_row_map if auth_adr_shard in shard_states else {}
    for rel_adr, h_adr in sorted(harvested_adrs.items()):
        if rel_adr not in live_adr_map:
            blocking_items.append(
                TriageItem(
                    item_type="ORPHANED_ENTRY",
                    target_shard=h_adr.shard_rel_posix,
                    line_anchor=f"Line {h_adr.line_number}",
                    tracked_file=rel_adr,
                    current_row=h_adr.raw_row,
                    recommended_action=f"Run `{cli_cmd} --sync` to prune deleted ADR {rel_adr} from {h_adr.shard_rel_posix}.",
                )
            )
    for rel_adr, live_adr in sorted(live_adr_map.items()):
        if rel_adr not in harvested_adrs:
            blocking_items.append(
                TriageItem(
                    item_type="UNTRACKED_ARTIFACT",
                    target_shard=auth_adr_shard,
                    line_anchor="APPEND_ROW",
                    tracked_file=rel_adr,
                    disk_hash=live_adr.leaf_hash,
                    hash_delta=f"NONE -> {live_adr.leaf_hash}",
                    recommended_action=f"Run `{cli_cmd} --sync` to index ADR {rel_adr} into {auth_adr_shard}.",
                )
            )
            continue
        h_adr = harvested_adrs[rel_adr]
        if live_adr.canonical_status in ("Superseded", "Deprecated"):
            if not _RE_INACTIVE_TP.fullmatch(h_adr.touchpoints.strip()) or h_adr.status not in (
                "Superseded",
                "Deprecated",
            ):
                blocking_items.append(
                    TriageItem(
                        item_type="ADR_DRIFT",
                        target_shard=h_adr.shard_rel_posix,
                        line_anchor=f"Line {h_adr.line_number}",
                        tracked_file=rel_adr,
                        hash_delta=f"{h_adr.hash_8hex} -> {live_adr.leaf_hash}",
                        current_row=h_adr.raw_row,
                        recommended_action=f"Run `{cli_cmd} --sync` to compact inactive ADR {rel_adr}.",
                    )
                )
            continue
        drift_pair, bare_tp = strip_adr_drift_prefix(h_adr.touchpoints)
        if (
            not bare_tp
            or bare_tp == "-"
            or ADR_UNFILLED_TOUCHPOINTS_STUB in bare_tp
            or any(tok in bare_tp for tok in UNFILLED_ROLE_PLACEHOLDERS)
        ):
            if live_adr.has_tier1_touchpoints:
                blocking_items.append(
                    TriageItem(
                        item_type="ADR_DRIFT",
                        target_shard=h_adr.shard_rel_posix,
                        line_anchor=f"Line {h_adr.line_number}",
                        tracked_file=rel_adr,
                        hash_delta=f"{h_adr.hash_8hex} -> {live_adr.leaf_hash}",
                        current_row=h_adr.raw_row,
                        recommended_action=f"Run `{cli_cmd} --sync` to ingest Tier-1 Touchpoints header for {rel_adr}.",
                    )
                )
            else:
                blocking_items.append(
                    TriageItem(
                        item_type="UNFILLED_BOOTSTRAP",
                        target_shard=h_adr.shard_rel_posix,
                        line_anchor=f"Line {h_adr.line_number}",
                        tracked_file=rel_adr,
                        block_id="ADRS",
                        current_row=h_adr.raw_row,
                        recommended_action=(
                            f"Read {rel_adr} and populate 1..{ADR_TOUCHPOINT_MAX_ITEMS} noun-only coordinates "
                            f"(<={active_cfg.discovery.adr_touchpoints_max_bytes} B) at Line {h_adr.line_number} "
                            f"in {h_adr.shard_rel_posix}, then run `{cli_cmd} --sync`."
                        ),
                    )
                )
            continue
        v_err = validate_adr_touchpoints_cell(
            rel_adr,
            live_adr.canonical_status,
            bare_tp,
            max_bytes=active_cfg.discovery.adr_touchpoints_max_bytes,
        )
        if v_err is not None:
            blocking_items.append(
                TriageItem(
                    item_type="ADR_TOUCHPOINT_INVALID",
                    target_shard=h_adr.shard_rel_posix,
                    line_anchor=f"Line {h_adr.line_number}",
                    tracked_file=rel_adr,
                    current_text=f"[{v_err[0]}] {v_err[1]}",
                    current_row=h_adr.raw_row,
                    recommended_action=(
                        f"Fix touchpoints grammar at Line {h_adr.line_number} in {h_adr.shard_rel_posix} "
                        f"and run `{cli_cmd} --sync`."
                    ),
                )
            )
        if not live_adr.has_tier1_touchpoints and (
            drift_pair is not None or h_adr.hash_8hex.lower() != live_adr.leaf_hash.lower()
        ):
            if stale_adrs_out is not None:
                stale_adrs_out.append((rel_adr, h_adr, live_adr, drift_pair))
            else:
                delta_str = (
                    f"{drift_pair[0]} -> {live_adr.leaf_hash}"
                    if drift_pair is not None
                    else f"{h_adr.hash_8hex} (manifest) -> {live_adr.leaf_hash} (disk)"
                )
                blocking_items.append(
                    TriageItem(
                        item_type="ADR_DRIFT",
                        target_shard=h_adr.shard_rel_posix,
                        line_anchor=f"Line {h_adr.line_number}",
                        tracked_file=rel_adr,
                        hash_delta=delta_str,
                        diff_metrics=f"File Total: {live_adr.line_count} lines | Ratio: N/A (local overlay)",
                        current_row=h_adr.raw_row,
                        recommended_action=(
                            f"Inspect {rel_adr}. Update noun-only touchpoints (removing `[ADR_DRIFT: ...]`) at Line {h_adr.line_number} "
                            f"in {h_adr.shard_rel_posix}, or run `{cli_cmd} --ack {rel_adr}` if blast radius is unchanged."
                        ),
                    )
                )
        elif live_adr.has_tier1_touchpoints and (
            h_adr.hash_8hex.lower() != live_adr.leaf_hash.lower()
            or h_adr.touchpoints.strip() != live_adr.effective_touchpoints
        ):
            blocking_items.append(
                TriageItem(
                    item_type="ADR_DRIFT",
                    target_shard=h_adr.shard_rel_posix,
                    line_anchor=f"Line {h_adr.line_number}",
                    tracked_file=rel_adr,
                    hash_delta=f"{h_adr.hash_8hex} (manifest) -> {live_adr.leaf_hash} (disk)",
                    current_row=h_adr.raw_row,
                    recommended_action=f"Run `{cli_cmd} --sync` to sync deterministic Tier-1 ADR header/hash for {rel_adr}.",
                )
            )


def _collect_local_triage_items(
    root: Path,
    local_cfg: LocalOverlayConfig,
    local_disc: LocalOverlayDiscovery,
    active_cfg: EffectiveConfig,
    max_size_bytes: int,
    leaf_len: int,
    eff_adr_len: int,
    strict_bytes: bool,
    public_sig_map: Dict[str, Dict[str, str]],
    class_a_extractors: Dict[str, Callable[[str, str], object]],
    cli_cmd: str,
) -> Tuple[int, Optional[str], List[TriageItem], List[TriageItem]]:
    (
        scan_code,
        scan_err,
        local_adr_records,
        local_records,
        _,
        local_sig_map,
    ) = _scan_local_overlay_tree(
        root,
        local_disc,
        active_cfg,
        max_size_bytes=max_size_bytes,
        leaf_len=leaf_len,
        eff_adr_len=eff_adr_len,
        class_a_extractors=class_a_extractors,
    )
    if scan_code != 0:
        return scan_code, scan_err, [], []

    shard_states, all_rows = harvest_existing_shards(root, shard_paths=local_disc.local_shards)
    disk_map: Dict[str, FileRecord] = {r.rel_path: r for r in local_records}
    combined_sig_map: Dict[str, Dict[str, str]] = {**public_sig_map, **local_sig_map}
    _hydrate_declared_col4_sigs(all_rows, disk_map, combined_sig_map)

    blocking_items: List[TriageItem] = []
    advisory_items: List[TriageItem] = []
    budget_advisory_action = (
        "Optional advisory (non-blocking): Condense prose within byte ceiling if losslessly compressible; otherwise leave intact."
    )

    if LOCAL_ROOT_MANIFEST_NAME not in shard_states:
        blocking_items.append(
            TriageItem(
                item_type="UNTRACKED_ARTIFACT",
                target_shard=LOCAL_ROOT_MANIFEST_NAME,
                line_anchor="Line 1",
                tracked_file=LOCAL_ROOT_MANIFEST_NAME,
                current_text=f"Missing `{LOCAL_ROOT_MANIFEST_NAME}` while `{LOCAL_CONFIG_REL_PATH}` is present.",
                recommended_action=f"Run `{cli_cmd} --sync` to generate `{LOCAL_ROOT_MANIFEST_NAME}`.",
            )
        )

    _triage_shard_blocks(
        shard_states,
        root_manifest_name=LOCAL_ROOT_MANIFEST_NAME,
        active_cfg=active_cfg,
        cli_cmd=cli_cmd,
        budget_advisory_action=budget_advisory_action,
        blocking_items=blocking_items,
        advisory_items=advisory_items,
        live_topology_sig_map=combined_sig_map,
        allow_local_manifests=True,
    )
    _triage_tracked_rows(
        all_rows,
        disk_map,
        strict_bytes=strict_bytes,
        cli_cmd=cli_cmd,
        budget_advisory_action=budget_advisory_action,
        blocking_items=blocking_items,
        advisory_items=advisory_items,
    )
    _triage_untracked_and_skims(
        root,
        local_records,
        disk_map,
        all_rows,
        shard_states,
        local_disc.skim_sidecars,
        root_manifest_name=LOCAL_ROOT_MANIFEST_NAME,
        shard_prefix=LOCAL_SHARD_PREFIX,
        cli_cmd=cli_cmd,
        blocking_items=blocking_items,
    )

    local_adr_map: Dict[str, ADRRecord] = {a.rel_posix: a for a in local_adr_records}
    _, why_blocking, why_advisories = _validate_why_sidecars(
        root,
        local_disc.why_sidecars,
        all_rows=all_rows,
        live_sigs_by_file=combined_sig_map,
        cli_cmd=cli_cmd,
        valid_targets=(set(disk_map) | set(local_adr_map)) if local_disc.why_sidecars else set(),
    )
    blocking_items.extend(why_blocking)
    advisory_items.extend(why_advisories)

    _triage_adr_ledger(
        shard_states,
        local_adr_map,
        root_manifest_name=LOCAL_ROOT_MANIFEST_NAME,
        decisions_shard_name=LOCAL_DECISIONS_SHARD_FILENAME,
        active_cfg=active_cfg,
        cli_cmd=cli_cmd,
        blocking_items=blocking_items,
    )
    return 0, None, blocking_items, advisory_items


def run_triage_dispatcher(
    root: Path,
    max_size_bytes: int,
    leaf_len: int,
    strict_bytes: bool = False,
    custom_adr_dir: Optional[str] = None,
    cfg: Optional[EffectiveConfig] = None,
    adr_hash_len: Optional[int] = None,
    allow_plugins: bool = False,
    public_only: bool = False,
) -> Tuple[List[TriageItem], int]:
    """
    ADR-015 & ADR-016: Scans all shards and disk files in memory, emitting the deterministic
    maintenance queue without requiring the LLM agent to read clean manifests.
    """
    cli_cmd = _cli_cmd_hint()
    active_cfg = cfg if cfg is not None else DEFAULT_EFFECTIVE_CONFIG
    trust_err = verify_required_plugin_trust(
        root, active_cfg, allow_plugins=allow_plugins, mode_label="--triage", require_class_b=False
    )
    if trust_err is not None:
        print(trust_err, file=sys.stderr)
        return [], 2
    local_cfg: Optional[LocalOverlayConfig] = None
    local_disc: Optional[LocalOverlayDiscovery] = None
    if not public_only:
        try:
            local_cfg = load_local_config(root)
        except ConfigValidationError as exc:
            print(f"[CONFIG ERROR] Exit 2: {exc}", file=sys.stderr)
            return [], 2
        if local_cfg is not None:
            local_disc = discover_local_overlay_targets(root, local_cfg, cfg=active_cfg)
            iso_err = _verify_local_overlay_git_isolation(root, local_disc.guard_rel_paths)
            if iso_err is not None:
                print(iso_err, file=sys.stderr)
                return [], 2
    try:
        class_a_extractors = load_trusted_class_a_extractors(root, active_cfg)
    except PluginExecutionError as exc:
        print(f"[PLUGIN ERROR] Exit 2: {exc}", file=sys.stderr)
        return [], 2
    eff_adr_len = _resolve_adr_hash_len(leaf_len, adr_hash_len)
    public_excluded = local_disc.all_local_rel_set if local_disc is not None else None
    ignore_ctx = _build_workspace_ignore_context(root, cfg=active_cfg)
    adr_records = discover_adr_records(
        root,
        leaf_len=eff_adr_len,
        custom_dir=custom_adr_dir,
        include_sigs=True,
        ignore_ctx=ignore_ctx,
        cfg=active_cfg,
        excluded_rel_paths=public_excluded,
    )
    discovered_shards: List[Path] = []
    orphaned_local_shards: List[Path] = []
    discovered_skim_sidecars: List[Path] = []
    discovered_legacy_l3: List[Path] = []
    discovered_why_sidecars: List[Path] = []
    try:
        records, _, _, workspace_sig_map = scan_repository(
            root,
            max_size_bytes=max_size_bytes,
            leaf_len=leaf_len,
            dry_run=True,
            adr_records=adr_records,
            discovered_shards=discovered_shards,
            ignore_ctx=ignore_ctx,
            cfg=active_cfg,
            discovered_skim_sidecars=discovered_skim_sidecars,
            discovered_legacy_l3=discovered_legacy_l3,
            discovered_why_sidecars=discovered_why_sidecars,
            class_a_extractors=class_a_extractors,
            local_shards_out=orphaned_local_shards,
            excluded_rel_paths=public_excluded,
        )
    except PluginExecutionError as exc:
        print(f"[PLUGIN ERROR] Exit 2: {exc}", file=sys.stderr)
        return [], 2
    if not public_only and local_cfg is None and orphaned_local_shards:
        print(_format_orphaned_local_manifest_error(root, orphaned_local_shards), file=sys.stderr)
        return [], 2
    preloaded_shard_texts: Dict[str, str] = {}
    legacy_reason = _detect_legacy_v2_artifacts(
        root, discovered_shards, discovered_legacy_l3, preloaded_texts=preloaded_shard_texts
    )
    if legacy_reason is not None:
        print(_format_legacy_v2_error(legacy_reason), file=sys.stderr)
        return [], 2
    porcelain_state = _query_git_porcelain_status(root)
    shard_states, all_rows = harvest_existing_shards(
        root, shard_paths=discovered_shards, preloaded_texts=preloaded_shard_texts
    )
    disk_map: Dict[str, FileRecord] = {r.rel_path: r for r in records}
    blocking_items: List[TriageItem] = []
    advisory_items: List[TriageItem] = []
    budget_advisory_action = (
        "Optional advisory (non-blocking): Condense prose within byte ceiling if losslessly compressible; otherwise leave intact."
    )
    _triage_shard_blocks(
        shard_states,
        root_manifest_name="TOKENME.txt",
        active_cfg=active_cfg,
        cli_cmd=cli_cmd,
        budget_advisory_action=budget_advisory_action,
        blocking_items=blocking_items,
        advisory_items=advisory_items,
    )

    stale_rows: List[Tuple[str, HarvestedRow, FileRecord, Optional[Tuple[str, str]]]] = []
    _triage_tracked_rows(
        all_rows,
        disk_map,
        strict_bytes=strict_bytes,
        cli_cmd=cli_cmd,
        budget_advisory_action=budget_advisory_action,
        blocking_items=blocking_items,
        advisory_items=advisory_items,
        stale_rows_out=stale_rows,
    )

    live_adr_map: Dict[str, ADRRecord] = {a.rel_posix: a for a in adr_records}
    stale_adrs: List[Tuple[str, HarvestedADRRow, ADRRecord, Optional[Tuple[str, str]]]] = []
    adr_blocking_items: List[TriageItem] = []
    _triage_adr_ledger(
        shard_states,
        live_adr_map,
        root_manifest_name="TOKENME.txt",
        decisions_shard_name=DECISIONS_SHARD_FILENAME,
        active_cfg=active_cfg,
        cli_cmd=cli_cmd,
        blocking_items=adr_blocking_items,
        stale_adrs_out=stale_adrs,
    )

    combined_stale_targets: List[Tuple[str, str, int]] = [
        (rp, hr.shard_rel_posix, rc.line_count) for rp, hr, rc, _ in stale_rows
    ]
    combined_stale_targets.extend(
        (rp, ha.shard_rel_posix, la.line_count) for rp, ha, la, _ in stale_adrs
    )
    git_metrics_map = (
        _resolve_batched_git_diff_metrics(
            root,
            combined_stale_targets,
            preloaded_porcelain=porcelain_state,
        )
        if combined_stale_targets
        else {}
    )
    diff_gate = active_cfg.control_loop.diff_efficiency_gate
    diff_gate_str = f"{diff_gate:.2f}"

    for rel_path, h_row, rec, prior_drift in stale_rows:
        added, deleted, ratio, git_cmd = git_metrics_map.get(rel_path, (None, None, None, None))
        if prior_drift is not None:
            orig_s0, _prev_s1 = prior_drift
            delta_str = (
                f"{orig_s0} -> {rec.struct_sig} "
                f"({h_row.content_hash}:{h_row.struct_sig} manifest -> {rec.content_hash}:{rec.struct_sig} disk)"
            )
        else:
            delta_str = f"{h_row.content_hash}:{h_row.struct_sig} (manifest) -> {rec.content_hash}:{rec.struct_sig} (disk)"
        if ratio is not None and ratio <= diff_gate and git_cmd:
            blocking_items.append(
                TriageItem(
                    item_type="STALE_HASH (MINOR_DELTA)",
                    target_shard=h_row.shard_rel_posix,
                    line_anchor=f"Line {h_row.line_number}",
                    tracked_file=rel_path,
                    hash_delta=delta_str,
                    diff_metrics=f"+{added} / -{deleted} lines (File Total: {rec.line_count} lines | Ratio: {ratio:.2f} <= {diff_gate_str})",
                    current_row=h_row.raw_row,
                    git_diff_cmd=git_cmd,
                    recommended_action=(
                        f"Run GIT_DIFF_CMD. If CURRENT_ROW blurb remains accurate, run "
                        f"`{cli_cmd} --ack {rel_path}`. Otherwise update Line {h_row.line_number} in {h_row.shard_rel_posix}."
                    ),
                )
            )
        else:
            ratio_str = f"{ratio:.2f} > {diff_gate_str}" if ratio is not None else "N/A (no git baseline)"
            metrics_str = (
                f"+{added} / -{deleted} lines (File Total: {rec.line_count} lines | Ratio: {ratio_str})"
                if added is not None
                else f"File Total: {rec.line_count} lines | Ratio: {ratio_str}"
            )
            blocking_items.append(
                TriageItem(
                    item_type="STALE_HASH (MAJOR_DELTA)",
                    target_shard=h_row.shard_rel_posix,
                    line_anchor=f"Line {h_row.line_number}",
                    tracked_file=rel_path,
                    hash_delta=delta_str,
                    diff_metrics=metrics_str,
                    current_row=h_row.raw_row,
                    recommended_action=f"READ_FILE_DIRECTLY. Inspect {rel_path} and update Line {h_row.line_number} in {h_row.shard_rel_posix}.",
                )
            )

    _triage_untracked_and_skims(
        root,
        records,
        disk_map,
        all_rows,
        shard_states,
        discovered_skim_sidecars,
        root_manifest_name="TOKENME.txt",
        shard_prefix="TOKENME",
        cli_cmd=cli_cmd,
        blocking_items=blocking_items,
    )

    if discovered_why_sidecars or (not public_only and local_cfg is not None and local_disc is not None):
        _hydrate_declared_col4_sigs(all_rows, disk_map, workspace_sig_map)

    _, why_blocking, why_advisories = _validate_why_sidecars(
        root,
        discovered_why_sidecars,
        all_rows=all_rows,
        live_sigs_by_file=workspace_sig_map,
        cli_cmd=cli_cmd,
        valid_targets=set(disk_map) if discovered_why_sidecars else set(),
    )
    blocking_items.extend(why_blocking)
    advisory_items.extend(why_advisories)

    blocking_items.extend(adr_blocking_items)

    for rel_adr, h_adr, live_adr, drift_pair in stale_adrs:
        added, deleted, ratio, git_cmd = git_metrics_map.get(rel_adr, (None, None, None, None))
        if drift_pair is not None:
            delta_str = f"{drift_pair[0]} -> {live_adr.leaf_hash}"
        else:
            delta_str = f"{h_adr.hash_8hex} (manifest) -> {live_adr.leaf_hash} (disk)"
        if ratio is not None and added is not None:
            cmp_op = "<=" if ratio <= diff_gate else ">"
            metrics_str = (
                f"+{added} / -{deleted} lines (File Total: {live_adr.line_count} lines | "
                f"Ratio: {ratio:.2f} {cmp_op} {diff_gate_str})"
            )
        else:
            metrics_str = f"File Total: {live_adr.line_count} lines | Ratio: N/A (no git baseline)"
        blocking_items.append(
            TriageItem(
                item_type="ADR_DRIFT",
                target_shard=h_adr.shard_rel_posix,
                line_anchor=f"Line {h_adr.line_number}",
                tracked_file=rel_adr,
                hash_delta=delta_str,
                diff_metrics=metrics_str,
                current_row=h_adr.raw_row,
                git_diff_cmd=git_cmd,
                recommended_action=(
                    f"Inspect {rel_adr}. Update noun-only touchpoints (removing `[ADR_DRIFT: ...]`) at Line {h_adr.line_number} "
                    f"in {h_adr.shard_rel_posix}, or run `{cli_cmd} --ack {rel_adr}` if blast radius is unchanged."
                ),
            )
        )

    if porcelain_state is not None:
        indexed_untracked = _collect_untracked_indexed_paths(records, adr_records, porcelain_state[1])
        if indexed_untracked:
            advisory_items.append(
                TriageItem(
                    item_type="UNTRACKED_INDEXED_FILES (ADVISORY)",
                    target_shard="TOKENME.txt",
                    line_anchor="GIT_WORKTREE",
                    tracked_file=", ".join(indexed_untracked[:5]),
                    current_text=_format_untracked_indexed_advisory(indexed_untracked),
                    recommended_action=f"Stage intended files with `git add` prior to commit (or exclude local scratch files), then run `{cli_cmd} --check --staged`.",
                )
            )
        if active_cfg.config_present:
            cfg_xy = porcelain_state[0].get(".tokenme/config.json", "")
            if cfg_xy.strip():
                advisory_items.append(
                    TriageItem(
                        item_type="CONFIG_MODIFIED (ADVISORY)",
                        target_shard="TOKENME.txt",
                        line_anchor=".tokenme/config.json",
                        tracked_file=".tokenme/config.json",
                        current_text=f".tokenme/config.json has uncommitted changes ({cfg_xy.strip()}). Verify human authorization on control-plane edits.",
                        recommended_action="Inspect `git diff HEAD -- .tokenme/config.json` (human-governed read-only control plane for agents) and stage or revert before release.",
                    )
                )
        for rel_plug, _ in active_cfg.plugin_digests:
            plug_xy = porcelain_state[0].get(rel_plug, "")
            if plug_xy.strip():
                advisory_items.append(
                    TriageItem(
                        item_type="PLUGIN_MODIFIED (ADVISORY)",
                        target_shard="TOKENME.txt",
                        line_anchor=rel_plug,
                        tracked_file=rel_plug,
                        current_text=f"{rel_plug} has uncommitted changes ({plug_xy.strip()}). Verify human authorization and re-trust if approved.",
                        recommended_action=f"Inspect `git diff HEAD -- {rel_plug}` and run `{cli_cmd} --trust-plugins` if approved.",
                    )
                )

    if not public_only and local_cfg is not None and local_disc is not None:
        loc_code, loc_err, loc_blocking, loc_advisories = _collect_local_triage_items(
            root=root,
            local_cfg=local_cfg,
            local_disc=local_disc,
            active_cfg=active_cfg,
            max_size_bytes=max_size_bytes,
            leaf_len=leaf_len,
            eff_adr_len=eff_adr_len,
            strict_bytes=strict_bytes,
            public_sig_map=workspace_sig_map,
            class_a_extractors=class_a_extractors,
            cli_cmd=cli_cmd,
        )
        if loc_code != 0:
            if loc_err:
                print(loc_err, file=sys.stderr)
            return [], loc_code
        blocking_items.extend(loc_blocking)
        advisory_items.extend(loc_advisories)

    all_items = blocking_items + advisory_items
    if not blocking_items and not advisory_items:
        print("=== TOKENME MAINTENANCE QUEUE (STATE: CLEAN | ITEMS: 0) ===")
        return all_items, 0

    if not blocking_items:
        print(f"=== TOKENME MAINTENANCE QUEUE (STATE: CLEAN | ADVISORIES: {len(advisory_items)}) ===\n")
    elif not advisory_items:
        print(f"=== TOKENME MAINTENANCE QUEUE (STATE: DIRTY | ITEMS: {len(blocking_items)}) ===\n")
    else:
        print(
            f"=== TOKENME MAINTENANCE QUEUE (STATE: DIRTY | ITEMS: {len(blocking_items)} | ADVISORIES: {len(advisory_items)}) ===\n"
        )
    for idx, it in enumerate(all_items, start=1):
        print(f"[{idx}] TYPE: {it.item_type}")
        print(f"    TARGET_SHARD:       {it.target_shard}")
        print(f"    LINE_ANCHOR:        {it.line_anchor}")
        if it.tracked_file:
            print(f"    TRACKED_FILE:       {it.tracked_file}")
        if it.block_id:
            print(f"    BLOCK_ID:           {it.block_id}")
        if it.current_text:
            print(f"    CURRENT_TEXT:       {it.current_text}")
        if it.disk_hash:
            print(f"    DISK_HASH:          {it.disk_hash}")
        if it.hash_delta:
            print(f"    HASH_DELTA:         {it.hash_delta}")
        if it.diff_metrics:
            print(f"    DIFF_METRICS:       {it.diff_metrics}")
        if it.current_row:
            print(f"    CURRENT_ROW:        {it.current_row}")
        if it.git_diff_cmd:
            print(f"    GIT_DIFF_CMD:       {it.git_diff_cmd}")
        print(f"    RECOMMENDED_ACTION: {it.recommended_action}\n")
    return all_items, 0


def _malformed_topology_edge_mentions_target(
    edge_clean: str, ack_target_set: Set[str]
) -> bool:
    """Return True if a malformed [TOPOLOGY] edge line references any acknowledged target file."""
    head = re.split(r"\s+:\s+", edge_clean, maxsplit=1)[0]
    for side in head.split("->"):
        side_s = side.strip()
        if not side_s:
            continue
        first_word = side_s.split()[0]
        raw_file = (
            first_word.split("::", 1)[0]
            .split(":", 1)[0]
            .strip("`'\"")
            .replace("\\", "/")
        )
        while raw_file.startswith("./"):
            raw_file = raw_file[2:]
        raw_file = raw_file.lstrip("/")
        if raw_file in ack_target_set:
            return True
    return False


def run_atomic_ack(
    root: Path,
    ack_files: List[str],
    max_size_bytes: int,
    leaf_len: int,
    root_len: int,
    custom_adr_dir: Optional[str] = None,
    cfg: Optional[EffectiveConfig] = None,
    adr_hash_len: Optional[int] = None,
    allow_plugins: bool = False,
) -> int:
    """
    ADR-015 Sec 2.4 & ADR-016 HC-02:
    Validates that target files are tracked, filled, and free of [STALE_EDGE] errors,
    then updates their hashes, re-locks [TOPOLOGY] [#sig] tags, and recomputes STATE_ROOTs.
    """
    cli_cmd = _cli_cmd_hint()
    active_cfg = cfg if cfg is not None else DEFAULT_EFFECTIVE_CONFIG
    trust_err = verify_required_plugin_trust(
        root, active_cfg, allow_plugins=allow_plugins, mode_label="--ack", require_class_b=False
    )
    if trust_err is not None:
        print(trust_err, file=sys.stderr)
        return 2
    try:
        local_cfg = load_local_config(root)
    except ConfigValidationError as exc:
        print(f"[CONFIG ERROR] Exit 2: {exc}", file=sys.stderr)
        return 2
    local_disc: Optional[LocalOverlayDiscovery] = None
    verified_local_guard: Optional[Set[str]] = None
    if local_cfg is not None:
        local_disc = discover_local_overlay_targets(root, local_cfg, cfg=active_cfg)
        iso_err = _verify_local_overlay_git_isolation(root, local_disc.guard_rel_paths)
        if iso_err is not None:
            print(iso_err, file=sys.stderr)
            return 2
        verified_local_guard = {_normalize_guard_key(p) for p in local_disc.guard_rel_paths}
    try:
        class_a_extractors = load_trusted_class_a_extractors(root, active_cfg)
    except PluginExecutionError as exc:
        print(f"[PLUGIN ERROR] Exit 2: {exc}", file=sys.stderr)
        return 2
    eff_adr_len = _resolve_adr_hash_len(leaf_len, adr_hash_len)
    normalized_targets: List[str] = []
    seen_targets: Set[str] = set()
    for raw_f in ack_files:
        rel_s = _normalize_repo_rel_path(root, raw_f)
        if rel_s is None:
            print(f"[ERROR] File outside repository root: {raw_f}", file=sys.stderr)
            return 2
        if is_why_sidecar_filename(Path(rel_s).name):
            parent_rel = rel_s[: -len(WHY_SIDECAR_SUFFIX)]
            if not parent_rel or not (root / parent_rel).is_file():
                print(
                    f"[WHY ACK REJECTED] Exit 2: Orphaned why sidecar `{rel_s}` has no parent file `{parent_rel}` on disk.",
                    file=sys.stderr,
                )
                return 2
            rel_s = parent_rel
        if rel_s not in seen_targets:
            seen_targets.add(rel_s)
            normalized_targets.append(rel_s)

    for target in normalized_targets:
        if not (root / target).is_file():
            print(
                f"[ACK REJECTED] Exit 2: Cannot acknowledge untracked artifact `{target}`; run `{cli_cmd}` first.",
                file=sys.stderr,
            )
            return 2

    public_excluded = local_disc.all_local_rel_set if local_disc is not None else None
    ignore_ctx = _build_workspace_ignore_context(root, cfg=active_cfg)
    adr_records = discover_adr_records(
        root,
        leaf_len=eff_adr_len,
        custom_dir=custom_adr_dir,
        include_sigs=True,
        ignore_ctx=ignore_ctx,
        cfg=active_cfg,
        excluded_rel_paths=public_excluded,
    )
    discovered_shards: List[Path] = []
    orphaned_local_shards: List[Path] = []
    discovered_legacy_l3: List[Path] = []
    discovered_why_sidecars: List[Path] = []
    try:
        records, quarantine_log, runtimes, workspace_sig_map = scan_repository(
            root,
            max_size_bytes=max_size_bytes,
            leaf_len=leaf_len,
            dry_run=True,
            adr_records=adr_records,
            discovered_shards=discovered_shards,
            ignore_ctx=ignore_ctx,
            cfg=active_cfg,
            discovered_legacy_l3=discovered_legacy_l3,
            discovered_why_sidecars=discovered_why_sidecars,
            class_a_extractors=class_a_extractors,
            local_shards_out=orphaned_local_shards,
            excluded_rel_paths=public_excluded,
        )
    except PluginExecutionError as exc:
        print(f"[PLUGIN ERROR] Exit 2: {exc}", file=sys.stderr)
        return 2
    if local_cfg is None and orphaned_local_shards:
        print(_format_orphaned_local_manifest_error(root, orphaned_local_shards), file=sys.stderr)
        return 2
    preloaded_shard_texts: Dict[str, str] = {}
    legacy_reason = _detect_legacy_v2_artifacts(
        root, discovered_shards, discovered_legacy_l3, preloaded_texts=preloaded_shard_texts
    )
    if legacy_reason is not None:
        print(_format_legacy_v2_error(legacy_reason), file=sys.stderr)
        return 2
    shard_states, all_rows = harvest_existing_shards(
        root, shard_paths=discovered_shards, preloaded_texts=preloaded_shard_texts
    )
    rec_map = {r.rel_path: r for r in records}
    adr_map = {a.rel_posix: a for a in adr_records}
    all_adr_rows = _collect_harvested_adr_map(shard_states)

    local_candidate_rels: Set[str] = set()
    if local_cfg is not None and local_disc is not None:
        local_candidate_rels = {
            p.relative_to(root).as_posix() for p in local_disc.decision_paths
        } | {
            p.relative_to(root).as_posix() for p in local_disc.file_paths
        }

    pub_targets: List[str] = []
    non_pub_targets: List[str] = []
    for target in normalized_targets:
        if target in rec_map or target in adr_map:
            pub_targets.append(target)
        elif local_cfg is not None and target in local_candidate_rels:
            non_pub_targets.append(target)
        else:
            print(
                f"[ACK REJECTED] Exit 2: Cannot acknowledge untracked artifact `{target}`; run `{cli_cmd}` first.",
                file=sys.stderr,
            )
            return 2

    pub_target_set = set(pub_targets)
    loc_shard_states: Dict[str, HarvestedShardState] = {}
    loc_all_rows: Dict[str, HarvestedRow] = {}
    preloaded_loc_whys: Dict[str, Tuple[bytes, ParsedWhySidecar]] = {}
    local_cross_referenced = False
    if local_cfg is not None and local_disc is not None and (non_pub_targets or pub_target_set):
        loc_shard_states, loc_all_rows = harvest_existing_shards(
            root, shard_paths=local_disc.local_shards
        )
        if pub_target_set:
            for st in loc_shard_states.values():
                raw_edges, _ = _parse_topology_block_lines(st.topology_entries)
                for _, edge_clean in raw_edges:
                    m = RE_TOPOLOGY_EDGE.match(edge_clean)
                    if m is not None and (
                        m.group("src_file") in pub_target_set or m.group("dst_file") in pub_target_set
                    ):
                        local_cross_referenced = True
                    elif m is None and _malformed_topology_edge_mentions_target(
                        edge_clean, pub_target_set
                    ):
                        local_cross_referenced = True
            for wp in sorted(local_disc.why_sidecars, key=lambda p: p.as_posix()):
                rel_why = wp.relative_to(root).as_posix()
                try:
                    raw_b = wp.read_bytes()
                except OSError:
                    continue
                pw_chk = parse_why_sidecar_bytes(rel_why, raw_b)
                preloaded_loc_whys[rel_why] = (raw_b, pw_chk)
                if any(wrow.watch_file in pub_target_set for wrow in pw_chk.rows):
                    local_cross_referenced = True

    local_adr_records: List[ADRRecord] = []
    local_records: List[FileRecord] = []
    local_quarantine: List[QuarantineEntry] = []
    local_sig_map: Dict[str, Dict[str, str]] = {}
    loc_rec_map: Dict[str, FileRecord] = {}
    loc_adr_map: Dict[str, ADRRecord] = {}
    loc_all_adr_rows: Dict[str, HarvestedADRRow] = {}
    loc_targets: List[str] = []
    touch_local = bool(
        local_cfg is not None
        and local_disc is not None
        and (non_pub_targets or local_cross_referenced)
    )
    if touch_local:
        assert local_cfg is not None and local_disc is not None
        (
            loc_scan_code,
            loc_scan_err,
            local_adr_records,
            local_records,
            local_quarantine,
            local_sig_map,
        ) = _scan_local_overlay_tree(
            root,
            local_disc,
            active_cfg,
            max_size_bytes=max_size_bytes,
            leaf_len=leaf_len,
            eff_adr_len=eff_adr_len,
            class_a_extractors=class_a_extractors,
        )
        if loc_scan_code != 0:
            if loc_scan_err:
                print(loc_scan_err, file=sys.stderr)
            return loc_scan_code
        loc_rec_map = {r.rel_path: r for r in local_records}
        loc_adr_map = {a.rel_posix: a for a in local_adr_records}
        loc_all_adr_rows = _collect_harvested_adr_map(
            loc_shard_states,
            root_manifest_name=LOCAL_ROOT_MANIFEST_NAME,
            decisions_shard_name=LOCAL_DECISIONS_SHARD_FILENAME,
        )
        for target in non_pub_targets:
            if target in loc_rec_map or target in loc_adr_map:
                loc_targets.append(target)
            else:
                print(
                    f"[ACK REJECTED] Exit 2: Cannot acknowledge untracked artifact `{target}`; run `{cli_cmd}` first.",
                    file=sys.stderr,
                )
                return 2

    def _validate_ack_tree_targets(
        targets: Sequence[str],
        t_adr_map: Dict[str, ADRRecord],
        t_all_adr_rows: Dict[str, HarvestedADRRow],
        t_rec_map: Dict[str, FileRecord],
        t_all_rows: Dict[str, HarvestedRow],
    ) -> Optional[str]:
        for target in targets:
            if target in t_adr_map:
                if target not in t_all_adr_rows:
                    return f"[ACK REJECTED] Exit 2: Cannot acknowledge untracked artifact `{target}`; run `{cli_cmd}` first."
                _, bare_tp = strip_adr_drift_prefix(t_all_adr_rows[target].touchpoints)
                v_err = validate_adr_touchpoints_cell(
                    target,
                    t_adr_map[target].canonical_status,
                    bare_tp,
                    max_bytes=active_cfg.discovery.adr_touchpoints_max_bytes,
                )
                if ADR_UNFILLED_TOUCHPOINTS_STUB in bare_tp or v_err is not None:
                    detail = v_err[1] if v_err is not None else f"Unfilled touchpoints on `{target}`."
                    return f"[ACK REJECTED] Exit 2: Cannot acknowledge invalid or unfilled ADR `{target}`: {detail}"
                continue
            if target not in t_all_rows or target not in t_rec_map:
                return f"[ACK REJECTED] Exit 2: Cannot acknowledge untracked artifact `{target}`; run `{cli_cmd}` first."
            row = t_all_rows[target]
            if any(tok in row.role_summary for tok in UNFILLED_ROLE_PLACEHOLDERS):
                return f"[ACK REJECTED] Exit 2: Cannot acknowledge unfilled `[BOOTSTRAP_REQUIRED]` entry for `{target}`; supply a declarative summary first."
        return None

    pub_val_err = _validate_ack_tree_targets(
        pub_targets, adr_map, all_adr_rows, rec_map, all_rows
    )
    if pub_val_err is not None:
        print(pub_val_err, file=sys.stderr)
        return 2
    loc_val_err = _validate_ack_tree_targets(
        loc_targets, loc_adr_map, loc_all_adr_rows, loc_rec_map, loc_all_rows
    )
    if loc_val_err is not None:
        print(loc_val_err, file=sys.stderr)
        return 2

    def _clean_topology_for_ack(
        t_shard_states: Dict[str, HarvestedShardState],
        t_ack_set: Set[str],
        t_sig_map: Dict[str, Dict[str, str]],
        allow_local_manifests: bool,
    ) -> Optional[str]:
        for st in t_shard_states.values():
            raw_edge_entries, ovrd_entries = _parse_topology_block_lines(st.topology_entries)
            cleaned_edges: List[Tuple[int, str]] = []
            for ln_no, edge_clean in raw_edge_entries:
                m = RE_TOPOLOGY_EDGE.match(edge_clean)
                if m is None:
                    if _malformed_topology_edge_mentions_target(edge_clean, t_ack_set):
                        return f"[ACK REJECTED] Exit 2: Malformed [TOPOLOGY] edge `{edge_clean}` references acknowledged target. Fix `[TOPOLOGY]` before `--ack`."
                    cleaned_edges.append((ln_no, edge_clean))
                    continue
                sf, ss = m.group("src_file"), m.group("src_sym")
                df, ds = m.group("dst_file"), m.group("dst_sym")
                if sf in t_ack_set or df in t_ack_set:
                    if not (
                        _anchor_exists(sf, ss, t_sig_map, allow_local_manifests=allow_local_manifests)
                        and _anchor_exists(df, ds, t_sig_map, allow_local_manifests=allow_local_manifests)
                    ):
                        return f"[ACK REJECTED] Exit 2: `{sf}::{ss} -> {df}::{ds}` references a deleted symbol (`[STALE_EDGE]`). Fix `[TOPOLOGY]` before `--ack`."
                    edge_clean = RE_SIG_TAG.sub("", edge_clean).strip()
                cleaned_edges.append((ln_no, edge_clean))
            for ov_ln_no, ov_tag in ovrd_entries:
                cleaned_edges.append((ov_ln_no, f"# [#ovrd:{ov_tag}]"))
            st.topology_entries = cleaned_edges
        return None

    def _process_why_acks(
        t_why_paths: Sequence[Path],
        t_rec_map: Dict[str, FileRecord],
        t_sig_map: Dict[str, Dict[str, str]],
        t_direct_targets: Sequence[str],
        t_watched_targets: Optional[Set[str]] = None,
        preloaded_whys: Optional[Dict[str, Tuple[bytes, ParsedWhySidecar]]] = None,
    ) -> Tuple[Optional[str], Dict[Path, str], Dict[str, bytes]]:
        why_by_target: Dict[str, Path] = {}
        why_bytes_by_rel: Dict[str, bytes] = {}
        parsed_by_target: Dict[str, ParsedWhySidecar] = {}
        for wp in sorted(t_why_paths, key=lambda p: p.as_posix()):
            rel_why = wp.relative_to(root).as_posix()
            cached = preloaded_whys.get(rel_why) if preloaded_whys is not None else None
            if cached is not None:
                raw_b, pw_cached = cached
            else:
                try:
                    raw_b = wp.read_bytes()
                except OSError:
                    continue
                pw_cached = None
            why_bytes_by_rel[rel_why] = raw_b
            expected_target = rel_why[: -len(WHY_SIDECAR_SUFFIX)]
            why_by_target[expected_target] = wp
            target_rec = t_rec_map.get(expected_target)
            if target_rec is not None:
                target_rec.has_why_sidecar = True
            if pw_cached is not None:
                parsed_by_target[expected_target] = pw_cached
            elif t_watched_targets:
                parsed_by_target[expected_target] = parse_why_sidecar_bytes(rel_why, raw_b)

        ack_target_order: List[str] = list(t_direct_targets)
        seen_ack_w: Set[str] = set(ack_target_order)
        if t_watched_targets:
            for exp_t, pw in sorted(parsed_by_target.items()):
                if exp_t not in seen_ack_w and any(
                    wrow.watch_file in t_watched_targets for wrow in pw.rows
                ):
                    seen_ack_w.add(exp_t)
                    ack_target_order.append(exp_t)

        why_writes: Dict[Path, str] = {}
        for target in ack_target_order:
            wp = why_by_target.get(target)
            if wp is None:
                continue
            rel_why = wp.relative_to(root).as_posix()
            raw_b = why_bytes_by_rel[rel_why]
            pw = parsed_by_target.get(target) or parse_why_sidecar_bytes(rel_why, raw_b)
            if pw.syntax_errors:
                first_ln, first_err = pw.syntax_errors[0]
                return (
                    f"[WHY ACK REJECTED] Exit 2: Syntax error in `{rel_why}` Line {first_ln}: {first_err}",
                    {},
                    {},
                )
            if pw.declared_target != target:
                return (
                    f"[WHY ACK REJECTED] Exit 2: `{rel_why}` TARGET `{pw.declared_target}` does not match `{target}`.",
                    {},
                    {},
                )
            target_sigs = t_sig_map.get(target, {})
            new_row_sigs: List[Tuple[Optional[str], Optional[str]]] = []
            human_locked_drifts: List[str] = []
            any_changed = False
            is_direct = target in t_direct_targets
            for wrow in pw.rows:
                if wrow.anchor not in target_sigs:
                    return (
                        f"[WHY ACK REJECTED] Exit 2: ORPHANED_WHY_ANCHOR `{wrow.anchor}` in `{rel_why}` Line {wrow.line_no} is missing from `{target}`.",
                        {},
                        {},
                    )
                live_sig = target_sigs[wrow.anchor]
                out_sig = live_sig if is_direct else wrow.recorded_sig
                anchor_drifted = is_direct and (wrow.recorded_sig != live_sig)
                if anchor_drifted:
                    any_changed = True
                out_csig: Optional[str] = wrow.check_sig
                check_drifted = False
                if wrow.watch_file is not None and wrow.watch_anchor is not None:
                    update_watch = is_direct or (
                        t_watched_targets is not None and wrow.watch_file in t_watched_targets
                    )
                    if update_watch:
                        watch_sigs = t_sig_map.get(wrow.watch_file, {})
                        if wrow.watch_anchor not in watch_sigs:
                            return (
                                f"[WHY ACK REJECTED] Exit 2: ORPHANED_WHY_ANCHOR watched target `{wrow.watch_file}::{wrow.watch_anchor}` in `{rel_why}` Line {wrow.line_no} is missing.",
                                {},
                                {},
                            )
                        live_csig = watch_sigs[wrow.watch_anchor]
                        check_drifted = wrow.check_sig != live_csig
                        if check_drifted:
                            any_changed = True
                        out_csig = live_csig
                if wrow.is_human_locked and (anchor_drifted or check_drifted):
                    parts_desc: List[str] = []
                    if anchor_drifted:
                        parts_desc.append(f"{wrow.anchor} ({wrow.recorded_sig or 'NONE'}->{live_sig})")
                    if check_drifted and wrow.watch_file is not None and wrow.watch_anchor is not None:
                        parts_desc.append(
                            f"Check {wrow.watch_file}::{wrow.watch_anchor} ({wrow.check_sig or 'NONE'}->{out_csig})"
                        )
                    human_locked_drifts.append(
                        f"  - Line {wrow.line_no}: {'; '.join(parts_desc)} - {wrow.rationale}"
                    )
                new_row_sigs.append((out_sig, out_csig))
            if human_locked_drifts:
                drifted_summary = "\n".join(human_locked_drifts)
                if not _confirm_interactive_tty_why_ack(rel_why, drifted_summary):
                    return "", {}, {}
            if any_changed:
                restamped_text = _render_why_sidecar_text(pw, new_row_sigs)
                why_writes[wp] = restamped_text
                why_bytes_by_rel[rel_why] = restamped_text.encode("utf-8")
        return None, why_writes, why_bytes_by_rel

    advisories: List[str] = []
    pub_outputs: Dict[Path, str] = {}
    pub_why_writes: Dict[Path, str] = {}
    if pub_targets:
        merge_harvested_rows_and_hydrate_symbols(
            records,
            all_rows,
            workspace_sig_map,
            advisories,
            ack_targets=pub_target_set,
        )
        merge_harvested_adr_rows(adr_records, shard_states, ack_targets=pub_target_set)
        topo_err = _clean_topology_for_ack(
            shard_states, pub_target_set, workspace_sig_map, allow_local_manifests=False
        )
        if topo_err is not None:
            print(topo_err, file=sys.stderr)
            return 2
        why_err, pub_why_writes, pub_why_bytes = _process_why_acks(
            discovered_why_sidecars, rec_map, workspace_sig_map, pub_targets
        )
        if why_err is not None:
            if why_err:
                print(why_err, file=sys.stderr)
            return 2
        pub_outputs = build_documents(
            root=root,
            records=records,
            adr_records=adr_records,
            quarantine_log=quarantine_log,
            runtimes=runtimes,
            harvested_shards=shard_states,
            workspace_sig_map=workspace_sig_map,
            root_len=root_len,
            advisories=advisories,
            cfg=active_cfg,
            why_sidecars_by_rel=pub_why_bytes,
        )
    elif touch_local:
        merge_harvested_rows_and_hydrate_symbols(records, all_rows, workspace_sig_map, None)

    loc_outputs: Dict[Path, str] = {}
    loc_why_writes: Dict[Path, str] = {}
    if touch_local:
        assert local_cfg is not None and local_disc is not None
        combined_sig_map: Dict[str, Dict[str, str]] = {**workspace_sig_map, **local_sig_map}
        loc_target_set = set(loc_targets)
        merge_harvested_rows_and_hydrate_symbols(
            local_records,
            loc_all_rows,
            combined_sig_map,
            advisories,
            ack_targets=loc_target_set,
        )
        merge_harvested_adr_rows(
            local_adr_records,
            loc_shard_states,
            ack_targets=loc_target_set,
            root_manifest_name=LOCAL_ROOT_MANIFEST_NAME,
            decisions_shard_name=LOCAL_DECISIONS_SHARD_FILENAME,
        )
        loc_topo_err = _clean_topology_for_ack(
            loc_shard_states,
            loc_target_set | pub_target_set,
            combined_sig_map,
            allow_local_manifests=True,
        )
        if loc_topo_err is not None:
            print(loc_topo_err, file=sys.stderr)
            return 2
        loc_why_err, loc_why_writes, loc_why_bytes = _process_why_acks(
            local_disc.why_sidecars,
            loc_rec_map,
            combined_sig_map,
            loc_targets,
            t_watched_targets=pub_target_set if pub_target_set else None,
            preloaded_whys=preloaded_loc_whys if preloaded_loc_whys else None,
        )
        if loc_why_err is not None:
            if loc_why_err:
                print(loc_why_err, file=sys.stderr)
            return 2
        loc_outputs = build_documents(
            root=root,
            records=local_records,
            adr_records=local_adr_records,
            quarantine_log=local_quarantine,
            runtimes=runtimes,
            harvested_shards=loc_shard_states,
            workspace_sig_map=combined_sig_map,
            root_len=root_len,
            advisories=advisories,
            cfg=active_cfg,
            why_sidecars_by_rel=loc_why_bytes,
            is_local_overlay=True,
            local_cfg=local_cfg,
            local_config_bytes=canonical_local_config_bytes(local_cfg),
        )
        planned_loc_skims = [
            rec.opaque_info.sidecar_rel_path
            for rec in local_records
            if rec.opaque_info is not None
            and rec.opaque_info.is_cold_payload
            and rec.opaque_info.sidecar_rel_path
            and rec.opaque_info.pending_stub_bytes is not None
        ]
        planned_loc_shards = [p.relative_to(root).as_posix() for p in loc_outputs]
        shard_iso_err = _verify_new_local_overlay_paths(
            root, planned_loc_skims + planned_loc_shards, verified_local_guard
        )
        if shard_iso_err is not None:
            print(shard_iso_err, file=sys.stderr)
            return 2

    for adv in dict.fromkeys(advisories):
        print(adv, file=sys.stderr)
    if pub_targets:
        _flush_pending_skim_stubs(root, records)
        atomic_commit_outputs(
            root,
            {**pub_why_writes, **pub_outputs},
            clean_stale_shards=True,
            known_existing_shards=discovered_shards,
        )
    if touch_local:
        assert local_disc is not None
        _flush_pending_skim_stubs(root, local_records)
        atomic_commit_outputs(
            root,
            {**loc_why_writes, **loc_outputs},
            clean_stale_shards=True,
            known_existing_shards=local_disc.local_shards,
        )
    print(f"[OK] Acknowledged {len(normalized_targets)} file(s) and cascaded Merkle STATE_ROOTs.")
    return 0


def _is_interactive_tty() -> bool:
    if not (sys.stdin.isatty() and sys.stdout.isatty()):
        print(
            "[OVERRIDE REJECTED] Exit 2: `--override-budget` requires an interactive human TTY session.",
            file=sys.stderr,
        )
        return False
    return True


def _prompt_tty_csprng_challenge(
    banner_text: str,
    action_desc: str,
    reject_prefix: str,
    abort_prefix: str,
    require_tty_msg: str,
) -> bool:
    """Prompt an interactive controlling terminal (CONIN$ / /dev/tty) for a 4-char CSPRNG confirmation code."""
    if not (sys.stdin.isatty() and sys.stdout.isatty()):
        print(f"{reject_prefix} Exit 2: {require_tty_msg}", file=sys.stderr)
        return False
    challenge = "".join(secrets.choice(_CHALLENGE_ALPHABET) for _ in range(4))
    tty_dev = "CONIN$" if os.name == "nt" else "/dev/tty"
    prompt = (
        f"{banner_text}\n"
        f"Enter 4-character challenge code [{challenge}] to {action_desc}: "
    )
    try:
        with open(tty_dev, "r", encoding="utf-8") as tty_in:
            sys.stdout.write(prompt)
            sys.stdout.flush()
            resp = tty_in.readline().strip()
    except OSError as exc:
        print(
            f"{reject_prefix} Exit 2: Unable to open controlling terminal ({tty_dev}): {exc}",
            file=sys.stderr,
        )
        return False
    if resp != challenge:
        print(f"{abort_prefix} Exit 2: Challenge code mismatch.", file=sys.stderr)
        return False
    return True


def _confirm_interactive_tty_override(
    target_label: str, metrics_desc: str, expected_sig: str
) -> bool:
    return _prompt_tty_csprng_challenge(
        banner_text=f"[BUDGET OVERRIDE] Target: {target_label} ({metrics_desc})",
        action_desc=f"stamp [#ovrd:{expected_sig}]",
        reject_prefix="[OVERRIDE REJECTED]",
        abort_prefix="[OVERRIDE ABORTED]",
        require_tty_msg="`--override-budget` requires an interactive human TTY session.",
    )


_DEFAULT_CONFIRM_INTERACTIVE_TTY_OVERRIDE = _confirm_interactive_tty_override


def _confirm_interactive_tty_why_ack(
    rel_why_posix: str, drifted_rows_summary: str
) -> bool:
    """Require interactive TTY CSPRNG confirmation before acknowledging drifted HUMAN_LOCKED *.why.txt constraints."""
    return _prompt_tty_csprng_challenge(
        banner_text=f"[HUMAN_LOCKED WHY ACK] Sidecar: {rel_why_posix}\n{drifted_rows_summary}",
        action_desc=f"re-lock HUMAN_LOCKED constraints in {rel_why_posix}",
        reject_prefix="[WHY ACK REJECTED]",
        abort_prefix="[WHY ACK ABORTED]",
        require_tty_msg=(
            f"'{rel_why_posix}' contains drifted HUMAN_LOCKED causal constraint(s); "
            "interactive human TTY confirmation is required."
        ),
    )


_DEFAULT_CONFIRM_INTERACTIVE_TTY_WHY_ACK = _confirm_interactive_tty_why_ack


def _plugin_git_config_key(rel_plugin_posix: str) -> str:
    """Derive a collision-free, Git-grammar-safe local config key for a declared plugin path."""
    # Why: Git <varname> forbids underscores, slashes, dots, and leading digits (^[A-Za-z][A-Za-z0-9-]*$), so prefix with `p-` and append a 12-hex path hash.
    stem = rel_plugin_posix.lower().removeprefix(".tokenme/plugins/").removesuffix(".py")
    stem_slug = re.sub(r"[^a-z0-9]+", "-", stem).strip("-") or "plugin"
    path_h12 = hashlib.sha256(rel_plugin_posix.encode("utf-8")).hexdigest()[:12]
    slug_part = stem_slug[:32].strip("-") or "plugin"
    return f"tokenme.trustedPlugin.p-{slug_part}-{path_h12}"


def _query_local_trusted_plugin_entries(root: Path) -> List[Tuple[str, str]]:
    """Query all locally trusted plugin config key/digest pairs from `git config --local`."""
    if not _has_own_git_marker(root):
        return []
    try:
        # Why: Git preserves subsection case (`trustedPlugin`) and `--get-regexp` uses POSIX REG_EXTENDED without REG_ICASE.
        proc = subprocess.run(
            [
                _GIT_EXECUTABLE,
                "-C",
                str(root),
                "config",
                "--local",
                "--get-regexp",
                r"^tokenme\.trusted[Pp]lugin\.",
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=5,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        return []
    if proc.returncode != 0 or not proc.stdout:
        return []
    entries: List[Tuple[str, str]] = []
    for raw_line in proc.stdout.splitlines():
        stripped = raw_line.strip()
        if not stripped:
            continue
        parts = stripped.split(None, 1)
        if len(parts) == 2:
            entries.append((parts[0], parts[1].strip().lower()))
    return entries


def _query_local_trusted_plugins(root: Path) -> Dict[str, str]:
    return {k.lower(): v for k, v in _query_local_trusted_plugin_entries(root)}


def _confirm_interactive_tty_plugin_trust(
    plugin_digests: Sequence[Tuple[str, str]],
) -> bool:
    lines = ["[PLUGIN TRUST APPROVAL] Declared .tokenme/plugins/ scripts to trust locally:"]
    for rel, sha64 in plugin_digests:
        lines.append(f"  - {rel}  sha256:{sha64}")
    return _prompt_tty_csprng_challenge(
        banner_text="\n".join(lines),
        action_desc=f"trust {len(plugin_digests)} plugin(s) in local Git config",
        reject_prefix="[PLUGIN TRUST REJECTED]",
        abort_prefix="[PLUGIN TRUST ABORTED]",
        require_tty_msg="`--trust-plugins` requires an interactive human TTY session; use `--allow-plugins` in CI.",
    )


_DEFAULT_CONFIRM_INTERACTIVE_TTY_PLUGIN_TRUST = _confirm_interactive_tty_plugin_trust


def run_trust_plugins(root: Path, cfg: EffectiveConfig) -> int:
    if not _has_own_git_marker(root):
        print(
            "[PLUGIN TRUST REJECTED] Exit 2: '--trust-plugins' requires a Git repository (<root>/.git); use '--allow-plugins' for non-Git directories.",
            file=sys.stderr,
        )
        return 2
    if not cfg.plugin_digests:
        print("[NOTICE] No plugins declared in '.tokenme/config.json'.", file=sys.stderr)
        return 1
    if not _confirm_interactive_tty_plugin_trust(cfg.plugin_digests):
        return 2
    for rel, sha64 in cfg.plugin_digests:
        key = _plugin_git_config_key(rel)
        try:
            proc = subprocess.run(
                [_GIT_EXECUTABLE, "-C", str(root), "config", "--local", key, sha64],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=5,
                check=False,
            )
        except (OSError, subprocess.SubprocessError) as exc:
            print(
                f"[PLUGIN TRUST REJECTED] Exit 2: Failed to write local Git config for '{rel}': {exc}",
                file=sys.stderr,
            )
            return 2
        if proc.returncode != 0:
            detail = (proc.stderr or proc.stdout or f"git exit {proc.returncode}").strip()
            print(
                f"[PLUGIN TRUST REJECTED] Exit 2: Failed to write local Git config for '{rel}': {detail}",
                file=sys.stderr,
            )
            return 2
    print(f"[OK] Trusted {len(cfg.plugin_digests)} plugin(s) in local Git configuration.")
    return 0


def run_untrust_plugins(root: Path) -> int:
    """Revoke all locally trusted .tokenme/plugins/ keys from untracked `git config --local`."""
    if not _has_own_git_marker(root):
        print(
            "[ERROR] '--untrust-plugins' requires a Git repository (<root>/.git).",
            file=sys.stderr,
        )
        return 1
    entries = _query_local_trusted_plugin_entries(root)
    unique_keys = list(dict.fromkeys(k for k, _ in entries))
    # Why: Batch revocation via `--remove-section` in O(1) subprocesses instead of per-key `--unset-all` loops.
    sections = list(dict.fromkeys(k.rsplit(".", 1)[0] for k in unique_keys if "." in k))
    for sec in sections:
        try:
            proc = subprocess.run(
                [_GIT_EXECUTABLE, "-C", str(root), "config", "--local", "--remove-section", sec],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=5,
                check=False,
            )
        except (OSError, subprocess.SubprocessError) as exc:
            print(
                f"[ERROR] Failed to remove local Git trust section '{sec}': {exc}",
                file=sys.stderr,
            )
            return 1
        if proc.returncode != 0:
            detail = (proc.stderr or proc.stdout or f"git exit {proc.returncode}").strip()
            print(
                f"[ERROR] Failed to remove local Git trust section '{sec}': {detail}",
                file=sys.stderr,
            )
            return 1
    print(f"[OK] Revoked local execution trust for {len(unique_keys)} plugin key(s).")
    return 0


def verify_required_plugin_trust(
    root: Path,
    cfg: EffectiveConfig,
    allow_plugins: bool,
    mode_label: str,
    require_class_b: bool,
) -> Optional[str]:
    if require_class_b:
        required_paths = [p for p, _ in cfg.plugin_digests]
    else:
        required_paths = sorted({p for _, p in cfg.plugins.symbol_extractors})
    if not required_paths or allow_plugins:
        return None
    trusted_map = _query_local_trusted_plugins(root)
    digest_map = dict(cfg.plugin_digests)
    untrusted = [
        p
        for p in required_paths
        if trusted_map.get(_plugin_git_config_key(p).lower()) != digest_map.get(p)
    ]
    if not untrusted:
        return None
    return (
        f"[UNTRUSTED_PLUGIN_REQUIRED] Exit 2: Untrusted plugin(s) required for '{mode_label}' "
        f"({', '.join(untrusted)}). Inspect plugin source and run "
        f"'{_cli_cmd_hint()} --trust-plugins' interactively, or pass '--allow-plugins' in CI."
    )


def _parse_override_target(
    root: Path, target_spec: str
) -> Tuple[Optional[Tuple[str, str, str]], Optional[str]]:
    spec_clean = target_spec.strip()
    for block in ("PURPOSE", "TOPOLOGY"):
        if spec_clean == block:
            return (block, "TOKENME.txt", ""), None
        suffix = f":{block}"
        if spec_clean.endswith(suffix):
            raw_shard = spec_clean[: -len(suffix)]
            shard_rel = _normalize_repo_rel_path(root, raw_shard) if raw_shard else "TOKENME.txt"
            if shard_rel is None:
                return None, f"[OVERRIDE REJECTED] Exit 2: Shard outside repository root: {target_spec}"
            return (block, shard_rel or "TOKENME.txt", ""), None
    file_rel = _normalize_repo_rel_path(root, spec_clean)
    if file_rel is None:
        return None, f"[OVERRIDE REJECTED] Exit 2: File outside repository root: {target_spec}"
    return ("FILE", "TOKENME.txt", file_rel), None


def _prepare_purpose_override(
    shard_rel: str,
    shard_states: Dict[str, HarvestedShardState],
    has_child_shards: bool,
    cfg: Optional[EffectiveConfig] = None,
) -> Tuple[Optional[Tuple[str, str, str, Callable[[], None]]], Optional[str]]:
    active_cfg = cfg if cfg is not None else DEFAULT_EFFECTIVE_CONFIG
    st = shard_states.get(shard_rel)
    if st is None:
        return None, f"[OVERRIDE REJECTED] Exit 2: Shard `{shard_rel}` not found."
    if not st.purpose_entries or any("[BOOTSTRAP_REQUIRED" in ln for _, ln in st.purpose_entries):
        return (
            None,
            f"[OVERRIDE REJECTED] Exit 2: `{shard_rel}:[PURPOSE]` is unpopulated (`[BOOTSTRAP_REQUIRED]`).",
        )
    cleaned, _, byte_len, expected_sig, _, _ = _extract_purpose_state(
        st.purpose_entries,
        compute_expected_always=True,
    )
    tier_spec = active_cfg.archetypes.state_tiers[_resolve_shard_tier(shard_rel, has_child_shards)]
    target_label = f"{shard_rel}:[PURPOSE]"
    metrics_desc = f"{byte_len} B / {tier_spec.purpose_max_bytes} B ceiling"

    def _apply() -> None:
        stamped_purpose = list(cleaned)
        stamped_purpose[-1] = f"{stamped_purpose[-1]} [#ovrd:{expected_sig}]"
        st.purpose_entries = [(idx + 1, ln) for idx, ln in enumerate(stamped_purpose)]

    return (target_label, metrics_desc, expected_sig, _apply), None


def _prepare_topology_override(
    shard_rel: str,
    shard_states: Dict[str, HarvestedShardState],
    workspace_sig_map: Dict[str, Dict[str, str]],
    has_child_shards: bool,
    cfg: Optional[EffectiveConfig] = None,
    allow_local_manifests: bool = False,
) -> Tuple[Optional[Tuple[str, str, str, Callable[[], None]]], Optional[str]]:
    active_cfg = cfg if cfg is not None else DEFAULT_EFFECTIVE_CONFIG
    st = shard_states.get(shard_rel)
    if st is None:
        return None, f"[OVERRIDE REJECTED] Exit 2: Shard `{shard_rel}` not found."
    if any(ln.strip().startswith("# [STALE_EDGE:") for _, ln in st.topology_entries):
        return (
            None,
            f"[OVERRIDE REJECTED] Exit 2: `{shard_rel}:[TOPOLOGY]` contains `[STALE_EDGE]`; fix topology first.",
        )
    raw_edge_entries, _ = _parse_topology_block_lines(st.topology_entries)
    if not raw_edge_entries:
        return (
            None,
            f"[OVERRIDE REJECTED] Exit 2: `{shard_rel}:[TOPOLOGY]` is unpopulated (`[BOOTSTRAP_REQUIRED]`).",
        )
    bare_edges: List[str] = []
    cleaned_edges: List[Tuple[int, str]] = []
    for ln_no, edge_line in raw_edge_entries:
        m = RE_TOPOLOGY_EDGE.match(edge_line)
        if not m:
            return (
                None,
                f"[OVERRIDE REJECTED] Exit 2: `{shard_rel}:[TOPOLOGY]` contains malformed edge syntax (`[STALE_EDGE]`).",
            )
        sf, ss = m.group("src_file"), m.group("src_sym")
        df, ds = m.group("dst_file"), m.group("dst_sym")
        mech = m.group("mech").strip()
        if not (
            _anchor_exists(sf, ss, workspace_sig_map, allow_local_manifests=allow_local_manifests)
            and _anchor_exists(df, ds, workspace_sig_map, allow_local_manifests=allow_local_manifests)
        ):
            return (
                None,
                f"[OVERRIDE REJECTED] Exit 2: `{shard_rel}:[TOPOLOGY]` edge `{sf}::{ss} -> {df}::{ds}` references a missing anchor (`[STALE_EDGE]`).",
            )
        bare_edges.append(f"{sf}::{ss} -> {df}::{ds} : {mech}")
        cleaned_edges.append((ln_no, edge_line))
    _, total_bytes, expected_sig, _ = _extract_topology_ovrd_state(
        bare_edges, [], compute_expected_always=True
    )
    tier_spec = active_cfg.archetypes.state_tiers[_resolve_shard_tier(shard_rel, has_child_shards)]
    target_label = f"{shard_rel}:[TOPOLOGY]"
    metrics_desc = (
        f"{len(bare_edges)} edges ({total_bytes} B) / "
        f"{tier_spec.topology_max_edges} edges ({tier_spec.topology_max_bytes} B) ceiling"
    )

    def _apply() -> None:
        st.topology_entries = cleaned_edges + [(0, f"# [#ovrd:{expected_sig}]")]

    return (target_label, metrics_desc, expected_sig, _apply), None


def _prepare_file_override(
    file_rel: str,
    records: List[FileRecord],
    all_rows: Dict[str, HarvestedRow],
) -> Tuple[Optional[Tuple[str, str, str, Callable[[], None]]], Optional[str]]:
    row = all_rows.get(file_rel)
    rec = next((r for r in records if r.rel_path == file_rel), None)
    if row is None or rec is None:
        return (
            None,
            f"[OVERRIDE REJECTED] Exit 2: Untracked artifact `{file_rel}`; run `{_cli_cmd_hint()}` first.",
        )
    if any(tok in row.role_summary for tok in UNFILLED_ROLE_PLACEHOLDERS):
        return (
            None,
            f"[OVERRIDE REJECTED] Exit 2: Cannot override unfilled `[BOOTSTRAP_REQUIRED]` entry for `{file_rel}`.",
        )
    drift_pair, prose_only, expected_sig, _, _ = _verify_file_role_ovrd(
        rec.role_summary, compute_expected_always=True
    )
    role_bytes = utf8_byte_len(prose_only)
    target_label = rec.rel_path
    metrics_desc = f"{role_bytes} B / {rec.b_hard} B ceiling (target <={rec.b_target} B)"

    def _apply() -> None:
        stamped_role = f"{prose_only} [#ovrd:{expected_sig}]"
        if drift_pair is not None:
            rec.role_summary = f"[SIG_DRIFT: {drift_pair[0]}->{drift_pair[1]}] {stamped_role}"
        else:
            rec.role_summary = stamped_role

    return (target_label, metrics_desc, expected_sig, _apply), None


def run_interactive_budget_override(
    root: Path,
    target_spec: Union[str, Sequence[str]],
    max_size_bytes: int,
    leaf_len: int,
    root_len: int,
    custom_adr_dir: Optional[str] = None,
    cfg: Optional[EffectiveConfig] = None,
    adr_hash_len: Optional[int] = None,
    allow_plugins: bool = False,
) -> int:
    """Verify TTY and CSPRNG challenge, then stamp a content-bound [#ovrd:xxxxxx] lock and cascade STATE_ROOT."""
    active_cfg = cfg if cfg is not None else DEFAULT_EFFECTIVE_CONFIG
    trust_err = verify_required_plugin_trust(
        root,
        active_cfg,
        allow_plugins=allow_plugins,
        mode_label="--override-budget",
        require_class_b=False,
    )
    if trust_err is not None:
        print(trust_err, file=sys.stderr)
        return 2
    eff_adr_len = _resolve_adr_hash_len(leaf_len, adr_hash_len)
    if _confirm_interactive_tty_override is _DEFAULT_CONFIRM_INTERACTIVE_TTY_OVERRIDE:
        if not _is_interactive_tty():
            return 2

    target_specs: List[str] = (
        [target_spec] if isinstance(target_spec, str) else list(target_spec)
    )
    if not target_specs:
        print("[OVERRIDE REJECTED] Exit 2: No override target specified.", file=sys.stderr)
        return 2

    try:
        local_cfg = load_local_config(root)
    except ConfigValidationError as exc:
        print(f"[CONFIG ERROR] Exit 2: {exc}", file=sys.stderr)
        return 2

    parsed_targets: List[Tuple[str, str, str]] = []
    for raw_spec in target_specs:
        parsed_t, parse_err = _parse_override_target(root, raw_spec)
        if parse_err is not None or parsed_t is None:
            print(parse_err, file=sys.stderr)
            return 2
        mode, shard_rel, file_rel = parsed_t
        if mode != "FILE" and is_local_overlay_manifest(shard_rel) and local_cfg is None:
            print(
                f"[OVERRIDE REJECTED] Exit 2: Local overlay target `{raw_spec}` requires `{LOCAL_CONFIG_REL_PATH}`.",
                file=sys.stderr,
            )
            return 2
        if mode == "FILE":
            target_disk_path = root / file_rel
            if not file_rel or not target_disk_path.is_file() or target_disk_path.is_symlink():
                print(
                    f"[OVERRIDE REJECTED] Exit 2: Untracked artifact `{file_rel}`; run `{_cli_cmd_hint()}` first.",
                    file=sys.stderr,
                )
                return 2
        else:
            shard_disk_path = root / shard_rel
            if not shard_disk_path.is_file() or shard_disk_path.is_symlink():
                print(
                    f"[OVERRIDE REJECTED] Exit 2: Shard `{shard_rel}` not found.",
                    file=sys.stderr,
                )
                return 2
        parsed_targets.append((mode, shard_rel, file_rel))

    local_disc: Optional[LocalOverlayDiscovery] = None
    verified_local_guard: Optional[Set[str]] = None
    if local_cfg is not None:
        local_disc = discover_local_overlay_targets(root, local_cfg, cfg=active_cfg)
        iso_err = _verify_local_overlay_git_isolation(root, local_disc.guard_rel_paths)
        if iso_err is not None:
            print(iso_err, file=sys.stderr)
            return 2
        verified_local_guard = {_normalize_guard_key(p) for p in local_disc.guard_rel_paths}

    needs_public_root = any(
        (m != "FILE" and not is_local_overlay_manifest(sh)) or m == "FILE"
        for m, sh, _ in parsed_targets
    )
    root_tokenme = root / "TOKENME.txt"
    has_public_root = root_tokenme.is_file() and not root_tokenme.is_symlink()
    if needs_public_root and not has_public_root and local_cfg is None:
        print(
            f"[OVERRIDE REJECTED] Exit 2: Missing root `TOKENME.txt`; run `{_cli_cmd_hint()} --init` first.",
            file=sys.stderr,
        )
        return 2

    public_excluded = local_disc.all_local_rel_set if local_disc is not None else None
    ignore_ctx = _build_workspace_ignore_context(root, cfg=active_cfg)
    try:
        adr_records = discover_adr_records(
            root,
            leaf_len=eff_adr_len,
            custom_dir=custom_adr_dir,
            include_sigs=True,
            ignore_ctx=ignore_ctx,
            cfg=active_cfg,
            excluded_rel_paths=public_excluded,
        )
    except Exception as exc:
        print(f"[OVERRIDE REJECTED] Exit 2: ADR discovery failed: {exc}", file=sys.stderr)
        return 2

    discovered_shards: List[Path] = []
    orphaned_local_shards: List[Path] = []
    discovered_legacy_l3: List[Path] = []
    discovered_why_sidecars: List[Path] = []
    try:
        class_a_extractors = load_trusted_class_a_extractors(root, active_cfg)
        records, quarantine_log, runtimes, workspace_sig_map = scan_repository(
            root,
            max_size_bytes=max_size_bytes,
            leaf_len=leaf_len,
            dry_run=True,
            adr_records=adr_records,
            discovered_shards=discovered_shards,
            ignore_ctx=ignore_ctx,
            cfg=active_cfg,
            discovered_legacy_l3=discovered_legacy_l3,
            discovered_why_sidecars=discovered_why_sidecars,
            class_a_extractors=class_a_extractors,
            local_shards_out=orphaned_local_shards,
            excluded_rel_paths=public_excluded,
        )
    except PluginExecutionError as exc:
        print(f"[PLUGIN ERROR] Exit 2: {exc}", file=sys.stderr)
        return 2
    if local_cfg is None and orphaned_local_shards:
        print(_format_orphaned_local_manifest_error(root, orphaned_local_shards), file=sys.stderr)
        return 2
    preloaded_shard_texts: Dict[str, str] = {}
    legacy_reason = _detect_legacy_v2_artifacts(
        root, discovered_shards, discovered_legacy_l3, preloaded_texts=preloaded_shard_texts
    )
    if legacy_reason is not None:
        print(_format_legacy_v2_error(legacy_reason), file=sys.stderr)
        return 2
    shard_states, all_rows = harvest_existing_shards(
        root, shard_paths=discovered_shards, preloaded_texts=preloaded_shard_texts
    )
    merge_harvested_rows_and_hydrate_symbols(records, all_rows, workspace_sig_map, None)
    merge_harvested_adr_rows(adr_records, shard_states)
    why_bytes_by_rel = _load_why_sidecars_readonly(root, discovered_why_sidecars, records)
    has_child_shards = any(k != "TOKENME.txt" for k in shard_states)

    local_adr_records: List[ADRRecord] = []
    local_records: List[FileRecord] = []
    local_quarantine: List[QuarantineEntry] = []
    local_sig_map: Dict[str, Dict[str, str]] = {}
    loc_shard_states: Dict[str, HarvestedShardState] = {}
    loc_all_rows: Dict[str, HarvestedRow] = {}
    loc_why_bytes_by_rel: Dict[str, bytes] = {}
    combined_sig_map: Dict[str, Dict[str, str]] = workspace_sig_map
    loc_has_child_shards = False
    need_local_tree = bool(
        local_cfg is not None
        and local_disc is not None
        and any(
            (mode in ("PURPOSE", "TOPOLOGY") and is_local_overlay_manifest(shard_rel))
            or (
                mode == "FILE"
                and file_rel not in all_rows
                and file_rel in local_disc.all_local_rel_set
            )
            for mode, shard_rel, file_rel in parsed_targets
        )
    )
    if need_local_tree:
        assert local_cfg is not None and local_disc is not None
        (
            loc_scan_code,
            loc_scan_err,
            local_adr_records,
            local_records,
            local_quarantine,
            local_sig_map,
        ) = _scan_local_overlay_tree(
            root,
            local_disc,
            active_cfg,
            max_size_bytes=max_size_bytes,
            leaf_len=leaf_len,
            eff_adr_len=eff_adr_len,
            class_a_extractors=class_a_extractors,
            adr_err_prefix="[OVERRIDE REJECTED] Exit 2:",
            adr_err_code=2,
        )
        if loc_scan_code != 0:
            if loc_scan_err:
                print(loc_scan_err, file=sys.stderr)
            return loc_scan_code
        loc_shard_states, loc_all_rows = harvest_existing_shards(
            root, shard_paths=local_disc.local_shards
        )
        combined_sig_map = {**workspace_sig_map, **local_sig_map}
        merge_harvested_rows_and_hydrate_symbols(local_records, loc_all_rows, combined_sig_map, None)
        merge_harvested_adr_rows(
            local_adr_records,
            loc_shard_states,
            root_manifest_name=LOCAL_ROOT_MANIFEST_NAME,
            decisions_shard_name=LOCAL_DECISIONS_SHARD_FILENAME,
        )
        loc_why_bytes_by_rel = _load_why_sidecars_readonly(
            root, local_disc.why_sidecars, local_records
        )
        loc_has_child_shards = any(k != LOCAL_ROOT_MANIFEST_NAME for k in loc_shard_states)

    prepared_items: List[Tuple[str, str, str, Callable[[], None]]] = []
    touch_public = False
    touch_local = False
    for mode, shard_rel, file_rel in parsed_targets:
        if mode in ("PURPOSE", "TOPOLOGY"):
            is_loc_target = is_local_overlay_manifest(shard_rel)
            if is_loc_target:
                touch_local = True
                if mode == "PURPOSE":
                    prepared, prep_err = _prepare_purpose_override(
                        shard_rel, loc_shard_states, loc_has_child_shards, cfg=active_cfg
                    )
                else:
                    prepared, prep_err = _prepare_topology_override(
                        shard_rel,
                        loc_shard_states,
                        combined_sig_map,
                        loc_has_child_shards,
                        cfg=active_cfg,
                        allow_local_manifests=True,
                    )
            else:
                if not has_public_root:
                    print(
                        f"[OVERRIDE REJECTED] Exit 2: Missing root `TOKENME.txt`; run `{_cli_cmd_hint()} --init` first.",
                        file=sys.stderr,
                    )
                    return 2
                touch_public = True
                if mode == "PURPOSE":
                    prepared, prep_err = _prepare_purpose_override(
                        shard_rel, shard_states, has_child_shards, cfg=active_cfg
                    )
                else:
                    prepared, prep_err = _prepare_topology_override(
                        shard_rel,
                        shard_states,
                        workspace_sig_map,
                        has_child_shards,
                        cfg=active_cfg,
                        allow_local_manifests=False,
                    )
        else:
            if file_rel in all_rows:
                touch_public = True
                prepared, prep_err = _prepare_file_override(file_rel, records, all_rows)
            elif local_cfg is not None and file_rel in loc_all_rows:
                touch_local = True
                prepared, prep_err = _prepare_file_override(file_rel, local_records, loc_all_rows)
            else:
                prepared, prep_err = (
                    None,
                    f"[OVERRIDE REJECTED] Exit 2: Untracked artifact `{file_rel}`; run `{_cli_cmd_hint()}` first.",
                )
        if prep_err is not None or prepared is None:
            print(prep_err, file=sys.stderr)
            return 2
        prepared_items.append(prepared)

    stamped_summaries: List[Tuple[str, str]] = []
    for target_label, metrics_desc, expected_sig, apply_override in prepared_items:
        if not _confirm_interactive_tty_override(target_label, metrics_desc, expected_sig):
            return 2
        apply_override()
        stamped_summaries.append((target_label, expected_sig))

    post_advisories: List[str] = []
    pub_outputs: Dict[Path, str] = {}
    if touch_public:
        pub_outputs = build_documents(
            root=root,
            records=records,
            adr_records=adr_records,
            quarantine_log=quarantine_log,
            runtimes=runtimes,
            harvested_shards=shard_states,
            workspace_sig_map=workspace_sig_map,
            root_len=root_len,
            advisories=post_advisories,
            cfg=active_cfg,
            why_sidecars_by_rel=why_bytes_by_rel,
        )
    loc_outputs: Dict[Path, str] = {}
    if touch_local:
        assert local_cfg is not None and local_disc is not None
        loc_outputs = build_documents(
            root=root,
            records=local_records,
            adr_records=local_adr_records,
            quarantine_log=local_quarantine,
            runtimes=runtimes,
            harvested_shards=loc_shard_states,
            workspace_sig_map=combined_sig_map,
            root_len=root_len,
            advisories=post_advisories,
            cfg=active_cfg,
            why_sidecars_by_rel=loc_why_bytes_by_rel,
            is_local_overlay=True,
            local_cfg=local_cfg,
            local_config_bytes=canonical_local_config_bytes(local_cfg),
        )
        planned_loc_shards = [p.relative_to(root).as_posix() for p in loc_outputs]
        shard_iso_err = _verify_new_local_overlay_paths(
            root, planned_loc_shards, verified_local_guard
        )
        if shard_iso_err is not None:
            print(shard_iso_err, file=sys.stderr)
            return 2
    if touch_public:
        atomic_commit_outputs(
            root,
            pub_outputs,
            clean_stale_shards=True,
            known_existing_shards=discovered_shards,
        )
    if touch_local:
        assert local_disc is not None
        atomic_commit_outputs(
            root,
            loc_outputs,
            clean_stale_shards=True,
            known_existing_shards=local_disc.local_shards,
        )
    for adv in dict.fromkeys(post_advisories):
        print(adv, file=sys.stderr)
    for target_label, expected_sig in stamped_summaries:
        print(f"[OK] Stamped [#ovrd:{expected_sig}] on {target_label} and cascaded Merkle STATE_ROOTs.")
    return 0


# --- ADR-008, ADR-014 & ADR-016 HC-06 Integrity Verification (--check) ---

def _load_decisions_shard_scan(
    root: Path,
    root_scan: HarvestedShardState,
    decisions_shard_name: str,
    preloaded_shard_texts: Optional[Dict[str, str]] = None,
) -> Tuple[bool, Optional[str], Optional[HarvestedShardState]]:
    decisions_mount_cell = f"`./{decisions_shard_name}`"
    decisions_file = root / decisions_shard_name
    decisions_active = (
        decisions_mount_cell in root_scan.shard_roots
        or root_scan.decisions_ptr is not None
    )
    decisions_scan: Optional[HarvestedShardState] = None
    dec_txt: Optional[str] = None
    if decisions_active and decisions_file.is_file() and not decisions_file.is_symlink():
        try:
            raw_dec = (
                preloaded_shard_texts.get(decisions_shard_name)
                if preloaded_shard_texts is not None
                else None
            )
            if raw_dec is None:
                raw_dec = decisions_file.read_text(encoding="utf-8", errors="ignore").replace("\r\n", "\n")
            dec_txt = raw_dec.strip()
            decisions_scan = _scan_shard_lines(
                decisions_shard_name,
                dec_txt.splitlines(),
                collect_root_tables=False,
                collect_check_gates=True,
            )
        except OSError:
            dec_txt = None
            decisions_scan = None
    return decisions_active, dec_txt, decisions_scan


def _verify_adr_ledger_integrity(
    root: Path,
    *,
    root_manifest_name: str,
    decisions_shard_name: str,
    root_text: str,
    root_scan: HarvestedShardState,
    decisions_active: bool,
    decisions_scan: Optional[HarvestedShardState],
    adr_records: Sequence[ADRRecord],
    active_cfg: EffectiveConfig,
    errors_exit2: List[str],
    errors_exit1: List[str],
    is_local_overlay: bool = False,
) -> Dict[str, ADRRecord]:
    primary_adr_scan = decisions_scan if decisions_scan is not None else root_scan
    decisions_mount_cell = f"`./{decisions_shard_name}`"
    decisions_file = root / decisions_shard_name
    adr_lbl = "Local ADR" if is_local_overlay else "ADR"

    m_count = _RE_ADR_COUNT_HDR.search(root_text)
    if m_count and int(m_count.group(1)) != len(adr_records):
        errors_exit2.append(
            f"ADR_COUNT mismatch: `{root_manifest_name}` records {m_count.group(1)}, disk has {len(adr_records)}."
        )

    expected_active_count = sum(
        1 for a in adr_records if a.canonical_status not in ("Superseded", "Deprecated")
    )
    if decisions_active:
        if not decisions_file.is_file() or decisions_file.is_symlink():
            errors_exit2.append(
                f"Root `{root_manifest_name}` references `{decisions_shard_name}` but file is missing on disk."
            )
        if decisions_mount_cell not in root_scan.shard_roots:
            errors_exit2.append(
                f"Root `{root_manifest_name}` `# === [SHARDS] ===` table is missing mount entry for `{decisions_shard_name}`."
            )
        if (
            root_scan.decisions_ptr != (len(adr_records), expected_active_count)
            or root_scan.decisions_ptr_target != decisions_shard_name
        ):
            errors_exit2.append(
                f"Root `{root_manifest_name}` `# DECISIONS_SHARD` pointer mismatch: expected `./{decisions_shard_name}` (total={len(adr_records)}, active={expected_active_count}), got `{root_scan.decisions_ptr_target}` {root_scan.decisions_ptr}."
            )
        if decisions_scan is not None:
            pinned_set = frozenset(active_cfg.discovery.pinned_adrs)
            expected_pinned = {a.rel_posix for a in adr_records if _is_pinned_adr(a, pinned_set)}
            actual_pinned = set(root_scan.adr_row_map.keys())
            if actual_pinned != expected_pinned:
                errors_exit2.append(
                    f"Root `{root_manifest_name}` `# === [ADRS] ===` pinned ADR subset mismatch: expected {sorted(expected_pinned)}, got {sorted(actual_pinned)}."
                )
            for rel_p in sorted(actual_pinned & set(decisions_scan.adr_row_map.keys())):
                rt_row = root_scan.adr_row_map[rel_p]
                dc_row = decisions_scan.adr_row_map[rel_p]
                if (
                    rt_row.hash_8hex != dc_row.hash_8hex
                    or rt_row.status != dc_row.status
                    or rt_row.lineage != dc_row.lineage
                    or rt_row.touchpoints != dc_row.touchpoints
                ):
                    errors_exit2.append(
                        f"Pinned {adr_lbl} row `{rel_p}` diverges from `{decisions_shard_name}`."
                    )
    else:
        if decisions_file.is_file() and not decisions_file.is_symlink():
            errors_exit2.append(
                f"Unmounted stale `{decisions_shard_name}` present on disk; run `{_cli_cmd_hint()} --sync`."
            )

    live_adr_map = {a.rel_posix: a for a in adr_records}
    for adr in adr_records:
        if adr.rel_posix not in primary_adr_scan.adr_row_map:
            errors_exit2.append(
                f"{adr_lbl} leaf drift or unindexed ADR: `{adr.rel_posix}` (`{adr.leaf_hash}`)."
            )
    for rel_extra in sorted(set(primary_adr_scan.adr_row_map.keys()) - set(live_adr_map.keys())):
        errors_exit2.append(
            f"Orphaned {adr_lbl} entry in `{primary_adr_scan.rel_shard_posix}`: `{rel_extra}` missing on disk."
        )
    for adr in adr_records:
        h_adr = primary_adr_scan.adr_row_map.get(adr.rel_posix)
        if h_adr is None:
            continue
        if h_adr.hash_8hex.lower() != adr.leaf_hash.lower():
            errors_exit2.append(
                f"{adr_lbl} hash drift on `{adr.rel_posix}`: manifest `{h_adr.hash_8hex}` != disk `{adr.leaf_hash}`."
            )
        if adr.canonical_status in ("Superseded", "Deprecated") and h_adr.status not in (
            "Superseded",
            "Deprecated",
        ):
            errors_exit2.append(
                f"{adr_lbl} status drift on `{adr.rel_posix}`: manifest `{h_adr.status}` != disk `{adr.canonical_status}`."
            )
        v_err = validate_adr_touchpoints_cell(
            adr.rel_posix,
            h_adr.status,
            h_adr.touchpoints,
            max_bytes=active_cfg.discovery.adr_touchpoints_max_bytes,
        )
        if v_err is not None:
            errors_exit1.append(f"[FAIL: {v_err[0]}] {v_err[1]}")
    if (root_scan.has_adr_bootstrap_header or primary_adr_scan.has_adr_bootstrap_header) and not any(
        "UNFILLED_ADR_TOUCHPOINTS" in e for e in errors_exit1
    ):
        errors_exit1.append(
            f"[FAIL: UNFILLED_ADR_TOUCHPOINTS] Unconsumed `# [BOOTSTRAP_REQUIRED: ADR_TOUCHPOINTS]` directive remains in `{root_manifest_name}`."
        )
    return live_adr_map


def _collect_check_shard_scans(
    root: Path,
    shard_paths: Sequence[Path],
    *,
    root_manifest_name: str,
    root_text: str,
    root_scan: HarvestedShardState,
    decisions_shard_name: str,
    dec_txt: Optional[str],
    decisions_scan: Optional[HarvestedShardState],
    preloaded_shard_texts: Optional[Dict[str, str]],
    errors_exit2: List[str],
) -> Tuple[Dict[str, HarvestedShardState], Dict[str, str], Dict[str, HarvestedRow]]:
    all_rows: Dict[str, HarvestedRow] = {}
    shard_scans: Dict[str, HarvestedShardState] = {root_manifest_name: root_scan}
    shard_texts: Dict[str, str] = {root_manifest_name: root_text}
    for h_row in root_scan.file_rows:
        all_rows[h_row.rel_path] = h_row

    for shard_path in shard_paths:
        rel_sh = shard_path.relative_to(root).as_posix()
        if rel_sh == root_manifest_name:
            continue
        if rel_sh == decisions_shard_name and dec_txt is not None:
            txt = dec_txt
        elif preloaded_shard_texts is not None and rel_sh in preloaded_shard_texts:
            txt = preloaded_shard_texts[rel_sh].strip()
        else:
            try:
                txt = shard_path.read_text(encoding="utf-8", errors="ignore").replace("\r\n", "\n").strip()
            except OSError as exc:
                errors_exit2.append(f"Failed to read shard `{rel_sh}`: {exc}")
                continue
        if rel_sh == decisions_shard_name and decisions_scan is not None:
            scan = decisions_scan
        else:
            scan = _scan_shard_lines(rel_sh, txt.splitlines(), collect_check_gates=True)
        shard_texts[rel_sh] = txt
        shard_scans[rel_sh] = scan
        for h_row in scan.file_rows:
            all_rows[h_row.rel_path] = h_row
    return shard_scans, shard_texts, all_rows


def _load_check_why_sidecars(
    root: Path,
    why_paths: Sequence[Path],
    all_rows: Dict[str, HarvestedRow],
    root_manifest_name: str,
    errors_exit2: List[str],
) -> Tuple[List[ParsedWhySidecar], Dict[str, List[Tuple[str, bytes]]]]:
    parsed_whys: List[ParsedWhySidecar] = []
    shard_why_map: Dict[str, List[Tuple[str, bytes]]] = {}
    for wp in sorted(why_paths, key=lambda p: p.as_posix()):
        rel_why = wp.relative_to(root).as_posix()
        try:
            raw_b = wp.read_bytes()
        except OSError as exc:
            errors_exit2.append(f"Failed to read why sidecar `{rel_why}`: {exc}")
            continue
        pw = parse_why_sidecar_bytes(rel_why, raw_b)
        parsed_whys.append(pw)
        owner_row = all_rows.get(pw.expected_target)
        owner_shard = owner_row.shard_rel_posix if owner_row is not None else root_manifest_name
        shard_why_map.setdefault(owner_shard, []).append((rel_why, raw_b))
    return parsed_whys, shard_why_map


def _verify_shards_and_mounts(
    *,
    root_manifest_name: str,
    decisions_shard_name: str,
    decisions_active: bool,
    root_text: str,
    root_scan: HarvestedShardState,
    shard_scans: Dict[str, HarvestedShardState],
    shard_texts: Dict[str, str],
    shard_why_map: Dict[str, List[Tuple[str, bytes]]],
    root_len: int,
    active_cfg: EffectiveConfig,
    state_root_pattern: re.Pattern,
    state_root_key: str,
    compute_expected_root: Callable[[str, str, int, Optional[bytes]], str],
    is_local_overlay: bool,
    errors_exit2: List[str],
) -> Tuple[List[str], List[str]]:
    m_root = state_root_pattern.search(root_text)
    if not m_root:
        errors_exit2.append(
            f"Root `{root_manifest_name}` is missing `# {state_root_key}: <hex>` header."
        )
    else:
        recorded_root = m_root.group(2)
        root_why_bytes = serialize_why_sidecars_preimage(
            shard_why_map.get(root_manifest_name, ())
        )
        expected_root = compute_expected_root(
            root_manifest_name,
            root_text,
            len(recorded_root) if len(recorded_root) >= 8 else root_len,
            root_why_bytes,
        )
        if recorded_root != expected_root:
            errors_exit2.append(
                f"Root {state_root_key} mismatch: recorded `{recorded_root}` != computed `{expected_root}`."
            )

    unpopulated_non_py: List[str] = []
    budget_advisories: List[str] = []
    has_child_shards = bool(root_scan.shard_roots)
    child_lbl = "Local child shard" if is_local_overlay else "Child shard"
    for rel_sh, scan in sorted(shard_scans.items()):
        if rel_sh != root_manifest_name:
            txt = shard_texts[rel_sh]
            m_sr = state_root_pattern.search(txt)
            if not m_sr:
                errors_exit2.append(
                    f"{child_lbl} `{rel_sh}` is missing `# {state_root_key}: <hex>` header."
                )
            else:
                rec_sr = m_sr.group(2)
                child_why_bytes = serialize_why_sidecars_preimage(shard_why_map.get(rel_sh, ()))
                exp_sr = compute_expected_root(
                    rel_sh,
                    txt,
                    len(rec_sr) if len(rec_sr) >= 8 else root_len,
                    child_why_bytes,
                )
                if rec_sr != exp_sr:
                    errors_exit2.append(
                        f"{child_lbl} `{rel_sh}` {state_root_key} mismatch: recorded `{rec_sr}` != computed `{exp_sr}`."
                    )
                mount_cell = f"`./{rel_sh}`"
                if (
                    mount_cell in root_scan.shard_roots
                    and root_scan.shard_roots[mount_cell] != f"`{rec_sr}`"
                ):
                    errors_exit2.append(
                        f"Root `{root_manifest_name}` `# === [SHARDS] ===` table has stale Child `{state_root_key}` for `{rel_sh}`."
                    )

        for line_no, marker in scan.check_marker_hits:
            errors_exit2.append(
                f"Validation gate failed in `{rel_sh}` at Line {line_no}: contains `{marker}`."
            )
        for line_no in scan.legacy_budget_any_lines:
            budget_advisories.append(
                f"[WARN: LEGACY_BUDGET_TAG] `{rel_sh}` Line {line_no} contains legacy [BUDGET_EXCEEDED]; run '{_cli_cmd_hint()} --sync' to clean in-band tag."
            )
        for line_no in scan.sig_drift_lines:
            errors_exit2.append(
                f"Validation gate failed in `{rel_sh}` at Line {line_no}: unacknowledged `[SIG_DRIFT:]`."
            )

        marker_hit_lines = {ln for ln, _ in scan.check_marker_hits}
        for h_row in scan.file_rows:
            if h_row.ast_signature == "[AGENT_POPULATE_SYMBOLS]":
                unpopulated_non_py.append(h_row.rel_path)
            if any(tok in h_row.role_summary for tok in UNFILLED_ROLE_PLACEHOLDERS):
                if h_row.line_number not in marker_hit_lines:
                    errors_exit2.append(
                        f"Validation gate failed in `{rel_sh}` at Line {h_row.line_number}: unfilled role placeholder on `{h_row.rel_path}`."
                    )
                continue
            _, prose_only, expected_ovrd, row_ovrds, has_valid_ovrd = _verify_file_role_ovrd(
                h_row.role_summary
            )
            if row_ovrds and not has_valid_ovrd:
                bad_tags = [t for t in row_ovrds if t != expected_ovrd] or row_ovrds[1:]
                for tag in bad_tags:
                    errors_exit2.append(
                        f"Validation gate failed in `{rel_sh}` at Line {h_row.line_number}: invalid or forged `[#ovrd:{tag}]`."
                    )
            role_bytes = utf8_byte_len(prose_only)
            if h_row.b_hard is not None and not has_valid_ovrd and role_bytes > h_row.b_hard:
                budget_advisories.append(
                    f"[WARN: BUDGET_OVERAGE] '{h_row.rel_path}' role summary is {role_bytes} B > {h_row.b_hard} B ceiling."
                )

        tier_spec = active_cfg.archetypes.state_tiers[_resolve_shard_tier(rel_sh, has_child_shards)]
        block_findings = _inspect_shard_blocks(scan, tier_spec)
        for _, ov_ln_no, tag in block_findings.invalid_ovrds:
            errors_exit2.append(
                f"Validation gate failed in `{rel_sh}` at Line {ov_ln_no}: invalid or forged `[#ovrd:{tag}]`."
            )
        for block_id, _, detail in block_findings.budget_overages:
            budget_advisories.append(f"[WARN: BUDGET_OVERAGE] {rel_sh}:[{block_id}] {detail}")

    for mount_cell in sorted(root_scan.shard_roots):
        raw_mount = (
            mount_cell[1:-1].strip()
            if len(mount_cell) >= 2 and mount_cell.startswith("`") and mount_cell.endswith("`")
            else mount_cell.strip()
        )
        rel_mounted = raw_mount[2:] if raw_mount.startswith("./") else raw_mount
        if rel_mounted == decisions_shard_name and decisions_active:
            continue
        if (
            not _is_confined_repo_rel_posix(rel_mounted)
            or (is_local_overlay and not is_local_overlay_manifest(rel_mounted))
            or rel_mounted == root_manifest_name
            or rel_mounted not in shard_scans
        ):
            errors_exit2.append(
                f"Root `{root_manifest_name}` `# === [SHARDS] ===` mounts `./{rel_mounted}`, but shard is missing or symlinked on disk."
            )

    return unpopulated_non_py, budget_advisories


def _collect_why_referenced_files(
    parsed_whys: Sequence[ParsedWhySidecar],
    valid_targets: Set[str],
) -> Set[str]:
    referenced: Set[str] = set()
    for pw in parsed_whys:
        if (
            pw.syntax_errors
            or pw.declared_target != pw.expected_target
            or pw.expected_target not in valid_targets
        ):
            continue
        referenced.add(pw.expected_target)
        for wrow in pw.rows:
            if wrow.watch_file is not None and _is_confined_repo_rel_posix(wrow.watch_file):
                referenced.add(wrow.watch_file)
    return referenced


def _extract_referenced_live_sigs(
    root: Path,
    referenced_files: Set[str],
    active_cfg: EffectiveConfig,
    combined_rows: Dict[str, HarvestedRow],
) -> Tuple[Optional[str], Dict[str, Dict[str, str]], Dict[str, str]]:
    precomputed_payload_hashes: Dict[str, str] = {}
    live_sigs_by_file: Dict[str, Dict[str, str]] = {}
    if not referenced_files:
        return None, live_sigs_by_file, precomputed_payload_hashes
    check_class_a: Optional[Dict[str, Callable[[str, str], object]]] = None
    if active_cfg.plugins.symbol_extractors and any(
        _match_plugin_rule(rf, active_cfg.plugins.symbol_extractors) is not None
        for rf in referenced_files
    ):
        try:
            check_class_a = load_trusted_class_a_extractors(root, active_cfg)
        except PluginExecutionError as exc:
            return f"[PLUGIN ERROR] Exit 2: {exc}", {}, {}
    try:
        root_real: Optional[Path] = root.resolve()
    except (OSError, RuntimeError):
        root_real = None
    if root_real is not None:
        for rf in sorted(referenced_files):
            try:
                sigs = _extract_single_file_anchor_sigs(
                    root,
                    rf,
                    cfg=active_cfg,
                    harvested_row=combined_rows.get(rf),
                    opaque_hashes_out=precomputed_payload_hashes,
                    class_a_extractors=check_class_a,
                    root_real=root_real,
                )
            except PluginExecutionError as exc:
                return f"[PLUGIN ERROR] Exit 2: {exc}", {}, {}
            if sigs is not None:
                live_sigs_by_file[rf] = sigs
    return None, live_sigs_by_file, precomputed_payload_hashes


def _verify_skims_and_coupled_digests(
    root: Path,
    skim_paths: Sequence[Path],
    all_rows: Dict[str, HarvestedRow],
    precomputed_payload_hashes: Dict[str, str],
    errors_exit2: List[str],
) -> Dict[str, str]:
    skim_errors, _, asset_coupled_digests = _validate_skim_sidecars(
        root,
        skim_paths,
        precomputed_payload_hashes=precomputed_payload_hashes or None,
        compute_coupled_digest=True,
    )
    errors_exit2.extend(skim_errors)
    coupled_or_opaque_hashes: Dict[str, str] = {}
    for rel_path, h_row in sorted(all_rows.items()):
        if h_row.span_tag not in ("COLD_PAYLOAD", "INLINE_ASSET"):
            continue
        coupled_full = asset_coupled_digests.get(rel_path)
        if coupled_full is None:
            if h_row.span_tag == "COLD_PAYLOAD":
                errors_exit2.append(
                    f"COLD_PAYLOAD asset `{rel_path}` is missing required primary skim sidecar `{rel_path}{SKIM_SIDECAR_SUFFIX}`."
                )
            continue
        if coupled_full:
            live_coupled = coupled_full[: len(h_row.content_hash)]
            coupled_or_opaque_hashes[rel_path] = live_coupled
            if live_coupled.lower() != h_row.content_hash.lower():
                errors_exit2.append(
                    f"Coupled skim digest drift on `{rel_path}`: manifest `{h_row.content_hash}` != computed `{live_coupled}`; run `{_cli_cmd_hint()} --sync`."
                )
    return coupled_or_opaque_hashes


def _run_local_integrity_check(
    root: Path,
    local_cfg: LocalOverlayConfig,
    local_disc: LocalOverlayDiscovery,
    active_cfg: EffectiveConfig,
    root_len: int,
    eff_adr_len: int,
    public_all_rows: Dict[str, HarvestedRow],
) -> Tuple[List[str], List[str]]:
    iso_err = _verify_local_overlay_git_isolation(root, local_disc.guard_rel_paths)
    if iso_err is not None:
        return [iso_err], []

    loc_errors_exit2: List[str] = []
    loc_errors_exit1: List[str] = []
    local_root_path = root / LOCAL_ROOT_MANIFEST_NAME
    if not (local_root_path.is_file() and not local_root_path.is_symlink()):
        return [
            f"Missing root `{LOCAL_ROOT_MANIFEST_NAME}` while `{LOCAL_CONFIG_REL_PATH}` is present; run `{_cli_cmd_hint()} --sync`."
        ], []

    try:
        local_root_text = local_root_path.read_text(encoding="utf-8").replace("\r\n", "\n").strip()
    except OSError as exc:
        return [f"Failed to read `{LOCAL_ROOT_MANIFEST_NAME}`: {exc}"], []

    local_root_scan = _scan_shard_lines(
        LOCAL_ROOT_MANIFEST_NAME,
        local_root_text.splitlines(),
        collect_root_tables=True,
        collect_check_gates=True,
    )

    try:
        local_adr_records = discover_local_adr_records(
            root, local_disc.decision_paths, leaf_len=eff_adr_len, include_sigs=False
        )
    except Exception as exc:
        loc_errors_exit2.append(str(exc))
        local_adr_records = []

    decisions_active, dec_txt, decisions_scan = _load_decisions_shard_scan(
        root, local_root_scan, LOCAL_DECISIONS_SHARD_FILENAME
    )
    live_adr_map = _verify_adr_ledger_integrity(
        root,
        root_manifest_name=LOCAL_ROOT_MANIFEST_NAME,
        decisions_shard_name=LOCAL_DECISIONS_SHARD_FILENAME,
        root_text=local_root_text,
        root_scan=local_root_scan,
        decisions_active=decisions_active,
        decisions_scan=decisions_scan,
        adr_records=local_adr_records,
        active_cfg=active_cfg,
        errors_exit2=loc_errors_exit2,
        errors_exit1=loc_errors_exit1,
        is_local_overlay=True,
    )

    shard_paths = list(local_disc.local_shards)
    if local_root_path not in shard_paths:
        shard_paths.insert(0, local_root_path)
    local_shard_scans, local_shard_texts, local_all_rows = _collect_check_shard_scans(
        root,
        shard_paths,
        root_manifest_name=LOCAL_ROOT_MANIFEST_NAME,
        root_text=local_root_text,
        root_scan=local_root_scan,
        decisions_shard_name=LOCAL_DECISIONS_SHARD_FILENAME,
        dec_txt=dec_txt,
        decisions_scan=decisions_scan,
        preloaded_shard_texts=None,
        errors_exit2=loc_errors_exit2,
    )
    parsed_whys, shard_why_map = _load_check_why_sidecars(
        root,
        local_disc.why_sidecars,
        local_all_rows,
        LOCAL_ROOT_MANIFEST_NAME,
        loc_errors_exit2,
    )

    local_cfg_bytes = canonical_local_config_bytes(local_cfg)

    def _compute_local_shard_root(
        rel_sh: str, txt: str, eff_root_len: int, why_bytes: Optional[bytes]
    ) -> str:
        return compute_local_merkle_state_root_from_text(
            txt,
            root_len=eff_root_len,
            local_config_bytes=local_cfg_bytes if rel_sh == LOCAL_ROOT_MANIFEST_NAME else None,
            why_sidecars_bytes=why_bytes,
        )

    unpopulated_non_py, budget_advisories = _verify_shards_and_mounts(
        root_manifest_name=LOCAL_ROOT_MANIFEST_NAME,
        decisions_shard_name=LOCAL_DECISIONS_SHARD_FILENAME,
        decisions_active=decisions_active,
        root_text=local_root_text,
        root_scan=local_root_scan,
        shard_scans=local_shard_scans,
        shard_texts=local_shard_texts,
        shard_why_map=shard_why_map,
        root_len=root_len,
        active_cfg=active_cfg,
        state_root_pattern=LOCAL_STATE_ROOT_PATTERN,
        state_root_key=LOCAL_STATE_ROOT_KEY,
        compute_expected_root=_compute_local_shard_root,
        is_local_overlay=True,
        errors_exit2=loc_errors_exit2,
    )

    valid_why_targets = set(local_all_rows) | set(live_adr_map)
    combined_rows: Dict[str, HarvestedRow] = {**public_all_rows, **local_all_rows}
    referenced_files = _collect_why_referenced_files(parsed_whys, valid_why_targets)

    parsed_topo_by_shard: Dict[str, List[Tuple[int, str]]] = {}
    for rel_sh, scan in sorted(local_shard_scans.items()):
        raw_edges, _ = _parse_topology_block_lines(scan.topology_entries)
        if raw_edges:
            parsed_topo_by_shard[rel_sh] = raw_edges
            for _, edge_clean in raw_edges:
                m = RE_TOPOLOGY_EDGE.match(edge_clean)
                if m is None:
                    continue
                sf, df = m.group("src_file"), m.group("dst_file")
                if not _is_allowed_manifest_endpoint(sf, allow_local_manifests=True) and _is_confined_repo_rel_posix(sf):
                    referenced_files.add(sf)
                if not _is_allowed_manifest_endpoint(df, allow_local_manifests=True) and _is_confined_repo_rel_posix(df):
                    referenced_files.add(df)

    plug_err, live_sigs_by_file, precomputed_payload_hashes = _extract_referenced_live_sigs(
        root, referenced_files, active_cfg, combined_rows
    )
    if plug_err is not None:
        return [plug_err], []

    for rel_sh, raw_edges in sorted(parsed_topo_by_shard.items()):
        for ln_no, edge_clean in raw_edges:
            m = RE_TOPOLOGY_EDGE.match(edge_clean)
            if m is None:
                loc_errors_exit2.append(
                    f"Validation gate failed in `{rel_sh}` at Line {ln_no}: malformed `[TOPOLOGY]` edge (`[STALE_EDGE]`)."
                )
                continue
            src_f, src_s = m.group("src_file"), m.group("src_sym")
            dst_f, dst_s = m.group("dst_file"), m.group("dst_sym")
            old_sig = m.group("sig")
            src_sig = (
                "tokenme"
                if _is_allowed_manifest_endpoint(src_f, allow_local_manifests=True)
                else live_sigs_by_file.get(src_f, {}).get(src_s)
            )
            dst_sig = (
                "tokenme"
                if _is_allowed_manifest_endpoint(dst_f, allow_local_manifests=True)
                else live_sigs_by_file.get(dst_f, {}).get(dst_s)
            )
            if src_sig is None or dst_sig is None:
                missing = f"{src_f}::{src_s}" if src_sig is None else f"{dst_f}::{dst_s}"
                loc_errors_exit2.append(
                    f"Validation gate failed in `{rel_sh}` at Line {ln_no}: `[STALE_EDGE]` anchor `{missing}` missing on disk."
                )
                continue
            live_edge_sig = short_sig_hex(f"{src_f}::{src_s}={src_sig}->{dst_f}::{dst_s}={dst_sig}")
            if not old_sig or old_sig.lower() != live_edge_sig.lower():
                loc_errors_exit2.append(
                    f"Validation gate failed in `{rel_sh}` at Line {ln_no}: `[SIG_DRIFT]` on `{src_f}::{src_s} -> {dst_f}::{dst_s}` (recorded `{old_sig or 'NONE'}` != live `{live_edge_sig}`)."
                )

    why_errors, _, _ = _validate_why_sidecars(
        root,
        local_disc.why_sidecars,
        all_rows=local_all_rows,
        live_sigs_by_file=live_sigs_by_file,
        cli_cmd=_cli_cmd_hint(),
        preloaded_parsed=parsed_whys,
        valid_targets=valid_why_targets,
    )
    loc_errors_exit2.extend(why_errors)

    if unpopulated_non_py:
        print(_format_unpopulated_symbols_advisory(unpopulated_non_py), file=sys.stderr)
    for adv in dict.fromkeys(budget_advisories):
        print(adv, file=sys.stderr)

    _verify_skims_and_coupled_digests(
        root,
        local_disc.skim_sidecars,
        local_all_rows,
        precomputed_payload_hashes,
        loc_errors_exit2,
    )
    return loc_errors_exit2, loc_errors_exit1


def _run_integrity_check_with_state(
    root: Path,
    leaf_len: int,
    root_len: int,
    custom_adr_dir: Optional[str] = None,
    ignore_ctx: Optional[_WorkspaceIgnoreContext] = None,
    cfg: Optional[EffectiveConfig] = None,
    preloaded_config_tracked: Optional[bool] = None,
    adr_hash_len: Optional[int] = None,
    preloaded_plugins_tracked: Optional[Set[str]] = None,
    allow_plugins: bool = False,
    public_only: bool = False,
) -> Tuple[
    int,
    List[str],
    List[Path],
    List[Path],
    Dict[str, HarvestedRow],
    List[ADRRecord],
    Dict[str, str],
]:
    """Run read-only Merkle STATE_ROOT, ADR, *.skim.txt, and *.why.txt integrity checks, returning state for --staged."""
    # Why: Shard discovery and file-row harvesting precede STATE_ROOT verification so shard-grouped *.why.txt bytes can bind conditionally.
    if cfg is None:
        try:
            active_cfg = load_repo_config(root)
        except ConfigValidationError as exc:
            return 2, [f"[CONFIG ERROR] Exit 2: {exc}"], [], [], {}, [], {}
    else:
        active_cfg = cfg

    trust_err = verify_required_plugin_trust(
        root, active_cfg, allow_plugins=allow_plugins, mode_label="--check", require_class_b=False
    )
    if trust_err is not None:
        return 2, [trust_err], [], [], {}, [], {}

    local_cfg: Optional[LocalOverlayConfig] = None
    local_disc: Optional[LocalOverlayDiscovery] = None
    if not public_only:
        try:
            local_cfg = load_local_config(root)
        except ConfigValidationError as exc:
            return 2, [f"[CONFIG ERROR] Exit 2: {exc}"], [], [], {}, [], {}
        if local_cfg is not None:
            local_disc = discover_local_overlay_targets(root, local_cfg, cfg=active_cfg)

    eff_adr_len = _resolve_adr_hash_len(leaf_len, adr_hash_len)
    errors_exit2: List[str] = []
    errors_exit1: List[str] = []
    root_tokenme = root / "TOKENME.txt"
    if not root_tokenme.is_file():
        return 2, ["Missing root `TOKENME.txt`."], [], [], {}, [], {}

    git_cfg_status, plugin_git_statuses = _probe_control_plane_git_statuses(
        root,
        active_cfg,
        preloaded_config_tracked=preloaded_config_tracked,
        preloaded_plugins_tracked=preloaded_plugins_tracked,
    )
    if git_cfg_status == "GITIGNORED":
        return (
            1,
            [
                "[FAIL: CONFIG_UNTRACKED_OR_IGNORED] .tokenme/config.json is ignored by Git; commit it or add '!.tokenme/' to .gitignore to prevent multi-machine shard drift."
            ],
            [],
            [],
            {},
            [],
            {},
        )
    if git_cfg_status == "UNTRACKED":
        return (
            1,
            [
                "[FAIL: CONFIG_UNTRACKED_OR_IGNORED] .tokenme/config.json is untracked by Git; stage it via 'git add .tokenme/config.json' so CI evaluates identical shard thresholds."
            ],
            [],
            [],
            {},
            [],
            {},
        )

    untracked_or_ignored_plugins = [
        f"{rel} ({st_lbl.lower()})"
        for rel, st_lbl in sorted(plugin_git_statuses.items())
        if st_lbl in ("GITIGNORED", "UNTRACKED")
    ]
    if untracked_or_ignored_plugins:
        return (
            1,
            [
                "[FAIL: PLUGIN_UNTRACKED_OR_IGNORED] Declared plugin(s) must be tracked in Git: "
                + ", ".join(untracked_or_ignored_plugins)
                + "."
            ],
            [],
            [],
            {},
            [],
            {},
        )

    try:
        root_text = root_tokenme.read_text(encoding="utf-8").replace("\r\n", "\n").strip()
    except OSError as exc:
        return 1, [f"Failed to read `TOKENME.txt`: {exc}"], [], [], {}, [], {}

    # ADR-014 Single-State Instruction Isolation Check on AGENTS.md
    agents_file = root / "AGENTS.md"
    agents_canonical = b""
    if agents_file.is_file():
        try:
            agents_raw = agents_file.read_bytes()
            if b"<!--" in agents_raw:
                errors_exit2.append(
                    "ADR-014 Single-State Isolation violation in `AGENTS.md`: Dormant HTML comments (`<!-- ... -->`) "
                    "are prohibited to prevent BPE token waste and semantic priming."
                )
            agents_canonical = agents_raw.replace(b"\r\n", b"\n").strip()
        except OSError:
            pass

    ctx = (
        ignore_ctx
        if ignore_ctx is not None
        else _build_workspace_ignore_context(root, allow_git_subprocess=False, cfg=active_cfg)
    )
    public_excluded = local_disc.all_local_rel_set if local_disc is not None else None
    legacy_l3_paths: List[Path] = []
    why_paths: List[Path] = []
    orphaned_local_shards: List[Path] = []
    shard_paths, sidecar_paths = _find_shards_and_sidecars(
        root,
        include_sidecars=True,
        ignore_ctx=ctx,
        legacy_l3_out=legacy_l3_paths,
        why_sidecars_out=why_paths,
        shard_mode="public",
        local_shards_out=orphaned_local_shards,
        excluded_rel_paths=public_excluded,
    )
    all_sidecar_paths = sidecar_paths + why_paths
    if not public_only and local_cfg is None and orphaned_local_shards:
        return (
            2,
            [_format_orphaned_local_manifest_error(root, orphaned_local_shards)],
            shard_paths,
            all_sidecar_paths,
            {},
            [],
            {},
        )
    preloaded_shard_texts: Dict[str, str] = {"TOKENME.txt": root_text}
    legacy_reason = _detect_legacy_v2_artifacts(
        root, shard_paths, legacy_l3_paths, preloaded_texts=preloaded_shard_texts
    )
    if legacy_reason is not None:
        return (
            2,
            [_format_legacy_v2_error(legacy_reason)],
            shard_paths,
            all_sidecar_paths,
            {},
            [],
            {},
        )

    adr_discover_err: Optional[str] = None
    try:
        adr_records = discover_adr_records(
            root,
            leaf_len=eff_adr_len,
            custom_dir=custom_adr_dir,
            include_sigs=False,
            ignore_ctx=ctx,
            cfg=active_cfg,
            excluded_rel_paths=public_excluded,
        )
    except Exception as exc:
        adr_discover_err = str(exc)
        adr_records = []

    root_lines = root_text.splitlines()
    root_scan = _scan_shard_lines(
        "TOKENME.txt", root_lines, collect_root_tables=True, collect_check_gates=True
    )

    decisions_active, dec_txt, decisions_scan = _load_decisions_shard_scan(
        root,
        root_scan,
        DECISIONS_SHARD_FILENAME,
        preloaded_shard_texts=preloaded_shard_texts,
    )
    primary_adr_scan = decisions_scan if decisions_scan is not None else root_scan

    m_count = _RE_ADR_COUNT_HDR.search(root_text)
    adr_count_mismatch = bool(m_count and int(m_count.group(1)) != len(adr_records))
    adr_entry_mismatch = set(primary_adr_scan.adr_row_map.keys()) != {a.rel_posix for a in adr_records}
    if (
        ignore_ctx is None
        and (adr_discover_err is not None or adr_count_mismatch or adr_entry_mismatch)
        and _has_own_git_marker(root)
    ):
        queried = _query_git_visible_paths(root)
        if queried is not None:
            git_ctx = _WorkspaceIgnoreContext(
                root=root,
                hard_spec=ctx.hard_spec,
                scoped_matcher=ctx.scoped_matcher,
                git_visible_files=queried[0],
                git_visible_dirs=queried[1],
                hard_dir_cache=ctx.hard_dir_cache,
            )
            try:
                adr_records = discover_adr_records(
                    root,
                    leaf_len=eff_adr_len,
                    custom_dir=custom_adr_dir,
                    include_sigs=False,
                    ignore_ctx=git_ctx,
                    cfg=active_cfg,
                    excluded_rel_paths=public_excluded,
                )
                adr_discover_err = None
                ctx = git_ctx
            except Exception as exc:
                adr_discover_err = str(exc)
                adr_records = []

    if adr_discover_err is not None:
        errors_exit2.append(adr_discover_err)

    _verify_adr_ledger_integrity(
        root,
        root_manifest_name="TOKENME.txt",
        decisions_shard_name=DECISIONS_SHARD_FILENAME,
        root_text=root_text,
        root_scan=root_scan,
        decisions_active=decisions_active,
        decisions_scan=decisions_scan,
        adr_records=adr_records,
        active_cfg=active_cfg,
        errors_exit2=errors_exit2,
        errors_exit1=errors_exit1,
        is_local_overlay=False,
    )

    shard_scans, shard_texts, all_rows = _collect_check_shard_scans(
        root,
        shard_paths,
        root_manifest_name="TOKENME.txt",
        root_text=root_text,
        root_scan=root_scan,
        decisions_shard_name=DECISIONS_SHARD_FILENAME,
        dec_txt=dec_txt,
        decisions_scan=decisions_scan,
        preloaded_shard_texts=preloaded_shard_texts,
        errors_exit2=errors_exit2,
    )
    parsed_whys, shard_why_map = _load_check_why_sidecars(
        root, why_paths, all_rows, "TOKENME.txt", errors_exit2
    )

    def _compute_public_shard_root(
        rel_sh: str, txt: str, eff_root_len: int, why_bytes: Optional[bytes]
    ) -> str:
        if rel_sh == "TOKENME.txt":
            return compute_merkle_state_root_from_text(
                txt,
                agents_file,
                root_len=eff_root_len,
                agents_bytes=agents_canonical,
                config_delta_bytes=active_cfg.config_delta_bytes,
                why_sidecars_bytes=why_bytes,
                plugin_preimage_bytes=active_cfg.plugin_preimage_bytes,
            )
        sh_parent = (root / rel_sh).parent
        return compute_merkle_state_root_from_text(
            txt,
            sh_parent / "AGENTS.md",
            root_len=eff_root_len,
            agents_bytes=agents_canonical if sh_parent == root else None,
            why_sidecars_bytes=why_bytes,
        )

    unpopulated_non_py, budget_advisories = _verify_shards_and_mounts(
        root_manifest_name="TOKENME.txt",
        decisions_shard_name=DECISIONS_SHARD_FILENAME,
        decisions_active=decisions_active,
        root_text=root_text,
        root_scan=root_scan,
        shard_scans=shard_scans,
        shard_texts=shard_texts,
        shard_why_map=shard_why_map,
        root_len=root_len,
        active_cfg=active_cfg,
        state_root_pattern=STATE_ROOT_PATTERN,
        state_root_key="STATE_ROOT",
        compute_expected_root=_compute_public_shard_root,
        is_local_overlay=False,
        errors_exit2=errors_exit2,
    )

    referenced_files = _collect_why_referenced_files(parsed_whys, set(all_rows))
    plug_err, live_sigs_by_file, precomputed_payload_hashes = _extract_referenced_live_sigs(
        root, referenced_files, active_cfg, all_rows
    )
    if plug_err is not None:
        return 2, [plug_err], shard_paths, all_sidecar_paths, all_rows, adr_records, {}

    why_errors, _, _ = _validate_why_sidecars(
        root,
        why_paths,
        all_rows=all_rows,
        live_sigs_by_file=live_sigs_by_file,
        cli_cmd=_cli_cmd_hint(),
        preloaded_parsed=parsed_whys,
    )
    errors_exit2.extend(why_errors)

    if unpopulated_non_py:
        print(_format_unpopulated_symbols_advisory(unpopulated_non_py), file=sys.stderr)
    for adv in dict.fromkeys(budget_advisories):
        print(adv, file=sys.stderr)

    coupled_or_opaque_hashes = _verify_skims_and_coupled_digests(
        root,
        sidecar_paths,
        all_rows,
        precomputed_payload_hashes,
        errors_exit2,
    )

    if not public_only and local_cfg is not None and local_disc is not None:
        loc_e2, loc_e1 = _run_local_integrity_check(
            root=root,
            local_cfg=local_cfg,
            local_disc=local_disc,
            active_cfg=active_cfg,
            root_len=root_len,
            eff_adr_len=eff_adr_len,
            public_all_rows=all_rows,
        )
        errors_exit2.extend(loc_e2)
        errors_exit1.extend(loc_e1)

    exit_code = 2 if errors_exit2 else (1 if errors_exit1 else 0)
    errors = errors_exit2 + errors_exit1
    return (
        exit_code,
        errors,
        shard_paths,
        all_sidecar_paths,
        all_rows,
        adr_records,
        coupled_or_opaque_hashes,
    )


def run_integrity_check(
    root: Path,
    leaf_len: int,
    root_len: int,
    custom_adr_dir: Optional[str] = None,
    cfg: Optional[EffectiveConfig] = None,
    adr_hash_len: Optional[int] = None,
    allow_plugins: bool = False,
    public_only: bool = False,
) -> Tuple[int, List[str]]:
    """
    Verify Merkle STATE_ROOTs, ADR/sidecar hashes, [#ovrd] locks, and structural gates in read-only mode.

    Returns (exit_code, errors):
      0 = Clean (unexempted BUDGET_OVERAGE advisories emit to stderr without blocking)
      2 = Merkle drift, child shard STATE_ROOT drift, ADR-014 AGENTS.md comment violation,
          unfilled [BOOTSTRAP_REQUIRED], [STALE_EDGE], [SIG_DRIFT:], or invalid/forged [#ovrd:xxxxxx]

    # Why not spawn git ls-files unconditionally in plain --check:
    # Subprocess overhead breaks the < 2.0 ms filesystem-only verification guarantee.
    """
    code, errors, _, _, _, _, _ = _run_integrity_check_with_state(
        root,
        leaf_len=leaf_len,
        root_len=root_len,
        custom_adr_dir=custom_adr_dir,
        cfg=cfg,
        adr_hash_len=adr_hash_len,
        allow_plugins=allow_plugins,
        public_only=public_only,
    )
    return code, errors


def _is_eligible_governed_disk_artifact(
    disk_p: Path,
    rel_posix: str,
    max_size_bytes: int,
    st: Optional[os.stat_result] = None,
    cfg: Optional[EffectiveConfig] = None,
    class_a_extractors: Optional[Dict[str, Callable[[str, str], object]]] = None,
) -> bool:
    active_cfg = cfg if cfg is not None else DEFAULT_EFFECTIVE_CONFIG
    min_raster_dim_px = active_cfg.discovery.opaque_icon_min_px
    if st is None:
        try:
            st = os.lstat(disk_p)
        except OSError:
            return False
    if not stat.S_ISREG(st.st_mode) or st.st_size == 0:
        return False
    size = st.st_size
    ext = disk_p.suffix.lower()
    if ext in OPAQUE_EXTENSIONS:
        if ext == ".pdf":
            try:
                with disk_p.open("rb"):
                    return True
            except OSError:
                return False
        if ext == ".svg":
            if size >= MIN_SVG_ICON_BYTES:
                return True
            try:
                raw_svg = disk_p.read_bytes().decode("utf-8", errors="ignore")
            except OSError:
                return False
            return "<text" in raw_svg or "id=" in raw_svg
        if ext in RASTER_CAD_EXTENSIONS:
            if size < MIN_RASTER_BYTES:
                return False
            prefix_limit = (
                65538
                if ext in (".jpg", ".jpeg")
                else (24 if ext == ".png" else (10 if ext == ".gif" else 0))
            )
            try:
                with disk_p.open("rb") as f:
                    hdr = f.read(prefix_limit) if prefix_limit else b""
            except OSError:
                return False
            if prefix_limit:
                dims, _ = _parse_raster_dimensions_and_meta(hdr, ext, size)
                if dims is not None and dims[0] < min_raster_dim_px and dims[1] < min_raster_dim_px:
                    return False
            return True
        return False
    if _match_plugin_rule(rel_posix, active_cfg.plugins.sidecar_hydrators) is not None:
        try:
            with disk_p.open("rb"):
                return True
        except OSError:
            return False
    if size > max_size_bytes * 2:
        return False
    try:
        with disk_p.open("rb") as f:
            head = f.read(BINARY_SNIFF_BYTES)
            if not head or b"\x00" in head:
                return False
            rest = f.read() if len(head) == BINARY_SNIFF_BYTES else b""
    except OSError:
        return False
    raw_bytes = head + rest if rest else head
    if (len(raw_bytes) - raw_bytes.count(b"\r\n")) > max_size_bytes:
        return False
    try:
        text = raw_bytes.decode("utf-8", errors="strict")
    except UnicodeDecodeError:
        return False
    extractor = SYMBOL_EXTRACTORS.get(ext)
    if extractor is not None:
        if "\r" in text:
            text = text.replace("\r\n", "\n").replace("\r", "\n")
        try:
            if extractor is extract_python_native_symbols:
                ast.parse(text)
            else:
                extractor(rel_posix, text)
        except SyntaxError:
            return False
    else:
        matched_cls_a = _match_plugin_rule(rel_posix, active_cfg.plugins.symbol_extractors)
        if matched_cls_a is not None and class_a_extractors is not None:
            plug_fn = class_a_extractors.get(matched_cls_a[1])
            if plug_fn is not None:
                norm_t = text.replace("\r\n", "\n").replace("\r", "\n") if "\r" in text else text
                norm_lines = norm_t.splitlines()
                if not norm_lines:
                    return False
                _, q_reason = _invoke_class_a_extractor(
                    matched_cls_a[1], plug_fn, rel_posix, norm_t, norm_lines, active_cfg
                )
                return q_reason is None
    return True


def run_staged_index_check(
    root: Path,
    max_size_bytes: int,
    leaf_len: int = DEFAULT_LEAF_HASH_LEN,
    root_len: int = DEFAULT_ROOT_HASH_LEN,
    custom_adr_dir: Optional[str] = None,
    cfg: Optional[EffectiveConfig] = None,
    adr_hash_len: Optional[int] = None,
    allow_plugins: bool = False,
) -> Tuple[int, List[str]]:
    """Enforce bi-directional Git index parity and worktree content alignment for --check --staged."""
    if cfg is None:
        try:
            active_cfg = load_repo_config(root)
        except ConfigValidationError as exc:
            return 2, [f"[CONFIG ERROR] Exit 2: {exc}"]
    else:
        active_cfg = cfg
    trust_err = verify_required_plugin_trust(
        root,
        active_cfg,
        allow_plugins=allow_plugins,
        mode_label="--check --staged",
        require_class_b=False,
    )
    if trust_err is not None:
        return 2, [trust_err]
    if not _has_own_git_marker(root):
        return 1, ["'--check --staged' requires a Git repository root (<root>/.git not found)."]
    try:
        stage_proc = subprocess.run(
            [_GIT_EXECUTABLE, "-C", str(root), "ls-files", "--stage", "-z"],
            capture_output=True,
            timeout=5,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        return 1, ["'--check --staged' failed to query Git index (ensure 'git' is installed and repository is valid)."]
    if stage_proc.returncode != 0:
        return 1, ["'--check --staged' failed to query Git index (ensure 'git' is installed and repository is valid)."]
    porcelain_state = _query_git_porcelain_status(root)
    if porcelain_state is None:
        return 1, ["'--check --staged' failed to query Git index (ensure 'git' is installed and repository is valid)."]
    porcelain_xy, untracked_paths = porcelain_state

    staged_entries: List[Tuple[str, str, str]] = []
    config_in_index = False
    declared_plugins: Set[str] = {rel for rel, _ in active_cfg.plugin_digests}
    plugins_in_index: Set[str] = set()
    visible_files_set: Set[str] = {u for u in untracked_paths if not u.endswith("/")}
    stage_out = stage_proc.stdout.decode("utf-8", errors="replace") if stage_proc.stdout else ""
    for raw_entry in stage_out.split("\0"):
        if not raw_entry or "\t" not in raw_entry:
            continue
        meta, raw_path = raw_entry.split("\t", 1)
        meta_parts = meta.split()
        if len(meta_parts) < 3:
            continue
        mode, stage = meta_parts[0], meta_parts[2]
        p = raw_path.replace("\\", "/").lstrip("/")
        if not p:
            continue
        if p == ".tokenme/config.json":
            config_in_index = True
        if p in declared_plugins:
            plugins_in_index.add(p)
        visible_files_set.add(p)
        staged_entries.append((mode, stage, p))

    forbidden_local_paths: Set[str] = {LOCAL_CONFIG_REL_PATH}
    if os.path.lexists(root / LOCAL_CONFIG_REL_PATH):
        try:
            staged_local_cfg = load_local_config(root)
        except ConfigValidationError as exc:
            return 2, [f"[CONFIG ERROR] Exit 2: {exc}"]
        if staged_local_cfg is not None:
            staged_local_disc = discover_local_overlay_targets(
                root, staged_local_cfg, cfg=active_cfg
            )
            forbidden_local_paths.update(staged_local_disc.all_local_rel_set)
    forbidden_local_cmp: Set[str] = (
        {fp.lower() for fp in forbidden_local_paths} if _CASE_FOLD_FS else forbidden_local_paths
    )
    for _, _, p in staged_entries:
        p_cmp = p.lower() if _CASE_FOLD_FS else p
        if is_local_overlay_manifest(p) or p_cmp in forbidden_local_cmp:
            return (
                2,
                [
                    f"[FAIL: STAGED_LOCAL_OVERLAY_ARTIFACT] [ERR: PRIVATE_ARTIFACT_STAGED] "
                    f"Local overlay artifact '{p}' is staged in the Git index; unstage via 'git rm --cached {p}'."
                ],
            )

    ignore_ctx = _build_workspace_ignore_context(
        root,
        allow_git_subprocess=False,
        preloaded_git_visible=(frozenset(visible_files_set), _collect_visible_dirs(visible_files_set)),
        cfg=active_cfg,
    )
    code, err_list, shard_paths, sidecar_paths, all_rows, adr_records, coupled_or_opaque_hashes = (
        _run_integrity_check_with_state(
            root,
            leaf_len=leaf_len,
            root_len=root_len,
            custom_adr_dir=custom_adr_dir,
            ignore_ctx=ignore_ctx,
            cfg=active_cfg,
            preloaded_config_tracked=config_in_index,
            adr_hash_len=adr_hash_len,
            preloaded_plugins_tracked=plugins_in_index,
            allow_plugins=allow_plugins,
            public_only=True,
        )
    )
    if code != 0:
        return code, err_list

    m_files: Set[str] = set(all_rows.keys())
    m_adrs: Set[str] = {a.rel_posix for a in adr_records}
    m_manifests: Set[str] = {p.relative_to(root).as_posix() for p in shard_paths}
    m_sidecars: Set[str] = {p.relative_to(root).as_posix() for p in sidecar_paths}
    m_agents: Set[str] = set()
    root_agents = root / "AGENTS.md"
    if root_agents.is_file() and not root_agents.is_symlink():
        m_agents.add("AGENTS.md")
    for sp in shard_paths:
        if sp.parent != root:
            child_agents = sp.parent / "AGENTS.md"
            if child_agents.is_file() and not child_agents.is_symlink():
                m_agents.add(child_agents.relative_to(root).as_posix())
    m_cfg: Set[str] = {".tokenme/config.json"} if active_cfg.config_present else set()
    m_gov: Set[str] = m_files | m_adrs | m_manifests | m_sidecars | m_agents | m_cfg | declared_plugins

    staged_errors: List[str] = []
    for rel_path, h_row in sorted(all_rows.items()):
        disk_p = root / rel_path
        try:
            st = os.lstat(disk_p)
        except OSError:
            st = None
        if st is None or not stat.S_ISREG(st.st_mode):
            staged_errors.append(
                f"WORKTREE_INDEX_MISMATCH: `{rel_path}` is indexed in `{h_row.shard_rel_posix}` but missing on disk; run `{_cli_cmd_hint()} --sync` and stage updated manifests."
            )
            continue
        try:
            if h_row.span_tag in ("INLINE_ASSET", "COLD_PAYLOAD"):
                cached_h = coupled_or_opaque_hashes.get(rel_path)
                if cached_h is not None and len(cached_h) >= len(h_row.content_hash):
                    live_hash = cached_h[: len(h_row.content_hash)]
                else:
                    live_hash = stream_sha256_hex(disk_p, length=len(h_row.content_hash))
            else:
                live_hash = _compute_content_hash_8hex_from_bytes(disk_p.read_bytes())[: len(h_row.content_hash)]
        except OSError:
            staged_errors.append(
                f"WORKTREE_INDEX_MISMATCH: `{rel_path}` could not be read on disk to verify `{h_row.shard_rel_posix}` manifest hash."
            )
            continue
        if live_hash.lower() != h_row.content_hash.lower():
            staged_errors.append(
                f"WORKTREE_INDEX_MISMATCH: `{rel_path}` disk content hash (`{live_hash}`) diverges from `{h_row.shard_rel_posix}` manifest hash (`{h_row.content_hash}`); run `{_cli_cmd_hint()} --sync` and stage updated manifests."
            )

    i_gov: Set[str] = set()
    unmerged_paths: Set[str] = set()
    seen_staged: Set[str] = set()
    staged_class_a: Optional[Dict[str, Callable[[str, str], object]]] = None
    for mode, stage, p in staged_entries:
        if mode not in ("100644", "100755"):
            continue
        if stage != "0":
            unmerged_paths.add(p)
        if p in seen_staged:
            continue
        seen_staged.add(p)
        # Why: `.tokenme` is in DEFAULT_IGNORE_DIRS, so route declared plugins into i_gov before is_hard_excluded_rel_path.
        if p == "AGENTS.md" or p == ".tokenme/config.json" or p in declared_plugins:
            i_gov.add(p)
            continue
        fname = p.rsplit("/", 1)[-1]
        # Why: *.why.txt is in DEFAULT_IGNORE_PATTERNS, so route it into i_gov ahead of is_hard_excluded_rel_path.
        if (
            (fname.startswith("TOKENME") and p.endswith(".txt") and not is_local_overlay_manifest(fname))
            or is_skim_sidecar_filename(fname)
            or is_why_sidecar_filename(fname)
        ):
            parent_rel = p.rsplit("/", 1)[0] if "/" in p else ""
            if not parent_rel or (
                not ignore_ctx.is_hard_excluded_rel_path(parent_rel, True)
                and not ignore_ctx.scoped_matcher.is_path_ignored_with_ancestors(parent_rel, is_dir=True)
            ):
                i_gov.add(p)
            continue
        if ignore_ctx.is_hard_excluded_rel_path(p, False):
            continue
        if p in m_gov:
            i_gov.add(p)
        else:
            disk_p = root / p
            try:
                st = os.lstat(disk_p)
            except (OSError, ValueError):
                i_gov.add(p)
            else:
                if (
                    staged_class_a is None
                    and active_cfg.plugins.symbol_extractors
                    and _match_plugin_rule(p, active_cfg.plugins.symbol_extractors) is not None
                ):
                    try:
                        staged_class_a = load_trusted_class_a_extractors(root, active_cfg)
                    except PluginExecutionError as exc:
                        return 2, [f"[PLUGIN ERROR] Exit 2: {exc}"]
                try:
                    if _is_eligible_governed_disk_artifact(
                        disk_p, p, max_size_bytes, st=st, cfg=active_cfg, class_a_extractors=staged_class_a
                    ):
                        i_gov.add(p)
                except PluginExecutionError as exc:
                    return 2, [f"[PLUGIN ERROR] Exit 2: {exc}"]

    unmerged_xy = {"DD", "AU", "UD", "UA", "DU", "AA", "UU"}
    for p in sorted(m_gov - i_gov):
        staged_errors.append(
            f"UNSTAGED_INDEXED_FILE: `{p}` is indexed in TOKENME manifests but is not staged in the Git index."
        )
    for p in sorted(i_gov - m_gov):
        staged_errors.append(
            f"UNINDEXED_STAGED_FILE: `{p}` is staged in the Git index but missing from TOKENME manifests."
        )
    for p in sorted(m_gov & i_gov):
        if p in unmerged_paths:
            staged_errors.append(
                f"WORKTREE_INDEX_MISMATCH: `{p}` has unmerged conflict stages in the Git index."
            )
            continue
        xy = porcelain_xy.get(p, "  ")
        if (len(xy) >= 2 and xy[1] != " ") or xy in unmerged_xy:
            staged_errors.append(
                f"WORKTREE_INDEX_MISMATCH: `{p}` has unstaged working-tree changes (`{xy}`) diverging from the staged Git index."
            )

    return (0, []) if not staged_errors else (2, staged_errors)


def atomic_commit_outputs(
    root: Path,
    outputs: Dict[Path, str],
    clean_stale_shards: bool = True,
    known_existing_shards: Optional[List[Path]] = None,
) -> None:
    """Atomically write shard outputs and unlink stale shards using known_existing_shards when provided."""
    staged_pairs: List[Tuple[Path, Path]] = []
    pid = os.getpid()
    try:
        for final_path, content in sorted(outputs.items(), key=lambda item: item[0].as_posix()):
            final_path.parent.mkdir(parents=True, exist_ok=True)
            tmp_fd, tmp_raw_path = tempfile.mkstemp(
                prefix=f".tokenme-sync.{final_path.name}.{pid}.",
                suffix=".tmp",
                dir=str(final_path.parent),
                text=True,
            )
            tmp_path = Path(tmp_raw_path)
            try:
                with os.fdopen(tmp_fd, "w", encoding="utf-8", newline="\n") as f:
                    f.write(content)
                    f.flush()
                    os.fsync(f.fileno())
            except Exception:
                if tmp_path.exists():
                    tmp_path.unlink(missing_ok=True)
                raise
            staged_pairs.append((tmp_path, final_path))

        for tmp_path, final_path in staged_pairs:
            os.replace(str(tmp_path), str(final_path))

        if clean_stale_shards:
            candidates = (
                known_existing_shards
                if known_existing_shards is not None
                else find_existing_tokenme_shards(root)
            )
            for existing_file in candidates:
                if existing_file not in outputs and not existing_file.is_symlink():
                    try:
                        existing_file.unlink()
                    except OSError:
                        pass
    except Exception:
        for tmp_path, _ in staged_pairs:
            try:
                if tmp_path.exists():
                    tmp_path.unlink()
            except OSError:
                pass
        raise


def _skip_jsonc_ws_and_comments(text: str, pos: int) -> int:
    n = len(text)
    while pos < n:
        ch = text[pos]
        if ch in " \t\r\n":
            pos += 1
        elif text.startswith("//", pos):
            nl = text.find("\n", pos + 2)
            pos = n if nl == -1 else nl + 1
        elif text.startswith("/*", pos):
            end = text.find("*/", pos + 2)
            pos = n if end == -1 else end + 2
        else:
            break
    return pos


def _rewrite_jsonc_v1_to_v2(raw_text: str) -> str:
    """Upgrade v1 JSONC keys and config_version to v2 while preserving comments and string values."""
    norm = raw_text.replace("\r\n", "\n").replace("\r", "\n")
    out_parts: List[str] = []
    last_end = 0
    saw_config_version = False
    n = len(norm)
    cursor_override = 0
    for m in _RE_JSONC_TOKEN.finditer(norm):
        if m.start() < cursor_override:
            continue
        if m.lastgroup != "str":
            continue
        after_str = _skip_jsonc_ws_and_comments(norm, m.end())
        if after_str >= n or norm[after_str] != ":":
            continue
        try:
            key_val = json.loads(m.group(0))
        except json.JSONDecodeError:
            continue
        if key_val == "config_version":
            saw_config_version = True
            val_pos = _skip_jsonc_ws_and_comments(norm, after_str + 1)
            if val_pos < n and norm[val_pos] == "1" and (
                val_pos + 1 >= n or norm[val_pos + 1] not in "0123456789.eE"
            ):
                out_parts.append(norm[last_end:val_pos])
                out_parts.append("2")
                last_end = val_pos + 1
                cursor_override = last_end
        elif key_val in _V1_TO_V2_JSON_KEY_MAP:
            out_parts.append(norm[last_end : m.start()])
            out_parts.append(json.dumps(_V1_TO_V2_JSON_KEY_MAP[key_val]))
            last_end = m.end()
    out_parts.append(norm[last_end:])
    rewritten = "".join(out_parts)
    if not saw_config_version:
        brace_pos = _skip_jsonc_ws_and_comments(rewritten, 0)
        if brace_pos < len(rewritten) and rewritten[brace_pos] == "{":
            after_brace = _skip_jsonc_ws_and_comments(rewritten, brace_pos + 1)
            if after_brace < len(rewritten) and rewritten[after_brace] == "}":
                rewritten = (
                    rewritten[: brace_pos + 1]
                    + ' "config_version": 2 '
                    + rewritten[brace_pos + 1 :]
                )
            else:
                rewritten = (
                    rewritten[: brace_pos + 1]
                    + '\n  "config_version": 2,'
                    + rewritten[brace_pos + 1 :]
                )
    if rewritten and not rewritten.endswith("\n"):
        rewritten += "\n"
    return rewritten


def _validate_config_for_migration(
    raw_cfg: Dict[str, object],
    root: Optional[Path] = None,
) -> Tuple[bool, EffectiveConfig]:
    """Validate config_version 1 or 2 JSONC object for --migrate-v3, rejecting conflicting v1/v2 keys."""
    _check_cfg_allowlist(raw_cfg, _ROOT_CONFIG_KEYS, ".tokenme/config.json")
    if "$schema" in raw_cfg and not isinstance(raw_cfg["$schema"], str):
        raise ConfigValidationError("Config key '$schema' must be a string.")
    needs_rewrite = False
    if "config_version" in raw_cfg:
        raw_ver = _require_cfg_int(raw_cfg["config_version"], "config_version")
        if raw_ver not in (1, 2):
            raise ConfigValidationError(
                f"Unsupported config_version '{raw_ver}'; expected 1 or 2."
            )
        if raw_ver == 1:
            needs_rewrite = True
    norm_cfg: Dict[str, object] = {"config_version": 2}
    if "$schema" in raw_cfg:
        norm_cfg["$schema"] = raw_cfg["$schema"]
    if "sharding" in raw_cfg:
        norm_cfg["sharding"] = raw_cfg["sharding"]
    if "control_loop" in raw_cfg:
        norm_cfg["control_loop"] = raw_cfg["control_loop"]
    if "discovery" in raw_cfg:
        raw_disc = _require_cfg_dict(raw_cfg["discovery"], "discovery")
        norm_disc: Dict[str, object] = {}
        for k, v in raw_disc.items():
            if k in _LEGACY_V1_DISCOVERY_KEY_MAP:
                new_k = _LEGACY_V1_DISCOVERY_KEY_MAP[k]
                if new_k in raw_disc or new_k in norm_disc:
                    raise ConfigValidationError(
                        f"Conflicting legacy key '{k}' and v3 key '{new_k}' in 'discovery'."
                    )
                norm_disc[new_k] = v
                needs_rewrite = True
            else:
                norm_disc[k] = v
        norm_cfg["discovery"] = norm_disc
    if "archetypes" in raw_cfg:
        raw_arch = _require_cfg_dict(raw_cfg["archetypes"], "archetypes")
        _check_cfg_allowlist(raw_arch, _ARCHETYPES_CONFIG_KEYS, "archetypes")
        norm_arch: Dict[str, object] = dict(raw_arch)
        if "state_tiers" in raw_arch:
            raw_tiers = _require_cfg_dict(raw_arch["state_tiers"], "archetypes.state_tiers")
            norm_tiers: Dict[str, object] = {}
            for k, v in raw_tiers.items():
                if k in _LEGACY_V1_STATE_TIER_KEY_MAP:
                    new_k = _LEGACY_V1_STATE_TIER_KEY_MAP[k]
                    if new_k in raw_tiers or new_k in norm_tiers:
                        raise ConfigValidationError(
                            f"Conflicting legacy state tier '{k}' and v3 tier '{new_k}' in 'archetypes.state_tiers'."
                        )
                    norm_tiers[new_k] = v
                    needs_rewrite = True
                else:
                    norm_tiers[k] = v
            norm_arch["state_tiers"] = norm_tiers
        norm_cfg["archetypes"] = norm_arch
    if "plugins" in raw_cfg:
        norm_cfg["plugins"] = raw_cfg["plugins"]
    eff_cfg = _validate_config_object(norm_cfg, root=root)
    return needs_rewrite, eff_cfg


def _upgrade_legacy_l3_sidecar_text(raw_text: str) -> str:
    """Rewrite legacy *.l3.txt headers to *.skim.txt PAYLOAD_* headers, flipping hydrated stubs."""
    out_lines: List[str] = []
    has_pending = "<PENDING:" in raw_text
    for line in raw_text.splitlines():
        stripped = line.strip()
        if stripped == "# TOKENME L3 SURROGATE STUB":
            out_lines.append("# TOKENME SKIM SIDECAR")
        elif line.startswith("# L4_SOURCE_FILE:"):
            out_lines.append("# PAYLOAD_FILE:" + line[len("# L4_SOURCE_FILE:") :])
        elif line.startswith("# L4_SOURCE_HASH:"):
            out_lines.append("# PAYLOAD_HASH:" + line[len("# L4_SOURCE_HASH:") :])
        elif line.startswith("# L4_BYTES:"):
            out_lines.append("# PAYLOAD_BYTES:" + line[len("# L4_BYTES:") :])
        elif not has_pending and stripped == "# STATUS: UNHYDRATED_STUB":
            out_lines.append("# STATUS: HYDRATED")
        else:
            out_lines.append(line)
    return "\n".join(out_lines) + "\n"


def _upgrade_legacy_agents_md_text(raw_text: str) -> str:
    """Upgrade legacy v2.x and .l3.txt references in AGENTS.md to TOKENME v3.0 terminology."""
    text = raw_text.replace("\r\n", "\n")
    for old, new in (
        (".l3.txt", ".skim.txt"),
        ("[OPAQUE_L3]", "[INLINE_ASSET]"),
        ("[L4_DEMOTED]", "[COLD_PAYLOAD]"),
        ("L4_SOURCE_FILE", "PAYLOAD_FILE"),
        ("L4_SOURCE_HASH", "PAYLOAD_HASH"),
        ("L4_BYTES", "PAYLOAD_BYTES"),
        ("# L2_DECISIONS_SHARD:", "# DECISIONS_SHARD:"),
    ):
        text = text.replace(old, new)
    text = _RE_AGENTS_TOKENME_V2.sub(r"\g<1>v3.0", text)
    return text


def _upgrade_legacy_shard_text(raw_text: str) -> str:
    """Upgrade v2.x headers and Col-1 opaque span tags in harvested shard text before v3 parsing."""
    txt = raw_text.replace("\r\n", "\n")
    txt = _RE_UPGRADE_V2_VERSION.sub(f"# TOKENME_VERSION: {SPEC_VERSION}", txt)
    txt = _RE_UPGRADE_V2_DECISIONS.sub(r"# DECISIONS_SHARD: \1", txt)
    txt = _RE_UPGRADE_V2_OPAQUE_L3.sub(r"\1`[INLINE_ASSET]`\2", txt)
    txt = _RE_UPGRADE_V2_L4_DEMOTED.sub(r"\1`[COLD_PAYLOAD]`\2", txt)
    return txt


def run_migrate_v3(
    root: Path,
    max_size_kb: Optional[int] = None,
    leaf_len: Optional[int] = None,
    root_len: int = DEFAULT_ROOT_HASH_LEN,
    custom_adr_dir: Optional[str] = None,
    force_single: bool = False,
    compact_mode: bool = False,
    dry_run: bool = False,
    allow_plugins: bool = False,
) -> int:
    """ADR-022 Sec 2.4 & ADR-024: Atomically and idempotently upgrade a v2.x repository (preserving plugins) to TOKENME v3.0."""
    # Why: Auto-acks AGENTS.md GOVERNANCE struct_sig and re-locks its [TOPOLOGY] edges so migration does not emit false [SIG_DRIFT].
    cli_cmd = _cli_cmd_hint()
    cfg_path = root / ".tokenme" / "config.json"
    cfg_needs_rewrite = False
    rewritten_cfg_text: Optional[str] = None
    eff_cfg = DEFAULT_EFFECTIVE_CONFIG

    try:
        raw_cfg_text = _read_repo_config_text(root)
        if raw_cfg_text is not None:
            parsed_cfg = parse_jsonc_config_text(raw_cfg_text)
            cfg_needs_rewrite, eff_cfg = _validate_config_for_migration(parsed_cfg, root=root)
            if cfg_needs_rewrite:
                rewritten_cfg_text = _rewrite_jsonc_v1_to_v2(raw_cfg_text)
                eff_cfg = _validate_config_object(parse_jsonc_config_text(rewritten_cfg_text), root=root)
    except ConfigValidationError as exc:
        print(f"[CONFIG ERROR] Exit 2: {exc}", file=sys.stderr)
        return 2

    trust_err = verify_required_plugin_trust(
        root, eff_cfg, allow_plugins=allow_plugins, mode_label="--migrate-v3", require_class_b=False
    )
    if trust_err is not None:
        print(trust_err, file=sys.stderr)
        return 2

    ignore_ctx = _build_workspace_ignore_context(root, cfg=eff_cfg)
    legacy_l3_files: List[Path] = []
    try:
        existing_shards, _ = _find_shards_and_sidecars(
            root,
            include_sidecars=False,
            ignore_ctx=ignore_ctx,
            legacy_l3_out=legacy_l3_files,
            strict_legacy_l3=True,
        )
    except ValueError as exc:
        print(f"[MIGRATE ERROR] Exit 2: {exc}", file=sys.stderr)
        return 2

    l3_migrations: List[Tuple[Path, Path, str]] = []
    for l3_path in sorted(legacy_l3_files, key=lambda p: p.as_posix()):
        base_name = l3_path.name[: -len(LEGACY_L3_SIDECAR_SUFFIX)]
        target_skim = l3_path.parent / f"{base_name}{SKIM_SIDECAR_SUFFIX}"
        if os.path.lexists(target_skim):
            rel_l3 = l3_path.relative_to(root).as_posix()
            rel_skim = target_skim.relative_to(root).as_posix()
            print(
                f"[MIGRATE ERROR] Exit 2: Target '{rel_skim}' already exists alongside legacy '{rel_l3}'.",
                file=sys.stderr,
            )
            return 2
        try:
            raw_l3 = l3_path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")
        except OSError as exc:
            print(f"[MIGRATE ERROR] Exit 2: Failed to read '{l3_path}': {exc}", file=sys.stderr)
            return 2
        l3_migrations.append((l3_path, target_skim, _upgrade_legacy_l3_sidecar_text(raw_l3)))

    root_tokenme = root / "TOKENME.txt"
    has_root_tokenme = root_tokenme.is_file() and not root_tokenme.is_symlink()
    if not has_root_tokenme and not cfg_needs_rewrite and not l3_migrations:
        print(f"[NOTICE] No `TOKENME.txt` found. Run `{cli_cmd} --init` to scaffold.", file=sys.stderr)
        return 1

    agents_path = root / "AGENTS.md"
    agents_migrated = False
    new_agents_text: Optional[str] = None
    if agents_path.is_file() and not agents_path.is_symlink():
        try:
            old_agents_raw = agents_path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")
        except OSError as exc:
            print(f"[MIGRATE ERROR] Exit 2: Failed to read 'AGENTS.md': {exc}", file=sys.stderr)
            return 2
        upgraded_agents = _upgrade_legacy_agents_md_text(old_agents_raw)
        if upgraded_agents != old_agents_raw:
            agents_migrated = True
            new_agents_text = upgraded_agents

    effective_max_size_kb = (
        max_size_kb if max_size_kb is not None else eff_cfg.discovery.max_file_size_kb
    )
    max_size_bytes = max(1, effective_max_size_kb) * 1024
    sidecar_leaf_len = leaf_len if leaf_len is not None else DEFAULT_LEAF_HASH_LEN
    adr_hash_len = leaf_len if leaf_len is not None else DEFAULT_ADR_HASH_LEN

    adr_records: List[ADRRecord] = []
    migrate_class_a: Dict[str, Callable[[str, str], object]] = {}
    if has_root_tokenme:
        try:
            adr_records = discover_adr_records(
                root, leaf_len=adr_hash_len, custom_dir=custom_adr_dir, ignore_ctx=ignore_ctx, cfg=eff_cfg
            )
        except Exception as exc:
            print(f"[ERROR] ADR discovery failed: {exc}", file=sys.stderr)
            return 1
        try:
            migrate_class_a = load_trusted_class_a_extractors(root, eff_cfg)
        except PluginExecutionError as exc:
            print(f"[PLUGIN ERROR] Exit 2: {exc}", file=sys.stderr)
            return 2

    if not dry_run:
        pre_scan_writes: Dict[Path, str] = {}
        if cfg_needs_rewrite and rewritten_cfg_text is not None:
            pre_scan_writes[cfg_path] = rewritten_cfg_text
        for _, target_skim, txt in l3_migrations:
            pre_scan_writes[target_skim] = txt
        if agents_migrated and new_agents_text is not None:
            pre_scan_writes[agents_path] = new_agents_text
        if pre_scan_writes:
            atomic_commit_outputs(root, pre_scan_writes, clean_stale_shards=False)
        for l3_path, _, _ in l3_migrations:
            l3_path.unlink()

    if not has_root_tokenme:
        prefix = "[DRY-RUN] " if dry_run else ""
        print(
            f"[OK] {prefix}Migrated configuration/sidecars to TOKENME v{SPEC_VERSION} "
            f"(config_upgraded={cfg_needs_rewrite}, sidecars_migrated={len(l3_migrations)}, "
            f"agents_upgraded={agents_migrated})."
        )
        return 0

    upgraded_shard_texts: Dict[str, str] = {}
    orig_shard_bytes: Dict[Path, bytes] = {}
    for sp in existing_shards:
        rel_sh = sp.relative_to(root).as_posix()
        try:
            raw_b = sp.read_bytes()
        except OSError:
            continue
        orig_shard_bytes[sp] = raw_b
        raw_txt = raw_b.decode("utf-8", errors="ignore")
        upgraded_shard_texts[rel_sh] = _upgrade_legacy_shard_text(raw_txt)

    post_shards: List[Path] = []
    discovered_why_sidecars: List[Path] = []
    try:
        records, quarantine_log, runtimes, workspace_sig_map = scan_repository(
            root,
            max_size_bytes=max_size_bytes,
            leaf_len=sidecar_leaf_len,
            dry_run=dry_run,
            adr_records=adr_records,
            discovered_shards=post_shards,
            ignore_ctx=ignore_ctx,
            cfg=eff_cfg,
            discovered_legacy_l3=[],
            discovered_why_sidecars=discovered_why_sidecars,
            class_a_extractors=migrate_class_a,
        )
    except PluginExecutionError as exc:
        print(f"[PLUGIN ERROR] Exit 2: {exc}", file=sys.stderr)
        return 2
    harvested_shards, all_rows = harvest_existing_shards(
        root, shard_paths=existing_shards, preloaded_texts=upgraded_shard_texts
    )

    migrate_ack_targets: Set[str] = set()
    if agents_migrated:
        h_agents = all_rows.get("AGENTS.md")
        if h_agents is not None and "[SIG_DRIFT:" not in h_agents.role_summary:
            migrate_ack_targets.add("AGENTS.md")
            for st in harvested_shards.values():
                cleaned_edges: List[Tuple[int, str]] = []
                for ln_no, edge_line in st.topology_entries:
                    stripped_edge = edge_line.strip()
                    edge_no_ovrd = (
                        RE_OVRD_TAG.sub("", stripped_edge).strip()
                        if "[#ovrd:" in stripped_edge
                        else stripped_edge
                    )
                    m_e = RE_TOPOLOGY_EDGE.match(edge_no_ovrd)
                    if m_e and (
                        m_e.group("src_file") == "AGENTS.md"
                        or m_e.group("dst_file") == "AGENTS.md"
                    ):
                        stripped_edge = RE_SIG_TAG.sub("", stripped_edge).strip()
                    cleaned_edges.append((ln_no, stripped_edge))
                st.topology_entries = cleaned_edges

    advisories: List[str] = []
    merge_harvested_rows_and_hydrate_symbols(
        records,
        all_rows,
        workspace_sig_map,
        advisories,
        ack_targets=migrate_ack_targets,
    )
    merge_harvested_adr_rows(adr_records, harvested_shards)
    why_bytes_by_rel = _load_why_sidecars_readonly(root, discovered_why_sidecars, records)

    outputs = build_documents(
        root=root,
        records=records,
        adr_records=adr_records,
        quarantine_log=quarantine_log,
        runtimes=runtimes,
        harvested_shards=harvested_shards,
        workspace_sig_map=workspace_sig_map,
        root_len=root_len,
        force_single=force_single,
        compact_mode=compact_mode,
        advisories=advisories,
        cfg=eff_cfg,
        why_sidecars_by_rel=why_bytes_by_rel,
    )
    for adv in dict.fromkeys(advisories):
        print(adv, file=sys.stderr)

    stale_shards = [p for p in existing_shards if p not in outputs and not p.is_symlink()]
    changed_outputs = {
        out_p: content
        for out_p, content in outputs.items()
        if orig_shard_bytes.get(out_p) != content.encode("utf-8")
    }
    if not dry_run and (changed_outputs or stale_shards):
        atomic_commit_outputs(
            root,
            changed_outputs if not stale_shards else outputs,
            clean_stale_shards=bool(stale_shards),
            known_existing_shards=existing_shards,
        )

    root_doc = outputs.get(root / "TOKENME.txt", "")
    m_sr = STATE_ROOT_PATTERN.search(root_doc)
    sr_str = m_sr.group(2) if m_sr else "UNKNOWN"
    prefix = "[DRY-RUN] " if dry_run else ""
    print(
        f"[OK] {prefix}Migrated repository to TOKENME v{SPEC_VERSION} "
        f"(config_upgraded={cfg_needs_rewrite}, sidecars_migrated={len(l3_migrations)}, "
        f"agents_upgraded={agents_migrated}, shards={len(outputs)}) | STATE_ROOT: {sr_str}"
    )
    return 0


def _format_init_why_missing_target_error(cli_cmd: str) -> str:
    return (
        "[ERROR] '--init-why' requires at least one governed target file path.\n"
        f"  Usage:   {cli_cmd} [root] --init-why FILE [FILE ...] [--force] [--dry-run]\n"
        "  Purpose: Scaffolds co-located '<FILE>.why.txt' pre-mutation rationale sidecar(s)\n"
        "           for comment-hostile configs/tables (.json, .csv), vector/CAD assets (.svg),\n"
        "           or file-wide invariants.\n"
        f"  Example: {cli_cmd} --init-why config/pinmap.json assets/cut_profile.svg"
    )


def _format_init_skim_missing_target_error(cli_cmd: str) -> str:
    return (
        "[ERROR] '--init-skim' requires at least one opaque asset or part-sidecar target path.\n"
        f"  Usage:   {cli_cmd} [root] --init-skim TARGET [TARGET ...] [--force] [--dry-run]\n"
        "  Targets: Pass an opaque asset path to scaffold '<asset>.skim.txt', or pass an\n"
        "           explicit '<asset>.<part>.skim.txt' path (next to an existing '<asset>')\n"
        "           to scaffold a multi-stage part sidecar (<part> matches [A-Za-z0-9_-]+).\n"
        f"  Example: {cli_cmd} --init-skim docs/manual.pdf docs/manual.pdf.ch1.skim.txt"
    )


class _TokenmeHelpFormatter(argparse.RawDescriptionHelpFormatter):
    pass


class _TokenmeArgumentParser(argparse.ArgumentParser):
    def error(self, message: str) -> NoReturn:
        if "argument --init-why:" in message:
            print(_format_init_why_missing_target_error(self.prog), file=sys.stderr)
            self.exit(2)
        if "argument --init-skim:" in message:
            print(_format_init_skim_missing_target_error(self.prog), file=sys.stderr)
            self.exit(2)
        super().error(message)


def build_arg_parser(cli_cmd: Optional[str] = None) -> argparse.ArgumentParser:
    """Build the 5-group pure-ASCII CLI ArgumentParser with -V/--version and suppressed --override-budget."""
    eff_cmd = cli_cmd if cli_cmd is not None else _cli_cmd_hint()
    epilog = (
        "Exit Codes:\n"
        "  0  Success (or CLEAN verification / triage with non-blocking advisories only)\n"
        "  1  Usage/CLI error, missing target, clobber abort, or lexical ADR touchpoint error\n"
        "  2  Drift/epistemic gate failure, config/plugin trust/security error, or missing CLI target\n"
        "\n"
        "Common 3.x Workflows:\n"
        f"  {eff_cmd} --init                      Cold-start TOKENME.txt and AGENTS.md\n"
        f"  {eff_cmd}                             Synchronize spans, hashes, sidecars, and STATE_ROOT (alias: --sync)\n"
        f"  {eff_cmd} --triage                    List drift/unfilled items; seal internal edits with {eff_cmd} --ack <file>\n"
        f"  {eff_cmd} --check --staged            CI and pre-commit Merkle + staged Git index parity gate\n"
        f"  {eff_cmd} --init-config               Write canonical config_version 2 .tokenme/config.json\n"
        f"  {eff_cmd} --init-why <file>           Scaffold co-located <file>.why.txt pre-mutation rationale stub\n"
        f"  {eff_cmd} --init-skim <asset>         Scaffold <asset>.skim.txt or <asset>.<part>.skim.txt stub\n"
        f"  {eff_cmd} --init-local                Initialize gitignored TOKENME.local.txt private overlay\n"
        f"  {eff_cmd} --trust-plugins             Interactively trust .tokenme/plugins/ SHA-256 digests\n"
    )
    parser = _TokenmeArgumentParser(
        prog=eff_cmd,
        formatter_class=_TokenmeHelpFormatter,
        description=(
            f"TOKENME Spec v{SPEC_VERSION} | CLI v{VERSION} -- Zero-dependency epistemic state compiler, "
            "ADR blast-radius indexer, sidecar scaffolder, triage dispatcher, and Merkle verifier."
        ),
        epilog=epilog,
    )
    parser.add_argument(
        "root",
        nargs="?",
        default=".",
        help="Repository root directory (default: current directory).",
    )
    parser.add_argument(
        "-V",
        "--version",
        action="version",
        version=f"%(prog)s {VERSION} (TOKENME Spec v{SPEC_VERSION})",
    )
    parser.add_argument(
        "--override-budget",
        nargs="+",
        metavar="TARGET",
        default=None,
        help=argparse.SUPPRESS,
    )

    g_core = parser.add_argument_group("Core Workflow & Verification Modes")
    g_core.add_argument(
        "--init",
        action="store_true",
        help="Scaffold TOKENME.txt (and Profile A AGENTS.md if missing) in a cold repository.",
    )
    g_core.add_argument(
        "--sync",
        "--fix",
        dest="sync",
        action="store_true",
        help="Synchronize [L1-Ln] spans, structural signatures, sidecars, and STATE_ROOT (default when no mode flag is given).",
    )
    g_core.add_argument(
        "--compact",
        action="store_true",
        help="Coalesce contracted child shards below the hysteresis merge floor.",
    )
    g_core.add_argument(
        "--check",
        action="store_true",
        help="Read-only Merkle STATE_ROOT and epistemic validation gate (exits 2 on drift or unfilled stubs).",
    )
    g_core.add_argument(
        "--staged",
        action="store_true",
        help="With --check, enforce bi-directional Git staged-index parity and zero unstaged drift.",
    )
    g_core.add_argument(
        "--triage",
        action="store_true",
        help="Emit deterministic maintenance work queue without mutating disk (pair with --check to exit 2 on active items).",
    )
    g_core.add_argument(
        "--strict-bytes",
        action="store_true",
        help="With --triage, report comment-only byte changes even when structural signatures match.",
    )
    g_core.add_argument(
        "--ack",
        nargs="+",
        metavar="FILE",
        help="Atomically re-seal hashes for internal edits whose public contract and prose remain unchanged.",
    )

    g_util = parser.add_argument_group("Sidecar, Config & Migration Utilities")
    g_util.add_argument(
        "--init-why",
        nargs="+",
        metavar="FILE",
        default=None,
        help="Scaffold co-located <FILE>.why.txt pre-mutation rationale sidecar stub(s).",
    )
    g_util.add_argument(
        "--init-skim",
        nargs="+",
        metavar="TARGET",
        default=None,
        help="Scaffold <asset>.skim.txt or multi-stage <asset>.<part>.skim.txt opaque asset sidecar stub(s).",
    )
    g_util.add_argument(
        "--init-config",
        action="store_true",
        help="Write canonical config_version 2 JSONC template to .tokenme/config.json (UTF-8 without BOM).",
    )
    g_util.add_argument(
        "--dump-config",
        action="store_true",
        help="Print canonical config_version 2 JSONC reference catalog to stdout and exit 0.",
    )
    g_util.add_argument(
        "--migrate-v3",
        action="store_true",
        help="Atomically upgrade a TOKENME v2.x workspace (.l3.txt, config_version 1, shards, AGENTS.md) to v3.0.",
    )

    g_local = parser.add_argument_group("Local Private Overlay (TOKENME.local.txt)")
    g_local.add_argument(
        "--init-local",
        action="store_true",
        help="Initialize gitignored local overlay (.tokenme/config.local.json and TOKENME.local.txt).",
    )
    g_local.add_argument(
        "--purpose",
        action="store_true",
        help="With --init-local, include # === [PURPOSE] === in TOKENME.local.txt.",
    )
    g_local.add_argument(
        "--topology",
        action="store_true",
        help="With --init-local, include # === [TOPOLOGY] === in TOKENME.local.txt.",
    )
    g_local.add_argument(
        "--gitignore",
        action="store_true",
        help="With --init-local, append generic local overlay ignore rules to tracked .gitignore instead of .git/info/exclude.",
    )
    g_local.add_argument(
        "--public-only",
        action="store_true",
        help="With --sync, --compact, --check, or --triage, operate strictly on public manifests and bypass local overlays.",
    )

    g_plug = parser.add_argument_group("Plugin Execution Trust (.tokenme/plugins/)")
    g_plug.add_argument(
        "--trust-plugins",
        action="store_true",
        help="Interactively approve declared .tokenme/plugins/ SHA-256 digests in local Git config (requires TTY).",
    )
    g_plug.add_argument(
        "--untrust-plugins",
        action="store_true",
        help="Revoke locally trusted .tokenme/plugins/ entries from local Git config.",
    )
    g_plug.add_argument(
        "--allow-plugins",
        action="store_true",
        help="Authorize declared .tokenme/plugins/ execution for this invocation in CI or non-Git workspaces.",
    )

    g_mod = parser.add_argument_group("Execution Modifiers & Threshold Overrides")
    g_mod.add_argument(
        "--force",
        action="store_true",
        help="Allow overwriting existing targets with --init, --init-local, --init-config, --init-why, or --init-skim.",
    )
    g_mod.add_argument(
        "--force-init",
        action="store_true",
        help="Alias for --init --force.",
    )
    g_mod.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview state computation or scaffolding without writing files to disk.",
    )
    g_mod.add_argument(
        "--single",
        action="store_true",
        help="Force monolithic single-file TOKENME.txt output without child shard splitting.",
    )
    g_mod.add_argument(
        "--leaf-len",
        type=int,
        default=None,
        metavar="N",
        help="Hex digest length override for ADR (default 8) and sidecar (default 6) leaf hashes (6..64).",
    )
    g_mod.add_argument(
        "--root-len",
        type=int,
        default=DEFAULT_ROOT_HASH_LEN,
        metavar="N",
        help="Hex digest length for Merkle STATE_ROOT (default 8, range 8..64).",
    )
    g_mod.add_argument(
        "--adr-dir",
        type=str,
        default=None,
        metavar="DIR",
        help="Override decision-record directory relative to repository root.",
    )
    g_mod.add_argument(
        "--max-size-kb",
        type=int,
        default=None,
        metavar="KB",
        help="Override max text/source file size ceiling in KiB (default 1024).",
    )
    return parser


def _rel_posix_under_root(abs_p: Path, root_real: Path) -> Optional[str]:
    try:
        rel_str = abs_p.relative_to(root_real).as_posix()
        return None if rel_str in ("", ".") else rel_str
    except ValueError:
        if _CASE_FOLD_FS:
            abs_s = str(abs_p)
            root_s = str(root_real)
            prefix = root_s if root_s.endswith(os.sep) else root_s + os.sep
            if abs_s.lower().startswith(prefix.lower()):
                rel_tail = abs_s[len(prefix) :].replace("\\", "/").strip("/")
                return rel_tail or None
        return None


def _walk_confined_segments(
    root_real: Path, rel_posix: str, raw_target: str
) -> Tuple[Optional[os.stat_result], bool, int, Optional[str]]:
    """Walk path segments via os.lstat to reject symlinks and Windows junctions escaping root_real."""
    segs = rel_posix.split("/")
    cur = root_real
    leaf_st: Optional[os.stat_result] = None
    last_idx = len(segs) - 1
    parent_exists = last_idx == 0
    for idx, seg in enumerate(segs):
        cur = cur / seg
        try:
            st = os.lstat(cur)
        except OSError:
            break
        if stat.S_ISLNK(st.st_mode):
            return (
                None,
                False,
                2,
                f"[SECURITY ERROR] Exit 2: Symlink component prohibited in target path '{raw_target}'.",
            )
        if os.name == "nt":
            try:
                cur_real = cur.resolve()
                if cur_real == root_real or _rel_posix_under_root(cur_real, root_real) is None:
                    return (
                        None,
                        False,
                        2,
                        f"[SECURITY ERROR] Exit 2: Symlink or directory junction escaping root prohibited in '{raw_target}'.",
                    )
            except (OSError, RuntimeError):
                return (
                    None,
                    False,
                    2,
                    f"[SECURITY ERROR] Exit 2: Unable to verify path confinement for '{raw_target}'.",
                )
        if idx == last_idx - 1:
            parent_exists = stat.S_ISDIR(st.st_mode)
        if idx == last_idx:
            leaf_st = st
    return leaf_st, parent_exists, 0, None


def _resolve_scaffolder_rel_target(
    root_real: Path, raw_target: str, root_abs: Optional[Path] = None
) -> Tuple[Optional[str], Optional[os.stat_result], bool, int, Optional[str]]:
    """Resolve and confine a scaffolder target path using lexical abspath and lstat segment checks.

    Why: Using os.path.abspath before _walk_confined_segments avoids premature symlink
    resolution from Path.resolve(), preserving symlink/junction rejection (Exit 2).
    """
    if not isinstance(raw_target, str) or not raw_target.strip() or "\x00" in raw_target:
        return None, None, False, 1, f"[ERROR] Invalid empty or malformed target path '{raw_target}'."
    raw_clean = raw_target.strip()
    raw_posix = raw_clean.replace("\\", "/")
    raw_parts = raw_posix.split("/")
    if ".." in raw_parts:
        return (
            None,
            None,
            False,
            1,
            f"[ERROR] Parent directory traversal ('..') is prohibited in target path '{raw_target}'.",
        )
    is_abs = Path(raw_clean).is_absolute() or _RE_DRIVE_PREFIX.match(raw_posix) is not None
    if is_abs:
        abs_p = Path(os.path.abspath(raw_clean))
        rel_str = _rel_posix_under_root(abs_p, root_real)
        if rel_str is None and root_abs is not None:
            rel_str = _rel_posix_under_root(abs_p, root_abs)
        if rel_str is None:
            return (
                None,
                None,
                False,
                1,
                f"[ERROR] Target path '{raw_target}' resolves outside repository root '{root_real}'.",
            )
        rel_posix = rel_str
    else:
        segs = [s for s in raw_parts if s and s != "."]
        if not segs:
            return None, None, False, 1, f"[ERROR] Target path '{raw_target}' does not identify a file."
        rel_posix = "/".join(segs)
    if not _is_confined_repo_rel_posix(rel_posix):
        return None, None, False, 1, f"[ERROR] Target path '{raw_target}' is not a valid repository-relative path."
    leaf_st, parent_exists, err_code, err_msg = _walk_confined_segments(
        root_real, rel_posix, raw_target
    )
    if err_code != 0:
        return None, None, False, err_code, err_msg
    if leaf_st is None and not is_abs:
        abs_cwd = Path(os.path.abspath(Path.cwd() / raw_clean))
        alt_rel = _rel_posix_under_root(abs_cwd, root_real)
        if alt_rel is None and root_abs is not None:
            alt_rel = _rel_posix_under_root(abs_cwd, root_abs)
        if alt_rel is not None and alt_rel != rel_posix and _is_confined_repo_rel_posix(alt_rel):
            alt_leaf_st, alt_parent_exists, alt_code, alt_err = _walk_confined_segments(
                root_real, alt_rel, raw_target
            )
            if alt_code != 0:
                return None, None, False, alt_code, alt_err
            if alt_leaf_st is not None or alt_parent_exists:
                rel_posix, leaf_st, parent_exists = alt_rel, alt_leaf_st, alt_parent_exists
    return rel_posix, leaf_st, parent_exists, 0, None


def run_init_config(
    root: Path,
    *,
    force: bool = False,
    dry_run: bool = False,
    cli_cmd: Optional[str] = None,
) -> int:
    """Materialize canonical config_version 2 JSONC template to .tokenme/config.json in UTF-8 without BOM."""
    eff_cmd = cli_cmd if cli_cmd is not None else _cli_cmd_hint()
    if not root.is_dir():
        print(f"[ERROR] Target directory does not exist: {root}", file=sys.stderr)
        return 1
    root_real = root.resolve()
    control_dir = root_real / ".tokenme"
    cfg_path = control_dir / "config.json"
    if os.path.lexists(control_dir):
        if os.path.islink(control_dir) or not control_dir.is_dir():
            print(
                "[CONFIG ERROR] Exit 2: Control-plane directory '.tokenme' must be a non-symlink directory.",
                file=sys.stderr,
            )
            return 2
        if os.name == "nt":
            try:
                if _rel_posix_under_root(control_dir.resolve(), root_real) is None:
                    print(
                        "[CONFIG ERROR] Exit 2: Control-plane directory '.tokenme' must reside inside repository root.",
                        file=sys.stderr,
                    )
                    return 2
            except (OSError, RuntimeError):
                print(
                    "[CONFIG ERROR] Exit 2: Control-plane directory '.tokenme' could not be verified.",
                    file=sys.stderr,
                )
                return 2
    if os.path.lexists(cfg_path):
        if os.path.islink(cfg_path) or not cfg_path.is_file():
            print(
                "[CONFIG ERROR] Exit 2: '.tokenme/config.json' cannot be a symlink or directory.",
                file=sys.stderr,
            )
            return 2
        if not force:
            print(
                f"[ABORT] '.tokenme/config.json' already exists. Use '{eff_cmd} --init-config --force' to overwrite, "
                f"or '{eff_cmd} --dump-config' to print defaults to stdout.",
                file=sys.stderr,
            )
            return 1
    text_payload = DUMP_CONFIG_TEMPLATE.replace("\r\n", "\n").rstrip("\n") + "\n"
    byte_len = utf8_byte_len(text_payload)
    if dry_run:
        print(
            f"[DRY-RUN] Would write canonical config_version 2 template to .tokenme/config.json ({byte_len} bytes, UTF-8 no-BOM)."
        )
        return 0
    atomic_commit_outputs(root_real, {cfg_path: text_payload}, clean_stale_shards=False)
    git_hint = (
        " Stage via 'git add .tokenme/config.json' before running '--check'."
        if _has_own_git_marker(root_real)
        else ""
    )
    print(f"[OK] Wrote canonical config_version 2 template to .tokenme/config.json.{git_hint}")
    return 0


def run_init_why(
    root: Path,
    targets: Sequence[str],
    *,
    force: bool = False,
    dry_run: bool = False,
    cfg: Optional[EffectiveConfig] = None,
    cli_cmd: Optional[str] = None,
) -> int:
    """Scaffold co-located <FILE>.why.txt pre-mutation rationale stubs for explicit governed targets."""
    eff_cmd = cli_cmd if cli_cmd is not None else _cli_cmd_hint()
    active_cfg = cfg if cfg is not None else DEFAULT_EFFECTIVE_CONFIG
    if not targets:
        print(_format_init_why_missing_target_error(eff_cmd), file=sys.stderr)
        return 2
    if not root.is_dir():
        print(f"[ERROR] Target directory does not exist: {root}", file=sys.stderr)
        return 1
    root_abs = Path(os.path.abspath(root))
    root_real = root.resolve()

    def _fail_why(msg: str, code: int = 1) -> int:
        if code == 1:
            print(
                f"{msg}\n"
                f"  Usage:   {eff_cmd} [root] --init-why FILE [FILE ...] [--force] [--dry-run]\n"
                f"  Example: {eff_cmd} --init-why config/pinmap.json",
                file=sys.stderr,
            )
        else:
            print(msg, file=sys.stderr)
        return code

    validated_targets: List[Tuple[str, Path, os.stat_result]] = []
    seen_targets: Set[str] = set()
    for raw_t in targets:
        rel_target, leaf_st, _, err_code, err_msg = _resolve_scaffolder_rel_target(
            root_real, raw_t, root_abs=root_abs
        )
        if rel_target is None:
            return _fail_why(err_msg or f"[ERROR] Invalid target '{raw_t}'.", code=err_code)
        dedup_key = rel_target.lower() if _CASE_FOLD_FS else rel_target
        if dedup_key in seen_targets:
            continue
        segs = rel_target.split("/")
        if any(s.lower() in (".git", ".tokenme") for s in segs):
            return _fail_why(
                f"[ERROR] Control-plane or Git path '{rel_target}' cannot carry a '*.why.txt' sidecar."
            )
        fname = segs[-1]
        fname_low = fname.lower()
        if (
            fname_low == "agents.md"
            or (fname.startswith("TOKENME") and fname.endswith(".txt"))
            or is_local_overlay_manifest(fname)
        ):
            return _fail_why(
                f"[ERROR] Governance or manifest file '{rel_target}' cannot carry a '*.why.txt' sidecar."
            )
        if is_why_sidecar_filename(fname):
            parent_rel = rel_target[: -len(WHY_SIDECAR_SUFFIX)]
            return _fail_why(
                f"[ERROR] '{rel_target}' is already a why-sidecar; pass governed parent path '{parent_rel}' instead."
            )
        if is_skim_sidecar_filename(fname) or fname_low.endswith(LEGACY_L3_SIDECAR_SUFFIX):
            return _fail_why(
                f"[ERROR] Sidecar file '{rel_target}' cannot carry a '*.why.txt' sidecar; pass the governed parent asset path instead."
            )
        if leaf_st is None:
            return _fail_why(f"[ERROR] Target file '{rel_target}' does not exist.")
        if not stat.S_ISREG(leaf_st.st_mode):
            return _fail_why(
                f"[ERROR] Target '{rel_target}' is a directory or non-regular file; pass a governed file path."
            )
        if leaf_st.st_size <= 0:
            return _fail_why(
                f"[ERROR] Target file '{rel_target}' is empty (0 bytes) and cannot be indexed."
            )
        dest_rel = f"{rel_target}{WHY_SIDECAR_SUFFIX}"
        dest_path = root_real / dest_rel
        try:
            dest_st: Optional[os.stat_result] = os.lstat(dest_path)
        except OSError:
            dest_st = None
        if dest_st is not None:
            if stat.S_ISLNK(dest_st.st_mode):
                return _fail_why(
                    f"[SECURITY ERROR] Exit 2: Destination '{dest_rel}' is a symlink.",
                    code=2,
                )
            if not stat.S_ISREG(dest_st.st_mode):
                return _fail_why(
                    f"[ERROR] Destination '{dest_rel}' exists and is not a regular file."
                )
            if not force:
                print(
                    f"[ABORT] '{dest_rel}' already exists. Pass '--force' to overwrite.",
                    file=sys.stderr,
                )
                return 1
        seen_targets.add(dedup_key)
        validated_targets.append((rel_target, root_real / rel_target, leaf_st))

    planned_writes: Dict[Path, str] = {}
    planned_rels: List[str] = []
    for rel_target, target_path, target_st in validated_targets:
        sigs = _extract_single_file_anchor_sigs(
            root_real,
            rel_target,
            cfg=active_cfg,
            class_a_extractors=None,
            root_real=root_real,
            pre_resolved=(target_path, target_st),
        )
        sample = sorted(k for k in (sigs or {}) if k != "*")[:8]
        anchors_hint = "`*` (file-wide)" + (
            ", " + ", ".join(f"`{a}`" for a in sample) if sample else ""
        )
        dest_rel = f"{rel_target}{WHY_SIDECAR_SUFFIX}"
        stub_text = (
            f"# TOKENME WHY SIDECAR | TARGET: {rel_target}\n"
            "# Classes: INVARIANT | TOMBSTONE | TRANSIENT\n"
            "# Optional Column 4 tokens: HUMAN_LOCKED (requires interactive TTY on --ack) | Check: <rel_file>::<anchor>\n"
            f"# Available anchors: {anchors_hint}\n"
            "\n"
            "| Anchor | Class | Constraint & Causal Rationale | Authority / Clear_Condition |\n"
            "| :--- | :--- | :--- | :--- |\n"
            "| `*` | `INVARIANT` | [BOOTSTRAP_REQUIRED] Replace with concrete constraint and causal failure mode. | [BOOTSTRAP_REQUIRED] Replace with ADR/spec authority, HUMAN_LOCKED, or Check: file::anchor. |\n"
        )
        planned_writes[root_real / dest_rel] = stub_text
        planned_rels.append(dest_rel)

    if dry_run:
        print(
            f"[DRY-RUN] Would scaffold {len(planned_rels)} *.why.txt sidecar stub(s): {', '.join(planned_rels)}."
        )
        return 0
    atomic_commit_outputs(root_real, planned_writes, clean_stale_shards=False)
    print(
        f"[OK] Scaffolded {len(planned_rels)} *.why.txt sidecar stub(s) ({', '.join(planned_rels)}). "
        f"Populate rationale row(s), then run '{eff_cmd} --sync' to stamp [#sig] locks and badge [+why]."
    )
    return 0


def _ensure_parent_skim_references_children(
    primary_text: str, child_fnames: Sequence[str]
) -> str:
    missing: List[str] = []
    for cf in child_fnames:
        if not re.search(
            r"(?<![A-Za-z0-9_.-])" + re.escape(cf) + r"(?![A-Za-z0-9_.-])",
            primary_text,
        ):
            missing.append(cf)
    if not missing:
        return primary_text
    base = primary_text.replace("\r\n", "\n").rstrip("\n")
    add_lines = ["", "Sub_Sidecars:"] + [f"  - {cf}" for cf in missing]
    return base + "\n" + "\n".join(add_lines) + "\n"


def run_init_skim(
    root: Path,
    targets: Sequence[str],
    *,
    force: bool = False,
    dry_run: bool = False,
    leaf_len: int = DEFAULT_LEAF_HASH_LEN,
    allow_plugins: bool = False,
    cfg: Optional[EffectiveConfig] = None,
    cli_cmd: Optional[str] = None,
) -> int:
    """Scaffold primary <asset>.skim.txt or multi-stage <asset>.<part>.skim.txt stubs for opaque assets.

    Supports OPAQUE_EXTENSIONS and Class B plugins.sidecar_hydrators suffixes, updates
    existing parent primary sidecars while preserving Lines 1-4, and calls
    inspect_opaque_candidate() without leaf_len (Why not pass leaf_len: raises TypeError).
    """
    eff_cmd = cli_cmd if cli_cmd is not None else _cli_cmd_hint()
    active_cfg = cfg if cfg is not None else DEFAULT_EFFECTIVE_CONFIG
    if not targets:
        print(_format_init_skim_missing_target_error(eff_cmd), file=sys.stderr)
        return 2
    if not root.is_dir():
        print(f"[ERROR] Target directory does not exist: {root}", file=sys.stderr)
        return 1
    root_abs = Path(os.path.abspath(root))
    root_real = root.resolve()

    def _fail_skim(msg: str, code: int = 1) -> int:
        if code == 1 and "Usage:" not in msg:
            print(
                f"{msg}\n"
                f"  Usage:   {eff_cmd} [root] --init-skim TARGET [TARGET ...] [--force] [--dry-run]\n"
                f"  Example: {eff_cmd} --init-skim docs/manual.pdf docs/manual.pdf.ch1.skim.txt",
                file=sys.stderr,
            )
        else:
            print(msg, file=sys.stderr)
        return code

    parent_probe_cache: Dict[Tuple[Path, str], Optional[Tuple[str, os.stat_result]]] = {}
    asset_meta_cache: Dict[str, Tuple[OpaqueAssetInfo, int, Optional[Tuple[str, str]]]] = {}
    sidecar_lstat_cache: Dict[str, Optional[os.stat_result]] = {}

    def _is_excluded_skim_parent_name(name: str) -> bool:
        low = name.lower()
        return (
            not name
            or name in (".", "..")
            or "/" in name
            or "\\" in name
            or is_skim_sidecar_filename(name)
            or is_why_sidecar_filename(name)
            or low.endswith(LEGACY_L3_SIDECAR_SUFFIX)
            or (name.startswith("TOKENME") and name.endswith(".txt"))
            or is_local_overlay_manifest(name)
        )

    def _probe_skim_parent_candidate(
        parent_dir: Path, cand_name: str
    ) -> Optional[Tuple[str, os.stat_result]]:
        if _is_excluded_skim_parent_name(cand_name):
            return None
        cache_key = (parent_dir, cand_name.lower() if _CASE_FOLD_FS else cand_name)
        if cache_key in parent_probe_cache:
            return parent_probe_cache[cache_key]
        cand_path = parent_dir / cand_name
        try:
            st = os.lstat(cand_path)
        except OSError:
            parent_probe_cache[cache_key] = None
            return None
        if stat.S_ISLNK(st.st_mode):
            res: Optional[Tuple[str, os.stat_result]] = (cand_name, st)
            parent_probe_cache[cache_key] = res
            return res
        actual_name = cand_name
        if _CASE_FOLD_FS and stat.S_ISREG(st.st_mode):
            try:
                actual_name = cand_path.resolve().name
            except (OSError, RuntimeError):
                actual_name = cand_name
            if _is_excluded_skim_parent_name(actual_name):
                parent_probe_cache[cache_key] = None
                return None
        res = (actual_name, st)
        parent_probe_cache[cache_key] = res
        return res

    def _get_sidecar_lstat(rel_p: str) -> Optional[os.stat_result]:
        k = rel_p.lower() if _CASE_FOLD_FS else rel_p
        if k in sidecar_lstat_cache:
            return sidecar_lstat_cache[k]
        try:
            st_val: Optional[os.stat_result] = os.lstat(root_real / rel_p)
        except OSError:
            st_val = None
        sidecar_lstat_cache[k] = st_val
        return st_val

    def _inspect_eligible_skim_asset(
        asset_path: Path, rel_asset: str, st: os.stat_result
    ) -> Tuple[Optional[Tuple[OpaqueAssetInfo, int, Optional[Tuple[str, str]]]], int, Optional[str]]:
        cached = asset_meta_cache.get(rel_asset)
        if cached is not None:
            return cached, 0, None
        ext = asset_path.suffix.lower()
        matched_hyd = _match_plugin_rule(rel_asset, active_cfg.plugins.sidecar_hydrators)
        if ext not in OPAQUE_EXTENSIONS and matched_hyd is None:
            return (
                None,
                1,
                f"[ERROR] '{rel_asset}' is not an eligible opaque asset for '--init-skim'.\n"
                "  Supported: .pdf, .png, .jpg, .jpeg, .webp, .gif, .bmp, .tif, .tiff, .svg, or extensions declared in plugins.sidecar_hydrators.\n"
                f"  Hint:      For text, code, or config rationale sidecars, run '{eff_cmd} --init-why {rel_asset}'.",
            )
        byte_size = st.st_size
        if byte_size <= 0:
            return (
                None,
                1,
                f"[ERROR] Target asset '{rel_asset}' is empty (0 bytes) and cannot be indexed.",
            )
        if ext in OPAQUE_EXTENSIONS:
            info = inspect_opaque_candidate(asset_path, rel_asset, cfg=active_cfg)
            if info is None:
                return (
                    None,
                    1,
                    f"[ERROR] '{rel_asset}' is below the minimum opaque indexing threshold "
                    f"(micro-icon raster < {MIN_RASTER_BYTES} B or < {active_cfg.discovery.opaque_icon_min_px}px, "
                    f"or decorative micro-SVG < {MIN_SVG_ICON_BYTES} B without '<text>' or 'id=').",
                )
        else:
            assert matched_hyd is not None
            try:
                src_hash = stream_sha256_hex(asset_path, length=12)
            except OSError as exc:
                return None, 1, f"[ERROR] Failed to read asset '{rel_asset}': {exc}"
            info = OpaqueAssetInfo(
                modality="CUSTOM_PAYLOAD",
                source_hash=src_hash,
                est_pages=1,
                dimensions=f"{byte_size}B",
                pre_scraped_meta=f"CUSTOM_PAYLOAD:{matched_hyd[0]}",
                is_cold_payload=True,
                sidecar_rel_path=f"{rel_asset}{SKIM_SIDECAR_SUFFIX}",
            )
        result = (info, byte_size, matched_hyd)
        asset_meta_cache[rel_asset] = result
        return result, 0, None

    raw_specs: List[Tuple[str, str, Optional[str]]] = []
    for raw_t in targets:
        rel_target, leaf_st, parent_exists, err_code, err_msg = _resolve_scaffolder_rel_target(
            root_real, raw_t, root_abs=root_abs
        )
        if rel_target is None:
            return _fail_skim(err_msg or f"[ERROR] Invalid target '{raw_t}'.", code=err_code)
        segs = rel_target.split("/")
        if any(s.lower() in (".git", ".tokenme") for s in segs):
            return _fail_skim(
                f"[ERROR] Control-plane or Git path '{rel_target}' cannot be targeted by '--init-skim'."
            )
        target_name = segs[-1]
        target_low = target_name.lower()
        if (
            target_low == "agents.md"
            or (target_name.startswith("TOKENME") and target_name.endswith(".txt"))
            or is_local_overlay_manifest(target_name)
        ):
            return _fail_skim(
                f"[ERROR] Governance or manifest file '{rel_target}' cannot carry a '*.skim.txt' sidecar."
            )
        if is_why_sidecar_filename(target_name) or target_low.endswith(LEGACY_L3_SIDECAR_SUFFIX):
            return _fail_skim(
                f"[ERROR] Sidecar file '{rel_target}' cannot be targeted by '--init-skim'; pass the parent opaque asset path instead."
            )
        if not is_skim_sidecar_filename(target_name):
            if leaf_st is None:
                return _fail_skim(f"[ERROR] Target asset '{rel_target}' does not exist.")
            if not stat.S_ISREG(leaf_st.st_mode):
                return _fail_skim(
                    f"[ERROR] Target '{rel_target}' is a directory or non-regular file."
                )
            meta, m_code, m_err = _inspect_eligible_skim_asset(
                root_real / rel_target, rel_target, leaf_st
            )
            if meta is None:
                return _fail_skim(
                    m_err or f"[ERROR] Asset '{rel_target}' is not eligible.", code=m_code
                )
            raw_specs.append((rel_target, f"{rel_target}{SKIM_SIDECAR_SUFFIX}", None))
        else:
            if not parent_exists:
                return _fail_skim(f"[ERROR] Parent directory for '{rel_target}' does not exist.")
            parent_rel = rel_target.rsplit("/", 1)[0] if "/" in rel_target else ""
            parent_dir = root_real / parent_rel if parent_rel else root_real
            stem = target_name[: -len(SKIM_SIDECAR_SUFFIX)]
            matched_part: Optional[str] = None
            probed = _probe_skim_parent_candidate(parent_dir, stem)
            if probed is None:
                base, sep, cand_part = stem.rpartition(".")
                if sep == "." and _RE_SKIM_PART_SLUG.fullmatch(cand_part):
                    probed = _probe_skim_parent_candidate(parent_dir, base)
                    if probed is not None:
                        matched_part = cand_part
            if probed is None:
                return _fail_skim(
                    f"[ERROR] Cannot bind '{rel_target}' to an existing parent opaque asset.\n"
                    "  Expected: An existing '<asset>' path, '<asset>.skim.txt', or '<asset>.<part>.skim.txt'\n"
                    "            where '<asset>' exists in the same directory and '<part>' matches [A-Za-z0-9_-]+ (no dots)."
                )
            actual_name, st_parent = probed
            rel_asset = f"{parent_rel}/{actual_name}".lstrip("/")
            if stat.S_ISLNK(st_parent.st_mode):
                return _fail_skim(
                    f"[SECURITY ERROR] Exit 2: Symlink target prohibited '{rel_asset}'.",
                    code=2,
                )
            if not stat.S_ISREG(st_parent.st_mode):
                return _fail_skim(
                    f"[ERROR] Parent asset '{rel_asset}' for '{rel_target}' is not a regular file."
                )
            meta, m_code, m_err = _inspect_eligible_skim_asset(
                parent_dir / actual_name, rel_asset, st_parent
            )
            if meta is None:
                return _fail_skim(
                    m_err or f"[ERROR] Asset '{rel_asset}' is not eligible.", code=m_code
                )
            rel_sidecar = (
                f"{rel_asset}.{matched_part}{SKIM_SIDECAR_SUFFIX}"
                if matched_part is not None
                else f"{rel_asset}{SKIM_SIDECAR_SUFFIX}"
            )
            sc_key = rel_sidecar.lower() if _CASE_FOLD_FS else rel_sidecar
            tgt_key = rel_target.lower() if _CASE_FOLD_FS else rel_target
            if sc_key == tgt_key:
                sidecar_lstat_cache[sc_key] = leaf_st
            raw_specs.append((rel_asset, rel_sidecar, matched_part))

    dedup_specs: List[Tuple[str, str, Optional[str]]] = []
    seen_sidecars: Set[str] = set()
    for rel_asset, rel_sidecar, part_slug in raw_specs:
        s_key = rel_sidecar.lower() if _CASE_FOLD_FS else rel_sidecar
        if s_key in seen_sidecars:
            continue
        seen_sidecars.add(s_key)
        dedup_specs.append((rel_asset, rel_sidecar, part_slug))

    for rel_asset, rel_sidecar, part_slug in dedup_specs:
        dest_st = _get_sidecar_lstat(rel_sidecar)
        if dest_st is not None:
            if stat.S_ISLNK(dest_st.st_mode):
                print(
                    f"[SECURITY ERROR] Exit 2: Destination '{rel_sidecar}' is a symlink.",
                    file=sys.stderr,
                )
                return 2
            if not stat.S_ISREG(dest_st.st_mode):
                print(
                    f"[ERROR] Destination '{rel_sidecar}' exists and is not a regular file.",
                    file=sys.stderr,
                )
                return 1
            if not force:
                print(
                    f"[ABORT] '{rel_sidecar}' already exists. Pass '--force' to overwrite.",
                    file=sys.stderr,
                )
                return 1
        if part_slug is not None:
            primary_rel = f"{rel_asset}{SKIM_SIDECAR_SUFFIX}"
            primary_st = _get_sidecar_lstat(primary_rel)
            if primary_st is not None:
                if stat.S_ISLNK(primary_st.st_mode):
                    print(
                        f"[SECURITY ERROR] Exit 2: Parent primary sidecar '{primary_rel}' is a symlink.",
                        file=sys.stderr,
                    )
                    return 2
                if not stat.S_ISREG(primary_st.st_mode):
                    print(
                        f"[ERROR] Parent primary sidecar '{primary_rel}' exists and is not a regular file.",
                        file=sys.stderr,
                    )
                    return 1

    explicit_primary_assets = {ra for ra, _, ps in dedup_specs if ps is None}
    auto_primary_assets = [
        ra
        for ra in dict.fromkeys(ra for ra, _, ps in dedup_specs if ps is not None)
        if ra not in explicit_primary_assets
        and _get_sidecar_lstat(f"{ra}{SKIM_SIDECAR_SUFFIX}") is None
    ]
    primaries_to_create = list(
        dict.fromkeys([ra for ra, _, ps in dedup_specs if ps is None] + auto_primary_assets)
    )
    needs_class_b = any(asset_meta_cache[ra][2] is not None for ra in primaries_to_create)
    if needs_class_b:
        trust_err = verify_required_plugin_trust(
            root_real,
            active_cfg,
            allow_plugins=allow_plugins,
            mode_label="--init-skim",
            require_class_b=True,
        )
        if trust_err is not None:
            print(trust_err, file=sys.stderr)
            return 2

    children_by_rel_asset: Dict[str, List[str]] = {}
    for rel_asset, rel_sidecar, part_slug in dedup_specs:
        if part_slug is not None:
            children_by_rel_asset.setdefault(rel_asset, []).append(rel_sidecar.rsplit("/", 1)[-1])

    planned_writes: Dict[Path, str] = {}
    planned_rels: List[str] = []
    primaries_created_set: Set[str] = set(primaries_to_create)

    for rel_asset in primaries_to_create:
        info, byte_size, matched_hyd = asset_meta_cache[rel_asset]
        primary_rel = f"{rel_asset}{SKIM_SIDECAR_SUFFIX}"
        primary_bytes, fallback_warn = _render_primary_skim_sidecar(
            root_real,
            rel_asset,
            byte_size,
            info,
            active_cfg,
            matched_hyd=matched_hyd,
            child_fnames=children_by_rel_asset.get(rel_asset, ()),
            run_hydrator=not dry_run,
        )
        if fallback_warn is not None:
            print(fallback_warn, file=sys.stderr)
        planned_writes[root_real / primary_rel] = primary_bytes.decode(
            "utf-8", errors="replace"
        ).replace("\r\n", "\n")
        planned_rels.append(primary_rel)

    for rel_asset, child_fnames in children_by_rel_asset.items():
        if rel_asset in primaries_created_set:
            continue
        primary_rel = f"{rel_asset}{SKIM_SIDECAR_SUFFIX}"
        primary_path = root_real / primary_rel
        try:
            existing_primary = primary_path.read_text(encoding="utf-8", errors="ignore").replace(
                "\r\n", "\n"
            )
        except OSError as exc:
            print(f"[ERROR] Failed to read existing '{primary_rel}': {exc}", file=sys.stderr)
            return 1
        updated_primary = _ensure_parent_skim_references_children(existing_primary, child_fnames)
        if updated_primary != existing_primary:
            planned_writes[primary_path] = updated_primary

    for rel_asset, rel_sidecar, part_slug in dedup_specs:
        if part_slug is None:
            continue
        info, byte_size, _ = asset_meta_cache[rel_asset]
        child_lines = [
            "# TOKENME SKIM SUB-SIDECAR",
            f"# PARENT_SKIM_FILE: {rel_asset}{SKIM_SIDECAR_SUFFIX}",
            f"# PAYLOAD_FILE: {rel_asset}",
            f"# PAYLOAD_HASH: {info.source_hash}",
            f"# PAYLOAD_BYTES: {byte_size} | EST_PAGES: {info.est_pages} | MODALITY: {info.modality} | PART: {part_slug}",
            "# STATUS: UNHYDRATED_STUB",
            "",
            "[DETERMINISTIC_PRE_SCRAPE]",
            f"Part_ID: {part_slug}",
            f"Extracted_Metadata: {info.pre_scraped_meta}",
            "",
            "[AGENT_HYDRATION_REQUIRED]",
            "Asset_Class: <PENDING: Manual_Chapter | Schematic_Sheet | Datasheet_Section | Workbook_Tab>",
            f"Visual_Or_Content_Summary: <PENDING: 1-3 dense engineering sentence summary for part '{part_slug}'>",
            "Page_Map_And_TOC:",
            f"  - <PENDING: Map page or sheet slice covered by part '{part_slug}'>",
            "Key_Specs_And_OCR:",
            f"  - <PENDING: Critical extracted tables, pinouts, part numbers, or specs for part '{part_slug}'>",
        ]
        planned_writes[root_real / rel_sidecar] = "\n".join(child_lines) + "\n"
        planned_rels.append(rel_sidecar)

    if dry_run:
        print(
            f"[DRY-RUN] Would scaffold {len(planned_rels)} *.skim.txt sidecar stub(s): {', '.join(planned_rels)}."
        )
        return 0
    atomic_commit_outputs(root_real, planned_writes, clean_stale_shards=False)
    print(
        f"[OK] Scaffolded {len(planned_rels)} *.skim.txt sidecar stub(s) ({', '.join(planned_rels)}). "
        f"Hydrate <PENDING:...> fields and set '# STATUS: HYDRATED', then run '{eff_cmd} --sync'."
    )
    return 0


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Parse CLI flags, enforce mode hygiene, and dispatch init, sync, check, triage, ack, or scaffolders.

    Why not evaluate --staged before --migrate-v3, reject --sync --compact, or dispatch
    --init-config after load_repo_config(): --migrate-v3 --staged and --sync --compact
    have existing regression assertions, and --init-config --force must repair corrupted/BOM configs.
    """
    cli_cmd = _cli_cmd_hint()
    parser = build_arg_parser(cli_cmd)
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        if isinstance(exc.code, int):
            return exc.code
        return 0 if exc.code is None else 2
    if args.force_init:
        args.init = True
        args.force = True

    if (args.topology or args.purpose or args.gitignore) and not args.init_local:
        print(
            "[ERROR] '--topology', '--purpose', and '--gitignore' are valid only with '--init-local'.",
            file=sys.stderr,
        )
        return 1

    if args.init_local and (
        args.init
        or args.force_init
        or args.init_config
        or bool(args.init_why)
        or bool(args.init_skim)
        or args.sync
        or args.check
        or args.staged
        or args.triage
        or bool(args.ack)
        or args.compact
        or args.dump_config
        or args.migrate_v3
        or args.trust_plugins
        or args.untrust_plugins
        or args.override_budget is not None
        or args.public_only
    ):
        print(
            "[ERROR] '--init-local' cannot be combined with other mode flags.",
            file=sys.stderr,
        )
        return 1

    if args.public_only and (
        args.init
        or args.force_init
        or args.init_local
        or args.init_config
        or bool(args.init_why)
        or bool(args.init_skim)
        or bool(args.ack)
        or args.override_budget is not None
        or args.dump_config
        or args.migrate_v3
        or args.trust_plugins
        or args.untrust_plugins
        or args.staged
    ):
        print(
            "[ERROR] '--public-only' is valid only with '--sync', '--compact', '--check', or '--triage'.",
            file=sys.stderr,
        )
        return 1

    if (args.trust_plugins or args.untrust_plugins) and (
        (args.trust_plugins and args.untrust_plugins)
        or args.check
        or args.staged
        or args.triage
        or bool(args.ack)
        or args.init
        or args.init_local
        or args.init_config
        or bool(args.init_why)
        or bool(args.init_skim)
        or args.sync
        or args.compact
        or args.dump_config
        or args.migrate_v3
        or args.public_only
        or args.override_budget is not None
    ):
        print(
            "[ERROR] '--trust-plugins' and '--untrust-plugins' cannot be combined with other mode flags.",
            file=sys.stderr,
        )
        return 1

    if args.migrate_v3 and (
        args.check
        or args.staged
        or args.triage
        or bool(args.ack)
        or args.init
        or args.init_local
        or args.init_config
        or bool(args.init_why)
        or bool(args.init_skim)
        or args.sync
        or args.force
        or args.force_init
        or args.dump_config
        or args.trust_plugins
        or args.untrust_plugins
        or args.public_only
        or args.override_budget is not None
    ):
        print(
            f"[ERROR] '--migrate-v3' cannot be combined with other mode flags (run '{cli_cmd} --migrate-v3' or '{cli_cmd} --migrate-v3 --dry-run').",
            file=sys.stderr,
        )
        return 1

    if args.staged and (
        not args.check
        or args.triage
        or args.init
        or args.init_local
        or args.init_config
        or bool(args.init_why)
        or bool(args.init_skim)
        or args.sync
        or bool(args.ack)
        or args.compact
        or args.dump_config
        or args.migrate_v3
        or args.trust_plugins
        or args.untrust_plugins
        or args.override_budget is not None
    ):
        print(
            f"[ERROR] '--staged' is valid only with '--check' (run '{cli_cmd} --check --staged').",
            file=sys.stderr,
        )
        return 1

    active_modes: Set[str] = set()
    if args.init:
        active_modes.add("--init")
    if args.init_local:
        active_modes.add("--init-local")
    if args.init_config:
        active_modes.add("--init-config")
    if args.init_why:
        active_modes.add("--init-why")
    if args.init_skim:
        active_modes.add("--init-skim")
    if args.dump_config:
        active_modes.add("--dump-config")
    if args.migrate_v3:
        active_modes.add("--migrate-v3")
    if args.trust_plugins:
        active_modes.add("--trust-plugins")
    if args.untrust_plugins:
        active_modes.add("--untrust-plugins")
    if args.ack:
        active_modes.add("--ack")
    if args.override_budget is not None:
        active_modes.add("--override-budget")
    if args.sync:
        active_modes.add("--sync")
    if args.compact:
        active_modes.add("--compact")
    if args.check:
        active_modes.add("--check")
    if args.triage:
        active_modes.add("--triage")

    permitted_composite_modes = (
        frozenset({"--sync", "--compact"}),
        frozenset({"--triage", "--check"}),
        frozenset({"--migrate-v3", "--compact"}),
    )
    if len(active_modes) >= 2 and frozenset(active_modes) not in permitted_composite_modes:
        print(
            f"[ERROR] Conflicting mode flags ({', '.join(sorted(active_modes))}); run one mode at a time.",
            file=sys.stderr,
        )
        return 1

    if args.force and not (
        args.init
        or args.init_local
        or args.init_config
        or bool(args.init_why)
        or bool(args.init_skim)
    ):
        print(
            "[ERROR] '--force' is valid only with '--init', '--init-local', '--init-config', '--init-why', or '--init-skim'.",
            file=sys.stderr,
        )
        return 1

    if args.dump_config:
        print(DUMP_CONFIG_TEMPLATE)
        return 0

    root_path = Path(args.root).resolve()
    if not root_path.is_dir():
        print(f"[ERROR] Target directory does not exist: {root_path}", file=sys.stderr)
        return 1

    if args.init_config:
        return run_init_config(
            root_path,
            force=args.force,
            dry_run=args.dry_run,
            cli_cmd=cli_cmd,
        )

    if args.untrust_plugins:
        return run_untrust_plugins(root_path)

    if args.migrate_v3:
        return run_migrate_v3(
            root_path,
            max_size_kb=args.max_size_kb,
            leaf_len=args.leaf_len,
            root_len=args.root_len,
            custom_adr_dir=args.adr_dir,
            force_single=args.single,
            compact_mode=args.compact,
            dry_run=args.dry_run,
            allow_plugins=args.allow_plugins,
        )

    try:
        cfg = load_repo_config(root_path)
    except ConfigValidationError as exc:
        print(f"[CONFIG ERROR] Exit 2: {exc}", file=sys.stderr)
        return 2

    if args.trust_plugins:
        return run_trust_plugins(root_path, cfg)

    if args.init_local:
        return run_init_local(
            root_path,
            include_topology=args.topology,
            include_purpose=args.purpose,
            use_gitignore=args.gitignore,
            force=args.force,
            max_size_kb=args.max_size_kb,
            leaf_len=args.leaf_len,
            root_len=args.root_len,
            force_single=args.single,
            dry_run=args.dry_run,
            allow_plugins=args.allow_plugins,
            cfg=cfg,
        )

    if args.init_why:
        return run_init_why(
            root_path,
            args.init_why,
            force=args.force,
            dry_run=args.dry_run,
            cfg=cfg,
            cli_cmd=cli_cmd,
        )

    if args.init_skim:
        sidecar_leaf_len = args.leaf_len if args.leaf_len is not None else DEFAULT_LEAF_HASH_LEN
        return run_init_skim(
            root_path,
            args.init_skim,
            force=args.force,
            dry_run=args.dry_run,
            leaf_len=sidecar_leaf_len,
            allow_plugins=args.allow_plugins,
            cfg=cfg,
            cli_cmd=cli_cmd,
        )

    effective_max_size_kb = (
        args.max_size_kb if args.max_size_kb is not None else cfg.discovery.max_file_size_kb
    )
    max_size_bytes = max(1, effective_max_size_kb) * 1024
    sidecar_leaf_len = args.leaf_len if args.leaf_len is not None else DEFAULT_LEAF_HASH_LEN
    adr_hash_len = args.leaf_len if args.leaf_len is not None else DEFAULT_ADR_HASH_LEN

    if args.triage or not args.check:
        _emit_config_git_advisory(root_path, cfg)

    if args.triage:
        items, code = run_triage_dispatcher(
            root_path,
            max_size_bytes=max_size_bytes,
            leaf_len=sidecar_leaf_len,
            strict_bytes=args.strict_bytes,
            custom_adr_dir=args.adr_dir,
            cfg=cfg,
            adr_hash_len=adr_hash_len,
            allow_plugins=args.allow_plugins,
            public_only=args.public_only,
        )
        if args.check and any(not it.item_type.endswith("(ADVISORY)") for it in items):
            return 2
        return code

    if args.ack:
        return run_atomic_ack(
            root_path,
            ack_files=args.ack,
            max_size_bytes=max_size_bytes,
            leaf_len=sidecar_leaf_len,
            root_len=args.root_len,
            custom_adr_dir=args.adr_dir,
            cfg=cfg,
            adr_hash_len=adr_hash_len,
            allow_plugins=args.allow_plugins,
        )

    if args.override_budget is not None:
        return run_interactive_budget_override(
            root_path,
            target_spec=args.override_budget,
            max_size_bytes=max_size_bytes,
            leaf_len=sidecar_leaf_len,
            root_len=args.root_len,
            custom_adr_dir=args.adr_dir,
            cfg=cfg,
            adr_hash_len=adr_hash_len,
            allow_plugins=args.allow_plugins,
        )

    if args.check:
        if args.staged:
            code, err_list = run_staged_index_check(
                root_path,
                max_size_bytes=max_size_bytes,
                leaf_len=sidecar_leaf_len,
                root_len=args.root_len,
                custom_adr_dir=args.adr_dir,
                cfg=cfg,
                adr_hash_len=adr_hash_len,
                allow_plugins=args.allow_plugins,
            )
            ok_msg = (
                f"[OK] TOKENME v{SPEC_VERSION} Merkle STATE_ROOT, epistemic gates, and staged Git index parity verified CLEAN."
            )
        else:
            code, err_list = run_integrity_check(
                root_path,
                leaf_len=sidecar_leaf_len,
                root_len=args.root_len,
                custom_adr_dir=args.adr_dir,
                cfg=cfg,
                adr_hash_len=adr_hash_len,
                allow_plugins=args.allow_plugins,
                public_only=args.public_only,
            )
            ok_msg = f"[OK] TOKENME v{SPEC_VERSION} Merkle STATE_ROOT and epistemic gates verified CLEAN."
        if code == 0:
            print(ok_msg)
            return 0
        if code == 1 and args.staged and len(err_list) == 1 and not err_list[0].startswith("[FAIL:"):
            print(f"[ERROR] {err_list[0]}", file=sys.stderr)
            return 1
        print(f"[FAIL] Epistemic state check failed ({len(err_list)} issue(s)):", file=sys.stderr)
        for e in err_list:
            print(f"  - {e}", file=sys.stderr)
        return code

    mode_lbl = "--init" if args.init else ("--compact" if args.compact else "--sync")
    trust_err = verify_required_plugin_trust(
        root_path, cfg, allow_plugins=args.allow_plugins, mode_label=mode_lbl, require_class_b=True
    )
    if trust_err is not None:
        print(trust_err, file=sys.stderr)
        return 2

    local_cfg: Optional[LocalOverlayConfig] = None
    local_disc: Optional[LocalOverlayDiscovery] = None
    verified_local_guard: Optional[Set[str]] = None
    if not args.init and not args.public_only:
        try:
            local_cfg = load_local_config(root_path)
        except ConfigValidationError as exc:
            print(f"[CONFIG ERROR] Exit 2: {exc}", file=sys.stderr)
            return 2
        if local_cfg is not None:
            local_disc = discover_local_overlay_targets(root_path, local_cfg, cfg=cfg)
            iso_err = _verify_local_overlay_git_isolation(root_path, local_disc.guard_rel_paths)
            if iso_err is not None:
                print(iso_err, file=sys.stderr)
                return 2
            verified_local_guard = {_normalize_guard_key(p) for p in local_disc.guard_rel_paths}

    target_root_file = root_path / "TOKENME.txt"
    tokenme_exists = target_root_file.is_file() and not target_root_file.is_symlink()
    agents_target = root_path / "AGENTS.md"
    agents_created_by_init = False

    if args.init:
        if tokenme_exists and not (args.force or args.dry_run):
            root_legacy = _detect_legacy_v2_artifacts(root_path, [target_root_file], [])
            if root_legacy is not None:
                print(_format_legacy_v2_error(root_legacy), file=sys.stderr)
                return 2
            print("[ABORT] `TOKENME.txt` already exists. Use `--init --force` (or `--force-init`) to overwrite.", file=sys.stderr)
            return 1
        # ADR-014: Scaffold canonical Profile A AGENTS.md if missing during cold --init
        if not agents_target.exists() and not args.dry_run:
            try:
                agents_target.write_bytes((DEFAULT_AGENTS_MD_TEMPLATE).encode('utf-8'))
                agents_created_by_init = True
            except OSError:
                pass
    elif not tokenme_exists:
        print(f"[NOTICE] No `TOKENME.txt` found. Run `{cli_cmd} --init` to scaffold.", file=sys.stderr)
        return 1

    public_excluded = local_disc.all_local_rel_set if local_disc is not None else None
    ignore_ctx = _build_workspace_ignore_context(root_path, cfg=cfg)
    try:
        adr_records = discover_adr_records(
            root_path,
            leaf_len=adr_hash_len,
            custom_dir=args.adr_dir,
            ignore_ctx=ignore_ctx,
            cfg=cfg,
            excluded_rel_paths=public_excluded,
        )
    except Exception as exc:
        print(f"[ERROR] ADR discovery failed: {exc}", file=sys.stderr)
        return 1

    enforce_legacy_guard = not (args.init and args.force)
    discovered_shards: List[Path] = []
    orphaned_local_shards: List[Path] = []
    discovered_legacy_l3: List[Path] = []
    discovered_why_sidecars: List[Path] = []
    advisories: List[str] = []
    try:
        class_a_extractors = load_trusted_class_a_extractors(root_path, cfg)
        records, quarantine_log, runtimes, workspace_sig_map = scan_repository(
            root_path,
            max_size_bytes=max_size_bytes,
            leaf_len=sidecar_leaf_len,
            dry_run=True if enforce_legacy_guard else args.dry_run,
            adr_records=adr_records,
            discovered_shards=discovered_shards,
            ignore_ctx=ignore_ctx,
            cfg=cfg,
            discovered_legacy_l3=discovered_legacy_l3 if enforce_legacy_guard else None,
            discovered_why_sidecars=discovered_why_sidecars,
            allow_class_b_hydration=True,
            advisories=advisories,
            class_a_extractors=class_a_extractors,
            local_shards_out=orphaned_local_shards,
            excluded_rel_paths=public_excluded,
        )
    except PluginExecutionError as exc:
        if agents_created_by_init:
            try:
                agents_target.unlink(missing_ok=True)
            except OSError:
                pass
        print(f"[PLUGIN ERROR] Exit 2: {exc}", file=sys.stderr)
        return 2

    if not args.init and not args.public_only and local_cfg is None and orphaned_local_shards:
        print(_format_orphaned_local_manifest_error(root_path, orphaned_local_shards), file=sys.stderr)
        return 2

    preloaded_shard_texts: Dict[str, str] = {}
    if enforce_legacy_guard:
        legacy_reason = _detect_legacy_v2_artifacts(
            root_path,
            discovered_shards,
            discovered_legacy_l3,
            preloaded_texts=preloaded_shard_texts,
        )
        if legacy_reason is not None:
            if agents_created_by_init:
                try:
                    agents_target.unlink(missing_ok=True)
                except OSError:
                    pass
            print(_format_legacy_v2_error(legacy_reason), file=sys.stderr)
            return 2

    harvested_shards: Dict[str, HarvestedShardState] = {}
    if not args.init:
        harvested_shards, all_rows = harvest_existing_shards(
            root_path,
            shard_paths=discovered_shards,
            preloaded_texts=preloaded_shard_texts,
        )
        merge_harvested_rows_and_hydrate_symbols(records, all_rows, workspace_sig_map, advisories)
        merge_harvested_adr_rows(adr_records, harvested_shards)
        porcelain_state = _query_git_porcelain_status(root_path)
        if porcelain_state is not None:
            indexed_untracked = _collect_untracked_indexed_paths(records, adr_records, porcelain_state[1])
            if indexed_untracked:
                advisories.append(_format_untracked_indexed_advisory(indexed_untracked))

    why_writes, why_bytes_by_rel = sync_why_sidecars(
        root_path,
        discovered_why_sidecars,
        records,
        workspace_sig_map,
    )

    outputs = build_documents(
        root=root_path,
        records=records,
        adr_records=adr_records,
        quarantine_log=quarantine_log,
        runtimes=runtimes,
        harvested_shards=harvested_shards,
        workspace_sig_map=workspace_sig_map,
        root_len=args.root_len,
        force_single=args.single,
        compact_mode=args.compact,
        advisories=advisories,
        cfg=cfg,
        why_sidecars_by_rel=why_bytes_by_rel,
    )

    local_outputs: Dict[Path, str] = {}
    local_why_writes: Dict[Path, str] = {}
    local_records: List[FileRecord] = []
    if not args.init and not args.public_only and local_cfg is not None and local_disc is not None:
        loc_code, loc_err, local_outputs, local_why_writes, local_records = _compile_local_overlay_pass(
            root=root_path,
            local_cfg=local_cfg,
            local_disc=local_disc,
            active_cfg=cfg,
            max_size_bytes=max_size_bytes,
            sidecar_leaf_len=sidecar_leaf_len,
            adr_hash_len=adr_hash_len,
            root_len=args.root_len,
            runtimes=runtimes,
            public_sig_map=workspace_sig_map,
            class_a_extractors=class_a_extractors,
            force_single=args.single,
            compact_mode=args.compact,
            preserve_harvested=True,
            advisories=advisories,
            check_git_isolation=True,
            verified_guard_paths=verified_local_guard,
        )
        if loc_code != 0:
            if loc_err:
                print(loc_err, file=sys.stderr)
            return loc_code

    for adv in dict.fromkeys(advisories):
        print(adv, file=sys.stderr)

    if not args.dry_run:
        if enforce_legacy_guard:
            # Why: Defer writing *.skim.txt stubs until after _detect_legacy_v2_artifacts() so --migrate-v3 collision checks stay clean.
            _flush_pending_skim_stubs(root_path, records)
        commit_outputs = {**why_writes, **outputs}
        atomic_commit_outputs(
            root_path,
            commit_outputs,
            clean_stale_shards=True,
            known_existing_shards=discovered_shards,
        )
        if local_disc is not None and local_outputs:
            _flush_pending_skim_stubs(root_path, local_records)
            atomic_commit_outputs(
                root_path,
                {**local_why_writes, **local_outputs},
                clean_stale_shards=True,
                known_existing_shards=local_disc.local_shards,
            )

    root_doc = outputs.get(root_path / "TOKENME.txt", "")
    m_sr = STATE_ROOT_PATTERN.search(root_doc)
    sr_str = m_sr.group(2) if m_sr else "UNKNOWN"
    local_suffix = ""
    if local_outputs:
        local_root_doc = local_outputs.get(root_path / LOCAL_ROOT_MANIFEST_NAME, "")
        m_lsr = LOCAL_STATE_ROOT_PATTERN.search(local_root_doc)
        lsr_str = m_lsr.group(2) if m_lsr else "UNKNOWN"
        local_suffix = f" | LOCAL_STATE_ROOT: {lsr_str}"
    print(
        f"[OK] {cli_cmd} v{VERSION} (Spec v{SPEC_VERSION}) synced {len(records)} files across "
        f"{len(outputs)} shard(s) | STATE_ROOT: {sr_str}{local_suffix}"
    )
    return 0


def cli_entry() -> None:
    """PEP 621 console_scripts entrypoint preserving POSIX exit codes 0, 1, and 2."""
    raise SystemExit(main())


if __name__ == "__main__":
    cli_entry()

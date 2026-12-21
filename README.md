# TOKENME.txt

[![CI & Merkle Verification](https://github.com/endean-eng/tokenme/actions/workflows/ci.yml/badge.svg)](https://github.com/endean-eng/tokenme/actions/workflows/ci.yml)
[![Latest Release](https://img.shields.io/github/v/release/endean-eng/tokenme)](https://github.com/endean-eng/tokenme/releases/latest)
[![Python 3.9+ | Zero Dependencies](https://img.shields.io/badge/python-3.9%2B%20%7C%20stdlib%20only-blue)](./pyproject.toml)
[![License: MIT / CC-BY 4.0](https://img.shields.io/badge/license-MIT%20%2F%20CC--BY%204.0-green)](./LICENSE)
[![DOI](https://zenodo.org/badge/1450308700.svg)](https://doi.org/10.5281/zenodo.24117917)

**Declarative repository maps, `[L1-Ln]` symbol coordinates, and Merkle-verified context for coding agents.**

When an AI coding agent enters a cold repository, teams usually pay one of two taxes: **blind `grep` discovery** (burning 60%+ of cold-start context tokens hunting for files and reinventing existing helpers) or **rulebook stuffing** (dumping directory trees and function catalogs into `AGENTS.md` or `CLAUDE.md`, diluting behavioral rules past the recommended 60-to-150-line ceiling).

**`TOKENME.txt`** separates live codebase topology from human onboarding (`README.md`) and behavioral rules (`AGENTS.md`). Maintained by **`tokenme`** (`tokenme_sync.py` / `tokenme-sync.py`)—a zero-dependency Python standard-library CLI installable globally via `uv` / `pipx` / `pip` or runnable as a standalone single-file script—it gives every agent session exact file roles, directed coupling edges, and 1-based `[L1-Ln]` line spans on Turn 1.

---

## 1. The Repository Context Triad

![The Repository Context Triad](docs/assets/TOKENME_triad.png)

| Artifact | Primary Consumer | Core Question Answered | Maintenance & Bounds |
| :--- | :--- | :--- | :--- |
| **`README.md`** | Human Developers | *"Why does this project exist and how do I install, audit, and use it?"* | Manual narrative prose & quickstart guides |
| **`AGENTS.md`** *(or `CLAUDE.md`)* | Agent Orchestrator | *"How must I behave, test, lint, and respect mutation boundaries?"* | Curated imperative rules (**60–150 lines**; zero dormant `<!--` comments) |
| **`TOKENME.txt`** | LLM Context Window | *"What exists right now, how do modules couple, and at what `[L1-Ln]` lines do symbols live?"* | Automated & Merkle-verified via `tokenme` / `python tokenme-sync.py` ($\le 1,500\text{ tok}$ sharded root; $\le 3,000\text{ tok}$ monolith) |

> [!TIP]
> **Why `.txt` instead of `.md`?** Static site generators (MkDocs, Docusaurus, Astro, Eleventy) and prose linters (`markdownlint`, `vale`) glob `**/*.md`, while IDE formatters like Prettier reflow `.md` tables on save. Using `.txt` (`ADR-002`) keeps machine coordinate tables immune to doc-bundler collisions and formatter drift. *(For syntax highlighting in VS Code, add `"files.associations": { "TOKENME*.txt": "markdown" }` to `.vscode/settings.json`.)*

```mermaid
flowchart TB
    subgraph Control["Repository Context Triad & Optional Control Plane"]
        direction LR
        Agents["AGENTS.md (Imperative Rules)"]
        Config[".tokenme/config.json + .tokenme/plugins/ (Optional v2)"]
        Source["Source Tree, ADRs & Opaque Assets"]
    end
    subgraph Engine["Zero-Dependency CLI & Verification Pipeline (tokenme / tokenme_sync.py v3.3.0)"]
        direction LR
        Sync["--init / --init-local / --init-config / --init-why / --init-skim / --sync / --compact"]
        Triage["--triage / --ack / --trust-plugins"]
        Check["--check / --check --staged / --public-only / --version"]
    end
    Control ~~~ Engine
    Source --> Sync
    Config -.->|"Validated Tier A/B + Delta_cfg + C_plug"| Sync
    Agents -->|"Coupled Merkle Preimage"| Sync
    Sync --> Manifests["TOKENME.txt + Child/Decisions Shards + *.skim.txt & *.why.txt Sidecars"]
    Manifests --> Triage
    Manifests --> Check
```

---

## 2. What `TOKENME.txt` Looks Like

`TOKENME.txt` combines a Merkle integrity header, a 3-line system purpose block, hash-locked `<File::Anchor>` topology edges, a decision-record ledger, and a 5-column symbol coordinate table:

```markdown
# TOKENME_VERSION: 3.0
# STATE_ROOT: 3ff2a096
# ADR_COUNT: 24

# === [PURPOSE] ===
SYSTEM: Deterministic epistemic state compiler, triage dispatcher, and Merkle verifier for multi-agent repos.
BOUNDARY: Source tree, docs/decisions ADRs, and AGENTS.md -> Verified TOKENME*.txt manifests and *.skim/*.why sidecars.
RUNTIME: Python >= 3.9 (Standard Library Only) [#sig:4b91e2]

# === [TOPOLOGY] ===
tokenme_sync.py::scan_repository -> tokenme_sync.py::build_documents : Feeds AST/polyglot FileRecords into shard compiler [#sig:4bdf96]
AGENTS.md::* -> tokenme_sync.py::compute_merkle_state_root_from_text : Couples imperative governance bytes into STATE_ROOT [#sig:462c7a]

# === [ADRS] ===
# DECISIONS_SHARD: ./TOKENME.decisions.txt (total=24, active=24)

# === [FILES] ===
| Path & Span | Archetype & Budget | Hash (`content:struct`) | Deterministic AST / Structural Signature | Declarative Role & Invariants |
| :--- | :--- | :--- | :--- | :--- |
| `AGENTS.md` `[L1-L66]` | `GOVERNANCE` (<=78 B) | `003cf908:6b8110` | `secs=1. Context Triad, 2. Epistemic State...` | Imperative rules, [ADRS] routing, *.skim/*.why gates, read-only .tokenme/. |
| `docs/assets/TOKENME_triad.png` `[INLINE_ASSET]` | `OPAQUE_ASSET` (<=88 B) | `5a6a4a1b:d92781` | `RASTER_IMAGE (2238x1157px) ; meta=NONE` | Architectural diagram contrasting README.md, AGENTS.md, and TOKENME.txt. |
| `tokenme_sync.py` `[L1-L9900]` | `ORCHESTRATOR` (<=490 B) | `b29f501a:6ed4b6` | `classes=FileRecord... ; defs=main/1...` | Canonical v3.3.0 state compiler, local overlay (`TOKENME.local.txt` / `# LOCAL_STATE_ROOT`), scoped `.tokenme/plugins/` loader, `*.skim.txt`/`*.why.txt` sidecars, and Merkle verifier. |
```

---

## 3. 60-Second Quickstart

### Step 1: Install `tokenme` Globally (or Drop the Standalone Script)

**Option A — Global CLI or Zero-Install (`uv` / `pipx` / `pip`, Recommended across multiple repos):**
```bash
# Editable install from a local clone (live updates across all repos on PATH):
uv tool install --editable .
# Or via pipx / offline pip:
pipx install --editable .
python -m pip install --no-build-isolation --editable .

# Or run zero-install in any repository or CI job:
uvx --from git+https://github.com/endean-eng/tokenme tokenme --check
```
Installing places `tokenme` and `tokenme-sync` on `PATH` (and enables `python -m tokenme`).

**Option B — Standalone Single-File Release Asset (Air-Gapped / Zero Packaging):**
```bash
curl -sSLO https://github.com/endean-eng/tokenme/releases/latest/download/tokenme-sync.py
```

### Step 2: Scaffold Initial Coordinates (`--init`)
```bash
tokenme --init
# (Or `python -m tokenme --init` / `python tokenme-sync.py --init`)
```
This scans your repository, extracts `[L1-Ln]` symbol spans and hashes, creates `TOKENME.txt` with temporary `[BOOTSTRAP_REQUIRED]` prompts, and scaffolds a lean `AGENTS.md` if one does not yet exist—producing identical `# STATE_ROOT` digests across every CLI invocation surface.

### Step 3: Hydrate Role Summaries Once With Your Coding Agent
Paste this prompt into Claude Code, Cursor, Roo Code, Cline, Windsurf, or Aider:

```text
Run `tokenme --triage` (or `python tokenme-sync.py --triage`), inspect the flagged files, and replace every `[BOOTSTRAP_REQUIRED]` placeholder in `TOKENME*.txt` with concise, factual role summaries and `[TOPOLOGY]` edges. Then run `tokenme --sync` and `tokenme --check`.
```
Once populated, `--sync` self-consumes the bootstrap comments (`0` permanent prompt tax), stamps `[#sig:xxxxxx]` structural locks, and seals `# STATE_ROOT`.

### Everyday CLI Reference

*(All commands work identically via `tokenme`, `tokenme-sync`, `python -m tokenme`, or `python tokenme-sync.py`.)*

| Command | Purpose | Typical Caller |
| :--- | :--- | :--- |
| `tokenme --init` | Cold-start scaffold (`TOKENME.txt` + default `AGENTS.md`) | Human (Day 1) |
| `tokenme --init-local` | Scaffold untracked `.tokenme/config.local.json` (`config_version: 2`) & gitignored `TOKENME.local.txt` via `<git-common-dir>/info/exclude` (supports `--topology`, `--purpose`, `--gitignore`) | Human |
| `tokenme --init-config` | Write canonical `config_version: 2` JSONC template directly to `.tokenme/config.json` (UTF-8 without BOM, LF endings) | Maintainer |
| `tokenme --init-why <file>` | Scaffold co-located `<file>.why.txt` pre-mutation causal rationale sidecar stub(s) | Human / Agent |
| `tokenme --init-skim <target>` | Scaffold `<asset>.skim.txt` or multi-stage `<asset>.<part>.skim.txt` opaque asset sidecar stub(s) | Human / Agent |
| `tokenme --triage` | Zero-token maintenance work queue (`CLEAN` vs. `DIRTY` / `ADVISORIES`) | Agent / Pre-Commit |
| `tokenme --sync` | Refresh `[L1-Ln]` spans, scrape `[ADRS]` blast-radius headers, flag `[SIG_DRIFT]`/`[ADR_DRIFT]`, & re-stamp `STATE_ROOT` | Agent / Git Hook |
| `tokenme --ack <file>` | Acknowledge internal code, Tier-2 ADR, or `*.why.txt` anchor edits (`HUMAN_LOCKED` rows require interactive TTY CSPRNG confirmation) | Agent / Human |
| `tokenme --check` | Read-only `< 2.0 ms` Merkle `STATE_ROOT`, `# LOCAL_STATE_ROOT` (when present), `[ADRS]` coordinate gate, shard, & lock verification (`Exit 1`/`2`; pass `--public-only` to skip local overlay) | CI Pipeline |
| `tokenme --check --staged` | Pre-commit Git index vs. `TOKENME` manifest & working-tree parity gate (`Exit 1`/`2` on split/drift) | Pre-Commit Hook |
| `tokenme --sync --compact` | Coalesce shrunk subdirectory shards ($\le 35\%$) and `TOKENME.decisions.txt` ($\le 65\%$ merge floor) into parent | Maintainer |
| `tokenme --migrate-v3` | Atomically upgrade legacy v2.x manifests, `*.l3.txt` sidecars, `AGENTS.md`, and `.tokenme/config.json` (`v1 -> v2`) to `TOKENME` v3.0 | Maintainer |
| `tokenme --dump-config` | Print canonical `config_version: 2` JSONC catalog for optional `.tokenme/config.json` overrides | Maintainer |
| `tokenme --version` | Print CLI (`3.3.0`) and `TOKENME` specification (`v3.0`) version string (`-V` / `--version`) | Human / CI |
| `tokenme --trust-plugins` | Inspect declared `.tokenme/plugins/*.py` SHA-256 digests and stamp untracked `git config --local` trust via TTY CSPRNG challenge | Human Only |
| `tokenme --untrust-plugins` | Revoke local `git config --local` plugin execution trust keys | Human / Maintainer |
| `tokenme ... --allow-plugins` | Per-invocation opt-in authorizing declared `.tokenme/plugins/*.py` execution in headless CI or non-Git archives | CI Pipeline |
| `tokenme --override-budget <target>` | Stamp human-only `[#ovrd:xxxxxx]` lock via interactive TTY + 4-char CSPRNG challenge | Human Only |

### Optional Per-Repository Configuration (`.tokenme/config.json`) & Scoped Plugins (`.tokenme/plugins/`)

Repositories work out of the box with zero configuration. When you need custom sharding thresholds, cold-payload binary caps, additive ignore globs, domain-specific extension archetypes, or opt-in repository hooks (`ADR-024`), materialize a UTF-8 No-BOM `.tokenme/config.json` template via `tokenme --init-config` (or inspect the annotated `config_version: 2` JSONC reference catalog on stdout with `tokenme --dump-config`) and commit a sparse `.tokenme/config.json` file:

```jsonc
{
  "config_version": 2,
  "sharding": { "hop0_split_tokens": 2000 }, // default: 1500
  "discovery": {
    "cold_flat_pdf_max_pages": 5,
    "extra_ignore_dirs": ["scratch"]
  },
  "archetypes": {
    "extension_map": { ".schema.json": "DATA_SCHEMA", ".qmd": "SPEC_DOC" },
    "state_tiers": { "ROOT_ROUTER": { "topology_max_edges": 8 } }
  },
  "plugins": {
    "plugin_timeout_sec": 15, // valid: 1..120 (Class B subprocess timeout)
    "symbol_extractors": { ".gcode": ".tokenme/plugins/gcode_lexer.py" },
    "sidecar_hydrators": { ".step": ".tokenme/plugins/step_skim.py" }
  }
}
```

`.tokenme/` is human-governed (read-only for coding agents), excluded from `# === [FILES] ===` tables, verified as Git-tracked during `--check` (`Exit 1` if `.tokenme/config.json` or any declared `.tokenme/plugins/*.py` script is untracked or gitignored), and cryptographically bound into root `# STATE_ROOT` via its canonical non-default override delta ($\Delta_{\mathrm{cfg}}$) and sorted 64-hex plugin digests ($C_{\mathrm{plug}}$).

Declared `.tokenme/plugins/*.py` scripts obey a zero-import stdlib contract (`PLUGIN_API_VERSION = 1`) and never execute automatically on untrusted clones:
* **Class A (`symbol_extractors` — `extract_symbols(rel_path, text) -> dict`):** Pure-Python deterministic lexers (for non-`.py` text/HDL/G-code formats) running in-process via `importlib.util` after SHA-256 trust verification (`tokenme --trust-plugins` on interactive workstations or `--allow-plugins` in CI; `Exit 2: [UNTRUSTED_PLUGIN_REQUIRED]` if untrusted).
* **Class B (`sidecar_hydrators` — `hydrate_sidecar(rel_path, asset_path, asset_meta) -> dict`):** Pre-hydrates `[COLD_PAYLOAD]` `*.skim.txt` sidecars (and routes custom CAD/binary extensions like `.step` or `.dxf` into `[COLD_PAYLOAD]`) inside a timeout-bounded child Python subprocess during `--init` / `--sync`, falling back cleanly to `UNHYDRATED_STUB` on timeout or missing workstation tools. Repositories declaring **Class B plugins only** pass bare `tokenme --check` (`Exit 0`) in minimal CI containers without `--allow-plugins` or heavy CAD binaries installed.

---

## 4. Dependencies, Supply-Chain Security & 5-Minute Auditability

`tokenme-sync.py` is designed to be dropped into commercial, air-gapped, or security-sensitive repositories and audited end-to-end in minutes:

* **Zero Third-Party Dependencies (`0` Packages):** Uses **exclusively the Python $\ge 3.9$ standard library** (`ast`, `argparse`, `csv`, `hashlib`, `importlib.util`, `json`, `os`, `pathlib`, `re`, `secrets`, `struct`, `subprocess`, `sys`, `tempfile`, `xml.etree.ElementTree`). No `pip install`, no `node_modules`, no `tiktoken` Rust wheels, and zero transitive supply-chain attack surface.
* **100% Offline & Zero Telemetry:** Opens **zero network sockets**, makes zero API calls, spawns zero background daemons, and creates zero hidden SQLite or vector cache directories.
* **Subprocess & Filesystem Boundaries:**
  * By default (`plugins` empty), the only external subprocesses ever invoked are root-guarded, read-only `git ls-files` / `git check-ignore` / `git status` / `git log` / `git diff --numstat` / `git config --local` queries during Git-backed discovery, `--triage`, `--check --staged`, and `.tokenme/` tracking verification (with hard `5s`/`10s` timeouts and pure-Python worktree/`.gitignore` fallback; zero-config `--check` spawns zero subprocesses). Opt-in `.tokenme/plugins/*.py` hooks never import or execute unless explicitly approved via interactive TTY `tokenme --trust-plugins` (untracked `git config --local` SHA-256 match) or `--allow-plugins`.
  * Symlinks, binary null-byte files, invalid UTF-8, files $> 1\text{ MiB}$, and Python syntax errors fail closed into `# === [QUARANTINE] ===` without crashing traversal.
  * Manifest writes stage to process-isolated temporary files (`tempfile.mkstemp` + `os.fsync`) and commit via atomic `os.replace()`.
* **Least-Privilege CI & Local Self-Verification:** Repository workflows run under `permissions: contents: read`. Verify the implementation and the repository's own Merkle state locally in under 3 seconds:
  ```bash
  python -m unittest discover -v
  python -m tokenme --check
  ```

---

## 5. Key Mechanics Under the Hood

* **Dual-Hash Zero-Touch Auto-Ack (`content_8hex:struct_6hex`):** Pairs an LF-normalized SHA-256 content digest with an AST / string-safe comment-stripped structural digest. Adding docstrings, JSDoc, or inline comments updates line spans and auto-seals on `--sync` without burning LLM tokens; changing executable structure prepends a stateless `[SIG_DRIFT: s0->s1]` lock until reviewed or `--ack`'d.
* **Polyglot Manifest Registry:** Native stdlib extraction for Python `ast` (`Class.method`, arities, `@bound` ADR tags), Markdown headings (`[Section]`), JSON/JSONC keys, CSV `@RowID` records, and `GOVERNANCE` files—plus persistent `syms=[...]` / `keys=[...]` Column 4 declarations for JS/TS, Apps Script, Go, Rust, C/C++, and PowerShell.
* **Non-Blocking Byte Budgets & Unforgeable `[#ovrd]` Locks:** Archetype-calibrated byte budgets emit out-of-band `stderr` advisories (`[WARN: BUDGET_OVERAGE]`) rather than failing `--check` or polluting manifests. Complex entries can be exempted by a human via TTY-gated `--override-budget`, stamping `SHA256("TOKENME_OVRD_V1:" + Norm(S))[:6]`.
* **Hop-Distance Sharding & Multi-Stage `*.skim.txt` Sidecars (`ADR-022`):** Large subdirectories automatically spawn `<subdir>/TOKENME.<slug>.txt` domain shards (`MONOLITHIC_MANIFEST` / `ROOT_ROUTER` / `DOMAIN_SHARD`) with hysteresis retention against thrashing. Small visuals summarize inline (`[INLINE_ASSET]`), while heavy PDFs and schematics (`[COLD_PAYLOAD]`) pair with co-located `<asset>.skim.txt` and optional `<asset>.<part>.skim.txt` sub-sidecars whose canonical bytes roll up cryptographically into `# === [FILES] ===` and `# STATE_ROOT`. Existing v2.x repositories upgrade atomically via `tokenme --migrate-v3`.
* **Opt-In `*.why.txt` Causal Write-Gate Sidecars, `HUMAN_LOCKED` TTY Gates & `.svg` Geometry Hashing (`ADR-023`):** While hand-maintained source code keeps rationale in inline comments (**Comment-First Precedence**), comment-hostile and tool-regenerated artifacts (`.json`, `.csv`, `.tsv`, `.svg`, `.step`, binaries) can pair with an opt-in `<filename>.<ext>.why.txt` 4-column table (`INVARIANT`, `TOMBSTONE`, `TRANSIENT`) locking sub-file anchors (`[#sig:6hex]`) and cross-file upstream watches (`Check: <path>::<anchor>` `[#check_sig:6hex]`). `--sync` badges parent rows with `[+why]` (excluded from Column 5 byte budgets and `[#ovrd]` locks) and folds canonical `*.why.txt` bytes conditionally into the owning shard's `# STATE_ROOT`; `HUMAN_LOCKED` rows block headless `--ack` behind an interactive `CONIN$` / `/dev/tty` 4-character CSPRNG challenge, while stdlib `xml.etree.ElementTree` `.svg` geometry normalization ignores Inkscape/Sodipodi/RDF metadata saves.
* **Declarative `.tokenme/config.json` Control Plane (`ADR-019`, `ADR-022`):** Optional stdlib double-quote JSONC configuration (`config_version: 2`) tunes Tier A/B sharding curves, `cold_*` binary demotion limits, additive ignores, and longest-suffix `extension_map` routing (intercepting `TOKENME*.txt` and exact compound-suffix `*.skim.txt` / `*.why.txt` sidecars prior to lookup) with fail-closed `Exit 2` deadband/legacy checks and semantic-delta ($\Delta_{\mathrm{cfg}}$) `# STATE_ROOT` binding.
* **Scoped `.tokenme/plugins/` Hooks, Untrusted-Clone Guards & Bare-CI Asymmetry (`ADR-024`):** Optional symlink-free `.tokenme/plugins/*.py` hooks (`PLUGIN_API_VERSION = 1`) support Class A `symbol_extractors` (in-process `importlib.util` lexers with `sys.dont_write_bytecode` isolation) and Class B `sidecar_hydrators` (timeout-bounded `PYTHONSAFEPATH=1` child subprocesses pre-hydrating `[COLD_PAYLOAD]` `*.skim.txt` sidecars with `UNHYDRATED_STUB` fallback). Canonical 64-hex LF SHA-256 plugin digests ($C_{\mathrm{plug}}$) fold into root `# STATE_ROOT`, while code execution requires untracked `git config --local` TTY CSPRNG approval (`--trust-plugins`) or `--allow-plugins`—with Class-B-only repositories passing bare `tokenme --check` at zero plugin execution cost.
* **Hybrid `# === [ADRS] ===` Blast-Radius Indexing & `TOKENME.decisions.txt` Sharding (`ADR-020`):** Separates decision routing coordinates (`touchpoints`) and directed lineage (`Ext:`, `Pres:`, `Sup:`, `SupBy:`) from normative rule prose via Tier-1 multi-dialect stdlib header scraping (`* **Touchpoints:**`, YAML frontmatter, Nygard `## Status`) and Tier-2 hash-locked fallback, backed by touchpoint-stripped full-text hashing ($B_{\mathrm{strip}}$), `Exit 1` lexical anti-prose coordinate checks, inactive compaction, and hysteresis-gated `TOKENME.decisions.txt` ejection ($> 20$ ADRs).
* **Dual-Surface PEP 621 Packaging & Invocation-Invariant `STATE_ROOT` (`ADR-021`):** Ships a zero-dependency `pyproject.toml` (`setuptools>=61.0`) exposing `tokenme`, `tokenme-sync`, `python -m tokenme`, and a `PYTHONSAFEPATH=1`-safe `tokenme-sync.py` wrapper around canonical root `tokenme_sync.py` (staying `INLINE_IN_ROOT`), pruning `*.egg-info`/`*.whl`/`*.egg` artifacts and adapting ephemeral terminal hints while keeping persisted disk templates 100% `sys.argv[0]`-invariant.
* **Gitignored Local Overlay Manifest (`TOKENME.local.txt` & `# LOCAL_STATE_ROOT`, `ADR-025`):** Optional untracked `.tokenme/config.local.json` (`config_version: 2`) selects private/gitignored paths and `*IDR*.md` decision records into `TOKENME.local*.txt` shards verified by a decoupled `# LOCAL_STATE_ROOT` digest (excluding `AGENTS.md` and public `STATE_ROOT`). `tokenme --init-local` wires `/.tokenme/config.local.json` and `TOKENME.local*.txt` into `<git-common-dir>/info/exclude` by default (or existing `.gitignore` with `--gitignore`) without perturbing public `# STATE_ROOT`. Batched `git check-ignore` / `git ls-files` checks (`PRIVATE_PATH_NOT_GITIGNORED`) and `--check --staged` (`STAGED_LOCAL_OVERLAY_ARTIFACT`) fail closed (`Exit 2`) on any unignored, tracked, or force-staged local artifact or sidecar, while local `[TOPOLOGY]` edges validate one-way against $S_{\mathrm{pub}} \cup S_{\mathrm{loc}}$ (`--public-only` bypasses the local tree).

---

## 6. How `TOKENME.txt` Compares

| Dimension | Stuffed `AGENTS.md` / `CLAUDE.md` | `llms.txt` | Dynamic Repo-Map (e.g., Aider) | Vector RAG | **`TOKENME.txt` + `tokenme-sync.py`** |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Target Scope** | Behavioral rules (misused for state) | Public documentation websites | Ephemeral per-turn AST prompt | Large unstructured corpora | **Active repo topology, invariants & `[L1-Ln]` spans** |
| **Extra Dependencies** | None | None | Tree-sitter / graph libs | Embedding API + Vector DB | **None (Python 3.9+ stdlib only)** |
| **Architectural Intent & Edges** | Manual prose (drifts fast) | Static links | Symbols only (no *why* or invariants) | Chunked (loses global invariants) | **Hash-locked `[PURPOSE]`, `[TOPOLOGY]` & `[ADRS]`** |
| **Drift Detection in CI** | None | None | Rebuilt at runtime | Background re-indexing | **`< 2.0 ms` Merkle `--check` (`Exit 2` on drift)** |
| **Harness Portability** | Universal | Web crawlers | Tool-specific | MCP / plugin required | **Plain `.txt` — works in every agent & CLI** |

---

## 7. Specification, White Papers & Architecture Decisions

Deep-dive derivations, enterprise shared-drive schemas, and the complete Merkle-verified decision history live under [`docs/`](./docs):

| Document | Contents |
| :--- | :--- |
| **[`TOKENME v2.2 Specification`](docs/papers/TOKENME_v2_2_Specification.md)** | Normative v2.2 manifest grammar, 9-archetype byte equations, hop-distance sharding math, **Profile B** opportunistic write-back config, and **`SYMBOL_EXTRACTORS`** contributor interface. |
| **[`Complexity & Token Economics`](docs/papers/Complexity_and_Economics.md)** | Formal retrieval bounds, cumulative $\mathcal{O}(S^2)$ multi-turn billing analysis, and mipmap routing economics. |
| **[`Enterprise Epistemics White Paper`](docs/papers/Enterprise_Epistemics_v2_0_Whitepaper.md)** | Extending `TOKENME` beyond Git into shared SMB/NTFS engineering drives via `/.tokenme/index.jsonl` and Levels 1–3 compliance. |
| **[`Contributing Language Extractors`](docs/CONTRIBUTING_EXTRACTORS.md)** | Step-by-step stdlib lexer guide, `NativeExtractionResult` contract, and `unittest` template for adding non-Python `SYMBOL_EXTRACTORS` plugins. |
| **[`Architecture Decision Records (ADR-001..025)`](docs/decisions/)** | Chronological, leaf-hashed engineering rationale and rejected-alternative postmortems governing every rule in `TOKENME` v2.0–v3.0 (`v3.3.0` CLI). |

---

## 8. FAQ

### How do I reduce coding-agent cold-start token costs without setting up Vector RAG?
Drop `tokenme-sync.py` into your repo root, run `--init`, and add a 1-line rule in `AGENTS.md` / `CLAUDE.md` instructing agents to read `./TOKENME.txt` before running broad `grep` or full-file reads. Agents jump straight to exact `[Lstart-Lend]` line slices in 1–2 tool calls instead of scanning the tree blind.

### What should I do when `AGENTS.md`, `CLAUDE.md`, or `.cursorrules` exceeds 150 lines?
Keep only imperative behavioral rules (build/test commands, style boundaries, forbidden anti-patterns) in `AGENTS.md`, and move directory maps, module responsibilities, decision links, and symbol indexes into `TOKENME.txt`.

### Does `TOKENME.txt` work on TypeScript, Go, Rust, PowerShell, or mixed-language repos?
Yes. Non-Python source files automatically get string-literal-safe comment-stripped structural hashes (`content:struct`), line spans, and persistent `syms=[...]` / `keys=[...]` symbol declarations in Column 4, while Markdown, JSON/JSONC, CSV, PDFs, SVGs, and PNGs are indexed natively out of the box.

---

## 9. Governance, Contributing & License

* **Open Specification & RFC Process:** `TOKENME.txt` is a vendor-neutral open convention. Proposals for specification refinements or new stdlib [`SYMBOL_EXTRACTORS` language plugins](docs/CONTRIBUTING_EXTRACTORS.md) start as RFCs in **[GitHub Discussions](https://github.com/endean-eng/tokenme/discussions)** before ratification into `docs/decisions/ADR-*.md`. Bug reports are welcome in **[Issues](https://github.com/endean-eng/tokenme/issues)**.
* **Dual License (`MIT` / `CC-BY 4.0`):**
  * **Executable Code, Packaging, Tests & Templates (`pyproject.toml`, `tokenme_sync.py`, `tokenme/`, `tokenme-sync.py`, `tests/`):** Licensed under the **[MIT License](./LICENSE)**.
  * **Specification Prose & White Papers (`README.md`, `docs/**`):** Licensed under **[Creative Commons Attribution 4.0 International (CC-BY 4.0)](https://creativecommons.org/licenses/by/4.0/)**.
* **Citation:** If referencing the `TOKENME.txt` convention or Repository Context Triad in research or technical publications, see [`CITATION.cff`](./CITATION.cff) (`DOI: 10.5281/zenodo.24117917`).
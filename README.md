# TOKENME.txt

[![CI & Merkle Verification](https://github.com/endean-eng/tokenme/actions/workflows/ci.yml/badge.svg)](https://github.com/endean-eng/tokenme/actions/workflows/ci.yml)
[![Latest Release](https://img.shields.io/github/v/release/endean-eng/tokenme)](https://github.com/endean-eng/tokenme/releases/latest)
[![Python 3.9+ | Zero Dependencies](https://img.shields.io/badge/python-3.9%2B%20%7C%20stdlib%20only-blue)](./pyproject.toml)
[![License: MIT / CC-BY 4.0](https://img.shields.io/badge/license-MIT%20%2F%20CC--BY%204.0-green)](./LICENSE)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24117591.svg)](https://doi.org/10.5281/zenodo.24117591)

**Declarative repository maps, `[L1-Ln]` symbol coordinates, and Merkle-verified context for coding agents (`TOKENME` Specification `v3.0` / `tokenme` CLI `v3.3.0`).**

`TOKENME.txt` decouples live codebase topology from human onboarding (`README.md`) and imperative agent rules (`AGENTS.md` / `CLAUDE.md`). Compiled and verified by the packaged **`tokenme`** CLI (`Python >= 3.9` standard library only, zero runtime dependencies, `setuptools>=64.0` build backend), it gives every cold-start coding agent exact file roles, directed coupling edges, decision blast-radius coordinates, and 1-based `[L1-Ln]` line spans on Turn 1, sealed by a deterministic `# STATE_ROOT` Merkle digest. For air-gapped or zero-packaging environments, the same engine also ships as a standalone single-file `tokenme-sync.py` release asset.

---

## 1. Why `TOKENME.txt`: The Repository Context Triad

When a coding agent enters an unfamiliar repository without a bounded state map, teams run into two predictable failure modes:

* **Blind `grep` discovery:** Agents scan directory trees and read full source files iteratively before locating target symbols, burning context tokens across multi-hop discovery and occasionally re-implementing existing helpers.
* **Rulebook stuffing:** Teams append directory trees, symbol tables, and file summaries into `AGENTS.md` or `CLAUDE.md`, pushing behavioral instructions past the `60-150` line ceiling where rule adherence degrades.

The Repository Context Triad assigns each epistemic modality to a dedicated root file with explicit structural bounds:

![The Repository Context Triad](docs/assets/TOKENME_triad.png)

| Artifact | Consumer | Core Question | Bounds & Maintenance |
| :--- | :--- | :--- | :--- |
| `README.md` | Human Developers | Why does this project exist and how do I install it? | Manual narrative prose and quickstart guides |
| `AGENTS.md` (`CLAUDE.md`) | Agent Orchestrator | How must I behave, test, and obey mutation gates? | Curated rules (`60-150 lines`; zero `<!--`) |
| `TOKENME.txt` | LLM Context Window | What exists, how do modules couple, and where are spans? | `tokenme` CLI (`<= 1,500 tok` root; `<= 3,000 tok` mono) |

> [!TIP]
> **Why `.txt` instead of `.md`?** Static site generators (MkDocs, Docusaurus, Astro, Eleventy) and prose linters (`markdownlint`, `vale`, `cspell`) glob `**/*.md`, while IDE formatters such as Prettier reflow `.md` pipe tables on save and invalidate Merkle `# STATE_ROOT` hashes. Using `.txt` (`ADR-002`) keeps machine coordinate tables isolated from doc bundlers and formatter drift. For syntax highlighting in VS Code, add `"files.associations": { "TOKENME*.txt": "markdown" }` to `.vscode/settings.json`.

---

## 2. System Architecture & Live `v3.0` Manifests

The `tokenme` compiler separates repository inputs, optional human-governed `.tokenme/` controls, deterministic manifest generation, and read-only CI verification into three strict tiers:

```mermaid
%%{init: {
  'theme': 'base',
  'flowchart': {
    'wrappingWidth': 400,
    'nodeSpacing': 35,
    'rankSpacing': 50,
    'curve': 'basis'
  },
  'themeVariables': {
    'background': '#0F172A',
    'primaryColor': '#1E293B',
    'primaryTextColor': '#F8FAFC',
    'primaryBorderColor': '#38BDF8',
    'lineColor': '#38BDF8',
    'secondaryColor': '#0F172A',
    'tertiaryColor': '#1E293B',
    'edgeLabelBackground': '#0F172A',
    'clusterBkg': '#0F172A',
    'clusterBorder': '#38BDF8',
    'titleColor': '#F8FAFC'
  }
}}%%
flowchart TD
    classDef primary fill:#1E293B,stroke:#38BDF8,stroke-width:2px,color:#F8FAFC;
    classDef decision fill:#1E293B,stroke:#F59E0B,stroke-width:2px,color:#F8FAFC;
    classDef reject fill:#1E293B,stroke:#FB923C,stroke-width:2px,stroke-dasharray: 5 3,color:#F8FAFC;
    classDef store fill:#0F172A,stroke:#38BDF8,stroke-width:2px,color:#F8FAFC;

    Start(["Commit, Edit, or Agent Turn-1"]):::primary

    subgraph Inputs["Tier 1: Repository Context & Optional Control Plane"]
        Sources[("Source Tree, ADRs<br/>& Opaque Assets")]:::store
        Agents[("AGENTS.md / CLAUDE.md<br/>(60-150 lines)")]:::store
        Config[(".tokenme/config.json,<br/>config.local.json & plugins/")]:::store
    end

    subgraph Engine["Tier 2: Zero-Dep tokenme CLI (v3.3.0 / Spec v3.0)"]
        Sync["Compile & Seal<br/>--init / --sync / --compact"]:::primary
        Triage["Work Queue & Ack<br/>--triage / --ack / --trust-plugins"]:::primary
    end

    subgraph Artifacts["Tier 3: Merkle-Verified State & Verification Gate"]
        Manifests[("TOKENME.txt, Child Shards,<br/>*.skim.txt & *.why.txt")]:::store
        LocalOut[("TOKENME.local.txt<br/>(# LOCAL_STATE_ROOT)")]:::store
        Gate{"tokenme --check<br/>[--staged] Valid?"}:::decision
    end

    Pass(["Exit 0: Clean STATE_ROOT"]):::primary
    Fail(["Exit 1 / 2: Drift or Policy Halt"]):::reject

    Start --> Sources
    Start --> Agents
    Start --> Config
    Sources --> Sync
    Agents -- "Coupled Preimage" --> Sync
    Config -. "Delta_cfg & C_plug" .-> Sync
    Sync --> Manifests
    Sync -. "Gitignored Overlay" .-> LocalOut
    Manifests --> Triage
    Manifests --> Gate
    LocalOut -. "Unless --public-only" .-> Gate
    Gate -- "Pass" --> Pass
    Gate -- "Drift / Untrusted" --> Fail
```

### Repository Component Map

| Path | Role | Key Invariant |
| :--- | :--- | :--- |
| `tokenme_sync.py` | Reference `v3.3.0` compiler & verifier | Zero-dependency Python `>= 3.9` stdlib (`SPEC_VERSION = "3.0"`) |
| `tokenme/__init__.py`, `__main__.py` | PEP 621 package shims | Re-exports `cli_entry`, `main`, `VERSION`; enables `python -m tokenme` |
| `tokenme-sync.py` | Legacy root wrapper | `PYTHONSAFEPATH=1`-safe shim to co-located `tokenme_sync.main()` |
| `pyproject.toml` | Package & script manifest | `setuptools>=64.0`, `dependencies = []`, exposes `tokenme` & `tokenme-sync` |
| `TOKENME.txt` | Root router manifest (`v3.0`) | `# STATE_ROOT`, `[PURPOSE]`, `[TOPOLOGY]`, `[SHARDS]`, root `[FILES]` |
| `TOKENME.decisions.txt` | Sharded `[ADRS]` ledger | Auto-ejected when `ADR_COUNT > 20`; tracks `ADR-001`..`ADR-025` |
| `docs/TOKENME.docs.txt`, `tests/TOKENME.tests.txt` | Domain shards | Hop-distance child shards rolled into root `# STATE_ROOT` |
| `AGENTS.md` | Imperative agent rules | Single-state rules (`60-150 lines`); coupled into `# STATE_ROOT` |

### What `TOKENME.txt` (`v3.0`) Looks Like

`TOKENME.txt` combines a Merkle integrity header, a 3-line `[PURPOSE]` block, hash-locked `<File::Anchor>` topology edges, a `[SHARDS]` mount table, a `# DECISIONS_SHARD:` pointer, and a 5-column `[FILES]` coordinate table. The excerpt below pairs live root `TOKENME.txt` entries (`v3.0`, `ADR_COUNT: 25`) and the live `docs/assets/TOKENME_triad.png` `[INLINE_ASSET]` entry with two illustrative `[COLD_PAYLOAD]` and `[+why]` rows to show all `v3.0` badge forms in one view:

```markdown
# TOKENME_VERSION: 3.0
# STATE_ROOT: 3309d58f
# ADR_COUNT: 25

# === [PURPOSE] ===
SYSTEM: Canonical TOKENME v3.0 epistemic state specification, ADR blast-radius ledger, and stdlib compiler/triage CLI.
BOUNDARY: Repo AST, docs/decisions ADRs, and opaque assets -> Cryptographically locked TOKENME shards.
RUNTIME: Python >= 3.9 (Standard Library Only) [#sig:0c987c]

# === [TOPOLOGY] ===
tokenme_sync.py::main -> TOKENME.txt::* : Compiles shards, sidecars, and STATE_ROOT [#sig:3e128c]
tokenme_sync.py::run_triage_dispatcher -> TOKENME.txt::* : Emits triage work queue [#sig:10742b]
tokenme_sync.py::run_integrity_check -> AGENTS.md::* : Verifies isolation and STATE_ROOT [#sig:efe943]
tokenme/__main__.py::* -> tokenme_sync.py::cli_entry : Module CLI entrypoint [#sig:d16e78]

# === [SHARDS] ===
| Scope | Shard Mount Path | Trigger Reason | Files | Est. Tokens | Child `STATE_ROOT` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `docs/` | `./docs/TOKENME.docs.txt` | `MONOLITH_EJECT(854t)` | 7 | ~1144t | `ba3c0547` |
| `tests/` | `./tests/TOKENME.tests.txt` | `MONOLITH_EJECT(1577t)` | 15 | ~1906t | `a03dd9e2` |
| `decisions` | `./TOKENME.decisions.txt` | `ADR_COUNT(25>20)` | 25 | ~2011t | `330ed573` |

# === [ADRS] ===
# DECISIONS_SHARD: ./TOKENME.decisions.txt (total=25, active=25)

# === [FILES] ===
| Path & Span | Archetype & Budget | Hash (`content:struct`) | Deterministic AST / Structural Signature | Declarative Role & Invariants |
| :--- | :--- | :--- | :--- | :--- |
| `AGENTS.md` `[L1-L63]` | `GOVERNANCE` (<=78 B) | `4d2d0a68:33ac18` | `secs=1. Context Triad, 2. Epistemic State...` | Imperative rules, Turn-1 TOKENME.local.txt, [ADRS], read-only .tokenme/. |
| `pyproject.toml` `[L1-L52]` | `BUILD_CONFIG` (<=53 B) | `6d9889d8:d34711` | `keys=[build-system, project, tool]` | Zero-dep PEP 621 manifest and CLI entrypoints. |
| `tokenme_sync.py` `[L1-L15029]` | `ORCHESTRATOR` (<=490 B) | `10f0b8a1:6e1ab1` | `classes=StateTierSpec, ArchetypeSpec... ; defs=main/1...` | Canonical v3.3.0 zero-dependency state compiler, local overlay, plugins, sidecars, and Merkle verifier. |
| `docs/assets/TOKENME_triad.png` `[INLINE_ASSET]` | `OPAQUE_ASSET` (<=88 B) | `fafef4e9:9e2435` | `RASTER_IMAGE (2240x1160px) ; meta=NONE` | Context Triad diagram contrasting README.md, AGENTS.md, and TOKENME.txt boundaries. |
| `hardware/chassis.step` `[COLD_PAYLOAD]` | `OPAQUE_ASSET` (<=88 B) | `c7e41b09:a41c90` | `CAD_MODEL (14.2 MB) ; skim=hardware/chassis.step.skim.txt` | Weldment assembly; read adjacent .skim.txt before loading geometry. |
| `config/calibration.json` `[L1-L48]` | `DATA_SCHEMA` (<=70 B) | `91bc30d2:7f21a4` | `keys=[sensor_gain, deadband_ms, crc]` | Field sensor calibration lookup table. [+why] |
```

### Sidecar & Local Overlay Specimens (`v3.0`)

<details>
<summary><strong>Example: 4-Column <code>*.why.txt</code> Causal Write-Gate Sidecar (<code>ADR-023</code>)</strong></summary>

Opt-in `<filename>.<ext>.why.txt` sidecars lock causal rationale on comment-hostile or tool-regenerated artifacts (`.json`, `.csv`, `.tsv`, `.svg`, `.step`, binaries) while hand-maintained code keeps rationale in inline comments (**Comment-First Precedence**). `--sync` stamps `[#sig:<6hex>]` and `[#check_sig:<6hex>]` locks, badges the parent row `[+why]`, and folds canonical bytes into the owning shard's `# STATE_ROOT`.

```markdown
# TOKENME WHY SIDECAR | TARGET: config/calibration.json

| Anchor | Class | Constraint & Causal Rationale | Authority / Clear_Condition |
| :--- | :--- | :--- | :--- |
| `sensor_gain` `[#sig:4c8a12]` | `INVARIANT` | Gain 1.042 offsets bench-calibrated ADC linearity drift; do not round to 1.0. | `HUMAN_LOCKED` (TTY CSPRNG on `--ack`) |
| `deadband_ms` `[#sig:9e03b1]` | `TOMBSTONE` | 15 ms floor prevents relay chatter; 5 ms failed thermal endurance test. | Bench log 2026-11-18 |
| `crc` `[#sig:2d77f0]` | `TRANSIENT` | Legacy CRC-16 kept until firmware v2.4 ships. | `Check: firmware/crc.py::calc_crc` `[#check_sig:81ab0e]` |
```

</details>

<details>
<summary><strong>Example: <code>*.skim.txt</code> Opaque Cold-Payload Sidecar (<code>ADR-022</code>)</strong></summary>

Large binaries (`flat PDF > 5 pages` or `> 5 MB`, `native PDF > 15 pages` or `> 10 MB`, `raster/CAD > 10 MB`) demote to `[COLD_PAYLOAD]` with an immutable 4-line header. Optional co-located `<asset>.<part>.skim.txt` sub-sidecars (`# TOKENME SKIM SUB-SIDECAR`, `# PARENT_SKIM_FILE:`, `# PAYLOAD_FILE:`, `# PAYLOAD_HASH:`, `# PAYLOAD_BYTES:`) roll up cryptographically via coupled digest $H_{\mathrm{skim}}$ into Column 3 and `# STATE_ROOT`.

```text
# TOKENME SKIM SIDECAR
# PAYLOAD_FILE: hardware/chassis.step
# PAYLOAD_HASH: a41c90ef12b3
# PAYLOAD_BYTES: 14889779 | EST_PAGES: 0 | MODALITY: CAD_MODEL
# STATUS: HYDRATED

[DETERMINISTIC_PRE_SCRAPE]
Extracted_Metadata: STEP AP214 | 14.2 MB

[AGENT_HYDRATION_REQUIRED]
Asset_Class: CAD_Render
Visual_Or_Content_Summary: Main frame weldment with 4-bolt flange mount and harness channel.
Page_Map_And_TOC:
  - Sub-sidecar: hardware/chassis.step.bom.skim.txt (fastener callouts)
Key_Specs_And_OCR:
  - Mounting bolt circle 120.0 mm; plate thickness 6.35 mm.
```

</details>

<details>
<summary><strong>Example: <code>.tokenme/config.local.json</code> & <code>TOKENME.local.txt</code> Local Overlay (<code>ADR-025</code>)</strong></summary>

Scaffolded via `tokenme --init-local`, an untracked `.tokenme/config.local.json` (`config_version: 2`, strict 9-key allowlist) indexes gitignored workspace notes and private `*IDR*.md` records into `TOKENME.local.txt` (plus `.local.` child shards) sealed by a decoupled `# LOCAL_STATE_ROOT` that excludes `AGENTS.md` and public `# STATE_ROOT`. Default wiring appends `/.tokenme/config.local.json` and `TOKENME.local*.txt` to `<git-common-dir>/info/exclude` for zero public Git diff.

```json
{
  "config_version": 2,
  "include_paths": ["notes/bench-logs"],
  "include_globs": ["scratch/**/*.md"],
  "decision_paths": ["private-decisions"],
  "decision_globs": ["**/*IDR*.md"],
  "exclude_globs": ["scratch/tmp/**"],
  "include_topology": true,
  "include_purpose": false
}
```

```markdown
# TOKENME_VERSION: 3.0
# LOCAL_STATE_ROOT: 7c94b210
# ADR_COUNT: 0

# === [TOPOLOGY] ===
notes/bench-logs/adc.md::* -> config/calibration.json::* : Traces local calibration notes to public table [#sig:31f80a]

# === [FILES] ===
| Path & Span | Archetype & Budget | Hash (`content:struct`) | Deterministic AST / Structural Signature | Declarative Role & Invariants |
| :--- | :--- | :--- | :--- | :--- |
| `notes/bench-logs/adc.md` `[L1-L42]` | `SPEC_DOC` (<=88 B) | `5e109a3c:2a71d4` | `secs=Setup, Drift Curve` | Local bench calibration measurements (gitignored). |
```

</details>

---

## 3. Quick Start

**Prerequisites:** Python `>= 3.9` (`3.9` through `3.13` supported). Zero third-party runtime dependencies; package builds use `setuptools>=64.0`.

### Step 1: Install the Global `tokenme` CLI (Primary)

Install `tokenme` once on `PATH` to manage any number of repositories (exposes `tokenme`, `tokenme-sync`, and `python -m tokenme`):

```bash
# Editable install from a local clone (recommended for live updates):
uv tool install --editable .

# Alternative package installers:
pipx install --editable .
python -m pip install --no-build-isolation --editable .

# Zero-install execution in any repository or CI job:
uvx --from git+https://github.com/endean-eng/tokenme tokenme --check
```

**Air-Gapped / Zero-Packaging Alternative (Standalone Single File):**

```bash
curl -sSLO https://github.com/endean-eng/tokenme/releases/latest/download/tokenme-sync.py
```

All four invocation surfaces (`tokenme`, `tokenme-sync`, `python -m tokenme`, `python tokenme-sync.py`) emit byte-for-byte identical persisted manifests (`AGENTS.md`, `TOKENME*.txt`) and `# STATE_ROOT` hashes regardless of `sys.argv[0]`.

### Step 2: Scaffold Initial Coordinates (`--init`)

```bash
tokenme --init
```

`tokenme --init` scans tracked files, extracts `[L1-Ln]` symbol spans and dual hashes, writes `TOKENME.txt` with temporary `[BOOTSTRAP_REQUIRED]` markers, and scaffolds a lean `AGENTS.md` if absent.

### Step 3: Hydrate Role Summaries Once With Your Coding Agent

Paste this one-time prompt into Claude Code, Cursor, Roo Code, Cline, Windsurf, or Aider:

```text
Run `tokenme --triage`, inspect the flagged files, and replace every `[BOOTSTRAP_REQUIRED]` placeholder in `TOKENME*.txt` with concise, factual role summaries and `[TOPOLOGY]` edges. Then run `tokenme --sync` and `tokenme --check`.
```

Once populated, `tokenme --sync` self-consumes the bootstrap prompts (`0` permanent prompt overhead), stamps `[#sig:xxxxxx]` structural locks, and seals `# STATE_ROOT`. `tokenme --check` then exits `0` when all manifests, locks, and shards match disk.

---

## 4. CLI Reference, Exit Codes & Configuration Contract

Syntax: `tokenme [root] [mode] [options]` (`root` defaults to `.`; omitting a mode runs `--sync`). All flags are synchronized with `tokenme_sync.py::build_arg_parser()` (`v3.3.0`) and work identically under `tokenme`, `tokenme-sync`, `python -m tokenme`, and `python tokenme-sync.py`. Conflicting primary mode pairs exit `1`, except three explicitly permitted composites: `--sync --compact`, `--triage --check`, and `--migrate-v3 --compact`.

### Core Workflow, Sidecar, Config & Migration Flags

| Flag / Mode | Purpose | Constraints / Notes |
| :--- | :--- | :--- |
| `-V`, `--version` | Print CLI `3.3.0` and `TOKENME Spec v3.0` version | Exits `0` immediately |
| `--init` | Cold-start scaffold (`TOKENME.txt` + `AGENTS.md`) | Pair with `--force` (`--force-init`) to overwrite |
| `--sync`, `--fix` | Refresh spans, `[ADRS]`, drift tags, & `STATE_ROOT` | Default mode when no primary flag is passed |
| `--compact` | Coalesce shrunk shards into parent manifest | Child `<= 35%`, parent `<= 65%`; ADRs `<= 65%` |
| `--check` | Read-only Merkle, `[ADRS]`, shard, & lock check | Verifies `TOKENME.local.txt` unless `--public-only` |
| `--staged` | Verify Git index vs. manifests & working tree | Valid only with `--check`; `Exit 2` on split/leak |
| `--triage` | Emit deterministic maintenance work queue | Pair with `--check` to exit `2` on active items |
| `--strict-bytes` | Report comment-only byte changes even when struct sig matches | Valid with `--triage` |
| `--ack FILE [...]` | Seal internal code, Tier-2 ADR, or `*.why.txt` edits | `HUMAN_LOCKED` rows require TTY CSPRNG challenge |
| `--init-why FILE [...]` | Scaffold `<file>.why.txt` causal gate stub(s) | Requires target file(s); `--force` overwrites |
| `--init-skim TARGET [...]` | Scaffold `<asset>.skim.txt` or `<asset>.<part>.skim.txt` | Requires target asset/part; `--force` overwrites |
| `--init-config` | Write canonical `config_version: 2` `.tokenme/config.json` | UTF-8 No-BOM, LF endings; `--force` overwrites |
| `--dump-config` | Print canonical `config_version: 2` JSONC catalog | Prints to `stdout`; no files modified |
| `--migrate-v3` | Atomically upgrade v2.x manifests, `*.l3.txt`, & config | Composes with `--compact`; upgrades `v1 -> v2` |

### Local Overlay, Plugin Trust & Execution Modifier Flags

| Flag / Option | Purpose | Constraints / Notes |
| :--- | :--- | :--- |
| `--init-local` | Scaffold `.tokenme/config.local.json` & `TOKENME.local.txt` | Wires `<git-common-dir>/info/exclude` by default |
| `--purpose` | Include `[PURPOSE]` section in local overlay | Valid with `--init-local` |
| `--topology` | Include `[TOPOLOGY]` section in local overlay | Valid with `--init-local` |
| `--gitignore` | Append generic local ignore rules to `.gitignore` | Valid with `--init-local` (existing `.gitignore`) |
| `--public-only` | Skip local overlay tree during command run | Valid with `--sync`, `--compact`, `--check`, `--triage` |
| `--trust-plugins` | Inspect plugin SHA-256 digests & stamp local trust | Interactive TTY CSPRNG; writes `git config --local` |
| `--untrust-plugins` | Revoke local `git config --local` plugin trust keys | Immediate revocation; no TTY challenge required |
| `--allow-plugins` | Per-invocation opt-in to run declared plugins | For headless CI or non-Git archives |
| `--force`, `--force-init` | Allow overwrite on scaffold commands | `--force` valid on `--init*`; `--force-init` = `--init --force` |
| `--dry-run` | Preview manifest/sidecar actions without writing | Leaves working tree unchanged |
| `--single` | Force single unsharded monolith output | Overrides automatic directory sharding |
| `--leaf-len N` | Leaf hash hex length (`6..64`) | Default `8` for ADRs, `6` for sidecars |
| `--root-len N` | `# STATE_ROOT` hex length (`8..64`) | Default `8` |
| `--adr-dir DIR` | Override decision-record discovery directory | Default `docs/adr/` (primary) or `docs/decisions/` |
| `--max-size-kb KB` | Override max indexed text file size in KiB | Default `1024` (`1 MiB`) |
| `--override-budget TARGET [...]` | Stamp human-only `[#ovrd:xxxxxx]` budget lock | Hidden flag; interactive TTY + 4-char CSPRNG only |

### Deterministic Exit Codes

| Code | Status | Trigger Conditions |
| :--- | :--- | :--- |
| `0` | Clean / Success | Operation succeeded, `--check` clean, or `--triage` has non-blocking advisories only |
| `1` | Usage / Policy Error | Conflicting mode flags, missing target path, clobber abort, untracked `.tokenme/`, or ADR prose error |
| `2` | Gate / Security Halt | Drift or Merkle failure, config/plugin trust error, legacy v2 artifact, local leak, or missing CLI arg |

### Optional Control Plane: `.tokenme/config.json` (`v2`) & `.tokenme/plugins/`

Repositories work out of the box with zero configuration. When custom sharding curves, `cold_*` demotion limits, additive ignore rules, extension archetypes, or scoped repository plugins (`ADR-024`) are required, generate `.tokenme/config.json` (`config_version: 2`, UTF-8 No-BOM double-quote JSONC) with `tokenme --init-config` or inspect the full reference catalog with `tokenme --dump-config`:

```jsonc
{
  "config_version": 2,
  "sharding": { "hop0_split_tokens": 2000 }, // default: 1500
  "control_loop": {
    "hysteresis_merge_ratio": 0.35,          // 0.05 <= merge < parent <= 0.85
    "parent_absorption_ratio": 0.65          // parent - merge >= 0.15
  },
  "discovery": {
    "cold_flat_pdf_max_pages": 5,
    "extra_ignore_dirs": ["scratch"]
  },
  "archetypes": {
    "extension_map": { ".schema.json": "DATA_SCHEMA", ".qmd": "SPEC_DOC" },
    "state_tiers": { "ROOT_ROUTER": { "topology_max_edges": 8 } }
  },
  "plugins": {
    "plugin_timeout_sec": 15,                // valid: 1..120 (Class B subprocess timeout)
    "symbol_extractors": { ".gcode": ".tokenme/plugins/gcode_lexer.py" },
    "sidecar_hydrators": { ".step": ".tokenme/plugins/step_skim.py" }
  }
}
```

`.tokenme/` is human-governed and read-only for coding agents. It is excluded from `# === [FILES] ===`, verified as Git-tracked during `tokenme --check` (`Exit 1` on `CONFIG_UNTRACKED_OR_IGNORED` or `PLUGIN_UNTRACKED_OR_IGNORED`), and bound into root `# STATE_ROOT` solely via its non-default override delta ($\Delta_{\mathrm{cfg}}$) and sorted 64-hex LF plugin digests ($C_{\mathrm{plug}}$).

Declared `.tokenme/plugins/*.py` hooks implement a zero-import stdlib contract (`PLUGIN_API_VERSION = 1`), are path-jailed to regular non-symlink UTF-8 files under `.tokenme/plugins/` (cannot override `.py` or `.pyi`), and never auto-execute on untrusted clones (`Exit 2: [UNTRUSTED_PLUGIN_REQUIRED]` until approved via interactive TTY `tokenme --trust-plugins` or per-invocation `--allow-plugins`):

* **Class A (`plugins.symbol_extractors`):** Exposes `extract_symbols(rel_path: str, text: str) -> dict`, runs in-process via `importlib.util` (`sys.dont_write_bytecode`), and requires trust on both `--sync` and `--check`.
* **Class B (`plugins.sidecar_hydrators`):** Exposes `hydrate_sidecar(rel_path: str, asset_path: str, asset_meta: dict) -> dict`, executes inside a timeout-bounded child Python subprocess (`-B`, `PYTHONSAFEPATH=1`, `plugin_timeout_sec` default `15`, range `1..120`), falls back to `UNHYDRATED_STUB` with `[WARN: PLUGIN_HYDRATOR_FALLBACK]` on error or timeout, and does **not** execute during `--check` (so Class-B-only repositories pass bare CI `tokenme --check` with `Exit 0`).

---

## 5. Design Invariants, Security & Auditability

### Core Epistemic & Sharding Invariants

* **Dual-Hash Zero-Touch Auto-Ack (`content_8hex:struct_6hex`):** Pairs an LF-normalized SHA-256 content digest with an AST or string-safe comment-stripped structural digest. Comment, docstring, and literal-only edits update line spans and auto-acknowledge on `tokenme --sync` (excluding `GOVERNANCE` files, which hash full normalized text); structural changes prepend `[SIG_DRIFT: s0->s1]` until verified or sealed with `tokenme --ack`.
* **Conservative Byte Math & Hysteresis Sharding (`ADR-012`, `ADR-013`, `ADR-022`):** Uses a zero-dependency UTF-8 byte estimator ($k_{\mathrm{safe}} = 2.8\text{ B/tok}$, guardband `1.25`) across 9 built-in archetypes (`ORCHESTRATOR`, `DOMAIN_CODE`, `DATA_SCHEMA`, `SPEC_DOC`, `GOVERNANCE`, `BUILD_CONFIG`, `TEST_SUITE`, `BARREL_INIT`, `OPAQUE_ASSET`) and 3 depth-agnostic `STATE_TIERS` (`MONOLITHIC_MANIFEST`, `ROOT_ROUTER`, `DOMAIN_SHARD`). Hop-distance sharding starts at `S0 = 1,500 tok` (monolith cap `3,000 tok`, relaxation `0.50`, asymptotic cap `4,000 tok`) and compacts under explicit hysteresis (`<= 35%` child merge floor, `<= 65%` parent absorption ceiling). Byte-budget overages emit non-blocking `stderr` advisories unless exempted by a human TTY `--override-budget` `[#ovrd:xxxxxx]` lock.
* **Opaque Assets & `*.skim.txt` Sidecars (`ADR-009`, `ADR-022`):** Micro-icons (`< 512 B` or `< 128px`) and micro-SVGs (`< 2048 B` without `<text` or `id=`) are filtered out. Small visuals index inline (`[INLINE_ASSET]`), while heavy binaries (`flat PDF > 5 pages` or `> 5 MB`, `native PDF > 15 pages` or `> 10 MB`, `raster/CAD > 10 MB`) demote to `[COLD_PAYLOAD]` paired with `<asset>.skim.txt` and optional `<asset>.<part>.skim.txt` sub-sidecars. Legacy `v2.x` `L0`-`L4` tags and `*.l3.txt` sidecars fail closed (`Exit 2`) until upgraded via `tokenme --migrate-v3`.
* **`*.why.txt` Causal Locks & `.svg` Geometry Hashing (`ADR-023`):** Opt-in `<file>.why.txt` tables enforce `INVARIANT`, `TOMBSTONE`, and `TRANSIENT` constraints (`Check: <path>::<anchor>`), block headless `--ack` on drifted `HUMAN_LOCKED` rows behind an interactive `CONIN$` / `/dev/tty` 4-character CSPRNG challenge, and normalize `.svg` assets via stdlib `xml.etree.ElementTree` (stripping comments, `<metadata>`, `<namedview>`, `<title>`, `<desc>`, and Inkscape/Sodipodi/RDF/CC/DC attributes) so cosmetic editor saves never trigger false drift.
* **Hybrid `# === [ADRS] ===` Blast-Radius Index (`ADR-020`):** Indexes `docs/adr/` (primary) or `docs/decisions/` (fallback) strictly by path, 8-hex hash, status, directed lineage, and noun-only `touchpoints` (`Exit 1` on prose verbs or sentence punctuation), ejecting to `./TOKENME.decisions.txt` above `20` ADRs (`<= 65%` compaction floor).
* **Isolated Local Overlay (`ADR-025`):** `TOKENME.local*.txt` and `# LOCAL_STATE_ROOT` index gitignored paths and private `*IDR*.md` records asymmetrically (local `[TOPOLOGY]` and `*.why.txt` `Check:` resolve against $S_{\mathrm{pub}} \cup S_{\mathrm{loc}}$) while failing closed (`Exit 2`) on `PRIVATE_PATH_NOT_GITIGNORED`, `ORPHANED_LOCAL_MANIFEST`, or `STAGED_LOCAL_OVERLAY_ARTIFACT`.

### Supply-Chain Security & CI Verification

The `tokenme` package (`tokenme_sync.py`, `tokenme/`, and the `PYTHONSAFEPATH=1`-safe `tokenme-sync.py` wrapper) is built for fast security review in commercial and air-gapped repositories:

* **Zero Runtime Dependencies:** Imports strictly Python `>= 3.9` standard-library modules (`__future__`, `argparse`, `ast`, `csv`, `dataclasses`, `datetime`, `hashlib`, `importlib.util`, `io`, `json`, `math`, `os`, `pathlib`, `re`, `secrets`, `stat`, `struct`, `subprocess`, `sys`, `tempfile`, `typing`, `xml.etree.ElementTree`).
* **100% Offline & Atomic Disk I/O:** Opens zero network sockets, runs zero background daemons, and commits every manifest via `tempfile.mkstemp(..., prefix=".tokenme-sync....")` + `os.fsync()` + atomic `os.replace()`.
* **Fail-Closed Filesystem Boundaries:** Rejects symlinks and Windows directory junctions (`followlinks=False` and `os.lstat` confinement). Binary null-byte files, invalid UTF-8, LF-normalized text files `> 1 MiB` (`DEFAULT_MAX_FILE_SIZE_KB = 1024`), and Python `SyntaxError` files route to `# === [QUARANTINE] ===` without crashing scans.
* **Least-Privilege Cross-OS CI:** [`.github/workflows/ci.yml`](.github/workflows/ci.yml) runs under `permissions: contents: read` across 5 OS/Python cells (`ubuntu-latest` Python `3.10`, `3.12`, `3.13`; `windows-latest` Python `3.9`, `3.13`), running 13 zero-dependency `unittest` modules (`98` test methods) and verifying all CLI surfaces locally:

```bash
python -m unittest discover -v
tokenme --check
tokenme --triage --check
```

---

## 6. How `TOKENME.txt` Compares

| Dimension | Stuffed `AGENTS.md` | `llms.txt` | Dynamic Repo-Map | Vector RAG | **`TOKENME.txt` + `tokenme` CLI** |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Target Scope** | Rules used as state | Public doc sites | Per-turn AST prompt | Unstructured text | **Active topology, invariants & `[L1-Ln]`** |
| **Runtime Deps** | None | None | Tree-sitter / graph libs | Embed API + Vector DB | **None (`Python >= 3.9` stdlib only)** |
| **Intent & Edges** | Manual prose (drifts) | Static links | Symbols only | Chunked (no rules) | **Hash-locked `[PURPOSE]`, `[TOPOLOGY]`, `[ADRS]`** |
| **CI Drift Gate** | None | None | Rebuilt at runtime | Background re-index | **Merkle `tokenme --check` (`Exit 1`/`2`)** |
| **Portability** | Universal | Web crawlers | Tool-specific | MCP / plugin needed | **Plain `.txt` across any agent or CLI** |

---

## 7. Specification, White Papers & Architecture Decisions

All normative specifications, complexity proofs, contributor contracts, and the 25-record `Implemented` decision ledger live under [`docs/`](./docs):

| Document | Contents |
| :--- | :--- |
| [TOKENME v2.2 Spec](docs/papers/TOKENME_v2_2_Specification.md) | Foundational v2.2 spec + `ADR-019`..`025` for v3.0: Triad, sharding, Profile B. |
| [AADR v1.0.1 Standard](docs/papers/Agent_Hardened_ADR_v1_0_1_Standard.md) | DOI `10.5281/zenodo.25050917`; 3-tuple names, 6-bullet header, Tombstones. |
| [RSDD Paper (PDF)](docs/papers/Dean_2026_Recursive_Spec_Driven_Development.pdf) | v1.0.0 (19 pp), DOI `10.5281/zenodo.25367516`; closed-loop AADRs. |
| [Mixed-Modality Epistemics (Note)](docs/papers/Mixed_Modality_Workspace_Epistemics.md) | Living design note (`v0.1-draft`); single-team `anti_scope`, lifecycle & `.skim.txt` bounds. |
| [Blind Prior-Art Audits](docs/papers/audits/) | Unedited cross-model adversarial reviews (`audit-001`..`006`) + retired drafts in `archive/`. |
| [Contributing Extractors](docs/CONTRIBUTING_EXTRACTORS.md) | Stdlib `SYMBOL_EXTRACTORS`, `SymbolSpan`/`NativeExtractionResult`, plugins. |
| [Decision Ledger (ADR-001..025)](docs/decisions/) | 25 `Implemented` ADRs; `ADR-019`..`ADR-025` define v2.3-v3.0 (`CLI v3.3.0`). |

---

## 8. FAQ

### How do I cut cold-start coding-agent discovery overhead without Vector RAG?
Install the `tokenme` CLI globally via `uv tool install --editable .` (or drop the standalone `tokenme-sync.py` release asset into an air-gapped repo), run `tokenme --init`, and instruct your agent in `AGENTS.md` / `CLAUDE.md` to read `./TOKENME.txt` before running broad `grep` or full-file reads. Agents resolve `[L1-Ln]` line slices and `[ADRS]` touchpoints directly from Turn 1.

### What should I do when `AGENTS.md`, `CLAUDE.md`, or `.cursorrules` grows past 150 lines?
Keep only imperative behavioral rules (build/test commands, mutation gates, forbidden patterns) inside `AGENTS.md` within the `60-150` line ceiling, and move file tables, symbol coordinates, topology edges, and ADR routing indexes into `TOKENME.txt` managed by `tokenme --sync`.

### Does `TOKENME.txt` work on TypeScript, Go, Rust, PowerShell, or mixed-language repos?
Yes. Non-Python files automatically receive string-safe comment-stripped structural hashes (`content:struct`), `[L1-Ln]` spans, and persistent `syms=[...]` / `keys=[...]` Column 4 declarations, while Markdown, JSON/JSONC, CSV, PDFs, SVGs, and PNGs extract natively out of the box. Domain-specific formats can also register a Class A or Class B hook in `.tokenme/plugins/`.

### How do I index gitignored local notes or private `*IDR*.md` records without touching Git history?
Run `tokenme --init-local` to scaffold `.tokenme/config.local.json` and `TOKENME.local.txt` wired into `<git-common-dir>/info/exclude` (zero public Git diff or `# STATE_ROOT` change). `tokenme --check --staged` blocks any unignored or force-staged local overlay file with `Exit 2`, and `tokenme --check --public-only` skips the local tree when needed.

---

## 9. Governance, License & Citation

* **Open Specification & RFC Process:** `TOKENME.txt` is a vendor-neutral open specification. Proposals for specification changes or new stdlib [`SYMBOL_EXTRACTORS` language lexers](docs/CONTRIBUTING_EXTRACTORS.md) start as RFCs in **[GitHub Discussions](https://github.com/endean-eng/tokenme/discussions)** before ratification into [`docs/decisions/`](docs/decisions/). Bug reports are tracked in **[Issues](https://github.com/endean-eng/tokenme/issues)**.
* **Dual License (`MIT` / `CC-BY 4.0`):** Copyright (c) 2026 Elijah N. Dean / Dean Innovative Design LLC (`endean-eng`).
  * **Executable Code, Packaging, Tests, Schemas & Templates (`pyproject.toml`, `tokenme_sync.py`, `tokenme/`, `tokenme-sync.py`, `tests/`):** Licensed under the **[MIT License](./LICENSE)**.
  * **Specification Prose & White Papers (`README.md`, `docs/**`):** Licensed under **[Creative Commons Attribution 4.0 International (CC-BY 4.0)](https://creativecommons.org/licenses/by/4.0/)**.
* **Citation:** When citing the `TOKENME.txt` specification or Repository Context Triad (`v3.3.0`, `2026-12-22`), use [`CITATION.cff`](./CITATION.cff) and Zenodo Concept DOI **[`10.5281/zenodo.24117591`](https://doi.org/10.5281/zenodo.24117591)**.

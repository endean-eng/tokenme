# ADR-019: Declarative Repository Control-Plane Directory and Tunable Configuration Schema

* **Status:** Implemented
* **Date:** 2026-12-09
* **Author:** Elijah N. Dean, BSME (`endean-eng` / Dean Innovative Design LLC)
* **Target Specification:** `TOKENME` v2.3 & `tokenme-sync.py` (v2.3.0)
* **Supersedes / Refines:** Preserves ADR-001 (Repository Context Triad), ADR-006 (Python >= 3.9 Zero-Dependency Stdlib CLI), and ADR-013 (`k_safe = 2.8` UTF-8 Byte Estimator); Extends ADR-008 (Multi-Tier Merkle `STATE_ROOT`), ADR-009 (Opaque & L4 Demotion Thresholds), ADR-011 (Archetype & State-Tier Budgets), ADR-012 (Hop-Distance Relaxation), ADR-015 (`--triage` & `--ack` Control Gates), ADR-017 (Non-Blocking Budget Advisories), and ADR-018 (Polyglot Manifest & `GOVERNANCE` Rules)
* **Touchpoints:** `.tokenme/config.json`, `STATE_ROOT`, `classify_archetype()`, `--check`, `--dump-config`

---

## 1. Context & Problem Statement

Through `TOKENME` v2.2 (`tokenme-sync.py` v2.2.1), sharding triggers (`HOP_BASE_TOKENS_S0 = 1500`, `MONOLITH_MAX_TOKENS = 3000`, `ROOT_LINE_CEILING = 150`), hysteresis coalescing bounds (`HYSTERESIS_MERGE_RATIO = 0.35`, `PARENT_ABSORPTION_RATIO = 0.65`), opaque `L4` demotion thresholds, ignore sets, and file-archetype byte curves (`ARCHETYPES` and `STATE_TIERS`) are compiled as static Python constants inside `tokenme-sync.py`.

While a zero-configuration default baseline is required for 60-second cold adoption (`ADR-006`), deployment across heterogeneous repository topologies exposes four structural limitations of hardcoded-only thresholds:

1. **Topological & Modality Variance Across Repositories:** No single static threshold vector fits compact single-package utilities (where premature multi-shard hop latency outweighs Turn-1 token savings), wide monorepos with dense cross-module `[TOPOLOGY]` star graphs, and scientific or technical research compendiums dominated by domain-specific prose, bibliography, and analysis extensions (such as `.qmd`, `.bib`, `.ris`, `.tex`, and `.r`).
2. **Script-Fork Maintenance Drag:** Operators who tune sharding ceilings, ignore globs, or archetype mappings by editing constants directly inside `tokenme-sync.py` create local script forks that diverge from upstream `tokenme-sync.py` releases and complicate multi-repository upgrades.
3. **Root Namespace Clutter vs. Control-Plane Extensibility:** Placing loose configuration dotfiles at the repository root (such as `.tokenmerc` or `.tokenme.json`) fragments future control-plane extensions (such as remote binary hash ledgers or opt-in extractor plugins) and encroaches on the top-level Repository Context Triad (`README.md`, `AGENTS.md`, `TOKENME.txt` per `ADR-001`).
4. **Multi-Machine Shard & Merkle Divergence Hazards:** If per-repository thresholds or custom extension mappings are altered without deterministic schema validation, hysteresis deadband checks, Git index tracking verification, and cryptographic binding into `# STATE_ROOT`, local developer runs and CI `python tokenme-sync.py --check` runners can compute conflicting shard topologies or enter `--sync` / `--compact` split-merge oscillation.

We require an optional, zero-dependency, cross-OS deterministic configuration and control-plane architecture (`docs/decisions/ADR-019_2026-12-09_Declarative-Repository-Control-Plane-And-Config-Schema.md`) that exposes safe threshold and archetype overrides without weakening `ADR-006` stdlib portability, `ADR-008` Merkle verification, or `ADR-017` agent budget-tampering safeguards.

---

## 2. Decision & Governing Mechanics

We introduce an optional repository control-plane directory (`.tokenme/`) housing a declarative JSON-with-Comments configuration file (`.tokenme/config.json`, `config_version: 1`), governed by seven architectural invariants.

### 2.1 Canonical `.tokenme/` Control-Plane Namespace & Zero-Config Baseline

Top-level repository root artifacts remain restricted to the `ADR-001` Context Triad (`README.md`, `AGENTS.md`, `TOKENME.txt`) plus the reference compiler (`tokenme-sync.py`). Optional per-repository `TOKENME` control-plane metadata is consolidated under `.tokenme/`:

| Control-Plane Path | Status in v2.3 (`config_version: 1`) | Architectural Role & Traversal Policy |
| :--- | :--- | :--- |
| `.tokenme/config.json` | **Active (Optional)** | Stdlib JSONC compiler overrides for Tier A/B thresholds, additive ignore globs, and custom extension-to-archetype mappings. |
| `.tokenme/remote-manifest.json` | **Reserved (Inert)** | Reserved namespace for future external/remote `L4` binary hash ledgers. |
| `.tokenme/plugins/` | **Reserved (Inert / Blocked)** | Reserved namespace; dynamic Python imports and external code execution remain disabled under `config_version: 1`. |

1. **Zero-Config Default Preservation & Self-Documenting `--dump-config`:** Repositories without `.tokenme/config.json` retain exact `TOKENME` v2.2 behavior. Executing `python tokenme-sync.py --init` MUST NOT create `.tokenme/` or `.tokenme/config.json` automatically. Executing `python tokenme-sync.py --dump-config` prints the full `config_version: 1` reference catalog to `stdout` as valid, uncommented JSONC containing canonical default key-value pairs annotated with inline `// valid: <bounds>` comments (never commented-out key lines that create trailing-comma edit traps), evaluating to an empty override delta ($\Delta_{\mathrm{cfg}} = \emptyset$) until a value is modified.
2. **Internal Control-Plane Traversal Exclusion:** `tokenme-sync.py` classifies `.tokenme` as an internal control-plane directory alongside `.git`. Files inside `.tokenme/` are excluded from `# === [FILES] ===` coordinate tables, Pass 1 subdirectory shard evaluation (never spawning `.tokenme/TOKENME.tokenme.txt`), and `--triage` queues.
3. **Leading-Dot POSIX Path Normalization Invariant:** Repository-relative path normalization MUST strip leading current-directory prefixes via explicit prefix/segment matching (`rel.removeprefix("./")` in Python >= 3.9) rather than character-set `.lstrip("./")`, preserving leading dots on `.tokenme/config.json`, `.gitignore`, and `.gitattributes`.
4. **Human-Governed Agent Mutation Boundary:** `AGENTS.md` designates `.tokenme/` as human-governed and read-only for autonomous coding agents. Coding agents are prohibited from creating or editing `.tokenme/config.json` to inflate byte ceilings, relax hysteresis ratios, or append ignore globs to suppress `[WARN: BUDGET_OVERAGE]` or drift diagnostics.

### 2.2 Dedicated Stdlib JSONC Stripping, Precedence & Fail-Closed Schema Gate

To satisfy `ADR-006` (Python >= 3.9 standard library only, where `tomllib` is absent on Python 3.9 and 3.10 and `configparser` lacks native nested typing), `.tokenme/config.json` is encoded as UTF-8 without BOM and parsed via stdlib `json.loads()` after dedicated JSONC comment stripping:

1. **Strict Double-Quote JSONC Comment Lexing:** Because `.tokenme/config.json` uses a `.json` extension rather than `.jsonc`, the configuration loader MUST NOT fall back to `tokenme-sync.py`'s generic hybrid comment stripper (which strips `#` comments and treats single-quoted `'...'` spans as string literals). Instead, the config loader strips `//` end-of-line comments and `/* ... */` block comments using a dedicated double-quote-only JSONC pattern (`"(?:\\[\s\S]|[^"\\\n])*"`) while replacing multi-line `/* ... */` blocks with matching `\n` newline counts so `json.JSONDecodeError` line numbers remain exact and literal `#` or `'` characters inside or outside values behave per standard JSONC rules.
2. **Override Precedence Cascade:** Effective compiler parameters resolve deterministically in increasing priority:
   `Canonical Specification Defaults < .tokenme/config.json < Explicit CLI Flags` (`--max-size-kb`, `--adr-dir`, `--leaf-len`, `--root-len`).
3. **Version & Strict Key Allowlist (`Exit 2` Fail-Closed):**
   * `config_version` defaults to `1` when omitted; any non-integer value (including booleans) or integer `!= 1` terminates immediately with `sys.exit(2)`.
   * An optional top-level `"$schema"` string key is permitted as a no-op metadata field for IDE schema validation and autocomplete.
   * Any unrecognized key at any nesting level (including future or misspelled keys such as `"plugins"` or `"root_line_celing"`), UTF-8 BOM prefix (`\xef\xbb\xbf`), trailing comma, JSON syntax failure, or type mismatch fails closed with `sys.exit(2)` and an explicit `stderr` diagnostic. Silent clamping and silent key fallback are prohibited.

### 2.3 Three-Tier Parameter Partitioning, Partial Merging & Coupled Invariants

Compiler constants are partitioned into three explicit governance tiers so user customization cannot corrupt protocol token units, hash collision bounds, or `--sync` / `--compact` convergence:

| Governance Tier | Config Section & Exposed Keys | Fail-Closed Validation Bounds (`Exit 2` on Violation) |
| :--- | :--- | :--- |
| **Tier A: Capacity, Sharding & Ejection** | `sharding`: `hop0_split_tokens` (`1500`), `monolith_max_tokens` (`3000`), `hop_relaxation_alpha` (`0.50`), `shard_max_tokens_cap` (`4000`), `min_split_sections` (`2`), `min_child_viability_ratio` (`0.25`), `root_line_ceiling` (`150`), `single_overflow_ceiling_lines` (`250`), `dir_projected_line_ceiling` (`100`), `shard_trigger_symbols` (`75`), `opaque_shard_count_threshold` (`8`), `opaque_lines_per_asset` (`5`) | `hop0_split_tokens >= 500`; `monolith_max_tokens >= hop0_split_tokens`; `0.0 <= hop_relaxation_alpha <= 2.0`; `shard_max_tokens_cap >= hop0_split_tokens`; `min_split_sections >= 2`; `0.05 <= min_child_viability_ratio <= 0.50`; `50 <= root_line_ceiling <= single_overflow_ceiling_lines`; `dir_projected_line_ceiling >= 25`; `shard_trigger_symbols >= 10`; `opaque_shard_count_threshold >= 1`; `opaque_lines_per_asset >= 1`. |
| **Tier A: Quarantine & Additive Ignores** | `discovery`: `max_file_size_kb` (`1024`), `opaque_icon_min_px` (`128`), `l4_flat_pdf_max_pages` (`5`), `l4_flat_pdf_max_mb` (`5`), `l4_native_pdf_max_pages` (`15`), `l4_native_pdf_max_mb` (`10`), `l4_raster_max_mb` (`10`), `adr_dirs` (`["docs/adr", "docs/decisions"]`), `extra_ignore_dirs` (`[]`), `extra_ignore_patterns` (`[]`) | `max_file_size_kb >= 16`; `opaque_icon_min_px >= 16`; `L4` page/MB thresholds `>= 1`; `adr_dirs` non-empty list of safe relative POSIX paths; `extra_ignore_dirs` and `extra_ignore_patterns` perform additive union over built-in defaults so `.git` and `.tokenme` exclusions cannot be removed. |
| **Tier B: Coupled Control Loops** | `control_loop`: `hysteresis_merge_ratio` (`0.35`), `parent_absorption_ratio` (`0.65`), `hard_byte_guardband` (`1.25`), `diff_efficiency_gate` (`0.60`) | Coupled anti-oscillation check (evaluated after merging unspecified keys from defaults): `0.05 <= hysteresis_merge_ratio < parent_absorption_ratio <= 0.85` AND `(parent_absorption_ratio - hysteresis_merge_ratio) >= 0.15`; `1.00 <= hard_byte_guardband <= 2.00`; `0.05 <= diff_efficiency_gate <= 1.50`. |
| **Tier A/B: Custom Archetypes & Partial State-Tier Merges** | `archetypes`: `extension_map` (`{}`), `budgets` (`{}`), `state_tiers` (`{}`) | `extension_map` values must belong to canonical `ARCHETYPES`; `budgets` tuples `[base_tok, k_factor, max_tok]` must satisfy `5 <= base_tok <= max_tok <= 500` and `0 <= k_factor <= 100`; `state_tiers` (`L1_MONO`, `L1_ROOT`, `L2_SHARD`) merge field-by-field over canonical `STATE_TIERS` defaults prior to enforcing `90 <= purpose_max_bytes <= 2000`, `1 <= topology_min_edges <= topology_max_edges <= 32`, and `120 <= topology_max_bytes <= 4096`. |
| **Tier C: Spec-Locked Invariants** | **Excluded from `.tokenme/config.json`** (`BYTES_PER_TOKEN_SAFE = 2.8`, `FILE_CONTENT_HASH_LEN = 8`, `STRUCT_SIG_HASH_LEN = 6`, pipe-table grammar, `[#sig]` / `[#ovrd]` domain prefixes) | Immutable in Python source (`Exit 2` as unknown keys if declared in config). |

1. **Field-Level Partial Dictionary Merging:** Every nested object in `.tokenme/config.json` (`sharding`, `control_loop`, `discovery`, and each tier sub-dictionary inside `archetypes.state_tiers`) overlays its supplied leaf keys onto the canonical specification defaults **before** cross-field inequalities are evaluated. An operator overriding only `topology_max_edges` and `topology_max_bytes` inside `archetypes.state_tiers.L1_ROOT` automatically inherits `purpose_max_bytes = 360` and `topology_min_edges = 3` without repeating unchanged fields.
2. **Bootstrap Prompt Budget Synchronization:** All effective `state_tiers` and `archetypes` overrides MUST propagate into both the runtime validator and generated `# [BOOTSTRAP_REQUIRED: ...]` prompt headers so cold hydration targets match active validation ceilings.

> [!IMPORTANT]
> **Unit Invariance & Hysteresis Stability:** Locking `BYTES_PER_TOKEN_SAFE` ($k_{\mathrm{safe}} = 2.8$) in Tier C preserves a consistent token-equivalence unit across `TOKENME`-compliant repositories:

$$T_{\mathrm{eq}}(X) = \left\lceil \frac{B_{\mathrm{utf8}}(X)}{k_{\mathrm{safe}}} \right\rceil$$

Enforcing $0.05 \le r_{\mathrm{merge}} < r_{\mathrm{parent}} \le 0.85$ with a minimum deadband $r_{\mathrm{parent}} - r_{\mathrm{merge}} \ge 0.15$ ensures that at every hop depth $d \ge 1$, the `--compact` merge floor $S_{\mathrm{compact}}(d) = \lfloor r_{\mathrm{merge}} \cdot S_{\mathrm{trigger}}(d) \rfloor$ remains strictly below the forward shard split ceiling:

$$0 < S_{\mathrm{compact}}(d) < S_{\mathrm{trigger}}(d) \quad \forall d \ge 1$$

### 2.4 Longest-Suffix Custom Extension-to-Archetype Routing

To support mixed-modality research compendiums and polyglot workspaces without modifying `tokenme-sync.py`, `archetypes.extension_map` maps custom file suffixes to any of the nine canonical archetypes (`ORCHESTRATOR`, `DOMAIN_CODE`, `DATA_SCHEMA`, `SPEC_DOC`, `GOVERNANCE`, `BUILD_CONFIG`, `TEST_SUITE`, `BARREL_INIT`, `OPAQUE_ASSET`):

1. **Normalization & Compound Suffix Priority:** Every key in `extension_map` is normalized to lowercase and required to begin with `.` (for example, `".qmd"`, `".schema.json"`, `".bib"`, `".ris"`, `".r"`). During `classify_archetype()`, user mappings are evaluated in **descending character-length order** (`rel_posix.lower().endswith(ext)`) so compound suffixes (`".schema.json"`) match before single suffixes (`".json"`), taking priority over built-in extension heuristics.
2. **Core Control-File & Sidecar Interception Guard:** Reserved `TOKENME` manifests (`TOKENME.txt`, `TOKENME.*.txt`), `L4` surrogate sidecars (`*.l3.txt`), ADR files inside `adr_dirs`, and `.tokenme/**` control-plane files are intercepted by the core router **before** `extension_map` lookup. Mapping `".txt": "SPEC_DOC"` or `".md": "DOMAIN_CODE"` cannot reclassify `TOKENME` shards, `.l3.txt` sidecars, or `# === [ADRS] ===` records.
3. **Dual Coupling of Budgets & Structural Hashing (`struct_6hex`):** Assigning an extension to an archetype governs both its logarithmic UTF-8 byte budget `(base_tok, k_factor, max_tok)` and its structural drift modality—for example, mapping `".qmd"` or `".tex"` to `SPEC_DOC` routes files through document-skeleton `struct_6hex` hashing (so prose refinements Zero-Touch Auto-Ack on `--sync`), whereas mapping policy files to `GOVERNANCE` enforces full normalized-text drift review (`ADR-018`).

### 2.5 Semantic Canonical Override Hashing in Merkle `STATE_ROOT`

To prevent comment edits or indentation reformatting inside `.tokenme/config.json` from causing gratuitous `# STATE_ROOT` churn while ensuring any effective threshold change is cryptographically detected in `< 2.0 ms`, `STATE_ROOT` binds the **canonicalized non-default override delta** ($\Delta_{\mathrm{cfg}}$):

1. Let $\Delta_{\mathrm{cfg}}$ be the pruned dictionary containing strictly those validated configuration keys whose effective values differ from canonical specification defaults (with order-independent sets `extra_ignore_dirs` and `extra_ignore_patterns` sorted lexicographically and deduplicated, partial `state_tiers.<TIER>` sub-dictionaries retaining only non-default leaf keys, and empty nested sections omitted).
2. **Zero-Churn Default Equivalence ($\Delta_{\mathrm{cfg}} = \emptyset$):** When `.tokenme/config.json` is absent on disk—or present on disk with all values equal to canonical defaults, such as freshly emitted `--dump-config` output ($\Delta_{\mathrm{cfg}} = \emptyset$)—`STATE_ROOT` uses the exact v2.2 2-part preimage ($B_{\mathrm{agents}}$ = `CanonicalBytes(AGENTS.md)`, $B_{\mathrm{manifest}}$ = `CanonicalBytes(TOKENME_masked.txt)`, $D_{\mathrm{sep}}$ = `b"\n---\n"`):

$$H_{\mathrm{default}} = \mathrm{SHA256}\left(B_{\mathrm{agents}} \parallel D_{\mathrm{sep}} \parallel B_{\mathrm{manifest}}\right)_{[0:L_{\mathrm{root}}]}$$

3. **Active Override Coupling ($\Delta_{\mathrm{cfg}} \neq \emptyset$):** When one or more effective overrides differ from canonical defaults, let $C_{\mathrm{cfg}}$ be the UTF-8 bytes of `json.dumps(delta_cfg, sort_keys=True, separators=(",", ":"), ensure_ascii=True)`. The root `TOKENME.txt` Merkle preimage binds $C_{\mathrm{cfg}}$ between $B_{\mathrm{agents}}$ and $B_{\mathrm{manifest}}$:

$$H_{\mathrm{cfg}} = \mathrm{SHA256}\left(B_{\mathrm{agents}} \parallel D_{\mathrm{sep}} \parallel C_{\mathrm{cfg}} \parallel D_{\mathrm{sep}} \parallel B_{\mathrm{manifest}}\right)_{[0:L_{\mathrm{root}}]}$$

### 2.6 Git Tracking & Ignore Divergence Safeguards

Because POSIX shell globs (`git add *` with `dotglob` disabled) and overly broad `.gitignore` rules (`.*`) can omit `.tokenme/config.json` from the Git index while local runs still read the file from disk, `tokenme-sync.py` probes Git index state whenever `.tokenme/config.json` exists and `(root_path / ".git").exists()` (covering standard `.git/` directories as well as submodule and `git worktree` gitfiles):

1. **Interactive / Sync Mode (`--sync`, `--triage`, `--init`, `--ack`, `--override-budget`):** Emits non-blocking `stderr` advisories:
   * If `git check-ignore -q .tokenme/config.json` exits `0`:
     `[WARN: CONFIG_GITIGNORED] .tokenme/config.json is ignored by Git; commit it or add '!.tokenme/' to .gitignore to prevent multi-machine shard drift.`
   * Else if `git ls-files --error-unmatch .tokenme/config.json` exits non-zero:
     `[WARN: CONFIG_UNTRACKED] .tokenme/config.json is untracked by Git; stage it via 'git add .tokenme/config.json' so CI evaluates identical shard thresholds.`
2. **Pre-Commit & CI Gate (`--check`):** Escalates either gitignored or untracked `.tokenme/config.json` status to a blocking integrity failure (`sys.exit(1)` with `[FAIL: CONFIG_UNTRACKED_OR_IGNORED]`), preventing commits whose root `# STATE_ROOT` depends on uncommitted local configuration. When `.git` or the `git` binary is absent (such as air-gapped archive extractions), Git index probing skips cleanly with zero warnings.

```mermaid
%%{init: {'theme': 'base', 'flowchart': {'wrappingWidth': 380, 'nodeSpacing': 35, 'rankSpacing': 42, 'curve': 'basis'}, 'themeVariables': { 'primaryColor': '#1e293b', 'primaryTextColor': '#f8fafc', 'primaryBorderColor': '#64748b', 'lineColor': '#94a3b8', 'edgeLabelBackground': '#1e293b', 'fontFamily': 'Consolas, monospace', 'fontSize': '15px'}}}%%
flowchart TB
    Start(["💡 CLI Invocation: tokenme-sync.py"]) --> CheckCfg{"File Exists:<br/>.tokenme/config.json?"}

    CheckCfg -- "NO (Zero-Config Repo)" --> UseDefaults["Load Canonical v2.2 Defaults<br/>(Δ_cfg = ∅)"]
    CheckCfg -- "YES" --> ParseJsonc["Strip Double-Quote-Safe // & /* */ Comments<br/>& Parse via stdlib json.loads()"]

    ParseJsonc --> ValidGate{"Valid v1 Schema, Partial Merge<br/>& Tier B Deadbands?"}
    ValidGate -- "FAIL (Unknown Key / Bad Bounds)" --> HaltSchema(["🛑 Exit 2: Fail-Closed Config Error"])
    ValidGate -- "PASS" --> GitProbe{"Git Worktree Present &<br/>Config Ignored or Untracked?"}

    GitProbe -- "YES (Drift Hazard)" --> ModeGate{"Active CLI Mode<br/>is --check?"}
    ModeGate -- "YES (CI / Pre-Commit)" --> HaltGit(["🛑 Exit 1: CONFIG_UNTRACKED_OR_IGNORED"])
    ModeGate -- "NO (Local Sync / Triage)" --> EmitWarn["Emit stderr [WARN: CONFIG_*]<br/>& Merge CLI Flag Overrides"]

    GitProbe -- "NO (Tracked or No .git)" --> MergeCli["Compute Effective Config &<br/>Pruned Non-Default Delta (Δ_cfg)"]
    EmitWarn --> MergeCli
    UseDefaults --> RouteHash{"Is Δ_cfg<br/>Non-Empty?"}
    MergeCli --> RouteHash

    RouteHash -- "NO (Δ_cfg = ∅)" --> HashDef["Seal 2-Part Merkle Preimage<br/>(H_default - v2.2 Identical)"]
    RouteHash -- "YES (Δ_cfg != ∅)" --> HashCfg["Bind Canonical JSON C_cfg into<br/>3-Part Merkle Preimage (H_cfg)"]

    HashDef ==> Done(["🚀 Execute Compiler / Triage / Verifier"])
    HashCfg ==> Done

    style Start fill:#0f172a,stroke:#38bdf8,stroke-width:2px,color:#f8fafc
    style Done fill:#064e3b,stroke:#10b981,stroke-width:2px,color:#ecfdf5
    style HaltSchema fill:#450a0a,stroke:#ef4444,stroke-width:2px,color:#fef2f2
    style HaltGit fill:#450a0a,stroke:#ef4444,stroke-width:2px,color:#fef2f2
    style CheckCfg fill:#2e2310,stroke:#f59e0b,stroke-width:2px,color:#fde68a
    style ValidGate fill:#2e2310,stroke:#f59e0b,stroke-width:2px,color:#fde68a
    style GitProbe fill:#2e2310,stroke:#f59e0b,stroke-width:2px,color:#fde68a
    style ModeGate fill:#2e2310,stroke:#f59e0b,stroke-width:2px,color:#fde68a
    style RouteHash fill:#2e2310,stroke:#f59e0b,stroke-width:2px,color:#fde68a
```

### 2.7 Sparse Override Convention & Canonical `--dump-config` Catalog (`config_version: 1`)

Committed `.tokenme/config.json` files SHOULD remain sparse—declaring only active non-default overrides annotated with optional inline `// default | valid` rationale comments—rather than carrying blocks of commented-out default lines (`// "key": value`), which risk trailing-comma JSON syntax errors when uncommented:

```jsonc
{
  "config_version": 1,

  // Tier A: Sharding & router capacity overrides
  "sharding": {
    "hop0_split_tokens": 2000,   // default: 1500 | valid: >= 500, <= monolith_max_tokens (3000)
    "root_line_ceiling": 180     // default: 150  | valid: 50..single_overflow_ceiling_lines (250)
  },

  // Tier B: Coupled hysteresis ratios (0.05 <= merge < parent <= 0.85; parent - merge >= 0.15)
  "control_loop": {
    "hysteresis_merge_ratio": 0.30 // default: 0.35 | deadband vs. inherited parent (0.65) = 0.35
  },

  // Tier A: Additive repository-specific ignores (unioned with built-in .git / .tokenme exclusions)
  "discovery": {
    "extra_ignore_dirs": ["scratch", "raw_captures"],
    "extra_ignore_patterns": ["*.tmp", "*.bak"]
  },

  // Custom extension routing (matched longest-suffix first) & partial tier overrides
  "archetypes": {
    "extension_map": {
      ".schema.json": "DATA_SCHEMA",
      ".qmd": "SPEC_DOC",
      ".bib": "BUILD_CONFIG",
      ".ris": "BUILD_CONFIG",
      ".r": "DOMAIN_CODE"
    },
    "state_tiers": {
      "L1_ROOT": {
        "topology_max_edges": 10, // default: 6   | valid: topology_min_edges (3)..32
        "topology_max_bytes": 840 // default: 504 | valid: 120..4096
      }
    }
  }
}
```

When an operator invokes `python tokenme-sync.py --dump-config` to inspect all tunable keys and guardbands, the CLI emits the complete active-default JSONC template below (which parses cleanly as-is with $\Delta_{\mathrm{cfg}} = \emptyset$):

```jsonc
{
  "config_version": 1,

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
    "opaque_lines_per_asset": 5            // valid: >= 1
  },

  // Tier B: Coupled Hysteresis, Guardband & Triage Efficiency Ratios
  "control_loop": {
    "hysteresis_merge_ratio": 0.35,        // valid: 0.05..0.70 (requires parent - merge >= 0.15)
    "parent_absorption_ratio": 0.65,       // valid: 0.20..0.85 (requires parent - merge >= 0.15)
    "hard_byte_guardband": 1.25,           // valid: 1.00..2.00
    "diff_efficiency_gate": 0.60           // valid: 0.05..1.50
  },

  // Tier A: Discovery, L4 Demotion & Additive Ignore Rules
  "discovery": {
    "max_file_size_kb": 1024,              // valid: >= 16 (source/text pipeline ceiling)
    "opaque_icon_min_px": 128,             // valid: >= 16
    "l4_flat_pdf_max_pages": 5,            // valid: >= 1
    "l4_flat_pdf_max_mb": 5,               // valid: >= 1
    "l4_native_pdf_max_pages": 15,         // valid: >= 1
    "l4_native_pdf_max_mb": 10,            // valid: >= 1
    "l4_raster_max_mb": 10,                // valid: >= 1
    "adr_dirs": ["docs/adr", "docs/decisions"], // valid: non-empty list of relative POSIX paths
    "extra_ignore_dirs": [],               // additive directory names unioned with built-in defaults
    "extra_ignore_patterns": []            // additive fnmatch globs unioned with built-in defaults
  },

  // Custom Extension-to-Archetype Routing & Optional Budget Overrides
  "archetypes": {
    "extension_map": {},                   // e.g. {".qmd": "SPEC_DOC", ".schema.json": "DATA_SCHEMA"}
    "budgets": {},                         // optional per-archetype [base_tok, k_factor, max_tok]
    "state_tiers": {}                      // optional partial overrides for L1_MONO, L1_ROOT, L2_SHARD
  }
}
```

---

## 3. Rejected Alternatives & Technical Postmortems (DO NOT RE-IMPLEMENT)

* **Rejected Option 1 (Exposing `BYTES_PER_TOKEN_SAFE` / $k_{\mathrm{safe}}$ as a User-Tunable Parameter):**
  * *Postmortem:* Under `ADR-013` and `ADR-016` (`HC-03`), $k_{\mathrm{safe}} = 2.8\text{ B/tok}$ is a conservative UTF-8 byte-to-token unit conversion constant, not a capacity policy knob. Allowing per-repository mutation of $k_{\mathrm{safe}}$ redefines the physical byte size of a "1,500-token shard" across repositories and creates hidden nonlinear coupling with raw byte budgets (`purpose_max_bytes`, `topology_max_bytes`). Operators seeking larger or smaller shards or role summaries achieve transparent, linear control by adjusting token and byte ceilings directly.
* **Rejected Option 2 (TOML `.tokenme/config.toml` or INI `.tokenmerc` Formats):**
  * *Postmortem:* Python's standard-library `tomllib` was introduced in Python 3.11, violating `ADR-006` compatibility across Python 3.9 and 3.10 unless a custom regex TOML parser is maintained inside `tokenme-sync.py`. Conversely, stdlib `configparser` (INI) flattens values into untyped strings, requiring brittle ad-hoc list splitting for nested maps like `archetypes.budgets` and `state_tiers`. Stdlib `json.loads()` preceded by double-quote-safe `//` and `/* ... */` comment stripping supports full nested typing on Python >= 3.9 with minimal parser complexity.
* **Rejected Option 3 (Hashing Raw `.tokenme/config.json` File Bytes in `STATE_ROOT`):**
  * *Postmortem:* Binding raw `CanonicalBytes(.tokenme/config.json)` into `# STATE_ROOT` invalidates the repository Merkle root whenever a maintainer edits an inline `//` engineering comment, reorders JSON keys, or formats whitespace, even though effective compiler thresholds did not change. It also causes a default-valued config file produced via `--dump-config` to diverge from the zero-config `STATE_ROOT`. Hashing canonicalized non-default overrides ($\Delta_{\mathrm{cfg}}$) makes comment edits zero-churn while catching every semantic threshold change.
* **Rejected Option 4 (Silent Range Clamping or Ignoring Unknown Configuration Keys):**
  * *Postmortem:* Silently clamping inverted hysteresis ratios reduces observability by allowing `.tokenme/config.json` on disk to declare one threshold while `tokenme-sync.py` executes another. Similarly, silently ignoring unknown keys allows an older `tokenme-sync.py` binary running against a future `config_version: 2` schema to drop unrecognized sharding directives and write a divergent shard layout. Failing closed with `Exit 2` enforces deterministic cross-version behavior.
* **Rejected Option 5 (Replacement Semantics on Ignore Lists or Commented-Out `--dump-config` Templates):**
  * *Postmortem:* Allowing an `"ignore_dirs": ["custom_out"]` override to replace `DEFAULT_IGNORE_DIRS` causes operators who omit `".git"`, `"node_modules"`, or `"__pycache__"` to index thousands of transient vendor or metadata files; scoping config keys to additive `extra_ignore_dirs` and `extra_ignore_patterns` preserves core exclusions. Likewise, emitting commented-out `// "key": value` lines in `--dump-config` introduces trailing-comma JSON syntax failures whenever users uncomment the final field in an object block, whereas active default values with inline `// valid: ...` comments parse cleanly out of the box.

---

## 4. Consequences & Engineering Trade-Offs

### Positive
* **Removes Local Script-Fork Pressure:** Downstream repositories—including non-code research compendiums, wide hardware/firmware monorepos, and compact single-directory tools—can tune sharding curves, `L4` demotion thresholds, and custom file-extension archetypes declaratively while running an unmodified upstream `tokenme-sync.py` binary.
* **Preserves Zero-Config Onboarding & Clean Root Layout:** Maintains single-command cold onboarding (`python tokenme-sync.py --init`) and keeps the top-level directory restricted to `README.md`, `AGENTS.md`, and `TOKENME.txt`, isolating optional configuration inside `.tokenme/config.json`.
* **Cryptographic CI Parity:** Combining semantic $\Delta_{\mathrm{cfg}}$ `STATE_ROOT` binding with `--check` untracked/gitignored config detection catches unapplied or unstaged threshold drift in `< 2.0 ms`.

### Negative / Mitigated Risks
* **Agent Config-Tampering Surface:** A coding agent with filesystem write access could attempt to edit `.tokenme/config.json` to silence `[WARN: BUDGET_OVERAGE]` advisories instead of condensing bloated prose.
  * *Mitigation:* `AGENTS.md` designates `.tokenme/` as human-governed and read-only, `ADR-017` advisories remain non-blocking on `--check` (removing CI-failure pressure for agents to inflate budgets), and `git diff` / pull-request review surfaces any `.tokenme/config.json` modification as an isolated control-plane touch.
* **Incremental Compiler Surface Area:** Adds roughly 115–150 lines of JSONC comment stripping, partial-merge schema validation, longest-suffix extension lookup, and Git tracking probe logic to `tokenme-sync.py`.
  * *Mitigation:* Implemented exclusively with already-imported Python >= 3.9 standard-library modules (`json`, `re`, `subprocess`, `hashlib`, `pathlib`) without altering cold-scan asymptotic complexity.
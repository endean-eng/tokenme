# ADR-019: Declarative Repository Control-Plane Directory and Tunable Configuration Schema

* **Status:** Proposed
* **Date:** 2026-12-09
* **Author:** Elijah N. Dean, BSME (`endean-eng` / Dean Innovative Design LLC)
* **Target Specification:** `TOKENME` v2.3 & `tokenme-sync.py` (v2.3.0)
* **Supersedes / Refines:** Preserves ADR-001 (Repository Context Triad), ADR-006 (Python >= 3.9 Zero-Dependency Stdlib CLI), and ADR-013 (`k_safe = 2.8` UTF-8 Byte Estimator); Extends ADR-008 (Multi-Tier Merkle `STATE_ROOT`), ADR-009 (Opaque & L4 Demotion Thresholds), ADR-011 (Archetype & State-Tier Budgets), ADR-012 (Hop-Distance Relaxation), ADR-015 (`--triage` & `--ack` Control Gates), ADR-017 (Non-Blocking Budget Advisories), and ADR-018 (Polyglot Manifest & `GOVERNANCE` Rules)

---

## 1. Context & Problem Statement

Through `TOKENME` v2.2 (`tokenme-sync.py` v2.2.1), sharding triggers (`HOP_BASE_TOKENS_S0 = 1500`, `MONOLITH_MAX_TOKENS = 3000`, `ROOT_LINE_CEILING = 150`), hysteresis coalescing bounds (`HYSTERESIS_MERGE_RATIO = 0.35`, `PARENT_ABSORPTION_RATIO = 0.65`), opaque `L4` demotion thresholds, ignore sets, and file-archetype byte curves (`ARCHETYPES` and `STATE_TIERS`) are compiled as static Python constants inside `tokenme-sync.py`.

While a zero-configuration default baseline is mandatory for 60-second cold adoption (`ADR-006`), empirical deployment across heterogeneous repository topologies exposes four structural limitations of hardcoded-only thresholds:

1. **Topological & Modality Variance Across Repositories:** No single static threshold vector is optimal across compact single-package utilities (where premature multi-shard hop latency outweighsTurn-1 token savings), wide monorepos with dense cross-module `[TOPOLOGY]` star graphs, and scientific or technical research compendiums dominated by domain-specific prose, bibliography, and computational notebook extensions (such as `.qmd`, `.bib`, `.ris`, `.tex`, and `.r`).
2. **Script-Fork Maintenance Drag:** Operators who tune sharding ceilings, ignore globs, or archetype mappings by editing constants directly inside `tokenme-sync.py` create local script forks that diverge from upstream `tokenme-sync.py` releases and break multi-repository upgrade parity.
3. **Root Namespace Clutter vs. Control-Plane Extensibility:** Placing loose configuration dotfiles at the repository root (such as `.tokenmerc` or `.tokenme.json`) fragments future control-plane extensions (such as remote binary hash ledgers) and encroaches on the top-level Repository Context Triad (`README.md`, `AGENTS.md`, `TOKENME.txt` per `ADR-001`).
4. **Multi-Machine Shard & Merkle Divergence Hazards:** If per-repository thresholds or custom extension mappings are altered without deterministic schema validation, hysteresis deadband checks, Git index tracking verification, and cryptographic binding into `# STATE_ROOT`, local developer runs and CI `python tokenme-sync.py --check` runners can compute conflicting shard topologies or enter infinite `--sync` / `--compact` split-merge oscillation.

We require an optional, zero-dependency, cross-OS deterministic configuration and control-plane architecture (`docs/decisions/ADR-019_2026-12-09_Declarative-Repository-Control-Plane-And-Config-Schema.md`) that exposes safe threshold and archetype overrides without weakening `ADR-006` stdlib portability, `ADR-008` Merkle verification, or `ADR-017` agent budget-tampering safeguards.

---

## 2. Decision & Governing Mechanics

We introduce an optional repository control-plane directory (`.tokenme/`) housing a declarative JSON-with-Comments configuration file (`.tokenme/config.json`, `config_version: 1`), governed by six architectural invariants.

### 2.1 Canonical `.tokenme/` Control-Plane Namespace & Zero-Config Baseline

Top-level repository root artifacts remain strictly limited to the `ADR-001` Context Triad (`README.md`, `AGENTS.md`, `TOKENME.txt`) plus the reference compiler (`tokenme-sync.py`). All optional per-repository `TOKENME` control-plane metadata is consolidated under `.tokenme/`:

| Control-Plane Path | Status in v2.3 (`config_version: 1`) | Architectural Role & Traversal Policy |
| :--- | :--- | :--- |
| `.tokenme/config.json` | **Active (Optional)** | Stdlib JSONC compiler overrides for Tier A/B thresholds, additive ignore globs, and custom extension-to-archetype mappings. |
| `.tokenme/remote-manifest.json` | **Reserved (Inert)** | Reserved namespace for future external/remote `L4` binary hash ledgers. |
| `.tokenme/plugins/` | **Reserved (Inert / Blocked)** | Reserved namespace; zero dynamic Python imports or code execution permitted under `config_version: 1`. |

1. **Zero-Config Default Preservation:** Repositories without `.tokenme/config.json` retain exact `TOKENME` v2.2 behavior. Executing `python tokenme-sync.py --init` MUST NOT create `.tokenme/` or `.tokenme/config.json` automatically. An explicit CLI helper (`python tokenme-sync.py --dump-config`) prints the canonical default JSONC template to `stdout` for operators opting into customization.
2. **Internal Control-Plane Traversal Exclusion:** `tokenme-sync.py` classifies `.tokenme` as an internal control-plane directory alongside `.git`. Files inside `.tokenme/` are excluded from `# === [FILES] ===` coordinate tables, Pass 1 subdirectory shard evaluation (never spawning `.tokenme/TOKENME.tokenme.txt`), and `--triage` queues.
3. **Leading-Dot POSIX Path Normalization Invariant:** Repository-relative path normalization MUST strip leading current-directory prefixes via segment/prefix matching (`rel.removeprefix("./")` in Python >= 3.9) rather than character-set `.lstrip("./")`, preserving leading dots on `.tokenme/config.json`, `.gitignore`, and `.gitattributes`.
4. **Human-Governed Agent Mutation Boundary:** `AGENTS.md` designates `.tokenme/` as human-governed and read-only for autonomous coding agents. Coding agents are prohibited from creating or editing `.tokenme/config.json` to inflate byte ceilings, relax hysteresis ratios, or append ignore globs to suppress `[WARN: BUDGET_OVERAGE]` or drift diagnostics.

### 2.2 Stdlib JSONC Parsing, Precedence & Fail-Closed Schema Gate

To satisfy `ADR-006` (Python >= 3.9 standard library only, where `tomllib` is absent on Python 3.9 and 3.10 and `configparser` lacks native nested typing), `.tokenme/config.json` is encoded as UTF-8 without BOM and parsed by passing the file text through `tokenme-sync.py`'s existing string-literal-safe `//` line-comment stripper into `json.loads()`.

1. **Override Precedence Cascade:** Effective compiler parameters resolve deterministically in increasing priority:
   `Canonical Specification Defaults < .tokenme/config.json < Explicit CLI Flags` (`--max-size-kb`, `--adr-dir`, `--leaf-len`, `--root-len`).
2. **Version & Strict Key Allowlist (`Exit 2` Fail-Closed):**
   * `config_version` defaults to `1` when omitted; any non-integer value or integer `!= 1` terminates immediately with `sys.exit(2)`.
   * A top-level `"$schema"` string key is explicitly allowed as a no-op metadata field for IDE validation and autocomplete.
   * Any unrecognized key at any nesting level (including future or misspelled keys such as `"plugins"` or `"root_line_celing"`), UTF-8 BOM prefix, JSON syntax failure, or type mismatch fails closed with `sys.exit(2)` and an explicit `stderr` diagnostic. Silent clamping and silent key fallback are prohibited.

### 2.3 Three-Tier Parameter Partitioning & Coupled Control-Loop Invariants

Compiler constants are partitioned into three explicit governance tiers so user customization cannot corrupt protocol token units, hash collision bounds, or `--sync` / `--compact` convergence:

| Governance Tier | Config Section & Exposed Keys | Fail-Closed Validation Bounds (`Exit 2` on Violation) |
| :--- | :--- | :--- |
| **Tier A: Capacity, Sharding & Discovery** | `sharding`: `hop0_split_tokens` (`1500`), `monolith_max_tokens` (`3000`), `hop_relaxation_alpha` (`0.50`), `shard_max_tokens_cap` (`4000`), `min_split_sections` (`2`), `min_child_viability_ratio` (`0.25`), `root_line_ceiling` (`150`), `single_overflow_ceiling_lines` (`250`), `dir_projected_line_ceiling` (`100`), `shard_trigger_symbols` (`75`), `opaque_shard_count_threshold` (`8`), `opaque_lines_per_asset` (`5`) | `hop0_split_tokens >= 500`; `monolith_max_tokens >= hop0_split_tokens`; `0.0 <= hop_relaxation_alpha <= 2.0`; `shard_max_tokens_cap >= hop0_split_tokens`; `min_split_sections >= 2`; `0.05 <= min_child_viability_ratio <= 0.50`; `50 <= root_line_ceiling <= single_overflow_ceiling_lines`; `dir_projected_line_ceiling >= 25`; `shard_trigger_symbols >= 10`; `opaque_shard_count_threshold >= 1`; `opaque_lines_per_asset >= 1`. |
| **Tier A: Quarantine & Additive Ignores** | `discovery`: `max_file_size_kb` (`1024`), `opaque_icon_min_px` (`128`), `l4_flat_pdf_max_pages` (`5`), `l4_flat_pdf_max_mb` (`5`), `l4_native_pdf_max_pages` (`15`), `l4_native_pdf_max_mb` (`10`), `l4_raster_max_mb` (`10`), `adr_dirs` (`["docs/adr", "docs/decisions"]`), `extra_ignore_dirs` (`[]`), `extra_ignore_patterns` (`[]`) | `max_file_size_kb >= 16`; `opaque_icon_min_px >= 16`; `L4` page/MB thresholds `>= 1`; `adr_dirs` non-empty list of safe relative POSIX paths; `extra_ignore_dirs` and `extra_ignore_patterns` perform additive union over built-in defaults so `.git` and `.tokenme` exclusions cannot be wiped. |
| **Tier B: Coupled Control Loops** | `control_loop`: `hysteresis_merge_ratio` (`0.35`), `parent_absorption_ratio` (`0.65`), `hard_byte_guardband` (`1.25`), `diff_efficiency_gate` (`0.60`) | Coupled anti-oscillation check: `0.05 <= hysteresis_merge_ratio < parent_absorption_ratio <= 0.85` AND `(parent_absorption_ratio - hysteresis_merge_ratio) >= 0.15`; `1.00 <= hard_byte_guardband <= 2.00`; `0.05 <= diff_efficiency_gate <= 1.50`. |
| **Tier A/B: Custom Archetypes & Tiers** | `archetypes`: `extension_map` (`{}`), `budgets` (`{}`), `state_tiers` (`{}`) | `extension_map` values must belong to canonical `ARCHETYPES`; `budgets` tuples `[base_tok, k_factor, max_tok]` must satisfy `5 <= base_tok <= max_tok <= 500` and `0 <= k_factor <= 100`; `state_tiers` (`L1_MONO`, `L1_ROOT`, `L2_SHARD`) must satisfy `90 <= purpose_max_bytes <= 2000`, `1 <= topology_min_edges <= topology_max_edges <= 32`, and `120 <= topology_max_bytes <= 4096`. |
| **Tier C: Spec-Locked Invariants** | **Excluded from `.tokenme/config.json`** (`BYTES_PER_TOKEN_SAFE = 2.8`, `FILE_CONTENT_HASH_LEN = 8`, `STRUCT_SIG_HASH_LEN = 6`, pipe-table grammar, `[#sig]` / `[#ovrd]` domain prefixes) | Immutable in Python source (`Exit 2` as unknown keys if declared in config). |

> [!IMPORTANT]
> **Unit Invariance & Hysteresis Stability:** Locking `BYTES_PER_TOKEN_SAFE` ($k_{\mathrm{safe}} = 2.8$) in Tier C preserves a universal token-equivalence unit across all `TOKENME`-compliant repositories:

$$T_{\mathrm{eq}}(X) = \left\lceil \frac{B_{\mathrm{utf8}}(X)}{k_{\mathrm{safe}}} \right\rceil$$

Enforcing $0.05 \le r_{\mathrm{merge}} < r_{\mathrm{parent}} \le 0.85$ with a minimum deadband $r_{\mathrm{parent}} - r_{\mathrm{merge}} \ge 0.15$ guarantees that at every hop depth $d \ge 1$, the `--compact` merge floor $S_{\mathrm{compact}}(d) = \lfloor r_{\mathrm{merge}} \cdot S_{\mathrm{trigger}}(d) \rfloor$ remains strictly below the forward shard split ceiling:

$$0 < S_{\mathrm{compact}}(d) < S_{\mathrm{trigger}}(d) \quad \forall d \ge 1$$

Furthermore, all effective `state_tiers` and `archetypes` overrides MUST flow into both the validator and the generated `# [BOOTSTRAP_REQUIRED: ...]` prompt headers so cold hydration instructions always match active validation budgets.

### 2.4 Longest-Suffix Custom Extension-to-Archetype Routing

To support mixed-modality research compendiums and polyglot workspaces without modifying `tokenme-sync.py`, `archetypes.extension_map` maps custom file suffixes to any of the nine canonical archetypes (`ORCHESTRATOR`, `DOMAIN_CODE`, `DATA_SCHEMA`, `SPEC_DOC`, `GOVERNANCE`, `BUILD_CONFIG`, `TEST_SUITE`, `BARREL_INIT`, `OPAQUE_ASSET`):

1. **Normalization & Compound Suffix Priority:** Every key in `extension_map` is normalized to lowercase and required to begin with `.` (for example, `".qmd"`, `".schema.json"`, `".bib"`, `".ris"`, `".r"`). During `classify_archetype()`, user mappings are evaluated in **descending character-length order** (`rel_posix.lower().endswith(ext)`) so compound suffixes (`".schema.json"`) match before single suffixes (`".json"`), and user mappings take priority over built-in extension heuristics.
2. **Core Control-File & Sidecar Interception Guard:** Reserved `TOKENME` manifests (`TOKENME.txt`, `TOKENME.*.txt`), `L4` surrogate sidecars (`*.l3.txt`), ADR files inside `adr_dirs`, and `.tokenme/**` control-plane files are intercepted by the core router **before** `extension_map` lookup. Mapping `".txt": "SPEC_DOC"` or `".md": "DOMAIN_CODE"` can never reclassify `TOKENME` shards, `.l3.txt` sidecars, or `# === [ADRS] ===` records.
3. **Dual Coupling of Budgets & Structural Hashing (`struct_6hex`):** Assigning an extension to an archetype governs both its logarithmic UTF-8 byte budget `(base_tok, k_factor, max_tok)` and its structural drift modality—for example, mapping `".qmd"` or `".tex"` to `SPEC_DOC` routes files through document-skeleton `struct_6hex` hashing (so prose refinements Zero-Touch Auto-Ack on `--sync`), whereas mapping policy files to `GOVERNANCE` enforces full normalized-text drift review (`ADR-018`).

### 2.5 Semantic Canonical Override Hashing in Merkle `STATE_ROOT`

To prevent comment edits or indentation reformatting inside `.tokenme/config.json` from causing gratuitous `# STATE_ROOT` churn while ensuring any effective threshold change is cryptographically detected in `< 2.0 ms`, `STATE_ROOT` binds the **canonicalized non-default override delta** ($\Delta_{\mathrm{cfg}}$):

1. Let $\Delta_{\mathrm{cfg}}$ be the pruned dictionary containing strictly those validated configuration keys whose effective values differ from canonical specification defaults (with order-independent sets `extra_ignore_dirs` and `extra_ignore_patterns` sorted lexicographically and deduplicated, and empty nested sections omitted).
2. **Zero-Churn Default Equivalence ($\Delta_{\mathrm{cfg}} = \emptyset$):** When `.tokenme/config.json` is absent on disk—or present on disk with all values equal to canonical defaults ($\Delta_{\mathrm{cfg}} = \emptyset$)—`STATE_ROOT` uses the exact v2.2 2-part preimage ($B_{\mathrm{agents}}$ = `CanonicalBytes(AGENTS.md)`, $B_{\mathrm{manifest}}$ = `CanonicalBytes(TOKENME_masked.txt)`, $D_{\mathrm{sep}}$ = `b"\n---\n"`):

$$H_{\mathrm{root,default}} = \mathrm{SHA256}\left(B_{\mathrm{agents}} \parallel D_{\mathrm{sep}} \parallel B_{\mathrm{manifest}}\right)_{[0:L_{\mathrm{root}}]}$$

3. **Active Override Coupling ($\Delta_{\mathrm{cfg}} \neq \emptyset$):** When one or more effective overrides differ from canonical defaults, let $C_{\mathrm{cfg}}$ be the UTF-8 bytes of `json.dumps(delta_cfg, sort_keys=True, separators=(",", ":"), ensure_ascii=True)`. The root `TOKENME.txt` Merkle preimage binds $C_{\mathrm{cfg}}$ between $B_{\mathrm{agents}}$ and $B_{\mathrm{manifest}}$:

$$H_{\mathrm{root,cfg}} = \mathrm{SHA256}\left(B_{\mathrm{agents}} \parallel D_{\mathrm{sep}} \parallel C_{\mathrm{cfg}} \parallel D_{\mathrm{sep}} \parallel B_{\mathrm{manifest}}\right)_{[0:L_{\mathrm{root}}]}$$

### 2.6 Git Tracking & Ignore Divergence Safeguards

Because POSIX shell globs (`git add *` with `dotglob` disabled) and overly broad `.gitignore` rules (`.*`) can omit `.tokenme/config.json` from the Git index while local runs still read the file from disk, `tokenme-sync.py` verifies Git index state whenever `.tokenme/config.json` exists and a `.git` worktree is available:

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
    CheckCfg -- "YES" --> ParseJsonc["Strip // JSONC Comments &<br/>Parse via stdlib json.loads()"]

    ParseJsonc --> ValidGate{"Valid v1 Schema,<br/>Allowlist & Tier B Deadbands?"}
    ValidGate -- "FAIL (Unknown Key / Bad Bounds)" --> HaltSchema(["🛑 Exit 2: Fail-Closed Config Error"])
    ValidGate -- "PASS" --> GitProbe{"Git Worktree Present &<br/>Config Ignored or Untracked?"}

    GitProbe -- "YES (Drift Hazard)" --> ModeGate{"Active CLI Mode<br/>is --check?"}
    ModeGate -- "YES (CI / Pre-Commit)" --> HaltGit(["🛑 Exit 1: CONFIG_UNTRACKED_OR_IGNORED"])
    ModeGate -- "NO (Local Sync / Triage)" --> EmitWarn["Emit stderr [WARN: CONFIG_*]<br/>& Merge CLI Flag Overrides"]

    GitProbe -- "NO (Tracked or No .git)" --> MergeCli["Compute Effective Config &<br/>Pruned Non-Default Delta (Δ_cfg)"]
    EmitWarn --> MergeCli
    UseDefaults --> RouteHash{"Is Δ_cfg<br/>Non-Empty?"}
    MergeCli --> RouteHash

    RouteHash -- "NO (Δ_cfg = ∅)" --> HashDef["Seal 2-Part Merkle Preimage<br/>(H_root,default — v2.2 Identical)"]
    RouteHash -- "YES (Δ_cfg != ∅)" --> HashCfg["Bind Canonical JSON C_cfg into<br/>3-Part Merkle Preimage (H_root,cfg)"]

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

### 2.7 Reference `.tokenme/config.json` Schema (`config_version: 1`)

Every section and leaf key is optional; repositories declare only the specific parameters being overridden:

```jsonc
{
  // Optional IDE JSON Schema pointer (explicitly permitted no-op metadata key)
  "$schema": "[https://raw.githubusercontent.com/endean-eng/tokenme/main/docs/schema/config.v1.json](https://raw.githubusercontent.com/endean-eng/tokenme/main/docs/schema/config.v1.json)",
  "config_version": 1,

  // Tier A: Sharding, Hop-Relaxation & Root Ejection Thresholds
  "sharding": {
    "hop0_split_tokens": 1500,
    "monolith_max_tokens": 3000,
    "hop_relaxation_alpha": 0.50,
    "shard_max_tokens_cap": 4000,
    "min_split_sections": 2,
    "min_child_viability_ratio": 0.25,
    "root_line_ceiling": 150,
    "single_overflow_ceiling_lines": 250,
    "dir_projected_line_ceiling": 100,
    "shard_trigger_symbols": 75,
    "opaque_shard_count_threshold": 8,
    "opaque_lines_per_asset": 5
  },

  // Tier B: Coupled Hysteresis, Guardband & Triage Efficiency Ratios
  "control_loop": {
    "hysteresis_merge_ratio": 0.35,
    "parent_absorption_ratio": 0.65,
    "hard_byte_guardband": 1.25,
    "diff_efficiency_gate": 0.60
  },

  // Tier A: Discovery, L4 Demotion & Additive Ignore Rules
  "discovery": {
    "max_file_size_kb": 1024,
    "opaque_icon_min_px": 128,
    "l4_flat_pdf_max_pages": 5,
    "l4_flat_pdf_max_mb": 5,
    "l4_native_pdf_max_pages": 15,
    "l4_native_pdf_max_mb": 10,
    "l4_raster_max_mb": 10,
    "adr_dirs": ["docs/adr", "docs/decisions"],
    "extra_ignore_dirs": ["scratch", "raw_captures"],
    "extra_ignore_patterns": ["*.tmp", "*.bak"]
  },

  // Custom Extension-to-Archetype Routing & Budget Overrides
  "archetypes": {
    "extension_map": {
      ".qmd": "SPEC_DOC",
      ".bib": "BUILD_CONFIG",
      ".ris": "BUILD_CONFIG",
      ".r": "DOMAIN_CODE",
      ".schema.json": "DATA_SCHEMA"
    },
    "budgets": {
      // [base_tok, k_factor, max_tok]
      "SPEC_DOC": [25, 12, 95]
    },
    "state_tiers": {
      "L1_ROOT": {
        "purpose_max_bytes": 360,
        "topology_min_edges": 3,
        "topology_max_edges": 6,
        "topology_max_bytes": 504
      }
    }
  }
}
```

---

## 3. Rejected Alternatives & Technical Postmortems (DO NOT RE-IMPLEMENT)

* **Rejected Option 1 (Exposing `BYTES_PER_TOKEN_SAFE` / $k_{\mathrm{safe}}$ as a User-Tunable Parameter):**
  * *Postmortem:* Under `ADR-013` and `ADR-016` (`HC-03`), $k_{\mathrm{safe}} = 2.8\text{ B/tok}$ is a conservative UTF-8 byte-to-token unit conversion constant, not a capacity policy knob. Allowing per-repository mutation of $k_{\mathrm{safe}}$ redefines the physical byte size of a "1,500-token shard" across repositories and creates hidden nonlinear coupling with raw byte budgets (`purpose_max_bytes`, `topology_max_bytes`). Operators seeking larger or smaller shards or role summaries achieve transparent, linear control by adjusting token and byte ceilings directly.
* **Rejected Option 2 (TOML `.tokenme/config.toml` or INI `.tokenmerc` Formats):**
  * *Postmortem:* Python's standard-library `tomllib` was introduced in Python 3.11, violating `ADR-006` compatibility across Python 3.9 and 3.10 unless a custom regex TOML parser is maintained inside `tokenme-sync.py`. Conversely, stdlib `configparser` (INI) flattens values into untyped strings, requiring brittle ad-hoc list splitting for nested maps like `archetypes.budgets` and `state_tiers`. Stdlib `json.loads()` preceded by string-literal-safe `//` comment stripping supports full nested typing on Python >= 3.9 with zero extra parser debt.
* **Rejected Option 3 (Hashing Raw `.tokenme/config.json` File Bytes in `STATE_ROOT`):**
  * *Postmortem:* Binding raw `CanonicalBytes(.tokenme/config.json)` into `# STATE_ROOT` invalidates the repository Merkle root whenever a maintainer clarifies an inline `//` engineering comment, reorders JSON keys, or formats whitespace, even though effective compiler thresholds did not change. It also causes a default-valued config file produced via `--dump-config` to diverge from the zero-config `STATE_ROOT`. Hashing canonicalized non-default overrides ($\Delta_{\mathrm{cfg}}$) makes comment edits zero-churn while catching every semantic threshold change.
* **Rejected Option 4 (Silent Range Clamping or Ignoring Unknown Configuration Keys):**
  * *Postmortem:* Silently clamping inverted hysteresis ratios decreases observability by allowing `.tokenme/config.json` on disk to declare one threshold while `tokenme-sync.py` executes another. Similarly, silently ignoring unknown keys allows an older `tokenme-sync.py` binary running against a future `config_version: 2` schema to drop unrecognized sharding directives and write a corrupt shard layout. Failing closed with `Exit 2` guarantees deterministic cross-version behavior.
* **Rejected Option 5 (Replacement Semantics on Ignore Lists Instead of Additive `extra_ignore_*`):**
  * *Postmortem:* Allowing a `"ignore_dirs": ["custom_out"]` override to replace `DEFAULT_IGNORE_DIRS` causes operators who omit `".git"`, `"node_modules"`, or `"__pycache__"` to accidentally index thousands of transient vendor or metadata files. Scoping config keys to additive `extra_ignore_dirs` and `extra_ignore_patterns` preserves core exclusions unconditionally.

---

## 4. Consequences & Engineering Trade-Offs

### Positive
* **Eliminates Script Forking:** Downstream repositories—including non-code research compendiums, wide hardware/firmware monorepos, and compact single-directory tools—can tune sharding curves, `L4` demotion thresholds, and custom file-extension archetypes declaratively while using an unmodified upstream `tokenme-sync.py` binary.
* **Zero Cold-Start Friction or Root Clutter:** Preserves single-command zero-config onboarding (`python tokenme-sync.py --init`) and keeps the top-level directory clean (`README.md`, `AGENTS.md`, `TOKENME.txt`), isolating optional configuration inside `.tokenme/config.json`.
* **Cryptographic CI Parity:** Combining semantic $\Delta_{\mathrm{cfg}}$ `STATE_ROOT` binding with `--check` untracked/gitignored config detection prevents silent multi-machine shard drift in `< 2.0 ms`.

### Negative / Mitigated Risks
* **Agent Config-Tampering Vector:** A coding agent with filesystem write access could attempt to edit `.tokenme/config.json` to silence `[WARN: BUDGET_OVERAGE]` advisories instead of condensing bloated prose.
  * *Mitigation:* `AGENTS.md` explicitly forbids agent mutations inside `.tokenme/`, `ADR-017` advisories remain non-blocking on `--check` (removing the incentive for agents to "fix" CI failures by inflating budgets), and `git diff` / PR review surfaces any `.tokenme/config.json` touch immediately as a single control-plane file change.
* **Slight Increase in Compiler Surface Area:** Adds ~110–140 lines of schema validation, longest-suffix extension lookup, and Git tracking probe logic to `tokenme-sync.py`.
  * *Mitigation:* Implemented purely with already-imported Python >= 3.9 stdlib modules (`json`, `subprocess`, `hashlib`, `pathlib`) with zero impact on cold-scan asymptotic runtime.
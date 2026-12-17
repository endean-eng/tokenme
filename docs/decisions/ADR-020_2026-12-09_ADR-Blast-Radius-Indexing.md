# ADR-020: Hybrid ADR Blast-Radius Indexing and Hash-Locked Hydration Fallback

* **Status:** Implemented
* **Date:** 2026-12-09
* **Author:** Elijah N. Dean, BSME (`endean-eng` / Dean Innovative Design LLC)
* **Target Specification:** `TOKENME` v2.4 & `tokenme-sync.py` (v2.4.0)
* **Supersedes / Refines:** Preserves ADR-001 (Repository Context Triad), ADR-006 (Python >= 3.9 Zero-Dependency Stdlib CLI), and ADR-013 (`k_safe = 2.8` UTF-8 Byte Estimator); Extends ADR-008 (Multi-Tier Merkle `STATE_ROOT`), ADR-011 (Archetype & State-Tier Budgets), ADR-015 (`--triage` & `--ack` Control Gates), ADR-017 (Non-Blocking Budget Advisories), ADR-018 (Polyglot Manifest & `GOVERNANCE` Rules), and ADR-019 (Declarative `.tokenme/config.json` Control-Plane Schema)
* **Touchpoints:** `# === [ADRS] ===`, `TOKENME.decisions.txt`, `discover_adr_records()`, `--triage`, `--check`

---

## 1. Context & Problem Statement

Through `TOKENME` v2.3 (`tokenme-sync.py` v2.3.0), Architecture Decision Records located inside `discovery.adr_dirs` (`docs/adr`, `docs/decisions`) bypass `# === [FILES] ===` `SPEC_DOC` role hydration and register as lightweight deterministic inventory records. While this preserves a zero-LLM fast path (`NEEDS_FILL=False`) during routine `--sync` runs, empirical scaling past `15` to `20` ADRs exposes four competing failure modes in how autonomous coding agents discover repository governance:

1. **Cross-Cutting Blindness Under Filename-Slug Routing:** Filename slugs encode an ADR's primary subject rather than its full implementation blast radius. For example, `ADR-019` is slugged `Control-Plane-Directory-and-Config`, yet it alters the `# STATE_ROOT` Merkle preimage whenever non-default overrides exist and introduces a blocking `Exit 1` Git-index gate on `--check`. An agent tasked with refactoring `# STATE_ROOT` or `--check` via filename matching alone will typically open `ADR-008` and `ADR-017` while missing `ADR-019`, risking silent invariant regressions.
2. **Turn-1 Context Exhaustion Under Blind All-ADR Ingestion:** Normative engineering ADRs are already compressed down to coupled invariants, mathematical bounds, and negative constraints, typically weighing `1,500` to `6,000` tokens (`~4,200` to `16,800` UTF-8 bytes) per file. Blindly reading $N$ ADRs on Turn 1 scales linearly with decision history:

$$T_{\mathrm{blind}}(N) = \sum_{i=1}^{N} T_{\mathrm{adr}}(i) \approx N \cdot \bar{T}_{\mathrm{adr}}$$

   At $N \ge 20$, blind ingestion routinely consumes `35,000` to `75,000` tokens prior to inspecting target source code, eroding `TOKENME` cold-start token efficiency and degrading multi-needle recall across superseded or dormant rules.
3. **False Epistemic Sufficiency ("CliffNotes Bluff") Under Prose Summarization:** Hydrating `30` to `50` token natural-language summaries of ADR *conclusions* into `TOKENME.txt` (treating ADRs like standard `SPEC_DOC` prose) incentivizes tool-minimizing coding agents to treat the manifest summary as sufficient and skip opening the full ADR. Any summary short enough to fit Turn-1 root budgets strips coupled boundary inequalities and Section 3 Rejected Alternatives ("Tombstones"), increasing the likelihood that an agent re-implements a previously rejected design.
4. **First-Party Determinism vs. Third-Party Ecosystem Heterogeneity:** First-party or greenfield repositories can enforce a standardized `* **Touchpoints:**` header field so `tokenme-sync.py` populates blast-radius routing deterministically with zero LLM calls. Conversely, external repositories adopting `TOKENME` frequently contain legacy freeform Markdown memos, classic Nygard ADRs (`## Status`), or MADR YAML frontmatter records where requiring manual header retrofits across dozens of historical files violates `ADR-006` 60-second cold onboarding.

We require a hybrid ADR indexing architecture (`docs/decisions/ADR-020_2026-12-09_Hybrid-ADR-Blast-Radius-Indexing-And-Hydration-Fallback.md`) that separates **blast-radius routing coordinates** from **normative rule prose**, executes on a deterministic zero-LLM fast path when structured headers exist, falls back to hash-locked agent coordinate hydration for unformatted third-party ADRs, and prevents large ADR suites from overflowing `root_line_ceiling`.

---

## 2. Decision & Governing Mechanics

We replace slug-only ADR listing with a 5-column **Blast-Radius & Lineage Index** (`# === [ADRS] ===`) backed by a two-tier extraction cascade, touchpoint-stripped full-text hashing, lexical anti-prose validation, and threshold-triggered modality ejection into `TOKENME.decisions.txt`.

### 2.1 Canonical `# === [ADRS] ===` Pipe-Table Schema & Coordinate Separation

Every file discovered inside configured `discovery.adr_dirs` compiles into a 5-column pipe-delimited record separating lifecycle status, decision-graph lineage, and repository touchpoints from rule conclusions:

| Column | Format / Enum | Architectural Role & Routing Semantics |
| :--- | :--- | :--- |
| `path` | Relative POSIX path | Canonical file coordinate (e.g., `docs/decisions/ADR-019_...md`). |
| `hash_8hex` | `8`-char lowercase hex | Truncated SHA-256 of normalized ADR text excluding the `Touchpoints` metadata line (`Section 2.3`). |
| `status` | `Proposed` \| `Accepted` \| `Implemented` \| `Superseded` \| `Deprecated` \| `Unknown` | Canonical lifecycle state governing active enforcement vs. compaction (`Section 2.5`). |
| `lineage` | Compact edge tokens or `-` | Semicolon-grouped directed edges (`Ext:008,019;Pres:001,006`, `Sup:004`, `SupBy:019`) or `-` if foundational. |
| `touchpoints` | Comma-separated noun coordinates | Bounded (`<= 140 B`) list of files, globs, symbols, CLI flags, or subsystem identifiers governed by the ADR—carrying **zero normative prose**. |

1. **Optional 6th Metadata Bullet for First-Party ADRs:** To enable deterministic zero-LLM extraction without mutating historical ADR decision bodies, the canonical preamble metadata block is extended with an optional 6th bullet immediately following `* **Supersedes / Refines:**`:
   * `* **Touchpoints:** \`.tokenme/config.json\`, \`STATE_ROOT\`, \`classify_archetype()\`, \`--check\`, \`--dump-config\``
2. **Forced-Read Epistemic Contract:** `AGENTS.md` mandates that `# === [ADRS] ===` serves strictly as a blast-radius routing table. Whenever a task touches a file path, function/class symbol, CLI flag, manifest section, or parent ADR listed in an active (`Proposed`, `Accepted`, or `Implemented`) row's `touchpoints` or `lineage`, the agent MUST execute a full read of that ADR file before proposing or writing mutations.

### 2.2 Two-Tier Extraction Cascade & Strict Header Precedence

During `tokenme-sync.py --sync`, each ADR file passes through a deterministic stdlib multi-dialect header scraper (**Tier 1**) before evaluating the hash-locked agent hydration fallback (**Tier 2**):

1. **Tier 1 — Deterministic Multi-Dialect Header Scraper (Zero LLM, `NEEDS_FILL=False`):**
   `tokenme-sync.py` inspects the leading header window (up to the first `40` lines or first `## ` H2 body section, plus `## Status` for Nygard files) across three common Markdown conventions using standard-library regex and line parsing:
   * **Dialect A (Markdown Metadata Bullets):** Extracts `* **Status:**`, `* **Supersedes / Refines:**`, and `* **Touchpoints:**` ( stripping inline backticks around individual coordinate tokens).
   * **Dialect B (YAML / MADR Frontmatter):** Extracts `status:`, `supersedes:` / `extends:` / `refines:`, and `touchpoints:` (supporting inline bracketed arrays `[a, b]` or indented `- item` lists) within leading `---` YAML delimiters.
   * **Dialect C (Classic Nygard Heading & Prose Lineage):** Extracts lifecycle status and `Superseded by ...` pointers from the first non-empty paragraph under `## Status`, and scrapes normalized `(?:ADR|DEC)-?\d+` lineage tokens paired with `Supersedes`, `Superseded by`, `Extends`, `Refines`, `Amends`, or `Preserves` keywords.
2. **Tier 2 — Hash-Locked Agent Hydration Fallback (Third-Party & Legacy ADRs):**
   Invoked **only** when Tier 1 returns an empty `touchpoints` set (or `status == "Unknown"`):
   * **Cache Hit (Unchanged File):** If the existing manifest (`TOKENME.txt` or `TOKENME.decisions.txt`) already contains a valid, placeholder-free row for `path` whose `hash_8hex` matches the current file's touchpoint-stripped hash $H_{\mathrm{adr}}$, `--sync` preserves the cached `status`, `lineage`, and `touchpoints` verbatim (`NEEDS_FILL=False`).
   * **Cold Discovery (Missing Touchpoints & No Prior Row):** `--sync` writes `[AGENT_POPULATE_TOUCHPOINTS]` in `touchpoints` (alongside any deterministically scraped `status` and `lineage`, or `Unknown` / `-`) and emits `# [BOOTSTRAP_REQUIRED: ADR_TOUCHPOINTS]`, signaling `/hydrate` (`NEEDS_FILL=True`) to extract noun-only coordinates once.
   * **Body Drift on Unformatted ADR (`--triage` Integration):** If an existing agent-hydrated ADR's $H_{\mathrm{adr}}$ changes while explicit `Touchpoints` remain absent from the `.md` header, `--sync` retains the prior `touchpoints` string, records the updated hash state as unacknowledged drift, and surfaces the file in `python tokenme-sync.py --triage` (`[ADR_DRIFT]`). In accordance with `ADR-015`, the maintainer or `docs-maintainer` either updates `touchpoints` if the blast radius shifted or runs `python tokenme-sync.py --ack <adr_path>` if the edit was non-structural (such as a typo correction).
3. **Strict Header Precedence Invariant (Split-Brain Prevention):**
   Non-empty `Touchpoints` parsed from the `.md` file in Tier 1 act as the authoritative single source of truth and unconditionally overwrite any cached manifest `touchpoints` cell on `--sync`. `tokenme-sync.py` NEVER writes back into `.md` ADR files on disk.

```mermaid
%%{init: {'theme': 'base', 'flowchart': {'wrappingWidth': 380, 'nodeSpacing': 35, 'rankSpacing': 42, 'curve': 'basis'}, 'themeVariables': { 'primaryColor': '#1e293b', 'primaryTextColor': '#f8fafc', 'primaryBorderColor': '#64748b', 'lineColor': '#94a3b8', 'edgeLabelBackground': '#1e293b', 'fontFamily': 'Consolas, monospace', 'fontSize': '15px'}}}%%
flowchart TB
    Start(["💡 tokenme-sync.py Scans ADR in discovery.adr_dirs"]) --> StripHash["Compute Touchpoint-Stripped<br/>Normalized Full-Text Hash (H_adr)"]
    StripHash --> Scrape["Run Tier 1 Stdlib Multi-Dialect Scraper<br/>(Bullets / YAML Frontmatter / Nygard ## Status)"]

    Scrape --> ActiveGate{"Effective Status is<br/>Superseded or Deprecated?"}
    ActiveGate -- "YES (Inactive Rule)" --> CompactRow["Collapse Touchpoints to [INACTIVE]<br/>or [INACTIVE -> ADR-NNN]"]

    ActiveGate -- "NO (Active ADR)" --> HasHeaderTP{"Explicit Touchpoints<br/>Found in ADR Header?"}
    HasHeaderTP -- "YES (Tier 1 Deterministic)" --> WriteDet["Authoritative Header Overwrite<br/>(NEEDS_FILL=False)"]

    HasHeaderTP -- "NO (Tier 2 Fallback)" --> CacheMatch{"Cached Manifest Row Exists<br/>& Matches H_adr?"}
    CacheMatch -- "YES (Hash-Locked Hit)" --> KeepCache["Preserve Hydrated Coordinates<br/>(Fast Path | NEEDS_FILL=False)"]
    CacheMatch -- "NO (New or Edited Body)" --> PriorRow{"Prior Hydrated Row<br/>Exists in Manifest?"}

    PriorRow -- "NO (Cold Init / New Unformatted ADR)" --> EmitStub["Emit [AGENT_POPULATE_TOUCHPOINTS]<br/>(Slow Path | NEEDS_FILL=True)"]
    PriorRow -- "YES (Body Mutated)" --> QueueTriage["Retain Coordinates & Flag [ADR_DRIFT]<br/>in --triage (Update or --ack)"]

    CompactRow --> ValidateGate{"Mode is --check?<br/>Verify Coordinate Grammar"}
    WriteDet --> ValidateGate
    KeepCache --> ValidateGate
    QueueTriage --> ValidateGate
    EmitStub --> ValidateGate

    ValidateGate -- "FAIL (Placeholder / Prose Clause / Drift)" --> Halt(["🛑 Exit 1: ADR_TOUCHPOINT_GRAMMAR or DRIFT"])
    ValidateGate -- "PASS (or --sync Mode)" --> ShardGate{"Active / Total ADR Count<br/>Exceeds Ejection Threshold?"}

    ShardGate -- "NO (Compact Suite)" --> InlineRoot["Render # === [ADRS] === Inline<br/>in Root TOKENME.txt"]
    ShardGate -- "YES (Large Suite)" --> EjectShard["Eject Full Table to TOKENME.decisions.txt<br/>& Leave L1 Pointer in Root TOKENME.txt"]

    InlineRoot ==> Done(["🚀 Seal Merkle STATE_ROOT"])
    EjectShard ==> Done

    style Start fill:#0f172a,stroke:#38bdf8,stroke-width:2px,color:#f8fafc
    style Done fill:#064e3b,stroke:#10b981,stroke-width:2px,color:#ecfdf5
    style Halt fill:#450a0a,stroke:#ef4444,stroke-width:2px,color:#fef2f2
    style ActiveGate fill:#2e2310,stroke:#f59e0b,stroke-width:2px,color:#fde68a
    style HasHeaderTP fill:#2e2310,stroke:#f59e0b,stroke-width:2px,color:#fde68a
    style CacheMatch fill:#2e2310,stroke:#f59e0b,stroke-width:2px,color:#fde68a
    style PriorRow fill:#2e2310,stroke:#f59e0b,stroke-width:2px,color:#fde68a
    style ValidateGate fill:#2e2310,stroke:#f59e0b,stroke-width:2px,color:#fde68a
    style ShardGate fill:#2e2310,stroke:#f59e0b,stroke-width:2px,color:#fde68a
```

### 2.3 Touchpoint-Stripped Full-Text Normalization Hashing (`hash_8hex`)

Unlike general documentation (`SPEC_DOC`), where prose refinements beneath stable headings safely auto-acknowledge via heading-skeleton `struct_6hex` hashing, changing a single comparison operator (`<=` to `<`), constant ceiling, or Section 3 Tombstone inside an ADR alters repository law without changing Markdown section headings.

1. **Governance-Grade Full-Text Sensitivity:** ADR content hashes MUST evaluate normalized UTF-8 full text (`CRLF -> LF`, trailing line whitespace stripped, matching `GOVERNANCE` sensitivity under `ADR-018`) rather than Markdown heading skeletons.
2. **Preimage Exclusion of the `Touchpoints` Declaration ($B_{\mathrm{strip}}$):** Prior to computing `hash_8hex`, the normalizer strips strictly the header `Touchpoints` metadata bullet (Dialect A) or `touchpoints:` key/list block (Dialect B), yielding stripped byte sequence $B_{\mathrm{strip}}$:

$$H_{\mathrm{adr}} = \mathrm{SHA256}\left(B_{\mathrm{strip}}\right)_{[0:8]}$$

   Excluding the `Touchpoints` metadata line from $B_{\mathrm{strip}}$ allows maintainers to add or refine blast-radius tags inside existing ADR headers without mutating the decision's content hash or creating circular self-invalidation, while full manifest integrity remains cryptographically bound into `# STATE_ROOT` (`ADR-008`, `ADR-019`).

### 2.4 Coordinate-Tag Anti-Prose Grammar Gate (`--check` Enforcement)

To prevent LLM fallback hydration (or human authors) from smuggling natural-language rule summaries into `touchpoints`—which reintroduces False Epistemic Sufficiency—`python tokenme-sync.py --check` enforces a deterministic lexical grammar gate on every active ADR row:

1. **Byte & Item-Arity Bounds:**
   * Total UTF-8 length of the `touchpoints` cell MUST NOT exceed `140` bytes (`50` token-equivalents at $k_{\mathrm{safe}} = 2.8$, configurable via `.tokenme/config.json` key `discovery.adr_touchpoints_max_bytes` within `[48, 280]`).
   * The cell MUST parse into `1` to `8` comma-separated non-empty coordinate items, where each trimmed item is `<= 48` UTF-8 bytes and contains at most `3` whitespace-separated tokens.
2. **Lexical Anti-Prose Prohibitions (`Exit 1` on `--check`):**
   * **Zero Unfilled Stubs:** `[AGENT_POPULATE_TOUCHPOINTS]` or empty `-` on an active ADR fails `--check` with `[FAIL: UNFILLED_ADR_TOUCHPOINTS]`.
   * **Zero Sentence Punctuation:** Any sentence-ending period (`. ` or trailing `.`), semicolon (`;`), or colon (`:`) inside `touchpoints` fails `--check` with `[FAIL: ADR_TOUCHPOINT_GRAMMAR]` (dots inside file paths, extensions, or dotted symbols such as `.tokenme/config.json` or `sys.exit` contain no trailing whitespace and remain valid).
   * **Leading Finite-Verb Summary Rejection:** Any coordinate item beginning with a case-insensitive summary verb stem (`adds `, `uses `, `defines `, `enforces `, `replaces `, `implements `, `allows `, `prevents `, `requires `, `introduces `, `removes `, `updates `) fails `--check` with `[FAIL: ADR_TOUCHPOINT_PROSE_DETECTED]`.

> [!IMPORTANT]
> **Routing Nouns Only, Never Rule Verbs:** A valid `touchpoints` cell names *where* an ADR applies (`.tokenme/config.json, STATE_ROOT, classify_archetype, --check`), never *what* it decides. Because the coordinate cell provides zero normative direction, a matching agent cannot infer the rule without opening the ADR file.

### 2.5 Superseded Compaction & `TOKENME.decisions.txt` Modality Shard Ejection

To prevent repositories with multi-year decision logs (`30` to `100+` ADRs) from starving source-code routing inside root `TOKENME.txt` (`root_line_ceiling = 150` default under `ADR-019`), `# === [ADRS] ===` applies two deterministic scaling mechanisms:

1. **Automatic Compaction of Inactive ADRs:** Whenever an ADR's effective `status` resolves to `Superseded` or `Deprecated`, `tokenme-sync.py` omits its coordinate list and emits `[INACTIVE -> ADR-<NNN>]` (when a `SupBy` target is known) or `[INACTIVE]`. This cuts inactive row weight by `~60%` and prevents agents from matching obsolete touchpoints.
2. **Hysteresis-Gated Modality Ejection (`TOKENME.decisions.txt`):**
   * Let $N_{\mathrm{split}}$ be `sharding.adr_shard_count_threshold` (default `20`, configurable in `.tokenme/config.json` within `[5, 100]`).
   * **Forward Split Trigger (`--sync`):** When total indexed ADRs exceed $N_{\mathrm{split}}$ (`> 20`), OR when `# === [ADRS] ===` exceeds `30%` of `root_line_ceiling` while total root lines breach `root_line_ceiling`, Pass 2 ejects the complete `# === [ADRS] ===` table into a dedicated L2 modality shard (`TOKENME.decisions.txt`, analogous to `TOKENME.assets.txt`).
   * **Root L1 Mount & Active-Proposal Pinning:** When `TOKENME.decisions.txt` is active, root `TOKENME.txt` replaces the full table with a 1-line L2 shard pointer summarizing total/active counts plus inline rows strictly for any `Proposed` ADRs currently under active worktree review.
   * **Reverse Coalescing Deadband (`--compact`):** In accordance with `ADR-019` Tier B anti-oscillation discipline, `TOKENME.decisions.txt` merges back into root `TOKENME.txt` during `--compact` only when total ADR count falls at or below the hysteresis merge floor:

$$N_{\mathrm{merge}} = \left\lfloor 0.65 \cdot N_{\mathrm{split}} \right\rfloor$$

   At the default $N_{\mathrm{split}} = 20$, `TOKENME.decisions.txt` spawns at `21` ADRs and coalesces back into root only at `<= 13` ADRs, preventing split-merge oscillation around threshold boundaries.

### 2.6 Additive `.tokenme/config.json` (`config_version: 1`) Schema Keys & Reference Output

Two optional leaf keys are added to the `ADR-019` `config_version: 1` schema allowlist under their existing sections (retaining zero-config defaults when omitted):

```jsonc
{
  "config_version": 1,
  "sharding": {
    // Eject # === [ADRS] === to TOKENME.decisions.txt when total ADRs > 20 (valid: 5..100)
    "adr_shard_count_threshold": 20
  },
  "discovery": {
    // Maximum UTF-8 byte budget for an active ADR touchpoints cell (valid: 48..280)
    "adr_touchpoints_max_bytes": 140
  }
}
```

Both first-party deterministic extraction and third-party hash-locked fallback compile into the unified `# === [ADRS] ===` representation:

```text
# === [ADRS] ===
# path | hash_8hex | status | lineage | touchpoints
docs/decisions/ADR-020_2026-12-09_Hybrid-ADR-Blast-Radius-Indexing-And-Hydration-Fallback.md | 4e81c9b2 | Proposed | Ext:008,011,015,017,018,019;Pres:001,006,013 | # === [ADRS] ===, TOKENME.decisions.txt, discovery.adr_dirs, --triage, --check
docs/decisions/ADR-019_2026-12-09_Control-Plane-Directory-and-Config.md | a94f1c02 | Proposed | Ext:008,009,011,012,015,017,018;Pres:001,006,013 | .tokenme/config.json, STATE_ROOT, classify_archetype, --check, --dump-config
docs/adr/0007-legacy-jwt-rotation.md | 7bc13e89 | Accepted | Sup:0003 | src/auth/jwt.py, middleware/session.py, AUTH_ROTATION_TTL
docs/adr/0003-initial-cookie-sessions.md | 31d08a44 | Superseded | SupBy:0007 | [INACTIVE -> ADR-0007]
```

---

## 3. Rejected Alternatives & Technical Postmortems (DO NOT RE-IMPLEMENT)

* **Rejected Option 1 (LLM-Hydrated Natural-Language Summaries of ADR Conclusions):**
  * *Postmortem:* Treating ADRs like standard `SPEC_DOC` files and hydrating `35` to `60` token prose summaries of *what the ADR decided* creates severe False Epistemic Sufficiency. Tool-minimizing agents frequently rely on descriptive summaries instead of executing `read_file` on the full ADR, causing them to miss coupled numerical constraints (such as `ADR-019` hysteresis deadbands) and Section 3 Rejected Alternatives. Indexing strictly *blast-radius nouns* yields zero actionable rule prose, forcing a full file read whenever a coordinate matches.
* **Rejected Option 2 (Mandatory Strict Header Formatting Without Agent Fallback):**
  * *Postmortem:* Requiring every ADR in `discovery.adr_dirs` to contain an explicit `* **Touchpoints:**` header bullet (and failing `--check` when absent from the `.md` file) breaks `ADR-006` frictionless adoption for external repositories with legacy Nygard or freeform ADR suites, forcing invasive edits across historical records. Pairing deterministic multi-dialect header scraping with a hash-locked manifest fallback gives disciplined repositories permanent `NEEDS_FILL=False` execution while supporting zero-touch historical files in third-party codebases.
* **Rejected Option 3 (Heading-Skeleton `struct_6hex` Hashing for ADR Drift Detection):**
  * *Postmortem:* Reusing `SPEC_DOC` Markdown heading-skeleton hashes allows substantive mutations inside an existing ADR section—such as changing an inequality bound, exit code, or Tombstone postmortem—to Zero-Touch Auto-Ack without flagging `--triage` on agent-hydrated rows. Normalized full-text hashing (with only the `Touchpoints` declaration line stripped) catches every substantive governance edit while keeping header tag tuning churn-free.
* **Rejected Option 4 (Auto-Injecting Hydrated `Touchpoints` Back Into `.md` Source Files or Manifest-Over-Header Precedence):**
  * *Postmortem:* Having `tokenme-sync.py` or `/hydrate` mutate third-party `.md` ADR files on disk to insert metadata headers violates non-destructive indexer boundaries and contaminates `git blame` history on ratified decision logs. Conversely, allowing cached manifest cells to override newly added `.md` header tags causes split-brain divergence. Enforcing read-only `.md` scraping with strict `Header > Cached Manifest > Hydration Stub` precedence preserves source immutability and deterministic multi-machine convergence.
* **Rejected Option 5 (Coupling Sidecar `--leaf-len` Default `6` Into `discover_adr_records()`):**
  * *Postmortem:* `DEFAULT_LEAF_HASH_LEN = 6` governs `.l3.txt` sidecars and is passed explicitly by callers verifying 6-hex sidecars alongside 8-hex CLI-synced ADR rows. Coupling the `6`-hex sidecar default into `discover_adr_records()` truncates `hash_8hex` or causes `6`-vs-`8` mismatch errors during `--check`. Decoupling `DEFAULT_ADR_HASH_LEN = 8` from `DEFAULT_LEAF_HASH_LEN = 6` via `_resolve_adr_hash_len()` preserves both contracts.
* **Rejected Option 6 (H2-Only Preamble Boundary & Fatal-Marker Bootstrap Routing):**
  * *Postmortem:* Historical ADRs such as `ADR-007` open Section 1 with an H3 heading (`### 1.`) rather than `## 1.`, so an H2-only boundary leaks body lines into the preamble window. Similarly, routing `# [BOOTSTRAP_REQUIRED: ADR_TOUCHPOINTS` through the fatal `Exit 2` marker scanner swallows the `# === [ADRS] ===` table and returns `Exit 2` instead of `Exit 1`. Scoping the preamble to `^#{2,3}\s+(?!Status\b)` and short-circuiting `ADR_TOUCHPOINTS` to `Exit 1` (`UNFILLED_ADR_TOUCHPOINTS`) resolves both traps.

---

## 4. Consequences & Engineering Trade-Offs

### Positive
* **Preserves `NEEDS_FILL=False` Fast Path for Structured Repositories:** First-party repositories declaring `* **Touchpoints:**` (or YAML `touchpoints:`) compile `# === [ADRS] ===` in milliseconds using pure Python >= 3.9 stdlib parsing with zero LLM hydration passes.
* **Zero-Rewrite Third-Party Cold Onboarding:** External repositories with unstructured or Nygard ADRs incur only a one-time coordinate hydration pass during initial `/hydrate`, after which immutable historical ADRs stay hash-locked on the fast path indefinitely.
* **High-Recall Cross-Cutting Routing Without Tombstone Bluffing:** Replaces `35,000+` token blind ADR reads and brittle slug guessing with `~15` to `35` tokens per active ADR while structurally compelling full-text reads on matched touchpoints.
* **Bounded Root Manifest Footprint:** Inactive compaction and hysteresis-gated `TOKENME.decisions.txt` ejection keep root `TOKENME.txt` well within `root_line_ceiling` even in repositories exceeding `50+` historical ADRs.

### Negative / Mitigated Risks
* **Incomplete Coordinate Coverage (False-Negative Routing Risk):** If a human author or fallback hydrator omits a secondary touched symbol or CLI flag from `touchpoints`, an agent modifying that secondary target may fail to match the ADR.
  * *Mitigation:* Combining `lineage` edges (`Ext:` / `Sup:`) with `touchpoints` allows transitive lookup from foundational ADRs (such as `ADR-008` -> `Ext:008` on `ADR-019`), and `/hydrate` bootstrap headers explicitly instruct `docs-maintainer` to extract concrete file paths, function/variable identifiers, config keys, and CLI flags referenced in Section 2.
* **Freeform Third-Party Status / Lineage Ambiguity:** Unstructured decision memos lacking standard `Status` labels or numbered `ADR-NNN` filenames may resolve `status` to `Unknown` and `lineage` to `-` during Tier 1 scraping.
  * *Mitigation:* `Unknown` rows are treated conservatively as active (never auto-compacted into `[INACTIVE]`) so governance coordinates remain visible until clarified or superseded.
* **Schema Coordination With `ADR-019` (`config_version: 1`):** Exposing `sharding.adr_shard_count_threshold` and `discovery.adr_touchpoints_max_bytes` requires adding both keys to `ADR-019`'s fail-closed `config_version: 1` allowlist prior to or alongside v2.4 release so repositories tuning ADR ejection thresholds do not trigger `Exit 2` unknown-key halts.
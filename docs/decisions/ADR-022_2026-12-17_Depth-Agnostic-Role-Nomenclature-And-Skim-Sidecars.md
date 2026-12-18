# ADR-022: Depth-Agnostic Role Nomenclature, Multi-Stage `*.skim.txt` Sidecar Telescoping, and Atomic `--migrate-v3` Upgrade

* **Status:** Implemented
* **Date:** 2026-12-17
* **Author:** Elijah N. Dean, BSME (`endean-eng` / Dean Innovative Design LLC)
* **Target Specification:** `TOKENME` v3.0 & `tokenme_sync.py` (v3.0.0)
* **Supersedes / Refines:** Preserves ADR-001 (Context Triad), ADR-002 (Plain-Text `.txt` Extension & `[L1-Ln]` Line Coordinates), ADR-006 (Zero-Dependency Stdlib CLI), ADR-008 (Merkle `STATE_ROOT`), and ADR-012 (Hop-Distance Sharding); Extends ADR-003 (Hierarchical Sharding), ADR-009 (Opaque Asset Sidecars), ADR-019 (Control-Plane Config), and ADR-020 (Blast-Radius Indexing)
* **Touchpoints:** `STATE_TIERS`, `*.skim.txt`, `PAYLOAD_HASH`, `[INLINE_ASSET]`, `[COLD_PAYLOAD]`, `--migrate-v3`, `.tokenme/config.json`

---

## 1. Context & Problem Statement

In `TOKENME` v2.x (`ADR-003`, `ADR-009`, `ADR-012`, `ADR-016`), numeric `L` prefixes (`L1_MONO`, `L1_ROOT`, `L2_SHARD`, `[OPAQUE_L3]`, `*.l3.txt`, `[L4_DEMOTED]`, `L4_SOURCE_HASH`, `# L2_DECISIONS_SHARD:`) and topological directory hop depth $d \in \{0, 1, 2, \dots, N\}$ track two orthogonal architectural axes: **representation density** versus **directory traversal depth**.

In shallow single-hop repositories, `L`-tiers and hop depth $d$ appear coincidentally aligned (`d = 0` at `L1_ROOT`, `d = 1` at `L2_SHARD`, sidecar at `L3`, cold binary at `L4`). As repositories scale into multi-hop monorepos and dense engineering archives, three structural defects emerge:

1. **Axis Conflation at Hop Depth $d \ge 2$:** When a repository shards multiple directories deep ($d = 0 \to 1 \to 2 \to 3$), a demoted binary asset at a leaf shard sits 4 or 5 hops from the root router while carrying an `.l3.txt` suffix and `[L4_DEMOTED]` tag. Numbering both axes causes human maintainers and cold coding agents to conflate format tiering with tree depth.
2. **The Fixed-Rung Ceiling on Multi-Stage Sidecar Telescoping:** Massive opaque engineering artifacts--such as 1,200-page scanned equipment service manuals, regulatory dossiers, or multi-sheet technical workbooks--cannot map chapter-level coordinate tables, pinouts, and OCR extracts inside a single compact sidecar without breaching Turn-2 context budgets. Telescoping a primary table-of-contents sidecar into chapter- or subsystem-level sub-sidecars (`Master Sidecar -> Sub-Sidecar -> Cold Binary Slice`) breaks a rigid four-rung `L1`--`L4` numeric ladder.
3. **Uncoupled Sidecar Body Edits in `# === [FILES] ===`:** Under v2.x, `[L4_DEMOTED]` rows in `# === [FILES] ===` recorded only the 8-hex prefix of the binary `L4_SOURCE_HASH` in Column 3, allowing text edits inside a `.l3.txt` sidecar to leave `# === [FILES] ===` and root `# STATE_ROOT` unchanged unless binary bytes also mutated.

## 2. Decision & Governing Mechanics

`TOKENME` v3.0 retires numeric `L0`--`L4` identifiers across all manifest schemas, configuration keys, span tags, and sidecar headers, reserving integer indexing strictly for topological shard hop depth $d$ and multi-stage sidecar stage depth $k$.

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
flowchart TB
    classDef primary fill:#1E293B,stroke:#38BDF8,stroke-width:2px,color:#F8FAFC;
    classDef decision fill:#1E293B,stroke:#F59E0B,stroke-width:2px,color:#F8FAFC;
    classDef reject fill:#1E293B,stroke:#EF4444,stroke-width:2px,color:#F8FAFC;
    classDef store fill:#0F172A,stroke:#38BDF8,stroke-width:2px,color:#F8FAFC;

    Start(["CLI Invocation (TOKENME v3.0)"]):::primary --> ModeGate{"--migrate-v3<br/>Flag Active?"}:::decision

    ModeGate -- "Yes" --> MigrateStep["Atomic v2 -> v3 Upgrade<br/>(*.l3.txt -> *.skim.txt, config_version: 2,<br/>Role Tags & Re-Seal STATE_ROOT)"]:::primary
    MigrateStep --> CleanDone(["Exit 0: Repository Upgraded to v3.0"]):::primary

    ModeGate -- "No" --> LegacyGate{"Legacy v2 Tokens, *.l3.txt,<br/>or config_version: 1 Found?"}:::decision
    LegacyGate -- "Yes" --> FailLegacy(["Exit 2: Prompt tokenme --migrate-v3"]):::reject

    LegacyGate -- "No" --> AssetGate{"Opaque Asset Exceeds<br/>cold_* Threshold?"}:::decision
    AssetGate -- "No" --> InlineTag["Classify [INLINE_ASSET]<br/>(Direct Multimodal Slice)"]:::primary
    AssetGate -- "Yes" --> ColdChain[("Classify [COLD_PAYLOAD]<br/>Primary <asset>.skim.txt +<br/>Optional <asset>.<part>.skim.txt")]:::store

    InlineTag --> SealRoot[("Bind Coupled Digest H_skim<br/>into # === [FILES] === & STATE_ROOT")]:::store
    ColdChain --> SealRoot
    SealRoot --> VerifyDone(["Exit 0: Verified v3.0 State"]):::primary
```

### 2.1 Depth-Agnostic Role Vocabulary & `config_version: 2` Control Plane

Every manifest tier, opaque asset span tag, and `.tokenme/config.json` key is named by its functional role independently of hop depth $d$:

| Functional Role | Retired v2.x Identifier | Canonical v3.0 Identifier | Governing Rule |
| :--- | :--- | :--- | :--- |
| Unsharded root manifest | `L1_MONO` | `MONOLITHIC_MANIFEST` | Resides at $d = 0$; single-manifest repository. |
| Sharded root router | `L1_ROOT` | `ROOT_ROUTER` | Resides at $d = 0$; mounts child shards in `# === [SHARDS] ===`. |
| Directory domain shard | `L2_SHARD` | `DOMAIN_SHARD` | Resides at any hop depth $d \ge 1$ under $S_{\mathrm{trigger}}(d)$. |
| Decisions modality pointer | `# L2_DECISIONS_SHARD:` | `# DECISIONS_SHARD:` | Root pointer to `TOKENME.decisions.txt` (`ADR-020`). |
| Inline opaque asset | `[OPAQUE_L3]` | `[INLINE_ASSET]` | Small raster/SVG/PDF summarized inline in `# === [FILES] ===`. |
| Demoted binary payload | `[L4_DEMOTED]` | `[COLD_PAYLOAD]` | Heavy binary paired with co-located `*.skim.txt` sidecar(s). |
| Extractive text sidecar | `*.l3.txt` (`L4_SOURCE_*`) | `*.skim.txt` (`PAYLOAD_*`) | Read-path extractive map; depth-invariant filename. |
| Control-plane binary caps | `config_version: 1` (`l4_*`) | `config_version: 2` (`cold_*`) | `cold_flat_pdf_max_pages`, `cold_raster_max_mb`, etc. |

Line-range span coordinates on text and source code rows (`[L1-L240]`, denoting `Line 1` through `Line 240` per `ADR-002`) denote 1-based line numbers rather than mipmap tiers and remain unchanged.

### 2.2 Extractive `*.skim.txt` Sidecars & Exact Compound-Suffix Isolation

1. **Imperative Read-Path Naming (`*.skim.txt`):** Demoted `[COLD_PAYLOAD]` binaries pair with a co-located `<filename>.<ext>.skim.txt` sidecar (`# TOKENME SKIM SIDECAR`, `# PAYLOAD_FILE:`, `# PAYLOAD_HASH:`, `# PAYLOAD_BYTES:`, `# STATUS:`). Using the imperative read-path verb `skim` signals to cold agents *how* to interact with the heavy payload ("skim this table of contents before slicing the cold binary") while keeping the extractive read-path namespace distinct from opt-in write-path causal constraint sidecars (`*.why.txt`).
2. **Compound-Suffix Scanner & Allowlist Isolation:** Both `DEFAULT_IGNORE_PATTERNS` (which prevents sidecars from double-indexing as standalone `SPEC_DOC` rows in `# === [FILES] ===`) and the sidecar discovery allowlist MUST match the exact compound suffix `*.skim.txt` (never bare `*.txt`), and intercept `*.skim.txt` prior to `archetypes.extension_map` lookup. Credit to Ihor Solomianyi for surfacing this boundary constraint during RFC review: exact compound-suffix matching ensures `requirements.txt`, `CMakeLists.txt`, and plain `.txt` documents are never swept into sidecar rollup or excluded from `# === [FILES] ===`.

### 2.3 Co-Located Multi-Stage Telescoping (`<asset>.<part>.skim.txt`) & Coupled Merkle Rollup

When a massive `[COLD_PAYLOAD]` asset exceeds a single sidecar's practical coordinate density, operators or hydrating agents may partition extractive maps across a primary TOC sidecar $S_0$ (`<asset>.skim.txt`) and $m \ge 1$ co-located child sub-sidecars $S_1, \dots, S_m$ (`<asset>.<part>.skim.txt`, where `<part>` matches `^[A-Za-z0-9_-]+$`):

1. **Longest-Sibling Disambiguation & Bidirectional Pointer Integrity:** Within each directory, `*.skim.txt` files match against sibling non-sidecar filenames in descending filename-length order so `manual.ch01.pdf.skim.txt` binds as the primary sidecar of `manual.ch01.pdf` when `manual.ch01.pdf` exists alongside `manual.pdf`. Every child sub-sidecar declares `# TOKENME SKIM SUB-SIDECAR`, `# PARENT_SKIM_FILE: <rel_primary_skim>`, and `# PAYLOAD_FILE: <rel_asset>`, and must be explicitly referenced inside its parent $S_0$ body (`Exit 2` on `--check` if orphaned or dangling).
2. **Coupled Multi-Stage Digest ($H_{\mathrm{skim}}$):** Let $H_{\mathrm{payload}}$ be the ASCII bytes of the 12-hex streaming binary `PAYLOAD_HASH`, $B_0 = \mathrm{CanonicalBytes}(S_0)$, and $B_1, \dots, B_m$ be the canonical LF-normalized bytes of the lexicographically sorted child sub-sidecars separated by delimiter $D = \texttt{b"\textbackslash n---\textbackslash n"}$:

$$H_{\mathrm{skim}} = \mathrm{SHA256}\left(H_{\mathrm{payload}} \parallel D \parallel B_0 \parallel D \parallel B_1 \parallel \dots \parallel D \parallel B_m\right)$$

The 8-hex prefix of $H_{\mathrm{skim}}$ populates Column 3 (`content_hash`) of the parent `[COLD_PAYLOAD]` row in `# === [FILES] ===` (and `# STATE_ROOT`), ensuring any unsynced edit to the binary payload, the primary `.skim.txt`, or any child `.<part>.skim.txt` sub-sidecar is caught in milliseconds by `tokenme --check` and `tokenme --check --staged`. Unhydrated `<PENDING:` or `# STATUS: UNHYDRATED_STUB` markers inside any primary or child `*.skim.txt` surface as `UNFILLED_BOOTSTRAP` items in `--triage` and fail `--check` with `Exit 2`.

### 2.4 Fail-Closed v2 Detection & Atomic `--migrate-v3` Upgrader

To avoid permanent dual-schema parser branching across v2 and v3 grammars:

1. **Fail-Closed Legacy Detection (`Exit 2`):** Standard CLI modes (`--sync`, `--check`, `--check --staged`, `--triage`, `--ack`, `--compact`, `--override-budget`) fail closed with exit code `2` and an explicit `--migrate-v3` remediation message whenever `# TOKENME_VERSION: 2.x`, `[OPAQUE_L3]`, `[L4_DEMOTED]`, `# L2_DECISIONS_SHARD:`, any non-ignored `*.l3.txt` file, or `.tokenme/config.json` `config_version: 1` / `L1_*` / `l4_*` keys are detected.
2. **Idempotent Atomic Upgrader (`tokenme --migrate-v3`):** Executing `tokenme --migrate-v3` atomically upgrades `.tokenme/config.json` (`config_version: 1 -> 2`, `L1_* -> role tiers`, `l4_* -> cold_*`) preserving JSONC comments and user overrides, renames `*.l3.txt` sidecars to `*.skim.txt` with `PAYLOAD_*` headers, updates legacy `.l3.txt` / v2 tags in `AGENTS.md` and `TOKENME*.txt` shards without triggering spurious `[SIG_DRIFT]`, and re-seals all `# STATE_ROOT` digests (`Exit 0`, idempotent on already-v3 repositories).

## 3. Rejected Alternatives & Technical Postmortems (DO NOT RE-IMPLEMENT)

* **Rejected Option 1 (Dynamic Hop-Indexed Sidecar Extensions `*.l<N>.txt`):**
  * *Postmortem:* Naming sidecar files after their parent directory's current shard hop depth (for example, renaming `manual.pdf.l3.txt` to `manual.pdf.l4.txt` when an ancestor directory splits) couples static asset filenames to dynamic directory sharding thresholds. Every forward shard split or `--compact` merge would force `git mv` renames across untouched binary sidecars, polluting Git history and breaking external references.
* **Rejected Option 2 (Sub-Indexed Numeric Mipmap Labels `L3.1` / `*.l3a.txt`):**
  * *Postmortem:* Preserving `*.l3.txt` and `[L4_DEMOTED]` with dot-indexed sub-tiers (`*.l3.1.txt`) avoids a v2-to-v3 filename migration at the cost of permanently entrenching the `L`-tier versus hop-depth $d$ cognitive collision across deep monorepos and multi-stage manuals.
* **Rejected Option 3 (Bare `*.txt` Suffix Matching in Sidecar Allowlists or Ignore Globs):**
  * *Postmortem:* Matching bare `*.txt` instead of the exact compound suffix `*.skim.txt` sweeps `requirements.txt`, `CMakeLists.txt`, `TOKENME*.txt`, and plain-text documentation into sidecar verification or hides legitimate repository text files from `# === [FILES] ===`.
* **Rejected Option 4 (Indefinite Dual-Read Support for v2 `*.l3.txt` and `config_version: 1`):**
  * *Postmortem:* Supporting both v2 and v3 schemas indefinitely doubles regex, config-allowlist, and `--check --staged` surface area and permits mixed-state repositories containing both `*.l3.txt` and `*.skim.txt` sidecars. Failing closed (`Exit 2`) alongside a one-command `--migrate-v3` upgrader transitions existing repositories cleanly while keeping steady-state v3.0 validation single-path.
* **Rejected Option 5 (Eager Cold-Payload Stub Materialization Before Legacy v2 Guard in `main()`):**
  * *Postmortem:* Writing `*.skim.txt` stubs to disk during `scan_repository()` before `_detect_legacy_v2_artifacts()` runs creates `manual.pdf.skim.txt` alongside an un-migrated `manual.pdf.l3.txt` when a user runs `--sync` on a v2 repository, tripping the `--migrate-v3` collision guard on subsequent migration. `main()` must run `scan_repository(..., dry_run=True)` while the legacy guard is active and flush pending `*.skim.txt` stubs only after `_detect_legacy_v2_artifacts()` passes.
* **Rejected Option 6 (Whole-Shard Substring Scanning in `_detect_legacy_v2_artifacts()`):**
  * *Postmortem:* Unanchored substring checks (`"*.l3.txt" in text` or `"[OPAQUE_L3]" in text`) falsely trigger `[V3 MIGRATION REQUIRED] Exit 2` on already-migrated v3.0 repositories because `TOKENME.decisions.txt` (`ADR-009` touchpoints) and `# === [FILES] ===` Column 5 prose legitimately cite historical v2 identifiers. Legacy v2 detection must anchor strictly to `# TOKENME_VERSION: 2.`, `# L2_DECISIONS_SHARD:`, Column 1 `Path & Span` cells, and live `*.l3.txt` files on disk.
* **Rejected Option 7 (Unacknowledged `AGENTS.md` Mutation Inside `run_migrate_v3()`):**
  * *Postmortem:* Because `AGENTS.md` classifies as `GOVERNANCE` (`ADR-018`), `struct_sig` hashes full normalized text. Rewriting `.l3.txt` to `.skim.txt` and `v2.x` to `v3.0` inside `AGENTS.md` during `--migrate-v3` shifts `AGENTS.md`'s `struct_sig` and injects `[SIG_DRIFT]` into `TOKENME.txt` and `[TOPOLOGY]` edges unless `run_migrate_v3()` auto-acknowledges `AGENTS.md` (when no prior `[SIG_DRIFT:]` existed) and re-locks `[TOPOLOGY]` edges touching `AGENTS.md`.
* **Rejected Option 8 (Suppressing `content_hash`-Only Drift on Sidecar-Coupled Opaque Rows in `run_triage_dispatcher()`):**
  * *Postmortem:* Unlike text/code files where `content_hash` drift with unchanged `struct_sig` represents a comment-only edit eligible for Zero-Touch Auto-Ack, editing `<asset>.skim.txt` or `<asset>.<part>.skim.txt` mutates the coupled `rec.content_hash` on `[COLD_PAYLOAD]` rows without changing `rec.struct_sig`. `run_triage_dispatcher()` must treat `h_row.content_hash != rec.content_hash` as live drift whenever `rec.is_opaque` is true.

## 4. Consequences & Engineering Trade-Offs

### Positive

* **Orthogonal Mental & Machine Axes:** Integer indices in `TOKENME` v3.0 refer unambiguously to hop depth $d$ (or sidecar stage $k$), while architectural roles (`ROOT_ROUTER`, `DOMAIN_SHARD`, `[INLINE_ASSET]`, `[COLD_PAYLOAD]`, `*.skim.txt`) self-describe representation format at any directory nesting depth.
* **Bounded Multi-Stage Binary Navigation & End-to-End Merkle Integrity:** Massive manuals and schematics scale cleanly across `<asset>.skim.txt` and `<asset>.<part>.skim.txt` sub-sidecars with cryptographic coupling into `# === [FILES] ===` and `# STATE_ROOT`.
* **Zero-Friction Upgrade Path:** Existing v2.x repositories migrate to v3.0 in a single deterministic `tokenme --migrate-v3` invocation without losing hydrated summaries or custom `.tokenme/config.json` thresholds.

### Negative / Mitigated Risks

* **Breaking Schema Transition Across v2.x Repositories & Tooling:** Existing v2.x manifests and `*.l3.txt` sidecars fail `tokenme --check` (`Exit 2`) under v3.0 until migrated.
  * *Mitigation:* Fail-closed diagnostics print the exact `tokenme --migrate-v3` command, and `--migrate-v3` upgrades manifests, sidecars, `AGENTS.md`, and `.tokenme/config.json` atomically with zero re-hydration cost.
* **Sibling Filename Prefix Ambiguity on Multi-Dot Assets:** A directory holding both `spec.pdf` and `spec.ch01.pdf` could misroute `spec.ch01.pdf.skim.txt` as a child `<part>` sub-sidecar of `spec.pdf` under naive prefix matching.
  * *Mitigation:* Match `*.skim.txt` stems against sibling non-sidecar filenames in descending filename-length order and verify explicit `# TOKENME SKIM SIDECAR` vs. `# TOKENME SKIM SUB-SIDECAR` and `# PAYLOAD_FILE:` headers on `--check`.

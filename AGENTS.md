# AGENTS.md — Imperative Governance & Epistemic Routing Laws (`endean-eng/tokenme`)

> **Scope:** Authoritative behavioral constraints for all coding agents (`architect`, `code`, `auditor`, `docs-maintainer`) operating in this repository [Ref: `ADR-001`..`ADR-025`].

---

## 1. Context Triad & Turn-1 Mipmap Routing [Ref: `ADR-001`..`ADR-004`, `ADR-008`, `ADR-012`, `ADR-016`, `ADR-018`]

1. **Strict Separation of Epistemic Modality (`ADR-001`, `ADR-014`):**
   - `README.md` = Human narrative onboarding, white paper prose, and opt-in configuration documentation. NEVER dump live symbol tables here.
   - `AGENTS.md` = Single-state imperative behavioral rules (`DO` / `DO NOT`), strictly capped at 60–150 lines. NEVER stuff file trees, symbol maps, or dormant commented-out profiles here (`ADR-014` Single-State Instruction Isolation).
   - `TOKENME.txt` = Declarative epistemic state (`v3.0`), `STATE_ROOT` Merkle provenance, `# === [TOPOLOGY] ===` edges, `# === [ADRS] ===` 5-column blast-radius index (or `./TOKENME.decisions.txt`), and `# === [FILES] ===` `[L1-Ln]` coordinates.
2. **Turn-1 `STATE_ROOT` & Mipmap Read (`ADR-003`, `ADR-008`, `ADR-012`, `ADR-020`, `ADR-025`):**
   - Read `./TOKENME.txt` (and `./TOKENME.local.txt` if present, plus any mounted `<subdir>/TOKENME.<slug>.txt` or `<subdir>/TOKENME.local.<slug>.txt` child shards in `# === [SHARDS] ===` relevant to your active task scope) BEFORE executing broad directory searches (`grep`, `find`) or full-file reads.
   - Treat `# === [ADRS] ===` (and `./TOKENME.decisions.txt` or `./TOKENME.local.decisions.txt` when mounted) strictly as a blast-radius routing index: whenever a task touches a file, symbol, CLI flag, section, or parent ADR listed in an active (`Proposed`, `Accepted`, or `Implemented`) row's `touchpoints` or `lineage`, read that full ADR `.md` file before proposing or writing mutations. Keep ADR `touchpoints` strictly noun-only (zero summary verbs or sentence punctuation).
   - Use `[L1-Ln]` spans and AST coordinate signatures from `# === [FILES] ===` to issue surgical line-range reads.
   - Where `ADR-025`, `ADR-024`, `ADR-023`, `ADR-022`, `ADR-020`, `ADR-018`, `ADR-016`, or `ADR-010` amends an earlier ADR, the highest-numbered active ADR strictly governs.

---

## 2. Epistemic State & Declarative Sync (`TOKENME` v3.0 — Profile A) [Ref: `ADR-011`, `ADR-014`..`ADR-025`]

1. **Deterministic Triage Queue (`--triage`):**
   - Run `python tokenme-sync.py --triage` to locate `[BOOTSTRAP_REQUIRED]`, `[STALE_EDGE]`, `[SIG_DRIFT]` (including inline `[SIG_DRIFT: s0->s1]` in `[FILES]` Column 5), `[ADR_DRIFT]`, `WHY_ANCHOR_DRIFT`, `VERIFY_WHY_INVARIANT`, `TRANSIENT_CHECK_TRIGGERED`, `ORPHANED_WHY_ANCHOR`, `ACTIVE_TRANSIENT_HOLD (ADVISORY)`, `STALE_HASH (MINOR_DELTA | MAJOR_DELTA)`, `UNTRACKED_ARTIFACT`, or `ORPHANED_ENTRY` items across shards without reading clean manifests.
   - For `STALE_HASH (MINOR_DELTA)`, run the emitted `GIT_DIFF_CMD` rather than reading the entire file.
2. **Stateless `[SIG_DRIFT: s0->s1]` / `[ADR_DRIFT]` Resolution & Zero-Edit Atomic Ack (`--ack`):**
   - Comment, docstring, and literal-only edits where the 6-hex structural signature (`struct_sig`) is unchanged auto-acknowledge during `python tokenme-sync.py --sync` (excluding `GOVERNANCE` files, which hash full normalized text).
   - Resolve `[SIG_DRIFT: s0->s1]` in `[FILES]` Column 5 or `[ADR_DRIFT: a->b]` in `[ADRS]` Column 5 by updating or verifying the declarative summary/touchpoints and deleting the drift prefix, or run `python tokenme-sync.py --ack <path>` when shell execution is permitted and the contract or blast radius is unchanged.
3. **Polyglot Column 4 Symbols, Self-Consuming Bootstrap, & `[#sig:xxxxxx]` Locks:**
   - For non-Python files referenced by `[TOPOLOGY]` anchors, replace `[AGENT_POPULATE_SYMBOLS]` in `[FILES]` Column 4 with `syms=[fnA, Class.method]` or `keys=[k1, k2]`; unreferenced `[AGENT_POPULATE_SYMBOLS]` stubs are non-blocking advisories.
   - Never write freeform prose in `# === [PURPOSE] ===` or `# === [TOPOLOGY] ===`; strictly obey the 3-line `SYSTEM:` / `BOUNDARY:` / `RUNTIME:` grammar and the directed `<File::Anchor> -> <File::Anchor> : <Mechanism>` edge grammar.
   - Never manually write or edit `[#sig:xxxxxx]` tags. Write clean declarative lines (or strip an outdated `[#sig:xxxxxx]` tag after verifying a `# [SIG_DRIFT]` warning) and run `python tokenme-sync.py --sync` to auto-stamp cryptographic locks and self-consume `# [BOOTSTRAP_REQUIRED]` prompts.
   - Keep every file's `Declarative Role & Invariants` column strictly within the UTF-8 byte ceiling (`<=B_hard B`) displayed in its `Archetype & Budget` column (`ADR-013`, `ADR-016` HC-05).
4. **Human-Governed Control-Plane Boundary (`ADR-019`, `ADR-024`, `ADR-025`):**
   - Treat `.tokenme/` (`.tokenme/config.json`, `.tokenme/config.local.json`, and `.tokenme/plugins/`) as human-governed and read-only. Never create, modify, or invoke `--trust-plugins` / `--allow-plugins` on `.tokenme/` artifacts to alter byte budgets, relax sharding or hysteresis ratios, append ignore rules, or bypass plugin trust or drift diagnostics.

---

## 3. Decision Record Taxonomy & Scaffolder Boundaries [Ref: `ADR-005`..`ADR-008`, `ADR-010`, `ADR-013`, `ADR-016`, `ADR-018`]

1. **Hierarchical 3-Tuple Filename Grammar & Single-Table Ownership (`ADR-007`, `ADR-010`, `ADR-018`):**
   - All Decision Records in `docs/adr/` (primary) or `docs/decisions/` (fallback) MUST obey `RecordID "_" ISODate "_" TitleSlug ".md"` (e.g., `ADR-018_2026-12-01_Polyglot-Manifest-Governance-And-Drift-Locks.md`). Always wrap ADR filenames in backticks in Markdown prose.
   - Decision Records are governed exclusively in root `# === [ADRS] ===` (or `./TOKENME.decisions.txt` when sharded) and are never duplicated into `# === [FILES] ===`.
2. **Append-Only Ledger & Status Lifecycle (`ADR-010` AMB-03):**
   - Never retroactively rewrite historical ADR bodies when scope evolves. Create a superseding ADR, update the amended ADR's status metadata (`Accepted (Amended by ADR-NNN)` or `Implemented (Amended by ADR-NNN)`), and sync `TOKENME.txt`.
3. **Zero-Dependency Standard-Library Invariant (`ADR-006`, `ADR-013`, `ADR-018`):**
   - `tokenme-sync.py` MUST remain a zero-dependency Python >= 3.9 standard-library script using the conservative UTF-8 byte estimator ($k_{\text{safe}} = 2.8\text{ B/tok}$). Never add `tiktoken` or third-party `pip` dependencies.
   - After mutating source files, `AGENTS.md`, ADRs, `*.skim.txt`, or `*.why.txt` sidecars, run `python tokenme-sync.py --sync` (adding `--compact` only when explicitly coalescing contracted shards below the 35% hysteresis floor) and verify with `python tokenme-sync.py --check` (`Exit 0`).

---

## 4. Opaque Assets, `*.skim.txt` & `*.why.txt` Sidecars, & `[COLD_PAYLOAD]` Storage [Ref: `ADR-009`, `ADR-010`, `ADR-016`, `ADR-022`, `ADR-023`]

1. **Hydration Queue & Modality Rules:**
   - **Standard Inline Assets (`[INLINE_ASSET]`):** Inspect the rendered image/SVG alongside pre-scraped metadata (`meta=...` in column 4 of `# === [FILES] ===`) and populate the 5th column (`Declarative Role & Invariants`) within its byte budget. Never hallucinate OCR text from surface textures.
   - **Cold Payloads (`[COLD_PAYLOAD]`):** Populate the adjacent `<filename>.<ext>.skim.txt` primary sidecar (and optional co-located `<asset>.<part>.skim.txt` sub-sidecars referenced from the primary sidecar) (`Asset_Class`, `Visual_Or_Content_Summary`, `Page_Map_And_TOC`, `Key_Specs_And_OCR`), change `# STATUS:` to `HYDRATED`, and summarize the asset in `# === [FILES] ===`.
   - **Multi-Page Flat PDF Cap:** For scanned PDFs (`MODALITY: FLAT_PDF`) exceeding 5 pages, inspect only Front Matter (Pages 1–5) and Back Matter (last 2 index pages) to build `Page_Map_And_TOC`. Mark body pages as `[UNINDEXED_RASTER: Pages X..Y]`.
2. **Immutable Sidecar Header & Cold-Payload Access Prohibition:**
   - NEVER alter Lines 1–4 of any primary `*.skim.txt` sidecar (`# PAYLOAD_FILE`, `# PAYLOAD_HASH`, `# PAYLOAD_BYTES`) or sub-sidecar headers (`# PARENT_SKIM_FILE`, `# PAYLOAD_FILE`).
   - NEVER ingest a raw `[COLD_PAYLOAD]` binary whole into context. Read `<filename>.<ext>.skim.txt` first $\rightarrow$ locate target pages in `Page_Map_And_TOC` $\rightarrow$ query $\le 5$ pages per slice.
3. **Causal Rationale & Pre-Mutation `*.why.txt` Gate (`ADR-023`):**
   - **Comment-First Precedence:** Keep localized rationale and failed-optimization tombstones in inline source comments on comment-capable hand-maintained code (`.py`, `.ts`, `.rs`, `.go`, `.c`, `.ps1`); reserve opt-in `<filename>.<ext>.why.txt` sidecars for comment-hostile or tool-regenerated artifacts (`.json`, `.csv`, `.tsv`, `.svg`, `.step`, binaries) and whole-file invariants.
   - **Pre-Mutation Read & Lock Gate:** Before modifying, interpolating, or deleting any file badged `[+why]` in `TOKENME*.txt` (or any non-code asset edited directly), check for and read any adjacent `<filename>.<ext>.why.txt` sidecar (`INVARIANT`, `TOMBSTONE`, `TRANSIENT`). Never manually forge `[#sig:xxxxxx]` or `[#check_sig:xxxxxx]` tags inside `*.why.txt`, and never bypass interactive human TTY confirmation on drifted `HUMAN_LOCKED` rows.
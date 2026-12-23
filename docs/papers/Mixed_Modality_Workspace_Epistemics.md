# Mixed-Modality Workspace Epistemics (Design Note)

* **Status:** Living Design Note (`v0.1-draft` — Pre-Benchmark)
* **Date:** 2026-12-23
* **Author:** Elijah N. Dean, BSME (`endean-eng` / Dean Innovative Design LLC)
* **Scope:** Single-team, shared-ACL, local or Git-synced workspaces containing mixed source code and non-code assets (PDFs, spreadsheets, CAD exports, OEM manuals, photographs, and research literature).
* **Lineage:** Distilled from surviving primitives of [`Enterprise_Epistemics_v2_0_Whitepaper.md`](archive/Enterprise_Epistemics_v2_0_Whitepaper.md) and [`Complexity_and_Economics.md`](archive/Complexity_and_Economics.md) following blind cross-model audits ([`audit-005`](audits/Complexity_and_Economics_v1_0_Blind_Prior_Art_Audit_2026-12-23.txt), [`audit-006`](audits/Enterprise_Epistemics_v2_0_Blind_Prior_Art_Audit_2026-12-23.txt)).
* **License:** Creative Commons Attribution 4.0 International (CC-BY 4.0)

---

## 1. Problem Framing & Honest Scaling Bounds

Pure-code software repositories already have mature, low-staleness discovery tools: live agentic `grep`/`glob`, Tree-sitter repo maps, and LSP-backed MCP servers. In pure-code environments, any committed plain-text manifest must earn its keep empirically against live search and LSP tooling.

The operational gap shifts sharply when an engineering, R&D, or operations workspace mixes code with opaque non-code artifacts—scanned OEM manuals, BOM spreadsheets, CAD prints, field photographs, vendor datasheets, and multi-revision PDF specifications:
1. **Tool Blindness:** `grep`, AST parsers, and LSP servers cannot inspect flat PDFs, spreadsheets, or images without expensive per-query extraction.
2. **Multi-Turn Context Accumulation:** In stateless multi-turn agent loops, opening irrelevant files or iterating across $S$ exploratory turns accumulates billed input tokens quadratically in $S$ (mitigated, though not eliminated, by prompt caching and context compaction).
3. **Ungoverned Lifecycle Conflation:** Plain filenames and dense vector embeddings do not reliably separate active production ground truth from historical drafts, superseded specifications, or local scratchpads unless lifecycle metadata is explicitly governed and filtered.

**Honest Architectural Claim:** If a team already governs file canonicality and cross-file dependencies inside a bounded workspace, compiling that state into a small, LLM-readable plain-text pointer tree provides a cheap, offline, auditable $\Theta(\log_B N + d)$ retrieval layer (with small constant tree height $H = \lceil \log_B N \rceil \le 3$ at typical workspace scales) and eliminates external database infrastructure. The value comes from **explicit epistemic governance and mixed-modality surrogates**, not from beating live search on pure source code.

---

## 2. Explicit Non-Goals (Scope Fence)

This design note is **not** a corporate enterprise file-server or ECM replacement. The following environments are explicitly out of scope:
* **Multi-Tenant Corporate SMB/NFS Shares with Per-File ACLs:** Per-directory plain-text indexes cannot enforce NTFS per-object ACLs, breakable inheritance, or deny ACEs without leaking sensitive filenames and summaries. Multi-user security trimming requires an identity-aware server-side indexer (`AccessCheck` / SID trimming), not cooperative client-side `open()` probes.
* **Cloud-Tiered / HSM / DFSR-Replicated Volumes:** Full-file cryptographic sweeps trigger costly recall storms on cloud-tiered stubs (e.g., Azure File Sync, HSM), and client-side lockfiles + atomic renames break under SMB sharing violations, NFS attribute caching, and DFSR last-writer-wins replication.
* **Untrusted Shared-Write Environments:** Where arbitrary untrusted writers can edit sidecars read by agents as authoritative metadata, unsigned flat files become a persistent indirect prompt-injection surface.
* **Proprietary CAD Reference Resolution:** Computing composite dependency hashes (`deps_sha256`) across proprietary multi-file CAD assemblies requires vendor CAD APIs to resolve search paths and virtual parts; flat filesystem hashing alone cannot guarantee assembly closure.

---

## 3. Four Surviving Epistemic Primitives

Within a single-team, shared-ACL workspace (such as a Git repository, local engineering project folder, or curated literature compendium), four primitives address failure modes that standard file tags and vectorless document indexers omit:

### 3.1 Mandatory Negative Scope (`anti_scope`)
Filename heuristics and short positive summaries frequently lure cold-start agents into false-positive reads. Pairing a concise `scope` summary with an explicit **`anti_scope`** assertion tells the agent what *not* to assume from the filename before burning tokens on the underlying asset (e.g., *"Excludes open-center Series 40-OC manifolds; see `series40_oc_supplement.pdf`"*).

### 3.2 Lifecycle Authority with Explicit Provenance Separation
Lifecycle state must act as a first-class retrieval filter, never an implicit guess from filenames or modification dates. Every indexed non-code asset carries two orthogonal fields:

* **`status` Enumeration:** `AUTHORITATIVE`, `ACTIVE_WIP`, `REFERENCE_EXTERNAL`, `SUPERSEDED_BY:<doc_id>`, `ARCHIVED`, or `STALE_UNVERIFIED`.
* **`status_source` Provenance:** `HUMAN_ATTESTED`, `SYSTEM_IMPORTED`, or `MODEL_INFERRED`.

**Hard Governance Invariant:** Only `HUMAN_ATTESTED` or `SYSTEM_IMPORTED` records may hold `status: AUTHORITATIVE`. An LLM indexing pass may draft summaries and propose `MODEL_INFERRED` candidates, but it must never self-promote a document to `AUTHORITATIVE`.

**Identity vs. Content Separation:** Supersession links (`SUPERSEDED_BY:<doc_id>`) must target a **stable document identifier** (or canonical workspace path) rather than a content hash. Keying supersession pointers to a content hash causes every inbound pointer to dangle the moment the successor document is revised.

### 3.3 Prose-Forbidden Extractive Coordinate Sidecars (`.skim.txt` & `.why.txt`)
In `TOKENME` v3.3+, opaque assets and institutional rationale are surfaced through co-located, plain UTF-8 sidecars:
* **`.skim.txt` (Extractive Structural Surrogate):** Forbids freeform narrative essays. Persists deterministic pre-extraction outputs (page counts, sheet/cell ranges, bounding-box or section headers via tools such as `pdfinfo`, `pdftotext`, Docling, OpenXML, or `exiftool`) alongside verbatim key identifiers and quantitative bounds mapped to exact coordinates (`[Pages 065-098]`, `Sheet1!A1:M420`). Agents read the lightweight `.skim.txt` on Turn 1 and fetch only the targeted slice of the heavy binary on demand.
* **`.why.txt` (Human-Locked Rationale):** Captures non-obvious operational or physical constraints attached to a specific file, BOM, or calibration sheet—protected by human-locked check guards so agents respect intent without silently overwriting it.

**OCR & Grounding Caveat:** Deterministic substring checks against raw OCR text verify *faithfulness to the OCR buffer*, not physical ground truth—OCR misreads (e.g., `1.25` read as `125`, `8`/`B` swaps, or locale comma/decimal ambiguity) pass naive string matching. Numeric tolerances, part numbers, and safety limits extracted from scanned binaries must use coordinate-scoped, unit-aware matching and fall back to direct visual inspection of the raw page crop before binding downstream engineering work.

### 3.4 Fail-Closed Target-Hash Binding (`STALE_UNVERIFIED`)
Unlike source code governed by AST hashing, binary assets lack a structural layer. To prevent `.skim.txt` surrogates from silently rotting when a PDF, spreadsheet, or drawing is replaced in place:
* **Full SHA-256 Binding:** Each `.skim.txt` sidecar embeds the **full 64-character hex `SHA-256` digest** of its co-located target asset (avoiding truncated 64-bit keys), computed via constant-memory streaming reads.
* **Remote / Un-Synced Escape Hatch:** Standalone `.skim.txt` surrogates referencing cloud-hosted, Git LFS, or external DOI assets declare an explicit non-local sentinel (`REMOTE` or `UNAVAILABLE`) so offline `--check` passes cleanly without requiring heavy binaries on local disk.
* **Racy-Clean Fast-Path Rule:** If a local sweep uses `mtime` + byte size as a fast-path filter before rehashing, it must apply Git's racy-clean rule (re-hash any file whose `mtime` is within the same timestamp tick as the index file).
* **Automatic Quarantine:** Any mismatch between the live target file's `SHA-256` and the digest recorded in `.skim.txt` deterministically fails `tokenme --check`, flags the entry `STALE_UNVERIFIED` in `--triage`, and quarantines the stale surrogate until re-verified.

---

## 4. Open Seams & Empirical Verification Bar

Before promoting this note from a design note to a normative specification, three empirical seams remain open:
1. **Authority-Error & Retrieval Benchmarking:** Measure task accuracy, total tokens, wall-clock latency, and **authority-error rate** (fraction of answers citing a superseded document) on a real mixed-modality corpus (e.g., an engineering manual folder or structured literature compendium) against (a) unindexed agentic search and (b) metadata-filtered hybrid RAG.
2. **Multi-User Concurrency:** Define conflict-free shard or append-only delta workflows when multiple operators concurrently update sidecars and manifests in a shared repository.
3. **Human Curation Cost Accounting:** Measure actual human minutes required to attest `AUTHORITATIVE` / `anti_scope` / `.why.txt` fields so operational ROI is anchored in observed labor rather than assumed fault multipliers.
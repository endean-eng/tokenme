# Agent-Hardened Architecture Decision Records (AADR v1.0.1)

* **Document Type:** Standalone Architectural Grammar & Reference Standard
* **Version:** `1.0.1`
* **Date:** `2026-12-09`
* **Author:** Elijah N. Dean, BSME (`endean-eng` / Dean Innovative Design LLC)
* **License:** Creative Commons Attribution 4.0 International (`CC-BY-4.0`)
* **DOI:** 10.5281/zenodo.25050918
* **Ecosystem Scope:** Standalone Decision Record Grammar for Autonomous Coding Pipelines & Native Tier-1 Reference Standard for `TOKENME` (v2.3+)

---

## Abstract

Conventional Architecture Decision Record (ADR) formats—most notably Michael Nygard's 2011 four-part memo, Markdown Any Decision Records (MADR), and Y-Statements—were designed for human engineers reading project history sequentially. When transplanted unaltered into autonomous coding-agent workflows, these human-centric conventions exhibit predictable epistemic failure modes: filename slugs obscure cross-cutting blast radii, natural-language summaries incentivize tool-minimizing agents to skip reading full specifications, neutral "Considered Options" lists induce backtracking agents to re-implement rejected designs, and YAML frontmatter introduces third-party parser dependencies.

**Agent-Hardened ADR (`AADR v1.0`)** defines a deterministic, zero-dependency Markdown grammar engineered for both human architectural review and machine-routed agent governance. By combining a 3-tuple hierarchical filename, a line-anchored 6-bullet preamble separating **blast-radius noun coordinates** from **normative rule prose**, mandatory **Technical Postmortem ("Tombstone")** sections, and strict **Public/Private Incentive Bifurcation (`ADR` vs. `IDR`)**, `AADR v1.0` transforms passive historical memos into verifiable boundary contracts that parse in sub-millisecond Python standard-library passes and render cleanly across GitHub and Obsidian.

> [!NOTE]
> **Standalone Portability & Legacy Repository Interoperability:** `AADR v1.0` requires zero external CLI tooling to adopt in any repository governed by `AGENTS.md` or `CLAUDE.md`, while serving as the native zero-LLM (**Tier 1**) reference grammar within the `TOKENME` ecosystem. Existing `TOKENME` repositories containing legacy Nygard, MADR, or freeform Markdown ADRs remain fully supported without historical file rewrites via hash-locked (**Tier 2**) coordinate hydration. All numeric indexer budgets, byte ceilings, and sharding thresholds remain governed exclusively by the active `TOKENME` specification rather than this grammar standard.

---

## 1. Epistemic Failure Modes of Human-Era ADRs Under Autonomous Agents

Human software teams read ADRs episodically—typically during onboarding, design reviews, or major refactors—and bring persistent institutional memory to fill gaps between documents. Autonomous coding agents operate under fundamentally different constraints: every cold session begins in a zero-memory state ($S_0$), context-window tokens compete directly with working reasoning capacity, and agent harnesses systematically minimize file-read tool calls to reduce latency.

Evaluating legacy ADR conventions under autonomous execution exposes four structural vulnerabilities:

### 1.1 The Routing Trilemma (Blind Ingestion vs. Slug Blindness vs. Summary Bluffing)

As a repository accumulates $N$ architectural decisions with mean full-text token weight $\bar{T}_{\mathrm{adr}}$, cold-start governance discovery typically degrades along one of three paths:

1. **Turn-1 Context Exhaustion Under Blind Ingestion:** Normative engineering ADRs are already compressed down to boundary conditions, schemas, and mathematical invariants. Reading every ADR on Turn 1 scales linearly with repository age:

   $$T_{\mathrm{blind}}(N) = \sum_{i=1}^{N} T_{\mathrm{adr}}(i) \approx N \cdot \bar{T}_{\mathrm{adr}}$$

   Once a codebase exceeds `15` to `25` substantive ADRs, blind ingestion routinely consumes tens of thousands of tokens before the agent inspects a single line of source code—diluting multi-needle attention across superseded or unrelated rules.

2. **Cross-Cutting Blindness Under Filename-Slug Routing:** When agents conserve tokens by selecting ADRs purely from filename slugs (for example, `0019-control-plane-config.md`), cross-cutting mutations become invisible. An ADR primarily introducing a configuration directory may simultaneously alter a root Merkle preimage calculation and add a blocking CI exit code; an agent modifying the hash verifier via filename matching alone will frequently miss the configuration ADR and introduce silent regressions.

3. **False Epistemic Sufficiency ("The CliffNotes Bluff") Under Prose Summarization:** Indexing short natural-language summaries of *what each ADR decided* inside a root manifest creates a perverse incentive for tool-minimizing models. When a manifest entry reads *"Uses JSONC config and hashes non-default delta into root,"* agents frequently treat the summary as actionable ground truth and skip opening the underlying ADR—missing coupled deadband inequalities, edge-case exclusions, and rejected failure modes.

### 1.2 Negative-Constraint Decay ("Tombstone" Re-Implementation)

Classic Nygard ADRs frequently omit rejected alternatives altogether, recording only the winning design. MADR improves upon Nygard by listing `Considered Options` with balanced `Good, because...` and `Bad, because...` bullets. However, balanced prose framing is hazardous for iterative coding agents: when an agent encounters a compiler error or failing test on the primary architecture, it routinely searches context for alternative implementation paths. Without an explicit prohibition and a concrete physical or computational failure postmortem, a listed "Considered Option" is frequently misinterpreted as an approved fallback design.

### 1.3 Parser Supply-Chain Friction (The Stdlib YAML Gap)

Modern tooling such as MADR v3/v4 and `log4brains` stores lifecycle metadata inside leading `---` YAML frontmatter blocks. While human-readable, full YAML 1.2 parsing (folded scalars, nested lists, anchors, unquoted colons) is notoriously complex and **absent from the Python standard library** (`Python >= 3.9` includes `json`, `re`, and `tomllib` in `3.11+`, while omitting `yaml`). Tooling committed to zero third-party supply-chain dependencies must either bundle brittle subset parsers or sacrifice deterministic frontmatter extraction.

### 1.4 Public/Private Incentive Contamination

Real-world engineering boundaries are occasionally shaped by non-technical constraints: operator opportunity-cost benchmarks, commercial licensing posture, patent filing timelines, or team fluency boundaries. When authors mix private business drivers into public repository ADRs, they leak sensitive operational context; conversely, when authors omit those drivers without recording the resulting structural boundary cleanly, future agents attempt to "optimize away" intentional scope limits.

The table below compares typical structural characteristics across the three established ADR conventions and `AADR v1.0`:

| Architectural Dimension | Classic Nygard (`2011`) | MADR (`v3 / v4`) | Y-Statements (`Zimmermann`) | `AADR v1.0` (This Standard) |
| :--- | :--- | :--- | :--- | :--- |
| **Filename Convention** | `0001-record-decisions.md` | `0001-use-markdown.md` | Unspecified / inline table | `<Prefix>-<NNN>_<YYYY-MM-DD>_<Slug>.md` |
| **Metadata Serialization** | Freeform `## Status` prose | YAML `---` frontmatter | Embedded prose clauses | 6 line-anchored bold Markdown bullets above `---` |
| **Zero-Dependency Stdlib Parsing** | Moderate (prose regex) | Low-Moderate (no stdlib `yaml`) | Low (NLP / clause splitting) | High (single-pass `re` line match in `< 0.1 ms`) |
| **Cross-Cutting Blast-Radius Index** | None (slug only) | Optional freeform tags | Single `context` noun phrase | Mandatory noun-only `Touchpoints` + directed lineage |
| **False-Sufficiency Bluff Protection** | High (must open file) | High (unless summarized) | Low (single-sentence summary) | High (noun coordinates carry zero rule conclusions) |
| **Negative-Constraint Hardening** | Weak (omitted by default) | Moderate (neutral pros/cons) | Minimal (`neglected X` clause) | Strong (Section 3 `DO NOT RE-IMPLEMENT` Postmortems) |
| **Commercial / IP Isolation** | None (single document) | None (single document) | None (single document) | Formal `ADR` (public systems) vs. `IDR` (private) split |

---

## 2. Normative File & Naming Grammar (3-Tuple EBNF Contract)

Every decision record conforming to `AADR v1.0` MUST obey a strict two-level delimiter hierarchy in its filename so tools and scripts can extract record class, sequence number, ISO creation date, and subject slug via `O(1)` string splitting without opening the file.

### 2.1 Formal EBNF Grammar

```ebnf
Filename   := RecordID "_" ISODate "_" KebabSlug ".md" ;
RecordID   := Prefix "-" Digit Digit Digit { Digit } ;
Prefix     := "ADR" | "IDR" ;
ISODate    := Year "-" Month "-" Day ;
KebabSlug  := Word { "-" Word } ;
Word       := UpperAlnum { Alnum } ;
```

### 2.2 Two-Level Delimiter & Directory Invariants

1. **Level 1 — Major Tuple Delimiter (`_` Underscore):** Reserved exclusively for separating the three top-level filename fields (`RecordID`, `ISODate`, `KebabSlug`). Underscores MUST NOT appear inside any individual field. Executing `filename.removesuffix(".md").split("_")` MUST deterministically yield a 3-element array:
   * `ADR-019_2026-12-09_Control-Plane-Directory-and-Config.md` -> `["ADR-019", "2026-12-09", "Control-Plane-Directory-and-Config"]`
2. **Level 2 — Intra-Field Delimiter (`-` ASCII Hyphen):** Reserved exclusively for separating sub-tokens inside each tuple field (`ADR-019`, `2026-12-09`, `Control-Plane-Directory-and-Config`).
3. **Trunk Sequence Allocation & Distributed Worktree Tolerance:** Trunk decision records MUST use monotonically increasing, zero-padded numeric identifiers (`001`–`999+`) so standard ASCII directory sorting preserves chronological creation order and `max(id) + 1` allocation remains deterministic. In multi-agent parallel worktrees or uncoordinated feature branches, indexers MAY tolerate an optional trailing ASCII branch character or 3-to-6 character alphanumeric token (such as `ADR-042a`) prior to trunk merge harmonization.
4. **Canonical Directory Placement:**
   * **Public / Engineering ADRs (`ADR-*`):** Stored in version-controlled `docs/adr/` or `docs/decisions/` (reference indexers scan `docs/adr/` first and fall back automatically to `docs/decisions/` when `docs/adr/` is absent, unless overridden via `--adr-dir`).
   * **Internal Strategic / Operational IDRs (`IDR-*`):** Stored strictly in gitignored `.agents/decisions-internal/` (`Section 5`).

---

## 3. The Six-Bullet Deterministic Preamble & Coordinate Separation

An `AADR v1.0` file MUST omit YAML `---` frontmatter blocks at line 1 and begin directly with a single H1 title (`# ADR-<NNN>: <Decision Title>`), followed by one blank line, an exact **6-bullet bold Markdown metadata block**, one blank line, and a horizontal rule (`---`) separating the preamble from `## 1. Context & Problem Statement`.

### 3.1 Canonical Preamble Schema

```markdown
# ADR-019: Declarative Repository Control-Plane Directory and Tunable Configuration Schema

* **Status:** Proposed
* **Date:** 2026-12-09
* **Author:** Elijah N. Dean, BSME (`endean-eng` / Dean Innovative Design LLC)
* **Target Specification:** `TOKENME` v2.3 & `tokenme-sync.py` (v2.3.0)
* **Supersedes / Refines:** Preserves ADR-001 (Repository Context Triad) and ADR-006 (Zero-Dependency CLI); Extends ADR-008 (Merkle `STATE_ROOT`) and ADR-017 (Budget Advisories)
* **Touchpoints:** `.tokenme/config.json`, `STATE_ROOT`, `classify_archetype()`, `--check`, `--dump-config`

---
```

Every preamble line conforms to the single standard-library regular expression `^\*\s+\*\*([A-Za-z /]+):\*\*\s*(.+)$`, enabling zero-dependency extraction across Python, Go, Rust, Node.js, and POSIX `awk`/`sed` while rendering natively as clean bulleted typography in GitHub, VS Code, and Obsidian PDF exports.

### 3.2 Lifecycle State Machine (`Status`)

The `Status` field MUST begin with one of five canonical lifecycle tokens—optionally followed by a parenthetical amendment qualifier on active records (for example, `Accepted (Amended by ADR-010)` or `Implemented (Partially Superseded by ADR-016)`) to preserve append-only historical prose when a subsequent ADR refines specific clauses, or by a target pointer when retired (`Superseded by ADR-<NNN>`):

* **`Proposed` (Mandatory Creation Default):** Assigned when an ADR is drafted or introduced in a feature branch/brief prior to system-wide architectural ratification.
* **`Accepted`:** Assigned once architectural review passes and the decision governs repository design, prior to full production verification.
* **`Implemented`:** Assigned only when production code and automated verification checks enforcing the decision exist in the repository.
* **`Superseded` (Terminal Inactive):** Assigned when a subsequent ratified ADR replaces the decision in full (written as `Superseded by ADR-<NNN>`), permitting indexers to collapse obsolete routing coordinates.
* **`Deprecated` (Terminal Inactive):** Assigned when a feature or subsystem is retired without a 1-to-1 replacement ADR.

### 3.3 Directed Decision-Graph Lineage (`Supersedes / Refines`)

Rather than treating ADRs as an unstructured chronological list, `Supersedes / Refines` encodes explicit directed edges using three standardized relationship verbs (or `None (Foundational)` for root invariants):

* **`Preserves ADR-<NNN>`:** Declares non-negotiable upstream invariants intentionally held constant by the new design.
* **`Extends ADR-<NNN>` (or `Refines ADR-<NNN>`):** Declares upstream subsystems whose schemas, preimages, or state machines are modified or generalized by this record—creating a reverse lookup edge when agents inspect foundational ADRs.
* **`Supersedes ADR-<NNN>`:** Declares prior ADRs rendered obsolete upon ratification and implementation of the current record.

### 3.4 Blast-Radius Coordinate Grammar (`Touchpoints`)

The 6th metadata bullet (`* **Touchpoints:**`) resolves the Routing Trilemma (`Section 1.1`) by enforcing strict **Epistemic Coordinate Separation**: it enumerates *where* the ADR governs the repository without stating *what* the ADR concludes.

1. **Permitted Coordinate Classes (Repository Nouns Only):**
   * Repository-relative file paths or directory prefixes (`.tokenme/config.json`, `src/auth/jwt.py`, `docs/adr/`, `docs/decisions/`)
   * Function, class, constant, or schema identifiers (`classify_archetype()`, `STATE_ROOT`, `ARCHETYPES`)
   * CLI flags, environment variables, or manifest section headers (`--check`, `--triage`, `# === [ADRS] ===`)
   * Named protocol subsystems or mathematical contracts (`L4_demotion`, `Merkle_preimage`)
2. **Lexical Anti-Prose Invariants:**
   * Items MUST be comma-separated coordinate tokens (optionally wrapped in inline backticks in the `.md` source for readability, which indexers strip during table compilation).
   * Items MUST NOT contain finite summary verb clauses (such as *"Adds JSONC config"*, *"Enforces deadband math"*, or *"Prevents split-merge oscillation"*), sentence-ending periods (`. `), semicolons, or colons.
   * Compact item arity and UTF-8 byte ceilings are enforced by the host repository verifier (`tokenme-sync.py --check`) in accordance with the active `TOKENME` specification.

> [!IMPORTANT]
> **The Forced-Read Epistemic Contract:** Because a compliant `Touchpoints` list contains strictly repository nouns (`.tokenme/config.json, STATE_ROOT, --check`) and zero normative rule prose, an autonomous agent matching a coordinate cannot infer the governing constraint from the index. Repository `AGENTS.md` instructions MUST require agents to execute a full read of every active (`Proposed`, `Accepted`, or `Implemented`) ADR whose `Touchpoints` or `Lineage` intersect the planned mutation target before editing code.

### 3.5 Touchpoint-Stripped Content Hashing Principle

When an external manifest (such as `TOKENME.txt` or `TOKENME.decisions.txt`) tracks ADR drift cryptographically, ADR files MUST be hashed using **full normalized text** (`CRLF -> LF`, trailing whitespace stripped) rather than Markdown heading skeletons—because changing `<=` to `<` or adding a rejected postmortem beneath an existing heading alters repository law without changing section titles.

To allow maintainers to refine blast-radius coordinates on historical ADRs without mutating the decision's content hash or causing circular self-invalidation, compliant indexers strip strictly the `* **Touchpoints:**` line from the normalized byte stream ($B_{\mathrm{strip}}$) prior to digest computation:

$$H_{\mathrm{adr}} = \mathrm{SHA256}\left(B_{\mathrm{strip}}\right)$$

---

## 4. Four-Section Normative Body & Adversarial Tombstone Architecture

Below the preamble `---` divider, every `AADR v1.0` record MUST contain exactly four top-level numbered `##` (H2) sections in fixed order (`###` H3 subheadings may be used freely within Sections 2 and 4, and top-level `##` sections MAY optionally be separated by `---` horizontal rules for visual scanability):

### 4.1 Fixed Section Sequence

1. **`## 1. Context & Problem Statement`**
   Defines the concrete physical, computational, scaling, or security bottleneck requiring an architectural boundary. Quantifies why status-quo heuristics break down without previewing subjective preferences.
2. **`## 2. Decision & Governing Mechanics`**
   Specifies the normative architecture: data schemas, state-machine transitions, mathematical tolerances, exit-code contracts, and failure-isolation invariants. Formulas, bounds, and precedence cascades MUST be self-contained without conversational ellipses (`// ...`).
3. **`## 3. Rejected Alternatives & Technical Postmortems (DO NOT RE-IMPLEMENT)`**
   Hardens the repository against cyclic regressions by documenting dead-end designs evaluated and ruled out during architecture synthesis. Every bullet in Section 3 acts as an explicit **Architectural Tombstone**:
   * **Mandatory Structure:** `* **Rejected Option <K> (<Concise Mechanism Name>):**` followed by `*Postmortem:*` detailing the exact mathematical instability, stdlib incompatibility, security hazard, or maintenance cliff that disqualified the approach.
   * **Agent Directive:** Coding and refactoring agents MUST treat Section 3 entries as hard negative boundaries unless a newer human-authored ADR explicitly supersedes the record.
4. **`## 4. Consequences & Engineering Trade-Offs`**
   Partitions accepted downstream impacts into `### Positive` capabilities gained and `### Negative / Mitigated Risks` (pairing each accepted runtime cost, surface-area increase, or edge-case risk with its concrete `*Mitigation:*`).

### 4.2 Dual-Renderer Portability Rules (GitHub `cmark-gfm` + Obsidian PDF)

Because ADRs serve simultaneously as in-repo developer references on GitHub, local knowledge-graph notes in Obsidian, and archival PDF artifacts, `AADR v1.0` enforces strict CommonMark + MathJax hygiene:

* **Zero Monospace ASCII Diagrams:** Boxes, trees, and flowcharts MUST use native `mermaid` blocks configured for `dagre` readability (explicit decision diamonds `{"...?"}`, stadium terminal pills `(["..."])`, and zero bottom-to-root cycle inversions) rather than fragile ASCII art.
* **Collision-Free MathJax Blocks:** Display equations (`$$...$$`) MUST occupy a single unbroken line surrounded by blank lines so GitHub's `cmark-gfm` pre-pass does not fragment multi-line LaTeX into `<p>` tags, and identifiers containing underscores MUST be bound in prose backticks rather than placed inside `\mathrm{}` or `\text{}`.
* **Contiguous Pipe Tables & Dual Callouts:** GFM pipe tables MUST contain zero blank lines between rows (using inline backticks rather than `$...$` inside cells), and callout blocks MUST restrict Line 1 to the five dual-compatible tags (`[!NOTE]`, `[!TIP]`, `[!IMPORTANT]`, `[!WARNING]`, `[!CAUTION]`) with bold titles placed on Line 2.

---

## 5. Public/Private Incentive Bifurcation (`ADR` vs. `IDR`)

Engineering repositories audited by external contributors, enterprise clients, or open-source peers require authoritative technical governance unpolluted by private commercial or personal metadata. `AADR v1.0` enforces a strict structural firewall between two companion record classes sharing the identical 3-tuple filename grammar:

1. **Engineering Architecture Decision Record (`docs/adr/ADR-<NNN>_<YYYY-MM-DD>_<Slug>.md` or `docs/decisions/...`):**
   * **Visibility:** Tracked in Git; public or team-wide.
   * **Permitted Content:** Strictly physical, mathematical, algorithmic, security, portability, and systems-engineering rationale.
   * **Prohibited Content:** Personal hourly labor valuations, individual skill/fluency boundaries, commercial pricing funnels, marketing/reputation objectives, or unfiled patent strategy.
2. **Internal Strategic / Operational Decision Record (`.agents/decisions-internal/IDR-<NNN>_<YYYY-MM-DD>_<Slug>.md`):**
   * **Visibility:** Strictly excluded via `.gitignore` (`.agents/decisions-internal/`).
   * **Role:** Captures high-importance business, opportunity-cost, capital-allocation, or IP-timing drivers that explain *why* a particular scope boundary was drawn in the paired `ADR-<NNN>`, along with explicit **Re-Evaluation Triggers** (such as contributor headcount, revenue milestones, or hardware volume thresholds) that would justify revisiting the boundary later.

> [!WARNING]
> **Unidirectional Citation Firewall:** An internal `IDR-<NNN>` links directly to its companion public `ADR-<NNN>` via `* **Linked Engineering ADR:**`, whereas a public `ADR-<NNN>` MUST NEVER reference, quote, or depend upon the existence of an `IDR-<NNN>`. Every `ADR` must stand completely on objective systems-engineering merits.

---

## 6. Agent Execution Loop & Reference Templates

```mermaid
%%{init: {'theme': 'base', 'flowchart': {'wrappingWidth': 380, 'nodeSpacing': 35, 'rankSpacing': 42, 'curve': 'basis'}, 'themeVariables': { 'primaryColor': '#1e293b', 'primaryTextColor': '#f8fafc', 'primaryBorderColor': '#64748b', 'lineColor': '#94a3b8', 'textColor': '#f8fafc', 'tertiaryColor': '#1e293b', 'tertiaryTextColor': '#f8fafc', 'edgeLabelBackground': '#1e293b', 'fontFamily': 'Consolas, monospace', 'fontSize': '15px'}}}%%
flowchart TB
    Task(["Agent Receives Coding or Refactoring Task"]) --> ReadIndex["Inspect Blast-Radius Index (# === [ADRS] ===)<br/>Status | Lineage | Noun Touchpoints"]

    ReadIndex --> MatchGate{"Target Files, Symbols, or Flags<br/>Match Active ADR Touchpoints?"}

    MatchGate -- "NO (Disjoint Scope)" --> ProceedDirect["Proceed Under Baseline AGENTS.md Rules<br/>(Zero Dormant-ADR Token Tax)"]
    MatchGate -- "YES (Coordinate Hit)" --> ForcedRead["Zero Rule Prose in Index -> Forced Full Read<br/>of Matched ADR + Extended Lineage"]

    ForcedRead --> CheckTombstones{"Proposed Design Collides With<br/>Section 2 Bounds or Section 3 Tombstones?"}

    CheckTombstones -- "YES (Constraint Violation)" --> HaltPivot(["Halt Rejected Path & Conform to ADR<br/>(or Escalate Human Proposal ADR-NNN+1)"])
    CheckTombstones -- "NO (Compliant Mutation)" --> Execute(["Implement Change & Verify (CI / --check)"])
    ProceedDirect --> Execute

    style Task fill:#0f172a,stroke:#38bdf8,stroke-width:2px,color:#f8fafc
    style MatchGate fill:#2e2310,stroke:#f59e0b,stroke-width:2px,color:#fde68a
    style CheckTombstones fill:#2e2310,stroke:#f59e0b,stroke-width:2px,color:#fde68a
    style HaltPivot fill:#450a0a,stroke:#ef4444,stroke-width:2px,color:#fef2f2
    style Execute fill:#064e3b,stroke:#10b981,stroke-width:2px,color:#ecfdf5
```

### 6.1 Canonical `ADR-NNN` Blank Reference Template

```markdown
# ADR-NNN: [Concise Title-Case Decision Title]

* **Status:** Proposed
* **Date:** YYYY-MM-DD
* **Author:** [Author Name & Credentials / Handle / Organization]
* **Target Specification:** [System / Specification Version & Reference Binary]
* **Supersedes / Refines:** [Preserves ADR-XXX (...); Extends ADR-YYY (...) | None (Foundational)]
* **Touchpoints:** `path/to/module.py`, `symbol_or_function()`, `--cli-flag`, `STATE_KEY`

---

## 1. Context & Problem Statement

[State the concrete scaling, deterministic, physical, or computational bottleneck requiring an architectural decision, including quantitative failure thresholds where applicable.]

---

## 2. Decision & Governing Mechanics

[Define the chosen architecture, schemas, mathematical invariants, state transitions, and fail-closed boundary conditions.]

---

## 3. Rejected Alternatives & Technical Postmortems (DO NOT RE-IMPLEMENT)

* **Rejected Option 1 ([Mechanism Name]):**
  * *Postmortem:* [Exact mathematical, stdlib, security, or operational failure mode explaining why future contributors and agents must not re-introduce this path.]
* **Rejected Option 2 ([Mechanism Name]):**
  * *Postmortem:* [Exact failure mode.]

---

## 4. Consequences & Engineering Trade-Offs

### Positive
* **[Capability / Guarantee]:** [Concrete measurable benefit.]

### Negative / Mitigated Risks
* **[Accepted Cost or Surface Area]:** [Description of risk or overhead.]
  * *Mitigation:* [Specific structural safeguard containing the risk.]
```

### 6.2 Optional Companion `IDR-NNN` Template (Gitignored `.agents/decisions-internal/` Only)

```markdown
# IDR-NNN: [Internal Strategic / Operational Context Title]

* **Status:** Proposed
* **Date:** YYYY-MM-DD
* **Author:** [Author Name / Organization]
* **Linked Engineering ADR:** `docs/adr/ADR-NNN_YYYY-MM-DD_Title-Case-Kebab-Slug.md` (or `docs/decisions/...`)
* **Visibility:** Internal / Private Only (Verify `.agents/decisions-internal/` is in `.gitignore`)

---

## 1. Non-Technical Drivers & Operational Constraints

[Business, IP-filing, licensing, labor-allocation, or strategic adoption factors that informed the engineering scope boundary.]

## 2. Opportunity-Cost & Commercial Rationale

[Quantitative time-value, maintenance-drag avoidance, or positioning math supporting the boundary.]

## 3. Re-Evaluation Triggers

[Concrete operational milestones that justify revisiting this scope boundary in a future ADR.]
```
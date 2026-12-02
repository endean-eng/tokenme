# TOKENME.txt: A Declarative Epistemic State, Polymorphic Coordinate, and Merkle Verification Specification for Multi-Agent Repositories
[![DOI](https://zenodo.org/badge/1450308700.svg)](https://doi.org/10.5281/zenodo.24117917)

**Author:** Elijah N. Dean, BSME  
**Organization:** Dean Innovative Design LLC  
**Date:** December 2026  
**Version:** 2.2 (Polyglot Manifest Registry, Governance Archetype, Stateless Drift Locks & Non-Blocking Budget Advisories — Harmonized via `ADR-017` & `ADR-018`)  
**Reference Implementation:** `tokenme-sync.py` (v2.2.1), `tests/test_v2_1_1_tokenme_sync.py`, `tests/test_v2_2_0_tokenme_sync.py`, & `tests/test_v2_2_1_adr017.py`  
**License:** Creative Commons Attribution 4.0 International (CC-BY 4.0) / MIT Specification  
**Canonical Repository:** `https://github.com/endean-eng/tokenme`  
**Web Mirror:** `https://deaninnovativedesign.com`

---

## 1. Abstract

As software and hardware engineering transition from single-turn chat completions to autonomous, multi-agent pipelines, repository context management has become a primary failure bottleneck. Existing conventions address human onboarding (`README.md`), external web-scraper indexing (`llms.txt`), and imperative execution rules (`AGENTS.md`). However, no vendor-neutral convention exists for the **passive declarative epistemic state** of an active codebase: its architectural purpose, directed topology edges, cryptographic decision provenance, multimodal asset summaries, and live `[L1-Ln]` symbol coordinate catalog.

When engineering teams force dynamic codebase maps into `AGENTS.md` or `README.md`, system prompts suffer from severe token bloat, parser/formatter corruption, and degraded instruction-following. This specification introduces **`TOKENME.txt` (v2.2)** and its zero-dependency reference compiler, triage dispatcher, and Merkle verifier (**`tokenme-sync.py` v2.2.1**): a fail-closed repository architecture modelled after computer graphics **Mipmap Pyramids (`L0` $\rightarrow$ `L4`)** for high-density machine ingestion across polyglot and headless multi-agent handoffs.

> *Nomenclature Note:* Earlier internal iterations of this architecture referred to this artifact as `llms-dev.txt`. The specification was standardized as `TOKENME.txt` (`ADR-001`) to eliminate ambiguity with public web-crawling indices (`llms.txt`) and establish a direct, self-describing counterpart to `README.md`.

---

## 2. The Problem: Context Overload and Epistemic Drift

In a multi-agent development workflow (such as an Orchestrator routing tasks through specialized Architect, Builder, Read-Only QC Auditor, and Maintenance modes), every mode transition requires grounding the receiving model in the repository's physical reality.

Teams typically attempt to solve this grounding problem through two flawed approaches:

1. **Unindexed Repository Discovery (Blind `grep` Tax):** The agent is dropped into the working tree cold and forced to run repeated searches (`grep`, `ripgrep`, or full-file reads) to infer project structure. This wastes 60%+ of context budgets, scales linearly $\mathcal{O}(N)$ with repository size, increases API latency, and frequently results in duplicate helper functions when an agent misses an existing utility in an adjacent directory.
2. **Imperative Rulebook Stuffing (`AGENTS.md` Overload):** Teams dump database schemas, directory trees, and function listings directly into `AGENTS.md` (or harness-specific equivalents like `CLAUDE.md`, `.cursorrules`, and `.roo/rules-*`).

> [!WARNING]
> **The 150-Line Imperative Ceiling & Single-State Isolation (`ADR-001`, `ADR-014`):** Industry linting standards for `AGENTS.md` explicitly cap behavioral instruction files at 60 to 150 lines. Furthermore, leaving dormant or commented-out alternative rules (`<!-- ... -->`) inside `AGENTS.md` still consumes BPE tokens in the KV-cache and induces **semantic priming (logit bleed / ironic process interference)**. `AGENTS.md` must remain strictly single-state and imperative, while `TOKENME.txt` owns the live declarative state.

---

## 3. The Repository Context Triad (`ADR-001` & `ADR-002`)

To eliminate semantic collision, repository documentation is strictly orthogonalized across three files by epistemic modality:

![The Repository Context Triad](../assets/TOKENME_triad.png)

| Architectural Dimension | `README.md` | `AGENTS.md` (Imperative Rules) | `TOKENME.txt` (Declarative State v2.2) |
| :--- | :--- | :--- | :--- |
| **Primary Consumer** | Human Developers & Adopters | Agent Orchestrator & Tool Runner | LLM Context Window (Turn-1 Routing & Triage) |
| **Core Question Answered** | *"Why does this project exist and how do I install/use it?"* | *"How must I behave, test, lint, and respect mutation boundaries?"* | *"What is the `STATE_ROOT`, how do modules couple in `[TOPOLOGY]`, and at what `[L1-Ln]` lines do symbols live?"* |
| **Linguistic Mode** | **Narrative & Visual** (Prose, badges, diagrams, onboarding guides) | **Imperative & Behavioral** (`DO` / `DO NOT` constraints, single active profile) | **Declarative & Spatial** (`STATE_ROOT`, `[PURPOSE]`, `[TOPOLOGY]`, `[ADRS]`, 5-col `[FILES]` table) |
| **File Format** | `.md` (GitHub Flavored Markdown) | `.md` (Markdown system prompt injection) | **`.txt`** (UTF-8 plain text with `# === [SECTION] ===` headers & GFM pipe tables) |
| **Size Boundary** | Unbounded | Strictly capped (60 to 150 lines; zero HTML comments) | Sharded root $S_0 \le 1,500\text{ tok}$ ($4,200\text{ B}$); unsharded monolith $\le 3,000\text{ tok}$ ($8,400\text{ B}$) |
| **Maintenance Lifecycle** | Manual updates at major releases | Curated by technical leads | **Automated, Triage-Dispatched & Merkle-Locked** via `python tokenme-sync.py` |
| **Scaling Strategy** | Links to `/docs` & `docs/adr/` | Single-state Profile A or Profile B | Clamped Hop-Distance Sharding ($S_{\text{trigger}}(d)$) & Hysteresis Compaction (`--compact`) |

### 3.1 Intentional Selection of `.txt` Over `.md` (`ADR-002`)
While `TOKENME.txt` uses `# === [SECTION] ===` headers and GFM pipe tables internally for token-efficient alignment, it mandates the **`.txt` extension** for three mechanical reasons:
1. **SSG & Linter Glob Immunity:** Static site generators (MkDocs, Docusaurus, Astro, Eleventy) and prose linters (`markdownlint`, `vale`, `cspell`) routinely glob `**/*.md`. Using `.txt` prevents documentation builds from accidentally publishing internal symbol maps or failing CI on `[BOOTSTRAP_REQUIRED]` directives.
2. **Prettier / Auto-Formatter Bypass:** Standard IDE setups often reflow `.md` tables on save, which would corrupt deterministic line-oriented parsing in `tokenme-sync.py` and invalidate the `ADR-008` Merkle `STATE_ROOT`.
3. **Convention Continuity (`robots.txt` / `llms.txt` / `requirements.txt`):** Signals a machine-targeted manifest artifact distinct from human/governance prose (`.md`). *(Tip: For syntax highlighting in VS Code, add `"files.associations": { "TOKENME*.txt": "markdown" }` to `.vscode/settings.json`).*

---

## 4. Unified v2.2 Manifest Schema & Polymorphic Structural Locking (`ADR-011`, `ADR-016`, `ADR-018`)

### 4.1 Canonical Section Order & Single-Table `# === [ADRS] ===` Ownership (`ADR-016` HC-01, `ADR-018`)
Every `TOKENME` v2.2 state file (`TOKENME.txt` and any mounted `<subdir>/TOKENME.<slug>.txt` shard) follows a strict, machine-parseable section order:
1. **Merkle Header Block:** `# TOKENME_VERSION: 2.2`, `# STATE_ROOT: <8-hex>`, and `# ADR_COUNT: <int>`.
2. **`# === [PURPOSE] ===`:** Strictly 3 lines (`SYSTEM:`, `BOUNDARY:`, `RUNTIME:`) bounded by tier byte ceilings ($360\text{ B}$ for `L1_MONO`/`L1_ROOT`; $270\text{ B}$ for `L2_SHARD`) and sealed with a trailing `[#sig:<6-hex>]` digest.
3. **`# === [TOPOLOGY] ===`:** Directed architectural coupling edges obeying:
   ```text
   <src_file>::<src_anchor> -> <dst_file>::<dst_anchor> : <mechanism> [#sig:<6-hex>]
   ```
   Anchors resolve polymorphically across Python AST symbols (`ClassName.method`), manifest-declared non-Python symbols (`syms=[fnA, Class.method]` / `keys=[k1, k2]`), Markdown/ADR headings (`[Section Title]`), JSON keys, CSV headers/row IDs (`@RowID`), or file wildcards (`*`). If a referenced symbol is deleted or renamed, `tokenme-sync.py` injects `# [STALE_EDGE: ...]` and blocks `--check` / `--ack` (`Exit 2`). If a symbol's internal call graph or signature shifts, it flags `# [SIG_DRIFT: old -> new]`.
4. **`# === [SHARDS] ===`:** *(Present when sharded)* Mounts child shards, trigger reasons, token estimates, and rolled-up child `STATE_ROOT` digests. Empty child shards (`len(sub_recs) == 0`, e.g., after ADR single-table consolidation) bypass hysteresis retention and auto-evacuate cleanly.
5. **`# === [ADRS] ===`:** *(Present in root `TOKENME.txt`)* Canonical single-table Merkle provenance ledger for all decision records in `docs/adr/` (or `docs/decisions/` fallback), including `[L1-L<N>]` line spans. Files governed by `# === [ADRS] ===` are excluded from `# === [FILES] ===` while their Markdown headings remain indexed in `workspace_sig_map` for `[TOPOLOGY]` verification.
6. **`# === [FILES] ===`:** Unified 5-column GFM pipe table parsed delimiter-first (backtick- and pipe-safe) covering source code, configs, governance files, non-ADR specs, and opaque assets:
   ```markdown
   | Path & Span | Archetype & Budget | Hash (`content:struct`) | Deterministic AST / Structural Signature | Declarative Role & Invariants |
   ```
7. **`# === [QUARANTINE] ===`:** *(Present only if faulted files exist)* Fail-closed isolation ledger for files with binary null bytes, oversize text ($>1\text{ MiB}$), invalid UTF-8, or Python `SyntaxError` (`ADR-006`).

### 4.2 Self-Consuming Bootstrap Prompts, 9-Archetype Matrix (`GOVERNANCE`), Non-Blocking Budget Advisories (`ADR-017`), & Non-Python Symbol Registry (`ADR-011`, `ADR-018`)
* **State $T=0 \rightarrow T=1$ Self-Consumption:** On a cold `--init`, `tokenme-sync.py` injects `# [BOOTSTRAP_REQUIRED: ...]` instructions directly above `[PURPOSE]` and `[TOPOLOGY]`, and sets file summaries to `[BOOTSTRAP_REQUIRED]`. Once an agent populates those slots and runs `python tokenme-sync.py --sync`, the script validates byte budgets, stamps `[#sig:xxxxxx]` locks, and automatically deletes the bootstrap prompt comments (`0` permanent prompt tax).
* **9-Archetype Logarithmic Byte Budgets (`ADR-011`, `ADR-013`, `ADR-016` HC-05, `ADR-018`):** Every tracked file is classified into one of 9 archetypes (`ORCHESTRATOR`, `DOMAIN_CODE`, `DATA_SCHEMA`, `SPEC_DOC`, `GOVERNANCE`, `BUILD_CONFIG`, `TEST_SUITE`, `BARREL_INIT`, `OPAQUE_ASSET`):
  * **`GOVERNANCE` (`T_base=22`, `k_scale=12`, `T_max=75`):** Routes ignore files (`.gitignore`, `.claspignore`, `.dockerignore`, `.npmignore`, `*.ignore` $\rightarrow$ `ignore_rules=<N>`, sequence-ordered rule hash), legal notices (`LICENSE*`, `COPYING*`, `NOTICE*` $\rightarrow$ `license=[...]`, full normalized text hash), and normative rules (`AGENTS.md`, `CLAUDE.md`, `SECURITY.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md` $\rightarrow$ `secs=[...]`, full normalized text hash with zero silent prose auto-ack).
  * **`SPEC_DOC`:** Narrative Markdown/plaintext docs (`README.md`, non-ADR `*.md`, `.txt`, text-readable `.doc*` stubs) retain `ADR-011` skeleton-only `struct_6hex` so typo/prose edits Zero-Touch Auto-Ack.
  * **Compound JSON Templates (`BUILD_CONFIG`):** `*.json`, `*.jsonc`, and `*.json.*` (`*.json.example`, `*.json.template`, `*.json.sample`) parse via `json.loads()` when valid and fail closed to `config_template` when placeholders prevent JSON parsing.
  * Using $k_{\text{safe}} = 2.8\text{ UTF-8 B/tok}$, `tokenme-sync.py` computes logarithmic target budget $B_{\text{target}}$ and $1.25\times$ hard byte ceiling $B_{\text{hard}}$, pruning Python AST signatures across 3 progressive stages (Stage 0: Full $\rightarrow$ Stage 1: Public API $\rightarrow$ Stage 2: Method Folding `ClassName[Nm]`).
* **Non-Blocking `BUDGET_OVERAGE` Advisories & Cryptographic Overage Locks (`ADR-017`):**
  * Byte-ceiling and edge-count overruns across `[PURPOSE]`, `[TOPOLOGY]`, and `[FILES]` Column 5 **never** mutate `TOKENME*.txt` with in-band `[BUDGET_EXCEEDED]` tags and **never** fail `--check` (`Exit 0`). Instead, `tokenme-sync.py` strips system tags (`[#sig:xxxxxx]`, `[#ovrd:xxxxxx]`, and `[SIG_DRIFT: s0->s1]`) prior to measuring prose UTF-8 bytes and emits out-of-band `[WARN: BUDGET_OVERAGE]` diagnostics to `stderr` (and `BUDGET_OVERAGE (ADVISORY)` items in `--triage`, reporting `STATE: CLEAN | ADVISORIES: k` when zero blocking issues exist).
  * To permanently silence a `BUDGET_OVERAGE` advisory on a genuinely high-entropy artifact without introducing a static token susceptible to LLM few-shot imitation, a human maintainer can stamp a content-bound cryptographic lock `[#ovrd:xxxxxx]` ($\text{SHA256}(\texttt{"TOKENME\_OVRD\_V1:"} \Vert \text{Norm}(S))_{[0:6]}$) via the interactive TTY-gated `--override-budget <target>` command. Any forged or prose-invalidated `[#ovrd:xxxxxx]` fails `--check` (`Exit 2`) and is automatically stripped during `--sync` (`[WARN: INVALID_OVRD_STRIPPED]`).
* **Manifest-Fed Non-Python `Column 4` Symbol Registry (`ADR-006`, `ADR-018`):** For languages without a registered native extractor in `SYMBOL_EXTRACTORS` (`.gs`, `.mjs`, `.ts`, `.ps1`, `.rs`, `.go`, `.yml`), agents may replace `[AGENT_POPULATE_SYMBOLS]` in Column 4 with `syms=[fnA, Class.method]` or `keys=[k1, k2]`. `--sync` preserves valid Column 4 declarations and injects each identifier into `workspace_sig_map[rel_path]` backed by the file's comment-stripped `struct_6hex`. Unreferenced `[AGENT_POPULATE_SYMBOLS]` stubs emit a non-blocking `[ADVISORY: UNPOPULATED_SYMBOLS]` note on `stderr` and pass `--check` with `Exit 0`.

### 4.3 String-Safe Comment Stripping, Dual-Hash Auto-Ack, & Stateless `[SIG_DRIFT: s0->s1]` Locks (`ADR-016` HC-02, `ADR-018`)
Column 3 of `# === [FILES] ===` pairs an 8-hex LF-normalized SHA-256 content hash (`content_8hex`) with a 6-hex structural signature (`struct_6hex`):
* **String-Safe Polyglot Comment Stripping:** For Python, `struct_6hex` is derived from exact `ast` structure. For non-Python source files, an $\mathcal{O}(N)$ string-literal-aware lexer strips C/JS/TS/GAS (`/* ... */`, `//`), PowerShell (`<# ... #>`, `#`), VBA (`'`, `Rem `), and hash-config (`#`) comments while preserving quoted string literals (e.g., `"https://..."`) and here-strings.
* **Zero-Touch Auto-Ack ($s_0 = s_1$):** When a commit adds JSDoc, PEP 257 docstrings, `.SYNOPSIS` headers, or inline comments without mutating executable structure, `content_8hex` changes while `struct_6hex` stays identical. `--sync` seals `c1:s1` and refreshes `[L1-L<N>]` automatically.
* **Stateless Column 5 Structural Drift Locking ($s_0 \neq s_1$):** When executable or `GOVERNANCE` structure changes on a hydrated row, `--sync` stamps `c1:s1` in Column 3 and prepends `[SIG_DRIFT: s0->s1] ` to Column 5 (coalescing consecutive pre-docs syncs against `orig_s0`, auto-healing if reverted to `orig_s0`, and insulating the prefix from byte-budget calculations). Both `--triage` (`STALE_HASH`) and `--check` (`Exit 2`) flag active `[SIG_DRIFT: ...]` markers until a shell-restricted documentation agent updates/verifies Column 5 and removes the prefix—or an operator runs `python tokenme-sync.py --ack <path>`.

---

## 5. Clamped Hop-Distance Sharding & Hysteresis Compaction (`ADR-012`, `ADR-013`, `ADR-016`)

### 5.1 Clamped Hop-Distance Threshold Relaxation ($S_{\text{trigger}}(d)$)
Because root `TOKENME.txt` ($d=0$) is read on every session handoff while deeper subdirectory shards ($d \ge 1$) are loaded conditionally on demand, `tokenme-sync.py` relaxes shard split ceilings linearly by $\alpha = 0.50$ per directory hop up to an asymptotic terminal cap of $S_{\max} = 4,000\text{ tokens}$ ($11,200\text{ B}$) at $d \ge 4$:

$$S_{\text{trigger}}(d) = \min\left(4000, \;\lfloor 1500 \cdot (1 + 0.50 \cdot d) \rfloor\right)$$

| Hop Depth ($d$) | Epistemic Role | Split Ceiling $T_{\text{split}}(d)$ | UTF-8 Byte Ceiling ($k_{\text{safe}}=2.8$) | Hysteresis Merge Floor $T_{\text{merge}}(d)$ ($35\%$) |
| :--- | :--- | :--- | :--- | :--- |
| **$d = 0$ (Monolith)** | Unsharded Single-File Repo | $3,000\text{ tok}$ | $8,400\text{ B}$ | N/A |
| **$d = 0$ (Sharded Root)** | `L1_ROOT` Mipmap Router | $1,500\text{ tok}$ | $4,200\text{ B}$ | N/A |
| **$d = 1$** | First-Level Subdirectory Shard | $2,250\text{ tok}$ | $6,300\text{ B}$ | $787\text{ tok}$ ($2,204\text{ B}$) |
| **$d = 2$** | Second-Level Subdirectory Shard | $3,000\text{ tok}$ | $8,400\text{ B}$ | $1,050\text{ tok}$ ($2,940\text{ B}$) |
| **$d = 3$** | Third-Level Subdirectory Shard | $3,750\text{ tok}$ | $10,500\text{ B}$ | $1,312\text{ tok}$ ($3,674\text{ B}$) |
| **$d \ge 4$** | Terminal Leaf Shard Cap ($S_{\max}$) | $4,000\text{ tok}$ | $11,200\text{ B}$ | $1,400\text{ tok}$ ($3,920\text{ B}$) |

* **Subdirectory Sharding Triggers & Guards (`ADR-003`, `ADR-009`, `ADR-012`):** A subdirectory spawns `<subdir>/TOKENME.<slug>.txt` when it contains $\ge 2$ files (`MIN_SPLIT_SECTIONS`), meets the $25\%$ child viability floor ($\ge 375\text{ tok}$), and exceeds either `OPAQUE_SHARD_COUNT_THRESHOLD >= 8`, `SHARD_TRIGGER_SYMBOLS > 75`, or its parent hop token ceiling. Adding `<!-- TOKENME:ATOMIC_MONOLITH=true -->` (or `# ATOMIC_MONOLITH: true`) exempts tightly coupled modules from sharding.
* **Hysteresis Retention, Empty-Shard Evacuation, & `--compact` Coalescing (`ADR-013`, `ADR-018`):** Once a child shard exists with $\ge 1$ file, standard `--sync` runs never automatically delete it when code contracts, preventing shard thrashing across commits. If a child shard shrinks to $\le 35\%$ of its split ceiling *and* merging it keeps the parent shard $\le 65\%$ of the parent's ceiling, `tokenme-sync.py` emits `[WARN: COMPACT_ELIGIBLE]`. Passing `--compact` coalesces the child shard back into root `TOKENME.txt`, promotes inter-module `[TOPOLOGY]` edges, and converts intra-module edges into inline `[Coupling: -> ...]` notes. If a child shard reaches zero `# === [FILES] ===` entries (`len(sub_recs) == 0`), `--sync` evacuates and unlinks it automatically.

```mermaid
%%{init: {'theme': 'base', 'flowchart': {'wrappingWidth': 360, 'nodeSpacing': 35, 'rankSpacing': 45, 'curve': 'basis'}, 'themeVariables': { 'primaryColor': '#1e293b', 'primaryTextColor': '#f8fafc', 'primaryBorderColor': '#64748b', 'lineColor': '#94a3b8', 'edgeLabelBackground': '#0f172a', 'fontFamily': 'Consolas, monospace', 'fontSize': '15px'}}}%%
flowchart TB
    Start(["Turn 1: Agent or CI Invokes TOKENME v2.2"])
    ModeGate{"Execution Context?"}

    subgraph ReadPath["Retrieval Path: Mipmap Routing (ADR-003 / ADR-012)"]
        direction TB
        RootRead["<b>Read /TOKENME.txt (d=0 Router)</b><br/>Verify # STATE_ROOT + [PURPOSE] + [TOPOLOGY] + [ADRS]<br/>(<= 1,500 Sharded / <= 3,000 Monolith Tokens)"]
        ShardHop["<b>Conditional Hop (d>=1): <subdir>/TOKENME.<slug>.txt</b><br/>Relaxed Ceiling S_trigger(d) up to 4,000 Tokens"]
        SurgicalRead["<b>Surgical L3 Read [L1-Ln] or .l3.txt Sidecar</b><br/>Zero Blind Grep / Zero Raw L4 Binary Ingestion"]
        RootRead ==> ShardHop ==> SurgicalRead
    end

    subgraph MaintPath["Maintenance Path: Deterministic Triage & Drift Locks (ADR-015 / ADR-018)"]
        direction TB
        TriageCmd["<b>python tokenme-sync.py --triage</b><br/>In-Memory Scan Across All Shards (0 LLM Tokens)"]
        AutoAck["<b>Dual-Hash Auto-Ack (content:struct)</b><br/>Comment/JSDoc Edits Auto-Seal on --sync"]
        DiffGate{"Stale Struct Hash or<br/>[SIG_DRIFT: s0->s1]?"}
        MinorAck["<b>MINOR_DELTA / Touch-to-Ack</b><br/>Delete [SIG_DRIFT] in Col 5 or Run --ack <file>"]
        MajorEdit["<b>MAJOR_DELTA / UNFILLED_BOOTSTRAP</b><br/>Update Role Summary & Run --sync + --check"]
        TriageCmd ==> AutoAck ==> DiffGate
        DiffGate -->|"Minor / Unchanged Contract"| MinorAck
        DiffGate -->|"Major / Unfilled"| MajorEdit
    end

    Start ==> ModeGate
    ModeGate -->|"Feature / Audit Task"| RootRead
    ModeGate -->|"Post-Edit / Pre-Commit"| TriageCmd

    style Start fill:#0f172a,stroke:#38bdf8,stroke-width:2px,color:#f8fafc
    style ModeGate fill:#312e81,stroke:#a5b4fc,stroke-width:2px,color:#f8fafc
    style ReadPath fill:#0f172a,stroke:#475569,stroke-width:2px,color:#e2e8f0
    style MaintPath fill:#0f172a,stroke:#475569,stroke-width:2px,color:#e2e8f0
    style RootRead fill:#1e1b4b,stroke:#818cf8,stroke-width:2px,color:#f8fafc
    style ShardHop fill:#1e293b,stroke:#64748b,stroke-width:2px,color:#e2e8f0
    style SurgicalRead fill:#052e16,stroke:#22c55e,stroke-width:2px,color:#dcfce7
    style TriageCmd fill:#1e1b4b,stroke:#818cf8,stroke-width:2px,color:#f8fafc
    style AutoAck fill:#052e16,stroke:#22c55e,stroke-width:2px,color:#dcfce7
    style DiffGate fill:#2e2310,stroke:#f59e0b,stroke-width:2px,color:#fde68a
    style MinorAck fill:#052e16,stroke:#4ade80,stroke-width:2px,color:#dcfce7
    style MajorEdit fill:#3b2f0b,stroke:#eab308,stroke-width:2px,color:#fef08a
```

---

## 6. Multi-Tier Merkle Verification & Opaque `L4` Sidecars (`ADR-007`..`ADR-010`)

### 6.1 Hierarchical 3-Tuple Decision Record Grammar (`ADR-007`, `ADR-010` HC-03)
`tokenme-sync.py` resolves decision records from `docs/adr/` (primary) or `docs/decisions/` (fallback if `docs/adr/` is absent), enforcing uniqueness on both Record IDs and leaf hashes:
```ebnf
Filename   := RecordID "_" ISODate "_" TitleSlug ".md" ;
RecordID   := ("ADR" | "IDR") "-" Alnum{3,6} ;
ISODate    := Digit{4} "-" Digit{2} "-" Digit{2} ;
TitleSlug  := Word ("-" Word)* ;
```

### 6.2 Cross-OS Canonical Hashing & `STATE_ROOT` Cascade (`ADR-008`)
All text bytes are CRLF-normalized in memory ($\text{replace}(\text{`\textbackslash r\textbackslash n'}, \text{`\textbackslash n'})$) before hashing:
1. **Tier 1 (Leaf ADR & Sidecar Digests):** Each decision record in `# === [ADRS] ===` and each `.l3.txt` sidecar is hashed to $L_{\text{leaf}} = 6$ hex characters (`--leaf-len 6..64`).
2. **Tier 2 (Child Shard Rollup):** Each mounted `<subdir>/TOKENME.<slug>.txt` shard computes its own `STATE_ROOT` (coupled with any local `<subdir>/AGENTS.md`) and registers it in root `# === [SHARDS] ===`.
3. **Tier 3 (Root `STATE_ROOT`):** Computed over `CanonicalBytes(AGENTS.md) + "\n---\n" + CanonicalBytes(TOKENME_masked.txt)` to $L_{\text{root}} = 8$ hex characters (`--root-len 8..64`). Running `python tokenme-sync.py --check` verifies the entire Merkle tree, child shard roots, `[SIG_DRIFT:` locks, `.l3.txt` source hashes, and `ADR-014` single-state isolation in **$< 2.0\text{ ms}$**.

### 6.3 Opaque Assets, Vector Schematics & In-Place `L4` Sidecars (`ADR-009`, `ADR-010` ERR-01/02)
1. **Pre-Filter Icon Gate (`stdlib` Geometry & DOM Check):** Excludes raster images $< 512\text{ B}$ or $< 128 \times 128\text{ px}$ (via exact PNG `IHDR` `hdr[12:16]` / `hdr[16:24]`, GIF, and JPEG `SOF0`/`SOF2` header unpacking) and `.svg` files $< 2,048\text{ B}$ lacking `<text>` or `id=` attributes.
2. **Modality-Weighted `L4` Demotion (`[L4_DEMOTED]`):** Assets exceeding modality thresholds (Scanned/Flat PDF $> 5\text{ pages} \lor > 5\text{ MB}$; Native Vector PDF $> 15\text{ pages} \lor > 10\text{ MB}$; Raster/CAD $> 10\text{ MB}$) remain in place on disk and receive an adjacent `<filename>.<ext>.l3.txt` surrogate stub bound by `# L4_SOURCE_HASH: <12-hex>`.

---

## 7. Deterministic Agent Triage (`--triage`), Atomic `--ack`, & CLI Quickstart (`ADR-015`..`ADR-018`)

Instead of forcing a maintenance agent to read every `TOKENME` shard to discover stale entries, `tokenme-sync.py` acts as an active, zero-token work-queue dispatcher:

```bash
# 1. Scaffold a cold repository (creates TOKENME.txt and Profile A AGENTS.md if missing)
python tokenme-sync.py --init

# 2. Emit the deterministic maintenance work queue (0 LLM tokens when STATE: CLEAN; non-blocking ADVISORIES shown separately)
python tokenme-sync.py --triage

# 3. Synchronize coordinates, auto-ack comment edits, lock [#sig:xxxxxx] tags, and flag [SIG_DRIFT]
python tokenme-sync.py --sync

# 4. Atomically acknowledge structural internal edits whose role summary remains valid
python tokenme-sync.py --ack path/to/modified_file.py

# 5. Coalesce contracted child shards below the 35% hysteresis floor into parent
python tokenme-sync.py --sync --compact

# 6. Run fast (<2ms) read-only Merkle, shard, [SIG_DRIFT], [#ovrd], sidecar, and ADR-014 verification in CI
python tokenme-sync.py --check

# 7. Run the standard-library verification suites (ADR-001 through ADR-018)
python -m unittest discover -v

# 8. Human-only interactive budget overage lock (hidden from --help; requires interactive TTY + 4-char CSPRNG challenge)
python tokenme-sync.py --override-budget path/to/complex_file.py
python tokenme-sync.py --override-budget PURPOSE
python tokenme-sync.py --override-budget TOPOLOGY
```

> [!NOTE]
> **Human-Only `--override-budget <target>` Gate (`ADR-017`):** `--override-budget` accepts `<rel_file_path>`, `PURPOSE`, `TOPOLOGY`, `<shard_path>:PURPOSE`, or `<shard_path>:TOPOLOGY`. It is intentionally hidden from `--help` (`argparse.SUPPRESS`), omitted from `AGENTS.md` and `--triage`, requires an interactive TTY (`sys.stdin.isatty() and sys.stdout.isatty()`), and verifies a live 4-character CSPRNG challenge code directly from the controlling terminal (`CONIN$` on Windows, `/dev/tty` on POSIX) before stamping `[#ovrd:xxxxxx]` and cascading `STATE_ROOT`.

---

## 8. Declarative Maintenance Execution Profiles (`ADR-014`, `ADR-016` HC-07, `ADR-018`)

By default, `TOKENME` v2.2 ships with **Profile A (Decoupled Cold Triage)** active in `AGENTS.md`. To prevent BPE token waste and transformer semantic priming (logit bleed from commented-out instructions), inactive profiles are never stored inside `AGENTS.md` (and `python tokenme-sync.py --check` explicitly rejects `<!--` comments in `AGENTS.md`).

### Switching to Profile B (Bounded Opportunistic Write-Back)
For workflows dominated by short, surgical agent sessions ($T_{\text{ctx}} \le 35,000\text{ tokens} \approx 98\text{ KB}$), you can leverage the active agent's warm KV prompt cache to update declaratives inline prior to session termination. Replace Section 2 (`## 2. Epistemic State & Declarative Sync...`) in `AGENTS.md` with the following block and run `python tokenme-sync.py --sync`:

```markdown
## 2. Epistemic State & Declarative Sync (`TOKENME` v2.2 — Profile B) [Ref: `ADR-011`, `ADR-014`..`ADR-018`]

1. **Bounded Opportunistic Write-Back (`<= 35,000` Tokens):**
   - Before session termination, if total context is <= 35,000 tokens (98 KB), update the `TOKENME` role summary (removing any `[SIG_DRIFT: s0->s1]` prefix), non-Python `syms=[...]`/`keys=[...]` Column 4 entries, and `# === [TOPOLOGY] ===` edges for any file you created/modified whose public contract changed, then run `python tokenme-sync.py --ack <path>`.
   - Never rewrite valid summaries of read-only ingested files. If an edit is strictly internal (contract unchanged), leave the summary untouched and run `python tokenme-sync.py --ack <path>`.
   - If session context exceeds 35,000 tokens, defer all updates to `python tokenme-sync.py --triage`.
2. **Grammar & Signature Lock Rules (`[#sig:xxxxxx]`):**
   - Never write freeform prose in `# === [PURPOSE] ===` or `# === [TOPOLOGY] ===`; strictly obey the inline `SYSTEM:` / `BOUNDARY:` / `RUNTIME:` and `<File::Anchor> -> <File::Anchor> : <Mechanism>` grammars. Never manually write `[#sig:xxxxxx]` tags; let `python tokenme-sync.py --sync` auto-stamp cryptographic locks.
```

---

## 9. Contributing Native Language Extractors (`SYMBOL_EXTRACTORS`)

Per `ADR-006` and `ADR-018`, core `tokenme-sync.py` ships exclusively with Python standard-library `ast` extraction (`.py`, `.pyi`) and delegates other languages to the manifest-fed `syms=[...]` / `keys=[...]` Column 4 registry. External contributors fluent in another ecosystem (e.g., JavaScript/TypeScript/Apps Script, Rust, Go, C/C++) can add a deterministic, zero-dependency native extractor without modifying the sync, Merkle, or triage engine by registering a function in `SYMBOL_EXTRACTORS`:

```python
@dataclass(frozen=True)
class NativeExtractionResult:
    symbol_sigs: Dict[str, str]       # Maps each symbol (and "*" file digest) -> 6-hex digest
    unpruned_symbols: Set[str]        # Complete identifier set for [TOPOLOGY] verification
    column4_signature: str            # Sanitized Column 4 display string
    effective_loc: int                # Non-blank, non-comment effective LOC (L_eff)
    symbols: Tuple[SymbolSpan, ...] = ()

NativeExtractorFn = Callable[[str, str], NativeExtractionResult]

SYMBOL_EXTRACTORS: Dict[str, NativeExtractorFn] = {
    ".py": extract_python_native_symbols,
    ".pyi": extract_python_native_symbols,
}
```

### Contribution Requirements (`ADR-006` & `ADR-018` Sec 2.6)
1. **Zero Third-Party Dependencies:** Extractors MUST use only the Python $\ge 3.9$ standard library (`re`, `tokenize`, finite-state lexers, etc.)—no `pip` packages or external binaries.
2. **Deterministic Lexer/AST Parsing (No Brittle Regex Symbol Guessing):** Extractors MUST track string literals, comments, and language-specific escape rules accurately so comments and literals never produce false-positive symbols or corrupt `struct_6hex`.
3. **Fail-Closed Quarantine Compatibility:** Syntax errors in malformed source files MUST raise `SyntaxError` (or fail closed cleanly) so `scan_repository()` routes them to `# === [QUARANTINE] ===`.
4. **Sanitized Column 4 Output:** `column4_signature` MUST pass through `sanitize_table_code_cell()` (zero raw backticks, pipes, or newlines).
5. **Isolated Verification Fixtures:** Every contributed extractor MUST include an isolated `unittest` fixture suite covering comments, string literals containing comment delimiters, nested scopes, and `[TOPOLOGY]` edge validation without regressing existing `ADR-001`..`ADR-018` tests.

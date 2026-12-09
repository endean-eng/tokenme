# ADR-018: Polyglot Manifest Symbol Registry, Governance Archetype, and Stateless Structural Drift Locks

* **Status:** Implemented
* **Date:** 2026-12-01
* **Author:** Elijah N. Dean, BSME (`endean-eng` / Dean Innovative Design LLC)
* **Target Specification:** `TOKENME` v2.2 & `tokenme-sync.py` (v2.2.0)
* **Supersedes / Refines:** Preserves ADR-006 (Zero-Dependency Python AST Boundary) and ADR-010 (`HC-01` Agent-Populated Non-Python Symbols); Amends ADR-008 (`# === [ADRS] ===` Span Ownership), ADR-011 (Archetype Matrix & Polymorphic Signatures), ADR-015 (`--triage` & `--ack`), ADR-016 (`HC-01` & `HC-02` Dual-Hash Sync), and Harmonizes with ADR-017 (Non-Blocking Budget Advisories)
* **Touchpoints:** `tokenme-sync.py`, `SYMBOL_EXTRACTORS`, `strip_comments_preserving_strings()`, `strip_sig_drift_prefix()`, `GOVERNANCE`, `[SIG_DRIFT]`

---

## 1. Context & Problem Statement

Deploying `tokenme-sync.py` (`v2.1.1`) across non-Python repositories (Google Apps Script `.gs`, ES Modules `.mjs`, TypeScript `.ts`, PowerShell `.ps1`, YAML workflows, and ignore/governance dotfiles) alongside headless, shell-restricted multi-agent pipelines exposed five coupled architectural seams:

1. **The v2.0 to v2.1 Non-Python `STALE_EDGE` Regression:** Under `ADR-006` (Invariant 2) and `ADR-010` (`HC-01`), `tokenme-sync.py` intentionally restricts native AST parsing to Python (`.py`, `.pyi`) via `ast` and delegates non-Python symbol hydration (`[AGENT_POPULATE_SYMBOLS]`) to the coding agent, requiring `--sync` to preserve agent-authored symbols. However, migrating to the unified 5-column `# === [FILES] ===` table in `ADR-016` (`HC-01`) made Column 4 (`Deterministic AST / Structural Signature`) unconditionally script-overwritten on every `--sync` while wiring `[TOPOLOGY]` endpoint verification (`anchor in workspace_sig_map[file]`) solely to the disk scanner. Any non-Python code file (`.gs`, `.mjs`, `.ts`, `.rs`, `.go`) had its Column 4 reset to `[AGENT_POPULATE_SYMBOLS]` and its symbol set evaluated as $\emptyset$, injecting false-positive `# [STALE_EDGE]` errors onto every function-level edge.
2. **Multi-Line Comment Drift Defeating Dual-Hash Auto-Ack:** `scan_non_python_structural_sigs()` stripped only `#` and `//` single-line prefixes. Adding JSDoc (`/** ... */`), C-style block comments (`/* ... */`), PowerShell `.SYNOPSIS` blocks (`<# ... #>`), or VBA comments (`'`) during documentation passes altered `struct_6hex`, defeating `ADR-016` (`HC-02`) Zero-Touch Auto-Ack. Conversely, naive regex comment stripping corrupts string literals containing `//` (such as `"https://..."` URLs) or `#`.
3. **Governance Prose Auto-Ack & Dotfile Misclassification:** Normative governance files (`AGENTS.md`, `SECURITY.md`, `CONTRIBUTING.md`) routed to `SPEC_DOC` with skeleton-only Markdown hashing, allowing imperative rule edits inside bullet points to silently Auto-Ack without triage review. Simultaneously, `.gitignore`, `.claspignore`, `.clasp.json.example`, and `LICENSE` fell through to `DOMAIN_CODE`.
4. **Column 4 Backtick Table-Parser Corruption:** Markdown headings containing inline code spans (e.g., ``Plain-Text `.txt` Extension`` or ``Canonical `--triage` Stdout``) emitted raw backticks inside Column 4 (`secs=...`), breaking the `` `([^`]*)` `` capture group in `FILE_TABLE_ROW_RE` during `harvest_existing_shards()` and wiping hydrated Column 5 summaries back to `[BOOTSTRAP_REQUIRED]`.
5. **Stateless Pre-Docs `--sync` Hash Overwrite & Step-4 New-ADR Trap:** In decoupled multi-agent workflows ("Deterministic Sandwich") where an orchestrator runs `--sync` *before* a shell-restricted documentation agent runs—and runs `--sync` + `--check` *after* it exits—`v2.1.1` exhibited two state-machine failures:
   * Pre-docs `--sync` unconditionally stamped the new `content_8hex:struct_6hex` pair onto stale Column 5 summaries (`s0 != s1`), erasing `STALE_HASH` signals before `--triage` executed.
   * Extracting a new `ADR-<NNN>_*.md` file during the documentation pass caused the post-docs `--sync` to simultaneously index the file in `# === [ADRS] ===` and scaffold an unhydrated `[BOOTSTRAP_REQUIRED]` duplicate row in `# === [FILES] ===`, failing `--check` with Exit Code `2`.

---

## 2. Decision & Governing Mechanics

Where any clause in `ADR-008`, `ADR-010`, `ADR-011`, `ADR-015`, or `ADR-016` conflicts with this record, **`ADR-018` governs** for `TOKENME` v2.2 (`tokenme-sync.py` v2.2.0).

```mermaid
%%{init: {'theme': 'base', 'flowchart': {'wrappingWidth': 420, 'nodeSpacing': 40, 'rankSpacing': 45, 'curve': 'basis'}, 'themeVariables': { 'primaryColor': '#1e293b', 'primaryTextColor': '#f8fafc', 'primaryBorderColor': '#64748b', 'lineColor': '#94a3b8', 'edgeLabelBackground': '#1e293b', 'fontFamily': 'Consolas, monospace', 'fontSize': '16px'}}}%%
flowchart TB
    Start(["Run tokenme-sync.py --sync"]) --> Scan["Scan Workspace & ADR Ledger<br/>(Single-Table [ADRS] + String-Safe Comment Strip)"]
    Scan --> Harvest["Harvest Existing Shards via Pipe-Safe Parser<br/>(Preserve syms=/keys= -> Hydrate workspace_sig_map)"]
    Harvest --> DecDrift{"Did Executable / Governance<br/>struct_6hex Shift (s0 != s1)?"}

    DecDrift -- "NO (s0 == s1: Clean or Comment/Doc Edit)" --> AutoAck["Zero-Touch Auto-Ack:<br/>Stamp c1:s1 & Update [L1-Ln]"]
    DecDrift -- "YES (s0 != s1: Contract Mutated)" --> LockDrift["Stamp c1:s1 & Prepend Inline<br/>[SIG_DRIFT: orig_s0->s1] in Column 5"]

    AutoAck --> TopoLint["Validate [TOPOLOGY] Anchors Against<br/>Python AST + Manifest-Fed workspace_sig_map"]
    LockDrift --> TopoLint

    TopoLint --> DecCheck{"Post-Docs / CI Verification<br/>(--check Gate)?"}
    DecCheck -- "Clean (Zero [SIG_DRIFT] / [STALE_EDGE])" ==> CleanExit(["Exit 0: CLEAN + Merkle STATE_ROOT Sealed"])
    DecCheck -- "Unresolved Drift or Broken Anchor" ==> BlockExit(["Exit 2: Agent Updates Blurb & Deletes [SIG_DRIFT] or Runs --ack"])

    style DecDrift fill:#2e2310,stroke:#f59e0b,stroke-width:2px,color:#fde68a
    style DecCheck fill:#2e2310,stroke:#f59e0b,stroke-width:2px,color:#fde68a
    style CleanExit fill:#064e3b,stroke:#10b981,stroke-width:2px,color:#ecfdf5
    style BlockExit fill:#450a0a,stroke:#ef4444,stroke-width:2px,color:#fef2f2
```

### 2.1 Preserving `ADR-006` via Manifest-Fed Non-Python `Column 4` Symbol Registry

`tokenme-sync.py` strictly preserves `ADR-006` Invariant 2: it ships zero regex-based symbol guessers for imperative non-Python programming languages andzero non-stdlib YAML parsers. Instead, `v2.2` restores `ADR-010` (`HC-01`) inside the 5-column `# === [FILES] ===` table by treating agent-hydrated Column 4 cells as the authoritative symbol registry for unparsed languages:

1. **Canonical Column 4 Grammar:** Agents populate non-Python code files and stdlib-unparsed configs (such as `.yml`/`.yaml`) using a deterministic bracketed list matching `^(syms|keys)=\[\s*([A-Za-z0-9_.$@,\s-]*)\s*\]$` (for example, `syms=[bootstrapControlPlane, loadConfig_, MailService.send]` or `keys=[on, jobs, verify]`, with `syms=[none]` or `syms=[side-effect]` reserved for scripts without named exports).
2. **Idempotent Preservation & `workspace_sig_map` Injection:** During `--sync`, `harvest_existing_shards()` captures Column 4 prior to `[TOPOLOGY]` verification. Whenever a file lacks a registered native extractor in `SYMBOL_EXTRACTORS` and its harvested Column 4 matches the canonical grammar, `tokenme-sync.py` preserves Column 4 verbatim and binds every declared identifier $k$ into `workspace_sig_map[rel_path][k] = struct_6hex`.
3. **Fail-Safe Coarser Drift Granularity:** Because every agent-declared symbol in a non-Python file inherits the file's comment-stripped `struct_6hex` ($s$), any non-comment code mutation in that file shifts $s$, automatically flagging both Column 5 (`[SIG_DRIFT: s0->s1]`) and any `[TOPOLOGY]` edge touching that file (`# [SIG_DRIFT]`). A developer can never rename or delete a `.gs`, `.ts`, or `.rs` function without `tokenme-sync.py` flagging the contract for verification.
4. **Non-Blocking Advisory Policy for Unreferenced Stubs:** Unhydrated `[AGENT_POPULATE_SYMBOLS]` cells in Column 4 remain functionally distinct from `[BOOTSTRAP_REQUIRED]` prose placeholders in Column 5. Under `--check` and `--ack`, `[AGENT_POPULATE_SYMBOLS]` emits a non-blocking `stderr` advisory (`[ADVISORY: UNPOPULATED_SYMBOLS]`) and exits `0`, blocking with `Exit 2` **only** if a `[TOPOLOGY]` edge explicitly references an unpopulated symbol (`# [STALE_EDGE]`).

### 2.2 String-Safe Polyglot Comment Stripping & Fail-Closed Config Signatures

To ensure documentation commits (JSDoc `/** ... */`, C/JS `/* ... */` and `//`, PowerShell `<# ... #>` and `#`, VBA `'` and `Rem `, and `#` config comments) preserve Zero-Touch Auto-Ack (`s0 == s1`, `c0 != c1`) without corrupting literals:

* **Lexical State Machine (`O(N)` Single Pass):** `strip_comments_preserving_strings()` tracks language-family string boundaries (`"..."`, `'...'`, JS/TS template literals `` `...` ``, and PowerShell here-strings `@"..."@` / `@'...'@`) with language-accurate escape sequences (`\.`, `` `. ``, `""`, `''`) before stripping single-line and block comments. URL strings (`"https://..."`) and quoted `#` octothorpes remain intact.
* **Whitespace-Normalized Skeleton Digest:** Non-Python `struct_6hex` and `effective_loc` ($L_{\mathrm{eff}}$) are computed over non-empty comment-stripped lines with intra-line whitespace collapsed (`" ".join(line.split())`), insulating `struct_6hex` against comment insertions and indentation reformatting.
* **Fail-Closed Compound JSON Routing:** Files matching `*.json`, `*.jsonc`, or compound suffixes (`*.json.example`, `*.json.template`, `*.json.sample`) route through `json.loads()` inside a `try/except` block—emitting `json_keys=[...]` when valid, and failing closed to `config_template` (with comment-stripped `struct_6hex`) when placeholder tokens (`<YOUR_ID>`) make the template syntactically invalid JSON.

### 2.3 The 9th File Archetype: `GOVERNANCE` vs. `SPEC_DOC`

We introduce `GOVERNANCE` into the `ADR-011` / `ADR-016` archetype matrix (`T_base = 22`, `k_scale = 12`, `T_max = 75` tokens; soft target `62 B -> 210 B` and advisory ceiling `78 B -> 263 B` under `ADR-016` `HC-05` and `ADR-017`):

$$B_{\mathrm{target}} = \lceil 2.8 \cdot T_{\mathrm{target}} \rceil, \qquad B_{\mathrm{hard}} = \lceil 1.25 \cdot B_{\mathrm{target}} \rceil$$

| Artifact Subclass | Routed Archetype | Column 4 Deterministic Signature | `struct_6hex` Auto-Ack Invariant |
| :--- | :--- | :--- | :--- |
| **Ignore Files** (`.gitignore`, `.claspignore`, `.dockerignore`, `.npmignore`, `*.ignore`) | `GOVERNANCE` | `ignore_rules=<N>` (count of non-empty, non-comment lines) | Hashed over sequence-ordered non-comment rule lines (`#` comment edits Auto-Ack; rule or `!negation` order changes trigger `[SIG_DRIFT]`). |
| **Legal & Licensing** (`LICENSE*`, `COPYING*`, `NOTICE*`) | `GOVERNANCE` | `license=[<first non-empty line, <=40 chars>]` | Hashed over whitespace-normalized full text (`" ".join(text.split())`); **any** wording edit triggers `[SIG_DRIFT]`. |
| **Normative Agent & Repo Rules** (`AGENTS.md`, `CLAUDE.md`, `SECURITY.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`) | `GOVERNANCE` | Markdown `secs=[...]` (with `[Heading]` anchors in `workspace_sig_map`) | Hashed over whitespace-normalized full text; imperative rule edits inside bullets **never** silently Auto-Ack. |
| **Narrative & Technical Docs** (`README.md`, non-ADR `*.md`, `.txt` docs, text-readable `.doc*` stubs) | `SPEC_DOC` | Markdown `secs=[...]` or `doc_text` | Retains `ADR-011` skeleton-only `struct_6hex` (headings, code fences, pipe tables, `$$` math); routine prose/typo edits Zero-Touch Auto-Ack. |

### 2.4 Delimiter-First Pipe Parsing & Column 4 Sanitization

1. **Output Sanitization:** All Column 4 signature generators pass strings through `sanitize_table_code_cell()`, stripping backticks (`` ` ``), replacing `|` with `;`, and collapsing control characters.
2. **Delimiter-First Harvesting:** `harvest_existing_shards()` parses `# === [FILES] ===` rows by splitting on `|` pipe delimiters rather than matching `` `([^`]*)` `` backtick groups, ensuring pre-`v2.2` shards containing backticks in Column 4 migrate without dropping hydrated Column 5 summaries while preserving `ADR-017` overage lock tokens.

### 2.5 Stateless Structural Drift Locking (`[SIG_DRIFT: s0->s1]`)

To support multi-pass pipelines where `--sync` executes *before* a shell-restricted documentation agent runs and again *after* it finishes, `tokenme-sync.py` records unacknowledged structural mutations inline inside `# === [FILES] ===` Column 5. Let $(c_0, s_0)$ denote the harvested manifest hash pair and $(c_1, s_1)$ denote the live disk hash pair:

* **Identical Structure ($s_0 = s_1$, no prior `[SIG_DRIFT: ...]`):** `--sync` updates `[L1-L<N>]` and stamps `c1:s1` in place (Zero-Touch Auto-Ack).
* **Mutated Structure ($s_0 \neq s_1$ on a hydrated row):** `--sync` updates `[L1-L<N>]`, refreshes Column 4 signatures, stamps `c1:s1` in Column 3, and prepends `[SIG_DRIFT: s0->s1] ` to Column 5. If a row already carries `[SIG_DRIFT: orig_s0->prev_s1]`, consecutive pre-docs `--sync` passes preserve `orig_s0` (`[SIG_DRIFT: orig_s0->s1]`)—or auto-heal and strip the tag if code reverts to $s_1 = \mathrm{orig\_s}_0$.
* **Touch-to-Acknowledge & `--ack` Closure:**
  * A shell-restricted documentation agent inspects the code delta, updates or verifies the Column 5 summary, and deletes `[SIG_DRIFT: ...]`. Even if that pass simultaneously adds JSDoc/PEP 257 comments (`c1 -> c2`, $s_1 = s_2$), the post-docs `--sync` observes matching structural hashes ($s_1 = s_2$) with no `[SIG_DRIFT: ...]` marker, sealing `c2:s1` and post-comment `[L1-L<N>]` coordinates cleanly.
  * CLI-enabled operators and agents may alternatively run `python tokenme-sync.py --ack <path>`, which strips `[SIG_DRIFT: ...]`, updates `c:s`, and re-locks valid `[TOPOLOGY]` `[#sig:xxxxxx]` tags.
* **Verification & Budget Insulation:** Both `--triage` (`STALE_HASH`) and `--check` (`Exit 2`) flag any surviving `[SIG_DRIFT: ...]` prefix. The `[SIG_DRIFT: s0->s1] ` prefix is stripped prior to evaluating `ADR-017` UTF-8 byte budgets and overage locks so diagnostic state never triggers false budget advisories.

### 2.6 Canonical Single-Table `# === [ADRS] ===` Ownership & `SYMBOL_EXTRACTORS` Contributor Seam

1. **Single-Table ADR Ownership:** Decision records discovered in `docs/adr/` or `docs/decisions/` and indexed in `# === [ADRS] ===` are excluded from `# === [FILES] ===`. `# === [ADRS] ===` appends `[L1-L<N>]` to each artifact path for coordinate parity, and `scan_repository()` still registers each ADR's Markdown headings in `workspace_sig_map` for `[TOPOLOGY]` validation. If excluding ADRs reduces an existing child shard's `# === [FILES] ===` count to zero (`len(sub_recs) == 0`), `build_documents()` bypasses `ADR-013` hysteresis retention and evacuates the empty shard automatically.
2. **Open Contributor Extension Seam (`SYMBOL_EXTRACTORS`):** Native code extraction in `tokenme-sync.py` dispatches through `SYMBOL_EXTRACTORS: Dict[str, NativeExtractorFn]`, shipping exclusively with `.py` and `.pyi` registered. Contributors fluent in other ecosystems (JavaScript/TypeScript/Apps Script, Rust, Go, C/C++) can add deterministic, zero-dependency Python standard-library lexers/parsers by implementing `NativeExtractorFn` and registering target extensions in `SYMBOL_EXTRACTORS` alongside isolated unit fixtures, without modifying sync, Merkle, or triage internals.

> [!NOTE]
> **Single-State Instruction Isolation (`ADR-014`):** Contributor extension documentation for `SYMBOL_EXTRACTORS` belongs strictly in `ADR-018` and `README.md`, never in `AGENTS.md`, preserving zero cold-turn governance token overhead for coding agents.

---

## 3. Rejected Alternatives & Technical Postmortems (DO NOT RE-IMPLEMENT)

* **Rejected Option 1 (Regex-Based JS/TS/GAS/PS1 Symbol Guessing in Core `tokenme-sync.py`):** Implementing regular-expression function/class scrapers (`_JS_COMMENT_RE` + `^\s*function...`) directly violates `ADR-006` Invariant 2 and reopens the unbounded polyglot maintenance cliff. Naive regex comment strippers misparse JavaScript regex literals containing quotes (`/'/` swallows the remainder of the file as an unclosed string), nested `${...}` template expressions, CommonJS `exports.foo` bindings, and class methods, introducing silent `STALE_EDGE` and ghost-symbol bugs while inviting endless language feature requests.
* **Rejected Option 2 (Hand-Rolled Indentation-Rigid YAML Parser):** Splitting YAML lines on `#` (`raw_line.split("#", 1)[0]`) corrupts quoted cron strings, hex colors, and URL fragments, while hardcoded 2-space indentation checks (`^  [A-Za-z0-9_-]+:`) misfire on 4-space YAML files and indented `run: |` shell block scalars. Treating `.yml`/`.yaml` via comment-stripped `struct_6hex` plus optional agent-declared `keys=[...]` preserves determinism with zero parser fragility.
* **Rejected Option 3 (Scraping Raw `.gitignore` Globs into Column 4):** Emitting `globs=[...]` lists into Column 4 duplicates dense pattern files, bloats shard token budgets, and introduces pipe/backtick/wildcard collisions inside GFM tables. Emitting `ignore_rules=<N>` paired with sequence-ordered rule hashing provides exact drift sensitivity in `O(1)` tokens.
* **Rejected Option 4 (Hash-Clearing `PENDING` Edits or Blind Post-Run Orchestrator `--ack`):** Instructing LLM agents to manually overwrite script-owned Column 3 hashes with `PENDING` invites table-column corruption, while having an outer wrapper script run `--ack <all_modified_files>` blindly after a documentation pass masks summaries that the agent missed or failed to update. Inline `[SIG_DRIFT: s0->s1]` in Column 5 keeps Column 3 100% script-owned and fails closed if any drifted row is overlooked.
* **Rejected Option 5 (Duplicating `ADR-*.md` Across `# === [ADRS] ===` and `# === [FILES] ===` with Auto-Generated Summaries):** Auto-populating Column 5 from ADR H1 titles duplicates exact metadata already stored in `# === [ADRS] ===`, wastes ~45–60 tokens per ADR on redundant hashes and `secs=...` columns, and splits architectural provenance across two tables.

---

## 4. Consequences & Engineering Trade-Offs

* **Positive:**
  * Restores first-class `[TOPOLOGY]` identifier verification (`file.ext::Symbol`) across `.gs`, `.mjs`, `.ts`, `.ps1`, `.rs`, `.go`, and `.yml` repositories with zero third-party dependencies and zero polyglot regex tech debt.
  * Enables single-pass headless documentation closure ("Deterministic Sandwich"): comment/JSDoc additions Zero-Touch Auto-Ack, structural code mutations persist deterministically via `[SIG_DRIFT: s0->s1]` until reviewed, and newly authored `ADR-*.md` files pass `--sync` + `--check` on Pass 1.
  * Closes the normative governance security gap by forcing triage review on any text mutation inside `AGENTS.md`, `SECURITY.md`, `CONTRIBUTING.md`, `LICENSE*`, or ignore rule sets, while saving ~700–1,000 tokens in mature ADR-governed repositories by eliminating `# === [ADRS] ===` / `# === [FILES] ===` duplication.
* **Negative / Accepted Trade-Offs:**
  * **File-Level Drift Granularity on Non-Python Code:** Editing an unexported internal helper inside a `.gs` or `.ts` module shifts the file's `struct_6hex` and flags `[SIG_DRIFT: s0->s1]` (unlike Python `ast`, where function signatures hash independently), trading occasional ~250-token `MINOR_DELTA` triage checks for fail-safe rename/delete detection without native AST parsers.
  * **Declared-Contract Discipline:** For non-Python files without a registered `SYMBOL_EXTRACTORS` plugin, `workspace_sig_map` knows only the identifiers explicitly listed in `syms=[...]` / `keys=[...]` in Column 4; adding a new `[TOPOLOGY]` edge to a previously unlisted helper requires adding that symbol to Column 4.

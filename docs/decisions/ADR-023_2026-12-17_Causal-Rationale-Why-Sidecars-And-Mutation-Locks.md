# ADR-023: Opt-In Causal Rationale Sidecars (`*.why.txt`), `HUMAN_LOCKED` Mutation Gates, and Stdlib `.svg` Geometry Normalization

* **Status:** Implemented
* **Date:** 2026-12-17
* **Author:** Elijah N. Dean, BSME (`endean-eng` / Dean Innovative Design LLC)
* **Target Specification:** `TOKENME` v3.0 & `tokenme_sync.py` (v3.1.0)
* **Supersedes / Refines:** Preserves ADR-001 (Context Triad), ADR-002 (Plain-Text `.txt` Extension), ADR-006 (Zero-Dependency Stdlib CLI), and ADR-008 (Merkle `STATE_ROOT`); Extends ADR-011 (Polymorphic `[#sig]` Anchors), ADR-015 (`--triage` & `--ack`), ADR-017 (Interactive TTY CSPRNG Gating), and ADR-022 (Role Nomenclature & `*.skim.txt` Sidecars)
* **Touchpoints:** `*.why.txt`, `[+why]`, `HUMAN_LOCKED`, `STATE_ROOT`, `--triage`, `--ack`, `--check`

---

## 1. Context & Problem Statement

Through `TOKENME` v3.0 (`ADR-022`), repository rationale and structural boundaries live across three surfaces: `# === [ADRS] ===` (`TOKENME.decisions.txt`) for repository-wide architectural laws, `# === [FILES] ===` Column 5 (`Declarative Role & Invariants`) for single-line file contracts bounded by $B_{\mathrm{hard}}$ (`~53`--`490 B`), and inline comments inside hand-maintained source code (which `content_8hex:struct_6hex` dual-hashing auto-acknowledges without triage churn). Heavy `[COLD_PAYLOAD]` binaries pair with extractive read-path `*.skim.txt` sidecars mapping page and section offsets.

Dogfooding autonomous coding agents across mixed software, commercial tabular data, and hardware/fabrication repositories exposes three blind spots in that baseline:

1. **The Comment-Hostile & Tool-Regenerated Artifact Gap:** Strict `.json` files, commercial `.csv` / `.tsv` price and BOM tables, laser-cut `.svg` fabrication vectors, CAD exports (`.step`, `.dxf`), and tool-regenerated schemas cannot embed inline comments (or lose comments on export). Localized row holds, kerf-symmetry tolerances, and failed-optimization postmortems exceed Column 5 byte budgets while being too file-specific to justify standalone `docs/decisions/ADR-*.md` records.
2. **Read-Path vs. Write-Path Sidecar Asymmetry ($R_{\mathrm{mut}} \ll R_{\mathrm{read}}$):** Agents open `*.skim.txt` sidecars during passive discovery to locate offsets inside heavy binaries, whereas negative-constraint rationale is needed strictly prior to *mutating* a target file. Merging causal constraints into `*.skim.txt` would tax every passive read with write-gate tokens and mislead cold agents into treating 40-line `.csv` or `.json` files as opaque binaries they should avoid reading directly.
3. **Transient Hold Fossilization & Cosmetic Vector Churn:** A temporary operational hold (`TRANSIENT`, such as an unpriced SKU waiting on an upstream BOM sub-assembly) experiences zero local byte edits while waiting; without passive `--triage` visibility or cross-file upstream anchor watching, temporary holds silently fossilize. Conversely, binding `.svg` fabrication assets to raw file byte digests causes cosmetic editor saves (such as `inkscape:*` and `sodipodi:*` XML attributes that leave cut geometry untouched) to trip false `HUMAN_LOCKED` blocks.

## 2. Decision & Governing Mechanics

We introduce an opt-in, co-located **Causal Rationale & Write-Gate Sidecar (`<filename>.<ext>.why.txt`)** orthogonal to extractive `*.skim.txt` sidecars and governed by five deterministic invariants.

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

    Start(["Parent File or *.why.txt Inspection"]):::primary --> SigCmp{"Parent Anchor [#sig] or<br/>Watched Check [#check_sig] Drifted?"}:::decision

    SigCmp -- "No (s0 == s1)" --> TransGate{"Row Class ==<br/>TRANSIENT?"}:::decision
    TransGate -- "Yes" --> AdvOut(["--triage: ACTIVE_TRANSIENT_HOLD (ADVISORY)<br/>--check: Exit 0"]):::primary
    TransGate -- "No" --> CleanOut(["Steady-State Verified<br/>([+why] Badged & STATE_ROOT Sealed)"]):::primary

    SigCmp -- "Anchor Deleted" --> OrphanFail(["--triage: ORPHANED_WHY_ANCHOR<br/>--check & --ack: Exit 2"]):::reject
    SigCmp -- "Signature Shifted (s0 != s1)" --> LockGate{"Column 4 Carries<br/>HUMAN_LOCKED?"}:::decision

    LockGate -- "No" --> SoftDrift["--triage: WHY_ANCHOR_DRIFT /<br/>TRANSIENT_CHECK_TRIGGERED<br/>(--check: Exit 2)"]:::primary
    SoftDrift --> HeadlessAck[("tokenme --ack <parent><br/>Re-Stamps [#sig] & Seals STATE_ROOT")]:::store

    LockGate -- "Yes" --> HardDrift["--triage: VERIFY_WHY_INVARIANT<br/>(--check: Exit 2)"]:::primary
    HardDrift --> TtyGate{"Interactive Human TTY +<br/>4-Char CSPRNG Match?"}:::decision
    TtyGate -- "No (Headless Agent)" --> BlockAck(["Exit 2: WHY ACK REJECTED"]):::reject
    TtyGate -- "Yes" --> HeadlessAck
```

### 2.1 Comment-First Precedence, Opt-In Co-Location & Pre-Mutation Dereference

1. **Comment-First Precedence for Hand-Maintained Code:** Localized rationale and failed-optimization tombstones in comment-capable source code (`.py`, `.ts`, `.rs`, `.go`, `.c`, `.ps1`) belong in inline comments adjacent to the governed code block, where direct IDE `@file` edits and surgical `[Lstart-Lend]` slices read them at zero extra file-hop cost and `struct_6hex` auto-acknowledges comment edits. `*.why.txt` targets comment-hostile data/config files (`.json`, `.csv`, `.tsv`), fabrication vectors/CAD exports (`.svg`, `.step`, `.dxf`), binary payloads, tool-regenerated exports, and whole-file constraints.
2. **Strictly Opt-In Creation & Compound-Suffix Isolation:** `tokenme --init` and `tokenme --sync` never auto-scaffold empty `*.why.txt` stubs. Both `DEFAULT_IGNORE_PATTERNS` and sidecar discovery match the exact compound suffix `*.why.txt` (intercepted prior to `archetypes.extension_map`), excluding `*.why.txt` from standalone `# === [FILES] ===` rows without affecting `requirements.txt`, `CMakeLists.txt`, or plain `.txt` files.
3. **Dual-Path Pre-Mutation Agent Rule (`AGENTS.md`):** Passive reads ignore `*.why.txt` (`0` Turn-1 read tax). Before modifying, refactoring, interpolating, or deleting any file carrying `[+why]` in `TOKENME*.txt`--or before mutating any non-code asset referenced directly in an IDE session without reading `TOKENME.txt`--agents MUST check for and read any adjacent `<filename>.<ext>.why.txt` sidecar.

### 2.2 Canonical 4-Column `*.why.txt` Schema, `[+why]` Badge & Conditional Merkle Binding

Every `<parent_dir>/<filename>.<ext>.why.txt` file opens with a target-verification header followed by a 4-column GFM pipe table (`>= 1` data rows):

```text
# TOKENME WHY SIDECAR | TARGET: sales/2027_price_sheet.csv
| Anchor | Class | Constraint & Causal Rationale | Authority / Clear_Condition |
| :--- | :--- | :--- | :--- |
| `@SKU-410` `[#sig:3f8e01]` | `TRANSIENT` | Unit list price cell intentionally blank pending solenoid sub-assembly quote; do not interpolate, zero-fill, or delete row. | `Check: bom/master_bom.csv::@VALVE-12V` `[#check_sig:81c04a]` (retire once priced) |
```

* **Column 1 (`Anchor` + `[#sig:<6hex>]`):** Binds to any anchor in `workspace_sig_map[target]` (`*`, Python AST `<Symbol>` / `<Class.method>`, Markdown `[<section-slug>]`, `.csv`/`.tsv` `@<RowKey>`, `.json` keys, or `.svg` `id` / `#<id>` elements). Authors write the bare anchor; `--sync` stamps `[#sig:<6hex>]` when unstamped and never silently overwrites a drifted `[#sig:<s0>]`.
* **Column 2 (`Class`):** Controlled lifecycle enum:
  * `INVARIANT`: Standing physical, manufacturing, brand, regulatory, or schema constraint.
  * `TOMBSTONE`: Negative constraint or intentional under-optimization recording why a seemingly cleaner/faster alternative failed empirically.
  * `TRANSIENT`: Temporary operational hold awaiting a local or upstream clear condition.
* **Column 3 (`Constraint & Causal Rationale`):** Non-empty single-line causal guardrail stating both the prohibited mutation and its physical/operational cause.
* **Column 4 (`Authority / Clear_Condition`):** Recognizes reserved directive `\bHUMAN_LOCKED\b` and optional cross-file watch token `Check: <rel_path>::<anchor>` (auto-stamped with `[#check_sig:<6hex>]` on `--sync`).
* **`[+why]` Parent Badging & Budget Insulation:** `--sync` appends `[+why]` to Column 5 of the parent row in `# === [FILES] ===` (and strips it automatically if `<target>.why.txt` is deleted). `[+why]` is stripped prior to Column 5 UTF-8 byte-budget measurement and `[#ovrd:xxxxxx]` hashing so adding or removing a causal sidecar never invalidates an existing budget override lock.
* **Conditional Shard `# STATE_ROOT` Coupling:** Let $W(S)$ be the lexicographically sorted `(rel_why_posix, CanonicalBytes(why_file))` pairs targeting files in shard $S$. When $W(S) = \emptyset$, `# STATE_ROOT` uses the exact v3.0 preimage unchanged. When $W(S) \neq \emptyset$, canonical serialized bytes $C_{\mathrm{why}}(S)$ bind immediately ahead of masked manifest bytes $B_{\mathrm{manifest}}$ separated by $D_{\mathrm{sep}} = \texttt{b"\textbackslash n---\textbackslash n"}$:

$$H_{\mathrm{shard}}(S) = \mathrm{SHA256}\left(B_{\mathrm{agents}} \parallel \dots \parallel D_{\mathrm{sep}} \parallel C_{\mathrm{why}}(S) \parallel D_{\mathrm{sep}} \parallel B_{\mathrm{manifest}}\right)_{[0:L_{\mathrm{root}}]}$$

### 2.3 Stdlib `xml.etree.ElementTree` `.svg` Geometry Normalization

To prevent cosmetic vector-editor metadata saves from triggering false `HUMAN_LOCKED` blocks on `.svg` (`VECTOR_SVG`) fabrication and schematic assets without requiring custom plugins:

* `content_8hex` continues hashing raw `.svg` bytes, while `struct_6hex` (`*` and per-element `id` / `#<id>` anchors) parses the XML tree via Python stdlib `xml.etree.ElementTree`, stripping XML comments, `<metadata>`, `<namedview>`, `<title>`, `<desc>`, and editor-specific namespace attributes/elements (`inkscape:*`, `sodipodi:*`, `rdf:*`, `cc:*`, `dc:*`) while hashing sorted geometric tags, path/shape coordinates, transforms, styles, and rendered `<text>` nodes (falling back cleanly to whitespace-normalized text on malformed XML).

### 2.4 `--triage`, `HUMAN_LOCKED` TTY `--ack`, and Fast-Path `--check` Gates

| Condition | `--triage` Queue Emission | `--check` Behavior | `--ack <parent>` Behavior |
| :--- | :--- | :--- | :--- |
| Clean `TRANSIENT` row ($s_0 = s_1$, watch clean) | `ACTIVE_TRANSIENT_HOLD (ADVISORY)` (`Exit 0`) | `Exit 0` | No-op / `Exit 0` |
| Watched `Check: <path>::<anchor>` shifted | `TRANSIENT_CHECK_TRIGGERED` (Blocking) | `Exit 2` | Re-stamps `[#check_sig]` (TTY required if `HUMAN_LOCKED`; `Exit 2` if watched anchor deleted) |
| Parent anchor shifted ($s_0 \neq s_1$), non-locked | `WHY_ANCHOR_DRIFT` (Blocking) | `Exit 2` | Headless `--ack` re-stamps `[#sig:<s1>]` & cascades `STATE_ROOT` (`Exit 0`) |
| Parent anchor shifted ($s_0 \neq s_1$), `HUMAN_LOCKED` | `VERIFY_WHY_INVARIANT` (Blocking) | `Exit 2` | Headless `--ack` rejected (`Exit 2`); interactive `CONIN$` / `/dev/tty` 4-char CSPRNG challenge required |
| Missing `TARGET:` parent or deleted anchor | `ORPHANED_WHY_ANCHOR` (Blocking) | `Exit 2` | Rejected (`Exit 2`) until `.why.txt` row/header is repaired or retired |

During `tokenme --check`, live structural signatures are extracted **only** for the specific files referenced in discovered `*.why.txt` `TARGET:` and `Check:` directives (`0` files parsed when a repository contains zero `*.why.txt` sidecars), preserving sub-`2.0 ms` hot-path verification. `tokenme --check --staged` tracks all `*.why.txt` paths inside $M_{\mathrm{gov}}$ and $I_{\mathrm{gov}}$.

## 3. Rejected Alternatives & Technical Postmortems (DO NOT RE-IMPLEMENT)

* **Rejected Option 1 (Unified All-in-One Sidecar Merging `*.skim.txt` and `*.why.txt`):**
  * *Postmortem:* Extractive navigation (`*.skim.txt`) operates on the passive read path for heavy binaries, whereas causal constraints (`*.why.txt`) operate strictly on the pre-mutation write path ($R_{\mathrm{mut}} \ll R_{\mathrm{read}}$). Merging both into a single sidecar forces unnecessary causal-table token reads during passive browsing and misleads cold agents into treating small `.json` or `.csv` files carrying a `.skim.txt` file as opaque binaries they should not read directly.
* **Rejected Option 2 (Encouraging `*.why.txt` Over Inline Comments for Hand-Maintained Code):**
  * *Postmortem:* Externalizing localized code tombstones (such as hardware timing spin-wait rationale in a Python module) out of inline comments into `foo.py.why.txt` removes Chesterton's-Fence context from the immediate edit buffer whenever a developer or IDE agent (`@foo.py`) edits the code slice directly, whereas inline source comments already Zero-Touch Auto-Ack under `content_8hex:struct_6hex` dual-hashing.
* **Rejected Option 3 (Raw-Byte `*` Hashing on `.svg` Vector Assets):**
  * *Postmortem:* Hashing raw `.svg` bytes for `struct_6hex` causes routine Inkscape/illustrator viewport saves (`inkscape:zoom`, `inkscape:cx`, `sodipodi:namedview`) that leave cut paths untouched to invalidate `HUMAN_LOCKED` `[#sig]` tags and demand interactive human TTY challenges on non-geometric edits.
* **Rejected Option 4 (Passive-Only `TRANSIENT` Holds Without Triage Advisories or Cross-File `Check:` Watches):**
  * *Postmortem:* Because a file or row placed under a `TRANSIENT` hold is intentionally left unedited while waiting on an external event, its own anchor signature never drifts ($s_0 = s_1$). Without `ACTIVE_TRANSIENT_HOLD (ADVISORY)` visibility in `--triage` and stdlib `Check: <path>::<anchor>` upstream signature watching, temporary holds fossilize silently in the repository.

## 4. Consequences & Engineering Trade-Offs

### Positive

* **Cryptographic Chesterton's-Fence Protection for Non-Commentable Assets:** `.json` configs, `.csv` commercial tables, `.svg` laser-cut drawings, and binaries gain sub-file coordinate locks and `HUMAN_LOCKED` TTY protection against autonomous agent regressions without requiring full ADRs.
* **Zero Passive Token Tax & Zero-Config Baseline:** Repositories and passive read turns that do not mutate `[+why]` artifacts incur zero extra file reads and zero `--check` AST scan overhead.
* **Metadata-Immune Vector Governance:** Stdlib `xml.etree.ElementTree` geometry normalization isolates real `.svg` cut/schematic mutations from editor metadata noise with zero third-party dependencies.

### Negative / Mitigated Risks

* **Rename Coupling on `git mv`:** Moving or renaming a parent file without renaming `<file>.why.txt` and updating its `# TOKENME WHY SIDECAR | TARGET:` header breaks parent linkage.
  * *Mitigation:* Co-located `<filename>.<ext>.why.txt` naming sorts immediately adjacent to the parent file in IDEs and `git status`, and `--check` / `--triage` fail closed (`Exit 2` / `ORPHANED_WHY_ANCHOR`) if `TARGET:` and the co-located parent filename diverge.
* **Direct IDE `@file` Mutation Bypass Prior to Pre-Commit:** An IDE agent instructed directly via `@prices.csv` without reading `TOKENME.txt` first could miss the `[+why]` Column 5 badge during drafting.
  * *Mitigation:* `AGENTS.md` instructs agents to check for an adjacent `<target>.why.txt` file prior to mutating non-code assets, and `tokenme --check` / `tokenme --check --staged` blocks the commit (`Exit 2`) and rejects headless `--ack` (`Exit 2`) if a `HUMAN_LOCKED` constraint was violated.

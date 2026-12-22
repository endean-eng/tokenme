# ADR-017: Non-Blocking Budget Advisories and Interactive Cryptographic Overage Locks

* **Status:** Implemented
* **Date:** 2026-12-01
* **Author:** Elijah N. Dean, BSME (`endean-eng` / Dean Innovative Design LLC)
* **Target Specification:** `TOKENME` v2.2 & `tokenme-sync.py` (v2.2.1)
* **Supersedes / Refines:** Amends ADR-011 (Declarative Budget Validation), ADR-013 (Byte-Bounded Guardbands), ADR-015 (`--triage` Queue Taxonomy), and ADR-016 (Unified Manifest Schema); Harmonizes with ADR-018 (`[SIG_DRIFT]` Stateless Column 5 Locks)
* **Touchpoints:** `tokenme-sync.py`, `compute_ovrd_sig()`, `normalize_for_ovrd()`, `BUDGET_OVERAGE`, `--override-budget`, `--check`, `--triage`

---

## 1. Context & Problem Statement

Under ADR-011, ADR-013, and ADR-016, `tokenme-sync.py` defines deterministic UTF-8 byte ceilings across three declarative manifest zones:
1. `# === [PURPOSE] ===` blocks ($360\text{ B}$ ceiling for `L1_MONO` / `L1_ROOT`; $270\text{ B}$ ceiling for `L2_SHARD`).
2. `# === [TOPOLOGY] ===` blocks ($672\text{ B}$ / $8\text{ edges}$ for `L1_MONO`; $504\text{ B}$ / $6\text{ edges}$ for `L1_ROOT` and `L2_SHARD`).
3. `# === [FILES] ===` Column 5 (`Declarative Role & Invariants`, bounded by the archetype-and-LOC logarithmic guardband $B_{\text{hard}} = \lceil 1.25 \times B_{\text{target}} \rceil$).

While these byte ceilings calibrate target conciseness for standard modules, treating a byte-ceiling overrun as a **blocking validation error** (exiting `2` in `--check` and injecting `[BUDGET_EXCEEDED: ...]` markers directly into `TOKENME.txt`) creates four operational failure modes on high-complexity architectural artifacts:

1. **The Agent Compression Death Spiral (Negative Token ROI):** When an autonomous agent summarizes a dense orchestrator or multi-constraint specification and exceeds the byte ceiling by $10\text{–}30\text{ B}$, a hard `--check` failure (`Exit 2`) forces the agent into a multi-turn edit-and-verify loop—expending $2,500+$ prompt and completion tokens across tool calls to shave $5$ tokens off `TOKENME.txt`.
2. **Semantic Amputation of High-Entropy Invariants:** Forced to satisfy a rigid byte gate on high-fanout files, agents delete specific failure invariants, mathematical bounds, or coupling constraints in favor of vague generic descriptions, degrading epistemic utility.
3. **In-Band Manifest Mutation Pollution:** Injecting `# [BUDGET_EXCEEDED: ...]` lines or `[BUDGET_EXCEEDED: ...]` Column 5 prefixes directly into `TOKENME.txt` mutates the document payload, invalidates the ADR-008 Merkle `STATE_ROOT`, and consumes additional context tokens inside the very manifest that exceeded its budget. Furthermore, counting auto-stamped ` [#sig:xxxxxx]` tags ($14\text{ B}$ per edge) against `# === [TOPOLOGY] ===` byte limits penalizes verified edges for cryptographic overhead.
4. **In-Context Imitation of Static Exemption Flags:** Attempting to exempt complex entries with a static plain-text flag (e.g., `[#allow-long]` or an unverified Column-3 suffix) and omitting that flag from `AGENTS.md` fails against LLM in-context learning:

> [!WARNING]
> **The Few-Shot Imitation Vulnerability:** Because coding and maintenance agents ingest `TOKENME.txt` on Turn 1 (and inspect `tokenme-sync.py` when working on repository tooling), any static plain-text exemption token placed on a single complex entry in `TOKENME.txt` is immediately observed in the model's context window. Subsequent LLM sessions infer its warning-suppression semantics via few-shot imitation and replicate the static flag to bypass byte budgets on routine summaries.

---

## 2. Decision & Governing Mechanics

We amend `TOKENME` v2.2 and `tokenme-sync.py` (v2.2.1) to decouple **Cryptographic & Structural Integrity Errors** (which block CI with `Exit 2`) from **Declarative Byte-Budget Overages** (which emit out-of-band, non-blocking advisories), paired with a **Content-Bound Cryptographic Overage Lock (`[#ovrd:xxxxxx]`)** gated behind an interactive human controlling-terminal challenge.

### 2.1 Downgrading `[BUDGET_EXCEEDED]` to Out-of-Band `BUDGET_OVERAGE` Advisories

1. **Zero In-Band File Mutation:** `tokenme-sync.py` (`--sync` / default) MUST NOT write `# [BUDGET_EXCEEDED: ...]` comment lines or `[BUDGET_EXCEEDED: ...]` Column 5 prefixes into `TOKENME.txt` or child shards. Any legacy `[BUDGET_EXCEEDED: ...]` markers harvested from pre-v2.2.1 manifests are automatically stripped on `--sync`.
2. **Cryptographic Tag Exclusion from Prose Byte Counts:** Across `# === [PURPOSE] ===`, `# === [TOPOLOGY] ===`, and `# === [FILES] ===` Column 5, all system-managed tags (`[#sig:xxxxxx]`, `[#ovrd:xxxxxx]`, and ADR-018 `[SIG_DRIFT: s0->s1]` prefixes) MUST be stripped prior to computing prose UTF-8 byte lengths ($B_{\text{utf8}}$).
3. **Non-Blocking `--check` Execution (`Exit 0` on Unexempted Overage):**
   * During `python tokenme-sync.py --check` (and `--sync`), unexempted byte or edge-count overages emit structured diagnostics exclusively to `sys.stderr`:
     `[WARN: BUDGET_OVERAGE] <target> exceeds ceiling (<actual> B > <ceiling> B).`
   * Provided all Merkle `STATE_ROOT` digests, ADR leaf hashes, `.l3.txt` sidecar hashes, `[BOOTSTRAP_REQUIRED]` gates, `[STALE_EDGE]` checks, `[SIG_DRIFT]` locks, and `[#ovrd:xxxxxx]` digests are valid, `--check` **MUST exit `0`** in $< 2.0\text{ ms}$ (reading ceiling metadata directly from `STATE_TIERS` and Column 2 `(<=\d+ B)` cells without scanning source files).
4. **Advisory Partitioning in `--triage`:**
   * `python tokenme-sync.py --triage` classifies unexempted overages as `TYPE: BUDGET_OVERAGE (ADVISORY)`.
   * When zero blocking discrepancies exist and $k \ge 1$ unexempted budget overages are present, `--triage` emits `=== TOKENME MAINTENANCE QUEUE (STATE: CLEAN | ADVISORIES: k) ===` and `python tokenme-sync.py --triage --check` exits `0`.

### 2.2 Content-Bound Cryptographic Overage Lock (`[#ovrd:xxxxxx]`)

To allow a human maintainer to silence `BUDGET_OVERAGE` advisories on genuinely high-entropy entries without introducing a clonable text token, overrides are cryptographically bound to the normalized declarative text:

1. **Normalization & `ADR-018` `[SIG_DRIFT]` Insulation:**
   Let $\text{Norm}(S)$ denote the UTF-8 string $S$ after:
   * Stripping any leading ADR-018 `[SIG_DRIFT: s0->s1]` prefix and any legacy `[BUDGET_EXCEEDED: ...]` prefix;
   * Stripping all `[#sig:xxxxxx]` and `[#ovrd:xxxxxx]` tokens; and
   * Collapsing contiguous whitespace (`\s+`) to a single ASCII space (`0x20`) and trimming outer spaces.
   The 6-hex lowercase cryptographic overage lock is:
   $$\text{OVRD\_SIG}(S) = \text{SHA256}\left(\texttt{"TOKENME\_OVRD\_V1:"} \;\Vert\; \text{Norm}(S)\right)_{[0:6]}$$
2. **Canonical Placement Grammar:**
   * **`# === [PURPOSE] ===`:** Appended to the final line after `[#sig:xxxxxx]`: `RUNTIME: ... [#sig:a1b2c3] [#ovrd:9f8e7d]`.
   * **`# === [TOPOLOGY] ===`:** Emitted as a standalone directive line `# [#ovrd:9f8e7d]` immediately following the rendered edge lines, hashed over the concatenated bare edges (`<src>::<sym> -> <dst>::<sym> : <mech>` without `[#sig:xxxxxx]`). Excluding `[#sig:xxxxxx]` from $\text{Norm}(S)$ and preserving `# [#ovrd:xxxxxx]` in `run_atomic_ack()` guarantees that re-locking edge signatures via `--ack <file>` after internal code edits never invalidates a human topology override.
   * **`# === [FILES] ===`:** Appended to Column 5 (`Declarative Role & Invariants`): `| ... | Complete role and invariant summary. [#ovrd:4c2a19] |`. Column 3 remains strictly `` `content_8hex:struct_6hex` `` (retiring the unused 3rd regex capture group).
3. **Forgery Rejection & Mutation Auto-Invalidation:**
   * **During `--check` (`Exit 2`):** Any `[#ovrd:xxxxxx]` tag on disk whose hex value does not equal $\text{OVRD\_SIG}(S)$ fails `--check` with `Exit 2` (`invalid or forged [#ovrd:xxxxxx]`).
   * **During `--sync` (Auto-Strip):** Any mismatched `[#ovrd:xxxxxx]` tag—whether guessed/copied by an agent or invalidated because subsequent edits altered the exempted prose—is automatically stripped during `--sync`, emitting `[WARN: INVALID_OVRD_STRIPPED]` and restoring `[WARN: BUDGET_OVERAGE]` on `sys.stderr`.

### 2.3 Four-Layer Human-Only CLI Gate (`--override-budget <target>`)

Stamping a valid `[#ovrd:xxxxxx]` tag is restricted to `python tokenme-sync.py --override-budget <target>` (where `<target>` is `<rel_file_path>`, `PURPOSE`, `TOPOLOGY`, `<shard>:PURPOSE`, or `<shard>:TOPOLOGY`), protected by four defense layers against unattended agent execution:

1. **Layer 1 — Agent Prompt & Triage Omission:** `AGENTS.md` and `--triage` `RECOMMENDED_ACTION` strings never reference `--override-budget` or `[#ovrd:xxxxxx]`.
2. **Layer 2 — CLI `--help` Suppression (`argparse.SUPPRESS`):** `--override-budget` is registered with `help=argparse.SUPPRESS` so `python tokenme-sync.py --help` omits it from tool-discovery output; documentation lives exclusively in `README.md` and `ADR-017`.
3. **Layer 3 — Strict Interactive TTY Verification:** Execution requires `sys.stdin.isatty() and sys.stdout.isatty()`, aborting immediately (`Exit 2`) under headless subprocess runners or redirected pipes.
4. **Layer 4 — Controlling-Terminal CSPRNG Challenge (`CONIN$` / `/dev/tty`):** `tokenme-sync.py` generates a 4-character cryptographic random challenge code via `secrets.choice()` at prompt time and reads confirmation directly from the OS controlling terminal (`CONIN$` on Windows, `/dev/tty` on POSIX), blocking static `yes |` pipes and pre-computed stdin buffers.

```mermaid
%%{init: {'theme': 'base', 'flowchart': {'wrappingWidth': 400, 'nodeSpacing': 38, 'rankSpacing': 44, 'curve': 'basis'}, 'themeVariables': { 'primaryColor': '#1e293b', 'primaryTextColor': '#f8fafc', 'primaryBorderColor': '#64748b', 'lineColor': '#94a3b8', 'edgeLabelBackground': '#0f172a', 'fontFamily': 'Consolas, monospace', 'fontSize': '15px'}}}%%
flowchart TB
    Start(["Run tokenme-sync.py (--sync / --check / --triage)"])
    NormStep["Strip [SIG_DRIFT], [#sig], & [#ovrd] Tags;<br/>Measure Clean Prose UTF-8 Bytes (B_utf8)"]
    DecHasTag{"Is [#ovrd:xxxxxx]<br/>Present on Entry?"}
    DecVerify{"Does [#ovrd] Match<br/>OVRD_SIG(S)?"}
    DecMode{"Running Read-Only<br/>--check Mode?"}
    FailForged(["Exit 2: Invalid or Forged [#ovrd] Lock"])
    StripInvalid["Strip Invalid [#ovrd] on --sync &<br/>Emit [WARN: INVALID_OVRD_STRIPPED]"]
    PassExempt["Valid Lock: Suppress Budget Warning &<br/>Preserve [#ovrd:xxxxxx]"]
    DecOver{"Does B_utf8 or Edge Count<br/>Exceed Tier / File Ceiling?"}
    PassClean["Within Budget:<br/>Preserve Clean Entry"]
    EmitWarn["Emit Out-of-Band [WARN: BUDGET_OVERAGE] on stderr<br/>(Zero In-File Mutation; --check Exits 0)"]
    HumanGate["Optional Human CLI:<br/><b>python tokenme-sync.py --override-budget TARGET</b>"]
    DecTTY{"isatty() + Controlling TTY<br/>4-Char CSPRNG Challenge?"}
    BlockAgent(["Exit 2: Headless / Piped Agent Blocked"])
    StampLock["Stamp [#ovrd:xxxxxx] & Cascade STATE_ROOT"]
    CleanExit(["Exit 0: Epistemic State Verified CLEAN"])

    Start ==> NormStep
    NormStep --> DecHasTag
    DecHasTag -- "YES" --> DecVerify
    DecHasTag -- "NO" --> DecOver
    DecVerify -- "YES" --> PassExempt
    DecVerify -- "NO (Forged / Prose Edited)" --> DecMode
    DecMode -- "YES (--check)" ==> FailForged
    DecMode -- "NO (--sync)" --> StripInvalid
    StripInvalid --> DecOver
    DecOver -- "NO (<= Ceiling)" --> PassClean
    DecOver -- "YES (> Ceiling)" --> EmitWarn

    EmitWarn -. "Maintainer Opt-In" .-> HumanGate
    HumanGate --> DecTTY
    DecTTY -- "NO" ==> BlockAgent
    DecTTY -- "YES" ==> StampLock

    PassExempt ==> CleanExit
    PassClean ==> CleanExit
    EmitWarn ==> CleanExit
    StampLock ==> CleanExit

    style Start fill:#0f172a,stroke:#38bdf8,stroke-width:2px,color:#f8fafc
    style CleanExit fill:#064e3b,stroke:#10b981,stroke-width:2px,color:#ecfdf5
    style FailForged fill:#450a0a,stroke:#ef4444,stroke-width:2px,color:#fef2f2
    style BlockAgent fill:#450a0a,stroke:#ef4444,stroke-width:2px,color:#fef2f2
    style DecHasTag fill:#2e2310,stroke:#f59e0b,stroke-width:2px,color:#fde68a
    style DecVerify fill:#2e2310,stroke:#f59e0b,stroke-width:2px,color:#fde68a
    style DecMode fill:#2e2310,stroke:#f59e0b,stroke-width:2px,color:#fde68a
    style DecOver fill:#2e2310,stroke:#f59e0b,stroke-width:2px,color:#fde68a
    style DecTTY fill:#2e2310,stroke:#f59e0b,stroke-width:2px,color:#fde68a
    style StampLock fill:#1e1b4b,stroke:#818cf8,stroke-width:2px,color:#e0e7ff
```

---

## 3. Cross-ADR Specification Amendments

| Target ADR | Section Amended | Governing Rule in ADR-017 |
| :--- | :--- | :--- |
| **ADR-011** | Sec 2.1 & Sec 3.2 (`[BUDGET_EXCEEDED]`) | Abolishes in-file `[BUDGET_EXCEEDED]` injection and removes `[#sig:xxxxxx]` bytes from `[TOPOLOGY]` prose byte measurements. Overages emit `stderr` `[WARN: BUDGET_OVERAGE]` advisories. |
| **ADR-013** | Sec 2.2 ($B_{\text{hard}}$ Guardband) | $B_{\text{hard}} = \lceil 1.25 \times B_{\text{target}} \rceil$ transitions from a blocking `--check` error threshold to the trigger threshold for non-blocking `BUDGET_OVERAGE` advisories unless sealed by `[#ovrd:xxxxxx]`. |
| **ADR-015** | Sec 2.1 (`--triage` Taxonomy) | Adds non-blocking `BUDGET_OVERAGE (ADVISORY)`. Queues containing zero blocking items report `STATE: CLEAN (ADVISORIES: k)` and pass `--triage --check` with `Exit 0`. |
| **ADR-016** | Sec 2.1, Sec 2.5 & Sec 4 | Retires any Column-3 hash suffix in favor of `[#ovrd:xxxxxx]` in `[PURPOSE]`, `[TOPOLOGY]`, and `[FILES]` Column 5; exposes TTY-gated `--override-budget <target>`. |
| **ADR-018** | Sec 2.4 (`[SIG_DRIFT: s0->s1]`) | `normalize_for_ovrd()` strips `[SIG_DRIFT: s0->s1]` prior to SHA-256 evaluation so stateless structural drift locks compose with `[#ovrd:xxxxxx]` without false invalidation. |

---

## 4. Rejected Alternatives & Technical Postmortems (DO NOT RE-IMPLEMENT)

* **Rejected Option 1 (Blocking `Exit 2` on Unexempted Byte Overages in `--check`):**
  * *Postmortem:* Forces autonomous coding agents into negative-ROI compression loops ($2,500+$ tokens spent across multi-turn retries to save $< 10$ manifest tokens) and incentivizes stripping critical invariants from high-fanout orchestrators.
* **Rejected Option 2 (Secret Static Plain-Text Exemption Token or Unverified Column-3 Flag):**
  * *Postmortem:* Any static token in `TOKENME.txt` (or unhashed suffix in Column 3 `` `content:struct:flag` ``) is visible to every Turn-1 LLM context window and immediately cloned via few-shot imitation. Tying `[#ovrd:xxxxxx]` to `SHA256("TOKENME_OVRD_V1:" + Norm(S))[:6]` makes inline LLM forgery computationally infeasible.
* **Rejected Option 3 (Deterministic Hash-Prefix Challenge or Piped `y/N` Prompt on `--override-budget`):**
  * *Postmortem:* Accepting `echo y | ...` or using a deterministic substring of `OVRD_SIG` as the prompt challenge allows an agent inspecting `tokenme-sync.py` inside a pseudo-terminal harness to script or pre-compute the confirmation input. Generating a 4-character CSPRNG challenge via `secrets.choice()` and reading directly from `CONIN$` / `/dev/tty` enforces live human operator presence.
* **Rejected Option 4 (External `.tokenme-overrides.json` Sidecar):**
  * *Postmortem:* Adds dotfile clutter and permits agents with file-write tools to edit the JSON exemption list directly without computing a content digest. Inline `[#ovrd:xxxxxx]` keeps manifests self-contained and Merkle-coupled under `STATE_ROOT`.

---

## 5. Consequences & Engineering Trade-Offs

* **Elimination of Multi-Turn Compression Thrashing:** Agents no longer burn tool-call turns or fail CI pre-commit checks over minor byte overruns on complex files, while human maintainers retain full visibility via `stderr` and `--triage`.
* **Self-Invalidating Scope Discipline:** If a file's `[#ovrd:xxxxxx]`-exempted summary is later edited by an agent and made even more verbose, `Norm(S)` changes, automatically stripping the lock during `--sync` and restoring `[WARN: BUDGET_OVERAGE]`.
* **Accepted Advisory Drift Trade-Off:** Because unexempted `BUDGET_OVERAGE` items exit `0` under `--check`, verbose summaries will not block automated commits unless a maintainer or scheduled triage sweep reviews `ADVISORIES` in `--triage`. This trade-off deliberately prioritizes epistemic accuracy and session token economy over rigid byte truncation.

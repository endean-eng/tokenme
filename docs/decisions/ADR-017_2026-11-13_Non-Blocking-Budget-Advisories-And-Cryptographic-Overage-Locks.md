<!-- Target File Path: docs/adr/ADR-017_2026-11-13_Non-Blocking-Budget-Advisories-And-Cryptographic-Overage-Locks.md -->
# ADR-017: Non-Blocking Budget Advisories and Interactive Cryptographic Overage Locks

* **Status:** Implemented
* **Date:** 2026-11-13
* **Author:** Elijah N. Dean, BSME (`endean-eng` / Dean Innovative Design LLC)
* **Target Specification:** `TOKENME` v2.1 & `tokenme-sync.py` (v2.1.1)
* **Supersedes / Refines:** Amends ADR-011 (Declarative Budget Validation), ADR-013 (Byte-Bounded Guardbands), ADR-015 (`--triage` Queue Taxonomy), and ADR-016 (Unified Manifest Schema & `tokenme-sync.py` v2.1.0)

---

## 1. Context & Problem Statement

Under ADR-011, ADR-013, and ADR-016, `tokenme-sync.py` enforces tiered UTF-8 byte ceilings ($B_{\text{hard}} = \lceil 1.25 \times B_{\text{target}} \rceil$) across three declarative manifest zones:
1. `# === [PURPOSE] ===` blocks ($360\text{ B}$ root / $270\text{ B}$ shard target; $450\text{ B}$ / $338\text{ B}$ hard ceiling).
2. `# === [TOPOLOGY] ===` blocks ($672\text{ B}$ / $504\text{ B}$ target; $840\text{ B}$ / $630\text{ B}$ hard ceiling, plus edge-count bounds).
3. `# === [FILES] ===` Column 5 (`Declarative Role & Invariants`, bounded by the archetype-and-LOC logarithmic formula $B_{\text{hard}}(\text{file})$).

While the $25\%$ soft-to-hard buffer ($B_{\text{hard}} = 1.25 \times B_{\text{target}}$) absorbs normal autoregressive token-estimation variance for standard source files, treating $B_{\text{hard}}$ as a **hard validation error** (exiting non-zero in `--check` or injecting `# [BUDGET_EXCEEDED: ...]` strings into `TOKENME.txt`) creates three severe operational failure modes on high-complexity architectural artifacts:

1. **The Agent Compression Death Spiral (Negative Token ROI):** When an autonomous agent summarizes a genuinely complex orchestrator or omnibus specification (e.g., `tokenme-sync.py` or `ADR-016`) and exceeds $B_{\text{hard}}$ by $10\text{–}30$ bytes, a hard `--check` failure (Exit 2) forces the agent into an iterative edit-and-verify loop. Burning $3\text{–}4$ tool-call turns ($2,500+$ prompt and completion tokens) to shave $15$ bytes ($5$ tokens) off a manifest row yields a strongly negative net token return.
2. **Semantic Amputation of High-Entropy Constraints:** To satisfy an inflexible byte gate on a high-fanout module, agents strip exact mathematical constants, failure invariants, or edge couplings in favor of generic prose—preserving byte compliance by destroying the epistemic fidelity of `TOKENME.txt`.
3. **In-Band Manifest Mutation Pollution:** Injecting `# [BUDGET_EXCEEDED]` markers directly into `TOKENME.txt` during `--sync` mutates the document payload, alters the ADR-008 Merkle `STATE_ROOT`, and consumes additional context tokens inside the very file that exceeded its budget.

Conversely, simply adding a static plain-text exemption flag (e.g., `[#allow-long]` or `[!ovrd]`) and omitting it from `AGENTS.md` fails against LLM in-context learning:

> [!WARNING]
> **The Few-Shot Imitation Vulnerability:** Because every coding and maintenance agent ingests `TOKENME.txt` on Turn 1 (and inspects `tokenme-sync.py` when modifying repo tooling), any static plain-text exemption token placed in `TOKENME.txt` by a human is immediately observed in the LLM's context window. Subsequent agent sessions infer its suppression semantics via few-shot imitation and append the static flag to bypass byte budgets on routine blurbs.

---

## 2. Decision & Governing Mechanics

We amend `TOKENME` v2.1 and `tokenme-sync.py` (v2.1.1) to decouple **Cryptographic / Structural Integrity Errors** (which block CI and exit non-zero) from **Declarative Length Overages** (which emit non-blocking advisories), and we introduce a **Content-Bound Cryptographic Overage Lock (`[#ovrd:xxxxxx]`)** gated behind an interactive human TTY prompt.

### 2.1 Downgrading `[BUDGET_EXCEEDED]` from Hard Error to Out-of-Band Advisory

Byte-ceiling and edge-count overruns in `# === [PURPOSE] ===`, `# === [TOPOLOGY] ===`, and `# === [FILES] ===` Column 5 are reclassified from hard validation failures to non-blocking `BUDGET_OVERAGE` advisories:

1. **Zero In-Band File Pollution:** `tokenme-sync.py` (default `--sync`) MUST NOT inject `# [BUDGET_EXCEEDED: ...]` warning strings into `TOKENME.txt` or child shards. Declarative text authored in those sections is preserved verbatim on disk so `STATE_ROOT` remains deterministic and unpolluted.
2. **Non-Blocking `--check` Exit Code (`Exit 0` on Advisory):**
   * During `python tokenme-sync.py --check` (and `--sync`), unexempted length overages emit structured diagnostic lines to `stderr`:
     `[WARN: BUDGET_OVERAGE] <shard_path>:<line_anchor> (<target_id>) exceeds hard ceiling (162 B > 134 B max; target <=107 B).`
   * If all Merkle `STATE_ROOT` digests, ADR leaf hashes, `[#sig:xxxxxx]` structural locks, and `[BOOTSTRAP_REQUIRED]` gates are valid, `--check` **MUST exit `0` (`CLEAN_WITH_WARNINGS`)** even when unexempted `BUDGET_OVERAGE` warnings are present.
3. **Visibility in `--triage` (Advisory Priority):**
   * `python tokenme-sync.py --triage` includes unexempted budget overruns as an advisory queue category (`TYPE: BUDGET_OVERAGE (ADVISORY)`).
   * If a repository has zero structural/hash errors (`UNFILLED_BOOTSTRAP`, `STALE_HASH`, `UNTRACKED_ARTIFACT`, `ORPHANED_ENTRY`) and only `BUDGET_OVERAGE (ADVISORY)` items, `--triage` reports header state `STATE: CLEAN (ADVISORIES: k)` and exits `0`.

### 2.2 Content-Bound Cryptographic Overage Lock (`[#ovrd:xxxxxx]`)

To allow a human maintainer to permanently silence `BUDGET_OVERAGE` warnings on genuinely complex architectural entries without exposing a clonable static flag to LLM agents, exemption tags are cryptographically bound to the exact normalized text of the blurb or block:

1. **Cryptographic Derivation Formula:**
   Let $\text{Norm}(S)$ be the whitespace-normalized UTF-8 string of the target declarative payload with all existing `[#sig:xxxxxx]` and `[#ovrd:xxxxxx]` tags stripped and contiguous whitespace collapsed to a single ASCII space (`0x20`). The 6-hex overage lock is defined as:
   $$\text{OVRD\_SIG}(S) = \text{SHA256}\left(\texttt{"TOKENME\_OVRD\_V1:"} \;\Vert\; \text{Norm}(S)\right)_{[0:6]}$$
2. **Placement Grammar in `TOKENME.txt`:**
   * **`# === [PURPOSE] ===` Block:** Placed on the `RUNTIME:` line alongside `[#sig:xxxxxx]`, e.g., `RUNTIME: ... [#sig:a1b2c3] [#ovrd:9f8e7d]`.
   * **`# === [TOPOLOGY] ===` Block:** Placed at the end of the final edge line (or as `# [#ovrd:9f8e7d]` at the foot of the topology block) hashed over the concatenated normalized edge lines of the block.
   * **`# === [FILES] ===` Row (Column 5):** Appended to the end of the `Declarative Role & Invariants` cell:
     `| ... | Deterministic CLI synchronizer and Merkle verifier. [#ovrd:4c2a19] |`
   * **Byte-Measurement Exemption:** The trailing ` [#ovrd:xxxxxx]` token itself ($15\text{ B}$) is stripped prior to measuring $B_{\text{utf8}}$ and computing $\text{OVRD\_SIG}(S)$.
3. **Anti-Forgery & Auto-Invalidation Invariants:**
   * **Forgery Immunity:** Because an LLM cannot compute truncated SHA-256 hex digests autoregressively during text generation, any agent attempt to type a guessed tag (`[#ovrd:123456]`) or copy an existing `[#ovrd:xxxxxx]` tag from another entry will fail the equality check $\text{tag} == \text{OVRD\_SIG}(S)$.
   * **Automatic Stripping of Invalid Locks:** Whenever `tokenme-sync.py` encounters an `[#ovrd:xxxxxx]` tag whose digest does not match $\text{OVRD\_SIG}(S)$—either because an agent forged the tag or because a subsequent edit expanded/modified the exempted blurb—`tokenme-sync.py` automatically strips the invalid `[#ovrd:xxxxxx]` tag during `--sync`, restores the `BUDGET_OVERAGE` warning, and reports `[WARN: INVALID_OVRD_STRIPPED]` on `stderr`.

### 2.3 Interactive Human-Only CLI Gate (`--override-budget <target>`)

Stamping a valid `[#ovrd:xxxxxx]` lock into a manifest is restricted to a dedicated interactive CLI command:

```bash
python tokenme-sync.py --override-budget <target>
```

Where `<target>` is a repository-relative file path in `# === [FILES] ===` (e.g., `tokenme-sync.py` or `docs/adr/ADR-016_...md`) or a block selector (`PURPOSE`, `TOPOLOGY`, or `<shard_path>:PURPOSE`).

To prevent autonomous agents with bash/terminal tool access from invoking `--override-budget` programmatically after inspecting `tokenme-sync.py`, the CLI enforces a **Three-Layer Human Verification Gate**:

1. **Gate 1 — Strict Standard-Input TTY Verification (`sys.stdin.isatty()`):**
   `--override-budget` verifies that both `sys.stdin.isatty()` and `sys.stdout.isatty()` return `True`. If invoked from a non-interactive subprocess pipe, redirected stdin (`echo y | ...`), or headless agent shell runner, `tokenme-sync.py` immediately aborts with `Exit 2: --override-budget requires an interactive human TTY session.`
2. **Gate 2 — Dynamic Challenge-Code Confirmation:**
   Even in environments where an agent harness emulates a pseudo-terminal (`pty`), simple static prompts (`[y/N]`) can be bypassed via `yes |` or expect-style auto-responders. Therefore, `--override-budget` displays the current byte length vs. ceiling, generates a random 4-character alphanumeric challenge token (or displays the first 4 characters of $\text{OVRD\_SIG}(S)$), and prompts the human operator via `/dev/tty` (POSIX) or `CONIN$` (Windows) to type the exact 4-character code to confirm the override.
3. **Gate 3 — Documentation Isolation (`README.md` Only, Zero `AGENTS.md` Presence):**
   The `--override-budget` flag and `[#ovrd:xxxxxx]` mechanism are documented exclusively in human maintainer documentation (`README.md` and `ADR-017`). `AGENTS.md` and `--triage` `RECOMMENDED_ACTION` strings MUST NEVER mention `--override-budget` or `[#ovrd:xxxxxx]`.

```mermaid
%%{init: {'theme': 'base', 'flowchart': {'wrappingWidth': 400, 'nodeSpacing': 40, 'rankSpacing': 45, 'curve': 'basis'}, 'themeVariables': { 'primaryColor': '#1e293b', 'primaryTextColor': '#f8fafc', 'primaryBorderColor': '#64748b', 'lineColor': '#94a3b8', 'edgeLabelBackground': '#1e293b', 'fontFamily': 'Consolas, monospace', 'fontSize': '16px'}}}%%
flowchart TB
    Start(["🚀 Run tokenme-sync.py (--sync / --check / --triage)"])
    StripTag["Strip Any Trailing [#ovrd:xxxxxx] Tag &<br/>Measure Payload UTF-8 Bytes (B_utf8)"]
    DecOver{"Does B_utf8 Exceed<br/>Hard Ceiling (B_hard)?"}
    PassClean["Entry Within Budget:<br/>Preserve Clean State"]
    DecHasTag{"Is [#ovrd:xxxxxx]<br/>Tag Present?"}
    VerifyHash{"Does Tag Match<br/>SHA256('TOKENME_OVRD_V1:' + Norm(S))[0:6]?"}
    PassExempt["Valid Cryptographic Override:<br/>Suppress Warning & Preserve [#ovrd:xxxxxx]"]
    StripInvalid["Strip Forged / Stale [#ovrd:xxxxxx] Tag &<br/>Emit [WARN: INVALID_OVRD_STRIPPED]"]
    EmitAdvisory["Emit Out-of-Band [WARN: BUDGET_OVERAGE] on stderr<br/>(Do Not Mutate File; Exit 0 if Hashes Valid)"]
    HumanCLI["Human Operator Invokes:<br/><b>python tokenme-sync.py --override-budget &lt;target&gt;</b>"]
    DecTTY{"Interactive TTY Verified<br/>& 4-Char Challenge Typed?"}
    RejectBot(["🛑 Exit 2: Non-Interactive / Agent Invocation Blocked"])
    StampLock["Compute OVRD_SIG(S), Append [#ovrd:xxxxxx] in Manifest,<br/>& Recompute Merkle STATE_ROOT"]
    Done(["✅ Manifest Verified Clean (Exit 0)"])

    Start ==> StripTag
    StripTag --> DecOver
    DecOver -- "NO (<= B_hard)" --> PassClean
    DecOver -- "YES (> B_hard)" --> DecHasTag
    DecHasTag -- "YES" --> VerifyHash
    DecHasTag -- "NO" --> EmitAdvisory
    VerifyHash -- "YES (Valid Lock)" --> PassExempt
    VerifyHash -- "NO (Forged / Text Changed)" --> StripInvalid
    StripInvalid --> EmitAdvisory

    EmitAdvisory -. "Optional Human Exemption" .-> HumanCLI
    HumanCLI --> DecTTY
    DecTTY -- "NO (Headless / Pipe)" ==> RejectBot
    DecTTY -- "YES (Human Confirmed)" ==> StampLock

    PassClean ==> Done
    PassExempt ==> Done
    StampLock ==> Done

    style Start fill:#0f172a,stroke:#38bdf8,stroke-width:2px,color:#f8fafc
    style Done fill:#064e3b,stroke:#10b981,stroke-width:2px,color:#ecfdf5
    style RejectBot fill:#450a0a,stroke:#ef4444,stroke-width:2px,color:#fef2f2
    style DecOver fill:#2e2310,stroke:#f59e0b,stroke-width:2px,color:#fde68a
    style DecHasTag fill:#2e2310,stroke:#f59e0b,stroke-width:2px,color:#fde68a
    style VerifyHash fill:#2e2310,stroke:#f59e0b,stroke-width:2px,color:#fde68a
    style DecTTY fill:#2e2310,stroke:#f59e0b,stroke-width:2px,color:#fde68a
    style StampLock fill:#1e1b4b,stroke:#818cf8,stroke-width:2px,color:#e0e7ff
```

---

## 3. Specification Amendments & Reference Implementation Delta (`tokenme-sync.py` v2.1.1)

### 3.1 Summary of Amended Clauses Across Prior ADRs

| Target ADR | Section Amended | Governing Rule in ADR-017 |
| :--- | :--- | :--- |
| **ADR-011** | Sec 2.1 & Sec 3.2 (`# [BUDGET_EXCEEDED]`) | In-file injection of `# [BUDGET_EXCEEDED: ...]` is abolished. Budget overruns emit out-of-band `stderr` warnings (`[WARN: BUDGET_OVERAGE]`) and never corrupt `TOKENME.txt` or fail `--check`. |
| **ADR-013** | Sec 2.2 ($B_{\text{max}}$ Hard Validation Ceiling) | $B_{\text{hard}} = \lceil 1.25 \times B_{\text{target}} \rceil$ transitions from a blocking CI rejection ceiling to the trigger threshold for `BUDGET_OVERAGE` advisories (unless locked via `[#ovrd:xxxxxx]`). |
| **ADR-015** | Sec 2.1 (`--triage` Taxonomy) | Adds non-blocking Subtype `BUDGET_OVERAGE (ADVISORY)` for unexempted entries exceeding $B_{\text{hard}}$. Advisory items do not flip queue state to `DIRTY` if all structural/hash gates are clean. |
| **ADR-016** | Sec 2.1, Sec 2.5 & Sec 4 (`tokenme-sync.py` v2.1.0) | Updates `validate_purpose_and_topology()`, `build_documents()`, `run_triage()`, and `run_integrity_check()` to verify `[#ovrd:xxxxxx]` locks, emit non-blocking warnings, and expose `--override-budget <target>`. |

### 3.2 Reference Implementation Functions (`tokenme-sync.py` v2.1.1 Patch)

```python
OVRD_TAG_PATTERN = re.compile(r"\s*\[#ovrd:([0-9a-f]{6})\]")


def normalize_for_ovrd(text: str) -> str:
    """Strip [#sig:xxxxxx] and [#ovrd:xxxxxx] tags and collapse whitespace."""
    cleaned = SIG_TAG_PATTERN.sub("", text)
    cleaned = OVRD_TAG_PATTERN.sub("", cleaned)
    return re.sub(r"\s+", " ", cleaned).strip()


def compute_ovrd_sig(text: str) -> str:
    """Compute 6-hex cryptographic budget override signature for normalized blurb/block text."""
    norm = normalize_for_ovrd(text)
    payload = f"TOKENME_OVRD_V1:{norm}".encode("utf-8")
    return hashlib.sha256(payload).hexdigest()[:6]


def verify_and_clean_ovrd_tag(text: str) -> Tuple[str, bool, bool]:
    """
    Inspect text for [#ovrd:xxxxxx].
    Returns (cleaned_or_preserved_text, has_valid_ovrd, had_invalid_ovrd).
    Automatically strips forged or stale [#ovrd:xxxxxx] tags.
    """
    m = OVRD_TAG_PATTERN.search(text)
    if not m:
        return text, False, False
    recorded_sig = m.group(1).lower()
    expected_sig = compute_ovrd_sig(text)
    if recorded_sig == expected_sig:
        return text, True, False
    stripped = OVRD_TAG_PATTERN.sub("", text).strip()
    return stripped, False, True


def read_interactive_tty_line(prompt: str) -> str:
    """
    Read confirmation directly from the controlling terminal (/dev/tty or CONIN$)
    after verifying interactive TTY attachment, blocking piped or headless agent execution.
    """
    if not (sys.stdin.isatty() and sys.stdout.isatty()):
        raise RuntimeError("--override-budget requires an interactive human TTY session.")
    tty_path = "CONIN$" if os.name == "nt" else "/dev/tty"
    try:
        with open(tty_path, "r", encoding="utf-8") as tty_in:
            sys.stdout.write(prompt)
            sys.stdout.flush()
            return tty_in.readline().strip()
    except OSError as exc:
        raise RuntimeError(
            f"Unable to open controlling terminal ({tty_path}) for human verification: {exc}"
        ) from exc


def run_interactive_budget_override(root: Path, target_spec: str) -> int:
    """
    Interactive human-only CLI workflow to stamp [#ovrd:xxxxxx] on an over-budget
    [FILES] row, [PURPOSE] block, or [TOPOLOGY] block.
    """
    if not (sys.stdin.isatty() and sys.stdout.isatty()):
        sys.stderr.write(
            "ERROR: --override-budget requires an interactive human TTY session (blocked for headless agents).\n"
        )
        return 2

    # Resolve target shard and target row/block, compute expected_sig = compute_ovrd_sig(payload)
    # Prompt human with 4-char challenge code:
    # challenge = expected_sig[:4]
    # resp = read_interactive_tty_line(
    #     f"Confirm budget override for '{target_spec}' ({actual_bytes} B > {hard_bytes} B max).\n"
    #     f"Type challenge code '{challenge}' to stamp [#ovrd:{expected_sig}]: "
    # )
    # If resp != challenge: abort (Exit 2). Otherwise stamp [#ovrd:{expected_sig}] and re-stamp STATE_ROOT.
    return 0
```

---

## 4. Rejected Alternatives & Technical Postmortems (DO NOT RE-IMPLEMENT)

* **Rejected Option 1 (Unconditional Hard Failure on $B_{\text{hard}}$ Overrun in `--check`):**
  * *Postmortem:* Treating byte-budget overruns as fatal CI errors forces coding and maintenance agents into multi-turn editing loops that burn $100\times$ more runtime context tokens than the $10\text{–}30$ bytes saved in `TOKENME.txt`, or pressures agents into deleting critical operational constraints to fit an arbitrary byte limit on high-fanout files.
* **Rejected Option 2 (Secret Static Plain-Text Exemption Token, e.g., `[#allow-long]`):**
  * *Postmortem:* Security-through-obscurity fails completely on plain-text tokens inside files ingested by LLMs. Once a human places a static exemption token on a single row in `TOKENME.txt`, every subsequent agent session observes that token in its prompt context, infers its function, and replicates it across future edits. Furthermore, any agent inspecting `tokenme-sync.py` discovers the static regex literal immediately.
* **Rejected Option 3 (Non-Interactive CLI Flag or Yes/No Prompt for `--override-budget`):**
  * *Postmortem:* If `--override-budget <target>` executes non-interactively (or accepts a trivial `echo y | python tokenme-sync.py --override-budget ...` pipe), an agent with shell tool access that reads `tokenme-sync.py` can invoke the CLI flag directly to silence warnings on its own verbose output. Requiring both `isatty()` verification and direct `/dev/tty` (`CONIN\$`) 4-character challenge confirmation blocks unattended agent invocation.
* **Rejected Option 4 (External Sidecar Exemption Config File):**
  * *Postmortem:* Storing budget exemptions in `.git/config` fails to propagate across `git clone` operations, while storing them in a separate `.tokenmeignore` or `.tokenme-overrides.json` file introduces an additional repository dotfile and allows agents with file-write tools to edit the JSON file directly without computing a content hash. Embedding `[#ovrd:xxxxxx]` inline inside `TOKENME.txt` keeps the manifest self-contained while remaining cryptographically unforgeable by LLM text generation.

---

## 5. Consequences & Engineering Trade-Offs

### Positive Outcomes
* **Zero Compression Death Spirals:** Agents never get trapped in multi-turn retry loops or fail pre-commit hooks over minor prose length overruns on complex files.
* **Cryptographic Forgery & Mutation Immunity:** Because `[#ovrd:xxxxxx]` is a 6-hex SHA-256 prefix over `"TOKENME_OVRD_V1:" + Norm(S)`, agents cannot guess or copy-paste the tag in text edits, and any subsequent mutation that alters an exempted blurb automatically invalidates and strips the lock.
* **Clean Merkle `STATE_ROOT` Separation:** Moving budget notifications out of the `TOKENME.txt` file body and onto `stderr` / `--triage` prevents diagnostic strings from mutating file hashes.

### Accepted Trade-Offs & Downstream Constraints
* **Advisory Drift if Warnings Are Ignored:** Because unexempted `BUDGET_OVERAGE` items no longer fail `--check` with a non-zero exit code, overly verbose agent blurbs can enter version control if neither the agent nor the human reviews `--triage` or `stderr` warnings. However, surfacing `BUDGET_OVERAGE (ADVISORY)` items in `--triage` ensures that scheduled maintenance sweeps and human operators retain full visibility and can either tighten the prose or stamp `[#ovrd:xxxxxx]` via `--override-budget`.
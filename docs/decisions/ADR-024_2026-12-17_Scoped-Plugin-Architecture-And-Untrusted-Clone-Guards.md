# ADR-024: Scoped `.tokenme/plugins/` Hook Architecture, Untrusted-Clone Execution Guards, and Class A/B Check Asymmetry

* **Status:** Implemented
* **Date:** 2026-12-17
* **Author:** Elijah N. Dean, BSME (`endean-eng` / Dean Innovative Design LLC)
* **Target Specification:** `TOKENME` v3.0 & `tokenme_sync.py` (v3.2.0)
* **Supersedes / Refines:** Preserves ADR-001 (Context Triad), ADR-006 (Zero-Dependency Stdlib Core), and ADR-008 (Merkle `STATE_ROOT`); Extends ADR-017 (Interactive TTY CSPRNG Gating), ADR-018 (`SYMBOL_EXTRACTORS`), ADR-019 (`.tokenme/config.json`), ADR-021 (CLI Packaging), ADR-022 (`*.skim.txt`), and ADR-023 (`*.why.txt`)
* **Touchpoints:** `.tokenme/plugins/`, `.tokenme/config.json`, `PLUGIN_API_VERSION`, `--trust-plugins`, `--allow-plugins`, `STATE_ROOT`, `--check`

---

## 1. Context & Problem Statement

Under `ADR-006` and `ADR-021`, `tokenme_sync.py` operates strictly on the Python `>= 3.9` standard library with zero third-party runtime dependencies. Pairing built-in Python `ast` scanning with string-safe polyglot comment stripping (`ADR-018`), multi-stage `*.skim.txt` sidecars (`ADR-022`), and causal `*.why.txt` mutation locks (`ADR-023`) covers mainstream polyglot repositories out of the box. However, two domain-specific scaling requirements cannot be absorbed into a single core script without bloating `tokenme_sync.py` or introducing external binary dependencies:

1. **Domain-Specific Non-AST Text & Hardware Lexers (`Class A`):** Specialized repositories--such as CNC G-code, KiCad s-expression netlists, Verilog/VHDL, or PLC industrial control programs--benefit from automated `[Lstart-Lend]` symbol extraction and custom structural `struct_6hex` normalization that travel with the repository across workstations and CI pipelines.
2. **Workstation-Assisted Heavy Asset Sidecar Hydrators (`Class B`):** Engineering archives containing STEP/DXF CAD assemblies, PCB layouts, or multi-hundred-page scanned manuals frequently wrap local workstation binaries (`pdftotext`, CAD inspection CLIs) to deterministically pre-populate `*.skim.txt` coordinate maps before an agent spends multimodal tokens--yet bare CI containers and contributors without heavy CAD software installed must still be able to run `tokenme --check`.
3. **The Untrusted-Clone Arbitrary Code Execution Hazard:** Transitioning `.tokenme/` from purely declarative JSONC configuration (`ADR-019`) to executable `.tokenme/plugins/*.py` code introduces a supply-chain execution surface. Auto-importing repository Python hooks during `--check` or `--triage` would turn cloning an untrusted repository or checking out a third-party pull request into arbitrary code execution, while storing execution trust inside a git-tracked file would allow a malicious commit to alter both a plugin script and its approved hash simultaneously.

## 2. Decision & Governing Mechanics

We introduce an opt-in, path-jailed **Two-Class Repository Plugin Architecture** under `.tokenme/plugins/` governed by plain-stdlib data contracts, conditional Merkle `# STATE_ROOT` coupling, untracked local TTY SHA-256 trust stamps, and sync-time vs. check-time execution asymmetry.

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

    Start(["CLI Invocation with .tokenme/config.json"]):::primary --> DeclGate{"Any Plugins Declared<br/>in config_version: 2?"}:::decision

    DeclGate -- "No (Default)" --> Dormant["Plugin Engine Dormant<br/>(0 ms Overhead / v3.1 Preimage)"]:::primary

    DeclGate -- "Yes" --> JailCheck{"Valid Regular UTF-8 .py<br/>Inside .tokenme/plugins/?"}:::decision
    JailCheck -- "No (Symlink / Escape)" --> FailSchema(["Exit 2: Fail-Closed Config Error"]):::reject

    JailCheck -- "Yes" --> HashBind[("Compute 64-Hex LF SHA-256<br/>Bind C_plug into Root STATE_ROOT")]:::store
    HashBind --> ModeGate{"Check-Only Mode with<br/>Class B Plugins Only?"}:::decision

    ModeGate -- "Yes (Bare CI Safe Path)" --> PureCheck(["Verify STATE_ROOT, C_plug & *.skim.txt<br/>Without Importing Plugins (Exit 0/2)"]):::primary
    ModeGate -- "No (Sync or Class A Needed)" --> TrustGate{"--allow-plugins Passed OR<br/>Local git config SHA-256 Matches?"}:::decision

    TrustGate -- "No (Untrusted Clone)" --> BlockExec(["Exit 2: UNTRUSTED_PLUGIN_REQUIRED<br/>(Zero Code Imported)"]):::reject
    TrustGate -- "Yes (Authorized)" --> ExecHooks["Run Class A In-Process (importlib) &<br/>Class B in Timeout-Bounded Subprocess"]:::primary
    ExecHooks --> Done(["Seal Shards & STATE_ROOT"]):::primary
    Dormant --> Done
```

### 2.1 `.tokenme/plugins/` Path Jail & Plain-Stdlib `PLUGIN_API_VERSION = 1` Contract

1. **Explicit Declaration & Symlink-Free Path Jail:** Wildcard auto-discovery of `.tokenme/plugins/*.py` is prohibited. Active hooks must be explicitly declared in `.tokenme/config.json` (`config_version: 2`) under `plugins.symbol_extractors` or `plugins.sidecar_hydrators`, mapping lowercase file suffixes (matched longest-suffix first) to regular, non-symlink, BOM-free UTF-8 `.py` files strictly inside `.tokenme/plugins/` (`Exit 2` on `..` traversal, symlinks, missing files, or attempts to override built-in `.py`/`.pyi` Python `ast` parsing).
2. **Zero-Import Stdlib Data Contract (`PLUGIN_API_VERSION = 1`):** To guarantee identical behavior across editable `pip`/`uv` installs (`ADR-021`) and air-gapped single-file `tokenme-sync.py` release downloads, plugins return plain Python `dict` / `list` structures without importing `tokenme_sync`:
   * **Class A (`extract_symbols(rel_path: str, text: str) -> dict`):** Pure-Python deterministic text lexer returning validated `symbols` (`name`, `kind`, `start_line`, `end_line`, `arity`, `struct_sig`), `symbol_sigs`, and optional `column4_signature` / `effective_loc` / `archetype` (or `quarantine_reason`).
   * **Class B (`hydrate_sidecar(rel_path: str, asset_path: str, asset_meta: dict) -> dict`):** Pre-hydrates `[COLD_PAYLOAD]` `<asset>.skim.txt` sidecars during `--init` / `--sync` (also routing custom binary/CAD extensions declared in `sidecar_hydrators`, such as `.step` or `.dxf`, into the `[COLD_PAYLOAD]` streaming pipeline).

### 2.2 Two-Layer Hash Coupling: Tracked Drift Detection vs. Untracked Execution Trust

Drift detection and code-execution authorization are separated across tracked and untracked storage layers:

1. **Tracked Merkle `# STATE_ROOT` Coupling ($C_{\mathrm{plug}}$):** Let $P_{\mathrm{decl}}$ be the lexicographically sorted unique repository-relative POSIX paths of all declared plugins. When $P_{\mathrm{decl}} = \emptyset$, `# STATE_ROOT` uses the exact v3.1.0 preimage. When $P_{\mathrm{decl}} \neq \emptyset$, `tokenme_sync.py` serializes `rel_posix:sha256_64hex(CanonicalLF(plugin))` lines into $C_{\mathrm{plug}}$ and binds $C_{\mathrm{plug}}$ into root `# STATE_ROOT` separated by $D_{\mathrm{sep}} = \texttt{b"\textbackslash n---\textbackslash n"}$:

$$H_{\mathrm{root}} = \mathrm{SHA256}\left(B_{\mathrm{agents}} \parallel \dots \parallel D_{\mathrm{sep}} \parallel C_{\mathrm{plug}} \parallel \dots \parallel D_{\mathrm{sep}} \parallel B_{\mathrm{manifest}}\right)_{[0:L]}$$

   Inside `<root>/.git` workspaces, untracked or gitignored declared plugin scripts emit warnings on `--sync`/`--triage` and fail `--check` with `Exit 1` (`[FAIL: PLUGIN_UNTRACKED_OR_IGNORED]`), uncommitted plugin edits emit `PLUGIN_MODIFIED (ADVISORY)` in `--triage`, and `--check --staged` enforces index parity across $P_{\mathrm{decl}}$.
2. **Untracked Workstation TTY Trust (`--trust-plugins`) & CI Opt-In (`--allow-plugins`):**
   * On interactive workstations, `tokenme --trust-plugins` verifies `sys.stdin.isatty() and sys.stdout.isatty()`, displays every declared plugin path and 64-hex `SHA-256` digest, requires a 4-character CSPRNG challenge via `CONIN$` / `/dev/tty`, and stamps `git -C <root> config --local tokenme.trustedPlugin.p-<slug>-<path_hash12> <sha256_64hex>` (resolving linked Git worktrees automatically via Git's CLI and conforming to Git's `^[A-Za-z][A-Za-z0-9-]*$` variable-name grammar). Any single-byte edit to a plugin script invalidates its 64-hex digest and blocks execution until re-approved; `tokenme --untrust-plugins` revokes local trust keys.
   * In headless CI containers or non-Git archive directories, plugin execution requires explicit per-invocation `--allow-plugins`.

### 2.3 Sync-Time vs. Check-Time Asymmetry & Subprocess Timeout Isolation

| Capability Class | `--sync` / `--init` Trust & Execution | `--check` / `--check --staged` Behavior | Timeout & Missing-Tool Resilience |
| :--- | :--- | :--- | :--- |
| **Zero Plugins** | Dormant (`0 ms`) | Pure stdlib (`< 2.0 ms`, `Exit 0/2`) | Native Python `>= 3.9` stdlib |
| **Class A (`symbol_extractors`)** | Required (`Exit 2` if untrusted); runs in-process via `importlib.util` | **Required** (`Exit 2: [UNTRUSTED_PLUGIN_REQUIRED]` if untrusted) | Pure Python; deterministic across all CI OSes |
| **Class B (`sidecar_hydrators`)** | Required (`Exit 2` if untrusted); runs in child subprocess only when `.skim.txt` is unhydrated or payload drifted | **Not Executed** (`Exit 0` on bare CI without `--allow-plugins`; verifies `# STATE_ROOT`, `C_plug` SHA-256, and persisted `*.skim.txt`) | Bounded by `plugins.plugin_timeout_sec` (`15s` default, `1..120s`); falls back to `UNHYDRATED_STUB` with `[WARN: PLUGIN_HYDRATOR_FALLBACK]` |

Executing Class B hydrators inside a child Python subprocess (`PYTHONDONTWRITEBYTECODE=1`, `PYTHONSAFEPATH=1`, `timeout = plugin_timeout_sec`) ensures hung external tools (`pdftotext`, CAD CLIs) are terminated preemptively by the OS on both Windows and POSIX without hanging `--sync`.

## 3. Rejected Alternatives & Technical Postmortems (DO NOT RE-IMPLEMENT)

* **Rejected Option 1 (Auto-Importing `.tokenme/plugins/*.py` on Discovery or Storing Trust Hashes in Tracked `.tokenme/config.json`):**
  * *Postmortem:* Importing repository Python scripts automatically on `--check` or `--triage` turns third-party clones and PR checkouts into arbitrary code execution vectors. Storing approved plugin SHA-256 hashes inside git-tracked `.tokenme/config.json` fails to close that vector because a malicious commit can mutate both the plugin `.py` script and its tracked config digest simultaneously. Execution authorization must remain in untracked local `.git/config` (via TTY challenge) or explicit `--allow-plugins` CLI invocation.
* **Rejected Option 2 (User-Home Global Trust Ledger `~/.config/tokenme/trusted_plugins.json`):**
  * *Postmortem:* Writing global dotfiles into the user's home directory leaks workspace paths outside the repository, creates concurrent file-locking races across parallel CI/agent workers, and goes stale when repositories are moved or deleted. Using `git -C <root> config --local` keeps workstation trust co-located with the repository's untracked Git metadata across standard clones and linked worktrees alike.
* **Rejected Option 3 (Requiring `from tokenme_sync import ...` Inside Plugins):**
  * *Postmortem:* Coupling plugins to internal `tokenme_sync` dataclass imports breaks single-file `tokenme-sync.py` air-gapped downloads (`releases/latest/download/tokenme-sync.py`) and couples user plugins to internal compiler refactors. Validating plain stdlib `dict` payloads across a versioned `PLUGIN_API_VERSION = 1` boundary preserves zero-import portability.
* **Rejected Option 4 (In-Process Threads or POSIX `signal.SIGALRM` for Class B Timeouts):**
  * *Postmortem:* `signal.SIGALRM` is unavailable on Windows CPython, and Python daemon threads cannot reliably terminate a hung C extension or blocked child binary handle in-process. Invoking Class B hydrators in an isolated child Python subprocess with `subprocess.run(..., timeout=plugin_timeout_sec)` enforces cross-platform OS wall-clock termination.
* **Rejected Option 5 (Raw Filenames in `git config` Keys, Lowercase `--get-regexp`, or `-P` Child Python Flags):**
  * *Postmortem:* Git rejects `_`, `/`, `.`, and leading digits in `<varname>` (`^[A-Za-z][A-Za-z0-9-]*$`), preserves camelCase on `<subsection>` (`trustedPlugin`) under case-sensitive POSIX `REG_EXTENDED` `--get-regexp`, and CPython `3.9`/`3.10` reject the `-P` CLI flag (`Unknown option: -P`). Keys must use `p-<hyphen-slug>-<hash12>`, queries must match `trusted[Pp]lugin`, and Class B workers must use `-B` with `PYTHONSAFEPATH=1` in `env`.
* **Rejected Option 6 (Per-Plugin `git` Subprocesses or `redirect_stdout` in TTY Tests):**
  * *Postmortem:* Spawning `git ls-files`/`check-ignore`/`--unset-all` inside per-plugin loops scales linearly with plugin count; batching into `O(1)` `git ls-files -z`, `git check-ignore -z`, and `git config --local --remove-section` calls avoids process overhead. In TTY tests, `contextlib.redirect_stdout` overwrites `sys.stdout` with a non-TTY `StringIO`; tests must patch `sys.stdin`/`sys.stdout` with a `_FakeTTYStream` (`isatty() -> True`) and intercept only `CONIN$`/`/dev/tty` in `builtins.open`.

## 4. Consequences & Engineering Trade-Offs

### Positive

* **Extensible Polyglot & CAD/PDF Workflows Without Core Bloat:** Teams can travel with custom G-code/HDL/netlist lexers and local CAD/PDF `.skim.txt` hydrators while `tokenme_sync.py` remains a single zero-dependency Python `>= 3.9` stdlib script.
* **Safe-by-Default Cold Clones & Zero-Tool Bare CI Verification:** Fresh clones never execute repository plugin code silently, and repositories using Class B CAD/PDF sidecar hydrators pass `tokenme --check` in bare Python CI containers with zero heavy workstation binaries installed.
* **End-to-End Cryptographic Tamper Detection:** Binding $C_{\mathrm{plug}}$ into `# STATE_ROOT` ensures any un-synced edit to a declared plugin script fails `tokenme --check` immediately even when plugin execution is skipped.

### Negative / Mitigated Risks

* **Subprocess Spawn Overhead on Cold Class B Hydration (`~25`--`60 ms` per unhydrated cold binary):** Spawning a child Python interpreter for Class B `hydrate_sidecar` adds process-creation latency during initial binary ingestion.
  * *Mitigation:* Class B subprocesses spawn strictly during `--init` / `--sync` when a `[COLD_PAYLOAD]` asset's primary `.skim.txt` is missing, unhydrated, or has a drifted `# PAYLOAD_HASH:`; steady-state `--sync` and `--check` runs with unchanged binary hashes spawn zero Class B subprocesses.
* **Extra One-Time Workstation Friction for Class A Repositories:** Contributors cloning a repository that relies on a Class A `symbol_extractors` plugin hit `Exit 2: [UNTRUSTED_PLUGIN_REQUIRED]` until they approve the plugin.
  * *Mitigation:* The error diagnostic prints the exact `tokenme --trust-plugins` (interactive workstation) and `--allow-plugins` (CI) commands alongside the plugin path to inspect.

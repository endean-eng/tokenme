# ADR-021: Global CLI Packaging, Dual-Surface Entrypoint Topology, and Static Artifact Invocation Invariance

* **Status:** Implemented
* **Date:** 2026-12-17
* **Author:** Elijah N. Dean, BSME (`endean-eng` / Dean Innovative Design LLC)
* **Target Specification:** `TOKENME` v2.4 & `tokenme_sync.py` (v2.4.1)
* **Supersedes / Refines:** Preserves ADR-006 (Zero-Dependency Stdlib CLI), ADR-008 (Cross-OS Merkle `STATE_ROOT`), ADR-012 (Hop-Distance Sharding), ADR-014 (Single-State `AGENTS.md`), and ADR-017 (Interactive TTY Override); Extends ADR-019 (Control-Plane Config) and ADR-020 (Blast-Radius Indexing); Refines ADR-010 (HC-05 CLI Nomenclature)
* **Touchpoints:** `pyproject.toml`, `tokenme_sync.py`, `tokenme-sync.py`, `tokenme/__main__.py`, `cli_entry()`, `DEFAULT_IGNORE_PATTERNS`, `STATE_ROOT`

---

## 1. Context & Problem Statement

Through v2.4.0, the reference compiler, triage dispatcher, and Merkle verifier shipped exclusively as a standalone hyphenated script (`tokenme-sync.py`) with no PEP 621 `pyproject.toml` manifest. As adoption expands across multi-repository workspaces, CI pipelines, and ephemeral tool runners (`uvx`, `pipx`), distributing only a loose hyphenated script creates four structural bottlenecks:

1. **Cross-Repository Vendoring Drift vs. Hardcoded Path Coupling:** Teams maintaining multiple repositories must either copy `tokenme-sync.py` into each repository root--creating silent version skew whenever upstream fixes land--or hardcode machine-specific paths (`python /path/to/tokenme-sync.py`) inside Git hooks and automation scripts.
2. **PEP 621 Identifier & Pass-1 Self-Sharding Conflict:** PEP 621 `[project.scripts]` mandates entry-point targets of the form `"<importable_module>:<callable>"`. Because `tokenme-sync` contains an ASCII hyphen (`-`), it is not a valid Python identifier and cannot serve directly as an entry-point module. Relocating the reference engine into a conventional `src/tokenme/cli.py` package alongside `__init__.py` and `__main__.py` places $N_{\mathrm{files}} = 3 \ge 2$ (`MIN_SPLIT_SECTIONS`) and $N_{\mathrm{syms}} > 75$ (`SHARD_TRIGGER_SYMBOLS`) inside top-level directory `subsystem == "src"`. Under `ADR-004` and `ADR-012`, Pass 1 sharding deterministically fires `SYMBOL_COUNT(>75)` and ejects `src/TOKENME.src.txt`, fracturing inline code topology in root `TOKENME.txt`.
3. **Editable Build-Artifact Contamination (`*.egg-info` Leak):** Installing a Python repository in editable mode (`pip install -e .` or `uv tool install -e .`) writes `<name>.egg-info/` metadata directories (`PKG-INFO`, `SOURCES.txt`, `entry_points.txt`) into the source tree. Without built-in directory and glob pruning for Python wheel/egg build artifacts, `scan_repository()` indexes `*.egg-info/*` files into `# === [FILES] ===` and fails `--triage --check` with `UNTRACKED_ARTIFACT` drift.
4. **Non-Vendored CLI Diagnostic Failure vs. Merkle Template Invariance:** In repositories relying on a globally installed `tokenme` executable on `PATH` (with no local `tokenme-sync.py` file), hardcoded `"python tokenme-sync.py --ack <path>"` instructions in `--triage` output fail with `Errno 2` when executed verbatim by coding agents. Conversely, dynamically interpolating `sys.argv[0]` into persisted files (`AGENTS.md` or `TOKENME*.txt` `# [BOOTSTRAP_REQUIRED]` blocks) would make `# STATE_ROOT` depend on how `--init` or `--sync` was invoked, violating `ADR-008` cross-environment determinism.

## 2. Decision & Governing Mechanics

We adopt a **Dual-Surface PEP 621 Packaging Architecture** (canonical root `tokenme_sync.py` module + minimal `tokenme/` package shim + backward-compatible `tokenme-sync.py` wrapper) governed by six deterministic invariants:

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

    subgraph Surface["Invocation Surfaces (Caller cwd & TTY Preserved)"]
        EP1(["PATH: tokenme / tokenme-sync"]):::primary
        EP2(["Module: python -m tokenme"]):::primary
        EP3(["Legacy: python tokenme-sync.py"]):::primary
    end

    ShimGuard{"Co-located tokenme_sync.py<br/>Importable at sys.path[0]?"}:::decision
    ShimFail(["Exit 2: Direct to Release Asset or uvx"]):::reject
    CliEntry["tokenme_sync.cli_entry()<br/>raise SystemExit(main())"]:::primary
    OutputSplit{"Output Destination?"}:::decision
    DiskWrite[("Persisted Disk Artifacts<br/>AGENTS.md & TOKENME*.txt<br/>Static & argv[0]-Invariant")]:::store
    ConsoleOut(["Ephemeral stdout / stderr<br/>Context-Aware CLI Hint<br/>Exit Code 0, 1, or 2"]):::primary

    EP1 --> CliEntry
    EP2 --> CliEntry
    EP3 --> ShimGuard
    ShimGuard -- "No (Raw Wrapper Only)" --> ShimFail
    ShimGuard -- "Yes" --> CliEntry
    CliEntry --> OutputSplit
    OutputSplit -- "File Mutation" --> DiskWrite
    OutputSplit -- "Diagnostics / Triage" --> ConsoleOut
```

### 2.1 Root Module Placement & Pass-1 Sharding Invariance

1. **Canonical Engine (`tokenme_sync.py`):** The zero-dependency reference engine resides at the repository root as `tokenme_sync.py` (`[tool.setuptools] py-modules = ["tokenme_sync"]`). Because `len(Path("tokenme_sync.py").parts) == 1`, `scan_repository()` assigns `subsystem = "root"`, which bypasses Pass 1 subdirectory sharding while remaining a standalone single-file Python script suitable for direct release-asset distribution.
2. **Module Execution Package (`tokenme/`):** A lightweight package directory (`[tool.setuptools] packages = ["tokenme"]`) contains strictly `tokenme/__init__.py` (re-exporting `SPEC_VERSION`, `VERSION`, `cli_entry`, and `main`) and `tokenme/__main__.py` (invoking `cli_entry()`). Because `tokenme/` contains only $2$ files with $< 5$ symbols and $< 100$ estimated tokens, Pass 1 sharding satisfies:

$$N_{\mathrm{syms}}(\mathrm{tokenme}) < 75 \quad \land \quad T_{\mathrm{est}}(\mathrm{tokenme}) \le S_{\mathrm{trigger}}(0) = 1500$$

This keeps `tokenme/` inline inside root `TOKENME.txt` (`INLINE_IN_ROOT`) without spawning a `tokenme/TOKENME.tokenme.txt` code shard.

### 2.2 PEP 621 Manifest, Zero-Dependency Runtime & Offline PEP 517 Compatibility

`pyproject.toml` enforces strict separation between build-time packaging metadata and runtime execution:

* **Zero Runtime Dependencies (`ADR-006`):** `[project] dependencies = []` and `requires-python = ">=3.9"`. No third-party packages (`tomli`, `click`, `typer`, `tiktoken`) and no Python `3.11+`-only stdlib modules (`tomllib`) may be imported at runtime.
* **Offline-Capable Build Backend:** `[build-system]` locks `requires = ["setuptools>=61.0"]` and `build-backend = "setuptools.build_meta"`, allowing offline `pip install --no-build-isolation --editable .` execution on air-gapped hosts using pre-installed `setuptools`.
* **Cross-Version Dual-License Metadata:** `[project]` declares `license = { text = "MIT AND CC-BY-4.0" }` without conflicting `License :: OSI Approved :: ...` classifiers. Table syntax builds cleanly across both `setuptools 61--76` (which rejects PEP 639 bare string `license = "..."` expressions on Python `3.9`) and `setuptools 77+`.
* **Single-Source Version Parity:** `version` in `pyproject.toml` and `VERSION` in `tokenme_sync.py` must remain identical, enforced via a stdlib unit test in `tests/`.

### 2.3 Console Entrypoints, Exit-Code Propagation & TTY Handle Inheritance

`pyproject.toml` exposes dual `[project.scripts]` bindings for ergonomic interactive use and backward-compatible muscle memory:

| Entrypoint Surface | Target Binding | Invocation Form | Exit-Code & Handle Contract |
| :--- | :--- | :--- | :--- |
| Primary CLI binary | `tokenme_sync:cli_entry` | `tokenme <args>` | `raise SystemExit(main())` -> POSIX `0`, `1`, `2`; inherits caller `cwd` and TTY |
| Hyphenated alias binary | `tokenme_sync:cli_entry` | `tokenme-sync <args>` | Identical alias to `tokenme`; inherits caller `cwd` and TTY |
| Module runner | `tokenme/__main__.py` | `python -m tokenme <args>` | Calls `cli_entry()`; works across any venv or multi-Python host |
| Legacy root script | `tokenme-sync.py` | `python tokenme-sync.py <args>` | Prepends script directory to `sys.path[0]` and delegates to `tokenme_sync.main()` |

`cli_entry() -> None` wraps `main() -> int` inside `raise SystemExit(main())` so PEP 517 launcher stubs never misinterpret a returned integer or print status codes to `stderr`. Positional `root` defaults to `"."` resolved against caller `Path.cwd()` (never `__file__`), and console launchers inherit `STD_INPUT_HANDLE` / `STD_OUTPUT_HANDLE` so `sys.stdin.isatty()` and `CONIN$` / `/dev/tty` CSPRNG challenges in `--override-budget` (`ADR-017`) operate identically.

### 2.4 Worktree-Isolated Legacy Wrapper & Air-Gapped Single-File Continuity

1. **`PYTHONSAFEPATH=1` & Linked Worktree Isolation:** When `python tokenme-sync.py` executes inside a linked Git worktree while another worktree is globally editable-installed in `site-packages`, Python `3.11+` running under `PYTHONSAFEPATH=1` (`-P`) omits the script directory from `sys.path[0]`. Root `tokenme-sync.py` explicitly prepends `str(Path(__file__).resolve().parent)` to `sys.path[0]` before `import tokenme_sync`, preventing cross-worktree split-brain.
2. **Fail-Closed Raw Download Diagnostic & Release Asset Mapping:** GitHub Release workflows publish standalone `tokenme_sync.py` under the release asset name `tokenme-sync.py`, preserving the documented `curl -sSLO https://github.com/endean-eng/tokenme/releases/latest/download/tokenme-sync.py` workflow. If a user downloads the thin root `tokenme-sync.py` wrapper directly from raw Git without `tokenme_sync.py`, `tokenme-sync.py` catches `ModuleNotFoundError`, writes the exact Release URL and `uvx` command to `stderr`, and exits with code `2`.
3. **Test-Harness Namespace Continuity:** `tests/harness.py` (`load_tokenme_sync_module`) resolves `tokenme_sync.py` prior to `tokenme-sync.py` so tests inspecting or monkeypatching leading-underscore attributes (such as `_confirm_interactive_tty_override`) operate directly on `tokenme_sync` module globals.

### 2.5 Static Disk Templates vs. Context-Aware Ephemeral Diagnostics

To prevent `Errno 2` hints in non-vendored repositories while preserving `ADR-008` Merkle determinism:

* **Persisted Artifact Invariance (`STATE_ROOT` Law):** All strings written to files on disk (`DEFAULT_AGENTS_MD_TEMPLATE`, `DUMP_CONFIG_TEMPLATE`, `# [BOOTSTRAP_REQUIRED]` prompt headers, and `TOKENME*.txt` table rows) MUST be static constants independent of `sys.argv[0]`, remaining free of HTML comments (`ADR-014`) and producing identical `# STATE_ROOT` hashes regardless of whether `--init` or `--sync` was invoked via `tokenme`, `python -m tokenme`, or `python tokenme-sync.py`.
* **Ephemeral Console Adaptation:** Runtime-only terminal output (`TriageItem.recommended_action`, `[ACK REJECTED]`, `[OVERRIDE REJECTED]`, and CLI usage hints) inspects the active invocation surface (`python -m tokenme`, `python <script>.py`, `tokenme`, or `tokenme-sync`) so terminal recommendations are directly executable in the caller's environment.

### 2.6 Packaging Metadata Ignore Hygiene

`tokenme_sync.py` retains `"build"` and `"dist"` in `DEFAULT_IGNORE_DIRS` and adds `"*.egg-info"`, `"*.egg-info/*"`, `"*.whl"`, and `"*.egg"` to `DEFAULT_IGNORE_PATTERNS` (pruning matching `*.egg-info` directories during `os.walk` before descending into build metadata files), mirrored in root `.gitignore`. Python repositories adopting `TOKENME.txt` automatically exclude editable-install packaging artifacts without manual configuration.

## 3. Rejected Alternatives & Technical Postmortems (DO NOT RE-IMPLEMENT)

* **Rejected Option 1 (Canonical `src/tokenme/` Package Layout):**
  * *Postmortem:* Relocating the multi-thousand-line engine into `src/tokenme/cli.py` alongside `src/tokenme/__init__.py` and `src/tokenme/__main__.py` places $3 \ge 2$ files (`MIN_SPLIT_SECTIONS`) and $> 75$ AST symbols (`SHARD_TRIGGER_SYMBOLS`) under `subsystem == "src"`. During `--sync`, `evaluate_subdir_shard_trigger()` fires `SYMBOL_COUNT(>75)` and spawns `src/TOKENME.src.txt`, fracturing inline code routing in root `TOKENME.txt` and complicating single-file release asset distribution.
* **Rejected Option 2 (`importlib` File-Path Loader Over Unrenamed `tokenme-sync.py`):**
  * *Postmortem:* Leaving the canonical implementation solely inside hyphenated `tokenme-sync.py` and loading it dynamically from `tokenme/__init__.py` via `importlib.util.spec_from_file_location` fails in non-editable PEP 517 wheel builds (`uvx`, `pipx run`, `pip install .`), because loose root scripts outside `py-modules` and package directories are excluded from built `.whl` archives.
* **Rejected Option 3 (Dynamic `sys.argv[0]` Interpolation Inside Persisted Templates):**
  * *Postmortem:* Formatting `DEFAULT_AGENTS_MD_TEMPLATE` or `# [BOOTSTRAP_REQUIRED]` comments dynamically from `sys.argv[0]` alters the canonical bytes of `AGENTS.md` and unhydrated `TOKENME.txt` manifests depending on how the user invoked `--init` or `--sync`. Because `ADR-008` hashes `CanonicalBytes(AGENTS.md)` into `# STATE_ROOT`, dynamic file templates break cross-invocation Merkle reproducibility.
* **Rejected Option 4 (PEP 639 Bare SPDX License String or Non-Stdlib Build Backends):**
  * *Postmortem:* Using `license = "MIT AND CC-BY-4.0"` (PEP 639 string syntax) raises schema validation errors on `setuptools < 77.0` shipped with Python `3.9`--`3.11` `ensurepip`, while switching `[build-system]` to `hatchling` or `flit_core` breaks offline `--no-build-isolation` editable installs on air-gapped hosts lacking pre-cached third-party build wheels.

## 4. Consequences & Engineering Trade-Offs

### Positive

* **Single-Source Live Updates Across Local Repositories:** Installing once via `uv tool install --editable .`, `pipx install --editable .`, or `pip install --editable .` places `tokenme` and `tokenme-sync` on `PATH` so upstream commits take effect immediately across all local repositories without re-copying the reference script.
* **Zero-Install Remote & CI Execution:** Adopters and CI pipelines can run `uvx --from git+https://github.com/endean-eng/tokenme tokenme --check` (or `python -m tokenme --check`) with zero repository clutter and zero third-party runtime dependencies.
* **Inline Code Topology & Native Module Importability:** Keeping `tokenme_sync.py` at root preserves `INLINE_IN_ROOT` code topology in `TOKENME.txt` while providing a valid Python module identifier (`import tokenme_sync` / `import tokenme`) for test suites and future plugin APIs.

### Negative / Mitigated Risks

* **Raw-Git vs. Release-Asset `tokenme-sync.py` Split:** Users who fetch `raw.githubusercontent.com/.../tokenme-sync.py` instead of the GitHub Release asset download the thin wrapper rather than the standalone engine.
  * *Mitigation:* Release workflows publish standalone `tokenme_sync.py` as the `tokenme-sync.py` release asset (preserving the documented `releases/latest/download/tokenme-sync.py` `curl` command), and the root `tokenme-sync.py` wrapper fails closed on `ModuleNotFoundError` with exit code `2` and the exact Release `curl` and `uvx` commands.
* **Dual Version Declaration (`pyproject.toml` and `tokenme_sync.py`):** Maintaining static `version = "..."` in `pyproject.toml` alongside `VERSION = "..."` in `tokenme_sync.py` introduces a potential version-bump desynchronization point.
  * *Mitigation:* Enforce exact string equality between `pyproject.toml` `version` and `tokenme_sync.VERSION` via an automated stdlib unit test in `tests/` on every test run.

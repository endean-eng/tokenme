# ADR-025: Gitignored Local Overlay Manifest (`TOKENME.local.txt`), Untracked Selector Config, and Presence-Gated `LOCAL_STATE_ROOT` Verification

* **Status:** Implemented
* **Date:** 2026-12-21
* **Author:** Elijah N. Dean, BSME (`endean-eng` / Dean Innovative Design LLC)
* **Target Specification:** `TOKENME` v3.0 (`tokenme` CLI v3.3.0)
* **Supersedes / Refines:** Extends ADR-008 (Multi-Tier Merkle Verification), ADR-015 (`--triage` & `--ack`), ADR-019 (`.tokenme/` Control-Plane Config), ADR-020 (`# === [ADRS] ===` Blast-Radius Indexing), ADR-022 (`*.skim.txt` Sidecars), and ADR-023 (`*.why.txt` Causal Write-Gates); Preserves ADR-001 (Repository Context Triad), ADR-006 (Zero-Dependency Stdlib CLI & `followlinks=False`), and ADR-014 (Single-State `AGENTS.md` Isolation)
* **Touchpoints:** TOKENME.local.txt, .tokenme/config.local.json, LOCAL_STATE_ROOT, --init-local, --public-only, AGENTS.md, tokenme_sync.py, --check, --triage, --ack

---

## 1. Context & Problem Statement

Through `tokenme` `v3.2.0` (`ADR-001` through `ADR-024`), repository indexing operates over a single public Merkle hierarchy rooted at `TOKENME.txt` (`# STATE_ROOT`). Gitignored files are excluded from discovery so uncommitted workstation artifacts cannot leak into `# STATE_ROOT` and break `tokenme --check` on clean CI runners or external clones.

In engineering and research repositories that maintain gitignored Internal Decision Records (`*IDR*.md`), confidential customer specifications, or local-only tooling directories alongside tracked public source code, single-tree public indexing creates three structural gaps:

1. **Unindexed Private Context & Turn-1 Blindness:** Autonomous agents working on a maintainer workstation receive `[L1-Ln]` symbol coordinates and `ADR-020` `# === [ADRS] ===` blast-radius `Touchpoints` for public `ADR-*.md` records, yet remain blind to gitignored `*IDR*.md` records and internal reference documents unless prompted directly by filename.
2. **Indiscriminate Ignore-Walk & Public Config Leakage:** Indexing all gitignored paths would flood manifests with transient caches (`.venv/`, `node_modules/`, `__pycache__/`, build outputs). Conversely, listing private paths inside tracked `.tokenme/config.json` exposes private folder names in public Git history and mutates public `# STATE_ROOT` whenever local watch rules change.
3. **Silent Local Drift vs. Public `.gitignore` Churn:** If `tokenme --check` and `tokenme --triage` ignore a local manifest, private hashes and `[#sig:xxxxxx]` topology anchors silently rot. Conversely, if initializing a local manifest mutates tracked `.gitignore`, `.gitignore`'s `GOVERNANCE` hash changes on disk, invalidating public `# STATE_ROOT` and introducing a public tell that a private overlay exists.

We require a zero-dependency dual-tree overlay architecture (`TOKENME.local.txt` + `.tokenme/config.local.json`) that gives local agents full coordinate, sidecar, topology, and blast-radius parity on explicitly selected gitignored paths while preserving byte-for-byte public `TOKENME.txt` and `# STATE_ROOT` invariance.

---

## 2. Decision & Governing Mechanics

We introduce an optional, gitignored local overlay manifest hierarchy rooted at `TOKENME.local.txt`, controlled by an untracked `.tokenme/config.local.json` (`config_version: 2`) selector file and verified via an independent `# LOCAL_STATE_ROOT` Merkle digest.

### 2.1 Untracked Selector Schema (`.tokenme/config.local.json`, `LOC-1`)

Private path and decision-record selection is isolated inside `.tokenme/config.local.json` (UTF-8 without BOM, parsed via `ADR-019`'s double-quote-safe stdlib JSONC lexer):

```jsonc
{
  "config_version": 2,
  "include_paths": [
    "docs/internal"
  ],
  "include_globs": [],
  "decision_paths": [
    "docs/decisions/internal"
  ],
  "decision_globs": [
    "docs/decisions/*[Ii][Dd][Rr]*.md"
  ],
  "exclude_globs": [
    "**/*.tmp",
    "**/*.bak"
  ],
  "include_purpose": false,
  "include_topology": false
}
```

1. **Strict Key Allowlist & Fail-Closed Validation (`Exit 2`):** Only `"$schema"`, `"config_version"` (integer `2`, defaulting to `2` when omitted), `"include_paths"`, `"include_globs"`, `"decision_paths"`, `"decision_globs"`, `"exclude_globs"`, `"include_purpose"`, and `"include_topology"` are permitted. Unknown keys, `"plugins"` blocks, UTF-8 BOM prefixes, symlinks, parent-traversal segments (`..`), or type mismatches terminate with `sys.exit(2)`.
2. **Read-Only Threshold & Plugin Inheritance:** Sharding capacities, hysteresis ratios, archetype byte budgets, custom `extension_map` rules, and already-trusted `ADR-024` `.tokenme/plugins/` extractors are inherited read-only from `.tokenme/config.json`.
3. **Human-Governed Read-Only Boundary:** Autonomous coding agents treat `.tokenme/config.local.json` as read-only under the same `ADR-019` `.tokenme/` control-plane rule governing `.tokenme/config.json`.

### 2.2 Fail-Closed Gitignore Disjointness & Sidecar Containment (`LOC-2`, `LOC-7`)

Let $M_{\mathrm{public}}$ denote all repository-relative paths (including `*.skim.txt` and `*.why.txt` sidecars) indexed in the public `TOKENME.txt` hierarchy, and let $M_{\mathrm{local}}$ denote all paths (including local sidecars) indexed in the `TOKENME.local.txt` hierarchy. The compiler enforces strict set disjointness:

$$M_{\mathrm{public}} \cap M_{\mathrm{local}} = \emptyset$$

1. **Batched Gitignore & Untracked Enforcement (`PRIVATE_PATH_NOT_GITIGNORED`):** Inside any Git workspace (`os.path.lexists(root / ".git")`), `tokenme` batch-probes `.tokenme/config.local.json`, `TOKENME.local.txt`, all child `TOKENME.local*.txt` shards, every file matched by `config.local.json`, and every `*.skim.txt` or `*.why.txt` sidecar attached to a local file via `git check-ignore` and `git ls-files`. If any such path is unignored or tracked in the Git index, execution halts with `Exit 2` (`[ERR: PRIVATE_PATH_NOT_GITIGNORED]`). This prevents mixed-directory sidecar leaks (for example, `docs/decisions/IDR-001.md.why.txt` escaping a narrow `*IDR*.md` ignore pattern).
2. **Symlink & Worktree Boundary Preservation (`ADR-006`):** Both public and local traversals enforce `followlinks=False`. Linked Git worktrees desiring local overlay context synchronize private directories explicitly rather than traversing external directory junctions.
3. **Pre-Commit Force-Stage Guard (`--check --staged`):** `tokenme --check --staged` evaluates the staged public tree and fails closed with `Exit 2` (`[FAIL: STAGED_LOCAL_OVERLAY_ARTIFACT]`) if `.tokenme/config.local.json`, any `TOKENME.local*.txt`, or any member of $M_{\mathrm{local}}$ is force-staged (`git add -f`) in `git ls-files --cached`.

### 2.3 Decoupled `# LOCAL_STATE_ROOT` Preimage & Shard Naming (`LOC-3`, `LOC-7`)

1. **Header Isolation:** `TOKENME.local.txt` declares `# TOKENME_VERSION: 3.0`, `# LOCAL_STATE_ROOT: <8hex>`, and `# ADR_COUNT: <int>`. Public `TOKENME.txt` carries zero references to `LOCAL_STATE_ROOT` or local shard mounts.
2. **Decoupled Merkle Preimage:** Let $C_{\mathrm{local}}$ be the canonicalized UTF-8 JSON bytes of `.tokenme/config.local.json` (`sort_keys=True, separators=(",", ":"), ensure_ascii=True`), $D_{\mathrm{sep}} = \texttt{b"\n---\n"}$, and $B_{\mathrm{local}}$ be `CanonicalBytes(TOKENME_local_masked.txt)`:

$$H_{\mathrm{local}} = \mathrm{SHA256}\left(C_{\mathrm{local}} \parallel D_{\mathrm{sep}} \parallel B_{\mathrm{local}}\right)_{[0:L_{\mathrm{root}}]}$$

   Because $H_{\mathrm{local}}$ excludes public `AGENTS.md` and public `# STATE_ROOT`, routine public commits do not invalidate `TOKENME.local.txt`.
3. **`.local.` Sub-Shard Infix & Eviction Isolation:** When a local directory or decision table exceeds sharding thresholds, spawned child shards carry the `.local.` infix (`<subdir>/TOKENME.local.<slug>.txt`, `TOKENME.local.decisions.txt`, `TOKENME.local.root-l2.txt`, `TOKENME.local.code.txt`, `TOKENME.local.assets.txt`) so a single `TOKENME.local*.txt` ignore rule covers the entire local hierarchy. Public stale-shard cleanup ignores `TOKENME.local*.txt`, and local stale-shard cleanup ignores public `TOKENME*.txt`.

### 2.4 `--init-local` Scaffolding & `<git-common-dir>/info/exclude` Default (`LOC-5`)

`tokenme --init-local` initializes `.tokenme/config.local.json` and `TOKENME.local.txt` without perturbing public `# STATE_ROOT`:

| CLI Invocation | Ignore Surface Behavior Inside Git Workspaces | Public `.gitignore` & `# STATE_ROOT` Impact |
| :--- | :--- | :--- |
| `tokenme --init-local` *(Default)* | Probes `git check-ignore`; if not already ignored, appends `/.tokenme/config.local.json` and `TOKENME.local*.txt` idempotently to `<git-common-dir>/info/exclude` (`git rev-parse --git-path info/exclude`, shared across linked worktrees). | Untouched (`0` public diff; `0` `# STATE_ROOT` churn; `0` public tell). |
| `tokenme --init-local --gitignore` *(Opt-In)* | Appends strictly generic `/.tokenme/config.local.json` and `TOKENME.local*.txt` patterns to an existing `<root>/.gitignore` (exiting `1` if `.gitignore` is absent rather than spawning an untracked `.gitignore`). Never writes custom user `include_paths` to `.gitignore`. | Updates `.gitignore` (`GOVERNANCE` drift acknowledged via subsequent public `--sync`). |

Passing `--topology` and/or `--purpose` alongside `--init-local` scaffolds `# === [TOPOLOGY] ===` and/or `# === [PURPOSE] ===` in `TOKENME.local.txt` and persists `"include_topology": true` / `"include_purpose": true` inside `.tokenme/config.local.json` for deterministic clean rebuilds. Routine `--sync`, `--check`, and `--triage` never mutate `.gitignore` or `info/exclude`.

### 2.5 Presence-Gated Dual-Pass Execution, IDR Ledger & One-Way `[TOPOLOGY]` (`LOC-4`, `LOC-6`, `LOC-8`)

1. **Presence-Gated CLI Routing:**
   * Clean clones and CI runners without `.tokenme/config.local.json` or `TOKENME.local*.txt` evaluate strictly the public tree (`Exit 0`).
   * Workstations with `.tokenme/config.local.json` automatically execute dual-pass `--sync`, `--check`, `--triage`, and `--compact` across both `# STATE_ROOT` and `# LOCAL_STATE_ROOT` (unless `--public-only` is passed).
   * If `TOKENME.local*.txt` exists on disk without `.tokenme/config.local.json`, `--check` fails closed (`Exit 2: [ERR: ORPHANED_LOCAL_MANIFEST]`).
   * `tokenme --ack <path>` and `tokenme --override-budget <path>` auto-route each `<path>` to whichever tree owns it.
2. **Local `# === [ADRS] ===` Blast-Radius Ledger:** Records matched by `decision_paths` / `decision_globs` index into `# === [ADRS] ===` inside `TOKENME.local.txt` (ejecting to `TOKENME.local.decisions.txt` past `20` records) using `ADR-020` touchpoint-stripped full-text hashing.
3. **Optional Semantic Blocks & Asymmetric Signature Domain:** `# === [PURPOSE] ===` and `# === [TOPOLOGY] ===` are optional in `TOKENME.local.txt` (omitted for IDR-only/doc-only overlays unless enabled via `include_purpose` / `include_topology`, already present on disk, or indexing private `DOMAIN_CODE` / `ORCHESTRATOR` files). With $S_{\mathrm{pub}}$ and $S_{\mathrm{loc}}$ denoting public and local structural signature maps:

$$\mathrm{Dom}(\mathrm{Topology}_{\mathrm{public}}) = S_{\mathrm{pub}} \quad \land \quad \mathrm{Dom}(\mathrm{Topology}_{\mathrm{local}}) = S_{\mathrm{pub}} \cup S_{\mathrm{loc}}$$

   Private `[TOPOLOGY]` edges (and private `*.why.txt` `Check:` anchors) can lock `[#sig:xxxxxx]` onto public symbols and surface `[SIG_DRIFT]` / `[STALE_EDGE]` inside `TOKENME.local.txt` whenever an upstream public refactor breaks a private assumption, while public `TOKENME.txt` cannot reference private symbols.
4. **Universal Conditional Turn-1 Discovery (`LOC-8`):** `DEFAULT_AGENTS_MD_TEMPLATE` and `AGENTS.md` include universal boilerplate instructing agents to read `TOKENME.txt` (and `TOKENME.local.txt` if present) on Turn 1—identical across all `TOKENME` repositories so the wording itself reveals nothing about whether a local overlay exists elsewhere.

---

## 3. Rejected Alternatives & Technical Postmortems (DO NOT RE-IMPLEMENT)

* **Rejected Option 1 (Declaring Private Watch Paths Inside Tracked `.tokenme/config.json`):**
  * *Postmortem:* Storing `local_include_paths` inside committed `.tokenme/config.json` leaks confidential directory, client, or patent-draft names into public Git history and forces a public `# STATE_ROOT` commit every time a maintainer adjusts local scratch/IDR folders.
* **Rejected Option 2 (Binding Public `AGENTS.md` or Public `# STATE_ROOT` into `# LOCAL_STATE_ROOT`):**
  * *Postmortem:* Coupling $H_{\mathrm{local}}$ to public `AGENTS.md` or public `# STATE_ROOT` invalidates `TOKENME.local.txt` on every routine public commit, creating unnecessary local re-sync friction when zero private files changed. Dynamic cross-tree coupling is achieved with higher precision via one-way `[#sig:xxxxxx]` resolution against $S_{\mathrm{pub}} \cup S_{\mathrm{loc}}$.
* **Rejected Option 3 (Mutating or Creating Tracked `.gitignore` by Default During `--init-local` or `--sync`):**
  * *Postmortem:* Because `.gitignore` is indexed in `TOKENME.txt` as a `GOVERNANCE` file, appending ignore lines to `.gitignore` immediately breaks public `tokenme --check` until a public commit lands, and creating a new `.gitignore` in a repo without one introduces an untracked public artifact. Wiring `<git-common-dir>/info/exclude` by default protects both primary checkouts and linked Git worktrees with zero public footprint.
* **Rejected Option 4 (Allowing `followlinks=True` for Symlinked Private Worktree Folders):**
  * *Postmortem:* Permitting symlink or Windows junction traversal inside `config.local.json` re-opens the `ADR-006` out-of-tree escape, recursive directory-cycle DoS, and cross-OS path-canonicalization hazards. Explicit file copy/sync into linked agent worktrees preserves deterministic containment.

---

## 4. Consequences & Engineering Trade-Offs

### Positive
* **Turn-1 Private Context & IDR Blast-Radius Parity:** Local agents gain `[L1-Ln]` coordinates, `Touchpoints` blast-radius tables, `*.skim.txt` / `*.why.txt` sidecars, and `[#sig:xxxxxx]` drift locks for private IDRs and internal docs without risking remote CI `# STATE_ROOT` failures.
* **Zero Public Tell & Zero Public Churn:** Default `<git-common-dir>/info/exclude` initialization and decoupled $H_{\mathrm{local}}$ hashing keep public `git status` and `# STATE_ROOT` untouched when creating or updating a local overlay.
* **Fail-Closed Leak Prevention:** `PRIVATE_PATH_NOT_GITIGNORED` and `--check --staged` (`PRIVATE_ARTIFACT_STAGED`) catch unignored private files, unignored `.why.txt` sidecars in mixed folders, and accidental `git add -f` staging before a commit is created.

### Accepted Trade-Offs
* **Per-Clone `info/exclude` Locality:** Because `<git-common-dir>/info/exclude` does not travel via `git push`, cloning a repository onto a second workstation and copying private directories over out-of-band requires running `tokenme --init-local` (or carrying generic `TOKENME.local*.txt` / `/.tokenme/config.local.json` patterns in `.gitignore` or global `core.excludesFile`) on the second machine—enforced automatically by `LOC-2` failing closed if omitted.

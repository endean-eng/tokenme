# Contributing to `TOKENME`

Thank you for testing, critiquing, and building on the `TOKENME.txt` convention and `tokenme-sync.py` reference synchronizer. To keep the specification vendor-neutral and the CLI zero-dependency, contributions follow a clean separation between exploratory design and deterministic code changes.

## 1. Where to Start (Discussions vs. Issues vs. PRs)

| Contribution Type | Where to Go First | Notes |
| :--- | :--- | :--- |
| **Specification changes, schema updates, or v3.0 architecture** | **[GitHub Discussions](https://github.com/endean-eng/tokenme/discussions)** | Open an RFC in Discussions so trade-offs, token budgets, and backwards compatibility can be vetted before ratifying a new `/docs/decisions/ADR-*.md`. |
| **New `SYMBOL_EXTRACTORS` language plugins** | **[Extractor Guide](/docs/CONTRIBUTING_EXTRACTORS.md)** + **Discussions** | Read `/docs/CONTRIBUTING_EXTRACTORS.md` for the `NativeExtractionResult` contract and `unittest` template. Opening a brief Discussion RFC first helps align on language-specific syntax edge cases. |
| **Reproducible CLI bugs or parser edge cases** | **[GitHub Issues](https://github.com/endean-eng/tokenme/issues)** | Include your OS, Python version, workspace type (Git vs. non-Git), and a minimal file or snippet reproducing the failure. |
| **Documentation typos or small bug fixes** | **Pull Request** | Direct PRs are welcome for clear bug fixes, test coverage improvements, and documentation clarifications. |

## 2. Non-Negotiable Engineering Invariants (`tokenme-sync.py`)

Every code Pull Request touching `tokenme-sync.py` or `tests/` must preserve the following invariants:

1. **Strict Python `>= 3.9` Standard Library Only (`ADR-006`):**
   * Zero third-party `pip` packages, C-extensions, or external binaries (aside from optional, fail-safe `git` subprocess calls that degrade gracefully in non-Git directories).
   * Avoid Python `3.10+`-only standard-library APIs (such as `Path.write_text(..., newline=...)` or `match`/`case` statements) so compatibility holds across Python `3.9` through `3.13+`.
2. **Offline, Deterministic & Fail-Closed Execution:**
   * Zero network sockets, telemetry, background daemons, or LLM API calls inside `tokenme-sync.py`.
   * Never follow symlinks during directory traversal (`ADR-006`).
   * Stage manifest writes via temporary files + `os.fsync()` + atomic `os.replace()`.
   * Normalize line endings (`CRLF` -> `LF`) during hashing so `STATE_ROOT` and `content:struct` digests remain identical across Windows, macOS, and Linux (`ADR-008`).
3. **Single-State `AGENTS.md` Isolation (`ADR-014`):**
   * Keep human contributor documentation out of `/AGENTS.md`, and never introduce HTML comments (`<!-- ... -->`) into `/AGENTS.md`.
4. **Comment & Whitespace Invariance (`ADR-016` / `ADR-018`):**
   * Code extractors and structural hashes (`struct_6hex`) must remain invariant to comments, docstrings, and non-semantic whitespace so routine documentation edits Zero-Touch Auto-Ack on `--sync`, while `GOVERNANCE` artifacts hash normalized full text.

## 3. Local Verification & Pre-PR Checklist

Before submitting a Pull Request, run the full stdlib test suite and dogfood `tokenme-sync.py` against the repository root:

```bash
# 1. Run all zero-dependency unit and integration tests
python -m unittest discover -v

# 2. Synchronize coordinates and hashes if files were added, moved, or modified
python tokenme-sync.py --sync

# 3. Hydrate any [BOOTSTRAP_REQUIRED] cells or acknowledge verified [SIG_DRIFT] locks, then verify clean state
python tokenme-sync.py --triage
python tokenme-sync.py --check
```

Both `unittest` and `python tokenme-sync.py --check` must exit `0` with zero unresolved `[BOOTSTRAP_REQUIRED]`, `[STALE_EDGE]`, or `[SIG_DRIFT]` markers.

## 4. Licensing of Contributions

`endean-eng/tokenme` is dual-licensed (see [`/LICENSE`](/LICENSE)):
* Contributions to specification documents, white papers, and Architecture Decision Records (`README.md` and `docs/**`) are licensed under **Creative Commons Attribution 4.0 International (CC-BY 4.0)**.
* Contributions to executable scripts, extractors, templates, and test suites (`tokenme-sync.py`, `tests/**`, `.github/**`) are licensed under the **MIT License**.

By submitting a Pull Request, you agree to license your contribution under the applicable license(s) above.
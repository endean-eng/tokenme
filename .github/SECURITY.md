# Security Policy

## Supported Versions

Security fixes apply to the latest mainline specification and reference synchronizer release:

| Version | Supported | Notes |
| :--- | :--- | :--- |
| `2.2.x` (`main`) | Yes | Active zero-dependency `tokenme-sync.py` CLI and `TOKENME.txt` v2.2 spec |
| `< 2.2.0` | No | Pre-mainline / legacy specification drafts; upgrade to `>= 2.2.1` |

## Security Model & Scope

`tokenme-sync.py` is designed for high-assurance and air-gapped environments:
* **Zero Supply-Chain Dependencies:** Runs strictly on the Python `>= 3.9` standard library with `0` third-party packages.
* **100% Offline Execution:** Opens zero network sockets, transmits zero telemetry, and runs no persistent background services.

Within that local CLI boundary, we treat the following classes of issues as **in-scope security vulnerabilities**:
1. **Path Traversal or Symlink Escape (`ADR-006`):** Any bypass allowing `tokenme-sync.py` to traverse outside the target repository root, follow untrusted symlinks, or overwrite arbitrary host files during `--init`, `--sync`, `--compact`, or `.l3.txt` sidecar generation.
2. **Subprocess Argument Injection:** Unsafe path or ref handling when invoking local `git` commands during `--triage`.
3. **Cryptographic Verification or Gate Spoofing (`ADR-008`, `ADR-016`, `ADR-017`):** Bypassing `STATE_ROOT` Merkle verification (`--check`), forging `[#sig:xxxxxx]` / `[#ovrd:xxxxxx]` locks without valid structural state or interactive TTY challenge completion, or masking `[STALE_EDGE]` / `[SIG_DRIFT]` drift markers.
4. **Local Resource Exhaustion (DoS):** Catastrophic regular-expression backtracking (ReDoS), unbounded memory allocation on malformed binary headers (PNG/JPEG/SVG/PDF), or infinite recursion when scanning untrusted repository trees.

## Reporting a Vulnerability

**Please do not open a public GitHub Issue for suspected security vulnerabilities.**

Instead, report vulnerabilities privately through **[GitHub Private Vulnerability Reporting](https://github.com/endean-eng/tokenme/security/advisories/new)**:

1. Navigate to the **Advanced Security** tab of `endean-eng/tokenme` and click **Report a vulnerability**.
2. Provide the affected `tokenme-sync.py` version (or commit hash), Python version, OS, and a minimal proof-of-concept directory structure or file input.

### Response Timeline

* **Initial Acknowledgment:** Within **5 business days** of submission.
* **Triage & Remediation:** Confirmed vulnerabilities will be patched on a private advisory branch with a zero-dependency regression test in `tests/` before publishing a release and coordinated security advisory credit.
# Security Policy

## Supported Versions

Security fixes apply to the latest mainline specification and reference CLI release:

| Version | Supported | Notes |
| :--- | :--- | :--- |
| `3.3.x` (`main`) | Yes | Active zero-dependency `tokenme` CLI (`tokenme_sync.py` / `tokenme-sync.py`) and `TOKENME.txt` v3.0 spec |
| `< 3.3.0` | No | Legacy `v2.x` (`*.l3.txt`) and pre-release `3.0`-`3.2` builds; upgrade to `>= 3.3.0` (`tokenme --migrate-v3`) |

## Security Model & Scope

The `tokenme` CLI (`tokenme_sync.py`, `tokenme/`, and the standalone `tokenme-sync.py` release asset) is built for commercial, air-gapped, and security-sensitive repositories:

* **Zero Runtime Supply-Chain Dependencies:** Runs exclusively on the Python `>= 3.9` standard library with `0` third-party runtime packages.
* **Offline-Only Execution:** Opens zero network sockets, transmits zero telemetry, and spawns zero persistent background daemons.
* **Untrusted-Clone Plugin Isolation:** Optional `.tokenme/plugins/*.py` hooks (`PLUGIN_API_VERSION = 1`) do not import or execute unless explicitly authorized via interactive TTY `tokenme --trust-plugins` (untracked `git config --local` SHA-256 digest match) or per-invocation `--allow-plugins`.

Within that local CLI boundary, the following classes of issues are **in-scope security vulnerabilities**:

1. **Path Traversal, Symlink, or Junction Escape (`ADR-006`, `ADR-022`, `ADR-023`, `ADR-024`):** Any bypass allowing `tokenme` to traverse outside the target repository root, follow symlinks or Windows directory junctions, escape `.tokenme/plugins/` path-jailing or `*.why.txt` `Check:` watch confinement, or overwrite arbitrary host files during `--init*`, `--sync`, `--compact`, `--migrate-v3`, or `*.skim.txt` / `*.why.txt` sidecar generation.
2. **Unauthorized Plugin Execution or Subprocess Argument Injection (`ADR-024`):** Any code path that imports or runs `.tokenme/plugins/*.py` without verified local SHA-256 trust or `--allow-plugins`, bypasses Class B subprocess timeout or `PYTHONSAFEPATH=1` isolation, or permits argument/ref injection when invoking local `git` commands.
3. **Cryptographic Verification, TTY Challenge, or Local-Overlay Leak Bypass (`ADR-008`, `ADR-017`, `ADR-023`, `ADR-025`):** Bypassing `# STATE_ROOT` or `# LOCAL_STATE_ROOT` Merkle checks (`--check`, `--check --staged`), forging `[#sig:xxxxxx]`, `[#check_sig:xxxxxx]`, or `[#ovrd:xxxxxx]` locks, bypassing interactive `CONIN\$` / `/dev/tty` CSPRNG challenges on `--override-budget`, `HUMAN_LOCKED` `*.why.txt` `--ack`, or `--trust-plugins`, masking `[STALE_EDGE]` / `[SIG_DRIFT]` / `[ADR_DRIFT]` markers, or allowing unignored or staged `TOKENME.local*.txt` private overlay files past `PRIVATE_PATH_NOT_GITIGNORED` and `STAGED_LOCAL_OVERLAY_ARTIFACT` gates.
4. **Local Resource Exhaustion (DoS):** Catastrophic regular-expression backtracking (ReDoS), unbounded memory allocation on malformed binary or vector payloads (PNG/JPEG/WebP/SVG/PDF), deep XML/SVG tree exhaustion, or non-terminating directory scans on untrusted trees.

## Reporting a Vulnerability

**Please do not open a public GitHub Issue or Discussion for suspected security vulnerabilities.**

Report vulnerabilities privately through **[GitHub Private Vulnerability Reporting](https://github.com/endean-eng/tokenme/security/advisories/new)**:

1. Open the **Security** tab of `endean-eng/tokenme` and click **Report a vulnerability**.
2. Include the `tokenme --version` output (or Git commit hash), invocation surface (`tokenme`, `python -m tokenme`, or standalone `tokenme-sync.py`), Python version, operating system, and a minimal proof-of-concept directory layout or input payload.

### Response Timeline

* **Initial Acknowledgment:** Typically within **5 business days** of submission.
* **Triage & Remediation:** Confirmed vulnerabilities are patched on a private advisory branch with a zero-dependency `unittest` regression test under `tests/` prior to cutting a patched release and publishing coordinated advisory credit.
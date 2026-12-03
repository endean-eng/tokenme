## Summary

<!-- Concise description of what changed and why. -->

* **Related Issue / Discussion RFC:** <!-- e.g., Closes #12 or Ref Discussion #9 -->

## Changes Made

- 

## Pre-Merge Verification Checklist

- [ ] **Zero External Dependencies (`ADR-006`):** Uses exclusively the Python `>= 3.9` standard library (no third-party packages and no Python `3.10+`-only stdlib APIs).
- [ ] **Offline & Cross-OS Safe (`ADR-008`):** Preserves LF-normalized hashing, atomic `os.replace()` writes, and non-symlink traversal.
- [ ] **Single-State `AGENTS.md` (`ADR-014`):** Leaves `AGENTS.md` free of contributor prose and HTML comments (`<!--`).
- [ ] **Unit Tests Pass:** `python -m unittest discover -v` passes locally, including regression tests for new extractors or bug fixes.
- [ ] **Dogfood Manifest Synced:** Ran `python tokenme-sync.py --sync`, hydrated/acknowledged any affected rows, and verified `python tokenme-sync.py --check` and `python tokenme-sync.py --triage` exit `0`.
- [ ] **Dual-License Agreement:** I confirm this contribution is submitted under the repository's dual license (`CC-BY 4.0` for specification/docs; `MIT` for code/scripts/tests).
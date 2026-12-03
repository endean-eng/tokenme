# Accessibility Statement

`endean-eng/tokenme` is committed to keeping the `TOKENME.txt` specification, documentation, and `tokenme-sync.py` command-line utility accessible to developers using assistive technologies, screen readers, keyboard-only navigation, and monochrome or high-contrast terminal environments.

## Supported Environments & Design Practices

* **Plain-Text, UTF-8 Artifacts:** `TOKENME.txt` manifests, `.l3.txt` surrogates, and Markdown specifications are plain UTF-8 text navigable with standard screen readers, braille displays, and terminal pagers without requiring proprietary GUI viewers.
* **No Color-Only CLI Diagnostics:** `tokenme-sync.py` emits plain-text `stdout` and `stderr` status markers (`[BOOTSTRAP_REQUIRED]`, `[SIG_DRIFT]`, `[STALE_EDGE]`, `[WARN: BUDGET_OVERAGE]`) paired with deterministic POSIX exit codes (`0`, `1`, `2`). Diagnostic meaning never depends on ANSI terminal colors or Unicode emojis.
* **Tabular & Text Equivalents for Visual Diagrams:** Architectural graphics (such as `/docs/assets/TOKENME_triad.png` and Mermaid flowcharts in `/docs/papers/`) are accompanied by structured GitHub Flavored Markdown tables and prose explaining the same state transitions and boundaries.
* **Color-Vision-Deficiency (CVD) Safe Graphics:** Project diagrams use high-contrast palettes and explicit text labels rather than relying solely on red/green hue distinction.

## Known Limitations

* **Plain-Text `.txt` Syntax Highlighting (`ADR-002`):** By design, `TOKENME*.txt` uses the `.txt` extension to avoid static-site generator and Markdown auto-formatter corruption. Editors will render `TOKENME.txt` without syntax highlighting unless `TOKENME*.txt` is mapped to Markdown in local IDE settings.
* **Wide Markdown Pipe Tables:** The 5-column `# === [FILES] ===` table in `TOKENME.txt` is formatted on single lines for deterministic line-coordinate parsing, which may require horizontal scrolling or line-wrap toggling in narrow viewports.

## Reporting Accessibility Barriers

If you encounter an accessibility barrier in our CLI output, documentation formatting, math rendering, or diagrams:
1. Open an issue in **[GitHub Issues](https://github.com/endean-eng/tokenme/issues)** describing the file, command, or assistive tool affected, or
2. Start a thread in **[GitHub Discussions](https://github.com/endean-eng/tokenme/discussions)**.
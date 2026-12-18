# Contributing Native Language Extractors (`SYMBOL_EXTRACTORS`)

Out of the box, `tokenme-sync.py` ships with native `ast` symbol extraction for Python (`.py`, `.pyi`) and handles all other source languages via string-safe comment-stripped structural hashing (`content_8hex:struct_6hex`) plus persistent `syms=[...]` / `keys=[...]` declarations in `# === [FILES] ===` Column 4 (`ADR-006`, `ADR-018`).

Contributors fluent in another language ecosystem (Go, Rust, TypeScript/JavaScript, Google Apps Script, C/C++, Java, C#, PowerShell) can add **automatic symbol discovery, arity counting, `[Lstart-Lend]` spans, and per-symbol `[TOPOLOGY]` drift hashes** without touching the core sync, sharding, triage, or Merkle engine by registering a function in `SYMBOL_EXTRACTORS`.

> [!TIP]
> **Repository-Local Lexers & Sidecar Hydrators (`.tokenme/plugins/`, `ADR-024`):** For domain-specific formats (CNC G-code, KiCad s-expressions, HDL, or local CAD/PDF `.skim.txt` hydrators) that travel with an individual repository rather than upstream `tokenme_sync.py`, declare plain-stdlib `PLUGIN_API_VERSION = 1` hooks (`extract_symbols(rel_path, text) -> dict` or `hydrate_sidecar(rel_path, asset_path, asset_meta) -> dict`) under `.tokenme/plugins/` in `.tokenme/config.json` (`config_version: 2`) and approve execution locally via `tokenme --trust-plugins` (or `--allow-plugins` in CI).

---

## 1. Non-Negotiable Architectural Rules (`ADR-006` & `ADR-018`)

Every native extractor merged into `tokenme-sync.py` must satisfy five invariants:

1. **Zero Third-Party Dependencies:** Use **only** the Python `>= 3.9` standard library (`re`, `io`, `hashlib`, finite-state character/token scanners, etc.). No `pip` packages (`tree-sitter`, `esprima`, `pycparser`), no compiled wheels, and no external CLI subprocesses (`go`, `rustc`, `node`, `ctags`).
2. **Single-Pass Lexing Over Naive Line Regexes:** Never scrape `function` or `class` keywords from raw unlexed text with standalone regular expressions. A lexer MUST track string literals, character escapes, and line/block comments left-to-right in a single `O(N)` pass so:
   * Commented-out code and string literals (`"func fake() {}"`, `"https://..."`) never emit ghost symbols.
   * Unmatched quotes inside comments (`// don't panic`) never swallow the remainder of the file as a string literal.
   * Language-specific tokens (JS regex literals `/a\/b/`, template literals `` `${...}` ``, Rust lifetime ticks `'a` vs. char `'x'` and raw strings `r#"..."#`, Go raw backtick strings `` `...` ``) are handled deterministically.
3. **Comment & Whitespace Hash Invariance (`Zero-Touch Auto-Ack`):** Adding docstrings, JSDoc, comments, or formatting whitespace MUST NOT alter `symbol_sigs` (including `symbol_sigs["*"]`). Only signature, structural, or call/body-token mutations should shift structural hashes.
4. **Fail-Closed Quarantine Compatibility:** Only raise `SyntaxError` (setting `exc.lineno`) when a file is genuinely malformed and lexical boundaries cannot be recovered. `scan_repository()` catches `SyntaxError` and isolates the file in `# === [QUARANTINE] ===` as `[UNPARSEABLE: SyntaxError at L<lineno>]`.
5. **Python 3.9 Compatibility:** Avoid Python `3.10+` syntax or stdlib additions (`match`/`case`, `X | Y` union runtime types without `from __future__ import annotations`, or `Path.write_text(..., newline=...)` in tests). CI enforces compatibility across Linux and Windows starting at Python `3.9`.

---

## 2. The Extractor Data Contract

During repository traversal, `scan_repository()` reads each UTF-8 source file, normalizes CRLF/CR line endings to `\n`, and dispatches by lowercase file extension (`ext = fpath.suffix.lower()`):

```python
extractor = SYMBOL_EXTRACTORS.get(ext)
if extractor is not None:
    res = extractor(rel_file, text)
```

### 2.1 Types & Return Schema (`tokenme-sync.py`)

```python
@dataclass
class SymbolSpan:
    kind: str                       # "class" for types/structs/interfaces/classes; "def" (or "fn") for functions/methods
    name: str                       # Top-level identifier (" parseConfig ") or dot-qualified ("Server.Start")
    start_line: int                 # 1-based inclusive start line
    end_line: int                   # 1-based inclusive end line (>= start_line)
    arity: int = 0                  # Parameter count (excluding receiver/self/this) or base/trait count for types
    struct_sig: str = "000000"      # 6-hex lowercase structural digest via short_sig_hex(...)
    bound_adr: Optional[str] = None # Optional @bound ADR-NNN tag from surrounding comments

@dataclass(frozen=True)
class NativeExtractionResult:
    symbol_sigs: Dict[str, str]             # REQUIRED: Maps every symbol AND "*" -> 6-hex lowercase digest
    unpruned_symbols: Set[str]              # Complete set(symbol_sigs.keys()) for [TOPOLOGY] anchor resolution
    column4_signature: str                  # Sanitized Column 4 display string (<= b_target UTF-8 bytes)
    effective_loc: int                      # Non-blank, non-comment effective line count (L_eff >= 1)
    symbols: Tuple[SymbolSpan, ...] = ()    # Feeds >75 symbol sharding trigger & 3-stage Column 4 pruning
    archetype: Optional[str] = None         # Optional override; otherwise classify_archetype() is used
    b_target: Optional[int] = None          # Optional precomputed soft byte target
    b_hard: Optional[int] = None            # Optional precomputed 1.25x hard byte ceiling

NativeExtractorFn = Callable[[str, str], NativeExtractionResult]
```

> [!IMPORTANT]
> **Always Populate `symbol_sigs["*"]`:** `scan_repository()` reads `anchor_sigs.get("*", "000000")` to set the file's Column 3 `struct_6hex` digest and validate `file.ext::*` wildcard edges in `# === [TOPOLOGY] ===`. Always compute `symbol_sigs["*"]` deterministically over the file's sorted symbol signatures (or normalized comment-stripped token stream if a file has zero top-level declarations, e.g., `short_sig_hex(norm_skeleton or "empty_<lang>")`).

### 2.2 Naming & Reuse Rules for Seamless Integration

* **Dot-Qualified Method Names (`ADR-005`):** Format class methods, Go receiver methods, and Rust `impl` methods as `TypeName.methodName` (never bare `methodName`). Qualification prevents hash overwrites when two types in the same file both define `.New()`, `.Run()`, or `.Close()`, and satisfies `RE_TOPOLOGY_EDGE` (`[a-zA-Z0-9_$][a-zA-Z0-9_$.-]*`).
* **Free 3-Stage Column 4 Pruning:** If you populate `SymbolSpan` items using `kind="class"` for types/structs/interfaces/classes and `kind="def"` for functions/methods (with `TypeName.method` names), you can pass your `List[SymbolSpan]` directly into `format_pruned_ast_column(syms, b_target=b_target, effective_loc=eff_loc)` followed by `sanitize_table_code_cell(...)`. That gives your language automatic Stage 0 (`<150 LOC` full), Stage 1 (public API), and Stage 2 (`TypeName[Nm]` folding) budget compliance with zero custom formatting code.
* **Test-Suite Archetype Registration:** When adding a new code extension (if not already present in `TEST_SUITE_EXTS`), add it to `TEST_SUITE_EXTS` in `tokenme-sync.py` so `*_test.<ext>`, `*.test.<ext>`, and `*.spec.<ext>` files classify under `TEST_SUITE`.

---

## 3. Built-In Helpers You Should Reuse

Do not duplicate hashing, budget math, or cell escaping inside your extractor. Call the existing helpers in `tokenme-sync.py`:

| Helper Function | Purpose |
| :--- | :--- |
| `short_sig_hex(payload: str) -> str` | Returns a 6-hex lowercase SHA-256 prefix over `payload`. |
| `classify_archetype(rel_path, is_opaque=False, source_text=text)` | Classifies the file into one of the 9 canonical archetypes. |
| `compute_file_budget_bytes(arch, eff_loc)` | Returns `(t_target_tok, b_target_bytes, b_hard_bytes)` for Column 4/5 sizing. |
| `format_pruned_ast_column(symbols, b_target, eff_loc)` | Renders `classes=... ; defs=...` across 3 progressive pruning stages. |
| `sanitize_table_code_cell(val: str) -> str` | Strips backticks (`` ` ``), converts pipes (`\|` -> `;`), and collapses newlines. |
| `_RE_BOUND_ADR` | Regex matching `@bound ADR-NNN` / `@bound IDR-NNN` in adjacent comments. |

---

## 4. Reference Implementation Pattern (Single-Pass Brace/Token Lexer)

Below is a minimal, self-contained template showing how to structure a deterministic single-pass lexer + top-level declaration extractor (illustrated for Go `.go` files, handling `//` line comments, `/* ... */` block comments, `"..."` escaped strings, `'...'` rune literals, and `` `...` `` raw multiline strings):

```python
def _tokenize_go_top_level(text: str) -> Tuple[List[Tuple[str, str, int]], int]:
    """
    Single-pass O(N) Go lexer returning:
      - tokens: List of (tok_kind, tok_text, line_no) outside comments, tracking brace depth
      - effective_loc: Count of lines containing at least one non-comment, non-whitespace token
    Raises SyntaxError with lineno on unclosed block comments, strings, or negative brace depth.
    """
    tokens: List[Tuple[str, str, int]] = []
    code_lines: Set[int] = set()
    n = len(text)
    i = 0
    line = 1
    brace_depth = 0

    while i < n:
        ch = text[i]
        if ch == "\n":
            line += 1
            i += 1
            continue
        if ch in " \t\f\v":
            i += 1
            continue

        # 1. Line comment: // ...
        if ch == "/" and i + 1 < n and text[i + 1] == "/":
            nl = text.find("\n", i + 2)
            i = n if nl == -1 else nl
            continue

        # 2. Block comment: /* ... */
        if ch == "/" and i + 1 < n and text[i + 1] == "*":
            start_ln = line
            end_idx = text.find("*/", i + 2)
            if end_idx == -1:
                raise SyntaxError("Unclosed block comment", ("", start_ln, 0, ""))
            line += text.count("\n", i + 2, end_idx)
            i = end_idx + 2
            continue

        # 3. Quoted string ("...") or rune ('...')
        if ch in ('"', "'"):
            quote = ch
            start_ln = line
            code_lines.add(line)
            j = i + 1
            while j < n:
                c = text[j]
                if c == "\n":
                    raise SyntaxError("Unclosed string literal", ("", start_ln, 0, ""))
                if c == "\\":
                    j += 2
                    continue
                if c == quote:
                    break
                j += 1
            else:
                raise SyntaxError("Unclosed string literal", ("", start_ln, 0, ""))
            tokens.append(("LIT", quote, line))
            i = j + 1
            continue

        # 4. Raw backtick string (`...`, may span multiple lines)
        if ch == "`":
            start_ln = line
            end_idx = text.find("`", i + 1)
            if end_idx == -1:
                raise SyntaxError("Unclosed raw string literal", ("", start_ln, 0, ""))
            span_newlines = text.count("\n", i + 1, end_idx)
            for offset in range(span_newlines + 1):
                code_lines.add(line + offset)
            tokens.append(("LIT", "`", line))
            line += span_newlines
            i = end_idx + 1
            continue

        # 5. Punctuation & brace tracking
        code_lines.add(line)
        if ch == "{":
            brace_depth += 1
            tokens.append(("{", "{", line))
            i += 1
            continue
        if ch == "}":
            brace_depth -= 1
            if brace_depth < 0:
                raise SyntaxError("Unmatched closing brace", ("", line, 0, ""))
            tokens.append(("}", "}", line))
            i += 1
            continue
        if ch in "(),*[];=":
            tokens.append(("PUNC", ch, line))
            i += 1
            continue

        # 6. Identifiers & keywords
        if ch.isalpha() or ch == "_":
            j = i + 1
            while j < n and (text[j].isalnum() or text[j] == "_"):
                j += 1
            tokens.append(("IDENT", text[i:j], line))
            i = j
            continue

        # 7. Operators / numbers (normalized for body structural hashing)
        j = i + 1
        while j < n and text[j] not in " \t\n\f\v/\"'`{}(),*[];=":
            j += 1
        tokens.append(("OTHER", text[i:j], line))
        i = j

    if brace_depth != 0:
        raise SyntaxError("Unclosed brace block at EOF", ("", line, 0, ""))
    return tokens, max(1, len(code_lines))


def extract_go_native_symbols(rel_path: str, text: str) -> NativeExtractionResult:
    """Deterministic Python stdlib extractor for Go (.go) source files."""
    tokens, eff_loc = _tokenize_go_top_level(text)
    syms: List[SymbolSpan] = []
    anchor_sigs: Dict[str, str] = {}

    # Walk top-level `type <Name> struct|interface` and `func [(recv Type)] <Name>(...)`
    # ... populate SymbolSpan(kind="class"|"def", name=qual_name, start_line=..., end_line=..., arity=..., struct_sig=...)
    # ... record anchor_sigs[qual_name] = sig

    arch = classify_archetype(rel_path, is_opaque=False, source_text=text)
    _, b_target, b_hard = compute_file_budget_bytes(arch, eff_loc)

    if anchor_sigs:
        wildcard_payload = "|".join(f"{k}:{v}" for k, v in sorted(anchor_sigs.items()))
    else:
        wildcard_payload = "|".join(f"{k}:{v}" for k, v, _ in tokens) or "empty_go"
    anchor_sigs["*"] = short_sig_hex(wildcard_payload)

    raw_col4 = format_pruned_ast_column(syms, b_target=b_target, effective_loc=eff_loc)
    col4 = sanitize_table_code_cell(raw_col4)

    return NativeExtractionResult(
        symbol_sigs=anchor_sigs,
        unpruned_symbols=set(anchor_sigs.keys()),
        column4_signature=col4,
        effective_loc=eff_loc,
        symbols=tuple(syms),
        archetype=arch,
        b_target=b_target,
        b_hard=b_hard,
    )
```

Register the extension in `SYMBOL_EXTRACTORS`:

```python
SYMBOL_EXTRACTORS: Dict[str, NativeExtractorFn] = {
    ".py": extract_python_native_symbols,
    ".pyi": extract_python_native_symbols,
    ".go": extract_go_native_symbols,
}
```

---

## 5. Required Unit Test Suite (`tests/test_extractor_<lang>.py`)

Every extractor PR must include a dedicated, fast, zero-dependency `unittest` file inside `tests/` inheriting from `tests.harness.TokenmeTestCase`. At minimum, cover these six edge cases:

```python
from __future__ import annotations

from pathlib import Path
import unittest

from tests.harness import TokenmeTestCase, load_tokenme_sync_module

ts = load_tokenme_sync_module(Path(__file__).resolve().parents[1])


class GoExtractorTestSuite(TokenmeTestCase):
    ts_mod = ts
    tmp_prefix = "tokenme_test_go_"

    def test_01_qualified_methods_spans_and_arity(self) -> None:
        """Extracts top-level types, Type.Method receivers, arities, and [Lstart-Lend] spans."""
        ...

    def test_02_comment_and_apostrophe_invariance_auto_ack(self) -> None:
        """Adding // don't panic or /* block */ comments changes content_hash while struct_sig matches."""
        ...

    def test_03_strings_containing_comment_and_keyword_tokens(self) -> None:
        """Strings like '[https://x.io](https://x.io)' or 'func ghost() {}' produce zero ghost symbols."""
        ...

    def test_04_topology_anchor_locking_and_stale_edge_gate(self) -> None:
        """<file>::Type.Method locks [#sig:xxxxxx] on --sync and blocks --ack on symbol deletion."""
        ...

    def test_05_stage2_pruning_and_cell_sanitization(self) -> None:
        """Large symbol counts prune within b_target with zero raw pipes, backticks, or newlines."""
        ...

    def test_06_malformed_syntax_routes_to_quarantine(self) -> None:
        """Unclosed string/comment/brace raises SyntaxError and routes file to # === [QUARANTINE] ===."""
        ...


if __name__ == "__main__":
    unittest.main()
```

---

## 6. Pre-PR Checklist

Before opening a Pull Request (and ideally after posting a short RFC in **[GitHub Discussions](https://github.com/endean-eng/tokenme/discussions)** to align on edge cases for your target language):

- [ ] **Zero external imports:** Confirm only Python `>= 3.9` standard-library modules are imported (test locally without virtual-environment packages, and avoid `3.10+`-only APIs like `Path.write_text(..., newline=...)`).
- [ ] **Wildcard `"*"` populated:** Confirm `res.symbol_sigs["*"]` is always a valid 6-hex string, even on files containing only constants/imports and zero functions.
- [ ] **Sanitized Column 4:** Confirm `res.column4_signature` passes through `sanitize_table_code_cell()` and never emits `[AGENT_POPULATE_SYMBOLS]`.
- [ ] **Full test & Merkle verification pass:**
  ```bash
  python -m unittest discover -v
  python tokenme-sync.py --sync
  python tokenme-sync.py --check
  python tokenme-sync.py --triage --check
  ```
- [ ] **`AGENTS.md` untouched (`ADR-014`):** Keep extractor contributor docs inside `docs/` and `README.md` only—never add contributor instructions to `AGENTS.md`.
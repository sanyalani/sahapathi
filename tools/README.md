# Tools

Deterministic scripts agents run instead of improvising.

- `segment.py` — text.txt → text.json (paragraphs → sentences → words, stable `p..-s..-w..` IDs). Script-aware presets (bn/hi danda, es inverted punctuation + abbreviations, en/fr/de abbreviations, decimals, ellipsis); verifies word-for-word match with text.txt before writing. `--check <pkg>` re-verifies. Tests: `test_segment.py` (golden chapter reproduces timings.json's 96 sentences exactly).
- `align.py` — narration + text → sentence-anchored word timings (ffmpeg silence detection + DP sentence assignment). Uses segment.py's splitter (`--lang`), so timings sentences always match text.json. Reproduces the founding chapter's timings to within 5ms per sentence boundary.
- `lint_package.py` — mechanical quality gates: source + rights recorded, schema v1, non-empty text, timings monotonic/in-bounds with every word timed, timings words ≡ text words, text.json ≡ text.txt when both present, glossary completeness, orphan entries (case-insensitive), gloss-density warning. Malformed packages get FAIL lines, never tracebacks. Tests: `test_lint_package.py` (45 seeded-defect cases, 100% caught; golden example still passes).

Planned: pronunciation conformance checker per language pack.

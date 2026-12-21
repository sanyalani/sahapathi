# Tools

Deterministic scripts agents run instead of improvising.

- `segment.py` — text.txt → text.json (paragraphs → sentences → words, stable `p..-s..-w..` IDs). Script-aware presets (bn/hi danda, es inverted punctuation + abbreviations, en/fr/de abbreviations, decimals, ellipsis); verifies word-for-word match with text.txt before writing. `--check <pkg>` re-verifies. Tests: `test_segment.py` (golden chapter reproduces timings.json's 96 sentences exactly).
- `align.py` — narration + text → sentence-anchored word timings (ffmpeg silence detection + DP sentence assignment). Uses segment.py's splitter (`--lang`), so timings sentences always match text.json. Reproduces the founding chapter's timings to within 5ms per sentence boundary. Tests: `test_align.py` (synthetic narration with known boundaries — clean, intra-sentence pauses, uneven pace, short-between-long, many-breath-pause long sentence; worst boundary drift 0ms vs the 300ms gate; synthetic drift is a floor, not a field measurement).
- `lint_package.py` — mechanical quality gates: source + rights recorded, schema v1, non-empty text, timings monotonic/in-bounds with every word timed, timings words ≡ text words, text.json ≡ text.txt when both present, glossary completeness, orphan entries (case-insensitive), gloss-density warning. Malformed packages get FAIL lines, never tracebacks. Tests: `test_lint_package.py` (46 seeded-defect cases, 100% caught; golden example still passes).

- `check_links.py` — landing-path link integrity for stranger-facing docs (README, gallery, CONTRIBUTING): local markdown links resolve and issue-template links name template files that exist. Offline; external URLs listed, not fetched. Run before any recruiting pulse.
- `scan_public.py` — secrets/PII scan; PASS required before every push.

Planned: pronunciation conformance checker per language pack.

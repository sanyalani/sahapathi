# Tools

Deterministic scripts agents run instead of improvising.

- `align.py` — narration + text → sentence-anchored word timings (ffmpeg silence detection + DP sentence assignment). Reproduces the founding chapter's timings to within 5ms per sentence boundary.
- `lint_package.py` — mechanical quality gates: rights recorded, timings monotonic/in-bounds, glossary completeness, orphan entries, gloss-density warning.

Planned: `segment.py` (script-aware sentence/word segmentation), pronunciation conformance checker per language pack.

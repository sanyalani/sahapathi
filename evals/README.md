# Quality gates

A chapter ships only when all gates pass. Gates are run by the building agent and reported to the learner.

1. **Package lint** — schema-valid; source + rights recorded; every word timed; timings monotonic, within duration, and timing this exact text (word-for-word vs text.txt); no orphan glossary entries. Lint itself is tested: `tools/test_lint_package.py` seeds 45 defects and requires 100% caught (CTO KR3).
2. **Sync check** — sampled sentence boundaries verified against detected silence; drift > ~300ms fails.
3. **Gloss spot-check** — fresh context (ideally a different model) re-derives meanings for a random sample; disagreements flagged, not silently shipped. Target ≥95% correct-in-context on human audit.
4. **Pronunciation conformance** — respellings follow the language pack's rules.
5. **Rights recorded** — source and rights basis in `chapter.json`. No record, no ship.

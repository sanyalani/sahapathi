# Quality gates

A chapter ships only when all gates pass. Gates are run by the building agent and reported to the learner.

1. **Package lint** — schema-valid; every word timed; timings monotonic, within duration; no orphan glossary entries.
2. **Sync check** — sampled sentence boundaries verified against detected silence; drift > ~300ms fails.
3. **Gloss spot-check** — fresh context (ideally a different model) re-derives meanings for a random sample; disagreements flagged, not silently shipped. Target ≥95% correct-in-context on human audit.
4. **Pronunciation conformance** — respellings follow the language pack's rules.
5. **Rights recorded** — source and rights basis in `chapter.json`. No record, no ship.

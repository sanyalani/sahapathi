# Chapter package (schema v1 draft)

One directory per chapter. Plain files. `schema_version: 1` in `chapter.json`; never break silently.

```
<book>/<chapter>/
  chapter.json    metadata: title, author, chapter, target/known language,
                  learner_level, source, rights_basis, schema_version,
                  generated_by (agent + date), audio_file, audio_included
  text.txt        the reading text, faithful to the edition (canonical)
  text.json       OPTIONAL derived segmentation: paragraphs -> sentences ->
                  words with stable IDs (p1-s0-w3 style). If present it must
                  match text.txt word for word.
  audio.mp3       narration (name declared in chapter.json audio_file)
  timings.json    duration; per sentence and word: start, end (seconds)
  glossary.json   {"words": {surface: entry}} (see glossary-entry)
  companion.md    who's who, what to notice, one discussion question
  learner.json    OPTIONAL learner state, owned by the learner (shape below)
```

## Package states (decision 2026-12-18, from EXP-000 pilot)

- **Full read-along:** audio + timings present (audio may be declared
  `audio_included: false` when it ships via release/regeneration, as in the
  golden example, but timings must still align to a real narration).
- **Text-only:** no narration yet. Declare `"audio_included": false`, ship
  **no** timings.json, and state in `audio_note` what is owed (voice choice →
  narrate → align → re-lint). Lint passes with a warning. **Never fake
  timings** to look complete; an honest text-only package beats a lying
  full one.
- **Excerpt:** if a chapter is much longer than one sitting (~800–1,200
  words ≈ 10 min), excerpt at a coherent break or split into sittings, and
  label it in `chapter.json` chapter field and the companion. Never silently
  truncate.

Rules (all lint-enforced, see `tools/test_lint_package.py` for the seeded
defects): every word timed (full packages — no sentence-sync-only state in
v1); timings monotonic, within audio duration, and word-for-word the same
text as `text.txt`; timings name the narration they align to (`audio_file`);
every glossary key occurs in the text (case-insensitive); `source` and
`rights_basis` recorded or the package is invalid; `schema_version` must be
1. A text-only package should carry an `audio_note` stating what narration
is owed.

## learner.json shape (optional, learner-owned)

```json
{"position": {"paragraph": 0, "sentence": 0}, "speed": 1.0, "theme": "light",
 "saved_words": [], "known_words": []}
```

Agents may create it empty; only the learner's reading updates it. It never
leaves the learner's files.

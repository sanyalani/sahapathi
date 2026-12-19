# Chapter package (schema v1 draft)

One directory per chapter. Plain files. `schema_version: 1` in `chapter.json`; never break silently.

```
<book>/<chapter>/
  chapter.json    metadata: title, author, chapter, languages, learner level,
                  source, rights basis, schema_version, generator (agent + date)
  text.json       paragraphs[] -> sentences[] -> words[]  (stable IDs, surface text)
  audio.mp3       narration
  timings.json    duration; per sentence and word: id, start, end (seconds)
  glossary.json   entries keyed by surface form (see glossary-entry)
  companion.md    who's who, what to notice, one discussion question
  learner.json    position, speed, theme, saved words, known words
```

Rules: every word in `text.json` has timings; timings monotonic and within audio duration; every glossary key occurs in the text; rights basis recorded or the package is invalid.

# Language packs

A pack is data, not code: markdown + JSON that teaches the generic system one language.

A pack contains:
- Pronunciation respelling conventions, with examples
- Archaic / register-shifted → modern mappings
- Script and segmentation rules (sentence terminators, dialogue marks,
  abbreviations that must not split sentences)
- Vetted public-domain sources
- TTS voices tested and known to work
- Gloss style guide with worked examples
- An eval set: sample glosses and pronunciations that must pass

A pack merges when its evals pass and one native-speaker reviewer signs off. A contributor's agent drafts; humans judge.

## No pack for your language yet? (EXP-000 pilot lesson)

You are drafting the first one. Minimum viable draft for one chapter:

1. **Ask the learner the dialect question** if the language has major
   variants (e.g. Castilian vs Latin American Spanish): it decides both
   respellings and narration voice. Never pick silently.
2. Write the respelling convention you will use (alphabet for an English
   reader, stress marking or not) with 10 worked examples from the chapter.
3. Note segmentation traps you hit (abbreviations, inverted punctuation,
   dialogue dashes) and the sentence terminators for `tools/align.py`
   (`--terminators`, default is Bengali `।?!` — wrong for most languages).
4. Ship the draft **inside the chapter package** as
   `<language>-pack-draft.md` and tell the learner it is a draft. It becomes
   `language-packs/<language>/` only via contribution + native review.
   Building the chapter never waits for pack approval.

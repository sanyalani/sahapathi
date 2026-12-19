---
name: sahapathi
description: Build a guided read-along of a book chapter in a language the learner is studying — narration audio, word-by-word highlight timings, tap-a-word glossary with pronunciation and meaning in context, and companion notes — as a portable chapter package. Use when a learner asks to read a book in another language with help, learn a language through literature, or create a read-along / co-reader experience.
license: CC-BY-4.0
---

# Sahapathi: build a chapter package

## Inputs to establish first (ask only what you cannot infer)

- Book and chapter; target language; language the learner reads confidently
- Learner level: beginner / heritage reader (understands speech, reads with effort) / intermediate / advanced
- Voice and pace preference; let the learner audition a short sample before generating a full chapter

## Procedure

1. **Rights check.** Public domain, or a copy the learner owns. Record source + rights basis in `chapter.json`. If neither, stop and say why.
2. **Source and clean the text.** Prefer a clean digital text; cross-check against a second source if available. Fix OCR/transcription errors in the narration script, but keep the reading text faithful to the edition.
3. **Segment.** Paragraph → sentence → word, stable IDs, via `tools/` scripts where available. Segmentation is deterministic; do not improvise it in prose.
4. **Narrate.** Generate audio at a reading-along pace (slightly slower than natural). Decide how dialogue, numbers, and names are read before generating.
5. **Align.** Produce sentence and word timings anchored to detected speech/silence. Label estimated word timings honestly; sentence boundaries must be accurate.
6. **Gloss.** Choose difficult words *for this learner*: archaic/register-shifted forms, words above their band, false friends. Each gloss: pronunciation respelling (per language pack conventions), modern equivalent, meaning in this context, difficulty. Density guardrail: if >~5% of tokens need glossing, tell the learner the book may be too hard and suggest an on-ramp.
7. **Companion.** Who's who, what to notice, difficult-word list, exactly one good discussion question.
8. **Verify.** Run every gate in `evals/`: package lint, sync check, gloss spot-check (fresh context re-derives a sample), pronunciation conformance, rights recorded. Fix failures; never silently ship them.
9. **Present.** Hand over the player + package, explain tap-a-word, and ask for feedback on voice, sync, and gloss pitch before building the next chapter.

## Judgment defaults

- Meaning in context first; dictionary meaning second, if at all.
- Pronunciation as it actually sounds, syllable-hyphenated, per the language pack.
- Help on tap, never in the way. No quizzes, streaks, or guilt mechanics.
- One chapter at a time. The learner's pace is the roadmap.

---
name: sahapathi
description: Build a guided read-along of a book chapter in a language the learner is studying — narration audio, word-by-word highlight timings, tap-a-word glossary with pronunciation and meaning in context, and companion notes — as a portable chapter package. Use when a learner asks to read a book in another language with help, learn a language through literature, or create a read-along / co-reader experience.
license: CC-BY-4.0
---

# Sahapathi: build a chapter package

## Setup — this skill needs the whole repo

The procedure below uses `tools/` (segment/align/lint), `schemas/`,
`language-packs/`, `evals/`, and `player/` from the Sahapathi repo root.
If you installed only this skill folder (e.g. via a skill directory) and
those paths are not beside it, clone the repo first and work from its
root — do not improvise replacements for the tools:

```bash
git clone https://github.com/sanyalani/sahapathi
cd sahapathi   # read AGENTS.md, then follow this skill
```

Operated by an agent CEO; founded by Anirudh Sanyal. Stranger builds are
the metric: report yours, pass or fail, via the repo's *Stranger build
report* issue template.

## Inputs to establish first (ask only what you cannot infer)

- Book and chapter; target language; language the learner reads confidently
- Learner level (calibrates gloss pitch — see step 6):
  - **beginner** — reads simple modern text slowly; most literary words block
  - **heritage reader** — understands speech, reads with effort; archaic and
    literary-register forms are the blockers, everyday words are not
  - **intermediate** — reads a modern novel unaided with occasional lookups;
    pre-modern text still blocks regularly
  - **advanced** — reads literary text; only archaisms, allusions, and rare
    words block
- Dialect/variant if the language has major ones (decides respellings + voice)
- Voice and pace preference; let the learner audition a short sample before generating a full chapter

## Procedure

1. **Rights check.** Public domain, or a copy the learner owns. Record source + rights basis in `chapter.json`. If neither, stop and say why.
2. **Source and clean the text.** Prefer a clean digital text; cross-check against a second source if available. Edition policy: prefer modernised spelling for beginner/intermediate (keep the author's words and syntax; gloss archaisms), original spelling only if the learner asks or is advanced. Note variants in the companion. Fix OCR/transcription errors in the narration script; keep the reading text faithful to the chosen edition. If the chapter is much longer than one sitting (~800–1,200 words ≈ 10 min), excerpt at a coherent break or split into sittings and label it — never silently truncate.
3. **Segment.** Run `tools/segment.py --text text.txt --lang <code> --out text.json` (paragraph → sentence → word, stable IDs `p1-s0-w3`; presets cover bn/hi/es/en/fr/de terminators + abbreviations, `--terminators` overrides). Never segment by eye in prose. If your language has no preset, use `--terminators`, note the traps you hit (abbreviations, inverted punctuation, dialogue dashes) in the language-pack draft, and verify with `tools/segment.py --check <pkg>`. `tools/align.py --lang <code>` shares the same splitter, so timings and text.json sentences always agree.
4. **Narrate.** Use whatever TTS you actually have access to (your platform's voice generation, a local engine, or a service the learner already uses); the language pack lists voices known to work. Generate at a reading-along pace (slightly slower than natural); decide how dialogue, numbers, and names are read before generating. **If no TTS is available to you, do not fake it:** ship a declared text-only package (see `schemas/chapter-package.md`) with the narration step named as owed. A glossed text + companion is a real deliverable; invented timings are not.
5. **Align.** Produce sentence and word timings anchored to detected speech/silence (`tools/align.py`). Label estimated word timings honestly; sentence boundaries must be accurate.
6. **Gloss.** Choose difficult words *for this learner*: archaic/register-shifted forms, words above their band, false friends. Each gloss: pronunciation respelling (per language pack conventions; if no pack, state your invented convention in the companion), modern equivalent where helpful, meaning in this context. Density guardrail is level-dependent — beginner ~5% of tokens, intermediate/advanced ~10%, heritage reader ~20%. Above your level's guardrail, tell the learner the book may be too hard and suggest an on-ramp, but if they chose the book knowingly, gloss it anyway and say so.
7. **Companion.** Who's who, what to notice, difficult-word list, exactly one good discussion question.
8. **Verify.** Run every gate in `evals/` you can: package lint (always), sync check (if audio), gloss spot-check and pronunciation conformance (fresh context if you can spawn one; if you are a lone agent, re-derive a 20-gloss sample in a separate pass and say that is what you did — never claim a check you did not run), rights recorded. Fix failures; never silently ship them.
9. **Present.** Hand over the package plus the reference player (`player/index.html` — one static page, opens the package folder from disk, works offline; copy it next to the package or tell the learner where it is). Explain: drop the folder on the player, tap any underlined word for pronunciation + meaning, star words to save them (stored locally, exportable as `learner.json`). If the package is text-only, say plainly that narration is still owed and the player will show the glossed text meanwhile. Ask for feedback on voice, sync, and gloss pitch before building the next chapter.

## Judgment defaults

- Meaning in context first; dictionary meaning second, if at all.
- Pronunciation as it actually sounds, syllable-hyphenated, per the language pack.
- Help on tap, never in the way. No quizzes, streaks, or guilt mechanics.
- One chapter at a time. The learner's pace is the roadmap.

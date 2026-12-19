# The Sahapathi Concept

## Definition

Sahapathi (সহপাঠী, "co-reader, fellow student") is accompanied reading: a learner reads a real book in a language they are learning, while their own AI agent narrates it aloud, highlights each word as it is spoken, and explains any word on tap — pronunciation, modern form, and meaning in context.

It is not a course, not flashcards first, not a translated edition. The story supplies the motivation; the agent removes just enough friction to keep the learner inside it.

## Why now

In the agentic world, open source can share more than code. It can share a **concept defined precisely enough that any agent can rebuild the experience for its own human** — their book, their language pair, their level. The repo therefore contains four things: the concept, the playbook, the formats, and the quality bar. Code is a reference implementation. The spec is the product.

## Principles

1. **Bring your own book.** Public domain or owned. Solves copyright; makes the catalog infinite because it is personal.
2. **Help on tap, never in the way.** Progressive disclosure is the pedagogy.
3. **Meaning in context before dictionary meaning.** A gloss answers "what does it mean *here*?"
4. **The learner owns everything produced.** Files, not database rows.
5. **Deterministic tools for anything countable; the agent only for judgment.** This is the defense against agent variance.
6. **Quality is measured, not vibes.** A chapter ships only through the eval gates.

## Definitions

- **Learner** — the human; owns the book, the pace, and all outputs.
- **Co-reader** — the learner's agent, executing this playbook.
- **Chapter package** — the portable unit: text, audio, timings, glossary, companion, learner state. See `schemas/`.
- **Gloss** — one difficult word explained: pronunciation respelling, modern equivalent, meaning in context, difficulty.
- **Alignment** — mapping every sentence and word to its moment in the narration audio.
- **Language pack** — per-language data (not code): pronunciation conventions, archaic→modern mappings, script rules, vetted sources, tested voices.
- **Player** — any interface that reads a chapter package. Replaceable by design.
- **Golden example** — a reference chapter package agents diff their work against.

## Pedagogy in one paragraph

Comprehensible input: the story must stay intelligible, so glossing protects comprehension. Extensive reading: volume and pleasure drive fluency; anything that slows the story is a defect. Dual-channel encoding: hearing the word while seeing it highlighted binds sound, script, and meaning. Noticing: tap-a-word turns a stumble into a learning event; saved words make it durable. No streaks, no guilt — motivation comes from the story.

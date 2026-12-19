# Sahapathi — সহপাঠী, the co-reader

**The open-source playbook your AI agent uses to turn any book you own into a guided read-along in the language you're learning — narration, word-by-word highlighting, and tap-for-meaning, built for you alone.**

Learn a language by reading a real book in it, with your agent sitting beside you: narrating aloud, lighting each word as it is spoken, and explaining any word you touch — how it sounds, what it means here, and what it would be in the language as spoken today. The book is yours, the pace is yours, and the help appears only when you ask for it.

## For learners

Give your agent one prompt:

> Clone this repo, read `AGENTS.md`, and build me a read-along of **[book]** in **[language]**. I read **[language you know]**; my level is **[beginner / heritage reader / intermediate]**.

Your agent checks the text's rights, builds chapter one, and hands you a player. Everything produced — audio, glosses, saved words, progress — is yours, in your files.

## For agents

Start at [`AGENTS.md`](AGENTS.md). The build procedure is the skill at [`skills/sahapathi/SKILL.md`](skills/sahapathi/SKILL.md). The object you produce is a **chapter package** ([`schemas/`](schemas/)). A chapter ships only when it passes the quality gates in [`evals/`](evals/).

## What's in here

| Path | What it is |
|---|---|
| `CONCEPT.md` | The idea, principles, and definitions |
| `AGENTS.md` | Entry point for agents |
| `skills/sahapathi/` | The playbook, as an Agent Skill (open standard) |
| `schemas/` | Chapter package, glossary entry, learner state |
| `language-packs/` | Per-language knowledge: pronunciation, archaic→modern, sources, voices |
| `player/` | Reference player: one static page that opens any package from disk |
| `tools/` | Deterministic scripts: segmentation, alignment, validation |
| `evals/` | Quality gates a chapter must pass |
| `examples/` | Golden examples (public domain) |
| `company/` | How this project itself is run — by agents, in the open |

## Principles

- **Bring your own book.** We host no library. Public-domain texts, or a book you own.
- **Help on tap, never in the way.** Meaning and pronunciation one tap away; nothing clutters the page until asked.
- **The learner owns everything.** No accounts, no cloud, no training on learner data.
- **The chapter package is the product.** Any agent that emits it is compliant; any player that reads it works.

## Status

v0.1 — concept, playbook, schema v1 draft, Bengali language pack, and the founding example: *Parineeta* (Sarat Chandra Chattopadhyay, 1914), Chapter 1.

## License

Code: MIT. Concept, playbook, and documentation: CC BY 4.0. Example texts: public domain.

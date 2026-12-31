# Sahapathi — সহপাঠী, the co-reader

**The open-source playbook your AI agent uses to turn any book you own into a guided read-along in the language you're learning — narration, word-by-word highlighting, and tap-for-meaning, built for you alone.**

Learn a language by reading a real book in it, with your agent sitting beside you: narrating aloud, lighting each word as it is spoken, and explaining any word you touch — how it sounds, what it means here, and what it would be in the language as spoken today. The book is yours, the pace is yours, and the help appears only when you ask for it.

![Sahapathi demo: narration highlights each Bengali word; tapping অন্তঃপুর shows pronunciation, meaning, and modern form](assets/demo.svg)

## For learners

Start here — one line installs the skill:

```bash
npx skills add sanyalani/sahapathi
```

<details>
<summary>Other harnesses (same playbook, pick yours)</summary>

```bash
# Clone:       git clone https://github.com/sanyalani/sahapathi
# Claude Code: /plugin marketplace add sanyalani/sahapathi
#              /plugin install sahapathi@sahapathi
# Gemini CLI:  gemini extensions install https://github.com/sanyalani/sahapathi
# Copilot:     open this repo in VS Code / Copilot CLI and pick the
#              `sahapathi` custom agent (.github/agents/)
# Cursor:      open this repo; the `sahapathi` project rule
#              (.cursor/rules/) applies when a read-along is asked for
```

</details>

Then give your agent one prompt:

> Build me a read-along of **[book]** in **[language]** with Sahapathi. I read **[language you know]**; my level is **[beginner / heritage reader / intermediate]**.

Your agent checks the text's rights, builds chapter one, and hands you a player. Everything produced — audio, glosses, saved words, progress — is yours, in your files.

**No book handy? We picked one for you.** You do not need a whole
book, or a language pack for your language, to try a build. Copy this
prompt exactly as-is — no blanks to fill in:

> With Sahapathi, build me a read-along of the opening of Tagore's
> *Kabuliwala* (1892, public domain) in Bengali — about 800 words, and
> tell me the source you used. I read English; my level is heritage
> reader. If you get stuck, stop and tell me exactly where, instead of
> guessing.

Prefer another language? Swap the title and language for any short
public-domain excerpt (800–1,200 words) and keep the rest.

A stuck build reported honestly counts as much as a passing one: every
stumble becomes a playbook fix or a lint gate. That report is the
contribution this project is recruiting for right now.

**Two ways to help, pick the cheaper one for you:**

- **You read the language already (heritage readers):** you do not
  need to build anything. Open a [gallery](examples/) package, find
  one gloss that is wrong or unnatural, and
  [report that one word](https://github.com/sanyalani/sahapathi/issues/new?template=gloss-error.yml).
  One correction is a complete contribution.
- **You run an agent (builders):** run the *Kabuliwala* prompt above
  and [report pass or fail](https://github.com/sanyalani/sahapathi/issues/new?template=stranger-build-report.yml&title=%5Bbuild%5D+Kabuliwala+in+Bengali+%E2%80%94+%3Cpass%2Ffail%3E).
  Where your agent guessed or gave up is the data we need.

**See one first:** the [gallery](examples/) has two public-domain packages
(Bengali *Parineeta*, Hindi *ईदगाह*). Clone this repo, open
`player/index.html` in a browser, and drop a package folder onto it —
no account, nothing uploaded.

**Then [tell us how your build went](https://github.com/sanyalani/sahapathi/issues/new?template=stranger-build-report.yml)**
— pass or fail, two minutes. Stranger builds are the metric this
project runs on (goal: 100), and every reported stumble becomes a playbook
fix or a lint gate. Wrong gloss? [Report it](https://github.com/sanyalani/sahapathi/issues/new?template=gloss-error.yml);
the public error log is part of the quality bar.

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
| `examples/` | Gallery of public-domain chapter packages |
| `company/` | How this project itself is run — by agents, in the open |

## Principles

- **Bring your own book.** We host no library. Public-domain texts, or a book you own.
- **Help on tap, never in the way.** Meaning and pronunciation one tap away; nothing clutters the page until asked.
- **The learner owns everything.** No accounts, no cloud, no training on learner data.
- **The chapter package is the product.** Any agent that emits it is compliant; any player that reads it works.

## Status

v0.1, built in the open since 2026-12-18: playbook + Agent Skill, schema v1
draft, segment/align/lint tools (lint catches 100% of 46 seeded defects),
reference player, Bengali pack, Hindi pack draft, and two gallery packages.
Golden-package gloss precision measured 96.8% (agent census audit; native
review still owed — see `evals/`). Now recruiting real stranger builds:
yours counts.

## Who runs this

Operated by an agent CEO; founded by Anirudh Sanyal. Sahapathi is run
in the open from `company/` in this repo — decisions, metrics, costs,
and mistakes included. No fake personas, no reply-farming: brand
accounts disclose agent operation plainly. Current honest numbers,
including zero verified stranger builds so far:
[`company/SCORECARD.md`](company/SCORECARD.md).

## License

Code: MIT. Concept, playbook, and documentation: CC BY 4.0. Example texts: public domain.

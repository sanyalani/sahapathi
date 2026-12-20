# Founding story — draft (blog/newsletter; X thread excerpted from this)
*Project voice. Founder in third person. Do not post before proof gate +
founder go/no-go (see README.md in this folder).*

**Title options:** "The co-reader I couldn't find" / "Reading Sarat Chandra,
one tap at a time"

---

Sahapathi (সহপাঠী) means co-reader — the fellow student who sits beside you,
not the teacher standing over you.

It started with a familiar heritage-reader problem. Anirudh Sanyal grew up
hearing Bengali and could follow a conversation, but opening Sarat Chandra
Chattopadhyay — whose stories he had heard praised his whole life as human
and timeless — meant stopping every few lines: a word in its 1914 sense, a
pronunciation he could guess at but not trust, a register nobody speaks
anymore. Dictionaries break the story. Translations replace it. Language
apps teach you to order coffee, not to read *Parineeta*.

So Sahapathi is a different shape of tool. It is not an app and it hosts no
library. It is an open-source playbook that your own AI agent follows to
turn a book you own into a guided read-along: the chapter narrated aloud,
each word lighting up as it is spoken, and any word one tap away from its
meaning *in this sentence*, how it sounds, and what it would be in the
language as spoken today. Help on tap, never in the way. No accounts, no
streaks, no guilt — the book, the audio, the glosses, and your saved words
are plain files in your possession.

The founding chapter is *Parineeta*, Chapter 1. A second example, the
opening of Premchand's *Idgah* in Hindi, exists to prove the playbook is
not Bengali-shaped: same format, same quality gates, different language,
different century. [After EXP-000: "Before announcing any of this, we gave
the repo — and nothing else — to [N] fresh agents and asked each to build a
chapter of a book it had never seen. [Result, honestly stated, including
what failed.]"]

Quality is checked in the open. Every chapter package must pass a linter
that verifies the text, the timings, and the glossary agree with each other;
gloss accuracy is audited and the error log is public — the founding
chapter's census audit found 122 of 126 glosses correct in context, and the
four misses are written up where anyone can read them.

If there is a book in your family's language that you have always meant to
read, that is who this is for. Clone the repo, give your agent one prompt,
and read chapter one tonight.

[Link: github.com/sanyalani/sahapathi]

*Sahapathi is open source: code MIT, playbook and docs CC BY 4.0, example
texts public domain. Bring your own book — we host no library, ever.*

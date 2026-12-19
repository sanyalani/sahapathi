# Playbook: building a chapter

The skill (`skills/sahapathi/SKILL.md`) is the procedure. This file collects craft notes from real builds.

## From the founding build (Parineeta, Bengali, Ch. 1–2)

- A 1,092-word chapter narrates to ~10 minutes at 90% pace; ~1,450 words to ~13 minutes. One chapter is one sitting. Good unit.
- Alignment: detect speech/silence segments in the narration, assign segments to sentences by expected duration + pause length (dynamic programming), distribute word timings within sentences by word length and punctuation, skipping silence. Sentence-anchored word timings feel in-step; label them estimated.
- Gloss selection: archaic verb forms (করিয়া, হইয়া, বলিলেন) are the highest-value glosses for heritage readers — one pattern unlocks hundreds of tokens. Gloss the pattern once, mark occurrences.
- Pronunciation respelling must reflect speech, not spelling: Bengali শ/ষ/স → "sh", ঋ → "ri", final inherent vowel usually dropped.
- Learner feedback loop that worked: ship chapter 1, ask three questions (sync? voice? gloss pitch?), tune before chapter 2.

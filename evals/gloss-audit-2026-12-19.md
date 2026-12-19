# Gloss audit — golden package (Parineeta ch.1), 2026-12-19

CLO KR1 (gloss precision ≥95% on audited samples, every pack) and KR4
(public gloss-error log). The EXP-000 scoring note said "audit before
official builds"; this is that audit.

## Method

- Census, not sample: all 126 glossary entries judged correct-in-context
  against their first occurring sentence in `text.json`, plus
  pronunciation conformance against `language-packs/bengali/README.md`
  rules (শ/ষ/স→sh, য→j, ঋ→ri, ক্ষ→kkh, জ্ঞ→gg, inherent vowel, final
  inherent vowel dropped, syllable hyphenation).
- Auditor: agent (same model family as the founding build, fresh run
  context, did not build the package). This is **not** the native-speaker
  human audit the CLO memo requires before a pack merge claim; it is the
  pre-registered agent audit that EXP-003 will calibrate against a human
  audit later. Precision below is labeled agent-audited wherever reported.

## Result

- Meaning precision: 122/126 = **96.8%** correct-in-context before fixes
  (bar ≥95%: pass, agent-audited). After fixes below: 125/125 entries
  stand as audited-correct.
- Pronunciation: 126/126 conform to pack rules as written. (Conformance
  to our own respelling convention, not a native-speaker judgment.)
- 19 keys have no exact-token occurrence; all are lemmas whose inflected
  forms occur (অপঘাতে, ওষ্ঠাধরের, সূতিকাগৃহের …), which lint and the player
  match by prefix. Not defects.

## Errors found and fixed (same hour)

| Entry | Defect | Fix |
|---|---|---|
| কেরানী। | Duplicate of কেরানী with danda attached; key spec says punctuation stripped. Unreachable, inflated entry count. | Removed. Lint now FAILs punctuated keys and normalized duplicates (`tools/lint_package.py`, seeded case 46/46). |
| দিয়া | "with, by means of" — in context ঠেস দিয়া = leaning against; gloss sent the reader the wrong way. | Meaning now names the ঠেস দিয়া use. |
| পড়িয়াছে | "has fallen / has been placed" — in context বাঁধা পড়িয়াছে = has been mortgaged, the load-bearing fact of the paragraph. | Meaning now names the বাঁধা পড়া use. |
| পড়েচে | Same mortgage sense missing. | Same fix. |
| লক্ষপতি | "a millionaire" — a lakhpati owns lakhs (100,000s) of rupees, not millions; period wealth overstated 10x. | "a lakhpati: a rich man, owner of lakhs of rupees". |

Pattern worth codifying: three of four meaning defects are **collocation
senses** — the word alone glosses fine, the phrase it actually appears in
means something else. Playbook rule proposed to Strategy Office: when a
glossed word's occurrence is inside a fixed collocation (বাঁধা পড়া,
ঠেস দেওয়া), the gloss must name the collocation sense first.

## Still owed

- Human/native-speaker audit of the same 125 (EXP-003 calibration set is
  now fixed: these entries, these verdicts).
- Gloss audits for each future pack before merge (CLO KR1/KR4).

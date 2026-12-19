# Hindi pack draft v0.1 (from the Idgah opening build, 2026-12-19)

Status: **draft**. Ships inside this package per `language-packs/README.md`.
Becomes `language-packs/hindi/` only after native-speaker review signs off
the gloss/pronunciation conventions below. Agent-drafted; humans judge.

## Learner archetype
Heritage reader: speaks/understands spoken Hindi (often Hinglish at home),
reads Devanagari slowly, blocked by literary register and village-economy
vocabulary — not by everyday words. Ask the dialect question anyway:
standard (Delhi/UP) Hindi is the default for Premchand; a learner aiming at
another regional variety needs different respellings and voice.

## Where the blockers actually are (vs Bengali)
Bengali's founding problem was archaic verb morphology (সাধু ভাষা). Hindi's
is register mixture:
- **Perso-Arabic layer:** रोज़ा, बदहवास, अरमान, नियामत, खजाना, मुहर्रम.
  Nukta (ज़, फ़, क़) marks these; gloss the word, and note the layer once.
- **Sanskrit literary layer:** प्रभात, मनोहर, शीतल, विपत्ति, विध्वंस.
- **Village economy, now historical:** कोस (distance), तेली (oil-presser),
  सानी-पानी (fodder), पैसे/आने (pre-decimal coinage). Gloss with the
  concrete picture, not just a dictionary equivalent.
- Verb forms are modern; older spellings (आयी, गयी, जायेगा) are spelling,
  not grammar. Keep the edition's spelling, gloss if it blocks.

## Pronunciation respelling convention
Syllable-hyphenated roman for an English reader, as spoken in standard
Hindi, **schwa deletion applied** — the single most important rule:
- Final inherent vowel dropped: मनोहर → ma-no-har, not ma-no-ha-ra.
- Medial schwa drops in the usual environments: समझ → sa-majh,
  लड़का → lad-kaa, कुरते → kur-te.
- Long vowels doubled: aa, ee, oo. Diphthongs: ai, au (तैयारियाँ →
  tai-yaa-ri-yaan, चौधरी → chau-dha-ree).
- Nukta sounds kept distinct: ज़ = z (रोज़ों → ro-zon), फ़ = f, क़ = q.
- Chandrabindu/anusvara nasalisation: गाँव → gaanv, अँधेरा → an-dhe-raa.
- ज्ञ → gya (ज्ञान → gyaan), क्ष → ksh, त्र → tr, ऋ → ri.
- Retroflexes not distinguished from dentals in respelling (ट/त both t,
  ड/द both d) — a deliberate simplification for heritage readers who
  already hear the difference; revisit if beginner packs need it.
Worked examples from this chapter: रोज़ों ro-zon · सुहावना su-haav-naa ·
वृक्षों vrik-shon · तैयारियाँ tai-yaa-ri-yaan · गृहस्थी gri-has-thee ·
बदहवास bad-ha-vaas · अनगिनती an-gin-tee · नियामतें ni-yaa-ma-ten ·
अभागिन a-bhaa-gin · विध्वंस vidh-vans.

## Segmentation traps
- **Modern Hindi editions end sentences with `.` as often as danda `।`.**
  Both cross-checked Idgah sources use `.`. The `hi` preset in
  `tools/segment.py` now splits on both (fixed 2026-12-19, with tests);
  abbreviations डॉ. प्रो. पं. कु. must not split.
- Dialogue is often dash-led without quotes (हामिद—…), and a dash can also
  join a compound (सुई-तागा, गरीब-सूरत). Whitespace tokenisation keeps both
  intact; glossary keys may be hyphenated compounds.
- Semicolons and `!`/`?` behave as in English.

## Sources (public domain)
Premchand (died 1936) is public domain in India (life + 60). Digital texts:
Hindi Wikisource, BharatKosh, and collected-stories sites. Cross-check two
sources: OCR/spelling variants are common (प्रभात/प्रभाव in Idgah's second
sentence). Record which reading you followed in the companion.

## TTS voices
**None tested yet** — this is the pack's open gap, and why the Idgah package
ships text-only. Next Hindi step: audition Hindi voices on this excerpt
(check nukta words रोज़ा/बदहवास and schwa deletion), record the winner and
pace here, then narrate + align + re-lint the package.

## Gloss style
Meaning in context first, with the concrete picture for historical words
(कोस ≈ 3 km on foot; कुबेर = god of wealth, so a pocket of paise is a
treasure). Density for heritage readers ~10–20% of tokens is fine; this
excerpt glosses the register words and leaves everyday Hindi alone.

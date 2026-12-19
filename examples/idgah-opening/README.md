# Generality proof: Idgah opening (Hindi)

Munshi Premchand, *ईदगाह* (1933). Public domain (author died 1936).

Built 2026-12-19 (CLO hour) as the second-language proof the launch gate
requires: a language with no pack, built by the playbook alone. Opening
excerpt (first three paragraphs, one short sitting), text-only — narration
is owed and named in `chapter.json`, never faked. The Hindi pack draft this
build produced ships inside the package as `hindi-pack-draft.md` per
`language-packs/README.md`; it becomes `language-packs/hindi/` only after
native-speaker review.

What the build proved / found:

- Schema, glossary shape, companion shape, and lint transfer unchanged.
- **Stumble:** modern Hindi editions end sentences with `.`, not only
  danda — the `hi` segment preset split nothing. Fixed in
  `tools/segment.py` with tests; Marathi left danda-only as unverified.
- **Stumble:** no tested Hindi TTS voice exists in any pack, so this
  package is honestly text-only. Voice audition is the next Hindi step.
- Gloss pitch differs from Bengali: Premchand's blockers are Perso-Arabic
  register (रोज़ा, बदहवास, नियामत) and village-economy words (कोस, तेली,
  सानी-पानी), not archaic verb morphology. The pack draft records this.

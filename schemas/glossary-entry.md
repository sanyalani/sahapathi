# Glossary entry

`glossary.json` is `{"words": {"<surface>": {entry}, ...}}`. The key is the
word as it appears in the text (punctuation stripped); inflected occurrences
of a key count as occurrences in lint.

```json
{
  "pronunciation": "shoo-tee-kah-gri-her",
  "meaning": "the room where a child is born and the mother rests after delivery",
  "modern": "আঁতুড়ঘর",
  "lemma": "সূতিকাগৃহ",
  "difficulty": "literary",
  "note": "optional: register, etymology, or usage remark"
}
```

- **Required:** `pronunciation`, `meaning`. Everything else is optional —
  the golden example ships required + `modern` only, and that is conforming.
- `pronunciation`: syllable-hyphenated respelling as actually spoken, per
  language-pack conventions. If no pack exists, state the convention you
  invented (dialect, stress marking) in the companion — never teach a dialect
  silently.
- `meaning`: the sense in this chapter's context, in the learner's known
  language. Dictionary meaning second, if at all.
- `modern`: present-day equivalent when the text's form is archaic/register-
  shifted; omit when the word is already modern.
- `difficulty` (optional): `archaic` (form no longer used), `literary`
  (written register, understood but not spoken), `advanced` (modern but
  above the learner's band), `false-friend` (looks like a known-language
  word, means something else), `name` (person/place — gloss as who/where).
  Names may instead live in the companion's who's-who; pick one place, not
  both.

#!/usr/bin/env python3
"""Lint a Sahapathi chapter package against the quality gates that can be
checked mechanically (see evals/README.md). Exit 1 on any failure.

Usage: lint_package.py <chapter-package-dir>
Expects: chapter.json, glossary.json, and text.txt (or text.json).
timings.json + audio are required for a full read-along package; a declared
text-only package (chapter.json: "audio_included": false and no timings.json)
is linted on text/glossary/companion and warned, not failed, for the missing
narration. Never fake timings to pass this lint.

Lint never crashes on a malformed package: every defect it can detect is a
FAIL line a stranger agent can act on, not a traceback. Seeded-defect tests
live in tools/test_lint_package.py (CTO KR3: lint catches 100% of them).
"""
import json, math, pathlib, sys

PUNCT = "।?!,;:—\"'().¿¡…«»“”‘’"
# Gloss-density guardrail by learner level (decision 2026-12-18): ~5% is a
# beginner rule. Heritage readers legitimately gloss far more (founding
# chapter ~18%). Lint warns; humans judge.
DENSITY_LIMIT = {"beginner": 0.05, "intermediate": 0.10,
                 "heritage reader": 0.20, "heritage": 0.20, "advanced": 0.10}


def norm(word):
    """Comparison form: punctuation stripped, casefolded. Sentence-initial
    capitals (Hola vs glossary key hola) are the same word in Latin scripts;
    casefold is a no-op for Bengali/Devanagari."""
    return str(word).strip(PUNCT).casefold()


def is_number(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) \
        and math.isfinite(x)


def words_from_text(root, errors):
    """Word list from text.txt, else text.json (paragraphs/sentences/words).
    Returns None when neither exists; appends to errors on malformed JSON."""
    txt = root / "text.txt"
    if txt.exists():
        return [w.strip(PUNCT) for w in txt.read_text().split() if w.strip(PUNCT)]
    tj = root / "text.json"
    if tj.exists():
        try:
            data = json.loads(tj.read_text())
        except (json.JSONDecodeError, UnicodeDecodeError) as e:
            errors.append(f"text.json: not valid JSON ({e})")
            return []
        words = []

        def walk(node):
            if isinstance(node, dict):
                if isinstance(node.get("words"), list):
                    for w in node["words"]:
                        t = (w.get("text") or w.get("surface")) \
                            if isinstance(w, dict) else w
                        if t:
                            words.append(str(t).strip(PUNCT))
                for v in node.values():
                    walk(v)
            elif isinstance(node, list):
                for v in node:
                    walk(v)

        walk(data)
        return [w for w in words if w]
    return None


def main():
    if len(sys.argv) != 2:
        print("usage: lint_package.py <chapter-package-dir>")
        return 2
    root = pathlib.Path(sys.argv[1])
    errors, warnings = [], []

    if not root.is_dir():
        print(f"FAIL {root} is not a package directory")
        return 1

    def load(name, required=True):
        p = root / name
        if not p.exists():
            if required:
                errors.append(f"missing {name}")
            return None
        try:
            data = json.loads(p.read_text())
        except (json.JSONDecodeError, UnicodeDecodeError) as e:
            errors.append(f"{name}: not valid JSON ({e})")
            return None
        if not isinstance(data, dict):
            errors.append(f"{name}: top level must be a JSON object")
            return None
        return data

    chapter = load("chapter.json")
    glossary = load("glossary.json")
    timings = load("timings.json", required=False)
    if chapter is None or glossary is None:
        print("\n".join("FAIL " + e for e in errors))
        return 1

    for field in ("rights_basis", "source"):
        v = chapter.get(field)
        if not (isinstance(v, str) and v.strip()):
            errors.append(f"chapter.json: {field} not recorded (gate 5)")
    if chapter.get("schema_version") != 1:
        errors.append("chapter.json: schema_version is not 1 "
                      "(this lint understands schema v1 only)")
    if not (root / "companion.md").exists():
        warnings.append("missing companion.md")

    text_words = words_from_text(root, errors)
    if text_words is None:
        errors.append("missing text.txt (or text.json)")
        text_words = []
    elif not text_words:
        errors.append("text is empty: a package with no words is not a chapter")
    # Schema rule, checked mechanically: derived text.json must match the
    # canonical text.txt word for word (tools/segment.py --check).
    if (root / "text.txt").exists() and (root / "text.json").exists():
        sys.path.insert(0, str(pathlib.Path(__file__).parent))
        import segment as segment_tool
        try:
            text_json = json.loads((root / "text.json").read_text())
            for e in segment_tool.check(
                    (root / "text.txt").read_text(), text_json):
                errors.append(e)
        except (json.JSONDecodeError, UnicodeDecodeError, KeyError,
                TypeError, AttributeError) as e:
            errors.append(f"text.json: malformed segmentation ({e!r})")

    words = []
    if timings is None:
        if chapter.get("audio_included") is False:
            warnings.append("text-only package: no audio/timings declared; "
                            "sync gate not applicable, narration still owed")
            note = chapter.get("audio_note")
            if not (isinstance(note, str) and note.strip()):
                warnings.append("text-only package: audio_note should state "
                                "what narration is owed (voice -> narrate "
                                "-> align -> re-lint)")
        else:
            errors.append("missing timings.json (declare audio_included: false "
                          "for an honest text-only package)")
        words = text_words
    else:
        audio_name = chapter.get("audio_file") or timings.get("audio_file")
        if not (isinstance(audio_name, str) and audio_name.strip()):
            errors.append("timings.json present but no audio_file declared "
                          "in chapter.json or timings.json: timings must "
                          "name the narration they align to")
        elif not (root / audio_name).exists():
            if chapter.get("audio_included") is False:
                warnings.append(f"audio {audio_name} not committed (declared in chapter.json)")
            else:
                errors.append(f"audio file {audio_name} not in package")
        duration = timings.get("duration")
        if not is_number(duration) or duration <= 0:
            errors.append("timings.json: duration missing or not a positive number")
            duration = None
        paragraphs = timings.get("paragraphs")
        if not isinstance(paragraphs, list):
            errors.append("timings.json: paragraphs must be a list")
            paragraphs = []
        last_end = 0.0
        last_word_end = 0.0
        for para in paragraphs:
            if not isinstance(para, dict) \
                    or not isinstance(para.get("sentences"), list):
                errors.append("timings.json: paragraph without a sentences list")
                continue
            for sent in para["sentences"]:
                if not isinstance(sent, dict):
                    errors.append("timings.json: sentence is not an object")
                    continue
                idx = sent.get("index", "?")
                start, end = sent.get("start"), sent.get("end")
                if not is_number(start) or not is_number(end):
                    errors.append(f"sentence {idx}: start/end missing or not numbers")
                    continue
                if start < 0:
                    errors.append(f"sentence {idx}: starts before 0")
                if end < start:
                    errors.append(f"sentence {idx}: ends ({end}) before it starts ({start})")
                if start < last_end - 0.001:
                    errors.append(f"sentence {idx}: starts before previous ends")
                if duration is not None and end > duration + 0.5:
                    errors.append(f"sentence {idx}: ends after audio duration")
                last_end = max(last_end, end)
                sent_words = sent.get("words")
                if not isinstance(sent_words, list) or not sent_words:
                    # Schema v1: every word timed in a full package. A
                    # sentence-sync fallback state does not exist yet; if
                    # weak-TTS languages need one, it gets declared in the
                    # schema first, not smuggled past lint.
                    errors.append(f"sentence {idx}: no word timings "
                                  "(schema v1: every word timed)")
                    continue
                for w in sent_words:
                    if not isinstance(w, dict) \
                            or not isinstance(w.get("text"), str) \
                            or not w["text"].strip(PUNCT):
                        errors.append(f"sentence {idx}: word without text")
                        continue
                    ws, we = w.get("start"), w.get("end")
                    if not is_number(ws) or not is_number(we):
                        errors.append(f"word {w['text']!r}: start/end missing or not numbers")
                        continue
                    if we < ws:
                        errors.append(f"word {w['text']!r}: ends before it starts")
                    if ws < last_word_end - 0.001:
                        errors.append(f"word {w['text']!r}: starts before previous word ends")
                    if not (start - 0.5 <= ws <= we <= end + 0.5):
                        errors.append(f"word {w['text']!r}: timings outside its sentence")
                    last_word_end = max(last_word_end, we)
                    words.append(w["text"].strip(PUNCT))
        if not words:
            errors.append("timings.json: no words found")
            words = text_words
        elif text_words:
            # Timings must time THIS text: word-for-word against canonical
            # text (punctuation/case-insensitive), same invariant segment.py
            # enforces for text.json. Catches fake or stale timings.
            want = [norm(w) for w in text_words]
            got = [norm(w) for w in words]
            if want != got:
                errors.append(f"timings.json words diverge from text: "
                              f"{len(got)} timed vs {len(want)} in text")
                for i, (a, b) in enumerate(zip(want, got)):
                    if a != b:
                        errors.append(f"first divergence at word {i}: "
                                      f"text {a!r} vs timings {b!r}")
                        break

    entries = glossary.get("words", glossary)
    if not isinstance(entries, dict):
        errors.append("glossary.json: words must be an object of "
                      "{surface: entry} (see schemas/glossary-entry.md)")
        entries = {}
    if not entries:
        warnings.append("glossary has no entries: help on tap is the product")
    word_set = {norm(w) for w in words}
    seen_stems = {}
    for key, entry in entries.items():
        stem = norm(key)
        if not stem:
            errors.append(f"glossary entry {key!r}: empty key")
            continue
        # Keys are punctuation-stripped surfaces (glossary note, schema);
        # a punctuated or case-variant duplicate (কেরানী। beside কেরানী,
        # found in the 2026-12-19 gloss audit) is unreachable dead weight
        # that inflates entry counts and gloss-density math.
        if key != key.strip(PUNCT):
            errors.append(f"glossary entry {key!r}: key carries punctuation; "
                          f"use the stripped surface {key.strip(PUNCT)!r}")
        if stem in seen_stems:
            errors.append(f"glossary entry {key!r}: duplicates "
                          f"{seen_stems[stem]!r} after punctuation/case "
                          "normalization; keep one entry")
        else:
            seen_stems[stem] = key
        # Keys may be lemmas; inflected surfaces (সূতিকাগৃহের for সূতিকাগৃহ)
        # count as occurrences.
        if stem not in word_set and not any(w.startswith(stem) for w in word_set):
            warnings.append(f"glossary entry {key!r} does not occur in text (orphan)")
        if not isinstance(entry, dict):
            errors.append(f"glossary entry {key!r}: entry must be an object "
                          "with pronunciation and meaning")
            continue
        for field in ("pronunciation", "meaning"):
            v = entry.get(field)
            if not (isinstance(v, str) and v.strip()):
                errors.append(f"glossary entry {key!r}: missing {field}")
    stems = [norm(k) for k in entries if norm(k)]
    glossed = sum(1 for w in words
                  if any(norm(w).startswith(st) for st in stems))
    density = glossed / max(1, len(words))
    level = str(chapter.get("learner_level", "")).lower()
    if level not in DENSITY_LIMIT:
        warnings.append(f"learner_level {level or 'unspecified'!r} not a known "
                        f"level {sorted(DENSITY_LIMIT)}: density guardrail "
                        "defaulted to 10%")
    limit = DENSITY_LIMIT.get(level, 0.10)
    if density > limit:
        warnings.append(f"gloss density {density:.1%} > {limit:.0%} guardrail for "
                        f"level {level or 'unspecified'!r}: book may be too hard")

    for w in warnings:
        print("WARN " + w)
    for e in errors:
        print("FAIL " + e)
    print(f"{'FAIL' if errors else 'PASS'}: {len(words)} words, "
          f"{len(entries)} glossary entries, "
          f"{len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())

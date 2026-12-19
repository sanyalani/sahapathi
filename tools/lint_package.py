#!/usr/bin/env python3
"""Lint a Sahapathi chapter package against the quality gates that can be
checked mechanically (see evals/README.md). Exit 1 on any failure.

Usage: lint_package.py <chapter-package-dir>
Expects: chapter.json, glossary.json, and text.txt (or text.json).
timings.json + audio are required for a full read-along package; a declared
text-only package (chapter.json: "audio_included": false and no timings.json)
is linted on text/glossary/companion and warned, not failed, for the missing
narration. Never fake timings to pass this lint.
"""
import json, pathlib, sys

PUNCT = "।?!,;:—\"'().¿¡…«»“”‘’"
# Gloss-density guardrail by learner level (decision 2026-12-18): ~5% is a
# beginner rule. Heritage readers legitimately gloss far more (founding
# chapter ~18%). Lint warns; humans judge.
DENSITY_LIMIT = {"beginner": 0.05, "intermediate": 0.10,
                 "heritage reader": 0.20, "heritage": 0.20, "advanced": 0.10}


def words_from_text(root):
    """Word list from text.txt, else text.json (paragraphs/sentences/words)."""
    txt = root / "text.txt"
    if txt.exists():
        return [w.strip(PUNCT) for w in txt.read_text().split() if w.strip(PUNCT)]
    tj = root / "text.json"
    if tj.exists():
        data = json.loads(tj.read_text())
        words = []

        def walk(node):
            if isinstance(node, dict):
                if isinstance(node.get("words"), list):
                    for w in node["words"]:
                        t = w.get("text") or w.get("surface") if isinstance(w, dict) else w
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
    root = pathlib.Path(sys.argv[1])
    errors, warnings = [], []

    def load(name, required=True):
        p = root / name
        if not p.exists():
            if required:
                errors.append(f"missing {name}")
            return None
        return json.loads(p.read_text())

    chapter = load("chapter.json")
    glossary = load("glossary.json")
    timings = load("timings.json", required=False)
    if errors:
        print("\n".join("FAIL " + e for e in errors)); return 1

    if not chapter.get("rights_basis"):
        errors.append("chapter.json: rights_basis not recorded (gate 5)")
    if chapter.get("schema_version") != 1:
        warnings.append("chapter.json: schema_version is not 1")
    if not (root / "companion.md").exists():
        warnings.append("missing companion.md")

    text_words = words_from_text(root)
    if text_words is None:
        errors.append("missing text.txt (or text.json)")
    # Schema rule, checked mechanically: derived text.json must match the
    # canonical text.txt word for word (tools/segment.py --check).
    if (root / "text.txt").exists() and (root / "text.json").exists():
        sys.path.insert(0, str(pathlib.Path(__file__).parent))
        import segment as segment_tool
        for e in segment_tool.check(
                (root / "text.txt").read_text(),
                json.loads((root / "text.json").read_text())):
            errors.append(e)

    words = []
    if timings is None:
        if chapter.get("audio_included") is False:
            warnings.append("text-only package: no audio/timings declared; "
                            "sync gate not applicable, narration still owed")
        else:
            errors.append("missing timings.json (declare audio_included: false "
                          "for an honest text-only package)")
        words = text_words or []
    else:
        audio_name = chapter.get("audio_file") or timings.get("audio_file")
        if audio_name and not (root / audio_name).exists():
            if chapter.get("audio_included") is False:
                warnings.append(f"audio {audio_name} not committed (declared in chapter.json)")
            else:
                errors.append(f"audio file {audio_name} not in package")
        duration = timings.get("duration", 0)
        last_end = 0.0
        for para in timings.get("paragraphs", []):
            for sent in para.get("sentences", []):
                if sent["start"] < last_end - 0.001:
                    errors.append(f"sentence {sent.get('index')}: starts before previous ends")
                if sent["end"] > duration + 0.5:
                    errors.append(f"sentence {sent.get('index')}: ends after audio duration")
                last_end = max(last_end, sent["end"])
                for w in sent.get("words", []):
                    words.append(w["text"].strip(PUNCT))
                    if not (sent["start"] - 0.5 <= w["start"] <= w["end"] <= sent["end"] + 0.5):
                        errors.append(f"word {w['text']!r}: timings outside its sentence")
        if not words:
            errors.append("timings.json: no words found")
            words = text_words or []

    entries = glossary.get("words", glossary)
    if isinstance(entries, dict):
        word_set = set(words)
        for key, entry in entries.items():
            stem = key.strip(PUNCT)
            # Keys may be lemmas; inflected surfaces (সূতিকাগৃহের for সূতিকাগৃহ)
            # count as occurrences.
            if stem not in word_set and not any(w.startswith(stem) for w in word_set):
                warnings.append(f"glossary entry {key!r} does not occur in text (orphan)")
            for field in ("pronunciation", "meaning"):
                if not entry.get(field):
                    errors.append(f"glossary entry {key!r}: missing {field}")
        stems = [k.strip(PUNCT) for k in entries if k.strip(PUNCT)]
        glossed = sum(1 for w in words if any(w.startswith(st) for st in stems))
        density = glossed / max(1, len(words))
        level = str(chapter.get("learner_level", "")).lower()
        limit = DENSITY_LIMIT.get(level, 0.10)
        if density > limit:
            warnings.append(f"gloss density {density:.1%} > {limit:.0%} guardrail for "
                            f"level {level or 'unspecified'!r}: book may be too hard")

    for w in warnings:
        print("WARN " + w)
    for e in errors:
        print("FAIL " + e)
    print(f"{'FAIL' if errors else 'PASS'}: {len(words)} words, "
          f"{len(entries) if isinstance(entries, dict) else 0} glossary entries, "
          f"{len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())

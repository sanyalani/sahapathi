#!/usr/bin/env python3
"""Lint a Sahapathi chapter package against the quality gates that can be
checked mechanically (see evals/README.md). Exit 1 on any failure.

Usage: lint_package.py <chapter-package-dir>
Expects: chapter.json, timings.json, glossary.json (audio file named in
chapter.json or timings.json must exist).
"""
import json, pathlib, sys

PUNCT = "।?!,;:—\"'()"


def main():
    root = pathlib.Path(sys.argv[1])
    errors, warnings = [], []

    def load(name):
        p = root / name
        if not p.exists():
            errors.append(f"missing {name}")
            return None
        return json.loads(p.read_text())

    chapter = load("chapter.json")
    timings = load("timings.json")
    glossary = load("glossary.json")
    if errors:
        print("\n".join("FAIL " + e for e in errors)); return 1

    if not chapter.get("rights_basis"):
        errors.append("chapter.json: rights_basis not recorded (gate 5)")
    if chapter.get("schema_version") != 1:
        warnings.append("chapter.json: schema_version is not 1")

    audio_name = chapter.get("audio_file") or timings.get("audio_file")
    if audio_name and not (root / audio_name).exists():
        if chapter.get("audio_included") is False:
            warnings.append(f"audio {audio_name} not committed (declared in chapter.json)")
        else:
            errors.append(f"audio file {audio_name} not in package")

    duration = timings.get("duration", 0)
    words, last_end = [], 0.0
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
        stems = [k.strip(PUNCT) for k in entries]
        glossed = sum(1 for w in words if any(w.startswith(st) for st in stems))
        density = glossed / max(1, len(words))
        if density > 0.05:
            warnings.append(f"gloss density {density:.1%} > 5% guardrail: book may be too hard for this learner")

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

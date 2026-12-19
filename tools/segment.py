#!/usr/bin/env python3
"""Segment chapter text into paragraphs -> sentences -> words (text.json).

Deterministic, script-aware splitter so every agent segments the same text
the same way (CTO KR2; closes the EXP-000 pilot's "no segment.py" stumble).
Words are whitespace tokens and are never altered: the output matches
text.txt word for word, which this tool verifies before writing and can
re-verify later with --check. Sentence IDs are stable: p<para>-s<sentence>
(sentence index is global, matching timings.json) and words p..-s..-w...

Usage:
  segment.py --text text.txt --lang bn --out text.json
  segment.py --text text.txt --terminators '।?!' --out text.json
  segment.py --check <package-dir>   # text.json must match text.txt exactly

Language presets set sentence terminators + abbreviations that must not
split (Dr., Sr., etc.). Unknown languages fall back to a broad terminator
set; pass --terminators to be explicit. No pack yet? Record the traps you
hit in the pack draft (language-packs/README.md).
"""
import argparse, json, pathlib, re, sys

PRESETS = {
    # Bengali: danda ends sentences; '.' is mostly abbreviations/foreign
    # matter, not a terminator.
    "bn": {"terminators": "।?!", "abbreviations": set()},
    # Hindi (Idgah build, 2026-12-19): modern editions end sentences with
    # '.' as often as danda — both cross-checked sources of Premchand's
    # ईदगाह use '.'. A danda-only preset made whole paragraphs one sentence.
    "hi": {"terminators": "।?!.…",
           "abbreviations": {"डॉ", "प्रो", "पं", "कु", "श्री"}},
    # Marathi unverified against a real text; danda-only until a build
    # proves otherwise (do not copy the Hindi fix on assumption).
    "mr": {"terminators": "।?!", "abbreviations": set()},
    "es": {"terminators": ".?!…",
           "abbreviations": {"sr", "sra", "srta", "dr", "dra", "etc", "pág",
                             "págs", "núm", "ud", "uds", "cap", "vol"}},
    "en": {"terminators": ".?!…",
           "abbreviations": {"mr", "mrs", "ms", "dr", "st", "prof", "sr",
                             "jr", "vs", "etc", "e.g", "i.e", "approx",
                             "fig", "no", "vol", "pp", "cap", "gen", "sen"}},
    "fr": {"terminators": ".?!…",
           "abbreviations": {"m", "mme", "mlle", "dr", "etc", "p", "vol"}},
    "de": {"terminators": ".?!…",
           "abbreviations": {"dr", "prof", "etc", "bzw", "ca", "nr", "s"}},
}
DEFAULT = {"terminators": ".?!।…",
           "abbreviations": PRESETS["en"]["abbreviations"] |
                            PRESETS["es"]["abbreviations"]}
CLOSERS = "\"'”’»›)]}"
OPENERS = "\"'“‘«‹([{¡¿—–-"


def _is_boundary(para, i, terminators, abbreviations):
    """True if a sentence ends at para[i] (a terminator char).

    Caller guarantees para[i] is in terminators. A boundary needs the
    terminator run (+ closing quotes/brackets) to be followed by
    whitespace or paragraph end, and must not be an abbreviation,
    initial, or decimal point.
    """
    ch = para[i]
    if ch == ".":
        # Ellipsis "..." is one terminator, judged at its last dot.
        if i + 1 < len(para) and para[i + 1] == ".":
            return False
        before = para[:i].rstrip()
        last = before.split()[-1] if before.split() else ""
        stem = last.strip(OPENERS + CLOSERS).lower()
        if stem in abbreviations:
            return False
        if len(stem) == 1 and stem.isalpha():  # initial: "J. R. R. Tolkien"
            return False
        if before and before[-1].isdigit():
            nxt = para[i + 1:i + 2]
            if nxt.isdigit():  # decimal 3.5 (no space; belt and braces)
                return False
    # Consume terminator run + closers, then require space or end.
    j = i + 1
    while j < len(para) and (para[j] in terminators or para[j] in CLOSERS):
        j += 1
    if j >= len(para):
        return True
    if not para[j].isspace():
        return False
    # Ellipsis trailing into a lowercase continuation is not a boundary:
    # "esperó… y siguió" stays one sentence.
    if ch in "…" or para[max(0, i - 2):i + 1] == "...":
        rest = para[j:].lstrip()
        if rest and (rest[0].islower()):
            return False
    return True


def split_sentences(para, terminators, abbreviations):
    sents, start = [], 0
    i = 0
    while i < len(para):
        if para[i] in terminators and _is_boundary(
                para, i, terminators, abbreviations):
            j = i + 1
            while j < len(para) and (para[j] in terminators
                                     or para[j] in CLOSERS):
                j += 1
            s = para[start:j].strip()
            if s:
                sents.append(s)
            start = j
            i = j
        else:
            i += 1
    tail = para[start:].strip()
    if tail:
        # A fragment with no letters/digits (stray punctuation) belongs to
        # the previous sentence, never stands alone.
        if sents and not any(c.isalnum() for c in tail):
            sents[-1] = sents[-1] + " " + tail
        else:
            sents.append(tail)
    return sents


def split_paragraphs(text, terminators, abbreviations):
    """[(paragraph_index, sentence_text), ...] — align.py consumes this."""
    paras = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    # Single newlines inside a paragraph are line wraps, not boundaries.
    paras = [re.sub(r"\s*\n\s*", " ", p) for p in paras]
    return [(pi, s) for pi, para in enumerate(paras)
            for s in split_sentences(para, terminators, abbreviations)]


def segment(text, lang=None, terminators=None):
    preset = PRESETS.get((lang or "").lower(), DEFAULT)
    terms = terminators or preset["terminators"]
    pairs = split_paragraphs(text, terms, preset["abbreviations"])
    paragraphs = []
    for pi, s in pairs:
        while len(paragraphs) <= pi:
            idx = len(paragraphs)
            paragraphs.append({"index": idx, "id": f"p{idx}",
                               "sentences": []})
        si = sum(len(p["sentences"]) for p in paragraphs)
        words = [{"index": wi, "id": f"p{pi}-s{si}-w{wi}", "text": w}
                 for wi, w in enumerate(s.split())]
        paragraphs[pi]["sentences"].append(
            {"index": si, "id": f"p{pi}-s{si}", "text": s, "words": words})
    return {"schema_version": 1, "language": lang, "terminators": terms,
            "paragraphs": paragraphs}


def words_of(data):
    return [w["text"] for p in data["paragraphs"]
            for s in p["sentences"] for w in s["words"]]


def check(text, data):
    """Return list of divergence errors; empty means word-for-word match."""
    want, got = text.split(), words_of(data)
    if want == got:
        return []
    errs = [f"text.json diverges from text.txt: {len(got)} words vs "
            f"{len(want)}"]
    for i, (a, b) in enumerate(zip(want, got)):
        if a != b:
            errs.append(f"first divergence at word {i}: "
                        f"text.txt {a!r} vs text.json {b!r}")
            break
    return errs


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--text", help="input text.txt")
    ap.add_argument("--out", help="output text.json")
    ap.add_argument("--lang", help="language code for terminator/abbrev "
                                   "preset (bn, hi, es, en, fr, de, ...)")
    ap.add_argument("--terminators", help="override sentence terminators")
    ap.add_argument("--check", metavar="PKG",
                    help="verify PKG/text.json matches PKG/text.txt")
    args = ap.parse_args()

    if args.check:
        root = pathlib.Path(args.check)
        text = (root / "text.txt").read_text()
        data = json.loads((root / "text.json").read_text())
        errs = check(text, data)
        for e in errs:
            print(f"FAIL {e}")
        if errs:
            sys.exit(1)
        print(f"OK text.json matches text.txt ({len(text.split())} words)")
        return

    if not (args.text and args.out):
        ap.error("--text and --out are required (or use --check)")
    text = pathlib.Path(args.text).read_text()
    data = segment(text, lang=args.lang, terminators=args.terminators)
    errs = check(text, data)
    if errs:  # invariant: segmentation never alters words
        for e in errs:
            print(f"FAIL {e}", file=sys.stderr)
        sys.exit(1)
    pathlib.Path(args.out).write_text(
        json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    n_s = sum(len(p["sentences"]) for p in data["paragraphs"])
    print(f"paragraphs {len(data['paragraphs'])} sentences {n_s} "
          f"words {len(words_of(data))} -> {args.out}")


if __name__ == "__main__":
    main()

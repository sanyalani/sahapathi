#!/usr/bin/env python3
"""Tests for segment.py. Run: python3 tools/test_segment.py (exit 1 on fail).

The golden check is the strong one: segmenting the founding chapter's
text.txt must reproduce timings.json's 96 sentences exactly, so segment,
align, and the shipped package can never silently disagree.
"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import segment

ROOT = pathlib.Path(__file__).parent.parent
fails = []


def eq(name, got, want):
    if got != want:
        fails.append(f"{name}:\n  got  {got!r}\n  want {want!r}")
    else:
        print(f"ok {name}")


def sents(text, lang):
    data = segment.segment(text, lang=lang)
    return [s["text"] for p in data["paragraphs"] for s in p["sentences"]]


# Golden example: exact sentence match with shipped timings.
pkg = ROOT / "examples/parineeta-chapter-1"
text = (pkg / "text.txt").read_text()
timings = json.loads((pkg / "timings.json").read_text())
want = [s["text"] for p in timings["paragraphs"] for s in p["sentences"]]
data = segment.segment(text, lang="bn")
eq("golden bn sentences == timings.json", sents(text, "bn"), want)
eq("golden word-for-word invariant", segment.check(text, data), [])
eq("golden ids", data["paragraphs"][1]["sentences"][0]["words"][0]["id"],
   f"p1-s{len(data['paragraphs'][0]['sentences'])}-w0")

# Spanish traps from the EXP-000 pilot: inverted punctuation, abbreviations,
# decimals, ellipsis continuation, dialogue dashes.
eq("es inverted + abbrev",
   sents("El Sr. López llegó. ¿Vienes mañana? ¡Claro que sí!", "es"),
   ["El Sr. López llegó.", "¿Vienes mañana?", "¡Claro que sí!"])
eq("es decimal + ellipsis",
   sents("Costó 3.5 reales… y nadie pagó. Fin.", "es"),
   ["Costó 3.5 reales… y nadie pagó.", "Fin."])
eq("es dialogue dash stays in sentence",
   sents("—Hola —dijo Ana—. ¿Cómo estás?", "es"),
   ["—Hola —dijo Ana—.", "¿Cómo estás?"])

# English abbreviations and initials.
eq("en abbrev + initials",
   sents("Dr. J. R. R. Tolkien wrote it, e.g. in 1937. It sold well.", "en"),
   ["Dr. J. R. R. Tolkien wrote it, e.g. in 1937.", "It sold well."])
eq("en quoted terminator",
   sents('She said "go home." Then she left.', "en"),
   ['She said "go home."', "Then she left."])

# Hindi: danda and '.' both end sentences (modern editions use '.';
# Idgah build 2026-12-19). Abbreviations must not split.
eq("hi danda", sents("वह घर गया। फिर सो गया।", "hi"),
   ["वह घर गया।", "फिर सो गया।"])
eq("hi full stop", sents("ईद आयी है। गाँव में हलचल है।", "hi"),
   ["ईद आयी है।", "गाँव में हलचल है।"])
eq("hi abbrev", sents("डॉ. प्रेमचंद आये। फिर गये।", "hi"),
   ["डॉ. प्रेमचंद आये।", "फिर गये।"])

# Paragraphs, line wraps, no trailing terminator.
eq("paragraphs + wrap",
   sents("One line\nwrapped here.\n\nSecond para, no terminator", "en"),
   ["One line wrapped here.", "Second para, no terminator"])

# --check catches divergence.
bad = segment.segment("One two three.", lang="en")
eq("check catches divergence",
   bool(segment.check("One two four.", bad)), True)

if fails:
    print("\nFAIL\n" + "\n".join(fails))
    sys.exit(1)
print("\nall segment tests pass")

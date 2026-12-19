#!/usr/bin/env python3
"""Seeded-defect tests for lint_package.py (CTO KR3: lint catches 100% of
seeded defects). Run: python3 tools/test_lint_package.py (exit 1 on fail).

Each case seeds one defect into an otherwise-valid package and asserts lint
reports it as a FAIL/WARN line — never a traceback, never a silent PASS.
Valid-package cases assert the honest states still pass: full read-along,
declared text-only, audio-not-committed, sentence-initial capitals matching
lowercase glossary keys.
"""
import copy, json, pathlib, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).parent.parent
LINT = ROOT / "tools/lint_package.py"
fails = []
n_cases = 0

CHAPTER = {"schema_version": 1, "title": "T", "source": "test fixture",
           "rights_basis": "public domain", "learner_level": "beginner",
           "audio_file": "a.mp3", "audio_included": True}
GLOSSARY = {"words": {"hola": {"pronunciation": "OH-lah", "meaning": "hello"}}}
TEXT = "Hola mundo. Hola sol."
TIMINGS = {"duration": 2.0, "audio_file": "a.mp3", "paragraphs": [
    {"index": 0, "sentences": [
        {"index": 0, "start": 0.0, "end": 1.0, "words": [
            {"text": "Hola", "start": 0.0, "end": 0.5},
            {"text": "mundo.", "start": 0.5, "end": 1.0}]},
        {"index": 1, "start": 1.0, "end": 2.0, "words": [
            {"text": "Hola", "start": 1.0, "end": 1.5},
            {"text": "sol.", "start": 1.5, "end": 2.0}]}]}]}


def run(pkg):
    """pkg: dict filename -> str content (or None to omit). Returns (rc, out)."""
    with tempfile.TemporaryDirectory() as d:
        for name, content in pkg.items():
            if content is not None:
                pathlib.Path(d, name).write_text(content)
        r = subprocess.run([sys.executable, str(LINT), d],
                           capture_output=True, text=True)
        return r.returncode, r.stdout + r.stderr


def base():
    return {"chapter.json": json.dumps(CHAPTER),
            "glossary.json": json.dumps(GLOSSARY),
            "text.txt": TEXT,
            "timings.json": json.dumps(TIMINGS),
            "companion.md": "who is who",
            "a.mp3": "not really audio"}


def case(name, pkg, want_rc, want_substr=None, forbid_substr=None):
    global n_cases
    n_cases += 1
    rc, out = run(pkg)
    problems = []
    if rc != want_rc:
        problems.append(f"exit {rc} != {want_rc}")
    if "Traceback" in out:
        problems.append("traceback instead of a FAIL line")
    if want_substr and want_substr not in out:
        problems.append(f"missing {want_substr!r}")
    if forbid_substr and forbid_substr in out:
        problems.append(f"unexpected {forbid_substr!r}")
    if problems:
        fails.append(f"{name}: {'; '.join(problems)}\n  output: {out.strip()!r}")
    else:
        print(f"ok {name}")


def mutated(name, fn, want_rc, want_substr=None, forbid_substr=None):
    pkg = base()
    fn(pkg)
    case(name, pkg, want_rc, want_substr, forbid_substr)


def edit_json(pkg, name, fn):
    data = json.loads(pkg[name])
    fn(data)
    pkg[name] = json.dumps(data)


# --- Honest states pass -------------------------------------------------
case("valid full package passes", base(), 0, "PASS", "orphan")
mutated("declared text-only passes with warning",
        lambda p: (edit_json(p, "chapter.json", lambda c: c.update(
            audio_included=False, audio_note="voice owed")),
            p.update({"timings.json": None, "a.mp3": None})),
        0, "text-only package")
mutated("audio not committed but declared passes with warning",
        lambda p: (edit_json(p, "chapter.json",
                             lambda c: c.update(audio_included=False)),
                   p.update({"a.mp3": None})),
        0, "not committed")
# Golden example must keep passing (1 declared warning).
r = subprocess.run([sys.executable, str(LINT),
                    str(ROOT / "examples/parineeta-chapter-1")],
                   capture_output=True, text=True)
n_cases += 1
if r.returncode == 0 and "PASS: 1092 words" in r.stdout:
    print("ok golden example passes")
else:
    fails.append(f"golden example: rc={r.returncode} out={r.stdout!r}")

# --- Rights / schema / structure ----------------------------------------
mutated("missing rights_basis fails",
        lambda p: edit_json(p, "chapter.json", lambda c: c.pop("rights_basis")),
        1, "rights_basis not recorded")
mutated("whitespace rights_basis fails",
        lambda p: edit_json(p, "chapter.json",
                            lambda c: c.update(rights_basis="  ")),
        1, "rights_basis not recorded")
mutated("missing source fails",
        lambda p: edit_json(p, "chapter.json", lambda c: c.pop("source")),
        1, "source not recorded")
mutated("schema_version 2 fails",
        lambda p: edit_json(p, "chapter.json",
                            lambda c: c.update(schema_version=2)),
        1, "schema_version is not 1")
mutated("malformed chapter.json fails without traceback",
        lambda p: p.update({"chapter.json": "{nope"}), 1, "not valid JSON")
mutated("chapter.json list fails without traceback",
        lambda p: p.update({"chapter.json": "[]"}), 1, "must be a JSON object")
mutated("missing glossary.json fails",
        lambda p: p.update({"glossary.json": None}), 1, "missing glossary.json")
mutated("missing text fails",
        lambda p: p.update({"text.txt": None}), 1, "missing text.txt")
mutated("empty text fails",
        lambda p: p.update({"text.txt": "  \n"}), 1, "text is empty")
mutated("missing companion warns",
        lambda p: p.update({"companion.md": None}), 0, "missing companion.md")
mutated("unknown learner_level warns",
        lambda p: edit_json(p, "chapter.json",
                            lambda c: c.update(learner_level="fluent-ish")),
        0, "not a known level")
mutated("text.json diverging from text.txt fails",
        lambda p: p.update({"text.json": json.dumps({"paragraphs": [
            {"sentences": [{"words": [{"text": w} for w in
                                      "Hola mundo. Hola luna.".split()]}]}]})}),
        1, "text.json diverges")
mutated("malformed text.json fails without traceback",
        lambda p: p.update({"text.json": "{bad"}), 1, "text.json")

# --- Glossary ------------------------------------------------------------
mutated("glossary list shape fails without traceback",
        lambda p: p.update({"glossary.json": "[]"}), 1, "must be a JSON object")
mutated("glossary words not an object fails",
        lambda p: p.update({"glossary.json": json.dumps({"words": []})}),
        1, "words must be an object")
mutated("glossary entry not an object fails",
        lambda p: edit_json(p, "glossary.json",
                            lambda g: g.update(words={"hola": "hello"})),
        1, "entry must be an object")
mutated("glossary entry missing meaning fails",
        lambda p: edit_json(p, "glossary.json",
                            lambda g: g["words"]["hola"].pop("meaning")),
        1, "missing meaning")
mutated("glossary entry empty pronunciation fails",
        lambda p: edit_json(p, "glossary.json", lambda g:
                            g["words"]["hola"].update(pronunciation=" ")),
        1, "missing pronunciation")
mutated("orphan glossary entry warns",
        lambda p: edit_json(p, "glossary.json", lambda g: g["words"].update(
            {"adios": {"pronunciation": "ah-DYOHS", "meaning": "goodbye"}})),
        0, "orphan")
mutated("punctuated duplicate glossary key fails",
        lambda p: edit_json(p, "glossary.json", lambda g: g["words"].update(
            {"hola.": {"pronunciation": "OH-lah", "meaning": "hello"}})),
        1, "duplicates")
mutated("empty glossary warns",
        lambda p: p.update({"glossary.json": json.dumps({"words": {}})}),
        0, "glossary has no entries")
mutated("gloss density over beginner guardrail warns",
        lambda p: edit_json(p, "glossary.json", lambda g: g["words"].update(
            {"mundo": {"pronunciation": "MOON-doh", "meaning": "world"},
             "sol": {"pronunciation": "sohl", "meaning": "sun"}})),
        0, "gloss density")

# --- Audio / timings ------------------------------------------------------
mutated("missing timings undeclared fails",
        lambda p: p.update({"timings.json": None}), 1, "missing timings.json")
mutated("text-only without audio_note warns",
        lambda p: (edit_json(p, "chapter.json",
                             lambda c: c.update(audio_included=False)),
                   p.update({"timings.json": None, "a.mp3": None})),
        0, "audio_note should state")
mutated("timings without declared audio_file fails",
        lambda p: (edit_json(p, "chapter.json", lambda c: c.pop("audio_file")),
                   edit_json(p, "timings.json", lambda t: t.pop("audio_file"))),
        1, "no audio_file declared")
mutated("declared audio file absent fails",
        lambda p: p.update({"a.mp3": None}), 1, "not in package")
mutated("malformed timings.json fails without traceback",
        lambda p: p.update({"timings.json": "{"}), 1, "not valid JSON")
mutated("missing duration fails",
        lambda p: edit_json(p, "timings.json", lambda t: t.pop("duration")),
        1, "duration missing")
mutated("paragraphs not a list fails",
        lambda p: edit_json(p, "timings.json",
                            lambda t: t.update(paragraphs={})),
        1, "paragraphs must be a list")
mutated("sentence missing start fails without traceback",
        lambda p: edit_json(p, "timings.json", lambda t:
                            t["paragraphs"][0]["sentences"][0].pop("start")),
        1, "start/end missing")
mutated("sentence ends before it starts fails",
        lambda p: edit_json(p, "timings.json", lambda t:
                            t["paragraphs"][0]["sentences"][0].update(end=-0.5)),
        1, "ends (-0.5) before it starts")
mutated("sentence starts before 0 fails",
        lambda p: edit_json(p, "timings.json", lambda t:
                            t["paragraphs"][0]["sentences"][0].update(
                                start=-1.0, end=0.5)),
        1, "starts before 0")
mutated("overlapping sentences fail",
        lambda p: edit_json(p, "timings.json", lambda t:
                            t["paragraphs"][0]["sentences"][1].update(start=0.5)),
        1, "starts before previous ends")
mutated("sentence ends after duration fails",
        lambda p: edit_json(p, "timings.json", lambda t:
                            t["paragraphs"][0]["sentences"][1].update(end=9.0)),
        1, "ends after audio duration")
mutated("word timings outside sentence fail",
        lambda p: edit_json(p, "timings.json", lambda t:
                            t["paragraphs"][0]["sentences"][0]["words"][0]
                            .update(start=1.6, end=1.9)),
        1, "outside its sentence")
mutated("word ends before it starts fails",
        lambda p: edit_json(p, "timings.json", lambda t:
                            t["paragraphs"][0]["sentences"][0]["words"][0]
                            .update(start=0.4, end=0.1)),
        1, "ends before it starts")
mutated("non-monotonic word timings fail",
        lambda p: edit_json(p, "timings.json", lambda t: (
            t["paragraphs"][0]["sentences"][0]["words"][0]
            .update(start=0.5, end=0.9),
            t["paragraphs"][0]["sentences"][0]["words"][1]
            .update(start=0.1, end=0.4))),
        1, "starts before previous word ends")
mutated("word without text fails",
        lambda p: edit_json(p, "timings.json", lambda t:
                            t["paragraphs"][0]["sentences"][0]["words"][0]
                            .pop("text")),
        1, "word without text")
mutated("sentence without word timings fails",
        lambda p: edit_json(p, "timings.json", lambda t:
                            t["paragraphs"][0]["sentences"][1].update(words=[])),
        1, "every word timed")
mutated("timings for a different text fail",
        lambda p: edit_json(p, "timings.json", lambda t:
                            t["paragraphs"][0]["sentences"][1]["words"][1]
                            .update(text="luna.")),
        1, "timings.json words diverge from text")
mutated("timings missing a word fail",
        lambda p: edit_json(p, "timings.json", lambda t:
                            t["paragraphs"][0]["sentences"].pop()),
        1, "timings.json words diverge from text")
mutated("NaN timing fails",
        lambda p: p.update({"timings.json": json.dumps(TIMINGS).replace(
            '"duration": 2.0', '"duration": NaN')}),
        1, "duration missing")

print(f"\n{n_cases} cases, {len(fails)} failures")
if fails:
    print("\nFAIL\n" + "\n".join(fails))
    sys.exit(1)
print("all lint seeded-defect tests pass (100% caught)")

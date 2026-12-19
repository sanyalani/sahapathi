#!/usr/bin/env python3
"""Tests for align.py. Run: python3 tools/test_align.py (exit 1 on fail).

align.py was the last untested tool, and CTO KR3 (sync drift <=300ms on
golden packages) had no number behind it. These tests synthesize narration
with *known* sentence boundaries (sine bursts = speech, gaps = pauses),
run the real align.py end to end (ffmpeg silencedetect -> DP assignment ->
word distribution), and measure boundary drift against ground truth.

Synthetic audio is cleaner than real TTS: no breaths, no intra-word dips.
So drift here is a floor, not a field measurement — but a regression that
mis-assigns segments to sentences shows up as seconds of drift, and that
is the failure this suite exists to catch. Word timings inside a sentence
are estimated by design; only sentence boundaries are anchored, so only
sentence boundaries are scored.
"""
import json, math, pathlib, struct, subprocess, sys, tempfile, wave
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import align as align_tool

ROOT = pathlib.Path(__file__).parent.parent
RATE = 16000
fails = []
drifts = []


def check(name, cond, detail=""):
    if cond:
        print(f"ok {name}")
    else:
        fails.append(f"{name} {detail}".strip())
        print(f"FAIL {name} {detail}")


def synth_wav(path, timeline):
    """timeline: [(kind, seconds)] kind in {'speech','silence'}.
    Returns ground-truth speech spans [(start, end)]."""
    frames, spans, t = [], [], 0.0
    for kind, dur in timeline:
        n = int(dur * RATE)
        if kind == "speech":
            spans.append((t, t + dur))
            frames.append(b"".join(
                struct.pack("<h", int(12000 * math.sin(2 * math.pi * 220 * i / RATE)))
                for i in range(n)))
        else:
            frames.append(b"\x00\x00" * n)
        t += dur
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(b"".join(frames))
    return spans


def run_align(tmp, text, timeline, lang="en"):
    """Write text+audio, run align.py CLI, return (timings, speech spans)."""
    txt, wav, out = tmp / "chapter.txt", tmp / "chapter.wav", tmp / "timings.json"
    txt.write_text(text)
    spans = synth_wav(wav, timeline)
    r = subprocess.run(
        [sys.executable, str(ROOT / "tools/align.py"), "--text", str(txt),
         "--audio", str(wav), "--out", str(out), "--lang", lang],
        capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"align.py failed: {r.stderr.strip()}")
    return json.loads(out.read_text()), spans


def sentences_of(timings):
    return [s for p in timings["paragraphs"] for s in p["sentences"]]


def score(name, timings, truth):
    """truth: [(start, end)] per sentence. Record + assert drift <=300ms."""
    got = sentences_of(timings)
    check(f"{name}: sentence count", len(got) == len(truth),
          f"got {len(got)} want {len(truth)}")
    worst = 0.0
    for s, (ts, te) in zip(got, truth):
        worst = max(worst, abs(s["start"] - ts), abs(s["end"] - te))
    drifts.append((name, worst))
    check(f"{name}: boundary drift <=300ms", worst <= 0.300,
          f"worst {worst * 1000:.0f}ms")
    # Word timings: word-for-word, monotonic, inside sentence bounds.
    for s in got:
        ws = s["words"]
        check(f"{name}: words verbatim", [w["text"] for w in ws] == s["text"].split())
        check(f"{name}: words monotonic in-bounds",
              all(ws[i]["start"] <= ws[i]["end"] <= ws[i + 1]["start"] + 0.051
                  for i in range(len(ws) - 1))
              and ws[0]["start"] >= s["start"] - 0.001
              and ws[-1]["end"] <= s["end"] + 0.051)


with tempfile.TemporaryDirectory() as td:
    tmp = pathlib.Path(td)

    # 1. Clean narration: one speech segment per sentence, 0.7s pauses,
    #    longer paragraph pause. Durations ~ proportional to length.
    text = ("The morning was bright and clear. "
            "Hamid ran down the village road.\n\n"
            "His grandmother watched from the door. "
            "She held three small coins in her hand.")
    tl = [("speech", 2.2), ("silence", 0.7), ("speech", 2.0), ("silence", 1.1),
          ("speech", 2.3), ("silence", 0.7), ("speech", 2.4), ("silence", 0.4)]
    timings, spans = run_align(tmp, text, tl)
    score("clean", timings, [spans[0], spans[1], spans[2], spans[3]])

    # 2. Intra-sentence pauses: sentences break into 2-3 segments with
    #    short (0.3s) pauses; sentence pauses are 0.9s. DP must group.
    text = ("When the rain finally stopped, the children came out. "
            "They counted their coins again and again.\n\n"
            "Nobody noticed the small boy at the back.")
    tl = [("speech", 1.4), ("silence", 0.3), ("speech", 1.6), ("silence", 0.9),
          ("speech", 1.2), ("silence", 0.3), ("speech", 1.3), ("silence", 1.2),
          ("speech", 2.6), ("silence", 0.4)]
    timings, spans = run_align(tmp, text, tl)
    score("intra-sentence pauses", timings,
          [(spans[0][0], spans[1][1]), (spans[2][0], spans[3][1]), spans[4]])

    # 3. Uneven pace + leading/trailing silence: middle sentence spoken
    #    ~1.7x slower than its length predicts.
    text = ("She opened the letter slowly. "
            "Every word in it seemed to weigh more than the last one had. "
            "Then she smiled.")
    tl = [("silence", 0.8), ("speech", 1.8), ("silence", 0.7),
          ("speech", 6.5), ("silence", 0.7), ("speech", 1.1), ("silence", 0.8)]
    timings, spans = run_align(tmp, text, tl)
    score("uneven pace", timings, spans)

    # 4. Short/long mix: a two-word sentence between long ones (the DP
    #    cost function must not swallow it into a neighbour).
    text = ("The whole village had gathered in the square before the sun "
            "had fully risen over the fields. He waited. "
            "Then the procession began to move toward the river, slowly, "
            "with drums and banners and a great deal of dust.")
    tl = [("speech", 5.5), ("silence", 0.8), ("speech", 0.9), ("silence", 0.8),
          ("speech", 6.0), ("silence", 0.4)]
    timings, spans = run_align(tmp, text, tl)
    score("short between long", timings, spans)

    # 5. Long sentence, many breath pauses: 10 speech segments for one
    #    sentence. The DP once capped a sentence at 8 segments and
    #    silently handed the overflow to the next sentence (seconds of
    #    drift, no warning) — found 2026-12-19, this case guards it.
    text = ("She remembered the house, the yard, the mango tree, the "
            "well, the narrow lane, the pond, the temple steps, the "
            "market noise, the evening lamps, and her mother's voice "
            "calling her home. Then she slept.")
    tl = []
    for _ in range(10):
        tl += [("speech", 1.1), ("silence", 0.3)]
    tl[-1] = ("silence", 0.9)
    tl += [("speech", 1.0), ("silence", 0.4)]
    timings, spans = run_align(tmp, text, tl)
    score("many-segment sentence", timings,
          [(spans[0][0], spans[9][1]), spans[10]])

# Unit level: fewer speech segments than sentences must fail loudly,
# never fabricate timings.
try:
    align_tool.assign_sentences([(0, "One."), (0, "Two.")],
                                [[0.0, 1.0, 0.5]])
    check("too few segments fails", False, "no SystemExit")
except SystemExit:
    check("too few segments fails", True)

check("map_time skips silence",
      abs(align_tool.map_time([[0.0, 1.0, 0.5], [1.5, 2.5, 0.0]], 0.75) - 2.0) < 1e-9)

print("\ndrift summary (worst sentence-boundary error):")
for name, worst in drifts:
    print(f"  {name}: {worst * 1000:.0f}ms")

if fails:
    print("\nFAIL\n" + "\n".join(fails))
    sys.exit(1)
print("\nall align tests pass")

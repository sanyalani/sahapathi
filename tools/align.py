#!/usr/bin/env python3
"""Align narration audio to chapter text: sentence-anchored word timings.

Method (from the founding Parineeta build):
 1. Detect speech/silence segments with ffmpeg silencedetect.
 2. Assign segments to sentences by dynamic programming: expected duration
    from character weight, rewarded for ending at natural pauses.
 3. Distribute word timings inside each sentence by word weight, skipping
    silence. Word timings are therefore estimated; sentence boundaries are
    anchored to real pauses. Label them as such (see evals/).

Usage:
  align.py --text chapter.txt --audio chapter.mp3 --out timings.json
           [--terminators '।?!'] [--noise -35] [--min-silence 0.25]
Requires ffmpeg/ffprobe on PATH.
"""
import argparse, json, math, pathlib, re, subprocess, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import segment as segment_tool


def probe_duration(audio: pathlib.Path) -> float:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(audio)],
        capture_output=True, text=True, check=True).stdout.strip()
    return float(out)


def speech_segments(audio: pathlib.Path, duration: float, noise: float,
                    min_silence: float):
    err = subprocess.run(
        ["ffmpeg", "-i", str(audio), "-af",
         f"silencedetect=noise={noise}dB:d={min_silence}", "-f", "null", "-"],
        capture_output=True, text=True).stderr
    silences = [(float(a), float(b), float(c)) for a, b, c in re.findall(
        r"silence_start: ([\d.]+).*?silence_end: ([\d.]+) \| silence_duration: ([\d.]+)",
        err, re.S)]
    segs, prev = [], 0.0
    for start, end, dur in silences:
        if start > prev:
            segs.append([prev, start, dur])
        prev = end
    if prev < duration:
        segs.append([prev, duration, 0.0])
    return segs


def weight(s: str) -> int:
    return sum(1 for c in s if c.isalnum())


def assign_sentences(sents, segs):
    """DP: sentence i gets a contiguous run of speech segments."""
    k = sum(e - s for s, e, _ in segs) / max(1, sum(weight(s) for _, s in sents))
    n, m, INF = len(sents), len(segs), 1e18
    dp = [[INF] * (m + 1) for _ in range(n + 1)]
    back = [[None] * (m + 1) for _ in range(n + 1)]
    dp[0][0] = 0
    pref = [0.0]
    for s, e, _ in segs:
        pref.append(pref[-1] + e - s)
    for i in range(n):
        exp = weight(sents[i][1]) * k
        para_end = (i == n - 1 or sents[i + 1][0] != sents[i][0])
        for j in range(m):
            if dp[i][j] >= INF:
                continue
            # No fixed segment cap: a long sentence narrated with many
            # breath pauses legitimately spans 10+ segments, and a hard
            # cap silently hands the overflow to the next sentence
            # (3.4s drift in tools/test_align.py, 2026-12-19). Prune by
            # duration instead: stop extending once this sentence's
            # speech is far beyond any plausible pace for its length.
            for t in range(j + 1, m + 1):
                if m - t < n - i - 1:
                    break
                speech = pref[t] - pref[j]
                if t > j + 1 and speech > 5 * exp + 3.0:
                    break
                cost = (math.log((speech + 0.2) / (exp + 0.2)) ** 2) * max(1.0, exp)
                pause = segs[t - 1][2]
                cost -= (2.2 if para_end else 1.2) * min(pause, 0.9)
                if para_end and pause < 0.45:
                    cost += 1.5
                if dp[i][j] + cost < dp[i + 1][t]:
                    dp[i + 1][t] = dp[i][j] + cost
                    back[i + 1][t] = j
    if back[n][m] is None:
        raise SystemExit("alignment failed: not enough speech segments for sentences")
    bounds, t = [], m
    for i in range(n, 0, -1):
        j = back[i][t]
        bounds.append((j, t))
        t = j
    return list(reversed(bounds))


def map_time(seg_list, frac):
    total = sum(e - s for s, e, _ in seg_list)
    target = frac * total
    for s, e, _ in seg_list:
        if target <= e - s:
            return s + target
        target -= e - s
    return seg_list[-1][1]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--text", required=True)
    ap.add_argument("--audio", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--lang", help="language preset for segmentation "
                                   "(see segment.py); default bn-style ।?!")
    ap.add_argument("--terminators",
                    help="override sentence-ending characters")
    ap.add_argument("--noise", type=float, default=-35)
    ap.add_argument("--min-silence", type=float, default=0.25)
    args = ap.parse_args()

    text = pathlib.Path(args.text).read_text()
    # Same splitter as segment.py, so timings sentences always match
    # text.json sentences for the same text/language.
    preset = segment_tool.PRESETS.get((args.lang or "bn").lower(),
                                      segment_tool.DEFAULT)
    sents = segment_tool.split_paragraphs(
        text, args.terminators or preset["terminators"],
        preset["abbreviations"])
    paras = [p.strip() for p in text.split("\n\n") if p.strip()]

    audio = pathlib.Path(args.audio)
    duration = probe_duration(audio)
    segs = speech_segments(audio, duration, args.noise, args.min_silence)
    bounds = assign_sentences(sents, segs)

    paragraphs = [{"index": pi, "sentences": []} for pi in range(len(paras))]
    for idx, ((pi, s), (j, t)) in enumerate(zip(sents, bounds)):
        seg_list = segs[j:t]
        words = s.split()
        weights = []
        for w in words:
            wt = weight(w) + 0.7
            if w.endswith((",", ";", ":")):
                wt += 1.6
            if "—" in w:
                wt += 1.2
            weights.append(wt)
        total, cum, word_objs = sum(weights), 0.0, []
        for w, wt in zip(words, weights):
            start = map_time(seg_list, cum / total)
            cum += wt
            end = map_time(seg_list, cum / total)
            word_objs.append({"text": w, "start": round(start, 3),
                              "end": round(max(end, start + 0.05), 3)})
        paragraphs[pi]["sentences"].append({
            "index": idx, "text": s,
            "start": round(seg_list[0][0], 3),
            "end": round(seg_list[-1][1], 3),
            "words": word_objs})

    data = {"schema_version": 1, "duration": round(duration, 3),
            "audio_file": audio.name,
            "word_timings": "estimated (sentence-anchored)",
            "paragraphs": paragraphs}
    pathlib.Path(args.out).write_text(json.dumps(data, ensure_ascii=False, indent=1))
    n_words = sum(len(s["words"]) for p in paragraphs for s in p["sentences"])
    print(f"sentences {len(sents)} words {n_words} duration {duration:.1f}s -> {args.out}")


if __name__ == "__main__":
    main()

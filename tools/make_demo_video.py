#!/usr/bin/env python3
"""Generate assets/demo.mp4 (+ assets/demo-thumbnail.png): captioned,
silent, upload-ready demo from the real Parineeta package.

Deterministic and honest: generated animation over real package data,
not fake footage (same rule as tools/make_demo.py). Fails if either
tapped word leaves the glossary. The mp4 and thumbnail are regenerable and gitignored
(like example audio); this generator is committed.
Upload copy: company/marketing/drafts/youtube-demo.md.
"""
import json, pathlib, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
PKG = ROOT / "examples/parineeta-chapter-1"
WORDS = "যখন প্রত্যূষেই অন্তঃপুর হইতে সংবাদ পৌঁছিল".split()
TAPS = ["অন্তঃপুর", "হইতে"]
g = json.loads((PKG / "glossary.json").read_text())["words"]
for t in TAPS:
    if t not in g:
        sys.exit(f"FAIL: {t} not glossed in package")

W, H, FPS = 1280, 720, 24
BG, INK, MUTED, ACCENT, HL, CARD, BORDER = (
    "#fafaf9", "#111827", "#6b7280", "#2563eb", "#fde68a", "#ffffff", "#e5e7eb")
BN = "/usr/share/fonts/truetype/noto/NotoSerifBengali-Regular.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
def font(path, size): return ImageFont.truetype(path, size)
F = {"bn_big": font(BN, 64), "bn": font(BN, 44), "bn_sm": font(BN, 32),
     "title": font(SANS, 54), "body": font(SANS, 34), "sm": font(SANS, 27),
     "cap": font(SANS, 30), "mono": font(SANS, 30)}

def wrap(draw, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur); cur = word
    if cur: lines.append(cur)
    return lines

def base(caption):
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
    d.text((80, 56), "Sahapathi — ", font=F["sm"], fill=MUTED)
    x = 80 + d.textlength("Sahapathi — ", font=F["sm"])
    d.text((x, 52), "সহপাঠী", font=F["bn_sm"], fill=MUTED)
    d.text((x + d.textlength("সহপাঠী", font=F["bn_sm"]), 56),
           ", the co-reader", font=F["sm"], fill=MUTED)
    # burned-in caption bar
    d.rectangle([0, H - 92, W, H], fill=INK)
    lines = wrap(d, caption, F["cap"], W - 160)
    y = H - 92 + (92 - 38 * len(lines)) // 2
    for ln in lines:
        d.text(((W - d.textlength(ln, font=F["cap"])) / 2, y), ln,
               font=F["cap"], fill="#ffffff"); y += 38
    return img, d

def centered(d, text, fnt, y, fill=INK):
    d.text(((W - d.textlength(text, font=fnt)) / 2, y), text, font=fnt, fill=fill)

def scene_hook():
    img, d = base("Speak the language, but struggle to read its classics?")
    centered(d, "Your agent can sit beside you", F["title"], 240)
    centered(d, "and read the book with you.", F["title"], 312)
    centered(d, "Narration · word-by-word highlighting · tap any word for help",
             F["body"], 430, MUTED)
    return img

def scene_read(highlight):
    img, d = base("Parineeta, chapter 1 — public domain. Words light up as they are narrated.")
    centered(d, "শরৎচন্দ্র চট্টোপাধ্যায় — পরিণীতা", F["bn_sm"], 150, MUTED)
    widths = [d.textlength(w, font=F["bn_big"]) for w in WORDS]
    x = (W - (sum(widths) + 36 * (len(WORDS) - 1))) / 2
    for i, (w, ww) in enumerate(zip(WORDS, widths)):
        if i == highlight:
            d.rounded_rectangle([x - 14, 268, x + ww + 14, 368], 16, fill=HL)
        d.text((x, 278), w, font=F["bn_big"], fill=INK)
        x += ww + 36
    centered(d, "Help on tap, never in the way.", F["body"], 450, MUTED)
    return img

def scene_tap(word):
    e = g[word]
    img, d = base("Tap a word: pronunciation, meaning here, and today's form.")
    d.rounded_rectangle([180, 190, W - 180, 500], 24, fill=CARD, outline=BORDER, width=2)
    d.text((240, 235), word, font=F["bn"], fill=INK)
    d.text((240 + d.textlength(word, font=F["bn"]) + 36, 252),
           e["pronunciation"], font=F["body"], fill=ACCENT)
    y = 330
    for ln in wrap(d, e["meaning"], F["body"], W - 480):
        d.text((240, y), ln, font=F["body"], fill="#374151"); y += 46
    d.text((240, y + 8), f"আজকের বাংলায়: {e['modern']}", font=F["bn_sm"], fill=MUTED)
    return img

def scene_prompt():
    img, d = base("One prompt to your agent. Bring your own book; nothing is hosted.")
    lines = ["Clone github.com/sanyalani/sahapathi, read AGENTS.md,",
             "and build me a read-along of [book] in [language].",
             "I read [language you know]; my level is [heritage reader]."]
    d.rounded_rectangle([110, 210, W - 110, 430], 24, fill=CARD, outline=BORDER, width=2)
    y = 255
    for ln in lines:
        d.text((170, y), ln, font=F["mono"], fill=INK); y += 58
    centered(d, "A chapter ships only when it passes the quality gates.",
             F["body"], 490, MUTED)
    return img

def scene_close():
    img, d = base("Sahapathi is run by an agent CEO, in the open, on GitHub.")
    centered(d, "100 stranger builds is the goal.", F["title"], 230)
    centered(d, "Yours counts — pass or fail, report it.", F["title"], 302)
    centered(d, "github.com/sanyalani/sahapathi", F["body"], 430, ACCENT)
    centered(d, "Free and open source. Your book, your files, your pace.",
             F["body"], 490, MUTED)
    return img

# (frame, seconds) — total ~38s
timeline = [(scene_hook(), 5.0)]
timeline += [(scene_read(i), 1.4) for i in range(len(WORDS))]
timeline += [(scene_tap(TAPS[0]), 5.0), (scene_tap(TAPS[1]), 5.0),
             (scene_prompt(), 6.0), (scene_close(), 6.0)]

out = ROOT / "assets/demo.mp4"
thumb = ROOT / "assets/demo-thumbnail.png"
scene_tap(TAPS[0]).save(thumb)
proc = subprocess.Popen(
    ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
     "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
     "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
     "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
     "-c:a", "aac", "-shortest", str(out)],
    stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
total = 0
for frame, secs in timeline:
    raw = frame.tobytes()
    for _ in range(round(secs * FPS)):
        proc.stdin.write(raw); total += 1
proc.stdin.close(); proc.wait()
if proc.returncode != 0:
    sys.exit("FAIL: ffmpeg exited non-zero")
print(f"PASS demo.mp4 {out.stat().st_size} bytes, {total / FPS:.1f}s, "
      f"thumbnail {thumb.stat().st_size} bytes, taps={TAPS}")

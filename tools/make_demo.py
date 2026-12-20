#!/usr/bin/env python3
"""Generate assets/demo.svg: animated tap-a-word demo from a real package.
Deterministic; fails if the tapped word has no gloss in the package.
GitHub renders animated SVG in READMEs, so this is the first-screen demo
until a recorded video exists (script: company/marketing/demo-script.md)."""
import json, pathlib, html, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
PKG = ROOT / "examples/parineeta-chapter-1"
WORDS = "যখন প্রত্যূষেই অন্তঃপুর হইতে সংবাদ পৌঁছিল".split()
TAP = "অন্তঃপুর"
g = json.loads((PKG/"glossary.json").read_text())["words"]
if TAP not in g: sys.exit(f"FAIL: {TAP} not glossed in package")
e = g[TAP]
# slot widths ~ glyph count; Bengali conjuncts render narrower than len()
slots, x = [], 70
for w in WORDS:
    width = max(58, len(w)*17); slots.append((w, x, width)); x += width + 14
total = 12.0; step = 0.9
css, body = [], []
for i,(w,wx,ww) in enumerate(slots):
    a, b = i*step/total*100, (i*step+step)/total*100
    css.append(f".h{i}{{animation:h{i} {total}s infinite}}"
               f"@keyframes h{i}{{0%,{a:.1f}%{{opacity:0}}{a+1:.1f}%,{b:.1f}%{{opacity:1}}{b+1:.1f}%,100%{{opacity:0}}}}")
    body.append(f'<rect class="h{i}" x="{wx-6}" y="128" width="{ww+12}" height="52" rx="10" fill="#fde68a"/>')
    body.append(f'<text x="{wx+ww/2}" y="166" text-anchor="middle" font-size="30" fill="#111827">{html.escape(w)}</text>')
tap_x = [s for s in slots if s[0]==TAP][0]
card_at = len(WORDS)*step
css.append(f".card{{animation:card {total}s infinite}}@keyframes card{{0%,{card_at/total*100:.0f}%{{opacity:0;transform:translateY(8px)}}{card_at/total*100+4:.0f}%,92%{{opacity:1;transform:none}}100%{{opacity:0}}}}")
css.append(f".tap{{animation:tap {total}s infinite}}@keyframes tap{{0%,{card_at/total*100-2:.0f}%{{opacity:0}}{card_at/total*100:.0f}%,92%{{opacity:1}}100%{{opacity:0}}}}")
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="430" viewBox="0 0 900 430" role="img" aria-label="Sahapathi demo: narration highlights each Bengali word; tapping a word shows pronunciation, meaning, and modern form">
<style>text{{font-family:Georgia,'Noto Serif Bengali',serif}} .sans{{font-family:system-ui,sans-serif}} {''.join(css)}</style>
<rect width="900" height="430" fill="#fafaf9"/>
<text x="70" y="62" font-size="26" font-weight="bold" fill="#111827">Sahapathi — সহপাঠী, the co-reader</text>
<text class="sans" x="70" y="94" font-size="16" fill="#6b7280">Your agent narrates a book you own, lighting each word. Tap any word for help.</text>
{''.join(body)}
<circle class="tap" cx="{tap_x[1]+tap_x[2]/2}" cy="196" r="13" fill="none" stroke="#2563eb" stroke-width="3"/>
<g class="card">
<rect x="70" y="224" width="760" height="118" rx="14" fill="#ffffff" stroke="#e5e7eb"/>
<text x="96" y="266" font-size="30" fill="#111827">{TAP}</text>
<text class="sans" x="250" y="266" font-size="17" fill="#2563eb">{html.escape(e['pronunciation'])}</text>
<text class="sans" x="96" y="298" font-size="17" fill="#374151">{html.escape(e['meaning'])}</text>
<text x="96" y="328" font-size="17" fill="#6b7280">আজকের বাংলায়: {html.escape(e['modern'])}</text>
</g>
<text class="sans" x="70" y="392" font-size="15" fill="#6b7280">Real package: Parineeta ch.1 (public domain) · bring your own book · help on tap, never in the way</text>
</svg>'''
out = ROOT/"assets/demo.svg"; out.parent.mkdir(exist_ok=True); out.write_text(svg)
print(f"PASS demo.svg {len(svg)} bytes, {len(WORDS)} words, tap={TAP}")

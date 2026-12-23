#!/usr/bin/env python3
"""The illustrations of The Portrait: art/*.svg (1600x900) and the two covers (3000x3000). Flat colour figures, shadow and glow for the uncanny; nothing gory.
Run in this folder: it writes art/*.svg (render.py makes the PNGs)."""
import os, sys
import artlib
from artlib import *
import art_scenes1 as A1
try:
    import art_scenes2 as A2
except ImportError:
    A2 = None
try:
    import art_scenes3 as A3
except ImportError:
    A3 = None
from art_common import *


def cover(lang="en"):
    S = 3000
    b = f'<rect width="{S}" height="{S}" fill="#0a0610"/>' + vgrad(0, 0, S, 3000, "#0e0812", "#2a1018", "#0a0610")
    r = R(77)
    b += "".join(circ(r.uniform(0, S), r.uniform(0, 2400), r.uniform(1.5, 4), "#f4e8d8", op(f"{r.uniform(.15, .6):.2f}")) for _ in range(70))
    b += glow(1500, 1500, 1500, "#ffcf5a", .22) + glow(1500, 1500, 900, "#ff8a2a", .14)
    b += g(portrait_old(0, 0, 860, 1130, True, True), 1070, 830, 1.0)
    b += g(path("M-300 0 C-300 -260 -180 -420 0 -430 C180 -420 300 -260 300 0 Z", "#05030a"), 1500, 3000, 3.0, 1) if False else ""
    b += g(chartkov(0, 0, 1, -1, coat="#2c2630", arm=[(-30, 60), (-60, 30)], arm2=[(-10, 70), (-40, 90)]), 520, 3000, 2.9) + g(shadow_figure(0, 0, 1.0, .75), 2450, 3000, 2.6)
    b += path("M0 0 L0 700 C500 600 700 300 900 0 Z", "#05030a", e=op(.6)) + path("M3000 0 L3000 700 C2500 600 2300 300 2100 0 Z", "#05030a", e=op(.6))
    if lang == "ru":
        a, t, sub = "НИКОЛАЙ ГОГОЛЬ", [("Портрет", 400)], ["ПОВЕСТЬ · 1842"]
    else:
        a, t, sub = "NIKOLAI GOGOL", [("The Portrait", 380)], ["A STORY · 1842"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="230" font-size="100" letter-spacing="30" fill="{GOLD}">{a}</text>'
    y = 640
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="2230" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{2370 + k * 120}" font-size="78" letter-spacing="14" fill="{CREAM}" opacity=".88">{w}</text>'
    return svg(b + txt + "</g>", S, S, False)


NAMES = {}
for mod in (A1, A2, A3):
    if mod:
        for k in sorted(dir(mod)):
            if len(k) > 3 and k[0] == "s" and k[1:3].isdigit() and k[3] == "_":
                NAMES[k[1:]] = getattr(mod, k)
NAMES = dict(sorted(NAMES.items()))
if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for n, fn in NAMES.items():
        if len(sys.argv) > 1 and n not in sys.argv[1:]:
            continue
        artlib._ids[0] = 0
        open(f"art/{n}.svg", "w").write(svg(fn()))
    if len(sys.argv) == 1 or "covers" in sys.argv:
        artlib._ids[0] = 0
        open("art/cover.svg", "w").write(cover("en"))
        artlib._ids[0] = 0
        open("art/cover_ru.svg", "w").write(cover("ru"))
    print(len(NAMES), "pictures + covers")

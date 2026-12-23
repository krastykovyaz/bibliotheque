#!/usr/bin/env python3
"""The illustrations of The Belkin Tales: art/*.svg (1600x900) and the two covers (3000x3000). Flat-colour figures in the style of the other series books;
the same people look the same everywhere (see cast.py). Run in this folder: it writes art/*.svg (render.py makes the PNGs)."""
import os
import artlib
from cast import *
import art_a
from art_b import chapel, pines, sleigh
try:
    import art_b
except ImportError:
    art_b = None
try:
    import art_c
except ImportError:
    art_c = None
from scenes_plan import SCENES

FUNCS = {}
for mod in (art_a, art_b, art_c):
    if mod:
        for n, f in vars(mod).items():
            if callable(f) and not n.startswith("_") and getattr(f, "__module__", "") == mod.__name__:
                FUNCS[n] = f
NAMES = {s[-1]: FUNCS.get("pic_" + s[-1].split("_", 1)[1]) or FUNCS[s[-1].split("_", 1)[1]] for s in SCENES if (s[-1].split("_", 1)[1] in FUNCS or "pic_" + s[-1].split("_", 1)[1] in FUNCS)}
MISSING = [s[-1] for s in SCENES if s[-1] not in NAMES]

def cover(lang="en"):
    S = 3000
    b = f'<rect width="{S}" height="{S}" fill="#17161c"/>' + vgrad(0, 0, S, 2100, "#1c2444", "#3a4a78", "#8a8aa8")
    b += stars(5, 120, 1200).replace('cx="', 'cx="').replace("", "") if False else ""
    b += circ(2300, 1000, 190, "#f0e8c8") + glow(2300, 1000, 800, "#d8e0f0", .35) + vgrad(0, 2050, S, 950, "#cfd6e4", "#6a7a9a")
    b += g(chapel(0, 0, 1.0, True), 560, 2250, 3.2) + g(pines(9, 0, 5, 0, 700, 300, 420, snow=True), 2250, 2200, 2.6)
    b += g(snowfall(8, 260, 1.4, 0, S, 0, S).replace("", ""), 0, 0, 1.0) if False else snowfall(8, 260, 1.4, 0, S, 0, 2600)
    b += g(sleigh(0, 0, 1.0, 1, "#7a3a2a"), 1250, 2650, 3.4) + g(horse(0, 0, 1.0, 1, col="#2a2a30"), 2000, 2680, 3.2) + g(burmin(0, 0, 1, 1, coat="#9a2a34"), 900, 2750, 2.7) if False else ""
    b += g(sleigh(0, 0, 1.0, 1, "#7a3a2a"), 1180, 2680, 3.4) + g(horse(0, 0, 1.0, 1, col="#2a2a30"), 1900, 2720, 3.3)
    b += g(candle(0, 0, 1.0), 2650, 2700, 2.2) + glow(2650, 2480, 420, "#ffc873", .4)
    if lang == "ru":
        a, t, sub = "АЛЕКСАНДР ПУШКИН", [("Повести", 330), ("Белкина", 330)], ["ПЯТЬ ПОВЕСТЕЙ · 1831"]
    else:
        a, t, sub = "ALEXANDER PUSHKIN", [("The Belkin", 330), ("Tales", 330)], ["FIVE TALES · 1831"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="250" font-size="96" letter-spacing="30" fill="{GOLD}">{a}</text>'
    y = 620
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 20
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y + 130 + k * 120}" font-size="78" letter-spacing="14" fill="{CREAM}" opacity=".88">{w}</text>'
    return svg(b + txt + "</g>", S, S, False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for n, fn in NAMES.items():
        artlib._ids[0] = 0
        open(f"art/{n}.svg", "w").write(svg(fn()))
    for lang, f in (("en", "cover"), ("ru", "cover_ru")):
        artlib._ids[0] = 0
        open(f"art/{f}.svg", "w").write(cover(lang))
    print(len(NAMES), "pictures + covers; missing:", MISSING)

#!/usr/bin/env python3
"""Covers of A Sportsman's Sketches: art/cover.svg (EN) and art/cover_ru.svg (RU), 3000x3000. A sportsman with a gun and a setter at the edge of a birch grove at dawn, mist over the meadow."""
import os, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
S = 3000

def dog(x, y, s=1.0, flip=1, col="#8a4a2a"):
    b = ell(0, -60, 60, 26, col) + ell(-52, -86, 24, 20, col) + path("M-70 -84 l-40 12 l8 -22 z", col) + path("M62 -70 q40 -24 62 -50", "none", col, 9)
    b += "".join(rect(dx, -50, 11, 50, col) for dx in (-40, -22, 28, 46)) + circ(-62, -92, 3.5, "#1a1210")
    return g(b, x, y, s, flip)

def scene():
    k = S / 1600
    b = vgrad(0, 0, 1600, 1100, "#3a4a68", "#a8908a", "#f0c690", "#fbe6b4")
    b += glow(900, 700, 420, "#fff0c0", .55) + circ(900, 720, 70, "#fff4d0")
    b += hill(860, "#7a8a8a", 31, 26, 1600, 1600) + hill(930, "#5e7068", 32, 22, 1600, 1600)
    b += vgrad(0, 880, 1600, 420, "#f4e8d0", "#d8dcc8").replace("<rect", "<rect opacity='.55'", 1)
    r = R(7)
    for x, h, sd in ((90, 760, 1), (230, 830, 2), (1330, 800, 3), (1470, 860, 4), (1560, 700, 5), (360, 640, 6)):
        b += rect(x - 14, 1100 - h, 28, h, "#e6e0d0") + "".join(rect(x - 14, 1100 - h + i * 80 + 20, 28, 9, "#2a2622") for i in range(int(h / 80)))
        b += "".join(ell(x + r.uniform(-90, 90), 1100 - h + r.uniform(-30, 120), r.uniform(50, 100), r.uniform(30, 55), r.choice(["#8a9a4a", "#b0a85a", "#6e8248"]), op(".9")) for _ in range(9))
    b += vgrad(0, 1100, 1600, 700, "#566a3c", "#24301c")
    b += tufts(9, 1130, 1560, 120, "#6a8248", 1600)
    b += path("M300 1600 C600 1380 800 1250 700 1120 L760 1120 C900 1260 1000 1420 1200 1600 Z", "#7a6a4a", e=op(".8"))
    b += man(780, 1330, 1.9, 1, coat="#4a5e38", trousers="#3a3228", hair="#5a3a24", style="short", beard=None, moust="#5a3a24")
    b += rect(820, 980, 14, 360, "#2a1c12", 3) .replace('width="14"', 'width="12"')
    b += dog(1000, 1380, 1.6, 1)
    b += "".join(path(f"M{x} {y} q18 -18 36 0 q18 -18 36 0", "none", "#2a2630", 4) for x, y in ((1100, 420), (1200, 380), (1260, 450)))
    return g(b, 0, 260, k)

def cover(lang):
    b = rect(0, 0, S, S, "#12161e") + scene()
    if lang == "ru":
        a, t, sub = "ИВАН ТУРГЕНЕВ", [("Записки", 290), ("охотника", 290)], "РАССКАЗЫ · 1847–1874"
    else:
        a, t, sub = "IVAN TURGENEV", [("A Sportsman’s", 270), ("Sketches", 310)], "STORIES · 1847–1874"
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="230" font-size="100" letter-spacing="24" fill="{GOLD}">{a}</text>'
    y = 520
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    txt += f'<text x="1500" y="{y + 120}" font-size="74" letter-spacing="12" fill="{CREAM}" opacity=".9">{sub}</text>'
    return svg(b + txt + "</g>", S, S, False)

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, lang in (("cover", "en"), ("cover_ru", "ru")):
        artlib._ids[0] = 0
        open(f"art/{name}.svg", "w").write(cover(lang))
    print("covers written")

#!/usr/bin/env python3
"""Covers of Resurrection: art/cover.svg (EN) and art/cover_ru.svg (RU), 3000x3000. An Easter dawn over a thawing river: a church with gold domes above the mist, ice floes breaking on dark water, one lit window, a bare branch with the first buds."""
import os, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
GOLD, CREAM = "#d9b25f", "#f3ead6"
S = 3000


def scene():
    k = S / 1600
    r = R(5)
    b = rect(0, -200, 1600, 300, "#1a1d36") + vgrad(0, 0, 1600, 1100, "#1a1d36", "#3c3a62", "#c8806a", "#f6c47a")
    b += "".join(circ(r.uniform(0, 1600), r.uniform(0, 330), r.uniform(1, 2.4), "#f4e8d8", op(f"{r.uniform(.3, .8):.2f}")) for _ in range(50))
    b += glow(800, 880, 520, "#ffd9a0", .35)
    b += hill(930, "#4a4a68", 31, 24, 1600, 1600)
    # church with domes
    ch = rect(-90, -150, 180, 150, "#e9dfc8") + rect(-60, -230, 120, 90, "#efe5d0")
    ch += path("M-70 -230 C-70 -330 70 -330 70 -230 Z", "#d9b25f") + rect(-3, -372, 6, 44, "#d9b25f") + rect(-16, -358, 32, 6, "#d9b25f")
    for dx in (-130, 130):
        ch += rect(dx - 30, -190, 60, 190, "#e4dac4") + path(f"M{dx-34} -190 C{dx-34} -270 {dx+34} -270 {dx+34} -190 Z", "#d9b25f")
        ch += rect(dx - 2, -300, 4, 34, "#d9b25f")
    ch += "".join(rect(x, -110, 22, 50, "#ffcf7a") for x in (-60, -11, 38)) + glow(0, -90, 160, "#ffc873", .35)
    b += g(ch, 800, 1010, 1.55)
    # mist
    for i, (y, o) in enumerate(((980, .55), (1040, .45), (1100, .35))):
        b += ell(800 + (i - 1) * 140, y, 900, 46, "#e9e6ee", op(o))
    # dark river
    b += vgrad(0, 1100, 1600, 700, "#1b2236", "#0d111c")
    b += glow(800, 1140, 420, "#f6c47a", .25)
    # ice floes
    for _ in range(46):
        x, y = r.uniform(-50, 1650), r.uniform(1150, 1600); s = 0.5 + (y - 1150) / 450 * 1.5
        w, h = r.uniform(70, 170) * s, r.uniform(14, 30) * s
        b += ell(x, y, w, h, "#d8e2ee", op(f"{r.uniform(.6, .95):.2f}")) + ell(x - w * .1, y - h * .25, w * .8, h * .5, "#f4f8fc", op(".5"))
    # the near bank and branch
    b += path("M-20 1600 C300 1480 500 1560 700 1600 Z", "#0a0d12") + path("M1000 1600 C1250 1500 1450 1540 1620 1470 L1620 1600 Z", "#0a0d12")
    b += path("M-20 1250 C200 1180 420 1120 700 1010", "none", "#15110e", 9) + path("M240 1175 C300 1100 330 1060 360 1010", "none", "#15110e", 6)
    for (x, y) in ((420, 1100), (300, 1135), (540, 1062), (360, 1014), (680, 1018)):
        b += ell(x, y, 8, 13, "#9ab05c") + ell(x + 12, y - 6, 6, 10, "#b8c870")
    return g(b, 0, 260, k)


def cover(lang):
    b = rect(0, 0, S, S, "#0e1218") + scene()
    if lang == "ru":
        a, t, sub = "ЛЕВ ТОЛСТОЙ", [("Воскресение", 270)], "РОМАН · 1899"
    else:
        a, t, sub = "LEO TOLSTOY", [("Resurrection", 300)], "A NOVEL · 1899"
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

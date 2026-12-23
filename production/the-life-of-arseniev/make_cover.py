#!/usr/bin/env python3
"""Covers of The Life of Arseniev: art/cover.svg (EN) and art/cover_ru.svg (RU), 3000x3000. A manor on a rise at dusk among birches, a rutted road, rooks over the fields, a lit window."""
import os, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *

S = 3000


def scene():
    k = S / 1600
    b = rect(0, -200, 1600, 300, "#16202e") + vgrad(0, 0, 1600, 1100, "#16202e", "#2c3a58", "#9a6a5a", "#e8a868")
    r = R(11)
    b += "".join(circ(r.uniform(0, 1600), r.uniform(0, 420), r.uniform(1, 2.6), "#f4e8d8", op(f"{r.uniform(.3, .85):.2f}")) for _ in range(60))
    b += circ(1230, 640, 62, "#f6e6bc") + glow(1230, 640, 330, "#f6e0b0", .3)
    b += hill(900, "#3a3c52", 21, 30, 1600, 1600) + hill(960, "#2c3040", 22, 30, 1600, 1600)
    # rooks
    for (x, y, s) in ((220, 520, 1), (300, 470, .8), (380, 540, .9), (1010, 430, .7), (1090, 480, .8), (700, 400, .6), (150, 610, .7)):
        b += path(f"M{x-22*s:.0f} {y} Q{x-8*s:.0f} {y-16*s:.0f} {x} {y} Q{x+8*s:.0f} {y-16*s:.0f} {x+22*s:.0f} {y}", "none", "#14121a", 4)
    # manor on the rise
    b += hill(1000, "#1c2030", 23, 22, 1600, 1600)
    b += house(560, 1010, 1.45, "#c8b898", "#3a4a58", True) + glow(560, 880, 380, "#ffc873", .22)
    b += tree(250, 1050, 520, "#2a2420", ("#40502e", "#566a38", "#34442a"), 5) + tree(900, 1040, 440, "#2a2420", ("#40502e", "#566a38", "#34442a"), 8)
    # birch trunks
    for x, h, sd in ((1130, 470, 1), (1250, 540, 2), (1370, 430, 3), (1470, 500, 4)):
        b += rect(x - 12, 1100 - h, 24, h, "#ddd8c8") + "".join(rect(x - 12, 1100 - h + i * 90 + 30, 24, 8, "#2a2622") for i in range(int(h / 90)))
        b += "".join(ell(x + r.uniform(-60, 60), 1100 - h + r.uniform(-40, 70), r.uniform(40, 80), r.uniform(26, 50), r.choice(["#8a8a4a", "#a6a05a", "#6e7a44"]), op(".88")) for _ in range(7))
    # fields and road
    b += vgrad(0, 1100, 1600, 700, "#2a3028", "#12160f")
    b += path("M420 1600 C560 1400 700 1280 640 1130 L700 1130 C780 1290 760 1450 1000 1600 Z", "#5a4a3a", e=op(".85"))
    b += tufts(9, 1150, 1560, 90, "#4a5a38", 1600)
    b += g(horse(0, 0, .5, 1, "#3a2a1c") + rect(-120, -140, 130, 70, "#5a3a24", 6) + circ(-90, -50, 30, "#2a2018") + circ(-10, -50, 30, "#2a2018"), 760, 1480, 1.0)
    return g(b, 0, 260, k)


def cover(lang):
    b = rect(0, 0, S, S, "#0e1218") + scene()
    # darkening bands for the text
    b += vgrad(0, 0, S, 1100, "#0a0e16", "#0a0e16").replace('stop-color="#0a0e16"', 'stop-color="#0a0e16" stop-opacity=".0"') if False else ""
    if lang == "ru":
        a, t, sub = "ИВАН БУНИН", [("Жизнь", 290), ("Арсеньева", 290)], "РОМАН · 1927–1939"
    else:
        a, t, sub = "IVAN BUNIN", [("The Life of", 270), ("Arseniev", 310)], "A NOVEL · 1927–1939"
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

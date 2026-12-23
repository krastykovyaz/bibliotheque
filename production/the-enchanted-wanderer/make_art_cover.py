#!/usr/bin/env python3
"""Covers of The Enchanted Wanderer (3000x3000): art/cover.svg (EN) and art/cover_ru.svg."""
import math
import artlib
from art_common import *


def cover(lang="en"):
    S = 3000
    artlib._ids[0] = 0
    b = f'<rect width="{S}" height="{S}" fill="#101826"/>' + vgrad(0, 0, S, 2200, "#0e1630", "#2c3a62", "#c9784a", "#f0b068")
    r = R(77)
    b += "".join(circ(r.uniform(0, S), r.uniform(0, 1100), r.uniform(2, 5), "#f4ecd8", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(110))
    b += circ(2450, 1250, 150, "#f6e8c4") + circ(2510, 1220, 132, "#4a5878") + glow(2450, 1250, 600, "#f6e8c4", .2)
    b += glow(1500, 2000, 1400, "#f8c070", .35)
    # far hills, domes of a monastery
    b += path("M0 2150 C400 2060 900 2110 1400 2080 C1900 2050 2500 2110 3000 2070 L3000 3000 L0 3000 Z", "#3a3a52")
    for x, h in ((2080, 190), (2180, 250), (2290, 170)):
        b += rect(x - 36, 2090 - h, 72, h, "#d8c8a8") + path(f"M{x-48} {2090-h} Q{x} {2090-h-110} {x+48} {2090-h} Z", "#c9a24a") + line(x, 2090 - h - 110, x, 2090 - h - 160, "#c9a24a", 6)
    b += path("M0 2300 C500 2240 1100 2300 1700 2260 C2200 2230 2600 2290 3000 2250 L3000 3000 L0 3000 Z", "#2a2a3a") + vgrad(0, 2450, S, 550, "#232432", "#0c0d16")
    b += "".join(line(x, 2800, x + r.uniform(-30, 30), 2800 - r.uniform(80, 200), "#4a5a3a", 5, op(.7)) for x in range(0, S, 26))
    # road
    b += path("M1500 2300 C1400 2500 900 2700 300 3000 L1500 3000 L2200 3000 C1900 2700 1620 2500 1540 2300 Z", "#3c3446", e=op(.9))
    b += g(horse(0, 0, 1, -1, col="#241a1c"), 2400, 2600, 3.2)
    b += g(flyagin_old(0, 0, 1, 1, arm=[(30, 70), (40, 20)]), 900, 3000, 5.2)
    b += line(1180, 2980, 1200, 1500, "#3a2a1c", 24)
    if lang == "ru":
        a, t, sub = "НИКОЛАЙ ЛЕСКОВ", [("Очарованный", 300), ("странник", 300)], ["ПОВЕСТЬ · 1873"]
    else:
        a, t, sub = "NIKOLAI LESKOV", [("The Enchanted", 300), ("Wanderer", 300)], ["A TALE · 1873"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="250" font-size="100" letter-spacing="30" fill="{GOLD}">{a}</text>'
    y = 520
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y + 130 + k * 120}" font-size="78" letter-spacing="14" fill="{CREAM}" opacity=".88">{w}</text>'
    return svg(b + txt + "</g>", S, S, False)


if __name__ == "__main__":
    open("art/cover.svg", "w").write(cover("en"))
    open("art/cover_ru.svg", "w").write(cover("ru"))

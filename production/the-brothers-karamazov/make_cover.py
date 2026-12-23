#!/usr/bin/env python3
"""Covers of The Brothers Karamazov: art/cover.svg (EN) and art/cover_ru.svg (RU), 3000x3000. A foggy Petersburg canal at dusk, a gas lamp, tall house fronts with a few lit windows, a lone figure in a cloak on the bridge."""
import os, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import dmitri, ivan, alyosha

S = 3000


def scene():
    k = S / 1600
    r = R(11)
    b = rect(0, -200, 1600, 300, "#10162a") + vgrad(0, -300, 1600, 1400, "#10162a", "#252c4a", "#5a4a5a", "#b88a6a")
    for _ in range(70): b += circ(r.randint(10, 1590), r.randint(0, 560), r.choice((1.2, 1.6, 2.2)), "#f2e8c8", op(round(r.uniform(.3, .8), 2)))
    b += circ(190, 300, 56, "#f0e6c0", op(.9)) + glow(190, 300, 260, "#f0e6c0", .25)
    # hill with the monastery: white wall, a bell tower, golden domes
    b += path("M0 900 C200 760 420 720 640 780 C860 840 1000 740 1200 760 C1400 780 1500 840 1600 820 L1600 1100 L0 1100 Z", "#1c2238")
    b += rect(980, 640, 330, 130, "#cfc4b0") + rect(1100, 560, 70, 210, "#d8ceba") + path("M1090 560 L1135 480 L1180 560 Z", "#c79a4a") + circ(1135, 470, 10, "#c79a4a")
    for xx in (1000, 1240): b += path(f"M{xx} 640 Q{xx+30} 590 {xx+60} 640 Z", "#c79a4a")
    for xx in range(1000, 1300, 50): b += rect(xx, 690, 18, 28, "#2a2438", 8)
    b += rect(1126, 720, 18, 30, "#f2c878") + glow(1135, 735, 80, "#ffc873", .4)
    # fog over the river-flat and the road
    b += rect(0, 880, 1600, 160, "#9a98ac", 0, op(.16))
    # the Karamazov house: dark wooden house with one lit window, fence in front
    b += rect(120, 700, 400, 230, "#2a2030") + path("M100 710 L320 590 L540 710 Z", "#1a1620") + rect(160, 760, 70, 90, "#f2c878", 3) + glow(195, 805, 220, "#ffc873", .5)
    b += rect(300, 760, 60, 90, "#1c1620", 3) + rect(400, 760, 70, 90, "#1c1620", 3)
    for xx in range(60, 620, 30): b += rect(xx, 905, 16, 70, "#14121a") 
    b += rect(40, 925, 600, 10, "#14121a") + rect(40, 955, 600, 10, "#14121a")
    # trees
    b += tree(730, 960, 300, seed=4, trunk="#14121a", leaf=("#1c2a2a", "#22322e", "#18241f")) + tree(1450, 1000, 260, seed=7, trunk="#14121a", leaf=("#1c2a2a", "#22322e", "#18241f"))
    # road
    b += path("M600 1100 C760 1040 880 1000 1100 960 L1600 960 L1600 1100 Z", "#241e28")
    b += rect(0, 1000, 1600, 100, "#1a1620", 0, op(.0))
    # the three brothers on the road: Dmitri, Ivan, Alyosha in the cassock
    b += dmitri(800, 1060, 1.3, 1) + ivan(930, 1070, 1.3, 1) + alyosha(1050, 1060, 1.25, 1)
    b += rect(0, 1090, 1600, 500, "#1a1620")
    return g(b, 0, 520, k)


def cover(lang):
    b = rect(0, 0, S, S, "#10162a") + scene()
    if lang == "ru":
        a, t, sub = "ФЁДОР ДОСТОЕВСКИЙ", [("Братья", 330), ("Карамазовы", 330)], "РОМАН · 1879–1880"
    else:
        a, t, sub = "FYODOR DOSTOEVSKY", [("The Brothers", 330), ("Karamazov", 330)], "A NOVEL · 1879–1880"
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="260" font-size="100" letter-spacing="22" fill="{GOLD}">{a}</text>'
    y = 640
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

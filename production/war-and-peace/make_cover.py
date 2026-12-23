#!/usr/bin/env python3
"""Covers of War and Peace: art/cover.svg (EN) and art/cover_ru.svg (RU), 3000x3000. A field at dawn after the night's smoke: a far line of guns on the ridge (Borodino), drifting smoke bands, a lone old oak."""
import os, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
S = 3000

def gun(x, y, s=1.0, col="#2a2630"):
    return g(circ(0, -14, 14, "none", f'stroke="{col}" stroke-width="4"') + circ(0, -14, 3, col) + path("M-6 -22 L40 -34 L42 -28 L-4 -10 Z", col) + path("M-6 -12 L-34 0 L-26 0 Z", col), x, y, s)

def smoke(r, y, n, col, o, spread=1600):
    b = ""
    for _ in range(n):
        x = r.uniform(-100, spread + 100); w = r.uniform(120, 340); h = r.uniform(18, 50)
        b += ell(x, y + r.uniform(-30, 30), w, h, col, op(f"{o * r.uniform(.6, 1):.2f}"))
    return b

def scene():
    k = S / 1600
    r = R(11)
    b = vgrad(0, -300, 1600, 1500, "#1e2438", "#3a4260", "#7a6a7c", "#d89a78", "#f0c890")
    b += "".join(circ(r.uniform(0, 1600), r.uniform(-200, 200), r.uniform(.8, 2), "#f0e6d4", op(f"{r.uniform(.2, .6):.2f}")) for _ in range(30))
    # streaked clouds
    for i in range(9):
        y = r.uniform(80, 560); x = r.uniform(-200, 1500)
        b += ell(x, y, r.uniform(240, 520), r.uniform(8, 18), "#f4d8b8" if y > 380 else "#8a82a0", op(f"{r.uniform(.15, .4):.2f}"))
    # low sun in the haze
    b += glow(1060, 840, 520, "#ffd8a0", .5) + circ(1060, 850, 62, "#fff0cc", op(".92")) + glow(1060, 850, 190, "#fff0cc", .45)
    # far ridge with a line of guns and smoke
    b += hill(880, "#6a5c6c", 41, 16, 1600, 1600)
    b += smoke(r, 860, 9, "#c8b4a8", .45)
    b += hill(920, "#4a4458", 42, 14, 1600, 1600)
    for i in range(22):
        x = 60 + i * 68 + r.uniform(-14, 14)
        b += gun(x, 924 + 3 * (i % 3), r.uniform(1.3, 1.7), "#1a1722")
    b += smoke(r, 900, 11, "#d6c4b8", .35) + smoke(r, 940, 7, "#a89aa4", .3)
    # middle field, a second plane
    b += hill(1010, "#3a3a44", 43, 12, 1600, 1600) + smoke(r, 990, 6, "#b8a8aa", .25)
    b += hill(1010, "#34323c", 44, 10, 1600, 1600) + vgrad(0, 1040, 1600, 700, "#34323c", "#26252c", "#17151c")
    b += tufts(8, 1030, 1560, 220, "#4a4a44")
    # abandoned gun and a wheel, small, in the near field
    b += gun(420, 1160, 2.0, "#12101a") + gun(1180, 1230, 2.6, "#12101a")
    # lone oak, left
    b += path("M215 1330 L222 900 M222 1010 L90 880 M226 960 L380 820 M222 880 L250 760", "none", "#0f0c12", 16)
    b += tree(230, 1330, 620, "#0f0c12", ("#1c1a22", "#242230", "#16141a"), 7)
    # low drifting smoke over the foreground
    b += smoke(r, 1090, 6, "#8a8294", .22) + smoke(r, 1290, 5, "#6a6474", .18)
    return g(b, 0, 260, k)

def cover(lang):
    b = rect(0, 0, S, S, "#0e1220") + scene()
    if lang == "ru":
        a, t, sub = "ЛЕВ ТОЛСТОЙ", [("Война и мир", 360)], "РОМАН · 1865–1869"
    else:
        a, t, sub = "LEO TOLSTOY", [("War and Peace", 330)], "A NOVEL · 1865–1869"
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="230" font-size="100" letter-spacing="24" fill="{GOLD}">{a}</text>'
    y = 560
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

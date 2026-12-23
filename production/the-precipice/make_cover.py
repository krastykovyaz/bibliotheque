#!/usr/bin/env python3
"""Covers of The Precipice: art/cover.svg (EN) and art/cover_ru.svg (RU), 3000x3000. Dusk over the Volga: the wooded cliff edge of the old garden, a pine, a small arbour, two tiny figures at the edge, the wide river and far bank."""
import os, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import vera, tatiana

S = 3000

def scene():
    k = S / 1600
    r = R(11)
    b = vgrad(0, -300, 1600, 1500, "#1a1f3a", "#45486a", "#b87a78", "#f0b878")
    b += glow(1130, 560, 520, "#ffd890", .6) + circ(1130, 560, 70, "#ffe6b0")
    for i in range(34): b += circ(r.uniform(0, 1600), r.uniform(-250, 330), r.uniform(1.2, 2.6), "#fff4d8", op(f"{r.uniform(.3, .8):.2f}"))
    b += path("M0 700 C240 640 520 700 800 660 C1100 620 1360 690 1600 650 L1600 900 L0 900 Z", "#6a5a72")          # far bank
    b += vgrad(0, 700, 1600, 760, "#c8906c", "#8a6a8a", "#3a3a5a")                                                      # the Volga
    for y in range(730, 1180, 22): b += rect(r.uniform(200, 1100), y, r.uniform(120, 360), 4, "#ffe0a0", 0, op(".25"))
    b += hill(1010, "#2a2a3e", 3, 24) + rect(0, 1100, 1600, 400, "#2a2a3e")
    # the cliff edge, left to right, in the foreground
    b += path("M-40 1500 L-40 820 C140 790 360 830 520 900 C640 950 700 1040 690 1200 L680 1500 L-40 1500 Z", "#241e2a")
    b += path("M-40 1500 L-40 900 C140 880 320 910 440 980 C520 1030 540 1110 530 1500 Z", "#1a1620")
    b += tufts(5, 830, 880, 14, "#3a4a3a", 420)
    b += tree(110, 860, 560, "#1c1418", ("#1c2a26", "#24342c", "#18241f"), 4) + tree(330, 830, 400, "#1c1418", ("#1c2a26", "#24342c", "#2c3e34"), 9)
    # the little arbour on the edge
    b += rect(470, 760, 10, 120, "#14101a") + rect(560, 760, 10, 120, "#14101a") + path("M440 770 L520 700 L600 770 Z", "#14101a") + rect(470, 840, 100, 8, "#14101a")
    # two tiny figures on the edge
    b += vera(520, 880, .42, 1) + g(tatiana(0, 0, 1, -1), 640, 910, .42)
    # foreground brush
    b += tufts(8, 1100, 1300, 16, "#14101a", 480)
    return g(b, 0, 230, k)

def cover(lang):
    b = rect(0, 0, S, S, "#0e1220") + scene()
    if lang == "ru":
        a, t, sub = "ИВАН ГОНЧАРОВ", [("Обрыв", 460)], "РОМАН · 1869"
    else:
        a, t, sub = "IVAN GONCHAROV", [("The Precipice", 380)], "A NOVEL · 1869"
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

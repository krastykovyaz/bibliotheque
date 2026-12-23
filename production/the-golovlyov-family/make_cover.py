#!/usr/bin/env python3
"""Covers of The Golovlyov Family: art/cover.svg (EN) and art/cover_ru.svg (RU), 3000x3000. The manor in a winter dusk with one lit window."""
import os, sys
sys.dont_write_bytecode = True
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [".", "../history-of-a-town"]
import artlib
from artlib import *
from make_art import manor, bare_tree, bell_tower
from props import snowfall
S = 3000


def scene():
    k = S / 1600
    b = vgrad(0, 0, 1600, 1360, "#1e1a2e", "#3c3450", "#c08470") + hill(1250, "#6a6c88", 91, 20, 1600, 1600) + bell_tower(1420, 1260, .85)
    b += manor(800, 1345, 1.3, lit=(9,), wall_="#7a6a66", roof="#2a2230", snow=True) + glow(951, 1241, 150, "#ffc873", .6)
    b += bare_tree(120, 1450, 640, "#17121a", 31, 24) + bare_tree(1500, 1480, 560, "#17121a", 32, 22)
    b += vgrad(0, 1335, 1600, 265, "#b4b8cc", "#4a5070") + path("M760 1345 L840 1345 L1050 1600 L520 1600 Z", "#7a7e98")
    b += snowfall(92, 200, .75, 0, 1600, 0, 1560)
    return g(b, 0, 0, k)


def cover(lang):
    if lang == "ru":
        a, t, sub = "МИХАИЛ САЛТЫКОВ-ЩЕДРИН", [("Господа", 290), ("Головлёвы", 290)], "РОМАН · 1880"
    else:
        a, t, sub = "MIKHAIL SALTYKOV-SHCHEDRIN", [("The Golovlyov", 270), ("Family", 270)], "A NOVEL · 1880"
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="240" font-size="92" letter-spacing="12" fill="{GOLD}">{a}</text>'
    y = 580
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'
        y += fs + 20
    y -= 160
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/><text x="1500" y="{y+110}" font-size="70" letter-spacing="12" fill="{CREAM}">{sub}</text>'
    return svg(scene() + txt + "</g>", S, S, False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, lang in (("cover", "en"), ("cover_ru", "ru")):
        artlib._ids[0] = 0
        open(f"art/{name}.svg", "w").write(cover(lang))
    print("covers written")

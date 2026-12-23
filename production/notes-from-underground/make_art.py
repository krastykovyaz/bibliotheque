#!/usr/bin/env python3
"""Writes art/*.svg: the pictures of art_a..art_e (PIC dicts, 1600x900) and the two covers (3000x3000). render.py makes the PNGs."""
import os, sys
sys.dont_write_bytecode = True
import artlib
from art_common import *
import art_a, art_b, art_c, art_d, art_e

PIC = {}
for m in (art_a, art_b, art_c, art_d, art_e):
    assert not set(m.PIC) & set(PIC), set(m.PIC) & set(PIC)
    PIC.update(m.PIC)
NAMES = sorted(PIC)


def cover(lang="en"):
    S = 3000
    b = vgrad(0, 0, S, S, "#14141c", "#3a3a40", "#1c1a1e") + glow(1500, 1500, 1300, "#c8a050", .16) + snowfall(11, 260, .9, 0, S, 0, S).replace('r="2', 'r="5').replace('r="3', 'r="7').replace('r="4', 'r="9')
    # a low tenement wall with one lit window; wet snow; a thin figure at the lamp
    b += rect(0, 2250, S, 750, "#26262c") + rect(0, 2250, S, 24, "#00000060")
    b += bldgs(4, 2300, "#1c1c24", n=9, x0=-60, hmin=700, hmax=1400, wd=360)
    b += rect(1180, 1280, 640, 980, "#2a2a32") + rect(1330, 1430, 340, 460, "#e8b858") + glow(1500, 1660, 700, "#ffc873", .5) + rect(1490, 1430, 20, 460, "#3a2e22") + rect(1330, 1650, 340, 18, "#3a2e22")
    b += g(UM(0, 0, 1, 1, arm=[(10, 60), (20, 40)]), 1500, 1870, 1.5) if False else ""
    b += g(lampost(0, 0, 1.0), 640, 2500, 3.6) + g(UM(0, 0, 1, 1), 1020, 2900, 3.5) + g(hat_on(0, 0, 1, 1, -336), 1020, 2900, 3.5)
    b += snowfall(12, 140, .8, 0, S, 1200, 2800).replace('r="2', 'r="6').replace('r="3', 'r="8').replace('r="4', 'r="11')
    if lang == "ru":
        a, t, sub = "ФЁДОР ДОСТОЕВСКИЙ", [("Записки", 330), ("из подполья", 330)], ["ПОВЕСТЬ · 1864"]
    else:
        a, t, sub = "FYODOR DOSTOEVSKY", [("Notes from", 330), ("Underground", 330)], ["A NOVELLA · 1864"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="240" font-size="96" letter-spacing="30" fill="{GOLD}">{a}</text>'
    y = 560
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y + 130 + k * 120}" font-size="70" letter-spacing="12" fill="{CREAM}" opacity=".88">{w}</text>'
    return artlib.svg(b + txt + "</g>", S, S, False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for n, fn in PIC.items():
        artlib._ids[0] = 0
        open(f"art/{n}.svg", "w").write(artlib.svg(fn()))
    artlib._ids[0] = 0
    open("art/cover.svg", "w").write(cover("en"))
    artlib._ids[0] = 0
    open("art/cover_ru.svg", "w").write(cover("ru"))
    print(len(PIC), "pictures + covers")

#!/usr/bin/env python3
"""The illustrations of The Cossacks: art/*.svg (1600x900; the pictures come from art_p1.py ... art_p8.py, each PICS = {name: function}) and the two covers
(3000x3000, art/cover.svg and art/cover_ru.svg). The people are the fixed figures of chars.py. Run: writes art/*.svg (render.py makes the PNGs)."""
import importlib, os, sys
sys.dont_write_bytecode = True
from chars import *
import artlib

PIC = {}
for i in range(1, 9):
    m = importlib.import_module(f"art_p{i}")
    for n, fn in m.PICS.items():
        assert n not in PIC, n
        PIC[n] = fn
NAMES = sorted(PIC)


def put(path, text):
    """Writes only when the content changed (keeps the PNGs of render.py valid)."""
    if not (os.path.exists(path) and open(path).read() == text):
        open(path, "w").write(text)


def cover(lang="en"):
    S = 3000
    b = vgrad(0, 0, S, 1700, "#27365a", "#c9785a", "#f0c079") + glow(1500, 1500, 1100, "#ffd89a", .5)
    b += g(mountains(560, 21, far="#6a7a9c", mid="#3c4a6e", snow="#fbf3e6", sky=("#7e5a5a", "#e8a878"), w=1600), 0, 456, 2.4)
    b += rect(0, 1560, S, 1440, "#37422a") + vgrad(0, 1560, S, 300, "#3b4a2c", "#2c3822")
    b += g(forest_wall(0, 7, ("#1f3322", "#2a4228", "#18281c"), 220, 1600, 18), 0, 1880, 1.875)
    b += rect(0, 2000, S, 1000, "#2f3a24") + g(river(0, 70, ("#4a5a6a", "#7a8a94"), 3, 1600), 0, 2020, 1.875)
    b += g(hut(0, 0, 1.0, lit=True), 2250, 2300, 2.4) + g(fence(-100, 700, 0, 90), 1700, 2420, 2.6)
    b += g(tufts(5, 0, 150, 40, "#4f6a2a", 1600), 0, 2500, 1.875)
    b += rect(0, 2620, S, 380, "#26301c") + glow(1500, 2500, 1000, "#ffd890", .18)
    b += g(OLEN(0, 0, 1, 1, mode="cossack"), 720, 2860, 3.3) + g(MAR(0, 0, 1, -1), 1280, 2860, 3.3) + g(LUK(0, 0, 1, -1), 1800, 2860, 3.3) + g(ERO(0, 0, 1, -1), 2380, 2860, 3.3)
    if lang == "ru":
        a, t, sub = "ЛЕВ ТОЛСТОЙ", [("Казаки", 400)], ["КАВКАЗСКАЯ ПОВЕСТЬ · 1863"]
    else:
        a, t, sub = "LEO TOLSTOY", [("The Cossacks", 400)], ["A CAUCASIAN TALE · 1863"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="250" font-size="96" letter-spacing="30" fill="{GOLD}">{a}</text>'
    y = 600
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 20
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y + 130 + k * 120}" font-size="70" letter-spacing="12" fill="{CREAM}" opacity=".88">{w}</text>'
    return svg(b + txt + "</g>", S, S, False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for n, fn in PIC.items():
        artlib._ids[0] = 0
        put(f"art/{n}.svg", svg(fn()))
    artlib._ids[0] = 0
    put("art/cover.svg", cover("en"))
    artlib._ids[0] = 0
    put("art/cover_ru.svg", cover("ru"))
    print(len(PIC), "pictures + covers")

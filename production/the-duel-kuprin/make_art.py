#!/usr/bin/env python3
"""The illustrations of The Duel: art/*.svg (1600x900, one per drawn picture of art_01..art_09.py) and the two covers (3000x3000).
PIC: picture name -> function; ALIAS: scene name -> the picture that shows it (several scenes of one place share a picture). The people are in cast.py (the same person looks the same everywhere).
Restraint: no violence, death, hanging or duel is drawn. Run: writes art/*.svg (render.py makes the PNGs)."""
import glob, importlib, os
import artlib
from cast import *

PIC, ALIAS = {}, {}
for f in sorted(glob.glob("art_[0-9][0-9].py")):
    m = importlib.import_module(f[:-3])
    PIC.update(m.PIC); ALIAS.update(m.ALIAS)
NIGHT = ("#0c1020", "#2a3050")


def cover(lang="en"):
    S = 3000
    b = vgrad(0, 0, S, S, "#141830", "#4a3a5a", "#c8845a") + circ(2300, 900, 200, "#efe6d2") + glow(2300, 900, 700, "#f0e4c8", .3)
    b += rect(0, 2150, S, 850, "#4a3a34") + vgrad(0, 2150, S, 850, "#5a4638", "#241a18")
    for i, x in enumerate(range(-100, 3200, 330)):                      # a row of poplars
        h = 1200 + (i * 137) % 400
        b += path(f"M{x} 2200 C{x-70} 1700 {x-30} {2200-h} {x+20} {2200-h} C{x+90} 1700 {x+110} 2000 {x+120} 2200 Z", "#1c2a24", op(.9))
    b += rect(0, 2150, S, 14, "#00000060")
    b += g(rect(-700, -380, 1400, 380, "#cdb88a") + rect(-700, -420, 1400, 50, "#6a3a30") + "".join(rect(-640 + k * 220, -300, 90, 130, "#2c2a34") for k in range(6)), 480, 2190, 1.4)
    b += glow(1500, 2350, 900, "#ffd890", .18)
    b += path("M1500 2600 L2900 3000 L2300 3000 Z", "#00000040")                           # his long shadow
    b += g(romashov(0, 0, 1.0, 1), 1500, 2880, 4.3)
    if lang == "ru":
        a, t, sub = "АЛЕКСАНДР КУПРИН", [("Поединок", 400)], ["ПОВЕСТЬ · 1905"]
    else:
        a, t, sub = "ALEXANDER KUPRIN", [("The Duel", 400)], ["A NOVEL · 1905"]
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
        open(f"art/{n}.svg", "w", encoding="utf-8").write(fn())
    for n, l in (("cover", "en"), ("cover_ru", "ru")):
        artlib._ids[0] = 0
        open(f"art/{n}.svg", "w", encoding="utf-8").write(cover(l))
    print(len(PIC), "pictures + 2 covers;", len(ALIAS), "aliases")

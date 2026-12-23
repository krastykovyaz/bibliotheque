#!/usr/bin/env python3
"""Episode 09 of The Life of Arseniev: parts 4.I - 4.XII (the last Baturino days, the nightingale forest, the gift of the gun, the stormy night, the express to Kharkov)."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

def sky(*cols): return vgrad(0, 0, W, H, *cols)

def swallows(seed, n, x0, x1, y0, y1, col=INK):
    r = R(seed); out = ""
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        out += path(f"M{x:.0f} {y:.0f} q8 -9 16 0 q8 -9 16 0", "none", col, 3)
    return out

def bench(x, y, s=1.0):
    return g(rect(-70, -52, 140, 12, "#6a4a30") + rect(-60, -40, 10, 40, "#4a3020") + rect(50, -40, 10, 40, "#4a3020") + rect(-70, -110, 140, 8, "#6a4a30"), x, y, s)

# ---------------------------------------------------------------- 1. the last days of the old nest
def last_days():
    b = sky("#7d8cb0", "#e8b890", "#f6d890")
    b += glow(1250, 520, 380, "#ffd890", .6) + circ(1250, 540, 54, "#fff0c0")
    b += hill(560, "#7a8a68", 41, 20) + rect(0, 640, W, 300, "#6f8a48")
    b += tufts(42, 660, 880, 70, "#8aa458")
    b += tree(1440, 700, 380, seed=5) + tree(120, 720, 330, seed=6, leaf=("#4a6a38", "#5a7a40", "#3a5430"))
    b += house(640, 700, 1.6, wall_="#d8c8a4", roof="#6a4a3a", lit=True)
    b += path("M640 700 L520 900 L860 900 Z", "#b89a68")
    b += bench(1000, 800, 1.5)
    b += father(955, 800, 1.5, 1, sit=True) + mother(1085, 800, 1.5, -1, sit=True)
    b += alexei_youth(300, 850, 1.5, 1)
    b += swallows(43, 9, 400, 1500, 120, 330)
    # a nest under the eave, empty
    b += ell(468, 520, 30, 12, "#6a4a2c") + ell(468, 515, 20, 6, "#2a1c14")
    return b

# ---------------------------------------------------------------- 2. the evening forest, nightingales and the cuckoo
def evening_forest():
    b = sky("#6a7a9a", "#d8a878", "#f8d070")
    b += glow(560, 470, 420, "#ffe090", .75) + circ(560, 490, 46, "#fff4c8")
    b += hill(470, "#4a5a48", 51, 22)
    for i, x in enumerate(range(-60, 1700, 190)):
        b += tree(x + (i % 3) * 20, 560 + (i % 2) * 14, 330 + (i * 37) % 120, seed=60 + i, leaf=("#2e4a32", "#3a5a38", "#22382a"))
    b += rect(0, 560, W, 400, "#4a6a3a")
    b += hill(640, "#5a7a42", 52, 18)
    r = R(53)
    for _ in range(200):
        x, y = r.uniform(0, W), r.uniform(600, 880)
        b += circ(x, y, r.uniform(4, 8), r.choice(("#f0e4c0", "#e8c8e0", "#f0d070", "#c0d8f0")))
    b += tufts(54, 620, 900, 150, "#8aaa58")
    b += horse(800, 800, 1.35, 1, "#4a3020") + alexei_youth(780, 590, 1.35, 1, sit=True, seat="#6a4a30") if False else ""
    b += horse(800, 810, 1.35, 1, "#4a3020")
    b += alexei_youth(770, 668, 1.25, 1, sit=True, arm=[(30, 40), (70, 70)])
    b += g(ell(0, 0, 8, 5, INK) + circ(8, -4, 4, INK) + path("M-8 0 l-14 6 l10 -2 Z", INK), 1180, 300, 1.4) + g(ell(0, 0, 8, 5, INK) + circ(8, -4, 4, INK), 1280, 360, 1.2)
    b += glow(800, 700, 500, "#ffd890", .2)
    return b

# ---------------------------------------------------------------- 3. the father's gift: the double-barrelled gun
def gift_of_the_gun():
    b = wall("#a89878", "#9a8a68", "#5a3a28", 640, 71)
    b += rect(0, 640, W, 260, "#5a3a28") + rect(0, 630, W, 14, "#3a2418")
    # small square panes, cold blue autumn sky, bare trees
    wx, wy, ww, wh = 1000, 150, 360, 380
    b += rect(wx - 16, wy - 16, ww + 32, wh + 32, "#3a261c", 4) + vgrad(wx, wy, ww, wh, "#8ab0d8", "#c8dcec")
    for i in range(5):
        b += path(f"M{wx+40+i*70} {wy+wh} q{(-1)**i*30} -110 {(-1)**i*10} -200 M{wx+40+i*70} {wy+wh-90} l{(-1)**i*50} -40", "none", "#3a3430", 6)
    for i in range(1, 6): b += line(wx + i * ww / 6, wy, wx + i * ww / 6, wy + wh, "#4a3024", 6)
    for i in range(1, 6): b += line(wx, wy + i * wh / 6, wx + ww, wy + i * wh / 6, "#4a3024", 6)
    b += glow(wx + 180, wy + 200, 520, "#dceaff", .25)
    # the sofa
    b += rect(120, 470, 640, 160, "#6a3a34", 18) + rect(100, 540, 680, 120, "#7a443c", 18) + rect(120, 620, 30, 40, "#2a1a14") + rect(730, 620, 30, 40, "#2a1a14")
    # the gun laid on the sofa
    b += alexei_youth(400, 705, 1.7, 1, sit=True, tilt=-6)
    b += path("M560 610 L740 596", "none", "#2a2a30", 11) + path("M560 623 L740 609", "none", "#2a2a30", 11) + path("M510 614 L575 610 L575 630 L500 634 Z", "#7a4a2a")
    b += father(1130, 860, 1.9, -1, arm=[(30, 40), (-20, 90)])
    b += lamp(1480, 520, 0.0) if False else ""
    return b

# ---------------------------------------------------------------- 4. the stormy moonlit night
def stormy_night():
    b = sky("#161c30", "#2a3450", "#4a5470")
    b += circ(900, 190, 60, "#e8e8e0") + glow(900, 190, 300, "#d8e0f0", .35)
    b += circ(900, 190, 130, "none", 'stroke="#d8d0e0" stroke-width="5" opacity=".35"') + circ(900, 190, 150, "none", 'stroke="#a8c0d8" stroke-width="3" opacity=".25"')
    r = R(81)
    for i in range(9):
        x, y = -100 + i * 220 + r.uniform(-40, 40), r.uniform(60, 330)
        b += ell(x, y, r.uniform(150, 260), r.uniform(22, 40), "#0e1220", op(f"{r.uniform(.6, .85):.2f}"))
    b += ell(1450, 120, 340, 90, "#080a14", op(.85))
    b += rect(0, 640, W, 260, "#26302c") + tufts(82, 660, 880, 90, "#4a5a4a")
    # bending, roaring garden
    for i, x in enumerate((90, 270, 1360, 1520)):
        base = 700 + (i % 2) * 40
        b += path(f"M{x} {base} C{x+10} {base-200} {x+50} {base-300} {x+110} {base-420}", "none", "#0c0e12", 34)
        for k in range(14): b += ell(x + 90 + r.uniform(-10, 150), base - 400 + r.uniform(-80, 120), r.uniform(50, 90), r.uniform(24, 40), "#12181a", op(.95))
    # the house, dark except one pale window
    b += house(700, 700, 1.7, wall_="#3a3a48", roof="#1c202c")
    b += rect(650, 560, 70, 100, "#ffb860") + glow(685, 610, 200, "#ff9a40", .55) + line(685, 560, 685, 660, "#2a1c14", 5) + line(650, 610, 720, 610, "#2a1c14", 5)
    b += alexei_youth(1090, 840, 1.55, -1, coat="#3a2e2c", arm=[(10, 40), (-20, 80)])
    b += path("M1050 600 q-80 20 -140 -6 M1000 660 q-90 10 -170 -20", "none", "#cfd8e4", 3, op(.25))
    return b

# ---------------------------------------------------------------- 5. the night express south
def night_express():
    b = sky("#0e1226", "#1e2a48", "#3a4a68")
    r = R(91)
    for _ in range(90): b += circ(r.uniform(0, W), r.uniform(0, 400), r.uniform(1, 2.4), "#e8ecf4", op(f"{r.uniform(.3, .9):.2f}"))
    b += circ(240, 150, 40, "#f0ecd8") + glow(240, 150, 200, "#e8e8d0", .25)
    b += hill(560, "#1e2a34", 92, 26) + rect(0, 620, W, 300, "#243038")
    b += rect(0, 700, W, 14, "#161a1e") + line(0, 716, W, 716, "#3a3a40", 5)
    for x in range(-20, W, 60): b += rect(x, 716, 34, 10, "#2a1c14")
    # a snowy foreground bank
    b += path("M-50 900 C300 780 900 800 1700 860 L1700 960 L-50 960 Z", "#2e3a48") + tufts(93, 800, 880, 30, "#7a8a9a")
    # the American engine on the right, running to the left (south)
    ex = 470
    b += rect(ex - 250, 540, 330, 120, "#14161c", 14) + rect(ex - 80, 470, 100, 90, "#14161c", 8) + rect(ex - 220, 480, 56, 70, "#14161c") + path(f"M{ex-250} 540 L{ex-310} 664 L{ex-250} 664 Z", "#1a1c22")
    b += path(f"M{ex-190} 480 C{ex-170} 400 {ex-100} 340 {ex} 300 C{ex+200} 250 {ex+500} 250 {ex+900} 210", "none", "#9aa4b4", 70, op(.35))
    b += glow(ex - 306, 640, 160, "#ffe8a0", .9) + circ(ex - 296, 620, 16, "#fff6d0")
    b += rect(ex - 70, 490, 70, 36, "#ffc860")
    for k in range(3): b += circ(ex - 180 + k * 90, 670, 38, "#2a2a32") + circ(ex - 180 + k * 90, 670, 8, "#6a6a70")
    # carriages with wool curtains and blue-silk light
    for i in range(4):
        x1 = ex + 120 + i * 360
        b += rect(x1, 540, 340, 140, "#26363e", 10) + rect(x1, 536, 340, 12, "#161c20", 4)
        for k in range(5):
            wx = x1 + 22 + k * 62
            b += rect(wx, 568, 46, 62, "#7a96d8") + glow(wx + 23, 600, 50, "#8aa8f0", .5) + rect(wx, 568, 12, 62, "#7a2a2a", 0, op(.8)) + rect(wx + 34, 568, 12, 62, "#7a2a2a", 0, op(.8))
        for k in range(2): b += circ(x1 + 50 + k * 240, 692, 24, "#16181c")
    b += path("M880 700 q-80 -20 -160 -4", "none", "#c8d4e0", 2, op(.3))
    return b

ITEMS = [
 dict(name="e09_last_days_nest", fn=last_days, part="4.I", para=1, alt="At golden sunset a father and mother sit on a bench before the manor while a slim young man stands apart, and swallows circle an empty nest under the eaves.",
      focus=[[0.5, 0.65], [0.66, 0.85], [0.3, 0.6]], fx=None, fig={"caption": "The last days of the old nest", "caption_ru": "Последние дни старого гнезда"}, art_part=True),
 dict(name="e09_nightingale_forest", fn=evening_forest, part="4.III", para=3, alt="A young rider on a bay mare walks through flower-deep grass into an evening forest toward the low sun while nightingales sing and a cuckoo calls.",
      focus=[[0.5, 0.55], [0.5, 0.8], [0.35, 0.35]], fx=None, fig={"caption": "Evening forest, nightingales and cuckoo", "caption_ru": "Вечерний лес, соловьи и кукушка"}, art_part=False),
 dict(name="e09_gift_of_the_gun", fn=gift_of_the_gun, part="4.VI", para=3, alt="In a room with small square panes and a cold blue autumn sky, a father stands by the sofa where his grieving son sits beside a double-barrelled gun.",
      focus=[[0.5, 0.6], [0.28, 0.65], [0.7, 0.4]], fx=None, fig={"caption": "His father's only treasure", "caption_ru": "Отцовская двустволка"}, art_part=False),
 dict(name="e09_stormy_night", fn=stormy_night, part="4.IX", para=2, alt="On a stormy night a young man walks across the frozen lawn before the dark manor, one window glowing, the garden roaring and the haloed moon racing behind black clouds.",
      focus=[[0.5, 0.5], [0.7, 0.9], [0.43, 0.68]], fx=None, fig={"caption": "A stormy night, a haloed moon", "caption_ru": "Бурная ночь, лунное кольцо"}, art_part=False),
 dict(name="e09_night_express", fn=night_express, part="4.XI", para=4, alt="Under a starry winter sky a night express with a huge engine and blue-lit curtained carriages races south along the embankment.",
      focus=[[0.5, 0.6], [0.8, 0.65], [0.3, 0.7]], fx=None, fig={"caption": "The night express to the south", "caption_ru": "Скорый поезд на юг"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it["fn"]()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_e09.json", "w"), ensure_ascii=False, indent=1)
    print(len(meta), "pictures")

#!/usr/bin/env python3
"""Episode 13 of The Life of Arseniev: parts 5.XI - 5.XV (Lent in Oryol, the library, the hotel room, the organ-grinder's sunset, the church wanderer)."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

def sky(*c): return vgrad(0, 0, W, H, *c)

def rooks(seed, n, x0, x1, y0, y1, col="#1c1a22"):
    r = R(seed); b = ""
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        b += path(f"M{x:.0f} {y:.0f} q10 -12 20 0 q10 -12 20 0", "none", col, 4)
    return b

def town_row(y, x0, x1, seed, cols, lit=False, hmin=150, hmax=260):
    r = R(seed); b = ""; x = x0
    while x < x1:
        w = r.uniform(130, 220); h = r.uniform(hmin, hmax); c = r.choice(cols)
        b += rect(x, y - h, w, h, c) + path(f"M{x-8:.0f} {y-h:.0f} L{x+w/2:.0f} {y-h-r.uniform(26,55):.0f} L{x+w+8:.0f} {y-h:.0f} Z", "#3a3a46")
        for i in range(int(w // 52)):
            wx = x + 18 + i * 52
            b += rect(wx, y - h + 36, 24, 36, "#ffc873" if lit and r.random() < .6 else "#40434e")
            if h > 200: b += rect(wx, y - h + 100, 24, 36, "#ffc873" if lit and r.random() < .5 else "#40434e")
        x += w + r.uniform(0, 10)
    return b

def sleigh(x, y, s=1.0, flip=1, col="#2a2a30"):
    b = path("M-70 -40 L70 -40 L84 -88 L-60 -88 Z", col) + path("M-96 -6 Q-110 -6 -100 -26 L90 -26", "none", "#1a1a1e", 8) + path("M-96 -2 L96 -2", "none", "#1a1a1e", 8)
    return g(b, x, y, s, flip)

def cabman(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3a3f5a")
    return man(x, y, s, flip, hair="#5a4a38", style="short", beard=("#5a4a38", 56), wide=1.25, **k)

# 1 ---------------------------------------------------------------- Lenten day, cabmen on the corner
def lenten_cabmen():
    b = sky("#aab0b8", "#cfd2d4", "#e2e0dc")
    b += rooks(3, 9, 80, 900, 80, 230) + rooks(8, 5, 1000, 1500, 120, 260)
    b += town_row(560, -40, 1700, 5, ["#d6c9a8", "#c9b890", "#b9a888", "#d9d0b8"], hmin=160, hmax=250)
    b += tree(1330, 560, 360, leaf=("#4a4a44", "#55524a", "#3f3d3a"), seed=4)
    b += rect(0, 560, W, 340, "#d9dde0") + ell(800, 740, 900, 90, "#c4c8c8") + ell(300, 820, 360, 40, "#9a8a76", op(.55)) + ell(1200, 690, 300, 30, "#9a8a76", op(.5))
    b += hill(585, "#e9ebec", 2, 6)
    for i, (cx, fl) in enumerate(((330, 1), (800, -1), (1180, 1))):
        yy = 650 + i * 14
        b += sleigh(cx, yy, 1.0, fl) + horse(cx + fl * 160, yy + 6, .5, fl, col=("#5a3a28", "#3a2c28", "#7a5a38")[i])
        b += cabman(cx - fl * 40, yy + 60, .85, fl, arm=[(26, 36), (50, 10)])
    b += man(620, 790, 1.0, 1, coat="#2c3a50", trousers="#2a2a3a", hair="#3a2a20", moust="#3a2a20")
    b += "".join(circ(r.uniform(0, W), r.uniform(0, H), 2.4, "#fff", op(.8)) for r in [R(11)] for _ in range(60))
    return b

# 2 ---------------------------------------------------------------- the old library reading room
def library_room():
    b = wall("#8a7a5a", "#7a6a4c", floor="#4a3426", fy=640)
    for x0 in (30, 1180):
        b += rect(x0, 110, 390, 520, "#3a281c", 4)
        r = R(x0)
        for row in range(6):
            xx = x0 + 14
            while xx < x0 + 372:
                w = r.uniform(14, 30); h = r.uniform(58, 78)
                b += rect(xx, 110 + 18 + row * 84 + (78 - h), w, h, r.choice(["#6a3a30", "#4a5a4a", "#7a6a3a", "#3a3a5a", "#8a5a3a", "#5a4a40"]))
                xx += w + 2
            b += rect(x0 + 8, 110 + 96 + row * 84, 374, 6, "#2a1a12")
    b += window(560, 130, 480, 330, sky=("#8a98a8", "#c8d0d6"), rain=False, garden=False, curtain="#4a4a54")
    b += ell(800, 640, 380, 60, "#00000040")
    b += table(800, 560, 420, 170, cloth="#5a2e2c")
    b += lamp(930, 560, .9) + rect(650, 530, 70, 24, "#cdbb8a") + rect(660, 520, 56, 14, "#a8684a")
    b += alexei_youth(640, 700, 1.5, 1, sit=True, arm=[(30, 36), (74, 62)]) + man(980, 706, 1.05, -1, coat="#5a5a5a", trousers="#3a3a3a", hair="#8a7a6a", sit=True)
    b += rect(80, 640, 120, 10, "#00000030")
    b += woman(1330, 770, 1.35, -1, dress="#2a2a2e", hair="#3a2a2a", style="bun", wide=.8)
    b += rect(1110, 690, 380, 20, "#3a281c") + rect(1110, 706, 380, 60, "#2a1a12")
    b += glow(800, 200, 500, "#dfe6ee", .22)
    return b

# 3 ---------------------------------------------------------------- the hotel room at grey dawn
def hotel_dawn():
    b = wall("#8c8a7e", "#7a786c", floor="#4a3a30", fy=650)
    b += window(1010, 120, 340, 380, sky=("#7e8694", "#a6acb4"), rain=False, garden=False, curtain="#5a4a54")
    b += rect(1000, 470, 360, 24, "#6a6a6a") + rect(1000, 494, 360, 8, "#4a4a4a")
    b += ell(1170, 462, 40, 26, "#9aa0aa") + circ(1196, 436, 15, "#9aa0aa") + path("M1204 432 l16 4 l-14 4 Z", "#d9a850") + ell(1142, 466, 26, 12, "#7a808c")
    b += ell(1170, 480, 120, 10, "#f2f2f0")
    # washstand
    b += rect(150, 360, 150, 14, "#6a6a70") + path("M165 374 L285 374 L275 420 L175 420 Z", "#b9bfc8") + rect(214, 420, 22, 220, "#4a4a50") + rect(170, 330, 8, 30, "#4a4a50")
    # narrow bed
    b += rect(60, 560, 380, 36, "#4a3a34") + rect(70, 520, 360, 50, "#c9c2b0") + ell(130, 516, 70, 24, "#efe9dc") + rect(54, 590, 12, 70, "#2a1a14") + rect(430, 590, 12, 70, "#2a1a14")
    b += rect(70, 530, 360, 28, "#7a5a58", 0, op(.8)) + path("M300 530 Q370 500 430 540 L430 560 L300 560 Z", "#8a6a68")
    # door to neighbours, with the small table against it
    b += rect(470, 190, 200, 450, "#5a4030") + rect(486, 214, 70, 160, "#4a3224") + rect(584, 214, 70, 160, "#4a3224") + circ(654, 430, 10, GOLD)
    b += table(760, 560, 260, 150, cloth="#b4a98c")
    b += rect(680, 520, 60, 20, "#d8d2c0") + rect(700, 500, 56, 14, "#a8684a") + candle(860, 556, .8)
    b += glow(1170, 300, 420, "#d8e0ea", .3)
    b += alexei_youth(650, 760, 1.4, 1, sit=True, arm=[(40, 36), (96, 54)], tilt=6)
    b += rect(0, 0, W, H, "#1a2230", 0, op(.14))
    return b

# 4 ---------------------------------------------------------------- frosty sunset on the Bolkhovskaya, the organ-grinder
def organ_grinder():
    b = sky("#3e6a64", "#7aa89a", "#c8d6a0", "#f0d890")
    b += glow(300, 520, 520, "#ffe9a0", .55)
    b += hill(520, "#4a5a60", 6, 12)
    b += town_row(640, -60, 1700, 9, ["#5a5a68", "#6a5a5e", "#4e5668", "#5e6270"], hmin=170, hmax=300)
    b += path("M1120 640 L1180 420 L1200 420 L1260 640 Z", "#2e3646") + rect(1130, 380, 100, 50, "#2e3646") + path("M1126 380 L1180 320 L1236 380 Z", "#3a3a4a")
    b += rect(0, 640, W, 260, "#c6ccd4") + path("M0 640 L1600 640 L1600 700 L0 700 Z", "#dfe3e6") + ell(800, 800, 900, 90, "#b4bcc6")
    b += "".join(path(f"M{x} 700 L{x+90} 900", "none", "#aab2bc", 3) for x in range(-200, 1700, 200))
    for lx in (520, 1080):
        b += rect(lx, 380, 10, 330, "#1c1c24") + rect(lx - 14, 360, 38, 36, "#2a2a30") + glow(lx + 5, 378, 90, "#ffd9a0", .35)
    # organ grinder
    b += peasant(800, 790, 1.15, 1, coat="#3c4a78", arm=[(22, 36), (34, 8)])
    b += rect(850, 640, 80, 56, "#6a3a26") + rect(856, 646, 68, 12, "#d9a850") + rect(886, 696, 8, 94, "#2a1a14")
    b += circ(880, 740, 3, "#fff")
    b += alexei_youth(1040, 800, 1.1, -1, coat="#3a3a44", arm=[(-10, 44), (-20, 76)])
    b += "".join(path(f"M{x} {y} q8 -10 16 0", "none", "#fff", 2, op(.6)) for x, y in ((880, 560), (910, 530), (940, 510), (990, 480)))
    b += "".join(circ(r.uniform(0, W), r.uniform(650, H), 2.2, "#fff", op(.8)) for r in [R(2)] for _ in range(50))
    return b

# 5 ---------------------------------------------------------------- the church, candles round the lectern, the wanderer
def church_wanderer():
    b = rect(0, 0, W, H, "#1c1418") + vgrad(0, 0, W, 560, "#1a1216", "#2e2024")
    b += rect(260, 90, 1080, 480, "#2a1c20")
    for i in range(5):
        x = 300 + i * 200
        b += rect(x, 120, 150, 380, "#3a2a24", 4) + path(f"M{x+12} 488 L{x+12} 220 Q{x+75} 150 {x+138} 220 L{x+138} 488 Z", "#6a4a2a") + circ(x + 75, 270, 40, "#d9a850", op(.8)) + rect(x + 60, 330, 30, 120, "#8a2a2a", 4)
    b += rect(740, 560, 120, 20, "#8a6a2a")
    b += vgrad(0, 570, W, 330, "#3a2a26", "#120c10")
    b += glow(800, 540, 700, "#ffcb6a", .45)
    # lectern with cross and candles
    b += path("M700 610 L900 610 L880 700 L720 700 Z", "#3a2418") + rect(740, 700, 120, 120, "#2a1a12") + rect(786, 580, 28, 34, "#c79a4a") + rect(798, 562, 4, 40, "#c79a4a") + rect(786, 574, 28, 4, "#c79a4a")
    for cx in (540, 1060):
        b += rect(cx - 8, 600, 16, 220, "#8a6a2a") + ell(cx, 600, 70, 14, "#8a6a2a")
        for k in range(9):
            xx = cx - 56 + k * 14
            b += rect(xx - 3, 560, 6, 38, "#f4efe2") + path(f"M{xx} 538 C{xx+7} 548 {xx+4} 556 {xx} 557 C{xx-4} 556 {xx-6} 548 {xx} 538 Z", "#ffd04a") + glow(xx, 546, 46, "#ffd27a", .5)
    # priests behind the lectern
    b += priest(680, 790, 1.15, 1, arm=[(10, 40), (30, 70)]) + priest(930, 790, 1.15, -1, arm=[(-10, 40), (-30, 70)])
    # the wanderer, lit from the front, with a staff and a black bag
    b += man(1190, 860, 1.55, -1, coat="#4a3a30", trousers="#2a2420", hair="#2a1e1a", style="long", wide=.7, tall=1.02, arm=[(-4, 44), (-8, 80)])
    b += rect(1232, 450, 8, 410, "#6a4a2a") + rect(1226, 440, 20, 14, "#8a6a3a") + ell(1228, 600, 26, 44, "#14100f")
    # Alexei from behind, small, in the foreground dark
    b += alexei_youth(420, 880, 1.35, 1, coat="#2a2228", arm=[(20, 44), (30, 70)])
    b += "".join(circ(x, y, 6, "#ffd27a", op(.8)) for x, y in ((1290, 760), (1330, 790), (160, 780), (250, 820)))
    return b

ITEMS = [
 dict(name="e13_lenten_cabmen", fn=lenten_cabmen, part="5.XI", para=1, alt="On a grey Lenten day idle cabmen with sleighs and horses stand at a snowy provincial corner while rooks wheel over the low houses and an officer strolls by.",
      focus=[[0.5, 0.65], [0.28, 0.82], [0.6, 0.85]], fx="snow", fig={"caption": "Lent in the provincial town", "caption_ru": "Великопостные дни в Орле"}, art_part=False),
 dict(name="e13_library_room", fn=library_room, part="5.XI", para=9, alt="In the shabby reading room of the old library the young poet and a thin schoolboy read at a round table beneath a lamp, shelves of worn books behind.",
      focus=[[0.5, 0.6], [0.4, 0.75], [0.8, 0.55]], fx=None, fig={"caption": "The forgotten old library", "caption_ru": "Старая никому не нужная библиотека"}, art_part=False),
 dict(name="e13_hotel_dawn", fn=hotel_dawn, part="5.XIII", para=1, alt="In a cold hotel room at grey dawn the young writer sits at a small table with paper and a candle, a pigeon huddled on the snowy windowsill.",
      focus=[[0.5, 0.6], [0.5, 0.78], [0.73, 0.5]], fx=None, fig={"caption": "Grey dawn, a blank page", "caption_ru": "Серое утро, чистый лист"}, art_part=False),
 dict(name="e13_organ_grinder", fn=organ_grinder, part="5.XIV", para=5, alt="At a frosty green sunset a ragged blue-cold organ-grinder plays his old barrel organ on the snowy Bolkhovskaya while the young writer listens.",
      focus=[[0.5, 0.62], [0.54, 0.75], [0.2, 0.45]], fx=None, fig={"caption": "The organ-grinder at frosty sunset", "caption_ru": "Шарманщик на морозном закате"}, art_part=False),
 dict(name="e13_church_wanderer", fn=church_wanderer, part="5.XV", para=9, alt="In a candle-lit church a gaunt long-haired wanderer with a staff and black bag stands apart in golden light as the young man resolves to leave.",
      focus=[[0.5, 0.6], [0.75, 0.75], [0.53, 0.55]], fx="flicker", fig={"caption": "The wanderer in candlelight", "caption_ru": "Странник в свете свечей"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it["fn"]()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_e13.json", "w"), ensure_ascii=False, indent=1)
    print(len(meta), "pictures")

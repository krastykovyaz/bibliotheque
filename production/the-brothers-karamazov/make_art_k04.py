#!/usr/bin/env python3
"""The Brothers Karamazov, segment 04 (5.VI-7.II): eight illustrations."""
import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

def fence(x0, x1, base, h, col="#6a4e32", gap=26):
    b = rect(x0, base - h * .75, x1 - x0, 10, col) + rect(x0, base - h * .3, x1 - x0, 10, col)
    for x in range(int(x0), int(x1), gap):
        b += path(f"M{x} {base} L{x} {base-h} L{x+9} {base-h-10} L{x+18} {base-h} L{x+18} {base} Z", col)
    return b

def birch(x, base, h, leaf=("#7c9a52", "#8ba85c", "#6a8a48")):
    b = path(f"M{x-8} {base} L{x-5} {base-h} L{x+5} {base-h} L{x+8} {base} Z", "#e8e4d8")
    for k in range(9):
        b += rect(x - 7, base - h * (k + 1) / 10, 14, 5, "#2a2622")
    r = R(int(x))
    for _ in range(14):
        b += ell(x + r.uniform(-.28, .28) * h, base - h + r.uniform(-.14, .1) * h, r.uniform(.08, .14) * h, r.uniform(.05, .09) * h, r.choice(leaf))
    return b

def icon_corner(x, y, s=1.0):
    b = rect(-60, -140, 120, 160, "#5a3a22", 4) + rect(-48, -128, 96, 136, "#c7993e", 3) + circ(0, -78, 26, "#e4b89a") + path("M-30 -40 Q0 -62 30 -40 L34 6 L-34 6 Z", "#7a2a28") + circ(0, -78, 38, "none", 'stroke="#f0cc60" stroke-width="3"')
    b += rect(-100, -90, 38, 100, "#6a4a2c", 3) + rect(-92, -82, 22, 84, "#b88a3a") + rect(62, -90, 38, 100, "#6a4a2c", 3) + rect(70, -82, 22, 84, "#b88a3a")
    lampl = glow(0, 60, 100, "#ffc873", .6) + circ(0, 54, 9, "#ff9a3c") + line(0, 20, 0, 46, "#8a6a30", 3)
    return g(b + lampl, x, y, s)

def wagon(x, y, s=1.0, flip=1):
    b = path("M-120 -40 L120 -40 L140 -90 L-100 -90 Z", "#5a3a28") + rect(-110, -46, 230, 18, "#3a281a") + path("M-100 -90 Q-20 -170 80 -92 Z", "#2a2218")
    for wx in (-76, 82):
        b += circ(wx, -2, 46, "#2a1c12") + circ(wx, -2, 34, "#8a6a40") + circ(wx, -2, 8, "#2a1c12") + "".join(line(wx, -2, wx + 34 * math.cos(a), -2 + 34 * math.sin(a), "#2a1c12", 4) for a in (0, .8, 1.6, 2.4, 3.2, 4.0, 4.8, 5.6))
    b += line(120, -50, 220, -70, "#3a281a", 8)
    return g(b, x, y, s, flip)

import math

# 1 -------------------------------------------- Ivan comes home; Smerdyakov on the bench by the gate
def ivan_gate():
    b = vgrad(0, 0, W, 560, "#46506a", "#a0788a", "#f0b27a")
    b += glow(300, 520, 420, "#ffd49a", .5)
    b += hill(520, "#4a4a5a", 3, 20) + hill(560, "#3a3c48", 7, 16)
    b += rect(0, 560, W, 340, "#4a4234") + vgrad(0, 560, W, 340, "#5a4e3c", "#2c261e")
    for bx, h in ((120, 430), (250, 380), (1480, 440)):
        b += birch(bx, 600, h, ("#5a6a3c", "#6a7a46", "#4a5a34"))
    # the house at right with a lit window
    b += rect(980, 330, 560, 270, "#8a7050") + path("M950 332 L1260 230 L1570 332 Z", "#4a3a30") + rect(980, 590, 560, 14, "#3a2c20")
    for wx in (1030, 1180, 1330, 1450):
        b += rect(wx, 410, 70, 100, "#ffc873" if wx == 1180 else "#38343c") + line(wx + 35, 410, wx + 35, 510, "#8a7050", 5)
    b += glow(1215, 460, 160, "#ffc873", .5)
    # fence and the gate with posts
    b += fence(0, 780, 640, 150) + fence(900, 1000, 640, 150)
    b += rect(780, 430, 24, 215, "#5a4228") + rect(890, 430, 24, 215, "#5a4228") + path("M770 432 L792 400 L816 432 Z", "#4a3220") + path("M880 432 L902 400 L926 432 Z", "#4a3220")
    b += rect(804, 470, 86, 170, "#7a5a38", 0, op(.5))
    # bench by the gate, Smerdyakov
    b += rect(560, 604, 220, 16, "#6a4a2c", 4) + rect(574, 618, 12, 36, "#3a281a") + rect(754, 618, 12, 36, "#3a281a")
    b += rect(574, 618, 12, 140, "#3a281a") + rect(754, 618, 12, 140, "#3a281a") + smerdyakov(660, 760, 1.55, 1, sit=True)
    b += ivan(430, 740, 1.8, 1, arm=[(10, 66), (24, 118)])
    b += ell(700, 762, 130, 10, "#000", op(.25)) + ell(430, 745, 80, 12, "#000", op(.3))
    b += tufts(5, 700, 880, 14, "#6a6a3a")
    return b

# 2 -------------------------------------------- Fyodor sends Ivan off, the tarantas at the porch
def departure():
    b = vgrad(0, 0, W, 560, "#9cc0d8", "#d8e4ea", "#f2e8c8")
    b += hill(470, "#9ab07a", 4, 14) + hill(520, "#7a9a5a", 9, 14)
    b += rect(0, 580, W, 320, "#8a7a56") + vgrad(0, 580, W, 320, "#9a8a62", "#6a5a3c")
    b += birch(1480, 650, 460) + birch(1380, 640, 380)
    # the house front with the porch
    b += rect(150, 190, 900, 460, "#c4a878") + rect(150, 190, 900, 20, "#8a6a46") + path("M120 192 L600 70 L1080 192 Z", "#6a4a38")
    for wx in (210, 380, 780, 930):
        b += rect(wx, 300, 90, 130, "#5a6a7a") + line(wx + 45, 300, wx + 45, 430, "#c4a878", 6) + line(wx, 365, wx + 90, 365, "#c4a878", 6) + rect(wx - 10, 292, 110, 10, "#e8dcc0")
    b += rect(540, 330, 170, 320, "#4a3224") + rect(552, 342, 146, 296, "#6a4a34")
    b += rect(500, 620, 250, 22, "#8a7a64") + rect(480, 650, 290, 22, "#9a8a74") + rect(500, 330, 12, 290, "#5a4228") + rect(738, 330, 12, 290, "#5a4228") + rect(480, 322, 290, 14, "#5a4228")
    b += fyodor(640, 622, 1.55, 1, coat="#6a3a3a", arm=[(22, 62), (62, 90)])
    # tarantas with horses, Ivan seated
    b += horse(1180, 770, .8, -1, "#7a4a2a") + horse(1010, 790, .8, -1, "#3a2a22")
    b += wagon(760, 800, 1.15, 1)
    b += ivan(790, 815, 1.2, 1, sit=True, coat="#33323e")
    b += peasant(950, 835, 1.3, 1, sit=True)
    b += tufts(8, 800, 890, 12, "#6a7a3a")
    return b

# 3 -------------------------------------------- 6.I opener: Zosima's cell with the guests
def cell_visitors():
    b = rect(0, 0, W, 700, "#8a6a44") + "".join(rect(x, 0, 5, 700, "#6a4a2c", 0, op(.5)) for x in range(0, W, 60))
    b += vgrad(0, 640, W, 260, "#4a3220", "#1c120c") + rect(0, 630, W, 18, "#2a1a10")
    b += window(100, 120, 260, 330, ("#cfe4f2", "#f4ecc8"), rain=False, curtain=None, seed=9)
    b += glow(230, 280, 520, "#fff0b8", .35)
    b += icon_corner(1080, 270, 2.0) + icon_corner(1330, 300, 1.4)
    b += rect(430, 560, 250, 90, "#d8cfba", 6) + rect(430, 540, 250, 28, "#e8e2d0", 8) + rect(1400, 540, 150, 22, "#6a4a2c", 4) + rect(1410, 560, 12, 80, "#3a281a") + rect(1530, 560, 12, 80, "#3a281a")
    b += rug(800, 800, 520, "#6a2a2c")
    # elder in armchair
    b += rect(780, 520, 150, 20, "#5a3a22", 5) + rect(770, 380, 24, 150, "#5a3a22", 6) + rect(930, 520, 14, 110, "#3a281a") + rect(780, 540, 14, 100, "#3a281a")
    b += zosima(850, 690, 1.65, 1, sit=True, arm=[(24, 56), (60, 88)])
    b += alyosha(560, 800, 1.7, 1, tilt=8, arm=[(10, 70), (18, 116)])
    b += paissy(1180, 760, 1.7, -1)
    b += monk(1090, 790, 1.6, -1)
    b += peasant_woman(1360, 800, 1.55, -1)
    b += peasant_woman(1470, 810, 1.45, -1)
    b += monk(420, 770, 1.5, 1)
    return b

# 4 -------------------------------------------- the dawn duel in the grove
def duel_dawn():
    b = vgrad(0, 0, W, 600, "#9fb0bc", "#e8d4c0", "#f6d9a8")
    b += glow(800, 520, 520, "#fff0c0", .5)
    b += hill(480, "#9aaa9a", 2, 16) + hill(540, "#7a9078", 6, 14)
    b += rect(0, 600, W, 300, "#6a8a54") + vgrad(0, 600, W, 300, "#7a9a5c", "#445e38")
    for bx, h in ((80, 560), (220, 470), (1380, 560), (1520, 480), (1290, 420)):
        b += birch(bx, 700, h)
    for i in range(4):
        b += rect(0, 560 + i * 36, W, 50, "#f4efe0", 0, op(".16"))
    b += tufts(3, 700, 880, 24, "#3a5a30")
    # the opponent at the left (facing right), young Zosima in officer's coat at the right
    b += gentleman(470, 770, 1.7, 1, coat="#2a3a5a", arm=[(20, 50), (60, 70)])
    b += man(1130, 770, 1.7, -1, coat="#3a4a3a", hair="#6a4a2c", arm=[(8, 60), (-10, 112)], arm2=[(-6, 40), (30, 6)])
    # the seconds and a carriage far off
    b += official(830, 700, 1.0, 1) + gentleman(930, 704, 1.0, -1, coat="#3a3a3a")
    b += wagon(1450, 660, .7, -1)
    # a line of paces
    for k in range(8):
        b += ell(560 + k * 70, 790, 8, 3, "#3a3020", op(.5))
    return b

# 5 -------------------------------------------- the mysterious visitor at night
def night_visitor():
    b = rect(0, 0, W, 660, "#3a2a24") + "".join(rect(x, 0, 6, 660, "#2a1c16", 0, op(.5)) for x in range(0, W, 80))
    b += vgrad(0, 640, W, 260, "#2a1a12", "#0e0806") + rect(0, 630, W, 14, "#1c120c")
    b += window(1200, 130, 220, 300, ("#0c1424", "#1c2a44"), rain=False, curtain="#4a2028", garden=False)
    b += circ(1320, 220, 20, "#f4efd8") + circ(1330, 214, 18, "#1c2a44")
    b += frame(180, 160, 190, 250, "#3a3a4a") + icon_corner(640, 330, 1.15)
    b += table(800, 560, 520, 170, "#4a2a30")
    b += lamp(800, 560, 1.3, "#d89a4a")
    b += book_(940, 556)
    b += man(520, 800, 1.8, 1, coat="#2a3a5a", hair="#6a4a2c", sit=True, seat="#4a3220", arm=[(30, 50), (80, 70)])
    b += gentleman(1090, 800, 1.8, -1, coat="#2a2630", sit=True, seat="#4a3220", arm=[(20, 70), (-30, 90)])
    b += glow(800, 520, 600, "#ffb24a", .22)
    return b

def book_(x, y):
    return rect(x - 50, y - 12, 100, 14, "#6a2a2a", 3) + rect(x - 46, y - 18, 92, 8, "#efe6d2", 2) + circ(x - 20, y - 24, 3, GOLD)

# 6 -------------------------------------------- Zosima visits his old orderly Afanasy
def orderly_hut():
    b = rect(0, 0, W, 680, "#a47a50") + "".join(rect(0, y, W, 4, "#7a5636", 0, op(.5)) for y in range(60, 680, 70))
    b += vgrad(0, 660, W, 240, "#5a3a24", "#2a1a10")
    b += window(120, 150, 240, 250, ("#bcd8ea", "#f0e4c0"), rain=False, curtain=None, seed=4)
    b += icon_corner(820, 250, 1.2)
    b += rect(1200, 260, 330, 380, "#d8d0bc") + rect(1200, 250, 330, 20, "#b0a890") + rect(1330, 440, 90, 120, "#2a1c14", 8)  # the stove
    b += table(640, 590, 520, 180, "#efe6d2")
    b += samovar(560, 568, 1.1) + cup(700, 568, 1.0) + cup(780, 572, 1.0) + plate(880, 574, "#c8903c", .9)
    b += glow(560, 480, 420, "#ffe0a0", .3)
    b += zosima(860, 800, 1.7, 1, coat="#1e1a1e", arm=[(24, 56), (50, 86)])
    b += peasant(430, 800, 1.7, 1, tilt=10, coat="#6a5a46", arm=[(16, 70), (30, 120)])
    b += peasant_woman(1110, 800, 1.6, -1)
    b += child(1020, 810, 1.1, -1)
    return b

# 7 -------------------------------------------- 7.I opener: the elder's coffin at night
def coffin_night():
    b = rect(0, 0, W, 680, "#2c2420") + "".join(rect(x, 0, 5, 680, "#1c1612", 0, op(.5)) for x in range(0, W, 64))
    b += vgrad(0, 640, W, 260, "#201610", "#0a0604") + rect(0, 630, W, 14, "#120c08")
    b += icon_corner(800, 300, 2.1) + icon_corner(500, 320, 1.3) + icon_corner(1120, 320, 1.3)
    # the coffin on trestles, dark cloth, wooden cross
    b += rect(520, 560, 560, 70, "#4a3a2c") + rect(540, 630, 14, 150, "#2a1c12") + rect(1046, 630, 14, 150, "#2a1c12")
    b += path("M520 560 L1080 560 L1060 506 L540 506 Z", "#2a1c1c") + rect(520, 556, 560, 12, "#6a5236") + path("M530 508 L1070 508 L1060 480 L540 480 Z", "#1e1414")
    b += rect(792, 480, 16, 90, "#c79a4a") + rect(770, 506, 60, 12, "#c79a4a")
    for cx in (330, 470, 1130, 1270):
        b += candle(cx, 720, 1.5) if cx in (470, 1130) else candle(cx, 700, 1.3)
    b += glow(800, 560, 700, "#ffc873", .2)
    # monks: Paissy reading at the head, others bowed
    b += paissy(430, 790, 1.8, 1, arm=[(26, 50), (70, 60)])
    b += monk(1210, 790, 1.7, -1) + monk(1330, 800, 1.6, -1) + monk(250, 800, 1.6, 1)
    b += alyosha(1000, 840, 1.5, -1, sit=False, tilt=10, arm=[(10, 70), (30, 100)])
    return b

# 8 -------------------------------------------- Father Ferapont on the steps of the cell
def ferapont_steps():
    b = vgrad(0, 0, W, 560, "#2a3050", "#8a5a6a", "#f0a860")
    b += glow(1100, 480, 420, "#ffb878", .5)
    b += hill(470, "#3a3a4a", 3, 18) + hill(520, "#2a2a34", 8, 14)
    b += rect(0, 600, W, 300, "#4a4030") + vgrad(0, 600, W, 300, "#54482e", "#26200e")
    for tx, h in ((100, 520), (260, 430), (1500, 520)):
        b += tree(tx, 640, h, "#2a1c14", ("#2a3a24", "#34442a", "#222e1c"), seed=int(tx))
    # the wooden cell building with the porch
    b += rect(560, 240, 640, 400, "#7a5a3a") + path("M520 244 L880 120 L1240 244 Z", "#3a2a22") + rect(560, 630, 640, 14, "#3a2a1c")
    b += rect(620, 330, 100, 130, "#ffc873") + glow(670, 400, 190, "#ffc873", .4) + line(670, 330, 670, 460, "#5a4228", 6) + rect(1040, 330, 100, 130, "#ffc873") + glow(1090, 400, 190, "#ffc873", .4) + line(1090, 330, 1090, 460, "#5a4228", 6)
    b += rect(820, 380, 120, 260, "#2a1c14") + rect(830, 392, 100, 248, "#ffd890", 0, op(.6))
    b += rect(780, 640, 200, 20, "#6a5a44") + rect(760, 660, 240, 20, "#7a6a54")
    b += paissy(900, 640, 1.5, -1) 
    b += ferapont(660, 760, 2.0, 1, arm=[(10, 40), (50, 20)], arm2=[(30, 50), (80, 30)])
    b += monk(1090, 790, 1.7, -1) + monk(1210, 800, 1.6, -1) + monk(1320, 790, 1.5, -1)
    return b

ITEMS = [
 dict(name="k04_ivan_gate_smerdyakov", fn=ivan_gate, part="5.VI", para=1, alt="At dusk Ivan walks home to the wooden gate where the footman Smerdyakov sits on a bench, a lit window in the house beyond.",
      focus=[[0.5,0.55],[0.42,0.78],[0.42,0.7]], fx=None, fig={"caption": "Ivan and Smerdyakov at the gate", "caption_ru": "Иван и Смердяков у ворот"}, art_part=False),
 dict(name="k04_fyodor_ivan_departure", fn=departure, part="5.VII", para=13, alt="In the morning Fyodor Pavlovitch in a dressing-gown stands on the porch while Ivan sits in the tarantas with the horses ready.",
      focus=[[0.5,0.55],[0.4,0.7],[0.62,0.9]], fx=None, fig=None, art_part=False),
 dict(name="k04_zosima_cell_visitors", fn=cell_visitors, part="6.I", para=1, alt="In his sunlit cell the frail elder Zosima sits in an armchair among monks and visitors while Alyosha bows before him.",
      focus=[[0.5,0.55],[0.53,0.75],[0.35,0.8]], fx=None, fig=None, art_part=True),
 dict(name="k04_duel_dawn", fn=duel_dawn, part="6.II", para=4, alt="At misty dawn in a birch grove two officers face each other at the duel, the seconds standing aside.",
      focus=[[0.5,0.6],[0.3,0.85],[0.7,0.85]], fx=None, fig={"caption": "The duel at dawn", "caption_ru": "Поединок на рассвете"}, art_part=False),
 dict(name="k04_night_visitor", fn=night_visitor, part="6.II", para=18, alt="By a lamp at night the young officer and the mysterious visitor sit at a table with a closed Gospel between them.",
      focus=[[0.5,0.6],[0.5,0.62],[0.7,0.85]], fx="flicker", fig={"caption": "The mysterious visitor", "caption_ru": "Таинственный посетитель"}, art_part=False),
 dict(name="k04_orderly_hut", fn=orderly_hut, part="6.III", para=5, alt="The monk Zosima is welcomed in a peasant hut by his old orderly Afanasy and his wife, with a samovar on the table.",
      focus=[[0.5,0.6],[0.38,0.65],[0.55,0.9]], fx=None, fig=None, art_part=False),
 dict(name="k04_zosima_coffin", fn=coffin_night, part="7.I", para=1, alt="At night in the cell the elder's coffin lies on trestles among candles, with Father Paissy and the monks keeping vigil.",
      focus=[[0.5,0.6],[0.27,0.8],[0.5,0.45]], fx="flicker", fig=None, art_part=True),
 dict(name="k04_ferapont_cell", fn=ferapont_steps, part="7.I", para=8, alt="At sunset the gaunt Father Ferapont crosses the air before the lit door of the cell while monks and Father Paissy watch.",
      focus=[[0.5,0.55],[0.4,0.85],[0.56,0.5]], fx=None, fig={"caption": "Father Ferapont at the cell", "caption_ru": "Отец Ферапонт у кельи"}, art_part=False),
]
if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_k04.json", "w"), ensure_ascii=False, indent=1)

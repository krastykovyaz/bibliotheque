#!/usr/bin/env python3
"""Demons, pictures d02: chapters 1.III and 1.IV (Kirillov's first visit, Liputin's tale, Liza on horseback, Kirillov's tea, the gate and lantern,
the Drozdov drawing-room, Shatov's attic, the Lebyadkins' lodging, the cathedral). Run: python3 make_art_d02.py"""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *


# ------------------------------------------------------------------ local helpers
def chair_(x, y, s=1.0, col="#4a2e1c", flip=1):
    return g(rect(-40, -100, 80, 14, col, 5) + rect(-38, -86, 10, 86, col) + rect(28, -86, 10, 86, col) + rect(-42, -210, 12, 122, col, 5), x, y, s, flip)


def sofa_(x, y, s=1.0, w=420, col="#4a3a2e"):
    b = rect(-w / 2, -250, w, 190, col, 20) + rect(-w / 2 - 26, -150, 60, 150, col, 18) + rect(w / 2 - 34, -150, 60, 150, col, 18) + rect(-w / 2 + 24, -104, w - 48, 104, "#5c4838", 14)
    b += rect(-w / 2 + 40, -230, w - 80, 110, "#00000022", 14)
    return g(b, x, y, s)


def floor_rug(x, y, rx, col, edge="#d8b060"):
    return ell(x, y, rx, rx * .13, col) + ell(x, y, rx * .85, rx * .1, "none", f'stroke="{edge}" stroke-width="4" opacity=".6"')


def icon_lamp(x, y, s=1.0, red=True):
    """A small icon with its red lamp hanging before it; (x, y) = icon top-left."""
    b = rect(0, 0, 150 * s, 200 * s, "#b88a3a", 8) + rect(12 * s, 12 * s, 126 * s, 176 * s, "#5a3a22") + circ(75 * s, 70 * s, 26 * s, "#d8b090") + circ(75 * s, 70 * s, 36 * s, "none", f'stroke="{GOLD}" stroke-width="3"')
    b += path(f"M{30*s} {188*s} C{40*s} {110*s} {110*s} {110*s} {120*s} {188*s} Z", "#2a3a6a")
    lx, ly = 75 * s, -30 * s
    b += line(lx, -90 * s, lx, ly - 18 * s, "#8a6a30", 3) + path(f"M{lx-16*s} {ly-18*s} L{lx+16*s} {ly-18*s} L{lx+10*s} {ly+14*s} L{lx-10*s} {ly+14*s} Z", "#b0262e") + circ(lx, ly, 6 * s, "#ffd070")
    return glow(x + lx, y + ly, 260 * s, "#ff6a40", .5) + g(b, x, y)


def man_(x, y, s=1.0, flip=1, coat="#4a3c30", hair="#4a3a2c", **k):
    """The narrator, Anton Lavrentyevitch G-v: a decent young clerk."""
    k.setdefault("style", "short")
    return man(x, y, s, flip, coat=coat, hair=hair, **k)


def teapot(x, y, s=1.0, col="#e8e2d2", big=False):
    k = 1.25 if big else 1.0
    b = ell(0, 0, 44 * k, 10, "#00000030") + path("M-40 -6 C-50 -50 -30 -78 0 -78 C30 -78 50 -50 40 -6 Z", col) + rect(-14, -92, 28, 16, col, 6) + circ(0, -96, 7, "#c8b890")
    b += path("M38 -50 q30 -4 30 -30 q0 -14 -14 -14", "none", col, 8) + path("M-38 -46 q-24 2 -34 -14", "none", col, 9) + path("M-40 -6 C-50 -50 -30 -78 0 -78", "none", "#00000018", 6)
    return g(b, x, y, s * k)


def lantern(x, y, s=1.0, glow_r=380):
    b = path("M-16 -14 L16 -14 L22 36 L-22 36 Z", "#2a2a2c") + rect(-12, -2, 24, 30, "#ffd890") + circ(0, -20, 7, "none", 'stroke="#2a2a2c" stroke-width="5"') + rect(-24, 34, 48, 8, "#2a2a2c", 3)
    return glow(x, y + 12 * s, glow_r * s, "#ffcf70", .75) + g(b, x, y, s)


def candlestick(x, y, s=1.0):
    return glow(x, y - 70 * s, 160 * s, "#ffd27a", .65) + g(path("M-26 0 L26 0 L14 -12 L-14 -12 Z", "#3a3a3e") + rect(-5, -48, 10, 38, "#3a3a3e") + rect(-8, -88, 16, 44, "#efe6cf") + path("M0 -112 C10 -98 6 -90 0 -88 C-6 -90 -10 -98 0 -112 Z", "#ffd04a"), x, y, s)


def dog_(x, y, s=1.0, flip=1, col="#d8d2c4"):
    b = ell(0, -26, 36, 18, col) + circ(30, -40, 14, col) + ell(40, -36, 8, 5, col) + path("M-30 -30 q-16 -10 -14 -26", "none", col, 6)
    b += line(-16, -12, -16, 0, col, 6) + line(18, -12, 18, 0, col, 6) + circ(34, -44, 2.4, INK)
    return g(b, x, y, s, flip)


def brick_wall(col, seed=7, fy=660):
    r = R(seed)
    b = rect(0, 0, W, fy, col)
    for _ in range(26):
        b += ell(r.uniform(0, W), r.uniform(40, fy - 40), r.uniform(60, 160), r.uniform(26, 70), r.choice(["#00000018", "#ffffff10"]))
    return b


def riding_liza(x, y, s, flip, horse_col="#5a3a26", **k):
    """Liza in a dark-green riding habit side-saddle on a horse; (x, y) = horse feet centre."""
    hs = s
    b = horse(x, y, hs, flip, horse_col)
    ry = y - 200 * hs + 108 * hs * .9
    b += liza(x - flip * 8 * hs, ry, hs * .9, flip, sit=True, dress="#2c4a3e", **k)
    return b


# ------------------------------------------------------------------ 1. Kirillov's first call
def kirillov_call():
    b = wall("#6a5a44", "#5c4c38", "#4a3224", 640)
    b += shelves_books(1180, 150, 380, 420)
    b += window(110, 130, 330, 300, sky=("#b9cfdf", "#e9e6d4"), rain=False, curtain="#7a3a3a")
    b += floor_rug(800, 800, 520, "#7a2c30")
    b += sofa_(790, 770, 1.55, 460, "#4a3a2e")
    # the hat and stick flung on the sofa
    b += ell(960, 575, 52, 16, "#1c1a1e") + rect(930, 540, 60, 36, "#1c1a1e", 8) + line(870, 590, 1000, 520, "#6a4a2c", 8)
    b += kirillov(770, 780, 1.55, 1, sit=True)
    b += liputin(340, 850, 1.6, 1, arm=[(18, 62), (48, 80)])
    b += stepan(1130, 870, 1.7, -1, arm=[(12, 60), (10, 36)], arm2=[(10, 64), (-6, 40)])
    return b


def shelves_books(x, y, w, h, seed=2):
    r = R(seed)
    b = rect(x, y, w, h, "#3a281c")
    rows = 4
    for k in range(rows):
        yy = y + (k + 1) * h / rows
        b += rect(x, yy - 10, w, 12, "#6a4a2c")
        cx = x + 14
        while cx < x + w - 40:
            bw, bh = r.uniform(18, 34), r.uniform(60, 96)
            b += rect(cx, yy - 10 - bh, bw, bh, r.choice(["#8a3a2c", "#3a4a6a", "#8a7a5a", "#4a5a3a", "#a89870", "#6a3a52"]), 2)
            cx += bw + 3
    return b


# ------------------------------------------------------------------ 2. Liputin tells of Varvara's summons
def liputin_tale():
    b = wall("#8a5a54", "#7a4a46", "#5a3a2a", 640)
    b += window(1010, 120, 340, 340, sky=("#9fb4c6", "#e0dcc8"), rain=False, curtain="#5a2a3e")
    b += rect(150, 160, 190, 250, GOLD, 6) + rect(164, 174, 162, 222, "#3a3028") + ell(245, 280, 50, 62, "#a8845c") + path("M180 396 C190 330 300 330 310 396 Z", "#2c2830")
    b += floor_rug(800, 810, 600, "#2e3a5a")
    # the big armchair and a round table with a lamp
    b += chair_(520, 820, 2.0, "#5a2e34")
    b += table(1120, 600, 220, 220, cloth="#7a2e3a") + lamp(1120, 600, 1.0, "#d8a050", True)
    b += varvara(520, 820, 1.75, 1, sit=True, arm=[(20, 60), (60, 90)])
    b += liputin(1000, 850, 1.55, -1, arm=[(18, 60), (-4, 84)], arm2=[(10, 66), (4, 90)], tilt=4)
    return b


# ------------------------------------------------------------------ 3. Liza rides up to Stepan Trofimovitch
def liza_horse():
    b = vgrad(0, 0, W, 600, "#9fc0dc", "#dbe4e6", "#f2e8cc")
    b += hill(500, "#9ab0a0", 3, 16) + hill(540, "#a8b890", 7, 12)
    # a street of small wooden houses and fences
    for hx, col in ((130, "#d9cdb0"), (520, "#c8b890"), (1450, "#e0d4b4")):
        b += house(hx, 590, .78, col, "#7a4a3a")
    b += rect(0, 560, W, 20, "#6a4a32") + "".join(rect(x, 480, 18, 100, "#8a6a42") for x in range(10, W, 70)) + rect(0, 505, W, 10, "#7a5a36") + rect(0, 545, W, 10, "#7a5a36")
    b += tree(260, 600, 330, leaf=("#6a8a44", "#7a9a4c", "#58783c"), seed=4) + tree(1280, 600, 300, leaf=("#6a8a44", "#7a9a4c", "#58783c"), seed=8)
    b += rect(0, 590, W, 310, "#b09a70") + tufts(2, 600, 640, 20, "#6a7a44") + "".join(ell(300 + i * 230, 690 + (i % 3) * 60, 90, 10, "#9a845c") for i in range(6))
    b += ell(800, 870, 640, 30, "#00000022")
    b += riding_liza(1020, 830, 1.35, -1, horse_col="#5a3a26", arm=[(30, 40), (70, 74)])
    b += mavriky(1500, 840, 1.3, -1) if False else ""
    mhs = .95
    b += horse(1465, 735, mhs, -1, "#2a2420") + mavriky(1460, 735 - 105 * mhs, mhs * .98, -1, sit=True)
    b += stepan(560, 850, 1.7, 1, arm=[(26, 40), (66, 28)], arm2=[(10, 60), (-2, 106)], tilt=6)
    b += man_(330, 860, 1.6, 1)
    return b


# ------------------------------------------------------------------ 4. Kirillov's lodge: tea at night
def kirillov_tea():
    b = wall("#4a3a2e", "#3e3024", "#2e1e16", 650)
    b += icon_lamp(120, 120, 1.2) + glow(800, 400, 700, "#ffb860", .18)
    b += rect(1180, 150, 260, 380, "#2a2020", 6) + line(1310, 150, 1310, 530, "#1a1214", 8) + line(1180, 340, 1440, 340, "#1a1214", 8) + vgrad(1196, 166, 228, 350, "#1a2038", "#2a3050")
    b += rect(1196, 440, 228, 76, "#00000044")
    b += floor_rug(800, 830, 520, "#5a2a2c", "#b88a40")
    # a big deal table with tea things
    b += rect(430, 600, 740, 28, "#a8845c", 4) + rect(450, 628, 30, 220, "#7a5a38") + rect(1120, 628, 30, 220, "#7a5a38")
    b += candlestick(780, 600, 1.15) + teapot(950, 600, 1.1, "#e6dcc8", big=True) + teapot(620, 600, .8, "#d8cfba")
    b += cup(540, 600, 1.1) + cup(1060, 600, 1.1) + plate(1010, 604, "#c89048", .7) + ell(700, 600, 34, 10, "#e8e2d4") + "".join(rect(690 + i * 10, 584, 8, 8, "#f6f1e4") for i in range(3))
    # a leather ball on the floor
    b += circ(300, 842, 24, "#7a2a2a") + path("M284 832 q16 -14 32 0", "none", "#a85a4a", 3)
    b += chair_(380, 850, 1.7, "#5a3a24") + chair_(1210, 850, 1.7, "#5a3a24", -1)
    b += man_(360, 850, 1.6, 1, sit=True, coat="#5a4a3a")
    b += kirillov(1230, 850, 1.65, -1, sit=True)
    return b


# ------------------------------------------------------------------ 5. The gate at night: lantern, Lebyadkin
def gate_lantern():
    b = vgrad(0, 0, W, 600, "#10162a", "#1c2440", "#3a3a52")
    b += "".join(circ(r_[0], r_[1], r_[2], "#e8e6d8", op(.7)) for r_ in ((120, 80, 2), (400, 150, 2), (700, 60, 2.4), (1000, 110, 2), (1300, 70, 2.4), (1480, 170, 2), (880, 200, 2)))
    b += hill(520, "#161a2a", 3, 20)
    # the old tavern house behind, one yellow window, and the lodge
    b += house(1120, 600, 1.0, "#3a3640", "#1c1c28", True)[0:0] + house(1180, 610, 1.1, "#4a4448", "#202030", True)
    b += rect(0, 560, W, 340, "#2a2a30") + "".join(line(x, 600, x - 90, 900, "#1c1c22", 3) for x in range(0, W, 120))
    # the fence and the high barrier across the gateway
    b += rect(0, 440, 520, 200, "#2a1e16") + "".join(rect(x, 430, 40, 210, "#3a2a1e") + line(x, 430, x, 640, "#1a120e", 3) for x in range(0, 520, 42))
    b += rect(1080, 440, 520, 200, "#2a1e16") + "".join(rect(x, 430, 40, 210, "#3a2a1e") + line(x, 430, x, 640, "#1a120e", 3) for x in range(1080, 1600, 42))
    b += rect(500, 330, 50, 330, "#4a3424") + rect(1050, 330, 50, 330, "#4a3424") + rect(500, 330, 600, 28, "#4a3424")
    b += rect(540, 600, 520, 48, "#5a4028") + rect(540, 628, 520, 8, "#00000040")
    b += rect(0, 640, W, 260, "#1c1c22", e=op(.0))
    b += glow(560, 700, 520, "#ffcf70", .35)
    b += lebyadkin(860, 900, 2.1, 1, arm=[(46, 14), (80, -46)], arm2=[(18, 56), (36, 96)])
    b += liputin(1200, 900, 1.45, -1, arm=[(18, 60), (4, 86)])
    b += man_(1360, 900, 1.5, -1, coat="#3e3a34", arm=[(14, 62), (-6, 78)])
    b += kirillov(430, 900, 1.75, 1, arm=[(26, 40), (66, 12)])
    b += lantern(520, 790, 1.4, 420)
    return b


# ------------------------------------------------------------------ 6. Liza, her mother and the waltz
def drozdov_room():
    b = wall("#b8a888", "#a89878", "#6a4a34", 650)
    b += window(1090, 110, 320, 330, sky=("#bcd0de", "#eee8d4"), rain=False, curtain="#6a3a4a")
    b += frame(130, 130, 200, 250, "#5a6a58")
    b += rug(800, 820, 640, "#6a2a38")
    b += piano(640, 800, 1.55)
    b += chair_(300, 840, 1.5, "#4a2e1c") + liza(300, 840, 1.55, 1, sit=True, dress="#e4dccb", arm=[(30, 56), (70, 80)])
    b += chair_(1220, 840, 2.0, "#6a3a3a", -1) + woman(1220, 838, 1.5, -1, sit=True, dress="#4a3a58", hair="#b8b2a8", style="bun", wide=1.3, arm=[(10, 50), (-12, 24)])
    b += dog_(1070, 866, 1.4, -1)
    b += mavriky(930, 880, 1.65, 1)
    b += shatov(1510, 890, 1.75, -1)
    b += table(1230, 640, 120, 120, cloth="#7a5a3a")[0:0]
    return b


# ------------------------------------------------------------------ 7. Shatov's attic
def shatov_attic():
    b = rect(0, 0, W, H, "#2a2018")
    # sloping roof planks
    b += path("M0 0 L1600 0 L1600 220 L0 420 Z", "#201610") + "".join(line(0, 40 + i * 52, 1600, 30 + i * 52 - i * 10, "#120c08", 4, op(.7)) for i in range(5))
    b += "".join(line(x, 0, x - 120, 430 - x * .12, "#3a2a1c", 18) for x in (200, 700, 1200))
    b += rect(0, 420, W, 240, "#4a3828") + "".join(rect(0, 420 + i * 40, W, 3, "#00000030") for i in range(6))
    b += vgrad(0, 660, W, 240, "#3a2818", "#150d08") + "".join(line(800 + (x - 800) * .5, 660, x, H, "#000", 3, op(.3)) for x in range(-400, 2000, 140))
    # small dormer window with night
    b += rect(1180, 220, 220, 260, "#201610", 4) + vgrad(1194, 234, 192, 232, "#10162a", "#242a44") + line(1290, 234, 1290, 466, "#201610", 8) + circ(1340, 280, 3, "#e8e6d8")
    # limewood writing table, books, newspapers, the candle
    b += rect(430, 640, 460, 24, "#c9b890", 4) + rect(450, 664, 24, 190, "#a89870") + rect(846, 664, 24, 190, "#a89870")
    b += "".join(rect(480 + i * 46, 600 - (i % 3) * 8, 40, 40 + (i % 3) * 8, c, 2) for i, c in enumerate(["#8a3a2c", "#3a4a6a", "#4a5a3a", "#a89870", "#6a3a52", "#8a3a2c"]))
    b += rect(780, 626, 70, 14, "#e6e0cc", 2) + rect(790, 612, 70, 14, "#d8d2bc", 2)
    b += candlestick(650, 640, 1.4) + glow(680, 480, 640, "#ffb860", .25)
    # books piled on the floor and a narrow bed
    b += "".join(rect(120 + (i % 2) * 8, 790 - i * 24, 120 - (i % 3) * 10, 22, c, 2) for i, c in enumerate(["#6a3a2c", "#3a4a5a", "#8a7a5a", "#4a5a3a"]))
    b += rect(1050, 700, 400, 40, "#3a2a1c", 4) + rect(1060, 660, 380, 50, "#5a4a3a", 12) + rect(1060, 740, 16, 120, "#3a2a1c") + rect(1424, 740, 16, 120, "#3a2a1c")
    b += chair_(1000, 880, 1.7, "#4a2e1c", -1) + shatov(1000, 880, 1.75, -1, sit=True, arm=[(30, 76), (6, 112)], arm2=[(20, 70), (-4, 112)])
    b += chair_(300, 880, 1.7, "#4a2e1c") + man_(300, 880, 1.65, 1, sit=True, coat="#4a3c30", arm=[(20, 70), (50, 96)])
    return b


# ------------------------------------------------------------------ 8. The Lebyadkins' lodging: Marya at her table
def lebyadkin_lodging():
    b = rect(0, 0, W, 660, "#4a4036")
    r = R(5)
    for _ in range(30):
        b += path(f"M{r.uniform(0, W):.0f} {r.uniform(0, 400):.0f} q{r.uniform(20, 70):.0f} {r.uniform(40, 120):.0f} {r.uniform(-30, 30):.0f} {r.uniform(80, 220):.0f} l-50 -10 z", r.choice(["#5a5044", "#3a3028", "#6a5c4a"]), e=op(.7))
    b += "".join(ell(r.uniform(0, W), r.uniform(0, 300), r.uniform(80, 200), r.uniform(20, 60), "#00000030") for _ in range(8))
    b += vgrad(0, 660, W, 240, "#3a2c20", "#150e0a") + "".join(line(800 + (x - 800) * .5, 660, x, H, "#000", 3, op(.3)) for x in range(-400, 2000, 140))
    # iron bedstead with chintz quilt in the corner
    b += rect(1180, 470, 340, 24, "#2a2a30") + rect(1180, 380, 14, 280, "#2a2a30") + rect(1506, 420, 14, 240, "#2a2a30") + rect(1196, 500, 310, 80, "#7a5a54", 10) + path("M1196 500 C1300 470 1440 470 1506 500 L1506 580 L1196 580 Z", "#8a4a4a")
    b += rect(1200, 580, 14, 90, "#2a2a30") + rect(1490, 580, 14, 90, "#2a2a30")
    # kitchen table and bench, with candle, looking-glass, cards, songbook, bread
    b += rect(430, 600, 620, 22, "#8a7456", 4) + rect(450, 622, 24, 230, "#6a5a42") + rect(1000, 622, 24, 230, "#6a5a42") + rect(400, 740, 700, 18, "#5a4a36", 4) + rect(380, 700, 200, 16, "#6a5a42")
    b += glow(720, 520, 700, "#ffb860", .3)
    b += candlestick(560, 600, 1.2) + rect(640, 560, 70, 90, "#8a7a62", 4) + rect(648, 568, 54, 74, "#9fb0b8") + rect(740, 594, 90, 8, "#e6dfcd", 2) + rect(748, 586, 90, 8, "#d8d0bc", 2) + rect(880, 580, 60, 22, "#a89060", 6) + ell(900, 576, 22, 10, "#efe6d2")
    b += marya(780, 860, 1.7, -1, sit=True, arm=[(24, 70), (50, 94)])
    # huge wet rag and an old shoe on the floor, in front
    b += ell(330, 860, 190, 22, "#26201a") + ell(300, 852, 150, 14, "#3a3028") + path("M520 880 C500 850 560 840 600 860 L620 880 Z", "#2a1c14") + ell(560, 884, 60, 10, "#00000044")
    # Shatov and the narrator in the doorway, small and dark
    b += rect(60, 80, 12, 580, "#201a16") + rect(300, 80, 12, 580, "#201a16") + rect(60, 70, 252, 16, "#201a16")
    b += shatov(140, 660, 1.2, 1, coat="#3a2e26") + man_(230, 660, 1.15, 1, coat="#3a3430")
    return b


# ------------------------------------------------------------------ 9. The cathedral: Varvara Petrovna at the service
def cathedral():
    b = vgrad(0, 0, W, 900, "#1c1a2e", "#3a3040", "#5a4a40")
    b += path("M0 0 L1600 0 L1600 150 Q800 250 0 150 Z", "#14122a")
    # pillars
    for px in (60, 460, 1140, 1540):
        b += rect(px - 38, 100, 76, 560, "#b8aa8e") + rect(px - 52, 80, 104, 30, "#9a8c6e") + rect(px - 52, 640, 104, 30, "#9a8c6e")
    # gilded iconostasis, centre
    b += rect(520, 210, 560, 450, "#7a5a22", 4)
    for row, (yy, n) in enumerate(((230, 5), (360, 5), (500, 4))):
        for i in range(n):
            iw = 100
            ix = 540 + i * (520 / n) + (520 / n - iw) / 2
            b += rect(ix, yy, iw, 110, "#c8a050", 6) + rect(ix + 8, yy + 8, iw - 16, 94, "#5a3a22") + circ(ix + iw / 2, yy + 40, 16, "#d8b090") + path(f"M{ix+14} {yy+98} C{ix+24} {yy+62} {ix+iw-24} {yy+62} {ix+iw-14} {yy+98} Z", "#2a3a6a" if (i + row) % 2 else "#7a2a32")
    b += rect(760, 396, 80, 250, "#4a3014") + path("M760 396 Q800 340 840 396 Z", "#c8a050")
    b += glow(800, 440, 600, "#ffc873", .45)
    b += rect(0, 660, W, 240, "#6a5a48") + "".join(line(0, 660 + i * 44, W, 660 + i * 44, "#00000028", 3) for i in range(6))
    # candle stands
    for cx_ in (330, 1270):
        b += glow(cx_, 590, 220, "#ffd27a", .6) + rect(cx_ - 4, 600, 8, 70, "#3a2a1c") + "".join(candle_s(cx_ + dx, 600 - (abs(dx) % 2) * 6) for dx in (-40, -20, 0, 20, 40))
    # priest at the ambo in gold vestments
    b += man(800, 700, 1.3, 1, coat="#c8a050", hair="#a8a49c", style="short", beard=("#a8a49c", 70), wide=1.2)
    # the crowd: many small figures, backs, in rows, ladies in bright colours
    r = R(11)
    cols_w = ["#b0384a", "#3a6aa8", "#c8a040", "#5a8a58", "#8a4a98", "#e0d8c8", "#d87a58", "#3a8a8a"]
    cols_m = ["#2a2a3a", "#3a3a2c", "#4a3a30", "#2c3a4a"]
    rows = [(700, .95, 14), (760, 1.15, 10), (850, 1.5, 7)]
    for ry, rs, n in rows:
        xs = sorted(r.uniform(80, 1520) for _ in range(n))
        for i, xx in enumerate(xs):
            if 540 < xx < 1060 or (xx < 600 and ry > 820): continue
            if r.random() < .68:
                b += woman(xx, ry, rs, r.choice([1, -1]), dress=r.choice(cols_w), hair=r.choice(["#3a2a20", "#6a4a30", "#c8a060", "#9a9a98"]), style=r.choice(["bun", "long", "scarf"]), wide=r.uniform(.95, 1.25))
            else:
                b += man(xx, ry, rs, r.choice([1, -1]), coat=r.choice(cols_m), hair=r.choice(["#2a1c18", "#5a3a24", "#a8a49c"]))
    # Varvara Petrovna, in black, at her place in the first row on the left, with a velvet cushion
    b += ell(380, 880, 110, 22, "#00000040") + rect(300, 856, 150, 26, "#8a2a38", 10) + rect(300, 846, 150, 16, "#a83a48", 8)
    b += varvara(280, 880, 1.9, 1, arm=[(20, 70), (46, 40)], arm2=[(10, 70), (30, 50)])
    return b


def candle_s(x, y):
    return rect(x - 3, y - 36, 6, 36, "#efe6cf") + path(f"M{x} {y-56} C{x+8} {y-44} {x+4} {y-38} {x} {y-37} C{x-4} {y-38} {x-8} {y-44} {x} {y-56} Z", "#ffd04a")


ITEMS = [
    dict(name="d02_kirillov_call", fn=kirillov_call, part="1.III", en=51,
         alt="Stepan Trofimovitch stands by his sofa as the engineer Kirillov sits stiffly on it and Liputin grins, in a book-lined room.",
         fig={"caption": "Kirillov calls on Stepan Trofimovitch", "caption_ru": "Кириллов в гостях у Степана Трофимовича"}, art_part=False),
    dict(name="d02_liputin_tale", fn=liputin_tale, part="1.III", en=130,
         alt="In a rich drawing-room Varvara Petrovna sits in a tall armchair in black while little Liputin bows before her.",
         fig={"caption": "Liputin tells of the summons", "caption_ru": "Липутин рассказывает о вызове"}, art_part=False),
    dict(name="d02_liza_horse", fn=liza_horse, part="1.III", en=174,
         alt="On a sunny street Liza in a green habit rides up on a horse, and Stepan Trofimovitch bows to her with the narrator behind him.",
         fig={"caption": "Liza rides up", "caption_ru": "Лиза подъезжает верхом"}, art_part=False),
    dict(name="d02_kirillov_tea", fn=kirillov_tea, part="1.III", en=229,
         alt="At night in a bare room with an icon lamp, Kirillov and the narrator sit at a deal table with a big teapot and a candle.",
         fig={"caption": "Tea at night with Kirillov", "caption_ru": "Ночной чай у Кириллова"}, art_part=False),
    dict(name="d02_gate_lantern", fn=gate_lantern, part="1.III", en=307,
         alt="At night in a dark yard a huge drunken captain Lebyadkin looms at the gate while Kirillov holds up a lantern and Liputin watches.",
         fig={"caption": "The captain at the gate", "caption_ru": "Капитан у ворот"}, art_part=False),
    dict(name="d02_drozdov_room", fn=drozdov_room, part="1.IV", en=1,
         alt="In the Drozdov drawing-room Liza sits at the piano, her old mother weeps in an armchair, Mavriky stands near and Shatov waits at the door.",
         fig={"caption": "The Drozdov drawing-room", "caption_ru": "В гостиной Дроздовых"}, art_part=False),
    dict(name="d02_shatov_attic", fn=shatov_attic, part="1.IV", en=145,
         alt="In a low attic lit by one candle, Shatov sits in a corner with his hands on his knees while the narrator sits opposite.",
         fig={"caption": "Shatov in his attic", "caption_ru": "Шатов в своей мансарде"}, art_part=False),
    dict(name="d02_lebyadkin_lodging", fn=lebyadkin_lodging, part="1.IV", en=199,
         alt="In a squalid smoke-stained room Marya Timofyevna sits alone at a deal table with a candle, cards and a little mirror, while two men look in at the door.",
         fig={"caption": "Marya Timofyevna alone", "caption_ru": "Марья Тимофеевна одна"}, art_part=False),
    dict(name="d02_cathedral", fn=cathedral, part="1.IV", en=306,
         alt="In the crowded cathedral, Varvara Petrovna in black stands before a velvet cushion among the ladies while the priest preaches before the gilded icons.",
         fig={"caption": "At the cathedral service", "caption_ru": "На службе в соборе"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it["fn"]()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_d02.json", "w"), ensure_ascii=False, indent=1)
    print(len(ITEMS), "pictures")

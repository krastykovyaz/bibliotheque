#!/usr/bin/env python3
"""Demons, pictures d04: Part Two, chapters 2.II-2.V. Run: python3 make_art_d04.py"""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

# ------------------------------------------------------------------ helpers
def sofa(x, y, w=380, col="#7a5a3a", back="#6a4a2c"):
    b = rect(x - w/2, y - 200, w, 120, back, 14) + rect(x - w/2 - 20, y - 130, 40, 130, col, 10) + rect(x + w/2 - 20, y - 130, 40, 130, col, 10)
    b += rect(x - w/2, y - 100, w, 70, col, 12) + rect(x - w/2 + 10, y - 30, 16, 30, "#2a1a14") + rect(x + w/2 - 26, y - 30, 16, 30, "#2a1a14")
    return b

def umbrella(x, y, s=1.0, col="#2a2a36"):
    b = path("M-150 0 C-130 -90 130 -90 150 0 C120 -14 100 -4 75 -14 C50 -2 25 -14 0 -6 C-25 -14 -50 -2 -75 -14 C-100 -4 -120 -14 -150 0 Z", col)
    b += line(0, -50, 0, 160, "#3a2a1c", 5) + path("M0 160 q0 18 -18 18", "none", "#3a2a1c", 5)
    return g(b, x, y, s)

def fence(x0, x1, y, col="#4a3a30", h=90, seed=3):
    r = R(seed); b = ""
    x = x0
    while x < x1:
        hh = h + r.uniform(-14, 14)
        b += rect(x, y - hh, 16, hh, col) + path(f"M{x} {y-hh} L{x+8} {y-hh-12} L{x+16} {y-hh} Z", col)
        x += 22
    return b + rect(x0, y - h * .65, x1 - x0, 8, col)

def hovel(x, y, s=1.0, wall_="#6a5a48", roof="#3a3430", lit=False):
    b = rect(-90, -90, 180, 90, wall_) + path("M-110 -88 L-60 -140 L60 -140 L110 -88 Z", roof) + rect(-24, -68, 32, 38, "#ffc873" if lit else "#2a2430") + rect(40, -60, 28, 60, "#2e2018")
    return g(b, x, y, s)

def birch(x, base, h, seed=1, leaf=("#c9a84a", "#b88a3a", "#d8b85a"), bare=False):
    r = R(seed)
    b = path(f"M{x-8} {base} L{x-4} {base-h*.85:.0f} L{x+4} {base-h*.85:.0f} L{x+8} {base} Z", "#e6e0d2")
    for _ in range(7):
        b += rect(x - 7, base - r.uniform(.05, .8) * h, r.uniform(7, 14), 5, "#2a2420")
    for _ in range(3):
        a = r.uniform(-1, 1)
        b += line(x, base - h * .6, x + a * h * .3, base - h * .95, "#d8d0c0", 4)
    if not bare:
        for _ in range(16):
            b += ell(x + r.uniform(-.2, .2) * h, base - h * .86 + r.uniform(-.2, .1) * h, r.uniform(.05, .1) * h, r.uniform(.03, .06) * h, r.choice(leaf), op(.85))
    return b

def bookshelf(x, y, w, h, seed=2):
    r = R(seed); b = rect(x, y, w, h, "#2e1c14") + rect(x + 8, y + 8, w - 16, h - 16, "#1c120e")
    rows = 4
    for k in range(rows):
        yy = y + 8 + (k + 1) * (h - 16) / rows
        xx = x + 14
        while xx < x + w - 24:
            bw = r.uniform(12, 24); bh = r.uniform(.55, .9) * (h - 16) / rows
            b += rect(xx, yy - bh, bw, bh, r.choice(["#6a2a2c", "#2a3a5a", "#5a4a2a", "#3a5a40", "#7a5a38", "#4a3a52"]), 2)
            xx += bw + 2
        b += rect(x + 8, yy, w - 16, 6, "#4a3020")
    return b

def book_open(x, y, s=1.0):
    return g(path("M-60 0 L0 -8 L60 0 L60 -14 L0 -22 L-60 -14 Z", "#efe6d2") + line(0, -22, 0, -8, "#8a6a40", 3) + path("M-48 -10 L-8 -15 M-48 -4 L-8 -9 M8 -15 L48 -10 M8 -9 L48 -4", "none", "#8a8070", 2), x, y, s)

def window_night(x, y, w, h):
    return window(x, y, w, h, sky=("#1c2236", "#2c3248"), rain=True, curtain=None, garden=False)

def vase_icon_lamp(x, y, s=1.0):
    """Icon corner with a small red lamp (x, y = icon bottom centre)."""
    b = rect(-40, -120, 80, 120, "#b88a3a", 5) + rect(-32, -112, 64, 104, "#5a3a22") + circ(0, -80, 14, "#d8b090") + path("M-26 -12 C-22 -50 22 -50 26 -12 Z", "#2a3a6a")
    b += line(0, -150, 0, -122, "#8a6a30", 3) + path("M-12 -150 L12 -150 L8 -128 L-8 -128 Z", "#b0262e") + circ(0, -139, 5, "#ffd070")
    return glow(x, y - 135 * s, 110 * s, "#ff6a40", .5) + g(b, x, y, s)

def cards(x, y, n=7, seed=4):
    r = R(seed); b = ""
    for i in range(n):
        a = r.uniform(-.25, .25)
        b += f'<g transform="translate({x+i*34+r.uniform(-4,4):.0f} {y+r.uniform(-6,6):.0f}) rotate({a*57:.0f})">' + rect(-12, -17, 24, 34, "#f4efe2", 2) + rect(-7, -10, 14, 8, "#b0262e") + "</g>"
    return b

def paper_sheet(x, y, a=0, s=1.0):
    return f'<g transform="translate({x} {y}) rotate({a}) scale({s})">' + rect(-22, -15, 44, 30, "#f1ece0", 2) + "</g>"

# ------------------------------------------------------------------ pictures
def p_fedka_umbrella():
    b = vgrad(0, 0, W, 560, "#141a2a", "#26324a", "#4a5870")
    # misty river
    b += rect(0, 420, W, 170, "#5a6a82") + vgrad(0, 400, W, 140, "#6a7a92", "#3a4660") + "".join(line(100 + i * 190, 470 + (i % 3) * 22, 240 + i * 190, 470 + (i % 3) * 22, "#8a9ab0", 3, op(.4)) for i in range(9))
    b += ell(800, 410, 900, 40, "#8a98ae", op(.45))
    # far bank with a few lit windows
    b += hill(420, "#1c2230", 3, 10) + "".join(rect(200 + i * 230, 412, 14, 12, "#ffc873") for i in (0, 2, 5))
    # mud bank and fences
    b += rect(0, 580, W, 320, "#2e2a2c") + vgrad(0, 580, W, 320, "#3a3430", "#1a1618")
    b += fence(0, 520, 640, "#3a2e28", 100, 5) + hovel(150, 640, 1.0, lit=True) + hovel(430, 650, .85)
    b += path("M300 900 C500 800 700 700 1000 640 L1600 640 L1600 900 Z", "#44382c", e=op(.9))
    for i, (px, py, pw) in enumerate(((620, 820, 150), (980, 760, 130), (1180, 700, 110), (330, 860, 110))):
        b += ell(px, py, pw, pw * .12, "#6a7a90", op(.7))
    b += rain(7, 160, .45)
    # figures
    b += glow(820, 560, 360, "#ffc873", .18)
    b += fedka(930, 840, 1.55, -1, arm=[(10, 60), (-6, 90)])
    b += stavrogin(790, 860, 1.8, 1, arm2=[(-4, 70), (30, 30)])
    b += umbrella(830, 215, 1.35, "#26222c")
    return b

def p_lebyadkin_room():
    b = wall("#8a7a5c", "#7a6a4c", "#4a3424", 640)
    b += window(110, 170, 200, 260, sky=("#141a2a", "#26324a"), rain=True, curtain=None, garden=False) + candle(210, 452, .9) + rect(150, 440, 120, 10, "#3a261c")
    b += vase_icon_lamp(1360, 330, 1.2) + rect(1120, 250, 200, 140, "#a89878", 2) + rect(1124, 254, 192, 132, "#9a8a6a")
    b += rect(80, 20, 1440, 24, "#00000020")
    # table with cloth and the hidden feast in the corner
    b += table(800, 560, 380, 190, "#c8b490") + candle(740, 560, 1.1) + candle(880, 560, 1.1) + cup(820, 555, 1.1)
    b += rect(1280, 480, 130, 14, "#d8cdb0") + rect(1290, 494, 110, 150, "#cbbf9f") + circ(1330, 470, 18, "#4a6a3a", op(.9)) + path("M1310 480 L1310 430 L1326 430 L1326 480 Z", "#2a5a3a") + path("M1346 480 L1346 440 L1362 440 L1362 480 Z", "#6a1a2a")
    b += sofa(560, 700, 340, "#a08a60", "#8a7448")
    b += lebyadkin(1040, 790, 1.45, -1, sit=True, seat="#7a5a3a")
    b += stavrogin(600, 800, 1.45, 1, sit=True, seat="#7a5a3a", coat="#2a2832")
    b += ell(1380, 850, 120, 22, "#2a2018", op(.6)) + g(umbrella(0,0,1,"#26222c"), 1380, 850, .55).replace("scale(0.550 0.550)","scale(0.550 0.250)")
    return b

def p_marya_room():
    b = wall("#7a8a70", "#6a7a60", "#4a3020", 630)
    b += rect(40, 60, 380, 600, "#2e6a40", 4) + "".join(path(f"M{x} 60 C{x-14} 300 {x+14} 460 {x} 660", "none", "#1e4a2e", 6) for x in range(80, 420, 52))
    b += vase_icon_lamp(1120, 330, 1.3) + glow(780, 520, 480, "#ffc873", .35)
    b += rug(840, 790, 560, "#8a3238")
    b += sofa(780, 700, 440, "#9a7a50", "#7a5a38")
    b += table(1010, 590, 280, 180, "#d6c24a") + lamp(1030, 575, .9, "#c8603c") + cards(900, 585, 7) + book_open(1090, 580, .7) + circ(960, 554, 14, "#e8d8b0") 
    b += marya(700, 780, 1.55, 1, sit=True, arm=[(30, 50), (80, 90)])
    b += stavrogin(1310, 810, 1.7, -1, sit=True, seat="#6a4a2c")
    return b

def p_duel_wood():
    b = vgrad(0, 0, W, 520, "#8c96a0", "#aab2b8", "#d4d0c4")
    b += hill(430, "#7a7a68", 3, 20) + hill(480, "#8a8660", 4, 18)
    # far wood of bare and yellow birches
    for i in range(22):
        b += birch(30 + i * 75, 540 + (i % 3) * 14, 150 + (i * 37) % 70, seed=i, leaf=("#b89a42", "#a8803a", "#c8aa52"), bare=(i % 4 == 0))
    b += rect(0, 540, W, 360, "#6a5a40") + vgrad(0, 540, W, 360, "#7a6a4a", "#44382a")
    # patches of snow and puddles
    for (sx, sy, sw) in ((200, 640, 160), (560, 700, 220), (1060, 620, 180), (1380, 730, 200), (880, 820, 160)):
        b += ell(sx, sy, sw, sw * .1, "#e4e8ee", op(.9))
    for (px, py, pw) in ((380, 780, 150), (760, 660, 110), (1200, 860, 190)):
        b += ell(px, py, pw, pw * .1, "#8a9aa8", op(.8))
    b += tufts(5, 580, 880, 40, "#8a7a46")
    # foreground birches, framing
    b += birch(90, 900, 640, 21, bare=True) + birch(1510, 900, 700, 22, ("#c8a848", "#b88a3a", "#d8b85a")) + birch(1400, 900, 520, 23, bare=True)
    # far, small: a char-a-banc and two horses on the left, the two parties far apart in the clearing
    b += horse(300, 700, .26, 1, "#5a3a2a") + horse(400, 690, .24, 1, "#3a2a22") + rect(318, 650, 60, 14, "#2a2420") + circ(330, 668, 10, "#3a2a1c") + circ(366, 668, 10, "#3a2a1c")
    b += mavriky(560, 700, .32, 1, coat="#5a5a60") + kirillov(1060, 690, .32, -1)
    b += stavrogin(980, 640, .3, -1) + man(600, 640, .3, 1, coat="#3a3a3a", hair="#c8a860")
    b += rain(9, 40, .25)
    return b

def p_stepan_pyotr():
    b = wall("#8a7a66", "#7a6a56", "#3e2a1e", 650)
    b += bookshelf(60, 90, 400, 520, 3) + bookshelf(1160, 110, 380, 500, 8)
    b += window(560, 150, 300, 300, sky=("#7d8794", "#a9b0b8"), rain=True, curtain="#4a3a4c", seed=6)
    b += rug(760, 800, 620, "#5a2a34")
    # lounge with Stepan stretched, Pyotr beside him
    b += sofa(740, 700, 520, "#6a4a52", "#5a3a42")
    b += stepan(960, 700, 1.55, -1, sit=True, arm=[(-10, 60), (30, 90)], arm2=[(-4, 60), (20, 90)])
    b += pyotr(560, 700, 1.4, 1, sit=True, arm=[(20, 50), (60, 90)])
    b += table(1230, 640, 250, 160, "#6a4a30") + book_open(1230, 628, 1.0) + lamp(1330, 624, .7, "#5a7a5a")
    b += glow(1250, 560, 260, "#ffc873", .3)
    return b

def p_lembke_study():
    b = wall("#4a5e4c", "#3e5240", "#3a2418", 640)
    b += frame(120, 90, 200, 260, "#6a5a4a") + frame(1280, 100, 210, 240, "#4a5a60")
    b += window(620, 120, 340, 300, sky=("#aab4be", "#d8dcd8"), rain=False, curtain="#7a2a34", seed=7)
    b += rug(800, 810, 640, "#5a2a2c")
    # a heavy desk piled with papers
    b += rect(400, 560, 680, 40, "#4a2c1c", 6) + rect(420, 600, 640, 200, "#3a2216") + rect(440, 620, 130, 150, "#2e1a10") + rect(930, 620, 110, 150, "#2e1a10")
    for i, (px, a) in enumerate(((520, -4), (640, 3), (760, -2), (880, 5), (700, 8))):
        b += paper_sheet(px, 552 - (i % 2) * 6, a, 1.5)
    b += lamp(1000, 560, .7, "#4a7a5a") + rect(470, 505, 14, 55, "#cfc9c0") + circ(477, 500, 12, "#9a8a60")
    b += lembke(780, 640, 1.5, -1, sit=True, seat="#5a3a2a", arm=[(20, 60), (30, 100)], arm2=[(10, 60), (-30, 90)]) if False else ""
    b += lembke(1250, 830, 1.65, -1, arm=[(20, 60), (10, 40)])
    b += yulia(380, 830, 1.65, 1, arm=[(18, 60), (48, 80)])
    return b

def p_gospel_woman():
    b = vgrad(0, 0, W, 520, "#a8b4c0", "#d2d4d0", "#eee2c4")
    b += hill(470, "#a0a89a", 3, 14)
    # church with domes across the market square
    b += rect(1180, 260, 300, 270, "#e6dcc4") + rect(1210, 300, 40, 90, "#4a4a5a") + rect(1300, 300, 40, 90, "#4a4a5a") + rect(1390, 300, 40, 90, "#4a4a5a")
    b += ell(1330, 250, 70, 80, "#3a5a8a") + rect(1325, 150, 10, 40, GOLD) + circ(1330, 150, 8, GOLD) + ell(1230, 280, 30, 36, "#3a5a8a") + ell(1430, 280, 30, 36, "#3a5a8a")
    b += rect(0, 520, W, 380, "#b4a37e") + vgrad(0, 520, W, 380, "#bba982", "#8a7a58")
    b += tufts(3, 600, 880, 28, "#8a7a52")
    # market stalls with awnings
    for sx, col in ((120, "#b0463a"), (420, "#4a6aa0"), (720, "#c8a040")):
        b += rect(sx, 420, 220, 12, "#4a3a2a") + path(f"M{sx-14} 420 L{sx+234} 420 L{sx+210} 360 L{sx+10} 360 Z", col) + rect(sx + 14, 432, 8, 120, "#4a3a2a") + rect(sx + 198, 432, 8, 120, "#4a3a2a") + rect(sx + 10, 520, 200, 70, "#7a5a3a") + ell(sx + 60, 514, 26, 12, "#d8b060") + ell(sx + 130, 512, 30, 12, "#a8483a") + ell(sx + 170, 514, 22, 10, "#8aa04a")
    # scattered sheets on the ground
    for i, (sx, sy, a) in enumerate(((760, 800, 12), (840, 840, -20), (900, 770, 30), (680, 850, 5), (950, 830, -8), (800, 880, 22), (1010, 790, 40))):
        b += paper_sheet(sx, sy, a, 1.3)
    # the gospel woman with her bag, a crowd and a policeman
    b += baba(840, 790, 1.55, 1, dress="#4a3a46", arm=[(14, 60), (30, 100)]) + rect(760, 690, 54, 60, "#8a6a3a", 6) + rect(752, 686, 70, 14, "#6a4a2a, ", 4) if False else ""
    b += baba(840, 790, 1.55, 1, dress="#3a3a4c")
    b += rect(735, 660, 60, 74, "#8a6a3a", 8) + line(750, 660, 780, 620, "#5a3a22", 6)
    b += peasant(560, 800, 1.35, 1) + man(1080, 810, 1.45, -1, coat="#3a3a46", hair="#4a3a2a", beard=("#5a4030", 40)) + man(1200, 790, 1.3, -1, coat="#6a4a3a", hair="#2a2020")
    b += man(1340, 880, 1.6, -1, coat="#2a3a58", trousers="#2a2a34", hair="#3a2a20", moust="#3a2a20")  # a policeman running up
    b += baba(440, 780, 1.3, 1, dress="#4a6a58")
    return b

def p_semyon():
    b = wall("#8a7650", "#7a6640", "#4a3020", 620)
    b += window(1160, 160, 220, 260, sky=("#aab4be", "#d8dcd8"), rain=False, curtain=None, garden=True, seed=9) + window(60, 160, 200, 260, sky=("#aab4be", "#d8dcd8"), rain=False, curtain=None, garden=True, seed=10)
    b += vase_icon_lamp(800, 280, 1.5) + vase_icon_lamp(660, 270, 1.1) + vase_icon_lamp(950, 270, 1.1)
    # lattice partition across the room
    b += rect(0, 610, W, 14, "#3a2a1c")
    for x in range(0, W, 46):
        b += rect(x, 510, 8, 104, "#4a3624")
    b += rect(0, 504, W, 10, "#3a2a1c") + rect(0, 560, W, 8, "#3a2a1c")
    b += rug(800, 780, 520, "#5a3a30")
    # the saint in a Voltaire chair, behind the lattice, a tea tray
    b += rect(670, 420, 150, 160, "#4a2a22", 14) + rect(650, 500, 190, 60, "#5a3226", 12) + rect(660, 560, 170, 70, "#4a2a22", 6)
    b += man(745, 620, 1.1, 1, coat="#6a6458", trousers="#4a4640", hair="#d8c880", style="bald", sit=True, wide=1.2, arm=[(30, 60), (60, 70)], arm2=[(10, 60), (40, 70)])
    b += table(980, 590, 140, 80, "#7a5a36") + samovar(1030, 584, .5) + cup(930, 576, .8) + cup(965, 578, .8)
    # visitors on the near side: ladies in light dresses, a kneeling landowner, a monk and a pilgrim
    b += woman(330, 860, 1.5, 1, dress="#c9b8e0", hair="#c8a060", style="bun") + woman(450, 880, 1.55, 1, dress="#e8c8c0", hair="#4a3a30", style="bun") + woman(1130, 870, 1.5, -1, dress="#a8c8d8", hair="#6a4a30", style="bun")
    b += liza(1260, 890, 1.6, -1, dress="#f0e6d0")
    b += mavriky(1400, 890, 1.55, -1)
    b += man(840, 830, .95, 1, coat="#2e2e3a", hair="#3a2a20", sit=True, beard=("#3a2a20", 20)) if False else ""
    b += peasant(980, 890, 1.35, -1) + man(620, 870, 1.35, 1, coat="#1e1a22", hair="#2a2020", beard=("#2a2020", 46))
    return b

def p_varvara_stepan():
    b = wall("#b0a484", "#a09474", "#5a4030", 620)
    # empty high drawing room at Skvoreshniki: covered furniture, tall windows, chandelier
    for x in (160, 560, 960, 1360):
        b += window(x, 90, 140, 330, sky=("#9ab4d0", "#e4e0c8"), rain=False, curtain=None, garden=True, seed=x)
    b += rug(800, 820, 700, "#6a3036")
    b += path("M780 0 L780 90 M820 0 L820 90", "none", "#3a2a1a", 3) + ell(800, 120, 110, 30, GOLD) + "".join(circ(715 + i * 38, 100, 6, "#ffd88a") for i in range(6)) + glow(800, 130, 260, "#ffe8b0", .2)
    for fx, fw in ((120, 220), (1230, 260)):
        b += path(f"M{fx} 700 C{fx+10} 600 {fx+fw-10} 600 {fx+fw} 700 Z", "#e6e2d6") + rect(fx - 4, 690, fw + 8, 16, "#d4d0c2")
    b += sofa(1050, 735, 360, "#2e4a60", "#26405a")
    b += varvara(1050, 760, 1.6, -1, sit=True, arm=[(20, 50), (-30, 90)], arm2=[(0, 50), (-10, 90)])
    b += stepan(520, 850, 1.7, 1, arm=[(10, 60), (40, 40)], arm2=[(0, 70), (20, 100)])
    b += servant(300, 770, 1.0, 1)
    return b

ITEMS = [
    dict(name="d04_fedka_umbrella", fn=p_fedka_umbrella, part="2.II", en=5,
         alt="At night on a muddy river bank, a tramp in a ragged sheepskin creeps under the umbrella of a tall pale gentleman in a black coat.",
         fig={"caption": "The tramp under the umbrella", "caption_ru": "Бродяга под зонтом"}, art_part=False),
    dict(name="d04_lebyadkin_room", fn=p_lebyadkin_room, part="2.II", en=45,
         alt="In a tiny bare room lit by two candles, a heavy captain and a pale visitor sit at a table; a covered feast stands in the corner.",
         fig={"caption": "The captain's bare little room", "caption_ru": "Голая комнатка капитана"}, art_part=False),
    dict(name="d04_marya_room", fn=p_marya_room, part="2.II", en=155,
         alt="A fair thin woman sits on a sofa beside a lamp, a pack of cards and an open book, facing a tall dark man in an armchair.",
         fig={"caption": "Marya Timofyevna's room", "caption_ru": "Комната Марьи Тимофеевны"}, art_part=False),
    dict(name="d04_duel_wood", fn=p_duel_wood, part="2.III", en=2,
         alt="A wet autumn wood with patches of snow and mud; far off in a clearing a few tiny men stand apart, with horses and a trap at the edge.",
         fig={"caption": "The wood on the day of the duel", "caption_ru": "Лес в день дуэли"}, art_part=False),
    dict(name="d04_stepan_pyotr", fn=p_stepan_pyotr, part="2.IV", en=44,
         alt="In a book-lined room, a grey-haired old man lies back on a sofa while his restless young son sits beside him; an open novel lies on the table.",
         fig={"caption": "Father and son, with the novel", "caption_ru": "Отец и сын, роман на столе"}, art_part=False),
    dict(name="d04_lembke_study", fn=p_lembke_study, part="2.IV", en=83,
         alt="In the governor's green study, a round fair man in uniform stands by a desk heaped with papers while his lively wife in lilac speaks to him.",
         fig={"caption": "The governor and his wife", "caption_ru": "Губернатор и его жена"}, art_part=False),
    dict(name="d04_gospel_woman", fn=p_gospel_woman, part="2.V", en=9,
         alt="In the market square under a church, a poor woman with a bag of gospels is surrounded by a jeering crowd, sheets of paper scattered, a policeman hurrying up.",
         fig={"caption": "The gospel woman in the market", "caption_ru": "Книгоноша на базаре"}, art_part=False),
    dict(name="d04_semyon", fn=p_semyon, part="2.V", en=26,
         alt="A bloated saint in a Voltaire armchair sits behind a wooden lattice in a plain room, while fashionable ladies and a kneeling landowner wait to speak to him.",
         fig={"caption": "At the holy fool's lattice", "caption_ru": "У решётки юродивого"}, art_part=False),
    dict(name="d04_varvara_stepan", fn=p_varvara_stepan, part="2.V", en=86,
         alt="In a tall empty drawing room at Skvoreshniki with sheeted furniture, a stately woman in black sits on a sofa and an old man in a velvet jacket stands before her.",
         fig={"caption": "The explanation at Skvoreshniki", "caption_ru": "Объяснение в Скворешниках"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it["fn"]()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_d04.json", "w"), ensure_ascii=False, indent=1)
    print("ok", len(meta))

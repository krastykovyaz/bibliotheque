#!/usr/bin/env python3
"""The Brothers Karamazov, segment 01 (0.I-2.VIII): nine illustrations."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

# ---------------------------------------------------------------- helpers
def icon(x, y, w, h, base="#c79a4a"):
    return (rect(x, y, w, h, "#3a2410", 6) + rect(x + 6, y + 6, w - 12, h - 12, base, 4) + ell(x + w / 2, y + h * .36, w * .17, h * .14, "#5a3a20")
            + path(f"M{x+w*.2:.0f} {y+h-8} Q{x+w/2:.0f} {y+h*.45:.0f} {x+w*.8:.0f} {y+h-8} Z", "#7a3a28"))

def lampada(x, y):
    return glow(x, y + 20, 130, "#ff6a40", .55) + line(x, y - 60, x, y, "#3a2a1a", 3) + path(f"M{x-10} {y} L{x+10} {y} L{x+6} {y+22} L{x-6} {y+22} Z", "#b02a22") + circ(x, y + 8, 5, "#ffd070")

def pine(x, base, h, seed=1, col=("#1f3a2a", "#2a4a34", "#18301f")):
    r = R(seed)
    b = rect(x - 9, base - h * .5, 18, h * .5, "#3a2418")
    for i in range(7):
        yy = base - h * (.28 + i * .11)
        wd = h * (.30 - i * .035)
        b += path(f"M{x-wd:.0f} {yy+h*.08:.0f} L{x:.0f} {yy-h*.12:.0f} L{x+wd:.0f} {yy+h*.08:.0f} Z", r.choice(col))
    return b

def birch(x, base, h, seed=1, leaf=("#7a9a4a", "#8aaa52", "#6a8a40")):
    r = R(seed)
    b = path(f"M{x-8} {base} L{x-5} {base-h*.7:.0f} L{x+5} {base-h*.7:.0f} L{x+9} {base} Z", "#e6e2d6")
    for k in range(5):
        b += rect(x - 7, base - h * (.1 + k * .13), 14, 5, "#2a2620")
    for _ in range(18):
        b += ell(x + r.uniform(-.2, .2) * h, base - h * .78 + r.uniform(-.18, .16) * h, r.uniform(.07, .13) * h, r.uniform(.05, .09) * h, r.choice(leaf))
    return b

def fence(x0, x1, y, h=70, col="#6a5238"):
    b = line(x0, y - h * .35, x1, y - h * .35, col, 6) + line(x0, y - h * .8, x1, y - h * .8, col, 6)
    for x in range(int(x0), int(x1), 34):
        b += path(f"M{x} {y} L{x} {y-h} L{x+8} {y-h-10} L{x+16} {y-h} L{x+16} {y} Z", col)
    return b

def cross(x, y, h=90, col="#5a4128"):
    return rect(x - 5, y - h, 10, h, col) + rect(x - 26, y - h * .75, 52, 9, col)

def cabin(x, y, s=1.0, wall_="#8a6a44", roof="#5a4a3a", lit=False, w=300):
    b = rect(-w / 2, -150, w, 150, wall_) + "".join(line(-w / 2, -150 + k * 30, w / 2, -150 + k * 30, "#00000025", 3) for k in range(1, 5))
    b += path(f"M{-w/2-20} -146 L0 -230 L{w/2+20} -146 Z", roof)
    b += rect(-w / 2 + 30, -112, 56, 60, "#ffc873" if lit else "#3a3a46") + rect(w / 2 - 86, -112, 56, 60, "#ffc873" if lit else "#3a3a46") + rect(-24, -96, 48, 96, "#4a3020")
    return g(b, x, y, s)

def chair_(x, y, fl=1, fy=880):
    return rect(x - 80, y, 170, 20, "#5a3a2a", 4) + rect(x - 80, y, 14, fy - y, "#3a2418") + rect(x + 76, y, 14, fy - y, "#3a2418") + rect(x - fl * 86 - 8, y - 150, 16, 170, "#5a3a2a", 4)

def sky_day(top="#8fb6d6", mid="#cfe0e4", low="#f3e9c8"):
    return vgrad(0, 0, W, 560, top, mid, low)

def clouds(seed, n=6, col="#ffffff", o=.55, y0=60, y1=260):
    r = R(seed)
    return "".join(ell(r.uniform(0, W), r.uniform(y0, y1), r.uniform(100, 220), r.uniform(18, 34), col, op(f"{o:.2f}")) for _ in range(n))

# 1 ---------------------------------------------- the town and the Karamazov house
def town_and_house():
    b = sky_day("#a8c4d8", "#e8dcc0", "#f6d9a0") + glow(1250, 250, 380, "#ffe3a0", .6) + clouds(3, 6, "#fff6e0", .5)
    b += hill(470, "#9aa878", 4, 22) + hill(520, "#7f9a64", 5, 18)
    # town across the river: small wooden houses and the cathedral
    for i, hx in enumerate(range(80, 1500, 150)):
        b += house(hx, 560 + (i % 3) * 8, .36, ["#d9cdb0", "#c9b48a", "#b8a27a", "#e0d4b8"][i % 4], ["#7a4a3a", "#4a5a4a", "#6a3a30"][i % 3], lit=False)
    b += rect(1180, 330, 70, 220, "#efe6d0") + path("M1170 332 L1215 262 L1260 332 Z", "#2f5a74") + circ(1215, 252, 14, "#d4a840") + rect(1213, 222, 4, 24, "#d4a840")
    b += rect(1090, 420, 90, 130, "#efe6d0") + ell(1135, 410, 48, 40, "#2f5a74") + circ(1135, 360, 9, "#d4a840")
    b += rect(1250, 420, 90, 130, "#efe6d0") + ell(1295, 410, 48, 40, "#2f5a74") + circ(1295, 360, 9, "#d4a840")
    # river
    b += vgrad(0, 570, W, 90, "#6f93a8", "#9cb8bc") + "".join(line(x, 590 + (x % 5) * 12, x + 80, 590 + (x % 5) * 12, "#e8f0f0", 3, op(.5)) for x in range(20, W, 140))
    # road/field foreground
    b += vgrad(0, 650, W, 250, "#9a8a58", "#6a5a38") + tufts(11, 680, 880, 40, "#5a6a38")
    b += path("M520 900 L760 650 L900 650 L1200 900 Z", "#b8a070", None, 0, op(.55))
    # the Karamazov house, left foreground, with the lodge at the back
    b += fence(60, 700, 760, 80)
    b += house(360, 740, 1.55, "#c9b48a", "#6a3a30", lit=False)
    b += cabin(640, 740, .8, "#7a5a3c", "#4a3a2e", lit=True)
    b += tree(150, 740, 330, seed=6, leaf=("#4a6a34", "#5a7a3c", "#3a5a2c")) + tree(780, 745, 260, seed=7, leaf=("#4a6a34", "#5a7a3c", "#3a5a2c"))
    # people: Grigory with a barrow, Fyodor at the gate
    b += grigory(1010, 800, 1.0, -1) + fyodor(930, 850, 1.1, 1, sit=False)
    b += man(1250, 770, .8, -1, coat="#5a4a3a") + horse(1460, 880, .55, -1, "#7a5030")
    return b

# 2 ---------------------------------------------- the boys in Grigory's lodge kitchen
def lodge_kitchen():
    b = wall("#8a6a48", "#7a5a3a", "#3a2a1c", 660)
    # stove
    b += rect(60, 250, 360, 410, "#d8cdb8", 6) + rect(60, 250, 360, 40, "#c0b49c") + rect(150, 420, 180, 130, "#2a1a14", 20) + glow(240, 500, 240, "#ff9a40", .6) + path("M210 540 C220 480 240 470 250 440 C270 480 280 500 268 540 Z", "#ff8a30")
    b += rect(60, 650, 360, 14, "#5a4a3a")
    # window with night
    b += window(1100, 150, 280, 300, ("#1c2a4a", "#35466a"), rain=False, seed=5, curtain=None)
    b += icon(660, 120, 110, 150) + lampada(715, 290)
    # table + lamp
    b += table(800, 520, 520, 170, "#cfc0a0") + lamp(830, 520, .9)
    b += plate(640, 520, "#b8602c", .7) + cup(960, 516, .9)
    # people: Marfa at stove, Grigory seated, two little boys
    b += marfa(480, 780, 1.55, 1) + grigory(1180, 790, 1.55, -1, sit=True, seat=("#5a3a24", 100)) if False else ""
    b += marfa(480, 790, 1.6, 1) + grigory(1170, 800, 1.6, -1)
    b += child(700, 790, 1.7, 1, col="#4a6a9a", hair="#3a2a1c") + child(900, 800, 1.5, -1, col="#a8484a", hair="#8a6a40")
    b += rug(800, 840, 360, "#5a2a2c")
    return b

# 3 ---------------------------------------------- Alyosha at his mother's grave
def mothers_grave():
    b = sky_day("#c8b898", "#e8c8a0", "#f4dcb0") + glow(380, 300, 360, "#ffe8b0", .55) + clouds(14, 5, "#fff0d8", .45)
    b += hill(430, "#8a8c64", 5, 22) + hill(500, "#6e7e50", 8, 16)
    # monastery wall and tower far off
    b += rect(900, 330, 700, 130, "#e8dcc4") + rect(900, 322, 700, 14, "#a05a40") + rect(1100, 190, 90, 160, "#efe6d0") + path("M1090 192 L1145 120 L1200 192 Z", "#2f5a74") + circ(1145, 112, 12, "#d4a840")
    b += vgrad(0, 460, W, 440, "#7a8a50", "#4a5a30") + tufts(21, 520, 880, 60, "#98a860")
    for i, (bx, by, bh) in enumerate(((90, 600, 420), (260, 560, 330), (1440, 620, 440), (1280, 560, 320), (700, 540, 270))):
        b += birch(bx, by, bh, i + 2, ("#d4a038", "#e0b048", "#c08a30"))
    b += fence(0, 560, 640, 62, "#5a4a36")
    # graves: crosses and the mother's grave with a slab
    for gx, gy, gh in ((540, 700, 80), (1000, 690, 74), (1180, 730, 96), (420, 740, 70)):
        b += cross(gx, gy, gh)
    b += path("M680 800 L960 800 L930 740 L710 740 Z", "#8a8478") + rect(700, 744, 250, 14, "#a8a296") + cross(820, 744, 130, "#4a3822")
    b += "".join(ell(760 + k * 38, 790, 12, 6, c) for k, c in enumerate(("#e8d8e0", "#d8a0b0", "#e8d8e0", "#f0e8c0")))
    b += alyosha(1120, 860, 1.7, -1, arm=[(40, 60), (20, 100)]) if False else alyosha(1010, 800, 1.45, -1)
    b += glow(1000, 600, 500, "#ffe0a0", .22)
    return b

# 4 ---------------------------------------------- Zosima and Alyosha in the elder's cell
def elder_cell():
    b = wall("#9a7a54", "#8a6a46", "#4a3220", 640)
    b += icon(160, 150, 150, 210) + icon(330, 120, 130, 180, "#b0884a") + icon(480, 170, 120, 170) + lampada(260, 380) + lampada(540, 380)
    b += rect(700, 110, 360, 330, "#2a1a10", 8) + vgrad(716, 126, 328, 298, "#bcd2e4", "#e6e2c8") + line(880, 126, 880, 424, "#2a1a10", 10) + line(716, 270, 1044, 270, "#2a1a10", 8)
    b += tree(800, 424, 240, seed=3, leaf=("#4a6a34", "#5a7a3c", "#3a5a2c")) + glow(880, 280, 340, "#fff0c0", .4)
    # small table with books and candle, bed
    b += table(1250, 520, 280, 150, "#8a6a44") + candle(1210, 508, .9) + rect(1260, 484, 60, 22, "#7a2a24", 2) + rect(1252, 470, 60, 18, "#3a5a7a", 2)
    b += rect(80, 600, 330, 30, "#4a3020") + rect(80, 560, 330, 44, "#7a6a58", 8)
    b += rug(700, 800, 420, "#5a2a2c")
    # Zosima in an armchair
    b += rect(540, 480, 140, 190, "#5a3a2a", 10) + zosima(610, 780, 1.55, 1, sit=True, seat=("#5a3a2a", 100)) if False else ""
    b += rect(480,650,190,22,"#5a3a2a",4) + rect(480,650,16,210,"#3a2418") + rect(654,650,16,210,"#3a2418") + rect(470,480,18,190,"#5a3a2a",4) + zosima(560, 750, 1.7, 1, sit=True) + alyosha(860, 830, 1.8, -1)
    b += glow(560, 520, 520, "#ffd9a0", .25)
    return b

# 5 ---------------------------------------------- arriving at the monastery
def monastery_arrival():
    b = sky_day("#7fb2dc", "#cfe2e8", "#f7efcf") + clouds(21, 7, "#ffffff", .7, 50, 280) + glow(1300, 200, 380, "#fff4c0", .5)
    b += hill(430, "#8aa070", 3, 20) + hill(480, "#6a8a56", 9, 16)
    # monastery wall with the gate, church with domes, bell tower
    b += rect(260, 380, 1100, 150, "#efe6d0") + rect(260, 372, 1100, 16, "#a8523c") + "".join(rect(x, 388, 10, 16, "#a8523c") for x in range(280, 1340, 70))
    b += rect(700, 300, 170, 230, "#efe6d0") + path("M690 304 L785 240 L880 304 Z", "#a8523c") + rect(752, 440, 66, 90, "#3a2418") + ell(785, 440, 33, 30, "#3a2418")
    b += rect(380, 180, 130, 200, "#f2ead6") + rect(500, 232, 130, 150, "#f2ead6") + ell(445, 176, 64, 44, "#2f6a8a") + circ(445, 120, 12, "#d4a840") + rect(443, 94, 4, 26, "#d4a840")
    b += ell(565, 228, 54, 38, "#2f6a8a") + circ(565, 188, 10, "#d4a840")
    b += rect(1090, 150, 90, 230, "#f2ead6") + path("M1080 152 L1135 80 L1190 152 Z", "#2f6a8a") + circ(1135, 70, 10, "#d4a840") + rect(1115, 190, 40, 60, "#3a2a22", 18)
    for gx, gy, gh in ((150, 560, 400), (1500, 580, 420), (200, 560, 290)):
        b += tree(gx, gy, gh, seed=gx, leaf=("#3f6a34", "#52783c", "#33582c"))
    b += vgrad(0, 530, W, 370, "#a89a68", "#7a6c44") + tufts(31, 580, 880, 50, "#70843c")
    b += path("M440 900 L760 530 L860 530 L1260 900 Z", "#c8b888", None, 0, op(.8))
    b += rect(80, 720, 360, 10, "#5a4a30") if False else ""
    # carriages: Miusov's smart one with a pair, Fyodor's shabby one with two old nags
    b += horse(1120, 820, .62, -1, "#2a2220") + horse(1210, 830, .62, -1, "#3a2a24") + rect(880, 730, 210, 60, "#1a1c2a", 8) + circ(900, 800, 34, "#2a2a30") + circ(1060, 800, 34, "#2a2a30") + circ(900, 800, 22, "#8a7a5a") + circ(1060, 800, 22, "#8a7a5a")
    b += path("M880 730 Q985 660 1090 730 Z", "#1a1c2a")
    b += horse(430, 850, .6, 1, "#a07a6a") + horse(350, 860, .6, 1, "#9a7468") + rect(470, 760, 200, 56, "#5a4a3a", 6) + circ(500, 830, 30, "#3a3028") + circ(640, 830, 30, "#3a3028")
    # people walking to the gate
    b += miusov(700, 730, 1.0, 1) + fyodor(810, 760, 1.0, 1) + ivan(920, 790, 1.0, 1) + monk(1000, 600, .7, -1)
    b += maximov(590, 700, .8, 1)
    return b

# 6 ---------------------------------------------- the women at the gallery; Zosima blesses
def gallery_women():
    b = sky_day("#8fb8d8", "#d6e6e6", "#f2ecd0") + clouds(5, 4, "#fff", .5)
    b += rect(0, 380, W, 200, "#c8b48a") + "".join(rect(x, 380, 8, 200, "#a8946a", 0, op(.5)) for x in range(0, W, 60))
    b += rect(0, 360, W, 24, "#a8523c")
    b += vgrad(0, 560, W, 340, "#9a8a5a", "#6a5a3a") + tufts(15, 600, 880, 40, "#6a7a38")
    # wooden gallery attached to the wall with steps
    b += rect(560, 410, 540, 40, "#7a5838") + rect(560, 450, 540, 8, "#5a3e26") + "".join(rect(x, 330, 12, 120, "#6a4a2e") for x in range(580, 1100, 100)) + rect(560, 326, 540, 16, "#6a4a2e")
    b += path("M560 450 L560 560 L520 560 L520 520 L480 520 L480 560 Z", "#6a4a2e") if False else ""
    for k in range(5):
        b += rect(480 + k * 0, 560 - k * 20, 100 - k * 4, 20, "#7a5838") if False else rect(600 + k * 0, 570 - k * 20 + 0, 0, 0, "#000")
    b += "".join(rect(470 + k * 18, 570 - k * 24, 120, 24, "#8a6a44") for k in range(5))
    # mother and Lise in a chair on the gallery
    b += khokhlakova(700, 450, 1.1, 1) + lise(850, 450, 1.0, -1, sit=True, seat=("#6a4a2e", 100))
    # Zosima among the people, below
    b += zosima(420, 820, 1.85, 1)
    b += paissy(1040, 450, 1.1, -1)
    # crowd of women, headscarves, kneeling woman
    cols = ["#7a5a48", "#6a7a8a", "#8a5a5a", "#5a6a5a", "#9a8a6a", "#6a5a7a"]
    for k in range(10):
        xx = 100 + k * 140 + (k % 2) * 30
        yy = 770 + (k % 3) * 55
        if xx < 650 and xx > 330 and yy > 760: xx += 330
        b += peasant_woman(xx, yy, 1.28 + (k % 3) * .1, 1 if xx < 700 else -1, dress=cols[k % 6])
    b += peasant_woman(580, 870, 1.3, -1, dress="#4a3a3a", sit=True) if False else ""
    b += glow(420, 620, 420, "#fff0c0", .25)
    return b

# 7 ---------------------------------------------- the guests in the cell
def cell_gathering():
    b = wall("#8a6a48", "#7a5a3a", "#4a3220", 640)
    b += icon(120, 110, 150, 220) + icon(300, 90, 130, 190, "#b0884a") + icon(460, 130, 120, 170) + lampada(210, 345) + lampada(380, 345)
    b += rect(1050, 90, 340, 320, "#2a1a10", 8) + vgrad(1066, 106, 308, 288, "#bcd2e4", "#e6e2c8") + line(1220, 106, 1220, 394, "#2a1a10", 10)
    b += tree(1150, 394, 230, seed=4, leaf=("#4a6a34", "#5a7a3c", "#3a5a2c")) + glow(1220, 250, 360, "#fff0c0", .35)
    b += rug(760, 800, 600, "#5a2a2c")
    # the elder in the middle on a sofa-chair, guests seated on chairs
    b += chair_(860, 690, 1, 840) + zosima(850, 790, 1.55, 1, sit=True)
    b += chair_(1130, 690, -1, 840) + miusov(1120, 790, 1.55, -1, sit=True) + chair_(1340, 720, -1, 880) + ivan(1330, 820, 1.55, -1, sit=True)
    b += chair_(260, 720, 1, 880) + fyodor(260, 820, 1.5, 1, sit=True, arm=[(30, 40), (60, 20)])
    b += paissy(540, 840, 1.5, 1) + alyosha(660, 880, 1.4, 1)
    b += glow(850, 520, 520, "#ffd9a0", .25)
    return b

# 8 ---------------------------------------------- Dmitri enters
def dmitri_enters():
    b = wall("#8a6a48", "#7a5a3a", "#4a3220", 640)
    # the open door, bright daylight
    b += rect(1050, 120, 360, 560, "#2a1a10", 8) + vgrad(1066, 136, 328, 544, "#f4ecc8", "#c8dcc0") + glow(1230, 400, 520, "#fff0c0", .55)
    b += tree(1230, 680, 340, seed=9, leaf=("#4a6a34", "#5a7a3c", "#3a5a2c"))
    b += icon(150, 110, 150, 220) + icon(330, 100, 130, 190, "#b0884a") + lampada(240, 345)
    b += rug(560, 820, 560, "#5a2a2c")
    b += chair_(440, 650, 1, 830) + zosima(430, 750, 1.7, 1, sit=True)
    b += miusov(160, 880, 1.4, 1, sit=True) + fyodor(760, 880, 1.4, -1, sit=True) if False else ""
    b += paissy(180, 880, 1.5, 1)
    b += ivan(780, 870, 1.5, -1, sit=True) if False else ""
    b += dmitri(1030, 860, 1.85, -1) + glow(1030, 500, 380, "#fff0c0", .25)
    b += alyosha(700, 850, 1.55, 1)
    b += fyodor(300, 900, 1.5, 1, sit=True) if False else ""
    return b

# 9 ---------------------------------------------- Alyosha and Rakitin in the pine wood
def pine_wood():
    b = vgrad(0, 0, W, 620, "#d89a60", "#ecc58a", "#f4dfa8") + glow(1180, 330, 440, "#ffe0a0", .7)
    b += hill(520, "#6a6a48", 5, 20)
    b += vgrad(0, 560, W, 340, "#6a5a38", "#3a2e1c") + tufts(41, 620, 880, 40, "#7a8438")
    b += path("M300 900 L780 580 L900 580 L1320 900 Z", "#a89060", None, 0, op(.8))
    # pines
    for i, (px, base, h) in enumerate(((120, 760, 620), (330, 640, 500), (1480, 780, 640), (1280, 640, 450), (660, 600, 380), (980, 590, 360), (520, 590, 330))):
        b += pine(px, base, h, i + 1)
    # monastery wall in the distance, with the hermitage gate
    b += rect(780, 520, 220, 70, "#efe6d0") + rect(780, 514, 220, 10, "#a8523c") + rect(868, 480, 54, 40, "#efe6d0") + ell(895, 480, 28, 20, "#2f5a74") + circ(895, 456, 7, "#d4a840")
    b += rakitin(1000, 860, 1.7, -1) + alyosha(700, 860, 1.9, 1)
    b += tree(40, 800, 300, seed=5) if False else ""
    b += rect(0, 0, W, H, "#ff9a4a", 0, op(.06))
    return b

meta = []
ITEMS = [
 dict(name="k01_town_and_house", fn=town_and_house, part="1.I", para=1, alt="The small provincial town on its river with the cathedral, and the Karamazov house behind a wooden fence in the late afternoon.", focus=[[.5,.5],[.28,.72],[.75,.42]], fx=None, fig=None, art_part=True),
 dict(name="k01_lodge_kitchen", fn=lodge_kitchen, part="1.III", para=1, alt="Old Grigory and Marfa in the lodge kitchen at night, a stove glowing, with two small boys at the table under a lamp.", focus=[[.5,.6],[.3,.6],[.55,.6]], fx="flicker", fig=dict(caption="Grigory raises the forgotten boys", caption_ru="Григорий растит брошенных мальчиков")),
 dict(name="k01_mothers_grave", fn=mothers_grave, part="1.IV", para=7, alt="Young Alyosha stands bareheaded by his mother's grave among crosses and golden birches near the monastery wall.", focus=[[.5,.55],[.68,.9],[.5,.85]], fx="leaves", fig=dict(caption="Alyosha at his mother's grave", caption_ru="Алёша у могилы матери")),
 dict(name="k01_elder_cell", fn=elder_cell, part="1.V", para=4, alt="In the elder's cell, Alyosha stands before the seated Zosima beside a window, with icons and a red lamp on the wall.", focus=[[.5,.6],[.35,.7],[.55,.85]], fx="flicker", fig=dict(caption="Alyosha and Elder Zosima", caption_ru="Алёша и старец Зосима")),
 dict(name="k01_monastery_arrival", fn=monastery_arrival, part="2.I", para=1, alt="Two carriages stand outside the monastery wall on a bright August day as Miusov, Fyodor Pavlovitch and Ivan walk toward the gate.", focus=[[.5,.55],[.55,.9],[.5,.4]], fx=None, fig=None, art_part=True),
 dict(name="k01_gallery_women", fn=gallery_women, part="2.III", para=1, alt="Peasant women crowd below a wooden gallery in the hermitage wall while Zosima blesses them and a lady with her daughter waits above.", focus=[[.5,.6],[.25,.78],[.5,.5]], fx=None, fig=dict(caption="The elder blesses the people", caption_ru="Старец благословляет народ")),
 dict(name="k01_cell_gathering", fn=cell_gathering, part="2.V", para=1, alt="The guests sit in the elder's cell around Zosima, Miusov, Ivan, Fyodor Pavlovitch and Father Paissy, in warm light from the window.", focus=[[.5,.6],[.55,.6],[.2,.75]], fx=None, fig=dict(caption="The meeting in the cell", caption_ru="Свидание в келье")),
 dict(name="k01_dmitri_enters", fn=dmitri_enters, part="2.VI", para=1, alt="Dmitri Fyodorovitch strides in through the sunlit doorway of the elder's cell while the others turn to look.", focus=[[.5,.6],[.65,.6],[.3,.6]], fx=None, fig=dict(caption="Dmitri enters the cell", caption_ru="Дмитрий входит в келью")),
 dict(name="k01_pine_wood_walk", fn=pine_wood, part="2.VII", para=19, alt="Alyosha and the seminarian Rakitin talk as they walk on a path through the pine wood of the hermitage at sunset.", focus=[[.5,.6],[.43,.85],[.63,.85]], fx=None, fig=dict(caption="Alyosha and Rakitin in the pines", caption_ru="Алёша и Ракитин в сосняке")),
]
if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_k01.json", "w"), ensure_ascii=False, indent=1)

#!/usr/bin/env python3
"""The Brothers Karamazov, segment 05 (7.III-8.VII): nine illustrations."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *


def dome(x, y, r, col="#d6b04a", cross=True):
    b = path(f"M{x-r} {y} C{x-r} {y-r*1.1:.0f} {x-r*.3:.0f} {y-r*1.5:.0f} {x} {y-r*2.1:.0f} C{x+r*.3:.0f} {y-r*1.5:.0f} {x+r} {y-r*1.1:.0f} {x+r} {y} Z", col)
    if cross:
        b += line(x, y - r * 2.1, x, y - r * 2.9, col, 4) + line(x - r * .3, y - r * 2.6, x + r * .3, y - r * 2.6, col, 4)
    return b


def cathedral(x, y, s=1.0, wall_="#d9d2c0", col="#c9a444"):
    b = rect(-120, -220, 240, 220, wall_) + rect(-40, -300, 80, 90, wall_)
    b += dome(0, -300, 44, col) + dome(-100, -220, 26, col) + dome(100, -220, 26, col)
    b += rect(-14, -120, 28, 120, "#6a5040", 0) + "".join(rect(dx, -190, 18, 40, "#4a4450") for dx in (-90, -56, 38, 72))
    return g(b, x, y, s)


def picket(x0, x1, y, h=70, col="#6a5238", step=26):
    b = rect(x0, y - h * .72, x1 - x0, 8, col) + rect(x0, y - h * .3, x1 - x0, 8, col)
    for x in range(int(x0), int(x1), step):
        b += rect(x, y - h, 14, h, col) + path(f"M{x} {y-h} L{x+7} {y-h-10} L{x+14} {y-h} Z", col)
    return b


def wooden_house(x, y, w, h, wall_="#8a6a46", roof="#5a3a2c", lit=(), win=("#3a3440"), s=1.0):
    b = rect(-w / 2, -h, w, h, wall_) + path(f"M{-w/2-16} {-h} L{-w/2+30} {-h-70} L{w/2-30} {-h-70} L{w/2+16} {-h} Z", roof)
    for k in range(int(w // 90)):
        dx = -w / 2 + 28 + k * 90
        on = k in lit
        b += rect(dx - 8, -h * .72 - 8, 52, 76, "#e8d8b0") + rect(dx, -h * .72, 36, 60, "#ffc873" if on else win) + line(dx + 18, -h * .72, dx + 18, -h * .72 + 60, "#e8d8b0", 3)
    b += rect(-14, -76, 36, 76, "#3a261c")
    return g(b, x, y, s)


def star_field(seed, n, y1=480):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, y1), r.choice([1.2, 1.6, 2.2]), "#f4efe0", op(f"{r.uniform(.4, .95):.2f}")) for _ in range(n))


def ikon(x, y, w=70, h=96):
    return rect(x, y, w, h, "#7a5a28", 4) + rect(x + 7, y + 7, w - 14, h - 14, "#c79a4a") + ell(x + w / 2, y + h * .38, w * .2, h * .2, "#8a5a38") + path(f"M{x+14} {y+h-12} Q{x+w/2} {y+h*.5} {x+w-14} {y+h-12} Z", "#7a2a2a")


# 1 ------------------------------------------------ Morozova's house, dusk
def morozova_house():
    b = vgrad(0, 0, W, 600, "#3c4268", "#b8806c", "#ecb87c")
    b += glow(1150, 520, 500, "#ffc873", .25)
    b += hill(520, "#4a4258", 4, 14) + rect(0, 520, W, 40, "#4a4258")
    b += cathedral(250, 600, 1.35, "#c9c0b0", "#d9b04c")
    b += rect(0, 590, W, 310, "#5a4a3c") + vgrad(0, 600, W, 300, "#6a5a48", "#3a2e28")
    b += ell(500, 840, 360, 34, "#7a8296", op(.4)) + ell(1180, 870, 300, 26, "#7a8296", op(.35))
    # the old stone house of the widow Morozova
    b += rect(520, 270, 640, 330, "#b3a78c") + path("M498 272 L560 200 L1120 200 L1182 272 Z", "#6a3a32") + rect(498, 266, 684, 14, "#8a7e68")
    for j in range(2):
        for i in range(6):
            lit = (i, j) in ((1, 1), (4, 0))
            b += rect(556 + i * 100, 300 + j * 140, 50, 80, "#ffc873" if lit else "#4a4a56") + rect(548 + i * 100, 292 + j * 140, 66, 8, "#8a7e68") + line(581 + i * 100, 300 + j * 140, 581 + i * 100, 380 + j * 140, "#b3a78c", 4)
    b += rect(808, 480, 80, 120, "#3a2a22") + rect(796, 470, 104, 14, "#8a7e68")
    b += glow(1100, 340, 160, "#ffc873", .35) + glow(660, 440, 140, "#ffc873", .3)
    # the yard fence and the small wooden lodge
    b += wooden_house(1340, 620, 280, 150, "#8a6a46", "#4a3a34", lit=(1,), s=1.0)
    b += glow(1370, 520, 200, "#ffc873", .5)
    b += picket(1180, 1600, 640, 80) + picket(0, 520, 640, 80)
    b += rect(520, 540, 60, 100, "#5a4232") + rect(1100, 540, 60, 100, "#5a4232") + rect(580, 585, 520, 8, "#3a2a22", 0, op(.4))
    # street lamp
    b += rect(1010, 560, 8, 260, "#2a2a2e") + path("M996 560 L1034 560 L1024 520 L1006 520 Z", "#3a3a3e") + glow(1015, 540, 130, "#ffd890", .5)
    # Alyosha and Rakitin approaching the gate
    b += rakitin(500, 800, 1.0, 1, arm=[(12, 60), (30, 96)]) + alyosha(570, 806, 1.05, 1)
    b += tree(110, 700, 330, leaf=("#a8883a", "#c49a42", "#8a6a2e"), seed=3) + tree(1500, 720, 300, leaf=("#a8883a", "#b8803a", "#8a6a2e"), seed=7)
    return b


# 2 ------------------------------------------------ the onion, over champagne
def onion_story():
    b = wall("#5a3a3e", "#4a2a30", "#3a2418", 640)
    b += window(1100, 150, 220, 300, ("#1c2038", "#3a4060"), rain=False, garden=False, curtain="#7a2a34")
    b += rug(800, 800, 520, "#6e2a2c")
    # sofa behind
    b += rect(380, 440, 840, 120, "#6a3a40", 18) + rect(360, 520, 880, 140, "#7a424a", 18) + rect(380, 640, 840, 18, "#2a1a14")
    b += ikon(160, 220, 80, 110) + glow(200, 270, 120, "#ffc873", .4) + ell(200, 340, 6, 12, "#ffd04a")
    # table with champagne
    b += table(800, 640, 380, 170, "#e9e2d0")
    for dx in (-60, -10, 70):
        b += path(f"M{800+dx-12} 626 L{800+dx+12} 626 L{800+dx+16} 572 L{800+dx-16} 572 Z", "#e8f0f4", e=op(.85)) + rect(800 + dx - 2, 626, 4, 22, "#e8f0f4")
    b += path("M880 640 L880 520 L892 500 L910 500 L922 520 L922 640 Z", "#2a3a2c") + rect(884, 488, 34, 16, "#d9b04c")
    b += candle(700, 640, 1.3) + candle(940, 640, 1.2) + lamp(800, 640, 1.0, "#c8603c", False)
    b += glow(800, 520, 520, "#ffc873", .38)
    # Alyosha on the left of the table, Grushenka opposite; Rakitin standing
    b += alyosha(430, 800, 1.95, 1, sit=True, seat="#5a3a2a", arm=[(26, 58), (70, 100)])
    b += grushenka(1180, 800, 1.95, -1, sit=True, seat="#5a3a2a", arm=[(-4, 50), (-40, 80)], arm2=[(-14, 66), (-50, 104)])
    b += rakitin(1440, 780, 1.8, -1, arm=[(16, 56), (-10, 20)])
    b += marfa(130, 740, 1.4, 1, dress="#4a4a5a") if False else ""
    return b


# 3 ------------------------------------------------ Cana of Galilee, the elder's cell at night
def cana_cell():
    b = rect(0, 0, W, 900, "#2a2018") + "".join(rect(x, 0, 8, 700, "#1e160e", 0, op(.5)) for x in range(0, W, 80))
    b += vgrad(0, 640, W, 260, "#3a2a1c", "#140c08")
    b += rect(1180, 150, 260, 330, "#1a1a2c", 6) + vgrad(1192, 162, 236, 306, "#0e1224", "#2a3050") + "".join(circ(1200 + (i * 37) % 220, 180 + (i * 53) % 260, 2, "#f4efe0", op(.8)) for i in range(12)) + circ(1380, 230, 22, "#d8dccb", op(.8))
    b += line(1310, 150, 1310, 480, "#2a1a10", 10) + line(1180, 290, 1440, 290, "#2a1a10", 8)
    b += ikon(250, 150, 110, 150) + ikon(120, 220, 80, 110) + glow(300, 260, 220, "#ffc873", .5) + ell(300, 318, 8, 14, "#ffd04a")
    # coffin on trestles, with a pale cloth
    b += rect(430, 590, 18, 120, "#2a1a10") + rect(930, 590, 18, 120, "#2a1a10")
    b += path("M420 590 L960 590 L920 520 L470 520 Z", "#5a4030") + path("M470 520 L920 520 L900 500 L490 500 Z", "#7a6040")
    b += path("M500 540 L880 540 L896 586 L486 586 Z", "#e6dfcc") + rect(486, 560, 410, 10, "#c9a444", 0, op(.7))
    b += rect(884, 534, 60, 20, "#e6dfcc")
    for cx in (360, 440, 960, 1040):
        b += rect(cx - 5, 560, 10, 150, "#8a7040") + rect(cx - 12, 705, 24, 8, "#8a7040") + candle(cx, 548, 1.0)
    b += glow(680, 540, 520, "#ffc873", .35)
    # Father Paissy at the lectern, reading the Gospel; Alyosha bowed, a monk behind
    b += rect(1010, 560, 10, 150, "#3a2a1c") + path("M960 560 L1080 560 L1060 520 L980 520 Z", "#4a3220") + rect(980, 508, 80, 12, "#e6dfcc")
    b += monk(1030, 720, 1.8, -1, arm=[(40, 50), (50, 66)]) if False else ""
    b += paissy(1180, 740, 1.35, -1, arm=[(-30, 54), (-58, 66)], arm2=[(-22, 60), (-50, 70)])
    b += alyosha(250, 860, 1.5, 1, tilt=-10, arm=[(20, 70), (30, 120)])
    b += monk(1390, 720, 1.25, -1, arm=[(10, 60), (24, 110)])
    b += candle(1110, 548, 1.0) if False else ""
    return b


# 4 ------------------------------------------------ opener: Samsonov's house at dusk, autumn
def samsonov_house():
    b = vgrad(0, 0, W, 560, "#4a5878", "#c2a08a", "#f0c488")
    b += glow(1200, 480, 420, "#ffd890", .3) + hill(520, "#5a5068", 2, 16)
    b += cathedral(1330, 560, 1.7, "#cfc6b4", "#d9b04c") + cathedral(150, 560, .9, "#c0b8a8", "#c9a444")
    b += rect(0, 560, W, 340, "#5a4a3a") + vgrad(0, 560, W, 340, "#6e5e4a", "#38302a")
    b += ell(700, 860, 460, 30, "#7a8296", op(.35))
    # the big old merchant's house with a wing
    b += rect(360, 330, 640, 270, "#8a7658") + rect(180, 410, 200, 190, "#7a6648") + path("M340 332 L420 250 L940 250 L1020 332 Z", "#3a5a48") + path("M170 412 L210 360 L350 360 L390 412 Z", "#3a5a48")
    for i in range(6):
        lit = i in (1, 4)
        b += rect(396 + i * 98, 380, 48, 92, "#ffc873" if lit else "#3e3a46") + rect(388 + i * 98, 372, 64, 8, "#c9b894") + line(420 + i * 98, 380, 420 + i * 98, 472, "#8a7658", 4)
    for i in range(3):
        b += rect(204 + i * 60, 450, 36, 64, "#3e3a46")
    b += rect(640, 500, 86, 100, "#3a2a22") + rect(626, 490, 114, 14, "#c9b894")
    b += glow(500, 420, 200, "#ffc873", .45)
    # the high fence and gate
    b += rect(150, 560, 900, 14, "#4a3a2e") + picket(100, 1060, 640, 130, "#5e4630", 30) + rect(560, 520, 60, 130, "#3a2a1e") + rect(740, 520, 60, 130, "#3a2a1e")
    # Mitya hurries along the street, a peasant cart waits
    b += dmitri(1010, 830, 1.15, -1, arm=[(30, 40), (60, 80)], arm2=[(-14, 62), (-6, 112)])
    b += g(rect(-100, -70, 200, 60, "#6a5030") + circ(-70, -8, 36, "#4a3622") + circ(70, -8, 36, "#4a3622") + circ(-70, -8, 12, "#8a6a40") + circ(70, -8, 12, "#8a6a40"), 1430, 800, 1.2)
    b += horse(1550, 790, .62, -1, "#5a3a2a")
    b += tree(80, 720, 340, leaf=("#c79a3a", "#d2863a", "#a8742c"), seed=2) + tree(1240, 690, 260, leaf=("#c79a3a", "#b8803a", "#8a6a2e"), seed=9)
    r = R(21)
    for _ in range(36):
        b += ell(r.uniform(0, W), r.uniform(600, 900), 9, 5, r.choice(["#c79a3a", "#d2863a", "#a8742c"]), op(".8"))
    return b


# 5 ------------------------------------------------ Lyagavy's hut, the morning
def lyagavy_hut():
    b = rect(0, 0, W, 660, "#8a6a3c") + "".join(rect(0, y, W, 6, "#5a4020", 0, op(.55)) for y in range(60, 660, 62))
    b += vgrad(0, 660, W, 240, "#5a4028", "#2a1a10")
    # two windows with the morning sun
    for wx in (150, 1060):
        b += rect(wx - 12, 150, 214, 214, "#3a2412", 4) + vgrad(wx, 162, 190, 190, "#f6e8b8", "#cfdcc8") + line(wx + 95, 162, wx + 95, 352, "#3a2412", 8) + line(wx, 257, wx + 190, 257, "#3a2412", 8)
        b += path(f"M{wx+20} 360 L{wx+200} 360 L{wx+520} 880 L{wx-150} 880 Z", "#fff0b0", e=op(.14))
    b += glow(250, 250, 460, "#ffe9a8", .35) + glow(1160, 250, 460, "#ffe9a8", .3)
    # the red corner with an icon and the stove
    b += ikon(660, 150, 80, 110) + ell(700, 150, 8, 10, "#ffd04a") + rect(420, 150, 170, 120, "#6a4a2a", 3) + ell(1480, 600, 110, 20, "#2a1a10", op(.5))
    b += rect(1380, 270, 220, 340, "#cfc6b0") + rect(1380, 270, 220, 30, "#a89e88") + rect(1420, 420, 130, 110, "#2a2018", 0) + ell(1485, 420, 65, 22, "#2a2018")
    # table with samovar and a bottle, bench
    b += table(760, 590, 520, 200, "#d9d0b8")
    b += samovar(900, 592, 1.0) + path("M600 586 L634 586 L632 530 L624 508 L610 508 L602 530 Z", "#3a5a40", e=op(.9)) + rect(608, 496, 20, 14, "#d9b04c") + cup(700, 590, 1.0)
    b += rect(520, 610, 560, 22, "#6a4a2a", 5) + rect(540, 630, 16, 90, "#3a2a18") + rect(1040, 630, 16, 90, "#3a2a18")
    b += peasant(420, 750, 2.0, 1, sit=True, coat="#6a5e4a", arm=[(30, 60), (70, 95)], arm2=[(-10, 70), (40, 100)])
    b += dmitri(1190, 860, 2.0, -1, arm=[(-30, 20), (-70, -30)], arm2=[(-24, 40), (-52, 60)], coat="#3a3a44")
    return b


# 6 ------------------------------------------------ in the dark: the lit window in the garden
def dark_garden():
    b = vgrad(0, 0, W, 900, "#0a0e22", "#161c38", "#10131f")
    b += star_field(11, 40, 380) + circ(300, 130, 50, "#d8dccb", op(.8)) + glow(300, 130, 240, "#aab4cc", .22)
    b += hill(460, "#10152a", 5, 22) + rect(0, 440, W, 460, "#0c1220")
    # the house with the lit window at the right
    b += rect(920, 220, 560, 420, "#1c1a28") + path("M890 222 L960 150 L1450 150 L1520 222 Z", "#15131f")
    b += rect(1090, 330, 150, 190, "#ffd27a") + line(1165, 330, 1165, 520, "#2a1a10", 8) + line(1090, 420, 1240, 420, "#2a1a10", 7) + rect(1076, 520, 178, 14, "#2a2230")
    b += glow(1165, 430, 460, "#ffc873", .55)
    b += ell(1195, 410, 22, 28, "#2a1a1a", op(.85)) + path("M1160 470 Q1195 420 1228 470 Z", "#2a1a1a", e=op(.85))  # the old man's silhouette at the window
    for x in (950, 1330):
        b += rect(x, 340, 60, 100, "#25243a") + rect(x, 340, 60, 100, "#ffc873", 0, op(.0))
    # ground and path with light
    b += path("M1050 534 L1280 534 L1500 900 L720 900 Z", "#ffc873", e=op(.12))
    b += vgrad(0, 640, W, 260, "#141a2a", "#080a12") + tufts(3, 660, 880, 40, "#1c2a34")
    # trees, a bush of guelder rose with red berries lit from the window
    b += tree(180, 700, 420, "#120e10", ("#142020", "#1a2a28", "#10181a"), 4) + tree(560, 690, 360, "#120e10", ("#142020", "#1a2a28", "#10181a"), 8)
    b += ell(840, 620, 110, 80, "#1a2a24") + ell(780, 600, 70, 60, "#22362c") + ell(900, 590, 70, 60, "#22362c")
    r = R(31)
    for _ in range(40):
        b += circ(r.uniform(760, 940), r.uniform(550, 660), 5, "#b0302c" if r.random() < .8 else "#e0603c")
    b += glow(900, 600, 130, "#ffc873", .25)
    # a tiny dark figure waiting behind the bush
    b += dmitri(742, 700, .8, 1, coat="#1a1a24", trousers="#14141c")
    # fence in the foreground
    b += rect(0, 760, W, 12, "#0a0a10") + rect(0, 830, W, 12, "#0a0a10") + "".join(rect(x, 720, 18, 180, "#0c0c14") + path(f"M{x} 720 L{x+9} 706 L{x+18} 720 Z", "#0c0c14") for x in range(0, W, 46))
    # something metallic on the path, far off
    b += line(1000, 842, 1034, 836, "#c9a444", 8, op(.6))
    return b


# 7 ------------------------------------------------ champagne and packed hampers in Plotnikov's shop
def plotnikov():
    b = rect(0, 0, W, 660, "#6a5238") + "".join(rect(x, 0, 6, 660, "#4a3624", 0, op(.5)) for x in range(0, W, 90))
    b += vgrad(0, 660, W, 240, "#4a3422", "#1e140c")
    # shelves with bottles, sweets, boxes
    for sy in (160, 300, 440):
        b += rect(60, sy, 1480, 12, "#3a2616")
        r = R(sy)
        for k in range(26):
            bx = 90 + k * 56
            kind = r.random()
            if kind < .45:
                b += rect(bx, sy - 70, 24, 70, r.choice(["#2a4a30", "#3a5a40", "#5a3a2a"])) + rect(bx + 7, sy - 90, 10, 22, "#d9b04c")
            elif kind < .8:
                b += rect(bx - 6, sy - 46, 44, 46, r.choice(["#b8602c", "#c9a444", "#8a3a3a"]))
            else:
                b += rect(bx - 2, sy - 60, 34, 60, "#d9d0b8")
    b += window(1240, 90, 260, 220, ("#10162a", "#1e2848"), rain=False, garden=False, curtain=None)
    # counter with packing
    b += rect(60, 600, 760, 30, "#6a4a2a") + rect(60, 630, 760, 140, "#4a3220") + rect(60, 590, 760, 14, "#8a6a3a")
    for k in range(4):
        b += rect(120 + k * 160, 520, 130, 80, r.choice(["#b8602c", "#9a4a2a"]) if False else "#b8803c") + rect(120 + k * 160, 520, 130, 12, "#d9b04c") + line(185 + k * 160, 520, 185 + k * 160, 600, "#f0e0b0", 5)
    b += servant(450, 780, 1.9, 1, coat="#e8e3d6", arm=[(26, 60), (60, 100)], arm2=[(10, 70), (50, 104)])
    # the little table, dirty napkin, champagne
    b += table(1050, 640, 330, 160, "#cfc8b4") + rect(980, 612, 150, 12, "#b8b09a")
    b += path("M1040 622 L1070 622 L1066 540 L1054 520 L1046 520 L1042 540 Z", "#2a3a2c") + rect(1046, 508, 22, 14, "#d9b04c")
    b += cup(960, 628, .8) + cup(1140, 628, .8)
    b += lamp(1250, 640, .8, "#c8603c", False) if False else ""
    b += glow(1050, 520, 420, "#ffc873", .3)
    b += dmitri(870, 830, 1.95, 1, sit=True, seat="#7a5a38", arm=[(30, 56), (80, 90)], coat="#33343c")
    b += official(1300, 830, 1.9, -1, sit=True, seat="#7a5a38", arm=[(-20, 56), (-50, 90)])
    # hanging lamp
    b += line(700, 0, 700, 90, "#2a1a10", 4) + path("M660 150 L740 150 L720 90 L680 90 Z", "#c8603c") + glow(700, 150, 360, "#ffd890", .45)
    return b


# 8 ------------------------------------------------ the troika on the night road to Mokroe
def troika_night():
    b = vgrad(0, 0, W, 620, "#080c1c", "#1c2444", "#34406a")
    b += star_field(17, 60, 420) + circ(1260, 150, 44, "#e8ead8") + glow(1260, 150, 300, "#b4bed6", .28)
    r = R(6)
    for _ in range(6):
        b += ell(r.uniform(200, 1500), r.uniform(240, 420), r.uniform(140, 260), r.uniform(22, 34), "#2a3252", op(.5))
    b += hill(520, "#10162a", 3, 30) + hill(560, "#0c1222", 8, 20)
    # a dark pine forest edge at the left
    for k in range(9):
        px = 40 + k * 70
        b += path(f"M{px-60} 640 L{px} {400 - (k % 3) * 30} L{px+60} 640 Z", "#0a1218") + path(f"M{px-46} 580 L{px} {330 - (k % 3) * 30} L{px+46} 580 Z", "#0c161c")
    b += rect(0, 600, W, 300, "#121a2a") + vgrad(0, 610, W, 290, "#2a3042", "#0e121c")
    b += path("M300 900 L860 640 L900 640 L1480 900 Z", "#3a4054", e=op(.55)) + path("M850 640 L870 640 L1080 900 L760 900 Z", "#4a5068", e=op(.25))
    b += tufts(9, 640, 700, 12, "#1c2a34")
    # the troika going left to right: three horses and the cart behind
    t = horse(1180, 770, .75, 1, "#2a1a14") + horse(1330, 790, .78, 1, "#5a4a42") + horse(1470, 800, .78, 1, "#3a2a22")
    for (hx, hy) in ((1180, 770), (1330, 790), (1470, 800)):
        t += line(hx - 100, hy - 140, hx - 330, hy - 90, "#1a1218", 3)
    t += g(rect(-120, -92, 240, 54, "#6a4a2a") + rect(-120, -40, 240, 10, "#2a1a10") + circ(-80, -8, 40, "none", 'stroke="#3a2a1a" stroke-width="10"') + circ(80, -8, 40, "none", 'stroke="#3a2a1a" stroke-width="10"')
           + rect(-132, -150, 40, 60, "#6a4a2a") + rect(112, -126, 30, 36, "#5a3a22"), 880, 816, 1.45)
    t += peasant(1000, 746, 1.2, 1, sit=True, coat="#4a4a5a", arm=[(40, 20), (90, 40)], arm2=[(30, 30), (90, 46)])
    t += dmitri(780, 780, 1.1, 1, sit=True, coat="#33343c", arm=[(30, 40), (60, 20)])
    b += g(t, -190, 0)
    # flying lantern light on the road, speed streaks
    b += glow(1130, 800, 260, "#ffc873", .18)
    for k in range(10):
        yy = 700 + k * 18
        b += line(300 + k * 40, yy, 520 + k * 40, yy, "#9aa4bc", 2, op(".25"))
    # far away: the lights of the inn
    b += rect(60, 610, 20, 12, "#ffc873") + rect(90, 606, 20, 12, "#ffc873") + glow(90, 612, 90, "#ffc873", .4) if False else ""
    return b


# 9 ------------------------------------------------ the Mokroe inn, Mitya enters the room
def mokroe_room():
    b = wall("#4a3a54", "#3a2a46", "#3a2418", 660)
    b += rect(0, 0, W, 30, "#2a1a14")
    b += window(1240, 130, 220, 300, ("#0e1224", "#2a3050"), rain=True, garden=False, curtain="#6e2a34")
    b += rug(760, 820, 640, "#6e2a2c")
    b += ikon(140, 150, 90, 120) + glow(185, 205, 140, "#ffc873", .35) + ell(185, 280, 7, 12, "#ffd04a")
    # the sofa on the left, with the stout pan and his pipe
    b += rect(60, 470, 560, 140, "#5a3a3a", 16) + rect(40, 560, 600, 130, "#6a4444", 16) + rect(60, 670, 560, 16, "#2a1a14")
    b += polish_pan(190, 800, 1.95, 1, sit=True, wide=1.3, coat="#4a3a54", arm=[(30, 40), (60, 8)])
    b += polish_pan(520, 800, 1.95, 1, coat="#5a4a3a", arm=[(10, 70), (-4, 90)], arm2=[(10, 60), (22, 70)])
    # the table with cards, wine, candles
    b += table(950, 630, 440, 170, "#2a5a3a") + rect(780, 616, 24, 14, "#f4efe0") + rect(830, 612, 24, 14, "#f4efe0") + rect(1060, 618, 24, 14, "#f4efe0")
    b += path("M1130 630 L1160 630 L1158 560 L1146 540 L1140 540 L1132 560 Z", "#2a3a2c") + candle(900, 630, 1.4) + candle(1010, 630, 1.2)
    b += glow(950, 520, 480, "#ffc873", .35)
    b += grushenka(1190, 800, 1.95, -1, sit=True, seat="#5a3a2a", arm=[(-10, 54), (-40, 84)])
    b += kalganov(1420, 800, 1.9, -1, sit=True, seat="#5a3a2a", arm=[(-16, 54), (-50, 90)])
    # Mitya at the table, standing
    b += dmitri(800, 870, 2.15, 1, arm=[(30, 40), (66, 12)], arm2=[(-10, 60), (6, 108)], coat="#3a3a44")
    b += polish_pan(80, 800, 1.95, 1, coat="#3a2e46", arm=[(14, 40), (-4, 30)], arm2=[(10, 36), (34, 30)]) if False else ""
    return b


ITEMS = [
    dict(name="k05_morozova_house_dusk", fn=morozova_house, part="7.III", para=1,
         alt="At dusk Alyosha and Rakitin walk to the gate of the old stone house of the widow Morozova, with Grushenka's wooden lodge lit in the yard.",
         focus=[[.5, .5], [.84, .6], [.38, .88]], fx=None, fig=dict(caption="Grushenka's house at dusk", caption_ru="Дом Грушеньки в сумерках"), art_part=False),
    dict(name="k05_onion_champagne", fn=onion_story, part="7.III", para=66,
         alt="In Grushenka's room Alyosha and Grushenka sit at a table with candles and champagne while Rakitin stands by, listening to the tale of the onion.",
         focus=[[.5, .58], [.28, .78], [.74, .78]], fx="flicker", fig=dict(caption="The tale of the onion", caption_ru="Сказка о луковке"), art_part=False),
    dict(name="k05_cana_cell", fn=cana_cell, part="7.IV", para=1,
         alt="By candlelight in the cell Father Paissy reads the Gospel of Cana over the coffin, while Alyosha stands bowed near it, the night window open.",
         focus=[[.5, .6], [.4, .78], [.74, .5]], fx="flicker", fig=dict(caption="Cana of Galilee", caption_ru="Кана Галилейская"), art_part=False),
    dict(name="k05_samsonov_house", fn=samsonov_house, part="8.I", para=1,
         alt="In an autumn dusk Mitya hurries along the street to the high gate of old Samsonov's big house, with the cathedral and a peasant cart behind him.",
         focus=[[.5, .5], [.64, .8], [.4, .58]], fx="leaves", fig=None, art_part=True),
    dict(name="k05_lyagavy_hut", fn=lyagavy_hut, part="8.II", para=19,
         alt="In the sunny morning in a peasant hut Mitya stands pleading before a curly-haired drunken peasant with a samovar and a bottle on the table.",
         focus=[[.5, .55], [.74, .68], [.26, .72]], fx=None, fig=dict(caption="The drunken buyer of the grove", caption_ru="Пьяный покупатель рощи"), art_part=False),
    dict(name="k05_dark_garden_window", fn=dark_garden, part="8.IV", para=3,
         alt="In the dark garden the old man's window glows; a guelder-rose bush with red berries and a fence stand in front, and a small shadow waits behind the bush.",
         focus=[[.5, .55], [.74, .48], [.52, .75]], fx=None, fig=dict(caption="The lit window in the garden", caption_ru="Освещённое окно в саду"), art_part=False),
    dict(name="k05_plotnikov_shop", fn=plotnikov, part="8.V", para=112,
         alt="In the shop Mitya sits with Perkhotin at a small table over champagne while a clerk packs hampers of wine and sweets at the counter.",
         focus=[[.5, .6], [.68, .72], [.3, .72]], fx="flicker", fig=None, art_part=False),
    dict(name="k05_troika_night", fn=troika_night, part="8.VI", para=1,
         alt="Under the moon a troika gallops on the night road to Mokroe, Mitya in the cart behind the driver, dark pines at the roadside.",
         focus=[[.62, .78], [.84, .84], [.5, .8]], fx=None, fig=dict(caption="The troika to Mokroe", caption_ru="Тройка в Мокрое"), art_part=False),
    dict(name="k05_mokroe_room", fn=mokroe_room, part="8.VII", para=16,
         alt="In the inn at Mokroe Mitya stands at the card table among Grushenka, Kalganov and the two Polish gentlemen, candles burning, rain on the window.",
         focus=[[.5, .6], [.5, .72], [.78, .75]], fx="flicker", fig=dict(caption="Mitya enters the room", caption_ru="Митя входит в комнату"), art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it["fn"]()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_k05.json", "w"), ensure_ascii=False, indent=1)

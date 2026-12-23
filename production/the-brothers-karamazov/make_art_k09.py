#!/usr/bin/env python3
"""The Brothers Karamazov, segment 09 (12.VI - E.III): eight illustrations."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

def heads(y, seed, n, x0=0, x1=W, s=1.0, cols=("#2a2226", "#3a2a24", "#4a3a30", "#262a34", "#5a4a40", "#1e1c22")):
    """backs of the audience: head + shoulders silhouettes along y."""
    r = R(seed); out = ""
    for i in range(n):
        x = x0 + (x1 - x0) * (i + .5) / n + r.uniform(-14, 14); c = r.choice(cols); k = s * r.uniform(.9, 1.1)
        out += ell(x, y + 70 * k, 56 * k, 70 * k, c) + circ(x, y, 27 * k, r.choice(["#3a2a24", "#6a5a50", "#2a2224", "#7a6a5a", "#d8d0c0"]))
    return out

def courthall(lit=False, fy=600):
    b = wall("#6e6a50", "#5e5a42", "#4a3022", fy)
    for x in (120, 520, 1020, 1380):
        b += window(x, 60, 110, 330, sky=("#a8b4c0", "#d6d8cc"), rain=False, curtain=None, garden=False)
    b += frame(740, 70, 120, 160, "#6a4a3a")
    b += rect(0, fy - 40, W, 14, "#3a2418")
    return b

def jury_box(x, y, w, rows=2, per=6, seed=3, s=1.0):
    r = R(seed); b = ""
    for row in range(rows):
        yy = y - (rows - 1 - row) * 54
        for i in range(per):
            xx = x + 70 + (w - 140) * (i + .5) / per + r.uniform(-8, 8)
            kind = r.choice([0, 1, 2])
            f = (peasant, gentleman, official)[kind]
            b += f(xx, yy, 1.05 * s, -1 if row % 2 == 0 else 1, **({} if kind == 0 else {}))
        b += rect(x, yy - 120, w, 150, "#5a3a24" if row == rows - 1 else "#6a4a2c") + rect(x - 6, yy - 128, w + 12, 12, "#3a2418", 3)
    return b

def pupil(x, y, s, f, c, hair):
    return man(x, y, s * .72, f, coat=c, trousers="#2a2a34", hair=hair, style="short", wide=.8, tall=.9)

# 1 ------------------------------------------------ the prosecutor begins his speech
def prosecutor_speech():
    b = courthall(fy=620)
    # the dais with the judge and two assessors
    b += rect(560, 380, 480, 200, "#3a2418") + rect(540, 366, 520, 22, "#5a3a24", 4) + rect(600, 440, 400, 150, "#5a3820")
    b += judge(800, 440, 1.2, 1, sit=False) + gentleman(690, 440, 1.1, 1, coat="#2a2a30") + official(910, 440, 1.1, -1, coat="#3a3a44")
    b += rect(540, 390, 520, 30, "#6a4228") + rect(560, 420, 480, 160, "#4a2e1c")
    b += glow(800, 380, 380, "#ffe2a0", .25)
    # jury on the right
    b += jury_box(1080, 560, 480, 2, 5, 11, .98)
    # the dock far left
    b += dmitri(190, 600, 1.15, 1, sit=True) + rect(60, 500, 300, 100, "#4a2e1c") + rect(50, 490, 320, 12, "#2a1a10", 3)
    # lectern with the prosecutor
    b += prosecutor(520, 748, 1.75, -1, arm=[(30, 60), (6, 20)], arm2=[(-30, 70), (-52, 24)])
    b += rect(430, 640, 180, 120, "#5a3a22", 6) + rect(420, 628, 200, 18, "#7a5232", 5)
    b += rect(470, 612, 60, 10, "#efe6d2", 2)
    # audience foreground
    b += rect(0, 780, W, 120, "#2a1a12") + heads(790, 4, 14, 20, 1580, 1.25) + rect(0, 860, W, 40, "#1a0f0a")
    b += vgrad(0, 0, W, H, "#00000000", "#00000000", "#10080a44")
    return b

# 2 ------------------------------------------------ the night of the tavern shouting
def tavern_night():
    b = vgrad(0, 0, W, 560, "#1a2038", "#2e3a5a", "#4a4a62")
    b += circ(1280, 130, 48, "#f0ead0") + glow(1280, 130, 260, "#dfe4ff", .3)
    r = R(7)
    for _ in range(40): b += circ(r.uniform(0, W), r.uniform(10, 300), r.uniform(1, 2.2), "#f0f0ff", op(.7))
    b += hill(520, "#202838", 2, 16)
    b += rect(0, 560, W, 340, "#3a3a38") + vgrad(0, 600, W, 300, "#46423a", "#24201c")
    # wooden houses in dim light, row on the left and right
    b += house(160, 600, 1.15, "#6e5a44", "#2e3a40", lit=True) + house(1480, 590, 1.1, "#665240", "#2e3a40", lit=False)
    # the tavern: a two-storey house with big lit windows and a porch lamp
    b += rect(520, 270, 560, 330, "#8a6a46") + path("M490 280 L800 170 L1110 280 Z", "#4a3028") + rect(520, 270, 560, 16, "#5a3a26")
    for i in range(4):
        b += rect(556 + i * 128, 320, 76, 96, "#ffcf78") + line(594 + i * 128, 320, 594 + i * 128, 416, "#6a4a2c", 5) + glow(594 + i * 128, 368, 120, "#ffc873", .35)
    b += rect(700, 470, 200, 130, "#3a2418") + rect(716, 486, 70, 114, "#ffc873") + rect(800, 486, 80, 114, "#5a3a28")
    b += rect(780, 410, 40, 40, "#c8603c", 4) + glow(800, 440, 220, "#ffc873", .5)
    b += glow(800, 600, 380, "#ffb060", .3)
    # lamp post and fence
    b += rect(1130, 380, 10, 230, "#1a1a1c") + path("M1114 380 L1156 380 L1146 346 L1124 346 Z", "#2a2a2c") + glow(1135, 366, 200, "#ffd890", .55)
    b += "".join(rect(1180 + i * 36, 550, 18, 64, "#3a2a1e") for i in range(10)) + rect(1170, 570, 380, 10, "#3a2a1e")
    # two drinkers at the door and Mitya striding past
    b += peasant(610, 650, 1.05, 1, coat="#5a4a3a") + peasant(1010, 655, 1.0, -1, coat="#3a4a5a")
    b += dmitri(1210, 790, 1.5, -1, arm=[(-20, 60), (-50, 30)], arm2=[(20, 70), (36, 120)])
    b += ell(1210, 796, 70, 12, "#000", op(.3))
    b += rain(5, 0, 0)
    return b

# 3 ------------------------------------------------ the troika
def troika():
    b = vgrad(0, 0, W, 560, "#35305a", "#b05a5a", "#f4b070")
    b += circ(520, 470, 80, "#fbe0a0") + glow(520, 470, 520, "#ffcc80", .6)
    r = R(2)
    for i in range(7):
        b += ell(r.uniform(100, 1500), r.uniform(80, 340), r.uniform(150, 280), r.uniform(18, 34), r.choice(["#8a5a72", "#c88a82", "#6a5a82"]), op(.7))
    b += hill(520, "#4a3a52", 4, 22) + hill(560, "#3a3044", 9, 18)
    b += rect(0, 590, W, 310, "#5a4a3c") + vgrad(0, 590, W, 310, "#6a5644", "#2e2420")
    # the road widening towards us
    b += path("M760 580 L840 580 L1500 900 L-100 900 Z", "#8a6e4e") + path("M790 580 L810 580 L900 900 L520 900 Z", "#6e5640", "", 0, op(.5))
    b += tufts(3, 600, 880, 40, "#4a5a34")
    for k, (px, base, h) in enumerate(((120, 640, 260), (1500, 600, 260), (60, 800, 400), (1580, 880, 330))):
        b += tree(px, base, h, "#d8d4c8", ("#5a6a34", "#7a7a38", "#4a5a2c"), px)
    # dust
    for i in range(14): b += ell(640 - i * 60 + r.uniform(-20, 20), 760 + r.uniform(-30, 20), 70 + i * 6, 26 + i * 2, "#c8a880", op(f"{.5 - i*.03:.2f}"))
    # the troika: three horses abreast on the road, galloping left, the cart behind
    b += horse(520, 830, 1.2, -1, "#2e2420") + horse(800, 790, 1.12, -1, "#8a6a40") + horse(1060, 760, 1.05, -1, "#4a3022")
    b += path("M900 600 L1150 640 M640 640 L1150 650", "none", "#3a2a20", 3)
    b += rect(1150, 650, 300, 40, "#4a2a1c", 6) + rect(1150, 590, 12, 70, "#4a2a1c") + rect(1440, 600, 12, 60, "#4a2a1c") + circ(1200, 710, 52, "#2e2018") + circ(1200, 710, 36, "#6a5038") + circ(1400, 710, 52, "#2e2018") + circ(1400, 710, 36, "#6a5038")
    b += peasant(1230, 665, 1.0, -1, sit=True, coat="#4a5a7a") + dmitri(1330, 665, .95, -1, sit=True)
    return b

# 4 ------------------------------------------------ the defence
def defence_speech():
    b = courthall(fy=640)
    b += glow(800, 300, 700, "#ffe2a0", .22)
    # the jury box dominating the right
    b += jury_box(760, 600, 780, 3, 8, 21, 1.1)
    # the dock far left with Mitya and a guard
    b += dmitri(130, 610, 1.15, 1, sit=True) + official(250, 610, 1.1, 1, coat="#2a3a4a") + rect(30, 500, 260, 110, "#4a2e1c") + rect(24, 492, 272, 12, "#2a1a10", 3)
    # the lawyer in front of the jury, one hand raised
    b += fetyukovich(520, 880, 1.9, 1, arm=[(46, 56), (60, 10)], arm2=[(-4, 70), (6, 126)])
    b += rect(300, 820, 200, 80, "#3a2418") + rect(290, 810, 220, 16, "#6a4228", 3) + rect(340, 780, 70, 14, "#efe6d2", 2)
    b += vgrad(0, 0, W, H, "#00000000", "#00000000", "#10080a44")
    return b

# 5 ------------------------------------------------ the garden by night: lantern, open gate, lit window
def garden_night():
    b = vgrad(0, 0, W, 600, "#10162a", "#1e2c46", "#33425c")
    b += circ(300, 160, 54, "#eceadb") + glow(300, 160, 330, "#cfd8f0", .35)
    r = R(4)
    for _ in range(50): b += circ(r.uniform(0, W), r.uniform(10, 380), r.uniform(1, 2.2), "#f0f0ff", op(.6))
    b += rect(0, 560, W, 340, "#1a2a24") + vgrad(0, 560, W, 340, "#22362c", "#0e1814")
    b += tufts(8, 600, 880, 60, "#2e4a38")
    # the house at the right with one lit window upstairs
    b += rect(1000, 230, 640, 380, "#2c2a38") + path("M970 240 L1320 120 L1670 240 Z", "#1c1c28") + rect(1000, 590, 640, 24, "#1e1e28")
    for i in range(4):
        b += rect(1060 + i * 130, 400, 64, 104, "#13131c")
    b += rect(1190, 280, 64, 100, "#ffcf6a") + line(1222, 280, 1222, 380, "#5a4a30", 4) + line(1190, 330, 1254, 330, "#5a4a30", 4) + glow(1222, 330, 260, "#ffc060", .55)
    b += rect(1430, 400, 64, 104, "#1a1a24")
    # dark trees
    for tx, tb, th, sd in ((90, 640, 460, 1), (440, 660, 520, 3), (930, 620, 400, 5)):
        b += tree(tx, tb, th, "#10100e", ("#16261e", "#1c3226", "#12201a"), sd)
    # the fence with an open door in it
    for i in range(0, 17):
        if 620 < 100 * i < 800: continue
        b += rect(i * 100, 560, 82, 150, "#26201a") + path(f"M{i*100} 560 L{i*100+41} 530 L{i*100+82} 560 Z", "#26201a")
    b += rect(0, 620, W, 12, "#1a1612")
    b += rect(620, 560, 180, 150, "#0a0a0c") + path("M620 560 L620 710 L568 700 L568 570 Z", "#2e261e")  # the open leaf
    # the path to the house
    b += path("M700 710 L900 710 L1180 900 L420 900 Z", "#40382e", "", 0, op(.55))
    # Grigory with a lantern, looking at the open gate
    b += grigory(470, 800, 1.05, 1, arm=[(30, 66), (58, 56)])
    lx, ly = 470 + 60 * 1.05, 800 - 206 * 1.05
    b += glow(lx, ly, 300, "#ffc060", .7) + rect(lx - 8, ly, 16, 24, "#ffd070", 3) + circ(lx, ly + 10, 5, "#fff0b0")
    # the brass pestle on the path, small and far
    b += path("M900 790 L960 776", "none", "#d8a838", 7)
    return b

# 6 ------------------------------------------------ Katerina Ivanovna's house, frosty morning (opener of the Epilogue)
def katerina_house():
    b = vgrad(0, 0, W, 560, "#aebcd2", "#e6cfc4", "#f2e2cc")
    b += circ(1180, 250, 70, "#fff0d0") + glow(1180, 250, 400, "#ffe8c0", .5)
    b += hill(470, "#b4b0b8", 3, 20) + hill(520, "#9a98a4", 8, 16)
    b += rect(0, 580, W, 320, "#8a8a84") + vgrad(0, 580, W, 320, "#9a9a96", "#55524e")
    b += tufts(5, 600, 860, 50, "#c8cccf")
    # the big house
    b += rect(340, 190, 800, 400, "#d8c8a4") + path("M300 200 L740 90 L1180 200 Z", "#5a6a74") + rect(340, 190, 800, 20, "#a89870")
    for j in range(2):
        for i in range(6):
            lit = (i == 4 and j == 0)
            b += rect(390 + i * 120, 240 + j * 150, 64, 92, "#ffd88a" if lit else "#5a6674") + line(422 + i * 120, 240 + j * 150, 422 + i * 120, 332 + j * 150, "#d8c8a4", 4) + rect(382 + i * 120, 332 + j * 150, 80, 8, "#b8a878")
    b += glow(800, 400, 140, "#ffc873", .0) + glow(910, 290, 160, "#ffd88a", .4)
    b += rect(700, 450, 130, 140, "#4a3024") + rect(688, 438, 154, 16, "#b8a878") + rect(724, 470, 82, 120, "#6a4a34")
    b += rect(330, 580, 820, 24, "#9a948a") + "".join(rect(700 + k * 0, 604 + k * 14, 130 + k * 10, 14, "#8a847a") for k in range(3))
    # birches with few leaves
    for tx, tb, th, sd in ((190, 660, 420, 2), (1300, 650, 450, 4), (1480, 700, 380, 6)):
        b += tree(tx, tb, th, "#d6d2c6", ("#c8a24a", "#b88a3a", "#d8b45a"), sd)
    # the doctor's carriage at the gate with a horse and a driver
    b += horse(1070, 790, .95, -1, "#3a2a22") + g(rect(0, -110, 220, 70, "#26262c", 8) + path("M0 -110 C20 -170 190 -170 220 -110 Z", "#1c1c22") + circ(30, -34, 40, "#16161a") + circ(190, -34, 40, "#16161a"), 1130, 790, .95)
    b += peasant(1480, 800, 1.05, -1, coat="#4a4a5a")
    # Alyosha walking up to the porch
    b += alyosha(560, 840, 1.3, 1, arm=[(10, 64), (24, 116)])
    b += ell(560, 846, 60, 10, "#000", op(.18))
    return b

# 7 ------------------------------------------------ Mitya in the hospital ward
def hospital_ward():
    b = rect(0, 0, W, 640, "#d4d2c2") + rect(0, 0, W, 640, "#00000000")
    b += rect(0, 540, W, 100, "#c0bca8") + rect(0, 530, W, 10, "#8a8672")
    b += vgrad(0, 640, W, 260, "#7a6850", "#2a2018") + "".join(line(800 + (x - 800) * .5, 640, x, H, "#000", 2, op(.25)) for x in range(-500, 2200, 150))
    # barred window with cold light
    b += rect(560, 70, 280, 380, "#4a4a44", 4) + vgrad(580, 90, 240, 340, "#c8d6e6", "#f2eee0") + "".join(line(610 + i * 60, 90, 610 + i * 60, 430, "#2a2a2a", 8) for i in range(4)) + line(580, 250, 820, 250, "#2a2a2a", 8)
    b += glow(700, 280, 520, "#e6eefc", .35)
    # a second bed in the back and a cabinet
    b += rect(1080, 460, 400, 20, "#4a4a44") + rect(1090, 380, 380, 80, "#e8e4d6", 10) + rect(1080, 480, 12, 90, "#4a4a44") + rect(1468, 480, 12, 90, "#4a4a44")
    b += rect(60, 400, 180, 240, "#7a5a3a") + rect(80, 420, 140, 80, "#5a3e28") + rect(80, 520, 140, 90, "#5a3e28") + circ(150, 460, 5, "#d8b050")
    # the iron cot with Mitya sitting
    b += rect(380, 560, 16, 140, "#2a2a2a") + rect(700, 560, 16, 140, "#2a2a2a")
    b += dmitri(560, 700, 1.45, 1, sit=True, coat="#7a7870", trousers="#8a887e", arm=[(30, 74), (90, 90)], arm2=[(-14, 74), (30, 110)], tilt=-6)
    b += rect(340, 560, 400, 24, "#d8d2c2", 8) + rect(340, 584, 400, 26, "#8a8678") + rect(340, 540, 120, 22, "#f0eee4", 8)
    # Alyosha on a stool facing him
    b += alyosha(950, 830, 1.45, -1, sit=True, seat="#6a4a2c", arm=[(10, 70), (-40, 90)])
    b += glow(900, 800, 420, "#fff4d0", .12)
    return b

# 8 ------------------------------------------------ the boys at Ilyusha's stone
def ilyusha_stone():
    b = vgrad(0, 0, W, 560, "#9fc0e0", "#d2e2ee", "#f0eadc")
    b += circ(1250, 160, 54, "#fff6d8") + glow(1250, 160, 300, "#fff0c8", .35)
    b += hill(480, "#9aa89a", 3, 18) + hill(540, "#7a8a74", 7, 16)
    # the cemetery wall and crosses far off
    b += rect(0, 500, 560, 70, "#c8c0ae") + rect(0, 490, 570, 12, "#a8a08e")
    for i, cx in enumerate((90, 190, 300, 400, 500)):
        b += rect(cx - 3, 400 + (i % 2) * 14, 6, 90, "#4a3a2a") + rect(cx - 22, 420 + (i % 2) * 14, 44, 6, "#4a3a2a")
    b += rect(0, 570, W, 330, "#8a8a6a") + vgrad(0, 570, W, 330, "#9a9a74", "#4e5036")
    b += tufts(2, 600, 880, 60, "#6a7a44") + tufts(9, 620, 880, 20, "#d8dcdc")
    for tx, tb, th, sd in ((1380, 640, 470, 3), (1520, 660, 400, 6), (700, 610, 330, 8)):
        b += tree(tx, tb, th, "#d6d2c6", ("#c8a24a", "#d8b45a", "#a8803a"), sd)
    # the big stone
    b += ell(800, 800, 280, 40, "#000", op(.25))
    b += path("M560 790 C540 700 610 610 720 600 C840 584 960 620 1030 700 C1070 750 1050 800 1020 806 L600 806 Z", "#8c8a84") + path("M640 640 C700 604 800 598 880 616 C830 650 720 662 640 640 Z", "#a8a69e") + path("M980 720 C1040 750 1010 800 1000 806 L930 806 C960 780 980 760 980 720 Z", "#6a6862")
    for fx, fy in ((700, 650), (770, 640), (850, 642), (910, 660)):
        b += circ(fx, fy, 7, "#f4f0e8") + circ(fx + 10, fy + 6, 6, "#e8a0b0")
    # Alyosha stands before the stone, the boys in a half circle
    b += alyosha(800, 880, 1.5, 1, arm=[(26, 64), (50, 40)], coat="#1e1c22")
    boysx = ((380, 790, 1.35, 1), (520, 850, 1.45, 1), (1130, 800, 1.35, -1), (1250, 860, 1.5, -1), (300, 880, 1.6, 1), (1360, 890, 1.65, -1), (600, 900, 1.6, 1), (1050, 900, 1.55, -1))
    hairs = ("#7a5a3c", "#2a2220", "#c8a060")
    cols = ("#5a6a8a", "#7a5a4a", "#4a5a4a", "#8a7a5a", "#6a4a5a", "#4a4a5a", "#7a6a5a", "#5a5a4a")
    for (x, y, s, f), c in zip(boysx, cols):
        b += pupil(x, y, s * .85, f, c, hairs[len(b) % 3])
    b += kolya(920, 905, 1.7, -1, arm=[(20, 70), (10, 118)])
    b += snegiryov(210, 780, 1.1, 1, arm=[(10, 60), (16, 100)])
    return b

ITEMS = [
 dict(name="k09_prosecutor_speech", fn=prosecutor_speech, part="12.VI", para=1, alt="In the crowded court-room the thin prosecutor speaks from his lectern before the judges and the jury; Mitya sits in the dock.",
      focus=[[.5,.55],[.32,.7],[.82,.62]], fx=None, fig={"caption": "The prosecutor's speech", "caption_ru": "Речь прокурора"}, art_part=False),
 dict(name="k09_tavern_night", fn=tavern_night, part="12.VII", para=4, alt="A lit tavern in the night street of the town; two drinkers at the door while Mitya strides past under the lamp.",
      focus=[[.5,.5],[.62,.9],[.4,.55]], fx=None, fig=None, art_part=False),
 dict(name="k09_troika", fn=troika, part="12.IX", para=1, alt="A troika gallops along a dusty road towards the sunset, a driver and Mitya in the cart behind.",
      focus=[[.5,.55],[.6,.85],[.3,.55]], fx=None, fig={"caption": "The troika at sunset", "caption_ru": "Тройка на закате"}, art_part=False),
 dict(name="k09_defence_speech", fn=defence_speech, part="12.X", para=4, alt="The Petersburg lawyer raises his hand before the rows of jurors; Mitya and a guard sit in the dock at the side.",
      focus=[[.5,.55],[.32,.75],[.7,.6]], fx=None, fig=None, art_part=False),
 dict(name="k09_garden_night", fn=garden_night, part="12.XII", para=3, alt="Night in the garden: the open gate in the fence, old Grigory with a lantern, one lit window in the house and a brass pestle on the path.",
      focus=[[.5,.55],[.42,.85],[.8,.4]], fx=None, fig={"caption": "The open gate in the garden", "caption_ru": "Открытая калитка в саду"}, art_part=False),
 dict(name="k09_katerina_house", fn=katerina_house, part="E.I", para=1, alt="A frosty early morning: Alyosha walks up to Katerina Ivanovna's house, where the doctor's carriage waits at the gate.",
      focus=[[.5,.5],[.35,.85],[.7,.85]], fx=None, fig=None, art_part=True),
 dict(name="k09_hospital_ward", fn=hospital_ward, part="E.II", para=2, alt="In the bare hospital ward Mitya in a grey gown sits on his iron cot and Alyosha sits on a stool facing him, cold light from the barred window.",
      focus=[[.5,.55],[.35,.7],[.62,.75]], fx=None, fig={"caption": "Mitya in the hospital", "caption_ru": "Митя в больнице"}, art_part=False),
 dict(name="k09_ilyusha_stone", fn=ilyusha_stone, part="E.III", para=45, alt="On a cold sunny morning Alyosha stands before the great stone with flowers on it, the schoolboys gathered round him in a half circle.",
      focus=[[.5,.6],[.5,.85],[.5,.45]], fx=None, fig={"caption": "At Ilyusha's stone", "caption_ru": "У Илюшиного камня"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_k09.json", "w"), ensure_ascii=False, indent=1)

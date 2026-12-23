#!/usr/bin/env python3
"""Illustrations (one per chapter opening) and covers for Eugene Onegin: flat storybook style, helpers in lib_art.py.
Run in this folder:  python3 make_art_onegin.py   -> art/*.svg (1600x900) and art/cover.svg, art/cover_ru.svg (3000x3000).
The duel is shown without wounds."""
import math, os
from lib_art import *
from lib_art import REG, R


def birch(x, y, s=1.0, leaf="#9cc468", seed=1):
    r = R(seed)
    g = path("M-9 0 Q-6 -160 -10 -300 L10 -300 Q6 -160 9 0 Z", "#e9e4d6") + "".join(path(f"M-9 {-30-i*52} h{r.choice([14,12,16])}", "none", INK, 5) for i in range(5))
    for _ in range(9):
        g += ell(r.uniform(-60, 60), r.uniform(-400, -250), r.uniform(34, 56), r.uniform(26, 40), leaf, .92)
    return at(x, y, s, g)


def pine(x, y, s=1.0, col="#2f5a46", snow=False):
    g = rect(-8, -40, 16, 40, "#4a3628")
    for i in range(5):
        w = 100 - i * 17
        g += path(f"M{-w} {-40-i*58} L0 {-120-i*58} L{w} {-40-i*58} Z", col)
        if snow:
            g += path(f"M{-w*.6:.0f} {-62-i*58} L0 {-120-i*58} L{w*.6:.0f} {-62-i*58} Q0 {-84-i*58} {-w*.6:.0f} {-62-i*58} Z", "#f4f7fb", None, 0, .95)
    return at(x, y, s, g)


def oak(x, y, s=1.0, leaf="#5f8a46"):
    g = path("M-26 0 Q-14 -120 -34 -230 L34 -230 Q14 -120 26 0 Z", "#4a3628") + path("M0 -200 L-90 -290 M0 -190 L100 -280", "none", "#4a3628", 18)
    for dx, dy, rx in ((-90, -310, 86), (0, -370, 110), (100, -300, 90), (-30, -300, 80), (50, -320, 80)):
        g += ell(dx, dy, rx, rx * .68, leaf)
    return at(x, y, s, g)


def hills(y, col, seed=1, amp=40, h=900):
    r = R(seed)
    d, x = f"M-20 {y}", -20
    while x < 1640:
        w = r.uniform(180, 340)
        d += f" Q{x+w/2:.0f} {y-r.uniform(.4, 1.0)*amp*2:.0f} {x+w:.0f} {y-r.uniform(-.3, .3)*amp:.0f}"
        x += w
    return path(d + f" V{h} H-20 Z", col)


def field(y0, c1, c2, rows=8):
    g = ""
    for i in range(rows):
        a, b = y0 + (900 - y0) * (i / rows) ** 1.3, y0 + (900 - y0) * ((i + 1) / rows) ** 1.3
        g += rect(0, a, 1600, b - a + 2, c1 if i % 2 == 0 else c2)
    return g


def manor(x, y, s=1.0, wall="#e6cf8e", roof="#5f7a5a"):
    g = rect(-260, -170, 520, 170, wall) + rect(-290, -178, 580, 18, "#f1e8d0") + path("M-262 -176 L0 -214 L262 -176 Z", roof)
    g += rect(-120, -240, 240, 80, wall) + path("M-140 -240 L0 -318 L140 -240 Z", "#f1e8d0") + circ(0, -268, 18, "#c9b078")
    g += "".join(rect(-102 + i * 36, -160, 14, 160, "#f6f0e0") for i in range(6)) + rect(-122, -166, 244, 12, "#f6f0e0")
    g += "".join(rect(a, -128, 34, 56, "#4a5a78") + path(f"M{a+17} -128 v56 M{a} -100 h34", "none", "#f6f0e0", 4) for a in (-230, -184, 150, 196)) + rect(-22, -96, 44, 96, "#7a5a3a", 14)
    return at(x, y, s, g)


def room(wall, floor, fy=650, panel=None):
    g = rect(0, 0, 1600, 900, wall) + path(f"M0 {fy} H1600 V900 H0 Z", floor) + rect(0, fy - 14, 1600, 18, "#e9dcc0")
    g += "".join(path(f"M{x} {fy} L{x*1.6-480:.0f} 900", "none", "#00000030", 3) for x in range(0, 1700, 200))
    return g + (rect(0, fy - 150, 1600, 140, panel, 0, .5) if panel else "")


def table(x, y, w=520, h=150, cloth="#efe6d2", top="#7a5236"):
    return rect(x - w / 2, y - h, w, 18, top, 4) + path(f"M{x-w/2+6} {y-h+14} H{x+w/2-6} L{x+w/2-30} {y-h+60} H{x-w/2+30} Z", cloth) + \
        path(f"M{x-w/2+10} {y-h+18} L{x-w/2+40} {y} H{x-w/2+70} L{x-w/2+50} {y-h+18} Z M{x+w/2-10} {y-h+18} L{x+w/2-40} {y} H{x+w/2-70} L{x+w/2-50} {y-h+18} Z", "#5a3a26")


def chair(x, y, s=1.0, col="#6a3a2c"):
    return at(x, y, s, rect(-40, -90, 80, 14, col, 4) + rect(-36, -170, 12, 90, col) + rect(-36, -170, 76, 14, col, 4) + rect(-36, -76, 10, 76, col) + rect(26, -76, 10, 76, col))


def bed(x, y, s=1.0, quilt="#a8485a"):
    return at(x, y, s, rect(-170, -90, 340, 70, "#6a4a36", 6) + rect(-176, -250, 26, 230, "#6a4a36", 6) + rect(-170, -150, 340, 70, "#f1e8dc", 14) + path("M-150 -120 H170 V-60 H-150 Z", quilt) + ell(-110, -150, 52, 24, "#fff8ec"))


def chandelier(x, y, s=1.0):
    g = path("M0 -400 V-90", "none", "#8a6a2e", 5) + path("M-110 -80 Q0 -30 110 -80", "none", "#d9ab4a", 10) + path("M-70 -60 Q0 -10 70 -60", "none", "#d9ab4a", 8)
    for dx in (-110, -55, 0, 55, 110):
        g += rect(dx - 5, -112, 10, 32, "#f6f0e0") + path(f"M{dx} -134 q-9 14 0 22 q9 -8 0 -22", "#ffd25a")
    return glow(x, y - 100 * s, 330 * s, .4, "#ffd890") + at(x, y, s, g)


def crowd(y, n, seed, cols, x0=0, x1=1600, s=1.0):
    r = R(seed)
    g = ""
    for i in range(n):
        x, c = r.uniform(x0, x1), r.choice(cols)
        g += circ(x, y - 54 * s, 22 * s, SKIN) + path(f"M{x-34*s:.0f} {y+50*s:.0f} Q{x-30*s:.0f} {y-30*s:.0f} {x:.0f} {y-32*s:.0f} Q{x+30*s:.0f} {y-30*s:.0f} {x+34*s:.0f} {y+50*s:.0f} Z", c)
        if r.random() < .5:
            g += path(f"M{x-24*s:.0f} {y-64*s:.0f} Q{x:.0f} {y-96*s:.0f} {x+24*s:.0f} {y-64*s:.0f} Z", r.choice(["#5a3a26", "#2e2430", "#c9a46a", "#7a4a2a"]))
    return g


def carriage(x, y, s=1.0, body="#3a4a6a", flip=1):
    g = path("M-150 -130 Q-150 -190 -100 -194 H70 Q120 -190 130 -134 L150 -70 H-160 Z", body) + rect(-120, -176, 76, 64, "#2a2230") + rect(-30, -176, 64, 64, "#2a2230")
    for cx in (-96, 96):
        g += circ(cx, -20, 46, "#2a2018") + circ(cx, -20, 36, "#c9a050") + "".join(path(f"M{cx} -20 l{34*math.cos(math.radians(a)):.0f} {34*math.sin(math.radians(a)):.0f}", "none", "#2a2018", 4) for a in range(0, 360, 45))
    return at(x, y, s, g, flip)


def horse(x, y, s=1.0, col="#5a3a26", flip=1):
    g = ell(0, -150, 120, 60, col) + path("M90 -180 Q150 -250 170 -230 L190 -190 Q150 -200 118 -150 Z", col) + path("M170 -230 L210 -214 L192 -186 Z", col)
    g += "".join(path(f"M{lx} -120 v120", "none", col, 20) for lx in (-80, -40, 50, 90)) + path("M-118 -170 Q-170 -140 -156 -90", "none", "#2a1a12", 14)
    return at(x, y, s, g, flip)


def dome(x, y, w, col=GOLD, base="#e8e0d2"):
    h = w * 1.25
    return rect(x - w * .32, y - h * .38, w * .64, h * .38, base) + path(f"M{x-w*.5:.0f} {y-h*.38:.0f} Q{x-w*.62:.0f} {y-h*.9:.0f} {x:.0f} {y-h:.0f} Q{x+w*.62:.0f} {y-h*.9:.0f} {x+w*.5:.0f} {y-h*.38:.0f} Z", col) + \
        path(f"M{x} {y-h} v-{w*.35:.0f} M{x-w*.1:.0f} {y-h-w*.22:.0f} h{w*.2:.0f}", "none", col, max(3, w * .04))


def snowground(y):
    return rect(0, y, 1600, 900 - y, "#eef3fa") + path(f"M0 {y} Q300 {y-22} 640 {y} T1300 {y} T1600 {y-10} V{y+16} H0 Z", "#fafcff")


def pistol(x, y, dx, dy):
    return path(f"M{x} {y} l{dx} {dy}", "none", "#2a2430", 9) + circ(x, y, 7, "#2a2430")


@art("1_post_road", "A young man speeds in a post-coach along a dusty summer road between fields and birches to the bedside of a rich dying uncle", [[0.58, 0.62], [0.2, 0.5], [0.85, 0.4]], "")
def p1():
    b = glow(1250, 330, 520, .5, "#ffe9b0") + clouds(11, "#f4c89a", 7, 60, 300) + hills(500, "#b7a56a", 3, 50) + hills(560, "#9bb06a", 4, 40)
    b += field(560, "#9fb66a", "#b5c476", 6) + path("M300 900 Q760 700 980 600 T1500 548 L1500 566 Q1100 640 900 720 Q700 820 760 900 Z", "#cdb98a")
    b += birch(180, 640, 1.2, "#9cc468", 2) + birch(120, 700, 1.5, "#a8cc70", 5) + birch(1420, 590, .8, "#9cc468", 3) + birch(1520, 600, .9, "#a8cc70", 8)
    b += "".join(ell(300 + i * 160, 810 - i * 18, 150 - i * 6, 44, "#e9d7a8", .4 + (i % 2) * .15) for i in range(5))
    b += horse(780, 690, .78, "#3a2a22") + horse(960, 650, .72, "#5a3a26") + carriage(1220, 700, 1.0, "#2f4a6a") + man(1190, 640, .45, "#2a2a38", "#8a96b0", "tall", "#1e1c26")
    return svg(b, "#d89868", "#f6dcaa")


@art("2_manor", "A country manor on a green hill above a pond, an old garden, a willow and fields; the young landowner walks up from the road", [[0.55, 0.5], [0.2, 0.7], [0.85, 0.65]], "")
def p2():
    b = glow(300, 250, 400, .4, "#fff0c0") + clouds(51, "#ffffff", 6, 50, 280, .85) + hills(520, "#8fb066", 3, 60) + hills(600, "#7aa05a", 5, 40)
    b += forest(560, "#4a6e3e", 4, 150, 0, 600) + forest(560, "#4a6e3e", 6, 140, 1200, 1600) + manor(840, 590, 1.25) + oak(1300, 680, 1.0) + willow(250, 740, 1.2, "#7aa05a", 4)
    b += field(640, "#82aa58", "#90b862", 5) + ell(430, 800, 330, 60, "#6a9ab8") + path("M120 800 Q430 780 740 800", "none", "#c8e0f0", 5, .6)
    b += path("M980 900 Q860 760 840 640 L860 640 Q900 760 1100 900 Z", "#d6c08e") + man(1010, 880, .8, "#2a3040", "#8a96b0", "tall", "#1c1e28", "#4a3020")
    return svg(b, "#8fc0e8", "#e8f0d0")


@art("3_nurse_night", "A moonlit bedroom: restless Tatyana sits up by the open window in her nightdress while her old nurse sits beside her, a candle burning", [[0.35, 0.6], [0.72, 0.3], [0.5, 0.8]], "flicker")
def p3():
    b = room("#4a4466", "#33283a", 660, "#5a5278") + window(1060, 110, 320, 400, "#2a3a6a", "#d8cfe6", False) + moon(1230, 250, 62) + bed(420, 700, 1.7, "#7a5aa8")
    b += path("M1040 100 Q1090 260 1060 520 L1010 520 Q1030 300 1000 100 Z M1400 100 Q1350 260 1380 520 L1430 520 Q1410 300 1440 100 Z", "#8a76b0", None, 0, .75)
    b += woman(700, 790, 1.35, "#f1ece8", "#d8d0e0", "#1e1418", ((-40, -110), (50, -150)), 1, None, False, "sad") + woman(900, 790, 1.2, "#6a5a4a", "#c9b79a", "#d8d0c4", ((-30, -90), (40, -110)), -1, "#a8a090", True)
    b += table(1300, 790, 260, 140, "#d8cfe6", "#6a4a36") + candle(1290, 650, 48)
    return svg(b, "#2a2a4a", "#4a4466")


@art("4_alley", "An autumn avenue of lime trees: Onegin in a dark coat speaks gravely to Tatyana, who stands with bowed head among falling golden leaves", [[0.5, 0.55], [0.2, 0.4], [0.8, 0.4]], "leaves")
def p4():
    b = clouds(111, "#e8d8b0", 6, 40, 260, .8) + hills(480, "#a89a5a", 3, 40) + rect(0, 520, 1600, 380, "#c8aa6a") + path("M520 900 L760 520 H840 L1080 900 Z", "#d8c590")
    for i, x in enumerate((110, 300, 470, 1130, 1300, 1490)):
        b += oak(x, 760 - (i % 3) * 36, 1.2 - (i % 3) * .12, ["#d9a63a", "#c8782a", "#e0b84a"][i % 3])
    b += "".join(ell(60 + (i * 83) % 1500, 620 + (i * 61) % 270, 14, 6, ["#d9a63a", "#c8782a", "#8a4a22"][i % 3], .8, i * 20) for i in range(60))
    b += man(640, 840, 1.28, "#221f2e", "#8a96b0", "tall", "#161820", "#4a3020", ((-40, -140), (50, -110)), 1) + woman(940, 840, 1.2, "#8a5a76", "#e8dcc0", "#2a1a14", ((-20, -110), (30, -90)), -1, "#d8c0a0", False, "sad")
    return svg(b, "#e8c890", "#f6e8c0")


@art("5_bear_dream", "Tatyana's dream: in a snowy forest at night she flees across a frail log over a roaring stream, and a huge shaggy bear reaches for her", [[0.45, 0.55], [0.72, 0.4], [0.2, 0.5]], "snow")
def p5():
    b = glow(1250, 200, 380, .3, "#dfe8ff") + moon(1250, 190, 54) + rect(0, 600, 1600, 300, "#e6edf6") + path("M0 640 Q500 600 900 650 T1600 640 V720 H0 Z", "#2a3a6a")
    b += path("M0 700 Q400 660 800 710 T1600 690 V760 Q800 740 0 770 Z", "#355084") + path("M0 740 Q380 720 800 748 T1600 740", "none", "#c8d8f0", 6, .6)
    b += pine(120, 640, 2.2, "#2a4a44", True) + pine(330, 660, 1.6, "#2a4a44", True) + pine(1480, 650, 2.4, "#2a4a44", True) + pine(1250, 640, 1.5, "#2a4a44", True)
    b += path("M540 790 L1010 650 L1026 676 L560 830 Z", "#5a3a26")
    b += woman(640, 760, 1.0, "#f1ece8", "#d8d0e0", "#1e1418", ((-60, -190), (60, -160)), 1, None, False, "sad")
    b += at(1120, 760, 1.5, ell(0, -150, 120, 140, "#4a3226") + circ(-10, -300, 66, "#4a3226") + path("M-50 -330 l-8 -42 M30 -330 l12 -40", "none", "#4a3226", 24) + circ(-30, -306, 7, "#fff0b0") + path("M-110 -200 Q-200 -250 -250 -190", "none", "#4a3226", 42) + path("M-60 -20 v20 M40 -20 v20", "none", "#2e1e16", 30))
    return svg(b, "#1c2442", "#44527e")


@art("6_duel", "Dawn at the old mill by the frozen stream: two men face each other with pistols while their seconds stand apart, mist on the snow", [[0.5, 0.58], [0.2, 0.5], [0.82, 0.4]], "")
def p6():
    b = glow(800, 480, 600, .5, "#ffe0b0") + clouds(171, "#f4c8b0", 6, 60, 280, .75) + hills(520, "#9a94a4", 3, 40) + snowground(560) + "".join(ell(120 + i * 200, 600 + (i % 3) * 20, 180, 22, "#ffffff", .5) for i in range(9))
    b += pine(120, 600, 2.0, "#2a4a44", True) + pine(300, 620, 1.4, "#2a4a44", True) + pine(1500, 610, 1.9, "#2a4a44", True)
    b += rect(1120, 330, 190, 250, "#8a6a4a") + path("M1100 340 L1215 250 L1330 340 Z", "#5a3a2a") + rect(1110, 575, 210, 14, "#4a3020") + path("M1360 300 L1560 220 M1360 300 L1520 380 M1360 300 L1450 190 M1360 300 L1570 330", "none", "#6a4a32", 12) + circ(1360, 300, 16, "#4a3020")
    b += path("M0 700 Q400 660 800 700 T1600 690 V740 Q800 740 0 750 Z", "#9ab8d8") + path("M0 720 H1600", "none", "#eef6ff", 4, .7)
    b += man(520, 820, 1.25, "#221f2e", "#8a96b0", "tall", "#141620", "#4a3020", ((-20, -170), (80, -190)), 1, "calm") + pistol(600, 640, 70, -6)
    b += man(1080, 820, 1.25, "#3e3a6a", "#e8d6a8", None, None, "#5a3820", ((-80, -190), (20, -170)), -1, "calm") + pistol(1000, 630, -70, -6)
    b += man(250, 840, 1.0, "#3a3a4a", "#9aa4b8", None, None, "#2a1a14") + man(1380, 850, 1.0, "#3a4a3a", "#9aa4b8", "peak", "#2a2a2a", "#2a1a14", ((-40, -100), (40, -100)), -1)
    return svg(b, "#d8a888", "#f6e6d6")


@art("7_moscow_road", "A long train of laden sleighs and coaches crawls over the snow toward white-walled Moscow, with its golden domes and bell towers glowing on the horizon", [[0.7, 0.4], [0.35, 0.65], [0.5, 0.78]], "snow")
def p7():
    b = glow(1180, 360, 520, .5, "#ffe4b0") + clouds(201, "#f4d8c0", 6, 50, 260, .8) + snowground(540)
    b += skyline(560, 8, 0, ("#f0e8dc", "#e8d4c0", "#d8c4b0"), 700, 1600, 30, 70)
    for x, w, c in ((940, 70, GOLD), (1050, 100, "#3e7ab8"), (1170, 60, GOLD), (1270, 84, "#c8483a"), (1390, 62, GOLD), (1470, 80, GOLD)):
        b += dome(x, 560, w, c)
    b += rect(1110, 380, 24, 180, "#e8dcc8") + path("M1100 380 L1122 300 L1144 380 Z", "#c8483a") + path("M0 900 Q500 700 1000 640 T1600 620 V680 Q1000 700 700 780 Q400 870 560 900 Z", "#d8dce8")
    b += pine(120, 640, 2.0, "#2a4a44", True) + pine(260, 700, 1.4, "#2a4a44", True) + pine(1500, 640, 1.2, "#2a4a44", True)
    b += carriage(520, 780, .75, "#8a3a3a") + horse(700, 790, .6, "#3a2a22") + carriage(930, 700, .5, "#3a5a8a") + horse(1060, 710, .4, "#5a3a26") + carriage(1260, 650, .35, "#8a6a3a")
    return svg(b, "#a8b8d8", "#f6e4cc")


@art("8_ball", "A grand Petersburg ball: a tall, calm lady in a raspberry-coloured beret stands before a great chandeliered hall, a stunned traveller in the doorway", [[0.62, 0.45], [0.2, 0.45], [0.38, 0.75]], "flicker")
def p8():
    b = rect(0, 0, 1600, 900, "#2e2a44") + rect(0, 0, 1600, 100, "#d9ab4a") + "".join(rect(40 + i * 200, 100, 100, 560, "#efe6d4") + rect(52 + i * 200, 120, 76, 520, "#2a3a6a") + path(f"M{40+i*200} 100 q50 -40 100 0", "#d9ab4a") for i in range(8))
    b += chandelier(400, 130, 1.8) + chandelier(1200, 130, 1.8) + rect(0, 660, 1600, 240, "#b8a690") + "".join(path(f"M{x} 660 L{x*1.3-240:.0f} 900", "none", "#9a8a76", 3) for x in range(0, 1700, 160))
    b += crowd(700, 16, 12, ["#1e1c26", "#c8486a", "#2e4a7a", "#e8d6a8", "#4a2a50", "#7a3a5a"], 20, 1580, .95)
    b += woman(1030, 880, 1.7, "#f4ecec", "#c8486a", "#2a1a14", ((-40, -110), (40, -110)), 1, "#c8486a") + path("M980 340 Q1030 290 1090 340 Q1070 370 1000 372 Z", "#c0304a")
    b += man(220, 880, 1.4, "#221f2e", "#d8b46a", "tall", "#141620", "#4a3020", ((-30, -120), (30, -70)), 1, "pale")
    return svg(b, "#1e1a34", "#2e2a44")


def cover(ru=False):
    b = glow(2300, 1050, 900, .4, "#ffe8b8") + circ(2300, 1080, 230, "#fff2d0") + at(0, 700, 1.875, clouds(20, "#3a3358", 8, 30, 300, .8))
    b += at(0, 1500, 1.875, hills(420, "#2a3a4a", 2, 50) + forest(440, "#1e2a34", 4, 150, 0, 1600))
    b += rect(0, 1980, 3000, 1020, "#223040") + path("M0 2000 Q800 1920 1500 2010 T3000 1960 V3000 H0 Z", "#2e4258") + path("M0 2300 Q900 2240 1700 2330 T3000 2290", "none", "#4a627c", 12)
    b += at(1750, 2480, 2.2, man(0, 0, 1.0, "#16182a", "#d8b46a", "tall", "#0e0f1a", "#4a3020", ((-40, -120), (40, -100)), 1, "calm")) + at(1330, 2480, 2.1, woman(0, 0, 1.0, "#8a3a5a", "#e8dcc0", "#2a1a14", ((-30, -110), (30, -110)), 1, "#c8486a"))
    b += at(0, 2300, 1.875, birch(120, 600, 2.2, "#a8cc70", 3) + birch(1480, 600, 2.0, "#a8cc70", 5))
    author = "АЛЕКСАНДР ПУШКИН" if ru else "ALEXANDER PUSHKIN"
    title = ["Евгений", "Онегин"] if ru else ["Eugene", "Onegin"]
    sub = "РОМАН В СТИХАХ" if ru else "A NOVEL IN VERSE"
    b += f'<text x="1500" y="250" text-anchor="middle" font-family="Georgia, serif" font-size="104" letter-spacing="24" fill="#ffe08a">{author}</text><path d="M1180 330 H1820" stroke="#d9ab4a" stroke-width="8"/>'
    b += "".join(f'<text x="1500" y="{640+i*310}" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="290" fill="#fff8e8">{t}</text>' for i, t in enumerate(title))
    b += f'<text x="1500" y="1380" text-anchor="middle" font-family="Georgia, serif" font-style="italic" font-size="96" letter-spacing="14" fill="#f0d89a">{sub}</text>'
    return svg(b, "#1c1a3a", "#7a5a78", 3000, 3000)


def write():
    os.makedirs("art", exist_ok=True)
    for n, (fn, *_) in REG.items():
        open(f"art/{n}.svg", "w", encoding="utf-8").write(fn())
    open("art/cover.svg", "w", encoding="utf-8").write(cover())
    open("art/cover_ru.svg", "w", encoding="utf-8").write(cover(True))


if __name__ == "__main__":
    write()
    print("wrote", len(REG), "pictures and 2 covers")

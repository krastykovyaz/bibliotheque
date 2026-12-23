#!/usr/bin/env python3
"""Oblomov, segment 05 (3.I-3.VII): seven illustrations. Run: python3 make_art_s05.py"""
import os, json, sys, math
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import artlib
from artlib import *
from chars import *

# ------------------------------------------------------------ local helpers
def birch(x, base, h, leaf=("#c9b84a", "#a8b04a", "#d8c45a"), seed=1, w=16):
    r = R(seed)
    b = path(f"M{x-w} {base} L{x-w*.6:.0f} {base-h*.7:.0f} L{x+w*.6:.0f} {base-h*.7:.0f} L{x+w} {base} Z", "#ece8dc")
    for _ in range(int(h / 26)):
        yy = base - r.uniform(10, h * .66)
        b += rect(x - w * .8, yy, w * 1.2, 5, "#2a2622", 1)
    for _ in range(18):
        b += ell(x + r.uniform(-.2, .2) * h, base - h * .78 + r.uniform(-.2, .16) * h, r.uniform(.07, .13) * h, r.uniform(.05, .09) * h, r.choice(leaf), op(.92))
    return b

def fence(x0, x1, y, h, col="#7a6a50", dark="#4a3e2e"):
    b = ""
    x = x0
    while x < x1:
        b += path(f"M{x} {y} L{x} {y-h} L{x+16} {y-h-14} L{x+32} {y-h} L{x+32} {y} Z", col) + line(x + 32, y, x + 32, y - h, dark, 2)
        x += 34
    b += rect(x0, y - h * .72, x1 - x0, 10, dark) + rect(x0, y - h * .25, x1 - x0, 10, dark)
    return b

def hen(x, y, s=1.0, flip=1, col="#a8602c", fly=False):
    b = ell(0, -22, 26, 17, col) + circ(24, -42, 11, col) + path("M18 -52 q6 -12 12 0 q4 -8 8 2 Z", "#c8302c") + path("M34 -42 L46 -39 L34 -36 Z", "#e0a838")
    b += path("M-22 -30 C-40 -50 -44 -58 -48 -66 C-34 -62 -26 -52 -16 -34 Z", "#6a3a1c") + circ(27, -44, 2, INK)
    if fly:
        b += path("M-6 -30 C-30 -62 -2 -78 14 -62 Z", "#c07a3c")
    else:
        b += line(-4, -8, -4, 0, "#c89a3a", 3) + line(8, -8, 8, 0, "#c89a3a", 3)
    return g(b, x, y, s, flip)

def dog_chain(x, y, s=1.0, flip=1, col="#1c181c", bark=True):
    b = ""
    for a in (-44, -28, 30, 46):
        b += line(a, -34, a + (4 if a > 0 else -4), 0, col, 10)
    b += ell(0, -52, 58, 28, col) + path("M44 -64 L78 -96 C94 -98 106 -86 108 -74 C96 -62 78 -56 58 -44 Z", col)
    b += path("M62 -88 C54 -70 58 -52 70 -48 L72 -76 Z", "#0e0c10") + circ(92, -80, 3, "#e0d8c0")
    if bark:
        b += path("M96 -66 L112 -72 L110 -58 Z", "#8a2a2a") + path("M120 -86 q10 -2 14 6 M122 -66 q12 4 16 -2", "none", "#00000050", 3)
    b += path("M-54 -58 C-80 -76 -88 -92 -96 -104", "none", col, 9)
    return g(b, x, y, s, flip)

def snowflakes_ground(y0, col="#eef2f8"):
    return vgrad(0, y0, W, H - y0, col, "#c4d0e0")

def bare_tree(x, base, h, col="#2a2018", seed=1, sw=14):
    r = R(seed)
    b = path(f"M{x-sw} {base} L{x-sw*.5:.0f} {base-h*.5:.0f} L{x+sw*.5:.0f} {base-h*.5:.0f} L{x+sw} {base} Z", col)
    def br(px, py, ang, ln, wd, d):
        out = ""
        ex, ey = px + math.cos(ang) * ln, py - math.sin(ang) * ln
        out += line(px, py, ex, ey, col, wd)
        if d > 0:
            for da in (-.55, .5):
                out += br(ex, ey, ang + da + r.uniform(-.2, .2), ln * .7, max(wd * .65, 2), d - 1)
        return out
    b += br(x, base - h * .5, 1.57, h * .3, sw * .5, 4)
    b += br(x, base - h * .6, 2.3, h * .24, sw * .35, 3) + br(x, base - h * .6, .85, h * .24, sw * .35, 3)
    return b

def crow(x, y, s=1.0):
    return path(f"M{x-14*s:.0f} {y:.0f} q{7*s:.0f} {-9*s:.0f} {14*s:.0f} {2*s:.0f} q{7*s:.0f} {-11*s:.0f} {14*s:.0f} {-2*s:.0f}", "none", "#16121a", 3)

# ------------------------------------------------------------ 1  the birch grove, going home
def grove_home():
    b = vgrad(0, 0, W, 640, "#e9a06a", "#f4cf8a", "#fbeab8")
    b += glow(1100, 470, 520, "#fff0b0", .65) + hill(520, "#8a9a5a", 3, 20) + hill(560, "#6f8a4c", 5, 16)
    b += rect(0, 590, W, 310, "#5f7a3c") + vgrad(0, 590, W, 310, "#6b8a42", "#3f5a2c")
    b += tufts(2, 600, 880, 40, "#86a455")
    # winding sandy path
    b += path("M300 900 C420 760 700 720 860 700 C1000 686 1100 660 1180 630 L1230 640 C1120 690 1000 730 870 760 C720 790 560 840 560 900 Z", "#d6b87c")
    # dacha house far right, lit by sun
    b += house(1380, 640, .7, "#e4d3a2", "#7a3a2c") + rect(1290, 640, 190, 14, "#00000025")
    for i, (x, h, base) in enumerate(((80, 560, 880), (230, 420, 800), (400, 330, 720), (560, 260, 690), (1010, 240, 680), (1220, 300, 700), (1540, 520, 860))):
        b += birch(x, base, h, seed=i + 3, w=10 + h / 40)
    # long shadows
    for x in (300, 520, 900):
        b += path(f"M{x} 880 L{x+400} 860 L{x+400} 872 Z", "#00000030")
    # Oblomov, radiant, striding home in his town coat; a glow around him
    b += glow(700, 560, 260, "#ffe9a0", .55)
    b += oblomov_town(700, 770, 1.7, 1, arm=[(26, 60), (60, 70)], arm2=[(-16, 60), (-30, 100)])
    # Tarantiev waiting at the gate: huge, dark, arms akimbo
    b += tarantiev(1180, 720, 1.5, -1, arm=[(40, 40), (6, 84)], arm2=[(-36, 40), (-6, 84)])
    b += rect(1090, 640, 12, 90, "#5a4430") + rect(1090, 650, 70, 8, "#5a4430") + rect(1090, 690, 70, 8, "#5a4430")
    for i in range(7):
        b += rect(300 + i * 90, 100 + (i % 3) * 50, 6, 6, "#fbeab8", 3, op(.8))
    b += rooks_b()
    return b

def rooks_b():
    return crow(1300, 160, 1.3) + crow(1380, 120, 1.0) + crow(1450, 180, 1.1)

# ------------------------------------------------------------ 2  the yard on the Vyborg side
def vyborg_yard():
    b = vgrad(0, 0, W, 480, "#bfc6c8", "#d8d6c6", "#e6dcc2")
    # sheds, fences closing the small yard
    b += rect(0, 380, W, 520, "#7a8a4c") + vgrad(0, 470, W, 430, "#8a7a52", "#4a3e2a")
    b += fence(0, 520, 560, 170, "#8a7656") + fence(1100, 1600, 560, 170, "#8a7656")
    # wooden house: low, with a porch and curtained windows
    b += rect(430, 210, 740, 360, "#b88c52") + "".join(rect(430, 210 + k * 36, 740, 3, "#8a6a3a") for k in range(10))
    b += path("M390 214 L800 100 L1210 214 Z", "#6a4a34") + path("M390 214 L800 100 L1210 214 L1190 226 L800 118 L410 226 Z", "#4a3224")
    for x in (500, 700, 960):
        b += rect(x, 280, 96, 120, "#2a1a14") + rect(x + 8, 288, 80, 104, "#c8a860" if x == 700 else "#8a98a2") + line(x + 48, 288, x + 48, 392, "#2a1a14", 6) + line(x + 8, 340, x + 88, 340, "#2a1a14", 5)
        b += path(f"M{x+8} 288 Q{x+30} 330 {x+8} 392 L{x+24} 392 Q{x+44} 330 {x+24} 288 Z", "#f0e8d8", None, 0, op(.9))
    # porch and open door, with heads bolting indoors
    b += rect(780, 420, 110, 150, "#2a1812") + rect(770, 410, 130, 16, "#6a4a34") + rect(760, 570, 150, 22, "#7a5a3a")
    b += circ(812, 490, 14, "#e4b89a") + path("M798 480 Q812 462 826 480 Z", "#6a4a30") + circ(852, 506, 12, "#e4b89a") + path("M840 496 Q852 480 864 496 Z", "#d8b868")
    b += agafya(850, 596, 1.1, 1, arm=[(30, 50), (46, 28)], arm2=[(-10, 54), (6, 90)])
    # vegetable garden along the left, with sunflowers
    for k in range(5):
        b += ell(120 + k * 70, 640, 34, 14, "#5a8a3c") + ell(120 + k * 70, 628, 24, 10, "#7aaa4c")
    for x in (60, 360):
        b += line(x, 640, x, 470, "#4a6a2c", 6) + circ(x, 460, 26, "#e0b030") + circ(x, 460, 11, "#4a2a14")
    # hens scattering
    for (x, y, s, f, fl) in ((600, 730, 1.3, 1, True), (1020, 700, 1.2, -1, True), (1200, 790, 1.5, -1, False), (380, 770, 1.1, 1, False), (900, 800, 1.0, 1, True)):
        b += ell(x, y + 2, 34 * s, 7 * s, "#00000030") + hen(x, y, s, f, fly=fl)
    b += path("M640 640 q12 -14 24 -4 M1040 620 q10 -12 22 -2", "none", "#d8c8a8", 3)
    # the black dog on its chain
    b += line(1450, 640, 1500, 700, "#2a2a2c", 4) + rect(1436, 590, 24, 160, "#4a3a2a") + dog_chain(1420, 780, 1.4, -1)
    # the carriage's pole knocks into the corner: horse heads and a coachman
    b += ell(260, 830, 190, 20, "#00000030")
    b += horse(230, 850, 1.1, 1, "#4a3224") + path("M330 760 L440 700 L520 840 L370 850 Z", "#26262e") + circ(430, 880, 40, "#1c1c20") + circ(430, 880, 20, "#5a4a3a")
    b += oblomov_town(620, 880, 1.5, 1, arm=[(26, 60), (50, 90)], arm2=[(-10, 62), (-2, 110)])
    b += rect(0, 0, W, 880, "#e8e0cc", 0, op(.08))
    return b

# ------------------------------------------------------------ 3  coffee and pretzels at Agafya Matveevna's
def coffee_morning():
    b = wall("#b49b6a", "#a08858", "#5a3a28", 640)
    # low autumn sun through the window, dusty
    b += window(180, 150, 300, 330, ("#e8c88a", "#f8e8b8"), rain=False, curtain="#a8623a", garden=False)
    b += glow(330, 330, 400, "#ffe2a0", .5)
    # the sofa along the wall with a thrown dressing-gown
    b += rect(560, 420, 420, 150, "#6a3a3a", 14) + rect(540, 450, 40, 130, "#5a2e30", 10) + rect(960, 450, 40, 130, "#5a2e30", 10) + rect(560, 540, 440, 30, "#4a2828", 6)
    b += path("M620 430 C660 400 740 400 800 450 L790 540 L640 540 Z", "#7a3a3e")
    # the family icon corner and a clock on the wall
    b += frame(1140, 140, 150, 190, "#3a4a50") + circ(1000, 220, 52, "#e8e0c8") + circ(1000, 220, 44, "#f4efe2") + line(1000, 220, 1000, 188, INK, 4) + line(1000, 220, 1022, 228, INK, 4)
    # the round table with cloth, coffee, pretzels
    b += table(820, 640, 560, 210, "#efe6d0")
    b += samovar(700, 640, .9) + cup(900, 652, 1.2) + cup(1000, 646, 1.1)
    b += ell(780, 650, 56, 12, "#dfe3ea") + "".join(circ(750 + i * 22, 640 - (i % 2) * 6, 11, "#c88a3c", "", ) for i in range(4))
    b += ell(1100, 650, 70, 14, "#dfe3ea") + "".join(path(f"M{1060+i*24} 648 q10 -26 20 0", "none", "#c88a3c", 6) for i in range(4))
    # Oblomov seated at the table, looking at the cups
    b += oblomov(480, 770, 1.7, 1, sit=True, seat="#5a3a28", arm=[(26, 56), (92, 66)], arm2=[(20, 70), (68, 84)])
    # Zakhar with the swaying tray
    b += zakhar(1190, 800, 1.7, -1, arm=[(30, 56), (-6, 72)], arm2=[(20, 70), (-14, 78)])
    b += rect(1112, 686, 120, 10, "#8a6a30", 3) + cup(1134, 686, .8) + cup(1170, 686, .8) + ell(1218, 676, 24, 8, "#c88a3c")
    # Anisya peeking from the kitchen door
    b += rect(1370, 160, 200, 480, "#1c120e") + rect(1380, 170, 180, 470, "#2a1c16")
    b += anisya(1500, 640, 1.5, -1) + rect(1370, 160, 52, 480, "#6a4a32")
    b += rect(1368, 156, 14, 490, "#3a2418") + circ(1456, 410, 7, GOLD)
    return b

# ------------------------------------------------------------ 4  the opera: Oblomov at the back of the stalls
def opera():
    b = rect(0, 0, W, H, "#2a0e14")
    b += glow(800, 120, 700, "#ffd890", .55)
    # a chandelier
    b += line(800, 0, 800, 60, GOLD, 5) + path("M720 90 L880 90 L850 60 L750 60 Z", GOLD) + "".join(circ(730 + i * 28, 96, 6, "#fff0c0") for i in range(6))
    # three tiers of boxes
    for t, (y, hh) in enumerate(((150, 150), (330, 150), (510, 150))):
        b += rect(0, y, W, hh, "#5a1822") + rect(0, y - 14, W, 18, GOLD) + rect(0, y + hh - 2, W, 26, "#8a2a34") + rect(0, y + hh - 2, W, 6, GOLD)
        for i in range(0, W, 200):
            b += rect(i + 4, y + 20, 8, hh - 24, "#e0b860") 
        r = R(t + 9)
        for i in range(8):
            cx = 100 + i * 200 + r.uniform(-20, 20)
            if t == 1 and i in (4, 5): continue
            for k in range(r.choice([1, 2, 3])):
                px = cx + k * 34 - 30
                b += circ(px, y + hh - 34, 15, r.choice(["#e4b89a", "#d29c80"])) + path(f"M{px-24} {y+hh+6} C{px-20} {y+hh-26} {px+20} {y+hh-26} {px+24} {y+hh+6} Z", r.choice(["#3a4a7a", "#7a3a4a", "#2a3a2a", "#8a6a3a", "#4a2a5a"]))
        b += glow(100 + t * 400, y + 60, 160, "#ffc873", .3)
    # Olga's box, bright, with her aunt; two dandies lean in
    b += rect(780, 300, 440, 200, "#7a1c2c") + rect(770, 288, 460, 20, GOLD) + glow(1000, 420, 280, "#fff0c0", .55)
    b += aunt(940, 506, 1.1, 1, sit=True, seat="#5a1822", arm=[(14, 56), (30, 86)])
    b += olga(1110, 506, 1.15, -1, sit=True, seat="#5a1822", dress="#e8e4ee")
    b += volkov(1190, 506, 1.0, -1) 
    b += rect(760, 500, 500, 26, "#8a2a34") + rect(760, 500, 500, 6, GOLD)
    # the stalls: dark heads and, in the doorway at the left, Oblomov hemmed in
    r = R(5)
    b += rect(0, 700, W, 200, "#1a0a10")
    for i in range(30):
        x = 40 + i * 54 + r.uniform(-10, 10); y = 760 + (i % 3) * 36
        b += circ(x, y, 24, "#0e0608") + ell(x, y + 50, 40, 36, "#0e0608")
    b += glow(1010, 560, 200, "#ffc873", .25)
    b += rect(150, 560, 280, 340, "#3a1418") + rect(170, 580, 240, 320, "#120608")
    b += oblomov_town(290, 880, 1.5, 1, arm=[(10, 60), (-6, 104)], arm2=[(-10, 60), (4, 108)])
    return b

# ------------------------------------------------------------ 5  the Summer Garden in November: a veiled woman
def summer_garden():
    b = vgrad(0, 0, W, 560, "#c9ccc0", "#e6dcb8", "#f0e2b4")
    b += rect(0, 520, W, 380, "#9a8a60")
    b += vgrad(0, 520, W, 380, "#b8a678", "#6a5a3a")
    # perspective alley, with fallen leaves
    b += path("M760 520 L840 520 L1500 900 L100 900 Z", "#cdb888")
    r = R(4)
    for _ in range(220):
        t = r.random() ** 1.5
        y = 530 + t * 360
        x = r.uniform(780 - 700 * t, 820 + 700 * t)
        b += ell(x, y, 5 + 12 * t, 3 + 5 * t, r.choice(["#a8702c", "#c89a3c", "#8a5a24", "#b8842c"]), op(.8))
    # bare trees along both sides, statues on pedestals
    for i, k in enumerate((0, 1, 2, 3)):
        t = 1 - k * .22
        b += bare_tree(680 - 520 * (t ** 1.4), 520 + 340 * (t ** 1.8), 480 * t + 70, seed=i + 1, sw=14 * t + 3)
        b += bare_tree(920 + 520 * (t ** 1.4), 520 + 340 * (t ** 1.8), 480 * t + 70, seed=i + 8, sw=14 * t + 3)
    for t in (.9, .55, .32):
        for sd in (-1, 1):
            x = 800 + sd * (150 + 440 * t); y = 520 + 330 * t
            b += rect(x - 22 * t, y - 130 * t, 44 * t, 130 * t, "#d8d2c0") + ell(x, y - 150 * t, 20 * t, 34 * t, "#e8e2d2") + circ(x, y - 190 * t, 14 * t, "#e8e2d2")
    # a bench, nannies with cold children, a brisk old gentleman in the distance, crows
    b += rect(1180, 700, 200, 14, "#4a3a2a") + rect(1190, 714, 12, 40, "#2a2018") + rect(1360, 714, 12, 40, "#2a2018")
    b += woman(1070, 640, .9, -1, dress="#5a4a5a", hair="#8a6a44", style="scarf") + child(1010, 646, .9, 1, col="#8a3a3a") + child(1120, 650, .75, -1, col="#3a5a8a")
    b += man(900, 560, .44, 1, coat="#3a3430", style="short", hair="#8a8a8a")
    for x, y, s in ((200, 150, 1.4), (300, 110, 1.1), (1300, 130, 1.3), (1400, 190, 1.0), (520, 100, .9)):
        b += crow(x, y, s)
    # the veiled woman under the bare trees, coming towards him
    b += olga(900, 700, 1.1, -1, dress="#5a5470", arm=[(14, 60), (30, 100)]) + ell(900 - 5 * 1.1 * -1 - 6, 700 - 290 * 1.1, 30, 36, "#1c181e", op(.4))
    # Oblomov stops short, in a heavy coat, in the foreground
    b += oblomov_town(460, 880, 1.8, 1, arm=[(30, 40), (46, 6)], arm2=[(10, 70), (4, 118)])
    b += rect(0, 0, W, 900, "#d8d0b8", 0, op(.08))
    return b

# ------------------------------------------------------------ 6  searching for the norm of life: dusk on the plank walk
def plank_walk():
    b = vgrad(0, 0, W, 560, "#566074", "#8a8a96", "#c8b4a0")
    b += glow(1120, 470, 360, "#ffc873", .25)
    b += hill(470, "#3f4654", 2, 14)
    # a far white church with a dome
    b += rect(260, 380, 90, 90, "#d8d0c0") + path("M250 382 Q305 300 360 382 Z", "#5a6a82") + line(305, 320, 305, 280, GOLD, 5) + line(293, 296, 317, 296, GOLD, 4)
    # wet earth and grass road with ruts, and a plank walkway
    b += rect(0, 470, W, 430, "#4a4438") + vgrad(0, 470, W, 430, "#5a5240", "#2a2620")
    b += path("M0 700 C400 680 900 700 1600 660 L1600 700 C900 740 400 720 0 750 Z", "#3a3226") + ell(500, 780, 220, 18, "#8a949e", op(.5)) + ell(1180, 830, 260, 20, "#8a949e", op(.5))
    for i in range(0, 1700, 90):
        b += path(f"M{i} 610 L{i+84} 606 L{i+104} 650 L{i+10} 656 Z", "#7a5e3c") + line(i + 3, 612, i + 12, 654, "#3a2a1c", 2)
    # long fences with a gate and lit window behind
    b += fence(0, 780, 590, 190, "#5a4a36", "#3a2e22") + fence(1020, 1600, 590, 190, "#5a4a36", "#3a2e22")
    b += rect(820, 380, 160, 130, "#8a6a3a") + path("M800 384 L900 320 L1000 384 Z", "#3a2a24") + rect(850, 420, 40, 56, "#ffc873") + glow(870, 450, 150, "#ffc873", .5)
    b += bare_tree(1380, 600, 380, seed=3) + bare_tree(110, 610, 330, seed=6, sw=12)
    for x, y in ((600, 240), (700, 180), (1240, 280)):
        b += crow(x, y, 1.1)
    # lamp-post
    b += rect(1010, 360, 10, 250, "#2a2a2c") + rect(996, 346, 38, 22, "#c8a050") + glow(1015, 356, 130, "#ffd890", .5)
    # sleet
    b += rain(7, 110, .35, "#d8e0ec")
    # Oblomov walking slowly home, head bent, hands behind his back
    b += oblomov_town(520, 700, 1.7, -1, arm=[(-8, 62), (-22, 100)], arm2=[(-16, 62), (-36, 98)], tilt=8)
    b += ell(520, 705, 80, 10, "#00000040")
    return b

# ------------------------------------------------------------ 7  winter: Olga at the gate
def winter_gate():
    b = vgrad(0, 0, W, 520, "#9eb0c8", "#cdd8e6", "#eaeef4")
    b += hill(480, "#c4d0e0", 2, 12) + hill(520, "#d8e0ec", 5, 10)
    b += snowflakes_ground(520)
    b += path("M0 700 C500 680 1000 720 1600 690 L1600 730 C1000 760 500 720 0 740 Z", "#b4c0d4", None, 0, op(.6))
    # the house, roof heavy with snow, smoke from the chimney
    b += rect(260, 300, 560, 300, "#b88c52") + "".join(rect(260, 300 + k * 36, 560, 3, "#8a6a3a") for k in range(8))
    b += path("M220 304 L540 190 L860 304 Z", "#f0f4fa") + path("M220 304 L540 190 L860 304 L840 318 L540 214 L240 318 Z", "#8a98ac", None, 0, op(.5))
    b += rect(700, 130, 40, 80, "#8a6a52") + rect(694, 122, 52, 14, "#f0f4fa") + "".join(ell(720 + k * 22, 90 - k * 36, 28 + k * 8, 18 + k * 4, "#e4eaf2", op(.7 - k * .12)) for k in range(4))
    for x in (320, 560):
        b += rect(x, 360, 86, 110, "#2a1a14") + rect(x + 8, 368, 70, 94, "#ffc873") + glow(x + 43, 415, 130, "#ffc873", .4) + line(x + 43, 368, x + 43, 462, "#2a1a14", 5) + rect(x - 6, 470, 98, 12, "#f0f4fa")
    b += rect(450, 490, 80, 110, "#2a1812") + rect(436, 580, 108, 20, "#f0f4fa")
    # fence, gate, snow on every post
    b += fence(0, 880, 640, 170, "#8a7a62", "#4a3e2e") + fence(1180, 1600, 640, 170, "#8a7a62", "#4a3e2e")
    for x in range(0, 880, 34 * 3):
        b += ell(x + 16, 640 - 182, 20, 7, "#f0f4fa")
    b += rect(880, 470, 18, 190, "#6a5a42") + rect(1162, 470, 18, 190, "#6a5a42") + ell(889, 470, 22, 9, "#f0f4fa") + ell(1171, 470, 22, 9, "#f0f4fa")
    b += rect(898, 500, 264, 14, "#4a3e2e") + rect(898, 600, 264, 14, "#4a3e2e")
    # the gate swings open; the dog flies at the visitor on its chain
    b += dog_chain(1380, 770, 1.5, -1) + line(1430, 690, 1560, 640, "#2a2a2c", 4) + rect(1546, 560, 22, 130, "#4a3a2a")
    # the carriage waiting at the street's end, with Katya at the door
    b += ell(1210, 610, 100, 10, "#00000025") + horse(1320, 612, .55, -1, "#5a3a28") + path("M1170 470 L1290 468 L1300 600 L1160 604 Z", "#26262e") + circ(1180, 606, 26, "#1c1c20") + circ(1280, 606, 26, "#1c1c20")
    b += woman(1130, 610, .55, 1, dress="#4a3a4a", hair="#3a2a22", style="scarf")
    # Oblomov catches her in his arms at the gate
    b += oblomov(900, 800, 1.8, 1, arm=[(46, 40), (84, 70)], arm2=[(30, 70), (70, 100)])
    b += olga(1060, 800, 1.8, -1, dress="#6a3a54", arm=[(30, 40), (-20, 30)], arm2=[(-12, 62), (-34, 90)])
    return b

ITEMS = [
    dict(name="s05_grove_homecoming", fn=grove_home, part="3.I", para=1,
         alt="Oblomov, glowing with happiness, walks home through a sunlit birch grove; burly Tarantiev waits for him at the dacha gate.",
         focus=[[0.5, 0.55], [0.44, 0.68], [0.74, 0.74]], fx=None, fig=None, art_part=True),
    dict(name="s05_vyborg_yard_hens", fn=vyborg_yard, part="3.II", para=41,
         alt="A tiny yard on the Vyborg side: hens scatter, a black dog strains on its chain, and Agafya Matveevna stands at the porch.",
         focus=[[0.5, 0.55], [0.5, 0.65], [0.85, 0.8]], fx=None,
         fig={"caption": "The yard on the Vyborg side", "caption_ru": "Двор на Выборгской стороне"}, art_part=False),
    dict(name="s05_coffee_and_pretzels", fn=coffee_morning, part="3.III", para=31,
         alt="Autumn morning in the new rooms: Zakhar carries the coffee tray to Oblomov while Anisya peeks from the kitchen door.",
         focus=[[0.5, 0.6], [0.3, 0.8], [0.75, 0.85]], fx=None,
         fig={"caption": "Coffee and pretzels", "caption_ru": "Кофе и крендели"}, art_part=False),
    dict(name="s05_opera_stalls", fn=opera, part="3.IV", para=89,
         alt="At the opera Oblomov stands hemmed in at the back of the stalls, while Olga sits in a bright box with her aunt.",
         focus=[[0.5, 0.5], [0.65, 0.5], [0.2, 0.9]], fx=None,
         fig={"caption": "Oblomov at the opera", "caption_ru": "Обломов в опере"}, art_part=False),
    dict(name="s05_summer_garden_veil", fn=summer_garden, part="3.V", para=18,
         alt="In the bare Summer Garden in late autumn a veiled woman walks toward Oblomov, who stops in disbelief.",
         focus=[[0.5, 0.6], [0.56, 0.7], [0.29, 0.95]], fx="leaves",
         fig={"caption": "Olga in the Summer Garden", "caption_ru": "Ольга в Летнем саду"}, art_part=False),
    dict(name="s05_plank_walk_dusk", fn=plank_walk, part="3.VI", para=47,
         alt="At dusk in sleet Oblomov walks alone along a plank walk past long fences on the Vyborg side, head bent in thought.",
         focus=[[0.5, 0.6], [0.32, 0.78], [0.62, 0.45]], fx="rain", fig=None, art_part=False),
    dict(name="s05_winter_gate", fn=winter_gate, part="3.VII", para=108,
         alt="In winter Olga arrives alone at the gate of the snowy yard, the chained dog barking, and Oblomov catches her by the porch.",
         focus=[[0.5, 0.6], [0.6, 0.85], [0.8, 0.5]], fx="snow",
         fig={"caption": "Olga at the gate", "caption_ru": "Ольга у калитки"}, art_part=False),
]

if __name__ == "__main__":
    meta = [{k: v for k, v in it.items() if k != "fn"} for it in ITEMS]
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
    json.dump(meta, open("art_meta_s05.json", "w"), ensure_ascii=False, indent=1)

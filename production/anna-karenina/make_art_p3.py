#!/usr/bin/env python3
"""Anna Karenina, Part 3: picture maker (13 pictures)."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *

# ---------------------------------------------------------------- cast
def levin(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#7a6a4a"); k.setdefault("trousers", "#3a3228")
    return man(x, y, s, flip, hair="#5a3a24", style="short", beard=("#5a3a24", 50), moust="#5a3a24", wide=1.15, tall=1.04, **k)

def kozny(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#d6cdb4"); k.setdefault("trousers", "#6a6458")
    return man(x, y, s, flip, hair="#a8a29a", style="bald", moust="#a8a29a", wide=1.3, tall=1.06, **k)

def karenin(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#1e1c26"); k.setdefault("trousers", "#17151d")
    return man(x, y, s, flip, hair="#8a8680", style="short", wide=.82, tall=1.1, **k)

def vronsky(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#d8d4c8"); k.setdefault("trousers", "#2a2c4a")
    return man(x, y, s, flip, hair="#2a1c18", style="short", moust="#2a1c18", wide=1.08, tall=1.02, **k)

def nikolai(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#4a4032"); k.setdefault("trousers", "#2a2620")
    return man(x, y, s, flip, hair="#2a2018", style="short", moust="#2a2018", wide=.72, tall=1.1, **k)

def anna(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#d9d3c6")
    return woman(x, y, s * 1.04, flip, hair="#1c141a", style="bun", wide=1.12, **k)

def dolly(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#8a7a6a")
    return woman(x, y, s, flip, hair="#5a3a24", style="scarf", wide=1.1, **k)

def peasant(x, y, s=1.0, flip=1, coat="#e8e2d2", trousers="#5a5446", hair="#4a3424", beard=None, **k):
    return man(x, y, s, flip, coat=coat, trousers=trousers, hair=hair, style="short", beard=beard, shirt=coat, wide=1.0, **k)

def baba(x, y, s=1.0, flip=1, dress="#b04a3a", scarf="#e8e2d2", **k):
    return woman(x, y, s, flip, dress=dress, hair=scarf, style="scarf", wide=1.05, **k)

def kid(x, y, s=1.0, flip=1, col="#efe9dc", hair=BROWN, arm=None):
    return child(x, y, s, flip, col, hair, arm)

def shadow(x, y, rx):
    return ell(x, y, rx, rx * .12, "#00000038")

# ---------------------------------------------------------------- scenery
def cloud(x, y, s, col="#fbf6ea", o=.92):
    return g(ell(0, 0, 150, 30, col) + ell(-50, -24, 70, 34, col) + ell(40, -32, 80, 40, col) + ell(100, -10, 60, 26, col), x, y, s, 1, op(o))

def birch(x, base, h, seed=3, leaf=("#8fbc58", "#7aa84a", "#a6cc6c")):
    r = R(seed)
    b = rect(x - 8, base - h, 16, h, "#e8e2d4") + "".join(rect(x - 8, base - h + 20 + i * 48, 16, 6, "#3a3430") for i in range(int(h / 48)))
    for i in range(3):
        b += path(f"M{x} {base-h*.55+i*26:.0f} Q{x+50} {base-h*.78:.0f} {x+90} {base-h*.7-i*16:.0f}", "none", "#d8d2c4", 6)
    for _ in range(34):
        b += ell(x + r.uniform(-80, 110), base - h + r.uniform(-24, 90), r.uniform(16, 30), r.uniform(9, 16), r.choice(leaf), op(.92))
    return b

def mown(seed, y0, y1, n, cols=("#b8a84a", "#c8b85a", "#a89a42")):
    r = R(seed); b = ""
    for _ in range(n):
        y = r.uniform(y0, y1); x = r.uniform(-50, W)
        L = 60 + (y - y0) * .6
        b += path(f"M{x:.0f} {y:.0f} q{L/2:.0f} {-8:.0f} {L:.0f} {r.uniform(-4,4):.0f}", "none", r.choice(cols), 3 + (y - y0) * .008)
    return b

def haycock(x, y, s=1.0, col="#c9b052"):
    return g(ell(0, -8, 78, 14, "#00000030") + path("M-70 0 C-72 -50 -30 -110 0 -118 C30 -110 72 -50 70 0 Z", col) + path("M-40 -20 C-20 -60 0 -90 10 -108 M20 -20 C24 -50 14 -80 8 -100", "none", "#a8923c", 3), x, y, s)

def flowers(seed, y0, y1, n, cols=("#f4f0e8", "#f2d24a", "#d8689a")):
    r = R(seed); b = ""
    for _ in range(n):
        x, y = r.uniform(0, W), r.uniform(y0, y1)
        b += circ(x, y, 3 + (y - y0) * .004, r.choice(cols))
    return b

def scythe(x, y, s=1.0, flip=1):
    """Standalone scythe, handle from (0,-190) to (110,-6), blade forward."""
    return g(line(0, -190, 110, -6, "#8a6a40", 7) + path("M110 -6 Q190 -34 260 -22 Q200 -12 118 4 Z", "#cfd6de") + line(40, -128, 52, -146, "#8a6a40", 6), x, y, s, flip)

def mower(x, y, s=1.0, flip=1, coat="#e8e2d2", trousers="#5a5446", hair="#4a3424", beard=None, lev=False):
    kw = dict(arm=[(20, 70), (36, 130)], arm2=[(-4, 64), (58, 160)], tilt=8)
    if lev:
        m = levin(0, 0, 1, 1, coat=coat, trousers=trousers, shirt=coat, **kw)
    else:
        m = peasant(0, 0, 1, 1, coat, trousers, hair, beard, **kw)
    sc = line(3, -194, 131, -6, "#8a6a40", 7) + path("M131 -6 Q205 -38 280 -24 Q215 -10 140 4 Z", "#cfd6de")
    return g(m + sc, x, y, s, flip)

# ---------------------------------------------------------------- 1. opener: the brothers, the village in June
def opener():
    b = vgrad(0, 0, W, 560, "#8cc2e0", "#cfe4e6", "#f6ecc8")
    b += cloud(300, 120, 1.0) + cloud(1100, 80, .9) + cloud(760, 190, .55)
    b += hill(470, "#9ab870", 3, 20) + hill(540, "#7ea45a", 7, 24)
    # strips of fields: rye grey-green, dark ploughed, pale oats
    r = R(5)
    for i, c in enumerate(("#a9b58a", "#6e5a40", "#c8bf7a", "#8fa86c", "#5a4a36", "#b4b87a")):
        x = 380 + i * 190
        b += path(f"M{x} 520 L{x+230} 520 L{x+330+i*40} 760 L{x-140} 760 Z", c, e=op(.95))
        for k in range(7):
            b += line(x + k * 36, 530, x - 100 + k * 70 + i * 6, 758, "#00000020", 3)
    b += "".join(ell(1180 + i * 60, 650 + (i % 2) * 20, 22, 8, "#4a3a2c", op(.7)) for i in range(5))
    b += g(rect(-50, -40, 100, 34, "#6a4a2a", 4) + circ(-30, -2, 18, "#4a3220") + circ(30, -2, 18, "#4a3220"), 1280, 590, .55)
    b += horse(1220, 600, .3, 1, "#7a5a3a") + peasant(1180, 600, .3, 1)
    # the manor garden, foreground lawn
    b += path("M0 700 C400 670 1000 680 1600 710 L1600 900 L0 900 Z", "#6e9a4a") + tufts(8, 720, 880, 90, "#4a7a30")
    b += house(240, 560, .85, "#e4d8b8", "#6a8a5a") + tree(80, 700, 330, seed=9) + tree(1500, 720, 380, seed=4)
    # linden over a bench; Koznyshev reading, Levin hurrying toward the field
    b += tree(640, 770, 420, seed=2, leaf=("#4a7a3a", "#5a8a44", "#3a6a2e"))
    b += rect(560, 700, 220, 14, "#5a3a24", 4) + rect(572, 712, 12, 56, "#4a2e1c") + rect(754, 712, 12, 56, "#4a2e1c") + rect(560, 640, 220, 12, "#5a3a24", 4)
    b += shadow(660, 780, 150)
    b += kozny(650, 776, 1.0, 1, sit=True, arm=[(20, 70), (66, 92)], arm2=[(10, 80), (52, 100)])
    b += rect(704, 676, 46, 32, "#6a2a30", 3) + rect(708, 682, 38, 4, "#efe6d2")
    b += shadow(960, 800, 80) + levin(960, 800, 1.0, 1, coat="#8a7a52", arm=[(40, 40), (80, 14)], arm2=[(30, 60), (70, 34)])
    b += path("M1010 640 q30 -40 70 -40", "none", "#8a7a52", 0)
    b += "".join(path(f"M{x} {y} q8 -8 16 0 q8 -8 16 0", "none", "#2a2a32", 3) for x, y in ((520, 220), (580, 190), (690, 250)))
    return b

# ---------------------------------------------------------------- 2. the long row of mowers on the meadow (3.IV.22)
def mowers_row():
    b = vgrad(0, 0, W, 420, "#9ec8e4", "#d4e6e4", "#f6ecc6")
    b += cloud(260, 110, 1.0) + cloud(1160, 150, .8) + cloud(720, 60, .5)
    b += hill(330, "#8aab62", 2, 22) + hill(380, "#6e9a50", 6, 20)
    # shaded cut part of the meadow and the old dam
    b += path("M0 450 C500 420 1100 430 1600 460 L1600 900 L0 900 Z", "#a8b860")
    b += path("M0 560 C400 520 900 540 1600 580 L1600 900 L0 900 Z", "#b6c06a")
    b += mown(4, 600, 880, 90) + tufts(3, 470, 560, 70, "#7a9a40") + flowers(5, 470, 880, 90)
    b += path("M0 470 C200 440 500 460 760 480 L760 520 L0 520 Z", "#4a6a40", e=op(.6))
    # trees and bushes at the stream
    b += tree(1440, 520, 330, seed=3) + tree(1300, 500, 240, seed=7, leaf=("#5a7a3a", "#4a6a32", "#6a8a44"))
    b += ell(210, 500, 150, 34, "#4a6a3a") + ell(120, 480, 90, 40, "#3f5a34")
    # the file of mowers receding diagonally: far (small) to near (large)
    cols = ["#e8e2d2", "#d8c8a8", "#c8d2e0", "#e6d4b0", "#e8e2d2", "#bcc8b0", "#e8e2d2", "#d8c8a8"]
    pos = [(960, 520), (900, 540), (840, 562), (778, 586), (708, 612), (628, 642), (538, 676), (436, 714)]
    for i, (x, y) in enumerate(pos):
        sc = .26 + i * .04
        b += shadow(x + 10, y + 4, 60 * sc * 2) + mower(x, y, sc, 1, coat=cols[i], hair="#3a2a20", beard=("#8a8680", 40) if i == 2 else None)
    b += mower(300, 770, .62, 1, coat="#e8e2d2", beard=("#cfc9c0", 50), hair="#cfc9c0")
    # Levin at the roadside with his horse, about to start
    b += horse(1100, 730, .34, -1) + levin(1030, 780, .5, -1, coat="#8a7a52")
    b += scythe(1160, 790, .5, -1)
    return b

# ---------------------------------------------------------------- 3. three mowers close (3.V.2)
def mowing_close():
    b = vgrad(0, 0, W, 460, "#c4dcea", "#e8eadc", "#fbf0cc")
    b += glow(1250, 120, 300, "#fff2b0", .6) + circ(1250, 120, 56, "#fff8d0", op(.95)) + cloud(380, 140, .9, "#fffaf0", .8)
    b += hill(360, "#a4b872", 4, 18) + hill(430, "#8aa860", 9, 20)
    b += path("M0 440 L1600 440 L1600 900 L0 900 Z", "#b2bd64") + path("M0 560 C500 540 1100 540 1600 580 L1600 900 L0 900 Z", "#c0c470")
    b += tufts(6, 460, 560, 80, "#6a9040") + flowers(2, 450, 880, 120)
    # standing grass wall on the right, cut swaths on the left
    b += mown(11, 560, 890, 130, ("#a8984a", "#bca95a", "#9a8a40", "#8fa04a"))
    b += "".join(path(f"M{1250+i*70} 640 l{-4+i%3} {-60}", "none", "#7a9a40", 4) for i in range(6))
    # the staggered row: old man leading, Levin, young Mishka
    ys = [(1080, 640, 1.0), (800, 740, 1.12), (500, 840, 1.22)]
    b += shadow(1090, 646, 110) + mower(1080, 640, .95, 1, coat="#e8e2d2", beard=("#d0cbc2", 60), hair="#d0cbc2")
    b += shadow(800, 748, 120) + mower(800, 740, 1.08, 1, coat="#eae4d4", lev=True)
    b += shadow(500, 848, 130) + mower(500, 840, 1.2, 1, coat="#c8504a", hair="#a8803a", trousers="#6a6a5a")
    # blue-bottle, fallen swaths, a jug of kvas in the grass
    b += ell(1320, 760, 26, 30, "#5a6a58") + rect(1306, 712, 28, 16, "#5a6a58", 3)
    b += g(rect(-12, -44, 24, 44, "#8a5a38", 4) + rect(-8, -52, 16, 10, "#6a4428"), 1360, 800, 1.2)
    return b

# ---------------------------------------------------------------- 4. the mowers' noon meal (3.V.15)
def noon_meal():
    b = vgrad(0, 0, W, 400, "#a8d0e8", "#dfeae0", "#f8eec8")
    b += cloud(1220, 100, .9) + cloud(300, 150, .7)
    b += hill(350, "#8aab62", 5, 20)
    # river with alders on the left
    b += path("M0 440 C300 420 600 470 900 440 L1000 520 C700 560 300 540 0 560 Z", "#7aa8c4") + path("M0 470 C300 450 600 495 900 468", "none", "#d8ecf4", 3, op(.6))
    b += "".join(tree(x, 460, h, seed=x, leaf=("#4a7a48", "#5a8a52", "#3a6a3e")) for x, h in ((120, 300), (300, 250), (1500, 320)))
    b += path("M0 540 C600 520 1100 530 1600 560 L1600 900 L0 900 Z", "#b8c06a") + tufts(4, 560, 880, 80, "#7a9a40") + flowers(8, 560, 880, 80)
    b += mown(6, 560, 880, 60)
    b += haycock(1380, 620, .7) + haycock(160, 640, .8)
    # scythes leaning on a bush, kaftans in a heap
    b += ell(1140, 640, 80, 46, "#4a6a3a") + ell(1190, 620, 50, 40, "#3f5a34")
    for i in range(4):
        b += scythe(1060 + i * 20, 650, .55 + .02 * i, -1) if False else line(1080 + i * 22, 650, 1210 + i * 26, 470, "#8a6a40", 6) + path(f"M{1210+i*26} 470 Q{1180+i*26} 440 {1120+i*26} 436 Q{1170+i*26} 458 {1204+i*26} 478 Z", "#cfd6de")
    b += ell(380, 760, 90, 28, "#6a5a40") + ell(340, 744, 60, 30, "#8a4a3a") + ell(420, 748, 50, 24, "#5a6a7a")
    # circle on the grass around the wooden bowl
    b += ell(800, 800, 340, 60, "#00000022") + ell(800, 790, 330, 52, "#a6b058")
    mound = lambda x, y: ell(x, y - 40, 86, 48, "#d0b858") + ell(x + 10, y - 56, 52, 30, "#dcc468")
    b += mound(540, 800) + peasant(530, 800, 1.0, 1, coat="#c8504a", sit=True, arm=[(20, 70), (80, 100)])
    b += mound(1060, 810) + peasant(1070, 810, 1.0, -1, coat="#dcd6c4", beard=("#d0cbc2", 60), hair="#d0cbc2", sit=True, arm=[(20, 70), (70, 96)])
    b += mound(720, 860) + levin(700, 860, 1.0, 1, coat="#eae4d4", shirt="#eae4d4", sit=True, arm=[(20, 70), (80, 100)])
    b += mound(930, 862) + peasant(930, 862, 1.0, -1, coat="#9ab0c4", sit=True, arm=[(20, 70), (60, 104)])
    b += ell(800, 830, 70, 20, "#4a2e1c") + ell(800, 822, 60, 14, "#d8c890") + ell(790, 818, 18, 8, "#b0803c") + line(770, 812, 760, 790, "#8a6a40", 4)
    b += g(rect(-12, -44, 24, 44, "#8a5a38", 4) + rect(-8, -52, 16, 10, "#6a4428"), 860, 850, 1.1)
    return b

# ---------------------------------------------------------------- the coach and carriage helpers
def wheel(x, y, r, col="#3a2a20"):
    b = circ(x, y, r, "none", f'stroke="{col}" stroke-width="9"') + circ(x, y, 10, col)
    for k in range(8):
        a = k * math.pi / 4
        b += line(x, y, x + r * math.cos(a), y + r * math.sin(a), col, 4)
    return b

# ---------------------------------------------------------------- 5. Dolly with the children driving to church (3.VIII.4)
def church_drive():
    b = vgrad(0, 0, W, 520, "#9cc8e6", "#d8e8e6", "#f6efcf")
    b += cloud(280, 120, 1.0) + cloud(1120, 160, .8)
    b += hill(430, "#9ab870", 3, 18) + hill(480, "#7ea45a", 8, 20)
    # rye fields and the village church with a green dome on the horizon
    b += path("M0 520 L1600 520 L1600 900 L0 900 Z", "#b8b46a") + "".join(path(f"M0 {540+i*38} C500 {528+i*38} 1000 {550+i*38} 1600 {540+i*38}", "none", c, 22) for i, c in enumerate(("#a8b36a", "#b6b872", "#9aaa60", "#aab468", "#8fa458", "#a2b062", "#9aaa60", "#8fa458")))
    b += rect(1180, 370, 80, 130, "#efe8d4") + path("M1170 372 L1220 316 L1270 372 Z", "#4a7a5a") + circ(1220, 302, 20, "#d9a850") + line(1220, 282, 1220, 252, "#d9a850", 4)
    b += rect(1260, 440, 100, 66, "#efe8d4") + path("M1252 442 L1310 400 L1368 442 Z", "#6a4a3a")
    b += "".join(rect(1100 + i * 90, 470, 70, 34, "#c8b890") + path(f"M{1092+i*90} 472 L{1135+i*90} 444 L{1178+i*90} 472 Z", "#7a5a3a") for i in range(3) if i != 2)
    # dusty road
    b += path("M0 700 C500 680 1100 690 1600 720 L1600 900 L0 900 Z", "#c8b48a") + path("M0 780 C500 760 1100 770 1600 800", "none", "#a89468", 6, op(.6)) + tufts(2, 720, 880, 40, "#8a9a4a")
    b += birch(100, 700, 380, 3) + birch(1500, 690, 340, 5)
    # horses first, then the carriage
    b += shadow(1180, 810, 160) + horse(1130, 800, .8, 1, "#2a2220") + horse(1320, 790, .72, 1, "#a8743c")
    b += line(880, 690, 1170, 650, "#2a1a10", 6) + line(900, 700, 1340, 650, "#2a1a10", 5)
    cx, cy, cs = 640, 800, 1.18
    inner = ""
    # driver Terenty on the box, kids and Dolly behind the front panel
    inner += man(60, -70, 1, 1, coat="#2a3a5a", trousers="#2a2a30", hair="#4a3a2a", beard=("#4a3a2a", 50), sit=True, arm=[(40, 60), (110, 70)], arm2=[(30, 60), (100, 80)])
    inner += dolly(-70, -70, 1, 1, dress="#9a6a82", sit=True, arm=[(14, 60), (46, 88)])
    inner += kid(20, -70, 1.15, 1, "#f4efe4", "#d8b068") + kid(-130, -70, 1.1, 1, "#f4efe4", "#8a5a34") + kid(-30, -70, 1.0, 1, "#8ab0d8", "#c89850") + kid(-170, -70, .9, 1, "#e8a0b0", "#6a4a28")
    inner += path("M-200 -70 L-190 -190 L-110 -190 L-100 -70 Z", "#e8e4dc", e=op(0))
    inner += path("M-200 -70 C-210 -140 -190 -180 160 -180 C200 -160 200 -110 196 -70 Z", "#5a3a8a")
    inner += rect(-200, -118, 400, 10, "#d9a850") + path("M-210 -180 C-250 -240 -210 -300 -160 -300 C-140 -250 -170 -200 -190 -180 Z", "#2a2630")
    inner += wheel(-120, -64, 64, "#2a1a14") + wheel(130, -52, 52, "#2a1a14")
    b += shadow(640, 806, 240) + g(inner, cx, cy, cs)
    b += "".join(path(f"M{x} {y} q8 -8 16 0 q8 -8 16 0", "none", "#2a2a32", 3) for x, y in ((640, 210), (700, 180), (780, 230)))
    return b

# ---------------------------------------------------------------- 6. the bathing place (3.VIII.16)
def bathing():
    b = vgrad(0, 0, W, 460, "#9ccae8", "#d6e8e6", "#f6efcf")
    b += cloud(240, 110, .9) + cloud(1200, 90, 1.0)
    b += hill(360, "#7a9e5c", 4, 22)
    # birches on both banks
    b += birch(140, 520, 420, 2) + birch(300, 500, 340, 6) + birch(1420, 520, 440, 4) + birch(1260, 500, 340, 9)
    # the river
    b += path("M0 470 C400 450 1000 470 1600 460 L1600 600 C1000 620 400 600 0 610 Z", "#6aa0c4") + path("M0 510 C300 500 700 520 1000 506", "none", "#d8ecf4", 3, op(.6)) + path("M300 560 C500 552 800 566 1100 556", "none", "#d8ecf4", 3, op(.5))
    # grass bank
    b += path("M0 590 C500 580 1100 590 1600 600 L1600 900 L0 900 Z", "#7ea84e") + tufts(5, 620, 880, 100, "#5a8a38") + flowers(3, 620, 880, 40)
    # the straw-screen bathing hut
    hx = 880
    b += rect(hx, 400, 240, 190, "#d6bd78") + "".join(line(hx + i * 30, 400, hx + i * 30, 590, "#b89a50", 4) for i in range(9)) + path(f"M{hx-14} 404 L{hx+120} 346 L{hx+254} 404 Z", "#b89a50")
    b += rect(hx + 88, 480, 64, 110, "#6a4a2a", 3) + line(hx - 10, 590, hx + 250, 590, "#5a4a2a", 8)
    # the carriage waiting in the birch shade, horses unhitched
    b += horse(520, 690, .5, 1, "#2a2220") + shadow(520, 692, 110) + horse(700, 680, .46, -1, "#a8743c") + shadow(700, 682, 90)
    b += man(1090, 700, .5, -1, coat="#2a3a5a", trousers="#2a2a30", hair="#4a3a2a", beard=("#4a3a2a", 50), sit=True, seat="#8a6a40") if False else peasant(1100, 710, .6, -1, coat="#2a3a5a", beard=("#4a3a2a", 50))
    # children in white towels, wet dark hair; Dolly drying the baby
    for x, y, sc, fl, col in ((300, 800, 1.25, 1, "#f4f0e6"), (430, 840, 1.1, 1, "#f0d6dc"), (560, 810, 1.0, -1, "#f4f0e6"), (690, 850, 1.2, 1, "#e6eef4"), (800, 800, .95, -1, "#f4f0e6")):
        b += shadow(x, y + 4, 40 * sc) + kid(x, y, sc, fl, col, "#5a4a3a")
    b += shadow(180, 830, 90) + dolly(180, 830, 1.1, 1, dress="#9a8a6a", arm=[(20, 70), (60, 80)])
    b += ell(236, 700, 22, 18, "#f4f0e6") + circ(244, 680, 11, SKIN)
    # peasant women in their best, hesitating at the right
    b += baba(1280, 790, .95, -1, dress="#c04a3a", scarf="#e8d84a") + baba(1400, 800, 1.0, -1, dress="#4a6aa8", scarf="#e8e2d2") + baba(1510, 830, 1.0, -1, dress="#8a4a7a", scarf="#d0603a")
    b += "".join(shadow(x, y + 2, 50) for x, y in ((1280, 790), (1400, 800), (1510, 830)))
    return b

# ---------------------------------------------------------------- 7. Levin meets Dolly on the road (3.IX.1)
def levin_dolly():
    b = vgrad(0, 0, W, 520, "#a4cce8", "#e4ecdc", "#f8e8be")
    b += glow(1380, 300, 420, "#ffe0a0", .45) + cloud(380, 130, 1.0, "#fff6e0") + cloud(1000, 70, .6, "#fff6e0")
    b += hill(400, "#88a860", 6, 20) + hill(460, "#6e9650", 2, 18)
    b += "".join(path(f"M0 {500+i*40} C400 {488+i*40} 1000 {510+i*40} 1600 {500+i*40}", "none", c, 26) for i, c in enumerate(("#c8bc72", "#b8bc6e", "#c4b668", "#aab466")))
    b += path("M0 700 C500 650 1000 690 1600 640 L1600 900 L0 900 Z", "#8aa656") + path("M-100 790 C400 700 900 720 1700 690 L1700 800 C1000 790 500 800 -100 890 Z", "#cdb98c") + path("M0 840 C500 770 1000 780 1600 760", "none", "#b09a70", 6, op(.6))
    b += tufts(3, 700, 890, 90, "#5a8a38") + flowers(9, 700, 890, 60)
    b += birch(1480, 700, 400, 11) + birch(90, 720, 360, 5)
    # carriage and horses far on the road to the left
    far = wheel(-110, -50, 46, "#2a1a14") + wheel(100, -42, 38, "#2a1a14") + path("M-170 -50 C-180 -100 -160 -140 130 -140 C160 -120 160 -90 150 -50 Z", "#5a3a8a")
    b += g(far, 330, 690, .55) + horse(520, 686, .26, 1, "#2a2220") + horse(580, 682, .24, 1, "#a8743c")
    # Dolly with the wet-haired brood around her
    b += shadow(660, 830, 260)
    b += dolly(700, 830, 1.12, 1, dress="#9a8a6a", arm=[(20, 70), (60, 76)], arm2=[(-6, 70), (24, 108)])
    for x, y, sc, fl, col in ((520, 850, 1.3, 1, "#f4efe4"), (590, 880, 1.1, 1, "#e8a0b0"), (840, 860, 1.2, -1, "#8ab0d8"), (900, 890, .95, -1, "#f4efe4"), (460, 800, 1.0, 1, "#f4efe4")):
        b += kid(x, y, sc, fl, col, "#5a4a3a")
    # Levin in grey hat and grey coat approaching, wide and warm
    b += shadow(1150, 840, 120) + levin(1150, 840, 1.12, -1, coat="#8a8a8a", trousers="#5a5a5a", arm=[(30, 50), (60, 26)])
    b += g(ell(6, -336, 40, 9, "#7a7a7a") + path("M-22 -336 C-22 -372 34 -372 34 -336 Z", "#8a8a8a"), 1150, 840, 1.12, -1)
    return b

# ---------------------------------------------------------------- 8. the last load of hay (3.XI.3)
def haycart():
    b = vgrad(0, 0, W, 520, "#a8cfe8", "#e6ebd8", "#fbe8b6")
    b += glow(300, 360, 500, "#ffe0a0", .5) + cloud(1120, 120, 1.1) + cloud(420, 90, .7)
    b += hill(430, "#9ab36a", 4, 24) + hill(500, "#7fa056", 7, 20)
    b += path("M0 560 C600 520 1000 580 1600 540 L1600 900 L0 900 Z", "#bfc06a") + path("M0 600 C400 570 900 640 1100 700 L700 900 L0 900 Z", "#6a9ab0", e=op(.0))
    b += path("M1180 540 C1300 560 1500 580 1600 620 L1600 520 L1180 500 Z", "#6a98b4") + tufts(2, 600, 880, 90, "#6a9040") + mown(12, 640, 890, 80)
    # rows of haycocks across the field
    for i, (x, y, sc) in enumerate(((120, 640, .5), (330, 625, .46), (540, 650, .54), (1380, 700, .8), (1500, 770, .95), (200, 790, .9))):
        b += haycock(x, y, sc)
    b += tree(1480, 560, 260, seed=14, leaf=("#4a7a48", "#5a8a52", "#3a6a3e"))
    # line of women with rakes working toward the cart
    cols = [("#c04a3a", "#e8d84a"), ("#4a6aa8", "#e8e2d2"), ("#d8a030", "#c04a3a"), ("#8a4a7a", "#e8e2d2"), ("#c04a3a", "#4a6aa8")]
    for i, (dr, sk) in enumerate(cols):
        x, y = 360 + i * 100, 650 + i * 14
        b += shadow(x, y + 2, 34) + baba(x, y, .42, 1, dress=dr, scarf=sk, arm=[(20, 70), (50, 120)])
        b += line(x + 14, y - 70, x + 44, y - 18, "#8a6a40", 3)
    # the cart: tall hay load, young Ivan on top, his wife with a rake beside
    cx, cy = 900, 790
    cart = rect(-190, -64, 380, 28, "#7a5a38", 4) + wheel(-110, -56, 60, "#3a2a20") + wheel(110, -56, 60, "#3a2a20")
    cart += path("M-220 -64 C-250 -200 -190 -340 -60 -380 C60 -420 210 -340 240 -230 C250 -150 230 -90 200 -64 Z", "#d8bc58") + path("M-180 -120 C-120 -220 0 -300 100 -300 M-60 -90 C0 -200 90 -250 170 -250", "none", "#b89a3c", 5)
    b += shadow(cx, cy + 8, 280) + g(cart, cx, cy, 1.0) + horse(cx + 360, cy + 4, .72, 1, "#a8743c")
    b += line(cx + 200, cy - 80, cx + 260, cy - 130, "#2a1a10", 5)
    b += peasant(cx + 20, cy - 396, .5, 1, coat="#c8d2e0", hair="#a8803a", sit=True) if False else peasant(cx + 40, cy - 350, .5, 1, coat="#c8d2e0", hair="#a8803a", arm=[(20, 60), (50, 30)])
    b += baba(cx - 280, cy + 20, .78, 1, dress="#c04a3a", scarf="#e8d84a", arm=[(20, 70), (50, 110)]) + line(cx - 248, cy - 190, cx - 190, cy + 10, "#8a6a40", 5)
    # the old man and Levin resting on the grass in the foreground
    b += ell(300, 830, 160, 30, "#00000022") + ell(300, 845, 60, 20, "#4a6a3a")
    b += ell(250, 790, 80, 44, "#d0b858") + ell(430, 800, 80, 44, "#d0b858")
    b += peasant(240, 850, 1.0, 1, coat="#a89a78", beard=("#cfc9c0", 56), hair="#cfc9c0", sit=True, arm=[(20, 60), (60, 90)])
    b += levin(420, 860, 1.0, -1, coat="#8a7a52", sit=True, arm=[(24, 60), (60, 84)])
    return b

# ---------------------------------------------------------------- 9. dawn: the carriage on the road (3.XII.10)
def dawn_carriage():
    b = vgrad(0, 0, W, 560, "#6e6c8a", "#b8a4a8", "#f2c8a0", "#f8dfb8")
    b += "".join(circ(x, y, r, "#f6f2e0", op(o)) for x, y, r, o in ((200, 60, 1.6, .7), (520, 110, 1.2, .5), (1160, 50, 1.8, .7), (880, 90, 1.2, .4), (1400, 140, 1.4, .5)))
    # the mother-of-pearl shell of white lambs' clouds
    shell = ""
    for i in range(9):
        shell += ell(520 + i * 54, 250 - abs(i - 4) * 14, 78, 26, ("#f8ece8", "#f2d8dc", "#e8d4e8")[i % 3], op(.88))
    for i in range(6):
        shell += ell(580 + i * 56, 210 - abs(i - 2.5) * 12, 60, 18, "#fff6ee", op(.8))
    b += shell + ell(820, 330, 340, 22, "#fbe0c8", op(.7)) + ell(1200, 300, 200, 16, "#f6d0c0", op(.6))
    b += glow(1280, 520, 520, "#ffc890", .55)
    b += hill(520, "#7a8a78", 3, 14) + hill(570, "#5e7466", 8, 18)
    # mist in the hollows
    b += ell(400, 600, 520, 28, "#e6dede", op(.5)) + ell(1200, 590, 440, 24, "#e6dede", op(.45))
    # the meadow, haystacks as dark shapes, a road curving to the right
    b += path("M0 590 C500 570 1000 580 1600 600 L1600 900 L0 900 Z", "#6a8062") + tufts(5, 640, 880, 110, "#4a6a48")
    b += path("M-100 880 C300 780 700 700 1100 650 C1300 624 1500 616 1700 620 L1700 660 C1500 660 1300 670 1100 706 C700 770 400 860 100 920 Z", "#8a7a70")
    b += "".join(haycock(x, y, sc, "#6a6a52") for x, y, sc in ((180, 700, .9), (360, 680, .7), (1450, 700, .8), (1230, 640, .5), (90, 820, 1.2)))
    # the carriage, small, with four horses and a lantern, going left to right
    cx, cy, s = 760, 660, .34
    car = path("M-180 -60 C-190 -130 -150 -220 -30 -230 C100 -240 170 -190 180 -60 Z", "#3a2a2e") + rect(-190, -76, 380, 16, "#2a1c20", 3) + wheel(-110, -50, 54, "#1c1214") + wheel(120, -44, 44, "#1c1214")
    car += rect(-60, -190, 90, 56, "#f0c070", 6, op(.85)) + glow(-10, -160, 80, "#ffd88a", .6)
    b += shadow(cx + 40, cy + 6, 120) + g(car, cx, cy, s) + horse(cx + 190, cy + 2, .26, 1, "#3a2c2a") + horse(cx + 250, cy - 6, .24, 1, "#4a3a34") + horse(cx + 320, cy - 12, .22, 1, "#3a2c2a")
    # Levin by the road, small, looking after it
    b += shadow(470, 760, 40) + levin(470, 760, .52, 1, coat="#6a5a42", arm=[(20, 70), (36, 110)])
    return b

# ---------------------------------------------------------------- 10. Karenin's study in Petersburg (3.XIV.3)
def karenin_study():
    b = wall("#2f3040", "#2a2b38", "#2a1c1a", 640)
    # tall window with cold evening light, shelves of bound volumes on the right wall
    b += window(150, 130, 260, 360, sky=("#3a4a6a", "#8a8aa0"), rain=False, curtain="#4a2a34", garden=False)
    b += rect(1140, 110, 380, 440, "#2a1c16", 4)
    for i in range(4):
        y = 130 + i * 106
        b += rect(1150, y + 82, 360, 10, "#4a3220")
        r = R(i + 3)
        x = 1156
        while x < 1496:
            w_ = r.uniform(18, 32)
            b += rect(x, y + r.uniform(0, 24), w_, 82 - 0, r.choice(["#6a2a2a", "#2a4a3a", "#3a3a5a", "#7a5a2a", "#4a3a2a"]), 2)
            x += w_ + 3
    b += frame(660, 110, 150, 190, "#4a4a58")
    # the great writing desk
    b += rug(840, 800, 600, "#3a2a3a")
    b += table(920, 570, 820, 200, "#2a4a3a")
    b += rect(560, 566, 740, 12, "#d9a850", 3, op(.0))
    b += rect(620, 548, 220, 18, "#efe6d2", 2) + line(640, 556, 800, 556, "#8a8070", 2)     # the letter
    b += rect(700, 536, 60, 6, "#efe6d2", 2)
    b += line(920, 556, 1060, 530, "#d9d2c2", 10) + line(1060, 530, 1090, 524, "#2a2a30", 5)     # the massive paper knife
    b += rect(1000, 520, 28, 30, "#1a1a20", 4) + line(1014, 520, 1030, 470, "#e8e0d0", 3)      # ink well and pen
    b += lamp(1180, 568, 1.0, "#3a7a5a")
    # a chair, and Karenin writing: tall, stooped, grey, large ears
    b += karenin(480, 820, 1.0, 1, sit=True, seat="#4a2e1c", arm=[(24, 54), (116, 44)], arm2=[(10, 62), (84, 50)], tilt=8)
    b += cup(1290, 570, .9) + line(1290, 540, 1290, 520, "#e8e0d0", 3, op(.4))
    b += glow(560, 620, 340, "#ffc873", .18)
    return b

# ---------------------------------------------------------------- 11. Anna, Seryozha and the peaches (3.XV.15)
def anna_seryozha():
    b = wall("#e6dcc4", "#d8caa8", "#8a6a4a", 660)
    b += window(1040, 100, 420, 440, sky=("#a8d0ec", "#e0ecec"), rain=False, curtain="#c8a0a0", garden=True)
    # aspens outside, shaken by the wind
    b += "".join(tree(x, 540, h, seed=x, leaf=("#8ab04a", "#a0c458", "#7a9e3e")) for x, h in ((1120, 220), (1360, 260)))
    b += rug(640, 780, 560, "#a8626a")
    b += frame(160, 130, 190, 240, "#6a8a72")
    # table with a dish of peaches
    b += table(1150, 640, 360, 190, "#f4efe2")
    b += ell(1150, 636, 100, 18, "#efe6d2") + "".join(circ(1110 + i * 28, 618 - (i % 2) * 14, 24, c) for i, c in enumerate(("#f2a870", "#f4b880", "#eea060", "#f6b888")))
    b += circ(1250, 624, 22, "#f2a870") + path("M1244 606 q8 -14 20 -8", "none", "#5a8a38", 5)
    # governess in grey, severe, with a bun
    b += shadow(260, 810, 80) + woman(260, 810, 1.12, 1, dress="#6a6a74", hair="#8a8680", style="bun", wide=1.05, arm=[(8, 60), (30, 80)], arm2=[(-10, 60), (6, 90)])
    # Seryozha: a boy of eight in a sailor blouse, head down
    b += shadow(700, 840, 70) + kid(700, 840, 1.35, 1, "#2a3a6a", "#c89850", arm=[(10, 56), (26, 74)])
    b += path("M668 638 L700 676 L734 638", "none", "#f4efe4", 7) if False else ""
    # Anna kneeling toward him / bending, hand on his shoulder
    b += shadow(560, 850, 110) + anna(560, 850, 1.0, 1, dress="#e8e2d4", tilt=-6, arm=[(30, 50), (92, 52)], arm2=[(10, 70), (60, 90)])
    return b

# ---------------------------------------------------------------- 12. Anna and Vronsky in Vrede's garden (3.XXII.6)
def vrede_garden():
    b = vgrad(0, 0, W, 560, "#aac4dc", "#f0d8b0", "#f8c890")
    b += glow(800, 360, 520, "#ffd890", .6) + cloud(260, 150, .9, "#fbeedd") + cloud(1260, 110, .8, "#fbeedd")
    b += hill(520, "#6a7a58", 3, 16)
    # the avenue of limes in perspective
    b += path("M0 900 L560 500 L1040 500 L1600 900 Z", "#c8b08a") + path("M560 500 L1040 500 L1000 520 L600 520 Z", "#b89c76")
    for k in range(7):
        t = k / 7
        yl = 520 + t * t * 380
        xl = 520 - t * 460 - 40
        xr = 1080 + t * 460 + 40
        h = 230 + t * 380
        b += tree(xl, yl + 40, h, seed=k + 1, leaf=("#3f6a38", "#4e7a40", "#33582c")) + tree(xr, yl + 40, h, seed=k + 20, leaf=("#3f6a38", "#4e7a40", "#33582c"))
    b += glow(800, 520, 260, "#ffe0a0", .6)
    # the iron railings and the carriage waiting at the gate, far
    b += "".join(line(1130 + i * 26, 470, 1130 + i * 26, 520, "#2a2a32", 3) for i in range(14)) + line(1130, 480, 1480, 480, "#2a2a32", 4) + line(1130, 512, 1480, 512, "#2a2a32", 4)
    b += g(wheel(-60, -30, 28, "#1c1214") + wheel(60, -26, 24, "#1c1214") + path("M-90 -30 C-96 -70 -70 -100 70 -100 C90 -80 90 -50 84 -30 Z", "#3a2a2e"), 1340, 540, .48) + horse(1430, 536, .17, 1, "#2a2220") 
    # two ladies, tiny, approaching along the avenue
    b += baba(700, 580, .2, -1, dress="#7a6a8a", scarf="#2a2630") + baba(740, 584, .2, -1, dress="#8a5a5a", scarf="#2a2630")
    # Anna and Vronsky walking, close, he bent toward her
    b += shadow(540, 840, 150)
    b += anna(480, 840, 1.12, 1, dress="#2a2a38", arm=[(20, 70), (40, 100)], tilt=-3)
    b += path("M440 520 C440 470 540 466 556 520 Z", "#2a2a38") if False else ""
    b += vronsky(610, 840, 1.1, -1, coat="#d2d0c4", trousers="#2a2c4a", arm=[(30, 60), (60, 90)], tilt=-8)
    return b

# ---------------------------------------------------------------- 13. Nikolai arrives at night (3.XXXI.4)
def nikolai_arrives():
    b = wall("#4a3a34", "#3f302a", "#2a1c18", 700)
    # the open front door to the left of the entry, lantern light and dark night outside
    b += rect(1030, 120, 380, 580, "#0c0a14", 4) + rect(1018, 108, 404, 24, "#2a1c14") + rect(1018, 108, 24, 592, "#2a1c14") + rect(1398, 108, 24, 592, "#2a1c14")
    b += glow(1380, 560, 280, "#ffc873", .5)
    b += "".join(line(1060 + i * 38, 140 + (i % 3) * 20, 1050 + i * 38, 190 + (i % 3) * 20, "#9aaac4", 2, op(.45)) for i in range(9))
    b += g(wheel(-70, -44, 44, "#1c1214") + path("M-110 -50 C-116 -110 -90 -150 80 -150 C110 -120 110 -80 104 -50 Z", "#2a2a34") + rect(90, -130, 28, 36, "#ffd27a", 4, op(.9)), 1300, 690, .6)
    # the stairs coming down on the left, with a banister
    for i in range(7):
        b += rect(60 + i * 56, 380 + i * 52, 380 - i * 56, 24, "#6a4a30", 3) + rect(60 + i * 56, 404 + i * 52, 380 - i * 56, 40, "#4a3220")
    b += path("M40 360 L440 700 L440 720 L40 380 Z", "#2a1c14") + "".join(line(60 + i * 56, 380 + i * 52, 60 + i * 56, 420 + i * 52, "#2a1c14", 6) for i in range(7))
    b += rug(900, 800, 560, "#5a2a2c")
    # console with a candle lamp, a hat stand and Nikolai's trunk
    b += rect(560, 410, 200, 16, "#4a2e1c", 4) + rect(580, 426, 14, 270, "#4a2e1c") + rect(726, 426, 14, 270, "#4a2e1c") + lamp(660, 410, .5, "#d8a050")
    b += rect(1000, 700, 4, 4, "#000", 0) + g(rect(-70, -76, 140, 76, "#6a4a2a", 5) + rect(-70, -48, 140, 8, "#2a1c14") + rect(-8, -52, 16, 16, GOLD, 2), 820, 790, 1.0)
    b += shadow(1130, 800, 110)
    # Nikolai: tall, gaunt, thin neck, long scarf, in the doorway, and Levin on the stairs
    sc = path("M1090 450 q-30 70 -4 120 q22 22 36 -8 q-10 -60 6 -110 Z", "#cfc9c0")
    b += nikolai(1130, 800, 1.05, -1, arm=[(30, 50), (50, 20)], arm2=[(-4, 70), (6, 100)], tilt=6)
    b += path("M1120 500 q-4 70 6 130 q10 8 14 -2 q-4 -60 2 -122 Z", "#c8c2b6")
    b += shadow(330, 700, 80) + levin(330, 700, 1.0, 1, coat="#7a6a4a", arm=[(30, 40), (80, 10)], arm2=[(20, 70), (50, 110)])
    b += glow(660, 380, 380, "#ffc873", .3)
    return b


ITEMS = [
    dict(name="p3_brothers_village", fn=opener, part="3.I", para=1,
         alt="Early summer at Levin's manor: Koznyshev reads on a bench under a linden while Levin strides off across the lawn toward the strip fields and a distant cart.",
         fig=None, art_part=True),
    dict(name="p3_mowers_row", fn=mowers_row, part="3.IV", para=22,
         alt="A wide meadow in morning sun: a long file of mowers in light shirts cuts a diagonal swath; Levin, with horse and scythe, waits at the road.",
         fig={"caption": "The mowers on the meadow", "caption_ru": "Косцы на лугу"}, art_part=False),
    dict(name="p3_mowing_close", fn=mowing_close, part="3.V", para=2,
         alt="Three mowers swing their scythes in a staggered row through high grass: the white-bearded old man leading, Levin in a wet shirt, and young Mishka.",
         fig={"caption": "Levin among the mowers", "caption_ru": "Левин среди косцов"}, art_part=False),
    dict(name="p3_noon_meal", fn=noon_meal, part="3.V", para=15,
         alt="At noon the mowers sit on hay mounds by the river around a wooden bowl; Levin eats with them, scythes lean on an alder bush, a jug of kvas stands in the grass.",
         fig={"caption": "Noon meal by the river", "caption_ru": "Обед у реки"}, art_part=False),
    dict(name="p3_church_drive", fn=church_drive, part="3.VIII", para=4,
         alt="Dolly in a new mauve dress drives her children in white to church in a mismatched carriage with two horses; a village church shows on the horizon.",
         fig={"caption": "Dolly drives to church", "caption_ru": "Долли едет к обедне"}, art_part=False),
    dict(name="p3_bathing", fn=bathing, part="3.VIII", para=16,
         alt="By a river under birches stands a straw bathing hut; children in towels with wet hair gather round Dolly while village women in bright dresses approach shyly.",
         fig={"caption": "The bathing place", "caption_ru": "Купальня"}, art_part=False),
    dict(name="p3_levin_dolly", fn=levin_dolly, part="3.IX", para=1,
         alt="On a dusty country road Dolly stands among her wet-haired children; Levin, in a grey hat and coat, walks toward them in the warm evening light.",
         fig={"caption": "Levin meets Dolly", "caption_ru": "Левин встречает Долли"}, art_part=False),
    dict(name="p3_haycart", fn=haycart, part="3.XI", para=3,
         alt="A golden hayfield: a tall load of hay on a cart with a young peasant on top and his wife with a rake, a line of women raking, Levin resting with an old man.",
         fig={"caption": "The last load of hay", "caption_ru": "Последний воз сена"}, art_part=False),
    dict(name="p3_dawn_carriage", fn=dawn_carriage, part="3.XII", para=10,
         alt="Dawn over the meadow: a pearly shell of clouds in a pink sky, and a far carriage with four horses and a lantern on the road; Levin stands small beside it.",
         fig={"caption": "The carriage at dawn", "caption_ru": "Карета на рассвете"}, art_part=False),
    dict(name="p3_karenin_study", fn=karenin_study, part="3.XIV", para=3,
         alt="Karenin, tall and stooped, writes his cold letter at a great desk in his Petersburg study, with a lamp, a heavy paper knife and shelves of bound books.",
         fig={"caption": "Karenin writes his letter", "caption_ru": "Каренин пишет письмо"}, art_part=False),
    dict(name="p3_anna_seryozha", fn=anna_seryozha, part="3.XV", para=15,
         alt="In a bright dacha room Anna bends toward Seryozha, a boy in a sailor blouse, while the stern governess stands by and a dish of peaches sits on the table.",
         fig={"caption": "Anna and Seryozha", "caption_ru": "Анна и Сережа"}, art_part=False),
    dict(name="p3_vrede_garden", fn=vrede_garden, part="3.XXII", para=6,
         alt="In the evening Anna in a dark dress and Vronsky in uniform walk close together down a lime avenue; her carriage waits at the garden gate.",
         fig={"caption": "Anna and Vronsky in the garden", "caption_ru": "Анна и Вронский в саду"}, art_part=False),
    dict(name="p3_nikolai_arrives", fn=nikolai_arrives, part="3.XXXI", para=4,
         alt="At night Nikolai, gaunt and wrapped in a scarf, stands in the open doorway of the hall by a tarantas lantern while Levin comes down the stairs to him.",
         fig={"caption": "Nikolai comes home", "caption_ru": "Николай приезжает"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({"name": it["name"], "part": it["part"], "para": it["para"], "alt": it["alt"], "fig": it["fig"], "art_part": it["art_part"]})
    json.dump(meta, open("art_meta_p3.json", "w"), ensure_ascii=False, indent=1)
    print(len(ITEMS), "pictures")

#!/usr/bin/env python3
"""Pictures r08 for Resurrection (parts 3.XII - 3.XXVIII): the transit cell tea, the night cell, the taiga road, the ferry, the general's study, the snowy prison, the Gospel at night."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *

# ---------------------------------------------------------------- cast
def nekh(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2a2a36")
    return man(x, y, s, flip, hair="#4a3020", style="short", beard=("#4a3020", 34), moust="#4a3020", tall=1.04, wide=1.0, **k)

def katusha(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#7a6a5c")
    return woman(x, y, s * .94, flip, hair="#e8e4da", style="scarf", **k)

def convict(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#6a6a6e")
    return man(x, y, s, flip, hair="#3a2a20", style="short", beard=("#3a2a20", 40), **k)

def soldier(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#5a5a4a")
    return man(x, y, s, flip, hair="#6a4a30", style="short", moust="#6a4a30", **k)

def peasant(x, y, s=1.0, flip=1, coat="#8a6a44", **k):
    return man(x, y, s, flip, coat=coat, trousers="#2a2420", hair="#6a4a30", style="short", beard=("#6a4a30", 46), **k)

# ---------------------------------------------------------------- local helpers
def sky(top, mid, bot, h=620):
    return vgrad(0, 0, W, h, top, mid, bot)

def sofa(x, y, w=380, col="#5a2e34"):
    return g(rect(-w / 2, -150, w, 120, col, 22) + rect(-w / 2 - 22, -118, 52, 118, col, 18) + rect(w / 2 - 30, -118, 52, 118, col, 18) + rect(-w / 2 + 20, -60, w - 40, 56, "#6e3a40", 14), x, y, 1, 1)

def kettle(x, y, s=1.0):
    return g(path("M-26 0 C-34 -34 -20 -52 0 -52 C20 -52 34 -34 26 0 Z", "#3a3a40") + rect(-8, -62, 16, 12, "#2a2a30", 3) + path("M-24 -34 L-48 -44 L-26 -22", "#3a3a40") + path("M-22 -50 C-10 -92 10 -92 22 -50", "none", "#2a2a30", 4)
             + path("M-8 -64 q-10 -22 4 -40 M6 -64 q-10 -18 6 -34", "none", "#f4efe2", 4, op(.4)), x, y, s)

def snowfall(seed, n, o=.8):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, H), r.uniform(1.6, 4.4), "#f4f6fa", op(f"{r.uniform(.3, o):.2f}")) for _ in range(n))

def bars(x, y, w, h, n=5, col="#14100e"):
    return "".join(rect(x + (i + .5) * w / n - 4, y, 8, h, col) for i in range(n)) + rect(x, y + h * .4, w, 8, col)

def bunk(x0, x1, ytop, depth=60, col="#7a5a38", leg="#4a3420"):
    b = rect(x0, ytop, x1 - x0, 16, col) + rect(x0, ytop + 16, x1 - x0, 8, "#4a3420")
    for lx in (x0 + 14, x1 - 30, (x0 + x1) / 2):
        b += rect(lx, ytop + 24, 16, 700, leg)
    return b

def lying(x, y, L=170, col="#6a6a6e", head="#d9b496", hair="#3a2a20", flip=1):
    b = ell(0, -16, L / 2, 22, col) + circ(-L / 2 + 4, -22, 17, head) + path(f"M{-L/2-10} -28 C{-L/2-4} -50 {-L/2+22} -44 {-L/2+22} -24 Z", hair) + ell(L / 2 - 6, -6, 18, 9, "#2a2420")
    return g(b, x, y, 1, flip)

# ---------------------------------------------------------------- 1. tea in the transit cell
def cell_tea():
    b = rect(0, 0, W, 620, "#6e6454") + "".join(rect(x, 0, 6, 620, "#5a5040", 0, op(.5)) for x in range(0, W, 90))
    b += rect(0, 560, W, 340, "#3c2e24") + vgrad(0, 560, W, 340, "#46362a", "#1e1612")
    b += rect(0, 540, W, 24, "#2a201a")
    # stove, whitewashed, glowing
    b += glow(250, 400, 360, "#ffb060", .55) + rect(120, 200, 260, 360, "#d8d2c0", 6) + rect(120, 180, 260, 30, "#bdb6a2", 4) + rect(180, 380, 140, 100, "#2a1a14", 8) + rect(190, 400, 120, 70, "#ff9a3a", 6, op(.85))
    b += rect(228, 40, 44, 150, "#bdb6a2")
    # window with bars and night
    b += rect(560, 90, 200, 170, "#14161e") + vgrad(570, 100, 180, 150, "#26324e", "#3a4a6a") + bars(570, 100, 180, 150, 3, "#0c0a0a") + circ(680, 150, 18, "#e8e4d0", op(.8))
    # bunks on the right
    b += bunk(760, 1640, 520) + rect(1180, 300, 10, 230, "#4a3420")
    # food on a cloth on the bunk
    b += rect(930, 505, 250, 16, "#efe6d2", 3) + "".join(circ(960 + i * 26, 494, 12, "#d9a850", 'stroke="#8a5a20" stroke-width="3"') for i in range(4)) + ell(1100, 498, 30, 12, "#f3efe0") + ell(1146, 498, 24, 11, "#efe0b0") + ell(1050, 494, 22, 14, "#e8d8a0")
    b += "".join(cup(1000 + i * 70, 523, .9) for i in range(2))
    # lantern hung from the beam
    b += rect(0, 20, W, 24, "#3a2a1e") + line(900, 44, 900, 120, "#2a2018", 4) + glow(900, 160, 360, "#ffd27a", .6) + rect(886, 120, 28, 50, "#d9a850", 4) + rect(892, 128, 16, 34, "#fff0b0", 2)
    # people
    b += figure_shadow(560, 780, 70) if False else ""
    b += g(katusha(0, 0, 1.05, -1, sit=True, seat=None, arm=[(-4, 70), (-40, 92)]), 1230, 520)
    b += g(woman(0, 0, 1, -1, dress="#4a5a7a", hair="#3a2a20", style="bun", sit=True), 1400, 522)
    b += g(woman(0, 0, 1, -1, dress="#8a6a5a", hair="#4a3a30", style="short", sit=True), 1520, 522)
    b += man(790, 760, 1.1, 1, coat="#8a7a62", trousers="#2a2620", hair="#6a4a30", style="short", beard=("#6a4a30", 50), arm=[(30, 60), (64, 92)])
    b += kettle(790 + 64 * 1.1, 760 - 150 * 1.1, 1.0)
    b += nekh(480, 770, 1.12, 1, coat="#3a3a48")
    b += convict(400, 700, .9, 1)
    return b

# ---------------------------------------------------------------- 2. the night cell
def night_cell():
    b = rect(0, 0, W, 560, "#2a2630") + "".join(rect(x, 0, 6, 560, "#1c1820", 0, op(.7)) for x in range(0, W, 110))
    b += vgrad(0, 540, W, 360, "#2a2020", "#0e0a0c")
    # window with moon
    b += rect(1180, 80, 260, 190, "#10121c") + vgrad(1192, 92, 236, 166, "#22304e", "#44587a") + circ(1360, 150, 26, "#f0ecd8", op(.9)) + bars(1192, 92, 236, 166, 4, "#08060a")
    b += path("M1192 258 L1428 258 L1300 700 L1100 700 Z", "#b8c8e8", None, 0, op(.10))
    # bunks left and right, and sleepers
    b += bunk(80, 760, 380, col="#5a4430") + bunk(80, 760, 560, col="#5a4430")
    sl = [(150, 380, 150, "#6a6a70"), (300, 380, 160, "#585862"), (460, 380, 150, "#70686a"), (620, 378, 130, "#5a5a64"), (170, 560, 160, "#5a5a64"), (350, 560, 150, "#70686a"), (520, 560, 170, "#585862")]
    for i, (x, y, L, c) in enumerate(sl):
        b += lying(x + L / 2, y, L, c, flip=1 if i % 2 else -1)
    b += lying(1000, 820, 220, "#585862") + lying(1240, 850, 200, "#6a6a70", flip=-1) + lying(780, 870, 210, "#70686a")
    # the lantern
    b += line(800, 0, 800, 150, "#14100e", 4) + glow(800, 190, 420, "#ffc873", .55) + rect(784, 150, 32, 56, "#d9a850", 4) + rect(791, 160, 18, 38, "#fff0b0", 2)
    # a sitting figure with a handkerchief under the lantern
    b += g(man(0, 0, 1.0, -1, coat="#6a6a70", sit=True, hair="#3a2a20", beard=("#3a2a20", 40), seat="#4a3420", arm=[(26, 60), (20, 100)], tilt=6), 880, 700) + rect(895, 612, 22, 16, "#f4efe2", 3)
    b += rect(0, 0, W, 6, "#0a0808")
    return b

# ---------------------------------------------------------------- 3. the taiga road
def taiga_road():
    b = sky("#c8d8e0", "#e8d8b0", "#f0e0b8", 560)
    b += cloud_lite(300, 140) + cloud_lite(1150, 100)
    b += hill(450, "#7a8a70", 4, 20) + hill(520, "#5a6a4a", 7, 24)
    # fir forest both sides
    r = R(11)
    for i in range(34):
        x = r.uniform(-40, 640) if i % 2 == 0 else r.uniform(1000, 1640)
        h = r.uniform(240, 420); base = r.uniform(520, 700)
        b += fir(x, base, h, r.choice(["#1f3a2c", "#2a4a34", "#18302a"]))
        if r.random() < .55:
            b += birch(x + r.uniform(-60, 60), base + 10, r.uniform(200, 330), r.choice(["#e8b830", "#d89a28", "#f0cc50", "#c8802a"]))
    # open ground at the middle
    b += rect(0, 600, W, 300, "#5a5a3a") + vgrad(0, 600, W, 300, "#6a6a40", "#3a3a28")
    b += tufts(3, 620, 880, 70, "#8a8a4a")
    # the road: ruts converging
    b += path("M520 900 L760 560 L860 560 L1260 900 Z", "#8a7050") + path("M650 900 L790 600 L800 600 L760 900 Z", "#4a3a28", None, 0, op(.7)) + path("M1000 900 L830 600 L840 600 L1120 900 Z", "#4a3a28", None, 0, op(.7))
    # the column of prisoners far behind
    for i in range(7):
        b += convict(790 - i * 6, 590 + i * 3 - 0, .13) if False else ""
    b += "".join(rect(796 + i * 5, 556, 3, 12, "#5a5a5e") for i in range(10)) + soldier(770, 570, .1) + soldier(864, 571, .1)
    # the post troika racing at us
    for k, (hx, hy) in enumerate(((760, 760), (880, 782), (1000, 806))):
        b += horse(hx, hy, .6, -1, col=["#7a4a2c", "#5a3a28", "#8a5a38"][k])
    b += g(telega(0, 0, 1.0), 1330, 890, .9, -1)
    b += glow(1000, 800, 200, "#ffe6a0", .0)
    return b

def cloud_lite(x, y):
    return g(ell(0, 0, 150, 26, "#fbf3e4") + ell(-50, -18, 70, 28, "#fbf3e4") + ell(40, -26, 80, 32, "#fbf3e4"), x, y, 1, 1, op(.8))

def fir(x, base, h, col):
    b = rect(x - 6, base - 30, 12, 30, "#2a1a10")
    for k in range(5):
        w = h * (.22 - k * .03); y = base - 20 - k * h * .19
        b += path(f"M{x-w:.0f} {y:.0f} L{x:.0f} {y-h*.3:.0f} L{x+w:.0f} {y:.0f} Z", col)
    return b

def birch(x, base, h, leaf):
    r = R(int(x))
    b = rect(x - 7, base - h * .6, 14, h * .6, "#e8e4d8") + "".join(rect(x - 7, base - h * .6 + i * 26, 14, 5, "#2a2420") for i in range(int(h * .6 / 26)))
    for _ in range(14):
        b += ell(x + r.uniform(-.22, .22) * h, base - h * .7 + r.uniform(-.2, .2) * h, r.uniform(.07, .12) * h, r.uniform(.05, .09) * h, leaf)
    return b

def telega(x, y, s=1.0):
    b = ""
    for wx in (-130, 80):
        b += circ(wx, -50, 50, "none", 'stroke="#2a1a10" stroke-width="9"') + circ(wx, -50, 8, "#2a1a10") + "".join(line(wx, -50, wx + 50 * math.cos(a * math.pi / 4), -50 + 50 * math.sin(a * math.pi / 4), "#2a1a10", 3) for a in range(4))
    b += path("M-200 -100 L220 -100 L200 -150 L-190 -150 Z", "#6a4a2c") + rect(-200, -110, 420, 14, "#3a2a1c")
    b += line(220, -110, 120, -60, "#2a1a10", 7)
    b += man(-70, -100, .82, 1, coat="#2a2a36", sit=True, hair="#4a3020", beard=("#4a3020", 34), moust="#4a3020", arm=[(30, 60), (40, 100)])
    b += man(150, -110, .82, -1, coat="#5a3a2a", trousers="#2a2420", sit=True, hair="#4a3a28", beard=("#4a3a28", 44), arm=[(30, 50), (50, 74)])
    return g(b, x, y, s)

# ---------------------------------------------------------------- 4. the ferry
def ferry():
    b = sky("#5a7a9e", "#d89a7a", "#f2c890", 520)
    b += glow(1200, 470, 420, "#ffd8a0", .6) + circ(1200, 480, 46, "#fff0c8")
    # far bank with town
    b += hill(470, "#4a5a52", 5, 16)
    b += rect(840, 400, 620, 90, "#4a4a58")
    for i, x in enumerate(range(870, 1440, 60)):
        b += rect(x, 392 - (i * 7 % 30), 48, 100, ["#6a4a3a", "#8a6a4a", "#5a4a50"][i % 3]) + path(f"M{x-4} {392-(i*7%30)} L{x+24} {360-(i*7%30)} L{x+52} {392-(i*7%30)} Z", "#3a5a4a")
    b += rect(1130, 270, 54, 130, "#e8dcc0") + path("M1122 270 L1157 216 L1192 270 Z", "#3a5a4a") + circ(1157, 200, 12, GOLD) + rect(1148, 196, 18, 70, "#e8dcc0", 0, op(0))
    # the great river
    b += vgrad(0, 480, W, 420, "#6a7a9a", "#2a3a58")
    r = R(3)
    for _ in range(40):
        yy = r.uniform(496, 890); x = r.uniform(-40, W); L = r.uniform(60, 220) * (1 + (yy - 480) / 300)
        b += path(f"M{x:.0f} {yy:.0f} q{L/4:.0f} -6 {L/2:.0f} 0 t{L/2:.0f} 0", "none", "#f4d8b0", 3, op(f"{r.uniform(.2, .6):.2f}"))
    b += path("M900 500 L1500 500 L1500 520 L900 520 Z", "#ffd8a0", None, 0, op(.25))
    # the ferry
    b += rect(80, 700, 1020, 36, "#4a3220") + rect(60, 730, 1060, 38, "#2e2018") + ell(590, 780, 560, 14, "#1a2a44", op(.5))
    b += rect(100, 580, 8, 120, "#3a2818") + rect(1060, 580, 8, 120, "#3a2818") + line(104, 590, 1064, 590, "#3a2818", 6) + line(104, 640, 1064, 640, "#3a2818", 5)
    # carts with horses
    for cx, col in ((260, "#7a4a2c"), (700, "#5a3a28")):
        b += horse(cx + 20, 700, .5, 1, col=col) + g(rect(-60, -70, 140, 36, "#6a4a2c") + circ(-30, -26, 26, "none", 'stroke="#2a1a10" stroke-width="7"') + circ(50, -26, 26, "none", 'stroke="#2a1a10" stroke-width="7"') + ell(10, -78, 60, 20, "#c8a050"), cx - 150, 700, .8)
    # ferrymen with poles, the coachman, the old man, Nekhludov
    b += peasant(140, 700, .8, 1, coat="#6a5a44") + peasant(1010, 700, .8, -1, coat="#7a5a3a") + line(1050, 500, 1040, 700, "#3a2818", 8)
    b += peasant(470, 700, .78, 1, coat="#5a4a3a")
    b += man(850, 700, .8, -1, coat="#7a6a58", trousers="#2a2420", hair="#9a9a92", style="short", beard=("#9a9a92", 60), arm=[(24, 50), (36, 18)], arm2=[(-8, 62), (-4, 110)]) + path("M846 540 q-22 40 6 74", "none", "#6a4a30", 10)
    b += nekh(740, 700, .86, 1, coat="#2a2a36", arm=[(24, 60), (40, 92)])
    # gulls
    b += path("M300 180 q8 -10 16 0 q8 -10 16 0 M420 230 q8 -10 16 0 q8 -10 16 0 M200 270 q7 -9 14 0 q7 -9 14 0", "none", "#2a2a3a", 3)
    return b

# ---------------------------------------------------------------- 5. the general's study
def general_study():
    b = wall("#6a3a3c", "#5a2e32", "#3a251c", 640) + rect(0, 640, W, 10, "#2a1a14")
    b += vgrad(0, 650, W, 250, "#6a4426", "#2a1a10") + "".join(line(x, 650, x - 120, 900, "#2a1a10", 3, op(.4)) for x in range(0, 1800, 150))
    b += window(120, 120, 280, 360, sky=("#9aa8b8", "#c8ccd0"), rain=False, seed=9, curtain="#2e3a5a", garden=False)
    b += rect(120, 440, 280, 40, "#e8eef4", 0, op(.75))
    b += frame(960, 110, 190, 250, "#3a2a2a") + frame(1180, 110, 170, 230, "#2a3a46") + frame(1070, 400, 150, 100, "#4a3a2a")
    b += rug(900, 800, 620, "#7a2a30")
    # bookshelf and cabinet at the right
    b += rect(1420, 190, 180, 450, "#3a2418") + "".join(rect(1432, 206 + i * 110, 156, 8, "#6a4a2c") + "".join(rect(1436 + j * 18, 150 + 56 + i * 110, 14, 50, ["#8a3a3a", "#3a5a7a", "#c8a050", "#4a6a4a"][(i + j) % 4]) for j in range(8)) for i in range(4))
    # the general in his silk dressing gown behind the desk, fat, bald, nose
    gm = man(0, 0, 1.0, -1, coat="#a8602c", trousers="#3a2a20", hair="#c8b8a0", style="bald", beard=None, moust=None, sit=True, seat="#2a1a14", wide=1.7, shirt="#d8c8a0", arm=[(20, 62), (-14, 96)])
    b += g(gm, 800, 690) 
    # desk with lamp, an ashtray, a book
    b += rect(560, 560, 560, 20, "#3a2418", 4) + rect(580, 580, 520, 260, "#4a2e1c") + rect(600, 600, 220, 220, "#3a2418", 4) + rect(850, 600, 230, 220, "#3a2418", 4) + rect(640, 700, 140, 10, GOLD) + rect(920, 700, 90, 10, GOLD)
    b += lamp(1040, 560, .9, "#3a6a4a") + rect(640, 544, 120, 16, "#efe6d2", 2) + ell(860, 552, 34, 9, "#2a6a4a") + path("M850 545 q-8 -30 8 -52 M862 545 q8 -30 -6 -46", "none", "#d8d8d8", 3, op(.5))
    b += samovar(1190, 560, .8) if False else ""
    # Nekhludov stands before the desk in a dark frock coat
    b += nekh(330, 810, 1.15, 1, coat="#24242e", arm=[(10, 70), (20, 110)])
    # a footman at the door
    b += g(man(0, 0, 1.0, -1, coat="#3a3a6a", trousers="#2a2a40", hair="#3a2a20", style="short", moust="#3a2a20"), 1330, 700)
    return b

# ---------------------------------------------------------------- 6. the prison in the snow
def prison_snow():
    b = sky("#1a2038", "#2c3a5a", "#566a8c", 640)
    b += hill(560, "#aab6cc", 3, 18) + rect(0, 600, W, 300, "#dce4f0") + vgrad(0, 600, W, 300, "#c8d4e8", "#8a9ab4")
    # long dark prison building with snowy roof and few lit windows
    b += rect(150, 300, 1300, 300, "#3a3234") + path("M120 308 L170 236 L1430 236 L1480 308 Z", "#e8eef8") + rect(150, 300, 1300, 14, "#d8e0ec")
    for i in range(14):
        x = 190 + i * 90
        lit = i % 4 == 1
        b += rect(x, 380, 44, 70, "#ffc060" if lit else "#1c1820") + bars(x, 380, 44, 70, 2, "#0a0808") + rect(x - 4, 376, 52, 8, "#e8eef8")
    for i in range(14):
        x = 190 + i * 90
        b += rect(x, 490, 44, 60, "#ffc060" if i % 5 == 3 else "#1c1820") + bars(x, 490, 44, 60, 2, "#0a0808")
    # wall and gate with lantern
    b += rect(0, 560, W, 70, "#4a4244") + rect(0, 548, W, 16, "#e8eef8") + rect(640, 500, 320, 130, "#2a2224") + path("M630 504 L800 440 L970 504 Z", "#e8eef8") + path("M700 630 L700 540 Q800 480 900 540 L900 630 Z", "#14100e")
    b += glow(800, 470, 300, "#ffc060", .55) + line(800, 440, 800, 466, "#14100e", 3) + rect(786, 466, 28, 38, "#ffd27a", 4)
    # sentry in a sheepskin with rifle
    b += g(soldier(0, 0, 1, 1, coat="#8a8a7a", arm=[(18, 60), (34, 100)]) + rect(34, -380, 7, 330, "#2a1a10") + path("M30 -384 L38 -400 L46 -384 Z", "#c8c8c8"), 1060, 660, .52)
    # snow ground, footprints, sleigh with two figures
    b += "".join(ell(300 + i * 70, 700 + (i % 2) * 20, 20, 7, "#8a9ab4", op(.6)) for i in range(8))
    b += g(path("M-120 -60 Q-140 -60 -140 -90 M-120 -60 L100 -60 Q130 -60 120 -100", "none", "#2a1a10", 8) + rect(-110, -150, 220, 90, "#5a3a2a", 10) + rect(-120, -75, 240, 16, "#2a1a10"), 540, 790, 1)
    b += horse(790, 800, .5, 1, col="#4a3a30")
    b += g(nekh(0, 0, .55, 1, coat="#2a2a36") + man(70, 0, .55, 1, coat="#8a7a62", trousers="#2a2a30", hair="#d8d0c0", style="short", beard=None, moust=None, wide=1.2), 500, 770) + rect(580, 650, 32, 22, "#14100e")
    b += snowfall(5, 140, .9)
    return b

# ---------------------------------------------------------------- 7. the Gospel at night
def gospel_night():
    b = rect(0, 0, W, 900, "#2a1e24") + "".join(rect(x, 0, 12, 640, "#34252c", 0, op(.5)) for x in range(20, W, 100))
    b += rect(0, 640, W, 260, "#1a1214") + rect(0, 630, W, 14, "#3a2a24")
    # window with the first light of dawn
    b += rect(140, 90, 300, 400, "#1a1620", 6) + vgrad(156, 106, 268, 368, "#1c2a4a", "#6a5a7a", "#e8a070") + line(290, 106, 290, 474, "#1a1620", 12) + line(156, 270, 424, 270, "#1a1620", 10) + rect(120, 484, 340, 18, "#3a2a24")
    b += rect(156, 400, 268, 74, "#3a2a40", 0, op(.7)) + "".join(rect(170 + i * 50, 380 - (i * 17 % 40), 34, 94 + (i * 17 % 40), "#2a2030", 0, op(.8)) for i in range(5))
    # sofa on the left
    b += sofa(250, 760, 360, "#4a2630")
    # table in front with the lamp, the open Gospel and a closed small book
    b += glow(900, 480, 520, "#ffc873", .55)
    b += table(900, 640, 640, 220, "#6a2c34") + lamp(1000, 640, 1.25, "#c8603c", False)
    b += path("M560 628 L740 600 L760 640 L580 668 Z", "#efe6d2") + path("M740 600 L900 622 L880 660 L760 640 Z", "#e6dcc4") + path("M556 632 L736 606 M572 644 L740 620 M590 656 L752 634", "none", "#9a8a6a", 3) + path("M744 606 L890 628 M748 616 L882 638 M752 626 L870 648", "none", "#9a8a6a", 3) + line(742, 600, 760, 640, "#8a6a4a", 5)
    b += cup(1230, 640, 1.0)
    # Nekhludov seated, facing the lamp, hands clasped, intent
    b += g(nekh(0, 0, 1.18, -1, coat="#24242e", sit=True, seat="#4a2e1c", arm=[(34, 62), (62, 84)], arm2=[(30, 62), (56, 90)], tilt=-4), 1400, 760)
    return b


ITEMS = [
 dict(name="r08_cell_tea", fn=cell_tea, part="3.XII", para=1, alt="In a warm transit cell lit by a lantern, political prisoners sit on the bunks round bread, eggs and mugs of tea; a man brings a steaming kettle.",
      fig={"caption": "Tea in the transit cell", "caption_ru": "Чай в этапной камере"}, art_part=False),
 dict(name="r08_night_cell", fn=night_cell, part="3.XVIII", para=16, alt="A crowded night cell lit by one lantern: convicts sleep on bunks and on the floor, one man sits awake, moonlight through the barred window.",
      fig={"caption": "The cell at night", "caption_ru": "Камера ночью"}, art_part=False),
 dict(name="r08_taiga_road", fn=taiga_road, part="3.XX", para=12, alt="A post troika races along a rutted road through autumn larch and fir forest; far behind, the column of prisoners with soldiers follows.",
      fig={"caption": "The Siberian post road", "caption_ru": "Сибирская почтовая дорога"}, art_part=False),
 dict(name="r08_ferry", fn=ferry, part="3.XXI", para=1, alt="At sunset a ferry with carts, horses and ferrymen crosses a wide Siberian river toward a town with a white church; a shaggy old man stands at the rail.",
      fig={"caption": "The ferry on the Siberian river", "caption_ru": "Паром на сибирской реке"}, art_part=False),
 dict(name="r08_general_study", fn=general_study, part="3.XXII", para=10, alt="A stout bald general in an orange silk dressing gown sits at his desk with tea and a cigarette while Nekhludov stands before him.",
      fig={"caption": "The governor in his study", "caption_ru": "Генерал в кабинете"}, art_part=False),
 dict(name="r08_prison_snow", fn=prison_snow, part="3.XXV", para=1, alt="At dusk in falling snow a long dark prison with a lantern at its gate and a sentry; a sleigh with two visitors draws near.",
      fig={"caption": "The prison in the snow", "caption_ru": "Острог в снегу"}, art_part=False),
 dict(name="r08_gospel_night", fn=gospel_night, part="3.XXVIII", para=4, alt="At night in a hotel room Nekhludov sits at a table by a lamp with the open Gospel; the first dawn light shows in the window.",
      fig={"caption": "Nekhludov reads the Gospel", "caption_ru": "Нехлюдов читает Евангелие"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_r08.json", "w"), ensure_ascii=False, indent=1)
    print(len(ITEMS), "pictures")

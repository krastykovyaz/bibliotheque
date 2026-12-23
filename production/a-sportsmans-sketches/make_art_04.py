#!/usr/bin/env python3
"""A Sportsman's Sketches, art group 04: XV Tatyana Borisovna, XVI Death, XVII The Singers, XVIII Pyotr Petrovich Karataev."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *


# ---------------------------------------------------------------- local helpers
def sky(top, mid, bot, h=620):
    return vgrad(0, 0, W, h, top, mid, bot)

def cloud(x, y, s, col="#fbf3e4", o=.95):
    return g(ell(0, 0, 150, 34, col) + ell(-60, -26, 80, 38, col) + ell(30, -40, 90, 46, col) + ell(90, -14, 70, 30, col), x, y, s, 1, op(o))

def larks(seed, n, y0=60, y1=300, col="#3a3028"):
    r = R(seed); b = ""
    for _ in range(n):
        x, y, s = r.uniform(80, W - 80), r.uniform(y0, y1), r.uniform(.7, 1.2)
        b += path(f"M{x-10*s:.0f} {y:.0f} q{5*s:.0f} {-7*s:.0f} {10*s:.0f} 0 q{5*s:.0f} {-7*s:.0f} {10*s:.0f} 0", "none", col, 2.5)
    return b

def birch(x, base, h, seed=1, leaf=("#6f9a4f", "#86b05a", "#5d8a45"), bare=False):
    r = R(seed)
    b = path(f"M{x-9} {base} L{x-5} {base-h*.8:.0f} L{x+5} {base-h*.8:.0f} L{x+10} {base} Z", "#ece6d8")
    for k in range(7):
        yy = base - h * (.1 + .11 * k)
        b += rect(x - 8, yy, 14, 5, "#2a2420")
    if bare:
        for k in range(5):
            yy = base - h * (.5 + .08 * k)
            d = (-1) ** k
            b += path(f"M{x} {yy:.0f} q{d*30} {-30} {d*60} {-52}", "none", "#4a3a34", 3)
        return b
    for _ in range(18):
        b += ell(x + r.uniform(-.2, .2) * h, base - h * .82 + r.uniform(-.17, .17) * h, r.uniform(.06, .11) * h, r.uniform(.05, .09) * h, r.choice(leaf))
    return b

def dog(x, y, s=1.0, flip=1, col="#9a4a24", run=False):
    b = ""
    if run:
        b += path("M-40 -34 L-72 -10 M-24 -30 L-48 0 M34 -34 L66 -22 M50 -30 L78 -14", "none", col, 11)
    else:
        b += path("M-34 -36 L-36 0 M-20 -36 L-18 0 M30 -36 L32 0 M44 -36 L48 0", "none", col, 10)
    b += ell(0, -50, 56, 24, col) + path("M-54 -52 C-78 -62 -84 -84 -92 -92", "none", col, 8)
    b += ell(66, -74, 24, 16, col) + path("M80 -70 L104 -66 L102 -60 L80 -58 Z", col) + path("M58 -84 C46 -80 44 -52 54 -50", "none", "#5a2a14", 10)
    b += circ(74, -78, 2.5, INK) + circ(106, -65, 3, INK)
    return g(b, x, y, s, flip)

def sportsman(x, y, s=1.0, flip=1, gun=True, **kw):
    inner = man(0, 0, 1, 1, coat="#5a6a3a", trousers="#3a3426", hair=BROWN, style="short", arm=[(20, 62), (26, 112)], **kw)
    if gun:
        inner += line(-34, -150, 40, -300, "#2a1a10", 7) + line(-34, -150, -22, -176, "#6a4a2c", 12)
    inner += rect(-32, -190, 26, 40, "#8a6a3c", 5) + path("M-6 -266 L-24 -190", "none", "#6a4a2c", 4)
    return g(inner, x, y, s, flip)

def peasant(x, y, s=1.0, flip=1, coat="#8a8478", hair=BROWN, hat=None, beard=None, **kw):
    arm = kw.pop("arm", [(14, 70), (22, 116)])
    inner = man(0, 0, 1, 1, coat=coat, trousers="#4a4036", hair=hair, style="short", beard=beard, arm=arm, shirt="#c8b8a0", **kw)
    if hat:
        inner += ell(arm[1][0] + 4, -262 + arm[1][1] + 4, 22, 8, hat)
    return g(inner, x, y, s, flip)

def tarantass(x, y, s=1.0, flip=1, body="#3a4a5a", hood=True):
    b = ""
    for wx, wr in ((-80, 44), (86, 52)):
        b += circ(wx, -wr, wr, "none", 'stroke="#2a1a10" stroke-width="9"') + circ(wx, -wr, 7, "#2a1a10")
        b += "".join(line(wx, -wr, wx + wr * math.cos(a * math.pi / 4), -wr + wr * math.sin(a * math.pi / 4), "#2a1a10", 3) for a in range(4))
    b += path("M-130 -100 L-130 -118 L150 -118 L140 -86 L100 -80 L-110 -80 Z", body)
    b += rect(-120, -80, 250, 10, "#2a1a10") + rect(-130, -132, 280, 18, "#5a3a20", 5)
    b += path("M-110 -132 L-110 -190 L-40 -190 L-40 -132 Z", "#6a4a2c")
    if hood:
        b += path("M-60 -132 C-70 -230 40 -250 70 -196 L70 -132 Z", "#2a2420")
    b += line(150, -100, 230, -70, "#2a1a10", 7)
    return g(b, x, y, s, flip)

def logwall(y0, y1, col="#6a4a2c", dark="#3a2616"):
    b = rect(0, y0, W, y1 - y0, col)
    yy = y0
    while yy < y1:
        b += rect(0, yy, W, 3, dark, 0, op(.7)) + rect(0, yy + 52, W, 12, "#00000020")
        yy += 64
    return b

def sleigh(x, y, s=1.0, flip=1):
    b = path("M-120 -10 C-150 -10 -150 -50 -130 -56 L-130 -40", "none", "#2a1a10", 9)
    b += path("M-120 -8 L110 -8", "none", "#2a1a10", 9) + path("M-110 -10 L-110 -50 M70 -10 L70 -50", "none", "#2a1a10", 7)
    b += path("M-130 -50 L100 -50 L130 -96 L-140 -96 Z", "#7a2a2a") + path("M-140 -96 C-150 -140 -150 -150 -130 -160 L-60 -160 L-40 -96 Z", "#5a1e1e")
    b += rect(-140, -98, 270, 8, "#c79a4a")
    return g(b, x, y, s, flip)

def cottage(x, y, s=1.0, wall_="#b9a07a", roof="#8a7440", door="#4a3a2c", win=True, flip=1):
    b = rect(-100, -110, 200, 110, wall_) + path("M-124 -106 L-80 -168 L80 -168 L124 -106 Z", roof)
    b += "".join(path(f"M{xx} -166 l8 -10 l8 10", "none", roof, 4) for xx in range(-60, 70, 30))
    if win:
        b += rect(-70, -84, 34, 30, "#3a3a46") + rect(-70, -70, 34, 3, wall_) + line(-53, -84, -53, -54, wall_, 3)
    b += rect(30, -82, 36, 82, door) + rect(-100, -12, 200, 12, "#00000028")
    return g(b, x, y, s, flip)


# ---------------------------------------------------------------- XV
def s15_road_to_tatyana():
    b = sky("#79afdc", "#a8cdea", "#e4f0e6", 560)
    b += cloud(300, 130, 1.0) + cloud(1180, 90, .8) + cloud(820, 190, .55, o=.8)
    b += larks(4, 9, 60, 330)
    # fields
    b += hill(450, "#a9c58f", 11, 16) + hill(500, "#8db474", 12, 20)
    b += "".join(ell(xx, 462, r_, 22, c) for xx, r_, c in ((120, 90, "#3d5f3a"), (300, 70, "#456a40"), (470, 100, "#3d5f3a"), (1500, 110, "#3d5f3a")))
    b += hill(560, "#72a24f", 13, 18) + hill(640, "#5f9044", 14, 16)
    # long rye waves with cloud shadows
    b += "".join(ell(xx, yy, 220, 18, "#4d7e38", op(.55)) for xx, yy in ((420, 600), (1250, 640), (800, 690), (100, 720)))
    b += tufts(3, 560, 760, 90, "#4a7a36")
    # pond and dam
    b += ell(1030, 590, 190, 28, "#8fbcd8") + ell(1000, 586, 120, 10, "#cfe6f0", op(.7)) + path("M840 604 Q1030 640 1230 600", "none", "#8a7a4c", 9)
    # manor behind pond: red-grey plank roof, apple trees, lilacs
    b += tree(1330, 590, 190, leaf=("#f1d6dc", "#e8c2cc", "#9bbf7c"), seed=5) + tree(1190, 580, 150, leaf=("#6fa05a", "#82b068", "#5a8c48"), seed=6)
    b += ell(1420, 566, 56, 36, "#9a7ab8") + ell(1470, 574, 40, 28, "#b090c8")
    b += rect(1260, 520, 150, 62, "#d9cdb0") + path("M1244 524 L1290 478 L1380 478 L1426 524 Z", "#a85a44") + rect(1350, 458, 14, 28, "#8a6a5a") + rect(1296, 538, 22, 22, "#7a94b8") + rect(1340, 538, 22, 22, "#7a94b8") + rect(1380, 546, 20, 36, "#4a3a2c")
    b += tree(1220, 582, 130, leaf=("#f4dde2", "#ecc8d2", "#8fb572"), seed=7)
    # village roofs left
    b += "".join(cottage(xx, yy, ss, wall_="#c9b48c", roof="#9a8248", flip=f) for xx, yy, ss, f in ((120, 560, .26, 1), (260, 548, .22, -1), (390, 552, .2, 1)))
    # road
    b += path("M180 900 C380 820 640 760 760 700 C830 666 900 648 980 640 L992 648 C930 662 880 682 850 712 C770 790 650 850 560 900 Z", "#cdb280")
    b += path("M300 900 C450 840 640 780 780 706", "none", "#b79a68", 5) + path("M700 900 C740 850 800 800 850 740", "none", "#b79a68", 5)
    b += "".join(path(f"M{xx} {yy} l4 -12 M{xx+6} {yy} l2 -10", "none", "#7a9a52", 3) for xx, yy in ((630, 790), (560, 830), (840, 720), (500, 860)))
    # tarantass with pair
    b += tarantass(470, 800, .5)
    b += man(468, 724, .36, 1, coat="#5a4a3a", sit=True, hair=DARK) if False else ""
    b += horse(700, 790, .5, 1, "#5a3a24") + horse(740, 770, .46, 1, "#8a6a44")
    b += rect(470, 650, 4, 4, "none")
    b += path("M550 760 L690 748", "none", "#2a1a10", 3)
    # rooks
    b += "".join(ell(xx, yy, 12, 6, "#17121a") + circ(xx + 12, yy - 4, 4, "#17121a") for xx, yy in ((880, 702), (930, 676), (350, 880)))
    # framing birches
    b += birch(70, 910, 620, 21) + birch(190, 905, 520, 22, leaf=("#78a850", "#92bc62", "#648f46")) + birch(1540, 910, 600, 23) + birch(1450, 900, 440, 24)
    b += tufts(8, 840, 900, 40, "#4a7a36")
    return b

def s15_sketchbook():
    b = wall("#d6bd92", "#c7a97a", "#6a4a30", 640)
    b += window(1090, 150, 320, 300, ("#a9d0ec", "#e4f0e6"), rain=False, seed=9, curtain="#a86a5a")
    b += rug(760, 800, 520, "#7a3a34")
    b += frame(150, 160, 150, 120, "#7a8a68")
    # figures behind the table
    b += man(300, 770, 1.0, 1, coat="#7a8aa0", trousers="#c8c0b0", hair="#f2efe6", sit=True, seat="#6a4a30", wide=1.2, shirt="#f6f2ea", chain=True,
             arm=[(20, 62), (90, 76)], arm2=[(10, 64), (84, 84)])
    b += woman(930, 770, 1.0, -1, dress="#6a7a6a", hair="#9a8a80", style="bun", sit=True, seat="#6a4a30", wide=1.1)
    b += table(650, 560, 560, 170, "#f2ece0")
    b += samovar(820, 566, .8) + cup(540, 566, .9) + cup(700, 566, .9) + plate(640, 578, "#b8602c", .7)
    # sketchbook in Benevolensky's hands, on his knee
    b += g(rect(-60, -40, 120, 80, "#f1ead6", 3) + rect(-52, -32, 104, 64, "#e4dcc0") + path("M-44 22 Q-20 -22 4 8 T46 -8 L46 28 L-44 28 Z", "#8aa070") + circ(24, -14, 8, "#d8a050"), 418, 530, 1, 1, 'transform-origin="418 530"')
    b += child(440, 800, 1.5, -1, col="#d8d2c4", hair="#9a7a4a", arm=[(10, 60), (40, 80)])
    b += lamp(1050, 640, .5, halo=False) if False else ""
    return b


# ---------------------------------------------------------------- XVI
def s16_riding_to_grouse():
    b = sky("#f3dc9c", "#f6e8c0", "#cde4cc", 560)
    b += glow(1250, 160, 360, "#ffe9a8", .65) + circ(1250, 160, 44, "#fff2c8")
    b += cloud(380, 140, .8, "#fbefd0") + cloud(1050, 330, .5, "#fbefd0", .8)
    b += hill(420, "#a9b88a", 31, 12)
    # grove on the horizon: oaks and birches
    b += "".join(tree(xx, 470, hh, leaf=("#4a6a3a", "#5a7a44", "#3d5a30"), seed=sd) for xx, hh, sd in ((120, 240, 3), (300, 200, 4), (520, 170, 5), (1480, 250, 6), (1330, 190, 7)))
    b += hill(520, "#7ba05a", 32, 14) + hill(610, "#6a9448", 33, 12)
    # rye field with track
    b += tufts(5, 520, 800, 110, "#c9a24a") + tufts(6, 600, 880, 70, "#b8933a")
    b += path("M-40 790 C300 740 600 700 900 690 C1200 680 1500 700 1700 720 L1700 780 C1500 760 1200 736 900 746 C600 756 300 800 -40 860 Z", "#c9ad78")
    # riders: neighbour and narrator, dog running before
    b += horse(440, 790, .62, 1, "#6a3c24")
    b += man(436, 790 - 190 * .62 + 100 * .5, .5, 1, coat="#7a5a3c", trousers="#3a3a4a", sit=True, hair="#b0703a") if True else ""
    b += horse(820, 780, .62, 1, "#3e3028")
    b += g(man(0, 0, 1, 1, coat="#5a6a3a", trousers="#3a3426", sit=True, hair=BROWN) + line(-30, -180, 40, -310, "#2a1a10", 7), 816, 780 - 190 * .62 + 100 * .5, .5, 1)
    b += dog(1100, 790, .6, 1, run=True) + dog(1010, 800, .55, 1, "#2e2a26", run=True)
    b += "".join(birch(xx, 900, hh, sd) for xx, hh, sd in ((70, 640, 41), (200, 520, 42), (1520, 620, 43)))
    b += tufts(9, 840, 900, 40, "#8a9a44")
    return b

def s16_maxim():
    b = vgrad(0, 0, W, 900, "#6f9a5a", "#4a7040", "#2e4a2a")
    b += glow(900, 120, 520, "#f4efb0", .5)
    # distant trunks and light shafts
    r = R(7)
    for k in range(14):
        xx = 80 + k * 110 + r.uniform(-25, 25)
        b += rect(xx, 120, r.uniform(16, 30), 520, "#3a3226", 0, op(.55))
    b += path("M780 0 L900 0 L1000 640 L640 640 Z", "#fff3b0", e=op(.12)) + path("M1100 0 L1190 0 L1380 640 L1060 640 Z", "#fff3b0", e=op(.1))
    b += rect(0, 600, W, 300, "#3f6a35") + hill(640, "#4f7a3c", 51, 10) + tufts(2, 640, 880, 120, "#7aa550")
    b += ell(850, 780, 460, 60, "#d4c47a", op(.35))
    # big oaks at the sides
    b += rect(-30, -10, 160, 910, "#3a2a1c") + rect(1500, -10, 160, 910, "#3a2a1c")
    b += "".join(ell(xx, yy, 190, 110, c) for xx, yy, c in ((60, 40, "#2e4a2a"), (300, 20, "#3a5a32"), (1560, 30, "#2e4a2a"), (1340, 10, "#3a5a32")))
    # the felled ash: long trunk and fallen crown at left, stump
    b += path("M150 700 L520 650 L520 676 L150 736 Z", "#8a7a68") + path("M150 700 L-20 640 C20 560 160 570 250 610 C200 640 190 680 150 700 Z", "#5a8a44") + ell(60, 650, 120, 50, "#6a9a50")
    b += rect(1240, 690, 80, 60, "#c8b088") + ell(1280, 690, 40, 12, "#e2cba0") + rect(1240, 744, 80, 18, "#6a5a40")
    # horses in the back
    b += horse(1370, 650, .34, -1, "#6a3c24") + horse(1450, 650, .34, -1, "#3e3028")
    # Maxim lying on his back, a straw mat under him
    b += ell(780, 770, 230, 36, "#b49a5e")
    b += g(g(man(0, 0, 1, 1, coat="#7a7a86", trousers="#4a4036", hair="#6a4a2a", beard=("#6a4a2a", 60), arm=[(10, 60), (14, 100)], arm2=[(-4, 60), (6, 110)], shirt="#c8b8a0"), 0, 0, 1, 1), 0, 0, 1, 1, "") \
        if False else ""
    lying = f'<g transform="translate(980 742) rotate(-90) scale(.8)">{man(0, 0, 1, 1, coat="#7a7a86", trousers="#4a4036", hair="#6a4a2a", beard=("#6a4a2a", 60), arm=[(10, 60), (14, 100)], arm2=[(-4, 60), (6, 110)], shirt="#c8b8a0")}</g>'
    b += lying
    b += path("M700 740 C780 722 860 726 940 748 L940 780 L700 776 Z", "#b49a62")
    # peasants standing around, hats in hands
    b += peasant(520, 820, .62, 1, "#8a8478", "#6a4a2a", "#3a2a20", beard=("#7a5a3a", 50))
    b += peasant(620, 790, .56, 1, "#6a7a96", "#3a2a1a", "#3a2a20")
    b += peasant(470, 770, .5, 1, "#a09a8c", "#b08a4a", "#3a2a20", beard=("#b09a6a", 40))
    b += peasant(1130, 830, .62, -1, "#5a6a5a", "#2a1e16", "#3a2a20", beard=("#3a2a1a", 56))
    b += peasant(1020, 790, .54, -1, "#8a7a6a", "#7a5a30", "#3a2a20")
    b += peasant(1200, 770, .5, -1, "#706a80", "#4a3a2a", "#3a2a20")
    # the neighbour and the narrator, standing right, taller
    b += man(1290, 880, .78, -1, coat="#7a4a3a", trousers="#2e2a36", hair="#6a4a24", moust="#6a4a24", arm=[(14, 70), (20, 100)])
    b += sportsman(1410, 890, .78, -1, gun=False)
    b += dog(1100, 880, .5, -1)
    return b


# ---------------------------------------------------------------- XVII
def s17_kolotovka():
    b = sky("#fff6d0", "#ffe9a0", "#f6d890", 560)
    b += glow(900, 90, 600, "#fffbe0", .8) + circ(900, 90, 70, "#fffdf0")
    b += hill(430, "#d4bb7a", 61, 14) + hill(500, "#c9a964", 62, 18)
    b += hill(560, "#bd9a52", 63, 12)
    # village slope: both sides of the great ravine
    ravine = "M650 540 L760 540 L900 900 L430 900 Z"
    b += path("M706 540 L736 540 L820 900 L520 900 Z", "#4a3426")
    b += path("M706 560 L728 560 L790 900 L580 900 Z", "#8a5a3a") + path("M700 560 C720 600 740 640 760 700 L790 900 L690 900 C690 780 700 660 700 560 Z", "#a8754a")
    b += "".join(ell(xx, yy, 60, 14, "#b98a5a") for xx, yy in ((700, 760), (660, 830), (740, 860)))
    b += "".join(path(f"M{xx} {yy} q-30 40 -20 70", "none", "#6a4a30", 7) for xx, yy in ((600, 560), (610, 640)))
    # lean willows down the sandy sides
    b += tree(560, 640, 120, leaf=("#7a8a50", "#8a9a5a", "#6a7a44"), seed=14) + tree(880, 680, 130, leaf=("#7a8a50", "#8a9a5a", "#6a7a44"), seed=15)
    # izbas on both sides
    b += cottage(300, 620, .62, "#a88858", "#a8985a", flip=1) + cottage(180, 700, .72, "#9a7a50", "#b0a060", flip=-1) + cottage(1090, 640, .6, "#a88858", "#a8985a") + cottage(1290, 700, .74, "#9a7a50", "#b0a060", flip=-1) + cottage(1480, 640, .6, "#a88858", "#a8985a")
    # the lone inn at the head of the ravine with a blue board and a lit "eye" window
    b += cottage(1230, 560, .52, "#c0a070", "#b8a860", door="#3a2a1c") if False else ""
    b += g(rect(-92, -104, 184, 104, "#c8ad7c") + path("M-114 -100 L-72 -160 L72 -160 L114 -100 Z", "#a89448") + rect(-64, -84, 40, 34, "#3a3a50") + rect(24, -80, 34, 80, "#4a3a2a")
           + rect(22, -108, 44, 16, "#4a6aa8") + rect(-100, -12, 200, 12, "#00000028"), 880, 570, .9)
    # burned-out aspen shell of the old manor with window holes
    b += rect(320, 580, 130, 60, "#7a7466") + path("M310 584 L385 540 L460 584 Z", "#5a5448") + rect(340, 596, 24, 26, "#e9d9a0") + rect(396, 596, 24, 26, "#e9d9a0")
    b += "".join(path(f"M{xx} 640 q3 -26 12 -38 M{xx+10} 640 q6 -22 -2 -40", "none", "#6a8a3a", 4) for xx in (300, 330, 460, 480, 500))
    # pond black with a cracked bank, huddled sheep
    b += ell(1100, 820, 280, 44, "#5a5a48") + ell(1100, 814, 240, 30, "#6a6a54") + path("M820 820 C960 780 1240 780 1400 820", "none", "#b09a60", 6)
    b += "".join(ell(xx, yy, 34, 18, "#d8cfb8") + ell(xx + 26, yy - 6, 12, 10, "#3a3028") + path(f"M{xx-18} {yy+10} l0 18 M{xx+10} {yy+10} l0 18", "none", "#3a3028", 4) for xx, yy in ((1010, 872), (1060, 880), (1120, 870), (1180, 884)))
    # hens in the dust and the hunter walking up with the dog
    b += "".join(ell(xx, yy, 12, 8, "#b0663a") + path(f"M{xx-4} {yy+6} l-2 14 M{xx+4} {yy+6} l2 14", "none", "#5a4a2a", 2) for xx, yy in ((200, 800), (450, 770), (560, 880)))
    b += sportsman(380, 900, .7, 1, gun=True) + dog(470, 900, .5, 1)
    b += glow(900, 90, 900, "#fff8c0", .18)
    return b

def inn_room(light=True):
    b = logwall(0, 640, "#5e4128", "#2e1e12")
    b += vgrad(0, 640, W, 260, "#3a2616", "#1a100a")
    b += "".join(line(800 + (xx - 800) * .55, 640, xx, 900, "#000", 3, op(.25)) for xx in range(-600, 2300, 150))
    return b

def s17_inn():
    b = inn_room()
    # partition with the big opening, shelves of bottles behind it
    b += rect(560, 120, 700, 520, "#6a4a2c") + rect(600, 190, 620, 250, "#1a100a") + rect(600, 300, 620, 8, "#8a6a40")
    b += "".join(rect(620 + k * 36, 252 if k % 2 else 240, 16, 50 if k % 2 else 62, c) for k, c in zip(range(17), ["#3a6a4a", "#d8d2b8", "#4a7a58", "#c8b878"] * 5))
    b += "".join(rect(620 + k * 44, 262 + 60, 20, 70, c) for k, c in zip(range(14), ["#d8d2b8", "#3a6a4a", "#8a6a3c"] * 5))
    # window with hot daylight on the left, and the wife in the corner
    b += window(120, 170, 260, 240, ("#fff0b0", "#f6dd90"), rain=False, seed=3, curtain=None, garden=False)
    b += glow(250, 290, 420, "#ffe9a0", .45)
    b += woman(480, 640, .78, 1, dress="#7a3a3a", hair="#3a2a1a", style="scarf")
    # Nikolai Ivanych behind the counter
    b += man(900, 690, .85, 1, coat="#b04a3a", trousers="#2a2a30", hair="#cfc8b8", wide=1.55, arm=[(20, 70), (30, 112)], shirt="#d8a070")
    # counter
    b += rect(560, 560, 700, 130, "#5a3a20") + rect(560, 556, 700, 14, "#8a6a3a") + rect(580, 690, 660, 22, "#2e1c10")
    b += "".join(cup(xx, 560, .6) for xx in (700, 780)) + rect(1000, 520, 18, 40, "#3a6a4a")
    # company: Wild Master centre-left, Yakov, contractor on bench, Morgach, Obalduy, peasant with torn shoulder
    b += rect(1150, 700, 340, 24, "#7a5a34") + rect(1170, 724, 14, 80, "#4a3220") + rect(1450, 724, 14, 80, "#4a3220")
    b += man(1180, 760, .96, 1, coat="#6a7a96", trousers="#5a4a3a", hair="#6a4a2a", sit=True, arm=[(14, 60), (60, 90)]) if False else ""
    b += man(1350, 724, .86, -1, coat="#4a5a3a", trousers="#3a3a30", hair="#2a1a10", moust="#2a1a10", sit=True, seat=None, arm=[(14, 62), (50, 70)], arm2=[(-8, 62), (30, 80)])
    b += peasant(1130, 880, .94, -1, "#6a5a4a", "#9a8a6a", None, beard=("#8a7a5a", 54))
    b += man(300, 900, 1.0, 1, coat="#3a5a8a", trousers="#2a2a3a", hair="#d8b070", wide=.85, arm=[(10, 60), (20, 104)])
    b += man(780, 900, 1.15, 1, coat="#8a4a3a", trousers="#3a2a24", hair="#2a1a14", beard=("#2a1a14", 60), wide=1.35, arm=[(10, 50), (-20, 100)], arm2=[(-8, 50), (6, 100)])
    b += man(1010, 900, .9, -1, coat="#7a6a56", trousers="#3a3228", hair="#b09a5a", moust="#b09a5a", sit=False, arm=[(14, 60), (16, 110)])
    b += man(130, 900, .94, 1, coat="#b0a080", trousers="#4a3a2a", hair="#4a3a2a", arm=[(14, 70), (30, 110)])
    b += lamp(1380, 540, .4, halo=False) if False else ""
    return b

def s17_yakov():
    b = inn_room()
    b += glow(800, 330, 700, "#ffd890", .55)
    b += window(1160, 150, 240, 230, ("#fff0b0", "#f2d890"), rain=False, seed=4, curtain=None, garden=False)
    # dark listening ring: faces turned to the singer
    b += man(250, 900, 1.12, 1, coat="#8a4a3a", trousers="#3a2a24", hair="#2a1a14", beard=("#2a1a14", 60), wide=1.45, arm=[(12, 56), (10, 100)], arm2=[(-8, 56), (6, 100)])  # Wild Master
    b += g(man(0, 0, 1, 1, coat="#3a2a38", trousers="#201a24", hair="#2a1a10", moust="#2a1a10", sit=True, seat=None), 1330, 760, .95, -1)  # contractor
    b += rect(1200, 700, 360, 26, "#5a3a22") + rect(1220, 726, 14, 90, "#3a2616") + rect(1510, 726, 14, 90, "#3a2616")
    b += woman(1100, 900, .98, -1, dress="#8a3a3a", hair="#3a2a1a", style="scarf", wide=1.05)  # wife, straightening up
    b += peasant(430, 900, .9, 1, "#5a5448", "#9a8a6a", None, beard=("#8a7a5a", 54))
    b += man(1010, 900, 1.0, -1, coat="#5a5a6a", trousers="#2a2a30", hair="#4a3a2a", arm=[(12, 60), (14, 108)])
    # Yakov in the light
    b += glow(720, 380, 360, "#ffe6b0", .5)
    b += man(720, 900, 1.34, 1, coat="#4a70a8", trousers="#2a2a3a", hair="#d8b46a", wide=.8, tilt=-10,
             arm=[(30, 54), (14, -8)], arm2=[(-14, 54), (-6, 100)], shirt="#efe9dc")
    # sound: soft arcs of light rising from him
    b += "".join(path(f"M{720+d*70} {320-k*16} q{d*60} {-70-k*14} {d*30} {-170-k*20}", "none", "#fff0c0", 3, op(.35 - k * .08)) for d in (-1, 1) for k in range(3))
    b += glow(720, 150, 200, "#fff0c0", .25)
    return b


# ---------------------------------------------------------------- XVIII
def s18_post_station():
    b = rect(0, 0, W, 660, "#8a7a5e")
    yy = 0
    while yy < 660:
        b += rect(0, yy, W, 3, "#4a3c2a", 0, op(.6)); yy += 72
    b += rect(0, 590, W, 70, "#00000030")
    b += vgrad(0, 660, W, 240, "#4a3220", "#1e130c")
    b += "".join(line(800 + (xx - 800) * .55, 660, xx, 900, "#000", 3, op(.25)) for xx in range(-600, 2300, 150))
    # grey autumn window onto the muddy road
    b += window(1000, 130, 360, 330, ("#8a929a", "#aab0b0"), rain=True, seed=12, curtain=None, garden=False)
    b += path("M1000 360 L1360 360 L1360 460 L1000 460 Z", "#6a5a44") + path("M1000 400 Q1180 380 1360 410", "none", "#8a8a84", 6)
    b += rect(1060, 300, 40, 60, "#4a3a2a", 0, op(.6)) + path("M1180 330 l30 -60 l30 60 Z", "#4a4034", e=op(.6))
    # sullen superintendent at the door
    b += rect(150, 190, 190, 470, "#4a3220") + rect(166, 206, 158, 454, "#5a3e28")
    b += man(250, 690, 1.05, 1, coat="#4a4e4a", trousers="#2a2a2a", hair="#6a6256", style="short", beard=None, arm=[(0, 60), (-6, 70)], arm2=[(0, 60), (4, 72)], wide=1.1) if False else ""
    b += man(260, 700, 1.0, 1, coat="#5a5a4c", trousers="#2a2a2a", hair="#6a6256", arm=[(6, 60), (30, 62)], arm2=[(-4, 62), (12, 60)])
    # bench, table with samovar and bottle; narrator seated, dog under the table
    b += rect(430, 600, 520, 18, "#7a5a34") + rect(450, 618, 14, 120, "#4a3220") + rect(900, 618, 14, 120, "#4a3220")
    b += sportsman(560, 756, .96, 1, gun=False, sit=True, seat="#6a4a2c") if False else ""
    b += g(man(0, 0, 1, 1, coat="#5a6a3a", trousers="#3a3426", hair=BROWN, sit=True, arm=[(20, 62), (90, 80)], arm2=[(10, 62), (70, 84)]), 640, 760, 1.0, 1)
    b += rect(560, 612, 200, 10, "#7a5a34", 0)
    b += table(920, 560, 340, 170, "#d8cdb0")
    b += samovar(990, 566, .8) + cup(850, 566, .8) + cup(1070, 566, .7)
    b += rect(780, 520, 20, 46, "#5a3a22") + rect(784, 506, 12, 16, "#5a3a22")
    b += line(520, 600, 600, 330, "#2a1a10", 8)  # gun against the wall
    b += dog(1180, 880, .8, -1)
    b += g(path("M-20 0 L-20 -80 C-20 -100 -8 -110 0 -112 C8 -110 20 -100 20 -80 L20 0 Z", "#6a5a3a") + path("M0 -112 L0 -140", "none", "#4a3a2a", 4), 1470, 640, 1, 1) if False else ""
    pass
    b += rect(0, 0, W, H, "#10161e", 0, op(.14))
    return b

def s18_sleigh():
    b = sky("#6a8ab8", "#e8a8a0", "#fbd8a8", 560)
    b += glow(300, 520, 520, "#ffd890", .6) + circ(300, 520, 60, "#fff0d0")
    b += hill(480, "#c8c4d8", 71, 10) + hill(540, "#dcd8e8", 72, 14)
    # snow field with blue shadows
    b += rect(0, 540, W, 360, "#ece8f0") + vgrad(0, 540, W, 360, "#f2eef4", "#cfd0e6")
    b += "".join(ell(xx, yy, 200, 12, "#aab0d8", op(.55)) for xx, yy in ((300, 600), (900, 640), (1400, 600), (700, 760), (200, 850)))
    # village on a far rise with smoke
    b += "".join(cottage(xx, yy, ss, wall_="#8a7c88", roof="#f4f0f6", door="#3a3040", win=False) for xx, yy, ss in ((1180, 580, .2), (1260, 570, .17), (1340, 584, .2)))
    b += "".join(path(f"M{xx} 500 q-10 -30 8 -60 q14 -26 -4 -50", "none", "#fff", 8, op(.5)) for xx in (1190, 1352))
    # bare birches, long shadows
    b += "".join(birch(xx, yy, hh, sd, bare=True) for xx, yy, hh, sd in ((90, 700, 520, 81), (200, 660, 400, 82), (1500, 740, 560, 83), (1420, 650, 380, 84)))
    # sleigh track
    b += path("M-20 840 C300 800 700 760 1000 760 C1300 760 1500 800 1640 830", "none", "#aeb4d8", 14, op(.7))
    # horse, sleigh, two figures
    b += horse(1000, 770, .5, 1, "#6a3c24")
    b += path("M880 640 L760 700", "none", "#2a1a10", 3) if False else ""
    b += sleigh(660, 780, .85, 1)
    b += man(570, 740, .52, 1, coat="#4a4a58", trousers="#2a2a30", hair=BROWN, sit=True, arm=[(14, 66), (26, 100)])
    b += g(woman(0, 0, 1, 1, dress="#9a3a3a", hair="#6a3a1a", style="scarf", sit=True, arm=[(30, 40), (90, 48)], arm2=[(20, 50), (70, 56)]), 750, 780, .52, 1)
    b += path("M780 720 L880 690 L990 676", "none", "#2a1a10", 2.5)
    b += g("".join(circ(xx, yy, 3, "#fff") for xx, yy in ((0, 0), (30, 40), (-40, 60))), 700, 600, 1, 1, op(.0))
    b += "".join(circ(xx, yy, 2.5, "#fff", op(.8)) for xx, yy in ((420, 700), (460, 740), (520, 780), (350, 820), (560, 830)))
    return b


ITEMS = [
 dict(name="s15_road_to_tatyana", fn=s15_road_to_tatyana, part="XV", para=1, alt="A May road between green rye and birches; a tarantass with two horses drives toward a small manor with apple trees behind a pond.",
      focus=[[0.5,0.7],[0.8,0.55],[0.3,0.3]], fx=None, fig=None, art_part=True),
 dict(name="s15_sketchbook", fn=s15_sketchbook, part="XV", para=10, alt="At tea in a sunny room a plump gentleman in a white wig looks through a boy's sketchbook; the old aunt sits by the samovar.",
      focus=[[0.35,0.65],[0.28,0.52],[0.62,0.5]], fx=None, fig={"caption": "Andryusha's sketchbook", "caption_ru": "Альбом Андрюши"}, art_part=False),
 dict(name="s16_riding_to_grouse", fn=s16_riding_to_grouse, part="XVI", para=1, alt="On a bright July morning two riders and two running dogs follow a track through rye toward a wood, going after black grouse.",
      focus=[[0.5,0.78],[0.3,0.75],[0.7,0.5]], fx=None, fig=None, art_part=True),
 dict(name="s16_maxim", fn=s16_maxim, part="XVI", para=24, alt="In a forest clearing the contractor Maxim lies on the ground by a felled ash; peasants stand round with caps in hand, the squire and the narrator beside them.",
      focus=[[0.55,0.82],[0.3,0.82],[0.8,0.7]], fx=None, fig={"caption": "Maxim by the felled ash", "caption_ru": "Максим у срубленного ясеня"}, art_part=False),
 dict(name="s17_kolotovka", fn=s17_kolotovka, part="XVII", para=1, alt="The scorched village of Kolotovka under a white July sun, split by a great ravine; a lone inn with a blue board stands at its head.",
      focus=[[0.55,0.72],[0.45,0.7],[0.7,0.45]], fx=None, fig=None, art_part=True),
 dict(name="s17_inn", fn=s17_inn, part="XVII", para=17, alt="In the dim village inn the innkeeper stands behind the counter among the gathered men; young Yakov in a blue coat waits for the singing contest.",
      focus=[[0.2,0.78],[0.55,0.45],[0.8,0.8]], fx=None, fig={"caption": "The company at the Pritynny inn", "caption_ru": "Общество в Притынном кабачке"}, art_part=False),
 dict(name="s17_yakov", fn=s17_yakov, part="XVII", para=70, alt="Pale Yakov, hand at his throat, sings in the light while the whole inn stands still and listens; the contractor leans on the wall.",
      focus=[[0.45,0.55],[0.45,0.4],[0.8,0.6]], fx=None, fig={"caption": "Yakov sings", "caption_ru": "Яков поёт"}, art_part=False),
 dict(name="s18_post_station", fn=s18_post_station, part="XVIII", para=1, alt="A gloomy autumn post-house waiting room with rain at the window; the narrator waits at the table while the old superintendent mutters by the door.",
      focus=[[0.4,0.7],[0.65,0.35],[0.15,0.5]], fx=None, fig=None, art_part=True),
 dict(name="s18_sleigh", fn=s18_sleigh, part="XVIII", para=69, alt="On a frosty clear winter evening a young woman in a red coat drives a sleigh with one horse over snow toward a distant village.",
      focus=[[0.5,0.78],[0.2,0.35],[0.8,0.65]], fx=None, fig={"caption": "Matryona drives the sleigh", "caption_ru": "Матрёна правит санками"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_04.json", "w"), ensure_ascii=False, indent=1)
    print(len(ITEMS), "pictures")

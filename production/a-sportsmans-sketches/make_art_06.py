#!/usr/bin/env python3
"""A Sportsman's Sketches, art group 06: XXII The End of Chertop-hanov, XXIII Living Relic, XXIV The Knocking, XXV Forest and Steppe."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *


# ---------------------------------------------------------------- recurring characters
def sportsman(x, y, s=1.0, flip=1, **kw):
    kw.setdefault("coat", "#4f6238"); kw.setdefault("trousers", "#3a3328"); kw.setdefault("hair", "#6a4a2a")
    kw.setdefault("moust", "#6a4a2a")
    return man(x, y, s, flip, **kw)

def yermolai(x, y, s=1.0, flip=1, **kw):
    kw.setdefault("coat", "#6a5a40"); kw.setdefault("trousers", "#2e2822"); kw.setdefault("hair", "#2a1c14")
    kw.setdefault("beard", ("#2a1c14", 40))
    return man(x, y, s, flip, **kw)

def chertop(x, y, s=1.0, flip=1, **kw):
    kw.setdefault("coat", "#6a2c2c"); kw.setdefault("trousers", "#2a2a36"); kw.setdefault("hair", "#8a8a88")
    kw.setdefault("moust", "#8a8a88"); kw.setdefault("tall", 0.95)
    return man(x, y, s, flip, **kw)

def dog(x, y, s=1.0, flip=1, col="#b8743a"):
    b = ell(0, -34, 40, 17, col) + path("M-34 -40 C-56 -50 -62 -66 -58 -76", "none", col, 8)
    b += "".join(path(f"M{a} -26 L{a} 0", "none", col, 8) for a in (-26, -14, 22, 32))
    b += path("M30 -44 C46 -64 62 -62 70 -52 L84 -52 L84 -42 L66 -36 Z", col) + path("M44 -62 q-8 22 6 26", "none", "#6a3c20", 10) + circ(64, -52, 2.5, INK)
    return g(b, x, y, s, flip)

def gun(x1, y1, x2, y2):
    return line(x1, y1, x2, y2, "#2a1a10", 7) + line(x1, y1, x1 + (x2 - x1) * .4, y1 + (y2 - y1) * .4, "#6a4020", 11)

def bag(x, y, s=1.0):
    return g(path("M-26 0 L26 0 L20 52 L-20 52 Z", "#8a6a3c") + path("M-26 0 Q0 -22 26 0", "none", "#5a4020", 5), x, y, s)


# ---------------------------------------------------------------- scenery helpers
def sky(top, mid, bot, h=620):
    return vgrad(0, 0, W, h, top, mid, bot)

def sun(x, y, r, col="#ffe6a0", halo="#ffc873"):
    return glow(x, y, r * 5, halo, .55) + circ(x, y, r, col)

def cloud(x, y, s, col="#fbf3e4", o=.9):
    return g(ell(0, 0, 150, 30, col) + ell(-60, -24, 80, 34, col) + ell(30, -36, 90, 42, col) + ell(90, -12, 70, 28, col), x, y, s, 1, op(o))

def birch(x, base, h, seed=1, leaf=("#6a8a3c", "#7a9a48", "#58783a")):
    r = R(seed)
    b = path(f"M{x-7} {base} L{x-4} {base-h*.8:.0f} L{x+4} {base-h*.8:.0f} L{x+8} {base} Z", "#ece6d6")
    for k in range(7):
        yy = base - r.uniform(.05, .75) * h
        b += rect(x - 6, yy, 12, 4, "#2a2420")
    for _ in range(14):
        b += ell(x + r.uniform(-.2, .2) * h, base - h * .82 + r.uniform(-.16, .12) * h, r.uniform(.07, .12) * h, r.uniform(.05, .09) * h, r.choice(leaf))
    return b

def izba(x, y, s=1.0, wall_="#8a6a46", roof="#b69a58", lit=False):
    b = rect(-130, -110, 260, 110, wall_) + "".join(rect(-130, -110 + k * 22, 260, 3, "#00000030") for k in range(1, 5))
    b += path("M-160 -100 L-100 -190 L100 -190 L160 -100 Z", roof) + "".join(line(-150 + k * 30, -102, -100 + k * 22, -188, "#00000028", 3) for k in range(10))
    b += rect(-86, -84, 44, 40, "#ffc873" if lit else "#3a3a44") + rect(-90, -88, 52, 6, "#d8c8a0") + rect(40, -76, 40, 76, "#3a2a1c")
    return g(b, x, y, s)

def haystack(x, y, s=1.0, col="#c9a24a"):
    return g(path("M-120 0 C-120 -90 -60 -170 0 -176 C60 -170 120 -90 120 0 Z", col) + path("M-70 0 C-60 -70 -20 -130 0 -150 M30 0 C34 -60 50 -110 70 -130", "none", "#a8822e", 4), x, y, s)

def reeds(seed, y0, y1, n, col="#4a5a3a", x0=0, x1=W, h=(40, 90)):
    r = R(seed); b = ""
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1); hh = r.uniform(*h); l = r.uniform(-8, 8)
        b += path(f"M{x:.0f} {y:.0f} Q{x+l/2:.0f} {y-hh/2:.0f} {x+l:.0f} {y-hh:.0f}", "none", col, 3)
        if r.random() < .4: b += ell(x + l, y - hh - 6, 4, 12, "#3a2a20")
    return b

def stars(seed, n, y1=400):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, y1), r.uniform(1, 2.4), "#f6f0d8", op(f"{r.uniform(.4, 1):.2f}")) for _ in range(n))

def stubble(seed, y0, y1, n, cols=("#b8923e", "#c8a24c", "#a8822e")):
    r = R(seed); b = ""
    for _ in range(n):
        x, y = r.uniform(0, W), r.uniform(y0, y1); c = r.choice(cols)
        b += path(f"M{x:.0f} {y:.0f} l{r.uniform(-4, 4):.0f} {-r.uniform(8, 18):.0f}", "none", c, 3)
    return b


# ================================================================ XXII
def s22_masha_leaves():
    b = sky("#e8a870", "#f2c488", "#fae0a8", 600) + sun(1130, 470, 52, "#fff0c0")
    b += cloud(300, 150, 1.0, "#f6d2a0", .8) + cloud(900, 100, .8, "#f6d2a0", .7)
    b += hill(520, "#8a8a58", 4, 20) + hill(560, "#6a7a44", 7, 22)
    for i, bx in enumerate((60, 190, 1230, 1380, 1520, 90, 1300)):
        b += birch(bx, 590 + (i % 3) * 10, 320 + (i * 37) % 90, i + 2)
    b += rect(0, 590, W, 310, "#7a7a44") + tufts(3, 600, 880, 60, "#5a6a34")
    b += path("M-60 900 C300 760 700 700 1040 640 L1160 640 C800 720 480 790 220 900 Z", "#b89a66")
    b += path("M-60 900 C300 760 700 700 1040 640 L1060 650 C700 720 360 790 120 900 Z", "#a88a58", None, 0, op(.5))
    # Masha, back to the low sun, a bundle on the ground; Chertop-hanov runs up from the left
    b += ell(760, 722, 60, 10, "#00000030") + ell(430, 792, 70, 11, "#00000030")
    b += g(path("M-16 0 C-22 -30 -8 -42 6 -42 C20 -42 26 -26 18 0 Z", "#d8c8a8"), 910, 745, 1.0)
    b += woman(780, 728, .66, 1, dress="#9a3a3a", hair="#1c141a", style="scarf", arm=[(10, 56), (-8, 84)], arm2=[(-10, 56), (12, 86)])
    b += chertop(470, 800, .72, 1, arm=[(40, 40), (80, 14)], arm2=[(-8, 60), (4, 100)])
    return b

def s22_malek_adel_yard():
    b = sky("#9fc4dc", "#cfe0e6", "#f2eedc", 560) + cloud(300, 130, 1.2) + cloud(1200, 190, 1.0)
    b += hill(470, "#7a9a58", 3, 18) + rect(0, 520, W, 380, "#9a8a58") + tufts(2, 560, 880, 70, "#6a7a3a")
    # low wooden manor house with a porch, behind
    b += rect(940, 330, 560, 200, "#a88a58") + "".join(rect(940, 330 + k * 25, 560, 3, "#00000028") for k in range(1, 8))
    b += path("M910 336 L1010 240 L1430 240 L1530 336 Z", "#6a5238") + rect(1010, 380, 52, 60, "#43404a") + rect(1210, 380, 52, 60, "#43404a") + rect(1380, 380, 52, 60, "#43404a")
    b += rect(1090, 430, 90, 100, "#5a3a24") + rect(1070, 520, 130, 16, "#7a5a38") + rect(1070, 536, 130, 10, "#6a4a2c")
    b += tree(190, 560, 380, "#3a2a1c", ("#4e7a3a", "#5e8a46", "#3f6a30"), 5)
    b += rect(120, 640, 700, 8, "#6a4a2c", 0, op(.3))
    # the grey horse, shown whole, and Chertop-hanov patting its neck
    b += ell(620, 800, 180, 20, "#00000030")
    b += horse(620, 800, .92, 1, col="#b9bbc0")
    b += path("M742 560 C770 538 800 540 820 560", "none", "#8a8c92", 10, op(.0))
    b += chertop(850, 806, .72, -1, arm=[(-30, 40), (-56, 10)], arm2=[(0, 60), (-10, 100)])
    # Leiba the horse-dealer (small, dark caftan, round hat), to the left
    b += man(340, 808, .62, 1, coat="#2a2a2e", trousers="#1e1e22", hair="#1a1214", beard=("#2a1a14", 60), arm=[(20, 50), (46, 24)])
    b += ell(346, 604, 28, 7, "#1a1618") + rect(330, 584, 32, 22, "#1a1618", 4)
    return b

def s22_empty_stable():
    b = sky("#0f1830", "#1c2a48", "#2e3c58", 560) + stars(8, 60, 300) + circ(1320, 150, 30, "#e8e2c8", op(.0))
    b += rect(0, 560, W, 340, "#2a2a30") + tufts(3, 600, 880, 40, "#2a3a30")
    # stable: long low wall of boards with the open door, thatched roof, fence and field to the left
    b += rect(560, 330, 760, 260, "#4a3a2c") + "".join(rect(560 + k * 38, 330, 3, 260, "#00000040") for k in range(1, 20))
    b += path("M520 340 L600 230 L1280 230 L1360 340 Z", "#5a4c34") + "".join(line(540 + k * 40, 338, 610 + k * 32, 232, "#00000030", 3) for k in range(20))
    b += rect(840, 400, 150, 190, "#0a0608") + rect(780, 400, 62, 190, "#3a2c20") + path("M780 400 L842 410 L842 590 L780 590 Z", "#4a382a")
    b += rect(1120, 400, 90, 60, "#0a0608")
    b += rect(0, 700, 560, 8, "#4a3a2c") + "".join(rect(60 + k * 120, 650, 12, 72, "#4a3a2c") for k in range(5)) + rect(0, 676, 560, 8, "#4a3a2c")
    b += glow(940, 700, 380, "#ffc873", .38)
    b += ell(1000, 830, 120, 12, "#00000050")
    # lantern, master in white shirt with long hair, boy Perfishka running behind
    b += glow(700, 740, 160, "#ffc873", .6)
    b += chertop(760, 840, .72, -1, coat="#e6e0d0", trousers="#d8d2c2", hair="#8a8a88", arm=[(-30, 50), (-70, 80)], arm2=[(0, 60), (-20, 110)])
    b += circ(690, 746, 14, "#ffe8a0") + rect(680, 722, 20, 30, "none", 0, 'stroke="#2a1a10" stroke-width="3"') + line(690, 716, 696, 700, "#2a1a10", 3)
    b += child(1010, 850, 1.1, 1, col="#e0d8c8", hair="#6a4a2a", arm=[(20, 40), (44, 4)])
    # the door of the stable, the empty stall dimly seen, a broken-off bar on the ground
    b += line(560, 800, 640, 790, "#6a4a30", 8)
    return b

def s22_ravine():
    b = sky("#f0b878", "#e89a70", "#a86a78", 520) + sun(260, 440, 46, "#ffd89a", "#ffb060")
    b += cloud(900, 150, 1.3, "#e0a890", .8) + cloud(300, 220, .9, "#e0a890", .7)
    # edge of the oak wood on the right, steppe fields
    b += hill(470, "#4a5a48", 6, 20) + rect(0, 520, W, 380, "#6e7a44") + stubble(3, 560, 700, 90)
    for i, tx in enumerate((1130, 1260, 1390, 1500, 1050)):
        b += tree(tx, 560 + (i % 2) * 14, 280 + (i * 40) % 100, "#2a1e16", ("#2f4a2c", "#3a5a34", "#28402a"), i + 4)
    # ravine: dark cut across the foreground with shrubs
    b += path("M-40 640 C300 600 640 700 960 690 C1200 684 1400 720 1660 700 L1660 900 L-40 900 Z", "#3a3a24")
    b += path("M-40 740 C300 700 640 770 960 760 C1200 752 1400 790 1660 770 L1660 900 L-40 900 Z", "#242618")
    r = R(6)
    for _ in range(40):
        b += ell(r.uniform(0, W), r.uniform(700, 860), r.uniform(26, 60), r.uniform(18, 32), r.choice(["#3a4a2c", "#2c3a22", "#4a5a30"]))
    # a grey horse standing on the dusty road, a man far from it on the slope with his back turned
    b += path("M-60 640 C300 600 700 620 1100 600 L1100 630 C700 660 300 680 -60 700 Z", "#b89a6a", None, 0, op(.8))
    b += ell(420, 666, 90, 9, "#00000030") + horse(420, 664, .42, -1, col="#b9bbc0")
    b += ell(820, 640, 40, 7, "#00000030") + chertop(820, 636, .44, 1, arm=[(30, 40), (70, 30)], arm2=[(0, 60), (4, 98)], coat="#6a2c2c")
    b += path("M866 534 l24 -10", "none", "#17121a", 4)
    return b

def s22_deathbed():
    b = wall("#4a3c30", "#3a2e24", "#2a1c14", 640)
    b += window(1150, 160, 220, 300, sky=("#4a5a78", "#8a98b0"), rain=False, curtain=None, garden=False)
    b += glow(1260, 300, 520, "#a8b8d8", .28)
    # plain iron bed, horse blanket, shaggy cloak for pillow
    b += rect(250, 540, 820, 28, "#2a1c14") + rect(250, 540, 14, 150, "#2a1c14") + rect(1056, 540, 14, 150, "#2a1c14")
    b += path("M270 548 C300 480 760 470 1050 520 L1050 560 L270 560 Z", "#7a4a34") + "".join(line(300 + k * 70, 530, 316 + k * 70, 556, "#5a3220", 4) for k in range(11))
    b += ell(330, 508, 90, 34, "#2a2218") + circ(330, 484, 34, "#d8b8a0") + path("M296 470 C300 452 340 446 364 470 C340 462 316 466 300 484 Z", "#8a8a88")
    b += path("M300 500 C310 520 350 520 364 500 L372 530 C340 540 310 540 296 530 Z", "#8a8a88")
    b += line(430, 520, 640, 524, "#c8b490", 4) + path("M640 524 q16 -4 28 6", "none", "#17121a", 5)
    # constable standing at the foot of the bed with a cap, Perfishka by the door
    b += man(1180, 700, .72, -1, coat="#3a4a62", trousers="#2a2a36", hair="#5a3a24", moust="#5a3a24", arm=[(-10, 60), (-20, 100)])
    b += child(1430, 706, 1.15, -1, col="#c8b8a0", hair="#8a6a40")
    b += rect(1370, 330, 120, 360, "#2a1c14", 4) + rect(1380, 340, 100, 350, "#3a2a1c", 4) if False else ""
    b += glow(330, 520, 260, "#d8d0b8", .12)
    return b


# ================================================================ XXIII
def s23_stubble_hunt():
    b = sky("#87b8dc", "#bcd8e4", "#f4ecd0", 560) + cloud(300, 150, 1.1) + cloud(1050, 100, .9) + cloud(1400, 220, 1.2, "#fffaf0", .85)
    b += sun(1450, 120, 40, "#fff6c8", "#fff0a0")
    b += hill(450, "#8a9a60", 2, 24) + hill(500, "#a8a458", 5, 22)
    b += rect(0, 540, W, 360, "#c4a44a") + "".join(rect(0, 560 + k * 36, W, 5, "#a8862c", 0, op(.5)) for k in range(10)) + stubble(5, 580, 880, 180)
    b += g(birch(0, 0, 230, 3) + birch(70, 10, 190, 5), 140, 520, 1)
    b += ell(1130, 700, 180, 16, "#00000028") + haystack(1130, 700, 1.5) + haystack(1420, 640, .9)
    # sportsman resting against the stack, Yermolai standing, the dog panting in the shade
    b += ell(820, 790, 80, 10, "#00000030") + sportsman(840, 790, .78, 1, sit=False, arm=[(20, 40), (36, 20)], arm2=[(-4, 50), (6, 92)])
    b += gun(900, 580, 940, 770) + bag(790, 560, .6)
    b += yermolai(560, 780, .76, 1, arm=[(30, 30), (66, -6)], arm2=[(-8, 56), (4, 98)])
    b += dog(1040, 800, .8, -1)
    return b

def s23_lukerya():
    # the wattle shed at the apiary: dim interior, a shaft of morning light from the door, Lukerya lying on a board bed
    b = rect(0, 0, W, 900, "#2e2216") + "".join(rect(40 + k * 80, 0, 6, 700, "#1c140c") for k in range(20))
    b += "".join(path(f"M0 {110 + k * 70} Q400 {90 + k * 70} 800 {112 + k * 70} T1600 {110 + k * 70}", "none", "#43321e", 6) for k in range(10))
    b += rect(0, 700, W, 200, "#2a1c10")
    # the open doorway at the right with the bright summer garden outside
    b += rect(1180, 150, 330, 550, "#fff2c0") + vgrad(1180, 150, 330, 550, "#bfe0f0", "#e8f0d0", "#9ab868")
    b += rect(1190, 480, 310, 220, "#7aa050") + ell(1340, 560, 80, 40, "#5a8a3a") + circ(1250, 520, 7, "#f4d4e0") + circ(1380, 540, 7, "#f4d4e0") + circ(1440, 500, 7, "#fff0a0")
    b += rect(1166, 140, 20, 570, "#18100a") + rect(1504, 140, 20, 570, "#18100a") + rect(1160, 136, 370, 20, "#18100a")
    b += path("M1180 700 L1500 700 L900 880 L180 880 Z", "#fff0b0", None, 0, op(.0))
    b += path("M1180 150 L1180 700 L260 860 L240 620 Z", "#ffe8a0", None, 0, op(.12))
    b += glow(1100, 520, 520, "#ffe8a0", .3)
    # the bed: planks on a bench, a grey sheet, Lukerya's small body under a blanket and bronze head on the pillow
    b += rect(300, 590, 700, 16, "#6a4a2c") + rect(320, 606, 14, 120, "#3a2a18") + rect(960, 606, 14, 120, "#3a2a18")
    b += path("M330 590 C400 530 700 530 960 575 L960 592 L330 592 Z", "#a89878") + path("M450 570 C520 546 760 548 940 578 L940 592 L450 592 Z", "#8a7a5a")
    b += ell(380, 560, 74, 24, "#c8b898") + circ(384, 530, 29, "#a8744a") + circ(384, 530, 29, "#d4a872", op(.4))
    b += path("M350 516 C354 490 414 486 420 520 C410 506 378 506 362 540 Z", "#c8c0b0") + path("M356 544 C370 566 400 566 414 544", "none", "#c8c0b0", 8)
    b += circ(398, 527, 2.4, INK) + path("M392 546 q10 6 20 -2", "none", "#6a3a28", 3)
    b += path("M410 575 C430 574 450 582 462 590", "none", "#a8744a", 11)
    # jar of wildflowers and an icon in the corner with a small lamp
    b += rect(540, 520, 36, 50, "#7aa0b8", 8) + path("M550 520 L538 440 M558 520 L560 430 M566 520 L584 450", "none", "#4a7a34", 4) + circ(538, 436, 12, "#e8c8e0") + circ(560, 426, 12, "#fff0a0") + circ(584, 446, 12, "#e8a0a0")
    b += rect(150, 190, 90, 120, "#5a3a20", 4) + rect(160, 200, 70, 100, "#c89a42") + circ(195, 240, 22, "#e8c890") + glow(195, 330, 120, "#ffc873", .5) + circ(195, 330, 7, "#ffd890")
    # the sportsman, bent over, hat in hand, at the bedside (drawn calm)
    b += sportsman(700, 760, .86, -1, sit=False, arm=[(0, 70), (-4, 116)], arm2=[(10, 56), (22, 98)], tilt=-8)
    return b


# ================================================================ XXIV
def s24_hut_morning():
    b = wall("#8a6a46", "#6a4c2e", "#3a2616", 620)
    b += window(1010, 150, 240, 230, sky=("#9ec0dc", "#e8e8d0"), rain=False, curtain=None, garden=True) + glow(1130, 290, 400, "#fff0b0", .35)
    # the narrator on a small cot, blanket thrown aside, sitting up; Yermolai at the door with his cap in hand
    b += rect(120, 560, 560, 20, "#5a3a22") + rect(130, 580, 14, 100, "#3a2414") + rect(656, 580, 14, 100, "#3a2414")
    b += rect(150, 520, 500, 44, "#c8b898", 8) + ell(190, 508, 56, 22, "#e8dcc0")
    b += sportsman(400, 556, .8, 1, sit=True, arm=[(30, 50), (68, 40)], arm2=[(0, 60), (10, 90)], shirt="#efe9dc", coat="#e6dcc4")
    b += rect(980, 460, 380, 20, "#6a4a2c") + rect(1000, 480, 14, 160, "#3a2414") + rect(1330, 480, 14, 160, "#3a2414")
    # the empty shot pouch lying flat on the table, powder flask, game bag
    b += path("M1060 460 L1160 460 L1150 428 L1070 428 Z", "#8a6a3c") + path("M1070 428 Q1110 408 1150 428", "none", "#5a4020", 5)
    b += ell(1250, 452, 22, 14, "#7a4a2a") + rect(1236, 424, 28, 20, "#c89a42") + ell(1170, 454, 14, 7, "#d8c8a0")
    b += gun(1380, 300, 1410, 470)
    b += yermolai(1480, 760, .84, -1, arm=[(-30, 50), (-40, 90)], arm2=[(-6, 60), (-2, 106)], coat="#6a5a40")
    b += dog(880, 840, .9, 1) + rect(0, 760, 0, 0, "#000")
    return b

def s24_ford():
    b = sky("#0e1630", "#1f3052", "#3a4a68", 520) + stars(12, 70, 300) + glow(1180, 170, 300, "#e8e8d0", .45) + circ(1180, 170, 46, "#f4f0d8")
    b += hill(480, "#1c2a36", 2, 22) + hill(520, "#18232c", 6, 20) + rect(0, 520, W, 380, "#202e44")
    # far bank with a line of willows, river with moonlit streaks, mist
    b += "".join(ell(60 + k * 130, 520, 70, 36, "#10201c") for k in range(14))
    b += vgrad(0, 540, W, 360, "#2a3e5c", "#1a2a44", "#101c30")
    r = R(4)
    for _ in range(46):
        x, y = r.uniform(900, 1500), r.uniform(560, 880)
        b += line(x, y, x + r.uniform(40, 120), y, "#d8e0d0", 3, op(f"{r.uniform(.15, .5):.2f}"))
    b += ell(1180, 560, 120, 20, "#e8e8d0", op(.2))
    b += ell(800, 600, 700, 40, "#a8b8c8", op(.18)) + ell(1200, 540, 500, 30, "#a8b8c8", op(.14))
    # tarantass with a shaggy horse standing belly-deep; the water ripples round them
    wy = 760
    b += ell(690, wy + 10, 340, 24, "#0a1220", op(.5))
    b += horse(450, wy, .9, 1, col="#4a3c30")
    b += path("M300 640 q30 -10 60 0", "none", "#c8d4dc", 3, op(.3))
    b += g(path("M-130 -100 L-130 -118 L150 -118 L140 -86 L100 -80 L-110 -80 Z", "#3a4a5a") + rect(-120, -80, 250, 10, "#2a1a10") + rect(-130, -132, 280, 18, "#5a3a20", 5) + path("M-110 -132 L-110 -190 L-40 -190 L-40 -132 Z", "#6a4a2c") + path("M-60 -132 C-70 -230 40 -250 70 -196 L70 -132 Z", "#2a2420") + line(150, -100, 270, -64, "#2a1a10", 7), 880, wy - 56, 1.2, 1)
    b += circ(880 - 70, wy - 130, 36, "#1c1820")
    # the driver Filofei, small, sits on the front seat with his hat down; reflections and ripples
    b += man(980, wy - 150, .5, 1, sit=True, coat="#5a4a38", trousers="#2a2a2e", hair="#3a2a20", beard=("#3a2a20", 46), tilt=6)
    b += ell(450, wy + 6, 190, 12, "#a8c0d8", op(.25)) + ell(880, wy + 6, 300, 14, "#a8c0d8", op(.22))
    b += reeds(3, 800, 890, 70, "#10201c", 0, 300, (60, 130)) + reeds(5, 820, 890, 70, "#10201c", 1250, 1600, (60, 140))
    b += ell(1340, 610, 40, 12, "#e8e0c8", op(.25))
    return b


# ================================================================ XXV
def s25_forest_steppe():
    b = sky("#8cc0e0", "#c8e0e8", "#fbefc8", 520) + sun(1130, 300, 44, "#fff2b8", "#ffe090") + cloud(260, 130, 1.1) + cloud(760, 190, .8) + cloud(1400, 100, 1.0, "#fffaf0", .8)
    # steppe horizon on the right (wide fields in strips), forest in the left half
    b += hill(470, "#9ab07a", 3, 12) + hill(520, "#a8b05a", 8, 14) + hill(580, "#b8a84a", 9, 14)
    b += rect(0, 590, W, 310, "#a4a850") + "".join(path(f"M{-60 + k*230} 900 L{480 + k*140} 560 L{540 + k*140} 560 L{190 + k*230} 900 Z", "#c8b04a" if k % 2 else "#8a9a48", None, 0, op(.45)) for k in range(0, 9))
    b += ell(1300, 600, 120, 12, "#d8b458", op(.5))
    # forest mass of birch and oak, from the left, in front of the bright field
    r = R(15)
    for k in range(10):
        b += tree(r.uniform(-20, 760), 612 + r.uniform(-10, 22), r.uniform(240, 340), "#2a1e16", ("#2f5a2c", "#3a6a34", "#28502a"), k + 20)
    for k in range(8):
        b += birch(r.uniform(-10, 900), 650 + r.uniform(0, 70), r.uniform(280, 380), k + 40)
    b += rect(0, 720, W, 180, "#5a7a34") + hill(740, "#4a6a2c", 5, 10) + tufts(8, 730, 890, 90, "#3a5a24")
    b += path("M600 900 C700 820 860 780 1000 740 C1100 716 1200 700 1300 690 L1320 700 C1220 720 1120 740 1030 770 C900 820 800 880 760 900 Z", "#c8a868")
    # wildflowers sprinkled in the grass
    for _ in range(50):
        x, y = r.uniform(0, W), r.uniform(770, 890)
        b += circ(x, y, 4, r.choice(["#f4e8a0", "#f0b8c8", "#e8f0f8"]))
    # the hunter and his dog tiny on the path, going out to the steppe
    b += ell(1000, 752, 28, 6, "#00000030") + sportsman(1000, 752, .36, 1, arm=[(20, 40), (36, 20)], arm2=[(-4, 50), (6, 92)])
    b += gun(1004, 656, 1018, 724) + dog(940, 756, .38, 1)
    return b


ITEMS = [
 dict(name="s22_masha_leaves", fn=s22_masha_leaves, part="XXII", para=1, alt="At sunset on a country road by a birch grove, Masha stands with crossed arms before the pursuing Chertop-hanov, her bundle on the ground.",
      focus=[[0.5,0.82],[0.78,0.5],[0.3,0.5]], fx=None, fig=None, art_part=True),
 dict(name="s22_malek_adel_yard", fn=s22_malek_adel_yard, part="XXII", para=97, alt="In the manor yard Chertop-hanov strokes the neck of the grey stallion Malek-Adel, while the small dark-clad horse dealer Leiba looks on.",
      focus=[[0.5,0.7],[0.4,0.75],[0.55,0.55]], fx=None, fig={"caption": "Malek-Adel in the yard", "caption_ru": "Малек-Адель во дворе"}, art_part=False),
 dict(name="s22_empty_stable", fn=s22_empty_stable, part="XXII", para=144, alt="Night: Chertop-hanov in his shirt runs with a lantern to the open stable door, where the stall is empty; a boy hurries behind him.",
      focus=[[0.45,0.8],[0.58,0.58],[0.75,0.5]], fx=None, fig={"caption": "The empty stable", "caption_ru": "Пустая конюшня"}, art_part=False),
 dict(name="s22_ravine", fn=s22_ravine, part="XXII", para=258, alt="At dusk by the edge of an oak wood and a dark ravine, a grey horse waits on the road and a small figure stands apart on the slope.",
      focus=[[0.5,0.75],[0.27,0.74],[0.15,0.5]], fx=None, fig={"caption": "At the ravine", "caption_ru": "У оврага"}, art_part=False),
 dict(name="s22_deathbed", fn=s22_deathbed, part="XXII", para=283, alt="In a dim back room Chertop-hanov lies on a bare bed under a horse blanket, the whip in his hand, while the constable and the servant boy stand by.",
      focus=[[0.35,0.62],[0.75,0.78],[0.78,0.35]], fx=None, fig={"caption": "The last days", "caption_ru": "Последние дни"}, art_part=False),
 dict(name="s23_stubble_hunt", fn=s23_stubble_hunt, part="XXIII", para=1, alt="On a hot day the Sportsman and Yermolai rest by a haystack in a golden stubble field, the dog panting beside them.",
      focus=[[0.52,0.78],[0.35,0.78],[0.75,0.6]], fx=None, fig=None, art_part=True),
 dict(name="s23_lukerya", fn=s23_lukerya, part="XXIII", para=15, alt="In a dim wattle shed Lukerya lies frail and calm on a board bed beside a jar of flowers; the Sportsman bends toward her, light from the door.",
      focus=[[0.3,0.64],[0.45,0.8],[0.85,0.4]], fx=None, fig={"caption": "Lukerya in her shed", "caption_ru": "Лукерья в сарайчике"}, art_part=False),
 dict(name="s24_hut_morning", fn=s24_hut_morning, part="XXIV", para=1, alt="In the village hut the Sportsman sits up on his cot as Yermolai reports at the door that the shot is gone; an empty pouch lies on the table.",
      focus=[[0.3,0.65],[0.9,0.78],[0.72,0.55]], fx=None, fig=None, art_part=True),
 dict(name="s24_ford", fn=s24_ford, part="XXIV", para=56, alt="By moonlight a tarantass and its shaggy horse stand deep in the river at the lost ford, mist on the water and the driver silent on the box.",
      focus=[[0.5,0.78],[0.75,0.7],[0.74,0.25]], fx=None, fig={"caption": "In the river at night", "caption_ru": "Ночью посреди реки"}, art_part=False),
 dict(name="s25_forest_steppe", fn=s25_forest_steppe, part="XXV", para=1, alt="A sunlit landscape: a wood of birch and oak on the left opens onto the wide strip-fields of the steppe; a tiny hunter with a dog walks the path.",
      focus=[[0.62,0.82],[0.3,0.6],[0.8,0.5]], fx=None, fig=None, art_part=True),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_06.json", "w"), ensure_ascii=False, indent=1)
    print(len(ITEMS), "pictures")

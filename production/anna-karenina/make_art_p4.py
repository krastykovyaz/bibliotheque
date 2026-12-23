#!/usr/bin/env python3
"""Anna Karenina, Part 4: nine pictures (the Karenins as strangers, the porch, the lawyer, the zakuska table, the chalk table, the pigeons,
the engagement, Anna's sick-room, Karenin's study)."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *


# ---------------------------------------------------------------- the cast
def anna(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#8a7a9a")
    return woman(x, y, s * 1.02, flip, hair="#1c141a", style="long", wide=1.12, **k)

def karenin(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#1c1a22")
    sit = k.get("sit", False)
    tall = 1.08
    hip = -100 if sit else -140 * tall
    hy = hip - 122 * tall - 40
    b = man(0, 0, 1, 1, hair="#6a6a70", style="bald", tall=tall, wide=.85, **k)
    b += ell(-14, hy + 2, 7, 14, SKIN2) + ell(-13, hy + 2, 4, 9, "#c08a70")      # the large ear
    return g(b, x, y, s, flip)

def vronsky(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2a3446")
    return man(x, y, s, flip, hair="#1c1410", style="short", moust="#1c1410", wide=1.12, **k)

def levin(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#6a5a42")
    k.setdefault("trousers", "#3a3028")
    return man(x, y, s, flip, hair="#5a3a24", style="short", beard=("#5a3a24", 46), wide=1.15, tall=1.06, **k)

def kitty(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#d99aa8")
    return woman(x, y, s * .96, flip, hair="#a8804e", style="bun", wide=.95, **k)

def stiva(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#6a4a3a")
    return man(x, y, s, flip, hair="#3a2418", style="short", beard=("#3a2418", 16), moust="#3a2418", wide=1.28, **k)

def koznyshev(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3a3a48")
    return man(x, y, s, flip, hair="#7a6a5a", style="bald", wide=1.22, tall=1.04, **k)

def pestsov(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#4a4034")
    return man(x, y, s, flip, hair="#8a8478", style="short", beard=("#8a8478", 52), wide=1.0, **k)

def prince(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#4a4a58")
    return man(x, y, s, flip, hair="#ece8e0", style="short", beard=("#ece8e0", 26), wide=.92, tall=.97, **k)

def princess(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#5a4a6a")
    return woman(x, y, s, flip, hair="#b8b0a8", style="bun", wide=1.2, **k)


# ---------------------------------------------------------------- small things
def chair(x, y, s=1.0, col="#4a2e1c", flip=1):
    return g(rect(-40, -90, 80, 14, col, 5) + rect(-38, -76, 10, 76, col) + rect(28, -76, 10, 76, col) + rect(-42, -200, 12, 118, col, 5), x, y, s, flip)

def armchair(x, y, s=1.0, col="#7a3a3a", flip=1):
    b = rect(-78, -214, 40, 160, col, 14) + rect(-78, -112, 150, 66, col, 14) + rect(-90, -150, 36, 100, "#5a2a2c", 12) + rect(46, -150, 36, 100, "#5a2a2c", 12)
    b += rect(-72, -48, 12, 48, "#2a1a14") + rect(54, -48, 12, 48, "#2a1a14")
    return g(b, x, y, s, flip)

def bottle(x, y, h, col, w=16):
    return rect(x - w / 2, y - h, w, h, col, 4) + rect(x - w * .22, y - h - h * .26, w * .44, h * .28, col, 2) + rect(x - w / 2 + 2, y - h * .8, 3, h * .5, "#ffffff", 1, op(.35))

def bookshelf(x, y, w, h, seed, rows=5):
    r = R(seed)
    b = rect(x, y, w, h, "#2a1a14", 6)
    rh = (h - 20) / rows
    for i in range(rows):
        yy = y + 10 + i * rh
        b += rect(x + 8, yy + rh - 8, w - 16, 8, "#4a2e1c")
        xx = x + 12
        while xx < x + w - 30:
            bw = r.uniform(12, 26); bh = r.uniform(rh * .55, rh - 14)
            b += rect(xx, yy + rh - 8 - bh, bw, bh, r.choice(["#6a2a2c", "#2a4a5a", "#7a6a3a", "#3a5a3a", "#5a3a5a", "#8a5a30", "#3a3a4a"]), 2)
            xx += bw + 2
    return b

def pigeon(x, y, s=1.0, flip=1, col="#7a869a"):
    b = path("M-24 -16 L-46 -8 L-44 -20 Z", "#5a6478") + ell(0, -16, 24, 14, col) + ell(-4, -18, 15, 8, "#5a6478") + circ(20, -30, 9, col) + path("M28 -31 l9 3 l-9 3 Z", "#d09a48") + circ(23, -32, 2, INK)
    b += ell(14, -22, 8, 6, "#a8b4c8", op(.8)) + line(-2, -4, -2, 8, "#a8504a", 2) + line(6, -4, 8, 8, "#a8504a", 2)
    return g(b, x, y, s, flip)

def snowfall(seed, n, y0=0, y1=H, o=.8):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(y0, y1), r.uniform(1.4, 3.6), "#f4f8ff", op(f"{r.uniform(.35, o):.2f}")) for _ in range(n))

def chandelier(x, y, s=1.0):
    b = line(0, -400, 0, -50, "#6a4a22", 6) + ell(0, -40, 130, 18, "#b58a42") + "".join(rect(dx - 5, -78, 10, 38, "#f4efe2") + path(f"M{dx} -108 C{dx+9} -92 {dx+5} -82 {dx} -80 C{dx-5} -82 {dx-9} -92 {dx} -108 Z", "#ffd04a") for dx in (-110, -55, 0, 55, 110))
    b += "".join(circ(dx, -20 + abs(dx) * .05, 6, "#e8d49a") for dx in range(-120, 121, 24))
    return glow(x, y - 70 * s, 360 * s, "#ffc873", .6) + g(b, x, y, s)

def paper_stack(x, y, s=1.0):
    return g(rect(-50, -10, 100, 10, "#efe9dc", 1) + rect(-46, -20, 92, 10, "#e6dfd0", 1) + rect(-40, -28, 84, 8, "#f4efe2", 1) + rect(-30, -26, 20, 4, "#8a8a90"), x, y, s)

def inkstand(x, y, s=1.0):
    return g(rect(-30, -10, 60, 10, "#2a2a30", 3) + circ(-12, -22, 11, "#1c1c22") + circ(12, -22, 11, "#1c1c22") + line(30, -18, 62, -60, "#efe9dc", 3), x, y, s)


# ================================================================ 1. the Karenins at the table, strangers
def strangers():
    b = wall("#5f6e68", "#52615b", "#3a2a24", 600)
    b += window(660, 90, 280, 330, sky=("#8a98b0", "#cfd8e2"), rain=False, curtain="#5a2a34", garden=False)
    b += frame(380, 150, 150, 210, "#5a6a60") + frame(1070, 150, 150, 210, "#5a6a60")
    b += rug(800, 840, 640, "#5a2a30")
    # a lackey in the doorway behind the table
    b += man(1010, 640, .9, -1, coat="#26242c", trousers="#1c1a22", hair="#3a2a20", style="short", moust="#3a2a20", arm=[(26, 70), (50, 100)])
    # the pair: far ends of a long table
    b += karenin(320, 790, 1.18, 1, sit=True, seat="#3a2418", arm=[(40, 60), (100, 76)])
    b += anna(1280, 790, 1.18, -1, sit=True, seat="#3a2418", arm=[(30, 60), (80, 80)])
    b += table(800, 560, 1120, 210, "#f0ead8")
    b += lamp(800, 560, .9, "#c8603c") + plate(520, 572, "#b8602c", .8) + plate(1090, 572, "#b8602c", .8) + cup(660, 566, 1.0) + cup(950, 566, 1.0)
    b += bottle(870, 560, 60, "#3a5a3a", 18) + bottle(900, 560, 54, "#5a2a2c", 16) + candle(730, 562, .8)
    b += glow(800, 400, 380, "#ffc873", .25)
    return b


# ================================================================ 2. the porch: Karenin meets Vronsky
def porch():
    b = vgrad(0, 0, W, 600, "#16224a", "#3a4a78", "#c88a72")
    b += circ(1300, 120, 3, "#f6f2e0") + circ(220, 90, 2.4, "#f6f2e0") + circ(700, 60, 2, "#f6f2e0")
    # neighbouring houses, dark
    b += rect(0, 250, 520, 360, "#2a2e48") + rect(1160, 220, 460, 390, "#2e3250")
    r = R(8)
    for i in range(5):
        for j in range(3):
            b += rect(40 + i * 92, 290 + j * 100, 46, 60, "#ffc873" if r.random() < .5 else "#3a3e5a", 2)
    for i in range(4):
        for j in range(3):
            b += rect(1200 + i * 104, 270 + j * 100, 50, 64, "#ffc873" if r.random() < .4 else "#3a3e5a", 2)
    # the Karenins' house: pale facade, columns, lit windows, porch
    b += rect(520, 190, 640, 420, "#cdb894") + rect(500, 170, 680, 36, "#a89472") + path("M500 172 L840 112 L1180 172 Z", "#8a7a64")
    for i in range(3):
        b += rect(560 + i * 86, 250, 52, 110, "#ffc873", 2) + glow(586 + i * 86, 305, 90, "#ffc873", .35)
    for i in range(2):
        b += rect(1010 + i * 86, 250, 52, 110, "#ffc873", 2)
    b += rect(820, 380, 180, 230, "#6a4a30") + rect(836, 394, 148, 216, "#ffc873") + glow(910, 520, 180, "#ffc873", .5)
    b += rect(790, 360, 20, 250, "#e0d4b8") + rect(1010, 360, 20, 250, "#e0d4b8") + rect(780, 346, 260, 22, "#e0d4b8")
    # the snow, the lamp
    b += vgrad(0, 600, W, 300, "#b8c4da", "#7a88a8")
    b += ell(800, 760, 900, 90, "#c8d2e4", op(.5)) + rect(760, 600, 300, 30, "#b8aa90") + rect(740, 630, 340, 28, "#a89c84")
    b += rect(446, 330, 10, 290, "#1a1a24") + rect(430, 310, 42, 30, "#ffe9a8", 4) + glow(451, 325, 230, "#ffd88a", .55)
    # the tall narrow carriage with its grey pair (Anna's)
    carr = rect(-64, -270, 128, 190, "#1a1c28", 12) + rect(-52, -250, 104, 70, "#ffd88a", 6) + path("M-70 -270 L70 -270 L52 -300 L-52 -300 Z", "#14161f") + rect(-56, -80, 112, 12, "#2a2c3a")
    carr += line(-60, -34, 70, -34, "#2a2c3a", 8) + circ(-48, -40, 36, "none", 'stroke="#2a2c3a" stroke-width="8"') + circ(48, -40, 36, "none", 'stroke="#2a2c3a" stroke-width="8"')
    b += g(carr, 620, 720, 1.0) + ell(620, 724, 110, 12, "#00000040")
    b += horse(380, 730, .78, -1, "#a0a0a8") + horse(300, 716, .74, -1, "#8e8e96") + line(430, 600, 560, 640, "#2a2c3a", 6)
    b += ell(360, 734, 190, 12, "#00000040")
    # Karenin steps out onto the porch; Vronsky walks up the street
    b += karenin(920, 604, .86, 1, arm=[(10, 66), (24, 110)])
    b += vronsky(1180, 790, .86, -1, coat="#2a3040", arm=[(20, 60), (36, 100)]) + ell(1190, 794, 56, 8, "#00000050")
    b += g(rect(-60, -50, 120, 36, "#2a1a14", 8) + path("M-60 -50 q-20 -20 -6 -34", "none", "#2a1a14", 8) + line(-50, -14, 70, -10, "#c8c0b0", 5), 1480, 720, .8) + horse(1360, 730, .5, -1, "#4a3a30")
    b += snowfall(3, 90)
    return b


# ================================================================ 3. the lawyer's waiting room
def lawyer_room():
    b = wall("#8a6a48", "#7a5a3a", "#3a2418", 580)
    b += rect(0, 0, W, 90, "#4a2e1c") + line(0, 90, W, 90, GOLD, 4)
    # tall door to the lawyer's study, half open, light behind
    b += rect(680, 130, 250, 450, "#2a1a14", 4) + rect(696, 146, 218, 434, "#3a2418") + rect(730, 146, 184, 434, "#e8c47a") + glow(822, 380, 220, "#ffd88a", .4)
    b += window(1230, 150, 220, 290, sky=("#b8c8d8", "#e8ecee"), rain=False, curtain="#6a3a34", garden=False)
    b += rect(150, 120, 200, 40, "#d9c9a0", 4) + frame(160, 180, 180, 150, "#6a5a48")
    b += rug(800, 800, 700, "#4a2a2c")
    # waiting visitors along the walls
    ch = lambda x: chair(x, 640, .95, "#3a2418")
    for x in (170, 300, 430): b += ch(x)
    b += woman(168, 640, .8, 1, dress="#4a4a52", hair="#cfc9c0", style="scarf", sit=True) + woman(300, 640, .8, 1, dress="#c88a98", hair="#6a4a30", style="bun", sit=True) + woman(430, 640, .8, 1, dress="#7a3a3a", hair="#3a2418", style="scarf", sit=True, wide=1.2)
    for x in (1090, 1220, 1350): b += chair(x, 640, .95, "#3a2418", -1)
    b += man(1090, 640, .8, -1, coat="#3a3a40", hair="#cfc9c0", style="bald", sit=True) + circ(1062, 560, 5, GOLD)      # the German banker (ring)
    b += man(1224, 640, .8, -1, coat="#4a3a2a", hair="#3a2418", style="short", beard=("#3a2418", 56), sit=True, wide=1.1)   # the bearded merchant
    b += man(1356, 640, .8, -1, coat="#26302e", hair="#6a6a70", style="short", moust="#6a6a70", sit=True) + circ(1322, 580, 6, GOLD)  # the angry official with a cross
    # two clerks scratching with pens at their desks
    b += man(560, 630, .78, 1, coat="#3a3a4a", hair="#3a2418", style="short", sit=True, seat="#3a2418", arm=[(30, 60), (70, 84)])
    b += table(640, 600, 260, 130, "#4a3020") + paper_stack(600, 596, .7) + inkstand(690, 596, .8)
    b += man(1030, 630, .78, -1, coat="#4a3a3a", hair="#8a7a6a", style="short", sit=True, seat="#3a2418", arm=[(30, 60), (70, 84)])
    b += table(960, 600, 260, 130, "#4a3020") + paper_stack(990, 596, .7) + inkstand(930, 596, .8)
    # Karenin himself, in front, hat in hand, taking in the pens and the paper
    b += karenin(790, 880, 1.22, 1, arm=[(20, 70), (50, 104)], arm2=[(-6, 64), (14, 108)])
    b += g(rect(-26, -20, 52, 28, "#14121a", 4) + ell(0, 6, 40, 8, "#14121a"), 850, 704, 1.0)
    b += glow(800, 120, 300, "#ffc873", .25)
    return b


# ================================================================ 4. the zakuska table at Oblonsky's dinner
def zakuska():
    b = wall("#9a6a46", "#8a5a38", "#3a2418", 700)
    b += rect(0, 0, W, 60, "#5a3a22") + line(0, 60, W, 60, GOLD, 4)
    b += frame(150, 130, 200, 250, "#6a5a48") + frame(1250, 130, 200, 250, "#6a5a48")
    b += rect(1120, 150, 50, 3, "none") + rect(660, 120, 280, 500, "#3a2418", 4) + rect(676, 136, 248, 484, "#d8a850") + glow(800, 380, 260, "#ffd88a", .35)   # doorway to the lit drawing room
    for x, c in ((748, "#c88a98"), (850, "#6a8a9a")):
        b += woman(x, 620, .55, 1, dress=c, hair="#5a3a24", style="bun")
    b += chandelier(800, 150, 1.15)
    # the men behind the table
    b += karenin(280, 900, 1.2, 1, arm=[(30, 80), (60, 130)])
    b += stiva(540, 910, 1.2, 1, arm=[(34, 70), (70, 60)], arm2=[(10, 70), (40, 120)])
    b += koznyshev(780, 915, 1.18, 1, arm=[(28, 80), (60, 120)])
    b += pestsov(1030, 910, 1.15, -1, arm=[(30, 70), (64, 100)])
    b += levin(1290, 915, 1.22, -1, arm=[(26, 80), (60, 130)])
    # the table with six sorts of vodka, cheese, caviar, herring
    b += rect(60, 700, 1480, 40, "#f6f1e4", 4) + path("M60 738 L1540 738 L1560 900 L40 900 Z", "#efe9dc") + rect(60, 738, 1480, 10, "#00000025")
    b += "".join(line(x, 760, x - 8, 900, "#00000018", 5) for x in range(120, 1540, 140))
    r = R(12)
    for i, x in enumerate(range(120, 1500, 70)):
        b += bottle(x, 700, r.uniform(54, 92), r.choice(["#9ab08a", "#d0d8c8", "#8a6a2a", "#3a5a3a", "#c8d4d8", "#a84a3a"]), 18)
    b += "".join(plate(x, 716, c, .8) for x, c in ((330, "#3a2a2a"), (500, "#e0a85a"), (670, "#b8602c"), (910, "#d8b860"), (1130, "#c08a5a"), (1400, "#3a2a2a")))
    b += "".join(candle(x, 704, .7) for x in (220, 800, 1220))
    b += "".join(path(f"M{x} 704 l22 -14 l8 6 l-22 14 Z", "#d6dae0") for x in (440, 1030, 1330))     # silver cheese slices
    return b


# ================================================================ 5. Kitty and Levin at the card table
def chalk_table():
    b = wall("#2e4a3e", "#264036", "#241810", 620)
    b += window(1180, 120, 250, 330, sky=("#1c2a48", "#34466a"), rain=False, curtain="#5a2a34", garden=False)
    b += piano(1330, 640, 1.0) if False else ""
    b += lamp(210, 640, 1.25, "#c8603c") + rect(150, 560, 120, 80, "#2a1a14", 4)
    b += frame(520, 130, 230, 170, "#5a6a5a") + frame(820, 130, 230, 170, "#5a6a5a")
    b += rug(800, 840, 760, "#4a2a30")
    # the others, small and far, by the lit corner
    b += woman(470, 630, .5, 1, dress="#7a5a6a", hair="#5a3a24", style="bun") + karenin(580, 632, .5, -1)
    # the two, heads together over the table
    b += kitty(540, 900, 1.3, 1, sit=True, seat="#3a2418", tilt=-4, arm=[(30, 60), (88, 84)])
    b += levin(1080, 910, 1.3, -1, sit=True, seat="#3a2418", tilt=4, arm=[(30, 70), (80, 92)], arm2=[(-4, 60), (30, 96)])
    # green baize table, circles scribbled in chalk
    b += path("M300 720 C300 650 1300 650 1300 720 C1300 800 300 800 300 720 Z", "#2f6a44") + path("M300 720 C300 800 1300 800 1300 720 L1300 760 C1300 850 300 850 300 760 Z", "#1f4a30")
    b += path("M300 720 C300 650 1300 650 1300 720", "none", "#6a4a2a", 8)
    for i in range(8):
        b += ell(740, 722, 40 + i * 44, 10 + i * 9, "none", f'stroke="#e8eee8" stroke-width="2" opacity="{.75-i*.06:.2f}"')
    for a in range(0, 360, 36):
        t = math.radians(a)
        b += line(740, 722, 740 + math.cos(t) * 300, 722 + math.sin(t) * 64, "#e8eee8", 2, op(.35))
    b += rect(868, 696, 30, 8, "#f4f8f4", 3) + rect(1000, 728, 56, 10, "#f4f8f4", 3, 'transform="rotate(-6 1000 728)"')
    b += glow(210, 480, 420, "#ffc873", .3)
    return b


# ================================================================ 6. Moscow morning: the pigeons
def pigeons_street():
    b = vgrad(0, 0, W, 600, "#9cbcdc", "#f0d8a8", "#fbe8c0")
    b += glow(1180, 400, 520, "#fff0c0", .7) + circ(1180, 410, 54, "#fff8e0")
    # roofs of the old town, church with domes
    r = R(5)
    xs = 0
    while xs < W:
        w_ = r.uniform(120, 200); hh = r.uniform(110, 210)
        col = r.choice(["#e8c8a0", "#f0dcc0", "#c8a890", "#e0b8a0", "#ecd8b0"])
        b += rect(xs, 560 - hh, w_, hh + 60, col) + path(f"M{xs-6} {560-hh} L{xs+w_/2:.0f} {560-hh-30} L{xs+w_+6:.0f} {560-hh} Z", "#f4f6fa")
        for k in range(int(w_ // 52)):
            b += rect(xs + 16 + k * 50, 560 - hh + 30, 24, 36, "#6a7a98", 2)
        xs += w_ + 4
    b += rect(560, 230, 90, 340, "#f4eee0") + path("M552 232 L605 170 L658 232 Z", "#4a7aa0") + circ(605, 150, 24, "#e0b84a") + line(605, 126, 605, 96, "#e0b84a", 4)
    b += rect(700, 330, 70, 240, "#f4eee0") + path("M694 332 L735 288 L776 332 Z", "#4a7aa0") + circ(735, 280, 12, "#e0b84a")
    # smoke
    for x in (200, 470, 900, 1120):
        b += "".join(ell(x + i * 5, 330 - i * 40, 22 + i * 7, 16 + i * 4, "#fdf6e6", op(f"{.55-i*.1:.2f}")) for i in range(4))
    # the snowy street
    b += vgrad(0, 560, W, 340, "#f4f0e8", "#c8d4e6")
    b += path("M0 700 C500 650 1100 670 1600 640 L1600 720 C1100 730 500 720 0 770 Z", "#d8cdb8", None, 0, op(.6))
    for i in range(14):
        b += ell(120 + i * 110, 640 + (i % 3) * 8, 40, 5, "#ffffff", op(.6))
    b += "".join(circ(r.uniform(0, W), r.uniform(580, 900), r.uniform(1.2, 2.6), "#fffdf0", op(f"{r.uniform(.4, 1):.2f}")) for _ in range(70))
    # the pigeons, bluish, flying down from a roof onto the pavement
    b += "".join(pigeon(x, y, s, fl) for x, y, s, fl in ((820, 700, 1.3, 1), (900, 730, 1.4, -1), (980, 700, 1.2, 1), (1060, 750, 1.45, -1), (870, 780, 1.5, 1), (700, 760, 1.3, -1), (1130, 705, 1.1, 1)))
    b += "".join(path(f"M{x} {y} q18 -26 40 -4 q18 -26 40 4", "#8a96aa") for x, y in ((520, 470), (600, 520), (680, 440), (1230, 520)))      # flying
    b += "".join(ell(x + 30, y - 12, 44, 14, "#8a96aa", op(.8)) for x, y in ((520, 470), (1230, 520)))
    b += ell(900, 810, 30, 18, "#d8a458") + path("M876 806 q24 -20 48 0", "none", "#a8702e", 4) + ell(900, 800, 22, 10, "#e8bc72")   # the loaf
    # schoolchildren in the distance, a cab, and Levin walking in a trance
    b += child(1360, 700, 1.1, -1, "#6a4a7a") + child(1410, 706, 1.0, -1, "#3a5a7a") + child(1460, 700, 1.1, -1, "#8a4a3a")
    b += g(rect(-62, -62, 124, 30, "#2a1a14", 8) + line(-60, -28, 70, -24, "#c8c0b0", 5) + rect(-76, -90, 18, 30, "#2a1a14", 3), 1190, 640, .55) + horse(1060, 646, .42, -1, "#6a4830")
    b += levin(300, 880, 1.25, 1, coat="#6a5a50", arm=[(16, 70), (36, 118)])
    b += path("M60 890 L560 890 L520 900 L100 900 Z", "#8a98b8", None, 0, op(.35)) + path("M330 880 L760 920 L420 940 Z", "#8a98b8", None, 0, op(.18))
    return b


# ================================================================ 7. the engagement: the prince and princess bless them
def engagement():
    b = wall("#b88a68", "#a87a58", "#4a3020", 620)
    b += window(100, 110, 280, 380, sky=("#bcd0e0", "#f4ecd8"), rain=False, curtain="#a8504a", garden=False)
    b += glow(240, 300, 380, "#fff0c8", .45)
    b += frame(1100, 110, 190, 240, "#6a5a48") + frame(1320, 140, 150, 190, "#5a6a5a")
    b += rug(840, 830, 760, "#7a3a38")
    b += table(1460, 560, 160, 100, "#e8e0cc") + ell(1460, 490, 36, 10, "#7a8aa0") + path("M1430 490 Q1440 410 1460 400 Q1480 410 1490 490 Z", "#7a8aa0")
    b += "".join(circ(1444 + i * 14, 392 - (i % 2) * 14, 14, c) for i, c in enumerate(("#e07a92", "#f4efe2", "#e07a92", "#d94a6a")))
    # the old couple, seated in armchairs
    b += armchair(470, 780, 1.4, "#7a3a3a")
    b += princess(480, 780, 1.35, 1, sit=True, arm=[(30, 60), (88, 78)])
    b += armchair(790, 780, 1.4, "#3a4a5a")
    b += prince(800, 780, 1.35, 1, sit=True, arm=[(30, 58), (92, 74)])
    # Kitty stands by her father's chair, holding his hand; Levin beside, bowing his head
    b += kitty(1000, 850, 1.3, -1, dress="#d99aa8", arm=[(-14, 70), (-84, 118)])
    b += levin(1250, 870, 1.28, -1, coat="#4a4a58", tilt=-4, arm=[(12, 60), (22, 108)])
    b += glow(1020, 400, 360, "#ffd8c0", .25)
    return b


# ================================================================ 8. Anna's sick-room: candle, doctors' chairs, Vronsky weeping beyond
def sickroom():
    b = wall("#2c4448", "#243a3e", "#2a1c1c", 640)
    # the open doorway to her study: lit, Vronsky at the desk, his face in his hands
    b += rect(560, 150, 230, 430, "#14100e", 4) + rect(574, 164, 202, 416, "#e0b868") + glow(675, 400, 260, "#ffd88a", .5)
    b += rect(574, 480, 202, 100, "#6a4a30") + rect(574, 164, 202, 316, "#c8a05a")
    b += table(690, 500, 150, 80, "#6a4a30")
    b += vronsky(700, 560, .52, 1, sit=True, seat="#3a2418", arm=[(30, 50), (60, 20)], arm2=[(10, 56), (36, 22)], tilt=14)
    b += rect(560, 150, 14, 440, "#14100e") + rect(776, 150, 14, 440, "#14100e")
    # the big bed, right
    b += rect(1180, 190, 330, 460, "#4a2e1c", 14) + rect(1196, 206, 298, 150, "#6a4228", 10)
    b += rect(900, 560, 610, 60, "#5a3a24", 8) + rect(900, 600, 40, 120, "#4a2e1c") + rect(1470, 600, 40, 120, "#4a2e1c")
    b += path("M910 560 C960 530 1360 530 1500 520 L1500 590 L910 590 Z", "#f1ede2") + path("M910 560 C960 548 1200 546 1330 556 L1330 592 L910 592 Z", "#a8b4cc", None, 0, op(.75))
    b += ell(1410, 524, 100, 36, "#f6f2ea") + circ(1396, 512, 42, "#e8a890") + path("M1360 500 C1350 460 1440 450 1460 498 C1480 540 1446 560 1440 540 C1432 520 1380 526 1360 500 Z", "#1c141a")
    b += path("M1374 514 q12 6 22 0 M1408 512 q10 6 20 0", "none", "#5a3a34", 3) + path("M1384 540 q14 6 28 0", "none", "#b8605a", 3)
    b += "".join(circ(1450 + (i % 3) * 14, 508 + i * 11, 15, "#1c141a") for i in range(4))
    # Karenin by the bed, holding her hand
    b += chair(900, 800, 1.35, "#3a2418")
    b += karenin(900, 800, 1.18, 1, sit=True, arm=[(40, 66), (130, 96)])
    # doctors' empty chairs with a coat and top hat
    b += chair(210, 800, 1.35, "#3a2418") + chair(400, 800, 1.35, "#3a2418", -1)
    b += path("M170 640 C150 700 156 760 180 790 L250 780 C240 720 244 680 236 640 Z", "#1c1a22") + g(rect(-24, -34, 48, 34, "#14121a", 4) + ell(0, 0, 40, 8, "#14121a"), 318, 540, 1.0)
    b += rug(560, 860, 520, "#4a2a30")
    # the bedside table with the candle, a glass, a bowl of ice
    b += table(1090, 690, 150, 120, "#6a4a30") + candle(1080, 690, 1.5) + ell(1130, 690, 26, 8, "#bcd0dc") + g(path("M-14 -22 L14 -22 L10 0 L-10 0 Z", "#cfdce8", None, 0, op(.8)) + ell(0, -22, 14, 4, "#e8f0f6"), 1030, 690, 1.0)
    b += glow(1080, 560, 380, "#ffc873", .35)
    return b


# ================================================================ 9. Karenin's study: Oblonsky comes to talk
def study():
    b = wall("#8a98a6", "#7a8896", "#3a2c24", 640)
    b += rect(0, 0, W, 70, "#3a3a46") + line(0, 70, W, 70, "#a8a0b0", 4)
    b += window(300, 120, 300, 400, sky=("#c0ccda", "#f0f2f4"), rain=False, curtain="#3a4a5a", garden=False)
    b += glow(450, 320, 360, "#f4f8ff", .5)
    b += bookshelf(1160, 110, 380, 540, 4, 5)
    b += rug(760, 840, 700, "#3a4a5a")
    b += table(220, 600, 360, 200, "#3a2a22") + paper_stack(160, 596, 1.0) + inkstand(260, 596, 1.1) + lamp(330, 600, .5, "#2a6a4a", False)
    b += g(circ(0, -40, 40, "#4a6a8a") + line(-40, -40, 40, -40, "#c8b070", 3) + rect(-6, 0, 12, 40, "#3a2a22") + ell(0, 44, 24, 6, "#3a2a22"), 860, 600, 1.0)    # a globe
    b += rect(30, 80, 6, 0, "none")
    b += stiva(650, 880, 1.2, 1, arm=[(34, 70), (78, 62)], arm2=[(8, 60), (24, 110)])
    b += g(rect(-12, -6, 24, 12, "#c8c0b0", 2), 740, 640, 1.0)
    b += karenin(1000, 880, 1.2, -1, arm=[(-22, 70), (-40, 112)], arm2=[(-20, 66), (-36, 108)])
    return b


ITEMS = [
 dict(name="p4_strangers", fn=strangers, part="4.I", para=1, alt="A long dining table under one lamp; a tall stooped man in black sits at one end and a dark-haired woman in a grey-lilac dress at the other, silent, a footman behind.",
      fig=None, art_part=True),
 dict(name="p4_porch", fn=porch, part="4.II", para=4, alt="Winter dusk in Petersburg: a tall narrow carriage with greys waits at the lit porch; Karenin steps out as Vronsky walks up through the falling snow.",
      fig={"caption": "At the Karenins' porch", "caption_ru": "У крыльца Карениных"}, art_part=False),
 dict(name="p4_lawyer", fn=lawyer_room, part="4.V", para=1, alt="The lawyer's crowded waiting room: ladies and gentlemen on chairs, two clerks scratching with pens, and Karenin in black standing with his hat in hand.",
      fig={"caption": "The lawyer's waiting room", "caption_ru": "Приемная адвоката"}, art_part=False),
 dict(name="p4_zakuska", fn=zakuska, part="4.IX", para=26, alt="Under a chandelier, men in frock coats stand behind a table of vodkas, cheeses, caviar and herring: Oblonsky, Koznyshev, Pestsov, Levin, Karenin.",
      fig={"caption": "The zakuska table", "caption_ru": "Стол с закуской"}, art_part=False),
 dict(name="p4_chalk", fn=chalk_table, part="4.XIII", para=10, alt="At a green card table by a lamp, a young woman and a bearded man bend toward each other over chalk circles and scribbles on the cloth.",
      fig={"caption": "Chalk on the green cloth", "caption_ru": "Мел на зеленом сукне"}, art_part=False),
 dict(name="p4_pigeons", fn=pigeons_street, part="4.XV", para=3, alt="A frosty Moscow morning: a big man in a grey coat walks dazed past blue-grey pigeons and a fallen loaf, schoolchildren far off, golden sun over the roofs.",
      fig={"caption": "Moscow morning, the pigeons", "caption_ru": "Московское утро, голуби"}, art_part=False),
 dict(name="p4_blessing", fn=engagement, part="4.XVI", para=1, alt="In the Shcherbatskys' drawing room the old prince and princess sit in armchairs while Kitty holds her father's hand and Levin stands with bowed head.",
      fig={"caption": "The parents' blessing", "caption_ru": "Родительское благословение"}, art_part=False),
 dict(name="p4_sickroom", fn=sickroom, part="4.XVII", para=26, alt="Night in Anna's sick-room: a candle, a glass and a bowl of ice by the big bed; Karenin sits by her, empty doctors' chairs, Vronsky small in the lit study beyond.",
      fig={"caption": "Anna's sick-room", "caption_ru": "У постели Анны"}, art_part=False),
 dict(name="p4_study", fn=study, part="4.XXII", para=1, alt="Karenin's study in pale winter light: bookshelves, a desk with papers, a globe; Karenin paces with hands behind his back as Oblonsky comes in.",
      fig={"caption": "Oblonsky in Karenin's study", "caption_ru": "Облонский в кабинете Каренина"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({"name": it["name"], "part": it["part"], "para": it["para"], "alt": it["alt"], "fig": it["fig"], "art_part": it["art_part"]})
    json.dump(meta, open("art_meta_p4.json", "w"), ensure_ascii=False, indent=1)
    print(len(ITEMS), "pictures")

#!/usr/bin/env python3
"""Episode 03 of The Life of Arseniev (1.XVI-1.XXI): the poor open field, the village church, the illness, Svyatki, Nadya's death, the saints' lives,
spring, the drive to the gymnasium exam, the exam, the hunt with Dzhalma, the colt at the harrow, the lying in the wood. Run: python3 make_art_e03.py"""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

# ------------------------------------------------------------------ local helpers
def sky_day(top="#6fa4d0", mid="#a9cde4", low="#f2e6c4", h=620):
    return vgrad(0, 0, W, h, top, mid, low)

def cloud(x, y, s=1.0, col="#ffffff", o=.92, seed=1):
    r = R(seed)
    return "".join(ell(x + r.uniform(-90, 90) * s, y + r.uniform(-18, 14) * s, r.uniform(50, 100) * s, r.uniform(22, 40) * s, col, op(o)) for _ in range(9))

def rooks(seed, n, x0, x1, y0, y1, col="#16121a", s=1.0):
    r = R(seed); out = ""
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        out += path(f"M{x-14*s:.0f} {y:.0f} q{7*s:.0f} {-9*s:.0f} {14*s:.0f} {2*s:.0f} q{7*s:.0f} {-11*s:.0f} {14*s:.0f} {-2*s:.0f}", "none", col, 3)
    return out

def haystack(x, y, s=1.0, col="#c9a24e"):
    return g(path("M-70 0 C-72 -50 -40 -100 0 -112 C40 -100 72 -50 70 0 Z", col) + path("M-40 -30 q40 -14 80 0 M-52 -60 q52 -18 100 0", "none", "#9a7a34", 3), x, y, s)

def stubble(y0, y1, col="#cdb060", seed=4, n=700):
    r = R(seed); out = rect(0, y0, W, y1 - y0, col)
    for _ in range(n):
        x, y = r.uniform(0, W), r.uniform(y0, y1)
        k = (y - y0) / (y1 - y0)
        out += line(x, y, x + r.uniform(-4, 4), y - 4 - 14 * k, r.choice(["#e4cc80", "#a88a40", "#d8bc68"]), 2, op(.7))
    return out

def dog(x, y, s=1.0, flip=1, col="#7a3a22"):
    """Setter Dzhalma, a chestnut gun-dog, standing, nose forward."""
    b = ""
    for a in (-46, -30, 30, 46):
        b += line(a, -34, a + (3 if a > 0 else -3), 0, col, 9)
    b += ell(0, -50, 60, 26, col) + path("M50 -62 L82 -86 C98 -90 112 -78 112 -70 C100 -62 82 -56 62 -42 Z", col)
    b += path("M62 -82 C54 -62 58 -46 70 -44 L72 -70 Z", "#4a2214") + circ(96, -78, 3, INK) + circ(113, -72, 4, INK)
    b += path("M-58 -56 C-84 -70 -92 -86 -100 -100", "none", col, 9) + path("M-92 -84 q-8 -10 -18 -12", "none", "#c8884a", 5)
    return g(b, x, y, s, flip)

def wheel(x, y, r, col="#3a2a1c"):
    b = circ(x, y, r, "none", f'stroke="{col}" stroke-width="9"')
    for i in range(8):
        a = i * math.pi / 4
        b += line(x, y, x + r * math.cos(a), y + r * math.sin(a), col, 4)
    return b + circ(x, y, 10, col)

def tarantass(x, y, s=1.0, flip=1):
    b = wheel(-110, -64, 62) + wheel(120, -70, 70)
    b += path("M-170 -122 L190 -126 L170 -96 L-150 -90 Z", "#2c2a22") + path("M-160 -170 L-110 -170 L-96 -126 L-160 -126 Z", "#4a3a2c") + rect(-150, -190, 260, 28, "#3a2a1c", 8)
    b += path("M-10 -126 Q30 -150 90 -128 L90 -90 L-10 -90 Z", "#6a4a2c") + line(190, -126, 330, -100, "#5a3a22", 10)
    return g(b, x, y, s, flip)

def pillar_porch(x, y, s=1.0):
    b = rect(-170, -20, 340, 20, "#a89c84") + rect(-150, -40, 300, 20, "#bdb198") + rect(-130, -64, 260, 24, "#cfc4aa")
    b += rect(-120, -330, 24, 270, "#e8dfc8") + rect(96, -330, 24, 270, "#e8dfc8") + rect(-150, -350, 300, 26, "#d8cdb2") + path("M-166 -348 L0 -420 L166 -348 Z", "#c9bea0")
    b += rect(-80, -300, 160, 240, "#4a3024") + rect(-62, -282, 124, 100, "#5a3c2c")
    return g(b, x, y, s)

def shrine_corner(x, y, s=1.0):
    """Icon corner: a shelf of dark icons with a small red lamp; (x, y) = shelf bottom centre."""
    b = rect(-150, -30, 300, 20, "#3a2414", 4)
    for i, ix in enumerate((-90, 0, 90)):
        h = 150 if i == 1 else 120
        b += rect(ix - 42, -30 - h, 84, h, "#b88a3a", 6) + rect(ix - 34, -22 - h, 68, h - 16, "#5a3a22") + circ(ix, -40 - h * .62, 16, "#d8b090") + path(f"M{ix-30} {-34} C{ix-26} {-80} {ix+26} {-80} {ix+30} {-34} Z", "#2a3a6a")
    b += line(0, -200, 0, -260, "#8a6a30", 3) + path("M-16 -260 L16 -260 L10 -230 L-10 -230 Z", "#b0262e") + circ(0, -244, 6, "#ffd070")
    return glow(x, y - 230 * s, 240 * s, "#ff6a40", .5) + g(b, x, y, s)

def snow_rect(x, y, w, h):
    return rect(x, y, w, h, "#dfe6ee")

def birch(x, base, h, seed=1, leaf=("#c9c05a", "#a9b04a", "#d8cc6a")):
    r = R(seed)
    b = path(f"M{x-9} {base} L{x-5} {base-h*.8:.0f} L{x+5} {base-h*.8:.0f} L{x+9} {base} Z", "#ece6d8")
    for _ in range(6):
        yy = base - r.uniform(.1, .7) * h
        b += rect(x - 8, yy, r.uniform(8, 16), 6, "#2a2420")
    for _ in range(18):
        b += ell(x + r.uniform(-.2, .2) * h, base - h * .82 + r.uniform(-.2, .12) * h, r.uniform(.06, .12) * h, r.uniform(.04, .08) * h, r.choice(leaf), op(.9))
    return b

# ------------------------------------------------------------------ pictures
def field_estate():
    b = sky_day("#7fb0d8", "#bdd8e4", "#f4e8c8")
    b += cloud(300, 150, 1.4, seed=2) + cloud(1150, 110, 1.8, seed=3) + cloud(820, 250, 1.0, o=.7, seed=5)
    b += hill(560, "#b9b884", 4, 18) + hill(610, "#c8b86a", 5, 22) + hill(680, "#b7a252", 6, 16)
    b += rooks(2, 9, 200, 1300, 90, 250, "#241c22", 1.2)
    # the lone estate on the horizon
    b += tree(1090, 600, 120, seed=11) + tree(1160, 604, 150, seed=12) + tree(1030, 606, 100, seed=13)
    b += house(1110, 620, .34, "#d4c8aa", "#7a4a3a") + haystack(960, 640, .5) + haystack(1280, 636, .45)
    b += stubble(690, 900, "#c9ab58", 7, 500)
    # the road and the tiny boy
    b += path("M640 900 C700 800 760 740 880 700 L910 700 C820 760 790 820 860 900 Z", "#9a7a46")
    b += tufts(3, 720, 890, 40, "#a88a3c")
    b += alexei_child(520, 830, .85)
    b += peasant(1320, 770, .62, -1) + haystack(260, 760, 1.0)
    return b

def church_gold():
    b = rect(0, 0, W, H, "#241812")
    # dome with grey-bearded Sabaoth: a round of dim blue, a pale face, a long beard
    b += ell(800, 110, 560, 330, "#2e3a58") + ell(800, 110, 430, 250, "#3a4a70") + ell(800, 150, 80, 76, "#d8c8a8") + path("M740 190 C760 300 840 300 860 190 Z", "#e6e0d2") + path("M690 150 C640 220 650 260 700 290 M910 150 C960 220 950 260 900 290", "none", "#e6e0d2", 18)
    b += ell(560, 130, 120, 40, "#7a5a98", op(.6)) + ell(1050, 170, 140, 36, "#7a5a98", op(.6))
    # iconostasis
    b += rect(300, 250, 1000, 650, "#a8782a") + rect(316, 266, 968, 634, "#7a4a1c")
    for row, (y0, hh, n) in enumerate(((282, 120, 8), (420, 190, 6), (630, 190, 6))):
        for i in range(n):
            wdt = 968 / n - 14
            x0 = 322 + i * (968 / n)
            b += rect(x0, y0, wdt, hh, "#c8962e", 5) + rect(x0 + 8, y0 + 8, wdt - 16, hh - 16, ["#4a3a52", "#3a4a5a", "#5a3a30"][(i + row) % 3], 3)
            b += circ(x0 + wdt / 2, y0 + hh * .34, min(18, wdt * .13), "#e0bc98") + path(f"M{x0+14} {y0+hh-10} C{x0+22} {y0+hh*.55} {x0+wdt-22} {y0+hh*.55} {x0+wdt-14} {y0+hh-10} Z", ["#8a2a30", "#2a4a7a", "#d8c8a0"][(i + 2 * row) % 3])
    b += rect(740, 540, 120, 360, "#2a1810") + rect(752, 552, 96, 340, "#3a2418")  # royal doors
    # candles
    r = R(6)
    for i in range(46):
        cx = r.uniform(380, 1220); cy = r.uniform(780, 870) if i % 2 else r.uniform(700, 780)
        b += glow(cx, cy - 20, 60, "#ffcc66", .5) + rect(cx - 3, cy - 16, 6, 30, "#f4e8c8") + path(f"M{cx} {cy-40} C{cx+7} {cy-28} {cx+4} {cy-20} {cx} {cy-18} C{cx-5} {cy-20} {cx-6} {cy-30} {cx} {cy-40} Z", "#ffd04a")
    b += glow(800, 520, 700, "#ffb050", .35)
    # priest censing, the sexton, the congregation and the boy from behind
    b += priest(1000, 900, 1.25, -1, arm=[(-40, 70), (-70, 100)]) + circ(950, 790, 10, "#c8a050") + line(950, 730, 950, 780, "#c8a050", 3)
    b += baba(230, 900, 1.35) + baba(400, 900, 1.25, 1) + peasant(1230, 900, 1.3, -1) + baba(1400, 900, 1.3, -1)
    b += alexei_child(640, 900, 1.0, 1)
    return b

def illness():
    b = wall("#6a5a4a", "#5a4a3c", "#3a251c", 660)
    b += window(1080, 130, 320, 380, sky=("#40485a", "#7a6a70"), rain=False, seed=9, curtain="#5a3a3a")
    b += shrine_corner(420, 420, .9)
    # the bed with the sick boy under a quilt, pale
    b += g(rect(-190, -130, 380, 36, "#4a2e1c", 6) + rect(-200, -220, 16, 220, "#4a2e1c") + rect(184, -170, 16, 170, "#4a2e1c") + rect(-180, -170, 360, 80, "#e6dfcf", 14)
           + ell(-110, -178, 62, 26, "#f4efe2") + path("M-20 -160 C20 -194 150 -190 176 -160 L176 -96 L-20 -96 Z", "#6a4a7a"), 700, 790, 1.5)
    b += circ(520, 570, 40, "#e8c0a2") + path("M482 556 C486 520 540 520 556 556 C540 546 506 546 482 556 Z", "#7a5a3a") + circ(534, 568, 3, INK)
    b += nurse(1000, 870, 1.5, -1, sit=True, seat="#4a2e1c", dress="#5a4a52")
    b += table(1330, 700, 220, 200, "#c8b890") + cup(1300, 705) + cup(1360, 705, .8)
    b += lamp(1330, 703, .9, "#c8603c") + rug(700, 860, 540, "#4a2a2c")
    b += glow(700, 600, 380, "#ffb870", .22)
    return b

def svyatki():
    b = wall("#8a5a3a", "#6a3a2a", "#4a2a1c", 640)
    b += window(110, 150, 260, 340, sky=("#243050", "#3a4a70"), rain=False, seed=12, curtain="#7a2a34")
    b += rect(125, 160, 230, 320, "#e8eef6", 0, op(.15)) + frame(1330, 130, 150, 200, "#4a4a58")
    # long table with the "sea of drink"
    b += table(800, 560, 840, 230, "#efe6d2")
    r = R(8)
    for i in range(7):
        x = 480 + i * 100
        b += g(rect(-12, -86, 24, 86, ["#2a5a3a", "#5a2a2a", "#2a3a5a"][i % 3], 5) + rect(-5, -118, 10, 34, ["#2a5a3a", "#5a2a2a", "#2a3a5a"][i % 3]), x, 566 + (i % 2) * 10, 1)
    b += samovar(800, 560, 1.15) + plate(580, 556, "#b8602c", .9) + plate(1040, 560, "#b8602c", .9) + plate(900, 570, "#a8883c", .8)
    b += cup(700, 560) + cup(930, 556) + cup(1100, 566, .9)
    # guests: father with a glass, mother happy, Georgy (student), neighbours
    b += father(1180, 880, 1.7, -1, arm=[(26, 50), (60, 20)]) + circ(1240, 640, 10, "#d8e4ec")
    b += gentleman(440, 880, 1.6, 1, coat="#4a3a54") + lady(300, 880, 1.6, 1, dress="#5a6a8a")
    b += georgy(1380, 880, 1.65, -1) + mother(640, 880, 1.65, 1, dress="#9a6a7a", arm=[(20, 50), (50, 70)])
    b += lamp(1010, 556, .8, "#c8603c") + glow(800, 520, 700, "#ffb050", .3)
    return b

def kneeling():
    b = rect(0, 0, W, H, "#2a1c18") + rect(0, 0, W, 600, "#3a2a22")
    b += shrine_corner(800, 380, 1.5)
    b += vgrad(0, 600, W, 300, "#4a2e22", "#1a0e0c")
    b += table(540, 640, 520, 190, "#6a5a48")
    # booklets of saints' lives, thin, spread on the table
    for i, (bx, by, c) in enumerate(((380, 640, "#c8b890"), (470, 646, "#b8a880"), (560, 640, "#d4c4a0"), (660, 648, "#a89870"))):
        b += path(f"M{bx} {by} l56 -6 l8 44 l-56 6 Z", c) + line(bx + 4, by + 8, bx + 56, by + 2, "#6a5a3a", 2)
    b += candle(720, 640, 1.0)
    # the boy at his prayer, a stooped figure, in a red shirt, kneeling on the boards; he seen from the side
    b += g(child(0, 0, 1.0, 1, "#b84a42", "#7a5a3a", arm=[(34, 40), (50, 20)]), 930, 860, 1.7)
    b += nurse(1300, 880, 1.25, -1) + glow(800, 360, 600, "#ff7a50", .22)
    return b

def spring_frames():
    b = sky_day("#8fc0e0", "#c8e0e8", "#f4ecd0", 600)
    # the wall of the house with a window: a man (peasant) pulling out the winter frame, the boy below, sunshine
    b += rect(0, 0, W, H, "#d9cdb0") + "".join(rect(0, y, W, 4, "#c4b898") for y in range(0, 900, 60))
    b += rect(780, 100, 560, 640, "#cabd9c") + rect(804, 124, 512, 592, "#2a3a48")
    b += vgrad(820, 140, 480, 560, "#9ccce8", "#e8f0e0") + circ(1120, 300, 60, "#fff4c0") + glow(1120, 300, 300, "#fff0b0", .6)
    b += tree(1000, 700, 360, seed=21, leaf=("#a4c44a", "#c4d466", "#88aa3c")) + tree(1250, 700, 300, seed=22, leaf=("#a4c44a", "#c4d466", "#88aa3c"))
    # the lifted-out winter frame, glinting, and the flies on it
    b += g(rect(0, 0, 330, 440, "#8fb8cc", 0, op(.55)) + rect(-10, -10, 350, 14, "#e8e0cc") + rect(-10, 436, 350, 14, "#e8e0cc") + rect(-10, -10, 14, 460, "#e8e0cc") + rect(326, -10, 14, 460, "#e8e0cc") + line(165, 0, 165, 440, "#e8e0cc", 10) + line(0, 200, 330, 200, "#e8e0cc", 10)
           + path("M30 20 L120 60", "none", "#ffffff", 10, op(.8)), 200, 220, 1.0)
    for fx, fy in ((300, 330), (230, 300), (360, 260), (270, 400)):
        b += circ(fx, fy, 4, "#201a1c") + ell(fx - 5, fy - 4, 6, 3, "#ffffff", op(.6))
    b += peasant(560, 900, 1.45, 1, arm=[(30, -40), (60, -120)])
    b += alexei_child(980, 900, 1.2, -1) + olga(1100, 900, 1.1, -1)
    b += "".join(rect(60 + i * 90, 760 + (i % 3) * 22, 60, 12, "#b8a070") for i in range(6)) + g(path("M0 0 q40 -30 90 -4 q-10 30 -40 24 Z", "#e8e0d0"), 380, 850, 1.2)
    return b

def departure():
    b = sky_day("#8fb8d8", "#cfe0e0", "#f2e8c8", 560)
    b += hill(560, "#7a9a58", 2, 16) + rect(0, 560, W, 340, "#6a8a48") + tufts(5, 600, 880, 60, "#5a7a3a")
    b += tree(120, 640, 500, seed=31) + tree(1500, 650, 540, seed=32) + tree(1380, 640, 420, seed=33)
    b += pillar_porch(400, 700, 1.1) + path("M0 900 C400 760 800 740 1300 760 L1600 790 L1600 900 Z", "#b8a070")
    # the family on the porch, faces changed; Olya weeping
    b += mother(330, 700, 1.25, 1, arm=[(10, 50), (40, 20)]) + nurse(230, 700, 1.15, 1) + baskakov(460, 700, 1.3, 1) + olga(540, 700, 1.1, 1) + georgy(400, 700, 1.3, 1)
    b += father(760, 810, 1.45, 1) + alexei_boy(880, 820, 1.45, 1)
    b += tarantass(1090, 850, 1.1) + horse(1500, 800, .8, -1, "#5a3a24") + horse(1380, 850, .85, -1, "#3a2a22")
    return b

def exam():
    b = rect(0, 0, W, H, "#b8b6a4") + rect(0, 0, W, 560, "#c8c4b0")
    for i in range(3):
        x = 120 + i * 540
        b += rect(x, 90, 300, 360, "#3a3a3a") + vgrad(x + 14, 104, 272, 332, "#a8c4dc", "#e8eee0") + line(x + 150, 104, x + 150, 436, "#3a3a3a", 8) + line(x + 14, 270, x + 286, 270, "#3a3a3a", 8)
        b += path(f"M{x+14} 104 L{x+286} 104 L{x+120} 436 L{x+14} 436 Z", "#ffffff", None, 0, op(.18))
    b += rect(0, 560, W, 340, "#8a6a44") + "".join(line(200 + i * 160, 560, -400 + i * 480, 900, "#6a4a2c", 3, op(.5)) for i in range(0, 8))
    b += gentleman(560, 590, 1.4, 1, coat="#2c4a48") + gentleman(1030, 590, 1.4, -1, coat="#2c3a4a")
    b += rect(1390, 250, 170, 380, "#4a3a2c") + rect(1404, 264, 142, 360, "#5a4a3a") + father(1450, 880, 1.7, -1)
    b += rect(260, 530, 1080, 40, "#3a5a40") + rect(270, 570, 1060, 300, "#2e4a34") + rect(270, 570, 1060, 12, "#00000040")
    b += g(rect(-4, -40, 8, 40, "#202020") + path("M-22 0 C-24 -14 -10 -20 0 -20 C10 -20 24 -14 22 0 Z", "#303030"), 760, 530, 1) + rect(1040, 520, 130, 16, "#e8e0cc")
    b += alexei_boy(800, 880, 1.7, 1)
    return b

def hunt():
    b = sky_day("#78a8cc", "#c4dce0", "#f6ecc8", 560)
    b += cloud(1250, 140, 1.5, seed=7) + hill(520, "#b6a860", 9, 20) + hill(560, "#cdb862", 3, 14)
    b += stubble(580, 900, "#d0b462", 11, 900)
    # the pond, long and dull, to the right, with rooks gathered on the scraped slope
    b += ell(1280, 640, 280, 34, "#9ab4be") + ell(1270, 636, 230, 20, "#c8dadc", op(.7))
    b += rooks(8, 12, 1000, 1500, 560, 620, "#141016", .8)
    # the strip of rye field margin, a path
    b += path("M300 900 C400 780 540 700 760 660 L800 660 C620 720 500 800 470 900 Z", "#a8884a")
    b += dog(980, 700, .9, 1)
    b += father(700, 760, 1.2, 1, coat="#d0b48a", arm=[(26, 60), (70, 52)]) + line(736, 625, 810, 662, "#2a2420", 7)
    b += alexei_boy(500, 800, 1.2, 1, coat="#3a4048") + path("M492 598 L548 590 L544 610 L498 612 Z", "#2a3a5a")
    b += tufts(14, 760, 890, 40, "#a88a3c")
    return b

def colt_harrow():
    b = sky_day("#88b0cc", "#cce0e0", "#f4ead0", 400)
    b += hill(380, "#8aa070", 5, 14) + hill(410, "#5a6a40", 6, 12)
    # the Zakaz wood on the horizon
    b += "".join(tree(60 + i * 140, 420, r_, seed=40 + i, leaf=("#6a7a3a", "#7a8a44", "#4e6030")) for i, r_ in enumerate((90, 120, 100, 130, 110, 90, 120, 100, 110, 120, 90, 110)))
    b += vgrad(0, 420, W, 480, "#3a2a22", "#241812")
    r = R(5)
    for _ in range(80):
        x, y = r.uniform(-100, W), r.uniform(450, 900); k = (y - 450) / 450
        b += path(f"M{x:.0f} {y:.0f} q{40 + 80 * k:.0f} {-5 - 8 * k:.0f} {100 + 200 * k:.0f} 0", "none", "#4a3a2e", 3 + 3 * k, op(.6))
    # the bay colt dragging a harrow; a peasant behind it, the dust
    b += horse(560, 700, .82, 1, "#6a3220")
    b += g("".join(line(-60 + i * 60, 0, -50 + i * 60, 30, "#9a8a70", 4) for i in range(7)) + rect(-70, -8, 400, 12, "#5a4a32", 3) + rect(-70, -8, 12, 40, "#5a4a32") + rect(250, -8, 12, 40, "#5a4a32"), 400, 706, 1)
    b += line(465, 700, 470, 706, "#4a3a28", 4)
    b += peasant(190, 800, 1.0, 1, arm=[(30, 60), (70, 40)])
    b += ell(260, 760, 160, 18, "#7a6a58", op(.35)) + ell(120, 760, 90, 12, "#7a6a58", op(.3))
    b += alexei_boy(1150, 880, 1.5, -1) + haystack(1400, 560, .6)
    b += glow(1100, 160, 500, "#ffe8a0", .25)
    return b

def lying_in_wood():
    b = sky_day("#5aa0d4", "#a0ccea", "#e4ecde", 720)
    b += cloud(940, 190, 2.8, seed=21) + cloud(1140, 250, 1.3, seed=22, o=.8)
    b += rect(0, 540, W, 360, "#c9b158") + hill(560, "#b09840", 8, 14)
    # birches left and right, an oak right, the glow of the field in the gap
    b += birch(150, 760, 640, 1) + birch(290, 800, 700, 2) + birch(1420, 780, 680, 3) + birch(1530, 800, 620, 4)
    b += tree(1260, 780, 420, seed=5, leaf=("#6a7a34", "#8a8a3c", "#a89a44"), trunk="#3a2a1c") + tree(540, 700, 360, seed=6, leaf=("#6a7a34", "#8a8a3c", "#a89a44"))
    b += vgrad(0, 700, W, 200, "#b4a04c", "#7a8a3a") + tufts(7, 720, 890, 80, "#8a9a3c")
    # two fused birches by which he lies
    b += birch(720, 780, 520, 9) + birch(770, 790, 540, 10)
    b += ell(840, 840, 330, 36, "#000000", op(.18))
    # the boy lies on the grass, hands behind his head, gymnasium cap beside him
    b += f'<g transform="translate(1090 836) rotate(-90) scale(1.5)">{alexei_boy(0, 0, 1.0, 1, coat="#3a4048")}</g>'
    b += g(ell(0, 0, 30, 10, "#2a3a5a") + rect(-26, -10, 52, 10, "#2a3a5a", 4) + circ(0, -8, 4, "#d8d8d8"), 920, 846, 1.0)
    return b

ITEMS = [
    dict(name="e03_field_estate", fn=field_estate, part="1.XVI", para=1, alt="A lone estate with haystacks on a vast open field under a huge sky; a small boy stands on a dusty road, a peasant far off.",
         focus=[[0.5, 0.55], [0.33, 0.9], [0.69, 0.7]], fx=None, fig={"caption": "The boundless open field", "caption_ru": "Беспредельное поле"}, art_part=False),
    dict(name="e03_church_gold", fn=church_gold, part="1.XVI", para=4, alt="Inside the village church at Rozhdestvo: a golden iconostasis, hundreds of candles, a priest with a censer, peasants and a small boy.",
         focus=[[0.5, 0.5], [0.5, 0.78], [0.62, 0.9]], fx="flicker", fig={"caption": "Gold and candles at Rozhdestvo", "caption_ru": "Золото и свечи в Рождестве"}, art_part=False),
    dict(name="e03_illness", fn=illness, part="1.XVII", para=1, alt="A sick boy lies pale in bed at dusk, an old nurse sits by a lamp, a red icon lamp glows, the window is dark with late autumn.",
         focus=[[0.5, 0.65], [0.45, 0.75], [0.8, 0.75]], fx="flicker", fig=None, art_part=False),
    dict(name="e03_svyatki_table", fn=svyatki, part="1.XVII", para=2, alt="Christmastide in the lamplit dining room: a long table of bottles and a samovar, the father with a glass, guests, the mother and Georgy.",
         focus=[[0.5, 0.55], [0.74, 0.5], [0.4, 0.55]], fx="flicker", fig=None, art_part=False),
    dict(name="e03_icon_prayer", fn=kneeling, part="1.XVIII", para=1, alt="A boy in a red shirt prays before the icon corner with its red lamp; cheap booklets of saints' lives and a candle lie on the table, the nurse stands near.",
         focus=[[0.5, 0.45], [0.62, 0.8], [0.42, 0.7]], fx="flicker", fig={"caption": "Prayer before the icons", "caption_ru": "Молитва перед образами"}, art_part=False),
    dict(name="e03_spring_frames", fn=spring_frames, part="1.XVIII", para=4, alt="In April sunshine a peasant lifts out a glittering winter window frame while the boy and his sister Olya watch; flies crawl on the glass.",
         focus=[[0.55, 0.5], [0.3, 0.45], [0.7, 0.8]], fx=None, fig=None, art_part=False),
    dict(name="e03_departure_tarantass", fn=departure, part="1.XIX", para=5, alt="A tarantass with two horses waits at the columned porch; the father and the boy leave for the exams while the family looks on with sad faces.",
         focus=[[0.5, 0.6], [0.3, 0.7], [0.75, 0.8]], fx=None, fig=None, art_part=False),
    dict(name="e03_gymnasium_exam", fn=exam, part="1.XIX", para=6, alt="In a tall bright gymnasium hall a small boy stands before two teachers in uniform at a green-clothed table; his father waits by the door.",
         focus=[[0.5, 0.6], [0.5, 0.82], [0.88, 0.7]], fx=None, fig=None, art_part=False),
    dict(name="e03_hunt_stubble", fn=hunt, part="1.XX", para=1, alt="The father with a shotgun and the boy in his gymnasium cap walk across the yellow stubble beside a pond, the chestnut setter Dzhalma ahead.",
         focus=[[0.5, 0.6], [0.45, 0.85], [0.8, 0.7]], fx=None, fig=None, art_part=False),
    dict(name="e03_colt_harrow", fn=colt_harrow, part="1.XX", para=4, alt="On the black ploughland a bay colt drags a harrow in the dust, a peasant walking behind; the Zakaz wood is on the horizon and the boy watches.",
         focus=[[0.5, 0.6], [0.35, 0.8], [0.75, 0.9]], fx=None, fig={"caption": "The colt at the harrow", "caption_ru": "Стригун в бороне"}, art_part=False),
    dict(name="e03_wood_cloud", fn=lying_in_wood, part="1.XXI", para=1, alt="In a sunlit autumn wood the boy lies on the grass under two joined birches, watching a huge white cloud float over the golden field.",
         focus=[[0.55, 0.4], [0.65, 0.93], [0.6, 0.25]], fx="leaves", fig=None, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_e03.json", "w"), ensure_ascii=False, indent=1)

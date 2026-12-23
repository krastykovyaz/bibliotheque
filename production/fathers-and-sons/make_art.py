#!/usr/bin/env python3
"""Illustrations and covers for Fathers and Sons (run from the book folder). Helpers come from a-gentle-creature/artlib.py."""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "a-gentle-creature"))
from artlib import *
from artlib import _id
import artlib
_path, _rect = artlib.path, artlib.rect
def path(d, f="none", s=None, w=0, e=""):
    if isinstance(s, str) and s.startswith(("opacity", "transform")): s, e = None, s
    return _path(d, f, s, w, e)
def rect(x, y, w, h, f, rx=0, e=""):
    if isinstance(rx, str): rx, e = 0, rx
    return _rect(x, y, w, h, f, rx, e)
os.makedirs("art", exist_ok=True)

GREEN, LGREEN, DGREEN = "#6b8a4a", "#8fae5c", "#4a6a3a"
OCHRE, CREAMW, TIMBER = "#d6a85a", "#efe3c4", "#6a4a34"
GREY_COAT, BLUEC = "#4a5260", "#3d4a7a"
POUT = {}


def sky(h, *cols): return vgrad(0, 0, W, h, *cols)
def raw(s, o=None): return s


def rot(inner, a, x, y): return f'<g transform="rotate({a} {x} {y})">{inner}</g>'


def bumps(y, col, seed, n=14, r0=40, r1=90, w=W):
    r = R(seed); b = rect(0, y, w, H - y + 5, col)
    for i in range(n):
        b += ell(i * w / (n - 1) + r.uniform(-30, 30), y + 6, r.uniform(r0, r1), r.uniform(r0, r1) * .6, col)
    return b


def birch(x, base, h, seed=1, leaf=("#7a9a50", "#8fae5c", "#678546"), lean=0, fol=1.0):
    r = R(seed); w = max(6, h * .035)
    b = path(f"M{x-w} {base} L{x-w*.6+lean} {base-h*.7} L{x+w*.6+lean} {base-h*.7} L{x+w} {base} Z", "#ece6d6")
    for _ in range(int(h / 22)):
        yy = base - r.uniform(.05, .65) * h
        b += rect(x - w + lean * (base - yy) / (h * .7) * .9, yy, w * r.uniform(.7, 1.4), max(3, w * .35), "#3a3430")
    for k in range(3):
        yy = base - h * (.5 + k * .1)
        b += path(f"M{x+lean*.8:.0f} {yy:.0f} Q{x+lean+r.uniform(-60,60)*h/300:.0f} {yy-h*.12:.0f} {x+lean+r.uniform(-90,90)*h/300:.0f} {yy-h*.22:.0f}", "none", "#d8d0bc", w * .35)
    for _ in range(int(20 * fol)):
        b += ell(x + lean + r.uniform(-.2, .2) * h, base - h * .8 + r.uniform(-.17, .17) * h, r.uniform(.06, .11) * h, r.uniform(.04, .08) * h, r.choice(leaf), op(.93))
    return b


def wheel(x, y, r, col="#4a3020"):
    b = circ(x, y, r, "none", f'stroke="{col}" stroke-width="{max(4,r*.12):.0f}"') + circ(x, y, r * .14, col)
    for k in range(8):
        a = k * math.pi / 4
        b += line(x, y, x + math.cos(a) * r, y + math.sin(a) * r, col, max(2, r * .06))
    return b


def tarantass(x, y, s=1.0, flip=1, pax=(("#3a3f55", "#d8c9a8"), ("#5a6a4a", "#d8c9a8")), driver=True, horsecol="#6a3c24"):
    """Horse at 0, carriage behind (to the left). Feet of the horse at y."""
    b = horse(0, 0, 1, 1, horsecol)
    b += path("M-40 -150 Q60 -330 150 -150", "none", "#c08a3a", 9) + circ(55, -250, 9, GOLD)
    b += line(-70, -100, -260, -78, "#3a2518", 9)
    # carriage
    b += wheel(-300, -58, 58) + wheel(-560, -64, 64)
    b += path("M-640 -136 L-250 -136 L-236 -86 L-630 -86 Z", "#2e3a52") + rect(-640, -150, 400, 16, "#c9a24c", 4)
    b += path("M-640 -150 C-660 -240 -650 -270 -636 -290 L-600 -290 L-600 -150 Z", "#2e3a52")
    for i, (coat, cap) in enumerate(pax):
        b += man(-470 - i * 110, -138, .55, 1, coat=coat, hair=BROWN, style="short", sit=True, trousers="#2a2a34", arm=[(10, 50), (30, 70)])
    if driver:
        b += man(-175, -136, .5, 1, coat="#7a3a30", hair="#2a2018", style="short", beard=("#5a3a24", 40), sit=True, trousers="#2a2a34", arm=[(24, 50), (50, 20)])
        b += line(-150, -150, -60, -160, "#3a2518", 5)
    return g(b, x, y, s, flip)


def hen(x, y, s=1.0, flip=1, col="#a8603a"):
    b = ell(0, -26, 24, 17, col) + path("M-22 -30 L-40 -50 L-18 -42 Z", "#6a3a22") + circ(22, -46, 9, col) + path("M31 -46 l10 4 l-10 3 Z", OCHRE) + path("M18 -56 l4 -8 l4 8 l4 -8 l2 8 Z", "#c4432e")
    b += line(-4, -12, -6, 0, OCHRE, 3) + line(8, -12, 10, 0, OCHRE, 3)
    return g(b, x, y, s, flip)


def cow(x, y, s=1.0, flip=1, col="#a08060"):
    b = ell(0, -62, 62, 30, col) + ell(60, -80, 20, 16, col) + path("M-60 -70 q-26 20 -22 44", "none", col, 5)
    for lx in (-44, -22, 30, 50): b += line(lx, -40, lx, 0, col, 7)
    b += path("M70 -94 l-6 -16 M78 -94 l6 -14", "none", "#ece6d6", 4) + ell(-6, -78, 36, 12, "#00000020")
    return g(b, x, y, s, flip)


def hut(x, y, s=1.0, lean=0, wall_="#b8a27c", roof="#c8a85a"):
    b = rect(-90, -90, 180, 90, wall_) + path("M-120 -86 L-60 -150 L60 -150 L120 -86 Z", roof) + rect(-20, -74, 36, 34, "#3a3430") + rect(40, -64, 26, 26, "#3a3430") + rect(-70, 0, 140, 8, "#00000030")
    b += path("M-120 -86 L-90 -96 M120 -86 L90 -96", "none", "#a08848", 6)
    return rot(g(b, x, y, s), lean, x, y)


def manor(x, y, s=1.0, lit=False, wall_="#e8d9ae", roof="#5a7a4a", verandah=True):
    b = rect(-300, -190, 600, 190, wall_) + path("M-330 -186 L-230 -290 L230 -290 L330 -186 Z", roof)
    for dx in (-250, -170, 110, 190):
        b += rect(dx, -140, 44, 70, "#ffd27a" if lit else "#56627a") + line(dx + 22, -140, dx + 22, -70, wall_, 4) + line(dx, -105, dx + 44, -105, wall_, 4)
    if verandah:
        b += rect(-130, -190, 260, 190, "#d6c490") + path("M-160 -190 L0 -250 L160 -190 Z", "#f4ead0") + rect(-160, -196, 320, 12, "#f4ead0")
        b += rect(-120, -150, 240, 150, "#4a3a34" if not lit else "#a8803a")
        for dx in (-150, -75, 0, 75, 150): b += rect(dx - 8, -190, 16, 190, "#f4ead0")
        b += rect(-170, -8, 340, 14, "#c8b888") + rect(-190, 6, 380, 10, "#b8a878")
    return g(b, x, y, s)


def figure_tiny(x, y, s, col, hat=None):
    return g(path("M-10 -80 Q0 -96 10 -80 L14 -30 L-14 -30 Z", col) + circ(0, -92, 9, SKIN) + rect(-9, -30, 7, 30, col) + rect(2, -30, 7, 30, col), x, y, s)


def kneel(x, y, s=1.0, flip=1, col="#4a4a50", scarf="#d8d0bc", hair="#d8d4cc", man_=False, lean=1.0):
    b = ell(0, -10, 72, 22, col) + path(f"M-50 -20 C-56 -90 -30 -120 {-6*lean:.0f} -140 L{26*lean:.0f} -140 C{44*lean:.0f} -100 {40*lean:.0f} -50 30 -20 Z", col)
    b += path(f"M{10*lean:.0f} -140 Q{50*lean:.0f} -120 {70*lean:.0f} -90", "none", col, 20) + circ(72 * lean, -86, 10, SKIN)
    b += circ(14 * lean, -170, 24, SKIN) + (path(f"M{-12*lean:.0f} -166 C{-14*lean:.0f} -206 {44*lean:.0f} -206 {40*lean:.0f} -164 C{30*lean:.0f} -182 {0} -184 {-12*lean:.0f} -166 Z", hair) if man_ else path(f"M{-12*lean:.0f} -160 C{-20*lean:.0f} -212 {48*lean:.0f} -212 {42*lean:.0f} -160 L{36*lean:.0f} -140 L{-6*lean:.0f} -140 Z", scarf))
    return g(b, x, y, s, flip)


def greyhound(x, y, s=1.0, flip=1, col="#9a9a98"):
    b = ell(0, -26, 52, 22, col) + path("M40 -40 C70 -40 78 -22 62 -14 C50 -8 36 -10 30 -20 Z", col) + path("M60 -34 l22 8 l-6 8 Z", "#7a7a78") + path("M-44 -24 C-80 -20 -80 -2 -60 -4", "none", col, 8) + circ(66, -30, 3, INK)
    b += path("M52 -48 l-6 -10 l14 4 Z", "#7a7a78")
    return g(b, x, y, s, flip)


def books_shelf(x, y, w, h, seed=2, rows=5):
    r = R(seed); b = rect(x, y, w, h, "#3a2418", 4)
    rh = (h - 20) / rows
    for k in range(rows):
        yy = y + 10 + k * rh; cx = x + 10
        b += rect(x + 6, yy + rh - 6, w - 12, 6, "#26160e")
        while cx < x + w - 26:
            bw = r.uniform(12, 24); bh = rh - 10 - r.uniform(0, 18)
            b += rect(cx, yy + rh - 6 - bh, bw, bh, r.choice(["#7a3a2a", "#3a4a5a", "#8a6a3a", "#4a5a3a", "#a08a5a", "#5a3a4a"]))
            cx += bw + 1
    return b


def mist(y, seed, n=6, col="#f0e8e0", o=.35):
    r = R(seed); b = ""
    for _ in range(n):
        b += ell(r.uniform(0, W), y + r.uniform(-30, 40), r.uniform(240, 520), r.uniform(20, 46), col, op(f"{r.uniform(o*.5,o):.2f}"))
    return b


def road(pts, col="#c8aa78"): return path(pts, col)


def save(name, body, w=W, h=H, vig=True):
    open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(body, w, h, vig)); print("wrote", name)


# =============================================================== 01
def s01():
    b = sky(520, "#9ab8d0", "#f0dcb0") + bumps(480, "#8aa66a", 1, 12, 60, 140) + bumps(520, "#9db470", 2, 10, 50, 100)
    b += rect(0, 540, W, 360, "#a8b878")
    b += path("M760 470 L880 470 L1500 900 L300 900 Z", "#d4b684") + path("M790 470 L850 470 L1000 900 L560 900 Z", "#c4a474", op(.5))
    b += tufts(4, 520, 700, 40, "#6a8a4a") + "".join(birch(x, 520, h, i) for i, (x, h) in enumerate(((120, 300), (230, 260), (1340, 280), (1460, 330), (1560, 250))))
    b += ell(830, 450, 120, 26, "#e8d8b8", op(.6)) + ell(870, 440, 70, 18, "#efe4c8", op(.6))
    b += tarantass(850, 480, .15, 1, driver=False)
    # verandah
    b += rect(0, 700, W, 200, "#8a6a42") + "".join(line(0 + k * 8, 700 + k * 0, k * 8, 900, "#00000000", 1) for k in range(1))
    for k in range(7): b += line(0, 700 + k * 34, W, 700 + k * 34 + (k - 3) * 0, "#6a4a2c", 4)
    b += rect(0, 0, W, 90, "#6a4a2c") + rect(0, 90, W, 18, "#4a3220") + rect(60, 0, 46, 760, "#7a5634") + rect(1470, 0, 46, 760, "#7a5634") + rect(40, 740, 86, 22, "#5a3a22") + rect(1450, 740, 86, 22, "#5a3a22")
    b += rect(106, 330, 1364, 16, "#7a5634") + "".join(rect(130 + k * 90, 346, 12, 120, "#6a4a2c") for k in range(15))
    b += man(450, 840, 1.0, 1, coat="#8a7a62", trousers="#3a3228", hair="#5a3a24", style="short", moust="#5a3a24", arm=[(30, 40), (50, -34)], arm2=[(-6, 60), (4, 112)])
    b += man(700, 860, .95, 1, coat="#4a6a8a", trousers="#2e2a38", hair="#c08a4a", style="short", arm=[(16, 66), (22, 116)])
    b += rect(1050, 690, 260, 20, "#5a3a22", 4) + rect(1070, 710, 14, 150, "#5a3a22") + rect(1280, 710, 14, 150, "#5a3a22") + rect(1040, 650, 280, 34, "#a8803a", 6)
    save("01_posting_house", b)


# =============================================================== 03
def s03():
    b = sky(430, "#a8c4dc", "#f4e6c4") + bumps(400, "#9ab07a", 3, 12, 70, 150)
    # larks
    for (x, y) in ((300, 120), (620, 200), (1180, 140), (1350, 260)): b += path(f"M{x-14} {y} q14 -12 14 -2 q0 -10 14 2", "none", "#4a4a50", 3)
    b += rect(0, 430, W, 470, "#a4b472")
    # field strips
    for i, (c, y0, y1) in enumerate((("#b8b878", 440, 520), ("#8aa860", 520, 600), ("#c0b070", 600, 700), ("#96b068", 700, 800))):
        b += path(f"M0 {y0} L{W} {y0-10} L{W} {y1} L0 {y1+8} Z", c, op(.8))
    # gully
    b += path("M0 560 C300 540 520 600 760 560 C560 640 300 610 0 640 Z", "#4a5a3a") + path("M0 575 C300 560 500 610 740 570", "none", "#6a7a4a", 6)
    # village
    for x, y, l, s in ((1180, 520, 4, .7), (1330, 540, -5, .8), (1470, 510, 3, .6), (1250, 500, 2, .5)):
        b += hut(x, y, s, l)
    # old grove
    for i, (x, h) in enumerate(((90, 360), (190, 300), (270, 380), (370, 280), (60, 250))): b += birch(x, 540 + (i % 2) * 20, h, i + 5, lean=(-10, 8)[i % 2], fol=1.3)
    b += cow(700, 540, .5) + cow(780, 560, .45, -1, "#8a7050") + cow(900, 530, .4)
    # road
    b += path("M0 780 C400 720 700 760 1000 700 C1300 640 1450 700 1600 620 L1600 720 C1450 780 1300 740 1000 810 C700 880 400 840 0 900 Z", "#cdb07c")
    b += path("M0 840 C400 780 700 820 1000 760 C1300 700 1450 740 1600 670", "none", "#b09460", 6)
    b += tarantass(1130, 770, .42, 1, pax=(("#3a3f55", ""), ("#5a6a4a", ""), ("#6a4a3a", "")))
    b += tufts(8, 800, 890, 30, "#5a7a3a")
    b += figure_tiny(380, 800, 1.1, "#5a4a3a")
    save("03_road_to_marino", b)


# =============================================================== 05
def s05():
    b = sky(420, "#bcd4e0", "#f6ecd0") + bumps(400, "#7fa060", 11, 12, 60, 120) + rect(0, 440, W, 460, "#86a668")
    b += manor(1260, 470, .45, False, roof="#7a6a5a") + rect(1010, 330, 10, 140, "#5a4a3a") + rect(990, 330, 50, 40, "#d8d0bc") + path("M984 330 L1015 300 L1046 330 Z", "#8a5a3a")
    b += "".join(birch(x, 470, h, i + 2, fol=1.1) for i, (x, h) in enumerate(((120, 280), (220, 230), (1500, 260))))
    b += ell(760, 720, 560, 120, "#6f9bb0") + ell(760, 712, 510, 96, "#8ab4c4") + ell(560, 705, 150, 22, "#d8ecf0", op(.4))
    r = R(7)
    for i in range(14):
        x = r.uniform(260, 1240); y = r.uniform(660, 780)
        b += line(x, y, x + r.uniform(-8, 8), y - r.uniform(70, 120), "#4a6a38", 5) + ell(x + 1, y - 120, 6, 16, "#6a4a30")
    b += ell(760, 810, 700, 80, "#6f9a50", op(.0))
    b += tufts(9, 780, 890, 50, "#4a6a38")
    # tall young man bending
    b += man(560, 850, 1.05, 1, coat="#6a6a52", trousers="#3a3a3a", hair="#8a5a30", style="long", wide=1.25, arm=[(30, 76), (60, 120)], arm2=[(10, 80), (46, 134)], tilt=0).replace('<g transform="translate(560 850)', '<g transform="rotate(14 560 700) translate(560 850)', 1)
    b += rect(640, 750, 36, 50, "#c8b890", 6) + path("M640 752 Q658 730 676 752", "none", "#6a5a40", 5)
    # frogs
    b += ell(430, 790, 14, 8, "#5a8a40") + ell(300, 820, 12, 7, "#6a9a48")
    b += child(930, 870, 1.35, -1, "#a0643a", "#c89a54") + child(1040, 880, 1.25, -1, "#6a7aa0", "#8a5a2a")
    b += rect(960, 815, 26, 34, "#e8f2f4", 8, op(.85)) + rect(960, 811, 26, 6, "#a8a090")
    save("05_frogs_at_the_pond", b)


# =============================================================== 07
def s07():
    b = wall("#4a5a46", "#3e4c3c", "#4a2c20", 640)
    b += rect(0, 560, W, 90, "#3a2418", 0, op(.5))
    b += frame(660, 140, 150, 200, "#2a2a30") + path("M735 200 C710 210 706 270 724 300 L746 300 C764 270 760 210 735 200 Z", "#1a1a20") + circ(735, 214, 22, "#d8b898") + path("M712 206 C718 176 752 176 760 206 C746 196 726 196 712 206 Z", "#1a1a20")
    b += books_shelf(60, 120, 400, 520, 3, 6)
    b += window(1040, 140, 260, 280, ("#a8c0d8", "#dfe8e0"), rain=False, curtain="#7a2a34", garden=True)
    # stand with pistol and canes
    b += rect(520, 470, 80, 170, "#2a1a12", 4) + "".join(line(540 + k * 16, 470, 534 + k * 22 - 10, 360, "#8a6a3a", 6) for k in range(4)) + path("M586 420 l40 -20 l8 12 l-20 14 Z", "#2a2a30")
    # bust
    b += rect(910, 520, 74, 120, "#2a1a12") + path("M916 520 C910 470 930 440 948 436 C966 440 986 470 980 520 Z", "#8a6a3a") + circ(948, 410, 30, "#8a6a3a") + rect(936, 436, 24, 14, "#8a6a3a")
    # sofa
    b += rect(60, 520, 360, 120, "#5a2a1a", 14) + rect(40, 470, 400, 90, "#6a301e", 18) + rect(30, 520, 40, 130, "#4a2214", 12) + rect(410, 520, 40, 130, "#4a2214", 12)
    b += "".join(circ(100 + k * 60, 530, 3, GOLD) for k in range(6))
    b += rug(1000, 800, 560, "#5a2a32")
    # armchair with Pavel, facing left
    b += man(1180, 830, 1.35, -1, coat="#7a2a3a", trousers="#2a2630", hair="#2a2018", style="short", moust="#2a2018", sit=True, seat="#5a2a1a", arm=[(30, 64), (70, 70)], arm2=[(10, 70), (60, 44)], shirt="#f0ece0")
    b += line(1000, 690, 1010, 830, "#8a6a3a", 10) + circ(998, 686, 12, GOLD)
    b += path("M560 810 L600 800 L610 830 L560 836 Z", "#2a2a34", op(.0))
    b += lamp(1380, 640, .8)
    b += table(1420, 640, 160, 120, "#3a2418")
    save("07_pavel_study", b)


# =============================================================== 09
def s09():
    b = sky(440, "#a8cce0", "#f8f0d4") + bumps(420, "#86aa64", 5, 12, 60, 120) + rect(0, 460, W, 440, "#8cb068")
    b += birch(100, 520, 300, 1, fol=1.2) 
    # old oak right
    b += path("M1360 560 C1350 440 1370 360 1400 300 L1470 300 C1490 380 1500 480 1520 560 Z", "#4a3426") + "".join(ell(1440 + math.cos(k) * 190, 260 + math.sin(k * 1.7) * 90, 110, 80, c) for k, c in zip(range(0, 12), ["#3f6a34", "#4e7a3a", "#356030"] * 4))
    # lilacs
    for x, y in ((380, 610), (1180, 620), (1250, 600)):
        b += ell(x, y, 110, 70, "#4e7a3a")
        r = R(int(x)); b += "".join(ell(x + r.uniform(-90, 90), y + r.uniform(-60, 20), 18, 12, r.choice(["#b08ac4", "#c8a0d8", "#9a74b0"])) for _ in range(16))
    # arbour
    b += rect(560, 300, 14, 320, "#7a5a3a") + rect(1010, 300, 14, 320, "#7a5a3a") + path("M540 310 Q792 150 1044 310 L1044 340 Q792 200 540 340 Z", "#5a8a3a")
    r = R(3)
    b += "".join(ell(r.uniform(560, 1030), r.uniform(190, 330), r.uniform(20, 40), r.uniform(12, 26), r.choice(["#4a7a34", "#5e8e3e", "#3e6a2e"])) for _ in range(46))
    b += rect(580, 340, 430, 280, "#d8e8b8", 0, op(.5)) + rect(600, 460, 400, 14, "#7a5a3a") + rect(610, 474, 12, 150, "#7a5a3a") + rect(980, 474, 12, 150, "#7a5a3a")
    b += rect(560, 618, 480, 12, "#6a4a30")
    b += rect(540, 600, 520, 300, "#a8b878", 0, op(.0))
    b += woman(780, 612, 1.0, 1, dress="#7a8aa6", hair="#6a4a2a", style="bun", sit=True, seat="#7a5a3a", arm=[(30, 60), (70, 80)], arm2=[(20, 70), (66, 92)])
    b += ell(850, 538, 38, 22, "#f6f0e0") + circ(886, 520, 18, SKIN) + path("M870 506 q16 -10 30 0", "none", "#c8a060", 5)
    b += tufts(12, 820, 890, 40, "#5a8a3a")
    b += man(330, 880, 1.15, 1, coat="#7a7458", trousers="#3a3a3a", hair="#5a3a24", style="short", wide=1.2, arm=[(14, 66), (30, 112)])
    b += man(1190, 880, .85, -1, coat="#5a6a8a", trousers="#3a3a40", hair="#c89a54", style="short", arm=[(10, 70), (20, 112)])
    save("09_arbour_and_baby", b)


# =============================================================== 10
def veranda_frame(dusk=True):
    b = ""
    b += rect(0, 0, W, 80, "#4a3222") + rect(0, 80, W, 14, "#2e1e14") + rect(40, 0, 40, 700, "#5a3a26") + rect(1520, 0, 40, 700, "#5a3a26")
    return b


def s10():
    b = sky(640, "#2c3a6a", "#c88a6a") + bumps(560, "#3a5040", 4, 12, 60, 120) + rect(0, 600, W, 300, "#324a38")
    r = R(5); b += "".join(circ(r.uniform(0, W), r.uniform(0, 260), r.uniform(1.2, 2.4), "#f4e6c8", op(.7)) for _ in range(30))
    b += "".join(birch(x, 640, h, i, leaf=("#4a6a40", "#587a46", "#3e5a36"), fol=1.2) for i, (x, h) in enumerate(((200, 320), (330, 260), (1250, 300), (1400, 360))))
    b += rect(0, 700, W, 200, "#6a4a30") + "".join(line(0, 700 + k * 36, W, 700 + k * 36, "#4a3220", 4) for k in range(6))
    b += veranda_frame() + rect(80, 300, 1440, 14, "#5a3a26") + "".join(rect(100 + k * 80, 314, 10, 70, "#4a3220") for k in range(18))
    b += glow(800, 560, 520, "#ffc873", .5)
    b += table(800, 640, 380, 170, "#e8dcc0") + samovar(800, 640, 1.0) + cup(690, 628) + cup(930, 628)
    # Pavel (light suit, stiff, cane) left-facing right? sits left, faces right
    b += man(430, 840, 1.0, 1, coat="#e0d8c0", trousers="#d0c8b0", hair="#2a2018", style="short", moust="#2a2018", sit=True, seat="#9a7a4a", arm=[(20, 70), (60, 90)], arm2=[(6, 70), (70, 60)], shirt="#ffffff")
    b += line(500, 650, 510, 840, "#3a2418", 8)
    # Nikolai gentle (between, left-center behind)
    b += man(620, 800, .82, 1, coat="#5a4a3a", trousers="#2a2a30", hair="#7a5a3a", style="short", beard=("#7a5a3a", 36), sit=True, seat="#8a6a3a", arm=[(20, 60), (50, 70)])
    # Arkady and Bazarov on the right, facing left
    b += man(1140, 800, .85, -1, coat="#4a5a7a", trousers="#2a2a34", hair="#c89a54", style="short", sit=True, seat="#9a7a4a", arm=[(20, 60), (40, 80)])
    b += man(1340, 850, 1.1, -1, coat="#4a4438", trousers="#2a2a2a", hair="#6a3a1e", style="long", beard=("#6a3a1e", 30), wide=1.3, sit=True, seat="#9a7a4a", tilt=-12, arm=[(-4, 54), (-40, 22)], arm2=[(-24, 40), (-60, 20)])
    b += tufts(20, 720, 720, 0, "#000")
    save("10_samovar_dispute", b)


# =============================================================== 11
def s11():
    b = sky(560, "#1c2446", "#7a5a6a") + bumps(560, "#243a2e", 6, 12, 60, 110) + rect(0, 600, W, 300, "#1e3026")
    r = R(2); b += "".join(circ(r.uniform(0, W), r.uniform(0, 300), r.uniform(1.4, 3), "#f4e6c8", op(f"{r.uniform(.5,1):.2f}")) for _ in range(44)) + circ(1280, 120, 28, "#f4ead0", op(.8))
    b += manor(1130, 640, .72, True, wall_="#a89a80", roof="#3e5a48")
    for x, h in ((80, 540), (260, 480), (1500, 520)):
        b += path(f"M{x-10} 700 L{x-4} {700-h*.5} L{x+6} {700-h*.5} L{x+12} 700 Z", "#2a2018") + "".join(ell(x + r.uniform(-130, 130), 700 - h * .6 + r.uniform(-90, 90), r.uniform(40, 70), r.uniform(24, 40), r.choice(["#2c4a34", "#35563c", "#264030"])) for _ in range(30))
    b += rect(380, 360, 14, 400, "#2a1c14") + rect(800, 360, 14, 400, "#2a1c14") + path("M360 370 Q600 250 830 370 L830 396 Q600 290 360 396 Z", "#2e4a34")
    b += "".join(ell(r.uniform(380, 820), r.uniform(290, 380), r.uniform(18, 34), r.uniform(10, 20), r.choice(["#2a4a30", "#35563c"])) for _ in range(30))
    b += rect(390, 640, 420, 14, "#3a2418") + rect(400, 654, 12, 90, "#3a2418") + rect(780, 654, 12, 90, "#3a2418") + rect(390, 540, 420, 10, "#3a2418") + rect(400, 548, 10, 92, "#3a2418") + rect(780, 548, 10, 92, "#3a2418")
    b += glow(600, 520, 300, "#ffc873", .18)
    b += man(560, 740, 1.05, 1, coat="#5a4a3a", trousers="#2a2a30", hair="#7a5a3a", style="short", beard=("#7a5a3a", 36), sit=True, arm=[(24, 70), (60, 80)], arm2=[(10, 76), (70, 68)], tilt=-8)
    b += rect(618, 672, 42, 12, "#6a2a2a", 2) + rect(618, 668, 42, 6, "#e8dcc0")
    b += tufts(3, 780, 890, 36, "#2e4a34")
    save("11_arbour_at_dusk", b)


# =============================================================== 13
def s13():
    b = wall("#8a8a6a", "#7a7a5a", "#5a3a28", 600)
    b += rect(60, 100, 90, 120, "#6a5a40") + rect(68, 108, 74, 104, "#c8a878") + rect(220, 140, 130, 90, "#6a5a40") + rect(228, 148, 114, 74, "#a8b8a0") + path("M232 215 L260 180 L290 205 L318 170 L340 215 Z", "#6a8a60")
    b += window(1080, 110, 240, 260, ("#b8c8d0", "#e0e0d0"), rain=False, curtain="#a85a4a", garden=False)
    b += rect(1400, 120, 120, 150, "#6a5a40") + rect(1408, 128, 104, 134, "#c8a898") + circ(1460, 190, 30, "#a07060")
    # table
    b += table(780, 560, 420, 200, "#d8c8a8") + samovar(660, 560, .9) + rect(850, 470, 34, 90, "#2a4a30", 6) + rect(860, 440, 14, 34, "#2a4a30") + rect(850, 465, 34, 20, "#d8c070")
    b += "".join(rect(930 + k * 22, 545 - k * 8, 90, 14, c) for k, c in enumerate(["#7a3a2a", "#3a4a5a", "#a08a5a"]))
    b += cup(760, 548) + cup(800, 552)
    # chairs with books and papers
    for x in (300, 1180):
        b += rect(x - 50, 700, 120, 16, "#5a3a22", 4) + rect(x - 44, 716, 10, 100, "#5a3a22") + rect(x + 54, 716, 10, 100, "#5a3a22") + rect(x - 54, 590, 12, 130, "#5a3a22")
        b += rect(x - 36, 668, 90, 32, "#8a3a2a") + rect(x - 28, 642, 76, 26, "#3a4a5a") + rect(x - 20, 624, 60, 20, "#e8dcc0") + rect(x - 8, 610, 50, 16, "#a08a5a")
    b += ell(1380, 760, 60, 30, "#a88a5a") + ell(1380, 740, 40, 28, "#c8a060") + circ(1398, 716, 18, "#c8a060") + path("M1388 702 l4 -14 l8 12 Z M1404 700 l8 -12 l2 16 Z", "#c8a060") + path("M1340 748 q-30 -10 -20 -30", "none", "#c8a060", 8)
    # smoke
    for (x, y) in ((480, 380), (1050, 420)):
        b += path(f"M{x} {y} C{x-50} {y-60} {x+50} {y-100} {x} {y-180} C{x-30} {y-230} {x+40} {y-260} {x+10} {y-300}", "none", "#e8e4dc", 14, op(.25))
    b += rug(800, 840, 700, "#6a3a3a")
    # people
    b += woman(470, 850, 1.0, 1, dress="#7a4a6a", hair="#3a2a20", style="short", wide=1.5, arm=[(40, 40), (70, 30)], tilt=4)
    b += cigarette_hand if False else ""
    b += man(300, 800, .74, 1, coat="#3a4a5a", trousers="#2a2a30", hair="#8a6a3a", style="short", tall=1.0, moust="#8a6a3a", arm=[(14, 60), (30, 100)])
    b += man(1080, 840, .9, -1, coat="#4a5a42", trousers="#2a2a30", hair="#5a3a24", style="short", beard=("#5a3a24", 30), arm=[(20, 60), (44, 70)])
    b += man(1250, 840, 1.1, -1, coat="#4a4438", trousers="#2a2a2a", hair="#6a3a1e", style="long", wide=1.3, beard=("#6a3a1e", 30), arm=[(-8, 60), (-24, 100)])
    b += woman(870, 760, .8, -1, dress="#8a8a5a", hair="#6a4a2a", style="bun", sit=False, arm=[(10, 60), (20, 80)])
    b += lamp(1000, 560, .5, "#c8603c")
    save("13_kukshina_room", b)


# =============================================================== 14
def s14():
    b = rect(0, 0, W, 620, "#d8c08a") + rect(0, 0, W, 620, "#00000012")
    for k in range(12): b += rect(k * 140 + 20, 60, 20, 560, "#efe3c4", 0, op(.6)) + path(f"M{k*140+10} 60 L{k*140+70} 20 L{k*140+130} 60 Z", "#f4ead0", op(.5))
    b += rect(0, 40, W, 16, "#c79a4a") + rect(0, 590, W, 40, "#b8905a")
    for x in (400, 800, 1200):
        b += line(x, 0, x, 110, "#4a3a2a", 4) + glow(x, 150, 260, "#ffd27a", .5) + path(f"M{x-90} 140 Q{x} 190 {x+90} 140", "none", GOLD, 8) + path(f"M{x-60} 160 Q{x} 220 {x+60} 160", "none", GOLD, 6)
        b += "".join(path(f"M{x+d} {110+abs(d)*.12:.0f} l0 -22 M{x+d} {88+abs(d)*.12:.0f}", "none", "#fff4c8", 4) + circ(x + d, 82 + abs(d) * .12, 6, "#ffd04a") for d in (-80, -40, 0, 40, 80))
    b += vgrad(0, 620, W, 280, "#a8743a", "#6a4220") + "".join(line(800 + (x - 800) * .5, 620, x, H, "#00000030", 2) for x in range(-400, 2000, 120))
    for y in (660, 720, 800): b += line(0, y, W, y, "#00000020", 2)
    # windows
    for x in (240, 1180): b += rect(x, 200, 160, 330, "#1c2446") + rect(x, 200, 160, 330, "none", 'stroke="#c79a4a" stroke-width="8"')
    # background dancers
    cols = ["#b85a6a", "#5a7aa6", "#d8c070", "#7a9a6a", "#a07ab0"]
    for k in range(6):
        x = 330 + k * 150; y = 690 + (k % 2) * 30
        b += woman(x, y, .5, 1, dress=cols[k % 5], hair=["#3a2a20", "#8a5a2a", "#c89a54"][k % 3], arm=[(20, 40), (40, 20)]) + man(x + 50, y, .5, -1, coat="#2a2a3a", hair="#3a2a20", arm=[(10, 50), (-20, 40)])
    # the two young men at the wall, left
    b += man(130, 760, .95, 1, coat="#4a4a40", trousers="#2a2a2a", hair="#6a3a1e", style="long", wide=1.2, arm=[(-10, 66), (-6, 110)], beard=("#6a3a1e", 26))
    b += man(260, 780, .9, 1, coat="#5a5a6a", trousers="#3a3a40", hair="#c89a54", style="short", arm=[(-10, 60), (-6, 104)])
    # dancing woman foreground, with partner
    b += man(1250, 890, 1.15, -1, coat="#2a2a3a", trousers="#1c1c26", hair="#3a2a20", style="short", moust="#3a2a20", arm=[(24, 50), (60, 20)], arm2=[(-20, 60), (-50, 30)])
    b += woman(1060, 890, 1.15, 1, dress="#f0eadc", hair="#1a1418", style="bun", wide=1.5, arm=[(30, 40), (70, 14)], arm2=[(-10, 60), (-30, 90)])
    save("14_governors_ball", b)


# =============================================================== 16
def s16():
    b = sky(430, "#a8c8e0", "#f6ecd0") + bumps(420, "#8cae68", 7, 12, 60, 120)
    b += rect(0, 440, W, 460, "#8aac68") + ell(300, 560, 360, 60, "#8ab8cc") + ell(300, 556, 320, 44, "#a8d0dc") + ell(160, 556, 80, 8, "#e8f4f4", op(.5))
    # church
    b += rect(560, 230, 150, 210, "#e0c060") + rect(580, 190, 110, 60, "#e0c060") + path("M570 190 L635 100 L700 190 Z", "#4a8a5a") + rect(630, 70, 10, 36, GOLD) + rect(622, 80, 26, 8, GOLD) + rect(620, 260, 30, 60, "#4a4450")
    # lime avenue
    for k in range(7):
        x = 200 + k * 60 ; y = 520 + k * 14
        b += path(f"M{x-7} {y} L{x-4} {y-110-k*12} L{x+4} {y-110-k*12} L{x+8} {y} Z", "#3a2a20") + ell(x, y - 140 - k * 14, 50 + k * 3, 60 + k * 3, "#4e7a3a") + ell(x + 12, y - 150 - k * 14, 36, 42, "#5e8e46")
    # house facade right, cutaway window
    b += rect(780, 280, 820, 620, "#e8dcb4") + path("M750 290 L860 180 L1600 180 L1600 290 Z", "#5a7a58") + rect(780, 700, 820, 200, "#d6c690") + rect(770, 690, 840, 18, "#f4ead0")
    for x in (820, 1440): b += rect(x, 340, 100, 190, "#56627a") + rect(x - 10, 330, 120, 14, "#f4ead0") + line(x + 50, 340, x + 50, 530, "#f4ead0", 5)
    b += rect(1000, 330, 400, 360, "#f4ead0") + rect(1016, 344, 368, 336, "#ffd8a0") + glow(1200, 520, 240, "#ffe0a0", .4)
    b += rect(1016, 344, 20, 336, "#a85a4a", 0, op(.8)) + rect(1364, 344, 20, 336, "#a85a4a", 0, op(.8))
    b += "".join(rect(1190 + k * 5, 346, 4, 330, "#00000000") for k in range(1))
    b += rect(1016, 640, 368, 40, "#8a5a38") + path("M1040 480 Q1130 430 1240 440 L1240 510 L1040 520 Z", "#2a1a14")
    # grand piano (side view)
    b += path("M1060 520 C1060 470 1240 450 1330 470 C1350 520 1340 540 1300 560 L1060 560 Z", "#1c1418") + rect(1076, 556, 14, 90, "#1c1418") + rect(1280, 556, 14, 90, "#1c1418") + rect(1060, 546, 250, 14, "#f4efe2")
    b += woman(1130, 650, .62, 1, dress="#f0eadc", hair="#8a5a2a", style="bun", sit=True, seat="#7a4a2a", arm=[(30, 30), (70, 44)], arm2=[(30, 40), (66, 50)], collar="#f0eadc")
    b += woman(1320, 650, .5, -1, dress="#e8b0b0", hair="#c89a54", style="long", sit=True, seat="#7a4a2a", arm=[(10, 60), (20, 80)])
    # terrace
    b += rect(760, 690, 840, 20, "#c8b888") + "".join(rect(780 + k * 42, 640, 14, 54, "#efe3c4") for k in range(20)) + rect(770, 628, 840, 14, "#efe3c4")
    b += bumps(790, "#6a9a50", 8, 10, 40, 70) 
    b += vgrad(0, 790, W, 110, "#6a9a50", "#4a7a3a") + tufts(9, 800, 890, 30, "#3e6a30")
    save("16_nikolskoe_manor", b)


# =============================================================== 18
def s18():
    b = wall("#3a4036", "#32382e", "#2e1c14", 650)
    b += books_shelf(60, 90, 360, 560, 8, 6) + books_shelf(1180, 90, 360, 560, 9, 6)
    b += rect(500, 120, 180, 300, "#1c2446", 4) + rect(494, 114, 192, 312, "none", 'stroke="#3a2418" stroke-width="12"')
    b += window(700, 110, 300, 360, ("#1c2848", "#3a4468"), rain=False, curtain="#4a2a3a", garden=False)
    r = R(3); b += "".join(circ(r.uniform(720, 980), r.uniform(130, 300), 2, "#f4e6c8", op(.8)) for _ in range(14))
    b += rug(800, 800, 700, "#4a2a30")
    # desk with lamp and decanter
    b += rect(420, 600, 400, 24, "#3a2418") + rect(430, 624, 20, 160, "#2a1810") + rect(790, 624, 20, 160, "#2a1810")
    b += lamp(560, 600, .9) + path("M690 600 L700 540 L720 540 L730 600 Z", "#8a6a3a", op(.9)) + rect(702, 520, 16, 24, "#8a6a3a") + rect(740, 570, 40, 30, "#c8d8e0", 4, op(.6))
    b += glow(560, 440, 500, "#ffc873", .35)
    # door
    b += rect(1020, 330, 140, 320, "#2a1a12") + rect(1030, 340, 120, 300, "#3a2418") + circ(1048, 500, 6, GOLD)
    b += woman(900, 800, 1.05, 1, dress="#2a2a3a", hair="#2a1c18", style="bun", arm=[(0, 60), (-6, 100)], collar="#d8d0c0")
    b += man(1250, 870, 1.15, -1, coat="#4a4438", trousers="#2a2a2a", hair="#6a3a1e", style="long", wide=1.3, beard=("#6a3a1e", 30), arm=[(6, 70), (6, 116)])
    b += rect(0, 0, W, H, "#0a0610", 0, op(.22))
    save("18_night_study", b)


# =============================================================== 20
def s20():
    b = sky(500, "#a8c8dc", "#f6e8c4") + rect(0, 440, W, 460, "#b4b070") + path("M0 470 C400 440 800 480 1600 450 L1600 520 L0 520 Z", "#a4a860")
    b += bumps(440, "#a8a868", 9, 8, 90, 200)
    b += tufts(2, 520, 890, 70, "#7a8a48")
    # house: small, poor, wooden
    b += rect(520, 260, 560, 280, "#8a6a4a") + "".join(line(520, 260 + k * 28, 1080, 260 + k * 28, "#6a4a30", 3) for k in range(10)) + path("M480 270 L640 170 L960 170 L1120 270 Z", "#a89a68") + path("M500 262 L520 254 M1100 262 L1080 254", "none", "#8a7a48", 6)
    b += rect(560, 330, 70, 90, "#2e3a52") + rect(700, 330, 70, 90, "#2e3a52") + rect(900, 330, 70, 90, "#2e3a52") + "".join(line(x + 35, 330, x + 35, 420, "#8a6a4a", 4) for x in (560, 700, 900))
    b += rect(810, 330, 50, 210, "#4a3024")
    # sagging porch
    b += path("M760 470 L930 458 L936 478 L760 484 Z", "#6a4a30") + rect(764, 480, 12, 120, "#6a4a30") + rect(918, 478, 12, 130, "#5a3a22") + path("M740 520 L950 540 L950 556 L740 540 Z", "#7a5a38") + rect(750, 558, 190, 14, "#6a4a30") + rect(740, 572, 210, 12, "#5a3a22") + rect(730, 584, 230, 10, "#4a3020")
    # old man on steps (left), old woman
    b += man(820, 560, .82, 1, coat="#7a7a62", trousers="#3a3a40", hair="#bcb8b0", style="short", tall=1.15, wide=.85, arm=[(14, 70), (10, 116)], moust="#bcb8b0")
    b += woman(890, 560, .62, -1, dress="#6a5a7a", hair="#e0dcd4", style="scarf", wide=1.35, arm=[(20, 50), (40, 60)])
    b += path("M890 360 C882 330 930 318 940 356 L936 372 L896 372 Z", "#f4f0e4", op(.0))
    b += tarantass(470, 800, .5, 1, driver=True)
    b += hen(1150, 790, 1.1) + hen(1290, 820, .9, -1, "#e0c8a0") + hen(1050, 850, .8, 1, "#6a3a22") + hen(1400, 780, .8, 1, "#c8a070")
    b += rect(1180, 640, 8, 70, "#6a4a30") + rect(1360, 650, 8, 70, "#6a4a30") + path("M1140 700 L1520 690", "none", "#6a4a30", 6)
    b += birch(1480, 520, 260, 3, fol=.8)
    save("20_parents_house", b)


# =============================================================== 24
def s24():
    b = sky(520, "#e8b890", "#fbe8c0") + circ(1000, 470, 80, "#fff4d0", op(.95)) + glow(1000, 470, 420, "#ffe0a0", .5)
    b += rect(0, 520, W, 380, "#9ab078")
    for i, (x, h, base) in enumerate(((60, 640, 640), (200, 540, 600), (330, 600, 560), (560, 360, 520), (700, 400, 540), (1300, 420, 540), (1450, 560, 610), (1560, 640, 660), (1180, 340, 510), (900, 300, 500))):
        b += birch(x, base, h, i + 1, leaf=("#a8c070", "#b8cc80", "#96b060"), lean=(-8, 6)[i % 2], fol=1.0)
    b += mist(560, 4, 7) + vgrad(0, 640, W, 260, "#a8b888", "#6e8a5a")
    b += mist(720, 9, 6, "#f4ece0", .3)
    # far figures
    b += figure_tiny(640, 680, .75, "#1f1c28") + figure_tiny(900, 676, .75, "#1f1c28") + figure_tiny(770, 640, .55, "#3a3028")
    b += tarantass(1190, 640, .26, -1, driver=True) 
    b += tufts(5, 760, 890, 40, "#5a7a40")
    b += mist(800, 13, 4, "#f4ece0", .25)
    save("24_duel_grove", b)


# =============================================================== 25
def s25():
    b = sky(400, "#a8cce0", "#f8f0d4") + bumps(380, "#86aa64", 15, 12, 60, 120) + rect(0, 420, W, 480, "#8cb068")
    b += manor(300, 480, .5, False, wall_="#e8dcb4")
    b += path("M1020 900 C1000 700 1060 520 1050 330 L1160 330 C1150 520 1230 700 1200 900 Z", "#6a5a48") + "".join(ell(1100 + math.cos(k) * 250, 230 + math.sin(k * 1.3) * 100, 150, 100, c) for k, c in zip(range(0, 14), ["#4a7a34", "#5e8e3e", "#3e6a2e"] * 5))
    b += ell(1100, 880, 420, 50, "#00000030")
    b += "".join(ell(x, y, 50, 14, "#e8d870", op(.7)) for x, y in ((560, 800), (1450, 700), (200, 760))) + tufts(6, 760, 890, 50, "#4a7a34")
    b += rect(560, 730, 400, 18, "#8a6a42", 4) + rect(580, 748, 16, 100, "#6a4a30") + rect(920, 748, 16, 100, "#6a4a30") + rect(570, 640, 380, 14, "#8a6a42") + rect(570, 600, 380, 14, "#8a6a42") + rect(570, 600, 12, 130, "#8a6a42") + rect(938, 600, 12, 130, "#8a6a42")
    b += man(640, 790, 1.0, 1, coat="#4a4438", trousers="#2a2a2a", hair="#6a3a1e", style="long", wide=1.25, sit=True, arm=[(24, 70), (60, 90)], tilt=4) if False else ""
    b += man(640, 830, 1.0, 1, coat="#5a5a46", trousers="#2a2a2a", hair="#6a3a1e", style="long", wide=1.2, sit=True, arm=[(24, 70), (60, 88)], tilt=3, moust="#6a3a1e")
    b += woman(860, 830, .96, -1, dress="#f0e4e4", hair="#8a5a2a", style="long", sit=True, arm=[(30, 56), (46, 76)], tilt=6)
    b += rect(868, 588, 46, 8, "#3a4a6a", 2, 'transform="rotate(-8 890 590)"') if False else rect(800, 718, 60, 34, "#3a4a6a", 3) + rect(806, 723, 48, 22, "#f0ead8")
    b += greyhound(760, 880, 1.2, 1)
    save("25_ash_tree_bench", b)


# =============================================================== 27
def s27():
    b = rect(0, 0, W, H, "#4a3626") + "".join(line(0, k * 70 + 30, W, k * 70 + 30, "#3a281c", 4) for k in range(13)) + "".join(line(k * 200 + 40, 0, k * 200 + 40, 640, "#3a281c", 2, op(.5)) for k in range(8))
    b += vgrad(0, 640, W, 260, "#3a2418", "#1c1210")
    b += rect(0, 0, W, 900, "#0c0604", 0, op(.2))
    # window dark
    b += rect(1180, 150, 200, 240, "#1c2236") + rect(1168, 138, 224, 264, "none", 'stroke="#2a1a12" stroke-width="14"') + line(1280, 150, 1280, 390, "#2a1a12", 10) + line(1180, 270, 1380, 270, "#2a1a12", 10)
    # icon corner
    b += path("M130 100 L330 100 L330 180 Q230 240 130 180 Z", "#2a1c14") + rect(150, 120, 160, 120, "#8a6a3a", 6, 'transform="translate(0 0)"') + rect(158, 130, 144, 100, "#3a2a1a") + circ(230, 160, 24, "#d8b070") + path("M200 230 L206 188 L254 188 L260 230 Z", "#7a2a2a") + circ(230, 170, 36, "none", f'stroke="{GOLD}" stroke-width="3"')
    b += line(230, 250, 230, 290, "#c79a4a", 3) + path("M216 290 L244 290 L240 310 L220 310 Z", "#a82a2a") + glow(230, 300, 130, "#ff6a40", .6) + path("M230 296 q-6 -10 0 -16 q6 6 0 16", "#ffc873")
    # candle on a chair
    b += rect(500, 640, 160, 14, "#5a3a22") + rect(510, 654, 12, 140, "#5a3a22") + rect(640, 654, 12, 140, "#5a3a22") + rect(500, 560, 12, 90, "#5a3a22")
    b += candle(600, 640, 1.2) + glow(600, 560, 600, "#ffc873", .45)
    # bed
    b += rect(700, 590, 700, 40, "#6a4a30", 4) + rect(690, 520, 30, 300, "#5a3a22") + rect(1380, 560, 30, 260, "#5a3a22") + rect(700, 630, 700, 24, "#3a2418")
    b += path("M720 590 L720 540 Q720 520 760 520 L880 520 L880 590 Z", "#d8d0b8") + path("M730 560 Q790 524 870 546 L870 592 L730 592 Z", "#efe6d2")
    b += circ(800, 520, 42, SKIN2) + path("M762 508 C770 468 830 466 842 500 C820 492 790 494 764 520 Z", "#2a1a14") + path("M776 528 q10 6 20 0", "none", "#8a5a46", 3)
    b += path("M860 560 C960 530 1160 520 1396 550 L1396 600 L850 600 Z", "#a8a090") + path("M870 570 C990 540 1140 540 1380 560", "none", "#8a8478", 5) + path("M980 560 C1060 540 1200 556 1300 556", "none", "#c8c0b0", 4)
    b += path("M840 540 C900 540 980 536 1000 560 L990 580 L830 580 Z", "#c8c0b0")
    # old woman kneeling at the foot
    b += kneel(1450, 880, 1.3, -1, col="#5a4a5a", scarf="#d8d0bc")
    # old man at wall
    b += man(1090, 860, 1.05, 1, coat="#5a5040", trousers="#3a3a40", hair="#d0ccc4", style="bald", beard=("#d0ccc4", 40), arm=[(20, 20), (20, -38)], arm2=[(-4, 30), (12, -36)], tilt=8) if False else ""
    b += man(180, 860, 1.05, 1, coat="#5a5040", trousers="#3a3a40", hair="#d0ccc4", style="short", beard=("#d0ccc4", 40), arm=[(26, 24), (26, -36)], arm2=[(0, 26), (18, -34)], tilt=10)
    b += rect(0, 0, W, 900, "#000", 0, op(.08))
    save("27_deathbed", b)


# =============================================================== 28
def s28():
    b = sky(480, "#d8c0a0", "#f6d8a0") + circ(1240, 480, 90, "#fff0c8", op(.9)) + glow(1240, 480, 400, "#ffd890", .45)
    b += bumps(470, "#7a8a5a", 21, 12, 60, 120) + rect(0, 500, W, 400, "#728a56")
    b += "".join(birch(x, 520, h, i + 4, leaf=("#a8a860", "#b8b868", "#98a050"), fol=1.2) for i, (x, h) in enumerate(((1450, 460), (1540, 360), (80, 400), (170, 330))))
    r = R(2)
    for x, y, a in ((300, 640, -8), (420, 600, 10), (1100, 600, -6), (1240, 640, 7), (1350, 610, -12), (240, 580, 4), (1180, 560, 8)):
        b += rot(rect(x - 6, y - 110, 12, 110, "#8a8478") + rect(x - 36, y - 84, 72, 11, "#8a8478"), a, x, y)
    # fenced grave
    b += rect(560, 600, 560, 14, "#5a4a3a") + "".join(rect(560 + k * 46, 530, 10, 84, "#5a4a3a") + path(f"M{560+k*46-1} 530 l6 -14 l6 14 Z", "#5a4a3a") for k in range(13)) + rect(560, 556, 560, 8, "#5a4a3a")
    b += ell(840, 700, 300, 60, "#6a5a3a") + ell(840, 696, 270, 44, "#7a6a46")
    for x in (640, 1040):
        b += path(f"M{x-8} 660 L{x} 380 L{x+8} 660 Z", "#4a3a2a") + "".join(path(f"M{x} {420+k*40} l{-70+k*6} {60} l{70-k*6} 0 Z".replace("l-", "l-"), "#2e5a3a") for k in range(5)) + "".join(path(f"M{x-60+k*8} {430+k*40+40} L{x+60-k*8} {430+k*40+40} L{x} {400+k*40} Z", "#2e5a3a") for k in range(5))
    b += "".join(circ(r.uniform(700, 980), r.uniform(676, 710), 7, r.choice(["#e8e0e0", "#d8a0c0", "#e8c850", "#c85a4a"])) for _ in range(26))
    b += rect(822, 440, 14, 160, "#5a4a3a") + rect(790, 480, 80, 12, "#5a4a3a")
    b += path("M846 440 q12 -12 24 0 q-6 8 -24 0 Z", "#3a3430") + circ(870, 436, 8, "#3a3430") + path("M878 436 l12 2 l-12 4 Z", OCHRE) + path("M846 446 l-18 8 l20 0 Z", "#3a3430")
    b += kneel(640, 830, 1.35, 1, col="#4a4a5a", scarf="#d8d0bc", lean=1) + kneel(1060, 830, 1.35, -1, col="#5a5040", hair="#d0ccc4", man_=True, lean=1)
    b += rect(0, 0, W, H, "#e8a060", 0, op(.07))
    save("28_cemetery", b)


# =============================================================== covers
def cover(ru):
    S = 3000; b = ""
    i = _id(); b += f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#171c3a"/><stop offset=".35" stop-color="#3a3a66"/><stop offset=".58" stop-color="#b8786a"/><stop offset=".72" stop-color="#e8a868"/><stop offset="1" stop-color="#1e3026"/></linearGradient></defs><rect width="{S}" height="{S}" fill="url(#{i})"/>'
    r = R(12); b += "".join(circ(r.uniform(0, S), r.uniform(0, 1000), r.uniform(1.5, 4), "#f4e6c8", op(f"{r.uniform(.4,.9):.2f}")) for _ in range(70))
    # hills
    b += bumps(1900, "#4a5a48", 31, 10, 150, 300, S) + bumps(2030, "#34483a", 32, 9, 160, 280, S)
    b += rect(0, 2060, S, 940, "#2c4234")
    # birch grove left
    for i, (x, h) in enumerate(((160, 1100), (400, 900), (620, 1000), (820, 780), (80, 800))):
        b += birch(x, 2300 + (i % 3) * 40, h, i + 3, leaf=("#4a6a44", "#587a4e", "#3e5a3a"), lean=(-20, 16)[i % 2], fol=1.6)
    # manor
    b += manor(2050, 2250, 2.3, True, wall_="#c8b48a", roof="#3e5a48")
    for x in (1420, 2750): b += birch(x, 2300, 860, x, leaf=("#4a6a44", "#587a4e", "#3e5a3a"), fol=1.6)
    b += glow(2050, 2150, 900, "#ffc873", .2)
    # road
    b += path("M2050 2262 L2150 2262 C2400 2500 2100 2700 2600 3000 L-200 3000 C700 2800 1200 2600 1900 2262 Z", "#8a7050") + path("M2050 2262 L2150 2262 C2300 2480 2000 2700 2400 3000 L900 3000 C1300 2800 1700 2600 1990 2262 Z", "#a88a5e", op(.6))
    b += tarantass(1700, 2780, 1.7, 1, pax=(("#3a3f55", ""), ("#5a6a4a", "")))
    b += figure_tiny(1960, 2250, 2.2, "#2a2226") + figure_tiny(2080, 2250, 2.0, "#5a3a4a")
    b += rect(0, 2880, S, 120, "#1a2a20", 0, op(.4))
    A, T = ("ИВАН ТУРГЕНЕВ", ["Отцы", "и дети"]) if ru else ("IVAN TURGENEV", ["Fathers", "and Sons"])
    fs = 330 if ru else 330
    b += f'<text x="1500" y="330" text-anchor="middle" font-family="Georgia, serif" font-size="92" letter-spacing="30" fill="#e3c27a">{A}</text>'
    for k, ln in enumerate(T):
        b += f'<text x="1500" y="{640 + k*(fs+10)}" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="{fs}" fill="#f1e6cc">{ln}</text>'
    yy = 640 + (len(T) - 1) * (fs + 10) + 90
    b += f'<rect x="1200" y="{yy}" width="600" height="8" fill="#e3c27a"/><rect x="1330" y="{yy+30}" width="340" height="5" fill="#e3c27a"/>'
    save("cover_ru" if ru else "cover", b, S, S)


for f in (s01, s03, s05, s07, s09, s10, s11, s13, s14, s16, s18, s20, s24, s25, s27, s28): f()
cover(False); cover(True)

ALT = {
 "cover": "Cover: a country manor with a veranda at summer dusk, a birch grove, and a tarantass with two young men coming up the road; title Fathers and Sons by Ivan Turgenev.",
 "cover_ru": "Cover: a country manor with a veranda at summer dusk, a birch grove, and a tarantass with two young men coming up the road; Russian title Otcy i deti by Ivan Turgenev.",
 "01_posting_house": "On the verandah of a posting-house a landowner in a dusty jacket and a young servant look down the high road, where a tarantass raises dust far away (May 1859).",
 "03_road_to_marino": "A spring road through poor small fields, a gully, an old birch grove and a village of leaning huts; a tarantass carries two young men and a father, larks above.",
 "05_frogs_at_the_pond": "Morning at a reedy pond: a tall young man in a long loose coat bends to catch frogs while two barefoot peasant boys follow with a jar; manor and dovecote far off.",
 "07_pavel_study": "In an English-style study an elegant gentleman in a dressing-gown sits very upright with a cane, among a leather sofa, bookcase, a stand of pistols and canes, a bronze bust and the portrait of a veiled woman.",
 "09_arbour_and_baby": "A vine-covered arbour in sunshine: a young mother in a plain dress holds a baby on her knee while a tall student and a boyish young man stand outside among lilacs and an old oak.",
 "10_samovar_dispute": "Evening tea on a veranda around a glowing samovar: a stiff elegant older man with a cane, a gentle middle-aged man, and two young men, one sprawling in a wicker chair.",
 "11_arbour_at_dusk": "A middle-aged landowner sits alone in a garden arbour at dusk with a book on his knee, the first stars above and a lit window of the manor far behind.",
 "13_kukshina_room": "The untidy room of a provincial woman who thinks herself advanced: smoke, books and papers on the chairs, a samovar and champagne bottle on the table, a cat, and several guests.",
 "14_governors_ball": "A ball in a provincial governor's hall under chandeliers: a slender dark-haired woman in a pale dress dances a quadrille while two young men in plain frock coats watch from the wall.",
 "16_nikolskoe_manor": "A grand country house with a terrace, a yellow church with a green roof, a lake and a lime avenue; in the open window a young woman plays the grand piano beside a girl.",
 "18_night_study": "A lamp-lit library at night: a serene woman in a dark dress stands at the window while a tall young man in a long coat waits stiffly near the door.",
 "20_parents_house": "A small poor wooden manor in the steppe: a tall thin old man in an old military tunic and a small round old woman in a mobcap wait on the sagging porch as a tarantass arrives; hens in the yard.",
 "24_duel_grove": "A birch grove at dawn in mist and low sun; two distant dark figures, a second and a coachman with a carriage stand small and still.",
 "25_ash_tree_bench": "A bench in the shade of a tall ash tree in a sunlit garden: a young man and a girl with a book of Heine on her lap, a greyhound curled at their feet.",
 "27_deathbed": "A dim peasant room: a young man lies in a narrow bed, a candle on a chair, a red icon-lamp in the corner, an old woman kneeling at the foot and an old man at the wall with his face in his hands.",
 "28_cemetery": "A small village cemetery in evening light: leaning grey crosses, a fenced grave with two young spruces and flowers, two very old people kneeling and holding each other, a bird singing.",
}
json.dump(ALT, open("art/alt.json", "w"), ensure_ascii=False, indent=1)

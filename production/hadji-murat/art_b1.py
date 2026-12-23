#!/usr/bin/env python3
"""Block 1 of Hadji Murat: the introduction (the thistle), chapters I (Makhket), II (the secret in the forest), III (the Vorontsovs' card table)."""
import math
import artlib
from artlib import *
from hmlib import *


# ---------------------------------------------------------------- local helpers
def dsit(t): return 140 * t - 100


def L(coat, beard=None, hat="#6a6560", hair="#5a3a22", wide=1.0, tall=.98, trousers="#2a2220", moust=None, gaz=True, style="short"):
    kw = dict(coat=coat, trousers=trousers, hair=hair, style=style, wide=wide, tall=tall)
    if beard: kw["beard"] = beard
    if moust: kw["moust"] = moust
    ex = (gazyrs(tall) if gaz else "") + papakha(tall, hat)
    return kw, ex


HADJI = L("#3b2c24", ("#7a4a2a", 34), "#6a6560")
ELDAR = L("#1c1816", None, "#2a2724", hair="#2a1c14", tall=.94, wide=.95)
SADO = L("#4a3c30", ("#2a1e16", 18), "#5a544e", hair="#2a1e16", tall=1.0)
OLDM = L("#4a4238", ("#e0ded6", 52), "#8a847c", tall=.94, gaz=False)
BATA = L("#34302c", ("#2a1e16", 22), "#4a4642", wide=1.1, tall=.95)
SOL = (dict(coat="#8a8478", trousers="#6a665c", hair="#6a4a2a", style="short", moust="#6a4a2a", wide=1.0, tall=1.0),
       rect(-12, -258, 5, 90, "#e6e1d0") + rect(6, -258, 5, 90, "#e6e1d0") + forage_cap(1.0, "#7a7468", "#5a5e50"))
_epa = lambda t: rect(-32, -262 * t + 4, 18, 7, "#cfd4d8") + rect(18, -262 * t + 4, 18, 7, "#cfd4d8")
POLT = (dict(coat="#2a3a52", trousers="#25282c", hair="#1c1410", style="short", moust="#1c1410", wide=.92, tall=1.0), _epa(1.0))
ADJ = (dict(coat="#2e4034", trousers="#25282c", hair="#8a6a3a", style="short", moust="#8a6a3a", wide=.9, tall=1.0), _epa(1.0))
_vsh = -262 * 1.02
VOR = (dict(coat="#2c3a30", trousers="#1e2428", hair="#e8e6e0", style="short", moust="#e8e6e0", wide=.82, tall=1.02),
       rect(-34, _vsh + 6, 20, 8, GOLD) + rect(20, _vsh + 6, 20, 8, GOLD) + circ(10, _vsh + 52, 9, GOLD) + circ(-8, _vsh + 62, 6, "#c8d0e0"))
TIKH = (dict(coat="#5a4a40", trousers="#25282c", hair="#6a4a2a", style="short", moust="#6a4a2a", wide=1.0, tall=1.0), "")
VAVILO = (dict(coat="#a8483a", trousers="#3a3430", hair="#8a5a30", style="short", wide=1.0, tall=.98), "")
VASILY = (dict(coat="#2a2a34", trousers="#1e1c24", hair="#6a4a2a", style="short", moust="#6a4a2a", wide=.95, tall=1.0, shirt="#f4f0e4"), "")
NARR = (dict(coat="#6a7064", trousers="#3a3a34", hair="#5a3a22", style="short", beard=("#5a3a22", 26), wide=1.0, tall=1.0),
        ell(4, -322, 52, 10, "#d8c27a") + ell(4, -336, 30, 18, "#d8c27a") + rect(-26, -338, 60, 8, "#6a4a2a"))


def stand(who, x, y, s=1.0, flip=1, **k):
    kw, ex = who
    return man(x, y, s, flip, **{**kw, **k}) + g(ex, x, y, s, flip)


def sitp(who, x, y, s=1.0, flip=1, mound=True, **k):
    kw, ex = who
    t = kw.get("tall", 1.0)
    b = man(x, y, s, flip, **{**kw, "sit": True, **k})
    if mound:
        b += g(path("M-46 -116 C-20 -142 60 -134 98 -94 C132 -60 128 -6 104 0 L-52 0 Z", kw["coat"]) + path("M10 -120 C40 -80 60 -40 70 -4", "none", "#00000030", 4), x, y, s, flip)
    return b + g(g(ex, 0, dsit(t)), x, y, s, flip)


def shade(x, y, rx, o=.3): return ell(x, y, rx, rx * .1, "#000", op(o))


def sheep(x, y, s=1.0, flip=1):
    return g(ell(0, -34, 34, 22, "#e6e0d2") + circ(32, -44, 12, "#3a2e26") + rect(-18, -16, 6, 16, "#3a2e26") + rect(14, -16, 6, 16, "#3a2e26"), x, y, s, flip)


def cow(x, y, s=1.0, flip=1, col="#6a4630"):
    return g(ell(0, -80, 70, 38, col) + ell(70, -90, 26, 20, col) + path("M84 -108 l8 -16 M64 -108 l-4 -16", "none", "#e0d8c0", 4) + rect(-46, -50, 12, 50, col) + rect(34, -50, 12, 50, col)
             + path("M-70 -90 Q-90 -60 -84 -30", "none", col, 6), x, y, s, flip)


def rifle(x, y, ln=330, lean=.07, bayonet=True):
    ex, ey = x + lean * ln, y - ln
    b = line(x, y, x + lean * ln * .45, y - ln * .45, "#6a4a2a", 11) + line(x + lean * ln * .45, y - ln * .45, ex, ey, "#3a3a3e", 5)
    if bayonet:
        b += line(ex, ey, ex + lean * 90, ey - 90, "#c8ced4", 4)
    return b


def bare_tree(x, base, h, seed=1, col="#12161c", w=26):
    r = R(seed)
    out = path(f"M{x-w/2:.0f} {base} L{x-w*.3:.0f} {base-h*.6:.0f} L{x+w*.3:.0f} {base-h*.6:.0f} L{x+w/2:.0f} {base} Z", col)
    acc = []

    def br(px, py, ang, ln, wd, d):
        qx, qy = px + math.cos(ang) * ln, py - math.sin(ang) * ln
        acc.append(line(px, py, qx, qy, col, wd))
        if d > 0:
            for da in (-r.uniform(.3, .75), r.uniform(.3, .75)):
                br(qx, qy, ang + da, ln * r.uniform(.62, .8), max(wd * .66, 2), d - 1)
    br(x, base - h * .58, math.pi / 2 + .05, h * .3, w * .34, 5)
    br(x, base - h * .42, math.pi / 2 + .7, h * .26, w * .26, 4)
    br(x, base - h * .46, math.pi / 2 - .7, h * .26, w * .26, 4)
    return out + "".join(acc)


def star_field(seed=7, n=70, y1=520, o=1.0):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, y1), r.uniform(1.2, 3), "#f4ecd8", op(f"{r.uniform(.5, 1) * o:.2f}")) for _ in range(n))


def spiky_leaf(x, y, ang, ln, col, w=26):
    ca, sa = math.cos(ang), -math.sin(ang)
    pts, back = [], []
    n = 7
    for i in range(n + 1):
        t = i / n
        wd = w * math.sin(math.pi * t) ** .8 * (1.3 if i % 2 else .7)
        px, py = x + ca * ln * t, y + sa * ln * t
        nx, ny = -sa, ca
        pts.append((px + nx * wd, py + ny * wd))
        back.append((px - nx * wd, py - ny * wd))
    allp = pts + back[::-1]
    return path("M" + " L".join(f"{a:.0f} {b:.0f}" for a, b in allp) + " Z", col)


def thistle_head(x, y, r, col, calyx="#5a7a4a"):
    b = ""
    for k in range(-6, 7):
        a = math.pi / 2 + k * .17
        b += line(x + k * r * .07, y, x + math.cos(a) * r * 1.15, y - math.sin(a) * r * 1.15, col, max(4, r * .11))
    b += ell(x, y + r * .08, r * .62, r * .26, col)
    b += ell(x, y + r * .42, r * .92, r * .66, calyx)
    for k in range(-4, 5):
        b += path(f"M{x+k*r*.2:.0f} {y+r*.2:.0f} l{k*2:.0f} {r*.2:.0f}", "none", "#3a4e2c", 3)
    return b


def thistle(x, y, s=1.0, state="bloom"):
    b = ""
    if state == "bloom":
        stem, leaf = "#4e6a3a", "#5a7a4a"
        for ang, ln in ((.35, 150), (-.5, 160), (.1, 120)):
            b += spiky_leaf(0, -20, math.pi / 2 + ang * 1.6, ln, leaf, 30)
        b += path("M0 0 C4 -120 -4 -220 0 -300", "none", stem, 14) + path("M0 -140 C60 -180 90 -230 100 -290", "none", stem, 11) + path("M0 -120 C-60 -170 -80 -220 -96 -270", "none", stem, 11)
        for (cx, cy, r) in ((0, -318, 52), (104, -312, 44), (-100, -290, 42)):
            b += thistle_head(cx, cy, r, "#b0286a", "#5a7a4a")
        b += ell(112, -352, 14, 10, "#2a2218") + ell(106, -350, 10, 9, "#e8b830") + ell(126, -360, 12, 6, "#e8f0f8", op(.7))
    else:
        stem, leaf = "#6a5e3a", "#6a5e40"
        b += spiky_leaf(0, -20, math.pi / 2 + .5, 140, leaf, 28) + spiky_leaf(0, -20, math.pi / 2 - .6, 150, leaf, 28) + spiky_leaf(0, -50, math.pi / 2 + .1, 120, leaf, 22)
        b += path("M-6 0 C-10 -60 -30 -110 -52 -150", "none", stem, 15)
        b += "".join(line(-52, -150, -52 + dx, -150 - dy, "#8a7a4a", 3) for dx, dy in ((-10, 24), (4, 28), (14, 20), (-4, 30)))
        b += path("M0 0 C10 -90 4 -170 20 -230", "none", stem, 13) + path("M20 -230 C40 -250 70 -240 90 -200", "none", stem, 11)
        b += path("M6 0 C40 -100 70 -170 66 -250", "none", stem, 13)
        b += thistle_head(70, -266, 44, "#2a1a24", "#4e5a38")
        b += g(thistle_head(0, 0, 40, "#2a1a24", "#4e5a38"), 94, -196, 1.0, 1, 'transform-box="fill-box"') if False else ""
        b += g(g(thistle_head(0, 0, 40, "#2a1a24", "#4e5a38"), 0, 0, 1, 1), 90, -176, 1, 1)
        for (px, py, rx) in ((-6, -8, 40), (30, -6, 30), (-30, -4, 22)):
            b += ell(px, py, rx, 7, "#3a2a1c", op(.8))
    return g(b, x, y, s)


def flower(x, y, r, kind, stem=True, seed=0):
    b = ""
    if stem:
        b += line(x, y, x + (seed % 5 - 2) * 3, y + r * 3.2, "#4e6a3a", 3)
    if kind == "daisy":
        for k in range(9):
            a = k * math.pi * 2 / 9
            b += ell(x + math.cos(a) * r * .78, y + math.sin(a) * r * .78, r * .52, r * .2, "#fbf8ee").replace("<ellipse", f'<ellipse transform="rotate({a*57.3:.0f} {x+math.cos(a)*r*.78:.1f} {y+math.sin(a)*r*.78:.1f})"')
        b += circ(x, y, r * .42, "#f2c030")
    elif kind == "corn":
        for k in range(8):
            a = k * math.pi / 4
            b += circ(x + math.cos(a) * r * .55, y + math.sin(a) * r * .55, r * .3, "#3f66c8")
        b += circ(x, y, r * .26, "#27409a")
    elif kind == "clover":
        b += circ(x, y, r * .8, "#d8788e") + circ(x - r * .3, y - r * .2, r * .3, "#ec9aae") + circ(x + r * .3, y + r * .1, r * .3, "#c85a78")
    elif kind == "yellow":
        for k in range(4):
            a = k * math.pi / 2 + .4
            b += circ(x + math.cos(a) * r * .5, y + math.sin(a) * r * .5, r * .45, "#e8c020")
        b += circ(x, y, r * .3, "#c89a10")
    elif kind == "white":
        b += circ(x, y, r * .7, "#f4f0e4") + circ(x, y, r * .3, "#e8d070")
    elif kind == "bell":
        b += path(f"M{x-r*.6:.0f} {y-r*.4:.0f} Q{x:.0f} {y-r*1.2:.0f} {x+r*.6:.0f} {y-r*.4:.0f} L{x+r*.8:.0f} {y+r*.6:.0f} L{x-r*.8:.0f} {y+r*.6:.0f} Z", "#b8a0d8")
    return b


KINDS = ["daisy", "corn", "clover", "yellow", "white", "bell", "daisy", "corn"]


def meadow_flowers(seed, n, y0, y1, rmin=10, rmax=22):
    r = R(seed)
    out = ""
    pts = sorted(((r.uniform(0, W), r.uniform(y0, y1)) for _ in range(n)), key=lambda p: p[1])
    for i, (x, y) in enumerate(pts):
        k = (y - y0) / max(1, y1 - y0)
        out += flower(x, y, rmin + (rmax - rmin) * k, r.choice(KINDS), True, i)
    return out


def bouquet_at(x, y, s=1.0, seed=3):
    r = R(seed)
    b = ""
    for i in range(16):
        a = r.uniform(-.9, .9)
        ln = r.uniform(60, 100)
        fx, fy = x + math.sin(a) * ln * s, y - math.cos(a) * ln * s
        b += line(x, y, fx, fy, "#4e6a3a", 3)
    for i in range(16):
        a = r.uniform(-.9, .9)
        ln = r.uniform(60, 100)
        fx, fy = x + math.sin(a) * ln * s, y - math.cos(a) * ln * s
        b += flower(fx, fy, 14 * s, r.choice(KINDS), False)
    return b


def cushions(x, y, w=260, cols=("#a8483a", "#3a4a6a", "#8a6a34")):
    return rect(x, y - 38, w, 44, cols[0], 16) + rect(x + 16, y - 70, w * .7, 40, cols[1], 16) + rect(x + w * .3, y - 54, w * .6, 30, cols[2], 14, op(.9))


def basin(x, y, r=80):
    return circ(x, y, r, "#b87a3a") + circ(x, y, r * .82, "#d9a050") + circ(x, y, r * .5, "#b87a3a") + circ(x, y, r * .12, "#8a5a28")


def wall_weapons(x, y):
    b = basin(x, y + 20, 74) + basin(x + 250, y + 20, 74)
    b += line(x + 125, y - 70, x + 125, y + 250, "#6a4a2a", 12) + line(x + 125, y - 70, x + 125, y + 30, "#3a3a3e", 6)
    b += path(f"M{x+60} {y+40} L{x+190} {y+210}", "none", "#cfd4d8", 7) + rect(x + 44, y + 30, 24, 14, "#5a3a22", 4)
    b += g(kinzhal_on_wall(0, 0), x + 20, y + 120, .9)
    return b


def table_low(x, y, rx=300, ry=44):
    return ell(x, y + 40, rx * .96, ry * .9, "#00000040") + rect(x - 24, y, 48, 100, "#4a2e1c") + ell(x, y, rx, ry, "#8a5a32") + ell(x, y - 6, rx * .94, ry * .86, "#b98350")


def night_tint(o=.3, col="#0a1228"):
    return rect(0, 0, W, H, col, 0, op(o))


# ================================================================ chapter 0
def p101():
    b = sky("day") + glow(1250, 150, 380, "#fff2c0", .55)
    b += hill(430, "#9ab08a", 3, 16) + hill(478, "#86a070", 4, 20)
    b += hill(520, "#c8b266", 6, 8) + tufts(7, 540, 640, 120, "#a8924a") + hill(640, "#b5c06c", 8, 10)
    for i, (hx, hy, hs) in enumerate(((260, 640, .8), (520, 668, 1.0), (960, 650, .85), (1380, 662, .95))):
        b += g(path("M-64 0 Q-54 -96 0 -128 Q54 -96 64 0 Z", "#cdb870") + path("M-30 -20 Q0 -30 26 -18", "none", "#a8924a", 4), hx, hy, hs)
    b += hill(700, "#6f9a52", 9, 12) + tufts(5, 700, 800, 70, "#4e7a3a")
    b += meadow_flowers(12, 120, 700, 880, 10, 24)
    b += shade(560, 790, 80) + stand(NARR, 560, 792, 1.15, 1, arm=[(34, 40), (62, 6)])
    b += bouquet_at(560 + 62 * 1.15, 792 + (-262 + 6) * 1.15, 1.0, 5)
    b += thistle(1230, 812, 1.45, "bloom")
    return b


def p102():
    b = vgrad(0, 0, W, 470, "#cfc6b0", "#ece0c4") + glow(1100, 380, 500, "#fff0cc", .5)
    b += hill(440, "#8a8a70", 4, 10)
    b += vgrad(0, 440, W, 470, "#46382c", "#150f0b")
    for k in range(-14, 15):
        b += line(860 + k * 14, 442, 860 + k * 130, H, "#00000066", 4 + abs(k) * .3) + line(868 + k * 14, 442, 868 + k * 136 + 28, H, "#6a5242", 2, op(.5))
    b += path("M840 442 L880 442 L1060 900 L560 900 Z", "#8a7260") + path("M860 442 L876 442 L930 900 L760 900 Z", "#a48a74", e=op(.6))
    b += shade(1000, 520, 20, .3) + stand(NARR, 930, 560, .34, 1, arm=[(14, 66), (22, 116)])
    b += thistle(1180, 820, 1.7, "torn")
    return b


# ================================================================ chapter I
def p103():
    b = sky("dusk") + glow(600, 560, 600, "#f4a868", .45) + star_field(5, 22, 260, .8)
    b += mountains(560, ("#7a6a8c", "#5a527a", "#3c3a5c"), 2, True, 170)
    b += vgrad(0, 600, W, 300, "#6a5444", "#2a2018")
    b += aul(1120, 700, .95, True, 3, 6)
    for k in range(5):
        b += smoke(840 + k * 120, 560 - (k % 2) * 40, 5, k, "#c8b8c0", .4)
    b += path("M-40 900 L-40 700 C300 640 640 650 1000 700 L1100 900 Z", "#7a6450") + path("M0 760 C400 720 700 740 1060 790", "none", "#5a4838", 18, op(.5))
    for (sx, sy, ss, fl) in ((1160, 806, .8, -1), (1230, 790, .75, -1), (1300, 812, .85, -1), (1380, 800, .8, -1)):
        b += sheep(sx, sy, ss, fl)
    b += cow(1480, 790, .75, -1)
    b += shade(240, 782, 150) + rider(240, 780, 1.1, 1, eldar, "#6a3a24")
    b += shade(640, 796, 180) + rider(640, 796, 1.2, 1, hadji, "#3a2a22")
    return b + night_tint(.12, "#201030")


def saklya_base(col="#8a7a64"):
    return saklya_wall(640, col) + rect(0, 640, W, 14, "#00000040")


def p104():
    b = saklya_base()
    b += carpet_wall(480, 130, 300, 220) + wall_weapons(900, 170)
    b += hearth(170, 640, 1.0, True) + glow(170, 540, 520, "#ff9a3a", .35)
    b += ell(700, 770, 520, 74, "#6a2a2a", op(.55)) + ell(700, 770, 430, 56, "#3a4a6a", op(.35))
    b += hut_door(1470, 650, 1.25) + g(boy(0, 0, 1.0, -1), 1460, 810, 1.0)
    b += shade(500, 790, 190) + cushions(330, 790, 300) + sitp(HADJI, 470, 790, 1.22, 1, arm=[(20, 40), (46, 90)]) + g(path("M-44 -246 C-60 -200 -62 -120 -52 -70 L-30 -90 L-30 -240 Z", "#14100e"), 470, 790, 1.22 * .98, 1)
    b += shade(1000, 790, 150) + sitp(OLDM, 1000, 790, 1.12, -1, arm=[(30, 30), (54, 4)], arm2=[(30, 36), (52, 8)])
    b += mountain_woman(260, 700, .95, 1, dress="#b04a3a", arm=[(30, 60), (64, 84)])
    b += glow(470, 520, 500, "#ffb860", .18)
    return b


def p105():
    b = saklya_base("#76664f")
    b += carpet_wall(160, 120, 300, 200) + wall_weapons(560, 150)
    b += hearth(1380, 640, 1.1, True) + glow(1380, 520, 620, "#ff9a3a", .4)
    b += ell(760, 770, 640, 70, "#6a2a2a", op(.5))
    b += shade(190, 770, 120) + sitp(ELDAR, 190, 770, 1.1, 1, arm=[(10, 60), (30, 100)])
    b += shade(470, 800, 190) + cushions(300, 800, 300) + sitp(HADJI, 450, 800, 1.3, 1, arm=[(24, 36), (60, 56)])
    b += shade(930, 800, 150) + sitp(SADO, 940, 800, 1.3, -1, arm=[(30, 30), (66, 40)], arm2=[(22, 50), (40, 90)])
    b += shade(1190, 810, 90) + stand(BATA, 1190, 812, 1.28, -1, arm=[(24, 40), (34, 34)])
    return b + glow(800, 600, 700, "#ffb860", .12)


def food_table(x, y, rx=230):
    b = table_low(x, y, rx, 40)
    b += plate(x - rx * .45, y - 4, "#b8602c", .8) + plate(x + rx * .2, y - 2, "#c89048", .8)
    b += ell(x - rx * .1, y - 14, 28, 10, "#e0a030") + ell(x - rx * .1, y - 22, 20, 7, "#f4c850") + ell(x + rx * .5, y - 8, 36, 8, "#d8b070")
    b += cup(x + rx * .02, y - 6, .9) + cup(x + rx * .6, y - 12, .8)
    return b


def p106():
    b = saklya_base("#80705a")
    b += carpet_wall(380, 120, 340, 220) + wall_weapons(1000, 150)
    b += hearth(140, 640, .95, True) + glow(140, 540, 520, "#ff9a3a", .3)
    b += ell(800, 780, 640, 66, "#6a2a2a", op(.5))
    b += lamp(800, 640, .9, "#c8603c", True) if False else ""
    b += mountain_woman(820, 700, 1.02, 1, dress="#b04a3a", arm=[(30, 50), (60, 70)])
    b += woman(1130, 720, .9, -1, dress="#b04a3a", hair="#2a1c14", style="bun", arm=[(24, 54), (52, 74)])
    b += shade(220, 770, 100) + sitp(ELDAR, 170, 770, 1.05, 1)
    b += shade(400, 800, 190) + cushions(240, 800, 300) + sitp(HADJI, 390, 800, 1.3, 1, arm=[(44, 28), (98, 20)])
    b += rect(390 + 98 * 1.3 - 12, 800 + (-262 + 20) * 1.3 - 14, 34, 24, "#f4f0e4", 2)
    b += food_table(800, 760, 220)
    b += shade(1230, 800, 150) + sitp(SADO, 1230, 800, 1.3, -1, arm=[(34, 30), (86, 34)], arm2=[(10, 60), (30, 96)])
    return b + glow(800, 640, 700, "#ffb860", .12)


def p107():
    b = saklya_wall(640, "#7a6a54") + rect(0, 640, W, 14, "#00000040")
    for k in range(5):
        b += rect(980 + k * 30, 90, 22, 380, "#5a4630", 2) + line(980 + k * 30, 110, 980 + k * 30, 440, "#3a2a1c", 2)
    b += rect(960, 70, 180, 24, "#3a2a1e") + rect(960, 470, 180, 24, "#3a2a1e") + line(960, 280, 1140, 280, "#2a1c12", 8)
    b += carpet_wall(180, 130, 300, 210) + hearth(660, 640, 1.0, True) + glow(660, 520, 560, "#ff9a3a", .32)
    b += ell(800, 800, 700, 70, "#6a2a2a", op(.55))
    b += shade(110, 790, 90) + sitp(OLDM, 100, 790, 1.0, 1, arm=[(10, 60), (30, 100)])
    b += shade(450, 810, 200) + cushions(260, 810, 320) + sitp(SADO, 430, 810, 1.5, 1, arm=[(18, 44), (30, 36)], arm2=[(20, 60), (24, 36)])
    b += food_table(820, 770, 180)
    b += shade(1170, 810, 190) + sitp(HADJI, 1180, 810, 1.5, -1, arm=[(34, 22), (68, -14)])
    b += stand(ELDAR, 1450, 800, 1.2, -1, arm=[(30, 50), (58, 84)]) + basin(1450 - 58 * 1.2, 800 + (-262 + 84) * 1.2 + 20, 38) + path(f"M{1450-86} {800-190} l20 -40 l8 0 l8 40 z", "#c89a50")
    return b + glow(800, 640, 700, "#ffb860", .1)


# ================================================================ chapter II
def forest_floor(y0=560, col1="#2c332c", col2="#0e120e"):
    return vgrad(0, y0, W, H - y0, col1, col2) + tufts(4, y0 + 30, 820, 40, "#3a463a")


def p108():
    b = vgrad(0, 0, W, H, "#0a0e1c", "#1c2540") + star_field(11, 90, 520)
    b += forest_floor(600)
    for i, (tx, th, w) in enumerate(((90, 760, 40), (360, 820, 34), (770, 700, 28), (1230, 790, 38), (1500, 740, 34))):
        b += bare_tree(tx, 700 + (i % 2) * 40, th, i + 3, "#0b0f14", w)
    b += night_tint(.08)
    b += rifle(430, 790, 330, .06) + rifle(470, 800, 320, -.05) + rifle(1190, 790, 330, .06)
    b += shade(600, 800, 90) + stand(SOL, 600, 800, 1.15, 1, arm=[(22, 34), (46, 14)], arm2=[(10, 60), (20, 100)])
    b += shade(900, 800, 110) + sitp(SOL, 900, 800, 1.1, -1, arm=[(34, 50), (56, 100)], arm2=[(10, 56), (30, 100)])
    b += shade(1060, 800, 110) + sitp(SOL, 1090, 800, 1.05, -1, coat="#80796c")
    b += shade(280, 800, 90) + stand(SOL, 280, 800, 1.1, 1)
    b += glow(900 - 56 * 1.1, 800 + (-222 + 100) * 1.1, 140, "#ff9a3a", .85) + circ(900 - 56 * 1.1, 800 + (-222 + 100) * 1.1, 6, "#ffe090")
    return b


def p109():
    b = vgrad(0, 0, W, H, "#0c1020", "#232c4a") + star_field(19, 110, 560)
    b += path("M-40 640 L200 560 L420 610 L640 560 L900 620 L1200 590 L1640 640 L1640 900 L-40 900 Z", "#101420")
    for jx, js in ((130, 1.0), (240, .85), (330, .8)):
        b += g(path("M0 0 L-6 -40 L-18 -52 L-6 -50 L10 -44 L34 -48 L40 -30 L36 0 L26 -22 L10 0 Z", "#05070c"), jx, 570, js)
    b += forest_floor(640)
    b += bare_tree(1260, 760, 900, 4, "#080b10", 70)
    b += bare_tree(120, 720, 640, 8, "#0b0f14", 30) + bare_tree(640, 700, 560, 9, "#0b0f14", 26)
    b += night_tint(.08)
    b += shade(1130, 800, 120) + sitp(SOL, 1130, 800, 1.12, -1, arm=[(20, 50), (-10, 90)])
    b += shade(900, 800, 110) + sitp(SOL, 880, 800, 1.1, -1, arm=[(30, 40), (56, 10)])
    b += shade(560, 800, 110) + sitp(SOL, 560, 800, 1.12, 1, arm=[(34, 20), (64, -10)], arm2=[(16, 50), (40, 80)])
    b += shade(280, 800, 90) + stand(SOL, 250, 800, 1.1, 1, arm=[(20, 50), (30, 96)])
    b += rifle(1020, 800, 320, .07) + rifle(380, 800, 320, .06)
    b += glow(880 + 56 * 1.1 * -1 + 0, 800 + (-222 + 10) * 1.1, 150, "#ff9a3a", .8) + circ(880 - 58 * 1.1 + 0, 800 + (-222 + 12) * 1.1, 5, "#ffe090")
    return b


def p110():
    b = vgrad(0, 0, W, H, "#10162c", "#566680") + star_field(23, 40, 300, .8)
    b += glow(800, 470, 700, "#d8b090", .38)
    b += path("M-40 480 L300 440 L600 470 L900 430 L1200 466 L1640 440 L1640 900 L-40 900 Z", "#1c2438")
    b += vgrad(0, 540, W, 360, "#2c3a3a", "#10181a")
    b += path("M560 900 C700 780 780 680 840 560 C900 520 960 520 1000 540 C980 620 1020 720 1180 900 Z", "#6a7480") + path("M740 900 C780 780 840 640 880 560", "none", "#8a94a0", 6, op(.4))
    for i, (tx, th, w) in enumerate(((60, 660, 36), (300, 580, 30), (1500, 720, 38), (1280, 600, 30), (130, 480, 22))):
        b += bare_tree(tx, 700 + (i % 2) * 50, th, i + 20, "#0a0f16", w)
    b += night_tint(.1)
    b += shade(250, 800, 110) + stand(ELDAR, 230, 800, 1.2, 1, arm=[(10, 60), (30, 100)])
    b += shade(450, 802, 110) + stand(BATA, 450, 804, 1.15, 1, arm=[(24, 40), (34, 34)])
    b += shade(1000, 800, 110) + stand(SOL, 1000, 802, 1.15, -1, arm=[(34, 30), (62, -10)], arm2=[(-4, 40), (-8, 86)]) + rifle(1000 - 56, 800, 320, .0, True)
    b += shade(1200, 800, 100) + stand(SOL, 1200, 802, 1.1, -1) + rifle(1200 - 70, 800, 310, .0, True)
    b += shade(1370, 800, 100) + stand(SOL, 1370, 802, 1.1, -1)
    return b


# ================================================================ chapter III
def curtains(x0, x1):
    out = ""
    for fx, d in ((x0, 1), (x1, -1)):
        out += rect(fx if d > 0 else fx - 190, 0, 190, 820, "#6e2a34") + "".join(rect((fx if d > 0 else fx - 190) + k * 38, 0, 12, 820, "#00000030") for k in range(5)) + rect(fx if d > 0 else fx - 190, 0, 190, 40, GOLD, 0, op(.8))
    return out


def room_wall(col="#5a4a48", stripe="#4a3a3a", floor="#3a251c"):
    return wall(col, stripe, floor, 640)


def p111():
    b = room_wall() + curtains(0, W)
    b += frame(560, 80, 200, 150, "#4a5a50") + frame(900, 100, 160, 120, "#5a4a3a")
    b += window(1190, 180, 150, 240, ("#10162c", "#20284a"), False, 3, None, False) if False else ""
    b += rug(800, 810, 560, "#6e2a2c")
    # back players
    b += shade(640, 700, 100) + sitp(VOR, 640, 705, .95, 1, seat="#3a2a22")
    b += shade(1000, 700, 100) + sitp(ADJ, 1000, 705, .95, -1, seat="#3a2a22", arm=[(40, 40), (80, 70)])
    b += table(800, 610, 560, 170, "#2e5a3a")
    for cx in (610, 720, 880, 990):
        b += candle(cx, 600, .6) if False else ""
    b += candle(800, 600, .7) + candle(660, 596, .6) + candle(940, 596, .6)
    for cx, cy in ((700, 612), (760, 622), (860, 618), (920, 610)):
        b += rect(cx, cy, 24, 16, "#f4f0e4", 2) + rect(cx + 6, cy + 4, 24, 16, "#e8e2d4", 2)
    # front players
    b += shade(400, 810, 120) + sitp((dict(coat="#a9c0dc", trousers="#a9c0dc", hair="#2a1c20", style="bun", wide=1), ""), 0, 0, 0, 1) if False else ""
    b += woman(400, 812, 1.18, 1, dress="#a9c0dc", hair="#2a1c20", style="bun", sit=True, seat="#3a2a22", wide=1.12, arm=[(30, 50), (80, 82)], arm2=[(10, 56), (50, 80)])
    b += shade(1230, 812, 120) + sitp(POLT, 1230, 812, 1.18, -1, seat="#3a2a22", arm=[(36, 40), (84, 70)])
    b += circ(1230 - 12, 812 - 295 * 1.18, 9, "#e08a7a", op(.45)) if False else ""
    return b + glow(800, 600, 640, "#ffc873", .3)


def p112():
    b = room_wall("#7a6a5a", "#6a5a4a", "#4a3226")
    b += rect(60, 100, 20, 560, "#00000018")
    b += rect(1280, 120, 220, 520, "#24181a") + rect(1296, 136, 188, 504, "#ffd890", 0, op(.35)) + path("M1280 120 Q1390 40 1500 120 Z", "#24181a")
    b += frame(240, 110, 220, 160, "#4a5a50") + frame(560, 130, 160, 200, "#5a4a3a")
    b += rect(70, 520, 380, 20, "#4a3224") + rect(90, 540, 18, 120, "#3a261c") + rect(410, 540, 18, 120, "#3a261c")
    b += lamp(250, 520, .8, "#c8603c", True)
    b += rug(760, 800, 520, "#6e2a2c")
    b += shade(1150, 810, 100) + stand(ADJ, 1150, 812, 1.12, -1, arm=[(30, 40), (60, 70)])
    b += shade(520, 810, 100) + stand(VASILY, 520, 812, 1.1, 1, arm=[(40, 50), (84, 66)])
    b += rect(520 + 70 * 1.1, 812 + (-262 + 66) * 1.1 - 4, 94, 8, "#c0c4cc", 3) + "".join(rect(520 + 80 * 1.1 + k * 24, 812 + (-262 + 66) * 1.1 - 40, 14, 36, "#e8f0f4", 3, op(.85)) for k in range(3))
    b += shade(780, 810, 110) + woman(740, 812, 1.18, 1, dress="#a9c0dc", hair="#2a1c20", style="bun", wide=1.12, arm=[(40, 44), (96, 62)])
    b += shade(980, 810, 110) + stand(POLT, 980, 812, 1.18, -1, arm=[(34, 44), (98, 62)])
    b += stand(VOR, 1340, 812, 1.12, -1, arm=[(30, 30), (60, 4)]) + g(rect(-6, -4, 14, 34, "#e8f0f4", 3, op(.9)), 1340 - 62 * 1.12, 812 + (-262 * 1.02 + 4) * 1.12, 1.12)
    return b + glow(900, 600, 700, "#ffc873", .22)


def bed(x, y, col="#5a5a6a", blanket="#6a4a52"):
    return rect(x - 20, y - 130, 40, 150, "#3a2a22") + rect(x, y - 70, 560, 70, "#3a2a22", 4) + rect(x + 10, y - 100, 540, 36, "#d8d4cc", 14) + rect(x + 500, y - 130, 40, 150, "#3a2a22")


def p113():
    b = rect(0, 0, W, 640, "#1a1c2a") + "".join(rect(x, 0, 6, 640, "#00000022") for x in range(0, W, 120)) + vgrad(0, 640, W, 260, "#2a1c1c", "#0e0a0c")
    b += window(160, 140, 220, 300, ("#1a2850", "#38508a"), False, 6, None, False) + glow(270, 300, 380, "#9ab4e8", .3)
    # Tikhonov bed (left, back)
    b += rect(40, 540, 500, 56, "#3a2a22", 4) + rect(50, 500, 480, 50, "#cfcbc6", 14) + rect(52, 480, 160, 50, "#e4dfd6", 14) + path("M180 480 C200 440 300 440 420 470 L520 500 L520 546 L180 546 Z", "#4a3a4a")
    b += ell(190, 470, 36, 30, SKIN2) + path("M160 466 C160 430 220 430 224 466 Z", "#6a4a2a")
    # Poltoratsky bed
    b += rect(700, 640, 760, 64, "#3a2a22", 4) + rect(1380, 560, 44, 150, "#3a2a22") + rect(690, 570, 44, 140, "#3a2a22") + rect(720, 590, 700, 56, "#d6d2ca", 18)
    b += ell(800, 568, 78, 34, "#ece8e0") + ell(840, 540, 54, 24, "#3a3a4a", op(.0))
    b += path("M860 600 C900 540 1060 532 1200 560 L1420 600 L1420 668 L860 668 Z", "#5a3a46") + path("M880 596 C940 560 1000 560 1060 566", "none", "#7a5a66", 6)
    b += f'<g transform="translate(806 548) rotate(-75)">{head(0, 0, "#1c1410", "short", None, "#1c1410")}</g>'
    b += path("M840 590 C870 580 900 590 920 604 L890 640 Z", "#d8d4cc")
    b += limb("M890 596 L940 540 L900 500", "#d8d4cc", 20) + circ(900, 498, 9, SKIN)
    b += line(904, 494, 920, 480, "#f4efe2", 4) + glow(922, 480, 70, "#ff8a3a", .9) + circ(922, 480, 4, "#ffd860")
    b += path("M926 470 C950 430 930 400 960 370 C990 340 970 310 990 290", "none", "#c8ccd8", 5, op(.35))
    # her vision
    b += glow(1050, 250, 340, "#ffc8a0", .22)
    b += g(head(0, 0, "#2a1c20", "bun"), 1030, 250, 3.4, 1, op(.34))
    b += circ(1180, 190, 4, "#ffe8c0", op(.7)) + circ(960, 130, 3, "#ffe8c0", op(.6)) + circ(1250, 330, 3, "#ffe8c0", op(.6))
    b += rect(560, 580, 110, 90, "#3a2a22", 4) + rect(572, 560, 18, 24, "#c8c0b0", 3)
    return b + night_tint(.1, "#0a0a20")


# ================================================================ extra pictures for the PDF
def p114():
    b = sky("night") + star_field(31, 90, 480) + circ(1280, 130, 44, "#f2e8d0") + glow(1280, 130, 220, "#f0e0c0", .22)
    b += mountains(560, ("#3a4a68", "#2c3858", "#202a48"), 5, True, 170)
    b += vgrad(0, 620, W, 280, "#2a2e3a", "#0e1016")
    b += aul(900, 720, 1.05, True, 6, 6)
    for k in range(6):
        b += smoke(520 + k * 150, 520 - (k % 2) * 30, 5, k, "#8a90a8", .32)
    b += path("M-40 900 L-40 760 C300 720 700 740 1100 780 L1200 900 Z", "#2a2c34") + path("M0 800 C400 770 700 790 1100 830", "none", "#3a3c46", 16, op(.5))
    b += shade(520, 820, 80) + stand(SADO, 520, 820, 1.05, 1, arm=[(14, 66), (22, 116)])
    b += glow(900, 640, 520, "#ffa850", .18)
    return b


def p115():
    b = vgrad(0, 0, W, H, "#10162c", "#2a3050") + star_field(41, 50, 360)
    b += rect(560, 220, 900, 460, "#4a3a2c") + "".join(rect(560, 220 + k * 46, 900, 3, "#2a1c12") for k in range(10)) + path("M520 230 L1010 90 L1500 230 Z", "#2a1c18")
    b += rect(870, 380, 280, 300, "#14100e") + rect(884, 394, 252, 286, "#ffcf80", 0, op(.55))
    b += rect(520, 680, 960, 110, "#2a2820") + rect(840, 660, 340, 26, "#3a2a1c") + rect(820, 686, 380, 24, "#2e2218")
    b += vgrad(0, 790, W, 110, "#1a1e22", "#0a0c0e")
    b += shade(1030, 700, 90) + stand(VAVILO, 1030, 700, .95, -1, arm=[(30, 56), (60, 26)]) + candle(1030 - 62 * .95, 700 + (-262 + 26) * .95 + 40, .55)
    b += shade(640, 806, 100) + stand(POLT, 640, 810, 1.22, 1, arm=[(30, 10), (66, -26)], arm2=[(-6, 40), (4, 76)])
    return b + glow(1000, 560, 520, "#ffc873", .3) + night_tint(.08)


def p116():
    b = room_wall("#4e3e40", "#3e2e30", "#2e1c16") + curtains(0, 260) + rect(1300, 0, 300, 640, "#4e3e40")
    b += window(1290, 160, 190, 280, ("#10162c", "#20284a"), False, 8, "#6e2a34", False)
    b += table(380, 600, 280, 160, "#efe6d2") + candle(380, 590, .6) + g(path("M-12 0 L12 0 L9 -44 L-9 -44 Z", "#e8f0f4", e=op(.8)), 440, 596) + g(path("M-12 0 L12 0 L9 -44 L-9 -44 Z", "#e8f0f4", e=op(.8)), 330, 598)
    b += rug(900, 812, 560, "#6e2a2c")
    b += shade(1150, 810, 120) + sitp(VOR, 1170, 810, 1.15, -1, seat="#3a4a5a", arm=[(34, 50), (70, 80)], arm2=[(30, 60), (60, 92)])
    b += shade(800, 810, 100) + woman(790, 812, 1.2, 1, dress="#a9c0dc", hair="#2a1c20", style="bun", wide=1.12, arm=[(50, 20), (104, -2)], arm2=[(-6, 58), (14, 98)])
    return b + glow(560, 560, 600, "#ffc873", .25)


def p117():
    b = vgrad(0, 0, W, H, "#bcd2a8", "#e8e4b8") + glow(800, 380, 700, "#fff4c0", .5)
    b += hill(560, "#9ab08a", 3, 20) + hill(640, "#8aa870", 4, 24)
    b += "".join(ell(x, y, 120, 60, "#fff6c8", op(.25)) for x, y in ((200, 300), (1380, 260), (1100, 620), (260, 640)))
    r = R(77)
    pts = []
    for _ in range(40):
        a = r.uniform(-1.15, 1.15)
        ln = r.uniform(250, 440)
        pts.append((800 + math.sin(a) * ln * 1.05, 790 - math.cos(a) * ln))
    for fx, fy in pts:
        b += line(800, 790, fx, fy, "#4e6a3a", 5)
    b += path("M700 720 L900 720 L860 800 L740 800 Z", "#f4f0e4") + ell(800, 724, 110, 18, "#e4dfd0")
    for i, (fx, fy) in enumerate(pts):
        b += flower(fx, fy, r.uniform(26, 38), KINDS[i % len(KINDS)], False)
    b += g(spiky_leaf(0, 0, math.pi / 2 + .9, 120, "#5a7a4a", 22), 800, 420) + g(spiky_leaf(0, 0, math.pi / 2 - .9, 120, "#5a7a4a", 22), 800, 420)
    b += line(800, 790, 800, 420, "#4e6a3a", 12) + thistle_head(800, 400, 84, "#b0286a")
    b += ell(900, 330, 18, 12, "#2a2218") + ell(890, 328, 12, 12, "#e8b830") + ell(918, 316, 16, 8, "#e8f0f8", op(.7))
    return b


# ================================================================ the contract
SCENES = [
    ("0", 1, "101_meadow_bouquet"), ("0", 4, "102_black_field_thistle"),
    ("I", 1, "103_ride_into_makhket"), ("I", 8, "104_guest_room_welcome"), ("I", 22, "105_sado_and_bata"), ("I", 45, "106_supper_and_the_note"), ("I", 53, "107_hospitality_vow"),
    ("II", 1, "108_secret_in_the_forest"), ("II", 26, "109_avdeev_talks_of_home"), ("II", 48, "110_two_men_on_the_road"),
    ("III", 1, "111_card_table"), ("III", 9, "112_champagne_and_farewell"), ("III", 32, "113_poltoratsky_in_bed"),
]
FUNCS = {"101_meadow_bouquet": p101, "102_black_field_thistle": p102, "103_ride_into_makhket": p103, "104_guest_room_welcome": p104, "105_sado_and_bata": p105,
         "106_supper_and_the_note": p106, "107_hospitality_vow": p107, "108_secret_in_the_forest": p108, "109_avdeev_talks_of_home": p109, "110_two_men_on_the_road": p110,
         "111_card_table": p111, "112_champagne_and_farewell": p112, "113_poltoratsky_in_bed": p113,
         "114_makhket_night": p114, "115_door_and_vavilo": p115, "116_the_couple_after_guests": p116, "117_midsummer_bouquet": p117}
ALT = {
    "101_meadow_bouquet": "A midsummer meadow with haystacks and a rye field; a man in a straw hat holds a bouquet and looks toward a crimson thistle blooming in the ditch.",
    "102_black_field_thistle": "A vast black ploughed field with a dusty road; far off a small walker, and in front a torn thistle bush with dark flowers, still standing.",
    "103_ride_into_makhket": "At dusk Hadji Murat in a black burka rides with his murid into a mountain village with a minaret, smoke, sheep and cattle in the lane.",
    "104_guest_room_welcome": "In a mountain house a woman lays cushions by the wall; Hadji Murat sits down opposite the old host, weapons hang between two copper basins.",
    "105_sado_and_bata": "By firelight Hadji Murat and the host Sado talk quietly while the murid Eldar sits silent and the guide Bata stands with a hand on his chest.",
    "106_supper_and_the_note": "Women bring tea, flat bread and honey on a low round table; Hadji Murat hands a folded note to the host Sado.",
    "107_hospitality_vow": "The host Sado, hand on heart, promises Hadji Murat his protection; Hadji Murat answers solemnly, and Eldar brings the basin and jug.",
    "108_secret_in_the_forest": "On a starry night four Russian soldiers in grey greatcoats rest in a bare forest, rifles leaning on trees, a spark glowing as a pipe is lit.",
    "109_avdeev_talks_of_home": "Under a great bare tree soldiers sit in the dark; one speaks of home while a pipe glows, jackals sit on a far ridge under the stars.",
    "110_two_men_on_the_road": "Two unarmed mountain men, the short guide Bata and the tall Eldar, stand on a forest road before Russian soldiers who hold rifles upright.",
    "111_card_table": "In a lamplit drawing room the princess in a pale-blue gown plays cards with the prince, an adjutant and a blushing young officer.",
    "112_champagne_and_farewell": "In the hall the princess shakes the young officer's hand, the prince raises a glass, and a servant holds a tray of champagne.",
    "113_poltoratsky_in_bed": "A young officer lies in bed smoking in the dark, a friend asleep in the next bed, a faint smiling woman's face drifting above him.",
    "114_makhket_night": "A mountain village at night with lit windows, smoke and a minaret under the stars; a lone man walks the lane toward his house.",
    "115_door_and_vavilo": "A young officer knocks at a locked door at night while a sleepy servant opens it with a candle.",
    "116_the_couple_after_guests": "After the guests leave the princess stands before her seated husband, demanding to know the secret, a candle burning low behind them.",
    "117_midsummer_bouquet": "A bouquet of daisies, cornflowers and clover with a crimson thistle at its heart and a bumblebee on it.",
}
PART_ART = {"0": "102_black_field_thistle", "I": "104_guest_room_welcome", "II": "108_secret_in_the_forest", "III": "111_card_table"}
FIGS = [
    ("114_makhket_night", "Night over Makhket", "Ночь над Махкетом"),
    ("115_door_and_vavilo", "The locked door", "Запертая дверь"),
    ("116_the_couple_after_guests", "After the guests had gone", "Когда гости ушли"),
    ("117_midsummer_bouquet", "The midsummer bouquet", "Букет середины лета"),
]
FX = {"104_guest_room_welcome": "flicker", "105_sado_and_bata": "flicker", "106_supper_and_the_note": "flicker", "107_hospitality_vow": "flicker", "111_card_table": "flicker", "112_champagne_and_farewell": "flicker"}
FOCUS = {
    "101_meadow_bouquet": [[0.38, 0.62], [0.78, 0.7], [0.5, 0.45]], "102_black_field_thistle": [[0.74, 0.78], [0.58, 0.5], [0.5, 0.65]],
    "104_guest_room_welcome": [[0.3, 0.7], [0.65, 0.7], [0.65, 0.35]], "105_sado_and_bata": [[0.3, 0.65], [0.6, 0.65], [0.75, 0.62]],
    "111_card_table": [[0.5, 0.6], [0.26, 0.7], [0.74, 0.7]],
}

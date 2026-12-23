#!/usr/bin/env python3
"""Pictures for «История одного города», letter c: 07_mustard, 08_drought, 09_fire, 14_barracks,
14c_river, 14d_it, 15_documents. Flat-colour vector, 1600x900. No people in any picture.
Writes art/<name>.svg and art_meta_c.json next to this file."""
import sys
sys.dont_write_bytecode = True
import os, json, math

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import artlib
from artlib import *
from props import bird, desk, bookshelf, frame

ART = os.path.join(HERE, "art")


# ---------------------------------------------------------------- shared props
def jar(x, y, s=1.0, fill="#d6a318"):
    out = rect(x - 34 * s, y - 100 * s, 68 * s, 100 * s, "#e6e0cc", 12 * s, op(".55"))
    out += rect(x - 29 * s, y - 78 * s, 58 * s, 76 * s, fill, 10 * s)
    out += rect(x - 36 * s, y - 116 * s, 72 * s, 20 * s, "#5a2a14", 6 * s)
    out += rect(x - 26 * s, y - 52 * s, 52 * s, 26 * s, "#f4ecd0", 3 * s)
    out += line(x - 22 * s, y - 72 * s, x - 22 * s, y - 14 * s, "#ffffff", 4 * s, op(".5"))
    return out


def mug(x, y, s=1.0):
    out = rect(x - 30 * s, y - 72 * s, 60 * s, 72 * s, "#b8741e", 8 * s)
    out += path(f"M{x+28*s:.1f} {y-58*s:.1f} C{x+60*s:.1f} {y-60*s:.1f} {x+60*s:.1f} {y-22*s:.1f} {x+26*s:.1f} {y-20*s:.1f}", "none", "#b8741e", 10 * s)
    out += line(x - 20 * s, y - 60 * s, x - 20 * s, y - 10 * s, "#ffffff", 3 * s, op(".35"))
    out += rect(x - 30 * s, y - 88 * s, 60 * s, 18 * s, "#f6efd8", 8 * s)
    return out


def barrel(x, base, s=1.0):
    w, hg = 190 * s, 240 * s
    out = rect(x - w / 2, base - hg, w, hg, "#8a5a2c", 10 * s)
    out += "".join(line(x - w / 2 + k * w / 6, base - hg + 6 * s, x - w / 2 + k * w / 6, base - 6 * s, "#6a421e", 3 * s) for k in range(1, 6))
    for k in (0.14, 0.5, 0.86):
        yy = base - hg * k
        out += path(f"M{x-w/2:.1f} {yy:.1f} Q{x:.1f} {yy+14*s:.1f} {x+w/2:.1f} {yy:.1f}", "none", "#2a1a10", 9 * s)
    out += ell(x, base - hg, w / 2, 22 * s, "#a6703a") + ell(x, base, w / 2, 16 * s, "#4a2e18")
    out += rect(x + w / 2 - 14 * s, base - hg * .4, 34 * s, 22 * s, "#c9a040", 4 * s)
    out += path(f"M{x+w/2+18*s:.1f} {base-hg*.4+11*s:.1f} q{24*s:.1f} 0 {26*s:.1f} {22*s:.1f}", "none", "#c9a040", 6 * s)
    return out


def inkwell(x, y, s=1.0):
    return (rect(x - 18 * s, y - 38 * s, 36 * s, 38 * s, "#3a5a6a", 8 * s) + rect(x - 22 * s, y - 44 * s, 44 * s, 8 * s, "#7a5a2a", 3 * s)
            + ell(x, y - 44 * s, 16 * s, 4 * s, "#0a0a10"))


def bay_bunch(x, y, s=1.0, seed=1):
    r = R(seed)
    out = line(x, 58, x, y, "#4a3a24", 3)
    for _ in range(22):
        a = r.uniform(-70, 70)
        lx = x + r.uniform(-18, 18) * s
        ly = y + r.uniform(-26, 50) * s
        out += ell(lx, ly, 6 * s, 16 * s, r.choice(["#4f6a3a", "#5b7a40", "#3e5a30"]), f'transform="rotate({a:.0f} {lx:.1f} {ly:.1f})"')
    return out


def bay_pile(x, y, seed=1, n=26):
    r = R(seed)
    out = ""
    for _ in range(n):
        lx = x + r.gauss(0, 34)
        ly = y + r.gauss(0, 6)
        a = r.uniform(0, 180)
        out += ell(lx, ly, 14, 5.5, r.choice(["#4f6a3a", "#5b7a40", "#3e5a30", "#6a7e48"]), f'transform="rotate({a:.0f} {lx:.1f} {ly:.1f})"')
    return out


def town(x, y, w, h, seed):
    """Small town through a window: dawn sky, bell tower, wooden houses on a green slope."""
    b = vgrad(x, y, w, h, "#9cb2c0", "#e9d6a6", "#f0dcae")
    b += circ(x + w * .72, y + h * .3, 20, "#fff0c0")
    b += rect(x, y + h * .78, w, h * .22, "#7a8a58")
    for i in range(7):
        hx = x + 28 + i * (w - 56) / 6
        b += house(hx, y + h * .80, 0.13, wall_="#cbbb98" if i % 2 else "#d8ccae", roof="#4a5e4a" if i % 3 else "#6a3c34")
    tx = x + w * .28
    b += rect(tx - 12, y + h * .22, 24, h * .58, "#5a4a52") + path(f"M{tx-18:.1f} {y+h*.24:.1f} L{tx:.1f} {y+h*.02:.1f} L{tx+18:.1f} {y+h*.24:.1f} Z", "#5a4a52")
    return b


# ---------------------------------------------------------------- 07 mustard
def s07():
    b = wall("#7b6a52", "#6b5a44", "#3a251c", 640)
    b += glow(1200, 250, 620, "#ffe2a0", .32)
    # cabinet on the left wall
    b += rect(40, 250, 230, 390, "#3a2616", 6) + rect(56, 266, 198, 170, "#4a3020", 4) + rect(56, 452, 198, 176, "#4a3020", 4)
    b += circ(232, 350, 7, GOLD) + circ(232, 540, 7, GOLD)
    b += rect(40, 630, 230, 10, "#2a1a10")
    # beam with hanging bunches of bay leaf
    b += rect(30, 36, 880, 22, "#3a2616", 4)
    for i, x in enumerate((110, 220, 330, 440, 550, 660)):
        b += bay_bunch(x, 150 + (i % 2) * 34, 1.0, seed=20 + i)
    # window on the town
    x, y, w, h = 1010, 90, 400, 330
    b += rect(x - 16, y - 16, w + 32, h + 32, "#2a1a14", 4) + town(x, y, w, h, 7)
    b += line(x + w / 2, y, x + w / 2, y + h, "#2a1a14", 9) + line(x, y + h * .42, x + w, y + h * .42, "#2a1a14", 7)
    b += rect(x - 30, y + h + 8, w + 60, 22, "#3a261c", 4)
    b += path(f"M{x-40} {y-30} L{x+10} {y-30} C{x+4} {y+h*.4:.0f} {x+14} {y+h*.8:.0f} {x+4} {y+h+60} L{x-44} {y+h+60} Z", "#6e2a34")
    b += path(f"M{x+w+40} {y-30} L{x+w-10} {y-30} C{x+w-4} {y+h*.4:.0f} {x+w-14} {y+h*.8:.0f} {x+w-4} {y+h+60} L{x+w+44} {y+h+60} Z", "#6e2a34")
    # table with the jars, leaves, mug and papers
    b += table(640, 600, 640, 170, cloth="#5e4a36")
    b += rect(590, 580, 150, 14, "#efe6d2", 2) + rect(596, 568, 140, 12, "#e4d8bc", 2, op(".9"))
    b += jar(420, 600, 1.25) + jar(520, 600, 0.9, fill="#c58a1c")
    b += bay_pile(760, 596, seed=41, n=30)
    b += mug(880, 600, 1.1)
    b += inkwell(980, 600, 1.0)
    b += path("M990 586 L1080 530 L1094 540 L1002 596 Z", "#e6dcc4") + line(1080, 530, 1100, 512, "#c8b890", 3)
    # beer barrel on the floor with a mug on top
    b += barrel(1230, 760, 1.15)
    b += mug(1230, 484, 0.9)
    return b


# ---------------------------------------------------------------- 08 drought
def s08():
    b = vgrad(0, 0, W, 480, "#d9c58f", "#efe2b8", "#f4e8c8")
    b += glow(1170, 190, 700, "#fff4c4", .85)
    b += circ(1170, 190, 118, "#fff6d4") + circ(1170, 190, 150, "none", 'stroke="#f7e4a8" stroke-width="12" opacity=".55"')
    b += path("M0 468 C220 436 380 452 560 466 C760 430 960 446 1140 462 C1330 446 1480 444 1600 456 L1600 486 L0 486 Z", "#c9ae74")
    for x, s in ((560, .17), (650, .13), (725, .15), (815, .12), (900, .16), (990, .12), (1060, .14)):
        b += house(x, 474, s, "#b7a07a", "#6e5036")
    b += rect(780, 308, 26, 170, "#a8906a") + path("M772 310 L793 262 L814 310 Z", "#a8906a") + line(793, 262, 793, 236, "#a8906a", 3)
    b += vgrad(0, 474, W, 426, "#cba86c", "#8a6638")
    # cracked plots in perspective
    rows = [480.0]
    while rows[-1] < 905:
        d = rows[-1] - 480
        rows.append(rows[-1] + 9 + d * 0.11)
    rng = R(8)
    pts = []
    for y in rows:
        d = y - 480
        cell = 18 + d * 0.42
        pts.append([(800 + k * cell + rng.uniform(-.18, .18) * cell, y) for k in range(-16, 17)])
    fills, cracks, crops = "", "", ""
    for j in range(len(pts) - 1):
        d = rows[j] - 480
        for k in range(len(pts[j]) - 1):
            a, bb = pts[j][k], pts[j][k + 1]
            c, dd = pts[j + 1][k + 1], pts[j + 1][k]
            if rng.random() < .8:
                fills += path(f"M{a[0]:.1f} {a[1]:.1f} L{bb[0]:.1f} {bb[1]:.1f} L{c[0]:.1f} {c[1]:.1f} L{dd[0]:.1f} {dd[1]:.1f} Z", rng.choice(["#b99456", "#c4a060", "#a88048", "#d2b070"]), e=op(".45"))
            cracks += line(a[0], a[1], bb[0], bb[1], "#5a3c20", 1.2 + d * .003, op(".7"))
            cracks += line(a[0], a[1], dd[0], dd[1], "#5a3c20", 1.2 + d * .003, op(".7"))
            if rng.random() < .5:
                cx = (a[0] + bb[0] + c[0] + dd[0]) / 4
                cy = (a[1] + c[1]) / 2
                hh = 6 + d * .12
                sw = rng.uniform(-3, 3) * (1 + d * .01)
                crops += line(cx, cy, cx + sw, cy - hh, "#7a5a2c", 1.5 + d * .006)
                crops += ell(cx + sw, cy - hh - 2 - d * .02, 2 + d * .02, 3.5 + d * .04, "#a88a4a", f'transform="rotate({rng.uniform(-30,30):.0f} {cx+sw:.1f} {cy-hh:.1f})"')
    b += fills + cracks + crops
    # haze over the far fields
    b += rect(0, 430, W, 70, "#f6e8c4", 0, op(".35"))
    # dead tree on the left
    b += path("M150 900 C166 760 196 650 212 520 C220 440 236 380 252 330", "none", "#3e2a1c", 26)
    b += path("M214 520 C180 470 150 430 110 380", "none", "#3e2a1c", 12) + path("M226 430 C256 400 300 380 340 360", "none", "#3e2a1c", 10)
    b += path("M246 360 C270 330 280 300 276 260", "none", "#3e2a1c", 8)
    # tumbleweed
    r = R(31)
    b += circ(1400, 770, 46, "none", 'stroke="#8a6a40" stroke-width="4"')
    for _ in range(18):
        a = r.uniform(0, 6.28)
        b += line(1400 + 40 * math.cos(a), 770 + 40 * math.sin(a), 1400 - 40 * math.cos(a + .8), 770 - 40 * math.sin(a + .8), "#8a6a40", 2.5, op(".8"))
    # buzzards over the fields
    b += bird(1010, 300, 1.0) + bird(1090, 252, 0.7, -1)
    return b


# ---------------------------------------------------------------- 09 fire
def wooden_house(x, base, w, h, burn, seed):
    r = R(seed)
    out = rect(x, base - h, w, h, "#3a2418" if not burn else "#5a2e18")
    for k in range(1, int(h / 14)):
        out += line(x, base - h + k * 14, x + w, base - h + k * 14, "#24150c", 3)
    out += path(f"M{x-10} {base-h} L{x+w/2} {base-h-w*0.45:.1f} L{x+w+10} {base-h} Z", "#2a1a10")
    if burn:
        out += glow(x + w / 2, base - h * .6, w * 1.4, "#ff9a30", .55)
        out += rect(x + w * .2, base - h * .62, w * .2, h * .24, "#ffc050") + rect(x + w * .6, base - h * .62, w * .2, h * .24, "#ffb040")
        for _ in range(6):
            fx = x + r.uniform(-6, w + 6)
            fh = r.uniform(70, 180) + h * .4
            out += path(f"M{fx-16:.1f} {base-h:.1f} C{fx-34:.1f} {base-h-fh*.4:.1f} {fx+6:.1f} {base-h-fh*.6:.1f} {fx:.1f} {base-h-fh:.1f} C{fx+20:.1f} {base-h-fh*.5:.1f} {fx+24:.1f} {base-h-fh*.3:.1f} {fx+16:.1f} {base-h:.1f} Z", "#ff8a24", e=op(".9"))
            out += path(f"M{fx-6:.1f} {base-h:.1f} C{fx-10:.1f} {base-h-fh*.3:.1f} {fx+4:.1f} {base-h-fh*.45:.1f} {fx+2:.1f} {base-h-fh*.7:.1f} C{fx+10:.1f} {base-h-fh*.35:.1f} {fx+12:.1f} {base-h-fh*.2:.1f} {fx+8:.1f} {base-h:.1f} Z", "#ffd860", e=op(".85"))
    else:
        out += rect(x + w * .2, base - h * .62, w * .2, h * .24, "#2a1c18") + rect(x + w * .6, base - h * .62, w * .2, h * .24, "#2a1c18")
    return out


def s09():
    b = vgrad(0, 0, W, 900, "#170f1e", "#3e1a22", "#7a3420")
    b += glow(800, 560, 900, "#ff8a2a", .75)
    r = R(9)
    for _ in range(26):   # smoke
        b += ell(r.uniform(100, 1500), r.uniform(60, 380), r.uniform(120, 260), r.uniform(40, 70), r.choice(["#2a2228", "#4a3a3a", "#6a4a40"]), op(f"{r.uniform(.22, .4):.2f}"))
    b += vgrad(0, 640, W, 260, "#2a1816", "#0d0808")
    b += glow(800, 690, 700, "#ff7a22", .35)
    # bell tower in silhouette, lit at the arches
    tx = 260
    b += glow(tx, 200, 260, "#ffb060", .25)
    b += rect(tx - 36, 300, 72, 360, "#120a10") + rect(tx - 50, 226, 100, 84, "#120a10")
    b += path(f"M{tx-50} 228 L{tx} 96 L{tx+50} 228 Z", "#120a10") + line(tx, 96, tx, 62, "#120a10", 4)
    b += rect(tx - 30, 246, 22, 46, "#ffb060", 0, op(".6")) + rect(tx + 8, 246, 22, 46, "#ffb060", 0, op(".6"))
    b += rect(tx - 14, 380, 28, 40, "#ffb060", 0, op(".4"))
    # cathedral dome, far right
    b += rect(1480, 520, 120, 150, "#1a0f14") + path("M1480 520 C1480 420 1540 400 1540 360 C1540 400 1600 420 1600 520 Z", "#1a0f14")
    # burning and standing wooden houses
    houses = [(40, 150, 130, False), (205, 110, 120, False), (330, 120, 160, True), (462, 130, 150, True), (606, 140, 210, True),
              (762, 130, 240, True), (906, 136, 190, True), (1056, 124, 150, True), (1195, 130, 130, False), (1340, 120, 120, False)]
    for i, (x, w, h, burn) in enumerate(houses):
        b += wooden_house(x, 664, w, h, burn, 50 + i)
    # foreground ground line and a water barrel
    b += rect(0, 650, W, 22, "#120a0a")
    b += barrel(1500, 900, 0.9)
    # sparks
    for _ in range(170):
        b += circ(r.uniform(300, 1300), r.uniform(30, 560), r.uniform(1.5, 3.8), r.choice(["#ffd070", "#ffb040", "#fff0a0"]), op(f"{r.uniform(.5, 1):.2f}"))
    return b


# ---------------------------------------------------------------- barracks (14, 14d)
def P(X, Y, Z):
    """Ground-plane projection: X across the street, Y height, Z depth."""
    return 800 + X * 600 / Z, 470 + (0.7 - Y) * 600 / Z


def block(Z, X0, X1, Xs):
    D, Yh = 1.2, 1.3
    out = ""
    s = [P(Xs, 0, Z), P(Xs, Yh, Z), P(Xs, Yh, Z + D), P(Xs, 0, Z + D)]
    out += path("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in s) + " Z", "#5c5a55")
    fx0, fy0 = P(X0, 0, Z)
    fx1, fy1 = P(X1, 0, Z)
    _, ft = P(X0, Yh, Z)
    out += rect(min(fx0, fx1), ft, abs(fx1 - fx0), fy0 - ft, "#8f8d87")
    _, yband = P(X0, .7, Z)
    out += line(min(fx0, fx1), yband, max(fx0, fx1), yband, "#6e6c66", max(1.0, 12 / Z))
    for c in range(4):
        Xc = X0 + (c + .5) * (X1 - X0) / 4
        for rr in range(3):
            Yc = .25 + rr * .4
            cx, cy = P(Xc, Yc, Z)
            ww = .2 * 600 / Z
            out += rect(cx - ww / 2, cy - ww / 2, ww, ww, "#3d3d42")
    Xd = (X0 + X1) / 2
    dx0, dy0 = P(Xd - .16, .5, Z)
    dx1, dy1 = P(Xd + .16, 0, Z)
    out += rect(dx0, dy0, dx1 - dx0, dy1 - dy0, "#2e2e30")
    return out


def box(X, Z):
    bx, by = P(X, 0, Z)
    w = .45 * 600 / Z
    h = .6 * 600 / Z
    return (rect(bx - w / 2, by - h, w, h - w * .5, "#4a4840") + path(f"M{bx-w/2-6:.1f} {by-h+w*.5:.1f} L{bx:.1f} {by-h-w*.45:.1f} L{bx+w/2+6:.1f} {by-h+w*.5:.1f} Z", "#2e2c28")
            + rect(bx - w * .18, by - h * .7, w * .36, h * .55, "#1e1d1a"))


def clipped_tree(X, Z):
    bx, by = P(X, 0, Z)
    _, top = P(X, .9, Z)
    rr = .3 * 600 / Z
    return (line(bx, by, bx, top + rr * .6, "#3a3a34", max(2, 9 / Z)) + circ(bx, top, rr, "#4e5650")
            + ell(bx - rr * .3, top - rr * .3, rr * .4, rr * .25, "#647064", op(".7")))


def barracks_scene(sky=("#6a6f74", "#b6b8b6"), ground=("#7e7e76", "#43433e")):
    out = vgrad(0, 0, W, 470, *sky)
    r = R(5)
    for _ in range(16):
        out += ell(r.uniform(0, W), r.uniform(30, 260), r.uniform(140, 300), r.uniform(14, 34), r.choice(["#8e9296", "#9ea2a4", "#7a7f84"]), op(".55"))
    out += vgrad(0, 470, W, 430, *ground)
    for X in (-1.6, 1.6):
        x1, y1 = P(X, 0, 0.6)
        out += line(800, 470, x1, y1, "#8a8880", 3, op(".5"))
    items = []
    for Z in [2.4 + 1.5 * i for i in range(9)]:
        items.append((Z, "block", Z, -3.6, -1.6, -1.6))
        items.append((Z, "block", Z, 1.6, 3.6, 1.6))
    items.sort(key=lambda t: -t[0])
    for _, _k, Z, X0, X1, Xs in items:
        out += block(Z, X0, X1, Xs)
    street = []
    for Z in [2.4 + 1.5 * i for i in range(9)]:
        for side in (-1, 1):
            street.append((Z + .2, "box", Z + .2, side * 1.2))
            street.append((Z + .95, "tree", Z + .95, side * 1.5))
    street.sort(key=lambda t: -t[0])
    for _, kind, Z, X in street:
        out += box(X, Z) if kind == "box" else clipped_tree(X, Z)
    return out


def s14():
    return barracks_scene()


def s14d():
    b = barracks_scene(sky=("#3a3a44", "#8e8e96"), ground=("#6e6e66", "#393934"))
    r = R(33)
    for _ in range(16):   # bruised cloud mass
        b += ell(r.uniform(0, W), r.uniform(20, 200), r.uniform(160, 320), r.uniform(30, 70), "#1f1f28", op(f"{r.uniform(.35, .55):.2f}"))
    def fx(t):
        return 1090 + t * 80 + math.sin(t * 11) * 18
    def frx(t):
        return 300 * (1 - t) ** 1.1 + 14 + 10 * math.sin(t * 23)
    for i in range(70):   # funnel
        t = i / 69
        b += ell(fx(t), 30 + t * 620, frx(t), 9 + t * 10, "#1e1c26", op(f"{0.5 + 0.3 * (1 - t):.2f}"))
    for i in range(44):   # swirl bands
        t = i / 43
        b += ell(fx(t) + 22, 40 + t * 600, frx(t) * .6, 4 + t * 4, "#8a8590", op(".25"))
    b += ell(1170, 640, 260, 50, "#7a6a58", op(".55"))
    for _ in range(40):   # debris
        t = r.uniform(.2, 1)
        x = fx(t) + r.uniform(-1, 1) * frx(t) * 1.1
        y = 30 + t * 620 + r.uniform(-30, 30)
        b += rect(x, y, r.uniform(6, 16), r.uniform(3, 6), r.choice(["#6a5a48", "#8a7a62", "#3a3a40"]), 0, f'transform="rotate({r.uniform(0,180):.0f} {x:.1f} {y:.1f})"')
    return b


# ---------------------------------------------------------------- 14c river
def s14c():
    r = R(14)
    b = vgrad(0, 0, W, 470, "#6d7478", "#b2b4b0")
    for _ in range(14):
        b += ell(r.uniform(0, W), r.uniform(40, 300), r.uniform(120, 260), r.uniform(18, 40), "#c8cac6", op(".5"))
    for i in range(18):   # distant barracks, bleak silhouettes
        x = 40 + i * 90
        h = 60 + (i % 3) * 12
        b += rect(x, 470 - h, 74, h, "#8c8e8a") + rect(x - 4, 470 - h - 6, 82, 8, "#7a7c78")
    b += vgrad(0, 470, W, 430, "#6c6e68", "#3a3c38")
    b += vgrad(0, 500, W, 110, "#3e5361", "#2c3c48")    # upstream water
    b += vgrad(0, 650, W, 250, "#4f6878", "#1f2c36")    # downstream water
    dam = "M0 540 C260 520 520 548 690 566 L910 566 C1080 548 1340 520 1600 544 L1600 650 C1320 632 1100 660 920 650 L690 650 C520 662 280 640 0 652 Z"
    b += path(dam, "#6e6a62")
    b += path("M690 566 L910 566 L930 650 L690 650 Z", "#243440")    # the breach
    for _ in range(260):   # rubble
        x, y = r.uniform(0, W), r.uniform(528, 664)
        if 680 < x < 940 and 566 < y < 650 and r.random() < .7:
            continue
        rr = r.uniform(7, 26)
        b += ell(x, y, rr * 1.2, rr * .8, r.choice(["#5a5650", "#7a756c", "#8c867a", "#4a4640"]), 'stroke="#2a2824" stroke-width="2"')
    for _ in range(16):   # broken logs sticking out of the rubble
        lx, ly = r.uniform(60, 1540), r.uniform(560, 640)
        ln = r.uniform(120, 220)
        ang = r.uniform(-28, 28)
        b += f'<g transform="rotate({ang:.0f} {lx:.1f} {ly:.1f})">' + rect(lx - ln / 2, ly - 9, ln, 18, "#6a4424", 8) + circ(lx + ln / 2, ly, 9, "#c8a070") + "</g>"
    b += path("M700 600 C730 680 770 780 745 900 L1010 900 C990 800 950 700 915 600 Z", "#c5d3da", e=op(".92"))   # torrent
    b += path("M706 620 C740 700 780 790 760 900 L820 900 C800 790 760 700 730 620 Z", "#f4f8fa", e=op(".6"))
    for _ in range(30):
        x, y = r.uniform(730, 1000), r.uniform(640, 900)
        b += line(x, y, x + r.uniform(-30, 30), y + r.uniform(10, 40), "#ffffff", r.uniform(3, 7), op(".7"))
    for _ in range(60):   # spray
        b += circ(r.uniform(640, 980), r.uniform(400, 600), r.uniform(2, 6), "#eef4f6", op(".75"))
    for _ in range(8):   # planks and logs carried off
        x, y = r.uniform(300, 1400), r.uniform(700, 860)
        b += f'<g transform="rotate({r.uniform(-25,25):.0f} {x:.1f} {y:.1f})">' + rect(x - 60, y - 7, 120, 14, "#7a5230", 6) + "</g>"
    return b


# ---------------------------------------------------------------- 15 documents
def charter(x, y, w, h, rot, seed, seal=True):
    r = R(seed)
    cx, cy = x + w / 2, y + h / 2
    out = f'<g transform="rotate({rot} {cx:.1f} {cy:.1f})">' + rect(x, y, w, h, "#e8d8a8", 2) + rect(x + 4, y + 4, w - 8, h - 8, "#efe2bc", 2)
    for i in range(7):
        yy = y + 26 + i * (h - 50) / 6
        out += line(x + 14, yy, x + w - 14 - r.uniform(0, 60), yy, "#7a5a3a", 2, op(".7"))
    if seal:
        sx, sy = x + w - 34, y + h - 12
        out += path(f"M{sx-8:.1f} {sy+16:.1f} L{sx-16:.1f} {sy+52:.1f} L{sx-4:.1f} {sy+46:.1f} L{sx:.1f} {sy+56:.1f} L{sx+6:.1f} {sy+44:.1f} L{sx+8:.1f} {sy+16:.1f} Z", "#9a3a2a")
        out += circ(sx, sy, 20, "#7a1a1e") + circ(sx, sy, 12, "#9a2a2a", 'stroke="#5a1014" stroke-width="2"')
    return out + "</g>"


def quill(x, y, ang):
    return (f'<g transform="translate({x} {y}) rotate({ang})">' + path("M0 0 C30 -40 90 -110 170 -150 C120 -100 90 -50 22 -4 Z", "#f2ecdc")
            + line(0, 0, 60, -54, "#c8b890", 3) + "</g>")


def scroll(x, y, w):
    return (rect(x, y, w, 44, "#e8d8a8", 4) + ell(x, y + 22, 14, 22, "#d8c08a") + ell(x + w, y + 22, 14, 22, "#c8b080")
            + rect(x + w * .45, y, 12, 44, "#8a2a2a") + "".join(line(x + 20, y + 10 + i * 8, x + w - 20, y + 10 + i * 8, "#8a6a40", 1.5, op(".5")) for i in range(3)))


def s15():
    b = wall("#5c4834", "#4e3c2a", "#2c1c14", 600)
    b += glow(1150, 380, 700, "#ffc873", .3)
    b += bookshelf(1450, 600)
    b += frame(120, 110, 240, 180, "#4a4a3a")
    b += desk(760, 560, 1040, "#4a2e1c")
    b += charter(360, 470, 200, 120, -6, 61, seal=True)
    b += charter(560, 452, 210, 130, 4, 62, seal=True)
    b += charter(470, 500, 180, 70, 2, 63, seal=False)
    b += scroll(820, 530, 190)
    b += rect(700, 548, 60, 10, "#7a5a2a", 2) + rect(706, 538, 52, 10, "#5a3a1a", 2)   # stacked boxes of papers
    b += inkwell(1040, 556, 1.0) + quill(1040, 552, 0)
    b += candle(1190, 556, 1.2)
    return b


SCENES = [
    ("07_mustard", s07, False, 3),
    ("08_drought", s08, False, 40),
    ("09_fire", s09, False, 33),
    ("14_barracks", s14, False, 38),
    ("14c_river", s14c, True, 105),
    ("14d_it", s14d, True, 158),
    ("15_documents", s15, False, 1),
]


def main():
    os.makedirs(ART, exist_ok=True)
    meta = []
    for name, fn, is_fig, para in SCENES:
        artlib._ids[0] = 0
        body = fn()
        with open(os.path.join(ART, f"{name}.svg"), "w", encoding="utf-8") as f:
            f.write(svg(body))
    META = {
        "07_mustard": ("VII", 1, False, "A provincial office table with a jar of mustard, bay leaf, a beer barrel and mug, and a window on the town.", "Mustard, bay leaf and beer", "Горчица, лавровый лист и пиво"),
        "08_drought": ("VIII", 1, False, "Cracked dry fields under a huge pale sun, withered crops, and a distant town beneath its bell tower.", "The drought comes to Glupov", "Засуха приходит в Глупов"),
        "09_fire": ("IX", 1, False, "The wooden town burns at night, flames and sparks rising, the bell tower black against the glow.", "The town burns at night", "Город горит ночью"),
        "14_barracks": ("XIV", 1, False, "The town rebuilt as identical grey barracks in straight rows, with sentry boxes, clipped trees and a bleak sky.", "The town becomes barracks", "Город превращён в казармы"),
        "14c_river": ("XIV", 105, True, "The river bursts through a dam of rubble and broken logs, foam pouring across the wreckage.", "The river breaks the dam", "Река прорывает плотину"),
        "14d_it": ("XIV", 158, True, "A huge dark whirlwind comes over the straight rows of grey barracks under a bruised sky.", "A whirlwind over the barracks", "Вихрь над казармами"),
        "15_documents": ("XV", 1, False, "A desk with old charters, wax seals, a quill and inkwell, lit by a single candle.", "Charters, seals and the quill", "Грамоты, печати и перо"),
    }
    for name, fn, is_fig, para in SCENES:
        part, p, fig, alt, cap, cap_ru = META[name][0], META[name][1], META[name][2], META[name][3], META[name][4], META[name][5]
        assert len(alt) <= 170, name
        meta.append({"name": name, "part": part, "para": p, "figure": fig, "alt": alt, "caption": cap, "caption_ru": cap_ru})
    with open(os.path.join(HERE, "art_meta_c.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)
    print("written", len(SCENES), "svg")


if __name__ == "__main__":
    main()

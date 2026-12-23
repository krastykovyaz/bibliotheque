#!/usr/bin/env python3
"""Notes from the House of the Dead, block 5 (chapter I.5): the illustrations WITHOUT people (art_5.py imports this module as H).
Each function returns the SVG body (not wrapped by svg()), 1600x900, flat colours with soft gradients, no people, no text."""
import math
from dead_common import *


# ---------------------------------------------------------------- small helpers local to this block
def _stars(seed, n, ymax, col="#fff8e8"):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, ymax), r.uniform(.8, 2.6), col, op(f"{r.uniform(.4, 1):.2f}")) for _ in range(n))


def _bil(c, u, v):
    """point inside a quad c = [top-left, top-right, bottom-right, bottom-left] at (u across, v down)"""
    tl, tr, br, bl = c
    tx, ty = tl[0] + (tr[0] - tl[0]) * u, tl[1] + (tr[1] - tl[1]) * u
    bx, by = bl[0] + (br[0] - bl[0]) * u, bl[1] + (br[1] - bl[1]) * u
    return tx + (bx - tx) * v, ty + (by - ty) * v


def _qpath(c, f, e=""):
    return path("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in c) + " Z", f, None, 0, e)


def _qat(c, u0, v0, u1, v1, f, e=""):
    return _qpath([_bil(c, u0, v0), _bil(c, u1, v0), _bil(c, u1, v1), _bil(c, u0, v1)], f, e)


def _shirt(x, y, w, h, col):
    """a linen shirt hanging stiff with frozen folds"""
    d = (f"M{x} {y} L{x+w} {y} L{x+w+14} {y+h*.36:.0f} L{x+w-6} {y+h*.46:.0f} L{x+w-10} {y+h} "
         f"L{x+10} {y+h} L{x+6} {y+h*.46:.0f} L{x-14} {y+h*.36:.0f} Z")
    return path(d, col) + line(x + w / 2, y + 4, x + w / 2, y + h * .7, "#00000040", 3) + line(x + 16, y + h * .3, x + 16, y + h * .92, "#ffffff", 3, op(.35))


# ---------------------------------------------------------------- I.5 (para 3): the slop pit in winter
def slop_pit_washing():
    r = R(31)
    b = vgrad(0, 0, W, 520, "#9aaec4", "#cdd7e2", "#eef0ea")
    b += glow(1380, 120, 560, "#fff6e0", .45)
    # the sentry box: only its roof shows above the palisade
    b += rect(1186, 236, 88, 100, "#4a3a2c") + path("M1176 240 L1230 190 L1284 240 Z", "#2e2620") + line(1176, 240, 1284, 240, "#e6ecf4", 6)
    # the palisade of pointed stakes at the back
    b += palisade(0, W, 470, h=230, col="#4a3a2c", seed=2)
    b += rect(0, 452, W, 6, "#e6ecf4", 0, op(.35))
    # ground: trampled grey-blue snow
    b += snow_ground(470, 4, ("#d2dbe6", "#b9c6d6"))
    for _ in range(90):
        x, y = r.uniform(0, W), r.uniform(500, 880)
        b += ell(x, y, r.uniform(7, 15), r.uniform(3, 6), "#6a7484", op(f"{r.uniform(.25, .5):.2f}"))
    b += path("M180 620 C330 600 500 610 660 640", "none", "#9aa8ba", 18, op(.4))
    # the long barrack wall on the left with two small barred windows
    b += path("M-20 306 L290 246 L600 306 Z", "#4a3a2c")
    b += rect(0, 300, 580, 220, "#9a8a70") + rect(0, 514, 580, 8, "#5a4a38")
    b += "".join(rect(x, 300, 4, 214, "#000000", 0, op(.12)) for x in range(20, 580, 44))
    b += window_barred(86, 346, 130, 100) + window_barred(360, 346, 130, 100)
    b += rect(0, 300, 580, 6, "#c8bca0", 0, op(.6))
    # the big boarded pit with the steam of hot water
    b += rect(640, 530, 470, 66, "#5a4232") + rect(652, 542, 446, 42, "#2a2220") + ell(875, 556, 210, 14, "#5e6c78")
    b += "".join(line(x, 530, x, 596, "#3e2c20", 4) for x in range(640, 1112, 46))
    b += rect(640, 596, 470, 20, "#4a3424")
    b += path("M700 530 C680 490 724 466 704 420", "none", "#f0f2f6", 14, op(.45)) + path("M900 530 C880 480 920 450 898 404", "none", "#f0f2f6", 12, op(.35))
    # the two government troughs on trestles, filled with grey water and linen
    b += rect(70, 650, 780, 60, "#7a5a36", 6) + ell(460, 656, 360, 12, "#7e8c98")
    b += rect(120, 710, 26, 150, "#4a3424") + rect(770, 710, 26, 150, "#4a3424") + rect(110, 760, 700, 12, "#5a4030")
    for x, y, w, h, c in ((150, 618, 120, 70, "#e8e4da"), (330, 612, 110, 74, "#d0ccc2"), (482, 626, 120, 68, "#e8e4da"), (650, 616, 110, 72, "#c8c4ba")):
        b += _shirt(x, y, w, h, c)
    b += rect(880, 680, 640, 56, "#7a5a36", 6) + ell(1200, 686, 300, 11, "#7e8c98")
    b += rect(920, 736, 26, 130, "#4a3424") + rect(1450, 736, 26, 130, "#4a3424") + rect(910, 800, 600, 12, "#5a4030")
    for x, y, w, h, c in ((930, 660, 110, 66, "#e8e4da"), (1080, 652, 120, 72, "#d8d4ca"), (1240, 664, 110, 64, "#e8e4da")):
        b += _shirt(x, y, w, h, c)
    # the wooden bucket of hot water with its steam
    b += path("M1000 800 L1080 800 L1070 880 L1010 880 Z", "#8a6a40") + ell(1040, 800, 40, 8, "#6e7c88")
    b += line(1002, 818, 1078, 818, "#4a3420", 5) + line(1006, 852, 1074, 852, "#4a3420", 5)
    b += path("M1040 790 C1020 750 1062 728 1040 690", "none", "#f0f2f6", 10, op(.5)) + path("M1058 786 C1040 760 1078 740 1062 706", "none", "#f0f2f6", 8, op(.35))
    # the washing paddle leaning on the trough
    b += line(1300, 880, 1390, 600, "#6a4a28", 12) + rect(1366, 560, 52, 70, "#8a6a40", 6)
    # the rope between two posts with frozen shirts hanging stiff
    b += rect(1190, 520, 14, 190, "#4a3424") + rect(1496, 520, 14, 190, "#4a3424")
    b += path("M1197 560 Q1350 620 1503 560", "none", "#2e2620", 4)
    for t in (.2, .42, .62, .8):
        x = (1 - t) ** 2 * 1197 + 2 * t * (1 - t) * 1350 + t ** 2 * 1503
        y = (1 - t) ** 2 * 560 + 2 * t * (1 - t) * 620 + t ** 2 * 560
        b += _shirt(x - 30, y + 4, 60, 88, r.choice(["#e8e4da", "#d8d4ca", "#f0ece2"]))
    # the frost on the stones and the pale snow flecks
    b += "".join(circ(r.uniform(0, W), r.uniform(640, 900), r.uniform(1.2, 2.6), "#ffffff", op(f"{r.uniform(.4, .8):.2f}")) for _ in range(60))
    return b


# ---------------------------------------------------------------- I.5 (para 5): the Digest of Laws at night
def special_category_law():
    r = R(21)
    b = vgrad(0, 0, W, H, "#1e1a18", "#0f0c0c")
    # the tall dark shelf fading in shadow, with its bound volumes
    b += rect(880, 60, 720, 600, "#2a1e16", 6)
    for sy in (150, 290, 430, 570):
        b += rect(880, sy, 720, 14, "#4a3424")
        x = 892
        while x < 1586:
            bw = r.uniform(16, 36)
            bh = r.uniform(70, 118)
            b += rect(x, sy - bh, bw, bh, r.choice(["#5a2a24", "#3e2a18", "#2e3a2a", "#6a4a28", "#3a2430", "#4a4032"]), 2)
            b += line(x + 4, sy - bh + 8, x + bw - 4, sy - bh + 8, "#c8a050", 2, op(.55))
            x += bw + r.uniform(1, 4)
    b += rect(880, 60, 720, 600, "#050304", 0, op(.45))
    # a rolled map of Siberia, partly unrolled behind the book
    b += rect(60, 200, 600, 300, "#cdbb8e", 6)
    b += path("M120 260 C200 230 260 290 320 260 S460 230 560 280 S640 380 560 420 S380 400 300 440 S160 410 140 380 Z", "none", "#8a7a52", 4)
    b += path("M200 300 C240 340 230 380 270 410 S330 430 350 470", "none", "#6e8aa6", 3) + path("M480 250 C500 300 470 340 520 370", "none", "#6e8aa6", 3)
    b += rect(42, 186, 40, 330, "#8a6a3a", 14) + rect(640, 186, 40, 330, "#8a6a3a", 14)
    # the study table
    b += ell(820, 720, 760, 110, "#ffb860", op(.07))
    b += rect(0, 650, W, 250, "#4a2e1c") + "".join(line(0, 680 + i * 16, W, 684 + i * 16, "#3a2314", 2, op(.6)) for i in range(14))
    b += rect(0, 640, W, 12, "#6a4630")
    # the open thick book, its pages ruled with tiny lines
    b += rect(370, 640, 850, 40, "#3a2214", 10)
    b += path("M400 470 Q600 440 800 480 L800 668 Q600 636 400 660 Z", "#f2ead6")
    b += path("M800 480 Q1000 440 1200 470 L1200 660 Q1000 636 800 668 Z", "#efe6cc")
    b += path("M770 480 L800 480 L800 668 L770 668 Z", "#000000", None, 0, op(.14)) + path("M800 480 L830 480 L830 668 L800 668 Z", "#000000", None, 0, op(.06))
    rr = R(44)
    for k in range(15):
        y = 500 + k * 11
        for x0, x1 in ((430, 770), (830, 1170)):
            x = x0
            while x < x1 - 20:
                seg = rr.uniform(40, 200)
                b += line(x, y, min(x + seg, x1), y, "#4a4038", 2, op(f"{rr.uniform(.3, .55):.2f}"))
                x += seg + rr.uniform(8, 28)
    # the paragraph marked with a red ribbon
    b += rect(840, 528, 320, 66, "#c04a3a", 0, op(.14))
    b += path("M1000 440 L1022 440 L1024 690 L1011 678 L999 690 Z", "#a82a2a")
    # the brass candlestick with a tallow candle burning
    b += ell(1330, 650, 58, 13, "#b58a42") + rect(1320, 560, 20, 90, "#c89a4a") + ell(1330, 560, 22, 7, "#d8aa5a")
    b += rect(1318, 430, 24, 130, "#f4efe2", 3) + path("M1318 470 q-6 12 0 34", "none", "#e8dcc0", 4)
    b += line(1330, 432, 1330, 420, "#2a1a10", 3)
    b += path("M1330 420 C1346 396 1340 376 1330 364 C1320 376 1314 396 1330 420 Z", "#ffd04a") + ell(1331, 398, 6, 14, "#fff4c8")
    b += glow(1330, 390, 360, "#ffc873", .6) + glow(1330, 380, 70, "#fff4c8", .8)
    # the brass inkwell and the goose-quill at left
    b += rect(186, 600, 90, 52, "#b58a42", 10) + ell(231, 600, 45, 10, "#d8aa5a") + ell(231, 597, 30, 6, "#2a1a10")
    b += rect(214, 580, 34, 22, "#c89a4a", 6) + ell(231, 578, 22, 6, "#d8aa5a")
    b += path("M236 582 C250 500 300 380 390 260", "none", "#f0ead8", 6)
    b += path("M300 410 C340 330 370 300 400 250 C395 300 370 360 318 430 Z", "#e8e2d0") + path("M280 470 C310 420 340 390 372 350", "none", "#d8d0bc", 3)
    b += line(236, 582, 226, 602, "#6a5a40", 3)
    return b


# ---------------------------------------------------------------- I.5 (para 8): the Petersburg side street in snow
YT = lambda x: 120 + 0.447 * (x + 50)      # roofline of the left-hand row, converging on the vanishing point (800, 500)
YB = lambda x: 900 - 0.4706 * (x + 50)     # foot of the left-hand row, converging on the same point


def _facade(x0, x1, h0, h1, col, seed):
    c = [(x0, YT(x0) - h0), (x1, YT(x1) - h1), (x1, YB(x1)), (x0, YB(x0))]
    out = _qpath(c, col)
    out += _qat(c, 0, 0, 1, .05, "#000000", op(.28))
    out += line(c[0][0], c[0][1], c[1][0], c[1][1], "#e6ecf4", 9, op(.85))
    rr = R(seed)
    for row in ((.16, .36), (.46, .7)):
        for k in range(3):
            u0 = .12 + k * .3
            lit = rr.random() < .55
            out += _qat(c, u0, row[0], u0 + .18, row[1], "#ffd98a" if lit else "#262a44", op(".85" if lit else ".9"))
    return out


def _gaslamp(x):
    yb = YB(x)
    s = max(.18, (yb - 500) / 400)
    return (rect(x - 4, yb - 300 * s, 8, 300 * s, "#1c1c26") + ell(x, yb, 14 * s, 4 * s, "#0c0c14")
            + rect(x - 18 * s, yb - 322 * s, 36 * s, 28 * s, "#ffd27a")
            + path(f"M{x-24*s:.1f} {yb-322*s:.1f} L{x:.1f} {yb-344*s:.1f} L{x+24*s:.1f} {yb-322*s:.1f} Z", "#1c1c26")
            + glow(x, yb - 310 * s, 240 * s, "#ffc873", .7))


def _pastry_shop():
    c = [(-50, YT(-50) - 60), (300, YT(300) - 20), (300, YB(300)), (-50, YB(-50))]
    out = _qpath(c, "#6a4a3a") + _qat(c, 0, 0, 1, .05, "#000000", op(.3))
    out += _qat(c, .2, .1, .8, .24, "#3a2418")
    p = _bil(c, .5, .17)
    out += circ(p[0], p[1], 22, "none", 'stroke="#c8903e" stroke-width="9"')
    out += _qat(c, .12, .3, .88, .92, "#ffd27a")
    for v in (.5, .68):
        a, bb = _bil(c, .14, v), _bil(c, .86, v)
        out += line(a[0], a[1], bb[0], bb[1], "#8a5a30", 8)
    cakes = ["#f4d0a0", "#e8a0b0", "#f8e8c0", "#c88a50", "#b8602c"]
    for vc in (.42, .6, .78):
        for k, u in enumerate((.2, .34, .48, .62, .76)):
            p = _bil(c, u, vc)
            out += ell(p[0], p[1], 24, 16, cakes[(k + int(vc * 10)) % len(cakes)])
            out += ell(p[0], p[1] - 6, 13, 6, "#fff6e0", op(.6))
    gp = _bil(c, .5, .6)
    out += glow(gp[0], gp[1], 420, "#ffc873", .45)
    return out


def petersburg_pastry_street():
    b = vgrad(0, 0, W, 620, "#0b1230", "#23356a", "#5a6490")
    b += glow(800, 480, 420, "#ffd8a0", .18)
    # the road and the sidewalks run to the vanishing point
    b += path("M-60 900 L800 500 L1660 900 Z", "#5a6478")
    b += path("M300 900 L790 510", "none", "#2c3446", 10, op(.6)) + path("M1300 900 L810 510", "none", "#2c3446", 10, op(.6))
    rr = R(51)
    for _ in range(260):
        t = rr.uniform(0, 1)
        x = 800 + (rr.uniform(0, 1) - .5) * 2 * 860 * t
        y = 500 + 400 * t
        b += ell(x, y, 6 * (1 + t), 3 * (1 + t), "#2e3648", op(f"{rr.uniform(.3, .6):.2f}"))
    for _ in range(40):
        t = rr.uniform(.1, 1)
        x = 800 + (rr.uniform(0, 1) - .5) * 2 * 800 * t
        b += ell(x, 500 + 400 * t, 40 * t + 6, 8 * t + 2, "#c8d2e0", op(".35"))
    # the church spire at the vanishing point, with its lit windows
    b += rect(766, 220, 68, 280, "#2a3050") + path("M758 222 L800 90 L842 222 Z", "#2a3050") + rect(798, 40, 4, 56, "#2a3050") + line(788, 60, 812, 60, "#2a3050", 4)
    b += rect(790, 300, 20, 30, "#ffd98a", 0, op(".6")) + rect(790, 380, 20, 30, "#ffd98a", 0, op(".5")) + glow(800, 330, 150, "#ffd27a", .3)
    # the houses along the left-hand row, mirrored for the right-hand row
    side = ""
    for x0, x1, h0, h1, col, sd in ((-50, 300, 60, 20, "#7a6040", 3), (300, 420, 20, 20, "#7a5260", 5), (420, 520, 40, 40, "#4a4e62", 7),
                                   (520, 610, 10, 10, "#6e5a46", 9), (610, 700, 30, 30, "#4a4e62", 11)):
        side += _facade(x0, x1, h0, h1, col, sd)
    side += _gaslamp(340) + _gaslamp(640)
    b += side + '<g transform="matrix(-1 0 0 1 1600 0)">' + side + "</g>"
    # the pastry-shop on the near left, with its big warm window and the pretzel sign
    b += _pastry_shop()
    b += snowfall(61, n=150, o=.85)
    return b


# ---------------------------------------------------------------- I.5 (para 11): the convicts' kopeks on the bench
def convict_kopeks():
    r = R(71)
    b = vgrad(0, 0, W, H, "#2a1e16", "#140c08")
    b += '<defs><filter id="kblur"><feGaussianBlur stdDeviation="14"/></filter></defs>'
    b += '<g filter="url(#kblur)">' + rect(0, 150, W, 46, "#4a3424") + rect(0, 196, W, 22, "#2a1c12") + rect(0, 380, W, 30, "#4a3424")
    b += "".join(rect(x, 0, 60, H, "#3a2818") for x in (120, 700, 1380)) + "</g>"
    # the sleeping bench: a rough dark plank with grain and seams
    b += rect(0, 556, W, 8, "#7a5a38") + rect(0, 560, W, 340, "#5a4028")
    b += "".join(path(f"M0 {580 + i * 12} Q400 {576 + i * 12 + (i % 3) * 4} 800 {580 + i * 12} T1600 {580 + i * 12}", "none", "#3a2818", 2, op(".5")) for i in range(26))
    b += rect(520, 560, 6, 340, "#3a2818") + rect(1130, 560, 6, 340, "#3a2818")
    # the blue-checked kerchief, crumpled
    b += ell(760, 710, 200, 82, "#3a5a8a")
    for i in range(-10, 11):
        for j in range(-6, 7):
            x, y = 760 + i * 20, 710 + j * 14
            if ((x - 760) / 200) ** 2 + ((y - 710) / 82) ** 2 < .9 and (i + j) % 2 == 0:
                b += rect(x - 9, y - 7, 18, 14, "#8fb0d8", 0, op(".45"))
    b += path("M600 740 Q700 790 820 770", "none", "#24406a", 6, op(".6"))
    # the thin green bottle, half hidden under the grey jacket
    b += path("M930 700 Q930 668 960 668 L1170 668 Q1190 668 1196 680 L1204 690 L1196 700 L1180 712 L960 712 Q930 712 930 700 Z", "#2e6a3a")
    b += path("M1196 672 L1360 650 L1366 672 L1200 700 Z", "#2e6a3a") + rect(1360, 646, 12, 28, "#2a5a30") + rect(1368, 648, 8, 26, "#c8b070")
    b += line(950, 684, 1160, 684, "#8ad09a", 5, op(".4")) + rect(1020, 676, 80, 24, "#f4efe2", 2, op(".6"))
    b += path("M1000 560 Q1120 520 1260 560 L1320 730 Q1250 790 1120 790 L1040 770 Q990 700 1000 560 Z", "#77716a")
    b += rect(1100, 600, 70, 60, "#8a7a5a", 6) + line(1104, 604, 1166, 604, "#4a4038", 2) + line(1104, 656, 1166, 656, "#4a4038", 2)
    b += path("M1060 600 Q1100 680 1080 770", "none", "#5a5650", 4, op(".6")) + path("M1200 580 Q1230 680 1210 780", "none", "#5a5650", 4, op(".6"))
    b += path("M1290 664 L1360 650 L1366 672 L1296 690 Z", "#2e6a3a")
    # the tin cup with the red berries
    b += path("M246 740 L334 740 L324 830 L256 830 Z", "#9aa4ae") + ell(290, 740, 44, 11, "#c8d0d8") + ell(290, 742, 38, 8, "#6a1a1e")
    b += ell(268, 734, 11, 11, "#c8202e") + ell(292, 728, 12, 12, "#d8303e") + ell(312, 736, 11, 11, "#b81c28") + ell(284, 720, 9, 9, "#e04050")
    b += circ(266, 730, 3, "#ffd0d0") + circ(290, 724, 3, "#ffd0d0") + path("M292 712 q10 -14 22 -6 q-10 8 -22 6 Z", "#4a7a3a")
    # the kopeks: copper coins heaped on the kerchief, with a few silver ones
    coins = []
    for _ in range(46):
        coins.append((760 + r.uniform(-190, 190), 690 + r.uniform(-60, 60), "c"))
    for _ in range(7):
        coins.append((760 + r.uniform(-150, 150), 690 + r.uniform(-50, 50), "s"))
    for x, y, kind in sorted(coins, key=lambda t: t[1]):
        if kind == "c":
            b += circ(x + 3, y + 5, 23, "#000000", op(".3")) + circ(x, y, 23, "#b5723a") + circ(x, y, 23, "none", 'stroke="#e0a060" stroke-width="3"')
            b += circ(x, y, 11, "#8a4e26", op(".5")) + circ(x - 7, y - 8, 5, "#f4d0a0", op(".6"))
        else:
            b += circ(x + 3, y + 5, 22, "#000000", op(".3")) + circ(x, y, 22, "#d8dce4") + circ(x, y, 22, "none", 'stroke="#ffffff" stroke-width="3"')
            b += circ(x, y, 10, "#a8b0bc", op(".7")) + circ(x - 7, y - 8, 5, "#ffffff", op(".8"))
    # the wooden spoon
    b += ell(640, 812, 40, 16, "#a77a4a") + line(676, 818, 820, 840, "#8a5a30", 12)
    # the knotted rag purse
    b += path("M1360 830 C1360 780 1420 770 1450 800 C1480 830 1470 860 1440 870 C1400 880 1360 870 1360 830 Z", "#6a5a48")
    b += path("M1400 790 Q1420 760 1440 790", "none", "#4a3a2a", 6) + line(1420, 800, 1424, 812, "#4a3a2a", 4)
    # the tallow candle stub in its clay holder, with its warm light
    b += glow(180, 520, 400, "#ffcc66", .55)
    b += path("M150 640 L210 640 L200 600 L160 600 Z", "#8a5a34") + ell(180, 640, 34, 9, "#6a4424")
    b += rect(164, 470, 32, 130, "#e8d8a8", 4) + path("M164 520 q-8 14 -2 40", "none", "#f4ecd0", 4)
    b += path("M180 470 C196 440 188 418 180 404 C172 418 164 440 180 470 Z", "#ffd04a") + ell(180, 448, 7, 16, "#fff4c8")
    b += glow(180, 452, 70, "#fff4c8", .7)
    return b


# ---------------------------------------------------------------- I.5 (para 13): the prison yard on a clear frozen night
def night_over_palisade():
    b = vgrad(0, 0, W, 600, "#080a22", "#16204a", "#2e3a6a")
    b += _stars(11, 260, 560)
    b += "".join(circ(x, y, 2.4, "#ffffff") + glow(x, y, 16, "#e8eeff", .5) for x, y in ((180, 90), (560, 40), (930, 210), (1480, 60), (640, 260)))
    # the thin crescent moon
    b += glow(1280, 140, 260, "#e8eeff", .3)
    b += path("M1280 70 A70 70 0 0 0 1280 210 A87.5 87.5 0 0 1 1280 70 Z", "#f4efd8")
    # the faint northern glow at the horizon
    b += ell(800, 470, 1000, 70, "#4ab8a8", op(".18")) + ell(600, 480, 700, 40, "#7ae0b0", op(".14"))
    # the long low whitewashed barrack behind the palisade, with two tiny barred windows glowing tallow gold
    b += path("M150 334 L800 286 L1450 334 Z", "#3a3028") + rect(170, 330, 1100, 130, "#c4bca4") + rect(170, 330, 1100, 6, "#8a8270")
    for x in (240, 640, 1280, 1420):
        b += rect(x, 350, 36, 34, "#2a2218") + rect(x + 4, 354, 28, 26, "#1a1c24")
    for x in (480, 1040):
        b += rect(x, 346, 40, 36, "#2a2218") + rect(x + 4, 350, 32, 28, "#ffd27a") + line(x + 20, 350, x + 20, 378, "#3a2a18", 3) + line(x + 4, 364, x + 36, 364, "#3a2a18", 3)
        b += glow(x + 20, 364, 120, "#ffc873", .5)
    # the palisade of tall pointed stakes across the middle
    b += palisade(0, W, 640, h=230, col="#4a3a2c", seed=2)
    # the snowy yard in blue shadow, with the footpaths
    b += snow_ground(640, 9, ("#7e8eac", "#5e6e92"))
    b += rect(0, 640, W, 26, "#1a2440", 0, op(".45"))
    b += path("M640 900 L730 660 L800 660 L920 900 Z", "#a6b4cc", None, 0, op(".4"))
    b += path("M1200 900 L1120 700 L1100 700 L1060 900 Z", "#a6b4cc", None, 0, op(".25"))
    b += ell(800, 760, 800, 120, "#9ab0d8", op(".12"))
    r = R(12)
    b += "".join(circ(r.uniform(0, W), r.uniform(650, 900), r.uniform(1, 2.4), "#ffffff", op(f"{r.uniform(.3, .7):.2f}")) for _ in range(70))
    # the sentry box with a faint lantern, at the right
    b += path("M1386 524 L1450 470 L1514 524 Z", "#2a2018") + rect(1400, 520, 100, 120, "#4a3a2c") + rect(1420, 545, 60, 40, "#ffb860", 0, op(".55"))
    b += circ(1452, 600, 9, "#ffd27a") + glow(1452, 600, 80, "#ffc873", .5)
    return b

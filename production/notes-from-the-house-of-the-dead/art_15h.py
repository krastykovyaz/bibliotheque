#!/usr/bin/env python3
"""Notes from the House of the Dead, block 15h: the pictures of plan_15 WITHOUT people (publishers_desk, cabbage_bowl, hot_yard_anguish, yard_after_the_drum).
Each function returns the svg body (1600x900); the block wraps it with svg()."""
import math
from dead_common import *


def b15h_quad(tl, tr, br, bl, f, e=""):
    pts = [tl, tr, br, bl]
    return path("M" + " L".join(f"{p[0]:.1f} {p[1]:.1f}" for p in pts) + " Z", f, None, 0, e)


def b15h_lerp(a, b_, t):
    return (a[0] + (b_[0] - a[0]) * t, a[1] + (b_[1] - a[1]) * t)


def b15h_clouds(seed, y0, y1, n, col="#ffffff", o=.6):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(-60, W + 60), r.uniform(y0, y1)
        rx, ry = r.uniform(90, 200), r.uniform(12, 24)
        out += ell(x, y, rx, ry, col, op(f"{o:.2f}")) + ell(x + rx * .35, y - ry * .7, rx * .55, ry * .9, col, op(f"{o:.2f}"))
    return out


def b15h_barrack(x0, x1, top, base, wins, door):
    """long low whitewashed barrack with a hipped roof, barred windows and a half-open door into black"""
    wt = top + 40
    b = rect(x0 - 14, top, x1 - x0 + 28, 30, "#5e4c38") + rect(x0 - 14, top + 30, x1 - x0 + 28, 10, "#3a2c20")
    b += vgrad(x0, wt, x1 - x0, base - wt, "#d6bc92", "#b89a70")
    b += "".join(line(x, wt, x, base, "#8a6c48", 2, op(.35)) for x in range(int(x0) + 36, int(x1), 42))
    b += rect(x0, wt, 12, base - wt, "#8a6a44") + rect(x1 - 12, wt, 12, base - wt, "#8a6a44")
    for wx in wins:
        b += window_barred(wx, wt + 40, 74, 52, night=True)
    b += rect(door - 8, base - 118, 76, 8, "#6a4a30") + rect(door - 8, base - 110, 8, 110, "#6a4a30") + rect(door + 60, base - 110, 8, 110, "#6a4a30")
    b += rect(door, base - 110, 60, 110, "#120c0a")
    b += path(f"M{door} {base - 110} L{door + 36} {base - 104} L{door + 36} {base} L{door} {base} Z", "#6e4c2c")
    b += "".join(line(door + 4, base - 90 + k * 16, door + 30, base - 90 + k * 16, "#4a3018", 2) for k in range(5))
    b += rect(x0, base - 6, x1 - x0, 6, "#6a5034", 0, op(.6))
    return b


def b15h_well(cx, base_y):
    """stone well with a wooden sweep: posts, cross-beam, lever with a counterweight and a bucket hanging into the shaft"""
    top = base_y - 60
    pivot_y = top - 135
    b = ell(cx + 10, base_y + 4, 76, 14, "#000000", op(.3))
    b += rect(cx - 52, top, 104, 60, "#8a8478") + "".join(line(cx - 52, top + 12 + k * 14, cx + 52, top + 12 + k * 14, "#5a5448", 2, op(.6)) for k in range(4))
    b += ell(cx, base_y, 52, 13, "#5a5448")
    b += ell(cx, top, 52, 14, "#a8a292") + ell(cx, top + 2, 38, 9, "#0e0c0a") + ell(cx, top + 4, 34, 6, "#2a3a44")
    b += line(cx - 44, top, cx - 44, pivot_y, "#5a3e24", 10) + line(cx + 44, top, cx + 44, pivot_y, "#5a3e24", 10)
    b += line(cx - 58, pivot_y, cx + 58, pivot_y, "#4a3018", 12)
    far, near = (cx - 80, pivot_y - 170), (cx + 40, pivot_y + 85)
    b += line(far[0], far[1], near[0], near[1], "#5a3e24", 10)
    b += ell(far[0], far[1], 18, 13, "#4a3420") + circ(cx, pivot_y, 7, "#3a2a18")
    b += line(near[0], near[1], near[0], near[1] + 16, "#6a5030", 3)
    b += path(f"M{near[0] - 18:.0f} {near[1] + 16:.0f} L{near[0] + 18:.0f} {near[1] + 16:.0f} L{near[0] + 14:.0f} {near[1] + 58:.0f} L{near[0] - 12:.0f} {near[1] + 58:.0f} Z", "#8a6a40")
    b += line(near[0] - 16, near[1] + 30, near[0] + 16, near[1] + 30, "#4a3420", 3)
    return b


def b15h_tip(seed, x0, k, base, h):
    """top point of stake k of palisade(x0, ..., base, h, seed=seed): same random sequence as artlib palisade"""
    r = R(seed)
    for _ in range(k + 1):
        hh = h + r.uniform(-14, 14)
    return x0 + 27 * k + 13, base - hh - 24


# ---------------------------------------------------------------- II.7 (paragraph 1): the late man's desk at night
def publishers_desk():
    r = R(41)
    b = vgrad(0, 0, W, 700, "#100d18", "#1c1626", "#2a2030")
    b += "".join(line(x, 0, x, 690, "#000000", 3, op(.22)) for x in range(300, 1000, 110))
    # the dark bookshelf edge at left, its spines in muted colours
    b += rect(-10, 40, 250, 660, "#150c08", 6)
    cols = ["#5a2a2a", "#2e4a3a", "#7a5a2a", "#3a3a5a", "#4a3020", "#6a4a3a", "#2a3a2e", "#8a6a3a"]
    for y in (60, 220, 380, 540):
        yb = y + 120
        x = 4
        while x < 232:
            w_ = r.uniform(11, 26)
            h_ = r.uniform(84, 112)
            c = r.choice(cols)
            b += rect(x, yb - h_, w_, h_, c, 2) + rect(x, yb - h_ + 10, w_, 3, "#d8b870", e=op(".45"))
            x += w_ + 2
        b += rect(0, yb, 240, 10, "#2a1a10")
    # the night window at right: deep blue, a few snowflakes, roofs against the sky
    wx, wy, ww, wh = 1010, 110, 360, 360
    b += rect(wx - 16, wy - 16, ww + 32, wh + 32, "#2a1a12", 4)
    b += vgrad(wx, wy, ww, wh, "#050a20", "#15234e", "#2a3e74")
    b += path(f"M{wx} {wy + wh} L{wx} {wy + wh - 70} L{wx + 50} {wy + wh - 70} L{wx + 50} {wy + wh - 112} L{wx + 120} {wy + wh - 112} "
              f"L{wx + 120} {wy + wh - 62} L{wx + 200} {wy + wh - 62} L{wx + 200} {wy + wh - 100} L{wx + 270} {wy + wh - 100} "
              f"L{wx + 270} {wy + wh - 52} L{wx + ww} {wy + wh - 52} L{wx + ww} {wy + wh} Z", "#0b1230")
    b += "".join(circ(r.uniform(wx + 6, wx + ww - 6), r.uniform(wy + 6, wy + wh - 60), r.uniform(1.6, 3.8), "#f4f8ff",
                      op(f"{r.uniform(.35, .9):.2f}")) for _ in range(46))
    b += line(wx + ww / 2, wy, wx + ww / 2, wy + wh, "#2a1a12", 10) + line(wx, wy + wh * .36, wx + ww, wy + wh * .36, "#2a1a12", 8)
    b += rect(wx - 30, wy + wh + 10, ww + 60, 18, "#3a261c", 4)
    b += ell(wx + 70, wy + wh + 6, 16, 4, "#ffffff", op(".8")) + ell(wx + 250, wy + wh + 5, 12, 3, "#ffffff", op(".7"))
    # the writing desk, seen from slightly above and in front
    b += vgrad(0, 690, W, 110, "#6a4428", "#3e2614")
    b += "".join(path(f"M0 {y0} " + " ".join(f"Q{x} {y0 + r.uniform(-5, 5):.0f} {x + 100} {y0 + r.uniform(-3, 3):.0f}" for x in range(0, W, 100)),
                      "none", "#2a170a", 2, op(f"{r.uniform(.25, .5):.2f}")) for y0 in range(700, 800, 9))
    b += line(0, 690, W, 690, "#8a5a34", 4, op(".5"))
    b += vgrad(0, 800, W, 100, "#2e1c10", "#140a06") + line(0, 800, W, 800, "#8a5a34", 3, op(".5"))
    # warm pool of candlelight on the desk
    b += ell(760, 748, 520, 70, "#ffc873", op(".10"))
    # the stack of manuscript pages, tied with string
    TL, TR, BR, BL = (300, 706), (612, 700), (630, 756), (314, 764)
    off = lambda p, i: (p[0] + i * 2.2, p[1] - i * 1.4)
    for i in range(6):
        b += b15h_quad(off(TL, i), off(TR, i), off(BR, i), off(BL, i), "#e6d8b6" if i % 2 == 0 else "#efe4c8")
    T = [off(p, 5) for p in (TL, TR, BR, BL)]
    for k, t in enumerate((.18, .3, .42, .55, .68, .8, .92)):
        p1, p2 = b15h_lerp(T[0], T[3], t), b15h_lerp(T[1], T[2], t)
        b += line(p1[0] + 10, p1[1], p2[0] - (14 if k % 2 else 40), p2[1], "#3a2a20", 2, op(f"{.45 + .1 * (k % 3):.2f}"))
    for f_ in (.28, .72):
        p1, p2 = b15h_lerp(T[0], T[1], f_), b15h_lerp(T[3], T[2], f_)
        b += line(p1[0], p1[1], p2[0], p2[1], "#9a6a3a", 5)
    b += ell(b15h_lerp(T[0], T[1], .5)[0], b15h_lerp(T[0], T[1], .5)[1] + 4, 9, 6, "#a8784a")
    # the open letter from Siberia with its broken wax seal
    LT, LR, LB, LL = (690, 730), (904, 720), (914, 778), (700, 790)
    b += ell(806, 792, 150, 12, "#000000", op(".25"))
    b += b15h_quad(LT, LR, LB, LL, "#f3ead4")
    for t in (.3, .45, .6, .75):
        p1, p2 = b15h_lerp(LT, LL, t), b15h_lerp(LR, LB, t)
        b += line(p1[0] + 16, p1[1], p2[0] - 22 - 30 * (t > .5), p2[1], "#3a2a20", 2, op(".5"))
    b += circ(797, 752, 12, "#8a1e1e") + circ(818, 762, 10, "#7a1616") + line(806, 742, 812, 772, "#f3ead4", 3)
    # the inkpot, the goose quill, the brass candlestick
    b += path("M1150 752 L1150 724 Q1152 708 1180 708 Q1208 708 1210 724 L1210 752 Z", "#3a3848")
    b += ell(1180, 752, 32, 8, "#24202e") + ell(1180, 712, 28, 7, "#0e0a14")
    b += path("M1186 700 C1212 626 1262 548 1322 494", "none", "#f2ece0", 5)
    b += path("M1186 700 C1236 630 1296 560 1350 498 C1302 540 1252 602 1186 700 Z", "#f2ecdc", None, 0, op(".92"))
    b += path("M1186 700 C1240 636 1290 580 1340 510", "none", "#c8bca0", 2, op(".6"))
    b += ell(1000, 772, 44, 11, "#8a6a30") + ell(1000, 762, 26, 6, "#b58a42")
    b += candle(1000, 772, 2.4)
    # ink drops and blots on the wood
    b += ell(1100, 790, 10, 4, "#0e0a14", op(".8")) + circ(1132, 788, 3, "#0e0a14") + ell(620, 778, 8, 3, "#0e0a14", op(".7"))
    b += glow(1000, 640, 560, "#ffb860", .2)
    return b


# ---------------------------------------------------------------- II.7 (paragraph 10): the cabbage soup on the table
def cabbage_bowl():
    r = R(7)
    b = vgrad(0, 0, W, 580, "#7a6a52", "#9a8a70", "#8a7a62")
    b += "".join(ell(r.uniform(0, W), r.uniform(60, 500), r.uniform(40, 110), r.uniform(20, 50), "#a09078", op(".25")) for _ in range(10))
    # the barred window high on the left, cold glass with a faint gold tint
    wx, wy, ww, wh = 70, 60, 340, 230
    b += rect(wx, wy, ww, wh, "#4a3a2c") + vgrad(wx + 8, wy + 8, ww - 16, wh - 16, "#e8f2ee", "#ffe0a0")
    b += "".join(rect(wx + 8 + (ww - 16) * k / 4 - 3, wy + 8, 6, wh - 16, "#1a1a1e") for k in (1, 2, 3)) + rect(wx + 8, wy + wh / 2 - 3, ww - 16, 6, "#1a1a1e")
    b += rect(wx - 16, wy + wh + 6, ww + 32, 16, "#3a261c", 4)
    # the light falling from the window across the table, and a patch on the wall
    b += path("M70 296 L410 296 L820 900 L330 900 Z", "#fff0c0", None, 0, op(".10"))
    b += ell(470, 310, 80, 56, "#fff0c0", op(".12"))
    # the big iron cauldron on a shelf, out of focus
    b += rect(1040, 400, 400, 16, "#5a4028", 3) + rect(1080, 416, 14, 40, "#4a3420") + rect(1360, 416, 14, 40, "#4a3420")
    b += path("M1150 400 C1136 330 1170 280 1250 276 C1330 280 1366 330 1352 400 Z", "#2a2622")
    b += ell(1250, 278, 102, 18, "#4a4440") + ell(1250, 276, 88, 12, "#1a1816")
    b += path("M1140 330 C1110 320 1110 360 1150 366", "none", "#2a2622", 8) + path("M1360 330 C1392 320 1392 360 1352 366", "none", "#2a2622", 8)
    b += path("M1184 360 C1190 380 1310 380 1316 360", "none", "#3a3430", 5) + rect(1200, 340, 100, 4, "#8a7a5a", 0, op(".35"))
    # the table: scarred, knotted wood, its back lip and the grain
    b += rect(0, 572, W, 14, "#4a3018")
    b += vgrad(0, 586, W, 314, "#8a6a44", "#6a4c2e")
    b += "".join(path(f"M0 {y0:.0f} " + " ".join(f"Q{x} {y0 + r.uniform(-6, 6):.0f} {x + 100} {y0 + r.uniform(-4, 4):.0f}" for x in range(100, W + 100, 100)),
                      "none", "#4a2e18", 2, op(f"{r.uniform(.25, .45):.2f}")) for y0 in [r.uniform(600, 900) for _ in range(26)])
    for _ in range(26):
        x, y = r.uniform(0, W), r.uniform(600, 900)
        b += line(x, y, x + r.uniform(40, 160), y + r.uniform(-10, 10), "#3a2412", r.uniform(2, 4), op(f"{r.uniform(.3, .6):.2f}"))
    for kx, ky in ((140, 640), (1230, 860), (1460, 650), (640, 900)):
        b += ell(kx, ky, 16, 9, "#3e2814") + ell(kx, ky, 9, 4, "#2a1a0c")
    # the dented tin bowl of thin soup, a wisp of steam rising
    cx, cy = 800, 640
    b += ell(cx + 20, 792, 250, 30, "#2a1a0c", op(".45"))
    b += path(f"M{cx - 232} {cy} C{cx - 214} {cy + 120} {cx - 110} {cy + 158} {cx} {cy + 158} C{cx + 110} {cy + 158} {cx + 214} {cy + 120} {cx + 232} {cy} Z", "#8e949c")
    b += path(f"M{cx - 190} {cy + 20} C{cx - 170} {cy + 100} {cx - 120} {cy + 130} {cx - 96} {cy + 136}", "none", "#d4d8de", 10, op(".6"))
    b += ell(cx + 96, cy + 70, 26, 14, "#6a7078", op(".6"))
    b += ell(cx, cy, 232, 62, "#b4bac2") + ell(cx, cy + 4, 212, 50, "#7a8290") + ell(cx, cy + 8, 200, 44, "#a6b28e") + ell(cx - 30, cy + 4, 140, 28, "#b8c49c", op(".5"))
    for lx, ly, rx_, ry_, a, col in ((cx - 90, cy + 6, 52, 16, -14, "#b8c890"), (cx + 60, cy + 14, 58, 15, 10, "#a6bc7a"),
                                    (cx + 6, cy - 12, 44, 12, -4, "#c4d29a"), (cx - 18, cy + 24, 36, 10, 18, "#9ab476")):
        b += ell(lx, ly, rx_, ry_, col, f'transform="rotate({a} {lx} {ly})"')
        b += line(lx - rx_ * .8, ly, lx + rx_ * .8, ly, "#7a9454", 2, f'transform="rotate({a} {lx} {ly})" opacity=".7"')
    b += ell(cx + 36, cy + 30, 22, 8, "#8a7a6a") + ell(cx + 34, cy + 28, 12, 4, "#c8b8a8", op(".7")) + ell(cx - 70, cy + 40, 14, 5, "#8a7a6a")
    b += "".join(path(f"M{cx + dx} {cy - 30} C{cx + dx - 40} {cy - 90} {cx + dx + 40} {cy - 130} {cx + dx} {cy - 180} S{cx + dx - 30} {cy - 260} {cx + dx + 10} {cy - 300}",
                      "none", "#f4f4ee", 5, op(".22")) for dx in (-20, 24))
    # the wooden spoon, the board of coarse rye bread, the pinch of grey salt
    b += ell(1076, 800, 42, 20, "#2a1a0c", f'transform="rotate(-20 1076 800)" opacity=".4"')
    b += ell(1062, 790, 40, 20, "#a87a44", 'transform="rotate(-20 1062 790)"')
    b += path("M1090 782 L1340 700", "none", "#8a5a30", 22) + path("M1090 776 L1336 696", "none", "#c89a60", 5, op(".6"))
    b += path("M180 800 L560 790 L580 840 L190 860 Z", "#b08a58")
    b += "".join(line(200 + k * 60, 806 + k * 2, 210 + k * 60, 852, "#8a6a40", 2, op(".5")) for k in range(5))
    bx, by = 330, 780
    b += ell(bx + 10, by + 40, 160, 34, "#2a1a0c", op(".4"))
    b += path(f"M{bx - 150} {by + 10} C{bx - 160} {by - 70} {bx - 40} {by - 110} {bx + 40} {by - 96} C{bx + 140} {by - 84} {bx + 170} {by - 10} {bx + 150} {by + 30} "
              f"C{bx + 60} {by + 56} {bx - 90} {by + 54} {bx - 150} {by + 10} Z", "#5a3a22")
    b += path(f"M{bx - 120} {by - 20} C{bx - 100} {by - 70} {bx - 20} {by - 86} {bx + 30} {by - 80}", "none", "#7a5232", 8, op(".7"))
    for _ in range(40):
        a_ = r.uniform(0, 2 * math.pi)
        d_ = math.sqrt(r.uniform(0, 1))
        px, py = bx + math.cos(a_) * d_ * 120, by + math.sin(a_) * d_ * 40
        b += circ(px, py, r.uniform(2, 4.5), r.choice(["#2a1a0c", "#8a6a4a", "#3a2414"]), op(f"{r.uniform(.5, .9):.2f}"))
    b += "".join(circ(560 + r.uniform(-30, 30), 814 + r.uniform(-8, 8), r.uniform(1.4, 2.4), "#d8d8d0", op(".9")) for _ in range(22))
    return b


# ---------------------------------------------------------------- II.7 (paragraph 46): the hot yard in August
def hot_yard_anguish():
    r = R(46)
    b = vgrad(0, 0, W, 420, "#f4ecd4", "#eee2c4", "#e2d2aa")
    b += glow(1300, 150, 620, "#fffbe8", .9) + circ(1300, 150, 36, "#fffdf2")
    b += b15h_clouds(12, 40, 160, 4, "#fffaf0", .35)
    b += rect(0, 300, W, 130, "#fbf4dc", 0, op(".32"))
    # ground: dusty ochre, paler toward the palisade
    b += vgrad(0, 556, W, 344, "#dcb47e", "#b48450")
    b += "".join(ell(r.uniform(0, W), r.uniform(600, 900), r.uniform(4, 14), r.uniform(2, 6), r.choice(["#8a7050", "#c4a070"]), op(".55")) for _ in range(60))
    b += "".join(line(r.uniform(0, W), y0, r.uniform(0, W), y0 + r.uniform(-6, 6), "#8a6a44", 2, op(".3")) for y0 in [r.uniform(580, 900) for _ in range(20)])
    # the long palisade across the back, with the gate
    b += palisade(0, W, 560, h=300, col="#4a3c30", seed=4)
    b += gate(800, 560, 1.0)
    # a single crow on the tip of a stake
    tx, ty = b15h_tip(4, 0, 21, 560, 300)
    b += ell(tx - 4, ty - 12, 20, 10, INK) + circ(tx + 12, ty - 20, 9, INK) + path(f"M{tx + 20} {ty - 22} L{tx + 32} {ty - 18} L{tx + 20} {ty - 15} Z", INK)
    b += path(f"M{tx - 20} {ty - 12} L{tx - 42} {ty - 4} L{tx - 18} {ty - 6} Z", INK) + line(tx, ty - 2, tx, ty + 2, INK, 2)
    # the two barracks, left and right, with barred windows and dark doors
    b += b15h_barrack(-10, 470, 350, 560, (60, 190), 330)
    b += b15h_barrack(1150, 1610, 340, 560, (1190, 1480), 1330)
    # the well with its sweep, the water bucket on the ground
    b += ell(1076, 664, 92, 16, "#2a3658", op(".3"))
    b += b15h_well(1010, 650)
    b += ell(640, 738, 50, 11, "#2a3658", op(".35"))
    b += path("M600 668 L672 668 L664 730 L608 730 Z", "#9a7a4a") + ell(636, 668, 36, 8, "#3a5a6a") + ell(636, 670, 28, 5, "#5a7a8a")
    b += line(602, 684, 670, 684, "#4a3420", 4) + line(606, 708, 667, 708, "#4a3420", 4)
    # the forgotten cap in the dust, straw scraps
    b += ell(400, 800, 44, 22, "#6a6258") + path("M352 806 Q400 828 448 806 Q440 814 400 818 Q360 816 352 806 Z", "#4a4438")
    b += "".join(line(x, y, x + r.uniform(14, 30), y + r.uniform(-4, 4), "#d8b870", 2, op(".85")) for x, y in [(r.uniform(260, 1000), r.uniform(700, 880)) for _ in range(20)])
    # contact shadows and the hard shadows of the palisade and barracks
    b += rect(0, 556, W, 20, "#2a3658", 0, op(".30"))
    b += path("M-10 560 L470 560 L560 610 L-10 612 Z", "#2a3658", None, 0, op(".22"))
    b += path("M1150 560 L1610 560 L1610 612 L1080 622 Z", "#2a3658", None, 0, op(".22"))
    b += glow(1300, 140, 380, "#fff8e4", .25)
    return b


# ---------------------------------------------------------------- II.7 (paragraph 99): the yard after the work parties
def yard_after_the_drum():
    r = R(99)
    b = vgrad(0, 0, W, 420, "#8ec0e0", "#c6e0f0", "#eef0e4")
    b += b15h_clouds(21, 40, 190, 4, "#ffffff", .6)
    b += vgrad(0, 556, W, 344, "#d8b67e", "#b08650")
    b += "".join(ell(r.uniform(0, W), r.uniform(600, 900), r.uniform(4, 14), r.uniform(2, 6), r.choice(["#8a7050", "#c4a070"]), op(".5")) for _ in range(50))
    # the palisade, with the open gate in the middle (steppe road seen through it)
    b += palisade(0, 700, 560, h=300, col="#4a3c30", seed=6) + palisade(860, W, 560, h=300, col="#4a3c30", seed=7)
    b += vgrad(704, 246, 152, 314, "#c4dcea", "#b8d08a", "#d4c088")
    b += rect(704, 400, 152, 30, "#9ab070", 0, op(".6")) + path("M720 560 L780 420 L826 420 L856 560 Z", "#e0c890")
    b += line(748, 560, 790, 420, "#c8a870", 2, op(".6")) + line(818, 560, 830, 420, "#c8a870", 2, op(".6"))
    b += rect(686, 226, 190, 20, "#4a3a2c", 4) + rect(686, 236, 18, 324, "#3a2c22") + rect(858, 236, 18, 324, "#3a2c22")
    b += rect(644, 268, 52, 292, "#5a4430", 2) + rect(864, 268, 52, 292, "#5a4430", 2)
    # the guardhouse at left: low whitewashed timber, barred door left open a crack
    b += path("M96 474 L270 390 L444 474 Z", "#5a4a36") + rect(96, 470, 348, 10, "#3a2c20")
    b += rect(120, 480, 300, 120, "#d8ccb0") + "".join(line(120, y, 420, y, "#b0a078", 3, op(".6")) for y in range(496, 600, 18))
    b += rect(120, 480, 14, 120, "#8a7050") + rect(406, 480, 14, 120, "#8a7050")
    b += window_barred(150, 500, 64, 46, night=True)
    b += rect(258, 520, 72, 80, "#14100c") + path("M258 520 L290 528 L290 600 L258 600 Z", "#6a4a30")
    b += "".join(line(x, 524, x, 600, "#3a2818", 3) for x in (270, 282))
    b += path("M110 598 L420 598 L480 620 L130 624 Z", "#2a3658", None, 0, op(".28"))
    # the empty bench at the right, with the big drum and its two sticks
    b += rect(1100, 662, 22, 238, "#6a4c2a") + rect(1420, 662, 22, 238, "#6a4c2a")
    b += rect(1080, 640, 380, 20, "#8a6a3c", 3) + rect(1080, 658, 380, 6, "#5a3e22")
    b += ell(1210, 656, 180, 16, "#2a3658", op(".3"))
    b += rect(1130, 540, 160, 100, "#9a2e24", 4) + ell(1210, 540, 80, 22, "#5a3a20") + ell(1210, 541, 70, 17, "#efe6cc")
    b += path("M1130 640 A80 22 0 0 0 1290 640", "none", "#6a2018", 4)
    b += path("M1130 552 L1150 610 L1170 552 L1190 610 L1210 552 L1230 610 L1250 552 L1270 610 L1290 552", "none", "#d8c080", 3, op(".8"))
    b += rect(1130, 584, 160, 6, "#c79a4a")
    b += line(1120, 528, 1292, 500, "#9a6a3a", 9) + line(1296, 536, 1140, 516, "#9a6a3a", 8)
    b += circ(1292, 500, 8, "#e8d8b0") + circ(1140, 516, 7, "#e8d8b0")
    # two worn bast shoes and a trampled paper in the dust
    b += path("M600 820 C596 800 630 796 650 806 C672 816 668 840 646 846 C622 850 602 840 600 820 Z", "#9a7a4a")
    b += line(606, 818, 646, 826, "#5a4226", 2, op(".7")) + line(612, 832, 648, 828, "#5a4226", 2, op(".6"))
    b += path("M694 846 C690 826 722 822 742 832 C764 842 760 866 738 872 C714 876 696 866 694 846 Z", "#8a6a40")
    b += line(700, 844, 740, 852, "#5a4226", 2, op(".7"))
    b += ell(490, 812, 52, 12, "#8a7450", op(".3"))
    b += b15h_quad((440, 790), (520, 782), (528, 826), (448, 834), "#efe6d0")
    b += "".join(line(452, 798 + k * 9, 518, 794 + k * 9, "#5a4a3a", 2, op(".5")) for k in range(3))
    # the sunbeam through the dusty air, with the motes in it
    b += path("M640 0 L820 0 L1140 900 L760 900 Z", "#fff4c8", None, 0, op(".14"))
    for _ in range(60):
        y = r.uniform(0, 880)
        xl, xr = 640 + 120 * y / 900, 820 + 320 * y / 900
        b += circ(r.uniform(xl, xr), y, r.uniform(1.2, 3.2), "#fffbea", op(f"{r.uniform(.25, .6):.2f}"))
    b += glow(1400, 120, 420, "#fff6dc", .3)
    return b

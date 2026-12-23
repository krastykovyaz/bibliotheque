#!/usr/bin/env python3
"""Notes from the House of the Dead, block 9h (chapter I.11): the pictures WITHOUT people, the entries of plan_9.json with "people": false.
holiday_yard_calm, playbill_table, gate_evening_glow, painted_curtain, kedril_props_still.
Each function returns the SVG body (artlib.svg adds the frame and the vignette); coordinates 0..1600 x 0..900. No people, no lettering. Helpers are prefixed b9h_."""
import math
from dead_common import *


def b9h_star(x, y, r, col, inner=.45):
    pts = []
    for i in range(10):
        rad = r if i % 2 == 0 else r * inner
        a = -math.pi / 2 + i * math.pi / 5
        pts.append(f"{x + rad * math.cos(a):.1f} {y + rad * math.sin(a):.1f}")
    return path("M" + " L".join(pts) + " Z", col)


def b9h_poly(pts, f, s=None, w=0, e=""):
    return path("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z", f, s, w, e)


def b9h_lerp(a, b, t):
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)


# ---------------------------------------------------------------- holiday_yard_calm
def _b9h_yt(x):
    """top line of the left barracks' yard wall"""
    return 330 + (x + 20) * 110 / 640


def _b9h_yb(x):
    """foot line of the left barracks' yard wall"""
    return 760 - (x + 20) * 160 / 640


def b9h_barrack(seed, chimney=False):
    """a long log barracks along the left of the yard; its yard wall runs from the near edge (x -20) to the far end (x 620). The right one is this drawn mirrored."""
    r = R(seed)
    b = ""
    xa, xb = -40, 640
    # snow-capped roof, a dark band of shingles under the white cap
    b += path(f"M{xa} {_b9h_yt(xa) - 72:.0f} L{xb} {_b9h_yt(xb) - 72:.0f} L{xb} {_b9h_yt(xb) + 8:.0f} L{xa} {_b9h_yt(xa) + 8:.0f} Z", "#3a3432")
    b += path(f"M{xa} {_b9h_yt(xa) - 72:.0f} L{xb} {_b9h_yt(xb) - 72:.0f} L{xb} {_b9h_yt(xb) - 52:.0f} L{xa} {_b9h_yt(xa) - 52:.0f} Z", "#f2f6fa")
    if chimney:
        b += rect(292, 240, 24, 92, "#4a3428") + rect(288, 234, 32, 9, "#f2f6fa")
        b += path("M304 230 C292 200 326 186 314 158 C304 132 336 116 340 90", "none", "#e6ecf4", 7, op(.5))
        b += path("M304 230 C318 204 290 176 304 150 C316 124 302 102 320 80", "none", "#e6ecf4", 11, op(.22))
    # the wall of dark timber with its log courses
    b += b9h_poly([(-20, _b9h_yt(-20)), (620, _b9h_yt(620)), (620, _b9h_yb(620)), (-20, _b9h_yb(-20))], "#5a4130")
    for f in (.12, .26, .4, .54, .68, .82):
        def y0(x, f=f):
            return _b9h_yt(x) + f * (_b9h_yb(x) - _b9h_yt(x))
        b += line(-20, y0(-20), 620, y0(620), "#2a1a10", 4, op(.6))
        b += line(-20, y0(-20) + 4, 620, y0(620) + 4, "#8a6a4a", 2, op(.35))
    # tallow-lit windows, in perspective
    def tp(x):
        return _b9h_yt(x) + .2 * (_b9h_yb(x) - _b9h_yt(x))

    def bt(x):
        return _b9h_yt(x) + .44 * (_b9h_yb(x) - _b9h_yt(x))
    for xs, ww in ((60, 80), (196, 66), (318, 56), (436, 46)):
        xc = xs + ww / 2
        b += glow(xc, (tp(xc) + bt(xc)) / 2, 90 + ww, "#ffc873", .45)
        b += b9h_poly([(xs, tp(xs)), (xs + ww, tp(xs + ww)), (xs + ww, bt(xs + ww)), (xs, bt(xs))], "#ffc24a", "#2a1a10", 5)
        b += b9h_poly([(xs + 6, tp(xs) + 6), (xs + ww - 6, tp(xs + ww) + 6), (xs + ww - 6, bt(xs + ww) - 6), (xs + 6, bt(xs) - 6)], "#ffe49a", e=op(.7))
        mid0 = (tp(xs) + bt(xs)) / 2
        mid1 = (tp(xs + ww) + bt(xs + ww)) / 2
        b += line(xc, tp(xc), xc, bt(xc), "#2a1a10", 4) + line(xs, mid0, xs + ww, mid1, "#2a1a10", 4)
        b += ell(xc, bt(xc) + 6, ww * .75, 7, "#f4f8fc")
        b += ell(xc, bt(xc) + 24, ww * 1.1, 12, "#ffd27a", op(.22))
    # snow drifts piled against the foot of the wall
    for x in range(-10, 640, 34):
        b += ell(x + r.uniform(-6, 6), _b9h_yb(x) + 4 + r.uniform(0, 6), r.uniform(30, 46), r.uniform(5, 8), "#e8eef6", op(.8))
        b += ell(x + 8, _b9h_yb(x) + 10, 24, 4, "#7f98b6", op(.3))
    return b


def _b9h_sentry_box(x, y, s=1.0):
    """striped sentry box beside the gate; (x, y) = its floor"""
    b = ""
    for k in range(5):
        b += rect(-40 + k * 16, -150, 16, 150, "#e8e0cc" if k % 2 else "#2a2420")
    b += b9h_poly([(-50, -150), (0, -190), (50, -150)], "#3a3430") + b9h_poly([(-50, -150), (0, -190), (50, -150), (44, -146), (0, -180), (-44, -146)], "#f2f6fa")
    b += rect(-14, -122, 28, 28, "#ffc24a", 2) + line(0, -122, 0, -94, "#2a1a10", 3)
    b += rect(-30, -26, 60, 6, "#3a2c22")
    return g(b, x, y, s)


def _b9h_gate_open(x, y, s=1.0):
    """the heavy gate of the palisade, its two leaves standing a crack apart, the light coming through the crack"""
    b = glow(6, -180, 150, "#ffc060", .6)
    b += rect(-130, -400, 260, 30, "#4a3a2c", 4)
    b += rect(-100, -360, 98, 360, "#4a3828") + rect(14, -360, 94, 360, "#4a3828")
    b += rect(-2, -360, 16, 360, "#ffd27a") + line(6, -360, 6, 0, "#ffe9b0", 3, op(.7))
    for yy in (-300, -170, -40):
        b += rect(-100, yy, 98, 10, "#2a2420") + rect(14, yy, 94, 10, "#2a2420")
    b += circ(-14, -180, 7, "#8a8a92") + circ(14, -180, 7, "#8a8a92")
    b += b9h_poly([(-130, -400), (0, -456), (130, -400)], "#5a4a3a")
    b += b9h_poly([(-130, -400), (0, -456), (130, -400), (120, -398), (0, -440), (-120, -398)], "#f2f6fa")
    return g(b, x, y, s)


def holiday_yard_calm():
    # the sky: deep blue high up, pale green-blue low down, the first star
    b = vgrad(0, 0, W, 560, "#1f3358", "#3d5d82", "#8fb0ae", "#d4e2d8")
    b += ell(420, 380, 420, 10, "#e8f0ee", op(.35)) + ell(1180, 300, 380, 8, "#f0f6f2", op(.3))
    r = R(21)
    for _ in range(26):
        b += circ(r.uniform(0, W), r.uniform(10, 230), r.uniform(.8, 1.8), "#ffffff", op(f"{r.uniform(.3, .8):.2f}"))
    b += glow(1240, 118, 70, "#fff8e0", .7) + b9h_star(1240, 118, 10, "#fffbe8")
    # far hills, then the snow of the yard
    b += hill(470, "#7d96aa", 11, amp=16) + hill(500, "#63798f", 12, amp=12)
    b += vgrad(0, 520, W, 380, "#9fb6cd", "#e9f0f6")
    for _ in range(16):
        b += ell(r.uniform(0, W), r.uniform(560, 880), r.uniform(60, 140), r.uniform(8, 16), "#ffffff", op(.4))
    # the palisade of dark pointed stakes behind everything
    b += palisade(-10, W + 10, 560, h=200, col="#2a1f1a", seed=2)
    # the far barrack end with its porch and the lantern, the trodden path to its door
    b += rect(624, 430, 352, 150, "#6a4e3a") + "".join(line(624, 430 + k * 25, 976, 430 + k * 25, "#3e2a1e", 3, op(.5)) for k in range(1, 6))
    b += b9h_poly([(610, 440), (800, 352), (990, 440), (990, 452), (800, 364), (610, 452)], "#3a3432")
    b += b9h_poly([(610, 440), (800, 352), (990, 440), (980, 438), (800, 358), (620, 438)], "#f2f6fa")
    b += rect(776, 500, 48, 84, "#2e1e14", 2) + rect(784, 508, 32, 76, "#c88a3a", 0, op(.35))
    b += rect(748, 486, 104, 10, "#3a2c22") + rect(750, 494, 8, 90, "#3a2c22") + rect(842, 494, 8, 90, "#3a2c22")
    b += b9h_poly([(780, 588), (820, 588), (985, 900), (615, 900)], "#b5c3d4")
    b += line(780, 588, 615, 900, "#8fa2ba", 4, op(.6)) + line(820, 588, 985, 900, "#8fa2ba", 4, op(.6))
    for k in range(18):
        t = (k + .5) / 18
        yy = 600 + t * 300
        sc = .4 + t * .9
        b += ell(800 - 12 * sc, yy, 8 * sc, 4 * sc, "#8fa2ba", op(.5)) + ell(800 + 12 * sc, yy + 16 * sc, 8 * sc, 4 * sc, "#8fa2ba", op(.5))
    # the two long barracks, left and right (the right one is the left one mirrored)
    b += b9h_barrack(31, chimney=True)
    b += g(b9h_barrack(32), 1600, 0, 1.0, -1)
    # the lantern hanging over the porch
    b += line(800, 496, 800, 512, "#2a1e16", 3) + b9h_poly([(786, 514), (800, 500), (814, 514)], "#2a1e16")
    b += rect(789, 514, 22, 30, "#2a1e16", 3) + rect(794, 520, 12, 20, "#ffd27a")
    b += glow(800, 528, 170, "#ffc060", .7)
    # a forgotten sledge at the lower left, a snow shovel stuck in a drift at the right
    b += ell(230, 882, 170, 14, "#8ea4bc", op(.5))
    b += path("M60 858 Q70 880 110 880 L330 880 Q350 880 352 862", "none", "#3a2818", 10)
    b += rect(110, 812, 200, 16, "#8a6234", 3) + rect(120, 834, 190, 14, "#7a5228", 3)
    b += line(120, 812, 110, 858, "#5a3a20", 8) + line(300, 812, 310, 858, "#5a3a20", 8)
    b += ell(1420, 846, 200, 44, "#f4f8fc") + ell(1420, 858, 200, 30, "#b8c8da", op(.6))
    b += line(1436, 600, 1466, 760, "#6a4a2a", 11) + line(1420, 600, 1452, 600, "#6a4a2a", 12)
    b += b9h_poly([(1446, 758), (1490, 758), (1494, 812), (1456, 828)], "#8e969c") + line(1446, 758, 1490, 758, "#c8ced4", 3)
    # thin smoke from the chimney is in the barrack; a few flakes in the still air
    b += snowfall(41, n=40, o=.5)
    return b


# ---------------------------------------------------------------- playbill_table
def playbill_table():
    # the dark barrack wall with a hint of a plank-bed, and a barred window of night blue
    b = barrack_wall("#5e4a38", fy=560)
    b += plank_bed(300, 560, 520)
    b += window_barred(1060, 96, 230, 170, night=True)
    # the rough plank table top, its boards running towards the viewer
    b += vgrad(0, 600, W, 300, "#8a6a3c", "#5a3e22")
    for xb in range(-200, 1800, 110):
        b += line(xb, 600, 800 + (xb - 800) * 1.5, 900, "#3a2614", 3, op(.45))
    b += rect(0, 596, W, 8, "#b08a56")
    # the big sheet of grey paper, its ruled lines and decorative border
    sheet = [(360, 628), (1040, 612), (1110, 842), (312, 868)]
    b += b9h_poly([(x + 10, y + 12) for x, y in sheet], "#2a1c12", e=op(.35))
    b += b9h_poly(sheet, "#cfccc0", "#8a8478", 2)
    for i in range(1, 15):
        t = i / 15
        lft = b9h_lerp(sheet[0], sheet[3], t)
        rgt = b9h_lerp(sheet[1], sheet[2], t)
        mx, my = (lft[0] + rgt[0]) / 2, (lft[1] + rgt[1]) / 2
        sg = -7 if i % 2 else 7
        b += path(f"M{lft[0]:.0f} {lft[1]:.0f} Q{mx:.0f} {my + sg:.0f} {rgt[0]:.0f} {rgt[1]:.0f}", "none", "#3d3d58", 2.5, op(.45))
    border = [b9h_lerp(p, (800, 740), .045) for p in sheet]
    b += b9h_poly(border, "none", "#5a5a6e", 5)
    for px, py in border:
        b += circ(px, py, 5, "#5a5a6e")
    # a flourish across the head of the sheet, an ink blot
    b += path("M560 690 C640 660 700 712 760 682 S900 662 940 700", "none", "#2e2e44", 4, op(.7))
    b += ell(700, 764, 12, 8, "#2e2e44", op(.5)) + ell(1000, 748, 8, 6, "#2e2e44", op(.45))
    # the tin mug on the corner, its shadow
    b += ell(436, 754, 44, 12, "#000", op(.35))
    b += rect(394, 680, 72, 68, "#a9b0ba", 6) + path("M466 696 q26 4 22 22 q-4 16 -24 14", "none", "#8a9098", 7)
    b += ell(430, 680, 36, 9, "#e6eaf0") + ell(430, 748, 36, 9, "#7d848e") + line(408, 690, 408, 740, "#f4f8fc", 4, op(.7))
    # the small ink bottle, and the goose quill laid across the sheet
    b += ell(956, 796, 30, 8, "#000", op(.3))
    b += rect(930, 718, 44, 74, "#22402f", 8) + rect(946, 690, 12, 34, "#22402f", 3) + rect(943, 676, 18, 16, "#6a4226", 4)
    b += rect(934, 738, 36, 46, "#1a1a2c", 6) + rect(936, 746, 32, 20, "#efe6d2", 2)
    b += path("M968 716 C1010 690 1060 680 1140 672", "none", "#efe6d2", 14, op(.95))
    b += path("M968 716 C1010 690 1060 680 1140 672", "none", "#a8946a", 3)
    b += b9h_poly([(962, 716), (976, 710), (972, 724)], "#2a2420")
    # the convict's grey cap and the crumpled blue paper bag at the edges
    b += ell(150, 826, 110, 14, "#000", op(.3))
    b += path("M60 800 Q70 700 150 694 Q230 700 238 800 Z", "#77716a") + path("M50 800 Q150 822 250 800 L246 812 Q150 834 54 812 Z", "#5a5650")
    b += path("M68 780 Q150 796 236 780 L236 792 Q150 808 68 792 Z", "#4a4640")
    b += b9h_poly([(1440, 900), (1468, 820), (1500, 800), (1528, 836), (1566, 790), (1600, 812), (1600, 900)], "#4f6f9c")
    b += b9h_poly([(1500, 800), (1528, 836), (1520, 852), (1496, 830)], "#7594bc", e=op(.6))
    b += line(1490, 830, 1520, 870, "#2a3f66", 2, op(.6)) + line(1550, 840, 1570, 880, "#2a3f66", 2, op(.6))
    # the tallow candle in its iron holder at the right, with drippings and its glow
    b += tallow(1420, 640, 2.2)
    b += b9h_poly([(1392, 640), (1448, 640), (1436, 660), (1404, 660)], "#3a3436")
    b += ell(1420, 662, 34, 8, "#2e2a2c")
    b += path("M1412 600 Q1418 618 1412 630 Q1406 618 1412 600 Z", "#f4ecd6") + path("M1430 610 Q1434 622 1430 632 Q1426 622 1430 610 Z", "#f4ecd6")
    # a crumpled scrap, a dropped ink-drip, a spilled spot of ink on the sheet
    b += ell(560, 800, 26, 18, "#e6e2d6") + path("M548 796 Q560 786 572 796 M552 806 Q566 816 578 804", "none", "#a8a296", 2)
    b += ell(1012, 808, 7, 5, "#2e2e44", op(.8)) + circ(1000, 812, 3, "#2e2e44")
    # warm light of the candle over the sheet and the table
    b += glow(1200, 700, 560, "#ffcc66", .22)
    return b


# ---------------------------------------------------------------- gate_evening_glow
def gate_evening_glow():
    # the sunset band: deep blue high up, red and gold at the steppe
    b = vgrad(0, 0, W, 620, "#1c2a58", "#3c4a86", "#8a5a8a", "#e0725a", "#ffc27a")
    b += ell(420, 200, 360, 12, "#f6b890", op(.35)) + ell(1200, 160, 300, 10, "#ffd0a0", op(.3)) + ell(760, 260, 500, 8, "#e88a8a", op(.3))
    b += glow(1020, 360, 520, "#ffb060", .6) + circ(1020, 360, 58, "#ffe6a0")
    b += hill(520, "#6d5f86", 41, amp=20) + hill(560, "#4f4a72", 42, amp=16)
    # the snow of the yard, warm where the light falls on it
    b += vgrad(0, 640, W, 260, "#e4c2b0", "#8ea4c6")
    # the high palisade of pointed stakes across the picture
    b += palisade(-10, W + 10, 650, h=300, col="#2c1e18", seed=4)
    # the guard-house on the left, its chimney smoking, its window lit
    b += rect(170, 512, 320, 138, "#5a4232")
    for k in range(1, 7):
        b += line(170, 512 + k * 21, 490, 512 + k * 21, "#2e2018", 3, op(.6))
    b += path("M150 516 L330 420 L510 516 Z", "#3a3430")
    b += b9h_poly([(146, 514), (330, 416), (514, 514), (506, 512), (330, 424), (154, 512)], "#f2f6fa")
    b += rect(420, 420, 28, 56, "#4a3a30") + rect(416, 414, 36, 8, "#f2f6fa")
    b += path("M434 412 C420 380 452 360 438 330 C426 300 456 280 470 250", "none", "#e8e0e8", 7, op(.5))
    b += path("M434 412 C446 384 418 352 432 326 C444 300 430 276 448 248", "none", "#e8e0e8", 10, op(.25))
    b += rect(262, 546, 80, 62, "#ffc24a") + line(302, 546, 302, 608, "#3a2418", 4) + line(262, 577, 342, 577, "#3a2418", 4)
    b += glow(302, 577, 170, "#ffb040", .6)
    b += rect(400, 560, 56, 90, "#2a1c14")
    # the striped sentry box and the gate standing open a crack
    b += _b9h_sentry_box(960, 650, 1.0)
    b += _b9h_gate_open(760, 650, 1.2)
    # a lantern just lit on its post at the right
    b += rect(1174, 370, 12, 280, "#4a3a2c") + rect(1174, 370, 3, 280, "#8a6a4a", 0, op(.6)) + line(1180, 400, 1244, 400, "#4a3a2c", 8)
    b += line(1240, 400, 1240, 436, "#3a2e24", 2) + b9h_poly([(1224, 438), (1240, 420), (1256, 438)], "#2a1e16")
    b += rect(1226, 438, 28, 40, "#2a1e16", 3) + rect(1231, 444, 18, 28, "#ffd27a")
    b += glow(1240, 460, 220, "#ffb050", .7)
    # the trodden path from the gate across the snow to the foreground
    b += b9h_poly([(740, 650), (790, 650), (1000, 900), (480, 900)], "#b8a6b8")
    b += line(740, 650, 480, 900, "#8f7f94", 4, op(.6)) + line(790, 650, 1000, 900, "#8f7f94", 4, op(.6))
    r = R(44)
    for _ in range(24):
        t = r.uniform(.1, 1)
        yy = 660 + t * 240
        xx = 765 + (yy - 650) / 250 * r.uniform(-80, 80)
        b += ell(xx, yy, 8 * (.4 + t), 4 * (.4 + t), "#9a8898", op(.4))
    # the foreground drifts in warm and blue shadow
    b += ell(330, 760, 260, 36, "#f4e6dc", op(.7)) + ell(330, 774, 260, 14, "#7f93b8", op(.3))
    b += ell(1240, 800, 320, 40, "#f4e6dc", op(.7)) + ell(1240, 818, 320, 16, "#7f93b8", op(.35))
    b += glow(760, 700, 300, "#ffb070", .25)
    b += snowfall(45, n=50, o=.45)
    return b


# ---------------------------------------------------------------- painted_curtain
def _b9h_bench(x, y, w):
    """plain kitchen bench in the foreground: a plank seat on two trestle legs"""
    b = rect(x, y, w, 22, "#9a7a4a", 4) + rect(x, y + 22, w, 6, "#6a4a2a")
    b += rect(x + 30, y + 28, 16, 900 - y - 28, "#5a3e22") + rect(x + w - 46, y + 28, 16, 900 - y - 28, "#5a3e22")
    b += ell(x + w / 2, y + 2, w * .4, 3, "#c8a870", op(.5))
    return b


def _b9h_chair(x, y):
    """empty wooden chair, seat at y"""
    b = rect(x - 34, y, 68, 12, "#8a6a4a", 3)
    b += rect(x - 30, y - 100, 8, 100, "#6a4a2a") + rect(x + 22, y - 100, 8, 100, "#6a4a2a") + rect(x - 30, y - 100, 60, 12, "#7a5a3a", 3)
    b += rect(x - 30, y + 12, 7, 56, "#5a3e22") + rect(x + 23, y + 12, 7, 56, "#5a3e22")
    b += line(x - 26, y + 40, x + 26, y + 40, "#5a3e22", 4)
    return b


def _b9h_bunk(y):
    """a tier of the plank-beds along the left wall: plank, dark board, rolled coat"""
    return rect(-10, y, 250, 14, "#8a6a3c", 3) + rect(-10, y + 14, 250, 10, "#5a3e22") + rect(0, y - 16, 150, 16, "#9a8a78", 6)


def painted_curtain():
    # the ceiling and the smoky vault
    b = vgrad(0, 0, W, 60, "#1c1614", "#2c2220")
    b += barrack_wall("#4a3a2c", fy=600)
    # the great curtain: patches of old canvas across the whole width, painted in naive colours
    b += rect(0, 40, W, 560, "#2e4f86")
    r = R(55)
    for _ in range(70):
        b += b9h_star(r.uniform(40, W - 40), r.uniform(70, 250), r.uniform(5, 9), "#f2c24a")
    b += hill(420, "#4f9a4a", 61, amp=22) + hill(490, "#3e8a46", 62, amp=14)
    b += tree(170, 600, 420, trunk="#6a4a2a", leaf=("#3fa04a", "#58b04a", "#2f8a40"), seed=5)
    b += tree(1430, 600, 380, trunk="#6a4a2a", leaf=("#3fa04a", "#58b04a", "#2f8a40"), seed=7)
    b += tree(470, 600, 240, trunk="#6a4a2a", leaf=("#5aa84a", "#7ab84a", "#4a9a3a"), seed=9)
    # the arbour, an arch of wood with vines and flowers
    b += path("M600 600 L600 380 Q800 280 1000 380 L1000 600", "none", "#8a5a2a", 20)
    for k in range(20):
        t = k / 19
        x = 600 + 400 * t
        y = (1 - t) ** 2 * 380 + 2 * t * (1 - t) * 280 + t * t * 380
        b += ell(x, y - 8, 22, 11, "#4a9a40") + circ(x + 6, y - 14, 4, "#f2c24a" if k % 3 == 0 else "#f0a0b0")
    # the pond with reflected stars, and the foot-cloth at the bottom edge
    b += ell(800, 530, 210, 28, "#3a7ab8") + ell(800, 522, 170, 12, "#7ab0e0", op(.6))
    for x in (720, 800, 880):
        b += line(x - 30, 524, x + 30, 524, "#f2c24a", 2, op(.8))
    b += rect(0, 556, W, 44, "#8a6a3c") + path("M0 572 Q100 556 200 572 T400 572 T600 572 T800 572 T1000 572 T1200 572 T1400 572 T1600 572", "none", "#5a8a4a", 6, op(.6))
    b += "".join(ell(x, 600, 30, 10, "#6a4a2a") for x in range(0, W + 60, 60))
    # seams between the patches, and the roller at the top with gathered scallops
    for x in (130, 290, 420, 640, 880, 1010, 1190, 1330, 1480):
        b += b9h_poly([(x - 3, 40), (x + 3, 40), (x + r.uniform(-8, 8) + 2, 600), (x + r.uniform(-8, 8) - 2, 600)], "#1e1410", e=op(.22))
    b += rect(0, 24, W, 22, "#6a4a2a", 8) + "".join(ell(x + 30, 46, 30, 10, "#4a2e18") for x in range(0, W, 60))
    # the bunks along the left wall
    b += _b9h_bunk(430) + _b9h_bunk(530)
    # the floor boards and the candle stubs on the stage edge
    b += vgrad(0, 600, W, 300, "#5a4030", "#241812")
    for yy in (640, 690, 750, 820):
        b += line(0, yy, W, yy + 6, "#2a1c12", 3, op(.4))
    for i in range(10):
        x = 90 + i * 160
        b += ell(x, 606, 16, 5, "#8a8a92") + tallow(x, 606, .9)
    b += glow(800, 600, 600, "#ffb860", .18)
    # the two plain kitchen benches and the empty chairs
    b += _b9h_bench(60, 760, 460) + _b9h_bench(1080, 780, 480)
    b += _b9h_chair(620, 846) + _b9h_chair(780, 850) + _b9h_chair(940, 846)
    # the stove at the far right
    b += stove(1520, 600, .66)
    return b


# ---------------------------------------------------------------- kedril_props_still
def kedril_props_still():
    # the back wall: a horse-cloth carpet hung across it, with diamonds and a fringe
    b = vgrad(0, 0, W, 620, "#2a1a14", "#4a2a20")
    b += rect(0, 0, 1050, 600, "#7a2630")
    for k, ix in enumerate(range(-20, 1080, 84)):
        for row, iy in enumerate(range(-20, 620, 76)):
            ox = 42 if row % 2 else 0
            cx, cy = ix + ox, iy + 38
            col = ("#c8a040", "#2a4a6a", "#e0c070", "#b0402a")[(k + row) % 4]
            b += b9h_poly([(cx, cy - 34), (cx + 30, cy), (cx, cy + 34), (cx - 30, cy)], col, e=op(.85))
    b += rect(0, 0, 1050, 26, "#2a1410") + rect(1020, 0, 30, 600, "#2a1410")
    b += path("M600 200 L640 230 L620 262 L660 290 L640 320", "none", "#2a1410", 4, op(.6))
    b += "".join(line(x, 600, x, 620, "#e8d8a8", 3) for x in range(0, 1050, 12))
    # the wretched wooden screen at the right, with the red-orange hell-light behind it
    b += glow(1260, 420, 340, "#ff5a20", .6)
    b += rect(1230, 230, 60, 380, "#ff6a2a") + rect(1238, 300, 44, 280, "#ffb050", 0, op(.7))
    b += rect(1090, 170, 140, 440, "#6a5034") + "".join(line(1090 + k * 20, 170, 1090 + k * 20 + (k % 2) * 4, 610, "#3a2818", 3, op(.7)) for k in range(7))
    b += line(1200, 300, 1215, 380, "#ff8a3a", 2, op(.6)) + line(1160, 470, 1172, 520, "#ff8a3a", 2, op(.5))
    b += rect(1290, 170, 100, 440, "#5a4430") + "".join(line(1290 + k * 18, 170, 1290 + k * 18 + (k % 3) * 3, 610, "#2e2014", 3, op(.7)) for k in range(6))
    b += b9h_poly([(1290, 170), (1390, 170), (1390, 240), (1340, 220), (1290, 250)], "#2a1e16")
    # the floor boards, the warm candle light
    b += vgrad(0, 600, W, 300, "#4a3224", "#1c120c")
    for yy in (650, 720, 800):
        b += line(0, yy, W, yy + 4, "#2a1a10", 3, op(.4))
    b += glow(560, 380, 520, "#ffcc66", .22)
    # the plain rough table, its shadow
    b += ell(660, 880, 520, 30, "#000", op(.35))
    b += rect(250, 600, 840, 34, "#9a7442", 4) + line(250, 604, 1090, 604, "#c89a60", 3, op(.7))
    b += rect(250, 634, 840, 200, "#5a4028")
    for x in range(270, 1090, 74):
        b += line(x, 640, x, 834, "#3a2818", 3, op(.6))
    b += rect(268, 834, 26, 66, "#3a2818") + rect(1046, 834, 26, 66, "#3a2818")
    # two candles on the table, flickering
    b += tallow(300, 600, 1.5) + tallow(1030, 600, 1.3)
    # the roast chicken on the blue paper, the paper wrapped over its left half
    b += b9h_poly([(340, 600), (420, 572), (600, 566), (700, 574), (730, 600)], "#4f6f9c")
    b += ell(540, 556, 120, 42, "#c8782e") + ell(560, 540, 70, 22, "#e6a85a") + ell(520, 552, 98, 30, "#b8602a", op(.3))
    b += ell(648, 524, 42, 20, "#b8602a", 'transform="rotate(-38 648 524)"') + ell(640, 520, 30, 14, "#d07a36", 'transform="rotate(-38 640 520)"')
    b += line(668, 506, 690, 486, "#f2ece0", 9) + circ(694, 482, 7, "#f2ece0")
    b += path("M430 530 Q470 500 520 520", "none", "#a85a22", 16)
    b += b9h_poly([(400, 570), (460, 520), (520, 560), (520, 600), (380, 600)], "#4f6f9c")
    b += line(410, 580, 470, 540, "#9ab8d8", 3, op(.7)) + line(440, 596, 500, 560, "#9ab8d8", 3, op(.6))
    # the dark green wine bottle and the glass beside it
    b += rect(756, 486, 68, 114, "#1d4a30", 14) + rect(788, 392, 24, 100, "#1d4a30", 6) + rect(784, 384, 32, 12, "#24583a", 3)
    b += rect(762, 520, 56, 40, "#efe6cf", 2) + rect(766, 500, 6, 84, "#6a9a78", 0, op(.6))
    b += ell(790, 602, 40, 6, "#000", op(.3))
    b += b9h_poly([(904, 470), (900, 510), (904, 520), (930, 552), (956, 520), (960, 510), (956, 470)], "#d8ece4", e=op(.55))
    b += b9h_poly([(904, 520), (930, 552), (956, 520)], "#5a1420")
    b += ell(930, 470, 30, 7, "#eef8f2") + line(930, 552, 930, 596, "#c8e0d4", 4) + ell(930, 598, 24, 6, "#c8e0d4")
    b += line(912, 480, 914, 530, "#ffffff", 3, op(.5))
    # the leather portmanteau open on the floor at the left, a crumpled shirt in it
    b += ell(170, 884, 150, 14, "#000", op(.4))
    b += rect(40, 760, 260, 120, "#6a4226", 12) + rect(40, 800, 260, 3, "#4a2e18", 0, op(.6))
    b += b9h_poly([(40, 760), (64, 650), (286, 640), (300, 760)], "#7a4e2c")
    b += rect(120, 650, 12, 110, "#3a2214") + rect(200, 650, 12, 110, "#3a2214")
    b += b9h_poly([(56, 700), (70, 660), (280, 652), (292, 700)], "#3a2214")
    b += ell(112, 716, 38, 14, "#e6e0d2") + ell(176, 710, 34, 13, "#efeae0") + ell(240, 716, 28, 11, "#e6e0d2")
    b += line(96, 712, 124, 722, "#b8b0a0", 2) + line(160, 706, 190, 716, "#b8b0a0", 2) + line(226, 712, 252, 720, "#b8b0a0", 2)
    b += circ(56, 790, 8, "#d8b040") + circ(286, 790, 8, "#d8b040")
    # the stool with the battered hat and the footman's cap on it
    b += rect(1138, 760, 12, 140, "#5a3e22") + rect(1232, 760, 12, 140, "#5a3e22") + ell(1190, 758, 84, 18, "#8a6a40")
    b += ell(1190, 900, 90, 10, "#000", op(.3))
    b += rect(1140, 688, 70, 70, "#3e3630", 10) + ell(1175, 758, 62, 12, "#2e2824")
    b += path("M1160 690 Q1176 700 1192 690", "none", "#2a2420", 4) + line(1150, 700, 1170, 716, "#8a7a5a", 3)
    b += path("M1222 758 Q1222 700 1262 700 Q1302 700 1302 758 Z", "#2a4a5a")
    b += b9h_poly([(1218, 758), (1262, 778), (1306, 758), (1306, 770), (1262, 790), (1218, 770)], "#16161a")
    b += rect(1222, 746, 80, 8, "#c8a040", 2) + circ(1262, 712, 5, "#d8b040")
    return b

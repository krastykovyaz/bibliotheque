#!/usr/bin/env python3
"""Notes from the House of the Dead, block 4 (I.4): the illustrations WITHOUT people (art_4.py imports this module as H4).
Pictures: locked_barrack_dusk, dagestan_road, paper_and_testament. Helper names are prefixed b4h_."""
from dead_common import *
import math

b4h_LEFT_EDGE = [(560, 0), (600, 120), (540, 220), (580, 330), (520, 420), (470, 500), (380, 620), (250, 760), (120, 900)]
b4h_RIGHT_EDGE = [(1060, 0), (1010, 110), (1070, 230), (1030, 340), (1100, 430), (1140, 520), (1240, 640), (1380, 780), (1500, 900)]


def b4h_ex(edge, y):
    """x of a polyline edge [(x, y), ...], sorted by y, at height y"""
    for (x0, y0), (x1, y1) in zip(edge, edge[1:]):
        if y0 <= y <= y1:
            return x0 + (x1 - x0) * (y - y0) / ((y1 - y0) or 1)
    return edge[-1][0]


def b4h_spline(pts, ws, n=10):
    """Catmull-Rom curve through pts; ws = the width at each point. Returns [(x, y, w), ...]"""
    out = []
    m = len(pts)
    for i in range(m - 1):
        p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, m - 1)]
        for k in range(n):
            t = k / n
            t2, t3 = t * t, t * t * t
            x = .5 * (2 * p1[0] + (p2[0] - p0[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 + (3 * p1[0] - p0[0] - 3 * p2[0] + p3[0]) * t3)
            y = .5 * (2 * p1[1] + (p2[1] - p0[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 + (3 * p1[1] - p0[1] - 3 * p2[1] + p3[1]) * t3)
            out.append((x, y, ws[i] + (ws[i + 1] - ws[i]) * t))
    out.append((pts[-1][0], pts[-1][1], ws[-1]))
    return out


def b4h_side(S, f):
    """points at the fraction f of the width beside the centre line S (negative f: the other side)"""
    out = []
    for i, (x, y, w) in enumerate(S):
        a, c = S[max(i - 1, 0)], S[min(i + 1, len(S) - 1)]
        dx, dy = c[0] - a[0], c[1] - a[1]
        d = math.hypot(dx, dy) or 1
        out.append((x - dy / d * w * f, y + dx / d * w * f))
    return out


def b4h_poly(pts):
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"


def b4h_open(pts):
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)


def b4h_ribbon(S, f=.5):
    """a band of width w (times f on each side) along the curve S"""
    return b4h_poly(b4h_side(S, f) + b4h_side(S, -f)[::-1])


# ---------------------------------------------------------------- common pieces
def b4h_pine(x, base, h, dark="#1a3026", light="#3c6a4e"):
    b = rect(x - h * .025, base - h * .14, h * .05, h * .16, "#2a1e18")
    for k in range(5):
        yb = base - h * .12 - k * h * .15
        hw = h * .21 * (1 - k * .14)
        apex = yb - h * .34
        b += path(f"M{x - hw:.1f} {yb:.1f} L{x:.1f} {apex:.1f} L{x + hw:.1f} {yb:.1f} Q{x:.1f} {yb + h * .05:.1f} {x - hw:.1f} {yb:.1f} Z", dark)
        b += path(f"M{x:.1f} {apex:.1f} L{x + hw:.1f} {yb:.1f} L{x + hw * .35:.1f} {yb - h * .02:.1f} Z", light, e=op(.55))
    return b


def b4h_peak(x, y, hw, col, cap, base=560):
    """a far peak with a jagged snow cap; its right flank catches the low sun"""
    b = path(f"M{x - hw:.0f} {base} L{x - hw * .5:.0f} {y + hw * .95:.0f} L{x - hw * .2:.0f} {y + hw * .6:.0f} L{x:.0f} {y:.0f} "
             f"L{x + hw * .3:.0f} {y + hw * .55:.0f} L{x + hw * .6:.0f} {y + hw * .8:.0f} L{x + hw:.0f} {base} Z", col)
    b += path(f"M{x:.0f} {y:.0f} L{x - hw * .48:.0f} {y + hw * .62:.0f} L{x - hw * .2:.0f} {y + hw * .48:.0f} L{x - hw * .06:.0f} {y + hw * .66:.0f} "
              f"L{x + hw * .16:.0f} {y + hw * .46:.0f} L{x + hw * .5:.0f} {y + hw * .7:.0f} Z", cap)
    b += path(f"M{x:.0f} {y:.0f} L{x + hw * .5:.0f} {y + hw * .7:.0f} L{x + hw * .16:.0f} {y + hw * .46:.0f} Z", "#ffd8b0", e=op(.7))
    return b


def b4h_boulder(x, y, r):
    return ell(x + r * .15, y + r * .4, r * 1.1, r * .3, "#000", op(.35)) + ell(x, y, r, r * .7, "#6a6480") + ell(x - r * .3, y - r * .28, r * .55, r * .3, "#9a90a8", op(.7))


def b4h_bush(x, y, r, seed):
    q = R(seed)
    b = ell(x, y + r * .15, r * 1.25, r * .3, "#000", op(.35))
    for _ in range(9):
        b += ell(x + q.uniform(-r, r), y - q.uniform(0, r * .6), r * q.uniform(.36, .56), r * q.uniform(.28, .4), q.choice(["#2e4a36", "#3e5a40", "#1e3428"]))
    b += ell(x - r * .25, y - r * .45, r * .3, r * .16, "#5e7e5c", op(.6))
    return b


def b4h_aul(x, y, s=1.0):
    """a far stone village on a ledge of the cliff: flat-roofed huts and a squat tower with one lit window"""
    b = rect(-96, -6, 192, 14, "#8a7a6a", 3) + rect(-90, 8, 180, 8, "#3a3044", 3)
    for hx, w, h in ((-88, 36, 26), (-46, 30, 20), (-12, 40, 30), (34, 30, 22), (70, 26, 18)):
        b += rect(hx, -h, w, h, "#b8a07c") + rect(hx + w * .62, -h, w * .38, h, "#8a7258")
        b += rect(hx - 3, -h - 5, w + 6, 6, "#6a5a48") + rect(hx + w * .22, -h * .6, 6, 7, "#2a2236")
    b += rect(-16, -66, 24, 60, "#a8906c") + rect(0, -66, 8, 60, "#8a7258", e=op(.6)) + rect(-20, -72, 32, 8, "#6a5a48")
    b += rect(-6, -40, 8, 10, "#ffd070", 0, op(.95)) + glow(-2, -35, 46, "#ffc860", .6)
    return g(b, x, y, s)


# ---------------------------------------------------------------- I.4 (ch. 4): the locked barrack at dusk
def b4h_lit(x, y, w, h):
    """a small barred window lit by a tallow candle inside, with its glow on the logs"""
    b = rect(x - 9, y - 9, w + 18, h + 18, "#2a1e16", 4)
    b += vgrad(x, y, w, h, "#ffe39a", "#f0b04e", "#c8782a")
    b += line(x + w / 2, y, x + w / 2, y + h, "#2a1e16", 4) + line(x, y + h * .45, x + w, y + h * .45, "#2a1e16", 4)
    b += rect(x - 14, y + h + 9, w + 28, 8, "#3a2a1e", 2)
    b += glow(x + w / 2, y + h / 2, 180, "#ffc860", .5)
    return b


def locked_barrack_dusk():
    r = R(21)
    b = vgrad(0, 0, W, 560, "#141c34", "#2a3658", "#56668a", "#8aa092", "#d49a6a")
    for _ in range(70):
        b += circ(r.uniform(0, W), r.uniform(0, 300), r.uniform(.7, 2.2), "#f4f0e0", op(f"{r.uniform(.35, .9):.2f}"))
    b += hill(470, "#3a4662", 7, 22)
    # the back palisade of tall pointed stakes
    b += palisade(0, W, 560, h=250, col="#3a3848", seed=8)
    b += snow_ground(y=560, seed=4, shade=("#c8d4e4", "#8e9eb8"))
    # the sentry box with its faint lantern, at the far corner
    b += rect(1398, 300, 10, 262, "#2a2230") + rect(1478, 300, 10, 262, "#2a2230") + rect(1386, 292, 118, 10, "#4a3c34", 2)
    b += rect(1402, 232, 88, 62, "#4a3c34", 3) + path("M1392 236 L1446 194 L1500 236 Z", "#2a2220") + rect(1420, 250, 26, 18, "#ffd27a", 2)
    b += glow(1446, 262, 80, "#ffc860", .45) + circ(1488, 296, 5, "#ffe6a0") + glow(1488, 296, 40, "#ffd27a", .5)
    # the chimney behind the barrack, with its thin smoke
    b += rect(1112, 300, 40, 150, "#4a3c34") + rect(1104, 290, 56, 14, "#2a2220", 3)
    for cx, cy, rx, ry, o in ((1126, 252, 34, 18, .34), (1112, 204, 44, 22, .26), (1094, 154, 56, 28, .18), (1078, 100, 70, 34, .12)):
        b += ell(cx, cy, rx, ry, "#9aa0b0", op(o))
    # the long low barrack: logs, eaves, snow on the roof ridge
    b += vgrad(340, 446, 890, 194, "#6e5e4c", "#3e3024")
    b += "".join(line(340, y, 1230, y + (y % 3), "#2e2218", 3, op(.5)) for y in range(466, 640, 24))
    for x in range(380, 1200, 70):
        t = abs(x - 780) / 462
        b += line(x, 348 + 104 * t + 6, x, 448, "#55504c", 2, op(.6))
    b += path("M318 452 L780 348 L1242 452 Z", "#34302e")
    b += path("M322 446 L780 344 L1238 446", "none", "#eef4fa", 12)
    b += rect(320, 448, 920, 12, "#1e1a1c", 3)
    b += ell(785, 640, 470, 18, "#e6eef8", op(.6))
    # two small barred windows lit inside
    b += b4h_lit(440, 500, 110, 66) + b4h_lit(1010, 500, 110, 66)
    # the locked door with the hasp and the big padlock
    b += rect(726, 512, 110, 130, "#1e140e", 4) + rect(734, 520, 92, 120, "#3c2818", 2) + line(780, 520, 780, 640, "#1a100a", 3)
    b += rect(734, 548, 92, 8, "#2c2c32") + rect(734, 604, 92, 8, "#2c2c32")
    b += rect(800, 556, 22, 36, "#4a4a52", 3) + path("M804 592 L804 580 Q811 566 818 580 L818 592", "none", "#5a5a62", 5)
    b += rect(797, 592, 28, 30, "#34343c", 5) + rect(800, 596, 4, 22, "#7a7a84", 0, op(.6))
    b += circ(811, 605, 3, "#0a0a0a") + rect(810, 605, 3, 9, "#0a0a0a")
    # trampled snow from the door down to the front
    b += path("M734 640 L826 640 L1010 900 L560 900 Z", "#8c9ab2", e=op(.5))
    for i in range(12):
        xx = 780 + (-1 if i % 2 else 1) * (18 + i * 1.6)
        b += ell(xx, 664 + i * 20, 7 + i * .4, 3.2 + i * .2, "#5e6c86", op(.5))
    # the empty water-barrel beside the wall
    b += ell(1300, 700, 60, 11, "#000", op(.3))
    b += path("M1262 598 Q1300 586 1338 598 L1346 690 Q1300 704 1254 690 Z", "#6a4a2a")
    b += line(1280, 602, 1282, 696, "#3c2814", 2, op(.5)) + line(1322, 602, 1322, 696, "#3c2814", 2, op(.5))
    b += line(1254, 622, 1346, 622, "#2a1e14", 6) + line(1254, 652, 1346, 652, "#2a1e14", 6) + line(1252, 680, 1348, 680, "#2a1e14", 6)
    b += ell(1300, 598, 40, 10, "#8a6a40") + ell(1300, 599, 34, 6, "#1e140e") + ell(1300, 592, 36, 4, "#eef4fa", op(.8))
    # the sledge leaning in the snow
    b += ell(374, 784, 150, 9, "#000", op(.3))
    b += line(294, 782, 526, 782, "#4a3420", 9) + path("M294 782 Q276 770 302 752", "none", "#4a3420", 8) + path("M526 782 Q538 772 516 752", "none", "#4a3420", 8)
    b += line(340, 752, 332, 782, "#4a3420", 6) + line(490, 752, 498, 782, "#4a3420", 6)
    b += rect(326, 716, 176, 36, "#7a5a34", 6)
    b += "".join(line(330, 728 + k * 10, 498, 728 + k * 10, "#4e3a22", 2, op(.6)) for k in range(3))
    b += ell(414, 718, 86, 6, "#eef4fa", op(.85))
    # the nearest palisade on the left
    b += palisade(0, 250, 880, h=420, col="#3e2e22", seed=6)
    return b


# ---------------------------------------------------------------- I.4 (ch. 11): the Dagestan road
def dagestan_road():
    r = R(31)
    b = vgrad(0, 0, W, 560, "#2a2850", "#4c4276", "#8a6690", "#e4a07a")
    b += glow(880, 520, 560, "#ffb27e", .4)
    # the snow peaks high above, their sunlit flanks pink-gold
    b += b4h_peak(640, 150, 200, "#6c5c8e", "#efd0c4")
    b += b4h_peak(860, 40, 250, "#5a4c80", "#f7ddcc")
    b += b4h_peak(1030, 180, 190, "#6c5c8e", "#f0cbb6")
    b += b4h_peak(430, 230, 170, "#5e5288", "#ecc6b8")
    b += glow(860, 120, 320, "#ffc2a0", .3)
    # the near range and the valley floor
    b += hill(430, "#4a4272", 11, 40)
    b += vgrad(0, 470, W, 430, "#5c506e", "#241c34")
    for _ in range(20):
        b += ell(r.uniform(300, 1300), r.uniform(560, 880), r.uniform(30, 90), r.uniform(6, 14), "#8a6e46", op(.2))
    b += b4h_pine(640, 520, 64) + b4h_pine(880, 530, 80) + b4h_pine(980, 520, 50)
    # the cold stream below the road, catching the last light
    S_st = b4h_spline([(-30, 700), (200, 752), (420, 810), (640, 880), (700, 940)], [30, 44, 56, 70, 80])
    b += path(b4h_ribbon(S_st), "#4a6a9a")
    b += path(b4h_ribbon(S_st, .18), "#b8d4ea", e=op(.7))
    for x, y, w in S_st[::6]:
        b += ell(x + r.uniform(-w * .3, w * .3), y + r.uniform(-w * .2, w * .2), 9, 2.4, "#ffd8a0", op(.8))
    # the road: narrow and stony, winding up the gorge
    S_rd = b4h_spline([(1200, 935), (1010, 840), (900, 760), (1000, 700), (900, 640), (730, 600), (700, 540), (780, 482)],
                      [270, 200, 150, 100, 70, 44, 26, 12])
    b += path(b4h_ribbon(S_rd), "#a08c68")
    b += path(b4h_ribbon(S_rd, .3), "#b8a47e", e=op(.7))
    b += path(b4h_open(b4h_side(S_rd, .26)), "none", "#6a5840", 4, op(.5))
    b += path(b4h_open(b4h_side(S_rd, -.26)), "none", "#6a5840", 4, op(.5))
    for x, y, w in S_rd[::3]:
        for _ in range(2):
            rr = max(2.0, w * .05)
            b += ell(x + r.uniform(-w * .4, w * .4), y + r.uniform(-w * .08, w * .08), rr * 1.4, rr, r.choice(["#746a74", "#8e8074", "#5e5468"]))
    # the steep walls of the gorge, slate blue on the left and violet on the right
    b += path(b4h_poly([(0, 0)] + b4h_LEFT_EDGE + [(0, 900)]), "#4e5a84")
    b += path(b4h_poly([(1600, 0)] + b4h_RIGHT_EDGE + [(1600, 900)]), "#3c3862")
    for y in range(30, 900, 56):
        xe = b4h_ex(b4h_LEFT_EDGE, y)
        b += line(0, y + r.uniform(-8, 8), xe - r.uniform(20, 60), y + r.uniform(-4, 14), "#c89a5a", 3, op(.28))
        xr = b4h_ex(b4h_RIGHT_EDGE, y)
        b += line(xr + r.uniform(20, 60), y + r.uniform(-8, 8), W, y + r.uniform(-4, 14), "#c89a5a", 3, op(.24))
    b += path(b4h_open(b4h_LEFT_EDGE), "none", "#e0a878", 5, op(.45))
    b += path(b4h_open(b4h_RIGHT_EDGE), "none", "#b07a96", 4, op(.4))
    for x, y, h in ((60, 240, 150), (190, 300, 140), (120, 470, 150), (50, 650, 190), (250, 640, 120),
                    (1280, 300, 160), (1400, 260, 140), (1520, 380, 150), (1200, 420, 120), (1330, 520, 170), (1480, 640, 190), (1560, 780, 200)):
        b += b4h_pine(x, y, h)
    # the stone aul on its ledge, far off on the cliff
    b += b4h_aul(330, 384, 1.0)
    # the bend of the road: thick bushes and boulders for the ambush
    b += b4h_bush(1100, 650, 70, 1) + b4h_bush(1160, 690, 60, 2)
    b += b4h_boulder(1060, 730, 46) + b4h_boulder(1180, 760, 38) + b4h_boulder(1120, 610, 26)
    # long shadows from the walls
    b += path("M0 600 L330 560 L560 700 L340 900 L0 900 Z", "#150f2a", e=op(.3))
    b += path("M1600 560 L1300 610 L1170 900 L1600 900 Z", "#150f2a", e=op(.3))
    # one lone eagle over the gorge
    b += path("M790 296 Q812 272 830 292 Q848 272 870 296", "none", "#2a2440", 6) + ell(830, 292, 6, 4, "#2a2440")
    return b


# ---------------------------------------------------------------- I.4 (ch. 41): the paper and the Testament
def b4h_scribble(x, y, w, rows, gap, seed):
    """rows of big clumsy looping strokes, like a child's handwriting (no real letters)"""
    q = R(seed)
    out = ""
    for i in range(rows):
        d = f"M{x:.0f} {y + i * gap:.0f}"
        cx = 0.0
        while cx < w:
            step = q.uniform(16, 30)
            d += f" q{step / 2:.1f} {-q.uniform(10, 20):.1f} {step:.1f} {q.uniform(-3, 3):.1f}"
            cx += step
        out += path(d, "none", "#3a2a40", 3, op(.7))
    return out


def b4h_rust_irons(x, y):
    """two rusted leg-iron rings lying on the boards, with a short chain between them"""
    b = ell(x + 70, y + 26, 150, 16, "#000", op(.4))
    for cx in (x, x + 150):
        b += ell(cx, y, 52, 32, "none", 'stroke="#5e5048" stroke-width="14"')
        b += ell(cx, y, 52, 32, "none", 'stroke="#8a4a22" stroke-width="3" opacity="0.6"')
        b += ell(cx - 30, y - 14, 8, 5, "#8a4a22", op(.5)) + ell(cx + 22, y + 16, 6, 4, "#8a4a22", op(.5))
    for i in range(5):
        t = i / 4
        b += ell(x + 52 + 46 * t, y - math.sin(t * math.pi) * 12, 7, 4, "none", 'stroke="#5e5048" stroke-width="4"')
    return b


def paper_and_testament():
    r = R(41)
    b = vgrad(0, 0, W, H, "#2c1c14", "#140c0a")
    # the wooden wall, planks and grain, in shade on the right
    for x in range(0, W, 128):
        b += rect(x, 0, 124, 600, "#3a2818" if (x // 128) % 2 else "#33221a")
        b += line(x + 46, 0, x + 50, 600, "#6a4a2c", 2, op(.3)) + line(x + 96, 0, x + 92, 600, "#6a4a2c", 2, op(.2))
    for y in range(40, 600, 70):
        b += line(0, y, W, y + 6, "#0e0806", 2, op(.25))
    b += rect(900, 0, 700, 600, "#000", 0, op(.3))
    # the warm light of the candle
    b += glow(330, 470, 820, "#ffb040", .5) + glow(330, 470, 300, "#ffe0a0", .35)
    # the plank bed: its top lit by the candle, its front in deep brown
    b += rect(0, 596, W, 40, "#7a4e2a") + rect(0, 596, W, 5, "#b07a44", 0, op(.6))
    for y in range(606, 630, 6):
        b += line(0, y, W, y + 3, "#4a2c14", 2, op(.35))
    b += rect(0, 636, W, 264, "#2e1c12")
    for x in range(-60, W + 200, 240):
        b += line(x, 636, x - 20, 900, "#140c08", 3, op(.6))
    b += glow(330, 610, 520, "#ffb040", .28)
    # the stub of tallow candle in its wooden holder
    b += ell(332, 598, 70, 10, "#000", op(.4))
    b += path("M284 598 L298 540 L366 540 L380 598 Z", "#6a4424") + ell(332, 540, 34, 8, "#8a5c30") + ell(332, 541, 24, 4, "#2a1a10")
    b += rect(316, 486, 32, 56, "#f4e6c0", 4) + path("M316 500 Q314 514 320 520", "none", "#e0d0a0", 3)
    b += ell(332, 486, 16, 4, "#f8eed0") + line(332, 484, 332, 476, "#2a1a10", 2)
    b += path("M332 430 C348 456 344 474 332 480 C320 474 316 456 332 430 Z", "#ffd04a")
    b += path("M332 450 C340 466 338 474 332 476 C326 474 324 466 332 450 Z", "#fff4c8")
    b += glow(332, 470, 130, "#ffd27a", .8)
    # the worn small black New Testament, open, with its red ribbon
    b += ell(712, 620, 150, 13, "#000", op(.35))
    b += path("M556 606 Q640 572 712 584 Q784 572 868 602 L868 628 Q784 606 712 618 Q640 606 556 630 Z", "#15101a")
    b += path("M566 604 Q640 580 710 592 L710 618 Q640 606 566 624 Z", "#efe6cc")
    b += path("M714 592 Q784 580 858 602 L858 622 Q784 610 714 618 Z", "#f6eed8")
    b += line(712, 592, 712, 618, "#9a8a6a", 3)
    for k in range(4):
        b += path(f"M580 {599 + k * 5} Q640 {590 + k * 5} 700 {600 + k * 5}", "none", "#7a6e5a", 1.5, op(.5))
        b += path(f"M724 {597 + k * 5} Q784 {588 + k * 5} 850 {600 + k * 5}", "none", "#7a6e5a", 1.5, op(.5))
    b += line(566, 624, 710, 618, "#c79a4a", 2, op(.6)) + line(714, 618, 858, 622, "#c79a4a", 2, op(.6))
    b += ell(572, 612, 10, 6, "#4a4236", op(.4))
    b += path("M792 614 L796 648 L804 642 L800 612 Z", "#a8202e")
    # two sheets of paper written over in large childish lines, one turned a little
    b += f'<g transform="rotate(5 1070 560)">' + rect(976, 496, 230, 150, "#000", 2, op(.3)) + rect(966, 486, 230, 150, "#f3ecdc", 2) + b4h_scribble(990, 512, 190, 5, 26, 41) + '</g>'
    b += f'<g transform="rotate(-5 1040 540)">' + rect(922, 466, 224, 148, "#fbf6e8", 2) + b4h_scribble(946, 490, 180, 5, 26, 42) + '</g>'
    # the goose-quill pen lying across the sheets
    b += line(1000, 642, 1262, 470, "#efe6d0", 6)
    b += path("M1066 610 Q1140 548 1246 486 Q1196 556 1120 600 Q1090 612 1066 610 Z", "#f2ead6", e=op(.95))
    b += path("M1000 642 L1016 626 L1020 640 Z", "#2a1e18")
    # the chipped clay inkwell
    b += ell(1275, 604, 44, 9, "#000", op(.35))
    b += path("M1236 604 L1236 566 Q1236 550 1256 548 L1296 548 Q1314 550 1314 566 L1314 604 Z", "#6a5a4a")
    b += ell(1275, 548, 40, 8, "#4a3e34") + ell(1275, 549, 30, 5, "#140c10")
    b += path("M1236 584 L1248 590 L1240 598 Z", "#3a2e24") + path("M1306 572 L1314 578 L1312 590 L1304 586 Z", "#3a2e24")
    b += line(1246, 566, 1246, 596, "#a8988a", 3, op(.6))
    # the folded grey convict jacket, as a pillow at the edge
    b += path("M1344 590 Q1356 528 1440 516 L1600 500 L1600 646 Q1500 660 1406 650 Q1350 636 1344 590 Z", CONV)
    b += path("M1344 590 Q1360 540 1440 530 L1480 524 Q1420 560 1408 620 Q1370 612 1344 590 Z", "#9a948c", e=op(.5))
    b += line(1400, 548, 1560, 566, "#4a4640", 3, op(.6)) + line(1380, 600, 1600, 616, "#4a4640", 3, op(.5))
    b += path("M1520 534 L1584 528 L1590 580 L1526 588 Z", CONV2)
    b += "".join(circ(1528 + k * 12, 556 + (k % 2) * 6, 1.6, "#3a3028") for k in range(4))
    # the rusty leg-irons in the lower corner
    b += b4h_rust_irons(150, 836)
    # a few sparks of candle light on the wood
    for _ in range(10):
        b += circ(r.uniform(260, 420), r.uniform(560, 640), r.uniform(1, 2.2), "#ffe2a0", op(f"{r.uniform(.3, .7):.2f}"))
    return b

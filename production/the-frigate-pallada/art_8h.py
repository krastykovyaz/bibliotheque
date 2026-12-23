#!/usr/bin/env python3
"""The Frigate Pallada, block 8 (IV.18-55: Cape Town): the illustrations WITHOUT people (art_8.py imports this module as H8)."""
from fp_common import *
import math


# ---------------------------------------------------------------- common helpers
def _b8_poly(pts, col, e=""):
    return path("M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + " Z", col, e=e)


def _b8_lerp(a, b, t):
    return a + (b - a) * t


def _b8_fir(x, base, h, lean, col="#1f3328"):
    """A tall dark fir with a zigzag outline, its top bent by the south-east wind (leaning to the left by `lean`)."""
    ax, ay = x - lean, base - h
    n = 10
    left, right = [], []
    for i in range(n + 1):
        t = i / n
        cx = x + (ax - x) * t
        cy = base - (base - ay) * t
        hw = (1 - t) * h * .12 + 4
        zig = (i % 2) * 8 * (1 - t)
        left.append((cx - hw - zig, cy))
        right.append((cx + hw + (1 - i % 2) * 8 * (1 - t), cy))
    pts = left + right[::-1]
    return _b8_poly(pts, col) + line(x, base, ax, ay, "#2a3a2c", 3, op(.6))


def _b8_aloe(x, y, s=1.0, leaf="#8fae78", edge="#d8c040", flower="#e0582a", spike=1):
    """An aloe: fleshy pointed leaves with yellow edges, and an orange-red flower spike."""
    b = ""
    for ang, L in ((-72, 90), (-42, 120), (-16, 140), (8, 130), (34, 110), (62, 80)):
        a = math.radians(ang)
        tx, ty = x + math.sin(a) * L * s, y - math.cos(a) * L * s
        b += _b8_poly([(x - 12 * s, y), (tx, ty), (x + 12 * s, y)], leaf)
        b += line(x, y, tx, ty, edge, 3, op(.8))
    if spike:
        b += line(x, y - 60 * s, x + 26 * s, y - 230 * s, flower, 6)
        for k in range(7):
            b += circ(x + (26 * s) * (k / 7) + 4 * s, y - (60 + 170 * k / 7) * s, 6 * s, flower)
    return b


def _b8_cape_house(x, base, w, h, wall="#f4ece0", roof="#a84a34", shutters="#2f6a8a"):
    """A whitewashed Cape house with a tiled roof, seen from the front."""
    b = rect(x, base - h, w, h, wall) + _b8_poly([(x - 8, base - h), (x + w / 2, base - h - w * .34), (x + w + 8, base - h)], roof)
    b += rect(x + w * .66, base - h, w * .1, h, "#e8dccb")
    for wx in (x + w * .16, x + w * .54):
        b += rect(wx, base - h * .72, w * .26, h * .34, "#3a3a44") + rect(wx - 4, base - h * .72, 5, h * .34, shutters)
    return b


# ---------------------------------------------------------------- perspective street (811, 822)
# The street runs from the picture bottom to the vanishing point VP. Depth d: 1 = nearest (bottom), 0 = the vanishing point.
# side -1 = left wall, +1 = right wall. Facade height is HH * d * h (h = 1 is one full storey-stack of the house).
_B8_VP = (800, 460)
_B8_HH = 520


def _b8_g(d, side):
    return (800 + side * 1000 * d, 460 + 440 * d)


def _b8_p(d, side, h, Hh=_B8_HH):
    gx, gy = _b8_g(d, side)
    return (gx, gy - Hh * d * h)


def _b8_quad(d0, d1, side, h0, h1, col, Hh=_B8_HH, e=""):
    """A flat facade rectangle between depths d0 (near) and d1 (far) and heights h0..h1."""
    return _b8_poly([_b8_p(d0, side, h0, Hh), _b8_p(d1, side, h0, Hh), _b8_p(d1, side, h1, Hh), _b8_p(d0, side, h1, Hh)], col, e)


def _b8_street_house(d0, d1, side, wall, roof, seed_shop, verandas=True, shutters=None, gable=False):
    """One house of the street. shutters=None: open windows with glass; otherwise closed slatted shutters in that colour."""
    r = R(seed_shop)
    b = _b8_quad(d0, d1, side, 0, 1, wall)
    if gable:
        p0, p1 = _b8_p(d0, side, 1), _b8_p(d1, side, 1)
        mid = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2 - 150 * (d0 + d1) / 2)
        b += _b8_poly([p0, mid, p1], roof)
        b += path(f"M{p0[0]:.0f} {p0[1]:.0f} Q{mid[0]:.0f} {mid[1]-40:.0f} {p1[0]:.0f} {p1[1]:.0f}", "none", "#5a3a24", 6)
    else:
        b += _b8_quad(d0, d1, side, 1, 1.2, roof)
    # ground floor: shop front with an awning and a sign made of colour blocks (no letters)
    b += _b8_quad(_b8_lerp(d0, d1, .12), _b8_lerp(d0, d1, .88), side, .04, .22, "#2c3a48" if shutters is None else shutters)
    for k in range(4):
        col = "#c8402e" if k % 2 == 0 else "#f2ebdc"
        b += _b8_quad(_b8_lerp(d0, d1, .08 + .21 * k), _b8_lerp(d0, d1, .08 + .21 * (k + 1)), side, .24, .31, col)
    sign_col = ["#2f6a8a", "#d8a03a", "#5a8a4a"][seed_shop % 3]
    b += _b8_quad(_b8_lerp(d0, d1, .3), _b8_lerp(d0, d1, .7), side, .34, .41, sign_col)
    # two floors of windows
    for t0, t1, h0, h1 in ((.14, .42, .5, .72), (.58, .86, .5, .72), (.14, .42, .8, .95), (.58, .86, .8, .95)):
        if shutters is None:
            b += _b8_quad(_b8_lerp(d0, d1, t0), _b8_lerp(d0, d1, t1), side, h0, h1, "#2c3440")
            b += _b8_quad(_b8_lerp(d0, d1, t0 + .02), _b8_lerp(d0, d1, t1 - .02), side, h0 + .03, h1 - .03, "#6d7f94", e=op(.45))
        else:
            b += _b8_quad(_b8_lerp(d0, d1, t0), _b8_lerp(d0, d1, t1), side, h0, h1, shutters)
            for k in range(6):
                hh = h0 + (h1 - h0) * (k + .5) / 6
                a, c = _b8_p(_b8_lerp(d0, d1, t0), side, hh), _b8_p(_b8_lerp(d0, d1, t1), side, hh)
                b += line(a[0], a[1], c[0], c[1], "#8a7050", 3, op(.75))
    if verandas:
        for hb in (.44, .74):
            b += _b8_quad(d0, d1, side, hb, hb + .035, "#5a3a24")
            for t in (0, 1):
                a, c = _b8_p(_b8_lerp(d0, d1, t * .98 + .01), side, hb), _b8_p(_b8_lerp(d0, d1, t * .98 + .01), side, hb + .3)
                b += line(a[0], a[1], c[0], c[1], "#4a2e1a", 6)
            for _ in range(12):
                t = r.uniform(.05, .95)
                a = _b8_p(_b8_lerp(d0, d1, t), side, hb + .035)
                b += circ(a[0] + r.uniform(-8, 8), a[1] + r.uniform(-14, 6), r.uniform(6, 10), r.choice(["#4f7a3a", "#5f8a44", "#3a6a34"]), op(.9))
    return b


def _b8_street(shutters=None, wall_cols=("#efe4cc", "#e6d4b0", "#f3e8d6", "#dcc8a6"), roofs=("#5a4a4a", "#8a4a38", "#4a5a5a", "#7a4a3a"), verandas=True):
    """All the houses of both walls, far ones first (painter's order)."""
    bounds = [.05, .12, .21, .33, .48, .68, 1.0, 1.3]
    b = ""
    for side in (-1, 1):
        for i in range(len(bounds) - 1):
            d0, d1 = bounds[i + 1], bounds[i]        # d0 nearer, d1 farther
            if i == 3 and side == -1:
                # the old Dutch house with the heavy gable
                b += _b8_street_house(d0, d1, side, "#d8c49a", "#7a4a34", 2, verandas=False, shutters=shutters, gable=True)
            else:
                b += _b8_street_house(d0, d1, side, wall_cols[(i + (side > 0) * 2) % len(wall_cols)],
                                      roofs[(i + (side > 0)) % len(roofs)], i + (side > 0) * 5, verandas=verandas, shutters=shutters)
    return b


# ---------------------------------------------------------------- 804: three strange mountains
def b8_three_mountains():
    b = vgrad(0, 0, W, 600, "#5f9ad8", "#b8d4ea", "#f6e2b4")
    b += cloud(700, 150, .8, "#ffffff", .7) + cloud(1400, 90, .55, "#ffffff", .6)
    # the bay on the right, glittering
    b += sea(560, "#6aa8d0", "#2a6a98", seed=9, waves=14, h=150)
    for i in range(26):
        x = 1340 + (i * 53) % 240
        y = 580 + (i * 37) % 80
        b += line(x, y, x + 26, y, "#ffffff", 2, op(.5))
    b += distant_ship(1430, 606, .55) + distant_ship(1540, 620, .4)
    # land in front of the bay
    b += path("M0 560 L1200 560 Q1260 560 1290 620 L1320 720 L0 720 Z", "#c9a878")
    # DEVIL'S PEAK (far left) leaning on the table
    b += path("M140 600 L196 360 L230 392 L262 262 L300 318 L336 232 L370 310 L408 298 L446 420 L470 600 Z", "#6c6058")
    b += path("M262 262 L300 318 L282 330 Z", "#8a7e74")
    # LION'S HEAD: the long ridge with a rounded cub summit
    b += path("M440 600 C470 480 520 410 580 370 C620 340 652 306 690 298 C724 292 742 332 748 362 L772 600 Z", "#7a6c60")
    b += ell(664, 300, 30, 20, "#7a6c60")
    b += line(640, 322, 640, 600, "#4a3e34", 4, op(.3))
    # TABLE MOUNTAIN: huge flat top, sheer sides, vertical gullies
    b += path("M760 600 L770 242 Q774 214 806 212 L1280 212 Q1306 214 1310 242 L1330 600 Z", "#8c7a68")
    for i in range(14):
        x = 792 + i * 36
        b += line(x, 230, x + (i % 3 - 1) * 5, 600, "#4a3a2c", 5, op(.45))
        b += ell(x + 4, 520 + (i * 23) % 50, 9, 22, "#5f7a44", op(.85))
    b += path("M1010 212 L1310 242 L1330 600 L1040 600 Z", "#6e5e50", e=op(.45))
    b += line(790, 222, 1300, 222, "#b8a890", 4)
    # the cape houses and orchards at the foot of the mountains
    for x, w, h in ((380, 70, 60), (480, 80, 74), (600, 64, 54), (880, 74, 68), (990, 62, 58)):
        b += _b8_cape_house(x, 620, w, h)
    for x in (360, 420, 540, 660, 820, 940, 1060):
        b += ell(x, 626, 46, 14, "#5a7a3a", op(.9)) + circ(x - 16, 618, 6, "#c8502e") + circ(x + 18, 620, 5, "#e8c040")
    # the hot dusty ground and the foreground road
    b += vgrad(0, 640, W, 260, "#d6a878", "#b57a4c")
    b += path("M700 650 C880 660 1000 740 1080 900 L1400 900 C1260 760 1140 690 980 650 Z", "#b8703e")
    b += line(760, 652, 1020, 652, "#e8c890", 3, op(.6))
    b += ell(120, 868, 120, 34, "#8a9a80") + ell(1420, 870, 110, 30, "#7a8a70")
    b += _b8_aloe(560, 800, 1.1) + _b8_aloe(640, 830, .9) + _b8_aloe(1500, 790, 1.0) + _b8_aloe(1560, 850, 1.2)
    b += tree(190, 730, 240, trunk="#3a2a1e", leaf=("#3a4a2a", "#2e3c22", "#44552e"), seed=4)
    return b


# ---------------------------------------------------------------- 806: the Hottentot Square
def b8_hottentot_square():
    b = vgrad(0, 0, W, 540, "#7aaee2", "#e4e8e6", "#f8e6b4")
    # the mountain wall on the right, dark grey, a small white cloud on its edge
    b += path("M1010 0 L1600 0 L1600 560 L1040 560 Q1000 420 1012 300 Z", "#5d5e66")
    for x in range(1080, 1600, 46):
        b += line(x, 0, x - 10, 540, "#3a3a42", 3, op(.45))
    b += cloud(1330, 110, .7, "#ffffff", .9)
    # the low houses behind the square
    x = 10
    for w, h in ((120, 150), (150, 110), (110, 170), (130, 130), (120, 150)):
        b += _b8_cape_house(x, 520, w, h, wall="#f8f0e2", roof="#7a8a5a" if x % 3 else "#b0503a")
        x += w + 8
    x = 790
    for w, h in ((130, 130), (120, 160), (140, 120)):
        b += _b8_cape_house(x, 520, w, h, wall="#f8f0e2", roof="#b0503a" if x % 2 else "#7a8a5a")
        x += w + 8
    # the low Dutch stock exchange at the far end of the square, with a plain gable
    b += rect(560, 390, 200, 130, "#e8d8b0") + path("M560 390 Q660 300 760 390 Z", "#d8c49a")
    for wx in (580, 630, 680, 728):
        b += rect(wx, 440, 22, 40, "#3a3a44")
    # the square itself: packed pale sand, gold light
    b += vgrad(0, 520, W, H - 520, "#e8d4a0", "#f2e2b8", "#e2c890")
    for k in range(10):
        yy = 520 + k * k * 6
        b += line(0, yy, W, yy, "#c8b080", 2, op(.25))
    # the firs along the left side all leaning to the left, away from the mountain
    for x, base, h in ((40, 640, 430), (190, 600, 360), (330, 560, 300), (450, 540, 250)):
        b += ell(x + 230, base + 14, 260, 16, "#6a5030", op(.16))
        b += _b8_fir(x, base, h, h * .34)
    b += glow(300, 260, 520, "#ffd27a", .3)
    return b


# ---------------------------------------------------------------- 808: Table Mountain from the botanical garden
def b8_table_cloud():
    r = R(8)
    b = vgrad(0, 0, W, 660, "#2d74c4", "#7ab8e6", "#bfe0f2")
    # Table Mountain: the flat top, the sheer grey-brown walls
    b += path("M240 520 L252 132 Q256 100 292 98 L1330 98 Q1360 100 1364 132 L1380 520 Z", "#8a7866")
    b += path("M240 520 L252 132 Q256 100 292 98 L800 98 L800 520 Z", "#a48c70", e=op(.55))
    for i in range(18):
        x = 270 + i * 62
        b += line(x, 116, x + (i % 3 - 1) * 6, 520, "#4a3a2c", 5, op(.4))
    # LION'S HEAD on the left, a telegraph mast with flags on the ridge
    b += path("M0 520 L0 330 C60 280 120 250 180 232 Q220 206 240 250 L262 520 Z", "#5f7a48")
    b += line(160, 236, 160, 176, "#2a2a2a", 4) + rect(160, 178, 22, 12, "#c83a3a") + rect(160, 192, 16, 10, "#f2f2f2")
    # ONE small cloud resting on the top edge of the table
    b += ell(818, 96, 72, 12, "#ffffff", op(.95)) + ell(786, 88, 36, 10, "#ffffff", op(.95))
    # the lawn, the pale gravel path, the bed of dahlias
    b += vgrad(0, 640, W, H - 640, "#86b25a", "#5a8a3e")
    b += path("M600 900 L880 900 L830 720 L790 720 Z", "#e4d8bc")
    b += ell(1100, 800, 200, 44, "#5a3a22", op(.9))
    for _ in range(46):
        x, y = r.uniform(920, 1280), r.uniform(770, 830)
        b += circ(x, y, r.uniform(8, 13), r.choice(["#d83a3a", "#e04a40", "#f0c030"]))
    # the aloes at the right, pale green with yellow edges
    b += _b8_aloe(1400, 860, 1.0, spike=0) + _b8_aloe(1490, 900, 1.3, spike=0) + _b8_aloe(1560, 820, .8, spike=0)
    b += _b8_aloe(1420, 860, .6, spike=0)
    # the great pear tree in the middle, its trunk on the lawn
    b += rect(790, 540, 34, 170, "#4a3424")
    for _ in range(40):
        b += ell(800 + r.uniform(-220, 220), 440 + r.uniform(-110, 80), r.uniform(42, 70), r.uniform(30, 48), r.choice(["#3f6a34", "#4e7a3c", "#34582c"]))
    for _ in range(30):
        b += circ(800 + r.uniform(-200, 200), 420 + r.uniform(-100, 90), 5, "#c8c040")
    # the broom tree at the left with its long drooping green rods
    b += rect(222, 620, 14, 150, "#5a4a3a")
    for _ in range(30):
        ex = 230 + r.uniform(-130, 130)
        ey = 760 + r.uniform(-20, 50)
        b += path(f"M230 630 Q{230 + (ex - 230) * .2:.0f} 640 {ex:.0f} {ey:.0f}", "none", "#7a9a48", 3)
    return b


# ---------------------------------------------------------------- 811: street of Cape Town, houses and verandas
def b8_houses_verandas():
    b = vgrad(0, 0, W, 470, "#8ec8ee", "#e8f4f2")
    # the end of the street: the grey wall of Table Mountain half covered by cloud
    b += _b8_poly([(650, 330), (800, 300), (950, 330), (960, 470), (640, 470)], "#8c929c")
    b += ell(800, 350, 140, 22, "#ffffff", op(.85)) + ell(720, 372, 90, 14, "#ffffff", op(.8))
    # the red-yellow dust of the road, the wide roadway in perspective
    b += rect(0, 460, W, 440, "#d8a470")
    b += _b8_poly([(-200, 900), (790, 468), (810, 468), (1800, 900)], "#e2b07c")
    b += _b8_street(shutters=None)
    # the Dutch gable and the shop signs are already in; warm sunlight on the street
    b += _b8_poly([(-200, 900), (800, 470), (800, 900)], "#000000", e=op(.08))
    return b


# ---------------------------------------------------------------- 813: curiosity shop window (still life)
def b8_curio_shop():
    b = vgrad(0, 0, W, 640, "#5a3a24", "#3a2214")
    for x in range(0, W, 120):
        b += rect(x, 0, 4, 640, "#2e1a0e", 0, op(.5))
    # the big window at the top left, light coming in
    b += rect(26, 26, 408, 318, "#2a1a10", 6) + vgrad(40, 40, 380, 290, "#c8e0f0", "#f4ecc8")
    b += line(230, 40, 230, 330, "#2a1a10", 10) + line(40, 185, 420, 185, "#2a1a10", 8)
    b += path("M40 330 L420 330 L760 900 L300 900 Z", "#ffe6a0", e=op(.12))
    b += path("M40 330 L420 330 L560 660 L200 660 Z", "#ffe6a0", e=op(.14))
    # a lion skin and a leopard skin on the back wall
    b += path("M500 170 Q560 130 640 150 Q780 140 820 190 Q840 300 800 400 Q700 430 600 410 Q520 380 500 300 Q480 230 500 170 Z", "#c9a46c")
    b += circ(660, 180, 42, "#a87e48") + circ(624, 150, 12, "#8a6a3a") + circ(698, 150, 12, "#8a6a3a") + ell(690, 196, 20, 13, "#d8b880") + circ(642, 168, 4, "#1c1410") + circ(676, 168, 4, "#1c1410")
    for i in range(7):
        b += line(540 + i * 40, 230, 560 + i * 40, 380, "#8a6a40", 2, op(.35))
    b += path("M890 130 Q1000 100 1110 130 Q1140 240 1100 340 Q1000 360 900 330 Q870 230 890 130 Z", "#d9a85a")
    r = R(3)
    for _ in range(26):
        b += circ(r.uniform(910, 1090), r.uniform(150, 320), r.uniform(7, 11), "#1c1410")
    # an antelope head on a plaque
    b += rect(1180, 120, 220, 190, "#6a4a2a", 8)
    b += ell(1290, 218, 58, 36, "#b08a5a") + ell(1240, 214, 16, 9, "#9a7448") + circ(1270, 204, 5, "#1c1410")
    b += path("M1262 180 Q1236 112 1276 100", "none", "#e8dcc0", 10) + path("M1318 180 Q1338 112 1302 98", "none", "#e8dcc0", 10)
    # a snakeskin and a lizard pinned to a board
    b += rect(1180, 360, 220, 160, "#d8c8a0", 6)
    b += path("M1200 400 Q1240 370 1280 400 T1360 400 T1420 400", "none", "#6a5a3a", 12)
    b += ell(1300, 470, 50, 14, "#6a8a4a") + path("M1250 470 L1230 500 M1340 470 L1360 500", "none", "#6a8a4a", 4)
    # buffalo horns on a shelf
    b += rect(360, 500, 460, 14, "#4a2e1c")
    for hx in (420, 560, 700, 780):
        b += path(f"M{hx} 500 Q{hx-40} 430 {hx+10} 380", "none", "#4a3424", 26)
        b += path(f"M{hx-6} 490 Q{hx-30} 436 {hx+6} 392", "none", "#8a6a4a", 5, op(.6))
    # the floor and the table
    b += rect(0, 640, W, 260, "#3a2416") + rect(480, 600, 1120, 40, "#8a5a34") + rect(480, 640, 1120, 260, "#5a3820")
    # ivory tusks leaning in the corner
    b += path("M80 880 Q160 620 360 430", "none", "#efe6cc", 34) + path("M180 880 Q240 640 420 470", "none", "#e0d4b4", 30)
    b += ell(80, 880, 26, 10, "#c8bca0") + ell(180, 880, 22, 9, "#c8bca0")
    # the floor and the table
    # books, shells, the brass scale, ostrich eggs and feathers
    b += rect(540, 578, 150, 22, "#6a3a2a") + rect(552, 556, 130, 22, "#3a4a6a") + rect(560, 534, 120, 22, "#8a6a3a")
    b += circ(760, 592, 14, "#f0dcc8") + circ(800, 590, 11, "#e6c8b0") + circ(830, 594, 12, "#f8ecd8")
    b += rect(1040, 588, 40, 12, "#c8a040") + line(1060, 588, 1060, 440, "#c8a040", 8) + line(980, 440, 1140, 440, "#c8a040", 6)
    b += line(980, 440, 960, 572, "#c8a040", 2) + line(1140, 440, 1160, 572, "#c8a040", 2) + ell(960, 574, 40, 8, "#d8b050") + ell(1160, 574, 40, 8, "#d8b050")
    b += ell(1380, 590, 110, 28, "#8a5a30") + path("M1270 590 Q1380 640 1490 590 L1470 640 Q1380 670 1290 640 Z", "#9a6a3a")
    for ex in (1320, 1380, 1440):
        b += ell(ex, 580, 34, 42, "#e8dcc0") + ell(ex - 8, 566, 8, 12, "#fff8e8", op(.6))
    b += path("M1330 572 Q1300 460 1260 380", "none", "#f4f0e8", 6) + path("M1420 572 Q1460 470 1500 400", "none", "#f4f0e8", 6)
    return b


# ---------------------------------------------------------------- 817: dessert on the bare table (still life)
def _b8_candlestick(x, base):
    b = ell(0, 0, 40, 10, "#c8c4b8") + rect(-6, -150, 12, 150, "#c8c4b8")
    b += path("M-6 -110 Q-40 -110 -40 -150 M6 -110 Q40 -110 40 -150", "none", "#c8c4b8", 6)
    b += candle(-40, -150, .8) + candle(40, -150, .8) + candle(0, -166, .9)
    return g(b, x, base)


def _b8_glass(x, y, col="#6a1a1a", s=1.0):
    b = path("M-16 -60 L16 -60 Q14 -20 0 -18 Q-14 -20 -16 -60 Z", col, e=op(.8)) + line(0, -18, 0, 0, "#dfeef2", 3) + ell(0, 0, 14, 4, "#dfeef2")
    return g(b, x, y, s)


def _b8_decanter(x, y, col="#6a1a1a"):
    b = path("M-22 0 L-22 -70 Q-30 -90 -12 -100 L-12 -120 L12 -120 L12 -100 Q30 -90 22 -70 L22 0 Z", col, e=op(.85))
    b += rect(-14, -132, 28, 12, "#c8a040", 3) + line(-12, -40, -12, -10, "#ffffff", 3, op(.4))
    return g(b, x, y)


def b8_dessert():
    b = vgrad(0, 0, W, H, "#5a1e24", "#2e0e12")
    r = R(12)
    for gx in range(0, W, 120):
        for gy in range(0, 520, 120):
            b += ell(gx + 60 + (gy // 120 % 2) * 30, gy + 60, 26, 36, "#c8848a", op(.1))
    # the shuttered window at the left, louvres
    b += rect(40, 80, 300, 330, "#3a2016", 6)
    for y in range(100, 400, 28):
        b += rect(56, y, 268, 16, "#6a4a30", 2)
    # the lit ceiling lamp
    b += line(800, 0, 800, 80, "#2a1a10", 4) + path("M700 110 L900 110 L860 60 L740 60 Z", "#e8c070")
    b += glow(800, 130, 340, "#ffd890", .45)
    # the table: bare dark polished mahogany
    b += vgrad(0, 520, W, H - 520, "#4a2418", "#2a120a")
    b += rect(0, 520, W, 8, "#7a4a30", 0, op(.5))
    b += ell(800, 620, 420, 14, "#7a4a30", op(.25))
    # the big cut-crystal bowl of water with amber grapes
    b += ell(800, 616, 80, 12, "#a8c8d0") + path("M690 540 L910 540 Q900 612 800 616 Q700 612 690 540 Z", "#bfe0e8", e=op(.75))
    b += rect(700, 548, 200, 60, "#dfeef2", 0, op(.25))
    for _ in range(26):
        b += circ(r.uniform(700, 900), r.uniform(470, 560), r.uniform(12, 16), r.choice(["#d9a040", "#c88a2a", "#e8c060"]), op(.95))
    # pears and pomegranates and figs and watermelon on the table
    for px, py in ((420, 600), (520, 596)):
        b += plate(px, py, "#dcc070", .9)
    for k in range(3):
        b += ell(408 + k * 26, 576, 22, 26, "#c8b040") + ell(408 + k * 26, 556, 6, 4, "#6a5a2a")
    b += circ(1120, 580, 30, "#b8202a") + circ(1120, 580, 22, "#d8303a") + circ(1112, 574, 4, "#ffd0d0")
    b += circ(1160, 596, 24, "#b8202a") + circ(1158, 590, 16, "#d8303a")
    for fx, fy in ((1080, 580), (1100, 600)):
        b += ell(fx, fy, 16, 14, "#5a2a5a") + ell(fx + 4, fy - 4, 6, 4, "#8a4a8a")
    b += path("M1260 610 L1380 610 L1320 540 Z", "#e04a4a") + path("M1260 610 L1380 610 L1320 540 Z", "none", "#4a8a3a", 6)
    for _ in range(9):
        b += circ(r.uniform(1280, 1360), r.uniform(560, 600), 2.5, "#2a2a2a")
    # decanters of port and sherry, wine glasses catching the candlelight
    b += _b8_decanter(1000, 600, "#6a1a1a") + _b8_decanter(1060, 604, "#b0701a")
    b += _b8_glass(960, 600, "#6a1a1a") + _b8_glass(1200, 604, "#8a2a2a")
    # the two branched silver candlesticks
    b += _b8_candlestick(300, 520) + _b8_candlestick(1300, 520)
    # the tea tray with cups at the side
    b += ell(1500, 540, 90, 18, "#c8b070") + cup(1440, 540, .7) + cup(1520, 536, .7)
    # dessert plates and cutlery in front of every empty place
    for x in (240, 640, 1040, 1440):
        b += plate(x, 800, "#e8b070", 1.1)
        b += line(x + 70, 786, x + 70, 826, "#c8c8d0", 4) + line(x - 70, 786, x - 70, 826, "#c8c8d0", 4)
    return b


# ---------------------------------------------------------------- 822: the shuttered street at noon
def _b8_cab(d, body, roof, horse_col="#6a3c24", coach=False):
    """An empty hired carriage standing at depth d on the road centre, bow to the right (horse in harness, head down)."""
    b = ell(0, 6, 150, 18, "#000000", op(.25))
    b += circ(-96, -40, 44, "#2a2220") + circ(96, -40, 44, "#2a2220") + circ(-96, -40, 12, "#b08a50") + circ(96, -40, 12, "#b08a50")
    if coach:
        b += rect(-140, -200, 250, 120, body, 10) + _b8_poly([(-150, -200), (-70, -270), (60, -270), (110, -200)], roof)
        b += rect(-140, -120, 250, 12, "#1a1a1a") + rect(-100, -190, 36, 40, "#c8c0a8") + rect(10, -190, 36, 40, "#c8c0a8")
    else:
        b += rect(-120, -160, 220, 80, body, 8) + _b8_poly([(-130, -160), (-40, -220), (60, -220), (100, -160)], roof)
        b += rect(-100, -150, 160, 18, "#3a2a1c")
    b += line(120, -80, 220, -60, "#5a3a24", 8)
    b += horse(230, -4, .48, 1, horse_col)
    return g(b, 800, 460 + 440 * d, d * 1.0)


def b8_noon_street():
    b = vgrad(0, 0, W, 470, "#7aaad6", "#e6eef2", "#f8f6ee")
    # the heat haze above the road
    b += rect(0, 430, W, 60, "#ffffff", 0, op(.25)) + rect(0, 452, W, 30, "#ffffff", 0, op(.2))
    # Table Mountain faint blue-grey at the end of the street
    b += _b8_poly([(650, 330), (800, 300), (950, 330), (960, 470), (640, 470)], "#a8bccc", e=op(.85))
    rr = R(22)
    b += rect(0, 460, W, 440, "#e0c896")
    b += _b8_poly([(-200, 900), (790, 468), (810, 468), (1800, 900)], "#e8d0a0")
    # every shutter closed, white-hot light on the walls
    b += _b8_street(shutters="#b8a078", wall_cols=("#f4eee2", "#ece2cc", "#f6f0e6", "#e6dcc4"), roofs=("#8a7a6a", "#9a6a52", "#7a7a72", "#8a6a5a"), verandas=True)
    # the empty carriages in single file down the middle of the road, all facing one way
    b += _b8_cab(0.34, "#2e5a3e", "#1a2e22")
    b += _b8_cab(0.5, "#1a1a1e", "#222228", coach=True)
    b += _b8_cab(0.7, "#6a1e2a", "#3a1016")
    b += _b8_cab(0.92, "#2e5a3e", "#1a2e22")
    # far away the heavy ox-wagon with its team of eight oxen, stopped in the heat
    b += ell(1260, 512, 170, 6, "#000000", op(.15))
    b += rect(1140, 470, 170, 36, "#8a6a3a") + path("M1140 470 Q1225 420 1310 470 Z", "#efe6d0")
    for k in range(4):
        b += rect(1160 + k * 36, 452, 24, 18, "#d8c49a")
    b += circ(1160, 506, 16, "#3a2a1c") + circ(1290, 506, 16, "#3a2a1c")
    for i in range(8):
        ox, oy = 1030 + (i % 4) * 26, 496 + (i // 4) * 18
        b += ell(ox, oy, 15, 9, "#8a5a34") + line(ox - 6, oy + 6, ox - 6, oy + 18, "#5a3a24", 3)
    return b

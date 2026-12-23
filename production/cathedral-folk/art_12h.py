#!/usr/bin/env python3
"""Cathedral Folk, block 12: the no-people pictures (plan_12.json, people false). Each function returns the svg body (1600x900)."""
import math
from leskov_common import *


# ---------------------------------------------------------------- helpers (hk_*)
def hk_birch(x, base, h, seed=1, trunk="#ece8de", marks="#2a2430"):
    r = R(seed)
    top = base - h
    lean = r.uniform(-14, 14)
    b = line(x, base, x + lean, top, trunk, 12 + h * .02)
    for _ in range(7):
        yy = r.uniform(top + 30, base - 20)
        b += line(x + lean * (base - yy) / h - 6, yy, x + lean * (base - yy) / h + 6, yy + r.uniform(-3, 3), marks, 3)
    for ang in (-0.8, -0.2, 0.5):
        yb = top + h * r.uniform(.12, .3)
        xb = x + lean * (base - yb) / h
        b += line(xb, yb, xb + math.sin(ang) * h * .22, yb - math.cos(ang) * h * .22, trunk, 4)
    return b


def hk_bare(x, base, h, seed=1, col="#2e2420", depth=3):
    """Bare deciduous tree in winter: trunk and recursively forking branches."""
    r = R(seed)
    top = base - h * .45
    b = line(x, base, x + r.uniform(-6, 6), top, col, max(6, h * .04))

    def br(x0, y0, ang, ln, dep):
        x1 = x0 + math.sin(ang) * ln
        y1 = y0 - math.cos(ang) * ln
        s = line(x0, y0, x1, y1, col, max(1.2, dep * 1.7))
        if dep > 0:
            for da in (-0.5, 0.42):
                s += br(x1, y1, ang + da + r.uniform(-.14, .14), ln * .68, dep - 1)
        return s

    for ang in (-0.95, -0.35, 0.3, 0.9):
        b += br(x, top, ang, h * .3, depth)
    return b


def hk_willow(x, base, h, seed=1, col="#5a5048", crown="#6a7860"):
    """Big old willow: a crown of grey-green foliage and long drooping branches."""
    r = R(seed)
    b = path(f"M{x-18} {base} L{x-7} {base-h*.8:.0f} L{x+9} {base-h*.8:.0f} L{x+20} {base} Z", "#3a3028")
    for _ in range(7):
        b += ell(x + r.uniform(-.3, .3) * h, base - h * .86 + r.uniform(-.06, .06) * h, r.uniform(.12, .2) * h, r.uniform(.07, .1) * h, crown, op(".85"))
    for _ in range(22):
        x0 = x + r.uniform(-.32, .32) * h
        y0 = base - h * r.uniform(.72, .86)
        x1 = x0 + r.uniform(-50, 50)
        y1 = base - r.uniform(40, 260)
        b += path(f"M{x0:.0f} {y0:.0f} Q{x0 + r.uniform(-40, 40):.0f} {(y0 + y1) / 2:.0f} {x1:.0f} {y1:.0f}", "none", col, r.uniform(2.5, 4.5))
    return b


def hk_lamp_post(x, y, s=1.0):
    """Cast-iron gas street lamp standing at (x, y)."""
    h = 260 * s
    b = line(x, y, x, y - h, "#2a2a30", max(3, 10 * s))
    b += rect(x - 14 * s, y - h - 22 * s, 28 * s, 24 * s, "#2a2a30", 3) + rect(x - 18 * s, y - h - 26 * s, 36 * s, 6 * s, "#2a2a30", 2)
    b += glow(x, y - h - 10 * s, 150 * s, "#ffc060", .85) + circ(x, y - h - 10 * s, 8 * s, "#fff0a0")
    return b


def hk_snow_sled(x, y, s=1.0):
    """A cab sleigh with no driver, snow on its roof and bench."""
    b = path("M-80 -20 Q-70 -80 10 -80 L100 -80 Q130 -80 120 -20 Z", "#3a3436")
    b += path("M-60 -60 Q-30 -120 30 -104 L52 -62 Z", "#2a2428")
    b += path("M-82 -60 Q-10 -110 120 -64 L120 -48 Q-10 -94 -82 -44 Z", "#f2f4f8")
    b += path("M-100 2 Q0 22 140 0", "none", "#2a2228", 8)
    b += line(-70, -18, -90, 4, "#2a2228", 6) + line(110, -18, 130, 4, "#2a2228", 6)
    b += ell(-40, -26, 14, 5, "#f2f4f8") + ell(60, -30, 18, 5, "#f2f4f8")
    return g(b, x, y, s)


# ================================================================ V.3 : the town from the hill
def town_from_hill():
    b = vgrad(0, 0, W, 640, "#3c4680", "#7a68a8", "#e6a47a", "#fbdc98")
    b += clouds(41, 4, 120, 330, "#f2c8b8", .3)
    b += glow(1120, 556, 460, "#ffd27a", .8) + circ(1120, 548, 36, "#fff4d4", op(.95))
    b += hill(560, "#b4a8c8", 3, 18)
    b += vgrad(0, 600, W, 300, "#e8eef4", "#c2cedb")
    b += hill(612, "#d4dde8", 9, 10)
    # bare birches on the distant ridge, far to the right
    for i, x in enumerate((1420, 1468, 1510)):
        b += line(x, 600, x + 4, 520 - i * 10, "#7a6a7a", 3)
    # the old town: small houses under snow with smoke from the chimneys
    for x, y, s, roof, lit in ((560, 652, .42, "#5a3a2a", False), (640, 636, .46, "#3f6a4a", True), (730, 640, .5, "#5a3a2a", False),
                               (830, 626, .42, "#3f6a4a", True), (900, 652, .5, "#5a3a2a", True), (980, 628, .44, "#3f6a4a", False)):
        b += house(x, y, s, "#d9cdb0", roof, lit)
        cx, top = x - 2 * s, y - 242 * s
        b += path(f"M{cx:.0f} {top:.0f} C{cx - 10:.0f} {top - 40:.0f} {cx + 10:.0f} {top - 80:.0f} {cx:.0f} {top - 130:.0f}", "none", "#e8e4ee", 6 * s, op(".5"))
    # the cathedral, white body and a tall green-domed bell tower with a golden cross
    b += rect(1060, 500, 180, 140, "#f4f0ea") + path("M1050 504 L1150 462 L1250 504 Z", "#6a6a78")
    b += ell(1098, 498, 24, 20, "#3f7a58") + ell(1204, 498, 24, 20, "#3f7a58")
    b += rect(1128, 300, 46, 200, "#f4f0ea") + rect(1120, 220, 62, 90, "#f4f0ea") + rect(1126, 300, 50, 6, "#d8cfc0")
    b += path("M1114 232 Q1151 150 1188 232 Z", "#2f6a4a") + line(1151, 150, 1151, 104, "#d8a838", 6) + line(1138, 124, 1164, 124, "#d8a838", 6)
    b += glow(1151, 124, 110, "#ffd870", .75)
    b += rect(1142, 252, 16, 30, "#3a4a5a") + rect(1134, 236, 10, 22, "#2a2a3a") + rect(1080, 540, 18, 40, "#ffc873") + rect(1140, 540, 18, 40, "#ffc873") + rect(1196, 540, 18, 40, "#ffc873")
    # the pale river with a wooden bridge in the lower right
    b += path("M980 900 C1060 820 1180 790 1320 760 C1420 740 1520 730 1600 726 L1600 760 C1500 772 1420 790 1340 812 C1220 846 1140 880 1100 900 Z", "#8aa4b8")
    b += path("M1040 880 C1140 840 1260 806 1400 778", "none", "#d8e4ec", 4, op(".6"))
    b += path("M1200 812 L1420 776 L1426 786 L1206 824 Z", "#7a5a34") + line(1210, 818, 1210, 842, "#4a3018", 5) + line(1412, 780, 1412, 804, "#4a3018", 5)
    # dark slope in the foreground, bottom left, with the road going down to the town
    b += path("M-40 900 L-40 480 C140 470 300 520 420 600 C520 660 600 760 680 900 Z", "#3a3f58")
    b += path("M-40 480 C140 470 300 520 420 600", "none", "#e8eef4", 10, op(".7"))
    b += path("M430 900 C470 800 520 720 600 660 L632 664 C560 744 520 820 560 900 Z", "#dfe6ee")
    b += "".join(line(x, y, x + 10, y - 22, "#9aa6b8", 3, op(".5")) for x, y in ((470, 860), (500, 800), (545, 760), (590, 700)))
    # birches on the slope, the foreground trees
    for x, base, h, sd in ((60, 900, 420, 1), (150, 880, 360, 2), (250, 900, 300, 3), (340, 860, 260, 4), (400, 800, 200, 5)):
        b += hk_birch(x, base, h, sd)
    b += tufts(7, 700, 900, 40, "#c8d4e0")
    return b


# ================================================================ V.4 : the empty bed
def empty_bed():
    b = vgrad(0, 0, W, 660, "#efe6d4", "#d6c8ae")
    b += rect(0, 596, W, 8, "#a89878") + rect(0, 604, W, 56, "#c9b898")
    b += vgrad(0, 660, W, 240, "#6a4630", "#3a2418")
    b += "".join(line(800 + (x - 800) * .5, 660, x, 900, "#2a1a10", 3, op(".4")) for x in range(-800, 2400, 160))
    # small window on the right with a pale blue winter dusk and lace curtains
    wx, wy, ww, wh = 1080, 110, 260, 340
    b += rect(wx - 16, wy - 16, ww + 32, wh + 32, "#4a3626", 4)
    b += vgrad(wx, wy, ww, wh, "#7e96b4", "#b8c8dc", "#dfe8f0")
    b += rect(wx + ww / 2 - 4, wy, 8, wh, "#4a3626") + rect(wx, wy + wh * .4, ww, 8, "#4a3626")
    b += path(f"M{wx} {wy} L{wx + 70} {wy} C{wx + 40} {wy + 120} {wx + 60} {wy + 240} {wx + 20} {wy + wh} L{wx} {wy + wh} Z", "#f6f2ea", e=op(".75"))
    b += path(f"M{wx + ww} {wy} L{wx + ww - 70} {wy} C{wx + ww - 40} {wy + 120} {wx + ww - 60} {wy + 240} {wx + ww - 20} {wy + wh} L{wx + ww} {wy + wh} Z", "#f6f2ea", e=op(".75"))
    b += rect(wx - 24, wy + wh + 10, ww + 48, 16, "#e8e4da")
    # small icon above the bed (a gold cross on a dark red panel), with the red lamp in the corner
    b += rect(478, 200, 92, 120, "#c9a060", 4) + rect(486, 208, 76, 104, "#5a2418")
    b += rect(520, 226, 10, 60, "#e0c070") + rect(502, 248, 46, 10, "#e0c070")
    b += line(606, 110, 606, 196, "#3a2a1a", 3) + glow(606, 214, 170, "#ff5a3a", .55) + circ(606, 214, 14, "#c0302a")
    # the bed: neatly made, white coverlet, empty
    b += rug(600, 800, 520, "#6e2a3c")
    b += bed(600, 716, 1.25, "#f6f2e8", "#ece6d8", 1)
    b += g(path("M80 -96 Q130 -112 172 -92 L180 -70 Q130 -86 76 -74 Z", "#b8a4c8") + "".join(line(92 + i * 22, -96 + i * 2, 96 + i * 22, -76, "#9a84b0", 2, op(".5")) for i in range(4)), 600, 716, 1.25)
    b += glow(600, 700, 640, "#ffb860", .3)
    # small table with a sewing basket, spectacles and a prayer book
    b += rect(1140, 600, 240, 22, "#6a4a30", 6) + rect(1156, 622, 16, 38, "#5a3e28") + rect(1344, 622, 16, 38, "#5a3e28")
    b += path("M1170 600 L1196 540 L1270 540 L1298 600 Z", "#9a7a4a") + ell(1234, 540, 40, 8, "#c09a62") + line(1180, 570, 1288, 570, "#7a5a32", 3)
    b += circ(1350, 586, 14, "none", 'stroke="#8a8a90" stroke-width="3"') + circ(1376, 586, 14, "none", 'stroke="#8a8a90" stroke-width="3"') + line(1364, 586, 1362, 586, "#8a8a90", 3)
    b += rect(1240, 578, 60, 22, "#4a2a2a", 3) + rect(1244, 582, 52, 4, "#e8dcc0")
    return b


# ================================================================ V.4 : a Petersburg street at dusk
def petersburg_street():
    VX = 800
    b = vgrad(0, 0, W, 600, "#6e6478", "#a88a9a", "#dba8a0")
    b += clouds(57, 4, 40, 300, "#e8b8b8", .25)
    b += rect(0, 380, W, 220, "#e8c8c8", e=op(".18"))
    # far end of the street: pale grey blocks and the gilded needle of the Admiralty spire
    b += rect(640, 420, 90, 140, "#b8b4b8") + rect(730, 400, 70, 160, "#c4bcc4") + rect(870, 410, 80, 150, "#b8b0b8") + rect(950, 430, 90, 130, "#c8c0c8")
    b += rect(760, 380, 80, 90, "#d8c8a0") + path("M790 380 L800 200 L810 380 Z", "#e8c060") + circ(800, 200, 6, "#fff0a0") + glow(800, 210, 110, "#ffe090", .6)
    # the two long facades, converging toward the vanishing point
    b += path("M0 0 L640 300 L640 560 L0 900 Z", "#e8d6a4") + path("M1600 0 L960 300 L960 560 L1600 900 Z", "#c8c4c4")
    b += line(0, 0, 640, 300, "#a89070", 8) + line(1600, 0, 960, 300, "#8a8a90", 8) + line(0, 900, 640, 560, "#8a7a64", 8) + line(1600, 900, 960, 560, "#7a7a80", 8)
    b += line(0, 0, 0, 900, "#8a7a64", 4, op(".5"))
    for u in (0.3, 0.6):
        top, bot = 300 * u, 900 - 340 * u
        b += line(640 * u, top, 640 * u, bot, "#a89070", 4, op(".7"))
        b += line(1600 - 640 * u, top, 1600 - 640 * u, bot, "#8a8a90", 4, op(".7"))

    def win_quad(X, u0, u1, v0, v1, col):
        def P(u, v):
            top, bot = 300 * u, 900 - 340 * u
            return X(u), top + v * (bot - top)
        (ax, ay), (bx, by), (cx, cy), (dx, dy) = P(u0, v0), P(u1, v0), P(u1, v1), P(u0, v1)
        return path(f"M{ax:.0f} {ay:.0f} L{bx:.0f} {by:.0f} L{cx:.0f} {cy:.0f} L{dx:.0f} {dy:.0f} Z", col)

    left = lambda u: 640 * u
    right = lambda u: 1600 - 640 * u
    for u0, u1 in ((0.04, 0.12), (0.18, 0.26), (0.36, 0.44), (0.52, 0.6), (0.7, 0.78)):
        for v0, v1 in ((0.12, 0.26), (0.36, 0.5), (0.6, 0.74)):
            lit = (u0 + v0) * 10 % 3 < 1
            b += win_quad(left, u0, u1, v0, v1, "#ffb050" if lit else "#4a4e5a")
    for u0, u1 in ((0.1, 0.18), (0.3, 0.38), (0.5, 0.58), (0.7, 0.78)):
        for v0, v1 in ((0.14, 0.28), (0.42, 0.56)):
            lit = (u0 + v0) * 10 % 2 < 1
            b += win_quad(right, u0, u1, v0, v1, "#ffb050" if lit else "#5a5e6a")
    # the roadway of grey slush, with light streaks
    b += path("M40 900 L1560 900 L960 560 L640 560 Z", "#6e7078")
    b += "".join(line(VX, 560, x, 900, "#b8bcc8", 3, op(".45")) for x in range(-400, 2000, 220))
    # cast-iron gas lamps along the left pavement
    for u in (0.12, 0.42, 0.78):
        s = 1 - u * .8
        b += hk_lamp_post(640 * u + 20, 900 - 340 * u + 30, s)
    # bare trees in the distance
    b += hk_bare(700, 560, 180, 3, "#2a2228", 2) + hk_bare(900, 560, 150, 4, "#2a2228", 2)
    # the cab sleigh with no driver, parked at the kerb
    b += hk_snow_sled(330, 830, 1.0)
    b += glow(330, 760, 200, "#ffc060", .15)
    return b


# ================================================================ V.4 : the garden at dawn
def garden_dawn():
    b = vgrad(0, 0, W, 520, "#b8a8d0", "#f0c0b0", "#f8dca0")
    b += clouds(73, 3, 80, 260, "#f8d0c0", .35)
    b += glow(1150, 470, 380, "#ffe0a0", .8) + circ(1150, 478, 46, "#fff2c0")
    b += hill(500, "#e8dcd8", 5, 8)
    # the bell tower of the cathedral, behind the roofs on the right
    b += rect(1290, 430, 240, 70, "#f0e8e0") + rect(1380, 250, 44, 250, "#f0e8e0") + rect(1374, 200, 56, 60, "#f0e8e0")
    b += path("M1372 206 Q1402 140 1432 206 Z", "#3f6a5a") + line(1402, 140, 1402, 100, "#e8b040", 5) + line(1392, 116, 1412, 116, "#e8b040", 5)
    b += glow(1402, 118, 110, "#ffd870", .8) + rect(1392, 220, 20, 28, "#3a3a4a")
    b += house(1000, 500, .42, "#e0d4c8", "#6a5a6a", False)
    # snowy ground
    b += vgrad(0, 500, W, 400, "#f8f0e8", "#e4dcea", "#d4d2e6")
    # the wattle fence across the middle
    b += "".join(rect(x, 560, 8, 60, "#6a5236") for x in range(380, 1041, 60))
    b += line(380, 580, 1040, 580, "#8a6a40", 6) + line(380, 602, 1040, 602, "#8a6a40", 6)
    b += path("M380 590 " + " ".join(f"L{x} {590 + (9 if i % 2 else -9)}" for i, x in enumerate(range(380, 1041, 20))), "none", "#a08050", 4)
    # the little grey bathhouse on the left, with three plank steps
    b += rect(160, 540, 190, 120, "#8a8a8a") + path("M140 546 L255 470 L370 546 Z", "#5a5a60")
    b += path("M150 540 L255 478 L360 540 L340 532 L255 486 L170 532 Z", "#f4f4f8") + rect(230, 590, 40, 70, "#3a3030") + rect(180, 570, 30, 26, "#ffd8a0")
    b += rect(250, 660, 66, 10, "#b8a88a") + rect(244, 670, 78, 10, "#a89878") + rect(236, 680, 94, 10, "#988868")
    # bare apple and cherry trees behind the fence, with snow on the branches
    b += hk_bare(520, 580, 300, 11, "#3a2c24", 3) + hk_bare(880, 590, 260, 12, "#4a3430", 3)
    b += "".join(line(x, y, x + 14, y - 3, "#ffffff", 4, op(".8")) for x, y in ((470, 360), (560, 330), (830, 380), (920, 360)))
    # blue shadows on the snow and the trampled path of footsteps
    b += ell(530, 592, 150, 14, "#a8b8e0", op(".35")) + ell(890, 600, 120, 12, "#a8b8e0", op(".35"))
    b += path("M640 900 Q700 760 740 640 L800 640 Q760 760 860 900 Z", "#e8ecf6", e=op(".9"))
    for i in range(9):
        t = i / 8
        x, y = 410 + (740 - 410) * t, 900 - (900 - 650) * t
        b += ell(x, y, 16, 22, "#a0b0d0", op(".6"))
    b += ell(180, 880, 160, 24, "#ffffff", op(".6")) + ell(1000, 890, 150, 20, "#ffffff", op(".6"))
    b += tufts(17, 640, 900, 30, "#ffffff")
    return b


# ================================================================ V.6 : the house of the dead (night)
def house_of_the_dead():
    b = starsky(12, 80, 560, "#0a1438", "#2a3a6a")
    b += moon(1260, 170, 52, 1)
    b += vgrad(0, 560, W, 340, "#8a9ac4", "#4a5a8a")
    b += hill(620, "#3a4a6a", 4, 14)
    # the dark bulk of the cathedral with a cross in the background
    b += rect(1120, 350, 180, 330, "#1a2648") + path("M1120 360 Q1210 230 1300 360 Z", "#1a2648")
    b += rect(1190, 220, 40, 90, "#1a2648") + line(1210, 160, 1210, 222, "#8a7a5a", 5) + line(1200, 180, 1220, 180, "#8a7a5a", 5)
    # the priest's house: wooden walls, green roof under snow
    b += rect(480, 480, 480, 170, "#6a4a34")
    b += "".join(line(480, y, 960, y, "#4a3024", 3, op(".5")) for y in range(500, 650, 22))
    b += path("M440 490 L720 330 L1000 490 Z", "#2f5a48") + path("M436 492 L720 334 L1004 492 L990 498 L720 350 L450 498 Z", "#f4f8fc", e=op(".92"))
    b += rect(900, 330, 40, 90, "#4a3a34") + path("M920 330 C905 300 935 280 920 240", "none", "#c8d0e0", 14, op(".3"))
    # lit windows, one with a flickering candle
    b += rect(520, 540, 70, 70, "#ffd060") + line(555, 540, 555, 610, "#4a3024", 4) + line(520, 575, 590, 575, "#4a3024", 4)
    b += rect(860, 540, 60, 80, "#ffb840") + glow(890, 560, 110, "#ffb840", .6) + rect(884, 580, 10, 22, "#fff0c8")
    # porch with a door and a lantern hung by it
    b += path("M640 600 L720 560 L800 600 Z", "#2f5a48") + path("M640 596 L720 556 L800 596 L800 604 L720 564 L640 604 Z", "#f4f8fc") + rect(660, 600, 120, 60, "#4a3024")
    b += rect(690, 610, 60, 90, "#3a2418") + line(680, 600, 680, 620, "#2a1a10", 3) + rect(670, 620, 20, 24, "#f0c060") + glow(680, 632, 120, "#ffb040", .7)
    # fence with a gate on the left, deep drifts
    b += fence(40, 420, 680, "#5a4430")
    b += rect(420, 560, 14, 130, "#4a3424") + path("M420 560 L434 560 L434 556 L420 556 Z", "#f4f8fc")
    b += ell(120, 706, 230, 40, "#dfe8f4") + ell(380, 726, 200, 36, "#dfe8f4")
    # trampled snow path to the porch
    b += path("M610 900 L700 700 L760 700 L810 900 Z", "#c8d4ea", e=op(".9"))
    b += spots(21, 130, 0, 900, ["#ffffff", "#e8f0ff", "#dfe8f8"], 1.2, 3.2)
    return b


# ================================================================ V.8 : the cemetery gate
def hk_grave(x, y, s=1.0):
    b = rect(x - 5 * s, y - 42 * s, 10 * s, 42 * s, "#6a5a48") + rect(x - 14 * s, y - 32 * s, 28 * s, 8 * s, "#6a5a48")
    b += ell(x, y - 42 * s, 10 * s, 4 * s, "#f4f6f8", op(".9"))
    return b


def cemetery_gate():
    b = vgrad(0, 0, W, 600, "#a8acb0", "#d8d8d8", "#e4e2dc")
    b += clouds(91, 6, 40, 280, "#f0f0ee", .5) + rect(0, 60, W, 120, "#8a8e94", e=op(".15"))
    b += hill(560, "#8a9080", 6, 12)
    b += hk_willow(130, 650, 560, 2) + hk_willow(1500, 660, 580, 5, "#5a5040", "#66705a")
    b += grass(590, ("#7a8a6a", "#4e5e40"), 6, 50)
    # the shallow ditch around the cemetery
    b += rect(0, 640, W, 22, "#4a5a58") + rect(0, 624, W, 14, "#6a7a68", e=op(".7"))
    # graves with wooden crosses and stone slabs
    for x, y, s in ((300, 620, 1.0), (420, 606, .9), (1180, 616, 1.0), (1290, 604, .9), (1380, 626, 1.1)):
        b += hk_grave(x, y, s)
    b += rect(340, 600, 50, 16, "#8a8a88", 3) + rect(1220, 596, 56, 16, "#8a8a88", 3)
    # the fresh earth with the piled soil, planks and two spades
    b += ell(800, 690, 130, 22, "#5a4636") + rect(680, 690, 240, 40, "#3a2e28")
    b += rect(1010, 730, 170, 10, "#8a6a40") + rect(1010, 746, 170, 10, "#7a5a34")
    b += line(640, 760, 700, 700, "#6a5a48", 6) + ell(706, 694, 16, 24, "#6a6a70")
    b += line(680, 770, 740, 708, "#6a5a48", 6) + ell(746, 702, 16, 24, "#6a6a70")
    # the trampled snowy path from the gate
    b += path("M700 900 L740 640 L860 640 L900 900 Z", "#e8e8e6", e=op(".9"))
    # the big plank gate, open, with a small wooden cross on top
    b += rect(536, 500, 28, 400, "#3a2a1c") + rect(1036, 500, 28, 400, "#3a2a1c")
    b += rect(560, 540, 80, 330, "#4a3424") + rect(960, 548, 80, 322, "#4a3424")
    b += "".join(line(560, 580 + i * 60, 640, 580 + i * 60, "#2a1e14", 3) for i in range(5)) + "".join(line(968, 580 + i * 60, 1040, 580 + i * 60, "#2a1e14", 3) for i in range(5))
    b += rect(540, 560, 520, 22, "#2a1e14") + rect(792, 470, 16, 80, "#4a3424") + rect(768, 490, 64, 14, "#4a3424")
    b += tufts(23, 650, 900, 60, "#8aa070")
    return b

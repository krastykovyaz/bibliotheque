#!/usr/bin/env python3
"""Pictures 01-15 of The Captain's Daughter (the Grinyov family, the road, the blizzard, the inn, Orenburg)."""
from artlib import *
from scenelib import *
from cast import *


# ---------------------------------------------------------------- private helpers
def _a_hand(x, y, s, flip, a, tall=1.0, sit=False):
    """World position of the hand of a man() figure with arm a (s = effective scale)."""
    sh = (-100 if sit else -140 * tall) - 122 * tall
    return x + flip * a[1][0] * s, y + (sh + a[1][1]) * s


def _a_eye(x, y, s, flip, tall=1.0, sit=False):
    sh = (-100 if sit else -140 * tall) - 122 * tall
    return x + flip * 18 * s, y + (sh - 44) * s


def _a_brows(x, y, s, flip, tall=1.0, sit=False, col="#e8e8e0"):
    ex, ey = _a_eye(x, y, s, flip, tall, sit)
    return line(ex - flip * 14 * s, ey - 14 * s, ex + flip * 12 * s, ey - 5 * s, col, 6 * s)


def _a_tears(x, y, s, flip, tall=1.0, sit=False):
    ex, ey = _a_eye(x, y, s, flip, tall, sit)
    b = ""
    for k, (dx, dy) in enumerate(((2, 12), (6, 26), (-4, 20))):
        b += ell(ex + flip * dx * s, ey + dy * s, 3.5 * s, 6 * s, "#9ac8f0", op(.9))
    return b


def _a_smoke(x, y, n=6, col="#e6e6ea", dx=22):
    return "".join(ell(x + i * dx, y - i * 46, 26 + i * 8, 20 + i * 5, col, op(f"{max(.15, .75 - .1 * i):.2f}")) for i in range(n))


def _a_wall_warm():
    b = wall("#8a7656", "#7a6648", "#3a251c", 660)
    return b


def _a_hall(door=True, night=False):
    """The Grinyovs' hall: panelled wall, a doorway to the snowy yard on the left, a frost window on the right, an icon corner."""
    b = _a_wall_warm() + rug(800, 850, 760, "#5a2a34")
    if door:
        b += rect(70, 200, 230, 460, "#2a1a12", 6) + rect(88, 218, 194, 442, "#d8e4ee") + vgrad(88, 218, 194, 442, "#dfe8f0", "#c4d0dc") + path("M88 560 L282 540 L282 660 L88 660 Z", "#f4f8fa")
        b += path("M88 218 L88 660 L20 690 L20 190 Z", "#4a3220") + rect(260, 230, 10, 420, "#4a3220")
    b += window_frost(1180, 190, 260, 330) + icon_corner(980, 330, 1.2) + frame(520, 220, 190, 150, "#5a4a60")
    return b


def _a_kib_back(x, y, s):
    """Hood and body of an open travelling sledge (people sit between this and _a_kib_front)."""
    hood = g(path("M-176 -100 Q-150 -250 -20 -240 Q50 -232 70 -108 Z", "#5a3a22") + path("M-176 -100 Q-150 -250 -20 -240", "none", "#3a2416", 10), x, y, s)
    return hood + sledge(x, y, s, 1, "#7a3a2a", hood=False)


def _a_kib_front(x, y, s):
    return g(path("M-176 -100 Q-150 -250 -20 -240 Q50 -232 70 -108", "none", "#2a1a10", 9) + rect(40, -118, 160, 24, "#6a4a2a", 6), x, y, s)


def _a_horse_pair(x, y, s, dx=-70, colors=("#5a3a24", "#8a6a48")):
    return horse(x + dx * s, y - 10 * s, s, 1, colors[1]) + horse(x, y, s, 1, colors[0])


def _a_firs(seed, ys, xs, h=(260, 340)):
    return "".join(snowy_fir(x, y, h[0] + (i * 41) % (h[1] - h[0]), seed + i) for i, (x, y) in enumerate(zip(xs, ys)))


def _a_pillar_light(x, y, r, o=.5):
    return glow(x, y, r, "#ffc873", o)


def _a_dark(o=.4, col="#0a0814"):
    return rect(0, 0, W, H, col, 0, op(o))


def _a_lying_head(x, y, hair, beard=None, style="short"):
    """A head lying on its back on a pillow at (x, y); neck towards the right."""
    return f'<g transform="translate({x} {y}) rotate(-90)">' + head(0, 0, hair, style, beard) + "</g>"


# ================================================================ 01
def pic01():
    b = study(night=True)
    b += glow(900, 560, 700, "#ffc873", .28)
    b += chair(500, 830, 1.5)
    b += grinyov_old(560, 830, 1.55, 1, sit=True, arm=[(40, 60), (115, 86)], arm2=[(50, 70), (100, 90)])
    # desk objects
    b += path("M690 628 L860 626 L890 646 L720 650 Z", "#f1ead6") + "".join(line(716 + k * 4, 634 + k * 4, 840 + k * 4, 633 + k * 3, "#8a7a5a", 2) for k in range(3))
    b += line(742, 628, 830, 540, "#f4efe2", 4) + path("M830 540 C860 500 880 480 900 470 C880 500 870 520 840 548 Z", "#f4efe2")
    b += rect(930, 600, 40, 30, "#2a2a30", 4) + rect(1000, 590, 90, 40, "#efe6d2", 3) + rect(1004, 580, 82, 14, "#d8cfba", 3)
    b += candle(1040, 590, 1.5)
    b += books(1110, 630, 3)
    return b


# ================================================================ 02
def pic02():
    b = snow_sky("pale") + hills_far(4, 470) + snow_ground(520, 5)
    b += "".join(snowy_fir(x, 560 + (i % 2) * 20, 300 + (i * 37) % 120, 40 + i) for i, x in enumerate((60, 150, 240, 1380, 1470, 1550)))
    b += bare_tree(1250, 640, 340, 2) + bare_tree(330, 650, 300, 3)
    # long low log house
    b += rect(420, 470, 760, 170, "#8a6a44") + "".join(line(420, 470 + k * 24, 1180, 470 + k * 24, "#5a4228", 3) for k in range(1, 7))
    b += path("M380 480 L520 360 L1080 360 L1220 480 Z", "#a88a50") + path("M370 486 L520 350 L1080 350 L1230 486 L1190 488 L1050 392 L550 392 L410 488 Z", "#f0f6f8")
    b += rect(630, 270, 46, 100, "#6a5a50") + rect(930, 280, 46, 90, "#6a5a50") + rect(622, 262, 62, 14, "#f0f6f8") + rect(922, 272, 62, 14, "#f0f6f8")
    b += _a_smoke(660, 250, 7) + _a_smoke(956, 262, 7, 26)
    for x in (480, 590, 880, 1000, 1090):
        b += rect(x, 530, 54, 56, "#ffd28a") + rect(x - 4, 524, 62, 6, "#5a4228") + line(x + 27, 530, x + 27, 586, "#5a4228", 4) + glow(x + 27, 560, 70, "#ffc060", .4)
    b += rect(740, 530, 70, 110, "#4a3220") + rect(700, 640, 150, 18, "#cfc6b0") + rect(716, 624, 118, 18, "#e0d8c4")
    b += path("M720 530 L775 480 L830 530 Z", "#a88a50") + path("M722 528 L775 486 L828 528 Z", "#f0f6f8")
    # outbuildings
    b += isba(1380, 650, 1.1, 1, lit=False) + g(isba(0, 0, 1.0, -1, lit=True), 200, 660, 1.0)
    b += fence(60, 420, 700) + "".join(snow_cap(x, 632, 34, 10) for x in range(60, 420, 46)) + fence(1200, 1560, 720) + "".join(snow_cap(x, 652, 34, 10) for x in range(1200, 1560, 46))
    # well with a sweep
    b += rect(1260, 650, 70, 50, "#6a5236") + rect(1252, 640, 86, 14, "#f4f8fa") + line(1295, 650, 1295, 540, "#4a3a28", 8) + line(1230, 560, 1380, 520, "#4a3a28", 7) + line(1370, 524, 1374, 590, "#3a2a1c", 3)
    # sledge track and people
    b += path("M800 900 Q780 780 790 668", "none", "#aebccc", 22, op(.5)) + path("M700 900 Q740 780 760 668", "none", "#aebccc", 6, op(.6))
    b += peasant(1130, 820, 1.2, -1, arm=[(30, 60), (46, 110)]) + sledge(260, 800, .6, 1, hood=False)
    b += snowfall(21, 90, .7)
    return b


# ================================================================ 03
def pic03():
    b = _a_hall(True)
    b += rect(110, 700, 130, 60, "#5a3a24", 6) + rect(110, 716, 130, 8, GOLD) + rect(250, 680, 80, 70, "#8a6a3a", 6)
    k = 1.7
    bx, by = 520, 840
    b += beaupre(bx, by, k, 1, arm=[(10, 70), (60, 40)], arm2=[(10, 60), (-20, 70)], tilt=14)
    # his bow: a bag and a high-held plum hat
    b += hat("tricorn", bx - 10, by - 6, k * .96, 1, "#2a1a2a", tall=1.0)
    b += savelich(1180, 850, k, -1, arm=[(30, 40), (44, 56)], arm2=[(20, 50), (46, 62)])
    b += _a_brows(1180, 850, k * .95, -1, .95)
    b += child(880, 850, 2.3, -1, "#4a6a8a", "#8a6238")
    return b


# ================================================================ 04
def pic04():
    b = _a_hall(True)
    k = 1.7
    b += beaupre(380, 850, k, -1, arm=[(30, 70), (70, 120)], arm2=[(30, 40), (66, -30)], tilt=-6)
    b += hat("tricorn", 380, 850 - 6, k * .96, -1, "#2a1a2a")
    b += father(1010, 850, k, -1, coat="#9a4a38", arm=[(60, 10), (140, -20)], arm2=[(20, 60), (30, 100)])
    b += _a_brows(1010, 850, k * 1.02, -1, 1.0, col="#e0e0d8")
    cx, cy, cs = 1330, 860, 2.4
    b += child(cx, cy, cs, -1, "#4a6a8a", "#8a6238", arm=[(30, -20), (44, -90)])
    hx, hy = cx - 44 * cs * .52, cy + (-252 - 90) * cs * .52
    kx, ky = hx - 120, hy - 190
    b += line(hx, hy, kx, ky + 100, "#e8dcc0", 2)
    b += path(f"M{kx} {ky-130} L{kx+95} {ky} L{kx} {ky+130} L{kx-95} {ky} Z", "#e6d5a8") + path(f"M{kx} {ky-130} L{kx} {ky+130} M{kx-95} {ky} L{kx+95} {ky}", "none", "#9a8658", 3)
    b += path(f"M{kx-60} {ky-40} q30 -30 50 10 q20 30 40 -10 M{kx-40} {ky+50} q30 -20 70 10", "none", "#4a6a8a", 6) + path(f"M{kx-30} {ky-60} q-20 40 10 60 q30 10 20 -40 Z", "#a8c08a", e=op(.8))
    b += path(f"M{kx} {ky+130} q-30 40 10 70 q40 30 0 70", "none", "#9a3a3a", 4) + "".join(path(f"M{kx+ (i%2)*6-10} {ky+168+i*34} l16 -8 l-4 18 z", "#c04a4a") for i in range(3))
    return b


# ================================================================ 05
def pic05():
    b = wall("#9a8a68", "#8a7a58", "#3a251c", 660) + rug(800, 850, 760, "#6a3a3a")
    b += window_frost(1090, 150, 270, 340) + stove(190, 660, 1.5) + frame(560, 190, 190, 150, "#5a4a60") + icon_corner(900, 280, 1.2)
    b += glow(1230, 330, 500, "#fff4d0", .25)
    # basin on a small table
    b += table(760, 700, 300, 120, "#7a5a3a")
    b += path("M640 690 C650 750 870 750 880 690 Z", "#b8743a") + ell(760, 690, 120, 28, "#d99a50") + ell(760, 686, 106, 20, "#e8b858")
    b += "".join(ell(700 + (i * 31) % 120, 682 + (i * 7) % 8, 22 + (i % 3) * 5, 9, "#f6e4a0", op(.9)) for i in range(7))
    b += mother(520, 870, 1.75, 1, arm=[(50, 70), (108, 124)], arm2=[(10, 60), (30, 100)])
    mx, my = _a_hand(520, 870, 1.75 * .96, 1, [(0, 0), (108, 124)])
    mx = 520 + 108 * 1.75 * .96
    my = 870 + (-252 + 124) * 1.75 * .96
    b += line(mx, my, mx + 70, my + 20, "#d9d0b8", 6) + ell(mx + 80, my + 24, 14, 8, "#d9d0b8")
    b += child(990, 880, 2.2, -1, "#4a6a8a", "#8a6238", arm=[(40, 66), (66, 90)])
    b += chair(1360, 860, 1.6, "#4a2e1c", -1)
    fx, fy = 1320, 860
    b += father(fx, fy, 1.55, -1, sit=True, coat="#8a4a3a", arm=[(20, 60), (90, 82)], arm2=[(30, 70), (84, 90)])
    hx, hy = fx - 90 * 1.55 * 1.02, fy + (-100 - 122 + 82) * 1.55 * 1.02
    b += rect(hx - 70, hy - 50, 90, 70, "#3a5a8a", 3) + rect(hx - 64, hy - 44, 78, 58, "#efe6d2", 2) + "".join(line(hx - 56, hy - 34 + i * 12, hx + 6, hy - 34 + i * 12, "#8a7a5a", 2) for i in range(4))
    return b


# ================================================================ 06
def pic06():
    b = snow_sky("pale") + hills_far(6, 480) + snow_ground(560, 8)
    b += snowy_fir(1500, 640, 400, 3) + snowy_fir(1560, 660, 340, 4) + bare_tree(70, 650, 330, 5)
    # house corner and porch
    b += rect(-20, 360, 560, 320, "#8a6a44") + "".join(line(-20, 360 + k * 32, 540, 360 + k * 32, "#5a4228", 3) for k in range(1, 10))
    b += path("M-40 370 L40 250 L500 250 L580 370 Z", "#a88a50") + path("M-40 376 L40 244 L500 244 L580 376 L540 378 L470 290 L70 290 L0 378 Z", "#f0f6f8")
    b += rect(90, 440, 80, 90, "#ffd28a") + rect(84, 434, 92, 8, "#5a4228") + rect(300, 440, 80, 90, "#ffd28a") + rect(294, 434, 92, 8, "#5a4228")
    b += rect(190, 470, 90, 210, "#4a3220") + rect(150, 680, 170, 20, "#cfc6b0") + rect(130, 700, 210, 20, "#dcd4c0")
    b += fence(0, 140, 760) + snowfall(9, 60, .6)
    # the sledge, loaded, and horse
    b += g(sledge(0, 0, 1, 1, "#7a3a2a", hood=True), 1120, 800, .95)
    b += g(ell(-40, -118, 70, 36, "#8a6a44") + ell(40, -108, 56, 30, "#6a4a30") + rect(-130, -130, 70, 40, "#5a3a24", 6) + line(-150, -104, 150, -104, "#3a2a1c", 5), 1120, 800, .95)
    b += horse(1440, 810, .66, 1, "#6a3c24") + line(1330, 700, 1280, 700, "#3a2a1c", 5)
    k = 1.7
    b += mother(300, 850, k, 1, arm=[(34, 36), (26, -28)], arm2=[(20, 70), (36, 112)])
    b += rect(316, 850 - 300 * k * .96, 28, 22, "#f6f2e8", 4) if False else ""
    mx, my = 300 + 26 * k * .96, 850 + (-252 - 28) * k * .96
    b += rect(mx - 8, my - 10, 26, 24, "#f6f2e8", 4) + _a_tears(300, 850, k * .96, 1, 1.0)
    b += father(500, 850, k, 1, arm=[(30, 70), (56, 52)], arm2=[(0, 60), (46, 56)]) + _a_brows(500, 850, k * 1.02, 1, 1.0, "#cfcfc8")
    b += grinyov_fur(690, 860, k, -1, arm=[(20, 70), (36, 110)]) + hat("fur", 690, 860, k * .98, -1, "#3a2a22")
    b += savelich(900, 860, k, -1, arm=[(30, 60), (50, 90)]) + ell(960, 780, 40, 30, "#8a6a44") + circ(960, 745, 10, "#6a4a30")
    return b


# ================================================================ 07
def pic07():
    b = wall("#4a5a46", "#3e4e3a", "#2a1c12", 640) + window_frost(1180, 130, 220, 280, night=True)
    b += rect(120, 220, 260, 12, "#3a2616") + "".join(line(140 + i * 50, 232, 150 + i * 50, 420, "#c8b890", 6) for i in range(5))
    b += rect(430, 180, 220, 120, "#2a1c12", 4) + rect(440, 190, 200, 100, "#6a5a3a") + "".join(line(446, 205 + i * 20, 634, 205 + i * 20, "#2a1c12", 3) + circ(470 + i * 36, 205 + i * 20, 8, "#e4d4a0") for i in range(4))
    b += glow(800, 520, 560, "#ffc873", .42)
    # billiard table
    b += path("M440 618 L1160 618 L1250 720 L350 720 Z", "#5a3a22") + path("M470 628 L1130 628 L1206 708 L394 708 Z", "#2f7a52") + path("M470 628 L1130 628 L1206 708 L394 708 Z", "none", "#1e5a38", 6)
    b += rect(350, 720, 900, 40, "#4a2e1c", 4) + rect(380, 760, 40, 110, "#3a2416") + rect(1180, 760, 40, 110, "#3a2416")
    for (px, py) in ((472, 630), (1128, 630), (396, 706), (1204, 706), (800, 624), (800, 712)):
        b += ell(px, py, 14, 8, "#0e1a12")
    for (cx, cy, c) in ((620, 664, "#f4efe2"), (700, 672, "#c04a3a"), (730, 660, "#f4efe2"), (900, 668, "#c04a3a"), (980, 680, "#e8c85a")):
        b += ell(cx, cy, 14, 9, c) + ell(cx - 4, cy - 3, 4, 3, "#ffffff", op(.6))
    # hanging lamp
    b += line(800, 0, 800, 330, "#2a1c12", 4) + path("M720 370 L880 370 L920 330 L680 330 Z", "#3a6a4a") + ell(800, 372, 80, 10, "#fff0c0")
    k = 1.85
    zx, zy = 330, 850
    b += zurin(zx, zy, k, 1, arm=[(60, 70), (110, 96)], arm2=[(70, 50), (150, 78)])
    h2 = _a_hand(zx, zy, k * 1.05, 1, [(0, 0), (150, 78)], 1.04)
    b += line(h2[0] - 90, h2[1] + 10, 880, 660, "#d8c090", 6)
    b += hat("fur", zx, zy, k * 1.05, 1, "#1e2a5a", tall=1.04) if False else ""
    gx, gy = 1260, 850
    b += grinyov(gx, gy, k * .95, -1, arm=[(40, 70), (100, 90)], arm2=[(60, 50), (120, 78)])
    h3 = _a_hand(gx, gy, k * .95 * .98, -1, [(0, 0), (120, 78)])
    b += line(h3[0] + 80, h3[1] + 4, 1000, 668, "#d8c090", 6)
    b += rect(1400, 760, 160, 18, "#4a2e1c", 4) + rect(1410, 778, 14, 80, "#4a2e1c") + rect(1530, 778, 14, 80, "#4a2e1c")
    b += savelich(1490, 760, 1.25, -1, sit=True, arm=[(40, 20), (26, -22)], arm2=[(30, 30), (30, 80)])
    return b


# ================================================================ 08
def pic08():
    b = planked_room() + window_frost(1150, 130, 240, 300) + glow(1270, 280, 420, "#fff4d0", .25)
    b += rect(60, 580, 460, 22, "#4a3420") + rect(80, 602, 18, 130, "#4a3420") + rect(480, 602, 18, 130, "#4a3420") + rect(100, 540, 420, 40, "#8a5a3a", 6)
    b += table(810, 690, 320, 150, "#7a5a3a")
    # money: a sack and heaps of coins and a paper
    b += path("M740 680 C730 640 780 620 800 620 C830 620 880 640 870 680 Z", "#8a6a44") + line(768, 628, 842, 628, "#4a3a22", 6)
    b += "".join(ell(900 + (i % 4) * 22, 686 - (i // 4) * 8, 18, 6, "#e8c55a") for i in range(8)) + path("M680 690 L740 686 L748 702 L690 706 Z", "#f1ead6")
    k = 1.85
    b += savelich(560, 860, k, 1, arm=[(30, 20), (48, -34)], arm2=[(34, 30), (60, -16)], tilt=-6)
    b += _a_tears(560, 860, k * .95, 1, .95) + _a_tears(560, 860, k * .95, 1, .95)
    b += grinyov(1070, 860, k, -1, tilt=-8, arm=[(10, 60), (20, 100)], arm2=[(70, 10), (160, 0)], wide=1.0)
    b += _a_brows(1070, 860, k * .98, -1, 1.0, "#5a3a24")
    return b


# ================================================================ 09
def pic09():
    b = snow_sky("grey") + hills_far(9, 500) + snow_ground(540, 9)
    b += _a_firs(30, (600, 580, 620, 590, 640, 610), (80, 220, 1380, 1460, 1540, 1000), (240, 340))
    b += path("M780 540 L860 540 L1500 900 L0 900 Z", "#c9d4e0", e=op(.8)) + path("M800 560 L1100 900", "none", "#9aaabc", 8, op(.5)) + path("M830 560 L1400 900", "none", "#9aaabc", 8, op(.5))
    sx, sy, ss = 520, 820, 1.7
    b += _a_kib_back(sx, sy, ss)
    b += savelich(sx + 270, sy - 40, 1.2, 1, sit=True, arm=[(20, 50), (46, 20)], arm2=[(20, 40), (40, 24)], tilt=-10)
    b += grinyov_fur(sx - 40, sy - 40, 1.2, 1, sit=True, arm=[(40, 60), (70, 76)], arm2=[(30, 60), (50, 90)]) + hat("fur", sx - 40, sy - 40, 1.2 * .98, 1, "#3a2a22", sit=True)
    b += _a_kib_front(sx, sy, ss)
    b += _a_horse_pair(1210, 830, .95)
    b += line(sx + 380, sy - 160, 1130, 640, "#2a1a10", 3)
    b += snowfall(10, 70, .6)
    return b


# ================================================================ 10
def pic10():
    b = snow_sky("storm") + snow_ground(480, 10, ("#c4ccd6", "#a4b0c0"))
    b += hill(470, "#a8b2c0", 11, 16)
    sx, sy, ss = 460, 820, 1.55
    b += _a_kib_back(sx, sy, ss)
    b += savelich(sx + 230, sy - 40, 1.1, 1, sit=True, arm=[(20, 50), (46, 30)], arm2=[(20, 40), (40, 40)]) + grinyov_fur(sx - 40, sy - 40, 1.1, 1, sit=True, arm=[(40, 60), (70, 76)]) + hat("fur", sx - 40, sy - 40, 1.1 * .98, 1, "#3a2a22", sit=True)
    b += _a_kib_front(sx, sy, ss)
    b += peasant(sx + 400, sy - 40, 1.25, -1, sit=True, coat="#6a5a46", arm=[(60, 40), (120, 10)], arm2=[(20, 50), (30, 90)]) + hat("fur", sx + 400, sy - 40, 1.25, -1, "#4a3a2c", sit=True)
    b += _a_horse_pair(1090, 830, .98, -90, ("#6a6a72", "#4a3a30"))
    b += line(sx + 440, sy - 130, 1000, 650, "#2a1a10", 3)
    b += rect(0, 0, W, H, "#e8eef4", op(.32)) + blizzard(5, 90) + snowfall(12, 160, .9)
    return b


# ================================================================ 11
def pic11():
    b = vgrad(0, 0, W, H, "#3a4252", "#8a94a4", "#c2cad4")
    b += hill(480, "#7a8494", 13, 14)
    sx, sy, ss = 330, 780, 1.4
    b += _a_kib_back(sx, sy, ss)
    b += grinyov_fur(sx - 30, sy - 40, 1.05, 1, sit=True, arm=[(40, 60), (70, 76)]) + hat("fur", sx - 30, sy - 40, 1.05 * .98, 1, "#3a2a22", sit=True)
    b += savelich(sx + 130, sy - 40, 1.05, 1, sit=True, arm=[(20, 50), (46, 30)], arm2=[(20, 40), (40, 40)])
    b += _a_kib_front(sx, sy, ss)
    b += peasant(sx + 340, sy - 40, 1.2, 1, sit=True, coat="#6a5a46", arm=[(60, 40), (110, 20)]) + hat("fur", sx + 340, sy - 40, 1.2, 1, "#4a3a2c", sit=True)
    b += horse(1000, 800, .9, 1, "#4a3a30") + horse(1130, 780, .85, 1, "#6a6a72")
    # the dark stranger, half lost in the whirl of snow
    px, py = 860, 880
    b += peasant(px, py, 2.0, -1, coat="#2a2220", trousers="#1c1614", hair="#0e0a08", beard=("#0e0a08", 70), arm=[(60, 30), (130, 8)], arm2=[(20, 60), (28, 110)])
    b += hat("fur", px, py, 2.0, -1, "#1e1816") + path(f"M{px-60} {py-570} q40 -10 90 10 q-20 30 -80 20 Z", "#f0f4f8", e=op(.8))
    b += rect(0, 0, W, H, "#e8eef4", op(.26)) + blizzard(7, 100) + snowfall(14, 160, .9)
    return b


# ================================================================ 12
def pic12():
    b = wall("#2c2438", "#261e30", "#150c10", 650) + window("1160", 150, 220, 280, ("#080a22", "#1c2048"), rain=False, curtain=None, garden=False) if False else \
        wall("#2c2438", "#261e30", "#150c10", 650) + window(1160, 150, 220, 280, ("#080a22", "#1c2048"), rain=False, curtain=None, garden=False)
    b += moon(1270, 230, 36) + icon_corner(420, 300, 1.3) + glow(420, 330, 260, "#ffb050", .35)
    b += rug(800, 850, 700, "#3a1a28")
    b += bed(780, 780, 2.0, "#5a2430", "#c8c0b4")
    b += _a_lying_head(780 - 120 * 2.0, 780 - 166 * 2.0, "#a8a8a2", None, "short") if False else ""
    hx, hy = 780 - 120 * 2.0, 780 - 160 * 2.0
    b += f'<g transform="translate({hx} {hy}) scale(1.8) rotate(-90)">' + head(0, 0, "#a8a8a2", "short", None, "#a8a8a2") + "</g>"
    # mother kneeling at the bedside
    b += mother(310, 870, 1.8, 1, sit=True, arm=[(30, -30), (46, -100)], arm2=[(20, -20), (36, -96)])
    b += glow(340, 520, 190, "#fff0b0", .35)
    # the black-bearded peasant with the axe
    px, py = 1250, 860
    b += peasant(px, py, 1.9, -1, coat="#1e1a1c", trousers="#120e10", hair="#0a0608", beard=("#0a0608", 80), arm=[(50, -50), (96, -150)], arm2=[(70, -40), (110, -150)])
    ax, ay = px - 100 * 1.9, py + (-262 - 150) * 1.9
    b += line(ax + 30, ay + 120, ax - 40, ay - 90, "#4a2e1c", 12) + path(f"M{ax-30} {ay-130} L{ax-130} {ay-90} L{ax-120} {ay-10} L{ax-40} {ay-40} Z", "#9aa0aa") + path(f"M{ax-130} {ay-90} L{ax-120} {ay-10}", "none", "#e8eef4", 5)
    b += _a_dark(.38) + glow(800, 380, 560, "#6a7ab8", .14)
    return b


# ================================================================ 13
def pic13():
    b = planked_room() + _a_dark(.18) + window_frost(1260, 120, 190, 240, night=True) + icon_corner(1090, 290, 1.1)
    # stove with the sleeping-platform on top
    b += stove(240, 700, 1.5) + rect(40, 316, 700, 22, "#5a3a22") + rect(34, 332, 712, 8, "#3a2416") + rect(700, 336, 20, 380, "#4a3220")
    # the black-bearded vagabond lying propped on his elbow
    b += path("M170 300 C170 260 400 240 590 262 L600 316 L170 316 Z", "#5a4a3a") + path("M590 262 L620 270 L620 316 L596 316 Z", "#5a4a3a") + ell(160, 300, 26, 14, "#17121a")
    b += path("M590 270 Q650 330 640 316", "none", "#5a4a3a", 24) if False else ""
    b += line(560, 288, 680, 300, "#5a4a3a", 24) + circ(690, 300, 10, SKIN) if False else ""
    b += g(head(0, 0, "#0e0a08", "short", ("#0e0a08", 66)), 640, 246, 1.25) + line(580, 280, 634, 306, "#5a4a3a", 26) + circ(640, 308, 11, SKIN)
    # table with candle
    b += table(1000, 690, 280, 140, "#7a5a3a") + candle(1000, 680, 1.2) + glow(1000, 600, 420, "#ffc873", .35) + cup(920, 684, 1.1) + plate(1080, 686, "#b8602c", .8)
    b += rect(780, 760, 150, 16, "#4a2e1c", 4) + rect(790, 776, 12, 80, "#4a2e1c") + rect(910, 776, 12, 80, "#4a2e1c")
    b += peasant(860, 760, 1.5, -1, sit=True, coat="#8a6a4a", beard=("#6a4a2a", 36), arm=[(20, 60), (60, 70)], arm2=[(10, 50), (40, 80)]) if False else ""
    b += cossack(830, 830, 1.5, -1, sit=True, arm=[(30, 40), (62, 60)], arm2=[(10, 50), (30, 90)])
    b += grinyov(1330, 860, 1.7, -1, sit=True, seat="#4a2e1c", arm=[(40, 60), (80, 50)], arm2=[(40, 70), (60, 100)])
    b += rect(1450, 790, 150, 20, "#4a2e1c", 4) if False else ""
    b += savelich(1520, 880, 1.3, -1, sit=True, arm=[(10, 70), (30, 100)], arm2=[(20, 70), (30, 110)], tilt=14)
    b += rect(1420, 740, 180, 18, "#4a2e1c", 4)  # bench behind savelich
    b += "".join(path(f"M{1500 + i*28} {560 - i*22} l22 0 l-22 18 l22 0", "none", "#c8d8f0", 4, op(.8)) for i in range(3)) if False else ""
    b += _a_dark(.12)
    return b


# ================================================================ 14
def pic14():
    b = planked_room() + window_frost(130, 130, 250, 320) + glow(260, 300, 520, "#ffe0a0", .35)
    b += table(1320, 690, 300, 140, "#7a5a3a") + samovar(1320, 690, .9) if False else ""
    b += table(1360, 700, 300, 140, "#7a5a3a") + samovar(1330, 692, .8) + cup(1430, 696, 1.0) + icon_corner(1180, 330, 1.2)
    k = 1.9
    px, py = 760, 860
    b += pugachev(px, py, k, 1, coat="#c8bfae", trousers="#2a2420", wide=1.18, arm=[(30, 40), (70, 24)], arm2=[(10, 50), (18, 20)], tilt=0)
    b += "".join(path(f"M{px+ ox*k} {py-300*k+oy*k} l10 -8 l-8 -8 l10 -8", "none", "#17121a", 4) for ox, oy in ((-26, 70), (30, 70), (-4, 200)))
    b += path(f"M{px-30*k} {py-148*k} L{px+28*k} {py-148*k} L{px+34*k} {py-110*k} L{px-34*k} {py-110*k} Z", "#c8bfae") if False else ""
    b += hat("fur", px, py, k * 1.04, 1, "#2a2a2e")
    gx = 1110
    b += grinyov(gx, 870, k, -1, arm=[(40, 60), (110, 36)], arm2=[(10, 60), (20, 100)])
    hx, hy = _a_hand(gx, 870, k * .98, -1, [(0, 0), (110, 36)])
    b += rect(hx - 12, hy - 36, 24, 36, "#dfe8f0", 3, op(.9)) + rect(hx - 10, hy - 22, 20, 18, "#e8f0f6", 2)
    b += savelich(430, 870, k, 1, arm=[(40, 20), (60, -40)], arm2=[(40, 30), (74, -20)])
    b += _a_brows(430, 870, k * .95, 1, .95) + _a_tears(430, 870, k * .95, 1, .95)
    return b


# ================================================================ 15
def pic15():
    b = wall("#6a6a58", "#5e5e4c", "#3a2a1c", 640) + window(1160, 120, 240, 300, ("#9aa8b8", "#d4dce0"), rain=False, curtain="#3a4a3a", garden=False)
    b += flag(160, 650, .9) + rect(420, 150, 330, 230, "#d8c898", 4) + path("M440 240 Q520 190 600 260 T730 230 M440 330 Q560 280 700 340", "none", "#6a8a9a", 6) + path("M470 200 L700 210", "none", "#8a7a52", 4)
    b += rug(800, 850, 700, "#4a2a30") + glow(950, 500, 520, "#ffc873", .25)
    b += rect(780, 640, 640, 24, "#4a2e1c", 4) + rect(800, 664, 22, 160, "#4a2e1c") + rect(1380, 664, 22, 160, "#4a2e1c") + rect(780, 664, 640, 70, "#3a2416")
    b += path("M840 632 L980 626 L1000 640 L860 646 Z", "#f1ead6") + candle(1300, 636, 1.1) + rect(1090, 604, 70, 30, "#2a2a30", 4)
    b += chair(1520, 840, 1.6, "#4a2e1c", -1)
    k = 1.6
    gx, gy = 1250, 830
    b += general(gx, gy, k, -1, sit=True, arm=[(50, 50), (110, 90)], arm2=[(30, 70), (90, 100)])
    b += hat("wig", gx, gy, k * 1.06, -1, "#f0ece4", tall=1.08, sit=True)
    h = _a_hand(gx, gy, k * 1.06, -1, [(0, 0), (110, 90)], 1.08, True)
    b += path(f"M{h[0]-30} {h[1]-70} L{h[0]+40} {h[1]-76} L{h[0]+46} {h[1]+10} L{h[0]-26} {h[1]+16} Z", "#f1ead6") + circ(h[0] + 8, h[1] - 10, 8, "#b8302a") + "".join(line(h[0] - 18, h[1] - 54 + i * 12, h[0] + 30, h[1] - 56 + i * 12, "#8a7a5a", 2) for i in range(4))
    b += grinyov(470, 860, 1.75, 1, arm=[(10, 60), (20, 100)], arm2=[(10, 60), (36, 110)]) + rect(500, 700, 50, 26, "#2a2a30", 4) if False else ""
    b += grinyov(470, 860, 1.75, 1, arm=[(10, 60), (20, 100)], arm2=[(30, 60), (40, 110)])
    return b


PICS = {"01_old_grinyov_writes": pic01, "02_grinyov_estate": pic02, "03_beaupre_arrives": pic03, "04_beaupre_thrown_out": pic04, "05_honey_jam": pic05,
        "06_departure_home": pic06, "07_billiards_zurin": pic07, "08_savelich_debt": pic08, "09_road_sulk": pic09, "10_buran": pic10, "11_guide_in_snow": pic11,
        "12_dream_axe": pic12, "13_inn_night": pic13, "14_hareskin_coat": pic14, "15_orenburg_general": pic15}

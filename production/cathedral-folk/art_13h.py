#!/usr/bin/env python3
"""Cathedral Folk, block 13, no-people pictures (Haiku module, art_13h): the empty house after the funeral, the October road at night, the stone yard with the pyramid, the night street, the Easter cemetery."""
from leskov_common import *


# ---------------------------------------------------------------- helpers of this block
def b13h_cross(x, y, h, col="#5a4630"):
    return rect(x - 3, y - h, 6, h, col) + rect(x - h * .28, y - h * .76, h * .56, 6, col)


def b13h_stone(x, y, h, col="#b8b4a8"):
    return path(f"M{x-18} {y} L{x-18} {y-h*.7:.0f} Q{x} {y-h-14:.0f} {x+18} {y-h*.7:.0f} L{x+18} {y} Z", col) + line(x - 18, y - 4, x + 18, y - 4, "#8a867c", 4)


def b13h_birch(x, base, h, trunk="#e6e2d8", marks="#3a3830"):
    """Bare birch: a thin pale trunk with dark marks and a few branches."""
    b = path(f"M{x-7} {base} Q{x+2} {base-h*.5:.0f} {x-2} {base-h} L{x+4} {base-h} Q{x+10} {base-h*.5:.0f} {x+7} {base} Z", trunk)
    for f in (.15, .33, .47, .62, .8):
        b += rect(x - 4 + (f * 7) % 6 - 2, base - h * f, 6, 5, marks)
    for dy, dx in ((.58, 70), (.68, -60), (.8, 46), (.9, -34)):
        yb = base - h * dy
        b += line(x, yb + 40, x + dx, yb - 30, trunk, 5)
    return b


def b13h_pyramid(cx, base_y, w, h):
    """A stone pyramid with the lit right face and the shaded left face, and its courses of hewn stone."""
    apex = base_y - h
    b = path(f"M{cx} {apex} L{cx - w / 2:.0f} {base_y} L{cx} {base_y} Z", "#a29a8a")
    b += path(f"M{cx} {apex} L{cx + w / 2:.0f} {base_y} L{cx} {base_y} Z", "#dcd4c4")
    for k in range(1, 6):
        f = k / 6
        yy = base_y - h * f
        half = w / 2 * (1 - f)
        b += line(cx - half, yy, cx + half, yy, "#8a8274", 3, op(.7))
    return b


def b13h_block(x, y, w, h):
    return rect(x, y, w, h, "#cfc7b6", 4) + rect(x, y + h - 10, w, 10, "#8a8274", 4) + rect(x + 6, y + 8, max(w - 40, 10), 6, "#e6e0d4", 3, op(.6))


# ---------------------------------------------------------------- 1301 the empty house
def empty_house():
    """Tuberozov's house, a dead quiet yard after the funeral: grey autumn day, shut shutters, no smoke, no one."""
    b = vgrad(0, 0, W, 600, "#9ea6a8", "#d4d6d0", "#e8e6de")
    b += clouds(41, 6, 50, 230, "#f6f6f2", .55)
    b += hill(430, "#6e7a70", 41, 18)
    b += tree(70, 560, 480, "#2e2a24", ("#5e6446", "#6a6e4c", "#4e5438"), 41)
    b += tree(1540, 540, 430, "#2e2a24", ("#6a6446", "#5a5a3c", "#7a7450"), 42)
    b += vgrad(0, 560, W, 340, "#8a8866", "#5a5a40") + tufts(43, 590, 900, 60, "#6e7050")
    # the road from the gate to the door
    b += path("M840 900 L900 700 L1000 700 L1090 900 Z", "#b4a68a", None, 0, op(.8))
    # the house: grey boards, dark roof, shut shutters, a chimney with no smoke
    b += rect(720, 440, 460, 220, "#8a7660") + "".join(rect(740 + i * 40, 452, 6, 200, "#7a6650", 0, op(.35)) for i in range(11))
    b += path("M700 446 L950 292 L1200 446 Z", "#403c38") + path("M950 292 L1200 446 L950 446 Z", "#524e48")
    b += rect(690, 436, 520, 14, "#2e2a26", 4) + rect(1090, 300, 40, 100, "#6a5a50") + rect(1082, 292, 56, 14, "#4a423c")
    for xw in (758, 1048):
        b += rect(xw - 14, 478, 96, 100, "#5a5e60", 2) + rect(xw, 486, 68, 84, "#2e3236")
        b += rect(xw - 22, 480, 18, 96, "#6e7a80") + rect(xw + 72, 480, 18, 96, "#6e7a80")
        b += line(xw + 34, 486, xw + 34, 570, "#5a5e60", 4) + line(xw, 528, xw + 68, 528, "#5a5e60", 4)
    b += rect(920, 548, 60, 112, "#4a3424", 4) + rect(900, 660, 100, 14, "#6a5a48")
    # the yard: fence, well, bench, empty kennel, bare tree
    b += fence(0, 640, 720, "#5a4a36")
    b += line(300, 470, 300, 690, "#4a3424", 12) + line(262, 486, 338, 486, "#4a3424", 10) + line(300, 486, 300, 540, "#8a7a5a", 3)
    b += ell(300, 700, 44, 12, "#5a5450") + rect(284, 540, 32, 30, "#6a5a4a", 4)
    b += rect(560, 650, 130, 12, "#5a4630", 3) + rect(572, 662, 10, 34, "#4a3828") + rect(668, 662, 10, 34, "#4a3828")
    b += rect(1300, 700, 120, 60, "#5a4630", 4) + path("M1290 702 L1360 648 L1430 702 Z", "#4a3a2a") + ell(1360, 730, 26, 28, "#1e1a16")
    b += path("M1400 700 Q1410 520 1390 360", "none", "#3a3028", 16)
    b += line(1408, 560, 1480, 470, "#3a3028", 8) + line(1398, 480, 1340, 400, "#3a3028", 7) + line(1392, 420, 1430, 340, "#3a3028", 6)
    # dead leaves on the ground
    r = R(44)
    b += "".join(ell(r.uniform(0, W), r.uniform(640, 890), r.uniform(6, 12), r.uniform(3, 6), r.choice(["#b07a3a", "#8a6a30", "#7a5a2a"]), f'transform="rotate({r.uniform(0, 180):.0f})"') for _ in range(26))
    b += rect(0, 0, W, H, "#7a8088", 0, op(.12))
    return b


# ---------------------------------------------------------------- 1307 the October road
def october_road():
    """October night road to the province town: moon, stars, a long dirt road, bare birches, a milestone, a small town on the horizon."""
    b = starsky(77, 110, 600, "#0a0e2c", "#2e3864")
    b += moon(1250, 170, 52, .95)
    b += hill(540, "#1c2442", 78, 14)
    # the town on the horizon, lit windows
    b += house(640, 590, .28, "#262a46", "#181c30", lit=False) + house(860, 580, .36, "#2a2e4e", "#1a1e34", lit=True) + house(1010, 585, .3, "#262a46", "#181c30", lit=True)
    b += rect(1140, 430, 26, 160, "#1c2240") + path("M1140 430 L1153 380 L1166 430 Z", "#1c2240") + line(1153, 380, 1153, 360, "#1c2240", 3)
    b += vgrad(0, 560, W, 340, "#2c3444", "#151a28")
    # the road, going away to the town
    b += path("M660 580 L940 580 L1500 900 L100 900 Z", "#4c4e5c")
    b += line(660, 580, 100, 900, "#2a2e3c", 8) + line(940, 580, 1500, 900, "#2a2e3c", 8)
    b += path("M700 580 L900 580 L1000 640 L760 640 Z", "#6a7090", None, 0, op(.5))
    # puddles with the moon in them
    b += ell(560, 760, 70, 12, "#8a94c4", op(.55)) + ell(1040, 840, 90, 14, "#8a94c4", op(.55)) + ell(420, 880, 60, 10, "#8a94c4", op(.5))
    b += circ(1040, 840, 6, "#f4f0e0", op(.7)) + circ(560, 760, 4, "#f4f0e0", op(.6))
    # bare birches along the road
    b += b13h_birch(560, 600, 280) + b13h_birch(470, 680, 420) + b13h_birch(300, 780, 520)
    b += b13h_birch(1060, 600, 260) + b13h_birch(1200, 700, 420) + b13h_birch(1400, 820, 520)
    # a haystack, a milestone, a telegraph pole with its wire
    b += path("M300 660 C312 610 380 600 404 660 Z", "#7a6a40") + path("M360 660 C372 630 392 618 404 660 Z", "#5a4a2a")
    b += rect(1068, 610, 24, 80, "#d8d4c8") + rect(1068, 610, 24, 12, "#2a2e3c") + rect(1068, 650, 24, 10, "#2a2e3c")
    b += line(1320, 470, 1320, 640, "#2a2420", 10) + line(1300, 490, 1340, 490, "#2a2420", 6) + path("M0 470 Q420 430 1320 490", "none", "#1a1e2a", 2)
    # a low mist over the fields
    b += rect(0, 540, W, 120, "#8a94b8", 0, op(.12))
    return b


# ---------------------------------------------------------------- 1309 the stone yard with the pyramid
def stoneyard():
    """Popygin the millstone-maker's yard: a giant stone pyramid half hewn, blocks on the ground, a sledge, a shed, afternoon sun."""
    b = sky("day")
    b += clouds(51, 5, 60, 220, "#ffffff", .6)
    b += tree(90, 560, 420, "#3a2c20", ("#5a7048", "#6a8052", "#4a5e3c"), 51)
    b += tree(1500, 560, 440, "#3a2c20", ("#5a7048", "#6a8052", "#4a5e3c"), 52)
    # the stone wall of the yard, further back
    b += rect(0, 500, W, 70, "#9a8e7a") + rect(0, 494, W, 10, "#c8bca6")
    b += "".join(rect(x, 510, 90, 50, "#8a7e6a", 2) for x in range(0, W, 110))
    b += vgrad(0, 560, W, 340, "#b4a888", "#7a6e58") + tufts(52, 570, 900, 30, "#8a9a60")
    # the sun
    b += glow(1440, 160, 360, "#fff4d0", .55) + circ(1440, 160, 36, "#fff8e0")
    # the shed on the left with stone blocks in its dark front
    b += rect(40, 380, 420, 190, "#6a5a48") + path("M20 392 L250 280 L480 392 Z", "#3a3026") + rect(10, 384, 480, 14, "#2a2018", 4)
    b += rect(100, 450, 240, 120, "#2a2018") + rect(120, 500, 80, 70, "#8a8274", 2) + rect(210, 520, 110, 50, "#9a9284", 2)
    b += rect(64, 440, 18, 150, "#4a3a2a") + rect(440, 440, 18, 150, "#4a3a2a")
    # the pyramid, hewn to the top, with a scaffold pole on its right face
    b += b13h_pyramid(880, 690, 560, 440)
    b += line(1000, 440, 1000, 690, "#6a5236", 8) + line(1000, 540, 1040, 540, "#6a5236", 6)
    # the shadow on the yard and the chips at its foot
    b += path("M860 690 L470 712 L500 730 L900 696 Z", "#3a3228", None, 0, op(.25))
    r = R(53)
    b += "".join(circ(880 + r.uniform(-260, 260), 690 + r.uniform(0, 26), r.uniform(3, 7), "#e0d8c8") for _ in range(22))
    # blocks on the ground in front
    for x, y, w, h in ((150, 790, 200, 90), (400, 830, 140, 60), (1230, 780, 160, 80), (1260, 710, 120, 60)):
        b += b13h_block(x, y, w, h)
    # a big sledge with a block on it
    b += path("M1040 820 L1500 820 L1490 834 L1050 834 Z", "#4a3420") + rect(1120, 730, 260, 88, "#dcd4c4", 4) + rect(1120, 730, 260, 12, "#b8b0a0", 4)
    # chisel and mallet
    b += line(620, 820, 700, 790, "#6a6a6a", 6) + line(700, 868, 780, 826, "#5a4030", 10) + rect(764, 808, 40, 26, "#3a3028", 4)
    b += rect(0, 0, W, H, "#fff0c0", 0, op(.08))
    return b


# ---------------------------------------------------------------- 1314 the night street
def night_street():
    """Empty night street in the town, the 'devil' scares everyone indoors: snow falling, the lamps on, a barrel knocked over."""
    b = starsky(88, 60, 500, "#070a20", "#1c2148")
    b += moon(360, 150, 50, .7)
    b += clouds(89, 4, 80, 230, "#1e2446", .75)
    # far houses on the other side of the street
    b += house(560, 540, .36, "#262a44", "#151a2e", lit=False) + house(820, 540, .42, "#2c3050", "#171b30", lit=True) + house(1080, 530, .4, "#2a2e4e", "#171b30", lit=True)
    b += vgrad(0, 540, W, 360, "#3a3e56", "#15172a")
    # the cobbles, in perspective
    b += "".join(line(800 + (x - 800) * .5, 560, x, 900, "#0a0c1e", 3, op(.4)) for x in range(-400, 2100, 120))
    # the near houses
    b += house(230, 690, .95, "#4a4e64", "#282c40", lit=False) + house(1380, 700, .95, "#564e5a", "#2a2636", lit=True)
    # the lamps
    b += lamp(640, 760, .9, "#c8603c", halo=True) + lamp(1000, 640, .55, "#c8603c", halo=True)
    # a barrel knocked over in the middle of the road
    b += rect(940, 820, 150, 80, "#4e3620", 30) + ell(940, 860, 14, 40, "#6a5030") + ell(1090, 860, 14, 40, "#6a5030")
    b += line(960, 820, 960, 900, "#2a1c10", 6) + line(1040, 820, 1040, 900, "#2a1c10", 6)
    # snow on the road and falling snow in the air
    b += spots(90, 120, 600, 900, ["#f4f6fa"], 1.2, 3)
    b += spots(91, 80, 0, 560, ["#e8ecf4"], 1, 2.4)
    return b


# ---------------------------------------------------------------- 1326 the cemetery on Easter morning
def easter_graves():
    """Final: the cemetery on Easter morning, the pyramid and the graves; dawn light, the gilt dome of the church far away, candles on the graves."""
    b = sky("dawn")
    b += glow(1100, 420, 560, "#fff0b0", .7)
    b += hill(470, "#8a9e8a", 97, 14)
    # the church far away, with a gilt dome and a bell tower
    b += rect(600, 400, 260, 170, "#e6dccb") + ell(730, 396, 62, 58, "#e8b858") + line(730, 338, 730, 296, "#e8b858", 6) + line(716, 316, 744, 316, "#e8b858", 5)
    b += rect(880, 330, 70, 240, "#e6dccb") + path("M880 330 L915 262 L950 330 Z", "#6a8a78") + line(915, 262, 915, 236, "#e8b858", 5)
    b += rect(640, 450, 22, 44, "#ffd98a", 10) + rect(690, 450, 22, 44, "#ffd98a", 10) + rect(905, 380, 22, 40, "#ffd98a", 10) + rect(712, 510, 36, 60, "#5a4030", 16)
    b += rect(560, 566, 420, 14, "#b8ae9c")
    # birches in fresh green, far and near
    b += tree(380, 560, 300, "#4a4034", ("#7a9a70", "#6a8a60", "#8aa878"), 100) + tree(1230, 560, 320, "#4a4034", ("#7a9a70", "#6a8a60", "#8aa878"), 101)
    b += tree(160, 660, 480, "#5a4a3a", ("#a8c888", "#8ab070", "#c0d8a0"), 98) + tree(1460, 660, 520, "#5a4a3a", ("#a8c888", "#8ab070", "#c0d8a0"), 99)
    # the grass of the cemetery and the path to the pyramid
    b += grass(600, ("#9ac07a", "#6a9456"), 102, 110)
    b += path("M720 900 L780 700 L820 700 L880 900 Z", "#d8c8a0", None, 0, op(.7))
    # the rays of the sun
    for dx in (-700, -420, -160, 160, 420, 700):
        b += line(1100, 420, 1100 + dx, 900, "#fff6d0", 60, op(.10))
    # the pyramid, with a small cross on its top
    b += b13h_pyramid(800, 700, 260, 320)
    b += line(800, 380, 800, 350, "#5a4630", 6) + line(790, 362, 810, 362, "#5a4630", 5)
    # the graves: wooden crosses and stones, in rows, with a wreath here and there
    r = R(103)
    for y, n, sc in ((640, 10, .6), (720, 8, .8), (810, 6, 1.0)):
        for i in range(n):
            x = 60 + i * (1480 / n) + r.uniform(-30, 30)
            if abs(x - 800) < 130 * max(0, y - 380) / 320 + 24:   # keep the pyramid and its path clear
                continue
            if r.random() < .6:
                b += b13h_cross(x, y, 90 * sc)
            else:
                b += b13h_stone(x, y, 80 * sc)
            if r.random() < .5:
                b += circ(x, y - 6, 4 + 3 * sc, r.choice(["#f4f0e0", "#e8a0b0", "#f0d060"]))
    # candles lit on two graves
    b += candle(560, 780, .9) + candle(1030, 840, 1.1)
    return b

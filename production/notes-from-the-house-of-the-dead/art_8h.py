#!/usr/bin/env python3
"""Notes from the House of the Dead, block 8 (I.10): the illustrations WITHOUT people. Each function returns the svg body (artlib.svg adds the root and vignette)."""
from dead_common import *


# ---------------------------------------------------------------- the barrack seen in perspective
def _f(t):
    """scale of the room at depth t (0 = near edge of the picture, 1 = far wall)"""
    return 1 - .53 * t


def _lw(t, h=0, d=0):
    """point on the left wall (d = inward offset) at depth t and height h above the floor"""
    return (520 * t + d * _f(t), 900 - 280 * t - h * _f(t))


def _rw(t, h=0, d=0):
    """point on the right wall"""
    return (1600 - 520 * t - d * _f(t), 900 - 280 * t - h * _f(t))


def _poly(pts, f, e=""):
    return path("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z", f, None, 0, e)


def _hall(wall, wall_r, far, floor, ceil):
    """an empty barrack room: vaulted ceiling with beams, two side walls with log courses, far wall, dark boards"""
    b = _poly([(0, 0), (520, 200), (520, 620), (0, 900)], wall)
    b += _poly([(1600, 0), (1080, 200), (1080, 620), (1600, 900)], wall_r)
    b += _poly([(0, 0), (1600, 0), (1080, 200), (520, 200)], ceil)
    b += rect(520, 200, 560, 420, far)
    b += _poly([(0, 900), (520, 620), (1080, 620), (1600, 900)], floor)
    for xb in range(0, 1601, 200):
        b += line(xb, 0, 520 + xb * .35, 200, "#00000050", 8)
    for xb in range(0, 1601, 160):
        b += line(xb, 900, 800 + (xb - 800) * .35, 620, "#00000040", 3)
    for h in (240, 420, 600):
        b += line(*_lw(0, h), *_lw(1, h), "#00000030", 6) + line(*_rw(0, h), *_rw(1, h), "#00000030", 6)
    return b


def _lwindow(t0, t1, h0, h1, sky, bar, frost=True):
    """small barred window in the left wall, between depths t0..t1 and heights h0..h1"""
    b = _poly([_lw(t0 - .01, h1 + 10), _lw(t1 + .01, h1 + 10), _lw(t1 + .01, h0 - 10), _lw(t0 - .01, h0 - 10)], "#2a1a14")
    b += _poly([_lw(t0, h1), _lw(t1, h1), _lw(t1, h0), _lw(t0, h0)], sky)
    for k in (1, 2):
        tt = t0 + (t1 - t0) * k / 3
        b += line(*_lw(tt, h1), *_lw(tt, h0), bar, 5)
    b += line(*_lw(t0, (h0 + h1) / 2), *_lw(t1, (h0 + h1) / 2), bar, 5)
    if frost:
        for k in range(6):
            x, y = _lw(t0 + (t1 - t0) * (k + .5) / 6, h1 - 6 + (k % 2) * 8)
            b += ell(x, y, 10 * _f(t0), 5, "#ffffff", op(.85))
        b += _poly([_lw(t0, h0 + 12), _lw(t1, h0 + 12), _lw(t1, h0), _lw(t0, h0)], "#ffffff", op(.55))
    return b


def _shelf(side, t0, t1, h, top, face, legs, d=90, th=16):
    """a plank bed along a wall: top surface, front face, two legs"""
    P = _lw if side == "L" else _rw
    b = _poly([P(t0, h), P(t1, h), P(t1, h, d), P(t0, h, d)], top)
    b += _poly([P(t0, h, d), P(t1, h, d), P(t1, h - th, d), P(t0, h - th, d)], face)
    for t in (t0, t1):
        b += line(*P(t, h - th, d), *P(t, 0, d), legs, 10)
    return b


def _heap(side, t, h, col, lite, rx=56, ry=18, d=40):
    """a bundle of sheepskin coats folded on a plank bed"""
    P = _lw if side == "L" else _rw
    x, y = P(t, h, d)
    f = _f(t)
    b = ell(x, y - ry * .5 * f, rx * f, ry * f, col)
    b += ell(x - 10 * f, y - ry * .9 * f, rx * .55 * f, ry * .45 * f, lite)
    b += path(f"M{x - rx * f * .8:.0f} {y - ry * .4 * f:.0f} Q{x:.0f} {y - ry * .9 * f:.0f} {x + rx * f * .8:.0f} {y - ry * .2 * f:.0f}", "none", "#00000040", 3 * f)
    return b


def barrack_eve_waiting():
    b = _hall("#8c7c64", "#6e5f4c", "#b8a88c", "#3c2e24", "#5a4c3c")
    # blue-grey evening light from the two frosted windows, falling on the boards
    b += _lwindow(.10, .28, 560, 700, "#9fb3cc", "#2a2018") + _lwindow(.50, .66, 560, 700, "#9fb3cc", "#2a2018")
    b += _poly([_lw(.10, 560), _lw(.28, 560), (420, 900), (20, 900)], "#c4d4ea", op(.12))
    b += _poly([_lw(.50, 560), _lw(.66, 560), (700, 900), (360, 900)], "#c4d4ea", op(.10))
    # the plank-beds, two tiers on each wall, with the coats folded neatly
    top, face, legs = "#9a7444", "#5e4224", "#3e2a18"
    b += _shelf("L", .02, .98, 120, top, face, legs) + _shelf("L", .02, .98, 250, top, face, legs)
    b += _shelf("R", .02, .98, 120, top, face, legs) + _shelf("R", .02, .98, 250, top, face, legs)
    for t in (.18, .50, .82):
        b += _heap("L", t, 120, "#b08a58", "#e8d6aa")
        b += _heap("R", t, 120, "#a98656", "#e6d0a2")
    for t in (.30, .70):
        b += _heap("L", t, 250, "#a08060", "#e0cca0", rx=48, ry=16)
        b += _heap("R", t, 250, "#9a7a58", "#dcc69a", rx=48, ry=16)
    # tin mugs and a loaf laid out for the feast, a sack and a tied bundle
    for t in (.38, .58):
        x, y = _lw(t, 120, 60)
        b += rect(x - 7, y - 16, 14, 16, "#aab2bc", 3) + ell(x, y - 16, 7, 3, "#d8dee6")
    x, y = _rw(.64, 120, 60)
    b += ell(x, y - 8, 22, 9, "#b8783a") + ell(x, y - 14, 16, 5, "#d89a58")
    x, y = _rw(.86, 0, 60)
    b += ell(x, y - 26, 44, 26, "#a08660") + path(f"M{x - 10:.0f} {y - 50:.0f} Q{x:.0f} {y - 60:.0f} {x + 10:.0f} {y - 50:.0f}", "none", "#6a5a40", 5)
    x, y = _lw(.90, 0, 40)
    b += ell(x, y - 18, 30, 16, "#d8c8a0") + ell(x, y - 26, 14, 7, "#e8dcc0", op(.7))
    # a goose hung by its neck from a nail in the wall
    x, y = _lw(.42, 410)
    b += circ(*_lw(.42, 522), 3, "#3a3028") + line(*_lw(.42, 522), x, y - 36 * _f(.42), "#3a3028", 3)
    b += ell(x, y, 36 * _f(.42), 20 * _f(.42), "#e4dccb") + path(f"M{x + 22:.0f} {y - 6:.0f} Q{x + 40:.0f} {y - 40:.0f} {x + 26:.0f} {y - 62:.0f}", "none", "#e4dccb", 10)
    b += circ(x + 26, y - 66, 9, "#e4dccb") + path(f"M{x + 34:.0f} {y - 68:.0f} L{x + 46:.0f} {y - 64:.0f} L{x + 34:.0f} {y - 62:.0f} Z", "#c8a060")
    # the far wall: two tallow candles on a shelf above the stove
    b += rect(600, 330, 340, 14, "#6a4a2a", 3) + rect(610, 344, 10, 30, "#4a3018") + rect(920, 344, 10, 30, "#4a3018")
    b += tallow(660, 330, 1.2) + tallow(960, 330, 1.2)
    b += stove(760, 620, .8)
    b += glow(760, 520, 340, "#ffb060", .2)
    return b


# ---------------------------------------------------------------- the kitchen on Christmas morning
def _ladle(x, y):
    return line(x, y - 60, x, y, "#6a4a2a", 6) + ell(x, y + 14, 22, 18, "#6a6660") + ell(x, y + 10, 16, 12, "#4a4640")


def _cake_round(x, y):
    """a low round cheesecake on the table, base at y"""
    return rect(x - 50, y - 44, 100, 44, "#e8c880", 6) + ell(x, y - 44, 50, 14, "#f6dca0") + ell(x - 10, y - 46, 26, 5, "#fff2c8", op(.7))


def _honey(x, y):
    return rect(x - 30, y - 24, 60, 24, "#7a4a20", 10) + "".join(circ(x + dx, y - 14 + dy, 3, "#d8a040") for dx, dy in ((-16, -4), (-4, 2), (10, -5), (18, 3)))


def _plate_pancakes(x, y):
    b = ell(x, y - 4, 64, 15, "#8a6a40") + ell(x, y - 8, 56, 11, "#a88050")
    for k in range(4):
        b += ell(x, y - 14 - k * 8, 50 - k * 2, 11, "#e8b860") + ell(x - 8, y - 17 - k * 8, 16, 4, "#f8d890", op(.6))
    return b


def _kalach(x, y, rx=42):
    """a white braided kalach roll, base at y"""
    return ell(x, y - 20, rx, 22, "#f4e8cc") + path(f"M{x - rx * .6:.0f} {y - 22:.0f} Q{x:.0f} {y - 34:.0f} {x + rx * .6:.0f} {y - 22:.0f}", "none", "#c8a878", 4) + \
        path(f"M{x - rx * .6:.0f} {y - 14:.0f} Q{x:.0f} {y - 4:.0f} {x + rx * .6:.0f} {y - 14:.0f}", "none", "#c8a878", 3)


def _goose(x, y):
    """a plucked goose lying on the bench, head to the right"""
    return ell(x, y - 26, 62, 30, "#ece2d2") + path(f"M{x + 40:.0f} {y - 30:.0f} Q{x + 66:.0f} {y - 84:.0f} {x + 54:.0f} {y - 104:.0f}", "none", "#ece2d2", 16) + \
        circ(x + 58, y - 110, 12, "#ece2d2") + path(f"M{x + 68:.0f} {y - 112:.0f} L{x + 84:.0f} {y - 106:.0f} L{x + 68:.0f} {y - 102:.0f} Z", "#d8a860") + \
        line(x - 30, y - 4, x - 36, y + 4, "#c8a880", 4) + line(x - 6, y - 4, x - 12, y + 4, "#c8a880", 4) + ell(x - 40, y - 30, 14, 8, "#d8cbb4")


def gifts_of_kalachi():
    b = vgrad(0, 0, W, 700, "#1c1612", "#3e3228", "#5a4a3a")
    # the smoke-darkened vault
    for x in range(-100, W + 300, 400):
        b += path(f"M{x} 700 L{x} 300 Q{x + 200} 110 {x + 400} 300 L{x + 400} 700", "none", "#2a221c", 14)
    b += ell(300, 40, 320, 120, "#0e0a08", op(.35)) + ell(1100, 30, 320, 110, "#0e0a08", op(.3))
    # the floor
    b += vgrad(0, 690, W, 210, "#4a3828", "#241a12")
    for xb in range(-400, 2001, 200):
        b += line(xb, 900, 800 + (xb - 800) * .3, 690, "#00000040", 3)
    # the three great whitewashed stoves along the left wall, with pots and a cauldron steaming on them
    for sx in (230, 480, 730):
        b += stove(sx, 690, .9)
        b += glow(sx, 630, 170, "#ff8a30", .25)
    b += ell(230, 428, 74, 24, "#1a1614") + ell(230, 418, 70, 12, "#3a322c") + path("M150 428 Q130 420 146 404", "none", "#1a1614", 8) + path("M310 428 Q330 420 314 404", "none", "#1a1614", 8)
    b += ell(480, 432, 42, 16, "#2a2420") + ell(480, 424, 38, 8, "#4a4440") + ell(730, 430, 40, 16, "#3a3430") + rect(704, 402, 52, 8, "#5a544e", 3)
    for sx, sy in ((214, 396), (236, 380), (478, 396), (726, 390)):
        b += path(f"M{sx} {sy} C{sx - 26} {sy - 36} {sx + 22} {sy - 70} {sx - 4} {sy - 110}", "none", "#ffffff", 12, op(.22))
    # the wall: ladles, and a window at right letting in the blue dawn
    b += _ladle(880, 300) + _ladle(930, 300) + _ladle(980, 300)
    b += rect(1316, 106, 178, 168, "#2a1e16", 6) + vgrad(1330, 120, 150, 140, "#6f88aa", "#cfdcea")
    b += ell(1346, 150, 24, 12, "#ffffff", op(.5)) + ell(1450, 240, 30, 10, "#ffffff", op(.45)) + ell(1404, 136, 18, 8, "#ffffff", op(.4))
    b += line(1405, 120, 1405, 260, "#2a1e16", 8) + line(1330, 190, 1480, 190, "#2a1e16", 8)
    b += _poly([(1330, 262), (1480, 262), (1200, 700), (1600, 700)], "#cfe0f4", op(.12))
    # the long plank table: cheesecakes, honey-cakes, pancakes, a tall loaf, kalachi, the sucking-pig
    b += rect(150, 700, 1300, 22, "#9a7448", 4) + line(150, 711, 1450, 711, "#5a3e22", 2, op(.6))
    b += rect(200, 722, 24, 160, "#5a3e22") + rect(1330, 722, 24, 160, "#5a3e22") + rect(770, 722, 20, 160, "#5a3e22")
    b += _cake_round(250, 700) + _cake_round(370, 700)
    b += _honey(470, 700) + _honey(540, 700)
    b += _plate_pancakes(660, 700)
    b += rect(800, 572, 120, 128, "#c8884a", 50) + rect(812, 604, 96, 12, "#e0a868", 6, op(.6)) + path("M830 600 Q860 586 890 600", "none", "#8a5a2a", 3)
    for x, y, rx in ((940, 700, 42), (1000, 694, 42), (1060, 698, 40), (1120, 696, 42), (1180, 700, 40), (970, 668, 38), (1030, 664, 38), (1090, 666, 38), (1150, 664, 38), (1210, 668, 36)):
        b += _kalach(x, y, rx)
    # the tin tray with the roasted sucking-pig
    b += ell(1300, 692, 110, 14, "#a8aab0") + ell(1300, 688, 96, 10, "#c8cad0", op(.8))
    b += ell(1296, 660, 84, 26, "#b8622a") + ell(1296, 658, 70, 18, "#d88a48", op(.6)) + ell(1372, 652, 30, 18, "#b8622a") + ell(1376, 640, 10, 6, "#e8b070")
    b += path("M1214 660 Q1190 644 1202 630", "none", "#b8622a", 8) + line(1270, 684, 1262, 698, "#8a4a20", 6) + line(1310, 684, 1316, 698, "#8a4a20", 6)
    # tubs and bundles on the floor, the sheepskin on the stool
    b += rect(40, 720, 124, 170, "#8a6a40", 8) + ell(102, 720, 62, 14, "#a88a58") + line(40, 766, 164, 766, "#3a2a18", 5) + line(40, 830, 164, 830, "#3a2a18", 5)
    b += ell(700, 862, 60, 22, "#d4c0a0") + circ(700, 840, 10, "#b8a080") + path("M690 846 Q700 830 712 846", "none", "#b8a080", 4)
    b += rect(1450, 800, 96, 14, "#6a4a2a", 4) + line(1464, 814, 1458, 888, "#4a3018", 8) + line(1530, 814, 1536, 888, "#4a3018", 8)
    b += path("M1436 790 Q1446 690 1500 692 Q1540 700 1546 790 Z", "#b89a6a") + path("M1460 720 Q1500 740 1530 720", "none", "#e6d2a8", 4)
    # the bench in front with the plucked geese
    b += rect(1180, 800, 300, 18, "#6a4a2a", 4) + rect(1196, 818, 16, 60, "#4a3018") + rect(1440, 818, 16, 60, "#4a3018")
    b += _goose(1230, 800) + _goose(1380, 800)
    b += glow(1260, 380, 300, "#ffd590", .12)
    return b


# ---------------------------------------------------------------- the yard at twilight on Christmas Day
def _barrack(x, base, w, h, door, win=3):
    """a low log barracks with a steep snowy roof, lit windows and a door standing open"""
    top = base - h
    apex = top - h * .62
    b = rect(x, top, w, h, "#2e231c")
    for yy in range(int(top) + 22, int(base) - 10, 22):
        b += line(x, yy, x + w, yy, "#1a130e", 3, op(.6))
    b += rect(x + w * .7, apex + 30, 20, 40, "#2a201a")
    b += path(f"M{x + w * .7 + 10:.0f} {apex + 28:.0f} C{x + w * .7 - 26:.0f} {apex - 6:.0f} {x + w * .7 + 34:.0f} {apex - 40:.0f} {x + w * .7 + 4:.0f} {apex - 96:.0f}", "none", "#c8cede", 16, op(.28))
    b += path(f"M{x - 24} {top + 6} L{x + w / 2} {apex} L{x + w + 24} {top + 6} Z", "#3a2c24")
    b += path(f"M{x - 22} {top - 2} L{x + w / 2} {apex + 6} L{x + w + 22} {top - 2} L{x + w + 22} {top - 18} L{x + w / 2} {apex - 8} L{x - 22} {top - 18} Z", "#e8eef6")
    span = (w - 60) / win
    for k in range(win):
        wx = x + 24 + k * span
        if abs(wx - door) < 40:
            continue
        b += glow(wx + 13, top + 46, 56, "#ffb040", .45) + rect(wx, top + 32, 26, 30, "#ffc860") + line(wx + 13, top + 32, wx + 13, top + 62, "#3a2a1a", 3)
    b += rect(door, base - 64, 34, 64, "#1a120e")
    b += path(f"M{door + 34} {base - 64} L{door + 44} {base - 66} L{door + 44} {base} L{door + 34} {base} Z", "#5a4030")
    b += _poly([(door + 34, base - 60), (door + 34, base), (door + 150, base + 58), (door + 140, base + 6)], "#ffd070", op(.5))
    b += glow(door + 20, base - 30, 110, "#ffb040", .35)
    return b


def twilight_yard():
    b = vgrad(0, 0, W, 560, "#0a1632", "#1f3368", "#4a4f82", "#d88a64")
    r = R(41)
    b += "".join(circ(r.uniform(0, W), r.uniform(0, 290), r.uniform(1, 2.2), "#f4efe0", op(f"{r.uniform(.45, 1):.2f}")) for _ in range(90))
    b += ell(800, 548, 900, 24, "#ffb070", op(.45))
    b += palisade(0, 1600, 560, h=120, col="#2a2420", seed=7)
    b += vgrad(0, 548, W, 352, "#9aa8c0", "#6a7896", "#4a5470")
    # the barracks in the middle distance
    b += _barrack(300, 600, 300, 120, 430)
    b += _barrack(720, 585, 260, 100, 800, win=2)
    b += _barrack(1080, 600, 270, 124, 1180)
    # the trampled yard: footprints zigzagging, the cap, the broken balalaika, the dark patch
    for i in range(10):
        b += ell(80 + i * 40, 880 - i * 6 + (14 if i % 2 else -14), 10, 6, "#5a6884", op(.5))
    b += ell(1320, 782, 70, 18, "#2a2a44", op(.6)) + ell(1322, 780, 40, 10, "#3a2a40", op(.5))
    b += path("M668 808 Q700 762 732 808 Z", "#5e4e3e") + ell(700, 808, 34, 8, "#e0d8c8")
    b += '<g transform="rotate(-14 1000 850)">' + ell(1000, 850, 36, 28, "#8a5a30") + ell(1000, 854, 14, 12, "#3a2414") + \
        rect(1030, 842, 90, 14, "#6a4226", 4) + rect(1114, 836, 22, 26, "#5a3a20", 4) + line(1030, 849, 1112, 849, "#e8e0c8", 2) + "</g>"
    b += line(1058, 852, 1080, 866, "#2a1a10", 3)
    # a palisade of stakes along the right
    b += palisade(1260, 1600, 500, h=240, col="#3a2c20", seed=3)
    return b


# ---------------------------------------------------------------- the barrack late at night after the feast
def _card(x, y, ang, col="#ece6d4"):
    return f'<g transform="rotate({ang} {x} {y})">' + rect(x - 13, y - 19, 26, 38, col, 3) + rect(x - 9, y - 14, 18, 6, "#9a2a2a") + rect(x - 9, y - 4, 18, 4, "#3a3a4a") + "</g>"


def _balalaika(x, y, ang):
    return f'<g transform="rotate({ang} {x} {y})">' + ell(x, y, 34, 30, "#c89a58") + ell(x, y + 4, 14, 12, "#3a2414") + \
        rect(x + 24, y - 8, 90, 14, "#6a4226", 4) + rect(x + 108, y - 14, 22, 26, "#5a3a20", 4) + line(x + 24, y - 1, x + 112, y - 1, "#e8e0c8", 2) + "</g>"


def night_after_feast():
    b = _hall("#3e342e", "#2e2622", "#342c28", "#2a2018", "#241e22")
    # frosted barred windows with the moon outside
    b += _lwindow(.10, .28, 560, 700, "#8fa8d4", "#22201e", frost=True) + _lwindow(.50, .66, 560, 700, "#8fa8d4", "#22201e", frost=True)
    # two tiers of plank-beds on each wall, heaped with coats and rumpled blankets
    top, face, legs = "#4a3a28", "#33281c", "#261c12"
    b += _shelf("L", .02, .98, 120, top, face, legs) + _shelf("L", .02, .98, 250, top, face, legs)
    b += _shelf("R", .02, .98, 120, top, face, legs) + _shelf("R", .02, .98, 250, top, face, legs)
    for t, cols in ((.18, ("#3a3648", "#4e4a5e")), (.50, ("#33303f", "#48445a")), (.82, ("#3c3a4a", "#55506a"))):
        b += _heap("L", t, 120, *cols)
        b += _heap("R", t, 120, cols[0], cols[1], rx=52, ry=17)
    for t, cols in ((.30, ("#2e2c3a", "#44405a")), (.70, ("#302e3c", "#46425a"))):
        b += _heap("L", t, 250, *cols, rx=48, ry=16)
        b += _heap("R", t, 250, *cols, rx=48, ry=16)
    # the stove at the far end
    b += stove(800, 620, .55)
    # the small table in the middle foreground with the remains of the feast
    b += rect(560, 700, 460, 18, "#6a4a2a", 4) + rect(580, 718, 16, 160, "#4a3420") + rect(1000, 718, 16, 160, "#4a3420")
    b += ell(640, 700, 22, 6, "#c8c0b0", op(.7)) + cup(640, 700, 1.0) + cup(880, 700, 1.0)
    b += path("M700 700 Q700 668 742 664 Q784 668 786 700 Z", "#8a5a2a") + path("M730 668 Q748 676 742 684", "none", "#e6c088", 6)
    b += '<g transform="rotate(-8 960 700)">' + rect(916, 684, 96, 32, "#1f3a24", 14) + rect(1004, 690, 40, 20, "#1f3a24", 6) + rect(930, 688, 26, 8, "#4a6a50", 4) + "</g>"
    b += _card(860, 694, 18) + _card(900, 690, -28) + _card(940, 700, 6)
    b += _card(600, 880, -40) + _card(1080, 880, 30)
    # the balalaika on the floor against the bench leg
    b += _balalaika(540, 840, -66)
    # the candle low in its iron holder
    b += ell(760, 700, 16, 6, "#2a2420") + path("M744 700 L748 680 L772 680 L776 700 Z", "#2a2420")
    # the dark room: the rest of the barrack is only blue-brown dark
    b += rect(0, 0, W, H, "#060a1c", 0, op(.42))
    # moonlight from the windows, the stove's faint glow
    b += _poly([_lw(.10, 560), _lw(.28, 560), (420, 900), (20, 900)], "#8ea8d8", op(.14))
    b += _poly([_lw(.50, 560), _lw(.66, 560), (700, 900), (360, 900)], "#8ea8d8", op(.12))
    b += glow(800, 560, 200, "#ff8a30", .22)
    # the long shadows and the candle
    b += _poly([(760, 700), (780, 700), (1040, 900), (900, 900)], "#000000", op(.18))
    b += tallow(760, 700, 1.0)
    b += glow(760, 640, 170, "#ffc060", .22)
    return b

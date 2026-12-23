#!/usr/bin/env python3
"""Notes from the House of the Dead, block 12 (II.3): the illustrations WITHOUT people.
Each function returns the SVG body string (1600x900); the caller wraps it with artlib.svg()."""
from dead_common import *
import artlib
import math


# ---------------------------------------------------------------- shared helpers (b12h_ prefix)
def b12h_poly(pts, col, e=""):
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"
    return path(d, col, None, 0, e)


def b12h_grad(x, y, w, h, stops, vertical=True):
    """linear gradient rect; stops = [(offset, colour, opacity), ...]"""
    i = artlib._id()
    st = "".join(f'<stop offset="{o:.2f}" stop-color="{c}" stop-opacity="{a:.2f}"/>' for o, c, a in stops)
    dirn = 'x1="0" y1="0" x2="0" y2="1"' if vertical else 'x1="0" y1="0" x2="1" y2="0"'
    return f'<defs><linearGradient id="{i}" {dirn}>{st}</linearGradient></defs>' + rect(x, y, w, h, f"url(#{i})")


def b12h_stars(seed, n, ymax, col="#e8ecff"):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, ymax), r.uniform(.8, 2.2), col, op(f"{r.uniform(.4, .95):.2f}")) for _ in range(n))


def b12h_fence(x0, x1, base, h, seed, col="#4a3a2c"):
    """pointed stakes standing on base; returns (svg, list of stake tips)"""
    r = R(seed)
    b, tips = "", []
    x = x0
    while x < x1:
        hh = h + r.uniform(-12, 12)
        tips.append((x + 13, base - hh - 22))
        b += path(f"M{x} {base} L{x} {base-hh:.0f} L{x+13} {base-hh-22:.0f} L{x+26} {base-hh:.0f} L{x+26} {base} Z", col)
        x += 27
    b += rect(x0, base - h * .7, x1 - x0, 8, "#3a2c20") + rect(x0, base - h * .25, x1 - x0, 8, "#3a2c20")
    return b, tips


def b12h_nearest(tips, x):
    return min(tips, key=lambda p: abs(p[0] - x))


def b12h_crow(x, y, s=1.0, flip=1):
    """a crow perched at (x, y) = the point it stands on; no legs drawn"""
    return g(ell(0, -9, 15, 8, "#1c1a20") + circ(11, -17, 6, "#1c1a20") + path("M16 -19 L26 -16 L16 -13 Z", "#2a2420")
             + path("M-12 -10 L-28 -4 L-12 -2 Z", "#1c1a20") + line(-3, -1, -5, 0, "#1c1a20", 3), x, y, s, flip)


# ---------------------------------------------------------------- scene 1: the empty punishment ground at dawn
def b12h_guardhouse(x, base):
    b = rect(x - 120, base - 150, 240, 150, "#ebe6da") + rect(x - 120, base - 150, 240, 9, "#d4cdbd")
    b += path(f"M{x-140} {base-146} L{x} {base-252} L{x+140} {base-146} Z", "#5a4e42")
    b += rect(x - 30, base - 104, 60, 104, "#6a5a48") + rect(x - 96, base - 110, 40, 36, "#3a3440") + rect(x + 56, base - 110, 40, 36, "#3a3440")
    b += rect(x - 120, base - 58, 240, 6, "#c4bcaa") + rect(x + 52, base - 286, 18, 64, "#7a6a5a")
    return b


def b12h_stick_lane(side, fs):
    """two receding rows of upright sticks in the snow; side -1 left, +1 right; fs ascending (far to near)"""
    b = ""
    for k, f in enumerate(fs):
        x = 800 + side * 860 * f
        base = 612 + 288 * f
        hh = 40 + 420 * f
        w = 3 + 9 * f
        col = "#4e3e2c" if k % 2 else "#5e4c36"
        b += rect(x - w / 2, base - hh, w, hh, col) + ell(x, base - hh, w * .8, 3, "#f4f8fc", op(.8))
    return b


def b12_scaffold_morning():
    b = vgrad(0, 0, W, 620, "#8c8ea8", "#d6c0c4", "#f2dcd0")
    # low sun behind thin cloud
    b += glow(1190, 300, 420, "#ffe8c8", .55) + circ(1190, 300, 44, "#fff3dc")
    b += "".join(ell(x, y, rx, ry, "#efe0dc", op(.55)) for x, y, rx, ry in
                 ((1190, 290, 300, 12), (1140, 318, 220, 8), (1280, 262, 180, 6), (420, 180, 260, 14), (900, 120, 200, 10), (240, 70, 180, 7)))
    b += b12h_guardhouse(1160, 560)
    b += snow_ground(y=600, seed=4)
    # the earth rampart with its snow cap, then the stakes on it
    b += rect(0, 540, W, 60, "#8a7a66") + rect(0, 536, W, 8, "#eef2f6", 0, op(.8))
    fence, tips = b12h_fence(0, W, 542, 150, 2)
    b += fence
    for tx in (300, 720, 1380):
        t = b12h_nearest(tips, tx)
        b += b12h_crow(t[0], t[1] + 2, 1.0 if tx != 720 else 1.2)
    # trodden snow between the lanes
    b += b12h_poly([(640, 612), (960, 612), (1500, 900), (100, 900)], "#c4ccd8", op(.6))
    fs = [.18 + .82 * (k / 11) ** 1.3 for k in range(12)]
    b += b12h_stick_lane(-1, fs) + b12h_stick_lane(1, fs)
    # the low plank scaffold platform and its two posts
    b += rect(640, 400, 12, 196, "#5a4430") + rect(948, 400, 12, 196, "#5a4430") + rect(636, 392, 328, 12, "#6a5038")
    b += rect(624, 580, 352, 14, "#7a5a3a") + rect(624, 594, 352, 18, "#4a3420")
    b += rect(740, 548, 120, 10, "#8a6a44") + rect(748, 558, 8, 22, "#4a3420") + rect(844, 558, 8, 22, "#4a3420")
    # thin birch rods leaning against the bench
    for i in range(7):
        x0 = 752 + i * 4
        b += line(x0, 580, x0 - 56 + i * 5, 428 + i * 6, "#d6ccb8", 4)
        b += rect(x0 - 56 + i * 5 - 2, 446 + i * 5, 4, 5, "#4a3e30")
    # scattered rods on the trodden snow
    r = R(21)
    for _ in range(9):
        x, y = r.uniform(380, 1480), r.uniform(700, 860)
        a = r.uniform(-.3, .3)
        b += line(x, y, x + 80 * math.cos(a), y + 80 * math.sin(a), "#8a7a62", 3)
    # the wooden bucket and the snare drum on its stool
    b += path("M1010 716 L1110 716 L1100 772 L1020 772 Z", "#8a6a40") + ell(1060, 716, 50, 9, "#b89a68") + ell(1060, 718, 40, 5, "#3a2a18")
    b += line(1012, 738, 1108, 738, "#4a3420", 5) + line(1016, 758, 1104, 758, "#4a3420", 5)
    b += rect(1190, 618, 150, 12, "#6a4a2a", 3) + rect(1200, 630, 10, 72, "#4a3420") + rect(1320, 630, 10, 72, "#4a3420")
    b += rect(1222, 548, 90, 70, "#a8703a") + ell(1222, 583, 14, 35, "#d8c49a") + ell(1312, 583, 14, 35, "#c8b088")
    b += line(1242, 552, 1242, 614, "#e8dcc0", 3, op(.7)) + line(1292, 552, 1292, 614, "#e8dcc0", 3, op(.7))
    b += "".join(line(1230 + i * 12, 556, 1236 + i * 12, 610, "#3a2a18", 2, op(.8)) for i in range(6))
    b += ell(1267, 618, 60, 5, "#00000040")
    # a faint smoke from the guardhouse chimney
    b += path("M1241 318 C1252 296 1232 276 1252 252 C1262 236 1248 220 1262 206", "none", "#d8d4dc", 10, op(.45))
    return b


# ---------------------------------------------------------------- scene 2: the cupping still life
def b12h_cup_glass(x, y):
    """a round glass cupping-glass standing on y"""
    return (path(f"M{x-20:.0f} {y-58:.0f} L{x+20:.0f} {y-58:.0f} L{x+16:.0f} {y:.0f} L{x-16:.0f} {y:.0f} Z", "#d4e8f0", None, 0, op(.85))
            + ell(x, y - 58, 20, 5, "#f2fafc") + ell(x, y, 16, 4, "#9ab8c8") + line(x - 10, y - 50, x - 8, y - 10, "#ffffff", 3, op(.6)))


def b12_cupping_still_life():
    b = vgrad(0, 0, W, 640, "#ece8dc", "#d2cbbb")
    b += rect(0, 630, W, 14, "#b8ae98")
    b += vgrad(0, 644, W, 256, "#9a7a52", "#5a4330")
    b += "".join(line(0, y, W, y + 4, "#3a2a1c", 2, op(.35)) for y in range(660, 900, 34))
    # the barred window and its slanting light on the floor
    b += window_barred(980, 110, 280, 190)
    b += b12h_poly([(990, 300), (1250, 300), (1420, 900), (1040, 900)], "#e8f2ff", op(.2))
    # the plank bed at left, grey-brown blanket, linen pillow
    b += rect(-40, 500, 600, 22, "#7a5a36", 4) + rect(-20, 522, 18, 150, "#5a3e22") + rect(500, 522, 18, 150, "#5a3e22")
    b += rect(-40, 462, 600, 40, "#7d7262", 10)
    b += "".join(line(-30 + i * 70, 466, -10 + i * 70, 500, "#6a6054", 3, op(.5)) for i in range(9))
    b += ell(70, 466, 78, 18, "#f2ece0") + ell(70, 460, 70, 12, "#fbf8f0")
    # the rough stool
    b += rect(712, 622, 16, 140, "#6a4a2a") + rect(1172, 622, 16, 140, "#6a4a2a") + rect(712, 700, 476, 8, "#6a4a2a")
    b += ell(950, 764, 300, 14, "#00000040")
    b += rect(700, 606, 500, 16, "#a67c4e", 4)
    b += rect(770, 594, 240, 12, "#f4f2ec", 2) + line(800, 595, 1000, 595, "#d8d2c4", 2)
    # the white enamel basin at the back
    b += path("M968 556 C972 600 1010 606 1060 606 C1110 606 1148 600 1152 556 Z", "#e6e8e4")
    b += ell(1060, 556, 92, 24, "#f2f2ee") + ell(1060, 556, 78, 18, "#c4d2dc")
    b += path("M968 556 A92 24 0 0 0 1152 556", "none", "#8fa8c0", 4)
    # the tin mug
    b += rect(1164, 556, 36, 50, "#b8bcc4", 3) + ell(1182, 556, 18, 5, "#dde0e6") + path("M1200 566 q14 4 0 22", "none", "#b8bcc4", 4)
    # the five cupping-glasses on the cloth
    for x in (790, 830, 870, 910, 950):
        b += b12h_cup_glass(x, 598)
    # the small lancet with its bone handle
    b += line(1010, 616, 1076, 612, "#d0d4dc", 5) + line(1012, 614, 1072, 611, "#ffffff", 1.5, op(.7))
    b += rect(1080, 608, 40, 12, "#efe4cc", 5)
    # the tallow candle stub in its saucer, with a warm halo
    b += tallow(740, 606, 1.1)
    # the clay jar with the leeches, on the floor in the light
    b += ell(1400, 822, 80, 10, "#00000040")
    b += path("M1340 820 C1338 760 1350 720 1400 716 C1450 720 1462 760 1460 820 Z", "#a86a40")
    b += ell(1400, 716, 60, 12, "#8a5028") + ell(1400, 712, 50, 8, "#4a2a18")
    b += line(1340, 770, 1460, 772, "#7a4a2a", 4, op(.7))
    b += ell(1384, 711, 14, 4, "#2e2218") + ell(1404, 708, 13, 4, "#3a2a1c") + ell(1420, 712, 9, 3.5, "#2e2218")
    # the cap on its nail
    b += ell(1400, 352, 60, 8, "#00000030")
    b += circ(1400, 296, 5, "#3a3430")
    b += path("M1362 330 C1362 296 1438 296 1438 330 Z", "#5a5650") + path("M1352 330 L1448 330 L1472 344 L1340 344 Z", "#4a4640")
    return b


# ---------------------------------------------------------------- scene 3: the rich man's house at the edge of town
def b12_house_edge_of_town():
    b = vgrad(0, 0, W, 640, "#141636", "#2a2f5e", "#4e5588")
    b += b12h_stars(11, 90, 380)
    # the large pale moon, its lower part hidden by a streak of cloud
    b += glow(1150, 170, 420, "#dfe8ff", .45) + circ(1150, 170, 84, "#f4f6ff")
    b += ell(1150, 236, 260, 24, "#2a305e", op(.9)) + ell(1110, 256, 380, 10, "#3a4070", op(.5))
    # far fields and the bell-tower with the last lane of tiny roofs
    b += hill(500, "#222a52", 3, 10)
    r = R(8)
    x = 30
    while x < 760:
        hh = r.uniform(26, 52)
        b += rect(x, 500 - hh, 46, hh + 30, "#1f2248") + path(f"M{x-6} {500-hh:.0f} L{x+23} {500-hh-22:.0f} L{x+52} {500-hh:.0f} Z", "#262a54")
        x += r.uniform(58, 70)
    b += rect(230, 250, 56, 250, "#181a38") + rect(238, 200, 40, 52, "#181a38") + path("M234 204 L258 130 L282 204 Z", "#181a38")
    b += line(258, 128, 258, 106, "#181a38", 4) + rect(248, 206, 20, 28, "#8aa0d0", 0, op(.5))
    # the house: two storeys of logs, pitched shingle roof
    b += rect(860, 420, 400, 14, "#3a3a5c") + rect(900, 430, 320, 170, "#3a3044")
    for y in range(434, 600, 14):
        b += line(900, y, 1220, y, "#2a2034", 3, op(.6))
    b += rect(896, 484, 328, 8, "#1e1826")
    b += path("M870 430 L1060 262 L1250 430 Z", "#2e2e4c")
    for i in range(1, 7):
        f = i / 7
        y = 430 - f * 168
        b += line(870 + f * 190, y, 1250 - f * 190, y, "#1e1e36", 2, op(.7))
    b += line(870, 430, 1060, 262, "#b8c8f0", 6, op(.55)) + line(1060, 262, 1250, 430, "#8ca0d0", 3, op(.35))
    b += rect(1190, 300, 28, 80, "#3a3050") + rect(1188, 296, 32, 6, "#8ca0d0", 0, op(.6))

    def b12h_win(x0, y0, w0, h0, lit=False):
        out = rect(x0 - 6, y0 - 6, w0 + 12, h0 + 12, "#2a2030") + rect(x0 - 18, y0, 12, h0, "#3a3a58") + rect(x0 + w0 + 6, y0, 12, h0, "#3a3a58")
        out += rect(x0, y0, w0, h0, "#ffc873" if lit else "#161a34")
        out += line(x0 + w0 / 2, y0, x0 + w0 / 2, y0 + h0, "#2a2030", 3) + line(x0, y0 + h0 / 2, x0 + w0, y0 + h0 / 2, "#2a2030", 3)
        return out + rect(x0 - 8, y0 + h0 + 4, w0 + 16, 6, "#7a86b0")

    b += glow(1125, 438, 130, "#ffb860", .45)
    b += b12h_win(940, 418, 50, 40) + b12h_win(1100, 418, 50, 40, lit=True)
    b += b12h_win(940, 528, 50, 48) + b12h_win(1100, 528, 50, 48)
    b += rect(1010, 520, 40, 80, "#2a2030")
    # the fence of tall boards with moonlit tops, and the closed gate in it
    r = R(5)
    x = 0
    while x < W:
        t = 486 + r.uniform(-4, 4)
        b += rect(x, t, 20, 640 - t, "#3a3048") + line(x, t, x + 20, t, "#a8b8e0", 3, op(.6))
        x += 22
    b += rect(556, 472, 148, 12, "#5a4a3a") + rect(566, 484, 62, 150, "#4a3a34") + rect(632, 484, 62, 150, "#4a3a34")
    b += line(566, 626, 626, 490, "#2a2028", 5) + line(698, 626, 638, 490, "#2a2028", 5) + line(566, 484, 566, 634, "#a8b8e0", 2, op(.35))
    b += line(630, 472, 630, 484, "#2a2028", 3) + rect(618, 500, 24, 34, "#2a2430") + path("M614 500 L630 486 L646 500 Z", "#3a3040") + rect(623, 506, 14, 22, "#3a3a4a")
    # the wattle gate-post in the foreground
    b += rect(444, 330, 48, 570, "#8a7050") + rect(440, 320, 56, 18, "#4a3a2c", 6)
    for y in range(340, 900, 16):
        b += line(444, y, 492, y + 12, "#5a4530", 3) + line(492, y, 444, y + 12, "#5a4530", 3)
    b += line(444, 340, 444, 900, "#c8d4f0", 3, op(.3))
    # the ladder leaning on the fence from outside
    b += line(748, 770, 872, 462, "#8a6a44", 9) + line(772, 770, 896, 462, "#8a6a44", 9)
    for i in range(1, 9):
        t = i / 9
        b += line(748 + 124 * t, 770 - 308 * t, 772 + 124 * t, 770 - 308 * t, "#6a4c2e", 4)
    # the dog kennel in the yard, and the yard in moonlight
    b += b12h_poly([(0, 630), (W, 630), (W, 900), (0, 900)], "#161a36")
    b += b12h_grad(0, 630, W, 270, [(0, "#3a4470", .85), (1, "#161a36", .0)])
    b += ell(900, 800, 600, 40, "#8a94c0", op(.18))
    b += rect(1220, 700, 120, 90, "#3a2c38") + path("M1206 702 L1280 630 L1354 702 Z", "#4a3a46") + line(1206, 702, 1280, 630, "#b8c8f0", 4, op(.5))
    b += rect(1262, 744, 36, 46, "#14101a") + path("M1262 744 A18 18 0 0 1 1298 744 Z", "#14101a")
    return b


# ---------------------------------------------------------------- scene 4: the convict ward at night, one lamp
def b12h_P(t, s, h):
    """room point: depth t (0 nearest .. 1 far end), s across (0 left wall .. 1 right wall), h = height in near pixels"""
    k = 1 - .8 * t
    return 700 * t + s * (1600 - 1400 * t), 900 - 400 * t - h * k


def b12h_bed(t0, t1, s0, s1, blanket, hump=True, cap=False):
    P = b12h_P
    tm = (t0 + t1) / 2
    k = 1 - .8 * tm
    fl = [P(t0, s0, 0), P(t1, s0, 0), P(t1, s1, 0), P(t0, s1, 0)]
    top = [P(t0, s0, 46), P(t1, s0, 46), P(t1, s1, 46), P(t0, s1, 46)]
    b = b12h_poly(fl, "#1e1816", op(.55))
    for i in range(4):
        b += line(fl[i][0], fl[i][1], top[i][0], top[i][1], "#2a2420", 4)
    b += b12h_poly(top, "#5a4a3e")
    mat = [P(t0, s0 + .03, 58), P(t1, s0 + .03, 58), P(t1, s1 - .03, 58), P(t0, s1 - .03, 58)]
    b += b12h_poly(mat, "#9a9284" if cap else blanket)
    if hump:
        a, c = P(tm, s0, 60), P(tm, s1, 60)
        rx = abs(c[0] - a[0]) * .36
        cx, cy = (a[0] + c[0]) / 2, (a[1] + c[1]) / 2
        b += ell(cx, cy + rx * .05, rx, rx * .2, "#5e5648") + ell(cx - rx * .15, cy - rx * .06, rx * .6, rx * .08, "#948a7a", op(.55))
    pl = [P(t0 + .01, s0 + .04, 56), P(t0 + .06, s0 + .04, 56), P(t0 + .06, s1 - .04, 56), P(t0 + .01, s1 - .04, 56)]
    b += b12h_poly(pl, "#e8e2d4")
    if cap:
        cx, cy = P(t0 + .035, (s0 + s1) / 2, 62)
        b += ell(cx, cy - 2, 16 * k, 9 * k, "#3e3a38") + line(cx - 14 * k, cy + 2, cx + 14 * k, cy + 2, "#2a2624", 3)
    return b


def b12h_stool_mug(t, s):
    P = b12h_P
    k = 1 - .8 * t
    x, y = P(t, s, 34)
    x0, y0 = P(t, s, 0)
    b = line(x - 9 * k, y, x0 - 9 * k, y0, "#4a3420", 4) + line(x + 9 * k, y, x0 + 9 * k, y0, "#4a3420", 4)
    b += ell(x, y, 14 * k, 5 * k, "#7a5a36")
    b += rect(x - 5 * k, y - 18 * k, 10 * k, 18 * k, "#b8bcc4") + ell(x, y - 18 * k, 5 * k, 2 * k, "#dde0e6")
    return b


def b12h_pail(x, y, k):
    return (rect(x - 22 * k, y - 64 * k, 44 * k, 64 * k, "#8a6a40") + ell(x, y - 64 * k, 22 * k, 6 * k, "#b89a68")
            + ell(x, y, 22 * k, 6 * k, "#5a4228") + line(x - 22 * k, y - 44 * k, x + 22 * k, y - 44 * k, "#4a3420", 3 * k + 1))


def b12_night_lamp_ward():
    P = b12h_P
    # the vaulted room: vault, walls, floor, far end
    b = b12h_poly([(0, 0), (W, 0), (900, 330), (700, 330)], "#4e4a44")
    b += b12h_poly([(0, 0), (700, 330), (700, 500), (0, 900)], "#8c8474")
    b += b12h_poly([(W, 0), (900, 330), (900, 500), (W, 900)], "#5e5a50")
    b += b12h_poly([(0, 900), (W, 900), (900, 500), (700, 500)], "#3e3024")
    b += rect(700, 330, 200, 170, "#d8d0bc") + rect(764, 404, 72, 96, "#3a2a1e")
    for t in (0.04, 0.2, 0.4, 0.6, 0.8):
        x0, y0 = P(t, 0, 900)
        x1, y1 = P(t, 1, 900)
        ax, ay = P(t, .5, 1080)
        b += path(f"M{x0:.0f} {y0:.0f} Q{ax:.0f} {ay:.0f} {x1:.0f} {y1:.0f}", "none", "#9a9080", 5, op(.5))
    for i in range(1, 8):
        s = i / 8
        x0, y0 = P(0, s, 0)
        x1, y1 = P(1, s, 0)
        b += line(x0, y0, x1, y1, "#2a1e16", 2, op(.4))
    # the window in the left wall, with its four bars of pale light on the floor
    for ta, tb in ((0.16, 0.22), (0.27, 0.33), (0.38, 0.44), (0.49, 0.55)):
        b += b12h_poly([P(ta, 0, 0), P(tb, 0, 0), P(tb, .2, 0), P(ta, .2, 0)], "#c8daf8", op(.28))
    b += b12h_poly([P(.14, 0, 760), P(.42, 0, 760), P(.42, 0, 560), P(.14, 0, 560)], "#6a7ea8")
    for t in (0.2, 0.28, 0.36):
        b += line(*P(t, 0, 760), *P(t, 0, 560), "#2a2a30", 6)
    b += line(*P(.14, 0, 660), *P(.42, 0, 660), "#2a2a30", 6)
    # the one dim night-lamp by the far door, with its warm halo and the gold on the floor
    b += glow(800, 420, 300, "#ffb050", .45) + ell(800, 505, 220, 26, "#ffb050", op(.14))
    b += rect(790, 380, 20, 8, "#3a3020") + line(800, 388, 800, 400, "#3a3020", 3) + circ(800, 410, 11, "#c8302a") + circ(800, 404, 4, "#ffe08a")
    b += glow(800, 410, 90, "#ffb050", .7)
    # the beds, far rows first
    beds = [
        (0.08, 0.24, 0.04, 0.20, "#7a7060", True, False),
        (0.34, 0.50, 0.04, 0.20, "#6f6a5e", True, False),
        (0.60, 0.76, 0.04, 0.20, "#857a66", True, False),
        (0.08, 0.24, 0.80, 0.96, "#7a7060", True, False),
        (0.34, 0.50, 0.80, 0.96, "#6f6a5e", False, True),
        (0.60, 0.76, 0.80, 0.96, "#857a66", True, False),
    ]
    for t0, t1, s0, s1, col, hump, cap in sorted(beds, key=lambda d: -d[0]):
        b += b12h_bed(t0, t1, s0, s1, col, hump, cap)
    # a stool with a mug in the aisle, the wooden pail by the near corner
    b += b12h_stool_mug(0.44, 0.3) + b12h_stool_mug(0.66, 0.66)
    b += b12h_pail(*P(.07, .1, 0), 1 - .8 * .07)
    # the dark, blue-black near end on both sides
    b += b12h_grad(0, 0, W, H, [(0, "#06081a", .7), (.3, "#06081a", 0), (.7, "#06081a", 0), (1, "#06081a", .75)], vertical=False)
    b += b12h_grad(0, 0, W, H, [(0, "#06081a", 0), (.55, "#06081a", 0), (1, "#06081a", .45)])
    return b

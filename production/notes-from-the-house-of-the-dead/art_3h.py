#!/usr/bin/env python3
"""Notes from the House of the Dead, plan 3: the pictures WITHOUT people (money_box, hiding_place, tray_on_floor, palisade_dusk).
Each function takes no arguments and returns the SVG body (1600x900); the caller wraps it with artlib.svg(). No text, no people.
Helpers added here are named b3_*."""
from dead_common import *
import math


def b3_mix(c1, c2, t):
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(p + (q - p) * t):02x}" for p, q in zip(a, b))


# ---------------------------------------------------------------- I.3 par. 3: the money box on the plank bed
def money_box():
    r = R(31)
    b = vgrad(0, 0, W, 660, "#120c08", "#24180f", "#3a2818")
    b += "".join(rect(x, 0, 10, 660, "#000000", 0, op(.22)) for x in range(20, W, 140))
    b += rect(0, 96, W, 14, "#0c0805", 0, op(.5))
    b += window_barred(1120, 130, 120, 92, night=True)
    b += glow(1180, 176, 150, "#3a4a8a", .3)
    # floor of boards
    b += vgrad(0, 660, W, 240, "#3a2a1c", "#140c08")
    b += "".join(line(x, 660, x + (x - 800) * .3, 900, "#0a0604", 3, op(.4)) for x in range(-300, W + 400, 130))
    # the dark plank bed
    b += ell(520, 642, 480, 16, "#000000", op(.35))
    b += rect(140, 478, 860, 24, "#7a5a34", 3) + rect(140, 502, 860, 10, "#2a1e14")
    b += "".join(line(x, 480, x, 502, "#4a3420", 2, op(.8)) for x in range(170, 1000, 62))
    b += rect(150, 502, 22, 158, "#4a3420") + rect(968, 502, 22, 158, "#4a3420")
    # grey-brown convict jacket rolled as a pillow, at the left
    b += rect(176, 430, 112, 52, "#6b645c", 26) + rect(186, 436, 92, 8, "#8e877e", 4, op(.5)) + rect(262, 448, 26, 22, "#8a7a5a", 3)
    # the battered box, lid raised at the back, opened
    b += path("M520 402 L536 300 L748 296 L752 402 Z", "#5a3820")
    b += line(520, 402, 536, 300, "#4a4a52", 6) + line(536, 300, 748, 296, "#4a4a52", 6) + line(752, 402, 748, 296, "#4a4a52", 6)
    b += line(548, 330, 730, 328, "#3a2414", 3, op(.6))
    b += ell(636, 402, 112, 13, "#1a0e08")
    # heaps of kopeks and silver, rising above the rim
    for _ in range(120):
        x = r.uniform(552, 728)
        top = 402 - 46 * max(0.0, 1 - ((x - 640) / 96) ** 2)
        y = r.uniform(top, 408)
        col = r.choice(["#e0e4ec", "#c8ccd6", "#f0f2f8"]) if r.random() < .3 else r.choice(["#b8733a", "#c98a4a", "#a0602e"])
        b += ell(x, y, 9, 4.2, col)
        if r.random() < .18:
            b += circ(x - 2, y - 1.5, 1.6, "#fff6d0", op(.95))
    # box front, iron bands, corner straps, lock
    b += rect(520, 402, 232, 82, "#6a4426", 6)
    b += "".join(line(520, y, 752, y + 3, "#4a2c18", 2, op(.6)) for y in (424, 446, 468))
    b += rect(520, 402, 232, 9, "#4a4a52", 2) + rect(520, 470, 232, 10, "#4a4a52", 2)
    b += rect(520, 402, 10, 80, "#4a4a52", 2) + rect(742, 402, 10, 80, "#4a4a52", 2)
    b += ell(600, 442, 9, 6, "#2a1a10")
    b += rect(628, 428, 32, 26, "#5a5a62", 3) + circ(644, 438, 6, "#2a2a30") + rect(642, 438, 4, 10, "#2a2a30")
    # warm gold of the candle over the bed and the box
    b += glow(700, 440, 380, "#ffc873", .4)
    # a wax lump with a tallow candle stub on the plank at the right
    b += ell(900, 482, 26, 9, "#e8dcb0") + tallow(900, 480, 1.25)
    # coins spilled onto the boards
    for _ in range(34):
        x = r.uniform(440, 830)
        y = r.uniform(484, 500)
        col = r.choice(["#e0e4ec", "#d0d4de"]) if r.random() < .3 else r.choice(["#b8733a", "#c98a4a"])
        b += ell(x, y, 9, 3.6, col)
        if r.random() < .25:
            b += circ(x - 2, y - 1, 1.5, "#fff6d0", op(.95))
    # small iron key on a leather thong
    b += path("M392 480 C360 462 330 480 296 470", "none", "#5a3a22", 4)
    b += circ(392, 490, 10, "none", 'stroke="#7a7670" stroke-width="4"')
    b += line(402, 490, 446, 490, "#7a7670", 5) + rect(430, 490, 5, 9, "#7a7670") + rect(440, 490, 5, 7, "#7a7670")
    # the leg-irons with the short chain, in the foreground on the floor
    b += ell(720, 826, 230, 24, "#000000", op(.4))
    b += ell(600, 782, 44, 30, "none", 'stroke="#3a3a40" stroke-width="14"') + ell(836, 792, 44, 30, "none", 'stroke="#3a3a40" stroke-width="14"')
    b += path("M644 784 Q718 832 792 792", "none", "#55555e", 8, 'stroke-dasharray="14 7"')
    b += ell(470, 822, 9, 4, "#b8733a")
    return b


# ---------------------------------------------------------------- I.3 par. 6: the hiding place by the ruined shed
def b3_log(x, y, w):
    return (rect(x, y, w, 34, "#5e4432", 17) + ell(x + w, y + 17, 8, 17, "#9a7a58") + ell(x + w, y + 17, 4, 9, "#c8a878")
            + line(x + 16, y + 9, x + w - 20, y + 10, "#7a5a40", 2, op(.6)) + rect(x + 12, y - 4, w - 28, 6, "#eef2fa", 3, op(.85)))


def hiding_place():
    b = vgrad(0, 0, W, 600, "#6f7ea8", "#a8aecb", "#dcd4e2")
    # the pale sun low over the river, behind thin cloud
    b += glow(1150, 404, 340, "#fff4d8", .6) + circ(1150, 404, 30, "#fff8ea")
    b += ell(1040, 428, 170, 9, "#f4f0f8", op(.55)) + ell(1270, 396, 150, 7, "#f4f0f8", op(.5)) + ell(1110, 446, 230, 6, "#f4f0f8", op(.45))
    # the far palisade of the fortress
    b += palisade(0, W, 560, h=120, col="#7d7090", seed=9)
    b += snow_ground(y=560, seed=4, shade=("#d6dded", "#b8c3dd"))
    # the ruined shed of grey planks, its roof with a warm gold edge
    b += ell(440, 650, 330, 26, "#7a6e9e", op(.32))
    # the snowshoe-like tracks from the fence gap to the stack, blue in the snow (under the logs)
    p0, p1 = (1262, 616), (866, 744)
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(dx, dy)
    ang = math.degrees(math.atan2(dy, dx))
    nx, ny = -dy / L, dx / L
    for i in range(22):
        t = (i + 0.5) / 22
        x, y = p0[0] + dx * t, p0[1] + dy * t
        off = 9 if i % 2 == 0 else -9
        xx, yy = x + nx * off, y + ny * off
        b += ell(xx, yy, 26, 6, "#7f8fba", op(.8) + f' transform="rotate({ang:.1f} {xx:.1f} {yy:.1f})"')
    b += rect(150, 470, 470, 180, "#6e6c76")
    b += "".join(rect(x, 470, 10, 180, "#4c4a54", 0, op(.6)) for x in range(150, 620, 46))
    b += "".join(line(150, y, 620, y, "#524f5a", 2, op(.6)) for y in (510, 552, 594, 630))
    b += rect(230, 512, 56, 40, "#2a2832") + rect(430, 530, 44, 28, "#1e1c24")
    b += path("M126 486 L360 430 L640 470 L636 494 L140 500 Z", "#8a8694")
    b += path("M380 436 L640 472 L636 494 L392 452 Z", "#f4d8a0", None, 0, op(.6))
    b += line(126, 486, 360, 430, "#eef2fa", 8) + line(360, 430, 640, 470, "#eef2fa", 8)
    # broken bricks on the snow at the foot of the stack
    rb = R(12)
    for x, y in ((632, 744), (668, 752), (700, 762), (646, 764)):
        b += rect(x, y, 32, 16, "#8a4a36", 2) + rect(x + 2, y - 3, 26, 4, "#eef2fa", 2, op(.8))
    # the stack of old logs, with the dark hollow between the lower logs
    b += ell(866, 726, 22, 18, "#1c1a24")
    b += b3_log(700, 706, 150) + b3_log(872, 706, 190)
    b += b3_log(730, 672, 170) + b3_log(916, 672, 150)
    b += b3_log(790, 638, 180)
    # the bundle of rags stuffed into the hollow
    b += path("M850 742 Q852 712 866 712 Q884 714 884 742 Z", "#8a8070") + line(858, 722, 876, 736, "#a09480", 2, op(.8))
    b += ell(960, 752, 260, 18, "#6e6494", op(.35))
    # the rickety fence, with a gap where the tracks come through
    for x in (1040, 1112, 1184, 1290, 1362, 1434, 1506, 1578):
        b += path(f"M{x} 600 L{x + 6} 500 L{x + 20} 504 L{x + 14} 600 Z", "#5a4636")
    b += line(1030, 530, 1200, 528, "#4a3a2c", 9) + line(1280, 530, 1600, 528, "#4a3a2c", 9)
    b += line(1030, 574, 1190, 574, "#4a3a2c", 9) + line(1290, 574, 1600, 574, "#4a3a2c", 9)
    b += line(1200, 528, 1226, 572, "#4a3a2c", 9)
    b += ell(1200, 606, 150, 14, "#f4f6fc", op(.7))
    # thin cloud streaks over the sky
    b += "".join(ell(cx, cy, rx, 6, "#f4f0f8", op(.22)) for cx, cy, rx in ((300, 120, 260), (980, 70, 340), (1380, 210, 220), (640, 250, 300)))
    # lilac shadow of the fence and the snow drift in front
    b += ell(1350, 660, 300, 16, "#7a6e9e", op(.25))
    b += ell(260, 860, 380, 40, "#f2f5fb", op(.5))
    b += glow(1150, 420, 300, "#ffe8c0", .12)
    return b


# ---------------------------------------------------------------- I.3 par. 25: the prison kitchen after the storm
def tray_on_floor():
    r = R(53)
    b = vgrad(0, 0, W, 610, "#c4b294", "#b09c7e", "#8e7a60")
    b += path("M0 0 L1600 0 L1600 116 Q800 6 0 116 Z", "#6e5c44")
    b += path("M120 116 Q800 6 1480 116", "none", "#5a4a36", 6, op(.6))
    b += "".join(ell(r.uniform(0, 1000), r.uniform(150, 560), r.uniform(30, 90), r.uniform(20, 50), "#8a7458", op(.12)) for _ in range(12))
    # the heavy door flung wide open: frame, the bright cold yard, a sliver of palisade, the leaf swung to the left
    b += rect(1040, 120, 520, 490, "#3a2c22")
    b += vgrad(1076, 136, 448, 304, "#dbe6f2", "#c6d4e4")
    b += rect(1076, 440, 448, 170, "#f4f8fc")
    b += palisade(1076, 1524, 440, h=120, col="#6a5a4a", seed=3)
    b += path("M1040 124 L930 150 L930 596 L1040 614 Z", "#4a3828")
    b += line(960, 160, 960, 600, "#3a2818", 3, op(.6)) + line(990, 166, 990, 596, "#3a2818", 3, op(.6))
    # the great whitewashed stove with a dim glow in the firebox
    b += stove(230, 610, 1.0)
    # boarded floor
    b += vgrad(0, 610, W, 290, "#8a6e4c", "#3e2e20")
    b += "".join(line(x, 610, x + (x - 800) * .25, 900, "#2e2218", 3, op(.35)) for x in range(-400, 2000, 120))
    # cold daylight from the door on the floor
    b += path("M1076 610 L1524 610 L1600 900 L820 900 Z", "#eef6ff", None, 0, op(.2))
    # the long rough table with its bench, kettle and tin cups
    b += rect(420, 500, 620, 22, "#8a6a44", 3) + "".join(line(430, 508 + k * 5, 1030, 508 + k * 5, "#6a4e30", 2, op(.6)) for k in range(3))
    b += rect(440, 522, 18, 88, "#5a4024") + rect(1000, 522, 18, 88, "#5a4024")
    b += rect(470, 556, 560, 14, "#6a4e30", 4) + rect(480, 570, 14, 40, "#4a3420") + rect(1000, 570, 14, 40, "#4a3420")
    b += path("M572 470 Q600 430 628 470", "none", "#4a4a52", 5)
    b += ell(600, 484, 34, 22, "#6a6a72") + ell(600, 464, 22, 5, "#8a8a92")
    b += path("M630 480 Q654 452 668 436", "none", "#6a6a72", 7)
    b += path("M740 470 L766 470 L762 500 L744 500 Z", "#b8c0c8") + ell(753, 470, 13, 4, "#dfe6ec")
    b += path("M800 470 L826 470 L822 500 L804 500 Z", "#b8c0c8") + ell(813, 470, 13, 4, "#dfe6ec")
    b += tallow(930, 500, 0.9)
    # the overturned bread-tray in the foreground: its boards up, handles at the ends
    b += ell(560, 846, 360, 26, "#1a120a", op(.5))
    b += rect(260, 712, 600, 116, "#9a7448", 18)
    b += "".join(line(290 + k * 48, 716, 290 + k * 48, 826, "#5a3e22", 3) for k in range(12))
    b += rect(270, 714, 580, 8, "#b48a58", 4, op(.5))
    b += rect(240, 748, 44, 26, "#6e4e2e", 8) + rect(836, 748, 44, 26, "#6e4e2e", 8)
    # cut pieces of black bread scattered over the boards
    for _ in range(18):
        x, y = r.uniform(120, 1250), r.uniform(770, 884)
        w = r.uniform(54, 76)
        a = r.uniform(-40, 40)
        b += rect(x, y, w, w * .5, "#2e2218", w * .22, f'transform="rotate({a:.0f} {x + w / 2:.0f} {y + w * .25:.0f})"')
        b += rect(x + 6, y + 4, w - 12, 5, "#5a4634", 3, op(.8))
    for _ in range(26):
        b += circ(r.uniform(120, 1250), r.uniform(770, 900), r.uniform(2, 4.5), "#2e2218")
    # dust in the cold light from the door
    b += "".join(circ(r.uniform(880, 1500), r.uniform(160, 760), r.uniform(1.2, 3), "#ffffff", op(f"{r.uniform(.3, .7):.2f}")) for _ in range(70))
    # warm tallow-yellow inside
    b += glow(560, 380, 480, "#ffc070", .3)
    return b


# ---------------------------------------------------------------- I.3 par. 28: dusk along the palisade before the lock-up
def b3_post(bx, by, hh, w, col):
    return (path(f"M{bx:.0f} {by:.0f} L{bx:.0f} {by - hh:.0f} L{bx + w / 2:.0f} {by - hh - w * .7:.0f} L{bx + w:.0f} {by - hh:.0f} L{bx + w:.0f} {by:.0f} Z", col)
            + line(bx + w * .55, by - hh, bx + w * .55, by, "#000000", max(1.0, w * .08), op(.28)))


def palisade_dusk():
    b = vgrad(0, 0, W, 480, "#262a4e", "#5a5680", "#7f9a88")
    b += circ(262, 112, 3.4, "#ffffff") + glow(262, 112, 74, "#ffffff", .5)
    b += snow_ground(y=470, seed=7, shade=("#b4c0da", "#8c9cc2"))
    # the sentry box beyond the far end of the wall, with its faint lantern
    b += rect(994, 400, 56, 92, "#34303c") + path("M986 402 L1022 370 L1058 402 Z", "#2a2630")
    b += rect(1010, 418, 24, 16, "#15131a") + line(1022, 440, 1022, 448, "#15131a", 2)
    b += rect(1016, 448, 12, 14, "#ffd890") + glow(1022, 458, 70, "#ffc060", .6)
    # the long low barrack at the right, lit windows, smoke from the chimney
    b += glow(1330, 470, 360, "#ffb060", .16)
    b += rect(1290, 310, 24, 40, "#2a2630")
    b += path("M1302 306 C1270 272 1332 246 1302 210 C1274 176 1330 150 1306 110", "none", "#b8b4c8", 14, op(.3))
    b += path("M1302 300 C1334 262 1280 236 1310 196", "none", "#b8b4c8", 18, op(.18))
    b += path("M1100 388 L1120 350 L1580 350 L1600 388 Z", "#2a2630")
    b += rect(1140, 342, 440, 8, "#dfe4f0", 3, op(.5))
    b += rect(1110, 388, 520, 112, "#3e3a46")
    b += "".join(line(1110, y, 1630, y, "#2e2a36", 2, op(.5)) for y in (420, 452, 484))
    for i in range(8):
        x = 1150 + i * 56
        b += glow(x + 13, 422, 46, "#ffb040", .4)
        b += rect(x, 404, 26, 36, "#ffc04a") + line(x + 13, 404, x + 13, 440, "#3a2a18", 2) + line(x, 422, x + 26, 422, "#3a2a18", 2)
    # the palisade: tall pointed stakes running diagonally, from the near left corner to the far end
    posts = []
    tt = 0.0
    while tt <= 1.0001:
        posts.append(min(tt, 1.0))
        tt += (9 + 25 * (1 - tt)) * .9 / 1000
    # the trodden path in the deep snow along the wall, in front of it
    up = [f"{-40 + 1000 * t:.0f} {800 - 273 * t + 16:.0f}" for t in posts]
    dn = [f"{-40 + 1000 * t:.0f} {800 - 273 * t + 14 + 50 * (1 - t):.0f}" for t in reversed(posts)]
    b += path("M" + " L".join(up) + " L" + " L".join(dn) + " Z", "#7a88b0", None, 0, op(.7))
    for t in reversed(posts):
        bx = -40 + 1000 * t
        by = 800 - 273 * t
        hh = 150 + 390 * (1 - t) ** 1.2
        w = 9 + 25 * (1 - t)
        b += b3_post(bx, by, hh, w, b3_mix("#2e2420", "#6c6478", t))
    for frac in (.3, .62):
        pts = [f"{-40 + 1000 * t + (9 + 25 * (1 - t)) / 2:.0f} {800 - 273 * t - (150 + 390 * (1 - t) ** 1.2) * frac:.0f}" for t in posts]
        b += path("M" + " L".join(pts), "none", "#3a2c24", 7)
    return b

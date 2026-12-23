#!/usr/bin/env python3
"""Cathedral Folk, block 3: the pictures without people (plan_3.json, "people": false). Each function returns the svg body (no svg() wrapper)."""
import math
from leskov_common import *


def regulation_book():
    r = R(304)
    b = vgrad(0, 0, W, 760, "#3a302c", "#1a1412")
    # stone courses of the cell wall
    for row, yy in enumerate(range(0, 760, 90)):
        off = 0 if row % 2 == 0 else 90
        for xx in range(off - 180, W, 180):
            b += rect(xx + 4, yy + 4, 172, 82, r.choice(["#4a4038", "#42392f", "#524840"]), 6, op(".45"))
    # barred window high up, dark blue winter night
    b += rect(1064, 54, 272, 272, "#0a0a1e", 6)
    b += vgrad(1088, 78, 224, 224, "#0b1034", "#2a3a78")
    for _ in range(22):
        b += circ(r.uniform(1094, 1306), r.uniform(84, 280), r.uniform(1.2, 2.6), "#f4efe0", op(f"{r.uniform(.5, 1):.2f}"))
    b += line(1150, 78, 1150, 302, "#1a1410", 9) + line(1220, 78, 1220, 302, "#1a1410", 9) + line(1088, 190, 1312, 190, "#1a1410", 9)
    b += rect(1060, 306, 280, 20, "#8a7a6a", 3) + rect(1070, 300, 260, 10, "#e8eef6", 4)
    # warm light of the candle, floor
    b += glow(1340, 560, 620, "#ffc873", .3)
    b += vgrad(0, 760, W, 140, "#4a4038", "#1e1816")
    # heavy dark bishop's staff leaning in the shadows
    b += path("M170 890 L220 220 Q222 170 190 160 Q150 150 132 186", "none", "#17110e", 20)
    b += rect(60, 860, 110, 14, "#17110e", 4)
    # plain wooden table
    b += ell(680, 760, 560, 26, "#000000", op(".35"))
    b += path("M120 640 L1220 640 L1260 690 L80 690 Z", "#7a5232") + rect(80, 690, 1180, 70, "#4a3018", 4)
    b += rect(120, 760, 30, 140, "#3a2412") + rect(1170, 760, 30, 140, "#3a2412")
    # open book: pages, gutter, script lines, red initial
    b += path("M400 640 Q480 600 556 628 L552 548 Q480 530 402 560 Z", "#eee2bc")
    b += path("M564 628 Q640 600 720 640 L718 560 Q640 532 568 548 Z", "#e6d6a8")
    b += line(560, 548, 560, 630, "#8a6a40", 4)
    for k in range(7):
        y = 578 + k * 8
        b += line(420, y, 540, y - 6, "#6a4a30", 2, op(".7"))
        b += line(580, y + 4, 700, y - 2, "#6a4a30", 2, op(".7"))
    b += rect(430, 568, 16, 16, "#a8302a", 3)
    # inkpot and quill
    b += rect(822, 610, 36, 30, "#4a4a58", 8) + ell(840, 610, 18, 5, "#2a2a34")
    b += line(842, 606, 920, 470, "#f4efe2", 4)
    b += path("M922 468 C950 440 972 452 966 480 C958 500 940 506 924 500 Z", "#f4efe2")
    # candle in brass holder on the right
    b += ell(1340, 652, 40, 10, "#b58a42") + rect(1326, 640, 28, 12, "#b58a42", 4)
    b += candle(1340, 650, 2.2)
    return b


def cathedral_royal_day():
    r = R(144)
    b = vgrad(0, 0, W, H, "#e8ecea", "#d8e0e0")
    b += path("M0 0 L1600 0 L1200 200 L400 200 Z", "#dfe6e4")
    b += path("M0 0 L400 200 L400 520 L0 900 Z", "#b6d2c8")
    b += path("M1600 0 L1200 200 L1200 520 L1600 900 Z", "#a4c6bc")
    b += path("M0 900 L1600 900 L1200 520 L400 520 Z", "#ebe6da")
    for x in (-400, 0, 400, 800, 1200, 1600, 2000):
        b += line(800, 520, x, 900, "#c8c2b4", 3, op(".7"))
    # painted pillars along both walls
    for z in (0.1, 0.35, 0.6, 0.8):
        for side in ("L", "R"):
            xb = 60 + 340 * z if side == "L" else 1540 - 340 * z
            yb = 900 - 380 * z
            hs = 760 * (1 - z) + 110
            ws = 120 * (1 - z) + 20
            top = yb - hs
            b += rect(xb - ws / 2, top, ws, hs, "#a9cfc6")
            b += rect(xb - ws / 2 + ws * .15, top, ws * .12, hs, "#d6ebe4", 0, op(".7"))
            b += rect(xb - ws * .6, top, ws * 1.2, ws * .25, "#c8e2da", 2)
            b += rect(xb - ws * .6, yb - ws * .2, ws * 1.2, ws * .2, "#8fb8ae", 2)
    # tall windows on the right wall, their light falling across the floor
    def wy(z, f):
        return 200 * z + f * (900 - 580 * z)
    def wx(z):
        return 1600 - 400 * z
    for z0, z1 in ((0.16, 0.24), (0.45, 0.53)):
        x0, x1 = wx(z0), wx(z1)
        yt0, yt1 = wy(z0, .08), wy(z1, .08)
        yb0, yb1 = wy(z0, .62), wy(z1, .62)
        b += path(f"M{x0:.0f} {yb0:.0f} L{x1:.0f} {yb1:.0f} L{x1-300:.0f} 900 L{x0-420:.0f} 900 Z", "#fff3c0", e=op(".22"))
        b += path(f"M{x0:.0f} {yt0:.0f} L{x1:.0f} {yt1:.0f} L{x1:.0f} {yb1:.0f} L{x0:.0f} {yb0:.0f} Z", "#f2f8f4")
        b += path(f"M{(x0+x1)/2:.0f} {(yt0+yt1)/2:.0f} L{(x0+x1)/2:.0f} {(yb0+yb1)/2:.0f}", "none", "#a4b8b0", 5)
    # back wall with the gold iconostasis
    b += rect(400, 190, 800, 330, "#c9a040")
    b += rect(400, 190, 800, 36, "#e0b44a", 4) + rect(400, 470, 800, 50, "#b08a30")
    cols = ["#8a2e34", "#2e4a7a", "#d8b058", "#3a6a4a", "#6a3a7a", "#a04a2a", "#2e5a6a"]
    for i, x in enumerate(range(420, 1200, 100)):
        b += rect(x + 8, 252, 84, 150, cols[i % len(cols)], 4) + rect(x + 14, 258, 72, 138, "none", 2, 'stroke="#f0d070" stroke-width="3"')
    b += rect(730, 300, 140, 220, "#d9ad48", 6) + circ(800, 370, 22, "#f4e09a")
    for x in range(430, 1200, 64):
        b += circ(x, 176, 6, "#ffd46a")
    b += glow(800, 230, 420, "#ffd27a", .3)
    # chandeliers
    for cx in (600, 1000):
        b += line(cx, 0, cx, 112, "#8a7a4a", 4)
        b += ell(cx, 128, 52, 12, "#c9a040")
        for dx in (-40, -20, 0, 20, 40):
            b += circ(cx + dx, 116, 5, "#ffe39a")
    # dark red runner down the nave
    b += path("M700 900 L900 900 L830 520 L770 520 Z", "#7a1e28")
    b += line(730, 900, 800, 520, "#d9ad48", 3, op(".7")) + line(870, 900, 800, 520, "#d9ad48", 3, op(".7"))
    # bishop's seat on the left with canopy
    b += rect(190, 640, 16, 60, "#8a6a2a") + rect(330, 640, 16, 60, "#8a6a2a")
    b += rect(180, 600, 180, 44, "#7a2630", 6) + rect(200, 430, 140, 180, "#7a2630", 10) + rect(204, 434, 132, 12, "#d9ad48", 4)
    b += path("M160 440 Q270 340 380 440 Z", "#5a1e2a") + line(170, 444, 370, 444, "#d9ad48", 6) + circ(270, 410, 10, "#d9ad48")
    # brass candelabrum in front
    b += rect(552, 600, 16, 180, "#c9a040") + ell(560, 782, 50, 12, "#b08a30")
    b += line(560, 640, 510, 610, "#c9a040", 6) + line(560, 640, 610, 610, "#c9a040", 6)
    b += rect(500, 570, 12, 40, "#f4efe2") + rect(608, 570, 12, 40, "#f4efe2")
    b += circ(506, 564, 6, "#ffd46a") + circ(614, 564, 6, "#ffd46a") + circ(560, 596, 6, "#ffd46a")
    return b


def organ_and_siskin():
    r = R(165)
    b = rect(0, 0, W, 700, "#ece4d4")
    for x in range(0, W, 96):
        b += rect(x, 0, 4, 700, "#d8cdb8", 0, op(".6"))
    b += rect(0, 0, W, 36, "#7a5a3e")
    b += vgrad(0, 700, W, 200, "#9a7452", "#5a402c")
    for y in range(730, H, 42):
        b += line(0, y, W, y + 6, "#3a2a1e", 3, op(".35"))
    # grey autumn window with rain
    b += window(900, 90, 440, 430, ("#8e9cac", "#c8d0da"), rain=True, seed=21, curtain=None, garden=False)
    # icon corner with a red lamp
    b += rect(60, 70, 300, 260, "#5a3a26", 6) + rect(90, 100, 240, 200, "#6a4a30")
    b += rect(120, 130, 80, 120, "#7a3a2e", 4) + circ(160, 170, 28, "#d9b44a") + rect(214, 130, 80, 120, "#2e4a6a", 4) + circ(254, 170, 28, "#d9b44a")
    b += line(210, 330, 210, 400, "#8a6a30", 3) + glow(210, 428, 150, "#ff6a3a", .5) + circ(210, 428, 14, "#d83a2a")
    # the rag rug
    b += ell(760, 830, 380, 60, "#a8584a") + ell(760, 830, 300, 44, "#c8a050", op(".7")) + ell(760, 830, 220, 30, "#7a3a36", op(".6"))
    # the table with the barrel organ, draughts board, cage, cup and book
    b += table(1010, 600, 520, 180, "#c8b89a")
    b += rect(760, 540, 120, 60, "#8a5a34", 4)
    for i in range(4):
        for j in range(2):
            b += ell(778 + i * 28, 556 + j * 26, 9, 5, "#f4efe2" if (i + j) % 2 == 0 else "#2a1e18")
    b += rect(890, 470, 130, 120, "#7a4a2a", 10) + rect(886, 458, 138, 16, "#5a3418", 4)
    for k in range(5):
        b += rect(900 + k * 24, 410, 10, 50, "#d9a850", 3)
    b += circ(1000, 530, 16, "#d9a850") + line(1000, 530, 1030, 500, "#d9a850", 6)
    b += rect(1040, 560, 60, 40, "#8a3a2e", 4) + rect(1044, 564, 52, 4, "#f4efe2")
    b += cup(1130, 600, 1.0)
    # bird cage on the table
    b += path("M1175 600 L1175 500 Q1215 440 1255 500 L1255 600 Z", "#b8903a")
    for x in range(1182, 1256, 12):
        b += line(x, 500, x, 600, "#7a5a2a", 3)
    b += line(1190, 540, 1240, 540, "#8a6a30", 4)
    # siskin
    b += ell(1215, 520, 14, 10, "#c8d040") + circ(1228, 512, 8, "#c8d040") + path("M1204 520 L1190 512 L1200 526 Z", "#a8b030")
    b += path("M1234 510 L1242 512 L1234 516 Z", "#e0a030") + circ(1231, 509, 2, INK)
    # shelf on the right wall
    b += rect(1380, 380, 190, 12, "#5a4a3a", 3)
    for k, x in enumerate(range(1396, 1560, 40)):
        b += rect(x, 336, 26, 44, ["#8a7a5a", "#6a7a8a", "#9a6a4a", "#7a8a5a"][k % 4], 3)
    return b


def marfa_grave():
    r = R(181)
    b = vgrad(0, 0, W, 600, "#1c2a5e", "#4a4e8e", "#b48ab8", "#f0b4b8")
    for _ in range(60):
        b += circ(r.uniform(0, W), r.uniform(0, 300), r.uniform(1, 2.4), "#f4efe0", op(f"{r.uniform(.4, 1):.2f}"))
    b += hill(570, "#d6dcea", 7, 16) + vgrad(0, 560, W, 340, "#eef2f8", "#b8c2d6")
    # small church, green dome, one lit window
    b += rect(940, 430, 200, 170, "#eeeae4") + rect(1010, 300, 60, 130, "#eeeae4")
    b += path("M1002 300 L1040 210 L1078 300 Z", "#3a7a5a") + line(1040, 210, 1040, 182, GOLD, 5) + line(1028, 192, 1052, 192, GOLD, 5)
    b += rect(960, 470, 30, 44, "#7a8098") + rect(1090, 470, 30, 44, "#ffd27a") + glow(1105, 492, 120, "#ffd27a", .35)
    b += rect(1028, 540, 24, 60, "#3a2a20", 12)
    # birches
    def birch(x, base, h, seed):
        q = R(seed)
        out = line(x, base, x + q.uniform(-8, 8), base - h, "#e8e4dc", 14)
        for k in range(7):
            yy = base - h * (0.35 + 0.08 * k)
            side = 1 if k % 2 else -1
            out += line(x, yy, x + side * q.uniform(40, 90), yy - q.uniform(40, 90), "#e8e4dc", 6)
            out += circ(x + side * q.uniform(40, 90), yy - q.uniform(40, 90), 4, "#ffffff", op(".8"))
        for _ in range(4):
            out += rect(x - 6, base - h * q.uniform(.1, .9), 12, 6, "#3a3a44", 2)
        return out
    b += birch(90, 640, 360, 3) + birch(1500, 650, 400, 5) + birch(1370, 620, 300, 9)
    # old graves with leaning crosses
    for gx, gy, ang in ((230, 640, -10), (420, 615, 8), (860, 612, -6), (1240, 640, 10)):
        b += rect(gx - 30, gy - 14, 60, 18, "#c8ccd8", 4)
        b += f'<g transform="rotate({ang} {gx} {gy})">' + rect(gx - 4, gy - 60, 8, 46, "#4a3a30") + rect(gx - 14, gy - 50, 28, 7, "#4a3a30") + "</g>"
    # fresh long mound, dusted with snow
    b += path("M300 820 Q700 660 1100 820 Z", "#7a6a66")
    b += path("M360 800 Q700 690 1040 800 Q700 730 360 800 Z", "#f4f8ff", e=op(".85"))
    # tall dark wooden cross with a hanging lamp
    b += rect(688, 430, 22, 330, "#3a2a20") + rect(640, 500, 118, 18, "#3a2a20", 4)
    b += line(700, 518, 700, 560, "#3a2a20", 3)
    b += path("M684 560 L700 544 L718 560 Z", "#3a2a20") + rect(688, 560, 26, 34, "#3a2a20", 3) + rect(694, 566, 14, 22, "#ffd27a")
    b += glow(700, 578, 170, "#ffc873", .45)
    # fir wreaths on the mound
    for wx_, wy_ in ((560, 800), (860, 808)):
        b += circ(wx_, wy_, 46, "none", 'stroke="#2e4a3a" stroke-width="14"')
        for k in range(8):
            a = k * math.pi / 4
            b += ell(wx_ + 46 * math.cos(a), wy_ + 46 * math.sin(a), 14, 7, "#3e5e48")
    # snowy ground in the foreground
    for _ in range(12):
        b += path(f"M{r.uniform(0, W):.0f} {r.uniform(860, H):.0f} q60 -12 130 0", "none", "#ffffff", 4, op(".6"))
    return b


def temperance_desk():
    r = R(198)
    b = rect(0, 0, W, 760, "#4a3424")
    for x in range(0, W, 96):
        b += rect(x, 0, 6, 760, "#3a2818", 0, op(".5"))
    b += vgrad(0, 760, W, 140, "#3a2a1e", "#1e140e")
    # dark blue night window with a snow sill
    b += window(1040, 100, 380, 380, ("#0b1a3a", "#24406a"), rain=False, seed=3, curtain=None, garden=False)
    for _ in range(14):
        b += circ(r.uniform(1060, 1400), r.uniform(120, 300), r.uniform(1.2, 2.4), "#f4efe0", op(f"{r.uniform(.5, 1):.2f}"))
    b += rect(1020, 470, 420, 22, "#e8eef6", 6)
    for _ in range(8):
        b += ell(r.uniform(1040, 1420), 474, 8, 3, "#ffffff")
    # faded icon and shelves of old books
    b += rect(120, 110, 180, 220, GOLD, 4) + rect(136, 126, 148, 188, "#6a3a2a") + circ(210, 200, 40, "#d8b080") + circ(210, 200, 54, "none", 'stroke="#d9b44a" stroke-width="6"')
    for shelf_y in (420, 520):
        b += rect(60, shelf_y, 320, 14, "#5a3a24", 3)
        for k, x in enumerate(range(72, 370, 30)):
            b += rect(x, shelf_y - 70 - (k % 3) * 8, 22, 70 + (k % 3) * 8, ["#7a2a2a", "#2a4a6a", "#6a6a3a", "#4a3a6a"][(k + shelf_y) % 4], 2)
    # the priest's desk with the green-shaded lamp
    b += glow(360, 560, 280, "#ffc873", .5)
    b += rect(200, 600, 1000, 26, "#6a4a30", 4) + rect(200, 626, 1000, 134, "#4a3018", 4)
    b += rect(230, 760, 26, 140, "#3a2412") + rect(1144, 760, 26, 140, "#3a2412")
    b += rect(348, 540, 24, 60, "#b08a4a", 4) + ell(360, 602, 40, 10, "#8a6a30")
    b += path("M298 540 L422 540 L384 470 L336 470 Z", "#2e6a4a")
    # stack of papers with handwriting and a bold heading
    b += rect(520, 556, 220, 42, "#f4efe2", 2) + rect(532, 548, 200, 40, "#ece4d0", 2)
    b += rect(548, 560, 150, 9, "#2a2a3a", 1)
    for k in range(4):
        b += line(540, 580 + k * 8, 700, 580 + k * 8, "#4a4a5a", 2, op(".7"))
    # folded newspaper
    b += path("M760 580 L960 572 L970 600 L770 610 Z", "#e8e2d2")
    b += line(760, 580, 960, 572, "#8a8a7a", 2) + line(770, 596, 966, 588, "#8a8a7a", 2)
    b += line(780, 592, 940, 586, "#6a6a5a", 2, op(".6"))
    # round silver spectacles lying on the papers
    b += ell(640, 566, 16, 13, "none", 'stroke="#c8c8d0" stroke-width="3"') + ell(672, 566, 16, 13, "none", 'stroke="#c8c8d0" stroke-width="3"')
    b += line(656, 564, 656, 566, "#c8c8d0", 3)
    # pewter inkwell with a quill
    b += rect(996, 572, 40, 28, "#8a8a96", 6) + ell(1016, 572, 20, 6, "#a8a8b4")
    b += line(1016, 572, 1100, 440, "#f4efe2", 4) + path("M1100 440 C1120 420 1126 446 1112 458 C1108 452 1104 446 1100 440 Z", "#f4efe2")
    # small wooden cross and a thin beeswax candle
    b += rect(1200, 546, 8, 54, "#6a4a30") + rect(1188, 566, 32, 8, "#6a4a30")
    b += candle(1290, 600, 1.2)
    return b

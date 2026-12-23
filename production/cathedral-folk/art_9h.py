#!/usr/bin/env python3
"""Cathedral Folk, block 9: the no-people pictures (flat colour, 1600x900). Each function returns the SVG body string."""
from leskov_common import *


def b9h_stars(seed, n, y0, y1, o=1.0):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(y0, y1), r.uniform(1.0, 2.6), "#f4efe0", op(f"{r.uniform(.35, 1) * o:.2f}")) for _ in range(n))


def b9h_cottage(x, base, w, h, wall_, roof_, lit=-1, shutter="#262c48", glowo=.5):
    """A low wooden house, front to the viewer. x = centre, base = ground line. lit = index of the one lit window (or -1)."""
    x0 = x - w / 2
    top = base - h
    b = rect(x0, top, w, h, wall_)
    b += line(x0, top + h * .33, x0 + w, top + h * .33, "#000000", 2, op(".12"))
    b += line(x0, top + h * .66, x0 + w, top + h * .66, "#000000", 2, op(".12"))
    b += path(f"M{x0 - w * .08:.0f} {top + 6:.0f} L{x:.0f} {top - h * .62:.0f} L{x0 + w * 1.08:.0f} {top + 6:.0f} Z", roof_)
    b += path(f"M{x0 - w * .08:.0f} {top + 6:.0f} L{x0 + w * 1.08:.0f} {top + 6:.0f} L{x0 + w * 1.08:.0f} {top + 16:.0f} L{x0 - w * .08:.0f} {top + 16:.0f} Z", "#000000", None, 0, op(".25"))
    for i, fx in enumerate((.16, .46, .76)):
        wx = x0 + w * fx - w * .08
        wy = top + h * .32
        if i == lit:
            b += glow(wx + w * .08, wy + h * .14, h * 1.1, "#ffc873", glowo)
            b += rect(wx, wy, w * .16, h * .28, "#ffc873")
            b += line(wx + w * .08, wy, wx + w * .08, wy + h * .28, "#5a3a20", 2)
        else:
            b += rect(wx - w * .03, wy - 2, w * .22, h * .32, shutter, 0)
            b += rect(wx, wy, w * .16, h * .28, "#15192c")
    b += rect(x - w * .07, base - h * .36, w * .14, h * .36, "#222a42")
    return b


def b9h_poplar(x, base, h, leaf="#3e6a40"):
    return (path(f"M{x - 4:.0f} {base:.0f} L{x - 3:.0f} {base - h * .2:.0f} L{x + 3:.0f} {base - h * .2:.0f} L{x + 4:.0f} {base:.0f} Z", "#4a3a2a")
            + ell(x, base - h * .55, h * .13, h * .46, leaf) + ell(x + h * .03, base - h * .6, h * .07, h * .3, "#5a8a5a", op(".6")))


def b9h_bush(x, y, r, col, blossom=None, seed=1):
    rr = R(seed)
    b = "".join(circ(x + rr.uniform(-r, r) * .8, y + rr.uniform(-r, r) * .4, r * rr.uniform(.45, .7), col) for _ in range(7))
    if blossom:
        b += "".join(circ(x + rr.uniform(-r, r) * .8, y + rr.uniform(-r, r) * .5, 3.5, blossom, op(".9")) for _ in range(14))
    return b


# ---------------------------------------------------------------- 904: the night street
def night_street():
    b = vgrad(0, 0, W, 480, "#0a1030", "#1c2a58", "#3a4c7a")
    b += b9h_stars(31, 90, 0, 380)
    b += clouds(12, 3, 90, 230, "#7a88b8", .22)
    b += moon(1200, 140, 60, 1)
    # the distant cathedral at the end of the street
    b += rect(738, 420, 124, 60, "#3a4870") + rect(782, 330, 36, 150, "#3a4870")
    b += path("M778 332 C766 306 796 280 800 262 C804 280 834 306 822 332 Z", "#3a4870")
    b += line(800, 262, 800, 240, "#3a4870", 3) + line(792, 250, 808, 250, "#3a4870", 3) + circ(800, 268, 6, "#b8a050", op(".35"))
    # ground and the pale road
    b += vgrad(0, 470, W, 430, "#5a6a8a", "#8e9ab8")
    b += path("M800 470 L842 470 L1180 900 L-120 900 Z", "#a8b4cc")
    b += ell(900, 560, 70, 12, "#e4eaf6", op(".35")) + ell(640, 680, 120, 18, "#e4eaf6", op(".3")) + ell(1020, 800, 150, 24, "#e4eaf6", op(".28"))
    b += line(800, 470, -120, 900, "#7a88a8", 6, op(".6")) + line(842, 470, 1180, 900, "#7a88a8", 6, op(".6"))
    # far houses near the horizon
    b += b9h_cottage(690, 480, 60, 36, "#4c5a80", "#34405e", shutter="#303a58")
    b += b9h_cottage(930, 478, 70, 40, "#4c5a80", "#34405e", shutter="#303a58")
    # long soft house shadows across the road
    b += path("M380 650 L700 612 L700 640 L380 700 Z", "#2a3458", None, 0, op(".3"))
    b += path("M1180 660 L860 640 L860 662 L1180 690 Z", "#2a3458", None, 0, op(".28"))
    # near houses: the post-master's house is the lit one (left)
    b += b9h_cottage(380, 650, 240, 180, "#56607e", "#343c5a", lit=1, glowo=.55)
    b += b9h_cottage(70, 790, 300, 240, "#5a6688", "#343c5a")
    b += b9h_cottage(1190, 660, 280, 200, "#5a6688", "#343c5a")
    # picket fences along the front of the houses
    b += fence(230, 500, 700, "#4e5674") + fence(1060, 1440, 716, "#4e5674")
    # lantern on a post in the right foreground
    b += line(1500, 900, 1500, 600, "#2a2222", 9)
    b += glow(1500, 640, 170, "#ffc873", .55)
    b += path("M1476 612 L1524 612 L1512 596 L1488 596 Z", "#2a2222") + rect(1482, 616, 36, 46, "#ffd27a", 5) + line(1500, 616, 1500, 662, "#8a6a30", 2)
    b += rect(1484, 660, 32, 6, "#2a2222")
    # a few thin lights on the grass verge
    b += vgrad(0, 860, W, 40, "#3a4a6a", "#2a3450", "#1c2440")
    return b


# ---------------------------------------------------------------- 908: the archpriest's house before dawn
def night_house():
    b = vgrad(0, 0, W, 500, "#0e1234", "#1e2656", "#34456a", "#5a7478")
    b += b9h_stars(44, 70, 0, 330, .8)
    b += rect(0, 486, W, 22, "#8fa890", 0, op(".45"))
    # the roofs of the town and the cupola on the right
    b += rect(1080, 430, 200, 90, "#2e3a4a") + path("M1080 430 L1120 396 L1160 430 Z", "#2e3a4a")
    b += rect(1200, 440, 140, 80, "#2a3444") + path("M1200 440 L1240 410 L1280 440 Z", "#2a3444")
    b += rect(1400, 330, 44, 120, "#2e3a4a") + path("M1392 330 C1390 290 1400 270 1422 250 C1444 270 1454 290 1452 330 Z", "#2e3e56")
    b += line(1422, 250, 1422, 226, "#2e3e56", 4) + line(1412, 236, 1432, 236, "#2e3e56", 4)
    # the garden
    b += vgrad(0, 480, W, 420, "#2a4a3a", "#16281e")
    b += b9h_bush(330, 560, 80, "#3a4a34", "#8a70b0", 3) + b9h_bush(1480, 540, 70, "#34503a", "#7a60a0", 5)
    b += b9h_bush(210, 600, 56, "#2e4e34", "#f0e8f0", 8)
    # the house: a one-storey wooden house with a green roof
    b += rect(500, 500, 540, 170, "#4a3c30")
    b += "".join(line(500, 500 + i * 22, 1040, 500 + i * 22, "#000000", 2, op(".18")) for i in range(1, 8))
    b += path("M468 506 L770 380 L1072 506 Z", "#3e6a4e") + rect(458, 496, 624, 14, "#2e5a40")
    b += rect(620, 540, 110, 100, "#ffc873") + glow(675, 590, 320, "#ffb860", .42)
    b += line(675, 540, 675, 640, "#4a3420", 5) + line(620, 590, 730, 590, "#4a3420", 5)
    b += rect(820, 540, 90, 100, "#15182a") + rect(540, 540, 60, 100, "#15182a") + rect(940, 540, 60, 100, "#15182a")
    # the porch and the door
    b += path("M730 602 L820 572 L910 602 Z", "#3e5a48") + rect(744, 602, 12, 140, "#3a2c20") + rect(896, 602, 12, 140, "#3a2c20")
    b += rect(790, 600, 50, 110, "#2a1e16")
    # the gravel path, wet with dew, from the gate to the porch
    b += path("M700 900 L930 900 L842 672 L790 672 Z", "#7a7a74")
    b += "".join(line(760 + i * 14, 880 - i * 26, 800 + i * 3, 880 - i * 26, "#b8b8b0", 2, op(".35")) for i in range(7))
    # a bench by the wall
    b += rect(1040, 628, 170, 12, "#3a2c20") + rect(1050, 640, 10, 40, "#3a2c20") + rect(1190, 640, 10, 40, "#3a2c20")
    # dew sheen on the grass
    b += ell(400, 820, 180, 14, "#c8e0d0", op(".08")) + ell(1250, 790, 200, 12, "#c8e0d0", op(".08"))
    # foreground picket fence with a gate gap
    b += fence(0, 650, 850, "#8a8a80") + fence(950, 1600, 850, "#8a8a80")
    b += b9h_bush(60, 880, 120, "#2e4a34", "#8a70b0", 11)
    return b


# ---------------------------------------------------------------- 915: the cathedral square in the morning
def cathedral_morning():
    b = vgrad(0, 0, W, 560, "#8cc2e6", "#c8e4f0", "#f2ecd8")
    b += glow(120, 250, 420, "#fff2c0", .85) + circ(120, 250, 46, "#fff6d6")
    b += clouds(21, 4, 60, 210, "#fff8ec", .7)
    # the trees behind the roofs
    b += tree(40, 560, 380, leaf=("#6a9a4a", "#7aaa54", "#5a8a40"), seed=3) + b9h_poplar(330, 560, 390) + b9h_poplar(1520, 560, 370)
    b += tree(1140, 560, 300, leaf=("#6a9a4a", "#7aaa54", "#5a8a40"), seed=5)
    # the cathedral: whitewashed, a green roof, a gilded dome
    b += rect(560, 330, 480, 290, "#f4efe2") + rect(550, 322, 500, 12, "#d8d0bc")
    b += path("M540 332 L800 250 L1060 332 Z", "#3e7a52")
    for xx in (600, 700, 900, 1000):
        b += rect(xx - 14, 400, 28, 60, "#4a5a6a") + ell(xx, 400, 14, 8, "#4a5a6a")
    b += rect(770, 520, 60, 100, "#4a3a2a") + ell(800, 520, 30, 8, "#4a3a2a")
    b += rect(776, 190, 48, 62, "#f4efe2")
    b += path("M772 192 C748 168 776 130 800 100 C824 130 852 168 828 192 Z", "#e8b84a")
    b += ell(792, 150, 7, 18, "#fff3b0", op(".7"))
    b += line(800, 100, 800, 68, "#d8a040", 5) + line(788, 82, 812, 82, "#d8a040", 5)
    # the slender belfry on the left
    b += rect(430, 200, 80, 420, "#f0ebdc") + path("M430 200 L470 90 L510 200 Z", "#3e7a52")
    b += rect(452, 260, 36, 50, "#3a4a5a") + rect(452, 340, 36, 50, "#3a4a5a") + line(470, 90, 470, 58, "#3e7a52", 3)
    # the wooden shops around the square
    b += rect(0, 470, 230, 150, "#a07a52") + path("M-10 472 L120 420 L240 472 Z", "#6a4a34")
    b += rect(30, 520, 50, 60, "#3a4a58") + rect(120, 520, 50, 60, "#3a4a58")
    b += rect(1260, 450, 260, 160, "#8a6a48") + path("M1250 452 L1390 396 L1530 452 Z", "#5a3e2a")
    b += rect(1290, 500, 50, 60, "#3a4a58") + rect(1400, 500, 50, 60, "#3a4a58")
    # the square: a wide pale dusty floor with soft shadows
    b += vgrad(0, 560, W, 340, "#e6d8b4", "#c4b088")
    b += path("M0 760 L500 700 L500 720 L0 790 Z", "#8a7a58", None, 0, op(".22"))
    b += path("M1200 900 L1600 830 L1600 850 L1240 900 Z", "#8a7a58", None, 0, op(".22"))
    b += ell(560, 800, 80, 14, "#8aa0b0", op(".7")) + ell(1000, 860, 60, 10, "#8aa0b0", op(".7"))
    # the well with its sweep on the right
    b += rect(1140, 650, 80, 50, "#9a9080") + ell(1180, 650, 44, 16, "#8a8478") + ell(1180, 648, 34, 10, "#4a4a48")
    b += line(1180, 640, 1290, 466, "#5a4030", 8) + line(1290, 466, 1340, 490, "#5a4030", 6) + rect(1326, 486, 22, 18, "#6a5040")
    # a rough rail fence on the left
    b += fence(0, 380, 690, "#7a5e40") + rect(0, 650, 380, 6, "#5a4226")
    # a cart track leaving the square toward the road
    b += path("M1010 600 L1060 600 L1260 548 L1280 556 L1090 612 L1030 640 Z", "#c8b48a")
    b += vgrad(1260, 500, 340, 60, "#9ab86a", "#6e9450")
    return b


# ---------------------------------------------------------------- 916: the writing desk
def b9h_sheet(x, y, w, h, rot=0, col="#f2ecdc", rows=9):
    b = rect(-w / 2, -h / 2, w, h, col, 2)
    for i in range(rows):
        yy = -h / 2 + 28 + i * (h - 56) / max(rows - 1, 1)
        ww = w - 70 - (i % 3) * 34
        b += line(-w / 2 + 30, yy, -w / 2 + 30 + ww, yy, "#2a2420", 2.5, op(".75"))
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot:.1f})">{b}</g>'


def b9h_card(x, y, rot):
    return (f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot:.1f})">' + rect(-48, -31, 96, 62, "#e4dccb", 2)
            + rect(-38, -23, 40, 44, "#4a3a34", 1, op(".8")) + rect(4, -18, 32, 6, "#8a7a6a", 0, op(".7")) + rect(4, -6, 26, 5, "#8a7a6a", 0, op(".6")) + "</g>")


def desk_letters():
    b = wall("#8a7a5c", "#7c6c50", "#4a3424", fy=500)
    b += window(70, 60, 250, 340, sky=("#f0f4f2", "#d8e4e0"), rain=False, seed=9, curtain=None, garden=False)
    b += glow(200, 320, 520, "#fff4d8", .32)
    # the icon in the corner
    b += rect(1360, 80, 130, 170, "#6a4a2e", 4) + rect(1374, 94, 102, 142, "#3a2a3a") + circ(1425, 150, 34, "#d8b860", op(".8"))
    b += line(1425, 120, 1425, 220, "#d8b860", 6) + line(1395, 160, 1455, 160, "#d8b860", 6)
    # the desk: dark green cloth and its edge
    b += vgrad(0, 500, W, 400, "#3a6250", "#213a2e") + rect(0, 496, W, 10, "#5a4030")
    b += glow(900, 600, 600, "#ffe2a8", .14)
    # the big white report sheet with rows of ink
    b += path("M390 560 L840 560 L840 820 L390 820 Z", "#000000", None, 0, op(".18")) + b9h_sheet(600, 690, 460, 280, -4)
    # the inkwell and the quill
    b += path("M1086 452 Q1100 470 1040 540 Q1030 560 1016 600 Z", "#f6f2e6") + path("M1014 610 Q1040 520 1086 452", "none", "#f0ece0", 5)
    b += rect(972, 612, 76, 44, "#c09a3a", 10) + ell(1010, 612, 38, 10, "#d8b050") + ell(1010, 612, 28, 6, "#1a1410") + ell(1010, 656, 38, 10, "#8a6a20", op(".5"))
    # the sealed envelope tilted against the inkwell, with its red wax seal
    b += (f'<g transform="translate(930 620) rotate(-10)">' + rect(-100, -60, 200, 120, "#efe6d0", 2)
          + path("M-100 -60 L0 12 L100 -60", "none", "#c8bca0", 3) + circ(0, 10, 18, "#a82828") + circ(0, 10, 8, "#c84040") + "</g>")
    # the second envelope
    b += (f'<g transform="translate(1180 600) rotate(6)">' + rect(-90, -50, 180, 100, "#e9e0c8", 2)
          + path("M-90 -50 L0 10 L90 -50", "none", "#c8bca0", 3) + rect(-40, -20, 80, 4, "#a89878", 0, op(".6")) + "</g>")
    # the carte de visite cards fanned out
    b += b9h_card(1290, 740, -18) + b9h_card(1300, 736, -6) + b9h_card(1312, 742, 8)
    # the crumpled sheet
    b += path("M1150 830 C1170 790 1210 800 1220 820 C1240 830 1230 860 1210 862 C1200 884 1160 884 1150 866 C1130 866 1130 840 1150 830 Z", "#e6dfcc")
    b += line(1160, 830, 1200, 850, "#a89a80", 2) + line(1170, 860, 1210, 848, "#a89a80", 2)
    # the candlestick with its stump, the flame out
    b += ell(1380, 740, 44, 12, "#8a6a30") + rect(1372, 660, 16, 80, "#b58a42") + ell(1380, 660, 18, 6, "#c8a050")
    b += rect(1366, 610, 28, 50, "#f0e6c4", 4) + ell(1380, 610, 14, 4, "#e8dcb0") + line(1380, 606, 1380, 596, "#2a2420", 2)
    # the heap of books on the left
    b += rect(60, 760, 240, 30, "#6a2a2a", 3) + rect(80, 726, 220, 32, "#2a4a5a", 3) + rect(70, 694, 190, 30, "#8a6a2a", 3)
    b += line(66, 774, 296, 774, "#e8dcb0", 3, op(".6")) + line(84, 742, 296, 742, "#e8dcb0", 3, op(".6"))
    # the half-drunk glass of tea in its metal holder
    b += ell(1500, 846, 46, 12, "#9a9488") + rect(1484, 748, 34, 96, "#d6d8d0", 6) + rect(1487, 776, 28, 64, "#a05a24", 3)
    b += rect(1476, 800, 50, 46, "#a8a090", 6)
    # long shadows of the objects on the cloth
    b += path("M1010 662 L1120 700 L1100 712 L1000 676 Z", "#000000", None, 0, op(".15")) + path("M1380 740 L1560 770 L1560 786 L1380 752 Z", "#000000", None, 0, op(".15"))
    b += ell(600, 830, 260, 12, "#000000", op(".15"))
    return b


# ---------------------------------------------------------------- 920: the evening fields
def evening_fields():
    b = vgrad(0, 0, W, 540, "#6f7cb8", "#b4a0c8", "#f0b888", "#ffe2a0")
    for y, x0, x1 in ((120, 140, 620), (190, 700, 1380), (240, 260, 820), (90, 900, 1520)):
        mx = (x0 + x1) / 2
        b += path(f"M{x0} {y} Q{mx:.0f} {y - 26} {x1} {y} Q{mx:.0f} {y + 10} {x0} {y} Z", "#f2a8a8", None, 0, op(".35"))
    b += circ(1260, 110, 3, "#fffbe8") + circ(330, 80, 2, "#fffbe8", op(".7"))
    b += glow(640, 520, 300, "#ffe090", .55)
    # the horizon hills, the town roofs and the pale church tower
    b += hill(516, "#7a7a86", 41, 10)
    b += rect(520, 488, 40, 30, "#a08a8a") + rect(580, 492, 44, 26, "#a08a8a") + rect(664, 486, 50, 32, "#a08a8a")
    b += path("M520 488 L540 468 L560 488 Z", "#7a6a6a") + path("M664 486 L690 462 L714 486 Z", "#7a6a6a")
    b += rect(612, 380, 34, 120, "#d4ccc4") + path("M606 380 L629 324 L652 380 Z", "#7a7078") + line(629, 324, 629, 300, "#7a7078", 3)
    # the ground and the field strips
    b += vgrad(0, 520, W, 380, "#c8a050", "#8a7040")
    b += path("M0 520 L600 520 L0 640 Z", "#4e6e38")
    b += path("M1000 528 L1600 528 L1600 600 L1050 528 Z", "#4e6e38")
    b += ryefield(660, 7, ("#e0b850", "#b88a30"), waves=True)
    # the low rise with the windmill
    b += path("M60 620 C140 520 380 510 470 620 Z", "#8a9a58")
    b += path("M214 530 L232 420 L296 420 L316 530 Z", "#9a9088") + path("M222 424 L264 352 L306 424 Z", "#5a4a42")
    b += rect(254, 480, 20, 50, "#4a3a2a")
    hx, hy = 264, 408
    b += line(hx, hy, 184, 328, "#5a4a3a", 12) + line(hx, hy, 344, 488, "#5a4a3a", 12) + line(hx, hy, 344, 328, "#5a4a3a", 12) + line(hx, hy, 184, 488, "#5a4a3a", 12)
    b += circ(hx, hy, 12, "#4a3a2a")
    # the road from the lower right into the distance
    b += path("M960 900 L1230 900 C1140 760 1000 680 842 528 L828 530 C960 680 1040 790 960 900 Z", "#c8a878")
    b += line(1000, 900, 880, 540, "#a88a58", 3, op(".6")) + line(1100, 900, 900, 540, "#a88a58", 3, op(".4"))
    # cornflowers at the road edge
    b += "".join(circ(x, y, 4.5, "#4a6ad0") for x, y in ((1010, 812), (1040, 760), (1180, 780), (1100, 840), (1200, 880), (1130, 720), (1190, 700)))
    b += "".join(circ(x + 3, y + 2, 2, "#ffd0e0", op(".7")) for x, y in ((1010, 812), (1180, 780), (1130, 720)))
    # the lone willow beside the ditch on the right
    b += ell(1440, 760, 160, 22, "#5a7a88", op(".7"))
    b += path("M1380 800 Q1376 700 1390 610 L1404 610 Q1398 700 1404 800 Z", "#4a3a2a")
    b += ell(1392, 560, 90, 60, "#6a8a4a") + ell(1340, 600, 60, 40, "#5a7a40") + ell(1450, 600, 60, 40, "#5a7a40")
    b += "".join(line(x, 600, x - 6, 690, "#6a8a4a", 3) for x in (1320, 1345, 1370, 1400, 1430, 1460))
    b += line(1380, 800, 1440, 760, "#5a7a88", 2, op(".5"))
    # mist in the hollows
    b += ell(700, 600, 320, 30, "#f0e8e8", op(".14")) + ell(1200, 700, 260, 24, "#f0e8e8", op(".12"))
    # long blue shadows across the field
    b += path("M300 900 L700 760 L720 770 L320 900 Z", "#3a4a88", None, 0, op(".18")) + path("M0 780 L420 690 L430 702 L0 800 Z", "#3a4a88", None, 0, op(".16"))
    # the first star is in the sky (above), a dusk haze at the horizon
    b += rect(0, 500, W, 30, "#ffe2a0", 0, op(".18"))
    return b

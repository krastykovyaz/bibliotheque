# Notes from the House of the Dead, block 7h (I.8-I.9): the illustrations WITHOUT people (art_7.py imports this module).
# Each function returns the SVG body for a 1600x900 canvas; the caller wraps it with artlib.svg().
from dead_common import *
import math


def b7h_grain(seed, y0, y1, n, col, o):
    """wood grain: long wavy lines across the planks"""
    r = R(seed)
    out = ""
    for _ in range(n):
        x0 = r.uniform(-200, 1400)
        y = r.uniform(y0, y1)
        out += path(f"M{x0:.0f} {y:.0f} C{x0 + 400:.0f} {y + r.uniform(-10, 10):.0f} {x0 + 900:.0f} {y + r.uniform(-12, 12):.0f} {x0 + 1500:.0f} {y + r.uniform(-8, 8):.0f}",
                    "none", col, r.uniform(1.5, 3.5), op(f"{o:.2f}"))
    return out


def b7h_floor(y0, col1, col2, seams="#150c08"):
    """boards of a floor in perspective, converging to the middle"""
    return vgrad(0, y0, W, H - y0, col1, col2) + "".join(line(800 + (x - 800) * .3, y0, x, H, seams, 3, op(.45)) for x in range(-800, 2400, 170))


def b7h_window(x, y, w, h, glass="#8aa8c0", box=False, lace=False):
    """small window with white frame and cross bars; box = flower box on the sill, lace = net curtains"""
    b = rect(x - 6, y - 6, w + 12, h + 12, "#fbf6ea", 3) + rect(x, y, w, h, glass)
    b += line(x + w / 2, y, x + w / 2, y + h, "#fbf6ea", 4) + line(x, y + h * .45, x + w, y + h * .45, "#fbf6ea", 4)
    if lace:
        for cx, sgn in ((x, 1), (x + w, -1)):
            b += path(f"M{cx} {y} L{cx + sgn * 26:.0f} {y} L{cx + sgn * 22:.0f} {y + h} Q{cx + sgn * 12:.0f} {y + h - 10} {cx + sgn * 4:.0f} {y + h} Z", "#fffcf4", None, 0, op(.95))
            b += "".join(circ(cx + sgn * d, y + yy, 2.6, "#d8cdb4") for d, yy in ((8, 30), (14, 66), (9, 102), (12, 136)))
    if box:
        b += rect(x - 12, y + h + 4, w + 24, 16, "#6a4a2a", 3)
        for k, c in enumerate(("#d8485a", "#f0a0b0", "#e8d060", "#d8485a", "#f0a0b0")):
            fx = x - 4 + k * (w + 8) / 4
            b += ell(fx, y + h - 2, 9, 9, "#5a8a4a") + circ(fx, y + h - 8, 7, c)
    return b


def b7h_lane_pump(x, base):
    """iron street pump on the cobbles"""
    b = rect(x - 22, base - 30, 44, 34, "#4a4a48", 6) + rect(x - 8, base - 146, 16, 116, "#3a3a3c")
    b += rect(x - 18, base - 162, 36, 20, "#5a5a5a", 8) + line(x + 8, base - 136, x - 30, base - 170, "#3a3a3c", 8)
    b += rect(x - 42, base - 180, 28, 12, "#3a3a3c", 4) + rect(x + 6, base - 58, 34, 10, "#3a3a3c", 4)
    return b


def b7h_cat(x, base, col="#c07a3c"):
    """a cat sitting, seen from the side-front"""
    b = path(f"M{x - 4} {base - 4} Q{x + 40} {base - 6} {x + 30} {base - 40}", "none", col, 8)
    b += ell(x, base - 26, 22, 26, col) + circ(x - 2, base - 56, 15, col)
    b += path(f"M{x - 15} {base - 66} L{x - 11} {base - 86} L{x - 2} {base - 70} Z", col) + path(f"M{x + 2} {base - 70} L{x + 11} {base - 86} L{x + 15} {base - 66} Z", col)
    b += circ(x - 7, base - 58, 2.2, "#2a1a10") + circ(x + 3, base - 58, 2.2, "#2a1a10")
    return b


def knife_in_the_beam():
    b = vgrad(0, 0, W, 520, "#0c0a10", "#221a20") + path("M0 0 L1600 0 L1600 150 Q800 20 0 150 Z", "#3a3238", None, 0, op(.85))
    b += window_barred(330, 150, 240, 170, night=True)
    b += glow(1400, 420, 520, "#ffc873", .25)
    # the plank table, seen very close
    b += vgrad(0, 500, W, 400, "#6a4a2e", "#2a1a10") + rect(0, 494, W, 12, "#8a6440")
    b += b7h_grain(41, 510, 900, 26, "#1a0e08", .4)
    for y in (600, 706, 812):
        b += line(0, y, W, y + 6, "#140a06", 4, op(.6))
    # the candle at the right edge throws its gold onto the boards
    b += glow(1420, 600, 720, "#ffc873", .22)
    b += tallow(1450, 500, 2.2)
    # a long shadow of the knife, cast away from the candle (to the left)
    b += path("M730 552 L370 630 L362 618 L716 546 Z", "#000000", None, 0, op(.35))
    # the knife, stuck upright into the wood
    kn = (rect(716, 240, 42, 190, "#3a2414", 16) + line(728, 256, 728, 410, "#6a4a2a", 4, op(.7))
          + circ(737, 262, 4, "#c8c8d0") + circ(737, 384, 4, "#c8c8d0")
          + rect(710, 422, 54, 18, "#9aa0a8", 6)
          + path("M712 440 L772 440 L776 520 Q774 548 752 552 L728 552 Q712 530 712 440 Z", "#b9c0ca")
          + line(724, 452, 726, 530, "#ffffff", 4, op(.85)) + line(764, 452, 766, 520, "#e8ecf2", 2, op(.6))
          + glow(728, 470, 34, "#dfeaff", .6) + circ(728, 470, 6, "#ffffff", op(.9))
          + ell(740, 552, 30, 7, "#140a06"))
    b += f'<g transform="rotate(7 740 552)">{kn}</g>'
    # black bread, wooden spoon, grey woollen sock on the left
    b += ell(230, 585, 128, 46, "#1e120a") + ell(232, 572, 112, 38, "#3e2716") + ell(250, 556, 70, 16, "#5a3a26", op(.7))
    b += line(420, 644, 600, 588, "#9a6a3a", 14) + ell(396, 652, 40, 22, "#a8763e") + ell(396, 650, 28, 12, "#7a4e26", op(.6))
    b += path("M120 760 L330 742 L346 806 Q300 830 286 884 L140 892 Q104 834 120 760 Z", "#8c8a84")
    b += "".join(line(128, 772 + k * 26, 336, 758 + k * 26, "#6a6862", 3, op(.6)) for k in range(4))
    return b


def majors_empty_study():
    b = vgrad(0, 0, W, 660, "#4a3426", "#241a1c") + rect(0, 534, W, 126, "#2e2018") + rect(0, 528, W, 10, "#5a4030")
    b += "".join(rect(x, 556, 160, 94, "#3a2a20", 4, op(.7)) for x in range(20, W, 200))
    b += b7h_floor(660, "#4e3420", "#1e140e")
    # the worn rug, under the desk
    b += rug(800, 790, 520, "#5a2026")
    # the tall window: blue dusk, frost, the corner of the palisade
    wx, wy, ww, wh = 1000, 150, 260, 280
    b += rect(wx - 18, wy - 18, ww + 36, wh + 36, "#2a1a14", 4) + vgrad(wx, wy, ww, wh, "#1e2c4c", "#4a5e88", "#9aa8c4")
    b += palisade(wx, wx + ww, wy + wh, h=112, col="#161416", seed=4)
    r = R(12)
    for _ in range(90):
        b += ell(r.uniform(wx, wx + ww), r.uniform(wy, wy + wh * .5), r.uniform(2, 7), r.uniform(1, 3), "#dfeaff", op(f"{r.uniform(.15, .4):.2f}"))
    b += line(wx + ww / 2, wy, wx + ww / 2, wy + wh, "#2a1a14", 10) + line(wx, wy + wh * .36, wx + ww, wy + wh * .36, "#2a1a14", 8)
    b += rect(wx - 36, wy - 40, ww + 72, 16, GOLD, 6) + rect(wx - 24, wy + wh + 4, ww + 48, 18, "#3a261c", 3)
    # the portrait frame, empty: a dark oval with no face
    px, py = 1420, 240
    b += line(px, py - 140, px, py - 168, "#2a1a14", 4)
    b += ell(px, py, 118, 140, "#8a6a2a") + ell(px, py, 104, 126, GOLD) + ell(px, py, 92, 114, "#0e0a0c")
    # the chair, pushed back behind the desk and empty
    b += path("M660 520 L660 236 Q760 190 860 236 L860 520 Z", "#3a2216") + rect(684, 290, 152, 150, "#4a2c1a", 8)
    b += line(700, 300, 700, 430, "#5a3a22", 4, op(.6)) + ell(760, 226, 30, 12, "#5a3a22")
    # the heavy writing desk with the green cloth
    b += rect(340, 560, 920, 190, "#4a2e1c", 10)
    for dx, dw in ((372, 272), (664, 272), (956, 272)):
        b += rect(dx, 586, dw, 142, "#3e2516", 6) + circ(dx + dw / 2, 620, 7, GOLD)
    b += rect(320, 490, 960, 18, "#6a4628", 6) + rect(340, 506, 920, 58, "#2e5a40", 4) + line(340, 518, 1260, 518, GOLD, 2, op(.6))
    # ink-stand and pen
    b += rect(470, 500, 110, 18, "#3a2a20", 4) + rect(484, 476, 26, 26, "#1e3a6a", 5) + rect(528, 476, 26, 26, "#1e3a6a", 5)
    b += line(612, 512, 676, 446, "#2a1a10", 6) + path("M676 446 L686 434 L682 450 Z", "#c8c8d0")
    # the riding whip and the peaked cap lying on the desk
    b += path("M840 520 C880 500 930 532 980 512 C1010 500 1040 486 1080 496", "none", "#2a1a10", 7) + rect(1068, 488, 44, 14, "#3a2416", 6)
    b += path("M1136 506 Q1140 470 1200 468 Q1262 470 1266 506 Z", "#1c1c28") + rect(1136, 500, 130, 12, "#2a2a36", 3)
    b += circ(1200, 490, 7, GOLD) + path("M1180 512 Q1230 548 1292 516 L1286 530 Q1232 556 1176 522 Z", "#0e0e16")
    # the oil lamp, burning low
    b += glow(760, 430, 380, "#ffb050", .45) + glow(760, 520, 520, "#ffb050", .18)
    b += ell(760, 520, 32, 8, "#8a6a30") + rect(752, 470, 16, 50, "#b58a42", 4) + ell(760, 462, 30, 18, "#c8a050")
    b += rect(744, 392, 32, 62, "#d6e4ea", 8, op(.5)) + ell(760, 428, 9, 15, "#ffb84a") + ell(760, 432, 4, 8, "#fff0c0")
    # the dark uniform coat with epaulettes, and the sword on its peg, on the left wall
    b += rect(128, 176, 44, 12, "#2a1e18", 4) + line(150, 188, 150, 226, "#2a1e18", 5)
    b += path("M70 250 Q110 214 150 226 Q196 214 240 250 L262 500 Q160 524 56 500 Z", "#1c2236")
    b += path("M120 224 L150 268 L184 224 Z", "#2a3050") + line(150, 268, 150, 500, "#101422", 3, op(.8))
    b += path("M80 258 L124 240 L128 262 L86 276 Z", GOLD) + path("M230 258 L186 240 L182 262 L224 276 Z", GOLD)
    b += "".join(circ(150, yy, 5, GOLD) for yy in range(300, 500, 42))
    b += rect(282, 176, 36, 10, "#2a1e18", 4) + circ(300, 194, 9, GOLD) + rect(292, 202, 16, 40, "#2a1a10", 4)
    b += path("M266 242 L334 242 L334 252 L266 252 Z", GOLD) + path("M290 254 L310 254 L313 466 L300 474 L287 466 Z", "#b8c0cc")
    b += line(298, 266, 300, 456, "#ffffff", 2, op(.6))
    return b


def christmas_eve_yard():
    b = vgrad(0, 0, W, 640, "#14214a", "#2e4276", "#6e6a92", "#c49aa4", "#f4c8b8")
    b += circ(600, 190, 3.5, "#fff8e0") + glow(600, 190, 40, "#ffffff", .5)
    r = R(31)
    for _ in range(10):
        b += circ(r.uniform(0, W), r.uniform(20, 300), 1.4, "#ffffff", op(f"{r.uniform(.3, .6):.2f}"))
    b += hill(560, "#c4b8cc", 12, amp=14)
    # the palisade of dark pointed stakes, and the sentry box with its faint lantern
    b += palisade(0, 1600, 600, h=230, col="#2a2230", seed=7)
    b += path("M918 528 L978 466 L1038 528 Z", "#3a2c20") + rect(930, 520, 96, 110, "#4a3a2c", 4) + rect(950, 556, 56, 50, "#1e1816")
    b += line(978, 470, 978, 484, "#2a1e18", 3) + rect(970, 484, 16, 20, "#ffd070", 3) + glow(978, 496, 110, "#ffc860", .6)
    # the snowy yard
    b += snow_ground(y=600, seed=4, shade=("#e8eef6", "#c6d0e2"))
    b += rect(0, 600, W, 34, "#8a9ac0", 0, op(.22))
    b += "".join(ell(x, y, rx, ry, "#f8fbff", op(.7)) for x, y, rx, ry in ((220, 720, 300, 52), (760, 790, 360, 60), (1380, 760, 320, 56), (120, 860, 220, 44)))
    # the trodden path from the left to the barrack door
    b += path("M-20 900 C 260 820 520 740 820 700 C 900 690 980 680 1090 676 L1090 712 C 980 716 900 728 820 744 C 520 790 260 870 -20 920 Z", "#b2bdd0")
    b += path("M-20 896 C 260 818 520 738 820 700 C 900 690 980 682 1090 676", "none", "#8e9ab4", 3, op(.6))
    # sled tracks and blue shadows on the snow
    b += path("M840 896 C 1040 858 1240 832 1560 806", "none", "#8a98b4", 4, op(.5)) + path("M880 900 C 1070 872 1260 850 1520 830", "none", "#8a98b4", 3, op(.45))
    b += ell(1340, 700, 360, 30, "#6a7aa8", op(.35))
    # the long low barrack, chimney and smoke
    b += rect(1080, 480, 520, 160, "#5a4a44") + "".join(line(x, 480, x, 640, "#3a2e30", 2, op(.45)) for x in range(1080, 1600, 26))
    b += path("M1060 486 L1200 430 L1480 430 L1620 486 Z", "#3a3034")
    b += path("M1066 484 L1200 428 L1480 428 L1614 484 L1600 486 L1480 438 L1200 438 L1080 488 Z", "#f4f8ff")
    b += rect(1300, 360, 26, 80, "#3a2e30")
    for i in range(9):
        b += ell(1313, 340 - i * 34, 14 + i * 5, 9 + i * 2, "#e8e8f0", op(f"{.34 - i * .03:.2f}"))
    for x in (1170, 1250, 1330, 1410, 1490):
        b += rect(x, 512, 40, 46, "#ffc86a", 2) + line(x + 20, 512, x + 20, 558, "#2a1e18", 3) + line(x, 535, x + 40, 535, "#2a1e18", 3)
        b += glow(x + 20, 535, 80, "#ffc860", .45)
    b += rect(1098, 572, 44, 68, "#2a1e18", 2) + ell(1330, 660, 260, 14, "#ffd27a", op(.35))
    return b


def isais_corner():
    b = barrack_wall(col="#8c8474", fy=620)
    # the other plank-beds, far away in the dark
    b += plank_bed(1520, 540, 300) + plank_bed(160, 540, 260)
    b += rect(0, 0, W, 620, "#000000", 0, op(.35))
    b += glow(760, 460, 720, "#ffc870", .32)
    # Isai's bed: a frame, a clean white ticking, a red blanket with a gold edge, a pillow
    b += rect(120, 540, 640, 16, "#7a5a34", 4) + rect(120, 556, 14, 84, "#5a3e22") + rect(746, 556, 14, 84, "#5a3e22")
    b += rect(132, 498, 616, 44, "#f2ede2", 12) + line(140, 512, 740, 512, "#d8d0c0", 2, op(.8))
    b += rect(340, 490, 396, 56, "#8a3c2e", 8) + rect(340, 490, 396, 12, "#c79a4a", 4)
    b += "".join(line(x, 504, x - 10, 536, "#6a2a20", 3, op(.5)) for x in (420, 520, 640))
    b += ell(196, 494, 58, 24, "#faf8f2") + ell(196, 504, 54, 14, "#e2dccd", op(.6)) + ell(470, 510, 220, 14, "#ffe2a0", op(.25))
    # the small table: the brass samovar, the jeweller's kit on green felt, a candle
    b += rect(900, 520, 360, 16, "#7a5630", 4) + rect(912, 536, 14, 110, "#5a3e22") + rect(1240, 536, 14, 110, "#5a3e22") + rect(912, 600, 342, 8, "#5a3e22")
    b += samovar(960, 520, .92)
    b += ell(1080, 520, 70, 8, "#2e5a40") + line(1060, 520, 1060, 470, "#8a6a30", 5) + line(1028, 474, 1092, 474, "#8a6a30", 4)
    b += ell(1030, 482, 12, 4, "#c8c8d0") + ell(1090, 482, 12, 4, "#c8c8d0")
    b += line(1104, 522, 1128, 494, "#4a3420", 5) + rect(1122, 486, 14, 10, "#8a8a92", 2)
    b += circ(1148, 512, 10, "#9ad0e0", op(.85)) + circ(1148, 512, 10, "none", 'stroke="#8a6a30" stroke-width="3"')
    b += tallow(1222, 520, 1.1)
    # the shelf with cups and plates
    b += rect(1268, 330, 220, 12, "#6a4a2a", 3) + rect(1278, 342, 8, 14, "#5a3e22") + rect(1456, 342, 8, 14, "#5a3e22")
    b += cup(1300, 330, .9) + cup(1336, 330, .9) + plate(1400, 328, "#b8602c", .7) + plate(1452, 328, "#d8b060", .6)
    # the locked chest with iron bands
    b += rect(1290, 560, 230, 80, "#6a4a2a", 8) + rect(1284, 546, 242, 18, "#7e5a34", 8)
    b += rect(1316, 548, 12, 92, "#3a3a40", 3) + rect(1450, 548, 12, 92, "#3a3a40", 3) + rect(1290, 590, 230, 8, "#3a3a40", 2)
    b += rect(1398, 580, 22, 26, "#c79a4a", 4) + circ(1409, 592, 4, "#3a2a18")
    # the leather bag for pledges, tied with string, and the bundle of rags
    b += path("M340 730 Q336 672 404 666 Q468 672 466 730 Q470 760 404 764 Q336 760 340 730 Z", "#6a4a2a")
    b += path("M360 686 Q404 696 446 686", "none", "#3a2414", 4, op(.7))
    b += path("M380 668 Q404 652 430 668", "none", "#e8d8a8", 4) + line(404, 664, 392, 690, "#e8d8a8", 3) + line(404, 664, 418, 690, "#e8d8a8", 3)
    b += ell(640, 752, 96, 22, "#000000", op(.3))
    b += path("M560 746 Q600 690 650 700 Q700 712 712 748 Q640 770 560 746 Z", "#7a6a88")
    b += path("M580 722 Q630 712 690 730", "none", "#a04a4a", 10) + path("M600 744 Q650 736 700 746", "none", "#c8a050", 8)
    b += path("M590 700 Q610 716 606 748", "none", "#4a6a8a", 8) + path("M650 700 L690 690 L700 712 L660 720 Z", "#e0c4a0")
    return b


def gate_in_frost():
    b = vgrad(0, 0, W, 540, "#a8c4dc", "#eef0e0", "#fbe2b8")
    b += glow(1240, 300, 460, "#fff2c8", .9) + circ(1240, 300, 36, "#fff8e4")
    # the far plain and the town beyond the wall
    b += hill(506, "#e4ecf4", 21, amp=8)
    r = R(22)
    for x, w, h, col in ((760, 46, 36, "#b4c6dc"), (812, 58, 44, "#d8b4bc"), (880, 40, 30, "#a8bcd4"), (1010, 50, 34, "#b4c6dc"),
                         (1066, 44, 28, "#d8b4bc"), (1196, 48, 32, "#c8a8b8"), (1330, 70, 46, "#a8bcd4")):
        b += rect(x, 506 - h, w, h, col) + path(f"M{x - 4} {506 - h} L{x + w / 2:.0f} {506 - h - 20} L{x + w + 4} {506 - h} Z", "#7a8aa4")
        b += rect(x + w / 2 - 4, 506 - h + 8, 8, 14, "#7a8aa4", 2)
    # two church towers with domes
    b += rect(964, 400, 40, 106, "#c8d4e0") + ell(984, 400, 22, 26, "#7aa4cc") + line(984, 374, 984, 350, "#d8b048", 3) + circ(984, 348, 3, "#d8b048")
    b += rect(1136, 420, 34, 86, "#d8c4cc") + ell(1153, 420, 18, 22, "#8fb4d8") + line(1153, 398, 1153, 378, "#d8b048", 3)
    # smoke columns rising straight from the chimneys
    for sx, sy in ((800, 462), (1010, 460), (1200, 458), (1340, 422)):
        for i in range(8):
            b += ell(sx + i * 1.2, sy - i * 26, 6 + i * 3, 5 + i * 1.5, "#f0eef2", op(f"{.42 - i * .04:.2f}"))
    # the palisade on both sides of the gate
    b += palisade(0, 560, 640, h=250, col="#4a3a2c", seed=5) + palisade(1040, 1600, 640, h=250, col="#4a3a2c", seed=6)
    # the road of packed snow leaving the gate toward the town
    b += path("M700 640 L1000 640 L902 506 L798 506 Z", "#d6e0ec")
    b += line(700, 640, 798, 506, "#b4c4d6", 3, op(.8)) + line(1000, 640, 902, 506, "#b4c4d6", 3, op(.8))
    b += line(780, 640, 840, 506, "#a8b8cc", 4, op(.6)) + line(920, 640, 880, 506, "#a8b8cc", 4, op(.6))
    # the gate posts, the lintel and the two open timber leaves swung back
    b += rect(560, 330, 52, 330, "#3a2c22") + rect(988, 330, 52, 330, "#3a2c22") + rect(560, 310, 480, 40, "#4a3828", 4)
    b += path("M612 352 L712 380 L712 610 L612 640 Z", "#3e2e22") + path("M988 380 L1088 352 L1088 640 L988 610 Z", "#3e2e22")
    b += "".join(line(620 + k * 20, 360 + k * 8, 620 + k * 20, 632, "#2a2018", 2, op(.6)) for k in range(4))
    b += "".join(line(996 + k * 20, 366 - k * 8, 996 + k * 20, 630, "#2a2018", 2, op(.6)) for k in range(4))
    # the snow, the long blue shadows, the striped sentry box beside the gate
    b += snow_ground(y=640, seed=8, shade=("#f4f8fc", "#cfdcec"))
    b += "".join(line(x, 640, x - 120, 690, "#6f86b0", 10, op(.28)) for x in range(0, 560, 27))
    b += "".join(line(x, 640, x - 120, 690, "#6f86b0", 10, op(.28)) for x in range(1040, 1600, 27))
    b += rect(380, 560, 96, 100, "#fbf8f2", 2) + "".join(rect(380 + i * 16, 560, 16, 100, "#b84a3a") for i in range(0, 6, 2))
    b += path("M368 566 L428 506 L488 566 Z", "#3a2c22") + rect(402, 584, 52, 26, "#1e1e24") + ell(428, 664, 80, 10, "#6f86b0", op(.4))
    # sparkling snow
    r = R(55)
    for _ in range(160):
        b += circ(r.uniform(0, W), r.uniform(650, H), r.uniform(1, 2.6), "#ffffff", op(f"{r.uniform(.4, .9):.2f}"))
    return b


def german_town_street():
    b = vgrad(0, 0, W, 520, "#9cc2dc", "#e8dcc4", "#f8d9a8")
    b += glow(1460, 140, 420, "#fff0c0", .7) + circ(1460, 120, 40, "#fff6dc")
    # the church spire behind the lane, and the far houses
    b += rect(748, 150, 84, 250, "#d8cfc0") + path("M740 154 L790 40 L840 154 Z", "#5a6a72") + rect(776, 220, 28, 46, "#5a6a72", 12)
    b += vgrad(600, 380, 400, 280, "#e8d8b8", "#c8b498") + path("M600 430 L700 380 L790 410 L880 376 L1000 430 Z", "#8a6a5a")
    b += rect(600, 404, 400, 8, "#a08a70", 0, op(.5))
    # left house: plaster, half-timber, two storeys; the laundress's window with lace and a flower box
    b += path("M-10 206 L300 116 L610 206 Z", "#6a4e44") + vgrad(0, 206, 600, 454, "#f6e6c8", "#e2c9a2")
    b += rect(0, 430, 600, 12, "#6a4a2e") + rect(0, 206, 600, 8, "#6a4a2e")
    for p in (12, 132, 252, 372, 492):
        b += line(p + 12, 432, p + 100, 300, "#6a4a2e", 6, op(.6))
    for x in (0, 120, 240, 360, 480, 588):
        b += rect(x, 206, 12, 454, "#6a4a2e")
    for p in (12, 132, 252, 372):
        b += b7h_window(p + 22, 250, 74, 130)
    b += b7h_window(372 + 22, 488, 74, 96, box=True, lace=True)
    b += b7h_window(12 + 22, 488, 74, 96) + b7h_window(492 + 22, 488, 74, 96)
    b += rect(258, 520, 84, 140, "#4a3024", 4) + path("M258 520 Q300 480 342 520 Z", "#e8d8a8")
    b += rect(344, 640, 96, 22, "#b8aa98", 4)
    # right house: the watchmaker's shop, the gilded clock-face sign above the door
    b += path("M990 226 L1300 130 L1610 226 Z", "#5a4444") + vgrad(1000, 226, 600, 434, "#f8e4c0", "#e4c69e")
    b += rect(1000, 430, 600, 12, "#6a4a2e") + rect(1000, 226, 600, 8, "#6a4a2e")
    for x in (1000, 1120, 1240, 1360, 1480, 1588):
        b += rect(x, 226, 12, 434, "#6a4a2e")
    for p in (1012, 1252, 1492):
        b += b7h_window(p + 22, 250, 74, 130)
    b += rect(1128, 456, 228, 156, "#5a3a24", 6) + rect(1136, 464, 212, 140, "#2a2420", 4) + glow(1240, 530, 220, "#ffd890", .25)
    for cx, cy in ((1170, 500), (1220, 490), (1270, 512), (1310, 498), (1190, 556), (1250, 566), (1300, 560)):
        b += circ(cx, cy, 14, "#f0e4c4") + circ(cx, cy, 14, "none", 'stroke="#c79a4a" stroke-width="3"')
        b += line(cx, cy, cx, cy - 9, "#2a1e18", 2) + line(cx, cy, cx + 7, cy + 2, "#2a1e18", 2)
    b += rect(1400, 500, 72, 160, "#4a2e1e", 4) + rect(1414, 514, 44, 40, "#8a9aa6", 3) + circ(1456, 580, 4, GOLD)
    b += line(1380, 352, 1496, 352, "#3a3a40", 5) + line(1400, 352, 1404, 372, "#3a3a40", 3) + line(1476, 352, 1472, 372, "#3a3a40", 3)
    b += circ(1438, 420, 52, "#d8a840") + circ(1438, 420, 52, "none", 'stroke="#8a5a1a" stroke-width="6"') + circ(1438, 420, 42, "#f6eed8")
    for k in range(12):
        a = k * math.pi / 6
        b += line(1438 + 34 * math.cos(a), 420 + 34 * math.sin(a), 1438 + 39 * math.cos(a), 420 + 39 * math.sin(a), "#8a5a1a", 3)
    b += line(1438, 420, 1438, 394, "#2a1e18", 4) + line(1438, 420, 1462, 430, "#2a1e18", 3) + circ(1438, 420, 4, "#8a5a1a")
    # the lane: cobbles, a pump, a barrel, the cat on the step, the laundry line
    b += vgrad(0, 660, W, 240, "#b8a88e", "#5e4e40")
    r = R(44)
    for _ in range(240):
        y = r.uniform(662, H)
        rx = r.uniform(10, 20) * (0.6 + (y - 660) / 240 * 0.6)
        b += ell(r.uniform(0, W), y, rx, rx * .36, "#8a7a64", op(f"{r.uniform(.25, .5):.2f}"))
    b += rect(0, 652, 600, 14, "#c8bca8") + rect(1000, 652, 600, 14, "#c8bca8")
    b += b7h_lane_pump(820, 662)
    b += ell(552, 602, 52, 10, "#9a6a3a") + path("M500 600 Q552 590 604 600 L604 662 Q552 672 500 662 Z", "#7a4e2a")
    for y in (614, 640):
        b += path(f"M500 {y} Q552 {y - 8} 604 {y}", "none", "#c8a050", 5)
    b += b7h_cat(392, 640)
    b += path("M600 340 Q805 400 1010 340", "none", "#6a5a4a", 2)
    for x, c, hgt in ((640, "#fbfaf4", 58), (700, "#cfe0ec", 46), (764, "#fbfaf4", 62), (830, "#e8c4c0", 50), (896, "#fbfaf4", 56), (960, "#cfe0ec", 44)):
        t = (x - 600) / 410
        y = (1 - t) ** 2 * 340 + 2 * (1 - t) * t * 400 + t * t * 340
        b += rect(x, y + 2, 34, hgt, c, 2) + line(x + 6, y + 2, x + 28, y + 2, "#6a5a4a", 2)
    # warm low sun, slanting light across the lane
    b += path("M1600 120 L1250 120 L560 660 L700 660 L1600 300 Z", "#fff4d0", None, 0, op(.10))
    return b

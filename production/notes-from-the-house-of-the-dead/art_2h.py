#!/usr/bin/env python3
"""Notes from the House of the Dead, block 2 (I.2): the illustrations WITHOUT people (art_2.py imports this module as H2).
Functions (named as the "func" fields of plan_2.json): gate_december, irtysh_barges, bible_night, tea_table.
Each takes no arguments and returns the svg BODY string; the master wraps it with artlib.svg() and adds the vignette."""
from dead_common import *
import math

SNOW_W = "#eef3f8"


def b2h_crow(x, y, s=1.0):
    return g(ell(0, 0, 10, 5.5, INK) + circ(8, -5, 4.2, INK) + path("M11 -6 L19 -3 L11 -1 Z", "#2a2226")
             + path("M-8 0 L-19 5 L-7 3 Z", INK), x, y, s)


def b2h_stake_apexes(x0, x1, y, h, seed=2):
    """apex (x, y) of every stake of dead_common.palisade(x0, x1, y, h, seed=seed): the same random sequence"""
    r = R(seed)
    out, x = [], x0
    while x < x1:
        hh = h + r.uniform(-14, 14)
        out.append((x + 13, y - hh - 24))
        x += 27
    return out


def b2h_snow_house(x, base, w, hh, wall="#6e6256", roof="#463c34", lit=False):
    """a low log barrack with a snow-laden roof and smoke from its chimney; (x, base) = bottom left corner"""
    top = base - hh
    b = rect(x, top, w, hh, wall)
    for k in (1, 2, 3):
        b += rect(x + w * k / 4 - 6, top + hh * .3, 12, 14, "#f0b860" if lit and k != 2 else "#2a2420")
    b += path(f"M{x-14} {top} L{x+w/2} {top-hh*.42:.0f} L{x+w+14} {top} Z", roof)
    b += path(f"M{x-14} {top} L{x+w/2} {top-hh*.42:.0f} L{x+w+14} {top} L{x+w+14} {top-12} L{x+w/2} {top-hh*.42-14:.0f} L{x-14} {top-12} Z", SNOW_W)
    cx = x + w * .74
    b += rect(cx, top - hh * .3, 14, hh * .3 + 6, "#4a3c34")
    for i in range(5):
        b += ell(cx + 7 + i * 9, top - hh * .3 - 26 - i * 30, 14 + i * 5, 9 + i * 2, "#dde3ea", op(round(.42 - i * .06, 2)))
    return b


def b2h_cabin(x, base, w, hh):
    return b2h_snow_house(x, base, w, hh, wall="#5e4e40", roof="#3a3430")


# ---------------------------------------------------------------- I.2: the gate in December
def gate_december():
    b = vgrad(0, 0, W, 520, "#6c7e98", "#a9b6c8", "#e2d6c4")
    b += glow(200, 470, 700, "#ffc070", .8) + glow(1500, 480, 420, "#ffe0b0", .35)
    b += ell(300, 452, 760, 34, "#f6d49a", op(.4))
    b += "".join(line(x, y, x + w, y, "#f2f4f8", 5, op(.22)) for x, y, w in ((140, 150, 380), (760, 110, 300), (1080, 210, 360)))
    # the far snowy plain with the barracks standing on it, behind the palisade
    b += rect(0, 470, W, 140, "#c9d3df") + ell(900, 500, 800, 26, "#e8eef5", op(.6))
    b += b2h_snow_house(40, 510, 290, 96, lit=True) + b2h_snow_house(370, 512, 200, 80)
    b += b2h_snow_house(1210, 510, 280, 100, lit=True) + b2h_snow_house(1530, 512, 120, 80)
    # the palisade of dark pointed timber, and the gate in its middle
    b += palisade(0, W, 600, h=200)
    b += gate(800, 600, 1.0)
    # the guard-house to the right of the gate, with its one lit window
    b += rect(960, 470, 190, 130, "#5c4e42") + path("M944 472 L1055 400 L1166 472 Z", "#3a3028")
    b += path("M944 472 L1055 400 L1166 472 L1166 484 L1055 414 L944 484 Z", SNOW_W)
    b += glow(1018, 515, 120, "#ffc060", .6) + rect(1000, 500, 36, 30, "#ffc860") + rect(1080, 530, 36, 70, "#2a2018")
    # crows on the stake tops
    apex = b2h_stake_apexes(0, W, 600, 200)
    for k in (5, 17, 45, 52):
        ax, ay = apex[k]
        b += b2h_crow(ax, ay - 4, 1.1)
    # the snow ground in front, a worn dark track to the gate, drifts
    b += snow_ground(y=600)
    b += path("M770 606 L830 606 L1030 900 L560 900 Z", "#5e6270", None, 0, op(.55))
    b += line(800, 606, 960, 900, "#3e4150", 4, op(.5)) + line(826, 606, 1000, 900, "#3e4150", 3, op(.4))
    b += ell(160, 760, 280, 40, SNOW_W, op(.5)) + ell(1340, 800, 340, 50, SNOW_W, op(.55))
    b += ell(120, 880, 260, 50, "#b4c2d4", op(.5)) + ell(1400, 880, 300, 46, "#b4c2d4", op(.5))
    return b


# ---------------------------------------------------------------- I.2: the frozen Irtysh with the barges
def irtysh_barges():
    b = vgrad(0, 0, W, 470, "#7a838e", "#a8adb4", "#dcd3b6")
    b += ell(800, 452, 900, 22, "#eedc8c", op(.55)) + glow(1240, 440, 380, "#ffe68a", .25)
    # far shore: the town on the bank, the fortress rampart, the wooden bell-tower
    b += rect(0, 440, W, 40, "#9ea4ac") + rect(0, 436, W, 8, SNOW_W)
    b += b2h_cabin(60, 440, 120, 64) + b2h_cabin(200, 440, 90, 50) + b2h_cabin(300, 440, 110, 58)
    b += b2h_cabin(1070, 440, 140, 70) + b2h_cabin(1230, 440, 110, 50) + b2h_cabin(1360, 440, 170, 76)
    b += rect(430, 376, 620, 64, "#8e8a84") + rect(430, 430, 620, 10, "#6a6660") + rect(430, 370, 620, 6, SNOW_W)
    b += "".join(rect(x, 356, 14, 16, "#8e8a84") for x in range(430, 1050, 26))
    for tx in (420, 1036):
        b += rect(tx, 300, 44, 140, "#6e6258") + path(f"M{tx-10} 302 L{tx+22} 262 L{tx+54} 302 Z", "#4a4038")
    b += rect(728, 252, 36, 124, "#5a4a3a") + path("M716 256 L746 206 L776 256 Z", "#3e3430")
    b += rect(736, 270, 20, 16, "#2a2018") + path("M737 300 Q746 290 755 300 L759 312 L733 312 Z", "#c8a050") + line(746, 206, 746, 190, "#3a2a1a", 3)
    b += ell(560, 330, 60, 18, "#e4e8ee", op(.3)) + ell(900, 320, 50, 16, "#e4e8ee", op(.3))
    # the frozen river: ice, cracks, the trampled track across it
    b += vgrad(0, 470, W, 430, "#e2eaf2", "#aebfcf")
    r = R(12)
    for _ in range(14):
        x, y = r.uniform(0, W), r.uniform(480, 900)
        b += line(x, y, x + r.uniform(-120, 120), y + r.uniform(-20, 20), "#f8fbff", 2, op(.5))
    b += path("M720 470 L790 470 C860 620 880 760 1040 900 L640 900 C720 760 740 620 720 470 Z", "#6f7886", None, 0, op(.5))
    b += line(744, 470, 800, 470, "#4e5664", 3) + line(700, 640, 660, 900, "#9aa8b8", 3, op(.6))
    # the far barge, half broken, its ribs snapped at different heights
    b += rect(906, 552, 360, 8, SNOW_W, 4) + path("M900 560 L1260 560 L1232 632 L928 632 Z", "#4e3e30")
    r = R(21)
    for i, hh in enumerate((70, 22, 0, 55, 34, 92)):
        x = 930 + i * 55
        if hh:
            b += line(x, 560, x + r.uniform(-8, 8), 560 - hh, "#7a6048", 10)
    b += line(936, 600, 1220, 600, "#2e241c", 3, op(.7))
    # the near barge in front of the far bank: hull, ribs, a few planks
    b += rect(80, 604, 470, 10, SNOW_W, 4) + path("M70 620 L560 620 L520 700 L110 700 Z", "#4e3e30")
    b += line(80, 640, 552, 640, "#2e241c", 3) + line(96, 664, 540, 664, "#2e241c", 3) + line(110, 684, 526, 684, "#2e241c", 3)
    for i in range(9):
        x = 120 + i * 50
        if i % 4 == 3:
            continue
        b += line(x, 620, x + r.uniform(-6, 10), 620 - r.uniform(30, 110), "#7a6048", 10)
    b += path("M300 596 L380 590 L392 614 L304 620 Z", "#9a7a50") + path("M430 610 L500 596 L506 612 L438 624 Z", "#8a6a46")
    b += ell(320, 706, 260, 12, "#6f7d8c", op(.5))
    # planks heaped on the ice, a stack with a snow top
    for i in range(6):
        b += rect(616, 718 - i * 11, 150, 9, "#8a6a46" if i % 2 else "#7a5c3c", 2)
    b += rect(616, 656, 150, 6, SNOW_W, 2) + rect(790, 690, 110, 8, "#9a7a50", 2)
    # a standing plank with an axe and a crowbar stuck into it
    b += rect(1380, 612, 40, 130, "#8a6a46", 2) + rect(1414, 612, 6, 130, "#5e4630")
    b += line(1396, 650, 1452, 596, "#6a4a2a", 9) + path("M1440 586 L1476 568 L1484 600 L1454 616 Z", "#5c5c64")
    b += line(1372, 690, 1330, 640, "#3a3a40", 9) + path("M1330 640 L1320 626", "none", "#3a3a40", 9)
    # a rough sledge loaded with broken boards
    b += line(990, 808, 1250, 808, "#3a2c20", 10) + path("M990 808 Q980 796 992 786", "none", "#3a2c20", 9)
    for k, (bx, bw) in enumerate(((1012, 200), (1024, 190), (1016, 210))):
        b += rect(bx, 748 - k * 11, bw, 10, "#a88a5a", 2)
    b += rect(1012, 722, 200, 5, SNOW_W, 2) + line(1040, 760, 1040, 808, "#3a2c20", 8) + line(1200, 760, 1200, 808, "#3a2c20", 8)
    b += line(560, 760, 640, 774, "#8a6a46", 10) + line(600, 790, 680, 800, "#7a5c3c", 8)
    # snowy banks in the foreground
    b += path("M0 770 C200 730 420 748 560 806 L560 900 L0 900 Z", SNOW_W)
    b += path("M0 800 C220 770 400 780 560 830 L560 900 L0 900 Z", "#d4dee8", None, 0, op(.6))
    b += path("M1300 840 C1400 800 1500 796 1600 812 L1600 900 L1300 900 Z", SNOW_W)
    return b


# ---------------------------------------------------------------- I.2 (chapter 79): the Bible on the stove at night
def b2h_on_bar(x, y, x0=180, y0=90, w=230, h=170):
    """True where a point of the window interior would be hidden by the bars of dead_common.window_barred"""
    for k in (1, 2, 3):
        bx = x0 + 8 + (w - 16) * k / 4 - 3
        if bx <= x <= bx + 6:
            return True
    return y0 + h / 2 - 3 <= y <= y0 + h / 2 + 3


def b2h_coat(cx, by, wd, col="#7b6c58"):
    """a sheepskin coat lying in a heap on a bed; by = the bed's plank line"""
    b = path(f"M{cx-wd/2:.0f} {by} C{cx-wd*.45:.0f} {by-54} {cx-wd*.1:.0f} {by-70} {cx+wd*.05:.0f} {by-46} C{cx+wd*.25:.0f} {by-30} {cx+wd*.4:.0f} {by-24} {cx+wd/2:.0f} {by} Z", col)
    for k in range(5):
        x = cx - wd * .3 + k * wd * .14
        b += line(x, by - 40 + (k % 2) * 6, x + 12, by - 34 + (k % 2) * 6, "#d8cdb4", 3, op(.55))
    b += path(f"M{cx-wd*.1:.0f} {by-46} Q{cx:.0f} {by-20} {cx+wd*.2:.0f} {by-8}", "none", "#4a3e30", 4, op(.5))
    return b


def bible_night():
    b = vgrad(0, 0, W, 700, "#4a3c32", "#1c1410")
    b += path("M0 0 L1600 0 L1600 150 Q800 60 0 150 Z", "#2a2118")
    # moonlight from the barred window, a wide dim shaft down to the beds
    b += path("M180 250 L410 250 L560 700 L60 700 Z", "#8ea8d8", None, 0, op(.08))
    # the barred window with the night sky and a few stars between the bars
    b += window_barred(180, 90, 230, 170, night=True)
    r = R(41)
    for _ in range(60):
        x, y = r.uniform(190, 400), r.uniform(100, 250)
        if b2h_on_bar(x, y):
            continue
        b += circ(x, y, r.uniform(1.2, 2.6), "#f4efd8", op(f"{r.uniform(.5, 1):.2f}"))
    # the stove on the right, whitewashed, with the firebox glowing
    b += glow(1240, 400, 520, "#ffb55a", .3)
    b += stove(1240, 660)
    # the open Bible on the flat top of the stove, lit by a wax church candle
    b += candle(1150, 392, 1.1)
    b += glow(1270, 380, 240, "#fff0c0", .35)
    b += rect(1200, 404, 140, 16, "#4a2a1c", 3)
    b += path("M1206 402 Q1240 386 1270 398 L1270 410 Q1240 400 1206 414 Z", "#f2e6c8")
    b += path("M1270 398 Q1300 386 1334 402 L1334 414 Q1300 400 1270 410 Z", "#f2e6c8")
    b += line(1206, 414, 1334, 414, "#c79a4a", 3) + line(1270, 398, 1270, 410, "#d8c8a0", 2)
    b += line(1216, 404, 1262, 400, "#c8b890", 1.5, op(.7)) + line(1278, 400, 1324, 406, "#c8b890", 1.5, op(.7))
    # the rosary-like cord of beads hanging over the edge of the stove
    for i in range(14):
        y = 410 + i * 11
        x = 1352 + 5 * math.sin(i * .5)
        b += circ(x, y, 4, "#3a2418")
    b += circ(1352 + 5 * math.sin(14 * .5), 570, 5, "#c79a4a")
    # the plank-beds with the grey sheepskin coats heaped on them, no heads
    b += plank_bed(330, 560, 520) + plank_bed(820, 560, 520) + plank_bed(440, 770, 680)
    b += b2h_coat(350, 560 - 70, 300) + b2h_coat(840, 560 - 70, 300) + b2h_coat(470, 770 - 70, 380, "#6e604c")
    # the floor and the soft gold light pooling on it
    b += rect(0, 700, W, 200, "#211812")
    b += "".join(line(0, 700 + k * 40, W, 700 + k * 40, "#120c08", 2, op(.6)) for k in range(5))
    b += ell(1200, 720, 460, 60, "#ffcc66", op(.12))
    return b


# ---------------------------------------------------------------- I.2 (chapter 100): the still life of the kitchen table
def b2h_bowl(x, y, filling="#c8a060"):
    return g(path("M-30 -36 L30 -36 C30 -6 16 2 0 2 C-16 2 -30 -6 -30 -36 Z", "#a87a4a") + ell(0, -36, 30, 7, "#c89a5a")
             + ell(0, -36, 26, 5, filling), x, y)


def b2h_teapot(x, y):
    """dented tin teapot; (x, y) = its base on the table"""
    b = ell(0, 0, 60, 8, "#00000040") + ell(0, -40, 46, 36, "#b4ae9e") + ell(-14, -42, 14, 10, "#8e887a", op(.6))
    b += ell(0, -74, 30, 7, "#a8a294") + circ(0, -84, 5, "#5a4a3a")
    b += path("M40 -48 Q66 -62 78 -94 L92 -92 Q82 -56 52 -36 Z", "#aaa496")
    b += path("M-40 -48 C-70 -70 -66 -20 -40 -26", "none", "#8a8478", 6)
    return g(b, x, y)


def b2h_glass(x, y):
    """a glass of pale tea in a holder, with a thread of steam; (x, y) = its base"""
    b = path("M-20 -60 L20 -60 L16 -4 Q0 4 -16 -4 Z", "#e8c070") + ell(0, -60, 20, 5, "#f8f4e8")
    b += path("M-4 -70 C-14 -90 6 -100 -4 -124 C-12 -140 4 -150 0 -160", "none", "#f4f4f0", 4, op(.5))
    return g(b, x, y)


def tea_table():
    b = vgrad(0, 0, W, 700, "#b9ae96", "#8a7c66", "#5e5242")
    # the dirty smoked whitewash: stains and a crack
    b += ell(300, 360, 320, 200, "#3a2e22", op(.22)) + ell(1000, 200, 180, 120, "#3a2e22", op(.14))
    b += line(640, 40, 700, 220, "#4a3e30", 3, op(.4)) + line(700, 220, 668, 300, "#4a3e30", 3, op(.4))
    # the cold window at the top right, its light falling down onto the table
    b += glow(1240, 260, 360, "#e8f4ff", .35)
    b += path("M1080 360 L1420 360 L1540 640 L980 600 Z", "#eef6ff", None, 0, op(.12))
    b += window_barred(1060, 110, 340, 250, night=False)
    # the brick hearth with the iron cauldron and the steam over it
    b += rect(120, 480, 300, 160, "#6e4a3a") + "".join(line(120, 500 + k * 26, 420, 500 + k * 26, "#4a3024", 2, op(.6)) for k in range(6))
    b += rect(120, 470, 300, 18, "#8a5e48", 4)
    b += rect(210, 530, 120, 80, "#1e140f", 6) + glow(270, 565, 170, "#ff8a30", .7)
    b += path("M170 470 C176 520 364 520 370 470 Z", "#2e2e34") + ell(270, 470, 100, 18, "#4a4a52") + ell(270, 468, 88, 12, "#1c1c20")
    for i in range(6):
        b += ell(240 + i * 12, 420 - i * 34, 40 + i * 6, 16 + i * 2, "#e8e8ee", op(round(.22 - i * .025, 3)))
    # the kitchen knife hanging on a nail
    b += circ(560, 196, 4, "#2a2018") + line(560, 200, 560, 228, "#6a5a48", 2) + rect(552, 226, 16, 44, "#4a3424", 3)
    b += path("M550 268 L570 268 L572 340 L560 352 L548 340 Z", "#c4c8d0") + line(556, 272, 556, 330, "#f4f6fa", 3, op(.7))
    # the floor, the benches, then the long worn table seen at a slight angle
    b += rect(0, 700, W, 200, "#2e2219")
    b += "".join(line(0, 700 + k * 40, W, 700 + k * 40, "#1c140e", 2, op(.6)) for k in range(5))
    b += rect(0, 828, W, 22, "#4a3424") + rect(120, 850, 26, 50, "#2a1e14") + rect(1440, 850, 26, 50, "#2a1e14")
    b += rect(40, 784, 28, 116, "#1e140e") + rect(1548, 664, 26, 236, "#1e140e")
    b += path("M0 760 L1600 640 L1600 664 L0 784 Z", "#24180f")
    b += path("M0 640 L1600 580 L1600 640 L0 760 Z", "#6a4a32")
    b += "".join(line(0, 640 + 20 * k, 1600, 580 + 10 * k, "#4e3420", 3, op(.6)) for k in range(1, 6))
    # the warm light of the stove and the candle over the foreground
    b += glow(330, 700, 520, "#ffb050", .3) + glow(700, 720, 420, "#ffa040", .22)
    # the dented teapot, the glass of tea, the sugar on its saucer, the bowl of shchi, the half loaf
    b += b2h_teapot(300, 728)
    b += b2h_glass(430, 722)
    b += ell(520, 712, 26, 7, "#cfd6e0") + rect(510, 698, 20, 14, "#f6f4ee", 3) + line(510, 705, 530, 705, "#d6d2c6", 2)
    b += b2h_bowl(640, 680, "#9aa050") + circ(628, 652, 2.5, "#e0c070") + circ(646, 650, 2.5, "#e0c070")
    b += line(656, 676, 696, 636, "#c89a5a", 6)
    b += path("M774 700 Q774 650 820 648 Q866 650 866 700 Z", "#8e8070") + ell(820, 700, 46, 10, "#d4c8b2")
    # the big pan of fried fish, and two bowls farther along
    b += ell(1050, 656, 112, 24, "#34343c") + ell(1050, 652, 96, 18, "#4a4a52")
    b += ell(1010, 646, 30, 11, "#b8702e") + ell(1060, 642, 30, 12, "#c88a40") + ell(1102, 652, 24, 9, "#a8602a")
    b += ell(1000, 640, 12, 3, "#f4c880", op(.6)) + line(1140, 648, 1190, 630, "#2a2a30", 10)
    b += b2h_bowl(1220, 664, "#a89070") + b2h_bowl(1290, 660, "#8a7858")
    # the tallow candle on the table end, its warm light against the cold window
    b += tallow(1440, 648, 1.1)
    return b

#!/usr/bin/env python3
"""Cathedral Folk, block 1 (I.1-I.4): the illustrations WITHOUT people (art_1.py imports this module as HK)."""
from leskov_common import *
import math

CREAM_W = "#f4f0e4"


def b1h_star(x, y, r, col):
    pts = []
    for i in range(10):
        rad = r if i % 2 == 0 else r * .45
        a = -math.pi / 2 + i * math.pi / 5
        pts.append(f"{x + rad * math.cos(a):.1f} {y + rad * math.sin(a):.1f}")
    return path("M" + " L".join(pts) + " Z", col)


def b1h_skyline(seed, base, amp, col, step=30):
    """Ragged line of far forest or roofs, filled down to the bottom of the picture."""
    r = R(seed)
    d = f"M0 {H} L0 {base}"
    for x in range(step, W + step, step):
        d += f" L{x} {base - r.uniform(0, amp):.0f}"
    return path(d + f" L{W} {H} Z", col)


def b1h_knob(cx, cy, r):
    """A big gold knob engraved with an all-seeing eye in rays, ringed by a dotted border."""
    b = circ(cx + 14, cy + 18, r, "#000", op(.35))
    b += circ(cx, cy, r, "#8a5e16") + circ(cx, cy, r - 12, "#c99630") + circ(cx, cy, r - 26, "#e6bc52")
    b += circ(cx, cy, r - 44, "none", 'stroke="#8a5c14" stroke-width="4" stroke-dasharray="8 10"')
    for i in range(32):
        a = 2 * math.pi * i / 32
        rad = r - 20
        b += circ(cx + rad * math.cos(a), cy + rad * math.sin(a), 6 if i % 2 == 0 else 3.5, "#7a4e10")
    for i in range(16):
        a = 2 * math.pi * i / 16
        b += line(cx + r * .6 * math.cos(a), cy + r * .6 * math.sin(a), cx + r * .8 * math.cos(a), cy + r * .8 * math.sin(a), "#b07a20", 7)
    b += path(f"M{cx:.0f} {cy - r * .5:.0f} L{cx + r * .44:.0f} {cy + r * .32:.0f} L{cx - r * .44:.0f} {cy + r * .32:.0f} Z", "none", "#5a3a08", 8)
    b += ell(cx, cy, r * .2, r * .13, "#fff4c8") + circ(cx, cy, r * .07, "#3a2408")
    b += circ(cx - r * .32, cy - r * .34, r * .3, "#fff4c8", op(.75))
    return b


# ---------------------------------------------------------------- I.2: the blue house on the Turitsa
def blue_house():
    b = vgrad(0, 0, W, 560, "#a9c9e6", "#ecd6d2", "#f8e0bc")
    b += glow(1180, 330, 520, "#fff4d8", .6) + clouds(7, 4, 70, 220, "#fff6f0", .55)
    # far bank with the white five-domed cathedral and its bell tower
    b += path("M520 548 C760 470 1000 500 1200 482 C1380 466 1520 478 1600 470 L1600 566 L520 566 Z", "#8aa674")
    b += rect(1040, 456, 340, 96, CREAM_W) + "".join(rect(x, 490, 14, 26, "#8a9ab0", 6) for x in range(1060, 1380, 46))
    for cx, by, rx, ry, col in ((1080, 456, 34, 52, "#3f8a5a"), (1150, 456, 42, 70, "#3f8a5a"), (1230, 456, 50, 88, "#2f7a4e"),
                                (1310, 456, 40, 64, "#3f8a5a"), (1362, 456, 30, 38, "#2f7a4e")):
        b += path(f"M{cx - rx} {by} A{rx} {ry} 0 0 1 {cx + rx} {by} Z", col)
        b += rect(cx - rx, by - 6, 2 * rx, 8, "#e8e0cc") + line(cx, by - ry, cx, by - ry - 22, "#d8b048", 4) + circ(cx, by - ry - 24, 5, "#d8b048")
    b += rect(1418, 330, 52, 222, CREAM_W) + rect(1430, 362, 28, 42, "#8a9ab0", 14) + path("M1414 332 L1444 262 L1478 332 Z", "#c9a040") + circ(1444, 258, 6, "#d8b048")
    b += rect(986, 506, 74, 46, "#e8e0d0") + path("M976 508 L1023 470 L1070 508 Z", "#8a6a4a")
    b += rect(1492, 500, 84, 52, "#e0d6c4") + path("M1482 502 L1534 462 L1586 502 Z", "#6a6258")
    b += tree(950, 552, 250, leaf=("#9ab878", "#84a868", "#aac888"), seed=3) + tree(1572, 548, 210, leaf=("#9ab878", "#84a868", "#aac888"), seed=5)
    # the river, reflecting the sky and the cathedral
    b += path("M0 560 C420 540 900 584 1600 556 L1600 690 C1100 706 520 660 0 690 Z", "#8fbcd8")
    b += path("M0 600 C420 582 900 620 1600 596 L1600 690 C1100 706 520 660 0 690 Z", "#6f9fc2", None, 0, op(.5))
    b += rect(1040, 566, 340, 20, CREAM_W, 0, op(.35)) + rect(1418, 566, 52, 30, CREAM_W, 0, op(.3))
    b += "".join(line(60 + i * 130, 600 + (i * 23) % 40, 150 + i * 130, 600 + (i * 23) % 40, "#fff4e0", 4, op(.6)) for i in range(12))
    # near bank with the light-blue house
    b += grass(690, ("#90b46c", "#4e7a3a"), 12, 60)
    b += rect(380, 620, 360, 170, "#8fb6d6") + "".join(line(x, 620, x, 790, "#6f98ba", 2, op(.35)) for x in range(404, 740, 24))
    b += path("M352 630 L560 470 L768 630 Z", "#6e6058") + line(352, 630, 768, 630, "#4a3e38", 8)
    b += rect(540, 530, 40, 44, "#f6f0e0", 4) + rect(548, 538, 24, 28, "#2a3a5a")
    wy = 668
    for x, casing in ((412, "#fdfbf4"), (528, "#c8402e"), (644, "#f2c040")):
        b += rect(x - 9, wy - 9, 74, 92, casing, 6) + rect(x, wy, 56, 74, "#cfe6f0")
        b += line(x + 28, wy, x + 28, wy + 74, "#fdfbf4", 3) + line(x, wy + 36, x + 56, wy + 36, "#fdfbf4", 3)
        b += rect(x - 22, wy, 12, 74, "#4f8a4a") + rect(x + 66, wy, 12, 74, "#4f8a4a")
        for k, sc in enumerate(("#e0463a", "#f0c040", "#ffffff", "#4a8ad0")):
            sx = x - 8 + k * 16
            b += b1h_star(sx, wy - 24, 6, sc) if k % 2 == 0 else rect(sx - 4, wy - 28, 8, 8, sc)
    b += rect(486, 742, 130, 12, "#6a5040", 3) + rect(486, 754, 130, 6, "#4a3228")
    b += rect(220, 764, 700, 6, CREAM_W) + rect(220, 780, 700, 6, CREAM_W)
    b += "".join(rect(x, 752, 8, 44, CREAM_W) for x in range(220, 920, 18))
    for x, y in ((330, 760), (300, 780), (910, 760), (940, 790)):
        b += circ(x, y, 14, "#9a6ab8") + circ(x + 10, y - 8, 11, "#b888c8") + circ(x - 8, y - 10, 10, "#c8a0d8") + ell(x + 6, y + 8, 12, 6, "#5a8a40")
    b += spots(5, 40, 800, 890, ["#f0d860", "#f4a0b0", "#ffffff", "#f0a050"], 2, 4)
    return b


# ---------------------------------------------------------------- I.2: Akhilla's Cossack cottage
def akhilla_cottage():
    b = vgrad(0, 0, W, 640, "#f0ebdc", "#cdc4ae")
    b += "".join(ell(x, y, rx, ry, "#ffffff", op(.2)) for x, y, rx, ry in ((220, 200, 90, 40), (700, 120, 130, 50), (1000, 420, 90, 30), (420, 520, 60, 22)))
    b += rect(0, 0, W, 640, "#2a2218", 0, op(.14))
    # the small window at right, and its light falling on the floor
    b += rect(1376, 136, 156, 170, "#5a4a3a", 4) + vgrad(1392, 152, 124, 138, "#e4ecf0", "#a8b4b8")
    b += line(1454, 152, 1454, 290, "#5a4a3a", 7) + line(1392, 222, 1516, 222, "#5a4a3a", 7)
    b += path("M1392 306 L1516 306 L1280 900 L980 900 Z", "#fff6dc", None, 0, op(.12))
    # earthen floor
    b += vgrad(0, 640, W, 260, "#8a6a4a", "#3e2c1c")
    b += "".join(line(x, 640, x - 220, 900, "#2a1e14", 3, op(.45)) for x in range(-200, W + 300, 170))
    b += line(0, 700, W, 706, "#2a1e14", 3, op(.4)) + line(0, 790, W, 800, "#2a1e14", 3, op(.4))
    b += ell(1140, 820, 260, 40, "#fff4d0", op(.22))
    # the shelf in the upper-right corner: icon, willow twig, prayer-book, red lamp
    b += glow(1250, 120, 240, "#ffb860", .4)
    b += rect(1120, 112, 280, 12, "#6a4a2a", 3) + rect(1130, 124, 10, 16, "#5a3e22") + rect(1370, 124, 10, 16, "#5a3e22")
    b += path("M1268 112 Q1258 78 1276 44", "none", "#7a9a5a", 4) + ell(1262, 80, 14, 6, "#8aaa68") + ell(1276, 58, 12, 5, "#8aaa68")
    b += rect(1190, 40, 58, 72, "#5a3a20", 4) + rect(1198, 48, 42, 56, "#c89050", 2) + circ(1219, 58, 12, "#e8c060", op(.8)) + ell(1219, 76, 14, 20, "#e0a868")
    b += rect(1300, 84, 36, 28, "#6a2a2a", 3) + line(1302, 84, 1334, 84, "#c8a040", 3)
    b += circ(1350, 96, 8, "#d83a2a") + glow(1350, 96, 46, "#ff6a40", .6)
    # the stringless guitar, the lasso, the whip, two bridles on the wall
    b += rect(294, 80, 14, 220, "#5a3e24", 3) + rect(288, 74, 26, 26, "#4a3018", 3)
    b += "".join(line(294, 120 + i * 26, 308, 120 + i * 26, "#2a1a10", 2) for i in range(7))
    b += ell(301, 330, 66, 50, "#a8733c") + ell(301, 382, 82, 62, "#a8733c") + circ(301, 366, 20, "#3a2214") + rect(276, 408, 50, 8, "#3a2214", 2)
    b += "".join(ell(1050, 170 + k * 10, 58 - k * 5, 24 - k * 3, "none", 'stroke="#c8b890" stroke-width="7"') for k in range(4))
    b += path("M1104 232 q26 22 8 46", "none", "#8a8070", 6) + circ(1112, 282, 7, "#8a8070")
    b += path("M860 120 C888 180 846 240 878 300 C892 332 866 352 884 370", "none", "#2a1e14", 9) + rect(852, 100, 22, 30, "#3a2a1a", 6)
    for bx in (560, 640):
        b += path(f"M{bx} 120 C{bx - 12} 180 {bx + 14} 230 {bx} 300", "none", "#5a3a20", 7) + circ(bx, 304, 12, "#b8402c")
        b += "".join(line(bx, 316, bx + dx, 336, "#b8402c", 3) for dx in (-8, 0, 8))
    # the sofa with a latticed back, felt cover, embossed saddle-bow
    b += rect(380, 330, 600, 230, "#8a6a3e", 10)
    b += "".join(line(x, 340, x + 50, 550, "#6a4a26", 6) for x in range(396, 930, 60)) + "".join(line(x + 50, 340, x, 550, "#6a4a26", 6) for x in range(396, 930, 60))
    b += rect(392, 440, 576, 110, "#f2efe6", 6) + rect(370, 540, 620, 64, "#f2efe6", 12) + rect(370, 596, 620, 10, "#c8bfa8", 4)
    b += path("M372 560 C340 490 350 404 402 392 C436 386 452 420 432 442 C420 462 414 500 432 540 Z", "#b08a4a")
    b += circ(398, 430, 8, "#e8c880") + circ(420, 478, 6, "#e8c880") + circ(392, 500, 6, "#e8c880") + path("M388 452 Q400 470 414 460", "none", "#e8c880", 3)
    b += rect(760, 470, 110, 50, "#c8bfa8", 10) + ell(812, 494, 24, 14, "#8a7a4a", op(.4))
    b += rect(384, 606, 24, 56, "#4a2e1c") + rect(960, 606, 24, 56, "#4a2e1c")
    # the plain white lime-wood table in front
    b += rect(560, 700, 340, 14, "#f6f0dc", 4) + rect(576, 714, 14, 150, "#e6dcc0") + rect(870, 714, 14, 150, "#e6dcc0") + line(583, 800, 877, 800, "#e6dcc0", 8)
    # the big black boots by the sofa
    for bx in (96, 186):
        b += rect(bx, 600, 60, 150, "#1c1816", 10) + rect(bx - 14, 738, 90, 36, "#0c0a0a", 12) + rect(bx, 600, 60, 14, "#2c2622", 6)
    return b


# ---------------------------------------------------------------- I.4 (chapter 59): the two sticks with the eye
def knob_eye():
    b = vgrad(0, 0, W, H, "#3c2618", "#1a0e08")
    for x in range(-60, W, 280):
        b += rect(x, 40, 230, 620, "#2c1a10", 12, op(.55)) + rect(x + 14, 56, 202, 588, "#3a2416", 8, op(.4))
    b += glow(1320, 180, 620, "#ffd27a", .38)
    # the dark-green cloth on the table
    b += vgrad(0, 540, W, 360, "#2a4a32", "#122418")
    b += "".join(path(f"M{x} {560 + (i * 40) % 80} Q{x + 120} {580 + (i * 25) % 50} {x + 260} {560 + (i * 40) % 80}", "none", "#0e1c12", 10, op(.45)) for i, x in enumerate(range(-100, W, 280)))
    b += line(0, 542, W, 536, "#5a7a60", 5, op(.6))
    b += line(120, 930, 1120, 330, "#000", 46, op(.3)) + line(1480, 930, 480, 330, "#000", 46, op(.3))
    # the two crossed sticks
    b += line(150, 900, 1130, 300, "#2a160a", 40) + line(170, 880, 1110, 318, "#8a5a34", 6, op(.6))
    b += line(1450, 900, 470, 300, "#2a160a", 40) + line(1430, 880, 490, 318, "#8a5a34", 6, op(.6))
    b += b1h_knob(1130, 300, 170) + b1h_knob(470, 300, 170)
    # a corner of the tea-cup and saucer
    b += cup(1420, 820, 3.2)
    return b


# ---------------------------------------------------------------- I.4 (chapter 1): the bridge at night
def bridge_night():
    b = vgrad(0, 0, W, 560, "#0a1234", "#26356c", "#7a6a98")
    b += spots(21, 70, 0, 330, ["#f4efe0", "#e8e8ff"], 1, 2.6)
    b += glow(330, 150, 330, "#fff0c8", .45) + circ(330, 150, 58, "#fff4d8")
    b += b1h_skyline(9, 500, 50, "#1c2648", 26)
    b += ell(1100, 520, 700, 50, "#e0a070", op(.22))
    # the high hill on the left: the cathedral and the belfry in the moonlight
    b += path("M-20 540 C100 420 250 360 360 360 C460 360 560 420 640 500 C600 530 520 540 440 556 C300 580 150 600 -20 620 Z", "#18233e")
    b += glow(340, 300, 200, "#e8eeff", .25)
    b += rect(196, 260, 36, 130, "#b8c4e0") + path("M192 262 L214 210 L236 262 Z", "#c8d4f0")
    b += rect(230, 300, 240, 90, "#b8c4e0") + path("M270 300 A50 46 0 0 1 370 300 Z", "#c8d4f0") + line(320, 254, 320, 220, "#e8eeff", 4) + line(306, 236, 334, 236, "#e8eeff", 4)
    b += rect(440, 210, 46, 180, "#b8c4e0") + path("M436 212 L463 140 L490 212 Z", "#c8d4f0") + line(463, 140, 463, 112, "#e8eeff", 3)
    b += "".join(rect(x, y, 14, 18, "#ffd070") for x, y in ((250, 320), (290, 320), (330, 320), (250, 350), (330, 350), (460, 250), (460, 290)))
    # small dark houses on the slope, with lit windows
    for x in range(40, 440, 70):
        base = 620 - (x + 20) * .13
        b += rect(x, base - 40, 46, 40, "#0e1628") + path(f"M{x - 6} {base - 38:.0f} L{x + 23} {base - 60:.0f} L{x + 52} {base - 38:.0f} Z", "#0e1628")
        b += rect(x + 16, base - 28, 10, 10, "#ffd070")
    # low Zarechye roofs in the warm haze on the right
    for x, hgt in ((980, 40), (1060, 56), (1150, 34), (1240, 50), (1330, 42), (1420, 60), (1500, 36)):
        b += rect(x, 520 - hgt, 60, hgt, "#241e34") + path(f"M{x - 6} {520 - hgt} L{x + 30} {506 - hgt} L{x + 66} {520 - hgt} Z", "#2a2238")
        b += rect(x + 22, 532 - hgt, 10, 10, "#ffb860", 0, op(.8))
    # the river
    b += vgrad(0, 530, W, 370, "#243a6a", "#081228")
    b += "".join(line(20 + (i * 53) % 1500, 560 + i * 9, 60 + (i * 53) % 1500, 560 + i * 9, "#c8d8f0", 2, op(.15)) for i in range(40))
    b += glow(330, 700, 260, "#f4efe0", .16) + "".join(line(300 + (i * 37) % 70, 560 + i * 12, 360 - (i * 37) % 70, 560 + i * 12, "#f4efe0", 3, op(.35)) for i in range(18))
    # the island with the melon garden and the tiny hut
    b += ell(1200, 700, 170, 26, "#1c2c2e") + ell(1200, 694, 150, 16, "#2e4a3a", op(.9))
    b += "".join(line(1080 + i * 40, 692, 1090 + i * 40, 704, "#4a6a4a", 3) for i in range(6))
    b += rect(1222, 664, 36, 26, "#241e30") + path("M1216 664 L1240 646 L1264 664 Z", "#2a2238") + rect(1230, 672, 12, 10, "#7aa8ff") + glow(1236, 677, 46, "#7aa8ff", .55)
    # the pontoon bridge: planks from the right foreground to the left bank, rails and lamps
    b += path("M1600 880 L420 606 L420 626 L1600 912 Z", "#4a3828")
    for i in range(16):
        t = i / 15
        x = 1600 + (420 - 1600) * t
        y = 880 + (606 - 880) * t
        b += line(x, y, x, y + 32 - 12 * t, "#2a1e16", 3)
    b += line(1600, 812, 420, 566, "#5a4232", 12) + line(1600, 850, 420, 596, "#5a4232", 6)
    for i in range(9):
        t = i / 8
        x = 1600 + (420 - 1600) * t
        yd = 880 + (606 - 880) * t
        yr = 812 + (566 - 812) * t
        b += line(x, yd, x, yr, "#5a4232", 9)
        b += circ(x, yr - 8, 9, "#ffd070") + glow(x, yr - 8, 90, "#ffc060", .6)
    b += "".join(line(x0, y0, x0 + 80, y0 + 4, "#8ab0e0", 3, op(.15)) for x0, y0 in ((60, 860), (700, 880), (1200, 890), (300, 800)))
    return b


# ---------------------------------------------------------------- I.4 (chapter 7): the bed made up for the night
def bed_made():
    b = vgrad(0, 0, W, 640, "#2c2a42", "#4a4660")
    b += "".join(line(x, 0, x, 640, "#5a5674", 3, op(.4)) for x in range(20, W, 90))
    # the window at right with the moon and the strip of moonlight
    b += rect(1170, 110, 240, 260, "#2a1e16", 6) + vgrad(1186, 126, 208, 228, "#0c1640", "#2e3c7a")
    b += circ(1300, 190, 24, "#f4efe0") + glow(1300, 190, 60, "#e8eeff", .4)
    b += line(1306, 126, 1306, 354, "#2a1e16", 10) + line(1186, 240, 1394, 240, "#2a1e16", 10)
    b += rect(1160, 360, 260, 14, "#4a3424", 4)
    # parquet with the moonlight strip
    b += vgrad(0, 640, W, 260, "#7a4e2a", "#3a2214")
    b += "".join(line(x, 640, x - 180, 900, "#2a1810", 3, op(.4)) for x in range(-100, W + 200, 110))
    b += "".join(line(0, y, W, y + 6, "#2a1810", 2, op(.3)) for y in range(700, 900, 56))
    b += path("M1190 380 L1380 380 L1460 900 L1080 900 Z", "#c8d4f0", None, 0, op(.14))
    # the chest of drawers with a burning candle, far left
    b += rect(30, 440, 170, 200, "#8a5a32", 6) + rect(26, 432, 178, 16, "#a06c3c", 4)
    for y in (500, 560):
        b += line(40, y, 190, y, "#5a3418", 3)
    b += circ(80, 520, 6, "#d8a840") + circ(145, 520, 6, "#d8a840") + circ(80, 580, 6, "#d8a840") + circ(145, 580, 6, "#d8a840")
    b += candle(118, 430, 1.1)
    # the heavy oval table at the head, with the candle (unlit), water, sugar and bell
    b += rect(282, 540, 36, 120, "#7a4e2a", 6) + ell(300, 662, 84, 18, "#6a4424") + ell(300, 520, 124, 28, "#c89a60") + ell(300, 516, 110, 20, "#d8aa70", op(.6))
    b += rect(254, 470, 12, 46, "#f4efe2", 2) + line(260, 470, 260, 462, "#2a1e16", 2)
    b += path("M318 500 L322 472 L340 472 L344 500 Z", "#9ac8e8", None, 0, op(.8))
    b += ell(236, 512, 26, 8, "#f6f0e4") + "".join(circ(236 + dx, 509, 2.5, "#ffffff") for dx in (-12, -2, 8))
    b += path("M372 514 Q372 492 382 488 Q392 492 392 514 Z", "#d8a840") + circ(382, 486, 3, "#d8a840") + line(360, 514, 404, 514, "#b08a30", 3)
    # the sofa of light Karelian birch made up as a bed
    b += rect(372, 400, 640, 172, "#dcb880", 16)
    b += "".join(line(x, 410, x + 140, 560, "#c89a60", 2, op(.6)) for x in range(400, 1000, 70))
    b += rect(352, 430, 66, 160, "#d4ac72", 18) + rect(958, 430, 66, 160, "#d4ac72", 18)
    b += rect(380, 520, 620, 60, "#e4c48c", 6) + rect(392, 580, 20, 60, "#8a5a32") + rect(980, 580, 20, 60, "#8a5a32")
    b += rect(410, 510, 580, 36, "#f6f2e8", 6) + path("M410 530 Q440 560 478 546 L478 600 L410 600 Z", "#f6f2e8")
    b += rect(560, 430, 110, 52, "#e6dcc8", 18)
    b += rect(410, 420, 92, 70, "#ffffff", 24) + rect(440, 396, 96, 66, "#fbf9f2", 24)
    b += rect(610, 462, 200, 52, "#ecc848", 6) + "".join(line(x, 462, x, 514, "#c49a2c", 2) for x in range(630, 810, 24))
    b += path("M700 462 L810 462 L820 438 L708 438 Z", "#f0d060")
    # the armchair at the foot, with the dressing-gown and the crimson handkerchief
    b += rect(1060, 430, 110, 100, "#dcb880", 14) + rect(1050, 500, 130, 70, "#e4c48c", 8)
    b += rect(1050, 560, 16, 50, "#8a5a32") + rect(1164, 560, 16, 50, "#8a5a32")
    b += path("M1066 470 Q1116 440 1166 470 L1172 592 L1058 592 Z", "#f8f6ef") + line(1116, 452, 1116, 580, "#d8d4c8", 3) + line(1090, 500, 1088, 580, "#e6e2d6", 3)
    b += path("M1080 466 L1140 452 L1152 490 L1096 512 Z", "#a8202e") + line(1100, 480, 1140, 470, "#7a1420", 2)
    # the icon in the upper-right corner with its small red lamp
    b += rect(1440, 70, 92, 120, "#8a6a2a", 6) + rect(1456, 86, 60, 88, "#3a2a20", 4) + ell(1486, 124, 20, 26, "#d8a070")
    b += path("M1466 100 Q1486 84 1506 100", "none", "#e8c060", 4)
    b += circ(1486, 214, 8, "#d83030") + glow(1486, 214, 90, "#ff5040", .55)
    return b

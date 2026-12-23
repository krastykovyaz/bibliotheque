#!/usr/bin/env python3
"""Cathedral Folk, block 7: the no-people pictures (flat colour, 1600x900). Each function returns the svg body string."""
from leskov_common import *


def birch(x, base, h, seed=1):
    b = rect(x - 7, base - h, 14, h, "#eeeadc")
    b += "".join(line(x - 3, base - h * k, x + 3, base - h * k - 14, "#5a5a50", 3) for k in (.2, .45, .7))
    b += ell(x, base - h - 10, 48, 70, "#8ab05a") + ell(x - 22, base - h + 44, 30, 42, "#7aa048") + ell(x + 26, base - h + 52, 26, 38, "#9ac064")
    return b


def willow(x, base, h=180, seed=1):
    b = rect(x - 7, base - h * .6, 14, h * .6, "#5a4a30") + ell(x, base - h * .72, 64, 42, "#7a9a58")
    for i in range(12):
        dx = -56 + i * 10
        b += path(f"M{x + dx} {base - h * .7:.0f} Q{x + dx * 1.1:.0f} {base - h * .2:.0f} {x + dx * 1.3:.0f} {base - h * .02:.0f}", "none", "#6a8a48", 3)
    return b


def goose(x, y, s=1.0):
    b = ell(0, 0, 26, 13, "#f4f2ea") + path("M16 -6 Q28 -30 24 -42 L34 -42 Q38 -14 26 0 Z", "#f4f2ea")
    b += ell(30, -44, 7, 5, "#f4f2ea") + path("M36 -46 L48 -43 L36 -40 Z", "#e89040") + line(-6, 10, -6, 22, "#e89040", 3) + line(6, 10, 6, 22, "#e89040", 3)
    return g(b, x, y, s)


def prayer_table():
    """Church interior: whitewashed pillar with a printed board, icon with a red lamp, a plain bench, slanting window light."""
    b = wall("#e8dcc4", "#dccfb2", "#7a4a2a", 640)
    b += rect(0, 0, W, 60, "#5a4028") + "".join(rect(x, 60, 30, 40, "#6a4e32") for x in range(0, W, 240))
    # window and the slanting light across the wall and floor
    b += window(90, 90, 240, 250, ("#fbf6e6", "#eee6cc"), rain=False, seed=3, curtain=None, garden=False)
    b += path("M90 362 L330 362 L720 900 L60 900 Z", "#fff4c8", None, 0, op(".22"))
    b += ell(420, 770, 250, 56, "#f6d890", op(".55"))
    # whitewashed pillar with the printed board in a gilded frame
    b += rect(980, 60, 170, 580, "#f2ead8") + rect(1120, 60, 30, 580, "#d8ccb0") + rect(966, 40, 198, 30, "#e4dac0") + rect(966, 620, 198, 40, "#e4dac0")
    b += rect(1020, 180, 120, 230, "#c79a4a", 6) + rect(1032, 192, 96, 206, "#f6f0dc", 2)
    b += "".join(line(1046, 214 + i * 16, 1114 - (i % 3) * 12, 214 + i * 16, "#9a9488", 2) for i in range(12))
    # icon on the right wall with a small shelf
    b += rect(1250, 230, 170, 210, "#c79a4a", 6) + rect(1266, 246, 138, 178, "#5a3a2a")
    b += circ(1335, 300, 40, "#e8c060") + ell(1335, 310, 18, 22, "#c08a6a") + path("M1305 296 Q1335 255 1365 296 Q1350 280 1335 282 Q1320 280 1305 296 Z", "#2a1a10")
    b += path("M1290 420 C1295 360 1315 340 1335 340 C1355 340 1375 360 1380 420 Z", "#8a2a2a")
    b += rect(1236, 440, 198, 12, "#5a3a22")
    # hanging red lamp in front of the icon
    b += line(1334, 60, 1334, 476, "#6a5a3a", 3) + glow(1334, 490, 170, "#ff4a30", .7) + circ(1334, 490, 14, "#e0302a") + rect(1318, 500, 32, 10, "#8a6a30", 3)
    # plain dark bench with a high back
    b += rect(250, 486, 500, 16, "#4a2e1c", 6) + rect(248, 486, 14, 150, "#3a2216") + rect(738, 486, 14, 150, "#3a2216")
    b += rect(260, 610, 480, 24, "#4a2e1c", 4) + rect(280, 634, 22, 140, "#3a2216") + rect(698, 634, 22, 140, "#3a2216")
    # folded cloth and a brass candlestick on the bench
    b += path("M360 596 L460 590 L470 606 L366 612 Z", "#b04a3a") + path("M366 612 L470 606 L474 614 L368 620 Z", "#8a3a2a")
    b += ell(560, 608, 26, 8, "#b8802e") + rect(552, 596, 16, 14, "#c8903a") + rect(553, 540, 14, 60, "#f4efe2") + circ(560, 532, 5, "#ffd04a") + glow(560, 530, 70, "#ffd27a", .55)
    b += ell(560, 608, 26, 8, "#b8802e")
    # dust motes in the light
    b += spots(7, 26, 150, 600, ["#fff8d8"], 2, 4)
    return b


def old_church():
    """Evening village: the old dismantled wooden church on the left, the new stone church with scaffolding on the right."""
    b = vgrad(0, 0, W, 620, "#a8c8e4", "#f2c8a0", "#f8d8a8") + glow(170, 430, 300, "#ffe4a0", .8) + circ(170, 430, 46, "#fff0b0")
    b += clouds(12, 3, 60, 200, "#fff4e8", .6)
    b += hill(560, "#9aaa78", 41, 14) + tree(700, 600, 160, seed=3, leaf=("#6a8a50", "#7a9a5a", "#5a7a44"))
    b += vgrad(0, 600, W, 300, "#8aa458", "#4a6a34") + tufts(42, 620, 900, 60, "#a8c070")
    b += path("M560 900 L860 640 L940 640 L1180 900 Z", "#cbb68e")
    # old wooden church at left, half dismantled
    b += rect(150, 500, 230, 170, "#4f4c48") + "".join(line(150 + i * 22, 500, 150 + i * 22, 670, "#3a3733", 3) for i in range(1, 11))
    b += path("M130 510 L235 380 L300 384 L300 508 Z", "#3c3a38") + "".join(line(160, 420 + k * 22, 290, 420 + k * 22, "#5a5854", 3) for k in range(4))
    b += line(300, 384, 370, 460, "#7a6a50", 6) + line(330, 420, 392, 470, "#7a6a50", 6) + line(268, 384, 250, 412, "#7a6a50", 5)
    b += rect(229, 316, 6, 56, "#2a2420") + rect(218, 332, 28, 6, "#2a2420")
    b += rect(190, 560, 46, 60, "#1e1c1a")
    for x, y in ((420, 668), (462, 668), (504, 668), (441, 636), (483, 636)):
        b += rect(x, y, 90, 26, "#9a8a70" if (x + y) % 2 else "#7a6a54", 12)
    # ladder and axes
    b += line(430, 660, 470, 540, "#8a6a40", 7) + line(462, 660, 500, 540, "#8a6a40", 7)
    b += "".join(line(430 + 40 * t, 660 - 120 * t, 462 + 38 * t, 660 - 120 * t, "#8a6a40", 4) for t in (.2, .45, .7))
    b += line(540, 668, 570, 612, "#6a4a2a", 6) + path("M566 616 L598 600 L594 622 L570 630 Z", "#a0a6ae")
    # new stone church on scaffolding at right
    b += rect(980, 430, 300, 240, "#f4f0e4") + rect(1230, 430, 50, 240, "#dcd6c6")
    b += rect(1030, 380, 190, 56, "#eeeadc") + path("M1030 380 C1030 300 1080 270 1125 270 C1170 270 1220 300 1220 380 Z", "#4a9a6a")
    b += rect(1120, 200, 8, 74, "#e8c060") + rect(1106, 218, 36, 7, "#e8c060") + circ(1124, 202, 7, "#fff6c0")
    for x in (1010, 1080, 1150):
        b += rect(x, 466, 26, 56, "#4a5e66") + ell(x + 13, 466, 13, 10, "#4a5e66")
    b += rect(1104, 600, 40, 70, "#5a4a3a") + path("M1104 600 Q1124 580 1144 600", "#5a4a3a")
    for x in (965, 1275):
        b += line(x, 320, x, 680, "#8a6a40", 8)
    b += rect(960, 520, 330, 10, "#9a7a4a") + rect(960, 600, 330, 10, "#9a7a4a") + rect(960, 430, 330, 10, "#9a7a4a")
    for i in range(10):
        b += rect(1320 + (i % 4) * 26, 652 - (i // 4) * 18, 24, 16, "#a8583a", 2)
    b += rect(1420, 640, 130, 44, "#c8c0a8", 4) + rect(1420, 640, 130, 10, "#e0d8c4", 4)
    # birches
    b += birch(640, 680, 420, 1) + birch(560, 690, 360, 2) + birch(1500, 690, 440, 3)
    return b


def dust_on_hill():
    """Hot afternoon: a dust cloud rolls down the road from the hill toward the bridge; the town beyond the river."""
    b = vgrad(0, 0, W, 560, "#8cc0e6", "#d8ecf2") + glow(720, 130, 320, "#fff6d0", .5) + clouds(7, 3, 40, 170, "#ffffff", .5)
    b += hill(540, "#b8c48a", 51, 12)
    # town beyond the river
    b += house(70, 700, .32, "#d8c8a8", "#a04a3a") + house(190, 700, .28, "#c8c4b8", "#5a6066") + house(300, 700, .3, "#e0d2b0", "#a04a3a")
    b += rect(380, 560, 70, 140, "#f6f2e6") + path("M378 562 C378 510 402 486 415 470 C430 486 452 510 452 562 Z", "#3f9a64") + rect(408, 430, 28, 60, "#f6f2e6")
    b += path("M404 436 L422 396 L440 436 Z", "#3f9a64") + line(422, 396, 422, 372, "#e8c060", 3) + rect(418, 380, 9, 3, "#e8c060")
    b += tree(600, 700, 150, seed=3, leaf=("#4a6a3a", "#5a7a48", "#3a5a30"))
    # the big green hill and the road
    b += path("M760 300 C960 262 1300 250 1600 270 L1600 640 C1420 610 1240 560 1100 610 C980 652 880 730 740 770 C620 806 540 840 420 900 L300 900 C440 760 540 420 760 300 Z", "#86a656")
    b += path("M1280 300 C1140 420 1080 520 980 590 C880 660 740 690 640 730 L520 772", "none", "#d8c49a", 26)
    b += "".join(circ(x, y, 3, "#a8864a", op(".6")) for x, y in ((1200, 360), (1120, 440), (1020, 520), (930, 600), (820, 660)))
    # the river and the bridge
    b += path("M0 770 C300 750 520 790 760 770 C1000 750 1300 780 1600 760 L1600 830 C1300 810 1000 830 760 840 C520 850 300 820 0 840 Z", "#4f7c98")
    b += "".join(line(x, 800 + (x % 3) * 12, x + 60, 800 + (x % 3) * 12, "#9ac4d8", 3, op(".5")) for x in range(900, 1600, 130))
    b += rect(60, 772, 400, 14, "#8a6a40", 4) + line(60, 744, 460, 744, "#6a4a2a", 6)
    b += "".join(rect(x, 744, 8, 30, "#6a4a2a") for x in range(70, 460, 40)) + rect(120, 786, 20, 50, "#5a4026") + rect(340, 786, 20, 50, "#5a4026")
    # willows along the bank
    b += willow(40, 800, 230, 1) + willow(600, 780, 190, 2)
    # the troika: horses and a carriage top, half hidden in the dust
    b += path("M930 540 Q950 500 1000 500 L1030 540 L1010 560 L940 560 Z", "#2a2018")
    b += horse(1000, 600, .42, -1, "#2a1c14") + horse(920, 640, .42, -1, "#2a1c14") + horse(840, 676, .40, -1, "#2a1c14")
    b += ell(1060, 520, 120, 70, "#e8c060", op(".5")) + ell(960, 600, 140, 78, "#e4b458", op(".55")) + ell(850, 650, 120, 64, "#dcaa4c", op(".5"))
    b += ell(740, 700, 90, 50, "#d4a444", op(".45")) + "".join(circ(x, y, r, "#e8c060", op(".5")) for x, y, r in ((1140, 470, 34), (1000, 470, 40), (900, 560, 30), (790, 620, 26)))
    # near bank
    b += vgrad(0, 840, W, 60, "#6a8a40", "#3a5a28") + tufts(44, 840, 900, 30, "#8aaa5a")
    return b


def bizyukin_house():
    """Bright noon in a provincial town: the pale green house with a porch, the gate, the poplar, the lilac and the geese."""
    b = vgrad(0, 0, W, 640, "#7ab4e0", "#c8e4f0") + ell(1200, 130, 120, 36, "#ffffff", op(".7")) + ell(1290, 118, 90, 30, "#ffffff", op(".7")) + ell(1120, 100, 80, 24, "#ffffff", op(".6"))
    b += hill(470, "#9ab080", 61, 16) + tree(1010, 480, 220, seed=4, leaf=("#4a6a3a", "#5a7a48", "#3a5a30"))
    # the poplar and the lilac
    b += ell(150, 330, 46, 170, "#3a5e34") + ell(150, 300, 36, 140, "#4a7040") + rect(144, 470, 12, 190, "#4a3a2a")
    for x, y, r, c in ((250, 600, 34, "#9a6aa8"), (292, 590, 30, "#b088c0"), (320, 620, 36, "#9a6aa8"), (270, 630, 28, "#b088c0"), (300, 650, 26, "#7a9a58"), (340, 640, 22, "#b088c0")):
        b += circ(x, y, r, c)
    # the house with its tin roof
    b += rect(360, 400, 640, 240, "#b8d8b0") + "".join(line(372 + i * 46, 400, 372 + i * 46, 640, "#a4c8a0", 3) for i in range(14))
    b += path("M330 410 L680 250 L1030 410 Z", "#9aa4ac") + rect(320, 400, 720, 16, "#7a848c", 4) + line(680, 252, 680, 300, "#7a848c", 6)
    # window with a lace curtain (open) and a window with closed shutters
    b += rect(436, 466, 108, 100, "#f6f6f0", 4) + rect(446, 476, 88, 80, "#5a7a90") + path("M446 476 Q470 510 446 540 L446 476 Z", "#f8f4e8") + path("M534 476 Q510 510 534 540 L534 476 Z", "#f8f4e8")
    b += "".join(circ(462 + k * 14, 496 + (k % 2) * 14, 2.5, "#e8e0c8") for k in range(5))
    b += rect(800, 466, 108, 100, "#f6f6f0", 4) + rect(810, 476, 88, 80, "#8a9aa0") + rect(796, 470, 50, 96, "#4a7a5a") + rect(850, 470, 50, 96, "#4a7a5a")
    b += "".join(line(800, 484 + k * 12, 846, 484 + k * 12, "#3a5a44", 2) for k in range(6))
    # porch with two steps and the door
    b += rect(620, 500, 60, 140, "#6a4a2e") + path("M580 480 L655 440 L730 480 Z", "#9aa4ac") + rect(590, 480, 130, 12, "#7a848c", 3)
    b += rect(600, 492, 8, 150, "#f6f6f0") + rect(702, 492, 8, 150, "#f6f6f0")
    b += rect(586, 628, 140, 12, "#c8c0b0", 3) + rect(578, 640, 156, 12, "#b8b0a0", 3)
    # the street with ruts
    b += vgrad(0, 640, W, 260, "#e8d08a", "#c8aa64")
    b += "".join(path(f"M{x} {900} Q{x + 300} {700} {x + 620} 650", "none", "#b89a58", 6, op(".7")) for x in (420, 470))
    # fence, tall gate, hitching post
    b += "".join(rect(x, 560, 14, 100, "#8a6a4a") for x in range(1040, 1600, 22)) + rect(1040, 580, 560, 8, "#6a4a2e")
    b += rect(1180, 470, 120, 190, "#6a4a2e") + path("M1180 470 Q1240 430 1300 470 Z", "#6a4a2e")
    b += "".join(line(1190 + k * 24, 480, 1190 + k * 24, 660, "#4a3018", 3) for k in range(4)) + rect(1182, 540, 116, 8, "#4a3018")
    b += rect(1330, 560, 10, 100, "#4a3018") + rect(1310, 586, 50, 8, "#4a3018")
    # lilac and grass
    b += tufts(63, 650, 900, 60, "#b8c878") + goose(560, 746, 1.0) + goose(640, 760, .9) + goose(1000, 780, 1.1)
    return b


def stripped_study():
    """Bare study: pale rectangles on the wall where pictures came down, a plain table with ink blots, one chair, two worn sofas, sand and a spittoon."""
    b = wall("#8a9a8c", "#7e8e80", "#6a5a48", 650)
    b += rect(120, 150, 220, 170, "#b4c0b2") + rect(420, 170, 150, 120, "#aab6a8")
    b += circ(230, 150, 4, "#3a3a3a") + circ(495, 170, 4, "#3a3a3a") + circ(1000, 230, 4, "#3a3a3a")
    b += window(1100, 110, 300, 340, ("#c8ccc4", "#e4e8e0"), rain=False, seed=5, curtain=None, garden=False)
    b += path("M1100 470 L1400 470 L1500 740 L1000 740 Z", "#e8ece0", None, 0, op(".18"))
    # two worn sofas
    b += sofa(200, 660, 340, "#6e5a4a") + sofa(1340, 660, 320, "#7a6250")
    # the plain table with ink blots and papers, one chair
    b += table(700, 560, 240, 150, "#8a7a5a") + ell(660, 552, 8, 4, "#1a1a2a") + ell(724, 548, 6, 4, "#1a1a2a")
    b += paper_sheet(640, 556, 60, 44, -8) + paper_sheet(860, 700, 70, 50, 12) + paper_sheet(520, 690, 60, 40, -20)
    b += chair(1000, 690, 1.0, "#5a4632")
    # sand on the floor and a tipped brass spittoon
    b += ell(260, 820, 200, 30, "#d8c898", op(".7")) + spots(12, 120, 690, 900, ["#e0d0a0", "#c8b884"], 2, 4)
    b += ell(110, 850, 56, 34, "#c8a050", 'transform="rotate(-18 110 850)"') + ell(110, 850, 40, 12, "#e0c070", 'transform="rotate(-18 110 850)"')
    return b

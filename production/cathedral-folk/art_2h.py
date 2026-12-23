#!/usr/bin/env python3
"""Cathedral Folk, block 2, pictures without people (Haiku): the Consistory chancery, the wrecked chapel at Deevo, the ink-blot diary,
Plodomasovo on the Turitsa, the round room of the Plodomasov manor. Each function returns the svg body (artlib.svg wraps it)."""
from leskov_common import *
import math


def _bare_tree(x, base, h, seed=1, col="#3a2c22"):
    r = R(seed)
    top = base - h * .55
    out = line(x, base, x + r.uniform(-6, 6), top, col, max(5, h / 26))

    def branch(x0, y0, length, ang, depth):
        if depth == 0 or length < 8:
            return ""
        x1 = x0 + math.cos(ang) * length
        y1 = y0 + math.sin(ang) * length
        s = line(x0, y0, x1, y1, col, max(1.5, depth * 1.7))
        for da in (-.5, .42):
            s += branch(x1, y1, length * r.uniform(.6, .72), ang + da + r.uniform(-.12, .12), depth - 1)
        return s

    for k in range(5):
        out += branch(x, top, h * .3, -math.pi / 2 + (k - 2) * .42 + r.uniform(-.1, .1), 4)
    return out


def _birch(x, base, h, seed=1):
    r = R(seed)
    out = line(x, base, x + 5, base - h, "#e8e3d6", max(8, h / 28))
    for y in range(int(base - h * .9), base - 20, 36):
        out += rect(x + r.uniform(-3, 3), y, 7, 6, "#2a2420", 0, op(".7"))
    for _ in range(4):
        y = base - h * r.uniform(.45, .8)
        out += line(x + 3, y, x + r.uniform(-50, 50), y - r.uniform(30, 70), "#e8e3d6", 5)
    for _ in range(9):
        out += ell(x + r.uniform(-60, 60), base - h + r.uniform(-10, h * .35), r.uniform(16, 28), r.uniform(10, 18),
                   r.choice(("#a8d088", "#8cbc6c", "#c4e29a")), op(".85"))
    return out


def _ladder(x0, y0, x1, y1):
    out = line(x0 - 18, y0, x1 - 11, y1, "#9a7a4a", 9) + line(x0 + 18, y0, x1 + 11, y1, "#9a7a4a", 9)
    for i in range(1, 9):
        t = i / 9
        lx = x0 - 18 + (x1 - 11 - x0 + 18) * t
        rx = x0 + 18 + (x1 + 11 - x0 - 18) * t
        y = y0 + (y1 - y0) * t
        out += line(lx, y, rx, y, "#7a5a34", 5)
    return out


def _rot(inner, a, x, y):
    return f'<g transform="rotate({a} {x} {y})">{inner}</g>'


# ---------------------------------------------------------------- 202  the Consistory chancery, dusk, no people
def consistory_chancery():
    b = vgrad(0, 0, W, 640, "#5a5874", "#9a96aa", "#c4bec8")
    b += clouds(41, n=6, y0=30, y1=230, col="#b8b4c6", o=.45)
    b += hill(560, "#7a7890", 42, amp=18)
    b += _bare_tree(70, 640, 330, seed=7, col="#4a4456") + _bare_tree(1530, 640, 300, seed=8, col="#4a4456")
    # slush yard
    b += vgrad(0, 600, W, 300, "#8e8a84", "#4c4848")
    b += "".join(ell(x, y, rx, ry, "#e6e9ee", op(".7")) for x, y, rx, ry in ((150, 780, 170, 22), (930, 830, 260, 30), (1290, 716, 120, 14), (520, 890, 200, 26)))
    b += "".join(ell(x, y, rx, ry, "#8c9aa8", op(".55")) for x, y, rx, ry in ((700, 700, 90, 10), (1120, 760, 130, 12)))
    # the two-storey building
    b += rect(240, 336, 1120, 276, "#c8a660")
    b += rect(232, 320, 1136, 16, "#44524c")
    b += path("M232 326 L300 262 L1300 262 L1368 326 Z", "#56665e")
    b += "".join(line(x, 264, x - 30, 322, "#44524c", 3, op(".7")) for x in range(330, 1300, 58))
    b += rect(420, 226, 30, 40, "#6a4a3a") + rect(1120, 230, 30, 36, "#6a4a3a")
    b += "".join(line(x, 360 + k * 40, x + 180, 366 + k * 40, "#8a7448", 2, op(".5")) for k, x in enumerate((270, 610, 1000, 1180, 330)))

    def win(x, y, lit):
        w = rect(x - 8, y - 8, 72, 92, "#6e5a40") + rect(x, y, 56, 76, "#e8904a" if lit else "#4a4a56")
        w += line(x + 28, y, x + 28, y + 76, "#2a2028", 3) + rect(x - 12, y + 84, 80, 8, "#5a4a36")
        if lit:
            w = glow(x + 28, y + 38, 110, "#ff9a40", .3) + w
        return w

    for i in range(8):
        b += win(300 + i * 130, 362, i in (1, 4))
    for i in (0, 1, 2, 6, 7):
        b += win(300 + i * 130, 500, i == 6)
    # porch: canopy, four short whitewashed columns, dark door, worn steps
    b += path("M640 478 L800 440 L960 478 Z", "#5e4030")
    b += rect(640, 478, 320, 20, "#4a3424")
    for cx in (668, 760, 840, 932):
        b += rect(cx, 498, 18, 114, "#f0eadc") + rect(cx + 12, 498, 6, 114, "#c8c0b0")
    b += rect(776, 520, 48, 92, "#3a2618") + circ(800, 520, 24, "#3a2618")
    b += rect(630, 612, 340, 10, "#8a8478") + rect(616, 622, 368, 10, "#9a9488") + rect(604, 632, 392, 12, "#7a7468")
    # hitching rail, lamp-post, empty sleigh
    b += rect(470, 690, 180, 10, "#4a3424") + rect(476, 690, 10, 60, "#4a3424") + rect(634, 690, 10, 60, "#4a3424")
    b += rect(1414, 520, 10, 200, "#7a4a2e") + ell(1419, 722, 20, 7, "#5a3420") + rect(1396, 512, 48, 8, "#6a4a30")
    b += path("M1400 512 L1438 512 L1432 488 L1406 488 Z", "#8a5a34")
    b += path("M1000 720 L1280 720 Q1290 760 1250 770 L1020 770 Q990 760 1000 720 Z", "#6a4a2a")
    b += path("M1020 730 L1260 730 L1250 760 L1030 760 Z", "#4a3220")
    b += path("M970 800 Q1100 790 1300 796 L1296 808 Q1100 804 968 812 Z", "#2a1c12")
    b += path("M980 770 Q960 740 990 720", "none", "#2a1c12", 8)
    b += path("M1010 712 Q1100 690 1200 710 L1210 734 L1010 734 Z", "#7a3a34")
    b += "".join(line(x, 734, x - 2, 748, "#7a3a34", 4) for x in range(1016, 1206, 14))
    # birch, and the crow on the ridge
    b += line(170, 700, 176, 330, "#ece6da", 18)
    b += "".join(rect(168 + (y % 3), y, 6, 6, "#2a2420") for y in range(380, 700, 40))
    b += line(174, 460, 130, 380, "#ece6da", 6) + line(176, 400, 220, 330, "#ece6da", 5) + line(174, 540, 214, 500, "#ece6da", 5)
    b += path("M586 254 L560 266 L590 262 Z", INK) + ell(612, 252, 26, 10, INK) + circ(634, 242, 9, INK) + path("M641 240 L656 246 L641 248 Z", INK)
    b += line(596, 262, 604, 276, INK, 3)
    return b


# ---------------------------------------------------------------- 205  the demolished chapel at Deevo, 9 May morning, no people
def chapel_wrecked():
    b = vgrad(0, 0, W, 560, "#9ec4e6", "#d6e8f4", "#eef6fa")
    b += clouds(52, n=6, y0=40, y1=240, col="#ffffff", o=.7)
    b += hill(470, "#b8d4a8", 53, amp=16)
    for i, x in enumerate(range(40, 1640, 118)):
        b += _birch(x + (i % 3) * 22, 560, 250 + (i * 37) % 120, seed=60 + i)
    b += vgrad(0, 540, W, 360, "#9cc070", "#5a8448") + tufts(71, 560, 900, 120, "#c4e08a")
    b += "".join(ell(x, y, rx, ry, "#7a9a5a", op(".5")) for x, y, rx, ry in ((420, 620, 110, 14), (1240, 660, 140, 16), (250, 700, 90, 12)))
    # chapel: log walls, half the roof gone, lantern with green onion dome
    b += rect(640, 470, 300, 180, "#8a6a48")
    b += "".join(line(640, y, 940, y, "#6a4c34", 3) for y in range(480, 650, 22))
    b += path("M628 480 L720 400 L790 400 L790 478 Z", "#4a3a2c")
    b += "".join(line(a, 478, c, d, "#5a4430", 6) for a, c, d in ((800, 806, 412), (830, 846, 432), (858, 872, 448)))
    b += rect(742, 360, 76, 20, "#7a5a3a") + rect(748, 300, 64, 62, "#7a5a3a") + rect(758, 318, 44, 30, "#2a2a30")
    b += path("M744 360 C730 340 752 320 770 300 L772 286 Q780 262 788 286 L790 300 C808 320 832 340 818 360 Z", "#3f8a5e")
    b += line(790, 306, 800, 336, "#8acf9a", 4, op(".6"))
    b += rect(660, 520, 50, 50, "#2a2a2e") + line(660, 545, 710, 545, "#5a4a36", 3)
    b += rect(770, 570, 60, 80, "#3a2a1c")
    # the iron cross torn loose, hanging sideways on its chains above the dome
    b += line(782, 250, 806, 186, "#5a5a5a", 3) + line(784, 248, 826, 176, "#5a5a5a", 3)
    b += _rot(rect(822, 156, 8, 80, "#d8b050") + rect(806, 180, 40, 8, "#d8b050"), -60, 826, 200)
    # ladder against the wall, boards and logs on the trampled grass
    b += _ladder(960, 660, 880, 440)
    b += _rot(rect(560, 640, 120, 14, "#8a6a40", 3), 12, 620, 648)
    b += _rot(rect(700, 694, 150, 12, "#7a5a34", 3), -6, 770, 700)
    b += _rot(rect(530, 690, 90, 12, "#9a7a4a", 3), 22, 575, 696)
    b += rect(850, 690, 70, 10, "#6a4a2a", 3) + rect(900, 720, 110, 12, "#8a6a40", 3)
    b += ell(640, 730, 60, 14, "#8a6a40") + ell(680, 738, 50, 12, "#6a4a2a")
    b += path("M520 700 Q570 740 620 706", "none", "#c8b48a", 4) + path("M1180 690 Q1230 730 1280 700", "none", "#c8b48a", 4)
    b += line(1010, 700, 1090, 640, "#6a4a2a", 8) + path("M1090 640 q16 -4 18 12", "none", "#4a4a4a", 6)
    # muddy cart track in front
    b += path("M-40 900 L1640 900 L1640 790 Q1200 740 900 790 Q600 830 -40 790 Z", "#6e5a44")
    b += path("M-40 850 Q700 820 1640 840", "none", "#4a3a2a", 12, op(".6"))
    b += path("M-40 870 Q700 848 1640 868", "none", "#4a3a2a", 9, op(".5"))
    b += ell(400, 840, 140, 16, "#a8b8c4", op(".7")) + ell(1200, 880, 160, 18, "#a8b8c4", op(".7"))
    return b


# ---------------------------------------------------------------- 211  the ink-blot desk at night, no people
def ink_blot_diary():
    b = vgrad(0, 0, W, 640, "#2a1c14", "#140c08")
    b += glow(300, 420, 760, "#ffb060", .3)
    b += "".join(rect(x, 0, 12, 640, "#000", 0, op(".25")) for x in range(360, W, 240))
    # icon shrine with a red lamp, upper left
    b += rect(40, 40, 130, 150, "#3a2a20", 6) + rect(60, 60, 90, 110, "#6a4a34") + rect(80, 76, 50, 70, "#b8903a", 4) + circ(105, 100, 9, "#e8c870")
    b += line(200, 0, 200, 110, "#8a6a30", 3) + circ(200, 156, 18, "#ff3a2a") + glow(200, 160, 180, "#ff2a1a", .55)
    # plank floor with seams running to the vanishing point
    b += vgrad(0, 640, W, 260, "#4e2e1c", "#2a1a10")
    b += "".join(line(800 + (x - 800) * .55, 640, x, 900, "#1c120c", 3, op(".4")) for x in range(-1200, 2800, 160))
    b += "".join(line(0, y, W, y, "#1c120c", 3, op(".5")) for y in (690, 735, 790, 850))
    # desk seen from above, with its front edge
    b += path("M170 250 L1120 228 L1186 606 L118 624 Z", "#6e4a2c")
    b += path("M118 624 L1186 606 L1194 644 L110 662 Z", "#3a2416")
    b += "".join(line(150 + (i % 2) * 60, 270 + i * 34, 1100, 252 + i * 34, "#4e3018", 2, op(".5")) for i in range(10))
    # the calendar-book, open
    b += path("M300 262 L552 250 L556 560 L304 572 Z", "#c8b07a") + path("M556 250 L812 262 L808 572 L556 560 Z", "#d4bc84")
    b += line(556, 250, 556, 560, "#7a5a34", 6)
    b += "".join(line(330, 300 + k * 28, 520, 296 + k * 28, "#5a3a24", 3, op(".7")) for k in range(9))
    b += "".join(line(580, 298 + k * 28, 780, 302 + k * 28, "#5a3a24", 3, op(".6")) for k in range(3))
    # the huge ink blot spreading across the right-hand page
    b += ell(680, 430, 96, 78, "#0a0606") + circ(600, 360, 30, "#0a0606") + circ(760, 520, 28, "#0a0606") + circ(640, 500, 20, "#0a0606")
    b += path("M620 430 Q700 390 780 440 Q740 470 700 470 Q660 480 620 430 Z", "#050303")
    # overturned brass inkstand and the ink running on the wood
    b += _rot(rect(940, 330, 150, 64, "#b08a40", 28) + circ(1000, 362, 12, "#6a4a20") + rect(1040, 340, 40, 14, "#c8a050", 4), 14, 1015, 362)
    b += ell(1010, 470, 120, 34, "#0a0606") + ell(980, 480, 70, 26, "#0a0606", op(".85"))
    b += path("M900 430 Q930 480 900 520 L930 530 Q960 480 950 440 Z", "#0a0606")
    # the quill
    b += path("M700 600 L1080 440", "none", "#d8d0b8", 5) + path("M960 500 Q1040 420 1120 400 Q1060 460 990 520 Z", "#ece6d4")
    # the handkerchief slid half off the edge
    b += path("M1040 470 L1170 440 L1206 540 L1160 618 L1080 602 L1036 540 Z", "#f8f6f0")
    b += path("M1050 480 L1160 452", "none", "#d8d4c8", 3)
    # candle in a brass holder, warm light
    b += ell(300, 560, 60, 16, "#b58a42") + candle(300, 560, 1.5)
    # the floor under the thread, the thread to the door, the door
    b += path("M1160 616 C1190 690 1240 730 1262 690 C1274 664 1290 652 1310 640", "none", "#f4f0e6", 3)
    b += rect(1230, 230, 270, 416, "#4a2e1c", 6)
    b += (rect(1260, 270, 96, 150, "#3a2214", 4) + rect(1374, 270, 96, 150, "#3a2214", 4) +
          rect(1260, 450, 96, 160, "#3a2214", 4) + rect(1374, 450, 96, 160, "#3a2214", 4) + circ(1352, 430, 8, "#c8a050"))
    b += rect(1236, 646, 258, 6, "#ffc873", 0, op(".9")) + glow(1365, 650, 220, "#ffb050", .3)
    return b


# ---------------------------------------------------------------- 215  Plodomasovo on the Turitsa, November afternoon, no people
def plodomasovo_manor():
    b = vgrad(0, 0, W, 620, "#6f8cb4", "#b8cad8", "#f2d8a2")
    b += clouds(61, n=5, y0=40, y1=200, col="#ffffff", o=.45)
    b += glow(1320, 440, 560, "#ffe8b0", .7) + circ(1320, 440, 48, "#fff0c4")
    b += hill(470, "#8a9cb0", 62, amp=16) + hill(500, "#7a8c7a", 63, amp=12)
    r = R(64)
    for x in range(0, W, 22):
        b += line(x, 500, x + r.uniform(-3, 3), 500 - r.uniform(20, 50), "#5c5e58", 3)
    # wooden church with a green dome in the distance, against the low sun
    b += rect(1140, 452, 46, 70, "#7a5a3a") + path("M1138 452 C1140 420 1152 406 1163 398 C1174 406 1186 420 1188 452 Z", "#3f7a52")
    b += rect(1161, 370, 4, 28, "#5a4a30") + line(1152, 380, 1174, 380, "#5a4a30", 3)
    # park of tall old trees, bare and a few brown leaves, behind the manor
    for x, h, s in ((190, 380, 1), (300, 420, 2), (760, 340, 3), (860, 400, 4), (950, 300, 5)):
        b += _bare_tree(x, 600, h, seed=s, col="#3a3026")
    b += ell(520, 600, 520, 90, "#7a8a5a")
    b += manor(540, 600, 1.05, False, "#eedca8")
    b += "".join(ell(x, y, 8, 5, "#a8783a", op(".8")) for x, y in ((r.uniform(180, 960), r.uniform(580, 700)) for _ in range(14)))
    # the river below the village, reed banks
    b += path("M-20 700 C240 660 520 730 860 690 C1120 660 1380 650 1620 672 L1620 740 C1360 720 1120 748 860 752 C520 790 240 760 -20 790 Z", "#34506e")
    b += path("M-20 712 C260 680 520 744 860 704 C1120 676 1380 668 1620 688", "none", "#8ab0cc", 3, op(".5"))
    b += "".join(line(x, 706, x + r.uniform(-3, 3), 672 + r.uniform(-6, 6), "#c8c09a", 2) for x in range(0, 860, 26))
    b += "".join(line(x, 690, x + r.uniform(-3, 3), 650 + r.uniform(-6, 6), "#c8c09a", 2) for x in range(880, 1600, 26))
    # thatched peasant huts along the road, blue smoke from two chimneys
    b += thatch_hut(880, 700, .55, 1, False) + thatch_hut(1010, 716, .6, -1, False) + thatch_hut(1150, 706, .58, 1, False) + thatch_hut(1290, 722, .62, -1, False)
    for x, y in ((880, 700), (1150, 706)):
        b += rect(x + 50, y - 210 * .55, 10, 30, "#6a4a30")
        b += "".join(ell(x + 56 + k * 10, y - 240 * .55 - k * 26, 22 + k * 4, 10 + k * 2, "#b8c4d4", op(".5")) for k in range(4))
    # meadow in frost, the empty road, the low golden light
    b += vgrad(0, 752, W, 148, "#9aa48a", "#5e6a58")
    r2 = R(65)
    b += "".join(ell(r2.uniform(0, W), r2.uniform(760, 900), r2.uniform(40, 110), r2.uniform(6, 14), "#e6eef0", op(".35")) for _ in range(12))
    b += tufts(66, 790, 900, 40, "#c8c8a0")
    b += path("M420 900 C560 860 660 820 760 790 L860 785 C780 820 690 860 600 900 Z", "#c8b48a")
    b += line(560, 900, 760, 800, "#8a7858", 4, op(".7")) + line(600, 900, 790, 800, "#8a7858", 4, op(".7"))
    b += rect(0, 0, W, H, "#ffd890", 0, op(".08"))
    return b


# ---------------------------------------------------------------- 217  the round room of the manor, midday, no people
def round_room():
    b = rect(0, 0, W, H, "#efe8d8")
    b += "".join(rect(x, 0, 10, 640, "#c79a4a", 0, op(".55")) for x in range(60, W, 120))
    glass = ("#b8323a", "#2a5a9a", "#d8a030", "#3a7a4a")

    def arch(x, y, w, h, col):
        top = y + w / 2
        return (path(f"M{x} {y + h} L{x} {top} A{w / 2} {w / 2} 0 0 1 {x + w} {top} L{x + w} {y + h} Z", col)
                + line(x + w / 2, y, x + w / 2, y + h, "#4a3424", 5)
                + line(x, top + h * .25, x + w, top + h * .25, "#4a3424", 4)
                + rect(x - 10, y + h, w + 20, 12, "#6a4a34"))

    for k, x in enumerate(range(100, W, 200)):        # upper row
        b += arch(x, 40, 120, 130, glass[k % 4])
    for k, x in enumerate(range(120, 1200, 300)):     # lower row, tall
        b += arch(x, 200, 140, 300, glass[(k + 2) % 4])
    b += glow(800, 300, 700, "#fff4dc", .45)
    # the parquet floor of the round room, clipped to its ellipse
    b += '<defs><clipPath id="rrfloor"><ellipse cx="800" cy="660" rx="860" ry="290"/></clipPath></defs>'
    planks = "".join(line(x, 360, x + 420, 920, "#5a3418", 3, op(".45")) for x in range(-900, 2600, 110))
    patches = ""
    for k, x in enumerate(range(120, 1200, 300)):
        patches += ell(x + 70, 560, 110, 30, glass[(k + 2) % 4], op(".38")) + ell(x + 130, 620, 80, 22, glass[(k + 3) % 4], op(".3"))
    b += '<g clip-path="url(#rrfloor)">' + rect(0, 360, W, 560, "#9a6438") + planks + patches + "</g>"
    # tiled stove in the left corner
    b += rect(20, 380, 240, 320, "#d8d0bc", 4) + rect(10, 360, 260, 26, "#b8ae98", 6)
    for row in range(6):
        for col in range(5):
            b += rect(30 + col * 46, 400 + row * 48, 40, 40, "#3a5a8a", 2, op(".55" if (row + col) % 2 else ".25"))
    b += rect(80, 560, 120, 90, "#3a2a20", 6) + line(90, 600, 190, 600, "#c8a050", 4)
    # gilded clock on the wall
    b += circ(1010, 220, 70, "#c79a4a") + circ(1010, 220, 56, "#f4ecd0") + line(1010, 220, 1010, 184, "#3a2a18", 4) + line(1010, 220, 1036, 232, "#3a2a18", 4)
    b += rect(1000, 290, 20, 60, "#8a6a2a")
    # barrel organ, middle left: brass pipes above, dark case, crank handle
    for i in range(7):
        ph = 60 + (i * 37) % 70
        px = 300 + i * 26
        b += rect(px, 420 - ph, 12, ph, "#d8a850") + rect(px - 2, 420 - ph, 16, 6, "#f0c870")
    b += rect(290, 420, 190, 250, "#4a2a18", 8) + rect(310, 450, 150, 190, "#5e3a22", 4)
    b += "".join(line(320, 470 + k * 30, 450, 470 + k * 30, "#3a2014", 3, op(".7")) for k in range(5))
    b += rect(300, 670, 170, 22, "#3a2014", 4)
    b += rect(480, 520, 18, 44, "#c8963a", 4) + line(518, 600, 560, 560, "#2a1810", 8) + circ(518, 600, 16, "#2a1810") + circ(562, 556, 10, "#c8963a")
    # curtain across the alcove, red and gold, hem parted
    b += rect(1240, 200, 260, 470, "#2a1a16")
    b += path("M1220 186 L1520 186 C1500 320 1520 520 1500 700 C1440 650 1400 720 1350 690 C1320 660 1300 720 1260 700 C1240 520 1244 320 1220 186 Z", "#8a1e28")
    b += "".join(line(x, 196, x + (x - 1380) * .03, 684, "#5a1218", 4, op(".6")) for x in range(1262, 1512, 36))
    b += path("M1310 690 L1346 690 L1338 720 L1316 718 Z", "#1a0c08")
    b += rect(1212, 176, 316, 20, GOLD, 8) + rect(1212, 196, 316, 6, "#8a6a2a", 0, op(".8"))
    b += circ(1222, 262, 10, GOLD) + circ(1498, 262, 10, GOLD)
    # tall armchair with carved arms, footstool before it
    b += path("M640 420 Q640 330 800 320 Q960 330 960 420 L950 600 L650 600 Z", "#4e2c16")
    b += path("M680 430 Q680 360 800 352 Q920 360 920 430 L912 580 L688 580 Z", "#8a3a2c")
    b += rect(670, 570, 260, 50, "#9a4032", 14)
    b += rect(610, 520, 58, 240, "#4e2c16", 20) + rect(932, 520, 58, 240, "#4e2c16", 20)
    b += circ(639, 536, 14, GOLD) + circ(961, 536, 14, GOLD)
    b += rect(640, 740, 24, 20, "#2a1608") + rect(936, 740, 24, 20, "#2a1608")
    b += rect(744, 752, 112, 34, "#6e3a26", 12) + rect(756, 786, 14, 10, "#2a1608") + rect(830, 786, 14, 10, "#2a1608")
    return b

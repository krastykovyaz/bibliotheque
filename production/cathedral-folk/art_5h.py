#!/usr/bin/env python3
"""Cathedral Folk, block 5 (I.8-I.15): the no-people pictures (Haiku). Each function returns the svg body string (1600x900)."""
from leskov_common import *


def _shard(x, y, col="#f4f8fc"):
    return (path(f"M{x} {y} L{x+40} {y+6} L{x+46} {y+22} L{x+6} {y+26} Z", col, "#9ab0cc", 2)
            + circ(x + 22, y + 13, 5, "#4a6aa0"))


def _hen(x, y, s=1.0, flip=1):
    b = ell(0, 0, 46, 24, "#8a6a4a") + ell(-6, -4, 26, 11, "#5a4a3a") + circ(38, -14, 13, "#8a6a4a")
    b += circ(42, -26, 5, "#b03a2a") + line(46, -14, 56, -12, "#c8a040", 4) + line(40, -15, 48, -15, "#17121a", 2)
    return g(b, x, y, s, flip)


def _shop(x, y, s=1.0):
    b = rect(-120, -110, 240, 110, "#a08c6a", 2) + path("M-140 -108 L-90 -160 L90 -160 L140 -108 Z", "#6a5a4a")
    b += rect(-30, -80, 60, 80, "#5a4636") + rect(-100, -80, 44, 36, "#c8b8a0") + rect(-46, -52, 92, 12, "#8a7456")
    return g(b, x, y, s)


def _church(x, y, s=1.0):
    b = rect(-110, -120, 220, 120, "#f4f2ea") + path("M-130 -116 L0 -220 L130 -116 Z", "#3f7a58")
    b += path("M-22 -220 C-22 -262 22 -262 22 -220 Z", "#a87a3a") + line(0, -262, 0, -278, "#a87a3a", 4)
    b += rect(-26, -70, 52, 70, "#5a4030") + rect(-6, -34, 12, 14, "#c8a040") + rect(-80, -92, 30, 40, "#4a4450") + rect(50, -92, 30, 40, "#4a4450")
    return g(b, x, y, s)


def noon_street():
    b = vgrad(0, 0, W, 470, "#8fbbd8", "#eef6f8")
    b += clouds(31, n=3, y0=50, y1=170, col="#ffffff", o=.45) + glow(1300, 110, 260, "#fff8e0", .5)
    r = R(41)
    for x in range(-40, W + 60, 70):
        b += ell(x, 462, 60, r.uniform(26, 46), "#7a9a7a", op(.7))
    b += path("M0 470 C300 452 520 462 800 466 C1100 470 1300 452 1600 462 L1600 480 L0 480 Z", "#8aa890")
    b += house(120, 470, .5, "#a89478", "#5a4a3a") + house(430, 468, .38, "#9a8a70", "#6a5a48") + house(880, 470, .42, "#b0a082", "#4a4a40")
    b += _shop(300, 520, .9) + _church(1340, 490, .85)
    # verges (pale dry grass) and the dusty street
    b += path("M0 470 L650 470 L80 900 L0 900 Z", "#b5b07a") + path("M950 470 L1600 470 L1600 900 L1520 900 Z", "#b5b07a")
    b += path("M650 470 L950 470 L1520 900 L80 900 Z", "#cfc0a0")
    for _ in range(10):
        x, y = r.uniform(120, 1480), r.uniform(560, 900)
        b += ell(x, y, r.uniform(30, 90), r.uniform(4, 10), "#ddd0b8", op(.5))
    b += path("M720 900 L790 480", "none", "#a89878", 10, op(.6)) + path("M880 900 L812 480", "none", "#a89878", 10, op(.6))
    # fences along both edges of the street (posts and two rails)
    for side in (-1, 1):
        pts = []
        for i in range(16):
            t = i / 15
            if side < 0:
                bx, by = 650 - 630 * t, 470 + 430 * t
            else:
                bx, by = 950 + 650 * t, 470 + 430 * t
            ph = 18 + 150 * t
            pts.append((bx, by, ph))
        for i, (bx, by, ph) in enumerate(pts):
            if i in (5, 11):
                continue
            b += line(bx, by, bx, by - ph, "#7a6a52", 4 + 8 * i / 15)
        for i in range(len(pts) - 1):
            (x1, y1, h1), (x2, y2, h2) = pts[i], pts[i + 1]
            if i in (4, 5, 10, 11):
                continue
            b += line(x1, y1 - h1 * .35, x2, y2 - h2 * .35, "#8a7a62", 5) + line(x1, y1 - h1 * .78, x2, y2 - h2 * .78, "#8a7a62", 5)
            b += path(f"M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}", "none", "#4a3a2a", 6, op(.18))
    # heat haze and light
    for y in (440, 452, 462):
        b += line(0, y, W, y, "#ffffff", 2, op(.3))
    b += ell(800, 900, 900, 70, "#ffffff", op(.08))
    return b


def churchyard_hens():
    b = vgrad(0, 0, W, 460, "#9cc8e4", "#f2f4e6")
    b += clouds(23, n=3, y0=40, y1=170, col="#ffffff", o=.6) + glow(560, 90, 240, "#fff6d8", .6)
    b += path("M0 440 C300 400 500 420 800 430 C1100 440 1300 400 1600 420 L1600 470 L0 470 Z", "#8aa890")
    vh = rect(-120, -90, 240, 90, "#8a8478") + path("M-140 -86 L0 -170 L140 -86 Z", "#6a5e52") + line(-130, -88, 130, -88, "#4e463c", 3)
    vh += rect(-96, -64, 26, 30, "#4a4450") + rect(70, -64, 26, 30, "#4a4450") + rect(-22, -56, 44, 56, "#5a4a3a")
    b += g(vh, 720, 470, .9) + g(rect(-50, -60, 100, 60, "#7a6e60") + path("M-60 -56 L0 -100 L60 -56 Z", "#5e5448"), 900, 480, 1)
    b += vgrad(0, 440, W, 180, "#6aa452", "#2f6a36")
    b += tufts(9, 450, 600, 30, "#8ac070")
    # graves: leaning dark crosses and old stone slabs
    for cx, cy, cs, rot in ((420, 520, 1.0, -6), (900, 500, .8, 5), (1260, 510, 1.0, -3), (1460, 480, .7, 4)):
        b += f'<g transform="rotate({rot} {cx} {cy})">' + g(rect(-6, -120, 12, 120, "#3a2a1e") + rect(-30, -96, 60, 10, "#3a2a1e"), cx, cy, cs) + "</g>"
    b += rect(760, 520, 90, 30, "#9a9a90", 6) + rect(1140, 500, 70, 26, "#a6a69c", 6)
    # two big old lime trees with deep shade
    lime = ("#4a7a3a", "#5a8a48", "#3a6230")
    b += ell(230, 600, 200, 40, "#1c2e14", op(.35)) + ell(1080, 600, 220, 40, "#1c2e14", op(.35))
    b += tree(230, 600, 560, trunk="#4a3a2a", leaf=lime, seed=3) + tree(1080, 600, 600, trunk="#4a3a2a", leaf=lime, seed=8)
    # low plank fence with a gate and a ring knocker
    b += rect(0, 570, 560, 10, "#6a5236") + rect(0, 600, 560, 10, "#6a5236") + rect(700, 570, 900, 10, "#6a5236") + rect(700, 600, 900, 10, "#6a5236")
    b += "".join(rect(x, 548, 14, 80, "#6a5236") for x in range(0, 560, 90)) + "".join(rect(x, 548, 14, 80, "#6a5236") for x in range(700, W, 90))
    b += rect(548, 520, 20, 140, "#5a4228") + rect(692, 520, 20, 140, "#5a4228")
    b += rect(570, 556, 120, 70, "#7a5e3e", 2) + "".join(line(570 + i * 24, 556, 570 + i * 24, 626, "#4a3824", 3) for i in range(1, 5))
    b += circ(680, 600, 10, "none", 'stroke="#3a3a3a" stroke-width="3"') + circ(680, 600, 2, "#3a3a3a")
    # the street outside the gate, with the dust patch and the two hens
    b += path("M0 610 L1600 600 L1600 900 L0 900 Z", "#e2d4b0")
    b += ell(1180, 820, 280, 60, "#f0e6cc", op(.8)) + ell(300, 800, 180, 40, "#eadcbc", op(.5))
    b += line(40, 700, 320, 720, "#d4c49c", 4, op(.6)) + line(900, 780, 1200, 760, "#d4c49c", 4, op(.5))
    b += _hen(1150, 830, 1.2) + _hen(1330, 848, 1.0, -1)
    b += glow(1400, 150, 400, "#fff2c0", .25)
    return b


def school_room():
    b = rect(0, 0, W, 660, "#efe6cf") + "".join(rect(x, 0, 12, 600, "#e2d8bc", 0, op(.5)) for x in range(40, W, 140))
    b += rect(0, 600, W, 16, "#c8bc9c")
    b += vgrad(0, 660, W, 240, "#9a6a44", "#5a3a24") + "".join(line(800 + (x - 800) * .55, 660, x, 900, "#3a2414", 3, op(.3)) for x in range(-600, 2300, 130))
    # blackboard, portrait, icon with red lamp
    b += rect(56, 146, 330, 250, "#8a6a40", 8) + rect(70, 160, 302, 222, "#2e4a3a", 4)
    b += line(120, 240, 300, 240, "#e8e4d8", 2, op(.3)) + line(100, 300, 240, 300, "#e8e4d8", 2, op(.2))
    b += rect(430, 160, 120, 150, GOLD, 4) + rect(442, 172, 96, 126, "#3a3a48") + path("M452 290 L460 230 Q490 200 520 230 L528 290 Z", "#5a5a6e")
    b += rect(580, 150, 80, 110, GOLD, 4) + rect(590, 160, 60, 90, "#7a2a2a") + rect(612, 176, 16, 60, "#c89a4a")
    b += glow(620, 232, 60, "#ff4a3a", .6) + circ(620, 236, 7, "#e0202a")
    # bare shelf with globe and books
    b += rect(700, 330, 240, 14, "#6a4a2a", 3) + rect(720, 344, 10, 14, "#6a4a2a") + rect(900, 344, 10, 14, "#6a4a2a")
    b += rect(830, 290, 20, 40, "#7a2a2a") + rect(852, 300, 18, 30, "#2a4a6a") + rect(872, 284, 22, 46, "#6a6a2a")
    b += circ(760, 296, 30, "#4f7a6a") + rect(755, 324, 10, 8, "#5a4a3a") + ell(760, 296, 30, 9, "none", 'stroke="#2a4a3a" stroke-width="2"')
    # window on the right with warm afternoon light
    b += window(1180, 120, 260, 380, sky=("#cfe0ea", "#f4f0e0"), rain=False, seed=4, curtain=None, garden=False)
    b += path("M1200 380 L1420 380 L1420 700 L1200 700 Z", "#fff0b8", None, 0, op(.25))
    b += path("M1140 700 L1400 700 L1480 900 L1060 900 Z", "#2a1808", None, 0, op(.18))
    b += glow(1320, 300, 520, "#ffd98a", .35)
    # table with green cloth, chairs, objects
    b += table(800, 560, 620, 170, "#4a6a4a")
    b += ell(980, 560, 42, 18, "#d8d0b8", op(.55)) + ell(962, 552, 8, 5, "#d8d0b8", op(.6)) + circ(996, 548, 4, "#d8d0b8", op(.6))
    b += rect(590, 540, 24, 18, "#2a4a6a", 4) + line(612, 538, 650, 500, "#f4efe2", 3)
    b += rect(700, 548, 110, 22, "#8a8a88", 2) + rect(706, 528, 100, 20, "#9a9a98", 2)
    b += rect(860, 528, 140, 50, "#6a4a2a", 3) + rect(860, 528, 140, 8, GOLD) + rect(860, 570, 140, 6, GOLD)
    b += chair(520, 720, 1.0, "#5a3e28") + chair(1000, 790, 1.05, "#5a3e28") + chair(1240, 640, .95, "#5a3e28", 1)
    return b


def stripped_room():
    b = rect(0, 0, W, 640, "#e6e2d6")
    b += vgrad(0, 640, W, 260, "#9a8a70", "#5a4a3a") + "".join(line(800 + (x - 800) * .6, 640, x, 900, "#3a2a1a", 3, op(.3)) for x in range(-400, 2000, 160))
    b += rect(0, 624, W, 16, "#c8c0b0")
    # pegs and nails where things hung; a pale rectangle where a picture was
    b += rect(120, 300, 90, 120, "#d8d0c0", 2)
    for row in (150, 210, 270):
        for x in range(80, 640, 90):
            b += circ(x, row, 5, "#6a5036") + circ(x, row + 2, 2, "#3a2a1a")
    # iron bed in the corner
    b += line(70, 410, 70, 640, "#3a3a40", 10) + line(330, 470, 330, 640, "#3a3a40", 10) + rect(66, 404, 16, 12, "#3a3a40", 4)
    b += rect(70, 404, 260, 8, "#3a3a40", 3) + rect(70, 490, 260, 12, "#3a3a40", 4) + line(200, 412, 200, 490, "#3a3a40", 5)
    b += rect(84, 508, 240, 36, "#8c8a88", 8) + ell(110, 516, 30, 12, "#e8e4dc")
    # rough pine table with lamp, books, soap, mirror
    b += table(560, 540, 230, 110, "#c8a870")
    b += ell(560, 528, 22, 6, "#9aa0a8") + rect(552, 500, 16, 28, "#9aa0a8", 4) + path("M530 500 L590 500 L580 480 L540 480 Z", "#b8bec6")
    b += rect(600, 520, 70, 14, "#5a3a2a") + rect(604, 506, 60, 14, "#2a4a5a") + rect(598, 492, 64, 14, "#7a2a2a")
    b += ell(700, 532, 22, 12, "#e8e0c8")
    b += rect(712, 292, 106, 136, "#6a5a4a", 4) + rect(720, 300, 90, 120, "#c8d8e0", 4) + line(740, 320, 770, 380, "#ffffff", 2) + line(770, 380, 760, 410, "#ffffff", 2)
    # the big window with the open sash and the wind-moved curtains
    b += window(920, 120, 300, 350, sky=("#9ad4f0", "#e0f4ff"), rain=False, seed=3, curtain=None, garden=False)
    r = R(5)
    for _ in range(12):
        cx = r.uniform(930, 1210)
        b += ell(cx, r.uniform(400, 452), r.uniform(26, 44), r.uniform(16, 24), r.choice(["#4e9a3a", "#5aa84a", "#3e8a34"]))
    b += path("M930 130 C1010 200 960 300 1000 460 L930 460 Z", "#f8f8f2", None, 0, op(.95))
    b += path("M1210 130 C1160 220 1200 320 1170 460 L1215 460 Z", "#f8f8f2", None, 0, op(.9))
    b += line(900, 120, 900, 470, "#6a5a4a", 6) + path("M920 110 L1230 110", "none", "#6a5a4a", 6)
    # sunny patch on the floor, bone dust and one bone
    b += path("M940 470 L1220 470 L1420 900 L820 900 Z", "#fff4c8", None, 0, op(.18))
    b += path("M980 700 L1220 700 L1240 860 L960 860 Z", "#c4bca8", None, 0, op(.5))
    b += ell(1020, 740, 22, 8, "#8a8070", op(.35)) + ell(1140, 800, 26, 9, "#8a8070", op(.3)) + ell(1060, 820, 16, 6, "#8a8070", op(.35))
    b += line(1120, 790, 1160, 790, "#efe8d8", 8) + circ(1116, 790, 6, "#efe8d8") + circ(1164, 790, 6, "#efe8d8")
    # door to the tiny second room, closed, at the right
    b += rect(1346, 240, 208, 14, "#6a5a4a") + rect(1360, 254, 180, 386, "#b8a88c", 2) + circ(1500, 450, 6, GOLD)
    b += glow(1000, 240, 480, "#fff4c8", .35)
    return b


def shards_door():
    b = rect(0, 0, W, 660, "#efe4cc") + "".join(rect(x, 0, 12, 560, "#e2d4b6", 0, op(.5)) for x in range(20, W, 110))
    b += rect(0, 560, W, 100, "#c8b48c") + rect(0, 556, W, 10, "#a89070")
    b += vgrad(0, 660, W, 240, "#9a6a44", "#5a3a24") + "".join(line(800 + (x - 800) * .55, 660, x, 900, "#3a2414", 3, op(.3)) for x in range(-600, 2300, 130))
    # closed door in the back wall
    b += rect(624, 184, 192, 16, "#4a3020") + rect(640, 200, 160, 460, "#7a5234", 4)
    b += rect(660, 240, 120, 160, "#8a6244", 4) + rect(660, 430, 120, 200, "#8a6244", 4) + circ(770, 430, 6, GOLD)
    # the window on the right with a thin curtain
    b += window(1180, 120, 280, 300, sky=("#c4e4f2", "#f4f8ec"), rain=False, seed=7, curtain="#f0e8d8", garden=True)
    # clock on the left wall, icon with a small red lamp
    b += circ(300, 200, 50, "#f8f0dc") + circ(300, 200, 50, "none", f'stroke="{GOLD}" stroke-width="6"')
    b += line(300, 200, 300, 168, INK, 5) + line(300, 200, 326, 212, INK, 4) + rect(292, 250, 16, 70, "#7a5a34", 3)
    b += rect(100, 330, 120, 150, GOLD, 4) + rect(112, 342, 96, 126, "#6a2a2a") + rect(136, 360, 48, 70, "#c8a060")
    b += glow(160, 500, 60, "#ff4a3a", .7) + circ(160, 504, 7, "#e0202a")
    # table, plate, bowl, spoon, bread knife, chair pushed back
    b += table(800, 600, 520, 170, "#f4f0e6")
    b += plate(740, 598, "#c8a048", 1.0)
    b += ell(880, 592, 44, 14, "#e8eaee") + ell(880, 588, 34, 8, "#c8a048")
    b += ell(1000, 590, 40, 12, "#e8eaee") + ell(1000, 584, 30, 8, "#f8f8f8")
    b += line(700, 614, 760, 614, "#c8c8d0", 5) + circ(770, 612, 8, "#c8c8d0")
    b += line(940, 616, 1020, 600, "#b8b8c0", 6) + rect(1020, 596, 30, 10, "#6a4a2a", 3)
    b += chair(1080, 700, 1.0, "#6a4a2a", -1)
    # broken faience shards in the sunlight on the floor
    b += path("M1080 660 L1400 660 L1560 900 L1000 900 Z", "#ffe8a0", None, 0, op(.25))
    b += _shard(690, 770) + _shard(745, 790, "#eef4fa") + _shard(800, 762) + _shard(850, 800, "#eef4fa") + _shard(720, 820)
    b += glow(1300, 200, 500, "#ffd28a", .4)
    return b

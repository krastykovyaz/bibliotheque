#!/usr/bin/env python3
"""Cathedral Folk, block 11, the pictures without people (name-day evening, ferry, kitchen knife, skeleton stand, moon window). Flat colour, 1600x900.
Each function returns the svg body only. art_11.py imports these as HK."""
from leskov_common import *


# ---------------------------------------------------------------- helpers
def _birch(x, base, h, seed=1):
    r = R(seed)
    b = line(x, base, x + 4, base - h, "#ece8dc", 11)
    for _ in range(9):
        y = base - h * r.uniform(.1, .95)
        b += line(x - 3, y, x + 6, y + r.uniform(-6, 6), "#3a3028", 3)
    b += "".join(line(x + 4, base - h * t, x + 4 + dx, base - h * t - 40 * (h / 400), "#e8e4da", 3) for t, dx in ((.5, -30), (.66, 28), (.8, -12)))
    return b


def _willow(x, base, h, seed=2, col="#4a4036"):
    r = R(seed)
    b = line(x, base, x + 6, base - h * .75, col, 7)
    for _ in range(16):
        x0 = x + r.uniform(-50, 50)
        y0 = base - h * r.uniform(.6, 1.0)
        b += path(f"M{x0:.0f} {y0:.0f} Q{x0 + r.uniform(-10, 10):.0f} {y0 + 60:.0f} {x0 + r.uniform(-14, 14):.0f} {y0 + r.uniform(90, 170):.0f}", "none", col, 2, op(.8))
    return b


def _covered_wagon(x, y, s=1.0, flip=1, cover="#d8c8a0"):
    b = rect(-110, -120, 220, 56, "#5a4028", 6) + path("M-122 -120 Q0 -236 122 -120 Z", cover) + path("M-122 -120 Q0 -236 122 -120", "none", "#8a7a5a", 4)
    b += carriage_wheel(-72, -30, 40) + carriage_wheel(74, -30, 40) + line(112, -76, 196, -64, "#17121a", 9)
    return g(b, x, y, s, flip)


def _town_house(x, y, s=1.0):
    b = rect(-260, -200, 520, 200, "#f2dc98", 4) + path("M-292 -194 L-200 -300 L200 -300 L292 -194 Z", "#3e6a4a") + rect(-292, -200, 584, 8, "#2e5038")
    for dx in (-214, -132, 80, 162):
        b += rect(dx, -160, 52, 72, "#ffd070") + line(dx + 26, -160, dx + 26, -88, "#f2dc98", 3) + line(dx, -124, dx + 52, -124, "#f2dc98", 3)
        b += rect(dx - 6, -166, 64, 6, "#8a6a40") + path(f"M{dx - 2} -160 q9 26 2 70 L{dx + 4} -160 Z", "#b0503a") + path(f"M{dx + 54} -160 q-9 26 -2 70 L{dx + 48} -160 Z", "#b0503a")
    b += glow(0, -110, 150, "#ffc873", .55)
    b += rect(-26, -118, 52, 92, "#5a3a24", 2) + rect(-18, -110, 36, 30, "#ffd070", 2)
    b += path("M-100 -126 L0 -178 L100 -126 Z", "#3e6a4a") + rect(-80, -128, 12, 130, "#e8d6a0") + rect(68, -128, 12, 130, "#e8d6a0")
    b += rect(-60, -28, 120, 14, "#c8b480") + rect(-74, -14, 148, 12, "#a89868")
    b += rect(-42, -158, 84, 28, "#f4ecd4", 3) + path("M-42 -158 L42 -158 L42 -130 L-42 -130 Z", "none", "#8a2a2a", 3) + path("M-26 -150 L0 -136 L26 -150 L26 -140 L0 -130 L-26 -140 Z", "#8a2a2a")
    b += rect(-6, -188, 12, 10, "#4a3424")
    return g(b, x, y, s)


def _stars(seed, n, y0, y1, col="#f4efe0", rmin=.9, rmax=2.4):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(y0, y1), r.uniform(rmin, rmax), col, op(f"{r.uniform(.4, 1):.2f}")) for _ in range(n))


# ---------------------------------------------------------------- 1102 name-day evening
def name_day_evening():
    b = vgrad(0, 0, W, 600, "#1c2056", "#3a3e7e", "#8a7098", "#e8a882")
    b += _stars(101, 46, 20, 320)
    b += hill(560, "#34386a", 7, 12) + tree(120, 610, 420, trunk="#241e36", leaf=("#2e3a5a", "#384668", "#263250"), seed=8)
    b += tree(1490, 610, 440, trunk="#241e36", leaf=("#2e3a5a", "#384668", "#263250"), seed=9)
    b += glow(800, 560, 760, "#ffc873", .22)
    b += vgrad(0, 600, W, 300, "#7a6650", "#3e3026") + path("M560 600 L1040 600 L1500 900 L100 900 Z", "#8c7660", e=op(.7))
    b += tufts(101, 640, 900, 30, "#6a6a3a")
    b += _town_house(800, 640, 1.0)
    b += fence(0, 540, 640, "#4a3a2a") + fence(1080, 1600, 660, "#4a3a2a")
    # gate and lantern
    b += rect(536, 500, 18, 150, "#4a3a2a") + rect(640, 500, 18, 150, "#4a3a2a") + line(554, 520, 640, 520, "#4a3a2a", 6)
    b += glow(545, 484, 130, "#ffc873", .7) + path("M526 500 L564 500 L556 470 L534 470 Z", "#ffd070") + rect(530, 462, 32, 6, "#4a3424")
    # garland of small lights across the street
    b += path("M300 330 Q800 420 1300 330", "none", "#8a6a40", 3, op(.8))
    for i, x in enumerate(range(340, 1300, 80)):
        y = 330 + 45 * (1 - ((x - 800) / 500) ** 2)
        b += circ(x, y, 6, ["#ffd070", "#e8706a", "#9ad0a0"][i % 3]) + glow(x, y, 30, "#ffc873", .4)
    # carriages and a droshky under the lime trees
    b += tarantass(330, 790, 1.0, 1) + droshky(1200, 800, 1.0, -1)
    # well sweep
    b += rect(1374, 590, 12, 150, "#5a4226") + line(1380, 600, 1460, 540, "#5a4226", 8) + rect(1452, 540, 26, 30, "#4a3420", 3) + ell(1380, 740, 36, 10, "#5a5048")
    # dark foreground lime trees
    b += tree(40, 880, 640, trunk="#1a1830", leaf=("#1e2c40", "#263650", "#18243a"), seed=12)
    b += tree(1570, 890, 660, trunk="#1a1830", leaf=("#1e2c40", "#263650", "#18243a"), seed=13)
    b += glow(800, 500, 380, "#ffc873", .12)
    return b


# ---------------------------------------------------------------- 1104 ferry hut
def ferry_hut():
    b = vgrad(0, 0, W, 470, "#6e7286", "#a8a2ae", "#d8b8ae")
    b += clouds(104, 7, 40, 230, "#e8dedd", .55) + glow(1160, 420, 430, "#ffe2a0", .65)
    b += hill(430, "#6a7460", 105, 10)
    b += _birch(180, 470, 300, 106) + _birch(300, 470, 240, 107) + _birch(1420, 470, 290, 108) + _willow(1000, 470, 260, 109) + _willow(600, 470, 200, 110)
    # the swollen river
    b += vgrad(0, 455, W, 200, "#7a5a3a", "#4e3a26")
    b += "".join(path(f"M{x} {y} q40 -8 80 0", "none", "#9a7a54", 4, op(.5)) for x, y in [((i * 137) % 1500, 480 + (i * 53) % 150) for i in range(22)])
    # the bridge is gone: broken posts and a fallen beam
    b += rect(30, 470, 20, 80, "#4a3424") + rect(210, 480, 18, 66, "#4a3424") + path("M30 480 L120 500 L118 512 L30 494 Z", "#5a4228")
    b += rect(1440, 462, 20, 60, "#4a3424") + path("M1440 470 L1540 452 L1542 462 L1442 482 Z", "#5a4228")
    # the flat ferry (raft with rope)
    b += line(300, 668, 640, 580, "#c8b890", 3) + line(640, 578, 1200, 574, "#c8b890", 2, op(.6))
    b += rect(640, 580, 380, 26, "#c8a064", 4) + rect(640, 602, 380, 8, "#3a2818", 3) + "".join(line(x, 580, x, 606, "#7a5a34", 3) for x in range(650, 1020, 40))
    b += _covered_wagon(780, 576, .42, 1) + ell(700, 590, 14, 4, "#c8c8d0", op(.5)) + ell(960, 596, 22, 5, "#c8c8d0", op(.4))
    b += "".join(path(f"M{x} {y} q30 -6 60 0", "none", "#c8b898", 3, op(.35)) for x, y in ((560, 640), (1080, 630), (1200, 610), (200, 610), (420, 640)))
    # patches of old snow and puddles on the bank
    b += ell(420, 662, 120, 14, "#f0f0ee", op(.55)) + ell(1000, 700, 90, 10, "#f0f0ee", op(.5)) + ell(80, 720, 110, 12, "#f0f0ee", op(.4))
    b += ell(560, 740, 90, 12, "#8aa0b0", op(.5)) + ell(1300, 880, 120, 18, "#8aa0b0", op(.45))
    # near bank: mud and wheel ruts
    b += vgrad(0, 650, W, 250, "#5a4a3a", "#2e2418")
    b += "".join(path(f"M{x} 660 Q{x + 200} {700 + (x % 40)} {x + 420} 760", "none", "#2e2418", 12, op(.55)) for x in (60, 340, 760, 1160))
    # the queue: covered wagons and carts on the muddy bank
    b += _covered_wagon(120, 700, .62, 1) + _covered_wagon(400, 690, .6, 1, "#c8b890") + tarantass(560, 712, .6, 1)
    b += _covered_wagon(230, 760, .9, 1, "#e0d4b0") + tarantass(860, 690, .55, -1)
    # the ferryman's hut: logs, a chimney with smoke, one warm window
    hx, hy = 1330, 690
    b += rect(hx - 120, hy - 120, 240, 120, "#5a3e28", 2)
    b += "".join(line(hx - 120, hy - 104 + k * 20, hx + 120, hy - 104 + k * 20, "#3a2818", 3) for k in range(5))
    b += path(f"M{hx - 146} {hy - 116} L{hx} {hy - 196} L{hx + 146} {hy - 116} Z", "#6a5a40")
    b += rect(hx + 50, hy - 214, 22, 64, "#5a4a40") + ell(hx + 60, hy - 236, 14, 10, "#c8c8d0", op(.5)) + ell(hx + 72, hy - 262, 18, 12, "#c8c8d0", op(.4)) + ell(hx + 66, hy - 292, 22, 14, "#c8c8d0", op(.28))
    b += glow(hx - 46, hy - 72, 170, "#ffc873", .6) + rect(hx - 72, hy - 92, 56, 46, "#ffc873") + line(hx - 44, hy - 92, hx - 44, hy - 46, "#5a3e28", 3)
    b += rect(hx + 22, hy - 80, 48, 80, "#2e2018", 2) + rect(hx - 130, hy - 6, 280, 12, "#3a2a1a")
    # the horses and the cart in front
    b += horse(260, 880, .95, 1, "#5a3420") + horse(410, 872, .9, 1, "#3a2418")
    b += line(360, 840, 640, 840, "#3a2a1a", 6) + tarantass(900, 860, 1.05, 1)
    b += "".join(path(f"M{x} {y} q50 -10 110 0", "none", "#2e2418", 4, op(.5)) for x, y in ((40, 820), (1200, 760), (1260, 840), (700, 790)))
    b += tufts(104, 650, 900, 14, "#8a8a5a")
    return b


# ---------------------------------------------------------------- 1113 the kitchen knife
def kitchen_knife():
    b = rect(0, 0, W, 640, "#1e2c2e")
    b += "".join(rect(x + (0 if (y // 40) % 2 == 0 else 40), 40 + y, 80, 36, "#2a2420", 2, op(.6)) for y in range(0, 600, 40) for x in range(-40, W, 80))
    b += rect(0, 0, W, 640, "#0c1618", e=op(.25))
    b += vgrad(0, 640, W, 260, "#2a1e16", "#120c08") + line(0, 700, W, 760, "#000000", 3, op(.4))
    # the small window with the thin moonbeam
    b += rect(400, 110, 200, 240, "#0a1420", 3) + rect(416, 126, 80, 210, "#1c2a40") + rect(500, 126, 84, 210, "#22344c")
    b += line(500, 110, 500, 350, "#1a1812", 6) + line(400, 230, 600, 230, "#1a1812", 6)
    b += path("M440 350 L600 350 L860 620 L500 620 Z", "#8aa8c8", e=op(.14))
    # copper pots hanging on the wall and onions
    for x, y, c in ((1040, 260, "#9a5a2e"), (1130, 280, "#b0703a"), (1230, 250, "#8a4e28")):
        b += line(x, 180, x, y - 36, "#4a3a2a", 3) + ell(x, y, 46, 34, c) + ell(x - 12, y - 14, 12, 7, "#e8a060", op(.6)) + rect(x - 6, y - 40, 12, 10, c)
    b += "".join(line(x, 330, x, 390, "#8a7a50", 2) + ell(x, 400, 18, 22, "#b8a070") for x in (1320, 1360, 1400))
    # the dresser
    b += rect(1130, 430, 380, 210, "#3e2a1c", 6) + rect(1150, 470, 340, 8, "#5a3e28")
    b += "".join(circ(1180 + i * 42, 452, 9, "#7a7a84", op(.7)) for i in range(7)) + "".join(rect(1160 + i * 90, 500, 74, 56, "#4a3220", 3) for i in range(4))
    # the brick stove with its cold open hearth
    b += rect(30, 290, 420, 350, "#3e2a20", 4) + rect(20, 270, 440, 30, "#5a3e2a", 4)
    for row in range(10):
        for col_ in range(9):
            b += rect(40 + col_ * 46 + (23 if row % 2 else 0), 310 + row * 32, 44, 28, "#4e3424", 2, op(.8))
    b += path("M150 620 L150 500 Q230 440 310 500 L310 620 Z", "#050302") + ell(230, 620, 90, 14, "#3a3430", op(.6))
    # the big scrubbed table with the box and the knife
    b += rect(340, 560, 920, 34, "#7a6a50", 6) + rect(340, 586, 920, 10, "#5a4a36") + rect(380, 594, 30, 200, "#3a2a1c") + rect(1200, 594, 30, 200, "#3a2a1c")
    b += "".join(line(360 + i * 60, 566, 380 + i * 60, 588, "#9a8a68", 2, op(.5)) for i in range(16))
    b += rect(520, 470, 200, 90, "#4a3420", 4) + rect(516, 462, 208, 16, "#5a4228", 4) + rect(606, 490, 20, 14, "#8a7a5a", 3)
    # the knife: wooden handle, brass ferrule, long blade
    b += rect(700, 534, 120, 22, "#5a3a20", 9) + rect(694, 530, 14, 30, "#a8884a", 3) + path("M812 532 L1150 540 L812 548 Z", "#d0dce6")
    b += line(814, 534, 1146, 539, "#ffffff", 2, op(.9)) + glow(980, 540, 170, "#c8e0ff", .55) + line(930, 528, 960, 548, "#ffffff", 2, op(.8))
    # cockroach shapes on the table edge
    for x, y, rr in ((1240, 600, 8), (1262, 596, 6), (1290, 604, 7), (760, 602, 5)):
        b += ell(x, y, rr, rr * .55, "#0c0a08") + line(x - rr, y, x - rr - 8, y - 4, "#0c0a08", 2)
    b += _stars(77, 10, 40, 220, "#8aa8c8", .8, 1.6)
    return b


# ---------------------------------------------------------------- 1116 the skeleton stand
def skeleton_stand():
    b = vgrad(0, 0, W, 540, "#6e6a86", "#c4aab4", "#e8d0cc")
    b += _stars(116, 5, 30, 160, "#f4eee8", .8, 1.6) + circ(1280, 120, 4, "#f4f0e8") + glow(1280, 120, 70, "#ffffff", .6)
    b += ell(800, 240, 440, 40, "#f4e8e6", op(.22))
    b += vgrad(0, 530, W, 110, "#9a8a94", "#6e646c")
    # low house behind the fence
    b += path("M1020 480 L1240 380 L1460 480 Z", "#4a4048") + rect(1040, 470, 400, 130, "#9a8a84", 2)
    b += rect(1140, 500, 70, 60, "#c8a868", 2, op(.85)) + rect(1270, 520, 60, 80, "#3a2a2a", 2) + line(1175, 500, 1175, 560, "#6a5a50", 3)
    b += glow(1175, 530, 90, "#e8c080", .25)
    # the cramped yard: fence and gate with a ring knocker
    b += fence(0, 1000, 640, "#5a4a3c") + rect(480, 470, 160, 170, "#6a5040", 4) + line(480, 470, 640, 470, "#4a3428", 6)
    b += circ(560, 540, 12, "none", 'stroke="#2a2220" stroke-width="4"') + rect(552, 520, 16, 8, "#2a2220", 2)
    # the empty stand with its iron hook and crossbar
    b += rect(670, 630, 230, 24, "#4a3424", 4) + ell(790, 650, 140, 16, "#2a2220", op(.3))
    b += rect(700, 250, 16, 380, "#6a4a2e", 3) + rect(860, 250, 16, 380, "#6a4a2e", 3) + rect(690, 244, 190, 18, "#5a3e26", 4)
    b += rect(700, 268, 176, 8, "#4a3020") + rect(780, 262, 20, 10, "#3a3a40", 2)
    b += path("M790 272 L790 302 Q790 322 812 322 Q830 322 830 304", "none", "#3a3a40", 8)
    b += ell(790, 330, 6, 4, "#2a2a30", op(.5))
    # wet cobbles, puddles and the bucket
    b += vgrad(0, 620, W, 280, "#6a6068", "#3a3238")
    r = R(116)
    b += "".join(ell(r.uniform(0, W), r.uniform(650, 900), r.uniform(28, 60), r.uniform(10, 18), r.choice(["#8a8088", "#7a7078", "#948a92"]), op(".5")) for _ in range(40))
    b += ell(300, 740, 130, 14, "#c8b8c8", op(.35)) + ell(1150, 830, 160, 16, "#c8b8c8", op(.3)) + ell(640, 880, 90, 10, "#c8b8c8", op(.3))
    b += path("M1180 700 L1222 700 L1214 752 L1188 752 Z", "#6a5a48") + ell(1201, 700, 22, 6, "#8a7a68") + line(1186, 726, 1216, 726, "#4a3a2a", 3)
    # the one leafless bush
    rb = R(117)
    for _ in range(18):
        x1, y1 = 1520, 660
        x2, y2 = x1 + rb.uniform(-80, 80), y1 - rb.uniform(40, 180)
        b += line(x1, y1, x2, y2, "#3a3028", rb.uniform(2, 5))
    b += ell(1520, 668, 60, 14, "#2a2220", op(.4))
    # a stray feather of mist
    b += path("M300 520 Q700 470 1100 500 Q700 520 300 520 Z", "#f2e8ea", e=op(.38)) + ell(640, 500, 300, 18, "#f2e8ea", op(.3))
    return b


# ---------------------------------------------------------------- 1120 the moon window
def moon_window():
    b = rect(0, 0, W, 640, "#c8b068") + "".join(rect(x, 0, 14, 640, "#b89e58", 0, op(.5)) for x in range(30, W, 96))
    b += rect(0, 0, W, 640, "#2a3a6a", e=op(.2))
    b += vgrad(0, 640, W, 260, "#4a2e1c", "#2a180e") + "".join(line(x, 640, x - 120 + (x % 3) * 30, H, "#000000", 2, op(.3)) for x in range(0, W, 120))
    # the window with the full moon, hazy like a fish's eye
    b += rect(1046, 96, 308, 348, "#2a1a14", 4) + vgrad(1060, 110, 280, 320, "#0c1a40", "#2a3a6a")
    b += glow(1200, 260, 300, "#dfe6ff", .45) + ell(1200, 262, 74, 74, "#e8eeff", op(.55)) + circ(1200, 262, 64, "#f4f6ff", op(.9))
    b += circ(1184, 246, 10, "#d8dcea", op(.5)) + circ(1218, 280, 14, "#d8dcea", op(.4)) + circ(1212, 240, 6, "#d8dcea", op(.5))
    b += rect(1046, 260, 308, 10, "#2a1a14") + line(1200, 96, 1200, 444, "#2a1a14", 8)
    b += rect(1030, 440, 340, 16, "#4a3420", 3)
    # moonlight across the floor and the bed
    b += path("M1060 456 L1350 456 L1520 900 L960 900 Z", "#c8d8f0", e=op(.16))
    b += path("M100 430 L440 430 L460 900 L0 900 Z", "#c8d8f0", e=op(.07))
    # icon corner with a small lamp
    b += rect(40, 170, 220, 230, "#4a3024", 4) + rect(70, 200, 160, 180, "#c8a040", 3) + rect(88, 218, 124, 144, "#3a2a30", 2)
    b += ell(150, 274, 30, 36, "#b89a70") + path("M118 270 Q150 232 182 270", "none", "#c8a040", 6)
    b += line(150, 60, 150, 170, "#8a6a30", 3) + path("M130 170 L170 170 L162 196 L138 196 Z", "#c0302a") + glow(150, 186, 120, "#ff8a6a", .45)
    # the narrow iron bed with its white quilt
    b += rect(170, 430, 14, 210, "#2e3036", 4) + rect(640, 490, 14, 150, "#2e3036", 4) + rect(170, 596, 490, 14, "#2e3036", 4)
    b += circ(177, 430, 10, "none", 'stroke="#2e3036" stroke-width="5"') + line(190, 600, 200, 640, "#2e3036", 6) + line(620, 600, 630, 640, "#2e3036", 6)
    b += rect(190, 560, 450, 36, "#e8e4d8", 8) + path("M200 552 Q380 536 640 552 L640 580 Q380 566 200 580 Z", "#f4f2ec") + ell(240, 548, 40, 18, "#fbfaf5")
    b += line(230, 552, 610, 552, "#c8c4b8", 2, op(.6))
    # the chair with the folded grey-lilac dress
    b += chair(930, 640, 1.0, "#5a3a24") + rect(850, 524, 110, 26, "#a89cb8", 8) + path("M866 524 Q910 500 946 524 Z", "#8a80a0") + rect(850, 544, 110, 6, "#7a6e90", 2)
    # the small table with the samovar, the psalter and the candle
    b += rect(1000, 560, 240, 14, "#5a3e24", 3) + rect(1010, 574, 12, 80, "#4a2e1c") + rect(1220, 574, 12, 80, "#4a2e1c")
    b += samovar(1140, 560, .62) + rect(1020, 548, 44, 12, "#f4ecd4", 2) + rect(1064, 548, 44, 12, "#f0e6c8", 2) + line(1030, 552, 1056, 552, "#8a7a5a", 2)
    b += candle(1000, 556, .7) + path("M986 528 Q996 514 1002 522 Q1010 530 1016 512", "none", "#ffd04a", 3, op(.7))
    # the dim, cold light of the room
    b += glow(1000, 500, 200, "#ffd27a", .3) + rect(0, 0, W, H, "#0c1640", e=op(.12))
    return b

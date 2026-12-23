from fp_common import *
import math


# ---------------------------------------------------------------- helpers for block 11 (no people)
def _b11_house(x, base, w, h, wall="#f3ebd8", roof="#b5552c", shut="#3f7a4a", lit=()):
    """One-storey Dutch house with a terracotta hip roof; x = left edge, base = ground line."""
    b = rect(x, base - h, w, h, wall)
    b += path(f"M{x-10} {base-h+4} L{x+w/2:.0f} {base-h-h*.46:.0f} L{x+w+10} {base-h+4} Z", roof)
    b += rect(x - 4, base - h, w + 8, 6, "#9a4a26")
    for i, fx in enumerate((.14, .62)):
        wx, wy, ww, wh = x + w * fx, base - h * .66, w * .2, h * .32
        b += rect(wx, wy, ww, wh, "#ffc873" if i in lit else "#3a4658")
        b += rect(wx - ww * .32, wy, ww * .26, wh, shut) + rect(wx + ww * 1.06, wy, ww * .26, wh, shut)
    b += rect(x + w * .44, base - h * .48, w * .12, h * .48, "#5a3a24")
    return b


def _b11_gable_house(x, base, w, h, wall="#f7f3ea", shut="#3f7a4a"):
    """Cape-Dutch house: whitewashed walls, a high curved gable, green shutters; x = left edge, base = ground."""
    top = base - h
    rise = h * .42
    b = rect(x, top, w, h, wall)
    b += path(f"M{x} {top} C{x+w*.1:.0f} {top-rise*.15:.0f} {x+w*.22:.0f} {top-rise*.05:.0f} {x+w*.36:.0f} {top-rise*.5:.0f} "
              f"C{x+w*.44:.0f} {top-rise:.0f} {x+w*.56:.0f} {top-rise:.0f} {x+w*.64:.0f} {top-rise*.5:.0f} "
              f"C{x+w*.78:.0f} {top-rise*.05:.0f} {x+w*.9:.0f} {top-rise*.15:.0f} {x+w:.0f} {top} Z", wall)
    b += circ(x + w * .5, top - rise * .72, w * .035, "#c8b48a")
    for fx in (.16, .7):
        wx, wy, ww, wh = x + w * fx, top + h * .28, w * .14, h * .34
        b += rect(wx, wy, ww, wh, "#3a4658") + rect(wx - ww * .3, wy, ww * .24, wh, shut) + rect(wx + ww * 1.06, wy, ww * .24, wh, shut)
    b += rect(x + w * .42, base - h * .5, w * .16, h * .5, shut)
    b += rect(x - 10, base - 10, w + 20, 10, "#b8a888")
    return b


def _b11_flowers(x, base, w, s, seed, n=9):
    """Front garden: a row of pink and red flowers and green leaves along the ground line."""
    r = R(seed)
    cols = ["#e98aa6", "#d8394c", "#f09a2a", "#f5d13a", "#ea6a88", "#f2a0b8"]
    b = ""
    for _ in range(n * 2):
        b += ell(x + r.uniform(0, w), base - r.uniform(2, 14) * s, r.uniform(8, 16) * s, r.uniform(5, 9) * s, "#4f7a3c", op(.9))
    for _ in range(n):
        b += circ(x + r.uniform(0, w), base - r.uniform(6, 26) * s, r.uniform(6, 11) * s, r.choice(cols))
    return b


def _b11_palings(x, base, w, s):
    b = ""
    for k in range(int(w / (13 * s)) + 1):
        b += rect(x + k * 13 * s, base - 30 * s, 5 * s, 30 * s, "#f1e6c8")
    return b + rect(x, base - 22 * s, w, 4 * s, "#e0d4b4")


def _b11_willow(x, base, h, seed):
    """Willow by the water: trunk, a pale crown and long hanging strands."""
    r = R(seed)
    b = path(f"M{x-6} {base} Q{x+4} {base-h*.4:.0f} {x} {base-h*.6:.0f}", "none", "#5a4630", 14)
    b += ell(x, base - h * .72, h * .26, h * .18, "#7fa058") + ell(x - h * .1, base - h * .62, h * .18, h * .12, "#6a9248")
    for _ in range(26):
        x0 = x + r.uniform(-h * .26, h * .26)
        y0 = base - h * .6
        b += line(x0, y0, x0 + r.uniform(-12, 12), y0 + r.uniform(h * .2, h * .42), "#8fb06a", 3, op(f"{r.uniform(.6, .95):.2f}"))
    return b


def _b11_cypress_pine(x, base, h, col="#2a4a2e"):
    """Tall dark pine or cypress (triangular stack)."""
    return path(f"M{x} {base-h} L{x+h*.12:.0f} {base-h*.45:.0f} L{x-h*.12:.0f} {base-h*.45:.0f} Z", col) + \
        path(f"M{x} {base-h*.8:.0f} L{x+h*.2:.0f} {base-h*.3:.0f} L{x-h*.2:.0f} {base-h*.3:.0f} Z", col) + rect(x - 3, base - h * .3, 6, h * .3, "#3a2a1c")


# ---------------------------------------------------------------- 1101: Somerset, the road to the mountain
def b11_somerset_street():
    b = vgrad(0, 0, W, 470, "#6fa6d8", "#c2e2f2")
    b += cloud(330, 120, .9) + cloud(1220, 90, .7) + cloud(880, 210, .4, o=.8)
    b += path("M0 470 C150 300 330 150 620 110 C800 85 950 60 1080 100 C1250 150 1420 270 1600 330 L1600 470 Z", "#4f7d45")
    b += path("M0 470 C200 330 420 220 640 190 C820 170 980 180 1120 230 C1280 280 1460 330 1600 380 L1600 470 Z", "#5c8e4c")
    b += ell(800, 462, 900, 34, "#e8f4f0", op(.45))
    b += vgrad(0, 460, W, 440, "#8fb060", "#6d9448")
    # the sandy road, from the lower left corner into the distance
    road = "M0 900 L560 900 L995 440 L940 440 Z"
    b += path(road, "#c8a470")
    b += path("M170 900 L300 900 L966 440 L950 440 Z", "#d6b888", e=op(.7))
    # houses: far ones first, nearer ones over them
    spots = []
    for t in [i / 9 for i in range(9)]:
        s = 1 - .82 * t
        lx, ly = 0 + 940 * t, 900 - 460 * t
        spots.append((t, s, lx - 90 * s, ly - 26 * s, "L"))
        rx, ry = 560 + 435 * t, 900 - 460 * t
        spots.append((t, s, rx + 40 * s, ry + 26 * s, "R"))
    spots.sort(key=lambda q: -q[0])
    walls = ["#f3ebd8", "#efe3c8", "#f7f1e2"]
    for k, (t, s, bx, by, side) in enumerate(spots):
        w, h = 230 * s, 150 * s
        x = bx - w * .5 if side == "L" else bx - w * .3
        base = by
        b += _b11_cypress_pine(x - 30 * s, base, 320 * s) if (k % 4 == 1) else ""
        b += _b11_palings(x - 10 * s, base + 4 * s, w + 20 * s, s)
        b += _b11_house(x, base, w, h, walls[k % 3], "#b5552c" if k % 2 == 0 else "#a4482a")
        b += _b11_flowers(x - 4 * s, base + 10 * s, w + 8 * s, s, seed=20 + k, n=6)
    b += _b11_flowers(560, 905, 300, 1.8, seed=7, n=8)
    b += ell(1420, 520, 140, 22, "#9ccc7a", op(.4))
    return b


# ---------------------------------------------------------------- 1104: the ravine by the stream
def b11_river_ravine():
    b = vgrad(0, 0, W, 600, "#6fa8dc", "#c4e4f2")
    b += cloud(260, 100, .8) + cloud(1180, 70, .9) + cloud(760, 220, .5, o=.8)
    b += path("M0 360 L180 250 L300 300 L470 200 L640 300 L760 240 L930 320 L1090 210 L1250 290 L1400 220 L1600 300 L1600 600 L0 600 Z", "#7f8fa8")
    b += path("M0 390 L220 320 L380 360 L560 300 L760 370 L980 300 L1200 360 L1420 310 L1600 350 L1600 600 L0 600 Z", "#97a6b8")
    b += hill(430, "#9aa85e", 11, amp=16, h=900)
    b += hill(520, "#6f9450", 12, amp=20, h=900)
    # the stream: from the right middle ground to the lower left, in silver-blue bends
    stream = "M1010 470 C920 500 880 540 780 580 C660 630 620 690 540 740 C440 800 300 840 0 900"
    b += path(stream, "none", "#5f8e4a", 150)
    b += path(stream, "none", "#8fb8d6", 58)
    b += path(stream, "none", "#dcecf6", 12, op(.8))
    for (x, y, rx, ry) in ((700, 612, 26, 10), (430, 800, 34, 12), (250, 860, 40, 13), (950, 520, 18, 7), (600, 700, 22, 9), (120, 880, 42, 13)):
        b += ell(x, y, rx, ry, "#d8d0c0") + ell(x + 4, y - 3, rx * .5, ry * .4, "#f2ecdf", op(.7))
    # sunlit gravel and reeds at the edges of the water
    b += path("M0 900 L360 905 L0 905 Z", "#c8bc9c")
    for x in range(40, 520, 38):
        b += line(x, 904, x + 8, 862 + (x % 3) * 8, "#7a9a4a", 3, op(.8))
    for x in range(1000, 1200, 30):
        b += line(x, 520 + (x % 4) * 4, x - 6, 480, "#7a9a4a", 3, op(.8))
    # the left bank: a sandy track and a ford
    b += path("M0 760 L240 700 L300 722 L60 800 L0 818 Z", "#c8a878")
    b += path("M0 790 L60 800 L300 722", "none", "#a88a5a", 3, op(.6))
    # trees: willows by the water, big oaks on the banks
    b += _b11_willow(980, 560, 300, 3)
    b += _b11_willow(1290, 500, 260, 4)
    b += tree(140, 640, 380, leaf=("#2f5a2c", "#3d6a34", "#4a7a3c"), seed=5)
    b += tree(380, 590, 300, leaf=("#3a6434", "#4e7a3c", "#2e5028"), seed=6)
    b += tree(1490, 560, 330, leaf=("#2f5a2c", "#466e36", "#3a6434"), seed=7)
    # dappled sunlight on the grass and the water
    r = R(33)
    for _ in range(40):
        x, y = r.uniform(0, W), r.uniform(560, 900)
        b += ell(x, y, r.uniform(10, 30), r.uniform(4, 9), "#ffe9a0", op(f"{r.uniform(.12, .3):.2f}"))
    return b


# ---------------------------------------------------------------- 1105: Stellenbosch, the oak avenue
def b11_oak_avenue():
    b = vgrad(0, 0, W, 430, "#7fb6e0", "#d6eef6")
    b += cloud(900, 90, .5, o=.6)
    b += rect(0, 420, W, 480, "#9fa870")
    road = "M0 900 L1600 900 L860 500 L760 500 Z"
    b += path(road, "#d8c08f")
    b += ell(800, 500, 60, 10, "#f0e2b8", op(.6))
    # the avenue of old oaks: their crowns meet over the road
    for x, base, h, sd in ((40, 470, 560, 2), (330, 440, 500, 3), (1290, 440, 500, 5), (1560, 470, 560, 4), (640, 420, 420, 8), (960, 420, 430, 9)):
        b += tree(x, base, h, trunk="#4a3a2a", leaf=("#2f5230", "#3a6236", "#264428"), seed=sd)
    # houses with high gables along both sides
    b += _b11_gable_house(-40, 640, 320, 300)
    b += _b11_palings(40, 652, 230, 1.0)
    b += _b11_flowers(40, 660, 240, 1.0, seed=11, n=6)
    b += _b11_gable_house(250, 560, 220, 210)
    b += _b11_gable_house(430, 530, 150, 160)
    b += _b11_gable_house(1350, 660, 320, 300)
    b += _b11_flowers(1340, 668, 260, 1.0, seed=12, n=6)
    b += _b11_gable_house(1120, 580, 230, 220)
    b += _b11_gable_house(1000, 540, 150, 170)
    # the end house with the vine-covered porch and the grapes
    b += _b11_gable_house(600, 470, 200, 150, wall="#f5efe2")
    b += rect(590, 430, 220, 10, "#6a4a2c") + rect(596, 430, 6, 60, "#6a4a2c") + rect(798, 430, 6, 60, "#6a4a2c")
    r = R(14)
    for k in range(40):
        x = 596 + r.uniform(0, 210)
        b += path(f"M{x:.0f} 430 q{r.uniform(-8,8):.0f} 20 {r.uniform(-6,6):.0f} {r.uniform(30,50):.0f}", "none", "#4a7a3a", 3)
    for k in range(12):
        x, y = 600 + r.uniform(0, 200), 448 + r.uniform(0, 30)
        b += circ(x, y, 6, r.choice(["#d9d04a", "#e8e08a", "#c8c040"])) + circ(x + 4, y + 6, 6, "#d9d04a")
    b += rect(620, 510, 160, 4, "#e0d4b4") + rect(600, 520, 200, 6, "#b8a888")
    # the sun through the gaps
    for x, y, rx in ((760, 720, 60), (1000, 800, 80), (480, 860, 70), (1180, 640, 40)):
        b += ell(x, y, rx, rx * .2, "#fff4c0", op(.35))
    return b


# ---------------------------------------------------------------- 1108: the still starry night
def b11_starry_night():
    b = vgrad(0, 0, W, 900, "#0a1030", "#17245a", "#2a3a72")
    r = R(21)
    for _ in range(180):
        x, y = r.uniform(0, W), r.uniform(0, 540)
        rad = r.choice([1.0, 1.4, 1.8, 2.3, 2.9, 3.6])
        b += circ(x, y, rad, "#fff6dc", op(f"{r.uniform(.5, 1):.2f}"))
    for _ in range(14):
        x, y = r.uniform(0, W), r.uniform(20, 480)
        b += glow(x, y, r.uniform(30, 60), "#fff8e0", .45)
    # far dark mountains against the stars
    b += path("M0 600 L200 500 L360 560 L560 480 L780 570 L1000 500 L1220 590 L1420 470 L1600 560 L1600 660 L0 660 Z", "#141c3a")
    # the street (dark sand) with warm light on it
    b += vgrad(0, 640, W, 260, "#3a3446", "#221e2c")
    # the oak crowns: black-green silhouettes
    for x, base, h, sd in ((80, 720, 560, 2), (520, 650, 380, 3), (1100, 650, 400, 4), (1530, 720, 560, 5)):
        b += tree(x, base, h, trunk="#050a0c", leaf=("#0c1a1e", "#10242a", "#0a1518"), seed=sd)
    # houses with lit windows; the walls are dim in the night
    walls = ["#8a8aa0", "#7f8298", "#9494a8"]
    for k, (x, base, w, h) in enumerate(((20, 700, 300, 200), (360, 660, 220, 160), (640, 610, 180, 110), (820, 610, 170, 110),
                                          (1000, 660, 240, 170), (1290, 700, 300, 210))):
        b += _b11_house(x, base, w, h, walls[k % 3], "#2a2432", "#2a3a34", lit=(0, 2, 3, 5))
        b += glow(x + w * .3, base - h * .3, w * .8, "#ffc873", .25)
        b += glow(x + w * .75, base - h * .3, w * .8, "#ffc873", .25)
    # the balconies, empty, with chairs and a small table with a lamp
    b += rect(410, 590, 130, 10, "#2a2030") + rect(410, 560, 4, 30, "#2a2030") + rect(536, 560, 4, 30, "#2a2030")
    b += rect(430, 572, 28, 18, "#3a2a2a") + rect(496, 572, 28, 18, "#3a2a2a")
    b += rect(1320, 640, 150, 10, "#2a2030") + rect(1320, 610, 4, 30, "#2a2030") + rect(1466, 610, 4, 30, "#2a2030")
    b += rect(1340, 622, 26, 18, "#3a2a2a") + rect(1410, 622, 26, 18, "#3a2a2a") + rect(1380, 626, 22, 4, "#2a2030")
    b += glow(1392, 612, 70, "#ffd27a", .5) + circ(1392, 612, 5, "#fff0c0")
    # the lamp-lit hanging lantern on a post
    b += rect(757, 560, 6, 300, "#2a2a30")
    b += lantern(760, 560, 1.0)
    # the warm light spilling onto the street
    for x, y, rx in ((560, 760, 180), (1000, 790, 200), (1180, 830, 140), (300, 850, 150)):
        b += ell(x, y, rx, rx * .18, "#ffb860", op(.22))
    return b


# ---------------------------------------------------------------- 1112: the farm Elsenburg on the hill
def b11_farm_on_hill():
    b = vgrad(0, 0, W, 460, "#6aaee2", "#cde9f4")
    b += cloud(300, 120, .6, o=.6) + cloud(1300, 90, .7, o=.7)
    b += path("M0 420 L260 330 L460 380 L700 310 L960 370 L1200 300 L1460 360 L1600 330 L1600 470 L0 470 Z", "#8aa0c0")
    # vineyard rows on the slope behind the house
    b += path("M1000 470 L1600 400 L1600 480 L1000 480 Z", "#b89a48")
    for i in range(14):
        x = 1010 + i * 42
        b += line(x, 476, x + 60, 412, "#6a5a2a", 3, op(.7))
    b += hill(470, "#a6b060", 31, amp=12, h=900)
    b += rect(0, 540, W, 360, "#b09a68")
    b += hill(540, "#9a8a56", 33, amp=8, h=900)
    # orchard on the hill at the left
    for x, y in ((120, 430), (190, 418), (250, 438), (320, 424), (150, 470), (290, 470)):
        b += rect(x - 3, y, 6, 20, "#5a4030") + ell(x, y - 6, 26, 18, "#7a9a4a")
    b += tree(180, 620, 360, leaf=("#2f5a2c", "#3d6a34", "#4a7a3c"), seed=9)
    # the farmhouse: long white house, thatched roof with a rounded gable
    b += rect(380, 430, 660, 120, "#f6f1e6")
    b += path("M360 436 Q720 262 1080 436 Z", "#7a5a34")
    b += path("M360 436 Q720 262 1080 436", "none", "#5a4024", 6, op(.5))
    b += ell(720, 396, 92, 34, "#f6f1e6") + ell(720, 396, 60, 20, "#e8e0cc", op(.4))
    b += circ(664, 392, 8, "#f6f1e6") + circ(776, 392, 8, "#f6f1e6")
    for fx in (420, 520, 800, 900, 1000):
        b += rect(fx, 460, 52, 56, "#3a4a5a") + rect(fx - 4, 456, 60, 6, "#8a7a5a") + rect(fx + 24, 460, 4, 56, "#f6f1e6")
    b += rect(680, 480, 40, 70, "#4a3020")
    # the wide porch (stoep) with steps
    b += rect(400, 548, 640, 18, "#8a6a44") + rect(680, 566, 80, 12, "#a08050")
    # the porch covered with pumpkins and gourds in rows
    r = R(44)
    for row, y in enumerate((536, 552)):
        for x in range(420, 1040, 34):
            px = x + r.uniform(-4, 4)
            if (x // 34 + row) % 5 == 0:
                b += ell(px, y, 15, 10, "#b8b840") + ell(px, y - 2, 11, 7, "#d8d860", op(.8))
            else:
                b += ell(px, y, 16, 13, "#e8882a") + line(px, y - 12, px, y + 12, "#b8601a", 2, op(.6))
    b += rect(400, 538, 640, 8, "#6a4a2c")
    # barns, the haystack and the cabriolet (two wheels, no horse)
    b += rect(1120, 470, 260, 110, "#f6f1e6") + path("M1100 472 L1250 410 L1400 472 Z", "#5a4030")
    b += rect(1190, 500, 40, 80, "#8a3a2a") + rect(1280, 500, 40, 80, "#8a3a2a")
    b += ell(1480, 580, 90, 42, "#d6b35e") + line(1420, 560, 1540, 600, "#b8903a", 2, op(.6))
    b += rect(200, 606, 180, 40, "#2e3a4a", 4) + path("M200 616 Q230 576 290 581 L330 616 Z", "#5a4a3a")
    b += line(380, 640, 470, 650, "#4a3020", 8)
    b += circ(240, 696, 46, "none", 'stroke="#2a2020" stroke-width="8"') + circ(340, 696, 46, "none", 'stroke="#2a2020" stroke-width="8"')
    return b


# ---------------------------------------------------------------- 1115: the vineyard and the almond garden
def b11_vineyard_garden():
    b = vgrad(0, 0, W, 330, "#8cc0e2", "#e0f0f4")
    b += cloud(1280, 100, .6, o=.7) + cloud(200, 80, .5, o=.6)
    b += path("M0 330 L220 240 L420 300 L640 220 L860 300 L1060 230 L1280 300 L1500 240 L1600 280 L1600 340 L0 340 Z", "#8a98aa")
    b += vgrad(0, 330, W, 570, "#b87a4a", "#7a4a2a")
    V = (800, 400)
    # the vineyard rows, converging to the middle of the picture
    for i in range(-14, 16):
        xb = 800 + i * 130
        b += line(xb, 900, 800 + (xb - 800) * .08, 420, "#6a3a1a", 3, op(.5))
    for i in range(-14, 16):
        xb = 800 + i * 130
        for t in [k / 10 for k in range(1, 10)]:
            px = xb + (V[0] - xb) * t
            py = 900 + (V[1] - 900) * t
            s = 1 - .78 * t
            col = ("#b5652a", "#c89a3a", "#9a8a3a")[(i + int(t * 10)) % 3]
            b += ell(px, py, 34 * s, 14 * s, col, op(.85))
    # the almond and fruit alley, mostly bare, running to the farm
    for side, (ax, ay, bx, by) in enumerate(((160, 900, 700, 420), (1440, 900, 900, 420))):
        for k in range(9):
            t = k / 9
            px = ax + (bx - ax) * t
            py = ay + (by - ay) * t
            s = 1 - .8 * t
            h = 300 * s + 30
            b += rect(px - 4 * s, py - h * .5, 8 * s, h * .5, "#4a3420")
            for j, (dx, dy) in enumerate(((-.3, -.7), (.2, -.8), (0, -.95))):
                col = ("#c98a3a", "#d8a84a", "#a86a2a")[j]
                b += ell(px + dx * 90 * s, py - h * .5 + dy * 70 * s, 64 * s, 40 * s, col, op(.7))
            if k % 3 == 0:
                for n in range(8):
                    b += circ(px + ((n * 37) % 90 - 45) * s, py - h * .6 + ((n * 23) % 60 - 20) * s, 5 * s, "#7a7a4a")
    # the farmhouse in the middle distance, pumpkins on its porch
    b += _b11_gable_house(690, 450, 220, 120, wall="#f5efe2")
    b += rect(680, 452, 240, 14, "#8a6a44")
    for x in range(700, 900, 22):
        b += ell(x, 448, 9, 7, "#e8882a")
    # the courtyard: the two unharnessed bay horses and the cart, no driver
    b += rect(620, 462, 340, 24, "#b89a68")
    b += horse(560, 560, .5, 1, col="#6a3c24")
    b += horse(1010, 560, .46, -1, col="#5a3018")
    b += rect(1000, 500, 130, 26, "#8a6a44") + line(1000, 512, 960, 540, "#6a4a2c", 6)
    b += circ(1030, 556, 26, "none", 'stroke="#4a3020" stroke-width="7"') + circ(1120, 556, 26, "none", 'stroke="#4a3020" stroke-width="7"')
    return b


# ---------------------------------------------------------------- 1117: the village of Paarl panorama
def b11_terrace_panorama():
    b = vgrad(0, 0, W, 400, "#63a6dc", "#c8e6f4")
    b += cloud(560, 80, .9) + cloud(1280, 130, .8) + cloud(140, 240, .6, o=.8)
    b += glow(1200, 150, 500, "#fff8e0", .22)
    # the distant range at the right
    b += path("M800 420 L900 370 L1000 400 L1160 340 L1320 390 L1460 350 L1600 380 L1600 470 L800 470 Z", "#8aa0bc")
    # the green rounded granite mountain at the left, in the light
    b += path("M-20 640 C40 420 160 260 300 200 C420 150 520 190 560 260 C620 360 660 480 700 640 Z", "#5f9a4c")
    b += path("M120 420 C200 330 300 300 360 300 M380 470 C430 380 470 330 520 320", "none", "#4a7e3c", 5, op(.6))
    for x, y, rx, ry in ((250, 300, 26, 12), (420, 236, 18, 9), (330, 360, 30, 10), (520, 290, 14, 6)):
        b += ell(x, y, rx, ry, "#e4f0e0", op(.7)) + ell(x - 4, y - 3, rx * .5, ry * .4, "#ffffff", op(.8))
    b += ell(360, 420, 40, 10, "#c8e4f0", op(.5)) + ell(250, 480, 30, 8, "#c8e4f0", op(.45))
    # the small town spread over the slope, in an amphitheatre
    b += vgrad(0, 430, W, 340, "#7aa85a", "#5f8c44")
    r = R(55)
    houses = []
    for _ in range(170):
        x = r.uniform(560, 1560)
        y = 440 + (x - 560) * .0 + r.uniform(0, 200)
        houses.append((x, y, r.uniform(14, 24), r.uniform(12, 20)))
    for x, y, w, h in sorted(houses, key=lambda q: q[1]):
        sc = .6 + (y - 440) / 260 * .6
        w, h = w * sc, h * sc
        b += rect(x, y - h, w, h, "#f6f0e2") + path(f"M{x-2:.0f} {y-h:.0f} L{x+w/2:.0f} {y-h-h*.5:.0f} L{x+w+2:.0f} {y-h:.0f} Z", "#b8583a")
    # trees dotted between the houses
    for _ in range(60):
        x, y = r.uniform(560, 1560), r.uniform(440, 640)
        b += ell(x, y, r.uniform(5, 10), r.uniform(4, 7), r.choice(["#3f6a34", "#4e7a3c", "#2e5a2c"]))
    # the vineyards and maize fields in strips
    for k in range(14):
        y0 = 640 + k * 12
        x0 = r.uniform(560, 1000)
        ln = r.uniform(260, 520)
        col = r.choice(["#9ab050", "#d6b84a", "#7aa040", "#b4c460"])
        b += path(f"M{x0:.0f} {y0} L{x0+ln:.0f} {y0-8} L{x0+ln:.0f} {y0+4} L{x0:.0f} {y0+14} Z", col, e=op(.9))
    # the nearer hills and the road turning down at the bottom
    b += hill(700, "#6f9a48", 41, amp=14, h=900)
    b += path("M620 900 C700 820 780 780 860 760 C940 740 1000 700 1040 640 L1080 650 C1050 720 1000 790 900 830 C800 870 720 900 680 900 Z", "#d7b98c")
    b += path("M1040 640 C1000 700 940 740 860 760", "none", "#b8985c", 3, op(.6))
    return b

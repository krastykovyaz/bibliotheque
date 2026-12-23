from fp_common import *
import math


# ---------------------------------------------------------------- small local helpers (prefix _b13_)
def _b13_leaf(bx, by, tx, ty, w, col, e=""):
    """A pointed leaf or blade from (bx, by) to (tx, ty); w = half width."""
    mx, my = (bx + tx) / 2, (by + ty) / 2
    dx, dy = tx - bx, ty - by
    L = math.hypot(dx, dy) or 1.0
    px, py = -dy / L * w, dx / L * w
    return path(f"M{bx:.1f} {by:.1f} Q{mx + px:.1f} {my + py:.1f} {tx:.1f} {ty:.1f} Q{mx - px:.1f} {my - py:.1f} {bx:.1f} {by:.1f} Z", col, e=e)


def _b13_grass(x, base, h, col, lean=0.0):
    """A tuft of three long dry blades rising from (x, base)."""
    out = ""
    for dx in (-10, 0, 10):
        tx = x + dx + lean * h
        ty = base - h * (1 - abs(dx) / 40)
        out += path(f"M{x + dx * .3:.0f} {base:.0f} Q{x + dx * .5:.0f} {base - h * .55:.0f} {tx:.0f} {ty:.0f}", "none", col, 3)
    return out


def _b13_bush(x, y, rr):
    """A dark thorny scrub bush, a cluster of blobs with spiky twigs."""
    r = R(int(abs(x) * 31 + abs(y)) + 7)
    b = ""
    for dx, dy, k in ((-0.55, 0.15, .8), (0.0, -0.2, 1.0), (0.55, 0.12, .85), (0.1, 0.35, .7), (-0.2, 0.1, .9)):
        b += ell(x + dx * rr, y + dy * rr, rr * k * .7, rr * k * .55, r.choice(["#3f4a2a", "#4a5632", "#354024"]))
    for _ in range(9):
        a = r.uniform(0, 2 * math.pi)
        px, py = x + math.cos(a) * rr * .9, y + math.sin(a) * rr * .7
        b += line(px, py, px + math.cos(a) * 9, py + math.sin(a) * 9, "#1e2414", 2)
    return b


def _b13_heap(cx, base, rx, ry, seed=1):
    """Snake Hill: a dome of grey-brown boulders on a flat base, crowded with bushes, dark crevices at its foot."""
    r = R(seed)
    b = ell(cx, base, rx * 1.03, 22, "#5a5048")
    cols = ["#8a7e70", "#7a6e62", "#9c8f7e", "#6a6054", "#a89a86"]
    stones = []
    for _ in range(190):
        a = r.uniform(math.pi, 2 * math.pi)
        u = math.sqrt(r.random()) * .96
        x = cx + math.cos(a) * rx * u
        y = base + math.sin(a) * ry * u - 4
        stones.append((y, x, r.uniform(12, 30) * (rx / 380) ** .5, r.choice(cols)))
    for y, x, rad, col in sorted(stones):
        b += ell(x, y, rad, rad * .72, col) + ell(x + rad * .3, y - rad * .35, rad * .5, rad * .24, "#ffffff", op(.14))
    for _ in range(7):
        a = r.uniform(math.pi * 1.15, math.pi * 1.85)
        u = r.uniform(.5, .85)
        b += ell(cx + math.cos(a) * rx * u, base + math.sin(a) * ry * u, 13, 7, "#1e1812", op(.9))
    for _ in range(24):
        a = r.uniform(math.pi, 2 * math.pi)
        u = r.uniform(.45, .95)
        b += _b13_bush(cx + math.cos(a) * rx * u, base + math.sin(a) * ry * u - 8, r.uniform(16, 30) * (rx / 380) ** .5)
    return b


def _b13_aloe(x, y, s=1.0):
    """An aloe rosette: pointed fleshy leaves fanning up from (x, y)."""
    b = ""
    for ang, L in ((-168, 130), (-140, 160), (-112, 120), (-88, 150), (-62, 118), (-36, 146), (-12, 100)):
        a = math.radians(ang)
        tx, ty = x + math.cos(a) * L * s, y + math.sin(a) * L * s
        b += _b13_leaf(x, y, tx, ty, 20 * s, "#6e8a4e")
        b += _b13_leaf(x, y, x + (tx - x) * .8, y + (ty - y) * .8, 6 * s, "#9ab06a", e=op(.6))
    return b


def _b13_canopy(cx, cy, rx, ry, seed, cols, n=40, fruit=(), fruit_n=0):
    """A tree crown built from random blobs inside an ellipse, with optional fruit."""
    r = R(seed)
    b = ""
    for _ in range(n):
        a = r.uniform(0, 2 * math.pi)
        d = math.sqrt(r.random())
        b += ell(cx + math.cos(a) * rx * d, cy + math.sin(a) * ry * d, r.uniform(.14, .26) * rx, r.uniform(.12, .22) * ry, r.choice(cols))
    for _ in range(fruit_n):
        a = r.uniform(0, 2 * math.pi)
        d = math.sqrt(r.random()) * .9
        b += circ(cx + math.cos(a) * rx * d, cy + math.sin(a) * ry * d, r.uniform(6, 10), r.choice(fruit))
    return b


def _b13_facade(xin, base, w, h, side, wall):
    """One low white Cape-Dutch house front: curved gable, green shutters, a door. xin = inner edge, next to the road."""
    x0 = xin - w if side < 0 else xin
    cx = x0 + w / 2
    top = base - h
    gh = h * .34
    b = rect(x0, top, w, h, wall)
    b += path(f"M{cx - w * .36:.0f} {top:.0f} C{cx - w * .24:.0f} {top - gh * .45:.0f} {cx - w * .14:.0f} {top - gh * .5:.0f} {cx:.0f} {top - gh:.0f} "
              f"C{cx + w * .14:.0f} {top - gh * .5:.0f} {cx + w * .24:.0f} {top - gh * .45:.0f} {cx + w * .36:.0f} {top:.0f} Z", wall, e='stroke="#c9bda4" stroke-width="2"')
    b += rect(x0 - w * .03, top - 3, w * 1.06, 6, "#c9bda4")
    wy = top + h * .2
    for fx in (.14, .42, .70):
        wx = x0 + w * fx
        b += rect(wx, wy, w * .14, h * .24, "#2e3a40") + rect(wx - w * .05, wy, w * .04, h * .24, "#5f8a5a") + rect(wx + w * .15, wy, w * .04, h * .24, "#5f8a5a")
    for fx in (.14, .70):
        wx = x0 + w * fx
        b += rect(wx, base - h * .42, w * .14, h * .2, "#2e3a40") + rect(wx - w * .05, base - h * .42, w * .04, h * .2, "#5f8a5a") + rect(wx + w * .15, base - h * .42, w * .04, h * .2, "#5f8a5a")
    b += rect(cx - w * .07, base - h * .36, w * .14, h * .36, "#5f8a5a")
    b += rect(x0 - w * .02, base - h * .05, w * 1.04, h * .05, "#b8ac94")
    return b


# ---------------------------------------------------------------- 1304: Snake Hill (late afternoon)
def b13_snake_hill():
    b = vgrad(0, 0, W, 600, "#c3d4de", "#f2d69a", "#f8e6b8")
    b += glow(1380, 300, 420, "#ffe2a0", .55)
    for x, y, rx in ((260, 190, 260), (900, 130, 320), (1380, 240, 220), (620, 300, 200)):
        b += ell(x, y, rx, 7, "#ffffff", op(.55)) + ell(x + 40, y - 18, rx * .5, 4, "#ffffff", op(.45))
    b += hill(420, "#8ea2ad", 41, 18)
    b += hill(490, "#7b6f95", 42, 16)
    b += vgrad(0, 540, W, 360, "#c9a06c", "#8c5c36")
    b += _b13_heap(800, 660, 380, 270, seed=5)
    # a tiny dark S-curve far on a rock (a snake, only a hint)
    b += path("M1020 470 q6 -8 12 0 t12 0 t12 0", "none", "#2a2018", 3)
    # the sandy red-brown track with its ruts, running left to right
    b += path("M0 760 Q700 700 1600 730 L1600 900 L0 900 Z", "#a86e44")
    b += line(-20, 790, 1620, 812, "#6a4224", 12, op(.45)) + line(-20, 850, 1620, 866, "#6a4224", 12, op(.4))
    b += line(-20, 820, 1620, 838, "#c08a58", 6, op(.4))
    # tall tan grass and aloes at the left edge
    for x, h in ((60, 230), (170, 180), (300, 120), (1420, 170), (1510, 230)):
        b += _b13_grass(x, 900, h, "#c9a46a", lean=-.08 if x < 800 else .08)
    b += _b13_aloe(-10, 860, 1.25) + _b13_aloe(120, 900, .8)
    return b


# ---------------------------------------------------------------- 1309: Worcester, the clean street
def b13_worcester_street():
    b = vgrad(0, 0, W, 520, "#9cc2e4", "#d9e6ee", "#f6e2b0")
    # the high bare rose-violet mountain wall at the end of the street
    b += path("M-20 520 L-20 360 C120 330 220 300 330 300 C430 280 520 250 640 262 C740 226 800 236 860 252 C960 230 1060 280 1160 286 "
              "C1260 268 1340 304 1420 300 C1500 292 1560 318 1620 326 L1620 520 Z", "#c59ab4")
    b += path("M-20 520 L-20 430 C160 400 300 404 460 436 C620 404 760 420 900 452 C1040 420 1200 430 1340 456 C1460 440 1560 452 1620 460 L1620 520 Z", "#a883a6")
    b += ell(820, 240, 110, 9, "#fff6ee", op(.85)) + ell(1180, 280, 90, 7, "#fff6ee", op(.7)) + ell(380, 306, 80, 6, "#fff6ee", op(.6))
    # the swept pale sand road running away to the vanishing point (800, 508)
    b += path("M775 508 L825 508 L1800 900 L-200 900 Z", "#e9d8b0")
    b += path("M-200 900 L300 900 L790 508 L775 508 Z", "#000000", e=op(.06))
    # narrow stone water channels on both sides, reflecting the sky
    for side in (-1, 1):
        inner = lambda y: 800 + side * 2.5 * (y - 500)
        outer = lambda y: 800 + side * 2.9 * (y - 500)
        b += path(f"M{inner(508):.0f} 508 L{outer(508):.0f} 508 L{outer(900):.0f} 900 L{inner(900):.0f} 900 Z", "#9cc0d6")
        for k in range(14):
            yy = 520 + k * k * 4.2
            b += line(inner(yy) + (outer(yy) - inner(yy)) * .3, yy, inner(yy) + (outer(yy) - inner(yy)) * .6, yy, "#eef6fb", 2, op(.6))
    # low white houses along both sides, nearer ones larger
    bases = (520, 548, 582, 624, 672, 728, 790)
    for base in bases:
        f = (base - 480) / 420
        for side in (-1, 1):
            xin = 800 + side * 2.9 * (base - 500)
            wall = "#fbf8f0" if (base + side) % 2 else "#f1ead8"
            b += _b13_facade(xin, base, 640 * f, 320 * f, side, wall)
    # a few oaks lining the street
    for base, side in ((600, -1), (640, 1), (700, -1), (730, 1)):
        f = (base - 480) / 420
        b += tree(800 + side * 2.7 * (base - 500), base, 420 * f, trunk="#4a3424", leaf=("#6f8f5a", "#7d9a62", "#5a7a4a"), seed=base)
    # the hitching post and the empty bench
    b += rect(1466, 700, 12, 90, "#5a3c26") + rect(1440, 728, 60, 8, "#5a3c26")
    b += rect(1300, 684, 90, 10, "#7a5a3a", 2) + rect(1304, 694, 8, 24, "#5a3c26") + rect(1378, 694, 8, 24, "#5a3c26")
    return b


# ---------------------------------------------------------------- 1310: the judge's old garden
def b13_judges_garden():
    b = vgrad(0, 0, W, 600, "#a9d2e4", "#e8f1d8")
    # lawn
    b += vgrad(0, 560, W, 340, "#7a9e4c", "#2f5a2c")
    # the white two-storey Dutch house with its high stoop and closed green jalousies
    b += rect(860, 330, 520, 260, "#f3ead6") + path("M840 336 L1120 196 L1400 336 Z", "#7a4a3a")
    for wx, wy, wh in ((900, 360, 72), (1000, 360, 72), (1200, 360, 72), (1300, 360, 72), (900, 470, 84), (1000, 470, 84), (1200, 470, 84), (1300, 470, 84)):
        b += rect(wx, wy, 46, wh, "#4f7a52")
        b += "".join(line(wx, wy + k * 9, wx + 46, wy + k * 9, "#2e4e34", 2, op(.8)) for k in range(1, wh // 9))
    b += rect(1090, 460, 60, 130, "#4f7a52") + rect(1060, 590, 120, 22, "#e4d6b8") + rect(1040, 612, 160, 14, "#d6c8a8") + rect(1020, 626, 200, 14, "#c8b898")
    # huge oaks at the left and right edges
    b += rect(200, 330, 60, 300, "#4a3424") + _b13_canopy(230, 220, 330, 230, 3, ["#2f5a34", "#3c6a3c", "#264a2c"], n=46)
    b += rect(1470, 300, 54, 260, "#4a3424") + _b13_canopy(1500, 190, 260, 200, 7, ["#2f5a34", "#3c6a3c", "#264a2c"], n=40)
    # giant pear and peach trees heavy with fruit
    b += rect(626, 400, 26, 150, "#4a3424") + _b13_canopy(640, 330, 150, 120, 11, ["#3d6b34", "#4d7d3a", "#2e5a2c"], n=34, fruit=("#c8c464", "#d8c85a"), fruit_n=50)
    b += rect(406, 430, 24, 120, "#4a3424") + _b13_canopy(420, 360, 120, 96, 13, ["#3d6b34", "#4d7d3a", "#2e5a2c"], n=30, fruit=("#f0a080", "#f4b08a", "#e88a6a"), fruit_n=40)
    # dappled sunlight through the leaves
    r = R(21)
    for _ in range(26):
        b += ell(r.uniform(300, 1300), r.uniform(200, 560), r.uniform(20, 46), r.uniform(10, 20), "#d8ef8a", op(.22))
    # the gravel path winding from the front to the stoop
    b += path("M740 900 C760 820 700 760 800 720 C900 680 1000 700 1110 650 L1140 662 C1040 720 920 740 860 780 C820 820 880 860 900 900 Z", "#d8cdb2")
    # clipped hedges
    b += rect(-20, 610, 470, 60, "#2a5a2a", 26) + rect(1180, 610, 440, 60, "#2a5a2a", 26)
    b += line(-10, 618, 440, 618, "#4a8a44", 4, op(.7)) + line(1190, 618, 1610, 618, "#4a8a44", 4, op(.7))
    # flower beds with rose bushes
    b += ell(520, 790, 170, 40, "#5a3a2a")
    for _ in range(40):
        x, y = r.uniform(380, 660), r.uniform(766, 812)
        b += circ(x, y, 4, r.choice(["#f4f0e8", "#f2c4d0", "#e8a0b0"]))
    for x, y in ((380, 820), (1400, 780), (560, 680)):
        b += ell(x, y + 8, 34, 14, "#2e5a2a") + circ(x - 14, y, 9, "#c8384a") + circ(x + 10, y - 4, 10, "#d84a5a") + circ(x + 2, y + 4, 7, "#e8a0a8")
    # the vine arbour on the left
    b += rect(60, 540, 16, 230, "#6a4a2c") + rect(300, 540, 16, 230, "#6a4a2c") + rect(60, 536, 256, 14, "#6a4a2c")
    b += "".join(line(60 + k * 30, 550, 60 + k * 30, 650, "#5a3c24", 2, op(.6)) for k in range(1, 9))
    b += "".join(line(66, 560 + k * 30, 310, 560 + k * 30, "#5a3c24", 2, op(.6)) for k in range(3))
    for _ in range(60):
        x, y = r.uniform(64, 312), r.uniform(548, 652)
        b += ell(x, y, 13, 9, r.choice(["#4e8a3a", "#3e7a34", "#5e9a46"]), op(.9))
    b += ell(190, 790, 150, 30, "#0f2a18", op(.35))
    # the dark-green garden bench in the shade
    b += rect(1140, 722, 140, 16, "#2e4e34", 4) + rect(1140, 690, 140, 12, "#2e4e34", 4) + rect(1150, 738, 12, 40, "#2e4e34") + rect(1262, 738, 12, 40, "#2e4e34")
    # fallen peaches on the grass
    for x, y in ((720, 840), (1040, 820), (860, 880), (1300, 860)):
        b += circ(x, y, 9, "#f0b48a") + circ(x - 2, y - 2, 3, "#fbe0c0", op(.8))
    # sunlit patches and deep shade in front
    b += ell(820, 700, 160, 40, "#fff2b0", op(.18)) + ell(580, 860, 120, 30, "#fff2b0", op(.2)) + ell(1300, 880, 150, 36, "#fff2b0", op(.18))
    b += ell(120, 860, 420, 170, "#0f2a18", op(.3))
    return b


# ---------------------------------------------------------------- 1316: the secretary bird on the veld
def b13_secretary_bird():
    b = vgrad(0, 0, W, 560, "#b7d6ea", "#e9f1e4", "#f7efd8")
    b += hill(470, "#8da9c4", 51, 18) + hill(520, "#a48a64", 52, 14)
    b += vgrad(0, 540, W, 360, "#d6b272", "#b08648")
    # Snake Hill, small, at the right
    b += _b13_heap(1290, 600, 170, 120, seed=53)
    # golden-tan grass tufts across the plain
    r = R(61)
    for _ in range(110):
        x, y = r.uniform(0, W), r.uniform(630, 900)
        h = 40 + (y - 630) * .25
        b += _b13_grass(x, y, h, r.choice(["#c9a050", "#e0bc66", "#b8904a"]), lean=r.uniform(-.15, .15))
    # dew sparkle
    for _ in range(90):
        b += circ(r.uniform(0, W), r.uniform(600, 880), r.uniform(1.6, 2.8), "#ffffff", op(f"{r.uniform(.4, .9):.2f}"))
    # the secretary bird, feet at (560, 800), facing right
    bird = path("M-40 -270 L-160 -300 L-156 -286 L-30 -250 Z", "#a0a0a8")
    bird += path("M-40 -262 L-196 -236 L-190 -218 L-34 -238 Z", "#8e8e96")
    bird += ell(-190, -226, 16, 6, "#1e1e22") + ell(-156, -294, 12, 6, "#1e1e22")
    bird += line(-4, -214, -12, -6, "#e0906a", 9) + line(-12, -6, 6, -4, "#e0906a", 7)
    bird += path("M16 -206 L48 -132 L22 -96", "none", "#e0906a", 9) + line(22, -96, 42, -100, "#e0906a", 7)
    bird += ell(0, -236, 30, 24, "#2a2a2e")
    bird += ell(12, -258, 96, 48, "#a8a8b0") + ell(60, -250, 46, 38, "#cfcfd6", op(.7))
    bird += path("M-54 -270 Q10 -340 96 -282 Q40 -244 -54 -236 Z", "#6e6e78")
    for tx, ty in ((60, -470), (76, -492), (92, -478), (108, -458)):
        bird += line(120, -422, tx, ty, "#17171c", 4)
    bird += path("M88 -292 Q118 -360 128 -402", "none", "#b4b4bc", 26)
    bird += ell(134, -414, 22, 18, "#c8c8d0") + ell(140, -404, 9, 6, "#d86a3a", op(.7))
    bird += path("M152 -424 L178 -410 Q172 -398 160 -402 L152 -404 Z", "#2a2a30") + circ(144, -420, 3.6, "#d04a22")
    b += ell(560, 800, 150, 14, "#6a4a20", op(.25))
    b += g(bird, 560, 800, .9)
    # foreground thorn bushes and a faint cart track at the bottom right
    b += _b13_bush(120, 860, 90) + _b13_bush(1400, 860, 70)
    b += path("M1080 900 Q1260 830 1600 812 L1600 826 Q1280 846 1140 900 Z", "#c4a070", e=op(.55))
    return b


# ---------------------------------------------------------------- 1321: the night snake on the door
def b13_snake_on_door():
    b = rect(0, 0, W, H, "#b49c7c")
    b += rect(0, 0, W, 80, "#9c8468")
    # the warm low light from the left
    b += glow(0, 600, 900, "#ffb060", .35)
    b += vgrad(0, 800, W, 100, "#8a7450", "#5a4a30")
    # the door frame and the weathered planks
    b += rect(352, 40, 816, 800, "#3a2c22", 6)
    for i in range(8):
        x = 380 + i * 100
        col = ["#7a6a5a", "#6f604f", "#857461", "#74644f"][i % 4]
        b += rect(x, 60, 96, 780, col) + line(x, 60, x, 840, "#3a2c22", 4, op(.7))
    for x, y, rx, ry in ((480, 300, 14, 22), (720, 640, 16, 24), (980, 220, 12, 18), (640, 180, 8, 12)):
        b += ell(x, y, rx, ry, "#5a4a3a", op(.7))
    for i in range(14):
        y = 80 + i * 56
        b += path(f"M390 {y} C500 {y - 10} 600 {y + 10} 720 {y} S 940 {y - 8} 1130 {y + 4}", "none", "#4a3c30", 2, op(.15))
    # the long shadow from the left edge of the door
    b += path("M380 60 L470 60 L540 840 L380 840 Z", "#000000", e=op(.10))
    # the lock plate and the iron handle
    b += rect(930, 420, 110, 190, "#2a2420", 10) + circ(985, 470, 9, "#8a7a5a") + rect(980, 500, 10, 26, "#0a0806", 4) + circ(985, 500, 8, "#0a0806")
    b += rect(1040, 486, 160, 18, "#1e1c1e", 9) + circ(1200, 495, 10, "#1e1c1e")
    b += ell(1010, 520, 26, 10, "#6a3a22", op(.35))
    # the thin tape tied to the handle, and the snake hanging from it
    b += line(1090, 504, 1090, 526, "#e8dcc0", 6)
    body = "M1090 526 C1070 580 1108 630 1088 690 C1068 748 1104 796 1086 840"
    b += path(body, "none", "#d6c196", 22)
    for x, y in ((1086, 570), (1100, 604), (1084, 640), (1094, 676), (1086, 716), (1098, 752), (1088, 790), (1086, 826)):
        b += ell(x, y, 12, 8, "#8a6a44", op(.85))
    b += ell(1084, 856, 19, 14, "#d6c196") + line(1072, 852, 1080, 856, "#4a3a2a", 2) + line(1088, 852, 1096, 854, "#4a3a2a", 2)
    # the stone sill, the glass jar and the saucer with a lit cigar, beside the door on the right
    b += rect(1180, 650, 380, 36, "#9a9288", 6) + rect(1180, 686, 380, 10, "#6a6258")
    b += rect(1236, 572, 78, 80, "#d8ecef", 10, op(.45)) + rect(1250, 556, 50, 20, "#c8dadc", 4, op(.6))
    b += rect(1244, 620, 60, 30, "#dfeef0", e=op(.6))
    b += ell(1420, 640, 70, 14, "#e8e0cc") + ell(1420, 636, 50, 9, "#fbf6ea")
    b += rect(1370, 622, 96, 12, "#8a5a2a", 5) + rect(1462, 622, 6, 12, "#e0603a") + circ(1468, 628, 6, "#ffb040")
    b += path("M1466 618 C1480 590 1446 570 1466 538 C1478 518 1458 500 1468 470", "none", "#e8e2d8", 4, op(.6))
    b += path("M1458 614 C1446 588 1470 566 1450 540", "none", "#e8e2d8", 3, op(.4))
    # the stone step at the bottom right with a few grass blades
    b += path("M1160 900 L1190 816 L1600 800 L1600 900 Z", "#9c9488") + path("M1190 816 L1600 800", "none", "#c8c0b0", 3)
    for x, h in ((1260, 60), (1400, 80), (1530, 90)):
        b += _b13_grass(x, 900, h, "#6a7a3a")
    return b

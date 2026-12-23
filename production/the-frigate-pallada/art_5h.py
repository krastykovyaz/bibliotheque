#!/usr/bin/env python3
"""The Frigate Pallada, block 5 (II.48-82: Madeira): the illustrations WITHOUT people (art_5.py imports this module as H5)."""
from fp_common import *

MTN_FUNCHAL = "M-60 700 C80 480 220 300 400 160 C520 60 680 20 800 36 C940 52 1040 140 1160 220 C1290 300 1420 330 1660 360 L1660 700 Z"
MTN_ROAD_EDGE = [(0, 700), (360, 470), (1040, 300), (1600, 260)]


# ---------------------------------------------------------------- common helpers
def h5_clip(d, inner):
    cid = artlib._id()
    return f'<defs><clipPath id="{cid}"><path d="{d}"/></clipPath></defs><g clip-path="url(#{cid})">{inner}</g>'


def h5_terraces(y0, y1, seed, cols, x0=-60, x1=1660, step=24):
    """Horizontal vineyard terrace bands with a slight curve; clip them to a slope."""
    r = R(seed)
    b, yy = "", y0
    while yy < y1:
        b += path(f"M{x0} {yy + r.uniform(-4, 4):.0f} Q{(x0 + x1) / 2:.0f} {yy - r.uniform(6, 14):.0f} {x1} {yy + r.uniform(-6, 6):.0f} "
                  f"L{x1} {yy + step:.0f} Q{(x0 + x1) / 2:.0f} {yy + step - r.uniform(4, 10):.0f} {x0} {yy + step:.0f} Z", r.choice(cols))
        b += path(f"M{x0} {yy + step:.0f} Q{(x0 + x1) / 2:.0f} {yy + step - 8:.0f} {x1} {yy + step + 2:.0f}", "none", "#2e4e24", 2, op(.45))
        yy += step
    for _ in range(int((x1 - x0) / 14)):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        b += line(x, y, x + 6, y, "#c8d870", 2, op(.35))
    return b


def h5_villa(x, y, s=1.0, wall_="#f4ecd8", roof="#b8502e"):
    b = rect(-46, -54, 92, 54, wall_) + path("M-56 -52 L0 -80 L56 -52 Z", roof)
    b += rect(-32, -40, 14, 20, "#3f7a4a") + rect(18, -40, 14, 20, "#3f7a4a") + rect(-6, -26, 12, 26, "#6a4a30")
    return g(b, x, y, s)


def h5_palm(x, y, h=160, s=1.0):
    b = path(f"M-6 0 Q4 {-h * .5:.0f} 0 {-h:.0f}", "none", "#6a5238", 10)
    for ang in (-170, -130, -90, -50, -10):
        a = math.radians(ang)
        b += path(f"M0 {-h:.0f} Q{math.cos(a) * h * .35:.0f} {-h + math.sin(a) * h * .35 - 30:.0f} {math.cos(a) * h * .6:.0f} {-h + math.sin(a) * h * .4 + 40:.0f}",
                  "none", "#3f7a3a", 8)
    return g(b, x, y, s)


def h5_cyp(x, y, h, col="#23462a"):
    return ell(x, y - h * .5, h * .09, h * .5, col)


def h5_town(x0, x1, base, seed, hmin=34, hmax=70, s_scale=1.0):
    r = R(seed)
    b, x = "", x0
    while x < x1:
        w, h = r.uniform(34, 66) * s_scale, r.uniform(hmin, hmax) * s_scale
        b += rect(x, base - h, w, h, r.choice(["#fbf7ec", "#f4eee0", "#ece4d0"]))
        b += path(f"M{x - 4:.0f} {base - h:.0f} L{x + w / 2:.0f} {base - h - r.uniform(14, 24) * s_scale:.0f} L{x + w + 4:.0f} {base - h:.0f} Z",
                  r.choice(["#b8483a", "#c85a40", "#9a3a30"]))
        b += rect(x + w * .22, base - h * .62, 8, 10, "#5a7a9a", 0, op(.7)) + rect(x + w * .6, base - h * .62, 8, 10, "#5a7a9a", 0, op(.7))
        x += w + r.uniform(2, 8)
    return b


def h5_coil(x, y, r, col="#b88a4a"):
    b = ""
    for i in range(5):
        k = 1 - i * .16
        b += ell(x, y, r * k, r * .28 * k, "none", f'stroke="{col}" stroke-width="7"')
    return b


def h5_boat(x, y, s=1.0, flip=1):
    """Empty rowing boat, bow right (the oars lie in it)."""
    b = ell(0, 26, 230, 14, "#0a2a4a", op(.28))
    b += line(-60, -46, -150, 30, "#7a5a38", 7) + line(70, -46, 150, 30, "#7a5a38", 7)
    b += path("M-210 -48 Q-170 18 -20 26 Q150 24 230 -66 L212 -46 Z", "#c8d4dc")
    b += path("M-210 -48 Q-170 18 -20 26 Q150 24 230 -66 L226 -52 Q130 -30 -20 -22 Q-160 -24 -204 -38 Z", "#b8483a")
    b += path("M-210 -48 L226 -62", "none", "#7a5a38", 7)
    return g(b, x, y, s, flip)


# ---------------------------------------------------------------- II.48: the first sight of Madeira
def b5_madeira_rises():
    r = R(41)
    b = vgrad(0, 0, W, 530, "#6ec0e6", "#bfe6ee", "#fbe6cc")
    b += cloud(640, 150, .9, "#ffe2ea", .9) + cloud(1180, 100, .7, "#fff4f6", .9) + cloud(120, 80, .55, "#fff0f4", .85)
    b += glow(250, 500, 420, "#ffe9a8", .6) + circ(250, 492, 62, "#fff4c8")
    isl = ("M930 540 C960 470 1000 430 1040 420 C1080 380 1120 300 1180 270 C1230 250 1260 300 1300 330 "
           "C1340 300 1380 240 1430 250 C1480 260 1510 330 1560 360 C1590 380 1610 400 1640 410 L1640 540 Z")
    b += path(isl, "#8e90c4")
    b += path("M900 540 C1000 505 1200 492 1400 505 C1500 512 1600 500 1640 500 L1640 540 Z", "#c8c4e8", e=op(.8))
    b += ell(1192, 282, 46, 9, "#ffffff", op(.7)) + ell(1432, 262, 40, 8, "#ffffff", op(.6)) + ell(1290, 332, 60, 7, "#ffffff", op(.4))
    # sea: turquoise near the ship, deep blue far away
    b += vgrad(0, 530, W, 370, "#3cc2c4", "#2a8ab8", "#1a4f8a")
    for i in range(16):
        y = 560 + i * i * .9 + i * 5
        x0 = r.uniform(-200, 300)
        length = 220 + i * 40
        b += path(f"M{x0:.0f} {y:.0f} Q{x0 + length / 2:.0f} {y - 6:.0f} {x0 + length:.0f} {y:.0f}", "none", "#9ff0e8", 3 + i * .15,
                  op(f"{.25 + r.uniform(0, .2):.2f}"))
    # gold glitter under the low sun
    for _ in range(170):
        y = 548 + r.random() ** 1.4 * 330
        spread = 40 + (y - 530) * .45
        x = 250 + r.gauss(0, spread * .5)
        b += ell(x, y, 4 + (y - 530) * .02 + r.uniform(0, 6), 1.8 + (y - 530) * .004, "#ffe08a", op(f"{r.uniform(.4, .9):.2f}"))
    # foreground: the white bulwark with its low rail and a rope coil at the left
    b += rect(0, 806, W, 94, "#efe8d8") + rect(0, 798, W, 9, "#e6d9a0") + rect(0, 896, W, 4, "#c8bca8")
    b += "".join(rect(x, 826, 48, 34, "#2a2622") for x in range(120, W, 230))
    b += rect(0, 744, W, 14, "#b89060", 3) + rect(0, 756, W, 10, "#8a6a44")
    b += "".join(rect(x, 756, 9, 44, "#8a6a44") for x in range(40, W, 120))
    b += h5_coil(130, 868, 64)
    return b


# ---------------------------------------------------------------- II.50: Funchal from the sea
def b5_funchal_from_sea():
    b = vgrad(0, 0, W, 720, "#1f5fae", "#4a8ed0", "#9fd0ee")
    b += ell(1420, 560, 160, 16, "#ffffff", op(.2))  # faint haze at the shore
    b += path(MTN_FUNCHAL, "#3f7a3a")
    inner = ""
    # the dark forest ridges and the bright terraces, clipped to the mountain
    inner += ell(300, 360, 160, 80, "#2c5a2c", op(.5)) + ell(900, 180, 180, 60, "#2c5a2c", op(.5)) + ell(1300, 380, 160, 60, "#2c5a2c", op(.45))
    inner += h5_terraces(60, 700, 11, ["#5d8a3c", "#7aa24a", "#4c7a34", "#9ab85a", "#6f9a44"], step=22)
    b += h5_clip(MTN_FUNCHAL, inner)
    # villas with red-tile roofs peeping out of the foliage
    for x, y, s in ((300, 530, .9), (520, 420, .75), (1000, 330, .8), (1200, 470, .85), (640, 600, .8), (1420, 500, .7), (420, 350, .6)):
        b += h5_villa(x, y, s)
    # cypresses along the villa gardens
    for x, y, h in ((250, 560, 120), (370, 540, 150), (600, 420, 110), (1180, 430, 120), (1480, 480, 110), (1060, 330, 100)):
        b += h5_cyp(x, y, h)
    # the white church with its short tower on a ledge, dominating the gardens
    b += ell(780, 364, 110, 16, "#2c5a2c", op(.45))
    b += rect(728, 300, 80, 56, "#fbf7ec") + path("M718 302 L768 262 L818 302 Z", "#b04a3a")
    b += rect(796, 230, 28, 80, "#fbf7ec") + path("M790 232 L810 196 L830 232 Z", "#b04a3a") + line(810, 196, 810, 176, "#6a4a2a", 3)
    b += rect(748, 326, 14, 30, "#8a9ab0", 6) + rect(782, 326, 14, 30, "#8a9ab0", 6)
    # the white town along the shore, a fort at the left end
    b += rect(300, 648, 84, 56, "#d8c8a4") + "".join(rect(300 + i * 18, 640, 10, 10, "#d8c8a4") for i in range(5))
    b += rect(340, 616, 12, 40, "#c0b08c")
    b += h5_town(392, 1160, 702, 9, 34, 66)
    b += h5_palm(372, 704, 120) + h5_palm(1190, 704, 140) + h5_palm(1230, 704, 100)
    # the shore and the sea in the foreground
    b += rect(0, 698, W, 8, "#e8e0cc", 0, op(.8))
    b += vgrad(0, 706, W, 194, "#2f8fc4", "#1a5a94", "#133a64")
    r = R(19)
    for _ in range(90):
        x, y = r.uniform(0, W), r.uniform(712, 900)
        b += ell(x, y, r.uniform(6, 22), 1.5, "#ffffff", op(f"{r.uniform(.25, .7):.2f}"))
    for i in range(7):
        y = 740 + i * 22
        b += path(f"M0 {y} Q400 {y - 8} 800 {y} T1600 {y}", "none", "#9fd8f0", 2, op(.35))
    # a small fishing boat with a triangular sail, empty, at the right
    b += ell(1390, 826, 90, 10, "#0a2a4a", op(.3))
    b += path("M1316 800 L1470 800 L1446 822 L1342 822 Z", "#b8483a") + rect(1316, 796, 154, 6, "#f4efe0")
    b += line(1392, 796, 1392, 690, "#5a4a3a", 5) + path("M1398 700 L1398 794 L1452 794 Z", "#f4efe0")
    return b


# ---------------------------------------------------------------- II.52: the roadstead of Funchal
def b5_roadstead_anchor():
    b = vgrad(0, 0, W, 470, "#5aa4e0", "#a8d8ee", "#f2efe0")
    b += cloud(300, 120, .7) + cloud(1250, 170, .8, "#ffffff", .8)
    mtn = ("M-60 470 C60 330 200 170 380 110 C520 60 640 40 760 70 C900 100 1020 220 1180 300 "
           "C1320 370 1480 390 1660 400 L1660 470 Z")
    b += path(mtn, "#4e7f3e")
    b += path("M380 110 C420 200 470 300 520 470 L300 470 C330 320 340 200 380 110 Z", "#3a6a30", e=op(.7))
    b += h5_clip(mtn, h5_terraces(120, 470, 12, ["#5d8a3c", "#6f9a44", "#86a84c", "#4c7a34"], step=24))
    b += h5_cyp(230, 300, 90) + h5_cyp(1420, 380, 70) + h5_cyp(1500, 380, 60)
    # the white town on the shore, with a tall church tower
    b += h5_town(420, 1280, 472, 27, 24, 54)
    b += rect(868, 360, 40, 112, "#fbf7ec") + path("M862 362 L888 322 L914 362 Z", "#b04a3a")
    # the sea
    b += vgrad(0, 466, W, 434, "#3a9ec0", "#1f6a9c", "#133a64")
    r = R(5)
    for _ in range(60):
        b += ell(r.uniform(0, W), r.uniform(470, 500), r.uniform(20, 60), 1.2, "#e8f4ff", op(f"{r.uniform(.2, .5):.2f}"))
    # the frigate at anchor, centre right, and the chain down from the bow
    b += ell(1000, 662, 330, 16, "#0a2a4a", op(.28))
    b += frigate(1000, 650, .9, 1, sails=False, flag=True)
    b += path("M1298 612 Q1320 660 1306 700 Q1296 730 1334 760", "none", "#5a5a60", 6, 'stroke-dasharray="14 6"')
    b += path("M1318 752 L1350 762 M1334 748 L1334 772", "none", "#4a4a52", 6)
    # distant second ship far out, and small empty rowing boats
    b += distant_ship(1480, 512, .32)
    b += h5_boat(300, 748, .55) + h5_boat(640, 812, .72, -1)
    b += ell(1420, 560, 110, 6, "#ffffff", op(.25))
    # foreground swell and foam lines
    for i in range(10):
        y = 700 + i * 24
        b += path(f"M{-40 + i * 30} {y} q80 -10 160 0 t160 0 t160 0 t160 0 t160 0 t160 0", "none", "#e8f4ff", 3, op(f"{.25 + (i % 3) * .1:.2f}"))
    return b


# ---------------------------------------------------------------- II.60: the consul's house and garden
def b5_consul_house_garden():
    b = vgrad(0, 0, W, 470, "#8ec4e8", "#e8f0f0", "#f6ecd4")
    # the green mountain above the wall
    mtn = "M-40 480 C120 260 260 150 420 110 C600 60 760 90 900 140 C1050 190 1200 130 1340 90 C1440 60 1540 80 1640 120 L1640 480 Z"
    b += path(mtn, "#6a9a58")
    b += path("M900 140 C1050 190 1200 130 1340 90 C1440 60 1540 80 1640 120 L1640 200 C1500 170 1300 210 1100 230 C1000 230 940 190 900 140 Z", "#55854a")
    b += path("M-40 480 C120 360 220 300 300 260 L300 480 Z", "#4f7e44")
    b += rect(0, 470, W, 150, "#f0e6d0")  # the sunlit garden wall ground behind the house and the bushes
    # the garden behind the low wall: sage bushes, the orange tree, the banana, the coffee and the hibiscus
    b += ell(1560, 470, 90, 70, "#7a9a6a") + ell(1020, 450, 90, 50, "#8aa878")
    b += rect(1462, 420, 14, 140, "#6a4a2a") + "".join(ell(1470 + dx, 430 + dy, 40, 30, "#4f7a3a") for dx, dy in ((0, 0), (-40, 20), (40, 20), (0, 40), (-30, 50), (30, 50)))
    b += "".join(circ(1440 + dx, 410 + dy, 8, "#f0963a") for dx, dy in ((0, 0), (30, 10), (-24, 26), (18, 46), (40, 34), (-8, 60), (32, 66), (-40, 48)))
    # banana plant with huge pale-green leaves
    b += rect(1000, 520, 10, 40, "#6a5a2a") + ""
    for ang in (-150, -110, -70, -30, 10, 40):
        b += f'<g transform="rotate({ang} 1005 520)">' + ell(1005, 430, 22, 100, "#b8d890") + '</g>'
    b += ell(1005, 420, 12, 50, "#9ac070", op(.6))
    # coffee bush with berries
    b += "".join(ell(1170 + dx, 480 + dy, 34, 24, "#3f6a3a") for dx, dy in ((0, 0), (-30, 12), (30, 12), (0, -22))) + "".join(circ(1160 + dx, 470 + dy, 4, "#c83a2a") for dx, dy in ((0, 0), (14, 10), (-12, 8)))
    # hibiscus: red flowers with yellow stamens
    b += "".join(ell(1290 + dx, 470 + dy, 36, 26, "#4f8a48") for dx, dy in ((0, 0), (-34, 14), (30, 16))) + "".join(circ(1290 + dx, 462 + dy, 9, "#d8322a") + circ(1290 + dx, 462 + dy, 3, "#f8d040") for dx, dy in ((-16, -10), (8, -18), (26, 0), (-30, 8)))
    # rose trellis with pink roses, geranium pots in terracotta
    b += rect(1436, 352, 150, 180, "#c8b890", 0, op(.4)) + "".join(line(1436 + i * 25, 352, 1436 + i * 25, 532, "#8a6a44", 3) for i in range(7)) + "".join(line(1436, 352 + j * 30, 1586, 352 + j * 30, "#8a6a44", 3) for j in range(7))
    b += "".join(circ(1450 + (i * 37) % 130, 380 + (i * 53) % 140, 8, "#f0a0b8") for i in range(14))
    for px in (1080, 1380):
        b += path(f"M{px - 22} 520 L{px + 22} 520 L{px + 16} 556 L{px - 16} 556 Z", "#b8603c")
        b += "".join(circ(px + dx, 504 + dy, 9, "#d8405a") for dx, dy in ((-14, 0), (0, -6), (14, 0), (-6, 8), (8, 8)))
        b += ell(px, 512, 26, 8, "#4f7a3a")
    # the cane chair and the small round table with a tray and glasses, a straw hat on the chair (in shade)
    b += rect(1290, 428, 58, 96, "#c8a878", 6) + "".join(line(1290 + i * 14, 430, 1290 + i * 14, 520, "#a88858", 2) for i in range(1, 4))
    b += ell(1320, 524, 46, 10, "#c8a878") + line(1310, 530, 1306, 556, "#a88858", 5) + line(1330, 530, 1334, 556, "#a88858", 5)
    b += ell(1320, 422, 38, 9, "#e8cc88") + ell(1320, 412, 18, 10, "#e8cc88") + path("M1302 418 Q1320 426 1338 418", "none", "#a04050", 4)
    b += ell(1240, 512, 62, 14, "#f2ede0") + rect(1220, 500, 44, 8, "#b8a88a", 2) + rect(1248, 496, 44, 8, "#e8e0d0", 2)
    b += rect(1228, 484, 10, 14, "#c8e0ea", 2) + rect(1248, 484, 10, 14, "#c8e0ea", 2) + line(1240, 512, 1240, 556, "#a88858", 6)
    # the low garden wall with its coping
    b += rect(860, 556, 740, 44, "#e8dcc4") + rect(856, 546, 748, 12, "#c8b898") + "".join(line(900 + i * 97, 580, 912 + i * 97, 594, "#6a8a5a", 3, op(.6)) for i in range(7))
    # the house: lower grey stone, whitewashed upper wall, flat-ish tiled roof, green shutters
    b += rect(120, 290, 700, 320, "#f6f0e2") + rect(120, 470, 700, 130, "#8c8478")
    b += "".join(line(120, 470 + i * 26, 820, 470 + i * 26, "#6e6860", 2, op(.6)) for i in range(1, 5))
    b += "".join(line(150 + i * 90, 470, 150 + i * 90 - 14, 600, "#6e6860", 2, op(.5)) for i in range(8))
    b += rect(100, 252, 740, 26, "#b9674a", 4) + "".join(line(108 + i * 26, 254, 108 + i * 26, 276, "#8a4a36", 2, op(.6)) for i in range(28))
    b += rect(90, 276, 760, 12, "#8a4a36")
    for wx in (190, 380, 650):
        b += rect(wx - 10, 330, 74, 84, "#4f7a4a", 4) + rect(wx, 338, 54, 70, "#3a3430")
        b += rect(wx + 26, 338, 2, 70, "#4f7a4a") + rect(wx - 8, 376, 70, 3, "#4f7a4a")
    # arched doorway, open, centre-left
    b += path("M296 600 L296 500 Q350 440 404 500 L404 600 Z", "#2e2620") + path("M318 600 L318 512 Q350 470 382 512 L382 600 Z", "#5a4a3c")
    b += rect(302, 510, 12, 90, "#4f7a4a") + rect(384, 510, 12, 90, "#4f7a4a", 0, op(.8))
    b += rect(286, 592, 128, 10, "#a8a090")
    # the courtyard: pale stone slabs, sharp shadows from the wall
    b += vgrad(0, 606, W, 294, "#eae0c8", "#c8baa0")
    for y in (640, 700, 780, 880):
        b += line(0, y, W, y, "#a89878", 3, op(.7))
    for x in range(-200, W + 200, 240):
        b += line(x, 606, x - 120, 900, "#a89878", 3, op(.6))
    b += path("M120 606 L820 606 L900 650 L140 650 Z", "#3a3020", e=op(.18))
    b += path("M0 606 L1600 606 L1600 620 L0 630 Z", "#3a3020", e=op(.12))
    b += path("M860 600 L1600 600 L1600 616 L880 616 Z", "#3a3020", e=op(.15))
    return b


# ---------------------------------------------------------------- II.66: the steep road above Funchal
def _road_top(x):
    pts = MTN_ROAD_EDGE
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return pts[-1][1]


def b5_english_gardens_road():
    r = R(66)
    b = vgrad(0, 0, W, H, "#9fd0ea", "#dcefd8")
    # the garden wall above the road, whitewashed, moss-grown, with a villa and a gate behind
    b += path("M560 0 L1600 0 L1600 260 L1040 300 L470 300 Z", "#efe6d2")
    b += "".join(line(600 + i * 70, 180 + (i * 37) % 80, 600 + i * 70 - 14, 300, "#6a7a4a", 4, op(.35)) for i in range(14))
    b += rect(930, 70, 240, 110, "#f2e6d0") + path("M910 74 L1050 20 L1190 74 Z", "#a8604a")
    b += rect(980, 124, 140, 12, "#7a6a52") + rect(960, 100, 22, 40, "#4f7a4a") + rect(1110, 100, 22, 40, "#4f7a4a")
    b += rect(1000, 108, 36, 16, "#c8405a", 4)
    b += rect(1236, 140, 164, 170, "#3d5a3a") + "".join(line(1236 + i * 16, 140, 1236 + i * 16, 310, "#3a3a40", 3) for i in range(11))
    b += rect(1224, 130, 24, 190, "#d8ccb0", 4) + rect(1392, 130, 24, 190, "#d8ccb0", 4) + path("M1224 132 L1236 100 L1260 132", "none")
    # bougainvillea and roses over the wall
    b += "".join(circ(r.uniform(560, 1600), r.uniform(0, 160), r.uniform(12, 26), r.choice(["#c8247a", "#e0408a", "#a01a6a"]), op(.9)) for _ in range(70))
    b += "".join(circ(r.uniform(1160, 1600), r.uniform(230, 300), r.uniform(6, 10), "#f0a0b8", op(.9)) for _ in range(12))
    # the left wall with the gap that opens onto the sea and the vineyards
    left = "M0 0 L560 0 L470 300 L360 470 L0 700 Z"
    b += path(left, "#efe6d4")
    b += "".join(line(20 + i * 60, 0, 40 + i * 60, 360, "#6a7a4a", 4, op(.3)) for i in range(8))
    b += h5_clip(left, vgrad(120, 350, 200, 130, "#2f6fa8", "#7fb8d8") + h5_terraces(440, 500, 3, ["#5d8a3c", "#4c7a34"], 100, 340, 20))
    b += rect(130, 350, 190, 120, "none", 40, 'stroke="#8a8070" stroke-width="10"')
    b += frigate(252, 392, .07, 1, sails=True)
    # oak and chestnut overhanging the top of the picture
    for x, y, rx, ry, col in ((60, 40, 150, 90, "#4f7a3a"), (260, 10, 140, 70, "#3a5e30"), (470, 60, 110, 70, "#6a9a4a"), (1600, 40, 120, 80, "#3a5e30")):
        b += ell(x, y, rx, ry, col)
    b += "".join(circ(r.uniform(0, 520), r.uniform(0, 110), r.uniform(8, 16), r.choice(["#d84a6a", "#c8247a"]), op(.85)) for _ in range(30))
    # the camellia bushes and the magenta bougainvillea on the left wall
    b += "".join(circ(r.uniform(0, 520), r.uniform(130, 300), r.uniform(14, 24), r.choice(["#c83a5a", "#e06a7a", "#a02a4a"]), op(.8)) for _ in range(18))
    # the stone-paved road climbing from the lower left to the upper right
    road = "M0 700 L360 470 L1040 300 L1600 260 L1600 900 L0 900 Z"
    b += path(road, "#8a8478")
    for _ in range(900):
        x, y = r.uniform(0, W), r.uniform(240, 900)
        if y > _road_top(x) + 8:
            b += ell(x, y, r.uniform(8, 14), r.uniform(4, 7), r.choice(["#a09888", "#7a7268", "#b8b0a0", "#68604e"]), op(".8"))
    b += line(0, 800, 360, 685, "#5a5448", 10) + line(360, 685, 1040, 600, "#5a5448", 10) + line(1040, 600, 1600, 580, "#5a5448", 10)
    # sun dappled through the leaves
    for _ in range(45):
        x, y = r.uniform(0, W), r.uniform(200, 900)
        if y > _road_top(x) or x > 500:
            b += ell(x, y, r.uniform(14, 40), r.uniform(6, 14), "#fff8d0", op(f"{r.uniform(.12, .28):.2f}"))
    # a bench with a straw hat on the road at the right
    b += rect(1180, 716, 200, 16, "#7a5a38", 4) + rect(1200, 732, 12, 60, "#5a4028") + rect(1350, 732, 12, 60, "#5a4028")
    b += ell(1280, 704, 44, 10, "#e8cc88") + ell(1280, 690, 22, 14, "#e8cc88") + path("M1262 696 Q1280 704 1298 696", "none", "#a04050", 4)
    return b


# ---------------------------------------------------------------- II.82: the island astern at dusk
def b5_island_astern():
    r = R(82)
    b = vgrad(0, 0, W, 610, "#1a2350", "#3a3a80", "#8a6a9a", "#e8a070", "#f8c878")
    for x, y, rx, col, o in ((1100, 360, 260, "#f0a0c0", .55), (460, 300, 200, "#e890b0", .5), (1400, 470, 200, "#ffb0c8", .5), (800, 220, 180, "#c890c0", .4)):
        b += ell(x, y, rx, 12, col, op(o))
    for _ in range(30):
        b += circ(r.uniform(0, W), r.uniform(0, 200), r.uniform(1, 2.2), "#f4efe0", op(f"{r.uniform(.4, .9):.2f}"))
    b += circ(1280, 150, 3, "#ffffff") + glow(1280, 150, 60, "#ffffff", .5)
    # the sun just set behind the island, the golden band at the horizon
    b += glow(390, 600, 260, "#ffb060", .6) + circ(390, 596, 34, "#ffd890")
    isl = ("M-20 612 L-20 590 L40 555 L100 585 L170 500 L230 545 L300 470 L345 520 L372 498 L410 560 L470 530 "
           "L540 600 L610 578 L690 610 L760 596 L780 612 Z")
    b += path(isl, "#3a2a50")
    b += "".join(circ(x, y, 2.2, "#ffd878") for x, y in ((120, 598), (140, 600), (160, 596), (520, 606), (560, 606), (600, 600), (700, 608), (730, 606)))
    # the sea
    b += vgrad(0, 606, W, 294, "#5a4a7a", "#1c2e56", "#0c1830")
    for _ in range(90):
        t = r.random() ** 1.3
        y = 612 + t * 288
        spread = 20 + (y - 606) * .5
        x = 390 + r.gauss(0, spread * .45)
        b += ell(x, y, 4 + (y - 606) * .03 + r.uniform(0, 5), 1.6 + (y - 606) * .01, "#ffd27a", op(f"{r.uniform(.4, .9):.2f}"))
    # the frigate under full sail, small, heading away to the right; her wake behind her
    b += ell(1040, 712, 150, 8, "#0a0e20", op(.4))
    b += frigate(1040, 716, .42, 1, sails=True)
    b += line(930, 712, 560, 736, "#e8e0f0", 3, op(.35)) + line(930, 716, 600, 790, "#e8e0f0", 2, op(.25))
    return b

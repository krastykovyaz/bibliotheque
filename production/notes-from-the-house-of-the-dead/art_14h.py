#!/usr/bin/env python3
"""Notes from the House of the Dead, block 14h (chapter II.6): the pictures WITHOUT people.
gnedko_alone_with_barrel (the bay horse at the water barrel), eagle_in_the_corner (the steppe eagle in the corner of the yard),
eagle_on_the_steppe (the eagle running away over the steppe). Each function returns an SVG body (1600x900), no text."""
import math
from dead_common import *


def b14h_grass(seed, x0, x1, y0, y1, n, cols, hmin=10, hmax=22):
    """bent steppe grass: tufts of blades leaning to the right; nearer rows (larger y) are taller"""
    r = R(seed)
    out = []
    for _ in range(n):
        x = r.uniform(x0, x1)
        y = r.uniform(y0, y1)
        k = (y - y0) / max(1.0, y1 - y0)
        sc = 0.6 + 0.8 * k
        col = r.choice(cols)
        for d in (-7, -2, 3, 8)[: r.randint(3, 4)]:
            hh = r.uniform(hmin, hmax) * sc
            out.append(path(f"M{x:.0f} {y:.0f} q{d * sc * .4:.1f} {-hh * .6:.1f} {d * sc + r.uniform(-2, 4) * sc:.1f} {-hh:.1f}", "none", col, 2.2 * sc))
    return "".join(out)


def b14h_streaks(seed, n=7, y0=60, y1=330):
    """long low cloud streaks lit from below"""
    r = R(seed)
    return "".join(ell(r.uniform(0, W), r.uniform(y0, y1), r.uniform(120, 300), r.uniform(7, 16), r.choice(["#e8a88e", "#f2bc98", "#c88aa0"]), op(f"{r.uniform(.25, .5):.2f}")) for _ in range(n))


def b14h_barrel(bx, by):
    """a wooden water barrel standing on the cart bed at y = by (its bottom); bulging staves, iron bands, water in the top"""
    b = path(f"M{bx - 56} {by - 150} Q{bx - 74} {by - 75} {bx - 56} {by} L{bx + 56} {by} Q{bx + 74} {by - 75} {bx + 56} {by - 150} Z", "#9a6c3a")
    b += path(f"M{bx + 12} {by - 150} Q{bx + 50} {by - 75} {bx + 12} {by} L{bx + 56} {by} Q{bx + 74} {by - 75} {bx + 56} {by - 150} Z", "#6a4422", None, 0, op(.55))
    for yy in (by - 126, by - 70, by - 22):
        t = (by - yy) / 150
        hw = 56 + 36 * t * (1 - t)
        b += line(bx - hw, yy, bx + hw, yy, "#3a2614", 7)
    b += ell(bx, by - 150, 56, 11, "#4a3a2a") + ell(bx, by - 151, 50, 8, "#4a6a78") + ell(bx - 14, by - 153, 20, 3, "#b8d0d6", op(.8))
    return b


def b14h_bucket(x, y, s=1.0):
    """a wooden bucket standing on the ground at (x, y), empty, two iron hoops"""
    b = path("M-30 -70 L30 -70 L24 0 L-24 0 Z", "#8a6a44") + ell(0, -70, 30, 7, "#5a4028")
    b += line(-29, -54, 27, -54, "#3a2a18", 4) + line(-26, -18, 25, -18, "#3a2a18", 4)
    b += path("M-30 -70 L-40 -44", "none", "#3a2a18", 4)
    return g(b, x, y, s)


def b14h_yoke(x, y):
    """a wooden yoke for two buckets lying on the ground, its two hooks"""
    b = path(f"M{x - 70} {y - 2} Q{x} {y - 22} {x + 70} {y - 6}", "none", "#8a6a3c", 12)
    b += circ(x - 72, y - 4, 7, "#5a4028") + circ(x + 72, y - 8, 7, "#5a4028")
    return b


def b14h_evening_sky(h=600):
    """warm red-gold summer evening sky, the low sun behind the gate"""
    b = vgrad(0, 0, W, h, "#6e5c7c", "#c98a6a", "#f2c884")
    b += b14h_streaks(14) + glow(170, 520, 520, "#ffe6a8", .85) + circ(170, 508, 44, "#fff6d8")
    return b


def b14h_diag_palisade(x0, y0, x1, y1, h=260, col="#4a3a2c", seed=9, step=27):
    """a palisade running obliquely toward the viewer, from (x0, y0) to (x1, y1): stakes grow taller toward the front"""
    r = R(seed)
    pts = []
    for i in range(int((x1 - x0) / step) + 1):
        x = x0 + i * step
        y = y0 + (x - x0) * (y1 - y0) / (x1 - x0)
        sc = 1 + 0.15 * (y - y0) / (y1 - y0)
        pts.append((x, y, (h + r.uniform(-12, 12)) * sc, sc))
    b = ""
    for x, y, hh, _sc in pts:
        b += path(f"M{x:.0f} {y:.0f} L{x:.0f} {y - hh:.0f} L{x + 13:.0f} {y - hh - 24:.0f} L{x + 26:.0f} {y - hh:.0f} L{x + 26:.0f} {y:.0f} Z", col) + line(x + 13, y - hh, x + 13, y, "#00000030", 2)
    for frac in (.7, .25):
        b += path("M" + " L".join(f"{x:.0f} {y - h * frac * sc:.0f}" for x, y, _hh, sc in pts), "none", "#3a2c20", 8)
    return b


def b14h_prints(pts, col="#4a3a2a"):
    """small three-toed footprints in the dust"""
    out = ""
    for x, y in pts:
        out += ell(x, y, 5, 3, col, op(.75))
        out += "".join(circ(x + dx, y - 4 + dy, 1.4, col, op(.75)) for dx, dy in ((-5, -1), (0, -3), (4, -1)))
    return out


def b14h_eagle_huddled(x, y, s=1.0):
    """the steppe eagle (karagush) crouched and pressed in the corner, three-quarter view, fierce yellow eye, beak half open; (x, y) = ground under the feet"""
    b = ell(x + 26, y + 2, 92, 11, "#2a2016", op(.3))
    b += path("M-14 -40 L-36 -4 L-14 6 L8 -34 Z", "#3e3026")
    b += line(-8, -30, -12, -4, "#c8a040", 7) + line(10, -30, 14, -4, "#c8a040", 7)
    b += line(-12, -4, -22, 0, "#c8a040", 5) + line(14, -4, 24, 0, "#c8a040", 5)
    b += path("M-30 -36 C-42 -92 -24 -134 6 -138 C38 -140 52 -102 46 -56 C42 -28 30 -8 8 -4 C-10 -2 -24 -12 -30 -36 Z", "#6a5440")
    b += ell(14, -84, 20, 30, "#b8a380", op(.7))
    b += path("M-8 -124 C-30 -104 -34 -60 -22 -20 L10 -28 C8 -66 10 -100 2 -128 Z", "#4a3a2c")
    b += line(-16, -96, -6, -44, "#2e2418", 2) + line(-6, -110, 2, -56, "#2e2418", 2)
    b += path("M28 -112 C58 -84 66 -40 62 -2 L44 2 C48 -40 40 -78 18 -104 Z", "#56463a")
    b += path("M62 -2 L46 8 L40 0 L54 -6 Z", "#3a2e24")
    b += line(44, -70, 56, -30, "#2e2418", 2)
    b += path("M-6 -142 C-22 -150 -20 -172 0 -180 L30 -174 L40 -150 Z", "#8a7458")
    b += ell(16, -160, 22, 24, "#d8c4a0")
    b += path("M-2 -170 C6 -192 34 -192 38 -168 C30 -178 12 -180 -2 -170 Z", "#4e3c2c")
    b += path("M36 -168 C54 -170 60 -156 54 -144 C52 -154 46 -158 40 -156 Z", "#3a3028") + path("M40 -154 L52 -146 L42 -146 Z", "#2a2018")
    b += line(16, -176, 34, -172, "#2a1e14", 4)
    b += circ(26, -164, 5.5, "#f2c420") + circ(27, -164, 2.6, "#14100a") + circ(28, -165, 1, "#ffffff")
    return g(b, x, y, s)


def b14h_eagle_running(x, y, s=1.0):
    """the eagle running away to the right, side view, the near wing hanging spread and sick, the far wing half raised; (x, y) = feet on the ground"""
    b = ell(20, 2, 70, 7, "#2a2418", op(.3))
    b += line(-6, -34, -16, -2, "#c8a040", 6) + line(12, -30, 22, -2, "#c8a040", 6)
    b += path("M-40 -66 L-78 -50 L-74 -40 L-38 -50 Z", "#3e3026") + path("M-40 -62 L-70 -36 L-64 -30 L-36 -50 Z", "#2e2418")
    b += path("M-10 -92 C0 -120 30 -126 44 -110 C30 -102 14 -96 -2 -88 Z", "#3e3026")
    b += path("M-40 -70 C-30 -92 6 -98 36 -90 C52 -86 62 -78 66 -70 C58 -62 36 -56 6 -52 C-14 -48 -34 -52 -40 -70 Z", "#6a5440")
    b += path("M-30 -58 C-8 -50 20 -52 40 -66 C30 -56 0 -48 -28 -54 Z", "#b8a380", None, 0, op(.6))
    b += path("M50 -86 L70 -112 L84 -106 L66 -74 Z", "#6a5440")
    b += ell(80, -114, 14, 12, "#d8c4a0") + path("M70 -124 C74 -132 88 -130 92 -120 L84 -118 Z", "#4e3c2c")
    b += path("M92 -118 C100 -118 104 -112 100 -106 C98 -110 94 -110 92 -108 Z", "#3a3028")
    b += circ(84, -116, 2.2, "#f2c420")
    b += path("M0 -90 C-22 -84 -44 -70 -60 -40 L-44 -34 C-30 -58 -14 -66 8 -72 Z", "#56463a")
    b += path("M-60 -40 L-74 -26 L-62 -22 L-48 -32 Z", "#3a2e24")
    b += line(-26, -80, -48, -48, "#2e2418", 2) + line(-14, -82, -36, -54, "#2e2418", 2)
    return g(b, x, y, s)


def b14h_clouds_heavy(seed, n=26):
    """low heavy grey cloud deck with lighter bands"""
    r = R(seed)
    b = ell(800, 90, 900, 90, "#7e8084", op(.7))
    for _ in range(n):
        b += ell(r.uniform(-100, W + 100), r.uniform(30, 300), r.uniform(160, 380), r.uniform(20, 46), r.choice(["#8a8c8e", "#a4a4a0", "#70747a", "#b8b6ae"]), op(f"{r.uniform(.3, .7):.2f}"))
    b += rect(0, 210, W, 90, "#5e6066", 0, op(.25))
    return b


def b14h_steppe_grass(seed):
    """three rows of bent grass from the horizon to the rampart: far rows paler and smaller, nearer rows darker and taller"""
    b = b14h_grass(51, 0, W, 440, 520, 160, ("#a8996c", "#b4a478", "#8e8260"), 6, 12)
    b += b14h_grass(52, 0, W, 520, 680, 220, ("#94865c", "#a09066", "#7e7150"), 9, 18)
    b += b14h_grass(53, 0, W, 680, 780, 160, ("#7c6e4a", "#6a5e40", "#8a7c56"), 14, 28)
    r = R(seed)
    for _ in range(9):
        y = r.uniform(470, 700)
        x = r.uniform(0, W - 360)
        b += path(f"M{x:.0f} {y:.0f} C{x + 120:.0f} {y - 14:.0f} {x + 240:.0f} {y + 10:.0f} {x + 360:.0f} {y - 6:.0f}", "none", "#d8d4c4", 3, op(.25))
    return b


# ---------------------------------------------------------------- gnedko alone with the water barrel
def gnedko_alone_with_barrel():
    hx, gy = 470, 760                              # the horse's feet
    bxl = 640                                      # the cart bed, front (left) end
    bx = 760                                       # the barrel
    b = b14h_evening_sky()
    b += hill(548, "#b08a68", 21, amp=16) + hill(572, "#8c6c52", 22, amp=12)
    b += tree(660, 600, 240, trunk="#3a2a20", leaf=("#6e6a44", "#7c7a4c", "#5a5a38"), seed=4)
    b += tree(1540, 600, 300, trunk="#3a2a20", leaf=("#6e6a44", "#7c7a4c", "#5a5a38"), seed=6)
    # trodden sandy yard
    b += vgrad(0, 600, W, 300, "#b29a6e", "#6e5a40")
    b += path("M1260 604 C1180 660 1000 700 760 740 L1000 762 C1200 724 1300 668 1400 604 Z", "#8a7452", None, 0, op(.45))
    b += b14h_grass(31, 1000, 1220, 606, 650, 14, ("#6e6e44", "#7e7e4e"), 10, 18)
    b += ell(hx + 40, gy + 6, 210, 12, "#2a1a10", op(.28)) + ell(bx + 40, gy + 6, 170, 10, "#2a1a10", op(.25))
    # the palisade, the open gate with the light coming through it
    b += palisade(0, 90, 600, 250, "#4a3a2c", 2) + palisade(230, W, 600, 250, "#4a3a2c", 3)
    b += rect(90, 360, 140, 240, "#f6dc9a", 0, op(.22))
    b += path("M92 600 L92 340 L122 352 L122 600 Z", "#5a4630")
    b += rect(66, 330, 26, 270, "#3a2c22") + rect(228, 330, 26, 270, "#3a2c22") + rect(62, 320, 194, 16, "#2a2018")
    # the whitewashed kitchen with its porch, chimney and smoke
    b += rect(1140, 236, 36, 110, "#8a7a6a") + rect(1132, 228, 52, 12, "#5a4a3c")
    b += path("M1158 224 C1140 196 1176 176 1152 146 C1136 124 1170 104 1160 80", "none", "#f0e8dc", 7, op(.5))
    b += path("M1162 226 C1186 200 1150 178 1172 150 C1190 128 1160 110 1184 84", "none", "#f0e8dc", 5, op(.3))
    b += rect(1000, 388, 400, 212, "#ece4d2") + rect(1000, 548, 400, 52, "#cfc4ab", 0, op(.35))
    b += path("M976 392 L1200 298 L1424 392 Z", "#4e3e32") + rect(966, 384, 468, 12, "#3a2c22")
    b += rect(1040, 430, 92, 70, "#3a3430") + rect(1048, 438, 76, 54, "#ffc873") + glow(1086, 466, 120, "#ffc873", .45)
    b += line(1086, 438, 1086, 492, "#3a3430", 4) + line(1048, 465, 1124, 465, "#3a3430", 4)
    b += rect(1250, 440, 180, 12, "#4e3e32") + rect(1254, 452, 12, 148, "#5a4030") + rect(1414, 452, 12, 148, "#5a4030")
    b += rect(1310, 470, 60, 130, "#4a3424") + circ(1356, 530, 4, "#c8a040")
    b += rect(1240, 596, 200, 14, "#6a4c30") + rect(1270, 610, 140, 8, "#5a4028")
    # the empty buckets and the yoke by the kitchen door
    b += b14h_bucket(1196, 776, 1.0) + b14h_bucket(1262, 790, 0.92)
    b += b14h_yoke(1452, 812)
    # the cart with the barrel: the one wheel, the bed, the barrel, the shafts to the horse
    b += circ(770, 698, 62, "#3a2814") + circ(770, 698, 52, "none", 'stroke="#7a5830" stroke-width="5"')
    for a in range(8):
        b += line(770, 698, 770 + 52 * math.cos(a * math.pi / 4), 698 + 52 * math.sin(a * math.pi / 4), "#7a5830", 4)
    b += circ(770, 698, 9, "#2a1a10")
    b += rect(bxl, 650, 250, 14, "#6e4a2a", 3) + rect(bxl, 664, 250, 6, "#4a3018")
    b += path("M630 662 L650 650", "none", "#4a3018", 4)
    b += b14h_barrel(bx, 650)
    b += ell(bx + 60, gy + 14, 44, 6, "#b8a878") + ell(bx + 60, gy + 13, 34, 3, "#dcd0a8", op(.8))
    b += line(584, 612, 648, 652, "#4a3018", 9) + line(588, 632, 648, 666, "#4a3018", 7)
    # the bay horse, young Gnedko, facing the gate, harnessed to the cart
    b += horse(hx, gy, 0.95, -1, "#7a4a2a")
    b += path(f"M{hx + 40} 596 Q{hx - 20} 640 {hx - 60} 620", "none", "#3a2818", 6)
    return b


# ---------------------------------------------------------------- the eagle in the corner of the yard
def eagle_in_the_corner():
    b = vgrad(0, 0, W, 520, "#8c8e92", "#b8b0a0", "#d8c49a")
    b += glow(1400, 180, 500, "#f4d890", .35)
    b += ell(1040, 120, 320, 14, "#f0d8a8", op(.3)) + ell(380, 70, 220, 9, "#c8c4b0", op(.35))
    # the barrack roof beyond the back wall
    b += path("M0 240 L180 170 L720 170 L860 226 L1010 226 L1010 260 L0 260 Z", "#5e5448")
    b += path("M180 170 L720 170", "none", "#3a3228", 4)
    # the yard: packed earth, grass tufts
    b += vgrad(0, 520, W, 380, "#a6967a", "#5e4e3a")
    b += b14h_grass(41, 0, 1000, 560, 880, 30, ("#7a6c48", "#8c7c54", "#a09060"), 12, 26)
    # long shadows of the stakes lying to the left and down
    b += "".join(line(x, 520, x - 80, 556, "#000000", 6, op(.1)) for x in range(0, 1010, 54))
    b += rect(0, 520, 1010, 14, "#000000", 0, op(.18))
    # the two walls meeting in the corner: the back palisade and the oblique one
    b += palisade(0, 1010, 520, 260, "#4a3a2c", 8)
    b += b14h_diag_palisade(1010, 520, 1600, 880, 260, "#4a3a2c", 9)
    # the trail of footprints along the palings, the potsherd of water and the red meat
    b += b14h_prints([(360 + 46 * i, 560 + (7 if i % 2 else 0)) for i in range(11)])
    b += path("M1000 668 Q1028 642 1058 662 L1052 672 Q1026 670 1004 676 Z", "#9a6a40") + ell(1028, 664, 22, 4, "#5a7a88")
    b += ell(1046, 662, 6, 3, "#c8d8e0", op(.8))
    b += ell(1050, 642, 12, 7, "#8a2424") + ell(1068, 648, 10, 6, "#a83030") + ell(1040, 652, 8, 5, "#6a1a1a") + circ(1046, 638, 2, "#e06060")
    # the eagle huddled against the stakes
    b += b14h_eagle_huddled(880, 612, 1.06)
    return b


# ---------------------------------------------------------------- the eagle running away over the steppe
def eagle_on_the_steppe():
    b = vgrad(0, 0, W, 440, "#5e6266", "#8e8f8c", "#b8b4a6")
    b += b14h_clouds_heavy(61)
    b += glow(1180, 200, 380, "#f4f0e4", .45) + ell(1180, 200, 230, 50, "#eeeadf", op(.6))
    # the faint far line of the horizon and the plain
    b += rect(0, 410, W, 30, "#c0bcae", 0, op(.5)) + hill(424, "#a09c88", 31, amp=5)
    b += vgrad(0, 430, W, 470, "#9a8e66", "#5e5540")
    b += b14h_steppe_grass(62)
    # the eagle running away, small in the middle distance, its spread sick wing drooping
    b += b14h_eagle_running(800, 600, 0.8) + ell(790, 604, 34, 4, "#b8ac90", op(.35))
    # the earth rampart edge in the foreground, with dry stalks
    b += path("M0 790 C260 746 520 772 800 756 C1080 740 1320 770 1600 748 L1600 900 L0 900 Z", "#5e4c36")
    b += path("M0 790 C260 746 520 772 800 756 C1080 740 1320 770 1600 748 L1600 762 C1320 784 1080 754 800 770 C520 788 260 762 0 806 Z", "#8a7452")
    r = R(71)
    for x in range(20, W, 56):
        y = r.uniform(748, 780)
        hh = r.uniform(40, 80)
        b += path(f"M{x} {y:.0f} q{r.uniform(-8, 10):.0f} {-hh * .5:.0f} {r.uniform(-10, 14):.0f} {-hh:.0f}", "none", "#a8966a", 3)
        if r.random() < .5:
            b += ell(x + r.uniform(-6, 6), y - hh - 4, 4, 7, "#b8a878", op(.8))
    b += b14h_grass(72, 0, W, 800, 890, 60, ("#6e6240", "#7a6e48"), 14, 26)
    b += "".join(ell(r.uniform(0, W), r.uniform(800, 890), r.uniform(20, 60), r.uniform(4, 9), "#3a2e20", op(.4)) for _ in range(10))
    return b

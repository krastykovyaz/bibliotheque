#!/usr/bin/env python3
"""We, block 6: the pictures WITHOUT people (plan_6.json entries with "people": false).
Each function takes no arguments and returns the SVG body (no <svg> wrapper), 1600x900. Flat colour, soft gradients, no text, no people."""
from we_common import *


def _leaf(x, y, a, L, col, o=1.0):
    """one broad leaf: base at (x, y), tip L px away at angle a degrees."""
    w = L * .36
    d = f"M0 0 Q{L*.5:.1f} {-w:.1f} {L:.1f} 0 Q{L*.5:.1f} {w:.1f} 0 0 Z"
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({a:.1f})">{path(d, col, e=op(o))}</g>'


def _dapples(seed, n, x0, y0, x1, y1, rmin=3, rmax=14, col="#fff6a0", omax=.9):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        out += ell(x, y, r.uniform(rmin, rmax), r.uniform(rmin, rmax) * .6, col, op(f"{r.uniform(.25, omax):.2f}"))
    return out


# ---------------------------------------------------------------- 605
def beyond_the_wall():
    """the wild beyond the Green Wall, bright noon, a swaying bough, sun splinters, a path."""
    r = R(605)
    b = sky("noon") + clouds_of(6, 3, 40, 200, "#ffffff", .35)
    b += wild_forest(330, 4)
    b += vgrad(0, 380, W, 520, "#74b84a", "#2e6a2c")
    b += green_wall(420, 120, 0, 420, 2)
    # the dark jagged gap where the wall was cut
    b += path("M250 300 L300 300 L286 340 L304 360 L282 384 L296 420 L250 420 L266 388 L248 360 L262 330 Z", "#10261a")
    # narrow dirt path from lower left toward the middle
    b += path("M-20 900 C180 780 300 720 560 660 L600 662 C360 740 240 800 120 900 Z", "#b08a5a")
    b += path("M-20 900 C180 780 300 720 560 660 L572 661 C330 740 210 810 100 900 Z", "#d4b07a", e=op(.6))
    # dapples and light patches on the ground
    b += _dapples(61, 70, 0, 420, W, 900, 3, 16, "#fff6a0", .95)
    b += "".join(ell(x, y, 60, 14, "#fffbd0", op(.25)) for x, y in ((160, 560), (900, 620), (1300, 740), (430, 840)))
    # wild flowers: yellow, red, blue
    for seed_c, col in ((1, "#ffd23a"), (2, "#e0453a"), (3, "#5a7ae8")):
        rr = R(600 + seed_c)
        for _ in range(12):
            x, y = rr.uniform(60, 1500), rr.uniform(640, 880)
            b += "".join(circ(x + dx, y + dy, 5, col) for dx, dy in ((-6, 0), (6, 0), (0, -6), (0, 6))) + circ(x, y, 3, "#fff3c0")
    # the bough: broad leaves across the upper right corner
    b += path("M1600 30 C1460 110 1320 170 1190 260", "none", "#3a2414", 26)
    for k in range(22):
        t = r.uniform(0, 1)
        x = 1600 - t * 440 + r.uniform(-30, 30)
        y = 30 + t * 240 + r.uniform(-50, 50)
        a = r.uniform(-160, -20)
        b += _leaf(x, y, a, r.uniform(120, 210), "#26603a")
    for k in range(20):
        t = r.uniform(0, 1)
        x = 1600 - t * 440 + r.uniform(-20, 20)
        y = 30 + t * 240 + r.uniform(-40, 40)
        a = r.uniform(-160, -20)
        b += _leaf(x, y, a, r.uniform(90, 160), "#78b85c", .95)
    b += _dapples(62, 14, 1100, 60, 1600, 320, 4, 10, "#ffffff", .5)
    return b


# ---------------------------------------------------------------- 608
def _bird(cx, cy, k=1.0):
    """a black bird facing left, head turned, feet on the bough at cy+130k."""
    b = path("M70 20 L230 110 L220 130 L60 62 Z", "#16161c")
    b += ell(0, 0, 125, 88, "#1e1e26")
    b += path("M-110 -10 C-60 -80 40 -70 70 -10 C30 40 -60 50 -110 -10 Z", "#2a2a34")
    b += path("M-100 -14 C-60 -60 20 -56 56 -14", "none", "#5a5a68", 3, op(.7))
    b += circ(-95, -62, 62, "#16161c")
    b += path("M-140 -74 Q-196 -66 -210 -30 Q-172 -48 -138 -44 Z", "#3a2a18")
    b += circ(-110, -72, 20, "#050505") + circ(-103, -80, 6, "#ffffff") + circ(-116, -66, 2.5, "#ffffff")
    b += line(-14, 84, -22, 130, "#3a2a18", 6) + line(18, 84, 24, 130, "#3a2a18", 6)
    b += line(-22, 130, -44, 134, "#3a2a18", 4) + line(24, 130, 46, 134, "#3a2a18", 4)
    return g(b, cx, cy, k)


def bird_in_leaves():
    """a close detail: a black bird on a bough, latticed shade, a banana and a half-eaten pear, wild flowers."""
    r = R(608)
    b = vgrad(0, 0, W, 900, "#1a4a2a", "#0e3018", "#1a3e22")
    # latticed shade: many leaves in dark greens, with dark lattice lines
    for _ in range(90):
        x, y = r.uniform(-50, W + 50), r.uniform(-50, 920)
        col = r.choice(["#26603a", "#1f5030", "#3f8a4a", "#2f7040"])
        b += _leaf(x, y, r.uniform(0, 360), r.uniform(90, 190), col, .85)
    for k in range(9):
        b += line(k * 220 - 40, 0, k * 220 + 60, 900, "#0a2010", 10, op(.3))
        b += line(0, k * 130, W, k * 130 + 60, "#0a2010", 8, op(.2))
    # sun splinters through the shade
    b += _dapples(63, 80, 0, 0, W, 900, 3, 13, "#fff6a0", .9)
    b += "".join(path(f"M{x} 0 L{x+120} 0 L{x-220} 900 L{x-340} 900 Z", "#fff6c8", e=op(.07)) for x in (300, 880, 1420))
    # the bough with the bird
    b += path("M1700 240 C1500 300 1330 340 1120 420", "none", "#4a3320", 34)
    b += path("M1700 240 C1500 300 1330 340 1120 420", "none", "#6a4a30", 8, op(.5))
    b += _bird(1230, 250, 1.15)
    # leaves on the bough
    for k in range(7):
        t = .15 + k * .12
        x = 1700 - t * 580
        y = 240 + t * 180
        b += _leaf(x, y, -150 + k * 9, 150, "#78b85c", .95)
    # lower left: a banana crescent on broad leaves, a half-eaten pear
    b += _leaf(40, 900, -40, 320, "#26603a") + _leaf(260, 900, -100, 260, "#3f8a4a")
    b += path("M110 760 Q190 900 430 780 Q270 850 190 800 Q150 782 110 760 Z", "#ffd21e", "#c8960a", 3)
    b += path("M150 790 Q250 850 370 800", "none", "#fff4a0", 4, op(.7))
    b += path("M600 685 Q606 655 622 642", "none", "#5a4a2a", 6)
    b += ell(600, 800, 58, 68, "#c8d84a") + ell(600, 728, 40, 44, "#c8d84a") + ell(578, 820, 20, 30, "#e0ec80", op(.6))
    b += circ(632, 790, 24, "#1a4a26")
    # lower middle: a few wild flowers
    for x, col in ((780, "#e0453a"), (840, "#ffd23a"), (905, "#5a7ae8"), (960, "#ffd23a"), (1010, "#e0453a")):
        b += "".join(circ(x + dx, 850 + dy, 7, col) for dx, dy in ((-6, 0), (6, 0), (0, -6), (0, 6))) + circ(x, 850, 3.5, "#fff3c0")
    b += _dapples(64, 16, 0, 700, W, 900, 4, 12, "#fff6a0", .6)
    return b


# ---------------------------------------------------------------- 612
def _cottage(x, y, s=1.0):
    """a small burnt cottage, base at (x, y)."""
    b = rect(x - 60 * s, y - 80 * s, 120 * s, 80 * s, "#2a1c14")
    b += path(f"M{x-76*s:.1f} {y-78*s:.1f} L{x:.1f} {y-132*s:.1f} L{x+76*s:.1f} {y-78*s:.1f} Z", "#1a1210")
    b += rect(x - 14 * s, y - 42 * s, 28 * s, 42 * s, "#f08a2a")
    b += fire(x, y - 110 * s, .42 * s)
    return b


def war_smoke():
    """the Two Hundred Years' War: burning villages, black columns of smoke, a blood-red sky, a river."""
    b = vgrad(0, 0, W, 560, "#5a1614", "#a8402a", "#e0904e")
    b += glow(1150, 200, 300, "#ffb070", .5) + circ(1150, 200, 46, "#f6d8b0", op(.6))
    b += vgrad(0, 540, W, 360, "#6a5a2a", "#3a3018")
    # dark fields in perspective
    b += path("M0 600 L1600 560 L1600 610 L0 680 Z", "#4a2e22") + path("M0 700 L1600 640 L1600 668 L0 760 Z", "#5a3a2a")
    b += path("M0 790 L1600 700 L1600 730 L0 860 Z", "#3a2418")
    # river, snow-blue strip
    b += path("M0 760 C400 700 700 800 1600 720 L1600 748 C700 828 400 732 0 790 Z", "#9bbccc")
    b += path("M0 768 C400 712 700 808 1600 730", "none", "#dbeaf2", 3, op(.6))
    # scorched trees, a broken fence, an overturned cart
    def dead_tree(x, base, h):
        t = line(x, base, x + 6, base - h, "#120c10", 10)
        for dx, f in ((-40, .45), (34, .55), (-22, .8), (26, .85)):
            sx, sy = x + 6 * f, base - h * f
            t += line(sx, sy, sx + dx, sy - 60, "#120c10", 6)
        return t
    b += dead_tree(110, 660, 300) + dead_tree(640, 610, 240) + dead_tree(1380, 640, 330) + dead_tree(1510, 620, 200)
    b += "".join(line(1000 + i * 44, 668 - (i % 3) * 4, 1000 + i * 44, 720, "#2a1c14", 8) for i in range(8))
    b += line(1000, 690, 1340, 680, "#2a1c14", 6) + line(1000, 706, 1340, 696, "#2a1c14", 6)
    b += path("M1400 700 L1480 682 L1494 700 L1412 720 Z", "#3a2418") + circ(1410, 724, 22, "#1a1210") + circ(1484, 712, 22, "#1a1210")
    # villages in flames
    b += _cottage(180, 660, 1.0) + _cottage(520, 690, .8) + _cottage(980, 640, 1.1) + _cottage(1290, 690, .9)
    # black columns of smoke from the sky down to the ground
    b += smoke(300, 660, 1.7, "#2a2a30") + smoke(780, 680, 1.5, "#22222a") + smoke(1200, 660, 1.8, "#2a2a30")
    b += path("M360 0 C280 200 460 380 380 660 L420 660 C500 380 340 200 420 0 Z", "#14101a", e=op(.35))
    b += path("M1020 0 C940 220 1120 400 1040 680 L1080 680 C1160 400 1000 220 1080 0 Z", "#14101a", e=op(.3))
    b += path("M700 0 C640 180 760 330 700 600 L730 600 C790 330 680 180 740 0 Z", "#14101a", e=op(.25))
    # a pale sun dimmed by the smoke
    b += rect(0, 0, W, 900, "#3a1410", 0, op(.12))
    return b


# ---------------------------------------------------------------- 615
def storm_threads():
    """the glass city under a coming storm: dark slate clouds, one cold break of light, faint spider threads."""
    b = glass_city(horizon=560, time="day")
    b += f'<g opacity=".55">{vgrad(0, 0, W, 640, "#3a4660", "#566282", "#9aa6b8")}</g>'
    b += '<g transform="rotate(-12 800 200)">' + clouds_of(8, 6, 40, 240, "#3a4660", .8) + clouds_of(9, 5, 90, 300, "#566282", .7) + "</g>"
    b += glow(1100, 560, 260, "#e8f4ff", .8) + rect(0, 556, W, 6, "#f4fbff", 0, op(.7))
    # the Green Wall as a dim green band on the far right horizon
    b += f'<g opacity=".55">{green_wall(600, 90, 1380, 1600, 5)}</g>'
    b += rect(1380, 510, 220, 130, "#26312a", 0, op(.35))
    # faint spider threads floating in the air
    r = R(615)
    for _ in range(36):
        x0, y0 = r.uniform(0, W), r.uniform(0, 720)
        L = r.uniform(120, 360)
        cx, cy = x0 + r.uniform(-60, 60), y0 + r.uniform(-60, 60)
        b += path(f"M{x0:.0f} {y0:.0f} Q{cx:.0f} {cy:.0f} {x0+L:.0f} {y0+r.uniform(-80, 80):.0f}", "none", "#ffffff", r.uniform(.8, 1.4), op(f"{r.uniform(.3, .5):.2f}"))
    for _ in range(8):
        x0 = r.uniform(900, W)
        b += path(f"M{x0:.0f} 0 Q{x0-300:.0f} {450+r.uniform(-120,120):.0f} {x0-700:.0f} {900:.0f}", "none", "#ffffff", 1.2, op(.45))
    b += "".join(circ(r.uniform(0, W), r.uniform(100, 700), 2.4, "#1a1f2a", op(.7)) for _ in range(12))
    return b


# ---------------------------------------------------------------- 620
def sunset_auditorium():
    """sunset in the city: a glass auditorium dome on the left, crimson fire on the glass, long shadows, birds over the Green Wall."""
    b = glass_city(horizon=560, time="dusk")
    b += glow(1250, 520, 240, "#ff7040", .55) + circ(1250, 520, 70, "#ffb050", op(.9))
    # the auditorium: a transparent dome on a glass avenue
    b += path("M130 650 A290 290 0 0 1 710 650 Z", "#ffe0c0", e=op(.3))
    b += glow(420, 600, 280, "#ffd8a0", .35)
    b += path("M130 650 L710 650 L710 660 L130 660 Z", "#ffffff", e=op(.5))
    b += path("M130 650 A290 290 0 0 1 710 650", "none", "#ffffff", 6, op(.8))
    b += path("M130 650 A290 290 0 0 1 710 650", "none", "#ffffff", 2, op(.6))
    # inside, through the glass: benches piled in a heap, long white tables, white lamps
    b += rect(170, 580, 500, 70, "#ffffff", 0, op(.25))
    b += "".join(rect(230 + i * 46, 650 - (i % 3) * 14 - (i // 4) * 18, 80, 14, "#8a6a4a", 3, op(.7)) for i in range(9))
    b += "".join(rect(200 + k * 130, 606, 200, 16, "#ffffff", 2, op(.92)) + rect(230 + k * 130, 622, 14, 40, "#ffffff", 0, op(.7)) for k in range(3))
    b += "".join(circ(x, 586, 6, "#fff8e0") + glow(x, 586, 40, "#fff8e0", .5) for x in (260, 420, 580, 680))
    b += path("M130 650 A290 290 0 0 1 710 650", "none", "#ffffff", 3, op(.5))
    # glass of the city catching crimson and violet fire
    for x, y, c in ((1030, 470, "#ff4a3a"), (1160, 600, "#c040a0"), (1400, 420, "#ff7a30"), (1530, 560, "#ff4a3a"), (860, 430, "#b040c0")):
        b += glow(x, y, 110, c, .45) + path(f"M{x-40} {y+30} L{x} {y-30} L{x+40} {y+10} Z", c, e=op(.45))
    # long shadows across the pavement
    b += "".join(path(f"M{x} 640 L{x+70} 640 L{x+420} 900 L{x+220} 900 Z", "#2a2038", e=op(.16)) for x in (1000, 1200, 1400))
    # a green wall on the far right and birds over it
    b += f'<g opacity=".75">{green_wall(640, 100, 1420, 1600, 6)}</g>'
    b += birds(5, 11, 110, 360, "#2a1830", 960, 1600, 1.1)
    return b

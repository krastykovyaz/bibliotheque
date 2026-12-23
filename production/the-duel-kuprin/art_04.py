#!/usr/bin/env python3
"""The Duel, chapters VIII-X: the Officers' Club ball (inside the Club) and the morning parade ground."""
import math
from cast import *

LAMP = "#ffc873"


# ---------------------------------------------------------------- shared helpers
def smoke(seed, n, x0, x1, y0, y1, col="#cdbf9c", o=.11, rr=(90, 220)):
    r = R(seed)
    return "".join(ell(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(*rr), r.uniform(rr[0] * .3, rr[1] * .4), col, op(f"{r.uniform(o*.5, o):.3f}")) for _ in range(n))


def lean(inner, x, y, deg):
    return f'<g transform="rotate({deg} {x} {y})">{inner}</g>'


def flame(x, y, s=1.0, tall=1.0):
    return glow(x, y - 10 * s, 70 * s, "#ffd27a", .55) + g(path(f"M0 {-46*tall:.0f} C12 {-24*tall:.0f} 8 -10 0 -8 C-8 -10 -12 {-26*tall:.0f} 0 {-46*tall:.0f} Z", "#ffd04a") + path("M0 -30 C5 -20 3 -12 0 -11 C-3 -12 -4 -20 0 -30 Z", "#fff4c0"), x, y, s)


def chandelier(x, y, s=1.0, sparks=False):
    b = line(0, -400, 0, -20, "#3a2c20", 4) + ell(0, 0, 150, 26, "none", f'stroke="{GOLD}" stroke-width="8"') + ell(0, 14, 110, 20, "none", f'stroke="{GOLD}" stroke-width="5"')
    for dx in (-140, -90, -40, 0, 40, 90, 140):
        b += rect(dx - 4, -34, 8, 30, "#f4efe2") + flame(dx, -34, .8)
    for dx in range(-130, 140, 26):
        b += path(f"M{dx} 18 l-6 30 l6 22 l6 -22 Z", "#dfe8f4", op(.85))
    b += path("M-60 40 L0 150 L60 40 Z", "#dfe8f4", op(.55))
    out = glow(x, y, 380 * s, LAMP, .42) + g(b, x, y, s)
    if sparks:
        r = R(7)
        for _ in range(26):
            out += circ(x + r.uniform(-170, 170) * s, y + r.uniform(20, 120) * s, r.uniform(2, 4), r.choice(["#ff9aa0", "#9ad0ff", "#fff0a0", "#a0ffc0"]), op(.9))
    return out


def bracket(x, y, s=1.0):
    b = rect(-6, -30, 12, 60, "#8a6a30", 3) + path("M0 10 C-40 10 -46 -10 -46 -30 M0 10 C40 10 46 -10 46 -30 M0 10 L0 -34", "none", "#b58a42", 5)
    for dx in (-46, 0, 46):
        b += rect(dx - 4, -62, 8, 28, "#f4efe2") + flame(dx, -62, .62)
    return glow(x, y - 40 * s, 180 * s, LAMP, .4) + g(b, x, y, s)


def vienna(x, y, s=1.0, flip=1, col="#4a2e22"):
    b = rect(-32, -60, 64, 10, col, 4) + "".join(line(dx, -52, dx + k, 0, col, 6) for dx, k in ((-28, -4), (26, 4), (-20, 12), (18, -12))) + path("M-30 -58 L-34 -150 M30 -58 L26 -150", "none", col, 7) + path("M-34 -150 Q0 -170 26 -150", "none", col, 8)
    return g(b, x, y, s, flip)


def tulle(x, y, w, h, o=.5):
    return path(f"M{x} {y} L{x+w} {y} C{x+w*.85:.0f} {y+h*.4:.0f} {x+w} {y+h*.8:.0f} {x+w*.92:.0f} {y+h} L{x+w*.1:.0f} {y+h} C{x+w*.18:.0f} {y+h*.7:.0f} {x+w*.08:.0f} {y+h*.4:.0f} {x} {y} Z", "#f6f2ea", op(o))


def parquet(fy, c1="#b08850", c2="#6a4a28", vp=800):
    b = vgrad(0, fy, W, H - fy, c1, c2)
    b += "".join(line(vp + (x - vp) * .5, fy, x, H, "#3a2410", 2, op(.25)) for x in range(-800, 2400, 110))
    b += "".join(rect(0, fy + (H - fy) * (i / 6) ** 1.7, W, 2, "#3a2410", 0, op(.22)) for i in range(1, 7))
    return b


def hall_wall(fy=630, night_win=True, wins=(190, 560, 1030, 1400), brk=(375, 800, 1215), chand=True, sparks=False, chairs=True):
    b = rect(0, 0, W, fy, "#ddd5c0") + "".join(rect(x, 0, 6, fy, "#cfc7b0", 0, op(.6)) for x in range(20, W, 60))
    b += rect(0, fy - 90, W, 90, "#b9ad92") + rect(0, fy - 96, W, 8, "#8a7a5a") + rect(0, 0, W, 34, "#b8ac90") + rect(0, 34, W, 6, GOLD)
    for x in wins:
        b += rect(x - 12, 118, 174, 344, "#c8bc9e", 4) + vgrad(x, 130, 150, 320, "#161a38", "#2a2c58") + line(x + 75, 130, x + 75, 450, "#d8d0b8", 6) + line(x, 250, x + 150, 250, "#d8d0b8", 6)
        b += tulle(x - 10, 120, 40, 330, .7) + tulle(x + 120, 120, 40, 330, .7)
    b += parquet(fy)
    for x in brk:
        b += bracket(x, 270)
    if chand:
        b += chandelier(800, 150, 1.0, sparks)
    if chairs:
        for x in range(60, W, 110):
            b += vienna(x, fy + 8, .95)
    return b


def glass_gallery(x, y, w, h, brass=True, seed=4):
    """The musicians' glass window / gallery: musicians behind panes."""
    b = rect(x - 12, y - 12, w + 24, h + 24, "#5a4028", 4) + rect(x, y, w, h, "#2a1e1a")
    b += glow(x + w / 2, y + h / 2, w * .9, LAMP, .3)
    r = R(seed)
    for i in range(5):
        px = x + 50 + i * (w - 100) / 4
        b += man(px, y + h - 4, .46, 1 if i % 2 else -1, coat="#3a4a3e", trousers="#222", hair=r.choice(["#3a2a1c", "#8a6a3a", "#14100e"]), style="short", sit=True, arm=[(24, 40), (44, 66)])
    b += circ(x + w * .3, y + h * .35, 12, "#e0b040") + path(f"M{x+w*.3-10:.0f} {y+h*.35:.0f} q-30 24 0 40 q30 -16 10 -40", "#d8a838", "#a87820", 3)
    if brass:
        b += circ(x + w * .72, y + h * .5, 20, "#e8bc48") + circ(x + w * .72, y + h * .5, 9, "#a87820") + line(x + w * .72 + 18, y + h * .5, x + w - 14, y + h * .3, "#d8a838", 10)
    b += "".join(line(x + w * k / 4, y, x + w * k / 4, y + h, "#5a4028", 5) for k in range(1, 4)) + line(x, y + h / 2, x + w, y + h / 2, "#5a4028", 5)
    b += rect(x, y, w, h, "#dfe8f4", 0, op(.14))
    return b


def couple(x, y, s, m, w=None, wd="#c28a9a", flip=1, wh="#4a3224", pose=0):
    marm = [(50, 34), (96, 20)] if not pose else [(40, 40), (80, 60)]
    out = m(x, y, s, flip, arm=marm)
    out += lady(x + 62 * s * flip, y + 4, s, -flip, hair=wh, dress=wd, arm=[(-10, 54), (-30, 24)])
    return out


# ---------------------------------------------------------------- 08a the Club from the street
def p08a():
    b = vgrad(0, 0, W, 520, "#0b0e26", "#2a2c58", "#4a3e5a")
    r = R(3)
    b += "".join(circ(r.uniform(0, W), r.uniform(0, 300), r.uniform(1, 2.4), "#f4efe0", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(60))
    b += hill(500, "#1a1a30", 4, 14)
    b += vgrad(0, 520, W, 380, "#3a3a50", "#241f2c")  # frozen mud
    b += ell(800, 760, 900, 70, "#4a4a66", op(.5))
    # carriage track
    b += path("M-40 880 C400 780 700 700 1000 640 C1100 624 1200 610 1260 604", "none", "#1a1622", 46, op(.55)) + path("M-30 840 C400 750 700 676 1000 618", "none", "#5a5a78", 5, op(.5))
    # fence
    b += rect(0, 600, 560, 10, "#2a2230") + "".join(rect(x, 570, 10, 70, "#2a2230") for x in range(10, 560, 70))
    # poplars
    for x, h in ((130, 470), (330, 540), (1480, 520)):
        b += path(f"M{x-20} 620 C{x-50} 400 {x-30} 200 {x} {620-h} C{x+30} 200 {x+50} 400 {x+20} 620 Z", "#10142a")
    # the house, L-shaped
    wallc, roof = "#7a6a58", "#2a2a3a"
    b += rect(560, 400, 560, 220, wallc) + rect(1040, 330, 260, 290, wallc) + path("M540 404 L620 330 L1060 330 L1140 404 Z", roof) + path("M1020 336 L1090 270 L1320 270 L1320 336 Z", roof) + rect(1300, 340, 40, 280, "#6a5a48")
    b += rect(560, 604, 780, 16, "#3a3040")
    for x in (600, 720, 840, 960):
        b += glow(x + 40, 500, 160, LAMP, .4) + rect(x, 450, 80, 110, "#ffc873") + line(x + 40, 450, x + 40, 560, "#4a3a28", 5) + line(x, 505, x + 80, 505, "#4a3a28", 5) + rect(x - 8, 560, 96, 8, "#5a4a38")
    for x in (1090, 1190):
        b += glow(x + 30, 450, 140, LAMP, .4) + rect(x, 400, 60, 100, "#ffc873") + line(x + 30, 400, x + 30, 500, "#4a3a28", 5)
    b += rect(1060, 520, 60, 100, "#3a2a20") + glow(1090, 600, 120, LAMP, .5)
    b += rect(1040, 616, 120, 14, "#8a7a6a") + rect(1050, 630, 100, 14, "#7a6a5a")
    # a note of music: little glints
    for i in range(4):
        b += circ(700 + i * 90, 440 - (i % 2) * 14, 2.4, "#ffe8a0", op(.7))
    # lamp post
    b += line(420, 640, 420, 380, "#14121e", 10) + rect(400, 340, 44, 48, "#2a2230") + rect(406, 348, 32, 34, "#ffd88a") + glow(422, 366, 240, LAMP, .5)
    b += ell(420, 650, 160, 24, LAMP, op(.18))
    # a cab and horse, small, at the kerb
    b += horse(1440, 740, .5, -1, "#3a2a20") + rect(1470, 654, 120, 46, "#1c1824", 8) + circ(1500, 716, 22, "#14121e") + circ(1568, 716, 22, "#14121e")
    # frost
    b += tufts(9, 700, 880, 28, "#8a92b0")
    b += rect(0, 0, W, H, "#0a1030", 0, op(.12))
    return svg(b)


# ---------------------------------------------------------------- 08b the billiard room
def p08b():
    b = rect(0, 0, W, 560, "#8a7550") + "".join(rect(x, 0, 12, 560, "#7a6642", 0, op(.5)) for x in range(20, W, 90)) + rect(0, 0, W, 110, "#5a4630")
    b += rect(0, 470, W, 90, "#4a3624") + vgrad(0, 560, W, 340, "#4a3020", "#1c1210")
    b += glow(800, 120, 900, LAMP, .5)
    # window on the left with night
    b += rect(106, 190, 290, 250, "#2a1a14", 4) + vgrad(120, 204, 262, 222, "#10162e", "#2a2c58") + line(251, 204, 251, 426, "#2a1a14", 9) + line(120, 290, 382, 290, "#2a1a14", 8)
    b += rect(80, 436, 340, 26, "#5a4028", 4)
    # lamp over table
    b += line(800, 0, 800, 170, "#1a1410", 4) + path("M690 220 L910 220 L860 170 L740 170 Z", "#2c5a3a") + rect(690, 218, 220, 8, "#e8d8a0") + glow(800, 270, 480, "#ffd88a", .6)
    # cues rack on right wall
    for i in range(4):
        b += line(1380 + i * 16, 180, 1360 + i * 24, 520, "#c8a060", 5)
    b += rect(1340, 500, 150, 14, "#4a3020") + path("M1220 250 l70 -16 l0 90 l-70 16 Z", "#3a4a3a")
    # people behind the table
    b += smoke(5, 14, 200, 1400, 120, 520, "#c8b890", .12, (100, 240))
    b += man(1160, 548, 1.0, -1, coat="#2e2e3a", trousers="#201d28", hair="#d8d2c4", style="bald", sit=True, tilt=0) * 0  # placeholder (no)
    b += officer(1120, 560, .98, -1, hair="#3a2c20", moust="#3a2c20", wide=.9, sit=True, arm=[(20, 50), (-10, 90)], coat=GREEN, hat=False) if False else ""
    # Leshchenko and Romashov on the sill
    b += officer(180, 462, .78, 1, hair="#4a3a2a", moust="#3a2c20", wide=.95, sit=True, arm=[(8, 54), (22, 96)]) if False else ""
    b += officer(220, 462, .8, 1, hair="#4a3a2a", moust="#3a2c20", wide=.95, sit=True, arm=[(8, 54), (24, 94)], hat=False)
    b += romashov(330, 462, .8, -1, sit=True, arm=[(10, 56), (26, 90)], hat=False)
    # the billiard table in perspective
    b += rect(250, 700, 1100, 40, "#3a2012") if False else ""
    b += path("M360 640 L1240 640 L1420 780 L180 780 Z", "#2f6a44") + path("M360 640 L1240 640 L1250 654 L350 654 Z", "#1f4a2e")
    b += path("M180 780 L1420 780 L1420 830 L180 830 Z", "#5a3420") + path("M340 636 L1260 636 L1240 650 L360 650 Z", "#6a4228") + path("M180 780 L360 640 M1420 780 L1240 640", "none", "#6a4228", 18)
    b += glow(800, 700, 520, "#ffe0a0", .25)
    # legs
    b += rect(230, 830, 44, 70, "#3a2012") + rect(1326, 830, 44, 70, "#3a2012")
    # balls and pockets
    for px, py in ((360, 642), (800, 640), (1240, 642), (180, 780), (1420, 780)):
        b += circ(px, py, 14, "#14100e")
    for bx, by, c in ((700, 700, "#f4efe2"), (760, 720, "#c8302c"), (880, 690, "#f4efe2"), (1000, 730, "#e0c040"), (560, 740, "#c8302c")):
        b += circ(bx, by, 11, c) + circ(bx - 3, by - 3, 3, "#ffffff", op(.6))
    # figures: Olizar laughing (left of Bek), Bek stretching across table
    b += officer(560, 650, .96, 1, hair="#10100e", moust="#10100e", tall=1.1, wide=.82, arm=[(18, 50), (30, 84)])
    bk = bek(930, 700, .98, -1, arm=[(-50, 40), (-110, 66)], arm2=[(-30, 60), (-72, 92)], hat=False)
    b += lean(bk, 930, 700, 38)
    b += line(840, 610, 600, 700, "#e0c890", 5)  # cue
    # sill figures drawn above table region? (left) - already drawn behind; draw front smoke
    b += smoke(11, 10, 100, 1500, 300, 700, "#c8b890", .09, (80, 200))
    return svg(b)


# ---------------------------------------------------------------- 08c the hall before the ball
def p08c():
    b = hall_wall(630, brk=(375, 800, 1215))
    b += glass_gallery(1180, 250, 330, 190)
    b += rect(1160, 440, 370, 26, "#5a4028", 4)
    # three elderly ladies walking
    for i, (x, dr, hr) in enumerate(((330, "#3a3a4a", "#b8b4ac"), (480, "#5a3a44", "#d8d4cc"), (630, "#2e4a44", "#a8a49c"))):
        b += lady(x, 760 + (i % 2) * 18, 1.0, 1, hair=hr, dress=dr, wide=1.1, arm=[(10, 50), (20, 90)])
    b += romashov(1130, 790, 1.0, 1, arm=[(30, 40), (60, 20)], tilt=22)
    b += glow(800, 720, 800, LAMP, .1) + smoke(3, 5, 100, 1500, 150, 560, "#f0e8d0", .08)
    return svg(b)


# ---------------------------------------------------------------- 08d the vestibule
def p08d():
    b = rect(0, 0, W, 640, "#7a6a52") + "".join(rect(x, 0, 14, 640, "#6a5a44", 0, op(.5)) for x in range(10, W, 80)) + rect(0, 520, W, 120, "#4a3a2c") + rect(0, 514, W, 8, "#2a1e16")
    b += vgrad(0, 640, W, 260, "#5a4a3a", "#2a2018") + "".join(rect(x, 640, 60, 260, "#00000014") for x in range(0, W, 120))
    b += rect(0, 0, W, 60, "#3a2c20") + glow(500, 200, 700, LAMP, .45) + lamp(430, 82, .1, "#c8603c", False) * 0
    b += line(500, 60, 500, 150, "#1a1410", 4) + path("M450 190 L550 190 L530 150 L470 150 Z", "#c8603c") + glow(500, 210, 260, "#ffd88a", .6)
    # mirror at left with gilt frame
    b += rect(70, 140, 270, 400, GOLD, 8) + vgrad(88, 158, 234, 364, "#a8b4b4", "#6a7a7c") + path("M100 520 L300 170 L250 170 L100 440 Z", "#ffffff", op(.15)) + rect(60, 534, 290, 30, "#4a3020", 4)
    b += lady(210, 700, .7, 1, hair="#3a2a20", dress="#6a5a7a") * 0
    # hat stand
    b += line(1000, 190, 1000, 640, "#2a1a10", 12) + "".join(path(f"M1000 {y} q{d*50} -10 {d*70} {-30}", "none", "#2a1a10", 7) for y, d in ((220, 1), (220, -1), (300, 1), (300, -1))) + rect(960, 640, 80, 14, "#2a1a10")
    b += ell(1060, 200, 34, 14, "#2a2a30") + ell(940, 300, 30, 20, "#6a4a30") + rect(1030, 300, 50, 120, "#4a4038", 14) + path("M1030 210 L1090 210 L1080 300 L1040 300 Z", "#5a5a60")
    # glass door right with Raisa behind
    b += rect(1260, 140, 290, 640, "#2a1a10", 6) + rect(1276, 156, 258, 380, "#2e3a5a")
    b += woman(1400, 640, .86, 1, dress="#2a2a34", hair="#ecebe6", style="scarf") + rect(1276, 156, 258, 380, "#7a98c0", 0, op(.22))
    b += rect(1276, 520, 258, 260, "#3a2418") + line(1405, 156, 1405, 520, "#2a1a10", 8) + line(1276, 340, 1534, 340, "#2a1a10", 8) + circ(1300, 560, 8, GOLD)
    b += rect(1276, 156, 258, 380, "#c8d8e8", 0, op(.10))
    b += rect(1180, 0, 90, 900, "#f0f4ff", 0, op(.04))
    # orderlies taking wraps
    b += soldier(1130, 800, .9, -1, arm=[(30, 40), (50, 10)]) + g(path("M0 0 C14 -40 40 -40 60 -10 L40 30 L10 30 Z", "#6a5a4a"), 1100, 640, 1)
    # arrivals: captain and wife
    b += osadchy(740, 800, .98, -1, wide=1.3, coat="#3a4a40") * 0
    b += officer(700, 810, 1.0, 1, hair="#241a14", moust="#241a14", wide=1.3, tall=1.06, arm=[(20, 50), (30, 90)], coat=GREEN)
    b += lady(800, 812, 1.0, -1, hair="#e6c878", dress="#8a5a60", wide=1.2, arm=[(-10, 54), (-24, 94)]) + path("M772 560 q40 -30 90 6 l-10 34 q-40 12 -80 -10 Z", "#8a6a50")
    # Lykachev girls around Romashov
    b += romashov(430, 830, 1.0, 1, arm=[(26, 54), (42, 90)])
    for x, y, dr in ((260, 800, "#e8a0b0"), (560, 790, "#a8c0e0"), (340, 770, "#f0dcc0"), (620, 830, "#d8a0d0")):
        b += lady(x, y, .86, 1 if x < 430 else -1, hair="#6a4a30", dress=dr, arm=[(10, 50), (26, 80)])
    b += smoke(7, 6, 200, 1400, 400, 800, "#f0e8d8", .07)
    return svg(b)


# ---------------------------------------------------------------- dining room base
def dining(late=False, seed=2):
    b = rect(0, 0, W, 560, "#a8987a") + "".join(rect(x, 0, 10, 560, "#98886a", 0, op(.5)) for x in range(20, W, 80)) + rect(0, 0, W, 90, "#4a3a2c")
    b += rect(0, 440, W, 120, "#5a4a38") + vgrad(0, 560, W, 340, "#4a3424", "#1c1410")
    # kitchen door with light
    b += rect(1190, 200, 190, 360, "#2a1a10", 4) + rect(1204, 214, 162, 346, "#ffc873") + glow(1285, 400, 300, LAMP, .5) + man(1285, 558, .8, -1, coat="#e8e3d6", apron=True, hair="#4a3a2a", arm=[(20, 50), (34, 90)])
    b += rect(1204, 214, 162, 346, "#ffd890", 0, op(.35))
    # newspapers on wall, picture of the Tsar
    b += frame(180, 180, 140, 180, "#6a5a48") + frame(380, 200, 110, 140, "#5a4a3a") + rect(640, 200, 200, 90, "#d8d0b8", 0, "transform='rotate(-2 740 245)'")
    b += line(740, 0, 740, 90, "#1a1410", 3)
    for x in (400, 1000):
        b += line(x, 0, x, 150, "#1a1410", 4) + path(f"M{x-50} 200 L{x+50} 200 L{x+36} 150 L{x-36} 150 Z", "#c89a50") + glow(x, 210, 420, LAMP, .5 if not late else .38)
    b += glow(800, 300, 900, LAMP, .2)
    return b


def table_oil(x0, x1, ytop, ybot, col="#7e8c80"):
    b = path(f"M{x0} {ytop} L{x1} {ytop} L{x1+40} {ybot} L{x0-40} {ybot} Z", col) + path(f"M{x0} {ytop} L{x1} {ytop} L{x1+4} {ytop+10} L{x0-4} {ytop+10} Z", "#d8d8c8", op(.55))
    for i in range(1, 12):
        xx = x0 + (x1 - x0) * i / 12
        b += line(xx, ytop, xx - (x0 - (x0 - 40)) * 0 + (xx - 800) * .08, ybot, "#5a6a5c", 3, op(.4))
    return b


def table_stuff(seed, x0, x1, y, n=9):
    r = R(seed)
    b = ""
    for i in range(n):
        x = r.uniform(x0, x1)
        k = r.random()
        if k < .4:
            b += rect(x - 6, y - 40, 12, 40, "#2a4a2a", 3) + rect(x - 3, y - 54, 6, 16, "#2a4a2a")
        elif k < .7:
            b += path(f"M{x-9} {y-24} L{x+9} {y-24} L{x+6} {y} L{x-6} {y} Z", "#e8f0f4", op(.8))
        elif k < .85:
            b += plate(x, y, "#b8602c", .5)
        else:
            b += rect(x - 26, y - 6, 52, 8, "#e8e0cc") + rect(x - 20, y - 8, 40, 5, "#cfc8b4")
    return b


def sitter(x, y, s, flip, who, **k):
    return who(x, y, s, flip, sit=True, seat="#4a2e22", **k)


# ---------------------------------------------------------------- 08e Bobetinsky in the dining room
def p08e():
    b = dining(False, 2)
    b += sitter(300, 585, 1.0, 1, archakovsky, hat=False, arm=[(20, 40), (50, 30)])
    b += sitter(1010, 585, 1.0, -1, officer, hair="#5a4a3a", moust="#5a4a3a", hat=False, arm=[(0, 54), (-20, 70)])
    b += sitter(140, 585, .95, 1, officer, hair="#8a6a3a", hat=False)
    b += table_oil(60, 1180, 600, 900) + table_stuff(4, 100, 1150, 610, 13)
    b += cup(520, 618, 1.1) + cup(860, 630, 1.1)
    b += rect(620, 590, 180, 16, "#e0d8c0") + path("M640 586 l50 -4 l8 14 l-52 4 Z", "#d8d0b8")
    # Bobetinsky posing, Romashov talking
    b += bobetinsky(1340, 850, 1.1, -1, hat=False, arm=[(-40, 20), (-60, -10)], arm2=[(30, 30), (44, 4)], wide=1.05)
    b += romashov(1470, 860, 1.05, -1, hat=False, arm=[(-18, 56), (-34, 92)])
    b += smoke(5, 16, 0, 1600, 80, 560, "#bdb4d0", .13, (120, 260)) + smoke(6, 8, 0, 1600, 600, 860, "#bdb4d0", .07)
    return svg(b)


# ---------------------------------------------------------------- 08h Lekh and Raisa at the dining room door
def p08h():
    b = dining(False, 3)
    b += rect(560, 120, 420, 480, "#2a1a10", 4) + rect(580, 140, 380, 460, "#e8d8b0") + glow(770, 380, 520, "#ffe8b0", .55)
    b += hall_peek() if False else ""
    b += line(770, 140, 770, 600, "#d8c8a0", 4)
    # Raisa in the doorway in a ball dress, and Bobetinsky taking her
    b += raisa(740, 770, 1.12, -1, dress="#c26a8a", arm=[(-30, 40), (-70, 10)], arm2=[(-4, 60), (-10, 100)])
    b += bobetinsky(930, 770, 1.1, -1, hat=False, arm=[(-30, 50), (-60, 70)], wide=1.0)
    # table at the left, Lekh and Romashov
    b += sitter(230, 640, 1.0, 1, lekh, arm=[(20, 40), (56, 6)], arm2=[(10, 50), (30, 70)])
    b += sitter(120, 640, .9, 1, officer, hair="#6a5a40", moust="#6a5a40", hat=False)
    b += table_oil(-60, 480, 650, 900) + table_stuff(8, 10, 440, 660, 6) + cup(330, 668, 1.1)
    b += glow(290, 330, 120, "#ff8a60", .0)
    b += romashov(520, 900, 1.05, -1, hat=False, sit=False, arm=[(-20, 56), (-34, 92)]) * 0
    b += sitter(470, 640, 1.0, -1, romashov, hat=False, arm=[(-14, 56), (-30, 84)]) if False else ""
    b += smoke(5, 14, 0, 1600, 80, 600, "#bdb4d0", .12, (120, 260))
    b += officer(1370, 860, 1.0, -1, hair="#3a2c20", moust="#3a2c20", hat=False, arm=[(-20, 56), (-10, 100)])
    return svg(b)


# ---------------------------------------------------------------- 09a the ball
def p09a():
    b = hall_wall(630, sparks=False, chairs=False)
    b += glass_gallery(560, 24, 480, 90) * 0
    # cloakroom door on the right
    b += rect(1400, 270, 150, 360, "#2a1a10", 4) + rect(1412, 284, 126, 346, "#6a5a4a") + glow(1475, 400, 200, LAMP, .3)
    # ladies seated alone along the left wall
    for i, (x, dr) in enumerate(((130, "#8a5a6a"), (280, "#5a6a8a"), (420, "#6a7a5a"))):
        b += vienna(x, 662, 1.0) + lady(x + 10, 640, .88, 1, hair="#5a4030", dress=dr, sit=True, arm=[(8, 50), (24, 76)]) * 0
        b += woman(x + 6, 650, .84, 1, dress=dr, hair="#5a4030", style="bun", sit=True, arm=[(8, 50), (24, 70)])
    b += glow(800, 700, 800, LAMP, .1)
    # couples whirling
    b += couple(680, 780, .98, lambda x, y, s, f, **k: officer(x, y, s, f, hair="#2a2018", moust="#2a2018", tall=1.1, wide=.9, **k), wd="#e8e8f0")
    b += couple(960, 740, .84, bobetinsky, wd="#f0c8d8", pose=1)
    b += couple(1130, 800, 1.0, archakovsky, wd="#f0a0b0", flip=-1) * 0
    b += archakovsky(1110, 800, .98, 1, hat=False, arm=[(50, 34), (96, 20)]) + child(1190, 802, 1.15, -1, col="#e8a0b8", hair="#8a6a3a")
    # Raisa near cloakroom door, fan, Olizar bows
    b += raisa(1340, 760, 1.05, -1, dress="#c26a8a", arm=[(-30, 40), (-50, 10)], arm2=[(-6, 60), (-14, 100)])
    b += officer(1480, 800, 1.05, -1, hair="#10100e", moust="#10100e", tall=1.1, wide=.85, arm=[(-20, 60), (-10, 100)], tilt=18, hat=False)
    b += romashov(1000, 880, 1.0, -1, arm=[(-18, 56), (-34, 92)]) * 0
    b += romashov(380, 850, 1.04, 1, arm=[(14, 60), (22, 108)])
    b += smoke(9, 8, 0, 1600, 200, 800, "#f0e0b0", .08)
    return svg(b)


# ---------------------------------------------------------------- 09b the third quadrille (crowded, side view of the hall)
def p09b():
    b = hall_wall(600, chairs=False)
    b += glass_gallery(1130, 200, 360, 200)
    b += rect(1110, 400, 400, 24, "#5a4028", 4)
    # two lines of couples
    for k, (x, y, s) in enumerate(((200, 700, .82), (360, 700, .84), (520, 700, .86), (680, 700, .88), (840, 700, .9))):
        mm = (officer, bobetinsky, archakovsky, vetkin, officer)[k]
        kw = {"hair": "#3a2c20", "moust": "#3a2c20"} if mm is officer else {}
        b += mm(x, y, s, 1, **kw, hat=False)
    for k, x in enumerate((240, 400, 560, 720, 880)):
        b += lady(x + 30, 730 + (k % 2) * 4, .88 + k * .02, -1, hair=("#4a3224", "#8a6a3a", "#2a1a14")[k % 3], dress=("#f0c8d8", "#a8c0e0", "#e8dcc0", "#c8a0d0", "#a0d0b8")[k])
    # Romashov and Raisa as partners
    b += romashov(1040, 840, 1.1, -1, arm=[(-30, 40), (-60, 50)])
    b += raisa(1200, 846, 1.1, -1, dress="#c26a8a", arm=[(-20, 54), (-10, 96)])
    b += officer(1000, 790, .98, 1, hair="#5a4a40", moust="#5a4a40", hat=False) * 0
    b += bobetinsky(1380, 820, 1.0, 1, hat=False, arm=[(40, 30), (80, 0)], wide=1.0)
    b += glow(800, 700, 800, "#ffd070", .12) + smoke(12, 14, 0, 1600, 300, 860, "#e8d098", .1)
    return svg(b)


# ---------------------------------------------------------------- 09c the mazurka and quarrel (edge of the hall)
def p09c():
    b = hall_wall(640, sparks=True, chairs=False)
    b += glass_gallery(1080, 220, 420, 210)
    b += rect(1060, 430, 460, 24, "#5a4028", 4)
    b += parquet(640)
    # dancers behind, blurred by dust
    for k, x in enumerate((120, 330, 560, 760)):
        mm = (archakovsky, officer, bobetinsky, vetkin)[k]
        kw = {"hair": "#2a2018", "moust": "#2a2018"} if mm is officer else {}
        b += g(mm(x, 800, .86, 1, hat=False, **kw, arm=[(40, 40), (80, 24)]), 0, 0, 1) + lady(x + 54, 804, .86, -1, hair="#4a3224", dress=("#f0c8d8", "#a8c0e0", "#e8dcc0", "#c8a0d0")[k])
    b += lean(bobetinsky(470, 700, .72, 1, hat=False, arm=[(30, 40), (60, 60)]), 470, 700, 26)
    b += rect(0, 380, W, 420, "#f0e0a0", 0, op(.08)) + smoke(21, 12, 0, 1600, 450, 800, "#e8d098", .14)
    # the quarrel
    b += romashov(1130, 880, 1.12, 1, arm=[(30, 40), (56, 18)], tilt=-8)
    b += raisa(1290, 880, 1.1, -1, dress="#c26a8a", arm=[(-30, 40), (-50, 10)], arm2=[(-6, 60), (-14, 100)])
    b += peterson(1480, 860, 1.0, -1, hat=False, arm=[(-18, 54), (-10, 100)])
    return svg(b)


# ---------------------------------------------------------------- 09g the dining room late
def p09g():
    b = dining(True, 7)
    b += rect(0, 0, W, 900, "#14102a", 0, op(.12))
    b += sitter(180, 590, 1.0, 1, archakovsky, hat=False, arm=[(20, 40), (56, 14)])
    b += sitter(360, 590, 1.0, -1, officer, hair="#8a6a3a", moust="#8a6a3a", hat=False)
    b += sitter(700, 590, .98, 1, officer, hair="#3a2c20", moust="#3a2c20", hat=False, arm=[(10, 52), (30, 64)])
    b += table_oil(-60, 900, 610, 900) + table_stuff(31, 0, 860, 620, 18)
    # Vetkin and Romashov on the right, leaning toward each other
    b += sitter(1010, 590, 1.0, 1, vetkin, hat=False, arm=[(14, 56), (30, 70)], tilt=-8)
    b += sitter(1180, 590, 1.0, -1, romashov, hat=False, arm=[(-20, 54), (-42, 40)])
    b += table_oil(880, 1500, 610, 900) + table_stuff(32, 900, 1480, 620, 12) + cup(1100, 640, 1.2)
    b += path("M1090 612 l-6 -44 l12 0 l-6 44", "#d8e8f0", op(.7))
    # Osadchy and Vetkin lead drunk Lekh to the door (left rear -> kitchen door area)
    b += osadchy(1360, 830, 1.0, -1, hat=False, arm=[(-20, 50), (-44, 40)]) + lekh(1470, 840, 1.0, -1, tilt=14, arm=[(-10, 56), (4, 100)])
    b += smoke(17, 22, 0, 1600, 60, 600, "#a8a0c8", .15, (140, 280)) + smoke(18, 8, 0, 1600, 600, 860, "#a8a0c8", .08)
    return svg(b)


# ---------------------------------------------------------------- 09h the card table at dawn
def p09h():
    b = rect(0, 0, W, 560, "#7a7466") + rect(0, 0, W, 80, "#4a4236") + vgrad(0, 560, W, 340, "#3a2a1e", "#18110e")
    b += rect(560, 120, 480, 330, "#2a1e16", 6) + vgrad(580, 140, 440, 290, "#8a9aa8", "#b8bcb0") + line(800, 140, 800, 430, "#2a1e16", 10) + line(580, 280, 1020, 280, "#2a1e16", 8)
    b += rect(540, 440, 520, 20, "#4a3a2c") + glow(800, 280, 600, "#c8d4dc", .35)
    b += rect(0, 0, W, 900, "#e8e0b8", 0, op(.05))
    # the card table (green baize) in perspective
    b += path("M300 650 L1300 650 L1480 790 L120 790 Z", "#2c6040") + path("M120 790 L1480 790 L1480 850 L120 850 Z", "#4a2e1c") + path("M300 650 L1300 650 L1308 662 L292 662 Z", "#4a2e1c")
    for i in range(14):
        r = R(i)
        x, y = r.uniform(300, 1300), r.uniform(680, 770)
        b += line(x, y, x + r.uniform(20, 50), y + r.uniform(-6, 10), "#e8e8e0", 2, op(.65))
    for x, y, n in ((620, 705, 5), (1020, 720, 4), (820, 740, 6)):
        for k in range(n):
            b += ell(x + k * 2, y - k * 5, 26, 8, "#c8ccd0") + ell(x + k * 2, y - k * 5 - 3, 22, 6, "#e8ecf0")
    for x, y in ((460, 710), (760, 690), (1150, 700), (560, 770)):
        b += rect(x, y, 56, 26, "#c8b890", 2, f'transform="rotate({(x%7)*4-10} {x} {y})"') + rect(x + 6, y + 6, 44, 6, "#a89868", 0, f'transform="rotate({(x%7)*4-10} {x} {y})"')
    for x, y in ((400, 668), (1200, 672), (800, 664)):
        b += g(rect(-9, -52, 18, 52, "#d8d0b0") + rect(-22, 0, 44, 8, "#8a6a30") + path("M0 -140 C10 -90 6 -66 0 -56 C-6 -66 -10 -90 0 -140 Z", "#ffcf4a") + path("M0 -100 C4 -80 2 -66 0 -62 C-2 -66 -4 -84 0 -100 Z", "#fff2b0"), x, y, 1) + glow(x, y - 100, 120, "#ffc873", .35)
    # the players
    b += vetkin(260, 840, 1.1, 1, sit=True, seat="#4a2e22", tilt=-28, hat=False, arm=[(0, 60), (-6, 80)]) * 0
    b += sitter(250, 700, 1.1, 1, vetkin, hat=False, tilt=-24, arm=[(8, 58), (14, 100)], arm2=[(0, 58), (20, 98)])
    b += sitter(1330, 700, 1.0, -1, officer, hair="#6a5a4a", moust="#6a5a4a", hat=False, arm=[(-16, 50), (-40, 40)])
    b += sitter(520, 650, .96, 1, officer, hair="#241a14", moust="#241a14", hat=False, arm=[(40, 40), (80, 50)])
    b += officer(980, 650, 1.0, -1, hair="#4a3a2a", moust="#3a2c20", wide=.95, hat=False, arm=[(-12, 56), (-20, 100)], tilt=10) * 0
    b += officer(930, 660, 1.0, -1, hair="#4a3a2a", moust="#3a2c20", wide=.95, hat=False, arm=[(-12, 56), (-20, 100)], tilt=8)
    b += romashov(1130, 640, .96, -1, hat=False, arm=[(-18, 56), (-34, 92)])
    # Archakovsky at a separate small table with two ensigns, far right
    b += rect(1360, 480, 150, 8, "#4a3020") + rect(1380, 488, 8, 70, "#4a3020") + rect(1480, 488, 8, 70, "#4a3020")
    b += lbov(1390, 560, .52, 1, hat=False, sit=True) * 0
    b += archakovsky(1385, 560, .6, 1, hat=False, sit=True) + lbov(1500, 560, .6, -1, hat=False, sit=True) + officer(1440, 540, .5, -1, hair="#d6b878", hat=False, sit=True) * 0
    b += smoke(5, 10, 0, 1600, 100, 600, "#bcbcb0", .12, (120, 240))
    return svg(b)


# ---------------------------------------------------------------- chapter X: the parade ground
def parade_sky(col=("#f6dcb0", "#cfdde8", "#8cb0d4")):
    return vgrad(0, 0, W, 420, *col[::-1]) if False else vgrad(0, 0, W, 460, "#7fa6d0", "#cfdde8", "#f8e2b8")


def fence_bloom(y=480, n=18, seed=5):
    r = R(seed)
    b = rect(0, y, W, 12, "#6a5a48") + "".join(rect(x, y - 70, 10, 100, "#7a6a58") for x in range(10, W, 90))
    b += rect(0, y - 54, W, 8, "#8a7a68")
    for _ in range(n * 6):
        x = r.uniform(0, W)
        b += circ(x, y - r.uniform(60, 190), r.uniform(10, 30), r.choice(["#f4f0e8", "#e8e4dc", "#f8f4ec"]), op(.95))
    for _ in range(40):
        b += circ(r.uniform(0, W), y - r.uniform(40, 150), r.uniform(14, 34), "#58783c", op(.8))
    return b


def ground(y0=470):
    return vgrad(0, y0, W, H - y0, "#cdbd96", "#b09a6a") + tufts(3, y0 + 20, H - 20, 36, "#8a8a52")


def p10a():
    b = parade_sky() + glow(250, 200, 520, "#ffe8b0", .5)
    b += hill(440, "#8aa070", 2, 14) + hill(468, "#6a8a54", 5, 10) + fence_bloom(470, 18, 5)
    b += ground(470) + ell(800, 790, 900, 40, "#9a8456", op(.3))
    # long shadows
    b += path("M300 880 L1300 600 L1360 640 L400 900 Z", "#6a5a3c", op(.18))
    # distant ranks of soldiers
    b += soldiers_row(560, 560, 14, 46, .46, 11, True) + soldiers_row(540, 590, 15, 48, .48, 12, True)
    b += sliva(1000, 640, .6, 1, hat=True, arm=[(14, 50), (22, 86)]) * 0
    b += sliva(1180, 640, .64, -1, arm=[(-18, 40), (-26, 8)])
    b += ell(1180, 646, 50, 8, "#6a5a3c", op(.35))
    # Romashov in the foreground, walking, late
    b += romashov(380, 850, 1.3, 1, arm=[(20, 50), (36, 86)], arm2=[(-24, 60), (-30, 100)], tilt=-8)
    b += ell(340, 856, 90, 12, "#6a5a3c", op(.3))
    return svg(b)


def p10b():
    b = parade_sky() + glow(1300, 160, 500, "#fff0c8", .55)
    b += hill(430, "#8aa070", 12, 12) + fence_bloom(450, 10, 8) + ground(450)
    # the company at gymnastics: rows in unbuttoned tunics
    r = R(40)
    for row, (y, s, n) in enumerate(((520, .42, 20), (570, .5, 18), (630, .58, 16))):
        for i in range(n):
            x = 120 + i * (1400 / n) + (row % 2) * 24
            pose = r.choice([[(30, 50), (50, 10)], [(40, 20), (60, -20)], [(10, 40), (20, 90)]])
            b += soldier(x, y + r.uniform(-4, 4), s, 1, summer=True, hat=False, hair=r.choice(["#7a5a3a", "#3a2a1c", "#b89a68", "#1c1410"]), arm=pose, arm2=pose)
    # parallel bars with Lbov in blue shirt
    b += "".join(line(x, 760, x, 880, "#6a4a2a", 10) for x in (200, 520, 560, 880)) + line(180, 770, 900, 770, "#8a6a40", 10) + line(170, 800, 910, 800, "#8a6a40", 10)
    b += man(540, 640, 1.0, 1, coat="#4a6aa8", trousers="#22292a", hair="#d6b878", style="short", wide=.8, arm=[(20, -30), (46, -66)], arm2=[(-20, -26), (-44, -60)]) * 0
    b += lean(man(540, 840, 1.0, 1, coat="#4a6aa8", trousers="#22292a", hair="#d6b878", style="short", wide=.8, arm=[(30, 30), (36, 100)], arm2=[(-10, 40), (-8, 100)]), 540, 770, -14)
    # officers at the middle of the field
    b += sliva(1080, 700, .7, -1, arm=[(-18, 40), (-26, 8)]) + vetkin(1220, 704, .7, -1, arm=[(-14, 50), (-18, 80)]) + romashov(1340, 710, .72, -1, arm=[(-14, 56), (-20, 90)])
    b += ell(1220, 712, 200, 10, "#7a6a46", op(.25))
    # NCO
    b += soldier(900, 660, .62, -1, hat=True, summer=True, arm=[(-24, 40), (-44, 10)])
    return svg(b)


def p10c():
    b = parade_sky() + hill(420, "#8aa070", 22, 14) + rect(0, 440, W, 10, "#6a5a48")
    b += "".join(rect(x, 400, 8, 80, "#7a6a58") for x in range(10, W, 110)) + ground(450)
    # large wooden inclined ladder
    b += path("M520 800 L1020 220 L1060 232 L580 810 Z", "#6a4a2a") + path("M640 820 L1140 240 L1180 252 L700 830 Z", "#6a4a2a")
    for i in range(12):
        t = i / 11
        b += line(540 + t * 500, 790 - t * 560, 660 + t * 500, 800 - t * 560, "#8a6a40", 8)
    b += line(520, 800, 520, 880, "#4a3220", 8) + line(1020, 220, 1020, 880, "#4a3220", 8) * 0
    # platoon waiting in a line (left)
    for i in range(7):
        b += soldier(100 + i * 56, 690 + i * 3, .6, 1, hat=True, summer=False, arm=[(8, 54), (14, 90)])
    # Khlebnikov at the foot, far, with NCO, Romashov approaches
    b += khlebnikov(1180, 860, .86, -1, hat=True, arm=[(-4, 40), (-24, 14)], tilt=10)
    b += soldier(1330, 860, .92, -1, hat=True, arm=[(-18, 56), (-22, 96)])
    b += romashov(1470, 880, 1.0, -1, arm=[(-18, 56), (-30, 92)])
    b += ell(1250, 872, 220, 12, "#7a6a46", op(.3))
    b += rect(0, 0, W, 900, "#fff0c8", 0, op(.04))
    return svg(b)


def p10d():
    b = parade_sky() + glow(1100, 140, 600, "#fff4d0", .6)
    b += hill(440, "#8aa070", 32, 14) + fence_bloom(470, 8, 9) + ground(470)
    # resting soldiers in loose groups far behind
    r = R(33)
    for gx in (300, 640, 1000, 1330):
        for k in range(5):
            b += soldier(gx + r.uniform(-90, 90), 570 + r.uniform(0, 40), .42, r.choice([1, -1]), summer=True, hat=r.random() < .5, hair=r.choice(["#7a5a3a", "#3a2a1c", "#b89a68"]), sit=r.random() < .4)
    # parallel bars and rifle rack, greatcoats on the grass
    b += "".join(line(x, 640, x, 710, "#6a4a2a", 7) for x in (110, 300)) + line(100, 648, 310, 648, "#8a6a40", 7)
    b += rect(1400, 600, 160, 12, "#5a3a20") + "".join(line(1410 + i * 20, 540, 1402 + i * 20, 600, "#2a2a30", 4) for i in range(7))
    b += ell(1230, 830, 70, 20, COAT) + ell(1310, 850, 54, 16, "#7a7868")
    # the group of four officers in front
    b += sliva(640, 860, 1.12, 1, arm=[(50, 36), (90, 4)], arm2=[(-30, 40), (-40, 8)])
    b += vetkin(850, 870, 1.12, -1, arm=[(-14, 54), (-20, 90)])
    b += lbov(1010, 876, 1.1, -1, arm=[(-16, 56), (-24, 92)])
    b += romashov(1130, 884, 1.12, -1, arm=[(-18, 56), (-30, 92)])
    b += ell(900, 884, 300, 14, "#7a6a46", op(.3))
    return svg(b)


# ---------------------------------------------------------------- registry
PIC = {
    "08a_club_house": p08a,
    "08b_billiard_room": p08b,
    "08c_club_hall_ladies": p08c,
    "08d_vestibule_arrivals": p08d,
    "08e_club_dining_room": p08e,
    "08h_lekh_and_raisa": p08h,
    "09a_ballroom_waltz": p09a,
    "09b_third_quadrille": p09b,
    "09c_mazurka_quarrel": p09c,
    "09g_dining_room_night": p09g,
    "09h_card_table_dawn": p09h,
    "10a_late_morning_parade_ground": p10a,
    "10b_company_at_gymnastics": p10b,
    "10c_ladder_and_khlebnikov": p10c,
    "10d_officers_by_the_bars": p10d,
}
ALIAS = {
    "08f_duel_debate": "08e_club_dining_room",
    "08g_osadchy_speech": "08e_club_dining_room",
    "09d_hall_quarrel": "09c_mazurka_quarrel",
    "09e_mazurka_figure": "09c_mazurka_quarrel",
    "09f_peterson_leaves": "09a_ballroom_waltz",
    "10e_old_generals_talk": "10d_officers_by_the_bars",
    "10f_romashov_defies_sliva": "10d_officers_by_the_bars",
}

if __name__ == "__main__":
    import os, sys
    out = sys.argv[1] if len(sys.argv) > 1 else "art"
    os.makedirs(out, exist_ok=True)
    for k, f in PIC.items():
        open(f"{out}/{k}.svg", "w", encoding="utf-8").write(f())

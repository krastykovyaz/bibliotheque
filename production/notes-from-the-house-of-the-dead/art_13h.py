#!/usr/bin/env python3
"""Notes from the House of the Dead, block 13: the pictures WITHOUT people (plan_13.json, people == false).
Each function returns the SVG body (1600x900); artlib.svg() wraps it."""
import math
from dead_common import *
import artlib


# ---------------------------------------------------------------- helpers
def b13h_planks(xs, vx, vy, y0, ybot, col, o, w):
    """floor boards running toward the vanishing point (vx, vy); from ybot (near) up to the line y0"""
    t = (y0 - vy) / (ybot - vy)
    return "".join(line(xb, ybot, vx + (xb - vx) * t, y0, col, w, op(o)) for xb in xs)


def b13h_bed(x, y, s=1.0, flip=1):
    """iron-framed hospital bed, side view; (x, y) = floor under its middle"""
    b = ell(0, 4, 150, 12, "#000", op(.35))
    b += line(-118, 0, -118, -80, "#2a2c34", 9) + line(112, 0, 112, -80, "#2a2c34", 9)
    b += path("M-120 -92 Q-70 -116 -10 -96 Q40 -120 118 -94 L118 -80 L-120 -80 Z", "#7a6a58")
    b += path("M-10 -96 Q40 -120 118 -94", "none", "#5a4e40", 3)
    b += rect(-130, -90, 260, 12, "#3a3c46", 3)
    b += ell(-96, -108, 26, 12, "#d8d2c4") + ell(-98, -104, 20, 6, "#f4f0e8", op(.7))
    b += rect(-146, -184, 10, 96, "#3a3c46", 3) + rect(-146, -184, 30, 8, "#3a3c46", 3) + line(-136, -140, -118, -140, "#3a3c46", 4)
    return g(b, x, y, s, flip)


def b13h_bunk(x, y, s=1.0, flip=1):
    """two-tier plank bunk of the barrack, rumpled bedding, fleas on the pillows; (x, y) = floor"""
    b = ell(0, 6, 190, 12, "#000", op(.4))
    b += rect(-186, -200, 12, 200, "#4a3220") + rect(174, -200, 12, 200, "#4a3220")
    b += rect(-186, -96, 372, 14, "#8a6a3c", 2) + rect(-178, -112, 340, 16, "#9a8a78", 4)
    b += path("M-150 -112 Q-40 -132 40 -112 Q90 -128 150 -110 L150 -96 L-150 -96 Z", "#a09480")
    b += ell(-120, -124, 40, 14, "#6a6458") + ell(70, -120, 26, 9, "#5e584c")
    b += rect(-186, -208, 372, 14, "#8a6a3c", 2) + rect(-178, -224, 340, 16, "#b0a494", 4)
    b += path("M-150 -224 Q-60 -244 10 -224 Q70 -240 150 -222 L150 -208 L-150 -208 Z", "#c4b8a4")
    b += ell(-132, -236, 30, 12, "#eae6dc")
    for fx, fy in ((-142, -240), (-124, -232), (-138, -226), (-118, -242), (40, -226), (60, -232), (-40, -218)):
        b += circ(fx, fy, 1.8, "#1a1210")
    return g(b, x, y, s, flip)


def b13h_bucket(x, y, s=1.0):
    b = path("M-22 -50 L22 -50 L18 0 L-18 0 Z", "#6e6e74") + ell(0, -50, 22, 6, "#2a1a10")
    b += line(-20, -42, 19, -42, "#3a3a42", 4) + line(-18, -14, 17, -14, "#3a3a42", 4)
    b += path("M-22 -48 Q0 -76 22 -48", "none", "#3a3a42", 3)
    return g(b, x, y, s)


def b13h_stool(x, y, s=1.0):
    b = line(-20, -40, -24, 0, "#4a3220", 6) + line(20, -40, 24, 0, "#4a3220", 6) + line(0, -40, 0, 2, "#4a3220", 6)
    b += ell(0, -44, 28, 7, "#8a6a40") + ell(0, -46, 26, 5, "#a88450", op(.6))
    return g(b, x, y, s)


def b13h_window_open(x, y, w, h):
    """window in the end wall, raised open, with iron bars: pale blue night, dawn green on the horizon"""
    b = rect(x - 12, y - 12, w + 24, h + 24, "#3a2a1e", 4) + vgrad(x, y, w, h, "#6f8fc0", "#b8d4e0", "#c4e4c8")
    for sx, sy, sr in ((x + 20, y + 18, 2), (x + 70, y + 40, 1.5), (x + 120, y + 14, 2), (x + 96, y + 62, 1.2), (x + 34, y + 78, 1.4)):
        b += circ(sx, sy, sr, "#fffbe8")
    for k in range(1, 4):
        b += line(x + w * k / 4, y, x + w * k / 4, y + h, "#1e1a18", 5)
    b += line(x, y + h * .5, x + w, y + h * .5, "#1e1a18", 5)
    b += rect(x - 36, y - 12, 22, h + 24, "#5a4432", 2) + rect(x + w + 14, y - 12, 22, h + 24, "#5a4432", 2)
    return b


def b13h_stroke_band(x, y, length, width, col):
    """a broad smear of tar running down a board: straight sides, a rounded lower end, and a drip"""
    xl, xr = x, x + width
    d = (f"M{xl} {y} L{xr} {y} L{xr} {y + length * .7:.0f} "
         f"Q{xr - width * .2:.0f} {y + length * .86:.0f} {x + width * .5:.0f} {y + length:.0f} "
         f"Q{xl + width * .2:.0f} {y + length * .86:.0f} {xl} {y + length * .7:.0f} Z")
    dw = max(4, width * .14)
    b = path(d, col)
    b += line(x + width * .5, y + length, x + width * .5, y + length + 20, col, dw) + circ(x + width * .5, y + length + 22, dw, col)
    return b


def b13h_hand(cx, cy, s, col):
    """a black handprint, five fingers"""
    b = ell(cx, cy, 22 * s, 26 * s, col)
    for fx, fy in ((-16, -34), (-5, -42), (6, -40), (16, -32)):
        b += circ(cx + fx * s, cy + fy * s, 8 * s, col)
    b += ell(cx + 26 * s, cy + 4 * s, 9 * s, 14 * s, col, 'transform="rotate(-25 %.0f %.0f)"' % (cx + 26 * s, cy + 4 * s))
    return b


def b13h_crow(x, y, s=1.0, flip=1):
    b = line(-2, 10, -4, 26, "#2a2224", 3) + line(4, 10, 6, 26, "#2a2224", 3)
    b += path("M-16 -4 L-44 -12 L-40 4 Z", "#121014") + ell(0, 0, 22, 12, "#121014") + circ(16, -10, 9, "#121014")
    b += path("M24 -12 L38 -6 L24 -4 Z", "#4a4448") + circ(19, -12, 1.8, "#c8b060")
    return g(b, x, y, s, flip)


def b13h_bird(x, y, s=1.0):
    """a sparrow on the ground"""
    b = path("M-8 -2 L-20 -6 L-16 2 Z", "#5a4636") + ell(0, 0, 10, 7, "#6e5a46") + circ(9, -6, 5, "#7c6650")
    b += path("M14 -7 L19 -5 L14 -3 Z", "#8a7a60")
    return g(b, x, y, s)


def b13h_burdock(x, y, s=1.0, rot=0, col="#1e3a2a"):
    """a leaf of burdock or nettle standing in the foreground"""
    b = line(0, 0, 14, -60, "#2a4a34", 4) + ell(14, -60, 46, 16, col, 'transform="rotate(%d 14 -60)"' % (rot - 30))
    b += ell(-6, -40, 40, 13, col, 'transform="rotate(%d -6 -40)"' % (rot + 30))
    return g(b, x, y, s)


def b13h_pine(x, base, h, w, col, lean=0):
    """a tall straight pine trunk with a crown of needles at the top"""
    top = base - h
    b = path(f"M{x - w / 2:.0f} {base:.0f} L{x - w * .3:.0f} {top:.0f} L{x + w * .3:.0f} {top:.0f} L{x + w / 2:.0f} {base:.0f} Z", col)
    b += line(x - w * .12, base, x - w * .08, top + h * .1, "#c08a5a", max(2, w * .18), op(.6))
    crown = top + h * .07
    cr = max(10, w * 2.4)
    for k, (dx, dy, rx, ry) in enumerate(((0, 0, 1.0, .55), (-cr * .7, cr * .25, .8, .42), (cr * .7, cr * .22, .8, .42), (0, cr * .5, 1.3, .4))):
        b += ell(x + dx, crown + dy, cr * rx, cr * ry, ("#2e4a2c", "#3e5a34", "#27402a", "#34502e")[k % 4])
    return b


def b13h_cart(x, y, s=1.0):
    """a plain peasant cart (telega), abandoned on the track; (x, y) = ground under its middle"""
    b = ell(0, 6, 190, 16, "#000", op(.35))
    b += line(-120, -140, -210, -118, "#5a4026", 12) + line(-120, -120, -210, -96, "#5a4026", 10)
    b += rect(-130, -190, 260, 20, "#8a6a40", 4) + rect(-130, -232, 260, 8, "#6a4e2e", 3)
    for px in (-100, -40, 20, 80):
        b += line(px, -190, px, -172, "#5a4026", 3)
    for wx in (-120, 120):
        b += circ(wx, -110, 108, "#3a2818") + circ(wx, -110, 94, "none", 'stroke="#8a6a40" stroke-width="6"')
        for k in range(8):
            a = math.pi * k / 4
            b += line(wx, -110, wx + 84 * math.cos(a), -110 + 84 * math.sin(a), "#6a4a2a", 5)
        b += circ(wx, -110, 12, "#2a1a10")
    return g(b, x, y, s)


def b13h_horse_low(x, y, s=1.0, flip=1, col="#6a3c24"):
    """a bay horse in harness, head lowered towards the sand; (x, y) = hooves under its middle"""
    b = ""
    for x0, x1 in ((-100, -104), (-64, -68), (60, 64), (96, 100)):
        b += line(x0, -120, x1, 0, col, 20) + ell(x1, -2, 14, 7, INK)
    b += path("M-130 -170 C-100 -206 -30 -214 30 -200 C70 -194 96 -182 110 -160 C100 -140 60 -126 0 -122 C-60 -118 -110 -126 -130 -150 Z", col)
    b += path("M-128 -176 C-160 -170 -170 -130 -156 -100 C-146 -120 -140 -140 -124 -160 Z", INK)
    b += path("M80 -196 C120 -180 150 -130 170 -80 L196 -40 L212 -34 L196 -6 L160 -20 C128 -76 100 -120 60 -150 Z", col)
    b += ell(196, -28, 26, 16, col, 'transform="rotate(30 196 -28)"')
    b += path("M66 -196 C92 -206 110 -196 130 -168 L118 -160 C100 -180 84 -186 66 -186 Z", INK)
    b += circ(186, -40, 3, INK) + path("M70 -186 C90 -150 90 -128 80 -118", "none", "#3a2418", 7)
    b += path("M196 -6 C220 40 236 62 262 62", "none", "#3a2418", 4)
    return g(b, x, y, s, flip)


def b13h_kerchief(x, y, s=1.0):
    b = ell(0, 6, 26, 6, "#000", op(.25))
    b += path("M-24 -6 L10 -14 L26 12 L-8 20 Z", "#f4f0e8") + path("M-8 2 L16 -6 L14 8 Z", "#c02a2a") + circ(-14, 2, 3, "#c02a2a")
    return g(b, x, y, s)


def b13h_barrel(x, y, s=1.0):
    b = ell(0, 4, 40, 8, "#000", op(.3))
    b += rect(-34, -90, 68, 90, "#7a5a34", 6) + ell(0, -90, 34, 8, "#5a4026")
    b += line(-34, -76, 34, -76, "#3a2a18", 4) + line(-34, -46, 34, -46, "#3a2a18", 4) + line(-34, -16, 34, -16, "#3a2a18", 4)
    return g(b, x, y, s)


def b13h_tub(x, y, s=1.0):
    b = ell(0, 4, 58, 9, "#000", op(.3))
    b += rect(-52, -70, 104, 70, "#8a6a40", 6) + ell(0, -70, 52, 10, "#c8b090") + ell(0, -70, 44, 7, "#5a7a8a")
    b += line(-52, -54, 52, -54, "#3a2a18", 4) + line(-52, -20, 52, -20, "#3a2a18", 4)
    return g(b, x, y, s)


def b13h_cloud(x, y, s=1.0):
    return ell(x, y, 70 * s, 20 * s, "#ffffff", op(.95)) + ell(x - 30 * s, y - 12 * s, 40 * s, 18 * s, "#ffffff") + ell(x + 30 * s, y - 10 * s, 46 * s, 20 * s, "#ffffff")


def b13h_wheelbarrow(x, y, s=1.0):
    b = ell(-30, 6, 110, 12, "#000", op(.25))
    b += path("M-70 -70 L36 -70 L14 -14 L-46 -14 Z", "#7a8290") + path("M-70 -70 L36 -70", "none", "#4a5060", 5)
    b += line(-70, -64, -132, -36, "#6a4a2a", 8) + line(-62, -40, -40, -14, "#6a4a2a", 6)
    b += circ(40, -20, 22, "#3a3430") + circ(40, -20, 8, "#8a8a8a")
    b += line(-40, -14, -60, 0, "#4a3a2a", 5)
    return g(b, x, y, s)


# ---------------------------------------------------------------- 1. the hospital ward at midnight
def ward_night():
    b = vgrad(0, 0, W, H, "#070a1a", "#12172e", "#1e2440")
    # vaulted ceiling
    b += path("M0 0 L1600 0 L1040 250 L560 250 Z", "#20243a")
    b += path("M560 250 Q800 40 1040 250", "none", "#343a58", 10) + path("M300 0 Q800 170 1300 0", "none", "#2c3250", 8)
    # far (end) wall, lit by the lamp
    b += rect(560, 250, 480, 300, "#7c7a90")
    b += "".join(rect(x, 250, 6, 300, "#00000018") for x in range(600, 1040, 60))
    # the floor, with boards running to the end wall
    b += path("M0 900 L560 550 L1040 550 L1600 900 Z", "#3a2a1e")
    b += b13h_planks(range(-1400, 3000, 150), 800, 420, 550, 900, "#000", .3, 3)
    # the side walls, which cover the ends of the boards
    b += path("M0 0 L560 250 L560 550 L0 900 Z", "#6c6a7e")
    b += path("M1600 0 L1040 250 L1040 550 L1600 900 Z", "#5a5870")
    b += path("M0 900 L560 550", "none", "#00000040", 10) + path("M1600 900 L1040 550", "none", "#00000040", 10)
    # the night-lamp on its hook at the end wall
    b += glow(800, 330, 300, "#ffb050", .42) + ell(800, 560, 240, 40, "#ffb050", op(.14))
    b += line(800, 250, 800, 292, "#2a2018", 3)
    b += rect(786, 290, 28, 12, "#2a1e16", 3) + path("M790 302 L810 302 L816 338 L784 338 Z", "#ffe0a0", None, 0, op(.85))
    b += circ(800, 322, 8, "#fff0c0") + path("M784 338 L816 338", "none", "#6a5a48", 3)
    # the heavy closed door in the foreground left
    b += path("M70 60 L300 150 L300 700 L70 850 Z", "#3a2618")
    for u in (0.2, 0.4, 0.6, 0.8):
        xu = 70 + 230 * u
        b += line(xu, 60 + 90 * u + 4, xu, 850 - 150 * u - 4, "#1e120a", 4)
    b += path("M70 60 L300 150 L300 700 L70 850 Z", "none", "#1c120c", 12)
    b += path("M150 470 L268 506", "none", "#6a6a72", 12) + circ(240, 496, 9, "#8a8a92")
    # the small barred window high on the right wall, pale blue night outside
    b += path("M1240 190 L1370 132 L1370 250 L1240 310 Z", "#7e98c4")
    b += path("M1250 196 L1360 142 L1360 176 L1250 230 Z", "#a8c4e4", None, 0, op(.5))
    for u in (0.33, 0.66):
        b += line(1240 + 130 * u, 190 - 58 * u, 1240 + 130 * u, 310 - 60 * u, "#2a2030", 6)
    b += line(1240, 250, 1370, 191, "#2a2030", 6)
    b += path("M1240 190 L1370 132 L1370 250 L1240 310 Z", "none", "#2a2030", 14)
    b += path("M1228 318 L1384 256 L1386 264 L1230 326 Z", "#4a3a30")
    for sx, sy in ((1262, 150), (1318, 166), (1300, 120)):
        b += circ(sx, sy, 1.6, "#fff8e0", op(.8))
    # the beds: far ones first, then the near ones; two rows, heads to the wall
    b += b13h_bed(1090, 600, .5, -1) + b13h_bed(500, 600, .5, 1)
    b += b13h_bed(1190, 700, .72, -1) + b13h_bed(420, 700, .72, 1)
    b += b13h_bucket(650, 720, .9)
    b += b13h_bed(1290, 840, 1.0, -1) + b13h_bed(330, 840, 1.0, 1)
    b += b13h_stool(520, 790, .95)
    # dust in the lamplight
    for dx, dy, dr in ((760, 420, 2), (840, 380, 1.6), (700, 470, 1.4), (880, 450, 1.8), (800, 500, 1.2)):
        b += circ(dx, dy, dr, "#ffe2a0", op(.6))
    return b


# ---------------------------------------------------------------- 2. the tarred gate at dawn
def tarred_gate():
    b = vgrad(0, 0, W, 560, "#5e5c78", "#b49aaa", "#f0cfc2")
    for i, (y, x0, x1) in enumerate(((118, 300, 760), (176, 900, 1420), (232, 120, 520), (96, 1000, 1300), (290, 1080, 1540))):
        b += line(x0, y, x1, y - 4, "#f4c8c4", 7 + i % 3, op(.45))
    b += glow(800, 480, 600, "#ffe2d2", .5)
    # far tree line behind the village
    r = R(4)
    d = "M0 470"
    for x in range(0, 1640, 40):
        d += f" L{x} {450 - r.uniform(0, 36):.0f}"
    b += path(d + " L1600 600 L0 600 Z", "#4a5448")
    # the trodden ground
    b += vgrad(0, 560, W, 340, "#6a5a4a", "#2e2420")
    b += ell(800, 700, 420, 60, "#5e4e3e", op(.6))
    # the house behind the fence, its roof steep and shingled
    b += rect(1100, 250, 380, 150, "#5a4636")
    for y in range(270, 400, 22):
        b += line(1100, y, 1480, y, "#3a2c22", 6)
    b += path("M1080 300 L1290 100 L1500 300 Z", "#3e3832")
    for y in range(140, 300, 26):
        hw = (y - 100) * 1.05
        b += line(1290 - hw, y, 1290 + hw, y, "#2a2624", 3)
    b += rect(1140, 270, 44, 60, "#3e5a5a") + rect(1400, 270, 44, 60, "#3e5a5a")
    b += line(1162, 270, 1162, 330, "#2a3c3c", 3) + line(1422, 270, 1422, 330, "#2a3c3c", 3)
    # the well with its plank roof and sweep, above the fence on the left
    b += rect(204, 110, 14, 220, "#4a3a2a") + path("M160 116 L210 80 L262 116 Z", "#4e4030")
    for px in range(166, 258, 12):
        b += line(px, 96, px + 6, 114, "#2a2018", 2)
    b += line(211, 150, 330, 190, "#4a3a2a", 10) + line(330, 190, 330, 238, "#3a2c20", 3) + rect(318, 236, 24, 20, "#6a5a48", 3)
    # a birch at the right edge
    b += path("M1512 650 L1522 170 L1536 170 L1530 650 Z", "#e8e4da")
    for by in (300, 380, 470, 560):
        b += line(1518, by, 1528, by + 12, "#2a2624", 4)
    for lx, ly in ((1500, 180), (1540, 200), (1522, 236), (1560, 260), (1490, 262)):
        b += ell(lx, ly, 14, 8, "#8a9a6a", op(.8))
    # the board fence, with the gate in the middle
    boards = ("#7e6e5a", "#8a7a64", "#6e604e", "#938268")
    rs = R(8)
    rails = rect(0, 400, W, 12, "#3a2c20") + rect(0, 560, W, 12, "#3a2c20")
    b += rails
    for x in range(0, W, 38):
        if 540 <= x <= 1060:
            continue
        b += rect(x, 330, 34, 312, rs.choice(boards)) + line(x + 34, 330, x + 34, 642, "#00000040", 2)
    # the gate
    b += rect(540, 210, 20, 440, "#4a3828") + rect(1040, 210, 20, 440, "#4a3828")
    b += rect(560, 280, 240, 370, "#6a5440") + line(680, 280, 680, 650, "#4a3828", 3) + line(800, 280, 800, 650, "#4a3828", 3)
    b += line(920, 280, 920, 650, "#4a3828", 3) + rect(560, 380, 240, 10, "#3a2c20") + rect(560, 520, 240, 10, "#3a2c20")
    b += path("M540 290 L800 190 L1060 290 L1060 304 L800 214 L540 304 Z", "#5a4838")
    b += circ(548, 200, 8, "#3a2c20") + circ(1052, 200, 8, "#3a2c20")
    # tar: broad streaks and handprints on the boards and gate
    tar = "#120e12"
    b += b13h_stroke_band(600, 300, 150, 40, tar) + b13h_stroke_band(700, 300, 80, 56, tar) + b13h_stroke_band(860, 310, 190, 30, tar)
    b += b13h_stroke_band(960, 320, 110, 44, tar) + ell(700, 430, 70, 100, tar, op(.92)) + ell(820, 500, 60, 40, tar, op(.9))
    b += b13h_hand(830, 380, 1.1, tar) + b13h_hand(650, 540, .9, tar)
    b += b13h_stroke_band(120, 360, 170, 60, tar) + b13h_stroke_band(340, 330, 110, 40, tar) + b13h_stroke_band(250, 450, 80, 30, tar)
    b += b13h_stroke_band(0, 470, 140, 80, tar) + b13h_stroke_band(470, 420, 120, 60, tar) + b13h_hand(260, 480, 1.0, tar)
    b += b13h_hand(420, 520, .9, tar) + b13h_stroke_band(1080, 340, 150, 50, tar) + b13h_stroke_band(1400, 330, 180, 46, tar)
    b += b13h_stroke_band(1180, 430, 110, 36, tar) + b13h_hand(1380, 500, 1.0, tar) + b13h_hand(1110, 430, .8, tar)
    b += b13h_stroke_band(1500, 420, 120, 36, tar)
    # a crow on the fence
    b += b13h_crow(430, 318, 1.0, 1)
    # the overturned bucket with its tar brush on the trodden dirt
    b += ell(610, 712, 70, 14, tar) + ell(640, 706, 36, 8, tar)
    b += '<g transform="translate(660 692) rotate(-78)">' + b13h_bucket(0, 0, .95) + '</g>'
    b += line(690, 676, 736, 630, "#5a4030", 8) + circ(738, 624, 10, tar)
    # boot tracks in the mud, and a puddle
    b += ell(300, 780, 130, 22, "#8a9ab8", op(.35)) + ell(300, 774, 50, 8, "#c8d4e4", op(.25))
    for i in range(7):
        tx = 560 + i * 44
        ty = 760 + (i % 2) * 18
        b += ell(tx, ty, 12, 20, "#2a2016", op(.6) + ' transform="rotate(%d %d %d)"' % (-8 + i * 3, tx, ty))
    return b


# ---------------------------------------------------------------- 3. the cart road in the pines
def forest_cart():
    b = vgrad(0, 0, W, 480, "#3e5a3e", "#7a8a4e", "#e0b860")
    b += rect(0, 380, W, 100, "#f0c878", 0, op(.2))
    # the forest floor under the trees, from the haze down to the foreground
    b += vgrad(0, 470, W, 430, "#b8a070", "#8a7a4a", "#3e4a2a")
    # a far pine line first, fading into the haze
    r = R(11)
    trees = []
    for _ in range(46):
        d = r.random() ** 1.5
        base = 470 + 430 * d
        xb = 800 + r.uniform(-1, 1) * (700 + 900 * d)
        h = 220 + 720 * d
        trees.append((d, xb, base, h))
    trees.sort()
    for d, xb, base, h in trees:
        if d < .45:
            col = "#8a6a4a"
        else:
            col = "#9a4a2a"
        b += b13h_pine(xb, base, h, 6 + 40 * d, col)
    # the light of the low sun between the trunks
    b += glow(800, 470, 420, "#ffd27a", .5)
    # the track: from the foreground curving away into the trees
    b += path("M420 900 C560 760 700 640 760 520 L840 520 C900 640 1080 780 1280 900 Z", "#c9b07a")
    b += path("M420 900 C560 760 700 640 760 520", "none", "#8a6a3a", 4, op(.6))
    b += path("M1280 900 C1080 780 900 640 840 520", "none", "#8a6a3a", 4, op(.6))
    b += path("M500 900 C620 780 720 680 770 540", "none", "#7a5a30", 6, op(.5)) + path("M1180 900 C1040 790 920 680 830 540", "none", "#7a5a30", 6, op(.5))
    # the undergrowth and the sand under the trees
    b += tufts(5, 700, 900, 60, "#4a5a30")
    for _ in range(22):
        x, y = r.uniform(0, W), r.uniform(560, 880)
        b += ell(x, y, r.uniform(20, 40), r.uniform(10, 16), "#3a4a28", op(.6))
    # the abandoned cart and the bay horse, which is still in its harness
    b += b13h_cart(1100, 690, .85)
    b += b13h_horse_low(820, 720, .95, -1)
    # the shafts of the cart reach to the horse
    # the light shafts slanting between the trunks
    for x0, x1, o in ((500, 620, .16), (980, 1060, .14), (1300, 1380, .12)):
        b += path(f"M{x0} 0 L{x0 + 40} 0 L{x1 + 260} 900 L{x1 + 140} 900 Z", "#ffe08a", None, 0, op(o))
    # the dropped kerchief on the sand in the foreground
    b += b13h_kerchief(560, 860, 1.2)
    # a few needles on the sand
    for _ in range(70):
        x, y = r.uniform(0, W), r.uniform(720, 900)
        b += line(x, y, x + 10, y - 6, "#8a6a30", 2, op(.4))
    # a dark cold edge on the far side
    b += rect(0, 0, 160, 900, "#0a140e", 0, op(.25)) + rect(1440, 0, 160, 900, "#0a140e", 0, op(.25))
    return b


# ---------------------------------------------------------------- 4. the disused bath-house at night
def bathhouse_night():
    b = vgrad(0, 0, W, 600, "#060c20", "#14224a", "#2a3e66")
    # cold half moon low, behind drifting cloud
    b += glow(1240, 300, 320, "#cfe0ff", .45) + circ(1240, 300, 56, "#e6eeff")
    r = R(21)
    for _ in range(40):
        b += circ(r.uniform(0, W), r.uniform(0, 260), r.uniform(.8, 1.8), "#fff8e0", op(f"{r.uniform(.3, .8):.2f}"))
    for x, y, rx, ry, o in ((1180, 282, 150, 26, .7), (1330, 330, 190, 30, .55), (980, 220, 220, 22, .35), (1400, 200, 180, 18, .35)):
        b += ell(x, y, rx, ry, "#24345a", op(o))
    # the far treeline and the farmhouse with its warm window
    b += rect(1000, 480, 240, 90, "#1e2630") + path("M980 486 L1120 420 L1260 486 Z", "#141a22")
    b += rect(1080, 500, 28, 22, "#ffcc66") + glow(1094, 511, 60, "#ffcc66", .6)
    b += rect(1180, 510, 22, 18, "#e8b458", 0, op(.7))
    d = "M0 560"
    for x in range(0, 1640, 36):
        d += f" L{x} {540 - r.uniform(0, 30):.0f}"
    b += path(d + " L1600 600 L0 600 Z", "#0c1a22")
    # the kitchen garden fence, picket by picket
    b += rect(0, 590, W, 10, "#141e20")
    for x in range(0, W, 26):
        b += path(f"M{x} 600 L{x} 548 L{x + 10} 540 L{x + 20} 548 L{x + 20} 600 Z", "#1a2624")
    # the ground in the dark
    b += vgrad(0, 600, W, 300, "#16221e", "#0a100e")
    b += ell(1100, 740, 260, 40, "#90b0d0", op(.08))
    # two far lantern lights moving in the farmyard
    for lx, ly in ((720, 600), (880, 590)):
        b += circ(lx, ly, 5, "#ffd060") + glow(lx, ly, 46, "#ffc060", .6)
    # the bath-house: low, blackened logs, sagging moss-grown roof
    b += rect(520, 560, 420, 180, "#2a2626")
    for y in range(574, 740, 22):
        b += line(520, y, 940, y, "#3a3434", 5)
    for y in (570, 622, 700):
        b += rect(506, y, 14, 12, "#1e1a1a") + rect(930, y, 14, 12, "#1e1a1a")
    b += path("M480 590 Q730 420 980 590 L992 612 Q730 480 468 612 Z", "#2e3a3a")
    b += path("M480 590 Q730 420 980 590", "none", "#7aa0c0", 4, op(.5))
    for mx, my, mr in ((600, 548, 26), (760, 500, 22), (880, 540, 30), (680, 520, 14)):
        b += ell(mx, my, mr, mr * .3, "#3e5a40", op(.8))
    b += line(640, 520, 660, 500, "#7aa0c0", 2, op(.6))
    # the door standing half open on black darkness
    b += rect(706, 634, 64, 110, "#030306")
    b += rect(706, 700, 58, 8, "#3a3030", 0, op(.8)) + rect(708, 690, 4, 16, "#2a2222")
    b += path("M700 640 L650 652 L652 744 L700 740 Z", "#3a3536")
    b += path("M700 640 L650 652", "none", "#6a6064", 4)
    # the spruce on the right, layered like a stack of boughs
    for k in range(5):
        y = 640 - k * 80
        w = 120 - k * 18
        b += path(f"M{1500 - w} {y} L1500 {y - 120} L{1500 + w} {y} Z", "#0a1614")
    b += rect(1492, 620, 16, 110, "#0a1210")
    # burdock and nettles in the foreground, dark against the moon
    for x, y, rot in ((60, 900, -30), (190, 900, 20), (330, 910, -10), (1400, 900, 25), (1530, 900, -30)):
        b += b13h_burdock(x, y, 1.6, rot)
    for x in range(30, 1600, 70):
        b += line(x, 900, x + r.uniform(-12, 12), 790 + r.uniform(-20, 20), "#2a4a34", 3, op(.7))
        b += ell(x + r.uniform(-8, 8), 800 + r.uniform(-14, 14), 10, 4, "#1e3a2a", op(.8))
    return b


# ---------------------------------------------------------------- 5. the prison yard in early spring
def spring_yard():
    b = vgrad(0, 0, W, 540, "#7fb4e0", "#b8daf0", "#e6f4fa")
    b += glow(1300, 150, 330, "#fff6d8", .6) + circ(1300, 150, 36, "#fffbe8")
    b += b13h_cloud(420, 120, 1.0) + b13h_cloud(980, 80, .7) + b13h_cloud(1460, 240, .9)
    b += path("M1000 120 q8 -10 16 0 q8 -10 16 0", "none", "#4a4a4a", 2)
    # the steppe beyond the palisade, and the green rampart
    b += hill(330, "#8fa8c4", 2, 18)
    b += hill(372, "#8cb468", 5, 12)
    # the back palisade with the sentry box
    b += palisade(0, 1600, 520, 250, "#4a3a2c", 2)
    b += rect(1080, 380, 70, 140, "#4a3a2c") + path("M1070 382 L1115 350 L1160 382 Z", "#5a4a38") + rect(1100, 410, 30, 12, "#1a1410")
    # the ground: snow melting into grey-brown slush
    b += vgrad(0, 520, W, 380, "#a89a80", "#6a5a48")
    r = R(31)
    for _ in range(14):
        x, y = r.uniform(0, W), r.uniform(560, 860)
        b += ell(x, y, r.uniform(50, 110), r.uniform(12, 22), "#eef2f4") + ell(x + 8, y + 8, r.uniform(40, 80), r.uniform(5, 9), "#9a9488", op(.6))
    for _ in range(6):
        x, y = r.uniform(0, W), r.uniform(560, 860)
        b += ell(x, y, r.uniform(20, 40), r.uniform(6, 10), "#2e2620", op(.6))
    for px, py, pr in ((560, 700, 66), (1000, 780, 80), (240, 860, 60), (1460, 830, 90), (760, 660, 40)):
        b += ell(px, py, pr, pr * .18, "#9cc4e4") + ell(px - 10, py - 4, pr * .5, pr * .12, "#e8f4ff", op(.7))
    # the barracks on the left, low and whitewashed, with barred windows
    b += rect(0, 410, 640, 210, "#e8e0cc") + path("M-20 412 L320 300 L660 412 Z", "#6a4a3a")
    b += line(-20, 412, 660, 412, "#3a2a20", 8)
    for x in range(0, 660, 40):
        b += line(x, 330 + abs(x - 320) * .3, x, 410, "#5a3a2a", 2, op(.35))
    for x in (60, 240, 420):
        b += window_barred(x, 470, 110, 80)
    b += rect(0, 410, 640, 8, "#00000030")
    for x in range(10, 640, 26):
        hh = 14 + (x * 7 % 30)
        b += path(f"M{x} 412 L{x + 7} 412 L{x + 3} {412 + hh} Z", "#e8f6ff", None, 0, op(.85))
        b += circ(x + 3, 412 + hh + 6, 2.5, "#d8f0ff", op(.8))
    for x in range(0, 640, 12):
        b += line(x, 622, x - 4, 602 - (x * 3 % 14), "#7ab050", 3)
    # the rain barrel, the wheelbarrow and the water-tub in the yard
    b += b13h_barrel(460, 760, 1.0)
    b += b13h_wheelbarrow(1240, 760, 1.0)
    b += b13h_tub(1420, 700, 1.0)
    # sparrows on the ground
    for bx, by in ((760, 820), (830, 850), (1000, 880)):
        b += b13h_bird(bx, by, 1.0)
    return b


# ---------------------------------------------------------------- 6. the barrack on a short summer night
def night_barrack():
    b = vgrad(0, 0, W, H, "#2a1e16", "#4a3a2a", "#2e2218")
    # ceiling with rafters receding
    b += path("M0 0 L1600 0 L1000 250 L600 250 Z", "#3a2c20")
    for x in range(-200, 1800, 120):
        b += line(x, 0, 800 + (x - 800) * .375, 250, "#2a1e14", 10)
    # the end wall with the open window
    b += rect(600, 250, 400, 330, "#8a7a62")
    b += "".join(rect(x, 250, 8, 330, "#00000018") for x in range(640, 1000, 60))
    b += b13h_window_open(720, 300, 160, 130)
    # the floor
    b += path("M0 900 L600 580 L1000 580 L1600 900 Z", "#3a2a1e")
    b += b13h_planks(range(-1400, 3000, 140), 800, 420, 580, 900, "#000", .35, 3)
    # the side walls
    b += path("M0 0 L600 250 L600 580 L0 900 Z", "#6e5e48")
    b += path("M1600 0 L1000 250 L1000 580 L1600 900 Z", "#5e4e3a")
    # the heat haze and the candle's glow
    b += rect(0, 430, W, 120, "#d8c8a8", 0, op(.08))
    b += glow(800, 500, 300, "#ffcc66", .45)
    # the bench by the end wall with its tallow stub in a tin dish
    b += rect(700, 520, 200, 12, "#6a4a2a", 3) + rect(712, 532, 12, 50, "#4a3220") + rect(876, 532, 12, 50, "#4a3220")
    b += ell(790, 520, 22, 6, "#8a8a92") + tallow(790, 520, 1.0)
    # the bunks on both sides, receding
    b += b13h_bunk(500, 690, .68, 1) + b13h_bunk(1100, 690, .68, -1)
    b += b13h_bunk(330, 770, .92, 1) + b13h_bunk(1270, 770, .92, -1)
    b += b13h_bucket(610, 780, 1.0)
    b += b13h_bunk(110, 880, 1.25, 1) + b13h_bunk(1490, 880, 1.25, -1)
    # the dangling wooden ladle on its hook
    b += line(1180, 360, 1180, 440, "#4a3424", 4) + circ(1180, 352, 4, "#4a3424")
    b += ell(1180, 452, 14, 10, "#8a6a40") + line(1180, 440, 1180, 470, "#6a4a2a", 5)
    # the water-tub
    b += b13h_tub(1010, 630, .8)
    # dust hanging in the candlelight
    for dx, dy, dr in ((760, 470, 2), (830, 430, 1.6), (700, 500, 1.4), (880, 480, 1.8), (800, 560, 1.2), (770, 420, 1.3)):
        b += circ(dx, dy, dr, "#ffe2a0", op(.6))
    return b


# ---------------------------------------------------------------- 7. the yard after the punishment
def yard_aftermath():
    b = vgrad(0, 0, W, 520, "#a8aeb6", "#d4d4d2", "#e8e4dc")
    b += glow(800, 380, 360, "#fff4e0", .6) + circ(800, 380, 40, "#fbf6ea", op(.9))
    b += rect(0, 360, W, 60, "#f0ece4", 0, op(.35))
    # the far palisade and the closed gate with its sentry box
    b += palisade(0, 1600, 440, 220, "#5a4a3a", 4)
    b += gate(800, 440, .8)
    b += line(880, 440, 836, 210, "#2a1a10", 7) + line(836, 210, 830, 186, "#7a7a82", 4)
    # the ground, trodden sand
    b += vgrad(0, 440, W, 460, "#cfc2a8", "#9a8c76")
    r = R(9)
    for _ in range(18):
        b += ell(r.uniform(0, W), r.uniform(460, 880), r.uniform(60, 140), r.uniform(10, 20), "#a89a80", op(.5))
    b += tufts(7, 800, 900, 40, "#8a7e68", W)
    # a few grey-brown jackets on the line, and its posts
    b += rect(1140, 430, 8, 50, "#4a3a2a") + rect(1480, 430, 8, 50, "#4a3a2a") + line(1144, 436, 1484, 436, "#3a2a1e", 4)
    for x in (1190, 1260, 1330, 1400):
        # a jacket hung by its shoulders: body, two hanging sleeves, collar
        b += path(f"M{x + 4} 440 L{x + 36} 440 L{x + 42} 452 L{x + 40} 512 L{x - 2} 512 L{x - 4} 452 Z", "#77716a")
        b += path(f"M{x + 2} 446 L{x - 12} 452 L{x - 10} 500 L{x - 2} 500 L{x + 4} 456 Z", "#8a7a5a")
        b += path(f"M{x + 38} 446 L{x + 52} 452 L{x + 50} 500 L{x + 42} 500 L{x + 36} 456 Z", "#8a7a5a")
        b += path(f"M{x + 12} 440 L{x + 20} 456 L{x + 28} 440", "none", "#5a5650", 3) + line(x + 20, 456, x + 20, 512, "#5a5650", 2)
    # the bench in the middle, the crow on it
    b += rect(640, 706, 320, 16, "#8a6a40", 4) + rect(656, 722, 14, 120, "#5a4026") + rect(930, 722, 14, 120, "#5a4026")
    b += b13h_crow(760, 680, 1.0, 1)
    # the trestle and the bundle of birch rods leaning on it
    b += rect(980, 740, 120, 12, "#6a5030", 3) + line(990, 752, 980, 830, "#5a4026", 8) + line(1090, 752, 1100, 830, "#5a4026", 8)
    for k in range(12):
        bx = 1000 + k * 5
        tx = bx - 40 - (k % 3) * 6
        ty = 500 + (k * 37) % 60
        b += line(bx, 752, tx, ty, "#d8c08a" if k % 2 else "#c8b070", 5, op(.95))
    b += rect(1010, 600, 38, 10, "#4a3a2a", 2)
    # two crossed wooden stakes planted in the sand
    b += line(430, 880, 520, 660, "#5a4026", 14) + line(520, 880, 430, 660, "#4a3420", 14)
    # a coil of rope
    b += ell(1260, 830, 60, 22, "#b8a070") + ell(1260, 830, 44, 15, "#9a8258") + ell(1260, 830, 28, 9, "#b8a070") + ell(1260, 830, 12, 4, "#7a6040")
    # the long thin shadows, the sun being low
    b += path("M640 722 L656 722 L600 900 L580 900 Z", "#000", None, 0, op(.12))
    b += path("M930 722 L944 722 L1000 900 L980 900 Z", "#000", None, 0, op(.12))
    b += path("M440 880 L520 880 L560 900 L460 900 Z", "#000", None, 0, op(.12))
    # the far prison gate's shadow
    b += path("M760 440 L840 440 L900 900 L840 900 Z", "#000", None, 0, op(.06))
    return b

#!/usr/bin/env python3
"""Notes from the House of the Dead, block 11 (II.2): the illustrations WITHOUT people.
functions: village_healer_izba, guardhouse_cell, green_street, ward_evening. Each returns the svg body (the master wraps it with artlib.svg)."""
from dead_common import *
import artlib


# ---------------------------------------------------------------- helpers (b11_ prefix)
def b11_pj(rm, X, Y, Z):
    """room projection: X lateral (-1 left wall .. 1 right wall), Y height (0 floor .. 1 ceiling), Z depth (0 near .. 1 far wall).
    rm = (far half-width, far floor y, far ceiling y)."""
    fhw, ffl, fce = rm
    hw = 800 - (800 - fhw) * Z
    yf = 900 - (900 - ffl) * Z
    yc = fce * Z
    return 800 + X * hw, yf - Y * (yf - yc)


def b11_poly(pts, fill, e=""):
    return path("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z", fill, None, 0, e)


def b11_lin(x1, y1, x2, y2, cols):
    i = artlib._id()
    n = max(len(cols) - 1, 1)
    st = "".join(f'<stop offset="{k / n:.2f}" stop-color="{c}"/>' for k, c in enumerate(cols))
    return (f'<defs><linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}">{st}</linearGradient></defs>',
            f"url(#{i})")


def b11_gpoly(pts, cols, x1, y1, x2, y2, e=""):
    d, u = b11_lin(x1, y1, x2, y2, cols)
    return d + b11_poly(pts, u, e)


def b11_ln(p, q, s, w, e=""):
    return line(p[0], p[1], q[0], q[1], s, w, e)


# ---------------------------------------------------------------- II.2 (ch. 1102): the peasant izba at evening
def b11_rifle(bx, by, tx, ty):
    dx, dy = tx - bx, ty - by
    b = b11_poly([(bx - 16, by), (bx + 16, by), (bx + 7, by - 46), (bx - 7, by - 46)], "#5a3a22")
    b += line(bx, by, tx, ty, "#2a2a30", 12)
    b += line(bx + dx * .5, by + dy * .5, tx + dx * .16, ty + dy * .16, "#c8ccd4", 5)
    b += line(bx + dx * .5, by + dy * .5, bx + dx * .5 + 3, by + dy * .5 - 2, "#8a8e98", 2)
    return b


def village_healer_izba():
    # log walls, dark ceiling beam
    b = b11_gpoly([(0, 0), (W, 0), (W, 640), (0, 640)], ["#4e3422", "#2a1a10"], 0, 0, 0, 640)
    for k, y in enumerate(range(44, 640, 46)):
        b += rect(0, y, W, 38, "#5e4028" if k % 2 else "#4a3020", 16) + rect(0, y + 4, W, 4, "#8a6a44", 0, op(.4)) + rect(0, y + 34, W, 4, "#1e120a", 0, op(.5))
    b += rect(0, 0, 36, 640, "#3a2616", 10) + rect(W - 36, 0, 36, 640, "#3a2616", 10)
    b += b11_gpoly([(0, 0), (W, 0), (W, 96), (0, 96)], ["#120c08", "#2e1e12"], 0, 0, 0, 96)
    b += rect(0, 66, W, 26, "#3a2616", 6) + rect(0, 66, W, 4, "#5a4026", 0, op(.6))
    # plank floor, plinth
    b += b11_gpoly([(0, 640), (W, 640), (W, H), (0, H)], ["#8a6442", "#3e2a18"], 0, 640, 0, H)
    b += rect(0, 628, W, 14, "#24160c")
    for x in range(-600, 2200, 180):
        b += line(800 + (x - 800) * .35, 642, x, H, "#1e120a", 3, op(.4))
    for y in (700, 772, 850):
        b += line(0, y, W, y + 4, "#1e120a", 2, op(.3))
    # rag rug under the table
    b += ell(800, 800, 420, 66, "#7a2a2a") + ell(800, 800, 340, 48, "#4a6a6a", op(.55)) + ell(800, 800, 250, 32, "#c8a040", op(.45))
    for i in range(18):
        x = 480 + i * 36
        b += line(x, 782, x + 18, 818, "#e0b860" if i % 2 else "#3a5a5a", 6, op(.4))
    # red corner: towel-framed icon with a small red lamp
    b += glow(300, 178, 420, "#ffb050", .35)
    b += rect(36, 146, 308, 236, "#7a1e1e", 8) + rect(46, 156, 288, 216, "#5a1414", 6)
    b += rect(112, 186, 156, 176, "#3a2a20", 4) + rect(120, 194, 140, 160, "#2a1a14", 3)
    b += circ(190, 246, 50, "#c99630") + circ(190, 246, 40, "#f0d27a", op(.75))
    b += path("M160 350 Q190 270 220 350 Z", "#6a2a2a") + ell(190, 242, 20, 26, "#d8a878")
    b += circ(184, 238, 2.5, "#2a1a10") + circ(196, 238, 2.5, "#2a1a10") + path("M184 254 q6 4 12 0", "none", "#8a4a30", 2)
    b += rect(36, 382, 308, 20, "#e8dcc0", 0) + "".join(rect(x, 388, 12, 8, "#9a2a2a") for x in range(44, 340, 26))
    b += rect(292, 150, 16, 10, "#5a3a20", 3) + line(300, 96, 300, 150, "#2a1a10", 3)
    b += circ(300, 166, 10, "#ff3a2a") + glow(300, 166, 130, "#ff4a2a", .7)
    # shelf with jars, bottles and herb bundles
    b += rect(36, 470, 320, 12, "#5a3e22", 3) + rect(60, 482, 10, 30, "#4a3018") + rect(322, 482, 10, 30, "#4a3018")
    b += rect(60, 420, 44, 50, "#3a5a2a", 8) + rect(62, 412, 40, 10, "#8a6a40", 3)
    b += rect(120, 430, 34, 40, "#6a3a1a", 8) + path("M172 470 L172 440 Q190 420 208 440 L208 470 Z", "#a86a40")
    b += rect(286, 424, 22, 46, "#2a4a2a", 6) + rect(291, 414, 12, 12, "#2a4a2a", 3)
    for i, (x, y, c) in enumerate(((246, 446, "#7a8a4a"), (262, 440, "#9a8a4a"), (254, 452, "#6a7a3a"), (232, 452, "#8a9a5a"))):
        b += ell(x, y, 12, 22, c, op(.95)) + line(x, y + 20, x - 4, y + 36, "#8a6a4a", 3)
    # the worn bench and the birch-bark basket
    b += rect(60, 600, 260, 22, "#8a6a3c", 6) + rect(80, 622, 16, 60, "#5a3e22") + rect(290, 622, 16, 60, "#5a3e22")
    b += rect(70, 604, 240, 3, "#5a4026", 0, op(.6))
    b += path("M380 716 L460 716 L450 770 Q420 780 390 770 Z", "#d8b888") + ell(420, 716, 40, 8, "#b89a6a")
    for y in (728, 744, 760):
        b += line(384 + (y - 716) * .05, y, 456 - (y - 716) * .05, y, "#8a6a40", 3, op(.7))
    # window with hoarfrost, blue dusk and snow
    b += b11_poly([(1080, 290), (1210, 290), (1300, 640), (1000, 640)], "#8aa8e0", op(.2))
    b += rect(1060, 118, 170, 172, "#2e1c10", 4) + rect(1076, 134, 138, 140, "#2a3a68")
    b += b11_gpoly([(1076, 134), (1214, 134), (1214, 274), (1076, 274)], ["#2a3a68", "#7a92c0"], 1076, 134, 1076, 274)
    b += rect(1076, 252, 138, 22, "#e8eef8") + path("M1076 262 Q1110 252 1145 262 T1214 262 L1214 274 L1076 274 Z", "#f4f8ff")
    b += line(1145, 134, 1145, 274, "#2e1c10", 6) + line(1076, 200, 1214, 200, "#2e1c10", 6)
    for (x, y, dx, dy) in ((1076, 134, 1, 1), (1214, 134, -1, 1), (1076, 200, 1, 1), (1214, 200, -1, 1)):
        for k in range(4):
            b += line(x, y, x + dx * (22 + k * 8), y + dy * (6 + k * 6), "#ffffff", 2, op(.55))
    # the tall brick stove with sleeping-bench and sheepskins
    b += glow(1395, 600, 420, "#ff8a30", .28)
    b += rect(1190, 330, 410, 310, "#d8cdb4", 10)
    for k, y in enumerate(range(352, 640, 28)):
        b += line(1190, y, 1600, y, "#b8ad94", 2, op(.7))
        for x in range(1190 + (k % 2) * 30, 1600, 60):
            b += line(x, y, x, y + 28, "#b8ad94", 2, op(.6))
    b += rect(1176, 296, 438, 44, "#c8b898", 8)
    b += path("M1196 340 Q1180 380 1200 420", "none", "#e8dcc0", 14)
    b += ell(1260, 288, 88, 26, "#e8dcc0") + ell(1380, 284, 80, 24, "#d8c8a0") + ell(1310, 276, 60, 18, "#8a6a40")
    b += "".join(circ(1230 + i * 24, 288 + (i % 3) * 4, 3, "#ffffff", op(.6)) for i in range(12))
    b += rect(1290, 520, 150, 110, "#2a1a10", 8) + ell(1365, 580, 60, 46, "#ff9a3a") + ell(1365, 590, 38, 30, "#ffd060")
    b += glow(1365, 580, 130, "#ff9a3a", .6)
    # the big table with the brew, bread, bottles and herbs
    b += rect(480, 556, 460, 20, "#9a7448", 4) + rect(500, 576, 18, 130, "#5a3e22") + rect(882, 576, 18, 130, "#5a3e22") + rect(510, 650, 380, 8, "#4a3018")
    b += glow(800, 560, 340, "#ffd08a", .16)
    b += rect(560, 548, 190, 10, "#e8dcc0", 3) + ell(655, 534, 84, 24, "#8a5a2a") + ell(655, 526, 70, 13, "#b07a40", op(.6))
    b += path("M610 528 q20 -8 36 0 M660 524 q20 -8 36 2", "none", "#4a2a10", 3)
    b += path("M740 530 Q748 578 800 580 Q852 578 860 530 Z", "#a8603a") + ell(800, 530, 60, 14, "#c87a2a") + ell(800, 532, 46, 8, "#e0a050", op(.6))
    b += path("M780 506 q-12 -20 0 -36 q12 -16 0 -30", "none", "#f6ecdc", 4, op(.6)) + path("M820 504 q-12 -20 0 -36", "none", "#f6ecdc", 4, op(.5))
    b += line(822, 534, 900, 488, "#c89a60", 8) + ell(908, 480, 14, 10, "#b88a50")
    b += rect(496, 490, 28, 66, "#2a4a2a", 8) + rect(506, 470, 8, 22, "#2a4a2a", 3)
    b += rect(530, 500, 24, 56, "#5a3418", 8) + rect(892, 496, 26, 60, "#3a5a3a", 8) + rect(898, 486, 14, 12, "#3a5a3a", 3)
    b += ell(920, 540, 18, 12, "#c8a060") + ell(868, 548, 20, 10, "#6a8a4a") + ell(852, 550, 14, 8, "#8a9a5a")
    # herb bunches and roots hanging from the beam
    b += rect(560, 116, 440, 18, "#2e1c10", 4)
    for x, L in ((600, 80), (690, 110), (780, 70), (870, 100), (960, 90)):
        yb = 134 + L
        b += line(x, 134, x, yb - 20, "#5a4a2a", 2)
        for dx, dy, c in ((-8, -14, "#7a8a4a"), (0, -20, "#9a7a3a"), (8, -14, "#6a4a2a"), (-4, -4, "#8a9a5a"), (5, -6, "#7a8a4a")):
            b += ell(x + dx, yb + dy, 8, 16, c)
        b += path(f"M{x} {yb + 6} q-6 18 2 34", "none", "#8a6a4a", 3) + path(f"M{x} {yb + 6} q8 16 -2 30", "none", "#8a6a4a", 3)
    # right-wall tallow-lit shadow and the stove light on the floor
    b += glow(1395, 640, 260, "#ffb060", .12)
    b += rect(0, 0, W, H, "#0a0604", 0, op(.18))
    return b


# ---------------------------------------------------------------- II.2 (ch. 1106): the damp guardhouse cell, empty
def b11_bunk(rm, side, z0, z1, Yh=.16):
    """a plank sleeping-shelf against a side wall (side -1 left, +1 right), with straw and a rolled coat at the near end"""
    P = lambda X, Y, Z: b11_pj(rm, X, Y, Z)
    xo, xi = side * .98, side * .5
    b = b11_poly([P(xo, 0, z0 + .01), P(xi, 0, z0 + .01), P(xi, 0, z1), P(xo, 0, z1)], "#00000040")
    for xx in (xo, xi):
        for zz in (z0, z1):
            b += b11_ln(P(xx, 0, zz), P(xx, Yh, zz), "#4a3018", 6)
    b += b11_poly([P(xo, 0, z0), P(xi, 0, z0), P(xi, Yh, z0), P(xo, Yh, z0)], "#7a5a34")
    b += b11_poly([P(xi, 0, z0), P(xi, 0, z1), P(xi, Yh, z1), P(xi, Yh, z0)], "#8a6a40")
    b += b11_poly([P(xo, Yh, z0), P(xi, Yh, z0), P(xi, Yh, z1), P(xo, Yh, z1)], "#b08a58")
    for t in (.25, .5, .75):
        zz = z0 + (z1 - z0) * t
        b += b11_ln(P(xo, Yh, zz), P(xi, Yh, zz), "#7a5a34", 2, op(.6))
    cx, cy = P((xo + xi) / 2, Yh + .02, (z0 + z1) / 2)
    ex, _ = P(xi, Yh, z0)
    ox, _ = P(xo, Yh, z0)
    rx = abs(ex - ox) / 2 * .85
    b += ell(cx, cy, rx, 16, "#b89a58") + ell(cx + 6, cy - 5, rx * .7, 10, "#d8c088") + ell(cx - rx * .3, cy + 3, rx * .3, 6, "#7a6a40", op(.6))
    # rolled coat at the near end, tin mug on the shelf
    kx, ky = P((xo + xi) / 2, Yh + .04, z0 + .04)
    b += ell(kx, ky, 40, 12, "#6e6e72") + ell(kx - 34, ky, 10, 12, "#5a5a60") + line(kx - 30, ky - 6, kx + 26, ky - 6, "#8a8a90", 2, op(.6))
    mx, my = P(xo + (xi - xo) * .72, Yh + .03, z0 + .12)
    b += circ(mx, my, 7, "#b8c0c8") + ell(mx, my - 6, 7, 3, "#5a5a60")
    return b


def guardhouse_cell():
    rm = (420, 640, 170)
    P = lambda X, Y, Z: b11_pj(rm, X, Y, Z)
    # stone vault, stained whitewash walls, floor
    b = b11_poly([P(-1, 1, 0), P(1, 1, 0), P(1, 1, 1), P(-1, 1, 1)], "#4a4a4c")
    b += b11_gpoly([P(-1, 1, 0), P(-1, 1, 1), P(-1, 0, 1), P(-1, 0, 0)], ["#9a9c98", "#6e706c"], 0, 0, 380, 0)
    b += b11_gpoly([P(1, 1, 0), P(1, 1, 1), P(1, 0, 1), P(1, 0, 0)], ["#8e9090", "#5c5e5c"], 1600, 0, 1220, 0)
    b += b11_gpoly([P(-1, 1, 1), P(1, 1, 1), P(1, 0, 1), P(-1, 0, 1)], ["#8a8c88", "#6a6c68"], 380, 170, 380, 640)
    b += b11_gpoly([P(-1, 0, 0), P(1, 0, 0), P(1, 0, 1), P(-1, 0, 1)], ["#4a3a30", "#2a2018"], 800, 900, 800, 640)
    # stone courses and the stains
    for Y in (.2, .4, .6, .8):
        b += b11_ln(P(-1, Y, 0), P(-1, Y, 1), "#3a3c3a", 2, op(.25))
        b += b11_ln(P(1, Y, 0), P(1, Y, 1), "#3a3c3a", 2, op(.25))
    for Z in (.2, .4, .6, .8):
        a, m, c = P(-1, .9, Z), P(0, 1.1, Z), P(1, .9, Z)
        b += path(f"M{a[0]:.1f} {a[1]:.1f} Q{m[0]:.1f} {m[1]:.1f} {c[0]:.1f} {c[1]:.1f}", "none", "#2a2a2c", 5, op(.6))
        b += b11_ln(P(-1, 0, Z), P(1, 0, Z), "#2a2418", 2, op(.25))
    for x, y, rx, ry in ((640, 520, 46, 80), (1120, 420, 60, 86), (300, 560, 40, 60)):
        b += ell(x, y, rx, ry, "#4f5a52", op(.3)) + ell(x + 10, y + 30, rx * .5, ry * .4, "#3e4a40", op(.3))
        b += line(x, y + ry, x - 4, y + ry + 90, "#4f5a52", 3, op(.35)) + line(x + 14, y + ry * .6, x + 12, y + ry + 60, "#4f5a52", 2, op(.3))
    # the heavy iron-bound door at back left, half open with a cold bluish light in the gap
    b += b11_poly([(540, 264), (590, 264), (690, 800), (470, 800)], "#a8c4e8", op(.35))
    b += rect(540, 264, 50, 376, "#c8dcf4", 0, op(.6))
    b += rect(436, 256, 166, 10, "#2a2220") + rect(443, 264, 97, 376, "#3c2c24", 4)
    for y in (330, 520):
        b += rect(443, y, 97, 8, "#2a2a30")
        for x in (460, 523):
            b += circ(x, y + 4, 3, "#8a8a92")
    b += rect(443, 264, 10, 376, "#2a2220") + line(470, 264, 470, 640, "#2a1e18", 3, op(.6))
    # the small high window with thick iron bars at the right
    b += rect(976, 186, 92, 88, "#2a2420", 3) + rect(984, 194, 76, 72, "#b8c8dc")
    for x in (1002, 1024, 1046):
        b += rect(x, 194, 8, 72, "#2a2a30")
    b += rect(984, 226, 76, 7, "#2a2a30")
    b += b11_poly([(976, 274), (1068, 274), (1280, 880), (900, 880)], "#f4f6ff", op(.22))
    b += ell(1120, 860, 190, 34, "#eef4ff", op(.22))
    # the iron chain hanging from its ring in the right wall, and the bucket in the near right corner (both behind the shelves)
    ring = P(1, .75, .85)
    b += ell(ring[0], ring[1], 9, 9, "none", 'stroke="#5a5a62" stroke-width="4"')
    for i in range(9):
        t = i / 8
        x = (1 - t) ** 2 * ring[0] + 2 * (1 - t) * t * 1250 + t * t * 1200
        y = (1 - t) ** 2 * (ring[1] + 8) + 2 * (1 - t) * t * 420 + t * t * 690
        b += ell(x, y, 5, 8, "none", 'stroke="#7a7a82" stroke-width="2"')
    bx = 640
    b += path("M614 640 L666 640 L660 672 L620 672 Z", "#5a4a34") + ell(bx, 640, 26, 6, "#3a3024") + ell(bx, 672, 20, 5, "#2e2418")
    # plank sleeping shelves along both walls
    b += b11_bunk(rm, -1, .15, .7) + b11_bunk(rm, 1, .15, .7)
    # the puddle on the stone floor, reflecting the window
    b += ell(1060, 842, 150, 28, "#8ea4bc", op(.7)) + line(980, 842, 1140, 842, "#e8f0ff", 3, op(.5)) + ell(1040, 838, 70, 6, "#e8f4ff", op(.5))
    b += rect(0, 0, W, H, "#0a1420", 0, op(.22))
    return b


# ---------------------------------------------------------------- II.2 (ch. 1111): the empty green street
def b11_rod_row(pn, seed):
    """birch rods in one row, from the near point pn receding to the vanishing point (800, 430)"""
    r = R(seed)
    out = ""
    for k in reversed(range(44)):
        s = .93 ** k
        bx = 800 + (pn[0] - 800) * s
        by = 430 + (pn[1] - 430) * s
        hg = 600 * s
        lean = r.uniform(-.05, .05) * hg + (.12 * hg if r.random() < .15 else 0)
        tx, ty = bx + lean, by - hg
        wd = 1.5 + 9 * s
        out += line(bx, by, tx, ty, "#d8d2c6", wd)
        mx, my = bx + lean * .5, by - hg * .45
        out += line(mx, my, mx + 2 * s + 1, my - 14 * s - 2, "#4a4238", max(1.0, wd * .35), op(.8))
        out += ell(bx, by + 2, 6 + 14 * s, 3 + 5 * s, "#f4f6fa", op(.8))
    return out


def green_street():
    # overcast sky with a faint pink-yellow band at the horizon
    b = b11_gpoly([(0, 0), (W, 0), (W, 440), (0, 440)], ["#7c8698", "#aab2be", "#d8d2cc", "#eedfcb"], 0, 0, 0, 440)
    b += b11_gpoly([(0, 350), (W, 350), (W, 432), (0, 432)], ["#e8c4b8", "#f4dfa8"], 0, 350, 0, 432, op(.7))
    r = R(12)
    for _ in range(8):
        b += ell(r.uniform(0, W), r.uniform(30, 300), r.uniform(160, 320), r.uniform(10, 24), "#ffffff", op(f"{r.uniform(.1, .22):.2f}"))
    # trampled grey snow
    b += b11_gpoly([(0, 430), (W, 430), (W, H), (0, H)], ["#dde2e8", "#b4b8be"], 0, 430, 0, H)
    b += b11_poly([(800, 430), (500, H), (1100, H)], "#a4a09a", op(.35))
    for _ in range(70):
        y = r.uniform(470, 880)
        x = 800 + (r.uniform(-1, 1)) * (100 + (y - 430) * .55)
        rx = 6 + (y - 430) * .03
        b += ell(x, y, rx * 1.4, rx * .7, "#8a8682", op(.45)) + ell(x + 5, y + 2, rx * .8, rx * .4, "#6a6662", op(.4))
    # the distant palisade and the low guard-house beyond the rods
    b += palisade(180, 1420, 428, h=120, col="#4a4238", seed=4)
    b += rect(0, 300, W, 130, "#ece6de", 0, op(.28))
    b += rect(866, 366, 110, 62, "#5a4632", 2) + b11_poly([(856, 368), (921, 326), (986, 368)], "#3a2c20")
    b += rect(886, 384, 20, 18, "#c8c0a8") + rect(930, 392, 22, 36, "#2a1e16")
    for x, y in ((420, 286), (560, 282), (640, 290), (1010, 284), (1180, 292)):
        b += ell(x, y, 8, 5, "#1a1a20") + circ(x + 7, y - 3, 4, "#1a1a20") + path(f"M{x - 2} {y} q-10 -8 -18 -2", "none", "#1a1a20", 3)
    # sentry box at the right, drawn before the nearer rods
    b += rect(1330, 540, 100, 96, "#5a4632", 3) + b11_poly([(1318, 544), (1380, 494), (1442, 544)], "#3a2c20")
    b += rect(1352, 560, 28, 20, "#2a2a30") + rect(1400, 580, 18, 56, "#2a1e16")
    # the two rows of birch rods, receding to the vanishing point
    b += b11_rod_row((150, 900), 21) + b11_rod_row((1450, 900), 22)
    # the rough bench with the straps and rope, and the two rifles stacked at the near end
    b += rect(1000, 772, 300, 16, "#6a4a2c", 3) + rect(1020, 788, 16, 80, "#4a3018") + rect(1264, 788, 16, 80, "#4a3018")
    for x in (1040, 1140, 1240):
        b += line(x, 774, x + 30, 786, "#4a3018", 2, op(.6))
    b += path("M1030 758 Q1070 740 1100 760 T1170 756", "none", "#5a3418", 9) + path("M1120 748 Q1160 738 1190 752", "none", "#4a2a14", 7)
    for i, rr in enumerate((26, 19, 12)):
        b += ell(1200, 748, rr, rr * .34, "none", f'stroke="#a88a5a" stroke-width="4"')
    b += b11_rifle(700, 900, 786, 650) + b11_rifle(860, 900, 800, 652)
    return b


# ---------------------------------------------------------------- II.2 (ch. 1114): the hospital ward at evening, empty
def b11_bed(rm, side, z0, z1):
    """an iron-framed bed lying along the room, its head at the far end (z1), against the side wall of side (-1 or 1)"""
    P = lambda X, Y, Z: b11_pj(rm, X, Y, Z)
    xo, xi = side * .86, side * .46
    ins = lambda x: x - side * .03
    b = b11_poly([P(xo, 0, z0), P(xi, 0, z0), P(xi, 0, z1), P(xo, 0, z1)], "#5a3a20", op(.35))
    # cupboard against the wall beside the head
    cx0, cx1 = side * .97, side * .88
    b += b11_poly([P(cx0, .2, z1 - .1), P(cx1, .2, z1 - .1), P(cx1, .2, z1 - .02), P(cx0, .2, z1 - .02)], "#9a7850")
    b += b11_poly([P(cx1, 0, z1 - .1), P(cx1, .2, z1 - .1), P(cx1, .2, z1 - .02), P(cx1, 0, z1 - .02)], "#6a4e30")
    b += b11_poly([P(cx0, 0, z1 - .02), P(cx1, 0, z1 - .02), P(cx1, .2, z1 - .02), P(cx0, .2, z1 - .02)], "#7a5a3a")
    # frame legs and the inner side rail
    for xx in (xo, xi):
        for zz in (z0, z1):
            b += b11_ln(P(xx, 0, zz), P(xx, .2, zz), "#6a6e78", 5)
    b += b11_poly([P(xi, .06, z0), P(xi, .2, z0), P(xi, .2, z1), P(xi, .06, z1)], "#8a8e98")
    # the grey blanket and the straw pillow at the head
    b += b11_poly([P(xo, .2, z0), P(xi, .2, z0), P(xi, .2, z1), P(xo, .2, z1)], "#b4b8c2")
    b += b11_ln(P(ins(xo), .21, z0 + .1), P(ins(xi), .21, z0 + .1), "#7a7e88", 3)
    b += b11_poly([P(ins(xo), .22, z1 - .08), P(ins(xi), .22, z1 - .08), P(ins(xi), .22, z1 - .03), P(ins(xo), .22, z1 - .03)], "#eee6cc")
    # the head: an open iron frame (two posts, a top rail) with a small blank wooden label board
    for xx in (xo, xi):
        b += b11_ln(P(xx, 0, z1), P(xx, .3, z1), "#6a6e78", 5)
    b += b11_ln(P(xo, .3, z1), P(xi, .3, z1), "#6a6e78", 5)
    b += b11_poly([P(xo + (xi - xo) * .38, .16, z1), P(xo + (xi - xo) * .62, .16, z1), P(xo + (xi - xo) * .62, .24, z1), P(xo + (xi - xo) * .38, .24, z1)], "#b08a58")
    return b


def ward_evening():
    rm = (200, 560, 330)
    P = lambda X, Y, Z: b11_pj(rm, X, Y, Z)
    # low vaulted ceiling, whitewashed walls with green-grey dado, scrubbed plank floor
    b = b11_poly([P(-1, 1, 0), P(1, 1, 0), P(1, 1, 1), P(-1, 1, 1)], "#b8b6aa")
    b += b11_gpoly([P(-1, 1, 0), P(-1, 1, 1), P(-1, 0, 1), P(-1, 0, 0)], ["#f0ece0", "#c8c4b2"], 0, 0, 600, 0)
    b += b11_gpoly([P(1, 1, 0), P(1, 1, 1), P(1, 0, 1), P(1, 0, 0)], ["#e4e0d2", "#bfbbaa"], 1600, 0, 1000, 0)
    b += b11_gpoly([P(-1, 1, 1), P(1, 1, 1), P(1, 0, 1), P(-1, 0, 1)], ["#e8e4d6", "#d0ccbc"], 600, 330, 600, 560)
    b += b11_gpoly([P(-1, 0, 0), P(1, 0, 0), P(1, 0, 1), P(-1, 0, 1)], ["#c89a60", "#8a5e34"], 800, 900, 800, 560)
    for side in (-1, 1):
        b += b11_poly([P(side, .55, 0), P(side, .55, 1), P(side, 0, 1), P(side, 0, 0)], "#7d8a7c")
        b += b11_ln(P(side, .55, 0), P(side, .55, 1), "#5a6658", 3)
    b += b11_poly([P(-1, .55, 1), P(1, .55, 1), P(1, 0, 1), P(-1, 0, 1)], "#7d8a7c")
    for X in (-.9, -.7, -.5, -.3, -.1, .1, .3, .5, .7, .9):
        b += b11_ln(P(X, 0, 0), P(X, 0, 1), "#8a5e34", 2, op(.5))
    for Z in (.2, .4, .6, .8):
        b += b11_ln(P(-1, 0, Z), P(1, 0, Z), "#6a4424", 2, op(.3))

        a, m, c = P(-1, .9, Z), P(0, 1.13, Z), P(1, .9, Z)
        b += path(f"M{a[0]:.1f} {a[1]:.1f} Q{m[0]:.1f} {m[1]:.1f} {c[0]:.1f} {c[1]:.1f}", "none", "#8c8878", 4, op(.6))
    # the beds: three along each side wall, heads at the far end
    for side in (-1, 1):
        for z0, z1 in ((.62, .76), (.42, .56), (.22, .36)):
            b += b11_bed(rm, side, z0, z1)
    # the big whitewashed stove at the left, with its warm glow
    b += glow(200, 880, 320, "#ff9a40", .22)
    b += stove(198, 873, .8)
    # the tall barred window at the far end, violet-blue dusk and snow
    b += rect(730, 340, 140, 190, "#5a4a3a", 3) + vgrad(740, 348, 120, 178, "#2a2c5e", "#7a7aa8")
    for x in (780, 800, 820, 840):
        b += rect(x, 352, 5, 170, "#2a2420")
    b += rect(740, 400, 120, 5, "#2a2420") + rect(740, 470, 120, 5, "#2a2420")
    r = R(31)
    for _ in range(26):
        b += circ(r.uniform(742, 858), r.uniform(352, 520), r.uniform(1.2, 2.6), "#ffffff", op(f"{r.uniform(.4, .8):.2f}"))
    # the table, the oil lamp on its wire and the soft gold pool on the floor
    b += ell(800, 745, 320, 70, "#ffd27a", op(.25))
    b += line(800, 148, 800, 236, "#2a2420", 3)
    b += path("M768 262 L832 262 L856 236 L744 236 Z", "#2f2c28") + ell(800, 262, 32, 7, "#ffe9a0") + glow(800, 262, 240, "#ffd070", .5)
    b += rect(700, 636, 200, 18, "#9a7448", 4) + rect(712, 654, 12, 76, "#5a4028") + rect(876, 654, 12, 76, "#5a4028")
    b += rect(768, 596, 16, 40, "#2f5a4a", 4) + rect(772, 586, 8, 12, "#2f5a4a") + rect(771, 583, 10, 5, "#c8a060")
    b += line(772, 602, 772, 630, "#a8d8c0", 2, op(.6))
    b += b11_poly([(822, 600), (846, 600), (843, 636), (825, 636)], "#f0ece0") + path("M846 606 q12 2 4 14", "none", "#f0ece0", 4) + ell(834, 600, 12, 3, "#6a4a2a")
    b += rect(0, 0, W, H, "#120a06", 0, op(.12))
    return b

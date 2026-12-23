#!/usr/bin/env python3
"""Notes from the House of the Dead: the pictures WITHOUT people (art_1h.py), one function per plan_1.json entry with "people": false.
Each function returns the SVG body only (artlib.svg wraps it into the 1600x900 picture). Helpers are named b1h_*."""
import math
from dead_common import *

SNOW = "#f4f8fc"
VPX, VPY = 800.0, 430.0      # vanishing point of the yard picture


# ---------------------------------------------------------------- helpers of this block
def b1h_poly(pts, f, e=""):
    return path("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z", f, None, 0, e)


def b1h_stroke(pts, col, w, e=""):
    return path("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts), "none", col, w, e)


def b1h_lerp(a, b, t):
    return a + (b - a) * t


def b1h_rot_pt(cx, cy, dx, dy, ang):
    a = math.radians(ang)
    return cx + dx * math.cos(a) - dy * math.sin(a), cy + dx * math.sin(a) + dy * math.cos(a)


def b1h_rot_rect(cx, cy, w, h, ang, f, e=""):
    return b1h_poly([b1h_rot_pt(cx, cy, dx, dy, ang) for dx, dy in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2))], f, e)


def b1h_cloud(x, y, s=1.0, col="#fff8ee", o=.85):
    return (ell(x, y + 6 * s, 120 * s, 20 * s, "#d8cdbd", op(.3)) + ell(x - 60 * s, y, 60 * s, 24 * s, col, op(o))
            + ell(x, y - 8 * s, 84 * s, 32 * s, col, op(o)) + ell(x + 70 * s, y + 2 * s, 56 * s, 22 * s, col, op(o)))


def b1h_bird(x, y, s=1.0, col="#3a3a48"):
    return path(f"M{x - 12 * s:.0f} {y - 3 * s:.0f} Q{x - 6 * s:.0f} {y - 12 * s:.0f} {x:.0f} {y - 2 * s:.0f} "
                f"Q{x + 6 * s:.0f} {y - 12 * s:.0f} {x + 12 * s:.0f} {y - 3 * s:.0f}", "none", col, max(1.5, 2.5 * s))


def b1h_ridge(seed, base, amp, step, col, e=""):
    """a far range of hills: a ragged top line from base up to base-amp, filled down to the bottom"""
    r = R(seed)
    pts = [(-20, H), (-20, base)]
    x = -20
    while x < W + 20:
        x += step * r.uniform(.7, 1.3)
        pts.append((x, base - r.uniform(0, amp)))
    pts.append((W + 20, H))
    return b1h_poly(pts, col, e)


def b1h_grass(seed, n, x0, x1, y0, y1, cols, hmin=10, hmax=30, w=2.5):
    """dry weeds and grass tufts: three curved blades each, taller lower down the picture"""
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        hh = r.uniform(hmin, hmax) * (.6 + .6 * (y - y0) / max(1.0, y1 - y0))
        for d in (-.35, 0, .35):
            out += path(f"M{x:.0f} {y:.0f} Q{x + d * hh * .6:.0f} {y - hh * .55:.0f} {x + d * hh:.0f} {y - hh:.0f}", "none", r.choice(cols), w)
    return out


def b1h_stakes(xs, tops, bases, cols=("#4a3a2c", "#3e3024", "#56443a")):
    """palisade stakes: pointed tops, a light edge on each"""
    out = ""
    for i, (x, t, bb) in enumerate(zip(xs, tops, bases)):
        out += b1h_poly([(x, bb), (x, t), (x + 7, t - 14), (x + 14, t), (x + 14, bb)], cols[i % 3])
        out += line(x + 3, t + 8, x + 3, bb, "#8a7a68", 2, op(.35))
    return out


def b1h_cross(x, y, s=1.0, col="#6a5a48"):
    return rect(x - 2 * s, y - 22 * s, 4 * s, 22 * s, col) + rect(x - 8 * s, y - 17 * s, 16 * s, 4 * s, col)


def b1h_birch(x, base, h, seed=1):
    r = R(seed)
    b = rect(x - 4, base - h, 8, h, "#ece8dc")
    for _ in range(5):
        b += rect(x - 3 + r.uniform(-2, 2), base - r.uniform(10, h * .9), 5, 3, "#4a4a4a", 0, op(.6))
    for _ in range(9):
        b += ell(x + r.uniform(-26, 26), base - h + r.uniform(-18, 20), r.uniform(14, 24), r.uniform(12, 20), r.choice(["#9fb064", "#b8c070", "#8a9e58"]))
    return b


def b1h_church(x, base, s=1.0):
    """small white church with a green dome and a little gold cross"""
    b = rect(x - 22 * s, base - 96 * s, 44 * s, 96 * s, "#f4f0e2") + rect(x - 10 * s, base - 150 * s, 20 * s, 56 * s, "#f4f0e2")
    b += rect(x - 30 * s, base - 100 * s, 60 * s, 6 * s, "#d8d0bc")
    b += ell(x, base - 96 * s, 26 * s, 20 * s, "#3f8a5a") + ell(x, base - 152 * s, 14 * s, 18 * s, "#2f7a4e")
    b += line(x, base - 170 * s, x, base - 192 * s, "#d8b048", max(1.5, 3 * s)) + line(x - 6 * s, base - 182 * s, x + 6 * s, base - 182 * s, "#d8b048", max(1.5, 3 * s))
    b += rect(x - 6 * s, base - 34 * s, 12 * s, 34 * s, "#4a3024") + rect(x - 16 * s, base - 80 * s, 6 * s, 12 * s, "#6a7a8a") + rect(x + 10 * s, base - 80 * s, 6 * s, 12 * s, "#6a7a8a")
    return b


def b1h_log_house(x, base, s=1.0, seed=1, lit=False):
    """small log house seen from the front: log walls, grey-green plank roof, chimney with smoke"""
    r = R(seed)
    w, wh, rh = 118 * s, 56 * s, 38 * s
    wall = r.choice(["#8a5e3a", "#7e5234", "#94683e"])
    roof = r.choice(["#6f7e68", "#7c8a72", "#5f7060"])
    ridge = base - wh - rh
    cx = x + w * .24
    b = rect(cx - 6 * s, ridge - 18 * s, 12 * s, 40 * s, "#5a4a40")
    b += path(f"M{cx:.0f} {ridge - 18 * s:.0f} C{cx - 16 * s:.0f} {ridge - 46 * s:.0f} {cx + 14 * s:.0f} {ridge - 74 * s:.0f} {cx - 4 * s:.0f} {ridge - 110 * s:.0f}",
              "none", "#e4e8ec", max(1.5, 5 * s), op(.5))
    b += b1h_poly([(x - w / 2 - 10 * s, base - wh), (x, ridge), (x + w / 2 + 10 * s, base - wh)], roof)
    for f in (.3, .55, .8):
        hw = (w / 2 + 10 * s) * (1 - f)
        yy = ridge + rh * f
        b += line(x - hw, yy, x + hw, yy, "#3e4a3c", max(1, 2 * s), op(.5))
    b += rect(x - w / 2, base - wh, w, wh, wall)
    for yy in range(int(base - wh + 9 * s), int(base), max(4, int(9 * s))):
        b += line(x - w / 2, yy, x + w / 2, yy, "#4a2e1a", max(1, 2 * s), op(.55))
    b += rect(x - w / 2, base - wh, 5 * s, wh, "#6a4428") + rect(x + w / 2 - 5 * s, base - wh, 5 * s, wh, "#6a4428")
    wx, wy, ww, wz = x - w * .2, base - wh * .72, 26 * s, 22 * s
    b += rect(wx - 3 * s, wy - 3 * s, ww + 6 * s, wz + 6 * s, "#2a1c12") + rect(wx, wy, ww, wz, "#f2d48a" if lit else "#3e4a58")
    b += line(wx + ww / 2, wy, wx + ww / 2, wy + wz, "#2a1c12", max(1, 2 * s)) + line(wx, wy + wz / 2, wx + ww, wy + wz / 2, "#2a1c12", max(1, 2 * s))
    b += rect(x + w * .16, base - wh * .62, 24 * s, wh * .62, "#3a2418")
    return b


def b1h_candle_tin(x, y, s=1.0):
    """tin candlestick with a lit tallow candle; (x, y) = the table under the base"""
    b = ell(x, y, 34 * s, 9 * s, "#8a8a92") + rect(x - 6 * s, y - 82 * s, 12 * s, 82 * s, "#a8a8b0") + ell(x, y - 84 * s, 26 * s, 7 * s, "#c8c8d0")
    b += rect(x - 9 * s, y - 196 * s, 18 * s, 112 * s, "#f4efe2", 2) + line(x, y - 196 * s, x, y - 206 * s, "#2a1a10", max(1, 2 * s))
    b += path(f"M{x:.0f} {y - 240 * s:.0f} C{x + 12 * s:.0f} {y - 216 * s:.0f} {x + 8 * s:.0f} {y - 198 * s:.0f} {x:.0f} {y - 196 * s:.0f} "
              f"C{x - 8 * s:.0f} {y - 198 * s:.0f} {x - 12 * s:.0f} {y - 216 * s:.0f} {x:.0f} {y - 240 * s:.0f} Z", "#ffd04a")
    b += ell(x, y - 214 * s, 4 * s, 12 * s, "#fff4c0")
    return b


def b1h_proj(nx, ny, fx):
    """the y of the line from the near point (nx, ny) through the vanishing point to the far x fx"""
    return VPY + (ny - VPY) * (fx - VPX) / (nx - VPX)


def b1h_barrack(nx, fx, nb, nt, rt, seed):
    """long low log barrack receding from the viewer: the yard-facing wall, a snowy roof, small barred windows, chimney and smoke"""
    r = R(seed)
    X = lambda u: nx + (fx - nx) * u
    top = lambda u: b1h_proj(nx, nt, X(u))
    base = lambda u: b1h_proj(nx, nb, X(u))
    rdg = lambda u: b1h_proj(nx, rt, X(u))
    P = lambda u, v: (X(u), top(u) + (base(u) - top(u)) * v)
    b = ""
    for i in range(9):
        u = i / 8
        b += ell(X(u), base(u) + 4, 30 + 8 * r.random(), 10 + 2 * r.random(), SNOW)      # snow drifts at the foot of the wall
    b += b1h_poly([P(0, 0), P(1, 0), P(1, 1), P(0, 1)], "#8c6446")
    for v in (.12, .24, .36, .48, .6, .72, .84, .96):
        b += b1h_stroke([P(0, v), P(1, v)], "#4e3420", 3, op(.5))
    for uc in (.22, .5, .78):                                                             # small barred windows
        u0, u1, v0, v1 = uc - .035, uc + .035, .3, .46
        b += b1h_poly([P(u0 - .012, v0 - .05), P(u1 + .012, v0 - .05), P(u1 + .012, v1 + .05), P(u0 - .012, v1 + .05)], "#2a2018")
        b += b1h_poly([P(u0, v0), P(u1, v0), P(u1, v1), P(u0, v1)], "#c8d4dc")
        for k in (1, 2):
            uu = b1h_lerp(u0, u1, k / 3)
            b += b1h_stroke([P(uu, v0), P(uu, v1)], "#2a2018", 2.5)
        vm = (v0 + v1) / 2
        b += b1h_stroke([P(u0, vm), P(u1, vm)], "#2a2018", 2.5)
    roof = [(X(0), top(0)), (X(1), top(1)), (X(1), rdg(1)), (X(0), rdg(0))]
    b += b1h_poly(roof, "#5a6458")
    b += b1h_poly([(X(0), rdg(0)), (X(1), rdg(1)), (X(1), b1h_lerp(rdg(1), top(1), .45)), (X(0), b1h_lerp(rdg(0), top(0), .45))], SNOW)
    for f in (.7, .88):
        b += b1h_stroke([(X(0), b1h_lerp(rdg(0), top(0), f)), (X(1), b1h_lerp(rdg(1), top(1), f))], "#3e4a3e", 2, op(.5))
    b += b1h_poly(roof, "#ffb08a", op(.16))                                               # low pink sun on the roof
    cx, cy = X(.62), rdg(.62) - 14
    b += rect(cx - 7, cy - 22, 14, 34, "#5a4a40")
    b += path(f"M{cx:.0f} {cy - 22:.0f} C{cx - 18:.0f} {cy - 50:.0f} {cx + 14:.0f} {cy - 80:.0f} {cx - 4:.0f} {cy - 120:.0f}", "none", "#e4e8ec", 6, op(.5))
    return b


def b1h_kitchen():
    """the kitchen at the far end of the yard, its gable to the viewer, with a chimney and smoke"""
    b = rect(640, 462, 320, 73, "#8c6446")
    for yy in range(474, 535, 12):
        b += line(640, yy, 960, yy, "#4e3420", 2, op(.55))
    b += b1h_poly([(626, 462), (800, 404), (974, 462)], "#5f6c60")
    b += b1h_poly([(640, 462), (800, 410), (960, 462), (946, 452), (800, 418), (654, 452)], SNOW)
    b += rect(776, 488, 48, 47, "#3a2418") + rect(676, 484, 36, 26, "#c8d4dc") + rect(888, 484, 36, 26, "#c8d4dc")
    b += line(694, 484, 694, 510, "#2a1c12", 2) + line(906, 484, 906, 510, "#2a1c12", 2) + line(676, 497, 712, 497, "#2a1c12", 2) + line(888, 497, 924, 497, "#2a1c12", 2)
    b += rect(884, 416, 16, 38, "#5a4a40") + path("M892 414 C876 386 904 356 886 322", "none", "#e4e8ec", 6, op(.5))
    return b


# ---------------------------------------------------------------- 101: the small Siberian town from afar
def siberian_town():
    r = R(40)
    b = vgrad(0, 0, W, 600, "#7fa6d4", "#b9d2e8", "#f6e6c6")                          # blue sky to the cream at the horizon
    b += glow(1260, 300, 620, "#ffd890", .6)                                          # low golden afternoon sun
    b += b1h_cloud(230, 150, 1.0) + b1h_cloud(1040, 90, .8) + b1h_cloud(1450, 250, .6, "#fff4e4", .7) + b1h_cloud(660, 250, .45)
    b += b1h_bird(520, 210) + b1h_bird(556, 186, .8) + b1h_bird(600, 226, .7) + b1h_bird(1280, 140, .9)
    # hazy blue mountains, then the dark strip of impassable pine forest
    b += b1h_ridge(41, 500, 120, 130, "#a4bad2", op(.9))
    b += b1h_ridge(42, 530, 60, 90, "#7e98b8", op(.85))
    b += rect(0, 548, W, 26, "#24402f")
    for x in range(-10, W + 20, 13):
        hh = r.uniform(26, 52)
        b += b1h_poly([(x - 9, 566), (x, 566 - hh), (x + 9, 566)], r.choice(["#24402f", "#2d4d38", "#1f3a2a"]))
    b += hill(572, "#b5b26e", 7, 10)                                                  # the gentle slope the town stands on
    # the houses in rows, the far ones small, the near ones large
    rows = [(566, .36), (580, .5), (597, .66), (616, .84)]
    for k, (base, s) in enumerate(rows):
        x = 300 + r.uniform(0, 30)
        while x < 1240:
            if (k == 2 and 690 < x < 840) or (k == 3 and 1120 < x < 1330):                # room for the churches
                x += 120 * s
                continue
            hs = s * r.uniform(.92, 1.08)
            b += rect(x - 58 * hs, base + 1 * hs, 116 * hs, 9 * hs, "#7e9a4a") + line(x - 58 * hs, base + 1 * hs, x + 58 * hs, base + 1 * hs, "#8a7a60", max(1, 2 * hs))
            b += b1h_log_house(x, base, hs, seed=k * 100 + int(x), lit=r.random() < .4)
            x += 128 * s * r.uniform(.92, 1.14)
        if k == 2:
            b += b1h_church(760, 600, .9)                                             # the white church in the middle of the town
    # the cemetery with the second church, its crosses and birches
    b += b1h_poly([(1110, 640), (1340, 640), (1350, 652), (1100, 652)], "#8aa050", op(.8))
    b += b1h_church(1206, 620, .85)
    for i in range(16):
        b += b1h_cross(1120 + (i % 8) * 28 + r.uniform(-4, 4), 626 + (i // 8) * 12 + r.uniform(-2, 2), .9)
    b += b1h_birch(1090, 640, 150, 3) + b1h_birch(1330, 636, 130, 4) + b1h_birch(1110, 606, 110, 5)
    # the steppe in front, the dirt road into the town with its cart-ruts
    b += hill(690, "#c9c27e", 12, 20)
    b += b1h_grass(21, 90, 0, W, 610, 700, ["#a8a25c", "#dcd490"], 6, 14, 2)
    road = lambda ox: f"M{660 + ox} 900 C{700 + ox} 830 {920 + ox} 790 {880 + ox} 730 C{850 + ox} 684 {720 + ox} 668 {752 + ox} 606"
    b += path(road(0), "none", "#b8a070", 46) + path(road(0), "none", "#dcc596", 34)
    b += path(road(-11), "none", "#9a8058", 3, op(.7)) + path(road(11), "none", "#9a8058", 3, op(.7))
    b += b1h_grass(22, 170, -10, W + 10, 690, 900, ["#a8a25c", "#dcd490", "#9a9a52", "#e8e0a0"], 8, 26, 2.5)
    return b


# ---------------------------------------------------------------- 105: the notebook at night
def notebook_night():
    r = R(51)
    b = rect(0, 0, W, H, "#1a120c")
    # the dark log wall with its knots and chinks
    for k, y in enumerate(range(0, 600, 60)):
        b += rect(0, y, W, 56, ("#4a3424", "#3c2a1c", "#46301f")[k % 3]) + rect(0, y + 56, W, 4, "#140c08")
        for _ in range(3):
            kx, ky = r.uniform(0, W), y + r.uniform(14, 40)
            b += ell(kx, ky, 12, 7, "#2a1a10", op(.8)) + ell(kx, ky, 20, 12, "none", 'stroke="#5a4030" stroke-width="2"')
    # the small frosty window: deep blue winter night, a few stars
    b += rect(1040, 60, 300, 280, "#2a1a10", 6) + vgrad(1058, 78, 264, 244, "#070f2e", "#22336a")
    for _ in range(26):
        b += circ(r.uniform(1064, 1316), r.uniform(84, 318), r.uniform(1, 2.6), "#fff8e0", op(f"{r.uniform(.5, 1):.2f}"))
    b += ell(1076, 92, 60, 20, "#ffffff", op(.16)) + ell(1310, 300, 70, 22, "#ffffff", op(.12))
    b += rect(1196, 78, 12, 244, "#2a1a10") + rect(1058, 196, 264, 12, "#2a1a10") + rect(1020, 336, 340, 20, "#5a4030", 4)
    # the rough wooden chair pushed back behind the table
    cw = "#2a1c12"
    b += rect(560, 300, 16, 330, cw) + rect(728, 300, 16, 330, cw) + rect(552, 280, 200, 26, "#33241a", 4)
    b += rect(560, 348, 184, 12, cw) + rect(560, 392, 184, 10, cw) + line(562, 300, 562, 600, "#4a3424", 3, op(.6))
    # the floor, boards converging towards the window
    b += rect(0, 600, W, H - 600, "#2a1a10")
    for x0 in range(-400, 2000, 160):
        b += line(x0, 600, x0 + (x0 - 800) * .5, H, "#150c06", 3, op(.5))
    # the writing table seen from above and in front
    b += b1h_poly([(200, 600), (1180, 600), (1420, H), (-60, H)], "#8a5e34")
    for t in range(13):
        b += line(200 + t * 980 / 12, 600, -60 + t * 1480 / 12, H, "#5a3a20", 3, op(.35))
    b += line(200, 600, 1180, 600, "#3a2414", 6)
    # the loose yellowed papers and a torn sheet
    b += b1h_poly([(470, 640), (540, 626), (566, 648), (604, 630), (640, 652), (650, 642), (624, 690), (520, 700), (470, 676)], "#f2e8c8")
    for cx, cy, w, h, a, col in ((560, 730, 190, 130, -8, "#e8d8a4"), (610, 760, 170, 120, 6, "#efe4bc"),
                                 (520, 780, 180, 110, -3, "#d8c488"), (650, 722, 150, 110, 12, "#e6d6a0")):
        b += b1h_rot_rect(cx, cy, w, h, a, col)
        for k in range(5):
            x1, y1 = b1h_rot_pt(cx, cy, -w * .4, -h * .3 + k * h * .15, a)
            x2, y2 = b1h_rot_pt(cx, cy, w * .38, -h * .3 + k * h * .15, a)
            b += line(x1, y1, x2, y2, "#7a5a30", 2, 'stroke-dasharray="14 5 26 6 8 5" opacity=".6"')
    # the thick notebook with a dark cover, open at the middle
    cx, cy, a = 800, 735, -3
    b += b1h_rot_rect(cx, cy, 540, 300, a, "#2a1c18") + b1h_rot_rect(cx, cy, 520, 280, a, "#3a2620")
    for dx, col in ((-134, "#eadcb0"), (134, "#e4d2a0")):
        px, py = b1h_rot_pt(cx, cy, dx, 0, a)
        b += b1h_rot_rect(px, py, 248, 256, a, col)
        for k in range(12):
            x1, y1 = b1h_rot_pt(cx, cy, dx - 100, -110 + k * 20, a)
            x2, y2 = b1h_rot_pt(cx, cy, dx + 100, -110 + k * 20, a)
            b += line(x1, y1, x2, y2, "#6a4a28", 2, 'stroke-dasharray="10 4 22 5 6 4" opacity=".5"')
    b += b1h_rot_rect(cx, cy, 14, 262, a, "#6a5030", op(.5))
    # the dark glass inkwell with a goose quill, the spectacles, the empty wicker basket on the floor
    b += rect(1100, 630, 40, 40, "#141428", 8) + rect(1110, 614, 20, 18, "#141428", 4) + rect(1108, 638, 6, 24, "#8a9ac0", 3, op(.45))
    b += b1h_poly([(1102, 614), (1140, 540), (1194, 462), (1158, 540)], "#f0eadb", op(.9))
    b += line(1102, 614, 1194, 462, "#efe8d8", 4)
    b += circ(1124, 770, 26, "none", 'stroke="#b08a4a" stroke-width="5"') + circ(1180, 770, 26, "none", 'stroke="#b08a4a" stroke-width="5"')
    b += line(1150, 766, 1154, 766, "#b08a4a", 5) + line(1098, 764, 1072, 748, "#b08a4a", 4)
    b += path("M1392 770 C1420 740 1540 740 1568 770", "none", "#8a6a3c", 10)
    b += b1h_poly([(1392, 770), (1480, 796), (1568, 770), (1544, 880), (1416, 880)], "#a07a4c")
    for yy in range(792, 880, 16):
        b += line(1400, yy, 1560, yy, "#6a4a2a", 3, op(.7))
    for xx in range(1412, 1560, 24):
        b += line(xx, 782, xx - 6, 880, "#6a4a2a", 3, op(.6))
    b += ell(1480, 770, 90, 20, "#c09a60") + ell(1480, 770, 80, 13, "#1a1008")
    # the tin candlestick with the lit tallow candle, and the light falling on the papers
    b += b1h_candle_tin(380, 690)
    b += ell(470, 740, 300, 150, "#ffd890", op(.12))
    b += glow(380, 470, 460, "#ffc46a", .6) + glow(620, 760, 380, "#ffd890", .3)
    return b


# ---------------------------------------------------------------- 106: the view through the chinks of the rampart
def rampart_chinks():
    r = R(63)
    slits = [(318, 372), (742, 806), (1036, 1072), (1400, 1452)]
    b = vgrad(0, 0, W, 470, "#97aabe", "#d2dde8")                                    # cold blue-grey sky, seen only through the chinks
    b += b1h_cloud(1080, 160, 1.1, "#f6f9fc", .9) + b1h_cloud(420, 90, .7, "#f6f9fc", .7)
    # the earthen rampart, overgrown, with the worn path along its crest
    crest = [(0, 432), (260, 404), (560, 396), (820, 392), (1100, 386), (1360, 378), (1600, 404)]
    b += b1h_poly(crest + [(W, H), (0, H)], "#8a7448")
    b += b1h_poly([(0, 640), (W, 640), (W, H), (0, H)], "#5e4c30", op(.35))
    for _ in range(14):
        b += ell(r.uniform(0, W), r.uniform(440, H), r.uniform(40, 120), r.uniform(10, 30), "#5e4c30", op(.3))
    b += b1h_stroke([(x, y + 12) for x, y in crest], "#c8b48a", 12, op(.85))
    b += b1h_stroke([(x, y + 10) for x, y in crest], "#e0d0a8", 4, op(.7))
    b += b1h_grass(61, 240, 0, W, 392, H, ["#7c7c3a", "#a89050", "#c8a868", "#6a6a34"], 12, 34, 2.4)
    # the wooden sentry box on the crest, at the far right chink
    b += rect(1406, 316, 44, 64, "#5a4028", 2) + b1h_poly([(1398, 320), (1428, 290), (1458, 320)], "#3a2a1a")
    b += rect(1420, 340, 16, 24, "#2a1e14")
    # the foreground: a wall of dark sharpened logs with the chinks between them
    tones = ["#3a2818", "#33220f", "#2c1d10", "#402c1a", "#38261a"]
    segs = [(0, 318), (372, 742), (806, 1036), (1072, 1400), (1452, W)]
    for a, c in segs:
        x = a
        while x < c:
            w = min(c - x, r.uniform(46, 66))
            b += rect(x, -10, w, H + 20, r.choice(tones))
            for _ in range(3):
                gx = x + r.uniform(6, max(7, w - 6))
                b += line(gx, -10, gx + r.uniform(-4, 4), H + 10, "#140a04", 2, op(f"{r.uniform(.2, .5):.2f}"))
            if r.random() < .6:
                ky = r.uniform(90, 820)
                kx = x + w / 2
                b += ell(kx, ky, 9, 13, "#150c06", op(.8)) + ell(kx, ky, 15, 21, "none", 'stroke="#4a3018" stroke-width="2"')
            if r.random() < .35:
                nx, ny = x + w / 2, r.uniform(120, 780)
                b += circ(nx, ny, 9, "#a0582a", op(.4)) + circ(nx, ny, 4, "#7a4a28")
            b += line(x, -10, x, H + 10, "#100804", 4)
            x += w
        if r.random() < .6:
            x0 = r.uniform(a + 20, c - 60)
            y0 = r.uniform(200, 600)
            b += b1h_stroke([(x0, y0), (x0 + r.uniform(-8, 8), y0 + 40), (x0 + r.uniform(-12, 12), y0 + 90)], "#0a0502", 2)
    # the chinks: the depth of each gap, shaded at its edges
    for s0, s1 in slits:
        b += rect(s0, 0, 8, H, "#000", 0, op(.3)) + rect(s1 - 8, 0, 8, H, "#000", 0, op(.15))
    return b


# ---------------------------------------------------------------- 107: the prison yard in winter, from the gate side
def b1h_stakes_side(lx, tops, bases):
    """the same palisade mirrored: stakes at 1600 - x, with the same heights"""
    return b1h_stakes([W - x for x in lx], tops, bases)


def yard_hexagon():
    r = R(70)
    b = vgrad(0, 0, W, 520, "#b4bfcc", "#dde3ea", "#f1e8e0")                           # pale grey-white sky, warmer at the horizon
    b += glow(170, 330, 560, "#ffd6b0", .45)                                          # the cold low sun on the left
    b += b1h_cloud(700, 150, 1.2, "#f4f4f6", .7) + b1h_cloud(1320, 110, .9, "#f4f4f6", .6)
    # the snow of the yard, trodden paths and footprints
    b += vgrad(0, 500, W, 400, "#e6ecf2", "#b8c6d6")
    b += b1h_poly([(1250, H), (1490, H), (1000, 540), (936, 540)], "#aebccc", op(.7))
    b += b1h_poly([(120, H), (300, H), (664, 556), (640, 548)], "#b4c2d0", op(.6))
    for _ in range(60):
        b += ell(r.uniform(0, W), r.uniform(560, H), r.uniform(4, 9), r.uniform(2, 4), "#7a8898", op(.45))
    for _ in range(14):
        b += ell(r.uniform(0, W), r.uniform(560, H), r.uniform(50, 140), r.uniform(7, 14), "#ffffff", op(.5))
    # the far palisade, the storehouse with its sheds and cellars, the kitchen
    far = list(range(420, 1190, 16))
    b += b1h_stakes(far, [400 + r.uniform(-10, 14) for _ in far], [514 + r.uniform(-3, 2) for _ in far])
    b += rect(520, 470, 560, 42, "#7a6450") + rect(520, 464, 560, 8, SNOW)
    b += rect(1000, 494, 70, 18, "#6a5a48") + b1h_poly([(990, 494), (1035, 478), (1080, 494)], "#5e6a60")
    for x in (556, 600):
        b += rect(x, 490, 24, 22, "#1a1410")
    b += b1h_kitchen()
    # the side palisades, behind the barracks
    lx = list(range(-10, 660, 16))
    tops = [300 + .14 * x + r.uniform(-14, 14) for x in lx]
    bases = [590 - .12 * x for x in lx]
    b += b1h_stakes(lx, tops, bases)
    b += b1h_stakes_side(lx, tops, bases)
    for i in range(0, len(lx), 6):                                                     # bare stakes with white notches
        b += rect(lx[i] - 1, tops[i] + 40, 14, 5, "#f6f6f4") + rect(lx[i] - 1, tops[i] + 80, 14, 5, "#f6f6f4")
    # the two long barracks, receding to the far end
    b += b1h_barrack(40, 600, 800, 470, 400, 71)
    b += b1h_barrack(1560, 1000, 800, 470, 400, 72)
    # the heavy locked gate with its sentry box, foreground right
    b += ell(1420, 900, 200, 18, "#ffffff", op(.5))
    b += gate(1410, 900, 1.2)
    return b


# ---------------------------------------------------------------- 118: the stolen Bible, the chest and the candle
def stolen_bible():
    r = R(81)
    TOP0, TOP1, FACE1 = 560, 680, 752
    b = vgrad(0, 0, W, TOP0 + 80, "#2c241d", "#5e4e3c")                               # whitewash-brown wall in deep shadow
    for _ in range(26):
        b += ell(r.uniform(0, W), r.uniform(20, 540), r.uniform(30, 90), r.uniform(12, 30), "#8a7a62", op(.16))
    for _ in range(7):
        x, y = r.uniform(0, W), r.uniform(40, 520)
        b += b1h_stroke([(x, y), (x + r.uniform(-30, 30), y + r.uniform(40, 90)), (x + r.uniform(-20, 20), y + r.uniform(100, 160))], "#2a2018", 2, op(.45))
    # the small barred window of blue dusk
    b += rect(1064, 74, 332, 262, "#2a1e16", 4) + vgrad(1080, 90, 300, 230, "#2a3a64", "#7088b0")
    for k in (1, 2, 3):
        b += rect(1080 + 75 * k - 4, 90, 8, 230, "#1a1a1e")
    b += rect(1080, 196, 300, 8, "#1a1a1e") + rect(1056, 320, 348, 18, "#5a4430", 4)
    b += glow(1219, 470, 300, "#ffcc66", .45)
    # the plank bed in the foreground: its top, its front, the floor under it
    b += b1h_poly([(0, TOP0), (W, TOP0), (W, TOP1), (0, TOP1)], "#9a6a40")
    for y in (590, 620, 650):
        b += b1h_stroke([(0, y), (W, y)], "#5a3a20", 2.5, op(.45))
    for x, y in ((180, 606), (900, 636), (1380, 598)):
        b += ell(x, y, 22, 6, "#6a4426", op(.6))
    b += rect(0, TOP1, W, FACE1 - TOP1, "#7a5030")
    for x in range(40, W, 210):
        b += rect(x, TOP1, 4, FACE1 - TOP1, "#4a2e18")
    b += rect(0, FACE1, W, H - FACE1, "#2e2018") + rect(0, FACE1, W, 18, "#000", 0, op(.4))
    for x in range(-200, W + 300, 180):
        b += line(x, FACE1 + 18, x - 120, H, "#1a100a", 3, op(.4))
    b += glow(1219, 560, 420, "#ffcc66", .3)
    # the chest with iron bands, its lid half raised, the shirt, the rags and the tin mug inside
    b += ell(800, 646, 270, 12, "#000", op(.35))
    b += b1h_poly([(600, 420), (1000, 420), (994, 250), (606, 250)], "#8a5a32")
    for y in (280, 330, 380):
        b += b1h_stroke([(606, y), (994, y)], "#6a4426", 2, op(.6))
    b += rect(600, 326, 396, 10, "#3a3a40")
    b += rect(560, 470, 480, 170, "#7a4e2a", 4)
    for y in (500, 530, 560, 590):
        b += line(560, y, 1040, y, "#5a3a20", 2, op(.6))
    for x in (574, 784, 1012):
        b += rect(x, 470, 14, 170, "#3a3a40")
    b += rect(560, 470, 480, 6, "#4a4a50")
    b += b1h_poly([(560, 470), (1040, 470), (1000, 420), (600, 420)], "#2a1a10")
    b += b1h_poly([(640, 466), (700, 438), (780, 430), (860, 444), (900, 466)], "#8a8e94")
    b += line(706, 446, 716, 466, "#5a5e64", 2) + line(790, 440, 800, 464, "#5a5e64", 2)
    b += ell(950, 452, 36, 13, "#a07c50") + ell(950, 452, 20, 7, "#6a4a30")
    b += rect(884, 430, 22, 28, "#b8c0c8", 3) + ell(895, 430, 11, 4, "#8a929a")
    # the hasp on the front, the big rusty padlock hanging open on it
    b += rect(766, 474, 44, 40, "#4a4a50", 3) + circ(776, 484, 2.5, "#2a2a30") + circ(800, 504, 2.5, "#2a2a30")
    b += path("M774 514 L774 494 Q788 472 802 494 L806 506", "none", "#6a3218", 6)
    b += rect(768, 514, 40, 34, "#7a3e1e", 4) + circ(788, 530, 3, "#b06a30", op(.7)) + circ(776, 522, 2, "#b06a30", op(.6))
    # the worn dark Bible on the plank, slightly open, with the gold cross on its cover
    b += b1h_poly([(600, 612), (900, 600), (918, 668), (618, 680)], "#2a1a14")
    b += b1h_poly([(604, 612), (898, 602), (900, 610), (606, 622)], "#e6dab0")
    b += line(759, 628, 759, 654, "#d8b048", 4) + line(747, 640, 771, 640, "#d8b048", 4)
    b += b1h_poly([(858, 604), (900, 600), (918, 668), (884, 668)], "#ffd890", op(.18))
    # the thin wooden-handled tallow candle in its clay saucer, on the right
    b += ell(1222, 652, 56, 14, "#9a5a34") + ell(1222, 646, 40, 9, "#b0724a")
    b += rect(1212, 574, 14, 74, "#7a4a22", 2)
    b += rect(1210, 500, 18, 76, "#f4efe2", 2) + line(1219, 500, 1219, 492, "#2a1a10", 2)
    b += path("M1219 488 C1231 468 1226 452 1219 446 C1212 452 1207 468 1219 488 Z", "#ffd04a") + ell(1219, 470, 4, 12, "#fff4c0")
    b += glow(1219, 470, 220, "#ffcc66", .6)
    # the rusty leg-irons coiled on the floor beside the chest
    b += ell(1280, 846, 180, 30, "#000", op(.35))
    for i in range(6):
        b += ell(1290, 830, 150 - i * 16, 38 - i * 5, "none", 'stroke="#3e3c42" stroke-width="7" opacity=".9"')
    b += rect(1120, 760, 42, 26, "none", 8, 'stroke="#4a4a50" stroke-width="9"')
    for _ in range(10):
        b += circ(r.uniform(1150, 1430), r.uniform(800, 860), r.uniform(2, 4), "#8a4a24", op(.5))
    b += glow(1219, 700, 360, "#ffb860", .14)
    return b

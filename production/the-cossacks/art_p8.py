#!/usr/bin/env python3
"""The Cossacks, pictures 141-160 (Part 8)."""
from chars import *
import itertools

_n8 = itertools.count(1)
def p8_id(): return f"q8_{next(_n8)}"


# ------------------------------------------------------------------ helpers
def p8_hshade(x0, x1, c, o0, o1):
    i = p8_id()
    return (f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{c}" stop-opacity="{o0}"/>'
            f'<stop offset="1" stop-color="{c}" stop-opacity="{o1}"/></linearGradient></defs>' + rect(x0, 0, x1 - x0, H, f"url(#{i})"))


def p8_over(col, o): return rect(0, 0, W, H, col, 0, op(o))


def p8_range(base, seed, far, mid, snow, w=W):
    """snow range without sky."""
    r = R(seed)
    out = ""
    for layer, (col, hmin, hmax) in enumerate(((far, 120, 260), (mid, 70, 170))):
        pts, x = [], -60
        while x < w + 120:
            pk = base - r.uniform(hmin, hmax)
            pts.append((x, pk)); x += r.uniform(110, 230)
            pts.append((x - 40, base - r.uniform(20, 60)))
        out += path(f"M-80 {base+40} " + " ".join(f"L{px:.0f} {py:.0f}" for px, py in pts) + f" L{w+120} {base+40} Z", col)
        if layer == 0:
            for (px, py) in pts[::2]:
                out += path(f"M{px-46:.0f} {py+46:.0f} L{px:.0f} {py:.0f} L{px+46:.0f} {py+50:.0f} L{px+22:.0f} {py+40:.0f} L{px+4:.0f} {py+58:.0f} L{px-14:.0f} {py+38:.0f} Z", snow)
    return out


def p8_night(base=500, seed=3, top="#0a1030", bot="#2a3a6a", ground=("#3c3c50", "#1a1826"), moon_at=None):
    b = vgrad(0, 0, W, base + 40, top, bot) + stars(seed, 90, base - 130)
    if moon_at: b += moon(*moon_at)
    b += p8_range(base, seed, "#26375f", "#1a2750", "#6a7ba8")
    return b + vgrad(0, base, W, H - base, *ground)


def p8_huts(y, xs, s, seed=1, lit=(), wall_="#4a4658", roof="#3a3a30"):
    return "".join(hut(x, y, s, wall_, roof, lit=(i in lit)) for i, x in enumerate(xs))


def p8_torch(x, y, h=250, o=.75):
    return (glow(x, y - h, 230, "#ff9a3c", o) + rect(x - 5, y - h, 10, h, "#2a1c14") + path(f"M{x-14} {y-h+4} C{x-26} {y-h-34} {x-2} {y-h-40} {x} {y-h-78} C{x+8} {y-h-40} {x+28} {y-h-30} {x+14} {y-h+4} Z", "#ff8a2a")
            + path(f"M{x-6} {y-h+2} C{x-10} {y-h-14} {x} {y-h-20} {x+1} {y-h-38} C{x+8} {y-h-20} {x+12} {y-h-12} {x+6} {y-h+2} Z", "#ffd24a"))


DRESS = ["#c0392b", "#2f7a8a", "#7a4a8a", "#d08a2a", "#3a8a5a", "#b8506c", "#3a5a9a", "#c0583a"]
KERCH = ["#efe6d2", "#c0392b", "#efe6d2", "#e0a830", "#efe6d2", "#2f7a8a", "#efe6d2", "#c0392b"]


def p8_ring(cx, cy, rx, ry, n, s, special=None, phase=.3):
    """returns (back_half, front_half) so that a fire can be put between."""
    items = []
    for i in range(n):
        a = phase + 2 * math.pi * i / n
        x, y = cx + rx * math.cos(a), cy + ry * math.sin(a)
        fl = 1 if math.sin(a) * 0 + math.cos(a + 1.57) > 0 else -1
        k = (special or {}).get(i)
        if k:
            f = k(x, y, s * (1 + (y - cy) / (ry * 9)), fl)
        else:
            f = GIRL(x, y, s * (1 + (y - cy) / (ry * 9)), fl, DRESS[i % 8], KERCH[(i * 3) % 8], arm=[(34, 22), (66, 40)], arm2=[(-34, 22), (-66, 40)])
        items.append((y, f))
    items.sort(key=lambda t: t[0])
    return "".join(f for y, f in items if y < cy), "".join(f for y, f in items if y >= cy)


def p8_rider(fn, x, y, s, flip=1, hcol="#6a3c24", **kw):
    return HORSE(x, y, s, flip, hcol) + fn(x + 8 * s * flip, y - 95 * s, s, flip, sit=True, **kw)


def p8_rot(fig_fn, x, y, s, rot, flip=1, **kw):
    return f'<g transform="rotate({rot} {x} {y})">{fig_fn(x, y, s, flip, **kw)}</g>'


def p8_floorsit(fn, x, y, s, flip=1, **kw):
    cid = p8_id()
    clip = f'<defs><clipPath id="{cid}"><rect x="0" y="0" width="{W}" height="{y+6:.0f}"/></clipPath></defs>'
    fig = fn(x, y + 90 * s, s, flip, sit=True, **kw)
    return clip + f'<g clip-path="url(#{cid})">{fig}</g>' + ell(x + flip * 94 * s, y - 14 * s, 13 * s, 26 * s, INK)


def p8_trunk(x, y, w, h, col="#6a4426"):
    return (rect(x - w / 2, y - h, w, h, col, 6) + rect(x - w / 2, y - h, w, 14, "#4a2e1a", 4) + rect(x - w / 2 + 16, y - h, 12, h, "#3a2a1c") + rect(x + w / 2 - 28, y - h, 12, h, "#3a2a1c")
            + circ(x, y - h * .5, 8, GOLD))


def p8_bundle(x, y, s=1.0, col="#8a6a4a"):
    return g(ell(0, -34, 62, 38, col) + path("M-60 -34 Q0 -10 60 -34", "none", "#3a2a1c", 6) + line(0, -70, 0, -4, "#3a2a1c", 6) + ell(-14, -52, 20, 10, "#a98a68"), x, y, s)


def p8_dust(x, y, w, o=.35, col="#d8c8a0"):
    return "".join(ell(x + dx * w, y - dy, w * r, w * r * .38, col, op(o)) for dx, dy, r in ((-.5, 6, .4), (0, 20, .5), (.5, 8, .38), (-.9, 22, .3)))


def p8_dunes(y, col, seed, amp=30): return hill(y, col, seed, amp)


def p8_shadow(x, y, rx, o=.3): return ell(x, y, rx, rx * .14, "#000", op(o))


def p8_lantern(x, y):
    return (glow(x, y + 60, 520, "#ffc873", .6) + line(x, 0, x, y, "#2a1a14", 5) + rect(x - 26, y, 52, 64, "#ffd88a", 6) + rect(x - 30, y - 10, 60, 14, "#2a1a14", 4)
            + rect(x - 30, y + 62, 60, 12, "#2a1a14", 4) + line(x, y, x, y + 64, "#b8802a", 3))


# ------------------------------------------------------------------ 141
def p8_141():
    b = wall("#4a3426", "#3c2a1e", "#2e1e16", fy=640)
    b += window(1250, 130, 190, 250, sky=("#0c1230", "#1c2850"), rain=False, garden=False, curtain="#4a2024")
    b += rect(150, 190, 260, 14, "#3a261c") + "".join(rect(190 + 60 * i, 150, 30, 40, c, 4) for i, c in enumerate(("#7a5a3a", "#5a6a4a", "#8a4a3a")))
    b += p8_lantern(800, 140)
    b += LUK(470, 700, 1.05, 1, sit=True, seat="#3a2418", arm=[(60, 0), (135, -40)], arm2=[(40, 40), (95, 20)])
    b += NAZ(800, 700, 1.08, -1, sit=True, seat="#3a2418", arm=[(30, 40), (6, 34)])
    b += COS(1135, 700, 1.0, -1, coat="#5a4030", hat_col="#3a3028", hair="#9a968e", sit=True, seat="#3a2418", beard=("#9a968e", 40), tilt=-7)
    b += table(800, 560, 660, 150, "#8a5a38")
    for x in (620, 760, 960): b += cup(x, 562, 1.3)
    b += path("M846 560 C826 540 828 500 846 488 L876 488 C892 500 892 540 872 560 Z", "#4a6a50") + rect(852, 470, 18, 22, "#4a6a50") + path("M888 508 q22 6 0 30", "none", "#4a6a50", 6)
    b += plate(700, 570, "#b8602c", .8) + glow(800, 520, 400, "#ffc873", .2)
    return svg(b)


# ------------------------------------------------------------------ 142
def p8_142():
    b = p8_night(500, 5, ground=("#40405a", "#1c1a28"))
    b += p8_huts(560, (700, 960, 1250, 1500), .55, lit=(1, 3)) + "".join(tree(x, 570, 150, "#1a1410", ("#2a3a2a", "#34452e", "#1e2e22"), x) for x in (600, 1120, 1580))
    b += glow(1180, 700, 480, "#ff9a3c", .45)
    b += hut(230, 690, 1.25, "#4a4658", "#3a3a30", lit=True) + fence(0, 410, 790, 90, "#5a4a36") + fence(520, 700, 790, 90, "#5a4a36")
    back, front = p8_ring(1170, 700, 300, 44, 8, .56)
    b += back + front
    for x, y in ((960, 720), (1420, 720)): b += p8_torch(x, y, 190, .6)
    b += LUK(470, 790, 1.1, 1)
    b += p8_shadow(470, 792, 70) + p8_over("#0a1030", .12)
    return svg(b)


# ------------------------------------------------------------------ 143
def p8_143():
    b = p8_night(470, 8, ground=("#4a3a3a", "#1c1418"))
    b += p8_huts(560, (150, 520, 1080, 1450), .75, lit=(0, 2)) + "".join(tree(x, 570, 190, "#1a1410", ("#2a3a2a", "#34452e", "#1e2e22"), x) for x in (330, 800, 1280))
    b += glow(800, 740, 760, "#ff8a2a", .45)
    back, front = p8_ring(800, 740, 330, 62, 10, .9, {2: lambda x, y, s, f: MAR(x, y, s, f, arm=[(34, 22), (66, 40)], arm2=[(-34, 22), (-66, 40)]),
                                                     3: lambda x, y, s, f: UST(x, y, s, f, arm=[(34, 22), (66, 40)], arm2=[(-34, 22), (-66, 40)])})
    b += back + campfire(800, 745, 1.5) + front
    b += BEL(150, 840, 1.0, 1) + OLEN(300, 850, 1.0, 1, mode="army")
    b += p8_torch(470, 800, 300) + p8_torch(1250, 800, 300)
    b += glow(800, 560, 640, "#ff9a3c", .22)
    return svg(b)


# ------------------------------------------------------------------ 144
def p8_144():
    b = p8_night(430, 13, ground=("#3a3040", "#1a1418"))
    b += p8_huts(520, (200, 700, 1200), .8, lit=(1,)) + glow(800, 640, 900, "#ff9a3c", .3)
    back, front = p8_ring(800, 650, 650, 14, 9, .75)
    b += back + front
    b += p8_torch(300, 700, 380) + p8_torch(1330, 700, 380) + rect(0, 700, W, 200, "#1c1418", 0, op(.0))
    b += p8_rot(LUK, 560, 880, 1.35, 7, 1, arm=[(60, 20), (125, 12)])
    b += MAR(1060, 880, 1.45, -1, tilt=-8)
    b += glow(1050, 450, 230, "#ffb060", .35) + glow(760, 430, 220, "#ffb060", .3)
    return svg(b)


# ------------------------------------------------------------------ 145
def p8_145():
    b = p8_night(480, 21, ground=("#3a3446", "#17141e"))
    b += p8_huts(560, (240, 1000, 1400), .7, lit=(0,)) + glow(600, 700, 700, "#ff9a3c", .35)
    back, front = p8_ring(640, 720, 200, 36, 6, .82)
    b += back + front
    b += p8_torch(930, 760, 330, .5) + p8_torch(60, 760, 330, .5)
    b += LUK(330, 830, 1.1, 1, arm=[(50, 5), (100, -20)], arm2=[(-46, 8), (-94, -24)])
    b += MAR(1080, 850, 1.1, -1, arm=[(32, -6), (58, -52)], arm2=[(-4, 44), (-30, 90)]) + UST(1270, 840, 1.0, 1)
    b += p8_hshade(900, 1600, "#05061a", 0, .8)
    return svg(b)


# ------------------------------------------------------------------ 146
def p8_146():
    b = vgrad(0, 0, W, 560, "#0c1432", "#243a6a", "#6a5a6a") + stars(31, 70, 360)
    b += p8_range(520, 31, "#1f2e54", "#17224a", "#4a5a84") + vgrad(0, 520, W, 380, "#2a2a3a", "#16141e")
    b += glow(1220, 520, 380, "#ffcf70", .55) + circ(1220, 505, 64, "#f6c860") + rect(0, 520, W, 40, "#2a2e48") + path("M-20 520 Q400 500 800 520 T1620 515 L1620 560 L-20 560 Z", "#222640")
    b += "".join(ell(300 + 330 * i, 545 + 18 * (i % 2), 420, 20, "#c8d0e0", op(.18)) for i in range(5))
    b += path("M300 900 L700 560 L1000 560 L1500 900 Z", "#3a3844") + path("M520 900 L760 600 L960 600 L1180 900 Z", "#4a4650", "none", 0, op(.5))
    b += p8_huts(610, (140, 560), .85, wall_="#262432", roof="#1c1c24") + fence(20, 900, 640, 70, "#1e1a1c") + tree(1380, 640, 210, "#120e10", ("#1a2a22", "#223428", "#16221c"), 4)
    b += "".join(ell(200 + 380 * i, 700, 320, 24, "#aab8d0", op(.12)) for i in range(4))
    b += OLEN(520, 790, .85, 1, mode="army") + MAR(800, 780, .8, 1) + UST(890, 790, .8, 1)
    b += glow(805, 560, 70, "#e8e8ff", .45) + glow(895, 570, 60, "#e8e8ff", .35)
    b += p8_over("#0a1030", .14)
    return svg(b)


# ------------------------------------------------------------------ 147
def p8_147():
    b = vgrad(0, 0, W, 520, "#0a1234", "#233a68") + stars(41, 90, 300) + moon(280, 190, 56)
    b += p8_range(500, 41, "#1f2e54", "#17224a", "#5a6a94") + hill(520, "#26304c", 7, 14) + hill(560, "#1c2438", 9, 10) + vgrad(0, 570, W, 330, "#303448", "#16151e")
    b += "".join(ell(300 + 400 * i, 548, 300, 18, "#b8c4dc", op(.14)) for i in range(4))
    b += hut(1330, 650, 1.1, "#3a3848", "#2a2a2c") + tree(1530, 660, 210, "#120e10", ("#1a2a22", "#223428", "#16221c"), 5)
    b += fence(0, 940, 700, 90, "#2e2a30") + fence(1060, 1180, 700, 90, "#2e2a30")
    b += rect(940, 560, 14, 150, "#2a2428") + rect(1046, 560, 14, 150, "#2a2428") + rect(940, 568, 120, 10, "#2a2428") + rect(940, 680, 120, 10, "#2a2428")
    b += rect(954, 580, 92, 110, "#1a1620", 0, op(.8))
    b += UST(240, 690, .45, 1, dress="#1a1a2e")
    b += OLEN(700, 800, 1.1, 1, mode="home", coat="#3a4056") + MAR(1010, 790, 1.1, -1)
    b += glow(1010, 480, 130, "#e8e8ff", .35) + p8_shadow(700, 802, 90) + p8_shadow(1010, 794, 90)
    b += p8_over("#0a1030", .12)
    return svg(b)


# ------------------------------------------------------------------ 148
def p8_148():
    b = vgrad(0, 0, W, 520, "#8a8aa0", "#d8b8a0", "#f0d8b0") + p8_range(450, 52, "#a8a8bc", "#8c8ca8", "#eee6e6")
    b += vgrad(0, 500, W, 400, "#c8b890", "#a89870") + p8_huts(560, (800, 1180, 1500), .75, wall_="#c8b896", roof="#8a7a3a")
    b += tree(960, 570, 190, "#2a1c14", ("#4a5a38", "#5a6a40", "#3a4a2c"), 3)
    # the cabin with Olenin in the doorway
    b += rect(-10, 250, 590, 540, "#cdbd96") + path("M-20 260 L40 120 L540 120 L610 260 Z", "#a8923c") + "".join(line(-10 + k * 62, 250, 30 + k * 62, 130, "#8a762c", 3, op(.5)) for k in range(9))
    b += rect(40, 500, 80, 90, "#3c3640") + rect(440, 360, 90, 80, "#3c3640") + rect(150, 460, 250, 330, "#3a261c") + rect(160, 470, 230, 320, "#241812")
    b += rect(140, 450, 270, 16, "#6a4a2c") + rect(130, 780, 290, 22, "#7a6a4a")
    b += OLEN(275, 790, .98, 1, mode="home", coat="#e0d8c6", arm=[(20, 60), (32, 108)])
    b += rect(-10, 790, 590, 120, "#b8a880", 0, op(.0))
    b += ell(900, 840, 800, 70, "#c0aa80", op(.0))
    # riders
    for x, y, fn, hc, kw in ((1340, 790, ILY, "#4a3a2a", {}), (1040, 815, LUK, "#2a2420", {"tilt": -6}), (800, 780, COS, "#7a5030", {}), (660, 835, COS, "#4a3020", {"coat": "#5a4a3a"})):
        b += p8_dust(x - 180, y, 140, .45) + p8_rider(fn, x, y, .85, 1, hc, **kw)
    b += p8_over("#e8c8a0", .1)
    return svg(b)


# ------------------------------------------------------------------ 149
def p8_149():
    b = vgrad(0, 0, W, 520, "#6a5a8e", "#e090a0", "#f6d0a0") + glow(1050, 500, 520, "#ffd890", .6) + circ(1050, 505, 44, "#fff0c0")
    b += ell(300, 120, 380, 28, "#e8a8b8", op(.5)) + ell(1100, 200, 460, 22, "#f2b8b0", op(.5)) + ell(700, 60, 320, 16, "#a888b0", op(.6))
    b += vgrad(0, 500, W, 400, "#b8a876", "#8a7a48") + rect(0, 498, W, 8, "#c8b080", 0, op(.6))
    for x in (250, 330, 560, 760, 1200):
        b += path(f"M{x-22} 502 L{x} 480 L{x+22} 502 Z", "#3a2a22") + path(f"M{x} 480 q-14 -50 10 -90", "none", "#d8c0b0", 5, op(.5))
    b += "".join(ell(x, y, w_, 14, "#6a7a44") + reeds(x, x - w_, x + w_, y, 16, "#7a8a4a", 22, 50) for x, y, w_ in ((420, 570, 90), (950, 600, 130), (1350, 560, 80), (200, 640, 120)))
    b += tufts(9, 520, 880, 60, "#8a7a44") + tufts(10, 700, 880, 30, "#6a5a34")
    for i, (x, y) in enumerate(((520, 596), (630, 612), (740, 602), (850, 620), (960, 606), (1070, 624))):
        b += p8_shadow(x, y + 2, 34, .25) + (p8_rider(OLEN if i == 5 else COS, x, y, .34, 1, "#6a3c24", **({"mode": "cossack"} if i == 5 else {})))
    b += p8_over("#f0a090", .06)
    return svg(b)


# ------------------------------------------------------------------ 150
def p8_150():
    b = vgrad(0, 0, W, 520, "#8a8aa8", "#e8b890", "#f8dca0") + glow(160, 480, 620, "#ffc070", .6) + circ(160, 484, 56, "#ffe4a8")
    b += p8_dunes(520, "#c8aa78", 3, 22) + p8_dunes(580, "#b89a68", 5, 26) + p8_dunes(650, "#a88a5a", 8, 20) + vgrad(0, 700, W, 200, "#b49866", "#8a7048")
    b += tufts(12, 620, 880, 40, "#7a6a3a")
    for x, y, fn, hc, kw in ((330, 740, ILY, "#5a4a3a", {}), (600, 760, OLEN, "#7a3a1e", {"mode": "cossack"}), (850, 735, COS, "#4a3020", {}), (1090, 765, COS, "#6a5038", {"coat": "#5a4a3a"}), (1340, 745, LUK, "#2a2420", {})):
        b += p8_dust(x - 150, y, 130, .4) + p8_shadow(x, y + 3, 150, .25)
        b += line(x - 60, y - 170, x + 70, y - 300, "#3a3028", 8) + line(x - 20, y - 210, x - 12, y - 218, "#8a7a5a", 6) + line(x + 20, y - 250, x + 28, y - 258, "#8a7a5a", 6)
        b += p8_rider(fn, x, y, .8, 1, hc, **kw)
    b += p8_over("#ffb878", .07)
    return svg(b)


# ------------------------------------------------------------------ 151
def p8_151():
    b = vgrad(0, 0, W, 520, "#7a8aa4", "#b0bcc8", "#d8d8d0")
    b += ell(400, 120, 420, 20, "#c8d0da", op(.6)) + ell(1200, 220, 380, 16, "#c8d0da", op(.5))
    b += p8_dunes(500, "#b0a07a", 4, 18) + p8_dunes(550, "#b8a67e", 6, 20) + vgrad(0, 600, W, 300, "#bca880", "#9a8660") + p8_dunes(610, "#a8946a", 13, 14)
    b += ell(1390, 500, 38, 20, "#f4f2ee", op(.9)) + ell(1370, 478, 26, 18, "#f4f2ee", op(.8)) + ell(1400, 470, 20, 14, "#e8e8e8", op(.6))
    b += tufts(15, 640, 880, 40, "#7a6a3a")
    for x, y, fn, hc, kw in ((470, 700, ILY, "#5a4a3a", {"arm": [(26, -10), (46, -52)]}), (640, 720, OLEN, "#7a3a1e", {"mode": "cossack", "arm": [(20, -40), (34, -78)]}), (780, 700, COS, "#4a3020", {}),
                             (900, 725, COS, "#6a5038", {"coat": "#5a4a3a"}), (1010, 705, LUK, "#2a2420", {})):
        b += p8_shadow(x, y + 3, 90, .25) + p8_rider(fn, x, y, .5, 1, hc, **kw)
    return svg(b)


# ------------------------------------------------------------------ 152
def p8_152():
    b = vgrad(0, 0, W, 470, "#8aa0b8", "#d8dccc") + p8_dunes(470, "#c0aa80", 7, 14) + vgrad(0, 480, W, 420, "#c8b488", "#a08a60")
    b += path("M1130 500 Q1230 450 1330 500 Z", "#b8a276") + ell(1232, 450, 30, 16, "#f4f2ee", op(.9)) + ell(1245, 428, 20, 14, "#f0f0ee", op(.7))
    b += tufts(22, 520, 880, 70, "#7a6a3a")
    b += p8_rot(COS, 120, 640, .95, 90, 1, coat="#6a4a34", arm=[(30, 40), (70, 60)]) + line(300, 640, 520, 620, "#2a2018", 8)
    b += path("M20 900 L40 700 Q80 650 200 664 Q380 640 520 690 Q640 740 700 900 Z", "#d8c496") + path("M200 664 Q380 640 520 690 Q440 700 360 690 Q280 676 200 664 Z", "#e8d8aa", "none", 0, op(.7))
    b += tufts(23, 700, 880, 14, "#7a6a3a")
    b += COS(780, 760, .95, 1, coat="#5a4a3a", hat_col="#3a3028", hair="#8a867e", beard=("#8a867e", 36), arm=[(50, 0), (110, -20)])
    b += p8_rot(LUK, 1150, 830, 1.0, -24, -1) + p8_rot(OLEN, 1360, 850, 1.0, -22, -1, mode="cossack")
    b += p8_shadow(780, 764, 90, .3)
    return svg(b)


# ------------------------------------------------------------------ 153
def p8_153():
    b = vgrad(0, 0, W, 420, "#b0b8c0", "#ece0c0") + glow(900, 420, 800, "#fff0c0", .35)
    b += p8_dunes(400, "#cdb98a", 2, 20) + p8_dunes(450, "#c4ae80", 4, 22)
    b += path("M820 545 Q1000 450 1200 446 Q1450 436 1640 480 L1640 545 Z", "#a89a68")
    b += ell(1180, 560, 330, 50, "#5a6a44") + reeds(3, 900, 1450, 560, 40, "#7a8a4a", 20, 50) + ell(1180, 560, 200, 26, "#4a5a50", op(.6))
    for k in range(8): b += COS(1200 + k * 17, 478 + (k % 3) * 3 + (6 if k % 2 else 0), .14, -1 if k % 2 else 1, coat="#3a3028")
    b += p8_dunes(560, "#bca678", 6, 24) + vgrad(0, 640, W, 260, "#b8a272", "#8e7a52") + p8_dunes(650, "#a89464", 9, 22)
    b += tufts(33, 640, 880, 50, "#7a6a3a")
    for k in range(5): b += COS(300 + k * 56, 700 + (k % 2) * 8, .32, 1, coat=("#5a4a3a" if k % 2 else "#4a3a2c"))
    # hay cart load
    b += p8_shadow(400, 760, 260, .3) + ell(430, 700, 190, 80, "#d4b658") + ell(380, 690, 150, 90, "#c8aa4c") + path("M250 700 Q300 600 450 610", "none", "#e4cc78", 8, op(.7))
    b += rect(250, 748, 360, 14, "#5a3c22") + circ(310, 770, 40, "none", 'stroke="#4a2e1c" stroke-width="10"') + circ(540, 770, 40, "none", 'stroke="#4a2e1c" stroke-width="10"')
    b += p8_over("#fff4d0", .12) + "".join(ell(200 + 300 * i, 600, 260, 8, "#fff", op(.08)) for i in range(6))
    return svg(b)


# ------------------------------------------------------------------ 154
def p8_154():
    b = vgrad(0, 0, W, 480, "#9aa0b8", "#d8c8c0", "#ecdcb0") + ell(700, 190, 600, 24, "#f0e4d4", op(.5))
    b += p8_dunes(480, "#b4a888", 3, 14) + vgrad(0, 500, W, 400, "#b8a888", "#8a7a5c") + p8_dunes(520, "#a89c7c", 6, 12)
    b += tufts(41, 540, 880, 50, "#7a6a3a")
    # mounds under burkas, right
    for x, y, w_, h_ in ((1220, 700, 130, 36), (1370, 730, 150, 40), (1130, 770, 120, 30), (1290, 800, 150, 38)):
        b += p8_shadow(x, y + 4, w_ * 1.1, .3) + path(f"M{x-w_} {y} Q{x-w_*.5} {y-h_*1.8} {x} {y-h_} Q{x+w_*.6} {y-h_*1.6} {x+w_} {y} Z", "#6a6a70") + path(f"M{x-w_*.4} {y-h_*.9} Q{x} {y-h_*1.5} {x+w_*.4} {y-h_*.9}", "none", "#85858c", 5)
    for x, y, c in ((1180, 650, "#4a3a2c"), (1330, 660, "#5a4a3a"), (1450, 700, "#3a3028"), (1040, 700, "#4a3a2c")):
        b += COS(x, y, .5, -1, coat=c)
    # arba with hay
    b += p8_shadow(700, 790, 280, .3) + path("M470 760 L930 760 L910 640 L490 640 Z", "#6a4a2c") + ell(700, 650, 250, 50, "#d4b658") + ell(700, 630, 200, 30, "#c8aa4c")
    b += circ(560, 790, 62, "none", 'stroke="#4a2e1c" stroke-width="12"') + circ(850, 790, 62, "none", 'stroke="#4a2e1c" stroke-width="12"') + line(560, 790, 850, 790, "#4a2e1c", 8)
    b += path("M540 622 Q560 566 640 580 Q760 560 860 590 Q890 610 870 630 Q700 650 540 622 Z", "#7a7a80") + path("M580 600 Q700 585 840 606", "none", "#8e8e96", 5) + circ(560, 604, 28, "#4a4a52")
    b += COS(430, 840, .5, 1, coat="#5a4a3a", arm=[(30, 40), (60, 70)]) + COS(960, 850, .5, -1, coat="#4a3a2c", arm=[(30, 30), (56, 60)])
    b += p8_rider(OLEN, 180, 800, .5, 1, "#6a3c24", mode="cossack")
    b += p8_over("#e8d8c8", .08)
    return svg(b)


# ------------------------------------------------------------------ 155
def p8_155():
    b = vgrad(0, 0, W, 560, "#141c44", "#3a4a80", "#c08868") + stars(55, 60, 300)
    b += p8_range(520, 55, "#4a5a84", "#34426a", "#9aa4c0") + vgrad(0, 540, W, 360, "#4a4a58", "#1e1c28")
    b += hut(1300, 650, 1.35, "#5a5668", "#3a3a34", lit=True, stilts=True) + glow(1300, 460, 220, "#ffc873", .45)
    b += fence(0, 1000, 720, 90, "#3a3030") + rect(990, 560, 14, 170, "#2a2024") + rect(1120, 560, 14, 170, "#2a2024") + rect(990, 580, 144, 10, "#2a2024")
    b += tree(180, 730, 230, "#140e0e", ("#1c2c22", "#24382a", "#18241c"), 6)
    b += OLEN(520, 810, 1.15, 1, mode="home", coat="#3a4056", arm=[(44, 40), (86, 56)], arm2=[(30, 50), (70, 76)], tilt=-4)
    b += MAR(940, 800, 1.15, -1, arm=[(34, -4), (60, -46)], arm2=[(-4, 50), (-8, 96)], tilt=-5)
    b += glow(930, 460, 150, "#ffd8a0", .25) + p8_shadow(520, 812, 90) + p8_shadow(940, 802, 90)
    b += p8_over("#0a1030", .1)
    return svg(b)


# ------------------------------------------------------------------ rooms 156-159
def p8_room(col="#4a3a2c", fy=660, door=None):
    b = wall(col, "#3a2c20", "#3a2a1e", fy=fy)
    b += rect(60, 100, 20, 560, "#2a1c14") + rect(1520, 100, 20, 560, "#2a1c14")
    return b


def p8_156():
    b = p8_room()
    b += p8_trunk(1000, 700, 220, 110) + lamp(1000, 590, 1.0) + p8_trunk(180, 730, 260, 150, "#5a3a22") + p8_trunk(1450, 740, 200, 130)
    b += p8_bundle(470, 790, 1.1) + p8_bundle(1290, 800, .9, "#6a5a4a")
    b += p8_rot(VAN, 330, 810, 1.0, 24, 1, arm=[(46, 60), (70, 124)], arm2=[(30, 70), (56, 134)])
    b += p8_floorsit(ERO, 760, 780, 1.05, 1, arm=[(40, 30), (74, -26)], arm2=[(10, 60), (40, 96)], tilt=4)
    b += cup(838, 628, 1.15)
    b += OLEN(1160, 820, 1.05, -1, mode="army", coat="#4a4a3a", arm=[(20, 60), (34, 112)])
    b += glow(1000, 500, 600, "#ffc873", .25)
    return svg(b)


def p8_157():
    b = wall("#3e2e22", "#32241a", "#2a1c14", fy=680)
    b += p8_trunk(1000, 800, 330, 130) + p8_trunk(160, 790, 300, 170, "#5a3a22")
    b += lamp(1130, 670, 1.1) + glow(800, 520, 800, "#ffc873", .22)
    b += g(VAN(0, 0, 1.0, -1, arm=[(26, 70), (40, 110)]) + cup(46, -140, 1.2), 1440, 700, .85, 1, op(.55))
    b += p8_floorsit(ERO, 520, 830, 1.5, 1, arm=[(46, 30), (90, -20)], arm2=[(-20, 70), (-60, 126)], tilt=-5)
    b += OLEN(990, 800, 1.35, -1, mode="army", coat="#4a4a3a", sit=True, arm=[(30, 80), (70, 120)], arm2=[(20, 80), (60, 122)], tilt=-20)
    b += p8_over("#0a0408", .15)
    return svg(b)


def p8_158():
    b = wall("#4a3a2c", "#3a2c20", "#3a2a1e", fy=680)
    b += rect(1240, 150, 280, 540, "#2a1a14") + vgrad(1256, 166, 248, 524, "#b8cfe4", "#f0d8c0") + rect(1240, 130, 280, 24, "#3a261c")
    b += rect(1256, 170, 20, 520, "#6a5a48", 0, op(.4)) + "".join(ell(1300 + 60 * i, 640, 40, 6, "#fff", op(.3)) for i in range(3))
    b += p8_trunk(800, 740, 240, 120) + lamp(800, 630, 1.05) + p8_trunk(150, 760, 250, 150, "#5a3a22")
    b += p8_floorsit(ERO, 470, 790, 1.2, 1, arm=[(20, 70), (50, 110)], arm2=[(0, 70), (30, 112)], tilt=-10)
    b += rect(616, 740, 26, 50, "#3a6a42", 4) + rect(623, 714, 12, 30, "#3a6a42") + rect(616, 756, 26, 14, "#7a5a28")
    b += OLEN(1330, 790, 1.15, -1, mode="army", coat="#4a4a3a", arm=[(20, 60), (34, 112)])
    b += glow(1380, 500, 400, "#f0e0d0", .2) + glow(800, 520, 500, "#ffc873", .25)
    return svg(b)


def p8_159():
    b = rect(0, 0, W, 660, "#3a2a1e") + "".join(rect(x, 0, 6, 660, "#2a1c14") for x in range(0, W, 110)) + rect(0, 590, W, 70, "#00000040")
    b += vgrad(0, 660, W, 240, "#4a3220", "#1c120e") + "".join(line(800 + (x - 800) * .55, 660, x, H, "#000", 3, op(.28)) for x in range(-600, 2300, 130))
    b += rect(990, 180, 290, 490, "#2a1a14") + vgrad(1004, 194, 262, 476, "#c8d8e8", "#f6e4c8") + rect(1130, 194, 8, 476, "#6a5a48", 0, op(.5))
    b += path("M1004 670 L1266 670 L1500 900 L760 900 Z", "#f6e0b8", "none", 0, op(.3)) + glow(1135, 480, 520, "#fff0d0", .35)
    b += p8_trunk(180, 740, 260, 150, "#5a3a22") + p8_bundle(1450, 800, .9)
    b += p8_floorsit(ERO, 520, 800, 1.3, 1, arm=[(30, 60), (70, 108)], arm2=[(10, 64), (46, 110)], tilt=14)
    b += OLEN(920, 810, 1.1, 1, mode="army", coat="#4a4a3a", arm=[(40, 0), (88, -30)])
    b += p8_shadow(900, 812, 90)
    return svg(b)


# ------------------------------------------------------------------ 160
def p8_160():
    b = vgrad(0, 0, W, 520, "#8ab4dc", "#d8e6f0", "#f6e6d0") + p8_range(470, 61, "#aac0da", "#8aa4c4", "#ffffff")
    b += vgrad(0, 470, W, 430, "#bcb494", "#8e8468") + tufts(61, 560, 880, 40, "#7a7048")
    b += p8_huts(540, (1130, 1640), .8, wall_="#d0c4a0", roof="#a8923c") + tree(980, 560, 200, "#2a1c14", ("#5a6a3a", "#6a7a44", "#4a5a30"), 7)
    b += hut(1380, 570, .75, "#d0c4a0", "#a8923c", stilts=True) + MAR(1345, 520, .38, 1)
    b += fence(0, 120, 720, 90, "#6a5a40") + rect(120, 560, 16, 170, "#4a3a2c") + rect(340, 560, 16, 170, "#4a3a2c") + rect(120, 580, 236, 10, "#4a3a2c")
    b += p8_shadow(650, 800, 450, .15)
    b += HORSE(960, 790, .8, 1, "#3a2a22")
    b += HORSE(820, 770, .76, 1, "#6a4a30") + HORSE(690, 790, .8, 1, "#8a5a38")
    # cart
    b += rect(250, 686, 340, 24, "#5a3a22") + rect(250, 630, 340, 56, "#7a5a36") + rect(230, 600, 30, 100, "#5a3a22") + circ(320, 750, 52, "none", 'stroke="#3a2418" stroke-width="12"') + circ(540, 750, 52, "none", 'stroke="#3a2418" stroke-width="12"') + circ(320, 750, 6, "#3a2418") + circ(540, 750, 6, "#3a2418")
    b += line(590, 650, 700, 690, "#3a2418", 8) + path("M610 660 Q660 700 700 700", "none", "#2a1c14", 3)
    b += OLEN(380, 702, .85, 1, mode="army", sit=True, coat="#4a4a3a") + VAN(520, 702, .8, 1, sit=True, arm=[(50, 50), (110, 82)])
    b += ERO(1190, 800, 1.0, -1, arm=[(46, 30), (92, -2)], arm2=[(30, 50), (80, 30)])
    b += p8_over("#e8e0f0", .05)
    return svg(b)


PICS = {
    "141_ergushov_nazarka_lukashka_tale": p8_141,
    "142_autumn_night_square_dance": p8_142,
    "143_round_dance_circle_song": p8_143,
    "144_lukashka_whispers_maryanka": p8_144,
    "145_maryanka_leaves_dance": p8_145,
    "146_three_walk_dark_street_moon": p8_146,
    "147_olenin_proposes_gate_night": p8_147,
    "148_olenin_morning_cossacks_ride_past": p8_148,
    "149_steppe_sunrise_riders": p8_149,
    "150_cossacks_ride_silent_cornet": p8_150,
    "151_shot_far_riders_halt": p8_151,
    "152_sand_mound_gurka": p8_152,
    "153_hay_load_abreks_song_wide": p8_153,
    "154_aftermath_sandhills_covered": p8_154,
    "155_maryanka_rejects_olenin_gate": p8_155,
    "156_eroshka_farewell_drinks": p8_156,
    "157_eroshka_bullet_story_close": p8_157,
    "158_olenin_asks_about_lukashka": p8_158,
    "159_eroshka_sits_floor_farewell": p8_159,
    "160_troika_departs_yard_maryanka_bows": p8_160,
}

#!/usr/bin/env python3
"""Painter D for The Sealed Angel: chapters 12-16 (engineer's room, thaw and ice on the Dnieper, the swap in the hut, the chain, the vigil, the dawn in the inn)."""
import math
from artlib import *
from artlib import _id
from scenery import *
from heroes import *

DARKW = "#1a1418"


# ------------------------------------------------------------------ helpers (this module)
def angel_icon(x, y, w=120, rot=0, seal=True, frame=True):
    """The sealed Angel icon on a board: gold ground, deep red border, winged guardian with fair curls, white wings with azure undersides, cross in the right hand,
    a flaming sword in the left. Centre (x, y), width w (height 1.38 w)."""
    s = w / 100.0
    b = rect(-50, -69, 100, 138, "#6e1c20", 3) + rect(-43, -62, 86, 124, "#d2a24a", 2) + rect(-43, -62, 86, 124, "none", 0, 'stroke="#f0cc78" stroke-width="2"')
    b += circ(0, -26, 22, "#f0cc78") + circ(0, -26, 22, "none", 'stroke="#a8782c" stroke-width="2"')
    # wings: azure underside, white top
    b += path("M-8 -14 C-34 -40 -46 -8 -40 34 C-30 22 -20 14 -8 14 Z", "#4a78b0") + path("M8 -14 C34 -40 46 -8 40 34 C30 22 20 14 8 14 Z", "#4a78b0")
    b += path("M-8 -20 C-30 -50 -44 -22 -38 14 C-28 6 -18 0 -8 2 Z", "#f4f1e8") + path("M8 -20 C30 -50 44 -22 38 14 C28 6 18 0 8 2 Z", "#f4f1e8")
    # robe
    b += path("M-14 -4 L14 -4 L22 56 L-22 56 Z", "#b53a34") + path("M-14 -4 L0 14 L14 -4 Z", "#f4f1e8") + rect(-22, 44, 44, 5, "#d2a24a")
    # head, curls
    b += ell(0, -26, 8, 10, "#e8c4a0") + path("M-10 -30 C-14 -42 14 -42 10 -30 C14 -22 12 -14 8 -12 C10 -22 6 -34 0 -34 C-6 -34 -10 -22 -8 -12 C-12 -14 -14 -22 -10 -30 Z", "#e2b45c")
    b += circ(-3, -26, 1, INK) + circ(3, -26, 1, INK)
    # cross (right hand = viewer's left) and sword of fire (left hand)
    b += rect(-30, -12, 3, 46, "#3a2a1c") + rect(-36, -6, 15, 3, "#3a2a1c") + path("M-26 -12 L-22 4", "none", "#3a2a1c", 2)
    b += path("M30 40 L30 -22 L33 -22 L33 40 Z", "#d8d4cc") + path("M30 -22 C26 -34 34 -34 33 -46 C40 -34 36 -26 33 -22 Z", "#ff8a28") + rect(24, 38, 15, 3, "#8a6a28")
    b += line(-12, 6, -26, 2, "#e8c4a0", 4) + line(12, 6, 30, 12, "#e8c4a0", 4)
    if seal:
        b += path("M-43 -62 L43 -62 L43 -52 L-43 -52 Z", "#8a1c1c", e=op(.0))
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot}) scale({s:.3f})">{b}</g>'


def lantern(x, y, s=1.0, halo=360, col="#ffcf80", o=.55):
    b = glow(x, y, halo * s, col, o)
    b += g(rect(-3, -50, 6, 10, "#2a2018") + path("M-14 -40 L14 -40 L10 0 L-10 0 Z", "#ffe6a0") + rect(-16, -44, 32, 6, "#2a2018") + rect(-12, 0, 24, 5, "#2a2018") + line(-14, -40, -10, 0, "#2a2018", 2) + line(14, -40, 10, 0, "#2a2018", 2), x, y + 8, s)
    return b


def ice_floe(x, y, w, h, seed=1, top="#d4dde2", side="#8798a4"):
    r = R(seed)
    n = 7
    pts = []
    for i in range(n):
        a = i / n * 2 * math.pi
        k = r.uniform(.78, 1.08)
        pts.append((x + math.cos(a) * w / 2 * k, y + math.sin(a) * h / 2 * k))
    d = "M" + " L".join(f"{a:.0f} {b:.0f}" for a, b in pts) + " Z"
    lip = "M" + " L".join(f"{a:.0f} {b + h * .22:.0f}" for a, b in pts) + " Z"
    return path(lip, side) + path(d, top) + path(f"M{x-w*.25:.0f} {y-h*.1:.0f} l{w*.3:.0f} {h*.08:.0f}", "none", "#f4f8fa", 3, op(.7))


def floes(seed, n, x0, x1, y0, y1, wmin=60, wmax=190, top="#d4dde2", side="#8798a4"):
    r = R(seed)
    out = ""
    items = sorted(((r.uniform(y0, y1)), r.uniform(x0, x1), r.uniform(wmin, wmax)) for _ in range(n))
    for i, (y, x, w) in enumerate(items):
        k = (y - y0) / max(1, (y1 - y0))
        ww = w * (.5 + .7 * k)
        out += ice_floe(x, y, ww, ww * .24, seed * 10 + i, top, side)
    return out


def chain_link(x1, y1, x2, y2, sag, w=12, col="#2a2a30", hi="#6a6e78"):
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2 + sag * 2
    d = f"M{x1:.0f} {y1:.0f} Q{mx:.0f} {my:.0f} {x2:.0f} {y2:.0f}"
    return path(d, "none", col, w) + path(d, "none", hi, w * .5, 'stroke-dasharray="%d %d"' % (w * .9, w * 1.1))


def pier(x, ybase, ytop, w=84, col="#76767a", dark="#4a4a50", cap="#9a9a9c"):
    b = path(f"M{x-w/2-8:.0f} {ybase} L{x-w/2+4:.0f} {ytop+30:.0f} L{x+w/2-4:.0f} {ytop+30:.0f} L{x+w/2+8:.0f} {ybase} Z", col)
    b += path(f"M{x+w*.1:.0f} {ybase} L{x+w*.1:.0f} {ytop+30:.0f} L{x+w/2-4:.0f} {ytop+30:.0f} L{x+w/2+8:.0f} {ybase} Z", dark, e=op(.45))
    rows = int((ybase - ytop) / 34)
    for i in range(rows):
        yy = ytop + 30 + i * 34
        b += line(x - w / 2 - 4, yy, x + w / 2 + 4, yy, "#4a4a48", 2, op(.5))
    b += rect(x - w / 2 - 6, ytop + 14, w + 12, 20, cap) + rect(x - w / 2 + 6, ytop, w - 12, 18, cap)
    return b


def bridge_works(xs, ybase, ytop, left=(-20, None), right=(1620, None), sag=70, w=84, chain_w=12, droop=0):
    """Seven stone piers in a row with iron chains slung from top to top and down to the banks; no deck."""
    b = ""
    for x in xs:
        b += pier(x, ybase, ytop, w)
    tops = [(x, ytop + 10 + droop) for x in xs]
    pts = [(left[0], left[1] if left[1] else ytop + 40)] + tops + [(right[0], right[1] if right[1] else ytop + 40)]
    for (a, c), (d, e) in zip(pts[:-1], pts[1:]):
        b += chain_link(a, c, d, e, sag * .5, chain_w)
        b += chain_link(a, c + 22, d, e + 22, sag * .5, chain_w * .8)
    return b


def snow_hut(x, y, s=1.0, lit=True, wall_="#5a4028", flip=1):
    """A low log hut of the masons with a snowy roof and a small window."""
    b = rect(-130, -96, 260, 96, wall_)
    for i in range(5):
        b += line(-130, -86 + i * 19, 130, -86 + i * 19, "#00000030", 3)
    b += path("M-150 -92 L0 -160 L150 -92 Z", "#3a2a20") + path("M-150 -92 L0 -160 L150 -92 L130 -98 L0 -148 L-130 -98 Z", "#e8eef2")
    b += rect(30, -78, 54, 44, "#ffc873" if lit else "#2a2630") + line(57, -78, 57, -34, "#2a1a14", 4) + line(30, -56, 84, -56, "#2a1a14", 4)
    b += rect(-72, -76, 38, 76, "#2a1c14") + rect(-84, -100, 20, 16, "#3a2a20")
    return g(b, x, y, s, flip)


def log_wall(y0, y1, c1="#5a3e28", c2="#6a4a30", seed=1):
    out = rect(0, y0, W, y1 - y0, c1)
    r = R(seed)
    yy = y0
    i = 0
    while yy < y1:
        h = 46
        out += rect(0, yy, W, h - 4, c2 if i % 2 else c1) + line(0, yy + h - 2, W, yy + h - 2, "#00000050", 4)
        for _ in range(3):
            xx = r.uniform(0, W)
            out += line(xx, yy + 8, xx + r.uniform(60, 160), yy + 10, "#00000018", 3)
        yy += h
        i += 1
    return out


def stove(x, y, w=300, h=330, col="#e8e0cc"):
    """A Russian stove of whitewashed clay: (x, y) = bottom left; with a dark mouth and a ledge."""
    b = rect(x, y - h, w, h, col) + rect(x - 14, y - h - 12, w + 28, 18, "#cfc6ae") + path(f"M{x+w*.2:.0f} {y-26} L{x+w*.2:.0f} {y-h*.45:.0f} Q{x+w*.5:.0f} {y-h*.7:.0f} {x+w*.8:.0f} {y-h*.45:.0f} L{x+w*.8:.0f} {y-26} Z", "#1e1410")
    b += glow(x + w * .5, y - h * .25, w * .6, "#ff9a40", .55) + path(f"M{x+w*.3:.0f} {y-26} Q{x+w*.5:.0f} {y-h*.34:.0f} {x+w*.7:.0f} {y-26} Z", "#ff9a30")
    b += rect(x, y - 12, w, 12, "#b6ad96")
    return b


def icon_corner(x, y, s=1.0, lamp_=True):
    """The red corner: a shelf with a small icon and a lamp."""
    b = rect(-60, 0, 120, 10, "#3a2418") + rect(-44, -90, 88, 90, "#8a2a2a", 3) + rect(-36, -82, 72, 74, "#d2a24a", 2) + ell(0, -56, 16, 20, "#e8c4a0") + circ(0, -56, 26, "none", 'stroke="#a8782c" stroke-width="3"')
    if lamp_:
        b += glow(0, -50, 140, "#ff9a60", .35) + circ(48, -40, 6, "#ff7a3a")
    return g(b, x, y, s)


def bench(x, y, w=400, col="#4a3020", legs=True):
    b = rect(x, y - 26, w, 20, col, 4)
    if legs:
        b += rect(x + 14, y - 8, 14, 50, col) + rect(x + w - 28, y - 8, 14, 50, col)
    return b


def church(x, y, s=1.0, wall_="#ece6d6", dome="#d2a24a", lit=False):
    b = rect(-90, -170, 180, 170, wall_) + path("M-100 -170 L0 -230 L100 -170 Z", "#6a8a62") + rect(-20, -300, 40, 80, wall_) + path("M-30 -296 C-30 -350 30 -350 30 -296 Z", dome) + rect(-2, -380, 4, 32, "#8a6a28") + line(-10, -372, 10, -372, "#8a6a28", 3)
    for dx in (-60, 0, 60):
        b += rect(dx - 10, -130, 20, 56, "#ffc873" if lit else "#4a5266", 8)
    return g(b, x, y, s)


def town_row(y, seed=1, x0=700, x1=1560, base="#a8a09a"):
    r = R(seed)
    out = ""
    x = x0
    while x < x1:
        w = r.uniform(70, 130)
        h = r.uniform(50, 110)
        out += rect(x, y - h, w, h, r.choice(["#b8b0a2", "#a8a094", "#c4baa8", "#9a948c"])) + path(f"M{x-6:.0f} {y-h:.0f} L{x+w/2:.0f} {y-h-30:.0f} L{x+w+6:.0f} {y-h:.0f} Z", r.choice(["#7a4a3a", "#5a5a52", "#6a5448"]))
        for k in range(2):
            out += rect(x + 14 + k * (w / 2 - 6), y - h * .6, 14, 18, "#ffd08a" if r.random() < .4 else "#6a6a72")
        x += w + r.uniform(4, 30)
    return out


def people_cluster(items):
    return "".join(items)


def sleeper(x, y, w=170, col="#5a4a40", hair="#3a2a20", flip=1):
    """A person lying under a coat: shoulder bump, head on a bundle, boots at the far end, a darker stripe on the cover."""
    h = ell(0, -20, w / 2, 26, col) + ell(-w * .12, -34, w * .26, 20, col) + ell(0, -8, w / 2 - 6, 10, "#00000030")
    h += rect(w * .12, -30, 6, 30, "#00000025") + rect(w * .26, -32, 6, 30, "#00000020")
    h += ell(-w / 2 + 10, -26, 22, 16, "#d8d0c0") + circ(-w / 2 + 14, -34, 15, "#d2a083") + path(f"M{-w/2-2:.0f} -38 q16 -22 32 -4 l-4 8 q-12 -14 -26 0 Z", hair)
    h += ell(w / 2 + 4, -10, 16, 11, "#1a1214") + ell(w / 2 - 14, -8, 14, 10, "#1a1214")
    return g(h, x, y, 1, flip)


def cap_at(x, y, s=1.0):
    return g(ell(0, 0, 22, 8, "#2a2224") + path("M-18 0 C-14 -16 14 -16 18 0 Z", "#3a3036"), x, y, s)


def scene_window_cut(x, y, w, h, body):
    i = _id()
    return f'<defs><clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#{i})">{body}</g>'


# ------------------------------------------------------------------ pictures
def c12_engineers_room():
    b = wall("#6a5a44", "#74644c", "#4a3020", 640)
    # tall bookcase on the left
    b += rect(40, 80, 360, 570, "#2e1c14", 6)
    r = R(7)
    for row in range(6):
        yy = 96 + row * 92
        b += rect(54, yy + 80, 332, 8, "#4a2c1c")
        x = 60
        while x < 372:
            w = r.uniform(14, 30)
            h = r.uniform(52, 76)
            b += rect(x, yy + 80 - h, w, h, r.choice(["#7a2a2c", "#2c4a5a", "#6a5a34", "#3a3a4a", "#8a6a3a", "#4a5a3a"]), 2)
            x += w + 2
    # window with the road to the monastery (the bishop's house on the horizon)
    sk = ("#c8d4de", "#ece6d6")
    b += window(740, 130, 330, 300, sk, rain=False, garden=False, curtain="#6e2a34")
    b += scene_window_cut(740, 130, 330, 300, rect(740, 330, 330, 100, "#eef2f4") + path("M800 430 L900 335 L930 335 L1020 430 Z", "#bba98a") + church(990, 338, .42, lit=False) + rect(860, 300, 70, 40, "#b8aa90") + path("M852 300 L895 272 L938 300 Z", "#6a4a3a") + conifer(790, 345, 70, seed=2) + conifer(1050, 350, 90, seed=3) + line(740, 330, 1070, 330, "#d4dce0", 2))
    b += line(905, 130, 905, 430, "#2a1a14", 10) + line(740, 230, 1070, 230, "#2a1a14", 8)
    # doorway on the right with Mark
    b += rect(1370, 160, 190, 500, "#1c1210", 4) + rect(1380, 170, 170, 490, "#3a2a24") + rect(1380, 170, 170, 490, "#c8b890", 0, op(.0))
    b += mark(1480, 650, .95, -1, arm=[(10, 50), (20, 90)])
    b += rect(1360, 150, 14, 510, "#2a1a14") + rect(1556, 150, 14, 510, "#2a1a14") + rect(1360, 140, 210, 20, "#2a1a14")
    b += rug(840, 840, 520, "#4a3a58")
    # seated pair behind the table
    b += yakov(610, 780, 1.18, 1, sit=True, seat="#3a2418", arm=[(26, 56), (70, 76)], arm2=[(0, 60), (30, 84)])
    b += english_lady(840, 780, 1.12, 1, sit=True, seat="#3a2418", arm=[(26, 54), (50, 74)], arm2=[(-4, 60), (20, 84)])
    b += table(730, 600, 560, 220, "#6a2a32")
    b += rect(560, 586, 80, 40, "#efe9dc", 0, 'transform="rotate(-4 600 606)"') + rect(660, 590, 70, 34, "#f6f1e4", 0, 'transform="rotate(5 690 606)"') + line(570, 600, 630, 598, "#6a5a52", 2) + line(676, 604, 724, 606, "#6a5a52", 2)
    b += cup(930, 596, .9) + lamp(470, 600, .75, "#c8603c", halo=False)
    # Sevastyan, arms folded, calm
    b += sevastyan(1170, 850, 1.28, -1, arm=[(30, 74), (-20, 78)], arm2=[(-22, 70), (24, 70)])
    b += light_pool(1000, 870, 380, 40, "#ffe8b0", .12)
    return svg(b)


def c13_thaw_river_bridge():
    b = vgrad(0, 0, W, 560, "#59616e", "#b2a69a")
    b += clouds(3, 6, 40, 240, "#7e8794", .5) + ell(1180, 560, 360, 60, "#e8b890", op(.35))
    # far bank
    b += hill(520, "#6a7480", 11, 14) + town_row(540, 3, 1100, 1600, "#8a8a90")
    b += rect(0, 548, W, 352, "#4a5864") + vgrad(0, 556, W, 344, "#5c6a78", "#232c36")
    b += waves(600, 720, 5, ("#56646f", "#46535e", "#3a4650"), "#a8b4bc")
    xs = [250 + i * 180 for i in range(7)]
    b += bridge_works(xs, 640, 310, (-20, 360), (1620, 360), 80, 70, 11)
    # reflections of piers
    for x in xs:
        b += rect(x - 30, 640, 60, 70, "#2e3640", 0, op(.3))
        b += ell(x, 646, 60, 8, "#c4ccd2", op(.5))
    b += floes(5, 26, 40, 1560, 600, 760, 50, 150)
    b += ground(766, "#c8cdd0", "#7a838c", 8, "#98a0a8")
    # huts on the near bank
    b += snow_hut(250, 830, 1.3, True) + snow_hut(620, 790, .9, True)
    b += floes(9, 8, 700, 1560, 800, 890, 90, 200)
    b += mason(1010, 850, 1.02, -1, coat="#b8b0a0", arm=[(14, 60), (20, 100)]) + luka(1150, 860, 1.06, -1, arm=[(30, 70), (40, 90)]) + mark(1280, 850, .94, -1)
    b += mist(580, 40, "#cdd4d8", .15)
    return svg(b)


def c13_waiting_for_icon():
    b = sky("pale") + clouds(4, 4, 40, 200, "#ffffff", .5) + hill(480, "#e2e6e8", 4, 12)
    # town far away across the ice
    b += town_row(520, 4, 880, 1560, "#aab0b4") + church(1220, 520, .5) + church(1010, 520, .38)
    b += rect(0, 500, W, 400, "#e9eef0") + vgrad(0, 520, W, 380, "#dfe6ea", "#aab4be")
    b += "".join(path(f"M{x} {y} q30 -8 60 0", "none", "#b6c2cc", 3) for x, y in ((900, 600), (1100, 640), (700, 590), (1300, 620), (1450, 580)))
    b += ground(690, "#f2f5f6", "#c4ced6", 12, "#c4ced6")
    # hut with the icon-painter at his window, a cut-away look
    b += rect(40, 250, 520, 460, "#5a4028") + "".join(line(40, 270 + i * 40, 560, 270 + i * 40, "#00000030", 4) for i in range(11))
    b += path("M10 262 L300 120 L590 262 Z", "#3a2a20") + path("M10 262 L300 120 L590 262 L560 262 L300 150 L40 262 Z", "#f2f6f8")
    b += rect(150, 390, 300, 220, "#2a1a14") + rect(160, 400, 280, 200, "#d6a86a")
    b += glow(300, 500, 260, "#ffc873", .6)
    b += scene_window_cut(160, 400, 280, 200, rect(160, 400, 280, 200, "#c28a50") + sevastyan(300, 640, .86, -1, sit=True, seat="#3a2418", arm=[(26, 50), (60, 70)], apron=True) + rect(350, 540, 100, 70, "#6a4a30") + rect(356, 520, 28, 20, "#a8482c") + rect(392, 524, 24, 16, "#3a6a8a") + rect(300, 520, 40, 56, "#d2a24a", 0, 'transform="rotate(-6 320 548)"') + angel_icon(222, 520, 44, -4))
    b += line(300, 400, 300, 600, "#2a1a14", 8) + line(160, 500, 440, 500, "#2a1a14", 6) + rect(140, 604, 320, 16, "#3a261c")
    b += rect(30, 440, 90, 270, "#2a1c14") + rect(480, 640, 120, 70, "#7a5a3a")
    # the artel in clean white shirts looking toward the town
    pal = ["#f2eee2", "#ece6d8", "#f6f2e8", "#e8e2d4"]
    xs = [700, 800, 905, 1010, 1130, 1230, 1340]
    for i, x in enumerate(xs):
        y = 810 + (i % 3) * 22
        sc = 1.0 + (i % 3) * .05
        b += mason(x, y, sc, 1, coat=pal[i % 4], hair=["#5a4630", "#2a2220", "#8a6a44", "#b0a898"][i % 4], arm=[(10, 60), (14, 100)])
    b += luka(1450, 840, 1.1, 1, coat="#e8e0d0", arm=[(24, 60), (50, 50)])
    b += marai(580, 850, 1.08, 1, coat="#e8e2d4", arm=[(8, 60), (10, 102)])
    return svg(b)


def c13_englishman_angry():
    b = vgrad(0, 0, W, 560, "#3a4268", "#d49a86") + stars(5, 24, 160)
    b += hill(520, "#4a5470", 6, 12)
    # the Englishman's house behind the gate
    b += wallhouse(1080, 560, 1.5, "#d8cfb8", "#6a4a3a", lit=True) + glow(1080, 470, 380, "#ffc873", .35)
    b += ground(560, "#dfe6ee", "#8a96aa", 9, "#9aa6b8")
    b += rect(0, 548, W, 20, "#8a96aa", 0, op(.2))
    # gate
    b += rect(720, 330, 24, 400, "#5a4a3a") + rect(1060, 330, 24, 400, "#5a4a3a") + rect(700, 318, 404, 24, "#4a3a2c") + circ(732, 316, 16, "#d8d4cc", op(.9)) + circ(1072, 316, 16, "#d8d4cc", op(.9))
    b += fence(720, 0, 700, "#6a5646", 90) + fence(720, 1100, 1600, "#6a5646", 90)
    b += glow(900, 600, 300, "#ffc873", .15)
    b += ell(800, 830, 760, 80, "#cfd8e4", op(.5))
    # the engineer shouting
    b += yakov(1080, 800, 1.3, -1, arm=[(-30, 40), (-86, 20)], arm2=[(-10, 60), (-6, 100)])
    # the huddle of bareheaded masons
    b += mason(340, 840, 1.12, 1, coat="#a89a88", hair="#4a3a2c", arm=[(10, 60), (16, 100)]) + mason(450, 860, 1.14, 1, coat="#b8b0a0", hair="#2a2220", arm=[(14, 60), (20, 100)])
    b += mason(250, 870, 1.1, 1, coat="#8a7e70", hair="#9a9488", arm=[(0, 60), (4, 100)]) + marai(560, 880, 1.1, 1, arm=[(16, 56), (22, 96)])
    b += luka(700, 880, 1.15, 1, arm=[(30, 56), (50, 80)])
    # the little white bundle in Luka's hands
    b += rect(752, 722, 50, 34, "#f6f2ea", 8, 'transform="rotate(-8 778 740)"') + path("M766 722 q12 -14 24 -2", "none", "#d8d2c4", 3)
    b += snow(7, 90, .7)
    return svg(b)


def c13_flood_ice_despair():
    b = vgrad(0, 0, W, 520, "#2c323a", "#6e747a") + clouds(6, 7, 20, 280, "#454c56", .6) + clouds(11, 5, 90, 330, "#59606a", .45)
    b += hill(500, "#222a32", 5, 14)
    b += rect(0, 504, W, 396, "#242c34") + vgrad(0, 512, W, 388, "#2e3842", "#10161c")
    xs = [250 + i * 180 for i in range(7)]
    b += bridge_works(xs, 640, 360, (-20, 420), (1620, 420), 90, 74, 12, droop=-10)
    # big chains hanging overhead at the top of the picture
    b += chain_link(-20, 40, 800, 150, 110, 18, "#1c1c22", "#585c66") + chain_link(800, 150, 1620, 40, 110, 18, "#1c1c22", "#585c66")
    # grinding ice at the piers
    b += floes(3, 40, 20, 1580, 610, 800, 70, 240, "#b8c4cc", "#5e6e7a")
    for x in xs:
        b += floes(x, 5, x - 80, x + 80, 632, 664, 50, 110, "#c8d2d8", "#6a7a86")
    b += ground(770, "#8a949c", "#3a444c", 12, "#566068")
    b += floes(14, 14, 700, 1580, 800, 890, 120, 280, "#a8b4bc", "#546470")
    # the huts with a lone lantern in a window
    b += snow_hut(300, 840, 1.25, False, "#3a2a1c") + glow(342, 780, 200, "#ffb860", .55) + rect(342, 748, 50, 36, "#ffc873") + line(367, 748, 367, 784, "#2a1a14", 4)
    b += snow_hut(640, 820, .85, False, "#3a2a1c")
    b += mason(1120, 860, 1.0, -1, coat="#7a746c", arm=[(10, 56), (14, 94)]) + luka(1240, 870, 1.06, -1, coat="#4a2c2a", arm=[(20, 56), (30, 70)])
    b += rain(5, 220, .5, "#cfd8e0")
    b += mist(540, 70, "#8a949c", .3)
    return svg(b)


def _plan_room(seed=1):
    b = wall("#4e4034", "#584a3c", "#3a281c", 660)
    return b


def c13_the_plan():
    b = _plan_room()
    b += window(160, 150, 260, 300, ("#101830", "#2c3a64"), rain=False, garden=False, curtain=None) + moon(300, 250, 24)
    b += rect(560, 130, 340, 220, "#2a1c14", 4) + rect(570, 140, 320, 200, "#dccfae") + path("M590 300 Q660 220 700 270 T800 230 T870 290", "none", "#6a8aa8", 5) + path("M620 180 L700 170 L760 200 L850 190", "none", "#7a5a3a", 3) + line(590, 320, 870, 320, "#6a5a42", 2)
    b += rug(900, 820, 560, "#5a2a2e")
    # table with lamp, map and papers
    b += yakov(1090, 780, 1.2, -1, sit=True, seat="#3a2418", arm=[(-30, 60), (-80, 84)], arm2=[(-4, 60), (-30, 90)])
    b += table(920, 600, 520, 220, "#3a4a3a")
    b += path("M720 590 L1000 584 L1020 612 L700 620 Z", "#e6dcc0") + path("M740 598 q60 -16 120 4 t100 -8", "none", "#6a8aa8", 3) + rect(1000, 580, 80, 36, "#efe9dc", 0, 'transform="rotate(6 1040 598)"')
    b += lamp(820, 598, 1.0, "#b8582c") + cup(1080, 596, .8)
    # Luka standing, cap in hand
    b += luka(470, 860, 1.22, 1, arm=[(20, 62), (56, 40)], arm2=[(-6, 66), (6, 114)])
    b += cap_at(470 + 56 * 1.22 * 1.04 + 4, 860 - (140 * 1.06 + 122 * 1.06 - 40) * 1.22 * 1.04, 1.1)
    b += light_pool(840, 840, 420, 40, "#ffe0a0", .2)
    return svg(b)


def c13_marai_summoned():
    b = wall("#4e4034", "#584a3c", "#3a281c", 660)
    # a tiled white stove in the corner and a bookcase
    b += rect(1260, 200, 280, 460, "#e6dfce") + rect(1250, 190, 300, 20, "#cfc6ae") + "".join(rect(1272 + (i % 4) * 66, 230 + (i // 4) * 80, 60, 74, "none", 0, 'stroke="#c4baa2" stroke-width="3"') for i in range(20)) + rect(1380, 560, 60, 100, "#1c1410")
    b += rect(60, 90, 300, 560, "#2e1c14", 6)
    r = R(21)
    for row in range(5):
        yy = 106 + row * 106
        b += rect(72, yy + 92, 276, 8, "#4a2c1c")
        x = 76
        while x < 332:
            w = r.uniform(14, 28)
            h = r.uniform(54, 86)
            b += rect(x, yy + 92 - h, w, h, r.choice(["#7a2a2c", "#2c4a5a", "#6a5a34", "#3a3a4a", "#8a6a3a"]), 2)
            x += w + 2
    b += rug(800, 830, 640, "#5a2a2e")
    b += lamp(520, 580, .9, "#b8582c") + table(520, 580, 220, 140, "#3a4a3a")
    # delighted Englishman, left; Marai calm in the middle; Luka beside him
    b += yakov(450, 880, 1.25, 1, arm=[(34, 40), (84, 20)], arm2=[(30, 60), (70, 90)])
    b += marai(800, 880, 1.28, -1, arm=[(0, 60), (6, 108)], arm2=[(-2, 60), (4, 108)])
    b += luka(1060, 880, 1.2, -1, arm=[(16, 60), (22, 108)])
    b += light_pool(700, 850, 460, 40, "#ffe0a0", .18)
    return svg(b)


def c14_sevastyan_returns():
    b = vgrad(0, 0, W, 520, "#d6a6a0", "#f6e6c8") + sun(1180, 340, 60) + clouds(8, 4, 40, 220, "#fff3e0", .5)
    b += hill(470, "#a8a0a6", 17, 12) + town_row(500, 7, 760, 1580, "#9a9498") + church(1120, 500, .6, lit=False) + church(1550, 500, .45)
    b += rect(0, 490, W, 410, "#8a98a8") + vgrad(0, 500, W, 400, "#a8b6c4", "#3c4a5a")
    b += waves(540, 740, 6, ("#8a9cb0", "#6a7e94", "#52667c"), "#e0e8f0")
    # town bank with snow and ice fringe
    b += path("M700 520 L1600 520 L1600 580 L760 580 Z", "#e6ecee") + floes(21, 12, 640, 1560, 560, 600, 60, 150)
    # carriage and the two on the town bank
    b += carriage(1360, 575, .85, -1) + horse(1130, 580, .72, -1)
    b += yakov(1230, 580, .76, -1, arm=[(-10, 60), (-20, 90)]) + sevastyan(1290, 590, .78, -1)
    # the big barge on the river
    b += g(path("M-260 -50 L260 -50 L220 30 L-220 30 Z", "#6a4a30") + path("M-260 -50 L260 -50", "none", "#c8a060", 8) + rect(-230, -78, 460, 30, "#8a6a40") + "".join(rect(-200 + i * 70, -62, 6, 14, "#2a1a14") for i in range(7)), 760, 690, 1.15)
    for i, ox_ in enumerate((560, 640, 720, 800, 880, 960)):
        side = -1 if i % 2 == 0 else 1
        b += mason(ox_, 700, .52, 1, coat="#b0a898", hair="#4a3a2c", arm=[(30, 40), (60, 60)])
        b += line(ox_ + 20, 650, ox_ + 40 + side * 20, 720, "#6a4a30", 6)
    b += ell(760, 746, 280, 16, "#e0e8f0", op(.35))
    b += floes(31, 14, 40, 1560, 580, 780, 60, 160)
    # near shore with masons watching
    b += ground(800, "#eef2f4", "#aeb8c4", 14, "#b0b8c4")
    b += mason(210, 870, 1.0, 1, coat="#a89a88", arm=[(14, 60), (24, 90)]) + luka(360, 880, 1.06, 1, arm=[(20, 60), (50, 50)]) + mason(480, 880, .96, 1, coat="#b8b0a0", hair="#2a2220") + marai(130, 890, 1.1, 1)
    b += mist(520, 60, "#f2dcd0", .35)
    return svg(b)


def c14_night_boat():
    b = vgrad(0, 0, W, 900, "#04060e", "#0c1220")
    # high bank with the monastery wall
    b += path("M0 150 L0 520 Q400 560 800 540 Q1200 560 1600 520 L1600 130 Q1200 170 800 150 Q400 120 0 150 Z", "#10141e")
    b += rect(0, 280, W, 250, "#222430") + "".join(rect(x, 280, 4, 250, "#14161e") for x in range(0, W, 80)) + rect(0, 262, W, 24, "#2e303c")
    b += church(540, 280, .95, "#4a4854", "#7a6a3a", True) + church(1130, 280, .7, "#4a4854", "#7a6a3a", True)
    # gate tower with lit windows
    b += rect(780, 130, 120, 160, "#34343e") + path("M770 134 L840 70 L910 134 Z", "#1c1c24") + rect(820, 170, 22, 40, "#ffc873") + glow(831, 190, 120, "#ffc873", .5) + rect(780, 230, 120, 56, "#14141a") + path("M806 286 L806 240 Q840 210 874 240 L874 286 Z", "#0a0a10")
    for x in (250, 350, 700, 1000, 1330):
        b += rect(x, 340, 22, 34, "#ffc873") + glow(x + 11, 356, 120, "#ffc873", .38)
    b += path("M0 520 Q400 590 800 560 Q1200 590 1600 530 L1600 600 L0 600 Z", "#c8d0dc", e=op(.35))
    # mooring post and the water
    b += vgrad(0, 560, W, 340, "#0a1018", "#04070c")
    for x, w in ((250, 160), (831, 300), (1330, 180)):
        b += ell(x, 640, w, 20, "#ffc873", op(.12)) + ell(x, 700, w * .6, 14, "#ffc873", op(.06))
    b += waves(580, 900, 9, ("#0c141e", "#0a1018", "#0e1824"), "#506078")
    # the small boat with Mark asleep at the oars
    boat_x, boat_y = 830, 760
    b += mark(boat_x - 40, boat_y + 8, 1.3, 1, sit=True, tilt=14, arm=[(24, 54), (70, 70)], arm2=[(10, 60), (50, 76)], coat="#3f5f8f")
    b += path(f"M{boat_x+30} {boat_y-100} C{boat_x+40} {boat_y-120} {boat_x+50} {boat_y-130} {boat_x+54} {boat_y-110}", "none", "#7a6a50", 6, op(0))
    b += g(path("M-260 -84 L260 -84 L220 36 L-220 36 Z", "#3a2a1e") + path("M-260 -84 L260 -84", "none", "#7a5a34", 8) + rect(-240, -76, 480, 8, "#20160e"), boat_x, boat_y, 1.0)
    # oars into the water, a rope to the wall
    b += line(boat_x + 120, boat_y - 70, boat_x + 360, boat_y + 70, "#6a5238", 9) + line(boat_x - 140, boat_y - 70, boat_x - 360, boat_y + 70, "#6a5238", 9)
    b += path(f"M{boat_x+250} {boat_y-30} Q{boat_x+420} {boat_y-200} 1230 540", "none", "#8a7a5a", 4) + rect(1220, 520, 28, 70, "#2a1c12")
    b += ell(boat_x, boat_y + 40, 300, 18, "#000", op(.4))
    b += snow(4, 150, .7)
    return svg(b)


def c14_swap_in_hut():
    b = log_wall(0, 650, "#4a321e", "#58402a", 2)
    b += rect(0, 650, W, 250, "#2a1a12") + vgrad(0, 650, W, 250, "#3a261a", "#140c08")
    # stove on the left with Mikhailitsa and tongs
    b += stove(30, 660, 300, 360)
    b += icon_corner(1290, 220, 1.3)
    b += rect(1120, 90, 24, 0, "#000")
    b += glow(820, 220, 700, "#ffc070", .38)
    # bench with the vice and the old icon in it
    b += rect(560, 580, 560, 24, "#6a4a30") + rect(580, 604, 26, 140, "#5a3c26") + rect(1070, 604, 26, 140, "#5a3c26")
    b += rect(780, 504, 14, 78, "#3a2c24") + rect(764, 496, 46, 14, "#2a2220")  # the vice
    b += angel_icon(840, 522, 78, 0) + rect(822, 480, 36, 4, "#e8e0cc", 0, op(.0))
    b += rect(920, 545, 130, 34, "#c8c0b0") + circ(960, 560, 10, "#5a5a6a") + circ(1000, 556, 9, "#8a3a2c")
    # the artel crowded behind, silent, in the lamp-light
    for i, (x, y, co) in enumerate(((1130, 790, "#b0a898"), (1250, 800, "#a89a88"), (1360, 830, "#b8b0a0"), (1470, 850, "#a89a88"))):
        b += mason(x, y, 1.0 + i * .03, -1, coat=co, hair=["#2a2220", "#5a4630", "#8a6a44", "#b0a898"][i], arm=[(-6, 60), (-6, 100)])
    b += luka(1020, 860, 1.12, -1, arm=[(0, 60), (-10, 110)]) + marai(520, 900, 1.2, 1, arm=[(0, 60), (2, 110)])
    b += mikhailitsa(300, 880, 1.15, 1, arm=[(30, 50), (80, 70)])
    b += line(372, 768, 430, 800, "#2a2a30", 7) + line(430, 800, 446, 806, "#2a2a30", 7)  # tongs held out
    # Sevastyan bending over the vice with a fine saw
    b += sevastyan(690, 900, 1.32, 1, tilt=10, arm=[(60, 80), (110, 140)], arm2=[(40, 90), (96, 150)])
    b += line(800, 530, 870, 540, "#c8ccd4", 3) + path("M796 524 Q830 500 880 514", "none", "#6a4a30", 5)
    b += mark(1530, 880, .95, -1, arm=[(6, 60), (6, 100)])
    b += lamp(450, 470, .0, "#c8603c", halo=False)
    b += glow(1060, 120, 300, "#ffc070", .35) + g(path("M-14 0 L14 0 L8 40 L-8 40 Z", "#8a6a30") + rect(-2, -80, 4, 80, "#3a2a1c") + ell(0, 44, 22, 6, "#ffd890"), 1060, 120, 1)
    return svg(b)


def c14_unsealing():
    b = log_wall(0, 640, "#4a321e", "#58402a", 5)
    b += rect(0, 640, W, 260, "#241810") + vgrad(0, 640, W, 260, "#32221a", "#120a08")
    # door at the left, night outside, Mark there
    b += rect(60, 120, 240, 560, "#0a0e1c") + rect(70, 130, 220, 550, "#1c2640") + stars(2, 14, 300)
    b += mark(190, 690, 1.12, 1, arm=[(10, 60), (14, 100)]) + rect(46, 110, 18, 580, "#2a1a14") + rect(296, 110, 18, 580, "#2a1a14") + rect(46, 100, 268, 20, "#2a1a14")
    b += icon_corner(1180, 260, 1.5)
    b += glow(860, 520, 760, "#ffc070", .4)
    # the table with the icon under old felt and a hot iron
    b += table(860, 590, 460, 190, "#5a4028")
    b += angel_icon(860, 566, 100, 0) + path("M806 540 L914 540 L920 590 L800 590 Z", "#7a6a5a", e=op(.92)) + path("M806 540 L914 540 L920 590 L800 590 Z", "none", "#5a4a3a", 3)
    b += g(path("M-40 0 L40 0 L56 -26 L-30 -26 Z", "#2a2a30") + rect(-6, -52, 12, 28, "#1a1a1e") + rect(-30, -36, 60, 10, "#3a3a42") + glow(0, -12, 60, "#ff7a30", .5), 905, 560, 1.0)
    # smoke curling up
    b += path("M880 520 C860 470 920 440 890 390 C870 350 920 320 900 280", "none", "#d8d4cc", 10, op(.45)) + path("M850 530 C830 490 880 470 860 430", "none", "#d8d4cc", 7, op(.35))
    # figures
    b += sevastyan(700, 900, 1.38, 1, tilt=6, arm=[(60, 74), (120, 128)], arm2=[(40, 80), (100, 130)])
    b += mikhailitsa(1090, 890, 1.18, -1, arm=[(-30, 40), (-90, 70)])
    b += line(1010, 680, 940, 600, "#2a2a30", 8)
    b += luka(1230, 870, 1.14, -1, arm=[(10, 60), (14, 100)]) + marai(1440, 890, 1.2, -1)
    b += mason(520, 840, 1.02, 1, coat="#b0a898", hair="#2a2220") + mason(380, 850, 1.0, 1, coat="#a89a88", hair="#8a6a44") + mason(1560, 860, 1.0, -1, coat="#b8b0a0", hair="#5a4630")
    b += stove(1230, 664, 330, 280) if False else ""
    return svg(b)


def c14_ice_comes():
    b = vgrad(0, 0, W, 560, "#080c16", "#1c2638") + moon(1180, 120, 30, "#9aa8bc") + clouds(9, 5, 20, 280, "#222a38", .7)
    b += hill(480, "#10161e", 3, 16)
    b += rect(0, 470, W, 430, "#111822") + vgrad(0, 480, W, 420, "#1a2430", "#0a0e14")
    # grinding ice in the dark
    b += floes(6, 34, 20, 1580, 520, 760, 70, 230, "#7a8a98", "#2e3a46")
    b += path("M0 470 L1600 470", "none", "#4a5a6a", 2, op(.5))
    # empty bank with boats gone (stakes) and masons running
    b += rect(1020, 640, 600, 260, "#3a424c") + path("M1000 700 Q1300 650 1600 700 L1600 900 L1000 900 Z", "#2e3640")
    for x in (1100, 1180, 1250):
        b += rect(x, 700, 8, 50, "#1a1410") + path(f"M{x+4} 704 q20 20 40 12", "none", "#6a5a3a", 3)
    for x, y, f in ((1060, 790, 1), (1180, 800, 1), (1300, 790, 1), (1420, 810, 1)):
        b += mason(x, y, .7, f, coat="#7a746c", hair="#2a2220", arm=[(30, 50), (50, 30)], tilt=10)
    # the porch: planks, posts, roof beam
    b += rect(0, 700, 1000, 200, "#4a3220") + "".join(line(0, 700 + i * 36, 1000, 700 + i * 36, "#2a1a10", 3) for i in range(6)) + rect(0, 690, 1000, 14, "#6a4a30")
    b += rect(30, 0, 40, 710, "#3a2618") + rect(930, 0, 40, 710, "#3a2618") + rect(0, 0, 1000, 60, "#2a1c12")
    b += rect(40, 480, 14, 60, "#ffc873", 0, op(.0))
    b += rect(70, 440, 860, 20, "#3a2618") + rect(70, 560, 860, 14, "#3a2618", 0, op(.0)) + "".join(rect(x, 460, 10, 250, "#3a2618") for x in range(120, 930, 150))
    b += rect(300, 0, 340, 260, "#2a1810", 0, op(.0))
    # the English lady with a lantern, back wall door glow
    b += rect(560, 150, 380, 550, "#251a12") + rect(580, 170, 340, 530, "#ffc873", 0, op(.14)) + glow(740, 400, 360, "#ffc873", .3)
    b += english_lady(520, 880, 1.45, 1, dress="#7a7e86", arm=[(40, 20), (60, -36)], arm2=[(-10, 50), (0, 100)])
    b += lantern(520 + 66 * 1.5, 880 - 335 * 1.5 * .93 + 180, 1.3, 520, "#ffcf80", .75)
    b += snow(8, 60, .5)
    return svg(b)


def c14_the_chain():
    b = vgrad(0, 0, W, 900, "#04060c", "#1a222e") + clouds(12, 5, 20, 200, "#1a2230", .5)
    b += rect(0, 470, W, 430, "#0a0e16") + vgrad(0, 480, W, 420, "#121a26", "#05070b")
    b += floes(11, 40, 0, 1600, 520, 880, 80, 300, "#8a9aa8", "#2e3a46")
    b += ell(900, 640, 520, 50, "#dfe6f4", op(.07))
    # a left bank with masons in the dark, singing, and Mark
    b += path("M0 470 L560 520 L520 900 L0 900 Z", "#10161e") + path("M0 560 Q300 590 560 620 L520 900 L0 900 Z", "#1a222c")
    b += lantern(380, 740, 1.2, 420, "#ffc873", .5)
    for i, (x, y) in enumerate(((120, 850), (220, 860), (330, 880), (60, 880))):
        b += mason(x, y, 1.0 + i * .02, 1, coat="#4a4a50", hair="#1a1618", arm=[(8, 60), (10, 100)])
    b += mark(470, 890, 1.02, 1, arm=[(50, 40), (100, 22)])
    # the iron chain stretching out over the ice, slightly rising
    b += chain_link(430, 640, 1540, 500, 14, 22, "#14141a", "#6a6e7a")
    b += chain_link(430, 668, 1540, 528, 14, 18, "#0e0e12", "#555a66")
    # light round Luka
    b += glow(1130, 400, 300, "#fff0c8", .55) + glow(1130, 400, 130, "#ffffff", .5)
    # Luka at the end of the chain with an oar for balance
    b += luka(1140, 560, .98, 1, arm=[(40, 50), (90, 56)], arm2=[(-40, 54), (-90, 54)], coat="#5a2c2a")
    b += line(1020, 400, 1260, 412, "#6a5238", 8) + path("M1252 402 L1290 420 L1262 424 Z", "#6a5238")
    b += snow(5, 240, .9) + snow(9, 120, .6)
    return svg(b)


def c15_cathedral_window():
    b = vgrad(0, 0, W, 560, "#080c1c", "#1c2644") + stars(4, 80, 360) + moon(180, 120, 34, "#d8e0f0")
    # the monastery church wall at night: tall lit window, gable roof, drum and gold dome above
    b += rect(330, 330, 940, 540, "#cfc8b8") + path("M290 346 L800 200 L1310 346 Z", "#4a5a52")
    b += rect(740, 100, 120, 110, "#bdb6a6") + path("M728 104 C728 -4 872 -4 872 104 Z", "#c8a040") + path("M728 104 C728 -4 872 -4 872 104 Z", "none", "#8a6a28", 3) + rect(796, -50, 8, 56, "#c8a040") + line(780, -30, 820, -30, "#c8a040", 6)
    b += rect(770, 130, 60, 60, "#4a4a58", 0, op(.5))
    for dx in (-1, 1):
        b += rect(800 + dx * 330 - 24, 380, 48, 300, "#bdb6a6") + path(f"M{800+dx*330-24} 384 Q{800+dx*330} 340 {800+dx*330+24} 384 Z", "#bdb6a6") + rect(800 + dx * 330 - 14, 400, 28, 70, "#2a3050", 4)
    b += rect(330, 330, 940, 540, "#101828", 0, op(.35)) + rect(330, 800, 940, 14, "#8a8478")
    wx, wy, ww, wh = 690, 330, 220, 340
    b += rect(wx - 22, wy - 22, ww + 44, wh + 44, "#7a6a52", 6) + path(f"M{wx-22} {wy-4} Q{wx+ww/2} {wy-90} {wx+ww+22} {wy-4} Z", "#7a6a52")
    b += glow(wx + ww / 2, wy + wh / 2, 560, "#ffc873", .55)
    b += path(f"M{wx} {wy+wh} L{wx} {wy} Q{wx+ww/2} {wy-70} {wx+ww} {wy} L{wx+ww} {wy+wh} Z", "#ffcc7a")
    b += scene_window_cut(wx, wy, ww, wh, rect(wx, wy, ww, wh, "#d89a50") + rect(wx, wy + 120, ww, wh, "#a86a30", 0, op(.4)) + yakov(wx + 110, wy + 560, 1.2, 1, coat="#2a2c34", arm=[(0, 60), (0, 100)], arm2=[(0, 60), (4, 100)]) + circ(wx + 40, wy + 60, 30, "#fff0c0", op(.5)))
    b += line(wx + ww / 2, wy - 30, wx + ww / 2, wy + wh, "#4a3a28", 8) + line(wx, wy + 110, wx + ww, wy + 110, "#4a3a28", 6) + line(wx, wy + 230, wx + ww, wy + 230, "#4a3a28", 6) + rect(wx - 30, wy + wh + 4, ww + 60, 18, "#8a7e68")
    # snowy yard, Marai below with axe and chisel at his feet
    b += ground(800, "#b8c4d4", "#6a7a92", 3, "#8a9ab0") + light_pool(800, 820, 520, 40, "#ffc873", .16)
    b += path("M1040 892 L1120 852", "none", "#4a3a28", 10) + path("M1112 838 L1150 848 L1142 868 L1106 860 Z", "#aab0b8") + line(1170, 880, 1230, 868, "#aab0b8", 9) + rect(1228, 862, 32, 14, "#4a3a28", 3)
    b += marai(560, 890, 1.5, 1, arm=[(0, 60), (4, 110)], arm2=[(0, 60), (4, 110)])
    b += snow(3, 80, .6)
    return svg(b)


def c15_angel_loose_seal():
    b = rect(0, 0, W, 900, "#2a1a14")
    b += vgrad(0, 0, W, 640, "#2a1c1c", "#4a3020")
    # iconostasis behind: gold icons in tiers, the royal doors dark in the middle
    for tier, (yy, hh) in enumerate(((60, 170), (250, 200), (470, 170))):
        n = 10 - tier
        w = W / n
        for i in range(n):
            x = i * w
            b += rect(x + 6, yy, w - 12, hh, "#6e1c20", 3) + rect(x + 14, yy + 8, w - 28, hh - 16, "#c8943c", 2) + ell(x + w / 2, yy + hh * .38, 20, 26, "#e8c4a0") + circ(x + w / 2, yy + hh * .38, 34, "none", 'stroke="#f0cc78" stroke-width="3"') + path(f"M{x+w/2-30:.0f} {yy+hh-14} q30 -50 60 0", "#7a2a2c")
    b += rect(520, 250, 160, 400, "#10080a") + path("M520 250 Q600 170 680 250 Z", "#10080a") + glow(600, 450, 200, "#ffc070", .25)
    b += rect(0, 640, W, 260, "#4a2a24") + vgrad(0, 640, W, 260, "#5a2e28", "#1e0e0e")
    b += rect(280, 640, 1040, 24, "#7a5a34") + rug(800, 840, 760, "#6e1c20")
    b += glow(800, 420, 900, "#ffc070", .3)
    for x in (150, 1450):
        b += rect(x - 6, 560, 12, 200, "#5a4a2a") + "".join(candle(x + dx, 560 - (abs(dx) // 3), .8) for dx in (-30, 0, 30)) + ell(x, 764, 40, 8, "#8a6a30")
    # the Angel icon back on a stand by the candles
    b += rect(1370, 690, 160, 14, "#5a3c26") + rect(1440, 700, 20, 120, "#5a3c26") + angel_icon(1450, 610, 150, 0) + glow(1450, 610, 260, "#ffc070", .25)
    b += path("M1210 640 C1180 560 1240 520 1200 440 C1170 380 1230 340 1200 280", "none", "#e8dcc8", 12, op(.22)) + path("M1190 620 C1160 560 1210 520 1180 470", "none", "#e8dcc8", 8, op(.22))
    # deacon (left), Luka kneeling, the bishop in gold, second deacon (right)
    b += monk(470, 880, 1.22, 1, coat="#e0d0b0", trousers="#2a2420", hat=None, arm=[(30, 50), (62, 30)])
    b += bishop(960, 880, 1.32, -1, coat="#c89a3c", arm=[(-16, 60), (-40, 90)], arm2=[(0, 60), (-12, 104)])
    b += path("M910 306 C910 246 990 246 990 306 L990 336 L910 336 Z", "#e8c050") + rect(908, 328, 84, 12, "#a8782c") + line(950, 258, 950, 334, "#b8381c", 5) + line(926, 298, 976, 298, "#b8381c", 5)
    b += monk(1180, 890, 1.22, -1, coat="#e8dcc0", trousers="#2a2420", hat=None, arm=[(-30, 50), (-70, 38)])
    # kneeling: shins on the floor behind, thighs upright
    b += rect(560, 848, 150, 24, "#1e1a1c", 10) + ell(560, 860, 26, 12, "#120e10")
    b += luka(710, 878, .9, 1, tilt=16, arm=[(26, 50), (40, 70)], arm2=[(12, 54), (30, 86)], coat="#6a3430")
    b += rect(574, 840, 140, 26, "#1e1a1c", 10)
    b += light_pool(800, 860, 520, 40, "#ffc070", .14)
    return svg(b)


def c16_frame_dawn():
    b = log_wall(0, 650, "#3e2a1c", "#4a3424", 9)
    b += rect(0, 650, W, 250, "#1e140e") + vgrad(0, 650, W, 250, "#2a1c12", "#0e0806")
    # frosty window beginning to pale
    b += rect(1090, 90, 400, 330, "#1c120c", 6) + vgrad(1104, 104, 372, 302, "#7a98b8", "#e0eaf2") + line(1290, 104, 1290, 406, "#1c120c", 10) + line(1104, 250, 1476, 250, "#1c120c", 8)
    b += "".join(path(f"M{1114+i*62} 400 q10 -50 20 -20 q14 -50 26 -4", "none", "#ffffff", 3, op(.55)) for i in range(6)) + rect(1070, 420, 440, 14, "#3a261a")
    b += glow(1290, 250, 560, "#aac4e0", .28)
    # stove with the red corner
    b += stove(40, 660, 330, 400, "#d8d0bc") + icon_corner(640, 220, 1.1)
    # the sleeping platform: planks on posts; two sleepers and the gentleman in the bearskin coat raising himself
    b += rect(420, 440, 700, 22, "#3a2616") + rect(430, 462, 16, 200, "#2e1c10") + rect(1090, 462, 16, 200, "#2e1c10") + rect(420, 456, 700, 6, "#00000040")
    b += sleeper(540, 440, 190, "#4a3a30", "#2a1c14") + sleeper(1010, 440, 200, "#3a3a50", "#6a5a4a", -1)
    b += traveller(800, 440, 1.12, 1, sit=True, arm=[(6, 50), (-14, 80)], arm2=[(18, 60), (30, 92)], tilt=-5)
    # bench along the wall: one traveller sitting up, stretching
    b += bench(1050, 720, 520) + man(1260, 700, 1.0, 1, sit=True, coat="#5a5a48", hair="#3a2a20", moust="#3a2a1c", arm=[(30, 40), (46, 8)], arm2=[(10, 60), (30, 84)], tilt=-6)
    b += sleeper(1460, 700, 150, "#5a4a40", "#8a6a44", -1)
    # the floor: straw, sleepers, a waking man leaning at the stove
    b += ell(330, 852, 200, 20, "#8a7440", op(.55)) + ell(740, 880, 260, 22, "#8a7440", op(.5))
    b += sleeper(300, 850, 250, "#5a4a3c", "#3a2a20") + sleeper(720, 880, 280, "#3a424c", "#6a5a4a") + sleeper(1000, 860, 220, "#4a3a3a", "#2a2a2a", -1)
    b += mason(470, 770, 1.0, 1, sit=True, coat="#8a7e70", hair="#4a3a2c", arm=[(26, 50), (40, 80)], arm2=[(8, 60), (24, 96)], tilt=6)
    b += innkeeper(1000, 560, .0, 1) if False else ""
    # the red-haired storyteller, small, kneeling in the corner finishing his tale, with a guttering candle
    b += candle(1380, 850, .9) + storyteller(1450, 890, 1.15, -1, sit=True, arm=[(-20, 50), (-50, 64)], arm2=[(-6, 56), (-16, 90)])
    b += light_pool(1380, 880, 260, 26, "#ffd890", .16) + rect(0, 0, W, H, "#9ab4cc", 0, op(.07))
    return svg(b)


PICTURES = {n[:]: f for n, f in (
    ("c12_engineers_room", c12_engineers_room), ("c13_thaw_river_bridge", c13_thaw_river_bridge), ("c13_waiting_for_icon", c13_waiting_for_icon),
    ("c13_englishman_angry", c13_englishman_angry), ("c13_flood_ice_despair", c13_flood_ice_despair), ("c13_the_plan", c13_the_plan),
    ("c13_marai_summoned", c13_marai_summoned), ("c14_sevastyan_returns", c14_sevastyan_returns), ("c14_night_boat", c14_night_boat),
    ("c14_swap_in_hut", c14_swap_in_hut), ("c14_unsealing", c14_unsealing), ("c14_ice_comes", c14_ice_comes), ("c14_the_chain", c14_the_chain),
    ("c15_cathedral_window", c15_cathedral_window), ("c15_angel_loose_seal", c15_angel_loose_seal), ("c16_frame_dawn", c16_frame_dawn))}

META = {
    "c12_engineers_room": {"alt": "In the engineer's study the Englishman and his thin wife sit at a table while the icon-painter Sevastyan stands before them with folded arms and Mark waits in the doorway.", "focus": [[0.72, 0.6], [0.42, 0.55], [0.9, 0.5]], "fx": None},
    "c13_thaw_river_bridge": {"alt": "A grey thaw at dusk on the Dnieper: ice floes drift between seven stone piers hung with iron chains but no deck, and the masons' huts stand on the bank.", "focus": [[0.5, 0.5], [0.15, 0.85], [0.8, 0.9]], "fx": "rain"},
    "c13_waiting_for_icon": {"alt": "On a bright winter day the artel in clean white shirts waits on the bank looking across the ice to the town, while the icon-painter prepares his boards by the hut window.", "focus": [[0.2, 0.55], [0.55, 0.9], [0.8, 0.6]], "fx": None},
    "c13_englishman_angry": {"alt": "At the Englishman's gate in the snowy dusk the engineer in a frock coat shouts at a huddle of bareheaded masons while Luka holds the small white bundle.", "focus": [[0.68, 0.65], [0.45, 0.85], [0.3, 0.9]], "fx": "snow"},
    "c13_flood_ice_despair": {"alt": "In the dark thaw and heavy rain great ice floes grind against the bridge piers under hanging chains, and one lantern burns in a mason's hut window.", "focus": [[0.2, 0.9], [0.5, 0.7], [0.5, 0.1]], "fx": "rain"},
    "c13_the_plan": {"alt": "In a plain lamp-lit room the English engineer sits at a table with a map and papers while the tall black-bearded Luka stands before him with his cap in hand.", "focus": [[0.3, 0.55], [0.6, 0.62], [0.45, 0.25]], "fx": "flicker"},
    "c13_marai_summoned": {"alt": "The delighted Englishman faces old white-bearded Marai, who stands unmoved in his black caftan with Luka beside him.", "focus": [[0.5, 0.45], [0.28, 0.5], [0.67, 0.5]], "fx": "flicker"},
    "c14_sevastyan_returns": {"alt": "On a cold morning masons row a big barge across the ice-fringed Dnieper to the town bank where the Englishman and Sevastyan board a carriage.", "focus": [[0.48, 0.77], [0.8, 0.62], [0.15, 0.95]], "fx": None},
    "c14_night_boat": {"alt": "On a pitch-dark winter night young Mark dozes at the oars of a small boat tied under the lit monastery wall while wet snow falls.", "focus": [[0.52, 0.76], [0.5, 0.35], [0.75, 0.62]], "fx": "snow"},
    "c14_swap_in_hut": {"alt": "In a low lamp-lit hut the big icon-painter bends over the old icon held in a vice, working with a fine saw while the silent artel crowds around and Mikhailitsa waits by the stove with tongs.", "focus": [[0.5, 0.65], [0.15, 0.75], [0.8, 0.8]], "fx": "flicker"},
    "c14_unsealing": {"alt": "Sevastyan presses a hot iron through old felt over the small icon as smoke rises, while Mikhailitsa holds the tongs and Luka, Marai and the masons watch breathless.", "focus": [[0.53, 0.65], [0.45, 0.8], [0.12, 0.65]], "fx": "flicker"},
    "c14_ice_comes": {"alt": "At night on a wooden porch the tall English lady holds up a lantern, behind her the dark river thick with grinding ice and masons running to the empty bank.", "focus": [[0.35, 0.45], [0.75, 0.85], [0.6, 0.55]], "fx": None},
    "c14_the_chain": {"alt": "In a snowstorm at night Luka stands at the far end of an iron chain stretched over the roaring ice with an oar in his hands while the masons wait singing and Mark reaches after him.", "focus": [[0.7, 0.55], [0.3, 0.9], [0.45, 0.72]], "fx": "snow"},
    "c15_cathedral_window": {"alt": "At night outside the monastery church a lit window shows the Englishman in his greatcoat, and below in the snowy yard old Marai waits with an axe and chisel at his feet.", "focus": [[0.5, 0.45], [0.53, 0.88], [0.5, 0.2]], "fx": "snow"},
    "c15_angel_loose_seal": {"alt": "In the candle-lit sanctuary two deacons unvest the bishop in gold while Luka kneels at his feet with bowed head.", "focus": [[0.53, 0.5], [0.45, 0.9], [0.5, 0.2]], "fx": "flicker"},
    "c16_frame_dawn": {"alt": "At the grey end of the night in the snowbound inn travellers stir on benches, a gentleman in a bearskin coat rises on the top bench and the red-haired storyteller sits finishing his tale.", "focus": [[0.5, 0.45], [0.93, 0.95], [0.8, 0.3]], "fx": None},
}

if __name__ == "__main__":
    import os
    os.makedirs("art", exist_ok=True)
    for n, f in PICTURES.items():
        open(f"art/{n}.svg", "w").write(f())

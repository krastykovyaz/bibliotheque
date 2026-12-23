from chars import *
import math

_p6n = [0]


# ------------------------------------------------------------------ helpers
def p6_rot(inner, a, cx, cy): return f'<g transform="rotate({a} {cx:.0f} {cy:.0f})">{inner}</g>'


def p6_clip(inner, x0, x1, y):
    _p6n[0] += 1
    i = f"p6c{_p6n[0]}"
    return f'<defs><clipPath id="{i}"><rect x="{x0:.0f}" y="-200" width="{x1-x0:.0f}" height="{y+200:.0f}"/></clipPath></defs><g clip-path="url(#{i})">{inner}</g>'


def p6_gsit(fn, x, y, s=1.0, flip=1, drop=64, rot=0, **k):
    """A person sitting on the ground (skirt/legs cut by the ground line y)."""
    yy = y + drop * s
    f = fn(x, yy, s, flip, sit=True, **k)
    if rot:
        f = p6_rot(f, rot, x, yy - 105 * s)
    return p6_clip(f, x - 600, x + 600, y)


def p6_arm(x, y, s, flip, sh, tx, ty, drop=25):
    hx = (tx - x) * flip / s
    hy = (ty - y) / s - sh
    return [(hx * .5, hy * .5 + drop), (hx, hy)]


def p6_shadow(x, y, rx, o=.35): return ell(x, y, rx, rx * .12, "#000", op(o))


def p6_hshade(x0, x1, o=.6, col="#0a0612", rev=False):
    _p6n[0] += 1
    i = f"p6h{_p6n[0]}"
    a, b = (o, 0) if rev else (0, o)
    return (f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{col}" stop-opacity="{a}"/>'
            f'<stop offset="1" stop-color="{col}" stop-opacity="{b}"/></linearGradient></defs><rect x="{x0}" y="0" width="{x1-x0}" height="{H}" fill="url(#{i})"/>')


def p6_dim(o=.3, col="#1a0c20"): return rect(0, 0, W, H, col, 0, op(o))


def p6_bottle(x, y, col="#3a6a4a", s=1.0):
    return g(rect(-11, -70, 22, 70, col, 5) + rect(-5, -100, 10, 34, col, 2) + rect(-6, -104, 12, 8, "#c9b27a") + rect(-8, -48, 16, 22, "#e9e1d0", 2), x, y, s)


def p6_glass(x, y, s=1.0, col="#d89a3c"):
    return g(path("M-14 -42 L14 -42 L9 0 L-9 0 Z", "#e8f0f8", e=op(.75)) + path("M-12 -30 L12 -30 L9 0 L-9 0 Z", col), x, y, s)


def p6_sweets(x, y, s=1.0):
    r = R(int(x))
    b = ell(0, 0, 64, 14, "#d8d0c0") + ell(0, -3, 50, 10, "#f2ece0")
    b += "".join(circ(r.uniform(-34, 34), -8 + r.uniform(-4, 4), 7, r.choice(["#c0504a", "#e0a040", "#8a5a30", "#f0e0b0", "#6a8a4a"])) for _ in range(8))
    return g(b, x, y, s)


def p6_jug(x, y, s=1.0, col="#a8703c"):
    return g(path("M-18 0 C-30 -30 -22 -60 -8 -66 L8 -66 C22 -60 30 -30 18 0 Z", col) + path("M20 -56 q22 6 4 40", "none", col, 7) + ell(0, -66, 9, 3, "#3a2010"), x, y, s)


def p6_gun(x1, y1, x2, y2, stock="#6a4028", metal="#c9c2b0"):
    """x1,y1 = butt end, x2,y2 = muzzle."""
    mx, my = x1 + (x2 - x1) * .38, y1 + (y2 - y1) * .38
    return line(x1, y1, mx, my, stock, 18) + line(mx, my, x2, y2, "#4a4a52", 8) + line(mx, my, x2, y2, metal, 3) + line(mx + (x2 - mx) * .2, my + (y2 - my) * .2, mx + (x2 - mx) * .7, my + (y2 - my) * .7, "#e8e4d4", 6, op(.6))


def p6_carpet(x, y, w, h, col="#8a2c34"):
    b = rect(x, y, w, h, col) + rect(x + 14, y + 14, w - 28, h - 28, "none", 0, f'stroke="{GOLD}" stroke-width="5"')
    for k in range(3):
        b += path(f"M{x+w/2} {y+h*(.18+k*.28):.0f} l{w*.22:.0f} {h*.1:.0f} l{-w*.22:.0f} {h*.1:.0f} l{-w*.22:.0f} {-h*.1:.0f} Z", "#c08a4a", e=op(.8))
    return b + "".join(rect(x + i * w / 12, y + h, w / 24, 16, GOLD) for i in range(12))


def p6_cush(x, y, rx, col):
    return ell(x, y - rx * .32, rx, rx * .34, col) + ell(x, y - rx * .38, rx * .7, rx * .18, "#ffffff", op(.18))


def p6_bench(x0, x1, y, s=1.0, col="#6a4a30"):
    t = y - 100 * s + 4
    return rect(x0, t, x1 - x0, 16, col, 4) + rect(x0 + 14, t + 16, 14, y - t - 16, "#3a261a") + rect(x1 - 28, t + 16, 14, y - t - 16, "#3a261a")


def p6_lowtable(x, y, w, h=75):
    b = rect(x - w / 2 + 14, y - h, 14, h, "#2a1a14") + rect(x + w / 2 - 28, y - h, 14, h, "#2a1a14")
    return b + rect(x - w / 2, y - h - 12, w, 16, "#6a4428", 5) + ell(x, y - h - 12, w / 2, 12, "#8a5c38")


def p6_hang(x, y1, y2, s=1.0):
    return line(x, 0, x, y1, "#2a1a14", 4) + glow(x, y2, 380 * s, "#ffc873", .55) + g(path("M-34 0 L34 0 L56 54 L-56 54 Z", "#c8603c") + rect(-56, 52, 112, 8, GOLD) + ell(0, 58, 40, 7, "#fff0c0"), x, y2 - 56 * s, s)


def p6_flame(x, y, bend=0, s=1.0):
    return g(path(f"M0 -64 C{14+bend} -44 {8+bend} -30 0 -26 C-8 -30 -12 -44 0 -64 Z", "#ffd04a") + path("M0 -26 L0 -22", "none", "#333", 2), x, y, s)


def p6_room(wallc, stripe, floor, fy=620, night=("#0c1230", "#1c2650"), win=None):
    b = wall(wallc, stripe, floor, fy) + rect(0, 0, W, 34, "#2a1a12") + rect(0, 34, W, 8, "#00000050")
    if win:
        wx, wy, ww, wh = win
        b += window(wx, wy, ww, wh, sky=night, rain=False, garden=False, curtain=None) + stars(wx, 14, wy + wh - 30, ww) .replace('cx="', 'cx="') if False else ""
        b += window(wx, wy, ww, wh, sky=night, rain=False, garden=False, curtain=None)
        r = R(wx)
        b += "".join(circ(r.uniform(wx + 10, wx + ww - 10), r.uniform(wy + 8, wy + wh - 10), 1.8, "#fffbe6", op(.8)) for _ in range(9))
        b += line(wx + ww / 2, wy, wx + ww / 2, wy + wh, "#2a1a14", 10) + line(wx, wy + wh * .36, wx + ww, wy + wh * .36, "#2a1a14", 8)
    return b


def p6_arba(x, y, s=1.0, load="#6a2c58", flip=1, loaded=True):
    r = 120
    b = line(-190, -214, -340, -30, "#5a3a24", 12)
    b += rect(-215, -232, 430, 26, "#6a4a2c", 4) + "".join(rect(-215 + k * 54, -262, 10, 34, "#7a5a36") for k in range(9)) + rect(-215, -266, 430, 8, "#7a5a36")
    if loaded:
        rr = R(int(x) + 3)
        b += ell(0, -270, 200, 54, "#5a3a6a" if load == "#6a2c58" else "#8aa84a")
        b += "".join(circ(rr.uniform(-180, 180), -270 + rr.uniform(-30, 20), rr.uniform(14, 22), rr.choice([load, "#4a2a5a", "#8aa04a", "#7a3a6a"])) for _ in range(30))
    b += circ(0, -r, r, "none", 'stroke="#4a2e1c" stroke-width="16"') + circ(0, -r, r - 18, "none", 'stroke="#6a4a2c" stroke-width="5"') + circ(0, -r, 18, "#4a2e1c")
    b += "".join(line(0, -r, r * math.cos(k * math.pi / 5), -r + r * math.sin(k * math.pi / 5), "#5a3a24", 6) + line(0, -r, -r * math.cos(k * math.pi / 5), -r - r * math.sin(k * math.pi / 5), "#5a3a24", 6) for k in range(5))
    return g(b, x, y, s, flip)


def p6_ox(x, y, s=1.0, flip=1, col="#b8a888"):
    b = "".join(rect(a, -70, 16, 70, "#8a7a60") for a in (-70, -46, 46, 70))
    b += ell(0, -100, 100, 52, col) + ell(96, -126, 34, 28, col) + path("M110 -150 q16 -34 36 -22 M90 -150 q-8 -34 -26 -26", "none", "#f0ead8", 7)
    b += path("M-98 -110 q-26 20 -22 60", "none", "#8a7a60", 8) + circ(112, -130, 3, INK)
    return g(b, x, y, s, flip)


def p6_poplar(x, base, h, col="#2e4a2a", c2="#3a5a32"):
    b = rect(x - 5, base - h * .2, 10, h * .2, "#2a1c14")
    for k in range(6):
        b += ell(x, base - h * (.3 + k * .12), h * (.07 - k * .006), h * .13, col if k % 2 else c2)
    return b


def p6_dapple(seed, n, x0, x1, y0, y1, col="#fff2b0", o=.3):
    r = R(seed)
    return "".join(ell(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(14, 40), r.uniform(6, 14), col, op(f"{o:.2f}")) for _ in range(n))


def p6_peach(x, base, h, seed=1):
    r = R(seed)
    b = tree(x, base, h, "#3a2518", ("#6a9a4a", "#7aa84e", "#5a8a40"), seed)
    return b + "".join(circ(x + r.uniform(-.28, .28) * h, base - h * .68 + r.uniform(-.22, .2) * h, 11, r.choice(["#f2a070", "#f0b080", "#e88a60"])) for _ in range(14))


def p6_vineband(y, h, seed, x0=0, x1=W, col=("#4a7a34", "#5a8a3a", "#3a6a2c")):
    r = R(seed)
    b = rect(x0, y - h, x1 - x0, h + 6, "#3a5a2a")
    for _ in range(int((x1 - x0) / 9)):
        b += ell(r.uniform(x0, x1), y - r.uniform(0, h), r.uniform(26, 46), r.uniform(18, 30), r.choice(col))
    for _ in range(int((x1 - x0) / 40)):
        cx = r.uniform(x0, x1)
        b += ell(cx, y - r.uniform(2, h * .5), 8, 14, r.choice(["#5a2a6a", "#6a3078", "#3a2a5a"])) + ell(cx - 6, y - r.uniform(2, h * .5), 7, 12, "#6a3078")
    return b + "".join(rect(x, y - h - 10, 6, h + 16, "#4a3420") for x in range(int(x0) + 30, int(x1), 170))


def p6_night(seed, base=520, c=("#070c22", "#16224a", "#2a3a6a")):
    return vgrad(0, 0, W, base + 40, *c) + stars(seed, 90, base - 60)


# ------------------------------------------------------------------ 101
def pic101():
    b = wall("#7a5a3c", "#68482c", "#4a2e20", 620) + rect(0, 0, W, 36, "#2a1a12")
    b += p6_carpet(600, 80, 380, 300)
    b += line(650, 130, 930, 330, "#d4d0c4", 7) + line(930, 130, 650, 330, "#d4d0c4", 7) + p6_gun(670, 340, 910, 150, "#7a5230", "#d8d4c4") + circ(790, 230, 18, "#c9c2b0")
    # feather beds along the wall
    for k, (c, w) in enumerate((("#f0e8d8", 360), ("#e8b8b8", 330), ("#c8d4e8", 300), ("#f0e0a8", 270))):
        b += rect(40, 600 - (k + 1) * 62, w, 66, c, 24) + rect(40 + 16, 600 - (k + 1) * 62 + 12, w - 32, 10, "#ffffff", 5, op(.4))
    b += "".join(p6_cush(60 + i * 90, 720, 54, c) for i, c in enumerate(("#b83a4a", "#d89a3a", "#4a6a9a", "#7a4a8a")))
    b += rug(800, 790, 520, "#6e2a2c") + rug(1020, 700, 220, "#3a4a7a")
    # door to the ladder (dusk)
    b += rect(1224, 230, 250, 394, "#2a1a14") + vgrad(1238, 244, 222, 380, "#3a4a80", "#e0905c") + line(1300, 470, 1300, 640, "#6a4a2c", 12) + line(1420, 470, 1420, 640, "#6a4a2c", 12)
    b += "".join(line(1300, 500 + 36 * k, 1420, 500 + 36 * k, "#6a4a2c", 8) for k in range(3))
    b += table(1010, 640, 280, 160) + p6_bottle(930, 646, "#3a6a4a") + p6_bottle(970, 646, "#7a3a3a", .9) + p6_sweets(1070, 648, .8) + p6_bottle(1130, 648, "#cfd8e8", .85)
    b += lamp(1010, 640, .7)
    b += BEL(500, 800, 1.05, 1, arm=[(50, 50), (120, 28)])
    b += VAN(790, 800, 1.0, -1, arm=[(40, 80), (74, 128)], arm2=[(30, 90), (66, 136)]) + p6_cush(740, 676, 56, "#b83a4a")
    b += p6_shadow(500, 800, 80) + p6_shadow(790, 800, 70)
    b += OLEN(1340, 722, .9, -1, arm=[(30, 60), (60, 90)])
    b += p6_dim(.12)
    return svg(b)


# ------------------------------------------------------------------ 102
def pic102():
    b = mountains(base=520, seed=5, far="#4a4f80", mid="#34385e", snow="#a6a3c8", sky=("#243060", "#e08e66")) + stars(2, 30, 200)
    b += vgrad(0, 520, W, 380, "#4a4458", "#2a2430") + forest_wall(540, 4, ("#1e2a38", "#26343e", "#1a2430"), 150)
    b += vgrad(0, 560, W, 340, "#54485a", "#2a2430")
    b += hut(1230, 600, 1.4, wall_="#6a6070", roof="#3a3a4a", lit=False) + p6_poplar(1500, 620, 360, "#1a2430", "#202c3a")
    x0, gy, sc = 330, 800, 2.4
    b += hut(x0, gy, sc, wall_="#c8b690", roof="#8a7a3a", lit=True)
    lift = 56 * sc
    b += rect(x0 - 30 * sc, gy - lift - 100 * sc, 50 * sc, 100 * sc, "#ffd080") + glow(x0 - 5 * sc, gy - lift - 50 * sc, 360, "#ffcf7a", .5)
    sill = gy - lift
    b += BEL(x0 - 10, sill, .72, 1, tilt=16)
    b += rect(x0 - 110, sill - 2, 190, 12, "#6a4a2c")
    lx0, ly0, lx1, ly1 = x0 + 60, sill + 8, x0 + 200, gy
    for d in (0, 34):
        b += line(lx0 + d, ly0, lx1 + d, ly1, "#5a3a24", 10)
    b += "".join(line(lx0 + 8 + (lx1 - lx0) * t, ly0 + (ly1 - ly0) * t, lx0 + 42 + (lx1 - lx0) * t, ly0 + (ly1 - ly0) * t, "#7a5a36", 7) for t in (.15, .35, .55, .75, .95))
    tt = .45
    b += MAR(lx0 + 20 + (lx1 - lx0) * tt, ly0 + (ly1 - ly0) * tt, .8, -1, arm=[(20, 50), (20, 20)])
    b += UST(590, gy - 4, .8, -1) + ULI(700, gy + 6, .86, -1, arm=[(10, 60), (40, 100)])
    b += p6_shadow(590, gy - 4, 60) + p6_shadow(700, gy + 6, 70)
    b += OLEN(1040, 830, 1.05, -1, arm=[(10, 70), (4, 118)])
    b += p6_dim(.1, "#10183a")
    return svg(b)


# ------------------------------------------------------------------ 103
def pic103():
    b = p6_room("#5a3a2e", "#4a2e24", "#3a2418", 600, win=(1240, 120, 200, 220))
    b += p6_carpet(120, 90, 300, 260, "#7a2a38") + p6_gun(150, 330, 400, 150, "#6a4028")
    b += rug(800, 800, 640, "#6e2a2c")
    b += UST(840, 720, 1.1, 1, arm=[(26, 30), (34, -34)], tilt=-8)
    b += table(840, 650, 640, 170) + p6_sweets(720, 654, .9) + p6_sweets(960, 656, .9)
    for cx in (630, 780, 1000, 1040):
        b += p6_glass(cx, 654, .9)
    b += candle(900, 654, 1.0) + candle(700, 652, .9) + p6_bottle(1060, 654, "#7a3a3a", .9)
    b += p6_glass(840 + 34 * 1.056, 720 - 286 * 1.056, 1.1, "#e8c070")
    b += BEL(440, 830, 1.08, 1, arm=p6_arm(440, 830, 1.08, 1, -262, 650, 650), tilt=4) + p6_glass(650, 652, .9, "#e0a830")
    b += p6_bench(1160, 1440, 830, 1.0, "#4a3020") + MAR(1290, 830, 1.0, -1, tilt=10, arm=[(14, 60), (-6, 100)])
    b += glow(850, 560, 640, "#ffb050", .3) + p6_dim(.18)
    return svg(b)


# ------------------------------------------------------------------ 104
def pic104():
    b = p6_room("#6a4630", "#5a3a28", "#3e2619", 600, win=(1270, 120, 180, 210))
    b += p6_carpet(430, 90, 420, 300, "#7a2a38") + p6_gun(470, 370, 800, 160) + p6_cush(100, 620, 70, "#d89a3a") + p6_cush(1520, 640, 70, "#4a6a9a")
    b += rug(560, 810, 640, "#6e2a2c") + rug(1100, 790, 380, "#2a3a6a")
    b += GIRL(190, 800, .88, 1, dress="#7a4a8a", kerchief="#e9e1d0") if False else ""
    b += p6_gsit(GIRL, 210, 810, .95, 1, dress="#5a7a9a", kerchief="#e9e1d0") + p6_gsit(UST, 360, 820, .95, 1) + p6_gsit(MAR, 530, 812, 1.0, 1)
    b += BEL(790, 800, 1.08, -1, arm=p6_arm(790, 800, 1.08, -1, -262, 600, 640), tilt=-4) + p6_shadow(790, 800, 70)
    b += p6_lowtable(1090, 810, 300) + p6_bottle(1010, 722, "#3a6a4a", .9) + p6_sweets(1090, 725, .9) + p6_bottle(1170, 722, "#7a3a3a", .85) + p6_glass(1050, 722, .8)
    b += candle(1120, 725, .9) + candle(130, 700, .8)
    b += p6_bench(1250, 1500, 810) + OLEN(1390, 810, 1.0, -1, mode="home", sit=True, arm=[(20, 70), (30, 112)])
    b += glow(900, 640, 700, "#ffb050", .22) + p6_dim(.15)
    return svg(b)


# ------------------------------------------------------------------ 105
def pic105():
    b = p6_room("#4e4a58", "#42404c", "#32261e", 600, win=(240, 130, 190, 230))
    b += p6_carpet(1020, 100, 340, 250, "#6a2a50") + rug(700, 810, 600, "#7a2a2c")
    b += p6_hang(800, 130, 170, 1.1) + p6_hang(330, 90, 110, .6)
    b += p6_lowtable(260, 810, 240) + p6_bottle(200, 724, "#3a6a4a", .85) + p6_sweets(290, 728, .8) + candle(330, 726, .8)
    b += BEL(650, 810, 1.08, 1, arm=[(26, 70), (12, 46)], arm2=[(70, 30), (130, -10)], tilt=-4) + p6_shadow(650, 810, 70)
    b += UST(900, 810, 1.06, -1, arm=[(18, 44), (4, -24)], arm2=[(-26, 50), (-54, 34)], tilt=8) + p6_shadow(900, 810, 60)
    b += p6_bench(1160, 1560, 830)
    b += MAR(1290, 830, 1.0, 1, sit=True, tilt=6) + OLEN(1450, 830, 1.0, -1, mode="home", sit=True, arm=[(20, 70), (30, 112)])
    b += p6_hshade(1000, 1600, .75, "#06040c") + glow(760, 560, 700, "#ffb050", .22)
    return svg(b)


# ------------------------------------------------------------------ 106
def pic106():
    b = rect(0, 0, W, 640, "#5a3a30") + "".join(rect(x, 0, 12, 640, "#4a2e26", 0, op(.5)) for x in range(20, W, 90)) + rect(0, 0, W, 36, "#2a1a12")
    b += vgrad(0, 640, W, 260, "#3a2418", "#180e0e") + rect(0, 626, W, 18, "#2a1812")
    # blurred guests
    r = R(8)
    for gx, c, k in ((180, "#7a4a8a", "#2a1a1a"), (320, "#c9923e", "#c0392b"), (1280, "#4a6a9a", "#e9e1d0"), (1420, "#b8506c", "#3a2a1a"), (1540, "#5a5a6a", "#b03a3a")):
        b += g(woman(0, 0, 1, 1, c, k, "scarf"), gx, 660, .62)
    b += rect(0, 300, W, 340, "#5a3a30", 0, op(.62))
    b += rect(760, 330, 90, 20, "#4a2e26") + rect(768, 350, 12, 290, "#3a2018") + rect(830, 350, 12, 290, "#3a2018") + rect(760, 460, 90, 16, "#4a2e26")
    b += candle(805, 330, 1.0) + glow(805, 300, 520, "#ffc873", .45)
    b += rug(800, 850, 700, "#5a2024")
    b += MAR(480, 870, 1.32, -1, arm=[(40, 60), (6, 80)], arm2=[(-12, 62), (26, 88)], tilt=6)
    b += p6_rot(OLEN(1100, 870, 1.32, -1, mode="home", arm=[(40, 70), (92, 70)], tilt=8), -7, 1100, 870)
    b += p6_dim(.2) + glow(800, 560, 780, "#ffb050", .25)
    return svg(b)


# ------------------------------------------------------------------ 107
def pic107():
    b = p6_night(7, 560) + moon(1100, 240, 62) + hill(520, "#1a2038", 3, 20)
    b += p6_poplar(1100, 620, 560, "#0e1424", "#141c30") + p6_poplar(1190, 640, 380, "#0e1424", "#141c30")
    b += rect(0, 560, W, 340, "#262a44") + path("M0 900 L0 640 L1600 640 L1600 900 Z", "#2e3250") + vgrad(0, 620, W, 280, "#3c405e", "#202440")
    b += fence(0, 560, 650, 90, "#1c1c30", 2) + fence(1000, 1600, 650, 90, "#1c1c30", 3)
    b += hut(250, 640, 1.2, wall_="#2c3048", roof="#1a1c2c", lit=False, stilts=False) + hut(1380, 640, 1.3, wall_="#2c3048", roof="#1a1c2c", lit=False, stilts=False)
    b += rect(1380 - 140 * 1.3 + 8, 640 - 92 * 1.3, 48 * 1.3, 40 * 1.3, "#ffcf7a") + glow(1380 - 140 * 1.3 + 30, 640 - 70 * 1.3, 220, "#ffcf7a", .5)
    b += p6_shadow(560, 840, 110, .4)
    b += OLEN(560, 840, 1.08, 1, arm=[(16, 62), (20, 102)], arm2=[(-4, 62), (10, 100)], tilt=-9)
    b += tufts(4, 700, 880, 20, "#3a4260") + p6_dim(.12, "#060a20")
    return svg(b)


# ------------------------------------------------------------------ 108
def pic108():
    b = mountains(base=470, seed=9, far="#aab8d0", mid="#7a92b0", snow="#fffaf0", sky=("#8ec5e8", "#fbe6b8"))
    b += glow(1300, 120, 360, "#fff2c0", .6)
    b += vgrad(0, 470, W, 430, "#e0c48a", "#b8985a")
    b += forest_wall(520, 6, ("#5a8a3a", "#6a9a42", "#4a7a34"), 170)
    b += hut(520, 640, 1.2, wall_="#e8dcc0", roof="#c0a448", lit=False) + hut(1180, 610, 1.0, wall_="#dccfae", roof="#b89a40", lit=False, door=False)
    b += p6_poplar(80, 620, 420, "#4a7a34", "#5a8a3a") + p6_poplar(1500, 600, 380, "#4a7a34", "#5a8a3a")
    b += p6_ox(560, 760, .85, 1) + p6_arba(300, 770, .8, flip=1)
    b += line(430, 735, 480, 700, "#5a3a24", 8)
    b += p6_shadow(300, 770, 150, .3)
    b += fence(1060, 1600, 780, 90, "#8a7448", 5) + rect(1100, 640, 16, 150, "#6a5030") + rect(1270, 640, 16, 150, "#6a5030") + rect(1100, 640, 186, 14, "#6a5030")
    b += GIRL(1330, 800, .92, -1, dress="#a8484a", kerchief="#f0ead8", arm=[(20, 40), (46, -10)])
    b += p6_shadow(820, 850, 100, .4) + OLEN(820, 850, 1.08, 1, mode="cossack", arm=[(40, 50), (74, 0)], arm2=[(-8, 64), (6, 114)])
    return svg(b)


# ------------------------------------------------------------------ 109
def pic109():
    b = vgrad(0, 0, W, 560, "#58a8e0", "#cfe8f4") + glow(1100, 120, 340, "#fff6c8", .6)
    b += mountains(base=470, seed=13, far="#b5c6dc", mid="#8aa4c2", snow="#ffffff", sky=("#58a8e0", "#cfe8f4"))
    b += vgrad(0, 470, W, 430, "#b8c870", "#8aa850") + forest_wall(500, 10, ("#4a8a3a", "#5a9a42", "#3a7a34"), 170)
    b += fence(0, 900, 640, 100, "#9a8458", 3)
    b += "".join(circ(80 + k * 150, 440 + (k % 3) * 20, 7, "#d84a3a") for k in range(0))
    b += hut(1450, 790, 2.2, wall_="#f0e6c8", roof="#c8a840", lit=False) + p6_shadow(1000, 800, 200, .2)
    hx, hy, hs = 700, 800, 1.22
    b += p6_shadow(hx, hy, 190, .3) + HORSE(hx, hy, hs, 1, "#a6a8b4")
    b += LUK(hx + 4, hy - 233 + 100 * 1.0 + 6, 1.0, 1, sit=True, arm=[(30, 50), (80, 92)])
    # rich saddle cloth
    b += rect(hx - 70, hy - 236, 120, 18, "#a62a2a", 6)
    nx, ny = hx + 118, hy - 300
    b += OLEN(1090, 850, 1.1, -1, arm=p6_arm(1090, 850, 1.1, -1, -262, nx + 30, ny + 40), arm2=[(-10, 64), (4, 114)])
    b += "".join(circ(100 + k * 230, 650 + (k % 2) * 10, 5, c) for k, c in enumerate(("#f0d040", "#f08aa0", "#ffffff") * 3))
    return svg(b)


# ------------------------------------------------------------------ 110
def pic110():
    b = vgrad(0, 0, W, 560, "#7a5aa0", "#e8905a", "#fdd48a") + glow(1250, 480, 420, "#ffd88a", .6)
    b += hill(480, "#6a4a7a", 4, 30) + hill(540, "#7a5a50", 7, 24)
    b += vgrad(0, 570, W, 330, "#c8a46a", "#8a6a3c")
    for tx, sd in ((1330, 1), (1500, 2), (1180, 3)):
        b += p6_peach(tx, 640, 250, sd)
    b += fence(0, 1600, 660, 110, "#8a7448", 6)
    b += rect(1010, 530, 16, 150, "#5a4028") + rect(1230, 530, 16, 150, "#5a4028") + path("M1010 540 Q1120 480 1246 540", "none", "#5a4028", 12)
    b += "".join(line(1026 + k * 36, 545, 1026 + k * 36, 660, "#9a8458", 5) for k in range(6))
    b += ell(480, 852, 380, 28, "#3a2a2a", op(.35)) + ell(1000, 862, 260, 22, "#3a2a2a", op(.35))
    b += HORSE(360, 850, 1.35, 1, "#a6a8b4")
    hy = 850 - 1.35 * 190
    rider = LUK(364, hy + 100 + 4, 1.1, 1, sit=True, arm=[(40, 60), (104, 80)])
    b += p6_rot(rider, 10, 364, hy + 4)
    b += OLEN(800, 860, 1.16, -1, arm=[(10, 70), (4, 118)], arm2=[(30, 60), (40, 40)], tilt=-3)
    b += p6_dim(.08, "#a04a2a")
    return svg(b)


# ------------------------------------------------------------------ 111
def pic111():
    b = p6_night(11, 560) + moon(1300, 150, 60) + hill(560, "#141a30", 5, 20)
    b += rect(0, 560, W, 340, "#262a44") + vgrad(0, 600, W, 300, "#36405e", "#1a2038")
    b += hut(1450, 780, 1.1, wall_="#3a3e58", roof="#1a1c2c", lit=False) + p6_poplar(1590, 640, 400, "#0e1424", "#141c30") + p6_poplar(70, 640, 440, "#0e1424", "#141c30")
    hx, hs = 760, 2.6
    b += hut(hx, 830, hs, wall_="#5c5f74", roof="#2e3040", lit=False, stilts=False)
    wx, wy, ww, wh = hx + 70 * hs, 830 - 92 * hs, 48 * hs, 40 * hs
    b += glow(wx + ww / 2, wy + wh / 2, 380, "#ffcf7a", .45) + rect(wx, wy, ww, wh, "#ffcf7a")
    b += circ(wx + ww * .72, wy + wh * .5, 15, "#2a1a22") + path(f"M{wx+ww*.45:.0f} {wy+wh:.0f} C{wx+ww*.5:.0f} {wy+wh*.6:.0f} {wx+ww*.95:.0f} {wy+wh*.6:.0f} {wx+ww:.0f} {wy+wh:.0f} Z", "#2a1a22") + path(f"M{wx+ww*.52:.0f} {wy+wh*.38:.0f} q{ww*.2:.0f} -{wh*.22:.0f} {ww*.4:.0f} 0", "none", "#2a1a22", 10)
    b += circ(wx + ww * .2, wy + wh * .66, 12, "#2a1a22") + path(f"M{wx:.0f} {wy+wh:.0f} C{wx+ww*.05:.0f} {wy+wh*.72:.0f} {wx+ww*.32:.0f} {wy+wh*.72:.0f} {wx+ww*.4:.0f} {wy+wh:.0f} Z", "#2a1a22")
    b += line(wx + ww / 2, wy, wx + ww / 2, wy + wh, "#5c5f74", 4) + line(wx, wy + wh * .5, wx + ww, wy + wh * .5, "#5c5f74", 4)
    b += p6_shadow(450, 830, 100, .45) + LUK(450, 830, .82, 1, coat="#181c2c", hat=papakha("#0e1018", "#4a1a22"), gaz="#6a7080", sword="#6a7080")
    b += fence(0, 280, 850, 70, "#2a2a40", 2) + fence(1220, 1600, 860, 70, "#2a2a40", 3)
    b += ell(900, 870, 340, 22, "#fff", op(.04)) + p6_dim(.08, "#060a20")
    return svg(b)


# ------------------------------------------------------------------ 112
def pic112():
    b = vgrad(0, 0, W, 560, "#2a2860", "#8a5a8a", "#f0905a") + stars(12, 40, 220) + hill(520, "#3a2a4a", 8, 28)
    b += vgrad(0, 540, W, 360, "#4a3a50", "#241a2c")
    b += hut(1130, 780, 1.9, wall_="#c0b090", roof="#7a6a34", lit=True)
    s = 1.9
    for dx in (-140, 70):
        wx = 1130 + dx * s
        b += glow(wx + 24 * s, 780 - 72 * s - 56 * s, 200, "#ffcf7a", .5) + circ(wx + 20 * s, 780 - 56 * s - 74 * s, 14, "#3a2020") + path(f"M{wx+4*s:.0f} {780-56*s-52*s:.0f} q16 -26 {32*s:.0f} 0 Z", "#3a2020")
    b += hut(300, 724, 1.8, wall_="#a89878", roof="#5a4a2a", lit=False, stilts=False, door=False)
    b += rect(100, 700, 520, 24, "#6a4a2c") + rect(100, 724, 520, 90, "#5a3c24") + "".join(rect(120 + k * 120, 724, 10, 90, "#4a3020") for k in range(5))
    ox, oy, osc = 330, 828, 1.0
    b += OLEN(ox, oy, osc, 1, mode="home", sit=True, coat="#8a7a6a", arm=[(30, 60), (70, 76)], arm2=[(10, 80), (60, 96)], tilt=6)
    b += p6_rot(rect(ox + 30, oy - 112, 70, 50, "#f2ece0", 3), -10, ox + 60, oy - 90) + line(ox + 78, oy - 130, ox + 96, oy - 90, "#2a1a1a", 4)
    b += LUK(1488, 820, .5, -1) + ULI(1546, 826, .5, -1)
    b += p6_poplar(780, 660, 440, "#1a1a30", "#22223a") + p6_shadow(330, 828, 110, .4) + p6_dim(.08, "#10102a")
    return svg(b)


# ------------------------------------------------------------------ 113
def pic113():
    b = p6_room("#6a4a34", "#5a3c2a", "#3a2418", 620, win=(560, 120, 220, 230))
    b += rect(40, 400, 340, 220, "#8a3a34") + rect(40, 360, 340, 60, "#e8e0d0", 14) + rect(40, 616, 340, 14, "#3a2418")
    b += rect(1240, 160, 210, 460, "#1a0e0c") + rect(1254, 174, 182, 446, "#0c0808")
    b += rug(760, 800, 560, "#6e2a2c")
    b += table(300, 640, 300, 160) + candle(300, 644, 1.0) + p6_bottle(210, 646, "#7a3a3a", .8)
    b += VAN(170, 700, .85, 1, arm=[(20, 70), (44, 100)], arm2=[(30, 80), (6, 98)], tilt=-6) if False else ""
    b += VAN(1160, 700, .85, -1, arm=[(30, 70), (-10, 96)], arm2=[(24, 76), (-6, 106)], tilt=-4)
    ex, ey, es = 880, 830, 1.1
    b += ERO(ex, ey, es, -1, arm=[(70, 20), (120, -30)], arm2=[(-50, 30), (-96, 0)], tilt=14)
    b += g(ell(12, -300, 16, 9, "#d0443a", op(.5)), ex, ey, es, -1)
    b += p6_glass(ex - 120 * es, ey + (-275 - 30) * es, .9, "#a85a2a")
    b += p6_shadow(ex, ey, 100, .4) + p6_shadow(640, 830, 70, .4)
    b += OLEN(640, 830, 1.08, 1, mode="home", arm=p6_arm(640, 830, 1.08, 1, -262, 810, 560), arm2=[(24, 70), (40, 110)], tilt=-4)
    b += glow(300, 580, 500, "#ffc873", .4) + p6_dim(.12)
    return svg(b)


# ------------------------------------------------------------------ 114
def pic114():
    b = p6_room("#5a4a3e", "#4a3c32", "#3a2a1e", 640)
    b += p6_carpet(1020, 110, 300, 240, "#6a2a34") + p6_gun(1080, 330, 1260, 150)
    b += p6_rot(p6_hang(560, 150, 200, 1.2), 7, 560, 0)
    b += rug(760, 810, 560, "#7a2a2c")
    b += p6_shadow(780, 830, 130, .45) + "".join(p6_rot(ERO(780 + d, 830, 1.15, 1, arm=[(66, 70), (10, 128)], arm2=[(-56, 70), (-8, 128)], tilt=-14), a, 780 + d, 830).replace("<g ", f'<g opacity="{o}" ', 1) for d, a, o in ((-90, -13, .13), (90, 3, .13))) + p6_rot(ERO(780, 830, 1.15, 1, arm=[(66, 70), (10, 128)], arm2=[(-56, 70), (-8, 128)], tilt=-14), -5, 780, 830)
    b += p6_bench(1160, 1500, 830) + OLEN(1340, 830, 1.0, -1, mode="home", sit=True, arm=[(30, 40), (10, 100)], tilt=-14)
    b += "".join(path(f"M{x} {y} q-18 -10 -34 0", "none", "#fff", 3, op(.4)) for x, y in ((600, 440), (640, 400), (930, 450), (960, 410)))
    b += "".join(circ(560 + k * 70, 820 + (k % 2) * 14, 6, "#d8c8a0", op(.3)) for k in range(8))
    b += p6_dim(.12)
    return svg(b)


# ------------------------------------------------------------------ 115
def pic115():
    b = p6_room("#4a3a34", "#3c2e28", "#2c1c14", 620, win=(700, 130, 240, 240))
    b += rect(250, 360, 12, 36, "#6a5030") + rect(430, 360, 12, 36, "#6a5030") + rect(240, 330, 220, 12, "#5a4028", 4)
    b += rect(1280, 150, 260, 470, "#0e0a08") + rect(1296, 166, 228, 454, "#06040a")
    b += rug(760, 810, 560, "#5a2024")
    b += p6_gun(580, 520, 380, 150) if False else ""
    ex, ey, es = 560, 830, 1.12
    b += p6_shadow(ex, ey, 100, .4) + ERO(ex, ey, es, -1, arm=[(60, -10), (110, -70)], arm2=[(-10, 40), (-20, 0)], tilt=-12)
    hx, hy = ex - 110 * es, ey + (-275 - 70) * es
    b += p6_gun(ex - 20, ey - 330, hx - 100, hy - 260, "#6a4028") + circ(hx, hy, 10, SKIN) + circ(ex - 20, ey - 330, 10, SKIN)
    b += table(1010, 650, 280, 160) + glow(1010, 590, 160, "#ffd27a", .6) + rect(1004, 600, 12, 52, "#f4efe2") + path("M1010 540 C1030 560 1024 582 1010 598 C998 580 1002 560 1010 540 Z", "#ffd04a")
    b += p6_rot(OLEN(1130, 830, 1.05, -1, mode="home", sit=True, arm=[(30, 60), (60, 90)], tilt=-8), 12, 1130, 830) if False else ""
    b += p6_rot(OLEN(1170, 830, 1.05, -1, mode="home", arm=[(30, 40), (80, 20)]), 6, 1170, 830)
    b += VAN(1420, 780, .8, -1, arm=[(10, 40), (-6, -10)], arm2=[(20, 30), (6, -20)], tilt=-8)
    b += glow(1010, 560, 460, "#ffc873", .35) + p6_dim(.15)
    return svg(b)


# ------------------------------------------------------------------ 116
def pic116():
    vx, vy = 800, 470
    b = mountains(base=470, seed=21, far="#e8e4d0", mid="#d6d6c4", snow="#ffffff", sky=("#fff4cc", "#fffdf0")) + glow(800, 120, 520, "#ffffff", .9)
    b += vgrad(0, 470, W, 430, "#7ab04a", "#4a8a34")
    r = R(5)
    for k in range(-14, 30):
        bx = -500 + k * 90
        b += line(vx, vy, bx, 900, "#2e6a2a", 10, op(.6))
        for t in (.12, .2, .3, .42, .56, .72, .92):
            px, py = vx + (bx - vx) * t, vy + 430 * t
            if 0 < px < W:
                b += ell(px, py, 5 + 14 * t, 4 + 10 * t, r.choice(["#5a2a6a", "#6a3078", "#3a2a5a", "#8aa04a"]))
    b += path(f"M{vx-26} {vy} L{vx+26} {vy} L1310 900 L290 900 Z", "#e0c88a")
    b += path(f"M{vx-6} {vy} L{vx+6} {vy} L{vx+120} 900 L{vx-120} 900 Z", "#caa86a", e=op(.5))
    for sgn in (-1, 1):
        for i in range(26):
            t = (i / 25) ** 1.7
            y = vy + 430 * t + 4
            x = vx + sgn * (26 + (510 - 26) * t)
            h = 8 + 100 * t
            b += rect(x - 1 - 4 * t, y - h, 3 + 8 * t, h, "#8a7448")
        for hh in (.3, .6):
            b += path(f"M{vx+sgn*26} {vy-6:.0f} L{vx+sgn*510} {900-100*hh-10:.0f}", "none", "#a89460", 5)
    b += "".join(p6_peach(x, 480, 70, i) for i, x in enumerate((60, 220, 360, 1240, 1400, 1530)))
    b += hut(300, 500, .62, wall_="#efe6cc", roof="#c0a448", lit=False, stilts=False) + hut(1320, 500, .62, wall_="#efe6cc", roof="#c0a448", lit=False, stilts=False)
    b += p6_arba(1000, 840, .95, flip=-1) + p6_arba(640, 690, .6, flip=1) + p6_arba(800, 545, .26, flip=-1)
    b += "".join(path(f"M{x} {y} q30 -6 60 0 t60 0", "none", "#fff", 3, op(.35)) for x, y in ((500, 480), (780, 490), (1000, 484), (300, 500)))
    return svg(b)


# ------------------------------------------------------------------ 117
def pic117():
    b = vgrad(0, 0, W, 520, "#8ec8ee", "#dff0f4") + mountains(base=440, seed=17, far="#b5c6dc", mid="#8aa4c2", snow="#ffffff", sky=("#8ec8ee", "#dff0f4"))
    b += vgrad(0, 440, W, 460, "#a8c05a", "#6e9444") + fence(0, 1600, 560, 90, "#9a8458", 8)
    b += p6_poplar(1500, 560, 380, "#4a7a34", "#5a8a3a") + p6_poplar(1380, 570, 300, "#4a7a34", "#5a8a3a")
    b += p6_arba(300, 720, 1.25, flip=1, loaded=False)
    b += p6_peach(560, 660, 540, 3)
    b += rect(0, 560, W, 340, "#1a3a14", 0, op(.15)) + ell(300, 700, 300, 40, "#1a3a14", op(.3))
    b += p6_dapple(3, 40, 100, 1500, 580, 880, "#fff2b0", .3) + ell(1010, 800, 360, 60, "#a8884a") + ell(1010, 800, 330, 50, "#8a6a34") + rect(680, 794, 660, 6, "#c8a860", 0, op(.4))
    b += p6_gsit(MAR, 640, 806, 1.0, -1, arm=[(30, 50), (50, 60)]) + rect(520, 740, 50, 40, "#e8e0cc", 8)
    b += p6_gsit(ULI, 860, 810, .96, 1, arm=[(30, 60), (50, 70)])
    b += child(1000, 818, 1.0, -1, col="#a8484a") + p6_shadow(1000, 818, 24)
    b += p6_jug(1100, 800, 1.0) + p6_ell if False else ""
    b += g(ell(0, 0, 54, 20, "#7a5a2a") + ell(0, -18, 54, 26, "#9a7a3a") + "".join(circ(-30 + 12 * k, -34 + (k % 2) * 4, 12, c) for k, c in enumerate(("#6a2c78", "#8aa04a", "#5a2a6a", "#7a3a8a", "#8aa04a", "#6a2c78", "#5a2a6a"))), 1080, 812)
    b += ILY(1300, 850, 1.1, -1, hat=None, arm=[(50, 60), (90, 76)], arm2=[(40, 80), (84, 90)])
    b += p6_jug(1300 - 100 * 1.1, 850 - 190 * 1.1, 1.0) + path("M1186 624 Q1176 650 1190 672", "none", "#bfe0f0", 4)
    return svg(b)


# ------------------------------------------------------------------ 118
def pic118():
    b = vgrad(0, 0, W, 520, "#4a9ee0", "#cfe8f8") + mountains(base=360, seed=31, far="#a8bcd8", mid="#7a96b8", snow="#ffffff", sky=("#4a9ee0", "#cfe8f8"))
    b += vgrad(0, 360, W, 540, "#8aa850", "#5a8a3a")
    b += "".join(p6_peach(80 + k * 280, 390, 140, k) for k in range(6))
    b += p6_vineband(500, 110, 1)
    b += p6_arba(250, 548, .5, flip=1) + p6_ox(420, 546, .5, 1)
    for k, x in enumerate((640, 900)):
        b += p6_rot(GIRL(x, 536, .5, 1, dress=("#b8506c", "#4a6a9a")[k], kerchief="#fff"), 0, x, 536)
    b += NAZ(560, 540, .5, -1, arm=[(18, 40), (30, 70)], arm2=[(14, 80), (30, 70)]) + ell(584, 508, 20, 12, "#8a6a30")
    b += p6_vineband(650, 112, 2)
    for x, c, k in ((300, "#c9923e", "#e9e1d0"), (560, "#7a4a8a", "#fff"), (830, "#4a8a6a", "#f0ead8")):
        b += p6_rot(GIRL(x, 690, .78, 1, dress=c, kerchief=k, arm=[(30, 60), (52, 100)]), 6, x, 690) + ell(x + 56, 680, 20, 10, "#6a2c78")
    b += MAR(1100, 692, .8, -1, arm=[(30, 60), (50, 100)]) + g(ell(0, 0, 36, 14, "#8a6a30") + "".join(circ(-20 + 10 * i, -8, 9, "#5a2a6a") for i in range(5)), 1020, 690)
    b += COS(1330, 690, .75, -1, coat="#5a4a38", arm=[(30, 60), (60, 80)]) + ell(1380, 612, 36, 20, "#8a6a30") + "".join(circ(1360 + 9 * i, 604, 9, "#5a2a6a") for i in range(5))
    b += p6_vineband(800, 112, 3)
    b += UST(1400, 855, 1.08, -1, arm=[(30, 50), (60, 20)], tilt=-8) + p6_vineband(910, 60, 4, 0, 760)
    b += p6_gsit(GIRL, 200, 872, 1.0, 1, dress="#b8506c", kerchief="#fff")
    return svg(b)


# ------------------------------------------------------------------ 119
def pic119():
    b = vgrad(0, 0, W, 600, "#a8d8f4", "#fff6d0") + vgrad(0, 520, W, 380, "#b8d070", "#7aa044")
    b += "".join(p6_vineband(540, 90, 7)) if False else p6_vineband(540, 90, 7)
    b += p6_peach(120, 640, 360, 5) + p6_peach(1500, 640, 340, 6) + tufts(5, 640, 880, 40, "#4a7a34")
    ax, ay, asc = 800, 850, 1.7
    b += g(line(-190, -214, -340, -30, "#5a3a24", 12), ax, ay, asc)
    wx = ax + 360
    b += rect(ax - 215 * asc, ay - 232 * asc, 430 * asc, 26 * asc, "#6a4a2c") if False else ""
    # shade under the bed
    b += rect(ax - 380, ay - 232 * asc, 940, 232 * asc + 4, "#14301c", 0, op(.55)) + vgrad(ax - 380, ay - 232 * asc, 940, 232 * asc, "#0a1a10", "#1a3a22") if False else ""
    b += rect(ax - 380, ay - 232 * asc + 8, 940, 232 * asc - 8, "#173222", 0, op(.7)) + ell(ax + 50, ay, 520, 40, "#0a1a10", op(.5))
    b += rect(ax - 370, ay - 232 * asc, 930, 40, "#6a4a2c") + rect(ax - 370, ay - 232 * asc - 40, 930, 12, "#7a5a36") + "".join(rect(ax - 370 + k * 98, ay - 232 * asc - 70, 12, 40, "#7a5a36") for k in range(10))
    b += circ(wx, ay - 150, 150, "none", 'stroke="#4a2e1c" stroke-width="20"') + circ(wx, ay - 150, 20, "#4a2e1c") + "".join(line(wx, ay - 150, wx + 150 * math.cos(k * math.pi / 5), ay - 150 + 150 * math.sin(k * math.pi / 5), "#5a3a24", 8) + line(wx, ay - 150, wx - 150 * math.cos(k * math.pi / 5), ay - 150 - 150 * math.sin(k * math.pi / 5), "#5a3a24", 8) for k in range(5))
    b += ell(660, 818, 260, 26, "#c8a860") + ell(660, 812, 240, 20, "#e0c47a")
    b += ell(700, 820, 370, 28, "#c8a860") + ell(700, 814, 350, 22, "#e0c47a")
    mx, my = 560, 796
    b += ell(mx + 10, my - 22, 130, 26, "#b8506c") + ell(mx - 70, my - 26, 40, 30, "#b8506c") + ell(mx + 140, my - 14, 30, 11, "#c9a080") + ell(mx + 150, my - 12, 12, 8, INK)
    b += ell(mx - 140, my - 32, 28, 22, SKIN) + rect(mx - 170, my - 54, 56, 26, "#f4f0e4", 8) + path(f"M{mx-96} {my-30} q10 14 4 30", "none", "#f4f0e4", 8) + path(f"M{mx-50} {my-28} L{mx+30} {my-14}", "none", "#e4b89a", 14)
    kx, ky = 620, 850
    b += ell(kx, ky - 16, 52, 16, "#a8484a") + circ(kx - 56, ky - 22, 18, SKIN) + path(f"M{kx-74} {ky-30} q18 -20 36 -2 Z", "#8a6a44") + ell(kx + 58, ky - 12, 14, 7, SKIN2) + circ(kx - 52, ky - 22, 2, INK)
    ux, uy = 960, 818
    b += ell(ux + 20, uy - 20, 110, 22, "#c9923e") + line(ux + 90, uy - 30, ux + 150, uy - 120, "#c9923e", 30) + ell(ux + 156, uy - 128, 14, 9, SKIN2)
    b += line(ux + 30, uy - 26, ux - 80, uy - 62, "#c9923e", 46) + line(ux - 76, uy - 48, ux - 64, uy - 6, "#c9923e", 16) + circ(ux - 62, uy - 4, 9, SKIN)
    b += circ(ux - 112, uy - 92, 28, SKIN) + path(f"M{ux-142} {uy-86} C{ux-146} {uy-130} {ux-96} {uy-136} {ux-84} {uy-96} C{ux-100} {uy-104} {ux-120} {uy-98} {ux-124} {uy-70} Z", "#b03a3a") + circ(ux - 122, uy - 94, 2.6, INK) + path(f"M{ux-130} {uy-78} q10 10 22 2", "none", "#7a2a2a", 3)
    b += "".join(circ(700 + k * 50, 400 + (k * 37) % 120, 1.6, "#222", op(.6)) for k in range(14))
    b += ell(180, 840, 140, 22, "#fff6b0", op(.3)) + ell(1450, 850, 140, 22, "#fff6b0", op(.3))
    return svg(b)


# ------------------------------------------------------------------ 120
def pic120():
    b = vgrad(0, 0, W, 900, "#173222", "#2a4a2c") + vgrad(0, 0, W, 130, "#6a4a2c", "#4a3220")
    b += "".join(rect(k * 160, 0, 8, 130, "#2a1a10", 0, op(.6)) for k in range(10))
    wx = 1240
    b += circ(wx, 380, 360, "none", 'stroke="#3a2418" stroke-width="30"') + circ(wx, 380, 36, "#3a2418") + "".join(line(wx, 380, wx + 360 * math.cos(k * math.pi / 5), 380 + 360 * math.sin(k * math.pi / 5), "#4a3220", 16) + line(wx, 380, wx - 360 * math.cos(k * math.pi / 5), 380 - 360 * math.sin(k * math.pi / 5), "#4a3220", 16) for k in range(5))
    b += rect(0, 760, W, 140, "#1a3a1c") + ell(800, 830, 760, 70, "#c8a860") + ell(800, 826, 720, 56, "#e0c47a")
    b += "".join(ell(x, 880, 120, 28, "#fff6b0", op(.28)) for x in (80, 1500)) + p6_dapple(9, 12, 80, 1520, 130, 760, "#d8f0a0", .22)
    mx = 930
    b += p6_gsit(MAR, mx, 830, 1.4, -1, arm=[(44, 40), (22, -26)], tilt=-8)
    b += rect(mx - 78, 396, 80, 30, "#f4f0e4", 12) if False else ""
    b += p6_gsit(UST, 620, 830, 1.4, 1, rot=30, arm=[(10, 60), (-6, 110)], arm2=[(20, 80), (60, 120)], tilt=4)
    return svg(b)


PICS = {
    "101_beletsky_hut_interior_rugs": pic101,
    "102_girls_climb_ladder_beletsky_hut": pic102,
    "103_ustenka_prayer_honey_chikhir": pic103,
    "104_party_beletsky_maryanka": pic104,
    "105_beletsky_chatter_ustenka": pic105,
    "106_olenin_maryanka_corner_close": pic106,
    "107_olenin_walk_home_night": pic107,
    "108_olenin_rooted_stanitsa_life_day": pic108,
    "109_lukashka_rides_to_olenin": pic109,
    "110_lukashka_olenin_talk_gate": pic110,
    "111_lukashka_at_window_old_woman": pic111,
    "112_olenin_sad_betrothal_lights": pic112,
    "113_eroshka_drunk_staggers_in": pic113,
    "114_eroshka_dances_laughing": pic114,
    "115_eroshka_snatches_gun_night": pic115,
    "116_august_gardens_heat_wide": pic116,
    "117_cornet_family_dinner_arba": pic117,
    "118_grape_harvest_vineyard_work": pic118,
    "119_girls_asleep_under_arba": pic119,
    "120_ustenka_teases_maryanka": pic120,
}

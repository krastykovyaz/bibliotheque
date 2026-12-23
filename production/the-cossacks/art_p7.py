#!/usr/bin/env python3
"""The Cossacks, pictures 121-140 (part 7)."""
from chars import *
import math


# ---------------------------------------------------------------- helpers
def p7_sky(b, *c): return vgrad(0, 0, W, b, *c)
def p7_ground(y, *c): return vgrad(0, y, W, H - y, *c)
def p7_dim(o, col="#0a1030"): return rect(0, 0, W, H, col, 0, op(o))
def p7_shadow(x, y, rx, o=.3): return ell(x, y, rx, rx * .1, "#000", op(o))


def p7_hold(obj, x, y, s, flip, ax, ay, sit=False, tall=1.0):
    """obj(px, py) drawn at the hand (ax, ay from the shoulder) of a figure."""
    sh = (-100 if sit else -140 * tall) - 122 * tall
    return g(obj(ax, sh + ay), x, y, s, flip)


def p7_gun(x, y, s, flip=1):
    return g(path("M22 -146 L-46 -306", "none", "#2a2018", 7) + path("M22 -146 L10 -176", "none", "#6a4026", 13), x, y, s, flip)


def p7_bag(x, y, s, flip=1):
    return g(path("M-10 -262 L-30 -128", "none", "#6a4a2c", 5) + path("M-52 -150 L-10 -150 L-16 -104 L-48 -106 Z", "#b89a60"), x, y, s, flip)


def p7_dog(x, y, s=1.0, flip=1, col="#6a5a48", sleep=False):
    if sleep:
        b = ell(0, -22, 52, 24, col) + circ(46, -18, 17, col) + ell(58, -12, 12, 8, "#3a2e24") + path("M-40 -12 C-70 -10 -66 -36 -44 -34", "none", col, 12) + path("M38 -30 q4 -18 16 -8", "none", "#3a2e24", 8)
    else:
        b = "".join(line(a, -30, a + d, -2, col, 10) for a, d in ((-34, -4), (-20, 2), (26, -2), (38, 4)))
        b += ell(0, -44, 52, 22, col) + ell(54, -70, 18, 15, col) + path("M70 -72 l22 6 l-4 12 l-20 -2 Z", "#3a2e24") + path("M44 -82 l-4 -20 l14 10 Z", "#3a2e24")
        b += path("M-50 -52 q-28 -16 -34 -42", "none", col, 9) + circ(60, -74, 2.6, INK)
    return g(b, x, y, s, flip)


def p7_arba(x, y, s=1.0):
    """A big two-wheeled cart standing on its shafts; the near wheel at the right end of the bed."""
    b = path("M-330 -332 L-570 -32", "none", "#6a4a2c", 14) + path("M-290 -332 L-530 -28", "none", "#6a4a2c", 11)
    b += rect(-330, -352, 500, 22, "#7a5a34", 4) + rect(-330, -420, 500, 10, "#6a4a2c") + "".join(rect(-330 + k * 83, -420, 10, 70, "#6a4a2c") for k in range(7))
    b += ell(-90, -358, 200, 26, "#d8bc62") + rect(-262, -332, 12, 332, "#6a4a2c")
    b += circ(150, -170, 164, "none", 'stroke="#5a3a24" stroke-width="18"') + circ(150, -170, 150, "none", 'stroke="#3a2414" stroke-width="3"')
    b += "".join(line(150, -170, 150 + 156 * math.cos(k * math.pi / 6), -170 + 156 * math.sin(k * math.pi / 6), "#6a4a2c", 9) for k in range(12)) + circ(150, -170, 22, "#3a2414")
    return g(b, x, y, s)


def p7_bench(x0, x1, y, h, col="#6a4a2c"):
    return rect(x0, y - h, x1 - x0, 16, col, 4) + rect(x0 + 14, y - h + 10, 12, h - 10, col) + rect(x1 - 26, y - h + 10, 12, h - 10, col)


def p7_mound(x0, x1, y, h, col="#a4825a"):
    return rect(x0, y - h, x1 - x0, h, col, 38) + ell((x0 + x1) / 2, y, (x1 - x0) / 2, 10, "#00000030")


def p7_canopy(seed, x0, x1, y0, y1, n, cols=("#4f7a34", "#5f8a3a", "#3f6a2c"), fruit="#cfd870", nf=0):
    r = R(seed)
    b = "".join(ell(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(40, 90), r.uniform(26, 52), r.choice(cols)) for _ in range(n))
    for _ in range(nf):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1 + 40)
        b += line(x, y - 14, x, y, "#3a5a28", 3) + ell(x, y + 12, 10, 14, fruit)
    return b


def p7_vinerow(y, seed, h=120, sc=1.0, cols=("#6a8a34", "#8a9a3a", "#a8a040"), x0=-40, x1=W + 40, fruit=True):
    r = R(seed)
    b = "".join(rect(x, y - h * 1.3, 8 * sc, h * 1.3, "#4a3220") for x in range(int(x0), int(x1), int(130 * sc)))
    b += line(x0, y - h * 1.15, x1, y - h * 1.15, "#3a2818", 3 * sc)
    for _ in range(int((x1 - x0) / (30 * sc))):
        b += ell(r.uniform(x0, x1), y - r.uniform(.12, 1.1) * h, r.uniform(28, 52) * sc, r.uniform(20, 36) * sc, r.choice(cols))
    if fruit:
        for _ in range(int((x1 - x0) / (90 * sc))):
            x, yy = r.uniform(x0, x1), y - r.uniform(.1, .45) * h
            b += ell(x, yy, 9 * sc, 15 * sc, "#5a2a58") + ell(x + 10 * sc, yy + 6 * sc, 8 * sc, 13 * sc, "#6a3068")
    return b


def p7_bunch(x, y, s=1.0):
    """A bunch of purple grapes hanging from (x, y)."""
    b = path("M0 -70 L0 0", "none", "#4a3a20", 8) + path("M-70 -60 C-40 -110 30 -110 70 -62 C30 -80 -30 -80 -70 -60 Z", "#5a7a2c") + path("M0 -66 C-20 -130 40 -150 80 -110 C50 -100 20 -90 0 -66 Z", "#6a8a34")
    for i in range(7):
        for k in range(7 - i):
            b += circ((k - (6 - i) / 2) * 33, 14 + i * 29, 17, "#5a2a6a" if (i + k) % 2 else "#6a3478")
            b += circ((k - (6 - i) / 2) * 33 - 5, 8 + i * 29, 4, "#c8a8d8", op(.6))
    return g(b, x, y, s)


def p7_cup(x, y, s=1.0):
    return g(path("M-18 -24 L18 -24 C16 -2 8 6 0 6 C-8 6 -16 -2 -18 -24 Z", "#c9c2b0") + ell(0, -24, 18, 4, "#8a1a2a") + rect(-3, 4, 6, 8, "#c9c2b0") + ell(0, 14, 14, 3, "#c9c2b0"), x, y, s)


def p7_rider(x, y, hs, fn, ms, flip=1, col="#6a3c24", **k):
    return fn(x + 8 * hs * flip, y - 62 * hs, ms, flip, **k) + horse(x, y, hs, flip, col)


_DR = ["#c8445a", "#3f7fb8", "#e0a030", "#7a4a9a", "#3a9a6a", "#d86a3a", "#b8506c"]
_KC = ["#f3efe6", "#f3efe6", "#d8483a", "#f0d060", "#e8e0f0"]
_MC = ["#8a3a2a", "#2a5a8a", "#5a7a3a", "#9a6a2a", "#6a4a7a", "#a8483a"]


def p7_crowd(seed, n, x0, x1, y0, y1, s0, s1, flip=None, pw=.5):
    r = R(seed)
    items = []
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        s = s0 + (y - y0) / max(1, y1 - y0) * (s1 - s0)
        f = flip or r.choice((1, -1))
        if r.random() < pw:
            o = GIRL(x, y, s, f, dress=r.choice(_DR), kerchief=r.choice(_KC))
        else:
            o = COS(x, y, s, f, coat=r.choice(_MC), hat_col=r.choice(("#2a2018", "#4a3a2c", "#e8e2d0")))
        items.append((y, o))
    return "".join(o for _, o in sorted(items, key=lambda t: t[0]))


def p7_huts(y, xs, s, seed=1, roof="#a8923c"):
    r = R(seed)
    return "".join(hut(x, y + r.uniform(-8, 8), s, wall_=r.choice(["#cdbd96", "#d9cdb0", "#c4b08a", "#e0d4b4"]), roof=roof) for x in xs)


def p7_office(x, y, s=1.0):
    b = rect(-300, -220, 600, 220, "#e6d8b8") + path("M-330 -216 L-270 -300 L270 -300 L330 -216 Z", "#8a4a34") + rect(-300, -30, 600, 30, "#00000022")
    for dx in (-250, -170, 110, 190):
        b += rect(dx, -170, 50, 70, "#4a5870") + line(dx + 25, -170, dx + 25, -100, "#e6d8b8", 4) + rect(dx - 6, -104, 62, 8, "#cdbd96")
    b += rect(-40, -150, 80, 150, "#5a3a24") + rect(-62, -162, 124, 12, "#8a6a44") + line(250, -300, 250, -400, "#3a2a20", 6) + path("M250 -398 L312 -380 L250 -362 Z", "#c0392b")
    return g(b, x, y, s)


def p7_shop(x, y, s=1.0):
    b = rect(-170, -210, 340, 210, "#8a6a44") + rect(-150, -160, 300, 160, "#3a2a20")
    cols = ["#c8445a", "#3f7fb8", "#e0a030", "#3a9a6a"]
    b += "".join(path(f"M{-190+k*48} -214 L{-142+k*48} -214 L{-138+k*48} -158 L{-186+k*48} -158 Z", cols[k % 4]) for k in range(8))
    b += "".join(rect(-136 + k * 50, -156, 36, 110, cols[(k + 1) % 4]) + rect(-136 + k * 50, -120, 36, 10, "#ffffff", 0, op(.5)) for k in range(6))
    b += rect(-180, -52, 360, 16, "#6a4a2c") + rect(-170, -36, 340, 36, "#5a3a24")
    return g(b, x, y, s)


def p7_barrel(x, y, s=1.0):
    b = path("M-34 0 C-48 -30 -48 -60 -34 -90 L34 -90 C48 -60 48 -30 34 0 Z", "#8a5a34") + ell(0, -90, 34, 9, "#a8744a")
    b += "".join(path(f"M-{w} {yy} L{w} {yy}", "none", "#3a2a20", 6) for yy, w in ((-70, 44), (-22, 44)))
    return g(b, x, y, s)


def p7_carpet(x, y, w, h, c1="#8a2a34", c2="#d8a848"):
    b = rect(x, y, w, h, c1) + rect(x + 10, y + 10, w - 20, h - 20, "none", 0, f'stroke="{c2}" stroke-width="5"')
    for k in range(3):
        b += path(f"M{x+w/2} {y+h*(.2+.28*k)-26} L{x+w/2+26} {y+h*(.2+.28*k)} L{x+w/2} {y+h*(.2+.28*k)+26} L{x+w/2-26} {y+h*(.2+.28*k)} Z", c2, e=op(.8))
    return b + "".join(line(x + k * w / 10, y + h, x + k * w / 10, y + h + 18, c2, 4) for k in range(11))


def p7_weapons(x, y):
    b = path(f"M{x} {y} C{x+30} {y+60} {x+30} {y+130} {x+4} {y+190}", "none", "#c9c2b0", 7) + rect(x - 8, y - 16, 16, 40, "#3a2418", 3)
    b += path(f"M{x+60} {y+10} L{x+130} {y+60}", "none", "#2a2018", 8) + path(f"M{x+60} {y+10} L{x+30} {y-14}", "none", "#7a4a2c", 14)
    b += path(f"M{x+80} {y+100} L{x+120} {y+190}", "none", "#c9c2b0", 6) + rect(x + 74, y + 88, 14, 26, "#3a2418", 3)
    return b


def p7_icon(x, y):
    return glow(x + 30, y + 40, 150, "#ffc873", .5) + rect(x, y, 60, 80, GOLD, 4) + rect(x + 8, y + 8, 44, 64, "#7a2a22") + circ(x + 30, y + 30, 12, "#e4b89a") + path(f"M{x+14} {y+68} Q{x+30} {y+40} {x+46} {y+68} Z", "#3a5a8a") + circ(x + 30, y + 98, 5, "#ff9a3c")


def p7_smoke(seed, x0, x1, y0, y1, n=10):
    r = R(seed)
    return "".join(ell(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(60, 130), r.uniform(18, 34), "#b8aca0", op(f"{r.uniform(.08, .2):.2f}")) for _ in range(n))


def p7_ladder(x1, y1, x2, y2, n=7):
    b = line(x1, y1, x2, y2, "#6a4a2c", 7) + line(x1 + 44, y1, x2 + 44, y2, "#6a4a2c", 7)
    return b + "".join(line(x1 + (x2 - x1) * k / n, y1 + (y2 - y1) * k / n, x1 + 44 + (x2 - x1) * k / n, y1 + (y2 - y1) * k / n, "#8a6a40", 6) for k in range(1, n))


def p7_scribble(x, y, w, rows, col="#4a3a30"):
    return "".join(path(f"M{x} {y+k*14} q{w*.25:.0f} -5 {w*.5:.0f} 0 t{w*.5:.0f} 0", "none", col, 2) for k in range(rows))


# ---------------------------------------------------------------- 121
def p7_121():
    b = mountains(500, 7, "#dba6aa", "#bd8c9e", "#fdeee8", ("#f3a8a2", "#fbe0c4"))
    b += hill(540, "#9aa056", 3, 12) + p7_ground(590, "#a3a85a", "#5c7036") + hut(1380, 610, .6) + fence(0, W, 650, 90, "#8a7448", 4)
    b += tree(140, 690, 400, "#3a2a20", ("#6a8a3c", "#7a9a46", "#5a7a34"), 5) + tufts(3, 680, 880, 46, "#4a6a2c")
    b += p7_shadow(870, 806, 420) + p7_arba(870, 800, 1.25) + p7_bench(560, 1110, 800, 124)
    b += woman(740, 800, 1.15, 1, dress="#b8506c", hair="#2a1a16", style="bun", sit=True, wide=1.05, arm=[(26, 56), (48, 100)], tilt=8)
    b += g(ell(74, -116, 30, 8, "#f3efe6"), 740, 800, 1.15)
    b += UST(960, 800, 1.1, 1, sit=True, arm=[(52, 60), (76, 118)], arm2=[(44, 66), (70, 122)], tilt=-4)
    b += p7_canopy(11, -50, 1650, -10, 150, 28, nf=16) + p7_canopy(12, -40, 220, 120, 340, 9, nf=4) + p7_canopy(13, 1380, 1650, 120, 330, 9, nf=4)
    return svg(b + rect(0, 0, W, H, "#ff9aa0", 0, op(.13)))


# ---------------------------------------------------------------- 122
def p7_122():
    b = mountains(470, 21, "#c8b098", "#a89070", "#fff4e0", ("#f3b25a", "#fbe2a6")) + glow(110, 520, 560, "#fff0b0", .85) + circ(110, 520, 44, "#fff6d0")
    b += hill(510, "#8a9a46", 4, 12) + p7_ground(560, "#b4b64a", "#5a7a2a") + fence(0, W, 640, 80, "#8a7448", 6) + tufts(5, 650, 880, 50, "#6a8a2a")
    b += tree(250, 840, 780, "#3a2a20", ("#5a8a34", "#6a9a3a", "#4a7a2c"), 9)
    b += p7_shadow(1180, 800, 420, .25) + p7_arba(1180, 790, 1.1) + p7_bench(900, 1300, 790, 118)
    b += p7_canopy(31, 790, 1400, 336, 410, 12, ("#5a9a34", "#6aaa3a", "#4a8a2c"), nf=0)
    b += MAR(1000, 790, 1.05, -1, sit=True) + UST(1180, 790, 1.05, -1, sit=True, arm=[(40, 50), (56, 90)])
    b += ell(560, 830, 140, 12, "#000", op(.25)) + OLEN(450, 810, 1.1, 1, arm=[(14, 66), (22, 116)]) + p7_gun(450, 810, 1.1, 1)
    b += p7_canopy(32, -40, 600, -10, 120, 12, ("#5a8a34", "#6a9a3a")) + p7_canopy(33, 700, 1650, -10, 90, 12, ("#5a8a34", "#6a9a3a"))
    return svg(b + rect(0, 0, W, H, "#ffa030", 0, op(.1)))


# ---------------------------------------------------------------- 123
def p7_123():
    b = mountains(480, 23, "#b08aa0", "#8a6f8c", "#f6d8d0", ("#6d6fa8", "#f2a05a")) + glow(1150, 470, 520, "#ffd890", .8) + circ(1150, 470, 40, "#fff0c0")
    b += p7_ground(500, "#8a8a3c", "#3e4a22") + fence(0, W, 540, 90, "#5a4630", 8)
    b += p7_vinerow(600, 1, 110, .7, ("#c8a43c", "#a89a38", "#d8b84a")) + MAR(1190, 645, .78, -1, dress="#4a72b8")
    b += p7_vinerow(660, 2, 130, .8, ("#c8a43c", "#a89a38", "#d8b84a"))
    b += p7_canopy(5, 60, 640, 120, 330, 16, ("#c8a43c", "#d8b84a", "#a8982c")) + p7_bunch(410, 400, .34)
    b += OLEN(330, 850, 1.15, 1, arm=[(34, -20), (62, -70)])
    b += path("M700 560 C740 600 780 580 820 640", "none", "#5a7a2c", 10) + p7_bunch(780, 600, 1.1) + p7_canopy(6, 640, 960, 540, 600, 6, ("#c8a43c", "#d8b84a", "#a8982c"))
    return svg(b + rect(0, 0, W, H, "#ff9030", 0, op(.1)))


# ---------------------------------------------------------------- 124
def p7_124():
    b = mountains(470, 24, "#6a5a8a", "#4a4670", "#b8a8c8", ("#2a2a5a", "#e0906a")) + moon(300, 150, 30)
    b += p7_ground(500, "#4a4c3a", "#1e2418") + p7_vinerow(580, 3, 130, .8, ("#5a7a34", "#6a8a3a", "#4a6a2c")) + tufts(8, 700, 880, 30, "#3a4a24")
    b += UST(1330, 700, .95, -1, arm=[(10, 70), (30, 40)])
    b += p7_vinerow(710, 4, 150, 1.0, ("#5a7a34", "#6a8a3a", "#4a6a2c"), x0=1150, x1=W + 40)
    b += p7_shadow(660, 836, 100, .4) + p7_shadow(940, 836, 100, .4)
    b += OLEN(640, 830, 1.1, 1, arm=[(36, -6), (26, -50)], tilt=10) + MAR(960, 830, 1.1, -1, arm=[(6, 72), (44, 52)], arm2=[(-4, 66), (34, 58)])
    return svg(b + p7_dim(.2, "#1a1040"))


# ---------------------------------------------------------------- 125
def p7_125():
    b = mountains(470, 25, "#7a6a9a", "#5a5078", "#c8b0c8", ("#5a5a96", "#f0a878")) + hill(500, "#4a5a38", 2, 12) + p7_ground(540, "#7a7a48", "#3a4228")
    b += forest_wall(580, 8, ("#2a3a2a", "#33452e", "#22331f"), 260, W, 20) + fence(0, W, 660, 70, "#5a4630", 5) + tufts(2, 700, 880, 40, "#4a5a30")
    b += hut(1130, 770, 1.55, lit=False) + rect(1084, 528, 77, 155, "#e8a850") + rect(1106, 590, 36, 93, "#4a72b8") + circ(1124, 582, 13, "#e4b89a") + path("M1110 578 C1112 562 1138 562 1140 578 Z", "#efe9dc") + rect(1070, 528, 16, 155, "#3a2418")
    b += glow(1124, 610, 200, "#ffc060", .5)
    b += p7_dog(560, 810, .9, 1) + OLEN(370, 810, 1.05, 1) + p7_gun(370, 810, 1.05, 1) + p7_bag(370, 810, 1.05, 1)
    b += VAN(1430, 810, 1.0, -1)
    return svg(b + p7_dim(.16, "#1a1040") + glow(1124, 610, 220, "#ffc060", .35))


# ---------------------------------------------------------------- 126
def p7_126():
    b = p7_sky(560, "#070c24", "#101c44", "#1c2c58") + stars(7, 70, 380) + moon(1250, 130, 30) + hill(520, "#0e1830", 3, 40) + hill(570, "#0a1224", 9, 20)
    b += forest_wall(620, 5, ("#101e22", "#142428", "#0e1a1c"), 300, W, 20, "#0a0e12") + p7_ground(620, "#1c2430", "#0c1018")
    b += hut(1230, 770, 1.3, lit=True) + fence(0, 900, 700, 70, "#3a3224", 3)
    b += OLEN(520, 820, 1.0, 1, arm=[(70, 40), (150, 64)]) + NAZ(740, 830, .95, -1, hat=papakha("#efe9dc"), arm=[(30, 40), (46, 80)], arm2=[(-40, 10), (-70, -40)])
    b += p7_shadow(520, 826, 70, .5) + p7_shadow(740, 836, 70, .5)
    b += p7_dim(.3, "#0a1230") + glow(1352, 604, 300, "#ffc060", .55) + glow(1079, 604, 220, "#ffc060", .4)
    return svg(b)


# ---------------------------------------------------------------- 127
def p7_127():
    sk = ("#c8b8c0", "#f2cca0")
    b = mountains(400, 27, "#b8a8bc", "#8f86a2", "#fbe8e0", sk) + glow(1250, 420, 420, "#fff0c0", .6) + p7_ground(400, "#cdb67c", "#a38c58") + hill(440, "#bfa86c", 6, 10)
    b += tufts(4, 450, 880, 70, "#8a7a44")
    b += ell(500, 560, 520, 70, "#d8c4a0", op(.5)) + ell(260, 520, 300, 50, "#d8c4a0", op(.5)) + ell(900, 580, 300, 50, "#e0cca8", op(.4))
    b += ell(300, 590, 460, 46, "#b89c68", op(.35)) + ell(160, 540, 300, 36, "#b89c68", op(.3))
    for yy, ss, dx in ((610, .4, 0), (660, .46, 29)):
        for k in range(13):
            x = 30 + k * 58 + dx
            b += man(x, yy, ss, 1, coat="#5a6a58", trousers="#34383a", hat=cap("#4a5a48", "#a03a2a")) + g(path("M22 -146 L8 -330", "none", "#2a2018", 7), x, yy, ss)
    for k, (x, yy, ss, col) in enumerate(((780, 610, .5, "#6a3c24"), (870, 650, .54, "#4a2c1c"), (960, 604, .5, "#7a4a2a"), (1050, 654, .54, "#3a2418"), (1140, 608, .5, "#6a3c24"))):
        b += p7_rider(x, yy, ss, COS, ss * .9, 1, col)
    b += p7_rider(800, 690, .6, OLEN, .55, 1, "#5a3a28", mode="army")
    b += p7_rider(1330, 640, .62, COS, .56, 1, "#cfc8b8", coat="#3a4a6a", hat_col="#e8e2d0") + line(1380, 640, 1380, 380, "#3a2a20", 4) + path("M1380 382 L1430 396 L1380 410 Z", "#c0392b")
    b += tufts(9, 780, 890, 20, "#6a5a30")
    return svg(b)


# ---------------------------------------------------------------- 128
def p7_128():
    b = mountains(450, 28, "#d8dcd8", "#c4cccc", "#fffaf0", ("#f6efc8", "#fbf8e4")) + p7_ground(480, "#e0cc98", "#bfa670") + tufts(6, 520, 880, 40, "#a89a58")
    b += tree(160, 800, 520, "#4a3a28", ("#8a9a54", "#9aaa5c", "#7a8a4a"), 7) + fence(0, 520, 560, 70, "#9a8858", 3)
    b += hut(1080, 800, 1.9, wall_="#d6c8a4") + rect(640, 694, 700, 18, "#7a5a34", 3) + rect(1010, 530, 106, 164, "#1c1410") + rect(1010, 530, 16, 164, "#4a3020")
    b += VAN(1075, 694, .66, -1, tilt=-8, arm=[(14, 50), (24, 70)])
    b += ell(700, 830, 140, 12, "#000", op(.2))
    b += OLEN(770, 800, 1.0, -1, sit=True, mode="home", arm=[(30, 56), (62, 70)]) + g(rect(50, -122, 54, 12, "#7a2a2a", 2) + rect(50, -112, 54, 4, "#efe6d2"), 770, 800, 1.0, -1)
    return svg(b + rect(0, 0, W, H, "#fff2c0", 0, op(.14)))


# ---------------------------------------------------------------- 129
def p7_129():
    b = wall("#3a2a24", "#2a1c18", "#2a1c18", 800)
    b += window(1160, 130, 320, 400, ("#08102c", "#1a2a5a"), rain=False, garden=False, curtain="#4a2430")
    for sx, sy in ((1210, 190), (1300, 250), (1400, 170), (1250, 340), (1420, 400), (1330, 450)):
        b += circ(sx, sy, 2.4, "#fffbe6")
    b += path("M150 190 L520 480", "none", "#2a2018", 9) + path("M150 190 L100 150", "none", "#6a4026", 20) + circ(220, 240, 5, "#3a2a20") + circ(450, 420, 5, "#3a2a20")
    b += rect(80, 560, 180, 14, "#4a3226") + rect(100, 520, 130, 40, "#6a3a2a", 2) + rect(120, 490, 90, 30, "#2a4a6a", 2)
    b += rect(660, 655, 560, 20, "#7a5a3a", 4) + rect(690, 675, 500, 30, "#5a3a24") + rect(700, 705, 20, 130, "#4a2e1c") + rect(1160, 705, 20, 130, "#4a2e1c")
    b += glow(1000, 600, 560, "#ffc873", .5)
    b += man(560, 850, 1.35, 1, coat="#d9d2c2", trousers="#26222a", hair="#2a1d16", moust="#2a1d16", wide=.92, seat="#3a2418", sit=True, arm=[(50, 40), (130, 78)], tilt=16)
    b += path("M720 654 L860 654 L880 640 L742 640 Z", "#f3ecd6") + p7_scribble(752, 645, 100, 3) + line(768, 648, 735, 598, "#e8e0c8", 3)
    b += lamp(1050, 655, 1.0, "#c8603c") + rect(1100, 640, 70, 16, "#2a4a6a", 2) + rect(1106, 626, 58, 14, "#7a2a2a", 2)
    rr = R(2)
    for k in range(7):
        mx, my = 1050 + rr.uniform(-110, 110), 505 + rr.uniform(-70, 90)
        b += ell(mx - 5, my, 8, 4, "#f0eadc", op(.85)) + ell(mx + 5, my, 8, 4, "#f0eadc", op(.85))
    return svg(b + glow(780, 650, 150, "#ffd890", .45))


# ---------------------------------------------------------------- 130
def p7_130():
    b = wall("#6a5038", "#5a4230", "#3a2418", 700)
    b += rect(1330, 200, 190, 520, "#0c1430") + rect(1320, 190, 210, 14, "#2a1a14") + rect(1320, 190, 14, 530, "#2a1a14") + rect(1516, 190, 14, 530, "#2a1a14")
    b += "".join(circ(1370 + k * 40, 260 + (k % 2) * 40, 2.4, "#fffbe6") for k in range(4))
    b += p7_icon(640, 150) + p7_carpet(1000, 240, 200, 280, "#7a2a34") + rect(430, 640, 240, 14, "#4a3226") + rect(450, 618, 200, 24, "#3a2418")
    b += rect(40, 400, 330, 30, "#cfc6b0") + rect(60, 430, 290, 240, "#e2dccb") + path("M140 670 L140 520 Q205 440 270 520 L270 670 Z", "#1c1210") + rect(40, 380, 330, 20, "#b8ae98")
    b += rect(30, 330, 350, 50, "#d8d0bc") + rect(10, 664, 380, 12, "#00000040")
    b += ULI(480, 760, 1.0, 1, sit=True, seat="#5a3a24", arm=[(40, 56), (66, 88)], arm2=[(30, 62), (60, 96)])
    b += "".join(ell(540 + k * 18, 700 - (k % 2) * 6, 11, 14, "#f0e0a0") for k in range(4)) + path("M440 770 L520 770 L510 810 L450 810 Z", "#8a6a3a") + "".join(ell(470 + k * 16, 770, 9, 11, "#f0e0a0") for k in range(4))
    b += table(840, 680, 400) + woman(740, 830, 1.0, 1, dress="#b8506c", hair="#2a1a16", style="bun", wide=1.05, arm=[(40, 50), (84, 88)])
    b += rect(780, 640, 40, 18, "#f3efe6", 3) + candle(900, 672, 1.0)
    b += OLEN(1425, 800, 1.0, -1, hat=None, mode="cossack", arm=[(14, 66), (22, 116)])
    return svg(b + glow(900, 590, 480, "#ffc873", .35) + p7_dim(.1, "#10081a"))


# ---------------------------------------------------------------- 131
def p7_131():
    b = p7_sky(600, "#04081c", "#0c1a42", "#1c2c58") + stars(31, 150, 520)
    b += glow(1180, 150, 200, "#9ab8ff", .35) + "".join(circ(1180 + dx, 150 + dy, 4, "#f4f8ff") for dx, dy in ((0, 0), (22, -12), (44, 4), (-22, 10), (14, 28), (-6, -26), (36, 30)))
    b += hill(560, "#0e1830", 3, 40) + hill(600, "#0a1224", 9, 22) + p7_ground(620, "#1c2430", "#0a0e16")
    b += "".join(tree(1000 + k * 130, 660, 300 + (k % 3) * 40, "#0a0e12", ("#0f1c20", "#12242a", "#0c1618"), 40 + k) for k in range(5))
    b += fence(900, 1650, 700, 70, "#2a2418", 5) + tufts(3, 700, 880, 30, "#1c2a20")
    b += hut(330, 770, 1.5) + rect(435, 538, 72, 60, "#e0a040") + line(471, 538, 471, 598, "#3a2418", 4) + line(435, 568, 507, 568, "#3a2418", 4)
    b += ell(468, 580, 11, 14, "#3a2008") + path("M446 598 Q448 574 468 574 Q490 574 494 598 Z", "#3a2008") + glow(471, 568, 130, "#ffb040", .4)
    b += p7_ladder(560, 760, 590, 520, 8) + p7_dog(880, 810, .9, 1, sleep=True)
    b += OLEN(690, 820, 1.05, -1, mode="cossack") + p7_shadow(690, 826, 70, .5)
    return svg(b + p7_dim(.2, "#0a1230") + glow(471, 568, 160, "#ffb040", .3))


# ---------------------------------------------------------------- 132
def p7_132():
    b = p7_sky(620, "#05091f", "#10204a", "#233664") + stars(41, 100, 480) + moon(1250, 140, 44) + hill(560, "#0e1830", 4, 40)
    b += "".join(tree(1050 + k * 130, 700, 340 + (k % 3) * 50, "#0a0e12", ("#0f1c20", "#12242a", "#0c1618"), 50 + k) for k in range(5)) + p7_ground(690, "#1a2230", "#0a0e16")
    b += rect(0, 0, 940, 700, "#2a2420") + "".join(rect(x, 0, 12, 700, "#1c1814") for x in range(40, 940, 90))
    b += rect(0, 0, 1010, 80, "#1c1410") + path("M0 80 L1050 80 L1010 110 L0 110 Z", "#14100c")
    b += rect(560, 230, 150, 470, "#17110e") + rect(550, 220, 170, 16, "#3a2a1c") + rect(180, 300, 160, 130, "#e0a040") + line(260, 300, 260, 430, "#1c1410", 8) + line(180, 365, 340, 365, "#1c1410", 8)
    b += rect(0, 700, 1320, 40, "#4a3420") + rect(0, 740, 1320, 160, "#1c1410") + rect(980, 80, 22, 620, "#2e2218") + rect(1000, 560, 220, 12, "#2e2218") + "".join(rect(1010 + k * 50, 570, 8, 130, "#2e2218") for k in range(5))
    b += OLEN(430, 735, 1.2, 1, mode="cossack", hat=None, arm=[(50, 40), (96, 20)], arm2=[(40, 30), (92, 4)]) + MAR(1120, 735, 1.2, 1, dress="#cfcab8", arm=[(8, 70), (20, 100)])
    return svg(b + p7_dim(.2, "#0a1230") + glow(1250, 140, 380, "#c8d8ff", .15) + glow(260, 365, 200, "#ffb040", .3))


# ---------------------------------------------------------------- 133
def p7_133():
    b = mountains(380, 31, "#e49aa0", "#c4809c", "#ffeee8", ("#f08c78", "#fbd49c")) + glow(1150, 420, 480, "#ffd890", .6) + p7_ground(400, "#d8b480", "#a88658")
    b += p7_huts(480, range(60, 1640, 230), .5, 5, "#a8823c")
    b += p7_office(520, 600, 1.0) + p7_mound(250, 790, 604, 76)
    b += COS(340, 600, .7, 1, coat="#8a8a84", hat_col="#8a8a84", sit=True, beard=("#e0dcd0", 44), gaz=None) + COS(470, 600, .7, 1, coat="#8a8a84", hat_col="#7a7a74", sit=True, beard=("#e0dcd0", 44), gaz=None) + COS(610, 600, .7, -1, coat="#8a8a84", hat_col="#7a7a74", sit=True, gaz=None)
    b += p7_shop(1330, 604, 1.0) + "".join(p7_barrel(1100 + k * 62, 630 + (k % 2) * 8, .8) for k in range(3))
    b += p7_crowd(5, 30, 60, 1560, 650, 830, .4, .62)
    b += "".join(child(x, y, s, f, c, h) for x, y, s, f, c, h in ((880, 720, 1.1, 1, "#c8445a", FAIR), (960, 740, 1.2, -1, "#3f7fb8", "#8a6a44"), (1040, 716, 1.0, 1, "#e0a030", FAIR)))
    b += circ(920, 640, 6, "#f4efe2") + line(1000, 690, 1030, 640, "#6a4a2c", 5)
    return svg(b + rect(0, 0, W, H, "#ff8a50", 0, op(.1)))


# ---------------------------------------------------------------- 134
def p7_134():
    b = p7_sky(420, "#f2b684", "#f8d8a4") + hill(430, "#a8b070", 3, 14) + glow(1560, 520, 520, "#fff0b0", .7) + p7_ground(520, "#d4b07c", "#a88658")
    b += p7_huts(520, (1180, 1450), .8, 3) + p7_office(540, 600, 1.5)
    b += p7_mound(100, 460, 610, 100) + p7_mound(680, 1010, 610, 100)
    for x in (170, 290, 400):
        b += COS(x, 606, .95, 1, coat="#8a8a84", hat_col="#8a8a84", sit=True, beard=("#e0dcd0", 44), gaz=None)
    for x, f, d, k in ((740, 1, "#c8445a", "#f3efe6"), (860, 1, "#3f7fb8", "#f3efe6"), (960, -1, "#e0a030", "#f3efe6")):
        b += GIRL(x, 606, .95, f, dress=d, kerchief=k, sit=True)
    for xc, y, d1, d2 in ((420, 860, "#7a4a9a", "#3a9a6a"), (900, 880, "#d86a3a", "#b8506c")):
        b += p7_mound(xc - 240, xc + 240, y, 124) + GIRL(xc - 120, y, 1.15, 1, dress=d1, sit=True) + GIRL(xc + 120, y, 1.15, -1, dress=d2, kerchief="#f0d060", sit=True)
    b += GIRL(1130, 800, .8, 1, dress="#c8445a") + COS(1260, 770, .72, -1, coat="#2a5a8a", hat_col="#2a2018", arm=[(30, -10), (60, -70)]) + COS(1380, 800, .76, -1, coat="#9a6a2a", hat_col="#4a3a2c", arm=[(40, 30), (90, 10)]) + g(line(0, 0, 70, -26, "#6a4a2c", 8), 1380, 800, .76, -1)
    b += GIRL(1500, 830, .8, -1, dress="#3a9a6a") + circ(1300, 640, 7, "#f4efe2") + COS(1220, 700, .5, 1, coat="#a8483a") + COS(1500, 700, .5, -1, coat="#5a7a3a") + p7_shadow(1260, 776, 60, .25)
    return svg(b + rect(0, 0, W, H, "#ff9a40", 0, op(.1)))


# ---------------------------------------------------------------- 135
def p7_135():
    b = mountains(420, 41, "#a9bcd0", "#7f97b2", "#f4f6fa", ("#9ec6e6", "#eef0ec")) + hill(470, "#8a9a50", 3, 10) + p7_ground(520, "#c4b27c", "#8a7a50")
    b += p7_huts(520, (100, 330, 560), .45, 4) + p7_crowd(6, 22, 100, 900, 545, 610, .32, .42)
    b += "".join(rect(x, 700, 18, 92, "#5a4028") for x in (940, 1050, 1180, 1330, 1480, 1540)) + rect(930, 330, 650, 372, "#cdbd96") + path("M900 336 L970 180 L1540 180 L1610 336 Z", "#a8923c")
    b += "".join(line(940 + k * 80, 338, 980 + k * 80, 190, "#8a762c", 3, op(.5)) for k in range(8)) + "".join(line(930 + k * 54, 336, 930 + k * 54, 700, "#b8a880", 3, op(.6)) for k in range(12))
    b += rect(1150, 380, 170, 150, "#2a1c18") + rect(1120, 384, 28, 146, "#6a4a2c") + rect(1322, 384, 28, 146, "#6a4a2c")
    b += BEL(1235, 690, .78, 1, arm=[(50, -10), (80, -70)], tilt=-4)
    b += rect(1130, 528, 210, 174, "#cdbd96") + "".join(line(1130 + k * 54, 530, 1130 + k * 54, 700, "#b8a880", 3, op(.6)) for k in range(5)) + rect(1126, 524, 218, 14, "#6a4a2c")
    b += rect(960, 692, 140, 12, "#7a5a34") + rect(1000, 560, 70, 132, "#5a3a24") + line(950, 792, 986, 696, "#6a4a2c", 7) + line(1000, 792, 1036, 696, "#6a4a2c", 7) + "".join(line(955 + k * 8, 780 - k * 24, 1005 + k * 8, 780 - k * 24, "#8a6a40", 6) for k in range(4))
    b += p7_shadow(450, 806, 80, .3) + OLEN(450, 800, 1.1, 1, tilt=-10)
    return svg(b + rect(0, 0, W, H, "#ffe0a0", 0, op(.08)))


# ---------------------------------------------------------------- 136
def p7_136():
    b = wall("#6a4a38", "#5a3a2a", "#3a2418", 700) + p7_carpet(90, 120, 260, 360) + p7_carpet(1180, 110, 300, 380, "#2a3a6a") + p7_carpet(660, 90, 200, 220, "#6a3a2a")
    b += p7_weapons(430, 150) + p7_weapons(960, 160)
    b += rect(540, 705, 540, 80, "#7a3a30", 14) + rect(550, 705, 520, 20, "#c9923e", 8) + rect(560, 730, 500, 12, "#2a3a6a") + rect(1170, 340, 300, 8, "#3a2418") + "".join(candle(1210 + k * 90, 340, .8) for k in range(3))
    b += path("M1420 800 C1380 760 1390 700 1420 680 L1480 680 C1510 700 1520 760 1480 800 Z", "#8a4a2c") + rect(1430, 660, 40, 24, "#8a4a2c")
    b += ERO(830, 800, 1.2, -1, sit=True, arm=[(50, 30), (100, 40)], arm2=[(30, 40), (60, 70)]) + p7_hold(lambda a, c: p7_cup(a, c + 8, 1.4), 830, 800, 1.2, -1, 100, 40, True, 1.05)
    b += BEL(520, 800, 1.0, 1, arm=[(50, 40), (110, 50)]) + p7_hold(lambda a, c: path(f"M{a-10} {c-26} L{a+14} {c-26} L{a+20} {c+12} L{a-14} {c+12} Z", "#7a3a2a") + path(f"M{a+14} {c-22} L{a+34} {c-14}", "none", "#7a3a2a", 7), 520, 800, 1.0, 1, 110, 50)
    b += OLEN(1250, 800, 1.0, -1, mode="cossack", hat=None, arm=[(40, 40), (72, 10)]) + p7_hold(lambda a, c: path(f"M{a-9} {c-16} L{a+9} {c-16} L{a+5} {c+10} L{a-5} {c+10} Z", "#e8c0c0", e=op(.9)), 1250, 800, 1.0, -1, 72, 10)
    return svg(b + glow(1300, 300, 260, "#ffc873", .45) + p7_dim(.12, "#10081a"))


# ---------------------------------------------------------------- 137
def p7_137():
    b = mountains(400, 37, "#e49aa0", "#c4809c", "#ffeee8", ("#f08c78", "#fbd49c")) + glow(160, 480, 560, "#ffd890", .7) + p7_ground(420, "#d4b07c", "#a88658")
    b += hut(110, 600, 1.3) + hut(470, 560, .8, wall_="#d9cdb0") + p7_huts(500, (1250, 1500), .5, 7) + fence(300, 700, 600, 70, "#8a7448", 3)
    b += p7_crowd(8, 14, 1000, 1560, 620, 700, .48, .56, flip=-1)
    b += ell(700, 805, 300, 36, "#d8b890", op(.5)) + ell(1020, 770, 240, 30, "#d8b890", op(.5))
    b += p7_rider(1000, 770, .9, NAZ, .8, 1, "#4a2c1c", hat=papakha("#efe9dc"), arm=[(40, 50), (66, 80)])
    b += p7_rider(660, 810, 1.0, LUK, .9, 1, "#7a4226", arm=[(40, 50), (66, 80)])
    b += ell(500, 815, 130, 24, "#d8b890", op(.4)) + ell(860, 780, 110, 20, "#d8b890", op(.4))
    return svg(b + rect(0, 0, W, H, "#ff8a40", 0, op(.1)))


# ---------------------------------------------------------------- 138
def p7_138():
    b = mountains(400, 38, "#e49aa0", "#c4809c", "#ffeee8", ("#f4a078", "#fbe0a8")) + p7_ground(420, "#d8b880", "#a88658")
    b += p7_huts(500, (160, 420, 1170, 1440), .55, 9) + p7_office(800, 540, .7)
    b += COS(130, 770, 1.0, 1, coat="#8a8a84", hat_col="#8a8a84", beard=("#e0dcd0", 50), gaz=None, wide=.8, tall=.97, arm=[(18, 62), (30, 100)]) + p7_shadow(130, 776, 60, .3)
    b += horse(330, 790, .9, 1, "#7a4226") + LUK(560, 810, 1.05, 1, arm=[(30, 50), (-80, 20)]) + p7_shadow(560, 816, 70, .3)
    b += p7_crowd(11, 6, 1250, 1560, 650, 700, .5, .56, flip=-1)
    b += UST(1010, 810, 1.0, -1, arm=[(40, 50), (70, 40)]) + MAR(1180, 820, 1.1, -1, dress="#e0829c", arm=[(30, 20), (16, -30)], tilt=-6) + GIRL(1360, 800, .95, -1, dress="#3a9a6a") + GIRL(1480, 830, 1.0, -1, dress="#3f7fb8", kerchief="#d8483a")
    return svg(b + rect(0, 0, W, H, "#ff9a50", 0, op(.1)))


# ---------------------------------------------------------------- 139
def p7_139():
    b = mountains(400, 39, "#e48a90", "#c4708c", "#ffe0d8", ("#f07a60", "#fbc890")) + p7_ground(430, "#c4a468", "#8a7040")
    b += fence(-20, 390, 660, 90, "#8a7448", 2) + fence(752, 960, 660, 90, "#8a7448", 3) + rect(390, 540, 14, 130, "#5a4028") + rect(744, 540, 14, 130, "#5a4028")
    b += path("M398 580 L310 548 L310 650 L398 660", "none", "#6a4a2c", 8) + hut(1280, 730, 2.0) + rect(1220, 408, 100, 200, "#1c1410") + rect(1170, 605, 260, 14, "#7a5a34") + rect(1130, 660, 50, 12, "#7a5a34") + rect(1100, 710, 50, 12, "#7a5a34")
    b += ULI(1270, 606, .64, -1) + glow(1270, 560, 140, "#ffc060", .3)
    b += p7_shadow(560, 786, 190, .3) + horse(560, 780, .95, 1, "#7a4226") + LUK(600, 800, 1.05, 1, arm=[(30, 50), (62, 6)])
    b += p7_shadow(810, 796, 60, .3) + woman(810, 795, .85, -1, dress="#4a8a5a", hair="#d8c8a8", style="scarf", arm=[(30, -10), (24, -40)])
    return svg(b + rect(0, 0, W, H, "#ff7a30", 0, op(.12)))


# ---------------------------------------------------------------- 140
def p7_140():
    b = wall("#4a3426", "#3a2a1e", "#2a1c14", 720) + rect(0, 0, W, 100, "#2a1c14") + "".join(rect(x, 0, 30, 120, "#1c120c") for x in range(80, W, 320))
    b += rect(1470, 260, 130, 460, "#0c1430") + "".join(circ(1500 + k * 30, 320 + k * 20, 2.2, "#fffbe6") for k in range(3)) + p7_icon(150, 130) + p7_icon(700, 120)
    b += p7_weapons(500, 220) + p7_smoke(3, 400, 1300, 130, 330, 12)
    b += ULI(420, 830, 1.05, 1, arm=[(40, 20), (84, -4)], arm2=[(30, 50), (50, 90)]) + p7_hold(lambda a, c: path(f"M{a-12} {c-34} L{a+14} {c-34} L{a+18} {c+10} L{a-14} {c+10} Z", "#8a4a2c") + path(f"M{a+14} {c-30} q18 6 4 24", "none", "#8a4a2c", 6), 420, 830, 1.05, 1, 84, -4)
    b += LUK(780, 830, 1.1, -1, arm=[(36, -6), (24, -50)], tilt=14) + p7_hold(lambda a, c: p7_cup(a, c + 6, 1.3), 780, 830, 1.1, -1, 24, -50)
    b += NAZ(1130, 800, 1.0, -1, arm=[(34, -20), (40, -80)]) + COS(1360, 800, 1.0, -1, coat="#5a7a3a", hat_col="#4a3a2c", arm=[(34, -10), (46, -70)])
    b += table(1250, 720, 500, 160) + rect(1140, 690, 20, 40, "#d8e0e8", 3) + p7_cup(1330, 716, 1.0) + p7_cup(1380, 722, 1.0) + candle(1250, 712, 1.0)
    b += VAN(1540, 800, .66, 1, coat="#a8484a", arm=[(30, -10), (40, -50)]) + circ(1572, 590, 5, "#f0d060")
    return svg(b + glow(1250, 600, 440, "#ffc873", .35) + p7_dim(.1, "#10081a"))


PICS = {
    "121_maryanka_pensive_smile": p7_121,
    "122_olenin_gun_arba_girls": p7_122,
    "123_olenin_vine_rows_sunset": p7_123,
    "124_olenin_ashamed_vineyard": p7_124,
    "125_olenin_hunting_dusk_returns": p7_125,
    "126_nazarka_blackmail_yard": p7_126,
    "127_cossacks_raid_column_rides_out": p7_127,
    "128_olenin_restless_porch_day": p7_128,
    "129_olenin_letter_lamp_close": p7_129,
    "130_landlords_hut_candle_sewing": p7_130,
    "131_olenin_alone_dark_yard": p7_131,
    "132_olenin_maryanka_dark_porch": p7_132,
    "133_holiday_square_sunset": p7_133,
    "134_cossack_women_circles_lapta": p7_134,
    "135_beletsky_window_square": p7_135,
    "136_beletsky_hut_wine_eroshka": p7_136,
    "137_lukashka_nazarka_ride_into_square": p7_137,
    "138_lukashka_greets_maryanka_square": p7_138,
    "139_lukashka_horse_home_stepka": p7_139,
    "140_lukashka_toast_mother": p7_140,
}

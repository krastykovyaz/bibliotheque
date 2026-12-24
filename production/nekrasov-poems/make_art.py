#!/usr/bin/env python3
"""The illustrations of Selected Poems by Nekrasov: art/*.svg (1600x900) and the two covers (3000x3000). Run in this folder."""
import math, os
from art_base import *
from art_base import _ids

BIRCH = ("#7f9a52", "#95ad62", "#6b8646")
GOLDEN = ("#c9982f", "#d9b04a", "#b07a28", "#b85a2a")
SNOW = "#e8edf2"


def sky(*c): return vgrad(0, 0, W, H, *c)
def sun(x, y, r=60, c="#ffe9a8"): return glow(x, y, r * 6, c, .6) + circ(x, y, r, c)
def moon(x, y, r=46): return glow(x, y, r * 7, "#dfe6f0", .5) + circ(x, y, r, "#eef0e0") + circ(x - 12, y - 8, r * .2, "#d6d8c4")


def stars(seed, n=90, h=420, w=W):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, h), r.uniform(1, 2.6), "#f3ecd0", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(n))


def birch(x, y, s=1.0, seed=1, cols=BIRCH):
    b = path("M-11 0 L-5 -300 L6 -300 L13 0 Z", "#e8e4d8")
    r = R(seed)
    b += "".join(line(-8, (a := -r.uniform(14, 280)), r.uniform(-1, 7), a - 2, "#3a3630", 3) for _ in range(16))
    if cols:
        b += crown(0, -330, 88, 120, cols, seed, 80) + crown(-40, -240, 40, 50, cols, seed + 3, 18)
    return g(b, x, y, s)


def meadow(seed, y0, y1, n=260, w=W, k=1.0, x0=0, cols=("#f4efdc", "#f0d060", "#c8647a", "#8aa0d8")):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(x0, w), r.uniform(y0, y1)
        out += line(x, y, x + r.uniform(-5, 5), y - r.uniform(8, 18) * k, "#4f6c3a", 2 * k) + circ(x, y - 16 * k, r.uniform(2, 4) * k, r.choice(cols))
    return out


def hut(x, y, s=1.0, lit=False, wall="#8a6440", roof="#a8894c", snow=False):
    b = rect(-200, -190, 400, 190, wall) + "".join(line(-200, a, 200, a, "#5a3e26", 5) for a in range(-168, 0, 28))
    b += poly([(-240, -184), (0, -340), (240, -184)], SNOW if snow else roof)
    if not snow:
        b += "".join(line(a, -200 - (240 - abs(a)) * .5, a * 1.12, -188, "#5e4a28", 4) for a in range(-180, 200, 36))
    for wx in (-130, 30):
        b += rect(wx, -130, 90, 74, "#ffd58a" if lit else "#2e3440", e='stroke="#d8e4e0" stroke-width="10"') + line(wx + 45, -130, wx + 45, -56, "#d8e4e0", 6)
    return g(b, x, y, s)


def fence(x0, x1, y, h=70, col="#6a5034", gap=26):
    b = "".join(rect(x, y - h, 11, h, col) + poly([(x, y - h), (x + 5.5, y - h - 14), (x + 11, y - h)], col) for x in range(x0, x1, gap))
    return b + rect(x0, y - h * .78, x1 - x0, 7, col) + rect(x0, y - h * .3, x1 - x0, 7, col)


def water(y, h, col="#4a6488", seed=9, n=60, shine="#e8eef0"):
    r = R(seed)
    b = rect(0, y, W, h, col)
    for _ in range(n):
        x, yy = r.uniform(-50, W), r.uniform(y + 8, y + h - 6)
        b += path(f"M{x:.0f} {yy:.0f} q{r.uniform(20, 50):.0f} -7 {r.uniform(70, 130):.0f} 0", "none", shine, 3, op(f"{r.uniform(.15, .5):.2f}"))
    return b


def flakes(seed, n=240, w=W, h=H):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, h), r.uniform(2, 5.5), "#ffffff", op(f"{r.uniform(.35, .9):.2f}")) for _ in range(n))


def wheat(seed, x0, x1, y0, y1, n=700, col=("#d9a93c", "#e4bc52", "#c4922c"), k=1.0):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        q = .55 + .6 * (y - y0) / max(y1 - y0, 1)
        h = r.uniform(50, 90) * q * k
        dx = r.uniform(-14, 22) * q
        c = r.choice(col)
        out += path(f"M{x:.0f} {y:.0f} q{dx*.2:.0f} {-h*.6:.0f} {dx:.0f} {-h:.0f}", "none", c, 2.6 * q) + ell(x + dx, y - h - 6 * q, 4.5 * q, 13 * q, c, f'transform="rotate({dx:.0f} {x+dx:.0f} {y-h:.0f})"')
    return out


def birds(seed, x0, x1, y0, y1, n=14, col="#1e1c22", k=1.0):
    r = R(seed)
    return "".join(path(f"M{(x := r.uniform(x0, x1)):.0f} {(y := r.uniform(y0, y1)):.0f} q{14*(q := r.uniform(.6, 1.4)*k):.0f} {-12*q:.0f} {24*q:.0f} 0 q{10*q:.0f} {-12*q:.0f} {24*q:.0f} 0", "none", col, 4 * k) for _ in range(n))


def child(x, y, s=1.0, flip=1, coat="#b85a3a", legs="#5a5060", hair="#c8a058", arm="down", boots=SKIN, girl=False, walk=False):
    if girl:
        b = path("M-18 -98 L18 -98 L34 -24 L-34 -24 Z", coat) + line(-10, -26, -12, 0, SKIN, 10) + line(10, -26, 12, 0, SKIN, 10)
        b += circ(0, -122, 24, SKIN) + circ(22, -120, 4, SKIN) + circ(11, -127, 2.8, INK) + path("M-24 -122 C-28 -156 26 -158 25 -132 C6 -138 -8 -130 -8 -108 L-26 -96 Z", hair) + path("M12 -112 q6 4 11 -1", "none", "#a0503e", 3)
        hand = (44, -66) if arm == "down" else (48, -124)
        b += path(f"M2 -90 L{hand[0]} {hand[1]}", "none", coat, 12) + circ(*hand, 7, SKIN)
        return g(b, x, y, s, flip)
    return man(x, y, s, flip, who="boy", coat=coat, legs=legs, boots=boots, arm=arm, long=False, walk=walk)


def poet(x, y, s=1.0, flip=1, arm="down", coat="#34405a", walk=False, hat="hat"):
    return man(x, y, s, flip, who="doctor", coat=coat, arm=arm, walk=walk, hat=hat)


def muzhik(x, y, s=1.0, flip=1, coat="#6a5a44", arm="down", hat="cap", walk=False, boots="#3a2a1e", belt="#8a3a2a"):
    return man(x, y, s, flip, who="peasant", coat=coat, arm=arm, hat=hat, walk=walk, boots=boots, belt=belt)


def runner(x, y, s=1.0, flip=1, col="#4c3326"):
    """a galloping horse, facing right."""
    b = "".join(path(d, "none", col, 18) for d in ("M-80 -140 L-140 -100 L-184 -116", "M-60 -130 L-96 -68 L-140 -52", "M62 -130 L120 -104 L150 -56", "M80 -140 L152 -128 L196 -86"))
    b += ell(0, -146, 108, 44, col) + path("M70 -156 L126 -214", "none", col, 42) + ell(150, -216, 40, 18, col, 'transform="rotate(30 150 -216)"')
    b += poly([(118, -240), (122, -266), (136, -240)], col) + circ(152, -222, 3.5, INK)
    b += path("M60 -180 C78 -214 100 -232 124 -240", "none", INK, 14) + path("M-104 -156 C-150 -176 -176 -150 -220 -164", "none", INK, 16)
    return g(b, x, y, s, flip)


def arc(x, y, s=1.0):
    """the shaft-bow with a bell over the middle horse."""
    return g(path("M-30 40 C-44 -90 44 -90 30 40", "none", "#a03a2a", 14) + circ(0, -34, 13, GOLD) + circ(0, -20, 4, INK), x, y, s)


def troika(x, y, s=1.0, flip=1, sled=False, riders=""):
    """horses at the right, the cart behind them; riders are drawn in the body."""
    b = runner(150, -30, .92, col="#2e2420") + runner(250, 16, .95, col="#c9b9a0") + runner(185, 0, 1.05, col="#7a4a2c") + arc(315, -185) + line(-60, -60, 240, -140, "#3a2418", 7)
    b += riders
    if sled:
        b += path("M-270 -10 L-10 -10 C30 -10 40 -40 20 -54", "none", "#2e2118", 14) + poly([(-260, -110), (-20, -110), (-50, -22), (-236, -22)], "#8a3a2a") + line(-264, -110, -16, -110, GOLD, 10)
    else:
        b += poly([(-262, -112), (-18, -112), (-40, -18), (-240, -18)], "#6a4a32") + line(-262, -112, -18, -112, "#8a6440", 9) + line(-250, -66, -30, -66, "#4a3020", 5)
        for a in (-214, -68):
            b += circ(a, -40, 42, "none", 'stroke="#2e2118" stroke-width="10"') + "".join(line(a, -40, a + 42 * math.cos(k), -40 + 42 * math.sin(k), "#2e2118", 5) for k in (0, 1.05, 2.1, 3.14, 4.2, 5.25))
    return g(b, x, y, s, flip)


def hare(x, y, s=1.0, flip=1, col="#b9a68c", leap=False):
    b = ""
    if leap:
        b += ell(0, -44, 46, 22, col, 'transform="rotate(-18 0 -44)"') + path("M-34 -34 L-68 -6 M-22 -28 L-48 -2 M30 -54 L62 -40 M24 -48 L52 -28", "none", col, 11)
        hx, hy = 46, -70
    else:
        b += ell(-4, -28, 34, 29, col) + ell(-20, -6, 24, 9, col) + line(16, -28, 20, -2, col, 12)
        hx, hy = 24, -60
    b += ell(hx - 10, hy - 36, 8, 30, col, f'transform="rotate(-14 {hx-10} {hy-36})"') + ell(hx + 8, hy - 36, 8, 30, col, f'transform="rotate(10 {hx+8} {hy-36})"')
    b += ell(hx - 10, hy - 36, 3, 20, "#e0b8a8", f'transform="rotate(-14 {hx-10} {hy-36})"') + circ(hx, hy, 19, col) + circ(hx + 8, hy - 5, 3.6, INK) + circ(hx + 19, hy + 3, 3, "#8a5a50") + circ(-42 if not leap else -46, -30 if not leap else -28, 11, "#f2ece0")
    return g(b, x, y, s, flip)


def bear(x, y, s=1.0, flip=1, col="#6a4830"):
    """sitting bear, facing right, with a ring in the lip."""
    b = ell(-6, -90, 76, 92, col) + ell(34, -12, 40, 18, col) + ell(-34, -10, 42, 18, col) + path("M20 -130 C62 -112 74 -84 70 -56", "none", "#5a3c28", 30)
    b += circ(10, -210, 52, col) + circ(-28, -250, 19, col) + circ(36, -256, 19, col) + circ(-28, -250, 8, "#4a3020") + circ(36, -256, 8, "#4a3020")
    b += ell(50, -196, 30, 21, "#a8845c") + circ(72, -204, 9, INK) + circ(34, -224, 5, INK) + path("M42 -186 q14 9 28 -2", "none", INK, 3) + circ(70, -182, 9, "none", 'stroke="#c9c9c9" stroke-width="4"')
    b += path("M70 -174 C96 -130 60 -100 72 -60", "none", "#9a9a9a", 5, 'stroke-dasharray="10 7"')
    return g(b, x, y, s, flip)


def boat(x, y, s=1.0, cargo=""):
    b = cargo + poly([(-260, -70), (270, -70), (206, 6), (-214, 6)], "#6a4830") + line(-260, -70, 270, -70, "#8a6440", 13) + line(-232, -38, 240, -38, "#4a3020", 5) + line(-220, -16, 220, -16, "#4a3020", 4)
    return g(b, x, y, s)


def trees_line(seed, y, col, n=60, h=(50, 120)):
    r = R(seed)
    return "".join(fir(r.uniform(0, W), y + r.uniform(-8, 8), r.uniform(*h) / 110, col) for _ in range(n))


def willow_weep(x, y, s=1.0, seed=4):
    r = R(seed)
    b = path("M-30 0 C-10 -110 -46 -190 -20 -300 L26 -296 C10 -190 40 -100 46 0 Z", "#3f3a2e") + crown(0, -360, 170, 90, ("#6f8468", "#5d7359", "#829478"), seed, 80)
    b += "".join(path(f"M{(a := r.uniform(-175, 175)):.0f} {r.uniform(-400, -340):.0f} q{a*.18:.0f} 40 {a*.14:.0f} {r.uniform(150, 270):.0f}", "none", r.choice(("#71866a", "#8a9c7a", "#5d7359")), 3.4) for _ in range(90))
    return g(b, x, y, s)


# ---------------------------------------------------------------- pictures
def p_road():
    b = sky("#3a4468", "#a8707a", "#f0b878") + sun(1180, 470, 56, "#ffd090") + hill(520, "#5a5468", 11) + hill(590, "#4a5a3c", 12)
    b += poly([(640, 560), (720, 560), (1500, 900), (0, 900), (300, 760)], "#8a7458") + birch(150, 700, 1.3, 13, GOLDEN) + birch(300, 660, .9, 14, GOLDEN) + birch(1480, 700, 1.1, 15, GOLDEN)
    riders = muzhik(-70, -30, .85, arm="front", coat="#8a5a34") + man(-180, -28, .85, who="doctor", coat="#3c4050", hat="cap")
    return b + troika(640, 830, 1.15, riders=riders) + stubble(16, 700, 890, 70, "#b09050", 460)


def p_troika():
    b = sky("#6a94c4", "#b8d0dc", "#f4dcb0") + clouds(21, 10, 60, 250, cols=("#ffffff", "#f4ece0")) + hill(520, "#8aa06a", 22) + hill(600, "#6a8a48", 23)
    b += poly([(0, 640), (1600, 590), (1600, 760), (0, 860)], "#c0a276") + troika(1150, 690, .7, riders=muzhik(-80, -30, .85, arm="front") + man(-185, -28, .85, who="doctor", coat="#2f4a6a", hat="cap"))
    b += "".join(ell(760 - k * 80, 700 + k * 6, 70 - k * 6, 30 - k * 2, "#e8d8b8", op(f"{.6 - k*.1:.2f}")) for k in range(4))
    b += hill(840, "#55743a", 24, 8) + meadow(25, 830, 900, 260)
    b += woman(300, 868, 1.55, dress="#b03a34", apron="#f0e8d8", hair="#141012", arm="down")
    b += path("M278 454 C230 450 200 500 130 476 M276 462 C240 490 226 540 170 540", "none", "#d8262a", 12)
    return b


def p_haymarket():
    b = sky("#5a6070", "#9aa0a8", "#cfc8bc") + clouds(31, 18, 0, 260)
    for k, (x, w_, h_, c) in enumerate(((0, 300, 250, "#8a7a6a"), (320, 280, 300, "#9a8a70"), (620, 360, 230, "#7a7078"), (1000, 270, 310, "#8a8068"), (1290, 320, 250, "#7a6a66"))):
        b += rect(x, 560 - h_, w_, h_, c) + poly([(x - 10, 560 - h_), (x + w_ / 2, 500 - h_), (x + w_ + 10, 560 - h_)], "#4a3e3c")
        b += "".join(rect(x + 34 + i * 74, 590 - h_ + j * 80, 30, 46, "#3a404a") for i in range((w_ - 40) // 74) for j in range((h_ - 80) // 80))
    b += rect(0, 560, 1600, 340, "#8c887e") + "".join(ell(x, y, 46, 10, "#77736a", op(.6)) for x in range(40, 1600, 130) for y in range(600, 900, 70))
    for x, c in ((180, "#8a4a3a"), (520, "#4a6a5a"), (1230, "#8a6a3a")):
        b += rect(x - 90, 560, 10, 110, "#4a3624") + rect(x + 80, 560, 10, 110, "#4a3624") + poly([(x - 116, 566), (x, 500), (x + 116, 566)], c) + rect(x - 96, 640, 192, 40, "#6a5034") + "".join(circ(x - 70 + i * 28, 632, 13, "#b09048") for i in range(6))
    for k, x in enumerate((120, 260, 560, 1180, 1330, 1460)):
        b += g(path("M-20 0 C-20 -80 -14 -100 0 -100 C14 -100 20 -80 20 0 Z", "#55525a") + circ(0, -114, 16, "#55525a"), x, 720 + (k % 2) * 20, 1.0)
    b += poet(700, 860, 1.45, arm="front")
    muse = glow(0, -170, 230, "#fff4d8", .55) + woman(0, 0, 1.0, dress="#e8e4dc", apron=None, scarf="#f4f0e8", arm="down")
    b += g(muse, 1010, 860, 1.45, -1)
    return b


def p_irony():
    b = sky("#3c4660", "#7a7e94", "#d0a890") + clouds(41, 22, 40, 330) + hill(470, "#5a5a66", 42) + hill(520, "#8a6a38", 43)
    b += "".join(poplar(x, 540, .5 + (k % 3) * .1, k, ("#b07a28", "#c9982f", "#8a5a28")) for k, x in enumerate(range(60, 1600, 110)))
    b += water(540, 360, "#465874", 44, 140)
    b += "".join(path(f"M{x} {y} q40 -46 90 -4 q-26 -12 -44 8", "none", "#dfe8ee", 5, op(.7)) for x, y in ((180, 700), (520, 770), (900, 680), (1240, 790), (700, 850), (1420, 690)))
    b += path("M0 900 L0 720 C260 700 560 760 800 900 Z", "#4a4430") + birch(90, 800, 1.5, 45, GOLDEN)
    b += poet(300, 842, 1.25, 1, hat=None) + woman(520, 858, 1.2, 1, dress="#5a2e4a", apron=None, hair="#3a2418", arm="down")
    r = R(46)
    b += "".join(ell(r.uniform(0, 1600), r.uniform(100, 880), 9, 5, r.choice(GOLDEN), f'transform="rotate({r.uniform(0,180):.0f})"') if False else ell((x := r.uniform(0, 1600)), (y := r.uniform(250, 880)), 10, 5, r.choice(GOLDEN), f'transform="rotate({r.uniform(0,180):.0f} {x:.0f} {y:.0f})"') for _ in range(50))
    return b


def p_strip():
    b = sky("#555f70", "#8f949c", "#d8c4a0") + clouds(51, 24, 0, 300) + birds(52, 300, 1300, 60, 330, 18, k=1.3) + hill(500, "#6a6050", 53)
    b += rect(0, 540, 1600, 360, "#7a6244") + "".join(path(f"M{800 + (x - 800) * .25:.0f} 545 L{x} 900", "none", "#5e4a32", 8) for x in range(-500, 2200, 120))
    b += trees_line(54, 540, "#4a5040", 26, (30, 60)) + poly([(720, 545), (880, 545), (1150, 900), (450, 900)], "#a8863c", op(.6))
    b += "".join(wheat(55 + k, 800 - 75 - k * 45, 800 + 75 + k * 45, 570 + k * 55, 640 + k * 55, 150 + k * 22, k=.8 + k * .08) for k in range(6))
    b += birch(150, 720, 1.2, 56, None) + path("M145 440 L80 370 M152 480 L232 390 M148 540 L60 480 M150 420 L190 360", "none", "#c8c4b8", 6)
    return b + stubble(57, 620, 890, 80, "#c0a060", 400)


def p_mother():
    b = sky("#2c3050", "#6a5a78", "#d89880") + stars(61, 60, 260) + hill(520, "#43405a", 62) + hill(590, "#33402f", 63) + water(640, 140, "#565a80", 64, 40, "#ffd8b0")
    b += hill(760, "#27331f", 65, 8) + willow_weep(1080, 840, 1.45) + meadow(66, 780, 890, 180)
    b += g(path("M-46 0 C-40 -60 -30 -100 -6 -116 L26 -112 C48 -80 54 -40 58 0 Z", "#26222a") + circ(14, -132, 26, SKIN) + path("M-14 -130 C-20 -176 46 -178 42 -140 C26 -154 4 -148 6 -112 L-20 -92 Z", "#17141a") + path("M28 -132 q6 3 10 0", "none", INK, 3) + path("M2 -90 L38 -62 L56 -82", "none", "#26222a", 15) + circ(58, -86, 9, SKIN), 660, 850, 1.7)
    return b


def p_schoolboy():
    b = sky("#7aa0c8", "#c0d4dc", "#f4e4b8") + clouds(71, 9, 60, 240, cols=("#ffffff", "#f4ece0")) + trees_line(72, 520, "#37503c", 90, (100, 210)) + hill(520, "#b89a68", 73)
    b += poly([(690, 540), (790, 540), (1600, 900), (100, 900)], "#d8bc88") + fir(130, 720, 1.9) + fir(1490, 700, 1.7) + fir(1350, 640, 1.2)
    b += horse(1130, 800, 1.05, 1) + muzhik(930, 772, 1.0, arm="front", coat="#5a6a7a") + cart(940, 800, 1.25) + poly([(826, 712), (1054, 712), (1034, 772), (846, 772)], "#6a4a32") + line(826, 712, 1054, 712, "#8a6440", 9)
    kid = child(0, 0, 1.0, coat="#b8ab90", legs="#6a5a50", walk=True, arm="front")
    b += g(rect(-44, -140, 34, 46, "#8a6a40", 8) + path("M-30 -138 L4 -112", "none", "#6a4a28", 6) + kid + rect(72, -90, 24, 32, "#8a2c2a", 3) + line(84, -90, 84, -58, "#f0e8d0", 3), 520, 860, 1.7)
    return b


def p_entrance():
    b = sky("#7a8496", "#b8bcc0", "#e8d8b0") + sun(1400, 130, 50)
    b += rect(0, 70, 1000, 640, "#c9a86a") + rect(0, 50, 1020, 44, "#e8dcc0") + "".join(rect(x, 150, 90, 150, "#3a4454", e='stroke="#f0e6cc" stroke-width="10"') for x in (60, 830))
    b += poly([(210, 250), (500, 110), (790, 250)], "#e8dcc0") + rect(220, 250, 560, 40, "#f0e6cc") + "".join(rect(x, 290, 44, 370, "#f4ecd6") for x in (250, 360, 596, 706))
    b += path("M430 660 L430 420 C430 340 570 340 570 420 L570 660 Z", "#5a3822") + line(500, 370, 500, 660, "#3a2414", 6) + circ(486, 520, 8, GOLD) + circ(514, 520, 8, GOLD)
    b += "".join(rect(190 - k * 34, 660 + k * 22, 620 + k * 68, 24, "#d8d0bc" if k % 2 == 0 else "#c4bba6") for k in range(3))
    b += rect(0, 724, 1600, 176, "#9a948a")
    b += man(590, 668, .92, -1, who="stout", coat="#7a2a2a", legs="#20242e", arm="front", hat="cap", belt=GOLD)
    for x, y, s, c in ((1040, 850, 1.3, "#7a6a50"), (1210, 862, 1.38, "#6a5a48"), (1390, 846, 1.25, "#85705a")):
        sk = g(path("M-30 -188 C-84 -196 -92 -112 -34 -112 Z", "#7a5a34") + line(-44, -186, 4, -178, "#4a3420", 6), 0, 0, 1)
        b += g(sk + muzhik(0, 0, 1.0, coat=c, hat=None, walk=True, boots="#b89a5a") + line(26, -130, 52, 4, "#5a4028", 7), x, y, s)
    return b


def p_volga():
    b = sky("#d89870", "#f0c488", "#fbe4b0") + sun(1250, 300, 70, "#fff0c0") + hill(400, "#8a7a80", 81) + water(430, 250, "#7a8aa0", 82, 90, "#ffe8c0")
    b += g(poly([(-260, -40), (270, -40), (210, 20), (-210, 20)], "#5a3e2a") + rect(-120, -100, 220, 60, "#7a5438") + line(-10, -100, -10, -360, "#3a2a1e", 12) + poly([(-6, -350), (130, -200), (-6, -170)], "#e8dcc0"), 1170, 560, 1.0)
    b += path("M0 660 C400 610 1000 700 1600 650 L1600 900 L0 900 Z", "#c8a870") + path("M990 560 L250 700", "none", "#4a3624", 5)
    for k, x in enumerate((200, 340, 480, 620, 760)):
        b += g(muzhik(0, 0, 1.0, coat=("#6a5a44", "#7a4a34", "#55606a", "#6a6a4a", "#805a3a")[k], hat="cap" if k % 2 else None, walk=True), x, 820 - k * 14, 1.15 - k * .03, 1, 'style="transform-box:fill-box"') if False else g(g(muzhik(0, 0, 1.0, coat=("#6a5a44", "#7a4a34", "#55606a", "#6a6a4a", "#805a3a")[k], hat="cap" if k % 2 else None, walk=True), 0, 0, 1, -1, ""), x, 820 - k * 16, 1.15 - k * .04, 1, "") 
    b += path("M990 562 L770 596 L630 614 L490 628 L350 642 L215 660", "none", "#4a3624", 6)
    return b


def p_barn():
    b = rect(0, 0, 1600, 900, "#3a281a") + "".join(rect(x, 0, 92, 720, c) for x, c in zip(range(0, 1600, 100), ["#5a3e28", "#4e3624", "#624530", "#55391f"] * 4))
    b += rect(0, 250, 1600, 190, "#ffe8b0", e=op(.95)) + "".join(rect(x, 0, 28, 720, "#4e3624") for x in (-10, 200, 430, 660, 890, 1120, 1350, 1580))
    r = R(91)
    for x, c, h in ((115, "#3a6a9a", "#c8a058"), (320, "#6a4a2a", "#8a5a30"), (550, "#6a6a70", "#e0c070"), (780, "#3a6a9a", "#b07a3a"), (1000, "#6a4a2a", "#d8b060"), (1235, "#3a6a9a", "#7a4a28"), (1465, "#6a6a70", "#c8a058")):
        yy = 340 + r.uniform(-24, 34)
        b += ell(x, yy, 92, 74, SKIN) + path(f"M{x-92} {yy-8} C{x-80} {yy-110} {x+80} {yy-110} {x+92} {yy-8} C{x+40} {yy-58} {x-30} {yy-40} {x-92} {yy-8} Z", h)
        for d in (-34, 34):
            b += ell(x + d, yy, 17, 13, "#ffffff") + circ(x + d + 3, yy + 1, 9, c) + circ(x + d + 3, yy + 1, 4, INK) + circ(x + d + 6, yy - 3, 2.6, "#ffffff") + path(f"M{x+d-18} {yy-22} q18 -10 36 0", "none", h, 6)
    b += rect(0, 205, 1600, 66, "#4a3220") + rect(0, 420, 1600, 70, "#4a3220")
    b += rect(0, 700, 1600, 200, "#a8823c") + "".join(line((x := r.uniform(0, 1600)), (y := r.uniform(660, 900)), x + r.uniform(-70, 70), y + r.uniform(-30, 30), r.choice(("#e0bc60", "#c49c44", "#f0d480")), 4) for _ in range(520))
    b += g(man(0, 0, 1.0, who="doctor", coat="#3f5040", boots="#3a2a1e", arm="front"), 440, 800, 1.5, 1, 'transform-origin="0 0"') if False else ""
    lying = man(0, 0, 1.0, who="doctor", coat="#3f5040", boots="#3a2a1e", arm="down", eyes="shut")
    b += f'<g transform="translate(1100 760) rotate(-84) scale(1.6)">{lying}</g>' + dog(330, 850, 1.7, "#8a5a34")
    return b


def p_vlas():
    b = sky("#8aa4c0", "#c4d0dc", "#f4e0d0") + sun(1330, 210, 46, "#ffd8b0") + trees_line(101, 500, "#4a5a5a", 80, (90, 190)) + hill(500, "#dde5ee", 102)
    b += hut(200, 560, .45, True, snow=True) + hut(420, 550, .38, snow=True) + hill(640, "#eef2f6", 103) + fir(1500, 720, 2.2, "#2f4a48") + fir(1370, 660, 1.4, "#2f4a48")
    b += horse(900, 820, 1.25, 1, "#9a7050") + cart(640, 820, 1.4)
    r = R(104)
    b += "".join(path(f"M{r.uniform(520, 700):.0f} {r.uniform(640, 722):.0f} q{r.uniform(-60, 60):.0f} {r.uniform(-60, -10):.0f} {r.uniform(-130, 130):.0f} {r.uniform(-50, 20):.0f}", "none", r.choice(("#5a4030", "#6a4a34", "#4a3428")), 6) for _ in range(60))
    b += path("M1086 604 L1190 700", "none", "#3a2418", 6)
    vl = child(0, 0, 1.0, coat="#a8743c", legs="#4a4450", boots="#2a201c", arm="front")
    b += g(vl + ell(6, -176, 34, 20, "#6a4a30") + rect(-28, -176, 66, 12, "#c8b498", 6) + rect(-28, -30, 26, 32, "#2a201c", 6) + rect(4, -30, 30, 32, "#2a201c", 6), 1270, 850, 1.45, -1)
    return b + flakes(105, 90)


def p_river():
    b = sky("#5a9ad0", "#a8d0e8", "#e8f0d8") + sun(1300, 150, 60) + clouds(111, 8, 60, 220, cols=("#ffffff", "#f4f4ec")) + trees_line(112, 440, "#3f6040", 50, (50, 100)) + hill(440, "#7aa048", 113)
    b += water(520, 300, "#4a84b0", 114, 90)
    for x, y, s, h in ((300, 640, 1.3, "#e8c878"), (560, 700, 1.6, "#d8a858"), (860, 620, 1.1, "#f0d890"), (1060, 720, 1.5, "#c8904a"), (1330, 650, 1.2, "#e8c878")):
        kid = circ(0, -52, 28, SKIN) + path("M-30 -50 C-34 -96 34 -96 30 -58 C10 -70 -12 -60 -30 -50 Z", h) + circ(9, -54, 3.4, INK) + circ(-9, -54, 3.4, INK) + path("M-10 -40 q10 10 20 0", "none", "#a0503e", 3.5)
        kid += path("M-20 -24 C-14 -34 14 -34 20 -24 L24 0 L-24 0 Z", SKIN) + path("M-18 -16 L-56 -58 M18 -16 L56 -52", "none", SKIN, 11)
        b += g(kid, x, y, s) + ell(x, y + 4, 60 * s, 12 * s, "none", 'stroke="#e8f4fa" stroke-width="4" opacity=".8"')
        r = R(x)
        b += "".join(circ(x + r.uniform(-90, 90) * s, y - r.uniform(0, 70) * s, r.uniform(3, 7), "#eaf6fc", op(.85)) for _ in range(16))
    b += path("M0 790 C400 760 1100 850 1600 790 L1600 900 L0 900 Z", "#6a9040") + meadow(115, 810, 900, 200)
    b += child(1430, 860, 1.3, -1, coat="#c04a3a", girl=True, arm="up")
    return b


def p_harvest():
    b = sky("#e8a850", "#f4cc70", "#fbe8a8") + sun(800, 190, 110, "#fff4c8") + hill(440, "#b89048", 121) + rect(0, 500, 1600, 400, "#c99c44")
    b += wheat(122, 0, 1600, 520, 640, 700, k=.6) + wheat(123, 0, 620, 650, 900, 420) + wheat(124, 1180, 1600, 650, 900, 260) + stubble(125, 690, 890, 90, "#a07a30")
    bent = path("M-60 0 L-30 -90 M10 0 L-20 -90", "none", "#4a3428", 22) + path("M-44 -96 C-60 -20 20 -30 30 -60 L96 -150 C76 -190 -20 -160 -44 -96 Z", "#a84038") + path("M10 -120 C30 -110 36 -80 40 -60", "none", "#ece6d8", 26)
    bent += circ(108, -168, 27, SKIN) + circ(130, -160, 5, SKIN) + circ(118, -172, 3, INK) + path("M80 -168 C74 -212 142 -214 138 -180 C116 -192 96 -182 96 -148 L70 -128 Z", "#e8e0cc")
    bent += path("M70 -130 L130 -84 L176 -70", "none", "#ece6d8", 17) + circ(178, -70, 10, SKIN) + path("M178 -72 C244 -104 250 -18 196 -20", "none", "#c8ccd0", 8) + line(178, -70, 166, -52, "#4a3020", 9)
    b += g(bent, 820, 820, 1.55)
    b += path("M300 420 L410 800 M400 420 L300 800 M350 410 L350 500", "none", "#6a4a2c", 12) + path("M286 640 C296 700 404 700 414 640 Z", "#8a6440") + ell(350, 640, 62, 16, "#ece4d0") + circ(336, 628, 20, SKIN) + path("M330 626 q6 -6 12 0", "none", INK, 3)
    r = R(126)
    b += "".join(circ(r.uniform(850, 1100), r.uniform(380, 580), r.uniform(2, 4), "#3a2a20") for _ in range(60))
    b += g(path("M-34 0 C-52 -40 -32 -74 -14 -80 L-18 -104 L18 -104 L14 -80 C34 -74 52 -40 34 0 Z", "#8a5a38") + rect(-22, -112, 44, 14, "#d8d0bc", 4), 1150, 860, 1.2)
    return b


def p_green():
    b = sky("#8ac0e0", "#c8e4e8", "#f4f4d8") + sun(1380, 150, 56) + clouds(131, 9, 60, 240, cols=("#ffffff", "#f0f8ec")) + hill(500, "#8ab860", 132) + trees_line(133, 500, "#4a7a44", 40, (60, 120)) + hill(600, "#72a442", 134)
    b += hut(1150, 700, .9, wall="#9a7048")
    for k, (x, y, s) in enumerate(((120, 720, 1.1), (330, 690, .9), (540, 730, 1.15), (800, 680, .8), (1450, 760, 1.0))):
        b += g(rect(-9, -90, 18, 90, "#4a362a") + crown(0, -160, 120, 90, ("#f8f4f0", "#ffffff", "#f4e0e4", "#e8eede"), 135 + k, 120), x, y, s)
    b += birch(980, 800, 1.5, 141, ("#8cc050", "#a4d468", "#7ab044")) + birch(1540, 830, 1.2, 142, ("#8cc050", "#a4d468", "#7ab044"))
    b += fence(0, 700, 830, 80) + hill(830, "#5f8c38", 143, 8) + meadow(144, 830, 900, 240)
    b += muzhik(640, 870, 1.25, 1, coat="#8a4a34", hat=None) + woman(820, 876, 1.2, -1, dress="#3a5a8a", scarf="#c04a3a", arm="down")
    r = R(145)
    b += "".join(ell(r.uniform(0, 1600), r.uniform(200, 700), r.uniform(5, 9), r.uniform(3, 6), r.choice(("#ffffff", "#b8e070", "#f4e0e4")), op(.85)) for _ in range(140))
    return b


def railway(x0=0):
    b = poly([(0, 640), (1600, 590), (1600, 760), (0, 840)], "#6a5a48") + path("M0 646 L1600 596", "none", "#2a2a30", 9) + path("M0 670 L1600 620", "none", "#2a2a30", 9)
    return b + "".join(line(x, 640 - x * .031, x - 18, 678 - x * .031, "#3a2a1e", 11) for x in range(10, 1650, 56))


def carriages(x, y, lit=True):
    b = rect(520, -150, 190, 92, "#2a3040", 14) + rect(560, -205, 44, 60, "#2a3040") + rect(690, -130, 60, 72, "#2a3040", 8) + rect(712, -176, 26, 52, "#1c1e28")
    for k in range(3):
        b += rect(k * 170, -168, 160, 112, ("#5a3a2a", "#3a4a3a", "#5a3a2a")[k], 10) + rect(k * 170 - 4, -180, 168, 18, "#2a2024", 8) + "".join(rect(k * 170 + 16 + i * 48, -146, 34, 44, "#ffd890" if lit else "#3a4450", 4) for i in range(3))
    b += "".join(circ(a, -44, 22, "#1c1a1e") + circ(a, -44, 7, "#6a6a70") for a in (30, 130, 200, 300, 370, 470, 550, 620, 720))
    b += "".join(ell(724 - k * 90, -240 - k * 30, 44 + k * 18, 26 + k * 7, "#e8e8e4", op(f"{.75 - k*.11:.2f}")) for k in range(6))
    return g(b, x, y, .95, 1, 'data-t="train"')


def p_autumn():
    b = sky("#6a9ac8", "#c0d8e4", "#f8e8c0") + clouds(151, 8, 60, 220, cols=("#ffffff", "#f4ece0")) + hill(470, "#a88048", 152)
    b += "".join(birch(x, 560 + (k % 3) * 16, .6 + (k % 4) * .09, 153 + k, GOLDEN) if k % 3 else fir(x, 560, 1.1) for k, x in enumerate(range(40, 1620, 95)))
    b += hill(580, "#b08c40", 154) + railway() + f'<g transform="rotate(-1.8 800 640)">{carriages(420, 690, False)}</g>' + water(830, 70, "#7a9ab8", 155, 20)
    b += birch(90, 900, 1.9, 156, GOLDEN) + birch(1540, 900, 1.6, 157, GOLDEN)
    r = R(158)
    return b + "".join(ell(r.uniform(0, 1600), r.uniform(780, 895), 14, 7, r.choice(GOLDEN)) for _ in range(150))


def p_ghosts():
    b = sky("#0e1430", "#22305a", "#5a6a90") + stars(161, 140, 380) + moon(1280, 170, 60) + hill(500, "#1e2844", 162) + trees_line(163, 510, "#131c30", 60, (60, 130)) + hill(600, "#1a2436", 164)
    b += railway() + f'<g transform="rotate(-1.8 800 640)">{carriages(560, 690, True)}</g>'
    for k, x in enumerate((90, 230, 360, 505, 660, 830, 1010, 1210, 1400)):
        fig = muzhik(0, 0, 1.0, coat="#c8dcf0", hat="cap" if k % 2 else None, walk=True, boots="#c8dcf0", belt=None, arm="front" if k % 3 == 0 else "down")
        fig = fig.replace(SKIN, "#dce8f4").replace("#2d2b30", "#b0c8e0").replace("#7a5632", "#a8c0dc").replace("#9a6c3c", "#a8c0dc").replace("#2f3138", "#94acc8")
        shovel = line(30, -150, 60, -10, "#c8dcf0", 7) + poly([(46, -14), (76, -18), (70, 16), (52, 18)], "#c8dcf0") if k % 2 == 0 else ""
        b += g(fig + shovel, x, 880 - (k % 3) * 14, 1.0 + (k % 3) * .1, 1, op(.62))
    return b


def p_barrel():
    b = sky("#8aa8c8", "#c8d8e0", "#f4e8c8") + clouds(171, 10, 40, 240, cols=("#ffffff", "#e8e4dc")) + hill(480, "#a88a50", 172) + trees_line(173, 500, "#6a6a3a", 50, (50, 100)) + hill(560, "#9a7e50", 174) + railway()
    b += rect(0, 740, 1600, 160, "#a88c64")
    b += g(rect(-130, -200, 260, 200, "#8a6440") + poly([(-156, -196), (0, -290), (156, -196)], "#6a4030") + rect(-40, -110, 80, 110, "#3a2a1e"), 180, 740, 1.0)
    b += g(ell(0, -80, 90, 80, "#8a5a30") + "".join(path(f"M{a} -156 C{a*1.4:.0f} -100 {a*1.4:.0f} -60 {a} -4", "none", "#4a3020", 7) for a in (-52, -18, 18, 52)) + line(-82, -110, 82, -110, "#3a3a40", 9) + line(-82, -48, 82, -48, "#3a3a40", 9), 560, 850, 1.15)
    b += man(880, 860, 1.5, -1, who="fat", coat="#2a4a8a", legs="#1e2a44", arm="up", belt="#c04a2a", hat="cap")
    for k, (x, c) in enumerate(((1070, "#7a6a50"), (1190, "#8a4a34"), (1300, "#55606a"), (1420, "#6a6a4a"), (1530, "#805a3a"), (360, "#6a5a44"))):
        b += muzhik(x, 850 + (k % 2) * 20, 1.15, -1 if x > 500 else 1, coat=c, hat=None if k % 2 else "cap", arm="up" if k in (1, 3) else "down")
    return b


def p_toptygin():
    b = sky("#4a5478", "#9a8ea8", "#f0bc94") + trees_line(181, 500, "#384458", 70, (90, 180)) + hill(500, "#d8e0ec", 182) + hut(1330, 640, .9, True, wall="#7a5a40", snow=True) + hill(690, "#eef2f8", 183)
    b += rect(1010, 500, 26, 190, "#e8e4d8") + "".join(rect(1010, y, 26, 24, "#2a2a30") for y in (520, 570, 620))
    riders = bear(-150, -84, .95)
    b += troika(430, 830, 1.15, sled=True, riders=riders)
    b += man(1210, 700, .85, -1, who="nikolai", coat="#2f5a4a", legs="#2a2a34", arm="up", belt=GOLD, hat="cap")
    b += "".join(ell(160 - k * 40, 830 - k * 4, 50 + k * 12, 22 + k * 5, "#ffffff", op(f"{.8 - k*.2:.2f}")) for k in range(4))
    return b + flakes(184, 220)


def mazai_man(x, y, s=1.0, flip=1):
    """old Mazai standing with an oar: a white beard."""
    b = man(0, 0, 1.0, who="miller", coat="#5a6a48", legs="#3a3430", boots="#2a201c", arm="front", hat="hat")
    return g(b + line(70, -160, 130, 40, "#7a5630", 11) + ell(136, 52, 15, 34, "#7a5630", 'transform="rotate(-18 136 52)"'), x, y, s, flip)


def flood(seed):
    b = sky("#62728e", "#a8b4c0", "#e8e0c8") + clouds(seed, 16, 0, 260) + trees_line(seed + 1, 450, "#4a5a50", 60, (60, 130)) + water(450, 450, "#6a86a0", seed + 2, 130)
    for x, y, s in ((140, 500, .5), (330, 490, .4), (1240, 505, .45)):
        b += hut(x, y, s, wall="#7a5a40")
    return b


def p_mazai():
    b = flood(191) + birch(90, 600, .9, 192, ("#a8c068", "#8aa850")) + birch(1520, 640, 1.1, 193, ("#a8c068", "#8aa850"))
    cargo = mazai_man(-140, -40, 1.15) + hare(60, -66, 1.1) + hare(140, -66, 1.0, -1, "#a89478") + hare(212, -68, .95, 1, "#c8b8a0")
    b += boat(700, 760, 1.3, cargo)
    b += path("M1060 800 L1540 760", "none", "#5a4030", 52) + path("M1180 784 L1150 740 M1380 772 L1420 730", "none", "#5a4030", 16)
    b += hare(1140, 772, .9) + hare(1250, 764, .95, -1, "#a89478") + hare(1360, 752, .85) + hare(1470, 746, .9, -1, "#c8b8a0")
    b += rect(212, 690, 46, 130, "#5a4030", 6) + hare(236, 696, .95, 1, "#a89478")
    return b + water(806, 94, "#5e7a96", 194, 40) + rain(195, 90, o=(.12, .3))


def p_shore():
    b = sky("#7ab0d8", "#c0dcea", "#f8ecc0") + sun(1320, 170, 56) + clouds(201, 9, 60, 250, cols=("#ffffff", "#f4f0e4")) + trees_line(202, 480, "#46684a", 60, (60, 130)) + water(490, 410, "#6a92b4", 203, 100)
    b += path("M620 900 C700 700 960 560 1600 520 L1600 900 Z", "#7a9c48") + birch(1480, 640, 1.0, 204) + meadow(205, 640, 880, 220, 1600, 1.0, 900) + "".join(fir(x, y, .7, "#3f6040") for x, y in ((1260, 560), (1330, 556), (1560, 548)))
    cargo = mazai_man(-150, -40, 1.1) + hare(110, -66, 1.0, 1, "#a89478")
    b += boat(420, 790, 1.15, cargo)
    for x, y, s, c in ((830, 700, 1.1, "#b9a68c"), (990, 770, 1.3, "#c8b8a0"), (1120, 660, .95, "#a89478"), (1240, 780, 1.2, "#b9a68c"), (1390, 700, .85, "#c8b8a0")):
        b += hare(x, y, s, 1, c, True)
    return b


def p_elegy():
    b = sky("#20284a", "#5a5080", "#e89870") + stars(211, 70, 240) + sun(420, 500, 54, "#ffc080") + hill(510, "#4a4060", 212) + hill(580, "#4a4a3a", 213) + water(610, 40, "#c08878", 214, 14, "#ffe0b0") + hill(650, "#4a5030", 215)
    for x, y, s in ((230, 730, 1.2), (520, 690, .8), (1180, 700, .9), (1420, 760, 1.35), (900, 660, .55)):
        b += g(path("M-90 0 C-90 -90 -40 -160 0 -170 C40 -160 90 -90 90 0 Z", "#8a6c34") + "".join(path(f"M{a} -10 Q{a*.6:.0f} -100 0 -168", "none", "#6a5028", 4) for a in (-70, -38, 0, 38, 70)) + line(0, -168, 0, -198, "#4a3420", 5), x, y, s)
    b += hill(800, "#2c3420", 216, 10) + meadow(217, 790, 895, 200, cols=("#d8c8a8", "#c8a860"))
    b += poet(800, 860, 1.45, walk=True, hat=None) + rect(746, 640, 0, 0, "none")
    return b


PICTURES = {"01_road": p_road, "02_troika": p_troika, "03_haymarket": p_haymarket, "04_river_autumn": p_irony, "05_strip": p_strip, "06_mother": p_mother,
            "07_schoolboy": p_schoolboy, "08_entrance": p_entrance, "08b_volga": p_volga, "09_barn": p_barn, "09b_river": p_river, "09c_vlas": p_vlas,
            "10_harvest": p_harvest, "11_green": p_green, "12_autumn": p_autumn, "12b_ghosts": p_ghosts, "12c_barrel": p_barrel, "13_toptygin": p_toptygin,
            "14_mazai": p_mazai, "14b_shore": p_shore, "15_elegy": p_elegy}


def cover(title, author, sub, size):
    """3000x3000: old Mazai in his boat with the hares, spring flood under an evening sky."""
    b = vgrad(0, 0, 3000, 3000, "#141c42", "#35507c", "#c8907c", "#f4cc90") + stars(231, 120, 900, 3000) + sun(2420, 1500, 140, "#ffe0a0")
    b += "".join(fir(x, 1960 + (x % 7) * 8, 1.6 + (x % 5) * .25, "#34404c") for x in range(40, 3000, 95)) + rect(0, 1950, 3000, 1050, "#4a6488")
    r = R(232)
    b += "".join(path(f"M{(x := r.uniform(0, 3000)):.0f} {(y := r.uniform(1980, 2980)):.0f} q60 -14 {r.uniform(150, 280):.0f} 0", "none", "#ffe4c0", 7, op(f"{r.uniform(.15, .45):.2f}")) for _ in range(150))
    b += birch(230, 2500, 3.0, 233, ("#8aa858", "#a4c070")) + birch(2830, 2620, 3.4, 234, ("#8aa858", "#a4c070"))
    cargo = mazai_man(-140, -40, 1.2) + hare(40, -66, 1.15) + hare(135, -66, 1.05, -1, "#a89478") + hare(216, -68, 1.0, 1, "#c8b8a0")
    b += boat(1450, 2620, 3.1, cargo) + rect(0, 2630, 3000, 370, "#43597c", e=op(.55)) + hare(2420, 2900, 2.4, -1, "#a89478") + rect(2330, 2900, 180, 100, "#5a4030", 20)
    txt = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    txt += f'<text x="1500" y="300" font-size="100" letter-spacing="30" fill="#e3c27a">{author}</text>'
    txt += f'<text x="1500" y="700" font-size="{size}" font-weight="700" fill="{CREAM}">{title}</text>'
    txt += rect(1270, 810, 460, 7, GOLD) + rect(1370, 842, 260, 3, GOLD) + f'<text x="1500" y="990" font-size="88" letter-spacing="18" fill="{CREAM}" opacity=".9">{sub}</text></g>'
    return svg(b + txt, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    for fn, a in (("cover", ("Selected Poems", "NIKOLAI NEKRASOV", "1845 – 1874", 310)), ("cover_ru", ("Избранные стихи", "НИКОЛАЙ НЕКРАСОВ", "1845 – 1874", 290))):
        _ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")

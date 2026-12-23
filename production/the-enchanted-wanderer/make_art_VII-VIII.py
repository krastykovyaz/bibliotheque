#!/usr/bin/env python3
"""Pictures for chapters VII and VIII of The Enchanted Wanderer: Flyagin among the Tatars (felt tents, the Natashas and the Kolki, the longing for home),
the missionaries, the grave by the lake, the old Jew's tale by the fire.  Run from the book folder:  ../pipeline/.venv/bin/python make_art_VII-VIII.py"""
import math, os
import artlib
from art_common import *

# ---------------------------------------------------------------- figures in any pose (stand / sit / kneel / ground), with caps placed at the right height
FLY = dict(hair="#2c2018", style="short", moust="#2c2018", wide=1.3, tall=1.05, coat="#38465a")
def TAT(coat="#a8442c", trousers="#3a4a3a"): return dict(hair="#2a1c16", style="bald", moust="#2a1c16", trousers=trousers, wide=1.1, coat=coat)
MISS1 = dict(hair="#5a4632", style="long", beard=("#5a4632", 46), coat="#2c2826", trousers="#2c2826", wide=1.0)
MISS2 = dict(hair="#8a5a34", style="long", beard=("#8a5a34", 40), coat="#3a3028", trousers="#3a3028", wide=.95)
JEW = dict(hair="#d8d4cc", style="long", beard=("#e6e2da", 72), coat="#6a5a44", trousers="#4a3e30", wide=.9)
SHOE = ell(104, -7, 28, 10, INK)


def _cap(kind, t, dy):
    hy = -262 * t - 40 + dy
    if kind == "tatar":
        return tatar_cap(0, dy, 1, 1, t)
    if kind == "tatar_red":
        return tatar_cap(0, dy, 1, 1, t, col="#6a2a30")
    if kind == "turban":
        return ell(8, hy - 18, 34, 18, "#ece6d8") + ell(8, hy - 30, 25, 14, "#f6f2e8") + path(f"M-20 {hy-18:.0f} Q8 {hy-6:.0f} 36 {hy-20:.0f}", "none", "#c8c0b0", 3)
    if kind == "hat":
        return ell(8, hy - 26, 50, 8, "#1c1818") + path(f"M-16 {hy-28:.0f} L-12 {hy-54:.0f} Q8 {hy-62:.0f} 28 {hy-54:.0f} L32 {hy-28:.0f} Z", "#1c1818")
    if kind == "skull":
        return path(f"M-14 {hy-20:.0f} Q8 {hy-40:.0f} 30 {hy-20:.0f} Z", "#1a1620")
    return ""


def fig(p, pose="stand", cap=None, bow=0, legs=None, cross=False, rags=False, **k):
    """A man (local coords, feet/seat on the ground at 0,0, facing right). p = dict of man() params."""
    q = dict(p); q.update(k)
    t = q.get("tall", 1.0)
    trou = legs or q.get("trousers", "#201d28")
    extra = ""
    if cross:
        sh = (-140 * t if pose == "stand" else -100) - 122 * t
        extra += path(f"M-10 {sh+2:.0f} Q8 {sh+40:.0f} 24 {sh+4:.0f}", "none", "#b8a070", 3) + rect(4, sh + 36, 6, 24, "#c8a858") + rect(-2, sh + 42, 18, 6, "#c8a858")
    if pose == "stand":
        b = man(0, 0, 1, 1, **q) + extra + _cap(cap, t, 0)
        if rags:
            hip = -140 * t
            b = b + path(f"M{-38*q.get('wide',1):.0f} {hip+10:.0f} l10 26 l8 -18 l10 30 l9 -22 l11 28 l10 -24 l10 20 l8 -30 Z", q["coat"])
        return b
    q["trousers"] = "none"
    up = man(0, 0, 1, 1, sit=True, **q).replace(SHOE, "") + extra + _cap(cap, t, 140 * t - 100)
    if pose == "sit":                       # on a seat 100 high: draw the legs forward again
        return limb("M-6 -106 L84 -104 L88 -8", trou, 34) + ell(104, -7, 28, 10, INK) + up
    if pose == "kneel":
        lg = limb("M-4 -104 L18 -20 L-86 -14", trou, 32) + ell(-98, -9, 22, 9, INK)
        return lg + (f'<g transform="rotate({bow} 0 -100)">{up}</g>' if bow else up)
    if pose == "ground":                    # sitting cross-legged on the ground
        lg = ell(26, -20, 74, 22, trou) + ell(88, -10, 20, 9, INK) + ell(-34, -10, 18, 8, INK)
        rot = f" rotate({bow} 0 -100)" if bow else ""
        return f'<g transform="translate(0 80){rot}">{up}</g>' + lg
    raise ValueError(pose)


def P(p, x, y, s=1.0, flip=1, **k): return g(fig(p, **k), x, y, s, flip)
def fly(x, y, s=1.0, flip=1, **k): return P(FLY, x, y, s, flip, **k)
def tat(x, y, s=1.0, flip=1, coat="#a8442c", cap="tatar", trousers="#3a4a3a", **k): return P(TAT(coat, trousers), x, y, s, flip, cap=cap, **k)


def natasha(x, y, s=1.0, flip=1, dress="#2c6a5a", scarf="#c8402c", **k):
    return woman(x, y, s, flip, dress=dress, hair=scarf, style="scarf", **k)


def kolka(x, y, s=1.0, flip=1, col="#b84a30", arm=None):
    return child(x, y, s, flip, col=col, hair="#2a1c16", arm=arm)


# ---------------------------------------------------------------- the steppe and its things
def yurt(x, y, s=1.0, felt="#d9cdb2", door="closed", smoke=False, seed=1, shade=.14):
    dark = "#a8987a"
    b = rect(-150, -104, 300, 104, felt) + path("M-162 -98 Q-96 -192 0 -210 Q96 -192 162 -98 Z", felt)
    b += path("M-162 -98 Q-96 -192 0 -210 Q96 -192 162 -98", "none", dark, 4)
    for yy in (-36, -74):
        b += line(-150, yy, 150, yy, "#7a5a3a", 5)
    b += path("M-120 -130 Q0 -172 120 -130", "none", "#7a5a3a", 5) + ell(0, -207, 26, 7, "#6a4e36")
    b += path("M-150 -104 Q-150 -40 -150 0", "none", dark, 3)
    b += path("M20 -208 Q100 -186 162 -98 L150 -98 L150 0 L40 0 Q60 -100 20 -208 Z", "#000", e=op(shade))
    if door == "closed":
        b += rect(-32, -92, 64, 92, "#7a2e24", 3) + rect(-24, -84, 48, 84, "#a8442c") + path("M-24 -60 L0 -76 L24 -60 M-24 -30 L0 -46 L24 -30", "none", "#e0b050", 4)
    elif door == "open":
        b += rect(-34, -94, 68, 94, "#2a1a16", 3) + rect(-40, -112, 80, 22, "#b8a888", 10) + line(-34, -94, 34, -94, "#7a2e24", 5)
    elif door == "lit":
        b += glow(0, -46, 150, "#ffb05a", .5) + rect(-32, -92, 64, 92, "#ffb860", 3) + rect(-22, -80, 44, 80, "#ffd890") + rect(-40, -112, 80, 22, "#7a6a54", 10)
    out = g(b, x, y, s)
    if smoke:
        r = R(seed)
        sx, sy = x, y - 210 * s
        d = f"M{sx:.0f} {sy:.0f} " + " ".join(f"q{r.uniform(-30, 30) * s:.0f} {-40 * s:.0f} {r.uniform(-10, 30) * s:.0f} {-80 * s:.0f}" for _ in range(4))
        out += path(d, "none", "#c8ccd4", 14 * s, op(.35)) + path(d, "none", "#e0e4ea", 6 * s, op(.3))
    return out


def feather_grass(seed, y0, y1, n, col="#f4f0e2", o=.55, lean=1):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(-40, W + 40), r.uniform(y0, y1)
        k = .3 + 1.6 * (y - y0) / max(1, (y1 - y0))
        L = r.uniform(30, 60) * k
        out += path(f"M{x:.0f} {y:.0f} q{lean*L*.15:.0f} {-L*.6:.0f} {lean*L*.75:.0f} {-L:.0f}", "none", col, max(1.5, 2.4 * k), op(f"{o * r.uniform(.5, 1):.2f}"))
    return out


def steppe_waves(y0, y1, col="#efe8d4", n=9, seed=4):
    r = R(seed)
    out = ""
    for i in range(n):
        yy = y0 + (y1 - y0) * (i + .5) / n
        x = r.uniform(-200, 200)
        out += path(f"M{x:.0f} {yy:.0f} " + " ".join(f"q{90+i*12} {-10-i*1.5:.0f} {180+i*24} 0" for _ in range(12)), "none", col, 6 + i * 2.4, op(f"{.10 + .02 * i:.2f}"))
    return out


def church_far(x, y, s=1.0, col="#efe6d6", o=.35):
    b = rect(-40, -90, 80, 90, col) + rect(-24, -130, 48, 40, col) + ell(0, -134, 26, 22, col) + path("M-14 -150 Q0 -190 14 -150 Z", col)
    b += line(0, -176, 0, -212, col, 5) + line(-12, -198, 12, -198, col, 5)
    b += rect(52, -150, 34, 150, col) + path("M50 -150 Q69 -200 88 -150 Z", col) + line(69, -190, 69, -222, col, 4) + line(60, -210, 78, -210, col, 4)
    return g(b, x, y, s, 1, op(o))


def felt_rug(x, y, w, h, col="#8a3a2c", edge="#e0b050"):
    return path(f"M{x-w/2:.0f} {y:.0f} L{x+w/2:.0f} {y:.0f} L{x+w/2+30:.0f} {y+h:.0f} L{x-w/2-30:.0f} {y+h:.0f} Z", col) + \
        path(f"M{x-w/2+14:.0f} {y+6:.0f} L{x+w/2-14:.0f} {y+6:.0f} L{x+w/2+12:.0f} {y+h-6:.0f} L{x-w/2-12:.0f} {y+h-6:.0f} Z", "none", edge, 4, op(.7)) + \
        "".join(path(f"M{x+dx-18:.0f} {y+h/2:.0f} L{x+dx:.0f} {y+h/2-10:.0f} L{x+dx+18:.0f} {y+h/2:.0f} L{x+dx:.0f} {y+h/2+10:.0f} Z", edge, e=op(.7)) for dx in (-w * .25, 0, w * .25))


def staff(x1, y1, x2, y2, w=9): return line(x1, y1, x2, y2, "#5a3e26", w)


def thin_horse(x, y, s=1.0, flip=1, col="#6a5a4a"):
    b = horse(0, 0, 1, 1, col)
    b += path("M-112 -170 C-140 -150 -150 -110 -170 -70 M-116 -160 C-150 -140 -156 -96 -182 -66", "none", "#2a221c", 8)
    b += "".join(line(-60 + i * 22, -170, -54 + i * 22, -130, "#3a2e24", 3, op(.5)) for i in range(5))   # ribs
    return g(b, x, y, s, flip)


def fire(x, y, s=1.0, glow_r=520):
    b = glow(x, y - 40 * s, glow_r * s, "#ff9a3a", .55)
    f = "".join(line(-60 + i * 30, 6, 60 - i * 30, -10, "#3a2418", 12) for i in range(4))
    f += path("M-56 0 C-60 -60 -20 -70 -10 -140 C10 -90 30 -100 24 -170 C60 -110 70 -50 56 0 Z", "#e8602a")
    f += path("M-34 0 C-36 -40 -6 -60 0 -110 C14 -70 34 -60 34 0 Z", "#f8a83a") + path("M-14 0 C-14 -30 0 -40 4 -64 C14 -40 20 -20 16 0 Z", "#ffe08a")
    return b + g(f, x, y, s)


def book(x, y, s=1.0, rot=0):
    b = path("M0 0 L-70 -12 L-70 34 L0 46 Z", "#f2ead6") + path("M0 0 L70 -12 L70 34 L0 46 Z", "#e8dfc6") + path("M-74 -12 L-74 38 L0 52 L74 38 L74 -12 L70 34 L0 46 L-70 34 Z", "#4a2a20")
    b += "".join(line(-62, -2 + i * 8, -8, 6 + i * 8, "#6a5a48", 2, op(.6)) for i in range(5)) + "".join(line(8, 6 + i * 8, 62, -2 + i * 8, "#6a5a48", 2, op(.6)) for i in range(5))
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot}) scale({s:.3f})">{b}</g>'


def reeds(seed, x0, x1, y, n, col="#5a6a3a", h=90):
    r = R(seed)
    out = ""
    for _ in range(n):
        x = r.uniform(x0, x1)
        hh = r.uniform(.5, 1) * h
        out += path(f"M{x:.0f} {y:.0f} q{r.uniform(-8, 8):.0f} {-hh/2:.0f} {r.uniform(-14, 14):.0f} {-hh:.0f}", "none", col, 4)
        if r.random() < .35:
            out += ell(x + r.uniform(-8, 8), y - hh + 6, 5, 16, "#6a4a2a")
    return out


def flakes(seed, n, o=.7):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, H), r.uniform(1.5, 4), "#f4f6fa", op(f"{r.uniform(.3, o):.2f}")) for _ in range(n))


def steppe_day(seed=1, hor=470, sky=("#7fb2d6", "#cfe0e4", "#f6e8c4"), ground=("#d8c486", "#b69a52", "#8a7038"), sun=(1250, 120)):
    b = vgrad(0, 0, W, hor + 20, *sky) + glow(sun[0], sun[1], 420, "#fff6d0", .7) + circ(sun[0], sun[1], 46, "#fffbe8")
    b += hill(hor - 8, "#c9c0a0", seed + 1, 10) + hill(hor + 6, "#c8b47c", seed + 2, 8)
    b += vgrad(0, hor + 12, W, H - hor - 12, *ground)
    return b


# ---------------------------------------------------------------- the pictures
def agashimolla_camp():
    """VII 1: Agashimolla's Tatars have carried Flyagin off to their camp and offer him new Natashas."""
    b = steppe_day(11, 470)
    for i, (x, s) in enumerate(((80, .28), (230, .32), (390, .26), (1450, .3), (1560, .26), (620, .24))):
        b += yurt(x, 492, s, felt="#e0d6c0", door="closed", shade=.1, seed=i)
    b += "".join(g(horse(0, 0, 1, 1, c), x, 500, .2, f) for x, c, f in ((760, "#7a4a2c", 1), (840, "#c8b08a", -1), (900, "#3a2a20", 1), (1080, "#8a5a34", -1)))
    b += yurt(260, 600, .62, smoke=True, seed=3) + yurt(1160, 590, .55, felt="#d2c6aa", door="open", seed=4)
    b += steppe_waves(520, 760, "#f0e8cc", 8, 5) + feather_grass(6, 520, 700, 160, o=.45)
    b += yurt(1380, 780, 1.45, felt="#dccfb2", door="open", seed=5)
    b += felt_rug(470, 750, 300, 70, "#7a2e28")
    b += staff(300, 812, 520, 760, 10)
    b += fly(460, 800, 1.18, 1, pose="ground", arm=[(40, 50), (70, 96)], arm2=[(-6, 60), (22, 108)])
    b += tat(760, 808, 1.12, -1, coat="#2c6a4c", cap="tatar_red", arm=[(36, 40), (84, 26)])
    b += natasha(930, 802, 1.0, -1, dress="#b0442c", scarf="#2c5a3a", arm=[(10, 56), (16, 60)])
    b += natasha(1050, 810, 1.04, -1, dress="#3a6a8a", scarf="#8a2430", arm=[(12, 58), (20, 62)])
    b += tat(620, 680, .66, 1, coat="#c8a040", arm=[(20, 60), (40, 96)]) + tat(560, 676, .62, 1, coat="#8a3a5a")
    b += feather_grass(7, 780, 900, 70, o=.5)
    return b


def kolka_at_tent():
    """VII 16-28: at the flap of his felt tent, Flyagin strokes a little Kolka's head and gazes over the burning feather-grass towards a far, dreamed-of church."""
    b = steppe_day(21, 500, sky=("#9cc2d8", "#e6e4d0", "#fbecc4"), ground=("#e2d6aa", "#c8b478", "#9a8048"), sun=(980, 110))
    b += rect(0, 470, W, 70, "#fbf2dc", 0, op(.35)) + church_far(1290, 512, .7, col="#b8b0b8", o=.55)
    b += steppe_waves(520, 860, "#f8f2e2", 10, 9) + feather_grass(22, 515, 860, 420, o=.6, lean=1)
    b += yurt(1000, 560, .34, seed=8) + yurt(860, 556, .28, seed=9)
    b += kolka(1100, 640, .6, -1, col="#3a6a8a") + kolka(1180, 646, .56, 1, col="#c8a040")
    b += yurt(300, 830, 1.75, felt="#dacdb0", door="open", seed=7)
    b += natasha(70, 830, 1.0, 1, dress="#2c6a5a", scarf="#c8402c", arm=[(16, 50), (24, 30)])
    b += fly(430, 846, 1.22, 1, pose="ground", arm=[(48, 22), (90, 12)], arm2=[(-4, 62), (30, 102)])
    b += kolka(590, 850, 1.05, -1, col="#b84a30", arm=[(20, 40), (30, 70)])
    b += feather_grass(23, 830, 900, 80, o=.6)
    return b


def winter_prayer():
    """VII 30: a winter night on the frozen steppe; behind the camp Flyagin kneels in the snow and prays for home."""
    b = starsky(31, 110, 600, "#0a1230", "#2a3a62") + glow(1240, 140, 260, "#dfe8ff", .5) + circ(1240, 140, 40, "#f2f4fa")
    b += hill(520, "#3a4668", 32, 14) + hill(560, "#8a98b8", 33, 10)
    b += vgrad(0, 580, W, 320, "#c8d2e6", "#9aa8c4", "#7a88a8")
    r = R(34)
    b += "".join(line(x, y, x + r.uniform(-6, 6), y - r.uniform(8, 20), "#5a5a48", 3, op(.6)) for x, y in ((r.uniform(0, W), r.uniform(600, 890)) for _ in range(140)))
    for i, (x, y, s, d) in enumerate(((180, 640, .55, "lit"), (380, 652, .7, "closed"), (600, 640, .5, "lit"), (90, 620, .38, "closed"))):
        b += yurt(x, y, s, felt="#8a90a4", door=d, smoke=True, seed=40 + i, shade=.25)
        b += path(f"M{x-160*s:.0f} {y-100*s:.0f} Q{x-96*s:.0f} {y-194*s:.0f} {x:.0f} {y-212*s:.0f} Q{x+96*s:.0f} {y-194*s:.0f} {x+160*s:.0f} {y-100*s:.0f}", "none", "#eef2fa", 10 * s, op(.8))
    b += thin_horse(820, 680, .5, -1, "#5a4a40") + thin_horse(940, 690, .46, 1, "#7a6a58")
    b += ell(1130, 840, 220, 30, "#6a789a", op(.5))
    b += fly(1130, 840, 1.28, -1, pose="kneel", tilt=-8, arm=[(26, 54), (40, 6)], arm2=[(16, 58), (34, 10)])
    b += flakes(35, 160)
    return b


def unfeeling_statue():
    """VIII 1-9: Flyagin sits at his tent like an unfeeling statue; at dusk the camp stirs: two strangers from Russia are coming."""
    b = steppe_day(41, 480, sky=("#5a6a98", "#d8a07a", "#f6c88a"), ground=("#b89a62", "#8a6a3e", "#5a4428"), sun=(1360, 430))
    b += yurt(1000, 520, .34, felt="#c8b498", seed=12) + yurt(1120, 528, .3, felt="#c8b498", seed=13) + yurt(1480, 522, .3, felt="#c8b498", seed=14)
    b += g(path("M-70 -30 L70 -30 L70 0 L-70 0 Z", "#3a2a20") + circ(-46, 4, 18, "none", 'stroke="#2a1c14" stroke-width="5"') + circ(46, 4, 18, "none", 'stroke="#2a1c14" stroke-width="5"'), 1250, 520, .7)
    b += g(horse(0, 0, 1, 1, "#4a3424"), 1350, 534, .3, -1)
    b += man(1210, 512, .3, 1, coat="#2c2826", hair="#5a4632", style="long", beard=("#5a4632", 40)) + man(1170, 512, .3, 1, coat="#3a3028", hair="#8a5a34", style="long", beard=("#8a5a34", 36))
    b += tat(880, 620, .5, 1, coat="#c8a040", arm=[(30, 30), (60, -30)]) + tat(800, 626, .52, 1, coat="#2c6a4c") + tat(720, 640, .56, 1, coat="#8a3a5a", arm=[(36, 40), (70, 10)])
    b += feather_grass(42, 500, 760, 150, col="#f0d8b0", o=.4)
    b += yurt(250, 800, 1.5, felt="#c8b898", door="open", seed=15, shade=.2)
    b += g(rect(-80, -118, 160, 118, "#6a4a2c", 8) + rect(-80, -118, 160, 16, "#8a6a3a", 6), 450, 830, 1)
    b += staff(560, 820, 610, 520, 10)
    b += fly(470, 830, 1.22, 1, pose="sit", arm=[(40, 60), (110, 70)], arm2=[(-4, 60), (40, 100)])
    b += feather_grass(43, 820, 900, 60, col="#e8c898", o=.5)
    return b


def yurt_inside(light=True):
    b = rect(0, 0, W, H, "#3a2a22")
    b += path("M0 0 L1600 0 L1600 560 L0 560 Z", "#8a7458")
    for i in range(-14, 40):
        b += line(i * 60, 600, i * 60 + 340, 120, "#4a3424", 5, op(.6)) + line(i * 60, 120, i * 60 + 340, 600, "#4a3424", 5, op(.6))
    b += rect(0, 100, W, 22, "#6a4a30")
    for i in range(0, 17):
        x = -200 + i * 125
        b += line(x, 110, 800, -260, "#6a4a2e", 12)
    b += rect(0, 0, W, 104, "#5a4230", 0, op(.55))
    if light:
        b += path("M690 0 L910 0 L1060 900 L560 900 Z", "#fff2c8", e=op(.12)) + glow(800, 40, 300, "#fff0c0", .5)
    b += vgrad(0, 560, W, 340, "#6a3a2a", "#3a2018")
    b += felt_rug(800, 600, 900, 220, "#8a3a2c", "#e0b050")
    return b


def missionaries_in_yurt():
    """VIII 10-17: in a crowded yurt two travelling Russian clergy preach to the mullahs and dervishes; Flyagin falls at their feet."""
    b = yurt_inside()
    b += tat(150, 830, 1.0, 1, coat="#2c6a4c", cap="turban", pose="ground", arm=[(30, 60), (50, 100)])
    b += tat(330, 790, .86, 1, coat="#c8a040", pose="ground", arm=[(28, 58), (50, 98)])
    b += tat(480, 740, .7, 1, coat="#ece6d8", cap="turban", pose="ground", trousers="#5a4a3a")
    b += tat(1130, 745, .7, -1, coat="#8a3a5a", cap="turban", pose="ground")
    b += tat(1290, 790, .86, -1, coat="#a8442c", pose="ground", arm=[(28, 58), (50, 98)])
    b += tat(1460, 830, 1.0, -1, coat="#3a5a7a", cap="tatar_red", pose="ground", arm=[(30, 60), (50, 100)])
    b += P(MISS1, 900, 760, 1.12, -1, cap="hat", cross=True, arm=[(56, 20), (96, -50)])
    b += P(MISS2, 1020, 740, 1.06, -1, cap="hat", cross=True, arm=[(30, 50), (40, 20)]) + book(1000, 560, .5, -8)
    b += fly(640, 800, 1.15, 1, pose="kneel", bow=48, arm=[(10, 60), (20, 120)], arm2=[(0, 60), (10, 116)])
    return b


def little_book():
    """VIII 18-31: in a tent apart Flyagin begs the missionaries to ransom him; they show him their register of converts."""
    b = steppe_day(51, 470, sky=("#8ab0cc", "#e6dcc4", "#f4dcb0"), ground=("#cdb680", "#a88c52", "#7a6034"), sun=(220, 150))
    b += yurt(300, 520, .4, seed=20, smoke=True) + yurt(430, 514, .3, seed=21) + yurt(160, 516, .32, seed=22)
    b += feather_grass(52, 490, 900, 260, o=.45)
    b += path("M760 300 L1500 300 L1580 860 L700 860 Z", "#d6c8a8") + path("M760 300 L1500 300 L1470 330 L790 330 Z", "#b8a888")
    b += path("M780 330 L1480 330 L1540 860 L740 860 Z", "#4a3a2c") + path("M700 860 L760 300 L640 860 Z", "#c8b898") + path("M1500 300 L1580 860 L1640 860 Z", "#c8b898")
    b += line(760, 300, 640, 860, "#7a5a3a", 6) + line(1500, 300, 1640, 860, "#7a5a3a", 6)
    b += felt_rug(1140, 800, 640, 70, "#6a2e28")
    b += g(rect(-70, -64, 140, 64, "#7a5a36", 6) + rect(-70, -64, 140, 12, "#9a7a48", 5), 1200, 830, 1)
    b += P(MISS1, 1200, 836, 1.08, -1, pose="sit", cap="hat", cross=True, arm=[(24, 60), (60, 70)], arm2=[(-10, 60), (30, 84)])
    b += book(1100, 620, .9, -6)
    b += P(MISS2, 1380, 836, 1.08, -1, cap="hat", cross=True, arm=[(30, 50), (90, 70)])
    b += fly(760, 850, 1.22, 1, pose="kneel", arm=[(40, 40), (96, 10)], arm2=[(30, 50), (84, 30)])
    b += feather_grass(53, 840, 900, 50, o=.5)
    return b


def grave_by_lake():
    """VIII 32-36: by the steppe lake Flyagin bows to the ground over the fresh grave where he buried the martyred missionary; his little son stands by."""
    b = vgrad(0, 0, W, 560, "#3a3a6a", "#b86a6a", "#f2b070", "#f8d8a0") + glow(1180, 470, 360, "#ffd890", .7) + circ(1180, 478, 40, "#fff0c8")
    b += hill(470, "#7a5a6a", 61, 12) + hill(494, "#5a4a52", 62, 8)
    b += vgrad(0, 500, W, 170, "#e8b080", "#9a7a8a") + ell(1180, 540, 260, 10, "#fff0c8", op(.5)) + "".join(line(980 + i * 40, 560 + i * 9, 1380 - i * 40, 560 + i * 9, "#fff0c8", 3, op(.35)) for i in range(6))
    b += path("M0 620 C300 600 600 660 900 650 C1200 640 1400 600 1600 610 L1600 900 L0 900 Z", "#6a5a38") + vgrad(0, 680, W, 220, "#6a5a38", "#3a3020")
    b += reeds(63, 0, 420, 640, 70, "#4a4a2a", 120) + reeds(64, 1250, 1600, 632, 60, "#4a4a2a", 110)
    b += feather_grass(65, 680, 900, 120, col="#e8c8a0", o=.4)
    b += path("M600 806 C640 746 860 736 920 806 Z", "#5a4026") + path("M620 804 C660 760 840 754 900 804", "none", "#7a5a36", 6)
    b += line(950, 806, 950, 690, "#3a2618", 9) + line(920, 722, 980, 722, "#3a2618", 8)
    b += fly(400, 830, 1.2, 1, pose="kneel", bow=84, arm=[(44, 0), (96, -4)], arm2=[(40, 6), (90, 4)])
    b += kolka(1120, 820, 1.0, -1, col="#3a6a8a", arm=[(6, 56), (10, 96)])
    return b


def old_jew_tells():
    """VIII 44: by the night fire an old Jew in rags tells the Tatars of the learned rabbi; Flyagin listens among them."""
    b = starsky(71, 90, 560, "#080a20", "#24203a")
    b += hill(500, "#1a1824", 72, 12) + vgrad(0, 540, W, 360, "#2a2228", "#140e12")
    for x, s in ((160, .6), (420, .5), (1200, .55), (1460, .62)):
        b += yurt(x, 590, s, felt="#3a3230", door="closed", shade=.3, seed=int(x))
    b += fire(800, 760, 1.0, 640)
    b += g(ell(0, 0, 320, 60, "#ff9a3a", op(.12)), 800, 770)
    b += tat(1000, 760, .74, -1, coat="#8a3a5a", pose="ground") + tat(1150, 790, .86, -1, coat="#2c6a4c", cap="turban", pose="ground", arm=[(28, 58), (50, 98)])
    b += tat(620, 740, .66, 1, coat="#c8a040", pose="ground") + tat(260, 800, .9, 1, coat="#a8442c", pose="ground", arm=[(30, 40), (40, 90)])
    b += P(JEW, 470, 800, 1.18, 1, cap="skull", rags=True, arm=[(56, 10), (100, -56)], arm2=[(10, 60), (40, 96)])
    b += fly(1340, 840, 1.2, -1, pose="ground", arm=[(30, 56), (44, 100)])
    b += rect(0, 0, W, H, "#ff8a2a", 0, op(.05))
    return b


NAMES = {"07a_agashimolla_camp": agashimolla_camp, "07b_kolka_at_the_tent": kolka_at_tent, "07c_winter_prayer": winter_prayer,
         "08a_unfeeling_statue": unfeeling_statue, "08b_missionaries_in_yurt": missionaries_in_yurt, "08c_the_little_book": little_book,
         "08d_grave_by_the_lake": grave_by_lake, "08e_old_jew_by_the_fire": old_jew_tells}

if __name__ == "__main__":
    import sys
    os.makedirs("art", exist_ok=True)
    for n, fn in NAMES.items():
        if len(sys.argv) > 1 and n not in sys.argv[1:]:
            continue
        artlib._ids[0] = 0
        open(f"art/{n}.svg", "w").write(svg(fn()))
    print(len(NAMES), "pictures")

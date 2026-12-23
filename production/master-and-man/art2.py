#!/usr/bin/env python3
"""Shared drawing parts for the illustrations of Master and Man (1600x900, flat colour): winter skies and snow, blizzard layers, stakes, willows, log huts,
the sleigh and Mukhorty, the people (the same everywhere: Vasily Andreich stout in a long fur coat and fur hat, a red face and a clipped moustache; Nikita lean,
a grey beard, a patched grey gown and a worn cap). Built on artlib.py."""
import math
import artlib
from artlib import *

SNOW1, SNOW2, SNOW3 = "#eef2f6", "#d3dce7", "#b3c0d1"
LOG, LOGD = "#7a5538", "#5c3e28"


# ---------------------------------------------------------------- the people
def vasily(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#5a4232")
    k.setdefault("hat", ("fur", "#3a2a22", "#6a5242"))
    k.setdefault("collar", "#8a6a50")
    return man(x, y, s, flip, hair="#6a4a30", style="short", moust="#6a4a30", wide=1.32, tall=.98, shirt="#e8e0d0", **k)


def nikita(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#6f6a5e")
    k.setdefault("hat", ("cap", "#4a3c30", "#2a2018"))
    return man(x, y, s, flip, hair="#8a8478", style="short", beard=("#a8a296", 44), wide=.9, tall=.98, trousers="#4a4036", shirt="#cfc6b4", **k)


def petrukha(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#8a6044")
    k.setdefault("hat", ("cap", "#6a3a2a", "#2a1c18"))
    return man(x, y, s, flip, hair="#c8a060", style="short", wide=1.0, tall=1.0, shirt="#b8403a", **k)


def taras(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#e6e0d2")
    return man(x, y, s, flip, hair="#e8e4da", style="bald", beard=("#f0ece4", 64), wide=1.0, tall=.97, trousers="#4a4640", shirt="#e6e0d2", **k)


def peasant(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#7a6a58")
    k.setdefault("hat", ("fur", "#5a4636", "#8a7a68"))
    return man(x, y, s, flip, hair="#6a5038", style="short", beard=("#6a5038", 36), wide=1.05, tall=1.0, **k)


def isay(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#4a4a50")
    k.setdefault("hat", ("fur", "#2e2a28", "#5a5450"))
    return man(x, y, s, flip, hair="#2a2220", style="short", beard=("#2a2220", 52), moust="#2a2220", wide=1.02, tall=1.12, **k)


def mistress(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#8a8f9c")
    return woman(x, y, s, flip, hair="#6a5038", style="scarf", wide=1.12, **k)


def cook(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#8a3a3a")
    return woman(x, y, s, flip, hair="#5a4030", style="scarf", wide=1.25, **k)


def grandma(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#5a4a58")
    return woman(x, y, s, flip, hair="#d8d4cc", style="scarf", wide=1.1, **k)


def boy(x, y, s=1.0, flip=1):
    return child(x, y, s * 1.05, flip, col="#3a3238", hair="#c8a060")


# ---------------------------------------------------------------- sky, snow, weather
def sky(h, top, bot):
    return vgrad(0, 0, W, h, top, bot)


def snow_ground(y, seed=1, cols=(SNOW1, SNOW2), drifts=9, shade=SNOW3):
    r = R(seed)
    b = vgrad(0, y, W, H - y, cols[0], cols[1])
    for _ in range(drifts):
        cx, cy = r.uniform(-100, W + 100), r.uniform(y + 20, H - 10)
        b += ell(cx, cy, r.uniform(160, 420), r.uniform(14, 40), shade, op(f"{r.uniform(.25, .55):.2f}"))
    for _ in range(drifts):
        cx, cy = r.uniform(-100, W + 100), r.uniform(y + 10, H - 20)
        b += ell(cx, cy - 6, r.uniform(120, 300), r.uniform(8, 22), "#ffffff", op(f"{r.uniform(.35, .7):.2f}"))
    return b


def snow_hills(y, seed, col=SNOW2, amp=30):
    return hill(y, col, seed, amp)


def flakes(seed, n, o=.8, rmin=1.5, rmax=4.5, y0=0, y1=H):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(y0, y1), r.uniform(rmin, rmax), "#ffffff", op(f"{r.uniform(.3, o):.2f}")) for _ in range(n))


def streaks(seed, n, o=.55, slant=1.0, col="#ffffff", y0=0, y1=H, L=(40, 130), wd=(2, 5)):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(-100, W + 100), r.uniform(y0, y1)
        l = r.uniform(*L)
        out += line(x, y, x - l * slant, y + l * .22, col, r.uniform(*wd), op(f"{r.uniform(.15, o):.2f}"))
    return out


def haze(o=.5, col="#ffffff", y0=0, y1=H):
    i = artlib._id()
    return (f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{col}" stop-opacity="{o}"/><stop offset=".5" stop-color="{col}" stop-opacity="{o*.35:.2f}"/>'
            f'<stop offset="1" stop-color="{col}" stop-opacity="{o}"/></linearGradient></defs>' + rect(0, y0, W, y1 - y0, f"url(#{i})"))


def blizzard(seed, n=70, o=.55, whiteout=.0, col="#ffffff"):
    b = streaks(seed, n, o, 1.0, col) + flakes(seed + 1, n * 2, .8)
    if whiteout:
        b += haze(whiteout, col)
    return b


def moon(x, y, r=60, col="#f4eed8", glo=.35):
    return glow(x, y, r * 6, "#cfd8f0", glo) + circ(x, y, r, col) + circ(x + r * .25, y - r * .1, r * .9, col, op(.0))


def stars(seed, n=60, h=420):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, h), r.uniform(1.2, 2.8), "#f4efe0", op(f"{r.uniform(.4, 1):.2f}")) for _ in range(n))


def stake(x, y, h=150, s=1.0, snow=True):
    """A road stake with a twist of straw at its top; (x, y) = its foot."""
    b = line(x, y, x + 2, y - h * s, "#5a4430", 7 * s) + path(f"M{x+2:.0f} {y-h*s:.0f} l-14 -20 M{x+2:.0f} {y-h*s:.0f} l12 -24 M{x+2:.0f} {y-h*s:.0f} l0 -28", "none", "#c8b070", 4 * s)
    if snow:
        b += ell(x, y, 22 * s, 7 * s, SNOW1)
    return b


def willow(x, base, h, seed=1, col="#3a2e26", leaves=False):
    r = R(seed)
    b = path(f"M{x-14} {base} L{x-7} {base-h*.5:.0f} L{x+7} {base-h*.5:.0f} L{x+14} {base} Z", col)
    for _ in range(9):
        a = math.radians(r.uniform(-62, 62) - 90)
        L = h * r.uniform(.35, .6)
        x1, y1 = x + r.uniform(-8, 8), base - h * r.uniform(.4, .62)
        x2, y2 = x1 + L * math.cos(a), y1 + L * math.sin(a)
        b += line(x1, y1, x2, y2, col, r.uniform(4, 9))
        for _ in range(4):
            t = r.uniform(.4, 1)
            b += line(x1 + (x2 - x1) * t, y1 + (y2 - y1) * t, x1 + (x2 - x1) * t + r.uniform(-30, 30), y1 + (y2 - y1) * t - r.uniform(20, 60), col, 3)
    return b


def snowcap(x, y, w, h=18):
    return path(f"M{x-w/2:.0f} {y} Q{x-w/4:.0f} {y-h*1.4:.0f} {x:.0f} {y-h:.0f} Q{x+w/4:.0f} {y-h*1.6:.0f} {x+w/2:.0f} {y} Z", SNOW1)


def logs(x, y, w, h, col=LOG, dark=LOGD, step=26):
    b = rect(x, y, w, h, col)
    for yy in range(int(y), int(y + h), step):
        b += rect(x, yy, w, 3, dark, 0, op(.7)) + "".join(circ(x + 8, yy + step / 2, 3, dark, op(.5)) for _ in (0,))
    return b


def izba(x, y, s=1.0, lit=True, w=300, h=150, door=True, snow=True, chimney=True, smoke=False, roof="#4a3a2e"):
    """A log cottage seen from the front; (x, y) = the middle of its foot."""
    b = logs(-w / 2, -h, w, h)
    b += path(f"M{-w/2-30} {-h+6} L0 {-h-w*.28:.0f} L{w/2+30} {-h+6} Z", roof)
    if snow:
        b += path(f"M{-w/2-34} {-h+8} L0 {-h-w*.28-10:.0f} L{w/2+34} {-h+8} L{w/2+34} {-h+30} Q0 {-h-w*.28+20:.0f} {-w/2-34} {-h+30} Z", SNOW1)
    if chimney:
        b += rect(w * .22, -h - w * .28 + 20, 36, 70, "#6a5a50") + rect(w * .22 - 4, -h - w * .28 + 12, 44, 12, SNOW1, 4)
        if smoke:
            b += ell(w * .22 + 20, -h - w * .28 - 14, 24, 30, "#c8ccd4", op(.7)) + ell(w * .22 + 40, -h - w * .28 - 60, 32, 36, "#c8ccd4", op(.5))
    for wx in (-w * .3, w * .12):
        b += rect(wx - 6, -h * .78, 62, 56, "#2a1c14", 3) + rect(wx, -h * .78 + 6, 50, 44, "#ffc873" if lit else "#4a5870") + line(wx + 25, -h * .78 + 6, wx + 25, -h * .78 + 50, "#2a1c14", 4)
        b += rect(wx - 10, -h * .78 + 56, 70, 8, SNOW1, 3)
    if door:
        b += rect(w * .36, -h * .62, 56, h * .62, "#3a281c", 3)
    b += ell(0, 0, w * .6, 12, SNOW2)
    return g(b, x, y, s)


def brick_house(x, y, s=1.0, lit=True, w=420, h=190):
    """A big village house with two brick wings and an iron roof."""
    b = rect(-w / 2, -h, w, h, "#a8664a") + "".join(rect(-w / 2, yy, w, 3, "#7a4630", 0, op(.5)) for yy in range(int(-h + 18), 0, 18))
    b += path(f"M{-w/2-26} {-h+4} L{-w/2+60} {-h-110} L{w/2-60} {-h-110} L{w/2+26} {-h+4} Z", "#6a6e74") + path(f"M{-w/2+60} {-h-110} L{w/2-60} {-h-110} L{w/2-60} {-h-96} L{-w/2+60} {-h-96} Z", SNOW1)
    for wx in (-w * .36, -w * .12, w * .12, w * .3):
        b += rect(wx - 6, -h * .8, 56, 70, "#2a1c14", 3) + rect(wx, -h * .8 + 6, 44, 58, "#ffc873" if lit else "#4a5870") + line(wx + 22, -h * .8 + 6, wx + 22, -h * .8 + 64, "#2a1c14", 4)
        b += rect(wx - 10, -h * .8 + 68, 64, 8, SNOW1, 3)
    b += rect(-30, -90, 60, 90, "#3a281c", 3) + ell(0, 0, w * .6, 12, SNOW2)
    return g(b, x, y, s)


def barn(x, y, s=1.0, w=360, h=170):
    b = rect(-w / 2, -h, w, h, "#6a5440") + "".join(rect(xx, -h, 3, h, "#3e2e22", 0, op(.6)) for xx in range(int(-w / 2 + 20), int(w / 2), 28))
    b += path(f"M{-w/2-24} {-h+4} L0 {-h-90} L{w/2+24} {-h+4} Z", "#4a3c30") + path(f"M{-w/2-24} {-h+6} L0 {-h-92} L{w/2+24} {-h+6} L{w/2+24} {-h+26} Q0 {-h-62} {-w/2-24} {-h+26} Z", SNOW1)
    b += rect(-50, -110, 100, 110, "#3a2c20", 3) + ell(0, 0, w * .6, 12, SNOW2)
    return g(b, x, y, s)


def well(x, y, s=1.0):
    """A well with a sweep (a 'crane')."""
    b = rect(-34, -50, 68, 50, "#6a5238") + ell(0, -50, 34, 10, "#2a2018") + rect(-4, -190, 8, 140, "#4a3828") + path("M-90 -210 L120 -150", "none", "#4a3828", 8)
    b += line(-90, -210, -90, -120, "#2a2018", 3) + rect(-100, -122, 20, 18, "#6a5238") + ell(0, 0, 60, 8, SNOW2)
    return g(b, x, y, s)


def fence(x0, x1, y, h=70, col="#5a4430", seed=1):
    r = R(seed)
    b = ""
    for xx in range(int(x0), int(x1), 46):
        b += rect(xx, y - h + r.uniform(-4, 4), 7, h, col)
    b += rect(x0, y - h * .72, x1 - x0, 6, col) + rect(x0, y - h * .32, x1 - x0, 6, col)
    return b + "".join(ell(xx, y - h - 2, 8, 4, SNOW1) for xx in range(int(x0), int(x1), 46))


def frozen_laundry(x, y, s=1.0, flap=0):
    b = line(0, 0, 360, 6, "#3a2c20", 3)
    b += path("M30 4 L30 90 L70 86 L70 4 Z M10 20 L30 30 L30 50 L10 44 Z", "#cf3a30") + path("M96 4 L96 100 L140 96 L140 4 Z M80 22 L96 32 L96 54 L78 46 Z", "#f1eee6")
    b += path("M170 4 L176 100 L196 100 L204 4 Z M206 4 L212 100 L232 100 L240 4 Z", "#d8d0c0") + path("M270 4 L262 80 L330 84 L322 4 Z", "#9a8a78")
    return g(b + rect(-6, 0, 10, 120, "#3a2c20") + rect(356, 6, 10, 120, "#3a2c20"), x, y, s)


# ---------------------------------------------------------------- the sleigh and the horse
def sleigh(x, y, s=1.0, flip=1, straw=True, snow=0.0, back=True):
    """Small sleigh on runners; (x, y) = the ground under its middle; it faces right (the horse goes in front, at +x)."""
    b = ""
    b += path("M-170 -4 Q-176 -34 -150 -34 L150 -34 Q196 -34 206 -64 Q214 -30 170 -4 Z", "#3a2a20")        # runner
    b += rect(-130, -50, 12, 22, "#2a1c14") + rect(0, -50, 12, 22, "#2a1c14") + rect(110, -50, 12, 22, "#2a1c14")
    if back:
        b += path("M-150 -38 C-168 -100 -156 -168 -112 -190 C-96 -150 -100 -90 -96 -40 Z", "#8a6a44")        # the bast back ('zadok')
        b += "".join(path(f"M{-156 + k*3} {-60 - k*22} Q-130 {-70 - k*22} -100 {-60 - k*22}", "none", "#5a4026", 3) for k in range(5))
    b += path("M-140 -34 L-136 -80 L150 -80 L154 -34 Z", "#6a4a30") + rect(-138, -84, 290, 10, "#8a6844", 4)
    if straw:
        b += path("M-130 -84 Q-60 -108 20 -92 Q90 -104 148 -86 L148 -78 L-130 -78 Z", "#d4b45c") + "".join(line(-120 + k * 24, -86, -108 + k * 24, -102, "#e8cc78", 3) for k in range(11))
    b += path("M-110 -86 Q0 -104 130 -86 Q0 -78 -110 -80 Z", "#7a6a50", e=op(.9))
    if snow:
        b += path(f"M-140 -84 Q-60 {-84-70*snow:.0f} 20 {-90-60*snow:.0f} Q100 {-84-80*snow:.0f} 154 -84 Z", SNOW1)
    return g(b, x, y, s, flip)


def harness_horse(x, y, s=1.0, flip=1, blanket=False, frost=False, col="#6a3e24", head_down=False, bow=True, sweat=False):
    """Mukhorty: a dark bay stallion with a pale muzzle; faces right. (x, y) = under his hooves."""
    b = horse(0, 0, 1, 1, col)
    b += path("M170 -228 C186 -226 200 -216 196 -204 L172 -208 Z", "#e6d2b0")        # the pale muzzle
    if blanket:
        b += path("M-100 -176 C-60 -214 40 -210 90 -190 L100 -120 C20 -100 -70 -104 -110 -124 Z", "#7a6a50") + path("M-100 -176 C-60 -214 40 -210 90 -190", "none", "#a89878", 6)
    else:
        b += path("M-36 -190 C0 -208 50 -204 70 -190 L66 -170 C30 -176 -10 -176 -36 -170 Z", "#2a1c14")          # saddle-pad
    b += ell(104, -196, 24, 46, "#3a2418") + path("M96 -230 C110 -210 112 -180 100 -160", "none", "#c8a050", 6)     # the collar
    if bow:
        b += path("M72 -150 C52 -330 170 -352 150 -160", "none", "#b8442e", 10) + path("M72 -150 C52 -330 170 -352 150 -160", "none", "#e8b84a", 3, op(.8))
    if frost:
        b += path("M-112 -176 C-60 -214 40 -214 90 -192 L84 -200 C30 -226 -60 -224 -110 -186 Z", "#ffffff", e=op(.85)) + ell(130, -222, 18, 7, "#ffffff", op(.7)) + ell(-150, -170, 16, 8, "#ffffff", op(.6))
        b += "".join(circ(-90 + k * 26, -150 + (k % 3) * 8, 4, "#ffffff", op(.7)) for k in range(7))
    if sweat:
        b += "".join(circ(-80 + k * 24, -186 + (k % 2) * 8, 5, "#ffffff", op(.6)) for k in range(8))
    return g(b, x, y, s, flip)


def team(x, y, s=1.0, flip=1, riders=(), horse_kw=None, sleigh_kw=None, shafts=True):
    """The sleigh with Mukhorty in front. riders: any of 'V' (Vasily in the back), 'N' (Nikita up front on the left), 'v' (Vasily lying back)."""
    sk = dict(sleigh_kw or {})
    b = sleigh(0, 0, 1, 1, **sk)
    if "V" in riders:
        b += vasily(-30, -40, .6, 1, sit=True, arm=[(30, 40), (70, 44)], arm2=[(20, 30), (52, 38)])
        b += path("M-140 -34 L-136 -80 L150 -80 L154 -34 Z", "#6a4a30") + rect(-138, -84, 290, 10, "#8a6844", 4)
    if "N" in riders:
        b += nikita(80, -36, .58, 1, sit=True, arm=[(30, 40), (66, 56)], arm2=[(20, 30), (40, 44)])
        b += path("M0 -34 L4 -80 L150 -80 L154 -34 Z", "#6a4a30") + rect(0, -84, 152, 10, "#8a6844", 4)
    if shafts:
        b += line(140, -64, 380, -150, "#4a3424", 9) + line(150, -52, 392, -132, "#5a4430", 9)
    b += harness_horse(470, 0, .92, 1, **(horse_kw or {}))
    return g(b, x, y, s, flip)


def wolf(x, y, s=1.0, flip=1, col="#6a6a70"):
    b = path("M-70 -60 C-50 -86 20 -90 60 -70 L84 -88 L96 -62 L120 -54 L94 -44 C70 -26 20 -22 -20 -28 L-60 -20 L-92 -34 Z", col)
    b += path("M-70 -60 L-110 -36 L-92 -30", "none", col, 12) + "".join(line(a, -40, a + 2, 0, col, 11) for a in (-50, -20, 40, 66)) + circ(100, -66, 4, "#f0d870")
    return g(b, x, y, s, flip)


# ---------------------------------------------------------------- interiors
def log_wall(h=640, col="#7a5230", seed=1):
    r = R(seed)
    b = rect(0, 0, W, h, col)
    for yy in range(0, h, 44):
        b += rect(0, yy, W, 4, "#3e2a18", 0, op(.55)) + rect(0, yy + 4, W, 10, "#ffffff", 0, op(.05))
        for xx in range(int(r.uniform(0, 60)), W, 220):
            b += circ(xx, yy + 22, 3, "#3e2a18", op(.5))
    return b


def plank_floor(y, a="#5a3c26", c="#2a1a10"):
    b = vgrad(0, y, W, H - y, a, c)
    for k in range(-8, 24):
        b += line(800 + (k * 160 - 800) * .22, y, k * 200 - 500, H, "#000", 3, op(.3))
    return b


def stove(x, y, s=1.0):
    b = rect(-150, -330, 300, 330, "#e6e0d0") + rect(-150, -340, 300, 16, "#d0c8b4", 4) + path("M-70 -60 Q-70 -170 0 -170 Q70 -170 70 -60 Z", "#241812")
    b += rect(-100, -380, 200, 50, "#e0dac8") + ell(0, -80, 40, 12, "#ff9a3a", op(.5)) + path("M-148 -330 L-148 -420 L-60 -420 L-60 -340 Z", "#7a5a3a")
    return g(b, x, y, s)


def icon_corner(x, y, s=1.0):
    b = rect(-100, 0, 200, 14, "#4a3020")
    for k, (dx, c) in enumerate(((-66, "#c8963a"), (0, "#d8a448"), (66, "#c8963a"))):
        b += rect(dx - 28, -140 + (k == 1) * -18, 56, 130, "#a8742a", 4) + rect(dx - 22, -132 + (k == 1) * -18, 44, 114, c, 3) + circ(dx, -96 + (k == 1) * -18, 16, "#5a3a22")
    b += rect(-104, 4, 208, 8, "#f1e8d0", 0, op(.7)) + glow(0, 40, 90, "#ffc873", .5) + ell(0, 36, 7, 10, "#ffe090")
    return g(b, x, y, s)


def bench(x, y, w=500, col="#6a4a2a"):
    return rect(x, y, w, 20, col, 4) + rect(x + 20, y + 20, 16, 80, col) + rect(x + w - 36, y + 20, 16, 80, col)


def hanging_lamp(x, y, s=1.0):
    return glow(x, y + 120, 520 * s, "#ffc873", .5) + g(line(0, 0, 0, 70, "#2a2018", 4) + path("M-26 70 L26 70 L40 130 L-40 130 Z", "#3a2a1c") + rect(-22, 78, 44, 44, "#ffe9a8") + path("M-34 70 L0 40 L34 70 Z", "#1c140e"), x, y, s)


def hen(x, y, s=1.0, flip=1, col="#c8a070"):
    b = ell(0, -22, 30, 22, col) + path("M-26 -30 C-50 -60 -40 -70 -20 -44 Z", "#8a5a30") + circ(24, -44, 11, col) + path("M18 -52 L22 -64 L28 -54 L34 -62 L34 -50 Z", "#c0392b") + path("M34 -44 L46 -40 L34 -38 Z", "#e0a030") + circ(27, -46, 2.2, INK)
    return g(b + line(-6, -2, -6, 8, "#d8a030", 4) + line(8, -2, 8, 8, "#d8a030", 4), x, y, s, flip)


def sheep(x, y, s=1.0, flip=1, wool="#eadfca"):
    b = "".join(line(a, -26, a, 0, "#3a2e26", 7) for a in (-30, -14, 22, 38)) + ell(0, -46, 58, 36, wool) + "".join(circ(-40 + k * 20, -66 + (k % 2) * 10, 16, wool) for k in range(5))
    b += ell(58, -52, 20, 16, "#3a2e26") + path("M66 -66 L78 -78 L74 -60 Z", "#3a2e26") + circ(64, -54, 2.5, "#e8e0d0")
    return g(b, x, y, s, flip)


def dog(x, y, s=1.0, flip=1, col="#5a4a40"):
    b = ell(0, -36, 42, 22, col) + "".join(line(a, -30, a, 0, col, 9) for a in (-28, -14, 18, 32)) + circ(44, -52, 18, col) + path("M50 -66 L64 -76 L60 -56 Z", "#3a2e26") + ell(60, -48, 12, 8, "#3a2e26") + path("M-40 -42 q-24 -14 -26 -34", "none", col, 8)
    return g(b + path("M52 -44 l8 14", "none", "#d85a5a", 3), x, y, s, flip)

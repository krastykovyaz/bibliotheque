#!/usr/bin/env python3
"""Taras Bulba: the shared drawing library (people, riders, steppe, Sech, camps, towns, battle silhouettes) on top of artlib.py.
Every picture is a function returning SVG body text of 1600x900 (svg() wraps it). Violence is never drawn: battles are dust, smoke, banners and silhouettes;
the executions are a crowd, a scaffold, smoke and a fire against the night sky, with no figure shown in pain."""
import math
import artlib
from artlib import *

RED, SASH, GREY2 = "#a8322e", "#2c4a8a", "#8a8478"
NAMEPAL = {"taras": dict(coat="#5a3a24", baggy="#27407a", sash="#b02a2a", hair="#d8d4cc", moust="#d8d4cc", style="kolpak", wide=1.25),
           "ostap": dict(coat="#2c3e6a", baggy="#a8322e", sash="#d8b04a", hair="#2a1a12", moust="#2a1a12", style="cossack", wide=1.15, tall=1.04),
           "andriy": dict(coat="#6a2a3a", baggy="#2c4a8a", sash="#d8b04a", hair="#3a2618", moust="#3a2618", style="cossack", wide=.92)}


# ---------------------------------------------------------------- people
def cossack(x, y, s=1.0, flip=1, who=None, **k):
    d = dict(coat="#4a5a7a", baggy="#a8322e", sash="#c8a04a", hair="#3a2618", moust="#3a2618", style="cossack", wide=1.0)
    if who:
        d.update(NAMEPAL[who])
    d.update(k)
    c, bg, sa, hr, mo, st = d.pop("coat"), d.pop("baggy"), d.pop("sash"), d.pop("hair"), d.pop("moust"), d.pop("style")
    return man(x, y, s, flip, coat=c, baggy=bg, sash=sa, hair=hr, moust=mo, style=st, **d)


def taras(x, y, s=1.0, flip=1, **k): return cossack(x, y, s, flip, who="taras", **k)
def ostap(x, y, s=1.0, flip=1, **k): return cossack(x, y, s, flip, who="ostap", **k)
def andriy(x, y, s=1.0, flip=1, **k): return cossack(x, y, s, flip, who="andriy", **k)


def mother(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#6a4a5a")
    return woman(x, y, s * .92, flip, hair="#cfcac0", style="scarf", wide=1.12, tilt=3, **k)


def lady(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#e8e0d4")
    return woman(x, y, s * 1.0, flip, hair="#241812", style="long", **k)


def tatarka(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#2f6a5a")
    return woman(x, y, s * .86, flip, hair="#1a1210", style="scarf", wide=.9, **k)


def yankel(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#1c1a20")
    k.setdefault("trousers", "#151318")
    return man(x, y, s, flip, hair="#1a1214", style="short", beard=("#1a1214", 78), wide=.78, tall=.96, hat=("round", "#14121a"), **k)


def pole(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#6a2a30")
    return man(x, y, s, flip, hair="#4a3a2a", style="short", moust="#4a3a2a", hat=("cap", "#8a2a30"), **k)


def hussar(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#8a93a0")
    wings = "".join(path(f"M{-34 - i*6} {-290 + i*24} C{-90 - i*10} {-380 + i*30} {-130 - i*8} {-440 + i*20} {-120 - i*4} {-520 + i*10} C{-70} {-440} {-50} {-380} {-34} {-290} Z", "#f2eee0", None, 0, op(.9)) for i in range(2))
    return g(wings, x, y, s, flip) + man(x, y, s, flip, hair="#4a3a2a", style="short", moust="#4a3a2a", hat=("feather", "#9aa0a8"), baggy="#7a1a20", sash="#c8a04a", **k)


def jews_group(x, y, s=1.0):
    return yankel(x - 60, y, s) + yankel(x + 40, y, s * .92, 1, coat="#2a2024") + yankel(x + 130, y, s * .86, -1, coat="#14121a")


def rider(x, y, s=1.0, flip=1, who=None, horse_col="#4a2c1c", **k):
    """A mounted Cossack: (x, y) = the horse's feet line; the man sits on the horse's back."""
    return horse(x, y, s, flip, horse_col) + cossack(x + flip * 6 * s, y - 118 * s, s * .82, flip, who=who, sit=True, **k)


def rider_pole(x, y, s=1.0, flip=1, horse_col="#cfcac0", wings=False):
    return horse(x, y, s, flip, horse_col) + (hussar if wings else pole)(x + flip * 6 * s, y - 118 * s, s * .82, flip, sit=True)


def silhouette_riders(x, y, s=1.0, n=5, col="#14101a", flip=1, seed=1):
    r = R(seed)
    return "".join(g(horse(0, 0, 1, 1, col) + man(6, -118, .82, 1, coat=col, trousers=col, hair=col, style="cossack", sit=True, shirt=col), x + flip * i * 150 * s + r.uniform(-20, 20), y + r.uniform(-12, 12) - (i % 2) * 20, s * r.uniform(.85, 1.0), flip) for i in range(n))


# ---------------------------------------------------------------- skies and ground
def sky(kind="day", seed=3, h=560):
    r = R(seed)
    if kind == "day":
        b = vgrad(0, 0, W, h, "#6aa6d8", "#a8d0ea", "#f2ecd0")
        b += "".join(ell(r.uniform(0, W), r.uniform(40, 260), r.uniform(100, 220), r.uniform(18, 40), "#f8f6ee", op(f"{r.uniform(.5, .9):.2f}")) for _ in range(7))
    elif kind == "dawn":
        b = vgrad(0, 0, W, h, "#2c3a6a", "#b0607a", "#f4b878") + circ(1100, h - 30, 90, "#ffe2a0", op(.9)) + glow(1100, h - 30, 520, "#ffcf80", .5)
    elif kind == "dusk":
        b = vgrad(0, 0, W, h, "#2c2c5a", "#a8506a", "#f2a860") + glow(380, h - 20, 520, "#ffb060", .5)
        b += "".join(ell(r.uniform(0, W), r.uniform(60, 300), r.uniform(120, 260), r.uniform(14, 30), "#5a3a5a", op(.6)) for _ in range(6))
    elif kind == "night":
        b = starsky(seed, 90, h, "#0a0d2a", "#26305a") + circ(260, 140, 56, "#f2e8cc") + circ(284, 128, 50, "#16204a") + glow(260, 140, 260, "#f2e8cc", .18)
    elif kind == "storm":
        b = vgrad(0, 0, W, h, "#2a2e3a", "#566070", "#8a9096")
        b += "".join(ell(r.uniform(0, W), r.uniform(20, 320), r.uniform(140, 320), r.uniform(30, 70), r.choice(["#2a303a", "#3a424c", "#1e2430"]), op(.75)) for _ in range(12))
    elif kind == "smoke":
        b = vgrad(0, 0, W, h, "#4a3a36", "#8a6a58", "#d8a878")
        b += "".join(ell(r.uniform(0, W), r.uniform(20, 360), r.uniform(140, 320), r.uniform(30, 80), r.choice(["#2a2220", "#3a2e2a", "#5a4a42"]), op(.6)) for _ in range(12))
    else:
        b = vgrad(0, 0, W, h, "#8aa8c8", "#c8d4d8", "#eee8d4")
    return b


def steppe(y0=520, season="summer", seed=4, far=True):
    """Rolling steppe from y0 to the bottom; foreground grass and flowers."""
    cols = {"summer": ("#8aa24a", "#6a8a3a", "#4a7030", "#365a28"), "gold": ("#c8b060", "#b09a48", "#8a7a38", "#6a6030"),
            "dusk": ("#5a6a48", "#44563a", "#344a30", "#26382a"), "night": ("#1c2a30", "#16222a", "#101a22", "#0a1218"), "spring": ("#9ab85a", "#7aa044", "#5a8a38", "#3e6c2c")}[season]
    b = hill(y0 + 10, cols[0], seed, 18) + hill(y0 + 70, cols[1], seed + 1, 22) + hill(y0 + 150, cols[2], seed + 2, 26)
    b += vgrad(0, y0 + 230, W, H - y0 - 230, cols[2], cols[3])
    b += tufts(seed, y0 + 60, H - 20, 90, cols[3] if season != "night" else "#2a3a40")
    if season in ("summer", "spring"):
        b += flowers(seed, 0, W, y0 + 110, H - 30, 70, ("#f4d848", "#c84a6a", "#8a60b0", "#f4f0e8", "#4a7ac8"))
    return b


def river(y, h=H, cols=("#4a7a9a", "#26485f"), seed=2, far_bank="#6a7a4a", sky_ref=None):
    b = rect(0, y - 40, W, 50, far_bank) + vgrad(0, y, W, h - y, *cols)
    r = R(seed)
    for _ in range(30):
        yy = r.uniform(y + 10, h - 6); x = r.uniform(-40, W); L = r.uniform(50, 160)
        b += path(f"M{x:.0f} {yy:.0f} q{L/4:.0f} -6 {L/2:.0f} 0 t{L/2:.0f} 0", "none", "#e8f2f8", 3, op(f"{r.uniform(.2, .6):.2f}"))
    return b


def reeds(x0, x1, y, seed=1, n=40, col="#4a5a2a"):
    r = R(seed)
    return "".join(path(f"M{x:.0f} {y:.0f} q{r.uniform(-8, 8):.0f} {-r.uniform(50, 110):.0f} {r.uniform(-14, 14):.0f} {-r.uniform(110, 170):.0f}", "none", col, 4) for x in (r.uniform(x0, x1) for _ in range(n)))


def fire(x, y, s=1.0, big=False):
    b = glow(0, -40, 260 * (1.4 if big else 1), "#ffb050", .55)
    b += path("M-46 0 L40 -16 M-40 -16 L48 0", "none", "#3a2418", 14)
    b += path("M-30 -8 C-44 -50 -14 -80 -8 -118 C14 -88 40 -60 30 -8 Z", "#f08a2a") + path("M-16 -8 C-24 -36 -4 -52 0 -78 C14 -56 24 -34 16 -8 Z", "#ffd868")
    return g(b, x, y, s)


def smoke(x, y, h=380, seed=1, col="#3a3236", o=.7, w=60):
    r = R(seed)
    return "".join(ell(x + r.uniform(-1, 1) * (20 + k * 6), y - k * h / 9, w * (.6 + k * .12), w * .5 * (.6 + k * .1), col, op(f"{o * (1 - k / 11):.2f}")) for k in range(10))


def wagon(x, y, s=1.0, flip=1, load="#c8b890", cover=True):
    b = rect(-120, -110, 240, 44, "#6a4a2a", 6) + rect(-124, -120, 248, 12, "#4a3018")
    if cover:
        b += path("M-112 -112 C-100 -190 100 -190 112 -112 Z", load) + "".join(line(a, -112, a * .9, -168, "#8a7a5a", 3) for a in (-70, -30, 10, 50, 86))
    for cx in (-70, 70):
        b += circ(cx, -42, 42, "none", 'stroke="#2a1a10" stroke-width="10"') + circ(cx, -42, 8, "#2a1a10") + "".join(line(cx, -42, cx + 38 * math.cos(a * math.pi / 4), -42 + 38 * math.sin(a * math.pi / 4), "#2a1a10", 4) for a in range(8))
    b += line(120, -80, 200, -50, "#4a3018", 8)
    return g(b, x, y, s, flip)


def kuren(x, y, s=1.0, flip=1, lit=False):
    """A long low Sech house with a turf roof."""
    b = rect(-220, -110, 440, 110, "#cbbd98") + path("M-250 -104 C-200 -190 200 -190 250 -104 Z", "#6a7a3a") + "".join(rect(a, -168, 22, 10, "#8a9a4a") for a in (-120, -20, 80))
    b += rect(-30, -84, 56, 84, "#3a2a1c") + rect(-150, -84, 40, 40, "#ffc873" if lit else "#4a3a2c") + rect(110, -84, 40, 40, "#ffc873" if lit else "#4a3a2c")
    return g(b, x, y, s, flip)


def sech_row(y, s=1.0, n=3, x0=200, dx=480, lit=False, seed=1):
    return "".join(kuren(x0 + i * dx, y + (i % 2) * 14, s * (1 - .05 * (i % 2)), 1, lit) for i in range(n))


def palisade(x0, x1, y, h=120, col="#5a3e24"):
    b = rect(x0, y - 20, x1 - x0, 20, "#3a281a")
    n = int((x1 - x0) / 26)
    for i in range(n):
        xx = x0 + i * 26
        b += path(f"M{xx} {y} L{xx} {y-h} L{xx+13} {y-h-22} L{xx+26} {y-h} L{xx+26} {y} Z", col, "#241810", 2)
    return b


def rampart(y=470, x0=0, x1=W, towers=(220, 800, 1380), lit=False, col="#9a8a70"):
    """A town wall: earth bank with a timber fence and towers (Dubno)."""
    b = path(f"M{x0} {y+120} L{x0} {y+20} Q{(x0+x1)/2} {y-30} {x1} {y+20} L{x1} {y+120} Z", "#6a5a3a") + rect(x0, y - 70, x1 - x0, 100, col) + "".join(rect(xx, y - 100, 24, 30, col) for xx in range(x0, x1, 60))
    for t in towers:
        b += rect(t - 60, y - 190, 120, 210, "#8a7a62") + path(f"M{t-76} {y-188} L{t} {y-262} L{t+76} {y-188} Z", "#6a2a24") + rect(t - 14, y - 150, 28, 44, "#2a2020" if not lit else "#ffc873")
    return b


def church(x, y, s=1.0, col="#e8e0cc", dome="#c8a04a", night=False):
    b = rect(-90, -210, 180, 210, col) + rect(-50, -300, 100, 100, col) + path("M-70 -300 C-60 -380 60 -380 70 -300 Z", dome) + rect(-3, -430, 6, 56, dome) + rect(-18, -412, 36, 5, dome)
    b += path("M-110 -210 L0 -300 L110 -210 Z", "#8a3a30") + rect(-22, -120, 44, 120, "#3a2a22") + "".join(rect(a, -180, 22, 40, "#ffc873" if night else "#5a6a8a") for a in (-70, 48))
    return g(b, x, y, s)


def cross_on_hill(x, y, s=1.0, col="#2a2018"):
    return g(rect(-5, -120, 10, 120, col) + rect(-30, -96, 60, 8, col) + rect(-18, -70, 36, 6, col), x, y, s)


def hut_inside(fy=640, seed=3, night=False):
    """Whitewashed Ukrainian cottage interior: beams, icon corner with a lamp, stove, bench."""
    b = rect(0, 0, W, fy, "#e6dcc0" if not night else "#4a4038") + rect(0, 0, W, 70, "#4a3220") + "".join(rect(x, 0, 18, 70, "#3a2616") for x in range(60, W, 300))
    b += rect(0, fy - 14, W, 14, "#8a6a44") + vgrad(0, fy, W, H - fy, "#6a4a2a", "#2a1a10")
    b += rect(1180, 190, 340, 450, "#efe8d6", 6) + path("M1180 190 L1520 190 L1480 150 L1220 150 Z", "#c8bda0") + rect(1260, 420, 180, 160, "#2a1a14", 12) + ell(1350, 500, 60, 50, "#6a2a18")
    b += rect(1180, 190, 340, 450, "none", 0, 'stroke="#b8a888" stroke-width="3"')
    b += rect(200, 140, 190, 130, "#6a4a2a", 4) + rect(212, 152, 166, 106, "#a8825a") + circ(295, 205, 28, "#d8b04a") + path("M270 250 L295 232 L320 250 Z", "#8a2a2a") + path("M120 150 L420 150", "none", "#f4f0e0", 14)
    b += "".join(path(f"M{x} 150 q8 40 0 90", "none", "#f4f0e0", 10) for x in (150, 440)) + glow(295, 300, 140, "#ffcf78", .5) + path("M295 290 L295 330", "none", "#ffe8a0", 3) + ell(295, 290, 8, 11, "#ffd868")
    b += rect(60, 560, 520, 28, "#6a4a2a", 5) + rect(80, 588, 24, 52, "#4a3018") + rect(530, 588, 24, 52, "#4a3018")
    return b


def candle_light(x, y, r=300, o=.5):
    return glow(x, y, r, "#ffc060", o)


def torch(x, y, s=1.0):
    return glow(x, y - 80 * s, 220 * s, "#ff9a3a", .55) + g(rect(-4, -70, 8, 70, "#4a3018") + path("M0 -70 C-18 -100 -6 -116 0 -140 C12 -112 22 -96 0 -70 Z", "#f08a2a") + path("M0 -76 C-8 -92 0 -102 0 -118 C8 -100 12 -90 0 -76 Z", "#ffd868"), x, y, s)


def tunnel(seed=2):
    """A narrow arched earth corridor leading to a point of light (Andriy's way into Dubno)."""
    r = R(seed)
    b = rect(0, 0, W, H, "#120c0a") + path("M0 0 L0 900 L560 640 L560 260 Z", "#2a1c14") + path("M1600 0 L1600 900 L1040 640 L1040 260 Z", "#2a1c14") + path("M0 0 L1600 0 L1040 260 L560 260 Z", "#1c120e") + path("M0 900 L1600 900 L1040 640 L560 640 Z", "#34241a")
    b += path("M560 640 L560 300 Q800 190 1040 300 L1040 640 Z", "#fff0c0", None, 0, op(.9)) + glow(800, 470, 380, "#ffe8a0", .55)
    for x in range(0, 560, 70):
        b += path(f"M{x} {r.uniform(100, 700):.0f} q20 {r.uniform(-30, 30):.0f} {r.uniform(20, 60):.0f} {r.uniform(-20, 40):.0f}", "none", "#3a281c", 6)
    return b


# ---------------------------------------------------------------- compositions used by several pictures
def banner(x, y, s=1.0, col="#b02a2a", flip=1):
    return g(rect(-4, -240, 8, 240, "#4a3018") + path("M4 -236 L110 -214 L100 -176 L4 -164 Z", col) + circ(60, -196, 12, "#e6c060"), x, y, s, flip)


def sabres(x, y, s=1.0, rot=0):
    b = ""
    for a in (-34, 34):
        b += f'<g transform="rotate({a})">' + path("M0 0 L0 -190 Q18 -230 6 -250", "none", "#d8dce2", 9) + rect(-14, -16, 28, 10, "#b8923a") + rect(-4, -4, 8, 40, "#5a3a22") + "</g>"
    return g(b, x, y, s)


def dust_cloud(x, y, w=500, seed=1, col="#b89a6a", o=.7, n=14):
    r = R(seed)
    return "".join(ell(x + r.uniform(-w / 2, w / 2), y + r.uniform(-60, 40), r.uniform(60, 130), r.uniform(30, 70), col, op(f"{r.uniform(.25, o):.2f}")) for _ in range(n))


def battle_far(seed=1, sky_kind="smoke", y0=520, banners=3, riders=6, flip=1):
    """Battle seen from afar: a line of silhouetted riders and foot-soldiers in dust and smoke, banners above, no wounds."""
    b = sky(sky_kind, seed) + steppe(y0, "gold" if sky_kind in ("smoke", "dusk") else "summer", seed)
    r = R(seed)
    b += dust_cloud(800, y0 + 160, 1500, seed, "#b89a6a", .6, 22)
    for i in range(riders):
        b += silhouette_riders(r.uniform(100, 1300), y0 + 220 + r.uniform(-30, 120), r.uniform(.55, .85), r.randint(2, 4), "#1c1620", flip if i % 2 else -flip, seed + i)
    for i in range(banners):
        b += banner(r.uniform(200, 1400), y0 + 170 + r.uniform(0, 60), r.uniform(.8, 1.1), "#b02a2a" if i % 2 else "#2c4a8a")
    b += smoke(r.uniform(300, 600), y0 + 80, 420, seed, "#3a3036", .6, 70) + smoke(r.uniform(1000, 1300), y0 + 100, 380, seed + 1, "#4a3e40", .55, 60)
    return b


def moon_night(seed=1):
    return sky("night", seed)


def flowers(seed, x0, x1, y0, y1, n=60, cols=("#c8404c", "#e8a0c0", "#f4d870", "#a050a0", "#f0f0e8")):
    r = R(seed)
    return "".join(circ(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(5, 10), r.choice(cols)) for _ in range(n))


def starsky(seed, n=70, h=520, top="#0d1030", bot="#2a2c58"):
    r = R(seed)
    return vgrad(0, 0, W, h, top, bot) + "".join(circ(r.uniform(0, W), r.uniform(0, h - 60), r.uniform(1.2, 3), "#f4efe0", op(f"{r.uniform(.4, 1):.2f}")) for _ in range(n))


def sea(y, h=H, cols=("#2f78a8", "#1a4a78"), seed=3, foam=.5, calm=True):
    return river(y, h, cols, seed)


def registry(PICS, INFO):
    """pic = registry(PICS, INFO) in an art_*.py module: @pic(name, alt, focus, fx) registers a picture function.
    focus: three [x, y] points (0-1) the camera visits; fx: 'rain', 'snow', 'flicker' or None."""
    def pic(name, alt, focus=None, fx=None):
        def deco(fn):
            PICS[name] = fn
            INFO[name] = (alt, focus or [[0.5, 0.6], [0.3, 0.65], [0.72, 0.6]], fx)
            return fn
        return deco
    return pic

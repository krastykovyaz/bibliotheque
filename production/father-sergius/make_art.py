#!/usr/bin/env python3
"""The illustrations of Father Sergius: art/*.svg (1600x900) and the two covers (3000x3000). Flat colour figures, drawn with artlib.py (copied from the other books of the shelf);
the same people look the same everywhere: Kasatsky tall and broad, brown hair and moustache (cuirassier white, later the black cassock and the klobuk, a grey beard in the end);
Mary slight, in white; Emperor Nicholas tall with a hooked nose; Makovkina in a white dog-skin fur; the merchant stout and bearded; Pashenka small and grey.
The finger is never shown cut off, and the two fall scenes are shown from outside only (a lit window, a door, the dawn). Run in this folder: it writes art/*.svg (render.py makes the PNGs)."""
import math, os
import artlib
from artlib import *

BLACK, GREYB = "#1d1a22", "#6f6c70"

# ---------------------------------------------------------------- the people
def klobuk(hx=6, hy=-302, veil=True):
    b = path(f"M{hx-26} {hy-12} L{hx-22} {hy-52} L{hx+30} {hy-52} L{hx+32} {hy-12} Z", BLACK) + rect(hx - 30, hy - 18, 64, 10, "#2c2832", 3)
    if veil:
        b += path(f"M{hx-26} {hy-12} C{hx-52} {hy+10} {hx-56} {hy+60} {hx-48} {hy+88} L{hx-12} {hy+50} L{hx-6} {hy-4} Z", BLACK)
    return b


def kasatsky(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#33405c")
    return man(x, y, s, flip, hair="#6a4630", style="short", moust="#6a4630", tall=1.1, wide=1.05, **k)


def cadet(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3a4a3e")
    return man(x, y, s * .86, flip, hair="#6a4630", style="short", **k)


def cuirassier(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#ece7da")
    k.setdefault("trousers", "#ece7da")
    return kasatsky(x, y, s, flip, **k)


def monk(x, y, s=1.0, flip=1, age=1, hat=True, **k):
    """age 0 young (brown beard), 1 middle (dark beard, some grey), 2 old (white beard); the klobuk is a black cylinder with a veil."""
    hair, beard = [("#5a3e2a", "#5a3e2a"), ("#5c5650", "#6a6660"), ("#d8d6d0", "#e6e4de")][age]
    k.setdefault("coat", BLACK)
    k.setdefault("trousers", BLACK)
    m = man(0, 0, 1, 1, hair=hair, style="short", beard=(beard, 66 if age else 40), tall=1.08, wide=1.0, shirt="#2c2832", **k)
    if hat:
        tl = 1.08
        hy = (-100 if k.get("sit") else -140 * tl) - 122 * tl - 40
        kl = klobuk(6, hy)
        t = k.get("tilt", 0)
        m = m + (f'<g transform="rotate({t} 6 {hy+20})">{kl}</g>' if t else kl)
    return g(m, x, y, s, flip)


def emperor(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#5d5f6a")
    return man(x, y, s, flip, hair="#7a5a3a", style="short", moust="#7a5a3a", tall=1.15, wide=1.15, chain=False, **k)


def mary(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#f1ede2")
    return woman(x, y, s * .98, flip, hair="#7a5030", style="bun", **k)


def countess(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#3a2a4a")
    return woman(x, y, s, flip, hair="#b7b0a8", style="bun", wide=1.3, **k)


def furcap(x, y, s=1.0, flip=1):
    return g(ell(5, -312, 34, 19, "#f4f1ea") + ell(0, -322, 24, 13, "#fffdf6"), x, y, s, flip)


def makovkina(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#f1eee6")
    return g(woman(0, 0, 1, 1, hair="#241616", style="bun", wide=1.25, **k) + furcap(5, 0), x, y, s, flip)


def lawyer(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3a3a40")
    return man(x, y, s, flip, hair="#3a2a20", style="short", moust="#3a2a20", **k)


def kneeling(inner_fn, x, y, s=1.0, flip=1, **k):
    """A figure on its knees: the lower legs are cut away and short shins are drawn behind."""
    i = artlib._id()
    body = inner_fn(0, 0, 1, 1, **k)
    cut = f'<defs><clipPath id="{i}"><rect x="-300" y="-700" width="600" height="650"/></clipPath></defs><g clip-path="url(#{i})">{body}</g>'
    shins = ell(-46, -16, 70, 18, "#2a2a30") + ell(-110, -10, 20, 12, INK)
    return g(shins + cut, x, y + 52, s, flip)


def merchant(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2a3a4c")
    return man(x, y, s, flip, hair="#3a2a1c", style="short", beard=("#3a2a1c", 54), wide=1.45, tall=.97, **k)


def marya(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#8a6a8a")
    return woman(x, y, s * .8, flip, hair="#e0d2a0", style="long", wide=1.3, **k)


def pashenka(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#6c6270")
    return woman(x, y, s * .86, flip, hair="#b8b4ac", style="bun", wide=.9, tilt=3, **k)


def lukerya(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#a05a4a")
    return woman(x, y, s * .92, flip, hair="#4a2c1c", style="scarf", wide=1.1, **k)


def old_woman(x, y, s=1.0, flip=1, dress="#4e4a5a", **k):
    return woman(x, y, s * .84, flip, dress=dress, hair="#a8a8a4", style="scarf", wide=.95, tilt=6, **k)


def pilgrim(x, y, s=1.0, flip=1, coat="#6a5a46", **k):
    return man(x, y, s, flip, coat=coat, trousers="#4a3e30", hair="#8a8a86", style="short", beard=("#8a8a86", 44), shirt="#c8c0a8", **k)


def soldier(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, coat="#6a6a58", trousers="#4a4a3a", hair="#6a6050", style="short", moust="#6a6050", **k)


def lady(x, y, s=1.0, flip=1, dress="#7a4a6a", **k):
    return woman(x, y, s, flip, dress=dress, hair="#3a2a20", style="bun", **k)


def hat_bonnet(x, y, s=1.0, col="#c8b0a0"):
    return g(ell(0, -296, 34, 16, col) + path("M-20 -300 C-10 -330 20 -330 30 -300 Z", col), x, y, s)


def shadow_ground(x, y, rx, o=.3):
    return ell(x, y, rx, rx * .08, "#000", op(o))

# ---------------------------------------------------------------- props and backgrounds
def sofa(x, y, w=380, col="#5a2e34", flip=1):
    return g(rect(-w / 2, -150, w, 120, col, 22) + rect(-w / 2 - 22, -118, 52, 118, col, 18) + rect(w / 2 - 30, -118, 52, 118, col, 18) + rect(-w / 2 + 20, -60, w - 40, 56, "#6e3a40", 14), x, y, 1, flip)


def chair(x, y, s=1.0, col="#4a2e1c", flip=1):
    return g(rect(-40, -90, 80, 14, col, 5) + rect(-38, -76, 10, 76, col) + rect(28, -76, 10, 76, col) + rect(-42, -200, 12, 118, col, 5), x, y, s, flip)


def starsky(seed, n=70, h=520, top="#0d1030", bot="#2a2c58"):
    r = R(seed)
    return vgrad(0, 0, W, h, top, bot) + "".join(circ(r.uniform(0, W), r.uniform(0, h - 60), r.uniform(1.2, 3), "#f4efe0", op(f"{r.uniform(.4, 1):.2f}")) for _ in range(n))


def snow_ground(y, seed=3):
    r = R(seed)
    b = vgrad(0, y, W, H - y, "#e8edf4", "#b8c4d8")
    for _ in range(26):
        x, yy = r.uniform(0, W), r.uniform(y + 10, H - 10)
        b += ell(x, yy, r.uniform(40, 120), r.uniform(5, 12), "#ffffff", op(.6))
    return b


def fir(x, base, h, snow=True, col="#1f3a2c"):
    b = rect(x - 8, base - 24, 16, 24, "#2a1a14")
    for i in range(5):
        w = h * (.34 - i * .05)
        yy = base - 20 - i * h * .18
        b += path(f"M{x-w:.0f} {yy:.0f} L{x:.0f} {yy-h*.3:.0f} L{x+w:.0f} {yy:.0f} Z", col)
        if snow:
            b += path(f"M{x-w*.7:.0f} {yy-h*.09:.0f} L{x:.0f} {yy-h*.3:.0f} L{x+w*.7:.0f} {yy-h*.09:.0f} Q{x:.0f} {yy-h*.15:.0f} {x-w*.7:.0f} {yy-h*.09:.0f} Z", "#f4f7fb", op(.9))
    return b


def birch(x, base, h, leaf=True, seed=1, col=("#6a9a4a", "#7aaa52", "#5a8a40")):
    r = R(seed)
    b = path(f"M{x-8} {base} L{x-5} {base-h} L{x+5} {base-h} L{x+8} {base} Z", "#e8e4d8") + "".join(rect(x - 7, base - r.uniform(20, h), r.uniform(6, 14), 4, "#2a2420") for _ in range(8))
    if leaf:
        for _ in range(14):
            b += ell(x + r.uniform(-.32, .32) * h, base - h + r.uniform(-.14, .1) * h, r.uniform(.08, .16) * h, r.uniform(.05, .09) * h, r.choice(col))
    return b


def elm(x, base, h, seed=2, leaf=("#4a7a3a", "#3a6a30", "#5a8a42")):
    return tree(x, base, h, "#3a2a1e", leaf, seed)


def blossom(seed, x0, x1, y0, y1, n=70):
    r = R(seed)
    return "".join(circ(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(5, 11), r.choice(["#f8f6f0", "#f0ece8", "#e8e4de"]), op(.92)) for _ in range(n))


def cross_dome(x, y, s=1.0, col="#d8b04a"):
    b = path("M-40 0 C-60 -60 -30 -110 0 -140 C30 -110 60 -60 40 0 Z", col) + rect(-3, -176, 6, 40, col) + rect(-16, -164, 32, 5, col) + rect(-44, 0, 88, 78, "#f0ebe0") + rect(-10, 24, 20, 54, "#4a3a30")
    return g(b, x, y, s)


def monastery(x, y, s=1.0, snow=False):
    wallc = "#efe9dc"
    b = rect(-260, -60, 520, 80, wallc) + "".join(rect(a, -40, 22, 36, "#4a4450") for a in range(-230, 230, 70)) + path("M-270 -60 L-240 -90 L240 -90 L270 -60 Z", "#8a3a34")
    b += cross_dome(-150, -90, .9) + cross_dome(120, -90, 1.0, "#3a6a8a") + rect(-12, -160, 24, 70, wallc)
    if snow:
        b += path("M-270 -60 L-240 -90 L240 -90 L270 -60 Z", "#f4f7fb", op(.85))
    return g(b, x, y, s)


def icon_christ(x, y, s=1.0):
    b = rect(-34, -50, 68, 100, "#5a3a20", 4) + rect(-28, -44, 56, 88, "#c89a46", 3) + ell(0, -12, 17, 21, "#e0b88a") + path("M-26 40 C-24 12 24 12 26 40 Z", "#9a2a2a") + circ(0, -14, 24, "none", 'stroke="#f0cc60" stroke-width="3"')
    b += path("M-14 -30 q14 -10 28 0", "none", "#6a2020", 3)
    return g(b, x, y, s)


def lampada(x, y, s=1.0):
    return glow(x, y + 26 * s, 170 * s, "#ffb860", .55) + g(line(0, -80, 0, 0, "#8a6a30", 3) + path("M-12 0 L12 0 L8 22 L-8 22 Z", "#c8a040") + path("M0 -2 C6 -14 3 -20 0 -24 C-3 -18 -5 -10 0 -2 Z", "#ffd04a"), x, y, s)


def log_wall(col="#5a3e2a", fy=700):
    b = rect(0, 0, W, fy, col)
    for y in range(0, fy, 62):
        b += rect(0, y, W, 4, "#2a1a10", 0, op(.6)) + rect(0, y + 54, W, 8, "#000", 0, op(.14))
    r = R(8)
    for _ in range(26):
        b += ell(r.uniform(0, W), r.uniform(0, fy), r.uniform(30, 90), 4, "#2a1a10", op(.35))
    return b + vgrad(0, fy, W, H - fy, "#3a2a1c", "#150e0a")


def cave_wall(fy=720, seed=4):
    r = R(seed)
    b = vgrad(0, 0, W, fy, "#4a3b30", "#2a2018")
    for _ in range(40):
        b += ell(r.uniform(0, W), r.uniform(0, fy), r.uniform(60, 190), r.uniform(20, 60), r.choice(["#3a2c22", "#554434", "#2c2218"]), op(.5))
    return b + vgrad(0, fy, W, H - fy, "#3a2c22", "#120c08")


def cell_interior(lamp_on=True, seed=4, window=False):
    """The cell dug into the hill: earthen wall, a narrow plank bed, a lectern, the icon of Christ in the crown of thorns, the lamp."""
    b = cave_wall(700, seed)
    b += rect(1180, 560, 330, 26, "#6a4a30", 4) + rect(1180, 586, 20, 112, "#4a3220") + rect(1490, 586, 20, 112, "#4a3220") + rect(1190, 536, 300, 26, "#8a7a62", 8)
    b += rect(120, 470, 12, 230, "#5a3e28") + path("M70 470 L190 470 L170 430 L90 430 Z", "#6a4a30") + rect(96, 424, 70, 8, "#4a3220")
    b += rect(430, 150, 360, 22, "#5a3e28") + "".join(rect(450 + i * 48, 108, 38, 42, c) for i, c in enumerate(["#7a2a2a", "#3a4a6a", "#5a4a2a", "#2a4a3a", "#6a3a5a", "#8a6a2a", "#3a3a4a"]))
    b += rect(1020, 150, 6, 140, "#c8a040") + icon_christ(1023, 330, 1.6)
    b += rect(880, 260, 14, 10, "#2a1a10")
    if window:
        b += rect(1100, 220, 130, 150, "#17121a") + rect(1096, 216, 138, 8, "#2a1a10")
    if lamp_on:
        b += lampada(1023, 450, 1.3) + glow(1023, 480, 700, "#ffb860", .3)
    return b


def church_interior(seed=5, candles=True):
    r = R(seed)
    b = vgrad(0, 0, W, 880, "#2a1e1c", "#4a342a") + vgrad(0, 640, W, 260, "#4a3a2a", "#150e0a")
    b += rect(300, 90, 1000, 540, "#8a5a26") + rect(318, 108, 964, 504, "#b98a38")
    for row, hh in enumerate((130, 150, 130)):
        for i in range(8):
            xx, yy = 340 + i * 118, 126 + row * 160
            b += rect(xx, yy, 96, hh, "#3a2418") + ell(xx + 48, yy + 30, 18, 22, "#e0b88a") + path(f"M{xx+10} {yy+hh-4} C{xx+16} {yy+50} {xx+80} {yy+50} {xx+86} {yy+hh-4} Z", r.choice(["#8a2a2a", "#2a4a7a", "#3a6a4a", "#7a5a2a"]))
    b += rect(740, 300, 120, 330, "#6a3a18") + rect(752, 312, 96, 306, "#d8b050") + circ(800, 250, 70, "#d8b050", 'stroke="#6a3a18" stroke-width="8"')
    if candles:
        for i in range(10):
            b += candle(260 + i * 110, 700 + (i % 2) * 20, .7)
    return b + glow(800, 400, 700, "#ffc873", .28)


def spring_hill(seed=3):
    b = vgrad(0, 0, W, 500, "#9ac0e0", "#f6e8c0", "#f8d890") + hill(470, "#7a9a58", seed, 22) + hill(560, "#5c8a44", seed + 1, 18) + vgrad(0, 640, W, 260, "#4c7a3a", "#2e5a2a") + tufts(seed, 650, 880, 36, "#6a9a4a")
    return b


def bench(x, y, s=1.0, col="#5a3e28"):
    return g(rect(-90, -62, 180, 14, col, 4) + rect(-76, -48, 12, 48, col) + rect(64, -48, 12, 48, col), x, y, s)


def cave_door(x, y, s=1.0):
    return g(path("M-120 0 C-130 -150 -90 -260 0 -270 C90 -260 130 -150 120 0 Z", "#2a2018") + path("M-84 0 C-90 -120 -60 -200 0 -208 C60 -200 90 -120 84 0 Z", "#0c0806") + rect(-70, -190, 140, 190, "#5a3e28", 6, op(.0)), x, y, s)


# ---------------------------------------------------------------- the pictures: Part I-IV
def petersburg_news():
    b = vgrad(0, 0, W, 560, "#2a2e58", "#8a6a8a", "#f0b880")
    b += rect(0, 380, W, 220, "#4a3e58")
    b += rect(80, 250, 1440, 190, "#d8cfb8") + path("M60 250 L800 190 L1540 250 Z", "#a89a84")
    b += "".join(rect(120 + i * 70, 290 + (j * 62), 38, 46, "#ffd27a" if (i + j) % 3 else "#3a3448") for i in range(20) for j in range(2))
    b += "".join(rect(120 + i * 220, 250, 20, 190, "#efe8d6") for i in range(7))
    b += rect(0, 600, W, 300, "#dfe6ee") + vgrad(0, 600, W, 300, "#e6ecf4", "#aab8cc")
    b += "".join(line(0, 640 + i * 50, W, 640 + i * 50 + (i % 2) * 6, "#9aa8bc", 2, op(.5)) for i in range(5))
    b += tree(110, 620, 260, "#2a2018", ("#c8d0d8", "#dde3ea"), 4) if False else ""
    b += g(rect(-170, -70, 340, 36, "#5a2a2a", 10) + path("M-170 -70 C-200 -120 -190 -130 -150 -140 L-90 -70 Z", "#5a2a2a") + rect(-100, -150, 190, 80, "#6a3a2a", 12)
           + path("M-190 -8 L190 -8 C230 -8 240 -40 220 -60", "none", "#1c1822", 9) + line(-110, -34, -110, -8, "#1c1822", 6) + line(110, -34, 110, -8, "#1c1822", 6) + line(-200, -50, -260, -20, "#2a2018", 6), 1020, 790, 1.2)
    b += cuirassier(1010, 770, 1.35, 1, arm=[(18, 60), (36, 88)])
    b += g(path("M-22 -310 L-22 -352 L16 -362 L34 -332 L32 -310 Z", "#c8c8d0") + path("M-2 -362 q14 -28 40 -12", "none", "#f0f0f0", 7), 1008, 770, 1.35)
    b += "".join(g(man(0, 0, 1, 1, coat="#2a2a34", hair="#4a3a2a", style="short"), x, 700, s) for x, s in ((260, .8), (410, .7)))
    b += "".join(g(woman(0, 0, 1, 1, dress=c, hair="#3a2a20", style="bun"), x, 710, .78) for x, c in ((340, "#6a3a5a"), (520, "#3a4a6a")))
    b += snowfall(3, 90)
    return b


def snowfall(seed, n, o=.7):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, H), r.uniform(1.5, 4), "#fff", op(f"{r.uniform(.3, o):.2f}")) for _ in range(n))


def cadet_fury():
    b = wall("#b8ae92", "#a89e82", "#6a5238", 600)
    b += rect(0, 120, W, 8, "#7a6a50") + frame(200, 160, 160, 120, "#6a7a60") + frame(1220, 160, 160, 120, "#6a7a60")
    b += rect(100, 560, 1400, 28, "#6a4a30") + rect(140, 588, 20, 150, "#4a3220") + rect(1420, 588, 20, 150, "#4a3220") + rect(100, 540, 1400, 22, "#efe9dc")
    for i, x in enumerate((180, 330, 480, 1000, 1150, 1330)):
        b += g(cadet(0, 0, 1, 1 if i < 3 else -1), x, 600, 1.15, 1) + plate(x + 40 * (1 if i < 3 else -1), 548, "#b8602c", .5)
    b += g(cadet(0, 0, 1, 1, arm=[(30, 20), (80, -80)]), 700, 760, 1.5)
    r = R(7)
    for i in range(7):
        b += ell(900 + i * 56 + r.uniform(-10, 10), 470 - i * 6 + r.uniform(-24, 24), 18, 10, "#9a5a2a", f'transform="rotate({r.uniform(-30, 30):.0f} 900 470)"')
    b += ell(780, 430, 80, 20, "#e8ecf2") + ell(800, 420, 56, 12, "#f6f8fc")
    b += g(man(0, 0, 1, -1, coat="#4a4a50", hair="#8a8a86", style="bald", wide=1.5, arm=[(20, 20), (-10, -70)], arm2=[(10, 20), (-20, -50)], apron=True), 1180, 800, 1.5)
    return b


def emperor_cadets():
    b = wall("#c8bfa6", "#b8af96", "#7a6240", 640) + rug(800, 800, 760, "#5a2a2c")
    b += "".join(frame(150 + i * 480, 120, 200, 150, "#6a7a60") for i in range(3))
    for i in range(9):
        b += g(cadet(0, 0, 1, 1), 160 + i * 66, 560 + (i % 2) * 14, .9)
    b += emperor(1080, 830, 1.9, -1, arm=[(-4, 66), (40, 20)], arm2=[(-30, 80), (-70, 128)])
    b += g(path("M0 0 L8 -34", "none", SKIN, 9), 1052, 380, 1.0)
    b += cadet(520, 850, 1.9, 1, arm=[(10, 60), (14, 108)], arm2=[(-6, 60), (-6, 108)])
    return b


def court_ball():
    b = vgrad(0, 0, W, 700, "#4a2a30", "#8a5a38") + "".join(rect(60 + i * 250, 60, 70, 640, "#d8cca8") + rect(54 + i * 250, 620, 82, 30, "#b0a07a") for i in range(7))
    b += vgrad(0, 640, W, 260, "#d8c8a0", "#8a7448") + "".join(line(0, 700 + i * 36, W, 700 + i * 36, "#b8a470", 2, op(.5)) for i in range(6))
    for x in (400, 800, 1200):
        b += line(x, 0, x, 120, "#a89050", 4) + glow(x, 190, 300, "#ffd890", .6) + path(f"M{x-70} 170 L{x+70} 170 L{x+36} 120 L{x-36} 120 Z", "#d8b050") + "".join(circ(x - 56 + i * 28, 176, 6, "#fff2c0") for i in range(5))
    for x, d, c in ((300, 1, "#6a4a7a"), (700, 1, "#3a6a7a"), (1300, -1, "#7a3a4a")):
        b += woman(x - 40 * d, 840, 1.25, d, dress=c, hair="#3a2a20", style="bun", arm=[(20, 50), (50, 70)]) + man(x + 40 * d, 840, 1.25, -d, coat="#2a2a3a", hair="#5a4030", arm=[(-18, 50), (-50, 70)])
    b += cuirassier(980, 850, 1.45, 1, arm=[(20, 50), (60, 70)]) + woman(1130, 850, 1.3, -1, dress="#f4f0e6", hair="#7a5030", arm=[(-20, 50), (-60, 70)])
    return b + g(rect(0, 0, W, 900, "#000"), 0, 0, 1) * 0


def korotkova_courtship():
    b = room("#b8a078", "#a89068", lit=True, night=False, win=True, seed=3, rugcol="#6a3a3c", curtain="#7a3a44")
    b += table(780, 590, 520, 150, "#f2ede0") + samovar(900, 596, .8) + cup(660, 592, .9) + cup(740, 596, .9) + plate(800, 590, "#d8a050", .8)
    b += countess(1270, 860, 1.45, -1, arm=[(-20, 60), (-50, 80)]) + mary(480, 860, 1.5, 1, arm=[(20, 50), (60, 70)]) + kasatsky(1000, 860, 1.5, -1, arm=[(-20, 50), (-50, 70)])
    return b


def linden_bench(confess=False):
    b = vgrad(0, 0, W, 500, "#a8d0ec", "#f4ecc8") + hill(430, "#6a9a4a", 5, 20) + vgrad(0, 520, W, 380, "#6a9a4a", "#3e6a32") + tufts(2, 600, 880, 40, "#7aaa56")
    b += path("M300 900 C600 700 1000 600 1300 520 L1500 520 C1100 640 800 760 640 900 Z", "#d8c8a0")
    for x, h, sd in ((120, 700, 1), (1450, 760, 2), (520, 560, 3), (1250, 520, 4)):
        b += tree(x, 640 if h < 700 else 860, h, "#3a2a1e", ("#4a7a3a", "#5a8a42", "#3a6a30"), sd)
    b += glow(800, 300, 600, "#fff4c0", .35)
    b += bench(820, 770, 2.4)
    if not confess:
        b += mary(780, 770, 1.55, 1, arm=[(10, 70), (30, 92)]) + kasatsky(1060, 850, 1.7, -1, arm=[(-4, 70), (-26, 108)], arm2=[(10, 70), (-14, 108)])
        b += line(1010, 640, 1100, 770, "#c8c8d0", 7)
    else:
        b += mary(780, 770, 1.55, 1, arm=[(34, 20), (36, -30)], arm2=[(30, 24), (30, -26)]) + kasatsky(1200, 860, 1.7, -1, arm=[(-30, 60), (-80, -10)], arm2=[(-10, 70), (-20, 110)], coat="#33405c")
    return b


def to_monastery():
    b = vgrad(0, 0, W, 520, "#8a98b0", "#e0b890", "#f4d8a0") + hill(450, "#8a7a4a", 7, 20) + hill(520, "#6a6a3a", 8, 16)
    b += monastery(1080, 470, 1.3) + vgrad(0, 540, W, 360, "#7a6a3a", "#4a3e24")
    b += path("M-100 900 C300 760 700 640 1000 540 L1100 540 C800 680 500 800 300 900 Z", "#b8a070")
    b += "".join(birch(x, y, h, True, i, ("#d8b04a", "#e8c85a", "#c8903a")) for i, (x, y, h) in enumerate(((140, 800, 560), (420, 700, 420), (1380, 700, 480), (1510, 860, 620))))
    b += kasatsky(560, 840, 1.55, 1, coat="#2c2830", trousers="#2c2830", arm=[(8, 70), (30, 100)]) + rect(580, 520, 50, 56, "#7a5a38", 4)
    b += g(rect(0, 0, 1, 1, "none"), 0, 0)
    return b


def monastery_elder():
    b = log_wall("#6a4a30", 690)
    b += rect(110, 130, 300, 8, "#2a1a10") + icon_christ(260, 260, 2.0) + lampada(260, 420, 1.2) + glow(260, 440, 520, "#ffb860", .3)
    b += rug(900, 830, 520, "#5a2a2c") + rect(980, 600, 340, 24, "#6a4a30") + chair(1180, 760, 2.2)
    b += monk(1170, 780, 1.55, -1, age=2, hat=False, sit=True, arm=[(-10, 70), (-40, 70)]) + g(path("M-34 -318 C-40 -300 -30 -292 -4 -296 L18 -322 Z", BLACK), 1170, 780, 1.55, -1)
    b += kasatsky(700, 860, 1.7, 1, coat="#2c2830", trousers="#2c2830", arm=[(20, 20), (60, -20)], arm2=[(16, 30), (50, -10)])
    return b


def memory_of_mary():
    b = cell_interior(True, 5)
    b += rect(760, 520, 360, 20, "#6a4a30") + rect(780, 540, 16, 160, "#4a3220") + rect(1090, 540, 16, 160, "#4a3220") + candle(940, 520, .9)
    b += monk(740, 800, 1.6, 1, age=0, hat=False, sit=True, arm=[(30, 70), (70, 30)], arm2=[(20, 80), (60, 40)], seat="#4a3220")
    v = woman(0, 0, 1, 1, dress="#f4f0e6", hair="#7a5030", style="bun") + man(120, 0, 1, -1, coat="#5d5f6a", hair="#7a5a3a", moust="#7a5a3a", tall=1.15)
    b += f'<g opacity=".28">{g(v, 1260, 640, 1.2)}</g>' + glow(1260, 380, 260, "#ffe8d0", .25)
    return b


def room(col="#8a8460", stripe="#7c7656", lit=False, night=False, win=True, seed=1, rugcol="#5a2a3c", curtain="#6a3040"):
    b = wall(col, stripe, "#3a251c", 640)
    if win:
        b += window(1090, 100, 300, 360, ("#0e1230", "#2a2c58") if night else ("#aebcc8", "#dce0dc"), rain=False, seed=seed, curtain=curtain, garden=not night)
    b += frame(160, 150, 210, 160, "#5a4a60") + frame(430, 170, 150, 120, "#4a5a50") + rug(760, 830, 700, rugcol)
    if lit:
        b += glow(800, 420, 620, "#ffc873", .35)
    return b


def abbot(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#b98a38")
    return man(x, y, s, flip, hair="#8a8a86", style="bald", wide=1.7, tall=.95, shirt="#d8c890", **k)


def general(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2a3a5a")
    return man(x, y, s, flip, hair="#c4c0b8", style="short", moust="#c4c0b8", wide=1.35, chain=True, **k)


def sleigh(x, y, s=1.0, flip=1, riders=2, horse_col="#5a3a26", furs="#f2efe8"):
    b = path("M-150 -30 C-190 -40 -200 -80 -180 -100 L-150 -90 L-150 -30 Z M-150 -30 L170 -30 L170 -90 L-140 -90 Z", "#3a2418") + path("M-190 4 L180 4 C210 4 220 -20 206 -40", "none", "#2a1a10", 8)
    b += line(-120, -30, -120, 4, "#2a1a10", 6) + line(90, -30, 90, 4, "#2a1a10", 6) + path("M-160 -92 C-170 -170 -140 -180 -90 -160 L-90 -92 Z", "#6a2a2a")
    for i in range(riders):
        cx = -60 + i * 90
        b += ell(cx, -136, 40, 52, furs) + circ(cx + 6, -204, 24, "#e4b89a") + path(f"M{cx-24} -206 C{cx-22} -236 {cx+30} -236 {cx+32} -206 Z", "#d8d2c6")
    b += horse(330, 0, .95, 1, horse_col) + path("M200 -60 L290 -170", "none", "#2a1a10", 5) + path("M200 -80 L380 -170", "none", "#c8a040", 4)
    b += path("M300 -300 q20 -26 50 -8", "none", "#c8a040", 6) + g(ell(0, 0, 15, 12, "#c8a040") + ell(0, 14, 5, 5, "#8a6a28"), 320, -250, 1)
    return g(b, x, y, s, flip)


def tonsure():
    b = church_interior(6)
    b += rect(560, 640, 480, 30, "#8a2a2a", 8) + glow(800, 700, 400, "#ffc873", .25)
    b += abbot(900, 860, 1.5, -1, arm=[(-20, 50), (-50, 20)], arm2=[(-4, 60), (-20, 100)]) + g(path("M0 0 L50 -16", "none", "#d8d8e0", 6), 700, 520, 1.0)
    b += monk(690, 860, 1.5, 1, age=0, hat=False, arm=[(-4, 60), (-6, 96)], arm2=[(4, 60), (6, 96)], tilt=18)
    b += "".join(monk(250 + i * 150, 840, 1.25, 1, age=i % 2, hat=True) for i in range(2)) + "".join(monk(1280 + i * 140, 840, 1.25, -1, age=(i + 1) % 2, hat=True) for i in range(2))
    return b


def vigil_ladies():
    b = church_interior(7)
    for i, (x, c) in enumerate(((220, "#8a4a6a"), (420, "#4a6a8a"), (1200, "#6a4a8a"), (1420, "#8a6a4a"))):
        b += lady(x, 880, 1.7, 1 if i < 2 else -1, dress=c, arm=[(20, 70), (50, 92)]) + hat_bonnet(x, 880, 1.7, "#e0cfc0")
    b += monk(800, 760, 1.15, 1, age=1, arm=[(10, 40), (20, 80)])
    b += "".join(lady(520 + i * 140, 780, 1.0, 1, dress=c) for i, c in enumerate(("#5a6a7a", "#7a5a5a", "#6a7a5a")))
    return b


def abbot_general():
    b = church_interior(8, False) + rect(0, 0, W, H, "#000", 0, op(.25))
    b += glow(1000, 500, 500, "#ffd890", .4)
    b += abbot(780, 860, 1.8, 1, arm=[(30, 60), (60, 50)]) + general(1100, 860, 1.8, -1, arm=[(-22, 60), (-50, 56)])
    b += monk(300, 860, 1.8, 1, age=1, arm=[(0, 60), (4, 100)]) + candle(1450, 800, 1.2)
    return b


def hermit_cave():
    b = vgrad(0, 0, W, 520, "#a8b8d0", "#e8eef6") + hill(430, "#d8e0ec", 3, 24) + snow_ground(520)
    b += path("M300 700 C340 360 700 220 1000 260 C1300 300 1500 500 1560 700 Z", "#8a8478") + path("M300 700 C340 380 700 250 1000 290 C1300 320 1480 520 1540 700 Z", "#f4f7fb", op(.8))
    b += cave_door(820, 700, 1.3) + rect(740, 450, 160, 12, "#5a3e28") + rect(740, 520, 8, 180, "#5a3e28") + rect(892, 520, 8, 180, "#5a3e28") + g(rect(0, 0, 60, 10, "#5a3e28") + rect(10, -26, 40, 26, "#cfc9c0"), 850, 560, 1)
    b += "".join(fir(x, y, h) for x, y, h in ((140, 880, 520), (330, 800, 420), (1380, 880, 600), (1510, 780, 440), (60, 700, 300)))
    b += monk(1030, 830, 1.3, -1, age=1, arm=[(-18, 60), (-30, 100)]) + snowfall(8, 60)
    b += monk(560, 830, 1.0, 1, age=0, arm=[(24, 50), (50, 66)], coat="#3a3238") + rect(610, 740, 54, 38, "#8a6a40", 6)
    return b


def troika_sleigh():
    b = vgrad(0, 0, W, 520, "#7ab0e0", "#e8f2fc") + hill(480, "#e8eef6", 3, 30) + snow_ground(520)
    b += "".join(fir(x, y, h, True) for x, y, h in ((100, 600, 380), (240, 560, 300), (1500, 580, 360), (1380, 540, 280)))
    b += line(0, 700, W, 650, "#c4cedc", 6, op(.5)) + path("M-60 900 C400 760 900 700 1700 640", "none", "#c8d2e0", 90, op(.5))
    b += sleigh(420, 840, 1.15, -1, 3) + sleigh(1020, 720, .85, -1, 2, "#6a4a3a") + sleigh(1400, 640, .6, -1, 2, "#3a2a20")
    b += snowfall(9, 40, .5)
    return b


def cell_night_prayer():
    b = cell_interior(True, 6)
    b += monk(560, 840, 1.9, -1, age=1, hat=False, arm=[(10, 50), (30, 60)], arm2=[(0, 60), (30, 70)], tilt=-10) + rect(140, 600, 140, 10, "#2a1a10", 0, op(.5))
    b += rect(1130, 564, 340, 18, "#8a7a62", 8)
    return b


def window_face():
    b = rect(0, 0, W, H, "#14100e") + glow(250, 700, 700, "#ffb860", .25)
    b += rect(380, 80, 840, 740, "#2a1c14", 8) + rect(420, 120, 760, 660, "#4a5a64") + vgrad(420, 120, 760, 660, "#586a74", "#b4c0c6")
    b += "".join(ell(560 + i * 80, 400 + (i * 61) % 300, 160, 40, "#d8e0e6", op(.28)) for i in range(7))
    b += line(800, 120, 800, 780, "#2a1c14", 18) + line(420, 440, 1180, 440, "#2a1c14", 16)
    b += g(woman(0, 0, 1, -1, dress="#f1eee6", hair="#241616", style="bun") + furcap(5, 0), 1000, 1400, 2.3) if False else ""
    b += g(ell(0, 0, 70, 84, SKIN) + path("M-70 -20 C-80 -110 70 -120 78 -20 C40 -60 -40 -60 -70 -20 Z", "#f4f1ea") + ell(0, -76, 78, 30, "#fffdf6") + circ(-24, 4, 7, INK) + circ(24, 4, 7, INK) + path("M-14 44 Q0 54 14 44", "none", "#a8504a", 5) + path("M-48 70 C-90 130 -80 170 -40 180 L40 180 C80 170 90 130 48 70 Z", "#f4f1ea"), 760, 470, 1.7)
    b += rect(0, 700, W, 200, "#14100e") + rect(300, 770, 1000, 18, "#3a261c") + glow(1260, 800, 320, "#ffb860", .3)
    return b


def door_hook():
    b = rect(0, 0, W, H, "#0e0a08") + glow(300, 400, 800, "#ffb860", .28)
    b += rect(780, 60, 640, 800, "#3a2a20") + rect(810, 90, 580, 740, "#241a14") + vgrad(810, 90, 580, 740, "#2a2018", "#4a5a6c")
    b += path("M810 90 L1250 150 L1250 840 L810 830 Z", "#5a6a7c", op(.6)) + path("M810 90 L1000 120 L1000 830 L810 830 Z", "#3a2a20")
    b += rect(1010, 480, 50, 8, "#9a8a70", 2) + circ(1070, 484, 10, "#c8b080")
    b += g(makovkina(0, 0, 1, -1), 1260, 850, 1.7) + snowfall(10, 50, .6)
    b += monk(560, 880, 1.9, 1, age=1, hat=False, arm=[(40, 20), (80, -30)], arm2=[(10, 60), (20, 100)]) + lampada(200, 300, .8)
    b += rect(980, 410, 26, 14, "#c8b080", 3)
    return b


def woman_in_cell():
    b = cell_interior(True, 7)
    b += makovkina(840, 850, 1.9, 1, arm=[(10, 60), (36, 86)], arm2=[(-10, 60), (-8, 100)])
    b += rect(1180, 300, 28, 410, "#3a2a1c") + rect(1180, 300, 330, 28, "#3a2a1c") + candle(1380, 690, 1.0)
    b += glow(900, 500, 600, "#ffe0a8", .22) + path("M0 760 C300 700 600 790 900 770", "none", "#3a8aac", 6, op(.0))
    return b


def she_laughs():
    b = cell_interior(True, 8)
    b += rect(1160, 380, 12, 330, "#3a2a1c") + rect(1160, 380, 420, 24, "#3a2a1c") + rect(1180, 404, 400, 300, "#17110c") + glow(1380, 560, 200, "#ffb860", .18)
    b += rect(250, 600, 760, 30, "#8a7a62", 8) + rect(280, 630, 20, 80, "#4a3220") + rect(960, 630, 20, 80, "#4a3220")
    b += g(woman(0, 0, 1, 1, dress="#f1eee6", hair="#241616", style="bun", sit=True, wide=1.2, arm=[(10, 70), (28, 62)], arm2=[(0, 60), (10, 24)], tilt=-8) + furcap(5, 0) * 0, 620, 640, 1.65)
    b += ell(900, 720, 26, 10, "#17121a") + ell(950, 724, 24, 9, "#17121a") + ell(870, 700, 30, 22, "#2a2018")
    b += path("M420 660 L330 760 L560 760 Z", "#f4f1ea", op(.0))
    return b


def closet_prayer():
    b = rect(0, 0, W, H, "#1a120d") + rect(240, 0, 1120, 760, "#5a3e28")
    b += "".join(rect(240 + i * 62, 0, 4, 760, "#2a1a10", 0, op(.7)) for i in range(19)) + vgrad(240, 0, 1120, 760, "#6a4a30", "#2a1c12")
    b += rect(0, 760, W, 140, "#150e0a") + glow(1100, 330, 520, "#ffb860", .4) + icon_christ(1100, 340, 1.5) + lampada(1100, 470, 1.1)
    b += monk(720, 860, 2.0, 1, age=1, hat=False, arm=[(20, 70), (50, 56)], arm2=[(20, 70), (46, 52)], tilt=6)
    b += g(path("M0 0 L0 -430 L260 -430 L260 0 Z", "#3a2414"), 100, 860, 1.0) + rect(90, 220, 4, 600, "#17110c") if False else ""
    b += f'<g opacity=".55">{rect(1360, 0, 240, 900, "#2a1a10")}</g>' + line(1290, 0, 1290, 900, "#1a120d", 22)
    b += glow(1290, 400, 140, "#ffd890", .18)
    return b


def finger_in_flame():
    b = rect(0, 0, W, H, "#120b08") + glow(760, 640, 800, "#ffb860", .5)
    b += rect(200, 740, 1200, 160, "#3a2418") + ell(760, 740, 150, 20, "#8a6a30") + rect(738, 600, 44, 140, "#b58a42") + ell(760, 600, 40, 14, "#d8b050") + ell(760, 560, 46, 40, "#ffc060", op(.4))
    b += path("M760 560 C790 520 784 478 760 430 C736 478 730 520 760 560 Z", "#ffd04a") + path("M760 556 C776 530 772 500 760 470 C748 500 746 530 760 556 Z", "#fff2b0")
    hand_ = (path("M-60 -250 C-70 -150 -40 -100 -10 -90 L40 -90 C70 -100 90 -160 80 -250 Z", "#d8a888") + path("M-6 -92 C-10 -40 -4 0 6 20 C16 0 22 -40 18 -92 Z", "#d8a888")
             + path("M40 -120 C70 -140 100 -110 80 -80 C70 -60 50 -80 40 -90 Z", "#c8987a") + path("M-60 -250 L-70 -330 L90 -330 L80 -250 Z", "#33293a")
             + path("M-60 -140 C-70 -120 -40 -100 -30 -110", "none", "#b8886a", 5) + path("M30 -100 C50 -110 60 -100 56 -80", "none", "#b8886a", 5))
    b += g(hand_, 760, 520, 1.5)
    return b


def woodshed_axe():
    """Only the passage, the block and the axe; the man is a shadow on the wall. Nothing else is shown."""
    b = rect(0, 0, W, H, "#0c0806") + rect(0, 0, 1000, 760, "#2a1c12") + "".join(rect(i * 70, 0, 6, 760, "#120a06") for i in range(15)) + rect(0, 760, W, 140, "#150e0a")
    b += rect(1000, 0, 600, 760, "#1a1814") + glow(1300, 360, 420, "#9ab0c8", .12) + path("M1040 0 L1600 0 L1600 700 L1120 700 Z", "#2a3440", op(.5))
    b += glow(600, 560, 640, "#ffb860", .3)
    b += g(rect(0, 0, 340, 230, "#6a4a30", 6) + ell(170, 0, 170, 30, "#8a6a48") + ell(170, 30, 160, 18, "#4a3020") + path("M30 20 L30 230 M120 20 L110 230 M220 20 L230 230", "none", "#3a2616", 5), 420, 620, 1.3)
    b += g(rect(-6, -330, 12, 330, "#5a3e28") + path("M-6 -12 L-74 -4 L-74 -74 L-6 -64 Z", "#c0c4cc"), 560, 610, 1.3, 1) 
    b += "".join(rect(930 + i * 36, 744 - (i % 3) * 22, 150, 26, "#8a6a40", 4) for i in range(5)) + "".join(rect(1000 + i * 56, 700 - (i % 2) * 22, 120, 24, "#7a5a36", 4) for i in range(4))
    b += g(path("M-90 0 C-96 -110 -60 -200 0 -230 C60 -200 96 -110 90 0 Z", "#000", op(.5)) + circ(0, -290, 52, "#000", op(.5)), 1150, 760, 1.5)
    return b


def dawn_sleigh_leaves():
    b = vgrad(0, 0, W, 560, "#5a6a98", "#c8a0a0", "#f4d4a0") + hill(480, "#c8d0e0", 3, 20) + snow_ground(560, 6)
    b += "".join(fir(x, y, h) for x, y, h in ((200, 640, 380), (1420, 620, 420), (1560, 700, 500), (60, 720, 460)))
    b += g(rect(-120, -150, 240, 150, "#5a3e28", 6) + path("M-150 -150 L0 -230 L150 -150 Z", "#6a4a34") + rect(-100, -110, 50, 60, "#ffc873"), 330, 720, 1.1) + glow(300, 640, 220, "#ffc873", .4)
    b += sleigh(1000, 800, 1.1, 1, 2, "#4a3a2a") + sleigh(1430, 660, .6, 1, 2, "#3a2a20") + snowfall(11, 30, .5)
    b += lawyer(640, 840, 1.55, 1, arm=[(10, 60), (20, 90)])
    return b


# ---------------------------------------------------------------- Part VI-VIII
def elm_scene(dusk=False, cave_x=330):
    sky = ("#6a78b0", "#e8a870", "#f6d890") if dusk else ("#9ac0e0", "#f6e8c0", "#f8e0a0")
    b = vgrad(0, 0, W, 520, *sky) + hill(470, "#6a8a56" if dusk else "#7a9a58", 3, 22) + hill(560, "#4c7a3a", 4, 16)
    b += vgrad(0, 620, W, 280, "#5c8a44" if not dusk else "#4a7038", "#2e5a2a") + tufts(5, 640, 880, 40, "#7aaa56")
    b += path("M-40 900 C300 800 700 740 1100 700 L1300 700 C900 780 700 860 500 900 Z", "#cdb98c")
    b += elm(1180, 700, 640, 2) + "".join(ell(x, y, 22, 18, "#6a9a4a") for x, y in ((520, 640), (560, 650)))
    b += cave_door(cave_x, 640, 1.2) + rect(cave_x - 130, 330, 260, 14, "#5a3e28") + blossom(4, 380, 700, 520, 700, 90) + blossom(5, 1000, 1400, 150, 400, 20)
    b += "".join(path(f"M{x} 700 C{x+10} 600 {x+40} 540 {x+80} 520", "none", "#4a3626", 7) for x in (440, 520, 600))
    return b


def hermit_visitors():
    b = vgrad(0, 0, W, 520, "#b8c4d0", "#f0e8d8") + hill(450, "#a89a68", 3, 24) + hill(540, "#8a7a46", 4, 20) + vgrad(0, 620, W, 280, "#8a7a46", "#4a4024")
    b += path("M200 720 C240 400 560 280 820 300 C1100 330 1240 520 1260 720 Z", "#8a8478") + cave_door(700, 720, 1.1)
    b += g(rect(-90, -80, 180, 80, "#6a4a34", 4) + path("M-100 -80 L0 -140 L100 -80 Z", "#4a3a2a") + rect(-8, -170, 16, 40, "#d8b04a") + rect(-8, -176, 16, 5, "#d8b04a"), 1420, 780, 1.1)
    b += g(rect(-70, -60, 140, 60, "#6a4a34", 4) + path("M-80 -60 L0 -100 L80 -60 Z", "#4a3a2a"), 1100, 830, 1.0)
    b += "".join(birch(x, y, h, True, i, ("#d8b04a", "#e8c85a", "#c8903a")) for i, (x, y, h) in enumerate(((100, 860, 560), (1560, 880, 600), (330, 640, 300))))
    for i in range(6):
        b += (old_woman if i % 2 else pilgrim)(300 + i * 100, 860 - (i % 3) * 20, 1.2, 1, **({"dress": ["#4e4a5a", "#6a4a4a", "#4a5a4a"][i % 3]} if i % 2 else {}))
    b += monk(760, 840, 1.35, -1, age=1, arm=[(-10, 60), (-30, 100)], coat="#2a262e")
    return b


def mother_and_boy():
    b = vgrad(0, 0, W, 520, "#8a98b0", "#d8b8a0", "#f0d0a0") + hill(470, "#7a6a46", 3, 22) + vgrad(0, 560, W, 340, "#6a5a38", "#3a3020")
    b += path("M300 700 C340 400 640 280 880 300 C1120 330 1260 520 1280 700 Z", "#6a6458") + cave_door(840, 700, 1.0)
    b += "".join(birch(x, y, h, True, i, ("#d8b04a", "#e8c85a", "#c8903a")) for i, (x, y, h) in enumerate(((120, 880, 620), (1500, 880, 640), (1300, 700, 360))))
    b += monk(930, 870, 1.85, -1, age=1, arm=[(-22, 50), (-60, 10)], arm2=[(-4, 60), (-6, 100)])
    b += child(640, 870, 2.4, 1, col="#8a7a6a", hair="#6a4a30") if False else g(woman(0, 0, 1, 1, dress="#8a7a6a", hair="#6a4a30", style="short"), 640, 870, 1.1 * .62)
    b += old_woman(420, 870, 1.55, 1, dress="#4e4a5a", sit=True, arm=[(30, 40), (60, 20)]) if False else old_woman(440, 870, 1.65, 1, dress="#4e4a5a", arm=[(30, 40), (70, 10)], arm2=[(28, 44), (60, 14)])
    return b


def barrier_blessing():
    b = log_wall("#6a4a30", 700) + window(1120, 120, 260, 330, ("#8a9ab0", "#d0d8e0"), rain=False, curtain=None, garden=True) + icon_christ(300, 260, 2.2) + lampada(300, 430, 1.3)
    b += glow(300, 440, 520, "#ffb860", .25)
    b += rug(800, 840, 760, "#5a2a2c")
    b += "".join(old_woman(150 + i * 140, 900 - (i % 2) * 24, 1.7 - (i % 2) * .15, 1, dress=["#4e4a5a", "#6a4a4a", "#3a4a5a"][i % 3], arm=[(30, 40), (80, 0)], arm2=[(20, 40), (60, -20)]) for i in range(4))
    b += lady(760, 880, 1.8, 1, dress="#7a4a6a", arm=[(30, 40), (80, 6)]) + hat_bonnet(760, 880, 1.8, "#e0cfc0")
    b += rect(840, 600, 12, 300, "#4a3220") + rect(1200, 600, 12, 300, "#4a3220") + rect(820, 640, 420, 16, "#5a3e28", 4) + rect(820, 720, 420, 16, "#5a3e28", 4)
    b += monk(1040, 880, 1.8, -1, age=1, arm=[(-16, 50), (-40, 36)], arm2=[(-4, 60), (-10, 100)])
    return b


def peasant_clothes():
    b = cell_interior(True, 9)
    b += rect(250, 500, 760, 24, "#6a4a30", 6) + rect(280, 524, 18, 170, "#4a3220") + rect(960, 524, 18, 170, "#4a3220")
    b += path("M360 500 L420 440 L560 440 L620 500 Z", "#c8c0a8") + path("M580 500 L640 420 L800 430 L860 500 Z", "#6a5238") + ell(900, 480, 60, 22, "#4a3e32") + ell(900, 466, 40, 12, "#5a4e42")
    b += monk(1010, 860, 1.9, -1, age=1, hat=False, sit=True, arm=[(-30, 60), (-60, 70)], arm2=[(-20, 70), (-50, 80)], seat="#4a3220")
    b += soldier(200, 880, 1.6, 1, arm=[(30, 50), (70, 30)])
    return b


def vigil_cave_church():
    b = cave_wall(700, 11)
    b += "".join(icon_christ(220 + i * 300, 280, 1.2) for i in range(5)) + "".join(candle(160 + i * 130, 790 + (i % 2) * 12, .9) for i in range(11)) + glow(800, 500, 700, "#ffc873", .3)
    b += merchant(1250, 880, 1.8, -1, arm=[(-30, 40), (-50, 10)]) + monk(760, 880, 1.9, 1, age=1, coat="#c8a040", arm=[(10, 60), (14, 100)], tilt=-8) + monk(520, 880, 1.8, 1, age=0, arm=[(30, 40), (50, 10)])
    b += lady(1030, 880, 1.2, -1, dress="#6a5a7a")
    return b


def elm_crowd():
    b = elm_scene(False) + bench(1130, 760, 2.2) + monk(1130, 770, 1.7, 1, age=1, sit=True, arm=[(20, 70), (40, 60)], tilt=6)
    b += merchant(880, 880, 1.8, 1, arm=[(30, 40), (70, 0)], arm2=[(30, 40), (60, 0)])
    for i in range(6):
        b += (old_woman if i % 2 else pilgrim)(160 + i * 105, 880 - (i % 3) * 14, 1.25, -1, **({"dress": ["#4e4a5a", "#6a4a4a", "#3a5a4a"][i % 3]} if i % 2 else {}))
    return b


def merchant_kneels():
    b = elm_scene(True) + bench(1260, 780, 2.0)
    b += monk(960, 880, 1.9, -1, age=1, arm=[(-20, 40), (-40, 80)], arm2=[(-6, 60), (-10, 100)])
    b += g(merchant(0, 0, 1, 1, arm=[(30, 50), (70, 40)], arm2=[(30, 50), (68, 36)], sit=True, tilt=0), 560, 860, 1.7) if False else kneeling(merchant, 560, 880, 1.8, 1, arm=[(34, 40), (84, 36)], arm2=[(34, 44), (80, 40)], tilt=16)
    return b


def may_evening_elm():
    b = elm_scene(True) + bench(1130, 770, 2.2) + monk(1130, 780, 1.7, 1, age=1, sit=True, arm=[(30, 70), (60, 80)]) + g(rect(-30, -6, 60, 6, "#8a6a40") + path("M-26 -6 q26 -26 52 0 Z", "#d8d0c0"), 1230, 700, 1.3)
    b += g(man(0, 0, 1, 1, coat="#2a2a30", hair="#5a3a2a", style="short"), 520, 870, 1.0) + glow(1000, 300, 600, "#ffd890", .25)
    return b


def nightingale_evening():
    b = vgrad(0, 0, W, 560, "#5a68a0", "#e89a78", "#f6d890") + circ(520, 470, 90, "#fff0b8", op(.9)) + hill(500, "#5a6a58", 3, 20) + hill(560, "#3e5a40", 4, 16)
    b += vgrad(0, 580, W, 120, "#7a96b8", "#b8c8d8") + vgrad(0, 700, W, 200, "#3e6a34", "#1e3a1e") + tufts(5, 720, 880, 44, "#5a8a42")
    for i in range(5):
        b += g(man(0, 0, 1, 1, coat="#5a4a3a", hair="#3a2a1c", style="short"), 760 + i * 70, 640, .22)
    b += path("M-40 130 C300 90 700 160 1100 110 C1400 80 1700 140 1700 140", "none", "#4a3626", 22) + path("M-40 130 C300 90 700 160 1100 110", "none", "#4a3626", 10)
    b += blossom(6, 0, 1300, 20, 280, 360) + "".join(ell(x, y, 60, 26, "#f4f2ec", op(.85)) for x, y in ((140, 160), (420, 190), (760, 150), (1020, 180)))
    b += g(ell(0, 0, 40, 24, "#7a5a3a") + circ(36, -10, 14, "#7a5a3a") + path("M46 -10 L64 -6 L46 -2 Z", "#c89a3a") + path("M-34 0 L-90 16 L-30 14 Z", "#5a3e28") + circ(40, -13, 3, INK), 620, 290, 1.0)
    b += bench(1330, 790, 1.7) + monk(1330, 800, 1.15, 1, age=1, sit=True, arm=[(20, 70), (40, 80)])
    return b


def sparrow_prayer():
    b = elm_scene(True) + rect(0, 780, W, 120, "#c8b890", 0, op(.7))
    b += bench(900, 700, 3.2) + monk(900, 710, 1.95, 1, age=1, sit=True, arm=[(30, 80), (60, 100)], arm2=[(20, 90), (50, 100)])
    b += g(ell(0, 0, 18, 11, "#8a6a44") + circ(18, -6, 8, "#8a6a44") + path("M25 -6 L34 -4 L25 -2 Z", "#c89a3a") + path("M-14 2 L-34 10 L-12 8 Z", "#5a3e28") + line(-4, 8, -4, 18, "#5a3e28", 2) + line(4, 8, 6, 18, "#5a3e28", 2), 1250, 850, 2.2)
    return b


def girl_at_the_cell():
    b = elm_scene(True) + rect(0, 0, W, H, "#1a1030", 0, op(.35)) + glow(330, 540, 400, "#ffb860", .35)
    b += bench(1130, 780, 2.0) + monk(1130, 790, 1.7, 1, age=1, sit=True, arm=[(20, 70), (40, 60)], tilt=14)
    b += merchant(300, 880, 1.7, 1, arm=[(20, 50), (60, 30)]) + marya(580, 880, 1.9, 1, arm=[(30, 50), (60, 60)])
    return b


def dawn_path_to_river():
    b = vgrad(0, 0, W, 540, "#5a6a98", "#d8a8a0", "#f6dca8") + hill(470, "#8a98a0", 3, 20) + hill(540, "#5a7a58", 4, 16)
    b += vgrad(0, 600, W, 300, "#4c7a3a", "#2e5a2a") + vgrad(560, 520, W, 120, "#a8b8c8", "#7890a8") + ell(1000, 640, 900, 60, "#e8eef4", op(.5))
    b += path("M300 700 C340 420 600 330 800 340 C1000 350 1100 480 1120 700 Z", "#7a7468") + cave_door(700, 700, .9) + glow(700, 560, 180, "#ffb860", .35)
    b += path("M600 700 C640 760 900 780 1100 820 C1300 850 1400 880 1500 900", "none", "#d0bc90", 70) + tufts(6, 700, 900, 30, "#6a9a4a")
    b += man(1180, 860, 1.5, 1, coat="#c8c0a8", trousers="#6a5a46", hair="#4a3a2a", style="short", shirt="#d8d0b8", arm=[(10, 70), (20, 110)], tall=1.08) if False else man(1210, 870, 1.5, 1, coat="#bdb39a", trousers="#6a5a46", hair="#4a3a2a", style="short", beard=("#4a3a2a", 50), tall=1.08)
    b += birch(150, 880, 520, True, 3, ("#8aaa5a", "#9aba68", "#7a9a4a")) + birch(1500, 780, 380, True, 4, ("#8aaa5a", "#9aba68", "#7a9a4a"))
    return b


def riverbank_despair():
    b = vgrad(0, 0, W, 560, "#6a7078", "#9aa0a8", "#c8c8c4") + vgrad(0, 440, W, 200, "#7a8890", "#a8b0b4") + "".join(ell(200 + i * 220, 400 + (i % 3) * 30, 200, 20, "#d8dcdc", op(.4)) for i in range(8))
    b += vgrad(0, 560, W, 130, "#5a6a74", "#3e4a54") + "".join(path(f"M{x} 640 q40 -14 80 0 t80 0", "none", "#9aa8b0", 3, op(.6)) for x in range(0, 1600, 160))
    b += vgrad(0, 690, W, 210, "#4a5a3a", "#2a3a22") + tufts(7, 720, 880, 50, "#6a7a4a")
    b += "".join(path(f"M{x} 700 L{x+6} {600 - (x % 7) * 12}", "none", "#7a7a52", 4) for x in range(100, 1500, 24))
    b += path("M1300 700 C1300 400 1380 300 1500 260", "none", "#2a2018", 18) + path("M1500 260 C1380 270 1280 300 1180 360", "none", "#2a2018", 10) + "".join(path(f"M{1300 + i * 40} {300 + i * 20} q-30 80 0 140", "none", "#3a4a2a", 6, op(.8)) for i in range(5))
    b += g(man(0, 0, 1, 1, coat="#bdb39a", trousers="#6a5a46", hair="#4a3a2a", style="short", beard=("#4a3a2a", 50), tall=1.08), 700, 800, 1.0, 1, "") if False else ""
    b += f'<g transform="translate(900 840) rotate(-84)">' + man(0, 0, 1.4, 1, coat="#bdb39a", trousers="#6a5a46", hair="#4a3a2a", style="short", beard=("#4a3a2a", 50), tall=1.08, arm=[(14, 50), (50, 40)]) + "</g>"
    return b


def pashenka_child():
    b = room("#c8b890", "#b8a880", lit=True, night=False, win=True, seed=4, rugcol="#8a4a4a", curtain="#8a5a4a")
    b += "".join(g(man(0, 0, 1, 1, coat=c, hair=h, style="short"), x, 850, .78 if i else .86, f) for i, (x, c, h, f) in enumerate(((240, "#5a6a8a", "#6a4a30", 1), (380, "#8a5a4a", "#c8a050", 1), (1180, "#4a6a5a", "#3a2a20", -1), (1330, "#6a5a7a", "#8a6a40", -1))))
    b += f'<g transform="translate(560 860) rotate(88)">' + g(woman(0, 0, 1, 1, dress="#d8a8b8", hair="#d8c898", style="long"), 0, 0, .62) + "</g>" + f'<g transform="translate(640 810)">{ell(0,0,90,10,"#000",op(.15))}</g>'
    b += "".join(path(f"M{x} {y} q14 -14 28 0", "none", "#3a2a20", 4) for x, y in ((290, 470), (430, 520), (1160, 480)))
    b += g(man(0, 0, 1, 1, coat="#33405c", hair="#6a4630", style="short"), 900, 860, .9, -1)
    return b


def angel_in_dream():
    b = vgrad(0, 0, W, 900, "#1a2048", "#4a4a88", "#d8b8a0") + starsky(12, 80, 520, "#10143a", "#2a2c58") + glow(800, 330, 700, "#fff0c0", .55)
    b += vgrad(0, 700, W, 200, "#2a3a2a", "#121a12") + tufts(8, 720, 880, 40, "#4a6a42")
    wings = path("M-30 -60 C-200 -200 -330 -150 -380 -40 C-250 -60 -150 -20 -30 20 Z", "#f8f4ea") + path("M30 -60 C200 -200 330 -150 380 -40 C250 -60 150 -20 30 20 Z", "#f8f4ea")
    robe = path("M-70 240 C-60 100 -50 -40 0 -60 C50 -40 60 100 70 240 Z", "#fdf8ec") + circ(0, -110, 44, "#f0d8b8") + path("M-44 -120 C-50 -190 50 -190 44 -120 C20 -150 -20 -150 -44 -120 Z", "#d8b868") + circ(0, -166, 54, "none", 'stroke="#ffe08a" stroke-width="6"')
    b += g(wings + robe + path("M40 -10 L120 -70", "none", "#fdf8ec", 18), 800, 320, 1.4)
    b += f'<g transform="translate(900 840) rotate(-86)">' + man(0, 0, 1.4, 1, coat="#bdb39a", trousers="#6a5a46", hair="#4a3a2a", style="short", beard=("#4a3a2a", 50), tall=1.08) + "</g>"
    return b


def kitchen(base="#c8b48c"):
    b = wall(base, "#b8a47c", "#7a5a38", 640)
    b += rect(60, 260, 380, 380, "#e8e0d0") + path("M40 260 L250 160 L460 260 Z", "#b8aa90") + rect(130, 420, 220, 220, "#2a1a14") + glow(240, 560, 200, "#ff9a40", .35) + rect(60, 640, 380, 40, "#8a7a62")
    b += rect(560, 150, 480, 10, "#5a3e28") + "".join(ell(600 + i * 70, 190, 26, 22, "#c0a060") for i in range(6)) + frame(1280, 150, 200, 150, "#6a7a60")
    return b


def pashenka_kitchen():
    b = kitchen() + table(900, 600, 560, 160, "#e8dfc8") + g(ell(0, 0, 110, 28, "#c8b890") + ell(0, -10, 90, 18, "#f0e6d0"), 900, 590, 1.0)
    b += pashenka(760, 850, 1.7, 1, arm=[(40, 40), (90, 20)], arm2=[(40, 44), (80, 20)]) + lukerya(1200, 850, 1.6, -1, arm=[(-30, 40), (-70, 20)])
    b += g(woman(0, 0, 1, 1, dress="#8a8a9a", hair="#c8a860", style="short") + rect(-20, -150, 44, 90, "#efe9dc"), 1460, 880, .56, -1) + samovar(1000, 600, .7)
    return b


def stranger_at_the_door():
    b = kitchen() + rect(1000, 140, 400, 560, "#f6ecd0") + rect(1020, 160, 360, 540, "#c8dcec") + vgrad(1020, 160, 360, 540, "#dce8f0", "#a8c8d8") + glow(1200, 400, 700, "#fff0c0", .25)
    b += man(1210, 870, 1.75, -1, coat="#7a6a56", trousers="#4a3e32", hair="#3a3028", style="short", beard=("#4a4038", 56), tall=1.08, arm=[(-10, 60), (-30, 100)]) + rect(1230, 560, 60, 50, "#7a5a38", 4)
    b += pashenka(640, 880, 1.75, 1, arm=[(40, 40), (90, 30)], arm2=[(30, 50), (80, 40)]) + g(circ(0, 0, 14, "#d8b058") + rect(-30, 6, 60, 18, "#e8dcc0", 6), 760, 640, 1.0)
    b += g(woman(0, 0, 1, 1, dress="#8a8a9a", hair="#c8a860", style="short"), 470, 880, .56) + lukerya(250, 880, 1.5, 1)
    return b


def small_room(lamp_on=True):
    b = wall("#a89870", "#988860", "#5a4028", 640) + rect(1050, 160, 260, 300, "#2a2a3a") + rect(1040, 150, 280, 16, "#5a4028")
    b += rect(150, 500, 420, 24, "#7a5a3a", 4) + rect(170, 524, 16, 120, "#4a3220") + rect(540, 524, 16, 120, "#4a3220") + path("M170 500 L170 460 L540 460 L540 500 Z", "#c8c0b0")
    b += rect(800, 520, 280, 130, "#5a3e28", 6) + rect(790, 510, 300, 18, "#6a4a30") + icon_christ(940, 330, 1.4)
    if lamp_on:
        b += g(rect(-4, -60, 8, 60, "#9a9aa0") + path("M-20 -60 L20 -60 L12 -84 L-12 -84 Z", "#b8b8c0") + ell(0, -86, 8, 14, "#ffd04a"), 1000, 510, 1.0) + glow(1000, 430, 700, "#ffc873", .32)
    return b


def confession_lamp():
    b = small_room() + chair(560, 880, 1.9, "#5a3a22", -1)
    b += monk(480, 870, 1.8, 1, age=1, hat=False, coat="#5a4a3a", trousers="#4a3e32", sit=True, arm=[(30, 60), (60, 80)], arm2=[(20, 70), (50, 86)], seat="#7a5a3a")
    b += pashenka(1180, 880, 1.8, -1, sit=True, seat="#5a3e28", arm=[(-20, 70), (-50, 90)])
    return b


def misha_in_arms():
    b = small_room()
    b += monk(420, 870, 1.8, 1, age=1, hat=False, coat="#5a4a3a", trousers="#4a3e32", sit=True, arm=[(30, 60), (60, 80)], arm2=[(20, 70), (50, 86)], seat="#7a5a3a")
    b += pashenka(1060, 880, 1.85, -1, arm=[(-30, 60), (-60, 70)], arm2=[(-24, 66), (-56, 76)]) + g(woman(0, 0, 1, 1, dress="#a0b0c8", hair="#c8a860", style="short"), 990, 700, .5, -1)
    return b


def leaving_in_dark():
    b = starsky(13, 90, 560, "#0a0c24", "#2a2c58") + circ(300, 150, 60, "#f4ecd0") + circ(326, 138, 52, "#0e1030")
    b += rect(0, 560, W, 340, "#1c1a24") + vgrad(0, 600, W, 300, "#2a2830", "#0e0c14") + path("M-40 900 C400 800 800 740 1200 700 L1700 680 L1700 900 Z", "#2a2630")
    for i, x in enumerate((140, 620, 1100)):
        b += g(rect(-130, -140, 260, 140, "#3a3040") + path("M-150 -140 L0 -230 L150 -140 Z", "#2a2030") + rect(-90, -100, 46, 56, "#ffc873" if i == 1 else "#2a2a3a") + rect(30, -100, 46, 56, "#2a2a3a"), x, 700 + i * 20, 1.6)
    b += glow(700, 560, 400, "#ffc873", .4)
    b += pashenka(780, 800, 1.2, 1, arm=[(10, 60), (20, 96)]) + man(1180, 860, 1.5, 1, coat="#7a6a56", trousers="#4a3e32", hair="#3a3028", style="short", beard=("#4a4038", 50), tall=1.08)
    b += g(ell(0, -30, 40, 22, "#3a3030") + circ(40, -46, 20, "#3a3030") + path("M52 -50 L74 -42 L52 -38 Z", "#2a2020") + "".join(rect(a, -20, 7, 22, "#3a3030") for a in (-26, -10, 14, 26)), 1060, 880, 1.2, 1)
    b += line(0, 740, 400, 740, "#4a3a30", 8) + "".join(rect(i * 60, 700, 8, 80, "#3a2e28") for i in range(7))
    return b


def pilgrim_road():
    b = vgrad(0, 0, W, 520, "#7aaee0", "#d8e8f4") + "".join(ell(200 + i * 300, 160 + (i % 2) * 60, 160, 38, "#f6f8fc", op(.85)) for i in range(6)) + hill(470, "#9aaa68", 3, 22) + hill(560, "#7a9a4a", 4, 18)
    b += vgrad(0, 600, W, 300, "#a8b060", "#6a7a34") + path("M-60 900 C300 780 700 700 1100 640 L1300 640 C900 720 700 820 500 900 Z", "#cdb98c")
    b += "".join(ell(x, y, 30, 40, "#e8c050") for x, y in ((100, 700), (200, 780), (1400, 720), (1500, 800)))
    b += pilgrim(700, 860, 1.55, 1, coat="#4a4a48", arm=[(20, 60), (40, 100)], arm2=[(10, 60), (20, 100)]) + monk(520, 850, 1.55, 1, age=1, hat=False, coat="#8a7a62", trousers="#4a3e32", arm=[(24, 70), (36, 120)]) if False else ""
    b += monk(900, 860, 1.7, 1, age=1, hat=False, coat="#8a7a62", trousers="#4a3e32", arm=[(24, 70), (40, 120)], arm2=[(10, 80), (18, 120)])
    b += old_woman(600, 870, 1.55, 1, dress="#4e4a5a") + old_woman(430, 880, 1.5, 1, dress="#6a4a4a") + soldier(1120, 870, 1.55, 1)
    b += line(930, 580, 936, 870, "#5a3e28", 7)
    return b


def french_chaise():
    b = vgrad(0, 0, W, 520, "#7aaee0", "#d8e8f4") + hill(470, "#9aaa68", 3, 22) + vgrad(0, 580, W, 320, "#a8b060", "#6a7a34") + path("M-60 900 C300 800 700 740 1100 700 L1700 680 L1700 900 Z", "#cdb98c")
    b += g(rect(-140, -80, 280, 30, "#2a2a30", 6) + rect(-120, -140, 240, 70, "#5a2a2a", 10) + circ(-100, -20, 40, "#17121a") + circ(100, -20, 40, "#17121a") + circ(-100, -20, 28, "#a8884a") + circ(100, -20, 28, "#a8884a"), 560, 800, 1.5)
    b += lady(520, 740, 1.2, 1, dress="#c8708a", arm=[(20, 60), (50, 70)]) + hat_bonnet(520, 740, 1.2, "#f4e8d0") + man(640, 740, 1.2, 1, coat="#6a5a4a", hair="#3a2a20", style="short", moust="#3a2a20", arm=[(30, 40), (80, 10)]) + g(ell(0, -296, 40, 12, "#2a2a30") + rect(-22, -330, 44, 36, "#2a2a30"), 640, 740, 1.2)
    b += horse(1000, 760, .8, -1) + man(1000, 740, 1.0, 1, coat="#3a3a40", hair="#3a2a20", style="short") if False else horse(1060, 780, .85, -1, "#4a3a2a") + woman(1030, 600, 1.0, -1, dress="#6a4a7a", hair="#3a2a20", style="bun") + man(1230, 640, 1.0, -1, coat="#2a3a4a", hair="#3a2a20", style="short")
    b += old_woman(180, 880, 1.6, 1, dress="#4e4a5a") + old_woman(330, 890, 1.55, 1, dress="#6a4a4a") + soldier(900, 880, 1.6, 1) + monk(1260, 890, 1.6, -1, age=2, hat=False, coat="#7a6a56", trousers="#4a3e32", arm=[(-10, 50), (-20, 90)], tilt=12)
    return b


def siberian_garden():
    b = rect(0, 0, W, 700, "#f4dca8") + vgrad(0, 0, W, 520, "#f0c890", "#f8e4b0", "#9ac0e0") + "".join(fir(x, 640, h, False, "#2a4a34") for x, h in ((60, 480), (170, 560), (300, 420), (1300, 500), (1430, 580), (1540, 460))) + vgrad(0, 640, W, 260, "#6a8a46", "#3a5a2a")
    b += g(rect(-220, -170, 440, 170, "#7a5a38") + "".join(rect(-220, -170 + i * 28, 440, 4, "#4a3220") for i in range(6)) + path("M-250 -170 L0 -280 L250 -170 Z", "#5a4030") + rect(-40, -120, 80, 120, "#3a2a1e") + rect(110, -130, 70, 60, "#a8c8d8"), 1180, 700, 1.1)
    b += "".join(rect(60 + i * 36, 700 - (i % 3) * 4, 6, 70, "#8a6a42") for i in range(14)) if False else ""
    for row in range(3):
        for i in range(8):
            b += ell(100 + i * 160 + row * 40, 740 + row * 50, 50 - row * 4, 26, "#7aaa50") + ell(100 + i * 160 + row * 40, 734 + row * 50, 30, 16, "#a8d078")
    b += monk(640, 870, 1.75, -1, age=2, hat=False, coat="#c8bca0", trousers="#6a5a46", arm=[(14, 70), (50, 90)], arm2=[(10, 70), (30, 120)])
    b += g(woman(0, 0, 1, 1, dress="#b86a5a", hair="#4a2c1c", style="short"), 330, 880, .58) + g(woman(0, 0, 1, 1, dress="#5a7a9a", hair="#c8a860", style="short"), 220, 880, .5)
    b += line(700, 590, 704, 860, "#5a3e28", 6) + g(path("M0 0 L36 8 L30 40 L-4 36 Z", "#6a7a8a") + path("M0 4 L-40 -30", "none", "#5a3e28", 4), 800, 830, 1.0)
    return b


# ---------------------------------------------------------------- covers
def snowfall_big(seed, n):
    r = R(seed)
    return "".join(circ(r.uniform(0, 3000), r.uniform(0, 3000), r.uniform(3, 8), "#fff", op(f"{r.uniform(.25, .7):.2f}")) for _ in range(n))


def cover(lang="en"):
    S = 3000
    b = f'<rect width="{S}" height="{S}" fill="#0b0d1e"/>' + vgrad(0, 0, S, 2300, "#0b0e26", "#1e2450", "#5a4a70")
    r = R(401)
    b += "".join(circ(r.uniform(0, S), r.uniform(0, 1500), r.uniform(2, 5), "#f4efe0", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(110))
    b += circ(2280, 1100, 170, "#f6ecd0") + circ(2350, 1064, 150, "#232850") + glow(2280, 1100, 700, "#f0e0b0", .2)
    b += path("M0 2250 C500 2150 1000 2230 1500 2160 C2000 2090 2500 2200 3000 2150 L3000 3000 L0 3000 Z", "#e4eaf4") + vgrad(0, 2300, S, 700, "#cfd8e8", "#7e8cac")
    b += g(path("M-300 700 C-280 300 400 120 1000 140 C1600 160 2000 320 2100 700 Z", "#4a4a54") + path("M-300 700 C-280 330 400 170 1000 190 C1600 210 1950 350 2050 700 Z", "#f4f7fb", op(.75)) + cave_door(900, 700, 1.9) + glow(900, 520, 380, "#ffb860", .55), 600, 1760, 1.45)
    b += monk(1560, 2640, 2.5, 1, age=1)
    for x, y, h in ((180, 2700, 1500), (540, 2600, 1100), (2800, 2700, 1560), (2450, 2560, 1150)):
        b += g(fir(0, 0, h, True), x, y, 1.0)
    b += snowfall_big(402, 120)
    if lang == "ru":
        a, t, sub = "ЛЕВ ТОЛСТОЙ", [("Отец", 360), ("Сергий", 360)], "ПОВЕСТЬ · 1911"
    else:
        a, t, sub = "LEO TOLSTOY", [("Father", 360), ("Sergius", 360)], "A STORY · 1911"
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="250" font-size="104" letter-spacing="30" fill="{GOLD}">{a}</text>'
    y = 560
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>' + f'<text x="1500" y="{y + 130}" font-size="78" letter-spacing="14" fill="{CREAM}" opacity=".88">{sub}</text>'
    return svg(b + txt + "</g>", S, S, False)


NAMES = {"01_petersburg_news": petersburg_news, "02_cadet_fury": cadet_fury, "03_emperor_cadets": emperor_cadets, "04_court_ball": court_ball,
         "04b_korotkova_courtship": korotkova_courtship, "05_linden_bench": linden_bench, "06_mary_confesses": lambda: linden_bench(True), "07_to_monastery": to_monastery,
         "08_monastery_elder": monastery_elder, "09_memory_of_mary": memory_of_mary, "09b_tonsure": tonsure, "10_vigil_ladies": vigil_ladies, "11_abbot_general": abbot_general,
         "12_hermit_cave": hermit_cave, "13_troika_sleigh": troika_sleigh, "15_cell_night_prayer": cell_night_prayer, "16_face_at_window": window_face, "17_door_hook": door_hook,
         "18_woman_in_cell": woman_in_cell, "18b_she_laughs": she_laughs, "18c_closet_prayer": closet_prayer, "19_finger_in_flame": finger_in_flame, "20_woodshed_axe": woodshed_axe,
         "21_dawn_sleigh_leaves": dawn_sleigh_leaves, "22_hermit_visitors": hermit_visitors, "23_mother_and_boy": mother_and_boy, "24_barrier_blessing": barrier_blessing,
         "25_peasant_clothes": peasant_clothes, "26_vigil_cave_church": vigil_cave_church, "27_elm_crowd": elm_crowd, "28_merchant_kneels": merchant_kneels,
         "29_may_evening_elm": may_evening_elm, "29a_nightingale_evening": nightingale_evening, "29c_sparrow_prayer": sparrow_prayer, "29b_girl_at_the_cell": girl_at_the_cell,
         "30_dawn_path_to_river": dawn_path_to_river, "31_riverbank_despair": riverbank_despair, "32_pashenka_child": pashenka_child, "33_angel_in_the_dream": angel_in_dream,
         "34_pashenka_kitchen": pashenka_kitchen, "35_stranger_at_the_door": stranger_at_the_door, "36_confession_lamp": confession_lamp, "36b_misha_in_arms": misha_in_arms,
         "37_leaving_in_the_dark": leaving_in_dark, "38_pilgrim_road": pilgrim_road, "39_french_chaise": french_chaise, "40_siberian_garden": siberian_garden}

if __name__ == "__main__":
    import sys
    os.makedirs("art", exist_ok=True)
    for n, fn in NAMES.items():
        if len(sys.argv) > 1 and n not in sys.argv[1:]:
            continue
        artlib._ids[0] = 0
        open(f"art/{n}.svg", "w").write(svg(fn()))
    if len(sys.argv) == 1 or "covers" in sys.argv:
        artlib._ids[0] = 0
        open("art/cover.svg", "w").write(cover("en"))
        artlib._ids[0] = 0
        open("art/cover_ru.svg", "w").write(cover("ru"))
    print(len(NAMES), "pictures + covers")

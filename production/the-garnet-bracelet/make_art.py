#!/usr/bin/env python3
"""The illustrations of The Garnet Bracelet: art/*.svg (1600x900) and the two covers (3000x3000). Flat colour figures; the same people look the same everywhere:
Vera tall and fair-brown, in soft blue-grey; Anna smaller, dark hair, crimson or rose; Prince Vasily fair, in a dark coat; Nikolai tall and dry, black frock coat and moustache;
General Anosov stout and silver-haired with an ear-trumpet and a stick (two pugs); Zheltkov thin, pale, light fluffy hair, a short brown jacket; Gustav lean and fair.
The suicide is never shown. Run in this folder: it writes art/*.svg (render.py makes the PNGs)."""
import math, os
import artlib
from artlib import *

# ---------------------------------------------------------------- the people
def vera(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#9fb2c8")
    return woman(x, y, s * 1.04, flip, hair="#8c6238", style="bun", **k)


def anna(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#b24c5c")
    return woman(x, y, s * .93, flip, hair="#241a18", style="bun", wide=1.08, **k)


def vasily(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#33384a")
    return man(x, y, s, flip, hair="#dcc27e", style="short", wide=1.05, **k)


def nikolai(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#1d1b24")
    return man(x, y, s, flip, hair="#2a2018", style="short", moust="#2a2018", tall=1.07, wide=.85, **k)


def anosov(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3b445a")
    return man(x, y, s, flip, hair="#dadad4", style="short", moust="#dadad4", wide=1.38, tall=.97, **k)


def zhelt(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#6c4a30")
    return man(x, y, s, flip, hair="#c29a5a", style="long", wide=.78, tall=1.05, **k)


def gustav(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#4a5a58")
    return man(x, y, s, flip, hair="#e9dca8", style="short", wide=.74, tall=1.06, **k)


def bakht(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#7a2230")
    return man(x, y, s, flip, hair="#2a1c18", style="short", moust="#2a1c18", wide=.95, **k)


def ponam(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#4a4a3a")
    return man(x, y, s, flip, hair="#8a8a86", style="bald", wide=.82, **k)


def jenny(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#3a3a58")
    return woman(x, y, s, flip, hair="#3a2a1c", style="bun", **k)


def luka(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#f0ece0")
    return man(x, y, s, flip, hair="#222", style="cook", tall=1.06, apron=True, **k)


def landlady(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#4c4c52")
    return woman(x, y, s, flip, hair="#bcbcbc", style="bun", wide=1.45, tilt=4, **k)


def dasha(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#5c6c8c")
    return woman(x, y, s, flip, hair="#6a4a2a", style="scarf", **k)


def lyudmila(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#6a4a5c")
    return woman(x, y, s, flip, hair="#6a5a4a", style="bun", wide=1.3, **k)


def pug(x, y, s=1.0, flip=1):
    b = ell(0, -30, 30, 20, "#c8b080") + circ(30, -46, 17, "#9a8458") + path("M40 -52 L52 -44 L42 -40 Z", "#5a4a30") + circ(36, -50, 2.5, INK) + "".join(rect(a, -20, 8, 22, "#c8b080", 3) for a in (-18, -4, 14, 24))
    b += path("M-30 -36 q-14 -8 -8 -20", "none", "#9a8458", 5)
    return g(b, x, y, s, flip)


def specs(x, y, s=1.0, flip=1, hy=-294, hx=17):
    return g(circ(hx, hy, 11, "none", f'stroke="#c8c8d0" stroke-width="3"') + circ(hx + 24, hy - 2, 11, "none", f'stroke="#c8c8d0" stroke-width="3"'), x, y, s, flip)


def chair(x, y, s=1.0, col="#4a2e1c", flip=1):
    return g(rect(-40, -90, 80, 14, col, 5) + rect(-38, -76, 10, 76, col) + rect(28, -76, 10, 76, col) + rect(-42, -200, 12, 118, col, 5), x, y, s, flip)


def stick(x, y, s=1.0, flip=1):
    return g(line(0, 0, 8, -260, "#3a2a1c", 9) + rect(-8, -270, 26, 14, "#c8a050", 4), x, y, s, flip)


def trumpet(x, y, s=1.0, flip=1):
    return g(path("M0 0 L40 -14 L86 -34 L86 4 L40 8 Z", "#c89a46") + ell(88, -15, 8, 20, "#9a7230"), x, y, s, flip)


def starsky(seed, n=70, h=520, top="#0d1030", bot="#2a2c58"):
    r = R(seed)
    return vgrad(0, 0, W, h, top, bot) + "".join(circ(r.uniform(0, W), r.uniform(0, h - 60), r.uniform(1.2, 3), "#f4efe0", op(f"{r.uniform(.4, 1):.2f}")) for _ in range(n))


def sea(y, h=H, cols=("#2f78a8", "#1a4a78"), seed=3, foam=.5, calm=True):
    r = R(seed)
    b = vgrad(0, y, W, h - y, *cols)
    for i in range(26):
        yy = r.uniform(y + 8, h - 6)
        x = r.uniform(-40, W)
        L = r.uniform(40, 140) * (1 + (yy - y) / 200)
        b += path(f"M{x:.0f} {yy:.0f} q{L/4:.0f} {-6 if calm else -16} {L/2:.0f} 0 t{L/2:.0f} 0", "none", "#e8f2f8", 3, op(f"{foam * r.uniform(.4, 1):.2f}"))
    return b


def sail(x, y, s=1.0, col="#f2eee0"):
    return g(path("M0 0 L0 -150 L70 -10 Z", col) + path("M-6 0 L-6 -120 L-56 -6 Z", "#e2dccb") + path("M-50 0 L74 0 L56 16 L-34 16 Z", "#3a2a24") + line(0, 0, 0, -170, "#3a2a24", 4), x, y, s)


def boat(x, y, s=1.0, flip=1):
    return g(path("M-60 0 L60 0 L44 20 L-44 20 Z", "#6a3a2a") + line(0, 0, 0, -70, "#3a2a24", 4) + path("M0 -66 L34 -8 L0 -8 Z", "#e9e2d0"), x, y, s, flip)


def lighthouse(x, y, s=1.0, beam=False):
    b = path("M-30 0 L-18 -190 L18 -190 L30 0 Z", "#ece4d4") + rect(-26, -130, 52, 18, "#b8343a") + rect(-22, -60, 44, 18, "#b8343a") + rect(-24, -214, 48, 24, "#2a2430") + path("M-30 -214 L0 -250 L30 -214 Z", "#b8343a") + rect(-16, -208, 32, 14, "#ffd890")
    if beam:
        b += glow(0, -200, 200, "#ffe8a0", .6) + path("M0 -200 L1200 -300 L1200 -100 Z", "#ffe8a0", e=op(.18))
    return g(b, x, y, s)


def cypress(x, base, h, col="#2f4a34"):
    return path(f"M{x} {base} C{x-h*.16:.0f} {base-h*.4:.0f} {x-h*.1:.0f} {base-h*.8:.0f} {x} {base-h} C{x+h*.1:.0f} {base-h*.8:.0f} {x+h*.16:.0f} {base-h*.4:.0f} {x} {base} Z", col)


def dacha(x, y, s=1.0, lit=False, wall_="#e4d8b8", roof="#7a4a3a", veranda=True):
    b = rect(-250, -190, 500, 190, wall_) + path("M-280 -186 L-180 -290 L180 -290 L280 -186 Z", roof) + rect(-60, -330, 120, 46, wall_) + path("M-80 -326 L0 -372 L80 -326 Z", roof)
    for dx in (-200, -120, 60, 140, 200):
        b += rect(dx - 18, -160, 36, 76, "#ffcf7e" if lit else "#5a6a82") + line(dx, -160, dx, -84, wall_, 4)
    if veranda:
        b += rect(-96, -150, 150, 150, "#6a8a5a") + "".join(rect(-96 + i * 30, -150, 6, 150, "#3a5a3a") for i in range(6))
    b += rect(-80, -90, 40, 90, "#4a3024")
    return g(b, x, y, s)


def vine(seed, x0=0, x1=W, y0=0, y1=600):
    r = R(seed)
    b = ""
    for _ in range(90):
        b += ell(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(40, 80), r.uniform(26, 48), r.choice(["#3f5e34", "#56743c", "#34502c", "#6a8a44"]))
    for _ in range(14):
        x, y = r.uniform(x0 + 60, x1 - 60), r.uniform(y0 + 160, y1 - 40)
        b += line(x, y - 30, x, y, "#3a2a1c", 4) + "".join(circ(x + dx * 9 + (j % 2) * 4, y + j * 11, 11, "#2c1e3c") + circ(x + dx * 9 + (j % 2) * 4 - 3, y + j * 11 - 3, 3, "#6a5a88", op(.7)) for j, dx in enumerate((-1, 1, -1, 1, 0)))
    return b


def table_set(x, y, w=700):
    return table(x, y, w, 170, "#f2ede0")


def garnet_bracelet(x, y, s=1.0, rot=0):
    """The garnet bracelet seen from above: a thick gold band set with small old garnets, five big cabochons round a small green stone in the middle."""
    b = ell(0, 0, 150, 66, "none", f'stroke="#b8862e" stroke-width="30"') + ell(0, 0, 150, 66, "none", f'stroke="#e6b856" stroke-width="12" opacity=".8"')
    r = R(11)
    for i in range(34):
        a = i * 2 * math.pi / 34
        b += circ(150 * math.cos(a), 66 * math.sin(a), 8, "#7a1020") + circ(150 * math.cos(a) - 2, 66 * math.sin(a) - 2, 2.5, "#e86a7a", op(.8))
    for i in range(5):
        a = -math.pi / 2 + (i - 2) * .27
        cx, cy = 150 * math.cos(a), 66 * math.sin(a) - 4
        b += glow(cx, cy, 46, "#ff3a4a", .6) + circ(cx, cy, 17, "#8a0c20") + circ(cx - 4, cy - 5, 6, "#ff8a96", op(.85))
    b += circ(0, -66, 9, "#2e8a4a") + circ(-2, -68, 3, "#9af0b0", op(.8))
    return g(b, x, y, s, 1, f'transform="rotate({rot})"' if False else "")


def paper(x, y, w, h, rot=0, text=True, col="#f1ead6"):
    b = rect(0, 0, w, h, col, 3, 'stroke="#c8bc9c" stroke-width="2"')
    if text:
        b += "".join(line(12, 16 + i * 12, w - 12 - (i % 3) * 14, 16 + i * 12, "#5a4a3a", 2, op(.6)) for i in range(int((h - 20) / 12)))
    return f'<g transform="translate({x} {y}) rotate({rot})">{b}</g>'


def flowers(seed, x0, x1, y0, y1, n=60, cols=("#c8404c", "#e8a0c0", "#f4d870", "#a050a0", "#f0f0e8")):
    r = R(seed)
    return "".join(circ(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(7, 14), r.choice(cols)) for _ in range(n))


# ---------------------------------------------------------------- the pictures
def storm_coast():
    b = vgrad(0, 0, W, 560, "#2e343c", "#667078", "#98a0a4")
    r = R(1)
    b += "".join(ell(r.uniform(0, W), r.uniform(20, 300), r.uniform(120, 300), r.uniform(30, 70), r.choice(["#3a424a", "#4a525a", "#2a3038"]), op(.7)) for _ in range(14))
    b += sea(470, cols=("#42565e", "#1a2a34"), seed=2, foam=.9, calm=False)
    b += "".join(path(f"M{x} {y} q30 -34 60 0 q30 -34 60 0", "none", "#eef2f2", 6, op(.8)) for x, y in ((120, 560), (420, 640), (780, 600), (1100, 700), (1400, 590), (260, 760), (900, 800)))
    b += path("M980 500 C1180 470 1400 450 1600 420 L1600 900 L900 900 Z", "#3a3226") + path("M1000 540 C1200 500 1400 490 1600 470 L1600 520 C1300 540 1100 580 1000 600 Z", "#5a4a3a")
    b += "".join(g(rect(-60, -50, 120, 50, "#9a8a70") + path("M-70 -48 L0 -96 L70 -48 Z", "#6a3a30"), x, y, s) for x, y, s in ((1150, 660, 1.0), (1330, 620, .8), (1480, 600, .65)))
    b += "".join(tree(x, y, h, trunk="#201810", leaf=("#2a3a2a", "#344a30", "#1e2e1e"), seed=20 + i).replace("<ellipse", "<ellipse") for i, (x, y, h) in enumerate(((1060, 690, 220), (1250, 640, 190), (1540, 600, 160))))
    b += lighthouse(260, 560, 1.4, beam=True)
    b += g(boat(0, 0, 1, 1), 640, 650, 1.5) + "".join(line(640 + dx, 560, 640 + dx - 6, 650, "#c8d0d6", 2, op(.5)) for dx in range(-60, 100, 22))
    b += rect(0, 380, W, 140, "#e8ecee", 0, op(.18)) + rain(5, 220, .55, "#dfe8ee")
    return b


def september_calm():
    b = vgrad(0, 0, W, 540, "#7cbce6", "#cfe6f2", "#f4ecd4") + glow(1300, 120, 360, "#fff4c8", .5) + sea(430, 700, cols=("#3a86b6", "#2a6a9a"), seed=4)
    b += path("M0 560 C300 520 700 560 1000 540 C1300 520 1500 540 1600 530 L1600 900 L0 900 Z", "#9a8a52") + vgrad(0, 640, W, 260, "#7a9a4a", "#4a6a30") + tufts(7, 700, 880, 40, "#c8a850")
    b += dacha(1120, 720, 1.5, wall_="#ece0c0", roof="#8a5040") + tree(1480, 700, 300, seed=31, leaf=("#d8a830", "#c88a28", "#e8c040")) + tree(160, 740, 360, seed=32, leaf=("#c8982c", "#d8b040", "#b87a28"))
    b += "".join(line(x, 120, x, 500, "#3a2e24", 8) for x in (520, 880)) + "".join(path(f"M{a} {y} Q{(a+b_)/2} {y+34} {b_} {y}", "none", "#2a2420", 2) for a, b_ in ((520, 880), (880, 1300), (-100, 520)) for y in (170, 210, 250))
    b += "".join(g(path("M-10 0 q6 -12 12 0 q6 -12 12 0 L8 8 Z", "#1c1c20"), 540 + i * 36, 168 + (i % 2) * 40, .9) for i in range(7))
    b += "".join(path(f"M{x} {y} q8 -10 18 0 q-8 12 -18 0 Z", "#d8a02c", e=op(.9)) for x, y in ((300, 400), (420, 560), (700, 460), (240, 640), (980, 600), (640, 700)))
    b += vera(760, 880, 1.25, 1, arm=[(20, 70), (30, 60)], tilt=-3) + path("M0 880 C500 850 800 900 1100 860", "none", "#a89060", 4, op(.0))
    return b


def garden_flowers():
    b = vgrad(0, 0, W, 520, "#a8d0e8", "#f2e6c4") + sea(350, 520, cols=("#4a90b8", "#3a78a0"), seed=5) + hill(520, "#8a9a58", 41, 20) + vgrad(0, 500, W, 400, "#8a9a50", "#4a5a2c")
    b += "".join(rect(x, 480, 14, 130, "#e8e2d2") for x in range(0, W, 70)) + rect(0, 520, W, 14, "#e8e2d2") + rect(0, 570, W, 12, "#e8e2d2")
    r = R(42)
    for gx, col in ((200, "#c8404c"), (500, "#a050b0"), (860, "#e8a8c8"), (1200, "#f0c050"), (1500, "#e86a50")):
        b += ell(gx, 780, 200, 70, "#5a3a24") + "".join(line(gx + r.uniform(-180, 180), 780, gx + r.uniform(-180, 180), 640 + r.uniform(0, 60), "#3c5a2a", 5) for _ in range(12))
        b += "".join(circ(gx + r.uniform(-180, 180), 650 + r.uniform(-30, 70), r.uniform(18, 32), col) + circ(gx + r.uniform(-20, 20), 655 + r.uniform(-20, 40), 8, "#f4e8b0") for _ in range(10))
    b += vera(1000, 890, 1.55, 1, arm=[(50, 70), (96, 80)], arm2=[(30, 50), (60, 30)], tilt=-6) + g(ell(0, 0, 54, 20, "#b8864a") + path("M-54 0 L-44 -34 L44 -34 L54 0 Z", "#9a6a34") + path("M-40 -34 C-20 -80 20 -80 40 -34", "none", "#8a5a2a", 6) + circ(-10, -48, 10, "#c8404c") + circ(14, -50, 9, "#a050b0"), 1180, 840, 1.1)
    b += glow(1300, 80, 300, "#fff2c8", .45)
    return b


def sisters_meet():
    b = vgrad(0, 0, W, 560, "#9ccbe6", "#e6efe8") + hill(520, "#8a9a60", 51, 20) + vgrad(0, 540, W, 360, "#7a8a50", "#4a5a2c")
    b += path("M0 780 C400 740 900 740 1600 770 L1600 900 L0 900 Z", "#b8a888") + "".join(rect(x, 330, 50, 330, "#d8d0c0") + rect(x - 8, 320, 66, 20, "#c8c0b0") for x in (1330, 1520))
    b += rect(1380, 400, 140, 12, "#3a3a44", 3) + tree(120, 700, 420, seed=52, leaf=("#c8982c", "#d8b040", "#7a9a4a"))
    # the motor-carriage
    b += g(rect(-210, -150, 420, 110, "#223a5a", 26) + path("M-170 -150 L-120 -250 L120 -250 L170 -150 Z", "#223a5a") + rect(-100, -230, 90, 70, "#a8cce0", 6) + rect(10, -230, 90, 70, "#a8cce0", 6) + rect(-218, -120, 40, 70, "#17283e", 8) + circ(-210, -90, 16, "#ffe9a8")
           + "".join(circ(x, -34, 46, "#17121a") + circ(x, -34, 32, "#b8a888") + circ(x, -34, 8, "#17121a") for x in (-130, 130)) + rect(150, -178, 24, 24, GOLD, 4), 520, 790, 1.35, 1)
    b += g(man(0, 0, 1, 1, coat="#1c1c24", hair=DARK, style="short"), 820, 800, 1.15)
    b += vera(1060, 880, 1.5, 1, arm=[(40, 40), (70, 20)], tilt=-4) + anna(1190, 880, 1.5, -1, arm=[(40, 40), (70, 20)], tilt=6)
    b += "".join(path(f"M{x} {y} q8 -10 18 0 q-8 12 -18 0 Z", "#d8a02c", e=op(.9)) for x, y in ((300, 300), (700, 220), (980, 340), (1250, 250)))
    return b


def cliff_scene(bench=True):
    b = vgrad(0, 0, W, 420, "#7cbce6", "#cfe6f2") + glow(400, 80, 360, "#fff4c8", .4) + sea(380, 900, cols=("#2f7fb8", "#1a4f82"), seed=6)
    b += sail(560, 520, 1.2) + sail(640, 530, .9) + "".join(g(boat(0, 0, 1, 1), x, y, s) for x, y, s in ((300, 600, .5), (1180, 560, .4), (900, 640, .45)))
    b += path("M0 560 C300 540 700 560 900 620 L1000 900 L0 900 Z", "#8a7a5a") + path("M0 640 C400 630 800 680 1000 760 L1100 900 L0 900 Z", "#6a5a3c") + vgrad(0, 780, 1000, 120, "#6a8a44", "#3a5a2a")
    b += path("M1000 900 L900 620 L1600 680 L1600 900 Z", "#5a4a3a", e=op(.0)) + tufts(9, 760, 880, 26, "#b8a060", 1000)
    b += g(rect(-170, -70, 340, 18, "#5a3a24", 4) + rect(-160, -52, 14, 52, "#3a2a1c") + rect(146, -52, 14, 52, "#3a2a1c") + rect(-170, -140, 340, 14, "#5a3a24", 4) + rect(-150, -126, 10, 60, "#3a2a1c") + rect(140, -126, 10, 60, "#3a2a1c"), 520, 840, 1.5)
    b += vera(440, 842, 1.4, 1, sit=True, arm=[(30, 40), (60, 50)], arm2=[(10, 60), (30, 80)]) + anna(610, 842, 1.35, -1, sit=True, tilt=-6, arm=[(30, 40), (70, 20)])
    return b


def uchkosh_rock():
    b = vgrad(0, 0, W, 500, "#7fb8e8", "#dcecf4") + glow(1200, 100, 380, "#fff4c8", .5)
    b += sea(300, 600, cols=("#3a86b8", "#2a6aa0"), seed=7) + "".join(ell(x, y, rx, 40, "#f4f4f2", op(.95)) for x, y, rx in ((120, 600, 300), (480, 640, 340), (900, 610, 380), (1380, 640, 360), (700, 700, 420)))
    b += path("M0 640 C200 600 380 640 520 660 L560 900 L0 900 Z", "#8a8478", e=op(.9)) + "".join(rect(x, 700, 8, 12, "#c8c0a8") for x in (60, 120, 210)) + path("M520 780 C700 740 1000 760 1200 790 L1600 800 L1600 900 L480 900 Z", "#6a645a")
    b += path("M600 790 C800 770 1100 780 1400 800 L1600 900 L600 900 Z", "#8a8478") + path("M1380 900 L1480 560 L1600 520 L1600 900 Z", "#6a645a") + "".join(cypress(x, 560, h, "#3a5a3a") for x, h in ((100, 150), (200, 120)))
    b += anna(740, 860, 1.5, 1, arm=[(30, 50), (110, 20)], arm2=[(20, 50), (50, 20)], dress="#d8d0c0", tilt=-8) + g(man(0, 0, 1, -1, coat="#5a3a2a", hair=DARK, style="short", moust=DARK), 1060, 870, 1.45)
    b += horse(1330, 880, .95, -1, col="#5a3a24") + "".join(path(f"M{x} {y} q8 -10 18 0 q-8 12 -18 0 Z", "#2a2a30", e=op(.8)) for x, y in ((900, 200), (1000, 160), (420, 120)))
    return b


def notebook_terrace():
    b = vine(61, 0, W, 0, 520) + vgrad(0, 520, W, 380, "#9a9a82", "#6a6a58") + rect(0, 520, W, 12, "#6a6a58")
    b += "".join(rect(x, 0, 14, 530, "#d8d0b8") for x in (140, 560, 1000, 1440)) + glow(800, 360, 800, "#e8f4c0", .22)
    b += vera(640, 880, 1.6, 1, arm=[(40, 60), (90, 40)], arm2=[(20, 60), (60, 50)], tilt=-4) + anna(970, 880, 1.5, -1, arm=[(40, 50), (70, 10)], tilt=6)
    # the notebook with its golden filigree and chain
    b += g(rect(-60, -80, 120, 160, "#34508a", 8) + path("M-40 -60 q20 -20 40 0 t40 0 M-40 60 q20 20 40 0 t40 0 M-40 -60 L-40 60 M40 -60 L40 60", "none", "#d8b050", 4) + path("M0 -50 L0 50 M-26 0 L26 0", "none", "#d8b050", 6) + path("M60 -40 q70 10 60 90 q-30 40 -90 20", "none", "#e6c060", 3), 790, 560, 1.4, 1, 'transform-origin="0 0"')
    b += glow(790, 560, 200, "#fff0b0", .35)
    return b


def luka_fish():
    b = wall("#d8cfba", "#cdc2a8", "#6a5040", 660)
    b += window(1100, 100, 320, 380, ("#9cc8e8", "#e6f0f0"), rain=False, seed=71, curtain=None, garden=True) + rect(1200, 0, 8, 100, "#2a1a14")
    b += g(rect(-170, -70, 340, 70, "#e8e0cc", 8) + ell(0, -70, 170, 22, "#f2ecda") + path("M-140 -70 L-120 -240 L120 -240 L140 -70 Z", "#8a6a4a", e=op(.0)), 800, 780, 1.4)
    b += luka(560, 880, 1.7, 1, arm=[(70, 70), (130, 130)], arm2=[(60, 70), (126, 140)])
    # the white tub and the sea-cock in it
    b += g(path("M-120 0 L-100 -80 L100 -80 L120 0 Q0 24 -120 0 Z", "#f2f0ea") + ell(0, -80, 100, 20, "#8ab8d8") + rect(-120, -60, 20, 10, "#c8c4b8") + rect(100, -60, 20, 10, "#c8c4b8")
           + path("M-70 -88 C-40 -130 40 -140 84 -92 C60 -64 -40 -64 -70 -88 Z", "#e8a838") + path("M-60 -96 C-110 -140 -150 -110 -130 -80 Z M70 -96 C110 -150 150 -120 140 -84 Z", "#78c0e8") + path("M70 -98 L100 -110 L96 -88 Z", "#d8402c") + circ(70, -102, 4, INK), 780, 790, 1.5)
    b += vera(1010, 890, 1.55, -1, arm=[(30, 50), (60, 30)], tilt=4) + anna(1230, 890, 1.45, -1, arm=[(50, 30), (110, 10)], tilt=10)
    return b


def sofa(x, y, w=380, col="#5a2e34", flip=1):
    return g(rect(-w / 2, -150, w, 120, col, 22) + rect(-w / 2 - 22, -118, 52, 118, col, 18) + rect(w / 2 - 30, -118, 52, 118, col, 18) + rect(-w / 2 + 20, -60, w - 40, 56, "#6e3a40", 14), x, y, 1, flip)


def bed(x, y, s=1.0, quilt="#6a2c34", sheet="#e6dfcf", flip=1):
    return g(rect(-180, -120, 360, 34, "#4a2e1c", 6) + rect(-190, -190, 16, 190, "#4a2e1c") + rect(174, -150, 16, 150, "#4a2e1c") + rect(-170, -150, 340, 70, sheet, 14)
             + path("M-60 -140 C-20 -170 140 -170 170 -140 L170 -86 L-60 -86 Z", quilt) + ell(-120, -154, 52, 20, "#f4efe2"), x, y, s, flip)


def room(col="#8a8460", stripe="#7c7656", lit=False, night=False, win=True, seed=1, rugcol="#5a2a3c", curtain="#6a3040"):
    b = wall(col, stripe, "#3a251c", 640)
    if win:
        b += window(1090, 100, 300, 360, ("#0e1230", "#2a2c58") if night else ("#aebcc8", "#dce0dc"), rain=False, seed=seed, curtain=curtain, garden=not night)
    b += frame(160, 150, 210, 160, "#5a4a60") + frame(430, 170, 150, 120, "#4a5a50") + rug(760, 830, 700, rugcol)
    if lit:
        b += glow(800, 420, 620, "#ffc873", .35)
    return b


def dusk_sky(h=560):
    return vgrad(0, 0, W, h, "#6a78b0", "#e8a870", "#f6d890")


def landau(x, y, s=1.0, flip=1):
    b = rect(-200, -150, 400, 90, "#2a2430", 18) + path("M-150 -150 L-110 -250 L110 -250 L150 -150 Z", "#1c1822") + rect(-90, -230, 80, 70, "#e8d8b0", 6) + rect(10, -230, 80, 70, "#e8d8b0", 6)
    b += "".join(circ(cx, -46, 54, "#17121a") + circ(cx, -46, 40, "#7a5a34") + circ(cx, -46, 8, "#17121a") + "".join(line(cx, -46, cx + 40 * math.cos(a), -46 + 40 * math.sin(a), "#17121a", 3) for a in (0, 1, 2, 3, 4, 5)) for cx in (-120, 130))
    b += rect(-230, -200, 40, 50, "#3a2a1c", 6) + line(-230, -150, -300, -130, "#17121a", 6)
    return g(b, x, y, s, flip)


def guests_arrive():
    b = dusk_sky() + hill(540, "#7a6a64", 91, 18) + vgrad(0, 560, W, 340, "#7a8450", "#3e4a2a") + path("M0 800 C500 760 1000 760 1600 790 L1600 900 L0 900 Z", "#b8a07a")
    b += dacha(1330, 720, 1.2, lit=True, wall_="#eadcbc", roof="#8a5040") + tree(100, 720, 380, seed=92, leaf=("#c8982c", "#d8b040", "#7a9a4a"))
    b += horse(300, 800, 1.0, -1, col="#5a3a28") + line(400, 700, 540, 700, "#17121a", 8) + landau(700, 810, 1.05, 1)
    b += anosov(1000, 870, 1.5, -1, arm=[(30, 60), (60, 40)], arm2=[(10, 80), (20, 110)]) + trumpet(1062, 600, .9, -1) + stick(940, 876, 1.3)
    b += vera(1180, 880, 1.45, -1, arm=[(-20, 70), (-40, 70)], tilt=-5) + anna(840, 880, 1.45, 1, arm=[(30, 60), (60, 70)], tilt=5)
    b += ponam(560, 880, 1.4, 1, arm=[(10, 80), (20, 120)]) + bakht(450, 880, 1.45, 1, arm=[(10, 80), (20, 120)])
    return b


def shipka_bivouac():
    b = vgrad(0, 0, W, 600, "#10163a", "#2a3a6a", "#5a6a90") + "".join(circ(x, y, 2.4, "#f4efe0") for x, y in ((100, 60), (400, 140), (700, 80), (1000, 40), (1300, 120), (1500, 60), (240, 220), (860, 200)))
    b += path("M0 520 L260 300 L500 460 L800 260 L1100 440 L1400 280 L1600 380 L1600 900 L0 900 Z", "#c8d2e4") + path("M0 640 L300 480 L640 600 L1000 500 L1300 620 L1600 540 L1600 900 L0 900 Z", "#e8eef6") + vgrad(0, 700, W, 200, "#dfe6f2", "#9aa8c4")
    b += glow(760, 780, 480, "#ff9a3a", .55) + g(path("M-40 0 L0 -90 L40 0 Z", "#6a3a1c") + path("M-24 0 C-30 -40 -6 -60 0 -110 C14 -70 34 -50 24 0 Z", "#ffb040") + path("M-12 0 C-14 -26 0 -40 0 -64 C8 -40 18 -26 12 0 Z", "#ffe890"), 760, 800, 1.5)
    for i, (x, y, fl) in enumerate(((480, 850, 1), (600, 870, 1), (900, 860, -1), (1030, 880, -1), (1180, 850, -1))):
        b += man(x, y, 1.25, fl, coat="#5a5a58", hair="#2a2018", style="short", sit=(i % 2 == 0), arm=[(14, 50), (40, 70)])
    b += anosov(330, 880, 1.45, 1, coat="#3a4a6a", arm=[(14, 60), (50, 40)]) + g(line(0, 0, 0, -300, "#3a2a1c", 6) + path("M0 -300 L110 -276 L0 -250 Z", "#c8342c"), 1380, 800, 1.2)
    b += "".join(circ(x, y, 3, "#fff", op(.7)) for x, y in ((200, 300), (700, 420), (1200, 360), (900, 620), (300, 700), (1450, 700)))
    return b


def anosov_pugs():
    b = vgrad(0, 0, W, 520, "#9cc8e8", "#f2ecd2") + path("M0 560 L1600 560 L1600 900 L0 900 Z", "#b8a888") + vgrad(0, 640, W, 260, "#a8987a", "#7a6a50")
    for x, c, w in ((40, "#d8c8a0", 300), (360, "#c8b890", 340), (740, "#d8c0a4", 280)):
        b += rect(x, 180, w, 400, c) + rect(x - 10, 160, w + 20, 30, "#7a4a3a") + "".join(rect(x + 30 + i * 80, 240 + j * 120, 44, 70, "#5a6a82") for i in range(int((w - 40) // 80)) for j in range(3))
    b += rect(1090, 380, 260, 200, "#e8e2d2") + path("M1070 380 L1220 300 L1370 380 Z", "#9a3a34") + rect(1100, 420, 60, 160, "#c8a050") + "".join(rect(1110 + i * 20, 440, 8, 140, "#3a3a44") for i in range(3)) + rect(1320, 380, 14, 200, "#c8342c") + rect(1320, 380, 14, 40, "#fff")
    b += rect(1280, 460, 14, 120, "#3a3a44") + g(man(0, 0, 1, 1, coat="#3a4a3a", hair=DARK, style="short"), 1230, 600, .8)
    b += anosov(760, 880, 1.65, 1, arm=[(30, 60), (60, 40)], arm2=[(10, 80), (20, 110)]) + stick(900, 880, 1.55) + trumpet(660, 610, 1.0, -1) + pug(1060, 880, 1.7, 1) + pug(1190, 890, 1.6, 1)
    b += "".join(path(f"M{x} {y} q8 -10 18 0 q-8 12 -18 0 Z", "#d8a02c", e=op(.9)) for x, y in ((300, 700), (900, 500), (500, 820)))
    return b


def dinner_table():
    b = room("#7a5a48", "#6a4a3a", lit=True, night=True, seed=101, rugcol="#4a2230")
    b += glow(800, 420, 900, "#ffc873", .3)
    for x, f, fn, kw in ((300, 1, lyudmila, {}), (480, 1, anosov, {}), (1100, -1, nikolai, {}), (1300, -1, gustav, {})):
        b += fn(x, 770, 1.3, f, sit=True, **kw)
    b += vera(930, 770, 1.3, -1, sit=True) + anna(640, 770, 1.25, 1, sit=True)
    b += vasily(800, 880, 1.65, 1, arm=[(50, 40), (110, 10)], arm2=[(30, 60), (80, 50)], tilt=4)
    b += table(800, 640, 1100, 200, "#f0ece0") + "".join(plate(x, 650, c, .8) for x, c in ((300, "#b8602c"), (480, "#c89048"), (1100, "#b8602c"), (1300, "#c89048"), (930, "#a84a3a"), (640, "#b8602c")))
    b += candle(560, 625, 1.2) + candle(1040, 625, 1.2) + g(ell(0, 0, 14, 40, "#3a5a3a") + rect(-5, -70, 10, 40, "#3a5a3a"), 800, 630, 1.0)
    b += "".join(path(f"M{x} {y} c10 -24 -10 -34 4 -56", "none", "#e8d4a0", 3, op(.5)) for x, y in ((560, 560), (1040, 560)))
    return b


def dasha_study():
    b = room("#6a7a6a", "#5c6c5c", lit=True, win=False, rugcol="#4a3a4a") + rect(1080, 200, 260, 460, "#3a2a1c") + rect(1090, 210, 240, 450, "#d8b878") + glow(1210, 430, 320, "#ffe2a0", .5)
    b += g(rect(-230, 0, 460, 22, "#4a2e1c", 4) + rect(-210, 22, 24, 160, "#4a2e1c") + rect(186, 22, 24, 160, "#4a2e1c") + rect(-190, 22, 380, 50, "#3a2216"), 450, 640, 1.0) + lamp(540, 640, 1.0, "#2a6a3a")
    b += paper(330, 618, 90, 70, -4, True) + glow(540, 540, 360, "#ffc873", .3)
    b += vera(780, 880, 1.65, -1, arm=[(-20, 70), (-50, 50)], tilt=-4) + dasha(1030, 880, 1.5, -1, arm=[(-20, 80), (-60, 70)], arm2=[(-10, 90), (-70, 90)], tilt=8)
    b += g(rect(-34, -30, 68, 60, "#f6f2ea", 3) + rect(-34, -4, 68, 8, "#e8a0b8") + rect(-4, -30, 8, 60, "#e8a0b8"), 940, 760, 1.2)
    return b


def bracelet_box():
    b = vgrad(0, 0, W, H, "#1c1218", "#3a2028") + glow(800, 560, 900, "#ff4a5a", .18)
    b += rect(0, 700, W, 200, "#4a2e1c") + rect(0, 700, W, 10, "#6a4a2c") + lamp(1360, 700, 1.7, "#2a6a3a") + glow(900, 560, 700, "#ffc873", .25)
    b += g(path("M-300 0 L-340 -150 L340 -150 L300 0 Z", "#a82430") + rect(-300, -4, 600, 60, "#7a1620", 6) + path("M-340 -150 L-300 -250 L300 -250 L340 -150 Z", "#c8404c") + ell(0, -150, 340, 40, "#d85864", op(.0)) + path("M-320 -150 L320 -150 L290 -30 L-290 -30 Z", "#1a1216"), 800, 810, 1.0)
    b += ell(800, 700, 270, 54, "#1a1216") + g(garnet_bracelet(0, 0, 1.4), 800, 705, 1.0)
    b += paper(250, 650, 260, 150, -8, True) + paper(440, 720, 150, 110, 6, True)
    b += vera(300, 460, 1.0, 1, tilt=18, arm=[(60, 80), (120, 120)]) if False else ""
    b += g(vera(0, 0, 1, 1, tilt=22, arm=[(70, 90), (140, 150)]), 380, 640, 1.9).replace('<g ', '<g opacity=".95" ', 1) if False else ""
    b += vera(230, 880, 1.85, 1, tilt=22, arm=[(70, 100), (240, 120)], arm2=[(60, 90), (160, 130)])
    return b


def poker_win():
    b = room("#6a5a44", "#5c4c38", lit=True, win=False, rugcol="#3a2a2c") + glow(800, 520, 700, "#ffc873", .3)
    b += g(ell(0, 0, 400, 110, "#2c6a3c") + ell(0, 14, 400, 108, "#1c4a2a", op(.0)) + rect(-400, 0, 800, 24, "#4a2e1c") + rect(-380, 24, 24, 150, "#4a2e1c") + rect(356, 24, 24, 150, "#4a2e1c"), 800, 660, 1.0)
    b += ponam(800, 900, 1.45, 1, sit=True, arm=[(30, 60), (80, 60)], arm2=[(20, 60), (60, 70)]) + anna(500, 900, 1.3, 1, sit=True, tilt=8) + vasily(1100, 900, 1.4, -1, sit=True) + nikolai(1280, 900, 1.4, -1, sit=True)
    b += ell(800, 640, 400, 100, "#2c6a3c") + rect(400, 640, 800, 24, "#4a2e1c")
    for k in range(9):
        b += ell(760 + (k % 3) * 38, 640 - (k // 3) * 8, 26, 9, ["#efe6cc", "#c8342c", "#2a4a8a"][k % 3]) + ell(720 + (k % 3) * 38, 640 - (k // 3) * 8, 26, 9, "#efe6cc")
    b += "".join(ell(x, 650, 20, 7, "#efe6cc") for x in (520, 560, 1080, 1160)) + "".join(paper(x, 612, 36, 24, r, False, "#f6f2e8") for x, r in ((920, 8), (980, -6), (620, 4)))
    b += lamp(800, 560, .8, "#e0a04a", halo=False) + vera(1330, 880, 1.45, -1, arm=[(-10, 60), (-30, 70)])
    return b


def anna_hussar():
    b = room("#7a4a5a", "#6a3c4c", lit=True, night=True, seed=111, rugcol="#3a2a3c", curtain="#4a2a40")
    b += piano(1260, 800, 1.5) + candle(1230, 560, 1.0) + jenny(1090, 900, 1.45, 1, sit=True, arm=[(70, 60), (130, 60)]) + vasyuchok_stub(1390, 900) if False else ""
    b += piano(1280, 800, 1.45) + candle(1250, 540, 1.0) + jenny(1110, 900, 1.4, 1, sit=True, seat="#3a2014", arm=[(60, 60), (110, 60)])
    b += sofa(520, 790, 520, "#4a2a3a") + anna(430, 870, 1.55, 1, sit=True, tilt=-6, arm=[(30, 50), (70, 40)]) + bakht(650, 880, 1.55, -1, sit=True, arm=[(40, 50), (80, 40)], arm2=[(30, 70), (60, 80)])
    b += vera(900, 880, 1.5, -1, arm=[(-20, 70), (-30, 80)], tilt=4)
    b += "".join(path(f"M{x} {y} c8 -20 24 -14 24 6 c0 14 -14 14 -14 6", "none", "#e8d4a0", 3, op(.6)) for x, y in ((1040, 380), (1000, 330), (1100, 290), (960, 260)))
    return b


def album():
    b = room("#6a5a44", "#5c4c38", lit=True, win=False, rugcol="#3a2a2c") + glow(800, 520, 700, "#ffc873", .3)
    b += ell(800, 660, 460, 100, "#4a2e1c") + rect(340, 660, 920, 20, "#3a2216") + rect(420, 680, 24, 140, "#3a2216") + rect(1156, 680, 24, 140, "#3a2216")
    b += g(path("M-170 0 L0 -26 L170 0 L170 -150 L0 -176 L-170 -150 Z", "#efe6d2") + line(0, -176, 0, -26, "#a89878", 3) + "".join(line(-150, -130 + i * 24, -20, -150 + i * 24 + 10, "#6a5a48", 2) for i in range(4)) + circ(-70, -90, 22, "none", 'stroke="#3a2a1c" stroke-width="3"') + circ(80, -90, 26, "none", 'stroke="#3a2a1c" stroke-width="3"') + path("M50 -90 l30 -10 l-4 30", "none", "#3a2a1c", 3), 800, 640, 1.2)
    b += vasily(790, 900, 1.6, 1, sit=True, arm=[(40, 60), (110, 40)], arm2=[(30, 70), (90, 50)], tilt=6) + anosov(540, 900, 1.5, 1, sit=True, arm=[(40, 60), (90, 50)]) + lyudmila(1060, 900, 1.45, -1, sit=True, arm=[(-30, 60), (-60, 50)])
    b += nikolai(1230, 900, 1.5, -1, arm=[(-20, 60), (-40, 70)], tilt=-4) + lamp(800, 560, .9, "#e0a04a", halo=False)
    return b


def album_telegraphist():
    b = vgrad(0, 0, W, H, "#4a3a2c", "#2a1e18") + glow(800, 450, 900, "#ffc873", .3)
    b += rect(60, 80, 1480, 740, "#e9dfc4", 12) + rect(800, 80, 6, 740, "#b8a888") + rect(60, 80, 740, 740, "#efe6d2", 12, op(.0))
    ink = "#2a2018"
    # page 1: the little girl Lima, the cadet and the foot; page 2: the doves and the letter, the pierced heart, the telegraphist
    b += g(circ(0, 0, 30, "none", f'stroke="{ink}" stroke-width="5"') + path("M0 30 L-40 140 L40 140 Z", "none", ink, 5) + line(-14, 140, -20, 200, ink, 5) + line(14, 140, 22, 200, ink, 5) + line(-30, 70, -80, 60, ink, 5) + line(30, 70, 80, 60, ink, 5) + circ(-9, -4, 3, ink) + circ(9, -4, 3, ink), 230, 240, 1.4)
    b += g(path("M0 0 C30 -10 70 -10 90 10 L70 40 C50 30 20 30 0 40 Z", "none", ink, 5) + "".join(line(18 + i * 16, 30, 22 + i * 16, 52, ink, 4) for i in range(4)), 500, 400, 1.5) + g(circ(0, 0, 18, "none", f'stroke="{ink}" stroke-width="5"') + path("M0 18 L0 90 M0 40 L-30 70 M0 40 L30 20 M0 90 L-18 150 M0 90 L18 150", "none", ink, 5), 360, 520, 1.5)
    b += path("M180 640 L330 600 L330 720 L180 760 Z", "none", "#8a3a3a", 4) + g(path("M0 0 C0 -30 50 -30 50 0 C50 20 0 50 0 70 C0 50 -50 20 -50 0 C-50 -30 0 -30 0 0 Z", "#d8403c") + line(-70, 20, 70, -20, ink, 5) + path("M70 -20 l-16 -4 l8 -14 Z", ink), 1000, 260, 1.8)
    b += g(path("M-30 0 C-40 -26 -10 -34 0 -14 C10 -34 40 -26 30 0 L0 22 Z", "#c8c0b8") + circ(-26, -40, 18, "#c8c0b8") + circ(30, -40, 18, "#c8c0b8"), 1300, 200, 1.6)
    b += g(circ(0, 0, 28, "none", f'stroke="{ink}" stroke-width="5"') + path("M0 28 L-30 140 L30 140 Z", "none", ink, 5) + line(-10, 140, -12, 200, ink, 5) + line(10, 140, 12, 200, ink, 5) + circ(-8, -4, 3, ink) + circ(8, -4, 3, ink) + rect(-30, -50, 60, 14, "#2a2018", 3) + path("M-34 70 q-40 -10 -60 -40 M34 70 l60 10", "none", ink, 5), 1000, 480, 1.4)
    b += g(path("M0 0 C0 -18 30 -18 30 0 C30 14 0 34 0 46 C0 34 -30 14 -30 0 C-30 -18 0 -18 0 0 Z", "none", "#8a3a3a", 4) + line(-60, 10, 60, -10, "#8a3a3a", 4), 1300, 560, 1.4)
    b += g(path("M-60 0 L60 0 L40 120 L-40 120 Z", "none", ink, 5) + line(-16, 20, -16, 60, ink, 5) + line(16, 20, 16, 60, ink, 5) + path("M-60 0 q60 -50 120 0", "none", ink, 5), 1100, 600, 1.0)
    b += g(path("M0 0 L30 -40 L60 0", "none", ink, 4), 1250, 700, 1.0) + "".join(circ(x, y, 5, "#2a2018", op(.6)) for x, y in ((1400, 640), (1420, 680), (1380, 700)))
    b += g(rect(-60, -60, 120, 120, "#f4ecd8", 4, 'transform="rotate(8)"'), 1380, 240, 1.0, 1, "") if False else ""
    return b


def terrace_night():
    b = starsky(121, 90, 640, "#0a0e2c", "#2a2c58") + path("M0 640 L1600 640 L1600 900 L0 900 Z", "#2a2630") + vgrad(0, 640, W, 260, "#3a3238", "#17121a")
    b += "".join(rect(x, 0, 14, 650, "#16221a") for x in (60, 480, 900, 1320, 1540)) + "".join(ell(x, 60 + (x % 3) * 20, 130, 80, "#16301e") for x in (130, 400, 680, 960, 1240, 1500))
    b += g(path("M0 0 L1200 -300 L1200 -100 Z", "#d8e8f8", e=op(.1)) + circ(0, 0, 4, "#fff"), 0, 280, 1.0) + g(table(0, 0, 700, 160, "#f2ede0"), 800, 640, 1.0)
    b += g(ell(0, 0, 14, 44, "#6a1028") + rect(-5, -72, 10, 36, "#6a1028"), 730, 640, 1.1) + g(ell(0, 0, 12, 22, "#e8f0f8", op(.8)) + path("M-10 0 L10 0 L5 -24 L-5 -24 Z", "#e8f0f8", e=op(.6)), 860, 620, 1.2)
    b += candle(620, 630, 1.4) + candle(980, 630, 1.4)
    b += anosov(800, 880, 1.6, 1, sit=True, coat="#4a4a58", arm=[(40, 60), (90, 50)], arm2=[(20, 80), (40, 110)]) + vera(540, 880, 1.45, 1, sit=True, tilt=-4) + anna(1070, 880, 1.4, -1, sit=True, tilt=4)
    b += "".join(path(f"M{x} {y} q10 -8 20 0 q-10 10 -20 0 Z", "#e8dcc0", e=op(.8)) for x, y in ((600, 500), (700, 440), (960, 480), (1050, 400), (860, 360)))
    b += g(rect(0, 0, 10, 190, "#2a2a30") + rect(-4, 190, 18, 8, "#c8342c"), 1480, 650, 1.0) if False else ""
    return b


def bucharest_soldiers():
    b = vgrad(0, 0, W, 560, "#e8c890", "#f4e4b8", "#f8f0d8") + rect(0, 560, W, 340, "#b89868") + vgrad(0, 640, W, 260, "#a88860", "#6a5238")
    b += "".join(rect(x, 200, w, 380, c) + path(f"M{x-20} 200 L{x+w/2} 120 L{x+w+20} 200 Z", "#a85a3a") + rect(x + 30, 300, 50, 80, "#5a4a3a") + rect(x + w - 90, 300, 50, 80, "#5a4a3a") for x, w, c in ((40, 330, "#f0e4c8"), (1150, 380, "#e8d8b8")))
    b += rect(430, 340, 300, 240, "#eadcbc") + path("M410 340 L580 250 L750 340 Z", "#a85a3a") + "".join(rect(x, 400, 50, 70, "#7a8aa0") for x in (470, 640))
    b += "".join(ell(x, y, 26, 18, c) for x, y, c in ((120, 760, "#c8404c"), (170, 790, "#e8a0b8"), (1450, 740, "#c8404c"), (1500, 780, "#c8404c")))
    b += man(430, 880, 1.45, 1, coat="#5a5a52", hair="#2a2018", style="short", arm=[(40, 60), (100, 70)]) + man(1020, 880, 1.45, -1, coat="#5a5a52", hair="#4a3a28", style="short", moust="#4a3a28", arm=[(-40, 60), (-100, 70)])
    b += g(rect(-26, -90, 52, 80, "#cfe6ee", 10) + rect(-14, -110, 28, 24, "#e8c860", 4) + ell(0, -40, 20, 34, "#e8788c", op(.55)) + glow(0, -50, 90, "#ff8aa0", .4), 726, 700, 2.2)
    b += anosov(740, 890, 1.55, 1, coat="#3a4a6a", wide=1, arm=[(40, 70), (120, 40)]) if False else ""
    b += g(man(0, 0, 1, 1, coat="#3a4a6a", hair="#2a2018", style="short", moust="#2a2018", arm=[(40, 70), (110, 50)]), 900, 890, 1.6)
    b += "".join(path(f"M{x} {y} q8 -10 18 0 q-8 12 -18 0 Z", "#e8788c", e=op(.8)) for x, y in ((660, 520), (780, 470), (860, 560), (600, 600), (980, 520)))
    return b


def bulgarian_girl():
    b = wall("#d8c8a4", "#c8b890", "#8a6a48", 660) + rect(300, 140, 760, 520, "#6a4a30") + vgrad(320, 160, 720, 480, "#f8e4a8", "#f4d890") + rect(666, 160, 10, 480, "#6a4a30") + rect(320, 360, 720, 10, "#6a4a30") + glow(700, 400, 600, "#ffe8a8", .35)
    b += rect(300, 640, 780, 26, "#7a5a3a") + g(rect(-70, -60, 140, 60, "#3a2a1c", 6) + "".join(line(x, -60, x, 0, "#c8a050", 3) for x in range(-60, 70, 20)), 580, 640, 1.2)
    b += g(path("M-60 0 C-80 -70 -50 -150 -10 -160 L10 -160 C50 -150 80 -70 60 0 Z", "#d2ecf2", e=op(.8)) + ell(0, -170, 18, 6, "#bcdce6") + ell(0, -40, 40, 30, "#8ac0d8", op(.5)) + path("M-30 -80 q14 -14 28 0 q-14 8 -28 0 Z", "#f0a030") + path("M10 -50 q14 -14 28 0 q-14 8 -28 0 Z", "#f08a28"), 580, 530, 1.6) + g(ell(0, 0, 18, 14, "#f2d030") + circ(14, -10, 9, "#f2d030") + path("M22 -10 L32 -8 L22 -5 Z", "#e88a28"), 580, 410, 1.3)
    b += woman(1180, 890, 1.6, -1, dress="#b84a3c", hair="#3a2418", style="long", arm=[(-30, 60), (-60, 40)]) + man(1380, 890, 1.55, -1, coat="#3a4a6a", hair="#2a2018", style="short", moust="#2a2018", arm=[(-30, 60), (-60, 50)])
    b += "".join(path(f"M{x} {y} q8 -10 18 0 q-8 12 -18 0 Z", "#e8788c", e=op(.8)) for x, y in ((960, 250), (1000, 300), (900, 320)))
    return b


def night_path(close=False):
    b = starsky(131, 90, 640, "#080a24", "#222a52") + path("M0 600 C400 580 1100 600 1600 580 L1600 900 L0 900 Z", "#1a1c24") + path("M0 660 C500 640 1100 650 1600 640 L1600 900 L0 900 Z", "#2a2a2c") + path("M700 640 L900 640 L1400 900 L100 900 Z", "#3a3630", e=op(.7))
    b += "".join(tree(x, 660, h, trunk="#0c0a0c", leaf=("#101a14", "#16241a", "#0c140e"), seed=130 + i) for i, (x, h) in enumerate(((80, 360), (300, 280), (1380, 340), (1520, 280))))
    b += g(lighthouse(0, 0, 1, beam=True), 1280, 620, .5) if not close else ""
    b += glow(1000, 780, 560, "#ffd890", .35) + g(rect(-4, 0, 8, 90, "#2a2a30") + rect(-16, -34, 32, 38, "#ffd890") + rect(-20, -40, 40, 8, "#2a2a30"), 920, 780, 1.0)
    if not close:
        b += anna(340, 740, .75, 1, dress="#b24c5c", arm=[(20, 60), (50, 50)]) + bakht(430, 744, .75, 1, arm=[(20, 70), (40, 80)])
        b += anosov(920, 890, 1.6, 1, coat="#4a4a58", arm=[(40, 60), (90, 50)], arm2=[(20, 80), (30, 110)]) + vera(1100, 890, 1.55, 1, tilt=-2, arm=[(10, 70), (-20, 80)]) + trumpet(840, 640, 1.0, -1) if False else ""
        b += anosov(860, 890, 1.65, 1, coat="#4a4a58", arm=[(40, 60), (80, 60)], arm2=[(20, 80), (30, 110)]) + stick(960, 890, 1.5) + vera(1050, 890, 1.55, 1, tilt=-3, arm=[(-30, 60), (-50, 70)])
    return b


def anosov_marriage():
    b = room("#9a8a64", "#8a7a56", lit=True, win=False, rugcol="#6a3a3c") + glow(900, 440, 640, "#ffc873", .3)
    b += rect(1200, 180, 220, 460, "#4a3022") + rect(1212, 192, 196, 446, "#a88a5c")
    b += g(rect(-150, 0, 300, 20, "#4a2e1c", 4) + rect(-130, 20, 20, 120, "#4a2e1c") + rect(110, 20, 20, 120, "#4a2e1c"), 700, 650, 1.0) + g(rect(-40, -30, 80, 30, "#fff", 2) + cup(0, -4, 1.1) , 640, 650, 1.0) + samovar(780, 650, .9)
    b += woman(500, 900, 1.6, 1, dress="#e8e0d0", hair="#c8a468", style="long", sit=True, arm=[(30, 50), (70, 40)], tilt=-8) + g(path("M-20 0 q20 -14 40 0", "none", "#6a4a2a", 4), 585, 285, 1.0)
    b += man(800, 900, 1.65, -1, coat="#3a4a6a", hair="#2a2018", style="short", moust="#2a2018", sit=True, arm=[(-40, 60), (-90, 50)])
    b += lyudmila(1310, 890, 1.3, -1, dress="#5a3a4a", tilt=-14, arm=[(-30, 60), (-50, 50)]) + man(1120, 890, 1.35, -1, coat="#5a4a3a", hair="#8a8a86", style="bald", tilt=-12, arm=[(-30, 60), (-60, 60)])
    b += "".join(path(f"M{x} {y} c8 -20 24 -14 24 6 c0 14 -14 14 -14 6", "none", "#c8404c", 4, op(.7)) for x, y in ((600, 220), (680, 250), (620, 300)))
    return b


def lanterns_ahead():
    b = starsky(141, 100, 640, "#080a24", "#222a52") + circ(1300, 140, 46, "#f4ecd0") + circ(1322, 130, 42, "#0e1232") + glow(1300, 140, 220, "#f4ecd0", .25)
    b += path("M0 560 C500 540 1100 550 1600 530 L1600 900 L0 900 Z", "#14161c") + path("M300 900 L760 560 L900 560 L1500 900 Z", "#2e2c2c", e=op(.8))
    b += "".join(glow(x, 580, 160, "#ffd890", .8) + circ(x, 580, 9, "#fff2c0") for x in (800, 880)) + "".join(tree(x, 600, h, trunk="#0c0a0c", leaf=("#101a14", "#16241a", "#0c140e"), seed=140 + i) for i, (x, h) in enumerate(((60, 380), (260, 300), (1420, 360))))
    b += anosov(660, 900, 2.0, 1, coat="#4a4a58", arm=[(40, 60), (90, 40)], arm2=[(20, 80), (30, 110)]) + stick(790, 900, 1.9) + vera(980, 900, 1.95, 1, tilt=-3, arm=[(-30, 60), (-50, 70)])
    return b


def colonels_wife():
    b = room("#a8987a", "#9a8a6c", lit=True, win=False, rugcol="#5a3a3c") + glow(800, 120, 700, "#ffe2a0", .45)
    b += g(line(0, -120, 0, 0, "#6a5a3a", 4) + ell(0, 0, 80, 14, "#c8a850") + "".join(line(x, 0, x * 1.2, 40, "#c8a850", 4) + circ(x * 1.2, 50, 8, "#ffe2a0") for x in (-70, -35, 0, 35, 70)), 800, 120, 1.4)
    b += "".join(g(man(0, 0, 1, 1, coat="#2a3a5a", hair="#6a4a2a", style="short"), x, 780, .55) + g(woman(0, 0, 1, -1, dress=c, hair="#c8a468", style="bun"), x + 80, 780, .55, -1) for x, c in ((140, "#8a5a8a"), (320, "#5a8a8a"), (1280, "#a85a5a")))
    b += woman(780, 900, 1.65, 1, dress="#2f6a52", hair="#c0501c", style="bun", wide=.9, arm=[(60, 40), (130, 20)], arm2=[(10, 60), (20, 100)])
    b += g(path("M0 0 L-40 -50 L40 -50 Z", "#d8402c", e=op(.0)) + path("M-6 0 L-46 -70 M-6 0 L-20 -76 M-6 0 L10 -76 M-6 0 L36 -66", "none", "#f2e8d0", 5) + path("M-46 -70 Q-8 -92 36 -66", "#f2e8d0", "#f2e8d0", 3), 930, 640, 1.3)
    b += man(1060, 900, 1.2, -1, coat="#2a3a5a", hair="#e0c880", style="short", tilt=-14, arm=[(-50, 70), (-100, 60)], wide=.8) + g(paper(0, 0, 40, 30, 0, False, "#fff"), 960, 700, 1.0)
    b += ponam(1420, 900, 1.35, -1, coat="#3a4a2a", arm=[(-10, 80), (-20, 110)])
    return b


def railway_ensign():
    b = starsky(151, 80, 560, "#080a24", "#1e2850") + path("M0 540 C600 520 1200 530 1600 520 L1600 900 L0 900 Z", "#1a1c1c") + path("M0 720 L1600 700 L1600 900 L0 900 Z", "#3a3630")
    b += "".join(rect(x, 690, 16, 90, "#2a2420") for x in range(40, 1600, 90)) + rect(0, 730, W, 10, "#8a8a92") + rect(0, 780, W, 10, "#8a8a92")
    b += g(rect(-200, -210, 400, 210, "#17171c", 14) + circ(-120, -110, 120, "#26262c") + rect(-170, -300, 50, 100, "#17171c") + path("M-190 -300 L-100 -300 L-120 -340 L-170 -340 Z", "#17171c") + circ(-206, -120, 46, "#fff2c0") + circ(110, 0, 60, "#2a2a30") + circ(-40, 0, 60, "#2a2a30") + rect(-210, 0, 420, 14, "#3a3a40"), 1260, 780, 1.1)
    b += glow(1054, 664, 520, "#fff2c0", .65) + path("M1040 664 L400 560 L400 770 Z", "#fff2c0", e=op(.16)) + "".join(ell(1260 + k * 60, 380 - k * 40, 70 + k * 12, 40, "#e8e8ee", op(.35)) for k in range(4))
    b += man(780, 760, 1.2, -1, coat="#2a3a5a", hair="#e0c880", style="short", arm=[(-20, -30), (-40, -100)], arm2=[(10, -20), (20, -90)], tilt=-12, wide=.75)
    b += "".join(g(man(0, 0, 1, -1, coat="#2a3a5a", hair="#3a2a1c", style="short"), x, 830, .9, -1) for x in (240,)) + g(woman(0, 0, 1, -1, dress="#a8486a", hair="#6a4a2a", style="bun"), 120, 840, .9) + g(woman(0, 0, 1, 1, dress="#5a7a9a", hair="#3a2a1c", style="bun", tilt=-6), 420, 840, .9)
    b += "".join(g(rect(-3, 0, 6, 46, "#2a2a30") + rect(-12, -22, 24, 26, "#ffd890") + glow(0, -8, 60, "#ffd890", .6), x, 700, 1.0) for x in (180, 330))
    return b


def captain_vishnyakov():
    b = vgrad(0, 0, W, 560, "#6a5a7a", "#d88a6a", "#f0c890") + hill(520, "#4a4a5a", 161, 14) + rect(0, 580, W, 320, "#6a5e56") + rect(0, 580, W, 14, "#8a7e72")
    b += g(rect(-420, -330, 840, 330, "#2a4a3a", 10) + rect(-420, -60, 840, 14, "#17121a") + "".join(rect(x, -270, 150, 120, "#e8c07a") + rect(x + 8, -262, 134, 104, "#f4d890") for x in (-380, -190, 0, 190)) + "".join(circ(x, 20, 38, "#17121a") + circ(x, 20, 12, "#6a5a4a") for x in (-300, -120, 120, 300)), 760, 700, 1.1)
    b += g(man(0, 0, 1, -1, coat="#4a5a3a", hair="#3a2a1c", style="short", moust="#3a2a1c", tilt=8, arm=[(-30, 60), (-60, 30)]), 576, 700, .72)
    b += g(rect(-40, -10, 80, 10, "#2a4a3a", 0, op(.0)), 0, 0, 1) + lt_woman_pair()
    return b


def lt_woman_pair():
    return woman(1260, 910, 1.55, -1, dress="#c87a98", hair="#6a4a2a", style="bun", tilt=-10, arm=[(-50, 50), (-110, 40)], arm2=[(-60, 60), (-100, 70)]) + man(1090, 910, 1.55, 1, coat="#2a3a5a", hair="#3a2a1c", style="short", moust="#3a2a1c", tilt=8, arm=[(60, 50), (90, 40)]) + "".join(path(f"M{x} {y} c8 -20 24 -14 24 6 c0 14 -14 14 -14 6", "none", "#c8404c", 4, op(.6)) for x, y in ((1190, 440), (1230, 400)))


def greatcoat_rain():
    b = vgrad(0, 0, W, 560, "#2a3038", "#4a5258", "#6a7278") + hill(540, "#2a3028", 171, 16) + vgrad(0, 540, W, 360, "#4a4234", "#1e1a14")
    b += "".join(g(path("M-110 0 L0 -140 L110 0 Z", "#6a6a58") + path("M-30 0 L0 -60 L30 0 Z", "#2a2a24"), x, y, s) for x, y, s in ((200, 640, 1.2), (500, 620, .9), (1450, 640, 1.1)))
    b += glow(1000, 760, 420, "#ffb050", .5) + g(rect(-3, 0, 6, 60, "#2a2a30") + rect(-14, -28, 28, 32, "#ffd890"), 1000, 760, 1.4)
    b += man(780, 900, 1.45, 1, coat="#2a2a26", hair="#8a8a86", style="short", sit=True, tilt=10, arm=[(20, 60), (50, 40)]) + man(930, 900, 1.65, -1, coat="#5a5a48", hair="#2a2018", style="short", moust="#2a2018", tilt=8, arm=[(-40, 40), (-80, 60)], arm2=[(-30, 50), (-70, 80)])
    b += g(path("M-60 0 C-70 -60 -40 -100 0 -110 C40 -100 70 -60 60 0 Z", "#6a6a58"), 760, 790, 1.3) + "".join(circ(x, y, 3, "#2a2420", op(.5)) for x, y in ((300, 840), (600, 860), (1200, 850), (1400, 880)))
    b += rain(172, 320, .6, "#cfd8e0")
    return b


def vera_tells():
    b = starsky(181, 90, 640, "#080a24", "#222a52") + circ(1380, 150, 46, "#f4ecd0") + glow(1380, 150, 240, "#f4ecd0", .25) + path("M0 600 C400 580 1100 600 1600 580 L1600 900 L0 900 Z", "#1a1c24") + path("M0 660 L1600 650 L1600 900 L0 900 Z", "#2a2a2c")
    b += "".join(tree(x, 670, h, trunk="#0c0a0c", leaf=("#101a14", "#16241a", "#0c140e"), seed=180 + i) for i, (x, h) in enumerate(((120, 400), (1500, 380))))
    b += anosov(560, 900, 1.9, 1, coat="#4a4a58", arm=[(40, 60), (90, 20)], arm2=[(20, 80), (30, 110)], tilt=6) + trumpet(660, 660, 1.2, 1) + stick(430, 900, 1.8) + vera(1000, 900, 1.85, -1, arm=[(-60, 60), (-130, 40)], arm2=[(-10, 80), (-20, 110)], tilt=3)
    b += "".join(path(f"M{x} {y} q10 -8 20 0 q-10 10 -20 0 Z", "#e8dcc0", e=op(.7)) for x, y in ((820, 520), (900, 470), (760, 560)))
    return b


def headlights_farewell():
    b = starsky(191, 80, 600, "#080a24", "#222a52") + path("M0 600 C400 580 1100 590 1600 570 L1600 900 L0 900 Z", "#14161c") + path("M0 720 L1600 700 L1600 900 L0 900 Z", "#2e2c2a")
    b += g(rect(-210, -150, 420, 110, "#223a5a", 26) + path("M-160 -150 L-110 -240 L130 -240 L170 -150 Z", "#223a5a") + circ(214, -100, 30, "#fffbe8") + circ(-214, -100, 30, "#fffbe8") + "".join(circ(x, -34, 46, "#17121a") + circ(x, -34, 30, "#7a6a52") for x in (-130, 130)), 1380, 790, 1.2, -1)
    b += glow(1130, 690, 520, "#fffbe8", .6) + path("M1130 690 L200 600 L200 860 Z", "#fffbe8", e=op(.16))
    b += landau(260, 700, .7, 1) + glow(90, 640, 120, "#ffd890", .7) + g(gustav(0, 0, 1, -1, coat="#3a4a48"), 1380, 720, 1.0) + g(anna(0, 0, 1, -1, dress="#b24c5c"), 1250, 740, .9, -1) if False else ""
    b += landau(240, 760, .75, 1) + glow(70, 690, 110, "#ffd890", .7)
    b += anosov(700, 900, 1.8, 1, coat="#4a4a58", arm=[(40, 60), (90, 50)]) + stick(830, 900, 1.7) + vera(900, 900, 1.8, -1, tilt=4, arm=[(-30, 60), (-50, 70)])
    b += g(gustav(0, 0, 1, -1, coat="#3a4a48", sit=True, arm=[(-30, 60), (-60, 40)]), 1230, 780, 1.2, -1) + g(anna(0, 0, 1, -1, dress="#b24c5c", sit=True), 1330, 760, 1.15, -1)
    return b


def palm(x, y, s=1.0):
    b = rect(-12, -200, 24, 200, "#4a3a24") + "".join(path(f"M0 -200 C{dx * .5:.0f} {-300 + dy} {dx:.0f} {-290 + dy} {dx * 1.2:.0f} {-190}", "none", "#3a6a3a", 22) for dx, dy in ((-260, 40), (-180, -30), (-60, -60), (60, -60), (180, -30), (260, 40)))
    return g(b, x, y, s) + g(rect(-60, -20, 120, 20, "#a85a3a", 4), x, y, s)


def family_council():
    b = room("#8a8460", "#7c7656", lit=True, night=True, seed=201, rugcol="#5a2a3c") + glow(800, 520, 700, "#ffc873", .3)
    b += palm(300, 700, 1.5) + sofa(380, 790, 420, "#5a2a3c") + g(table(0, 0, 420, 160, "#2c6a3c"), 900, 640, 1.0) + lamp(900, 640, .9, "#e0a04a", halo=False)
    b += vera(350, 880, 1.55, 1, sit=True, tilt=-6, arm=[(30, 50), (60, 60)])
    b += vasily(900, 900, 1.6, 1, sit=True, tilt=12, arm=[(40, 60), (70, 80)], arm2=[(30, 70), (70, 90)])
    b += nikolai(1300, 900, 1.65, -1, arm=[(-70, 20), (-140, 70)], arm2=[(-20, 70), (-30, 100)], tilt=-4)
    b += "".join(path(f"M{x} {y} l60 -20", "none", "#e8d4a0", 3, op(.6)) for x, y in ((1050, 520), (1070, 570)))
    return b


def gendarme_finger():
    b = room("#8a8460", "#7c7656", lit=True, night=True, seed=211, rugcol="#5a2a3c") + glow(800, 520, 700, "#ffc873", .3)
    b += nikolai(820, 920, 2.25, 1, arm=[(90, -30), (150, -120)], arm2=[(10, 70), (20, 120)], tilt=-6)
    b += g(line(0, 0, 4, -50, "#e4b89a", 9) + "".join(path(f"M{dx} -70 q{d} -12 {d * 2} 0", "none", "#6a5a4a", 3) for dx, d in ((-30, -8), (30, 8))), 1010, 330, 1.2)
    b += vera(250, 900, 1.4, 1, tilt=8, arm=[(20, 50), (40, 60)]) + vasily(1380, 900, 1.4, -1, arm=[(-30, 60), (-50, 80)])
    return b


def staircase():
    b = vgrad(0, 0, W, H, "#2a3430", "#14181a") + "".join(rect(x, 0, 14, H, "#1e2824", 0, op(.6)) for x in range(40, W, 140))
    for k in range(9):
        y = 800 - k * 80
        b += path(f"M{100 + k * 28} {y} L{900 + k * 28} {y} L{900 + k * 28} {y + 24} L{100 + k * 28} {y + 24} Z", "#5a5448", e=op(.9)) + path(f"M{100 + k * 28} {y + 24} L{900 + k * 28} {y + 24} L{900 + k * 28} {y + 80} L{100 + k * 28} {y + 80} Z", "#3a362e")
    b += path("M60 870 L800 100", "none", "#6a4a2a", 14) + "".join(line(100 + k * 80, 840 - k * 74, 100 + k * 80, 900 - k * 74, "#6a4a2a", 6) for k in range(10))
    b += rect(1000, 160, 300, 560, "#3a2a22") + rect(1016, 176, 268, 528, "#4a362a") + rect(1110, 260, 80, 40, "#c8a050") + g(rect(-30, -20, 60, 40, "#e8d8b0", 3), 1150, 410, 1.0) + circ(1250, 450, 10, "#c8a050")
    b += glow(560, 640, 440, "#ffd890", .5) + vasily(450, 880, 1.5, 1, tilt=8, arm=[(30, 60), (60, 50)]) + nikolai(680, 810, 1.45, 1, tilt=-4, arm=[(30, 40), (70, 30)], arm2=[(10, 70), (20, 100)]) + g(path("M0 0 C-6 -16 6 -20 0 -36 C12 -20 16 -10 0 0 Z", "#ffd04a"), 770, 640, 1.2)
    b += "".join(path(f"M{x} {y} q10 -12 20 0", "none", "#3a3a30", 3, op(.5)) for x, y in ((200, 300), (300, 200)))
    return b


def zhelt_room(sit=False, plea=False):
    b = wall("#6a5a48", "#5c4c3a", "#3a2a22", 660) + "".join(g(circ(0, 0, 120, "#3a2a1c") + circ(0, 0, 100, "#aab8c8") + circ(0, 0, 100, "#e4eaf0", op(.4)) + line(-100, 0, 100, 0, "#3a2a1c", 8) + line(0, -100, 0, 100, "#3a2a1c", 8), x, 330, 1.0) for x in (330, 1090))
    b += bed(200, 800, 1.1, quilt="#4a3a5a", sheet="#d8d0c0") + g(rect(-330, -150, 660, 150, "#7a3a30", 18) + rect(-300, -170, 600, 40, "#8a3a2e", 16) + "".join(rect(-300 + i * 60, -168, 30, 10, "#c8a060") for i in range(10)), 1180, 780, 1.1)
    b += g(path("M-200 0 L200 0 L220 100 Q0 130 -220 100 Z", "#d86a3c") + ell(0, 0, 200, 22, "#e88a58") + path("M-170 30 l30 30 M-100 30 l30 30 M-30 30 l30 30 M40 30 l30 30 M110 30 l30 30", "none", "#fff", 4, op(.6)), 760, 680, 1.0) + glow(760, 600, 500, "#ffd890", .25)
    return b


def zheltkov_room():
    b = zhelt_room()
    b += zhelt(800, 880, 1.85, 1, tilt=-4, arm=[(14, 60), (40, 70)], arm2=[(-8, 62), (-30, 90)]) + nikolai(1130, 900, 1.6, -1, arm=[(-20, 60), (-30, 80)], arm2=[(-20, 70), (-30, 100)]) + vasily(1300, 900, 1.55, -1, arm=[(-20, 70), (-20, 100)])
    return b


def zheltkov_laughs():
    b = zhelt_room()
    b += zhelt(560, 880, 1.7, 1, sit=True, tilt=-6, seat="#7a3a30", arm=[(30, 40), (90, 40)], arm2=[(20, 60), (50, 70)])
    b += "".join(ell(700 + k * 20, 500 - k * 36, 20 + k * 6, 12 + k * 3, "#e8e8ee", op(.35)) for k in range(5))
    b += nikolai(1100, 910, 1.7, -1, tilt=4, arm=[(-60, 40), (-130, 70)], arm2=[(-20, 70), (-30, 100)]) + vasily(1290, 910, 1.6, -1, sit=True, arm=[(-20, 70), (-50, 90)], seat="#4a2e1c")
    return b


def zheltkov_plea():
    b = zhelt_room()
    b += zhelt(560, 940, 2.4, 1, tilt=-3, arm=[(0, 70), (80, 30)], arm2=[(-10, 70), (60, 40)]) + vasily(1180, 900, 1.8, -1, sit=True, seat="#4a2e1c", tilt=4, arm=[(-30, 60), (-60, 80)]) + nikolai(1450, 900, 1.5, -1, arm=[(-20, 60), (-30, 90)], tilt=-4)
    b += g(circ(0, 0, 6, "#fff", op(.6)) + circ(0, 0, 14, "none", 'stroke="#fff" stroke-width="2" opacity=".3"'), 560, 330, 1.0) if False else ""
    return b


def zheltkov_returns():
    b = zhelt_room()
    b += rect(60, 180, 190, 560, "#3a2a1c") + rect(72, 192, 166, 548, "#6a5a48") + zhelt(150, 900, 2.0, 1, tilt=-2, arm=[(10, 60), (30, 80)], arm2=[(-10, 60), (-20, 90)])
    b += g(circ(0, 0, 5, "#fff", op(.9)) + circ(24, -1, 5, "#fff", op(.9)), 222, 368, 1.0) if False else ""
    b += vasily(760, 900, 1.8, 1, sit=True, seat="#4a2e1c", arm=[(40, 60), (70, 80)]) + nikolai(1180, 900, 1.8, -1, arm=[(-40, 70), (-90, 90)], arm2=[(-20, 80), (-30, 110)], tilt=-5)
    return b


def vera_night():
    b = wall("#4a3a5a", "#3e304e", "#2a1e22", 660) + window(1060, 120, 300, 420, ("#10163a", "#2a3868"), rain=False, seed=221, curtain="#3a2a4a", garden=False) + circ(1210, 220, 40, "#f4ecd0") + glow(1210, 220, 260, "#f4ecd0", .3)
    b += path("M1060 540 L1360 540 L1760 900 L700 900 Z", "#b8c4e0", e=op(.1))
    b += bed(560, 830, 1.9, quilt="#5a3a6a", sheet="#d8d4e4") + g(ell(0, 0, 40, 26, "#8c6238") + circ(-6, 6, 30, "#e4b89a") + path("M-30 0 C-24 -30 20 -34 34 -4 C16 -10 -10 -6 -22 10 Z", "#8c6238"), 345, 520, 1.5)
    b += vasily(1000, 910, 1.6, -1, sit=True, seat="#4a2e1c", tilt=10, arm=[(-30, 70), (-70, 80)])
    return b


def newspaper_garden():
    b = vgrad(0, 0, W, 520, "#a8d0e8", "#f2e6c4") + sea(360, 520, cols=("#4a90b8", "#3a78a0"), seed=231) + hill(520, "#8a9a58", 232, 20) + vgrad(0, 500, W, 400, "#8a9a50", "#4a5a2c")
    r = R(233)
    for gx, col in ((160, "#c8404c"), (460, "#a050b0"), (1300, "#e8a8c8"), (1520, "#f0c050")):
        b += ell(gx, 800, 190, 66, "#5a3a24") + "".join(circ(gx + r.uniform(-170, 170), 700 + r.uniform(-20, 70), r.uniform(18, 30), col) for _ in range(9))
    b += g(rect(-190, -260, 380, 330, "#f4eedc", 4, 'transform="rotate(-3)"') + rect(-170, -240, 340, 50, "#2a2420") + "".join(line(-170, -170 + i * 22, 170 - (i % 3) * 30, -170 + i * 22, "#5a5046", 3) for i in range(8)) + rect(-170, -170, 90, 110, "#c8c0b0"), 1080, 620, 1.0)
    b += vera(640, 900, 1.7, 1, arm=[(60, 80), (120, 40)], arm2=[(40, 70), (90, 20)], tilt=-8)
    return b


def letter_reading():
    b = room("#b8a078", "#a89068", win=False, rugcol="#6a3a3c") + window(1000, 120, 380, 440, ("#f4b878", "#fde8b8"), rain=False, seed=241, curtain="#7a3a3c", garden=True) + glow(1190, 340, 700, "#ffd890", .4)
    b += g(man(0, 0, 1, 1, coat="#2a3a5a", hair="#3a2a1c", style="short", moust="#3a2a1c", wide=.85) + rect(-26, -266, 52, 12, "#c8342c") + rect(10, -190, 46, 60, "#5a3a24", 4), 1140, 470, .38, -1)
    b += g(rect(-100, 0, 200, 14, "#4a2e1c", 4) + rect(-90, 14, 12, 90, "#4a2e1c") + rect(78, 14, 12, 90, "#4a2e1c"), 640, 680, 1.4) + chair(520, 900, 1.6)
    b += vera(560, 900, 1.65, 1, sit=True, tilt=12, arm=[(50, 60), (120, 90)], arm2=[(30, 70), (100, 100)]) + paper(640, 640, 120, 80, -12, True)
    return b


def vera_husband():
    b = room("#6a7a6a", "#5c6c5c", lit=True, win=False, rugcol="#4a3a4a") + glow(800, 520, 700, "#ffc873", .3)
    b += g(rect(-230, 0, 460, 22, "#4a2e1c", 4) + rect(-210, 22, 24, 170, "#4a2e1c") + rect(186, 22, 24, 170, "#4a2e1c"), 800, 640, 1.0) + lamp(740, 640, 1.0, "#2a6a3a")
    b += vera(480, 900, 1.7, 1, tilt=10, arm=[(60, 60), (130, 40)], arm2=[(20, 70), (40, 100)]) + paper(640, 520, 110, 70, -8, True) + vasily(1130, 900, 1.7, -1, tilt=-6, arm=[(-50, 70), (-100, 60)], arm2=[(-10, 80), (-20, 110)])
    b += "".join(ell(x, y, 9, 5, "#a8c8e8", op(.8)) for x, y in ((400, 360), (410, 380)))
    return b


def landlady_hall():
    b = vgrad(0, 0, W, 640, "#7a6a58", "#5a4a3c") + "".join(rect(x, 0, 12, 640, "#6a5a48", 0, op(.6)) for x in range(20, W, 110)) + vgrad(0, 640, W, 260, "#4a3a2c", "#1e140e")
    b += rect(1180, 150, 240, 520, "#3a2a1c") + rect(1192, 162, 216, 508, "#5a4030") + circ(1380, 420, 9, "#c8a050") + rect(240, 150, 200, 280, "#d8d0c0", 4) + rect(255, 165, 170, 250, "#c8d8e8") + glow(340, 290, 420, "#f4f0e0", .35)
    b += g(rect(-4, -380, 8, 380, "#3a2a1c") + "".join(path(f"M0 {-340 + k * 60} q{d * 40} -20 {d * 70} 10", "none", "#3a2a1c", 8) for k, d in ((0, -1), (0, 1), (1, -1), (1, 1))) + ell(0, -430, 34, 14, "#2a2a30") + path("M-34 -430 L34 -430 L20 -456 L-20 -456 Z", "#2a2a30"), 1090, 800, 1.2) + chair(560, 900, 1.5)
    b += vera(600, 900, 1.65, 1, sit=True, dress="#3a3a4a", arm=[(40, 60), (70, 80)], arm2=[(20, 70), (40, 90)], tilt=4) + g(ell(0, 0, 36, 10, "#2a2a34") + path("M-26 0 C-24 -24 24 -24 26 0 Z", "#2a2a34"), 614, 312, 1.1) if False else ""
    b += vera(600, 900, 1.65, 1, sit=True, dress="#3a3a4a", arm=[(40, 60), (70, 80)], arm2=[(20, 70), (40, 90)], tilt=4)
    b += g(ell(0, 0, 40, 9, "#2a2a34") + path("M-26 -2 C-22 -30 22 -30 26 -2 Z", "#2a2a34"), 628, 336, 1.0)
    b += landlady(950, 900, 1.6, -1, arm=[(-30, 60), (-80, 50)], arm2=[(-10, 80), (-20, 100)]) + specs(950, 900, 1.6, -1, hy=-262, hx=11)
    return b


def zheltkov_dead():
    b = wall("#4a3c34", "#3e3028", "#2a1e18", 660) + glow(800, 520, 900, "#ffc873", .28)
    b += g(rect(-60, -100, 120, 150, "#2a1a14", 3) + rect(-48, -88, 96, 126, "#c8a050") + circ(0, -40, 26, "#e4b89a") + path("M-30 24 C-20 -10 20 -10 30 24 Z", "#6e2a2c") + glow(0, 60, 70, "#ffc873", .6) + circ(0, 54, 5, "#ffd04a"), 800, 300, 1.7)
    b += g(garnet_bracelet(0, 0, .26), 800, 440, 1.0) + g(path("M-60 0 L60 0", "none", "#c8a050", 3), 800, 470, 1.0)
    b += g(rect(-330, 0, 660, 28, "#4a3a2c", 5) + rect(-310, 28, 24, 170, "#3a2a1c") + rect(286, 28, 24, 170, "#3a2a1c") + rect(-300, 0, 600, 8, "#e8e0d0"), 800, 640, 1.2)
    b += g(path("M-300 -10 L300 -10 L300 -40 C200 -62 -150 -50 -300 -40 Z", "#e8e0d0") + ell(-250, -62, 64, 30, "#f4efe2") + g(circ(0, 0, 30, "#ecd0b4") + path("M-26 -8 C-20 -34 24 -34 28 -6 C14 -16 -10 -14 -20 4 Z", "#c29a5a") + path("M-6 12 q8 6 16 0", "none", "#a8785a", 3) + path("M-12 -4 q4 -3 8 0 M6 -4 q4 -3 8 0", "none", "#7a5a4a", 2), -250, -64, 1.0) + path("M-80 -42 q40 -16 80 0", "none", "#e8e0d0", 14), 800, 640, 1.2)
    b += "".join(candle(x, y, 1.5) for x, y in ((420, 640), (1180, 640), (800, 520))) if False else "".join(candle(x, 640, 1.5) for x in (420, 1180)) + candle(1010, 600, 1.2)
    b += "".join(path(f"M{x} {y} c14 -30 -14 -50 8 -90", "none", "#d8d4cc", 4, op(.3)) for x, y in ((560, 560), (700, 500), (1020, 520)))
    b += vera(1100, 900, 1.7, -1, dress="#3a3a4a", tilt=18, arm=[(-60, 80), (-130, 110)], arm2=[(-10, 80), (-20, 110)]) + g(ell(0, 0, 18, 18, "#b01828") + circ(-6, -4, 8, "#d8384c") + circ(6, 6, 7, "#8a0c1c"), 890, 740, 1.2)
    return b


def acacia_weeping():
    b = starsky(251, 110, 640, "#080a24", "#222a52") + circ(1340, 150, 46, "#f4ecd0") + glow(1340, 150, 240, "#f4ecd0", .25) + path("M0 640 C400 620 1100 640 1600 620 L1600 900 L0 900 Z", "#1a1c24") + vgrad(0, 700, W, 200, "#2a2a30", "#14141a")
    b += rect(60, 180, 520, 480, "#2a2a34") + rect(86, 206, 468, 428, "#f8dc94") + glow(320, 420, 560, "#ffd890", .6) + rect(320, 206, 8, 428, "#2a2a34") + piano(430, 640, .8) + jenny(220, 640, .95, 1, sit=True, seat="#3a2014", arm=[(50, 60), (100, 60)])
    b += rect(40, 640, 560, 14, "#3a3a44") + g(rect(-4, -380, 8, 380, "#14110e") + "".join(ell(dx, -dy, 70, 36, "#14241a") for dx, dy in ((-80, 340), (60, 400), (-30, 460), (90, 300))), 900, 800, 1.2) + g(path("M-20 0 C-24 -190 -16 -310 0 -440 L28 -440 C14 -300 24 -180 28 0 Z", "#17110e"), 900, 800, 1.0)
    b += "".join(g("".join(ell(0, -k * 30, 8, 18, "#e8f0e0", op(.9)) for k in range(3)) + circ(0, 0, 6, "#f8e8a0"), x, y, 1.0) for x, y in ((1200, 780), (1260, 800), (1340, 770), (1420, 810), (1500, 790)))
    b += g(rect(-120, -60, 240, 16, "#4a3a2c", 4) + rect(-110, -44, 12, 44, "#2a2018") + rect(98, -44, 12, 44, "#2a2018"), 1060, 880, 1.2)
    b += vera(880, 900, 1.8, 1, dress="#3a3a4a", tilt=10, arm=[(70, 70), (95, 30)], arm2=[(40, 70), (80, 20)])
    b += "".join(path(f"M{x} {y} c8 -22 26 -14 26 6 c0 14 -16 14 -16 6 M{x + 26} {y + 6} l0 -30", "none", "#f0e0b0", 4, op(.8)) for x, y in ((640, 330), (700, 250), (780, 330), (860, 210), (1000, 270), (560, 200), (1100, 360)))
    return b


# ---------------------------------------------------------------- covers (3000x3000)
def branch(x, y, ang, L, seed):
    r = R(seed)
    b = ""
    px, py = 0, 0
    for k in range(9):
        a = math.radians(ang + r.uniform(-12, 12))
        nx, ny = px + L / 9 * math.cos(a), py + L / 9 * math.sin(a)
        b += line(px, py, nx, ny, "#0a0710", 14 - k)
        for sgn in (-1, 1):
            lx, ly = nx + sgn * 40, ny + r.uniform(-30, 20)
            b += ell(lx, ly, 52, 22, "#16231c", f'transform="rotate({sgn * 30} {lx:.0f} {ly:.0f})"')
        px, py = nx, ny
    return f'<g transform="translate({x} {y})">{b}</g>'


def cover(lang="en"):
    S = 3000
    b = f'<rect width="{S}" height="{S}" fill="#17090f"/>' + vgrad(0, 0, S, 2200, "#140c1c", "#3a1228", "#6a2038")
    r = R(301)
    b += "".join(circ(r.uniform(0, S), r.uniform(0, 1700), r.uniform(2, 5), "#f4e8d8", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(90))
    b += circ(2420, 1150, 170, "#f2e6cc") + circ(2490, 1110, 150, "#3a1428") + glow(2420, 1150, 700, "#f0d8b0", .22)
    b += path("M0 2150 C500 2100 1000 2150 1500 2110 C2000 2070 2500 2130 3000 2100 L3000 3000 L0 3000 Z", "#1c0c18") + vgrad(0, 2300, S, 700, "#2a1020", "#0e0610")
    b += g(garnet_bracelet(0, 0, 1.0), 1500, 1900, 5.0) + glow(1500, 1900, 1100, "#ff2a3a", .22)
    b += g(vera(0, 0, 1, 1, dress="#2a2030", arm=[(30, 60), (60, 70)]), 640, 3000, 3.3) + g(zhelt(0, 0, 1, -1, coat="#2a2028"), 2360, 3000, 3.2)
    b += branch(0, 700, 18, 1100, 1) + branch(3000, 560, 162, 1100, 2) + branch(0, 2500, -10, 800, 3) + branch(3000, 2400, 190, 800, 4)
    if lang == "ru":
        a, t, sub = "АЛЕКСАНДР КУПРИН", [("Гранатовый", 330), ("браслет", 330)], ["ПОВЕСТЬ · 1911"]
    else:
        a, t, sub = "ALEXANDER KUPRIN", [("The Garnet", 330), ("Bracelet", 330)], ["A STORY · 1911"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="250" font-size="100" letter-spacing="30" fill="{GOLD}">{a}</text>'
    y = 560
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y + 130 + k * 120}" font-size="78" letter-spacing="14" fill="{CREAM}" opacity=".88">{w}</text>'
    return svg(b + txt + "</g>", S, S, False)


NAMES = {"01_storm_coast": storm_coast, "02_september_calm": september_calm, "03_garden_flowers": garden_flowers, "04_sisters_meet": sisters_meet, "05_cliff_bench": cliff_scene, "05b_uchkosh_rock": uchkosh_rock, "06_notebook": notebook_terrace, "08_luka_fish": luka_fish, "09_guests_arrive": guests_arrive, "10_anosov_soldiers": shipka_bivouac, "11_anosov_pugs": anosov_pugs, "12_dinner_table": dinner_table, "14_dasha_study": dasha_study, "15_bracelet_box": bracelet_box, "16_poker_win": poker_win, "18_anna_hussar": anna_hussar, "19_album": album, "20_album_telegraphist": album_telegraphist, "21_terrace_night": terrace_night, "22_bucharest_soldiers": bucharest_soldiers, "23_bulgarian_girl": bulgarian_girl, "24_night_path": night_path, "25_anosov_marriage": anosov_marriage, "25b_lanterns_ahead": lanterns_ahead, "26_colonels_wife": colonels_wife, "27_railway_ensign": railway_ensign, "28_captain_vishnyakov": captain_vishnyakov, "28b_greatcoat_rain": greatcoat_rain, "29_vera_tells": vera_tells, "30_headlights_farewell": headlights_farewell, "31_family_council": family_council, "32_gendarme_finger": gendarme_finger, "33_staircase": staircase, "34_zheltkov_room": zheltkov_room, "34b_zheltkov_laughs": zheltkov_laughs, "35_zheltkov_plea": zheltkov_plea, "36_zheltkov_returns": zheltkov_returns, "37_vera_night": vera_night, "38_newspaper_garden": newspaper_garden, "39_letter_reading": letter_reading, "40_vera_husband": vera_husband, "41_landlady_hall": landlady_hall, "42_zheltkov_dead": zheltkov_dead, "44_acacia_weeping": acacia_weeping}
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

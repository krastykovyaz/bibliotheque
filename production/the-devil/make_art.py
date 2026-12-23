#!/usr/bin/env python3
"""The illustrations of The Devil: art/*.svg (1600x900) and the two covers (3000x3000). Flat colour figures; the same people look the same everywhere:
Yevgeny Irtenev: strong, fair curling hair, rosy cheeks, pince-nez (dark frock coat; a brown jacket on the farm); Liza: tall, slender, long face, light brown hair, pale dress;
Marya Pavlovna: grey hair, dark violet dress; Varvara Alekseevna: stout, a white cap, brown dress; the uncle: bloated, bald, a yellow nankeen coat;
Stepanida: black eyes, red kerchief, red-brown skirt, white apron, barefoot. The affair is only suggested; the suicide and the murder are never shown.
Run in this folder: it writes art/*.svg (render.py makes the PNGs)."""
import math, os
import artlib
from artlib import *


# ---------------------------------------------------------------- the people
def specs2(x, y, s=1.0, flip=1, tall=1.0, sit=False):
    """pince-nez on a man drawn by artlib.man (head at (6, sh-40))."""
    hy = (-100 - 122 * tall if sit else -262 * tall) - 40
    return g(circ(17, hy + 8, 11, "none", 'stroke="#c8c8d0" stroke-width="3"') + circ(41, hy + 6, 11, "none", 'stroke="#c8c8d0" stroke-width="3"') + line(28, hy + 8, 30, hy + 7, "#c8c8d0", 3), x, y, s, flip)


def yev(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2f3a52")
    out = man(x, y, s, flip, hair="#a07a48", style="short", **k)
    return out + specs2(x, y, s, flip, k.get("tall", 1.0), k.get("sit", False))


def liza(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#c9cfd8")
    return woman(x, y, s * 1.05, flip, hair="#9a7a52", style="bun", wide=.86, **k)


def marya(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#4b3b5c")
    return woman(x, y, s * .96, flip, hair="#b9b5b0", style="bun", wide=1.12, **k)


def varvara(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#6c4a3c")
    sit = k.get("sit", False)
    hy = (-108 - 112 if sit else -252) - 38
    cap_ = g(ell(0, 0, 40, 18, "#f2eee4") + path("M-34 2 C-30 -22 30 -22 34 2 Z", "#f2eee4") + path("M-30 6 q10 14 20 0 q10 14 20 0 q10 14 20 0", "none", "#e0dace", 5), 5, hy - 34, 1.0)
    return g(woman(0, 0, 1, 1, hair="#8a8a8a", style="bun", wide=1.4, **k) + cap_, x, y, s, flip)


def uncle(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#c3ad6a")
    return man(x, y, s, flip, hair="#b8b0a0", style="bald", moust="#b8b0a0", wide=1.35, tall=.96, **k)


def danila(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#5b4a34")
    return man(x, y, s, flip, hair="#b8b4a8", style="short", beard=("#b8b4a8", 56), wide=.92, **k)


def stepanida(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#8a3228")
    sit = k.get("sit", False)
    out = woman(0, 0, 1, 1, hair="#c0342c", style="scarf", **k)
    apron = path("M-20 -118 L22 -118 L34 -2 L-32 -2 Z", "#f0ebe0") if not sit else ""
    return g(out + apron + ell(-6, -4, 18, 6, SKIN) + ell(22, -4, 18, 6, SKIN), x, y, s, flip)


def vasily(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#4a4036")
    return man(x, y, s, flip, hair="#2a2018", style="short", moust="#2a2018", **k)


def peasant(x, y, s=1.0, flip=1, coat="#6a5a46", hair="#4a3622", **k):
    return man(x, y, s, flip, coat=coat, hair=hair, style="short", **k)


def cap(x, y, s=1.0, flip=1, col="#3a3028", tall=1.0, sit=False):
    hy = (-100 - 122 * tall if sit else -262 * tall) - 40
    return g(g(path("M-24 -4 C-22 -34 34 -34 36 -4 Z", col) + rect(-26, -6, 70, 8, "#1c1814", 3), 6, hy - 18, 1.0), x, y, s, flip)


# ---------------------------------------------------------------- things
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


def cypress(x, base, h, col="#2f4a34"):
    return path(f"M{x} {base} C{x-h*.16:.0f} {base-h*.4:.0f} {x-h*.1:.0f} {base-h*.8:.0f} {x} {base-h} C{x+h*.1:.0f} {base-h*.8:.0f} {x+h*.16:.0f} {base-h*.4:.0f} {x} {base} Z", col)


def starsky(seed, n=70, h=520, top="#0d1030", bot="#2a2c58"):
    r = R(seed)
    return vgrad(0, 0, W, h, top, bot) + "".join(circ(r.uniform(0, W), r.uniform(0, h - 60), r.uniform(1.2, 3), "#f4efe0", op(f"{r.uniform(.4, 1):.2f}")) for _ in range(n))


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


def day_sky(h=520):
    return vgrad(0, 0, W, h, "#8cc4e8", "#d6ecf2", "#f6efd8")


def paper(x, y, w, h, rot=0, text=True, col="#f1ead6"):
    b = rect(0, 0, w, h, col, 3, 'stroke="#c8bc9c" stroke-width="2"')
    if text:
        b += "".join(line(12, 16 + i * 12, w - 12 - (i % 3) * 14, 16 + i * 12, "#5a4a3a", 2, op(.6)) for i in range(int((h - 20) / 12)))
    return f'<g transform="translate({x} {y}) rotate({rot})">{b}</g>'


def flowers(seed, x0, x1, y0, y1, n=60, cols=("#c8404c", "#e8a0c0", "#f4d870", "#a050a0", "#f0f0e8")):
    r = R(seed)
    return "".join(circ(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(7, 14), r.choice(cols)) for _ in range(n))


def pince(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + circ(0, 0, 14, "none", 'stroke="#d8d8e0" stroke-width="4"') + circ(34, 2, 14, "none", 'stroke="#d8d8e0" stroke-width="4"')
            + path("M14 -4 q10 -8 20 0", "none", "#d8d8e0", 3) + "</g>")


def chair(x, y, s=1.0, col="#4a2e1c", flip=1):
    return g(rect(-40, -90, 80, 14, col, 5) + rect(-38, -76, 10, 76, col) + rect(28, -76, 10, 76, col) + rect(-42, -200, 12, 118, col, 5), x, y, s, flip)


def sack(x, y, s=1.0, col="#bda46c"):
    return g(path("M-40 0 C-52 -40 -36 -84 -8 -90 L12 -90 C40 -84 52 -40 40 0 Z", col) + path("M-12 -90 q10 -14 22 0", "none", "#8a7440", 5) + path("M-30 -30 q30 14 60 0", "none", "#8a7440", 3, op(.5)) + "".join(line(-20 + i * 14, -88, -26 + i * 18, -112, "#7a9a44", 4) for i in range(4)), x, y, s)


def pail(x, y, s=1.0, col="#7a6a54"):
    return g(path("M-28 -50 L28 -50 L22 0 L-22 0 Z", col) + ell(0, -50, 28, 7, "#a89a82") + path("M-28 -50 Q0 -100 28 -50", "none", "#5a4a38", 4) + rect(-26, -34, 52, 5, "#5a4a38", 0), x, y, s)


def tub(x, y, s=1.0):
    return g(path("M-50 -80 L50 -80 L44 0 L-44 0 Z", "#9a7448") + ell(0, -80, 50, 10, "#6a4a2c") + "".join(rect(-40 + i * 22, -80, 3, 80, "#6a4a2c") for i in range(5)) + rect(-48, -56, 96, 6, "#3a2a1c") + rect(-46, -20, 92, 6, "#3a2a1c"), x, y, s)


def cow(x, y, s=1.0, flip=1, col="#9a5a3a"):
    b = rect(-90, -130, 180, 80, col, 30) + "".join(rect(a, -60, 16, 62, col, 4) for a in (-80, -52, 40, 64)) + "".join(rect(a, -4, 20, 8, "#2a1c14", 2) for a in (-82, -54, 38, 62))
    b += path("M80 -130 L130 -150 L140 -110 L100 -80 L84 -84 Z", col) + path("M118 -148 l8 -24 M136 -140 l16 -20", "none", "#e8e0d0", 6) + circ(124, -122, 3, INK) + path("M-90 -120 q-30 10 -24 56", "none", "#2a1c14", 5)
    b += ell(-20, -86, 26, 14, "#e8e0d0", op(.9)) + ell(30, -104, 22, 12, "#e8e0d0", op(.9))
    return g(b, x, y, s, flip)


def sheaf(x, y, s=1.0):
    return g(path("M-30 0 L-18 -90 L18 -90 L30 0 Z", "#c8a84a") + "".join(line(-14 + i * 7, -90, -22 + i * 11, -128, "#d8b858", 4) for i in range(5)) + rect(-24, -48, 48, 7, "#8a6a28"), x, y, s)


def icon_corner(x, y, s=1.0):
    return g(rect(-90, -220, 180, 250, "#3a2418", 6) + rect(-76, -206, 152, 222, "#c8962c", 4) + circ(0, -150, 48, "#e4c090") + path("M-40 -90 C-30 -110 30 -110 40 -90 L50 10 L-50 10 Z", "#7a2a2a") + circ(0, -150, 60, "none", 'stroke="#f4d870" stroke-width="5"')
             + line(0, 40, 0, 70, "#6a4a2a", 3) + path("M-16 70 L16 70 L10 96 L-10 96 Z", "#b83a2a") + glow(0, 80, 120, "#ff6a3a", .5) + path("M0 56 C6 44 -4 40 0 28 C8 40 10 48 0 56 Z", "#ffc850"), x, y, s)


def cupboard(x, y, s=1.0, ajar=True):
    return g(rect(-120, -360, 240, 360, "#3a2418", 6) + rect(-106, -346, 100, 330, "#5a3a24", 3) + (path("M6 -346 L84 -330 L84 -26 L6 -16 Z", "#4a2e1c") + rect(18, -190, 8, 24, "#c8a050", 3) if ajar else rect(6, -346, 100, 330, "#5a3a24", 3) + rect(14, -190, 8, 24, "#c8a050", 3)) + rect(-16, -190, 8, 24, "#c8a050", 3) + rect(-120, -376, 240, 20, "#2a1a14", 4), x, y, s)


def newspaper(x, y, s=1.0, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + rect(-90, -60, 180, 120, "#f1ebdc", 3, 'stroke="#c8bc9c" stroke-width="2"') + rect(-76, -50, 150, 22, "#2a2420") + "".join(line(-76, -14 + i * 12, 70 - (i % 3) * 18, -14 + i * 12, "#6a5a4a", 2) for i in range(7)) + "</g>"


def wheat_field(y0, seed=3, col=("#d8b858", "#c49a38", "#e8cc70")):
    r = R(seed)
    b = vgrad(0, y0, W, H - y0, col[0], col[1])
    for _ in range(120):
        x, y = r.uniform(0, W), r.uniform(y0 + 10, H)
        b += line(x, y, x + r.uniform(-4, 4), y - r.uniform(26, 60), r.choice(col), 3, op(.8))
    return b


def field_green(y0, seed=3):
    return vgrad(0, y0, W, H - y0, "#7aa04a", "#3e5e2a") + tufts(seed, y0 + 30, H - 10, 50, "#a8c868")


def barn(x, y, s=1.0, door=True):
    b = rect(-260, -250, 520, 250, "#7a5a3a") + path("M-290 -246 L0 -420 L290 -246 Z", "#4a3a2c") + "".join(rect(-260 + i * 40, -250, 4, 250, "#5a4028") for i in range(14))
    if door:
        b += rect(-80, -190, 160, 190, "#2a1c14") + glow(0, -100, 200, "#ffc873", .3)
    return g(b, x, y, s)


def thresher(x, y, s=1.0):
    b = rect(-170, -160, 340, 110, "#7a3a2a", 8) + rect(-120, -210, 190, 60, "#8a4a38", 6) + "".join(circ(cx, -34, 40, "#2a2018") + circ(cx, -34, 26, "#6a5a40") + circ(cx, -34, 6, "#2a2018") for cx in (-110, 100))
    b += path("M-170 -140 L-260 -90 L-250 -60 L-170 -100 Z", "#8a6a3a") + path("M170 -150 L330 -230 L338 -204 L170 -120 Z", "#8a6a3a") + path("M120 -150 L220 -60", "none", "#2a2018", 6) + circ(230, -50, 36, "#2a2018") + circ(230, -50, 20, "#6a5a40")
    b += "".join(ell(300 + i * 22, -240 + i * 6, 10, 18, "#d8b858", op(.8)) for i in range(5))
    return g(b, x, y, s)


def hut(x, y, s=1.0):
    return g(path("M-130 0 L-110 -150 L0 -230 L110 -150 L130 0 Z", "#c0a050") + "".join(line(-110 + i * 30, -140 + abs(i - 4) * 14, -126 + i * 32, -4, "#8a7230", 3) for i in range(8)) + path("M-60 0 L-60 -90 Q0 -130 60 -90 L60 0 Z", "#2a2018") + path("M-110 -150 L0 -230 L110 -150", "none", "#8a7230", 8), x, y, s)


def lilac(x, y, s=1.0):
    r = R(int(x))
    return g("".join(ell(r.uniform(-90, 90), -90 + r.uniform(-60, 60), r.uniform(34, 56), r.uniform(26, 44), r.choice(["#4a6a3a", "#56783e", "#3a5a30"])) for _ in range(14)), x, y, s)


def carriage(x, y, s=1.0, flip=1, body="#2a3a3a"):
    b = rect(-170, -120, 340, 56, body, 14) + path("M-120 -120 L-80 -210 L90 -210 L130 -120 Z", "#1c2424") + rect(-70, -196, 70, 66, "#d8cca8", 5) + rect(8, -196, 70, 66, "#d8cca8", 5)
    b += "".join(circ(cx, -40, 46, "#17121a") + circ(cx, -40, 33, "#7a5a34") + circ(cx, -40, 7, "#17121a") + "".join(line(cx, -40, cx + 33 * math.cos(a), -40 + 33 * math.sin(a), "#17121a", 3) for a in (0, 1, 2, 3, 4, 5)) for cx in (-100, 110))
    b += line(170, -90, 260, -76, "#17121a", 7)
    return g(b, x, y, s, flip)


def wagonette(x, y, s=1.0, flip=1):
    b = rect(-150, -100, 300, 40, "#6a3a2a", 12) + rect(-130, -140, 110, 44, "#8a5a3a", 8) + "".join(circ(cx, -34, 40, "#17121a") + circ(cx, -34, 28, "#9a7a4c") + circ(cx, -34, 6, "#17121a") + "".join(line(cx, -34, cx + 28 * math.cos(a), -34 + 28 * math.sin(a), "#17121a", 3) for a in (0, 1, 2, 3, 4, 5)) for cx in (-90, 90))
    b += line(150, -80, 230, -70, "#17121a", 6)
    return g(b, x, y, s, flip)


def cards(x, y, s=1.0):
    r = R(7)
    return g("".join(rect(-120 + i * 36, -r.uniform(0, 6), 28, 40, "#f4efe2", 3, 'stroke="#c8bc9c" stroke-width="1.5"') + circ(-106 + i * 36, 20, 5, "#b8342c" if i % 2 else "#2a2420") for i in range(8)) + "".join(rect(-120 + i * 36, 50, 28, 40, "#f4efe2", 3, 'stroke="#c8bc9c" stroke-width="1.5"') + circ(-106 + i * 36, 70, 5, "#2a2420" if i % 2 else "#b8342c") for i in range(8)), x, y, s)


def ledger(x, y, s=1.0):
    return g(rect(-90, -20, 180, 110, "#5a3a24", 6) + rect(-80, -12, 76, 94, "#f1ead6", 3) + rect(4, -12, 76, 94, "#f1ead6", 3) + "".join(line(-70, 6 + i * 10, -14, 6 + i * 10, "#5a4a3a", 2) + line(14, 6 + i * 10, 70, 6 + i * 10, "#5a4a3a", 2) for i in range(8)), x, y, s)


def window_night(x, y, w, h, seed=1):
    return window(x, y, w, h, ("#10163a", "#2a3868"), rain=False, seed=seed, curtain="#3a2a4a", garden=False) + circ(x + w * .6, y + h * .25, 28, "#f4ecd0") + glow(x + w * .6, y + h * .25, 160, "#f4ecd0", .3)


# ---------------------------------------------------------------- the pictures
def manor_dusk():
    b = dusk_sky() + hill(520, "#6a5a6a", 11, 18) + vgrad(0, 540, W, 360, "#6a7a44", "#2e3a22") + path("M0 800 C500 770 1000 770 1600 800 L1600 900 L0 900 Z", "#9a8a68")
    b += "".join(tree(x, y, h, seed=12 + i, leaf=("#6a7a34", "#7a8a3a", "#566a2e")) for i, (x, y, h) in enumerate(((120, 760, 420), (330, 740, 360), (1500, 760, 440), (1330, 740, 340))))
    b += house(800, 760, 2.1, wall_="#e8dcc0", roof="#6a4a3a", lit=True) + glow(800, 600, 700, "#ffc873", .25)
    b += yev(1060, 890, 1.5, -1, arm=[(-30, 60), (-50, 80)], arm2=[(-10, 80), (-20, 110)])
    b += "".join(path(f"M{x} {y} q8 -10 18 0 q-8 12 -18 0 Z", "#2a2a30", e=op(.8)) for x, y in ((400, 180), (520, 130), (900, 220), (1200, 160)))
    return b


def building_yard():
    b = day_sky() + hill(500, "#8a9a58", 21, 18) + vgrad(0, 520, W, 380, "#9a8a5a", "#5a4a30")
    b += "".join(rect(120 + k * 6, 700 - k * 28, 360, 24, "#b8864a", 12) + circ(116 + k * 6, 712 - k * 28, 12, "#d8a868") for k in range(5))
    b += "".join(line(x, 330, x, 700, "#8a6a3a", 14) for x in (700, 900, 1100)) + line(680, 340, 1120, 340, "#8a6a3a", 14) + line(680, 520, 1120, 520, "#8a6a3a", 12) + line(700, 700, 900, 520, "#8a6a3a", 8) + line(900, 700, 1100, 520, "#8a6a3a", 8)
    b += peasant(760, 880, 1.25, 1, coat="#8a6a4a", arm=[(40, 20), (100, -20)]) + g(line(0, 0, 90, -90, "#3a2a1c", 8) + path("M80 -100 L130 -80 L112 -60 Z", "#8a8a90"), 800, 760, 1.0)
    b += peasant(1020, 880, 1.2, -1, coat="#5a6a7a", arm=[(-30, 60), (-60, 90)]) + wagonette(1360, 840, 1.1, -1) + horse(1220, 860, .7, -1, col="#5a3a24") + g(path("M-40 0 L40 0 L28 -40 L-28 -40 Z", "#4a3a28") + "".join(circ(-24 + i * 16, -48, 9, "#3a2a1c") for i in range(4)), 1380, 780, 1.0)
    b += yev(430, 900, 1.6, 1, coat="#5a4a38", arm=[(30, 60), (50, 100)]) + ledger(520, 800, .5)
    return b


def haymaking_glance():
    b = day_sky() + glow(1300, 100, 320, "#fff4c8", .5) + hill(480, "#9aaa68", 31, 16) + wheat_field(500, 32) + path("M0 520 C400 500 900 520 1600 500 L1600 540 L0 560 Z", "#a8b878", e=op(.5))
    b += "".join(g(stepanida(0, 0, 1, 1 if i % 2 else -1, arm=[(10, 60), (-30, 60)]) if False else woman(0, 0, 1, 1 if i % 2 else -1, dress=c, hair="#c0342c", style="scarf", arm=[(14, 60), (60, 30)]), x, y, s) for i, (x, y, s, c) in enumerate(((700, 640, .5, "#a8403a"), (800, 650, .5, "#c8b050"), (910, 640, .5, "#8a3a5a"), (1010, 660, .55, "#a85a3a"), (1130, 650, .5, "#6a8a5a"))))
    b += "".join(line(x + 60, y - 150 * s, x + 90, y - 20, "#6a4a2a", 3) for x, y, s in ((700, 640, .5), (910, 640, .5)))
    b += tree(200, 800, 520, seed=33, leaf=("#6a8a3a", "#7a9a44", "#567a30")) + "".join(sheaf(x, y, s) for x, y, s in ((520, 740, .9), (460, 780, .8), (1350, 760, 1.0)))
    b += yev(390, 900, 1.9, 1, coat="#5a4a38", tilt=-4, arm=[(30, 80), (30, 120)], arm2=[(-30, 110), (-60, 170)])
    return b


def forest_lodge():
    b = vgrad(0, 0, W, 900, "#9acbd8", "#d8e8c0") + "".join(tree(x, y, h, seed=40 + i, leaf=("#2f5a2c", "#3a6a34", "#244a24")) for i, (x, y, h) in enumerate(((100, 760, 560), (330, 700, 520), (1260, 720, 560), (1480, 760, 600), (1000, 690, 470), (600, 680, 450))))
    b += vgrad(0, 640, W, 260, "#4a6a30", "#2a4020") + tufts(41, 720, 890, 30, "#8ab05a") + path("M600 900 C660 800 760 760 880 740 L940 740 C860 780 780 840 760 900 Z", "#b8a070")
    b += g(rect(-200, -190, 400, 190, "#9a7448") + "".join(line(-200, -190 + i * 32, 200, -190 + i * 32, "#6a4a2a", 3) for i in range(6)) + path("M-230 -186 L0 -310 L230 -186 Z", "#6a5a30") + rect(-50, -130, 100, 130, "#2a1c14") + rect(100, -140, 56, 50, "#e6d8a8") + line(128, -140, 128, -90, "#6a4a2a", 3), 1000, 760, 1.15)
    b += danila(850, 890, 1.65, 1, arm=[(30, 60), (60, 70)], arm2=[(-10, 80), (-20, 120)]) + yev(620, 900, 1.6, 1, coat="#5a4a38", arm=[(40, 50), (70, 20)], arm2=[(-10, 80), (-20, 110)]) + horse(280, 880, .9, 1, col="#6a3c24")
    b += g(path("M0 0 L8 -40 L36 -40 L44 0 Z", "#8a8e96") + path("M44 -30 q22 4 8 24", "none", "#8a8e96", 4), 700, 770, 1.0)
    return b


def ravine_nettles():
    b = vgrad(0, 0, W, 900, "#a8d4c8", "#e4eec8") + glow(1100, 160, 400, "#fff4c0", .5)
    b += "".join(tree(x, y, h, seed=50 + i, leaf=("#6a7a2c", "#8a9a34", "#586a28")) for i, (x, y, h) in enumerate(((1240, 560, 470), (1420, 580, 520), (1100, 540, 430), (1560, 560, 480))))
    b += path("M0 520 C300 520 600 650 800 760 C1000 650 1300 560 1600 560 L1600 900 L0 900 Z", "#4e6a2e") + path("M200 620 C500 700 700 790 800 900 L0 900 Z", "#3a5424") + path("M800 900 C900 780 1100 660 1600 600 L1600 900 Z", "#5e7a38")
    r = R(51)
    b += "".join(path(f"M{x:.0f} {y:.0f} l-14 -34 l14 12 l0 -40 l14 40 l14 -12 Z", "#3c7a2c") for x, y in ((r.uniform(250, 1000), r.uniform(790, 880)) for _ in range(34)))
    b += stepanida(1230, 700, 1.45, -1, arm=[(-20, 60), (-30, 70)], arm2=[(10, 60), (20, 90)])
    b += yev(560, 770, 1.4, 1, coat="#5a4a38", tilt=14, arm=[(60, 20), (100, -20)], arm2=[(-30, 40), (-60, 20)]) + pince(430, 560, 1.2, -20)
    return b


def letter_desk():
    b = room("#8a8a70", "#7c7c64", lit=False, rugcol="#4a3a4a") + glow(800, 520, 700, "#ffd890", .22)
    b += g(rect(-300, 0, 600, 24, "#4a2e1c", 5) + rect(-280, 24, 26, 180, "#4a2e1c") + rect(254, 24, 26, 180, "#4a2e1c"), 800, 640, 1.05)
    b += lamp(1000, 640, 1.0, "#2a6a3a") + paper(700, 600, 150, 100, -6, True) + ledger(520, 610, .6) + candle(640, 640, .7)
    b += yev(760, 900, 1.75, -1, sit=True, seat="#4a2e1c", tilt=8, arm=[(60, 80), (130, 100)], arm2=[(30, 80), (90, 100)])
    return b


def gardeners_hothouse():
    b = day_sky() + vgrad(0, 480, W, 420, "#7a9a4a", "#3a5a2a") + path("M0 800 C500 770 1000 780 1600 800 L1600 900 L0 900 Z", "#b8a888")
    gh = rect(-300, -240, 600, 240, "#bcd8d4", 6, op(.55)) + "".join(rect(-300 + i * 100, -240, 5, 240, "#e8e4d8") for i in range(7)) + rect(-300, -122, 600, 5, "#e8e4d8") + path("M-310 -240 L0 -340 L310 -240 Z", "#bcd8d4", e=op(.55)) + path("M-310 -240 L0 -340 L310 -240", "none", "#e8e4d8", 6)
    gh += "".join(ell(-250 + i * 62, -40 - (i % 3) * 20, 36, 60, c) for i, c in enumerate(["#3a7a3a", "#4a8a3a", "#2e6a34", "#5a9a44", "#3a7a3a", "#4a8a3a", "#2e6a34", "#5a9a44", "#3a7a3a"])) + "".join(circ(-220 + i * 110, -110 - (i % 2) * 30, 11, "#d8404c") for i in range(6))
    b += g(gh, 520, 780, 1.2) + peasant(1020, 890, 1.45, 1, coat="#6a7a5a", arm=[(40, 60), (60, 100)]) + peasant(1190, 890, 1.4, -1, coat="#7a6a4a", arm=[(-20, 70), (-30, 100)])
    b += marya(1370, 890, 1.4, -1, arm=[(-30, 60), (-60, 60)]) + yev(930, 900, 1.5, 1, coat="#5a4a38", tilt=-3, arm=[(30, 60), (60, 70)], arm2=[(-10, 80), (-20, 110)])
    return b


def forest_thicket():
    b = vgrad(0, 0, W, 900, "#c8e0c0", "#a8c890") + glow(800, 80, 700, "#fff8c8", .5)
    r = R(61)
    b += "".join(path(f"M{x} 900 L{x+10} 0", "none", c, w) for x, c, w in ((90, "#4a3a28", 46), (380, "#5a4a30", 30), (1230, "#4a3a28", 50), (1500, "#5a4a30", 34), (980, "#5a4a30", 22)))
    b += "".join(ell(r.uniform(0, W), r.uniform(0, 300), r.uniform(80, 200), r.uniform(50, 90), r.choice(["#5a8a3a", "#6a9a44", "#4a7a30", "#8aaa4a"]), op(.85)) for _ in range(30))
    b += vgrad(0, 700, W, 200, "#6a8a3a", "#3a5a28") + tufts(62, 740, 890, 40, "#b8d878")
    b += "".join(path(f"M{x} {y} L{x+60} {y+120}", "none", "#fff8c0", 36, op(.1)) for x, y in ((300, 0), (700, 0), (1000, 0)))
    b += stepanida(860, 880, 1.75, 1, arm=[(30, 40), (50, 20)], arm2=[(-10, 70), (-10, 100)]) + yev(300, 900, 1.35, 1, coat="#5a4a38", arm=[(30, 60), (50, 70)], arm2=[(-10, 80), (-20, 110)])
    return b


def broken_saplings():
    b = vgrad(0, 0, W, 900, "#c8dcb8", "#9ab880") + "".join(path(f"M{x} 900 L{x+8} 0", "none", c, w) for x, c, w in ((70, "#4a3a28", 56), (1500, "#4a3a28", 60), (1260, "#5a4a30", 30)))
    r = R(71)
    b += "".join(ell(r.uniform(0, W), r.uniform(0, 260), r.uniform(90, 200), r.uniform(50, 90), r.choice(["#5a8a3a", "#6a9a44", "#4a7a30"]), op(.85)) for _ in range(24)) + vgrad(0, 640, W, 260, "#6a8a3a", "#3a5a28") + tufts(72, 720, 890, 40, "#b8d878")
    b += path("M540 780 L560 560 L610 520 L580 600 L590 790 Z", "#6a4a2a") + path("M600 530 L700 470 L690 500 L620 560 Z", "#7a5a34") + "".join(ell(x, y, 40, 16, "#6a9a44", f'transform="rotate({a} {x} {y})"') for x, y, a in ((660, 480, -20), (700, 500, 10), (640, 520, -40)))
    b += "".join(path(f"M{x} {y} l{dx} {dy}", "none", "#7a5a34", 10) + ell(x + dx, y + dy, 30, 12, "#5a8a3a", f'transform="rotate({a} {x+dx} {y+dy})"') for x, y, dx, dy, a in ((900, 820, 130, 40, 20), (1000, 780, -90, 60, -30), (820, 760, 100, -20, 10), (1100, 840, 120, 30, 5), (400, 840, 100, 20, -10)))
    b += g(path("M-14 0 L-8 -120 L8 -150 L2 -90 L14 0 Z", "#6a4a2a") + path("M8 -150 L40 -170 L30 -140 Z", "#7a5a34"), 1160, 800, 1.3) + "".join(path(f"M{x} {y} l16 -10 l-4 18 Z", "#f4f0e0") for x, y in ((760, 700), (900, 720), (1230, 740)))
    b += yev(1380, 900, 1.6, -1, coat="#5a4a38", tilt=6, arm=[(-30, 70), (-50, 40)], arm2=[(-10, 80), (-20, 110)])
    return b


def village_husband():
    b = day_sky() + hill(500, "#9aaa68", 81, 16) + vgrad(0, 520, W, 380, "#8a9a50", "#5a6a34") + path("M0 760 C500 740 1000 750 1600 770 L1600 900 L0 900 Z", "#b8a070")
    def izba(x, y, s, wallc):
        return g(rect(-150, -140, 300, 140, wallc) + "".join(line(-150, -140 + i * 28, 150, -140 + i * 28, "#5a4028", 3) for i in range(5)) + path("M-180 -136 L0 -250 L180 -136 Z", "#bca050") + rect(-100, -100, 44, 44, "#d6e4ea") + rect(50, -100, 44, 44, "#d6e4ea") + rect(-18, -90, 36, 90, "#4a3020"), x, y, s)
    b += izba(300, 770, 1.1, "#8a6a44") + izba(1380, 760, 1.0, "#7a5a3a") + tree(1100, 770, 400, seed=82, leaf=("#6a8a3a", "#7a9a44", "#567a30"))
    b += peasant(760, 890, 1.75, 1, coat="#2f4a7a", hair="#2a1c14", moust="#2a1c14", wide=1.0, arm=[(30, 60), (70, 40)], arm2=[(-10, 80), (-20, 110)]) + g(rect(-4, -296, 10, 10, "#c8342c"), 760, 890, 1.0) + cap(760, 890, 1.75, 1, "#1c1c24")
    b += yev(1220, 870, .85, -1, coat="#5a4a38", arm=[(-20, 70), (-30, 90)], arm2=[(-10, 80), (-20, 110)])
    return b


def annensky_parlour():
    b = room("#7c8aa0", "#6e7c92", lit=True, night=True, seed=91, rugcol="#5a3a4a", curtain="#4a4a6a") + glow(800, 520, 700, "#ffc873", .3)
    b += sofa(520, 800, 420, "#7a4a5a") + g(table(0, 0, 330, 150, "#8a5a3c"), 1100, 700, 1.0) + samovar(1100, 700, .8) + lamp(980, 700, .7, "#e0a04a", halo=False)
    b += liza(480, 800, 1.5, 1, sit=True, tilt=6, arm=[(40, 50), (70, 60)], arm2=[(20, 70), (50, 80)]) + yev(790, 900, 1.65, -1, tilt=-4, arm=[(-30, 70), (-60, 60)], arm2=[(-10, 80), (-20, 110)])
    b += varvara(1320, 890, 1.45, -1, sit=True, seat="#4a2e1c", arm=[(-20, 60), (-40, 70)])
    return b


def ball_liza():
    b = vgrad(0, 0, W, 900, "#2a1a30", "#6a3a40", "#e8b878") + "".join(glow(x, y, r_, "#ffe0a0", .5) for x, y, r_ in ((300, 120, 260), (800, 90, 320), (1300, 120, 260)))
    b += "".join(g(rect(-3, 0, 6, 70, "#c8a050") + ell(0, 80, 90, 20, "#c8a050", op(.0)) + "".join(circ(dx, 78, 10, "#fff0b0") for dx in (-60, -30, 0, 30, 60)) + path("M-70 70 Q0 130 70 70", "none", "#c8a050", 5), x, 0, 1.2) for x in (300, 800, 1300))
    b += vgrad(0, 700, W, 200, "#6a4a34", "#2a1a14") + "".join(path(f"M{x} {y} L{x+60} {y+160}", "none", "#fff0b0", 80, op(.05)) for x, y in ((200, 100), (800, 100), (1300, 100)))
    b += "".join(g(woman(0, 0, 1, 1, dress=c, hair="#4a3a2a", style="bun", arm=[(10, 50), (50, 30)]) , x, y, .9) + g(man(0, 0, 1, -1, coat="#1c1c24", hair="#3a2a1c", style="short"), x + 140, y, .95) for x, y, c in ((260, 800, "#b8404a"), (1330, 800, "#5a7aa8")))
    b += liza(690, 900, 1.65, 1, dress="#e8e8f0", arm=[(60, 40), (110, 20)], arm2=[(20, 70), (50, 90)], tilt=-6) + yev(930, 900, 1.65, -1, coat="#1c1c24", arm=[(-60, 40), (-110, 20)], arm2=[(-20, 70), (-50, 90)], tilt=4)
    return b


def mother_patience():
    b = room("#8a7a6a", "#7a6a5c", lit=True, night=True, seed=101, rugcol="#4a2a3a", curtain="#5a3a4a") + glow(800, 560, 700, "#ffc873", .35)
    b += g(table(0, 0, 520, 170, "#7a5a3a"), 800, 660, 1.0) + cards(780, 650, 1.0) + lamp(1040, 660, 1.0, "#c8603c") + samovar(560, 660, .7)
    b += marya(540, 900, 1.65, 1, sit=True, seat="#4a2e1c", tilt=4, arm=[(50, 60), (100, 80)], arm2=[(30, 70), (80, 90)]) + yev(1070, 900, 1.65, -1, sit=True, seat="#4a2e1c", tilt=-4, arm=[(-50, 60), (-100, 80)], arm2=[(-30, 70), (-70, 90)])
    return b


def church_road():
    b = day_sky() + hill(480, "#9aaa68", 111, 16) + vgrad(0, 500, W, 400, "#8a9a50", "#5a6a34") + path("M0 700 C500 670 1000 690 1600 720 L1600 900 L0 900 Z", "#c0aa80")
    b += g(rect(-60, -260, 120, 260, "#f2ede0") + path("M-70 -260 L0 -380 L70 -260 Z", "#3a6a4a") + circ(0, -400, 18, GOLD) + rect(-110, -150, 50, 150, "#f2ede0") + path("M-120 -150 L-85 -200 L-50 -150 Z", "#3a6a4a") + rect(-12, -330, 24, 70, "#e4dac8") + rect(-6, -216, 12, 40, "#4a3a2a") + rect(60, -120, 120, 120, "#f2ede0") + path("M50 -120 L120 -176 L190 -120 Z", "#3a6a4a"), 1260, 560, 1.5)
    b += "".join(tree(x, y, h, seed=112 + i, leaf=("#6a8a3a", "#7a9a44", "#567a30")) for i, (x, y, h) in enumerate(((120, 700, 380), (520, 680, 300))))
    b += carriage(380, 880, 1.05, 1, body="#3a3a2a") + yev(400, 810, 1.0, 1, sit=True, arm=[(30, 40), (50, 30)])
    b += woman(0, 0, 1, 1, dress="#4a4a48", hair="#888", style="scarf", arm=[(14, 60), (30, 90)]) and g(woman(0, 0, 1, 1, dress="#4a4a48", hair="#8a8a8a", style="scarf", arm=[(14, 60), (30, 90)]), 900, 890, 1.35)
    b += g(stepanida(0, 0, 1, 1, dress="#b8403a", arm=[(18, 60), (34, 60)]) + g(circ(0, 0, 22, "#e8d4c0") + ell(0, 22, 22, 24, "#f2eee4"), 40, -150, 1.0), 1060, 890, 1.45)
    return b


def ledger_debts():
    b = room("#8a8a70", "#7c7c64", rugcol="#4a3a4a") + glow(800, 520, 700, "#ffd890", .2)
    b += g(rect(-320, 0, 640, 24, "#4a2e1c", 5) + rect(-300, 24, 26, 180, "#4a2e1c") + rect(274, 24, 26, 180, "#4a2e1c"), 800, 640, 1.0) + ledger(640, 610, .7) + paper(860, 600, 130, 90, 8, True) + paper(980, 620, 120, 84, -10, True) + lamp(1100, 640, 1.0, "#2a6a3a")
    b += yev(520, 900, 1.7, 1, sit=True, seat="#4a2e1c", tilt=10, arm=[(60, 80), (120, 100)], arm2=[(30, 80), (90, 100)]) + liza(1280, 900, 1.65, -1, arm=[(-60, 50), (-110, 40)], arm2=[(-10, 70), (-20, 100)], tilt=-6)
    return b


def wagonette_horse():
    b = vgrad(0, 0, W, 520, "#8a9ab0", "#d8d0b8") + hill(480, "#8a8a50", 121, 16) + vgrad(0, 500, W, 400, "#8a8a48", "#5a5a30") + path("M0 720 C500 700 1000 710 1600 740 L1600 900 L0 900 Z", "#b8a070")
    b += "".join(tree(x, y, h, seed=122 + i, leaf=("#d8a830", "#c88a28", "#b87a28")) for i, (x, y, h) in enumerate(((150, 720, 420), (1480, 700, 380))))
    b += g(horse(0, 0, 1.2, 1, col="#6a3c24"), 1000, 820, 1.0, 1, 'transform="rotate(-8 1000 820)"') if False else f'<g transform="rotate(-10 1100 860)">{horse(1100, 860, 1.25, -1, col="#6a3c24")}</g>'
    b += wagonette(560, 860, 1.5, 1) + liza(520, 780, 1.4, 1, arm=[(40, 20), (90, -20)], arm2=[(-10, 40), (-30, 10)], tilt=-10)
    b += "".join(path(f"M{x} {y} q8 -10 18 0 q-8 12 -18 0 Z", "#d8a02c", e=op(.9)) for x, y in ((300, 300), (800, 220), (1200, 340), (400, 560)))
    return b


def liza_window():
    b = room("#aab4a8", "#9ca698", win=False, rugcol="#6a4a4a") + window(950, 100, 420, 480, ("#a8d0e8", "#e8ecd8"), rain=False, seed=131, curtain="#8a5a5a", garden=True)
    b += glow(1160, 340, 700, "#fff0c0", .3) + yev(1180, 540, .5, -1, coat="#5a4a38", arm=[(-10, 60), (-20, 80)])
    b += g(rect(-90, 0, 180, 14, "#4a2e1c", 4) + rect(-80, 14, 12, 90, "#4a2e1c") + rect(68, 14, 12, 90, "#4a2e1c"), 640, 680, 1.3) + chair(760, 900, 1.7, "#4a2e1c", -1)
    b += liza(740, 900, 1.8, -1, sit=True, seat=None, tilt=-6, arm=[(-40, 70), (-70, 90)], arm2=[(-20, 70), (-50, 90)]) + g(path("M0 0 L40 -20 L80 0 L60 30 L10 24 Z", "#e8e0d0") + path("M20 -10 L60 -4", "none", "#c8bca0", 3), 620, 600, 1.2)
    return b


def terrace_coffee():
    b = vgrad(0, 0, W, 900, "#cfe2ea", "#f4eed8") + vgrad(0, 560, W, 340, "#9a9a82", "#6a6a58") + rect(0, 560, W, 10, "#6a6a58")
    b += "".join(rect(x, 60, 16, 500, "#e4dcc8") for x in (60, 520, 980, 1480)) + rect(0, 60, W, 22, "#e4dcc8") + "".join(ell(x, 600 + (k % 2) * 20, 130, 54, "#5a8a44") for k, x in enumerate(range(100, 1600, 240))) + glow(800, 300, 900, "#fff6d0", .3)
    b += g(table(0, 0, 640, 160, "#f2ede0"), 800, 720, 1.0) + samovar(900, 720, .8) + "".join(cup(x, 720, 1.1) for x in (640, 740, 1040)) + g(ell(0, 0, 40, 16, "#e8d8b0") + rect(-26, -40, 52, 40, "#f2ede0", 6), 780, 716, 1.0)
    b += marya(420, 900, 1.45, 1, sit=True, seat="#6a4a2c", arm=[(40, 50), (70, 60)]) + uncle(1220, 900, 1.45, -1, sit=True, seat="#6a4a2c", arm=[(-30, 60), (-60, 70)]) + liza(1020, 900, 1.5, -1, sit=True, seat="#6a4a2c", arm=[(-30, 50), (-60, 60)]) if False else \
        marya(420, 900, 1.45, 1, sit=True, seat="#6a4a2c", arm=[(40, 50), (70, 60)]) + uncle(1260, 900, 1.45, -1, sit=True, seat="#6a4a2c", arm=[(-30, 60), (-60, 70)]) + liza(620, 900, 1.5, 1, sit=True, seat="#6a4a2c", arm=[(40, 50), (70, 60)])
    b += yev(1030, 900, 1.5, -1, coat="#5a4a38", arm=[(-30, 60), (-40, 90)], arm2=[(-10, 80), (-20, 110)])
    return b


def house_cleaning():
    b = day_sky() + hill(500, "#9aaa68", 141, 16) + vgrad(0, 520, W, 380, "#7a9a4a", "#4a6a30") + tufts(142, 700, 890, 40, "#a8c868")
    b += house(1210, 640, 1.9, wall_="#e8dcc0", roof="#6a4a3a") + tree(130, 760, 440, seed=143, leaf=("#6a8a3a", "#7a9a44", "#567a30"))
    b += line(300, 300, 760, 300, "#4a3a28", 8) + line(300, 300, 300, 780, "#4a3a28", 10) + line(760, 300, 760, 780, "#4a3a28", 10) + path("M330 310 L730 310 L730 560 L330 560 Z", "#a8403a") + "".join(line(330, 330 + i * 24, 730, 330 + i * 24, "#e8c870", 6) for i in range(9)) + path("M330 310 L730 310", "none", "#6a2a24", 8)
    b += g(rect(-60, -10, 120, 14, "#6a4a2c", 4) + rect(-50, -70, 100, 60, "#7a4a5a", 8) + rect(-50, 4, 8, 44, "#4a2e1c") + rect(42, 4, 8, 44, "#4a2e1c"), 920, 820, 1.3) + chair(1010, 880, 1.2) + chair(840, 880, 1.2, flip=-1)
    b += woman(0, 0, 1, 1, dress="#8a5a4a", hair="#4a3a2a", style="scarf", arm=[(30, 60), (70, 20)], arm2=[(20, 70), (60, 0)]) and g(woman(0, 0, 1, 1, dress="#8a5a4a", hair="#4a3a2a", style="scarf", arm=[(30, 30), (90, -40)], arm2=[(20, 40), (80, -20)]), 560, 890, 1.45) + g(line(0, 0, 70, -70, "#3a2a1c", 8) + ell(78, -78, 36, 14, "#3a2a1c", 'transform="rotate(-40 78 -78)"'), 640, 760, 1.0)
    b += pail(420, 890, 1.2) + yev(1000, 880, 1.2, 1, coat="#5a4a38", arm=[(30, 60), (50, 90)]) + g(peasant(0, 0, 1, 1, coat="#6a7a5a", arm=[(30, 50), (60, 70)]), 1380, 900, 1.2)
    return b


def doorway_pail():
    b = wall("#8a7a62", "#7a6a52", "#3a251c", 700)
    b += rect(520, 100, 560, 800, "#2a1a14", 6) + rect(550, 130, 500, 770, "#d8c8a0") + glow(800, 400, 520, "#fff0c0", .35) + path("M550 900 L1050 900 L1030 820 L570 820 Z", "#4a3a2c", e=op(.4)) + ell(800, 880, 220, 30, "#7a6a58", op(.55))
    b += stepanida(780, 900, 2.05, 1, dress="#8a3228", arm=[(30, 80), (70, 100)], arm2=[(10, 70), (0, 110)]) + pail(900, 890, 1.0)
    b += yev(300, 920, 1.85, 1, coat="#5a4a38", tilt=-8, arm=[(20, 60), (30, 80)], arm2=[(-10, 80), (-20, 120)]) + pince(430, 700, .9, 40)
    b += "".join(path(f"M{x} {y} q10 -16 20 0 q-10 14 -20 0Z", "#9ab0c0", e=op(.6)) for x, y in ((620, 880), (700, 860), (900, 870), (980, 850)))
    return b


def terrace_mothers():
    b = vgrad(0, 0, W, 900, "#c4d4dc", "#ece8d8") + vgrad(0, 580, W, 320, "#9a9a82", "#6a6a58") + rect(0, 580, W, 10, "#6a6a58")
    b += "".join(rect(x, 80, 16, 500, "#e4dcc8") for x in (60, 560, 1060, 1500)) + rect(0, 80, W, 20, "#e4dcc8") + "".join(ell(x, 620 + (k % 2) * 20, 130, 54, "#5a8a44") for k, x in enumerate(range(100, 1600, 240)))
    b += "".join(line(x, 100, x - 60, 900, "#a8b8c8", 3, op(.45)) for x in range(0, 1700, 70))
    b += g(table(0, 0, 640, 160, "#f2ede0"), 800, 730, 1.0) + g(path("M-26 0 L-22 -70 L22 -70 L26 0 Z", "#f2ede0") + path("M22 -56 q22 6 8 32", "none", "#e0dace", 5), 800, 726, 1.0) + cup(660, 730, 1.0) + cup(940, 730, 1.0)
    b += marya(420, 900, 1.5, 1, sit=True, seat="#6a4a2c", tilt=6, arm=[(50, 40), (90, 20)]) + varvara(1240, 900, 1.5, -1, sit=True, seat="#6a4a2c", tilt=-6, arm=[(-50, 40), (-90, 20)])
    b += liza(800, 900, 1.5, 1, sit=True, seat="#6a4a2c", arm=[(30, 60), (60, 70)]) + yev(1000, 890, 1.5, -1, sit=True, seat="#6a4a2c", tilt=10, arm=[(-30, 60), (-40, 80)], arm2=[(-10, 70), (-30, 80)])
    return b


def study_smoking():
    b = room("#7a7a64", "#6e6e58", win=False, rugcol="#4a3a4a") + window(1020, 100, 380, 440, ("#a8b8c0", "#d8dcd0"), rain=False, seed=151, curtain="#5a3a3a", garden=True)
    b += g(stepanida(0, 0, 1, 1, arm=[(18, 60), (34, 60)]), 1190, 520, .26)
    b += g(rect(-300, 0, 600, 24, "#4a2e1c", 5) + rect(-280, 24, 26, 180, "#4a2e1c") + rect(254, 24, 26, 180, "#4a2e1c"), 640, 640, 1.0) + g(ell(0, 0, 60, 14, "#8a6a4a") + "".join(rect(-30 + i * 14, -10 - (i % 3) * 5, 10, 4, "#f4efe2") for i in range(6)), 560, 630, 1.0)
    b += "".join(ell(700 + k * 16, 520 - k * 38, 26 + k * 7, 15 + k * 3, "#d8d8e0", op(f"{.4 - k * .05:.2f}")) for k in range(6))
    b += yev(700, 900, 1.75, 1, sit=True, seat="#4a2e1c", tilt=10, arm=[(60, 70), (120, 90)], arm2=[(30, 90), (60, 20)])
    return b


def estate_office():
    b = wall("#9a8a68", "#8a7a58", "#3a2a1c", 680) + window(1180, 120, 280, 340, ("#b8c8d0", "#e8ecd8"), rain=False, seed=161, curtain=None, garden=True)
    b += g(rect(-260, 0, 520, 22, "#5a3a24", 5) + rect(-240, 22, 22, 170, "#5a3a24") + rect(218, 22, 22, 170, "#5a3a24"), 700, 700, 1.0) + samovar(820, 700, .9) + paper(520, 668, 110, 70, 4, True) + ledger(960, 690, .5)
    b += vasily(600, 900, 1.65, 1, arm=[(30, 20), (60, -70)], arm2=[(10, 20), (40, -80)], tilt=-6) + cap(600, 900, 1.65, 1, "#3a3028")
    b += g(peasant(0, 0, 1, 1, coat="#8a7a5a", hair="#4a3622", arm=[(20, 60), (40, 100)], arm2=[(-10, 80), (-20, 110)]), 1000, 900, 1.5) + yev(1300, 900, 1.65, -1, coat="#5a4a38", tilt=6, arm=[(-30, 60), (-40, 90)], arm2=[(-10, 80), (-20, 110)])
    return b


def trinity_roundelay():
    b = day_sky() + hill(460, "#9aaa68", 171, 16) + vgrad(0, 480, W, 420, "#7aa04a", "#4a6a30") + tufts(172, 640, 890, 60, "#a8d868")
    b += house(1220, 640, 1.7, wall_="#e8dcc0", roof="#6a4a3a") + "".join(tree(x, y, h, seed=173 + i, leaf=("#6a8a3a", "#7a9a44", "#567a30")) for i, (x, y, h) in enumerate(((100, 720, 400), (400, 700, 340))))
    cols = ["#c8403a", "#e8c050", "#3a7ab8", "#e87a9a", "#8a5ab0", "#4a9a5a", "#e87a3a", "#c84a7a"]
    for i in range(8):
        a = i * 2 * math.pi / 8
        x, y = 640 + 230 * math.cos(a), 800 + 56 * math.sin(a)
        b += g(woman(0, 0, 1, 1 if math.cos(a) < 0 else -1, dress=cols[i], hair="#c0342c" if i % 2 else "#4a3a2a", style="scarf", arm=[(30, 40), (60, 10)], arm2=[(-20, 40), (-50, 10)]), x, y, 1.0 + .18 * math.sin(a))
    b += "".join(g(man(0, 0, 1, 1, coat="#2f4a7a", hair="#4a3622", style="short"), x, y, s) for x, y, s in ((150, 880, 1.05), (240, 870, .95)))
    b += marya(1000, 890, 1.0, 1, arm=[(30, 60), (60, 70)]) + varvara(1100, 890, 1.0, 1, arm=[(30, 60), (60, 70)]) + liza(1230, 890, 1.05, -1, dress="#6a9ae0", arm=[(-30, 60), (-50, 80)])
    b += g(path("M-40 0 C-40 -40 40 -40 40 0 Z", "#c8404a") + line(0, 0, 0, 60, "#3a2a1c", 3), 1000, 770, 1.0) + yev(1420, 880, 1.2, -1, coat="#5a4a38", arm=[(-30, 60), (-40, 90)])
    return b


def window_watching():
    b = wall("#8a7a62", "#7a6a52", "#3a251c", 780)
    b += window(480, 90, 640, 600, ("#a8d0e8", "#e8f0d8"), rain=False, seed=181, curtain="#7a4a4a", garden=False) + vgrad(480, 460, 640, 230, "#7aa04a", "#4a6a30")
    cols = ["#c8403a", "#e8c050", "#3a7ab8", "#e87a9a", "#8a5ab0"]
    b += "".join(g(woman(0, 0, 1, 1, dress=cols[i], hair="#c0342c" if i % 2 else "#4a3a2a", style="scarf", arm=[(30, 40), (60, 10)], arm2=[(-20, 40), (-50, 10)]), 590 + i * 100, 640 + 14 * math.sin(i), .36) for i in range(5))
    b += g(woman(0, 0, 1, 1, dress="#e8c050", hair="#c0342c", style="scarf"), 800, 660, .42)
    b += yev(400, 920, 2.0, 1, coat="#2f3a52", tilt=-10, arm=[(70, 20), (120, -40)], arm2=[(30, 70), (90, 20)])
    return b


def match_finger():
    b = room("#6a6a58", "#5e5e4c", lit=False, night=True, win=True, seed=191, rugcol="#3a2a3a") + glow(800, 520, 600, "#ffc873", .3)
    b += g(rect(-300, 0, 600, 24, "#4a2e1c", 5) + rect(-280, 24, 26, 180, "#4a2e1c") + rect(254, 24, 26, 180, "#4a2e1c"), 780, 660, 1.0)
    b += yev(780, 900, 1.9, 1, sit=True, seat="#4a2e1c", tilt=6, arm=[(60, 60), (140, 40)], arm2=[(40, 80), (130, 60)])
    b += glow(940, 560, 160, "#ff9a3a", .6) + g(path("M0 0 C-6 -16 6 -22 0 -40 C12 -22 16 -10 0 0 Z", "#ffd04a") + rect(-2, 0, 4, 30, "#e8d0a0"), 940, 560, 1.2) + "".join(ell(950 + k * 8, 520 - k * 30, 14 + k * 4, 9 + k * 2, "#c8c8d0", op(f"{.5 - k * .1:.2f}")) for k in range(4))
    return b


def steward_tea():
    b = wall("#9a8a68", "#8a7a58", "#3a2a1c", 680) + window(1200, 110, 260, 340, ("#b8c8d0", "#e8ecd8"), rain=False, seed=201, curtain="#8a3a3a", garden=True)
    b += g(table(0, 0, 560, 160, "#e8dcc0"), 700, 710, 1.0) + samovar(640, 710, .9) + cup(800, 710, 1.1) + cup(900, 710, 1.1) + cup(520, 710, 1.1)
    b += vasily(440, 900, 1.6, 1, sit=True, seat="#5a3a24", arm=[(50, 50), (110, 40)], coat="#3a4a6a") + g(woman(0, 0, 1, -1, dress="#8a4a5a", hair="#4a3a2a", style="bun", sit=True, seat="#5a3a24", arm=[(20, 60), (50, 70)]), 960, 900, 1.5)
    b += g(woman(0, 0, 1, 1, dress="#6a8a5a", hair="#8a8a8a", style="scarf", wide=1.3, sit=True, seat="#5a3a24"), 760, 900, 1.4) + yev(1320, 900, 1.6, -1, coat="#5a4a38", tilt=-4, arm=[(-30, 60), (-40, 90)], arm2=[(-10, 80), (-20, 110)])
    return b


def meadow_fall():
    b = day_sky() + hill(460, "#9aaa68", 211, 16) + vgrad(0, 480, W, 420, "#7aa04a", "#4a7a34") + flowers(212, 0, W, 560, 880, 110, ("#c8404c", "#e8a0c0", "#f4f0e8", "#e8d870")) + tufts(213, 640, 890, 40, "#a8d868")
    b += path("M-100 700 Q400 680 800 720 T1700 700 L1700 740 Q1200 780 700 750 T-100 740 Z", "#6a8a40", e=op(.7))
    b += liza(560, 880, 1.45, 1, sit=True, tilt=-8, arm=[(60, 70), (100, 100)], arm2=[(20, 80), (60, 100)]) + yev(860, 900, 1.65, -1, coat="#5a4a38", tilt=10, arm=[(-50, 100), (-90, 130)], arm2=[(-20, 90), (-30, 130)])
    b += varvara(1400, 840, .85, -1, arm=[(-20, 60), (-40, 70)]) + "".join(g(rect(-3, 0, 6, 30, "#3a6a2a") + circ(0, -4, 14, "#c8404c"), x, y, 1.0) for x, y in ((300, 860), (360, 850)))
    return b


def drawing_room_varvara():
    b = room("#8a8460", "#7c7656", lit=True, night=True, seed=221, rugcol="#5a2a3c") + glow(800, 520, 700, "#ffc873", .3)
    b += rect(1180, 190, 200, 470, "#3a2a1c") + rect(1192, 202, 176, 458, "#5a4030") + glow(1290, 420, 300, "#ffe8a0", .25)
    b += sofa(520, 800, 420, "#5a2a3c") + g(table(0, 0, 360, 150, "#7a5a3c"), 800, 680, 1.0) + lamp(850, 680, 1.0, "#e0a04a", halo=False)
    b += yev(520, 790, 1.6, 1, sit=True, tilt=8, arm=[(60, 70), (120, 90)], arm2=[(20, 80), (60, 100)]) + varvara(1060, 900, 1.8, -1, tilt=-8, arm=[(-40, 70), (-70, 60)], arm2=[(-10, 80), (-20, 110)])
    return b


def knitting_lamp():
    b = wall("#6a5a6a", "#5e4e5e", "#2a1e22", 680) + window_night(1200, 110, 260, 340, 231)
    b += bed(520, 840, 2.0, quilt="#7a3a4a") + g(ell(0, 0, 40, 26, "#9a7a52") + circ(-6, 6, 30, "#e4b89a") + path("M-30 0 C-24 -30 20 -34 34 -4 C16 -10 -10 -6 -22 10 Z", "#9a7a52"), 330, 540, 1.5)
    b += g(rect(-200, 0, 400, 20, "#4a2e1c", 5), 1000, 700, 1.0) + g(rect(-60, -80, 120, 80, "#f4efe2", 3) + "".join(line(-50, -66 + i * 14, 50, -66 + i * 14, "#6a5a52", 2) for i in range(5)), 940, 700, 1.0) + lamp(1060, 700, 1.0, "#c8603c")
    b += varvara(1180, 900, 1.8, -1, sit=True, seat="#4a2e1c", tilt=8, arm=[(-40, 70), (-90, 80)], arm2=[(-20, 80), (-60, 90)]) + g(path("M-110 0 L110 0 L90 60 L-90 60 Z", "#b8342c") + "".join(line(-100 + i * 20, 8, -90 + i * 20, 54, "#8a2020", 3) for i in range(11)), 1020, 800, 1.2)
    b += yev(760, 900, 1.85, 1, coat="#2f3a52", tilt=8, arm=[(30, 70), (-10, 100)], arm2=[(-10, 80), (-20, 120)])
    return b


def bedside_hands():
    b = wall("#6a5a6a", "#5e4e5e", "#2a1e22", 700) + glow(900, 420, 900, "#ffc873", .3) + lamp(1420, 700, 1.1, "#c8603c")
    b += g(g(rect(-180, -120, 360, 34, "#4a2e1c", 6) + rect(-190, -190, 16, 190, "#4a2e1c") + rect(-170, -150, 340, 70, "#f0ebe0", 14) + path("M-70 -140 C-20 -176 140 -176 170 -140 L170 -86 L-70 -86 Z", "#7a3a4a") + ell(-110, -158, 56, 22, "#f4efe2"), 0, 0, 1.0), 560, 860, 3.3)
    b += g(circ(0, 0, 38, "#ecd0b4") + path("M-34 -6 C-28 -44 36 -46 42 -6 C30 -26 -20 -26 -30 6 Z", "#9a7a52") + path("M-16 4 q5 4 10 0 M8 4 q5 4 10 0", "none", "#5a4a3a", 3) + path("M-12 22 q14 7 28 0", "none", "#a8785a", 3), 400, 520, 3.3)
    b += yev(1150, 900, 2.0, -1, sit=True, seat="#4a2e1c", tilt=22, arm=[(-70, 60), (-190, 30)], arm2=[(-40, 70), (-130, 40)])
    return b


def bedside_reading():
    b = wall("#aab4a8", "#9ca698", "#4a3a2c", 680) + window(1140, 100, 340, 420, ("#a8d0e8", "#e8ecd8"), rain=False, seed=241, curtain="#8a5a5a", garden=True) + glow(1300, 300, 700, "#fff0c0", .25)
    b += bed(560, 850, 2.0, quilt="#8a6a7a", sheet="#f0ebe0") + g(ell(0, 0, 40, 26, "#9a7a52") + circ(-6, 6, 30, "#e4b89a") + path("M-30 0 C-24 -30 20 -34 34 -4 C16 -10 -10 -6 -22 10 Z", "#9a7a52"), 360, 560, 1.5)
    b += chair(980, 900, 1.8, "#4a2e1c", -1) + yev(940, 900, 1.8, -1, sit=True, seat=None, tilt=6, arm=[(-60, 60), (-110, 70)], arm2=[(-30, 70), (-80, 80)]) + g(rect(-50, -36, 100, 70, "#6a3a3a", 4) + rect(-44, -30, 44, 58, "#f4efe2") + rect(2, -30, 44, 58, "#f4efe2"), 770, 690, 1.0)
    return b


def hazel_bush():
    b = vgrad(0, 0, W, 900, "#d0e4c8", "#a8c890") + glow(800, 60, 700, "#fff8c8", .5)
    r = R(251)
    b += "".join(path(f"M{x} 900 L{x+8} 0", "none", c, w) for x, c, w in ((120, "#4a3a28", 52), (1480, "#4a3a28", 56), (1000, "#5a4a30", 26)))
    b += "".join(ell(r.uniform(0, W), r.uniform(0, 260), r.uniform(90, 200), r.uniform(50, 90), r.choice(["#5a8a3a", "#6a9a44", "#4a7a30"]), op(.85)) for _ in range(24)) + vgrad(0, 620, W, 280, "#6a8a3a", "#3a5a28") + tufts(252, 700, 890, 40, "#b8d878")
    b += "".join(g(woman(0, 0, 1, -1, dress=c, hair="#c0342c" if i != 1 else "#8a8a8a", style="scarf", arm=[(14, 40), (30, 80)]), x, y, s) + sack(x + 30, y - 40, s * 1.1) for i, (x, y, s, c) in enumerate(((1000, 700, .75, "#a8403a"), (1120, 720, .8, "#4a4a48"), (1250, 700, .75, "#6a6a5a")))) if False else \
        "".join(g(woman(0, 0, 1, -1, dress=c, hair=h, style="scarf", arm=[(14, 40), (30, 80)]), x, y, s) for (x, y, s, c, h) in ((1000, 700, .75, "#a8403a", "#c0342c"), (1120, 720, .8, "#4a4a48", "#8a8a8a"), (1250, 700, .75, "#6a6a5a", "#4a3a2a"))) + "".join(sack(x, y, s) for x, y, s in ((1060, 690, .8), (1190, 710, .85), (1310, 690, .8)))
    b += "".join(ell(x, y, r_, rr, c) for x, y, r_, rr, c in ((300, 780, 240, 150, "#4e7a34"), (480, 800, 200, 130, "#5a8a3a"), (160, 800, 180, 120, "#3e6a2c"))) + "".join(ell(r.uniform(120, 560), r.uniform(700, 840), 10, 14, "#c8b068") for _ in range(10))
    b += yev(430, 900, 1.55, 1, coat="#5a4a38", tilt=12, arm=[(40, 40), (80, 10)], arm2=[(10, 70), (30, 100)])
    return b


def hard_labour():
    b = day_sky() + glow(1300, 90, 320, "#fff4c8", .5) + hill(480, "#9aaa68", 261, 16) + wheat_field(500, 262, ("#d8b858", "#c49a38", "#e8cc70"))
    b += "".join(path(f"M{x} {y} q60 -26 120 0", "none", "#e8cc70", 14) for x, y in ((200, 780), (520, 830), (860, 760), (1240, 820)))
    b += "".join(g(man(0, 0, 1, -1, coat="#c8b8a0", hair="#4a3622", style="short", arm=[(-40, 40), (-90, 40)]), x, y, s) for x, y, s in ((1220, 720, .7), (1360, 740, .7)))
    b += g(line(0, 0, 220, -330, "#5a3a24", 10) + path("M200 -310 C320 -330 400 -290 420 -230 C360 -270 300 -280 210 -270 Z", "#9a9aa4"), 760, 900, 1.2, -1) if False else ""
    b += yev(700, 900, 1.9, 1, coat="#c8b8a0", tilt=-10, arm=[(70, 40), (150, 20)], arm2=[(40, 70), (120, 60)]) + g(line(0, 0, 200, -140, "#5a3a24", 8) + path("M190 -130 C260 -190 330 -160 340 -120 C300 -140 260 -140 200 -110 Z", "#a0a0a8"), 700, 760, 1.0, 1) + sheaf(1000, 880, 1.2) + sheaf(1100, 890, 1.1)
    b += "".join(g(rect(-3, 0, 6, 40, "#6a4a2a") + circ(0, 0, 3, "#6a4a2a"), x, y, 1.0) for x, y in ((520, 880), (560, 890)))
    return b


def rain_village():
    b = vgrad(0, 0, W, 900, "#586068", "#8a9298", "#a8aca8") + "".join(ell(x, y, rx, 40, c, op(.7)) for x, y, rx, c in ((200, 100, 300, "#3a424a"), (800, 60, 400, "#4a525a"), (1300, 120, 360, "#2a3038")))
    b += vgrad(0, 520, W, 380, "#5a6a44", "#3a4a2c") + path("M0 700 C500 680 1000 690 1600 720 L1600 900 L0 900 Z", "#6a5a44") + ell(500, 820, 260, 24, "#8a9aa0", op(.6)) + ell(1180, 850, 300, 28, "#8a9aa0", op(.6))
    def izba(x, y, s, wallc):
        return g(rect(-150, -140, 300, 140, wallc) + path("M-180 -136 L0 -250 L180 -136 Z", "#6a5a30") + rect(-100, -100, 44, 44, "#aebcc4") + rect(50, -100, 44, 44, "#aebcc4") + rect(-18, -90, 36, 90, "#3a2418"), x, y, s)
    b += izba(300, 700, 1.1, "#6a5438") + izba(1300, 690, 1.0, "#5a4430") + tree(880, 700, 340, seed=271, leaf=("#3a5a2c", "#46662e", "#2e4a24"))
    b += cow(620, 800, 1.1, 1) + cow(1000, 790, .9, -1, col="#7a4a2a")
    b += "".join(g(woman(0, 0, 1, f, dress=c, hair="#8a8a8a", style="scarf", arm=[(30, 50), (70, 20)], arm2=[(-20, 40), (-50, 10)]), x, y, s) for x, y, s, c, f in ((400, 860, 1.1, "#7a4a3a", 1), (840, 880, 1.2, "#5a5a6a", -1), (1450, 870, 1.15, "#8a5a4a", -1)))
    b += rain(272, 380, .6, "#e0e8ee")
    return b


def hut_in_rain():
    b = vgrad(0, 0, W, 900, "#6a603c", "#3a3020") + "".join(line(x, 0, x - 20, 900, "#8a7a44", 8, op(.6)) for x in range(40, 1600, 54))
    b += path("M0 0 L0 900 L240 900 L300 140 L1300 140 L1360 900 L1600 900 L1600 0 Z", "#4a3c24") + "".join(line(x, 0, x - 14, 140, "#8a7a44", 6) for x in range(60, 1600, 30))
    b += path("M300 140 L1300 140 L1360 900 L240 900 Z", "#b8c4c8") + vgrad(300, 140, 1000, 340, "#5a6a70", "#8a9aa0") + "".join(line(x, 150, x - 20, 480, "#e8eef4", 2, op(.5)) for x in range(320, 1300, 30))
    b += "".join(rain(280 + i, 40, .6, "#e0e8ee") for i in range(1)) + rect(240, 620, 1120, 280, "#3a2e1c") + path("M300 620 L1300 620 L1360 900 L240 900 Z", "#6a5a38", e=op(.5)) + path("M640 900 C700 800 800 780 900 760 L980 760 C900 800 800 840 780 900 Z", "#7a6a48", e=op(.9)) + rect(0, 780, 1600, 120, "#2a2014", 0, op(.6))
    b += "".join(path(f"M{x} {y} q-6 -14 6 -28 q14 14 4 28 Z", "#8aa8c0", e=op(.8)) for x, y in ((480, 190), (1000, 200), (740, 170)))
    b += yev(560, 900, 1.8, 1, sit=True, seat=None, tilt=10, arm=[(60, 80), (130, 100)], arm2=[(30, 90), (80, 110)], coat="#5a4a38")
    b += g(ell(0, 0, 18, 8, "#2a2014") + ell(10, -2, 8, 5, "#2a2014") + ell(-10, -4, 4, 3, "#2a2014") + ell(-2, -8, 4, 3, "#2a2014") + ell(6, -9, 4, 3, "#2a2014") + ell(16, -6, 3, 3, "#2a2014"), 900, 860, 2.4) + ell(900, 868, 50, 10, "#8aa8c0", op(.45))
    return b


def liza_doorway():
    b = room("#6a6a58", "#5e5e4c", night=True, win=True, seed=281, rugcol="#3a2a3a") + glow(800, 520, 700, "#ffc873", .25)
    b += lamp(500, 700, 1.0, "#c8603c") + g(rect(-160, 0, 320, 20, "#4a2e1c", 5) + rect(-140, 20, 20, 160, "#4a2e1c") + rect(120, 20, 20, 160, "#4a2e1c"), 500, 700, 1.0)
    b += rect(1180, 150, 260, 560, "#3a2a1c") + rect(1194, 164, 232, 546, "#e8d8a8") + glow(1310, 440, 400, "#fff0c0", .35)
    b += yev(780, 900, 1.8, 1, tilt=10, arm=[(60, 60), (110, 20)], arm2=[(30, 80), (60, 20)]) + liza(1290, 900, 1.65, -1, dress="#e4e0e8", arm=[(-50, 50), (-90, 40)], arm2=[(-10, 70), (-20, 100)], tilt=6)
    return b


def uncle_confession():
    b = room("#6a6a58", "#5e5e4c", night=True, win=False, rugcol="#3a2a3a") + window(1090, 100, 300, 360, ("#2a3038", "#4a525a"), rain=True, seed=291, curtain="#4a3a4a", garden=False) + glow(800, 560, 700, "#ffc873", .3)
    b += lamp(800, 700, 1.0, "#c8603c") + g(table(0, 0, 330, 150, "#6a4a30"), 800, 700, .9)
    b += uncle(520, 900, 1.7, 1, sit=True, seat="#7a3a30", coat="#7a6a8a", arm=[(60, 60), (110, 80)], arm2=[(30, 90), (70, 100)]) + yev(1080, 900, 1.7, -1, sit=True, seat="#4a2e1c", tilt=14, coat="#2f3a52", arm=[(-50, 100), (-100, 130)], arm2=[(-20, 100), (-40, 130)])
    return b


def rain_window():
    b = room("#4a4a44", "#3e3e38", night=True, win=False, rugcol="#2a1e2a") + window(520, 100, 560, 560, ("#2a3038", "#4a525a"), rain=True, seed=292, curtain="#3a2a3a", garden=False) + glow(800, 760, 700, "#ffc873", .25)
    b += g(stepanida(0, 0, 1, 1, arm=[(18, 60), (34, 60)]), 800, 560, .62) + ell(800, 380, 90, 200, "#aab8c0", op(.12))
    b += yev(300, 900, 1.9, 1, coat="#2f3a52", tilt=-10, arm=[(60, 100), (110, 140)], arm2=[(30, 100), (70, 140)]) + uncle(1330, 900, 1.6, -1, sit=True, seat="#7a3a30", coat="#7a6a8a", arm=[(-40, 60), (-70, 80)], arm2=[(-20, 90), (-40, 100)])
    return b


def crimea_coast():
    b = vgrad(0, 0, W, 560, "#7cbce6", "#cfe6f2", "#f4ecd4") + glow(1300, 110, 340, "#fff4c8", .5) + sea(420, 700, cols=("#3a86b6", "#2a6a9a"), seed=301)
    b += path("M0 540 C300 480 700 520 1000 500 C1300 480 1500 500 1600 470 L1600 900 L0 900 Z", "#8a9a68") + vgrad(0, 620, W, 280, "#c8b890", "#8a7a5a") + rect(0, 780, W, 120, "#d8cca8") + rect(0, 780, W, 10, "#a89868")
    b += "".join(cypress(x, 760, h, "#2f4a34") for x, h in ((140, 380), (210, 300), (1450, 420), (1530, 320)))
    b += "".join(g(rect(-60, -50, 120, 50, "#f2ede0") + path("M-70 -48 L0 -96 L70 -48 Z", "#b8603a"), x, y, s) for x, y, s in ((700, 640, .9), (860, 620, .75), (1000, 610, .65)))
    b += "".join(rect(x, 780, 10, 60, "#8a7a5a") for x in range(0, 1600, 160)) + rect(0, 786, W, 8, "#8a7a5a")
    b += liza(760, 890, 1.55, 1, dress="#e8e4ec", arm=[(40, 60), (80, 30)], arm2=[(10, 80), (20, 110)]) + g(path("M-60 -6 C-50 -90 60 -90 70 -6 Z", "#c8404a") + line(0, -70, 0, 24, "#3a2a1c", 3), 830, 660, 1.0) + yev(1020, 890, 1.6, 1, coat="#e8e0d0", arm=[(30, 60), (60, 70)])
    b += sail(380, 480, 1.0) + sail(480, 490, .8)
    return b


def election_road():
    b = vgrad(0, 0, W, 540, "#9cc8e6", "#e0ecf0", "#f6ecd0") + hill(500, "#c8a040", 311, 20) + vgrad(0, 520, W, 380, "#a8943c", "#5a4a24") + path("M0 700 C400 680 1000 700 1600 740 L1600 900 L0 900 Z", "#c0a870")
    b += "".join(tree(x, y, h, seed=312 + i, leaf=("#d8a830", "#c88a28", "#e8c040")) for i, (x, y, h) in enumerate(((100, 720, 470), (1500, 700, 440), (1300, 690, 360))))
    b += carriage(420, 890, 1.45, 1, body="#2a3a4a") + yev(380, 780, 1.1, 1, sit=True, coat="#2f3a52", arm=[(30, 40), (60, 20)]) + horse(980, 890, 1.15, -1, col="#4a3a2a") if False else \
        horse(660, 890, 1.2, -1, col="#4a3a2a") + carriage(1090, 890, 1.4, 1, body="#2a3a4a") + yev(1060, 780, 1.0, 1, sit=True, coat="#2f3a52", arm=[(30, 40), (60, 20)])
    b += g(line(-80, -80, 80, -80, "#6a4a2a", 6), 200, 880, 1.0) + g(peasant(0, 0, 1, 1, coat="#6a5a46", hair="#b8b4a8", beard=("#b8b4a8", 46), arm=[(30, 40), (60, 70)]) , 250, 900, 1.35) + g(tub(0, 0, 1.0), 360, 800, 1.1) + stepanida(450, 900, 1.45, -1, arm=[(30, 40), (40, 60)])
    return b


def threshing_barn():
    b = day_sky() + hill(480, "#c8b858", 321, 16) + vgrad(0, 500, W, 400, "#b8a050", "#7a6a30")
    b += barn(520, 780, 1.45) + thresher(1130, 800, 1.3) + "".join(sheaf(x, y, s) for x, y, s in ((120, 860, 1.2), (220, 880, 1.1), (1470, 870, 1.2)))
    b += "".join(ell(x, y, 80, 30, "#d8c068", op(.8)) for x, y in ((1450, 560), (1390, 520), (1500, 520)))
    b += stepanida(840, 890, 1.55, -1, arm=[(30, 20), (90, -30)], arm2=[(10, 30), (80, -10)]) + g(path("M0 0 C40 -40 120 -40 150 0 Z", "#d8b858") + "".join(line(-10 + i * 12, 0, 20 + i * 14, -44, "#c8a848", 3) for i in range(10)), 880, 700, 1.0)
    b += "".join(g(woman(0, 0, 1, 1, dress=c, hair="#8a8a8a", style="scarf", arm=[(30, 50), (60, 20)]), x, y, s) for x, y, s, c in ((1040, 880, 1.2, "#4a5a7a"), (1260, 880, 1.2, "#7a5a4a")))
    b += yev(300, 900, 1.65, 1, coat="#5a4a38", tilt=6, arm=[(30, 60), (60, 70)], arm2=[(-10, 80), (-20, 110)])
    return b


def garden_brooding():
    b = vgrad(0, 0, W, 560, "#a8b4b8", "#d8d4c0") + vgrad(0, 540, W, 360, "#8a8a50", "#4a4a28") + path("M0 800 C500 780 1000 780 1600 800 L1600 900 L0 900 Z", "#b8a888")
    b += "".join(tree(x, y, h, seed=331 + i, leaf=("#c8982c", "#d8b040", "#b87a28")) for i, (x, y, h) in enumerate(((110, 780, 520), (380, 760, 440), (1180, 760, 460), (1460, 780, 540))))
    b += "".join(path(f"M{x} {y} q8 -10 18 0 q-8 12 -18 0 Z", "#d8a02c", e=op(.9)) for x, y in ((300, 500), (500, 620), (900, 560), (700, 700), (1100, 640), (640, 440)))
    b += g(stepanida(0, 0, 1, 1, arm=[(18, 60), (34, 60)]), 760, 640, .5) + rect(700, 500, 120, 200, "#d8d4c0", 0, op(.35)) if False else g(stepanida(0, 0, 1, 1, arm=[(18, 60), (34, 60)]), 770, 650, .42) + ell(770, 660, 70, 150, "#d8d4c0", op(.45))
    b += yev(1020, 900, 1.8, 1, coat="#2f3a52", tilt=6, arm=[(20, 70), (-20, 100)], arm2=[(-10, 80), (-40, 110)])
    return b


def study_lamp():
    b = room("#5e5a50", "#524e44", night=True, win=True, seed=341, rugcol="#2a1e2a") + glow(780, 520, 700, "#ffc873", .3)
    b += g(rect(-320, 0, 640, 24, "#4a2e1c", 5) + rect(-300, 24, 26, 180, "#4a2e1c") + rect(274, 24, 26, 180, "#4a2e1c"), 780, 660, 1.0) + lamp(1000, 660, 1.0, "#c8603c") + paper(560, 628, 130, 80, -4, True)
    b += yev(700, 900, 1.8, 1, sit=True, seat="#4a2e1c", tilt=16, arm=[(70, 90), (110, 130)], arm2=[(40, 90), (70, 110)])
    b += g(woman(0, 0, 1, 1, dress="#1a1418", hair="#1a1418", style="bun"), 280, 900, 1.8) and ""
    b += g(path("M0 0 C-30 -80 -26 -200 0 -300 C30 -200 34 -80 0 0 Z", "#0a0710", e=op(.35)), 300, 700, 1.4) + g(path("M0 0 C-36 -70 -34 -190 0 -280 C30 -190 36 -70 0 0 Z", "#0a0710", e=op(.28)), 1420, 700, 1.4)
    return b


def cabinet_door():
    b = room("#5e5a50", "#524e44", night=True, win=True, seed=351, rugcol="#2a1e2a") + glow(800, 520, 600, "#ffc873", .22)
    b += cupboard(520, 860, 1.7, ajar=False) + rect(1160, 130, 270, 590, "#3a2a1c") + rect(1174, 144, 242, 576, "#e8d8a8") + glow(1290, 420, 420, "#fff0c0", .35)
    b += yev(780, 900, 1.8, -1, tilt=-8, arm=[(-50, 60), (-110, 20)], arm2=[(-10, 80), (-20, 110)]) + liza(1290, 900, 1.7, -1, dress="#e4e0e8", arm=[(-30, 60), (-50, 80)], arm2=[(-10, 70), (-20, 100)], tilt=4)
    return b


def wife_asks():
    b = room("#8a8460", "#7c7656", lit=True, win=True, seed=361, rugcol="#5a2a3c") + glow(800, 520, 700, "#ffc873", .25)
    b += g(table(0, 0, 360, 150, "#6a4a30"), 540, 740, 1.0) + newspaper(540, 700, .9, -4) + g(rect(-40, -26, 80, 36, "#2a2420", 6, op(.0)), 540, 690, 1.0)
    b += yev(560, 900, 1.8, 1, tilt=-6, arm=[(60, 60), (110, 70)], arm2=[(30, 90), (60, 110)]) + liza(960, 900, 1.7, -1, dress="#e4e0e8", arm=[(-50, 60), (-110, 70)], arm2=[(-20, 70), (-40, 100)], tilt=8)
    b += g(circ(0, 0, 8, "#fff", op(.0)), 0, 0, 1.0)
    return b


def mourning_house():
    b = starsky(371, 90, 560, "#0a0c20", "#2a2e50") + circ(1300, 140, 42, "#e8e4d0") + glow(1300, 140, 220, "#e8e4d0", .25) + hill(560, "#1a1c24", 372, 14) + vgrad(0, 580, W, 320, "#242a2a", "#0e1212") + path("M0 800 C500 770 1000 770 1600 800 L1600 900 L0 900 Z", "#2a2a28")
    b += house(760, 780, 2.3, wall_="#3a3c4a", roof="#1c1e28", lit=False) + glow(930, 640, 260, "#ffc873", .55)
    b += g(rect(-12, -60, 24, 60, "#ffd890") , 902, 680, 1.0) if False else ""
    b += "".join(tree(x, y, h, seed=373 + i, leaf=("#16221a", "#1c2a1e", "#101a14")) for i, (x, y, h) in enumerate(((120, 780, 460), (1480, 780, 480), (1340, 790, 380))))
    b += g(path("M-40 0 C-40 -50 40 -50 40 0 Z", "#2a2c36") + circ(-26, 0, 14, "#17121a") + circ(26, 0, 14, "#17121a") + path("M-40 -20 L40 -20 L52 -70 L-30 -70 Z", "#3a3c4a"), 1160, 880, 1.3)
    b += "".join(path(f"M{x} {y} q8 -10 18 0 q-8 12 -18 0 Z", "#0a0a10", e=op(.8)) for x, y in ((400, 200), (520, 160), (640, 220)))
    return b


def icon_prayer():
    b = wall("#4a3a30", "#3e3028", "#2a1e18", 700) + glow(520, 380, 620, "#ff9a4a", .35) + icon_corner(520, 560, 2.2)
    b += g(rect(-80, 0, 160, 18, "#3a2418", 4) + rect(-70, 18, 14, 100, "#3a2418") + rect(56, 18, 14, 100, "#3a2418"), 520, 780, 1.0)
    b += yev(1000, 900, 1.9, -1, coat="#2f3a52", tilt=-14, arm=[(-20, 90), (-70, 60)], arm2=[(-10, 100), (-60, 70)])
    return b


def barn_threshing():
    b = vgrad(0, 0, W, 900, "#5a4a30", "#2a2014") + "".join(rect(x, 0, 6, 900, "#3a2c1c", 0, op(.6)) for x in range(0, 1600, 44))
    b += path("M0 0 L0 900 L180 900 L220 120 L1380 120 L1420 900 L1600 900 L1600 0 Z", "#2a2014") + path("M560 0 L760 0 L1080 900 L860 900 Z", "#ffe8a0", e=op(.18)) + glow(1000, 300, 700, "#ffe8a0", .25)
    b += thresher(1040, 880, 1.6) + "".join(sheaf(x, y, s) for x, y, s in ((300, 880, 1.7), (160, 890, 1.5), (440, 890, 1.4)))
    b += vgrad(0, 800, W, 100, "#6a5a30", "#3a2a14") + "".join(ell(x, 880, 14 + (x % 5), 5, "#d8b858", op(.8)) for x in range(320, 1500, 90))
    b += stepanida(780, 900, 1.9, -1, arm=[(30, 40), (90, 20)], arm2=[(10, 60), (70, 40)]) + g(line(0, 0, 160, -50, "#5a3a24", 8) + path("M150 -60 L190 -40 L180 -20 L140 -40 Z", "#8a6a3a"), 730, 770, 1.0)
    b += yev(400, 900, 1.8, 1, coat="#5a4a38", tilt=6, arm=[(30, 60), (60, 70)], arm2=[(-10, 80), (-20, 110)]) + "".join(ell(x, y, 5, 5, "#fff0b0", op(.6)) for x, y in ((600, 300), (700, 420), (820, 280), (900, 500), (1000, 360), (500, 520)))
    return b


def prison_road():
    b = vgrad(0, 0, W, 560, "#9ab0c0", "#dce2e4", "#f4ecd8") + hill(540, "#d0d6dc", 381, 14) + vgrad(0, 560, W, 340, "#e8eef2", "#b8c4cc") + path("M0 740 C500 700 1000 710 1600 750 L1600 900 L0 900 Z", "#c8d0d6")
    b += "".join(tree(x, y, h, trunk="#2e2018", leaf=("#aebcc0", "#c0ccd0", "#98a8ae"), seed=382 + i) for i, (x, y, h) in enumerate(((130, 720, 400), (400, 700, 340), (1480, 710, 420))))
    b += house(1260, 690, 1.3, wall_="#e4dcc8", roof="#8a6a5a") + liza(1100, 880, 1.2, 1, dress="#4a4450", arm=[(30, 60), (50, 90)]) if False else house(1300, 700, 1.3, wall_="#e4dcc8", roof="#8a6a5a") + g(liza(0, 0, 1, 1, dress="#4a4450", arm=[(30, 60), (50, 90)]), 1180, 880, 1.15)
    b += horse(620, 860, 1.25, 1, col="#4a3a2a") + g(rect(-190, -130, 300, 80, "#3a3430", 14) + path("M-190 -130 L-150 -230 L50 -230 L110 -130 Z", "#2a2420") + "".join(circ(cx, -34, 40, "#17121a") + circ(cx, -34, 28, "#6a5a44") for cx in (-120, 60)), 340, 860, 1.2) if False else \
        horse(560, 870, 1.25, -1, col="#4a3a2a") + g(rect(-190, -130, 300, 80, "#3a3430", 14) + path("M-190 -130 L-150 -230 L50 -230 L110 -130 Z", "#2a2420") + "".join(circ(cx, -34, 40, "#17121a") + circ(cx, -34, 28, "#6a5a44") for cx in (-120, 60)), 900, 870, 1.15)
    b += "".join(path(f"M{x} {y} l60 0", "none", "#98a4ac", 4, op(.5)) for x, y in ((300, 880), (700, 890), (500, 860)))
    return b


# ---------------------------------------------------------------- covers (3000x3000)
def leafy(seed, x0, x1, y0, y1, n, cols):
    r = R(seed)
    return "".join(ell(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(60, 140), r.uniform(26, 56), r.choice(cols), f'transform="rotate({r.uniform(-60, 60):.0f} {r.uniform(x0, x1):.0f} {r.uniform(y0, y1):.0f})" opacity="{r.uniform(.7, 1):.2f}"') for _ in range(n))


def cover(lang="en"):
    S = 3000
    b = f'<rect width="{S}" height="{S}" fill="#12060a"/>' + vgrad(0, 0, S, 2300, "#12060a", "#3a0f18", "#8a2024")
    r = R(401)
    b += "".join(circ(r.uniform(0, S), r.uniform(0, 1300), r.uniform(2, 5), "#f4e8d8", op(f"{r.uniform(.2, .7):.2f}")) for _ in range(60))
    b += glow(1500, 1000, 1500, "#ff4a3a", .22) + circ(1500, 1060, 330, "#ecd6b8") + circ(1560, 1030, 300, "#4a1218", op(.55))
    # dark thicket: trunks and leaves
    b += "".join(path(f"M{x} 3000 C{x+d} 2000 {x-d} 1000 {x+d*.4:.0f} 0", "none", "#080306", w) for x, d, w in ((120, 40, 180), (420, -50, 110), (2560, 60, 130), (2880, -30, 200)))
    b += leafy(402, 0, 900, 300, 2200, 90, ["#10201a", "#16281c", "#0c1a14", "#1c3022"]) + leafy(403, 2100, 3000, 300, 2200, 90, ["#10201a", "#16281c", "#0c1a14", "#1c3022"])
    b += leafy(404, 800, 2200, 1500, 2200, 70, ["#0c1a14", "#10201a", "#16281c"])
    # two eyes in the thicket
    for ex in (1220, 1780):
        b += glow(ex, 1560, 260, "#ff3a2a", .35) + f'<path d="M{ex-190} 1560 Q{ex} 1400 {ex+190} 1560 Q{ex} 1700 {ex-190} 1560 Z" fill="#050204"/>' + circ(ex, 1560, 92, "#2a0608") + circ(ex, 1560, 56, "#ff3a2a", op(.35)) + circ(ex - 30, 1526, 26, "#fff4e4", op(.95)) + circ(ex + 40, 1590, 10, "#fff4e4", op(.6))
    # nettles and the pince-nez on the ground
    b += path("M0 2700 C600 2560 1200 2640 1800 2560 C2300 2500 2700 2600 3000 2560 L3000 3000 L0 3000 Z", "#050304") + "".join(path(f"M{x} {y} l-50 -130 l50 40 l0 -150 l50 150 l50 -40 Z", "#10281a") for x, y in ((r.uniform(100, 2900), r.uniform(2640, 2900)) for _ in range(30)))
    b += g(circ(0, 0, 150, "none", 'stroke="#d8b050" stroke-width="22"') + circ(0, 0, 138, "#8ab0c8", op(.25)) + circ(430, 12, 150, "none", 'stroke="#d8b050" stroke-width="22"') + circ(430, 12, 138, "#8ab0c8", op(.25)) + path("M140 -10 Q215 -90 290 0", "none", "#d8b050", 18) + path("M-148 -10 C-260 -40 -280 20 -340 40 M578 10 C650 -20 700 40 760 50", "none", "#d8b050", 8) + path("M20 -80 Q60 -120 110 -90", "none", "#fff4d8", 8, op(.7)), 1070, 2520, 1.55) if False else ""
    b += g(circ(0, 0, 150, "none", 'stroke="#d8b050" stroke-width="22"') + circ(0, 0, 138, "#8ab0c8", op(.25)) + circ(430, 12, 150, "none", 'stroke="#d8b050" stroke-width="22"') + circ(430, 12, 138, "#8ab0c8", op(.25)) + path("M140 -10 Q215 -90 290 0", "none", "#d8b050", 18) + path("M20 -80 Q60 -120 110 -90", "none", "#fff4d8", 8, op(.7)), 1080, 2640, 1.6)
    b += path("M1980 2540 C2060 2480 2150 2500 2200 2560 C2260 2620 2350 2610 2420 2580 C2380 2660 2260 2700 2160 2660 C2080 2630 2020 2600 1980 2540 Z", "#c0262c") + path("M2080 2560 q60 40 120 20", "none", "#e86a5a", 10, op(.7))
    if lang == "ru":
        a, t, sub = "ЛЕВ ТОЛСТОЙ", [("Дьявол", 470)], ["ПОВЕСТЬ · 1889"]
    else:
        a, t, sub = "LEO TOLSTOY", [("The Devil", 430)], ["A STORY · 1889"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="260" font-size="104" letter-spacing="34" fill="{GOLD}">{a}</text>'
    y = 560
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y + 130 + k * 120}" font-size="78" letter-spacing="14" fill="{CREAM}" opacity=".88">{w}</text>'
    return svg(b + txt + "</g>", S, S, False)


NAMES = {"01_manor_dusk": manor_dusk, "02_building_yard": building_yard, "03_haymaking_glance": haymaking_glance, "04_forest_lodge": forest_lodge, "05_ravine_nettles": ravine_nettles,
         "06_letter_desk": letter_desk, "06b_gardeners_hothouse": gardeners_hothouse, "07_forest_thicket": forest_thicket, "07b_broken_saplings": broken_saplings,
         "07c_village_husband": village_husband, "08_annensky_parlour": annensky_parlour, "09_liza_ball": ball_liza, "10_mother_patience": mother_patience, "11_church_road": church_road,
         "13_ledger_debts": ledger_debts, "13b_wagonette_horse": wagonette_horse, "13c_liza_window": liza_window, "14_terrace_coffee": terrace_coffee, "15_house_cleaning": house_cleaning,
         "15b_doorway_pail": doorway_pail, "16_terrace_mothers": terrace_mothers, "17_study_smoking": study_smoking, "18_estate_office": estate_office,
         "19_trinity_roundelay": trinity_roundelay, "19b_window_watching": window_watching, "20_match_finger": match_finger, "21_steward_tea": steward_tea, "22_meadow_fall": meadow_fall,
         "22b_drawing_room_varvara": drawing_room_varvara, "23_knitting_lamp": knitting_lamp, "23b_bedside_hands": bedside_hands, "24_bedside_reading": bedside_reading,
         "24b_hazel_bush": hazel_bush, "24c_hard_labour": hard_labour, "25_rain_village": rain_village, "26_hut_in_rain": hut_in_rain, "27_liza_doorway": liza_doorway,
         "27b_uncle_confession": uncle_confession, "27c_rain_window": rain_window, "28_crimea_coast": crimea_coast, "29_election_road": election_road, "30_threshing_barn": threshing_barn,
         "31_garden_brooding": garden_brooding, "31b_study_lamp": study_lamp, "32_cabinet_door": cabinet_door, "33_wife_asks": wife_asks, "34_mourning_house": mourning_house,
         "35_icon_prayer": icon_prayer, "36_barn_threshing": barn_threshing, "37_prison_road": prison_road}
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

#!/usr/bin/env python3
"""The illustrations of Mitya's Love: art/*.svg (1600x900) and the two covers (3000x3000). Flat-colour figures (artlib.py); the same people look the same everywhere:
Mitya tall, thin, black coarse hair, student jacket and cap (a yellow silk shirt once); Katya small and pretty, dark-brown hair, blue hat, grey suit; her mother with crimson hair;
Olga Petrovna dark and spare with spectacles; the headman broad, red neck; Alyonka small, pink kerchief. The love scene and the suicide are only suggested (no figures, no weapon).
Run in this folder: it writes art/*.svg (render.py makes the PNGs)."""
import math, os
import artlib
from artlib import *
import artlib as _al

_path, _rect = _al.path, _al.rect


def path(d, f="none", s=None, w=0, e=""):
    if isinstance(s, str) and s.startswith(("opacity", "fill-rule")):      # path(d, fill, op(...)) is meant as the extra attributes
        e, s = s, None
    return _path(d, f, s, w, e)


def rect(x, y, w, h, f, rx=0, e=""):
    if isinstance(rx, str):
        e, rx = rx, 0
    return _rect(x, y, w, h, f, rx, e)

# ---------------------------------------------------------------- the people
def mitya(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2e3a56")
    k.setdefault("hair", "#14101a")
    return man(x, y, s, flip, style="short", wide=.8, tall=1.06, **k)


def katya(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#667088")
    return woman(x, y, s * .86, flip, hair="#4a2c20", style="bun", **k)


def kmother(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#8a3a74")
    return woman(x, y, s * .98, flip, hair="#b01e44", style="bun", wide=1.2, **k)


def olga(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#2c2c36")
    return woman(x, y, s * 1.02, flip, hair="#2a2224", style="bun", wide=1.12, **k)


def protasov(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#4a5a4a")
    return man(x, y, s, flip, hair="#c8a860", style="short", wide=1.2, tall=.97, moust="#c8a860", **k)


def parasha(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#5c6c8c")
    return woman(x, y, s, flip, hair="#6a4a2a", style="scarf", **k)


def sonka(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#c8a8a0")
    return woman(x, y, s * .95, flip, hair="#c04a28", style="scarf", **k)


def glashka(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#6a5a7a")
    return woman(x, y, s * 1.05, flip, hair="#2a2018", style="scarf", **k)


def alyonka(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#4a78b0")
    return woman(x, y, s * .86, flip, hair="#e0889c", style="scarf", **k)


def anyutka(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#b05a6a")
    return woman(x, y, s * .92, flip, hair="#7a5a3a", style="scarf", wide=1.35, **k)


def headman(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#8a6a44")
    return man(x, y, s, flip, hair="#6a4a2a", style="short", moust="#6a4a2a", wide=1.35, tall=1.04, **k)


def fedosya(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#4a4a52")
    return woman(x, y, s * .95, flip, hair="#cfcfcf", style="scarf", wide=1.2, **k)


# ---------------------------------------------------------------- places and things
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


def chair(x, y, s=1.0, col="#4a2e1c", flip=1):
    return g(rect(-40, -90, 80, 14, col, 5) + rect(-38, -76, 10, 76, col) + rect(28, -76, 10, 76, col) + rect(-42, -200, 12, 118, col, 5), x, y, s, flip)


def stick(x, y, s=1.0, flip=1):
    return g(line(0, 0, 8, -260, "#3a2a1c", 9) + rect(-8, -270, 26, 14, "#c8a050", 4), x, y, s, flip)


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


def spring_sky(h=560, top="#9ec0dc", bot="#e8eef0"):
    return vgrad(0, 0, W, h, top, bot)


def clouds(seed, n=7, y0=40, y1=300, col="#f6f6f2", o=.85):
    r = R(seed)
    return "".join(ell(r.uniform(0, W), r.uniform(y0, y1), r.uniform(100, 240), r.uniform(26, 56), col, op(f"{o:.2f}")) for _ in range(n))


def facades(y, seed, cols=("#c8b898", "#b8a888", "#d8c8a0", "#a89880", "#c0b0a0", "#b8a090"), x0=-40, x1=W + 40, hmin=220, hmax=420, win="#4a5060", lit=False):
    r = R(seed)
    b, x = "", x0
    while x < x1:
        w, h = r.uniform(150, 260), r.uniform(hmin, hmax)
        c = r.choice(cols)
        b += rect(x, y - h, w, h, c) + rect(x - 6, y - h - 12, w + 12, 16, "#00000028")
        for i in range(int(w // 58)):
            for j in range(int(h // 90)):
                b += rect(x + 18 + i * 58, y - h + 24 + j * 86, 28, 50, "#ffd890" if lit and r.random() < .5 else win) + rect(x + 14 + i * 58, y - h + 18 + j * 86, 36, 8, "#00000030")
        x += w + r.uniform(0, 12)
    return b


def spruce(x, base, h, col="#1c3a2a", col2="#264a34"):
    b = rect(x - 8, base - h * .12, 16, h * .14, "#2a1c14")
    for k in range(6):
        w = h * (.34 - k * .04)
        y = base - h * .1 - k * h * .15
        b += path(f"M{x - w:.0f} {y:.0f} L{x:.0f} {y - h * .26:.0f} L{x + w:.0f} {y:.0f} Z", col if k % 2 == 0 else col2)
    return b


def birch(x, base, h, seed=1, leaf=("#6a8a3a", "#7a9a44", "#5a7a34"), bare=False):
    r = R(seed)
    b = path(f"M{x - 7} {base} L{x - 4} {base - h * .75:.0f} L{x + 4} {base - h * .75:.0f} L{x + 8} {base} Z", "#ece8e0")
    for k in range(9):
        b += rect(x - 6, base - 20 - k * h * .08, 12, 5, "#2a2a28")
    if not bare:
        for _ in range(16):
            b += ell(x + r.uniform(-.2, .2) * h, base - h * .8 + r.uniform(-.2, .12) * h, r.uniform(.07, .12) * h, r.uniform(.05, .09) * h, r.choice(leaf))
    else:
        for _ in range(8):
            a = r.uniform(-1, 1)
            b += line(x, base - h * .7, x + a * h * .3, base - h * (.95 + r.uniform(0, .1)), "#3a3028", 3)
    return b


def blossom_tree(x, base, h, seed=1, cols=("#f6eeee", "#f0dce0", "#eae4da", "#f8f4f0"), trunk="#3a281c"):
    r = R(seed)
    b = path(f"M{x - 16} {base} L{x - 8} {base - h * .5:.0f} L{x + 10} {base - h * .5:.0f} L{x + 18} {base} Z", trunk)
    for k in range(3):
        b += line(x, base - h * .45, x + (k - 1) * h * .22, base - h * .72, trunk, 10)
    for _ in range(40):
        b += ell(x + r.uniform(-.34, .34) * h, base - h * .68 + r.uniform(-.24, .2) * h, r.uniform(.07, .14) * h, r.uniform(.05, .1) * h, r.choice(cols), op(f"{r.uniform(.8, 1):.2f}"))
    return b


def petals(seed, n=60, y0=0, y1=H, col="#f8f0f0"):
    r = R(seed)
    return "".join(ell(r.uniform(0, W), r.uniform(y0, y1), r.uniform(4, 8), r.uniform(2, 4), col, op(f"{r.uniform(.5, .95):.2f}")) for _ in range(n))


def meadow(y, cols=("#7aa04a", "#5a8038"), seed=4):
    return vgrad(0, y, W, H - y, *cols) + tufts(seed, y + 10, H - 10, 60, "#3a5a28")


def fieldrows(y, seed, c1="#3a2c20", c2="#5a4430"):
    b = vgrad(0, y, W, H - y, c1, c2)
    for i in range(14):
        yy = y + (H - y) * (i / 14) ** 1.5 + 6
        b += path(f"M0 {yy:.0f} Q800 {yy - 12:.0f} {W} {yy:.0f}", "none", "#00000030", 4)
    return b


def lantern_glow(x, y, r=300, o=.5):
    return glow(x, y, r, "#ffc873", o)


def samovar_table(x, y):
    return table(x, y, 520, 150, "#f4efe4") + samovar(x - 140, y + 4, .9) + cup(x + 60, y - 6, .8) + plate(x + 180, y - 4, "#c89048", .7)


def letter(x, y, w=150, h=108, rot=-6):
    return paper(x, y, w, h, rot, True, "#f4ecd8")


def photo(x, y, w=110, h=140, rot=4):
    return f'<g transform="translate({x} {y}) rotate({rot})">' + rect(0, 0, w, h, "#f0e8d4", 3, 'stroke="#b8a888" stroke-width="3"') + ell(w / 2, h * .42, w * .25, h * .26, "#d8b090") + path(f"M{w*.2} {h*.46} Q{w*.5} {h*.12} {w*.8} {h*.46} Z", "#4a2c20") + rect(w * .24, h * .72, w * .52, h * .2, "#667088") + "</g>"


def moth(x, y, s=1.0):
    return g(path("M0 0 C-14 -12 -22 2 -10 8 Z M0 0 C14 -12 22 2 10 8 Z", "#efe6cc", op(.9)), x, y, s)


def hut(x, y, s=1.0, dark=False):
    """A haystack-covered garden hut (a triangular frame of poles with straw)."""
    straw = "#a88e50" if not dark else "#6a5a38"
    return g(path("M-150 0 L0 -230 L150 0 Z", straw) + path("M-150 0 L0 -230 L150 0", "none", "#6a5530", 6) + path("M-60 0 L0 -130 L60 0 Z", "#1c140e") + "".join(line(-130 + i * 30, -4, -90 + i * 14, -150 + i * 8, "#8a7440", 3, op(.6)) for i in range(8)), x, y, s)


def wicker_sofa(x, y, s=1.0):
    return g(rect(-150, -110, 300, 70, "#b89a60", 18) + rect(-160, -170, 320, 70, "#c8aa70", 20) + "".join(line(-140 + i * 28, -160, -140 + i * 28, -100, "#9a7c44", 3) for i in range(11)) + rect(-140, -46, 16, 46, "#8a6c38") + rect(124, -46, 16, 46, "#8a6c38"), x, y, s)


def bookcase(x, y, w, h, seed=3):
    r = R(seed)
    b = rect(x, y, w, h, "#7a5e44", 4)
    for j in range(int(h // 90)):
        yy = y + 14 + j * 90
        b += rect(x + 8, yy + 70, w - 16, 8, "#4a382a")
        xx = x + 14
        while xx < x + w - 30:
            bw, bh = r.uniform(14, 28), r.uniform(46, 66)
            b += rect(xx, yy + 70 - bh, bw, bh, r.choice(["#8a3a30", "#3a4a6a", "#5a6a3a", "#9a7a3a", "#4a3a4a", "#a89870"]))
            xx += bw + 2
    return b


def icon_corner(x, y, s=1.0):
    return g(rect(-40, -60, 80, 120, "#5a3a20", 4) + rect(-32, -52, 64, 104, "#c8a040") + circ(0, -14, 14, "#d8b890") + path("M-26 50 Q0 6 26 50 Z", "#8a2a2a") + circ(0, 80, 5, "#ff9a3a") + glow(0, 80, 60, "#ffb050", .5), x, y, s)


def grass_close(seed, y0, n=140, cols=("#4a7030", "#5a8038", "#3a6028")):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(0, W), r.uniform(y0, H)
        h = r.uniform(20, 60)
        out += path(f"M{x:.0f} {y:.0f} q{r.uniform(-8, 8):.0f} {-h / 2:.0f} {r.uniform(-14, 14):.0f} {-h:.0f}", "none", r.choice(cols), 3)
    return out


# ================================================================ the pictures
def tverskoy_spring():
    b = spring_sky(560, "#8ab4d8", "#e8eef0") + clouds(1, 8, 30, 260) + facades(520, 5, hmin=200, hmax=360)
    b += rect(0, 520, W, 380, "#9a9488") + vgrad(0, 520, W, 380, "#a8a298", "#6a665e")
    for x in (80, 380, 680, 980, 1280, 1560):
        b += birch(x, 560, 300, seed=x, bare=True) + ell(x, 830, 70, 16, "#e8f0f6", op(.7))
    b += "".join(ell(x, y, 60, 10, "#d8e2ea", op(.8)) for x, y in ((200, 780), (520, 840), (900, 800), (1240, 850)))
    # the monument
    b += rect(1010, 380, 120, 20, "#6a665e") + rect(1030, 340, 80, 40, "#7a766e") + g(rect(-20, -150, 40, 150, "#4a4a46") + ell(0, -170, 24, 28, "#4a4a46"), 1070, 340, 1.1) + rect(1030, 395, 80, 6, "#5a564e")
    b += mitya(560, 880, 1.6, 1, arm=[(10, 70), (30, 120)]) + katya(740, 880, 1.7, -1, arm=[(-12, 60), (-26, 100)])
    b += "".join(ell(x, y, 5, 3, "#fff", op(.8)) for x, y in ((300, 400), (900, 300), (1400, 360)))
    return b


def december_moscow():
    b = vgrad(0, 0, W, 620, "#d8a090", "#f0c8a0", "#f4e0c0") + circ(1180, 330, 70, "#d8584a", op(.85)) + glow(1180, 330, 360, "#ff9a5a", .35)
    b += facades(600, 8, cols=("#b8a0a0", "#a89098", "#c8b0a8", "#988890"), hmin=240, hmax=460, win="#5a4a58")
    b += "".join(path(f"M{x} 610 q10 -30 20 0 q10 -26 20 0", "none", "#f0f4f8", 5, op(.7)) for x in range(0, W, 90))
    b += rect(0, 600, W, 300, "#e6eaee") + vgrad(0, 600, W, 300, "#e8ecf0", "#b8c0cc")
    for x, h, sd in ((160, 330, 11), (520, 300, 12), (1000, 350, 13), (1420, 320, 14)):
        b += birch(x, 700, h, seed=sd, bare=True) + "".join(line(x + a, 700 - h * .8, x + a * 1.6, 700 - h * (.9 + (a % 3) * .04), "#f2f6fa", 4, op(.8)) for a in range(-40, 50, 14))
    b += katya(620, 880, 1.9, 1, dress="#7a6a7a") + mitya(860, 880, 1.8, -1, coat="#4a4a5a", arm=[(20, 70), (36, 110)])
    b += "".join(circ(x, y, 3, "#fff", op(.9)) for x, y in ((120, 400), (480, 260), (800, 160), (1300, 480)))
    return b


def kislovka_room():
    b = room("#a8786a", "#986a5e", lit=True, night=True, seed=21, rugcol="#6a2a3a", curtain="#7a2a44")
    b += glow(800, 420, 900, "#ffc873", .3) + sofa(760, 840, 520, "#7a3a5a")
    b += kmother(1200, 890, 1.75, -1, sit=True, seat="#5a3a30", arm=[(-30, 60), (-60, 20)]) + circ(1080, 640, 6, "#ff7a3a") + path("M1080 640 c-6 -30 14 -40 0 -70", "none", "#d8d8d8", 3, op(.5))
    b += katya(640, 880, 1.8, 1, sit=True, dress="#8aa0b8", arm=[(30, 60), (60, 90)]) + mitya(930, 900, 1.6, -1, sit=True, arm=[(30, 50), (60, 80)])
    b += table(800, 700, 280, 120, "#d8c8b0") + candle(800, 696, .9) + piano(180, 870, .8)
    return b


def exam_stage():
    b = rect(0, 0, W, H, "#1a0e18") + vgrad(0, 0, W, 560, "#4a1428", "#6a2438") + "".join(rect(x, 0, 60, 560, "#7a2a40", 0, op(.5)) for x in range(0, W, 140))
    b += path("M0 0 L1600 0 L1600 120 Q800 40 0 120 Z", "#8a2a40") + vgrad(0, 560, W, 340, "#6a4a30", "#2a1a12") + rect(0, 560, W, 10, "#d8b050")
    b += glow(800, 500, 700, "#ffe8b0", .55) + path("M800 0 L420 600 L1180 600 Z", "#ffeec0", e=op(.12))
    b += katya(800, 760, 2.4, 1, dress="#f6f2ec", arm=[(40, 60), (80, 30)], arm2=[(30, 70), (60, 90)], tilt=-3)
    # the audience from behind, heads at the bottom
    r = R(31)
    for i in range(26):
        x = 30 + i * 62 + r.uniform(-8, 8)
        b += ell(x, 880 + r.uniform(-10, 10), 34, 40, r.choice(["#14080e", "#1a0c14", "#220e18"])) + ell(x, 842 + r.uniform(-8, 8), 22, 24, r.choice(["#0c0408", "#16080e"]))
    b += man(300, 900, 1.4, 1, coat="#14101a", hair="#2a2a2a", style="short", sit=True, seat="#3a1a24")
    return b


def corridor_veil():
    b = rect(0, 0, W, H, "#3a2c28") + vgrad(0, 0, W, H, "#4a3a34", "#1c1412")
    # perspective corridor with doors
    b += path("M0 0 L520 230 L1080 230 L1600 0 Z", "#2a201c") + path("M0 900 L520 640 L1080 640 L1600 900 Z", "#3a2a22") + rect(520, 230, 560, 410, "#2c2220")
    for k, (x0, x1) in enumerate(((60, 330), (1270, 1540))):
        b += path(f"M{x0} 80 L{x1} 190 L{x1} 700 L{x0} 800 Z" if x0 < 800 else f"M{x1} 80 L{x0} 190 L{x0} 700 L{x1} 800 Z", "#5a3a28", e=op(.9))
    b += rect(700, 300, 200, 340, "#6a4a30") + rect(1000, 300, 60, 340, "#5a3a28") + rect(540, 300, 60, 340, "#5a3a28") + circ(870, 480, 8, "#d8b050")
    b += glow(800, 120, 460, "#ffc873", .5) + g(line(0, 0, 0, 120, "#1a1210", 4) + path("M-30 120 L30 120 L20 160 L-20 160 Z", "#d8b050"), 800, 0, 1)
    b += katya(960, 900, 2.5, -1, dress="#6a7894", arm=[(-10, 70), (-30, 110)], arm2=[(-4, 66), (6, 120)], tilt=2)
    b += path("M880 330 L1050 330 L1050 420 Q965 460 880 420 Z", "#dfe0e8", op(.5)) if False else ""
    b += g(path("M-30 -300 Q0 -270 30 -300 L24 -250 Q0 -228 -24 -250 Z", "#3a3a48", op(.55)), 960 - 22, 900 - 240 * 1.0 * .86 * 2.5 / 2.5 + 20, 1.0) if False else ""
    b += path("M130 900 L130 560 Q200 520 270 560 L270 900 Z", "#5a4a3a", op(.0))
    return b


def packing_protasov():
    b = room("#7a7a60", "#6a6a52", lit=True, seed=41, rugcol="#5a3a2a", curtain="#5a4a3a")
    b += window(1100, 100, 300, 360, ("#8a9cb4", "#c8d0d8"), rain=False, curtain="#5a4a3a", garden=False) if False else ""
    b += bed(1250, 780, 1.1, "#4a5a6a") + rect(300, 700, 300, 120, "#8a5a3a", 6) + rect(300, 700, 300, 20, "#6a4028") + rect(430, 740, 40, 30, "#d8b050")
    b += mitya(560, 880, 1.9, 1, coat="#3a4458", arm=[(30, 60), (44, 110)], arm2=[(10, 70), (30, 120)], tilt=3) + protasov(980, 880, 1.8, -1, arm=[(10, 70), (-4, 100)], arm2=[(30, 50), (50, 70)])
    b += "".join(line(x, 700, x, 820, "#2a1a10", 6) for x in (340, 560)) + g(ell(0, 0, 70, 30, "#c8c0b0") + rect(-70, -30, 140, 30, "#d8d0c0", 12), 1090, 770, 1)
    return b


def cab_through_moscow():
    b = vgrad(0, 0, W, 560, "#8a8e98", "#b8bcc0") + clouds(3, 9, 20, 240, "#a0a4aa", .7) + facades(560, 18, cols=("#a89888", "#988878", "#b0a090", "#887868"), hmin=220, hmax=420, win="#3a4048")
    b += vgrad(0, 560, W, 340, "#4a4a4c", "#262628") + "".join(ell(x, y, 80, 10, "#9aa0a8", op(.5)) for x, y in ((300, 700), (900, 760), (1300, 680)))
    b += "".join(path(f"M{x} {y} l-8 26", "none", "#dfe6ee", 2, op(.5)) for x, y in [(i * 53 % W, (i * 91) % 900) for i in range(120)])
    b += horse(1050, 820, 1.25, -1, col="#4a3a2c")
    b += g(rect(-120, -150, 240, 90, "#2a2420", 14) + path("M-130 -150 Q0 -240 130 -150 Z", "#1a1612") + circ(-80, -56, 40, "#2a2420") + circ(80, -56, 40, "#2a2420") + circ(-80, -56, 22, "#6a5a48") + circ(80, -56, 22, "#6a5a48"), 560, 800, 1.5)
    b += mitya(520, 770, 1.0, 1, sit=True, coat="#2a3040") if False else ""
    b += g(mitya(0, 0, 1.0, 1, coat="#3a4458", arm=[(18, 60), (30, 100)]), 520, 690, .9) + g(rect(-40, -60, 120, 60, "#8a5a3a", 6), 640, 720, 1.1)
    b += g(path("M0 -30 L240 -30 L240 -10 L0 -10 Z", "#3a2a1a") if False else "", 0, 0, 1)
    return b


def station_platform():
    b = vgrad(0, 0, W, 520, "#8a8e98", "#b4b8bc") + path("M0 0 L1600 0 L1600 160 L0 280 Z", "#4a4850") + "".join(rect(x, 100, 16, 520, "#3a3a40") for x in (140, 540, 940, 1340)) + "".join(line(x, 100, x + 200, 220, "#3a3a40", 8) for x in (140, 540, 940))
    b += vgrad(0, 620, W, 280, "#8a8678", "#5a564e") + rect(0, 620, W, 8, "#d8d0b8") + rect(0, 640, W, 250, "#4a4a50", op(.0))
    b += rect(920, 360, 700, 260, "#3a3a46") + path("M920 360 L1000 300 L1600 300 L1600 360 Z", "#2e2e38") + "".join(rect(1000 + i * 120, 400, 80, 100, "#c8c0a0" if i % 2 else "#8a8a70") for i in range(5)) + g(ell(0, 0, 90, 24, "#14141c"), 1000, 640, 1)
    b += rect(1040, 330, 40, 60, "#5a5a68") + "".join(circ(1060, 320 - k * 30, 22 + k * 8, "#c0c4c8", op(.5 - k * .1)) for k in range(4))
    b += "".join(g(rect(-14, -80, 28, 80, "#4a4038") + circ(0, -90, 14, "#d8b090"), x, 700 + (x % 40), 1.2) for x in (120, 230, 360, 470))
    b += katya(560, 880, 2.2, 1, dress="#4a5262", arm=[(10, 80), (6, 130)]) + circ(600, 480, 0, "#000")
    b += path("M505 575 Q560 520 640 560 Q620 590 540 600 Z", "#4a6a9a") if False else ""
    b += mitya(1040, 650, 1.6, -1, coat="#4a3c30", arm=[(-30, 40), (-40, 8)])
    return b


def train_dusk():
    b = vgrad(0, 0, W, 900, "#2a2c50", "#6a4a6a", "#d89878") + clouds(5, 10, 20, 420, "#3a3858", .7)
    b += rect(0, 700, W, 200, "#1c1822") + "".join(circ(x, 640 - (x % 7) * 10, 3, "#ffc873") for x in (150, 330, 700, 1100, 1400))
    b += rect(80, 80, 1440, 740, "#2a1c14", 0) + rect(140, 140, 1320, 600, "#1c1814") + rect(190, 190, 560, 460, "#3a4668") + vgrad(190, 190, 560, 460, "#3a3858", "#c88c78") + rect(450, 190, 12, 460, "#2a1c14")
    b += "".join(line(190 + (i * 53) % 560, 190 + (i * 37) % 160, 160 + (i * 53) % 560, 250 + (i * 37) % 160, "#aab8d0", 2, op(.5)) for i in range(26)) + "".join(path(f"M{x} 600 l-30 2", "none", "#ffffff", 2, op(.2)) for x in range(220, 740, 70))
    b += path("M190 560 Q470 520 750 560 L750 650 L190 650 Z", "#14101a", op(.8))
    b += mitya(980, 880, 2.3, -1, coat="#4a3a2c", arm=[(-20, 60), (-80, 10)], arm2=[(0, 80), (-20, 120)], tilt=-8)
    b += g(path("M0 0 L50 -10 L56 -50 L10 -60 Z", "#e8dcc0", op(.9)) + path("M10 -60 L56 -50", "none", "#c8b890", 3), 640, 370, 1) if False else ""
    b += lamp(1280, 360, .8, "#e8a050", True) if False else lantern_glow(1250, 340, 380, .6) + g(rect(-24, -60, 48, 90, "#d8b050", 8) + path("M-24 -60 L0 -92 L24 -60 Z", "#8a6a28") + rect(-14, -48, 28, 60, "#ffe8a0"), 1250, 360, 1)
    return b


def night_village_rain():
    b = vgrad(0, 0, W, 520, "#14161e", "#2a2c3a") + clouds(7, 8, 30, 380, "#22242e", .85)
    b += vgrad(0, 520, W, 380, "#2a2418", "#0e0c08") + "".join(ell(x, y, 120, 14, "#3a3426", op(.6)) for x, y in ((300, 700), (900, 800), (1300, 650)))
    for x, y, s in ((380, 520, 1.5), (780, 540, 1.2), (1180, 520, 1.6)):
        b += g(rect(-120, -90, 240, 90, "#2a2016") + path("M-140 -88 L0 -190 L140 -88 Z", "#3a3022") + rect(-24, -66, 48, 40, "#ffb860", 0) + rect(-8, -60, 16, 30, "#14100c"), x, y, s)
    b += "".join(glow(x, y - 40, 90, "#ffb860", .5) for x, y in ((380, 520), (1180, 520)))
    b += tree(1480, 600, 330, trunk="#14100c", leaf=("#1c2418", "#242c1c", "#141c14"), seed=3) + "".join(circ(x, y, 10, "#14100c") for x, y in ((1420, 380), (1500, 340), (1560, 410)))
    b += g(g(horse(0, 0, .95, 1, col="#2a2018"), 0, 0, 1) + g(rect(0, -150, 330, 24, "#2a2018") + rect(60, -190, 180, 50, "#3a2c20", 10) + circ(60, -4, 38, "#14100c") + circ(250, -4, 38, "#14100c"), -230, 0, 1), 560, 840, 1.0) if False else ""
    b += g(rect(-170, -130, 340, 30, "#3a2c20", 8) + circ(-110, -40, 54, "#2a2018") + circ(110, -40, 54, "#2a2018") + circ(-110, -40, 30, "#14100c") + circ(110, -40, 30, "#14100c") + rect(-120, -190, 240, 70, "#4a3a2a", 12), 700, 860, 1.2) + horse(1000, 860, 1.05, -1, col="#241a12")
    b += mitya(700, 760, 1.15, 1, coat="#3a2c20", hair="#14101a", sit=False)
    b += rain(9, 400, .5, "#c8d4e4") + path("M0 0 L0 900", "none", "#000", 0)
    return b


def estate_morning():
    b = spring_sky(560, "#a8cce6", "#f0f0e6") + clouds(11, 6, 40, 240) + meadow(560, ("#9ab05a", "#6a8a3c"), 15)
    b += house(780, 620, 2.2, "#e4d8b8", "#6a5a4a") + "".join(blossom_tree(x, 650, 260, seed=x) for x in (150, 1420, 1530))
    b += rect(520, 600, 540, 12, "#b8a888") + g(rect(-6, -90, 12, 90, "#4a3a28") + rect(-40, -100, 80, 14, "#8a6a40"), 1180, 780, 1) + "".join(rect(x, 700, 8, 100, "#8a7a5a") + rect(x - 50, 700, 120, 8, "#8a7a5a") for x in (1200, 330))
    b += parasha(1130, 880, 1.35, -1, arm=[(10, 70), (30, 100)]) + mitya(560, 880, 1.6, 1, coat="#e8e0cc", arm=[(10, 70), (20, 120)])
    b += petals(13, 40, 300, 880)
    return b


def parasha_floors():
    b = rect(0, 0, W, 660, "#e6dcc0") + "".join(rect(x, 0, 12, 660, "#d8cca8", 0, op(.5)) for x in range(20, W, 90))
    b += window(120, 90, 360, 420, ("#9cc6e6", "#e8f0f0"), rain=False, curtain="#b8d0e0", garden=True, seed=61)
    b += vgrad(0, 660, W, 240, "#9a7a50", "#6a5030") + ell(800, 780, 700, 60, "#b8d4e0", op(.45)) + "".join(line(300 + i * 90, 700, 220 + i * 120, 900, "#6a5030", 3, op(.4)) for i in range(14))
    b += g(rect(-4, -240, 8, 240, "#8a6a3a") + path("M-6 -240 L-90 -300", "none", "#8a6a3a", 6), 1380, 900, 1)
    b += parasha(1000, 840, 1.9, -1, arm=[(30, 60), (60, 70)], arm2=[(20, 70), (40, 110)]) + g(ell(0, 0, 80, 26, "#6a7a8a") + path("M-70 0 L-60 -80 L60 -80 L70 0 Z", "#8a9aa8"), 700, 880, .9)
    b += mitya(1380, 880, 1.9, -1, coat="#2e3a56", arm=[(10, 60), (-10, 110)]) + g(circ(0, 0, 30, "#e0a070"), 0, 0, 0)
    b += g(rect(0, -50, 30, 50, "#9a6a3a"), 0, 0, 0)
    return b


def spring_ride():
    b = spring_sky(500, "#a0bad0", "#e6ecee") + clouds(17, 9, 30, 300)
    b += hill(470, "#6a7a58", 4) + path("M0 470 L1600 470 L1600 520 L0 520 Z", "#8a8670") + fieldrows(500, 3, "#6a5a3a", "#3a2a1c")
    b += "".join(ell(x, 470, 38, 70, "#4a5a3a") for x in (1180, 1230, 1290, 1340)) + "".join(path(f"M{x} 470 L{x + 6} 440 L{x + 14} 470", "none", "#3a3028", 3) for x in range(1100, 1400, 14))
    b += horse(780, 830, 1.5, 1, col="#6a3c24") + mitya(760, 600, 1.1, 1, coat="#3a4458", sit=True, arm=[(30, 40), (60, 60)], arm2=[(20, 40), (50, 60)]) if False else ""
    b += horse(780, 840, 1.55, 1, col="#6a3c24") + g(mitya(0, 0, 1.0, 1, coat="#3a4458", sit=True, arm=[(40, 50), (80, 80)], arm2=[(30, 40), (60, 70)]), 760, 790, 1.35) if False else ""
    b += horse(780, 840, 1.55, 1, col="#6a3c24") + g(mitya(0, 0, 1.0, 1, coat="#3a4458", arm=[(30, 60), (60, 90)], arm2=[(10, 70), (40, 100)]), 750, 640, 1.05)
    b += "".join(path(f"M{x} {y} c10 -14 22 -14 28 0 c8 -14 20 -14 28 0", "none", "#2a2420", 3) for x, y in ((220, 260), (320, 200), (1250, 230), (1380, 300)))
    return b


def owl_night():
    b = starsky(71, 90, 640, "#080a18", "#242844") + clouds(23, 6, 80, 300, "#1a1c30", .6)
    b += rect(0, 640, W, 260, "#0e0c10")
    b += "".join(tree(x, 700, h, trunk="#08080c", leaf=("#10141c", "#161c26", "#0c1016"), seed=sd) for x, h, sd in ((240, 520, 1), (640, 600, 2), (1020, 560, 3), (1400, 620, 4)))
    b += path("M0 700 L1600 700 L1600 900 L0 900 Z", "#0a0a0c") + lantern_glow(800, 780, 200, .0)
    b += g(circ(0, 0, 60, "#c8b878") + circ(-22, -10, 20, "#14101a") + circ(22, -10, 20, "#14101a") + circ(-22, -10, 9, "#ffd04a") + circ(22, -10, 9, "#ffd04a") + path("M-10 10 L0 34 L10 10 Z", "#8a6a28") + path("M-60 0 C-90 40 -80 100 -40 120 L40 120 C80 100 90 40 60 0 Z", "#a89860", op(.8)) + path("M-50 -40 L-70 -80 L-30 -56 Z M50 -40 L70 -80 L30 -56 Z", "#a89860"), 1030, 330, 1.2)
    b += rect(980, 330, 12, 0, "#000") + path("M860 350 Q1030 330 1200 350 L1200 372 Q1030 356 860 372 Z", "#14101a")
    b += mitya(380, 900, 1.9, 1, coat="#2a3048", arm=[(20, 60), (50, 30)], arm2=[(0, 80), (20, 120)], tilt=-6) + "".join(circ(x, y, 2.5, "#f4efe0", op(.8)) for x, y in ((120, 60), (500, 120), (900, 40)))
    return b


def coffin_lid_porch():
    b = spring_sky(480, "#b6d4e8", "#f4f4ea") + meadow(480, ("#8ab04c", "#5a8030"), 29) + clouds(31, 5, 30, 220)
    b += rect(0, 380, W, 40, "#e6dcc0") + rect(0, 420, W, 340, "#d8ccaa") + "".join(rect(x, 420, 10, 340, "#c8bc96", 0, op(.6)) for x in range(10, W, 80))
    b += rect(480, 440, 640, 380, "#c8b890") + rect(440, 770, 720, 40, "#a89870") + rect(420, 810, 760, 40, "#8a7a5a")
    b += rect(520, 480, 120, 280, "#3a2c20") + rect(940, 480, 120, 280, "#3a2c20")
    b += g(path("M0 0 L-90 -420 L90 -420 Z", "#d8b050") + path("M-70 -50 L-50 -380 L50 -380 L70 -50 Z", "#e8c868", op(.9)) + "".join(line(-60 + i * 20, -380 + (i % 2) * 8, -60 + i * 20, -60, "#a8802c", 2, op(.6)) for i in range(7)) + path("M-14 -300 L14 -300 M0 -340 L0 -250", "none", "#8a6a20", 6), 1300, 850, 1.05) if False else ""
    b += g(path("M-70 0 L-90 -400 L90 -400 L70 0 Z", "#d8b050") + path("M-50 -20 L-66 -380 L66 -380 L50 -20 Z", "#ecc870") + "".join(line(-52 + i * 17, -376, -44 + i * 15, -24, "#a8802c", 2, op(.55)) for i in range(7)) + path("M-18 -290 L18 -290 M0 -330 L0 -240", "none", "#8a6a20", 8), 1000, 800, 1.1)
    b += mitya(560, 880, 1.9, 1, coat="#dad4c8", hair="#14101a", tilt=4, arm=[(10, 80), (8, 130)]) + "".join(ell(x, y, 8, 5, "#fff", op(.9)) for x, y in ((300, 600), (700, 400), (1300, 520)))
    b += tree(1450, 520, 400, seed=7) + tree(160, 520, 340, seed=8)
    return b


def window_rooks():
    b = room("#a89a7a", "#988a6c", lit=True, night=False, win=False, seed=81, rugcol="#6a3a2a")
    b = wall("#b8a888", "#a89878", "#6a4a30", 660) + window(300, 120, 860, 460, ("#9ec0dc", "#e0e8e8"), rain=False, curtain="#7a5a4a", garden=False)
    b += "".join(birch(x, 540, h, seed=x, bare=True, leaf=("#8a9a5a",)) for x, h in ((420, 380), (640, 420), (900, 400), (1060, 360)))
    b += "".join(path(f"M{x} {y} l12 -8 l12 8 l-12 -4 Z", "#14101a") for x, y in ((470, 250), (620, 210), (700, 300), (860, 240), (980, 290), (1060, 220), (560, 330)))
    b += vgrad(310, 450, 840, 120, "#c8c8a8", "#8a8a5a") + path("M310 520 Q600 470 840 510 L1150 480 L1150 580 L310 580 Z", "#6a7a58", op(.8))
    b += table(1400, 700, 300, 130, "#d8c8a8") + g(rect(0, -50, 80, 50, "#8a3a30", 4) + rect(8, -42, 64, 34, "#f0e8d0"), 1350, 690, 1)
    b += mitya(1330, 900, 1.9, 1, sit=True, seat="#5a3a2a", coat="#2e3a56", arm=[(30, 60), (46, 70)]) if False else ""
    b += mitya(1200, 900, 1.8, -1, sit=True, seat="#5a3a2a", coat="#2e3a56", arm=[(-10, 70), (-40, 60)])
    return b


def letter_in_orchard():
    b = spring_sky(480, "#b8d4ea", "#f4f4ec") + clouds(41, 6, 30, 200) + meadow(480, ("#9ab458", "#6a8c3c"), 33)
    b += "".join(blossom_tree(x, 560 + (x % 50), 300 + (x % 60), seed=x) for x in (100, 420, 780, 1160, 1500)) + path("M0 900 L400 640 L420 640 L120 900 Z", "#d8c8a0", op(.0))
    b += mitya(760, 900, 2.1, 1, coat="#2e3a56", arm=[(40, 60), (70, 40)], arm2=[(20, 70), (66, 54)], tilt=4)
    b += letter(780, 640, 90, 66, -10) + petals(43, 70, 100, 900) + "".join(path(f"M{x} {y} q8 -14 16 0 q8 -14 16 0", "none", "#14101a", 2.5) for x, y in ((1180, 160), (1260, 120)))
    b += g(ell(0, 0, 8, 6, "#6a4a28") + path("M-6 -4 L-18 -10 M6 -4 L18 -10", "none", "#6a4a28", 3), 1300, 340, 1)
    return b


def garden_bloom():
    b = spring_sky(450, "#9cc4e4", "#eef2ec") + clouds(47, 7, 20, 260) + meadow(480, ("#a0b85c", "#6a8a3a"), 37)
    b += house(1250, 560, 1.4, "#e4d8b8", "#6a5a4a") + tree(560, 560, 520, leaf=("#6a9a3c", "#5a8a34", "#7aaa4a"), seed=9)
    b += "".join(blossom_tree(x, 700 + (x % 40), 290 + (x % 50), seed=x * 3) for x in (80, 300, 800, 1000, 1240, 1480))
    b += rect(0, 700, W, 20, "#8a6a40", 0, op(.0)) + grass_close(49, 760, 90) + petals(51, 50, 380, 900) + flowers(53, 0, W, 800, 890, 50, ("#f4f0e8", "#f0d8e8", "#f4e070"))
    return b


def library_journals():
    b = wall("#c8b890", "#b8a880", "#6a4a30", 660)
    b += bookcase(70, 360, 560, 300, 3) + icon_corner(1260, 280, 1.3) + window(960, 140, 280, 340, ("#aac8e4", "#e6eef0"), rain=False, curtain="#6a5a40", garden=True, seed=91)
    b += rect(0, 660, W, 240, "#6a4a30") + vgrad(0, 660, W, 240, "#7a5a3a", "#3a281a") + rug(800, 800, 640, "#5a2a2a")
    b += g(rect(-80, -100, 160, 100, "#8a3a30", 8) + rect(-70, -90, 140, 80, "#6a2a22", 6) + rect(-40, -180, 130, 90, "#8a3a30", 10), 520, 830, 1.5) if False else ""
    b += chair(600, 900, 1.8, "#5a3a22") + mitya(640, 900, 1.9, 1, sit=True, coat="#2e3a56", arm=[(30, 60), (60, 50)], arm2=[(20, 70), (50, 80)], tilt=6)
    b += g(rect(0, 0, 74, 54, "#d8c8a0", 3, 'stroke="#8a7a50" stroke-width="3"') + "".join(line(8, 10 + i * 10, 66, 10 + i * 10, "#6a5a40", 2) for i in range(4)), 760, 760, 1.2)
    b += glow(1100, 300, 500, "#fff0c0", .22) + "".join(g(rect(0, 0, 30, 44, "#e8dcc0", 2), 70 + i * 34, 452 - i % 2 * 20, .9) for i in range(0)) 
    return b


def orchard_girls():
    b = spring_sky(470, "#a8cce6", "#f0f2e8") + clouds(57, 5, 30, 220) + meadow(470, ("#a0bc5c", "#6c8c3a"), 59)
    b += path("M0 470 L1600 470 L1600 540 L0 540 Z", "#2a4a30") + "".join(spruce(x, 560, h) for x, h in ((140, 360), (280, 420), (430, 380), (1280, 300)))
    b += "".join(blossom_tree(x, 700 + (x % 30), 330 + (x % 50), seed=x) for x in (80, 560, 880, 1160, 1480))
    b += glashka(380, 870, 1.8, 1, arm=[(20, 70), (40, 110)], arm2=[(14, 66), (30, 120)]) + g(rect(-6, -140, 12, 140, "#5a4028") + path("M-30 -150 L30 -150 L24 -190 L-24 -190 Z", "#9a9aa0"), 470, 890, 1)
    b += sonka(800, 880, 1.7, -1, arm=[(30, 40), (60, 60)]) + mitya(1130, 900, 1.8, -1, sit=False, coat="#e8e0cc", arm=[(-10, 60), (-30, 100)]) + petals(61, 60, 100, 880)
    return b


def cuckoo_fir():
    b = vgrad(0, 0, W, 900, "#c8dcc0", "#8aa860") + "".join(spruce(x, 900, h, "#14301f", "#1e4a30") for x, h in ((120, 700), (420, 780), (780, 840), (1160, 760), (1480, 700)))
    b += glow(900, 280, 520, "#ffeea0", .3) + "".join(path(f"M{x} 0 L{x + 160} 900", "none", "#fff4c0", 40, op(.08)) for x in (300, 700, 1000))
    b += g(ell(0, 0, 36, 22, "#8a8a92") + circ(32, -14, 14, "#8a8a92") + path("M44 -14 L62 -10 L44 -8 Z", "#3a3a3a") + path("M-30 0 L-82 14 L-30 14 Z", "#6a6a74") + ell(-6, 8, 20, 8, "#d8d8d4") + circ(36, -16, 3, "#ffd04a"), 880, 330, 1.7)
    b += rect(780, 360, 200, 10, "#3a2418") + path("M830 370 L800 900 M930 370 L960 900", "none", "#2a1a10", 6)
    b += mitya(500, 900, 2.0, 1, coat="#e8e0cc", arm=[(30, 60), (30, 100)], tilt=-14) + sonka(220, 900, 1.5, 1, arm=[(20, 60), (40, 40)])
    b += "".join(path(f"M{1000 + k * 40} {250 + k * 30} q30 10 50 -6", "none", "#f6f0d0", 3, op(.6 - k * .08)) for k in range(4))
    return b


def mirror_balcony():
    b = wall("#bcae8c", "#aca07c", "#7a5a3a", 660)
    b += g(rect(-140, -420, 280, 420, "#3a2a1c", 10) + rect(-120, -400, 240, 380, "#c8dcec") + ell(0, -300, 60, 80, "#5a4a3a", op(.5)) + path("M-120 -400 L120 -20 M-120 -200 L-30 -20", "none", "#fff", 14, op(.4)), 1120, 700, 1.15)
    b += mitya(1100, 880, 1.9, -1, coat="#2e3a56", tilt=-2, arm=[(-10, 60), (-14, 110)]) + g(ell(0, 0, 80, 24, "#e6dcc0", op(.0)), 0, 0, 1)
    b += parasha(520, 880, 1.8, 1, arm=[(30, 60), (80, 50)], arm2=[(20, 70), (80, 60)]) + g(samovar(0, 0, 1.0), 640, 640, 1.0)
    b += window(140, 120, 260, 340, ("#a8c8e0", "#e4ecec"), rain=False, curtain="#8a7a5a", garden=True, seed=101) + rect(0, 660, W, 240, "#6a4a30") + vgrad(0, 660, W, 240, "#7a5a3a", "#3a281a")
    b += samovar(700, 700, 1.1) if False else ""
    return b


def mothers_room():
    b = wall("#8a9ab0", "#7a8aa0", "#6a4a32", 660)
    b += bed(1290, 760, 1.2, "#8a4a54", "#e6dfcf") + g(rect(-60, -140, 120, 140, "#5a3a22", 6) + rect(-50, -130, 100, 100, "#c8a050") + rect(-14, -110, 28, 60, "#e8d8b0"), 520, 520, 1.1) + g(circ(0, 0, 7, "#ff9a3a") + glow(0, 0, 70, "#ffb050", .6), 520, 470, 1)
    b += window(800, 90, 400, 420, ("#9ac6a0", "#e6f0dc"), rain=False, curtain="#b8c0d8", garden=True, seed=111) + rect(100, 520, 300, 140, "#7a5a40", 4) + rect(110, 530, 280, 50, "#8a6a4a") + "".join(circ(130 + i * 120, 600, 5, "#d8b050") for i in range(3))
    b += rect(0, 660, W, 240, "#6a4a30") + vgrad(0, 660, W, 240, "#8a6a40", "#3a281a")
    b += olga(1000, 890, 1.9, -1, sit=True, seat="#6a4a30", arm=[(-20, 60), (-50, 60)], arm2=[(-10, 70), (-40, 80)]) + mitya(380, 890, 1.9, 1, coat="#2e3a56", arm=[(10, 70), (0, 110)])
    return b


def evening_pacing():
    b = vgrad(0, 0, W, 900, "#c8a8a0", "#8a6a8a") if False else ""
    b = wall("#bca89a", "#ac988a", "#6a4a32", 660)
    b += "".join(window(x, 120, 200, 400, ("#6a7ab0", "#e8a880", "#f4d8a0"), rain=False, curtain="#7a4a40", garden=False) for x in (200, 680, 1160))
    b += "".join(path(f"M{x} 160 l60 0 l0 60 l-60 0 Z", "none") for x in (220,)) + circ(1260, 240, 5, "#f4a0b0") + glow(1260, 240, 40, "#f4a0b0", .7)
    b += rect(0, 660, W, 240, "#6a4a30") + vgrad(0, 660, W, 240, "#8a6a40", "#3a281a") + "".join(ell(300 + k * 600, 800, 190, 40, "#00000030") for k in range(3))
    b += mitya(980, 900, 2.1, 1, coat="#2e3a56", arm=[(-4, 70), (6, 120)], arm2=[(4, 70), (14, 120)], tilt=6) + mitya(560, 900, 2.1, 1, coat="#2e3a56", arm=[(-4, 70), (6, 120)], arm2=[(4, 70), (14, 120)], tilt=-2) if False else mitya(840, 900, 2.2, 1, coat="#2e3a56", arm=[(-4, 70), (6, 120)], arm2=[(4, 70), (14, 120)], tilt=5)
    b += "".join(g(mitya(0, 0, 1.0, 1, coat="#2e3a56"), x, 900, 2.0) for x in ()) + "".join(mitya(x, 900, 2.0, 1, coat="#2e3a56", arm=[(-4, 70), (6, 120)], arm2=[(4, 70), (14, 120)]).replace("<g ", "<g opacity='.18' ", 1) for x in (440, 640))
    return b


def moon_night():
    b = room("#2a2c4a", "#242640", lit=False, night=True, seed=121, rugcol="#2a2438", curtain="#3a2a50") if False else wall("#30345a", "#2a2e50", "#241c20", 660)
    b += window(540, 100, 560, 480, ("#10162c", "#3a4a7a"), rain=False, curtain="#4a3a6a", garden=False) + circ(840, 260, 70, "#f4f0d8") + glow(840, 260, 360, "#d8e4ff", .45)
    b += "".join(ell(540 + 80 + i * 90, 300 + (i % 2) * 40, 90, 14, "#6a7aa8", op(.55)) for i in range(5)) + "".join(blossom_tree(x, 570, 230, seed=x, cols=("#c8d0e0", "#b8c0d4", "#d4dae8")) for x in (620, 1010))
    b += path("M540 580 L1100 580 L1100 650 L540 650 Z", "#3a2e34") + rect(0, 660, W, 240, "#3a2a30") + vgrad(0, 660, W, 240, "#3c2c34", "#14101a")
    b += bed(250, 800, 1.2, "#3a4a7a", "#c8d0e0", -1) if False else bed(1330, 840, 1.3, "#3a4a7a", "#c8d0e0")
    b += path("M840 260 L760 900 L1000 900 Z", "#d8e4ff", e=op(.07)) + g(rect(0, -20, 60, 40, "#c8d0e0", 3) + rect(6, -14, 48, 28, "#e8e0d0"), 1100, 780, 1) if False else ""
    b += mitya(430, 900, 2.0, 1, coat="#e0dcd0", arm=[(10, 60), (20, 110)], arm2=[(4, 70), (-2, 120)], tilt=-8)
    b += g(rect(0, 0, 90, 50, "#5a3a2a", 4) + rect(8, 8, 74, 12, "#3a281a"), 560, 800, 1) if False else ""
    return b


def spruce_avenue():
    b = vgrad(0, 0, W, 900, "#e8b878", "#c87850", "#5a3a30") + glow(160, 380, 800, "#ffc070", .4)
    b += path("M0 0 L1600 0 L1600 900 L0 900 Z", "none")
    b += path("M560 900 L720 420 L880 420 L1040 900 Z", "#8a5a30") + path("M720 420 L880 420 L800 380 Z", "#d8a860")
    for k, x in enumerate((60, 190, 320, 440, 1540, 1410, 1280, 1160)):
        s = 1.0 + (abs(x - 800) / 800) * 0.6
        b += spruce(x, 880 - (abs(x - 800) / 800) * 0.0, 760 * (0.5 + s * .5), "#1a2c20", "#223826")
    b += house(800, 480, 1.3, "#d8c8a0", "#6a4a3a") + "".join(ell(x, 500, 60, 50, "#f4f0e8") for x in (560, 640, 960, 1050))
    b += "".join(path(f"M{x} 900 L{800 + (x - 800) * .3:.0f} 430", "none", "#00000040", 6) for x in (580, 680, 920, 1020))
    b += g(horse(0, 0, .9, 1, col="#5a3820"), 360, 880, 1) if False else ""
    b += mitya(760, 880, 1.7, 1, coat="#3a4458", arm=[(10, 60), (20, 110)], arm2=[(4, 70), (10, 120)], tilt=-2)
    b += "".join(circ(x, y, 3, "#ffe8b0", op(.7)) for x, y in ((300, 200), (560, 120), (1200, 260)))
    return b


def balcony_headman():
    b = spring_sky(500, "#b6d4e8", "#f6f6ee") + meadow(500, ("#98b658", "#6c8a3c"), 61) + clouds(63, 5, 30, 240)
    b += rect(0, 620, W, 280, "#a88a5a") + vgrad(0, 620, W, 280, "#b89868", "#7a5a38") + rect(0, 600, W, 30, "#8a6a3c") + "".join(rect(x, 460, 22, 160, "#8a6a3c") for x in range(30, W, 180)) + rect(0, 440, W, 30, "#8a6a3c")
    b += blossom_tree(160, 440, 240, seed=7, cols=("#7aa44c", "#6a943c", "#5a8434")) + "".join(ell(x, y, 8, 5, "#fff", op(.9)) for x, y in ((600, 520), (1000, 480), (700, 400)))
    b += mitya(480, 900, 1.9, 1, coat="#2e3a56", sit=True, seat="#b89a60", arm=[(20, 60), (50, 70)]) if False else wicker_sofa(560, 900, 1.5) + mitya(560, 880, 1.5, 1, coat="#2e3a56", sit=True, arm=[(20, 60), (50, 60)], arm2=[(10, 60), (30, 80)])
    b += horse(1220, 900, 1.4, -1, col="#3a2a20") + headman(1160, 640, 1.2, -1, arm=[(-20, 60), (-50, 90)], arm2=[(0, 70), (10, 110)], sit=True) if False else horse(1230, 900, 1.5, -1, col="#3a2a20") + g(headman(0, 0, 1.0, -1, arm=[(-20, 60), (-50, 90)], arm2=[(0, 70), (10, 110)]), 1220, 650, 1.0)
    return b


def morning_wallpaper():
    b = rect(0, 0, W, 660, "#e8d680") + "".join(rect(x, 0, 18, 660, "#d8c460", 0, op(.7)) for x in range(10, W, 70)) + "".join(path(f"M{x} {y} q10 -16 20 0 q-10 14 -20 0", "#c8b050", op(.6)) for x in range(40, W, 140) for y in (120, 300, 480))
    b += rect(0, 590, W, 70, "#00000030") + vgrad(0, 660, W, 240, "#9a7a50", "#5a4028")
    b += window(1080, 90, 340, 400, ("#a8d0f0", "#fff6d8"), rain=False, curtain="#a89060", garden=True, seed=131) + glow(1250, 260, 600, "#fff0b0", .35)
    b += rect(200, 480, 380, 180, "#8a6a40", 6) + rect(200, 480, 380, 20, "#6a4a28") + photo(300, 380, 80, 100, -4) + rect(500, 520, 40, 8, "#d8b050")
    b += mitya(760, 900, 2.0, 1, coat="#f0ece0", arm=[(24, 60), (50, 70)], arm2=[(10, 70), (40, 80)], tilt=6) + g(photo(0, 0, 70, 90, -2), 810, 590, 1.0)
    return b


def racing_droshky():
    b = spring_sky(520, "#c8d4e0", "#f2f0e6") + clouds(67, 8, 60, 300, "#f6f4ec", .8)
    b += path("M0 520 C400 480 900 540 1600 500 L1600 900 L0 900 Z", "#a89868") + vgrad(0, 520, W, 380, "#9aae58", "#6a8038") + "".join(path(f"M{x} 620 L{x - 140} 900", "none", "#5a4a30", 4, op(.5)) for x in range(100, W, 200))
    b += path("M0 600 L1600 560 L1600 640 L0 700 Z", "#c8b080") + "".join(ell(x, 560, 70, 18, "#7a9c44") for x in (300, 900, 1400))
    b += g(rect(-100, -110, 330, 24, "#3a2a1c", 6) + circ(-30, -34, 52, "#2a2018") + circ(180, -34, 52, "#2a2018") + circ(-30, -34, 28, "#c8a870") + circ(180, -34, 28, "#c8a870") + path("M-110 -110 L-130 -150", "none", "#3a2a1c", 8) + rect(-60, -146, 160, 36, "#6a3a2a", 8), 760, 800, 1.2) if False else ""
    b += g(rect(-170, -120, 340, 26, "#3a2a1c", 8) + circ(-110, -42, 56, "#2a2018") + circ(110, -42, 56, "#2a2018") + circ(-110, -42, 30, "#d8bc88") + circ(110, -42, 30, "#d8bc88") + rect(-140, -170, 280, 54, "#6a3a2a", 12), 700, 840, 1.25)
    b += horse(1060, 840, 1.45, -1, col="#6a3c24") + headman(860, 700, 1.3, -1, arm=[(-30, 50), (-80, 56)], arm2=[(-14, 60), (-70, 52)]) + mitya(560, 700, 1.3, -1, coat="#2e3a56", arm=[(-10, 60), (-8, 100)], tilt=5)
    b += "".join(ell(x, 820, 40, 8, "#c8b490", op(.6)) for x in (200, 360, 1300)) + "".join(circ(x, y, 18, "#c8b490", op(.35)) for x, y in ((380, 780), (260, 800), (190, 770)))
    return b


def belfry_evening():
    b = vgrad(0, 0, W, 900, "#e8a870", "#c8788a", "#6a5088") + glow(300, 400, 700, "#ffd890", .5) + clouds(71, 8, 100, 400, "#f0b890", .5)
    b += hill(620, "#5a4a5a", 3) + hill(700, "#3a2e44", 5) + "".join(blossom_tree(x, 720, 250, seed=x, cols=("#d8a0b0", "#c890a8", "#e8b8c0")) for x in (200, 600, 1000, 1500))
    b += g(rect(-40, -300, 80, 300, "#e8dcc0") + path("M-48 -300 L0 -400 L48 -300 Z", "#4a6a44") + circ(0, -420, 12, "#f4d880") + path("M0 -430 L0 -480 M-20 -460 L20 -460", "none", "#f4d880", 6) + rect(-24, -270, 48, 80, "#2a2030") + rect(-10, -250, 20, 50, "#f4d880", 0, op(.6)), 1180, 700, 1.4)
    b += headman(300, 880, 1.8, 1, arm=[(10, 70), (30, 80)]) + mitya(520, 880, 1.8, 1, coat="#2e3a56", arm=[(-4, 70), (0, 110)])
    b += rect(0, 780, W, 120, "#3a2e3a") if False else ""
    return b


def yellow_shirt_walk():
    return garden_bloom()


def orchard_alyonka():
    b = spring_sky(470, "#c0c8d0", "#e0e4e0") + clouds(73, 7, 40, 300, "#8a8e96", .8) + path("M0 0 L1600 0 L1600 180 L0 260 Z", "#8a9098", op(.5))
    b += meadow(470, ("#8aa458", "#5a7a34"), 75) + path("M0 470 L1600 470 L1600 540 L0 540 Z", "#223c2a") + "".join(spruce(x, 570, h) for x, h in ((100, 340), (240, 400), (380, 360), (520, 320)))
    b += "".join(blossom_tree(x, 690 + (x % 30), 280 + (x % 40), seed=x, cols=("#7ea84c", "#6a9a40", "#8aae54")) for x in (780, 1100, 1380, 1530))
    b += path("M0 700 L1600 640 L1600 700 L0 760 Z", "#7a6a48", op(.4)) + glashka(260, 880, 1.5, 1, arm=[(20, 70), (30, 100)]) + anyutka(430, 880, 1.45, 1)
    b += alyonka(940, 880, 1.85, 1, arm=[(30, 60), (40, 100)], arm2=[(8, 70), (20, 120)]) + g(rect(-3, -230, 6, 230, "#5a4028") + path("M-24 -230 L24 -230 M-24 -200 L24 -200 M-24 -170 L24 -170", "none", "#8a8a90", 4), 1010, 890, 1)
    b += headman(1260, 900, 1.8, -1, arm=[(-20, 40), (-40, 60)], coat="#6a6a58") + mitya(1120, 900, 1.7, -1, coat="#f0c850", arm=[(-6, 70), (-4, 112)], tilt=2) if False else headman(1300, 900, 1.8, -1, coat="#6a6a58") + mitya(1130, 900, 1.8, -1, coat="#e8c040", arm=[(-6, 70), (-4, 112)], tilt=2)
    b += g(path("M0 0 L110 -26 L120 0 Z", "#7a6a48") if False else "", 0, 0, 1)
    return b


def girls_lunch():
    b = vgrad(0, 0, W, 520, "#b8c4d0", "#e0e4e0") + "".join(spruce(x, 700, h) for x, h in ((60, 540), (220, 600), (380, 560), (540, 620), (700, 580), (860, 600), (1020, 560), (1180, 620), (1340, 580), (1500, 560)))
    b += meadow(680, ("#7a9c4c", "#58783a"), 79) + path("M0 700 Q800 640 1600 720 L1600 760 Q800 690 0 760 Z", "#8a7a52", op(.5))
    cols = ["#c85a6a", "#5a78b8", "#d8a050", "#7a5aa0", "#5a9a6a", "#d85a8a"]
    for i, x in enumerate((220, 400, 600, 800, 1000, 1220)):
        b += woman(x, 860 + (i % 2) * 20, 1.05, 1 if i % 2 else -1, dress=cols[i], hair=("#7a4a2a", "#2a1a14", "#c04a28")[i % 3], style="scarf", sit=True, arm=[(30, 50), (40, 80)])
    b += "".join(g(ell(0, 0, 26, 8, "#e8d8b0") + ell(0, -4, 22, 6, "#f0e4c4"), x, 900, 1) for x in (330, 700, 1100)) + g(rect(-10, -50, 20, 50, "#e8e4d8", 4), 520, 840, 1) + g(rect(-10, -50, 20, 50, "#d8d0c0", 4), 1120, 850, 1)
    b += headman(1450, 900, 1.8, -1, coat="#6a6a58") + mitya(1340, 900, 1.8, -1, coat="#e8c040", arm=[(-6, 70), (-4, 112)])
    return b


def church_path():
    b = spring_sky(500, "#a8d0ee", "#fff8e0") + clouds(83, 6, 30, 220) + meadow(500, ("#a8c460", "#74943c"), 85)
    b += path("M300 900 C500 760 900 640 1100 560 L1180 560 C1000 660 760 780 760 900 Z", "#d8c8a0") + "".join(birch(x, 560 + (x % 60), 360, seed=x, leaf=("#78a040", "#88b04c", "#68903a")) for x in (80, 260, 1300, 1480))
    b += g(rect(-60, -330, 120, 330, "#e8e0cc") + path("M-70 -330 L0 -450 L70 -330 Z", "#4a7a52") + circ(0, -470, 14, "#f6d070") + path("M0 -484 L0 -540 M-22 -516 L22 -516", "none", "#f6d070", 7) + rect(-26, -290, 52, 100, "#2a2030") + rect(-14, -270, 28, 60, "#f6d070", 0, op(.5)), 1260, 600, 1.2)
    b += glow(1000, 120, 700, "#fff0b0", .4) + mitya(620, 900, 2.1, 1, coat="#2e3a56", arm=[(20, 70), (40, 110)], arm2=[(0, 70), (10, 120)]) + "".join(ell(x, y, 8, 5, "#f8f4ec", op(.9)) for x, y in ((420, 380), (900, 300), (1100, 420)))
    b += g(ell(0, 0, 16, 12, "#ffd04a"), 0, 0, 0)
    return b


def balcony_telegram():
    b = balcony_headman()
    return b


def gallop_rye():
    b = vgrad(0, 0, W, 560, "#9cc0e0", "#e8ecea") + clouds(89, 7, 30, 260) + hill(560, "#4a6a44", 8)
    b += vgrad(0, 540, W, 360, "#a8b068", "#7a8840") + "".join(path(f"M0 {y} Q400 {y - 40} 800 {y} T1600 {y}", "none", "#cfd6b0", 18, op(.5)) for y in range(600, 900, 50))
    b += "".join(path(f"M{x} {y} c10 -14 22 -14 28 0", "none", "#2a2420", 3) for x, y in ((300, 200), (700, 140), (1200, 260)))
    b += g(rect(-170, -120, 340, 26, "#3a2a1c", 8) + circ(-110, -42, 56, "#2a2018") + circ(110, -42, 56, "#2a2018") + circ(-110, -42, 30, "#d8bc88") + circ(110, -42, 30, "#d8bc88") + rect(-140, -170, 280, 54, "#6a3a2a", 12), 600, 850, 1.25) + horse(1000, 850, 1.45, -1, col="#3a2418")
    b += headman(760, 700, 1.3, -1, arm=[(-30, 50), (-80, 56)]) + mitya(450, 700, 1.3, -1, coat="#2e3a56", arm=[(-10, 60), (-8, 100)], tilt=6)
    b += "".join(line(x, 800, x - 200, 800, "#e8dcc0", 3, op(.4)) for x in (340, 1300)) + "".join(ell(x, 870, 100, 10, "#c8b48a", op(.4)) for x in (250, 300))
    return b


def foresters_lodge():
    b = vgrad(0, 0, W, 900, "#bcd4a8", "#6a8a48") + "".join(tree(x, 760, h, trunk="#2a2018", leaf=("#4a7a34", "#5a8a3c", "#3a6a2c"), seed=x) for x, h in ((100, 600), (330, 560), (1300, 640), (1500, 600)))
    b += path("M0 760 L1600 760 L1600 900 L0 900 Z", "#58783a") + tufts(91, 780, 890, 70, "#3a5a28") + flowers(93, 0, W, 780, 890, 40, ("#f4f0e8", "#e8c040", "#e07a8a"))
    b += g(rect(-250, -200, 500, 200, "#8a6a40") + "".join(rect(-250, -200 + i * 40, 500, 6, "#6a4a28") for i in range(5)) + path("M-290 -196 L0 -330 L290 -196 Z", "#5a4a30") + rect(-190, -140, 90, 80, "#14100c") + glow(-145, -100, 100, "#ffc873", .5) + rect(100, -140, 90, 80, "#14100c") + rect(-30, -150, 60, 150, "#3a2418"), 800, 800, 1.6)
    b += "".join(circ(x, y, 3, "#ffd890", op(.7)) for x, y in ((180, 300), (520, 160), (1100, 220), (1450, 340)))
    b += alyonka(280, 900, 1.8, 1, sit=True, seat="#6a4a30", arm=[(30, 60), (60, 80)]) + g(ell(0, 0, 20, 12, "#e8e0d0") + ell(18, -8, 10, 10, "#e8e0d0"), 130, 880, 1.4) + g(ell(0, 0, 20, 12, "#c8a888") + ell(18, -8, 10, 10, "#c8a888"), 420, 890, 1.3) if False else alyonka(280, 900, 1.8, 1, arm=[(30, 60), (60, 80)]) + g(ell(0, 0, 24, 14, "#e8e0d0") + ell(20, -10, 12, 12, "#e8e0d0"), 130, 880, 1.4) + g(ell(0, 0, 24, 14, "#c8a888") + ell(20, -10, 12, 12, "#c8a888"), 420, 890, 1.3)
    b += horse(1280, 880, 1.2, -1, col="#3a2418") if False else ""
    return b


def forest_evening():
    b = vgrad(0, 0, W, 900, "#f0b878", "#a8683a", "#2a2e26") + glow(1200, 260, 700, "#ffc060", .55)
    b += "".join(tree(x, 900, h, trunk="#241a12", leaf=("#2a4a30", "#345a38", "#1e3a26"), seed=x) for x, h in ((100, 800), (360, 760), (640, 820), (1380, 780), (1540, 820)))
    b += path("M0 700 C300 640 700 720 1000 800 L1000 900 L0 900 Z", "#1a2a1e") + path("M0 650 Q400 600 800 700 Q1000 740 1100 900 L0 900 Z", "#2a3a26", op(.9))
    b += "".join(path(f"M{x} 0 L{x + 220} 900", "none", "#ffd890", 30, op(.09)) for x in (900, 1100, 1300))
    b += alyonka(960, 800, 1.1, 1, arm=[(30, 60), (50, 30)]) + mitya(380, 650, 1.5, 1, coat="#e8c040", arm=[(10, 70), (30, 110)])
    b += "".join(g(circ(0, 0, 12, "#f4efe0") + circ(0, 0, 5, "#e8c040"), x, y, 1) for x, y in ((140, 860), (520, 840), (760, 870), (60, 800))) + tufts(97, 820, 890, 40, "#1a3a22")
    return b


def return_dusk():
    b = vgrad(0, 0, W, 560, "#2a3a74", "#a85a78", "#f0a868") + "".join(path(f"M{x} {y} q14 -6 40 0", "none", "#f6e8c0", 3, op(.6)) for x, y in ((150, 160), (360, 120)))
    b += vgrad(0, 540, W, 360, "#4a6048", "#1a2a1c") + "".join(path(f"M0 {y} Q500 {y - 30} 1000 {y} T1600 {y}", "none", "#6a8a58", 12, op(.4)) for y in range(620, 900, 60))
    b += "".join(path(f"M{x} 60 L{x + 90} 120 L{x + 20} 100 L{x + 120} 220 Z", "#fff8d0", op(.5 - k * .1)) for k, x in enumerate((1250, 1380))) if False else ""
    b += g(path("M0 0 L50 -60 L20 -20 L70 -100 L30 -40 Z", "#fff0b0", op(.9)), 1380, 300, 1.6) + glow(1400, 240, 160, "#fff0c0", .5)
    b += g(rect(-170, -120, 340, 26, "#2a2018", 8) + circ(-110, -42, 56, "#14100c") + circ(110, -42, 56, "#14100c") + rect(-140, -170, 280, 54, "#3a2218", 12), 600, 850, 1.25) + horse(1030, 850, 1.45, -1, col="#241a12")
    b += g(headman(0, 0, 1.0, -1, arm=[(-30, 50), (-80, 56)], coat="#5a4a34"), 760, 690, 1.3) + g(mitya(0, 0, 1.0, -1, coat="#2e3a56", arm=[(-10, 60), (-8, 100)], tilt=0), 450, 690, 1.3)
    return b


def empty_house_dusk():
    b = vgrad(0, 0, W, 900, "#e8c888", "#b87a58") + wall("#e4d4b4", "#d4c4a4", "#8a6a40", 660)
    b += "".join(window(x, 100, 240, 420, ("#e8b070", "#f6e0a0"), rain=False, curtain="#b88a5a", garden=True, seed=x) for x in (160, 560, 960)) + glow(800, 360, 900, "#ffd890", .3)
    b += rect(0, 660, W, 240, "#8a6a40") + vgrad(0, 660, W, 240, "#a88050", "#4a3220") + "".join(path(f"M{x} 660 L{x + (x - 800) * .5:.0f} 900", "none", "#00000030", 3) for x in range(0, W, 120))
    b += "".join(path(f"M{100 + i * 200} 640 l60 60", "none", "#00000010", 0) for i in range(4))
    b += "".join(g(path("M0 0 L120 0 L100 520 L-20 520 Z", "#ffd890", op(.12)), x, 380, 1) for x in (160, 560, 960))
    b += mitya(1300, 900, 2.0, -1, coat="#2e3a56", arm=[(-10, 70), (-6, 120)], arm2=[(-4, 70), (6, 120)], tilt=-4) + rect(0, 0, 0, 0, "#000")
    b += g(circ(0, 0, 9, "#f08ab0"), 1480, 340, 1) + g(circ(0, 0, 4, "#ffd0e0"), 1480, 340, 1) if False else circ(700, 250, 4, "#f08a9a") + glow(700, 250, 40, "#f08a9a", .6)
    return b


def dusk_garden_crescent():
    b = vgrad(0, 0, W, 640, "#2a2e5a", "#8a5a7a", "#f0b078") + path("M1180 120 A90 90 0 1 0 1180 300 A70 70 0 1 1 1180 120 Z", "#f6eed0") + glow(1150, 210, 260, "#fff0c8", .35) if False else vgrad(0, 0, W, 640, "#2a2e5a", "#8a5a7a", "#f0b078") + path("M1180 130 A80 80 0 1 0 1180 290 A62 62 0 1 1 1180 130 Z", "#f6eed0") + glow(1150, 210, 260, "#fff0c8", .35)
    b += rect(0, 600, W, 300, "#14201a") + vgrad(0, 600, W, 300, "#1c2c20", "#0c140e")
    b += "".join(ell(x, y, r, r * .8, c) for x, y, r, c in [(100, 560, 150, "#1a2a1e"), (330, 600, 130, "#182818"), (600, 560, 120, "#1e3022"), (900, 580, 140, "#182a1c"), (1300, 590, 170, "#1a2a1e"), (1520, 570, 130, "#182818")])
    b += "".join(blossom_tree(x, 760, 340, seed=x, cols=("#3a4a44", "#34443e", "#2c3c38"), trunk="#0e1210") for x in (180, 520, 1020, 1420))
    b += g(path("M-200 0 L0 -260 L200 0 Z", "#2a2a24") + rect(-26, -6, 52, 10, "#00000000"), 1250, 640, 0.0)
    b += "".join(path(f"M{x} {y} l{dx} -16", "none", "#d8d0b0", 2, op(.35)) for x, y, dx in ((140, 800, 12), (600, 840, 12), (1100, 820, 10)))
    b += g(rect(0, 0, 0, 0, "#000"), 0, 0, 0) + mitya(560, 900, 2.0, 1, coat="#26304a", arm=[(10, 70), (14, 112)], arm2=[(4, 70), (6, 120)], tilt=-8)
    b += "".join(moth(x, y, 1.0) for x, y in ((900, 520), (1040, 480), (1150, 560), (800, 600)))
    return b


def hut_moths():
    b = vgrad(0, 0, W, 640, "#242a58", "#6a4a72", "#c88a7a") + circ(1240, 200, 6, "#f6eed0") + path("M1220 120 A72 72 0 1 0 1220 264 A56 56 0 1 1 1220 120 Z", "#f6eed0")
    b += rect(0, 620, W, 280, "#12201a") + vgrad(0, 620, W, 280, "#1a2a1e", "#0a120c")
    b += "".join(blossom_tree(x, 700 + (x % 40), 400 + (x % 50), seed=x, cols=("#222e28", "#1e2a24", "#2a3830"), trunk="#0a0e0c") for x in (120, 380, 1200, 1480)) + "".join(ell(x, 640, 90, 80, "#1a2a1e") for x in (60, 300, 1000, 1400, 1560))
    b += hut(780, 860, 2.0, True) + glow(780, 700, 300, "#3a2a20", .3)
    b += "".join(moth(x, y, 1.6) for x, y in ((540, 460), (640, 380), (980, 440), (1060, 560), (860, 330), (480, 620), (1130, 380))) + "".join(path(f"M{x} {y} q12 -14 24 0 q-12 14 -24 0", "none", "#efe6cc", 2, op(.5)) for x, y in ((700, 300), (900, 520)))
    b += mitya(430, 900, 2.1, -1, coat="#26304a", arm=[(-10, 70), (-14, 112)], arm2=[(-4, 70), (-6, 120)], tilt=3)
    return b


def hut_antares():
    b = vgrad(0, 0, W, 900, "#10163a", "#2a3470", "#4a4a7a") + "".join(circ(x, y, r, "#f4efe0", op(f"{o:.2f}")) for x, y, r, o in [(200, 100, 2, .8), (500, 220, 1.6, .7), (900, 120, 2, .9), (1300, 300, 1.6, .7), (1450, 90, 2.4, .9), (680, 420, 1.6, .6), (1100, 520, 1.8, .7)])
    b += circ(800, 470, 9, "#ff4a3a") + glow(800, 470, 90, "#ff3a2a", .6) + path("M1180 90 A60 60 0 1 0 1180 210 A46 46 0 1 1 1180 90 Z", "#f6eed0") if False else circ(800, 470, 9, "#ff4a3a") + glow(800, 470, 90, "#ff3a2a", .6)
    b += "".join(line(x, y, x + dx, y + dy, "#0a0c18", w) for x, y, dx, dy, w in [(0, 700, 400, -250, 14), (400, 450, 200, -80, 8), (200, 520, 120, 100, 7), (1600, 640, -460, -200, 14), (1140, 440, -150, -110, 8), (1500, 600, -90, 120, 7), (700, 330, 60, -120, 6)])
    b += "".join(ell(x, y, 36, 22, "#0e1420") for x, y in ((120, 640), (260, 570), (520, 400), (640, 360), (1260, 480), (1400, 540), (980, 380)))
    b += path("M0 0 L800 0 L0 900 Z", "#1c1608") + path("M1600 0 L800 0 L1600 900 Z", "#1c1608") + path("M0 900 L800 0 L1600 900 Z", "none") + path("M0 900 L0 0 M0 0 L800 0 L1600 0 L1600 900 Z", "none")
    b += path("M0 0 L1600 0 L1600 900 L0 900 Z M80 900 L800 -40 L1520 900 Z", "#241c0c", e='fill-rule="evenodd"') + "".join(line(x, 900, 800 + (x - 800) * .1, -40, "#3a2c14", 5, op(.6)) for x in (180, 330, 500, 1120, 1280, 1440))
    b += "".join(moth(x, y, 1.2) for x, y in ((600, 600), (1000, 560))) + rect(0, 860, W, 40, "#3a2c14")
    return b


def rain_garden():
    b = vgrad(0, 0, W, 900, "#4a5058", "#2a3030") + clouds(95, 10, 0, 340, "#2a2e34", .85)
    b += vgrad(0, 540, W, 360, "#3a5a3a", "#14281a") + "".join(blossom_tree(x, 690 + (x % 50), 380 + (x % 60), seed=x, cols=("#2e5a34", "#24482c", "#386a3c"), trunk="#1e1812") for x in (100, 440, 1060, 1380))
    b += rect(0, 700, W, 200, "#1a281c", op(.0)) + "".join(ell(x, y, 100, 12, "#5a7a88", op(.6)) for x, y in ((300, 840), (800, 870), (1200, 820)))
    b += mitya(760, 900, 2.2, 1, coat="#3a4458", hair="#14101a", tilt=12, arm=[(10, 70), (20, 108)], arm2=[(0, 70), (4, 120)])
    b += rain(97, 700, .55, "#d8e4f0") + rain(98, 300, .35, "#b8c8d8")
    return b


def wet_straw_hut():
    return hut_moths()


def dark_room_rain():
    b = wall("#1c2230", "#161c28", "#241c20", 660) + window(1040, 100, 340, 440, ("#0a0e1c", "#2a3a58"), rain=True, seed=141, curtain="#2a2a44", garden=False)
    b += rect(0, 660, W, 240, "#201a1e") + vgrad(0, 660, W, 240, "#2a2228", "#0e0a0e") + bed(520, 840, 1.6, "#2a3a5a", "#9aa4b8") + g(rect(-50, 0, 100, 60, "#14101a"), 520, 620, 0)
    b += g(circ(0, 0, 36, "#d8b090", op(.0)), 0, 0, 1)
    b += g(ell(0, 0, 110, 30, "#0a0a12", op(.5)), 520, 800, 1) + g(ell(-60, -40, 60, 28, "#c0c8d8") + ell(60, -26, 120, 34, "#1e2a46"), 520, 640, 1.1) if False else ""
    b += g(ell(0, 0, 60, 30, "#c0c8d8") , 360, 700, 1.0) + g(path("M0 0 C40 -40 140 -40 320 -10 L320 40 L0 40 Z", "#1e2a46"), 380, 690, 1)
    b += g(path("M-30 0 C-30 -50 30 -50 30 0 Z", "#14101a") + circ(0, -48, 34, "#d8b090"), 440, 690, 1) if False else ""
    b += "".join(g(path("M0 0 L40 -120 L-40 -120 Z", "#8a8a9a", op(.08)), x, 600, 1) for x in (700, 900))
    b += glow(1210, 320, 420, "#9ab0d8", .18) + g(rect(0, -200, 120, 200, "#14101a", 0, op(.0)), 0, 0, 0)
    b += g(path("M0 0 C10 -30 -10 -50 8 -90 C14 -50 -4 -30 6 0 Z", "#6a7a98", op(.3)), 1010, 640, 1.6)
    return b


def night_window_rain():
    b = wall("#141a28", "#10162a", "#1a1418", 660) + window(540, 80, 520, 520, ("#060a16", "#1c2a48"), rain=True, seed=151, curtain="#1a1a30", garden=False)
    b += "".join(path(f"M{x} 90 C{x + 10} 300 {x - 8} 460 {x + 4} 590", "none", "#9ab0d8", 2, op(.35)) for x in (620, 760, 900, 1000))
    b += rect(0, 660, W, 240, "#1a1418") + vgrad(0, 660, W, 240, "#201a1e", "#08060a") + g(path("M0 0 L400 60 L400 400 L0 340 Z", "#262230"), 1100, 560, 1.0) if False else rect(0, 660, W, 240, "#1a1418")
    b += g(rect(-140, -70, 280, 70, "#2a1c20", 6) + rect(-120, -64, 110, 50, "#14101a") + rect(-4, -64, 112, 50, "#14101a") + rect(-20, -40, 40, 6, "#c8b898", op(.0)) + path("M-4 -32 L110 -32", "none", "#8a98b8", 3, op(.6)), 1180, 860, 1.4)
    b += g(rect(-24, -240, 48, 240, "#2a1c20") + rect(-60, -248, 120, 18, "#3a2a28") + rect(-70, -330, 12, 90, "#14101a"), 1180, 640, 0.0)
    b += g(ell(0, 0, 30, 20, "#c8b898", op(.0)), 0, 0, 1)
    b += g(path("M-170 0 L170 0 L150 -60 L-150 -60 Z", "#2a3450") + rect(-190, -170, 40, 170, "#2a1c20") + rect(-180, -80, 360, 30, "#2a1c20"), 360, 880, 1.2)
    b += glow(800, 330, 520, "#8aa0d0", .15) + "".join(ell(x, y, 5, 3, "#8aa0d0", op(.4)) for x, y in ((700, 800), (900, 780)))
    b += mitya(790, 920, 2.0, 1, sit=True, seat=None, coat="#1e243c", arm=[(10, 70), (16, 110)], arm2=[(6, 70), (10, 112)], tilt=18).replace("<g ", "<g opacity='.92' ", 1) if False else g(path("M0 0 C-10 -60 10 -110 40 -150 C60 -170 80 -150 90 -110 C100 -60 110 -20 100 0 Z", "#1a2038") + circ(70, -180, 34, "#c8a888") + path("M40 -200 Q70 -234 104 -204 L100 -190 Q70 -214 44 -190 Z", "#14101a") + rect(60, -145, 40, 80, "#232c4c") + path("M90 -130 L130 -90", "none", "#1a2038", 22), 780, 900, 1.9)
    return b


NAMES = {"01_tverskoy_spring": tverskoy_spring, "02_kislovka_room": kislovka_room, "02a_december_moscow": december_moscow, "03_exam_stage": exam_stage, "04_corridor_veil": corridor_veil,
         "05_packing_protasov": packing_protasov, "06a_cab_through_moscow": cab_through_moscow, "06_station_platform": station_platform, "07_train_dusk": train_dusk,
         "08_night_village_rain": night_village_rain, "09_estate_morning": estate_morning, "10_parasha_floors": parasha_floors, "11_spring_ride": spring_ride, "12_owl_night": owl_night,
         "13_coffin_lid_porch": coffin_lid_porch, "14_window_rooks": window_rooks, "15_letter_in_orchard": letter_in_orchard, "16_garden_bloom": garden_bloom,
         "17_library_journals": library_journals, "18_orchard_girls": orchard_girls, "18d_cuckoo_fir": cuckoo_fir, "19_mirror_balcony": mirror_balcony, "19b_mothers_room": mothers_room,
         "20_evening_pacing": evening_pacing, "21_moon_night": moon_night, "22_spruce_avenue": spruce_avenue, "23_balcony_headman": balcony_headman, "24_morning_wallpaper": morning_wallpaper,
         "25_racing_droshky": racing_droshky, "25c_belfry_evening": belfry_evening, "26_orchard_alyonka": orchard_alyonka, "26c_girls_lunch": girls_lunch, "28_church_path": church_path,
         "29_balcony_telegram": balcony_telegram, "30_gallop_rye": gallop_rye, "31_foresters_lodge": foresters_lodge, "32_forest_evening": forest_evening, "33_return_dusk": return_dusk,
         "35_empty_house_dusk": empty_house_dusk, "36_dusk_garden_crescent": dusk_garden_crescent, "36b_hut_moths": hut_moths, "36c_hut_antares": hut_antares,
         "37_rain_garden": rain_garden, "38_dark_room_rain": dark_room_rain, "39_night_window_rain": night_window_rain}


# ---------------------------------------------------------------- covers (3000x3000)
def cover(lang="en"):
    S = 3000
    b = f'<rect width="{S}" height="{S}" fill="#1a1020"/>' + vgrad(0, 0, S, 2200, "#2a2a58", "#7a4a74", "#e89a7a")
    r = R(401)
    b += "".join(circ(r.uniform(0, S), r.uniform(0, 1300), r.uniform(2, 5), "#f4e8d8", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(80))
    b += path("M2300 380 A190 190 0 1 0 2300 760 A150 150 0 1 1 2300 380 Z", "#f6eed0") + glow(2250, 570, 800, "#fff0c8", .25) + circ(1500, 1080, 12, "#ff4a3a") + glow(1500, 1080, 180, "#ff3a2a", .55)
    b += path("M0 2100 C500 2040 1000 2110 1500 2060 C2000 2010 2500 2080 3000 2040 L3000 3000 L0 3000 Z", "#12201a") + vgrad(0, 2250, S, 750, "#1a2c20", "#08100a")
    for x, h, sd in ((200, 1200, 1), (640, 1000, 2), (2400, 1100, 3), (2800, 1300, 4)):
        b += blossom_tree(x, 2300, h, seed=sd, cols=("#f2e8ea", "#ecd8de", "#f6f0ee"), trunk="#1a120e")
    b += hut(1500, 2500, 5.0, True)
    b += g(mitya(0, 0, 1, 1, coat="#26304a", arm=[(10, 70), (14, 112)], arm2=[(4, 70), (6, 120)], tilt=-6), 780, 3000, 3.4) + g(katya(0, 0, 1, -1, dress="#8a94ac", arm=[(-10, 70), (-14, 100)]).replace("opacity", "opacity"), 2260, 3000, 3.2)
    b += "".join(moth(x, y, 5) for x, y in ((1200, 1650), (1750, 1560), (1950, 1780), (1000, 1850), (1500, 1760)))
    if lang == "ru":
        a, t, sub = "ИВАН БУНИН", [("Митина", 340), ("любовь", 340)], ["ПОВЕСТЬ · 1924"]
    else:
        a, t, sub = "IVAN BUNIN", [("Mitya’s", 340), ("Love", 340)], ["A NOVELLA · 1924"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="250" font-size="100" letter-spacing="30" fill="{GOLD}">{a}</text>'
    y = 560
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y + 130 + k * 120}" font-size="78" letter-spacing="14" fill="{CREAM}" opacity=".88">{w}</text>'
    return svg(b + txt + "</g>", S, S, False)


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

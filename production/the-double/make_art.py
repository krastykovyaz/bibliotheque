#!/usr/bin/env python3
"""The illustrations of The Double: art/*.svg (1600x900) and the two covers (3000x3000). Flat colour figures, always the same people:
Mr. Golyadkin senior and junior are the SAME man drawn twice (same face, bald patch, grey-green uniform coat, round hat): junior is the mirror of senior (flipped, brighter pose),
never a caricature. Krestyan Ivanovich: heavy, grey whiskers, black coat; Andrey Filippovich: stout, grey, blue coat with a chain; Anton Antonovich: thin kindly old clerk;
Petrushka: green livery; Olsufy Ivanovich: old, bald, on crutches; Klara: slim, fair-haired, in pink; His Excellency: black coat with a star.
ALIAS maps every scene name of the story (tr/*.txt) to the picture that shows it: one picture serves several scenes of the same place. Run: writes art/*.svg (render.py makes the PNGs)."""
import math, os
from artlib import *

NIGHT = ("#10162a", "#2a3050")
COAT, HAT = "#3e4a44", "#26302c"


# ---------------------------------------------------------------- the people
def G(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", COAT)
    return man(x, y, s, flip, hair="#6a4a2c", style="bald", wide=.92, **k)


def PET(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3f6a4a")
    return man(x, y, s, flip, hair=BROWN, style="short", wide=.9, tall=.95, **k)


def KRE(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#24222c")
    return man(x, y, s, flip, hair=GREY, style="short", beard=(GREY, 38), wide=1.12, **k)


def AND(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#26365a")
    return man(x, y, s, flip, hair=GREY, style="bald", wide=1.18, chain=True, tall=.98, **k)


def ANT(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#4a4034")
    return man(x, y, s, flip, hair="#c8c4bc", style="bald", wide=.82, tall=.94, **k)


def OLS(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#4a3a50")
    return man(x, y, s, flip, hair=GREY, style="bald", wide=1.25, tall=.92, **k) + g(line(-30, -150, -70, 0, "#4a2e1c", 9) + line(30, -150, 70, 0, "#4a2e1c", 9), x, y, s, flip)


def VLA(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2c3a5a")
    return man(x, y, s, flip, hair="#d8b060", style="short", tall=1.03, wide=.95, shirt="#f4efe2", **k)


def EXC(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#14141c")
    return man(x, y, s, flip, hair=GREY, style="bald", wide=1.2, tall=1.04, chain=True, **k)


def CLK(x, y, s=1.0, flip=1, n=0, **k):
    k.setdefault("coat", ["#3a4254", "#4a3a3a", "#38483c", "#52483a", "#2e3a4a"][n % 5])
    return man(x, y, s, flip, hair=[BROWN, "#8a6a3a", "#2a2018", "#b89a5a"][n % 4], style="short", wide=.9 + .05 * (n % 3), **k)


def COACH(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#6a4a30")
    return man(x, y, s, flip, hair="#a8503a", style="short", beard=("#a8503a", 40), wide=1.2, **k)


def GER(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#5a3a3a")
    return man(x, y, s, flip, hair="#c8c4bc", style="bald", wide=.9, **k)


def KLA(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#d8a8b8")
    return woman(x, y, s, flip, hair="#a8743c", style="long", **k)


def KAR(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#4a6a50")
    return woman(x, y, s, flip, hair="#c8a060", style="bun", wide=1.3, **k)


def LADY(x, y, s=1.0, flip=1, n=0, **k):
    k.setdefault("dress", ["#8a5a7a", "#5a7a8a", "#a8805a", "#6a8a6a", "#9a6a6a"][n % 5])
    return woman(x, y, s, flip, hair=["#6a4a2c", "#c8a060", "#3a2a24", "#a8743c"][n % 4], style="bun" if n % 2 else "long", **k)


def hat_on(x, y, s=1.0, flip=1, dy=-355):
    """a round hat for a standing man whose feet are at (x, y)"""
    return g(ell(6, dy, 34, 10, HAT) + rect(-18, dy - 34, 48, 36, HAT, 8), x, y, s, flip)


def hatted(fig, x, y, s=1.0, flip=1, dy=-352):
    return fig + hat_on(x, y, s, flip, dy)


# ---------------------------------------------------------------- things (from the Diary)
def chair(x, y, s=1.0, col="#4a2e1c", flip=1):
    return g(rect(-40, -90, 80, 14, col, 5) + rect(-38, -76, 10, 76, col) + rect(28, -76, 10, 76, col) + rect(-42, -200, 12, 118, col, 5), x, y, s, flip)


def desk(x, y, w=520, top="#4a2e1c"):
    """y = the top surface."""
    b = rect(x - w / 2, y, w, 22, top, 4) + rect(x - w / 2 + 20, y + 22, 26, 150, top) + rect(x + w / 2 - 46, y + 22, 26, 150, top) + rect(x - w / 2 + 46, y + 22, w - 92, 60, "#3a2216")
    b += rect(x - w / 2 + 60, y - 6, 120, 8, "#efe6d2", 2) + rect(x - w / 2 + 66, y - 12, 112, 8, "#e0d4b8", 2) + line(x + 40, y - 4, x + 120, y - 40, "#e8e0cc", 4)
    return b


def notebook(x, y, s=1.0, torn=False):
    b = path("M-44 0 L0 -10 L44 0 L44 -24 L0 -34 L-44 -24 Z", "#efe6d2") + line(0, -34, 0, -10, "#a89878", 3)
    b += "".join(line(-36, -20 + i * 5, -6, -26 + i * 5, "#6a5a48", 1.5) + line(6, -26 + i * 5, 36, -20 + i * 5, "#6a5a48", 1.5) for i in range(3))
    if torn:
        b += path("M30 -30 L56 -52 L60 -36 L44 -26 Z", "#e6dcc0")
    return g(b, x, y, s)


def icons(x, y, s=1.0):
    return g(rect(-46, -76, 92, 118, "#3a2216", 4) + rect(-36, -66, 72, 98, "#a8802a") + circ(0, -46, 15, "#e4b89a") + rect(-18, -30, 36, 54, "#6e2a2c") + rect(-30, 56, 60, 6, "#6a4a2a")
             + glow(0, 70, 60, "#ffc873", .7) + path("M0 70 C6 62 4 58 0 56 C-4 58 -6 62 0 70 Z", "#ffd04a"), x, y, s)


def stove(x, y, s=1.0, fire=False):
    b = rect(-90, -330, 180, 330, "#d8cfba") + rect(-98, -340, 196, 18, "#c4b8a0", 3) + "".join(line(-90, -330 + i * 66, 90, -330 + i * 66, "#bfb39a", 3) for i in range(1, 5))
    b += rect(-34, -90, 68, 56, "#2a1a14", 5)
    if fire:
        b += glow(0, -60, 160, "#ff9a3a", .6) + path("M-18 -36 C-24 -60 -4 -66 0 -86 C14 -66 22 -52 14 -36 Z", "#ffb040")
    return g(b, x, y, s)


def bed(x, y, s=1.0, quilt="#6a2c34", sheet="#e6dfcf", flip=1):
    return g(rect(-180, -120, 360, 34, "#4a2e1c", 6) + rect(-190, -190, 16, 190, "#4a2e1c") + rect(174, -150, 16, 150, "#4a2e1c") + rect(-170, -150, 340, 70, sheet, 14)
             + path("M-60 -140 C-20 -170 140 -170 170 -140 L170 -86 L-60 -86 Z", quilt) + ell(-120, -154, 52, 20, "#f4efe2"), x, y, s, flip)


def snowfall(seed, n=140, o=.85, x0=0, x1=W, y0=0, y1=H):
    r = R(seed)
    return "".join(circ(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(2, 5.5), "#fff", op(f"{r.uniform(.4, o):.2f}")) for _ in range(n))


def bird(x, y, s=1.0, flip=1, breast="#c4503c", back="#3a3a44"):
    return g(ell(0, 0, 22, 14, back) + ell(6, 6, 14, 9, breast) + circ(20, -9, 10, back) + path("M28 -10 L38 -7 L28 -4 Z", "#d9a23a") + path("M-18 -2 L-42 6 L-38 -6 Z", back) + circ(23, -11, 2, "#fff"), x, y, s, flip)


def dog(x, y, s=1.0, flip=1, col="#9a7a52"):
    b = ell(0, -48, 62, 30, col) + ell(-52, -52, 18, 11, col, 'transform="rotate(-20 -52 -52)"') + circ(56, -76, 26, col) + path("M70 -92 L96 -72 L74 -64 Z", "#6a4a2c") + path("M44 -98 L40 -72 L58 -96 Z", "#6a4a2c")
    b += circ(66, -80, 3.5, INK) + circ(86, -72, 4, INK) + "".join(rect(a, -34, 14, 36, col, 5) for a in (-42, -18, 22, 44))
    return g(b, x, y, s, flip)


def pistol(x, y, s=1.0, flip=1):
    return g(path("M0 0 L60 -8 L64 0 L18 14 L16 30 L2 28 Z", "#3a2e28") + rect(46, -10, 70, 8, "#9a9aa6", 2), x, y, s, flip)


def mirror(x, y, w, h):
    return rect(x - 18, y - 18, w + 36, h + 36, GOLD, 10) + rect(x - 6, y - 6, w + 12, h + 12, "#8a6a2a", 6) + vgrad(x, y, w, h, "#8da0a8", "#4d5e64")


def sofa(x, y, w=380, col="#5a2e34", flip=1):
    return g(rect(-w / 2, -150, w, 120, col, 22) + rect(-w / 2 - 22, -118, 52, 118, col, 18) + rect(w / 2 - 30, -118, 52, 118, col, 18) + rect(-w / 2 + 20, -60, w - 40, 56, "#6e3a40", 14), x, y, 1, flip)


def lion(x, y, s=1.0):
    b = rect(-48, -40, 96, 40, "#bdb09a", 3) + path("M-34 -40 C-40 -88 -20 -118 0 -118 C26 -118 40 -90 34 -40 Z", "#d4c8b0") + circ(2, -120, 28, "#d4c8b0") + circ(2, -120, 40, "none", 'stroke="#bdb09a" stroke-width="12"')
    b += path("M14 -120 L46 -112 L36 -100 Z", "#d4c8b0") + circ(10, -128, 3, INK) + path("M-18 -40 L-18 -70 M18 -40 L18 -70", "none", "#bdb09a", 14)
    return g(b, x, y, s)


def drawing_room(seed=1, warm=False, lamp_on=False):
    b = wall("#8a8460" if not warm else "#8c6a4c", "#7c7656" if not warm else "#7e5e42", "#3a251c", 640)
    b += window(1090, 100, 300, 360, ("#aebcc8", "#dce0dc"), rain=False, seed=seed, curtain="#6a3040", garden=False) + frame(160, 150, 210, 160, "#5a4a60") + frame(430, 170, 150, 120, "#4a5a50")
    b += rug(760, 830, 700, "#5a2a3c")
    if lamp_on:
        b += glow(800, 420, 560, "#ffc873", .35)
    return b


def study_base(sky=("#9aa2aa", "#c8ccd0"), snow=False, rain_=False, warm=False, curtain="#4a3a50", seed=2, fire=True):
    b = wall("#6a5c48" if not warm else "#7a6040", "#5e5040" if not warm else "#6c5236", "#33211a", 650)
    b += window(520, 90, 460, 400, sky, rain=rain_, seed=seed, curtain=curtain, garden=False)
    b += rect(520, 380, 460, 110, "#d8d8d4" if sky[0] != "#6a88b0" else "#7a8a6a") if snow else ""
    if snow:
        b += snowfall(seed, 90, .9, 530, 970, 100, 480)
    b += stove(190, 700, 1.15, fire) + icons(1290, 330, 1.2) + bookshelf(1430, 700)
    return b


def bookshelf(x, y):
    b = rect(-90, -420, 180, 420, "#3a2216", 4)
    r = R(int(x))
    for k in range(5):
        b += rect(-80, -410 + k * 82, 160, 6, "#2a180e")
        cx = -78
        while cx < 70:
            w = r.uniform(12, 24)
            b += rect(cx, -405 + k * 82 + r.uniform(0, 10), w - 3, 70, r.choice(["#7a2c34", "#3a4a6a", "#5a5a3a", "#8a6a3a", "#4a3a5a"]))
            cx += w
    return g(b, x, y, 1)




# ---------------------------------------------------------------- places
def bldgs(seed, y, col, lit="#ffc873", night=True, n=9, x0=-40, hmin=300, hmax=520, wd=210):
    r = R(seed)
    b, x = "", x0
    for _ in range(n):
        h = r.uniform(hmin, hmax)
        c = r.choice([col, "#00000018"]) if False else col
        b += rect(x, y - h, wd, h + 400, c)
        for wx in range(int(x) + 22, int(x + wd - 30), 52):
            for wy in range(int(y - h) + 34, int(y) - 40, 70):
                b += rect(wx, wy, 26, 38, lit if (night and r.random() < .38) else "#2a2f40" if night else "#8a96a6")
        b += rect(x, y - h - 8, wd, 10, "#00000030")
        x += wd + r.uniform(0, 10)
    return b


def lampost(x, y, s=1.0, on=True):
    b = rect(-5, -300, 10, 300, "#1c1c24") + rect(-18, -330, 36, 34, "#e8d8a0" if on else "#8a8470", 4) + rect(-24, -338, 48, 10, "#1c1c24") + rect(-12, -12, 24, 12, "#1c1c24")
    return (glow(x, y - 310 * s, 300 * s, "#ffd890", .55) if on else "") + g(b, x, y, s)


def street(seed=1, sky=NIGHT, snow=0, rain_=0, lamps=(300, 900, 1450), col="#232a40", ground="#3c4050", gy=720, lit=True, bg=True):
    b = vgrad(0, 0, W, H, sky[0], sky[1])
    if bg:
        b += bldgs(seed, gy - 60, col, night=lit)
    b += rect(0, gy, W, H - gy, ground) + rect(0, gy, W, 14, "#00000040") + rect(0, gy + 150, W, 6, "#00000030")
    for x in lamps:
        b += lampost(x, gy + 40, 1.1, lit)
    if snow:
        b += snowfall(seed, snow, .9)
    if rain_:
        b += rain(seed, rain_)
    return b


def arcade(seed=1):
    b = vgrad(0, 0, W, H, "#b8bcc4", "#d8d4cc") + rect(0, 560, W, 340, "#9a9288")
    for x in range(40, W, 330):
        b += rect(x, 120, 270, 440, "#d4c8b0") + path(f"M{x} 220 Q{x+135} 80 {x+270} 220 L{x+270} 560 L{x} 560 Z", "#b8a888") + path(f"M{x+30} 250 Q{x+135} 130 {x+240} 250 L{x+240} 560 L{x+30} 560 Z", "#4a4034")
        b += rect(x + 60, 330, 150, 120, "#d8b868") + rect(x + 70, 340, 130, 100, "#6a5a40") + rect(x + 96, 470, 80, 90, "#2a2018")
    b += rect(0, 700, W, 200, "#7a7268") + "".join(line(x, 700, x - 60, 900, "#00000030", 3) for x in range(0, W, 140))
    return b


def office(seed=1, dusk=False, candle_=False):
    sky = ("#6a7a98", "#a0a8b8") if not dusk else ("#2a2a40", "#4a4a60")
    b = wall("#8a9a82" if not dusk else "#5a6658", "#7a8a72" if not dusk else "#4e5a4c", "#3a2c24", 600)
    for x in (120, 660, 1200):
        b += window(x, 90, 260, 340, sky, rain=False, seed=seed + x, curtain=None, garden=False)
    b += lamp(1400, 600, .9, "#c8a05a", halo=dusk) if dusk else ""
    for i, (x, y) in enumerate(((200, 660), (640, 660), (1080, 660), (1460, 700))):
        b += rect(x - 150, y, 300, 14, "#4a2e1c") + rect(x - 130, y + 14, 14, 120, "#3a2216") + rect(x + 116, y + 14, 14, 120, "#3a2216")
        b += rect(x - 90, y - 8, 80, 8, "#efe6d2", 2)
    return b


def ballroom(seed=1, warm=True):
    b = wall("#d6c9a4", "#c8b88a", "#6a4a30", 640) + rect(0, 560, W, 340, "#8a6a40")
    b += "".join(line(0, 640 + k * 36, W, 640 + k * 36, "#6a4a2c", 3) for k in range(8))
    for x in (260, 800, 1340):
        b += glow(x, 130, 420, "#fff0c0", .5) + line(x, 0, x, 90, "#6a5a30", 4) + ell(x, 110, 70, 22, GOLD) + "".join(rect(x - 60 + i * 20, 70, 6, 36, "#fff6d0") for i in range(7))
    for x in (130, 560, 1040, 1470):
        b += rect(x, 150, 120, 330, "#7a6a50", 4) + rect(x + 10, 160, 100, 310, "#2a3248")
    return b


def stairs_bg(seed=1, up=True):
    b = wall("#9a8e74", "#8a7e64", "#3a2c24", 760) + rect(0, 760, W, 140, "#4a3a2c")
    for k in range(9):
        b += path(f"M{300+k*90} {700-k*70} L{1300+k*20} {700-k*70} L{1300+k*20} {770-k*70} L{300+k*90} {770-k*70} Z", "#5a4a3a" if k % 2 else "#6a5a48")
    b += path("M300 700 L1000 120 L1060 140 L360 740 Z", "#3a2216") + "".join(line(330 + k * 90, 690 - k * 70, 330 + k * 90, 560 - k * 70, "#3a2216", 6) for k in range(8))
    return b


def yard(night=True, windows_lit=True, wood=True, seed=3, snow=0):
    b = vgrad(0, 0, W, H, "#0c1020", "#242a3c") + rect(0, 640, W, 260, "#2a2d36")
    b += rect(260, 40, 1080, 600, "#3a3640")
    for r_ in range(3):
        for c in range(6):
            lit = windows_lit and (r_ + c) % 2 == 0
            b += rect(330 + c * 170, 80 + r_ * 190, 90, 130, "#ffd890" if lit else "#1c2030") + (glow(375 + c * 170, 145 + r_ * 190, 150, "#ffc873", .4) if lit else "")
    b += rect(260, 620, 1080, 24, "#2a2630")
    if wood:
        for k in range(5):
            for j in range(9):
                b += ell(1120 + j * 40 - (k % 2) * 20, 760 - k * 30 + 40, 22, 14, "#6a4428") + ell(1120 + j * 40 - (k % 2) * 20, 760 - k * 30 + 40, 9, 6, "#a8784a")
    return b + (snowfall(seed, snow, .8) if snow else "")


def crowd(seed, xs, y, s=.9, n0=0):
    out = ""
    for i, x in enumerate(xs):
        out += (LADY(x, y, s, 1 if i % 2 else -1, n=n0 + i) if (i + n0) % 3 == 0 else CLK(x, y, s, 1 if i % 2 else -1, n=n0 + i))
    return out


def lodging(night=False, fire=False, snowy=False):
    b = study_base(("#9aa2aa", "#c8ccd0"), snow=snowy, seed=7, fire=fire, warm=night)
    if night:
        b += rect(0, 0, W, H, "#0a0814", 0, 'opacity=".38"')
    return b


def table_(x, y, w=520):
    return rect(x - w / 2, y, w, 18, "#5a3a24", 4) + rect(x - w / 2 + 24, y + 18, 20, 150, "#3a2216") + rect(x + w / 2 - 44, y + 18, 20, 150, "#3a2216")


def hatless(f): return f


# ---------------------------------------------------------------- the pictures
def p01():
    b = lodging(False, True)
    b += bed(1040, 800, 1.0, "#4a4a58", "#e6dfcf") + table_(480, 640, 360) + samovar(400, 640, .8) + rect(0, 0, 0, 0, "none")
    b += G(700, 810, 1.25, -1, coat="#e6dfcf", trousers="#e6dfcf", arm=[(20, 60), (40, 40)]) + candle(560, 640, .7)
    return b


def p02():
    b = lodging(False, True) + PET(1020, 840, 1.25, -1, coat="#3f6a4a", arm=[(30, 50), (40, 60)]) + g(rect(-6, -20, 12, 34, "#2a2018") + rect(-4, -18, 8, 50, "#3a5a3a"), 1100, 560, 1)
    b += G(560, 830, 1.3, 1, arm=[(14, 60), (40, 90)])
    b += rect(980, 600, 50, 10, "#c8a05a")
    return b


def p03():
    b = street(3, ("#8e949c", "#c6c8c8"), snow=0, rain_=60, lamps=(200, 1450), col="#6a6e78", ground="#5a5a62", lit=False)
    b += g(rect(-210, -150, 420, 150, "#3a5a8a", 22) + rect(-190, -280, 380, 140, "#2e4a74", 18) + rect(-170, -260, 130, 100, "#a8b8c8") + rect(10, -260, 130, 100, "#a8b8c8") + circ(-120, 0, 70, "#1c1c24") + circ(130, 0, 70, "#1c1c24"), 800, 800, 1.2)
    b += g(G(0, 0, 1, -1), 770, 640, .72)
    b += horse(1280, 820, .9, -1)
    return b


def p03b():
    b = street(4, ("#8e949c", "#c6c8c8"), rain_=40, lamps=(260, 1350), col="#6a6e78", ground="#5a5a62", lit=False)
    b += horse(560, 800, .8, 1, "#3a2a22") + horse(740, 810, .8, 1, "#2a2020") + g(rect(-120, -120, 240, 120, "#2a2a30", 12) + circ(-60, 0, 44, "#1c1c24") + circ(70, 0, 44, "#1c1c24"), 960, 790, 1.1)
    b += AND(1000, 700, .8, -1)
    b += g(rect(-250, -150, 420, 150, "#3a5a8a", 22) + rect(-60, -240, 120, 90, "#a8b8c8"), 1330, 840, .9) + g(G(0, 0, 1, -1, sit=True), 1290, 740, .55)
    return b


def p05():
    b = wall("#8a7c64", "#7a6c54", "#3a2c24", 760) + rect(0, 0, 0, 0, "none")
    b += rect(560, 160, 480, 600, "#4a3024", 6) + rect(590, 190, 420, 560, "#5a3a2a") + rect(660, 260, 280, 100, "#d8b868", 6) + rect(690, 275, 220, 70, "#c8a050") + "".join(circ(710 + k * 28, 310, 7, "#7a4a2a") for k in range(7))
    b += rect(1020, 430, 22, 36, GOLD, 6) + G(380, 830, 1.3, 1, arm=[(30, 40), (60, 20)]) + hat_on(380, 830, 1.3, 1)
    return b


def doctor_room(variant=0):
    b = wall("#5a4a3a", "#4e3e30", "#2e2018", 640) + rect(60, 100, 300, 560, "#3a2216", 4) + bookshelf(220, 700) + window(1060, 110, 300, 340, ("#9aa2aa", "#c8ccd0"), rain=False, curtain="#3a3048", garden=False)
    b += desk(800, 560, 520, "#3a2216") + rug(800, 850, 560, "#3a2a40") + candle(980, 560, .8)
    if variant == 0:
        b += KRE(900, 800, 1.3, -1, sit=True, seat="#3a2216", arm=[(14, 60), (40, 80)]) + G(500, 840, 1.3, 1, arm=[(18, 60), (60, 70)]) + hat_on(500, 840, 1.3, 1) * 0
    elif variant == 1:
        b += KRE(920, 840, 1.3, -1, arm=[(30, 60), (60, 70)]) + G(560, 840, 1.3, 1, tilt=4, arm=[(30, 40), (60, 20)], arm2=[(30, 60), (60, 70)])
    else:
        b += KRE(860, 840, 1.3, -1, arm=[(20, 60), (10, 90)]) + G(660, 840, 1.3, 1, tilt=-12, arm=[(30, 40), (50, 10)], arm2=[(30, 50), (40, 10)])
        b += path("M690 470 q-6 16 0 28 M706 480 q-4 14 0 24", "none", "#9ac4e8", 5)
    return b


def p08():
    b = arcade(8) + PET(1180, 840, 1.2, -1, coat="#3f6a4a") + G(640, 840, 1.3, 1, arm=[(30, 60), (70, 40)]) + hat_on(640, 840, 1.3, 1)
    b += rect(820, 520, 290, 160, "#6a4a2a", 6) + rect(840, 540, 250, 40, "#d8d8dc") + "".join(circ(870 + k * 50, 560, 12, "#c8c8d0") for k in range(5))
    return b


def p09():
    b = wall("#8a5a4a", "#7a4a3c", "#3a2418", 620) + window(100, 110, 300, 340, ("#a0a8b0", "#cfd2d4"), rain=False, curtain="#4a2a3a", garden=False)
    b += table(560, 620, 360) + table(1120, 650, 340) + cup(560, 612, 1.1) + plate(1120, 640) + G(520, 840, 1.3, 1, sit=True, seat="#4a2e1c", arm=[(20, 60), (60, 70)])
    b += rect(1160, 280, 380, 220, "#3a2216", 6) + rect(1180, 300, 340, 180, "#d8b090") + "".join(circ(1220 + k * 60, 380, 22, "#c8884a") for k in range(5))
    return b


def p10():
    b = p09()
    b += CLK(1000, 830, 1.2, -1, n=1, arm=[(20, 60), (50, 70)]) + CLK(1260, 830, 1.2, -1, n=2, arm=[(20, 60), (50, 70)])
    return b


def p11():
    b = wall("#8a8070", "#7a7060", "#3a2c24", 640) + rect(420, 120, 520, 520, "#4a3024", 6) + rect(440, 140, 480, 480, "#2a1a14") + glow(680, 420, 400, "#ffc873", .45) + rect(430, 560, 500, 10, GOLD)
    b += rect(420, 100, 520, 24, "#3a2216") + G(300, 840, 1.4, 1, arm=[(30, 50), (90, 30)]) + SERV(1180, 850)
    return b


def SERV(x, y, s=1.2, flip=-1):
    return man(x, y, s, flip, coat="#6a3a3a", hair=BROWN, style="short", wide=1.0, arm=[(30, 70), (20, 110)])


def p12():
    b = stairs_bg() + AND(1100, 760, 1.0, -1, arm=[(40, 50), (70, 40)]) + VLA(1230, 760, 1.0, -1) + G(620, 520, 1.1, 1, arm=[(30, 60), (60, 40)]) + GER(1380, 800, 1.1, -1)
    return b


def p13():
    b = wall("#6a5a4a", "#5a4a3a", "#2e2018", 640) + rect(120, 520, 1360, 380, "#3a2c20") + table(800, 600, 700, cloth="#e6dfcf") + candle(800, 596, .9) + lamp(1330, 640, .8)
    b += G(500, 840, 1.3, 1, sit=True, seat="#4a2e1c", arm=[(20, 60), (50, 80)]) + SERV(1240, 850)
    return b


def p14():
    b = wall("#c8b88a", "#b8a878", "#6a4a30", 620) + glow(800, 150, 700, "#fff0c0", .5) + rect(100, 540, 1400, 14, "#e8e0d0") + rect(150, 554, 1300, 320, "#efe8d8") + "".join(circ(200 + k * 70, 540, 20, "#7a3a44") for k in range(18))
    b += "".join(rect(220 + k * 160, 470, 14, 70, "#c8d8e0", 3) for k in range(8)) + rect(700, 450, 200, 100, "#a8782a", 8)
    b += AND(560, 840, 1.1, 1, arm=[(20, 70), (50, 20)]) + OLS(800, 850, 1.1, 1) + KLA(1040, 850, 1.1, -1, dress="#e8c0cc") + VLA(1250, 850, 1.1, -1) + ANT(380, 850, 1.1, 1) + LADY(1450, 850, 1.0, -1, n=2)
    return b


def p15():
    b = ballroom(15)
    for i, (x, y) in enumerate(((300, 800), (620, 760), (1000, 800), (1320, 770))):
        b += LADY(x, y, 1.0, 1, n=i) + CLK(x + 100, y, 1.0, -1, n=i)
    return b


def p16():
    b = wall("#4a4238", "#3e362e", "#2a1e18", 640) + rect(60, 100, 280, 560, "#2a1c14", 4) + rect(1250, 300, 300, 360, "#4a3a2a", 6) + rect(1300, 340, 120, 180, "#5a4a3a")
    b += rect(520, 150, 420, 8, "#2a1c14") + G(1100, 800, 1.4, -1, coat=COAT, arm=[(20, 70), (10, 30)]) + glow(700, 400, 500, "#ffd890", .25) + rect(700, 180, 180, 460, "#2a2f40")
    b += rect(740, 200, 100, 400, "#5a4a30") + rect(1230, 120, 0, 0, "none") + lamp(1500, 640, .7, "#c8603c", False) * 0
    return b


def ball_front():
    return ballroom(17) + crowd(17, [200, 430, 640, 1160, 1380, 1500], 800, .95, 1)


def p17():
    b = ball_front() + G(880, 830, 1.35, 1, tilt=3, arm=[(30, 70), (60, 60)]) + KLA(1020, 820, 1.1, -1) + AND(1180, 820, 1.1, -1)
    return b


def p17c():
    b = ball_front() + G(760, 840, 1.35, 1, tilt=-8, arm=[(60, 40), (80, 10)], arm2=[(60, 50), (80, 20)]) + KLA(960, 820, 1.1, -1, arm=[(30, 60), (60, 40)]) + LADY(1250, 820, 1.0, -1, n=3)
    return b


def p18():
    b = street(18, NIGHT, snow=160, rain_=90, lamps=(240, 760, 1300)) + rect(0, 560, W, 22, "#10121e") + "".join(rect(x, 560, 14, 140, "#10121e") for x in range(0, W, 200))
    b += rect(0, 590, W, 130, "#10202e") + "".join(line(0, 610 + k * 24, W, 610 + k * 24, "#2a3a50", 3, op(.5)) for k in range(5))
    b += hatted(G(0, 0, 1, 1, tilt=6, arm=[(14, 70), (10, 30)]), 0, 0) * 0 + g(hatted(G(0, 0, 1, 1, tilt=6, arm=[(18, 50), (30, 10)]), 0, 0), 600, 850, 1.1)
    return b


def p19():
    b = street(19, NIGHT, snow=170, rain_=80, lamps=(300, 1000, 1500))
    b += g(hatted(G(0, 0, 1, 1), 0, 0), 520, 840, 1.15) + g(hatted(G(0, 0, 1, -1), 0, 0), 1280, 840, .8)
    return b


def p20():
    b = street(20, NIGHT, snow=130, rain_=60, lamps=(300, 760, 1300))
    b += g(hatted(G(0, 0, 1, 1, tilt=8), 0, 0), 560, 860, 1.25) + g(hatted(G(0, 0, 1, -1), 0, 0), 1030, 820, .95) + glow(1030, 420, 380, "#ffd890", .45)
    return b


def p21():
    b = stairs_bg(21) + rect(0, 0, W, H, "#06060c", 0, 'opacity=".5"') + g(hatted(G(0, 0, 1, 1), 0, 0), 1050, 380, .7) + g(hatted(G(0, 0, 1, 1), 0, 0), 560, 760, 1.0) + glow(1200, 300, 300, "#ffc873", .35)
    return b


def mirror_pair(bg, y=850, s=1.4, apart=330, hatless_=True):
    return bg + G(800 - apart / 2, y, s, 1, tilt=3, arm=[(30, 60), (60, 40)]) + G(800 + apart / 2, y, s, -1, tilt=-3, arm=[(30, 60), (60, 40)])


def p22():
    b = wall("#6a5c48", "#5e5040", "#33211a", 650) + stove(150, 700, 1.1) + bed(1230, 800, 1.2, "#4a4a58") + rect(0, 0, W, H, "#0a0814", 0, 'opacity=".25"')
    b += glow(1000, 500, 420, "#ffd890", .25) + g(hatted(G(0, 0, 1, -1, tilt=3, sit=True, arm=[(20, 60), (60, 70)]), 0, 0, 1, 1, -300), 1000, 790, 1.35)
    b += g(hatted(G(0, 0, 1, 1, tilt=-6, arm=[(30, 40), (70, 10)]), 0, 0), 520, 850, 1.45)
    return b


def p23():
    b = office(23) + CLK(260, 700, 1.15, -1, n=0, sit=True, seat="#3a2216") + CLK(900, 700, 1.15, 1, n=1, sit=True, seat="#3a2216") + CLK(1330, 720, 1.15, -1, n=2, sit=True, seat="#3a2216")
    b += G(640, 720, 1.2, 1, sit=True, seat="#3a2216", arm=[(30, 50), (50, 70)])
    return b


def p24():
    b = office(24) + rect(500, 600, 600, 20, "#4a2e1c", 4) + rect(520, 620, 20, 190, "#3a2216") + rect(1060, 620, 20, 190, "#3a2216")
    b += G(380, 780, 1.45, 1, sit=True, seat="#3a2216", arm=[(30, 40), (60, 30)]) + G(1220, 780, 1.45, -1, sit=True, seat="#3a2216", tilt=-3, arm=[(30, 60), (60, 70)])
    b += rect(700, 580, 180, 8, "#efe6d2", 2) + ANT(1500, 830, .9, -1)
    return b


def p25():
    b = office(25) + ANT(1000, 800, 1.45, -1, arm=[(30, 60), (70, 40)]) + G(560, 790, 1.45, 1, sit=True, seat="#3a2216", tilt=5, arm=[(20, 60), (40, 40)])
    b += path("M520 520 q-8 18 0 34 M540 530 q-6 14 0 28", "none", "#9ac4e8", 5)
    return b


def p28():
    b = street(28, ("#a8aeb8", "#d4d4d4"), snow=40, lamps=(150, 900, 1500), col="#8a8a98", ground="#7a7a86", lit=False)
    b += hatted(G(900, 830, 1.5, -1, arm=[(30, 40), (60, 20)]), 900, 830, 1.5, -1) + LADY(380, 800, 1.1, 1, n=1) + CLK(1300, 800, 1.1, -1, n=2) + hat_on(1300, 800, 1.1, -1)
    return b


def p29():
    b = street(29, ("#2a2a44", "#5a5a70"), lamps=(300, 900, 1500))
    b += g(hatted(G(0, 0, 1, 1, tilt=3), 0, 0), 620, 850, 1.4) + g(hatted(G(0, 0, 1, 1), 0, 0), 900, 840, 1.38) + glow(760, 400, 500, "#ffd890", .25)
    return b


def lodging_two(sit_pos, table_items="", night=False, drink=False):
    b = lodging(night, True) + table_(800, 650, 640) + rect(560, 640, 480, 10, "#efe6d2", 2)
    b += table_items
    b += G(480, 860, 1.4, 1, sit=True, seat="#4a2e1c", arm=[(20, 60), (60, 70)]) + G(1120, 860, 1.4, -1, sit=True, seat="#4a2e1c", tilt=-3, arm=[(20, 60), (60, 70)])
    return b


def p30():
    b = lodging(True, True) + G(520, 840, 1.4, 1, arm=[(30, 60), (60, 50)]) + G(1000, 840, 1.3, -1, sit=True, seat="#4a2e1c", tilt=-4, arm=[(20, 70), (50, 90)]) + PET(1400, 840, 1.2, -1, arm=[(20, 70), (10, 60)])
    b += g(ell(0, 0, 34, 10, HAT), 1250, 850, 1)
    return b


def p31():
    return lodging_two(0, cup(700, 646, 1) + cup(900, 646, 1) + plate(800, 640), True)


def p33():
    return lodging_two(0, candle(800, 646, .9) + rect(690, 620, 40, 28, "#b8d0e0") + rect(870, 624, 40, 24, "#b8d0e0") + ell(800, 630, 52, 18, "#7a6038") + rect(700, 634, 20, 6, "#efe6d2"), True, True)


def p36():
    b = lodging(True, True) + g(bed(0, 0, 1.0, "#6a2c34"), 1020, 830, 1.0) + candle(480, 700, 1.0)
    b += G(480, 850, 1.45, 1, tilt=3, coat="#e6dfcf", trousers="#e6dfcf", arm=[(30, 50), (50, 30)]) + glow(500, 480, 380, "#ffc873", .35)
    return b


def p37():
    b = office(37, True) + rect(1000, 80, 14, 540, "#3a2216") + G(440, 840, 1.45, 1, arm=[(30, 60), (40, 70)]) + G(1160, 840, 1.45, -1, tilt=-3, arm=[(30, 60), (60, 40)]) + hat_on(440, 840, 1.45, 1) * 0
    b += rect(220, 560, 100, 200, "#3a2a24") + line(1400, 300, 1400, 700, "#3a2216", 6)
    return b


def p39():
    b = office(39) + rect(1100, 120, 230, 480, "#3a2216", 4) + rect(1120, 140, 190, 460, "#5a4a3a") + AND(1215, 700, 1.3, -1)
    b += G(440, 840, 1.4, 1, arm=[(30, 40), (70, 30)]) + G(760, 840, 1.4, -1, arm=[(20, 60), (50, 40)])
    return b


def p40():
    b = wall("#8a8470", "#7a7460", "#3a2c24", 660) + "".join(rect(100 + k * 480, 120, 220, 480, "#3a2216", 4) + rect(116 + k * 480, 136, 188, 450, "#5a4a3a") for k in range(3)) + rect(0, 660, W, 240, "#4a3a2c")
    b += AND(1000, 820, 1.3, 1, arm=[(30, 60), (60, 70)]) + G(1260, 830, 1.25, 1, tilt=2) + G(420, 840, 1.4, 1, arm=[(30, 80), (30, 110)])
    return b


def p41():
    b = office(41) + crowd(41, [260, 440, 1260, 1450], 810, 1.0, 2) + G(640, 850, 1.5, 1, tilt=6, arm=[(30, 30), (50, 10)]) + G(990, 850, 1.5, -1, tilt=-2, arm=[(30, 40), (60, 30)])
    return b


def p42():
    b = office(42) + G(800, 800, 1.6, 1, sit=True, seat="#3a2216", tilt=5, arm=[(40, 60), (80, 70)]) + rect(500, 660, 560, 18, "#4a2e1c") + CLK(300, 700, 1.0, -1, n=1, sit=True, seat="#3a2216") + CLK(1330, 700, 1.0, -1, n=3, sit=True, seat="#3a2216")
    b += rect(1250, 150, 150, 150, "#e8e0cc", 80) + circ(1325, 225, 70, "#efe6d2") + line(1325, 225, 1325, 175, INK, 4) + line(1325, 225, 1360, 240, INK, 4)
    return b


def p43():
    b = stairs_bg(43) + crowd(43, [340, 520, 700, 900], 800, 1.0, 1) + g(CLK(0, 0, 1, -1, n=0), 1160, 800, 1.1) + G(1330, 800, 1.1, -1, arm=[(20, 70), (10, 50)])
    return b


def p44():
    b = street(44, ("#3a3a52", "#7a7080"), lamps=(1250,), col="#3a3a50")
    b += G(1130, 850, 1.5, -1, tilt=6, arm=[(30, 50), (50, 30)]) + g(rect(-60, -50, 120, 50, "#2a2a30", 8) + circ(-30, 0, 24, "#1c1c24") + circ(30, 0, 24, "#1c1c24") + horse(200, 0, .38, 1, "#2a2020"), 380, 720, .8)
    return b


def p46():
    b = lodging(True, True) + table_(1000, 680, 460) + plate(1000, 672) + PET(1250, 850, 1.2, -1, arm=[(20, 70), (20, 60)]) + G(540, 850, 1.4, 1, coat=COAT, arm=[(20, 60), (30, 50)]) + rect(240, 0, 0, 0, "none")
    b += "".join(circ(360 + k * 26, 470 - k * 14, 16 + k * 3, "#b8b8c0", op(.35)) for k in range(5))
    return b


def p47():
    b = wall("#8a7c60", "#7a6c50", "#3a2c24", 760) + rect(560, 140, 480, 640, "#5a3a2a", 6) + rect(590, 170, 420, 600, "#6a4a38") + rect(620, 200, 150, 220, "#7a5a44") + rect(830, 200, 150, 220, "#7a5a44") + circ(1060, 470, 14, GOLD) + rect(1100, 280, 6, 150, "#3a2216") + circ(1103, 440, 12, GOLD)
    b += glow(800, 120, 400, "#ffd890", .4) + G(330, 840, 1.45, 1, tilt=4, arm=[(30, 40), (60, 20)]) + hat_on(330, 840, 1.45, 1)
    return b


def p50():
    b = lodging(True, True) + table_(800, 640, 560) + candle(1000, 636, .9) + rect(640, 626, 120, 6, "#efe6d2", 2) + rect(660, 600, 8, 28, "#2a1a14") + G(780, 850, 1.45, 1, sit=True, seat="#4a2e1c", tilt=5, arm=[(40, 80), (70, 110)])
    return b


def p51():
    b = yard(True, False, False, 51, 60) + rect(0, 0, 0, 0, "none") + G(620, 840, 1.45, 1, arm=[(30, 60), (50, 70)]) + hat_on(620, 840, 1.45, 1) + "".join(rect(300 + c * 170, 80, 90, 130, "#c84a3a", 0, op(.8)) for c in (1, 3)) + glow(800, 240, 500, "#ff9a5a", .25)
    return b


def p52():
    b = street(52, ("#3a3a52", "#7a7a92"), snow=260, lamps=(1250,), col="#3a3a50") + rect(0, 0, 0, 0, "none")
    b += rect(980, 120, 560, 640, "#30303c") + "".join(rect(1010 + c * 90, 160 + r_ * 100, 50, 60, "#1c1c28") for c in range(6) for r_ in range(5))
    b += g(hatted(G(0, 0, 1, 1, tilt=8, arm=[(14, 70), (20, 80)]), 0, 0), 520, 860, 1.5)
    return b


def p53():
    b = lodging(True, True) + rect(0, 0, W, H, "#0a0814", 0, 'opacity=".25"') + rect(280, 640, 560, 40, "#5a3a2a", 6) * 0
    b += sofa(800, 800, 520, "#4a2e34") + g(G(0, 0, 1, -1, coat="#e6dfcf", trousers="#e6dfcf", tilt=-80), 800, 690, .9) * 0 + candle(1250, 640, 1.0) + table_(1250, 650, 260)
    b += g(rect(-210, -50, 420, 50, "#e6dfcf", 18) + circ(-190, -50, 36, "#e4b89a") + rect(-150, -62, 360, 40, COAT, 14), 780, 760, 1.0)
    return b


def p54():
    b = lodging(True, True) + candle(520, 700, 1.0) + G(560, 860, 1.4, 1, coat="#e6dfcf", arm=[(30, 40), (70, 30)]) + PET(1100, 860, 1.25, -1, tilt=10, arm=[(20, 50), (30, 70)]) + rect(1260, 560, 12, 230, "#4a3a2a")
    return b


def p56():
    b = lodging(False, False) + rect(0, 0, W, H, "#0a0814", 0, 'opacity=".2"') + bed(800, 800, 1.4, "#4a4a58", "#e6dfcf") + g(circ(0, 0, 36, "#e4b89a") + path("M-28 -10 C-30 -50 30 -50 28 -10 Z", "#6a4a2c"), 700, 635, 1.1) + circ(1240, 220, 80, "#efe6d2") + line(1240, 220, 1240, 160, INK, 4) + line(1240, 220, 1290, 236, INK, 4)
    return b


def p57():
    b = ballroom(57) + rect(0, 0, W, H, "#4a3a6a", 0, 'opacity=".28"') + crowd(57, [200, 380, 560, 1020, 1200, 1400], 790, 1.0, 3) + G(260, 860, 1.45, 1, tilt=8, arm=[(30, 40), (50, 20)]) + G(860, 850, 1.45, -1, arm=[(30, 60), (60, 40)]) + KLA(1080, 830, 1.2, 1)
    return b


def p58():
    b = street(58, ("#1c1c34", "#3a3a58"), snow=120, lamps=(400, 1200)) + rect(0, 0, W, H, "#4a3a6a", 0, 'opacity=".2"')
    for k in range(9):
        b += g(hatted(G(0, 0, 1, 1), 0, 0), 150 + k * 175, 760 + k * 9, .85 - k * .01)
    return b


def p59():
    b = wall("#8a8470", "#7a7460", "#3a2c24", 660) + stove(450, 720, 1.5, False) + window(1100, 100, 260, 340, ("#8a96a8", "#aab0ba"), rain=False, curtain=None, garden=False)
    b += G(300, 860, 1.4, 1, tilt=4, arm=[(30, 50), (60, 40)]) + CLK(660, 860, .9, -1, n=3, tall=0.8) if False else G(300, 860, 1.4, 1, tilt=4, arm=[(30, 50), (60, 40)]) + man(680, 860, .98, -1, coat="#4a3a3a", hair="#2a2018", style="short", wide=.8, tall=.86, arm=[(20, 60), (40, 70)])
    b += CLK(1300, 840, 1.1, -1, n=1)
    return b


def p61():
    b = office(61, True) + crowd(61, [1200, 1330, 1460], 820, 1.0, 1) + G(560, 850, 1.5, 1, arm=[(40, 60), (90, 50)]) + G(900, 850, 1.5, -1, arm=[(30, 90), (10, 120)])
    b += crowd(62, [220, 340], 800, .95, 4)
    return b


def p62():
    b = wall("#8a8470", "#7a7460", "#3a2c24", 660) + rect(1050, 110, 300, 560, "#3a2216", 4) + rect(1070, 130, 260, 530, "#5a4a3a") + rect(0, 660, W, 240, "#4a3a2c")
    b += G(480, 850, 1.5, 1, tilt=4, arm=[(30, 40), (70, 20)]) + AND(800, 850, 1.5, -1, tilt=-4, arm=[(20, 40), (10, 20)]) + hat_on(480, 850, 1.5, 1) * 0
    return b


def p67():
    b = street(67, ("#2a2a44", "#5a5a70"), snow=250, lamps=(250, 1300))
    b += g(rect(-70, -60, 140, 60, "#2a2a30", 8) + circ(-35, 0, 26, "#1c1c24") + circ(35, 0, 26, "#1c1c24") + horse(240, 0, .5, 1, "#2a2020"), 1050, 760, 1.0) + g(hatted(G(0, 0, 1, -1, tilt=-4), 0, 0), 900, 830, 1.3) + g(hatted(G(0, 0, 1, 1, tilt=8, arm=[(30, 30), (50, 0)]), 0, 0), 560, 850, 1.4)
    return b


def p68():
    b = wall("#7a5a3a", "#6a4a2e", "#3a2418", 640) + stove(220, 720, 1.1, True) + table(820, 640, 440) + cup(720, 632, 1.1) + cup(920, 632, 1.1)
    b += G(480, 850, 1.45, 1, sit=True, seat="#4a2e1c", arm=[(30, 60), (60, 70)]) + G(1160, 850, 1.45, -1, sit=True, seat="#4a2e1c", tilt=-3, arm=[(20, 70), (50, 90)])
    return b


def p74():
    b = lodging(False, False) + PET(1100, 860, 1.25, -1, arm=[(20, 70), (10, 60)]) + rect(1260, 760, 160, 90, "#e6dfcf", 24) + rect(1280, 740, 120, 40, "#d8d0bc", 18)
    b += G(560, 860, 1.45, 1, coat="#6a5a52", tilt=3, arm=[(40, 50), (70, 30)])
    return b


def p75():
    b = street(75, ("#2a2a3a", "#5a5a66"), snow=100, rain_=130, lamps=(300, 1050), ground="#4a4a52", gy=700)
    b += g(hatted(G(0, 0, 1, 1, tilt=10, arm=[(40, 40), (60, 10)]), 0, 0), 700, 860, 1.6)
    b += g(rect(-200, -130, 400, 130, "#16161e", 18) + circ(-100, 0, 46, "#0c0c10") + circ(110, 0, 46, "#0c0c10"), 1350, 780, .9)
    return b


def p76():
    b = street(76, ("#2a2a3a", "#5a5a66"), snow=60, rain_=110, lamps=(1380,), ground="#4a4a52") + horse(1050, 800, .75, -1, "#4a3a30") + g(rect(-200, -130, 400, 130, "#2a2a32", 18) + circ(-100, 0, 46, "#0c0c10") + circ(110, 0, 46, "#0c0c10"), 1330, 790, .9)
    b += COACH(600, 860, 1.3, 1) + G(380, 860, 1.4, 1, tilt=4, arm=[(30, 60), (50, 70)])
    return b


def excellency_hall(kind=0):
    b = stairs_bg(77) if kind == 2 else wall("#d8ccb0", "#c8bc9c", "#5a4030", 700) + rect(0, 700, W, 200, "#5a4030")
    return b


def p77():
    b = wall("#d8ccb0", "#c8bc9c", "#5a4030", 700) + glow(800, 140, 700, "#fff0c0", .55) + rect(0, 700, W, 200, "#6a4a38") + rect(620, 120, 360, 580, "#3a2216", 4) + rect(640, 140, 320, 560, "#6a4a3a") + circ(920, 420, 14, GOLD)
    b += man(380, 860, 1.4, 1, coat="#7a2a30", hair=BROWN, style="short", wide=1.1, arm=[(30, 60), (60, 70)]) + man(1240, 860, 1.5, -1, coat="#7a2a30", hair=BROWN, style="short", wide=1.0, tall=1.08, arm=[(30, 60), (60, 70)]) + G(800, 860, 1.4, 1, coat="#5a5a58", tilt=4, arm=[(30, 60), (80, 40)])
    return b


def p78():
    b = wall("#5a4a3a", "#4e3e30", "#2e2018", 640) + rect(100, 100, 300, 540, "#2a1a14", 4) + bookshelf(260, 700) + desk(900, 560, 500, "#3a2216") + glow(900, 300, 700, "#ffc873", .35) + lamp(1130, 560, .8, "#6a8a5a")
    b += EXC(760, 840, 1.5, 1, arm=[(30, 60), (60, 30)]) + circ(742, 560, 14, GOLD) * 0 + AND(1280, 840, 1.3, -1) + KRE(1450, 850, 1.2, -1, coat="#3a3430") + G(440, 850, 1.45, 1, tilt=4, arm=[(30, 40), (50, 30)])
    return b


def p79():
    b = stairs_bg(79) + glow(800, 200, 700, "#fff0c0", .35) + G(560, 800, 1.2, 1, tilt=-8) + g(hatted(G(0, 0, 1, -1, arm=[(40, 40), (60, 30)]), 0, 0), 1050, 330, .8) + man(1250, 820, 1.2, -1, coat="#7a2a30", hair=BROWN, style="short", wide=1.0) + man(1420, 830, 1.2, -1, coat="#7a2a30", hair=BROWN, style="short", wide=1.0)
    return b


def p82():
    b = yard(True, True, True, 82, 40) + g(rect(-60, -50, 120, 50, "#4a3a2a", 6) + circ(0, -50, 0, "none"), 650, 830, 1) + G(640, 850, 1.45, 1, sit=True, seat="#4a3a2a", tilt=6, arm=[(30, 70), (40, 100)]) + hat_on(640, 770, 1.45, 1, -300) * 0
    return b


def p86():
    b = street(86, NIGHT, rain_=80, lamps=(300, 1100)) + COACH(520, 860, 1.4, -1, arm=[(30, 60), (60, 70)]) + G(900, 860, 1.45, 1, tilt=8, arm=[(40, 30), (60, 10)])
    return b


def p87():
    b = yard(True, True, True, 87, 0)
    for k in range(6):
        b += circ(380 + k * 170, 160 + (k % 3) * 190, 30, "#e4b89a") + path(f"M{350+k*170} {200+(k%3)*190} q30 40 60 0 L{410+k*170} {260+(k%3)*190} L{350+k*170} {260+(k%3)*190} Z", "#2a3248")
    b += G(1000, 860, 1.45, 1, tilt=8, arm=[(30, 40), (40, 70)]) + G(1280, 760, 1.2, -1, arm=[(40, 30), (60, 10)])
    return b


def p88():
    b = ballroom(88) + crowd(88, [140, 300, 1300, 1480], 790, 1.0, 1) + OLS(1100, 840, 1.35, -1) + chair(1100, 850, 1.3) * 0 + G(640, 850, 1.45, 1, tilt=3, arm=[(30, 70), (60, 80)]) + G(860, 850, 1.45, -1, tilt=-2, arm=[(30, 60), (60, 70)]) + KLA(420, 830, 1.1, 1)
    return b


def p90():
    b = ballroom(90) + crowd(90, [120, 260, 400, 1200, 1340, 1480], 790, 1.0, 2) + g(rect(-300, 0, 600, 8, "none"), 0, 0) + OLS(800, 800, 1.2, 1) + mirror_pair("", 860, 1.4, 360) + glow(800, 360, 700, "#fff0c0", .3)
    return b


def p91():
    b = stairs_bg(91) + glow(800, 200, 600, "#ffd890", .4) + KRE(560, 800, 1.3, 1, coat="#14141c", arm=[(40, 50), (70, 40)]) + G(760, 820, 1.2, 1, tilt=6, arm=[(30, 60), (40, 80)]) + G(1130, 480, .9, -1, arm=[(40, 30), (60, 0)]) + crowd(91, [1340, 1470], 800, 1.0, 2)
    return b


def p92():
    b = street(92, NIGHT, rain_=40, lamps=(200,)) + glow(500, 440, 700, "#ffd890", .3) + rect(0, 0, 0, 0, "none")
    b += g(rect(-250, -170, 500, 170, "#14141c", 24) + rect(-190, -260, 380, 100, "#14141c", 18) + rect(-150, -240, 120, 80, "#e8c870") + rect(20, -240, 120, 80, "#e8c870") + circ(-130, 0, 64, "#08080c") + circ(140, 0, 64, "#08080c"), 1000, 800, 1.0)
    b += horse(1480, 800, .7, -1, "#2a2020") + G(280, 850, 1.3, 1, tilt=10, arm=[(40, 40), (60, 10)])
    return b


def p92b():
    b = rect(0, 0, W, H, "#0a0a12") + rect(100, 80, 1400, 700, "#1c1620", 30) + rect(180, 150, 300, 340, "#1a2418") + "".join(path(f"M{200+k*40} 490 L{220+k*40} {260+(k%3)*40} L{240+k*40} 490 Z", "#0a1208") for k in range(7))
    b += G(500, 840, 1.45, 1, sit=True, seat="#2a2028", tilt=6, arm=[(30, 40), (60, 30)]) + KRE(1100, 840, 1.5, -1, sit=True, seat="#2a2028", coat="#14141c")
    b += glow(1060, 500, 90, "#ff6a3a", .9) + glow(1130, 500, 90, "#ff6a3a", .9) + circ(1066, 500, 9, "#ffb040") + circ(1128, 500, 9, "#ffb040")
    return b


def p86b(): return p86()


# ---------------------------------------------------------------- scene name -> picture
PIC = {"01_bedroom_morning": p01, "02_petrushka_livery": p02, "03_coach_nevsky": p03, "03b_drozhky_andrey": p03b, "05_rutenspitz_door": p05,
       "06_doctor_study": lambda: doctor_room(0), "06b_doctor_speech": lambda: doctor_room(1), "06c_doctor_tears": lambda: doctor_room(2),
       "08_gostiny_dvor": p08, "09_restaurant": p09, "10_clerks_restaurant": p10, "11_olsufy_entrance": p11, "12_stairs_andrey": p12, "13_tavern_room": p13,
       "14_birthday_dinner": p14, "15_ballroom_dancing": p15, "16_back_stairs_wait": p16, "17_ball_entrance": p17, "17c_ball_polka": p17c,
       "18_fontanka_night": p18, "19_stranger_passes": p19, "20_second_stranger_lamp": p20, "21_dark_staircase": p21, "22_double_on_bed": p22,
       "23_department_morning": p23, "24_double_at_desk": p24, "25_setochkin_talk": p25, "28_nevsky_walk_evening": p28, "29_double_beside_him_street": p29,
       "30_room_guest_arrives": p30, "31_dinner_story": p31, "33_punch_poem": p33, "36_guest_asleep_candle": p36, "37_office_vestibule": p37, "39_paper_snatched": p39,
       "40_corridor_cabinet_door": p40, "41_cheek_pinch": p41, "42_hero_resolves": p42, "43_cloakroom_stairs": p43, "44_lamppost_street": p44, "46_room_pacing_evening": p46,
       "47_andrey_door_evening": p47, "50_writing_letter": p50, "51_berendeyev_yard_dusk": p51, "52_walking_snow_to_department": p52, "53_room_night_candle": p53,
       "54_petrushka_drunk_night": p54, "56_bedroom_noon_dream": p56, "57_dream_salon": p57, "58_dream_street_doubles": p58, "59_department_entry_stove": p59,
       "61_section_room_dusk": p61, "62_anteroom_andrey": p62, "67_street_cab_chase": p67, "68_coffee_house_back_room": p68, "74_petrushka_farewell": p74,
       "75_liteyny_thaw": p75, "76_hired_carriage": p76, "77_excellency_antechamber": p77, "78_excellency_study": p78, "79_excellency_staircase": p79,
       "82_olsufy_yard_woodpile": p82, "86_coachman_paid_runs": p86, "87_yard_windows_signal": p87, "88_ballroom_olsufy_armchair": p88, "90_ballroom_reconciliation_kiss": p90,
       "91_olsufy_steps_carriage": p91, "92_carriage_departure": p92, "92b_carriage_night_forest": p92b}
ALIAS = {"51_berendeev_yard_dusk": "51_berendeyev_yard_dusk", "45_cab_through_city": "03_coach_nevsky", "49_restaurant_buffet_counter": "09_restaurant", "06d_doctor_gossip": "06_doctor_study", "17b_ball_corner": "17_ball_entrance",
         "71_tavern_letter_candle": "13_tavern_room", "72_tavern_confusion_stares": "13_tavern_room", "27_hero_relieved_desk": "23_department_morning", "26_setochkin_chatter": "25_setochkin_talk",
         "38_setochkin_desk": "25_setochkin_talk", "48_walking_dusk": "28_nevsky_walk_evening", "31b_host_touched": "31_dinner_story", "32_tea_talk": "31_dinner_story",
         "34_embrace_confessions": "33_punch_poem", "35_petrushka_partition": "36_guest_asleep_candle", "62b_corridor_following_setochkin": "40_corridor_cabinet_door",
         "63_department_corridor_stairs": "40_corridor_cabinet_door", "63b_golyadkin_dazed_pisarenko": "40_corridor_cabinet_door", "60_department_stairs_carriage": "43_cloakroom_stairs",
         "64_department_hall_departure": "43_cloakroom_stairs", "50b_letter_to_petrushka": "46_room_pacing_evening", "55b_hero_writes_reply": "50_writing_letter",
         "70_olsufy_yard_run": "51_berendeyev_yard_dusk", "55_vakhrameev_letter": "53_room_night_candle", "54b_petrushka_two_of_a_kind": "54_petrushka_drunk_night",
         "59b_behind_stove_alone": "59_department_entry_stove", "59c_stove_pisarenko": "59_department_entry_stove", "61b_handshake_refused": "61_section_room_dusk",
         "69_drozhky_wrestling": "67_street_cab_chase", "68b_coffee_false_friendship": "68_coffee_house_back_room", "68c_coffee_chocolate_talk": "68_coffee_house_back_room",
         "68d_coffee_counter_german": "68_coffee_house_back_room", "73_flat_entry_petrushka_packing": "74_petrushka_farewell", "74b_petrushka_bundle": "74_petrushka_farewell",
         "83_yard_windows_lit": "82_olsufy_yard_woodpile", "84_log_despair": "82_olsufy_yard_woodpile", "85_coachman_woodpile": "82_olsufy_yard_woodpile",
         "89_ballroom_guests_whisper": "88_ballroom_olsufy_armchair"}
NAMES = sorted(PIC)


def cover(lang="en"):
    S = 3000
    b = vgrad(0, 0, S, S, "#0c1020", "#2a3050", "#1c2034") + circ(2450, 1500, 220, "#efe6d2") + glow(2450, 1500, 800, "#f0e4c8", .25) + snowfall(5, 160, .9, 0, S, 0, S).replace('r="', 'r="')
    b += bldgs(9, 2300, "#1a2038", n=9, x0=-60, hmin=500, hmax=900, wd=360).replace('r="', 'r="') if False else ""
    b += rect(0, 2300, S, 700, "#20263a") + rect(0, 2300, S, 20, "#00000050")
    b += g(lampost(0, 0, 1.0), 400, 2500, 3.2) + g(lampost(0, 0, 1.0), 2650, 2500, 3.2)
    b += g(hatted(G(0, 0, 1, 1, tilt=3, arm=[(30, 60), (50, 40)]), 0, 0), 1110, 2880, 3.6) + g(hatted(G(0, 0, 1, -1, tilt=-3, arm=[(30, 60), (50, 40)]), 0, 0), 1890, 2880, 3.6)
    b += glow(1500, 2000, 900, "#ffd890", .25)
    if lang == "ru":
        a, t, sub = "ФЁДОР ДОСТОЕВСКИЙ", [("Двойник", 400)], ["ПЕТЕРБУРГСКАЯ ПОЭМА · 1846"]
    else:
        a, t, sub = "FYODOR DOSTOEVSKY", [("The Double", 400)], ["A PETERSBURG POEM · 1846"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="250" font-size="96" letter-spacing="30" fill="{GOLD}">{a}</text>'
    y = 600
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 20
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y + 130 + k * 120}" font-size="70" letter-spacing="12" fill="{CREAM}" opacity=".88">{w}</text>'
    return svg(b + txt + "</g>", S, S, False)


if __name__ == "__main__":
    import artlib
    os.makedirs("art", exist_ok=True)
    for n, fn in PIC.items():
        artlib._ids[0] = 0
        open(f"art/{n}.svg", "w").write(svg(fn()))
    artlib._ids[0] = 0
    open("art/cover.svg", "w").write(cover("en"))
    artlib._ids[0] = 0
    open("art/cover_ru.svg", "w").write(cover("ru"))
    print(len(PIC), "pictures + cover")

#!/usr/bin/env python3
"""Shared drawing helpers and the CAST of the illustrations of Notes from Underground (1600x900 flat-colour pictures; helpers after those of The Double).
Always the same people: UM = the underground man (thin, pale, dark hair, worn dark-brown frock coat; UMO = the same man at about 40 in Part One: greying, dressing-gown),
ZV Zverkov (tall, fair, handsome, officer-blue coat), SIM Simonov (average, brown hair, brown coat), TRU Trudolyubov (stout, dark, green-grey coat), FER Ferfichkin (small, red hair,
sharp), APO Apollon (tall, grey, solemn, dark swallow-tail), LIZ Liza (about 20, brown hair, grey-blue plain dress), OFF the tall officer of the Nevsky (green uniform, moustache),
GENT a gentleman of the 'gentlemen' (black frock coat, top hat in hand or on head, any n)."""
import math, os
from artlib import *

NIGHT = ("#10162a", "#2a3050")
COAT, HAT = "#3e4a44", "#26302c"


# ---------------------------------------------------------------- the people
def CLK(x, y, s=1.0, flip=1, n=0, **k):
    k.setdefault("coat", ["#3a4254", "#4a3a3a", "#38483c", "#52483a", "#2e3a4a"][n % 5])
    return man(x, y, s, flip, hair=[BROWN, "#8a6a3a", "#2a2018", "#b89a5a"][n % 4], style="short", wide=.9 + .05 * (n % 3), **k)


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


# ---------------------------------------------------------------- the cast of Notes from Underground
def UM(x, y, s=1.0, flip=1, **k):
    """the underground man at 24 (Part Two) or in general: thin, pale, dark hair, shabby dark-brown frock coat"""
    k.setdefault("coat", "#4a3c36")
    k.setdefault("trousers", "#2a2428")
    return man(x, y, s, flip, hair="#241a18", style="short", wide=.82, shirt="#d9d2c0", **k)


def UMO(x, y, s=1.0, flip=1, **k):
    """the same man at about forty (Part One): greying hair, thin, in a faded dressing-gown or old coat"""
    k.setdefault("coat", "#5a4a50")
    k.setdefault("trousers", "#2a2428")
    return man(x, y, s, flip, hair="#8a847c", style="short", wide=.84, shirt="#cfc8b6", **k)


def ZV(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2c4068")
    return man(x, y, s, flip, hair="#d8b868", style="short", moust="#c8a458", tall=1.06, wide=1.0, shirt="#f4efe2", **k)


def SIM(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#5a4636")
    return man(x, y, s, flip, hair="#5a3a24", style="short", wide=.95, **k)


def TRU(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3c4a3e")
    return man(x, y, s, flip, hair="#2a1e1a", style="short", wide=1.22, tall=.97, **k)


def FER(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#6a5642")
    return man(x, y, s, flip, hair="#b0522e", style="short", wide=.85, tall=.88, **k)


def APO(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#26302c")
    return man(x, y, s, flip, hair="#9a9890", style="short", wide=1.0, tall=1.05, **k)


def LIZ(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#8a98ac")
    return woman(x, y, s, flip, hair="#6a4630", style="long", **k)


def OFF(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2c4a3a")
    return man(x, y, s, flip, hair="#3a2a20", style="short", moust="#3a2a20", tall=1.1, wide=1.1, shirt="#f4efe2", **k)


def GENT(x, y, s=1.0, flip=1, n=0, **k):
    k.setdefault("coat", "#16161e")
    return man(x, y, s, flip, hair=["#3a2a20", "#8a8478", "#1c1816", "#6a4a2c"][n % 4], style="short", wide=1.0 + .06 * (n % 3), tall=.98 + .03 * (n % 3), **k)


def top_hat(x, y, s=1.0, flip=1, dy=-352):
    """a top hat for a standing man whose feet are at (x, y)"""
    return g(rect(-20, dy - 52, 52, 54, "#12121a", 4) + ell(6, dy, 44, 9, "#12121a"), x, y, s, flip)

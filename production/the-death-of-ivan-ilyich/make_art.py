#!/usr/bin/env python3
"""The illustrations of The Death of Ivan Ilyich: art/*.svg (1600x900) and the two covers (3000x3000). Flat colour figures after the helpers of artlib.py;
the same people look the same everywhere: Ivan Ilyich (brown hair, later a short beard; in the illness a pale face and a grey dressing-gown), Praskovya Fyodorovna (stout,
brown hair in a bun, plum or black dress), Pyotr Ivanovich (grey-brown whiskers, black frock-coat), Schwartz (thin, light whiskers, top hat), Gerasim (young, fair, white shirt,
apron), the doctors (spectacles, dark frock-coat), Lisa (slim, rose dress), the schoolboy Vasya (blue-grey school uniform).
The illness and the death are shown with restraint: no face of the dead man, no screaming, no blood. Run in this folder: it writes art/*.svg (render.py makes the PNGs)."""
import math, os
import artlib
from artlib import *


# ---------------------------------------------------------------- the people
def pale(fn, *a, **k):
    """A figure with the sick, waxy skin of the illness."""
    old = (artlib.SKIN, artlib.SKIN2)
    artlib.SKIN, artlib.SKIN2 = "#d8c6b4", "#bfa994"
    try:
        return fn(*a, **k)
    finally:
        artlib.SKIN, artlib.SKIN2 = old


def ivan(x, y, s=1.0, flip=1, age="mid", **k):
    if age == "young":
        k.setdefault("coat", "#2e3a52"); return man(x, y, s, flip, hair="#6a4a2a", style="short", wide=.92, chain=True, **k)
    if age == "ill":
        k.setdefault("coat", "#7a6a58"); return pale(man, x, y, s, flip, hair="#6e6252", style="short", beard=("#6a5a48", 26), wide=.74, **k)
    k.setdefault("coat", "#34343f")
    return man(x, y, s, flip, hair="#5a3a24", style="short", beard=("#4a3020", 30), wide=1.0, **k)


def praskovya(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#5a3a52")
    return woman(x, y, s, flip, hair="#6a4a2a", style="bun", wide=1.3, **k)


def pyotr(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#1e1c26")
    return man(x, y, s, flip, hair="#8a7a66", style="short", beard=("#8a7a66", 20), wide=.95, **k)


def schwartz(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#22202a")
    return man(x, y, s, flip, hair="#cdb88a", style="short", beard=("#cdb88a", 16), wide=.72, tall=1.08, **k)


def gerasim(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#e6e0d0")
    return man(x, y, s, flip, hair="#b8905a", style="short", beard=("#b8905a", 10), wide=1.05, apron=True, trousers="#3a3228", shirt="#f4efe2", **k)


def doctor(x, y, s=1.0, flip=1, famous=False, **k):
    k.setdefault("coat", "#26242c")
    return man(x, y, s, flip, hair="#a8a8a4", style="bald" if famous else "short", beard=("#b8b8b2", 34), wide=1.1, **k) + specs(x, y, s, flip, hy=-300, hx=17)


def lisa(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#c86a82")
    return woman(x, y, s * .96, flip, hair="#4a3020", style="bun", **k)


def vasya(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3c4660")
    return man(x, y, s * .66, flip, hair="#6a4a2a", style="short", wide=.8, **k)


def suitor(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#14121a")
    return man(x, y, s, flip, hair="#2a1c14", style="short", moust="#2a1c14", wide=.8, tall=1.05, shirt="#f8f4ea", **k)


def footman(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2a2a32")
    return man(x, y, s, flip, hair="#4a3a2a", style="short", moust="#4a3a2a", wide=.9, shirt="#f4efe2", **k)


def priest(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#d8c8a0")
    return man(x, y, s, flip, hair="#4a3a30", style="long", beard=("#4a3a30", 70), wide=1.15, **k)


def maid_black(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#1e1a22")
    return woman(x, y, s, flip, hair="#7a7a78", style="bun", **k)


def child_boy(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * .5, flip, coat="#c8d8e8", hair="#c8a468", style="short", wide=.9, shirt="#f4efe2", **k)


def specs(x, y, s=1.0, flip=1, hy=-294, hx=17):
    return g(circ(hx, hy, 11, "none", f'stroke="#c8c8d0" stroke-width="3"') + circ(hx + 24, hy - 2, 11, "none", f'stroke="#c8c8d0" stroke-width="3"') + line(hx + 11, hy - 1, hx + 13, hy - 1, "#c8c8d0", 3), x, y, s, flip)


# ---------------------------------------------------------------- things and rooms (after the garnet bracelet)
def sofa(x, y, w=380, col="#5a2e34", flip=1):
    return g(rect(-w / 2, -150, w, 120, col, 22) + rect(-w / 2 - 22, -118, 52, 118, col, 18) + rect(w / 2 - 30, -118, 52, 118, col, 18) + rect(-w / 2 + 20, -60, w - 40, 56, "#6e3a40", 14), x, y, 1, flip)


def bed(x, y, s=1.0, quilt="#6a2c34", sheet="#e6dfcf", flip=1):
    return g(rect(-180, -120, 360, 34, "#4a2e1c", 6) + rect(-190, -190, 16, 190, "#4a2e1c") + rect(174, -150, 16, 150, "#4a2e1c") + rect(-170, -150, 340, 70, sheet, 14)
             + path("M-60 -140 C-20 -170 140 -170 170 -140 L170 -86 L-60 -86 Z", quilt) + ell(-120, -154, 52, 20, "#f4efe2"), x, y, s, flip)


def room(col="#8a8460", stripe="#7c7656", lit=False, night=False, win=True, seed=1, rugcol="#5a2a3c", curtain="#6a3040", pics=True):
    b = wall(col, stripe, "#3a251c", 640)
    if win:
        b += window(1090, 100, 300, 360, ("#0e1230", "#2a2c58") if night else ("#aebcc8", "#dce0dc"), rain=False, seed=seed, curtain=curtain, garden=not night)
    if pics:
        b += frame(160, 150, 210, 160, "#5a4a60") + frame(430, 170, 150, 120, "#4a5a50")
    b += rug(760, 830, 700, rugcol)
    if lit:
        b += glow(800, 420, 620, "#ffc873", .35)
    return b


def bookcase(x, y, w=300, h=420, seed=5):
    r = R(seed)
    b = rect(x, y, w, h, "#3a2416", 4)
    for k in range(4):
        yy = y + 14 + k * (h - 20) / 4
        b += rect(x + 8, yy + (h - 20) / 4 - 10, w - 16, 8, "#4a2e1c")
        xx = x + 14
        while xx < x + w - 30:
            bw, bh = r.uniform(14, 26), r.uniform(48, (h - 20) / 4 - 22)
            b += rect(xx, yy + (h - 20) / 4 - 10 - bh, bw, bh, r.choice(["#6a2a2a", "#2a4a5a", "#7a6a3a", "#3a3a5a", "#4a5a3a"]), 2)
            xx += bw + 3
    return b


def desk(x, y, w=620, cloth="#2f5a3c"):
    """x centre, y = top surface."""
    return rect(x - w / 2, y, w, 26, "#3a2216", 4) + rect(x - w / 2 + 10, y + 26, w - 20, 150, "#4a2e1c") + rect(x - w / 2 + 24, y + 38, 200, 120, "#3a2216", 4) + rect(x - w / 2 + 6, y - 6, w - 12, 12, cloth, 3)


def papers_stack(x, y, n=4, w=110):
    return "".join(rect(x - w / 2 + (i % 2) * 6, y - 12 - i * 12, w, 12, "#efe6d0" if i % 2 else "#e2d8bc", 2) for i in range(n))


def window_snow(x, y, w, h, night=False):
    return window(x, y, w, h, ("#1a2038", "#3a4468") if night else ("#c8d0d8", "#eef0f0"), rain=False, seed=9, curtain="#5a3040", garden=False)


def chandelier(x, y, s=1.0):
    return glow(x, y + 40, 360 * s, "#ffd890", .5) + g(line(0, -200, 0, 0, "#8a6a30", 4) + path("M-90 0 Q0 30 90 0 L70 -14 Q0 8 -70 -14 Z", "#c89a46") + "".join(candle(dx, 0, .35) for dx in (-80, -40, 0, 40, 80)), x, y, s)


def icon_corner(x, y, s=1.0, lamp_on=True):
    b = rect(-60, -150, 120, 170, "#3a2a1c", 6) + rect(-50, -140, 100, 150, "#c8a050", 4) + ell(0, -90, 24, 30, "#8a5a3a") + path("M-34 -40 Q0 -60 34 -40 L40 10 L-40 10 Z", "#5a2a3a") + circ(0, -90, 34, "none", f'stroke="{GOLD}" stroke-width="4"')
    b += line(0, -170, 0, -150, "#8a6a30", 3) + ell(0, -178, 12, 8, "#d83a30") + (glow(0, -176, 70, "#ff5a40", .6) if lamp_on else "")
    return g(b, x, y, s)


def clock_wall(x, y, s=1.0):
    return g(rect(-60, -150, 120, 300, "#4a2a18", 14) + circ(0, -60, 46, "#efe6d0") + line(0, -60, 0, -92, INK, 5) + line(0, -60, 22, -48, INK, 5) + rect(-34, 20, 68, 100, "#3a2010", 6) + circ(0, 70, 22, "#c89a46"), x, y, s)


def stove(x, y, s=1.0):
    return g(rect(-70, -280, 140, 280, "#e8e2d2", 6) + "".join(rect(-70, -280 + i * 70, 140, 4, "#c8c0a8") for i in range(1, 4)) + rect(-30, -190, 60, 70, "#2a2018", 6), x, y, s)


def lacquer_table(x, y, w=420):
    return rect(x - w / 2, y, w, 22, "#1c1214", 6) + rect(x - w / 2 + 40, y + 22, 16, 130, "#1c1214") + rect(x + w / 2 - 56, y + 22, 16, 130, "#1c1214") + rect(x - w / 2 + 8, y + 4, w - 16, 3, "#6a5a68", 1)


def basin_stand(x, y, s=1.0):
    return g(rect(-8, -120, 16, 120, "#8a8a90") + ell(0, -124, 70, 14, "#e8e8ea") + path("M-70 -124 Q0 -70 70 -124 Z", "#f4f4f6") + rect(-60, -4, 120, 8, "#5a5a60"), x, y, s)


def bottle(x, y, s=1.0, col="#3a6a4a"):
    return g(rect(-14, -70, 28, 70, col, 8) + rect(-6, -92, 12, 26, col, 3) + rect(-8, -98, 16, 8, "#c8a050") + rect(-10, -50, 20, 22, "#efe6d0", 2) + rect(-8, -66, 4, 40, "#ffffff", 1, op(.35)), x, y, s)


def spoon_glass(x, y, s=1.0):
    return g(path("M-18 -40 L18 -40 L12 0 L-12 0 Z", "#cfe0e8", e=op(.7)) + line(14, -40, 36, -64, "#c0c0c8", 4), x, y, s)


def sleigh(x, y, s=1.0, flip=1):
    b = path("M-120 0 L120 0 C150 0 150 -20 130 -34 L-100 -34 C-130 -30 -130 -12 -120 0 Z", "#3a2a22") + path("M-110 -34 L-80 -92 L60 -92 L100 -34 Z", "#5a3a2a") + line(-140, 12, 150, 12, "#2a2a30", 8) + path("M150 12 q20 0 20 -22", "none", "#2a2a30", 8)
    return g(b, x, y, s, flip)


def snow_ground(y, seed=3):
    r = R(seed)
    return vgrad(0, y, W, H - y, "#e8ecf0", "#c4ccd6") + "".join(ell(r.uniform(0, W), r.uniform(y + 10, H), r.uniform(30, 90), r.uniform(5, 12), "#f8fafc", op(.7)) for _ in range(24))


def town_row(y, seed=4, snow=True, col=("#9a8878", "#8a7a6a", "#a89a8a")):
    r = R(seed)
    b = ""
    x = -40
    while x < W:
        w, h = r.uniform(180, 300), r.uniform(220, 400)
        c = r.choice(col)
        b += rect(x, y - h, w, h, c) + rect(x - 6, y - h - 14, w + 12, 18, "#e8e8e4" if snow else "#6a5a4a")
        for i in range(int(w // 56)):
            for j in range(int(h // 90)):
                b += rect(x + 18 + i * 54, y - h + 30 + j * 80, 28, 46, "#44485a") + rect(x + 18 + i * 54, y - h + 30 + j * 80 - 6, 28, 6, "#e0e0dc")
        x += w + r.uniform(0, 14)
    return b


def staircase_hall(night=True):
    return wall("#4a3a3a", "#3e3030", "#2a1e1a", 640)


def veil_vignette(o=.45):
    return ""


# ---------------------------------------------------------------- the pictures
def law_courts():
    b = room("#66705e", "#586250", lit=True, seed=11, rugcol="#3a4a3a", curtain="#3a5a3a", pics=False) + bookcase(110, 130, 330, 460, 3)
    b += desk(800, 600, 640) + papers_stack(640, 600, 5) + papers_stack(980, 600, 3, 90) + lamp(860, 600, .8, "#2a6a3a", halo=False)
    b += frame(560, 140, 200, 150, "#4a5a50")
    b += pyotr(1150, 900, 1.75, -1, arm=[(-40, 60), (-80, 30)], arm2=[(-10, 70), (-30, 100)])
    b += g(rect(-60, -80, 120, 160, "#f2ecda", 3) + rect(-60, -80, 120, 160, "none", 0, 'stroke="#14121a" stroke-width="10"') + "".join(line(-40, -50 + i * 18, 40, -50 + i * 18, "#5a5046", 2) for i in range(6)), 1030, 560, 1.0)
    b += nikolai_like(560, 900, 1.65, 1) + shebek(330, 900, 1.65, 1)
    return b


def nikolai_like(x, y, s, flip):   # Fyodor Vasilyevich: tall, gesturing
    return man(x, y, s, flip, coat="#2a2a34", hair="#3a2a20", style="short", moust="#3a2a20", wide=.9, tall=1.05, arm=[(50, 20), (90, -40)], arm2=[(0, 70), (6, 110)])


def shebek(x, y, s, flip):
    return man(x, y, s, flip, coat="#3a3a40", hair="#9a9a96", style="bald", beard=("#9a9a96", 22), wide=1.15, arm=[(10, 70), (30, 100)])


def hall_coffin_lid():
    b = wall("#4a3a3a", "#3e3030", "#2a1e1a", 640) + rect(1010, 170, 190, 240, "#6a4a2a", 4) + rect(1020, 180, 170, 220, "#8a7a5a", 3)
    b += "".join(line(250 + i * 70, 640, 250 + i * 70, 280, "#3a2a22", 8) for i in range(0)) + rect(120, 250, 300, 14, "#3a2a22", 5) + "".join(circ(160 + i * 55, 285, 14, "#2a2020") for i in range(5))
    b += g(rect(-60, -330, 120, 330, "#6a4a7a", 6, 'transform="rotate(4)"') + rect(-48, -318, 96, 306, "none", 0, f'stroke="{GOLD}" stroke-width="6"') + rect(-6, -300, 12, 260, GOLD) + rect(-30, -200, 60, 12, GOLD) + "".join(path(f"M{dx} -330 l0 40 l-6 14 l12 0 z", GOLD) for dx in (-48, 48)), 330, 880, 1.8)
    b += woman(700, 900, 1.6, 1, dress="#1c1820", hair="#4a3a2a", arm=[(10, 40), (-30, 20)]) + woman(900, 900, 1.5, -1, dress="#26202a", hair="#8a8a86", style="bun", arm=[(-10, 50), (10, 20)])
    b += rect(1130, 600, 470, 300, "#2e2224") + "".join(rect(1130 + i * 18, 600 + i * 50, 470 - i * 18, 50, "#5a3a2a" if i % 2 else "#4a2e22") for i in range(6))
    b += schwartz(1450, 600, 1.35, 1, arm=[(30, 40), (50, 20)]) + g(rect(-26, -50, 52, 50, "#14121a", 4) + ell(0, -50, 38, 10, "#14121a"), 1505, 330, .9)
    b += pyotr(560, 900, 1.8, 1, arm=[(10, 60), (20, 100)])
    return b


def coffin(x, y, s=1.0, flip=1):
    """A coffin on trestles, seen from the side: a draped body of the box, the pall and the pillow's end only; nothing of the dead man is shown."""
    b = path("M-230 80 L-190 -70 M230 80 L190 -70", "none", "#2a1c14", 16) + rect(-250, -90, 500, 120, "#5a3a24", 8) + rect(-250, -90, 500, 10, GOLD) + rect(-250, 20, 500, 8, GOLD)
    b += path("M-215 -90 C-200 -150 -60 -160 40 -150 C140 -146 200 -130 215 -90 Z", "#efe6d2") + path("M-60 -92 C-40 -128 40 -130 70 -92 Z", "#dcd2bc") + ell(-170, -124, 52, 20, "#f8f2e4")
    b += rect(-8, -150, 16, 60, GOLD) + rect(-34, -128, 68, 14, GOLD)
    return g(b, x, y, s, flip)


def room_of_the_dead():
    b = wall("#4a3e3a", "#3e3430", "#2a1e1a", 640) + icon_corner(260, 440, 1.7) + rect(160, 460, 200, 180, "#d8c8a0") + rect(150, 450, 220, 22, "#efe6d0")
    b += glow(760, 520, 600, "#ffc873", .3) + coffin(800, 700, 1.55)
    b += "".join(candle(x, 640, 1.8) for x in (500, 1140)) + "".join(g(line(0, 0, 0, -200, "#8a6a30", 8) + candle(0, -200, 1.2), x, 700, 1.0) for x in (470, 1170))
    b += g(rect(-50, -230, 100, 230, "#2a2018", 4) + rect(-60, -240, 120, 30, "#3a2a1c", 3) + rect(-34, -222, 68, 40, "#efe6d0", 2), 1300, 880, 1.2)
    b += man(1380, 900, 1.55, -1, coat="#2e2a30", hair="#4a3a2a", style="short", wide=.9, arm=[(-20, 30), (-30, -10)]) + gerasim(560, 900, 1.6, 1, arm=[(30, 50), (60, 20)])
    b += woman(1000, 900, 1.45, -1, dress="#2a2024", hair="#9a9a96", style="bun", tilt=3) + pyotr(260, 900, 1.7, 1, tilt=-4, arm=[(20, 40), (40, -10)])
    return b


def coffin_candles():
    b = wall("#3e3430", "#342a26", "#241a16", 600) + glow(800, 560, 760, "#ffc873", .38) + icon_corner(1400, 470, 1.6)
    b += coffin(760, 800, 2.3) + "".join(g(line(0, 0, 0, -260, "#8a6a30", 8) + candle(0, -260, 1.4), x, 780, 1.0) for x in (250, 1270))
    b += pyotr(420, 900, 2.1, 1, tilt=8, arm=[(30, 40), (46, -10)]) + schwartz(1380, 900, 1.5, -1, arm=[(-20, 30), (-30, 20)])
    b += g(rect(-26, -50, 52, 50, "#14121a", 4) + ell(0, -50, 38, 10, "#14121a"), 1180, 700, .9)
    return b


def pink_drawing_room():
    b = wall("#c8909c", "#b87c8a", "#4a2a2a", 640) + "".join(path(f"M{x} {y} q14 -30 28 0 q-14 10 -28 0", "#4a7a4a") for x in range(60, 1600, 140) for y in (150, 330, 510)) + glow(780, 400, 640, "#ffc873", .3)
    b += lamp(400, 600, .85, "#8a6a8a", halo=False) + g(table(0, 0, 360, 160, "#d8c8b8"), 380, 620, 1.0) + stove(1450, 650, 1.1)
    b += g(ell(0, 0, 60, 24, "#7a4a5a") + rect(-56, -50, 112, 50, "#8a5a6a", 18), 1000, 880, 1.7)
    b += praskovya(700, 900, 1.6, 1, sit=True, seat="#6a4a5a", dress="#16121a", arm=[(40, 50), (70, 60)]) + path("M600 560 C620 600 680 620 720 580", "none", "#2a2428", 4)
    b += pyotr(1010, 780, 1.6, -1, sit=True, tilt=5, arm=[(-30, 60), (-50, 70)])
    return b


def widow_pension():
    b = room("#a88a8e", "#98767c", lit=True, win=False, seed=21, rugcol="#4a2a3c", pics=False) + glow(800, 520, 700, "#ffc873", .3)
    b += table(800, 640, 760, 190, "#d8c8b8") + lamp(800, 640, 1.0, "#8a6a8a") + papers_stack(560, 650, 3, 90) + g(rect(-50, -8, 100, 16, "#c8bca8", 6) + ell(0, -6, 40, 8, "#8a8070"), 1020, 650, 1.0)
    b += praskovya(470, 900, 2.0, 1, sit=True, seat="#6a4a5a", dress="#16121a", tilt=10, arm=[(40, 50), (80, 30)]) + g(rect(-30, -22, 60, 40, "#f6f4ec", 8), 560, 480, 1.0)
    b += pyotr(1130, 900, 2.0, -1, sit=True, tilt=-4, arm=[(-40, 80), (-60, 40)]) + path("M1010 520 c8 -22 -8 -36 6 -60", "none", "#e8e0d0", 4, op(.5))
    return b


def dining_room_clock():
    b = room("#7a5a48", "#6a4a3a", lit=True, win=False, seed=31, rugcol="#4a2a30", pics=False) + clock_wall(900, 480, 1.6) + glow(900, 300, 400, "#ffc873", .25)
    b += priest(250, 900, 1.8, 1, arm=[(40, 50), (50, 20)]) + g(path("M-40 0 L40 0 L0 -180 Z", "#c8a850", e=op(.0)), 0, 0)
    b += lisa(620, 900, 1.8, 1, dress="#16121a", arm=[(12, 60), (20, 90)]) + suitor(780, 900, 1.8, 1) 
    b += vasya(1250, 900, 1.9, -1, arm=[(-10, 60), (-20, 100)]) + rect(1390, 520, 200, 380, "#2a1e1a") + "".join(line(1390, 520 + i * 60, 1590, 590 + i * 60, "#3a2a22", 8) for i in range(6))
    b += gerasim(1060, 900, 1.8, -1, arm=[(-30, 50), (-50, 20)]) + pyotr(420, 900, 1.8, 1)
    return b


def privy_councillor():
    b = room("#7a7a6a", "#6c6c5c", lit=True, seed=41, rugcol="#4a3a3a", curtain="#4a5a4a", pics=False)
    b += desk(800, 640, 800, "#3a4a3a") + "".join(papers_stack(560 + i * 130, 640, 4 + i % 3, 100) for i in range(4)) + lamp(1050, 640, .8, "#2a6a3a", halo=False)
    b += g(man(0, 0, 1.0, 1, coat="#2a2c38", hair="#bcbcb8", style="bald", beard=("#cccac4", 28), wide=1.25, sit=True, seat="#5a2a2a", tilt=14, chain=True), 800, 900, 1.9)
    b += rect(80, 130, 380, 420, "#3a2216", 6) + rect(94, 144, 352, 392, "#cfc4a8") + "".join(g(child_boy(0, 0, 1.0, 1), 150 + i * 90, 470, 1.2) for i in range(3)) + g(woman(0, 0, 1, 1, dress="#d8c0c8", hair="#e2b45c", style="bun"), 400, 500, .38)
    b += "".join(circ(1300 + i * 70, 300, 24, GOLD) + rect(1294 + i * 70, 320, 12, 50, "#8a1a2a") for i in range(3))
    return b


def young_departs():
    b = vgrad(0, 0, W, 520, "#a8c8e4", "#f4ecd0") + town_row(600, 5, snow=False) + vgrad(0, 600, W, 300, "#a89a7a", "#6a5e48")
    b += g(rect(-180, -120, 360, 90, "#4a2a1c", 10) + rect(-150, -190, 280, 80, "#5a3a2a", 12) + rect(-130, -254, 240, 64, "#3a2a22", 8) + rect(-100, -240, 180, 28, "#efe6d0", 4) + path("M-130 -120 L130 -120", "none", GOLD, 5), 820, 760, 1.5)
    b += "".join(g(circ(0, -60, 60, "#2a1c14") + circ(0, -60, 42, "none", f'stroke="#c8a050" stroke-width="8"'), x, 790, 1.2) for x in (700, 980)) + horse(1380, 800, 1.1, -1)
    b += ivan(520, 860, 1.8, 1, "young", arm=[(30, 50), (50, 20)]) + man(240, 900, 1.65, 1, coat="#4a4a5a", hair="#3a2a1c", style="short", moust="#3a2a1c", arm=[(40, 0), (70, -60)]) + man(60, 900, 1.5, 1, coat="#5a4a3a", hair="#8a6a3a", style="short", arm=[(40, -10), (80, -70)])
    return b


def examining_magistrate():
    b = room("#6a6a58", "#5c5c4a", lit=True, win=False, seed=51, rugcol="#3a3a3a", pics=False) + glow(780, 520, 600, "#ffc873", .3)
    b += frame(150, 140, 190, 230, "#4a4034") + bookcase(1220, 130, 320, 470, 7)
    b += desk(760, 620, 720) + papers_stack(900, 620, 6, 110) + lamp(560, 620, .9, "#2a6a3a", halo=False)
    b += ivan(760, 900, 1.9, -1, "mid", sit=True, seat="#5a2a2a", arm=[(-30, 80), (-60, 60)], arm2=[(-10, 70), (-40, 70)])
    b += man(300, 900, 1.8, 1, coat="#5a4a3a", hair="#c8b890", style="bald", beard=("#a89a7a", 30), wide=1.45, arm=[(20, 70), (36, 100)], tilt=-4) + man(1160, 900, 1.5, -1, coat="#2a2a30", hair="#6a4a2a", style="short", wide=.7, sit=True, seat="#4a2e1c", arm=[(-40, 60), (-70, 40)])
    return b


def courtship_dance():
    b = room("#8a7a6a", "#7a6a5a", lit=True, win=False, seed=61, rugcol="#4a2a3c", pics=False) + chandelier(800, 80, 2.0) + rect(0, 560, W, 340, "#b89a6a", 0, op(.35))
    b += "".join(g(man(0, 0, 1, 1, coat="#2a2a38", hair="#3a2a20", style="short"), x, 760, .95) + g(woman(0, 0, 1, 1, dress=c, hair="#6a4a2a", style="bun"), x + 90, 760, .9) for x, c in ((130, "#8a6a9a"), (380, "#6a8aa0"), (1240, "#c88a8a"), (1470, "#6aa08a")))
    b += ivan(760, 920, 2.0, 1, "mid", arm=[(60, 40), (120, 10)], arm2=[(50, 30), (110, 20)]) + woman(930, 920, 1.85, -1, dress="#6a9ac0", hair="#6a4a2a", style="bun", arm=[(-40, 40), (-90, 10)], tilt=6)
    return b


def marriage_quarrel():
    b = room("#8a8460", "#7c7656", lit=True, seed=71, rugcol="#5a2a3c", pics=True)
    b += g(rect(-60, -100, 120, 14, "#4a2e1c", 4) + path("M-60 -86 Q0 -40 60 -86 Z", "#e6dfcf") + rect(-60, -86, 6, 86, "#4a2e1c") + rect(54, -86, 6, 86, "#4a2e1c"), 1380, 880, 1.6)
    b += praskovya(420, 920, 2.0, 1, dress="#7a4a6a", arm=[(80, -10), (130, -60)], arm2=[(40, 20), (90, -10)], tilt=-8)
    b += ivan(980, 920, 2.0, -1, "mid", sit=True, seat="#5a2a2a", tilt=8, arm=[(-20, 80), (-30, 120)], arm2=[(10, 70), (20, 100)])
    b += "".join(path(f"M{x} {y} l{d*34} -18", "none", "#c8404c", 5) for x, y, d in ((640, 410, 1), (630, 470, 1), (650, 530, 1)))
    return b


def prosecutor_court():
    b = wall("#4a4e44", "#3e4238", "#2a2018", 600) + rect(480, 120, 640, 380, "#3a2216", 8) + rect(500, 140, 600, 340, "#5a4a30") + g(path("M0 -200 L50 0 L-50 0 Z", GOLD) + rect(-14, -230, 28, 30, "#c89a46"), 800, 480, 1.0)
    b += rect(260, 560, 1080, 24, "#3a2216") + rect(280, 584, 1040, 130, "#3a4a3a") + "".join(rect(120 + i * 150, 760, 100, 120, "#2a1e1a", 4) for i in range(9))
    b += "".join(g(man(0, 0, 1, 1, coat="#2a2a34", hair=h, style="short"), 150 + i * 150, 900, 1.2) for i, h in enumerate(("#8a6a3a", "#3a2a1c", "#9a9a96", "#5a3a24", "#7a6a50", "#2a1c14")) if i != 3)
    b += ivan(1090, 900, 2.0, -1, "mid", coat="#34445a", arm=[(-50, 40), (-90, 10)], arm2=[(-30, 80), (-50, 110)]) + rect(1140, 700, 140, 18, "#4a2e1c") + rect(1170, 718, 80, 190, "#3a2216")
    b += papers_stack(1200, 700, 3, 90)
    return b


def estranged_table():
    b = room("#7a5a48", "#6a4a3a", lit=True, night=True, seed=81, rugcol="#4a2230", pics=False) + glow(800, 430, 900, "#ffc873", .28)
    b += table(800, 650, 1200, 210, "#f0ece0") + lamp(800, 650, 1.1, "#c8603c") + "".join(plate(x, 662, "#b8602c", .75) for x in (360, 560, 1040, 1240))
    b += ivan(220, 920, 1.9, 1, "mid", sit=True, seat="#5a2a2a", tilt=6, arm=[(30, 90), (50, 100)]) + praskovya(1380, 920, 1.8, -1, sit=True, seat="#5a2a2a", dress="#4a3a62", tilt=-6, arm=[(-20, 90), (-30, 100)])
    b += lisa(580, 920, 1.7, 1, sit=True, seat="#5a2a2a", dress="#b86a82", arm=[(10, 70), (30, 80)]) + vasya(1060, 940, 1.8, -1, sit=True, seat="#5a2a2a", arm=[(-10, 70), (-20, 80)])
    return b


def starsky(seed, n=70, h=520, top="#0d1030", bot="#2a2c58"):
    r = R(seed)
    return vgrad(0, 0, W, h, top, bot) + "".join(circ(r.uniform(0, W), r.uniform(0, h - 60), r.uniform(1.2, 3), "#f4efe0", op(f"{r.uniform(.4, 1):.2f}")) for _ in range(n))


def country_house(x, y, s=1.0, lit=True):
    b = rect(-300, -200, 600, 200, "#d8cdb0") + path("M-330 -196 L-200 -300 L200 -300 L330 -196 Z", "#5a4a3a") + rect(-250, -30, 500, 30, "#7a6a50")
    for dx in (-230, -130, 130, 230):
        b += rect(dx - 24, -165, 48, 80, "#ffcf7e" if lit else "#4a5a6a") + line(dx, -165, dx, -85, "#d8cdb0", 4)
    b += rect(-50, -130, 100, 130, "#4a3024")
    return g(b, x, y, s)


def terrace_sleepless():
    b = starsky(111, 90, 600) + circ(1250, 170, 54, "#f2e8c8") + glow(1250, 170, 340, "#f2e8c8", .28) + hill(560, "#1c2a34", 112, 20) + country_house(430, 620, 1.7, True)
    b += rect(0, 600, W, 300, "#3a3028") + rect(0, 640, W, 24, "#5a4a3a") + "".join(rect(60 + i * 80, 560, 10, 88, "#4a3a2a") for i in range(20)) + rect(0, 556, W, 14, "#5a4a3a")
    b += ivan(980, 905, 2.2, -1, "mid", tilt=10, arm=[(-30, 90), (-50, 110)], arm2=[(30, 90), (40, 110)])
    b += path("M1150 880 C1300 870 1400 880 1560 870", "none", "#cfc8b8", 3, op(.15))
    return b


def railway_carriage():
    b = rect(0, 0, W, H, "#5a2e34") + "".join(rect(x, 0, 14, 640, "#4a2228", 0, op(.5)) for x in range(30, W, 100)) + vgrad(0, 640, W, 260, "#3a2218", "#1a0e0c")
    b += rect(500, 120, 640, 380, "#2a1810", 8) + vgrad(520, 140, 600, 340, "#c8704a", "#f2c880") + hill(420, "#4a3a3a", 7, 16, 1100, 480).replace('L-100', 'L-100')
    b += "".join(line(540 + i * 100, 460, 540 + i * 100, 400, "#2a1c14", 5) for i in range(7)) + line(520, 420, 1120, 410, "#2a1c14", 3)
    b += rect(80, 600, 520, 140, "#7a3a40", 24) + rect(1000, 600, 520, 140, "#7a3a40", 24) + rect(80, 740, 520, 160, "#5a2a30") + rect(1000, 740, 520, 160, "#5a2a30")
    b += ivan(320, 790, 1.9, 1, "mid", sit=True, tilt=4, arm=[(40, 70), (70, 60)]) + man(1260, 790, 1.9, -1, coat="#4a4a3a", hair="#7a6a50", style="short", moust="#7a6a50", wide=1.1, sit=True, arm=[(-50, 60), (-90, 20)])
    b += g(rect(-40, -26, 80, 52, "#f2ecda", 3) + line(-24, -10, 24, -10, "#5a5046", 3) + line(-24, 2, 18, 2, "#5a5046", 3) + line(-24, 14, 10, 14, "#5a5046", 3), 1120, 620, 1.2)
    b += lamp(800, 520, .7, "#c8603c", halo=True)
    return b


def veranda_scene(seed=121):
    b = vgrad(0, 0, W, 560, "#9cc4e4", "#f6efd0") + hill(560, "#7a9a58", seed, 20) + vgrad(0, 540, W, 360, "#8a9a50", "#4a5a2c") + "".join(tree(x, 600, 300, seed=seed + i) for i, x in enumerate((140, 1480)))
    b += rect(0, 0, 40, 900, "#6a4a2a") + rect(1560, 0, 40, 900, "#6a4a2a") + rect(0, 0, W, 40, "#6a4a2a") + rect(40, 630, 1520, 270, "#a8845a") + "".join(line(40, 630 + i * 40, 1560, 630 + i * 40, "#8a6a42", 3) for i in range(6))
    return b


def return_country():
    b = veranda_scene(121) + table(800, 700, 420, 160, "#f2ecd8") + samovar(740, 704, 1.1) + cup(900, 704, 1.2)
    b += ivan(430, 905, 2.0, 1, "mid", arm=[(60, 40), (120, 10)], arm2=[(20, 70), (30, 110)]) + praskovya(1180, 905, 1.9, -1, sit=True, seat="#6a4a2a", dress="#8a6a82", arm=[(-30, 70), (-60, 60)])
    return b


def curtains_ladder():
    b = wall("#a89a88", "#988a78", "#5a4a3a", 700) + window(180, 90, 360, 480, ("#aebcc8", "#dce0dc"), rain=False, seed=131, curtain=None, garden=False) + window(1000, 90, 360, 480, ("#aebcc8", "#dce0dc"), rain=False, seed=132, curtain=None, garden=False)
    b += rect(940, 60, 480, 14, GOLD, 5) + path("M980 74 C1000 200 1040 260 1100 320 L1060 330 C1010 280 960 200 940 74 Z", "#8a2a3a") + path("M1400 74 C1380 200 1340 260 1280 320 L1320 330 C1370 280 1420 200 1440 74 Z", "#8a2a3a")
    b += g(line(-60, 0, -30, -440, "#8a6a42", 14) + line(60, 0, 30, -440, "#8a6a42", 14) + "".join(line(-56 + i * 6, -i * 80 - 40, 56 - i * 6, -i * 80 - 40, "#8a6a42", 12) for i in range(5)), 1180, 880, 1.2)
    b += ivan(1180, 650, 1.3, 1, "mid", coat="#4a4a58", arm=[(30, -70), (60, -130)], arm2=[(10, -60), (30, -120)], tilt=-8) + man(480, 905, 1.7, 1, coat="#6a5a4a", hair="#3a2a1c", style="short", moust="#3a2a1c", wide=1.0, arm=[(20, 60), (30, 100)])
    b += g(rect(-120, -90, 240, 90, "#7a4a3a", 8) + rect(-110, -120, 220, 40, "#6a3a2e", 8), 760, 900, 1.4) + g(rect(-60, -140, 120, 140, "#8a6a4a", 4), 1500, 900, 1.0)
    return b


def damask_room(seed=141, night=False):
    b = wall("#7a3a42", "#6a2e36", "#2a1818", 640) + "".join(path(f"M{x} {y} q18 -26 36 0 q-18 30 -36 0", "#8a4a52", e=op(.6)) for x in range(40, 1600, 110) for y in (140, 300, 460, 590))
    b += window(1100, 100, 300, 360, ("#0e1230", "#2a2c58") if night else ("#aebcc8", "#dce0dc"), rain=False, seed=seed, curtain="#c8a850", garden=not night) + rug(760, 830, 760, "#3a2a3a")
    b += "".join(g(ell(0, 0, 70, 70, "#e8e4d4") + ell(0, 0, 58, 58, "#c8a050", 'opacity=".8"') + ell(0, 0, 30, 30, "#8a2a3a"), 160 + i * 150, 190 + (i % 2) * 60, .8) for i in range(3))
    b += frame(560, 130, 220, 150, "#5a4a60") + g(rect(-24, -110, 48, 110, "#4a3a1c", 4) + ell(0, -126, 22, 26, "#b8903c") + rect(-34, -4, 68, 8, "#2a1c10"), 1000, 660, 1.0) + glow(780, 440, 620, "#ffc873", .3)
    return b


def finished_flat():
    b = damask_room(141) + g(rect(-170, -140, 340, 24, "#1c1214", 6) + rect(-150, -116, 16, 110, "#1c1214") + rect(134, -116, 16, 110, "#1c1214"), 760, 780, 1.0)
    b += footman(260, 905, 1.8, 1, arm=[(40, 20), (90, 10)]) + rect(60, 230, 160, 450, "#4a3024") + g(woman(0, 0, 1, 1, dress="#d8b8c0", hair="#6a4a2a", style="bun", wide=1.3), 520, 900, 1.8)
    b += lisa(790, 905, 1.7, 1, arm=[(30, 40), (60, 0)]) + vasya(1000, 905, 1.7, -1, arm=[(-30, 40), (-60, 0)]) + ivan(1260, 905, 2.0, -1, "mid", arm=[(-50, 30), (-110, 0)], arm2=[(-20, 60), (-40, 100)])
    b += g(ell(0, 0, 40, 30, "#4a8a4a") + "".join(path(f"M0 0 q{d} -50 {d*1.8:.0f} -90", "none", "#3a7a3a", 8) for d in (-40, -20, 0, 20, 40)), 1480, 700, 1.4) + rect(1450, 690, 60, 80, "#7a4a2a", 6)
    return b


def court_day():
    b = room("#6a6a58", "#5c5c4a", lit=True, win=False, seed=151, rugcol="#3a3a3a", pics=False) + glow(800, 450, 800, "#ffc873", .25)
    b += rect(0, 580, W, 12, "#3a2216") + desk(780, 600, 900, "#2f5a3c") + "".join(papers_stack(520 + i * 160, 600, 3 + i % 4, 100) for i in range(5)) + rect(720, 430, 120, 170, GOLD, 4) + path("M780 380 L840 600 L720 600 Z", "#c89a46")
    b += ivan(780, 905, 2.0, 1, "mid", coat="#34445a", sit=True, seat="#5a2a2a", arm=[(40, 80), (100, 60)], arm2=[(20, 90), (60, 70)])
    b += "".join(g(man(0, 0, 1, 1, coat="#5a4a3a", hair="#6a5a3a", style="short", moust="#6a5a3a", wide=.9, tilt=18, arm=[(0, 80), (-10, 100)]), 120 + i * 150, 905, 1.45) for i in range(3))
    b += man(1360, 905, 1.7, -1, coat="#3a3a44", hair="#9a9a96", style="bald", wide=1.0, sit=True, seat="#4a2e1c", arm=[(-40, 60), (-70, 40)]) + rect(1300, 640, 280, 14, "#4a2e1c") + papers_stack(1440, 640, 3, 80)
    return b


def evening_party():
    b = damask_room(161, True) + chandelier(800, 70, 2.2) + glow(800, 500, 900, "#ffc873", .25)
    b += "".join(g(man(0, 0, 1, 1, coat="#2a2a38", hair=h, style="short"), x, 790, 1.0) + g(woman(0, 0, 1, 1, dress=c, hair="#6a4a2a", style="bun"), x + 80, 790, .95) for x, h, c in ((140, "#3a2a20", "#8a6a9a"), (380, "#8a6a3a", "#6a8aa0")))
    b += g(table(0, 0, 360, 160, "#2c6a3c"), 1200, 700, 1.1)
    b += "".join(plate(x, 706, "#2c6a3c", .0) for x in (1200,))
    b += ivan(1000, 905, 1.85, 1, "mid", sit=True, seat="#5a2a2a", arm=[(40, 90), (80, 70)]) + man(1400, 905, 1.85, -1, coat="#3a3a44", hair="#8a8a86", style="bald", beard=("#8a8a86", 18), wide=1.1, sit=True, seat="#5a2a2a", arm=[(-30, 90), (-70, 70)]) + man(1200, 920, 1.8, -1, coat="#4a3a2a", hair="#3a2a1c", style="short", wide=.9, arm=[(-20, 100), (-30, 120)])
    b += "".join(g(rect(-14, -20, 28, 40, "#f6f2ea", 3, 'transform="rotate(%d)"' % a), 1150 + i * 40, 690, 1.0) for i, a in enumerate((-14, 6, -4, 12)))
    return b


def soup_quarrel():
    b = room("#7a5a48", "#6a4a3a", lit=True, night=True, seed=171, rugcol="#4a2230", pics=False) + glow(800, 430, 900, "#ffc873", .28)
    b += table(800, 650, 1100, 210, "#f0ece0") + g(ell(0, 0, 60, 14, "#dfe3ea") + path("M-56 0 Q0 -90 56 0 Z", "#f2efe4") + circ(0, -78, 12, "#c89048") + path("M-80 -40 q-28 4 -20 28", "none", "#f2efe4", 6), 800, 660, 1.3)
    b += "".join(plate(x, 662, "#b8602c", .75) for x in (380, 580, 1020, 1220))
    b += ivan(220, 920, 2.0, 1, "mid", sit=True, seat="#5a2a2a", tilt=12, arm=[(50, 70), (100, 40)], arm2=[(30, 90), (60, 100)]) + praskovya(1350, 920, 1.9, -1, sit=True, seat="#5a2a2a", dress="#4a3a62", arm=[(-20, 90), (-30, 100)])
    b += lisa(600, 920, 1.7, 1, sit=True, seat="#5a2a2a", arm=[(20, 20), (36, 10)], tilt=-4) + vasya(1060, 940, 1.8, -1, sit=True, seat="#5a2a2a", arm=[(-20, 40), (-40, 50)])
    b += "".join(path(f"M{x} {y} l{d*40} -24", "none", "#c8404c", 5) for x, y, d in ((330, 500, 1), (340, 560, 1)))
    return b


def doctor_room(seed=181):
    b = room("#6a6458", "#5c564a", lit=True, win=False, seed=seed, rugcol="#3a3a3a", pics=False) + bookcase(1230, 120, 320, 480, 9) + frame(130, 140, 190, 240, "#4a4034") + glow(780, 460, 640, "#ffc873", .3)
    b += desk(700, 620, 620, "#3a3a2c") + papers_stack(540, 620, 4) + g(rect(-6, -70, 12, 70, "#c8c0a8") + ell(0, -76, 14, 6, "#c8c0a8"), 900, 620, 1.0)
    return b


def famous_doctor():
    b = doctor_room(181)
    b += doctor(640, 905, 2.0, 1, famous=True, sit=True, seat="#4a2e1c", arm=[(40, 90), (100, 70)], arm2=[(20, 90), (50, 80)]) + ivan(1000, 905, 2.0, -1, "mid", tilt=6, arm=[(-20, 90), (-40, 110)], arm2=[(-10, 60), (-10, 0)])
    b += g(rect(-22, -6, 44, 12, "#2a2a30", 4) + rect(-20, -34, 40, 34, "#2a2a30", 6), 1160, 700, 1.0)
    return b


def sleigh_home():
    b = vgrad(0, 0, W, 520, "#a8aeb8", "#dcdee0") + town_row(560, 191) + snow_ground(540, 7)
    b += horse(1420, 800, 1.3, -1, col="#4a3a30") + path("M1040 770 L1230 700", "none", "#2a2a30", 6) + sleigh(800, 820, 2.3, 1)
    b += man(930, 760, 1.7, 1, coat="#5a4a3a", hair="#3a2a1c", style="short", wide=1.3, sit=True, arm=[(30, 70), (60, 60)])
    b += ivan(640, 760, 1.75, 1, "mid", coat="#4a4a58", sit=True, tilt=10, arm=[(20, 80), (40, 100)], arm2=[(10, 80), (20, 100)])
    b += path("M520 780 L1060 780 L1030 830 L550 830 Z", "#5a3a2a") + line(480, 840, 1100, 840, "#2a2a30", 8)
    return b


def medicine_night():
    b = room("#5a5a4a", "#4c4c3c", lit=True, night=True, seed=201, rugcol="#3a2a2a", pics=False) + glow(800, 520, 700, "#ffc873", .3)
    b += table(860, 640, 700, 190, "#3a2a22") + lamp(1060, 640, 1.0, "#2a6a3a") + "".join(bottle(520 + i * 60, 644, 1.1, c) for i, c in enumerate(("#3a6a4a", "#6a4a2a", "#4a5a8a"))) + spoon_glass(740, 644, 1.2)
    b += g(rect(-70, -14, 140, 14, "#e8dcc0", 2) + rect(-70, -26, 140, 14, "#6a2a2a", 2), 960, 640, 1.0) + g(rect(-40, 0, 80, 12, "#e8dcc0"), 640, 648, 1.0)
    b += ivan(460, 905, 1.9, 1, "mid", sit=True, seat="#5a2a2a", coat="#6a5a48", tilt=10, arm=[(40, 90), (60, 60)], arm2=[(30, 60), (40, 90)])
    return b


def icon_pills():
    b = wall("#3a3a40", "#30303a", "#201a18", 640) + icon_corner(1260, 420, 2.4) + glow(1260, 330, 520, "#ff5a40", .22) + rug(760, 830, 640, "#3a2630")
    b += g(table(0, 0, 360, 160, "#2a2228"), 700, 650, 1.0) + candle(640, 640, 1.4) + g(rect(-30, -14, 60, 28, "#c8b890", 3) + circ(-10, -22, 6, "#efe6d0") + circ(8, -24, 6, "#efe6d0"), 800, 650, 1.0)
    b += ivan(420, 905, 1.95, 1, "mid", coat="#5a4a40", sit=True, seat="#4a2e1c", tilt=14, arm=[(40, 90), (80, 80)], arm2=[(30, 80), (60, 100)])
    return b


def wife_to_guests():
    b = room("#a88a8e", "#98767c", lit=True, seed=211, rugcol="#4a2a3c", pics=True)
    b += table(900, 660, 420, 170, "#d8c8b8") + samovar(840, 664, 1.0) + cup(990, 664, 1.0)
    b += praskovya(360, 905, 2.0, 1, dress="#6a4a7a", arm=[(60, 40), (110, 20)], arm2=[(10, 90), (20, 130)]) + woman(900, 905, 1.7, -1, dress="#4a6a5a", hair="#9a8a6a", style="bun", sit=True, seat="#6a4a5a") + woman(1240, 905, 1.7, -1, dress="#8a5a4a", hair="#4a3a2a", style="bun", sit=True, seat="#6a4a5a")
    b += ivan(1500, 905, 1.75, -1, "ill", coat="#6a5a50", tilt=8, arm=[(-10, 90), (-20, 110)], arm2=[(-10, 60), (-20, 90)]) + rect(1470, 160, 130, 520, "#3a2a1c", 0, op(.0))
    return b


def whist_slam():
    b = room("#5a5a4a", "#4c4c3c", lit=True, night=True, seed=221, rugcol="#3a2a2a", pics=False) + glow(800, 520, 800, "#ffc873", .35)
    b += g(table(0, 0, 640, 200, "#2c6a3c"), 800, 640, 1.0) + lamp(800, 640, .9, "#c8603c", halo=False)
    b += "".join(g(rect(-14, -20, 28, 40, "#f6f2ea", 3, 'transform="rotate(%d)"' % a), x, 656, 1.0) for x, a in ((650, -14), (690, 4), (900, -8), (930, 10), (780, 2)))
    b += ivan(380, 905, 1.95, 1, "ill", coat="#34343f", sit=True, seat="#5a2a2a", tilt=14, arm=[(30, 20), (50, -30)], arm2=[(20, 90), (50, 100)])
    b += man(1180, 905, 1.95, -1, coat="#3a3a44", hair="#7a5a3a", style="short", moust="#7a5a3a", wide=1.3, sit=True, seat="#5a2a2a", arm=[(-60, 70), (-120, 60)], arm2=[(-20, 90), (-30, 100)])
    b += man(800, 905, 1.7, 1, coat="#4a3a3a", hair="#9a9a96", style="bald", wide=1.0, sit=True, seat="#5a2a2a", arm=[(40, 70), (60, 80)]) + schwartz(1520, 905, 1.75, -1, sit=True, seat="#5a2a2a")
    return b


def mirror_scene():
    b = wall("#5a5448", "#4c463a", "#2a2018", 640) + g(rect(-170, -480, 340, 560, "#3a2a1c", 24) + rect(-150, -460, 300, 520, "#a8b4b8"), 800, 770, 1.15) + glow(800, 380, 360, "#ffffff", .15)
    b += pale(man, 800, 730, 1.35, 1, coat="#7a6a58", hair="#6e6252", style="short", beard=("#6a5a48", 26), wide=.74, tilt=-4) + rect(650, 230, 300, 480, "#a8b4b8", 0, op(.18))
    b += ivan(1250, 905, 2.0, -1, "ill", coat="#7a6a58", tilt=4, arm=[(-30, 80), (-60, 40)], arm2=[(-10, 70), (-20, 100)])
    b += table(380, 620, 360, 170, "#d8c8b8") + g(rect(-60, -80, 120, 90, "#6a4a2a", 4) + rect(-50, -70, 100, 70, "#cfc4a8") + circ(-20, -36, 18, "#e4b89a") + circ(22, -36, 18, "#e4b89a"), 380, 610, 1.3)
    return b


def childhood_vanya():
    b = wall("#e8d8a8", "#d8c692", "#a8845a", 640) + window(1100, 100, 320, 380, ("#9cc4e4", "#f6efd0"), rain=False, seed=231, curtain="#e8a0a0", garden=True) + rug(760, 830, 700, "#c87a6a") + glow(800, 400, 700, "#fff0b0", .35)
    b += g(path("M-90 -140 C-100 -200 -40 -220 40 -210 L110 -180 L130 -120 L90 -60 L80 0 L50 0 L50 -50 L-40 -50 L-50 0 L-80 0 Z", "#c8905a") + circ(110, -190, 4, INK) + path("M-90 -150 q-30 20 -28 70", "none", "#5a3a24", 10), 1200, 830, 1.3)
    b += woman(540, 905, 2.0, 1, dress="#7a9ac0", hair="#6a4a2a", style="bun", arm=[(40, 50), (90, 80)], arm2=[(30, 50), (80, 70)]) + child_boy(860, 905, 2.4, 1, arm=[(20, 60), (50, 90)])
    b += circ(1010, 880, 30, "#c8503c") + path("M980 870 q30 -10 60 0", "none", "#f4efe2", 4) + woman(260, 905, 1.7, 1, dress="#5a6a5a", hair="#8a8a86", style="scarf")
    return b


def court_pain():
    b = wall("#4a4e44", "#3e4238", "#2a2018", 600) + rect(260, 520, 1080, 24, "#3a2216") + rect(280, 544, 1040, 200, "#2f5a3c")
    b += g(path("M0 -200 L50 0 L-50 0 Z", GOLD), 800, 520, .9) + papers_stack(560, 520, 4, 100) + papers_stack(1040, 520, 3, 100)
    b += ivan(800, 905, 2.1, 1, "ill", coat="#34445a", sit=True, seat="#5a2a2a", tilt=10, arm=[(30, 70), (70, 50)], arm2=[(30, 90), (50, 80)])
    b += man(250, 905, 1.7, 1, coat="#3a3a44", hair="#9a9a96", style="bald", wide=1.1, tilt=-6, arm=[(20, 60), (40, 70)]) + man(1430, 905, 1.7, -1, coat="#2a2a34", hair="#6a4a2a", style="short", moust="#6a4a2a", wide=.9, tilt=6, arm=[(-20, 60), (-40, 70)])
    b += schwartz(1160, 905, 1.7, -1, arm=[(-20, 60), (-50, 50)])
    return b


def curtain_drawing_room():
    b = damask_room(251, False) + g(rect(-70, -440, 140, 440, "#c8a850", 0, op(.9)) + path("M-70 -440 C-50 -300 -50 -150 -70 0 L70 0 C50 -150 50 -300 70 -440 Z", "#b8943c"), 520, 640, 1.1)
    b += lacquer_table(1130, 680, 420) + g(rect(-60, -20, 120, 20, "#6a4a2a", 3) + rect(-54, -30, 108, 12, "#c8b080", 2), 1160, 680, 1.0)
    b += ivan(780, 905, 2.1, 1, "ill", coat="#6a5a50", tilt=8, arm=[(20, 80), (40, 60)], arm2=[(30, 70), (40, 20)])
    return b


def sick_study(night=True):
    b = wall("#4a4640", "#3e3a34", "#2a1e1a", 640) + rect(60, 140, 260, 420, "#3a2a1c", 0, op(.0)) + rug(760, 830, 700, "#3a2630") + glow(800, 520, 700, "#ffc873", .3)
    b += sofa(780, 860, 640, "#4a3a3a")
    return b


def sickroom_night():
    b = sick_study() + table(1330, 640, 380, 180, "#2a2228") + "".join(bottle(1230 + i * 60, 644, 1.2, c) for i, c in enumerate(("#3a6a4a", "#6a4a2a", "#4a5a8a"))) + lamp(1420, 640, 1.0, "#4a6a4a", halo=True)
    b += g(path("M-230 0 C-240 -60 -200 -100 -120 -96 L200 -104 C250 -100 260 -50 240 0 Z", "#7a6a58") + path("M-230 -70 C-250 -120 -200 -150 -160 -120 Z", "#d8c6b4") + ell(-210, -116, 40, 28, "#6e6252"), 760, 770, 1.35)
    b += chair_simple(240, 900)
    return b


def chair_simple(x, y, s=1.0):
    return g(rect(-40, -90, 80, 14, "#4a2e1c", 5) + rect(-38, -76, 10, 76, "#4a2e1c") + rect(28, -76, 10, 76, "#4a2e1c") + rect(-42, -200, 12, 118, "#4a2e1c", 5), x, y, s)


def gerasim_enters():
    b = sick_study() + rect(1160, 160, 220, 480, "#2a1e1a") + vgrad(1180, 180, 180, 440, "#e8eef4", "#c8d4e0")
    b += gerasim(1000, 905, 2.0, -1, arm=[(-40, 80), (-60, 100)], arm2=[(-20, 80), (-30, 110)]) + g(rect(-30, -50, 60, 50, "#c8c4b8", 6) + rect(-34, -56, 68, 10, "#a8a49a", 4), 900, 905, 1.0)
    b += ivan(430, 905, 2.0, 1, "ill", coat="#7a6a58", sit=True, seat="#5a2a2a", tilt=14, arm=[(20, 100), (30, 110)], arm2=[(10, 100), (20, 100)])
    b += "".join(path(f"M{x} {y} q18 -26 6 -50", "none", "#cfd8e0", 3, op(.4)) for x, y in ((1100, 560), (1130, 520)))
    return b


def legs_raised():
    b = sick_study() + sofa(700, 880, 700, "#4a3a3a")
    b += g(path("M-240 -40 L110 -40 L240 -120 L260 -100 L120 0 L-240 0 Z", "#7a6a58") + ell(-250, -34, 30, 20, "#d8c6b4") + path("M-290 -60 q-20 20 0 40 Z", "#6e6252"), 620, 780, 1.4)
    b += gerasim(1060, 905, 1.95, -1, sit=True, seat="#6a4a3a", arm=[(-50, 80), (-80, 30)], arm2=[(-30, 80), (-60, 20)]) + lamp(1420, 640, 1.0, "#4a6a4a", halo=False)
    return b


def gerasim_night():
    b = sick_study() + sofa(640, 860, 700, "#4a3a3a") + candle(1320, 640, 1.6) + "".join(rect(1250 + i * 24, 560 - i * 0, 6, 0, "#fff") for i in range(0))
    b += g(path("M-240 -40 L120 -40 L180 -20 L160 0 L-240 0 Z", "#7a6a58") + ell(-250, -34, 30, 20, "#d8c6b4"), 520, 780, 1.4)
    b += gerasim(1030, 905, 1.95, -1, sit=True, seat="#6a4a3a", tilt=24, arm=[(-50, 80), (-70, 40)], arm2=[(-30, 80), (-50, 30)]) + rect(0, 0, W, H, "#0a0818", 0, op(.28))
    return b


def footman_morning():
    b = wall("#8a8060", "#7a7050", "#3a251c", 640) + window(1090, 100, 300, 420, ("#c8d4e0", "#f4f6f4"), rain=False, seed=261, curtain="#6a3040", garden=False) + path("M1090 520 L1390 520 L1700 900 L800 900 Z", "#f4f0d0", e=op(.18))
    b += rug(700, 830, 700, "#5a2a3c") + sofa(560, 870, 640, "#4a3a3a")
    b += g(path("M-240 -40 L130 -40 L190 -26 L170 0 L-240 0 Z", "#7a6a58") + ell(-250, -34, 30, 20, "#d8c6b4"), 460, 780, 1.4)
    b += footman(1190, 905, 2.0, -1, arm=[(-40, 80), (-60, 20)], arm2=[(-20, 70), (-30, 110)]) + g(rect(-60, 0, 120, 14, "#c8a050", 6) + cup(-20, 0, 1.0) + cup(24, 0, 1.0), 880, 705, 1.0) + table(880, 720, 240, 150, "#d8c8b8")
    return b


def washing_mirror():
    b = wall("#8a8460", "#7a7450", "#3a251c", 640) + g(rect(-60, -140, 120, 180, "#3a2a1c", 18) + rect(-48, -128, 96, 156, "#a8b4b8"), 1250, 480, 1.5) + basin_stand(1250, 760, 1.6)
    b += ivan(700, 905, 2.1, 1, "ill", coat="#e8e2d2", sit=True, seat="#5a2a2a", tilt=10, arm=[(50, 70), (100, 40)], arm2=[(30, 80), (60, 60)])
    b += footman(380, 905, 1.9, 1, arm=[(40, 70), (80, 80)]) + g(rect(-40, 0, 80, 40, "#f4f4f0", 4), 450, 700, 1.0)
    return b


def doctor_kneeling():
    b = sick_study() + sofa(700, 880, 700, "#4a3a3a")
    b += g(path("M-240 -60 L120 -60 L200 -50 L200 0 L-240 0 Z", "#7a6a58") + ell(-250, -50, 30, 20, "#d8c6b4"), 640, 780, 1.4) + doctor(500, 760, 1.4, 1, tilt=18, arm=[(30, 70), (60, 80)], arm2=[(0, 80), (20, 110)])
    b += praskovya(1330, 905, 1.95, -1, dress="#6a4a7a", arm=[(-30, 60), (-40, 20)], arm2=[(-10, 90), (-20, 110)]) + rect(1500, 160, 90, 520, "#3a2a1c", 0, op(.0))
    return b


def famous_doctor_leaves():
    b = wall("#5a4a44", "#4c3c36", "#2a1e1a", 640) + rect(1000, 200, 260, 460, "#2a1e1a") + rect(1010, 210, 240, 450, "#d8b878") + glow(1130, 430, 300, "#ffe2a0", .4) + rug(560, 840, 640, "#3a2630")
    b += g(doctor(0, 0, 1, 1, famous=True, coat="#3a3028", tilt=0), 520, 905, 2.0) + praskovya(900, 905, 1.95, 1, dress="#16121a", tilt=10, arm=[(40, 40), (80, 20)], arm2=[(10, 90), (20, 110)])
    b += g(rect(-40, -20, 80, 40, "#efe6d0", 3) + rect(-40, -4, 80, 6, "#c89a46"), 820, 600, 1.0)
    b += g(rect(-160, 0, 320, 1, "none") + rect(1200, 120, 40, 0, "#fff"), 0, 0)
    b += g(pale(man, 0, 0, 1, -1, coat="#7a6a58", hair="#6e6252", style="short", beard=("#6a5a48", 26), wide=.74), 1380, 905, .8) + rect(1260, 160, 200, 520, "#2a1e1a", 0, op(.0))
    return b


def theatre_dress():
    b = sick_study() + sofa(560, 870, 640, "#4a3a3a") + g(path("M-240 -60 L100 -60 L180 -40 L180 0 L-240 0 Z", "#7a6a58") + ell(-250, -50, 30, 20, "#d8c6b4"), 450, 780, 1.4)
    b += praskovya(950, 905, 2.0, -1, dress="#8a2a4a", arm=[(-30, 60), (-50, 50)], arm2=[(-10, 90), (-20, 110)]) + lisa(1170, 905, 2.0, -1, dress="#e8b8c8", arm=[(-30, 70), (-40, 80)]) + suitor(1380, 905, 1.95, -1, arm=[(-30, 50), (-40, 30)])
    b += vasya(1540, 905, 2.0, -1, arm=[(-10, 70), (-20, 100)])
    return b


def silence_visitors():
    b = sick_study() + sofa(500, 870, 560, "#4a3a3a") + g(path("M-200 -60 L100 -60 L160 -40 L160 0 L-200 0 Z", "#7a6a58") + ell(-210, -50, 30, 20, "#d8c6b4"), 400, 780, 1.3)
    b += praskovya(780, 905, 1.8, -1, sit=True, seat="#6a4a5a", dress="#8a2a4a", arm=[(-20, 80), (-40, 70)]) + suitor(1000, 905, 1.8, -1, sit=True, seat="#4a2e1c", arm=[(-30, 80), (-50, 70)])
    b += lisa(1260, 905, 1.9, -1, dress="#e8b8c8", arm=[(-30, 60), (-40, 30)]) + vasya(1450, 905, 1.9, -1, arm=[(-10, 70), (-20, 100)])
    b += rect(0, 0, W, H, "#0a0818", 0, op(.15))
    return b


def weeping_wall():
    b = wall("#3a3a44", "#303038", "#201a1a", 640) + rug(760, 830, 700, "#2a1a24") + sofa(640, 880, 720, "#3a3036") + candle(1260, 640, 1.5) + glow(1260, 560, 500, "#ffc873", .28)
    b += g(path("M-260 -20 C-240 -90 -160 -130 -60 -126 L200 -100 L240 -30 L200 0 L-260 0 Z", "#6e6252") + ell(-270, -80, 38, 30, "#6e6252") + path("M-300 -60 l0 -40", "none", "#d8c6b4", 14), 560, 770, 1.35)
    b += rect(1320, 240, 240, 400, "#161018") + g(gerasim(0, 0, 1, 1, tilt=0), 1470, 640, 1.3) + rect(0, 0, W, H, "#0a0818", 0, op(.22))
    return b


def memories_downhill():
    b = vgrad(0, 0, 820, H, "#f6e8b8", "#e8c878") + vgrad(780, 0, 820, H, "#6a6e78", "#2a2c36")
    b += rect(0, 700, 800, 200, "#9ab060") + "".join(circ(100 + i * 110, 760 + (i % 3) * 30, 12, c) for i, c in enumerate(("#e8a0c0", "#f4d870", "#f0f0e8", "#c8404c", "#f4d870", "#e8a0c0", "#f0f0e8")))
    b += tree(180, 720, 300, seed=71) + child_boy(520, 800, 3.4, 1, arm=[(20, 60), (40, 90)]) + woman(300, 900, 2.0, 1, dress="#5a6a5a", hair="#8a8a86", style="scarf") + circ(660, 820, 30, "#c8503c")
    b += path("M800 560 L1600 700 L1600 900 L800 900 Z", "#2a2c36") + "".join(path(f"M{800 + i * 110} {560 + i * 18} L{1600} {700 + i * 24} L1600 {720 + i * 24} L{800 + i * 110} {600 + i * 18} Z", "#3a3c48" if i % 2 else "#4a4c58") for i in range(6))
    b += g(pale(man, 0, 0, 1, 1, coat="#34343f", hair="#6e6252", style="short", beard=("#6a5a48", 26), wide=.8, tilt=6), 1180, 700, 1.4) + path("M810 450 C1000 420 1200 470 1600 540", "none", "#8a8a96", 3, op(.4))
    b += rect(780, 0, 6, H, GOLD, 0, op(.8))
    return b


def sofa_back():
    b = wall("#3e3a36", "#34302c", "#2a1e1a", 560) + vgrad(0, 0, W, H, "#3a3430", "#201a18")
    b += rect(0, 120, W, 780, "#4a2e30") + "".join(circ(120 + (i % 5) * 330, 250 + (i // 5) * 280, 15, "#3a2024") for i in range(10))
    b += "".join(path(f"M0 {240 + k * 62} Q400 {210 + k * 62} 800 {246 + k * 62} T1600 {240 + k * 62}", "none", "#2a1a1c", 8, op(.6)) for k in range(10)) + glow(1200, 300, 600, "#ffc873", .2)
    b += g(path("M-260 -20 C-240 -90 -160 -130 -60 -126 L200 -100 L240 -30 L200 0 L-260 0 Z", "#6e6252") + ell(-270, -80, 40, 32, "#6e6252") + circ(-300, -88, 22, "#d8c6b4"), 760, 870, 2.0)
    return b


def falling_stone():
    b = vgrad(0, 0, W, H, "#0e0c14", "#050408") + rect(540, 0, 520, H, "#0a0810") + ell(800, 90, 150, 60, "#e8dcb0", op(.9)) + glow(800, 90, 300, "#f6ecc0", .35)
    r = R(81)
    b += "".join(line(700 + i * 4 + r.uniform(-30, 30), 150 + r.uniform(0, 500), 700 + i * 4 + r.uniform(-30, 30), 280 + r.uniform(0, 600), "#8a8a96", 2, op(f"{r.uniform(.1, .35):.2f}")) for i in range(26))
    b += path("M780 400 C760 480 770 560 790 700", "none", "#a8a8b4", 3, op(.25)) + g(path("M-34 0 C-44 -30 -18 -52 8 -46 C32 -42 44 -20 30 0 C20 14 -20 14 -34 0 Z", "#8a8a8e") + path("M-14 -28 q10 -14 24 -10", "none", "#c8c8cc", 5, op(.6)), 790, 760, 2.0)
    b += "".join(line(760 + i * 14, 640 + i * 12, 760 + i * 14, 740 + i * 12, "#6a6a76", 3, op(.5)) for i in range(4))
    return b


def wife_daughter_gaze():
    b = sick_study() + sofa(560, 880, 700, "#4a3a3a") + g(path("M-240 -40 L120 -40 L180 -30 L180 0 L-240 0 Z", "#7a6a58") + ell(-250, -30, 30, 20, "#d8c6b4"), 460, 790, 1.4)
    b += rect(1160, 160, 220, 500, "#2a1e1a") + vgrad(1180, 180, 180, 460, "#e8eef4", "#c8d4e0")
    b += praskovya(1000, 905, 2.0, -1, dress="#5a3a52", arm=[(-30, 60), (-60, 30)], arm2=[(-10, 90), (-20, 110)]) + lisa(1300, 905, 1.95, -1, dress="#a84a5c", arm=[(-30, 70), (-40, 90)], arm2=[(-10, 80), (-20, 100)])
    b += rect(0, 0, W, H, "#0a0818", 0, op(.12))
    return b


def gerasim_face_night():
    b = wall("#2e2c34", "#26242c", "#1a1416", 640) + glow(520, 480, 760, "#ffc873", .38) + rug(700, 840, 640, "#2a1a24") + chair_simple(560, 905, 2.2)
    b += gerasim(560, 905, 3.0, 1, sit=True, tilt=26, arm=[(60, 80), (100, 40)], arm2=[(40, 80), (80, 50)]) + candle(1000, 700, 1.8)
    b += rect(1180, 180, 340, 280, "#0a0810") + g(ell(0, 0, 40, 14, "#e8dcc0") + circ(-14, 0, 9, "#14121a") + circ(14, 0, 9, "#14121a") + circ(-12, -2, 3, "#fff") + circ(16, -2, 3, "#fff"), 1280, 320, 1.6) + g(ell(0, 0, 40, 14, "#e8dcc0") + circ(-14, 0, 9, "#14121a") + circ(14, 0, 9, "#14121a") + circ(-12, -2, 3, "#fff") + circ(16, -2, 3, "#fff"), 1420, 320, 1.6)
    b += rect(0, 0, W, H, "#0a0818", 0, op(.15))
    return b


def priest_communion():
    b = wall("#3a3a44", "#303038", "#201a1a", 640) + icon_corner(1380, 470, 1.9) + glow(700, 540, 700, "#ffc873", .3) + sofa(560, 880, 660, "#3a3036")
    b += g(path("M-240 -40 L120 -40 L180 -30 L180 0 L-240 0 Z", "#7a6a58") + ell(-250, -30, 30, 20, "#d8c6b4"), 460, 790, 1.4)
    b += priest(1000, 905, 2.0, -1, coat="#d8c8a0", arm=[(-50, 70), (-100, 60)], arm2=[(-20, 90), (-60, 80)]) + g(path("M-20 -50 L20 -50 L14 -10 L-14 -10 Z", GOLD) + rect(-4, -10, 8, 20, GOLD) + ell(0, 14, 22, 6, GOLD), 880, 700, 1.2)
    b += praskovya(1250, 905, 1.9, -1, dress="#16121a", arm=[(-20, 70), (-30, 40)]) + candle(1180, 700, 1.2) 
    b += rect(0, 0, W, H, "#0a0818", 0, op(.12))
    return b


def closed_doors():
    b = wall("#3a3238", "#30282e", "#1c1416", 700) + vgrad(0, 700, W, 200, "#2a1e22", "#120c0e")
    for i, (x, w, h) in enumerate(((120, 380, 560), (640, 300, 460), (1080, 220, 360))):
        b += rect(x, 700 - h, w, h, "#2a1c1e") + rect(x + 14, 714 - h, w - 28, h - 28, "#3c2a2c") + rect(x + w * .62, 700 - h * .48, 14, 30, GOLD, 4) + rect(x + 6, 706 - h, w - 12, 4, "#1a1012")
    b += rect(150, 160, 320, 4, "#ffc873", 0, op(.0)) + path("M240 700 L300 700 L300 712 L240 712 Z", "#ffc873") + glow(270, 704, 300, "#ffc873", .3)
    b += "".join(path(f"M{440 + i * 22} {330 + i * 60} q22 {20 + i * 6} 0 {50 + i * 8}", "none", "#e8dcc0", 4, op(f"{.5 - i * .1:.2f}")) for i in range(3))
    b += rect(1360, 380, 200, 330, "#2a1c1e") + glow(1460, 520, 360, "#ffc873", .3) + table(1460, 690, 240, 150, "#d8c8b8") + lamp(1460, 690, .8, "#c8603c", halo=False)
    b += praskovya(1580, 905, 1.5, -1, sit=True, seat="#5a2a3a", dress="#16121a", tilt=14, arm=[(-30, 70), (-40, 60)]) + lisa(1360, 905, 1.55, -1, sit=True, seat="#5a2a3a", dress="#a84a5c", tilt=10, arm=[(-20, 60), (-30, 50)])
    b += rect(0, 0, W, H, "#0a0818", 0, op(.14))
    return b


def son_kisses_hand():
    b = wall("#3a3a44", "#303038", "#201a1a", 620) + window(1200, 100, 260, 380, ("#3a4468", "#8a90b0"), rain=False, seed=281, curtain="#3a2a3a", garden=False) + candle(500, 640, 1.4)
    b += bed(560, 860, 2.3, quilt="#5a5a68", sheet="#d8d4e4") + g(ell(0, 0, 44, 34, "#d8c6b4") + path("M-40 -6 C-30 -40 30 -44 44 -8 C20 -20 -12 -16 -26 10 Z", "#6e6252"), 330, 500, 1.55)
    b += vasya(980, 905, 2.5, -1, tilt=20, arm=[(-40, 100), (-90, 60)], arm2=[(-20, 100), (-70, 80)]) + praskovya(1290, 905, 2.0, -1, dress="#16121a", tilt=-10, arm=[(-20, 70), (-30, 30)], arm2=[(-10, 90), (-10, 80)])
    b += rect(0, 0, W, H, "#0a0818", 0, op(.1))
    return b


def light_scene():
    b = vgrad(0, 0, W, H, "#1a1822", "#0a0810") + path("M800 450 L-200 -100 L-200 1000 Z", "#fff6d8", e=op(.0)) + circ(800, 450, 130, "#fff6d8")
    for k in range(26):
        a = k * math.pi * 2 / 26
        b += path(f"M800 450 L{800 + 1500 * math.cos(a - .04):.0f} {450 + 1500 * math.sin(a - .04):.0f} L{800 + 1500 * math.cos(a + .04):.0f} {450 + 1500 * math.sin(a + .04):.0f} Z", "#fff0c0", e=op(.1 if k % 2 else .06))
    b += glow(800, 450, 760, "#fff6d8", .65) + circ(800, 450, 80, "#ffffff") + glow(800, 450, 220, "#ffffff", .9)
    b += path("M0 900 L0 700 C200 760 400 820 600 850 C700 860 760 870 800 870 C840 870 900 860 1000 850 C1200 820 1400 760 1600 700 L1600 900 Z", "#0a0810", e=op(.9))
    return b


def small_bedroom(dark=False):
    b = wall("#4a4a44", "#3e3e38", "#2a1e1a", 640) + rug(760, 830, 700, "#3a2630") + bed(560, 800, 2.3, quilt="#4a3a5a", sheet="#d8d4e4") + table(1300, 640, 280, 170, "#2a2228")
    b += rect(1080, 120, 18, 300, "#2a1e1a", 0, op(.0)) + g(rect(-6, -70, 12, 70, "#8a6a30") + path("M-40 -70 L40 -70 L24 -150 L-24 -150 Z", "#d8c8a0", e=op(.0)), 0, 0)
    return b


def night_caecum():
    b = small_bedroom() + candle(1300, 650, 1.7) + glow(1300, 560, 700, "#ffc873", .35) + g(rect(-50, -14, 100, 14, "#6a2a2a", 3) + rect(-48, -26, 96, 12, "#e8dcc0", 2), 1330, 650, 1.0)
    b += g(path("M-120 -16 C-100 -80 20 -90 90 -60 L200 -40 L210 -10 L-120 0 Z", "#7a6a58", e=op(.0)), 0, 0)
    b += g(ell(0, 0, 52, 38, "#d8c6b4") + path("M-50 -6 C-40 -50 40 -56 54 -10 C30 -28 -20 -22 -38 12 Z", "#6e6252") + path("M-30 18 q20 22 50 4", "none", "#6a5a48", 20), 460, 560, 1.6)
    b += rect(60, 700, 520, 24, "#d8cfd8", 12, op(.0)) + g(rect(-50, -8, 100, 70, "#6a2a2a", 3, 'transform="rotate(-14)"') + rect(-46, -8, 90, 66, "#e8dcc0", 2, 'transform="rotate(-14)"'), 700, 560, 1.0)
    b += g(path("M0 0 q30 -20 60 0 q30 20 60 0", "none", "#c8a050", 6, op(.4)), 120, 160, 2.0) + g(path("M0 0 q10 -20 20 0 M10 -20 l0 -30 M20 -50 l14 -4", "none", "#c8a050", 4, op(.5)), 1180, 220, 1.6)
    return b


def dark_candle_fall():
    b = small_bedroom() + rect(0, 0, W, H, "#050410", 0, op(.55)) + path("M1180 900 L1260 900 L1260 920 L1180 920 Z", "#ffc873", e=op(.0))
    b += g(rect(-120, -110, 240, 24, "#2a2228", 6, 'transform="rotate(-80)"') + rect(-100, -86, 16, 100, "#2a2228", 0, 'transform="rotate(-80)"'), 1110, 880, 1.2) + g(rect(-6, -40, 12, 44, "#f4efe2", 0, 'transform="rotate(-90)"') + ell(0, 4, 22, 6, "#b58a42"), 930, 870, 1.2)
    b += g(path("M0 0 C14 -20 8 -30 0 -32 C-8 -30 -12 -18 0 0 Z", "#ffd04a"), 1000, 856, 1.2) + glow(960, 860, 240, "#ffc873", .35)
    b += g(ell(0, 0, 52, 38, "#d8c6b4") + path("M-50 -6 C-40 -50 40 -56 54 -10 C30 -28 -20 -22 -38 12 Z", "#6e6252"), 520, 500, 1.6) + g(path("M-60 40 C-80 120 -60 160 0 170 L140 150 L120 40 Z", "#7a6a58"), 520, 520, 1.0)
    b += rect(1440, 180, 160, 520, "#0a0810") + path("M1440 700 L1600 700 L1600 900 L1440 900 Z", "#ffc873", e=op(.0)) + rect(1440, 700, 160, 6, "#ffc873", 0, op(.7)) + glow(1520, 720, 260, "#ffc873", .3)
    b += praskovya(1560, 905, 1.7, -1, dress="#5a3a52", arm=[(-40, 70), (-70, 60)]) + candle(1450, 700, 1.0)
    return b


def write_if_changed(path_, text):
    """Keeps the modification time of an unchanged file, so that render.py does not shoot it again."""
    if os.path.exists(path_) and open(path_).read() == text:
        return
    open(path_, "w").write(text)


def silhouette(fn, *a, **k):
    old = (artlib.SKIN, artlib.SKIN2)
    artlib.SKIN, artlib.SKIN2 = "#0c0a12", "#0c0a12"
    try:
        return fn(*a, **k)
    finally:
        artlib.SKIN, artlib.SKIN2 = old


# ---------------------------------------------------------------- covers (3000x3000)
def cover(lang="en"):
    S = 3000
    b = f'<rect width="{S}" height="{S}" fill="#0a0810"/>' + vgrad(0, 0, S, S, "#161a2e", "#2a2236", "#0a0810")
    r = R(401)
    b += "".join(circ(r.uniform(0, S), r.uniform(0, 1300), r.uniform(2, 4), "#f4e8d8", op(f"{r.uniform(.2, .7):.2f}")) for _ in range(50))
    # the doorway of light at the end of a dark corridor
    b += path("M0 3000 L0 900 L1000 1200 L1000 2300 Z", "#0e0c16") + path("M3000 3000 L3000 900 L2000 1200 L2000 2300 Z", "#0e0c16") + path("M0 3000 L1000 2300 L2000 2300 L3000 3000 Z", "#16121c")
    b += path("M0 900 L1000 1200 L2000 1200 L3000 900 L3000 0 L0 0 Z", "#0a0810", e=op(.0))
    b += rect(1000, 1200, 1000, 1100, "#fff6d8") + glow(1500, 1750, 1500, "#fff0c0", .55) + glow(1500, 1750, 600, "#ffffff", .7)
    for k in range(16):
        a = k * math.pi * 2 / 16
        b += path(f"M1500 1750 L{1500 + 2600 * math.cos(a - .05):.0f} {1750 + 2600 * math.sin(a - .05):.0f} L{1500 + 2600 * math.cos(a + .05):.0f} {1750 + 2600 * math.sin(a + .05):.0f} Z", "#fff0c0", e=op(.06))
    b += path("M1000 2300 L2000 2300 L2300 3000 L700 3000 Z", "#e8dcc0", e=op(.25))
    b += silhouette(man, 1500, 2780, 3.6, 1, coat="#0c0a12", trousers="#0c0a12", hair="#0c0a12", style="short", shirt="#0c0a12", tilt=0, arm=[(20, 70), (30, 120)], arm2=[(0, 70), (8, 118)])
    b += path("M1500 2780 L1400 3000 L1600 3000 Z", "#e8dcc0", e=op(.0))
    if lang == "ru":
        a, t, sub = "ЛЕВ ТОЛСТОЙ", [("Смерть", 360), ("Ивана Ильича", 300)], ["ПОВЕСТЬ · 1886"]
    else:
        a, t, sub = "LEO TOLSTOY", [("The Death of", 280), ("Ivan Ilyich", 360)], ["A NOVELLA · 1886"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="250" font-size="100" letter-spacing="30" fill="{GOLD}">{a}</text>'
    y = 520
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y + 130 + k * 120}" font-size="78" letter-spacing="14" fill="#3a2c18" opacity=".9">{w}</text>'
    return svg(b + txt + "</g>", S, S, False)


NAMES = {"01_law_courts": law_courts, "02_hall_coffin_lid": hall_coffin_lid, "03_room_of_the_dead": room_of_the_dead, "04_coffin_candles": coffin_candles, "05_pink_drawing_room": pink_drawing_room,
         "06_widow_pension": widow_pension, "07_dining_room_clock": dining_room_clock, "08_privy_councillor": privy_councillor, "09_young_departs": young_departs,
         "10_examining_magistrate": examining_magistrate, "11_courtship_dance": courtship_dance, "12_marriage_quarrel": marriage_quarrel, "13_prosecutor_court": prosecutor_court,
         "14_estranged_table": estranged_table, "15_terrace_sleepless": terrace_sleepless, "16_railway_carriage": railway_carriage, "17_return_country": return_country,
         "18_curtains_ladder": curtains_ladder, "19_finished_flat": finished_flat, "20_court_day": court_day, "21_evening_party": evening_party, "22_soup_quarrel": soup_quarrel,
         "23_famous_doctor": famous_doctor, "24_sleigh_home": sleigh_home, "25_medicine_night": medicine_night, "26_icon_pills": icon_pills, "27_wife_to_guests": wife_to_guests,
         "28_whist_slam": whist_slam, "29_mirror": mirror_scene, "30_night_caecum": night_caecum, "31_dark_candle_fall": dark_candle_fall, "32_childhood_vanya": childhood_vanya,
         "33_court_pain": court_pain, "34_curtain_drawing_room": curtain_drawing_room, "35_sickroom_night": sickroom_night, "36_gerasim_enters": gerasim_enters, "37_legs_raised": legs_raised,
         "38_gerasim_night": gerasim_night, "39_footman_morning": footman_morning, "40_washing_mirror": washing_mirror, "41_doctor_kneeling": doctor_kneeling,
         "42_famous_doctor_leaves": famous_doctor_leaves, "43_theatre_dress": theatre_dress, "44_silence_visitors": silence_visitors, "45_weeping_wall": weeping_wall,
         "46_memories_downhill": memories_downhill, "47_sofa_back": sofa_back, "48_falling_stone": falling_stone, "49_wife_daughter_gaze": wife_daughter_gaze,
         "50_gerasim_face_night": gerasim_face_night, "51_priest_communion": priest_communion, "52_closed_doors": closed_doors, "53_son_kisses_hand": son_kisses_hand, "54_light": light_scene}
if __name__ == "__main__":
    import sys
    os.makedirs("art", exist_ok=True)
    for n, fn in NAMES.items():
        if len(sys.argv) > 1 and n not in sys.argv[1:]:
            continue
        artlib._ids[0] = 0
        write_if_changed(f"art/{n}.svg", svg(fn()))
    if len(sys.argv) == 1 or "covers" in sys.argv:
        artlib._ids[0] = 0
        write_if_changed("art/cover.svg", cover("en"))
        artlib._ids[0] = 0
        write_if_changed("art/cover_ru.svg", cover("ru"))
    print(len(NAMES), "pictures + covers")

#!/usr/bin/env python3
"""The illustrations of Family Happiness: art/*.svg (1600x900) and the two covers (3000x3000). Flat colour figures, the same people look the same everywhere
(built from the drawing helpers in artlib.py): Masha, the narrator: brown hair in a bun, black in the first winter, light dresses afterwards; Sergei Mikhailych: tall, brown hair,
dark side-whiskers, a dark frock coat; Katya, the old governess: grey bun, a dark dress, broad; little Sonya; old Grigory; Tatyana Semyonovna, his mother, in grey with a cap.
Run in this folder: it writes art/*.svg (render.py makes the PNGs). python make_art.py [name ...] draws only those."""
import math, os
import artlib
from artlib import *

# ---------------------------------------------------------------- the people
BLACK = "#26222c"


def masha(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#ebe3d2")
    return woman(x, y, s * .98, flip, hair="#6a4228", style="bun", **k)


def sergei(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3a3a4c")
    return man(x, y, s * 1.02, flip, hair="#5a3a24", style="short", beard=("#4a3020", 16), wide=1.06, tall=1.03, **k)


def katya(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#5a4a5c")
    return woman(x, y, s * .94, flip, hair="#bcb8b4", style="bun", wide=1.32, **k)


def sonya(x, y, s=1.0, flip=1, col="#2a2630", **k):
    return child(x, y, s * 1.15, flip, col, "#c8a060", **k)


def grigory(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#4c4a3c")
    return man(x, y, s * .93, flip, hair="#d0ccc2", style="short", beard=("#d0ccc2", 26), wide=.92, **k)


def tatyana(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#3a3644")
    return woman(x, y, s * .92, flip, hair="#dcd8d2", style="bun", wide=1.4, tilt=3, collar="#f2eee4", **k)


def servant(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#5a5a64")
    return man(x, y, s, flip, hair="#7a5a38", style="short", wide=.88, **k)


def maid(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#8a8aa2")
    return woman(x, y, s * .96, flip, hair="#7a5a34", style="scarf", **k)


def lady(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#8a2c4a")
    return woman(x, y, s * 1.0, flip, hair="#2a1e18", style="bun", wide=1.12, **k)


def marquis(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#c8c0a8")
    return man(x, y, s, flip, hair="#1c1410", style="short", moust="#1c1410", beard=("#1c1410", 18), wide=.9, tall=1.04, **k)


def frenchman(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#5a6a8a")
    return man(x, y, s, flip, hair="#8a6a3a", style="short", moust="#8a6a3a", wide=.85, **k)


def priest(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#d8c070")
    return man(x, y, s * .96, flip, hair="#cfcac0", style="long", beard=("#cfcac0", 40), wide=1.15, **k)


# ---------------------------------------------------------------- things
def chair(x, y, s=1.0, col="#4a2e1c", flip=1):
    return g(rect(-40, -90, 80, 14, col, 5) + rect(-38, -76, 10, 76, col) + rect(28, -76, 10, 76, col) + rect(-42, -200, 12, 118, col, 5), x, y, s, flip)


def sofa(x, y, w=380, col="#5a2e34", flip=1):
    return g(rect(-w / 2, -150, w, 120, col, 22) + rect(-w / 2 - 22, -118, 52, 118, col, 18) + rect(w / 2 - 30, -118, 52, 118, col, 18) + rect(-w / 2 + 20, -60, w - 40, 56, "#6e3a40", 14), x, y, 1, flip)


def bed(x, y, s=1.0, quilt="#6a2c34", sheet="#e6dfcf", flip=1):
    return g(rect(-180, -120, 360, 34, "#4a2e1c", 6) + rect(-190, -190, 16, 190, "#4a2e1c") + rect(174, -150, 16, 150, "#4a2e1c") + rect(-170, -150, 340, 70, sheet, 14)
             + path("M-60 -140 C-20 -170 140 -170 170 -140 L170 -86 L-60 -86 Z", quilt) + ell(-120, -154, 52, 20, "#f4efe2"), x, y, s, flip)


def room(col="#8a8460", stripe="#7c7656", lit=False, night=False, win=True, seed=1, rugcol="#5a2a3c", curtain="#6a3040", frames=True, winx=1090):
    b = wall(col, stripe, "#3a251c", 640)
    if win:
        b += window(winx, 100, 300, 360, ("#0e1230", "#2a2c58") if night else ("#aebcc8", "#dce0dc"), rain=False, seed=seed, curtain=curtain, garden=not night)
    if frames:
        b += frame(160, 150, 210, 160, "#5a4a60") + frame(430, 170, 150, 120, "#4a5a50")
    b += rug(760, 830, 700, rugcol)
    if lit:
        b += glow(800, 420, 620, "#ffc873", .35)
    return b


def starsky(seed, n=70, h=520, top="#0d1030", bot="#2a2c58"):
    r = R(seed)
    return vgrad(0, 0, W, h, top, bot) + "".join(circ(r.uniform(0, W), r.uniform(0, h - 60), r.uniform(1.2, 3), "#f4efe0", op(f"{r.uniform(.4, 1):.2f}")) for _ in range(n))


def moon(x, y, r=60, col="#f6ecc8"):
    return glow(x, y, r * 5, col, .35) + circ(x, y, r, col)


def sky(kind, h=560):
    cols = {"day": ("#86c0ea", "#e4f0f0"), "dusk": ("#6a78b0", "#e8a870", "#f6d890"), "grey": ("#8a929a", "#c8ccd0"), "snow": ("#9aa4b0", "#d8dce0"),
            "dawn": ("#7a88c0", "#f0a8a0", "#fbe0a0"), "evening": ("#5a78b8", "#e8c490", "#fbe6b0"), "storm": ("#4a525e", "#8a929a", "#c0c4c4"), "warm": ("#a8d0e8", "#f8ecc8")}
    if kind == "night":
        return starsky(7, 90, h)
    return vgrad(0, 0, W, h, *cols[kind])


def birch(x, base, h, leaf=("#6a8a3c", "#7a9a48", "#5a7a34"), seed=1, bare=False):
    r = R(seed)
    b = path(f"M{x-9} {base} L{x-5} {base-h} L{x+6} {base-h} L{x+10} {base} Z", "#e8e4d8") + "".join(rect(x - 8, base - h * k, 14, 5, "#2a2620") for k in (.15, .3, .5, .7, .85))
    if not bare:
        for _ in range(16):
            b += ell(x + r.uniform(-.14, .14) * h, base - h * .8 + r.uniform(-.2, .12) * h, r.uniform(.05, .1) * h, r.uniform(.04, .08) * h, r.choice(leaf))
    return b


def lilac(x, base, s=1.0, col=("#9a6ab8", "#b88ad0", "#8a5aa8"), seed=1):
    r = R(seed)
    b = ""
    for _ in range(22):
        b += ell(x + r.uniform(-90, 90) * s, base - r.uniform(40, 170) * s, r.uniform(26, 50) * s, r.uniform(22, 40) * s, r.choice(["#3c5a34", "#4a6a3a", "#34502c"]))
    for _ in range(26):
        b += ell(x + r.uniform(-90, 90) * s, base - r.uniform(70, 190) * s, 12 * s, 20 * s, r.choice(col), op(.95))
    return b


def snow_ground(y, seed=3):
    r = R(seed)
    b = vgrad(0, y, W, H - y, "#f0f2f6", "#c8d0dc")
    for _ in range(24):
        b += ell(r.uniform(0, W), r.uniform(y + 10, H - 10), r.uniform(60, 200), r.uniform(10, 26), "#ffffff", op(.7))
    return b


def snowfall(seed, n=120):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, H), r.uniform(1.5, 4), "#ffffff", op(f"{r.uniform(.4, .9):.2f}")) for _ in range(n))


def lawn(y, seed=2, cols=("#7a9a4a", "#4a6a30"), flowers=False):
    b = vgrad(0, y, W, H - y, *cols) + tufts(seed, y + 40, H - 20, 40, "#a8c060")
    if flowers:
        r = R(seed + 5)
        b += "".join(circ(r.uniform(0, W), r.uniform(y + 30, H - 20), 5, r.choice(["#f4f0e0", "#f0d860", "#e090b0"])) for _ in range(40))
    return b


def estate(x, y, s=1.0, snow=False, lit=False, columns=True, wall_="#e4d8b8", roof="#6a4a3a"):
    """The long old manor house with a porch, feet at y."""
    b = rect(-300, -190, 600, 190, wall_) + path("M-330 -188 L-240 -270 L240 -270 L330 -188 Z", roof)
    if snow:
        b += path("M-330 -188 L-240 -270 L240 -270 L330 -188 L300 -188 L228 -258 L-228 -258 L-300 -188 Z", "#f4f6fa")
    for dx in (-250, -170, -90, 90, 170, 250):
        b += rect(dx - 20, -150, 40, 70, "#ffcf7e" if lit else "#4a5266") + line(dx, -150, dx, -80, wall_, 4) + rect(dx - 24, -80, 48, 6, "#c8c0a8")
    b += rect(-60, -190, 120, 190, "#d8ccb0")
    if columns:
        b += "".join(rect(cx - 9, -180, 18, 180, "#f4eee0") for cx in (-52, -18, 18, 52)) + path("M-72 -180 L0 -230 L72 -180 Z", "#f4eee0")
    b += rect(-26, -90, 52, 90, "#4a3024") + rect(-80, -8, 160, 8, "#cfc7b4")
    return g(b, x, y, s)


def peasant_hut(x, y, s=1.0, lit=False, snow=False):
    b = rect(-130, -110, 260, 110, "#8a6a44") + path("M-160 -108 L0 -190 L160 -108 Z", "#b89a50") + rect(-26, -88, 52, 56, "#ffc873" if lit else "#3a3a46") + line(0, -88, 0, -32, "#5a3a24", 4) + line(-26, -60, 26, -60, "#5a3a24", 4)
    b += rect(-92, -20, 60, 20, "#6a4a2c") + rect(60, -80, 36, 80, "#5a3a24")
    if snow:
        b += path("M-160 -108 L0 -190 L160 -108 L130 -108 L0 -176 L-130 -108 Z", "#f4f6fa")
    return g(b, x, y, s)


def samovar_set(x, y, w=600):
    return table(x, y, w, 170, "#f4efe2") + samovar(x - w * .25, y + 4, 1.05) + cup(x + 30, y + 4) + cup(x + 120, y + 10) + plate(x + w * .2, y + 2)


def piano_up(x, y, s=1.0, flip=1):
    return piano(x, y, s)


def paper_sheet(x, y, w=120, h=150, col="#f1ead6"):
    return g(rect(-w / 2, -h / 2, w, h, col, 2) + "".join(line(-w / 2 + 14, -h / 2 + 22 + i * 20, w / 2 - 14, -h / 2 + 22 + i * 20, "#8a7a68", 2) for i in range(max(1, int(h / 24) - 1))), x, y)


def candle_pair(x, y):
    return candle(x, y, 1.1) + candle(x + 90, y, 1.1)


def pier_glass(x, y, s=1.0):
    return g(rect(-60, -320, 120, 320, "#5a3a24", 8) + rect(-48, -308, 96, 296, "#a8b8c0") + path("M-48 -308 L48 -240 L48 -300 L-30 -308 Z", "#d8e4e8", e=op(.5)), x, y, s)


def tray_cups(x, y):
    return cup(x, y, .9) + cup(x + 50, y + 4, .9)


def hat_cap(x, y):
    return ell(x, y, 40, 8, "#6a5a48") + ell(x, y - 8, 28, 12, "#7a6a54")


def curtains(x, w, col="#6a3040"):
    return path(f"M{x} 0 L{x+60} 0 C{x+50} 180 {x+30} 300 {x+60} 520 L{x} 520 Z", col) + path(f"M{x+w} 0 L{x+w-60} 0 C{x+w-50} 180 {x+w-30} 300 {x+w-60} 520 L{x+w} 520 Z", col)


# ================================================================ PART ONE
def winter_house():
    b = sky("snow", 520) + hill(500, "#cfd6e0", 11, 12) + snow_ground(540)
    b += "".join(birch(x, y, h, bare=True, seed=i) for i, (x, y, h) in enumerate(((120, 700, 330), (260, 660, 280), (1480, 700, 340), (1360, 650, 260))))
    b += estate(800, 730, 1.75, snow=True) + rect(1202, 462, 70, 122, "#ffcf7e") + glow(1237, 520, 150, "#ffc873", .5)
    b += ell(560, 726, 300, 54, "#f8fafc") + ell(1000, 730, 420, 50, "#f8fafc") + ell(800, 760, 700, 40, "#e8ecf2")
    b += path("M800 900 C760 820 780 780 800 745", "none", "#c8ced8", 40) + masha(470, 880, .9, 1, dress=BLACK, tilt=8, arm=[(10, 60), (20, 80)]) + snowfall(3, 150)
    return b


def masha_alone_room():
    b = room("#6a645a", "#5c564c", seed=2, rugcol="#3a2a34", curtain="#4a3a44", frames=False, winx=1000) + rect(0, 0, W, H, "#0a0a14", 0, op(.18))
    b += piano(280, 800, 1.1) + rect(180, 520, 220, 18, "#26222c")
    b += masha(1020, 880, 1.65, -1, sit=True, dress=BLACK, seat="#4a2e1c", tilt=10, arm=[(20, 60), (10, 100)], arm2=[(10, 70), (0, 100)])
    b += katya(1320, 890, 1.55, 1, arm=[(30, 40), (70, 30)]) + sonya(660, 890, 2.1, 1, arm=[(10, 50), (20, 80)]) + g(circ(0, 0, 14, "#c8a060"), 780, 800, 1.0)
    return b


def sergei_arrives():
    b = sky("snow", 520) + hill(500, "#d0d8e0", 12, 14) + snow_ground(540) + estate(900, 700, 1.5, snow=True, columns=True)
    b += "".join(birch(x, y, h, bare=True, seed=i + 5) for i, (x, y, h) in enumerate(((120, 760, 360), (300, 700, 300))))
    b += ell(900, 704, 560, 40, "#f8fafc")
    b += g(rect(-120, -80, 240, 46, "#2a2a34", 12) + path("M-120 -80 Q-150 -130 -110 -140 L-60 -80 Z", "#2a2a34") + line(-100, -34, -130, 0, "#17121a", 8) + line(100, -34, 130, 0, "#17121a", 8) + line(120, -60, 260, -90, "#17121a", 6), 560, 840, 1.1) + horse(310, 850, .8, 1, col="#5a3a28")
    b += sergei(700, 860, 1.5, 1, coat="#5a4638", arm=[(20, 50), (60, 30)], arm2=[(10, 70), (20, 100)]) + katya(1090, 880, 1.4, -1, arm=[(-20, 60), (-40, 40)]) + masha(1200, 880, 1.4, -1, dress=BLACK, tilt=-4)
    return b + snowfall(8, 60)


def evening_tea():
    b = room("#8a8460", "#7c7656", lit=True, night=True, seed=3, rugcol="#5a2a3c") + glow(700, 500, 700, "#ffc873", .3)
    b += samovar_set(560, 640, 640) + katya(360, 880, 1.55, 1, sit=True, seat="#4a2e1c", arm=[(30, 50), (60, 60)]) + masha(740, 880, 1.5, -1, sit=True, dress=BLACK, seat="#4a2e1c", tilt=-4) + sonya(880, 890, 1.4, -1)
    b += sergei(1140, 890, 1.6, -1, arm=[(-30, 70), (-50, 60)], arm2=[(-10, 70), (-20, 100)], tilt=4) + g(line(0, 0, 40, -10, "#6a4a2a", 7) + circ(46, -14, 10, "#3a2a1c"), 1050, 600, 1.0) + grigory(1450, 890, 1.4, -1, arm=[(-20, 60), (-30, 60)])
    return b


def piano_adagio():
    b = room("#8a8460", "#7c7656", lit=False, night=True, seed=4, rugcol="#5a2a3c")
    b += piano(900, 760, 1.5) + candle_pair(790, 450) + glow(850, 400, 500, "#ffc873", .45)
    b += masha(640, 880, 1.6, 1, sit=True, dress=BLACK, seat="#4a2e1c", arm=[(40, 60), (110, 40)], arm2=[(30, 60), (100, 50)])
    b += sergei(1380, 890, 1.65, -1, arm=[(-10, 70), (-40, 60)], arm2=[(-10, 70), (-10, 100)])
    return b


def talk_by_the_lamp():
    b = room("#8a8460", "#7c7656", lit=True, night=True, seed=5, rugcol="#5a2a3c")
    b += table(800, 640, 420, 150, "#4a2e3c") + lamp(800, 640, 1.0, "#c8603c") + book_pile(700, 640)
    b += masha(540, 880, 1.6, 1, sit=True, dress=BLACK, seat="#4a2e1c", tilt=-4, arm=[(30, 50), (50, 70)]) + sergei(1080, 880, 1.6, -1, sit=True, seat="#4a2e1c", tilt=-6, arm=[(-30, 50), (-50, 60)])
    b += katya(1440, 890, 1.4, -1, arm=[(-20, 60), (-30, 70)])
    return b


def book_pile(x, y):
    return rect(x - 40, y - 20, 80, 20, "#6a3030", 2) + rect(x - 34, y - 38, 70, 18, "#3a4a6a", 2) + rect(x - 30, y - 54, 64, 16, "#6a5a2a", 2)


def hall_farewell():
    b = wall("#7a7050", "#6a6048", "#3a251c", 660) + rect(1180, 120, 260, 520, "#4a3024") + rect(1196, 136, 228, 488, "#5a3a2c") + circ(1410, 400, 10, GOLD)
    b += g(rect(-70, -260, 140, 260, "#5a3a24", 6) + rect(-58, -248, 116, 160, "#98a8b0"), 300, 660, 1.0) + glow(800, 380, 520, "#ffc873", .35)
    b += sergei(760, 900, 1.7, 1, coat="#5a4638", tilt=8, arm=[(40, 50), (80, 30)], arm2=[(20, 60), (60, 70)]) + masha(1050, 890, 1.6, -1, dress=BLACK, tilt=-4, arm=[(-10, 60), (-30, 60)]) + katya(1260, 890, 1.45, -1)
    b += grigory(480, 890, 1.45, 1, arm=[(20, 60), (50, 50)]) + candle(520, 560, 1.0)
    return b


def spring_garden():
    b = starsky(31, 80, 560, "#0e1634", "#2a3c68") + moon(1220, 160, 56) + hill(540, "#1c2a28", 33, 20) + lawn(560, 4, ("#2a4a3a", "#16281e"))
    b += "".join(birch(x, y, h, leaf=("#2c4a30", "#34583a", "#26402a"), seed=i) for i, (x, y, h) in enumerate(((100, 740, 420), (240, 700, 360), (1440, 720, 400), (1530, 700, 340)))) + lilac(1020, 760, 1.4, ("#7a6aa0", "#8a7ab0", "#6a5a90"), 4)
    b += ell(500, 800, 300, 40, "#4a6a9a", op(.55)) + ell(500, 796, 300, 40, "#7a9ac0", op(.2))
    b += masha(780, 880, 1.7, 1, dress="#d8d4e0", tilt=-6, arm=[(30, 60), (70, 40)], arm2=[(-20, 60), (-50, 40)]) + glow(780, 650, 360, "#aab8e0", .2)
    return b


def terrace_tea():
    b = sky("evening", 600) + hill(580, "#4a6a40", 41, 20) + rect(0, 560, W, 340, "#5a7a42") + vgrad(0, 640, W, 260, "#c8b890", "#8a7a5a")
    b += "".join(birch(x, y, h, seed=i) for i, (x, y, h) in enumerate(((110, 700, 440), (270, 680, 380), (1500, 700, 420)))) + lilac(1250, 680, 1.2, seed=7) + g(rect(-50, -70, 100, 70, "#7a5a34", 6) + rect(-30, -90, 60, 24, "#2a3a60"), 700, 780, 1.1)
    b += rect(0, 0, W, 90, "#e8e0d0") + "".join(path(f"M{x} 90 q40 40 80 0", "#d8d0c0") for x in range(0, W, 80)) + "".join(rect(x, 90, 16, 520, "#f4efe4") for x in (0, 560, 1160)) + rect(0, 590, W, 14, "#f4efe4")
    b += samovar_set(900, 740, 720) + katya(560, 890, 1.6, 1, sit=True, seat="#4a2e1c", arm=[(30, 50), (50, 80)]) + masha(1180, 890, 1.55, -1, sit=True, dress="#e8e0d0", seat="#4a2e1c", tilt=-4, arm=[(-20, 50), (-60, 50)])
    b += sergei(260, 880, .62, 1, coat="#5a4638")
    return b


def bat_dusk():
    b = sky("dusk", 640) + hill(600, "#3a4a3a", 42, 20) + rect(0, 580, W, 320, "#3c4a34") + vgrad(0, 660, W, 240, "#8a7a5a", "#4a3e2c") + lilac(200, 700, 1.3, seed=9)
    b += rect(0, 0, W, 70, "#d8d0c0") + "".join(rect(x, 70, 14, 540, "#d8d0c0") for x in (0, 760, 1500)) + rect(0, 590, W, 12, "#d8d0c0") + table(800, 700, 420, 150, "#e8e2d2") + samovar(760, 704, .9)
    b += katya(500, 890, 1.5, 1, sit=True, seat="#4a2e1c", arm=[(30, 50), (60, 70)]) + masha(1080, 890, 1.5, -1, sit=True, dress="#e0d8c8", seat="#4a2e1c", tilt=-6) + sergei(1350, 890, 1.6, -1, sit=True, seat="#4a2e1c", arm=[(-20, 60), (-40, 80)])
    b += g(path("M-40 0 q16 -26 40 -4 q24 -22 40 4 q-18 -8 -40 6 q-22 -14 -40 -6 Z", "#1c1c20"), 1000, 200, 1.4)
    return b


def nightingales():
    b = starsky(51, 120, 640, "#0a0e2c", "#2a3058") + moon(1300, 150, 50, "#f2ecd0") + hill(620, "#1a2a24", 52, 20) + rect(0, 600, W, 300, "#26382c") + vgrad(0, 700, W, 200, "#4a4034", "#1c1814")
    b += lilac(1450, 700, 1.5, ("#6a5a90", "#7a6aa0", "#5a4a80"), 11) + g(ell(0, 0, 20, 12, "#5a4228") + circ(18, -6, 8, "#5a4228") + path("M-20 0 L-40 8 L-18 4 Z", "#4a3220"), 1330, 470, 1.4) + line(1280, 480, 1480, 470, "#3a2a1c", 5)
    b += rect(0, 0, W, 60, "#2a2a34") + "".join(rect(x, 60, 14, 560, "#2a2a34") for x in (0, 1560)) + rect(0, 600, W, 12, "#2a2a34")
    b += sergei(560, 890, 1.65, 1, sit=True, seat="#3a2a1c", arm=[(30, 50), (50, 80)]) + masha(900, 890, 1.55, -1, sit=True, dress="#c8c8d4", seat="#3a2a1c", tilt=-6) + glow(740, 520, 460, "#9aa8d0", .15)
    return b


def summer_talks():
    b = sky("day", 520) + hill(500, "#6a8a50", 61, 20) + lawn(520, 6, ("#7aa04a", "#4a6a30"), True) + path("M0 760 C500 720 1000 740 1600 700 L1600 900 L0 900 Z", "#c8b88a")
    b += "".join(birch(x, 610 + (i % 3) * 20, 470, seed=i + 20) for i, x in enumerate((90, 250, 420, 1180, 1340, 1500)))
    b += sergei(700, 880, 1.65, 1, coat="#6a6a78", arm=[(40, 50), (90, 20)], arm2=[(10, 70), (30, 90)]) + masha(940, 880, 1.6, -1, dress="#f0e8d8", tilt=-4, arm=[(-30, 60), (-60, 70)]) + book_pile(1000, 880)
    return b


def simple_coquetry():
    b = room("#a49a78", "#948a68", lit=True, seed=7, rugcol="#6a2a3c", curtain="#a05a6a") + pier_glass(300, 840, 1.15)
    b += masha(780, 890, 1.65, -1, dress="#d8789a", tilt=-6, arm=[(30, 50), (50, 80)], arm2=[(10, 60), (30, 90)]) + katya(1060, 890, 1.55, -1, arm=[(-30, 50), (-80, 50)]) + path("M900 600 q40 -40 80 0 q-40 30 -80 0", "#e8a0b8")
    b += sergei(1400, 890, 1.6, -1, arm=[(-10, 60), (-20, 70)], arm2=[(0, 70), (-10, 100)], tilt=4)
    return b


def practising_music():
    b = room("#8a8460", "#7c7656", lit=True, seed=8, rugcol="#5a2a3c") + piano(560, 800, 1.6) + paper_sheet(520, 450, 100, 130)
    b += masha(420, 890, 1.65, 1, sit=True, dress="#e8e0d0", seat="#4a2e1c", arm=[(40, 50), (100, 30)], arm2=[(30, 60), (95, 40)]) + katya(1150, 890, 1.6, -1, sit=True, seat="#4a2e1c", tilt=10, arm=[(-10, 20), (-20, -10)], arm2=[(0, 20), (-10, -20)])
    b += path("M990 420 q10 -20 24 -10", "none", "#fff", 8) + path("M1140 410 q14 -18 28 -6", "none", "#fff", 8)
    return b


def masha_bed_night():
    b = wall("#6a6458", "#5c564a", "#3a251c", 660) + rect(0, 0, W, H, "#0a0a18", 0, op(.3)) + window(1180, 140, 220, 300, ("#0e1230", "#2a2c58"), rain=False, curtain="#4a3a44", garden=False)
    b += bed(560, 790, 1.5, quilt="#4a5a7a", sheet="#e4dcc8") + ell(380, 560, 40, 30, "#f0e8d8") + glow(1000, 640, 360, "#ffc873", .35) + candle(1000, 700, 1.3)
    b += katya(500, 780, .0, 1) if False else ell(450, 640, 80, 26, "#bcb8b4") + path("M380 650 Q500 590 760 640 L760 700 L380 700 Z", "#5a4a5c")
    b += masha(1010, 890, 1.55, -1, sit=True, dress="#e8e0d8", seat="#4a2e1c", arm=[(-20, 50), (-40, 80)]) + g(circ(0, 0, 36, "#c8a050") + circ(0, 0, 30, "#f4ecd0") + line(0, 0, 0, -20, INK, 3) + line(0, 0, 12, 6, INK, 3), 1380, 560, 1.0)
    return b


def sheaf_field(y0, seed=5):
    r = R(seed)
    b = vgrad(0, y0, W, H - y0, "#d8c070", "#a89040")
    for _ in range(30):
        x, y = r.uniform(0, W), r.uniform(y0 + 10, y0 + 200)
        b += path(f"M{x:.0f} {y:.0f} l-6 -36 l12 0 Z", "#e0b850") + line(x, y, x, y - 30, "#a88030", 3)
    return b


def harvest_bench():
    b = sky("storm", 460) + glow(1200, 120, 300, "#f8ecc0", .35) + "".join(ell(x, y, rx, 40, "#3a424c", op(.7)) for x, y, rx in ((200, 100, 260), (700, 60, 300), (1300, 80, 280))) + hill(470, "#7a8a4a", 71, 16)
    b += sheaf_field(500, 6) + g(rect(-140, -90, 280, 70, "#b88a44", 6) + rect(-120, -150, 20, 70, "#7a5a2c") + rect(100, -150, 20, 70, "#7a5a2c") + circ(-60, -170, 40, "#c8a050") + circ(70, -178, 44, "#c8a050") + rect(-110, -50, 220, 10, "#8a6a34") + "".join(line(-90 + i * 40, -50, -90 + i * 40, -20, "#6a4a24", 3) for i in range(6)), 1220, 640, .9)
    b += g(rect(-230, -190, 460, 30, "#5a3a24", 6) + rect(-230, -190, 460, 16, "#7a5a34"), 0, 0) if False else ""
    b += "".join(tree(x, 900, 760, trunk="#3a2a1c", leaf=("#4a6a34", "#5a7a3c", "#3a5a2c"), seed=i + 3) for i, x in enumerate((100, 1480))) + rect(300, 700, 900, 22, "#5a3a24", 6) + rect(330, 720, 20, 150, "#3a2a1c") + rect(1150, 720, 20, 150, "#3a2a1c") + rect(300, 560, 900, 18, "#5a3a24", 6)
    b += katya(620, 845, 1.45, 1, sit=True, tilt=-25, arm=[(10, 50), (30, 60)], arm2=[(0, 50), (20, 70)]) + path("M560 640 Q640 590 690 640 L690 660 L560 660 Z", "#f4f0e6", e=op(.9))
    b += masha(960, 845, 1.5, -1, sit=True, dress="#f2ead8", tilt=-4, arm=[(-30, 40), (-90, 0)], arm2=[(-10, 60), (-30, 80)]) + path("M820 560 q-60 50 -30 130 q60 -30 60 -130 Z", "#5a8a34") + sonya(1130, 880, 1.3, -1, col="#c86a7a") + plate(850, 720, "#2a1c3a", .9) + plate(900, 724, "#2a1c3a", .9)
    return b


def wild_delight():
    b = sky("evening", 520) + hill(500, "#5a7a40", 72, 20) + lawn(520, 7, ("#6a9040", "#3a5a28"), True) + tree(150, 780, 560, seed=7) + tree(1450, 780, 520, seed=8)
    b += g(rect(-120, -80, 240, 24, "#5a3a24", 6) + rect(-100, -56, 16, 56, "#3a2a1c") + rect(84, -56, 16, 56, "#3a2a1c"), 800, 860, 1.4)
    b += katya(810, 830, 1.5, 1, sit=True, tilt=-18, arm=[(10, 50), (30, 70)], arm2=[(0, 50), (20, 70)]) + path("M740 600 Q820 540 880 600 L880 620 L740 620 Z", "#f4f0e6")
    b += masha(1100, 890, 1.55, -1, dress="#f2ead8", arm=[(-40, 60), (-100, 30)], arm2=[(-10, 70), (-20, 100)]) + path("M1040 520 q-80 50 -40 140 q80 -40 80 -140 Z", "#5a8a34")
    b += sergei(520, 890, 1.65, 1, coat="#6a6a78", tilt=6, arm=[(20, 50), (60, 30)], arm2=[(30, 70), (70, 80)]) + line(590, 560, 620, 600, "#e4b89a", 8) + sonya(1400, 890, 1.4, -1, col="#c86a7a")
    return b


def fruit_wall():
    b = sky("day", 440) + sheaf_field(440, 9) if False else sky("day", 440) + lawn(430, 9, ("#7aa04a", "#4a6a30"))
    b += rect(0, 380, W, 22, "#c8b894") + "".join(rect(x, 300, 20, 100, "#b8a884") for x in range(0, W, 120))
    b += rect(260, 260, 760, 360, "#e0d4b0", 8) + rect(260, 260, 760, 24, "#6a4a30") + "".join(line(x, 284, x, 620, "#c8b88a", 3) for x in range(280, 1020, 40)) + rect(280, 560, 720, 60, "#4a6a34", 0, op(.5))
    b += "".join(tree(x, 640, 300, trunk="#3a2a1c", leaf=("#3a5a2c", "#2a4a24", "#4a6a34"), seed=i) for i, x in enumerate((420, 640, 860))) + "".join(circ(x, y, 9, "#2a0c1c") for x, y in ((380, 520), (520, 500), (700, 530), (800, 490), (900, 540), (620, 470)))
    b += rect(260, 620, 760, 280, "#e8dcb8") + line(260, 620, 1020, 620, "#b8a884", 6) + "".join(line(x, 620, x, 900, "#d0c4a0", 3) for x in range(300, 1020, 60))
    b += sergei(640, 640, 1.2, 1, coat="#6a6a78", tilt=-10, arm=[(10, -30), (20, -80)], arm2=[(10, 60), (20, 90)]) if False else ""
    b += sergei(760, 640, 1.25, -1, coat="#6a6a78", tilt=-8, arm=[(-20, -30), (-40, -60)], arm2=[(10, 70), (20, 100)])
    b += masha(1230, 890, 1.55, -1, dress="#f2ead8", tilt=-4, arm=[(-30, 50), (-60, 50)]) + sonya(1400, 890, 1.4, -1, col="#c86a7a", arm=[(-20, 50), (-30, 20)]) + g(ell(0, 0, 30, 8, "#e0d8c0") + ell(0, -10, 22, 10, "#c86a4a"), 1060, 880, 1.0)
    return b


def cherry_shed():
    b = vgrad(0, 0, W, H, "#cfe0c0", "#7aa05a") + rect(0, 560, W, 340, "#e8dcb8") + line(0, 560, W, 560, "#b8a884", 8)
    b += vgrad(0, 0, W, 560, "#7a9a54", "#4a6a34") + "".join(ell(x, y, 90, 60, c, op(.95)) for x, y, c in ((100, 80, "#3c5a2c"), (360, 160, "#4a6a34"), (640, 60, "#3a5a2c"), (1000, 120, "#4a6a34"), (1300, 70, "#3c5a2c"), (1500, 190, "#4a6a34"), (200, 330, "#4a6a34"), (1400, 400, "#3c5a2c")))
    b += path("M300 900 C340 600 420 500 500 360 C560 280 640 200 700 120", "none", "#3a2a1c", 36) + path("M420 560 C520 540 640 500 760 440", "none", "#3a2a1c", 24) + path("M560 400 C640 380 760 360 820 300", "none", "#3a2a1c", 18)
    b += "".join(circ(x, y, 14, "#2a0c1c") + circ(x - 4, y - 4, 4, "#8a4a6a", op(.6)) + line(x, y - 14, x - 6, y - 40, "#3a5a2c", 2) for x, y in ((880, 260), (940, 360), (1000, 280), (700, 280), (1040, 420), (840, 400)))
    b += sergei(600, 600, 1.1, 1, coat="#6a6a78", sit=True, tilt=-6, arm=[(30, 40), (80, 30)], arm2=[(10, 60), (40, 80)])
    b += rect(0, 700, W, 40, "#c8b894") + masha(1220, 900, 1.8, -1, dress="#f2ead8", tilt=-6, arm=[(-30, 40), (-70, -20)], arm2=[(-10, 50), (-40, 10)]) + rect(1000, 600, 600, 300, "#e0d4b0", 0, op(0))
    b += rect(700, 640, 900, 24, "#c8b894") + rect(700, 650, 900, 250, "#e8dcb8")
    return b


def terrace_love_talk():
    b = sky("warm", 560) + hill(540, "#6a8a50", 81, 18) + rect(0, 540, W, 360, "#7aa04a") + vgrad(0, 660, W, 240, "#c8b890", "#9a8a68") + lilac(1400, 700, 1.3, seed=12)
    b += rect(0, 0, W, 80, "#ece4d4") + "".join(rect(x, 80, 16, 530, "#f4efe4") for x in (0, 800, 1580)) + rect(0, 590, W, 14, "#f4efe4")
    b += table(780, 720, 520, 160, "#f2ecdc") + cup(700, 724) + cup(880, 730) + book_pile(1010, 724)
    b += katya(460, 890, 1.6, 1, sit=True, seat="#4a2e1c", arm=[(30, 40), (80, 10)], arm2=[(10, 50), (30, 80)]) + sergei(1130, 890, 1.65, -1, sit=True, seat="#4a2e1c", arm=[(-20, 50), (-60, 30)]) + masha(800, 890, 1.45, -1, sit=True, dress="#f0e8d8", seat="#4a2e1c", tilt=-8, arm=[(-20, 40), (-30, 70)])
    return b


def mozart_candlelight():
    b = room("#8a8460", "#7c7656", lit=False, night=True, seed=13, rugcol="#5a2a3c", winx=1160) + vgrad(1160, 100, 300, 360, "#0e1230", "#2a2c58") if False else room("#8a8460", "#7c7656", lit=False, night=True, seed=13, rugcol="#5a2a3c", winx=1160)
    b += rect(0, 0, W, H, "#06061a", 0, op(.35)) + piano(560, 780, 1.5) + candle_pair(460, 450) + glow(560, 400, 460, "#ffc873", .5)
    b += masha(360, 890, 1.6, 1, sit=True, dress="#f0e8d8", seat="#4a2e1c", tilt=-4, arm=[(40, 50), (110, 30)], arm2=[(30, 60), (100, 40)]) + sergei(1050, 890, 1.6, -1, sit=True, seat="#4a2e1c", tilt=12, arm=[(-30, 70), (-50, 50)], arm2=[(-10, 70), (-40, 60)])
    b += path("M1190 120 L1190 480 L1450 480 L1450 120 Z", "#aab8e0", e=op(.1)) + katya(1480, 890, 1.35, -1, arm=[(-20, 60), (-30, 70)]) + rect(0, 0, W, H, "#000", 0, op(0))
    return b


def moonlit_garden():
    b = starsky(91, 100, 560, "#0e1634", "#34406e") + moon(900, 150, 64) + hill(540, "#1c2c2c", 92, 20) + lawn(560, 9, ("#34524a", "#1a2e28"))
    b += "".join(birch(x, 700 + (i % 2) * 40, 520 - (i % 3) * 40, leaf=("#2c4a3a", "#365a44", "#26402e"), seed=i + 30) for i, x in enumerate((60, 220, 380, 1180, 1330, 1500)))
    b += path("M600 900 C660 760 780 640 900 560 L1000 560 C960 640 960 760 1100 900 Z", "#8a9aa8", e=op(.45))
    b += sergei(800, 840, 1.15, 1, coat="#5a5a6c", arm=[(-30, 50), (-60, 60)], arm2=[(20, 60), (50, 60)]) + masha(920, 840, 1.15, 1, dress="#d8d4e0", tilt=-4, arm=[(30, 40), (60, 50)]) + katya(620, 900, 1.3, 1, arm=[(30, 40), (60, 50)])
    b += g(ell(0, 0, 14, 8, "#5a7a44") + circ(10, -6, 4, "#5a7a44"), 1000, 880, 1.2)
    return b


def dawn_after():
    b = sky("dawn", 560) + glow(800, 540, 600, "#fff0b0", .55) + hill(540, "#4a5a50", 101, 20) + rect(0, 560, W, 340, "#5a7a50") + vgrad(0, 660, W, 240, "#b8a880", "#7a6a4a")
    b += "".join(birch(x, y, h, seed=i + 40) for i, (x, y, h) in enumerate(((1380, 720, 480), (1500, 700, 400), (200, 700, 420))))
    b += rect(0, 0, W, 60, "#ece4d4") + "".join(rect(x, 60, 16, 560, "#f4efe4") for x in (0, 1580)) + rect(0, 600, W, 14, "#f4efe4")
    b += masha(780, 890, 1.75, 1, dress="#f0e8d8", tilt=-8, arm=[(30, 50), (90, 30)], arm2=[(-10, 60), (-30, 90)]) + circ(800, 540, 50, "#fff4c8", op(.8))
    return b


def icon(x, y, w=90, h=130, col="#c89a46"):
    return rect(x - w / 2, y - h / 2, w, h, "#3a2a1c", 8) + rect(x - w / 2 + 8, y - h / 2 + 8, w - 16, h - 16, "#7a4a2a", 6) + circ(x, y - h * .15, w * .22, "#e4b89a") + path(f"M{x-w*.3} {y+h*.4} Q{x} {y-h*.05} {x+w*.3} {y+h*.4} Z", "#a8342c") + circ(x, y - h * .15, w * .3, "none", f'stroke="{col}" stroke-width="3"')


def country_church():
    b = wall("#9a9078", "#8a8068", "#4a3a2c", 680) + rect(0, 0, W, 680, "#0a0a14", 0, op(.15))
    b += "".join(icon(x, 300, 110, 170) for x in (300, 560, 1040, 1300)) + rect(660, 120, 280, 460, "#c89a46", 10) + rect(676, 136, 248, 428, "#5a3a24", 6) + rect(790, 120, 20, 460, "#c89a46")
    b += "".join(g(candle(0, 0, 1.0), x, 700, 1.3) for x in (500, 1100, 1180)) + glow(800, 520, 700, "#ffc873", .3)
    b += priest(800, 700, 1.1, 1, arm=[(30, 50), (50, 20)], arm2=[(-10, 60), (-20, 90)])
    b += masha(540, 890, 1.7, 1, dress=BLACK, tilt=-8, arm=[(30, 40), (60, 20)], arm2=[(10, 60), (30, 80)]) + katya(1260, 890, 1.5, -1, arm=[(-20, 60), (-30, 40)])
    b += g(woman(0, 0, 1, 1, "#4a4a58", "#cfcac0", "bun", tilt=18, arm=[(10, 40), (20, 30)]), 1000, 900, 1.4)
    return b


def masha_at_the_window():
    b = starsky(111, 60, 560, "#26284a", "#d89a6a") + hill(560, "#2a3030", 112, 14) + rect(0, 560, W, 340, "#3a4a38") + vgrad(0, 700, W, 200, "#4a4034", "#1c1814")
    b += peasant_hut(900, 760, 2.4, lit=True) + g(rect(-20, -130, 40, 130, "#3a2a1c") + ell(0, -140, 60, 20, "#7a5a34"), 520, 900, 1.0)
    b += masha(560, 900, 1.8, 1, dress="#3a3a4a", tilt=8, arm=[(50, 40), (110, 10)], arm2=[(10, 60), (20, 90)]) + g(circ(0, 0, 14, "#e8c860") + circ(26, 4, 12, "#e8c860") + circ(-24, 4, 11, "#e8c860"), 1100, 640, 1.2)
    b += glow(1110, 600, 200, "#ffc873", .5)
    return b


def cabriolet(x, y, s=1.0, flip=1):
    b = rect(-120, -90, 240, 40, "#2a3a5a", 12) + path("M-110 -90 Q-90 -190 0 -190 Q80 -190 110 -90 Z", "#2a3a5a") + path("M-70 -90 Q-60 -170 -10 -170 Q30 -170 40 -90 Z", "#c8d0e0", e=op(.4))
    b += "".join(circ(cx, -34, 46, "#17121a") + circ(cx, -34, 34, "#8a6a3a") + circ(cx, -34, 7, "#17121a") + "".join(line(cx, -34, cx + 34 * math.cos(a), -34 + 34 * math.sin(a), "#17121a", 3) for a in (0, 1, 2, 3, 4, 5)) for cx in (-80, 90))
    return g(b + line(120, -70, 220, -100, "#17121a", 5), x, y, s, flip)


def birthday_morning():
    b = sky("day", 480) + hill(470, "#7a9a50", 121, 14) + lawn(480, 12, ("#7aa04a", "#4a6a30")) + estate(1050, 700, 1.3, columns=True, wall_="#ece0c0")
    b += path("M0 780 C400 740 900 760 1600 740 L1600 900 L0 900 Z", "#c8b88a") + rect(0, 740, 520, 30, "#6a4a30") + "".join(rect(x, 700, 12, 70, "#6a4a30") for x in (40, 200, 360, 500))
    b += horse(320, 850, 1.0, 1, col="#6a3a24") + cabriolet(480, 840, 1.1, 1)
    b += sergei(780, 890, 1.6, 1, coat="#4a4a5c", arm=[(30, 50), (80, 30)], arm2=[(10, 70), (20, 100)]) + masha(1000, 890, 1.55, -1, dress="#f4f0e6", tilt=-4, arm=[(-20, 60), (-30, 70)]) + katya(1180, 890, 1.4, -1)
    return b


def terrace_scene(sk="day", tod=None, seed=1, lil=True, railing=True):
    b = sky(sk, 580) + hill(560, "#5a7a40", seed, 18) + rect(0, 540, W, 360, "#6a9048") + vgrad(0, 660, W, 240, "#c8b890", "#9a8a68")
    if lil:
        b += lilac(1420, 700, 1.3, seed=seed + 5)
    b += rect(0, 0, W, 70, "#ece4d4") + "".join(rect(x, 70, 16, 530, "#f4efe4") for x in (0, 1580)) + rect(0, 590, W, 14, "#f4efe4")
    if railing:
        b += "".join(rect(x, 600, 8, 80, "#f4efe4") for x in range(40, 1560, 60))
    return b


def terrace_declaration():
    b = terrace_scene("day", seed=130)
    b += sergei(520, 890, 1.65, 1, sit=True, seat="#4a2e1c", tilt=6, arm=[(30, 50), (50, 80)]) + g(path("M0 0 C30 -20 60 -10 90 -30", "none", "#4a6a34", 6) + "".join(ell(x, y, 14, 9, "#5a8a3c") for x, y in ((20, -14), (50, -12), (80, -24))) + "".join(ell(x, y, 8, 12, "#9a6ab8") for x, y in ((30, -26), (64, -26))), 640, 690, 1.3)
    b += masha(1020, 890, 1.65, -1, sit=True, dress="#f4f0e6", seat="#4a2e1c", arm=[(-30, 40), (-60, 60)], arm2=[(-10, 60), (-30, 80)])
    return b


def a_and_b_story():
    b = terrace_scene("warm", seed=140)
    b += sergei(560, 890, 1.7, 1, tilt=8, arm=[(30, 20), (50, -20)], arm2=[(10, 70), (20, 100)]) + masha(1060, 890, 1.65, -1, sit=True, dress="#f4f0e6", seat="#4a2e1c", tilt=-6, arm=[(-20, 50), (-40, 70)])
    return b


def tears_on_terrace():
    b = terrace_scene("evening", seed=150)
    b += masha(900, 890, 1.65, -1, sit=True, dress="#f4f0e6", seat="#4a2e1c", tilt=-10, arm=[(-10, 60), (10, 90)], arm2=[(-10, 70), (0, 100)]) + sergei(620, 890, 1.6, 1, tilt=36, arm=[(40, 70), (80, 120)], arm2=[(20, 90), (60, 130)], coat="#3a3a4c")
    b += window(1200, 120, 180, 250, ("#e8c490", "#f8e8c0"), rain=False, curtain="#a05a6a", garden=False) + sonya(1290, 480, .9, -1, col="#c86a7a", arm=[(10, 50), (30, -20)])
    return b


def wedding_linen():
    b = room("#a49a78", "#948a68", lit=True, seed=15, rugcol="#6a2a3c", curtain="#a05a6a", frames=False)
    b += g(rect(-200, -30, 400, 30, "#e8e2d2", 6), 380, 760, 1.0) + g(path("M-170 0 L170 0 L150 -140 L-150 -140 Z", "#f2ede0") + "".join(line(-140 + i * 40, -10, -130 + i * 40, -130, "#d8d0c0", 2) for i in range(8)), 380, 880, 1.0)
    b += katya(300, 890, 1.55, 1, sit=True, seat="#4a2e1c", arm=[(30, 50), (60, 80)], arm2=[(10, 60), (30, 90)]) + woman(540, 890, 1.45, -1, dress="#6a5a4a", hair="#6a6a6a", style="bun", wide=1.3, sit=True, seat="#4a2e1c", arm=[(-20, 50), (-50, 70)])
    b += tatyana(1130, 890, 1.55, -1, arm=[(-30, 40), (-60, 20)]) + woman(1360, 890, 1.45, -1, dress="#8a6a6a", hair="#8a6a4a", style="scarf", wide=1.1, arm=[(-30, 40), (-50, 60)])
    b += g(rect(-120, -110, 240, 110, "#6a4a2c", 8) + rect(-130, -130, 260, 28, "#8a6a3c", 6) + path("M-100 -130 q40 -30 80 0 q40 -30 80 0", "#e8e0d0"), 920, 880, 1.2)
    return b


def rainy_corner(variant=0):
    b = wall("#8a8460", "#7c7656", "#3a251c", 660) + rect(0, 0, W, H, "#06061a", 0, op(.3)) + window(1060, 110, 300, 420, ("#202a3c", "#46546c"), rain=True, seed=16, curtain="#6a3040", garden=False)
    b += piano(380, 800, 1.5) + candle_pair(300, 430) + glow(380, 430, 500, "#ffc873", .45) + rect(0, 0, W, H, "#000", 0, op(0))
    if variant == 0:
        b += masha(760, 890, 1.65, -1, sit=True, dress="#f0e8d8", seat="#4a2e1c", tilt=-4, arm=[(-20, 50), (-50, 70)]) + sergei(1040, 890, 1.65, -1, sit=True, seat="#4a2e1c", arm=[(-20, 60), (-50, 80)], tilt=4)
    else:
        b += masha(760, 890, 1.65, -1, sit=True, dress="#f0e8d8", seat="#4a2e1c", tilt=-8, arm=[(-30, 50), (-60, 50)], arm2=[(-10, 60), (-30, 90)]) + sergei(1060, 890, 1.65, 1, sit=True, seat="#4a2e1c", tilt=10, arm=[(30, 60), (70, 70)], arm2=[(10, 70), (20, 100)])
    return b


def frost_morning():
    b = sky("dawn", 520) + hill(500, "#8a9a88", 160, 16) + vgrad(0, 520, W, 380, "#cfd8c8", "#aab8a4") + tufts(161, 600, 880, 40, "#e8f0f0")
    b += "".join(birch(x, y, h, leaf=("#d8b040", "#c89a30", "#e8c850"), seed=i + 60) for i, (x, y, h) in enumerate(((140, 720, 480), (300, 700, 420), (1380, 720, 500), (1500, 700, 440))))
    b += "".join(circ(x, y, 7, "#c8342c") for x in range(1000, 1160, 22) for y in (440 + (x % 5) * 9,)) + path("M1060 560 C1060 480 1080 440 1100 420", "none", "#3a2a1c", 6) + "".join(circ(1060 + dx * 9, 430 + dy * 8, 8, "#c8342c") for dx in range(-3, 4) for dy in (0, 1, 2))
    b += masha(700, 890, 1.75, 1, dress="#e8e4ec", tilt=-6, arm=[(30, 50), (50, 70)], arm2=[(10, 60), (20, 90)]) + path("M620 640 Q700 600 780 650 L760 700 L640 700 Z", "#9a4a5a", e=op(.8))
    return b


def cobweb_path():
    b = sky("warm", 440) + hill(430, "#a8985a", 170, 18) + vgrad(0, 440, W, 460, "#c8b070", "#8a7a4a") + path("M700 900 C720 760 800 640 900 560 L940 560 C900 660 960 780 1000 900 Z", "#9a8a58")
    b += "".join(path(f"M{x} {y} l60 -10 M{x+10} {y+8} l50 14", "none", "#8a6a30", 3) for x, y in ((100, 560), (260, 620), (420, 580), (1300, 600), (1450, 560), (180, 700), (1380, 720))) + line(1180, 470, 1260, 470, "#3a2a1c", 5) + g(horse(0, 0, .35, -1, col="#5a3a24"), 1300, 480, 1.0)
    b += "".join(path(f"M{x} {y} q30 20 60 0 q-30 -10 -60 0", "none", "#fff", 2, op(.7)) for x, y in ((300, 300), (700, 260), (1100, 340), (500, 480))) + tree(1420, 640, 340, seed=171, leaf=("#d8a830", "#c88a28", "#e8c040"))
    b += sergei(760, 880, 1.6, 1, coat="#5a5a6c", arm=[(30, 40), (60, 60)], arm2=[(-10, 60), (-30, 70)]) + masha(960, 880, 1.55, 1, dress="#d8d4dc", tilt=-6, arm=[(20, 50), (50, 50)])
    return b


def wedding_church():
    b = wall("#9a9078", "#8a8068", "#4a3a2c", 680) + "".join(icon(x, 300, 110, 170) for x in (260, 520, 1100, 1340)) + rect(660, 100, 280, 480, "#c89a46", 10) + rect(676, 116, 248, 448, "#5a3a24", 6)
    b += "".join(g(candle(0, 0, 1.0), x, 700, 1.3) for x in (500, 1100, 1180)) + glow(800, 520, 700, "#ffc873", .3)
    b += priest(800, 760, 1.35, 1, arm=[(30, 50), (60, 10)], arm2=[(-10, 60), (-20, 90)]) + g(line(0, 0, 0, -120, GOLD, 8) + line(-30, -90, 30, -90, GOLD, 8), 900, 540, 1.0)
    b += masha(580, 890, 1.7, 1, dress="#f6f2ea", tilt=-4, arm=[(30, 40), (50, 60)], arm2=[(10, 60), (30, 80)]) + path("M500 440 Q560 400 640 470 L610 640 L520 650 Z", "#f2f0f4", e=op(.6)) + sergei(1000, 890, 1.7, -1, coat="#2a2a38", arm=[(-30, 50), (-50, 60)])
    b += katya(300, 890, 1.45, 1, arm=[(20, 60), (40, 40)]) + path("M270 680 q30 -26 56 0", "none", "#8a6ab0", 8) + tatyana(1340, 890, 1.5, -1) + g(rect(-90, -8, 180, 8, "#a02a2a"), 1340, 892, 1.0)
    return b


# ================================================================ PART TWO
def nikolskoe_winter():
    b = sky("snow", 520) + hill(500, "#c8d0dc", 200, 14) + snow_ground(530) + estate(800, 720, 1.9, snow=True, lit=True) + glow(800, 560, 600, "#ffc873", .15)
    b += "".join(birch(x, y, h, bare=True, seed=i + 70) for i, (x, y, h) in enumerate(((100, 760, 400), (260, 700, 330), (1480, 760, 420), (1350, 700, 340)))) + ell(800, 740, 600, 34, "#f8fafc")
    b += g(rect(-120, -70, 240, 40, "#4a2a2a", 12) + path("M-120 -70 Q-140 -110 -100 -120 L-60 -70 Z", "#4a2a2a") + line(-90, -30, -120, 0, "#17121a", 7) + line(90, -30, 120, 0, "#17121a", 7), 360, 850, 1.0) + horse(180, 860, .8, 1, col="#4a3a2c")
    b += masha(1150, 890, 1.55, -1, dress="#3a3a4a", tilt=-4, arm=[(-20, 60), (-30, 40)]) + sergei(1290, 890, 1.6, -1, coat="#5a4638") + snowfall(21, 140)
    return b


def old_house_rooms():
    b = room("#8a7c58", "#7a6c4c", lit=True, seed=22, rugcol="#4a2a3c", curtain="#5a3a30") + rect(0, 0, W, H, "#000", 0, op(0))
    b += sofa(360, 880, 400, "#5a3a34") + chair(900, 880, 1.6) + g(rect(-60, -50, 120, 50, "#4a2e1c", 4) + rect(-50, -100, 100, 50, "#6a4a2a", 4), 1260, 880, 1.6)
    b += masha(780, 890, 1.55, 1, dress="#e8e0d8", tilt=-4, arm=[(30, 40), (60, 60)]) + g(rect(-70, -60, 140, 60, "#3a2a1c", 4), 1100, 700, 1.2)
    b += grigory(1040, 890, 1.5, -1, arm=[(-20, 60), (-40, 50)]) + tatyana(1400, 890, 1.55, -1) + g(path("M0 0 q20 -30 40 0", "none", GOLD, 5), 680, 440, 1.2)
    return b


def samovar_tea():
    b = room("#8a8460", "#7c7656", lit=True, night=True, seed=23, rugcol="#5a2a3c") + glow(800, 520, 700, "#ffc873", .3)
    b += samovar_set(800, 660, 700) + masha(520, 890, 1.55, 1, sit=True, dress="#e8e0d8", seat="#4a2e1c", tilt=-4, arm=[(30, 40), (60, 60)]) + sergei(1130, 890, 1.6, -1, sit=True, seat="#4a2e1c", arm=[(-30, 50), (-60, 60)])
    b += g(rect(-40, -300, 80, 300, "#4a2e1c", 4) + circ(0, -250, 30, "#e8dcc0") + line(0, -250, 0, -270, INK, 3) + line(0, -250, 10, -246, INK, 3), 1500, 900, 1.0)
    return b


def midnight_supper():
    b = room("#6a644a", "#5c563c", lit=True, night=True, seed=24, rugcol="#3a2a3c", curtain="#4a3040") + rect(0, 0, W, H, "#06061a", 0, op(.25))
    b += table(800, 720, 640, 180, "#f2ecdc") + candle_pair(700, 720) + glow(760, 560, 600, "#ffc873", .45) + plate(540, 724) + plate(980, 726) + cup(880, 724)
    b += masha(470, 890, 1.55, 1, sit=True, dress="#e8e0d8", seat="#4a2e1c", arm=[(30, 40), (50, 60)]) + sergei(1130, 890, 1.6, -1, sit=True, seat="#4a2e1c", arm=[(-30, 40), (-40, 70)]) + g(circ(0, 0, 40, "#c8a050") + circ(0, 0, 33, "#f4ecd0") + line(0, 0, 0, -22, INK, 3) + line(0, 0, -12, 4, INK, 3), 1400, 400, 1.2)
    return b


def snowed_in():
    b = wall("#8a8460", "#7c7656", "#3a251c", 660) + window(560, 80, 480, 440, ("#8a929a", "#d0d4d8"), rain=False, seed=25, curtain="#6a3040", garden=False) + snow_in_window(560, 80, 480, 440)
    b += rug(800, 830, 700, "#5a2a3c") + glow(1200, 520, 500, "#ffc873", .25)
    b += masha(420, 890, 1.55, 1, sit=True, dress="#e8e0d8", seat="#4a2e1c", tilt=-4, arm=[(30, 40), (60, 60)]) + sergei(1180, 890, 1.6, -1, sit=True, seat="#4a2e1c", arm=[(-30, 40), (-50, 80)]) + g(rect(-24, -200, 48, 200, "#e8e0d0", 4) + rect(-30, -200, 60, 10, "#c8c0a8"), 1450, 900, 1.2)
    return b + snowfall(26, 0)


def snow_in_window(x, y, w, h):
    r = R(26)
    return "".join(circ(x + r.uniform(10, w - 10), y + r.uniform(10, h - 10), r.uniform(2, 5), "#fff", op(.8)) for _ in range(60)) + ell(x + w / 2, y + h - 6, w / 2 - 8, 16, "#f4f6fa")


def sulking_sofa():
    b = room("#8a8460", "#7c7656", lit=True, seed=27, rugcol="#5a2a3c", curtain="#6a3040")
    b += sofa(520, 880, 460, "#5a2e34") + masha(520, 860, 1.5, 1, sit=True, dress="#e8e0d8", seat="#5a2e34", tilt=22, arm=[(10, 60), (-10, 90)], arm2=[(10, 70), (20, 100)])
    b += table(1180, 720, 360, 130, "#4a2e3c") + book_pile(1100, 720) + lamp(1260, 720, .9, "#c8603c") + sergei(1400, 890, 1.6, -1, sit=True, seat="#4a2e1c", arm=[(-30, 60), (-50, 70)]) + book_pile(1470, 880)
    return b


def study_scene(window_night=False, seed=28):
    b = wall("#6a6850", "#5c5a44", "#3a251c", 660)
    b += window(1160, 100, 260, 340, ("#0e1230", "#2a2c58") if window_night else ("#aebcc8", "#dce0dc"), rain=False, seed=seed, curtain="#3a4a3a", garden=not window_night) + rug(760, 830, 700, "#3a4a3c")
    b += g(rect(-200, -380, 400, 380, "#4a2e1c", 6) + "".join(rect(-188, -368 + i * 92, 376, 6, "#2a1a10") + "".join(rect(-180 + j * 40 + (i % 3) * 4, -362 + i * 92, 30, 82, c) for j, c in enumerate(("#6a3030", "#3a4a6a", "#6a5a2a", "#3a5a4a", "#5a3a5a", "#6a4a2a", "#3a3a4a", "#6a3030", "#4a5a3a")[:9])) for i in range(4)), 250, 700, 1.0)
    b += table(900, 700, 520, 160, "#3a2a1c") + paper_sheet(860, 560, 130, 90) + lamp(1060, 700, .9, "#3a6a4a")
    return b


def quarrel_study():
    b = study_scene(False, 29)
    b += sergei(760, 890, 1.65, 1, sit=True, seat="#4a2e1c", tilt=-6, arm=[(30, 50), (60, 20)]) + masha(1280, 890, 1.6, -1, dress="#e8e0d8", tilt=-6, arm=[(-30, 50), (-50, 10)], arm2=[(-10, 60), (-20, 90)])
    return b


def but_in_what_way():
    b = study_scene(True, 30) + rect(0, 0, W, H, "#06061a", 0, op(.25)) + glow(1060, 560, 400, "#ffc873", .4)
    b += masha(560, 890, 1.65, -1, dress="#e8e0d8", tilt=-4, arm=[(-30, 40), (-60, 30)], arm2=[(-10, 60), (-20, 90)]) + sergei(1000, 890, 1.65, 1, sit=True, seat="#4a2e1c", tilt=4, arm=[(30, 50), (50, 70)])
    return b


def walking_in_step():
    b = sky("warm", 460) + hill(450, "#7a9a54", 301, 16) + lawn(460, 31, ("#7aa04a", "#4a6a30")) + path("M300 900 C500 740 900 640 1400 560 L1520 560 C1100 700 800 800 760 900 Z", "#c8b88a")
    b += "".join(birch(x, y, h, seed=i + 80) for i, (x, y, h) in enumerate(((100, 700, 460), (260, 660, 400), (1500, 640, 400))))
    b += sergei(820, 800, 1.2, -1, coat="#5a5a6c", arm=[(-20, 50), (-40, 70)]) + masha(960, 800, 1.15, -1, dress="#f4f0e6", tilt=-4, arm=[(-20, 50), (-30, 70)])
    return b


def petersburg_street():
    b = vgrad(0, 0, W, H, "#9aa4b0", "#d8dce0") + "".join(rect(x, 80 + (i % 2) * 40, 190, 580, c) + "".join(rect(x + 20 + dx, 120 + dy + (i % 2) * 40, 34, 50, "#ffcf7e" if (dx + dy) % 3 == 0 else "#4a5266") for dx in (0, 70, 130) for dy in (0, 110, 220, 330)) for i, (x, c) in enumerate(((0, "#c8b898"), (190, "#a8b8c0"), (380, "#d8c8a8"), (570, "#b8a898"), (760, "#a8b0b8"), (950, "#d0c0a0"), (1140, "#b0b8c0"), (1330, "#c8b8a0"))))
    b += rect(0, 660, W, 240, "#e8ecf0") + path("M0 760 L1600 760 L1600 900 L0 900 Z", "#c8d0d8") + "".join(g(rect(-3, -240, 6, 240, "#2a2a34") + circ(0, -250, 18, "#ffe8a0") + glow(0, -250, 100, "#ffe8a0", .4), x, 700, 1.0) for x in (260, 860, 1400))
    b += g(rect(-120, -70, 240, 36, "#2a2a34", 12) + path("M-110 -70 Q-110 -130 -40 -130 L40 -130 Q100 -120 110 -70 Z", "#2a2a34") + line(-100, -34, -120, 0, "#17121a", 7) + line(100, -34, 120, 0, "#17121a", 7), 1100, 840, 1.0) + horse(1340, 850, .85, -1, col="#3a2a24")
    b += masha(440, 890, 1.5, 1, dress="#7a5a6a", tilt=-4, arm=[(30, 40), (60, 50)]) + sergei(640, 890, 1.55, 1, coat="#3a3a4c") + snowfall(32, 90)
    return b


def masha_in_society():
    b = wall("#b8a47a", "#a89468", "#3a251c", 660) + "".join(g(rect(-4, -300, 8, 300, "#c8b050") + "".join(circ(dx, -300 + dy, 12, "#ffe8a0") + glow(dx, -300 + dy, 70, "#ffe8a0", .35) for dx, dy in ((-40, 20), (0, -10), (40, 20))), x, 0, 1.0) for x in (400, 1200)) + rug(800, 840, 1200, "#8a3a4a")
    b += lady(300, 890, 1.55, 1, dress="#2a4a7a", arm=[(30, 40), (60, 50)]) + man(540, 890, 1.55, -1, coat="#2a2a34", hair="#7a7a7a", style="short", moust="#7a7a7a", wide=1.0) + masha(900, 890, 1.6, -1, dress="#f4f0e6", tilt=-4, arm=[(-20, 60), (-40, 50)]) + lady(1180, 890, 1.55, -1, dress="#8a2c4a", arm=[(-30, 40), (-60, 50)]) + sergei(1450, 890, 1.55, -1, coat="#2a2a34", arm=[(-20, 70), (-30, 100)])
    return b


def ball():
    b = wall("#d8c8a0", "#c8b88a", "#4a3a2c", 660) + "".join(g(rect(-4, -380, 8, 380, "#c8b050") + "".join(circ(dx, -380 + dy, 14, "#fff0b8") + glow(dx, -380 + dy, 100, "#ffe8a0", .45) for dx, dy in ((-60, 40), (0, 0), (60, 40))), x, 0, 1.0) for x in (300, 800, 1300)) + rug(800, 860, 1500, "#e0d0a8")
    cols = ["#8a2c4a", "#2a4a7a", "#4a7a5a", "#7a4a8a", "#c8782a", "#2a7a8a"]
    for i, x in enumerate((140, 330, 500, 1100, 1270, 1460)):
        b += woman(x, 840 + (i % 2) * 20, 1.2, 1 if i < 3 else -1, dress=cols[i], hair="#3a2a1a", style="bun", wide=1.4, arm=[(30, 40), (50, 40)]) + man(x + 60, 850 + (i % 2) * 20, 1.2, -1 if i < 3 else 1, coat="#2a2a34", hair="#5a3a24", style="short", wide=.9)
    b += masha(800, 900, 1.75, 1, dress="#f6f2ea", tilt=-4, arm=[(30, 50), (80, 20)]) + sergei(700, 840, 0.0, 1) if False else masha(780, 900, 1.8, 1, dress="#f6f2ea", tilt=-4, arm=[(30, 50), (80, 20)]) + man(970, 890, 1.65, -1, coat="#2a2a34", hair="#3a2a1a", style="short", moust="#3a2a1a", wide=.95, arm=[(-30, 50), (-70, 20)])
    return b


def sleigh_home():
    b = starsky(44, 100, 560, "#0e1634", "#34406e") + moon(1260, 150, 50) + snow_ground(560) + "".join(birch(x, y, h, bare=True, seed=i + 90) for i, (x, y, h) in enumerate(((100, 720, 360), (1450, 700, 400), (1560, 740, 320))))
    b += g(path("M-170 -50 Q-170 -110 -110 -110 L100 -110 Q160 -110 170 -50 Z", "#3a2a4a") + rect(-180, -50, 360, 16, "#17121a") + path("M-190 -30 Q-200 10 -150 10 L150 10", "none", "#8a8a96", 8), 700, 840, 1.3) + horse(1160, 840, 1.0, -1, col="#2a2a30")
    b += masha(660, 760, 1.25, 1, dress="#f6f2ea", tilt=10, arm=[(10, 50), (20, 70)]) + path("M600 560 Q680 520 760 580 L740 700 L620 700 Z", "#f4eee0", e=op(.7)) + sergei(810, 770, 1.2, 1, coat="#2a2a34") + snowfall(45, 110)
    return b


def packed_trunks():
    b = room("#6a644a", "#5c563c", lit=True, night=True, seed=46, rugcol="#3a2a3c", frames=False)
    b += "".join(g(rect(-80, -90, 160, 90, c, 6) + rect(-80, -60, 160, 10, "#2a1a10") + circ(0, -50, 8, GOLD), x, y, s) for x, y, s, c in ((320, 880, 1.5, "#5a3a24"), (560, 890, 1.2, "#3a4a5a"), (160, 890, 1.3, "#6a4a2a")))
    b += masha(1000, 890, 1.6, -1, dress="#f0e8e0", tilt=-8, arm=[(-30, 60), (-30, 90)]) + maid(1280, 890, 1.5, -1, arm=[(-30, 50), (-60, 70)]) + g(rect(-60, -40, 120, 40, "#8a6a3c", 6), 1220, 700, 1.0)
    return b


def husband_pacing():
    b = study_scene(True, 47) + rect(0, 0, W, H, "#06061a", 0, op(.3)) + glow(1080, 600, 380, "#ffc873", .4)
    b += sergei(760, 890, 1.7, -1, tilt=-8, arm=[(-20, 60), (-30, 100)], arm2=[(10, 70), (30, 80)]) + path("M920 900 q60 -10 120 0", "none", "#fff", 3, op(.3)) + path("M520 900 q60 -10 120 0", "none", "#fff", 3, op(.3))
    return b


def the_quarrel():
    b = room("#6a644a", "#5c563c", lit=True, night=True, seed=48, rugcol="#3a2a3c", frames=False) + rect(0, 0, W, H, "#06061a", 0, op(.2))
    b += masha(560, 890, 1.7, 1, dress="#f0e8e0", tilt=-8, arm=[(30, 60), (80, 20)], arm2=[(10, 70), (20, 100)]) + sergei(1100, 890, 1.7, -1, tilt=4, arm=[(-30, 60), (-80, 20)], arm2=[(-10, 70), (-20, 100)])
    b += glow(800, 620, 300, "#c8342c", .18)
    return b


def loathsome():
    b = study_scene(True, 49) + rect(0, 0, W, H, "#06061a", 0, op(.35)) + glow(1060, 600, 350, "#ffc873", .35)
    b += sergei(1100, 890, 1.65, -1, sit=True, seat="#4a2e1c", tilt=10, arm=[(-10, 60), (10, 90)], arm2=[(-10, 70), (0, 100)]) + masha(560, 890, 1.65, 1, dress="#f0e8e0", tilt=-6, arm=[(30, 40), (60, 20)])
    return b


def masha_weeps():
    b = wall("#6a6458", "#5c564a", "#3a251c", 660) + rect(0, 0, W, H, "#0a0a18", 0, op(.3)) + bed(1000, 800, 1.5, quilt="#4a5a7a")
    b += masha(560, 890, 1.65, 1, sit=True, dress="#f0e8e0", seat="#4a2e1c", tilt=34, arm=[(30, 80), (40, 110)], arm2=[(10, 90), (20, 120)]) + glow(560, 560, 300, "#ffc873", .25) + path("M520 640 q-6 20 0 40", "none", "#9ac8ec", 3)
    b += window(1240, 100, 200, 280, ("#0e1230", "#2a2c58"), rain=False, curtain="#4a3a44", garden=False)
    return b


def the_rout():
    b = wall("#c8b88a", "#b8a878", "#4a3a2c", 660) + rug(800, 860, 1500, "#8a3a4a") + "".join(g(rect(-4, -380, 8, 380, "#c8b050") + circ(0, -380, 16, "#fff0b8") + glow(0, -380, 120, "#ffe8a0", .45), x, 0, 1.0) for x in (400, 1200))
    cols = ["#8a2c4a", "#2a4a7a", "#4a7a5a", "#7a4a8a", "#c8782a"]
    for i, x in enumerate((180, 380, 580, 1060, 1260, 1460)):
        b += (woman(x, 860, 1.3, 1 if i < 3 else -1, dress=cols[i % 5], hair="#3a2a1a", style="bun", wide=1.35, arm=[(30, 40), (40, 40)]) if i % 2 == 0 else man(x, 860, 1.3, 1 if i < 3 else -1, coat="#2a2a34", hair="#7a6a5a", style="short", moust="#6a5a4a", wide=.95))
    b += masha(800, 900, 1.8, -1, dress="#f6f2ea", tilt=-4, arm=[(-20, 60), (-30, 80)])
    return b


def cousin_carriage():
    b = starsky(50, 90, 560, "#0e1634", "#34406e") + hill(560, "#1c2c2c", 51, 20) + snow_ground(580) + "".join(g(rect(-3, -240, 6, 240, "#2a2a34") + circ(0, -250, 16, "#ffe8a0") + glow(0, -250, 90, "#ffe8a0", .4), x, 700, 1.0) for x in (200, 900, 1500))
    b += g(rect(-150, -100, 300, 50, "#3a2a4a", 14) + path("M-140 -100 Q-140 -200 -40 -200 L90 -200 Q150 -190 150 -100 Z", "#3a2a4a") + rect(-100, -170, 80, 60, "#aab8d0", 6, op(.55)) + "".join(circ(cx, -44, 44, "#17121a") + circ(cx, -44, 30, "#8a6a3a") for cx in (-90, 90)), 700, 840, 1.3) + horse(1160, 850, 1.0, -1, col="#2a2a30")
    b += g(circ(0, 0, 1, "none"), 0, 0) + lady(660, 790, 1.0, 1, dress="#8a2c4a", arm=[(20, 40), (30, 40)]) + path("M600 600 L690 600", "none", "#fff", 1, op(0)) + snowfall(52, 80)
    return b


def two_separate_worlds():
    b = room("#8a8460", "#7c7656", lit=True, night=True, seed=53, rugcol="#5a2a3c")
    b += rect(780, 0, 40, 660, "#000", 0, op(0)) + masha(380, 890, 1.65, 1, dress="#f0e8e0", tilt=-6, arm=[(30, 40), (50, 70)]) + g(rect(-100, -20, 200, 20, "#c8b080"), 380, 700, 1.0)
    b += sergei(1250, 890, 1.65, -1, sit=True, seat="#4a2e1c", arm=[(-20, 50), (-30, 80)]) + g(path("M-6 0 L6 0 L6 -300 L-6 -300 Z", GOLD, e=op(.35)), 800, 880, 1.0) + glow(380, 520, 400, "#ffc873", .25) + glow(1250, 520, 400, "#ffc873", .25)
    return b


def alone_with_husband():
    b = room("#8a8460", "#7c7656", lit=True, night=True, seed=54, rugcol="#5a2a3c") + rect(0, 0, W, H, "#06061a", 0, op(.15))
    b += table(800, 720, 420, 140, "#4a2e3c") + lamp(800, 720, 1.0, "#c8603c") + masha(560, 890, 1.65, 1, sit=True, dress="#e0e4ec", seat="#4a2e1c", tilt=-2, arm=[(30, 40), (50, 60)]) + sergei(1060, 890, 1.65, -1, sit=True, seat="#4a2e1c", arm=[(-30, 40), (-50, 60)])
    return b


def nursery_ballgown():
    b = wall("#b8c0a8", "#a8b098", "#4a3a2c", 660) + rug(800, 850, 1200, "#8a9a7a") + window(1140, 110, 260, 340, ("#0e1230", "#2a2c58"), rain=False, curtain="#7a8a6a", garden=False)
    b += g(rect(-120, -80, 240, 24, "#e8dcc0", 6) + rect(-124, -160, 10, 110, "#6a4a2c") + rect(114, -160, 10, 110, "#6a4a2c") + rect(-110, -64, 220, 40, "#f0e8d8", 8) + circ(-50, -80, 30, "#e4b89a") + path("M-70 -90 q20 -34 40 0", "#c8a060"), 1040, 840, 1.5)
    b += masha(560, 890, 1.7, 1, dress="#f6f2ea", tilt=24, arm=[(40, 70), (80, 100)], arm2=[(30, 80), (70, 110)]) + nurse(300, 890, 1.5, 1) + glow(1040, 700, 300, "#ffc873", .3)
    return b


def nurse(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#6a7a8a")
    return woman(x, y, s * .96, flip, hair="#bcb8b4", style="scarf", wide=1.25, **k)


def travel_hills(seed, top="#86c0ea", bot="#e4f0f0"):
    return vgrad(0, 0, W, 520, top, bot) + hill(500, "#5a7a50", seed, 30) + hill(540, "#3a5a40", seed + 1, 24)


def baden_promenade():
    b = travel_hills(530) + rect(0, 540, W, 360, "#7aa04a") + path("M0 760 L1600 700 L1600 900 L0 900 Z", "#d8c8a0")
    b += "".join(tree(x, 700, 540, seed=i + 53, leaf=("#4a7a3c", "#5a8a44", "#3a6a34")) for i, x in enumerate((100, 1480))) + g(rect(-200, -160, 400, 160, "#e8dcc0") + path("M-220 -158 L0 -260 L220 -158 Z", "#8a6a4a") + "".join(rect(dx - 8, -140, 16, 140, "#f4eee0") for dx in (-160, -80, 0, 80, 160)), 1180, 700, 1.1)
    b += masha(520, 890, 1.55, 1, dress="#f2eadc", tilt=-4, arm=[(30, 50), (60, 60)]) + path("M460 480 Q520 400 600 480 L560 500 L480 500 Z", "#e8dcc0") + lady(740, 880, 1.45, 1, dress="#4a5a8a", arm=[(20, 50), (40, 50)]) + man(930, 880, 1.45, -1, coat="#c8c0a8", hair="#8a6a3a", style="short", moust="#8a6a3a")
    return b


def castle_ruins():
    b = travel_hills(540, "#8ab8dc", "#f0e8d0") + rect(0, 560, W, 340, "#6a8a50")
    b += path("M600 560 L600 260 L660 260 L660 300 L720 300 L720 260 L780 260 L780 560 Z", "#8a8478") + path("M780 560 L780 360 L860 340 L900 400 L980 380 L1000 560 Z", "#7a7468") + rect(470, 420, 140, 140, "#8a8478") + "".join(rect(x, 330, 30, 40, "#8a8478") for x in (480, 540)) + rect(660, 380, 40, 80, "#3a3a44", 20)
    b += path("M0 900 L0 700 C300 640 600 690 800 760 C1100 820 1400 760 1600 700 L1600 900 Z", "#5a7a44") + tufts(540, 720, 880, 30, "#a8c060")
    b += masha(700, 890, 1.6, 1, dress="#f2eadc", tilt=-4, arm=[(30, 50), (60, 40)]) + sergei(940, 890, 1.65, -1, coat="#5a5a6c", arm=[(-20, 50), (-50, 40)])
    return b


def castle_path():
    b = travel_hills(550, "#8ab8dc", "#f0e8d0") + rect(0, 540, W, 360, "#5a7a44") + path("M520 900 C600 760 800 660 1000 600 L1100 600 C960 700 900 780 1100 900 Z", "#b8a880")
    b += path("M1060 300 L1060 150 L1110 150 L1110 190 L1160 190 L1160 150 L1210 150 L1210 300 Z", "#8a8478") + rect(1100, 220, 30, 60, "#3a3a44", 14) + "".join(tree(x, 700, 400, seed=i + 56, leaf=("#3a6a34", "#4a7a3c", "#2a5a2c")) for i, x in enumerate((140, 300, 1500)))
    b += masha(760, 890, 1.55, 1, dress="#f2eadc", tilt=-4, arm=[(30, 50), (60, 60)]) + sergei(980, 890, 1.6, 1, coat="#5a5a6c", arm=[(-20, 50), (-40, 70)])
    return b


def the_button():
    b = castle_path() if False else travel_hills(560, "#8ab8dc", "#f0e8d0") + rect(0, 540, W, 360, "#5a7a44") + path("M0 900 L0 760 C400 700 900 740 1600 700 L1600 900 Z", "#b8a880")
    b += masha(560, 890, 1.9, 1, dress="#f2eadc", tilt=-6, arm=[(30, 60), (70, 40)], arm2=[(10, 70), (30, 90)]) + sergei(1080, 890, 1.9, -1, coat="#5a5a6c", tilt=8, arm=[(-30, 80), (-50, 130)])
    b += g(circ(0, 0, 14, "#c8a046") + circ(0, 0, 9, "none", f'stroke="#8a6a2a" stroke-width="2"') + circ(-3, -3, 2, "#8a6a2a") + circ(3, -3, 2, "#8a6a2a"), 840, 620, 1.8)
    return b


def night_train():
    b = starsky(57, 80, 600, "#0a0e2c", "#2a3058") + moon(1300, 150, 44) + hill(600, "#14201e", 58, 24) + rect(0, 560, W, 340, "#14201e")
    b += rect(0, 700, W, 20, "#2a2a34") + "".join(rect(x, 720, 12, 20, "#3a2a1c") for x in range(0, W, 60)) + rect(0, 150, W, 560, "#3a2a34") + rect(0, 150, W, 40, "#2a1a24")
    for i in range(4):
        b += rect(100 + i * 380, 260, 280, 250, "#06061a") + rect(100 + i * 380, 260, 280, 250, "#2a2c58", 0, op(.8)) + rect(100 + i * 380, 260, 280, 20, "#17121a")
    b += rect(0, 540, W, 160, "#4a3a34") + rect(0, 540, W, 14, "#8a6a3a") + sofa(300, 800, 420, "#4a2a34") if False else rect(0, 540, W, 160, "#4a3a34") + rect(0, 540, W, 14, "#8a6a3a")
    b += masha(600, 880, 1.4, 1, sit=True, dress="#e0e4ec", seat="#4a2a34", tilt=6, arm=[(30, 40), (50, 60)]) + sergei(1000, 880, 1.45, -1, sit=True, seat="#4a2a34", arm=[(-30, 40), (-50, 60)]) + glow(800, 620, 500, "#ffc873", .3)
    b += g(circ(0, 0, 40, "#e8e0d8") + circ(0, 0, 40, "none", 'stroke="#c8a046" stroke-width="3"'), 800, 300, 1.0) if False else ""
    return b


def heidelberg_hotel():
    b = wall("#a89a7a", "#988a6a", "#3a251c", 660) + window(1060, 100, 360, 420, ("#aebcc8", "#dce0dc"), rain=False, seed=59, curtain="#7a4a3a", garden=True) + rug(800, 840, 1200, "#6a3a3c")
    b += table(600, 700, 420, 150, "#4a2e1c") + g(rect(-60, -10, 120, 10, "#e8e0d0") + rect(-6, -90, 12, 80, "#3a5a4a") + circ(0, -96, 22, "#e8c860"), 600, 700, 1.0) + bed(300, 860, 1.0, quilt="#5a6a7a")
    b += masha(860, 890, 1.55, 1, sit=True, dress="#e0e4ec", seat="#4a2e1c", tilt=-4, arm=[(30, 40), (60, 60)]) + sergei(1250, 890, 1.6, -1, coat="#5a5a6c", arm=[(-30, 50), (-40, 70)])
    return b


def cold_house():
    b = sky("grey", 520) + hill(500, "#9aa4a0", 600, 14) + vgrad(0, 520, W, 380, "#aab4a8", "#8a9488") + estate(800, 720, 1.8, snow=False, lit=False)
    b += "".join(birch(x, y, h, leaf=("#c89a30", "#b88a28", "#d8a840"), seed=i + 95) for i, (x, y, h) in enumerate(((120, 740, 460), (280, 700, 400), (1480, 740, 480), (1340, 700, 400)))) + "".join(path(f"M{x} {y} q10 -10 20 0 q-10 6 -20 0", "none", "#c89a30", 4) for x, y in ((420, 800), (700, 850), (1100, 820), (1260, 780)))
    b += masha(560, 890, 1.55, 1, dress="#4a4a5a", tilt=-4, arm=[(30, 40), (50, 60)]) + sergei(740, 890, 1.6, 1, coat="#3a3a4c", arm=[(-10, 60), (-20, 80)]) + grigory(1100, 890, 1.45, -1, arm=[(-20, 60), (-40, 50)]) + katya(1300, 890, 1.4, -1, arm=[(-30, 50), (-50, 40)])
    return b


def two_cots():
    b = wall("#7a7458", "#6a644a", "#3a251c", 660) + window(1200, 110, 220, 300, ("#e8c490", "#f8e8c0"), rain=False, curtain="#6a4a50", garden=True) + rug(800, 850, 1000, "#4a3a44")
    b += g(rect(-110, -60, 220, 30, "#4a2e1c", 4) + rect(-110, -100, 220, 40, "#d8c8a8", 8) + rect(-110, -100, 40, 70, "#4a2e1c"), 360, 860, 1.4) + g(rect(-110, -60, 220, 30, "#4a2e1c", 4) + rect(-110, -100, 220, 40, "#d8c8a8", 8) + rect(-110, -100, 40, 70, "#4a2e1c"), 760, 860, 1.4)
    b += masha(1020, 890, 1.65, -1, dress="#4a4a5a", tilt=-6, arm=[(-20, 60), (-30, 90)], arm2=[(-10, 70), (-10, 100)]) + sergei(1320, 890, 1.65, -1, coat="#3a3a4c", arm=[(-20, 60), (-30, 90)])
    return b


def masha_piano():
    b = room("#8a8460", "#7c7656", lit=True, seed=61, rugcol="#5a2a3c") + piano(560, 800, 1.6) + paper_sheet(500, 450, 100, 120)
    b += masha(380, 890, 1.65, 1, sit=True, dress="#e8e0d8", seat="#4a2e1c", tilt=-4, arm=[(40, 50), (110, 30)], arm2=[(30, 60), (100, 40)]) + sergei(1120, 890, 1.65, -1, sit=True, seat="#4a2e1c", tilt=8, arm=[(-30, 60), (-50, 70)])
    return b


def terrace_before_rain():
    b = terrace_scene("grey", seed=620) + rect(0, 0, W, H, "#2a3040", 0, op(.15)) + "".join(ell(x, y, 260, 60, "#4a525e", op(.8)) for x, y in ((300, 140), (900, 100), (1400, 180)))
    b += masha(640, 890, 1.65, 1, sit=True, dress="#e8e0d8", seat="#4a2e1c", tilt=-4, arm=[(30, 40), (60, 50)]) + sergei(1100, 890, 1.65, -1, sit=True, seat="#4a2e1c", arm=[(-30, 40), (-60, 50)])
    return b


def rain_on_terrace():
    b = terrace_scene("storm", seed=630) + "".join(line(x, y, x - 14, y + 50, "#cfe0f0", 2, op(.55)) for x, y in [(i * 47 % W, (i * 91) % H) for i in range(170)])
    b += masha(600, 890, 1.7, 1, dress="#e8e0d8", tilt=-4, arm=[(30, 50), (60, 30)]) + sergei(1040, 890, 1.7, -1, arm=[(-30, 50), (-50, 40)], coat="#3a3a4c") + ell(800, 880, 600, 20, "#9ab0c8", op(.35))
    return b


def tears_on_bench():
    b = sky("storm", 520) + hill(500, "#3a5a40", 640, 20) + lawn(520, 64, ("#4a6a40", "#2a4a30")) + "".join(tree(x, 760, 560, seed=i + 64, leaf=("#3a5a34", "#4a6a3c", "#2a4a2c")) for i, x in enumerate((120, 1480)))
    b += g(rect(-170, -50, 340, 16, "#5a3a24", 4) + rect(-170, -130, 340, 14, "#5a3a24", 4) + rect(-150, -34, 14, 34, "#3a2a1c") + rect(136, -34, 14, 34, "#3a2a1c"), 800, 850, 1.7)
    b += masha(700, 850, 1.55, 1, sit=True, dress="#e8e0d8", tilt=26, arm=[(10, 70), (0, 100)], arm2=[(10, 80), (-10, 110)]) + sergei(980, 850, 1.55, -1, sit=True, tilt=12, arm=[(-30, 60), (-50, 80)]) + "".join(line(x, y, x - 10, y + 40, "#cfe0f0", 2, op(.4)) for x, y in [(i * 53 % W, (i * 71) % 500) for i in range(60)])
    return b


def covering_face():
    b = tears_on_bench()
    b += rect(0, 0, W, H, "#1a1a30", 0, op(.15)) + masha(840, 850, .0, 1) if False else tears_on_bench() + rect(0, 0, W, H, "#1a1a30", 0, op(.2))
    return b


def after_storm_talk():
    b = sky("evening", 560) + glow(1100, 480, 600, "#ffe0a0", .5) + hill(540, "#4a6a40", 650, 20) + lawn(560, 65, ("#5a8a44", "#2a4a30"), True) + "".join(ell(x, y, 160, 26, "#f4d8a0", op(.7)) for x, y in ((300, 160), (800, 120), (1250, 200)))
    b += "".join(tree(x, 780, 560, seed=i + 66, leaf=("#3a6a34", "#4a7a3c", "#2a5a2c")) for i, x in enumerate((100, 1500))) + g(rect(-170, -50, 340, 16, "#5a3a24", 4) + rect(-170, -130, 340, 14, "#5a3a24", 4), 800, 860, 1.7)
    b += masha(710, 850, 1.55, 1, sit=True, dress="#e8e0d8", tilt=-4, arm=[(30, 40), (60, 60)]) + sergei(960, 850, 1.55, -1, sit=True, arm=[(-30, 40), (-60, 50)])
    return b


def nurse_with_vanya():
    b = terrace_scene("warm", seed=670) + nurse(520, 890, 1.65, 1, arm=[(30, 60), (60, 70)]) + g(rect(-24, -60, 48, 60, "#f0e8d8", 12) + circ(0, -74, 24, "#e4b89a") + path("M-20 -88 q20 -24 40 0", "#c8a060"), 600, 800, 1.2)
    b += masha(1020, 890, 1.65, -1, dress="#e8e0d8", tilt=-4, arm=[(-30, 50), (-60, 70)]) + sergei(1320, 890, 1.6, -1, coat="#5a5a6c", arm=[(-20, 60), (-30, 80)])
    return b


def baby_smiles():
    b = wall("#b8b098", "#a8a088", "#4a3a2c", 660) + window(1200, 110, 220, 300, ("#e8c490", "#f8e8c0"), rain=False, curtain="#a08a70", garden=True) + rug(800, 850, 1000, "#7a6a5a")
    b += g(rect(-120, -120, 240, 90, "#6a4a2c", 12) + rect(-110, -112, 220, 74, "#f4efe4", 10) + circ(-30, -90, 36, "#e4b89a") + path("M-60 -110 q30 -34 60 0", "#c8a060") + circ(-40, -90, 3, INK) + circ(-20, -90, 3, INK) + path("M-42 -76 q12 12 24 0", "none", "#a8342c", 3) + path("M-10 -80 L90 -80 L90 -40 L-10 -40 Z", "#d8c8e0"), 700, 860, 1.7)
    b += masha(960, 890, 1.65, -1, dress="#e8e0d8", tilt=14, arm=[(-30, 60), (-70, 80)], arm2=[(-10, 70), (-20, 100)]) + sergei(1160, 890, 1.6, -1, coat="#5a5a6c", tilt=8, arm=[(-20, 60), (-40, 80)]) + nurse(400, 890, 1.45, 1)
    return b + glow(700, 760, 380, "#ffe0a0", .3)


# ================================================================ registry
SCENES = {
    "01_winter_house": winter_house, "01b_masha_alone_room": masha_alone_room, "02_sergei_arrives": sergei_arrives, "03_evening_tea": evening_tea, "04_piano_adagio": piano_adagio,
    "04b_talk_by_the_lamp": talk_by_the_lamp, "04c_hall_farewell": hall_farewell, "05_spring_garden": spring_garden, "06_terrace_tea": terrace_tea, "07_bat_dusk": bat_dusk,
    "08_nightingales": nightingales, "09_summer_talks": summer_talks, "09b_simple_coquetry": simple_coquetry, "10_practising_music": practising_music, "11_masha_bed_night": masha_bed_night,
    "12_harvest_bench": harvest_bench, "13_wild_delight": wild_delight, "14_fruit_garden_wall": fruit_wall, "15_cherry_tree_shed": cherry_shed, "16_terrace_love_talk": terrace_love_talk,
    "17_mozart_by_candlelight": mozart_candlelight, "18_moonlit_garden": moonlit_garden, "19_dawn_after_moonlight": dawn_after, "20_country_church": country_church,
    "21_masha_at_the_window": masha_at_the_window, "22_birthday_morning": birthday_morning, "23_terrace_declaration": terrace_declaration, "23b_a_and_b_story": a_and_b_story,
    "24_tears_on_the_terrace": tears_on_terrace, "25_wedding_linen": wedding_linen, "26_rainy_window_corner": lambda: rainy_corner(0), "26b_confession_corner": lambda: rainy_corner(1),
    "27_frost_morning": frost_morning, "29_cobwebs_field_path": cobweb_path, "30_wedding_church": wedding_church, "32_nikolskoe_winter": nikolskoe_winter, "34_old_house_rooms": old_house_rooms,
    "35_samovar_tea": samovar_tea, "36_midnight_supper": midnight_supper, "37_snowed_in": snowed_in, "38_sulking_on_the_sofa": sulking_sofa, "39_quarrel_in_the_study": quarrel_study,
    "39b_but_in_what_way": but_in_what_way, "40_walking_in_step": walking_in_step, "41_petersburg_street": petersburg_street, "42_masha_in_society": masha_in_society, "43_the_ball": ball,
    "44_sleigh_home_from_ball": sleigh_home, "45_packed_trunks": packed_trunks, "46_husband_pacing": husband_pacing, "47_the_quarrel": the_quarrel, "47b_loathsome": loathsome,
    "48_masha_weeps": masha_weeps, "49_the_rout": the_rout, "50_cousin_carriage_home": cousin_carriage, "51_two_separate_worlds": two_separate_worlds, "51b_alone_with_husband": alone_with_husband,
    "52_nursery_in_ballgown": nursery_ballgown, "53_baden_promenade": baden_promenade, "54_castle_ruins": castle_ruins, "55_castle_path": castle_path, "55b_the_button": the_button,
    "56_night_train": night_train, "57_heidelberg_hotel": heidelberg_hotel, "58_cold_house_nikolskoe": cold_house, "59_pokrovskoe_two_cots": two_cots, "60_masha_at_the_piano": masha_piano,
    "61_terrace_before_the_rain": terrace_before_rain, "62_the_rain_on_the_terrace": rain_on_terrace, "63_tears_on_the_bench": tears_on_bench, "63b_covering_her_face": covering_face,
    "64_after_the_storm_talk": after_storm_talk, "65_nurse_with_vanya": nurse_with_vanya, "66_baby_vanya_smiles": baby_smiles,
}


# ---------------------------------------------------------------- covers (3000x3000)
def cover(lang="en"):
    S = 3000
    b = f'<rect width="{S}" height="{S}" fill="#1c1a12"/>' + vgrad(0, 0, S, 2300, "#2a3a5a", "#c8785a", "#f4cc8a")
    r = R(401)
    b += "".join(circ(r.uniform(0, S), r.uniform(0, 900), r.uniform(2, 4), "#f4e8d8", op(f"{r.uniform(.3, .8):.2f}")) for _ in range(50))
    b += circ(2300, 1250, 150, "#fff0c0") + glow(2300, 1250, 700, "#ffe8a0", .3)
    b += path("M0 2050 C600 1980 1200 2050 1800 2000 C2300 1960 2700 2020 3000 1990 L3000 3000 L0 3000 Z", "#2a3a22") + vgrad(0, 2400, S, 600, "#34462a", "#10160c")
    b += g(estate(0, 0, 1.0, lit=True), 1500, 2060, 3.0) + glow(1500, 1800, 1100, "#ffc873", .2)
    b += g(masha(0, 0, 1, 1, dress="#f4efe4", tilt=-3, arm=[(30, 50), (60, 60)]), 1120, 3000, 3.0) + g(sergei(0, 0, 1, -1, coat="#34344a", arm=[(-20, 50), (-40, 60)]), 1900, 3000, 3.0)
    b += g(lilac(0, 0, 2.6, seed=9), 300, 2500, 1.0) + g(lilac(0, 0, 2.6, ("#8a6ab0", "#a07ac8", "#7a5aa0"), 12), 2760, 2500, 1.0)
    if lang == "ru":
        a, t, sub = "ЛЕВ ТОЛСТОЙ", [("Семейное", 330), ("счастие", 330)], ["РОМАН · 1859"]
    else:
        a, t, sub = "LEO TOLSTOY", [("Family", 330), ("Happiness", 330)], ["A NOVEL · 1859"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="250" font-size="100" letter-spacing="30" fill="{GOLD}">{a}</text>'
    y = 560
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="#fbf4e2">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y + 130 + k * 120}" font-size="78" letter-spacing="14" fill="#fbf4e2" opacity=".9">{w}</text>'
    return svg(b + txt + "</g>", S, S, False)


NAMES = SCENES


def write(name, body):
    artlib._ids[0] = 0
    os.makedirs("art", exist_ok=True)
    open(f"art/{name}.svg", "w").write(svg(body))


if __name__ == "__main__":
    import sys
    want = sys.argv[1:]
    for n, fn in SCENES.items():
        if want and n not in want:
            continue
        write(n, fn())
    if not want or "covers" in want:
        write("cover", cover("en")); write("cover_ru", cover("ru"))
    print(len(SCENES), "pictures + covers")

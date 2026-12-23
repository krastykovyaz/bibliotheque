#!/usr/bin/env python3
"""The illustrations of Dubrovsky: art/*.svg (1600x900) and the two covers (3000x3000). Flat colour figures, one look per person:
Troekurov stout, grey-brown hair, dark green coat; old Andrei Dubrovsky lean, white hair, brown coat; Vladimir young, dark hair, dark green coat (as Deforge: brown frock coat);
Masha slim, fair, pale dress; Shabashkin thin clerk in black; Arkhip the blacksmith with a beard and a leather apron; Prince Vereisky old, grey, blue coat.
The fire is a distant glow with small figures, the shot and the stroke are never shown. Run in this folder: writes art/*.svg (render.py makes the PNGs)."""
import math, os
import artlib
from artlib import *


def troek(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2f4a3a"); return man(x, y, s, flip, hair="#6a5a4a", style="short", moust="#5a4a3a", wide=1.45, tall=1.02, **k)
def andrei(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#5a4636"); return man(x, y, s, flip, hair="#e4e0d8", style="short", moust="#e4e0d8", wide=.9, tall=.98, **k)
def vlad(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#26382e"); return man(x, y, s, flip, hair="#2a1e18", style="short", wide=.85, tall=1.04, **k)
def deforge(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#6a4a34"); return man(x, y, s, flip, hair="#2a1e18", style="short", moust="#2a1e18", wide=.9, tall=1.04, **k)
def masha(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#e4dccb"); return woman(x, y, s * .98, flip, hair="#9a7442", style="bun", **k)
def shab(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#1c1a20"); return man(x, y, s, flip, hair="#4a3a2a", style="short", wide=.7, tall=1.0, **k)
def arkhip(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#6a4a2c"); return man(x, y, s, flip, hair="#3a2a1c", style="short", beard=("#3a2a1c", 70), wide=1.3, apron=True, **k)
def prince(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3a5078"); return man(x, y, s, flip, hair="#cfcfd0", style="bald", moust="#cfcfd0", wide=1.05, **k)
def peasant(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#7a6a56"); return man(x, y, s, flip, hair="#5a4026", style="short", beard=("#5a4026", 56), wide=1.0, shirt="#c8bca4", **k)
def robber(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3a3a3e"); return man(x, y, s, flip, hair="#2a2018", style="short", beard=("#2a2018", 50), wide=1.1, **k)
def nanny(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#6a5a74"); return woman(x, y, s, flip, hair="#bdb8b0", style="scarf", wide=1.2, **k)
def lady(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#8a4a5a"); return woman(x, y, s, flip, hair="#4a3424", style="bun", wide=1.2, **k)
def officer(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3a5a4a"); return man(x, y, s, flip, hair="#6a4a2a", style="short", moust="#6a4a2a", **k)
def boy(x, y, s=1.0, flip=1, col="#7a5a3a"): return child(x, y, s, flip, col, "#c8a060")
def spitsyn(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#6a5a2a"); return man(x, y, s * .86, flip, hair="#8a7a5a", style="bald", wide=1.4, tall=.9, **k)
def clerk(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2a2a32"); return man(x, y, s, flip, hair="#4a3a2a", style="short", wide=.85, **k)
def dog(x, y, s=1.0, flip=1, col="#8a6a44"):
    b = ell(0, -34, 40, 20, col) + circ(44, -50, 18, col) + path("M52 -56 L74 -48 L54 -42 Z", "#5a4026") + path("M40 -64 L34 -86 L52 -66 Z", "#5a4026") + circ(50, -54, 2.5, INK) + "".join(rect(a, -22, 8, 24, col, 3) for a in (-28, -12, 14, 26)) + path("M-40 -42 q-18 -14 -10 -32", "none", col, 6)
    return g(b, x, y, s, flip)
def bear(x, y, s=1.0, flip=1):
    b = ell(0, -96, 90, 66, "#4a3424") + circ(86, -122, 40, "#4a3424") + circ(76, -158, 14, "#4a3424") + circ(100, -158, 14, "#4a3424") + ell(112, -112, 18, 14, "#8a6a4a") + circ(98, -128, 3.5, INK)
    b += "".join(rect(a, -64, 26, 64, "#3a281c", 10) for a in (-70, -40, 28, 56))
    return g(b, x, y, s, flip)
def fire(x, y, s=1.0, o=1):
    b = glow(0, -40, 160, "#ff9a3a", .7) + path("M0 0 C-40 -20 -34 -70 -8 -100 C-6 -70 8 -64 14 -90 C44 -60 40 -18 0 0 Z", "#ff8a28") + path("M0 0 C-18 -14 -14 -44 2 -62 C10 -40 22 -28 0 0 Z", "#ffd04a")
    return g(b, x, y, s)
def coach(x, y, s=1.0, flip=1, col="#3a4a6a"):
    b = rect(-120, -190, 240, 130, col, 14) + rect(-100, -170, 80, 70, "#e8d8a8", 6) + rect(10, -170, 80, 70, "#e8d8a8", 6) + rect(-130, -64, 260, 12, "#2a1c14")
    b += "".join(circ(a, -30, 42, "#1c1410") + circ(a, -30, 30, "#8a6a3a") + circ(a, -30, 8, "#1c1410") for a in (-80, 80))
    b += path("M120 -150 L200 -130 L200 -100 L120 -90 Z", "#2a1c14")
    return g(b, x, y, s, flip)
def telega(x, y, s=1.0, flip=1):
    b = rect(-110, -100, 220, 28, "#7a5a36") + "".join(circ(a, -36, 38, "#2a1c14") + circ(a, -36, 28, "#8a6a3a") + circ(a, -36, 6, "#2a1c14") for a in (-70, 70)) + path("M110 -90 L210 -70", "none", "#3a2a1c", 8)
    return g(b, x, y, s, flip)
def isba(x, y, s=1.0, lit=False):
    b = rect(-120, -110, 240, 110, "#7a5a36") + "".join(line(-120, -110 + i * 22, 120, -110 + i * 22, "#5a3e24", 3) for i in range(5)) + path("M-150 -104 L0 -190 L150 -104 Z", "#a8884a") + rect(-24, -86, 48, 48, "#ffc873" if lit else "#3a2e28") + rect(40, -80, 50, 80, "#4a3220")
    return g(b, x, y, s)
def church(x, y, s=1.0, lit=False):
    b = rect(-120, -190, 240, 190, "#ece6d6") + path("M-130 -188 L0 -270 L130 -188 Z", "#6a4a3a") + rect(-26, -380, 52, 120, "#ece6d6") + path("M-34 -376 L0 -440 L34 -376 Z", "#4a6a5a") + circ(0, -452, 10, GOLD)
    b += rect(-30, -110, 60, 110, "#5a3a26") + "".join(rect(a, -150, 22, 46, "#ffd890" if lit else "#4a4a58") for a in (-96, 76))
    return g(b, x, y, s)
def manor(x, y, s=1.0, lit=False, wall_="#e2d6b4", roof="#6a3a2c"):
    b = rect(-300, -190, 600, 190, wall_) + path("M-330 -186 L-230 -290 L230 -290 L330 -186 Z", roof)
    b += "".join(rect(a, -150, 36, 66, "#ffc873" if lit else "#4a5060") + line(a + 18, -150, a + 18, -84, wall_, 3) for a in range(-260, 260, 68) if abs(a) > 40)
    b += rect(-130, -230, 260, 40, wall_) + "".join(rect(a, -190, 22, 190, "#f6f0dc") for a in (-120, -60, 0, 60, 98)) + path("M-150 -190 L0 -250 L150 -190 Z", "#f6f0dc") + rect(-32, -90, 64, 90, "#4a3024")
    return g(b, x, y, s)
def fence(y, n=22, col="#6a4a2c", x0=0, step=80):
    return "".join(rect(x0 + i * step, y - 70, 18, 70, col) for i in range(n)) + rect(x0, y - 52, n * step, 10, col) + rect(x0, y - 22, n * step, 10, col)
def birch(x, base, h):
    b = path(f"M{x-10} {base} L{x-6} {base-h} L{x+6} {base-h} L{x+10} {base} Z", "#e8e4dc")
    b += "".join(rect(x - 9, base - h * f, 18, 5, "#2a2a2a") for f in (.15, .35, .55, .78))
    r = R(int(x))
    b += "".join(ell(x + r.uniform(-.2, .2) * h, base - h + r.uniform(-.1, .12) * h, r.uniform(.08, .13) * h, r.uniform(.06, .09) * h, r.choice(["#8aa24a", "#a8b85a", "#6a8a3a"])) for _ in range(12))
    return b
def fir(x, base, h, col="#1f3a2c"):
    return "".join(path(f"M{x-h*.22*(1-i*.17):.0f} {base-h*i*.2:.0f} L{x} {base-h*(i*.2+.34):.0f} L{x+h*.22*(1-i*.17):.0f} {base-h*i*.2:.0f} Z", col) for i in range(5)) + rect(x - 6, base, 12, 14, "#2a1c14")
def forest(seed, n=14, y=700, col="#1f3a2c", hmin=300, hmax=520):
    r = R(seed)
    return "".join(fir(r.uniform(-20, W + 20), y + r.uniform(-20, 60), r.uniform(hmin, hmax), col) for _ in range(n))
def ground(y, c1="#6a7a3c", c2="#3e4a24", seed=4):
    return vgrad(0, y, W, H - y, c1, c2) + tufts(seed, y + 20, H - 10, 26, "#2a3a1a")
def day(h=520, top="#8cb4d8", bot="#e8e2cc"): return vgrad(0, 0, W, h, top, bot)
def dusk(h=540): return vgrad(0, 0, W, h, "#4a3a6a", "#e89a5a")
def starsky(seed, n=70, h=520, top="#0d1030", bot="#2a2c58"):
    r = R(seed)
    return vgrad(0, 0, W, h, top, bot) + "".join(circ(r.uniform(0, W), r.uniform(0, h - 60), r.uniform(1.2, 3), "#f4efe0", op(f"{r.uniform(.4, 1):.2f}")) for _ in range(n))
def night(seed=7, h=560): return starsky(seed, 80, h, "#080a20", "#232850")
def moon(x, y, r=60): return circ(x, y, r, "#f4ecd0") + glow(x, y, r * 5, "#f4ecd0", .25)
def snowfall(seed, n=140):
    r = R(seed); return "".join(circ(r.uniform(0, W), r.uniform(0, H), r.uniform(2, 4), "#fff", op(f"{r.uniform(.4, .9):.2f}")) for _ in range(n))
def icon(x, y, s=1.0):
    return g(rect(-40, -60, 80, 120, "#5a3a24", 6) + rect(-32, -52, 64, 104, "#c8a050", 4) + circ(0, -20, 18, "#e4b89a") + path("M-26 50 C-26 10 26 10 26 50 Z", "#8a2a2a"), x, y, s)
def table_set(x, y, w=700): return table(x, y, w, 190, "#efe8d6")
def sparks(seed, x, y, n=30, spread=300):
    r = R(seed); return "".join(circ(x + r.uniform(-spread, spread), y - r.uniform(0, 380), r.uniform(2, 5), "#ffb040", op(f"{r.uniform(.4, 1):.2f}")) for _ in range(n))
def room(col="#8a8460", stripe="#7c7656", lit=False, night_=False, win=True, seed=1, rugcol="#5a2a3c", curtain="#6a3040"):
    b = wall(col, stripe, "#3a251c", 640)
    if win: b += window(1090, 100, 300, 360, ("#0e1230", "#2a2c58") if night_ else ("#aebcc8", "#dce0dc"), rain=False, seed=seed, curtain=curtain, garden=not night_)
    b += rug(760, 830, 700, rugcol)
    if lit: b += glow(800, 420, 620, "#ffc873", .35)
    return b
def paper(x, y, w, h, rot=0, text=True, col="#f1ead6"):
    b = rect(0, 0, w, h, col, 3, 'stroke="#c8bc9c" stroke-width="2"')
    if text: b += "".join(line(12, 16 + i * 12, w - 12 - (i % 3) * 14, 16 + i * 12, "#5a4a3a", 2, op(.6)) for i in range(int((h - 20) / 12)))
    return f'<g transform="translate({x} {y}) rotate({rot})">{b}</g>'
def chair(x, y, s=1.0, col="#4a2e1c", flip=1):
    return g(rect(-40, -90, 80, 14, col, 5) + rect(-38, -76, 10, 76, col) + rect(28, -76, 10, 76, col) + rect(-42, -200, 12, 118, col, 5), x, y, s, flip)
def bed(x, y, s=1.0, quilt="#6a2c34", sheet="#e6dfcf", flip=1):
    return g(rect(-180, -120, 360, 34, "#4a2e1c", 6) + rect(-190, -190, 16, 190, "#4a2e1c") + rect(174, -150, 16, 150, "#4a2e1c") + rect(-170, -150, 340, 70, sheet, 14) + path("M-60 -140 C-20 -170 140 -170 170 -140 L170 -86 L-60 -86 Z", quilt) + ell(-120, -154, 52, 20, "#f4efe2"), x, y, s, flip)
def desk(x, y, s=1.0, col="#4a2e1c"):
    return g(rect(-200, 0, 400, 22, col, 4) + rect(-184, 22, 22, 150, col) + rect(162, 22, 22, 150, col), x, y, s)
def shelf(x, y, w, rows=3):
    b = rect(x, y, w, rows * 110 + 14, "#3a2418")
    r = R(int(x + y))
    for k in range(rows):
        b += rect(x + 8, y + 8 + k * 110 + 100, w - 16, 8, "#5a3a24")
        xx = x + 14
        while xx < x + w - 30:
            bw, bh = r.uniform(18, 34), r.uniform(60, 92)
            b += rect(xx, y + 8 + k * 110 + 100 - bh, bw, bh, r.choice(["#7a2a2a", "#2a4a6a", "#6a5a2a", "#3a5a3a", "#5a3a5a"])); xx += bw + 3
    return b
def sky_hills(sky=None, far="#7a9a8a", near="#5a7a44", y=520):
    return (sky or day()) + hill(y - 30, far, 11, 30) + hill(y + 30, near, 12, 24)
def mansion_wide(lit=False): return manor(1090, 640, 1.0, lit)
def peasants(n, seed, y=840, x0=100, x1=1500, s=1.4):
    r = R(seed); b = ""
    for i in range(n): b += peasant(r.uniform(x0, x1), y + r.uniform(-30, 40), s * r.uniform(.9, 1.05), r.choice([1, -1]), coat=r.choice(["#7a6a56", "#6a5a46", "#8a7a66", "#5a5a50"]))
    return b

# ================================================================= chapter I-II
def troekurov_manor():
    b = sky_hills(day(480, "#9cc4e0", "#f0e8d0"), y=520) + ground(580, "#7a8c48", "#4a5a2a", 3) + manor(800, 640, 1.9, False) + fence(850, 10, x0=0)
    b += troek(1180, 880, 1.7, -1, arm=[(-30, 80), (-60, 100)]) + dog(300, 860, 1.4) + dog(430, 880, 1.3, -1, "#6a5a4a")
    return b
def two_neighbours():
    b = room("#8a7c58", "#7a6c4a", lit=True, seed=2) + table_set(800, 640, 560) + "".join(cup(x, 634) for x in (640, 960)) + plate(800, 626)
    b += troek(430, 900, 1.75, 1, sit=True, seat="#4a2e1c", arm=[(40, 60), (90, 70)]) + andrei(1180, 900, 1.75, -1, sit=True, seat="#4a2e1c", arm=[(-30, 60), (-70, 60)])
    return b
def kennel():
    b = sky_hills(day(), y=500) + ground(560, "#6a7c3c", "#3e4a24", 5) + rect(180, 360, 1240, 360, "#7a5a36") + "".join(line(180, 360 + i * 40, 1420, 360 + i * 40, "#5a3e24", 4) for i in range(9)) + path("M150 366 L800 230 L1450 366 Z", "#a8884a")
    b += rect(220, 520, 160, 200, "#2a1c14") + rect(420, 520, 160, 200, "#2a1c14") + rect(1180, 520, 160, 200, "#2a1c14")
    b += "".join(dog(x, 880 - (i % 3) * 20, 1.2 + (i % 2) * .2, -1 if i % 2 else 1, c) for i, (x, c) in enumerate(((240, "#8a6a44"), (480, "#c8c0b0"), (700, "#5a4a3a"), (960, "#a8825a"), (1220, "#6a5a4a"), (1420, "#c8b898"))))
    b += troek(830, 900, 1.7, 1, arm=[(50, 60), (100, 20)]) + peasant(1100, 900, 1.4, -1)
    return b
def the_letter():
    b = room("#7a6c4c", "#6c5e40", lit=True, seed=3) + desk(800, 640, 1.2) + lamp(900, 640, 1.1) + paper(640, 600, 150, 38, -4, True)
    b += troek(480, 900, 1.8, 1, arm=[(50, 70), (110, 50)], arm2=[(10, 80), (40, 110)]) + shab(1180, 900, 1.8, -1, arm=[(-40, 70), (-90, 80)])
    return b
def shabashkin():
    b = room("#6a6a50", "#5c5c44", lit=True, seed=4, win=False) + glow(800, 420, 600, "#ffc873", .3)
    b += table_set(800, 650, 600) + paper(660, 614, 120, 34, -3) + paper(860, 616, 110, 32, 4) + shab(560, 900, 1.9, 1, tilt=4, arm=[(50, 60), (100, 30)]) + troek(1190, 900, 1.8, -1, arm=[(-30, 80), (-50, 110)])
    return b
def petitions():
    b = room("#7a7050", "#6c6244", lit=True, seed=5, win=False) + desk(800, 640, 1.2)
    b += "".join(paper(500 + i * 130, 590 - (i % 2) * 14, 110, 64, (-8, 5, -3, 9, -6)[i]) for i in range(5)) + shab(520, 900, 1.8, 1, tilt=-4, arm=[(50, 60), (100, 70)]) + clerk(1180, 900, 1.6, -1, arm=[(-30, 80), (-70, 70)])
    return b
def courtroom():
    b = wall("#8a8a74", "#7c7c66", "#4a3a2c", 640) + frame(660, 90, 280, 230, "#3a3a30") + path("M770 150 L830 120 L890 150 L830 240 Z", "#c8a050") + rect(500, 560, 600, 100, "#4a2e1c") + rect(540, 650, 520, 14, "#3a2418")
    b += clerk(640, 640, 1.5, 1, tilt=3) + clerk(960, 640, 1.5, -1) + shab(800, 640, 1.5, 1) + clerk(250, 900, 1.8, 1, arm=[(40, 70), (60, 100)]) + paper(380, 780, 90, 60, 10)
    b += andrei(1230, 900, 1.8, -1, arm=[(-30, 80), (-50, 100)]) + paper(740, 560, 120, 60, 0)
    return b
def decree_paper():
    b = wall("#7a7a64", "#6c6c58", "#4a3a2c", 640) + desk(800, 640, 1.6) + paper(600, 560, 400, 96, -2, True, "#f6efd8") + rect(900, 560, 36, 36, "#a02a2a") + circ(918, 578, 12, "#c04040")
    b += clerk(500, 900, 1.8, 1, tilt=6, arm=[(60, 60), (100, 0)]) + andrei(1180, 900, 1.8, -1, tilt=-4, arm=[(-50, 60), (-100, 30)])
    return b
def deed_of_sale():
    b = room("#7a7660", "#6c6850", lit=True, seed=6) + desk(800, 660, 1.3) + paper(640, 600, 320, 60, -2, True, "#f6efd8") + shelf(120, 140, 260, 3)
    b += andrei(520, 900, 1.8, 1, tilt=4, arm=[(50, 70), (110, 40)]) + clerk(1130, 900, 1.8, -1, arm=[(-40, 70), (-80, 60)]) + shab(1400, 900, 1.6, -1)
    return b
def the_judgment():
    b = wall("#8a8a74", "#7c7c66", "#4a3a2c", 640) + rect(480, 520, 640, 130, "#4a2e1c") + frame(700, 100, 200, 160, "#4a4a40")
    b += clerk(580, 650, 1.5, 1) + shab(800, 650, 1.5, 1) + clerk(1020, 650, 1.5, -1) + andrei(1200, 910, 1.85, -1, tilt=3, arm=[(-30, 80), (-30, 110)]) + troek(300, 910, 1.9, 1, arm=[(30, 80), (40, 110)])
    return b
def dubrovsky_outburst():
    b = wall("#8a8a74", "#7c7c66", "#4a3a2c", 640) + rect(480, 540, 640, 110, "#4a2e1c") + "".join(clerk(580 + i * 200, 650, 1.4, 1 if i < 1 else -1) for i in range(3))
    b += chair(760, 880, 1.8) + andrei(1120, 910, 1.9, -1, arm=[(-60, 20), (-110, -30)], arm2=[(-40, 50), (-60, 20)], tilt=-6) + troek(320, 910, 1.9, 1, tilt=3)
    return b

# ================================================================= III-V
def nanny_dictates():
    b = room("#6a5a48", "#5c4c3c", lit=True, seed=7, win=False) + glow(800, 420, 700, "#ffc873", .3) + desk(800, 700, 1.2) + lamp(930, 700, 1.0, "#a85a3a") + paper(620, 640, 140, 30, -2)
    b += nanny(500, 900, 1.8, 1, sit=True, seat="#4a2e1c", arm=[(40, 60), (80, 60)]) + peasant(1150, 900, 1.6, -1, coat="#5a5a60", tilt=3)
    return b
def petersburg_officers():
    b = room("#6a6a74", "#5c5c66", lit=True, seed=8) + table_set(800, 650, 500) + "".join(cup(x, 644) for x in (700, 880)) + paper(780, 620, 90, 30, 8)
    b += vlad(420, 900, 1.8, 1, tilt=4, arm=[(50, 70), (100, 40)]) + officer(1180, 900, 1.8, -1, arm=[(-40, 70), (-70, 100)]) + officer(1400, 900, 1.5, -1, coat="#4a4a6a")
    return b
def post_road_anton():
    b = sky_hills(dusk(), "#5a4a6a", "#3a4a3a", 540) + vgrad(0, 560, W, 340, "#6a5a40", "#3a2a1c") + path("M700 560 L900 560 L1500 900 L100 900 Z", "#8a7650")
    b += tree(160, 640, 300, seed=2) + tree(1480, 640, 320, seed=3) + coach(760, 840, 1.6, 1, "#4a5a3a") + horse(1100, 840, 1.3, -1) + vlad(300, 900, 1.5, 1) + peasant(1380, 900, 1.5, -1)
    return b
def kistenyovka_return():
    b = sky_hills(day(480, "#a8c4dc", "#f0e8d0"), y=500) + ground(580, "#7a8c48", "#4a5a2a", 8) + isba(260, 700, 1.4) + isba(1380, 720, 1.2) + manor(800, 700, 1.1)
    b += fence(850, 22, x0=0) + coach(540, 900, 1.5, 1, "#4a5a3a") + vlad(900, 910, 1.8, -1, arm=[(-30, 80), (-30, 100)]) + peasants(3, 21, 900, 1050, 1500, 1.3)
    return b
def troekurov_remorse():
    b = room("#6a6a50", "#5c5c44", night_=True, seed=9) + glow(800, 520, 600, "#ffc873", .3)
    b += chair(520, 900, 1.8) + troek(540, 900, 1.8, 1, sit=True, tilt=12, arm=[(30, 70), (40, 100)]) + lamp(1000, 700, 1.0) + desk(1000, 700, 1.0) + paper(920, 650, 90, 30, 4)
    return b
def old_dubrovsky_stroke():
    b = room("#6a5a48", "#5c4c3c", night_=True, seed=10, win=True) + glow(700, 520, 600, "#ffc873", .25) + bed(540, 840, 2.0, "#4a3a5a") + g(circ(0, 0, 34, "#e4b89a") + path("M-34 -6 C-30 -36 30 -40 34 -6 C16 -12 -10 -10 -26 8 Z", "#e4e0d8"), 400, 576, 1.4)
    b += vlad(1130, 910, 1.9, -1, tilt=6, arm=[(-50, 70), (-80, 90)]) + nanny(1360, 910, 1.7, -1, tilt=6, arm=[(-30, 70), (-50, 60)]) + candle(1000, 700, 1.2)
    return b
def funeral_procession():
    b = sky_hills(vgrad(0, 0, W, 520, "#a0a6b0", "#d8d6d0"), "#8a9a8a", "#6a7a5a", 520) + ground(580, "#7a8450", "#4a5430", 11) + church(1300, 640, 1.5) + path("M0 780 L1600 700 L1600 800 L0 900 Z", "#7a6a50")
    b += rect(560, 650, 300, 40, "#3a2a1c") + rect(570, 600, 280, 56, "#5a3a24", 4) + "".join(circ(x, 700, 28, "#2a1c14") for x in (620, 800))
    b += "".join(peasant(380 + i * 120, 880, 1.4, 1, coat="#2a2a2e") for i in range(3)) + vlad(300, 910, 1.7, 1, coat="#1c1c22") + "".join(peasant(940 + i * 120, 880, 1.4, 1, coat="#2a2a2e") for i in range(3)) + "".join(birch(x, 640, 300) for x in (120, 1500))
    return b
def funeral_dinner():
    b = room("#7a6a50", "#6c5c42", lit=True, seed=11) + table_set(800, 650, 900) + "".join(plate(x, 646, "#b8602c", .9) for x in (520, 660, 800, 940, 1080)) + candle(800, 640, 1.0)
    b += "".join(peasant(430 + i * 190, 900, 1.5, 1 if i < 3 else -1, coat="#3a3a3e") for i in range(5)) + vlad(1330, 910, 1.8, -1, coat="#1c1c22", arm=[(-30, 70), (-50, 100)])
    return b
def ravine_stream():
    b = sky_hills(day(480, "#8cb4d8", "#e8e2cc"), "#6a8a5a", "#4a6a3a", 400) + vgrad(0, 420, W, 480, "#5a7a44", "#2a3a1c") + path("M700 440 C760 560 580 640 700 740 C780 810 560 860 640 900 L900 900 C860 840 960 780 880 720 C800 640 880 560 800 440 Z", "#7ab0d0")
    b += "".join(tree(x, 560, 260, seed=x) for x in (140, 360, 1260, 1460)) + vlad(420, 900, 1.8, 1, arm=[(30, 80), (30, 110)]) + horse(1160, 880, 1.3, -1) + peasant(1360, 900, 1.5, -1)
    return b
def court_arrives():
    b = sky_hills(day(), y=500) + ground(580, "#7a8450", "#4a5430", 12) + manor(560, 660, 1.5) + telega(1100, 820, 1.4, -1) + "".join(clerk(1000 + i * 100, 880, 1.4, -1) for i in range(3)) + shab(1360, 900, 1.6, -1)
    b += "".join(peasant(150 + i * 130, 890, 1.5, 1, coat="#6a5a46") for i in range(3)) + vlad(420, 910, 1.8, 1, arm=[(40, 80), (30, 110)]) + arkhip(700, 910, 1.7, 1) 
    return b
def portrait_of_mother():
    b = room("#6a5a4a", "#5c4c3c", lit=True, seed=13, win=False) + frame(640, 110, 300, 380, "#4a3a30") + path("M720 400 C700 280 740 220 790 220 C840 220 880 280 860 400 Z", "#8a2a3a") + circ(790, 250, 46, "#e4b89a") + path("M744 240 C746 196 840 196 838 240 C820 220 770 222 744 240 Z", "#8a6238")
    b += vlad(520, 910, 1.9, 1, tilt=-6, arm=[(30, 80), (30, 110)]) + candle(1100, 700, 1.4) + desk(1100, 700, .8)
    return b

# ================================================================= VI-VII
def arkhip_with_the_axe():
    b = room("#4a3a30", "#3c2e26", night_=True, seed=14, win=False) + glow(700, 500, 500, "#ffc873", .15) + g(rect(-80, 0, 160, 120, "#3a2418", 4), 500, 780, 1.4)
    b += "".join(clerk(300 + i * 220, 900, 1.3, 1, tilt=70) for i in range(0)) + g(clerk(0, 0, 1.3, 1), 1120, 910, 1) + g(rect(-60, -10, 360, 40, "#3a2a1c", 4), 1000, 930, 1.0)
    b += arkhip(520, 910, 1.9, 1, arm=[(40, 20), (60, -60)]) + vlad(960, 910, 1.8, -1, arm=[(-40, 80), (-60, 100)]) + g(rect(-4, -120, 8, 130, "#6a4a2c") + path("M4 -120 L50 -100 L50 -60 L4 -66 Z", "#9aa0a8"), 660, 800, 1.3)
    return b
def night_yard():
    b = night(15) + moon(1300, 150) + vgrad(0, 560, W, 340, "#2a3a2a", "#101a14") + manor(700, 700, 1.6, False) + "".join(rect(380 + i * 120, 520, 36, 60, "#ffc873", 0, op(.8)) for i in range(0)) + fence(880, 20, "#2a1c14")
    b += vlad(300, 900, 1.7, 1, coat="#1c2a22", arm=[(30, 80), (30, 110)]) + arkhip(1250, 900, 1.6, -1, coat="#3a2a1c") + "".join(circ(x, 640, 4, "#ffc873") for x in (450, 560))
    return b
def the_burning_house():
    b = night(16, 600) + vgrad(0, 560, W, 340, "#241a14", "#0c0806") + glow(760, 460, 900, "#ff7a2a", .6) + manor(760, 700, 1.7, False, "#4a3a34", "#2a1c18")
    b += fire(560, 560, 1.4) + fire(760, 500, 1.9) + fire(980, 560, 1.3) + path("M360 470 L760 280 L1160 470 Z", "#ff6a1a", e=op(.35)) + sparks(3, 760, 460, 40, 360)
    b += "".join(peasant(180 + i * 70, 900 - (i % 2) * 20, .8, 1, coat="#2a2020") for i in range(4)) + "".join(peasant(1280 + i * 70, 900 - (i % 2) * 20, .8, -1, coat="#2a2020") for i in range(4))
    return b
def burnt_ruins():
    b = vgrad(0, 0, W, 520, "#6a6a72", "#b8b0a8") + ground(540, "#4a4a32", "#2a2a1c", 17) + "".join(rect(400 + i * 120, 520 - (i % 3) * 60, 40, 200 + (i % 3) * 60, "#2a2220") for i in range(7)) + path("M380 580 L1260 580 L1200 640 L440 640 Z", "#3a2e2a")
    b += "".join(ell(300 + i * 140, 500 - (i % 2) * 40, 90, 24, "#8a8a90", op(.35)) for i in range(8)) + "".join(peasant(350 + i * 200, 900, 1.5, 1 if i < 2 else -1, coat="#4a4440") for i in range(4)) + vlad(1330, 910, 1.8, -1, tilt=8)
    return b
def robbers_on_the_road():
    b = sky_hills(dusk(), "#2a2a3a", "#1c2a22", 520) + forest(18, 20, 700, "#14281e") + vgrad(0, 640, W, 260, "#4a3c2c", "#1c1410") + path("M600 640 L900 640 L1500 900 L100 900 Z", "#6a583a")
    b += coach(640, 840, 1.5, 1, "#4a3a5a") + horse(940, 840, 1.2, -1) + robber(1220, 900, 1.8, -1, arm=[(-40, 60), (-70, 40)]) + robber(1400, 880, 1.6, -1) + robber(300, 890, 1.7, 1) + robber(160, 870, 1.5, 1)
    return b

# ================================================================= VIII-X
def masha_library():
    b = room("#8a8460", "#7c7656", lit=True, seed=19) + shelf(100, 100, 480, 4) + shelf(620, 100, 280, 4) + g(path("M0 0 L120 0 L100 -30 L20 -30 Z", "#8a6a3a"), 1200, 700)
    b += masha(1000, 900, 1.9, -1, sit=True, seat="#6a4a2c", arm=[(-40, 70), (-70, 80)]) + g(rect(0, 0, 130, 18, "#4a2e1c", 3) + rect(6, -58, 118, 58, "#7a2a2a", 3), 760, 740, 1.0)
    return b
def french_tutor():
    b = room("#8a8460", "#7c7656", lit=True, seed=20) + table_set(800, 650, 500) + paper(700, 614, 100, 30, 3) + piano(260, 790, 1.2)
    b += troek(1220, 910, 1.9, -1, tilt=-3, arm=[(-30, 80), (-30, 110)]) + deforge(780, 910, 1.8, 1, arm=[(40, 80), (60, 40)]) + masha(500, 910, 1.8, 1)
    return b
def bear_baiting():
    b = sky_hills(day(480), y=500) + ground(560, "#7a8450", "#4a5430", 21) + fence(780, 22, "#6a4a2c") + bear(540, 860, 1.5, 1) + "".join(dog(1000 + i * 120, 870, 1.0, -1, c) for i, c in enumerate(("#8a6a44", "#c8c0b0", "#5a4a3a")))
    b += troek(1360, 900, 1.7, -1, arm=[(-30, 80), (-40, 100)]) + peasant(300, 900, 1.5, 1) + peasant(150, 890, 1.4, 1)
    return b
def bear_room():
    b = room("#6a5a48", "#5c4c3c", night_=True, seed=22, win=False) + glow(800, 420, 700, "#ffc873", .3) + bed(1100, 860, 1.5, "#4a3a5a")
    b += bear(520, 900, 1.9, -1) + deforge(900, 910, 1.9, -1, arm=[(-30, 70), (-80, 40)], arm2=[(-10, 80), (-30, 100)]) + g(rect(0, -8, 120, 16, "#2a2a2e", 4) + rect(100, -14, 40, 28, "#6a4a2c", 4), 1000, 760, 1.0) + lamp(1360, 700, .9) + desk(1360, 700, .5)
    return b
def church_festival():
    b = sky_hills(day(480, "#9cc4e0", "#f6ecd0"), y=500) + ground(580, "#8a9450", "#5a6434", 23) + church(800, 700, 1.9) + "".join(birch(x, 700, 340) for x in (140, 1480)) + path("M0 760 L1600 760 L1600 900 L0 900 Z", "#8a7a56")
    b += "".join(peasant(220 + i * 150, 880 - (i % 2) * 20, 1.4 + (i % 2) * .1, 1 if i % 2 else -1, coat=("#a04a3a", "#4a6a8a", "#7a6a56", "#8a4a6a")[i % 4]) for i in range(8)) + troek(1180, 900, 1.8, -1)
    return b
def great_dinner():
    b = room("#8a7c58", "#7a6c4a", lit=True, seed=24) + table_set(800, 640, 1200) + "".join(plate(300 + i * 130, 636, "#b8602c", .85) for i in range(9)) + candle(800, 628, 1.1) + candle(500, 630, 1.0) + candle(1100, 630, 1.0)
    b += troek(800, 910, 1.8, 1, sit=True, seat="#4a2e1c", arm=[(30, 70), (60, 80)]) + "".join(lady(250 + i * 300, 910, 1.5, 1, dress=("#8a4a5a", "#4a6a8a", "#6a8a5a")[i % 3], sit=True, seat="#4a2e1c") for i in range(2)) + "".join(officer(1200 + i * 200, 910, 1.5, -1, sit=True, seat="#4a2e1c", coat=("#3a5a4a", "#6a4a3a")[i]) for i in range(2))
    return b
def dinner_talk():
    b = room("#7a7050", "#6c6244", lit=True, seed=25, win=False) + table_set(800, 660, 900) + "".join(plate(x, 656, "#c89048", .8) for x in (520, 700, 900, 1080)) + candle(800, 646, 1.0)
    b += troek(350, 910, 1.8, 1, tilt=-3, arm=[(40, 70), (80, 30)]) + deforge(1230, 910, 1.8, -1, arm=[(-40, 70), (-60, 100)]) + spitsyn(1450, 910, 1.5, -1) + lady(180, 910, 1.4, 1)
    return b
def anna_story():
    b = room("#6a5a48", "#5c4c3c", lit=True, seed=26, win=False) + glow(800, 460, 700, "#ffc873", .3) + chair(560, 900, 1.8)
    b += nanny(540, 900, 1.8, 1, sit=True, seat="#4a2e1c", arm=[(40, 60), (80, 60)]) + "".join(lady(1000 + i * 150, 910, 1.4, -1, dress=("#8a4a5a", "#4a6a8a", "#6a8a5a")[i]) for i in range(3)) + candle(800, 700, 1.0) + table(800, 700, 260, 120, "#d8cfb8")
    return b
def false_general():
    b = room("#7a7660", "#6c6850", lit=True, seed=27) + table_set(800, 660, 700) + paper(700, 620, 150, 36, 2) + glow(1100, 400, 400, "#ffc873", .2)
    b += g(officer(0, 0, 1, 1, coat="#3a3a6a") + rect(-60, -300, 120, 18, GOLD, 3), 380, 910, 1.8) + g(circ(0, 0, 90, "#f1ead6") + circ(0, 0, 70, "none", f'stroke="{GOLD}" stroke-width="5"'), 800, 300, 1.0)
    b += troek(1230, 910, 1.8, -1, arm=[(-30, 80), (-40, 100)]) + spitsyn(1420, 910, 1.4, -1)
    return b
def captain_reads():
    b = room("#7a7660", "#6c6850", lit=True, seed=28) + "".join(lady(150 + i * 130, 910, 1.3, 1, dress=("#8a4a5a", "#4a6a8a", "#6a8a5a")[i % 3]) for i in range(2))
    b += paper(660, 360, 160, 120, -4, True) + g(man(0, 0, 1, 1, coat="#2a3a5a", hair="#3a2a1c", moust="#3a2a1c", wide=.95, arm=[(40, 20), (60, -30)]), 760, 910, 1.8) + troek(1100, 910, 1.8, -1) + shab(1330, 910, 1.5, -1) + deforge(1480, 910, 1.4, -1)
    return b
def misha_toast():
    b = room("#8a7c58", "#7a6c4a", lit=True, seed=29) + table_set(800, 650, 1100) + "".join(g(path("M-6 0 L6 0 L8 -60 L-8 -60 Z", "#c8e0f0") + rect(-3, -76, 6, 20, "#c8e0f0"), 400 + i * 200, 640, 1) for i in range(5)) + candle(800, 636, 1.0)
    b += troek(560, 910, 1.8, 1, arm=[(40, 70), (60, 20)]) + deforge(1100, 910, 1.8, -1) + "".join(officer(240 + i * 1200, 910, 1.5, 1 if i == 0 else -1, coat=("#3a5a4a", "#6a4a3a")[i]) for i in range(2))
    return b
def the_ball():
    b = room("#a8a07a", "#988e6a", lit=True, seed=30) + glow(800, 400, 900, "#ffd890", .35) + "".join(candle(300 + i * 250, 230, .8) for i in range(5)) + piano(260, 800, 1.0)
    b += "".join(masha(560 + i * 230, 910, 1.55, 1, dress=("#e4dccb", "#b8c4e0", "#e8a8b0", "#c8e0c0")[i % 4]) if i % 2 == 0 else officer(560 + i * 230, 910, 1.55, -1, coat=("#3a5a4a", "#3a4a6a")[(i // 2) % 2]) for i in range(5))
    return b
def spitsyn_and_tutor():
    b = room("#a8a07a", "#988e6a", lit=True, seed=31) + glow(800, 400, 900, "#ffd890", .3) + table(1250, 640, 340, 150, "#efe8d6") + plate(1250, 632, "#c89048", .8)
    b += spitsyn(560, 910, 1.9, 1, tilt=8, arm=[(40, 70), (80, 60)]) + deforge(950, 910, 1.8, -1, arm=[(-40, 70), (-40, 100)]) + troek(1450, 910, 1.5, -1)
    return b
def dark_wing():
    b = night(32) + moon(1250, 140, 50) + vgrad(0, 540, W, 360, "#1c241c", "#0a0e0a") + manor(700, 700, 1.6, False, "#3a3a44", "#1c1c28") + "".join(rect(380 + i * 110, 560, 36, 56, "#ffc873", 0, op(.85)) for i in range(7)) + fence(880, 20, "#14100c")
    b += g(spitsyn(0, 0, 1, 1, coat="#2a2a30"), 360, 900, 1.5) + "".join(tree(x, 700, 360, ("#14281e", "#1c3626", "#102418"), "#14100c", x) for x in (100, 1500))
    return b

# ================================================================= XI-XII
def post_station():
    b = sky_hills(vgrad(0, 0, W, 520, "#a0a6b0", "#d8d6d0"), "#8a9a8a", "#6a7a5a", 520) + ground(600, "#7a7a50", "#4a4a30", 33) + isba(500, 720, 2.0, True) + g(rect(-4, -160, 8, 160, "#6a4a2c") + rect(-28, -160, 56, 36, "#f4efe2") + path("M-28 -160 L28 -160 L0 -190 Z", "#a02a2a"), 1000, 780, 1.4)
    b += coach(1250, 860, 1.4, -1, "#2f4a3a") + horse(1500, 860, 1.1, -1) + deforge(800, 910, 1.8, 1, coat="#6a4a34", arm=[(40, 70), (60, 90)]) + peasant(250, 900, 1.5, 1)
    return b
def officer_and_frenchman():
    b = room("#6a5a48", "#5c4c3c", lit=True, seed=35, win=False) + glow(800, 420, 700, "#ffc873", .3) + table_set(800, 660, 500) + cup(700, 652) + cup(900, 652)
    b += deforge(420, 910, 1.8, 1, arm=[(40, 70), (80, 60)]) + man(1180, 910, 1.8, -1, coat="#5a3a7a", hair="#8a7a5a", style="short", moust="#8a7a5a", wide=1.0, arm=[(-30, 70), (-50, 20)]) + peasant(1450, 910, 1.5, -1)
    return b
def ten_thousand():
    b = room("#6a5a48", "#5c4c3c", lit=True, seed=36, win=False) + glow(800, 420, 700, "#ffc873", .3) + table_set(800, 670, 560) + candle(800, 660, 1.0) + g(rect(0, 0, 120, 70, "#6a4a2c", 6) + rect(10, 10, 100, 24, "#c8a050") + "".join(circ(20 + i * 22, -6, 11, GOLD) for i in range(5)), 700, 640, 1.0)
    b += deforge(380, 910, 1.8, 1, arm=[(40, 70), (80, 50)]) + man(1220, 910, 1.8, -1, coat="#5a3a7a", hair="#8a7a5a", style="short", moust="#8a7a5a", arm=[(-30, 70), (-70, 40)])
    return b
def new_tutor():
    b = room("#8a8460", "#7c7656", lit=True, seed=37) + table_set(800, 650, 500) + paper(700, 618, 140, 30, 2) + shelf(100, 110, 300, 3)
    b += troek(1180, 910, 1.9, -1, arm=[(-30, 80), (-30, 110)]) + deforge(620, 910, 1.8, 1, arm=[(40, 80), (80, 100)], coat="#4a4a5a") + masha(380, 910, 1.6, 1)
    return b
def the_note():
    b = vgrad(0, 0, W, 560, "#a8c8e0", "#f6ecd0") + ground(560, "#6a8a44", "#3a5a28", 38) + "".join(tree(x, 640, 340, seed=x) for x in (120, 420, 1180, 1480)) + paper(740, 360, 160, 100, 8, True) + "".join(circ(x, y, 3, "#ffe890", op(.8)) for x, y in ((600, 300), (980, 260), (1100, 420)))
    b += masha(700, 900, 1.9, 1, arm=[(40, 70), (80, 20)]) + g(rect(-60, -140, 120, 140, "#6a4a2c") + path("M-60 -140 L0 -190 L60 -140 Z", "#3a2a1c"), 1250, 760, 1.3)
    return b
def arbour():
    b = vgrad(0, 0, W, 560, "#7a9ac0", "#e8d8b0") + ground(560, "#5a7a3a", "#2a4a22", 39) + "".join(tree(x, 660, 420, seed=x) for x in (80, 360, 1300, 1520))
    b += path("M360 700 L360 360 Q800 150 1240 360 L1240 700 Z", "#3a5a34") + path("M440 700 L440 400 Q800 220 1160 400 L1160 700 Z", "#1c2a1c") + "".join(circ(420 + i * 70, 420 - abs(i - 5.5) * 6 + 40, 12, "#e8a8b8") for i in range(12)) + rect(560, 640, 480, 40, "#6a4a2c")
    b += masha(700, 900, 1.8, 1, sit=False, arm=[(40, 70), (70, 100)]) + deforge(960, 900, 1.8, -1, arm=[(-30, 70), (-40, 100)])
    return b
def search_for_tutor():
    b = sky_hills(dusk(), "#4a4a5a", "#2a3a2a", 540) + ground(600, "#4a5a34", "#1c2a14", 40) + manor(560, 700, 1.4) + "".join(peasant(900 + i * 150, 890 - (i % 2) * 20, 1.5, -1, coat=("#6a5a46", "#5a5a50")[i % 2]) for i in range(4)) + troek(1480, 910, 1.8, -1, arm=[(-50, 60), (-80, 40)])
    b += "".join(g(rect(-3, -100, 6, 100, "#4a3a2c") + circ(0, -110, 12, "#ffc873") + glow(0, -110, 80, "#ffc873", .5), 300 + i * 90, 880) for i in range(3))
    return b

# ================================================================= XIII-XVI
def prince_visits():
    b = room("#8a8460", "#7c7656", lit=True, seed=41) + table_set(800, 650, 500) + cup(700, 642) + cup(900, 642)
    b += troek(1180, 910, 1.9, -1, sit=True, seat="#4a2e1c", arm=[(-30, 70), (-60, 60)]) + prince(420, 910, 1.8, 1, sit=True, seat="#4a2e1c", arm=[(30, 70), (70, 70)]) + masha(800, 910, 1.8, 1)
    return b
def carriage_ruins():
    b = sky_hills(day(480, "#a8c4dc", "#f0e8d0"), y=500) + ground(580, "#7a8450", "#4a5430", 42) + "".join(rect(300 + i * 160, 600 - (i % 3) * 30, 40, 140 + (i % 3) * 30, "#3a2e2a") for i in range(5)) + path("M240 700 L1100 700 L1050 740 L290 740 Z", "#2a201c")
    b += coach(1250, 880, 1.5, -1, "#3a4a6a") + horse(1500, 880, 1.2, -1) + troek(900, 910, 1.8, 1, arm=[(30, 70), (60, 20)]) + masha(1100, 910, 1.7, -1)
    return b
def arbatovo():
    b = sky_hills(day(480, "#a0c8e8", "#f6ecd0"), "#7a9a8a", "#5a8a4a", 480) + ground(560, "#6a9444", "#3e6a2a", 43) + manor(800, 640, 2.0, False, "#f2e6c8", "#4a6a8a") + "".join(rect(100 + i * 100, 780, 40, 40, "#c04a4a", 0, op(.8)) for i in range(0))
    b += coach(400, 900, 1.4, 1, "#2f4a3a") + troek(1000, 910, 1.8, -1) + masha(1140, 910, 1.7, -1) + prince(1300, 910, 1.8, -1, arm=[(-40, 70), (-70, 60)])
    return b
def betrothal():
    b = room("#a0a478", "#909468", lit=True, seed=44) + frame(180, 140, 210, 170, "#5a4a60") + "".join(masha(620, 910, 1.8, 1, arm=[(40, 70), (60, 100)]) for _ in range(1)) + g(rect(0, 0, 80, 60, "#7a2a2a", 4) + rect(20, 20, 40, 14, GOLD), 880, 700, 1.0)
    b += prince(1050, 910, 1.8, -1, arm=[(-30, 70), (-50, 90)]) + troek(1320, 910, 1.8, -1, arm=[(-30, 70), (-60, 60)])
    return b
def moonlit_meeting():
    b = night(45) + moon(1260, 140) + ground(560, "#1c3a2a", "#0c1c14", 46) + "".join(tree(x, 660, 400, ("#14281e", "#1c3626", "#102418"), "#0c0806", x) for x in (100, 380, 1400)) + fence(700, 20, "#2a1c14") + path("M0 740 C400 700 1000 740 1600 700 L1600 900 L0 900 Z", "#2a3a30")
    b += masha(580, 900, 1.9, 1, dress="#e4dccb", arm=[(40, 70), (80, 60)]) + vlad(950, 900, 1.9, -1, coat="#1c2a22", arm=[(-40, 70), (-70, 80)])
    return b
def hollow_oak():
    b = night(47) + moon(300, 150, 50) + ground(580, "#1c3a2a", "#0c1c14", 48) + path("M700 700 C640 500 660 300 740 160 C800 100 920 100 960 180 C1040 320 1020 500 960 700 Z", "#2a1c14") + ell(830, 520, 60, 110, "#0a0604") + "".join(ell(560 + i * 130, 170 + (i % 2) * 40, 160, 70, "#16281c") for i in range(6))
    b += masha(1250, 900, 1.8, -1, arm=[(-40, 60), (-80, 40)]) + paper(790, 480, 60, 40, 0, False) + boy(420, 900, 1.8, 1, "#5a4a3a")
    return b
def princes_letter():
    b = room("#8a8460", "#7c7656", lit=True, seed=49) + desk(800, 660, 1.2) + paper(680, 600, 160, 50, -3, True, "#f6efd8") + lamp(900, 660, 1.0)
    b += troek(480, 910, 1.9, 1, arm=[(50, 70), (110, 50)], arm2=[(20, 80), (40, 110)]) + masha(1150, 910, 1.7, -1, tilt=8, arm=[(-30, 70), (-50, 90)])
    return b
def pleading():
    b = room("#6a6a50", "#5c5c44", lit=True, seed=50) + glow(800, 420, 700, "#ffc873", .3)
    b += troek(430, 910, 1.9, 1, arm=[(40, 70), (70, 100)]) + masha(1000, 910, 1.8, -1, tilt=14, sit=False, arm=[(-60, 50), (-100, 90)], arm2=[(-40, 60), (-80, 100)]) + g(ell(0, 0, 70, 20, "#e4dccb"), 1040, 905, 1.2)
    return b

# ================================================================= XVII-XIX
def sasha_window():
    b = vgrad(0, 0, W, 560, "#8cb4d8", "#e8e2cc") + ground(560, "#7a8450", "#4a5430", 51) + manor(500, 640, 1.2) + rect(900, 80, 600, 760, "#3a2418") + rect(920, 100, 560, 700, "#a8c8e0") + line(1200, 100, 1200, 800, "#3a2418", 12) + line(920, 400, 1480, 400, "#3a2418", 12)
    b += boy(1060, 900, 2.6, 1, "#7a5a3a") + shab(700, 900, 1.0, 1) + peasant(300, 900, 1.2, 1)
    return b
def boys_wrestle():
    b = sky_hills(day(480), y=500) + ground(560, "#7a9444", "#3e5a2a", 52) + fence(700, 22, "#6a4a2c") + manor(1200, 640, 1.0)
    b += boy(640, 890, 2.4, 1, "#7a5a3a") + boy(860, 890, 2.4, -1, "#4a6a8a") + dog(300, 900, 1.3) + "".join(peasant(1100 + i * 120, 900, 1.2, -1) for i in range(2))
    return b
def questioning_boy():
    b = room("#8a8460", "#7c7656", lit=True, seed=53) + desk(800, 660, 1.1) + paper(740, 610, 100, 30, 0)
    b += troek(1000, 910, 1.9, -1, arm=[(-40, 70), (-70, 40)]) + boy(520, 910, 2.3, 1, "#7a5a3a", ) + shab(1330, 910, 1.6, -1)
    return b
def captain_and_boy():
    b = sky_hills(day(480, "#a8c4dc", "#f0e8d0"), y=500) + ground(560, "#7a8450", "#4a5430", 54) + "".join(birch(x, 660, 300) for x in (140, 1500)) + path("M0 780 L1600 720 L1600 800 L0 900 Z", "#8a7a56")
    b += telega(1000, 800, 1.3, -1) + "".join(man(1160 + i * 110, 900, 1.5, -1, coat="#3a3a4a", hair="#4a3a2a") for i in range(2)) + g(officer(0, 0, 1, 1, coat="#2a3a5a"), 500, 910, 1.8) + boy(760, 910, 2.2, 1, "#7a5a3a")
    return b
def mitya_runs_home():
    b = sky_hills(dusk(), "#4a4a5a", "#3a4a3a", 540) + ground(600, "#4a5a34", "#1c2a14", 55) + path("M300 640 L800 640 L1500 900 L100 900 Z", "#5a4a34") + "".join(isba(1300 + i * 0, 700, 1.3) for i in range(1))
    b += boy(760, 880, 2.2, 1, "#4a6a8a") + dog(1000, 900, 1.2, -1) + "".join(tree(x, 660, 300, seed=x) for x in (140, 1480))
    return b
def the_wedding():
    b = wall("#5a4a40", "#4a3c34", "#2a1e18", 640) + church(1200, 640, .3) * 0 + path("M600 640 L1000 640 L1000 120 Q800 20 600 120 Z", "#2a1c18") + "".join(candle(560 + i * 160, 430, 1.2) for i in range(4)) + icon(800, 320, 2.4)
    b += masha(640, 910, 1.9, 1, dress="#f4efe0", arm=[(40, 70), (70, 100)]) + prince(980, 910, 1.9, -1, arm=[(-40, 70), (-60, 80)]) + g(man(0, 0, 1, 1, coat="#8a7a3a", hair="#6a6a6a", style="bald", beard=("#cfcfcf", 70)) + rect(-22, -330, 44, 40, GOLD, 6), 800, 760, 1.4) + "".join(lady(180 + i * 120, 910, 1.4, 1, dress=("#8a4a5a", "#4a6a8a")[i % 2]) for i in range(2))
    return b
def stopped_carriage():
    b = night(56) + moon(1300, 150, 50) + forest(57, 12, 700, "#0e1c14", 400, 600) + vgrad(0, 680, W, 220, "#3a3430", "#14100c") + path("M0 760 C500 700 1100 760 1600 700 L1600 820 C1100 880 500 820 0 880 Z", "#4a3e34")
    b += coach(700, 860, 1.9, 1, "#8a6a3a") + horse(1060, 860, 1.3, -1) + "".join(robber(1200 + i * 120, 900, 1.5, -1, coat="#2a2a30") for i in range(2)) + vlad(1460, 900, 1.8, -1, coat="#1c2a22", arm=[(-50, 60), (-80, 60)])
    return b
def robbers_camp():
    b = night(58) + forest(59, 14, 760, "#0e1c14", 420, 640) + vgrad(0, 680, W, 220, "#2a3a24", "#0e1a0e") + fire(800, 820, 1.7) + glow(800, 760, 700, "#ff8a2a", .3)
    b += "".join(robber(300 + i * 220, 900, 1.5, 1 if i < 3 else -1) for i in range(3)) + "".join(robber(1100 + i * 200, 900, 1.5, -1) for i in range(2)) + g(rect(0, -20, 160, 20, "#3a2a1c") + rect(-10, -80, 20, 80, "#3a2a1c"), 1380, 780, 1.0)
    return b
def the_rampart():
    b = night(60, 600) + forest(61, 10, 700, "#0e1c14", 400, 600) + vgrad(0, 640, W, 260, "#2a3a24", "#0e1a0e") + rect(0, 740, W, 160, "#3a2a1c") + "".join(rect(i * 70, 700, 36, 80, "#4a3a28") for i in range(24)) + "".join(path(f"M{40 + i * 70} 700 L{58 + i * 70} 670 L{76 + i * 70} 700 Z", "#4a3a28") for i in range(0))
    b += vlad(800, 900, 1.9, 1, coat="#1c2a22", arm=[(40, 70), (60, 20)]) + "".join(robber(250 + i * 190, 890, 1.4, 1, coat="#2a2a30") for i in range(3)) + "".join(robber(1100 + i * 190, 890, 1.4, -1, coat="#2a2a30") for i in range(3)) + "".join(circ(x, 640, 3, "#e8e0b0", op(.8)) for x in (300, 700, 1100, 1400))
    return b
def leader_departs():
    b = vgrad(0, 0, W, 560, "#5a4a6a", "#e8a86a") + forest(62, 14, 600, "#14281e", 300, 520) + vgrad(0, 560, W, 340, "#4a5a34", "#1a2a14") + path("M700 600 L860 600 L1100 900 L500 900 Z", "#6a5a3a")
    b += vlad(660, 900, 1.9, 1, coat="#1c2a22", arm=[(30, 80), (40, 100)]) + "".join(robber(1000 + i * 150, 900, 1.5, -1) for i in range(3)) + "".join(robber(180 + i * 150, 900, 1.4, 1) for i in range(2)) + horse(1250, 800, 1.1, -1)
    return b

# ================================================================= covers
def cover(lang="en"):
    S = 3000
    b = f'<rect width="{S}" height="{S}" fill="#0c0a10"/>' + vgrad(0, 0, S, 2300, "#0e1020", "#3a1a22", "#a8502a")
    r = R(301)
    b += "".join(circ(r.uniform(0, S), r.uniform(0, 1100), r.uniform(2, 5), "#f4e8d8", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(90))
    b += glow(1500, 1750, 1500, "#ff7a2a", .5) + path("M0 2200 C500 2150 1000 2200 1500 2160 C2000 2120 2500 2180 3000 2150 L3000 3000 L0 3000 Z", "#0c0a0c")
    b += g(manor(0, 0, 1.0, False, "#3a2e2c", "#1c1414"), 1500, 2300, 3.6) + g(fire(0, 0, 1) + fire(-110, 0, .8) + fire(110, 0, .85), 1500, 1950, 5.5)
    b += g(fir(0, 0, 900, "#0a1610"), 160, 2900, 2.2) + g(fir(0, 0, 900, "#0a1610"), 2860, 2900, 2.2) + g(fir(0, 0, 700, "#0a1610"), 520, 2950, 1.8) + g(fir(0, 0, 700, "#0a1610"), 2500, 2950, 1.8)
    b += g(vlad(0, 0, 1, -1, coat="#14201a", arm=[(30, 80), (40, 110)]), 1500, 3000, 3.4) + g(horse(0, 0, 1, 1, "#2a1c14"), 2300, 3000, 2.4)
    if lang == "ru": a, t, sub = "АЛЕКСАНДР ПУШКИН", [("Дубровский", 340)], ["РОМАН · 1833"]
    else: a, t, sub = "ALEXANDER PUSHKIN", [("Dubrovsky", 340)], ["A NOVEL · 1833"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="250" font-size="100" letter-spacing="30" fill="{GOLD}">{a}</text>'
    y = 560
    for w, fs in t: txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub): txt += f'<text x="1500" y="{y + 130 + k * 120}" font-size="78" letter-spacing="14" fill="{CREAM}" opacity=".88">{w}</text>'
    return svg(b + txt + "</g>", S, S, False)


NAMES = {"01_troekurov_manor": troekurov_manor, "02_two_neighbours": two_neighbours, "03_kennel": kennel, "04_the_letter": the_letter, "05_shabashkin": shabashkin, "06_petitions": petitions,
         "07_courtroom": courtroom, "08_decree_paper": decree_paper, "09_deed_of_sale": deed_of_sale, "10_the_judgment": the_judgment, "11_dubrovsky_outburst": dubrovsky_outburst,
         "12_nanny_dictates": nanny_dictates, "13_petersburg_officers": petersburg_officers, "14_post_road_anton": post_road_anton, "15_kistenyovka_return": kistenyovka_return,
         "16_troekurov_remorse": troekurov_remorse, "17_old_dubrovsky_stroke": old_dubrovsky_stroke, "18_funeral_procession": funeral_procession, "19_funeral_dinner": funeral_dinner,
         "20_ravine_stream": ravine_stream, "21_court_arrives": court_arrives, "22_portrait_of_mother": portrait_of_mother, "23_arkhip_with_the_axe": arkhip_with_the_axe,
         "24_night_yard": night_yard, "25_the_burning_house": the_burning_house, "26_burnt_ruins": burnt_ruins, "27_robbers_on_the_road": robbers_on_the_road,
         "28_masha_library": masha_library, "29_french_tutor": french_tutor, "30_bear_baiting": bear_baiting, "31_bear_room": bear_room, "32_church_festival": church_festival,
         "33_great_dinner": great_dinner, "34_dinner_talk": dinner_talk, "35_anna_story": anna_story, "36_false_general": false_general, "37_captain_reads": captain_reads,
         "38_misha_toast": misha_toast, "39_the_ball": the_ball, "40_spitsyn_asks": spitsyn_and_tutor, "41_dark_wing": dark_wing, "42_post_station": post_station,
         "43_officer_and_frenchman": officer_and_frenchman, "44_ten_thousand": ten_thousand, "45_new_tutor": new_tutor, "46_the_note": the_note, "47_arbour": arbour,
         "48_search_for_tutor": search_for_tutor, "49_prince_visits": prince_visits, "50_carriage_ruins": carriage_ruins, "51_arbatovo": arbatovo, "52_betrothal": betrothal,
         "53_moonlit_meeting": moonlit_meeting, "54_hollow_oak": hollow_oak, "55_princes_letter": princes_letter, "56_pleading": pleading, "57_sasha_window": sasha_window,
         "58_boys_wrestle": boys_wrestle, "59_questioning_the_boy": questioning_boy, "60_captain_and_boy": captain_and_boy, "61_mitya_runs_home": mitya_runs_home,
         "62_the_wedding": the_wedding, "63_stopped_carriage": stopped_carriage, "64_robbers_camp": robbers_camp, "65_the_rampart": the_rampart, "66_leader_departs": leader_departs}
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

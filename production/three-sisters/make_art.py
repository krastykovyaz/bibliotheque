#!/usr/bin/env python3
"""Illustrations of Three Sisters: art/*.svg (1600x900) and the two covers (3000x3000). Flat-colour figures (artlib, as in The Seagull), the same people look the same everywhere:
Olga in the blue school dress, Masha in black, Irina in white; Andrey stout in a dark frock coat; Natasha pink with a green sash; Kuligin in a uniform coat, clean shaven;
Vershinin a lieutenant-colonel with a moustache; Tuzenbach a slim young officer; Soleni a dark captain; Chebutikin a grey-bearded army doctor; Anfisa the old nurse.
No weapon and no duel is pictured. Run in this folder: it writes art/*.svg (render.py makes the PNGs)."""
import json, math, os
import artlib
from artlib import *


def olga(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s * 1.0, flip, **{**dict(dress="#3f5f8f", hair="#6a4a2a", style="bun", wide=.95), **k})

def masha(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s * .98, flip, **{**dict(dress="#1c1c26", hair="#241812", style="bun", collar="#3a3a46", wide=.92), **k})

def irina(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s * .96, flip, **{**dict(dress="#f4f0e8", hair="#c8a05c", style="long", wide=.85), **k})

def natasha(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s * .96, flip, **{**dict(dress="#e0829a", hair="#7a5030", style="bun", collar="#4a8a50", wide=1.0), **k})

def anfisa(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s * .9, flip, **{**dict(dress="#6a5a6a", hair="#d8d4cc", style="scarf", wide=1.05), **k})

def andrey(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * 1.0, flip, **{**dict(coat="#33323e", hair="#4a3220", style="short", trousers="#222028", wide=1.25), **k})

def kuligin(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * .98, flip, **{**dict(coat="#2c3a52", hair="#6a5a46", style="short", trousers="#1e2230", wide=1.0, chain=True), **k})

def vershinin(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * 1.03, flip, **{**dict(coat="#4a5646", hair="#5a4630", style="short", moust="#4a3820", trousers="#2c2f2a", wide=1.0, tall=1.03), **k})

def tuzenbach(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * .97, flip, **{**dict(coat="#566055", hair="#9a7a4a", style="short", trousers="#2c2f2a", wide=.85), **k})

def soleni(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * 1.0, flip, **{**dict(coat="#2a2a2e", hair="#1c1410", style="short", moust="#1c1410", trousers="#1a1a1e", wide=1.0), **k})

def chebutikin(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * .96, flip, **{**dict(coat="#5c6458", hair="#b8b4ac", style="short", beard=("#bdb9b0", 46), trousers="#33362e", wide=1.15, tilt=3), **k})

def fedotik(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * .95, flip, **{**dict(coat="#5a665a", hair="#8a6a3a", style="short", trousers="#2c2f2a", wide=.85), **k})


def chair(x, y, s=1.0, col="#4a2e1c", flip=1):
    return g(rect(-40, -90, 80, 14, col, 5) + rect(-38, -76, 10, 76, col) + rect(28, -76, 10, 76, col) + rect(-42, -200, 12, 118, col, 5), x, y, s, flip)

def bench(x, y, w=300, col="#5a3a22"):
    return rect(x - w / 2, y - 104, w, 16, col, 4) + rect(x - w / 2, y - 190, w, 14, col, 4) + rect(x - w / 2 + 10, y - 190, 12, 100, col) + rect(x + w / 2 - 22, y - 190, 12, 100, col) \
        + rect(x - w / 2 + 14, y - 90, 12, 90, col) + rect(x + w / 2 - 26, y - 90, 12, 90, col)

def armchair(x, y, s=1.0, col="#5a2e34", flip=1):
    return g(rect(-70, -100, 140, 22, col, 8) + rect(-70, -240, 22, 150, col, 8) + rect(-80, -150, 28, 60, col, 8) + rect(52, -150, 28, 60, col, 8) + rect(-60, -80, 14, 80, "#2a1a14") + rect(46, -80, 14, 80, "#2a1a14"), x, y, s, flip)

def wheelchair(x, y, s=1.0, flip=1):
    return g(rect(-60, -120, 130, 20, "#5a3a22", 6) + rect(-66, -250, 18, 140, "#5a3a22", 6) + rect(-70, -160, 130, 14, "#5a3a22", 4)
             + circ(-6, -50, 50, "none", 'stroke="#2a1a14" stroke-width="10"') + circ(-6, -50, 6, "#2a1a14") + circ(80, -22, 22, "none", 'stroke="#2a1a14" stroke-width="7"')
             + line(-6, -50, 20, -90, "#2a1a14", 4) + line(-6, -50, -34, -10, "#2a1a14", 4) + line(-6, -50, -26, -86, "#2a1a14", 4) + line(-6, -50, 24, -14, "#2a1a14", 4)
             + rect(-72, -262, 30, 12, "#2a1a14", 4), x, y, s, flip)

def stool(x, y, s=1.0, col="#6a2e34"):
    return g(rect(-40, -60, 80, 22, col, 8) + rect(-30, -40, 10, 40, "#2a1a14") + rect(20, -40, 10, 40, "#2a1a14"), x, y, s)

def starsky(seed, n=70, h=520, top="#0d1030", bot="#2a2c58"):
    r = R(seed)
    return vgrad(0, 0, W, h, top, bot) + "".join(circ(r.uniform(0, W), r.uniform(0, h - 60), r.uniform(1.2, 3), "#f4efe0", op(f"{r.uniform(.4, 1):.2f}")) for _ in range(n))

def moon(x, y, r=60, o=1):
    return glow(x, y, r * 5, "#f0e6c8", .25) + circ(x, y, r, "#f4ecd0", op(o))

def clouds(seed, n=5, y0=60, y1=260, col="#ffffff", o=.55):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(0, W), r.uniform(y0, y1)
        out += "".join(ell(x + r.uniform(-90, 90), y + r.uniform(-14, 14), r.uniform(70, 150), r.uniform(18, 34), col, op(o)) for _ in range(5))
    return out

def sky(kind="day"):
    return {"day": vgrad(0, 0, W, 600, "#8cb8e0", "#e4eef2"), "grey": vgrad(0, 0, W, 600, "#8a909a", "#c4c8cc"), "dusk": vgrad(0, 0, W, 600, "#2e3868", "#b86e72", "#f0b878"),
            "dark": vgrad(0, 0, W, 600, "#10163a", "#2e3868", "#7a5a78"), "night": starsky(11, 60, 600), "storm": vgrad(0, 0, W, 600, "#2a2e3a", "#5a626c"),
            "noon": vgrad(0, 0, W, 600, "#5a9ee0", "#dcecf4"), "gold": vgrad(0, 0, W, 600, "#7a8ab0", "#f0c890", "#f8e4b0")}[kind]

def grass(y0=560, cols=("#5a7a40", "#2e4a28"), seed=4, n=70):
    return vgrad(0, y0, W, H - y0, *cols) + tufts(seed, y0 + 20, H, n, "#7a9a54")

def spots(seed, n, y0, y1, cols, rmin=3, rmax=8):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(y0, y1), r.uniform(rmin, rmax), r.choice(cols), op(f"{r.uniform(.5, 1):.2f}")) for _ in range(n))

def lake(y0=470, y1=600, night=False, seed=3, moonx=None):
    cols = ("#14204a", "#0a1230") if night else ("#6a98c8", "#9ac0e0")
    b = vgrad(0, y0, W, y1 - y0, *cols)
    r = R(seed)
    for _ in range(26):
        x, y = r.uniform(0, W), r.uniform(y0 + 6, y1 - 6)
        b += line(x, y, x + r.uniform(50, 150), y, "#f0e6c8" if night else "#ffffff", 3, op(".35" if night else ".5"))
    if night and moonx:
        b += "".join(ell(moonx, y0 + 10 + i * 16, 70 - i * 5, 5, "#f4ecd0", op(f"{.7 - i * .08:.2f}")) for i in range(7))
    return b

def far_shore(y=470, col="#2a3a30", seed=7):
    r = R(seed)
    b = hill(y + 8, col, seed, 12)
    for i in range(14):
        b += ell(r.uniform(0, W), y - 2 + r.uniform(-8, 8), r.uniform(40, 90), r.uniform(18, 34), col)
    return b

def stage(open_=False, cx=800, base=600, torn=0.0, dark=True):
    """the home-made stage of Act I (platform, two posts, a beam, a curtain; open: the lake and the moon inside)"""
    b = rect(cx - 360, base - 70, 720, 70, "#6a4a2c") + "".join(line(cx - 360 + i * 90, base - 70, cx - 360 + i * 90, base, "#4a3220", 3) for i in range(9)) + rect(cx - 368, base - 78, 736, 12, "#8a6238")
    top = 150
    if open_:
        b += vgrad(cx - 330, top + 40, 660, base - 70 - top - 40, "#0a1030", "#26366a") + moon(cx + 120, top + 130, 46)
        b += rect(cx - 330, base - 190, 660, 120, "#101a40") + "".join(line(cx - 300 + i * 70, base - 180 + (i * 17) % 80, cx - 250 + i * 70, base - 180 + (i * 17) % 80, "#f0e6c8", 3, op(.3)) for i in range(9))
        b += ell(cx - 40, base - 120, 120, 40, "#2a2e3a") + ell(cx - 90, base - 150, 60, 40, "#2a2e3a")
        b += "".join(path(f"M{x} {top+40} C{x+20} {top+110} {x-20} {top+140} {x+6} {base-72} L{x-60} {base-72} L{x-70} {top+40} Z", "#5a1626") for x in (cx - 290, ))
        b += path(f"M{cx+330} {top+40} L{cx+330} {base-72} L{cx+270} {base-72} C{cx+300} {top+130} {cx+260} {top+110} {cx+280} {top+40} Z", "#5a1626")
    else:
        h = base - 70 - top - 40
        h2 = h * (1 - torn)
        b += rect(cx - 330, top + 40, 660, h2, "#7a1f2e") + "".join(path(f"M{cx - 320 + i * 55} {top+40} C{cx - 296 + i * 55} {top + 40 + h2 / 3} {cx - 340 + i * 55} {top + 40 + h2 * .7} {cx - 320 + i * 55} {top + 40 + h2}", "none", "#5a1626", 10) for i in range(12))
        b += rect(cx - 330, top + 40 + h2 - 8, 660, 10, GOLD)
    b += rect(cx - 340, top - 10, 24, base - 70 - top + 14, "#4a3220") + rect(cx + 316, top - 10, 24, base - 70 - top + 14, "#4a3220") + rect(cx - 352, top - 24, 704, 30, "#5a3e26")
    return b

def park(time="dusk", seed=3, with_stage="closed", cx=800, lit_house=False):
    b = sky(time) + hill(470, "#243a2a", seed, 18) + grass(600, ("#38522e", "#1c3020"), seed)
    for i, x in enumerate((70, 250, 1350, 1530, 420, 1180)):
        b += tree(x, 620 + (i % 2) * 40, 560 - (i % 3) * 40, trunk="#1c1410", leaf=("#1f3a22", "#2a4a2a", "#173020"), seed=seed + i)
    if with_stage == "closed":
        b += stage(False, cx)
    elif with_stage == "open":
        b += stage(True, cx)
    elif with_stage == "falling":
        b += stage(False, cx, torn=.55)
    b += path("M560 640 L1040 640 L1500 900 L100 900 Z", "#b8a888", e=op(.35)) + tufts(seed, 700, 900, 24, "#5a7a44")
    return b

def lamp_post(x, y, s=1.0):
    return g(rect(-5, -300, 10, 300, "#2a2a2a") + rect(-22, -340, 44, 48, "#ffe39a") + path("M-30 -340 L30 -340 L0 -370 Z", "#2a2a2a") + glow(0, -316, 160, "#ffc873", .6), x, y, s)

def window_night(x, y, w, h, storm=True, seed=5):
    b = rect(x - 12, y - 12, w + 24, h + 24, "#2a1a14", 4) + vgrad(x, y, w, h, "#10142a", "#2a2e48")
    r = R(seed)
    if storm:
        for _ in range(40):
            a, c = r.uniform(x + 6, x + w - 6), r.uniform(y, y + h - 30)
            b += line(a, c, a - 12, c + r.uniform(18, 40), "#c8d4e8", 2, op(f"{r.uniform(.2, .6):.2f}"))
        for i in range(3):
            b += path(f"M{x - 20} {y + 160 + i * 40} q60 -40 {w + 40} 0", "none", "#8a96a8", 3, op(.25))
    return b + line(x + w / 2, y, x + w / 2, y + h, "#2a1a14", 10) + line(x, y + h * .4, x + w, y + h * .4, "#2a1a14", 8)

def room(col="#8a8062", stripe="#7a7054", floor="#3a251c", fy=650, night=False, lit=True, win=True, storm=False, wx=1100, rugcol="#5a2a3c", seed=1):
    b = wall(col, stripe, floor, fy)
    if win:
        if night or storm:
            b += window_night(wx, 110, 300, 360, storm, seed) + rect(wx - 40, 90, 20, 400, "#5a2a34", 6) + rect(wx + 320, 90, 20, 400, "#5a2a34", 6)
        else:
            b += window(wx, 110, 300, 360, ("#aebcc8", "#dce0dc"), rain=False, seed=seed, curtain="#8a5a46", garden=True)
    b += rug(760, 840, 700, rugcol)
    if lit:
        b += glow(780, 430, 640, "#ffc873", .3)
    return b

def cupboard(x, y, w=240, h=360, col="#4a3020", meds=False):
    b = rect(x, y, w, h, col, 6) + rect(x + 14, y + 14, w - 28, h - 28, "#2a1a10") + line(x + w / 2, y + 14, x + w / 2, y + h - 14, col, 8)
    if meds:
        b += "".join(rect(x + 26 + (i % 4) * 50, y + 36 + (i // 4) * 80, 32, 56, ["#3a8a4a", "#8a5a2a", "#5a7a9a", "#e8e0c8"][i % 4], 4) for i in range(8))
    return b

def trunk(x, y, s=1.0, col="#6a4a2a"):
    return g(rect(-90, -110, 180, 110, col, 8) + rect(-96, -62, 192, 10, "#3a2a1a") + rect(-12, -76, 24, 20, GOLD, 3) + rect(-80, -122, 160, 14, "#5a3c20", 5), x, y, s)

def hatbox(x, y, s=1.0, col="#b8a888"):
    return g(ell(0, -4, 60, 14, col) + rect(-60, -70, 120, 66, col) + ell(0, -70, 60, 14, "#d0c2a0") + line(-60, -36, 60, -36, "#8a7a5a", 4), x, y, s)

def sideboard(x, y, w=420, col="#4a3020"):
    return rect(x, y - 270, w, 270, col, 6) + rect(x + 14, y - 250, w - 28, 120, "#2a1a10") + rect(x + 14, y - 120, w / 2 - 20, 100, "#3a2418") + rect(x + w / 2 + 6, y - 120, w / 2 - 20, 100, "#3a2418") \
        + "".join(circ(x + 60 + i * 60, y - 190, 18, ["#e8e0c8", "#c8d0e0", "#e8e0c8"][i % 3]) for i in range(6))

def desk(x, y, w=380, col="#4a2e1c", papers=True):
    b = rect(x, y - 140, w, 22, col, 4) + rect(x + 10, y - 118, 18, 118, col) + rect(x + w - 28, y - 118, 18, 118, col) + rect(x + 30, y - 118, w - 60, 44, "#3a2216")
    if papers:
        b += path(f"M{x+60} {y-142} l80 -10 l16 26 l-80 10 Z", "#efe9d4") + path(f"M{x+150} {y-142} l70 -4 l10 24 l-70 4 Z", "#f4efe0")
    return b

def divan(x, y, w=420, col="#6a3a30"):
    return rect(x, y - 130, w, 90, col, 18) + rect(x - 16, y - 100, 50, 100, col, 14) + rect(x + w - 34, y - 100, 50, 100, col, 14) + rect(x + 20, y - 60, w - 40, 56, "#7e4a3a", 12) + rect(x + 20, y - 190, w - 40, 70, "#7e4a3a", 12)

def card_table(x, y, w=620, lamp_=True):
    b = path(f"M{x-w/2} {y} L{x+w/2} {y} L{x+w/2+14} {y+30} L{x-w/2-14} {y+30} Z", "#2e5a3a") + rect(x - w / 2 - 14, y + 30, w + 28, 14, "#4a3020") + rect(x - w / 2, y + 44, 16, 120, "#3a2616") + rect(x + w / 2 - 16, y + 44, 16, 120, "#3a2616")
    b += "".join(rect(x - 220 + i * 62, y + 6, 26, 16, "#f4efe0", 2) for i in range(6)) + "".join(circ(x - 180 + i * 60, y + 10, 5, GOLD) for i in range(5))
    if lamp_:
        b += candle(x - 40, y + 2, .6) + candle(x + 220, y + 2, .6)
    return b

def seagull(x, y, s=1.0, flip=1, stuffed=False):
    b = ell(0, -18, 54, 20, "#f4f2ec") + path("M-54 -22 L-100 -14 L-54 -6 Z", "#d8d6d0") + path("M20 -30 C34 -52 52 -50 56 -40 C70 -38 76 -34 56 -30 Z", "#f4f2ec") + circ(46, -42, 3, INK) \
        + path("M-30 -26 C-10 -64 30 -50 40 -26 Z", "#b4b8c0") + path("M-48 -28 L-84 -30 L-52 -16 Z", "#2a2a30")
    if stuffed:
        b += rect(-30, -4, 60, 8, "#5a3a22") + rect(-44, 4, 88, 8, "#4a2e1c")
    else:
        b += line(0, -2, -6, 10, "#d89a30", 3) + line(14, -2, 10, 10, "#d89a30", 3)
    return g(b, x, y, s, flip)

def petals(x, y, n=8, seed=2):
    r = R(seed)
    return "".join(ell(x + r.uniform(-60, 60), y + r.uniform(0, 90), 9, 4, "#fffaf0", f'transform="rotate({r.uniform(0, 180):.0f} {x:.0f} {y:.0f})"') for _ in range(n))

def book(x, y, s=1.0, col="#7a2a2a"):
    return g(rect(-22, -6, 44, 12, col, 2) + rect(-20, -10, 40, 6, "#efe6cc") , x, y, s)

def wisps(seed, n=7, y0=500, y1=600):
    r = R(seed)
    return "".join(glow(r.uniform(300, 1300), r.uniform(y0, y1), r.uniform(20, 44), "#a8e8c0", .5) for _ in range(n))

def croquet_bg(seed=5, tree_=True):
    b = sky("noon") + clouds(seed, 4, 60, 220) + far_shore(470, "#3a5a4a", seed) + lake(470, 560, False, seed) + grass(560, ("#6a9a48", "#3e6a30"), seed, 60)
    b += house(1330, 600, 1.15, wall_="#e8dcc0", roof="#6a3a2a") + rect(1140, 560, 440, 40, "#e0d8c4") + "".join(rect(x, 400, 26, 160, "#f4eedc") for x in (1160, 1260, 1360, 1460, 1540))
    b += "".join(rect(x, 600 + i, 90, 14, c) for i, (x, c) in enumerate(((120, "#d84a4a"), (560, "#e8c84a"), (900, "#4a7ad8"))))
    # croquet hoops and balls
    for x, y in ((420, 770), (760, 820), (1050, 760), (1240, 850)):
        b += path(f"M{x-28} {y} C{x-28} {y-50} {x+28} {y-50} {x+28} {y}", "none", "#e8e8e8", 5)
    b += circ(520, 800, 14, "#d84a4a") + circ(960, 840, 14, "#4a7ad8") + circ(1180, 810, 14, "#e8c84a")
    # flower beds
    b += "".join(circ(x, 640 + (x * 3) % 22, 9, c) for x, c in ((60, "#e86a8a"), (110, "#f0d060"), (150, "#e86a8a"), (200, "#f4f4f4"), (260, "#f0d060"), (330, "#e86a8a")))
    if tree_:
        b += tree(130, 880, 900, trunk="#3a2a1a", leaf=("#3a6a30", "#4e8238", "#2e5a28"), seed=seed + 9)
    return b

def lake_bank(time="noon", seed=5):
    return sky(time) + clouds(seed, 4, 60, 220) + far_shore(500, "#3a5a4a", seed) + lake(500, 640, False, seed) + grass(640, ("#6a9a48", "#3e6a30"), seed, 50) \
        + house(210, 560, .8, wall_="#e4d8bc", roof="#6a4a3a") + tree(1500, 800, 700, trunk="#3a2a1a", leaf=("#3a6a30", "#4e8238", "#2e5a28"), seed=seed + 4)

def dining_bg(seed=2, night=False):
    b = room("#9a9068", "#8a8058", "#3a251c", 650, night, not night, True, False, 1180, "#6a2a34", seed)
    b += sideboard(80, 650, 420) + cupboard(560, 150, 220, 330, meds=True) + rect(540, 120, 260, 16, "#3a2616")
    return b

def study_bg(seed=4, storm=True):
    b = room("#5a4c3a", "#4e4030", "#2e2018", 650, True, False, True, True, 1230, "#3a2a2a", seed)
    b += rect(60, 120, 330, 530, "#3a2616") + "".join(rect(78 + (i % 4) * 74, 138 + (i // 4) * 100, 58, 84, ["#6a2a2a", "#2a4a5a", "#8a6a2a", "#3a3a5a", "#5a3a2a"][(i * 3) % 5]) for i in range(20))
    b += desk(1180, 650, 360) + divan(430, 650, 400) + lamp(1330, 508, .75, "#3a8a5a")
    b += glow(1000, 450, 620, "#ffc873", .22)
    return b

def hall_bg(seed=3):
    b = room("#8a8266", "#7a7258", "#3a251c", 650, False, True, True, False, 1180, "#5a2a34", seed)
    b += rect(140, 140, 280, 500, "#4a3a30") + rect(156, 156, 248, 480, "#6a5648") + circ(380, 400, 10, GOLD) + rect(600, 90, 220, 140, GOLD, 4) + rect(610, 100, 200, 120, "#4a5a50")
    return b

def dark_figure(x, y, s=1.0):
    return g(ell(0, -300, 26, 32, "#0a0a12") + path("M-40 -250 C-50 -150 -50 -50 -40 0 L40 0 C50 -50 50 -150 40 -250 Z", "#0a0a12"), x, y, s)



def pillars(col="#e4dcc6"):
    return "".join(rect(x, 100, 46, 550, col, 4) + rect(x - 8, 100, 62, 22, "#cfc6aa", 3) + rect(x - 8, 628, 62, 22, "#cfc6aa", 3) for x in (240, 520, 800))

def sitting_room(seed=1, night=False, wx=1180):
    b = room("#a89c78", "#988c68", "#4a3020", 650, night, not night, True, False, wx, "#3a5a7a", seed)
    b += pillars() + rect(0, 640, 1600, 12, "#7a6a48")
    return b

def birches(seed=3, n=9, col="#e8e4d8", y=900, tall=760):
    r = R(seed)
    out = ""
    for i in range(n):
        x = r.uniform(40, 1560)
        w = r.uniform(18, 34)
        out += rect(x, y - tall, w, tall, col, 3) + "".join(rect(x, y - tall + r.uniform(40, tall - 40), w, 8, "#2a2a2a", 2) for _ in range(6))
        out += "".join(ell(x + w / 2 + r.uniform(-90, 90), y - tall + r.uniform(-20, 140), r.uniform(50, 90), r.uniform(26, 50), r.choice(["#7aa05a", "#6a9250", "#8ab068"]), op(.9)) for _ in range(4))
    return out

def fir_avenue(seed=4):
    b = sky("gold") + hill(520, "#2a4a36", seed, 16) + vgrad(0, 520, 1600, 140, "#6a98c8", "#9ac0e0") + grass(640, ("#58783c", "#2e4a28"), seed)
    for i, x in enumerate((60, 200, 340, 1260, 1400, 1540, 120, 1330)):
        h = 560 + (i % 3) * 60
        b += path(f"M{x-110} 700 L{x} {700-h} L{x+110} 700 Z", "#1f4430") + path(f"M{x-85} 640 L{x} {640-h*.8:.0f} L{x+85} 640 Z", "#2a5a40")
    b += path("M640 900 L760 640 L840 640 L1000 900 Z", "#b8a888", e=op(.5))
    return b

def act1_sisters():
    b = sitting_room(1) + table(1060, 560, 340, 160) + plate(1060, 548, "#b8602c", .8)
    b += olga(520, 890, 1.95, 1, arm=[(20, 70), (40, 100)]) + masha(840, 890, 1.9, 1, sit=True, seat="#4a2e1c", arm=[(30, 80), (60, 70)]) + irina(1230, 890, 1.95, -1, arm=[(-10, 70), (-14, 112)])
    return b

def act2_cards():
    b = room("#8a7c5e", "#7a6c50", "#3a251c", 650, True, True, True, False, 1230, "#3a2a2a", 2) + table(700, 640, 520, 190, "#2e5a3a") + lamp(700, 600, .9, "#c8603c") + glow(780, 430, 640, "#ffc873", .3)
    b += irina(520, 890, 1.75, 1, sit=True, seat="#4a2e1c", arm=[(40, 80), (90, 70)]) + masha(1020, 890, 1.8, -1, sit=True, seat="#4a2e1c", arm=[(-40, 70), (-60, 56)]) + olga(1330, 890, 1.9, -1, arm=[(-10, 70), (-20, 110)])
    return b

def act3_fire():
    b = room("#6a6a74", "#5c5c66", "#32241c", 650, True, False, True, True, 1180, "#5a2a34", 3) + glow(1330, 300, 700, "#ff7a3a", .45)
    b += rect(150, 160, 280, 500, "#8a8a98", 6) + rect(420, 200, 14, 440, "#6a6a78") + divan(820, 650, 420)
    b += masha(960, 800, 1.6, 1, tilt=70, arm=[(30, 40), (50, 20)]) + olga(560, 890, 1.95, 1, arm=[(30, 60), (50, 90)]) + irina(1400, 890, 1.9, -1, arm=[(-20, 70), (-10, 110)], tilt=-8) + anfisa(300, 890, 1.8, 1, arm=[(30, 60), (40, 100)])
    return b

def act4_garden():
    b = fir_avenue(5) + irina(560, 890, 1.9, 1, arm=[(30, 70), (50, 110)]) + tuzenbach(940, 890, 1.9, -1, arm=[(-30, 70), (-50, 100)])
    return b

def vershinin_arrives():
    b = sitting_room(6) + vershinin(1000, 890, 1.95, -1, arm=[(-30, 70), (-50, 110)]) + olga(560, 890, 1.9, 1, arm=[(40, 60), (70, 80)]) + irina(320, 890, 1.85, 1, arm=[(20, 70), (30, 112)]) + masha(1300, 890, 1.85, -1, sit=True, seat="#4a2e1c", arm=[(-30, 80), (-50, 70)])
    return b

def samovar_gift():
    b = sitting_room(7) + table(820, 560, 380, 170) + samovar(820, 548, 1.5)
    b += chebutikin(460, 890, 1.95, 1, arm=[(50, 60), (100, 70)]) + irina(1180, 890, 1.9, -1, arm=[(-30, 60), (-60, 50)]) + masha(1400, 890, 1.85, -1, arm=[(-10, 70), (-20, 110)]) + olga(1010, 890, 1.9, -1, arm=[(-20, 70), (-30, 112)])
    return b

def piano_andrey():
    b = sitting_room(8) + piano(1050, 650, 1.1) + andrey(620, 890, 1.95, 1, arm=[(30, 70), (60, 90)]) + natasha(320, 890, 1.9, 1, arm=[(30, 70), (40, 112)])
    return b

def masha_vershinin():
    b = room("#6a5c46", "#5a4c38", "#2e2018", 650, True, True, True, False, 1230, "#3a2a2a", 9) + lamp(800, 620, .9) + glow(800, 430, 620, "#ffc873", .3)
    b += masha(580, 890, 1.9, 1, sit=True, seat="#4a2e1c", arm=[(40, 80), (80, 70)]) + vershinin(1050, 890, 1.95, -1, arm=[(-30, 70), (-50, 90)])
    return b

def clock_smash():
    b = room("#6a6a74", "#5c5c66", "#32241c", 650, True, False, True, True, 1180, "#5a2a34", 10) + glow(1330, 300, 600, "#ff7a3a", .35)
    b += chebutikin(780, 890, 1.95, 1, arm=[(40, 70), (60, 120)]) + g(rect(-24, -8, 48, 16, "#c8a050", 3) + circ(0, -30, 20, "#efe6cc"), 880, 880, 1.2) + kuligin(1180, 890, 1.9, -1, arm=[(-30, 70), (-50, 110)]) + olga(430, 890, 1.9, 1, arm=[(20, 70), (30, 112)])
    return b

def brother_speaks():
    b = room("#6a6a74", "#5c5c66", "#32241c", 650, True, False, True, True, 1180, "#5a2a34", 11) + glow(1330, 300, 600, "#ff7a3a", .3)
    b += andrey(600, 890, 1.95, 1, arm=[(40, 70), (80, 60)]) + olga(1080, 890, 1.9, -1, arm=[(-20, 70), (-30, 112)]) + irina(1330, 890, 1.85, -1, arm=[(-10, 70), (-14, 112)])
    return b

def masha_farewell():
    b = fir_avenue(12) + masha(640, 890, 1.9, 1, arm=[(40, 60), (80, 50)]) + vershinin(960, 890, 1.95, -1, arm=[(-40, 60), (-70, 50)])
    return b

def sisters_end():
    b = fir_avenue(13) + olga(560, 890, 1.95, 1, arm=[(30, 60), (60, 70)]) + masha(800, 890, 1.9, 1, arm=[(-30, 70), (-10, 100)]) + irina(1030, 890, 1.9, -1, arm=[(-30, 60), (-60, 70)]) + glow(800, 500, 700, "#ffd890", .18)
    return b

SCENES = [("act1", "01_name_day", act1_sisters), ("act2", "02_cards", act2_cards), ("act3", "03_fire", act3_fire), ("act4", "04_fir_avenue", act4_garden),
          ("f", "05_vershinin_arrives", vershinin_arrives), ("f", "06_samovar", samovar_gift), ("f", "07_piano", piano_andrey), ("f", "08_masha_vershinin", masha_vershinin),
          ("f", "09_clock", clock_smash), ("f", "10_brother_speaks", brother_speaks), ("f", "11_farewell", masha_farewell), ("f", "12_sisters_end", sisters_end)]
NAMES = {n: fn for _, n, fn in SCENES}


def cover(lang="en"):
    S_ = 3000
    b = f'<rect width="{S_}" height="{S_}" fill="#1a2a48"/>' + vgrad(0, 0, S_, 2400, "#1c2c4c", "#6a4a6a", "#e8a878")
    r = R(77)
    b += glow(1500, 1500, 1100, "#ffd8a0", .3)
    for i in range(14):
        x = r.uniform(0, S_); w = r.uniform(34, 70)
        b += rect(x, 1250, w, 1750, "#e8e4d8", 4) + "".join(rect(x, 1350 + k * 280 + r.uniform(0, 80), w, 14, "#2a2a2a", 3) for k in range(5))
    b += rect(0, 2350, S_, 650, "#1c2e24")
    for x, fn, kw in ((900, olga, {}), (1500, masha, {}), (2100, irina, {})):
        b += fn(x, 2850, 3.1, 1, **kw)
    if lang == "ru":
        a, t, sub = "АНТОН ЧЕХОВ", [("Три сестры", 360)], ["ДРАМА В ЧЕТЫРЁХ ДЕЙСТВИЯХ"]
    else:
        a, t, sub = "ANTON CHEKHOV", [("Three Sisters", 360)], ["A DRAMA IN FOUR ACTS · 1901"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="200" font-size="100" letter-spacing="30" fill="{GOLD}">{a}</text>'
    y = 560
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y + 150 + k * 120}" font-size="{70 if lang == "ru" else 78}" letter-spacing="14" fill="{CREAM}" opacity=".9">{w}</text>'
    return svg(b + txt + "</g>", S_, S_, False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for n, fn in NAMES.items():
        artlib._ids[0] = 0
        _new = svg(fn())
        if not os.path.exists(f"art/{n}.svg") or open(f"art/{n}.svg").read() != _new:
            open(f"art/{n}.svg", "w").write(_new)
    for _f, _l in (("art/cover.svg", "en"), ("art/cover_ru.svg", "ru")):
        artlib._ids[0] = 0
        _new = cover(_l)
        if not os.path.exists(_f) or open(_f).read() != _new:
            open(_f, "w").write(_new)
    print(len(NAMES), "pictures + covers")

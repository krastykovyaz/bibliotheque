#!/usr/bin/env python3
"""The illustrations of The Seagull: art/*.svg (1600x900) and the two covers (3000x3000). Flat-colour figures (artlib, as in Rudin), the same people look the same everywhere:
Arkadina stately, light brown hair in a knot, wine-red dress; Treplev slim, dark hair, dark blue jacket; Sorin old, grey beard, brown frock coat, a stick;
Nina slim, fair long hair, white dress; Shamrayev stout, black moustache, green-grey coat; Polina Andreyevna brown hair, brown dress; Masha dark hair, black dress;
Trigorin lean, light-brown hair and a small beard, a grey summer suit; Dorn grey beard, a light linen suit; Medvedenko thin, long untidy hair, a shabby brown coat.
Nothing shows the shot of the last act: that picture ends with the card table (the shot is behind the stage), no weapon is pictured except the hunting gun
of Act II, slung over Treplev's shoulder, and the seagull lies on the ground whole and clean.
SCENES (below) lists where every picture starts (act, paragraph of the English translation) and is written to scenes_plan.json for build_inputs.py.
Run in this folder: it writes art/*.svg (render.py makes the PNGs)."""
import json, math, os
import artlib
from artlib import *


# ---------------------------------------------------------------- the people
def arkadina(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s * 1.02, flip, **{**dict(dress="#8a2a4a", hair="#7a4a2a", style="bun", wide=1.05), **k})

def treplev(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * .98, flip, **{**dict(coat="#2a3350", hair="#2a1c14", style="short", trousers="#1c1c28", wide=.86, tall=1.02), **k})

def sorin(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * .95, flip, **{**dict(coat="#5a4a36", hair="#c8c4bc", style="short", beard=("#cfcac2", 54), trousers="#3a3228", wide=1.15, tilt=4), **k})

def nina(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s * .96, flip, **{**dict(dress="#f4f0e8", hair="#c8a05c", style="long", wide=.85), **k})

def shamrayev(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * 1.02, flip, **{**dict(coat="#44503e", hair="#2a2018", style="short", moust="#1c140e", wide=1.28, trousers="#2a2a2a", chain=True), **k})

def polina(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s * .98, flip, **{**dict(dress="#6e5a46", hair="#5a4028", style="bun", wide=.98), **k})

def masha(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s * .96, flip, **{**dict(dress="#1c1c26", hair="#241812", style="bun", collar="#3a3a46", wide=.9), **k})

def trigorin(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * 1.0, flip, **{**dict(coat="#8a877a", hair="#6a5236", style="short", beard=("#6a5236", 24), trousers="#6a685c", wide=.95, tall=1.03), **k})

def dorn(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * 1.0, flip, **{**dict(coat="#d6d0bc", hair="#b0b0b0", style="short", beard=("#b8b8b8", 50), trousers="#b0aa98", wide=1.0), **k})

def medvedenko(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * .96, flip, **{**dict(coat="#4a4036", hair="#6a4a2a", style="long", trousers="#2a2420", wide=.8), **k})

def yakov(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * .96, flip, **{**dict(coat="#6a5a4a", hair="#3a2a1a", style="short", trousers="#3a3228", wide=.95), **k})

def maid(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s * .92, flip, **{**dict(dress="#7a5a6a", hair="#5a3a22", style="scarf"), **k})

def cook(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * .96, flip, **{**dict(coat="#ddd8cc", hair="#3a2a1a", style="cook", apron=True, wide=1.1), **k})


# ---------------------------------------------------------------- things and places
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


# ---------------------------------------------------------------- Act I: a part of the park, the evening
def stage_dusk():
    b = park("dusk", 3, "closed") + chair(300, 820, 1.2) + chair(470, 850, 1.2) + chair(1180, 840, 1.2) + chair(1340, 820, 1.2) + table(1450, 720, 150, 120, "#c8b48a")
    b += yakov(840, 440, .55, 1, arm=[(30, -20), (50, -60)]) + yakov(960, 450, .5, -1)
    b += masha(260, 760, .82, 1, arm=[(14, 66), (22, 116)]) + medvedenko(360, 770, .85, 1) + glow(800, 780, 500, "#f0b878", .12)
    return b

def masha_medvedenko():
    b = park("dusk", 4, "closed", 1050) + bench(780, 870, 520)
    b += masha(660, 868, 1.65, 1, sit=True, arm=[(30, 40), (70, 50)], arm2=[(14, 50), (30, 70)]) + medvedenko(900, 868, 1.65, -1, sit=True, arm=[(20, 80), (50, 110)])
    b += rect(670, 560, 40, 18, "#2a2a2a", 4)
    return b

def sorin_treplev():
    b = park("dusk", 5, "closed") + chair(520, 880, 1.8, "#4a2e1c")
    b += sorin(520, 880, 1.75, 1, sit=True, arm=[(30, 60), (60, 120)]) + line(600, 780, 620, 880, "#2a1a10", 7)
    b += treplev(900, 880, 1.8, -1, arm=[(-60, 20), (-100, -60)], arm2=[(-30, 40), (-40, 80)])
    return b

def petals_scene():
    b = park("dusk", 6, "closed") + chair(470, 880, 1.8, "#4a2e1c") + chair(950, 880, 1.8, "#4a2e1c")
    b += sorin(470, 880, 1.75, 1, sit=True, arm=[(24, 70), (50, 118)]) + treplev(950, 880, 1.8, -1, sit=True, arm=[(-40, 70), (-90, 40)], arm2=[(-70, 30), (-120, 2)])
    b += circ(810, 540, 12, "#f0d050") + circ(822, 536, 8, "#f8f0d0") + petals(810, 560, 9)
    return b

def nina_arrives():
    b = park("dark", 7, "closed") + moon(1250, 400, 34) + chair(300, 880, 1.7, "#4a2e1c")
    b += sorin(300, 880, 1.7, 1, sit=True, arm=[(24, 70), (50, 118)]) + treplev(760, 880, 1.8, 1, arm=[(70, 60), (130, 30)], arm2=[(-10, 60), (0, 112)])
    b += nina(1180, 880, 1.8, -1, arm=[(-50, 50), (-110, 20)], arm2=[(-10, 60), (10, 108)]) + glow(1180, 500, 300, "#f0e6c8", .12)
    return b

def by_the_elm():
    b = sky("dark") + moon(1300, 360, 40) + hill(500, "#1a2a24", 12, 14) + grass(600, ("#243a2a", "#12201a"), 12)
    b += tree(560, 900, 860, trunk="#120c08", leaf=("#142a1c", "#1c3624", "#0e2016"), seed=21) + tree(1450, 700, 520, trunk="#120c08", leaf=("#142a1c", "#1c3624", "#0e2016"), seed=22)
    b += treplev(800, 890, 1.9, 1, arm=[(50, 70), (96, 56)]) + nina(1010, 890, 1.9, -1, arm=[(-50, 70), (-96, 56)], arm2=[(-10, 60), (6, 110)]) + glow(900, 520, 360, "#f0e6c8", .1)
    b += rect(0, 0, W, H, "#0a0a20", e=op(.2))
    return b

def polina_dorn():
    b = park("dark", 8, "closed", 700) + moon(1320, 330, 30) + lamp_post(1380, 780, 1.1)
    b += polina(560, 880, 1.8, 1, arm=[(50, 40), (96, 6)], arm2=[(30, 70), (50, 114)]) + g(path("M0 0 q-10 -50 0 -60 q18 -6 24 20 l4 40 Z", "#2a2a2a") + path("M40 0 q-10 -50 0 -60 q18 -6 24 20 l4 40 Z", "#2a2a2a"), 700, 700, 1.0)
    b += dorn(960, 880, 1.8, -1, arm=[(-20, 70), (-30, 120)], arm2=[(-14, 56), (-4, 96)])
    return b

def audience():
    b = park("dark", 9, "closed", 330) + moon(1320, 320, 30)
    figs = [(arkadina, 860, -1, dict(arm=[(-30, 66), (-40, 112)])), (sorin, 1010, -1, dict(arm=[(-20, 66), (-60, 100)])), (trigorin, 1170, -1, {}), (shamrayev, 1330, -1, {}),
            (medvedenko, 1470, -1, {}), (masha, 700, -1, {})]
    b += chair(1000, 700, .7) + chair(1180, 720, .7)
    for fn, x, fl, kw in figs:
        b += fn(x, 700 + (x % 40), 1.35, fl, **kw)
    b += treplev(620, 870, 1.6, 1, arm=[(30, 80), (36, 120)]) + glow(900, 500, 500, "#f0e6c8", .08)
    return b

def nina_on_rock():
    b = sky("night") + moon(1190, 300, 52) + far_shore(470, "#10182a", 3) + lake(470, 640, True, 4, 1190) + grass(640, ("#14201c", "#0a120e"), 5, 20)
    b += ell(800, 760, 220, 80, "#3a3e48") + ell(760, 730, 150, 70, "#4a4e58") + nina(770, 770, 1.9, 1, sit=True, arm=[(30, 60), (70, 60)], arm2=[(14, 56), (30, 90)]) + wisps(12, 4, 560, 640)
    b += "".join(dark_figure(x, 920, .62) for x in (150, 330, 1250, 1430)) + rect(0, 0, W, H, "#050514", e=op(.18))
    return b

def curtain_falls():
    b = park("dark", 10, "falling", 800) + moon(1380, 260, 26)
    b += treplev(500, 890, 1.9, 1, arm=[(50, 20), (80, -50)], arm2=[(30, 60), (60, 100)]) + arkadina(1050, 880, 1.7, -1, arm=[(-30, 66), (-40, 112)]) + sorin(1260, 880, 1.7, -1, arm=[(-20, 70), (-30, 120)])
    b += glow(500, 500, 300, "#e86a4a", .1)
    return b

def evening_group():
    b = park("dark", 11, "open", 560) + moon(1360, 300, 34) + lamp_post(300, 760, 1.0)
    b += chair(900, 860, 1.5) + arkadina(900, 860, 1.5, -1, sit=True, arm=[(-40, 50), (-70, 20)]) + trigorin(1120, 880, 1.7, -1, arm=[(-20, 70), (-30, 116)]) + dorn(1320, 880, 1.7, -1, arm=[(-30, 40), (-60, 20)])
    b += circ(826, 590, 5, "#ff9a30") + sorin(560, 880, 1.7, 1, arm=[(20, 70), (30, 120)])
    return b

def nina_meets():
    b = park("dark", 12, "open", 500) + moon(1380, 320, 30) + glow(900, 500, 500, "#f0e6c8", .06)
    b += arkadina(800, 890, 1.85, 1, arm=[(50, 40), (86, 10)]) + nina(1000, 890, 1.85, -1, arm=[(-30, 70), (-30, 116)]) + trigorin(1340, 890, 1.8, -1, arm=[(-20, 70), (-10, 100)], arm2=[(-20, 60), (-10, 100)])
    b += g(ell(0, 0, 50, 8, "#4a4030") + path("M-30 0 Q0 -40 30 0 Z", "#4a4030"), 1235, 826, 1.0)
    return b

def nina_leaves():
    b = park("dark", 13, "open", 500) + moon(1380, 320, 30)
    b += sorin(500, 890, 1.8, 1, arm=[(70, 60), (130, 20)], arm2=[(-8, 62), (4, 112)]) + nina(900, 890, 1.85, 1, arm=[(20, 70), (40, 110)]) + arkadina(1250, 890, 1.8, -1, arm=[(-30, 66), (-40, 112)])
    b += path("M1020 640 q40 -10 80 6", "none", "#f4f0e8", 4, op(.5)) + path("M1040 680 q40 -10 90 6", "none", "#f4f0e8", 4, op(.4))
    return b

def dorn_treplev():
    b = park("dark", 14, "closed", 800) + moon(1380, 250, 26) + lamp_post(1380, 800, 1.0)
    b += dorn(760, 890, 1.9, 1, arm=[(50, 60), (74, 20)], arm2=[(20, 60), (50, 30)]) + treplev(960, 890, 1.9, -1, arm=[(-50, 70), (-80, 30)], arm2=[(-10, 60), (-30, 20)])
    return b

def masha_dorn():
    b = park("dark", 15, "closed", 360) + moon(1350, 260, 28) + grass(780, ("#243a2a", "#12201a"), 16, 30)
    b += dorn(900, 900, 1.95, -1, arm=[(-30, 50), (-50, 20)], arm2=[(-20, 60), (-10, 100)]) + masha(740, 900, 1.9, 1, tilt=-6, arm=[(30, 60), (50, 70)], arm2=[(14, 56), (30, 90)])
    b += g(rect(-20, -14, 40, 14, "#c8a850", 3) + rect(-14, -20, 28, 8, "#a88838", 3), 1260, 860, 1.0) + "".join(path(f"M{1220+i*18} 880 q4 -30 12 -34", "none", "#4a6a34", 4) for i in range(6))
    return b


# ---------------------------------------------------------------- Act II: the croquet lawn
def croquet_lawn():
    b = croquet_bg(21) + bench(1030, 850, 420, "#6a4a2a")
    b += dorn(1030, 850, 1.75, 1, sit=True, arm=[(60, 70), (90, 56)]) + book(1100, 640, 1.1) + arkadina(560, 880, 1.8, 1, arm=[(30, 40), (30, 80)], arm2=[(-40, 40), (-60, 90)]) + masha(740, 880, 1.8, -1, arm=[(-14, 66), (-22, 116)])
    return b

def sorin_chair():
    b = croquet_bg(22, False) + bench(1050, 870, 360, "#6a4a2a") + tree(150, 880, 900, trunk="#3a2a1a", leaf=("#3a6a30", "#4e8238", "#2e5a28"), seed=31)
    b += arkadina(1000, 870, 1.7, -1, sit=True, arm=[(-40, 60), (-70, 80)]) + nina(1130, 870, 1.7, -1, sit=True, arm=[(-50, 50), (-90, 50)])
    b += wheelchair(520, 880, 1.7) + sorin(520, 880, 1.6, 1, sit=True, arm=[(20, 70), (36, 114)]) + medvedenko(300, 880, 1.7, 1, arm=[(70, 20), (110, 10)], arm2=[(60, 20), (110, 14)])
    return b

def horses_quarrel():
    b = croquet_bg(23) + hill(520, "#9a8a4a", 5, 8) + g(rect(-130, -80, 260, 70, "#9a7a3a") + circ(-90, -8, 36, "#4a3020") + circ(90, -8, 36, "#4a3020"), 1250, 640, .8)
    b += shamrayev(1100, 900, 1.95, -1, arm=[(-60, 20), (-110, -50)], arm2=[(-20, 50), (-30, 90)]) + arkadina(520, 900, 1.85, 1, arm=[(50, 50), (110, 10)], arm2=[(20, 66), (30, 110)]) + sorin(760, 900, 1.6, 1, arm=[(30, 70), (40, 120)])
    return b

def polina_plea():
    b = croquet_bg(24, False) + tree(1450, 900, 800, trunk="#3a2a1a", leaf=("#3a6a30", "#4e8238", "#2e5a28"), seed=33)
    b += polina(620, 890, 1.9, 1, arm=[(50, 40), (90, 20)], arm2=[(30, 56), (60, 70)]) + dorn(900, 890, 1.9, -1, arm=[(-20, 70), (-30, 120)], arm2=[(-10, 60), (4, 112)])
    b += nina(1230, 700, .95, -1, arm=[(-30, 60), (-60, 80)]) + "".join(circ(1130 + i * 12, 700 + (i % 3) * 5, 6, ["#e86a8a", "#f0d060", "#f4f4f4"][i % 3]) for i in range(5))
    return b

def seagull_feet():
    b = lake_bank("noon", 25)
    b += nina(800, 880, 1.95, 1, arm=[(30, 80), (40, 120)]) + treplev(540, 880, 1.95, 1, arm=[(20, 70), (36, 114)], arm2=[(-4, 60), (-10, 104)])
    b += line(480, 560, 560, 760, "#4a3a2a", 8) + seagull(990, 888, 1.45, -1) + glow(990, 800, 160, "#ffffff", .15)
    return b

def trigorin_notebook():
    b = lake_bank("noon", 26) + bench(1140, 860, 300, "#6a4a2a")
    b += trigorin(700, 890, 1.95, 1, arm=[(30, 80), (60, 130)], arm2=[(40, 60), (70, 40)]) + book(790, 650, 1.0, "#2a2a2a")
    b += g(line(0, 0, 0, -380, "#6a4a2a", 6) + path("M0 -380 q160 -30 280 130", "none", "#8a8a8a", 2), 600, 880, 1.0) + g(path("M-34 -60 L34 -60 L26 0 L-26 0 Z", "#7a8a9a"), 880, 890, 1.0)
    b += nina(1300, 890, 1.9, -1, arm=[(-20, 70), (-30, 114)])
    return b

def trigorin_confession():
    b = lake_bank("gold", 27) + bench(920, 870, 560, "#6a4a2a")
    b += trigorin(800, 870, 1.8, 1, sit=True, arm=[(60, 40), (110, -30)], arm2=[(30, 50), (50, 20)]) + nina(1080, 870, 1.8, -1, sit=True, arm=[(-30, 80), (-30, 120)])
    b += g(rect(-70, -40, 140, 40, "#f4f0ea") + rect(-60, -60, 120, 24, "#f4f0ea") + rect(-48, -4, 8, 30, "#f4f0ea") + rect(36, -4, 8, 30, "#f4f0ea"), 1280, 220, 1.4)
    return b

def far_shore_scene():
    b = lake_bank("gold", 28)
    b += nina(700, 880, 1.95, 1, arm=[(70, 20), (150, -20)], arm2=[(10, 60), (20, 108)]) + trigorin(1000, 880, 1.95, 1, arm=[(30, 80), (50, 126)], arm2=[(40, 70), (70, 60)]) + bench(1340, 860, 260, "#6a4a2a") + seagull(1320, 700, .9, -1)
    return b

def arkadina_window():
    b = sky("gold") + croquet_bg(29, False) + rect(0, 0, W, H, "#e8dcc0") + "".join(rect(x, 90, 60, 800, "#e0d8c4") for x in (60, 1480))
    b += rect(520, 120, 560, 460, "#7a5a3a") + rect(552, 152, 496, 396, "#c8d8e8") + rect(780, 152, 40, 396, "#7a5a3a") + path("M552 152 C640 300 700 300 780 540 L552 548 Z", "#f0e6d0", e=op(.9))
    b += g(arkadina(0, 0, 1, 1), 800, 580, 1.2) + rect(500, 560, 600, 40, "#6a4a2a")
    b += trigorin(380, 900, 1.9, 1, arm=[(30, 80), (60, 120)], arm2=[(40, 60), (70, 40)], tilt=-4) + nina(1220, 900, 1.9, -1, arm=[(-20, 70), (-30, 114)]) + rect(0, 0, W, H, "#e8c890", e=op(.08))
    return b


# ---------------------------------------------------------------- Act III: the dining-room
def dining_masha_trigorin():
    b = dining_bg(31) + trunk(1330, 880, 1.5) + hatbox(1180, 880, 1.2) + hatbox(1450, 780, .9, "#9a8868")
    b += g(table(0, 0, 640, 200, "#f2ecda"), 800, 640, 1.0) + plate(740, 650, "#b8602c", 1.2) + cup(920, 646, 1.3) + g(ell(0, 0, 14, 4, "#cfd6e4") + rect(-8, -50, 16, 50, "#a8d0c0") + rect(-4, -66, 8, 18, "#a8d0c0"), 660, 640, 1.6)
    b += trigorin(650, 800, 1.75, 1, sit=True, seat="#4a2e1c", arm=[(40, 60), (80, 40)]) + masha(1060, 880, 1.85, -1, arm=[(-30, 50), (-70, 20)], arm2=[(-10, 60), (6, 110)])
    return b

def medallion():
    b = dining_bg(32) + trunk(1400, 880, 1.4) + window(780, 150, 260, 300, ("#aebcc8", "#dce0dc"), rain=False, seed=4)
    b += nina(560, 890, 1.95, 1, arm=[(60, 50), (110, 40)], arm2=[(10, 60), (24, 108)]) + trigorin(980, 890, 1.95, -1, arm=[(-60, 60), (-90, 50)], arm2=[(-10, 60), (6, 110)])
    b += g(circ(0, 0, 20, "#d8b048") + circ(0, 0, 14, "#f0d880") + line(0, -20, 0, -60, "#c89838", 3), 700, 640, 1.1)
    return b

def money():
    b = dining_bg(33) + trunk(1330, 880, 1.3) + g(table(0, 0, 440, 160, "#f2ecda"), 780, 700, 1.0)
    b += arkadina(560, 890, 1.9, 1, arm=[(40, 66), (90, 40)], arm2=[(10, 62), (24, 108)]) + sorin(1010, 890, 1.85, -1, coat="#1c1c28", trousers="#1c1c28", chain=False, arm=[(-30, 66), (-50, 112)])
    b += circ(980, 620, 10, "#e8c848") + path("M1000 640 l12 -16 l12 16 l-18 -10 l18 0 Z", "#f0d860") + yakov(1480, 880, 1.7, -1, arm=[(-30, 80), (-60, 100)])
    return b

def sorin_faint():
    b = dining_bg(34) + cupboard(1210, 190, 200, 340, meds=False) + g(table(0, 0, 360, 160, "#f2ecda"), 400, 720, 1.0)
    b += sorin(780, 890, 1.9, 1, coat="#1c1c28", trousers="#1c1c28", tilt=-12, arm=[(-30, 60), (-20, 120)]) + arkadina(960, 890, 1.9, -1, arm=[(-60, 40), (-100, 10)], arm2=[(-30, 50), (-50, 100)])
    b += treplev(1230, 890, 1.85, -1, arm=[(-20, 70), (-30, 116)]) + g(rect(-30, -14, 60, 10, "#f4f0ea"), 1230, 540, 1.0) + g(ell(0, 0, 28, 20, "#f4f0ea"), 1226, 553, 1.0) + medvedenko(1450, 890, 1.8, -1, arm=[(-20, 60), (-30, 106)])
    return b

def bandage():
    b = dining_bg(35)
    b += chair(700, 890, 1.9) + treplev(700, 890, 1.9, 1, sit=True, arm=[(20, 70), (34, 116)]) + g(ell(0, 0, 36, 28, "#f4f0ea"), 705, 503, 1.0) + g(ell(0, 0, 36, 14, "#f4f0ea"), 705, 520, 1.0)
    b += arkadina(960, 890, 1.9, -1, arm=[(-50, 40), (-70, 0)], arm2=[(-20, 60), (-30, 104)]) + g(rect(-24, -12, 48, 24, "#e8e0c8", 3), 1220, 730, 1.0)
    return b

def mother_son_quarrel():
    b = dining_bg(36)
    b += treplev(620, 890, 1.95, 1, arm=[(60, 10), (90, -60)], arm2=[(20, 60), (40, 100)]) + arkadina(1040, 890, 1.9, -1, arm=[(-50, 20), (-100, -20)], arm2=[(-10, 60), (0, 104)])
    b += g(path("M0 0 q40 -20 80 0 q-40 24 -80 0 Z", "#f4f0ea"), 850, 560, 1.4) + glow(800, 520, 300, "#e86a4a", .08)
    return b

def trigorin_arkadina():
    b = dining_bg(37)
    b += trigorin(560, 890, 1.95, 1, arm=[(50, -30), (30, -70)], arm2=[(20, 60), (30, 100)]) + arkadina(940, 890, 1.9, -1, arm=[(-60, 50), (-100, 20)], arm2=[(-30, 60), (-60, 80)])
    return b

def arkadina_kneels():
    b = dining_bg(38)
    b += arkadina(660, 890, 1.9, 1, tilt=8, arm=[(40, 80), (70, 120)], arm2=[(30, 70), (60, 130)]) + g(rect(-70, -26, 150, 26, "#8a2a4a", 8), 650, 890, 1.0) + trigorin(980, 890, 1.95, -1, arm=[(-20, 70), (-30, 116)], arm2=[(-20, 50), (-60, 80)])
    return b

def departure():
    b = hall_bg(39) + trunk(380, 880, 1.2) + hatbox(560, 880, 1.0)
    b += shamrayev(1450, 890, 1.8, -1, arm=[(-30, 40), (-60, 30)]) + arkadina(900, 890, 1.85, -1, arm=[(-40, 60), (-60, 80)]) + maid(1100, 890, 1.7, -1, arm=[(-50, 20), (-80, -20)]) + yakov(250, 890, 1.75, 1, arm=[(30, 70), (60, 110)])
    b += polina(1180, 890, 1.7, -1, arm=[(-40, 60), (-70, 70)]) + g(path("M-40 0 q40 30 80 0 L60 -40 L-60 -40 Z", "#9a7a4a") + path("M-50 -40 q50 -50 100 0", "none", "#9a7a4a", 6), 1060, 700, 1.0) + cook(1330, 890, 1.65, -1) + sorin(1000, 890, 1.6, -1, coat="#4a4438")
    return b

def nina_kiss():
    b = hall_bg(40) + window(780, 150, 260, 300, ("#aebcc8", "#dce0dc"), rain=False, seed=4)
    b += trigorin(850, 890, 2.0, 1, arm=[(30, 80), (40, 120)], arm2=[(30, 70), (60, 80)]) + nina(1050, 890, 1.95, -1, tilt=-8, arm=[(-30, 70), (-30, 112)]) + glow(950, 500, 420, "#ffc873", .15)
    return b


# ---------------------------------------------------------------- Act IV: the study, two years later
def study_night():
    b = study_bg(41) + masha(780, 890, 1.95, 1, arm=[(30, 70), (50, 114)]) + medvedenko(1060, 890, 1.95, -1, arm=[(-20, 70), (-30, 116)], arm2=[(-30, 50), (-50, 80)]) + rain(41, 60, .35)
    return b

def bed_scene():
    b = study_bg(42) + g(rect(-180, -22, 360, 30, "#f0ece0", 8) + rect(-180, -40, 160, 22, "#6a8aa8", 8), 640, 520, 1.0)
    b += masha(480, 900, 1.85, 1, tilt=10, arm=[(50, 90), (100, 130)]) + polina(860, 900, 1.8, -1, arm=[(-50, 80), (-90, 120)]) + treplev(1330, 900, 1.8, -1, sit=True, seat="#4a2e1c", arm=[(-40, 70), (-70, 40)])
    b += medvedenko(1060, 900, 1.6, -1, arm=[(-20, 70), (-10, 118)])
    return b

def sorin_wheeled():
    b = study_bg(43)
    b += wheelchair(700, 900, 1.8) + sorin(700, 900, 1.65, 1, sit=True, coat="#4a4438", arm=[(20, 70), (36, 114)]) + dorn(1000, 900, 1.85, -1, arm=[(-30, 60), (-50, 90)], arm2=[(-10, 60), (4, 110)])
    b += polina(1220, 900, 1.7, -1, sit=True, seat="#4a2e1c", arm=[(-20, 70), (-30, 114)]) + masha(1400, 900, 1.7, -1, sit=True, seat="#4a2e1c", arm=[(-20, 70), (-30, 114)]) + medvedenko(400, 900, 1.8, 1, arm=[(30, 80), (60, 120)])
    return b

def footstool():
    b = study_bg(44)
    b += wheelchair(780, 900, 1.8, 1) + sorin(780, 900, 1.65, 1, sit=True, coat="#4a4438", arm=[(20, 70), (36, 114)]) + stool(520, 900, 1.5) + treplev(520, 780, 1.45, 1, sit=True, arm=[(30, 70), (60, 100)])
    b += dorn(1060, 900, 1.9, -1, arm=[(-30, 60), (-50, 90)], arm2=[(-30, 50), (-60, 70)]) + masha(1360, 900, 1.75, -1, sit=True, seat="#4a2e1c", arm=[(-20, 70), (-30, 114)])
    return b

def arrival():
    b = study_bg(45) + rain(45, 30, .3)
    b += arkadina(560, 890, 1.9, 1, arm=[(40, 60), (70, 80)]) + trigorin(780, 890, 1.9, 1, arm=[(30, 80), (50, 126)]) + shamrayev(380, 890, 1.8, 1, arm=[(30, 50), (60, 20)])
    b += masha(1020, 890, 1.8, -1, arm=[(-60, 40), (-100, 20)]) + treplev(1280, 890, 1.85, -1, arm=[(-20, 70), (-30, 116)]) + dorn(1450, 890, 1.8, -1, arm=[(-20, 70), (-30, 116)])
    return b

def lotto():
    b = study_bg(46) + card_table(800, 690, 620)
    b += arkadina(560, 870, 1.5, 1, sit=True, seat="#4a2e1c", arm=[(40, 50), (90, 20)]) + trigorin(780, 870, 1.5, 1, sit=True, seat="#4a2e1c", arm=[(30, 70), (60, 80)]) + masha(1010, 870, 1.5, -1, sit=True, seat="#4a2e1c", arm=[(-40, 60), (-70, 40)])
    b += dorn(1190, 870, 1.5, -1, sit=True, seat="#4a2e1c", arm=[(-20, 70), (-50, 80)]) + shamrayev(420, 870, 1.4, 1, sit=True, seat="#4a2e1c", arm=[(30, 70), (40, 100)])
    b += sorin(1400, 890, 1.35, -1, sit=True, seat="#5a2e34", coat="#4a4438", tilt=-10, arm=[(-10, 70), (-10, 116)]) + treplev(260, 890, 1.45, 1, arm=[(20, 70), (36, 114)]) + glow(800, 520, 520, "#ffc873", .18)
    return b

def treplev_writing():
    b = study_bg(47) + rain(47, 60, .35) + chair(1300, 890, 1.9)
    b += treplev(1290, 890, 1.9, -1, sit=True, arm=[(-40, 70), (-100, 60)], arm2=[(-10, 70), (-30, 104)]) + glow(1330, 480, 360, "#ffc873", .3)
    return b

def nina_enters():
    b = study_bg(48) + rect(540, 150, 420, 520, "#10142a") + line(750, 150, 750, 670, "#2a1a14", 10) + rect(530, 140, 440, 14, "#2a1a14") + rect(530, 660, 440, 14, "#2a1a14") + rain(48, 90, .5)
    b += nina(750, 780, 1.55, 1, dress="#3a3a48", arm=[(30, 60), (60, 90)]) + g(path("M-60 0 C-70 -160 70 -160 60 0 Z", "#2a2a3a"), 720, 790, .0001)
    b += treplev(1030, 890, 1.95, -1, arm=[(-50, 60), (-100, 40)], arm2=[(-10, 60), (4, 110)]) + glow(1000, 520, 360, "#ffc873", .22)
    return b

def nina_talk():
    b = study_bg(49) + rain(49, 30, .3) + chair(560, 900, 2.0) + chair(1040, 900, 2.0, flip=-1)
    b += nina(560, 900, 1.9, 1, sit=True, dress="#3a3a48", arm=[(40, 70), (96, 70)], arm2=[(20, 60), (60, 90)]) + treplev(1040, 900, 1.9, -1, sit=True, arm=[(-40, 70), (-96, 70)], arm2=[(-20, 60), (-50, 90)])
    b += glow(800, 560, 380, "#ffc873", .2) + armchair(1500, 880, 1.2)
    return b

def nina_faith():
    b = study_bg(50) + rain(50, 40, .3) + chair(1150, 900, 1.9, flip=-1)
    b += nina(700, 900, 2.0, 1, dress="#3a3a48", arm=[(50, 20), (96, -40)], arm2=[(10, 60), (20, 110)]) + treplev(1150, 900, 1.85, -1, sit=True, arm=[(-30, 80), (-30, 118)]) + glow(760, 460, 420, "#ffc873", .18)
    return b

def seagull_cupboard():
    b = study_bg(51) + cupboard(160, 120, 300, 520, "#4a3020") + card_table(1050, 720, 560)
    b += shamrayev(620, 890, 1.85, -1, arm=[(-60, 40), (-100, 30)], arm2=[(-30, 50), (-40, 80)]) + trigorin(840, 890, 1.85, 1, arm=[(30, 70), (40, 112)]) + seagull(330, 500, 1.4, 1, stuffed=True)
    b += arkadina(1130, 880, 1.45, -1, sit=True, seat="#4a2e1c", arm=[(-20, 70), (-30, 100)]) + polina(1300, 880, 1.45, -1, sit=True, seat="#4a2e1c", arm=[(-20, 70), (-30, 100)]) + masha(1470, 880, 1.45, -1, sit=True, seat="#4a2e1c", arm=[(-20, 70), (-30, 100)])
    return b

def last_scene():
    b = study_bg(52) + card_table(800, 700, 620)
    b += arkadina(840, 880, 1.7, -1, sit=True, seat="#4a2e1c", arm=[(-10, 50), (-30, 10)], arm2=[(-30, 40), (-40, 0)]) + trigorin(1130, 890, 1.6, -1, arm=[(-30, 60), (-60, 80)])
    b += dorn(380, 890, 1.9, 1, arm=[(30, 70), (40, 112)], arm2=[(20, 60), (30, 100)]) + masha(1360, 890, 1.6, -1, arm=[(-20, 70), (-30, 112)]) + glow(800, 520, 520, "#ffc873", .22)
    b += rect(0, 0, W, H, "#0a0a14", e=op(.18))
    return b


# ---------------------------------------------------------------- the list: (act, paragraph of the translation, picture name, function)
SCENES = [
    ("I", 1, "01_stage_dusk", stage_dusk), ("I", 21, "02_masha_medvedenko", masha_medvedenko), ("I", 32, "03_sorin_treplev", sorin_treplev), ("I", 50, "04_petals", petals_scene),
    ("I", 56, "05_nina_arrives", nina_arrives), ("I", 69, "06_by_the_elm", by_the_elm), ("I", 90, "07_polina_dorn", polina_dorn), ("I", 105, "08_audience", audience),
    ("I", 123, "09_nina_on_rock", nina_on_rock), ("I", 135, "10_curtain_falls", curtain_falls), ("I", 156, "11_evening_group", evening_group), ("I", 168, "12_nina_meets", nina_meets),
    ("I", 189, "13_nina_leaves", nina_leaves), ("I", 209, "14_dorn_treplev", dorn_treplev), ("I", 232, "15_masha_dorn", masha_dorn),
    ("II", 1, "16_croquet_lawn", croquet_lawn), ("II", 13, "17_sorin_chair", sorin_chair), ("II", 56, "18_horses_quarrel", horses_quarrel), ("II", 78, "19_polina_plea", polina_plea),
    ("II", 93, "20_seagull_feet", seagull_feet), ("II", 105, "21_trigorin_notebook", trigorin_notebook), ("II", 117, "22_trigorin_confession", trigorin_confession),
    ("II", 125, "23_far_shore", far_shore_scene), ("II", 137, "24_arkadina_window", arkadina_window),
    ("III", 1, "25_dining_masha_trigorin", dining_masha_trigorin), ("III", 20, "26_medallion", medallion), ("III", 32, "27_money", money), ("III", 62, "28_sorin_faint", sorin_faint),
    ("III", 75, "29_bandage", bandage), ("III", 85, "30_mother_son_quarrel", mother_son_quarrel), ("III", 105, "31_trigorin_arkadina", trigorin_arkadina),
    ("III", 126, "32_arkadina_kneels", arkadina_kneels), ("III", 137, "33_departure", departure), ("III", 155, "34_nina_kiss", nina_kiss),
    ("IV", 1, "35_study_night", study_night), ("IV", 22, "36_bed", bed_scene), ("IV", 46, "37_sorin_wheeled", sorin_wheeled), ("IV", 75, "38_footstool", footstool),
    ("IV", 108, "39_arrival", arrival), ("IV", 125, "40_lotto", lotto), ("IV", 175, "40_lotto", lotto), ("IV", 192, "41_treplev_writing", treplev_writing), ("IV", 195, "42_nina_enters", nina_enters),
    ("IV", 207, "43_nina_talk", nina_talk), ("IV", 228, "44_nina_faith", nina_faith), ("IV", 235, "45_seagull_cupboard", seagull_cupboard), ("IV", 241, "46_last_scene", last_scene),
]
NAMES = {}
for _p, _n, _name, _fn in SCENES:
    NAMES.setdefault(_name, _fn)


# ---------------------------------------------------------------- covers (3000x3000)
def cover(lang="en"):
    S_ = 3000
    b = f'<rect width="{S_}" height="{S_}" fill="#0a1030"/>' + vgrad(0, 0, S_, 2300, "#0a1030", "#26366a", "#7a5a78")
    r = R(501)
    b += "".join(circ(r.uniform(0, S_), r.uniform(0, 1500), r.uniform(2, 5), "#f4e8d8", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(90))
    b += glow(1500, 1500, 1000, "#f0e6c8", .22) + circ(1500, 1500, 230, "#f4ecd0")
    b += vgrad(0, 1800, S_, 1200, "#14204a", "#0a1230") + "".join(line(300 + (i * 211) % 2400, 1850 + (i * 97) % 700, 480 + (i * 211) % 2400, 1850 + (i * 97) % 700, "#f0e6c8", 8, op(.18)) for i in range(26))
    b += "".join(ell(1500, 1830 + i * 40, 420 - i * 36, 12, "#f4ecd0", op(f"{.55 - i * .06:.2f}")) for i in range(8))
    b += path("M0 1800 C400 1740 900 1790 1500 1760 C2100 1730 2600 1790 3000 1750 L3000 1860 L0 1860 Z", "#0a0f22")
    # the seagull in flight, wings spread, against the moon
    wing = lambda sgn: path(f"M0 0 C{sgn*260} -160 {sgn*620} -190 {sgn*980} -60 C{sgn*700} -50 {sgn*420} 30 {sgn*160} 90 Z", "#f6f4ee") + path(f"M{sgn*980} -60 C{sgn*880} -20 {sgn*760} 0 {sgn*640} 6", "none", "#2a2e3a", 10)
    b += g(wing(1) + wing(-1) + ell(0, 40, 150, 70, "#f6f4ee") + path("M120 10 C200 -20 260 -10 290 20 C250 40 190 56 120 52 Z", "#f6f4ee") + circ(228, 8, 7, "#14141c") + path("M276 14 L340 24 L280 32 Z", "#e8a838"), 1500, 1500, 1.3)
    b += "".join(g(wing(1) + wing(-1) + ell(0, 30, 80, 38, "#e8e6e0"), x, y, s) for x, y, s in ((520, 1300, .32), (2420, 1230, .26)))
    if lang == "ru":
        a, t, sub = "АНТОН ЧЕХОВ", [("Чайка", 400)], ["КОМЕДИЯ В ЧЕТЫРЁХ ДЕЙСТВИЯХ"]
    else:
        a, t, sub = "ANTON CHEKHOV", [("The Seagull", 380)], ["A PLAY IN FOUR ACTS · 1896"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="200" font-size="100" letter-spacing="30" fill="{GOLD}">{a}</text>'
    y = 560
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y + 150 + k * 120}" font-size="{70 if lang == "ru" else 78}" letter-spacing="14" fill="{CREAM}" opacity=".88">{w}</text>'
    return svg(b + txt + "</g>", S_, S_, False)


if __name__ == "__main__":
    import sys
    os.makedirs("art", exist_ok=True)
    json.dump([{"part": p, "paragraph": n, "art": name} for p, n, name, _ in SCENES], open("scenes_plan.json", "w"), indent=1)
    for n, fn in NAMES.items():
        if len(sys.argv) > 1 and n not in sys.argv[1:] and "covers" not in sys.argv[1:]:
            continue
        if len(sys.argv) > 1 and n not in sys.argv[1:]:
            continue
        artlib._ids[0] = 0
        _new = svg(fn())
        if not os.path.exists(f"art/{n}.svg") or open(f"art/{n}.svg").read() != _new:      # unchanged files keep their time, so render.py does not redo them
            open(f"art/{n}.svg", "w").write(_new)
    if len(sys.argv) == 1 or "covers" in sys.argv:
        for _f, _l in (("art/cover.svg", "en"), ("art/cover_ru.svg", "ru")):
            artlib._ids[0] = 0
            _new = cover(_l)
            if not os.path.exists(_f) or open(_f).read() != _new:
                open(_f, "w").write(_new)
    print(len(SCENES), "scenes,", len(NAMES), "pictures + covers")

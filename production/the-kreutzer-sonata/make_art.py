#!/usr/bin/env python3
"""The illustrations of The Kreutzer Sonata: art/*.svg (1600x900) and the two covers (3000x3000). Flat colour figures; the same people look the same everywhere:
Pozdnyshev small, grey curly hair and very bright eyes, an old good coat with a sheepskin collar; the frame narrator brown-haired in a grey-blue coat; the lawyer neat, fair, in a new coat;
the smoking lady in a half-men's coat; the old merchant bald with a big-peaked cap and an otter coat; the clerk young; Pozdnyshev's wife dark-haired in rose; Trukhachevsky slim, black hair, pomaded moustache, tail coat.
The murder is never shown: only shadows on a wall and a dropped violin. Run in this folder: it writes art/*.svg (render.py makes the PNGs)."""
import math, os, sys
import artlib
from artlib import *
from artlib import _id

# ---------------------------------------------------------------- the people
def pozd(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3a2c24")
    k.setdefault("hair", "#b9b5ae")
    return man(x, y, s, flip, style="short", wide=.95, **k)

def narr(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2e3a48")
    k.setdefault("hair", "#4a3626")
    return man(x, y, s, flip, style="short", **k)

def lawyer(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2a3550")
    return man(x, y, s, flip, hair="#a07840", moust="#a07840", style="short", **k)

def lady(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#4e463e")
    return woman(x, y, s, flip, hair="#2a2220", style="short", **k)

def merchant(x, y, s=1.0, flip=1, sit=False, **k):
    k.setdefault("coat", "#6a5030")
    hy = (-262 if sit else -302)
    cap = path("M-22 -14 C-20 -40 30 -40 32 -12 Z", "#2a2420") + path("M20 -14 L62 -8 L58 0 L18 -4 Z", "#1c1814")
    return man(x, y, s, flip, hair="#d8d0c0", style="bald", sit=sit, wide=1.1, **k) + g(cap, x + 6 * s * flip, y + (hy - 28) * s, s, flip)

def clerk(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3a3a44")
    k.setdefault("hair", "#6a4a30")
    return man(x, y, s, flip, style="short", **k)

def wife(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#8a5060")
    return woman(x, y, s, flip, hair="#2a1a14", style="bun", **k)

def truk(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#14121a")
    k.setdefault("hair", "#120c10")
    return man(x, y, s, flip, moust="#120c10", style="short", wide=.82, tall=1.04, **k)

def doctor(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#1c1c22")
    return man(x, y, s, flip, hair="#c8c4bc", style="bald", beard=("#c8c4bc", 70), **k)

def nurse(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#cfc9bc")
    return woman(x, y, s, flip, hair="#d8d0c0", style="scarf", **k)

def kid(x, y, s=1.0, flip=1, col="#a8484a", hair=FAIR, **k):
    return child(x, y, s, flip, col, hair, **k)


# ---------------------------------------------------------------- props and places
def clip(x, y, w, h, inner):
    i = _id()
    return f'<defs><clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#{i})">{inner}</g>'

SKY = {"day": ("#8fb4d4", "#e6ecdc"), "dusk": ("#3a3a70", "#e8905a", "#f6c880"), "night": ("#05071a", "#1a2048"), "dawn": ("#38426a", "#c8889a", "#f4d4a8"),
       "grey": ("#7e8892", "#c4c8c6"), "spring": ("#7fa8d0", "#dce8e0")}

def view(x, y, w, h, kind="day", seed=1, poles=True, snow=False):
    r = R(seed)
    b = vgrad(x, y, w, h, *SKY[kind])
    if kind == "night":
        b += "".join(circ(r.uniform(x, x + w), r.uniform(y, y + h * .6), r.uniform(1, 2.4), "#f4efe0", op(f"{r.uniform(.4, 1):.2f}")) for _ in range(40))
    gcol = {"day": ("#6a7a4a", "#4a5a38"), "spring": ("#7c8a50", "#5a6a3c"), "dusk": ("#2a2a3c", "#1c1c28"), "night": ("#0a0c18", "#06070e"), "dawn": ("#3a3a48", "#2a2a38"), "grey": ("#6a7068", "#4a5048")}[kind]
    b += hill(y + h * .62, gcol[0], seed + 1, 22, W, y + h) + hill(y + h * .74, gcol[1], seed + 2, 16, W, y + h)
    if poles:
        for k in range(5):
            px = x + 40 + k * w / 4.2
            b += rect(px, y + h * .38, 8, h * .5, "#1c1410") + rect(px - 22, y + h * .42, 52, 6, "#1c1410") + path(f"M{px - 22} {y + h * .44} Q{px + 110} {y + h * .53} {px + w / 4.2 - 22} {y + h * .44}", "none", "#1c1410", 2)
    if kind == "night":
        b += "".join(circ(r.uniform(x + 20, x + w - 20), y + h * r.uniform(.66, .78), 3.4, "#ffd890") for _ in range(4))
    if snow:
        b += "".join(circ(r.uniform(x, x + w), r.uniform(y, y + h), 2, "#fff", op(".7")) for _ in range(60))
    return clip(x, y, w, h, b)

def carriage(kind="night", lamp=True, wx=540, ww=520, seed=3, bench=True, coffee=False):
    """A railway compartment seen from the aisle: the window at the back, a bench on each side (seat top y=715)."""
    night = kind in ("night", "dusk")
    b = rect(0, 0, W, H, "#3a281c") + "".join(rect(x, 0, 6, 700, "#2c1c12", 0, op(".7")) for x in range(30, W, 140))
    b += rect(0, 560, W, 150, "#4a3222") + rect(0, 556, W, 8, "#6a4a32") + rect(0, 700, W, 200, "#241812")
    b += rect(wx - 18, 110, ww + 36, 420, "#2a1a10", 6) + view(wx, 128, ww, 384, kind, seed) + rect(wx + ww / 2 - 5, 128, 10, 384, "#2a1a10") + rect(wx - 30, 520, ww + 60, 22, "#4a3220")
    b += rect(20, 250, 420, 8, "#8a6a40") + rect(1160, 250, 420, 8, "#8a6a40")     # luggage racks
    b += g(rect(0, -60, 120, 60, "#5a4630", 8) + rect(10, -50, 100, 6, "#3a2a1c"), 80, 250, 1) + g(rect(0, -50, 90, 50, "#4a3a34", 8), 300, 250, 1) + g(rect(0, -64, 110, 64, "#3a4a50", 8), 1200, 250, 1) + g(rect(0, -52, 100, 52, "#6a4a30", 8), 1400, 250, 1)
    if bench:
        for x0, back in ((20, 20), (1080, 1500)):
            b += rect(x0, 705, 500, 46, "#6a3430", 12) + rect(x0 + 10, 750, 480, 60, "#2c1c14") + rect(back, 420, 64, 296, "#5a2c2a", 16)
    if lamp:
        b += glow(800, 120, 900 if night else 500, "#ffc873", .42 if night else .2) + rect(780, 70, 40, 56, "#2a1a10", 6) + rect(786, 78, 28, 40, "#ffd890") + rect(770, 62, 60, 10, "#2a1a10")
    if night:
        b += rect(0, 0, W, H, "#06040a", 0, op(".25"))
    return b

def glassh(x, y, s=1.0):
    """Tea glass in a metal holder."""
    return g(rect(-14, -48, 28, 48, "#f0d8a0", 3, op(".85")) + rect(-16, -36, 32, 34, "none", 0, 'stroke="#c8c8d0" stroke-width="3"') + path("M16 -30 q16 6 4 20", "none", "#c8c8d0", 4) + rect(-20, -4, 40, 6, "#c8c8d0", 2), x, y, s)

def sack(x, y, s=1.0, col="#6a5a44"):
    return g(path("M-50 0 C-60 -70 -30 -110 0 -110 C30 -110 60 -70 50 0 Z", col) + path("M-14 -108 C-8 -126 8 -126 14 -108", "none", "#3a2a1c", 6), x, y, s)

def violin(x, y, s=1.0, rot=0, col="#9a5a28"):
    b = ell(0, 0, 54, 34, col) + ell(54, 4, 36, 26, col) + rect(70, -2, 120, 10, "#1c1410", 3) + path("M180 -4 l26 -6 l2 12 l-26 4 Z", "#1c1410") + path("M-8 -14 q10 8 0 28 M16 -14 q10 8 0 28", "none", "#2a1408", 4) + line(-40, 8, 200, 3, "#f0e8d0", 1.5)
    b += g(line(-30, 12, 220, -18, "#8a6a40", 4), 0, 0)
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{b}</g>'

def streetlamp(x, y, s=1.0, lit=True):
    return (glow(x, y - 330 * s, 260 * s, "#ffc873", .6) if lit else "") + g(rect(-6, -300, 12, 300, "#1c1814") + rect(-22, -352, 44, 52, "#ffd890" if lit else "#4a4a50") + path("M-30 -352 L0 -388 L30 -352 Z", "#1c1814") + rect(-20, 0, 40, 14, "#1c1814"), x, y, s)

def starfield(seed, n=60, h=500, top="#06081c", bot="#242a58"):
    r = R(seed)
    return vgrad(0, 0, W, h, top, bot) + "".join(circ(r.uniform(0, W), r.uniform(0, h - 60), r.uniform(1, 2.6), "#f4efe0", op(f"{r.uniform(.4, 1):.2f}")) for _ in range(n))

def sofa(x, y, w=380, col="#5a2e34", flip=1):
    return g(rect(-w / 2, -150, w, 120, col, 22) + rect(-w / 2 - 22, -118, 52, 118, col, 18) + rect(w / 2 - 30, -118, 52, 118, col, 18) + rect(-w / 2 + 20, -60, w - 40, 56, "#6e3a40", 14), x, y, 1, flip)

def bed(x, y, s=1.0, quilt="#6a2c34", sheet="#e6dfcf", flip=1):
    return g(rect(-180, -120, 360, 34, "#4a2e1c", 6) + rect(-190, -190, 16, 190, "#4a2e1c") + rect(174, -150, 16, 150, "#4a2e1c") + rect(-170, -150, 340, 70, sheet, 14)
             + path("M-60 -140 C-20 -170 140 -170 170 -140 L170 -86 L-60 -86 Z", quilt) + ell(-120, -154, 52, 20, "#f4efe2"), x, y, s, flip)

def cradle(x, y, s=1.0):
    return g(path("M-70 -60 C-60 0 60 0 70 -60 Z", "#8a6a44") + path("M-70 -60 L-76 -150 M70 -60 L76 -150", "none", "#6a4a2c", 8) + path("M-76 -150 C-30 -120 30 -120 76 -150 Z", "#f2ece0") + ell(0, -66, 50, 14, "#f8f4ea") + circ(-14, -76, 18, "#e8c4a6")
             + path("M-80 6 C-40 36 40 36 80 6", "none", "#5a3a22", 8), x, y, s)

def room(col="#8a7a60", stripe="#7a6a50", lit=False, night=False, win=True, seed=1, rugcol="#5a2a3c", curtain="#6a3040"):
    b = wall(col, stripe, "#3a251c", 640)
    if win:
        b += window(1090, 100, 300, 360, ("#0e1230", "#2a2c58") if night else ("#aebcc8", "#dce0dc"), rain=False, seed=seed, curtain=curtain, garden=not night)
    b += frame(160, 150, 210, 160, "#5a4a60") + frame(430, 170, 150, 120, "#4a5a50") + rug(760, 830, 700, rugcol)
    if lit:
        b += glow(800, 420, 620, "#ffc873", .35)
    return b

def dusk_sky(h=560):
    return vgrad(0, 0, W, h, "#6a78b0", "#e8a870", "#f6d890")

def chair(x, y, s=1.0, col="#4a2e1c", flip=1):
    return g(rect(-40, -90, 80, 14, col, 5) + rect(-38, -76, 10, 76, col) + rect(28, -76, 10, 76, col) + rect(-42, -200, 12, 118, col, 5), x, y, s, flip)

def smoke(x, y, n=3, s=1.0):
    return "".join(path(f"M{x + i * 20 * s:.0f} {y} c-14 -30 14 -50 -4 -86 c-10 -20 10 -40 4 -60", "none", "#e8e4dc", 5 * s, op(".4")) for i in range(n))

def table_lamp(x, y, s=1.0):
    return lamp(x, y, s, "#2a6a3a")

def desk(x, y, w=560):
    return g(rect(-w / 2, 0, w, 24, "#4a2e1c", 4) + rect(-w / 2 + 20, 24, 26, 170, "#4a2e1c") + rect(w / 2 - 46, 24, 26, 170, "#4a2e1c") + rect(-w / 2 + 46, 24, w - 92, 56, "#3a2216"), x, y, 1)

def book(x, y, s=1.0, col="#6a2c2c", rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{rect(-34, -10, 68, 20, col, 2)}{rect(-30, -6, 60, 12, "#efe6d2")}{rect(-34, -10, 6, 20, "#3a1010")}</g>'

def shadow_fig(x, y, s=1.0, arm_up=False, flip=1):
    """A black silhouette cast on a wall (no detail)."""
    b = ell(0, -300, 34, 40, "#0a0608") + path("M-52 -250 C-60 -150 -50 -60 -40 0 L40 0 C50 -60 60 -150 52 -250 C20 -270 -20 -270 -52 -250 Z", "#0a0608")
    b += path("M30 -230 L" + ("110 -330 L130 -320" if arm_up else "90 -150 L100 -110"), "none", "#0a0608", 22)
    return g(b, x, y, s, flip)


# ---------------------------------------------------------------- I-II: the carriage
def carriage_spring():
    b = carriage("spring", lamp=False, seed=11)
    b += lady(170, 880, 1.35, 1, sit=True, arm=[(30, 70), (62, 40)]) + lawyer(380, 880, 1.35, 1, sit=True)
    b += narr(1170, 880, 1.35, -1, sit=True) + pozd(1370, 880, 1.35, -1, sit=True, arm=[(-20, 70), (-60, 60)]) + sack(1500, 835, .9)
    b += g(path("M0 0 L30 -16", "none", "#efe6d2", 5) + circ(32, -17, 4, "#ff7a30"), 232, 560, 1.4) + smoke(262, 540, 2, .7)
    return b

def station_tea():
    b = vgrad(0, 0, W, 560, "#3a3a70", "#e8905a", "#f6c880") + hill(520, "#2a2638", 7, 24) + rect(0, 560, W, 340, "#3a3034") + rect(0, 600, W, 8, "#d8c8a0", 0, op(".6"))
    b += rect(0, 120, 420, 440, "#6a3a2c") + path("M-20 120 L220 40 L440 120 Z", "#3a2018") + rect(60, 220, 120, 160, "#ffd890") + glow(120, 300, 300, "#ffc873", .4) + rect(240, 220, 120, 160, "#ffd890")
    b += rect(900, 150, 700, 410, "#2a2a34") + "".join(rect(930 + k * 160, 200, 120, 130, "#ffd890") + glow(990 + k * 160, 265, 160, "#ffc873", .3) for k in range(4))
    b += "".join(ell(1000 + k * 120, 120 - k * 14, 90 + k * 14, 44, "#e8e4e0", op(".7")) for k in range(5))
    b += rect(1000, 560, 600, 20, "#17121a")
    b += lawyer(520, 860, 1.65, 1, arm=[(40, 70), (80, 50)]) + glassh(612, 770, 1.1) + lady(720, 860, 1.6, -1, arm=[(-30, 70), (-50, 50)]) + glassh(662, 765, 1.1)
    b += g(pozd(0, 0, 1, 1, arm=[(30, 80), (60, 100)]) + path("M30 -50 C60 -90 120 -90 150 -50 L146 -20 L34 -20 Z", "#8a8a92") + path("M150 -60 l30 -30", "none", "#8a8a92", 8), 1180, 880, 1.5)
    b += streetlamp(140, 600, 1.2, True)
    return b

def merchant_debate():
    b = carriage("dusk", seed=13)
    b += merchant(190, 880, 1.4, 1, sit=True, arm=[(30, 60), (70, 40)]) + clerk(370, 880, 1.35, 1, sit=True)
    b += lady(1190, 880, 1.4, -1, sit=True, arm=[(-30, 70), (-70, 50)]) + lawyer(1390, 880, 1.35, -1, sit=True)
    return b

def merchant_lecture():
    b = carriage("night", seed=15)
    b += merchant(300, 890, 1.75, 1, sit=True, arm=[(70, 20), (120, -60)]) + lady(1260, 890, 1.6, -1, sit=True, arm=[(-30, 70), (-60, 50)], tilt=-4) + lawyer(1440, 890, 1.3, -1, sit=True)
    b += smoke(1130, 640, 2, .8)
    return b

def merchant_leaves():
    b = vgrad(0, 0, W, 520, "#2a2c52", "#c0805a", "#f0c080") + hill(500, "#26222e", 17, 24) + rect(0, 560, W, 340, "#3a3034") + rect(0, 590, W, 10, "#d8c8a0", 0, op(".5"))
    b += rect(980, 130, 620, 440, "#4a2e22") + rect(1020, 200, 160, 260, "#ffd890") + glow(1100, 330, 320, "#ffc873", .4) + rect(1260, 200, 160, 260, "#2a1a14") + rect(1040, 570, 500, 16, "#17121a")
    b += merchant(700, 880, 1.7, -1, arm=[(-30, 60), (-60, 40)]) + sack(560, 860, 1.1) + streetlamp(300, 600, 1.3, True)
    b += g(pozd(0, 0, 1, 1, sit=True, arm=[(30, 70), (60, 50)]), 1170, 700, 1.35)
    return b

def debate_love():
    b = carriage("night", seed=19)
    b += lady(150, 880, 1.4, 1, sit=True, arm=[(30, 70), (60, 20)]) + lawyer(360, 880, 1.4, 1, sit=True, arm=[(30, 70), (70, 30)]) + clerk(1500, 880, 1.2, -1, sit=True)
    b += pozd(1290, 880, 1.45, -1, sit=True, arm=[(-30, 70), (-70, 60)], tilt=6) + clerk(1480, 880, 1.2, -1, sit=True)
    return b

def grey_man_laughs():
    b = carriage("night", seed=21)
    b += pozd(800, 1010, 2.6, 1, arm=[(40, 90), (80, 40)], coat="#3a2c24") + glow(800, 160, 400, "#fff2c8", .15)
    return b

def pozdnyshev_tea():
    b = carriage("night", seed=23)
    b += pozd(280, 880, 1.7, 1, sit=True, arm=[(40, 70), (100, 40)]) + narr(1300, 880, 1.6, -1, sit=True, arm=[(-30, 70), (-70, 60)])
    b += glassh(780, 700, 1.9) + glassh(880, 700, 1.9) + rect(740, 702, 200, 12, "#4a3220") + smoke(780, 640, 1, .6) + smoke(880, 640, 1, .6)
    return b


def paper(x, y, w, h, rot=0, text=True, col="#f1ead6"):
    b = rect(0, 0, w, h, col, 3, 'stroke="#c8bc9c" stroke-width="2"')
    if text:
        b += "".join(line(12, 16 + i * 12, w - 12 - (i % 3) * 14, 16 + i * 12, "#5a4a3a", 2, op(.6)) for i in range(int((h - 20) / 12)))
    return f'<g transform="translate({x} {y}) rotate({rot})">{b}</g>'


def rr(x, y, w, h, f, o): return rect(x, y, w, h, f, 0, op(o))

def young(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3a4a3a")
    k.setdefault("hair", "#4a3020")
    return man(x, y, s, flip, moust="#4a3020", style="short", **k)

def girl(x, y, s=1.0, flip=1, dress="#e8e0d0", **k):
    return woman(x, y, s, flip, dress=dress, hair="#3a2418", style="long", **k)


# ---------------------------------------------------------------- III-XI: his youth, the wooing
def young_landowner():
    b = room("#6a7a6a", "#5c6c5c", lit=True, win=False, rugcol="#4a3a4a") + frame(1060, 150, 200, 260, "#d8c8a0") + rect(1090, 190, 140, 180, "#efe6d2") + rect(1100, 210, 120, 8, "#6a5a40") + rect(1100, 240, 120, 8, "#6a5a40")
    b += desk(700, 640, 600) + table_lamp(560, 640, 1.1) + book(800, 630, 1.2, "#2a4a6a") + book(840, 618, 1.2, "#6a2c2c", -4) + paper(680, 626, 120, 80, -3, True)
    b += young(900, 880, 1.7, -1, arm=[(-30, 70), (-70, 40)])
    b += rect(140, 120, 240, 12, "#3a2216") + "".join(rect(150 + k * 55, 52 + (k % 2) * 8, 46, 68 - (k % 2) * 8, c) for k, c in enumerate(("#6a2c2c", "#2a4a6a", "#4a5a30", "#6a5a2c")))
    return b

def schoolboy_night():
    b = rect(0, 0, W, H, "#14121e") + rect(980, 110, 380, 480, "#2a1c14") + view(1000, 130, 340, 440, "night", 31, False)
    b += streetlamp(1170, 560, 1.0, True) + glow(1270, 480, 150, "#e8402c", .5) + circ(1270, 480, 14, "#e8402c")
    b += rect(0, 640, W, 260, "#241a14") + bed(360, 780, 1.4, "#3a4a6a") + rect(180, 120, 260, 12, "#2a2018")
    b += kid(1110, 860, 2.6, -1, col="#d8d0c0", hair="#4a3020", arm=[(-20, 60), (-40, 40)])
    b += glow(1150, 400, 500, "#ffc873", .12)
    return b

def street_lamps():
    b = starfield(33, 70, 520, "#05061a", "#1c2048") + rect(0, 500, W, 400, "#1a1620")
    b += "".join(rect(x, 200 + (x % 3) * 20, 220, 330, c) + "".join(rect(x + 30 + j * 60, 250 + (x % 3) * 20 + i * 90, 36, 50, "#ffd890" if (i + j + x // 100) % 3 else "#2a2024") for j in range(3) for i in range(3)) for x, c in ((0, "#3a2a30"), (240, "#2e2a3a"), (1160, "#3a2a30"), (1380, "#2e2a3a")))
    b += rect(560, 380, 480, 140, "#2a1c20") + rect(740, 420, 120, 100, "#e8402c", 0, op(".9")) + glow(800, 470, 400, "#e8402c", .35)
    b += "".join(streetlamp(x, y, s) for x, y, s in ((360, 640, 1.0), (1240, 640, 1.0), (560, 560, .7), (1040, 560, .7)))
    b += path("M0 900 L560 520 L1040 520 L1600 900 Z", "#241c26") + "".join(line(800, 520, x, 900, "#3a2e3a", 3) for x in range(-200, 1800, 220))
    b += kid(700, 860, 2.4, 1, col="#2e3a48", hair="#4a3020") + g(path("M0 0 L8 -46 L26 -46 L34 0", "none", "#d8d0c0", 5), 700, 600, 0)
    return b

def bachelor_rooms():
    b = room("#5a4a50", "#4c3c42", lit=True, night=True, rugcol="#3a2a3a") + sofa(560, 790, 480, "#3a4a5a")
    b += young(560, 800, 1.6, 1, sit=True, tilt=14, arm=[(40, 60), (70, 90)], coat="#2a2a34")
    b += table(1150, 640, 280, 190, "#6a4a32") + g(ell(0, 0, 14, 40, "#3a5a3a") + rect(-5, -70, 10, 40, "#3a5a3a"), 1100, 630, 1) + cup(1190, 640, 1.3) + cup(1250, 640, 1.3)
    b += rr(1100, 560, 60, 30, "#f4efe2", ".9") + "".join(rect(1080 + k * 30, 612, 24, 34, "#efe6d2", 0, f'transform="rotate({k * 14 - 18} {1092 + k * 30} 630)"') for k in range(4))
    b += smoke(620, 620, 2, .8) + lamp(300, 640, 1.1, "#a0503c")
    return b

def mothers_matchmaking():
    b = room("#7a5a58", "#6c4c4a", lit=True, rugcol="#4a2a3a", seed=9) + table(1250, 650, 260, 180) + samovar(1250, 560, .8)
    b += young(1050, 880, 1.6, 1, arm=[(30, 70), (60, 50)], coat="#26262e")
    for x, dr in ((200, "#6a3a5a"), (420, "#3a5a6a"), (640, "#5a6a3a")):
        b += woman(x, 880, 1.5, 1, dress=dr, hair="#8a7a70", style="bun", wide=1.25, arm=[(30, 70), (80, 40)]) + girl(x + 130, 880, 1.45, 1, dress=("#f0e8e0", "#e8d8e8", "#e0e8f0")[(x // 220) % 3], arm=[(20, 80), (30, 100)])
    return b

def ball_dresses():
    b = rect(0, 0, W, H, "#2a1c2c") + "".join(rect(x, 0, 60, 640, "#3a2a40") for x in (140, 600, 1000, 1400)) + rect(0, 620, W, 280, "#6a4a3a") + "".join(line(800, 620, x, 900, "#8a6a4a", 2, op(".5")) for x in range(-400, 2000, 160))
    b += "".join(glow(x, 130, 360, "#ffd890", .5) + path(f"M{x - 80} 90 L{x + 80} 90 M{x} 0 L{x} 90", "none", "#c8a050", 5) + "".join(circ(x - 70 + k * 35, 118, 8, "#ffe8b0") for k in range(5)) for x in (300, 800, 1300))
    cols = ("#b24c5c", "#4f6f9c", "#6a3a7a", "#3a7a5a", "#c88a3a", "#a03c5c", "#3a5a8a")
    for k, (x, c) in enumerate(zip((220, 520, 780, 1060, 1340), cols)):
        b += woman(x, 800 + (k % 2) * 40, 1.45, 1 if k % 2 else -1, dress=c, hair="#3a2a20" if k % 2 else "#e2b45c", style="bun", wide=1.3, arm=[(30, 70), (70, 60)]) + man(x + 80 if k % 2 else x - 80, 800 + (k % 2) * 40, 1.45, -1 if k % 2 else 1, coat="#14121a", hair=DARK, arm=[(-30, 70), (-60, 50)])
    return b

def embankment():
    b = vgrad(0, 0, W, 520, "#8fb4d4", "#e6ecdc") + hill(470, "#7c8a50", 41, 30) + path("M0 900 L0 640 L500 560 L1100 560 L1600 640 L1600 900 Z", "#6a5a42") + rect(0, 570, W, 14, "#2a2018") + rect(0, 590, W, 8, "#8a8a92") + "".join(rect(x, 560, 14, 26, "#2a2018") for x in range(0, W, 60))
    b += "".join(g(path("M0 0 L0 -130 L24 -150 L24 -20 Z", "#1c1814") + rect(0, -132, 330, 120, "#2a2a34") + "".join(rect(14 + k * 100, -110, 70, 50, "#ffd890") for k in range(3)), 1000 + k * 0, 560, 1) for k in range(1))
    b += "".join(ell(960 - k * 120, 360 - k * 12, 80 + k * 14, 40, "#f0eeea", op(".75")) for k in range(5))
    for x, y, f in ((300, 800, 1), (480, 840, -1), (700, 790, 1), (880, 860, -1), (1120, 810, 1), (1300, 850, -1)):
        b += man(x, y, 1.1, f, coat="#e8e0d0", trousers="#4a4a54", hair="#5a4030", arm=[(30, 60), (60, 90)]) + line(x + (30 if f == 1 else -30), y - 120, x + (60 if f == 1 else -60), y - 10, "#6a5a42", 6)
    b += tufts(5, 700, 880, 60, "#4a5a30")
    return b

def courtship_visit():
    b = room("#8a7a60", "#7a6a50", lit=True, seed=12, rugcol="#5a2a3c") + table(560, 650, 520, 190, "#efe8d8") + samovar(470, 560, .9) + cup(640, 650, 1.3) + cup(720, 656, 1.3) + plate(600, 640, "#c89048", .8)
    b += young(1060, 880, 1.65, -1, arm=[(-30, 70), (-60, 50)], coat="#1c1a24") + girl(300, 880, 1.55, 1, dress="#f0e4e8", arm=[(30, 70), (70, 60)])
    b += woman(1350, 880, 1.5, -1, dress="#4a3a4a", hair="#8a7a70", style="bun", wide=1.2, sit=True, seat="#5a3a2c")
    return b

def tea_in_bag():
    b = carriage("night", seed=37)
    b += pozd(380, 880, 1.8, 1, sit=True, arm=[(50, 70), (120, 40)], tilt=4) + narr(1240, 880, 1.55, -1, sit=True)
    b += rect(520, 690, 150, 36, "#d8a838", 3) + rect(520, 690, 150, 8, "#a87818") + "".join(rect(700 + k * 30, 700 - (k % 2) * 12, 24, 24, "#f4f0e8", 2) for k in range(4)) + sack(860, 730, .9, "#4a3a2c")
    b += glassh(520, 690, 1.6) + smoke(520, 600, 1, .6)
    return b

def shop_windows():
    b = vgrad(0, 0, W, 540, "#3a3a70", "#c07058", "#f0b878") + rect(0, 560, W, 340, "#2a2430")
    for k, x in enumerate((60, 620, 1180)):
        b += rect(x, 160, 360, 420, "#3a2a2c") + rect(x + 20, 190, 320, 340, "#ffd890") + glow(x + 180, 360, 300, "#ffc873", .4)
        for j in range(3):
            c = ("#b24c5c", "#4f6f9c", "#6a3a7a", "#3a7a5a", "#c88a3a")[(j + k) % 5]
            b += rect(x + 60 + j * 90, 330, 6, 160, "#4a3a2c") + path(f"M{x + 40 + j * 90} 340 C{x + 40 + j * 90} 300 {x + 100 + j * 90} 300 {x + 100 + j * 90} 340 L{x + 120 + j * 90} 470 L{x + 20 + j * 90} 470 Z", c) + ell(x + 70 + j * 90, 306, 18, 22, "#e8d8c0")
        b += ell(x + 180, 240, 70, 20, "#c8a050") + circ(x + 150, 232, 22, "#e8d8d0") + circ(x + 210, 228, 18, "#b24c5c")
    b += woman(1000, 890, 1.7, -1, dress="#4a3a58", hair="#2a1a14", arm=[(-30, 70), (-70, 60)]) + woman(300, 890, 1.7, 1, dress="#6a4a3a", hair="#8a7a70", arm=[(30, 70), (70, 60)], wide=1.2)
    b += streetlamp(1500, 640, 1.2, True)
    return b

def boat_moon():
    b = starfield(41, 90, 540, "#05071c", "#202850") + circ(1200, 200, 90, "#f4ecd0") + glow(1200, 200, 520, "#f4ecd0", .3) + vgrad(0, 520, W, 380, "#14224a", "#06081c")
    r = R(44)
    b += "".join(path(f"M{x} {y} q30 -8 60 0", "none", "#f4ecd0", 3, op(".5")) for x, y in ((1100 + r.uniform(-150, 150), 560 + i * 26) for i in range(12)))
    b += path("M0 560 C300 520 500 560 800 540 L800 620 L0 620 Z", "#0a0c1c") + "".join(path(f"M{x} 560 l-6 -90 M{x + 10} 560 l8 -70", "none", "#0a0c1c", 4) for x in range(40, 700, 60))
    b += g(path("M-180 0 L180 0 L140 50 L-140 50 Z", "#4a2e1c") + rect(-180, -6, 360, 8, "#6a4a2c") + man(-60, 0, 1, 1, sit=True, coat="#1c1a24", hair="#4a3020", arm=[(40, 60), (100, 20)]) + woman(80, 0, 1, -1, sit=True, dress="#e8e0e8", hair="#3a2418"), 700, 720, 1.5)
    b += "".join(path(f"M{x} 800 q40 10 80 0", "none", "#f4ecd0", 3, op(".25")) for x in (420, 900, 1100))
    return b

def honeymoon_room():
    b = room("#5a4a48", "#4c3c3a", lit=False, night=True, win=False, rugcol="#3a2430") + rect(1090, 100, 300, 360, "#2a1a14") + rect(1100, 110, 135, 340, "#3a2a22") + rect(1245, 110, 135, 340, "#3a2a22") + "".join(line(1100, 130 + k * 50, 1235, 130 + k * 50, "#14100e", 6) for k in range(7))
    b += bed(430, 800, 1.5, "#4a2a38") + candle(900, 640, 1.6) + table(900, 650, 160, 150, "#5a3a2c") + glow(900, 520, 600, "#ffc873", .3)
    b += wife(1230, 890, 1.6, 1, dress="#d8d0d8", tilt=-6, arm=[(-30, 70), (-30, 110)]) + young(700, 880, 1.6, -1, sit=True, seat="#4a2e1c", tilt=12, arm=[(-30, 80), (-50, 40)], coat="#1c1a24")
    return b

def night_carriage_talk():
    b = carriage("night", seed=43)
    b += pozd(330, 880, 1.75, 1, sit=True, arm=[(50, 70), (140, -10)], tilt=8) + narr(1260, 880, 1.55, -1, sit=True, arm=[(-30, 70), (-60, 60)])
    b += glassh(800, 700, 1.7)
    return b

def carriage_outside_night():
    b = starfield(47, 110, 560, "#04051a", "#1a2048") + circ(300, 150, 50, "#f4ecd0") + glow(300, 150, 300, "#f4ecd0", .3) + hill(600, "#0c0e1a", 51, 24) + rect(0, 640, W, 260, "#08090f") + rect(0, 650, W, 8, "#5a5a64")
    b += g(rect(0, -150, 140, 150, "#14121c", 8) + rect(10, -190, 60, 40, "#14121c") + rect(40, -230, 30, 44, "#14121c") + circ(-20, -150, 26, "#ffd890") + glow(-20, -150, 200, "#ffc873", .4) + "".join(circ(20 + k * 44, 0, 26, "#0a0a10") for k in range(3)), 1480, 650, 1.1)
    for k in range(5):
        x = 1120 - k * 270
        b += rect(x, 470, 250, 160, "#2a1c28", 6) + "".join(rect(x + 20 + j * 76, 500, 52, 70, "#ffd890") + glow(x + 46 + j * 76, 535, 120, "#ffc873", .3) for j in range(3)) + circ(x + 50, 650, 20, "#0a0a10") + circ(x + 200, 650, 20, "#0a0a10")
    b += "".join(ell(1560 + k * 90, 300 - k * 24, 110 + k * 20, 50, "#d8d4d8", op(".35")) for k in range(-2, 3)) + "".join(streetlamp(0, 0, 0) for _ in range(0))
    return b

def dinner_two():
    b = room("#7a5a48", "#6a4a3a", lit=True, night=True, seed=15, rugcol="#4a2230") + glow(800, 420, 900, "#ffc873", .3)
    b += table(800, 650, 1000, 200, "#f0ece0") + "".join(plate(x, 660, c, .85) for x, c in ((420, "#b8602c"), (1180, "#c89048"))) + candle(800, 640, 1.2)
    b += young(180, 880, 1.45, 1, sit=True, seat="#4a2e1c", tilt=6, coat="#2a2a34") + wife(1400, 880, 1.45, -1, sit=True, seat="#4a2e1c", tilt=-6)
    return b

def two_lamps():
    b = rect(0, 0, 800, H, "#4a3a3a") + rect(800, 0, 800, H, "#2e3a3a") + rect(780, 0, 40, H, "#14100e") + rect(0, 660, W, 240, "#2a1c14")
    b += glow(300, 460, 500, "#ffc873", .4) + glow(1250, 460, 500, "#ffc873", .3) + lamp(300, 700, 1.2, "#c8603c") + lamp(1250, 700, 1.2, "#2a6a3a")
    b += wife(520, 880, 1.6, -1, sit=True, seat="#5a3a2c", arm=[(-30, 70), (-70, 80)], tilt=8) + young(1050, 880, 1.6, 1, sit=True, seat="#4a2e1c", arm=[(60, 60), (110, 30)], coat="#2a2a34") + paper(1180, 560, 150, 100, -6, True)
    b += rect(60, 200, 160, 220, "#2a1c14") + rect(1380, 200, 160, 220, "#14180c") + g(rect(-60, 0, 120, 40, "#e8e0d0", 6) + ell(0, -18, 40, 18, "#e8e0d0"), 560, 700, 1.0)
    return b


# ---------------------------------------------------------------- XIII-XXII: the marriage
def passengers_settle():
    b = carriage("night", seed=53)
    b += clerk(1230, 880, 1.4, -1, sit=True, coat="#4a3a2c") + clerk(1440, 880, 1.35, -1, sit=True, coat="#2e3a48")
    b += pozd(330, 880, 1.7, 1, sit=True, arm=[(40, 70), (100, 50)], tilt=4) + narr(520, 890, 1.35, 1, sit=True)
    b += g(rect(-60, -40, 120, 40, "#6a3a30", 6) + rect(-60, -40, 120, 8, "#8a5a40"), 1100, 640, 1.2)
    return b

def dressing_mirror():
    b = room("#6a5a58", "#5c4c4a", lit=True, night=True, win=False, rugcol="#4a2a3c") + rect(1060, 190, 12, 460, "#3a2a1c")
    b += ell(1000, 330, 150, 200, "#cfd6e4") + ell(1000, 330, 150, 200, "none", 'stroke="#c8a050" stroke-width="16"') + glow(1000, 330, 260, "#ffe8c0", .3) + circ(1010, 300, 50, "#e4b89a") + path("M960 330 C950 250 1060 230 1070 330 L1040 440 L980 440 Z", "#8a5060", e=op(".6"))
    b += table(1000, 700, 360, 190, "#5a3a2c") + g(rect(-50, -30, 100, 40, "#c8a050", 5) + circ(-20, -40, 8, "#d8384c") + circ(10, -42, 8, "#e8d8e0"), 1060, 692, 1)
    b += wife(520, 890, 1.8, -1, sit=True, seat="#5a3a2c", dress="#7a3a58", arm=[(-30, 70), (-90, 20)]) + lamp(1220, 700, 1.0, "#c8603c")
    return b

def priests_of_science():
    b = wall("#4a4a46", "#3c3c38", "#2a2018", 660) + glow(800, 420, 800, "#ffc873", .25)
    b += rect(80, 120, 520, 520, "#2a1c14") + "".join(rect(100, 160 + k * 120, 480, 8, "#5a4a3a") + "".join(rect(120 + j * 80, 90 + k * 120, 36, 70, c, 6) for j, c in enumerate(("#8a9a6a", "#a07a4a", "#7a8aa0", "#9a6a6a", "#a8a070", "#6a8a7a"))) for k in range(4))
    b += g(circ(0, 0, 40, "#e8e0d0") + rect(-24, 30, 48, 30, "#e8e0d0") + circ(-14, -4, 9, "#2a2018") + circ(14, -4, 9, "#2a2018"), 1330, 300, 1.3)
    b += desk(980, 650, 520) + table_lamp(820, 650, 1.0) + book(1100, 640, 1.2, "#2a4a6a") + doctor(1290, 890, 1.65, -1, arm=[(-30, 70), (-60, 50)], coat="#1c1c22") + wife(560, 890, 1.55, 1, dress="#7a4a5a", arm=[(30, 70), (60, 60)])
    return b

def girls_schooled():
    b = room("#8a8a70", "#7a7a60", lit=True, win=True, seed=21, rugcol="#4a3a4a") + piano(560, 700, 1.3)
    b += woman(400, 890, 1.5, 1, dress="#3a3a4a", hair="#5a4a3a", style="bun", sit=True, seat="#3a2216", arm=[(40, 60), (100, 20)]) + woman(960, 890, 1.6, -1, dress="#4a3a4a", hair="#8a7a70", style="bun", wide=1.1)
    for x, c in ((1200, "#e8e0d0"), (1330, "#e8d8e8"), (1450, "#e0e8f0")):
        b += girl(x, 890, 1.35, -1, dress=c, arm=[(-30, 70), (-50, 80)])
    b += g(rect(-34, -30, 68, 50, "#efe6d2") + "".join(line(-28, -22 + i * 10, 28, -22 + i * 10, "#5a4a3a", 2) for i in range(4)), 700, 480, 1.2)
    return b

def cradle_nurse():
    b = room("#8a7a6a", "#7a6a5a", lit=True, night=True, win=False, rugcol="#5a4a3a") + glow(780, 500, 700, "#ffc873", .3)
    b += cradle(760, 800, 1.7) + wife(420, 890, 1.65, 1, dress="#d0c0c8", arm=[(40, 60), (100, 80)], tilt=6) + doctor(1150, 890, 1.65, -1, arm=[(-30, 70), (-60, 50)]) + nurse(1380, 890, 1.55, -1, arm=[(-20, 70), (-40, 70)])
    b += g(rect(-34, -50, 68, 50, "#3a2a1c", 6) + rect(-34, -50, 68, 8, "#5a4a3a"), 1000, 880, 1)
    return b

def jealous_window():
    b = rect(0, 0, W, H, "#10121e") + rect(380, 80, 840, 640, "#2a1c14") + view(410, 110, 780, 580, "night", 61, False) + streetlamp(600, 640, 1.1, True) + glow(1000, 520, 240, "#ffc873", .3)
    b += rect(1050, 560, 220, 120, "#1c1822", 6) + circ(1090, 690, 26, "#0a0a10") + circ(1230, 690, 26, "#0a0a10") + rect(1070, 580, 60, 60, "#ffd890") + g(woman(0, 0, 1, 1, dress="#8a5060"), 1160, 664, .4)
    b += path("M0 0 L380 0 L380 900 L0 900 Z", "#5a2e3a") + path("M1220 0 L1600 0 L1600 900 L1220 900 Z", "#5a2e3a") + rect(0, 0, W, 50, "#c8a050")
    b += g(young(0, 0, 1, 1, coat="#0a0a12", hair="#1a1210", arm=[(40, 80), (90, 70)]), 640, 940, 2.4) + rr(0, 0, W, H, "#06040a", ".25")
    return b

def empty_nursery():
    b = room("#9a9a80", "#8a8a70", lit=False, night=False, seed=23, rugcol="#8a6a4a") + rect(0, 0, W, H, "#fff3d0", 0, op(".08"))
    b += bed(300, 800, 1.1, "#8a9ab0") + bed(1320, 800, 1.1, "#b09090", flip=-1)
    b += g(rect(-30, -60, 60, 60, "#c84a3a", 4) + rect(-30, -60, 60, 8, "#e8c84a") + circ(0, -30, 10, "#efe6d2"), 700, 840, 1.2) + g(rect(-30, -60, 60, 60, "#3a6aa8", 4), 780, 860, 1.0) + g(rect(-24, -48, 48, 48, "#e8c84a", 4), 740, 800, .9)
    b += g(ell(0, -20, 30, 30, "#e4b89a") + rect(-24, 6, 48, 60, "#c07088", 6) + rect(-30, 60, 24, 22, "#e4b89a") + rect(6, 60, 24, 22, "#e4b89a"), 960, 860, 1.1)
    b += glow(1250, 280, 500, "#fff0c0", .28)
    return b

def children_play():
    b = room("#9a9a80", "#8a8a70", lit=True, seed=27, rugcol="#8a6a4a") + rect(0, 0, W, H, "#fff3d0", 0, op(".07"))
    b += wife(480, 890, 1.65, 1, dress="#9a6070", sit=True, seat="#5a3a2c", arm=[(40, 70), (100, 90)]) + kid(780, 890, 1.6, -1, col="#4a6a9a", hair=FAIR) + kid(900, 890, 1.35, -1, col="#a8484a", hair="#6a4a30") + kid(1080, 890, 1.2, 1, col="#e8e0d0", hair=FAIR)
    b += g(ell(0, -60, 90, 50, "#8a5a3a") + circ(60, -100, 28, "#8a5a3a") + path("M-70 -30 L-80 40 M60 -30 L70 40", "none", "#5a3a22", 10) + path("M-110 70 C-40 110 40 110 110 70", "none", "#5a3a22", 9), 1330, 800, 1.5)
    b += kid(1330, 700, 1.1, -1, col="#3a7a5a", hair="#2a1a14")
    return b

def sickbed():
    b = room("#5a5460", "#4c4650", lit=True, night=True, win=False, rugcol="#3a3040") + glow(800, 520, 800, "#ffc873", .25)
    b += bed(620, 800, 1.6, "#4a5a7a") + g(circ(0, 0, 40, "#f0cdb4") + path("M-34 -10 C-30 -44 30 -44 34 -10 C14 -22 -14 -20 -34 0 Z", "#c8a060") + circ(-12, 4, 3, INK) + circ(12, 4, 3, INK), 520, 650, 1.1)
    b += wife(1000, 890, 1.65, -1, sit=True, seat="#5a3a2c", dress="#7a5a68", tilt=-8, arm=[(-30, 70), (-90, 40)]) + doctor(1300, 890, 1.6, -1, arm=[(-30, 70), (-60, 50)])
    b += table(1450, 700, 160, 150, "#5a3a2c") + g(rect(-8, -50, 16, 50, "#3a7a5a", 3) + rect(-6, -60, 12, 12, "#c8c8d0"), 1430, 690, 1.2) + candle(1500, 690, 1.3) + glassh(1380, 700, 1.1)
    return b

def nursery_quarrel():
    b = room("#9a9a80", "#8a8a70", lit=True, night=True, seed=29, rugcol="#8a6a4a") + glow(800, 420, 800, "#ffc873", .2)
    b += cradle(820, 800, 1.5) + young(240, 890, 1.75, 1, coat="#2a2a34", arm=[(60, 40), (130, -20)], tilt=-6)
    b += wife(1100, 890, 1.65, -1, dress="#9a6070", arm=[(-30, 80), (-60, 100)], tilt=6) + kid(1260, 890, 1.35, -1, col="#4a6a9a", hair=FAIR) + kid(1380, 890, 1.2, -1, col="#a8484a", hair="#6a4a30") + kid(1480, 890, 1.0, -1, col="#3a7a5a", hair="#2a1a14")
    return b

def two_rooms():
    b = starfield(67, 60, 900, "#05061a", "#15183a") + rect(200, 120, 1200, 700, "#4a3a36") + rect(180, 100, 1240, 40, "#2a1c1c") + path("M160 120 L800 20 L1440 120 Z", "#2a1c1c")
    for x0, who in ((260, 0), (860, 1)):
        b += rect(x0, 190, 480, 400, "#2a1c14") + rect(x0 + 14, 204, 452, 372, "#ffd890") + glow(x0 + 240, 400, 420, "#ffc873", .35) + rect(x0 + 14, 204, 452, 372, "#f0b860", 0, op(".3"))
    b += g(young(0, 0, 1, 1, sit=True, coat="#2a2a34", tilt=12, arm=[(40, 70), (60, 50)]), 480, 580, 1.2) + g(wife(0, 0, 1, -1, sit=True, dress="#9a6070", arm=[(-30, 70), (-60, 80)]) + kid(-90, 0, 1, 1, col="#4a6a9a"), 1180, 580, 1.2)
    b += rect(150, 820, 1300, 80, "#1c1618") + streetlamp(120, 880, 1.2, True) + streetlamp(1480, 880, 1.2, True) + rect(760, 620, 80, 200, "#2a1c14")
    return b

def district_session():
    b = room("#7a7a68", "#6a6a58", lit=True, rugcol="#3a4a3a", seed=31) + table(800, 600, 1200, 190, "#2a5a3a")
    for x, y in ((300, 880), (520, 890), (1080, 880), (1300, 890)):
        b += man(x, y, 1.25, 1 if x < 800 else -1, sit=True, coat="#1c2a3a", hair="#8a7a6a", moust="#8a7a6a", seat="#3a2216")
    b += young(800, 885, 1.5, 1, sit=True, coat="#1c2a3a", seat="#3a2216")
    b += g(circ(0, 0, 24, "#c8a050") + rect(-6, -30, 12, 30, "#8a6a30"), 900, 590, 1) + paper(500, 570, 120, 70, -4, True) + paper(1000, 575, 120, 70, 6, True) + g(rect(-4, -60, 8, 60, "#3a2216") + path("M-30 -60 L0 -100 L30 -60 Z", "#c8a050"), 800, 590, 1)
    return b

def moving_cart():
    b = vgrad(0, 0, W, 520, "#8a929c", "#c4c8c6") + hill(500, "#5a6048", 71, 20) + rect(0, 560, W, 340, "#6a5a44") + "".join(path(f"M{x} 780 q60 -10 120 0 t120 0", "none", "#3a2e22", 7, op(".6")) for x in range(-60, 1700, 280))
    b += horse(560, 800, 1.2, 1, "#4a3022") + g(rect(0, 0, 380, 30, "#6a4a2c") + circ(60, 40, 44, "#3a2a1c") + circ(320, 40, 44, "#3a2a1c") + rect(20, -150, 100, 150, "#7a5a3a") + g(samovar(0, 0, .7), 230, -10, 1) + rect(130, -120, 200, 120, "#8a6a4a") + rect(150, -170, 160, 50, "#6a4a30") + path("M20 -150 C60 -200 160 -200 340 -150", "none", "#2a1c14", 6), 780, 720, 1.2)
    b += wife(1380, 880, 1.6, -1, dress="#4a3a4a", arm=[(-30, 70), (-40, 100)]) + kid(1240, 880, 1.3, -1, col="#4a6a9a") + young(1480, 880, 1.6, -1, coat="#2a2a34")
    return b

def peasant_family():
    b = vgrad(0, 0, W, 500, "#8fb4d4", "#f0e8c8") + circ(1300, 140, 70, "#fff0b0") + glow(1300, 140, 400, "#fff0b0", .4) + hill(460, "#b8a860", 73, 20) + rect(0, 520, W, 380, "#c8b45a") + "".join(rect(x, 600 + (x % 4) * 30, 6, 60, "#a8903a") for x in range(0, W, 30))
    b += "".join(g(path("M-50 0 C-40 -70 40 -70 50 0 Z", "#d8b858") + path("M0 -66 L0 -90", "none", "#a8903a", 6), x, y, 1.2) for x, y in ((200, 640), (1000, 620), (1450, 650)))
    b += woman(560, 880, 1.65, 1, dress="#9a4a3a", hair="#e8e0d0", style="scarf", arm=[(30, 80), (60, 110)], tilt=14) + g(ell(0, 0, 18, 22, "#e8c4a6") + rect(-20, 18, 40, 40, "#e8e0d0", 8), 540, 580, 1.2) + man(900, 880, 1.65, -1, coat="#d8d0c0", trousers="#5a4a44", hair="#5a4030", beard=("#5a4030", 40), arm=[(-40, 60), (-90, 20)]) + line(840, 700, 790, 500, "#5a4a30", 6) + path("M790 500 C720 470 700 560 760 590", "none", "#c8c8d0", 8)
    b += kid(1220, 880, 1.3, -1, col="#b8a8a0", hair="#8a6a40") + kid(1330, 890, 1.1, -1, col="#9a6a58", hair="#d8c898")
    return b

def dawn_window():
    b = carriage("dawn", lamp=False, wx=420, ww=760, seed=77)
    b += pozd(1160, 880, 1.8, -1, sit=True, arm=[(-30, 70), (-60, 40)], tilt=-4) + narr(240, 880, 1.5, 1, sit=True) + smoke(1090, 600, 2, .9) + rr(0, 0, W, H, "#f0b8a0", ".08")
    return b

def trukhachevsky_portrait():
    b = rect(0, 0, W, H, "#1a1218") + glow(800, 380, 700, "#e8a860", .35) + ell(800, 420, 420, 500, "#2a1c24", op(".6"))
    b += truk(800, 1040, 2.8, 1)
    b += violin(930, 640, 1.1, -24) + "".join(g(ell(0, 0, 8, 6, "#efe6d2") + line(8, 0, 8, -34, "#efe6d2", 3), x, y, 1) for x, y in ((250, 300), (330, 220), (1290, 280), (1360, 360), (1240, 480)))
    return b

def quarrel_medal():
    b = room("#7a5a48", "#6a4a3a", lit=True, night=True, seed=33, rugcol="#4a2230") + table(800, 640, 760, 190, "#f0ece0") + lamp(800, 640, 1.2, "#c8603c") + cup(560, 640, 1.2) + cup(1040, 640, 1.2)
    b += g(circ(0, 0, 18, "#c8a050") + path("M-8 -16 L-8 -46 L8 -46 L8 -16 Z", "#a83a3a"), 660, 630, 1.0)
    b += young(240, 890, 1.75, 1, coat="#2a2a34", arm=[(60, 40), (120, -20)], tilt=-8) + wife(1320, 890, 1.7, -1, arm=[(-60, 40), (-120, -10)], tilt=8)
    return b

def waiting_house():
    b = room("#7a6a58", "#6a5a48", lit=True, seed=35, rugcol="#4a2a3c")
    b += nurse(240, 890, 1.55, 1, arm=[(20, 70), (30, 100)]) + clerk(480, 890, 1.55, 1, coat="#2a2a34", arm=[(20, 80), (30, 110)])
    b += woman(1150, 890, 1.6, -1, dress="#3a4a5a", hair="#3a2a20", arm=[(-30, 70), (-70, 50)]) + young(820, 890, 1.7, 1, coat="#2a2a34", arm=[(30, 60), (60, 50)], arm2=[(30, 60), (60, 50)], tilt=-4)
    b += rect(1300, 160, 200, 480, "#3a2216") + rect(1316, 176, 168, 450, "#5a4030") + circ(1330, 420, 8, "#c8a050")
    return b

def door_bolt():
    b = rect(0, 0, W, H, "#1a1618") + rect(0, 700, W, 200, "#2a1c14") + glow(800, 480, 900, "#ffc873", .1)
    b += rect(520, 120, 560, 600, "#3a2a22") + rect(560, 160, 220, 540, "#5a4030") + rect(820, 160, 220, 540, "#5a4030") + rect(540, 140, 520, 580, "none", 0, 'stroke="#2a1a14" stroke-width="20"')
    b += path("M780 160 L800 160 L800 700 L780 700 Z", "#f4c870", e=op(".9")) + glow(800, 430, 300, "#ffc873", .5) + circ(760, 420, 10, "#c8a050") + circ(840, 420, 10, "#c8a050")
    b += young(380, 880, 1.8, 1, coat="#2a2a34", arm=[(60, 40), (140, 10)], arm2=[(70, 40), (150, 20)], tilt=10) + nurse(1250, 880, 1.5, -1, arm=[(-20, 70), (-30, 100)]) + kid(1400, 880, 1.2, -1, col="#4a6a9a", hair=FAIR) + kid(1500, 890, 1.0, -1, col="#a8484a")
    b += g(rect(-6, -40, 12, 40, "#3a7a5a", 3) + rect(-4, -50, 8, 12, "#c8c8d0"), 1010, 730, 1.3)
    return b

def trukhachevsky_arrives():
    b = rect(0, 0, W, 640, "#6a5a58") + "".join(rect(x, 0, 14, 640, "#5c4c4a", 0, op(".5")) for x in range(30, W, 96)) + vgrad(0, 640, W, 260, "#4a3a2c", "#1e140e") + glow(800, 360, 700, "#ffc873", .25)
    b += rect(1200, 120, 260, 520, "#2a1c14") + rect(1214, 134, 232, 506, "#e8e0d0") + rect(1100, 240, 300, 12, "#3a2a1c") + "".join(circ(1120 + k * 70, 230, 10, "#3a2a1c") for k in range(4)) + g(rect(-2, -300, 4, 300, "#2a1c14") + "".join(path(f"M0 {-280 + k * 50} q{d * 40} -14 {d * 60} 10", "none", "#2a1c14", 7) for k, d in ((0, -1), (0, 1), (1, -1), (1, 1))), 260, 800, 1.2)
    b += truk(700, 880, 1.8, -1, arm=[(-20, 70), (-50, 110)], coat="#14121a") + g(rect(0, 0, 150, 60, "#2a1c14", 6) + rect(10, 10, 130, 8, "#5a4030"), 560, 840, 1.0) + young(1020, 880, 1.7, 1, coat="#2a2a34", arm=[(50, 40), (110, 30)])
    b += wife(350, 880, 1.55, 1, dress="#9a6070")
    return b

def first_duet():
    b = room("#8a6a58", "#7a5a48", lit=True, night=True, win=False, seed=37, rugcol="#4a2230") + piano(620, 760, 1.35) + candle(450, 570, 1.3) + candle(840, 540, 1.3) + glow(700, 400, 800, "#ffc873", .3)
    b += wife(380, 890, 1.55, 1, sit=True, seat="#3a2216", dress="#9a6070", arm=[(50, 60), (110, 10)]) + truk(900, 890, 1.75, -1, arm=[(-20, 60), (-70, 0)], arm2=[(-10, 70), (-80, 20)]) + violin(826, 560, .62, -16)
    b += young(1330, 890, 1.6, -1, sit=True, seat="#5a3a2c", coat="#2a2a34", arm=[(-30, 70), (-70, 60)], tilt=-4)
    return b

def the_eyes():
    b = rect(0, 0, W, H, "#1a0e14") + glow(800, 420, 800, "#e8503a", .3)
    b += truk(430, 1080, 3.0, 1, arm=[(30, 90), (60, 60)]) + wife(1150, 1080, 3.0, -1, dress="#9a6070", arm=[(-30, 90), (-60, 60)])
    b += glow(560, 330, 120, "#ffd8a0", .3) + glow(1040, 330, 120, "#ffd8a0", .3)
    return b

def return_home():
    b = rect(0, 0, W, 660, "#4a3a3a") + "".join(rect(x, 0, 12, 660, "#3c2c2c", 0, op(".5")) for x in range(20, W, 100)) + vgrad(0, 660, W, 240, "#3a2a22", "#160e0a") + glow(1200, 400, 500, "#ffc873", .3)
    b += g(rect(-2, -380, 4, 380, "#1c1410") + "".join(path(f"M0 {-340 + k * 60} q{d * 40} -20 {d * 70} 10", "none", "#1c1410", 8) for k, d in ((0, -1), (0, 1), (1, -1), (1, 1))) + path("M-26 -330 C-30 -420 30 -420 26 -330 Z", "#0e0c12") + path("M-60 -250 L60 -250 L80 -120 L-80 -120 Z", "#14121a"), 320, 780, 1.3)
    b += rect(620, 780, 200, 50, "#3a2a1c", 6) + g(rect(0, 0, 150, 56, "#2a1c14", 6) + rect(10, 10, 130, 8, "#6a5030"), 640, 740, 1.0)
    b += rect(1100, 140, 300, 560, "#2a1c14") + rect(1112, 152, 276, 548, "#5a4030") + rect(1250, 152, 14, 548, "#ffd890") + glow(1257, 430, 300, "#ffc873", .5)
    b += young(900, 880, 1.8, 1, coat="#1c1c26", arm=[(30, 90), (50, 120)], tilt=6) + nurse(1500, 880, 1.45, -1, arm=[(-20, 70), (-30, 100)])
    return b

def hall_leaving():
    b = rect(0, 0, W, 660, "#6a5a58") + "".join(rect(x, 0, 12, 660, "#5c4c4a", 0, op(".5")) for x in range(20, W, 100)) + vgrad(0, 660, W, 240, "#4a3a2c", "#1e140e") + glow(800, 360, 800, "#ffc873", .25)
    b += rect(1180, 140, 260, 520, "#2a1c14") + rect(1194, 154, 232, 506, "#14181c") + streetlamp(1310, 640, .6, True)
    b += truk(760, 880, 1.8, 1, coat="#14121a", arm=[(30, 70), (60, 20)]) + young(1030, 880, 1.7, -1, coat="#2a2a34", arm=[(-40, 50), (-90, 20)]) + wife(330, 880, 1.55, 1, dress="#9a6070", arm=[(20, 80), (40, 100)])
    b += g(rect(0, -30, 40, 30, "#14121a") + ell(20, -30, 36, 8, "#14121a"), 580, 640, 1.2)
    return b

def sofa_cigarette():
    b = room("#6a5a58", "#5c4c4a", lit=True, night=True, rugcol="#4a2a3c", seed=39) + sofa(800, 800, 640, "#4a3a5a") + lamp(300, 640, 1.2, "#c8603c")
    b += young(1000, 800, 1.7, -1, sit=True, coat="#2a2a34", arm=[(-20, 70), (-50, 40)], tilt=-10) + smoke(930, 600, 3, 1) + wife(560, 800, 1.65, 1, sit=True, dress="#9a6070", tilt=-8, arm=[(40, 60), (90, 60)])
    return b

def fury_shadows():
    b = rect(0, 0, W, H, "#5a3a30") + "".join(rect(x, 0, 14, 700, "#4a2e26", 0, op(".6")) for x in range(30, W, 96)) + glow(260, 760, 1100, "#ffc873", .55) + rect(0, 700, W, 200, "#1a0e0a")
    b += shadow_fig(1000, 760, 2.4, True, -1) + shadow_fig(560, 760, 2.0, False, 1) + chair(1300, 880, 1.3) + lamp(200, 840, 1.4, "#c8603c")
    return b

def guests_gather():
    b = room("#7a5a48", "#6a4a3a", lit=True, night=True, win=False, seed=41, rugcol="#4a2230") + glow(800, 400, 900, "#ffc873", .3) + piano(1300, 640, 1.0)
    b += table(700, 650, 1000, 200, "#f0ece0") + "".join(plate(x, 660, c, .8) for x, c in ((420, "#b8602c"), (620, "#c89048"), (820, "#b8602c"), (1000, "#a84a3a"))) + candle(540, 640, 1.2) + candle(920, 640, 1.2)
    for x, f, fn in ((260, 1, lady), (460, 1, lawyer), (900, -1, merchant), (1100, -1, clerk)):
        if fn in (lady,): b += lady(x, 880, 1.25, f, sit=True, dress="#5a4a6a")
        else: b += man(x, 880, 1.25, f, sit=True, coat="#1c1a24", hair=("#a07840" if x % 2 else "#5a4030"), style="short", moust=None)
    b += truk(700, 880, 1.7, 1, coat="#14121a") + wife(1020, 890, 1.55, -1, sit=True, dress="#9a6070")
    return b

def kreutzer_playing():
    b = rect(0, 0, W, H, "#1a1014") + glow(800, 400, 900, "#ffc873", .45) + rect(0, 700, W, 200, "#2a1a14") + piano(560, 740, 1.45) + candle(420, 560, 1.4) + candle(780, 520, 1.4)
    b += wife(300, 890, 1.6, 1, sit=True, seat="#3a2216", dress="#9a6070", arm=[(50, 60), (120, 10)], tilt=4) + truk(960, 890, 1.8, -1, arm=[(-20, 60), (-70, 10)], arm2=[(-10, 70), (-90, 10)], tilt=6) + violin(876, 560, .64, -18)
    b += "".join(circ(x, 860, 40, c) + ell(x, 940, 80, 70, c) for x, c in ((140, "#0a0608"), (360, "#100a0c"), (1260, "#0a0608"), (1460, "#100a0c")))
    return b

def music_waves():
    b = rect(0, 0, W, H, "#140c14") + vgrad(0, 0, W, H, "#1a0c18", "#6a2030", "#e8803a")
    for k in range(5):
        b += path(f"M0 {240 + k * 24} C400 {150 + k * 24} 800 {330 + k * 24} 1200 {220 + k * 24} S1500 {260 + k * 24} 1600 {230 + k * 24}", "none", "#f4e0b0", 3, op(".5"))
    r = R(81)
    b += "".join(g(ell(0, 0, 14, 10, "#f4e0b0") + line(13, 0, 13, -60, "#f4e0b0", 4) + (path("M13 -60 q22 8 18 30", "none", "#f4e0b0", 4) if i % 3 == 0 else ""), 100 + i * 78 + r.uniform(-10, 10), 250 + 24 * (i % 5) + math.sin(i / 2) * 40 + r.uniform(-30, 30), 1.2, 1, op(".9")) for i in range(19))
    b += "".join(path(f"M0 {620 + k * 36} C300 {540 + k * 36 - (k * 14)} 700 {720 + k * 36} 1100 {600 + k * 36} S1500 {560 + k * 36} 1600 {600 + k * 36}", "none", "#ffb060", 6 - k, op(f"{.7 - k * .12:.2f}")) for k in range(5))
    b += piano(420, 880, 1.0) + g(truk(0, 0, 1, -1), 1180, 880, 1.2) + violin(1098, 600, .6, -16)
    return b

def farewell_wife():
    b = rect(0, 0, W, 660, "#6a5a58") + "".join(rect(x, 0, 12, 660, "#5c4c4a", 0, op(".5")) for x in range(20, W, 100)) + vgrad(0, 660, W, 240, "#4a3a2c", "#1e140e")
    b += rect(1000, 100, 520, 600, "#a8c4d8") + vgrad(1010, 110, 500, 590, "#c8d8e0", "#f0e8d0") + rect(1000, 100, 520, 600, "none", 0, 'stroke="#3a2a1c" stroke-width="16"')
    b += g(rect(0, -80, 260, 40, "#4a3220") + circ(30, -10, 40, "#2a1c14") + circ(220, -10, 40, "#2a1c14") + rect(60, -140, 150, 60, "#3a2a1c"), 1200, 700, 1.0) + horse(1450, 700, .8, -1, "#4a3022")
    b += young(560, 880, 1.8, 1, coat="#3a3a2a", arm=[(40, 70), (60, 90)]) + g(rect(0, 0, 100, 70, "#6a4a30", 6), 400, 880, 1) + wife(860, 880, 1.65, -1, dress="#d0b8c0", arm=[(-30, 70), (-50, 100)]) 
    return b

def faces_remembered():
    b = rect(0, 0, W, H, "#10121e") + rect(0, 660, W, 240, "#1a1418") + bed(500, 800, 1.7, "#3a4a6a") + glow(500, 360, 400, "#e8503a", .12)
    b += g(circ(0, 0, 36, "#f0cdb4") + path("M-32 -6 C-28 -40 30 -40 34 -8 C14 -22 -14 -20 -32 2 Z", "#b9b5ae") + circ(-12, 4, 3, INK) + circ(12, 4, 3, INK), 330, 640, 1.2)
    b += ell(1000, 340, 330, 240, "#e8d8e0", op(".1")) + g(circ(0, 0, 70, "#e8c8b0", op(".55")) + path("M-60 -10 C-50 -90 60 -90 66 -8 C30 -50 -20 -40 -60 -10 Z", "#120c10", e=op(".7")) + circ(-24, 6, 7, "#fff"), 900, 360, 1.3) + g(circ(0, 0, 70, "#e8c8b0", op(".55")) + path("M-60 -10 C-50 -90 60 -90 66 -8 C20 -40 -20 -50 -60 -10 Z", "#2a1a14", e=op(".7")) + circ(24, 6, 7, "#fff"), 1120, 360, 1.3)
    return b

def tarantass_road():
    b = vgrad(0, 0, W, 520, "#38426a", "#c8889a", "#f4d4a8") + hill(500, "#4a4a58", 83, 20) + rect(0, 560, W, 340, "#6a5a48") + "".join(path(f"M{x} {800 + (x % 5) * 10} q70 -12 140 0 t140 0", "none", "#8a8a98", 8, op(".5")) for x in range(-60, 1700, 300)) + "".join(ell(x, 600 + (x % 4) * 40, 60, 12, "#8a9aa8", op(".5")) for x in (200, 700, 1300))
    b += horse(560, 760, 1.15, 1, "#4a3022") + horse(800, 780, 1.1, 1, "#2a2018") + g(path("M0 0 L300 0 L290 60 L10 60 Z", "#2a2018") + rect(0, -90, 300, 90, "#3a2a1c", 8) + path("M-20 -90 C40 -170 260 -170 320 -90 Z", "#1c1410") + circ(40, 76, 40, "#1c1410") + circ(260, 76, 40, "#1c1410"), 1080, 700, 1.1)
    b += g(young(0, 0, 1, 1, sit=True, coat="#2a2a34", tilt=8), 1210, 660, 0.7)
    b += "".join(path(f"M{x} {y} q8 -12 16 0 q8 -12 16 0", "none", "#17121a", 3) for x, y in ((300, 200), (420, 140), (1200, 180)))
    return b

def old_man_grandson():
    b = vgrad(0, 0, W, 560, "#9ab4cc", "#e8ecdc") + rect(0, 560, W, 340, "#5a4a44") + rect(0, 590, W, 10, "#d8c8a0", 0, op(".5")) + rect(60, 160, 440, 400, "#7a4a30") + rect(60, 160, 440, 30, "#4a2a1c") + rect(120, 250, 100, 160, "#ffd890") + rect(280, 250, 100, 160, "#ffd890")
    b += rect(900, 680, 400, 20, "#6a4a2c") + rect(920, 700, 20, 90, "#4a3220") + rect(1260, 700, 20, 90, "#4a3220") + rect(1200, 540, 14, 140, "#4a3220")
    b += man(1010, 760, 1.6, 1, sit=True, coat="#8a8478", hair="#f2eee8", style="bald", beard=("#f2eee8", 90), wide=1.1, arm=[(40, 70), (80, 60)]) + kid(1180, 790, 1.7, -1, col="#4a6a9a", hair=FAIR)
    b += sack(760, 880, 1.3) + g(rect(-60, -50, 120, 50, "#6a5a40", 6), 640, 880, 1.3)
    return b

def railway_dread():
    b = carriage("night", lamp=True, seed=87) + rr(0, 0, W, H, "#06040a", ".3")
    b += pozd(1200, 880, 1.9, -1, sit=True, arm=[(-30, 80), (-30, 50)], tilt=10, coat="#2a2018") + g(circ(0, 0, 4, "#ff7a30"), 1040, 560, 1)
    b += "".join(path(f"M{x} 140 l-30 380", "none", "#9ab0c8", 3, op(".25")) for x in range(560, 1060, 40))
    return b

def last_station():
    b = starfield(91, 60, 520, "#04051a", "#1a2048") + rect(0, 560, W, 340, "#2a2430") + rect(0, 590, W, 10, "#d8c8a0", 0, op(".4"))
    b += rect(980, 140, 620, 440, "#2a1c28") + "".join(rect(1010 + k * 150, 200, 110, 140, "#ffd890") + glow(1065 + k * 150, 270, 160, "#ffc873", .3) for k in range(4)) + "".join(ell(1100 + k * 140, 100 - k * 16, 100, 40, "#c8c4c8", op(".4")) for k in range(4))
    b += streetlamp(260, 620, 1.4, True) + streetlamp(760, 600, 1.1, True)
    b += young(1120, 880, 1.75, -1, coat="#1c1c26", arm=[(-30, 70), (-30, 100)], tilt=4) + man(560, 880, 1.65, 1, coat="#2a3a2a", hair="#6a5a40", moust="#6a5a40", arm=[(40, 60), (70, 40)]) + paper(660, 620, 50, 36, -8, False) + g(rect(0, 0, 90, 60, "#6a4a30", 6), 940, 880, 1)
    return b

def corridor_hall():
    b = rect(0, 0, W, H, "#120e10") + path("M0 0 L520 260 L1080 260 L1600 0 Z", "#1c1618") + path("M0 900 L520 640 L1080 640 L1600 900 Z", "#241a16") + rect(520, 260, 560, 380, "#2a2024") + rect(700, 330, 200, 310, "#1c1418") + rect(790, 330, 14, 310, "#f4c870", 0, op(".9")) + glow(797, 480, 260, "#ffc873", .45)
    b += "".join(rect(x, 200, 70, 440, "#2a1c20", 0, op(".7")) for x in (60, 1460)) + glow(120, 360, 180, "#ffc873", .15)
    b += g(young(0, 0, 1, 1, coat="#15151e", arm=[(-30, 90), (-30, 120)]), 330, 890, 2.0, 1) + g(rect(-4, -380, 8, 380, "#0e0a0a") + path("M-80 -300 L80 -300 L100 -120 L-100 -120 Z", "#241a1a"), 1260, 760, 1.4) + g(ell(0, 0, 36, 8, "#1c1618"), 1200, 800, 1.2)
    return b

def nursery_night():
    b = room("#4a4a58", "#3c3c4a", lit=False, night=True, win=True, seed=93, rugcol="#2a2a3a") + rr(0, 0, W, H, "#06061a", ".3")
    b += bed(330, 780, 1.4, "#3a4a6a") + bed(800, 780, 1.4, "#6a3a4a") + bed(1280, 780, 1.4, "#3a5a4a") + g(rect(-60, -50, 120, 14, "#3a2a1c") + glow(0, -70, 60, "#ffc873", .5) + circ(0, -66, 10, "#ffd890"), 800, 600, 1.5)
    b += g(ell(0, 0, 26, 24, "#e8c4a6", op(".9")), 250, 640, 1.3) + g(ell(0, 0, 26, 24, "#e8c4a6", op(".9")), 730, 640, 1.3) + nurse(1170, 760, 1.2, 1, sit=True, tilt=-10)
    b += g(young(0, 0, 1, 1, coat="#0a0a12", hair="#1a1210", arm=[(10, 80), (10, 110)]), 1500, 920, 1.6, -1)
    return b

def dark_study():
    b = rect(0, 0, W, H, "#0e0c14") + rect(0, 700, W, 200, "#1a1418") + rect(900, 80, 500, 460, "#1c1c30") + view(920, 100, 460, 420, "night", 95, False) + rect(1140, 100, 10, 420, "#0e0c14") + circ(1250, 220, 40, "#f4ecd0") + glow(1250, 220, 300, "#f4ecd0", .3)
    b += "".join(g(rect(-4, -200, 8, 200, "#2a2020") + rect(-10, -210, 20, 30, "#3a2a22"), 120 + k * 90, 480, 1, 1, 'opacity=".7"') for k in range(4)) + g(rect(0, 0, 6, 150, "#4a4a56") + rect(-14, -6, 34, 10, "#4a3a2a"), 560, 220, 1) 
    b += sofa(520, 800, 560, "#2a2630") + young(540, 800, 1.8, 1, sit=True, coat="#15151e", tilt=8, arm=[(30, 70), (20, 60)]) + glow(540, 480, 360, "#e8e0f0", .1)
    return b

def door_light():
    b = rect(0, 0, W, H, "#0e0a0c") + rect(0, 700, W, 200, "#1a1214") + rect(620, 100, 360, 600, "#241a1a") + rect(640, 120, 320, 580, "#3a2a24") + rect(790, 120, 24, 580, "#ffd890") + glow(802, 440, 600, "#ffc873", .45)
    b += path("M802 700 L560 900 L1060 900 Z", "#f4c870", e=op(".18")) + circ(770, 420, 10, "#c8a050")
    b += g(young(0, 0, 1, 1, coat="#0a0a10", hair="#1a1210", arm=[(30, 90), (30, 120)], arm2=[(40, 60), (70, 50)]), 470, 900, 2.0, 1)
    b += g(path("M0 0 L50 -12 L90 -4 L96 14 L0 18 Z", "#1c1410") + rect(0, -56, 36, 56, "#1c1410"), 1240, 880, 1.3) + g(path("M0 0 L50 -12 L90 -4 L96 14 L0 18 Z", "#1c1410") + rect(0, -56, 36, 56, "#1c1410"), 1380, 860, 1.3, -1)
    return b

def shadows_on_wall():
    b = rect(0, 0, W, H, "#4a3a34") + "".join(rect(x, 0, 14, 700, "#3c2e28", 0, op(".6")) for x in range(30, W, 96)) + rect(0, 700, W, 200, "#1a0e0a") + glow(1500, 700, 1300, "#ffc873", .5)
    b += g(rect(-40, -300, 330, 260, "#0a0608") + rect(-60, -50, 20, 50, "#0a0608") + rect(250, -50, 20, 50, "#0a0608"), 200, 740, 1.5) + shadow_fig(780, 760, 2.3, True, 1) + shadow_fig(1100, 760, 2.0, False, -1) + lamp(1500, 840, 1.3, "#c8603c")
    b += g(path("M-30 -10 L-60 -300 L60 -300 L30 -10 Z", "#0a0608", e=op(".0")), 0, 0, 1)
    return b

def dropped_violin():
    b = rect(0, 0, W, 540, "#4a3a34") + "".join(rect(x, 0, 14, 540, "#3c2e28", 0, op(".6")) for x in range(30, W, 96)) + vgrad(0, 540, W, 360, "#5a3a2c", "#1a0e0a") + rug(800, 720, 760, "#5a2a3c") + glow(1500, 700, 1300, "#ffc873", .35)
    b += violin(640, 740, 1.45, -14)
    b += g(line(0, 0, 380, 34, "#8a6a40", 6), 820, 790, 1)
    b += g(rect(-60, -10, 120, 14, "#3a2a1c") + rect(-6, -240, 12, 240, "#3a2a1c") + rect(-70, -250, 140, 80, "#efe6d2", 2, 'transform="rotate(-14)"'), 1180, 880, 1.2)
    b += g(path("M0 0 L300 -60 L260 -20 Z", "#0a0608", e=op(".5")), 640, 760, 1) + chair(300, 840, 1.4, "#4a2e1c", 1) + g(path("M0 0 C100 -40 300 -40 400 0 L400 14 L0 14 Z", "#0a0608", e=op(".45")), 520, 800, 1)
    return b

def locked_study():
    b = room("#5a5a64", "#4c4c56", lit=True, night=True, rugcol="#2a2a3a", seed=97) + sofa(560, 800, 560, "#3a3a4a")
    b += young(540, 800, 1.8, 1, sit=True, coat="#2a2a34", arm=[(40, 70), (90, 20)]) + smoke(620, 560, 3, 1) + g(rect(0, 0, 160, 500, "#2a1c14") + rect(14, 14, 132, 486, "#3a2a22") + circ(130, 260, 9, "#c8a050") + rect(120, 270, 6, 18, "#c8a050"), 1320, 140, 1) + path("M1334 640 L1334 900", "none", "#ffd890", 3, op(".6"))
    b += g(ell(0, 0, 50, 10, "#4a4a56") + rect(-6, -22, 12, 22, "#d8d0c0"), 900, 700, 1) + lamp(250, 640, 1.2, "#2a6a3a")
    return b

def familiar_rooms():
    b = rect(0, 0, W, H, "#201a1c") + "".join(rect(x, 140, 360, 560, c) + rect(x + 140, 220, 80, 480, "#0e0a0c") for x, c in ((60, "#3a2e30"), (520, "#2e2830"), (980, "#3a2e30"))) + "".join(glow(x, 460, 380, "#ffc873", a) for x, a in ((1450, .4), (700, .1)))
    b += rect(1280, 150, 300, 560, "#4a3a34") + rect(1300, 170, 260, 540, "#ffd890") + rect(0, 700, W, 200, "#2a1a14") + g(bed(0, 0, 1, "#6a3a44"), 1420, 700, 1.1)
    b += g(young(0, 0, 1, 1, coat="#2a2a34", arm=[(30, 80), (30, 110)], tilt=-4), 900, 900, 1.9) + g(rect(0, 0, 54, 14, "#5a3a2c", 6), 860, 890, 1)
    return b

def deathbed():
    b = room("#5a4a50", "#4c3c42", lit=True, night=True, win=False, rugcol="#3a2430") + glow(700, 520, 800, "#ffc873", .3)
    b += bed(560, 800, 1.9, "#6a4a58", "#d8d0e0") + g(circ(0, 0, 44, "#e4c8b8") + path("M-38 -4 C-34 -50 36 -50 40 -4 C16 -24 -16 -22 -38 0 Z", "#2a1a14") + circ(-14, 6, 3, INK) + circ(14, 6, 3, INK), 380, 640, 1.2)
    b += young(1050, 880, 1.8, -1, coat="#1c1c26", tilt=-14, arm=[(-40, 70), (-80, 90)]) + wife(1380, 890, 1.6, -1, dress="#3a3a4a", arm=[(-20, 70), (-40, 90)]) + kid(1280, 890, 1.2, -1, col="#4a6a9a", hair=FAIR) + kid(1460, 890, 1.0, -1, col="#a8484a", hair="#6a4a30")
    b += candle(920, 700, 1.5) + table(960, 720, 120, 130, "#5a3a2c")
    return b

def coffin():
    b = room("#3a3438", "#302a2e", lit=False, night=True, win=False, rugcol="#2a1c24") + glow(800, 520, 900, "#ffc873", .3)
    b += g(path("M-300 0 L300 0 L340 -100 L-340 -100 Z", "#4a3a34") + rect(-300, -150, 600, 80, "#e8e0d0") + g(circ(0, 0, 40, "#e4c8b8") + path("M-34 -6 C-30 -46 34 -46 38 -6 C14 -22 -14 -20 -34 0 Z", "#2a1a14"), -220, -168, 1) + path("M-180 -150 L300 -150 L330 -110 L-180 -110 Z", "#d8d0e0"), 800, 740, 1.2)
    b += "".join(candle(x, 640, 1.8) for x in (260, 1340)) + g(rect(-60, -100, 120, 150, "#2a1a14", 3) + rect(-48, -88, 96, 126, "#c8a050") + circ(0, -40, 26, "#e4b89a"), 800, 300, 1.2)
    b += young(1150, 890, 1.7, -1, coat="#14141c", tilt=18, arm=[(-30, 80), (-30, 110)]) + "".join(rect(x, 810, 40, 10, "#e8e0d0", 4) + ell(x + 20, 806, 22, 10, "#e8d8e0") for x in (360, 420, 480))
    return b

def dawn_station():
    b = carriage("dawn", lamp=False, wx=420, ww=760, seed=99) + rr(0, 0, W, H, "#f0b8a0", ".1")
    b += g(rect(-250, -10, 500, 50, "#5a3a2c", 12) + path("M-240 0 C-200 -70 100 -80 240 -30 L240 10 L-240 10 Z", "#8a8a96") + g(circ(0, 0, 36, "#e4b89a") + path("M-30 -6 C-26 -42 28 -42 32 -6 C12 -20 -12 -20 -30 2 Z", "#b9b5ae") + circ(-10, 6, 3, INK), 200, -30, 1), 1280, 800, 1.1)
    b += narr(560, 880, 1.8, 1, arm=[(60, 60), (130, 70)], coat="#2e3a48") + g(rect(0, 0, 100, 70, "#6a4a30", 6), 300, 880, 1)
    b += g(path("M0 0 C20 -10 60 -10 80 0", "none", "#e4b89a", 10), 780, 640, 1)
    return b



# ---------------------------------------------------------------- covers (3000x3000)
def cover(lang="en"):
    S = 3000
    b = f'<rect width="{S}" height="{S}" fill="#0e0a1a"/>' + vgrad(0, 0, S, 2300, "#0a0818", "#2a1236", "#7a2a3a")
    r = R(401)
    b += "".join(circ(r.uniform(0, S), r.uniform(0, 1300), r.uniform(2, 5), "#f4e8d8", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(80))
    b += circ(2340, 900, 150, "#f2e6cc") + glow(2340, 900, 700, "#f0d8b0", .22)
    b += path("M0 2150 C500 2100 1000 2150 1500 2110 C2000 2070 2500 2130 3000 2100 L3000 3000 L0 3000 Z", "#150c1c")
    for k in range(7):
        x = -200 + k * 520
        b += rect(x, 1880, 500, 260, "#1c1024", 14) + "".join(rect(x + 40 + j * 150, 1940, 100, 120, "#ffd890") + glow(x + 90 + j * 150, 2000, 200, "#ffc873", .3) for j in range(3))
    b += rect(0, 2140, S, 14, "#3a2a44")
    b += glow(1500, 1500, 1400, "#e8803a", .25)
    b += violin(520, 1560, 6.0, -18, "#a05a28")
    b += g(shadow_fig(0, 0, 1, True, 1), 2250, 2950, 3.4) + g(shadow_fig(0, 0, 1, False, -1), 1850, 2950, 3.0)
    if lang == "ru":
        a, t, sub = "ЛЕВ ТОЛСТОЙ", [("Крейцерова", 300), ("соната", 300)], ["ПОВЕСТЬ · 1889"]
    else:
        a, t, sub = "LEO TOLSTOY", [("The Kreutzer", 300), ("Sonata", 300)], ["A NOVELLA · 1889"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="250" font-size="100" letter-spacing="30" fill="{GOLD}">{a}</text>'
    y = 520
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y + 130 + k * 120}" font-size="78" letter-spacing="14" fill="{CREAM}" opacity=".88">{w}</text>'
    return svg(b + txt + "</g>", S, S, False)


# ---------------------------------------------------------------- the pictures of the plan
import json
NAMES = {a: globals()[a.split("_", 1)[1]] for _, _, a in json.load(open("scenes_plan.json"))}

if __name__ == "__main__":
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

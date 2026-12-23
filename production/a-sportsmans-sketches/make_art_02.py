#!/usr/bin/env python3
"""A Sportsman's Sketches, art group 02: VI Ovsyannikov, VII Lgov, VIII Bezhin Meadow, IX Kasyan from Krasivaya Mecha."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *


# ---------------------------------------------------------------- local helpers
def sky(top, mid, bot, h=620):
    return vgrad(0, 0, W, h, top, mid, bot)

def sun(x, y, r, col="#ffe6a0", halo="#ffc873", o=.55):
    return glow(x, y, r * 5, halo, o) + circ(x, y, r, col)

def cloud(x, y, s, col="#fbf3e4", o=.95):
    return g(ell(0, 0, 150, 34, col) + ell(-60, -26, 80, 38, col) + ell(30, -40, 90, 46, col) + ell(90, -14, 70, 30, col), x, y, s, 1, op(o))

def stars(seed, n, y1=520, col="#fff6dc"):
    r = R(seed); b = ""
    for _ in range(n):
        b += circ(r.uniform(0, W), r.uniform(0, y1), r.choice([1.2, 1.6, 2.2, 2.8]), col, op(f"{r.uniform(.5, 1):.2f}"))
    return b

def birch(x, base, h, seed=1, leaf=("#6f9a4a", "#7fae56", "#5c8a40")):
    r = R(seed)
    b = path(f"M{x-7} {base} L{x-4} {base-h*.8:.0f} L{x+4} {base-h*.8:.0f} L{x+8} {base} Z", "#ece6d8")
    for k in range(5):
        yy = base - h * (.12 + .14 * k)
        b += rect(x - 6, yy, 11, 4, "#2a2220")
    for _ in range(9):
        b += ell(x + r.uniform(-.14, .14) * h, base - h * .8 + r.uniform(-.18, .1) * h, r.uniform(.06, .1) * h, r.uniform(.05, .09) * h, r.choice(leaf))
    return b

def hay_strips(seed, y0, y1, n, cols):
    r = R(seed); b = ""
    for _ in range(n):
        x, y = r.uniform(-50, W), r.uniform(y0, y1)
        b += ell(x, y, r.uniform(60, 160), r.uniform(5, 10), r.choice(cols), op(".7"))
    return b

def izba(x, y, s=1.0, flip=1, wall_="#7a5a3c", roof="#b99a56", lit=False, tilt=0):
    b = rect(-110, -100, 220, 100, wall_)
    b += "".join(line(-110, -100 + k * 25, 110, -100 + k * 25, "#00000030", 3) for k in range(1, 4))
    b += path("M-134 -92 L-70 -170 L70 -170 L134 -92 Z", roof) + path("M-134 -92 L134 -92 L134 -80 L-134 -80 Z", "#8a6e3a")
    b += "".join(line(-110 + k * 24, -88, -90 + k * 22, -160, "#8a7038", 3) for k in range(1, 10))
    b += rect(-70, -70, 36, 32, "#ffc873" if lit else "#3a3a46") + rect(-72, -72, 40, 4, "#d9cdb0") + rect(-72, -40, 40, 4, "#d9cdb0")
    b += rect(30, -68, 32, 68, "#4a3226")
    return g(b, x, y, s, flip, f'transform-origin="0 0"') if not tilt else f'<g transform="translate({x:.0f} {y:.0f}) rotate({tilt}) scale({s*flip:.3f} {s:.3f})">{b}</g>'

def church(x, y, s=1.0):
    b = rect(-60, -120, 120, 120, "#efe9da") + rect(-30, -190, 60, 80, "#efe9da") + rect(-20, -230, 40, 50, "#e6dfce")
    b += path("M-24 -230 C-24 -270 24 -270 24 -230 Z", "#4a7a68") + path("M-40 -190 L0 -214 L40 -190 Z", "#4a7a68")
    b += path("M-24 -230 C-34 -262 -8 -300 0 -312 C8 -300 34 -262 24 -230 Z", "#5a8a76") + line(0, -312, 0, -344, "#c79a4a", 4) + line(-10, -330, 10, -330, "#c79a4a", 4)
    b += rect(-12, -80, 24, 80, "#6a4a38") + rect(-46, -96, 14, 36, "#3a3a50") + rect(32, -96, 14, 36, "#3a3a50")
    b += path("M-60 -120 L0 -150 L60 -120 Z", "#4a7a68")
    return g(b, x, y, s)

def mill(x, y, s=1.0, flip=1):
    b = rect(-70, -110, 140, 110, "#8a6a44") + path("M-84 -104 L0 -170 L84 -104 Z", "#6a4a30") + rect(-14, -70, 28, 70, "#3a281e") + rect(-50, -86, 22, 22, "#3a3a46")
    b += circ(88, -46, 46, "none", 'stroke="#4a3220" stroke-width="10"') + "".join(line(88, -46, 88 + 46 * math.cos(k * math.pi / 4), -46 + 46 * math.sin(k * math.pi / 4), "#4a3220", 6) for k in range(8))
    return g(b, x, y, s, flip)

def reeds(seed, y0, y1, n, x0=0, x1=W, cols=("#6a7a3a", "#7a8a44", "#586a30"), h=(60, 140)):
    r = R(seed); b = ""
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        hh = r.uniform(*h); lean = r.uniform(-12, 12); c = r.choice(cols)
        b += path(f"M{x:.0f} {y:.0f} Q{x+lean/2:.0f} {y-hh/2:.0f} {x+lean:.0f} {y-hh:.0f}", "none", c, 3)
        if r.random() < .5:
            b += ell(x + lean, y - hh + 6, 4, 14, "#5a3a24")
    return b

def dog(x, y, s=1.0, flip=1, col="#d9ad6a", spot="#f4efe2", sit=False, lie=False):
    b = ""
    if lie:
        b += ell(0, -22, 52, 20, col) + ell(-14, -26, 22, 14, spot) + circ(54, -34, 18, col) + path("M62 -36 L88 -26 L62 -22 Z", col) + ell(46, -44, 8, 14, "#8a5a30") + circ(60, -38, 2.4, INK)
        b += path("M-52 -26 C-70 -30 -76 -20 -84 -14", "none", col, 8)
        return g(b, x, y, s, flip)
    for lx in (-34, -20, 28, 40):
        b += path(f"M{lx} -36 L{lx+2} 0", "none", col, 10)
    b += ell(0, -50, 52, 22, col) + ell(-14, -54, 22, 14, spot) + path("M44 -56 C58 -80 62 -84 70 -88", "none", col, 18)
    b += ell(76, -88, 18, 14, col) + path("M88 -88 L108 -80 L88 -78 Z", "#e9d4b0") + circ(100, -82, 3.2, INK) + ell(70, -80, 8, 14, "#8a5a30") + circ(80, -92, 2.4, INK)
    b += path("M-50 -56 C-70 -60 -76 -78 -80 -92", "none", col, 8)
    return g(b, x, y, s, flip)

def gun(extra=""):
    return line(-6, -118, 62, -326, "#3a2a1c", 7) + line(40, -262, 66, -334, "#2a2a30", 5) + extra

def mn(**kw):
    return man(0, 0, 1, 1, **kw)

def sportsman(x, y, s=1.0, flip=1, sit=False, held=True):
    """the narrator: a gentleman in a green shooting coat with a cap, a gun and a game bag"""
    b = mn(coat="#4e6a3e", trousers="#5a4a3a", hair="#6a4a30", style="short", moust="#6a4a30", sit=sit)
    if not sit:
        b += path("M-44 -214 C-60 -190 -56 -158 -34 -150 L-12 -156 L-18 -208 Z", "#8a6a3c") + line(-34, -236, 10, -150, "#3a2a1c", 5)
        b += gun() if held else ""
    dy = 40 if sit else 0
    b += path(f"M-18 {-330+dy} C-12 {-352+dy} 28 {-352+dy} 32 {-330+dy} Z", "#3c4a34") + path(f"M26 {-334+dy} L48 {-330+dy} L28 {-326+dy} Z", "#2a3226")
    return g(b, x, y, s, flip)

def yermolai(x, y, s=1.0, flip=1):
    """the hunter Yermolai: lean, thin red-brown beard, old coat, cap"""
    b = mn(coat="#7a5a3c", trousers="#4a4036", hair="#4a3624", style="short", beard=("#8a4a2a", 40), moust="#8a4a2a", wide=.9)
    b += line(-4, -120, 56, -318, "#3a2a1c", 7) + path("M-40 -214 C-52 -190 -48 -158 -30 -152 L-10 -158 L-14 -208 Z", "#6a5a44")
    b += path("M-20 -330 C-14 -350 30 -350 34 -328 Z", "#4a3a2a")
    return g(b, x, y, s, flip)

def peasant(x, y, s=1.0, flip=1, coat="#8a6a4a", trousers="#5a4a3c", hair="#6a4a30", beard=None, hat=None, **kw):
    b = mn(coat=coat, trousers=trousers, hair=hair, style="short", beard=beard, **kw)
    if hat:
        b += path("M-20 -332 C-14 -350 28 -350 32 -330 Z", hat)
    return g(b, x, y, s, flip)

def shadow(x, y, rx, o=.35):
    return ell(x, y, rx, rx * .12, "#000", op(o))

def flame(x, y, s=1.0):
    b = glow(0, -40, 260, "#ff9a3c", .8) if False else ""
    b += path("M-34 0 C-48 -40 -20 -60 -26 -96 C-4 -76 -2 -52 6 -40 C14 -66 26 -80 22 -112 C52 -70 44 -30 34 0 Z", "#e8631c")
    b += path("M-20 0 C-28 -28 -8 -42 -8 -66 C8 -46 10 -30 16 -18 C22 -38 26 -50 24 -68 C38 -40 30 -16 22 0 Z", "#ffb23c")
    b += path("M-8 0 C-10 -16 0 -24 0 -38 C8 -24 12 -14 10 0 Z", "#ffe48a")
    return g(b, x, y, s)

def campfire(x, y, s=1.0):
    r = ell(0, 6, 70, 14, "#2a1810") + path("M-70 4 L40 -14 M60 2 L-40 -14", "none", "#4a2c1c", 14)
    r += glow(0, -50, 340, "#ff9a3c", .55) + flame(0, -4, 1.1) + flame(-26, -2, .7) + flame(30, 0, .6)
    return g(r, x, y, s)

def sit_boy(x, y, s=1.0, flip=1, shirt="#b45a4a", hair="#7a5a38", pose="sit", vest=None, cap=False, pants="#5a4a3c"):
    """a boy seated on the ground; pose: sit, knees, kneel, bow"""
    b = ""
    if pose == "kneel":
        b += path("M-14 -30 L-6 -62 L26 -62 L34 0 L-6 0 Z", pants) + ell(-6, -4, 22, 9, "#a8886a") + ell(34, -6, 20, 8, "#a8886a")
        b += path("M-14 -58 C-18 -92 -10 -112 6 -118 L24 -112 C32 -92 28 -72 26 -58 Z", shirt)
        b += path("M14 -100 L56 -76", "none", shirt, 12) + circ(60, -74, 7, SKIN)
        hy = -138
    else:
        b += path("M-26 -26 L40 -26 L56 -10 L56 0 L-26 0 Z", pants) + ell(52, -4, 14, 8, "#a8886a")
        b += path("M-24 -26 C-30 -56 -22 -84 -4 -92 L16 -90 C28 -76 26 -50 26 -26 Z", shirt)
        if vest:
            b += path("M-24 -26 C-30 -56 -22 -84 -4 -92 L6 -90 L6 -26 Z", vest)
        if pose == "knees":
            b += path("M-8 -78 L40 -50 L36 -30", "none", shirt, 12)
        else:
            b += path("M8 -70 L30 -44 L50 -34", "none", shirt, 11) + circ(52, -33, 6.5, SKIN)
        hy = -118
    h = head(2, hy, hair, "short")
    b += g(h, 0, 0, 1) if False else h
    if cap:
        b += path(f"M-22 {hy-12} C-18 {hy-40} 22 {hy-40} 26 {hy-12} Z", "#6a5a48")
    return g(b, x, y, s * .72, flip)

def lie_boy(x, y, s=1.0, flip=1, shirt="#6a8ab0", hair="#e2c070", prop=True):
    b = ell(0, -16, 50, 20, shirt) + path("M-44 -8 L-96 -4 L-100 -16 Z", "#5a4a3c") + ell(-100, -8, 12, 8, "#a8886a")
    b += circ(62, -34, 20, SKIN) + path("M44 -40 C44 -62 84 -62 84 -40 C74 -46 56 -46 44 -40 Z", hair) + circ(70, -34, 2.4, INK)
    if prop:
        b += path("M20 -22 L36 -40 L52 -24", "none", shirt, 12)
    return g(b, x, y, s, flip)

def mat_boy(x, y, s=1.0, flip=1):
    b = ell(0, -14, 60, 22, "#a89060") + ell(0, -18, 56, 16, "#b8a070") + "".join(line(-50 + k * 16, -30, -50 + k * 16 - 4, -4, "#8a7448", 3) for k in range(7))
    b += circ(56, -22, 17, SKIN) + path("M40 -28 C42 -48 72 -48 74 -28 C64 -32 50 -32 40 -28 Z", "#d8b868") + circ(62, -22, 2.2, INK)
    return g(b, x, y, s, flip)

def ground_horse_sil(x, y, s=1.0, flip=1, col="#1c1a28", graze=True):
    b = ""
    for a in (-60, -36, 40, 62):
        b += line(a, -90, a + 2, 0, col, 12)
    b += ell(0, -110, 82, 36, col) + path("M66 -118 C92 -140 112 -100 116 -62 C120 -30 108 -20 100 -26 C98 -50 88 -82 70 -92 Z" if graze else "M66 -126 C84 -170 110 -190 124 -196 L150 -176 L110 -140 Z", col)
    b += path("M-80 -120 C-98 -96 -92 -60 -96 -36", "none", col, 8)
    return g(b, x, y, s, flip)


def grass_front(seed, y0, y1, n, cols):
    r = R(seed); b = ""
    for _ in range(n):
        x, y = r.uniform(0, W), r.uniform(y0, y1)
        c = r.choice(cols)
        for d in (-12, 0, 12):
            b += path(f"M{x:.0f} {y:.0f} q{d*.4:.0f} -20 {d:.0f} {-r.uniform(24, 46):.0f}", "none", c, 3)
    return b


# ================================================================ VI Ovsyannikov
def pic_ovs_chair():
    b = wall("#8a6a48", "#7a5a3c", "#4a2c20", 640)
    b += window(1080, 140, 260, 330, ("#9fb4c9", "#d9d4b8"), rain=False, seed=7, curtain="#7a3a3a")
    # icon corner with a small lamp
    b += rect(230, 150, 130, 170, "#d9b45a", 6) + rect(244, 164, 102, 142, "#a04a3a") + circ(295, 214, 24, "#e8c890") + rect(260, 250, 70, 46, "#5a7a68")
    b += glow(295, 330, 120, "#ffc873", .5) + circ(295, 340, 8, "#ffd04a") + line(295, 320, 295, 332, "#8a6a30", 3)
    # stove
    b += rect(40, 250, 200, 400, "#efe6d2") + rect(40, 250, 200, 14, "#cfc6b0") + rect(100, 430, 70, 60, "#4a4040", 8)
    b += rug(760, 800, 520)
    # armchair: leather, high back
    b += rect(560, 330, 270, 340, "#6a3a24", 24) + rect(540, 450, 60, 220, "#5a3020", 14) + rect(790, 450, 60, 220, "#5a3020", 14) + rect(540, 590, 310, 70, "#5a3020", 18)
    b += shadow(740, 700, 220, .4)
    b += g(mn(coat="#32508a", trousers="#2a2630", hair="#cfcbc4", style="short", sit=True, wide=1.15, shirt="#9a6aa8",
              arm=[(20, 60), (60, 94)], arm2=[(10, 60), (40, 90)]), 700, 690, 1.15)
    # lilac scarf and book
    b += g(path("M-14 -220 Q10 -190 34 -218 L28 -200 Q8 -176 -10 -200 Z", "#9a6aa8"), 700, 690, 1.15)
    b += g(rect(10, -140, 70, 22, "#4a2418", 3) + rect(10, -146, 70, 6, "#d9cdb0") + rect(30, -126, 30, 6, "#c79a4a"), 700, 690, 1.15)
    # grey cat on the shoulder
    b += g(ell(-26, -222, 30, 16, "#8a8a92") + circ(-52, -234, 14, "#8a8a92") + path("M-60 -246 L-58 -262 L-48 -248 Z M-50 -248 L-42 -260 L-40 -244 Z", "#8a8a92") + path("M-2 -218 C10 -214 14 -190 6 -176", "none", "#8a8a92", 8) + circ(-56, -235, 2, INK), 700, 690, 1.15)
    b += lamp(1000, 700, .9, "#c8603c")
    b += rect(930, 690, 160, 16, "#3a261c") + rect(940, 700, 14, 140, "#3a261c") + rect(1066, 700, 14, 140, "#3a261c")
    b += glow(1010, 560, 420, "#ffc873", .25)
    return b


def pic_mitya_tea():
    b = wall("#7a5a42", "#6a4a34", "#3a251c", 650)
    b += rect(70, 150, 150, 200, "#2a1a14", 6) + rect(82, 162, 126, 176, "#c8a860") + rect(110, 180, 70, 130, "#a04a3a") + circ(145, 220, 22, "#e8c890")
    b += rug(800, 790, 600)
    # open door at right with light behind and Mitya in it
    b += rect(1290, 160, 190, 500, "#2a1a14") + rect(1304, 174, 162, 486, "#e8a85a") + glow(1385, 420, 220, "#ffc873", .35)
    b += g(mn(coat="#5a4a6a", trousers="#2a2630", hair="#2a1a14", style="short", tall=1.05, arm=[(10, 50), (6, 100)], arm2=[(-4, 54), (-8, 104)]), 1385, 668, 1.08)
        # table with samovar, cups, lamp
    b += table(760, 520, 520, 190, "#f0e8d2") + samovar(640, 520, 1.0) + cup(780, 516) + cup(850, 520) + lamp(940, 520, .8, "#c8603c") + plate(720, 536, "#b8602c", .7)
    b += glow(850, 440, 520, "#ffc873", .3)
    # Ovsyannikov at left in his chair, Tatyana at the table, the narrator across
    b += rect(250, 400, 190, 250, "#6a3a24", 18) + rect(236, 520, 40, 130, "#5a3020", 12) + rect(414, 520, 40, 130, "#5a3020", 12)
    b += g(mn(coat="#32508a", trousers="#2a2630", hair="#cfcbc4", style="short", sit=True, wide=1.1, shirt="#9a6aa8", arm=[(20, 60), (70, 86)]), 350, 680, 1.12)
    b += g(woman(0, 0, 1, 1, "#7a8a5a", "#c9a46a", "bun", sit=True, seat="#5a3a24", arm=[(20, 56), (70, 70)]), 600, 690, 1.0, -1) if False else ""
    b += g(woman(0, 0, 1, 1, "#7a8a5a", "#c9a46a", "scarf", sit=True, seat="#5a3a24", arm=[(18, 54), (62, 74)]), 540, 700, 1.0)
    b += sportsman(1080, 700, 1.0, -1, sit=True, held=False)
    b += shadow(900, 800, 360, .3)
    return b


def pic_lezhen_frost():
    b = sky("#c7b0b4", "#e8b690", "#f4d6a0", 560)
    b += sun(1180, 410, 48, "#fff0c0", "#ffc873", .5)
    b += hill(470, "#c9bccc", 3, 22) + hill(520, "#b7aabc", 5, 18)
    for i, x in enumerate((140, 330, 1480, 1560)):
        b += tree(x, 570, 220, "#3a2a28", ("#8a7a80", "#9a8a90", "#7a6a72"), seed=i + 3)
    b += rect(0, 560, W, 340, "#eef0f6") + vgrad(0, 560, W, 340, "#e8ecf6", "#c9d2e6") + "".join(ell(x, y, 220, 12, "#fff", op(".7")) for x, y in ((300, 640), (900, 820), (1400, 700)))
    # frozen pond with a dark hole
    b += ell(980, 700, 520, 110, "#b9cde0") + ell(980, 704, 480, 90, "#a7bfd6") + ell(900, 712, 100, 26, "#2a3a56") + ell(900, 708, 110, 28, "#d9e6f2", 'fill-opacity="0"')
    b += reeds(4, 640, 700, 18, 520, 620, ("#8a7a4a", "#9a8a58"), (40, 90)) + reeds(5, 690, 760, 18, 1380, 1480, ("#8a7a4a", "#9a8a58"), (40, 90))
    # peasants in sheepskins around the hole, the Frenchman kneeling in a green waistcoat with pink ribbons
    sk = ("#a08060", "#6a4a34", "#8a6a4a", "#c8b290")
    b += shadow(900, 760, 90, .25)
    b += g(path("M-26 -26 C-30 -60 -22 -90 0 -96 C20 -90 28 -60 24 -26 Z", "#6a9a5a") + path("M-18 -70 L0 -50 L18 -70", "none", "#e08aa4", 4) + path("M-22 -26 L-30 0 M22 -26 L30 0", "none", "#c8b090", 12) + head(0, -120, "#2a1a14", "short", ("#2a1a14", 20)) + path("M-20 -80 L-40 -130 M20 -80 L40 -130", "none", "#6a9a5a", 11) + circ(-42, -134, 7, SKIN) + circ(42, -134, 7, SKIN), 900, 750, .95)
    b += peasant(760, 770, 1.0, 1, sk[0], sk[1], beard=("#6a4a30", 46), hat="#4a3a2c", arm=[(30, 40), (60, 70)]) + peasant(1050, 780, 1.0, -1, sk[2], sk[1], beard=("#a89a8a", 50), hat="#3a2a28", arm=[(30, 40), (56, 66)])
    b += peasant(960, 810, 1.05, -1, sk[3], sk[1], hat="#5a4a3a") + peasant(830, 820, 1.05, 1, sk[0], "#4a3a30", beard=("#3a2a1c", 38))
    # sleigh with a landowner in a wolf-fur coat, driver Filka, a bay horse
    b += g(path("M-120 -24 L130 -24 Q160 -30 150 -60 L-100 -60 Z", "#6a3a2a") + path("M-130 -4 Q-160 0 -150 -26 M130 -4 Q170 0 160 -30", "none", "#2a1a14", 8) + line(-130, -4, 140, -4, "#2a1a14", 8) + path("M-90 -60 L-60 -150 L60 -150 L70 -60 Z", "#8a6a3a"), 300, 760, 1.0)
    b += g(mn(coat="#7a7068", trousers="#3a3030", hair="#3a2a20", style="short", sit=True, wide=1.4, moust="#3a2a20"), 300, 760, .8)
    b += g(mn(coat="#5a4a40", trousers="#3a3030", hair="#6a4a30", style="short", sit=True, beard=("#6a4a30", 40)), 400, 760, .62)
    b += horse(560, 770, .78, -1, "#6a3c24")
    b += line(430, 710, 520, 710, "#2a1a14", 3)
    b += tufts(8, 560, 600, 24, "#b7bfd0")
    return b


# ================================================================ VII Lgov
def pic_lgov_village():
    b = sky("#8fb0cc", "#cfdcdc", "#f2e4bc", 560)
    b += cloud(300, 150, 1.0, "#fbf3e4") + cloud(1180, 110, 1.3) + cloud(760, 230, .7, "#f6ecd8", .8)
    b += hill(480, "#a9b88c", 11, 20) + hill(520, "#93a874", 12, 16)
    # steppe village on a rise: izbas, the old one-domed church, two mills on the marshy river
    b += church(740, 560, 1.15)
    for i, (x, y, s) in enumerate(((560, 580, .62), (940, 590, .68), (400, 600, .5), (1090, 602, .55), (1240, 596, .6), (230, 610, .46))):
        b += izba(x, y, s, 1 if i % 2 else -1, "#7a5a3c" if i % 3 else "#8a6a48", "#b99a56" if i % 2 else "#a88a48")
    b += rect(0, 590, W, 310, "#a8b05e") + vgrad(0, 590, W, 310, "#b4b86a", "#7a8c4a")
    b += hay_strips(3, 620, 880, 14, ("#c9b462", "#9aa456"))
    # the marshy river with two mills
    b += path("M-40 640 C300 620 500 700 880 690 C1200 680 1380 740 1700 700 L1700 780 C1360 800 1180 760 880 780 C500 790 300 720 -40 720 Z", "#7aa0b0") + path("M-40 650 C300 632 500 706 880 698 C1200 690 1380 748 1700 710", "none", "#c9dce2", 3, op(".6"))
    b += mill(300, 650, .62, 1) + mill(1360, 730, .72, -1)
    b += reeds(6, 690, 780, 40, 400, 1250, ("#7a8a44", "#6a7a38"), (30, 70))
    b += birch(120, 700, 260, 2) + birch(1500, 760, 300, 4) + birch(1550, 740, 220, 5)
    # a dusty road in front with the sportsman, Yermolai and the dogs
    b += path("M0 840 C400 800 900 820 1600 790 L1600 900 L0 900 Z", "#c9aa72") + tufts(9, 820, 890, 26, "#7a8a44")
    b += shadow(660, 872, 80, .3) + shadow(820, 876, 70, .3)
    b += sportsman(660, 870, .56, 1) + yermolai(820, 876, .54, 1) + dog(560, 880, .5, 1) + dog(930, 884, .46, -1, "#b8704a")
    return b


def pic_sunk_boat():
    b = sky("#6a6a9a", "#d98a7a", "#f4c27a", 520)
    b += sun(260, 380, 60, "#fff0c0", "#ffc873", .6) + cloud(1100, 150, 1.0, "#e8a898", .8) + cloud(520, 220, .8, "#d99aa0", .7)
    # far bank with the church and a few lights
    b += hill(430, "#6a5a6a", 7, 10) + church(1360, 460, .5) + izba(1140, 460, .3, 1, "#4a3a3a", "#5a4a3a", lit=True) + izba(1230, 466, .3, -1, "#4a3a3a", "#5a4a3a", lit=True)
    # the pond
    b += vgrad(0, 440, W, 460, "#c98a82", "#5a6a8a", "#2e3e58") + "".join(ell(x, y, w, 4, "#f6d9a0", op(".45")) for x, y, w in ((300, 500, 200), (260, 530, 150), (700, 600, 220), (1100, 680, 260)))
    b += reeds(14, 560, 640, 60, 0, 640, ("#5a6a38", "#6a7a40"), (90, 190)) + reeds(15, 570, 640, 50, 1000, 1600, ("#5a6a38", "#6a7a40"), (90, 190))
    b += reeds(16, 800, 900, 26, 0, 330, ("#4a5a30", "#586a38"), (150, 280)) + reeds(17, 810, 900, 20, 1300, 1600, ("#4a5a30", "#586a38"), (150, 280))
    # lily pads
    r = R(20)
    for _ in range(26):
        b += ell(r.uniform(80, 1500), r.uniform(700, 880), r.uniform(16, 26), 5, "#4a6a3a", op(".85"))
    # the sinking dugout, almost awash
    b += path("M520 720 C640 756 1040 756 1160 720 L1130 740 C1020 782 660 782 550 740 Z", "#4a3220") + path("M520 720 L1160 720", "none", "#2a1a10", 6)
    b += g(path("M-30 -8 L40 -8", "none", "#6a4a30", 8), 840, 724)
    # four men standing chest-deep: Vladimir (kerchief round his head), the narrator, Suchok with a pole, Yermolai far off wading away
    def deep(x, wl, **kw):
        return g(mn(**kw), x, wl + 126, .64)
    b += deep(660, 760, coat="#7a5a8a", trousers="#2a2630", hair="#3a2a20", style="short", moust="#3a2a20", arm=[(10, 50), (30, 10)], arm2=[(0, 50), (-6, 14)])
    b += g(path("M-30 -352 C-30 -326 36 -326 40 -352 L38 -332 C20 -320 -22 -320 -30 -332 Z", "#e8e3d6") + circ(0, -334, 4, "#e8e3d6"), 660, 886, .64)
    b += g(mn(coat="#4e6a3e", trousers="#5a4a3a", hair="#6a4a30", style="short", moust="#6a4a30", arm=[(30, 40), (60, 20)]) + path("M-18 -330 C-12 -352 28 -352 32 -330 Z", "#3c4a34") + line(60, -240, 74, -420, "#2a2a30", 7) + line(40, -250, 66, -330, "#3a2a1c", 7), 880, 886, .64)
    b += g(mn(coat="#8a8a82", trousers="#5a4a3a", hair="#5a4a3a", style="short", wide=.8, arm=[(20, 60), (50, 70)], arm2=[(30, 50), (60, 40)]) + line(60, -230, 100, -600, "#6a4a30", 7), 1060, 886, .64)
    b += g(mn(coat="#7a5a3c", trousers="#4a4036", hair="#4a3624", style="short", beard=("#8a4a2a", 40), arm=[(30, 40), (60, 20)]) + line(60, -240, 74, -400, "#6a4a30", 7), 1380, 790, .4, -1)
    # the water over their legs, with ripples; ducks tied and floating
    b += rect(560, 760, 560, 150, "#3a4c68", 0, op(".62")) + rect(1300, 700, 200, 90, "#3a4c68", 0, op(".6")) if False else ""
    b += path("M560 760 Q760 748 960 760 T1140 760 L1140 900 L560 900 Z", "#34486a", None, 0, op(".9")) + path("M1300 700 Q1380 692 1460 700 L1460 800 L1300 800 Z", "#34486a", None, 0, op(".9"))
    b += "".join(path(f"M{x} {y} q18 -6 36 0 q18 6 36 0", "none", "#d9c4a0", 2, op(".5")) for x, y in ((560, 770), (700, 790), (900, 780), (1020, 790)))
    for dx in (680, 720, 760):
        b += g(ell(0, 0, 18, 9, "#6a5a48") + circ(18, -6, 6, "#2e4a3a"), dx, 880)
    b += line(690, 880, 780, 882, "#4a3a2a", 2)
    return b


# ================================================================ VIII Bezhin Meadow
def pic_july_day():
    b = sky("#b6c2e0", "#f0cba8", "#fbe6b0", 560)
    b += sun(900, 420, 44, "#fff3c8", "#ffd9a0", .6)
    # long narrow cloud with a lilac haze
    b += g(ell(0, 0, 340, 22, "#d9b0c6") + ell(10, -10, 300, 14, "#f6d6c0") + ell(-40, -18, 220, 8, "#fff0d0"), 800, 330, 1.2, 1, op(".92")) + cloud(1300, 190, .7, "#fbe8e0", .7) + cloud(240, 130, .6, "#f6e2e6", .6)
    b += hill(440, "#b0b4c8", 4, 20) + hill(500, "#8f9db0", 6, 18) + hill(560, "#7a9070", 8, 16)
    # woods at the edge
    for i, x in enumerate(range(80, 1560, 90)):
        b += tree(x + (i % 3) * 10, 585 + (i % 4) * 8, 150 + (i * 37) % 70, "#2e2018", ("#4a6a40", "#58783e", "#3e5c36"), seed=i + 30)
    b += rect(0, 590, W, 310, "#8aa05a") + vgrad(0, 590, W, 310, "#9aae62", "#6a8a48")
    b += hay_strips(5, 610, 880, 16, ("#b8b868", "#7a9a52", "#c4b068"))
    # field track; the narrator walking home with Diana the setter at evening
    b += path("M300 900 C500 800 800 740 1100 700 C1240 684 1360 676 1480 676 L1480 690 C1360 692 1260 702 1140 722 C860 770 620 850 480 900 Z", "#c9aa72")
    b += shadow(720, 826, 120, .25) + shadow(860, 810, 70, .25)
    b += sportsman(720, 832, .7, 1) + dog(860, 818, .62, 1)
    b += birch(150, 800, 340, 40) + birch(230, 830, 300, 41) + birch(1450, 820, 330, 42)
    b += tufts(12, 780, 890, 30, "#5a7a3c")
    return b


def pic_boys_fire():
    b = vgrad(0, 0, W, 520, "#080c22", "#14204a", "#2a3a62") + stars(31, 150, 430)
    b += hill(470, "#1a2a3c", 3, 20) + hill(520, "#142030", 5, 16)
    # the unseen river glimmers; horses of the herd graze at the edge of the light
    b += rect(0, 540, W, 360, "#0e1a1e") + vgrad(0, 530, W, 370, "#1a2a2c", "#0c1416")
    b += path("M0 600 C400 580 900 610 1600 590 L1600 640 C900 660 400 630 0 650 Z", "#2c4666", None, 0, op(".7")) + "".join(line(x, y, x + 60, y, "#6a8aa8", 2, op(".5")) for x, y in ((180, 618), (620, 626), (1180, 622)))
    b += ground_horse_sil(180, 700, .8, 1, "#161826") + ground_horse_sil(420, 680, .66, -1, "#1a1c2a") + ground_horse_sil(1330, 690, .72, -1, "#161826") + ground_horse_sil(1520, 720, .84, 1, "#1a1c2a")
    b += g(ground_horse_sil(0, 0, 1, 1, "#161826", graze=False), 1130, 660, .62)
    b += shadow(800, 842, 520, .5)
    # bushes
    for x, y, s in ((90, 800, 1.0), (1500, 820, 1.1), (1180, 760, .7)):
        b += ell(x, y - 30 * s, 70 * s, 40 * s, "#1c2a24") + ell(x + 40 * s, y - 20 * s, 50 * s, 30 * s, "#22322a")
    # the fire and the five boys
    b += glow(800, 700, 640, "#ff9a3c", .32)
    b += campfire(800, 800, 1.0)
    # boy lying on an elbow (Fedya), Pavlusha kneeling at the pot, Ilyusha sitting squinting, Kostya head bowed, Vanya under the mat
    b += lie_boy(560, 830, 1.15, 1, "#6a8ab0", "#e2c070")
    b += sit_boy(900, 830, 1.35, -1, "#b4543e", "#4a3220", "kneel")
    b += g(path("M-4 -60 L-4 -30 M6 -60 L6 -30", "none", "#4a3a2c", 4) + path("M-26 -28 L30 -28 L22 4 L-18 4 Z", "#2a2420") + ell(2, -28, 28, 7, "#4a4440"), 818, 786, .9)
    b += sit_boy(1090, 830, 1.35, -1, "#7a8a5a", "#5a4430", "sit", pants="#4a3c30")
    b += sit_boy(1250, 836, 1.25, -1, "#9a5a5a", "#8a6a44", "bow", vest="#6a4a3a")
    b += mat_boy(480, 862, 1.1, 1)
    # two big hounds beside the fire
    b += dog(1010, 850, .66, -1, "#8a7a6a", "#d8cfc0", lie=True) + dog(660, 860, .6, 1, "#7a6a5a", "#cfc6b6", lie=True)
    # the narrator lying under a bush at the edge, with his gun and Diana
    b += g(path("M-90 -4 C-60 -30 40 -30 80 -6 L80 4 L-90 4 Z", "#3c4a34") + circ(96, -16, 17, SKIN) + path("M82 -26 C88 -42 112 -40 116 -24 Z", "#3c4a34") + line(-110, 6, 40, -24, "#3a2a1c", 5), 110, 858, .72)
    b += dog(240, 866, .55, 1, "#b8904a", "#e8e0d0", lie=True)
    # rising sparks
    r = R(32)
    for _ in range(26):
        b += circ(800 + r.uniform(-90, 90), 640 - r.uniform(0, 320), r.uniform(1.6, 3.4), "#ffb040", op(f"{r.uniform(.4, 1):.2f}"))
    b += glow(800, 690, 330, "#ff9a3c", .2)
    return b


def pic_bezhin_dawn():
    b = sky("#8a9ac0", "#e0b0a8", "#f6d49a", 560)
    b += glow(900, 520, 420, "#ffd9a0", .5) + "".join(circ(x, y, r, "#fff6dc", op(".7")) for x, y, r in ((200, 90, 2.6), (480, 150, 2), (1240, 70, 2.4), (1440, 190, 1.8)))
    b += cloud(1220, 250, .8, "#f6d6c4", .6) + cloud(330, 280, .7, "#eec8c4", .5)
    b += hill(450, "#8c8ca8", 4, 22) + hill(500, "#7a8a98", 6, 16)
    b += rect(0, 560, W, 340, "#8aa08a") + vgrad(0, 540, W, 360, "#a8bcae", "#6a8a6a", "#4a6a50")
    # smoking river and mist
    b += path("M-40 600 C300 584 700 616 1100 600 C1400 590 1560 604 1700 596 L1700 700 C1400 712 1100 706 700 722 C300 730 100 716 -40 724 Z", "#a6bcd0") + path("M0 640 C400 628 800 660 1600 636", "none", "#e8f0f6", 4, op(".6"))
    b += "".join(ell(x, y, w, 14, "#f6f0ec", op(".55")) for x, y, w in ((300, 590, 380), (900, 604, 460), (1380, 596, 330), (640, 700, 400), (1200, 690, 360)))
    # a flicker of pink light along the ridge
    b += ell(900, 540, 700, 22, "#f6b4a0", op(".4"))
    # the herd in the mist
    b += ground_horse_sil(1180, 650, .5, -1, "#6a6a82") + ground_horse_sil(1330, 656, .46, 1, "#767690") + ground_horse_sil(1000, 640, .44, -1, "#6a6a82") + ground_horse_sil(1460, 660, .52, -1, "#6a6a82")
    # the sleeping boys by the dying embers and a thin smoke
    b += ell(420, 836, 120, 20, "#241a16") + path("M420 830 C380 780 460 740 410 690 C380 650 440 620 420 580", "none", "#8a8a96", 12, op(".45")) + glow(420, 826, 90, "#ff9a3c", .5) + ell(420, 832, 28, 8, "#f06a2a")
    b += lie_boy(300, 868, 1.0, 1, "#6a8ab0", "#e2c070", False) + mat_boy(560, 874, .95, -1) + sit_boy(500, 840, 1.1, -1, "#b4543e", "#4a3220", "knees") + sit_boy(340, 846, 1.05, 1, "#7a8a5a", "#5a4430", "knees")
    b += dog(640, 880, .5, -1, "#8a7a6a", "#d8cfc0", lie=True)
    # the narrator going away along the river with Diana, and one of the boys raising his head
    b += path("M900 900 C1000 820 1100 760 1300 730 L1320 744 C1140 780 1040 840 980 900 Z", "#c9aa72") if False else ""
    b += shadow(1000, 842, 70, .2) + sportsman(1000, 842, .62, -1) + dog(880, 850, .5, -1, "#b8904a", "#e8e0d0")
    b += reeds(41, 700, 760, 30, 700, 1500, ("#6a7a4a", "#7a8a52"), (30, 70)) + birch(1500, 780, 300, 52) + birch(1560, 800, 260, 53)
    b += tufts(33, 790, 890, 28, "#5a7a4c")
    return b


# ================================================================ IX Kasyan
def pic_funeral_road():
    b = sky("#b7b9b0", "#cfcab8", "#e0d8bc", 560)
    b += cloud(300, 180, 1.4, "#e6e1d2", .85) + cloud(900, 120, 1.7, "#dcd6c4", .8) + cloud(1380, 220, 1.2, "#e6e1d2", .8)
    b += hill(470, "#b9b78a", 9, 18) + hill(520, "#a8a870", 10, 14)
    for i, x in enumerate(range(0, 1700, 110)):
        b += tree(x, 540 + (i % 3) * 8, 130 + (i * 53) % 60, "#3a2e22", ("#7a8a4a", "#8a9a50", "#6a7a40"), seed=i + 60)
    b += rect(0, 560, W, 340, "#c4b46a") + vgrad(0, 560, W, 340, "#cfc07a", "#a89a5a")
    b += hay_strips(8, 580, 700, 10, ("#d4c47a", "#b8a85a"))
    # dusty road coming from the right to the left, the cart with its broken axle at the left
    b += path("M1600 560 C1200 640 900 700 480 790 C300 830 120 860 -40 900 L400 900 C700 840 1100 780 1600 640 Z", "#d9c590")
    b += path("M-40 790 C300 770 700 760 1100 772 C1400 780 1600 780 1700 790 L1700 900 L-40 900 Z", "#d4c088") if False else ""
    b += "".join(ell(x, y, w, 6, "#e8d8aa", op(".5")) for x, y, w in ((300, 840, 160), (700, 800, 140), (1100, 740, 120)))
    # the funeral: the priest on a cart, deacon, four bareheaded men with the coffin under white cloth, two women
    def cart(x, y, s, flip=1, wheel_off=False):
        t = ""
        for wx in (-60, 70):
            t += circ(wx, -34, 34, "none", 'stroke="#3a281c" stroke-width="7"') + circ(wx, -34, 5, "#3a281c") + "".join(line(wx, -34, wx + 34 * math.cos(a * math.pi / 3), -34 + 34 * math.sin(a * math.pi / 3), "#3a281c", 3) for a in range(6))
        t += path("M-100 -64 L110 -64 L100 -96 L-96 -96 Z", "#8a6a44") + line(110, -80, 190, -60, "#3a281c", 6)
        return g(t, x, y, s, flip)
    b += cart(640, 760, .9, 1) + horse(900, 770, .62, 1, "#7a5a3a")
    b += g(mn(coat="#2a2630", trousers="#2a2630", hair="#cfcbc4", style="long", beard=("#cfcbc4", 70), sit=True, wide=1.0) + path("M-22 -330 C-20 -380 40 -380 38 -330 Z", "#2a2630"), 660, 690, .6)
    b += g(mn(coat="#6a5a4a", trousers="#3a3030", hair="#4a3624", style="short", sit=True, beard=("#4a3624", 40)), 720, 690, .54)
    # the coffin bearers
    for k, xx in enumerate((1000, 1070, 1140, 1210)):
        b += shadow(xx, 790 + k * 6, 40, .25)
    b += g(path("M-110 -250 L110 -250 L100 -214 L-100 -214 Z", "#f0ece2") + path("M-110 -250 L-96 -262 L96 -262 L110 -250 Z", "#e2ddd0") + line(0, -262, 0, -222, "#8a6a30", 3) + line(-10, -246, 10, -246, "#8a6a30", 3), 1105, 940, .9)
    for xx, yy in ((1000, 800), (1060, 806), (1130, 806), (1200, 800)):
        b += g(mn(coat="#9a8a74", trousers="#5a4a3c", hair="#6a4a30", style="short", beard=("#6a4a30", 40), arm=[(8, 50), (30, 24)], arm2=[(4, 50), (24, 22)]), xx, yy, .5)
    b += g(woman(0, 0, 1, 1, "#4a3a3a", "#cfcbc4", "scarf", arm=[(14, 50), (32, 40)]), 1330, 780, .5) + g(woman(0, 0, 1, 1, "#5a6a8a", "#8a6a44", "scarf", arm=[(10, 40), (34, 24)]), 1400, 770, .46)
    # the broken tarantass-cart in the foreground with the right wheel collapsed, the coachman and the loose trace horse
    b += g(path("M-110 -80 L110 -80 L100 -120 L-100 -120 Z", "#7a5a3c") + rect(-120, -126, 240, 10, "#4a3220") + circ(-70, -44, 44, "none", 'stroke="#3a281c" stroke-width="8"') + "".join(line(-70, -44, -70 + 44 * math.cos(a * math.pi / 4), -44 + 44 * math.sin(a * math.pi / 4), "#3a281c", 4) for a in range(8)) + path("M60 -76 L130 -10 L90 6 L40 -60 Z", "#3a281c") + path("M70 -10 C110 -20 140 -10 150 8 L60 10 Z", "#5a4026") + circ(100, -10, 40, "none", 'stroke="#3a281c" stroke-width="8"', ) if False else "")
    b += g(path("M-120 -90 L120 -90 L110 -128 L-110 -128 Z", "#7a5a3c") + rect(-130, -134, 260, 10, "#4a3220") + circ(-70, -44, 44, "none", 'stroke="#3a281c" stroke-width="8"') + "".join(line(-70, -44, -70 + 44 * math.cos(a * math.pi / 4), -44 + 44 * math.sin(a * math.pi / 4), "#3a281c", 4) for a in range(8)) + circ(-70, -44, 6, "#3a281c")
          + path("M60 -90 L64 -14 L130 4", "none", "#3a281c", 8) + path("M30 -20 C60 -50 140 -50 150 -4 L120 8", "none", "#3a281c", 8) + line(-130, -110, -220, -86, "#3a281c", 7), 280, 830, 1.05)
    b += shadow(300, 836, 190, .3)
    b += horse(120, 820, .68, 1, "#5a3a26") + g(mn(coat="#7a6a58", trousers="#4a4036", hair="#5a4430", style="short", beard=("#5a4430", 36), moust="#5a4430", arm=[(14, 50), (50, 20)]), 460, 826, .72)
    b += g(path("M-14 -318 C-14 -340 36 -340 34 -316 Z", "#3a3028"), 460, 826, .72)
    b += tufts(14, 840, 890, 18, "#8a8a4a")
    return b


def pic_kasyan_yard():
    b = sky("#7fa6d0", "#c4d6e4", "#efe6c8", 480)
    b += cloud(1250, 140, .9) + cloud(260, 100, .7, "#fbf3e4", .8)
    b += hill(430, "#9ab079", 5, 14)
    # a few crooked huts of the outlying hamlet and the bare ground of the yard in strong sun
    b += izba(300, 520, .9, 1, "#8a6a44", "#c9aa66", tilt=-3) + izba(1280, 500, .8, -1, "#7a5a3c", "#b8985a", tilt=3) + izba(1520, 520, .5, 1, "#8a6a44", "#c9aa66", tilt=4)
    b += rect(0, 520, W, 380, "#cdb870") + vgrad(0, 520, W, 380, "#d6c27a", "#b09a56")
    b += ell(800, 780, 520, 90, "#dccb86", op(".6")) + tufts(15, 560, 640, 22, "#8a9a50")
    # a wattle fence, a pole with a starling house
    b += "".join(line(x, 590, x, 640, "#6a4a30", 5) for x in range(40, 560, 24)) + path("M40 604 Q300 590 560 604 M40 626 Q300 612 560 626", "none", "#8a6a44", 5)
    b += line(1020, 640, 1020, 360, "#4a3220", 12) + rect(996, 310, 50, 58, "#6a4a30", 4) + circ(1021, 340, 9, "#1c1418") + path("M990 312 L1021 286 L1052 312 Z", "#4a3220")
    b += path("M1060 330 q10 -8 20 0 q-10 -2 -20 0 M1090 300 q10 -8 20 0", "none", "#1c1418", 3)
    # a straw-roofed lean-to with the thin red-bay horse in a ragged harness, sunlight spotting it through the holes
    b += rect(1160, 520, 12, 190, "#4a3220") + rect(1480, 520, 12, 190, "#4a3220") + path("M1120 520 L1260 450 L1520 450 L1530 530 Z", "#b89a56") + path("M1150 524 Q1330 540 1520 530 L1520 548 L1150 548 Z", "#8a7038")
    b += "".join(circ(1200 + k * 60, 580 + (k % 2) * 30, 14, "#fff0b0", op(".25")) for k in range(5))
    b += horse(1340, 720, .72, -1, "#a45a3a") + "".join(circ(1260 + k * 30, 600 + (k * 17) % 60, 7, "#ffe9a0", op(".55")) for k in range(8))
    b += path("M1250 540 L1260 640 M1290 540 L1300 640", "none", "#3a2a1c", 3)
    b += g(path("M-90 -4 L90 -4 L100 -50 L-80 -50 Z", "#6a4a30") + circ(-50, -4, 22, "none", 'stroke="#3a281c" stroke-width="6"') + circ(60, -4, 22, "none", 'stroke="#3a281c" stroke-width="6"') + line(90, -30, 190, 0, "#3a281c", 5), 880, 600, .7)
    # Kasyan the dwarf asleep face down in the glare, his head under a dark coat; the narrator comes up with gun and dog
    b += shadow(520, 790, 80, .3)
    b += g(ell(0, -18, 62, 20, "#5a4a42") + ell(0, -26, 58, 14, "#6a5a4e") + path("M-42 -10 L-74 -4 L-76 -14 Z", "#4a3a2c") + ell(-76, -8, 9, 6, "#a8886a") + ell(54, -22, 22, 18, "#2a1c1c") + path("M60 -6 L96 -2 L98 -10 L66 -14 Z", "#6a5a4e"), 520, 786, 1.05)
    b += sportsman(260, 830, .86, 1) + dog(150, 842, .74, 1) + shadow(260, 834, 60, .3)
    b += tufts(16, 840, 890, 20, "#9a9a58")
    return b


def pic_annushka_glade():
    b = sky("#78a8d8", "#b8d6ec", "#e8f0dc", 480)
    b += cloud(1250, 130, .9, "#fbf3e4", .85) + cloud(300, 90, .6, "#fbf3e4", .75)
    # a felled aspen clearing, a dark wood behind
    for i, x in enumerate(range(-20, 1700, 70)):
        b += tree(x, 500 + (i % 3) * 8, 160 + (i * 41) % 90, "#2e2018", ("#3f6a3c", "#4e7a44", "#33583a"), seed=i + 80)
    b += rect(0, 500, W, 400, "#7aa04e") + vgrad(0, 500, W, 400, "#8aae56", "#5a8a40", "#4a7436")
    # felled aspen trunks with pale chips, sunlight patches
    for x, y, w, ang in ((300, 660, 280, -4), (1180, 640, 300, 5), (880, 800, 340, -2)):
        b += f'<g transform="rotate({ang} {x} {y})">' + rect(x - w / 2, y - 18, w, 30, "#d9cdb0", 8) + ell(x - w / 2, y - 3, 10, 15, "#efe3c4") + ell(x + w / 2, y - 3, 10, 15, "#efe3c4") + "".join(line(x - w / 2 + 20 + k * 40, y - 12, x - w / 2 + 28 + k * 40, y + 6, "#8a7a68", 3) for k in range(int(w // 40))) + '</g>'
    b += "".join(ell(x, y, w, 8, "#fff0b8", op(".45")) for x, y, w in ((440, 750, 180), (1020, 700, 220), (700, 640, 160), (1300, 830, 200)))
    # a hazel bush and a young maple over Kasyan's log
    b += ell(180, 700, 130, 80, "#3e6a38") + ell(260, 650, 100, 70, "#4e7a44") + g(path("M0 0 L10 -300", "none", "#5a4a38", 12) + "".join(ell(r_x, r_y, 70, 40, "#5a8a48") for r_x, r_y in ((0, -300), (-50, -250), (60, -240), (10, -200))), 330, 700, 1.3)
    # Kasyan on a thick birch trunk-end: a small dwarf, big curly head, dark coat
    b += g(rect(-110, -110, 220, 56, "#e6dcc4", 10) + ell(-110, -82, 14, 28, "#efe6cc"), 760, 830, 1.0)
    b += g(path("M-18 -2 L-24 -50 L40 -50 L36 -2 Z", "#2a2420") + ell(-6, -60, 26, 26, "#2a1a14") + ell(0, -52, 14, 17, "#c08a68") if False else "", 760, 830)
    b += g(mn(coat="#3a3028", trousers="#5a4a3c", hair="#1a1214", style="short", sit=True, wide=.8, tall=.8, arm=[(10, 40), (14, 70)], arm2=[(-10, 40), (-6, 70)]), 740, 826, .6)
    b += g(ell(0, -178, 36, 28, "#14100e") + ell(0, -150, 14, 18, "#c08a68"), 740, 820, .78) if False else ""
    # Annushka: 13-14, small, blue sarafan, checked kerchief, wicker basket of mushrooms
    b += g(woman(0, 0, 1, 1, "#4a6aa0", "#cfa860", "scarf", arm=[(20, 50), (46, 56)], arm2=[(-6, 56), (-16, 98)], collar="#e8e0cc"), 1020, 830, .56, -1)
    b += g(path("M-30 -44 C-30 -14 30 -14 30 -44 Z", "#a87a40") + ell(0, -44, 30, 8, "#6a8a44") + circ(-10, -54, 10, "#e8d4a8") + circ(10, -52, 11, "#c47a3a") + circ(0, -58, 9, "#efe0b8"), 942, 790, .9)
    b += path("M936 784 L946 760", "none", "#a87a40", 5) if False else ""
    # the narrator lying on his back under the hazel with his dog, hat over his face
    b += g(ell(0, -18, 70, 22, "#4e6a3e") + path("M60 -10 L110 -6 L112 -18 L66 -22 Z", "#5a4a3a") + circ(-76, -26, 18, SKIN) + path("M-96 -30 C-92 -50 -60 -50 -56 -30 Z", "#3c4a34") + line(-140, -4, 30, -38, "#3a2a1c", 5), 260, 840, .9)
    b += dog(160, 872, .52, 1, "#d9ad6a", "#f4efe2", lie=True)
    b += tufts(17, 800, 890, 24, "#4e7a3a") + "".join(ell(x, y, 5, 3, c) for x, y, c in ((600, 880, "#e8d44a"), (1400, 860, "#e8d44a"), (80, 800, "#e8e4e8"), (1500, 800, "#e8e4e8"), (700, 700, "#d86a8a")))
    return b


ITEMS = [
 dict(name="s06_ovsyannikov_chair", fn=pic_ovs_chair, part="VI", para=1, alt="Old Ovsyannikov in a blue coat and lilac scarf sits in a big leather armchair with a church book on his knee and a grey cat on his shoulder.",
      focus=[[0.45,0.58],[0.7,0.4],[0.62,0.8]], fx=None, fig=None, art_part=True),
 dict(name="s06_mitya_tea", fn=pic_mitya_tea, part="VI", para=49, alt="Evening tea round the samovar; the tall curly young nephew Mitya stands shyly in the lit doorway while old Ovsyannikov and his wife look on.",
      focus=[[0.45,0.6],[0.85,0.5],[0.22,0.65]], fx=None, fig={"caption": "Mitya at the door", "caption_ru": "Митя в дверях"}, art_part=False),
 dict(name="s06_lezhen_frost", fn=pic_lezhen_frost, part="VI", para=90, alt="On a frozen pond at winter sunset peasants hold a half-frozen French drummer at the ice hole while a landowner's sleigh waits behind.",
      focus=[[0.57,0.82],[0.2,0.82],[0.74,0.45]], fx="snow", fig={"caption": "The Frenchman on the ice", "caption_ru": "Француз на льду"}, art_part=False),
 dict(name="s07_lgov_village", fn=pic_lgov_village, part="VII", para=1, alt="The big steppe village of Lgov with its old one-domed stone church and two mills on a marshy river; the sportsman, Yermolai and the dogs on the road.",
      focus=[[0.46,0.62],[0.4,0.95],[0.82,0.82]], fx=None, art_part=True, fig=None),
 dict(name="s07_sunk_boat", fn=pic_sunk_boat, part="VII", para=108, alt="At sunset on the reedy pond the leaky punt has sunk; the hunters and old Suchok stand chest-deep in the water among the lily pads.",
      focus=[[0.5,0.86],[0.28,0.3],[0.85,0.78]], fx=None, fig={"caption": "The punt goes down", "caption_ru": "Лодка тонет"}, art_part=False),
 dict(name="s08_july_day", fn=pic_july_day, part="VIII", para=1, alt="A fine July evening in the Tula country: soft clouds streaked with lilac, hayfields and a woodland edge, the hunter walking home with his dog.",
      focus=[[0.45,0.55],[0.55,0.3],[0.2,0.8]], fx=None, fig=None, art_part=True),
 dict(name="s08_boys_fire", fn=pic_boys_fire, part="VIII", para=12, alt="Night on Bezhin Meadow: five peasant boys round a crackling fire with the pot of potatoes, two hounds, horses grazing in the dark and the narrator lying aside.",
      focus=[[0.5,0.8],[0.62,0.8],[0.3,0.82]], fx="flicker", fig={"caption": "The boys round the fire", "caption_ru": "Мальчики у костра"}, art_part=False),
 dict(name="s08_bezhin_dawn", fn=pic_bezhin_dawn, part="VIII", para=157, alt="Dawn over the smoking river: the boys sleep round the dying embers, the horse herd stands in mist, and the hunter walks away with his dog.",
      focus=[[0.62,0.75],[0.28,0.9],[0.8,0.42]], fx=None, fig={"caption": "Dawn on the river", "caption_ru": "Рассвет над рекой"}, art_part=False),
 dict(name="s09_funeral_road", fn=pic_funeral_road, part="IX", para=1, alt="On a hot dusty road a burial procession passes the sportsman's cart with its broken axle: priest, bareheaded bearers and two women.",
      focus=[[0.7,0.8],[0.18,0.9],[0.5,0.3]], fx=None, art_part=True, fig=None),
 dict(name="s09_kasyan_yard", fn=pic_kasyan_yard, part="IX", para=37, alt="In a sunny yard of the hamlet Kasyan the dwarf sleeps face down under a coat; a thin horse stands in a lean-to and starlings sit in their box.",
      focus=[[0.33,0.86],[0.82,0.72],[0.65,0.4]], fx=None, fig={"caption": "Kasyan asleep in the yard", "caption_ru": "Касьян спит во дворе"}, art_part=False),
 dict(name="s09_annushka_glade", fn=pic_annushka_glade, part="IX", para=153, alt="In a sunny forest clearing among felled aspens, little Annushka in a blue sarafan shows her basket of mushrooms to old Kasyan.",
      focus=[[0.55,0.92],[0.62,0.92],[0.2,0.88]], fx=None, fig={"caption": "Annushka with mushrooms", "caption_ru": "Аннушка с грибами"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_02.json", "w"), ensure_ascii=False, indent=1)
    print(len(ITEMS), "pictures")

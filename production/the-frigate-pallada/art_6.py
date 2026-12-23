#!/usr/bin/env python3
"""The Frigate Pallada, block 6 (III 1-40: the Atlantic tropics, Porto Praya, the Equator): the illustrations with people (the no-people ones are in art_6h.py)."""
from fp_common import *

try:
    import art_6h as H6
except ImportError:
    H6 = None


def _h(name):
    f = getattr(H6, name, None)
    if f is None:
        def f():
            raise NotImplementedError(name)
    return f


BLACK1, BLACK2 = "#5a3a28", "#4a2e20"


def b6_dark(b):
    """tint() for the people of St Jago (dark skin)."""
    return tint(b, BLACK1, BLACK2)


def b6_islander(x, y, s=1.0, flip=1, kind="m", **k):
    """A man or woman of St Jago: dark skin, bare or light clothes."""
    if kind == "w":
        b = woman(0, 0, 1.0, 1, **{**dict(dress="#c8603c", hair="#14100c", style="bun", wide=1.0), **k})
    else:
        b = man(0, 0, 1.0, 1, **{**dict(coat="#d8d0b8", trousers="#b8a888", hair="#14100c", style="short", wide=.95, shirt="#d8d0b8"), **k})
    return g(b6_dark(b), x, y, s, flip)


def b6_kid(x, y, s=1.0, flip=1, **k):
    """A small naked child of the island (a small figure in skin colour)."""
    b = man(0, 0, 1.0, 1, **{**dict(coat=BLACK1, trousers=BLACK1, shirt=BLACK1, hair="#14100c", style="short", wide=.8, tall=.9), **k})
    return g(b6_dark(b), x, y, s * .52, flip)


def b6_basket(x, y, s=1.0, fruit="#f0902a"):
    b = path("M-34 0 L-40 -30 L40 -30 L34 0 Z", "#a87a40") + path("M-38 -12 L38 -12", "none", "#7a5a30", 3)
    b += "".join(circ(dx, -38 - (abs(dx) < 14) * 9, 13, fruit) + circ(dx - 4, -42 - (abs(dx) < 14) * 9, 4, "#f8c060") for dx in (-24, -4, 18, 34 if False else 30))
    return g(b, x, y, s)


def b6_palm(x, y, h=220, s=1.0, flip=1):
    b = path(f"M-9 0 Q8 {-h*.5:.0f} 0 {-h}", "none", "#6a5238", 15) + circ(0, -h + 6, 15, "#5a4028") + circ(18, -h + 20, 11, "#5a4028")
    for ang in (-170, -135, -100, -70, -40, -8, 20):
        a = math.radians(ang)
        b += path(f"M0 {-h} Q{math.cos(a)*h*.38:.0f} {-h + math.sin(a)*h*.38 - 36:.0f} {math.cos(a)*h*.66:.0f} {-h + math.sin(a)*h*.44 + 46:.0f}", "none", "#3f7a3a", 9)
    return g(b, x, y, s, flip)


def b6_cliffs(y, w0=0, w1=W, cols=("#a8583a", "#b8683f", "#8e4a32", "#c8804a"), seed=3, hmax=300):
    r = R(seed)
    b = ""
    x = w0 - 60
    while x < w1:
        w = r.uniform(120, 260)
        h = r.uniform(hmax * .4, hmax)
        c = r.choice(cols)
        b += path(f"M{x:.0f} {y+40} L{x+w*.1:.0f} {y-h*.6:.0f} L{x+w*.35:.0f} {y-h:.0f} L{x+w*.7:.0f} {y-h*.75:.0f} L{x+w:.0f} {y-h*.3:.0f} L{x+w*1.05:.0f} {y+40} Z", c)
        b += path(f"M{x+w*.35:.0f} {y-h:.0f} L{x+w*.55:.0f} {y-h*.5:.0f} L{x+w*.5:.0f} {y+40} L{x+w*.7:.0f} {y+40} L{x+w*.7:.0f} {y-h*.75:.0f} Z", "#000", e=op(.12))
        x += w * .75
    return b


def b6_boat(x, y, s=1.0, flip=1, people="", hull="#d8d4c8", band="#a8383a", oars=True):
    b = ell(0, 26, 230, 14, "#0a2a4a", op(.28))
    if oars:
        b += line(-60, -46, -150, 30, "#7a5a38", 7) + line(70, -46, 150, 30, "#7a5a38", 7)
    b += people
    b += path("M-210 -48 Q-170 18 -20 26 Q150 24 230 -66 L212 -46 Z", hull) + path("M-210 -48 Q-170 18 -20 26 Q150 24 230 -66 L226 -52 Q130 -30 -20 -22 Q-160 -24 -204 -38 Z", band)
    b += path("M-210 -48 L226 -62", "none", "#7a5a38", 7)
    return g(b, x, y, s, flip)


# ================================================================ 601
def b6_letter_at_night():
    b = cabin(wall_col="#7a5a38", floor="#3a2618", window_sea=False)
    b += rect(0, 0, W, 900, "#0a0a1c", e=op(.35))
    # a round open port at the left: warm night and stars, the sea shimmering
    b += circ(300, 280, 112, "#4a3220") + circ(300, 280, 94, "#14224a") + "".join(circ(300 + dx, 280 + dy, 3, "#f4efe0") for dx, dy in ((-40, -50), (30, -30), (-10, 10), (50, 30), (-50, 40), (10, -62)))
    b += path("M206 300 Q300 280 394 300 L394 374 Q300 390 206 374 Z", "#1d3a6a", e=op(.001)) + ell(300, 330, 90, 8, "#3a5a90", op(.0))
    b += path("M214 296 Q300 276 386 296 A94 94 0 0 1 214 296 Z", "#1c3868") + path("M240 306 q20 -6 40 0 M300 316 q30 -8 60 0", "none", "#8aa8d0", 3, op(.7))
    b += rect(60, 470, 300, 12, "#2e1e12")  # a shelf
    b += "".join(rect(70 + i * 38, 400 + (i % 2) * 6, 30, 70 - (i % 2) * 6, c) for i, c in enumerate(("#6a2a2a", "#2a4a6a", "#8a6a2a", "#3a5a3a", "#5a3a5a", "#7a5a3a", "#2a3a5a")))
    # the writing desk with a lamp, paper, inkwell, a stack of finished pages
    b += rect(560, 560, 760, 22, "#6a4628") + rect(590, 582, 24, 120, "#4a2e1a") + rect(1260, 582, 24, 120, "#4a2e1a")
    b += rect(760, 540, 330, 20, "#f4efe0", 3) + path("M770 540 L1080 540 L1100 556 L750 556 Z", "#efe8d4") + rect(1130, 530, 70, 30, "#e8e0cc", 3) + rect(1140, 524, 70, 8, "#f4efe0")
    b += g(rect(-12, -34, 24, 34, "#1a1a1e", 4) + line(-4, -34, 22, -88, "#e8e0cc", 4), 700, 560, 1.0)
    b += lamp(1240, 560, 1.0, shade="#d8803a")
    b += glow(900, 500, 380, "#ffc873", .28)
    b += ell(800, 800, 560, 70, "#5a2a2c", op(.55))
    b += goncharov(560, 730, 1.18, 1, kind="white", sit=True, seat="#4a2e1a", arm=[(40, 70), (120, 108)], arm2=[(30, 60), (100, 96)], tilt=3)
    # sheets flying a little in the draught
    b += path("M980 470 l60 -16 l10 40 l-56 14 Z", "#f4efe0", e=op(.9)) + path("M1060 420 l50 -10 l8 34 l-46 10 Z", "#efe8d4", e=op(.8))
    return b


# ================================================================ 604
def b6_tropic_tea_wardroom():
    b = wall("#c8b088", "#b89c72", floor="#5a3c24", fy=640)
    b += rect(0, 0, W, 30, "#4a3220")
    # a wide square window with the bright blue sea
    b += rect(1040, 120, 380, 250, "#5a3a22", 6) + rect(1060, 140, 340, 210, "#8ec4e8") + rect(1060, 262, 340, 88, "#2f78b0") + rect(1224, 140, 12, 210, "#5a3a22") + circ(1340, 200, 26, "#fff2c0") + glow(1340, 200, 120, "#fff2c0", .5)
    b += frame(120, 140, 200, 150, "#6a7a68") + frame(380, 160, 150, 110, "#7a6a50")
    # the table, white cloth, glasses, the samovar-like urn
    b += path("M180 540 L1480 540 L1510 720 L150 720 Z", "#f0eadb") + path("M180 540 L1480 540", "none", "#cabfa6", 4)
    b += samovar(760, 540, .85) + "".join(cup(x, 540, .9) for x in (330, 480, 1000, 1160, 1300))
    b += g(ell(0, 0, 60, 13, "#e8dcc0") + path("M-40 0 Q0 -40 40 0 Z", "#c8803a"), 560, 540, 1.0)
    b += g(ell(0, 0, 44, 10, "#f8f6ee") + ell(0, -6, 30, 8, "#f0b040"), 920, 540, 1.0)
    seatc = "#6a4a30"
    # Popov (navigator) standing at the right of the table, raising a hand: "congratulations"
    b += officer(1190, 760, 1.05, -1, moust="#3a2a1c", hair="#3a2a1c", arm=[(24, 40), (60, -10)], arm2=[(14, 60), (40, 90)])
    b += goncharov(840, 680, 1.05, 1, kind="white", sit=True, seat=seatc, arm=[(30, 50), (82, 36)])
    b += ded(620, 680, 1.02, 1, sit=True, seat=seatc, arm=[(30, 50), (70, 40)])
    b += baron(420, 680, 1.0, 1, sit=True, seat=seatc, arm=[(30, 50), (70, 40)])
    b += posyet(1060, 680, 1.0, -1, sit=True, seat=seatc, arm=[(30, 50), (70, 40)])
    b += path("M150 540 L1480 540 L1510 720 L150 720 Z", "#f0eadb", e=op(.0))
    return b


# ================================================================ 606
def b6_tropical_stars_night():
    b = vgrad(0, 0, W, 640, "#050a22", "#0f1f4c", "#27407a")
    r = R(11)
    b += path("M-100 520 Q300 120 700 300 Q1100 460 1700 40 L1700 140 Q1100 560 700 400 Q300 220 -100 640 Z", "#6a7ab8", e=op(.28))   # the Milky Way
    cols = ("#fff4d0", "#ffd0a0", "#b8d0ff", "#ffb0a0", "#d0ffe0", "#fff")
    for _ in range(260):
        x, y = r.uniform(0, W), r.uniform(0, 600)
        rr = r.choice((1.3, 1.6, 2, 2.6, 3.4))
        c = r.choice(cols)
        b += circ(x, y, rr, c, op(f"{r.uniform(.5, 1):.2f}"))
        if rr > 2.5:
            b += glow(x, y, 22, c, .5)
    # the Southern-ish cross, big bright stars
    for x, y in ((1180, 160), (1230, 290), (1130, 230), (1290, 210)):
        b += glow(x, y, 40, "#fff4d0", .7) + circ(x, y, 5, "#ffffff")
    b += sea(600, "#122a58", "#060e24", seed=12, waves=16, foam="#8aa8d8")
    b += path("M300 640 L1300 640", "none", "#9ac0f0", 3, op(.2))
    # the frigate's sails as dark and pale shapes in the night, at the left; the mast and rigging in front
    for sx, sy, sw, sh_ in ((330, 110, 330, 300), (700, 60, 360, 330)):
        b += path(f"M{sx} {sy} Q{sx+sw/2} {sy+30} {sx+sw} {sy} L{sx+sw-24} {sy+sh_} Q{sx+sw/2} {sy+sh_+34} {sx+24} {sy+sh_} Z", "#56658f", e=op(.85)) + path(f"M{sx} {sy} Q{sx+sw/2} {sy+30} {sx+sw} {sy}", "none", "#2a3050", 8) + path(f"M{sx+30} {sy+120} Q{sx+sw/2} {sy+150} {sx+sw-30} {sy+120}", "none", "#7a88b0", 3, op(.7))
    b += rect(0, 0, W, 900, "#04061a", e=op(.18))
    # the quarterdeck: dark planks, the rail, the foremast and shrouds
    b += rect(0, 700, W, 200, "#1c140e") + "".join(line(800 + (i - 5) * 30, 700, 800 + (i - 5) * 190, H, "#0a0806", 3, op(.7)) for i in range(-6, 17))
    b += rect(0, 660, W, 14, "#2a2016") + "".join(rect(x, 660, 9, 44, "#2a2016") for x in range(30, W, 120))
    b += rect(1440, 0, 36, 660, "#241a12") + "".join(line(1456, 80 + i * 70, 1560 + i * 3, 660, "#1a120c", 3) for i in range(5)) + "".join(line(1456, 80 + i * 70, 1250 - i * 3, 660, "#1a120c", 3) for i in range(5))
    b += lantern(1340, 520, .9)
    # the helmsman at the wheel (far right back), Goncharov and the Grandfather at the rail looking up
    b += rect(150, 720, 60, 16, "#3a2c20") + g(circ(0, 0, 70, "none", "stroke='#4a3828' stroke-width='9'") + "".join(line(-70 * math.cos(a), -70 * math.sin(a), 70 * math.cos(a), 70 * math.sin(a), "#4a3828", 7) for a in (0, .8, 1.6, 2.4)), 190, 590, 1.0)
    b += sailor(110, 720, .95, 1, arm=[(30, 30), (60, 4)], arm2=[(20, 20), (50, -4)])
    b += goncharov(760, 860, 1.3, 1, kind="white", arm=[(14, 70), (22, 118)], arm2=[(40, 30), (70, 10)], tilt=-8)
    b += ded(1000, 850, 1.28, 1, arm=[(20, 60), (28, 110)], arm2=[(60, 30), (96, 4)], tilt=-6)
    return b


# ================================================================ 609
def b6_black_official_aboard():
    b = sky_day("#8ab8e0", "#f6ecd0", 470)
    b += b6_cliffs(470, 0, 1000, seed=5, hmax=280) + hill(470, "#e6cf98", 3, 8)
    b += sea(470, "#4aa0c8", "#1f6c9a", seed=15, waves=10, h=110)
    b += rect(0, 540, W, 360, "#a77e4c") + "".join(line(800 + (i - 5) * 30, 540, 800 + (i - 5) * 170, H, "#6a4a2a", 3, op(.45)) for i in range(-6, 17))
    b += rect(0, 504, W, 14, "#4a3320") + "".join(rect(x, 504, 8, 40, "#4a3320") for x in range(40, W, 110))
    b += rect(1360, 0, 40, 560, "#3a2a1c")
    # an awning of white canvas above the deck at the left
    b += path("M-20 -20 L1000 -20 L1100 120 L-20 150 Z", "#efe6d0", e=op(.92)) + path("M-20 150 L1100 120", "none", "#9a8f78", 4)
    # the black harbour official: blue frock coat with galloons, cocked hat, writing in a tattered notebook on the capstan/drum
    b += g(rect(-50, -90, 100, 90, "#6a4a2a", 10) + ell(0, -90, 50, 14, "#8a6a40"), 900, 760, 1.0)
    off = man(0, 0, 1.0, 1, coat="#2a3a6a", trousers="#2a2a34", hair="#14100c", style="short", wide=1.15, shirt="#f4efe0", arm=[(30, 80), (84, 108)], arm2=[(20, 60), (60, 80)])
    off += path("M-24 -140 L8 -146 L12 -140 Z", GOLD) + "".join(path(f"M-4 {-220 + k*10} l22 3", "none", GOLD, 4) for k in range(3)) + path("M-30 -318 L50 -318 L38 -352 L-20 -352 Z", "#14141a") + rect(-34, -320, 90, 8, "#14141a") + circ(6, -318, 5, GOLD)
    b += g(b6_dark(off), 760, 790, 1.18, 1)
    b += rect(850, 700, 70, 44, "#f0e8d0", 3) + line(870, 704, 920, 700, "#3a3a3a", 2) + line(870, 716, 912, 712, "#3a3a3a", 2)
    # the captain and Goncharov (white jacket) stand watching with patient smiles, the Grandfather, two sailors behind
    b += unkovsky(1060, 810, 1.2, -1, arm=[(10, 60), (-10, 100)])
    b += goncharov(1230, 870, 1.25, -1, kind="white", arm=[(30, 50), (50, 20)], arm2=[(10, 70), (30, 100)], tilt=4)
    b += ded(560, 800, 1.1, 1, arm=[(10, 60), (14, 108)])
    b += sailor(300, 760, 1.0, 1) + sailor(190, 790, 1.04, 1) + sailor(1480, 790, 1.0, -1)
    return b


# ================================================================ 610
def b6_carried_ashore_surf():
    b = sky_day("#78b0e0", "#f4ecd0", 400) + b6_cliffs(400, 0, 1650, seed=7, hmax=260)
    b += b6_palm(1380, 500, 250) + b6_palm(1500, 520, 200) + b6_palm(220, 520, 220)
    b += path("M0 500 L1600 470 L1600 900 L0 900 Z", "#e2cf9a") + path("M0 640 Q500 600 1100 650 Q1400 670 1600 640 L1600 900 L0 900 Z", "#d6bf88")
    # the shallows (clear turquoise) at the left foreground to the middle, with foam edge
    b += path("M-20 520 Q500 490 900 560 Q1050 600 1110 700 Q1140 800 1120 920 L-20 920 Z", "#58b8d0", e=op(.95)) + path("M-20 540 Q500 510 900 580 Q1050 620 1100 700 Q1130 800 1110 920", "none", "#ffffff", 7, op(.8))
    b += sea(520, "#3f93c0", "#2a7aa8", seed=2, waves=0, h=0)
    # shore crowd at the right (dark people, naked children, women with orange baskets)
    for x, y, s, f, kind, col in ((1180, 720, .9, -1, "m", "#e8e0cc"), (1290, 740, .94, -1, "w", "#c8603c"), (1400, 720, .88, -1, "m", "#c8b890"), (1500, 760, .92, -1, "w", "#e8d070"), (1060, 700, .84, -1, "m", "#a89870")):
        b += b6_islander(x, y, s, f, kind, **({"dress": col} if kind == "w" else {"coat": col}))
    b += b6_kid(1160, 840, 1.0, -1) + b6_kid(1340, 850, 1.1, 1) + b6_kid(1470, 860, 1.0, -1) + b6_kid(1240, 860, .95, -1)
    # the cutter in the shallows at the left with sailors in the water, trousers rolled
    b += b6_boat(300, 620, .9, 1, officer(40, -20, .9, 1, sit=True) + baron(-90, -20, .9, 1, sit=True), hull="#d8d4c8", band="#a8383a", oars=False)
    b += sailor(500, 700, .95, -1, arm=[(30, 40), (60, 20)])
    # in the middle: a bare-chested black carrier up to the thighs in water bears Goncharov on his shoulders, a second one beside offering to carry
    car = man(0, 0, 1.0, 1, coat=BLACK1, trousers="#d8d0b8", hair="#14100c", wide=1.1, shirt=BLACK1, arm=[(30, 40), (60, 30)], arm2=[(-6, 70), (-10, 100)])
    car = b6_dark(car).replace("#efe9dc", BLACK1)
    b += g(car, 800, 790, 1.35, -1)
    b += goncharov(760, 610, 1.0, -1, kind="white", sit=True, arm=[(30, 40), (60, 30)], arm2=[(10, 50), (40, 80)], tilt=-3)
    b += ell(790, 790, 110, 16, "#ffffff", op(.55)) + ell(1010, 830, 80, 12, "#ffffff", op(.5)) + ell(790, 790, 70, 8, "#58b8d0", op(.8))
    b += g(car, 1010, 820, 1.2, -1) if False else ""
    b += b6_islander(1010, 840, 1.1, -1, "m", coat="#c8b890", arm=[(20, 50), (-30, 20)], arm2=[(10, 60), (-20, 90)])
    b += path("M600 905 Q900 850 1200 905", "none", "#ffffff", 5, op(.6))
    return b


# ================================================================ 611
def b6_courtyard_pig_parrot():
    b = rect(0, 0, W, 900, "#f0e6cc") + rect(0, 0, W, 130, "#8aa8c8")
    # the high wall of the house with the wooden gallery, a stair, the old lady and the girl on it
    b += rect(840, 100, 760, 520, "#f6efdc") + rect(840, 100, 760, 14, "#c8b890") + rect(1000, 300, 90, 140, "#4a5a48") + rect(1380, 300, 90, 140, "#4a5a48")
    b += rect(840, 450, 760, 22, "#6a4a2a") + "".join(rect(860 + i * 52, 380, 8, 70, "#6a4a2a") for i in range(15)) + rect(840, 372, 760, 10, "#6a4a2a")
    b += "".join(line(840 + i * 22, 470, 700 + i * 20, 620, "#6a4a2a", 14) for i in range(1)) + path("M840 450 L640 620 L700 620 L880 450 Z", "#8a6a40") + "".join(line(690 + i * 24, 620 - i * 28, 740 + i * 24, 620 - i * 28, "#6a4a2a", 5) for i in range(6))
    b += rect(1180, 420, 100, 200, "#6a4a2a") + rect(1196, 440, 70, 180, "#3a2a1c")
    # the stone-flagged yard
    b += rect(0, 620, W, 280, "#d8cfb8") + "".join(line(0, 650 + k * 50, W, 650 + k * 50, "#b8ae94", 3, op(.7)) for k in range(6)) + "".join(line(x, 620, x - 160 + (x / 5), 900, "#b8ae94", 3, op(.6)) for x in range(0, 1700, 150))
    b += rect(0, 100, 720, 520, "#e6dcc0") + rect(0, 100, 720, 14, "#c8b890") + path("M0 340 L740 340 L740 380 L0 380 Z", "#8a6a40", e=op(.9)) + "".join(rect(i * 120 + 20, 340, 14, 160, "#6a4a2a") for i in range(7))
    b += rect(-20, 340, 760, 20, "#6a4a2a")
    # the donkey tied under the awning at left
    b += horse(260, 640, .42, 1, "#8a8478")
    b += tree(60, 620, 380, trunk="#5a4a38", leaf=("#4a7a36", "#5a8a40", "#3a6a2e"), seed=12)
    # the fat pig lying, hens, the little green parrot limping
    b += g(ell(0, 0, 110, 52, "#e6b8a0") + ell(100, 4, 40, 34, "#e6b8a0") + path("M120 -10 q30 6 24 22", "none", "#c88a78", 6) + circ(110, -8, 4, "#2a1a14") + path("M-90 -20 q-24 -6 -26 20", "none", "#c88a78", 8) + "".join(rect(x, 40, 12, 22, "#d8a890") for x in (-60, -20, 40, 76)), 560, 760, 1.0)
    b += g(path("M0 0 q10 -22 26 -26 q12 -20 22 0 q10 6 12 22 Z", "#a0522a") + circ(40, -34, 8, "#a0522a") + path("M48 -34 l12 2 l-10 6 Z", "#e8b030") + line(14, 0, 14, 16, "#a87a40", 3) + line(30, 0, 30, 16, "#a87a40", 3) + path("M0 -2 q-16 -18 -10 -32", "none", "#3a2a1c", 5), 270, 850, 1.2)
    b += g(path("M0 0 q8 -22 24 -24 q14 -14 20 4 q6 8 4 20 Z", "#d8d0c0") + circ(34, -28, 7, "#d8d0c0") + path("M40 -30 l12 2 l-10 6 Z", "#e8b030") + circ(38, -34, 2, "#2a1a14") + line(14, 0, 14, 14, "#a87a40", 3) + line(28, 0, 28, 14, "#a87a40", 3), 960, 830, 1.1)
    b += g(path("M0 0 q8 -34 28 -38 q18 -18 24 8 q4 18 -8 30 Z", "#3fa84a") + circ(40, -46, 11, "#4cc058") + path("M46 -44 l16 6 l-14 6 Z", "#e8b030") + circ(44, -50, 2.5, "#1a1a1a") + path("M0 0 q-24 6 -34 24 q20 -4 34 -12", "#2f8a3a", e="") + line(14, 0, 8, 22, "#a87a40", 3) + line(26, 0, 30, 22, "#a87a40", 3), 760, 860, 1.2)
    # the old Portuguese lady on the gallery (black dress, hair in a bun) and the shy pretty girl in light dress, half behind her
    b += woman(1300, 452, 1.0, -1, dress="#2a2024", hair="#9a9a9a", style="bun", arm=[(20, 40), (-30, 60)], arm2=[(0, 50), (-20, 80)])
    b += woman(1130, 452, .94, -1, dress="#e8c8c0", hair="#2a1c14", style="bun", arm=[(14, 56), (-10, 70)], arm2=[(0, 54), (-14, 82)], tilt=5)
    b += rect(1060, 440, 300, 18, "#6a4a2a", e=op(.0))
    # the travellers: Goncharov (white jacket) and Avvakum, bowing, and a third in the green coat
    b += goncharov(1290, 880, 1.25, -1, kind="white", arm=[(30, 40), (60, 10)], arm2=[(10, 70), (30, 100)], tilt=6)
    b += avvakum(1100, 870, 1.25, -1, arm=[(20, 50), (40, 30)], arm2=[(8, 70), (14, 100)])
    b += zelyony(1440, 840, 1.1, -1, arm=[(30, 40), (60, 70)])
    return b


# ================================================================ 612
def b6_clay_village_walk():
    b = vgrad(0, 0, W, 420, "#6fb0e6", "#fbf2d2", "#fff6dc")
    b += sun(1300, 130, 60) + b6_cliffs(420, 0, 1650, seed=9, hmax=170, cols=("#c89458", "#b8844a", "#d8aa6c", "#a67440"))
    b += rect(0, 420, W, 480, "#e0c48c") + path("M0 640 Q500 600 1100 650 Q1400 670 1600 640 L1600 900 L0 900 Z", "#d4b27a") + "".join(ell((i * 197) % 1600, 700 + (i * 53) % 190, 22, 6, "#b8965a", op(.5)) for i in range(18))
    # mud huts without windows, flat roofs, some palms
    def hut(x, y, w, h, c="#b88a58", door="#2a1a10"):
        return rect(x, y - h, w, h, c) + rect(x - 8, y - h - 12, w + 16, 20, "#8a6a40") + rect(x + w * .35, y - h * .6, w * .22, h * .6, door) + path(f"M{x} {y} L{x+w} {y} L{x+w+10} {y+16} L{x-10} {y+16} Z", "#000", e=op(.1))
    b += hut(60, 560, 220, 150) + hut(390, 540, 180, 130, "#c4986a") + hut(1000, 550, 200, 140, "#b8845a") + hut(1330, 570, 240, 160, "#c8986a")
    b += b6_palm(320, 560, 260) + b6_palm(900, 540, 230) + b6_palm(1260, 540, 200)
    # a lazy man asleep in the shade, a bent old woman crossing with a stick, naked children
    b += g(b6_dark(woman(0, 0, 1.0, 1, dress="#9a8a68", hair="#c8c0b0", style="bun", arm=[(30, 80), (60, 120)], arm2=[(10, 60), (40, 70)], tilt=26)), 640, 780, 1.1, -1)
    b += line(560, 780, 586, 600, "#6a4a2a", 7)
    b += b6_islander(1120, 650, .8, 1, "m", coat="#c8b890", arm=[(20, 50), (30, 90)])
    b += g(b6_dark(man(0, 0, 1.0, 1, coat="#c8b890", trousers="#b8a888", hair="#14100c", sit=True, arm=[(20, 50), (40, 70)])), 120, 690, .7, 1)
    b += b6_kid(930, 740, 1.2, -1) + b6_kid(1010, 770, 1.1, 1) + b6_kid(1100, 760, 1.2, -1)
    # Goncharov and Father Avvakum walking along, hats, white jackets, mopping brows
    b += goncharov(470, 880, 1.32, 1, kind="white", arm=[(20, 60), (50, 24)], arm2=[(14, 60), (30, 100)])
    b += g(rect(-48, -300, 100, 12, "#f0e8d0"), 470, 880, 1.32) if False else ""
    b += avvakum(330, 870, 1.3, 1, arm=[(14, 70), (22, 118)], arm2=[(30, 50), (50, 90)])
    b += b6_islander(1420, 870, 1.15, -1, "w", dress="#d8483a", arm=[(20, 60), (-20, 50)])
    return b


# ================================================================ 614
def b6_negroes_cards_oranges():
    b = sky_day("#78b4e6", "#f6ecd2", 440) + b6_cliffs(440, 0, 1700, seed=14, hmax=250)
    b += b6_palm(1450, 500, 270) + b6_palm(120, 510, 240) + b6_palm(1300, 500, 190)
    b += path("M0 470 L1600 440 L1600 900 L0 900 Z", "#e4d19a") + path("M0 720 Q500 680 1100 730 Q1400 750 1600 720 L1600 900 L0 900 Z", "#d8c38a")
    b += sea(440, "#3f93c0", "#2a7aa8", seed=2, waves=0, h=0) if False else ""
    b += path("M0 440 L1600 430 L1600 470 L0 478 Z", "#3a96c4") + path("M0 462 L1600 452", "none", "#ffffff", 5, op(.6))
    # a big mango tree shade over the card players, group sitting on sand
    b += tree(560, 640, 330, trunk="#5a4030", leaf=("#3a6a30", "#4a7a3a", "#2e5a28"), seed=21)
    ring = [(380, "m", "#c8b890", 1), (500, "m", "#a89870", -1), (620, "w", "#c8603c", -1), (740, "m", "#e8e0cc", -1)]
    for x, kind, col, f in ring:
        b += g(b6_dark((man(0, 0, 1, 1, coat=col, trousers="#b8a888", hair="#14100c", sit=True, wide=.95, arm=[(30, 60), (70, 90)]) if kind == "m" else woman(0, 0, 1, 1, dress=col, hair="#14100c", sit=True, arm=[(30, 60), (60, 90)]))), x, 780, .9, f)
    b += g(ell(0, 0, 110, 26, "#c8b070") + "".join(rect(-40 + i * 24, -18 + (i % 2) * 4, 22, 30, c, 2) for i, c in enumerate(("#f4efe0", "#efe6d0", "#f4efe0", "#e8dcc0"))), 560, 830, 1.0)
    # two women lying head on knees at the left
    b += g(b6_dark(woman(0, 0, 1.0, 1, dress="#e8d070", hair="#14100c", sit=True, arm=[(10, 60), (40, 80)])), 140, 850, .95, 1) + g(b6_dark(woman(0, 0, 1.0, 1, dress="#d8483a", hair="#14100c", sit=True, tilt=-18, arm=[(10, 60), (-30, 90)])), 240, 850, .95, -1)
    # orange baskets everywhere
    b += b6_basket(880, 780, 1.4) + b6_basket(1000, 810, 1.2) + b6_basket(1180, 850, 1.5) + b6_basket(330, 640, .9) + b6_basket(840, 560, .6)
    # the chair-litters on poles
    for x, y, s in ((1250, 760, 1.0), (1410, 800, 1.1)):
        b += g(rect(-90, -150, 200, 14, "#6a4a2a") + rect(-60, -140, 130, 18, "#a8883a") + rect(-60, -240, 14, 100, "#6a4a2a") + rect(-60, -240, 130, 90, "#a8883a", 6) + line(-120, -150, 150, -150, "#4a3220", 10) + rect(-60, -140, 10, 140, "#6a4a2a") + rect(60, -140, 10, 140, "#6a4a2a"), x, y, s)
    b += b6_islander(1100, 840, 1.15, -1, "m", coat="#b8a888", arm=[(20, 50), (-40, 30)], arm2=[(10, 60), (-20, 90)])
    b += b6_kid(760, 870, 1.1, 1) + b6_kid(1330, 870, 1.0, -1)
    # Goncharov (white) and Avvakum come up and watch, the officers arriving from the right
    b += goncharov(960, 880, 1.28, -1, kind="white", arm=[(30, 40), (60, 20)], arm2=[(10, 70), (30, 100)], tilt=5)
    b += avvakum(1510, 880, 1.22, -1, arm=[(14, 70), (22, 118)])
    return b


# ================================================================ 615
def b6_boat_back_at_sunset():
    b = vgrad(0, 0, W, 520, "#4a3e7a", "#d8657a", "#f6b868")
    b += sun(1160, 420, 80, "#fff0b0") + cloud(300, 120, 1.4, "#ffd0c0", .7) + cloud(900, 200, 1.2, "#ffc0b0", .6) + cloud(1400, 100, 1.0, "#e8b8d0", .6)
    # the cliffs of St Jago painted in purple fire, on the left
    b += b6_cliffs(540, -40, 760, seed=3, hmax=360, cols=("#7a3a6a", "#8a4a7a", "#6a3060", "#9a5a80")) + path("M-40 540 L-40 330 Q200 380 760 540 Z", "#ff9a6a", e=op(.15))
    b += sea(520, "#7a4a8a", "#2a2058", seed=19, waves=36, foam="#f6b8b0") + "".join(ell(1160, 540 + k * k * 9, 40 + k * 22, 6 + k * 1.6, "#ffd890", op(f"{.55 - k*.05:.2f}")) for k in range(1, 9))
    b += frigate(1200, 530, .38, -1, sails=False, hull="#15101c", stripe="#d8b87a", flag=False)
    r = R(8)
    b += "".join(path(f"M{r.uniform(780, 1500):.0f} {r.uniform(560, 880):.0f} q30 -8 60 0", "none", "#ffe0a0", 3, op(.5)) for _ in range(20))
    # the cutter with six oarsmen (sailors) rowing, officers and Goncharov aft, a basket of oranges on the thwart
    ppl = ""
    for k, xx in enumerate((-150, -50, 50)):
        ppl += sailor(xx, -16, .9, 1, sit=True, arm=[(40, 40), (90, 20)], arm2=[(30, 50), (80, 30)])
    ppl += goncharov(160, -16, .92, 1, kind="white", sit=True, arm=[(20, 70), (40, 100)]) + officer(-250, -16, .9, 1, sit=True, arm=[(30, 50), (50, 80)])
    b += b6_boat(650, 760, 1.15, 1, ppl, hull="#e0d8c8", band="#a8383a") 
    b += b6_basket(560, 722, .9)
    b += path("M0 820 Q300 780 600 840", "none", "#ffe0b0", 3, op(.3))
    return b


# ================================================================ 617
def b6_looking_for_the_equator():
    b = deck(horizon=470, wood="#a77e4c", sea_col=("#30a0c8", "#1c78a8"))
    b += vgrad(0, 0, W, 410, "#88c4ec", "#e6f2f6") + cloud(300, 130, 1.3, o=.8) + cloud(1200, 200, 1.0, o=.7) + sun(1000, 90, 50)
    b += sea(410, "#3ab0d0", "#1c78a8", seed=27, waves=14, h=120)
    b += path("M0 400 L1600 400", "none", "#fff", 3, op(.5))
    b += rect(0, 530, W, 370, "#a77e4c") + "".join(line(800 + (i - 5) * 30, 530, 800 + (i - 5) * 170, H, "#6a4a2a", 3, op(.45)) for i in range(-6, 17))
    b += rect(0, 496, W, 14, "#4a3320") + "".join(rect(x, 496, 8, 40, "#4a3320") for x in range(40, W, 110))
    # the mast at the right, the boom (gik) as a long diagonal spar, a line of bananas hanging from a rope
    b += rect(1330, 0, 44, 560, "#3a2a1c") + path("M1350 330 L120 420 L120 440 L1350 360 Z", "#4a3220")
    b += line(1330, 150, 700, 190, "#6a5a40", 4) + "".join(line(x, 190 - (x - 700) * 0.063, x, 246 - (x - 700) * .063, "#6a5a40", 3) + path(f"M{x-14} {244-(x-700)*.063} q-10 40 6 66 M{x} {244-(x-700)*.063} q-4 44 10 70 M{x+14} {244-(x-700)*.063} q4 36 -6 62", "none", "#e8c840", 12) for x in (780, 960, 1130))
    # Tikhmenev leaning on the boom, gazing far; a gap in the banana bunch
    b += officer(470, 880, 1.35, 1, hair="#8a6a44", moust="#8a6a44", wide=1.2, arm=[(40, 50), (70, 40)], arm2=[(20, 60), (60, 56)])
    # Goncharov talking with him, the others crowd at the rail with spyglasses, scanning in all directions
    b += goncharov(300, 890, 1.3, 1, kind="white", arm=[(40, 30), (80, 10)], arm2=[(10, 70), (30, 100)])
    for x, y, s, f, tl in ((780, 830, 1.1, 1, 0), (950, 850, 1.15, 1, 0), (1120, 840, 1.1, -1, 0)):
        b += officer(x, y, s, f, arm=[(30, 30), (60, -30)], arm2=[(30, 36), (60, -26)]) if x == 950 else sailor(x, y, s, f, arm=[(20, 60), (30, 100)])
    b += unkovsky(1210, 880, 1.25, -1, arm=[(10, 70), (-10, 100)]) + sailor(620, 780, 1.0, 1, arm=[(30, 20), (62, -30)]) + sailor(1400, 790, 1.0, -1, arm=[(30, 20), (62, -30)])
    # the line of the equator: a thin hoop that nobody sees (pale ring far away on the water)
    b += path("M60 404 Q800 390 1540 404", "none", "#ffffff", 2, op(.5))
    return b


# ================================================================ 618
def b6_captain_supper_toast():
    b = cabin(wall_col="#6a4a2c", floor="#3a2618", window_sea=False)
    b += rect(0, 0, W, 900, "#0a0a1c", e=op(.22))
    b += circ(220, 250, 70, "#4a3220") + circ(220, 250, 56, "#12204a") + "".join(circ(220 + dx, 250 + dy, 2.4, "#f4efe0") for dx, dy in ((-20, -20), (14, 8), (-8, 24)))
    b += circ(1380, 250, 70, "#4a3220") + circ(1380, 250, 56, "#12204a") + "".join(circ(1380 + dx, 250 + dy, 2.4, "#f4efe0") for dx, dy in ((20, -20), (-14, 8), (8, 24)))
    b += frame(640, 130, 180, 120, "#6a5a48") + frame(940, 150, 140, 100, "#5a6a58")
    b += g(rect(-4, 0, 8, 100, "#2a1a10") + path("M-50 100 L50 100 L30 150 L-30 150 Z", "#d9b24c") + "".join(rect(-40 + i * 40, 90, 6, 16, "#fff0c0") for i in range(3)), 800, 0, 1.0) if False else ""
    b += glow(800, 360, 520, "#ffc873", .38)
    seatc = "#5a3a22"
    # the diners behind the table, all raise glasses to the Grandfather (the honoured guest at centre)
    b += unkovsky(330, 700, 1.1, 1, sit=True, seat=seatc, arm=[(30, 60), (70, 20)])
    b += officer(520, 700, 1.05, 1, sit=True, seat=seatc, arm=[(30, 50), (60, 10)])
    b += posyet(1020, 700, 1.05, -1, sit=True, seat=seatc, arm=[(30, 50), (60, 10)])
    b += goncharov(1220, 700, 1.08, -1, kind="blue", sit=True, seat=seatc, arm=[(30, 50), (70, 14)])
    b += baron(1400, 700, 1.05, -1, sit=True, seat=seatc, arm=[(30, 50), (60, 20)])
    b += ded(780, 690, 1.12, 1, sit=True, seat=seatc, arm=[(30, 60), (76, 12)], arm2=[(10, 60), (30, 80)])
    # the table: white cloth, candles in lamps, glasses of champagne, a ham, a bowl of bananas and oranges
    b += path("M150 600 L1480 600 L1510 730 L120 730 Z", "#ece5d2") + path("M150 600 L1480 600", "none", "#c8bea4", 4)
    b += lamp(655, 600, .8, shade="#d8803a", halo=False)
    for x in (330, 560, 700, 910, 1060, 1230, 1400):
        b += g(path("M-10 0 L-14 -46 Q0 -56 14 -46 L10 0 Z", "#fff6c8", e=op(.9)) + rect(-2, 0, 4, 18, "#d8d8e0") + ell(0, 20, 14, 4, "#d8d8e0") + circ(10, -62, 3, "#fff6c8", op(.6)) + circ(-4, -76, 2.4, "#fff6c8", op(.5)), x, 596, .95)
    b += g(ell(0, 0, 70, 14, "#d8c8a0") + "".join(circ(dx, -10, 14, "#f0902a") for dx in (-30, -8, 16)) + path("M20 -10 Q40 -40 56 -20", "none", "#e0c040", 10), 480, 600, 1.0)
    b += g(path("M-14 0 L-16 -90 Q-14 -104 -6 -118 L-6 -150 L6 -150 L6 -118 Q14 -104 16 -90 L14 0 Z", "#1c2a1a") + rect(-14, -70, 28, 40, "#d8c8a0"), 960, 600, 1.0)
    b += plate(1130, 596, "#c8603c", 1.0)
    return b


SCENES_6 = [
    ("III", 1, "601_letter_at_night", b6_letter_at_night),
    ("III", 3, "602_chart_table_and_globe", _h("b6_chart_table_and_globe")),
    ("III", 7, "603_trade_wind_madeira_astern", _h("b6_trade_wind_madeira_astern")),
    ("III", 10, "604_tropic_tea_wardroom", b6_tropic_tea_wardroom),
    ("III", 12, "605_grey_tropic_sea_squall", _h("b6_grey_tropic_sea_squall")),
    ("III", 14, "606_tropical_stars_night", b6_tropical_stars_night),
    ("III", 17, "607_flying_fish_sapphire_sea", _h("b6_flying_fish_sapphire_sea")),
    ("III", 19, "608_porto_praya_cliffs", _h("b6_porto_praya_cliffs")),
    ("III", 22, "609_black_official_aboard", b6_black_official_aboard),
    ("III", 24, "610_carried_ashore_surf", b6_carried_ashore_surf),
    ("III", 26, "611_courtyard_pig_parrot", b6_courtyard_pig_parrot),
    ("III", 27, "612_clay_village_walk", b6_clay_village_walk),
    ("III", 29, "613_oasis_valley", _h("b6_oasis_valley")),
    ("III", 30, "614_negroes_cards_oranges", b6_negroes_cards_oranges),
    ("III", 32, "615_boat_back_at_sunset", b6_boat_back_at_sunset),
    ("III", 34, "616_becalmed_equator", _h("b6_becalmed_equator")),
    ("III", 36, "617_looking_for_the_equator", b6_looking_for_the_equator),
    ("III", 40, "618_captain_supper_toast", b6_captain_supper_toast),
]

PART_ART_6 = {"III": "603_trade_wind_madeira_astern"}

FIGURES_6 = [
    {"part": "III", "after": 15, "art": "606_tropical_stars_night", "caption": "Night under the tropical stars", "caption_ru": "Ночь под тропическими звёздами"},
    {"part": "III", "after": 25, "art": "610_carried_ashore_surf", "caption": "Carried ashore through the surf at Porto Praya", "caption_ru": "На руках через прибой в Порто-Прайя"},
    {"part": "III", "after": 35, "art": "616_becalmed_equator", "caption": "The calms near the Equator", "caption_ru": "Штиль у экватора"},
]

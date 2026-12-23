#!/usr/bin/env python3
"""The Frigate Pallada, block 2 (I.37-I.76: North Sea, Dogger Bank, derelict ship, Channel, Spithead, London): the pictures with people (the no-people ones are in art_2h.py)."""
from fp_common import *

try:
    import art_2h as HK
except ImportError:
    HK = None


# ---------------------------------------------------------------- helpers
def b2_barrel(x, y, s=1.0, col="#7a5230"):
    b = path("M-44 0 C-58 -40 -58 -80 -44 -120 L44 -120 C58 -80 58 -40 44 0 Z", col) + ell(0, -120, 44, 12, "#9a7040")
    b += path("M-52 -26 Q0 -14 52 -26 M-56 -92 Q0 -80 56 -92", "none", "#2e2218", 6)
    return g(b, x, y, s)


def b2_book(x, y, s=1.0, rot=-10, col="#6a2a2a"):
    return g(f'<g transform="rotate({rot})">' + rect(-52, -36, 104, 72, col, 4) + rect(-46, -30, 92, 60, "#efe6d0", 2) + line(0, -30, 0, 30, "#b8a888", 3) + "".join(line(-40, -18 + i * 10, -8, -18 + i * 10, "#8a7a68", 2) + line(8, -18 + i * 10, 40, -18 + i * 10, "#8a7a68", 2) for i in range(5)) + "</g>", x, y, s)


def b2_roll(body, deg=-2.5):
    return f'<g transform="translate(800 450) rotate({deg}) scale(1.1) translate(-800 -450)">{body}</g>'


def b2_hat(x, y, s=1.0, col="#15151a"):
    return g(rect(-20, -44, 40, 44, col, 3) + rect(-32, -4, 64, 8, col, 3), x, y, s)


def b2_crowd(seed, y0, y1, n, x0=0, x1=W, smin=.5, smax=.8, women=.25, avoid=None):
    r = R(seed)
    out = ""
    pts = sorted([(r.uniform(y0, y1), r.uniform(x0, x1)) for _ in range(n)])
    for yy, xx in pts:
        if avoid and avoid[0] < xx < avoid[1]:
            xx = avoid[0] - 40 if xx < (avoid[0] + avoid[1]) / 2 else avoid[1] + 40
        s = smin + (smax - smin) * (yy - y0) / max(1, y1 - y0)
        fl = r.choice((1, -1))
        if r.random() < women:
            out += englishwoman(xx, yy, s, fl, dress=r.choice(["#3a2e3e", "#4a3a34", "#2e3a4a", "#4a2e34"]), hair=r.choice(["#3a2a1c", "#7a5a3a", "#2a2020"]))
        else:
            out += englishman(xx, yy, s, fl, coat=r.choice(["#1c1c22", "#2a2a30", "#33302a", "#262a36"]), hair=r.choice(["#9a8870", "#4a3a2c", "#2a2420", "#b8b0a0"]), hat=r.random() < .75)
    return out


# ---------------------------------------------------------------- 201
def b2_shipwreck_book():
    b = rect(0, 0, W, H, "#2b1e14") + "".join(rect(0, y, W, 5, "#1c120c", 0, op(.7)) for y in range(60, 660, 80)) + rect(0, 640, W, 260, "#2a1b12")
    # porthole at night
    b += circ(1230, 300, 118, "#6a4a2c") + circ(1230, 300, 96, "#101a34") + circ(1180, 270, 3, "#f4efe0") + circ(1270, 240, 2.5, "#f4efe0") + path("M1136 360 q30 -16 60 0 t60 0 t60 0", "none", "#5a7aa6", 4, op(.6)) + line(1230, 204, 1230, 396, "#6a4a2c", 8)
    # picture of a wreck
    b += frame(210, 150, 250, 190, "#3a4a6a") + path("M236 300 L300 270 L384 274 L430 300 Z", "#1a1a22") + line(330, 276, 316, 190, "#1a1a22", 4) + line(330, 276, 366, 206, "#1a1a22", 4) + path("M222 316 q40 -20 80 0 t80 0 t60 0", "none", "#d8e0ec", 4, op(.7))
    # table, lantern, book
    b += rect(430, 590, 780, 28, "#5a3a20") + rect(470, 616, 36, 190, "#3a2414") + rect(1140, 616, 36, 190, "#3a2414") + rect(440, 616, 760, 14, "#2e1c10")
    b += lantern(820, 130, 1.1) + line(820, 0, 820, 90, "#2e2418", 4)
    b += glow(820, 590, 380, "#ffc873", .35)
    b += goncharov(700, 800, 1.35, 1, sit=True, seat="#4a3220", arm=[(30, 70), (88, 100)], arm2=[(22, 80), (70, 112)], tilt=6)
    b += rect(430, 586, 780, 8, "#6a4a2a") + b2_book(870, 560, 1.7, -4) + ell(1080, 580, 22, 7, "#cfd6e4") + rect(1070, 556, 20, 26, "#e8d8a0", 3)
    b += officer(1060, 790, 1.25, -1, coat=NAVY, hair="#4a3322", moust="#4a3322", arm=[(20, 70), (-20, 20)])
    b += ell(1000, 640, 90, 12, "#000", op(.0))
    return b2_roll(b, -2.2)


# ---------------------------------------------------------------- 203
def b2_boat(x, y, s=1.0, men=3, seed=1):
    r = R(seed)
    b = path("M-90 -20 L-70 20 L70 20 L96 -26 Z", "#3a2a1e") + path("M-90 -20 L96 -26", "none", "#c8b080", 4) + line(-6, -26, -6, -150, "#4a3a2c", 4) + path("M-6 -146 L50 -40 L-6 -30 Z", "#8a6a4a", e=op(.8))
    for i in range(men):
        px = -50 + i * 46
        b += rect(px - 9, -90 - r.uniform(0, 12), 18, 62, r.choice(["#6a4a30", "#3a4a5a", "#5a3a2a"]), 4) + circ(px, -104 - r.uniform(0, 10), 10, "#d9a98a") + line(px + 8, -84, px + 28, -140 - r.uniform(0, 20), "#d9a98a", 5)
    b += path("M-110 20 q40 -14 80 0 t80 0 t80 0 t60 0", "none", "#e8f0f8", 4, op(.7))
    return g(b, x, y, s)


def b2_fishermen_boats():
    b = vgrad(0, 0, W, 470, "#8a98a8", "#c8d0d6") + cloud(300, 130, 2.2, "#b8c0c8", .8) + cloud(1200, 90, 2.6, "#aab4be", .8)
    b += sea(430, "#4a6a7a", "#1e3a4a", seed=4, h=470)
    b += b2_boat(380, 470, .85, 3, 1) + b2_boat(640, 440, .55, 3, 2) + b2_boat(930, 455, .7, 4, 3) + b2_boat(1230, 436, .5, 2, 4) + b2_boat(150, 440, .45, 2, 5)
    # deck and rail foreground
    b += rect(0, 640, W, 260, "#9a7448") + "".join(line(800 + (i - 5) * 40, 640, 800 + (i - 5) * 190, H, "#6a4a2a", 3, op(.5)) for i in range(-6, 16))
    b += rect(0, 560, W, 16, "#4a3320") + rect(0, 576, W, 70, "#6a4a2a") + "".join(rect(x, 520, 10, 56, "#4a3320") for x in range(40, W, 120))
    b += unkovsky(1060, 840, 1.45, -1, arm=[(30, 70), (-10, 100)], arm2=[(20, 70), (-24, 104)])
    b += g(man(0, 0, 1.0, 1, coat="#1c1c22", trousers="#1c1c22", hair="#3a2a1c", style="long", beard=("#3a2a1c", 54), arm=[(30, 40), (86, 18)]) + path("M-28 -316 L34 -316 L30 -358 L-24 -358 Z", "#15151a") + rect(-30, -322, 66, 8, "#15151a", 3), 700, 850, 1.45, 1)
    b += sailor(300, 860, 1.4, 1, arm=[(30, 60), (80, 40)]) + sailor(440, 840, 1.3, 1, arm=[(26, 60), (70, 30)])
    # firehose
    b += path("M440 640 C520 700 600 740 700 760", "none", "#8a6a3a", 14) + path("M300 760 C380 780 450 770 500 740", "none", "#8a6a3a", 14)
    return b


# ---------------------------------------------------------------- 204
def b2_salt_beef():
    b = wall("#7a5a38", "#6a4a2c", "#3a251c", 600)
    b += rect(260, 150, 190, 250, "#3a2414", 6) + rect(272, 162, 166, 226, "#101a34") + circ(355, 275, 70, "#16224a") + "".join(circ(300 + i * 40, 200 + (i * 37) % 150, 2.4, "#f4efe0") for i in range(4))
    b += lantern(800, 130, 1.2) + line(800, 0, 800, 90, "#2e2418", 4) + glow(800, 520, 600, "#ffc873", .3)
    seats = [(330, 1, "u"), (600, 1, "o"), (1010, -1, "d"), (1280, -1, "b")]
    for x, fl, k in seats:
        kw = dict(sit=True, arm=[(24, 70), (60, 90)], arm2=[(20, 76), (50, 110)])
        b += {"u": goncharov, "o": officer, "d": ded, "b": baron}[k](x, 790, 1.15, fl, **kw)
    b += rect(250, 650, 1100, 36, "#5a3a20") + rect(250, 686, 1100, 200, "#e9e2d0") + path("M250 686 L1350 686", "none", "#cfc6b0", 4)
    b += plate(500, 652, "#8a3a2a", 1.5) + plate(1100, 652, "#6a3a22", 1.5) + plate(330, 656, "#8a3a2a", 1.3) + plate(1280, 656, "#8a3a2a", 1.3)
    b += g(ell(0, 0, 70, 22, "#f4f0e6") + ell(0, -16, 52, 26, "#b8864a") + ell(26, -22, 18, 12, "#a07038") + path("M-52 -12 l-20 -12 l10 20 Z", "#a07038"), 790, 640, 1.2)  # the old hen
    b += cup(930, 654, 1.3) + cup(640, 656, 1.2)
    return b


# ---------------------------------------------------------------- 205
def b2_hold():
    b = vgrad(0, 0, W, H, "#1a120c", "#3a2616")
    for x in range(-100, W + 200, 220):
        b += path(f"M{x} 0 L{x+60} 0 L{x+60-90} 560 L{x-90} 560 Z", "#2a1a10", e=op(.7))
    b += rect(0, 130, W, 40, "#2a1a10") + rect(0, 540, W, 360, "#3a2a1c") + "".join(line(0, 560 + k * 60, W, 560 + k * 60, "#2a1c12", 3) for k in range(6))
    # rows of barrels in the far part
    for i in range(10):
        b += b2_barrel(120 + i * 150, 470 + (i % 2) * 18, .9, "#6a4628")
    for i in range(7):
        b += b2_barrel(180 + i * 220, 395, .8, "#5a3a22")
    b += glow(1000, 380, 520, "#ffc873", .35) + lantern(1000, 300, 1.0)
    b += glow(1280, 540, 360, "#ffc873", .3)
    # Tikhmenev (plump, kind), with a key chain, guarding the water cask
    b += b2_barrel(880, 800, 1.7, "#8a6038")
    b += officer(740, 810, 1.55, 1, wide=1.2, hair="#8a6a44", moust=None, coat=NAVY, arm=[(30, 50), (70, 30)], arm2=[(30, 70), (62, 60)])
        # sailors rolling a barrel
    b += sailor(280, 830, 1.35, 1, arm=[(30, 50), (92, 82)]) + sailor(1280, 820, 1.3, -1, arm=[(30, 56), (84, 76)]) + b2_barrel(1130, 836, 1.3, "#7a5230")
    b += faddeev(1450, 850, 1.25, -1, arm=[(26, 70), (50, 60)])
    return b


# ---------------------------------------------------------------- 206
def b2_water_request():
    b = cabin("#8a6a44", "#4a3220", True)
    b = b.replace('fill="#9fc2e0"', 'fill="#7a96ac"')
    b += rect(140, 450, 190, 14, "#4a3320") + rect(160, 464, 8, 90, "#4a3320") + rect(300, 464, 8, 90, "#4a3320")
    b += g(ell(0, 0, 54, 12, "#cfd6e4") + path("M-50 0 L-40 -34 L40 -34 L50 0 Z", "#e4e8ee"), 235, 450, 1) + path("M200 410 l20 -50 l24 0 l8 50", "none", "#b0b8c0", 6)
    b += faddeev(1380, 850, 1.3, -1, arm=[(26, 60), (50, 40)]) + g(path("M0 0 C-10 -40 -10 -70 0 -80 L44 -80 C54 -70 54 -40 44 0 Z", "#6a8aa0") + rect(10, -90, 26, 12, "#4a6a80"), 1240, 700, 1.1)
    b += goncharov(560, 860, 1.5, 1, arm=[(40, 60), (110, 100)], arm2=[(30, 70), (104, 108)], tilt=-4)
    b += officer(910, 860, 1.5, -1, wide=1.4, hair="#8a6a44", moust=None, arm=[(40, 60), (110, 100)], arm2=[(30, 70), (104, 108)], tilt=4)
    b += glow(740, 300, 300, "#ffd98a", .15)
    return b


# ---------------------------------------------------------------- 209
def b2_letter_cabin():
    b = cabin("#8a6a44", "#3a2618", True)
    # Kronborg through the window
    b += path("M1050 250 L1050 232 L1070 232 L1070 214 L1084 190 L1098 214 L1098 236 L1140 236 L1140 220 L1156 196 L1172 220 L1172 252 Z", "#6a8a76") + rect(1040, 250, 300, 8, "#4a6a58") + distant_ship(1260, 262, .35) + distant_ship(1200, 258, .25)
    b += glow(1180, 250, 350, "#ffe9b0", .18)
    b += rect(330, 520, 640, 24, "#5a3a20") + rect(370, 544, 30, 270, "#3a2414") + rect(900, 544, 30, 270, "#3a2414") + rect(330, 546, 640, 40, "#2e1c10")
    b += lamp(800, 520, 1.1, "#c8603c") + rect(500, 508, 150, 14, "#efe6d0", 2) + line(520, 512, 630, 512, "#8a7a68", 2) + g(path("M0 0 L50 -50 L58 -46 L8 6 Z", "#efe6d0"), 700, 520, 1)
    b += goncharov(520, 780, 1.35, 1, sit=True, seat="#4a3220", arm=[(40, 74), (96, 100)], arm2=[(30, 80), (84, 110)], tilt=10)
    b += rect(600, 440, 8, 10, "#000", 0, op(0))
    b += g(rect(0, 0, 200, 14, "#5a3a20") + rect(10, -80, 12, 80, "#5a3a20") + "".join(rect(30 + i * 36, -64, 28, 64, c) for i, c in enumerate(["#6a2a2a", "#2a3a5a", "#4a5a3a", "#6a5a2a", "#3a2a4a"])), 120, 420, 1.0)
    return b


# ---------------------------------------------------------------- 210
def b2_farewell_memory():
    b = wall("#8a5a3a", "#7a4a2e", "#3a2018", 640)
    b += window(1160, 160, 240, 330, ("#2a3a5a", "#6a7a9a"), rain=False, curtain="#6e2a34", garden=False)
    b += "".join(circ(1180 + (i * 53) % 210, 190 + (i * 71) % 270, 3, "#f4f4fa", op(.7)) for i in range(18))
    b += rug(760, 800, 620, "#5a2024")
    b += glow(720, 520, 640, "#ffc873", .3)
    # table with samovar
    b += rect(520, 560, 460, 20, "#5a3a20") + rect(540, 580, 24, 150, "#3a2414") + rect(940, 580, 24, 150, "#3a2414") + samovar(640, 560, 1.1) + cup(800, 560, 1.2) + cup(870, 562, 1.2) + candle(940, 560, 1.0)
    b += woman(250, 800, 1.35, 1, dress="#4a6a8a", sit=True, seat="#5a2a2a", hair="#6a4a2a", arm=[(20, 60), (80, 90)]) 
    b += woman(1010, 800, 1.3, -1, dress="#6a3a4a", sit=True, seat="#5a2a2a", hair="#3a2a1c", arm=[(20, 60), (60, 80)])
    b += goncharov(480, 840, 1.5, -1, arm=[(30, 60), (70, 100)])
    b += g(path("M0 0 L40 -10 L38 -70 L-4 -76 Z", "#3a3a46") + rect(-10, -80, 60, 12, "#4a3a2a", 6), 400, 640, 1)  # travelling bag
    b += g(path("M-80 0 L80 0 L70 -30 L-70 -30 Z", "#1c1c22") + ell(0, -34, 70, 20, "#2a2a30"), 640, 400, 0.0)
    return b


# ---------------------------------------------------------------- 211
def b2_letters_london():
    b = wall("#6a5a44", "#5a4a36", "#3a2a1e", 640)
    b += window(1010, 150, 280, 330, ("#7a7a74", "#a8a498"), rain=True, curtain="#4a2a2a", garden=False)
    # fireplace
    b += rect(190, 260, 380, 400, "#4a3a30") + rect(230, 360, 300, 300, "#1a1210") + rect(170, 240, 420, 34, "#6a5a4a", 4) + glow(380, 580, 360, "#ff8a3a", .55)
    b += path("M300 660 Q340 560 380 640 Q420 540 450 660 Z", "#ff9a3a") + path("M330 660 Q360 600 390 650 Q410 610 430 660 Z", "#ffd25a")
    b += line(260, 640, 500, 640, "#2a1c14", 8)
    b += candle(500, 240, .9) + frame(260, 100, 240, 100, "#5a6a70")
    # armchair with Goncharov reading letters
    b += rug(700, 820, 520, "#4a2024")
    b += goncharov(780, 810, 1.45, -1, sit=True, seat="#6a2a2a", arm=[(24, 60), (66, 92)], arm2=[(20, 70), (56, 104)], tilt=-8)
    b += g(rect(-34, -20, 68, 46, "#efe6d0", 2) + line(-24, -6, 24, -6, "#8a7a68", 2) + line(-24, 6, 24, 6, "#8a7a68", 2), 690, 590, 1, 1)
    b += g(rect(0, 0, 120, 12, "#5a3a20") + rect(10, 12, 10, 90, "#3a2414") + rect(100, 12, 10, 90, "#3a2414") + cup(60, 0, 1.0) + g(rect(-24, -20, 48, 20, "#efe6d0", 2), 20, -4, 1), 1020, 700, 1.1)
    return b


# ---------------------------------------------------------------- 215
def b2_wellington_funeral():
    b = vgrad(0, 0, W, 460, "#7a7e86", "#b8b8b4")
    # buildings both sides in perspective, shuttered
    for sgn, x0 in ((1, 0), (-1, W)):
        for i in range(5):
            xa = x0 + sgn * (i * 150)
            hh = 520 - i * 56
            b += rect(min(xa, xa + sgn * 150), 460 - hh + i * 30, 150, hh, ["#8a6a56", "#7a6a5a", "#9a7a62", "#6a5a50", "#8a7a68"][i], 0)
            for wx in range(int(min(xa, xa + sgn * 150)) + 20, int(min(xa, xa + sgn * 150)) + 130, 50):
                for wy in range(int(460 - hh + i * 30) + 30, 380, 76):
                    b += rect(wx, wy, 26, 44, "#1c1a1e") + rect(wx - 4, wy - 4, 34, 6, "#3a3a40")
            b += rect(min(xa, xa + sgn * 150), 400, 150, 70, "#2a2a30", 0, op(.8)) + "".join(rect(min(xa, xa + sgn * 150) + 12 + k * 46, 410, 34, 56, "#15151a") for k in range(3))
            b += path(f"M{min(xa, xa+sgn*150)} {460-hh+i*30} l150 0 l0 14 l-150 0 Z", "#101014", e=op(.85))
    b += rect(0, 460, W, 440, "#6a665e") + path("M560 460 L1040 460 L1600 900 L0 900 Z", "#75716a")
    # black draperies and flags
    b += "".join(path(f"M{x} 150 q30 70 60 0 q30 70 60 0 q30 70 60 0", "none", "#0e0e12", 18) for x in (60, 1220))
    # troops
    for i in range(8):
        xx = 640 + i * 46 - (i % 2) * 8
        b += g(rect(-9, -90, 18, 60, "#a8342e", 3) + rect(-9, -30, 18, 30, "#e8e6e2") + circ(0, -100, 9, "#d9a98a") + path("M-11 -104 L-9 -128 L9 -128 L11 -104 Z", "#1c1814") + line(14, -100, 14, -30, "#2a2a30", 3), xx, 580, 1)
    for i in range(8):
        b += g(rect(-9, -90, 18, 60, "#a8342e", 3) + rect(-9, -30, 18, 30, "#e8e6e2") + circ(0, -100, 9, "#d9a98a") + path("M-11 -104 L-9 -128 L9 -128 L11 -104 Z", "#1c1814"), 660 + i * 46, 700, 1.2)
    # the hearse
    hz = g(rect(-200, -60, 400, 40, "#15151a", 4) + rect(-170, -150, 340, 94, "#1c1c22", 4) + rect(-160, -270, 320, 120, "#232328", 6) + rect(-170, -290, 340, 26, "#0e0e12", 6) + "".join(path(f"M{px} -290 q10 -50 20 -60 q-4 30 -2 60 Z", "#f4f4f4") for px in (-150, -50, 50, 140)) + "".join(rect(px, -140, 6, 90, GOLD) for px in (-120, -40, 40, 120)) + circ(-120, -20, 44, "#15151a") + circ(120, -20, 44, "#15151a") + circ(-120, -20, 20, GOLD, op(.5)) + circ(120, -20, 20, GOLD, op(.5)), 800, 700, 1.0)
    b += hz
    # the crowd, in front
    b += b2_crowd(31, 720, 880, 18, 0, W, .8, 1.15, .3, avoid=(440, 1180))
    b += goncharov(1260, 900, 1.5, -1, kind="blue", arm=[(30, 60), (60, 40)], arm2=[(20, 70), (50, 60)])
    return b


# ---------------------------------------------------------------- 216
def b2_bus(x, y, s=1.0, flip=1, col="#a8342e"):
    b = rect(-210, -170, 420, 150, col, 10) + rect(-190, -150, 90, 70, "#e8d8a0", 4) + rect(-70, -150, 90, 70, "#e8d8a0", 4) + rect(50, -150, 90, 70, "#e8d8a0", 4) + rect(-210, -190, 420, 24, "#5a2020", 6)
    b += rect(-200, -250, 400, 62, "#c8442e", 6) + "".join(rect(-190 + k * 80, -240, 60, 40, "#efe6d0", 3) for k in range(5))
    b += circ(-130, -20, 40, "#2a1c14") + circ(130, -20, 40, "#2a1c14") + circ(-130, -20, 16, "#c8a050") + circ(130, -20, 16, "#c8a050")
    b += g(horse(0, 0, 1, 1, "#7a5238"), 340, 0, .55) + g(horse(0, 0, 1, 1, "#5a3a24"), 290, 0, .55)
    for k, px in enumerate((-160, -100, -30)):
        b += circ(px, -266, 11, "#c89a7a") + rect(px - 10, -262, 20, 20, "#2a2a34")
    return g(b, x, y, s, flip)


def b2_street_walk():
    b = vgrad(0, 0, W, 420, "#9aa8b4", "#d8d4c4") + cloud(400, 110, 2, "#e8e4da", .7)
    for i, (x, w, h, c) in enumerate([(0, 280, 560, "#9a7a62"), (280, 240, 500, "#8a6a58"), (520, 260, 540, "#a88a6a"), (1100, 240, 520, "#8a7a68"), (1340, 270, 580, "#9a7a62")]):
        b += rect(x, 440 - h + 100, w, h, c) + "".join(rect(x + 24 + a * 48, 440 - h + 130 + bb * 76, 28, 46, "#2a2a34") for a in range(max(1, int(w / 48) - 1)) for bb in range(int((h - 190) / 76)))
    b += rect(0, 440, W, 460, "#7a7468") + "".join(line(800, 440, x, H, "#6a645a", 3, op(.5)) for x in range(-400, 2000, 200))
    b += rect(0, 440, W, 8, "#5a544a")
    # shop fronts on the left with signs without text
    b += rect(0, 420, 500, 70, "#3a2a24") + rect(40, 436, 150, 40, "#c8a850") + rect(240, 436, 190, 40, "#4a6a5a") + rect(0, 490, 500, 14, "#2a1c14")
    b += b2_bus(1050, 620, .9, -1)
    b += g(rect(-30, -140, 8, 140, "#2a2a30") + rect(-60, -150, 70, 8, "#2a2a30"), 460, 620, 1)  # post
    b += b2_crowd(77, 560, 700, 7, 0, W, .55, .75, .3)
    # a cab
    cab = rect(-70, -100, 140, 90, "#1c1c22", 8) + rect(-50, -86, 60, 44, "#e8d8a0", 3) + circ(-44, -4, 28, "#2a1c14") + circ(44, -4, 28, "#2a1c14") + circ(-44, -4, 10, GOLD) + circ(44, -4, 10, GOLD) + rect(30, -150, 8, 50, "#1c1c22") + circ(34, -150, 14, "#1c1c22")
    b += g(cab, 280, 610, .9) + horse(480, 610, .5, 1, "#3a2a22")
    # a flower seller / apple vendor
    b += g(rect(0, -70, 130, 70, "#7a5230", 4) + "".join(circ(16 + k * 22, -78 + (k % 2) * 4, 12, c) for k, c in enumerate(["#c8442e", "#e8b83a", "#c8442e", "#7aa04a", "#e8b83a"])), 1450, 780, 1.2)
    b += woman(1380, 800, 1.1, 1, dress="#4a5a6a", hair="#3a2a1c", style="scarf")
    b += goncharov(780, 890, 1.55, 1, arm=[(18, 66), (-10, 110)], arm2=[(40, 60), (66, 86)])
    b += g(line(0, 0, 0, -130, "#2a1c14", 6) + circ(0, -134, 8, GOLD), 880, 870, 1)
    return b


# ---------------------------------------------------------------- 217
def b2_abbey():
    b = vgrad(0, 0, W, H, "#4a4a58", "#8a8678")
    # nave: receding pointed arches
    for k in range(7):
        s = 1 - k * .12
        cx = 800
        wd = 620 * s
        top = 120 + k * 56
        base = 760 - k * 40
        col = "#8a8474" if k % 2 else "#a09a88"
        b += path(f"M{cx-wd} {base} L{cx-wd} {top+190} Q{cx-wd} {top+40} {cx} {top-80} Q{cx+wd} {top+40} {cx+wd} {top+190} L{cx+wd} {base} L{cx+wd*.62:.0f} {base} L{cx+wd*.62:.0f} {top+210} Q{cx+wd*.62:.0f} {top+70} {cx} {top-30} Q{cx-wd*.62:.0f} {top+70} {cx-wd*.62:.0f} {top+210} L{cx-wd*.62:.0f} {base} Z", col, e=op(.9))
    b += path("M440 760 L440 470 Q440 330 800 250 Q1160 330 1160 470 L1160 760 Z", "#3e3e4a", e=op(.75)) + path("M560 760 L560 520 Q560 430 800 380 Q1040 430 1040 520 L1040 760 Z", "#2e2e3a", e=op(.8))
    b += rect(0, 760, W, 140, "#6a645a") + "".join(rect(i * 100, 760, 98, 140, "#7a746a" if (i + j) % 2 else "#625c52") for i in range(0, 16) for j in (0,))
    # high window with shaft of light
    b += path("M730 160 Q800 90 870 160 L870 300 L730 300 Z", "#f0e4b0") + glow(800, 230, 260, "#fff2c0", .55) + path("M700 300 L900 300 L1180 800 L420 800 Z", "#fff6d0", e=op(.1))
    # tombs and statues
    b += rect(150, 560, 200, 200, "#cfc9b8", 4) + path("M180 560 Q250 440 320 560 Z", "#dcd6c4") + rect(1250, 560, 210, 200, "#cfc9b8", 4) + path("M1280 560 Q1355 430 1430 560 Z", "#dcd6c4")
    b += g(ell(0, -170, 20, 22, "#e4dfd0") + path("M-26 -150 L26 -150 L38 0 L-38 0 Z", "#e4dfd0") + rect(-46, 0, 92, 30, "#bdb6a2", 3), 330, 790, 1.3)
    b += g(ell(0, -170, 20, 22, "#e4dfd0") + path("M-26 -150 L26 -150 L38 0 L-38 0 Z", "#e4dfd0") + rect(-46, 0, 92, 30, "#bdb6a2", 3), 1200, 790, 1.2)
    # visitors
    b += goncharov(660, 870, 1.35, 1, arm=[(10, 60), (16, 110)], arm2=[(40, 20), (50, -40)])
    b += englishwoman(900, 860, 1.0, -1, dress="#3a3a4e") + englishman(1000, 850, 1.1, -1, hat=False, coat="#1c1c22", arm=[(20, 40), (40, -20)])
    b += g(rect(-4, -40, 8, 40, "#2a1c14"), 0, 0, 0)
    return b


# ---------------------------------------------------------------- 218
def b2_shops():
    b = vgrad(0, 0, W, H, "#1c1a2e", "#2e2830")
    b += rect(0, 0, W, 90, "#15121a") + path("M0 90 Q400 170 800 90 T1600 90 L1600 60 L0 60 Z", "#6a2a30")
    # big lit window
    b += rect(120, 190, 1040, 520, "#3a2a1c", 8) + vgrad(140, 210, 1000, 480, "#ffd98a", "#e8b868") + glow(640, 450, 700, "#ffe9b0", .5)
    b += rect(140, 540, 1000, 14, "#6a4a2a") + rect(140, 380, 1000, 12, "#6a4a2a")
    # goods: hats, rolls of cloth, silver, clocks
    for i in range(6):
        b += b2_hat(210 + i * 100, 380, .9, ["#15151a", "#3a2a1c", "#15151a", "#4a3a2a", "#15151a", "#2a3a4a"][i])
    for i in range(7):
        b += rect(190 + i * 140, 440, 90, 100, ["#a8342e", "#2e4a7a", "#e8d8a0", "#3a6a4a", "#6a3a6a", "#c8884a", "#4a6a8a"][i], 6) + line(190 + i * 140, 470, 280 + i * 140, 470, "#ffffff", 3, op(.4))
    for i in range(5):
        b += rect(200 + i * 200, 590, 60, 100, "#d8d4c8", 6) + circ(230 + i * 200, 630, 22, "#c8a040") + path(f"M{230+i*200} 630 l0 -14 M{230+i*200} 630 l12 6", "none", "#2a2a30", 3)
    b += rect(1160, 190, 20, 520, "#3a2a1c")
    b += rect(120, 710, 1040, 40, "#3a2a1c") + rect(0, 750, W, 150, "#4a463e") + "".join(line(0, 750 + k * 36, W, 750 + k * 36, "#3a362e", 2) for k in range(5))
    # people
    b += goncharov(1260, 870, 1.5, -1, arm=[(30, 56), (60, 40)], arm2=[(20, 70), (-10, 100)])
    b += man(1500, 880, 1.35, -1, coat="#2e2a3a", trousers="#2a2a30", hair="#b8b4a8", style="bald", apron=True, arm=[(30, 56), (70, 20)])
    b += g(rect(0, -70, 60, 70, "#c8a870", 3) + line(0, -35, 60, -35, "#8a6a40", 3) + line(30, -70, 30, 0, "#8a6a40", 3), 1040, 840, 1.1) + g(rect(0, -50, 80, 50, "#d8c898", 3) + line(0, -26, 80, -26, "#8a6a40", 3), 1130, 848, 1)
    b += lantern(1180, 150, .9)
    return b


# ---------------------------------------------------------------- 220
def b2_english_dinner():
    b = rect(0, 0, W, 640, "#5a3a24") + "".join(rect(x, 0, 6, 640, "#3a2414", 0, op(.7)) for x in range(0, W, 120)) + rect(0, 560, W, 80, "#3a2414") + rect(0, 640, W, 260, "#3a281c")
    b += rect(80, 120, 280, 220, "#2a1a10", 6) + rect(94, 134, 252, 192, "#6a7a8a") + line(220, 134, 220, 326, "#2a1a10", 8) + line(94, 230, 346, 230, "#2a1a10", 8)
    b += frame(1250, 150, 220, 160, "#6a5a3a") + frame(1030, 130, 140, 190, "#4a5a60")
    b += lantern(800, 120, 1.2) + line(800, 0, 800, 70, "#2e2418", 4) + glow(700, 540, 700, "#ffc873", .35)
    # far table with a newspaper reader
    b += rect(1180, 520, 300, 18, "#4a2e1c") + rect(1210, 538, 14, 120, "#3a2414") + rect(1430, 538, 14, 120, "#3a2414")
    b += man(1340, 700, 1.1, -1, sit=True, coat="#3a3a40", trousers="#2a2a30", hair="#8a7a66", beard=("#8a7a66", 40), seat="#4a2e1c", arm=[(24, 74), (60, 40)], arm2=[(22, 80), (56, 50)])
    b += rect(1250, 440, 90, 90, "#efe6d0", 3, 'transform="rotate(-8 1290 480)"') + g(rect(-18, -24, 36, 24, "#c8a050", 6), 1460, 520, 1)
    # main table
    b += goncharov(430, 820, 1.5, 1, sit=True, seat="#4a2e1c", arm=[(30, 76), (100, 100)], arm2=[(20, 84), (90, 112)])
    b += rect(300, 590, 760, 26, "#7a5230") + rect(300, 616, 760, 210, "#efe9dc") + path("M300 616 L1060 616", "none", "#cfc6b0", 4)
    b += g(ell(0, 0, 110, 28, "#dfe3ea") + ell(0, -8, 84, 20, "#f8f6ee") + path("M-70 -14 C-70 -50 70 -50 70 -14 Z", "#8a3a22") + path("M-60 -22 C-30 -40 30 -40 60 -22", "none", "#b86a3a", 6), 640, 592, 1.2)  # roast
    b += g(ell(0, 0, 70, 18, "#dfe3ea") + path("M-50 -4 C-50 -70 50 -70 50 -4 Z", "#d8b070") + path("M-50 -4 C-50 -30 50 -30 50 -4", "none", "#8a5a30", 4) + path("M-8 -64 q-12 -20 4 -40 M12 -66 q12 -20 -4 -40", "none", "#ffffff", 4, op(.5)), 920, 592, 1.2)  # pudding
    b += g(path("M0 0 L0 -90 Q22 -108 44 -90 L44 0 Z", "#6a8a4a") + rect(-4, -110, 52, 20, "#f4f0e6", 6), 380, 592, 1) + cup(1000, 592, 1.2)
    b += man(1050, 850, 1.4, -1, coat="#1c1c22", trousers="#1c1c22", hair="#9a8a74", style="bald", apron=True, arm=[(26, 60), (60, 28)], arm2=[(20, 70), (-10, 90)])
    return b


# ---------------------------------------------------------------- 221
def b2_exhibition():
    b = vgrad(0, 0, W, 540, "#cfd8e0", "#f0ede0")
    for k in range(9):
        b += path(f"M{200*k-100} 0 Q{200*k} 160 {200*k+100} 0", "none", "#3a4a58", 6)
    b += "".join(line(0, 80 + k * 70, W, 80 + k * 70, "#8aa0b0", 2, op(.5)) for k in range(7)) + "".join(line(x, 0, x, 540, "#8aa0b0", 2, op(.5)) for x in range(0, W, 100))
    b += rect(0, 540, W, 360, "#8a8478") + "".join(line(0, 560 + k * k * 8, W, 560 + k * k * 8, "#6a645a", 2, op(.5)) for k in range(7))
    b += "".join(rect(x, 100, 18, 440, "#2a3a48") for x in (120, 520, 1080, 1480))
    # incubator on a stand
    b += rect(300, 560, 520, 40, "#5a3a20") + rect(330, 600, 24, 200, "#3a2414") + rect(750, 600, 24, 200, "#3a2414")
    b += rect(340, 420, 440, 140, "#cfe6f0", 10, op(.55)) + rect(330, 410, 460, 14, "#6a4a2a", 6) + rect(330, 556, 460, 14, "#6a4a2a", 6)
    b += rect(346, 520, 428, 34, "#d8c068", 4)
    for i in range(7):
        b += g(ell(0, 0, 18, 14, "#f6e060") + circ(14, -10, 8, "#f6e060") + path("M22 -10 l8 3 l-8 3 Z", "#e08a2a"), 390 + i * 54, 545, 1.1)
    b += g(path("M-14 0 C-14 -26 14 -26 14 0 Z", "#f4f0e6") + path("M-14 0 l6 -8 l6 8 l6 -8 l6 8", "none", "#f4f0e6", 4), 590, 520, 1.1)
    # a pedestal with locks
    b += rect(1000, 640, 380, 28, "#6a4a2a") + rect(1020, 668, 24, 140, "#3a2414") + rect(1340, 668, 24, 140, "#3a2414")
    for i in range(3):
        b += g(rect(-28, -50, 56, 50, "#b8a050", 6) + circ(0, -26, 12, "#4a3a20") + rect(-3, -26, 6, 14, "#2a2010") + path("M-16 -50 q0 -26 16 -26 q16 0 16 26", "none", "#c8c4b8", 8), 1070 + i * 120, 640, 1.2)
    # visitors
    b += englishman(220, 880, 1.45, 1, arm=[(30, 60), (70, 40)])
    b += englishwoman(500, 890, 1.3, 1, dress="#6a4a5a") 
    b += englishman(880, 880, 1.35, -1, hat=True, coat="#33302a", hair="#8a7a66", arm=[(30, 60), (60, 20)])
    b += goncharov(1230, 890, 1.5, -1, arm=[(20, 70), (50, 100)], arm2=[(30, 56), (70, 30)], tilt=-4)
    b += child(660, 890, 1.6, 1, col="#6a8aa0")
    b += englishman(1500, 890, 1.35, -1, coat="#262a36", hair="#4a3a2c", hat=True)
    return b


# ---------------------------------------------------------------- the scenes
SCENES_2 = [
    ("I", 37, "201_book_of_shipwrecks", b2_shipwreck_book),
    ("I", 39, "202_derelict_ship", getattr(HK, "b2_derelict_ship", None) or (lambda: (_ for _ in ()).throw(ImportError("art_2h not written")))),
    ("I", 40, "203_fishermen_boats", b2_fishermen_boats),
    ("I", 42, "204_salt_beef_dinner", b2_salt_beef),
    ("I", 44, "205_hold_tikhmenev", b2_hold),
    ("I", 46, "206_water_request", b2_water_request),
    ("I", 48, "207_english_cliffs", getattr(HK, "b2_english_cliffs", None) or (lambda: (_ for _ in ()).throw(ImportError("art_2h not written")))),
    ("I", 49, "208_spithead_night", getattr(HK, "b2_spithead_night", None) or (lambda: (_ for _ in ()).throw(ImportError("art_2h not written")))),
    ("I", 54, "209_letter_at_the_sound", b2_letter_cabin),
    ("I", 55, "210_dry_eyed_farewell", b2_farewell_memory),
    ("I", 59, "211_letters_in_london", b2_letters_london),
    ("I", 60, "212_old_hulk_kemperdown", getattr(HK, "b2_hulk", None) or (lambda: (_ for _ in ()).throw(ImportError("art_2h not written")))),
    ("I", 61, "213_train_through_fields", getattr(HK, "b2_train_fields", None) or (lambda: (_ for _ in ()).throw(ImportError("art_2h not written")))),
    ("I", 62, "214_london_gaslight", getattr(HK, "b2_london_gaslight", None) or (lambda: (_ for _ in ()).throw(ImportError("art_2h not written")))),
    ("I", 64, "215_wellington_funeral", b2_wellington_funeral),
    ("I", 66, "216_london_street_walk", b2_street_walk),
    ("I", 68, "217_westminster_abbey", b2_abbey),
    ("I", 71, "218_shop_windows", b2_shops),
    ("I", 73, "219_london_evening_foggy", getattr(HK, "b2_london_evening", None) or (lambda: (_ for _ in ()).throw(ImportError("art_2h not written")))),
    ("I", 74, "220_english_dinner", b2_english_dinner),
    ("I", 76, "221_exhibition_tricks", b2_exhibition),
]

PART_ART_2 = {}

FIGURES_2 = [
    {"part": "I", "after": 40, "art": "203_fishermen_boats", "caption": "Off the Dogger Bank the frigate hears the cries of fishermen's boats", "caption_ru": "У Доггер-банки фрегат слышит крики с рыбацких лодок"},
    {"part": "I", "after": 49, "art": "208_spithead_night", "caption": "Night at Spithead, under the walls of Portsmouth", "caption_ru": "Ночь на Спитгедском рейде, у стен Портсмута"},
    {"part": "I", "after": 64, "art": "215_wellington_funeral", "caption": "London shuts its shops for the funeral of the Duke of Wellington", "caption_ru": "Лондон запер лавки в день похорон Веллингтона"},
    {"part": "I", "after": 69, "art": "217_westminster_abbey", "caption": "In Westminster Abbey, among the tombs of the great dead", "caption_ru": "В Вестминстерском аббатстве, среди гробниц великих мертвых"},
]

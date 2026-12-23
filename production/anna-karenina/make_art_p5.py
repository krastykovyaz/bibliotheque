#!/usr/bin/env python3
"""Anna Karenina, Part 5: the wedding, Italy, Levin's early marriage, Nikolai's death, Anna and Seryozha."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *

# ---------------------------------------------------------------- cast
def levin(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#5a4a3a"); k.setdefault("trousers", "#33302c")
    return man(x, y, s, flip, hair="#5a3a22", style="short", beard=("#5a3a22", 46), tall=1.04, wide=1.15, **k)

def kitty(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#e2b0c8")
    return woman(x, y, s * .96, flip, hair="#b88a58", style="bun", wide=.95, **k)

def anna(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#e8e0d0")
    return woman(x, y, s * 1.02, flip, hair="#1c1218", style="long", wide=1.12, **k)

def vronsky(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#6a6a5a"); k.setdefault("trousers", "#3a3a40")
    return man(x, y, s, flip, hair="#241812", style="short", moust="#241812", wide=1.12, **k)

def koznyshev(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3a3a46")
    return man(x, y, s, flip, hair="#7a6a5a", style="bald", beard=("#7a6a5a", 34), tall=1.06, wide=1.25, **k)

def seryozha(x, y, s=1.0, flip=1, **k):
    k.setdefault("col", "#4a6a9a")
    return child(x, y, s, flip, hair="#6a4a2c", **k)

def old_man(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2c4a3a")
    return man(x, y, s, flip, hair="#cfcac2", style="short", beard=("#cfcac2", 40), wide=1.0, tall=1.1, **k)

def chair(x, y, s=1.0, col="#4a2e1c", flip=1):
    return g(rect(-40, -90, 80, 14, col, 5) + rect(-38, -76, 10, 76, col) + rect(28, -76, 10, 76, col) + rect(-42, -200, 12, 118, col, 5), x, y, s, flip)

def snow_ground(y, c1="#e8eef4", c2="#c4d0dc"):
    return vgrad(0, y, W, H - y, c1, c2)

def shadow(x, y, rx):
    return ell(x, y, rx, rx * .1, "#00000038")

def bare_tree(x, base, h, col="#3a2e2a", seed=1, snow=True):
    r = R(seed); b = path(f"M{x-8} {base} L{x-3} {base-h*.5:.0f} L{x+3} {base-h*.5:.0f} L{x+9} {base} Z", col)
    def br(px, py, ang, ln, w, d):
        nonlocal b
        if d == 0 or ln < 12: return
        ex, ey = px + math.cos(ang) * ln, py - math.sin(ang) * ln
        b += line(px, py, ex, ey, col, w)
        for da in (-.5, .45):
            br(ex, ey, ang + da + r.uniform(-.15, .15), ln * .7, max(2, w * .65), d - 1)
    br(x, base - h * .5, 1.57, h * .32, 7, 5)
    return b

def stars(seed, n, y1=400):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, y1), r.uniform(1, 2.2), "#f6f2e0", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(n))

def church_exterior(x, base, s=1.0, wall_="#f0e8d8", dome="#3f7a5a"):
    b = rect(-170, -260, 340, 260, wall_) + rect(-186, -270, 372, 16, "#d8cdb6")
    b += "".join(path(f"M{px-20} -90 L{px-20} -190 Q{px} -230 {px+20} -190 L{px+20} -90 Z", "#4a4a5a") for px in (-110, 0, 110))
    b += rect(-200, -300, 400, 38, "#00000000")
    # central drum and dome
    b += rect(-62, -380, 124, 112, wall_) + "".join(path(f"M{px-9} -330 L{px-9} -366 Q{px} -378 {px+9} -366 L{px+9} -330 Z", "#4a4a5a") for px in (-36, 0, 36))
    b += path("M-76 -378 C-76 -480 76 -480 76 -378 Z", dome) + circ(0, -486, 11, "#d9a850") + line(0, -496, 0, -540, "#d9a850", 6) + line(-14, -520, 14, -520, "#d9a850", 5)
    # belfry on the right
    b += rect(150, -520, 70, 260, wall_) + path("M140 -520 L185 -610 L230 -520 Z", dome) + line(185, -610, 185, -660, "#d9a850", 5) + line(172, -640, 198, -640, "#d9a850", 4)
    b += path("M168 -470 L168 -420 Q185 -440 202 -420 L202 -470 Q185 -490 168 -470 Z", "#2a2a38")
    # small side domes
    for px in (-150, 150):
        b += path(f"M{px-30} -270 C{px-30} -330 {px+30} -330 {px+30} -270 Z", dome) + line(px, -322, px, -346, "#d9a850", 4)
    return g(b, x, base, s)

def pew_crowd(seed, x0, x1, y, n, s0=.3, cols=None):
    r = R(seed); cols = cols or ["#3a3a46", "#6a4a52", "#4a5a6a", "#7a5a3a", "#2c2c38", "#7a6a8a"]
    out = ""
    for i in range(n):
        x = r.uniform(x0, x1)
        out += (man(x, y + r.uniform(-6, 6), s0 * r.uniform(.9, 1.1), r.choice((1, -1)), coat=r.choice(cols), hair=r.choice(["#2a2020", "#5a4a3a", "#8a8070"])) if r.random() < .45
                else woman(x, y + r.uniform(-6, 6), s0 * r.uniform(.9, 1.1), r.choice((1, -1)), dress=r.choice(cols), hair=r.choice(["#2a2020", "#5a3a22", "#b89a5a", "#cfc9c0"])))
    return out

def sledge(x, y, s=1.0, flip=1, col="#2a3a4a"):
    b = path("M-120 -70 C-120 -30 -112 -16 -90 -14 L90 -14 C110 -16 118 -30 112 -76 Z", col) + path("M-130 -4 C-150 -4 -154 -34 -134 -42", "none", "#1c1c24", 6) + line(-126, -2, 120, -2, "#1c1c24", 7)
    b += rect(-100, -118, 48, 52, "#5a2a2a", 8) + path("M96 -70 L130 -110", "none", "#4a3a2a", 8)
    return g(b, x, y, s, flip)


# ---------------------------------------------------------------- 1. opener: Moscow church on a winter morning
def moscow_church_morning():
    b = vgrad(0, 0, W, 560, "#9fb4cc", "#f0d2b0", "#f6e4b8")
    b += ell(1180, 330, 130, 130, "#fbe6a8", op(.7)) + glow(1180, 330, 360, "#ffe6a0", .45)
    # far snowy roofs of Moscow
    r = R(7)
    for i in range(16):
        x = i * 112 - 40; hh = r.uniform(70, 150)
        b += rect(x, 520 - hh, 106, hh + 60, r.choice(["#c9b8a2", "#b8a894", "#d6c8b0", "#cfb8a0"])) + path(f"M{x-6} {520-hh} L{x+53} {520-hh-30} L{x+112} {520-hh} Z", "#e8eef4")
        for k in range(2): b += rect(x + 18 + k * 44, 520 - hh + 26, 18, 26, "#6a5a6a")
    b += snow_ground(520, "#eef2f6", "#b8c6d6")
    b += path("M0 640 C400 600 1100 610 1600 650 L1600 900 L0 900 Z", "#dfe6ee") + path("M400 900 C560 700 700 640 780 620 L900 620 C960 660 1100 760 1300 900 Z", "#cfd6e0")
    b += church_exterior(600, 600, 1.15)
    b += bare_tree(210, 700, 380, seed=3) + bare_tree(1380, 690, 330, seed=5) + bare_tree(1480, 720, 260, seed=8)
    # sledge with horse and driver by the fence, a lone man at the church door
    b += horse(1130, 760, .52, -1, "#4a3022") + sledge(1280, 770, .62, -1)
    b += shadow(1130, 764, 90)
    b += levin(690, 786, .44, 1, coat="#5a4a3a") + shadow(690, 790, 28)
    b += woman(380, 760, .34, 1, dress="#4a3a3a", hair="#6a5a4a", style="scarf") + man(310, 780, .36, 1, coat="#6a5a3a", hair="#4a3a2a")
    b += "".join(path(f"M{x} {y} q8 -8 16 0 q8 -8 16 0", "none", "#2a2a32", 3) for x, y in ((900, 150), (960, 120), (1030, 170), (860, 200)))
    return b

# ---------------------------------------------------------------- 2. the wedding day: hotel room with the bachelors
def hotel_bachelors():
    b = wall("#c9b48a", "#b89e6c", "#4a3226", 650)
    b += window(110, 150, 260, 330, sky=("#2a3248", "#4a4a62"), rain=False, curtain="#7a3a3a", garden=False) + stars(2, 6, 0)[:0]
    # wall clock
    b += circ(1260, 250, 60, "#4a2e1c") + circ(1260, 250, 50, "#f2ecd8") + line(1260, 250, 1260, 210, INK, 4) + line(1260, 250, 1288, 262, INK, 4) + circ(1260, 250, 5, INK)
    b += rug(800, 800, 620, "#7a3a38")
    b += table(800, 520, 520, 180, "#f2ecda")
    b += plate(640, 528, "#d89a4a") + plate(960, 534, "#b8602c", .9) + cup(760, 522) + cup(880, 526)
    for bx in (710, 850):
        b += rect(bx, 440, 22, 80, "#2a4a3a", 5) + rect(bx + 6, 420, 10, 24, "#2a4a3a")
    # four men
    b += chair(500, 740, 1.5) + koznyshev(500, 740, 1.15, 1, sit=True, arm=[(30, 58), (80, 60)])
    b += chair(1110, 740, 1.5, flip=-1) + man(1110, 740, 1.15, -1, coat="#4a4a5a", hair="#2a2018", style="short", beard=("#2a2018", 30), sit=True, arm=[(30, 58), (70, 62)])
    b += man(1290, 810, 1.0, -1, coat="#2a3a4a", hair="#3a3028", style="short", moust="#3a3028", arm=[(40, 50), (80, 20)])
    b += levin(300, 810, 1.1, 1, coat="#2a2a36", arm=[(20, 40), (70, 10)], arm2=[(-8, 62), (4, 112)])
    # the forgotten shirt: a white shirt laid out on a chair at the left
    b += chair(160, 800, 1.2) + path("M110 640 L140 618 L170 640 L200 618 L216 700 L190 706 L186 770 L134 770 L132 706 L106 700 Z", "#f4f0e6", "#c8c2b4", 3)
    b += glow(800, 360, 320, "#ffc873", .25)
    return b

# ---------------------------------------------------------------- 3. the lit church, the crowd outside
def church_crowd_night():
    b = vgrad(0, 0, W, 560, "#141a30", "#27304a", "#3a3e5a") + stars(4, 80, 300)
    b += snow_ground(520, "#3a4258", "#1c2236")
    # church front: lit windows
    b += rect(250, 150, 1100, 430, "#d9cdb0") + rect(230, 130, 1140, 28, "#b8a98a")
    b += path("M700 150 C700 40 900 40 900 150 Z", "#3f7a5a") + line(800, 60, 800, 6, "#d9a850", 6) + line(786, 28, 814, 28, "#d9a850", 5)
    for px in (330, 470, 610, 990, 1130, 1270):
        b += glow(px, 340, 130, "#ffc873", .55) + path(f"M{px-40} 520 L{px-40} 300 Q{px} 240 {px+40} 300 L{px+40} 520 Z", "#ffd27a") + line(px, 260, px, 520, "#7a5a30", 4) + line(px - 40, 400, px + 40, 400, "#7a5a30", 4)
    b += rect(700, 330, 200, 250, "#6a3a24") + path("M690 330 Q800 250 910 330 Z", "#4a2a1c") + glow(800, 540, 200, "#ffc873", .5) + rect(740, 430, 120, 150, "#ffd27a", 4)
    # steps and a policeman
    b += rect(640, 570, 320, 18, "#aeb4be") + rect(610, 588, 380, 18, "#9aa0ac")
    b += man(1020, 660, .62, -1, coat="#2c3a5a", trousers="#2a2a34", hair="#2a2018", moust="#2a2018") + glow(1020, 520, 120, "#fff0c0", .3)
    # crowd, pressed to the windows and the door
    b += pew_crowd(11, 280, 640, 700, 14, .5) + pew_crowd(12, 960, 1360, 700, 14, .5) + pew_crowd(13, 640, 960, 740, 10, .56)
    # carriages along the street
    for i, cx in enumerate((220, 420, 1150, 1360)):
        b += shadow(cx, 836, 120) + horse(cx - 60, 830, .5, 1, ["#2a1c14", "#5a3a24", "#3a3a3a", "#6a4a2a"][i]) + path(f"M{cx+10} 760 L{cx+170} 760 L{cx+176} 830 L{cx} 830 Z", "#1c1c28") + rect(cx + 30, 722, 120, 40, "#1c1c28", 8) + rect(cx + 44, 730, 40, 24, "#ffd27a", 3)
        b += circ(cx + 30, 836, 26, "#2a2a32") + circ(cx + 150, 836, 26, "#2a2a32") + circ(cx + 30, 836, 20, "none", 'stroke="#6a6a72" stroke-width="3"')
    b += "".join(circ(x, y, 3, "#fff", op(.7)) for x, y in R(3).sample([(R(5).uniform(0, W), R(6).uniform(0, H)) for _ in range(60)], 60))
    return b

# ---------------------------------------------------------------- 4. the crowning on the rose silk
def crowning():
    b = rect(0, 0, W, H, "#4a2418")
    # iconostasis: gold and red
    b += rect(0, 0, W, 560, "#7a2a22")
    for i in range(8):
        px = 60 + i * 200
        b += rect(px, 70, 150, 220, "#d9a850", 6) + rect(px + 12, 82, 126, 196, "#8a2e28") + ell(px + 75, 160, 32, 44, "#5a3a24") + circ(px + 75, 126, 20, "#e4b89a") + glow(px + 75, 126, 70, "#ffd27a", .4)
        b += rect(px, 330, 150, 190, "#d9a850", 6) + rect(px + 12, 342, 126, 166, "#6a2a30") + ell(px + 75, 420, 28, 40, "#4a3a5a") + circ(px + 75, 390, 18, "#e4b89a")
    b += rect(0, 540, W, 24, "#d9a850")
    # royal doors, center
    b += rect(700, 130, 200, 410, "#c89a42") + rect(715, 145, 82, 380, "#7a2a22") + rect(803, 145, 82, 380, "#7a2a22") + path("M700 130 Q800 50 900 130 Z", "#d9a850")
    # floor: stone slabs, the rose silk carpet
    b += vgrad(0, 560, W, 340, "#b8a888", "#5a4a3a")
    b += path("M610 600 L990 600 L1120 900 L480 900 Z", "#e6a0b4") + path("M640 620 L960 620 L1050 880 L550 880 Z", "#f0b8c6", e=op(.6))
    # chandeliers
    for px in (360, 800, 1240):
        b += line(px, 0, px, 70, "#d9a850", 4) + glow(px, 140, 180, "#ffd27a", .7) + ell(px, 90, 90, 12, "#d9a850") + "".join(path(f"M{px+d} 90 q0 -14 0 -24", "none", "#ffe9a0", 6) + circ(px + d, 62, 7, "#ffe9a0") for d in (-80, -40, 0, 40, 80))
    for px in (150, 1450):
        b += rect(px - 8, 520, 16, 180, "#c89a42") + glow(px, 520, 90, "#ffd27a", .6) + path(f"M{px} 470 C{px+14} 494 {px+8} 508 {px} 510 C{px-8} 508 {px-14} 492 {px} 470 Z", "#ffd04a")
    # priest, deacon
    b += man(800, 740, .96, 1, coat="#d9a850", trousers="#8a6a28", hair="#6a5a4a", style="long", beard=("#6a5a4a", 52), arm=[(26, 40), (60, 8)], arm2=[(-6, 40), (24, 20)])
        # the couple
    b += levin(700, 870, 1.08, 1, coat="#1c1c28", trousers="#1c1c28", arm=[(30, 60), (60, 30)])
    b += kitty(900, 870, 1.08, -1, dress="#f6f0e6", arm=[(26, 60), (50, 46)])
    b += path("M880 438 C846 452 850 560 856 650 C890 680 930 690 960 650 C940 560 930 470 900 440 Z", "#f6f4f0", e=op(.7))   # veil
    # crowns held over their heads by the best men
    b += man(620, 880, .96, 1, coat="#2a3a4a", hair="#3a3028", moust="#3a3028", arm=[(40, 30), (100, -70)]) + path("M680 506 l8 -14 l8 14 l8 -14 l8 14 l8 -14 l8 14 z", "#e8c458")
    b += man(1000, 870, .96, -1, coat="#3a3a46", hair="#6a5a4a", style="bald", arm=[(40, 30), (100, -70)]) + path("M926 506 l8 -14 l8 14 l8 -14 l8 14 z", "#e8c458")
    b += pew_crowd(21, 40, 380, 900, 8, .52) + pew_crowd(22, 1220, 1560, 900, 8, .52)
    return b

# ---------------------------------------------------------------- 5. the little Italian town, Anna and Vronsky arrive
def italian_town():
    b = vgrad(0, 0, W, 520, "#6aa6d8", "#a8d0e8", "#f6ecc8")
    b += cloud_(300, 150, 1.0) + cloud_(1180, 100, .8)
    b += hill(430, "#8aa0b8", 3, 20) + hill(480, "#6a8a70", 5, 26)
    # the town on the hill: terracotta roofs, a campanile, cypresses
    r = R(9)
    for i in range(18):
        x = 120 + i * 78 + r.uniform(-14, 14); y0 = 470 - (i % 5) * 18 - r.uniform(0, 30); hh = r.uniform(70, 120)
        b += rect(x, y0 - hh, 70, hh + 160, r.choice(["#f0dcb4", "#e8c89a", "#f4e8cc", "#dcb48a"])) + path(f"M{x-6} {y0-hh} L{x+35} {y0-hh-26} L{x+76} {y0-hh} Z", r.choice(["#b45a3a", "#c4684a", "#a44a32"]))
        b += rect(x + 12, y0 - hh + 24, 14, 24, "#4a5a6a") + rect(x + 42, y0 - hh + 24, 14, 24, "#4a5a6a")
    b += rect(760, 180, 70, 300, "#f0dcb4") + path("M752 180 L795 112 L838 180 Z", "#b45a3a") + path("M776 240 L776 290 Q795 270 814 290 L814 240 Q795 220 776 240 Z", "#3a4a5a")
    for px, hh in ((60, 300), (1520, 340), (1430, 260), (160, 240)):
        b += path(f"M{px} 640 C{px-30} 500 {px-14} {640-hh} {px} {640-hh-20} C{px+14} {640-hh} {px+30} 500 {px} 640 Z", "#2c4a34")
    # terrace in the foreground and the road
    b += rect(0, 640, W, 260, "#d8c8a4") + path("M0 640 L1600 640 L1600 668 L0 668 Z", "#b8a888")
    b += path("M360 900 C560 760 780 700 980 668 L1100 668 C1000 720 960 800 1020 900 Z", "#c4b490")
    b += rect(0, 640, W, 24, "#cdbd98") + "".join(rect(x, 596, 26, 64, "#e8dcc0", 4) + rect(x - 6, 588, 38, 14, "#d8cdb0", 3) for x in range(40, 1600, 190))
    # vine pergola and flowering pots
    b += "".join(ell(x, 790, 44, 26, c) + rect(x - 28, 790, 56, 50, "#b4603c", 6) for x, c in ((120, "#d95a6a"), (1480, "#f0a8b8"), (1370, "#d95a6a")))
    # the arriving couple, small, from the carriage; the hotel door left-center
    b += rect(420, 520, 220, 150, "#f4e8cc") + rect(400, 500, 260, 30, "#b45a3a") + rect(480, 560, 60, 100, "#5a3a2a") + rect(560, 570, 50, 50, "#4a5a6a")
    b += shadow(900, 800, 50) + anna(900, 800, .62, -1, dress="#e8e2d2", arm=[(14, 60), (30, 100)]) + path("M860 560 C870 520 940 520 950 560 Z", "#c8604a")
    b += vronsky(1010, 820, .66, -1, coat="#cfc6b0", trousers="#c4bca6") + shadow(1010, 824, 50)
    b += man(560, 700, .5, 1, coat="#1c1c24", hair="#241812", moust="#241812", arm=[(14, 40), (30, 60)], apron=True)    # the waiter at the door
    return b

def cloud_(x, y, s, col="#fbf6ea"):
    return g(ell(0, 0, 150, 30, col) + ell(-50, -24, 70, 34, col) + ell(40, -32, 80, 40, col) + ell(100, -10, 60, 26, col), x, y, s, 1, op(.92))

# ---------------------------------------------------------------- 6. the old palazzo
def palazzo():
    b = rect(0, 0, W, H, "#d6c19a")
    # coffered ceiling with fresco
    b += rect(0, 0, W, 200, "#e8d8b0") + "".join(rect(x, 14, 232, 160, "#cfb988", 4) + ell(x + 116, 94, 80, 54, "#9ab8c8") + ell(x + 90, 80, 30, 14, "#f0e6d0") for x in range(20, W, 258))
    b += rect(0, 196, W, 16, "#c89a42")
    # fresco panels on the wall
    b += rect(80, 240, 400, 330, "#9a7a52", 6) + rect(94, 254, 372, 302, "#7a9a8a") + path("M94 480 Q250 400 330 450 T466 420 L466 556 L94 556 Z", "#4a6a5a") + circ(360, 330, 36, "#f0d890") + g(woman(0, 0, 1, 1, dress="#c8a0a8", hair="#6a4a32", style="bun"), 220, 540, .8)
    # tall window, yellow damask drapes, Italian light
    b += window(1000, 250, 300, 380, sky=("#6aa6d8", "#f6ecc8"), rain=False, curtain="#d4a840", garden=True) + glow(1150, 440, 380, "#fff0c0", .35)
    # mosaic floor, perspective
    b += vgrad(0, 640, W, 260, "#a8947a", "#5a4a3a") + "".join(line(800 + (x - 800) * .5, 640, x, H, "#6a5a42", 3, op(.5)) for x in range(-600, 2300, 150))
    b += "".join(path(f"M0 {y} L1600 {y}", "none", "#6a5a42", 2, op(.4)) for y in (690, 760, 850))
    b += rug(760, 800, 520, "#7a3a38")
    # console with a vase, a column of books
    b += rect(560, 560, 200, 16, "#4a2e1c") + rect(580, 576, 14, 80, "#4a2e1c") + rect(726, 576, 14, 80, "#4a2e1c") + path("M630 560 C610 510 620 470 640 450 L660 450 C680 470 690 510 670 560 Z", "#4a7a9a") + path("M650 450 C640 410 660 392 664 380", "none", "#4a7a3a", 5) + circ(676, 376, 14, "#f0a8b8")
    # Vronsky painting at an easel (hat and plaid in medieval fashion), Anna reading in an armchair
    b += g(line(-60, 0, -10, -300, "#6a4a2c", 8) + line(60, 0, 10, -300, "#6a4a2c", 8) + line(0, 0, 0, -260, "#6a4a2c", 8) + rect(-70, -330, 140, 110, "#f0e6d0", 3) + path("M-60 -236 Q-20 -290 20 -250 T64 -250 L64 -226 L-60 -226 Z", "#6a8a5a"), 330, 790, 1.5)
    b += vronsky(470, 850, 1.1, -1, coat="#4a3a3a", trousers="#3a3a40", arm=[(24, 60), (60, 20)], arm2=[(10, 60), (36, 30)]) + g(path("M436 424 C440 400 490 396 494 420 L520 424 L430 428 Z", "#3a2a24"), 0, 44) + path("M430 540 C470 520 510 540 520 620 L460 600 Z", "#a85a3a", e=op(.9))
    b += g(rect(-70, -120, 150, 36, "#6a2a30", 14) + rect(-70, -250, 28, 160, "#6a2a30", 12) + rect(-52, -110, 130, 110, "#7a3238", 14), 1000, 860, 1.4, -1)
    b += anna(1030, 860, 1.12, -1, dress="#f0ece0", sit=True, arm=[(30, 40), (60, 16)], arm2=[(-4, 58), (20, 66)])
    b += g(rect(-10, -6, 46, 34, "#7a2a2a", 3) + rect(-8, -2, 42, 26, "#f4efe2", 2), 1090, 650, 1.0)
    return b

# ---------------------------------------------------------------- 7. Mikhailov's studio
def mikhailov_studio():
    b = rect(0, 0, W, H, "#8a8478")
    # big north skylight and wall
    b += rect(0, 0, W, 620, "#bdb7aa") + path("M300 0 L1300 0 L1200 200 L400 200 Z", "#e6eef4") + glow(800, 150, 600, "#f0f6fa", .55)
    b += vgrad(0, 620, W, 280, "#7a6a54", "#3a2e24") + "".join(line(800 + (x - 800) * .5, 620, x, H, "#2a2018", 3, op(.4)) for x in range(-600, 2300, 150))
    # the great canvas on an easel (abstract figure group, no detail)
    b += rect(430, 230, 520, 420, "#5a4a3a", 6) + rect(446, 246, 488, 388, "#b0a890")
    b += path("M446 520 Q690 430 934 500 L934 634 L446 634 Z", "#8a7a62") + rect(530, 330, 70, 200, "#e8e0d0", 10) + circ(565, 310, 28, "#e4b89a") + path("M520 330 C540 290 620 290 640 330 Z", "#5a4a3a") + rect(700, 350, 80, 180, "#7a5a4a", 10) + circ(740, 328, 24, "#e4b89a")
    b += path("M800 400 L880 380 L890 520 L810 530 Z", "#a89a7a") + circ(838, 360, 22, "#e4b89a")
    b += line(480, 650, 440, 800, "#4a3a2a", 12) + line(900, 650, 940, 800, "#4a3a2a", 12) + line(690, 650, 690, 810, "#4a3a2a", 12)
    # other sketches on the right wall, a plaster cast, a bench with brushes
    b += "".join(rect(1100 + (i % 2) * 190, 250 + (i // 2) * 170, 150, 130, "#e6dfce", 3) + path(f"M{1106+(i%2)*190} {370+(i//2)*170} Q{1170+(i%2)*190} {300+(i//2)*170} {1244+(i%2)*190} {366+(i//2)*170} L{1244+(i%2)*190} {374+(i//2)*170} Z", "#8a8a7a") for i in range(4))
    b += rect(1180, 700, 40, 130, "#d8d2c4") + ell(1200, 690, 40, 52, "#e6e0d4") + circ(1188, 684, 5, "#9a9488") + circ(1212, 684, 5, "#9a9488")
    b += rect(1280, 720, 240, 18, "#5a4430") + rect(1296, 738, 14, 100, "#5a4430") + rect(1490, 738, 14, 100, "#5a4430") + "".join(line(1320 + i * 30, 716, 1330 + i * 30, 670, "#3a2a1a", 5) for i in range(5)) + ell(1450, 716, 34, 8, "#d8a040") + circ(1440, 712, 8, "#b83a3a") + circ(1466, 712, 8, "#3a5aa8")
    # the painter in a plain blouse, the two visitors
    b += man(1020, 850, 1.12, -1, coat="#7a7062", trousers="#4a4036", hair="#3a2a20", style="short", beard=("#3a2a20", 30), arm=[(30, 56), (50, 30)])
    b += vronsky(300, 860, 1.12, 1, coat="#6a6a5a", arm=[(24, 60), (60, 30)])
    b += man(190, 850, 1.1, 1, coat="#3a3a4a", trousers="#2a2a30", hair="#cfc4a8", style="bald", beard=("#cfc4a8", 30), arm=[(24, 60), (60, 24)])
    return b

# ---------------------------------------------------------------- 8. Levin and Kitty at home in the evening
def evening_study():
    b = wall("#7a6a4a", "#6a5a3c", "#3a2218", 640)
    b += window(1130, 150, 250, 340, sky=("#1c2238", "#2c3450"), rain=False, curtain="#4a3a5a", garden=False) + "".join(circ(1130 + R(i).uniform(10, 240), 150 + R(i + 9).uniform(10, 150), 3, "#fff", op(.9)) for i in range(18))
    b += rect(60, 90, 340, 540, "#4a2e1c", 5) + "".join(rect(76, 106 + r_ * 100, 308, 82, "#2e1c10") + "".join(rect(84 + c_ * 24 + (r_ * 7) % 12, 112 + r_ * 100, 18, 70 - (c_ * 11 + r_) % 16, ["#7a3a38", "#3a5a6a", "#a88a4a", "#4a6a4a", "#5a3a5a"][(c_ + r_) % 5]) for c_ in range(12)) for r_ in range(5))
    b += rug(760, 800, 560, "#5a2a34")
    # desk with papers, lamp
    b += rect(440, 520, 440, 26, "#4a2e1c", 4) + rect(460, 546, 24, 160, "#3a2418") + rect(836, 546, 24, 160, "#3a2418") + rect(480, 506, 140, 14, "#f0e8d4") + rect(640, 508, 90, 12, "#efe6d2") + line(520, 512, 580, 510, "#2a2a30", 2)
    b += lamp(790, 522, .9, "#d8884a")
    b += chair(560, 760, 1.5) + levin(560, 760, 1.12, 1, coat="#6a5a3a", sit=True, arm=[(30, 56), (84, 56)], arm2=[(10, 62), (60, 66)])
    # Kitty in the dark lilac dress on a low sofa, sewing
    b += g(rect(-200, -80, 400, 74, "#5a3a50", 20) + rect(-200, -170, 400, 100, "#6a4a60", 20) + rect(-190, -6, 20, 20, "#2a1a14") + rect(170, -6, 20, 20, "#2a1a14"), 1180, 830, 1.0)
    b += kitty(1160, 810, 1.12, -1, dress="#6a4a8a", sit=True, arm=[(20, 50), (50, 60)], arm2=[(-4, 58), (24, 78)]) + glow(1100, 640, 260, "#ffc873", .25)
    # the old nurse with her tea at a small table, tiny (Agafya Mikhailovna)
    b += rect(880, 700, 110, 12, "#4a2e1c") + rect(930, 712, 12, 90, "#4a2e1c") + cup(910, 698, .8)
    return b

# ---------------------------------------------------------------- 9. the provincial hotel at dusk (Nikolai's rooms)
def provincial_hotel():
    b = vgrad(0, 0, W, 520, "#3a4468", "#a07a82", "#f0b878")
    b += ell(200, 460, 220, 40, "#f6d098", op(.5))
    b += snow_ground(560, "#c8d0e0", "#8a94ac")
    # the hotel: two storeys, stucco, columned porch
    b += rect(330, 230, 940, 360, "#d6c9a8") + rect(310, 214, 980, 24, "#9a8a6a") + path("M300 214 L800 130 L1300 214 Z", "#6a3a32")
    for row, y0 in enumerate((290, 440)):
        for i in range(6):
            x = 380 + i * 148
            lit = (row == 1 and i == 4) or (row == 0 and i in (1, 3))
            b += rect(x, y0, 74, 100, "#ffd27a" if lit else "#3a3a4e", 3) + line(x + 37, y0, x + 37, y0 + 100, "#7a5a30" if lit else "#1c1c28", 4) + line(x, y0 + 50, x + 74, y0 + 50, "#7a5a30" if lit else "#1c1c28", 4)
            if lit: b += glow(x + 37, y0 + 50, 130, "#ffc873", .4)
    b += rect(740, 460, 120, 130, "#5a3a28") + rect(700, 430, 200, 24, "#9a8a6a") + "".join(rect(px, 456, 18, 134, "#e8dcc0") for px in (704, 790, 880)) + glow(800, 540, 150, "#ffc873", .4)
    b += rect(750, 490, 100, 100, "#ffd27a", 3)
    # the signboard (no letters) hanging, snowy lamp posts
    b += rect(1180, 340, 76, 40, "#2a4a3a", 4) + line(1180, 340, 1140, 340, "#2a2a30", 4)
    b += "".join(rect(px - 4, 480, 8, 180, "#2a2a30") + glow(px, 480, 70, "#ffd27a", .6) + circ(px, 480, 10, "#ffe9a0") for px in (260, 1360))
    # a sledge with a tired horse just arrived; Levin helps Kitty out
    b += horse(520, 800, .72, 1, "#4a3022") + sledge(790, 810, .9, 1, "#3a2a3a") + shadow(640, 810, 280)
    b += levin(1000, 840, .68, -1, coat="#4a3a2a", arm=[(30, 56), (70, 40)]) + kitty(1090, 840, .66, -1, dress="#7a5a8a", arm=[(20, 60), (50, 50)])
    b += man(1180, 830, .6, -1, coat="#2a2a2a", hair="#2a2018") + "".join(circ(R(i).uniform(0, W), R(i + 40).uniform(0, H), 3, "#fff", op(.8)) for i in range(70))
    return b

# ---------------------------------------------------------------- 10. the sick-room: bed, candle, icon, window (no figures)
def sickroom():
    b = rect(0, 0, W, 640, "#8a8a7a") + "".join(rect(x, 0, 6, 640, "#7a7a6a", 0, op(.6)) for x in range(20, W, 70))
    b += rect(0, 540, W, 100, "#00000028") + vgrad(0, 640, W, 260, "#5a4a3a", "#1c1410") + "".join(line(800 + (x - 800) * .5, 640, x, H, "#1c1410", 3, op(.5)) for x in range(-600, 2300, 150))
    # window with pale dawn
    b += window(1070, 120, 300, 380, sky=("#6a7a96", "#d8c8b4"), rain=False, curtain=None, garden=False) + glow(1220, 320, 380, "#d8e0f0", .25)
    # the iron bed with a plain blanket and a shape under it
    b += rect(250, 470, 700, 24, "#2a2a30", 6) + rect(250, 380, 22, 250, "#2a2a30") + rect(928, 340, 22, 290, "#2a2a30") + circ(261, 372, 14, "#2a2a30") + circ(939, 332, 14, "#2a2a30")
    b += rect(272, 470, 656, 150, "#d8d4c8", 12) + path("M300 470 C400 420 560 430 640 470 C760 440 860 450 900 470 Z", "#c4bfae") + rect(272, 420, 140, 60, "#efe9dc", 24) + path("M416 470 C480 450 640 450 700 478 L700 620 L416 620 Z", "#a89c8a")
    b += rect(290, 620, 14, 90, "#2a2a30") + rect(900, 620, 14, 90, "#2a2a30")
    # bedside table: candle, glass, spoon; a priest's stole over the chair
    b += rect(1010, 560, 150, 20, "#4a2e1c", 4) + rect(1030, 580, 14, 140, "#3a2418") + rect(1130, 580, 14, 140, "#3a2418") + candle(1080, 560, 1.2) + g(path("M-14 -40 L14 -40 L10 0 L-10 0 Z", "#bfd6e0", e=op(.8)), 1124, 560, 1.0) + rect(1020, 546, 40, 14, "#7a8a8a", 3)
    b += chair(160, 780, 1.5) + path("M118 580 C132 640 124 700 110 760 L130 762 C146 700 156 640 150 580 Z", "#d9a850") + path("M146 580 C160 640 152 700 138 760 L158 762 C174 700 184 640 178 580 Z", "#d9a850")
    # icon and cross on the wall above the head of the bed, a small lamp
    b += rect(330, 90, 150, 200, "#4a2e1c", 4) + rect(342, 102, 126, 176, "#c79a4a") + ell(405, 168, 34, 46, "#5a3a24") + circ(405, 142, 22, "#e4b89a") + glow(405, 320, 80, "#ffc873", .6) + circ(405, 322, 8, "#ffd070") + line(405, 290, 405, 316, "#5a4a30", 3)
    b += line(620, 130, 620, 280, "#4a3220", 12) + line(576, 168, 664, 168, "#4a3220", 12) + line(600, 120, 640, 120, "#4a3220", 8)
    # a pair of old boots by the bed, a folded shawl, a bowl and a towel
    b += ell(570, 730, 40, 9, "#2a2a30", op(.5)) + path("M520 700 L560 696 L572 730 L520 734 Z", "#2a1c14") + path("M580 700 L620 696 L630 730 L580 734 Z", "#2a1c14")
    b += ell(820, 760, 70, 14, "#c4bfae") + ell(820, 752, 56, 10, "#dfe6f0") + path("M880 700 C900 720 900 760 880 790 L930 790 C940 760 936 720 920 700 Z", "#ecdcc0")
    b += glow(1080, 520, 380, "#ffc873", .3)
    return b

# ---------------------------------------------------------------- 11. Seryozha comes in from his walk
def hall_seryozha():
    b = rect(0, 0, W, 640, "#b8a888") + "".join(rect(x, 0, 12, 640, "#a89878", 0, op(.5)) for x in range(24, W, 100))
    b += rect(0, 560, W, 80, "#00000030") + vgrad(0, 640, W, 260, "#6a5a48", "#2a1e16") + "".join(rect(0, y, W, 2, "#3a2a20", 0, op(.4)) for y in (700, 770, 850))
    b += rug(800, 800, 600, "#5a2a34")
    # coat stand with garments, a tall mirror, a door with transom, the big front door at left
    b += rect(1180, 220, 220, 420, "#4a2e1c", 6) + rect(1196, 236, 188, 388, "#8a9aa0") + path("M1196 560 L1384 400 L1384 470 L1196 624 Z", "#ffffff", e=op(.18))
    b += rect(80, 130, 230, 510, "#5a3a24", 6) + rect(100, 150, 190, 230, "#4a2e1c", 4) + rect(100, 400, 190, 220, "#4a2e1c", 4) + circ(280, 400, 9, GOLD) + path("M70 130 Q195 70 320 130 Z", "#d8c8a0")
    b += line(520, 170, 520, 640, "#2a1a10", 12) + "".join(line(520, 190 + i * 40, 560 + (i % 2) * 30, 168 + i * 40, "#2a1a10", 8) for i in range(4)) + line(470, 170, 570, 170, "#2a1a10", 14)
    b += path("M470 180 C460 300 470 400 490 460 L546 460 C556 400 566 300 560 180 Z", "#5a4a4a") + path("M500 260 C494 340 500 420 520 470 L540 470 C546 400 548 320 540 260 Z", "#3a3a4a")
    b += lamp(900, 520, 1.0, "#d8884a", True) + rect(790, 500, 220, 18, "#4a2e1c", 4) + rect(800, 518, 14, 126, "#3a2418") + rect(986, 518, 14, 126, "#3a2418")
    # the doorman Kapitonych, tall, grey whiskers, livery; Seryozha in a short coat shedding the quilted jacket
    b += old_man(720, 860, 1.22, -1, coat="#2c4a3a", arm=[(30, 56), (62, 44)], arm2=[(-6, 62), (4, 112)]) + "".join(circ(718 + 4, 590 + i * 34, 4, GOLD) for i in range(4))
    b += seryozha(520, 880, 1.6, 1, col="#3a5a8a", arm=[(14, 60), (30, 100)]) + shadow(520, 884, 60)
    # snow tracked in on the mat, a little sled by the door
    b += ell(260, 780, 120, 18, "#e8eef4", op(.8)) + path("M140 810 L220 810 L222 826 L140 826 Z", "#7a3a28") + line(130, 826, 230, 826, "#2a2a30", 5) + path("M118 826 Q112 812 130 810", "none", "#2a2a30", 5)
    return b

# ---------------------------------------------------------------- 12. Anna in the nursery with her son
def nursery():
    b = rect(0, 0, W, 640, "#d8c8a8") + "".join(rect(x, 0, 14, 640, "#cdb88a", 0, op(.5)) for x in range(24, W, 96))
    b += vgrad(0, 640, W, 260, "#8a6a4a", "#3a2418") + rug(780, 820, 560, "#6a8a9a")
    b += window(100, 140, 260, 340, sky=("#cfdce8", "#f4ecd8"), rain=False, curtain="#6a8a9a", garden=False) + glow(230, 300, 360, "#fff6d8", .4)
    # little iron-and-brass bed, bedside lamp, toys
    b += rect(640, 400, 760, 22, "#b58a42", 6) + rect(640, 330, 20, 330, "#b58a42") + rect(1380, 330, 20, 330, "#b58a42") + rect(660, 420, 720, 200, "#e8e2d4", 14) + rect(660, 400, 160, 60, "#f6f2e8", 22) + path("M820 440 L1370 440 L1370 610 L820 610 Z", "#7a9ab8")
    b += "".join(circ(x, 330, 10, "#d9a850") for x in (650, 1390)) + rect(1210, 760, 110, 90, "#7a3a28", 6) + rect(1230, 744, 70, 20, "#d9a850", 4)
    b += g(rect(-40, -60, 80, 60, "#a8603a", 4) + rect(-30, -90, 60, 30, "#e8b848") + circ(-14, -76, 6, INK) + circ(14, -76, 6, INK), 520, 880, 1.0)
    # Anna in a dark dress and veil, bent to the boy, hugging; the boy clings to her
    b += seryozha(1010, 600, 2.1, -1, col="#3a5a8a", arm=[(-20, 40), (-30, 60)])
    b += anna(850, 900, 1.5, 1, dress="#2c2c3a", arm=[(30, 50), (110, 14)], arm2=[(10, 60), (80, 40)], tilt=-8)
    # the old nurse at the door, hand to mouth
    b += rect(1440, 220, 150, 430, "#5a3a24", 4) + rect(1456, 236, 118, 190, "#4a2e1c", 4) + woman(1500, 650, .8, -1, dress="#6a5a7a", hair="#cfc9c0", style="scarf", arm=[(14, 58), (20, 40)])
    return b


ITEMS = [
 dict(name="p5_moscow_church_morning", fn=moscow_church_morning, part="5.I", para=1,
      alt="A winter morning in Moscow: a white church with green domes and a belfry in the snow; a lone man in a brown coat walks toward its door.",
      fig=None, art_part=True),
 dict(name="p5_hotel_bachelors", fn=hotel_bachelors, part="5.II", para=1,
      alt="The wedding day in a hotel room: four men round a table with bottles and plates; a clock on the wall and a white shirt laid out on a chair.",
      fig={"caption": "Levin and the bachelors", "caption_ru": "Левин и холостяки"}, art_part=False),
 dict(name="p5_church_crowd", fn=church_crowd_night, part="5.III", para=1,
      alt="A snowy night: crowds press to the glowing windows of a church; carriages line the street and a policeman stands by the steps.",
      fig={"caption": "The crowd at the church", "caption_ru": "Толпа у церкви"}, art_part=False),
 dict(name="p5_crowning", fn=crowning, part="5.VI", para=1,
      alt="Inside the gold and red church the couple stands on the rose-coloured silk before the priest while two men hold crowns over their heads.",
      fig={"caption": "The crowning", "caption_ru": "Венчание"}, art_part=False),
 dict(name="p5_italian_town", fn=italian_town, part="5.VII", para=1,
      alt="A sunny Italian hill town with terracotta roofs and cypresses; a lady with a parasol and an officer arrive at a hotel terrace.",
      fig={"caption": "Anna and Vronsky in Italy", "caption_ru": "Анна и Вронский в Италии"}, art_part=False),
 dict(name="p5_palazzo", fn=palazzo, part="5.IX", para=1,
      alt="A faded palazzo with a frescoed ceiling and yellow drapes: a man in a plaid paints at an easel while a dark-haired woman reads in an armchair.",
      fig={"caption": "The old palazzo", "caption_ru": "Старый палаццо"}, art_part=False),
 dict(name="p5_studio", fn=mikhailov_studio, part="5.XI", para=1,
      alt="A painter's studio under a skylight: a huge canvas on an easel, sketches and a plaster head, and the painter with two visiting gentlemen.",
      fig={"caption": "Mikhailov's studio", "caption_ru": "Мастерская Михайлова"}, art_part=False),
 dict(name="p5_evening_study", fn=evening_study, part="5.XV", para=1,
      alt="A cosy evening in a country study: a bearded man writes at a desk under a lamp while his young wife in a dark lilac dress sews on a sofa.",
      fig={"caption": "An evening at home", "caption_ru": "Вечер дома"}, art_part=False),
 dict(name="p5_provincial_hotel", fn=provincial_hotel, part="5.XVII", para=1,
      alt="Dusk in a snowy provincial town: a sledge with a tired horse stands before a two-storey hotel with a few lit windows; a couple walks toward it.",
      fig={"caption": "The provincial hotel", "caption_ru": "Губернская гостиница"}, art_part=False),
 dict(name="p5_sickroom", fn=sickroom, part="5.XX", para=1,
      alt="A bare sick-room at dawn: an iron bed with a plain blanket, a candle on the bedside table, an icon and a cross on the wall, a pale window.",
      fig={"caption": "The sick-room", "caption_ru": "Комната больного"}, art_part=False),
 dict(name="p5_hall_seryozha", fn=hall_seryozha, part="5.XXVI", para=1,
      alt="In a Petersburg hall a small boy in a blue blouse comes in from his walk and the tall old doorman in livery takes his coat, under a warm lamp.",
      fig={"caption": "Seryozha comes home", "caption_ru": "Серёжа возвращается с прогулки"}, art_part=False),
 dict(name="p5_nursery", fn=nursery, part="5.XXX", para=7,
      alt="In a sunny nursery a dark-haired woman in a dark dress bends over a small boy in bed and embraces him; an old nurse waits at the door.",
      fig={"caption": "Mother and son", "caption_ru": "Мать и сын"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({"name": it["name"], "part": it["part"], "para": it["para"], "alt": it["alt"], "fig": it["fig"], "art_part": it["art_part"]})
    json.dump(meta, open("art_meta_p5.json", "w"), ensure_ascii=False, indent=1)
    print(len(ITEMS), "pictures")

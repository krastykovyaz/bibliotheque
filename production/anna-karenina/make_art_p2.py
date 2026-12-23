#!/usr/bin/env python3
"""Anna Karenina, Part 2: the consultation, Betsy's salon, Karenin at night, Levin's spring, the woodcock flight, the camp, Frou-Frou, the dacha, the race, the carriage, the German spa."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *

# ---------------------------------------------------------------- cast
def kitty(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#e7a0b0")
    return woman(x, y, s * .96, flip, hair="#a67c4a", style="long", wide=.9, **k)

def dolly(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#7a5a50")
    return woman(x, y, s, flip, hair="#5a3a24", style="bun", wide=1.1, **k)

def anna(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#17121a")
    return woman(x, y, s * 1.04, flip, hair="#1a1018", style="bun", wide=1.1, **k)

def vronsky(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#4a5a74")
    return man(x, y, s, flip, hair="#241812", style="short", moust="#241812", wide=1.12, tall=1.0, **k)

def karenin(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#16131a"); k.setdefault("tilt", 8)
    t = 1.08
    m = man(x, y, s, flip, trousers="#16131a", hair="#8a8478", style="short", wide=.85, tall=t, **k)
    hy = -262 * t - 40
    ear = g(ell(-12, hy + 6, 8, 14, SKIN2) , x, y, s, flip)
    return m + ear

def levin(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#6a5a42")
    return man(x, y, s, flip, trousers="#3a3228", hair="#5a3a22", style="short", beard=("#5a3a22", 52), wide=1.2, **k)

def stiva(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#5a6a4a")
    return man(x, y, s, flip, trousers="#3a3a34", hair="#4a2e1c", style="short", beard=("#4a2e1c", 24), wide=1.18, **k)

def old_prince(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#4a4a52")
    return man(x, y, s, flip, trousers="#3a3a40", hair="#e6e2da", style="bald", beard=("#ecE8e0", 50), wide=.95, **k)

def doctor(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#1e1c24")
    return man(x, y, s, flip, trousers="#1e1c24", hair="#b0aca4", style="short", beard=("#b0aca4", 34), wide=1.05, **k)

def princess(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#4a3a52")
    return woman(x, y, s, flip, hair="#b8b2aa", style="bun", wide=1.2, **k)

def officer(x, y, s=1.0, flip=1, coat="#e8e4d6", hair="#3a2a20", **k):
    return man(x, y, s, flip, coat=coat, trousers="#2a3a5a", hair=hair, style="short", moust=hair, wide=1.05, **k)

def chair(x, y, s=1.0, col="#4a2e1c", flip=1):
    return g(rect(-40, -90, 80, 14, col, 5) + rect(-38, -76, 10, 76, col) + rect(28, -76, 10, 76, col) + rect(-42, -200, 12, 118, col, 5), x, y, s, flip)

def cow(x, y, s=1.0, flip=1, col="#8a5a3a", patch="#efe6d2"):
    b = path("M-70 -90 L-66 0 M-40 -90 L-38 0 M44 -90 L46 0 M70 -90 L74 0", "none", col, 15)
    b += ell(0, -122, 96, 48, col) + ell(-20, -132, 34, 20, patch) + ell(46, -108, 26, 18, patch) + ell(-56, -80, 18, 14, "#e8a8a0")
    b += path("M70 -148 C96 -150 112 -150 126 -144 L136 -112 C124 -98 100 -94 80 -100 Z", col) + ell(138, -110, 20, 14, "#e8b8a8")
    b += path("M104 -154 q-4 -22 -18 -24 M120 -154 q8 -20 22 -18", "none", "#efe6d2", 5) + circ(112, -138, 3.4, INK)
    b += path("M-94 -136 C-120 -120 -116 -70 -112 -40", "none", col, 6) + circ(-112, -36, 8, INK)
    return g(b, x, y, s, flip)

def sky_stars(seed, n, y1=360):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, y1), r.uniform(1, 2.2), "#f6f2e0", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(n))

def cloud_(x, y, s, col="#fbf6ea"):
    return g(ell(0, 0, 150, 30, col) + ell(-50, -24, 70, 34, col) + ell(40, -32, 80, 40, col) + ell(100, -10, 60, 26, col), x, y, s, 1, op(.9))

def umbrella(x, y, s=1.0, col="#3a3a4a"):
    return g(path("M-80 0 C-70 -70 70 -70 80 0 Q60 -14 40 0 Q20 -14 0 0 Q-20 -14 -40 0 Q-60 -14 -80 0 Z", col) + line(0, 0, 0, 150, "#2a1a10", 5) + line(0, -64, 0, -86, "#2a1a10", 5), x, y, s)

def bare_tree(x, base, h, col="#4a3a30", seed=1, bud="#a8b860"):
    r = R(seed)
    b = path(f"M{x-8} {base} L{x-3} {base-h:.0f} L{x+4} {base-h:.0f} L{x+9} {base} Z", col)
    for _ in range(9):
        y0 = base - h * r.uniform(.35, .95); d = r.choice([-1, 1])
        b += path(f"M{x} {y0:.0f} q{d*r.uniform(20, 60):.0f} {-r.uniform(30, 70):.0f} {d*r.uniform(40, 90):.0f} {-r.uniform(50, 100):.0f}", "none", col, 4)
    for _ in range(26):
        b += circ(x + r.uniform(-70, 70), base - h * r.uniform(.5, 1.05), r.uniform(3, 6), bud, op(.8))
    return b

def planks(x, y, w, h, c1="#7a5a3a", c2="#5a4028", n=None):
    n = n or int(w / 40)
    return rect(x, y, w, h, c1) + "".join(rect(x + i * w / n, y, 4, h, c2) for i in range(n + 1))

def table_lite(x, y, w, h=26, col="#6a3a2a"):
    return rect(x - w / 2, y, w, h, col, 4) + rect(x - w / 2 + 14, y + h, 14, 110, "#2a1a14") + rect(x + w / 2 - 28, y + h, 14, 110, "#2a1a14")


# ---------------------------------------------------------------- 1. the consultation (opener)
def consilium():
    b = wall("#b9b4a4", "#aaa592", "#4a3626", 660)
    b += window(1080, 110, 320, 360, sky=("#a8c0d0", "#e6e4d0"), rain=False, curtain="#7a4a52")
    b += rug(700, 800, 560, "#6a2a30")
    # door ajar, pink light from Kitty's room
    b += rect(130, 170, 170, 420, "#2a1a14", 4) + rect(144, 184, 142, 406, "#e8a0aa") + glow(215, 400, 190, "#ffd0d0", .45) + path("M144 184 L200 200 L200 590 L144 590 Z", "#6a4a30")
    # round table with medicines
    b += ell(660, 590, 190, 30, "#1e5a3a") + rect(640, 600, 40, 130, "#2a1a14") + ell(660, 735, 100, 14, "#2a1a14")
    b += "".join(rect(x, 540, 20, 46, c, 4) + rect(x + 6, 528, 8, 14, "#2a1a14") for x, c in ((580, "#6a8a5a"), (610, "#8a5a3a"), (730, "#5a7aa0")))
    b += rect(660, 576, 70, 8, "#e8e0cc", 3)
    b += chair(380, 760, 1.6) + chair(950, 770, 1.6, flip=-1)
    b += doctor(520, 790, 1.5, 1, arm=[(30, 60), (52, 30)])
    b += princess(900, 800, 1.45, -1, arm=[(10, 56), (-10, 30)])
    b += old_prince(1010, 810, 1.3, -1)

    b += lamp(1260, 560, .8, shade="#b8503c", halo=False) + rect(1236, 560, 50, 8, "#3a2418") + rect(1250, 568, 22, 130, "#3a2418") + rect(1200, 696, 120, 12, "#3a2418", 4)
    return b


# ---------------------------------------------------------------- 2. Kitty's pink room, Dolly
def pink_room():
    b = wall("#e8b8bc", "#dca0a8", "#7a5240", 650)
    b += window(1020, 130, 360, 330, sky=("#a8d0e6", "#f2ecd0"), rain=False, curtain="#f4e4e0", seed=8)
    # shelf with little saxe figurines
    b += rect(150, 230, 520, 18, "#e8dcc8", 4) + rect(150, 400, 520, 18, "#e8dcc8", 4)
    r = R(6)
    for row in (230, 400):
        for i in range(9):
            x = 190 + i * 54; c = r.choice(["#8ab0d8", "#f0d870", "#e0a0b8", "#a0d0a8", "#f4efe2"])
            b += g(ell(0, -30, 11, 15, c) + circ(0, -56, 8, "#f4d8c4") + ell(0, -66, 10, 4, r.choice(["#f4efe2", "#d0a050"])), x, row, 1.2)
    b += rect(740, 410, 160, 14, "#f4efe2", 4) + rect(760, 424, 120, 120, "#e8dcc8")
    b += rug(640, 810, 620, "#c07a8a")
    b += chair(520, 780, 1.5, col="#a8788a") + chair(1080, 790, 1.5, col="#a8788a", flip=-1)
    b += kitty(520, 780, 1.4, 1, sit=True, seat=None, dress="#e9b8c4", arm=[(14, 60), (60, 70)], arm2=[(0, 60), (40, 90)], tilt=-6)
    b += dolly(1000, 790, 1.45, -1, sit=True, dress="#6a5a60", arm=[(18, 58), (4, 30)])
    b += table_lite(800, 640, 140, 14, "#e8dcc8") + cup(820, 640, 1.2) + ell(770, 632, 24, 8, "#f4efe2")
    b += glow(1200, 300, 300, "#fff4d0", .4)
    return b


# ---------------------------------------------------------------- 3. Betsy's salon: Anna enters
def betsy_salon():
    b = wall("#4a3a48", "#3e3040", "#2a1a22", 640)
    b += frame(180, 150, 220, 280, "#4a5a50") + frame(1180, 140, 200, 260, "#5a4a3a")
    b += rug(800, 800, 640, "#7a2a38")
    # sofa with ladies
    b += rect(150, 450, 520, 190, "#6a2a3a", 20) + rect(150, 420, 520, 60, "#7a3a4a", 20)
    b += woman(280, 640, 1.2, 1, dress="#c9a870", hair="#c8b8a0", style="bun", sit=True, wide=.9, arm=[(14, 60), (60, 60)])
    b += woman(470, 640, 1.2, -1, dress="#5a7a6a", hair="#8a6a4a", style="bun", sit=True, wide=.9)
    # the tea table with samovar and lamp
    b += table(900, 560, 400, 150, "#f2ecda") + samovar(850, 560, 1.0) + cup(960, 566, 1.1) + cup(1010, 574, 1.0) + plate(930, 578, "#d89a4a", .9)
    b += woman(760, 790, 1.5, 1, dress="#a8b8c8", hair="#8a6a4a", style="bun", sit=True, seat="#5a3a2c", wide=1.0, arm=[(20, 56), (70, 60)])   # Betsy
    b += vronsky(1100, 790, 1.5, -1, sit=True, seat="#5a3a2c", arm=[(20, 70), (40, 60)], arm2=[(0, 70), (10, 110)])
    # Anna in the doorway at the right, in black
    b += rect(1360, 150, 200, 500, "#241820", 4) + rect(1376, 166, 168, 484, "#9a7a58") + glow(1460, 400, 200, "#ffd890", .35)
    b += anna(1470, 650, 1.55, -1, arm=[(14, 58), (-10, 90)])
    b += lamp(560, 640, .9, shade="#b8503c") + "".join(glow(x, 120, 140, "#ffc873", .3) for x in (620, 1020))
    b += path("M520 70 L560 150 L600 70 Z", "#c79a4a") + line(560, 0, 560, 90, "#c79a4a", 4)
    return b


# ---------------------------------------------------------------- 4. Karenin pacing the lit dining room at night
def karenin_night():
    b = rect(0, 0, W, H, "#16121a")
    b += rect(0, 0, W, 590, "#2c2230") + "".join(rect(x, 0, 12, 590, "#33283a") for x in range(40, W, 110))
    # far dark drawing room beyond an archway
    b += rect(1000, 150, 420, 470, "#0e0a12") + path("M1000 620 L1000 220 Q1210 100 1420 220 L1420 620 Z", "#0e0a12", "#4a3a2c", 10)
    b += g(rect(-60, -150, 120, 150, "#2a1a28", 8) + rect(-62, -178, 124, 34, "#3a2638", 10), 1210, 610, 1.2)
    b += rect(1090, 230, 210, 210, "#c79a4a", 0, op(.55)) + rect(1100, 240, 190, 190, "#1c1624") + circ(1195, 300, 30, "#6a5a58") + path("M1135 430 C1140 350 1250 350 1255 430 Z", "#3a2a3a")   # the new portrait, dim
    # floor and lamp-lit table
    b += vgrad(0, 590, W, 310, "#3a2a22", "#120c0c") + "".join(line(800 + (x - 800) * .55, 590, x, H, "#000", 3, op(.3)) for x in range(-600, 2300, 130))
    b += ell(700, 820, 560, 70, "#7a3a32", op(.8))
    b += table(430, 560, 380, 150, "#e9e2d0") + lamp(430, 562, 1.0, shade="#d8803c") + plate(330, 568, "#a85a2a", .8)
    b += glow(700, 450, 520, "#ffc873", .28)
    b += chair(250, 770, 1.5, "#3a2418")
    b += karenin(930, 800, 1.55, -1, arm=[(10, 50), (-24, 90)], arm2=[(-14, 56), (-30, 96)])
    b += ell(930, 806, 90, 12, "#00000050")
    return b


# ---------------------------------------------------------------- 5. Levin on the spring farm: the cows, the steward, the mud
def levin_farm():
    b = vgrad(0, 0, W, 460, "#8ec4e0", "#d6ecee", "#f6eed2") + cloud_(300, 120, 1.0) + cloud_(1180, 170, .8) + cloud_(760, 70, .55)
    b += hill(430, "#8aa468", 3, 20) + hill(480, "#78964e", 4, 18)
    b += tufts(5, 440, 520, 40, "#5a8a3a")
    # mud yard with bright brooks
    b += rect(0, 520, W, 380, "#6a5038") + vgrad(0, 520, W, 380, "#7a5e44", "#4a3626")
    for pts in ("M-20 640 C300 600 600 680 900 640 S1400 620 1620 660", "M-20 780 C300 740 700 800 1000 770 S1400 760 1620 800"):
        b += path(pts, "none", "#a8d0e6", 26) + path(pts, "none", "#e8f4f8", 8, op(.8))
    r = R(8)
    for _ in range(26):
        b += ell(r.uniform(0, W), r.uniform(560, 880), r.uniform(20, 60), r.uniform(5, 12), "#9ab6c8", op(.6))
    # the cow barn (left), long and low, dark door with cows looking out
    b += rect(60, 280, 620, 250, "#a8845a") + path("M30 284 L370 170 L710 284 Z", "#6a5a48")
    b += "".join(rect(60 + i * 62, 290, 4, 240, "#7a5a3a") for i in range(11))
    b += rect(230, 380, 280, 150, "#2a1a12") + glow(370, 470, 130, "#ffc873", .3)
    b += cow(370, 530, .8, -1, "#7a4a30") + cow(470, 534, .7, -1, "#6a5a4a", "#efe6d2")
    # cows in the yard
    b += cow(1240, 700, 1.0, 1, "#8a5a3a") + cow(1470, 780, 1.0, -1, "#3a2a22", "#efe6d2")
    # the steward and Levin
    b += man(1000, 820, 1.2, 1, coat="#5a4a3a", trousers="#2a2a30", hair="#4a3a2a", beard=("#4a3a2a", 40), arm=[(30, 56), (60, 40)])   # steward gesturing
    b += g(rect(-34, -330, 70, 14, "#2a2a32", 4) + path("M-30 -326 C-20 -360 24 -360 34 -326 Z", "#3a3a40"), 1000, 820, 1.2)
    b += levin(760, 850, 1.45, 1, arm=[(20, 70), (40, 100)])
    b += "".join(path(f"M{x} {y} q8 -8 16 0 q8 -8 16 0", "none", "#2a2a32", 3) for x, y in ((1100, 160), (1160, 130), (1260, 190)))
    return b


# ---------------------------------------------------------------- 6. the woodcock flight at dusk
def woodcock():
    b = vgrad(0, 0, W, 560, "#2e3a5a", "#7a6a8a", "#e89a6a", "#f6d28a")
    b += "".join(circ(x, y, 2, "#f6f2e0", op(.7)) for x, y in ((200, 60), (420, 120), (900, 50), (1300, 90), (1480, 160)))
    b += ell(960, 520, 360, 36, "#ffd890", op(.5))
    b += hill(540, "#3a4a4a", 6, 24)
    # far thin aspen wood
    for i in range(24):
        x = 40 + i * 70 + (i % 3) * 14
        b += bare_tree(x, 560, 150 + (i * 37) % 100, "#5a4a46", i, "#9ab058")
    # the stream in the lowland, reflecting the sky
    b += path("M0 700 C300 640 700 720 1000 650 S1500 640 1600 660 L1600 740 C1300 700 900 790 600 760 S200 770 0 780 Z", "#d8a880", e=op(.85))
    b += rect(0, 560, W, 340, "#2e3a32", 0, op(.0)) + vgrad(0, 560, W, 340, "#46503a", "#1c2420")
    b += path("M0 700 C300 640 700 720 1000 650 S1500 640 1600 660 L1600 740 C1300 700 900 790 600 760 S200 770 0 780 Z", "#c89a7a", e=op(.8))
    r = R(11)
    for _ in range(60):
        b += ell(r.uniform(0, W), r.uniform(580, 880), r.uniform(20, 60), r.uniform(4, 9), r.choice(["#6a7a4a", "#3a4a34", "#56663e"]), op(.8))
    # snow patches
    b += "".join(ell(x, y, w_, 8, "#c8d4dc", op(.6)) for x, y, w_ in ((160, 860, 90), (1380, 840, 120), (700, 880, 60)))
    # two hunters at the mossy clearing, small
    b += stiva(420, 800, .62, 1, coat="#6a7a54", arm=[(20, 50), (90, -10)], arm2=[(10, 60), (60, 10)]) + line(430, 596, 520, 520, "#1a1410", 5)
    b += levin(1020, 790, .6, -1, arm=[(20, 50), (60, -10)], arm2=[(10, 60), (50, 0)]) + line(990, 580, 940, 510, "#1a1410", 5)
    b += bare_tree(260, 880, 420, "#3a2c28", 3, "#a8b868") + bare_tree(1230, 880, 460, "#3a2c28", 5, "#a8b868") + bare_tree(1430, 860, 340, "#3a2c28", 7, "#a8b868")
    # the bird against the glow
    b += path("M706 300 q22 -22 44 -4 q20 -8 40 8 l-34 8 q-20 8 -50 -12 Z", "#1a1410") + line(790, 306, 826, 302, "#1a1410", 3)
    return b


# ---------------------------------------------------------------- 7. the regiment camp, Finnish hut
def camp():
    b = vgrad(0, 0, W, 520, "#a8c0d4", "#e8dcc8", "#f6e4b8") + cloud_(400, 150, .9) + cloud_(1200, 110, .7)
    b += hill(480, "#88a468", 2, 24) + hill(540, "#6c9054", 3, 20)
    # white tents in rows far away
    for i in range(9):
        x = 120 + i * 150
        b += path(f"M{x-60} 560 L{x} 480 L{x+60} 560 Z", "#efe9d8") + path(f"M{x-10} 560 L{x} 520 L{x+10} 560 Z", "#4a4038") + line(x, 480, x, 460, "#5a4a3a", 3)
    b += vgrad(0, 560, W, 340, "#8a9a5a", "#4a5a30") + tufts(4, 580, 880, 60, "#c0cc88")
    # the hut: log izba with a pitched roof (left)
    b += rect(80, 330, 640, 330, "#8a6038") + "".join(rect(80, 340 + i * 40, 640, 5, "#5a3a20") for i in range(8))
    b += path("M40 336 L400 190 L760 336 Z", "#c8a860")
    b += rect(180, 440, 120, 100, "#3a3a4a") + line(240, 440, 240, 540, "#5a3a20", 6) + rect(480, 400, 100, 260, "#4a2e1c") + rect(468, 396, 124, 12, "#5a3a20")
    b += rect(300, 560, 100, 100, "#7a5a38") + rect(330, 530, 40, 40, "#efe6d2")  # barrel/bench
    # horses on the picket line, soldier with bucket
    b += line(780, 620, 1580, 620, "#3a2a1c", 5) + "".join(line(x, 620, x, 700, "#3a2a1c", 6) for x in (780, 1180, 1580))
    b += horse(920, 760, .55, -1, "#6a3c24") + horse(1130, 770, .55, -1, "#3a2a20") + horse(1360, 760, .55, -1, "#9a6a3a")
    b += man(1040, 880, .7, 1, coat="#6a6a54", trousers="#3a3a40", hair="#4a3a2a", moust="#4a3a2a", arm=[(30, 56), (50, 90)])
    # Vronsky and Yashvin approaching the hut
    b += vronsky(560, 880, 1.15, 1, coat="#e0dccb", arm=[(16, 60), (30, 96)]) + officer(700, 880, 1.15, 1, coat="#3a5a6a", hair="#2a2a2a")
    b += ell(580, 884, 70, 10, "#00000040")
    b += "".join(path(f"M{x} {y} q8 -8 16 0 q8 -8 16 0", "none", "#2a2a32", 3) for x, y in ((900, 220), (980, 180), (1060, 240)))
    return b


# ---------------------------------------------------------------- 8. Frou-Frou in the temporary stable
def stable():
    b = rect(0, 0, W, H, "#2a1c14") + planks(0, 0, W, 640, "#6a4a2c", "#3a2616", 32)
    b += rect(0, 90, W, 18, "#2a1a10") + rect(0, 630, W, 12, "#2a1a10")
    # hay loft and a window of daylight
    b += rect(1180, 150, 300, 280, "#cfe0e8") + line(1330, 150, 1330, 430, "#2a1a10", 12) + line(1180, 290, 1480, 290, "#2a1a10", 12) + glow(1330, 300, 300, "#fff4d0", .45)
    b += vgrad(0, 640, W, 260, "#a88a52", "#6a5430") + "".join(line(r_, 650 + (r_ % 7) * 30, r_ + 40, 660 + (r_ % 7) * 30, "#d8c078", 4) for r_ in range(0, W, 38))
    # stall bars
    b += "".join(rect(x, 110, 22, 530, "#4a3018") for x in (60, 280)) + rect(60, 400, 242, 24, "#4a3018")
    # the mare in her stall, slim, bay, ears pricked
    b += horse(700, 760, 1.35, 1, "#5a2c1a") + path("M0 0", "none")
    b += g(rect(-80, -230, 90, 120, "#c04a3a", 6) + rect(-70, -222, 70, 12, "#e8d8a8"), 700, 770, 1.0)   # blanket (red) on her back
    # the English trainer (cap, jacket) and groom
    b += man(1180, 880, 1.3, -1, coat="#7a6a4a", trousers="#c8bca0", hair="#b86a3a", style="short", moust="#b86a3a", wide=1.0, arm=[(20, 60), (-20, 90)])
    b += g(rect(-34, -336, 70, 14, "#2a2a32", 4) + path("M-30 -332 C-20 -364 24 -364 34 -332 Z", "#4a4a3a"), 1180, 880, 1.3, -1)
    b += vronsky(1500, 880, 1.25, -1, coat="#e0dccb", arm=[(20, 60), (-10, 100)])
    b += lamp(1000, 160, .7, shade="#b88a3a") if False else glow(120, 160, 260, "#ffc873", .3)
    b += rect(20, 470, 36, 60, "#6a6a70", 4) + path("M38 470 q0 -20 10 -26", "none", "#6a6a70", 4)  # bucket
    return b


# ---------------------------------------------------------------- 9. the dacha after the rain
def dacha():
    b = vgrad(0, 0, W, 460, "#7e8ea4", "#c8c4b0", "#f4dca0") + cloud_(300, 140, 1.2, "#8a96a8") + cloud_(1100, 90, 1.0, "#a4aab4")
    b += glow(1250, 250, 360, "#fff0b0", .55) + rect(0, 0, W, 460, "#00000000")
    # sun rays through
    b += "".join(path(f"M1250 250 L{x} 700 L{x+90} 700 Z", "#fff0b0", e=op(.14)) for x in (700, 900, 1100, 1300))
    # roofs and gardens of the dachas
    r = R(14)
    for i in range(7):
        x = i * 240 - 40; hh = r.uniform(110, 170)
        b += rect(x, 430 - hh + 60, 200, hh, r.choice(["#d6c4a0", "#c4a888", "#b8c4a0"])) + path(f"M{x-14} {430-hh+62} L{x+100} {430-hh-30} L{x+214} {430-hh+62} Z", r.choice(["#7a3a34", "#4a6a54", "#5a5a68"]))
        b += "".join(rect(x + 20 + k * 54, 430 - hh + 100, 28, 40, "#5a5a6a") for k in range(3))
    b += rect(0, 490, W, 410, "#5a7a42") + vgrad(0, 490, W, 410, "#6a8c4a", "#2e4a2c")
    # old limes, wet and dark
    for x, h, s_ in ((120, 520, 1), (520, 440, 2), (1470, 560, 3)):
        b += tree(x, 640, h, "#2a1e18", ("#3a5a34", "#4a6a3a", "#2e4a2c"), s_)
    # wet road with puddles and a little bridge over the brook
    b += path("M0 700 C500 660 1100 700 1600 640 L1600 760 C1100 800 500 760 0 800 Z", "#8a6a4a") + path("M0 780 C500 740 1100 780 1600 720 L1600 760 C1100 800 500 760 0 800 Z", "#5a4430")
    for x, y, w_ in ((300, 720, 80), (720, 720, 70), (1100, 722, 90)):
        b += ell(x, y, w_, 9, "#a8c0d0", op(.8))
    b += path("M440 840 C560 800 700 800 800 840 L800 900 L440 900 Z", "#6a8aa6") + rect(420, 810, 400, 24, "#7a5a3a", 6) + rect(420, 790, 400, 8, "#5a4028") + "".join(rect(x, 790, 8, 44, "#5a4028") for x in range(430, 820, 60))
    # terrace of the Karenin dacha, Anna small, in light dress, among the lilac
    b += rect(980, 520, 280, 20, "#d9cdb0") + rect(990, 440, 8, 80, "#d9cdb0") + rect(1240, 440, 8, 80, "#d9cdb0") + path("M980 440 L1260 440 L1230 400 L1010 400 Z", "#4a6a54")
    b += anna(1130, 520, .5, -1, dress="#e8e4d6", arm=[(10, 56), (0, 90)])
    b += "".join(ell(x, y, 40, 28, c) for x, y, c in ((950, 540, "#a888b8"), (1290, 540, "#b898c8"), (1330, 560, "#a888b8")))
    # Vronsky on foot, carriage waiting beyond
    b += vronsky(560, 800, .8, 1, coat="#3a4a5e", arm=[(10, 56), (4, 100)])
    b += horse(180, 740, .5, 1, "#3a2a22") + horse(260, 748, .5, 1, "#5a3a24") + rect(300, 650, 140, 40, "#2a2a34", 8) + circ(330, 700, 32, "#1a1a20") + circ(420, 700, 32, "#1a1a20")
    b += rain(5, 40, .25, "#e8f0f6")
    return b


# ---------------------------------------------------------------- 10. the race
def race():
    b = vgrad(0, 0, W, 420, "#8ec4e6", "#d6ecee", "#f6eed2") + cloud_(300, 110, 1.1) + cloud_(1250, 160, .9)
    b += hill(380, "#8aa468", 2, 18) + hill(420, "#78964e", 3, 14)
    # the grandstand with the crowd, far
    b += rect(980, 250, 560, 180, "#e8e0cc") + path("M960 250 L1260 190 L1560 250 Z", "#c0604a") + "".join(rect(996 + i * 62, 280, 40, 130, "#a89a7c") for i in range(9))
    r = R(3)
    for _ in range(110):
        x = r.uniform(1000, 1520); y = r.uniform(300, 420)
        b += circ(x, y, 8, r.choice(["#e8b8c0", "#f4efe2", "#3a3a4a", "#c8d8e8", "#e8d890", "#a8c8a0"])) + rect(x - 6, y + 6, 12, 18, r.choice(["#3a3a4a", "#d0d8e4", "#c07a8a", "#4a5a74"]))
    b += "".join(path(f"M{x} 190 L{x} 120 L{x+50} 135 L{x} 150", "#c8503a") for x in (1260,)) + line(1260, 190, 1260, 112, "#3a2a1c", 5)
    # tracks
    b += vgrad(0, 430, W, 470, "#7a9a4a", "#506e34") + tufts(2, 460, 880, 80, "#a8c46a")
    b += path("M0 520 C500 470 1100 480 1600 560 L1600 640 C1100 560 500 550 0 610 Z", "#b89a68")   # dirt turf
    b += rect(0, 670, W, 8, "#efe9d8") + rect(0, 720, 0, 0, "#fff")
    # the water jump: ditch and fence across the course (middle)
    b += path("M300 700 L1600 640 L1600 730 L300 800 Z", "#3a6a8a") + path("M300 700 L1600 640 L1600 654 L300 714 Z", "#6a9ab6")
    b += rect(80, 540, 14, 120, "#e8e0cc") + rect(360, 520, 10, 120, "#e8e0cc") + line(80, 560, 1600, 540, "#e8e0cc", 5) + line(80, 600, 1600, 590, "#e8e0cc", 5)
    # jockeys: horses galloping, left to right, bigger toward the viewer
    def rider(x, y, s_, jacket, horse_col, flip=1):
        h = horse(0, 0, 1, 1, horse_col)
        h += path("M-26 -218 C-6 -250 26 -270 46 -266 L52 -240 C30 -230 6 -214 -14 -208 Z", jacket) + circ(60, -288, 15, SKIN) + path("M44 -292 C52 -316 76 -312 78 -290 Z", jacket) + line(34, -268, 84, -224, jacket, 10)
        return g(h, x, y, s_, flip)
    b += rider(700, 620, .42, "#d84a4a", "#7a3a24") + rider(900, 640, .44, "#4a6ad8", "#2a1a14") + rider(1120, 660, .42, "#e8d44a", "#9a6a3a")
    b += rider(380, 800, .8, "#e8e8e8", "#5a2c1a") + rider(110, 880, .9, "#4aa86a", "#3a2a22")
    b += "".join(ell(x, 800 + (x % 3) * 8, 100, 22, "#d6c096", op(.4)) for x in (150, 360, 680))
    b += "".join(path(f"M{x} 140 L{x+30} 150 L{x+60} 140", "none", "#c8503a", 3) for x in (1000, 1400)) if False else ""
    return b


# ---------------------------------------------------------------- 11. the carriage home from the race
def carriage():
    b = vgrad(0, 0, W, 520, "#586a8a", "#c88a8a", "#f2c890") + cloud_(300, 150, 1.2, "#e8b8a8") + cloud_(1200, 120, 1.0, "#d8a8a0")
    b += hill(480, "#4a5a52", 3, 24) + vgrad(0, 520, W, 380, "#6a6a4a", "#26261c")
    b += path("M0 700 L1600 620 L1600 900 L0 900 Z", "#8a7450") + path("M0 700 L1600 620 L1600 640 L0 720 Z", "#6a5a3a")
    # a line of dusty far carriages
    for i in range(6):
        x = 1100 + i * 80
        b += rect(x, 610, 50, 24, "#2a2a34") + circ(x + 8, 636, 9, "#1a1a20") + circ(x + 40, 636, 9, "#1a1a20")
    b += tree(120, 700, 330, "#2a1e18", ("#3a5a34", "#4a6a3a", "#2e4a2c"), 4) + tree(1480, 640, 280, "#2a1e18", ("#3a5a34", "#4a6a3a", "#2e4a2c"), 9)
    # the closed carriage, facing left, with the pair
    cx, cy = 900, 790
    b += ell(cx, cy + 6, 330, 24, "#00000050")
    b += g(horse(0, 0, 1, 1, "#2a2020") + horse(-60, 4, 1, 1, "#5a3a24"), 380, 780, .78, -1)
    b += path(f"M{cx-250} {cy-300} L{cx+240} {cy-300} L{cx+270} {cy-90} L{cx-270} {cy-90} Z", "#26342c") + rect(cx - 270, cy - 100, 540, 18, "#c79a4a")
    b += rect(cx - 220, cy - 262, 190, 140, "#f0d8a8", 10) + rect(cx + 20, cy - 262, 190, 140, "#f0d8a8", 10) + rect(cx - 20, cy - 262, 40, 140, "#26342c")
    b += rect(cx - 250, cy - 330, 500, 34, "#1a2420", 10)
    # inside the near window: Karenin upright, Anna with her hands to her face, small faces and shoulders
    b += rect(cx + 20, cy - 262, 190, 140, "#3a2a26", 10) + path(f"M{cx+30} {cy-122} L{cx+30} {cy-170} Q{cx+70} {cy-190} {cx+100} {cy-170} L{cx+100} {cy-122} Z", "#16131a") + circ(cx + 66, cy - 205, 22, "#c9a890") + path(f"M{cx+48} {cy-218} q18 -18 36 0 L{cx+84} {cy-210} L{cx+48} {cy-210} Z", "#8a8478")
    b += path(f"M{cx+120} {cy-122} L{cx+124} {cy-176} Q{cx+160} {cy-196} {cx+196} {cy-170} L{cx+198} {cy-122} Z", "#17121a") + circ(cx + 160, cy - 202, 20, "#d8b4a0") + path(f"M{cx+138} {cy-210} q22 -26 44 0 L{cx+180} {cy-196} L{cx+140} {cy-196} Z", "#1a1018") + path(f"M{cx+146} {cy-196} L{cx+150} {cy-176} L{cx+170} {cy-176} L{cx+176} {cy-196}", "#d8b4a0")
    b += glow(cx + 110, cy - 190, 160, "#ffd890", .22)
    b += g(circ(0, 0, 80, "#1a1a20") + circ(0, 0, 66, "#c79a4a") + circ(0, 0, 58, "#1a1a20") + "".join(line(0, 0, 54 * math.cos(a * math.pi / 6), 54 * math.sin(a * math.pi / 6), "#c79a4a", 4) for a in range(12)), cx - 150, cy - 20, .9) + g(circ(0, 0, 90, "#1a1a20") + circ(0, 0, 74, "#c79a4a") + circ(0, 0, 66, "#1a1a20") + "".join(line(0, 0, 62 * math.cos(a * math.pi / 6), 62 * math.sin(a * math.pi / 6), "#c79a4a", 4) for a in range(12)), cx + 150, cy - 24, .95)
    # coachman on the box, driving
    b += man(cx - 190, cy - 330, .55, -1, coat="#3a3a50", trousers="#2a2a30", hair="#4a3a2a", beard=("#4a3a2a", 46), sit=True, arm=[(30, 40), (70, 24)])
    return b


# ---------------------------------------------------------------- 12. the spa gallery in the rain
def spa_gallery():
    b = vgrad(0, 0, W, 900, "#7a8696", "#aab2ba", "#8a948a")
    # park beyond the arches, grey in the rain
    b += "".join(tree(x, 560, 360, "#3a3a34", ("#5a6a58", "#6a7a64", "#4a5a4a"), i) for i, x in enumerate((120, 360, 620, 900, 1180, 1440)))
    b += rect(0, 520, W, 380, "#6a7468") + "".join(ell(x, y, 80, 10, "#9aa8b0", op(.6)) for x, y in ((300, 700), (800, 740), (1300, 690)))
    b += rain(7, 160, .5)
    # the wooden colonnade: roof beam, posts, a bench and the spring pavilion
    b += rect(0, 0, W, 130, "#6a4a30") + rect(0, 120, W, 22, "#4a3020") + "".join(path(f"M{x} 142 q60 80 120 0", "none", "#6a4a30", 14) for x in range(40, W, 240))
    b += "".join(rect(x, 140, 28, 480, "#7a5a3a") for x in range(0, W + 1, 240)) 
    b += rect(0, 620, W, 280, "#8a7a5e") + "".join(line(800 + (x - 800) * .5, 620, x, H, "#5a4a30", 4, op(.4)) for x in range(-400, 2000, 160)) + rect(0, 610, W, 14, "#4a3020")
    # people: umbrellas and cups
    b += umbrella(340, 560, 1.2, "#3a3a4a") + man(300, 880, 1.3, 1, coat="#8a8478", trousers="#6a6a62", hair="#c8c4bc", beard=("#c8c4bc", 30), arm=[(20, 60), (40, 40)])
    b += umbrella(1370, 570, 1.1, "#6a3a3a") + woman(1330, 880, 1.3, -1, dress="#5a5a72", hair="#8a6a4a", style="bun", arm=[(20, 60), (40, 40)])
    b += umbrella(880, 600, .9, "#4a5a3a") + man(900, 790, 1.0, 1, coat="#c8c0a8", trousers="#8a8070", hair="#e6e2da", style="bald", beard=("#e6e2da", 20), wide=1.1)   # Moscow colonel in light checked suit
    b += kitty(620, 890, 1.5, 1, dress="#e7a0b0", arm=[(14, 60), (30, 100)]) + umbrella(630, 520, 1.2, "#e8d4d0") 
    b += princess(520, 880, 1.45, 1, dress="#4a3a52", hair="#b8b2aa") if False else ""
    b += woman(1060, 890, 1.5, -1, dress="#9a9aa4", hair="#6a4a34", style="bun", wide=1.0, arm=[(10, 60), (-30, 70)]) + g(path("M-60 -250 C-50 -300 50 -300 60 -250 Z", "#c8c0b0") + ell(0, -250, 80, 14, "#d4ccbc"), 1060, 890, 1.0)   # Varenka in grey, mushroom hat
    b += g(rect(-26, -90, 52, 70, "#e8e4d8", 8) + ell(0, -90, 26, 6, "#6a3a1a"), 1010, 760, 1.0)  # a cup
    b += "".join(g(rect(-8, -20, 16, 20, "#e8e4d8", 4), x, 650, 1.4) for x in (140, 1500)) 
    return b


# ---------------------------------------------------------------- 13. Madame Stahl in the chair, the prince and Kitty
def stahl():
    b = vgrad(0, 0, W, 520, "#a8cde0", "#e0ecec", "#f6f0d6") + cloud_(500, 110, 1.0) + cloud_(1300, 160, .7)
    b += hill(430, "#6a8c56", 4, 26) + hill(480, "#587a46", 5, 20)
    # tall beeches and a pavilion
    for x, h in ((160, 480), (400, 400), (1340, 500), (1520, 420)):
        b += tree(x, 640, h, "#3a2c24", ("#3f6a34", "#4e7a3a", "#33582c"), x)
    b += rect(740, 340, 220, 190, "#efe6cc") + path("M720 344 L850 270 L980 344 Z", "#9a4a3a") + "".join(rect(748 + i * 52, 380, 30, 150, "#cfc4a4") for i in range(4))
    b += rect(0, 560, W, 340, "#9ab060") + vgrad(0, 560, W, 340, "#8caa56", "#4e6a34") + path("M0 760 C400 660 900 700 1600 620 L1600 720 C1000 780 400 800 0 880 Z", "#d8c89a") + tufts(8, 600, 700, 30, "#6a8a3a")
    # flower beds
    for x, y in ((1080, 600), (1180, 616), (1300, 604)):
        b += ell(x, y, 60, 18, "#e8607a") + ell(x + 20, y - 6, 30, 12, "#f4d870")
    # the invalid's chair: wheels, blue-grey blanket, parasol, German pusher
    b += g(circ(0, 0, 80, "#2a1a14") + circ(0, 0, 70, "#d8c8a0") + circ(0, 0, 62, "#2a1a14") + "".join(line(0, 0, 60 * math.cos(a * math.pi / 5), 60 * math.sin(a * math.pi / 5), "#d8c8a0", 4) for a in range(10)), 700, 790, 1.0)
    b += rect(620, 660, 220, 70, "#4a5a7a", 12) + path("M630 700 C700 690 900 690 950 650 C980 700 960 740 900 740 L640 740 Z", "#6a7a98") + path("M850 650 C890 620 960 630 980 668 C940 690 880 684 850 650 Z", "#8a98b0") + circ(960, 640, 26, "#ecdcc8") + path("M940 620 C950 598 988 600 990 628 Z", "#c8c0b8")
    b += path("M880 600 C900 520 1100 520 1120 600 Q1060 580 1000 600 Q940 580 880 600 Z", "#7a8aa0") + line(1000, 560, 940, 640, "#2a1a14", 5)
    b += line(620, 680, 540, 590, "#2a1a14", 8) + man(480, 850, 1.45, 1, coat="#3a3a3a", trousers="#2a2a2a", hair="#2a2018", style="short", wide=1.4, arm=[(30, 60), (70, 40)])
    # the prince in light summer coat, Kitty and Varenka on the other side
    b += old_prince(1160, 860, 1.5, -1, coat="#cfc8b0", arm=[(18, 60), (-30, 40)]) 
    b += kitty(1330, 880, 1.45, -1, dress="#e7a0b0", arm=[(14, 60), (-20, 80)])
    b += woman(1460, 880, 1.4, -1, dress="#9a9aa4", hair="#6a4a34", style="bun", wide=1.0) + g(path("M-60 -250 C-50 -300 50 -300 60 -250 Z", "#c8c0b0") + ell(0, -250, 80, 14, "#d4ccbc"), 1460, 880, 1.0, -1)
    return b


ITEMS = [
 dict(name="p2_consilium", fn=consilium, part="2.I", para=1, alt="In the Shcherbatsky drawing room a famous doctor in a black coat, the princess and the old prince confer while a pink light shows through the door of Kitty's room.",
      fig=None, art_part=True),
 dict(name="p2_pink_room", fn=pink_room, part="2.III", para=1, alt="Kitty, thin and pale in a pink dress, sits in her small pink room with shelves of china figures beside her sister Dolly.",
      fig={"caption": "Kitty and Dolly", "caption_ru": "Кити и Долли"}, art_part=False),
 dict(name="p2_betsy_salon", fn=betsy_salon, part="2.VII", para=1, alt="In Princess Betsy's lamp-lit salon Vronsky turns toward the door where Anna appears in black, while ladies take tea by a samovar.",
      fig={"caption": "Anna enters the salon", "caption_ru": "Анна входит в гостиную"}, art_part=False),
 dict(name="p2_karenin_night", fn=karenin_night, part="2.VIII", para=5, alt="Karenin, tall and stooped in a black coat, paces alone through a dining room lit by one lamp, with the dark drawing room and Anna's portrait behind him.",
      fig={"caption": "Karenin at night", "caption_ru": "Каренин ночью"}, art_part=False),
 dict(name="p2_levin_farm", fn=levin_farm, part="2.XIII", para=1, alt="On a bright spring morning Levin in big boots crosses a muddy farmyard with running brooks, cows and a steward, below the long cow barn.",
      fig={"caption": "Spring on Levin's farm", "caption_ru": "Весна в хозяйстве Левина"}, art_part=False),
 dict(name="p2_woodcock", fn=woodcock, part="2.XV", para=1, alt="At dusk two hunters stand on a mossy clearing in an aspen wood by a stream under a pink sky as a woodcock flies across the glow.",
      fig={"caption": "The woodcock flight", "caption_ru": "Вальдшнепиная тяга"}, art_part=False),
 dict(name="p2_camp", fn=camp, part="2.XX", para=1, alt="A summer camp of white tents and horses on a picket line; Vronsky and Yashvin walk toward a log Finnish hut.",
      fig={"caption": "The regiment's camp", "caption_ru": "Полковой лагерь"}, art_part=False),
 dict(name="p2_frou_frou", fn=stable, part="2.XXI", para=1, alt="In a plank stable lit by a window, a slim bay mare stands blanketed while an English trainer and Vronsky look her over.",
      fig={"caption": "Frou-Frou in her stall", "caption_ru": "Фру-Фру в конюшне"}, art_part=False),
 dict(name="p2_dacha", fn=dacha, part="2.XXII", para=1, alt="After a shower the sun breaks over the wet dacha gardens; Vronsky walks on foot toward a terrace where Anna waits among the lilacs.",
      fig={"caption": "The dacha after the rain", "caption_ru": "Дача после дождя"}, art_part=False),
 dict(name="p2_race", fn=race, part="2.XXV", para=1, alt="Riders in coloured jackets gallop toward a fence and water ditch on the course; the grandstand crowd watches under the flags.",
      fig={"caption": "The officers' race", "caption_ru": "Офицерские скачки"}, art_part=False),
 dict(name="p2_carriage", fn=carriage, part="2.XXIX", para=23, alt="At dusk a closed carriage drives home from the races; in its lit window Karenin sits upright while Anna covers her face.",
      fig={"caption": "The drive home", "caption_ru": "Возвращение с бегов"}, art_part=False),
 dict(name="p2_spa_gallery", fn=spa_gallery, part="2.XXXI", para=1, alt="Rain falls beyond the wooden colonnade of a German spa as patients with umbrellas and cups gather and Kitty watches a girl in grey.",
      fig={"caption": "The spa gallery in rain", "caption_ru": "Галерея на водах"}, art_part=False),
 dict(name="p2_stahl", fn=stahl, part="2.XXXIV", para=44, alt="In a sunny spa park a muffled invalid in a wheeled chair under a parasol is pushed by a German servant toward the old prince, Kitty and Varenka.",
      fig={"caption": "Madame Stahl in the park", "caption_ru": "Мадам Шталь в парке"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({"name": it["name"], "part": it["part"], "para": it["para"], "alt": it["alt"], "fig": it["fig"], "art_part": it["art_part"]})
    json.dump(meta, open("art_meta_p2.json", "w"), ensure_ascii=False, indent=1)
    print(len(ITEMS), "pictures")

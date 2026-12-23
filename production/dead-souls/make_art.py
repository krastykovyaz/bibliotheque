#!/usr/bin/env python3
"""Illustrations and covers for Dead Souls (run from the book folder). Helpers: artbase.py (copied from Fathers and Sons) on a-gentle-creature/artlib.py."""
import os, sys, json, math
from artbase import *
from artbase import _id, rot, bumps, birch, sky, hut, manor, hen, cow, figure_tiny, greyhound, books_shelf, mist, road, save, tarantass, wheel, GREEN, OCHRE, CREAMW, TIMBER
os.makedirs("art", exist_ok=True)
CHI = dict(coat="#7a3a4a", trousers="#2a2630", hair="#2a2018", style="short")   # Chichikov: the coat of lingonberry colour "with a sparkle"
def spruce(x, base, h, seed=1, col=("#2f4a3a", "#3a5a44")):
    r = R(seed); b = rect(x - 6, base - h * .15, 12, h * .15, "#3a2a20")
    for k in range(5):
        yy = base - h * (.1 + k * .2); ww = h * (.3 - k * .045)
        b += path(f"M{x-ww:.0f} {yy:.0f} L{x:.0f} {yy-h*.3:.0f} L{x+ww:.0f} {yy:.0f} Z", col[k % 2])
    return b
def britchka(x, y, s=1.0, flip=1, horses=3):
    """Chichikov's light spring carriage with a troika of horses (the horses stand ahead, to the right)."""
    b = ""
    for k in range(horses):
        b += horse(120 + k * 92, -k * 6, 1.0, 1, ("#6a3c24", "#8a8078", "#3a2a22")[k % 3]) if False else horse(260 + k * 40, -k * 8 + 10, 1.0, 1, ("#6a3c24", "#8a7a68", "#3a2a22")[k % 3])
    b += wheel(-170, -62, 62) + wheel(30, -52, 52)
    b += path("M-280 -126 L90 -126 L100 -80 L-270 -80 Z", "#2e3a52") + rect(-286 , -140, 380, 14, "#c9a24c", 4)
    b += path("M-280 -140 C-300 -250 -280 -290 -250 -310 L-120 -310 C-70 -290 -60 -200 -60 -140 Z", "#26304a") + path("M-250 -300 C-230 -260 -160 -260 -130 -300", "#1c2438", op(.7))
    b += man(-150, -136, .55, 1, sit=True, **CHI, arm=[(10, 50), (30, 70)])
    b += man(130, -140, .5, 1, coat="#7a3a30", hair="#2a2018", sit=True, trousers="#2a2a34", arm=[(24, 50), (50, 20)])
    return g(b, x, y, s, flip)
def porch_hut(x, y, s=1.0, wall_="#c8b078"):
    b = rect(-170, -150, 340, 150, wall_) + path("M-200 -146 L-120 -250 L120 -250 L200 -146 Z", "#7a5a3a") + rect(-130, -110, 56, 64, "#3a4a60") + rect(70, -110, 56, 64, "#3a4a60") + rect(-26, -100, 52, 100, "#5a3a22")
    b += rect(-176, -6, 352, 8, "#00000030")
    return g(b, x, y, s)
def dog(x, y, s=1.0, flip=1, col="#6a5a4a"):
    b = ell(0, -26, 44, 18, col) + ell(46, -40, 18, 14, col) + path("M56 -50 l8 -14 l6 14 Z", "#4a3a30") + path("M-42 -28 C-70 -40 -72 -20 -56 -22", "none", col, 8)
    b += rect(-30, -16, 9, 16, col) + rect(26, -16, 9, 16, col) + circ(54, -42, 2.6, INK)
    return g(b, x, y, s, flip)
def hound(x, y, s=1.0, flip=1): return dog(x, y, s, flip, "#b88a4a")

# =============================================================== 01  the britchka at the inn
def s01():
    b = sky(430, "#a8c4d8", "#f3dfb4") + bumps(400, "#8aa66a", 41, 12, 50, 110) + rect(0, 430, W, 470, "#b5a67a")
    # long two-storey inn: lower floor bare brick, upper yellow
    b += rect(80, 250, 960, 190, "#d9b24a") + rect(80, 440, 960, 150, "#8a4a38") + path("M60 250 L120 196 L1000 196 L1060 250 Z", "#6a4a38")
    for k in range(7): b += rect(120 + k * 135, 290, 70, 90, "#3a4258") + rect(112 + k * 135, 280, 86, 12, "#ece0c0") + line(155 + k * 135, 290, 155 + k * 135, 380, "#ece0c0", 4)
    for k in range(4): b += rect(160 + k * 220, 470, 110, 110, "#5a3a2c") + "".join(path(f"M{170+k*220+j*30} 480 q8 30 0 60", "none", "#c8a060", 5) for j in range(3))
    b += rect(80, 436, 960, 10, "#5a3a2c") + path("M100 250 L1020 250", "none", "#8a6a28", 5)
    b += rect(1090, 330, 380, 140, "#8a6a42") + path("M1070 330 L1130 280 L1430 280 L1490 330 Z", "#5a4a3a") + rect(1180, 380, 90, 90, "#2a2a30") + "".join(line(1210 + k * 12, 390, 1210 + k * 12, 470, "#c8a060", 2) for k in range(4))
    b += rect(1300, 150, 8, 200, "#6a5a48") + path("M1240 170 Q1304 130 1370 170 L1370 190 L1240 190 Z", "#e8d8a8")
    b += britchka(600, 790, .62, 1)
    b += man(980, 800, .8, -1, coat="#a89a82", trousers="#4a4234", hair="#6a4a2a", style="short", arm=[(16, 66), (26, 112)])
    b += man(1060, 810, .78, -1, coat="#5a6a8a", trousers="#4a4234", hair="#8a6a3a", style="short", arm=[(8, 66), (20, 100)])
    b += man(210, 800, .85, 1, coat="#efe6d0", trousers="#f2ecdc", hair="#5a3a24", style="short", arm=[(14, 66), (20, 110)])
    b += tufts(3, 840, 895, 30, "#7a8a5a")
    save("01_inn_arrival", b)

# =============================================================== 02  Manilov's temple of solitary reflection
def s02():
    b = sky(500, "#9ec4dc", "#f4e8c8") + bumps(430, "#86aa66", 7, 12, 60, 130) + rect(0, 480, W, 420, "#92b46c")
    b += path("M0 560 C300 520 520 590 760 548 C1000 506 1200 560 1600 520 L1600 640 C1200 690 1000 610 760 650 C520 690 300 630 0 660 Z", "#7aa8c0") + path("M0 575 C300 540 520 600 760 560", "none", "#b8d4e0", 5)
    b += manor(1180, 520, .6, False, wall_="#e4d4a8", roof="#8a6a4a") + "".join(birch(x, 540, h, x, fol=1.1) for x, h in ((1440, 300), (1520, 250), (880, 260)))
    # gazebo on the knoll
    b += ell(420, 640, 260, 70, "#7aa05a") + "".join(rect(300 + k * 70, 380, 12, 220, "#f0e8d0") for k in range(4)) + path("M270 384 L420 280 L570 384 Z", "#a8c0a8") + rect(284, 596, 272, 16, "#e0d6b8") + rect(260, 372, 320, 14, "#f0e8d0")
    b += path("M420 270 L420 232", "none", "#c9a24c", 6) + circ(420, 226, 8, GOLD)
    b += man(360, 600, .8, 1, coat="#c8b678", trousers="#8a8a8a", hair="#e0c070", style="short", arm=[(16, 56), (40, 50)])
    b += man(480, 604, .8, -1, **CHI, arm=[(10, 70), (30, 112)])
    b += "".join(ell(x, 660 + (x % 3) * 8, 36, 8, "#e8c040", op(.8)) for x in (700, 850, 960, 560))
    b += tufts(2, 740, 890, 40, "#5a8a3a")
    b += woman(1000, 850, 1.0, -1, dress="#e0c8d0", hair="#d8b060", style="bun", arm=[(14, 62), (26, 100)]) + child(1090, 868, 1.1, -1, col="#4a6a9a", hair="#d8b060")
    save("02_manilov_gazebo", b)

# =============================================================== 03  Korobochka's yard at dawn
def s03():
    b = sky(380, "#a4b4c4", "#f0e0c4") + bumps(360, "#6a8a5a", 5, 12, 60, 120) + rect(0, 400, W, 500, "#9aa468")
    b += rect(0, 500, W, 400, "#a89a6a") + path("M0 640 C500 600 900 680 1600 620 L1600 900 L0 900 Z", "#8c7e56")
    b += porch_hut(780, 590, 1.1) + rect(90, 440, 6, 160, "#6a4a30") + rect(60, 440, 10, 150, "#6a4a30") + path("M0 470 L1600 450", "none", "#5a4028", 8) + "".join(rect(x, 450, 10, 150, "#6a4a30") for x in range(150, 1600, 150))
    b += tree(1400, 560, 300, seed=4) + tree(1500, 580, 240, seed=9, leaf=("#6a7a3a", "#7a8a44", "#586a30"))
    for i, (x, y, f) in enumerate(((300, 800, 1), (380, 830, -1), (480, 790, 1), (1180, 820, -1), (1260, 790, 1))): b += hen(x, y, 1.3, f, ("#a8603a", "#e8dcc0", "#6a4a3a")[i % 3])
    b += dog(1000, 850, 1.2, -1) + dog(560, 870, 1.0, 1, "#2a2420")
    b += woman(900, 770, 1.15, -1, dress="#8a6a4a", hair="#cfc9c0", style="bun", arm=[(10, 70), (26, 100)], collar="#d8d0b8")
    b += man(1060, 840, 1.0, -1, **CHI, arm=[(14, 66), (30, 112)])
    b += britchka(300, 700, .38, 1)
    save("03_korobochka_yard", b)

# =============================================================== 03b  night: the britchka in the rain at the gate
def s03b():
    b = rect(0, 0, W, H, "#1c2230") + vgrad(0, 0, W, 520, "#1a2030", "#3a4058") + rect(0, 520, W, 380, "#2a3028")
    b += rect(0, 580, W, 320, "#3a3226") + path("M0 700 C500 660 900 740 1600 680 L1600 900 L0 900 Z", "#2c261c")
    b += porch_hut(1180, 600, .9, "#8a7650") + rect(1130, 480, 56, 40, "#ffd27a") + glow(1158, 500, 140, "#ffc873", .45)
    b += path("M0 560 L1000 560", "none", "#3a2a1c", 8) + "".join(rect(x, 480, 10, 120, "#2a2018") for x in range(60, 1000, 140))
    b += britchka(560, 800, .55, 1)
    b += dog(950, 850, 1.1, -1, "#2a2420") + dog(1030, 830, .9, -1, "#4a3a30")
    b += rain(8, 180, .5)
    save("03b_night_gate", b)

# =============================================================== 04  Nozdrev's table at the tavern
def s04():
    b = wall("#8a5a3a", "#7a4c30", "#3a2418", 650) + window(1180, 130, 240, 270, ("#a8c0d8", "#dfe8e0"), rain=False, curtain="#a8803a")
    b += frame(580, 120, 130, 170, "#5a4030") + rect(100, 360, 380, 30, "#5a3a22") + "".join(rect(120 + k * 70, 330, 20, 36, c) for k, c in enumerate(["#3a5a3a", "#6a3a2a", "#3a5a3a", "#6a3a2a", "#3a5a3a"]))
    b += table(800, 640, 700, 170, "#e0d4b4") + plate(640, 640, "#b8602c") + plate(780, 640, "#d8c890") + cup(900, 630) + cup(960, 632)
    b += rect(980, 540, 26, 90, "#2a4a2a") + rect(1010, 560, 22, 70, "#4a2a1a")
    b += man(480, 860, 1.25, 1, coat="#b04a3a", trousers="#2a2630", hair="#1c141a", style="curly", moust="#1c141a", sit=True, seat="#5a3a22", arm=[(40, 60), (80, 70)], arm2=[(20, 70), (70, 30)]) if False else man(480, 860, 1.25, 1, coat="#b04a3a", trousers="#2a2630", hair="#1c141a", style="short", moust="#1c141a", sit=True, seat="#5a3a22", arm=[(40, 60), (80, 70)], arm2=[(20, 70), (70, 30)])
    b += man(1150, 870, 1.15, -1, **CHI, sit=True, seat="#5a3a22", arm=[(30, 64), (60, 76)])
    b += man(1350, 880, 1.05, -1, coat="#5a6a4a", trousers="#2a2a30", hair="#8a6a3a", style="short", sit=True, seat="#5a3a22", arm=[(24, 60), (48, 72)])
    b += hound(250, 870, 1.5, 1) + dog(1480, 880, 1.1, -1, "#cfc0a0")
    b += lamp(800, 380, .9)
    save("04_tavern_nozdrev", b)

# =============================================================== 04b  the sturgeon-trim / draughts game
def s04b():
    b = wall("#8a5a3a", "#7a4c30", "#3a2418", 660) + window(220, 130, 240, 260, ("#a8c0d8", "#dfe8e0"), rain=False, curtain="#6a3a2a")
    b += table(800, 690, 560, 150, "#3a2a1c") + rect(560, 530, 480, 14, "#3a2a1c")
    for r in range(8):
        for c in range(8): b += rect(580 + c * 50, 540 + r * 0, 0, 0, "#000") if False else ""
    sq = ""
    for r in range(6):
        for c in range(8): sq += rect(600 + c * 50, 470 + r * 20, 50, 20, "#d8c090" if (r + c) % 2 else "#3a2a1c")
    b += sq + "".join(circ(625 + (k % 4) * 100 + (k // 4) % 2 * 50, 480 + (k // 4) * 20, 7, "#f0e8d0") for k in range(8)) + "".join(circ(625 + (k % 4) * 100 + (k // 4 % 2) * 50, 540 + (k // 4) * 20, 7, "#a8402a") for k in range(8))
    b += man(430, 880, 1.3, 1, coat="#b04a3a", trousers="#2a2630", hair="#1c141a", style="short", moust="#1c141a", sit=True, seat="#5a3a22", arm=[(40, 60), (90, 48)])
    b += man(1180, 880, 1.2, -1, **CHI, sit=True, seat="#5a3a22", arm=[(30, 60), (60, 44)])
    b += lamp(1380, 640, .8) + table(1440, 640, 150, 120, "#3a2418")
    save("04b_draughts", b)

# =============================================================== 05  Sobakevich at dinner
def s05():
    b = wall("#6a4a38", "#5a3c2c", "#3a2418", 660) + frame(190, 130, 180, 250, "#2a2a30") + frame(430, 150, 160, 220, "#2a2a30") + frame(1180, 140, 200, 250, "#2a2a30")
    for x, c in ((280, "#d8b898"), (510, "#d0a888"), (1280, "#d8b090")): b += circ(x, 260, 26, c) + path(f"M{x-34} 330 C{x-30} 290 {x+30} 290 {x+34} 330 Z", "#3a3a4a")
    b += table(800, 650, 860, 200, "#ece4d0") + path("M520 600 C560 560 780 560 860 590 L930 610 L870 636 C760 650 600 650 520 630 Z", "#c8a060") + circ(900, 600, 14, "#a88050")
    b += plate(1060, 648, "#b8602c") + plate(1180, 650, "#d8c890") + cup(1280, 640) + plate(640, 650, "#e0d0a0", .9)
    b += man(1260, 880, 1.35, -1, coat="#6a4a30", trousers="#3a2a20", hair="#3a2a1c", style="short", wide=1.5, arm=[(24, 70), (50, 60)], sit=True, seat="#4a3020", shirt="#d8d0b8") if False else man(280, 870, 1.35, 1, coat="#6a4a30", trousers="#3a2a20", hair="#3a2a1c", style="short", wide=1.45, tall=1.0, sit=True, seat="#4a3020", arm=[(30, 70), (70, 64)])
    b += man(1250, 880, 1.2, -1, **CHI, sit=True, seat="#4a3020", arm=[(30, 64), (60, 70)])
    b += woman(780, 880, 1.2, 1, dress="#5a7a5a", hair="#6a4a2a", style="bun", sit=True, seat="#4a3020", arm=[(20, 60), (50, 76)])
    b += lamp(800, 410, .9)
    save("05_sobakevich_dinner", b)

# =============================================================== 06  Plyushkin's ruined yard
def s06():
    b = sky(380, "#9aa4b0", "#d8d0c0") + rect(0, 380, W, 520, "#8a8a62") + hill(430, "#5a6a4a", 3, 20)
    b += manor(520, 560, 1.15, False, wall_="#a89a7c", roof="#5a4a3a", verandah=False)
    for x in (260, 360, 470, 580, 700, 800): b += rect(x, 520, 8, 40, "#2a2a30") if False else ""
    b += "".join(rect(200 + k * 90, 480, 36, 56, "#2a2a30") for k in range(5)) + path("M180 640 L880 640", "none", "#7a6a50", 10)
    b += "".join(tree(x, 600, h, "#2e2018", ("#586a3a", "#6a7a44", "#4a5a30"), x) for x, h in ((1180, 360), (1300, 300), (1420, 380), (1530, 330)))
    # heaps
    b += path("M900 880 C950 760 1060 730 1160 760 C1260 780 1310 840 1380 880 Z", "#6a5a42") + "".join(rect(960 + k * 60, 780 + (k % 3) * 16, 40, 8, "#8a7a5a") for k in range(6)) + path("M1040 800 l60 -40 l20 20 l-60 30 Z", "#4a4a50")
    b += rect(130, 700, 18, 190, "#5a4a38") + rect(70, 700, 130, 12, "#5a4a38")
    b += man(640, 880, 1.1, 1, coat="#7a6a50", trousers="#4a4234", hair="#cfc9c0", style="bald" if False else "short", arm=[(16, 70), (40, 60)], wide=.85)
    b += man(980, 890, 1.0, -1, **CHI, arm=[(14, 66), (26, 112)])
    b += rect(615, 650, 50, 70, "#8a7a5a", 0, op(.0))
    save("06_plyushkin_yard", b)

# =============================================================== 06b  Plyushkin's overgrown garden
def s06b():
    b = sky(420, "#a4b8c8", "#e8e0c8") + rect(0, 420, W, 480, "#6a8a4a")
    b += "".join(tree(x, 560 + (x % 4) * 30, h, "#3a2a20", ("#4a7a34", "#5e8e3e", "#3e6a2e"), x) for x, h in ((120, 520), (300, 470), (520, 560), (760, 500), (980, 540), (1200, 480), (1400, 520)))
    b += rect(0, 700, W, 200, "#4a6a30") + tufts(14, 640, 890, 120, "#7a9a4a")
    b += path("M0 790 C400 740 900 800 1600 740 L1600 820 C900 880 400 820 0 860 Z", "#8a7a52") + "".join(ell(300 + k * 190, 800 + (k % 2) * 10, 50, 10, "#5a7a3a", op(.9)) for k in range(7))
    b += rect(700, 560, 14, 150, "#7a7a78") + path("M660 560 L710 520 L760 560 Z", "#8a8a88")
    b += man(1000, 890, 1.0, -1, **CHI, arm=[(14, 66), (26, 112)])
    b += mist(700, 3, 5, "#f0f0e0", .25)
    save("06b_old_garden", b)

# =============================================================== 07  the chamber of the civil court
def s07():
    b = wall("#8a8a70", "#7a7a62", "#3a2a20", 650) + window(120, 130, 220, 280, ("#a8c0d8", "#dfe8e0"), rain=False, curtain="#4a5a3a") + window(1260, 130, 220, 280, ("#a8c0d8", "#dfe8e0"), rain=False, curtain="#4a5a3a")
    b += frame(700, 90, 200, 260, "#c9a24c") + path("M800 120 l40 150 l-80 0 Z", "#6a2a2a") + circ(800, 220, 30, "#d8b898")
    b += table(800, 660, 980, 200, "#3a4a38") + "".join(rect(380 + k * 160, 600, 70, 40, "#e8e0c8") for k in range(5)) + "".join(rect(620 + k * 36, 590, 22, 10, "#c8b888") for k in range(4))
    for i, x in enumerate((220, 360, 1240, 1380)): b += man(x, 900, 1.05, 1 if x < 800 else -1, coat=("#4a5a4a", "#6a4a3a", "#3a4a6a", "#5a4a5a")[i], trousers="#2a2a30", hair="#4a3424", style="short", sit=True, seat="#4a3020", arm=[(24, 60), (50, 64)])
    b += man(560, 870, 1.15, 1, **CHI, arm=[(14, 66), (30, 70)]) + man(1060, 880, 1.2, -1, coat="#6a4a30", trousers="#3a2a20", hair="#3a2a1c", style="short", wide=1.4, arm=[(24, 64), (40, 70)])
    b += man(800, 860, 1.2, -1 if False else 1, coat="#3a3a5a", trousers="#2a2a30", hair="#6a5a4a", style="short", moust="#6a5a4a", sit=True, seat="#4a3020", arm=[(20, 60), (50, 66)]) if False else ""
    save("07_civil_chamber", b)

# =============================================================== 08  the governor's ball
def s08():
    b = wall("#d8c8a0", "#cdbb90", "#8a6a42", 700) + "".join(rect(x, 100, 120, 440, "#e8e0c8") + rect(x + 12, 112, 96, 416, "#7a8a9a") for x in (90, 1390))
    for x in (400, 800, 1200): b += line(x, 0, x, 190, "#6a5a3a", 5) + ell(x, 214, 70, 26, "#f0d890") + "".join(circ(x - 56 + k * 22, 196, 5, "#ffe9a0") for k in range(6)) + glow(x, 230, 190, "#ffd890", .35)
    b += rect(0, 700, W, 200, "#a8844a") + "".join(line(0, 700 + k * 40, W, 700 + k * 40, "#8a6a38", 3) for k in range(5))
    b += rect(220, 540, 70, 140, "#5a3a22", 4) if False else ""
    for i, (x, d) in enumerate(((560, "#d85a6a"), (700, "#7a9ad0"), (900, "#e8c85a"), (1040, "#a8d0a0"))): b += woman(x, 820, 1.1, 1 if i % 2 == 0 else -1, dress=d, hair=("#6a4a2a", "#e2b45c", "#2a2018", "#8a5a2a")[i], style="bun", arm=[(16, 60), (60, 70)], wide=1.5)
    for i, x in enumerate((480, 620, 800, 960)): b += man(x, 850, 1.1, 1 if i % 2 else -1, coat="#2a2a3a", trousers="#2a2a34", hair="#3a2a1c", style="short", arm=[(16, 60), (40, 70)])
    b += woman(1200, 840, 1.15, -1, dress="#f4efe0", hair="#e8c070", style="bun", arm=[(14, 64), (30, 100)], wide=1.3) + man(1330, 850, 1.1, -1, **CHI, arm=[(12, 64), (36, 70)])
    b += man(260, 880, 1.05, 1, coat="#c9a24c", trousers="#2a2a34", hair="#5a4a3a", style="short", moust="#5a4a3a", arm=[(18, 60), (30, 112)])
    save("08_governors_ball", b)

# =============================================================== 09  the two ladies
def s09():
    b = wall("#d8d0b0", "#cdc4a0", "#7a5a38", 650) + window(1220, 120, 230, 270, ("#a8c0d8", "#dfe8e0"), rain=False, curtain="#4a6a8a")
    b += frame(560, 110, 140, 190, "#c9a24c") + path("M630 160 C610 200 650 220 630 260", "none", "#3a2a1c", 9) + ell(120, 700, 120, 80, "#6a4a3a", op(0))
    b += table(700, 660, 560, 180, "#e6dec6") + samovar(560, 630, 1.0) + cup(740, 640) + cup(820, 642) + plate(930, 646, "#d8a060") + plate(650, 652, "#c88040", .8)
    b += woman(280, 880, 1.25, 1, dress="#6a8ab0", hair="#8a5a2a", style="bun", sit=True, seat="#6a3a2a", arm=[(40, 60), (90, 64)], collar="#f0e8d8")
    b += woman(1010, 880, 1.25, -1, dress="#b86a6a", hair="#3a2a1c", style="bun", sit=True, seat="#6a3a2a", arm=[(40, 60), (80, 50)], collar="#f0e8d8")
    b += lamp(1420, 640, .8) + rug(700, 860, 560, "#8a3a32")
    save("09_two_ladies", b)

# =============================================================== 10  the postmaster tells of Captain Kopeikin
def s10():
    b = wall("#7a6a52", "#6a5a44", "#3a2a1c", 640) + window(1300, 120, 220, 270, ("#2a3248", "#4a5268"), rain=False, curtain="#5a2a34") + lamp(800, 300, 1.2) + frame(160, 130, 190, 240, "#c9a24c")
    b += table(800, 650, 940, 180, "#3a4a38") + "".join(rect(250 + k * 140, 590, 60, 34, c) for k, c in enumerate(["#e0d4a4", "#8a3a2a", "#e0d4a4", "#8a3a2a", "#e0d4a4"])) + "".join(circ(400 + k * 130, 640, 20, "#d8c890") for k in range(5))
    xs = (260, 420, 580, 1020, 1180, 1340)
    for i, x in enumerate(xs): b += man(x, 890, 1.05, 1 if x < 800 else -1, coat=("#3a3a5a", "#4a4a3a", "#5a3a3a", "#3a5a4a", "#4a3a5a", "#5a5a3a")[i], trousers="#2a2a30", hair=("#3a2a1c", "#cfc9c0", "#6a4a2a", "#2a2018", "#8a6a3a", "#4a4a4a")[i], style="short", sit=True, seat="#4a3020", arm=[(24, 60), (50, 64)])
    b += man(800, 880, 1.2, 1, coat="#2a3a5a", trousers="#2a2a34", hair="#6a5a4a", style="short", moust="#6a5a4a", arm=[(30, 40), (60, 20)], arm2=[(10, 50), (20, 100)]) if False else man(800, 890, 1.25, -1, coat="#2a3a5a", trousers="#2a2a34", hair="#6a5a4a", style="short", moust="#6a5a4a", sit=True, seat="#4a3020", arm=[(30, 40), (66, 12)])
    save("10_postmaster_story", b)

# =============================================================== 11  leaving town; the funeral procession
def s11():
    b = sky(400, "#b4c0cc", "#e8e0d0") + rect(0, 400, W, 500, "#a8a888")
    b += "".join(path(f"M{x} 520 l0 -140 l40 -20 l40 20 l0 140 Z", c) for x, c in ((60, "#d8c8a0"), (200, "#c8b888"), (1300, "#d8c8a0"), (1440, "#b8a878"))) + path("M0 580 L1600 540 L1600 640 L0 700 Z", "#8a7a5a")
    b += rect(0, 700, W, 200, "#b8a878") + path("M0 760 C500 720 1000 780 1600 720", "none", "#9a8a5a", 6)
    # the coffin procession going left
    b += rect(560, 620, 280, 36, "#5a3a22", 4) + rect(580, 600, 240, 26, "#2a2430") + "".join(rect(600 + k * 60, 574, 6, 28, "#c9a24c") for k in range(4)) + "".join(line(560 + k * 70, 656, 560 + k * 70, 716, "#2a1a12", 6) for k in range(5))
    for i, x in enumerate((480, 900, 1000, 1080)): b += figure_tiny(x, 760, 2.0, ("#3a3a40", "#2a2a30", "#4a4a50", "#3a3038")[i])
    b += britchka(420, 880, .5, -1) if False else britchka(1250, 880, .5, -1)
    save("11_funeral_road", b)

# =============================================================== 11b  the troika
def s11b():
    b = sky(560, "#2a3a6a", "#e8a868") + hill(520, "#4a5a48", 11, 30) + rect(0, 580, W, 320, "#6a7a52") + mist(620, 2, 6, "#f0e0d0", .3)
    b += path("M0 840 C400 760 900 780 1600 700 L1600 900 L0 900 Z", "#8a7050") + path("M0 860 C400 800 900 820 1600 750", "none", "#c8aa78", 6)
    b += "".join(path(f"M{x} {y} l240 -6", "none", "#f4e6c8", 3, op(.5)) for x, y in ((100, 700), (200, 740), (300, 780), (60, 640)))
    b += horse(640, 760, 1.05, 1, "#6a3c24") + horse(820, 740, 1.05, 1, "#8a8078") + horse(1000, 720, 1.05, 1, "#3a2a22")
    b += path("M500 700 L640 690", "none", "#3a2518", 6) + wheel(380, 750, 50) + wheel(520, 760, 56) + rect(330, 640, 260, 40, "#2e3a52", 8) + man(430, 690, .5, 1, **CHI, sit=True, arm=[(10, 50), (30, 70)])
    save("11b_troika", b)


# =============================================================== 2.I  Tentetnikov in his dressing-gown
def s21():
    b = wall("#7a8a6a", "#6a7a5a", "#4a3022", 650) + window(1140, 110, 300, 340, ("#a8c8dc", "#e8efe0"), rain=False, curtain="#8a5a3a")
    b += books_shelf(60, 120, 380, 500, 9, 6) + rect(60, 100, 380, 20, "#4a3020")
    b += rect(560, 500, 420, 120, "#6a3a2a", 16) + rect(540, 470, 460, 70, "#7a4a34", 20) + rect(540, 520, 40, 120, "#5a2a1c", 10) + rect(960, 520, 40, 120, "#5a2a1c", 10)
    b += man(800, 640, 1.0, 1, coat="#8a7aa0", trousers="#c8c0a8", hair="#6a4a2a", style="short", sit=True, arm=[(30, 60), (70, 54)], shirt="#efe9dc") if False else man(760, 640, 1.2, 1, coat="#8a7aa0", trousers="#5a5a68", hair="#6a4a2a", style="short", sit=True, arm=[(30, 60), (70, 64)], shirt="#efe9dc")
    b += rug(900, 840, 620, "#6a3a32") + table(1330, 640, 150, 120, "#3a2418") + candle(1330, 560, 1.0)
    b += man(1100, 880, 1.1, -1, **CHI, arm=[(14, 64), (40, 80)]) 
    save("21_tentetnikov", b)

# =============================================================== 2.II  General Betrishchev
def s22():
    b = wall("#8a7a5a", "#7a6a4a", "#4a3022", 650) + window(1160, 110, 280, 320, ("#a8c8dc", "#e8efe0"), rain=False, curtain="#3a4a6a")
    b += frame(240, 120, 200, 260, "#c9a24c") + path("M340 160 C300 200 300 270 340 320 C380 270 380 200 340 160 Z", "#3a3a4a") + circ(340, 215, 24, "#d8b898")
    b += rect(520, 520, 520, 130, "#5a3a2a", 16) + rect(500, 470, 560, 80, "#6a4a34", 20)
    b += man(780, 640, 1.35, -1, coat="#8a3a3a", trousers="#e8e0c8", hair="#cfc9c0", style="short", wide=1.35, sit=True, arm=[(30, 60), (70, 60)], shirt="#efe9dc")
    b += woman(1060, 870, 1.15, -1, dress="#f4efe0", hair="#e8c070", style="bun", arm=[(14, 60), (26, 100)])
    b += man(400, 880, 1.15, 1, **CHI, arm=[(12, 70), (24, 110)]) + rug(800, 850, 640, "#5a3a32") + lamp(1450, 640, .8)
    save("22_general_betrishchev", b)

# =============================================================== 2.III  Petukh's dinner
def s23():
    b = wall("#d8c8a0", "#cdbb90", "#7a5a38", 650) + window(1180, 110, 260, 300, ("#a8c8dc", "#e8efe0"), rain=False, curtain="#a8603a") + window(140, 110, 260, 300, ("#a8c8dc", "#e8efe0"), rain=False, curtain="#a8603a")
    b += table(800, 650, 1000, 200, "#f2ecd8") + path("M360 590 C420 540 820 540 980 580 L1060 600 L990 626 C860 640 480 640 360 620 Z", "#b88a50") + path("M1060 600 l40 -26 l0 52 Z", "#b88a50") + circ(380, 590, 6, "#3a2a1c")
    b += "".join(plate(1100 + k * 90, 646, ("#d88a4a", "#a8c870", "#d8c890", "#c8503a")[k % 4], .9) for k in range(4)) + cup(700, 640) + cup(760, 644) + rect(560, 500, 30, 100, "#2a4a2a")
    b += man(300, 890, 1.3, 1, coat="#7aa05a", trousers="#c8b878", hair="#4a3424", style="short", wide=1.5, sit=True, seat="#6a3a2a", arm=[(40, 60), (90, 40)], moust="#4a3424")
    b += man(1250, 890, 1.2, -1, **CHI, sit=True, seat="#6a3a2a", arm=[(30, 64), (60, 70)])
    b += man(1440, 900, 1.15, -1, coat="#3a4a6a", trousers="#2a2a34", hair="#e0c070", style="short", sit=True, seat="#6a3a2a", arm=[(24, 60), (50, 72)])
    b += child(620, 900, 1.5, 1, col="#6a8aa0", hair="#8a5a2a") + child(1000, 900, 1.4, -1, col="#a8606a", hair="#6a4a2a")
    save("23_petukh_dinner", b)

# =============================================================== 2.III b  Koshkarev's office on the estate
def s23b():
    b = wall("#8a8a72", "#7a7a64", "#3a2a1c", 640) + window(700, 110, 220, 270, ("#a8c8dc", "#e8efe0"), rain=False, curtain="#4a5a3a")
    for k in range(4): b += rect(80 + k * 120, 130, 100, 380, "#5a4630", 4) + "".join(rect(90 + k * 120, 150 + j * 60, 80, 40, "#e8e0c8") for j in range(6))
    for k in range(3): b += table(980 + k * 200, 700 - k * 20, 180, 120, "#4a3a28") + rect(930 + k * 200, 580 - k * 20, 100, 14, "#e8e0c8")
    for i, x in enumerate((1000, 1200, 1400)): b += man(x + 10, 900 - i * 18, .95, -1, coat=("#4a4a3a", "#5a3a3a", "#3a4a5a")[i], trousers="#2a2a30", hair="#3a2a1c", style="short", sit=True, seat="#4a3020", arm=[(24, 56), (50, 62)])
    b += man(560, 880, 1.3, 1, coat="#3a4a3a", trousers="#2a2a34", hair="#cfc9c0", style="short", moust="#4a4a4a", arm=[(30, 40), (70, 30)], arm2=[(10, 60), (20, 108)]) + man(330, 890, 1.15, 1, **CHI, arm=[(12, 70), (26, 110)])
    save("23b_koshkarev_office", b)

# =============================================================== 2.IV  Kostanzhoglo's farm
def s24():
    b = sky(400, "#9ac4e0", "#f4ecc8") + bumps(380, "#7a9a5a", 21, 12, 60, 130)
    for k, c in enumerate(("#c8b45a", "#8aaa5a", "#d0a850", "#7a9a50")): b += path(f"M0 {430+k*70} L{W} {410+k*70} L{W} {480+k*70} L0 {500+k*70} Z", c)
    b += hut(280, 560, 1.5, 0, "#b8a27c", "#8a6a3a") + hut(560, 530, 1.1, 0, "#c8b080", "#7a5a3a") + rect(1180, 300, 12, 250, "#5a4a38") + "".join(path(f"M1186 300 L{1186+math.cos(a)*150:.0f} {300+math.sin(a)*150:.0f}", "none", "#e8e0c8", 14) for a in (0.4, 2.0, 3.6, 5.2)) + path("M1130 560 L1186 340 L1242 560 Z", "#8a7a5a")
    b += "".join(birch(x, 700, h, x, fol=1.1) for x, h in ((100, 300), (1420, 330), (1510, 280)))
    b += rect(0, 760, W, 140, "#8a9a58") + tufts(5, 780, 890, 60, "#5a7a3a")
    b += man(500, 880, 1.2, 1, coat="#3a3a30", trousers="#2a2a26", hair="#1c141a", style="short", moust="#1c141a", arm=[(30, 40), (110, 20)]) + man(780, 890, 1.1, -1, **CHI, arm=[(12, 70), (26, 112)]) + man(940, 890, 1.15, -1, coat="#4a5a7a", trousers="#2a2a34", hair="#e0c070", style="short", arm=[(10, 70), (20, 112)])
    b += cow(1100, 850, .8, -1) + cow(1250, 840, .7, 1, "#c8c0b0")
    save("24_kostanzhoglo_farm", b)

# =============================================================== 2.V  Murazov visits Chichikov
def s25():
    b = rect(0, 0, W, H, "#3a3630") + wall("#5a5448", "#4a4438", "#2a241c", 680) + rect(1100, 150, 200, 240, "#1a1a1e") + "".join(rect(1140 + k * 40, 150, 8, 240, "#6a6a70") for k in range(4)) + rect(1100, 270, 200, 8, "#6a6a70") + rect(1100, 150, 200, 240, "#8a9ab0", 0, op(.25))
    b += rect(150, 560, 520, 40, "#6a5a42", 6) + rect(170, 600, 14, 80, "#5a4a32") + rect(640, 600, 14, 80, "#5a4a32") + rect(240, 520, 160, 40, "#8a7a62", 10) + rect(560, 640, 120, 100, "#7a4a2a", 6) + rect(560, 624, 120, 22, "#c9a24c", 4)
    b += table(900, 700, 300, 100, "#4a3a28") + candle(900, 600, 1.3) + glow(900, 560, 260, "#ffc873", .45)
    b += man(430, 780, 1.2, 1, **{**CHI, "coat": "#5a3a4a"}, sit=True, arm=[(20, 60), (50, 70)])
    b += man(1100, 880, 1.25, -1, coat="#8a8a82", trousers="#4a4a46", hair="#e8e4dc", style="short", beard=("#e0dcd4", 50), arm=[(20, 64), (50, 76)])
    save("25_murazov_visit", b)

# =============================================================== 2.V b  the governor-general addresses the officials
def s25b():
    b = wall("#cdbb90", "#c2b080", "#8a6a42", 700) + "".join(rect(x, 100, 110, 420, "#e8e0c8") + rect(x + 12, 112, 86, 396, "#7a8a9a") for x in (110, 1380))
    b += rect(560, 540, 480, 200, "#6a2a2a", 0) + rect(540, 520, 520, 40, "#8a3a3a") + rect(500, 740, 600, 20, "#7a5a3a")
    b += rect(0, 700, W, 200, "#a8844a") + "".join(line(0, 700 + k * 40, W, 700 + k * 40, "#8a6a38", 3) for k in range(5))
    b += man(800, 760, 1.5, 1, coat="#2a3a6a", trousers="#2a2a34", hair="#cfc9c0", style="short", moust="#cfc9c0", chain=True, arm=[(30, 40), (90, 10)], arm2=[(10, 60), (20, 108)])
    for i, x in enumerate((220, 330, 440, 1160, 1270, 1380, 1490)): b += man(x, 860 + (i % 2) * 20, 1.0, 1 if x < 800 else -1, coat=("#3a4a3a", "#4a3a4a", "#2a2a3a", "#4a4a3a", "#3a3a5a", "#5a3a3a", "#3a4a5a")[i], trousers="#2a2a30", hair=("#3a2a1c", "#cfc9c0", "#6a4a2a", "#2a2018", "#8a6a3a", "#4a4a4a", "#5a4a3a")[i], style="short", arm=[(12, 66), (22, 112)])
    save("25b_prince_speech", b)

# =============================================================== covers
def cover(ru):
    S = 3000; b = ""
    i = _id(); b += f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0e1428"/><stop offset=".4" stop-color="#26305a"/><stop offset=".62" stop-color="#6a5a7a"/><stop offset=".74" stop-color="#d8986a"/><stop offset="1" stop-color="#3a3030"/></linearGradient></defs><rect width="{S}" height="{S}" fill="url(#{i})"/>'
    r = R(21); b += "".join(circ(r.uniform(0, S), r.uniform(0, 1500), r.uniform(1.5, 4), "#f4e6c8", op(f"{r.uniform(.4,.9):.2f}")) for _ in range(90))
    b += circ(2400, 1300, 150, "#f4ead0", op(.9)) + circ(2400, 1300, 260, "#f4ead0", op(.12))
    # souls: small pale flames rising over the village
    r = R(5)
    for _ in range(46):
        x, y = r.uniform(300, 2700), r.uniform(1350, 2000); s = r.uniform(.5, 1.3)
        b += path(f"M{x:.0f} {y:.0f} q{-14*s:.0f} {-34*s:.0f} 0 {-70*s:.0f} q{14*s:.0f} {34*s:.0f} 0 {70*s:.0f} Z", "#f6e6b0", op(f"{r.uniform(.45,.9):.2f}")) + glow(x, y - 35 * s, 40 * s, "#ffe9a0", .25)
    b += bumps(2150, "#2a3446", 61, 10, 150, 300, S) + rect(0, 2200, S, 800, "#222a38")
    for x, y, s_ in ((300, 2300, 2.6), (780, 2260, 2.2), (1180, 2300, 2.4), (2250, 2280, 2.4), (2650, 2320, 2.8)):
        b += hut(x, y, s_, 0, "#4a4a52", "#3a3a44") + rect(x - 20 * s_, y - 70 * s_, 36 * s_, 30 * s_, "#ffd27a")
    b += path("M1200 2300 C1400 2500 700 2700 1100 3000 L2200 3000 C1800 2700 2000 2500 1700 2300 Z", "#4a4034", op(.9))
    b += britchka(1750, 2780, 2.4, -1) if False else britchka(1450, 2800, 2.4, 1)
    b += rect(0, 2880, S, 120, "#101620", 0, op(.5))
    A, T = ("НИКОЛАЙ ГОГОЛЬ", ["Мёртвые", "души"]) if ru else ("NIKOLAI GOGOL", ["Dead", "Souls"])
    fs = 340
    b += f'<text x="1500" y="330" text-anchor="middle" font-family="Georgia, serif" font-size="92" letter-spacing="30" fill="#e3c27a">{A}</text>'
    for k, ln in enumerate(T):
        b += f'<text x="1500" y="{640 + k*(fs+10)}" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="{fs}" fill="#f1e6cc">{ln}</text>'
    yy = 640 + (len(T) - 1) * (fs + 10) + 90
    b += f'<rect x="1200" y="{yy}" width="600" height="8" fill="#e3c27a"/><rect x="1330" y="{yy+30}" width="340" height="5" fill="#e3c27a"/>'
    save("cover_ru" if ru else "cover", b, S, S)

if __name__ == "__main__":
    for f in (s01, s02, s03, s03b, s04, s04b, s05, s06, s07, s08, s09, s10, s11, s11b, s21, s22, s23, s23b, s24, s25, s25b): f()
    cover(False); cover(True)

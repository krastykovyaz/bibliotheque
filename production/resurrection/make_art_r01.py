#!/usr/bin/env python3
"""Resurrection, picture maker 01: chapters 1.I - 1.XVII (the spring town and the convoy, the aunts' house, the studio, the court room, the game of gorelki, Easter night)."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *

# ---------------------------------------------------------------- people
def nekh(x, y, s=1.0, flip=1, **k):      # grown Nekhludov: dark coat, short dark-brown beard and moustache
    k.setdefault("coat", "#2a2a36")
    return man(x, y, s, flip, hair="#4a2e1e", style="short", beard=("#4a2e1e", 44), moust="#4a2e1e", tall=1.04, wide=1.0, **k)

def nekh_young(x, y, s=1.0, flip=1, **k):  # the student / the young officer: clean-shaven
    k.setdefault("coat", "#3a4a58")
    return man(x, y, s, flip, hair="#4a2e1e", style="short", moust="#6a4a34", tall=1.04, wide=.92, **k)

def katya(x, y, s=1.0, flip=1, **k):     # a young girl: black hair, white dress
    k.setdefault("dress", "#efe9dc")
    return woman(x, y, s * .94, flip, hair="#16101a", style="long", wide=.9, **k)

def soldier(x, y, s=1.0, flip=1):
    b = man(0, 0, 1, 1, coat="#6c6a5c", trousers="#4a4a42", hair="#3a2a20", style="short", moust="#3a2a20", wide=1.1,
            arm=[(20, 60), (36, 70)], arm2=[(16, 62), (36, 56)])
    b += line(38, -10, 46, -400, "#2a1a10", 7) + line(46, -400, 47, -440, "#cfd6de", 4)   # rifle with bayonet
    b += rect(-22, -330, 56, 14, "#2a2a32", 3) + path("M-20 -328 C-10 -362 26 -362 34 -328 Z", "#3a3a44")
    return g(b, x, y, s, flip)

def prisoner(x, y, s=1.0, flip=1):       # Maslova as a prisoner: grey gown, white kerchief
    b = woman(0, 0, 1, 1, dress="#7a7a7e", hair="#f0ece6", style="scarf", wide=1.0, arm=[(10, 60), (20, 96)], arm2=[(-4, 58), (10, 96)])
    return g(b, x, y, s, flip)

def aunt_marya(x, y, s=1.0, flip=1, **k):   # the elder, stern
    k.setdefault("dress", "#3e3a4a")
    return woman(x, y, s, flip, hair="#b4b0aa", style="bun", wide=1.2, **k)

def aunt_sofya(x, y, s=1.0, flip=1, **k):   # the younger, kind
    k.setdefault("dress", "#7a5a6a")
    return woman(x, y, s, flip, hair="#c8c4bc", style="bun", wide=.95, **k)

def chair(x, y, s=1.0, col="#4a2e1c", flip=1):
    return g(rect(-40, -90, 80, 14, col, 5) + rect(-38, -76, 10, 76, col) + rect(28, -76, 10, 76, col) + rect(-42, -200, 12, 118, col, 5), x, y, s, flip)

def star_field(seed, n, y1=420):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, y1), r.uniform(1, 2.4), "#f6f2e0", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(n))

def mist(y, h, seed, col="#dfe6ea", o=.35, n=9):
    r = R(seed); b = ""
    for _ in range(n):
        b += ell(r.uniform(-100, W + 100), y + r.uniform(0, h), r.uniform(200, 420), r.uniform(26, 60), col, op(f"{r.uniform(o * .5, o):.2f}"))
    return b

def puddle(x, y, rx, col="#8a9aae", o=.8):
    return ell(x, y, rx, rx * .13, col, op(o))


# ---------------------------------------------------------------- 1. the spring town, the convoy
def spring_street():
    b = vgrad(0, 0, W, 520, "#9ec4dc", "#d6e4e0", "#f2e4c0")
    b += cloud_(300, 130, 1.1) + cloud_(1180, 90, .9) + cloud_(820, 200, .6)
    # far town: roofs, a church with domes
    r = R(4)
    for i in range(14):
        x = i * 130 - 40; hh = r.uniform(80, 160)
        b += rect(x, 470 - hh, 124, hh + 60, r.choice(["#c9b99a", "#b8a98a", "#d6c9aa", "#c2aa8e"])) + path(f"M{x-8} {470-hh} L{x+62} {470-hh-34} L{x+132} {470-hh} Z", r.choice(["#7a4a3c", "#5a5a60", "#6a4838"]))
        for k in range(3):
            b += rect(x + 14 + k * 38, 470 - hh + 24, 20, 30, "#4a4a58")
    b += rect(1120, 250, 90, 260, "#e8e0cc") + path("M1112 252 L1165 170 L1218 252 Z", "#4a7a5a") + circ(1165, 160, 22, "#d9a850") + line(1165, 134, 1165, 100, "#d9a850", 4)
    b += rect(1260, 330, 56, 170, "#e8e0cc") + path("M1254 332 L1288 276 L1322 332 Z", "#3a6a5a") + circ(1288, 268, 12, "#d9a850")
    # the street, cobbled, in perspective; green grass in the gaps
    b += path("M0 470 L1600 470 L1600 900 L0 900 Z", "#8a8478")
    b += path("M0 520 C400 500 900 500 1600 530 L1600 900 L0 900 Z", "#9a9488")
    r = R(9)
    for row in range(22):
        yy = 540 + row * row * .9 + row * 4
        sc = .45 + row * .075
        x = -r.uniform(0, 80) * sc
        while x < W + 80:
            w_ = 62 * sc * r.uniform(.8, 1.15)
            b += ell(x + w_ / 2, yy, w_ / 2, 12 * sc, r.choice(["#8a8478", "#7a766c", "#aaa496", "#928c7e"]), 'stroke="#5a564e" stroke-width="2"')
            x += w_ + 6 * sc
        for _ in range(int(14 * sc)):
            gx = r.uniform(0, W)
            b += "".join(path(f"M{gx:.0f} {yy+8:.0f} q{d*.3:.0f} {-16*sc:.0f} {d*sc:.0f} {-r.uniform(18, 34)*sc:.0f}", "none", r.choice(["#5ea03a", "#7ab848", "#4a9030"]), 3) for d in (-12, 0, 12))
    # a spring birch with fresh leaves, left; a courtyard wall with grass on top, right
    b += rect(0, 400, 120, 110, "#b8a88a") + tree_birch(90, 640, 440)
    # birds
    b += "".join(path(f"M{x} {y} q8 -8 16 0 q8 -8 16 0", "none", "#2a2a32", 3) for x, y in ((520, 210), (570, 180), (640, 240), (470, 260)))
    # the convoy: soldier, Maslova between, soldier; heading away toward the town
    b += soldier(620, 760, .62, -1) + prisoner(760, 790, .62, -1) + soldier(900, 830, .64, -1)
    b += ell(760, 794, 60, 8, "#00000040") + ell(620, 764, 50, 8, "#00000040") + ell(900, 834, 56, 8, "#00000040")
    # passers-by, tiny
    b += man(240, 650, .36, 1, coat="#6a5a3a", trousers="#2a2a30", hair="#4a3a2a", beard=("#4a3a2a", 50)) + woman(330, 646, .34, 1, dress="#7a4a3a", hair="#3a2a24", style="scarf")
    b += man(1320, 640, .34, -1, coat="#3a3a4a", hair="#2a2020")
    return b

def cloud_(x, y, s, col="#fbf6ea"):
    return g(ell(0, 0, 150, 30, col) + ell(-50, -24, 70, 34, col) + ell(40, -32, 80, 40, col) + ell(100, -10, 60, 26, col), x, y, s, 1, op(.92))

def tree_birch(x, base, h):
    r = R(11)
    b = rect(x - 10, base - h, 20, h, "#e8e2d4") + "".join(rect(x - 10, base - h + 30 + i * 62, 20, 7, "#3a3430") for i in range(6))
    for i in range(3):
        b += path(f"M{x} {base-h*.6+i*30:.0f} Q{x+60+i*20} {base-h*.8:.0f} {x+120+i*10} {base-h*.74-i*20:.0f}", "none", "#d8d2c4", 7)
    for _ in range(40):
        b += ell(x + r.uniform(-90, 150), base - h + r.uniform(-30, 110), r.uniform(18, 34), r.uniform(10, 18), r.choice(["#9acb5a", "#82b848", "#b4d874"]), op(.9))
    return b


# ---------------------------------------------------------------- 2. the old aunts' house: little Katusha
def aunts_room():
    b = wall("#c7a672", "#b8955f", "#6a4a30", 640)
    b += window(1040, 120, 340, 380, sky=("#9ec4dc", "#e8e4c8"), rain=False, curtain="#a8504a")
    # icon corner with a little lamp
    b += rect(140, 150, 150, 200, "#4a2e1c", 4) + rect(152, 162, 126, 176, "#c79a4a") + ell(215, 220, 36, 44, "#5a3a24") + circ(215, 196, 22, "#e4b89a") + glow(215, 380, 70, "#ffc873", .6) + ell(215, 384, 10, 14, "#ffd070") + line(215, 340, 215, 372, "#5a4a30", 3)
    # table with samovar
    b += rug(740, 770, 460, "#7a3a38")
    b += table(700, 520, 420, 160, "#f2ecda") + samovar(760, 520, 1.0) + cup(590, 522, 1.1) + cup(650, 530, 1.0) + plate(850, 530, "#d89a4a", 1.0)
    # the two aunts at the table, the little girl standing near them
    b += chair(430, 720, 1.5) 
    b += aunt_marya(430, 720, 1.35, 1, sit=True, arm=[(30, 56), (96, 70)])
    b += chair(1000, 720, 1.5, flip=-1)
    b += aunt_sofya(1000, 720, 1.35, -1, sit=True, arm=[(24, 58), (60, 76)])
    b += katya(800, 800, .8, 1, dress="#f4efe6", arm=[(14, 60), (34, 96)])
    b += g(path("M-46 -228 C-60 -280 -30 -330 -20 -230 Z", "#16101a") + rect(-26, -246, 22, 18, "#e07a92", 5), 800, 800, .75)
    b += "".join(glow(x, y, 160, "#fff0c0", .25) for x, y in ((1200, 300),))
    return b


# ---------------------------------------------------------------- 3. Nekhludov's studio, the easel turned to the wall
def studio():
    b = rect(0, 0, W, 640, "#bcb6a4") + rect(0, 0, W, 90, "#a8a290", 0, op(.6))
    b += vgrad(0, 640, W, 260, "#6a5238", "#3a2a1c")
    b += "".join(line(800 + (x - 800) * .5, 640, x, 900, "#2a1c10", 3, op(.4)) for x in range(-500, 2100, 160))
    # a tall north window with grey light
    b += rect(990, 70, 460, 480, "#2a1a14", 4) + vgrad(1004, 84, 432, 452, "#c7d4de", "#e8eef0") + line(1220, 84, 1220, 536, "#2a1a14", 10) + line(1004, 250, 1436, 250, "#2a1a14", 8) + line(1004, 400, 1436, 400, "#2a1a14", 8)
    b += rect(980, 540, 480, 22, "#4a3a2a") + glow(1220, 400, 460, "#f4f8fa", .35)
    b += path("M840 510 L1000 90 L1020 90 L1020 520 Z", "#7a8a96", None, 0, op(.28))
    # easel, canvas turned face to the wall (we see the back: stretcher bars)
    b += path("M360 780 L440 330 M600 780 L520 330 M480 800 L480 330", "none", "#5a3a22", 16)
    b += rect(340, 270, 280, 330, "#d8cdb0", 4) + rect(352, 282, 256, 306, "#a8987a") + line(352, 282, 608, 588, "#8a7a5e", 10) + line(608, 282, 352, 588, "#8a7a5e", 10) + rect(340, 600, 280, 18, "#5a3a22")
    # dust, a plaster head, a drape, a jar of brushes, a palette on a stool, stacked canvases
    b += rect(740, 560, 90, 120, "#d8d2c2") + ell(785, 520, 46, 58, "#e8e2d4") + path("M758 500 q27 -22 54 0", "none", "#c8c2b2", 5) + circ(768, 516, 5, "#9a948a") + circ(802, 516, 5, "#9a948a")
    b += rect(700, 680, 170, 16, "#a8a090")
    b += g(rect(-34, -66, 68, 66, "#8a8070") + rect(-30, -70, 60, 8, "#6a6258") + "".join(line(-18 + i * 12, -70, -22 + i * 16, -130, "#4a3a28", 3) for i in range(4)), 1040, 640)
    b += g(ell(0, 0, 70, 46, "#c8a070") + circ(-24, -4, 8, "#c0402a") + circ(0, -12, 8, "#2a5a8a") + circ(24, 0, 8, "#d8b030") + circ(8, 14, 8, "#4a8a4a") + circ(-50, 10, 5, INK), 190, 700, 1.0)
    b += rect(80, 560, 140, 22, "#d8cdb0") + rect(70, 590, 150, 26, "#cfc4a6") + rect(90, 620, 150, 30, "#d8cdb0") + rect(0, 380, 130, 220, "#d8cdb0", 4) + rect(10, 392, 110, 196, "#9a8c70")
    b += g(path("M0 0 C-30 -60 -10 -150 40 -190 C120 -200 130 -100 110 0 Z", "#7a5a6a"), 1360, 700, 1.4)
    b += glow(560, 830, 260, "#fff4d8", .15)
    # sunbeam dust
    r = R(5)
    b += "".join(circ(r.uniform(700, 1100), r.uniform(150, 600), r.uniform(1.5, 3), "#fff", op(.5)) for _ in range(40))
    # Nekhludov passes through the studio toward the study, a well-groomed figure in a frock coat, not looking at the easel
    b += nekh(1130, 840, 1.0, -1, arm=[(10, 60), (8, 100)])
    b += ell(1130, 846, 60, 9, "#00000050")
    return b


# ---------------------------------------------------------------- 4. the court room: portrait of the Tsar, the Zertsalo, the dais
def court():
    b = rect(0, 0, W, 660, "#a8987a") + rect(0, 0, W, 60, "#7a6a50")
    b += "".join(rect(x, 80, 18, 580, "#8f805f", 0, op(.5)) for x in range(20, W, 120))
    b += vgrad(0, 660, W, 240, "#6a4a30", "#2e2018") + "".join(line(800 + (x - 800) * .45, 660, x, 900, "#1a0e08", 3, op(.4)) for x in range(-600, 2300, 140))
    # high windows on both sides
    for x in (60, 1420):
        b += rect(x, 90, 120, 300, "#3a2a1c", 4) + vgrad(x + 10, 100, 100, 280, "#cfdce4", "#f0ecd8") + line(x + 60, 100, x + 60, 380, "#3a2a1c", 6) + line(x + 10, 240, x + 110, 240, "#3a2a1c", 5)
    # the portrait of the Tsar in a heavy gold frame (no face), the icon with its lamp, the dais
    b += rect(600, 60, 400, 300, GOLD, 6) + rect(620, 80, 360, 260, "#4a3a3a") + ell(800, 190, 80, 100, "#5a1a22") + path("M740 170 C740 130 860 130 860 170 L860 280 L740 280 Z", "#7a6a50") + circ(800, 145, 26, "#d8a888") + rect(748, 232, 104, 16, GOLD) + circ(784, 190, 6, GOLD) + circ(816, 190, 6, GOLD)
    b += rect(250, 120, 140, 190, "#4a2e1c", 4) + rect(262, 132, 116, 166, GOLD) + ell(320, 200, 32, 40, "#5a3a24") + circ(320, 178, 20, "#e4b89a") + glow(320, 330, 60, "#ffc873", .6) + line(320, 300, 320, 330, "#5a4a30", 3)
    b += rect(260, 310, 120, 8, "#4a2e1c")
    # the dais with its three steps
    b += rect(430, 520, 740, 140, "#5a3a24") + rect(430, 510, 740, 20, "#7a5230")
    for k in range(3):
        b += rect(470 - k * 20, 660 - k * 18 - 2 + 0, 660 + k * 40, 22, "#6a4628") + rect(470 - k * 20, 660 - k * 18 + 16, 660 + k * 40, 6, "#2a1a10")
    # the long table with green cloth, three judges behind it, the Zertsalo in the middle (a pyramid with an eagle)
    b += judge(620, 590, 1) + judge(800, 590, 1.08, True) + judge(980, 590, 1, True, grey=True)
    b += rect(470, 450, 660, 190, "#2f5a3a") + rect(470, 450, 660, 14, "#3f7a4a") + rect(470, 630, 660, 12, "#1a3a24") + rect(560, 500, 480, 6, GOLD, 0, op(.6))
    b += path("M780 420 L800 310 L820 420 Z", "#c9d4cc", "#c79a4a", 4) + circ(800, 300, 10, GOLD) + path("M788 300 l-20 -8 l16 -6 Z M812 300 l20 -8 l-16 -6 Z", GOLD)
    b += rect(780, 420, 40, 24, "#c79a4a")
    # the secretary's table and the bench of jurors (left), the dock with soldiers (right)
    b += rect(190, 560, 220, 70, "#2f5a3a") + rect(190, 628, 220, 10, "#1a3a24")
    for i in range(6):
        b += man(160 + i * 74, 780, .46, 1, coat=["#3a3a4a", "#5a4a3a", "#2a3a3a", "#4a3a4a", "#6a5a4a", "#3a4a5a"][i], hair=["#3a2a20", "#7a7a72", "#2a2020", "#5a3a24", "#a8a8a0", "#3a2a20"][i], sit=True, seat="#5a3a24")
    b += rect(100, 780, 520, 18, "#5a3a24") + rect(100, 796, 520, 8, "#2a1a10")
    b += rect(1190, 640, 330, 20, "#5a3a24") + rect(1190, 660, 330, 10, "#2a1a10") + rect(1200, 540, 14, 110, "#4a2e1c") + rect(1500, 540, 14, 110, "#4a2e1c") + rect(1200, 540, 314, 12, "#4a2e1c")
    b += soldier(1260, 800, .52, -1) + soldier(1470, 800, .52, -1)
    b += prisoner(1362, 790, .5, -1) + ell(1362, 794, 36, 6, "#00000040")
    # lamps of the day, dust in the sunbeams
    b += path("M180 90 L360 90 L200 640 L40 640 Z", "#fff6d8", None, 0, op(.1)) + path("M1420 90 L1600 90 L1560 640 L1380 640 Z", "#fff6d8", None, 0, op(.1))
    return b

def judge(x, y, s=1.0, beard=False, grey=False):
    h = "#9a9a92" if grey else "#6a4a34"
    b = man(0, 0, 1, 1, coat="#2a3a5a", hair=h, style="short", wide=1.25, beard=(h, 50) if beard else None, moust=h, arm=[(26, 70), (50, 120)])
    b += rect(-48, -272, 96, 22, GOLD, 8)
    return g(b, x, y, s)


# ---------------------------------------------------------------- 5. gorelki on the mown meadow
def gorelki():
    b = vgrad(0, 0, W, 560, "#f2c07a", "#f6dca0", "#cfe0b8")
    b += glow(1000, 430, 420, "#ffd890", .6) + circ(1000, 450, 46, "#fff0c8")
    b += hill(480, "#7a9a58", 7, 20) + hill(520, "#8aaa5e", 8, 18)
    b += tree(160, 520, 280, leaf=("#4a6a38", "#5a7a44", "#3a5a30"), seed=3) + tree(1500, 500, 260, leaf=("#4a6a38", "#5a7a44", "#3a5a30"), seed=5) + tree(1380, 520, 200, seed=9)
    # the aunts' house in the distance, windows lit, a veranda
    b += house(520, 530, .9, "#d9cdb0", "#7a4a3a", True)
    b += vgrad(0, 540, W, 360, "#98b66a", "#6e9048", "#4e7238")
    # mown meadow stripes and haycocks
    r = R(2)
    for i in range(7):
        b += ell(800, 560 + i * 54 + i * i * 2, 900, 14 + i * 3, "#b4cc78", op(.35))
    b += tufts(6, 560, 880, 80, "#c8d88a")
    for x, y, s in ((300, 640, .8), (1240, 620, .7), (1450, 740, 1.1)):
        b += g(path("M-60 0 C-50 -80 -20 -110 0 -112 C20 -110 50 -80 60 0 Z", "#d4b45a") + line(0, -112, 0, 0, "#a8883a", 3), x, y, s)
    # the lilac bush, right, with white blossoms already dropping
    for _ in range(80):
        b += circ(1200 + r.uniform(-130, 160), 600 - r.uniform(0, 220), r.uniform(10, 24), r.choice(["#3f6a34", "#4e7a3a", "#34582c"]))
    for _ in range(50):
        b += circ(1200 + r.uniform(-130, 160), 600 - r.uniform(40, 230), r.uniform(4, 8), r.choice(["#f4f0f4", "#e4dcec", "#fff"]))
    # the game: two lines of players facing the same way, a pair running, hands joined
    runners = [(300, 760, "#8a5a4a"), (520, 700, "#4a6a8a"), (800, 710, "#8a6a3a"), (1020, 760, "#6a4a7a")]
    for x, y, c in runners:
        b += nekh_young(x, y, .5, 1, coat=c, trousers="#3a3030") if False else ""
    b += woman(380, 700, .44, 1, dress="#8a6aa0", hair="#5a3a24", style="bun") + nekh_young(420, 700, .5, 1, coat="#3a4a58", trousers="#2a2a34")
    b += man(520, 700, .5, 1, coat="#7a6a3a", trousers="#3a3a3a", hair="#3a2a20", beard=("#3a2a20", 40), wide=.9)
    b += woman(940, 640, .4, -1, dress="#a8746a", hair="#9a7a4a", style="bun") + woman(1040, 650, .42, -1, dress="#6a8a6a", hair="#6a4a34", style="bun")
    # Nekhludov and Katya running hand in hand toward the lilac: she has her black plait and white dress, a pink ribbon
    b += ell(800, 806, 74, 8, "#00000040") + ell(742, 796, 40, 6, "#00000030")
    b += nekh_young(850, 800, .74, 1, coat="#3a4a58", trousers="#2a2a34", arm=[(30, 52), (80, 72)], arm2=[(-24, 40), (-34, 84)])
    b += katya(760, 800, .7, 1, dress="#f4efe6", arm=[(26, 50), (86, 64)], arm2=[(-14, 56), (-16, 104)])
    b += g(path("M-46 -228 C-70 -280 -50 -330 -36 -230 Z", "#16101a") + rect(-34, -246, 20, 16, "#e07a92", 5), 760, 800, .66)
    # a few white petals drifting
    b += "".join(ell(1000 + r.uniform(-200, 100), 500 + r.uniform(0, 280), 5, 3, "#f8f4f8", op(.8)) for _ in range(24))
    return b


# ---------------------------------------------------------------- 6. Easter night: a rider in the thaw, the lit church ahead
def easter_ride():
    b = vgrad(0, 0, W, 900, "#10182c", "#1a2640", "#2a3448")
    b += star_field(3, 70) + mist(300, 260, 4, "#aab6c8", .22)
    # the dark far fields with snow patches, then the churchyard with lit bowls
    b += hill(430, "#1c2430", 2, 20) + hill(470, "#242e3a", 5, 14)
    for x, y, w_ in ((200, 520, 200), (520, 560, 140), (900, 520, 240), (1360, 540, 180)):
        b += ell(x, y, w_, 14, "#c2ccd8", op(.5))
    # the church with a white wall and a belfry, windows glowing, a ring of fire bowls (plooshki)
    b += rect(1010, 330, 200, 160, "#d8d4c4") + path("M1000 332 L1110 270 L1220 332 Z", "#4a5a6a") + rect(1090, 190, 40, 90, "#d8d4c4") + path("M1082 192 L1110 130 L1138 192 Z", "#3a6a5a") + circ(1110, 124, 10, GOLD) + rect(1100, 210, 20, 40, "#2a3040")
    b += circ(1110, 394, 26, "#ffc873") + glow(1110, 394, 130, "#ffc873", .6) + rect(1052, 430, 28, 60, "#ffc873") + rect(1140, 430, 28, 60, "#ffc873") + rect(1090, 432, 40, 58, "#6a3a24")
    r = R(8)
    for i in range(16):
        x = 920 + i * 26 + r.uniform(-6, 6); y = 512 + 10 * math.sin(i)
        b += glow(x, y - 6, 34, "#ffb050", .8) + path(f"M{x:.0f} {y:.0f} c-8 -14 4 -20 0 -34 c10 10 12 22 0 34 Z", "#ffd070")
    # small crowd, dark, going to the church
    b += "".join(man(930 + i * 40, 540, .3, 1, coat="#2a2a30", hair="#1a1618") for i in range(3)) + "".join(woman(1060 + i * 40, 542, .28, 1, dress="#4a3a4a", hair="#2a2020", style="scarf") for i in range(3))
    # the road: dark mud, puddles reflecting the lights
    b += path("M-40 900 L-40 700 C300 660 700 600 1010 560 L1060 560 C760 640 420 740 360 900 Z", "#2a2a2e") + path("M360 900 C420 740 760 640 1060 560 L1200 560 C900 650 780 760 760 900 Z", "#34343a")
    b += puddle(620, 700, 140, "#e0b070", .55) + puddle(430, 800, 200, "#8aa0c0", .6) + puddle(980, 600, 70, "#f0c078", .6) + puddle(220, 860, 170, "#7a90b0", .5)
    b += ell(1160, 640, 360, 18, "#cdd6e0", op(.4)) + ell(1400, 780, 300, 20, "#cdd6e0", op(.35))
    # black bare birches; one ghostly each side
    for x, h in ((70, 460), (240, 380), (1530, 420)):
        b += rect(x - 8, 900 - h, 16, h, "#2a2a30") + "".join(path(f"M{x} {900-h+i*70} q{(-1)**i*90} -50 {(-1)**i*160} -60", "none", "#2a2a30", 5) for i in range(1, 5))
    # the young officer riding the brother's black stallion through the water, slowly, with his hunting cloak
    b += horse(560, 770, .72, 1, "#201a1e") + g(man(0, 0, 1, 1, coat="#3a4a58", hair="#4a2e1e", style="short", sit=True, arm=[(30, 50), (80, 90)]), 570, 676, .38)
    b += puddle(560, 786, 130, "#f0c078", .35)
    b += mist(760, 140, 12, "#c4cfdc", .1, 5)
    return b


# ---------------------------------------------------------------- 7. the maids' room window, the lamp, the fog and the river ice
def foggy_window():
    b = vgrad(0, 0, W, 900, "#0e1424", "#1c2638", "#3a4658")
    b += star_field(7, 30, 200)
    # the log wall of the house with the lit window of the maids' room
    b += rect(260, 120, 820, 780, "#32241a") + "".join(rect(260, 150 + i * 62, 820, 6, "#1c1410", 0, op(.8)) for i in range(13))
    b += path("M230 140 L670 30 L1110 140 Z", "#241a14") + rect(230, 128, 880, 24, "#1c1410")
    b += rect(460, 260, 400, 340, "#1c1410", 6) + rect(480, 280, 360, 300, "#f0b860") + glow(660, 440, 420, "#ffb850", .45)
    b += "".join(rect(480 + i * 120, 280, 8, 300, "#3a2a1c") for i in range(1, 3)) + rect(480, 400, 360, 8, "#3a2a1c")
    # inside: the lamp on a table, a girl at the table, head resting on her hand, her black hair; her plait
    b += rect(520, 500, 280, 14, "#6a4a2c") + glow(740, 470, 130, "#fff0b0", .7) + g(path("M-10 0 L10 0 L16 -34 L-16 -34 Z", "#e8c070") + rect(-3, -50, 6, 18, "#fff2c0"), 740, 500, 1.3) + circ(740, 440, 14, "#ffe890")
    b += g(katya(0, 0, 1, 1, dress="#efe9dc", sit=True, arm=[(20, 36), (30, 60)], arm2=[(-4, 38), (16, 32)]), 640, 580, .66) if False else ""
    b += g(woman(0, 0, 1, 1, dress="#efe9dc", hair="#16101a", style="long", sit=True, arm=[(20, 36), (50, 40)], arm2=[(0, 40), (22, 30)]), 610, 590, .68)
    b += rect(520, 590, 90, 10, "#3a2a1c", 0, op(.6))
    # the porch steps in front, puddles with the reflection of the window, a pair of boots? no: just a lantern left on the post
    b += rect(430, 640, 460, 18, "#4a3624") + rect(410, 658, 500, 18, "#3a2a1c") + rect(390, 676, 540, 18, "#2e2218") + rect(1010, 560, 22, 340, "#241a14")
    b += puddle(660, 800, 330, "#f0b860", .35) + puddle(300, 860, 240, "#8aa0c0", .3)
    # the white fog filling the air, thick near the ground
    b += mist(250, 300, 21, "#d4dde6", .14, 7) + mist(640, 260, 22, "#e0e8ee", .4, 12) + mist(760, 140, 23, "#dfe6ec", .5, 10)
    # the river, to the right, in the fog: grey ice floes, breaking, and a crack of dark water
    b += path("M1100 600 L1600 560 L1600 900 L1160 900 Z", "#2a3446") + path("M1100 600 L1600 560 L1600 600 L1140 640 Z", "#3a4658")
    r = R(31)
    for i in range(16):
        x = 1160 + r.uniform(0, 400); y = 640 + r.uniform(0, 240); w_ = r.uniform(60, 150)
        b += path(f"M{x:.0f} {y:.0f} l{w_:.0f} {r.uniform(-14, 6):.0f} l{r.uniform(10, 40):.0f} {r.uniform(14, 26):.0f} l{-w_*.8:.0f} {r.uniform(6, 20):.0f} Z", "#d0dae4", "#8a98aa", 2, op(f"{r.uniform(.5, .85):.2f}"))
    b += path("M1200 700 q80 -20 160 8 q60 24 140 6", "none", "#10182a", 12, op(.8))
    b += mist(580, 200, 24, "#dfe6ec", .5, 9)
    b += glow(660, 440, 220, "#ffb850", .3)
    return b


ITEMS = [
 dict(name="r01_spring_street", fn=spring_street, part="1.I", para=5, alt="A town street in spring with grass pushing between the cobbles; two soldiers lead a woman prisoner in a grey gown and white kerchief.",
      fig=None, art_part=True),
 dict(name="r01_aunts_house", fn=aunts_room, part="1.II", para=3, alt="Two old ladies take tea by a samovar in a warm country room; a small black-eyed girl in a white dress stands between them.",
      fig={"caption": "The aunts and little Katusha", "caption_ru": "Тетушки и маленькая Катюша"}, art_part=False),
 dict(name="r01_studio", fn=studio, part="1.IV", para=1, alt="A painter's studio in grey light: an easel with the canvas turned to the wall, a plaster head, brushes and a palette; a gentleman in a frock coat passes.",
      fig={"caption": "The abandoned studio", "caption_ru": "Брошенная мастерская"}, art_part=False),
 dict(name="r01_court_hall", fn=court, part="1.VII", para=19, alt="The court room: the Tsar's portrait, an icon, the mirror pyramid on the green table with three judges, the jurors' bench and the dock with soldiers.",
      fig={"caption": "The court room", "caption_ru": "Зала суда"}, art_part=False),
 dict(name="r01_gorelki", fn=gorelki, part="1.XII", para=8, alt="Summer evening on a mown meadow: young people play tag; a student and a black-haired girl in white run hand in hand toward a lilac bush.",
      fig={"caption": "The game of gorelki", "caption_ru": "Игра в горелки"}, art_part=False),
 dict(name="r01_easter_ride", fn=easter_ride, part="1.XV", para=2, alt="On Easter night a rider on a dark horse picks his way through puddles and thawing snow toward a church ringed by fire bowls.",
      fig={"caption": "Easter night", "caption_ru": "Пасхальная ночь"}, art_part=False),
 dict(name="r01_fog_window", fn=foggy_window, part="1.XVII", para=2, alt="A night of white fog: a lit window with a lamp and a girl at a table; to the right the river ice is breaking into floes.",
      fig={"caption": "The window in the fog", "caption_ru": "Окно в тумане"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({"name": it["name"], "part": it["part"], "para": it["para"], "alt": it["alt"], "fig": it["fig"], "art_part": it["art_part"]})
    json.dump(meta, open("art_meta_r01.json", "w"), ensure_ascii=False, indent=1)
    print(len(ITEMS), "pictures")

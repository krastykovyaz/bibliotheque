#!/usr/bin/env python3
"""Resurrection, picture maker 04: chapters 1.LI - 2.VIII (the prison, the visiting room, the cell, Kuzminskoye road, the aunts' manor, the village, the night yard)."""
import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *


# ---------------------------------------------------------------- cast
def nekh(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#26262e")
    return man(x, y, s, flip, hair="#4a3224", style="short", beard=("#4a3224", 58), moust="#4a3224", tall=1.07, wide=1.0, **k)


def maslova(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#8c8c8a")
    return woman(x, y, s * .92, flip, hair="#ece8e0", style="scarf", **k)


def prisoner(x, y, s=1.0, flip=1, coat="#b8aa80", **k):
    return man(x, y, s, flip, coat=coat, trousers="#9a8e68", hair="#4a4038", style="bald", **k)


def guard(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, coat="#3a4a3e", trousers="#2a2a2e", hair="#3a2a20", style="short", moust="#3a2a20", wide=1.05, **k)


def muzhik(x, y, s=1.0, flip=1, coat="#c8c0b0", **k):
    return man(x, y, s, flip, coat=coat, trousers="#a89c86", hair="#7a5a3a", style="short", beard=("#7a5a3a", 52), wide=.95, **k)


def baba(x, y, s=1.0, flip=1, dress="#9a4a3a", **k):
    return woman(x, y, s, flip, dress=dress, hair="#d8d0c0", style="scarf", wide=1.1, **k)


def boy(x, y, s=1.0, flip=1, col="#e8e4dc"):
    return child(x, y, s, flip, col, "#c8a878")


def kadka(x, y, s=1.0):
    return g(path("M-34 -70 L34 -70 L28 0 L-28 0 Z", "#7a5230") + rect(-36, -76, 72, 10, "#9a6a3a") + line(-34, -50, 34, -50, "#3a2a1c", 4) + line(-30, -22, 30, -22, "#3a2a1c", 4), x, y, s)


def iron_bars(x, y, w, h, col="#1a1a20", n=6):
    return "".join(rect(x + i * w / (n - 1) - 3, y, 6, h, col) for i in range(n)) + rect(x, y + h * .5, w, 6, col)


def cloud(x, y, s, col="#e8e4dc", o=1.0):
    return g(ell(0, 0, 120, 34, col) + ell(-60, -18, 60, 34, col) + ell(30, -30, 70, 40, col) + ell(80, -8, 60, 28, col), x, y, s, 1, op(o))


def hut(x, y, s=1.0, wall_="#9a7a52", thatch="#7a6a3c", flip=1):
    b = rect(-130, -120, 260, 120, wall_) + "".join(line(-130, -100 + i * 22, 130, -100 + i * 22, "#6a4e30", 3) for i in range(5))
    b += path("M-160 -112 L-100 -190 L100 -190 L160 -112 Z", thatch) + path("M-150 -112 Q0 -96 150 -112", "none", "#5a4a28", 6)
    b += rect(-84, -90, 38, 34, "#3a4a58") + rect(-82, -88, 34, 30, "#8a9aa8", e=op(.5)) + rect(30, -92, 50, 92, "#4a3220") + rect(-130, 0, 260, 8, "#6a5a40")
    return g(b, x, y, s, flip)


# ---------------------------------------------------------------- scenes
def prison_corridor():
    b = rect(0, 0, W, 640, "#8e8a78") + rect(0, 0, W, 90, "#5e5a4c")
    # arches / pilasters
    for i in range(0, 9):
        x = i * 210 - 20
        b += rect(x, 90, 28, 550, "#6e6a58")
    # cell doors with grilles
    for i in range(7):
        x = 70 + i * 224
        b += rect(x, 250, 120, 390, "#4a3a28", 4) + rect(x + 36, 290, 48, 36, "#1c1a1e") + iron_bars(x + 36, 290, 48, 36, "#8a8a8a", 3)
        b += rect(x + 8, 400, 104, 8, "#2a2018") + circ(x + 100, 470, 6, "#b8a060")
    # gaslights
    for x in (330, 780, 1230):
        b += glow(x, 190, 190, "#ffd890", .5) + rect(x - 6, 120, 12, 36, "#2a2a2a") + path(f"M{x-20} 190 L{x+20} 190 L{x+12} 150 L{x-12} 150 Z", "#e8c878")
    # barred window at the far right, sun
    b += rect(1360, 200, 180, 280, "#2a2420", 6) + vgrad(1370, 210, 160, 260, "#f6e8b8", "#cfe0e8") + iron_bars(1370, 210, 160, 260, "#2a2420", 4)
    b += path("M1370 470 L1000 640 L1560 640 L1530 470 Z", "#f6e8b8", e=op(.22))
    # floor
    b += vgrad(0, 640, W, 260, "#6a5a48", "#2a2018") + rect(0, 636, W, 8, "#3a2e22")
    for x in range(-200, 1900, 150):
        b += line(800 + (x - 800) * .5, 644, x, 900, "#1a1410", 3, op(.4))
    # the people walking left: four shaved-headed prisoners with tubs, a warder, the superintendent and Nekhludov
    b += g(prisoner(0, 0, 1) + kadka(70, -150, .9) + path("M20 -228 L70 -186", "none", "#5a3a22", 7), 150, 790, .9)
    b += g(prisoner(0, 0, 1, 1) + kadka(70, -150, .9) + path("M20 -228 L70 -186", "none", "#5a3a22", 7), 330, 800, .94)
    b += prisoner(560, 820, 1.0, -1) + prisoner(700, 810, .97, -1)
    b += g(kadka(0, 0, 1), 640, 830, 1.0)
    # superintendent (blue-grey uniform, tired, in front) and Nekhludov
    b += man(1010, 870, 1.18, 1, coat="#34406a", trousers="#2a2a3a", hair="#8a7a6a", style="bald", moust="#8a7a6a", wide=1.05, arm2=[(-6, 60), (4, 100)])
    b += nekh(1290, 880, 1.22)
    return b


def visiting_room():
    b = rect(0, 0, W, 640, "#a49c84") + rect(0, 560, W, 80, "#00000028") + vgrad(0, 640, W, 260, "#7a6044", "#3a2a1c")
    for x in range(-300, 1900, 160):
        b += line(800 + (x - 800) * .45, 644, x, 900, "#2a1a10", 3, op(.35))
    # two dirty windows
    for x in (560, 900):
        b += rect(x - 10, 130, 170, 250, "#3a2e22") + vgrad(x, 140, 150, 230, "#cfd2c8", "#e8dcc0") + line(x + 75, 140, x + 75, 370, "#3a2e22", 8) + line(x, 250, x + 150, 250, "#3a2e22", 6)
    b += path("M560 380 L420 640 L900 640 L710 380 Z", "#f4ecc8", e=op(.12))
    # the big peeling stove at the left
    b += rect(40, 180, 260, 460, "#c8c0a8") + rect(40, 180, 260, 26, "#a89e86") + path("M70 300 L110 340 L90 420 L130 470 L100 560 L60 600 Z", "none", "#8c826a", 5) + rect(140, 520, 80, 90, "#2a2420", 6)
    # the black height measure and the great icon of Christ
    b += rect(1380, 150, 24, 490, "#1a1618") + "".join(rect(1368, 180 + i * 58, 48, 6, "#c8c0a8") for i in range(8)) + rect(1362, 140, 60, 16, "#1a1618")
    b += rect(1090, 120, 220, 330, "#c79a4a", 10) + rect(1106, 136, 188, 298, "#4a3020", 6) + circ(1200, 230, 44, "#d8b890") + path("M1160 230 C1170 300 1230 300 1240 230 L1240 190 C1210 170 1190 170 1160 190 Z", "#3a2418")
    b += path("M1130 430 C1140 330 1260 330 1270 430 Z", "#7a2a2a") + circ(1200, 232, 46, "none", 'stroke="#f0d070" stroke-width="5" opacity=".9"')
    b += rect(1196, 440, 8, 0, "#000") + glow(1200, 470, 60, "#ff9a50", .5) + path("M1200 490 L1188 470 L1212 470 Z", "#a02830") + circ(1200, 464, 5, "#ffd070")
    # warders by the stove
    b += guard(380, 700, .9, 1) + guard(120, 700, .9)
    # the superintendent behind a desk with Nekhludov on a chair
    b += rect(900, 640, 360, 14, "#5a3a22") + rect(920, 654, 14, 140, "#3a2414") + rect(1230, 654, 14, 140, "#3a2414") + rect(940, 620, 120, 20, "#efe6d2") + circ(1190, 624, 10, "#fff0c0", op(.5))
    b += man(1160, 790, 1.02, -1, coat="#34406a", trousers="#2a2a3a", hair="#8a7a6a", style="bald", moust="#8a7a6a", sit=True, seat="#5a3a22", wide=1.05)
    b += nekh(560, 800, 1.1, 1, sit=True, seat="#5a3a22", arm=[(24, 70), (70, 80)])
    # groups: the old man in blue spectacles holding a young prisoner woman's hand, the boy, the loving pair
    b += man(790, 870, 1.0, 1, coat="#4a4a58", hair="#c8c4bc", style="bald", beard=("#c8c4bc", 60), sit=True, seat="#6a4a2e", arm=[(30, 70), (70, 86)])
    b += woman(990, 880, 1.0, -1, dress="#8c8c8a", hair="#ece8e0", style="scarf", sit=True, seat="#6a4a2e", arm=[(30, 70), (-66, 80)])
    b += boy(870, 900, 1.35, 1, "#4a5a7a")
    b += man(1380, 880, 1.0, -1, coat="#4a3a2c", hair="#2a1c18", style="short", sit=True, seat="#6a4a2e", arm=[(16, 70), (-28, 90)])
    b += woman(1500, 880, 1.0, -1, dress="#d8c8a8", hair="#e4cf94", style="long")
    b += woman(260, 880, 1.0, 1, dress="#2a2a38", hair="#2a2428", style="bun", sit=True, seat="#6a4a2e")
    b += man(120, 880, 1.0, -1, coat="#4a4a3a", hair="#3a2a20", style="short", sit=True, seat="#6a4a2e")
    return b


def prison_cell():
    b = rect(0, 0, W, 620, "#6a6858") + rect(0, 0, W, 80, "#4e4c40") + vgrad(0, 620, W, 280, "#4a3c2e", "#1c140e")
    b += rect(0, 590, W, 40, "#00000030")
    # high barred window with a cold slanting light
    b += rect(630, 90, 340, 190, "#2a2824", 6) + vgrad(646, 104, 308, 162, "#d8e4e8", "#bccad2") + iron_bars(646, 104, 308, 162, "#2a2824", 6)
    b += path("M650 270 L330 620 L860 620 L950 270 Z", "#e8eef0", e=op(.14))
    # wooden bunks (nary) along the right and left walls
    for (x0, w) in ((40, 560), (1000, 560)):
        b += rect(x0, 400, w, 24, "#6a4a2c") + rect(x0, 424, 20, 200, "#4a3220") + rect(x0 + w - 20, 424, 20, 200, "#4a3220") + rect(x0 + w // 2 - 10, 424, 20, 200, "#4a3220")
        b += rect(x0, 640, w, 14, "#5a3a22") + rect(x0 + 10, 654, 14, 100, "#4a3220") + rect(x0 + w - 24, 654, 14, 100, "#4a3220")
        b += rect(x0 + 20, 380, 120, 22, "#a89c84", 8) + rect(x0 + w - 150, 382, 110, 20, "#8a7a6a", 8)
    # bundles and a tin kettle
    b += ell(780, 640, 56, 40, "#8a7a5a") + ell(900, 650, 40, 30, "#9a8a68") + rect(700, 600, 40, 40, "#8a8e92", 6)
    # Maslova on the high bunk, legs dangling, hands on knees; she faces right
    b += maslova(1210, 506, 1.0, 1, sit=True, arm=[(10, 60), (40, 40)], arm2=[(0, 60), (30, 54)])
    # the others: Menshova the old woman, the consumptive woman with a baby, the warder-woman with a stocking, Fedosya setting out rolls
    b += baba(210, 650, 1.0, 1, dress="#6a5a4a", sit=True, seat="#5a3a22")
    b += woman(420, 760, 1.0, -1, dress="#9a8c78", hair="#ece8e0", style="scarf", wide=1.1, sit=True, seat="#5a3a22", arm=[(14, 60), (40, 56)])
    b += ell(436, 650, 22, 16, "#e8e0d0")
    b += woman(1400, 840, 1.0, -1, dress="#7a6a58", hair="#d8d0c0", style="scarf", wide=1.15)
    b += woman(700, 880, 1.05, 1, dress="#9a8a78", hair="#ece8e0", style="scarf", wide=1.1)
    b += child(1050, 850, 1.1, 1, "#b88a6a", "#c8a878") + child(1120, 860, 1.0, -1, "#6a7a8a", "#6a4a2a")
    # rolls on a shelf
    b += rect(1180, 560, 200, 12, "#4a3220") + "".join(circ(1200 + i * 38, 548, 15, "#c8924a") + circ(1200 + i * 38, 548, 5, "#6a4a2a") for i in range(5))
    return b


def road_to_kuzminskoye():
    b = vgrad(0, 0, W, 520, "#7aa6cf", "#c7dcea") + cloud(300, 150, 1.4, "#9aa4b0", .9) + cloud(900, 110, 1.2, "#707a8c", .9) + cloud(1400, 210, 1.5, "#f4f0e6") + cloud(560, 260, .8, "#f4f0e6")
    b += hill(430, "#4a7040", 3, 18) + path("M0 440 C200 400 420 420 640 436 C820 400 1100 420 1600 400 L1600 520 L0 520 Z", "#6a8a48")
    # forests in new leaf at the horizon
    for i in range(14):
        b += ell(40 + i * 120, 430 + (i % 3) * 6, 80, 30, ["#3f6a38", "#4e7a3c", "#35582f"][i % 3])
    # fields: young green and brown ploughed with ploughmen
    b += rect(0, 470, W, 430, "#587f3c")
    b += path("M0 500 L1600 470 L1600 560 L0 600 Z", "#3f6a30") + path("M0 600 L1600 560 L1600 650 L0 720 Z", "#6a4e34") + path("M0 720 L1600 650 L1600 720 L0 800 Z", "#4c7634")
    for k in range(12):
        b += line(0, 612 + k * 7, 1600, 566 + k * 6, "#4e3826", 2, op(.6))
    b += tufts(4, 480, 560, 30, "#2e5428")
    # larks
    for (x, y) in ((520, 260), (1100, 330), (300, 340)):
        b += path(f"M{x-14} {y} q14 -12 14 0 q0 -12 14 0", "none", "#2a2420", 3)
    # ploughmen far off
    b += horse(1180, 604, .16, -1, "#7a5a3a") + muzhik(1210, 606, .26, -1) + horse(660, 592, .14, 1, "#4a3424") + muzhik(630, 594, .24)
    # the road and the tarantass with two horses
    b += path("M-40 900 L-40 820 C300 780 760 740 1180 700 L1640 640 L1640 700 C1180 760 700 830 300 900 Z", "#c8a878") + path("M-40 840 C300 800 760 760 1180 722", "none", "#a88a5a", 5)
    b += tufts(8, 700, 880, 40, "#2e5428")
    b += horse(540, 800, .52, 1, "#8a5a34") + horse(430, 806, .5, 1, "#d8d2c4")
    b += path("M610 768 L760 742", "none", "#2a1a10", 5)
    b += rect(740, 700, 170, 40, "#2a3a5a", 8) + rect(720, 668, 60, 50, "#2a3a5a", 8) + path("M740 742 L910 742 L890 770 L760 770 Z", "#1a1a20") + circ(776, 786, 26, "#2a1a10") + circ(776, 786, 8, "#8a7a5a") + circ(884, 786, 26, "#2a1a10") + circ(884, 786, 8, "#8a7a5a")
    b += man(790, 706, .5, 1, coat="#3a3a4a", hair="#3a2a20", style="short", sit=True, seat="#2a3a5a") + nekh(852, 706, .5, 1, sit=True)
    return b


def window_by_river():
    # looking out through the small casement of the aunts' house over the garden to the river, mill and washerwomen
    b = rect(0, 0, W, H, "#6a4e34")
    sky = vgrad(300, 60, 1000, 560, "#a8d0ec", "#e6f0d8")
    b += sky + hill(430, "#6a9650", 5, 20, 1600, 640) + rect(300, 520, 1000, 100, "#4e7a3c")
    # the apple trees and willows of the garden, in white blossom
    for (x, base, h, c) in ((380, 600, 260, "#e8e0dc"), (520, 590, 220, "#d8e4d0"), (1180, 600, 270, "#e8dcdc"), (1080, 590, 200, "#c8dcc0")):
        b += tree(x, base, h, "#3a2a1c", (c, "#f0e8e4", "#a8c090"), x)
    # river, the mill with its wheel and the washerwomen with paddles
    b += rect(300, 500, 1000, 70, "#7ab0cc") + path("M300 520 q60 -10 120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0", "none", "#d8ecf4", 3)
    b += rect(760, 380, 160, 130, "#7a5a3a") + path("M740 384 L840 330 L940 384 Z", "#4a3a2a") + circ(740, 480, 52, "none", 'stroke="#4a3220" stroke-width="10"') + "".join(line(740, 480, 740 + 52 * __import__("math").cos(a), 480 + 52 * __import__("math").sin(a), "#4a3220", 6) for a in (0, .78, 1.57, 2.36, 3.14, 3.93, 4.71, 5.5))
    for x in (500, 590, 1040):
        b += baba(x, 520, .22, 1, dress=("#a04a3a" if x != 590 else "#4a6a9a")) + line(x + 8, 462, x + 28, 478, "#c8b890", 4)
    b += ell(620, 540, 30, 6, "#f0f0ea", op(.8))
    # the window frame (a small casement thrown open) and the sill cut by a knife with notes lying on it
    b += rect(250, 20, 1100, 60, "#8a6a44") + rect(250, 20, 50, 640, "#8a6a44") + rect(1300, 20, 50, 640, "#8a6a44") + rect(250, 600, 1100, 70, "#8a6a44")
    b += path("M250 80 L300 90 L300 600 L250 660 Z", "#6a4e34") + path("M1350 80 L1300 90 L1300 600 L1350 660 Z", "#6a4e34")
    b += rect(200, 640, 1200, 40, "#9a7a52") + "".join(line(240 + i * 120, 646, 280 + i * 120, 674, "#4a3220", 3) for i in range(10))
    b += rect(430, 624, 130, 16, "#efe6d2") + rect(470, 620, 130, 16, "#e4dcc4") + path("M880 640 L960 620 L960 640 Z", "#6a4e34")
    # wall below the window and the floor; Nekhludov sits at the left in profile, looking out
    b += rect(0, 680, W, 220, "#5a4230") + vgrad(0, 760, W, 140, "#4a3220", "#241810")
    b += nekh(150, 900, 1.5, 1, sit=True, seat="#3a2414", arm=[(30, 80), (96, 70)])
    b += rect(1420, 120, 130, 520, "#e8e0cc", 6) + rect(1440, 150, 90, 70, "#7a9a8a", 4) + rect(1440, 240, 90, 70, "#a8605a", 4)
    return b


def village_street():
    b = vgrad(0, 0, W, 460, "#78a6d2", "#d4e2ea") + cloud(400, 140, 1.3, "#f4f0e6") + cloud(1200, 190, 1.0, "#f4f0e6") + cloud(820, 90, .9, "#9aa4b0", .8)
    b += hill(420, "#6a8a48", 7, 18) + rect(0, 440, W, 460, "#7a8a50")
    # the glossy rolled road climbing up the street
    b += path("M500 900 L560 520 L1060 520 L1180 900 Z", "#b89a68") + path("M520 900 L576 520 L600 520 L580 900 Z", "#9a7c4c", e=op(.5))
    # huts, thatched, on both sides, shrinking up the street
    b += hut(250, 700, 1.15, "#a08258", "#8a7a44") + hut(130, 860, 1.4, "#8a6a44", "#6a5a34", 1) + hut(1350, 700, 1.15, "#9a7a52", "#7a6a3c", -1) + hut(1500, 870, 1.4, "#a89060", "#8a7a44", -1)
    b += hut(430, 560, .6, "#9a7a52", "#7a6a3c") + hut(1200, 560, .6, "#a08258", "#8a7a44", -1)
    # a heaped dung-cart with a long-legged blue foal bounding behind
    b += g(rect(-100, -110, 200, 80, "#7a5a3a") + rect(-110, -150, 220, 60, "#5a4630", 14) + circ(-60, -20, 40, "#3a2a1c") + circ(-60, -20, 12, "#8a7a5a") + circ(60, -20, 40, "#3a2a1c") + circ(60, -20, 12, "#8a7a5a") + rect(-80, -168, 150, 22, "#a89060", 6), 800, 740, .9)
    b += horse(1010, 740, .5, -1, "#6a3c24")
    b += horse(960, 790, .26, -1, "#8a9ab4")
    b += muzhik(700, 770, .78, -1, coat="#bdb4a2") + boy(1090, 780, 1.1, 1, "#8a4a3a")
    # Nekhludov in the middle of the street, tall, looking round
    b += nekh(560, 890, 1.12, 1)
    # three boys, white, smoke-grey and pink shirts
    b += boy(1210, 880, 1.15, -1, "#ece8e0") + boy(1290, 890, 1.0, -1, "#8a8a92") + boy(1370, 880, .85, -1, "#e8a0b0")
    b += tufts(9, 760, 880, 40, "#4e6a34")
    return b


def night_yard():
    b = vgrad(0, 0, W, 900, "#10182c", "#2e3a58") + "".join(circ(40 + (i * 137) % 1560, 20 + (i * 71) % 300, 2, "#e8eef6", op(.5)) for i in range(40))
    # black storm cloud rolling in from the right with lightning
    b += path("M1600 0 L1600 420 C1500 380 1300 440 1180 360 C1080 320 1020 220 1060 120 C1120 40 1300 80 1400 0 Z", "#0a0c16") + ell(1300, 200, 300, 120, "#14182a", op(.9))
    b += path("M1160 330 L1190 250 L1156 242 L1210 140", "none", "#fff4b0", 5) + glow(1190, 260, 160, "#e8f0ff", .35)
    # the rising moon, almost full, from behind a barn
    b += glow(420, 300, 280, "#fff0b8", .5) + circ(420, 300, 62, "#fbf2c8") + ell(410, 290, 14, 10, "#e8dca8", op(.6))
    b += path("M180 600 L180 470 L330 380 L480 380 L620 470 L620 600 Z", "#0e1018") + path("M150 470 L330 360 L480 360 L650 470 Z", "#161a26")
    # the ruined manor, broken porches, moonlit iron roof
    b += rect(760, 440, 600, 220, "#1a1c28") + path("M730 450 L900 340 L1220 340 L1390 450 Z", "#242a3a") + path("M740 448 L900 346 L1210 346", "none", "#9aa8c0", 4, op(.6))
    for x in (800, 900, 1000, 1100, 1200, 1300):
        b += rect(x, 500, 40, 70, "#0a0c14") + (rect(x + 4, 504, 32, 62, "#3a4a68", e=op(.4)) if x in (800, 1100) else "")
    b += path("M880 660 L880 600 L1000 600 L1000 650 L1040 660 Z", "#10121a") + path("M1020 660 L1020 620 L1120 620 L1120 660 Z", "#10121a")
    # ground, moon shadows across the yard
    b += vgrad(0, 640, W, 260, "#1e2a34", "#0c1018") + "".join(path(f"M{x} 660 L{x+90} 660 L{x+300} 900 L{x+90} 900 Z", "#000", e=op(.2)) for x in (60, 360))
    # shadow of the barn and an old well-sweep
    b += line(1460, 660, 1460, 520, "#0a0c14", 10) + line(1380, 540, 1540, 510, "#0a0c14", 8)
    # the garden tree with the little nightingale
    b += tree(150, 800, 330, "#0a0c14", ("#142030", "#1c2c3c", "#101a26"), 9) + ell(150, 560, 12, 8, "#c8b890") + path("M158 558 L174 552", "none", "#c8b890", 3) + circ(150, 556, 2, "#000")
    # the office doorway with its lamp, Nekhludov on the step in the light
    b += rect(540, 620, 250, 190, "#2a2018") + rect(560, 640, 210, 170, "#ffd890") + glow(660, 730, 300, "#ffc873", .5) + rect(660, 640, 8, 170, "#4a3220")
    b += nekh(660, 830, 1.25, 1, arm2=[(-8, 62), (-30, 50)])
    return b


ITEMS = [
    dict(name="r04_prison_corridor", fn=prison_corridor, part="1.LI", para=24, alt="A long prison corridor with barred cell doors and gas lamps; shaved prisoners carry tubs while the superintendent and Nekhludov walk past.",
         fig={"caption": "The prison corridor", "caption_ru": "Коридор острога"}, art_part=False),
    dict(name="r04_visiting_room", fn=visiting_room, part="1.LIV", para=1, alt="The prison visiting room: a big peeling stove, a height measure, an icon of Christ, and prisoners and visitors talking in small groups.",
         fig={"caption": "The visiting room", "caption_ru": "Комната свиданий"}, art_part=False),
    dict(name="r04_women_cell", fn=prison_cell, part="1.LIX", para=29, alt="In the women's cell, Maslova in a grey gown sits on a high bunk with her legs dangling, while other women and children gather with rolls for tea.",
         fig={"caption": "In the women's cell", "caption_ru": "В женской камере"}, art_part=False),
    dict(name="r04_road_kuzminskoye", fn=road_to_kuzminskoye, part="2.I", para=1, alt="A hired carriage drawn by two horses rolls along a country road through spring fields, with ploughmen and larks under a cloudy sky.",
         fig=None, art_part=True),
    dict(name="r04_window_river", fn=window_by_river, part="2.III", para=2, alt="Nekhludov sits at a small open window, looking over a blossoming garden to the river, the mill and women beating linen.",
         fig={"caption": "The sound of the mill", "caption_ru": "Шум мельницы"}, art_part=False),
    dict(name="r04_village_street", fn=village_street, part="2.IV", para=2, alt="A hot village street with thatched huts, dung carts climbing the road, a blue foal, and three small boys waiting for Nekhludov.",
         fig={"caption": "The village street", "caption_ru": "Деревенская улица"}, art_part=False),
    dict(name="r04_night_yard", fn=night_yard, part="2.VIII", para=4, alt="A night yard with a nearly full moon, a ruined manor with broken porches, a storm cloud with lightning and Nekhludov at a lit doorway.",
         fig={"caption": "A night before the storm", "caption_ru": "Ночь перед грозой"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_r04.json", "w"), ensure_ascii=False, indent=1)
    print(len(ITEMS), "pictures")

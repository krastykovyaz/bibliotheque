#!/usr/bin/env python3
"""The Brothers Karamazov, segment 06 (8.VIII - 10.II): eight illustrations."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

def bottle(x, y, col="#2c4a3a", s=1.0):
    return g(rect(-12, -70, 24, 70, col, 5) + rect(-5, -96, 10, 30, col) + rect(-6, -100, 12, 6, "#c9a24a") + rect(-8, -50, 16, 22, "#e8dfc8"), x, y, s)

def glass(x, y, s=1.0, wine="#b43a4a"):
    return g(path("M-12 -34 L12 -34 L8 -12 Q0 -6 -8 -12 Z", "#e8eef488") + path("M-10 -30 L10 -30 L7 -16 L-7 -16 Z", wine) + rect(-1, -12, 2, 12, "#dfe6ee") + rect(-9, -2, 18, 3, "#dfe6ee"), x, y, s)

def notes(x, y, w, h, col, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot})">' + rect(-w/2, -h/2, w, h, col, 3) + rect(-w/2+6, -h/2+6, w-12, h-12, "none", 0, 'stroke="#00000045" stroke-width="2"') + circ(0, 0, h*.2, "#00000020") + '</g>'

def dome(x, y, r, col, cross="#d9b050"):
    return path(f"M{x-r} {y} C{x-r*1.1} {y-r*1.1} {x-r*.2} {y-r*1.5} {x} {y-r*2.0} C{x+r*.2} {y-r*1.5} {x+r*1.1} {y-r*1.1} {x+r} {y} Z", col) + line(x, y-r*2.0, x, y-r*2.7, cross, 4) + line(x-r*.25, y-r*2.45, x+r*.25, y-r*2.45, cross, 4)

def planks(x, y, w, h, col, dark="#00000030", step=22):
    return rect(x, y, w, h, col) + "".join(line(x, yy, x+w, yy, "#00000038", 2) for yy in range(int(y)+step, int(y+h), step))

def light_win(x, y, w, h, lit=True, col="#ffcf78"):
    return rect(x-6, y-6, w+12, h+12, "#2a1a14") + rect(x, y, w, h, col if lit else "#2c3040") + line(x+w/2, y, x+w/2, y+h, "#2a1a14", 4) + line(x, y+h*.45, x+w, y+h*.45, "#2a1a14", 4) + (glow(x+w/2, y+h/2, w*1.6, "#ffc873", .45) if lit else "")

def schoolboy(x, y, s=1.0, flip=1, coat="#5a5e6a", hair="#7a5a3c", **k):
    return man(x, y, s * .68, flip, coat=coat, trousers="#2a2a34", hair=hair, style="short", wide=.8, tall=.92, **k)

def steam(seed, x, y, n=6):
    r = R(seed); b = ""
    for i in range(n):
        b += ell(x + r.uniform(-30, 30) - i*8, y - i*16, 20+i*4, 12+i*2, "#d8dde6", op(f"{.28-i*.03:.2f}"))
    return b

# 1 ------------------------------------------------ the feast at Mokroe
def mokroe_feast():
    b = wall("#6a4636", "#5a3a2c", "#2c1a14", 650)
    b += rect(0, 0, W, 60, "#00000030")
    b += light_win(560, 110, 230, 250, False, "#1c2236") + rect(560, 110, 230, 250, "#1c2236") + line(675, 110, 675, 360, "#2a1a14", 8) + line(560, 230, 790, 230, "#2a1a14", 8)
    b += window(1160, 110, 220, 240, ("#1c2236", "#2c3248"), False, 7, "#7a2a34", False)
    # stove with icon corner
    b += rect(1440, 220, 160, 440, "#c9bfa6") + rect(1440, 220, 160, 14, "#a89c80") + rect(1490, 300, 60, 70, "#2a2018", 6)
    b += rect(60, 130, 90, 120, "#7a5a30", 4) + rect(72, 142, 66, 96, "#c79a4a") + glow(105, 190, 90, "#ffd890", .5)
    # girls' chorus along the left wall
    for i, (xx, col) in enumerate(((190, "#7a3a44"), (300, "#3a5a7a"), (410, "#6a7a3a"), (500, "#8a5a7a"))):
        b += peasant_woman(xx, 650, 1.35, 1, dress=col, arm=[(10, 70), (30, 40)] if i % 2 else None)
    b += peasant(1290, 640, 1.4, -1, coat="#5a4a3a")
    # the people behind the table
    b += grushenka(560, 640, 1.65, 1, arm=[(38, 22), (50, -26)], dress="#25222c")
    b += dmitri(840, 640, 1.65, -1, arm=[(36, 40), (62, 4)], coat="#4a4a58")
    b += kalganov(1060, 640, 1.55, -1, arm2=[(16, 50), (40, 30)])
    b += maximov(1180, 640, 1.45, -1)
    b += polish_pan(1380, 640, 1.6, -1, coat="#4a3a54")
    b += polish_pan(1500, 640, 1.55, -1, coat="#3a3a4a", arm=[(20, 50), (40, 40)])
    b += table(740, 540, 960, 190, "#e9e2d0")
    for xx, c in ((380, "#2c4a3a"), (470, "#3a2c4a"), (1010, "#2c4a3a"), (1090, "#4a3a2c")): b += bottle(xx, 560, c, 1.0)
    for xx in (560, 650, 760, 880, 960): b += glass(xx, 570, 1.0)
    b += plate(700, 590, "#b8602c", .9) + plate(960, 596, "#8a3a3a", .8) + plate(480, 600, "#c89048", .8)
    b += lamp(850, 548, 1.0, "#c8603c")
    b += candle(620, 562, .8)
    b += rug(800, 800, 560, "#5a2a2e")
    b += rect(0, 0, W, H, "#ffb050", 0, op(".05"))
    return b

# 2 ------------------------------------------------ the inn at Mokroe, rainy night
def mokroe_inn_night():
    b = vgrad(0, 0, W, 640, "#0b1020", "#18203a", "#2a3050")
    r = R(31)
    for _ in range(26): b += circ(r.uniform(0, W), r.uniform(0, 160), r.uniform(1, 2), "#e8eef6", op(f"{r.uniform(.2,.6):.2f}"))
    b += ell(1320, 120, 150, 70, "#3a4260", op(.7)) + ell(300, 90, 220, 50, "#2c3450", op(.7))
    b += hill(560, "#0e1626", 4, 18) + rect(0, 600, W, 300, "#1c2232") + vgrad(0, 600, W, 300, "#202638", "#10141f")
    # birches far
    for i, xx in enumerate((60, 120, 1500, 1560)): b += rect(xx, 330, 12, 290, "#c9c8c0", 3, op(.6)) + ell(xx+6, 330, 60, 60, "#1a2a28", op(.9))
    # the inn: two storeys, gallery, steep roof
    b += planks(250, 330, 900, 290, "#4a3226", step=24) + rect(250, 480, 900, 14, "#2a1a14")
    b += path("M220 335 L420 210 L980 210 L1180 335 Z", "#241a20") + rect(420, 200, 560, 14, "#1a1218")
    for i in range(5):
        b += light_win(300 + i*172, 372, 64, 84, i != 3)
    for i in range(5):
        b += light_win(300 + i*172, 520, 64, 80, i in (1, 2, 4)) if i != 2 else ""
    b += rect(680, 520, 110, 100, "#2a1a14", 4) + rect(690, 530, 90, 90, "#5a3a24", 3) + glow(735, 600, 200, "#ffc873", .45)
    for xx in (260, 520, 680, 790, 1130): b += rect(xx-5, 476, 10, 144, "#2a1a14")
    b += rect(250, 470, 900, 10, "#2a1a14") + "".join(rect(xx, 440, 5, 32, "#2a1a14") for xx in range(262, 1150, 56)) + rect(250, 440, 900, 6, "#2a1a14")
    b += path("M660 620 L810 620 L830 650 L640 650 Z", "#3a2a22")
    # lantern on a post
    b += rect(1240, 380, 8, 260, "#1a1418") + rect(1226, 360, 36, 36, "#ffcf78", 4) + glow(1244, 378, 280, "#ffc873", .5)
    # wet yard with reflections
    b += ell(740, 740, 300, 28, "#ffc87340") + ell(1244, 700, 90, 14, "#ffc87330") + ell(420, 720, 200, 16, "#8a9ab030")
    # fence in front
    b += "".join(rect(xx, 800, 10, 100, "#10121a") for xx in range(0, W, 70)) + rect(0, 830, W, 8, "#10121a") + rect(0, 870, W, 8, "#10121a")
    # troika arriving from the right, facing left
    b += g(rect(-10, -170, 330, 50, "#2a2a30", 8) + path("M20 -170 L300 -170 L320 -250 L0 -230 Z", "#34343c") + circ(40, -60, 58, "#14141a") + circ(260, -60, 58, "#14141a") + circ(40, -60, 40, "#2a2a30") + circ(260, -60, 40, "#2a2a30"), 1240, 790, 1.0, 1)
    b += horse(1120, 800, 1.15, -1, "#5a3420") + horse(1070, 780, 1.1, -1, "#3a2a22") + horse(1020, 760, 1.05, -1, "#7a4a2a")
    b += steam(3, 800, 560, 6) + steam(4, 870, 540, 5)
    b += peasant(1330, 850, 1.1, -1, coat="#4a4a5a")
    b += trifon(735, 640, 1.05, 1, arm=[(20, 50), (36, 20)]) + circ(770, 560, 6, "#ffd890") + glow(770, 570, 100, "#ffc873", .6)
    b += dmitri(540, 760, 1.15, 1, arm=[(30, 40), (46, 10)])
    b += rain(5, 220, .5)
    return b

# 3 ------------------------------------------------ the garden at night, the lit window
def garden_lit_window():
    b = vgrad(0, 0, W, 560, "#070c18", "#10182a", "#1e2a3c")
    r = R(9)
    for _ in range(40): b += circ(r.uniform(0, W), r.uniform(0, 300), r.uniform(.8, 1.8), "#e8eef6", op(f"{r.uniform(.2,.7):.2f}"))
    b += circ(300, 120, 34, "#e8e4d0", op(.85)) + glow(300, 120, 200, "#c8d4e8", .25)
    b += rect(0, 500, W, 400, "#0e1a18") + vgrad(0, 540, W, 360, "#14221e", "#070d0c")
    # trees behind the fence
    b += tree(160, 560, 330, "#0e0c10", ("#0e1c1c", "#14282a", "#0a1618"), 3) + tree(470, 560, 280, "#0e0c10", ("#0e1c1c", "#14282a", "#0a1618"), 5) + tree(960, 560, 300, "#0e0c10", ("#0e1c1c", "#14282a", "#0a1618"), 8)
    # the house, right
    b += rect(1020, 130, 580, 440, "#1e1a22") + path("M990 140 L1090 60 L1600 60 L1600 140 Z", "#14101a")
    for i in range(3):
        b += rect(1070 + i*150, 400, 60, 100, "#1a1e28") 
    for i in range(3): b += rect(1070 + i*150, 200, 56, 90, "#161a24") if i != 1 else ""
    b += light_win(1220, 200, 56, 90, True, "#ffd27a") + glow(1248, 245, 380, "#ffc873", .35)
    b += path("M1220 290 L1276 290 L1130 640 L760 640 Z", "#ffcf7826")
    # the lodge, left, with a candle
    b += rect(30, 340, 330, 220, "#2a2020") + path("M10 345 L195 250 L380 345 Z", "#161218") + light_win(140, 400, 60, 70, True, "#ffcf78") + rect(250, 430, 56, 130, "#3a2a22")
    # the fence with an open wicket
    b += rect(0, 540, 560, 160, "#2a2018") + rect(780, 540, 820, 160, "#2a2018")
    for xx in list(range(0, 560, 40)) + list(range(780, 1600, 40)):
        b += path(f"M{xx} 540 L{xx+16} 524 L{xx+32} 540 L{xx+32} 700 L{xx} 700 Z", "#3a2e22") + line(xx+32, 540, xx+32, 700, "#10100c", 2)
    b += rect(0, 590, 560, 10, "#1a140e") + rect(780, 590, 820, 10, "#1a140e") + rect(0, 650, 560, 10, "#1a140e") + rect(780, 650, 820, 10, "#1a140e")
    b += rect(560, 520, 20, 190, "#241c14") + rect(760, 520, 20, 190, "#241c14")
    b += path("M580 540 L700 560 L700 700 L580 700 Z", "#3a2e22") + line(700, 560, 700, 700, "#10100c", 3)  # the wicket, swung open
    b += rect(580, 700, 180, 200, "#1a2420", 0, op(.7))
    # the path across the garden and the pestle far off
    b += path("M600 700 C640 760 560 820 700 900 L1020 900 C900 820 820 760 760 700 Z", "#2a3a30", None, 0, op(.7))
    b += g(rect(-4, -26, 8, 26, "#d4a84a", 2) + circ(0, -28, 8, "#e0b85a") + circ(0, 2, 8, "#e0b85a"), 770, 842, 1.0, 1, 'transform="rotate(70)"') if False else f'<g transform="translate(790 846) rotate(72)">' + rect(-4, -22, 8, 44, "#d4a84a", 3) + circ(0, -24, 8, "#e6bc5c") + circ(0, 24, 8, "#e6bc5c") + '</g>' + glow(790, 846, 60, "#ffd88a", .35)
    # bushes
    for i, xx in enumerate((100, 420, 900, 1180, 1480)): b += ell(xx, 720 + (i % 2) * 40, 120, 56, "#0a1612") + ell(xx+40, 700 + (i % 2) * 40, 90, 44, "#10201a")
    # Marfa with a candle at the lodge door
    b += marfa(330, 770, .95, 1, dress="#d8d2c4", arm=[(24, 50), (44, 24)]) + candle(375, 700, .5)
    b += rain(2, 0, .1)
    return b

# 4 ------------------------------------------------ the interrogation
def interrogation():
    b = wall("#2c4036", "#243a2e", "#2a1c16", 640)
    b += window(110, 120, 230, 290, ("#243a5a", "#7a8aa8"), False, 4, None, False)
    b += rect(500, 70, 90, 120, "#4a3a2c", 4) + rect(510, 80, 70, 100, "#6a4a30")
    b += rect(1180, 150, 260, 12, "#3a2a1e") + rect(1190, 100, 70, 50, "#6a5a40") + rect(1280, 114, 50, 36, "#5a4a36")
    b += rect(1460, 140, 140, 520, "#241a14") + rect(1470, 150, 120, 500, "#3a2a20")
    b += rug(760, 810, 700, "#3a2a34")
    b += ispravnik_(330) + prosecutor(560, 700, 1.6, 1, sit=True, seat="#3a2a20", coat="#4a3a3a", arm=[(20, 70), (60, 120)])
    b += official(800, 700, 1.6, 1, sit=True, seat="#3a2a20", coat="#3a4a6a", arm=[(30, 70), (90, 128)])
    b += table(600, 590, 860, 200, "#2c5a3c")
    b += paper_(520, 596) + paper_(700, 602) + paper_(840, 590)
    b += candle(430, 590, 1.1) + candle(880, 590, 1.1)
    b += dmitri(1190, 800, 1.7, -1, sit=True, seat="#3a2a20", tilt=-6, arm=[(-10, 60), (-40, 30)], arm2=[(-4, 70), (-30, 120)])
    b += glow(650, 520, 500, "#ffc873", .18)
    return b

def ispravnik_(x):
    return man(x, 700, 1.6, 1, sit=True, seat="#3a2a20", coat="#5a5a66", hair="#b8b4ac", moust="#b8b4ac", wide=1.1, arm=[(24, 70), (50, 120)])

def paper_(x, y):
    return rect(x-40, y-6, 80, 12, "#efe7d2", 2) + line(x-30, y-1, x+30, y-1, "#8a8070", 1)

# 5 ------------------------------------------------ the night road, troika
def night_troika():
    b = vgrad(0, 0, W, 560, "#080c18", "#141c30", "#2c3650")
    r = R(5)
    for _ in range(50): b += circ(r.uniform(0, W), r.uniform(0, 330), r.uniform(.8, 1.8), "#e8eef6", op(f"{r.uniform(.2,.7):.2f}"))
    b += ell(1250, 160, 280, 40, "#2a3248", op(.8)) + ell(380, 120, 220, 34, "#2a3248", op(.8))
    b += hill(520, "#0c1220", 7, 20) + hill(580, "#0a0e18", 2, 14)
    b += rect(0, 590, W, 310, "#14181f") + vgrad(0, 590, W, 310, "#262a32", "#0e1016")
    b += path("M0 700 C500 640 1000 650 1600 600 L1600 900 L0 900 Z", "#20242c") + path("M0 780 C500 730 1000 720 1600 700", "none", "#10141a", 6)
    for xx in (80, 260, 1330, 1480): b += rect(xx, 380, 14, 230, "#c9c8c0", 3, op(.55)) + ell(xx+7, 380, 56, 70, "#101c1a", op(.9)) + line(xx+7, 450, xx+40, 480, "#2a2e2c", 4)
    b += horse(1230, 800, 1.2, 1, "#4a2c1c") + horse(1110, 770, 1.15, 1, "#2e2420") + horse(990, 745, 1.1, 1, "#7a4a2a")
    b += steam(1, 1500, 520, 7) + steam(2, 1400, 540, 5)
    # cart
    b += rect(250, 700, 440, 30, "#2a1c14", 6) + rect(240, 610, 460, 26, "#4a3020", 4) + path("M250 610 L260 560 L690 560 L700 610 Z", "#3a281c") 
    b += circ(330, 748, 58, "#14141a") + circ(620, 748, 58, "#14141a") + circ(330, 748, 40, "#2a2a30") + circ(620, 748, 40, "#2a2a30") + circ(330, 748, 6, "#6a5a40") + circ(620, 748, 6, "#6a5a40")
    b += line(690, 640, 870, 680, "#2a1c14", 6)
    b += peasant(560, 612, 1.55, 1, sit=True, coat="#5a5a6a", arm=[(40, 70), (96, 110)], arm2=[(40, 80), (100, 120)])
    b += dmitri(400, 612, 1.55, 1, sit=True, tilt=8, arm=[(20, 70), (40, 110)], arm2=[(-4, 80), (20, 124)])
    b += rect(250, 560, 12, 60, "#2a1c14") + rect(250, 556, 12, 8, "#2a1c14")
    b += circ(262, 520, 18, "#ffd890") + rect(256, 528, 12, 30, "#2a1c14") + glow(262, 520, 260, "#ffc873", .5)
    for i in range(8): b += line(150-i*40, 700+i*12, 70-i*40, 706+i*12, "#e8eef6", 2, op(".25"))
    b += rain(8, 120, .35)
    return b

# 6 ------------------------------------------------ the money from the amulet
def amulet_money():
    b = wall("#34423a", "#2a362e", "#2a1c16", 600)
    b += rect(1180, 80, 300, 360, "#2a1c14", 4) + rect(1196, 96, 268, 328, "#3a4a5a") + path("M1196 330 Q1330 220 1464 330 L1464 424 L1196 424 Z", "#2c3a3a")
    b += prosecutor(1140, 690, 1.8, -1, sit=True, seat="#3a2a20", arm=[(-30, 70), (-80, 128)])
    b += table(900, 600, 1180, 210, "#2c5a3c")
    # the notes laid out on the cloth, a worn rag sack and a string
    cols = ["#b8603c", "#6a8a5a", "#7a6ab0", "#c8a048", "#c85a6a"]
    for i in range(14):
        b += notes(560 + (i % 7) * 100 + (i // 7) * 24, 590 + (i // 7) * 50, 150, 64, cols[i % 5], (i * 7) % 24 - 10)
    for i in range(5): b += notes(1180 + i*8, 600 - i*8, 140, 60, cols[(i + 2) % 5], 4 - i*3)
    b += path("M280 600 C260 560 340 540 420 560 C470 580 480 620 440 640 C380 660 300 660 280 600 Z", "#c9bfa6") + path("M300 580 C340 560 400 570 440 600", "none", "#8a806a", 3) + path("M410 560 C420 520 470 520 480 560", "none", "#6a5a3c", 4)
    b += path("M440 600 C500 590 540 600 560 620", "none", "#6a5a3c", 3)
    b += candle(220, 600, 1.4) + candle(1480, 590, 1.1)
    # the investigators across the table
    # Mitya, large, hand to his breast
    b += dmitri(250, 900, 2.5, 1, arm=[(-10, 70), (30, 20)], arm2=[(10, 70), (60, 150)], tilt=4)
    b += glow(760, 520, 520, "#ffc873", .22)
    return b

# 7 ------------------------------------------------ the dream of the babe
def baby_dream():
    b = vgrad(0, 0, W, 520, "#a9acb0", "#c8c6bc", "#dcd6c4")
    b += ell(900, 200, 260, 50, "#b8b8b6", op(.6)) + ell(250, 120, 300, 40, "#b0b0b2", op(.6))
    b += hill(470, "#8a867a", 6, 12) + rect(0, 500, W, 400, "#8a8474") + vgrad(0, 500, W, 400, "#9a9484", "#5a5648")
    b += path("M0 900 C300 760 700 700 1000 640 C1200 610 1400 590 1600 580 L1600 640 C1400 650 1200 690 1000 740 C700 800 400 860 200 900 Z", "#6a6254")
    for xx in range(0, W, 90): b += path(f"M{xx} 560 q10 -22 24 0", "none", "#c8c6bc", 3, op(.5))
    b += ell(500, 880, 260, 20, "#d8d6cc", op(.5)) + ell(1300, 840, 200, 14, "#d8d6cc", op(.5))
    # burnt-out huts
    for i, (xx, base, s) in enumerate(((220, 560, .9), (420, 540, .75), (900, 520, .55), (1090, 510, .5), (1500, 525, .6), (700, 512, .45))):
        hh = 120 * s
        b += g(path("M-120 0 L-120 -110 L-60 -150 L0 -110 L0 0 Z", "#2a2420") + rect(130, -90, 20, 90, "#1c1816") + path("M-10 0 L-10 -80 L40 -100 L100 -70 L120 0 Z", "#322a24") + rect(-100, -70, 24, 30, "#14110e") + line(-120, -110, -60, -150, "#4a3c30", 6) + rect(60, -150, 26, 60, "#1c1816") + path("M60 -150 L86 -150 L74 -180 Z", "#1c1816"), xx, base, s)
    b += "".join(path(f"M{xx} {yy} q6 -50 -4 -90 q20 30 10 90", "none", "#4a4640", 5, op(.5)) for xx, yy in ((260, 450), (760, 480), (1100, 478)))
    # the cart with the driver and Mitya, far left foreground
    b += rect(80, 790, 420, 24, "#3a281c", 5) + circ(150, 836, 50, "#1a1612") + circ(430, 836, 50, "#1a1612") + circ(150, 836, 34, "#4a4034") + circ(430, 836, 34, "#4a4034")
    b += horse(790, 850, 1.3, 1, "#5a3a28") + line(500, 800, 650, 790, "#2a1c14", 6)
    b += peasant(330, 790, 1.5, 1, sit=True, coat="#6a6050", arm=[(30, 70), (80, 108)], arm2=[(30, 76), (82, 114)])
    b += dmitri(190, 790, 1.5, 1, sit=True, coat="#33343c", arm=[(30, 60), (60, 90)], arm2=[(20, 70), (50, 110)])
    # the women by the road, thin, in dark kerchiefs; the one with the babe
    b += peasant_woman(1130, 760, 1.6, -1, dress="#4a3a34", arm=[(-30, 60), (-50, 94)], arm2=[(-20, 70), (-44, 100)])
    b += ell(1092, 664, 30, 20, "#d8c8b0") + circ(1086, 642, 14, SKIN) + line(1076, 660, 1056, 640, SKIN, 6) + line(1098, 660, 1118, 640, SKIN, 6)
    b += peasant_woman(1290, 740, 1.5, -1, dress="#5a4a40", arm=[(10, 60), (20, 100)]) + peasant_woman(1400, 730, 1.4, -1, dress="#3a3a40")
    b += peasant_woman(1500, 745, 1.5, -1, dress="#6a5448", arm=[(14, 70), (4, 110)])
    b += rect(0, 0, W, H, "#e0dccc", 0, op(".06"))
    return b

# 8 ------------------------------------------------ the snowy market square, early November
def snowy_square():
    b = vgrad(0, 0, W, 520, "#b8bfc8", "#d8dad8", "#e8e4da")
    b += ell(1100, 140, 400, 60, "#c8ccd0", op(.7)) + ell(300, 100, 340, 50, "#c0c6cc", op(.7))
    # cathedral in the distance, left
    b += rect(90, 250, 300, 220, "#e8e4d6") + rect(60, 450, 360, 20, "#c8c2b0") + dome(240, 250, 80, "#4a6a9a") + dome(130, 264, 36, "#4a6a9a") + dome(350, 264, 36, "#4a6a9a")
    for xx in (130, 200, 270, 340): b += rect(xx-14, 310, 28, 100, "#5a6a80", 14)
    b += rect(150, 400, 180, 10, "#bfb8a4")
    # shops: row of low wooden buildings, the Plotnikov shop, and the clean little house of Krasotkina
    b += planks(520, 330, 600, 150, "#9a7a58", step=18) + path("M500 335 L620 280 L1020 280 L1140 335 Z", "#5a6a62") + rect(560, 400, 120, 80, "#3a2a22") + rect(720, 380, 200, 70, "#e8e2d0") + rect(950, 380, 130, 90, "#6a4a32")
    b += rect(540, 300, 560, 30, "#e8e2d0", 0, op(.7)) + rect(740, 390, 160, 50, "#b8a078", 4)
    b += house(1380, 480, .85, "#e8dfc8", "#5a6a62", True) + rect(1190, 480, 24, 6, "#6a5a40") + "".join(rect(1190+k*28, 440, 6, 44, "#8a7a60") for k in range(8)) + rect(1190, 440, 220, 6, "#8a7a60")
    # frozen square
    b += rect(0, 470, W, 430, "#bdbab0") + vgrad(0, 470, W, 430, "#cfcdc2", "#a29e92")
    r = R(4)
    for _ in range(30): b += ell(r.uniform(0, W), r.uniform(500, 880), r.uniform(60, 190), r.uniform(5, 14), "#e8e8e4", op(f"{r.uniform(.3,.7):.2f}"))
    b += ell(900, 640, 160, 16, "#8aa0b8", op(.6)) + ell(620, 760, 110, 10, "#8aa0b8", op(.5))
    # bare trees, stalls with a sledge
    b += tree(1110, 520, 190, "#2a2018", ("#8a8a84", "#9a9a94", "#7a7a76"), 3) + tree(470, 510, 150, "#2a2018", ("#8a8a84", "#9a9a94", "#7a7a76"), 5)
    b += g(rect(-60, -50, 120, 44, "#4a3020", 5) + rect(-70, -10, 140, 6, "#2a1c14") + path("M-76 -4 Q-96 -12 -86 -26", "none", "#2a1c14", 5) + path("M76 -4 Q96 -12 86 -26", "none", "#2a1c14", 5), 780, 560, 1.0)
    b += horse(950, 580, .55, -1, "#4a3022") + peasant(690, 590, 1.0, 1, coat="#6a5a46") + peasant_woman(1050, 596, .95, -1, dress="#5a4a58")
    b += lady(1280, 600, 1.0, -1, dress="#4a4a5a")
    # the schoolboys, big in the foreground
    b += schoolboy(300, 780, 1.9, 1, coat="#5a6a7a") + schoolboy(420, 810, 2.0, 1, coat="#6a6a70", hair="#4a3a2c") + kolya(560, 830, 2.1, 1, arm=[(10, 70), (30, 100)])
    b += rect(250, 700, 54, 70, "#4a3020", 4, op(.0))
    b += schoolboy(1200, 800, 1.9, -1, coat="#6a5a5a", hair="#8a6a40") + schoolboy(1330, 830, 2.0, -1, coat="#4a5a6a")
    # blown snow
    r = R(9)
    for _ in range(90):
        x, y = r.uniform(0, W), r.uniform(200, 880); l = r.uniform(30, 120)
        b += line(x, y, x - l, y + l * .12, "#f4f4f0", 2, op(f"{r.uniform(.25,.6):.2f}"))
    return b

ITEMS = [
 dict(name="k06_mokroe_feast", fn=mokroe_feast, part="8.VIII", para=1, alt="A feast in the inn at Mokroe: Grushenka raises a glass, Mitya beside her, Kalganov, old Maximov, two Poles and a chorus of peasant girls.",
      focus=[[0.5, 0.55], [0.35, 0.35], [0.55, 0.62]], fx="flicker", fig=dict(caption="The feast at Mokroe", caption_ru="Пир в Мокром"), art_part=False),
 dict(name="k06_mokroe_inn_night", fn=mokroe_inn_night, part="9.I", para=1, alt="The Mokroe inn on a rainy night: lit windows, a steaming troika in the yard, the innkeeper with a lantern on the porch and Mitya below.",
      focus=[[0.5, 0.5], [0.45, 0.75], [0.7, 0.8]], fx="rain", fig=None, art_part=True),
 dict(name="k06_garden_lit_window", fn=garden_lit_window, part="9.II", para=4, alt="The dark garden at night: the open wicket in the fence, the one lit window of the house, the lodge with a candle and a brass pestle on the path.",
      focus=[[0.5, 0.55], [0.78, 0.28], [0.15, 0.45]], fx=None, fig=dict(caption="The lit window in the garden", caption_ru="Освещённое окно в саду"), art_part=False),
 dict(name="k06_interrogation", fn=interrogation, part="9.IV", para=17, alt="Night interrogation in a room at Mokroe: the prosecutor, the examining magistrate and the police chief behind a green table with candles, Mitya on a chair.",
      focus=[[0.5, 0.6], [0.7, 0.62], [0.3, 0.55]], fx="flicker", fig=dict(caption="The interrogation", caption_ru="Допрос"), art_part=False),
 dict(name="k06_night_troika", fn=night_troika, part="9.V", para=96, alt="A troika racing along a dark steppe road at night, a lantern on the cart, the driver and Mitya, who sits with his head bowed.",
      focus=[[0.5, 0.65], [0.3, 0.7], [0.7, 0.62]], fx="rain", fig=dict(caption="The troika in the night", caption_ru="Тройка в ночи"), art_part=False),
 dict(name="k06_amulet_money", fn=amulet_money, part="9.VII", para=37, alt="Mitya stands with a hand on his breast beside a green table where banknotes and a worn rag amulet lie by a candle, the prosecutor opposite.",
      focus=[[0.5, 0.6], [0.2, 0.5], [0.55, 0.68]], fx="flicker", fig=None, art_part=False),
 dict(name="k06_baby_dream", fn=baby_dream, part="9.VIII", para=47, alt="Mitya's dream: a cart on a bleak road past burnt-out huts and thin women, one of whom holds a crying baby with bare arms.",
      focus=[[0.5, 0.6], [0.72, 0.82], [0.14, 0.9]], fx=None, fig=dict(caption="The dream of the babe", caption_ru="Сон про дитё"), art_part=False),
 dict(name="k06_snowy_square", fn=snowy_square, part="10.I", para=1, alt="The market square of the town in early November, frozen and swept by dry snow, the Plotnikov shop, a church and a group of schoolboys in the foreground.",
      focus=[[0.5, 0.5], [0.3, 0.85], [0.8, 0.85]], fx="snow", fig=None, art_part=True),
]
if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_k06.json", "w"), ensure_ascii=False, indent=1)

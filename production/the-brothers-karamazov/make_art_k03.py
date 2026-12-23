#!/usr/bin/env python3
"""The Brothers Karamazov, segment 03 (4.IV-5.V): nine illustrations."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

def icon_corner(x, y, s=1.0):
    b = rect(-50, -90, 100, 130, "#3a2414", 4) + rect(-40, -80, 80, 110, "#b8892f") + ell(0, -40, 22, 28, "#e0c090") + path("M-26 30 Q0 -30 26 30 Z", "#6a3a2a")
    b += circ(0, -64, 12, "#e8c8a0") + circ(0, -64, 20, "none", 'stroke="#ffe08a" stroke-width="3"')
    b += rect(-60, 46, 120, 8, "#4a2c18") + line(0, 54, 0, 100, "#4a2c18", 3) + path("M-12 100 L12 100 L8 124 L-8 124 Z", "#a8281c") + ell(0, 100, 12, 5, "#d8483a")
    return glow(x, y + 100 * s, 150 * s, "#ff6a40", .5) + g(b, x, y, s)

def brick(x, y, w, h, col="#6a6258", line_="#3a352e", seed=2):
    b = rect(x, y, w, h, col)
    r = R(seed)
    for j in range(int(h // 50) + 1):
        b += line(x, y + j * 50, x + w, y + j * 50, line_, 3, op(.6))
        off = 60 if j % 2 else 0
        for i in range(int(w // 120) + 1):
            xx = x + off + i * 120
            if xx < x + w: b += line(xx, y + j * 50, xx, y + j * 50 + 50, line_, 3, op(.6))
    for _ in range(14):
        b += rect(x + r.uniform(0, w - 100), y + r.uniform(0, h - 40), r.uniform(60, 120), 40, r.choice(["#00000018", "#ffffff10"]))
    return b

def fence(y, x0=0, x1=W, col="#6a5238", hgt=130, seed=1):
    b = ""
    for xx in range(x0, x1, 38):
        b += rect(xx, y - hgt + (xx % 3) * 4, 30, hgt, col, 0, op(1)) + path(f"M{xx} {y-hgt+(xx%3)*4} L{xx+15} {y-hgt-14+(xx%3)*4} L{xx+30} {y-hgt+(xx%3)*4} Z", col)
    b += rect(x0, y - hgt * .72, x1 - x0, 12, "#4a3826") + rect(x0, y - hgt * .28, x1 - x0, 12, "#4a3826")
    return b

def town_roofs(y, seed, cols=("#8a7a62", "#9a8a70", "#7a6c58")):
    r = R(seed); b = ""
    x = -40
    while x < W:
        w_ = r.uniform(120, 220); h_ = r.uniform(70, 130)
        b += rect(x, y - h_, w_, h_, r.choice(cols)) + path(f"M{x-10} {y-h_} L{x+w_/2} {y-h_-r.uniform(36, 60)} L{x+w_+10} {y-h_} Z", r.choice(["#5a4a3c", "#6a3a30", "#3f5a4a"]))
        b += rect(x + w_ * .3, y - h_ * .6, 22, 30, "#4a4450")
        x += w_ + r.uniform(-10, 30)
    return b

def robe_christ(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, coat="#efe6d0", trousers="#efe6d0", hair="#5a3a24", style="long", beard=("#5a3a24", 42), shirt="#efe6d0", **k)

def cardinal(x, y, s=1.0, flip=1, arm=None, arm2=None):
    b = man(0, 0, 1, 1, coat="#a02424", trousers="#8a1c1c", hair="#c9c4b8", style="bald", shirt="#f0e6d0", arm=arm, arm2=arm2, tall=.97)
    b += path("M-14 -318 C-8 -344 24 -344 30 -318 C18 -322 2 -322 -14 -318 Z", "#8a1818")
    b += path("M-6 -268 C-10 -240 -6 -170 -2 -140 L24 -140 C26 -180 24 -240 22 -268 Z", "#7a1414", None, 0, op(.5))
    return g(b, x, y, s, flip)

# 1 ------------------------------------------------ the Khokhlakov house
def khokhlakov_house():
    b = vgrad(0, 0, W, 560, "#9bc0dc", "#cfe0e8", "#efe8d2")
    b += hill(470, "#9fb59a", 3, 20) + town_roofs(520, 9)
    b += tree(110, 600, 400, seed=4) + tree(1500, 610, 440, seed=6)
    b += rect(0, 560, W, 340, "#9a8a68") + vgrad(0, 600, W, 300, "#a8987a", "#6a5c44")
    b += tufts(3, 620, 880, 26, "#7a8a56")
    # the house: stone, two storeys, white cornice, green iron roof
    hx = 460
    b += rect(hx, 170, 700, 410, "#e0d2b2") + rect(hx - 20, 150, 740, 30, "#f3ead4") + path(f"M{hx-40} 150 L{hx+350} 70 L{hx+740} 150 Z", "#4c6f50")
    b += rect(hx, 400, 700, 14, "#f3ead4") + rect(hx, 570, 700, 22, "#bfb190")
    for j, yy in enumerate((220, 450)):
        for i in range(5):
            xx = hx + 50 + i * 130
            lit = (i + j) % 2 == 0 and j == 0
            b += rect(xx - 6, yy - 8, 72, 100, "#f3ead4") + rect(xx, yy, 60, 86, "#ffd98a" if lit else "#4f5a6a") + line(xx + 30, yy, xx + 30, yy + 86, "#f3ead4", 4) + line(xx, yy + 40, xx + 60, yy + 40, "#f3ead4", 4)
    b += rect(hx + 300, 450, 100, 120, "#4a3024") + rect(hx + 286, 436, 128, 18, "#f3ead4") + rect(hx + 270, 570, 160, 18, "#d0c4a4") + rect(hx + 250, 590, 200, 14, "#bfb190")
    for xx in (hx + 262, hx + 420): b += rect(xx, 440, 18, 132, "#f3ead4")
    b += glow(hx + 90, 260, 140, "#ffd98a", .35)
    # a lady in the lit window (Madame Khokhlakov), small
    b += g(woman(0, 0, 1, 1, "#b9a3d0", FAIR, "bun"), hx + 94, 306, .3)
    # the front fence and gate
    b += fence(700, 0, 380, "#7a6244", 120) + fence(700, 1240, W, "#7a6244", 120)
    b += rect(380, 560, 14, 150, "#5a4630") + rect(1226, 560, 14, 150, "#5a4630") + path("M380 700 L1240 700", "none", "#7a6a50", 6)
    # the path to the gate and Alyosha walking, small
    b += path("M700 900 L760 700 L1060 700 L1160 900 Z", "#b6a684", None, 0, op(.6))
    b += alyosha(860, 830, .85, 1, arm=[(10, 62), (14, 112)])
    b += ell(940, 836, 70, 10, "#00000030")
    return b

# 2 ------------------------------------------------ the drawing room: the laceration
def drawing_room():
    b = wall("#8f7a6a", "#82706a", "#4a3226", 640)
    b += window(1000, 130, 300, 360, ("#bdd0dc", "#e7e4d2"), rain=False, curtain="#6a3a4a", garden=True)
    b += frame(180, 150, 230, 160, "#5a6a58") + frame(470, 170, 130, 170, "#6a5a4a")
    b += rug(760, 800, 560, "#6a2a34")
    # sofa
    b += rect(140, 440, 360, 160, "#7a3a44", 18) + rect(120, 520, 400, 90, "#8a4650", 14) + rect(120, 600, 18, 40, "#2a1810") + rect(502, 600, 18, 40, "#2a1810")
    b += khokhlakova(330, 632, 1.75, 1, sit=True, dress="#c4aedc", arm=[(30, 58), (60, 88)])
    b += rect(140, 590, 360, 40, "#7a3a44", 12)
    b += table(1130, 600, 220, 140, "#8a4650")
    b += cup(1090, 596, 1.1) + cup(1170, 600, 1.1)
    # Katerina, tall, in dark green, turning to Alyosha; Ivan with his hat by the door
    b += katerina(790, 800, 2.15, -1, dress="#2a4a3c", arm=[(16, 70), (40, 100)], arm2=[(-12, 58), (-6, 110)])
    b += ivan(1010, 800, 2.0, -1, arm=[(10, 62), (-8, 112)])
    b += alyosha(540, 805, 1.95, 1, arm=[(10, 60), (14, 112)])
    b += ell(560, 806, 60, 10, "#00000030") + ell(1030, 806, 60, 10, "#00000030") + ell(810, 806, 70, 10, "#00000030")
    return b

# 3 ------------------------------------------------ Snegiryov's cottage
def cottage():
    b = rect(0, 0, W, 660, "#a58e68") + "".join(rect(x, 0, 5, 660, "#8a7452", 0, op(.7)) for x in range(0, W, 120))
    b += "".join(line(0, y, W, y, "#8a7452", 4, op(.5)) for y in range(60, 660, 110))
    b += vgrad(0, 640, W, 260, "#5a4028", "#2a1a10")
    b += "".join(line(100 + x * .9, 640, x, 900, "#00000040", 3) for x in range(-100, 1800, 160))
    # the great Russian stove on the left
    b += rect(0, 220, 430, 440, "#d8cdb6") + rect(0, 200, 450, 28, "#b8a98a") + path("M60 660 Q60 520 200 520 Q340 520 340 660 Z", "#2a1a12") + glow(200, 620, 150, "#ff9a40", .35)
    b += rect(30, 150, 380, 56, "#5a4630") + g(rect(0, 0, 70, 120, "#cfc4a8") + rect(10, 10, 50, 100, "#5a4630", 0, op(.3)), 100, 100, 1)  # the sleeping-shelf
    # the clothes-line across the room with rags
    b += path("M440 190 Q860 250 1300 170", "none", "#3a2a1c", 3)
    for xx, cc in ((560, "#c9bfae"), (700, "#7a8aa0"), (880, "#d8cfb8"), (1050, "#8a6a5a")):
        yy = 190 + 62 * math.sin((xx - 440) / 860 * math.pi) * .9
        b += path(f"M{xx} {yy:.0f} l70 6 l-6 130 l-60 -8 Z", cc)
    # window with weak daylight
    b += window(1160, 250, 260, 240, ("#b7c3c7", "#dcd8c0"), rain=False, curtain=None, garden=False)
    # table with plain pots, a bench
    b += rect(740, 560, 380, 20, "#6a4a2c") + rect(760, 580, 18, 90, "#4a301c") + rect(1080, 580, 18, 90, "#4a301c")
    b += plate(900, 556, "#c8a060", 1.0) + cup(1010, 556, 1.1)
    # Ilyusha on his bed in the corner under a coat; mother in a chair by the stove
    b += rect(480, 470, 230, 28, "#3a281a", 4) + rect(490, 498, 14, 150, "#3a281a") + rect(690, 498, 14, 150, "#3a281a")
    b += path("M500 470 L690 470 L700 430 L510 420 Z", "#8a6a4a") + ilyusha(600, 470, 1.15, -1, sit=True) if False else ""
    b += ell(580, 444, 80, 22, "#8a6a5a") + ell(660, 428, 28, 24, SKIN) + path("M640 420 C648 398 684 402 688 428 C672 418 656 416 640 420 Z", "#7a5a3a") + circ(670, 428, 3, INK)
    # the captain, ragged and bowing, hand to chest; Alyosha at the door
    b += snegiryov(830, 790, 2.1, 1, arm=[(14, 64), (6, 98)], arm2=[(-8, 60), (14, 100)])
    b += alyosha(1280, 800, 2.0, -1, arm=[(10, 60), (14, 112)])
    b += child(1420, 800, 2.0, -1, col="#7a6a5a", hair="#4a3426") if False else ""
    b += g(woman(0, 0, 1, 1, "#6a5a6a", "#3a2a22", "scarf"), 380, 760, 1.55) if False else ""
    b += woman(1420, 800, 1.7, -1, dress="#5a4a58", hair="#3a2a22", style="scarf", sit=False) 
    b += ell(850, 794, 70, 10, "#00000030") + ell(1300, 804, 70, 10, "#00000030")
    return b

# 4 ------------------------------------------------ "fresh air": by the fence, the stone, the notes
def fresh_air():
    b = vgrad(0, 0, W, 520, "#8aa6bc", "#d6dccc", "#f0d8a8")
    b += glow(1300, 420, 460, "#ffe2a0", .55) + hill(430, "#8ea286", 5, 20) + town_roofs(520, 4, ("#9a8a70", "#8a7a64", "#a89878"))
    b += rect(0, 520, W, 380, "#b4a47c") + vgrad(0, 540, W, 360, "#c2b088", "#7a6a48")
    b += tufts(8, 560, 880, 36, "#7a8a50")
    # the wide old fence, with the pole
    b += fence(640, 0, 1000, "#6a5238", 150) + fence(640, 1180, W, "#6a5238", 150)
    b += tree(1090, 640, 420, seed=11)
    b += path("M1010 640 L1170 640", "none", "#2a1a10", 4)
    # the big stone by the fence, where he sat with the boys
    b += ell(260, 770, 130, 60, "#7e7a72") + ell(250, 740, 110, 56, "#9a968c") + ell(228, 724, 52, 22, "#b4b0a4", op(.7))
    b += ell(260, 826, 130, 14, "#00000030")
    # banknotes on the sand: two crumpled rainbow-coloured sheets
    b += path("M760 820 l44 -8 l8 32 l-44 8 Z", "#c8a8c0") + path("M800 838 l40 -4 l6 28 l-40 6 Z", "#b0c8d8") + path("M840 812 l38 6 l-6 26 l-36 -6 Z", "#d8a0a0")
    # Snegiryov in a ragged coat, hat in hand; Alyosha beside him
    b += snegiryov(1030, 810, 2.15, -1, arm=[(10, 66), (-10, 112)], arm2=[(-10, 64), (-30, 100)])
    b += alyosha(560, 810, 2.05, 1, arm=[(10, 60), (14, 112)])
    b += ell(1050, 814, 70, 10, "#00000030") + ell(580, 816, 70, 10, "#00000030")
    # a far little house, smoke from the chimney
    b += house(1420, 560, .55, "#cdbd9a", "#5a4a3a")
    return b

# 5 ------------------------------------------------ the tavern "Metropolis" (opener of Book V)
def tavern():
    b = wall("#6e5038", "#5e432e", "#3a2418", 650)
    b += rect(0, 90, W, 18, "#3a2414")
    # window: dusk over the town square and the cathedral
    wx, wy = 330, 150
    b += window(wx, wy, 440, 340, ("#e0a070", "#b0788a", "#4a4a7a"), rain=False, curtain="#7a2a2a", garden=False)
    b += rect(wx + 20, wy + 220, 400, 110, "#5a4a52") + path(f"M{wx+80} {wy+240} L{wx+80} {wy+170} L{wx+120} {wy+130} L{wx+160} {wy+170} L{wx+160} {wy+240} Z", "#3a3040") + circ(wx + 120, wy + 112, 14, "#d8b050") + rect(wx + 112, wy + 118, 16, 16, "#3a3040")
    b += rect(wx + 240, wy + 200, 120, 130, "#443a48") + circ(wx + 300, wy + 190, 26, "#443a48")
    # the screen (shirmy) the brothers sit behind
    for i in range(3):
        b += rect(860 + i * 150, 250, 140, 400, "#3e3a54" if i % 2 == 0 else "#4a4666", 0) + rect(868 + i * 150, 262, 124, 376, "#00000018") + path(f"M{890+i*150} 320 q40 -50 80 0 q-40 50 -80 0 Z", "#c9a860", None, 0, op(.55))
    b += icon_corner(1500, 230, 1.35)
    b += glow(1000, 140, 380, "#ffd080", .45)
    # a hanging lamp
    b += line(1000, 0, 1000, 90, "#1a120c", 4) + path("M960 130 L1040 130 L1020 92 L980 92 Z", "#a8402c")
    # the brothers at a table by the window
    b += ivan(520, 800, 1.95, 1, sit=True, seat="#5a3a22", arm=[(30, 70), (86, 100)])
    b += alyosha(1080, 800, 1.95, -1, sit=True, seat="#5a3a22", arm=[(24, 66), (-40, 92)])
    b += table(800, 590, 420, 200, "#e8dfc8")
    b += cup(700, 588, 1.3) + cup(900, 590, 1.3) + plate(800, 592, "#a8602c", .9)
    # waiter in white with a tray, a barrel-organ in the corner
    b += servant(1420, 800, 1.9, -1, apron=True, coat="#eae6dc", arm=[(18, 60), (-30, 70)])
    b += rect(70, 590, 200, 140, "#5a3a22", 6) + rect(90, 610, 160, 60, "#b8892f") + circ(240, 710, 26, "#2a1a10") + rect(100, 730, 14, 80, "#3a2414") + rect(224, 730, 14, 80, "#3a2414")
    b += ell(540, 806, 70, 10, "#00000030") + ell(1060, 806, 70, 10, "#00000030")
    return b

# 6 ------------------------------------------------ the garden: the arbour, the guitar
def arbour_garden():
    b = vgrad(0, 0, W, 560, "#46506e", "#a8707a", "#f0b878")
    b += glow(500, 520, 520, "#ffcc88", .5) + hill(470, "#3a4a50", 6, 22)
    b += rect(0, 540, W, 360, "#4a5a3a") + vgrad(0, 540, W, 360, "#56683f", "#2a3a24")
    b += tufts(2, 560, 890, 70, "#6a7e48")
    b += tree(1380, 680, 560, seed=13) + tree(110, 640, 480, seed=15) + tree(1160, 600, 330, seed=17)
    # the neighbour's house with warm lit windows, far
    b += rect(560, 330, 420, 250, "#8a7a62") + path("M540 332 L770 250 L1000 332 Z", "#4a3a3a")
    for xx in (600, 700, 800, 900):
        b += rect(xx, 400, 50, 70, "#ffc873") + line(xx + 25, 400, xx + 25, 470, "#8a7a62", 3)
    b += glow(700, 440, 220, "#ffc873", .4)
    # the plank fence in front, partly
    b += fence(900, 0, 520, "#4a3a28", 200) 
    # the arbour on the left: posts, rails, a little roof, a bench, Alyosha half-hidden
    ax = 150
    b += rect(ax, 380, 440, 18, "#5a4630") + path(f"M{ax-30} 380 L{ax+220} 290 L{ax+470} 380 Z", "#4a3a2c")
    for xx in (ax + 6, ax + 410): b += rect(xx, 396, 22, 330, "#4a3a28")
    b += rect(ax + 20, 600, 400, 14, "#5a4630") + rect(ax + 20, 520, 400, 12, "#5a4630")
    b += alyosha(ax + 230, 700, 1.1, 1, sit=False, arm=[(8, 64), (12, 110)])
    b += rect(ax, 640, 440, 22, "#3a2c1c", 0, op(.0))
    b += rect(ax + 6, 600, 22, 130, "#4a3a28") + rect(ax + 412, 600, 22, 130, "#4a3a28")
    # the guitar player, the girl with him, on a bench, middle distance
    b += rect(930, 700, 300, 18, "#6a4a2c") + rect(950, 718, 14, 70, "#3a281a") + rect(1200, 718, 14, 70, "#3a281a")
    b += smerdyakov(1020, 706, 1.35, -1, sit=False, coat="#3a3a48", arm=[(20, 70), (40, 100)]) if False else ""
    b += smerdyakov(1050, 800, 1.5, 1, sit=True, seat="#6a4a2c", arm=[(24, 66), (70, 90)], arm2=[(10, 70), (60, 100)])
    b += woman(1230, 800, 1.5, -1, dress="#8a6a8a", hair="#4a3426", style="bun", sit=True, seat="#6a4a2c", arm=[(14, 60), (30, 100)])
    # the guitar
    b += g(ell(0, 0, 30, 24, "#a8602c") + rect(18, -6, 60, 8, "#3a2414") + circ(0, 0, 8, "#2a1810"), 1130, 640, 1.3, 1, 'transform-origin="0 0"')
    b += ell(1080, 806, 90, 10, "#00000030")
    return b

# 7 ------------------------------------------------ two brothers over the table
def brothers_table():
    b = wall("#6a4a36", "#5a3e2c", "#3a2418", 660)
    b += window(560, 120, 480, 360, ("#4e4a72", "#a8787e", "#e0a878"), rain=False, curtain="#7a2a2a", garden=False)
    b += rect(580, 380, 440, 100, "#3a3248") + path("M650 380 L650 320 L690 280 L730 320 L730 380 Z", "#2a2438")
    b += icon_corner(1420, 190, 1.5) + glow(1100, 380, 520, "#ffd080", .5)
    b += lamp(1300, 560, .9, "#a8402c") if False else ""
    b += ivan(430, 830, 2.5, 1, sit=True, seat="#5a3a22", arm=[(30, 70), (120, 100)], arm2=[(14, 70), (74, 110)])
    b += alyosha(1180, 830, 2.5, -1, sit=True, seat="#5a3a22", arm=[(24, 66), (-50, 96)])
    b += table(800, 640, 560, 220, "#e8dfc8")
    b += cup(660, 636, 1.7) + cup(930, 640, 1.7) + plate(800, 644, "#c08a40", 1.1)
    b += candle(860, 640, 1.1)
    return b

# 8 ------------------------------------------------ Seville: the Christ in the square
def seville():
    b = vgrad(0, 0, W, 520, "#e2a064", "#f3cf8a", "#f8e6b8")
    b += glow(1250, 300, 520, "#fff0b8", .6)
    # smoke of a far pyre on the right horizon, tiny crowd
    r = R(5)
    for i in range(10):
        b += ell(1470 + r.uniform(-30, 40) + i * 8, 330 - i * 26, 36 + i * 8, 22 + i * 4, "#7a6a60", op(f"{.5 - i*.04:.2f}"))
    b += path("M1420 470 L1500 470 L1480 420 L1440 420 Z", "#a8442c") + glow(1460, 430, 90, "#ff8a40", .5)
    # the cathedral: great stone facade with a rose window, towers
    cx = 640
    b += rect(cx - 330, 110, 660, 500, "#c8ad84") + rect(cx - 400, 220, 120, 390, "#b9a078") + rect(cx + 280, 220, 120, 390, "#b9a078")
    for tx in (cx - 340, cx + 320):
        b += path(f"M{tx-10} 220 L{tx+50} 100 L{tx+110} 220 Z", "#8a6a4a") if False else ""
    b += path(f"M{cx-420} 220 L{cx-340} 110 L{cx-260} 220 Z", "#8a6a4a") + path(f"M{cx+260} 220 L{cx+340} 110 L{cx+420} 220 Z", "#8a6a4a")
    b += path(f"M{cx-330} 110 L{cx} 30 L{cx+330} 110 Z", "#a88c64")
    b += circ(cx, 230, 64, "#6a5a4a") + circ(cx, 230, 50, "#5a7aa0") + "".join(line(cx, 230, cx + 50 * math.cos(a * math.pi / 4), 230 + 50 * math.sin(a * math.pi / 4), "#c8ad84", 4) for a in range(8))
    for xx in (cx - 230, cx - 110, cx + 90, cx + 190):
        b += rect(xx - 22, 340, 44, 140, "#6a5a4a") + path(f"M{xx-22} 340 Q{xx} 300 {xx+22} 340 Z", "#6a5a4a")
    b += path(f"M{cx-90} 610 L{cx-90} 440 Q{cx} 360 {cx+90} 440 L{cx+90} 610 Z", "#3a2a22") + path(f"M{cx-70} 610 L{cx-70} 450 Q{cx} 390 {cx+70} 450 L{cx+70} 610 Z", "#6a4a38")
    b += rect(cx - 360, 590, 720, 24, "#a8906a") + rect(cx - 330, 614, 660, 18, "#98805a")
    # houses of the square on the right with balconies; cypresses
    b += rect(1040, 280, 330, 340, "#e0c6a0") + "".join(rect(1070 + i * 100, 330 + j * 120, 54, 80, "#4a3a3a") + rect(1058 + i * 100, 410 + j * 120, 78, 8, "#3a2a22") for i in range(3) for j in range(2))
    for xx, hh in ((1010, 420), (1390, 340), (240, 360)):
        b += ell(xx, 600 - hh / 2, 32, hh / 2, "#2a4430") + rect(xx - 4, 590, 8, 30, "#2a1a10")
    # the stone pavement
    b += rect(0, 620, W, 280, "#c9b48a") + vgrad(0, 620, W, 280, "#d4c096", "#8a7650")
    for j in range(7):
        yy = 640 + j * j * 7
        b += line(0, yy, W, yy, "#8a7650", 2, op(.5))
    # the crowd, kneeling and standing, in dark clothes and colours, on both sides of the Christ
    for i, (xx, yy, sc, fl, col) in enumerate(((200, 770, 1.3, 1, "#6a3a3a"), (330, 790, 1.4, 1, "#3a4a6a"), (470, 780, 1.3, 1, "#5a4a3a"), (1020, 780, 1.3, -1, "#4a3a5a"), (1160, 790, 1.4, -1, "#7a5a3a"), (1300, 774, 1.3, -1, "#3a5a4a"), (90, 800, 1.5, 1, "#4a4a4a"))):
        if i % 2 == 0:
            b += woman(xx, yy, sc, fl, dress=col, hair="#2a1c18", style="scarf", arm=[(10, 60), (14, 100)], arm2=[(10, 56), (20, 90)])
        else:
            b += peasant(xx, yy, sc, fl, coat=col, arm=[(8, 60), (10, 100)])
    # the child in white and the mother near the Christ (the little girl, offered to be raised)
    b += child(800, 816, 1.6, -1, col="#f0eadc", hair="#4a3426")
    # the Christ, in the plain robe, soft light
    b += glow(720, 540, 380, "#fff6d0", .55)
    b += robe_christ(720, 830, 1.75, 1, arm=[(10, 70), (40, 110)], arm2=[(24, 30), (60, 20)])
    # the cardinal in the red robe enters from the left side street, small, far
    b += cardinal(1220, 650, 1.0, -1, arm=[(10, 60), (14, 100)])
    b += ell(720, 834, 70, 10, "#00000030")
    return b

# 9 ------------------------------------------------ the Grand Inquisitor's cell
def inquisitor_cell():
    b = brick(0, 0, W, 660, "#5a5248", "#2e2a26", 3) + vgrad(0, 640, W, 260, "#3c342c", "#161210")
    b += "".join(line(800 + (x - 800) * .5, 640, x, 900, "#000", 3, op(.4)) for x in range(-600, 2300, 150))
    # an arched barred window, a pale far red glow of the pyre far away
    b += path("M1180 420 L1180 220 Q1280 130 1380 220 L1380 420 Z", "#1a1c2a") + glow(1280, 330, 100, "#d0603a", .35)
    b += "".join(line(x, 190, x, 420, "#0a0a0a", 8) for x in (1220, 1280, 1340)) + line(1180, 300, 1380, 300, "#0a0a0a", 8) + rect(1160, 420, 240, 22, "#2a2622")
    # the heavy iron-bound door behind Christ
    b += path("M170 640 L170 280 Q260 190 350 280 L350 640 Z", "#2a1c14") + "".join(rect(170, 330 + i * 110, 180, 14, "#14100c") for i in range(3)) + circ(330, 470, 10, "#8a7a5a")
    # a table with a lamp, a book, an inkwell
    b += table(980, 640, 380, 150, "#3a2a1e") + rect(900, 628, 120, 14, "#8a2a2a") + rect(910, 616, 100, 14, "#d8c8a0")
    b += lamp(1120, 636, 1.0, "#a8402c")
    b += glow(900, 480, 640, "#ffc060", .4)
    # Christ, standing before him, in a plain robe, soft light
    b += glow(1000, 520, 380, "#fffae0", .35)
    b += robe_christ(620, 830, 2.35, 1, arm=[(6, 74), (10, 130)], arm2=[(0, 70), (4, 126)], tilt=0)
    # the old cardinal, standing, finger raised, facing him
    b += cardinal(1260, 830, 2.25, -1, arm=[(-30, 40), (-64, -20)], arm2=[(-8, 64), (6, 114)])
    b += ell(630, 834, 70, 10, "#00000040") + ell(1260, 834, 70, 10, "#00000040")
    return b

ITEMS = [
 dict(name="k03_khokhlakov_house", fn=khokhlakov_house, part="4.IV", para=1, alt="Alyosha walks up to Madame Khokhlakov's handsome two-storey stone house, with its green roof and white cornice, behind a wooden fence.",
      focus=[[.5,.5],[.5,.55],[.55,.9]], fx=None, fig=None, art_part=False),
 dict(name="k03_drawing_room", fn=drawing_room, part="4.V", para=1, alt="In Madame Khokhlakov's drawing room the proud Katerina Ivanovna turns to Alyosha, while Ivan stands ready to go and Madame Khokhlakov sits on the sofa.",
      focus=[[.5,.55],[.5,.6],[.3,.65]], fx=None, fig={"caption": "In the drawing-room", "caption_ru": "В гостиной"}, art_part=False),
 dict(name="k03_snegiryov_cottage", fn=cottage, part="4.VI", para=8, alt="In a poor cottage with a huge stove and rags on a line, the ragged Captain Snegiryov bows to Alyosha at the door, while the sick boy lies in his corner.",
      focus=[[.5,.55],[.52,.7],[.8,.75]], fx=None, fig={"caption": "The captain's cottage", "caption_ru": "В избе штабс-капитана"}, art_part=False),
 dict(name="k03_fresh_air", fn=fresh_air, part="4.VII", para=1, alt="By an old fence in the evening light the captain, hat in hand, stands with Alyosha; two crumpled banknotes lie on the sand near the great stone.",
      focus=[[.5,.6],[.65,.65],[.4,.75]], fx=None, fig={"caption": "In the open air", "caption_ru": "На свежем воздухе"}, art_part=False),
 dict(name="k03_tavern_metropolis", fn=tavern, part="5.I", para=1, alt="In the tavern called the Metropolis, behind a screen by the window, Ivan and Alyosha sit over tea at dusk beneath an icon lamp.",
      focus=[[.5,.5],[.32,.6],[.68,.6]], fx="flicker", fig=None, art_part=True),
 dict(name="k03_arbour_garden", fn=arbour_garden, part="5.II", para=3, alt="At sunset Alyosha waits unseen in a garden arbour while, farther off, Smerdyakov plays the guitar on a bench beside a girl.",
      focus=[[.5,.6],[.2,.7],[.75,.75]], fx=None, fig=None, art_part=False),
 dict(name="k03_brothers_table", fn=brothers_table, part="5.IV", para=1, alt="Ivan and Alyosha face each other across a tavern table by a dusk window, a candle and teacups between them, as Ivan makes his confession.",
      focus=[[.5,.55],[.26,.55],[.74,.55]], fx="flicker", fig={"caption": "Ivan confides in Alyosha", "caption_ru": "Иван исповедуется Алёше"}, art_part=False),
 dict(name="k03_seville_square", fn=seville, part="5.V", para=10, alt="In the hot square of Seville before the cathedral the people kneel round the silent Christ in his plain robe, while a far-off pyre smokes beyond the rooftops.",
      focus=[[.5,.55],[.45,.75],[.8,.65]], fx=None, fig={"caption": "Christ in Seville", "caption_ru": "Христос в Севилье"}, art_part=False),
 dict(name="k03_grand_inquisitor", fn=inquisitor_cell, part="5.V", para=20, alt="In a stone cell lit by a lamp the old Grand Inquisitor in his red robe speaks to the silent Christ, who stands before him in a plain robe.",
      focus=[[.5,.55],[.4,.6],[.75,.6]], fx="flicker", fig={"caption": "The Grand Inquisitor", "caption_ru": "Великий инквизитор"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_k03.json", "w"), ensure_ascii=False, indent=1)

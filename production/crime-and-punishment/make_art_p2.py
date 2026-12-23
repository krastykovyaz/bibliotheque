#!/usr/bin/env python3
"""Part Two of Crime and Punishment: 11 pictures. Run in this folder: writes art/p2_*.svg and art_meta_p2.json."""
import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *


def chair(x, y, s=1.0, col="#4a2e1c", flip=1):
    return g(rect(-40, -90, 80, 14, col, 5) + rect(-38, -76, 10, 76, col) + rect(28, -76, 10, 76, col) + rect(-42, -200, 12, 118, col, 5), x, y, s, flip)

def sofa(x, y, w=380, col="#5a2e34", flip=1):
    return g(rect(-w / 2, -150, w, 120, col, 22) + rect(-w / 2 - 22, -118, 52, 118, col, 18) + rect(w / 2 - 30, -118, 52, 118, col, 18) + rect(-w / 2 + 20, -60, w - 40, 56, "#6e3a40", 14), x, y, 1, flip)

def hat_(x, y, s=1.0, col="#1c1c22"):
    return g(ell(0, 0, 54, 10, col) + rect(-30, -44, 60, 44, col, 6) + rect(-30, -14, 60, 8, "#3a3a44"), x, y, s)

def child_(x, y, s=1.0, flip=1, col="#9a5a4a"):
    return child(x, y, s, flip, col, "#c8a060")

def newspaper(*a, **k): return ""

HAT = "#2a2a2e"

def shawl(x, y, s=1.0, flip=1):
    return g(path("M-28 -246 C-10 -272 24 -272 34 -244 C42 -190 26 -160 22 -126 L0 -118 L-22 -126 C-32 -170 -38 -210 -28 -246 Z", "#3f7a4a"), x, y, s * .9, flip)

def floor_boards(y, col1="#5a3a24", col2="#2a1a12"):
    b = vgrad(0, y, W, H - y, col1, col2)
    for x in range(-600, 2300, 150): b += line(800 + (x - 800) * .5, y, x, H, "#000", 3, op(.25))
    return b

def papered(col, stripe, fy, seed=1):
    r = R(seed)
    b = rect(0, 0, W, fy, col) + "".join(rect(x, 0, 6, fy, stripe, 0, op(.45)) for x in range(20, W, 54))
    for _ in range(26):  # stains and peeling
        b += ell(r.uniform(0, W), r.uniform(0, fy), r.uniform(20, 70), r.uniform(10, 40), "#8a6a2a", op(.18))
    b += rect(0, fy - 24, W, 24, "#3a2a1a")
    return b

def sheet_win(x, y, w, h, sky=("#c8cdd0", "#e6e2d6")):
    b = rect(x - 12, y - 12, w + 24, h + 24, "#3a2a1c", 3) + vgrad(x, y, w, h, *sky)
    b += line(x + w / 2, y, x + w / 2, y + h, "#3a2a1c", 8) + line(x, y + h * .4, x + w, y + h * .4, "#3a2a1c", 7) + rect(x - 20, y + h + 8, w + 40, 14, "#4a3424")
    return b

def desk(x, y, w, h=130, col="#5a3e26"):
    return rect(x, y, w, 16, "#7a5a38") + rect(x + 6, y + 16, w - 12, h, col) + rect(x + 20, y + 30, w * .3, h - 40, "#4a321e", 3)

def papers(x, y, n=3):
    return "".join(rect(x + i * 18, y - 5 - i * 3, 58, 34, "#efe6d2", 2, f'transform="rotate({-6 + i * 5} {x+i*18} {y})"') for i in range(n))

def paper_sheet(x, y, w=70, h=48, rot=0):
    b = rect(0, 0, w, h, "#efe6d2", 2, 'stroke="#b8ac8a" stroke-width="2"') + "".join(line(8, 12 + i * 9, w - 8 - (i % 3) * 8, 12 + i * 9, "#6a5a46", 2, op(.6)) for i in range(4))
    return f'<g transform="translate({x} {y}) rotate({rot})">{b}</g>'

def bottle(x, y, s=1.0, col="#3f5a2e"):
    return g(path("M-12 0 L-12 -60 L-5 -80 L-5 -104 L5 -104 L5 -80 L12 -60 L12 0 Z", col) + rect(-4, -112, 8, 10, "#6a4a2a") + rect(-8, -36, 16, 24, "#d8cfa8", 0, op(.8)), x, y, s)

def bowl(x, y, s=1.0):
    return g(path("M-34 -22 L34 -22 C30 0 14 4 0 4 C-14 4 -30 0 -34 -22 Z", "#f1ece0") + ell(0, -22, 34, 8, "#c88a40") + path("M-14 -34 q-8 -14 0 -26 M2 -34 q-8 -14 0 -26", "none", "#ffffff", 3, op(.5)), x, y, s)

def stairs_flight(x, y, w, h, col="#8a7a5a"):  # simple dark flight going up to the right
    b = ""
    n = 9
    for i in range(n):
        b += rect(x + i * w / n, y - (i + 1) * h / n, w - i * w / n, h / n + 4, col if i % 2 else "#7a6a4c")
    return b

def city_row(y, seed, cols, x0=0, x1=W, h0=170, h1=300, w0=120, w1=210, wincol="#4a4a52"):
    r = R(seed); b = ""; x = x0
    while x < x1:
        w = r.uniform(w0, w1); h = r.uniform(h0, h1); c = r.choice(cols)
        b += rect(x, y - h, w, h, c)
        for i in range(int(w // 38)):
            for j in range(int(h // 54)):
                b += rect(x + 12 + i * 38, y - h + 16 + j * 54, 20, 30, wincol, 0, op(.8))
        b += rect(x - 4, y - h - 8, w + 8, 10, "#00000030")
        x += w
    return b

def lantern_post(x, y, s=1.0, lit=True):
    out = glow(x, y - 330 * s, 300 * s, "#ffcf80", .6) if lit else ""
    return out + g(rect(-5, -330, 10, 330, "#1f2a2a") + rect(-18, -378, 36, 50, "#ffe29a" if lit else "#44505a", 3) + path("M-24 -378 L0 -400 L24 -378 Z", "#1f2a2a") + rect(-14, -8, 28, 12, "#1f2a2a"), x, y, s)

# ---------------------------------------------------------------- the pictures
def p_knock():
    b = papered("#c9a64a", "#b8933c", 650, 4) + floor_boards(650, "#6a4a30", "#2a1a12")
    b += sheet_win(140, 150, 230, 280, ("#aeb8c0", "#d6d0be")) + glow(260, 300, 360, "#e8e0c8", .25)
    b += sofa(500, 665, 420, "#4a3a2c")
    b += g(path("M-120 -96 C-60 -130 60 -130 130 -90 L130 -60 L-120 -60 Z", "#6a6a60"), 500, 665)  # a rumpled coat over the sofa
    b += rodion(470, 722, 1.15, 1, sit=True, arm=[(20, 60), (30, 110)], tilt=-4)
    # the door and the porter's knock: light at the foot, two shadows of feet
    b += rect(1090, 150, 230, 500, "#2a1a14", 4) + rect(1102, 162, 206, 488, "#6a4a30") + rect(1120, 190, 170, 190, "none", 0, 'stroke="#3a2a1c" stroke-width="5"') + rect(1120, 410, 170, 200, "none", 0, 'stroke="#3a2a1c" stroke-width="5"')
    b += circ(1124, 420, 8, GOLD) + rect(1102, 640, 206, 10, "#fff0b8") + glow(1205, 660, 220, "#ffe6a0", .45)
    b += ell(1160, 655, 18, 5, "#2a1a14", op(.8)) + ell(1250, 655, 18, 5, "#2a1a14", op(.8))
    b += rect(740, 520, 230, 18, "#4a3220") + rect(750, 538, 12, 112, "#3a2618") + rect(950, 538, 12, 112, "#3a2618")
    b += bottle(800, 520, .8, "#6a7a8a") + cup(880, 520, .9)
    b += path("M1020 90 q18 -20 26 0 q6 22 -12 28", "none", "#3a2a1c", 4, op(.0))
    return b

def p_police_office():
    b = rect(0, 0, W, 640, "#bcb59a") + rect(0, 0, W, 110, "#a8a186") + rect(0, 560, W, 80, "#8a8468") + floor_boards(640, "#6a5238", "#2a1e14")
    for wx in (160, 560, 1160):
        b += sheet_win(wx, 130, 170, 250, ("#9fb0bc", "#e8e4d4"))
    b += rect(980, 120, 140, 190, "#e8e0c8", 3, 'stroke="#5a4a38" stroke-width="6"') + circ(1050, 215, 44, "#7a6a58")  # a portrait of the Tsar, plain
    b += chair(430, 640, 1.25, "#4a3220", -1) + clerk(430, 640, 1.25, -1, sit=True, coat="#3a3a42", arm=[(30, 70), (60, 112)])
    b += officer(1260, 650, 1.35, -1, arm=[(40, 20), (60, -40)], arm2=[(-12, 50), (-6, 100)])      # Ilya Petrovitch shouting
    b += desk(220, 470, 520, 160) + papers(280, 468) + papers(540, 468, 2)
    b += desk(1020, 470, 420, 160) + papers(1100, 468)
    b += woman(880, 760, 1.25, 1, dress="#17171d", hair="#8a8070", style="bun", wide=1.4, arm=[(20, 50), (40, 90)])  # Luise Ivanovna in mourning
    b += rodion(620, 800, 1.4, 1, arm=[(10, 70), (16, 124)])
    b += glow(800, 300, 600, "#fff3d0", .18)
    return b

def p_neva():
    b = vgrad(0, 0, W, 520, "#7c8fa8", "#e8c8a0", "#f4dcb0") + glow(1150, 470, 520, "#ffe4a8", .55)
    b += rect(0, 400, W, 40, "#c9b896", 0, op(.35))
    # far bank: low houses and the cathedral dome
    b += city_row(520, 11, ["#9a8a7a", "#a89a86", "#8f8470"], 700, W, 70, 150, 90, 150, "#6a5f55")
    b += rect(980, 330, 110, 190, "#b8a98a") + path("M965 330 L1035 190 L1105 330 Z", "#a89a7c") + rect(1005, 200, 60, 100, "#b8a98a") 
    b += ell(1035, 190, 66, 56, "#d8b04a") + rect(1033, 100, 5, 40, "#d8b04a") + rect(1022, 112, 28, 5, "#d8b04a")
    b += circ(865, 440, 34, "#d8b04a") + rect(852, 440, 26, 80, "#b8a98a") + circ(1220, 450, 24, "#d8b04a") + rect(1210, 450, 20, 70, "#b8a98a")
    b += vgrad(0, 520, W, 380, "#9aa8b4", "#4a5a6c")
    r = R(5)
    for i in range(34):
        yy = 540 + i * 10; xx = r.uniform(0, W)
        b += path(f"M{xx:.0f} {yy} q40 -8 80 0", "none", "#f4e2c0", 3, op(f"{r.uniform(.2, .6):.2f}"))
    b += ell(1000, 640, 360, 30, "#ffe4a8", op(.25))
    # the pontoon bridge, with a carriage
    b += rect(260, 560, 560, 26, "#4a3a2c") + "".join(rect(280 + i * 90, 586, 14, 50, "#2a2018") for i in range(6))
    b += horse(520, 560, .34, -1) + rect(560, 502, 80, 38, "#1c1c22", 6) + circ(580, 560, 16, "#1c1c22") + circ(630, 560, 16, "#1c1c22")
    # the embankment
    b += rect(0, 700, W, 200, "#8a8478") + rect(0, 700, W, 18, "#b4ad9e") + "".join(rect(x, 650, 24, 54, "#5a5a60") for x in range(0, W, 120))
    b += rect(0, 646, W, 14, "#4a4a52") + "".join(line(x + 12, 660, x + 12, 700, "#3a3a42", 6) for x in range(0, W, 40))
    b += rodion(380, 810, 1.25, 1, arm=[(26, 40), (50, 20)], arm2=[(10, 70), (20, 116)]) 
    b += g(ell(0, 0, 40, 8, HAT) + rect(-24, -36, 48, 36, HAT, 6), 330, 720, .01) 
    return b

def p_dinner():
    b = papered("#cfb060", "#bd9a46", 640, 6) + floor_boards(640, "#6a4a30", "#2a1a12")
    b += sheet_win(1080, 130, 260, 330, ("#bcc8d0", "#f2ecd8")) + glow(1210, 300, 420, "#fff0c8", .3)
    b += sofa(230, 660, 420, "#3a3a34")
    b += rodion(230, 722, 1.2, 1, sit=True, coat="#9a9a90", arm=[(24, 70), (40, 106)])
    b += chair(1050, 745, 1.3, "#4a2e1c", -1) + razumihin(1060, 745, 1.3, -1, sit=True, arm=[(24, 70), (-30, 112)])
    b += table(780, 480, 420, 200, "#e8e0cc")
    b += bowl(700, 480, 1.0) + plate(810, 484, "#a8502a", 1.0) + bottle(900, 480, .9) + bottle(950, 480, .9, "#5a3a22") + cup(640, 482, 1.0)
    b += nastasya(470, 760, 1.35, 1, arm=[(30, 70), (50, 110)], arm2=[(-4, 60), (10, 110)])
    return b

def p_bedside():
    b = papered("#c7a448", "#b58f3a", 650, 7) + floor_boards(650, "#6a4a30", "#2a1a12")
    b += sheet_win(1180, 150, 220, 290, ("#aebcc4", "#e2ddc8")) + glow(1290, 300, 360, "#fff0c8", .22)
    b += sofa(380, 670, 460, "#4a3a2c")
    b += ell(380, 560, 160, 44, "#8a8a80") + ell(280, 540, 38, 44, "#3a2a22") + ell(240, 556, 52, 30, "#efe9dc", op(.9))  # Raskolnikov lies turned to the wall
    b += chair(700, 745, 1.3, "#4a2e1c")
    b += zosimov(720, 745, 1.3, -1, sit=True, arm=[(20, 70), (-6, 100)])
    b += razumihin(980, 720, 1.55, -1, arm=[(30, 40), (6, 10)], arm2=[(-14, 50), (-10, 106)])
    b += table(1130, 520, 220, 160, "#e8e0cc") + cup(1100, 520) + bottle(1180, 520, .8, "#7a5a3a")
    return b

def p_luzhin():
    b = papered("#bfa05a", "#a9873e", 650, 8) + floor_boards(650, "#5e4430", "#241810")
    b += rect(150, 120, 230, 540, "#2a1a14", 4) + rect(162, 132, 206, 520, "#ffe6b0") + glow(265, 400, 520, "#ffe0a0", .5)  # the open door
    b += luzhin(265, 660, 1.6, 1, arm=[(10, 80), (20, 128)], arm2=[(30, 30), (60, -20)])   # the visitor in the doorway
    b += g(path("M0 0 L-10 -150 L10 -150 Z", "#2a2420") + circ(0, -152, 8, GOLD), 360, 660, .8) if False else ""
    b += sofa(1140, 670, 420, "#4a3a2c") 
    b += rodion(1140, 722, 1.15, -1, sit=True, coat="#9a9a90", arm=[(24, 70), (40, 106)])
    b += chair(780, 745, 1.3, "#4a2e1c", -1)
    b += zosimov(790, 745, 1.3, -1, sit=True, arm=[(20, 70), (-6, 100)])
    b += razumihin(560, 720, 1.6, 1, arm=[(30, 40), (40, 6)], arm2=[(-14, 50), (-10, 106)]) 
    b += sheet_win(820, 130, 200, 260, ("#b4c0c8", "#e8e2cc"))
    return b

def p_crystal_palace():
    b = rect(0, 0, W, 600, "#5e7a6e") + "".join(rect(x, 0, 7, 600, "#6f8d80", 0, op(.7)) for x in range(10, W, 60)) + rect(0, 450, W, 150, "#3a4a42", 0, op(.5)) + floor_boards(600, "#6a4a34", "#241a14")
    b += rect(980, 90, 380, 270, "#2a2a30", 6) + rect(992, 102, 356, 246, "#9aaab4") + path("M1010 330 L1140 150 L1220 260 L1330 140 L1330 340 Z", "#c8d2d6", 0, 0, op(.5))  # mirror
    b += glow(500, 120, 520, "#ffd890", .45) + g(rect(-4, -90, 8, 90, "#8a6a30") + path("M-40 0 L40 0 L28 -60 L-28 -60 Z", "#ffe8a8") + ell(0, -60, 28, 6, "#fff4cc"), 500, 130, 1.4)
    b += chair(420, 745, 1.25, "#4a2e1c") + chair(730, 745, 1.25, "#4a2e1c", -1)
    b += rodion(430, 745, 1.25, 1, sit=True, arm=[(30, 60), (70, 10)])
    b += clerk(740, 745, 1.25, -1, sit=True, coat="#5a5a66", arm=[(20, 70), (-4, 100)])  # Zametov
    b += table(580, 500, 330, 180, "#f2eee2") + paper_sheet(470, 478, 90, 60, -8) + paper_sheet(640, 474, 90, 60, 6) + cup(580, 500) + cup(700, 506) + bottle(520, 502, .6, "#6a4a2a")
    b += chair(1330, 745, 1.2, "#4a2e1c", -1) + clerk(1340, 745, 1.2, -1, sit=True, coat="#6a4a3a")
    b += table(1230, 520, 240, 150, "#f2eee2") + cup(1210, 520)
    b += clerk(180, 740, 1.5, 1, coat="#e8e4d8", apron=True, arm=[(14, 60), (40, 90)])   # the waiter in white
    return b

def p_bridge():
    b = vgrad(0, 0, W, 560, "#586a88", "#d8a890", "#f0c890") + glow(380, 520, 420, "#ffd8a0", .5)
    b += city_row(560, 21, ["#6a6070", "#7a6a76", "#5a566a"], 0, W, 90, 220, 110, 190, "#ffc873")
    b += vgrad(0, 560, W, 340, "#6a6c88", "#1e2438")
    r = R(9)
    for i in range(30):
        yy = 590 + i * 10; xx = r.uniform(0, W)
        b += path(f"M{xx:.0f} {yy} q40 -7 80 0", "none", "#f0c890", 3, op(f"{r.uniform(.15, .45):.2f}"))
    # the bridge: a long wooden deck and railings
    b += rect(0, 400, W, 26, "#3a2c26") + "".join(rect(x, 330, 14, 80, "#2a201c") for x in range(0, W, 70)) + rect(0, 326, W, 14, "#2a201c") + rect(0, 366, W, 8, "#2a201c")
    b += "".join(path(f"M{x} 426 L{x+30} 426 L{x+30} 520 L{x+15} 560 L{x} 520 Z", "#2a201c") for x in range(80, W, 340))
    b += rodion(1000, 420, .85, -1, arm=[(30, 54), (50, 50)], arm2=[(30, 54), (46, 40)])
    b += man(1260, 420, .8, -1, coat="#a89878", hair="#3a2a22")   # a passer-by
    # the crowd below by the steps, seen from behind and above, around where something happened in the water
    b += rect(0, 700, W, 200, "#6e6a64") + rect(0, 690, W, 16, "#8a867c") + "".join(rect(0, 706 + i * 36, W, 4, "#00000030") for i in range(5))
    for i, xx in enumerate((300, 380, 450, 540, 610)):
        b += man(xx, 880 - (i % 2) * 20, .95, 1 if xx < 470 else -1, coat=["#3a3a44", "#5a4a3a", "#44505a", "#6a5a4a", "#2a3a2e"][i], hair="#2a1e1a", style="short")
    b += woman(700, 880, .95, -1, dress="#6a4a4a", hair="#5a4a42", style="scarf")
    b += g(path("M-60 0 C-40 -26 40 -26 60 0 Z", "#3a2a22") + rect(-60, -2, 120, 6, "#2a1a14"), 880, 640, 1.2)
    return b

def p_flat():
    b = rect(0, 0, W, 700, "#b09a58") + "".join(rect(x, 0, 5, 700, "#9a8446", 0, op(.5)) for x in range(10, W, 70)) + rect(0, 0, W, 700, "#000", 0, op(.18))
    b += rect(0, 620, W, 280, "#4a3a2a") + "".join(line(0, 640 + i * 44, W, 640 + i * 44, "#2a1e14", 3, op(.5)) for i in range(6))
    b += stairs_flight(1100, 700, 500, 360, "#6a5a40") + path("M1100 700 L1600 340 L1600 380 L1130 700 Z", "#2a2018")
    # the open door of the flat with a lit interior, ladder and paint
    b += rect(430, 120, 460, 580, "#2a1a14", 4) + rect(446, 136, 428, 564, "#f0e2b4") + glow(660, 420, 700, "#fff0c0", .5)
    b += rect(446, 136, 428, 340, "#efe6cc") + path("M446 476 L874 476 L874 700 L446 700 Z", "#c9b88a")
    b += path("M446 136 L560 136 L560 700 L446 700 Z", "#d8c696", 0, 0, op(.6)) + rect(614, 360, 150, 220, "#e8e0cc")  # a bare patch of wall
    b += g(line(0, 0, 90, -330, "#5a3e26", 10) + line(60, 0, 150, -330, "#5a3e26", 10) + "".join(line(10 + i * 11, -i * 38, 70 + i * 11, -i * 38, "#5a3e26", 8) for i in range(1, 8)), 740, 700, 1.0)
    b += peasant(590, 700, 1.35, 1, coat="#eae4d4", arm=[(20, 50), (40, 80)])   # workmen in white blouses
    b += peasant(800, 700, 1.3, -1, coat="#e0d8c6", arm=[(20, 20), (40, -40)])
    b += g(path("M-20 0 L-18 -44 L18 -44 L20 0 Z", "#8a8a96") + ell(0, -44, 18, 5, "#e8e4d4"), 380, 700, 1.1)
    b += g(path("M-20 0 L-18 -44 L18 -44 L20 0 Z", "#6a6a76") + ell(0, -44, 18, 5, "#b0302c"), 940, 700, .9)
    # the bell on its wire and the threshold
    b += path("M410 150 C400 220 396 280 404 330", "none", "#2a2018", 3) + g(path("M-14 0 C-12 -22 12 -22 14 0 Z", GOLD) + circ(0, 0, 4, "#7a5a28"), 404, 346, 1.0)
    b += rodion(260, 720, 1.4, 1, arm=[(10, 70), (16, 124)], tilt=-3)
    b += ell(420, 704, 40, 8, "#00000040")
    return b

def p_carriage():
    b = vgrad(0, 0, W, 500, "#232c40", "#44485c") + city_row(540, 31, ["#3a3a4a", "#44404e", "#343a48"], 0, W, 200, 380, 140, 230, "#ffc873")
    b += rect(0, 540, W, 360, "#3a3836") + "".join(ell(200 + i * 290, 640 + (i % 3) * 70, 140, 14, "#2a2826") for i in range(6))
    b += lantern_post(1440, 620, 1.2) + lantern_post(120, 600, 1.0)
    # the gentleman's carriage (left), the pair of bay horses reined in, hind legs tense
    b += rect(-20, 450, 330, 140, "#1c1c22", 14) + rect(0, 470, 290, 80, "#2c2c3a", 8) + rect(300, 560, 200, 10, "#1c1c22")
    b += circ(60, 650, 60, "#1c1c22") + circ(60, 650, 36, "#4a4a56") + circ(250, 650, 60, "#1c1c22") + circ(250, 650, 36, "#4a4a56")
    b += horse(640, 690, 1.0, 1, "#5a3220") + horse(560, 740, 1.05, 1, "#6a3a22")
    b += glow(1050, 800, 340, "#ffd890", .4)
    # the coachman holding the horses by the bridle
    b += man(850, 760, 1.3, -1, coat="#3a2a4a", hair="#3a2a1e", arm=[(-30, 30), (-40, 70)])
    # Marmeladov lying in the roadway before the hooves (laid flat, head to the left)
    b += ell(1010, 812, 230, 16, "#2a2826", op(.6))
    b += '<g transform="rotate(-90 1170 800)">' + marmeladov(1170, 800, 1.1, 1) + '</g>'
    people = [(1360, 880, -1), (1500, 860, -1), (1250, 760, -1), (1550, 800, -1)]
    cols = ["#6a4a3a", "#44505a", "#5a4a5a", "#2a3a2e"]
    for i, (x, y, fl) in enumerate(sorted(people, key=lambda t: t[1])):
        if i % 2 == 1: b += woman(x, y, 1.25, fl, dress="#5a4a4a", hair="#5a4a42", style="scarf")
        else: b += man(x, y, 1.3, fl, coat=cols[i], hair="#2a1e1a")
    b += officer(1050, 770, 1.35, 1, arm=[(30, 40), (50, 90)]) + glow(1105, 830, 60, "#fff0b0", .8)
    b += rodion(1270, 905, 1.45, -1, arm=[(-20, 50), (-60, 70)])
    return b

def p_marmeladov_room():
    b = papered("#7a6a52", "#6a5a44", 650, 12) + floor_boards(650, "#4a3424", "#1c120e")
    b += rect(0, 0, W, H, "#10101a", 0, op(.35))
    b += rect(1180, 130, 220, 520, "#1a1210", 4) + rect(1192, 142, 196, 508, "#2a2028") + glow(1290, 420, 380, "#c8b070", .15)   # the doorway into the passage
    b += sheet_win(120, 160, 190, 250, ("#2a3248", "#4a5068")) 
    b += sofa(560, 680, 480, "#4a3a2c") + g(path("M-170 -110 C-60 -150 100 -150 190 -90 L190 -50 L-170 -50 Z", "#6a5a4c"), 560, 680) + ell(440, 566, 60, 26, "#ddd4c0")   # the dying man under a blanket, no face
    b += table(760, 560, 200, 150, "#bfb69a") + candle(760, 556, 1.2)
    b += katerina(300, 700, 1.7, 1, arm=[(10, 70), (50, 30)], arm2=[(-6, 60), (-2, 110)])
    b += child_(120, 700, 1.9, 1, "#8a4a4a") if False else ""
    b += polenka(150, 700, 1.9, 1, arm=[(10, 40), (20, 64)]) + kolya(60, 700, 1.7, 1) + lida(210, 700, 1.6, 1)
    b += g(path("M0 0 L0 -280 L-22 -280 Z", "#1c1c22"), 0, 0, .0001)
    b += man(850, 700, 1.7, -1, coat="#24242c", hair="#b8b4aa", beard=("#b8b4aa", 70), style="short", arm=[(20, 50), (40, 30)])     # the priest
    b += zosimov(700, 700, 1.55, 1, coat="#44505e", arm=[(14, 60), (30, 104)]) if False else ""
    b += sonia(1180, 700, 1.9, -1, dress="#b04a6a") + shawl(1180, 700, 1.9, -1)
    b += g(path("M-40 -12 C-30 -50 30 -50 40 -12 Z", "#c0305a") + rect(-18, -50, 8, 40, "#efe6d2", 0, op(.8)), 1100, 380, 0.0001)
    b += rodion(1030, 700, 1.7, -1)
    return b

ITEMS = [
 dict(name="p2_morning_knock", fn=p_knock, part="2.I", para=1, art_part=True,
      alt="A tiny yellow-papered garret: Raskolnikov sits dazed on his sofa while light shows under the closed door where the porter knocks.",
      fig={"caption": "The knock at the door", "caption_ru": "Стук в дверь"}),
 dict(name="p2_police_office", fn=p_police_office, part="2.I", para=52, art_part=False,
      alt="In the police office the assistant superintendent shouts at the landlady in mourning, while Raskolnikov stands waiting in the middle of the room.",
      fig={"caption": "Summoned to the office", "caption_ru": "Вызов в контору"}),
 dict(name="p2_neva_dome", fn=p_neva, part="2.II", para=49, art_part=False,
      alt="Raskolnikov leans on the granite parapet of the Neva embankment at dusk, looking toward the gold dome across the water as a carriage crosses the bridge.",
      fig={"caption": "The Neva and the dome", "caption_ru": "Нева и купол"}),
 dict(name="p2_razumihin_dinner", fn=p_dinner, part="2.III", para=52, art_part=False,
      alt="Razumihin eats beef and drinks beer at a table in the garret while Nastasya serves and the sick Raskolnikov watches from the sofa.",
      fig={"caption": "Razumihin's dinner", "caption_ru": "Обед Разумихина"}),
 dict(name="p2_bedside", fn=p_bedside, part="2.IV", para=3, art_part=False,
      alt="Zosimov sits by the sofa and Razumihin talks hotly while Raskolnikov lies with his face turned to the wall.",
      fig={"caption": "Face to the wall", "caption_ru": "Лицом к стене"}),
 dict(name="p2_luzhin_visit", fn=p_luzhin, part="2.V", para=3, art_part=False,
      alt="Luzhin, hat in hand, stands stiffly in the open doorway of the garret as Zosimov, Razumihin and the sick Raskolnikov look at him.",
      fig={"caption": "Luzhin at the door", "caption_ru": "Лужин в дверях"}),
 dict(name="p2_crystal_palace", fn=p_crystal_palace, part="2.VI", para=48, art_part=False,
      alt="In the Crystal Palace tavern Raskolnikov and Zametov sit over old newspapers and tea, with a waiter in white standing nearby.",
      fig={"caption": "The Crystal Palace tavern", "caption_ru": "Трактир «Хрустальный дворец»"}),
 dict(name="p2_bridge_crowd", fn=p_bridge, part="2.VI", para=150, art_part=False,
      alt="At dusk Raskolnikov stands on the wooden bridge while a crowd gathers on the embankment below, their backs to us, around something in the water.",
      fig={"caption": "On the bridge", "caption_ru": "На мосту"}),
 dict(name="p2_flat_doorway", fn=p_flat, part="2.VI", para=170, art_part=False,
      alt="Raskolnikov stands on the stair landing before the open door of the old pawnbroker's flat, where workmen in white are papering the walls.",
      fig={"caption": "The open door", "caption_ru": "Открытая дверь"}),
 dict(name="p2_marmeladov_carriage", fn=p_carriage, part="2.VII", para=1, art_part=False,
      alt="At dusk a gentleman's carriage with two bay horses stands reined in while the coachman and a police officer with a lantern bend over Marmeladov lying in the road and Raskolnikov runs up.",
      fig={"caption": "Marmeladov under the carriage", "caption_ru": "Мармеладов под каретой"}),
 dict(name="p2_marmeladov_room", fn=p_marmeladov_room, part="2.VII", para=62, art_part=False,
      alt="In the candle-lit Marmeladov room the priest and Katerina Ivanovna stand by the sofa, the children huddle, and Sonia in her green shawl waits in the doorway.",
      fig={"caption": "Sonia in the doorway", "caption_ru": "Соня в дверях"}),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it["fn"]()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_p2.json", "w"), ensure_ascii=False, indent=1)
    print(len(meta), "pictures")

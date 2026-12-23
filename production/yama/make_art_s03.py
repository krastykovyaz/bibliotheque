#!/usr/bin/env python3
"""Yama, segment 03: chapters 2.II - 2.X (the train, the station, the cafe-chantant, the song in the house, the dawn cab)."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

# ------------------------------------------------------------ helpers
def bench(x0, x1, y, col="#6a3a24", back_side="left", hback=170):
    """seat from x0 to x1 at height y (top), with a back on the outer side."""
    b = rect(x0, y, x1 - x0, 26, col, 6) + rect(x0 + 6, y + 26, x1 - x0 - 12, 50, "#2a160e")
    bx = x0 if back_side == "left" else x1 - 30
    b += rect(bx, y - hback, 30, hback + 10, col, 8)
    return b

def stool(x, y, w=90, h=70):
    return rect(x - w / 2, y - h, w, 14, "#4a2a1c", 4) + rect(x - w / 2 + 6, y - h + 14, 10, h - 14, "#2a160e") + rect(x + w / 2 - 16, y - h + 14, 10, h - 14, "#2a160e")

def chair(x, y, s=1.0, flip=1, col="#5a3320"):
    b = rect(-26, -80, 56, 12, col, 3) + rect(-24, -68, 8, 68, col) + rect(18, -68, 8, 68, col) + rect(-28, -190, 10, 112, col, 3) + rect(-30, -190, 6, 6, col)
    return g(b, x, y, s, flip)

def suitcase(x, y, s=1.0, col="#b98a3a"):
    return g(rect(-60, -70, 120, 70, col, 8) + rect(-60, -40, 120, 6, "#8a6020") + rect(-14, -80, 28, 12, "#6a4a1a", 4) + circ(-36, -36, 4, "#e8d08a") + circ(36, -36, 4, "#e8d08a"), x, y, s)

def lantern_red(x, y, s=1.0):
    return glow(x, y, 120 * s, "#ff4a3a", .55) + g(rect(-3, -50, 6, 50, "#2a1a14") + rect(-22, 0, 44, 8, "#2a1a14") + path("M-24 8 L24 8 L28 64 L-28 64 Z", "#c82a2a") + rect(-28, 62, 56, 8, "#2a1a14") + ell(0, 36, 12, 20, "#ff8a5a", op(.7)), x, y - 8, s)

def street_lamp(x, y, s=1.0, lit=True, col="#ffd890"):
    b = rect(-5, -300, 10, 300, "#1c1820") + rect(-16, -320, 32, 28, "#1c1820", 4) + path("M-18 -320 L0 -344 L18 -320 Z", "#1c1820")
    b += rect(-10, -312, 20, 18, col if lit else "#6a6a70")
    return (glow(x, y - 300 * s, 240 * s, col, .5) if lit else "") + g(b, x, y, s)

def train_car(x, y, w=620, h=190, col="#2d5a44", lit="#f0d79a", n=5):
    b = rect(0, -h - 40, w, h, col, 10) + rect(-8, -50, w + 16, 14, "#14141a") + rect(0, -h - 46, w, 12, "#1f3a2c", 6)
    gap = w / n
    for k in range(n):
        b += rect(gap * k + 20, -h - 8, gap - 40, 84, lit, 4) + rect(gap * k + 20, -h - 8, gap - 40, 8, "#1f3a2c")
    for cx in (80, w - 80):
        b += circ(cx, -26, 24, "#1d1d22") + circ(cx, -26, 9, "#9a9a90")
    return g(b, x, y)

def steam_loco(x, y, s=1.0, flip=1):
    b = rect(-260, -190, 380, 120, "#1d1d22", 14) + rect(60, -290, 70, 120, "#1d1d22") + rect(40, -306, 110, 24, "#2a2a30", 6)
    b += rect(-290, -250, 130, 180, "#26262c", 8) + rect(-280, -236, 110, 60, "#d6c58a", 3) + rect(-300, -266, 150, 18, "#14141a", 4)
    b += rect(-260, -92, 400, 26, "#8a2a24") + circ(150, -130, 38, "#2a2a30") + circ(150, -130, 24, "#f0e6b0") + path("M-320 -70 L-360 -30 L-260 -30 Z", "#3a3a40")
    for cx in (-200, -110, -20):
        b += circ(cx, -52, 54, "#2a2a30") + circ(cx, -52, 38, "#8a2a24") + circ(cx, -52, 8, "#d8c890")
    b += circ(100, -38, 30, "#2a2a30") + circ(100, -38, 18, "#8a2a24") + line(-200, -52, -20, -52, "#b9a860", 8)
    return g(b, x, y, s, flip)

def smoke(seed, x, y, n, col="#cfc6c4", sc=1.0, o=.8):
    r = R(seed); b = ""
    for k in range(n):
        b += circ(x + k * 40 * sc + r.uniform(-14, 14), y - k * 30 * sc + r.uniform(-14, 14), (30 + k * 8) * sc, col, op(f"{max(.2, o - k * .09):.2f}"))
    return b

def trunk(x, y, s=1.0, col="#6a4a2c"):
    return g(rect(-50, -56, 100, 56, col, 6) + rect(-50, -34, 100, 5, "#2a1a10") + rect(-8, -40, 16, 12, "#d8b868", 2), x, y, s)

def bottle(x, y, s=1.0, col="#2d4a30"):
    return g(rect(-10, -70, 20, 70, col, 4) + rect(-4, -92, 8, 24, col) + rect(-5, -96, 10, 6, GOLD) + rect(-8, -50, 16, 22, "#e8e0c8"), x, y, s)

def glass(x, y, s=1.0):
    return g(path("M-12 -34 L12 -34 L6 -12 L2 -10 L2 0 L8 0 L-8 0 L-2 0 L-2 -10 L-6 -12 Z", "#e6edf2", None, 0, op(.85)) + ell(0, -33, 12, 3, "#f6e8a8"), x, y, s)

def wheel(cx, cy, r, col="#1c1418", spokes="#6a5240"):
    b = circ(cx, cy, r, "none", f'stroke="{col}" stroke-width="10"')
    for a in range(0, 180, 30):
        dx, dy = r * math.cos(math.radians(a)), r * math.sin(math.radians(a))
        b += line(cx - dx, cy - dy, cx + dx, cy + dy, spokes, 5)
    return b + circ(cx, cy, 9, col)

# ------------------------------------------------------------ 1. the second-class compartment (2.II)
def train_compartment():
    b = rect(0, 0, W, 780, "#8a6240") + "".join(rect(x, 0, 6, 780, "#00000022") for x in range(0, W, 80))
    b += rect(0, 0, W, 90, "#6a4630") + rect(0, 86, W, 8, "#2a1a10")
    # window with the passing fields
    wx, wy, ww, wh = 600, 130, 400, 340
    b += rect(wx - 18, wy - 18, ww + 36, wh + 36, "#3a2316", 6)
    b += vgrad(wx, wy, ww, wh * .55, "#9ac0e0", "#f0e2b0")
    b += rect(wx, wy + wh * .52, ww, wh * .48, "#d8b048")
    r = R(4)
    for k in range(8):
        b += rect(wx, wy + wh * .55 + k * 30, ww, 3, "#b88a28", 0, op(.5))
    for k in range(5):
        b += ell(wx + 40 + k * 90, wy + wh * .5, 60, 34, "#4a6a34") + rect(wx + 34 + k * 90, wy + wh * .5, 12, 20, "#2e2018")
    for k in range(10):
        b += line(wx + r.uniform(0, ww), wy + wh * .62 + r.uniform(0, wh * .3), wx + r.uniform(0, ww) , wy + wh * .7 + r.uniform(0, wh * .28), "#f2d880", 3, op(.4))
    b += line(wx + ww / 2, wy, wx + ww / 2, wy + wh, "#3a2316", 10)
    b += rect(wx - 22, wy + wh + 14, ww + 44, 14, "#2a1a10", 4)
    b += rect(wx - 44, wy - 40, 36, wh + 70, "#6e2a2c", 0, op(.9)) + rect(wx + ww + 8, wy - 40, 36, wh + 70, "#6e2a2c", 0, op(.9))
    # luggage racks and bags
    b += rect(60, 250, 440, 8, "#3a2a1a") + rect(1110, 250, 440, 8, "#3a2a1a")
    b += suitcase(250, 252, 1.0, "#c89a3a") + suitcase(390, 252, .9, "#6a3a2a") + suitcase(1250, 252, 1.0, "#4a3a2c") + suitcase(1400, 252, .8, "#6a4a30")
    b += glow(1040, 110, 220, "#ffc873", .25)
    # floor and benches
    b += vgrad(0, 780, W, 120, "#4a2c1c", "#1c100c")
    b += rect(0, 770, W, 12, "#2a1a10")
    b += bench(180, 760, 706, "#7a3a2a", "left", 220) + bench(860, 1520, 706, "#7a3a2a", "right", 220)
    S = 1.5
    b += man(540, 840, S, 1, coat="#7a6a3c", trousers="#3a3020", hair="#1c1418", beard=("#1c1418", 36), moust="#1c1418", sit=True, wide=1.15, arm=[(26, 50), (60, 20)], arm2=[(10, 70), (44, 90)])
    b += woman(370, 840, S, 1, dress="#b08a54", hair="#241618", style="bun", sit=True, arm=[(20, 56), (50, 80)])
    b += man(1440, 840, S, -1, coat="#4a4e5c", trousers="#2a2c38", hair="#d8d4cc", moust="#d8d4cc", sit=True, tall=.96, arm=[(20, 70), (50, 100)])
    b += man(1250, 840, S, -1, coat="#6a6048", trousers="#2a2820", hair="#5a3a24", moust="#5a3a24", sit=True, wide=1.3, arm=[(26, 70), (60, 100)])
    b += man(1060, 840, S, -1, coat="#34443a", trousers="#202820", hair="#b8844c", sit=True, tall=.98, arm=[(20, 70), (40, 100)])
    # the open card album on Gorizont's knee side and a cap
    b += rect(700, 700, 90, 8, "#ece4d0", 2)
    b += rect(0, 0, W, 900, "#000", 0, op(.0))
    return b

# ------------------------------------------------------------ 2. the evening station, the girls on the platform (2.II end)
def evening_station():
    b = vgrad(0, 0, W, 520, "#6a5a8a", "#e68a78", "#f6c488")
    b += glow(1100, 470, 700, "#ffd28a", .5)
    b += hill(470, "#4a4a62", 7, 18) + hill(500, "#3a3850", 9, 14)
    # town beyond the tracks
    r = R(12)
    for k in range(14):
        hx = 20 + k * 120 + r.uniform(-20, 20); hh = r.uniform(80, 170)
        b += rect(hx, 520 - hh, 90, hh, "#3a3048") + path(f"M{hx-6:.0f} {520-hh:.0f} L{hx+45:.0f} {520-hh-r.uniform(30,60):.0f} L{hx+96:.0f} {520-hh:.0f} Z", "#2a2234")
        if k % 3 == 0: b += rect(hx + 30, 520 - hh + 24, 20, 28, "#ffc873")
    b += rect(520, 180, 56, 340, "#4a3a44") + path("M510 180 L548 110 L586 180 Z", "#2a2234") + circ(548, 220, 16, "#f0d890")
    # tracks and the train
    b += rect(0, 520, W, 150, "#3a3038") + rect(0, 540, W, 6, "#1c1418") + rect(0, 590, W, 6, "#1c1418")
    b += steam_loco(1330, 560, .78, -1) + smoke(5, 1230, 330, 6, "#d8c4c4", 1.2, .75)
    b += train_car(60, 590, 620, 170, "#2d5a44", "#f6d890", 5) + train_car(700, 590, 330, 170, "#4a5a3a", "#f6d890", 3)
    # platform
    b += rect(0, 660, W, 240, "#8a7e72") + rect(0, 660, W, 16, "#c8bca8") + rect(0, 676, W, 10, "#00000040")
    b += vgrad(0, 686, W, 214, "#8a7e72", "#4a4238")
    for k in range(-2, 12):
        b += line(k * 160, 690, k * 160 - 80 + k * 20, 900, "#00000022", 3)
    b += street_lamp(110, 700, 1.1) + street_lamp(1490, 700, 1.1)
    b += rect(0, 640, 0, 0, "#000")
    # people on the platform: Gorizont and Sarochka, porters, the girls with bundles
    b += trunk(340, 800, 1.3) + trunk(400, 800, 1.1, "#4a3a2c") + suitcase(470, 804, 1.2, "#c89a3a")
    b += man(640, 880, 1.75, 1, coat="#7a6a3c", trousers="#3a3020", hair="#1c1418", beard=("#1c1418", 36), moust="#1c1418", wide=1.15, arm=[(40, 20), (84, -40)], arm2=[(20, 50), (36, 90)])
    b += woman(780, 884, 1.7, 1, dress="#b08a54", hair="#241618", style="bun", arm=[(14, 60), (34, 100)])
    b += man(210, 890, 1.65, 1, coat="#3a3a40", trousers="#26262c", hair="#3a2a20", style="short", arm=[(30, 50), (50, 20)], apron=True)
    b += man(1010, 880, 1.6, -1, coat="#3a3a40", trousers="#26262c", hair="#3a2a20", apron=True, arm=[(26, 60), (50, 90)])
    for k, (gx, gc, gh) in enumerate([(1160, "#8a4a52", "#3a2418"), (1270, "#5a6a8a", "#c8a860"), (1380, "#8a7a4a", "#241618")]):
        b += girl(gx, 872 + (k % 2) * 14, 1.6, -1, dress=gc, hair=gh, style="scarf" if k != 1 else "bun", arm=[(10, 60), (6, 104)])
    b += suitcase(1090, 884, .9, "#6a4a30")
    return b

# ------------------------------------------------------------ 3. the red private room of the cafe-chantant (2.VI)
def cafe_room():
    b = rect(0, 0, W, 700, "#7a1c24")
    for x in range(40, W, 110):
        for y in range(70, 640, 120):
            b += path(f"M{x} {y} q18 -22 0 -44 q-18 22 0 44 Z", GOLD, None, 0, op(.45)) + circ(x + 55, y + 50, 6, GOLD, op(.4))
    b += rect(0, 0, W, 36, "#2a0e12") + rect(0, 560, W, 140, "#00000030") + rect(0, 552, W, 8, "#00000050")
    b += vgrad(0, 700, W, 200, "#3a1c14", "#140a0a")
    # arch onto the lit garden
    b += rect(1120, 90, 360, 480, "#10162a") + path("M1100 140 Q1300 -40 1500 140 L1500 100 L1100 100 Z", "#7a1c24")
    b += vgrad(1130, 100, 340, 460, "#141a38", "#24304a")
    r = R(8)
    for k in range(7):
        b += circ(1160 + k * 48, 150 + (k % 2) * 16, 12, ["#e84a4a", "#f0c040", "#4aa0e8", "#7ac85a"][k % 4]) + glow(1160 + k * 48, 150 + (k % 2) * 16, 60, ["#e84a4a", "#f0c040", "#4aa0e8", "#7ac85a"][k % 4], .4)
    b += line(1150, 150, 1450, 166, "#1a1a2a", 3)
    for k in range(5):
        b += tree(1170 + k * 70, 560, 280, leaf=("#1c3a2a", "#244a34", "#16301f"), seed=k + 3)
    b += rect(1116, 82, 8, 490, "#3a1418") + rect(1476, 82, 8, 490, "#3a1418")
    b += rect(1090, 560, 420, 16, "#3a1c14") + rect(1092, 130, 18, 440, "#5a1418", 0, op(.9)) + rect(1490, 130, 18, 440, "#5a1418", 0, op(.9))
    b += frame(180, 150, 220, 300, "#3a3a50") + frame(470, 170, 180, 240, "#3a4a40")
    b += glow(560, 320, 500, "#ffb070", .25)
    # table
    b += table(700, 590, 520, 200, "#ece5d4")
    b += bottle(560, 592, 1.1, "#2d4a30") + bottle(850, 596, 1.0, "#3a2a1a") + glass(660, 602, 1.3) + glass(760, 608, 1.3) + glass(900, 600, 1.3)
    b += candle(740, 588, 1.1) + plate(620, 584, "#c89048", .7)
    # the party: Rovinskaya (elegant, pale), the baroness, the lawyer, young Volodya, Ryazanov
    S = 1.5
    b += woman(1020, 850, S, -1, dress="#cfc2d8", hair="#241618", style="bun", sit=True, seat="#3a1c14", arm=[(14, 60), (30, 90)], wide=1.1)
    b += woman(1240, 850, S, -1, dress="#8aa0a0", hair="#c8a860", style="bun", sit=True, seat="#3a1c14", arm=[(14, 60), (26, 96)])
    b += man(300, 850, S, 1, coat="#1c1c26", trousers="#16161e", hair="#2c2018", moust="#2c2018", sit=True, seat="#3a1c14", arm=[(20, 70), (50, 100)])
    b += man(470, 850, S, 1, coat="#2a2c3c", trousers="#16161e", hair="#a07a4a", sit=True, seat="#3a1c14", arm=[(26, 70), (60, 60)], tall=.96)
    b += glow(800, 540, 640, "#ffd890", .18)
    return b

# ------------------------------------------------------------ 4. the song at the piano in the house (2.VII)
def song_at_piano():
    b = wall("#6a2a30", "#7a343a", "#3a2418", 640)
    b += rect(0, 0, W, 18, "#2a1418") + rect(0, 560, W, 80, "#00000028")
    b += frame(110, 110, 170, 230, "#4a3a46") + frame(1330, 120, 150, 210, "#3a4a50")
    b += window(520, 110, 200, 300, sky=("#10162a", "#1c2440"), rain=False, garden=False, curtain="#5a1a2a")
    b += lamp(380, 480, 1.0, "#c8603c") + rect(360, 480, 40, 160, "#3a2418")
    b += lamp(1060, 500, 0.8, "#c8603c") if False else ""
    b += rug(800, 800, 640, "#4a2230")
    b += piano(1280, 840, 1.5)
    b += lamp(1280, 540, .8, "#c8603c")
    # the pianist: Rovinskaya, her back half to us, at the keys
    b += stool(930, 840, 100, 90)
    b += woman(930, 760, 1.5, 1, dress="#cfc2d8", hair="#241618", style="bun", sit=True, arm=[(70, 60), (140, 60)], arm2=[(60, 74), (130, 64)], wide=1.1)
    # girls along the wall and on the floor, listening
    b += chair(210, 830, 1.3, 1) + chair(430, 840, 1.3, 1) + chair(620, 830, 1.3, 1)
    b += lyuba(210, 830, 1.5, 1, sit=True, arm=[(14, 60), (30, 100)])
    b += girl(430, 840, 1.5, 1, dress="#a8584a", sit=True, arm=[(14, 70), (40, 96)])
    b += girl(620, 830, 1.5, 1, dress="#5a6a8a", hair="#c8a860", style="bun", sit=True, arm=[(14, 70), (38, 100)])
    b += zhenka(780, 880, 1.2, 1, sit=True, arm=[(10, 70), (20, 110)], tilt=-8)
    b += tamara(1480, 880, 1.7, -1, arm=[(12, 66), (20, 112)])
    b += anna_markovna(40, 900, .01, 1) if False else ""
    b += glow(900, 500, 620, "#ffb070", .22)
    return b

# ------------------------------------------------------------ 5. the dawn cab (2.IX)
def dawn_cab():
    b = vgrad(0, 0, W, 520, "#8a8cb0", "#e0b4b4", "#f8d8a8")
    b += glow(300, 500, 500, "#fff0c0", .5)
    r = R(21)
    for yy, col, hh in ((420, "#8a7e9a", 90), (470, "#6a6078", 70)):
        for k in range(16):
            hx = -40 + k * 110 + r.uniform(-10, 10); hw = r.uniform(70, 130); h2 = r.uniform(hh * .6, hh * 1.4)
            b += rect(hx, yy - h2 + 90, hw, h2 + 50, col) + path(f"M{hx-6:.0f} {yy-h2+90:.0f} L{hx+hw/2:.0f} {yy-h2+90-r.uniform(20,40):.0f} L{hx+hw+6:.0f} {yy-h2+90:.0f} Z", "#4a4256")
    b += rect(0, 540, W, 360, "#7a7080") + vgrad(0, 560, W, 340, "#8a808a", "#4a4250")
    for k in range(-6, 14):
        b += line(800 + (k - 4) * 40, 560, k * 170 - 300, 900, "#00000030", 3)
    for k in range(6):
        b += line(0, 600 + k * k * 12, W, 600 + k * k * 12, "#00000018", 2)
    b += street_lamp(260, 720, 1.5, lit=False) + street_lamp(1500, 640, 1.2, lit=False)
    b += rect(0, 700, 160, 200, "#3a3040") + rect(1380, 560, 220, 340, "#4a3a50")
    b += rect(1420, 600, 50, 70, "#f0c870") + rect(1500, 600, 50, 70, "#2a2230")
    # horse and cab (driving right)
    b += horse(1220, 830, 1.15, 1, "#4a3a34")
    b += line(760, 690, 1150, 650, "#2a1c14", 8) + line(760, 710, 1150, 670, "#2a1c14", 8)
    b += rect(560, 650, 440, 50, "#1c1418", 14) + path("M540 650 L560 560 L640 560 L640 650 Z", "#1c1418") + rect(780, 606, 230, 44, "#1c1418", 8)
    b += wheel(650, 770, 74) + wheel(930, 790, 52)
    b += rect(560, 690, 420, 10, "#8a6a40")
    # the old driver on the box
    b += man(940, 700, 1.25, 1, coat="#2c3a5a", trousers="#1c1c26", hair="#a8a29a", beard=("#a8a29a", 50), sit=True, arm=[(30, 60), (70, 70)], arm2=[(20, 70), (60, 80)])
    # the student and Lyuba
    b += lyuba(710, 710, 1.3, 1, sit=True, dress="#7a94b4", arm=[(8, 60), (18, 90)], tilt=10)
    b += lichonin(610, 710, 1.3, 1, sit=True, arm=[(40, 40), (86, -6)], arm2=[(10, 60), (36, 86)])
    b += rect(0, 0, W, 900, "#a8b0d8", 0, op(.06))
    return b

ITEMS = [
    dict(name="s03_train_compartment", fn=train_compartment, part="2.II", para=2,
         alt="In a stuffy second-class compartment a talkative salesman and his wife sit facing a general, a landowner and a young second lieutenant, with ripe wheat fields passing the window.",
         focus=[[0.5, 0.55], [0.3, 0.72], [0.8, 0.72]], fx=None, fig={"caption": "Gorizont on the southern train", "caption_ru": "Горизонт в поезде"}, art_part=False),
    dict(name="s03_evening_station", fn=evening_station, part="2.II", para=90,
         alt="At sunset the train stands at the station of the southern town; a stout salesman, his wife and a group of travelling girls with bundles wait among porters and trunks on the platform.",
         focus=[[0.5, 0.6], [0.43, 0.75], [0.82, 0.75]], fx=None, fig={"caption": "Arrival at the town at sunset", "caption_ru": "Приезд в город на закате"}, art_part=False),
    dict(name="s03_cafe_chantant_room", fn=cafe_room, part="2.VI", para=4,
         alt="In a red private room of the suburban cafe-chantant, a famous singer, a baroness and two men sit at a table with bottles, bored, while coloured garden lanterns glow outside.",
         focus=[[0.5, 0.55], [0.62, 0.7], [0.82, 0.35]], fx="flicker", fig={"caption": "The cafe-chantant, a bored evening", "caption_ru": "Скучный вечер в кафешантане"}, art_part=False),
    dict(name="s03_song_at_piano", fn=song_at_piano, part="2.VII", para=121,
         alt="In the lamp-lit hall of the house the famous singer plays the piano while the girls sit on chairs along the wall and Tamara stands listening in silence.",
         focus=[[0.5, 0.6], [0.58, 0.68], [0.2, 0.7]], fx="flicker", fig={"caption": "The singer at the piano", "caption_ru": "Артистка за пианино"}, art_part=False),
    dict(name="s03_dawn_cab", fn=dawn_cab, part="2.IX", para=2,
         alt="In the grey-pink dawn an old cabman drives down an empty street while the student, talking eagerly, sits beside a sleepy young woman who rests her head against him.",
         focus=[[0.5, 0.6], [0.45, 0.78], [0.62, 0.65]], fx=None, fig={"caption": "Dawn ride with Lyubka", "caption_ru": "Утренняя езда с Любкой"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it["fn"]()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_s03.json", "w"), ensure_ascii=False, indent=1)
    print("ok", len(meta))

#!/usr/bin/env python3
"""Anna Karenina, Part 7: Moscow winter, the concert and the club, Anna's drawing room, Kitty's labour night, Petersburg salon, Anna's last day."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *

# ---------------------------------------------------------------- cast
def levin(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#6a5a44")
    return man(x, y, s, flip, hair="#4a3020", style="short", beard=("#4a3020", 46), wide=1.12, tall=1.04, **k)

def kitty(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#c98aa0")
    return woman(x, y, s, flip, hair="#a8784a", style="bun", **k)

def anna(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#2a2030")
    k.setdefault("collar", "#e8e0d0")
    return woman(x, y, s, flip, hair="#1c141a", style="bun", wide=1.12, **k)

def vronsky(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3a4a52")
    return man(x, y, s, flip, hair="#1c141a", style="short", moust="#1c141a", wide=1.15, **k)

def karenin(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#16121a")
    return man(x, y, s, flip, hair="#7a756e", style="bald", tall=1.08, wide=.85, **k)

def stiva(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3a4468")
    return man(x, y, s, flip, hair="#4a3020", style="short", moust="#4a3020", beard=("#4a3020", 24), wide=1.18, **k)

def katavasov(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#4a4a42")
    return man(x, y, s, flip, hair="#2a2018", style="short", beard=("#2a2018", 56), wide=.95, **k)

def lydia(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#7a6a3a")
    return woman(x, y, s, flip, hair="#2a2018", style="bun", wide=1.05, **k)

def chair(x, y, s=1.0, col="#4a2e1c", flip=1):
    return g(rect(-40, -90, 80, 14, col, 5) + rect(-38, -76, 10, 76, col) + rect(28, -76, 10, 76, col) + rect(-42, -200, 12, 118, col, 5), x, y, s, flip)

def shadow(x, y, rx): return ell(x, y, rx, rx * .14, "#00000040")

def snow_dots(seed, n, x0, y0, x1, y1, o=.8):
    r = R(seed)
    return "".join(circ(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(1.5, 3.4), "#f4f8fc", op(f"{r.uniform(.3, o):.2f}")) for _ in range(n))

def stars(seed, n, y1=420):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, y1), r.uniform(1, 2.4), "#f6f2e0", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(n))

def carriage(x, y, s=1.0, flip=1, body="#2a2a38", lit=True):
    b = path("M-190 -150 L-190 -250 Q-190 -300 -140 -300 L40 -300 Q100 -300 104 -230 L110 -150 Z", body)
    b += rect(-170, -270, 130, 80, "#b9c4d0", 8) + rect(-20, -270, 100, 80, "#b9c4d0", 8)
    b += rect(-210, -150, 340, 26, "#1c1820", 6) + rect(110, -192, 80, 30, body, 6) + line(190, -160, 190, -120, "#1c1820", 8)
    b += circ(-120, -60, 62, "none", 'stroke="#1c1820" stroke-width="12"') + circ(60, -60, 50, "none", 'stroke="#1c1820" stroke-width="11"')
    for cx, rr in ((-120, 62), (60, 50)):
        for a in range(0, 180, 30):
            dx, dy = rr * math.cos(math.radians(a)), rr * math.sin(math.radians(a))
            b += line(cx - dx, -60 - dy, cx + dx, -60 + dy, "#4a3a2a", 4)
    if lit:
        b += circ(110, -236, 14, "#ffd070") + glow(110, -236, 120, "#ffd070", .55)
    return g(b, x, y, s, flip)


# ---------------------------------------------------------------- 1. opener: the rented house in Moscow
def moscow_room():
    b = wall("#c9b38c", "#bda57c", "#5a3a28", 650)
    b += window(1090, 110, 300, 400, sky=("#6a7a96", "#aab4c4"), rain=False, curtain="#7a4a58", garden=False)
    b += snow_dots(3, 60, 1096, 116, 1384, 500) + rect(1090, 470, 300, 40, "#e8eef4", 0, op(.8))
    # a tall tiled stove, left
    b += rect(70, 160, 190, 500, "#e8e2d0", 6) + rect(70, 160, 190, 26, "#c8c0a8", 4) + rect(70, 620, 190, 40, "#c8c0a8", 4)
    b += "".join(line(70, 160 + i * 66, 260, 160 + i * 66, "#cfc8b0", 3) for i in range(1, 8)) + rect(130, 560, 70, 50, "#3a3030", 4)
    b += rug(700, 800, 560, "#7a3a38")
    # round table with lamp and little baby clothes
    b += table(720, 560, 330, 170, "#f2ecda") + lamp(720, 546, 1.1) + cup(610, 560, 1.0) + cup(840, 564, 1.0)
    b += path("M840 556 L900 540 L910 556 L850 570 Z", "#f6dce6") + ell(612, 556, 36, 8, "#f2dfe6")
    # Kitty seated with sewing, Levin standing, looking down at her
    b += chair(1020, 790, 1.35, flip=-1) + kitty(1020, 790, 1.3, -1, sit=True, arm=[(26, 56), (50, 70)], arm2=[(14, 54), (40, 68)])
    b += levin(420, 790, 1.3, 1, arm=[(14, 60), (30, 36)], arm2=[(-8, 60), (6, 110)])
    b += shadow(420, 792, 70) + shadow(1030, 792, 90)
    b += glow(720, 440, 380, "#ffc873", .25)
    return b


# ---------------------------------------------------------------- 2. the afternoon concert
def concert():
    b = vgrad(0, 0, W, H, "#2a2230", "#4a3a3e", "#6a4a40")
    # hall: arches and gilded wall
    b += rect(0, 0, W, 360, "#7a5a44") + "".join(path(f"M{x} 360 L{x} 160 Q{x+90} 60 {x+180} 160 L{x+180} 360 Z", "#3a2a30") + path(f"M{x+10} 360 L{x+10} 168 Q{x+90} 80 {x+170} 168 L{x+170} 360 Z", "#5a4048") for x in range(40, W, 260))
    b += rect(0, 352, W, 16, GOLD) + "".join(rect(x, 40, 12, 320, GOLD, 0, op(.7)) for x in range(10, W, 260))
    # chandeliers
    for cx in (360, 800, 1240):
        b += glow(cx, 150, 280, "#ffd890", .45) + line(cx, 0, cx, 110, "#b58a42", 4) + ell(cx, 126, 70, 14, "#c9a050") + "".join(circ(cx + d, 108, 7, "#fff0c0") for d in (-56, -28, 0, 28, 56))
    # the stage with a small orchestra
    b += rect(250, 360, 1100, 90, "#5a3a2a") + rect(250, 360, 1100, 12, "#8a6a44")
    r = R(8)
    for row in range(3):
        for i in range(14 - row * 2):
            x = 300 + row * 70 + i * 74 + r.uniform(-4, 4); y = 420 + row * 16
            b += rect(x - 14, y - 50, 28, 50, "#14101a", 4) + circ(x, y - 62, 11, r.choice(["#e4b89a", "#d29c80"])) + path(f"M{x-6} {y-30} L{x+22} {y-60}", "none", "#c9a050" if i % 3 else "#e8e0d0", 3)
    b += rect(780, 392, 40, 50, "#2a2028") + circ(800, 372, 12, "#e4b89a") + line(790, 366, 770, 340, "#f0ece4", 3)
    # audience: rows of backs, receding upward; floor in perspective
    b += rect(0, 450, W, 450, "#4a2c2c")
    for row in range(7):
        y = 520 + row * 60; sc = .55 + row * .16
        r = R(20 + row)
        x = -30 + (row % 2) * 30
        while x < W + 40:
            col = r.choice(["#2a2438", "#3a2a30", "#4a3a44", "#6a4650", "#2c3a46", "#7a5a64", "#3a4a3a"])
            b += ell(x, y + 40 * sc, 36 * sc, 52 * sc, col) + circ(x, y - 8 * sc, 19 * sc, r.choice(["#e4b89a", "#d29c80", "#3a2a22", "#1c141a", "#b8a890", "#7a4a2a"]))
            x += 78 * sc
    # foreground: Levin and Katavasov sitting, in profile, looking to the stage (left side)
    b += levin(190, 890, 1.35, 1, sit=True, seat="#3a1c20", arm=[(20, 70), (40, 100)]) + katavasov(420, 890, 1.35, 1, sit=True, seat="#3a1c20", arm=[(20, 70), (40, 100)])
    return b


# ---------------------------------------------------------------- 3. the club dining room
def club():
    b = vgrad(0, 0, W, 560, "#d8c8a0", "#e8dcb8") + rect(0, 560, W, 340, "#5a3a2a")
    # high windows of the far wall, columns
    for x in (160, 520, 880, 1240):
        b += rect(x, 90, 150, 300, "#9ab0c4") + path(f"M{x} 90 Q{x+75} 20 {x+150} 90 Z", "#9ab0c4") + line(x + 75, 40, x + 75, 390, "#e8dcb8", 8) + line(x, 240, x + 150, 240, "#e8dcb8", 6)
    for x in (60, 440, 800, 1170, 1540):
        b += rect(x, 0, 56, 600, "#efe6d2") + rect(x - 8, 560, 72, 40, "#d6c8a8") + rect(x - 8, 0, 72, 30, "#d6c8a8") + rect(x + 10, 30, 8, 530, "#fff", 0, op(.5))
    # chandeliers
    for cx in (300, 700, 1100):
        b += glow(cx, 180, 260, "#ffe0a0", .4) + line(cx, 0, cx, 140, "#b58a42", 4) + ell(cx, 150, 60, 12, "#c9a050") + "".join(circ(cx + d, 134, 6, "#fff0c0") for d in (-44, -22, 0, 22, 44))
    # tables with white cloths, diners small and far
    r = R(5)
    for ty, sc, xs in ((560, .5, (180, 520, 860, 1200, 1480)), (640, .75, (60, 440, 900, 1360))):
        for tx in xs:
            b += ell(tx, ty + 20, 150 * sc, 24 * sc, "#fbf8ee") + rect(tx - 140 * sc, ty + 20, 280 * sc, 90 * sc, "#f4f0e2") + rect(tx - 130 * sc, ty + 100 * sc + 16, 12, 40 * sc, "#4a2e1c")
            for d in (-90, -40, 20, 80):
                b += circ(tx + d * sc, ty - 70 * sc + 14, 15 * sc, r.choice(["#e4b89a", "#d29c80"])) + rect(tx + d * sc - 20 * sc, ty - 55 * sc + 14, 40 * sc, 50 * sc, r.choice(["#14101a", "#2a2438", "#3a3a4a", "#1c1c28"]), 6)
            b += "".join(circ(tx + d * sc, ty + 6, 9 * sc, "#c8d6e0") for d in (-60, 10, 70)) + rect(tx - 4, ty - 26 * sc, 10, 30 * sc, "#3a6a4a")
    # foreground table: Stiva and Levin
    b += table(800, 700, 520, 180, "#fbf8ee") + plate(660, 704, "#e8c8a0", 1.2) + plate(940, 706, "#c0a070", 1.2) + cup(800, 706, 1.2)
    b += rect(780, 640, 22, 64, "#2a5a38", 4) + rect(786, 618, 10, 26, "#2a5a38") + rect(850, 650, 18, 54, "#7a1a2a", 3)
    b += chair(380, 880, 1.7, "#5a3422") + stiva(380, 880, 1.45, 1, sit=True, arm=[(20, 70), (70, 90)])
    b += chair(1220, 880, 1.7, "#5a3422", -1) + levin(1220, 880, 1.45, -1, sit=True, arm=[(20, 74), (60, 100)])
    # a waiter in white apron, small, between tables
    b += man(1080, 590, .46, -1, coat="#14101a", apron=True, hair="#2a2018", arm=[(14, 66), (40, 40)])
    return b


# ---------------------------------------------------------------- 4. Anna's drawing room
def anna_room():
    b = wall("#8a6a5a", "#7a5a4a", "#3a2418", 660)
    b += rect(0, 0, W, 60, "#4a3028") + rect(0, 54, W, 8, GOLD)
    # her portrait in a gold frame (a woman in black, shoulders bare suggested by pale arc) above the sofa
    b += rect(560, 80, 300, 380, GOLD, 8) + rect(578, 98, 264, 344, "#2a2a2a") + ell(710, 270, 60, 82, "#d8b08a") + path("M600 442 C610 360 660 340 710 346 C760 340 810 360 820 442 Z", "#14101a") + path("M650 218 C640 160 780 160 770 218 C750 190 670 190 650 218 Z", "#1c141a")
    b += ell(710, 346, 50, 10, "#e8c8a8") + circ(692, 262, 3, "#14101a") + circ(728, 262, 3, "#14101a") + path("M696 300 Q710 310 724 300", "none", "#8a4a3a", 3)
    # sofa
    b += rect(430, 520, 560, 150, "#5a3a4a", 14) + rect(420, 470, 580, 80, "#6a4658", 16) + rect(410, 520, 40, 160, "#5a3a4a", 14) + rect(970, 520, 40, 160, "#5a3a4a", 14)
    # window on the right with evening
    b += window(1180, 120, 260, 360, sky=("#3a4a68", "#8a8aa0"), rain=False, curtain="#4a2a3a", garden=False) + snow_dots(7, 30, 1186, 126, 1434, 470)
    # plant, small round table with lamp
    b += rug(760, 810, 620, "#4a2a3a")
    b += table(1050, 640, 170, 140, "#3a2a2e") + lamp(1050, 628, .9, "#e8a860")
    b += glow(900, 420, 600, "#ffc873", .18)
    # Anna standing in the middle with extended hand, Levin approaching, Stiva behind
    b += anna(700, 830, 1.38, 1, dress="#2a2030", arm=[(26, 62), (70, 74)], arm2=[(-6, 60), (10, 108)])
    b += levin(360, 830, 1.38, 1, coat="#5a5040", arm=[(14, 64), (66, 76)])
    b += stiva(1010, 830, 1.3, -1, arm=[(14, 60), (-4, 36)])
    b += shadow(700, 832, 90) + shadow(360, 832, 70) + shadow(1010, 832, 70)
    return b


# ---------------------------------------------------------------- 5. the frosty night drive
def frost_night():
    b = vgrad(0, 0, W, 520, "#0e1a30", "#233a5a", "#4a6a8a") + stars(11, 120, 340)
    b += circ(1300, 140, 46, "#f4f0dc") + glow(1300, 140, 220, "#f4f0dc", .35)
    # houses along a snowy street, lit windows, one church with a dome
    r = R(2)
    for i in range(12):
        x = i * 140 - 30; hh = r.uniform(140, 260)
        b += rect(x, 560 - hh, 134, hh + 60, r.choice(["#2a3248", "#323a52", "#3a3a4e"])) + path(f"M{x-6} {560-hh} L{x+67} {560-hh-40} L{x+140} {560-hh} Z", "#e6edf4")
        for k in range(3):
            for j in range(int(hh // 70)):
                b += rect(x + 14 + k * 38, 560 - hh + 24 + j * 62, 20, 30, "#ffc873" if r.random() < .45 else "#2a2e44")
    b += rect(1020, 250, 100, 320, "#d8d2c4") + path("M1010 252 L1070 180 L1130 252 Z", "#4a6a8a") + circ(1070, 164, 22, "#d9a850") + line(1070, 140, 1070, 108, "#d9a850", 4) + rect(1050, 330, 40, 60, "#2a3248")
    # snowy road with sleigh ruts
    b += path("M0 540 L1600 540 L1600 900 L0 900 Z", "#cfd9e6") + path("M0 640 C500 620 1100 620 1600 650 L1600 900 L0 900 Z", "#e4ebf4")
    b += path("M0 780 C500 740 1000 740 1600 790", "none", "#9aa8c0", 6) + path("M0 840 C500 790 1000 790 1600 850", "none", "#9aa8c0", 6)
    # street lamps
    for x in (230, 1180):
        b += rect(x - 4, 420, 8, 220, "#1c1c26") + glow(x, 410, 150, "#ffd890", .6) + rect(x - 12, 392, 24, 32, "#ffe8b0")
    # carriage with lamp, horse with steam, driver on box
    b += carriage(560, 800, 1.1, 1, "#1c2230")
    b += horse(880, 800, .8, 1, "#3a2e2a") + ell(1010, 580, 40, 12, "#e8eef6", op(.6)) + ell(1050, 560, 34, 10, "#e8eef6", op(.4))
    b += man(740, 600, .4, 1, coat="#14101a", hair="#3a2a20", style="short", beard=("#3a2a20", 40), tall=1.0)
    b += "".join(path(f"M{x} {y} q10 -30 -4 -60", "none", "#e8eef6", 5, op(.35)) for x, y in ((1040, 590),))
    b += snow_dots(31, 70, 0, 100, W, 700, .6)
    return b


# ---------------------------------------------------------------- 6. Kitty's labour night: the corridor
def corridor():
    b = rect(0, 0, W, H, "#1a1218")
    # perspective: far wall rect and converging walls/floor
    fx0, fy0, fx1, fy1 = 640, 270, 960, 640
    b += path(f"M0 0 L{fx0} {fy0} L{fx0} {fy1} L0 {H} Z", "#4a3a34") + path(f"M{W} 0 L{fx1} {fy0} L{fx1} {fy1} L{W} {H} Z", "#3a2c2e")
    b += path(f"M0 0 L{W} 0 L{fx1} {fy0} L{fx0} {fy0} Z", "#2a1e22") + path(f"M0 {H} L{W} {H} L{fx1} {fy1} L{fx0} {fy1} Z", "#3a2418")
    b += rect(fx0, fy0, fx1 - fx0, fy1 - fy0, "#5a4638")
    for i in range(1, 9):
        t = i / 9
        yy = fy1 + (H - fy1) * (t * t)
        b += line(fx0 + (0 - fx0) * (t * t), yy, fx1 + (W - fx1) * (t * t), yy, "#00000050", 3)
    # the closed door at the end with a line of light at the bottom
    b += rect(720, 330, 160, 310, "#6a4a30", 4) + rect(730, 340, 60, 130, "#7a5a3a", 3) + rect(810, 340, 60, 130, "#7a5a3a", 3) + rect(730, 490, 60, 130, "#7a5a3a", 3) + rect(810, 490, 60, 130, "#7a5a3a", 3)
    b += circ(860, 490, 6, GOLD) + rect(724, 632, 152, 8, "#ffd890") + glow(800, 640, 200, "#ffc873", .45)
    # left wall: a narrow window with the pale grey dawn
    b += path("M60 150 L260 220 L260 590 L60 700 Z", "#8a9ab0") + path("M60 150 L260 220 L260 300 L60 260 Z", "#a8b4c4") + line(160, 185, 160, 640, "#2a1c1a", 8)
    # right side: a small table with a lamp turned low, burnt candles in a candlestick, a glass
    b += rect(1180, 560, 330, 24, "#4a2e1c", 4) + rect(1200, 584, 20, 280, "#3a2218") + rect(1470, 584, 20, 280, "#3a2218")
    b += lamp(1380, 560, .9, "#a8603c") + glow(1380, 420, 480, "#ffb050", .22)
    b += rect(1240, 540, 12, 20, "#e8dcc0") + rect(1270, 548, 12, 12, "#e8dcc0") + rect(1252, 556, 40, 6, "#b58a42") + glow(1262, 520, 60, "#ffd27a", .3)
    # Levin on a chair, head in hands, seen from the back and side
    b += chair(420, 870, 1.35, "#4a2e1c") + levin(430, 870, 1.3, 1, sit=True, coat="#6a5a44", arm=[(26, 40), (22, 10)], arm2=[(10, 40), (14, 4)], tilt=10)
    b += shadow(470, 872, 100)
    return b


# ---------------------------------------------------------------- 7. the Petersburg salon of Countess Lydia Ivanovna
def salon():
    b = wall("#4a3a52", "#443448", "#2a1a1c", 650)
    # blinds drawn though it is still light out: slits of daylight
    b += window(190, 90, 260, 380, sky=("#e8e0c8", "#f4ecd0"), rain=False, curtain="#2a1c34", garden=False)
    b += rect(176, 76, 288, 330, "#b8a888", 0, op(.95)) + "".join(rect(176, 76 + i * 18, 288, 3, "#8a7a62") for i in range(18)) + rect(176, 396, 288, 8, "#6a5a42")
    b += rect(176, 400, 288, 70, "#e8e0c8", 0, op(.5))
    # icons / small pictures on the wall
    b += rect(700, 100, 120, 160, GOLD, 4) + rect(710, 110, 100, 140, "#3a3a4a") + ell(760, 170, 26, 34, "#d8b08a") + circ(760, 124, 30, "none", 'stroke="#ffd070" stroke-width="3"')
    b += rect(1000, 150, 200, 130, GOLD, 4) + rect(1010, 160, 180, 110, "#4a5a50")
    b += rug(800, 810, 640, "#3a2a50")
    # table with lamps lit and tea
    b += table(800, 590, 380, 170, "#d8d0e0") + lamp(700, 576, .9, "#c8603c") + lamp(910, 576, .8, "#c8603c", False) + cup(780, 590, 1.0) + cup(830, 596, 1.0)
    b += glow(800, 440, 480, "#ffc873", .3)
    # Karenin on a settee, stooped, Lydia on an armchair, long-haired Bezzubov in an armchair, Stiva standing at the door
    b += rect(980, 540, 440, 120, "#6a4a58", 12) + rect(970, 480, 460, 70, "#7a566a", 14)
    b += karenin(1140, 790, 1.34, -1, sit=True, arm=[(14, 70), (-30, 90)])
    b += lydia(520, 790, 1.3, 1, sit=True, seat="#4a3030", dress="#8a7a3a", arm=[(20, 62), (60, 80)])
    b += man(120, 840, 1.25, 1, coat="#3a2a3a", hair="#2a2018", style="long", beard=("#2a2018", 38), arm=[(14, 60), (30, 100)])
    b += stiva(1500, 840, 1.24, -1, arm=[(12, 56), (-14, 30)])
    b += shadow(1140, 792, 120) + shadow(520, 792, 100) + shadow(120, 842, 60) + shadow(1500, 842, 70)
    return b


# ---------------------------------------------------------------- 8. packing to leave
def packing():
    b = wall("#d6c4a0", "#c8b48c", "#6a4a30", 650)
    b += window(1100, 100, 320, 400, sky=("#9ec4dc", "#f2e4c0"), rain=False, curtain="#a8504a", garden=True)
    b += rug(660, 800, 600, "#7a3a38")
    # trunks: open, with dresses spilling out
    def trunk(x, y, sc, col="#6a4a30", lid=True):
        t = rect(-110, -100, 220, 100, col, 8) + rect(-110, -64, 220, 10, "#2a1c14") + rect(-14, -76, 28, 30, GOLD, 4)
        t += "".join(rect(sx, -100, 10, 100, "#2a1c14") for sx in (-84, 74))
        return g(t, x, y, sc)
    b += trunk(300, 800, 1.5) + trunk(980, 760, 1.15, "#7a5a3a")
    b += g(path("M-100 -100 L100 -100 L130 -200 L-70 -200 Z", "#5a3a22") + path("M-70 -200 L130 -200 L130 -214 L-70 -214 Z", "#2a1c14"), 300, 800, 1.5)
    # dresses spilling
    b += path("M220 700 C250 650 330 640 400 690 C420 720 380 740 340 724 C300 740 240 732 220 700 Z", "#c98aa0") + path("M340 690 C380 660 420 670 450 700 C440 730 400 730 370 720 Z", "#e8e0d0")
    b += path("M1010 640 C1040 600 1110 610 1130 650 C1120 680 1070 676 1040 664 Z", "#2a2030")
    # hat boxes and a red reticule on the bench
    b += ell(1260, 720, 70, 20, "#8a5a3a") + rect(1190, 640, 140, 80, "#a8784a", 8) + ell(1260, 640, 70, 20, "#b8885a")
    b += rect(520, 590, 70, 60, "#b8282a", 14) + path("M522 592 Q555 556 588 592", "none", "#7a1a1c", 5)
    # a small table with beefsteak, Vronsky seated at it, reading a letter, back left
    b += table(740, 560, 280, 150, "#f2ecda") + plate(740, 566, "#8a4a2a", 1.0) + cup(840, 562, 1.0)
    b += chair(560, 760, 1.35) + vronsky(560, 760, 1.28, 1, sit=True, arm=[(20, 70), (70, 80)])
    b += anna(900, 850, 1.38, -1, dress="#d6b0a8", arm=[(20, 60), (-20, 90)], arm2=[(-4, 60), (-30, 100)])
    b += woman(1180, 860, 1.12, -1, dress="#6a7a8a", hair="#3a2a24", style="scarf", arm=[(14, 60), (-10, 96)])
    b += shadow(900, 852, 90) + shadow(1180, 862, 70)
    return b


# ---------------------------------------------------------------- 9. Anna alone at dusk, the candle
def candle_window():
    b = rect(0, 0, W, H, "#1a1420")
    # a dark room, a large window with the last greenish dusk
    b += rect(700, 90, 420, 560, "#2a1e22", 6) + vgrad(722, 112, 376, 516, "#2a3a58", "#6a6a8a", "#c8946a") + line(910, 112, 910, 628, "#1a1218", 14) + line(722, 330, 1098, 330, "#1a1218", 12)
    # courtyard roofs and a bare tree in the window
    b += path("M722 628 L722 540 L820 500 L900 540 L980 490 L1098 546 L1098 628 Z", "#1e2438") + path("M780 628 Q790 520 800 430 M790 520 Q830 480 850 440 M792 470 Q760 440 740 410", "none", "#14101a", 6)
    b += rect(1090, 90, 20, 560, "#14101a", 0, op(.0))
    b += rect(620, 620, 600, 30, "#2a1a1c", 4)
    # curtains, heavy, dark
    for fx, d in ((700, 1), (1120, -1)):
        b += path(f"M{fx-d*60} 70 L{fx+d*80} 70 C{fx+d*60} 300 {fx+d*40} 450 {fx+d*90} 720 L{fx-d*70} 720 Z", "#3a2030")
    # floor and a table on the left with a candle burning low and a folded telegram
    b += vgrad(0, 700, W, 200, "#2a1a1c", "#100a0e") + rug(400, 830, 520, "#4a2430")
    b += rect(200, 620, 420, 24, "#4a2e1c", 4) + rect(230, 644, 20, 220, "#2a1a14") + rect(570, 644, 20, 220, "#2a1a14")
    b += path("M380 618 L470 604 L486 622 L396 636 Z", "#e8e0cc") + path("M380 618 L433 628 L486 622", "none", "#b8b0a0", 2)
    b += candle(300, 620, 1.5)
    b += glow(300, 560, 440, "#ffb860", .28)
    # sofa edge
    b += rect(1260, 560, 340, 140, "#3a2434", 14) + rect(1250, 500, 350, 80, "#4a2c40", 16)
    # Anna from behind, at the window: dark dress, dark curly hair, one hand on the sill
    r = R(4)
    a = path("M-34 -300 C-70 -240 -70 -100 -80 0 L84 0 C76 -100 70 -240 36 -300 Z", "#1c1620") + path("M-34 -300 C-6 -322 20 -322 36 -300 L30 -270 L-26 -270 Z", "#1c1620")
    a += rect(-14, -330, 28, 34, "#c8a088") + ell(0, -360, 30, 36, "#14101a") + "".join(circ(r.uniform(-26, 26), -r.uniform(344, 392), r.uniform(8, 13), "#14101a") for _ in range(14))
    a += path("M-30 -284 C-52 -240 -40 -200 -10 -180", "none", "#1c1620", 20) + path("M30 -280 C60 -240 80 -210 110 -210", "none", "#1c1620", 20) + circ(112, -210, 9, "#c8a088")
    b += g(a, 900, 790, 1.5, 1) + shadow(900, 792, 130)
    b += rect(780, 640, 250, 14, "#2a1a1c", 3)
    return b


# ---------------------------------------------------------------- 10. Moscow street after rain
def moscow_street():
    b = vgrad(0, 0, W, 460, "#a8cce0", "#dce8ea", "#f6ecd0") + cloud_(260, 120, 1.0) + cloud_(1180, 90, .8)
    r = R(6)
    # far buildings and church domes with shining iron roofs
    for i in range(14):
        x = i * 128 - 30; hh = r.uniform(120, 230)
        b += rect(x, 470 - hh, 124, hh + 60, r.choice(["#d6c4a0", "#c8b28c", "#e0d4b4", "#c2a888", "#b8c0a8"])) + path(f"M{x-8} {470-hh} L{x+62} {470-hh-40} L{x+132} {470-hh} Z", r.choice(["#7a8a98", "#8a9aa6", "#6a7a8a"]))
        for k in range(3):
            b += rect(x + 14 + k * 38, 470 - hh + 28, 20, 34, "#4a5468")
    for cx, h0 in ((300, 200), (1260, 150)):
        b += rect(cx - 40, 470 - h0, 80, h0 + 30, "#efe6d2") + path(f"M{cx-52} {470-h0} Q{cx} {470-h0-110} {cx+52} {470-h0} Z", "#3a7a8a") + circ(cx, 470 - h0 - 108, 10, GOLD) + line(cx, 470 - h0 - 118, cx, 470 - h0 - 150, GOLD, 4)
    b += rect(1250, 470 - 150, 20, 8, GOLD)
    # wet cobbled street in perspective, with sky reflection
    b += path("M0 470 L1600 470 L1600 900 L0 900 Z", "#7a7a84") + path("M0 520 C400 500 900 500 1600 530 L1600 900 L0 900 Z", "#8a8a94")
    b += ell(800, 640, 560, 70, "#c8dce8", op(.45)) + ell(380, 780, 300, 36, "#c8dce8", op(.4)) + ell(1220, 820, 320, 40, "#c8dce8", op(.4))
    rr = R(9)
    for row in range(18):
        yy = 540 + row * row * 1.1 + row * 4; sc = .45 + row * .085
        x = -rr.uniform(0, 80) * sc
        while x < W + 80:
            w_ = 62 * sc * rr.uniform(.8, 1.15)
            b += ell(x + w_ / 2, yy, w_ / 2, 12 * sc, rr.choice(["#7a7a84", "#6a6a74", "#9a9aa4", "#868690"]), 'stroke="#4a4a54" stroke-width="2" opacity=".85"')
            x += w_ + 6 * sc
    # shops on both sides with striped awnings (no lettering), drawn large at left and right
    for x, d in ((0, 1), (1600, -1)):
        for k in range(3):
            xx = x + d * k * 190; yy = 360 + k * 70
            col = (("#c04a3a", "#e8e0cc"), ("#3a6a8a", "#e8e0cc"), ("#5a8a4a", "#e8e0cc"))[k]
            b += rect(min(xx, xx + d * 180), yy, 180, 330 - k * 40, "#d6c4a0") + rect(min(xx, xx + d * 180) + 20, yy + 90, 140, 130 - k * 20, "#6a8aa0")
            for s_ in range(6):
                b += rect(min(xx, xx + d * 180) + s_ * 30, yy + 40, 30, 46, col[s_ % 2], 0)
    # horses and carriage with Anna in the corner: grey pair
    b += carriage(520, 780, .95, 1, "#2a3a4a", lit=False)
    b += ell(420, 600, 44, 30, "#2a2030") + ell(424, 554, 20, 24, "#e4b89a") + path("M404 556 C396 520 440 512 446 548 C436 538 420 536 410 556 Z", "#1c141a") + circ(404, 520, 12, "#1c141a")
    b += horse(900, 790, .78, 1, "#a8a8b0") + horse(1090, 770, .74, 1, "#8e8e98")
    b += shadow(520, 784, 220) + shadow(900, 792, 160)
    # a wet pavement, passers-by with umbrellas folded; a boy hawker with a tray
    b += man(1380, 700, .5, -1, coat="#4a3a2a", hair="#3a2a1a", beard=("#3a2a1a", 40)) + woman(200, 640, .46, 1, dress="#7a4a3a", hair="#3a2a24", style="scarf")
    b += man(1210, 660, .4, -1, coat="#3a3a4a", hair="#2a2020") + rect(1176, 560, 60, 8, "#c8a070")
    return b

def cloud_(x, y, s, col="#fbf6ea"):
    return g(ell(0, 0, 150, 30, col) + ell(-50, -24, 70, 34, col) + ell(40, -32, 80, 40, col) + ell(100, -10, 60, 26, col), x, y, s, 1, op(.92))


# ---------------------------------------------------------------- 11. the station platform at dusk
def platform():
    b = vgrad(0, 0, W, 560, "#2a3050", "#8a5a62", "#e0a070") + stars(14, 40, 200)
    # far town glimmer and station buildings
    b += path("M0 470 L1600 470 L1600 520 L0 520 Z", "#241c2c")
    b += "".join(rect(x, 440 - (x * 7 % 60), 70, 90, "#1c1624") + rect(x + 14, 466, 14, 18, "#ffc873") for x in range(40, 700, 130))
    # station building on the left: low, with a lit window and a clock face (no numerals: plain dial)
    b += rect(0, 300, 380, 280, "#4a3a44") + path("M-20 300 L190 230 L400 300 Z", "#2e2430") + rect(40, 380, 80, 110, "#ffc873") + rect(150, 380, 80, 110, "#ffc873") + rect(260, 380, 80, 110, "#3a2e3a")
    b += glow(80, 430, 140, "#ffc873", .5) + glow(190, 430, 140, "#ffc873", .5)
    b += circ(190, 276, 26, "#efe6d2") + line(190, 276, 190, 258, INK, 3) + line(190, 276, 202, 280, INK, 3)
    # rails, in perspective, going right-to-far, with sleepers; ballast
    b += path("M0 560 L1600 520 L1600 640 L0 700 Z", "#3a3238")
    for i in range(30):
        t = i / 30
        x = 1600 - t * 1600
        y1 = 520 + t * 40; y2 = 640 + t * 60
        b += line(x, y1 + 6, x - 24 + 0, y2 - 6, "#2a2024", 6)
    b += line(0, 592, 1600, 556, "#7a7480", 5) + line(0, 668, 1600, 612, "#7a7480", 5)
    # oncoming train lights, far right: a big headlamp and signal lamps, red and green
    b += glow(1480, 560, 340, "#fff4c8", .65) + circ(1480, 560, 24, "#fffbe0") + path("M1480 560 L1000 600 L1000 560 Z", "#fff4c8", None, 0, op(.12))
    b += rect(1400, 504, 160, 100, "#14101a", 8, op(.9)) + circ(1424, 512, 10, "#ffe8a0")
    b += rect(1070, 340, 10, 220, "#1c1624") + circ(1075, 360, 15, "#d02a2a") + glow(1075, 360, 100, "#ff4040", .5) + circ(1075, 400, 12, "#2a8a4a") + glow(1075, 400, 70, "#40ff80", .3)
    # the wooden platform in the near foreground, edge toward the rails
    b += path("M0 700 L1600 640 L1600 900 L0 900 Z", "#6a4a34") + path("M0 700 L1600 640 L1600 660 L0 726 Z", "#9a7a54")
    for i in range(1, 12):
        b += line(i * 150 - 80, 726 + (1600 - i * 150) * 0.0, i * 150 - 200, 900, "#3a2618", 4, op(.55))
    b += line(0, 780, 1600, 740, "#00000030", 3) + line(0, 840, 1600, 810, "#00000030", 3)
    # a single lantern on a post, glowing
    b += rect(560, 380, 12, 440, "#1c1624") + rect(542, 350, 48, 52, "#ffe8b0", 6) + glow(566, 376, 300, "#ffc873", .6) + path("M536 350 L566 326 L596 350 Z", "#1c1624")
    # tiny Anna in black seen from behind, far on the platform near the lantern, a bench near
    b += g(path("M-14 -80 C-24 -50 -26 -20 -28 0 L28 0 C26 -20 22 -50 14 -80 Z", "#14101a") + circ(0, -96, 12, "#14101a"), 700, 745, .9)
    b += shadow(700, 746, 40)
    # the red reticule on the platform edge in the foreground
    b += rect(1030, 692, 56, 46, "#c02a2c", 12) + path("M1036 696 Q1058 662 1080 696", "none", "#7a1a1c", 5) + ell(1058, 740, 32, 6, "#00000050")
    return b


ITEMS = [
 dict(name="p7_moscow_house", fn=moscow_room, part="7.I", para=1, alt="Winter evening in the rented Moscow house: a lamp on the round table, a stove of white tiles, Kitty sewing small clothes while Levin stands watching.",
      fig=None, art_part=True),
 dict(name="p7_concert", fn=concert, part="7.V", para=1, alt="A packed concert hall with chandeliers and a small orchestra on the stage; Levin and Katavasov sit in the front rows listening.",
      fig={"caption": "The afternoon concert", "caption_ru": "Дневной концерт"}, art_part=False),
 dict(name="p7_club", fn=club, part="7.VII", para=1, alt="The Moscow club dining hall with columns, chandeliers and white tables; Oblonsky and Levin sit across a table with wine and plates.",
      fig={"caption": "Dinner at the club", "caption_ru": "Обед в клубе"}, art_part=False),
 dict(name="p7_anna_drawing_room", fn=anna_room, part="7.X", para=1, alt="Anna's lamplit drawing room with her portrait over the sofa; she holds out a hand to Levin while Oblonsky looks on.",
      fig={"caption": "Anna receives Levin", "caption_ru": "Анна принимает Левина"}, art_part=False),
 dict(name="p7_frosty_drive", fn=frost_night, part="7.XI", para=1, alt="A frosty Moscow night: a closed carriage with a lit lamp behind a steaming horse drives down a snowy street beneath stars and a pale moon.",
      fig={"caption": "Home through the frost", "caption_ru": "Домой сквозь мороз"}, art_part=False),
 dict(name="p7_corridor_night", fn=corridor, part="7.XV", para=1, alt="A night corridor with a closed door and a line of light beneath it; Levin sits on a chair with his head in his hands, burnt candles on a table.",
      fig={"caption": "Waiting outside the door", "caption_ru": "У закрытой двери"}, art_part=False),
 dict(name="p7_lydia_salon", fn=salon, part="7.XXI", para=5, alt="A small Petersburg drawing room with the blinds drawn and lamps lit; Karenin, the Countess and a long-haired guest sit at tea as Oblonsky arrives.",
      fig={"caption": "The Countess's drawing room", "caption_ru": "Гостиная графини"}, art_part=False),
 dict(name="p7_packing", fn=packing, part="7.XXV", para=1, alt="A bright room full of open trunks and spilling dresses; Anna stands among them while Vronsky sits eating at a small table and a maid waits.",
      fig={"caption": "Preparing to leave", "caption_ru": "Сборы к отъезду"}, art_part=False),
 dict(name="p7_candle_window", fn=candle_window, part="7.XXVII", para=1, alt="Dusk in a dark room: Anna, seen from behind, stands at the window; a candle burns low on a table beside a folded telegram.",
      fig={"caption": "Anna alone at the window", "caption_ru": "Анна одна у окна"}, art_part=False),
 dict(name="p7_moscow_street", fn=moscow_street, part="7.XXVIII", para=1, alt="A bright Moscow street after morning rain: wet cobbles, shining iron roofs, domes and awnings; a carriage with a grey pair carries Anna.",
      fig={"caption": "Through Moscow after the rain", "caption_ru": "По Москве после дождя"}, art_part=False),
 dict(name="p7_platform", fn=platform, part="7.XXXI", para=1, alt="A wooden station platform at dusk with one lantern, signal lights and the headlamp of an oncoming train; a red bag lies at the edge of the platform.",
      fig={"caption": "The station at dusk", "caption_ru": "Станция в сумерках"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({"name": it["name"], "part": it["part"], "para": it["para"], "alt": it["alt"], "fig": it["fig"], "art_part": it["art_part"]})
    json.dump(meta, open("art_meta_p7.json", "w"), ensure_ascii=False, indent=1)
    print(len(ITEMS), "pictures")

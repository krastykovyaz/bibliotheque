#!/usr/bin/env python3
"""The Brothers Karamazov, segment 02 (3.I-4.III): eight illustrations."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

def pine(x, base, h, col="#2c4a34", seed=1):
    r = R(seed)
    b = rect(x - 8, base - h * .25, 16, h * .25, "#2e2018")
    for i in range(6):
        t = i / 6
        w = h * (.30 - .04 * i)
        yy = base - h * (.18 + .13 * i)
        b += path(f"M{x-w:.0f} {yy:.0f} L{x:.0f} {yy-h*.30:.0f} L{x+w:.0f} {yy:.0f} Z", col if i % 2 else "#355a3c")
    return b

def wattle(x0, x1, y, h, col="#8a6a3c", dark="#5a4326"):
    b = ""
    for x in range(int(x0), int(x1), 26):
        b += rect(x, y - h, 7, h, dark)
    for k in range(4):
        yy = y - h + 10 + k * h / 4.4
        b += path(f"M{x0} {yy:.0f} " + " ".join(f"q13 {-9 if i%2 else 9} 26 0" for i in range(int((x1 - x0) / 26))), "none", col, 8)
    return b

def plank_fence(x0, x1, y, h, col="#8d7a58"):
    b = ""
    for x in range(int(x0), int(x1), 30):
        b += rect(x, y - h, 26, h, col) + path(f"M{x} {y-h} l13 -14 l13 14 Z", col)
    return b + rect(x0, y - h * .7, x1 - x0, 10, "#5a4a30") + rect(x0, y - h * .25, x1 - x0, 10, "#5a4a30")

def sky_day(c=("#8fb6d6", "#c5dbe3", "#efe6c8")):
    return vgrad(0, 0, W, 560, *c)

def clouds(seed, n=5, y0=60, y1=260, col="#fbf6ea", o=.8):
    r = R(seed); b = ""
    for _ in range(n):
        x, y = r.uniform(80, W - 80), r.uniform(y0, y1)
        for k in range(4):
            b += ell(x + k * 48 - 70, y + r.uniform(-10, 10), r.uniform(50, 80), r.uniform(18, 28), col, op(o))
    return b

def town_far(y, col="#8a8478", seed=2):
    r = R(seed); b = ""
    x = -20
    while x < W:
        w = r.uniform(50, 110); h = r.uniform(30, 70)
        b += rect(x, y - h, w, h, col) + path(f"M{x-6} {y-h} L{x+w/2:.0f} {y-h-24} L{x+w+6:.0f} {y-h} Z", "#7a5a50")
        x += w + r.uniform(0, 30)
    # a cathedral
    b += rect(1180, y - 110, 70, 110, "#d8d0bc") + path("M1170 " + str(y - 110) + f" Q1215 {y-190} 1260 {y-110} Z", "#4a6a8a") + rect(1212, y - 215, 6, 28, "#c79a4a") + circ(1215, y - 218, 8, "#c79a4a")
    return b

def window_lit(x, y, w, h, sky=("#1c2540", "#2e3a5a")):
    return window(x, y, w, h, sky, rain=False, garden=False, curtain="#6e2a34")

def stone_lamp_floor(fy=660):
    return ""

# 1 ---------------------------------------------------- the house, the lodge, the garden
def house_lodge():
    b = sky_day() + clouds(3, 4) + hill(520, "#9ab08a", 4, 18) + hill(560, "#7e9a6c", 5, 14)
    b += town_far(540, "#a89e8a", 7)
    b += rect(0, 560, W, 340, "#8a9a5c") + vgrad(0, 560, W, 340, "#8ea35e", "#5f7a40")
    b += tufts(3, 570, 700, 40, "#5a7a3a")
    # garden trees behind
    for i, (x_, h) in enumerate(((120, 280), (330, 240), (1240, 300), (1450, 260), (1560, 220))):
        b += tree(x_, 600, h, "#3a2a1c", ("#4a7a3c", "#5a8a44", "#3a6a34"), 20 + i)
    # bath-house far right
    b += rect(1280, 480, 130, 100, "#7a5a3c") + path("M1264 484 L1345 430 L1426 484 Z", "#4a3a2a") + rect(1330, 520, 30, 60, "#2a1c14")
    # the main house: one storey with a mezzanine, grey wood, red roof
    b += rect(320, 380, 560, 220, "#a69a80") + "".join(rect(320, 380 + k * 22, 560, 3, "#8a7e66") for k in range(10))
    b += path("M296 384 L470 296 L730 296 L904 384 Z", "#8c4a3a") + rect(500, 220, 160, 82, "#a69a80") + path("M482 224 L580 168 L678 224 Z", "#8c4a3a") + rect(552, 244, 56, 44, "#4a4a58")
    for dx in (350, 430, 640, 730, 800):
        b += rect(dx, 440, 50, 78, "#e8c070") if dx in (430, 730) else rect(dx, 440, 50, 78, "#4a5060")
        b += line(dx + 25, 440, dx + 25, 518, "#a69a80", 4) + rect(dx - 6, 430, 62, 10, "#6a5a40")
    b += rect(560, 470, 70, 130, "#4a3024") + rect(548, 460, 94, 14, "#6a5a40") + rect(540, 596, 110, 18, "#7a6a50")
    # the lodge (a small log house) on the right
    b += rect(960, 450, 240, 150, "#8a7458") + "".join(rect(960, 450 + k * 21, 240, 3, "#6a5640") for k in range(7))
    b += path("M944 454 L1080 380 L1216 454 Z", "#5a4a3a") + rect(1010, 490, 46, 70, "#e8c070", 0) + rect(1100, 500, 50, 100, "#3a2a20") + line(1033, 490, 1033, 560, "#8a7458", 4)
    b += rect(1000, 560, 80, 12, "#6a5640")
    # fence and gate in front
    b += plank_fence(0, 440, 700, 96) + plank_fence(740, 1600, 700, 96)
    b += rect(440, 600, 20, 100, "#5a4a30") + rect(720, 600, 20, 100, "#5a4a30") + rect(440, 596, 300, 12, "#5a4a30") + rect(460, 640, 260, 60, "#7a6a4c", 0, op(.0))
    # path to the door and the street
    b += path("M560 600 L620 600 L720 900 L420 900 Z", "#b8a67c") + vgrad(0, 700, W, 200, "#b49c6c", "#8a7650")
    b += path("M470 700 L710 700 L720 900 L440 900 Z", "#b8a67c", "", 0, op(.0))
    b += rect(460, 700, 260, 6, "#b49c6c")
    # people: Grigory at the gate, Marfa with a basket in the yard, a priest-like visitor tiny not needed
    b += grigory(380, 800, 0.95, 1, arm=[(20, 50), (40, 100)])
    b += marfa(1050, 655, 0.7, -1)
    # hen and chickens in the yard
    for hx, hy in ((870, 640), (910, 650), (840, 656)):
        b += ell(hx, hy - 10, 14, 10, "#c9702c") + circ(hx + 12, hy - 20, 6, "#c9702c") + line(hx - 4, hy, hx - 4, hy + 10, "#5a3a1c", 2)
    b += tufts(9, 760, 880, 18, "#5f7a40")
    return b

# 2 ---------------------------------------------------- Dmitri over the fence
def fence_lane():
    b = sky_day(("#7fb0d8", "#bcd8e2", "#f1e8c8")) + clouds(11, 4) + hill(430, "#8aa87a", 3, 14)
    for i, (x_, h) in enumerate(((160, 320), (520, 260), (1180, 340), (1450, 280))):
        b += tree(x_, 560, h, "#3a2a1c", ("#4a7a3c", "#5a8a44", "#3a6a34"), 30 + i)
    b += rect(0, 520, W, 380, "#7e9a50") + vgrad(0, 560, W, 340, "#9a9a58", "#6a7a40")
    b += tufts(5, 530, 640, 30, "#5a7a3a")
    # the roof of Fyodor's house peeps behind
    b += rect(40, 360, 330, 160, "#a69a80") + path("M16 364 L130 290 L290 290 L394 364 Z", "#8c4a3a")
    b += dmitri(930, 625, 1.3, -1, coat="#2e2a36", arm=[(34, -50), (66, -112)], arm2=[(-70, 12), (-120, 60)])
    b += wattle(560, 1600, 700, 120) + wattle(0, 560, 700, 120)
    # lane
    b += vgrad(0, 700, W, 200, "#b8a47c", "#8f7a54") + tufts(6, 720, 880, 16, "#6a7a3a")
    b += rect(0, 700, W, 8, "#5a4326")
    b += alyosha(430, 860, 1.5, 1, arm=[(26, 60), (50, 108)])
    # a bird
    b += path("M1100 150 q14 -14 28 0 q14 -14 28 0", "none", "#3a3a3a", 3)
    return b

# 3 ---------------------------------------------------- the arbor
def arbor():
    b = vgrad(0, 0, W, 900, "#5a7a46", "#6e9050", "#8aa058")
    r = R(4)
    for _ in range(90):
        b += ell(r.uniform(0, W), r.uniform(0, 330), r.uniform(40, 90), r.uniform(20, 40), r.choice(["#3f6a34", "#4e7a3c", "#5a8a44", "#33582c"]), op(.8))
    b += glow(800, 360, 700, "#ffe9a8", .35)
    # lattice of the arbor, an old rustic gazebo of lathes
    b += rect(120, 150, 1360, 24, "#6a4a2c") + rect(150, 170, 40, 600, "#6a4a2c") + rect(1410, 170, 40, 600, "#6a4a2c")
    for x in range(200, 1400, 70):
        b += line(x, 174, x + 30, 330, "#7a5a36", 8, op(.9))
    b += rect(150, 720, 1300, 180, "#7a6a4c") + vgrad(150, 720, 1300, 180, "#8a7654", "#5a4a34")
    # distant garden through the opening: a bit of the house wall with a lit window
    b += rect(560, 380, 180, 190, "#a69a80") + rect(760, 400, 70, 90, "#e8c070") + path("M540 384 L650 330 L760 384 Z", "#8c4a3a")
    # a round table and benches
    b += rect(150, 590, 1300, 18, "#6a4a2c") + rect(150, 560, 1300, 10, "#6a4a2c", 0, op(.0))
    b += rect(580, 618, 440, 20, "#7a5a36", 8) + rect(760, 638, 80, 160, "#4a301c") + rect(580, 600, 440, 20, "#8a6a40", 6)
    # figures sit on benches, table in front
    b += dmitri(300, 730, 2.0, 1, sit=True, seat="#6a4a2c", arm=[(30, 40), (92, 20)], arm2=[(10, 70), (50, 120)])
    b += alyosha(1300, 730, 2.0, -1, sit=True, seat="#6a4a2c", arm=[(14, 70), (4, 130)])
    b += rect(560, 575, 480, 22, "#8a6a40", 6) + rect(780, 597, 40, 170, "#4a301c")
    # bottle, glass, a plate of berries on the table
    b += rect(650, 480, 30, 96, "#2e4a2a", 6) + rect(658, 455, 14, 30, "#2e4a2a") + rect(654, 440, 22, 16, "#7a1a1a") + rect(656, 520, 18, 36, "#c9a050", 0, op(.8))
    b += path("M730 520 L770 520 L760 575 L740 575 Z", "#e8f0e4", "", 0, op(.7)) + ell(750, 520, 20, 6, "#a8601c")
    b += plate(900, 578, "#a8284a", .8)
    b += rect(150, 840, 1300, 60, "#5f7a40", 0, op(.0)) + tufts(8, 860, 890, 16, "#5f7a40")
    return b

# 4 ---------------------------------------------------- Fyodor's dinner table
def dinner():
    b = wall("#8a6a48", "#7a5a3c", "#4a2a1c", 640)
    b += window_lit(1120, 130, 250, 330, ("#2a3558", "#4a4a68"))
    b += frame(180, 150, 190, 130, "#5a5a48") + frame(430, 130, 120, 160, "#4a4a50")
    b += rug(800, 800, 560, "#6e2a2c")
    # the stove corner far left
    b += rect(30, 280, 90, 370, "#d9d2bc") + rect(30, 280, 90, 18, "#a89c80")
    b += smerdyakov(640, 640, 1.45, 1, arm=[(26, 60), (60, 90)])
    b += fyodor(470, 735, 1.5, 1, sit=True, seat="#5a3a24", coat="#7a3a44", arm=[(30, 50), (84, 30)], arm2=[(18, 70), (60, 100)])
    b += ivan(1130, 735, 1.5, -1, sit=True, seat="#5a3a24", arm=[(12, 70), (0, 128)])
    b += grigory(1480, 710, 1.45, -1, coat="#3a3046", arm=[(18, 60), (30, 110)])
    b += table(800, 570, 780, 190, "#efe8d4")
    b += samovar(840, 572, .9) + plate(560, 590, "#b8602c", 1.0) + plate(1060, 590, "#c89048", 1.0) + cup(690, 586, 1.1)
    b += rect(940, 492, 24, 90, "#2e4a2a", 6) + rect(946, 470, 12, 26, "#2e4a2a") + glass_row()
    b += lamp(800, 568, 1.0, "#c8603c")
    return b

def glass_row():
    return "".join(path(f"M{1000+i*40} 530 L{1024+i*40} 530 L{1018+i*40} 570 L{1006+i*40} 570 Z", "#e8f0e4", "", 0, op(.7)) for i in range(2))

# 5 ---------------------------------------------------- Dmitri bursts in
def burst_in():
    b = wall("#7e6244", "#6e5438", "#3a2216", 650)
    b += rug(740, 820, 620, "#5a2a2c")
    b += frame(150, 140, 200, 140, "#4a5a50") + frame(1040, 120, 180, 150, "#5a5a48")
    # open doorway on the right: a dark hall
    b += rect(1260, 170, 260, 490, "#1a1216") + rect(1244, 154, 292, 20, "#4a301c") + rect(1244, 154, 18, 506, "#4a301c") + rect(1520, 154, 18, 506, "#4a301c")
    b += glow(1390, 420, 380, "#ffc873", .18)
    b += path("M1244 154 L1180 190 L1180 660 L1244 650 Z", "#5a3a26")  # the open door leaf
    # table with the lamp, overturned chair
    b += table(520, 570, 560, 190, "#efe8d4") + lamp(520, 566, 1.05) + cup(380, 584, 1.0) + plate(660, 584, "#b8602c", .9)
    b += rect(250, 620, 130, 16, "#5a3a24", 6) + path("M250 620 L170 700 L190 716 L270 640", "#5a3a24")
    b += line(180, 700, 190, 716, "#3a281a", 14)
    # Dmitri in the doorway, hands raised; Grigory and Smerdyakov grappling at his side
    b += dmitri(1390, 665, 1.6, -1, arm=[(30, -30), (44, -64)], arm2=[(-24, 40), (-40, 90)])
    b += grigory(1230, 700, 1.5, -1, arm=[(30, 30), (70, 70)], coat="#3a3046")
    b += smerdyakov(1500, 690, 1.45, -1, arm=[(26, 40), (-20, 80)])
    # Fyodor cowering, Ivan and Alyosha holding him back
    b += fyodor(780, 730, 1.5, 1, coat="#7a3a44", arm=[(26, 20), (56, -20)], arm2=[(-10, 40), (20, 60)])
    b += ivan(960, 735, 1.5, -1, arm=[(30, 20), (-10, 60)])
    b += alyosha(220, 735, 1.5, 1, arm=[(26, 40), (60, 20)])
    return b

# 6 ---------------------------------------------------- Katerina Ivanovna's drawing room
def katerina_room():
    b = wall("#6e7a68", "#5e6a58", "#3a2418", 650)
    b += window(110, 140, 270, 340, ("#e8d0a0", "#f4e4c0"), rain=False, curtain="#7a2a3a")
    b += frame(520, 130, 200, 150, "#5a5a48") + frame(780, 120, 130, 170, "#4a5a60")
    b += rug(800, 820, 640, "#7a2a34")
    # portière on the right
    b += path("M1250 120 L1560 120 L1560 660 L1250 660 L1300 400 Z", "#6a2a3a") + "".join(line(1270 + k * 40, 130, 1300 + k * 40, 650, "#4a1a28", 5, op(.5)) for k in range(7))
    b += rect(1230, 100, 340, 20, GOLD, 6)
    # sofa
    b += rect(400, 470, 520, 190, "#5a3a4a", 14) + rect(380, 560, 560, 100, "#7a4a5c", 16) + rect(370, 520, 40, 140, "#7a4a5c", 14) + rect(910, 520, 40, 140, "#7a4a5c", 14)
    b += table(300, 580, 260, 160, "#e9dcbc") + lamp(300, 576, .85, "#c8603c")
    b += alyosha(200, 770, 1.55, 1, sit=True, seat="#5a3a24", arm=[(18, 70), (0, 130)])
    b += katerina(640, 710, 1.75, 1, arm=[(26, 50), (70, 20)], arm2=[(-10, 60), (10, 120)])
    b += grushenka(1130, 710, 1.7, -1, arm=[(22, 60), (40, 112)])
    b += table(1000, 600, 220, 150, "#e9dcbc")[0:0]
    return b

# 7 ---------------------------------------------------- the hermitage at dawn (Book IV opener)
def hermitage():
    b = vgrad(0, 0, W, 600, "#35406a", "#a8788a", "#f0b88a") + glow(1100, 520, 520, "#ffd8a0", .55)
    b += clouds(21, 4, 80, 300, "#e8b8a0", .6) + hill(520, "#4a5a6a", 3, 22) + hill(570, "#364a4c", 6, 16)
    b += rect(0, 580, W, 320, "#364a3a") + vgrad(0, 580, W, 320, "#3e5a40", "#1e3226")
    # monastery wall and church behind
    b += rect(0, 540, W, 70, "#d8d0b8") + rect(0, 530, W, 14, "#8a4a3a")
    for x in range(40, W, 160): b += rect(x, 560, 80, 14, "#c0b89c", 0, op(.6))
    b += rect(780, 330, 220, 210, "#ece4d0") + path("M770 330 Q890 250 1010 330 Z", "#4a6a8a") + rect(880, 230, 20, 36, "#c79a4a") + rect(872, 238, 36, 6, "#c79a4a") + circ(890, 330, 4, "#fff")
    b += rect(860, 400, 60, 140, "#4a3a3a") + path("M860 400 Q890 360 920 400 Z", "#4a3a3a")
    # the elder's hermitage cell: a low house with a lit window, left
    b += rect(220, 440, 360, 150, "#c8b88c") + path("M196 444 L400 360 L604 444 Z", "#6a4a3a") + rect(290, 490, 70, 80, "#ffc873") + glow(325, 530, 200, "#ffc873", .6) + line(325, 490, 325, 570, "#8a6a3a", 4) + rect(450, 500, 60, 90, "#4a3a2a")
    # pines
    for i, (x_, h) in enumerate(((90, 460), (640, 400), (1180, 480), (1400, 420), (1530, 380))):
        b += pine(x_, 640 + (i % 2) * 20, h, "#243c2c", i)
    # a path through the grass
    b += path("M560 600 Q700 700 760 780 L1000 900 L560 900 Z", "#7a6a50", "", 0, op(.0)) + path("M500 600 L600 600 L900 900 L520 900 Z", "#6e5e46")
    b += tufts(14, 640, 880, 30, "#4a6a40")
    # Alyosha going away along the path, Father Ferapont by the cell door
    b += alyosha(700, 790, 1.35, 1, arm=[(14, 70), (4, 130)])
    b += ferapont(480, 600, 0.8, 1) + monk(1250, 640, 0.9, -1) + monk(1320, 650, 0.85, -1)
    b += rect(0, 700, W, 3, "#000", 0, op(.0))
    return b

# 8 ---------------------------------------------------- the boys at the ditch
def boys_ditch():
    b = sky_day(("#86b4d8", "#c4dbe4", "#f2e8c8")) + clouds(31, 4) + hill(420, "#8ca87c", 8, 16)
    b += town_far(470, "#a29a86", 9)
    b += rect(0, 470, W, 430, "#8a9a58") + vgrad(0, 470, W, 430, "#94a85e", "#6a8044")
    b += tufts(4, 480, 560, 20, "#5a7a3a")
    # the ditch/stream across the middle, a plank over it
    b += path("M0 620 C300 590 700 640 1000 610 S1500 600 1600 620 L1600 700 C1300 710 1000 720 700 705 S200 700 0 710 Z", "#5a7a98") + path("M0 640 C300 612 700 660 1000 632 S1500 622 1600 640", "none", "#b8d4e0", 4, op(.6))
    b += rect(940, 596, 230, 24, "#7a5a36", 4) + rect(940, 620, 230, 8, "#4a321e")
    # boys across the ditch, throwing; Ilyusha small and alone on this side behind the ditch
    b += tree(1450, 520, 300, "#3a2a1c", ("#4a7a3c", "#5a8a44", "#3a6a34"), 41)
    for x_, sc, arm, hr in ((200, .62, [(30, -40), (66, -90)], "#5a3a24"), (330, .6, [(20, 40), (50, 10)], "#a07a3a"), (470, .66, [(30, -50), (70, -100)], "#2a1c14"),
                            (620, .6, [(24, 40), (58, 76)], "#7a5a3a"), (730, .58, [(30, -30), (60, -80)], "#c0a060")):
        b += man(x_, 610 + (x_ % 40), sc, 1, coat="#5a5e6a", trousers="#2a2a34", hair=hr, wide=.85, arm=arm)
    # flying stones
    for i, (sx, sy) in enumerate(((330, 520), (470, 500), (560, 540), (760, 560), (840, 600))):
        b += ell(sx + 60, sy + 20 + (i % 2) * 10, 11, 8, "#8a8780") + line(sx + 10, sy + 14, sx + 52, sy + 20, "#cfd6e0", 3, op(.5))
    b += ilyusha(1140, 650, 1.0, -1, arm=[(10, 40), (0, 80)])
    # Alyosha in front, between them, stepping to shield
    b += alyosha(1000, 880, 1.45, -1, arm=[(30, -30), (70, -80)], arm2=[(-24, 50), (-40, 100)])
    b += tufts(15, 780, 890, 18, "#5f7a40")
    return b

ITEMS = [
 dict(name="k02_house_and_lodge", fn=house_lodge, part="3.I", para=1, alt="The old grey Karamazov house with a mezzanine and red roof, the lodge, the garden and the bath-house at the back, old Grigory at the gate.",
      focus=[[.5,.5],[.35,.75],[.7,.6]], fx=None, fig=None, art_part=True),
 dict(name="k02_fence_lane", fn=fence_lane, part="3.III", para=5, alt="Alyosha in a back lane looks up as his brother Dmitri, standing behind a wattle fence in a neighbour's garden, beckons to him.",
      focus=[[.5,.55],[.28,.75],[.58,.5]], fx=None, fig={"caption": "Dmitri over the fence", "caption_ru": "Митя за плетнём"}, art_part=False),
 dict(name="k02_arbor", fn=arbor, part="3.V", para=1, alt="In the old garden arbor Dmitri and Alyosha sit facing each other across a table with a bottle of brandy and talk.",
      focus=[[.5,.55],[.2,.65],[.82,.65]], fx=None, fig={"caption": "In the arbor", "caption_ru": "В беседке"}, art_part=False),
 dict(name="k02_dinner", fn=dinner, part="3.VII", para=1, alt="At Fyodor Pavlovitch's table by lamplight, the old man, Ivan and the servants talk over the remains of dinner and a bottle.",
      focus=[[.5,.55],[.27,.6],[.73,.6]], fx="flicker", fig=None, art_part=False),
 dict(name="k02_dmitri_bursts_in", fn=burst_in, part="3.IX", para=1, alt="Dmitri appears in the doorway of the room with raised hands while Grigory, Smerdyakov, Ivan and Alyosha struggle to keep him from his father.",
      focus=[[.5,.55],[.85,.55],[.3,.6]], fx="flicker", fig={"caption": "Dmitri bursts in", "caption_ru": "Митя врывается"}, art_part=False),
 dict(name="k02_two_women", fn=katerina_room, part="3.X", para=30, alt="In Katerina Ivanovna's drawing room proud Katerina stands facing Grushenka, who has just come in through the portiere; Alyosha sits by.",
      focus=[[.5,.55],[.42,.7],[.75,.7]], fx=None, fig={"caption": "Two rivals meet", "caption_ru": "Две соперницы"}, art_part=False),
 dict(name="k02_hermitage_dawn", fn=hermitage, part="4.I", para=1, alt="At dawn in the hermitage the elder's cell shows a lit window among the pines; Alyosha sets off along the path while Father Ferapont stands at his door.",
      focus=[[.5,.55],[.25,.62],[.55,.8]], fx=None, fig=None, art_part=True),
 dict(name="k02_boys_and_stones", fn=boys_ditch, part="4.III", para=2, alt="By a ditch on the road a gang of schoolboys throws stones at a lone small boy while Alyosha steps between them with raised hand.",
      focus=[[.5,.6],[.2,.7],[.72,.75]], fx=None, fig={"caption": "The boys and the stones", "caption_ru": "Мальчики и камни"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_k02.json", "w"), ensure_ascii=False, indent=1)

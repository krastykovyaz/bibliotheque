#!/usr/bin/env python3
"""War and Peace, pictures w10: 3.3.XXX - 4.2.XIII. Run: python3 make_art_w10.py"""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

def smoke(seed, x0, x1, y0, y1, n, cols, rmax=110):
    r = R(seed)
    return "".join(ell(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(rmax * .5, rmax), r.uniform(rmax * .35, rmax * .7), r.choice(cols), op(f"{r.uniform(.4, .85):.2f}")) for _ in range(n))

def flame(x, y, s=1.0, o=1.0):
    b = path("M-24 0 C-34 -50 -10 -70 -14 -120 C6 -90 14 -70 8 -40 C22 -60 26 -90 20 -110 C44 -70 40 -30 26 0 Z", "#e8541c") + path("M-12 0 C-18 -34 -4 -48 0 -80 C10 -50 16 -30 12 0 Z", "#ffb030") + path("M-4 0 C-6 -16 0 -26 2 -40 C6 -24 8 -14 6 0 Z", "#ffe890")
    return g(b, x, y, s, 1, op(o))

def fire_row(seed, x0, x1, y, n, smin=.8, smax=2.0):
    r = R(seed)
    return "".join(flame(r.uniform(x0, x1), y + r.uniform(-8, 8), r.uniform(smin, smax)) for _ in range(n))

def stars(seed, n, y1=400):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, y1), r.uniform(1, 2.2), "#f4efe0", op(f"{r.uniform(.4, .9):.2f}")) for _ in range(n))

def onion(x, y, s, col="#c8a040", body="#d8d0b8"):
    b = rect(-22, -80, 44, 80, body) + path("M-30 -80 C-34 -130 -6 -140 0 -170 C6 -140 34 -130 30 -80 Z", col) + line(0, -170, 0, -200, GOLD, 4) + line(-10, -190, 10, -190, GOLD, 3)
    return g(b, x, y, s)

def bell_tower(x, y, s, wall_="#e4dcc4", col="#c8a040"):
    b = rect(-34, -260, 68, 260, wall_) + rect(-28, -330, 56, 70, wall_) + path("M-34 -330 L0 -420 L34 -330 Z", col) + rect(-12, -310, 24, 40, "#3a3028") + rect(-8, -200, 16, 40, "#4a4438") + line(0, -420, 0, -450, GOLD, 4)
    return g(b, x, y, s)

def kremlin_wall(x0, x1, y, h=60, col="#a8503a"):
    b = rect(x0, y - h, x1 - x0, h, col)
    for x in range(int(x0), int(x1), 26):
        b += rect(x, y - h - 14, 14, 16, col)
    return b

def tower(x, y, s, col="#a8503a", roof="#3f6a4a"):
    b = rect(-40, -200, 80, 200, col) + rect(-48, -210, 96, 20, col) + path("M-46 -210 L0 -330 L46 -210 Z", roof) + rect(-10, -170, 20, 40, "#2a1a14") + line(0, -330, 0, -360, GOLD, 4) + circ(0, -362, 6, "#d8c060")
    return g(b, x, y, s)

def wood_cottage(x, y, s=1.0, wall_="#6a4a30", roof="#4a3a2c", lit=False):
    b = rect(-150, -120, 300, 120, wall_) + path("M-170 -118 L-100 -190 L100 -190 L170 -118 Z", roof)
    b += "".join(line(-150, -120 + i * 24, 150, -120 + i * 24, "#00000030", 3) for i in range(1, 5))
    b += rect(-100, -90, 44, 44, "#ffc873" if lit else "#2a2630") + rect(50, -90, 44, 44, "#ffc873" if lit else "#2a2630") + rect(-12, -80, 30, 80, "#2a1a14")
    return g(b, x, y, s)

# ---------------------------------------------------------------- 1. Pierre in the burning yard
def pierre_fire():
    b = vgrad(0, 0, W, H, "#2a1618", "#7a3418", "#c86a28")
    b += glow(800, 420, 800, "#ffa040", .55)
    b += smoke(1, -100, 1700, 40, 330, 18, ["#2a1e20", "#3c2a28", "#4e3630"], 190)
    # back house with burning roof
    b += rect(740, 300, 500, 300, "#8a6a4a") + path("M720 304 L800 220 L1180 220 L1260 304 Z", "#5a2a20")
    b += "".join(rect(770 + i * 90, 360, 50, 70, "#ffb040") + glow(795 + i * 90, 395, 70, "#ff9030", .4) for i in range(5))
    b += fire_row(2, 760, 1220, 304, 10, 1.3, 2.6)
    # burning wing at left, collapsed
    b += rect(40, 360, 380, 240, "#5a3a28") + path("M20 364 L120 270 L360 300 L440 364 Z", "#2a1a14")
    b += rect(80, 410, 60, 80, "#ffc040") + rect(240, 410, 60, 80, "#ffc040")
    b += fire_row(3, 60, 420, 360, 9, 1.8, 3.2)
    b += glow(230, 440, 360, "#ff8c30", .5)
    # ground, fence
    b += rect(0, 600, W, 300, "#4a3a2a") + vgrad(0, 600, W, 300, "#6a4a30", "#2a1c14")
    b += path("M0 640 C400 600 1200 610 1600 650 L1600 900 L0 900 Z", "#5a4430", None)
    for x in range(0, 1600, 60): b += rect(x, 560, 22, 60, "#2a1a14")
    b += rect(0, 580, W, 10, "#2a1a14")
    # french soldiers tossing goods at the window and a bench
    b += soldier_fr(1150, 700, 1.0, -1) + soldier_fr(1290, 710, .95, -1)
    b += rect(1190, 640, 120, 60, "#d8b050") + rect(1220, 620, 80, 30, "#c89a40")
    # Pierre running with the little girl in pink, bench
    b += rect(520, 760, 160, 14, "#3a2418") + rect(530, 774, 10, 60, "#3a2418") + rect(660, 774, 10, 60, "#3a2418")
    b += pierre(800, 860, 1.15, 1, arm=[(30, 70), (70, 100)], arm2=[(20, 70), (60, 100)])
    b += g(woman(0, 0, 1, 1, "#e898a8", "#c8a468", "short", arm=[(10, 50), (30, 70)]), 880, 700, .5, 1)
    b += glow(800, 600, 520, "#ff9a40", .22)
    return b

# ---------------------------------------------------------------- 2. Opener 4.1.I: Moscow burning from afar
def moscow_burning():
    b = vgrad(0, 0, W, H, "#1a1428", "#6a2a30", "#e8742c")
    b += stars(4, 60, 200)
    b += glow(800, 520, 1100, "#ff8a30", .6)
    b += smoke(5, -100, 1700, 60, 380, 22, ["#2a1c24", "#3e2a2e", "#58383a"], 200)
    b += hill(600, "#2e2024", 7, 18)
    # skyline
    b += kremlin_wall(420, 1180, 640, 70)
    b += tower(520, 640, 1.2) + tower(1090, 640, 1.2) + bell_tower(820, 640, 1.35)
    b += onion(680, 640, 1.5) + onion(940, 640, 1.8) + onion(1000, 640, 1.2, "#8a9a58")
    for i, x in enumerate((160, 260, 340, 1240, 1330, 1450)):
        b += rect(x - 50, 560 + (i % 3) * 20, 100, 90, "#3a2a2c") + path(f"M{x-60} {564 + (i%3)*20} L{x} {500 + (i%3)*20} L{x+60} {564 + (i%3)*20} Z", "#241a1e")
    b += fire_row(6, 140, 1480, 600, 16, .45, 1.1) + fire_row(61, 560, 1060, 560, 6, .8, 1.4)
    b += glow(800, 600, 700, "#ffb050", .35)
    # river in the foreground reflecting the glow
    b += vgrad(0, 660, W, 240, "#5a2a2a", "#1a1018")
    r = R(8)
    b += "".join(line(x, y, x + r.uniform(60, 160), y, "#ff9a40", 4, op(f"{r.uniform(.15, .5):.2f}")) for x, y in ((r.uniform(200, 1300), r.uniform(690, 880)) for _ in range(30)))
    return b

# ---------------------------------------------------------------- 3. Nicholas bows to Malvintseva, the governor's ball in Voronezh
def voronezh_ball():
    b = wall("#d8c8a8", "#c0ae88", "#6a4a30", 640)
    b += rect(0, 0, W, 60, "#a88a50") + rect(0, 54, W, 8, GOLD)
    for x in (260, 800, 1340):
        b += rect(x - 70, 120, 140, 400, "#2a3a58", 6) + rect(x - 60, 130, 120, 380, "#9ab4cc", 3) + line(x, 130, x, 510, "#2a3a58", 6) + line(x - 60, 300, x + 60, 300, "#2a3a58", 5)
    # chandeliers
    for x in (400, 1200):
        b += glow(x, 150, 340, "#ffd27a", .5) + line(x, 0, x, 120, "#8a6a30", 4) + ell(x, 130, 70, 14, GOLD) + "".join(candle(x - 54 + i * 27, 132, .5) for i in range(5))
    b += rug(800, 800, 640, "#6e2a2c")
    # dancers back
    b += natasha_wife(300, 690, .8, 1, dress="#b86a78") + nikolai(380, 690, .8, -1, coat="#2f3f6e")
    b += anna_pavlovna(520, 690, .78, 1, dress="#6a8a9a") + man(600, 690, .78, -1, coat="#3a3a4a", trousers="#e0dccf", hair="#8a8478")
    # Malvintseva, tall stout old lady, blue headdress
    mal = woman(0, 0, 1, 1, "#3a4a6a", "#b8b4ac", "bun", wide=1.5)
    mal += path("M-22 -306 C-26 -350 26 -354 30 -310 L12 -300 Z", "#4a78c0")
    b += g(mal, 1180, 800, 1.3, -1)
    # a card table
    b += table(1440, 600, 160, 150, "#2a5a3a") + cup(1420, 590, .8)
    b += nikolai(880, 810, 1.3, 1, arm2=[(-8, 60), (4, 110)], tilt=3)
    b += glow(800, 500, 800, "#ffd890", .18)
    return b

# ---------------------------------------------------------------- 4. Prisoners at the post, the Virgin's Field
def virgins_field():
    b = vgrad(0, 0, W, H, "#7a8088", "#a8aaa6", "#c8c2b0")
    b += smoke(9, -100, 1700, 40, 260, 14, ["#6a6c70", "#8a8a8a", "#58585e"], 220)
    b += hill(440, "#8a8470", 11, 14) + hill(500, "#6e6a58", 12, 12)
    # convent
    b += rect(1040, 330, 360, 160, "#e0d8c4") + rect(1070, 350, 40, 60, "#4a4a56") + rect(1160, 350, 40, 60, "#4a4a56") + rect(1250, 350, 40, 60, "#4a4a56")
    b += path("M1020 332 L1220 270 L1420 332 Z", "#7a5a4a") + bell_tower(1380, 490, .9) + onion(1100, 330, 1.0, "#5a7a8a")
    b += rect(0, 500, W, 400, "#8a8460") + vgrad(0, 500, W, 400, "#7e785a", "#4a4630")
    b += tufts(13, 520, 880, 40, "#5a5a3a")
    # kitchen garden rows
    for i in range(7): b += path(f"M0 {560 + i*44} Q800 {540 + i*44} 1600 {566 + i*44}", "none", "#5a5232", 6, op(".5"))
    # post and a heap of earth
    b += rect(780, 380, 20, 260, "#4a3a2a") + ell(900, 670, 120, 20, "#4a3a28") + ell(700, 650, 90, 14, "#5a4630")
    # drummers and two files of French soldiers
    for i in range(7):
        b += soldier_fr(150 + i * 70, 640 + i * 10, .85 + i * .02, 1)
        b += soldier_fr(1450 - i * 70, 640 + i * 10, .85 + i * .02, -1)
    # line of prisoners in front, small, backs partly turned
    pr = [peasant(500, 800, 1.05, 1, coat="#8a7a5a"), peasant(580, 800, 1.1, 1, coat="#5a5a60"), man(660, 804, 1.1, 1, coat="#6a5840", hair="#2a2018"), peasant(740, 806, 1.1, 1, coat="#4a4a50")]
    b += "".join(pr)
    b += pierre(860, 880, 1.45, -1, coat="#6a4a30", tilt=-4)
    # officer on horse at the right
    b += horse(1230, 760, .8, -1, "#3a2a20") + g(man(0, 0, 1, 1, coat="#2a3a68", trousers="#e2ded2", hair="#3a2c22"), 1200, 640, 1.0, -1)
    return b

# ---------------------------------------------------------------- 5. Andrei's room in Yaroslavl, Natasha and Marya at the door
def andrei_room():
    b = wall("#8a7a62", "#7a6a52", "#4a3224", 640)
    b += window(1180, 120, 260, 340, ("#5a6678", "#8a96a4"), False, 4, "#3a4a5a")
    b += rect(120, 140, 230, 340, "#c8b890") + rect(140, 160, 190, 300, "#4a3a2a")  # door
    b += rect(160, 180, 150, 270, "#3a2a20")
    # icon with lamp in the corner
    b += rect(560, 150, 90, 120, "#8a6a30") + rect(572, 162, 66, 96, "#5a3a28") + circ(605, 200, 20, "#d8b060") + glow(605, 290, 150, "#ffb040", .5) + circ(605, 290, 7, "#ffd060") + line(605, 270, 605, 240, "#8a6a30", 2)
    # divan with pillows and Andrei
    b += rect(920, 560, 520, 90, "#6a3a3a", 14) + rect(900, 470, 70, 180, "#5a2a2e", 18)
    b += rect(940, 520, 480, 70, "#c8b8a0", 10) + ell(980, 520, 60, 34, "#e8e0d0") + ell(1060, 508, 70, 30, "#d8cfc0")
    ap = andrei(0, 0, 1, 1, coat="#8a6a48", sit=True, seat=None, arm=[(30, 50), (70, 70)], arm2=[(30, 50), (80, 80)])
    b += g(ap, 1130, 660, 1.2, 1)
    b += table(760, 640, 200, 150, "#c8b898") + cup(730, 632, .9) + candle(800, 640, .9)
    # Natasha and Marya entering
    b += natasha(310, 780, 1.55, 1, dress="#d8c8c0", arm=[(20, 70), (50, 110)])
    b += marya(470, 800, 1.6, 1, dress="#3c4054", arm=[(18, 62), (40, 102)])
    b += glow(900, 500, 700, "#ffd890", .14)
    return b

# ---------------------------------------------------------------- 6. Opener 4.2.I: the flank march
def flank_march():
    b = vgrad(0, 0, W, H, "#9aa4ae", "#d0c8b0", "#e8c890")
    b += glow(1200, 300, 500, "#fff0c8", .5)
    b += smoke(14, 100, 1500, 90, 220, 8, ["#c8c4bc", "#b8b4ac"], 150)
    b += hill(430, "#8a8a68", 15, 30) + hill(490, "#9a7a48", 16, 22) + hill(560, "#7a6a3a", 17, 16)
    # birch wood
    r = R(18)
    for x in (80, 190, 1380, 1480, 1560, 330, 1220):
        b += tree(x, 560, r.uniform(200, 280), "#d8d2c4", ("#c89a30", "#d8aa40", "#a87820"), seed=x)
    # road winding with ruts
    b += path("M-100 880 C300 760 400 640 700 600 C960 570 1100 560 1700 520 L1700 560 C1200 600 1000 640 800 680 C560 730 520 800 460 900 Z", "#8a6a44")
    b += path("M300 900 C420 800 560 700 760 650 C1000 610 1200 590 1700 560", "none", "#5a4630", 4, op(".6"))
    # column of soldiers marching away along the road
    pts = [(420, 790), (500, 750), (580, 720), (660, 695), (740, 672), (820, 654), (900, 640), (980, 628), (1060, 618), (1140, 608), (1220, 600)]
    for i, (x, y) in enumerate(pts):
        sc = .62 - i * .03
        b += soldier_ru(x, y, max(sc, .26), 1)
    # cannon limbers and a wagon at front
    b += g(rect(-60, -50, 120, 36, "#3a4a30", 4) + circ(-40, -14, 28, "#2a2018") + circ(40, -14, 28, "#2a2018") + path("M-20 -50 L80 -90 L90 -78 L-10 -40 Z", "#2a2630"), 330, 870, .9)
    b += horse(520, 860, .55, 1, "#5a3a28")
    b += kutuzov(180, 890, 1.35, 1, tilt=2) + g(horse(0, 0, 1, 1, "#7a7a7a"), 80, 900, .8, 1)
    # Moscow glow behind (far left horizon)
    b += glow(60, 440, 360, "#e86a30", .38) + smoke(19, -50, 200, 300, 420, 6, ["#5a4440", "#6a5450"], 90)
    return b

# ---------------------------------------------------------------- 7. Napoleon in the Kremlin
def napoleon_kremlin():
    b = vgrad(0, 0, W, H, "#5a6678", "#8a8a96", "#c8a890")
    b += smoke(21, -100, 1700, 60, 280, 14, ["#6a626a", "#8a8088", "#5a5058"], 200)
    b += glow(1380, 300, 600, "#ff9a50", .3)
    b += rect(0, 590, W, 310, "#8a8070") + vgrad(0, 590, W, 310, "#9a9078", "#4a4638")
    # cobbles
    r = R(22)
    b += "".join(ell(r.uniform(0, W), r.uniform(620, 890), r.uniform(10, 24), r.uniform(4, 9), "#6a6454", op(".5")) for _ in range(70))
    # Ivan the Great belltower, cathedrals
    b += kremlin_wall(0, 1600, 600, 80, "#a8503a")
    b += bell_tower(1180, 600, 1.7, "#efe8d4", "#c8a040") + onion(940, 600, 1.6, "#d8b040") + onion(1040, 600, 1.2, "#d8b040") + onion(860, 600, 1.1, "#d8b040") + tower(1480, 600, 1.5)
    b += rect(780, 470, 320, 130, "#e4dcc8") + rect(800, 490, 28, 70, "#4a4a56") + rect(860, 490, 28, 70, "#4a4a56") + rect(920, 490, 28, 70, "#4a4a56")
    # Napoleon on the steps looking, officers behind, an empty square, a sentry
    b += rect(220, 760, 260, 30, "#cfc6b0") + rect(200, 790, 300, 30, "#c0b69e") + rect(180, 820, 340, 30, "#b0a68e")
    b += napoleon(350, 760, 1.7, 1, arm=[(20, 70), (70, 80)], arm2=[(30, 60), (70, 70)])
    b += man(190, 800, 1.35, 1, coat="#2a3a68", trousers="#e2ded2", hair="#3a2c22") + man(520, 840, 1.3, -1, coat="#2a3a68", trousers="#e2ded2", hair="#4a3a2c")
    b += soldier_fr(900, 760, .8, -1) + soldier_fr(1500, 800, .9, -1)
    # a lone abandoned cart with a lantern and a flag-less pole
    b += g(rect(-60, -60, 120, 34, "#4a3a2a") + circ(-40, -20, 28, "#2a2018") + circ(40, -20, 28, "#2a2018"), 1050, 850, .9)
    return b

# ---------------------------------------------------------------- 8. Pierre at dawn outside the shed
def pierre_dawn():
    b = vgrad(0, 0, W, H, "#4a3a68", "#c8708a", "#f0b878", "#f6dcb0")
    b += glow(1000, 480, 600, "#ffe0a0", .7) + circ(1000, 470, 54, "#fff0c8")
    b += hill(520, "#6a5a7a", 31, 18) + hill(560, "#54486a", 32, 14)
    # New Convent and Sparrow Hills in violet distance
    b += rect(1180, 400, 260, 130, "#7a6a86") + bell_tower(1210, 530, .7, "#8a7a94", "#b89a60") + onion(1330, 440, 1.0, "#c8a860", "#8a7a94") + onion(1400, 440, .7, "#c8a860", "#8a7a94")
    b += smoke(32, 100, 700, 380, 470, 8, ["#8a6a84", "#9a7a90"], 90)
    # winding river
    b += path("M-100 600 C300 560 700 640 1100 590 C1400 560 1600 600 1700 580 L1700 640 C1400 640 1100 660 800 690 C400 700 100 650 -100 660 Z", "#c89aa0", None, 0, op(".7"))
    b += rect(0, 620, W, 280, "#6a6a52") + vgrad(0, 620, W, 280, "#7c7c62", "#3a3a2a")
    r = R(33)
    b += "".join(line(x, y, x + 6, y - 16, "#e8e4f0", 3, op(".6")) for x, y in ((r.uniform(0, W), r.uniform(640, 890)) for _ in range(160)))
    # the shed (long low hut) on the left with a plank door
    b += rect(60, 520, 520, 200, "#4a3a2c") + path("M30 524 L120 450 L520 450 L610 524 Z", "#2e2420") + rect(200, 580, 70, 140, "#2a1c14") + line(60, 560, 580, 560, "#00000040", 4)
    b += rect(390, 590, 80, 60, "#1a1418")
    # crows flying
    b += "".join(path(f"M{x} {y} q12 -14 24 0 q12 -14 24 0", "none", "#2a2028", 3) for x, y in ((560, 300), (640, 340), (720, 280), (800, 320), (880, 260)))
    # Pierre with his back to us, facing the sunrise, ragged; Karataev a bit behind
    b += pierre(760, 860, 1.7, 1, coat="#5a4a3c", arm=[(10, 60), (16, 112)])
    b += karataev(500, 800, 1.3, 1)
    b += soldier_fr(1130, 700, .6, -1)
    return b

ITEMS = [
    dict(name="w10_01_pierre_in_the_fire", fn=pierre_fire, part="3.3.XXXIII", en=28,
         alt="Pierre carries a small girl in pink through a yard where a wooden wing blazes, French soldiers looting by the burning house.",
         fig={"caption": "Pierre in the burning city", "caption_ru": "Пьер в горящей Москве"}, art_part=False),
    dict(name="w10_02_moscow_burning", fn=moscow_burning, part="4.1.I", en=0,
         alt="Moscow at night, flames and black smoke rising above the Kremlin towers, bell tower and golden domes, a river reflecting the glow.",
         fig={"caption": "Moscow burning", "caption_ru": "Москва в огне"}, art_part=True),
    dict(name="w10_03_voronezh_ball", fn=voronezh_ball, part="4.1.V", en=13,
         alt="At the governor's ball in Voronezh a young hussar bows before a stout old lady in a blue headdress, dancers under the chandeliers.",
         fig={"caption": "The governor's ball at Voronezh", "caption_ru": "Бал у воронежского губернатора"}, art_part=False),
    dict(name="w10_04_the_post", fn=virgins_field, part="4.1.XI", en=1,
         alt="On a wide grey field French soldiers stand in two files around a post and a heap of earth while Pierre and other prisoners wait in a row.",
         fig={"caption": "The prisoners on the Virgin's Field", "caption_ru": "Пленные на Девичьем поле"}, art_part=False),
    dict(name="w10_05_andrei_at_yaroslavl", fn=andrei_room, part="4.1.XV", en=2,
         alt="Prince Andrei lies pale on a divan in a quiet room lit by an icon lamp as Natasha and Princess Marya come in at the door.",
         fig={"caption": "Andrei, Natasha and Marya", "caption_ru": "Андрей, Наташа и Марья"}, art_part=False),
    dict(name="w10_06_flank_march", fn=flank_march, part="4.2.I", en=0,
         alt="Russian troops, guns and wagons march along an autumn road between birch trees while Kutuzov watches; Moscow's glow smoulders far behind.",
         fig={"caption": "The flank march to Tarutino", "caption_ru": "Фланговый марш к Тарутину"}, art_part=True),
    dict(name="w10_07_napoleon_in_the_kremlin", fn=napoleon_kremlin, part="4.2.VIII", en=1,
         alt="Napoleon stands on stone steps in the empty Kremlin courtyard under towers and golden domes, smoke drifting over the walls.",
         fig={"caption": "Napoleon in the Kremlin", "caption_ru": "Наполеон в Кремле"}, art_part=False),
    dict(name="w10_08_pierre_at_dawn", fn=pierre_dawn, part="4.2.XII", en=5,
         alt="At sunrise Pierre stands in front of the prisoners' shed, frost on the grass, the convent domes and Sparrow Hills in violet distance.",
         fig={"caption": "Dawn in captivity", "caption_ru": "Рассвет в плену"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_w10.json", "w"), ensure_ascii=False, indent=1)

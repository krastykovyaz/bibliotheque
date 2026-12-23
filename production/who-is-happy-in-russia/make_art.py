#!/usr/bin/env python3
"""Illustrations and covers for Who Is Happy in Russia: flat storybook style (helpers in lib_art.py): roads, fields, villages of the 1860s.
Run in this folder:  python3 make_art.py"""
import math, os
from lib_art import *
from lib_art import REG, R

SHIRTS = ["#a8483a", "#4a6a8a", "#8a8a5a", "#c2a26a", "#6a4a6a", "#4f7a5a", "#b06a3a"]


def horse(x, y, s=1.0, col="#5a3a26", flip=1):
    g = ell(0, -150, 120, 60, col) + path("M90 -180 Q150 -250 170 -230 L190 -190 Q150 -200 118 -150 Z", col) + path("M170 -230 L210 -214 L192 -186 Z", col)
    g += "".join(path(f"M{lx} -120 v120", "none", col, 20) for lx in (-80, -40, 50, 90)) + path("M-118 -170 Q-170 -140 -156 -90", "none", "#2a1a12", 14)
    return at(x, y, s, g, flip)


def carriage(x, y, s=1.0, body="#3a4a6a", flip=1):
    g = path("M-150 -130 Q-150 -190 -100 -194 H70 Q120 -190 130 -134 L150 -70 H-160 Z", body) + rect(-120, -176, 76, 64, "#2a2230") + rect(-30, -176, 64, 64, "#2a2230")
    for cx in (-96, 96):
        g += circ(cx, -20, 46, "#2a2018") + circ(cx, -20, 36, "#c9a050") + "".join(path(f"M{cx} -20 l{34*math.cos(math.radians(a)):.0f} {34*math.sin(math.radians(a)):.0f}", "none", "#2a2018", 4) for a in range(0, 360, 45))
    return at(x, y, s, g, flip)


def birch(x, y, s=1.0, leaf="#9cc468", seed=1):
    r = R(seed)
    g = path("M-9 0 Q-6 -160 -10 -300 L10 -300 Q6 -160 9 0 Z", "#e9e4d6") + "".join(path(f"M-9 {-30-i*52} h{r.choice([14,12,16])}", "none", INK, 5) for i in range(5))
    g += "".join(ell(r.uniform(-60, 60), r.uniform(-400, -250), r.uniform(34, 56), r.uniform(26, 40), leaf, .92) for _ in range(9))
    return at(x, y, s, g)


def pine(x, y, s=1.0, col="#2f5a46"):
    g = rect(-8, -40, 16, 40, "#4a3628")
    g += "".join(path(f"M{-(100-i*17)} {-40-i*58} L0 {-120-i*58} L{100-i*17} {-40-i*58} Z", col) for i in range(5))
    return at(x, y, s, g)


def oak(x, y, s=1.0, leaf="#5f8a46"):
    g = path("M-40 0 Q-16 -120 -46 -230 L46 -230 Q16 -120 40 0 Z", "#4a3628") + path("M0 -200 L-130 -300 M0 -190 L140 -290", "none", "#4a3628", 26)
    g += "".join(ell(a, b, c, c * .68, leaf) for a, b, c in ((-130, -320, 110), (0, -390, 150), (140, -310, 120), (-40, -310, 100), (70, -330, 100)))
    return at(x, y, s, g)


def hills(y, col, seed=1, amp=40):
    r = R(seed)
    d, x = f"M-20 {y}", -20
    while x < 1640:
        w = r.uniform(180, 340)
        d += f" Q{x+w/2:.0f} {y-r.uniform(.4, 1.0)*amp*2:.0f} {x+w:.0f} {y-r.uniform(-.3, .3)*amp:.0f}"
        x += w
    return path(d + " V900 H-20 Z", col)


def izba(x, y, s=1.0, lit=False):
    g = "".join(rect(-100, -130 + i * 26, 200, 24, "#8a6244" if i % 2 else "#7a5238", 11) for i in range(5))
    g += path("M-126 -126 L0 -222 L126 -126 Z", "#6a5a44") + path("M-126 -126 L0 -222 L126 -126", "none", "#b39a5a", 14)
    g += "".join(rect(a, -96, 46, 44, "#ffd37a" if lit else "#2e2a3a") + path(f"M{a-6} -102 h58 M{a-6} -48 h58", "none", "#e9dcc0", 8) for a in (-66, 24))
    return at(x, y, s, g)


def church(x, y, s=1.0):
    g = rect(-90, -150, 180, 150, "#e8e0d2") + dome(0, -150, 100, "#4f7a5a") + rect(110, -240, 60, 240, "#e8e0d2") + path("M106 -240 L140 -340 L174 -240 Z", "#4f7a5a")
    g += path("M140 -340 v-40 M126 -366 h28", "none", GOLD, 6) + rect(-22, -70, 44, 70, "#5a3a26", 20)
    return at(x, y, s, g)


def dome(x, y, w, col):
    h = w * 1.25
    return rect(x - w * .32, y - h * .38, w * .64, h * .38, "#e8e0d2") + path(f"M{x-w*.5} {y-h*.38} Q{x-w*.62} {y-h*.9} {x} {y-h} Q{x+w*.62} {y-h*.9} {x+w*.5} {y-h*.38} Z", col) + \
        path(f"M{x} {y-h} v-{w*.4} M{x-w*.12} {y-h-w*.26} h{w*.24}", "none", GOLD, 5)


def peasant(x, y, s=1.0, i=0, arms=((-66, -104), (66, -104)), flip=1, mood="calm", beard=True, rot=0, tilt=0, cap="peak"):
    return man(x, y, s, coat=SHIRTS[i % 7], trim="#e8dcc0", cap=cap, capc=["#5a4a3a", "#2c3048", "#6a3a2c"][i % 3], hair=["#6a4428", "#c9a46a", "#4a3020", "#9a9088"][i % 4],
               arms=arms, flip=flip, mood=mood, beard=["#7a5030", "#c9a46a", "#4a3020", "#b8b0a8"][i % 4] if beard else None, rot=rot, tilt=tilt)


def road(y=640, col="#d9c08a"):
    return path(f"M700 {y} Q820 {y+90} 520 900 H1240 Q960 {y+100} 760 {y} Z", col)


def pole(x, y):
    return rect(x, y - 170, 22, 170, "#e8e4da") + "".join(rect(x, y - 160 + i * 42, 22, 20, INK) for i in range(4))


def scythe(x, y, rot=0):
    return at(x, y, 1, path("M0 60 L0 -150", "none", DWOOD, 9) + path("M0 -150 Q70 -170 120 -110 Q60 -136 0 -132 Z", "#cfd6e0"), 1, rot)


def barrel(x, y, s=1.0):
    return at(x, y, s, path("M-56 0 Q-80 -60 -56 -120 H56 Q80 -60 56 0 Z", "#8a5a36") + path("M-68 -30 H68 M-68 -90 H68", "none", "#4a3628", 10) + ell(0, -120, 56, 14, "#6e4a30"))


def fire(x, y, s=1.0):
    return glow(x, y - 50, 260 * s, .35, "#ffae50") + at(x, y, s, path("M-70 0 L70 -20 M-70 -20 L70 0", "none", DWOOD, 18) + path("M-44 -16 Q-60 -70 -16 -90 Q-20 -130 10 -160 Q4 -110 36 -86 Q64 -50 40 -16 Z", "#f08a30") + path("M-20 -16 Q-30 -50 4 -76 Q10 -40 24 -36 Q28 -24 20 -16 Z", "#ffd860"))


@art("1_dispute", "Seven peasants meet by a striped milestone on the high road and argue, waving their arms: who is happy in Russia?", [[0.35, 0.6], [0.65, 0.6], [0.5, 0.25]])
def p1():
    b = clouds(2, "#fff", 6, 60, 260) + hills(520, "#8aa878", 4) + hills(600, "#a9b866", 8, 26) + rect(0, 620, 1600, 280, "#b9b45e") + road()
    b += church(1300, 540, .55) + izba(200, 560, .6) + izba(380, 550, .5) + pole(1120, 700)
    for i, x in enumerate((300, 430, 560, 700, 860, 990, 1120)):
        up = ((-90, -250), (60, -110)) if i % 3 == 0 else ((-70, -120), (96, -220)) if i % 3 == 1 else ((-60, -100), (60, -160))
        b += peasant(x + 60, 800 + (i % 2) * 40, .95, i, up, 1 if i < 4 else -1, "angry" if i % 2 == 0 else "calm")
    return svg(b, "#8fc0e0", "#f4e4bc")


@art("2_priest", "On a spring road the seven stop a village priest in his cart and take off their caps; a rainbow hangs over the flooded fields", [[0.68, 0.55], [0.25, 0.65], [0.5, 0.2]])
def p2():
    b = "".join(path(f"M{250-i*26} 620 Q800 {-120+i*60} {1350+i*26} 620", "none", c, 24, .75) for i, c in enumerate(("#d85a4a", "#e8a84a", "#e8d85a", "#7ab86a", "#5a8ac8")))
    b += clouds(5, "#e8eef6", 5) + hills(560, "#7f9a70", 3) + rect(0, 590, 1600, 310, "#8f9a58") + ell(300, 690, 240, 46, "#9ab8c8") + ell(1360, 660, 200, 34, "#9ab8c8") + road()
    b += birch(120, 700, 1.0) + birch(1520, 680, .9)
    b += horse(960, 800, .9, "#8a5a36", -1) + path("M1060 690 H1330 L1300 760 H1080 Z", WOOD) + circ(1110, 776, 44, DWOOD) + circ(1270, 776, 44, DWOOD)
    b += man(1190, 730, .95, coat="#2a2430", trim=GOLD, cap="tall", capc="#2a2430", hair="#a8a098", beard="#c8c0b4", arms=((-80, -130), (40, -110)), mood="sad")
    for i, x in enumerate((420, 530, 650)):
        b += peasant(x, 830, .95, i, ((-30, -130), (30, -130)), cap=None, tilt=8)
    return svg(b, "#86a8d0", "#f0e8d0")


@art("3_fair", "A village fair: stalls under striped awnings, a white church with green domes, a crowd of peasants, red cloth and earthen pots", [[0.3, 0.65], [0.62, 0.35], [0.85, 0.7]])
def p3():
    b = clouds(7, "#fff", 5) + hills(520, "#8fae7a", 9) + rect(0, 560, 1600, 340, "#c8a870") + church(820, 580, 1.0) + izba(160, 580, .7) + izba(1460, 580, .7)
    for x, c in ((260, "#b8463a"), (620, "#4a7a9a"), (1060, "#c89a3a"), (1400, "#6a8a4a")):
        b += rect(x - 130, 620, 12, 150, DWOOD) + rect(x + 118, 620, 12, 150, DWOOD) + path(f"M{x-160} 640 L{x-120} 560 H{x+120} L{x+160} 640 Z", c)
        b += "".join(path(f"M{x-120+i*60} 560 L{x-160+i*80} 640 h40 l{-20} -80 Z", "#f1e8dc") for i in range(1, 4)) + rect(x - 140, 720, 280, 60, "#8a5a36")
        b += "".join(ell(x - 90 + i * 60, 710, 22, 26, ["#a85a30", "#c8742a", "#8a4a2a", "#b8463a"][i]) for i in range(4))
    for i, x in enumerate((140, 430, 760, 880, 1220, 1540)):
        b += peasant(x, 880, .8, i) if i % 2 == 0 else woman(x, 880, .9, dress=SHIRTS[i % 7], shawl="#d8d0c4")
    return svg(b, "#90bce0", "#fae8c0")


@art("4_night", "Night after the fair: the moon over the long road, carts and drunken peasants, one asleep in the ditch, and a gentleman writing in a notebook", [[0.3, 0.7], [0.75, 0.6], [0.7, 0.2]])
def p4():
    b = moon(1180, 170) + clouds(11, "#4a5a80", 4) + hills(540, "#263050", 2) + rect(0, 570, 1600, 330, "#323a48") + road(590, "#6a6458")
    b += izba(180, 590, .55, True) + izba(330, 580, .45, True) + willow(1500, 700, 1.3, "#3a5048")
    b += horse(560, 690, .55, "#2a1e18") + path("M620 640 H780 L760 690 H640 Z", DWOOD) + circ(660, 700, 26, INK) + circ(750, 700, 26, INK)
    b += peasant(330, 860, 1.0, 1, rot=-84, mood="closed", cap=None)
    b += peasant(620, 850, .95, 3, ((-110, -200), (90, -120)), rot=10, mood="wild") + peasant(770, 860, .95, 0, rot=-12, mood="closed")
    b += man(1150, 850, 1.05, coat="#3a4a3a", cap="peak", hair="#4a3020", arms=((-60, -150), (-10, -140))) + rect(1070, 690, 60, 46, "#f1e8d0", 4)
    return svg(b, "#1c2448", "#56608a")


@art("5_happy", "Under an old linden the seven set up a pail of vodka, and the folk come one by one to prove that they are happy", [[0.28, 0.65], [0.7, 0.65], [0.5, 0.2]])
def p5():
    b = clouds(3, "#fff", 4) + hills(540, "#88a870", 6) + rect(0, 580, 1600, 320, "#a8a860") + church(1400, 590, .5) + oak(760, 760, 1.5) + barrel(760, 830, 1.1)
    b += peasant(520, 840, 1.0, 0, ((-60, -100), (110, -120))) + peasant(390, 850, .95, 2) + peasant(270, 830, .9, 5)
    b += woman(1000, 850, 1.05, dress="#6a5a7a", old=True) + man(1150, 840, 1.0, coat="#5a6a5a", cap="peak", hair="#9a9088", beard="#b8b0a8", arms=((-80, -150), (50, -90)), ragged=True)
    b += peasant(1300, 860, 1.0, 4, ((-90, -220), (90, -220)), flip=-1, mood="wild")
    return svg(b, "#8abcdc", "#f6e6c0")


@art("6_landowner", "A round landowner jumps from his troika on the evening road and faces the seven peasants, pistol lowered, beside his old manor park", [[0.62, 0.55], [0.25, 0.65], [0.85, 0.6]])
def p6():
    b = clouds(13, "#f4c8a0", 5) + hills(540, "#6a7a68", 5) + rect(0, 580, 1600, 320, "#9a8a54") + road() + house(230, 600, .9, "#d8c8a0", lit=False) + birch(70, 640, .9, "#d8a84a") + birch(420, 630, .8, "#d8a84a")
    b += carriage(1300, 760, 1.0, "#3a4a6a") + horse(1500, 780, .75, "#4a2e20") + horse(1560, 800, .7, "#8a6a4a")
    b += man(980, 850, 1.2, coat="#7a3a3a", trim=GOLD, cap="peak", capc="#3a3a5a", hair="#c9c5c0", beard=None, arms=((-90, -150), (60, -110)), mood="angry")
    for i, x in enumerate((420, 540, 660)):
        b += peasant(x, 840, .95, i + 1, cap=None)
    return svg(b, "#7a7ab0", "#f8c090")


@art("7_haymaking", "Haymaking on the water meadows by the Volga: mowers with scythes, round haystacks, and boats bringing an old prince to the bank", [[0.3, 0.65], [0.7, 0.45], [0.5, 0.2]])
def p7():
    b = clouds(17, "#fff", 6) + hills(430, "#88aa8a", 7) + rect(0, 450, 1600, 160, "#6a9ac0") + waves(460, 560, "#6a9ac0", "#76a6ca", None, 12, 3)
    b += boat(1050, 520, .9) + boat(1340, 545, .8) + man(1040, 505, .45, coat="#e8e0d0", hair="#d8d4cc", beard="#e8e4dc") + woman(1340, 530, .45, dress="#c86a8a")
    b += rect(0, 590, 1600, 310, "#9ab458")
    for x, y, s in ((180, 660, 1.0), (520, 630, .7), (1420, 680, 1.1), (1150, 640, .7)):
        b += at(x, y, s, path("M-100 0 Q-90 -130 0 -170 Q90 -130 100 0 Z", "#d9bc62") + path("M0 -170 v-30", "none", DWOOD, 8))
    for i, x in enumerate((360, 620, 880)):
        b += peasant(x, 850, 1.0, i + 2, ((-70, -130), (60, -90)), rot=6) + scythe(x + 60, 750, 24)
    b += woman(1120, 860, 1.05, dress="#b8463a", shawl="#e8dcc0") + path("M1160 640 L1240 860", "none", WOOD, 9)
    return svg(b, "#86bce8", "#e8f2d8")


@art("8_prince", "The old Prince Utyatin sits at table on the bank with his family, while the peasants play at being his serfs and bow to him", [[0.6, 0.55], [0.22, 0.65], [0.85, 0.5]])
def p8():
    b = clouds(19, "#fff", 4) + hills(500, "#7f9c7a", 2) + rect(0, 520, 1600, 80, "#6a9ac0") + rect(0, 590, 1600, 310, "#a0b05c") + willow(1470, 700, 1.4)
    b += rect(740, 660, 520, 22, "#7a5236", 5) + path("M750 682 H1250 L1230 750 H770 Z", "#f1e8dc") + rect(770, 750, 20, 100, DWOOD) + rect(1210, 750, 20, 100, DWOOD)
    b += man(1000, 780, 1.15, coat="#2f4a5a", trim=GOLD, hair="#eeeae2", beard=None, arms=((-90, -150), (80, -200)), mood="angry")
    b += rect(850, 610, 36, 50, "#c8d8a0", 6) + ell(1130, 655, 50, 12, "#e8d8a8") + woman(1360, 800, 1.0, dress="#8a5a9a") + woman(700, 790, .9, dress="#4a7a8a")
    b += peasant(330, 850, 1.05, 2, rot=28, cap=None) + peasant(500, 860, 1.0, 5, ((-30, -130), (30, -130)), tilt=14, cap=None) + peasant(180, 850, .95, 0)
    return svg(b, "#8ab8e0", "#f4ead0")


@art("9_funeral_feast", "Evening by the Volga: the old prince is gone, and the village sits down to drink on the meadow by a bonfire, not yet knowing the meadows are lost", [[0.5, 0.65], [0.22, 0.55], [0.75, 0.25]], "flicker")
def p9():
    b = moon(1250, 190, 44) + clouds(23, "#c87a6a", 4) + hills(470, "#4a4a68", 4) + rect(0, 490, 1600, 110, "#56709a") + rect(0, 590, 1600, 310, "#5a6444") + fire(800, 830, 1.2) + barrel(1100, 810, .9)
    for i, (x, y) in enumerate(((420, 830), (560, 790), (1000, 780), (1240, 850), (260, 860))):
        b += peasant(x, y, .9, i, ((-60, -110), (90, -180) if i % 2 else (60, -110)), 1 if x < 800 else -1)
    b += woman(1400, 820, .9, dress="#a8485a")
    return svg(b, "#3a3a68", "#e8966a")


@art("10_matrona", "Matrona Korchagina, a strong peasant woman in a red-bordered dress, stands with a sickle at the edge of a ripe rye field as the seven come to ask her", [[0.62, 0.45], [0.2, 0.65], [0.5, 0.2]])
def p10():
    r = R(31)
    b = clouds(29, "#fff", 6) + hills(520, "#8aa878", 1) + church(240, 530, .5) + rect(0, 570, 1600, 330, "#d9b44e")
    b += "".join(path(f"M{(x := r.uniform(0, 1600)):.0f} {(y := r.uniform(610, 900)):.0f} q{r.uniform(-10,10):.0f} -40 {r.uniform(-16,16):.0f} -80", "none", r.choice(["#b8902e", "#e8c868"]), 6) for _ in range(300))
    b += woman(980, 870, 1.75, dress="#e8e0d0", trim="#b8332a", hair="#3a2418", shawl="#b8332a", arms=((-56, -116), (90, -130)))
    b += path("M1140 660 Q1240 620 1230 540 Q1210 610 1128 626 Z", "#cfd6e0")
    b += peasant(300, 880, 1.1, 0, cap=None) + peasant(450, 890, 1.1, 3, ((-60, -110), (90, -160)))
    return svg(b, "#7ab0e0", "#f8ecc0")


@art("11_wedding", "A winter night: a young bride in a sleigh leaves her mother's house for a strange village beyond the snow", [[0.55, 0.6], [0.18, 0.55], [0.8, 0.25]])
def p11():
    b = moon(1320, 180) + forest(560, "#22344a", 5, 150) + rect(0, 580, 1600, 320, "#cfd8ea") + izba(240, 660, 1.2, True) + woman(440, 700, .8, dress="#4a4a6a", old=True, arms=((-54, -116), (90, -200)))
    b += horse(1220, 780, 1.0, "#3a2a20") + path("M720 700 H1010 Q1070 720 1040 790 H760 Q700 760 720 700 Z", "#8a3a30") + path("M690 810 H1070 Q1120 800 1120 770", "none", DWOOD, 14)
    b += woman(830, 760, .85, dress="#b8332a", shawl="#f1e8dc", mood="sad") + man(950, 760, .85, coat="#5a4a3a", cap="peak")
    return svg(b, "#202c50", "#6a7aa8")


@art("12_song", "Matrona and two of the wanderers sing together on a bench by her house at dusk, the others listening", [[0.45, 0.6], [0.8, 0.65], [0.2, 0.3]])
def p12():
    b = clouds(37, "#e8a890", 4) + hills(540, "#5a6a68", 2) + rect(0, 590, 1600, 310, "#7a7a4c") + izba(350, 700, 1.7, True) + birch(1380, 740, 1.25) + birch(1500, 720, .9)
    b += rect(620, 790, 500, 26, WOOD, 4) + rect(650, 816, 20, 60, DWOOD) + rect(1070, 816, 20, 60, DWOOD)
    b += woman(860, 850, 1.25, dress="#8a4a5a", shawl="#d8a84a", arms=((-30, -130), (30, -130))) + peasant(690, 870, 1.0, 1) + peasant(1050, 870, 1.0, 4, mood="closed") + peasant(1220, 880, .95, 6)
    return svg(b, "#5a5a90", "#f0b080")


@art("13_savely", "Savely, the old giant with a grey mane of hair, sits in the dark pine forest of Korega with a knife and a half-made bast shoe", [[0.5, 0.55], [0.15, 0.4], [0.85, 0.4]])
def p13():
    b = forest(520, "#2a4a40", 3, 260) + forest(640, "#1e3830", 8, 300) + rect(0, 640, 1600, 260, "#3a4a34") + pine(150, 780, 2.0, "#16302a") + pine(1440, 760, 2.2, "#16302a") + pine(330, 700, 1.3)
    b += ell(820, 800, 170, 50, "#6e4a34") + man(800, 800, 1.8, coat="#8a7a5a", trim="#e8dcc0", hair="#b8b4ac", beard="#c8c4bc", arms=((-40, -110), (40, -110)), tilt=4)
    b += ell(800, 602, 50, 22, "#c9a05a") + path("M858 598 l50 -40", "none", "#cfd6e0", 9) + glow(820, 420, 300, .18)
    return svg(b, "#3a5a68", "#8aa890")


@art("14_demushka", "Matrona kneels by a little grave with a wooden cross on a quiet evening hill, and old Savely stands apart with bowed head", [[0.45, 0.65], [0.75, 0.55], [0.5, 0.2]])
def p14():
    b = clouds(41, "#b8a8c8", 5) + hills(560, "#56666a", 4) + rect(0, 600, 1600, 300, "#66744c") + church(1380, 590, .45) + birch(200, 760, 1.3, "#c8b060")
    b += ell(820, 800, 130, 36, "#5a4634") + path("M820 790 V640 M780 680 H860 M796 718 L844 702", "none", WOOD, 14)
    b += woman(620, 860, 1.15, dress="#3a3448", shawl="#2a2430", arms=((20, -110), (80, -90)), mood="sad")
    b += man(1150, 830, 1.25, coat="#6a5a48", hair="#b8b4ac", beard="#c8c4bc", arms=((-40, -120), (30, -120)), tilt=16, mood="closed")
    return svg(b, "#6a70a0", "#e8b8a0")


@art("15_wolf", "A hungry she-wolf howls on a winter hill at the edge of the village, while a woman holds her little son behind her", [[0.68, 0.5], [0.3, 0.65], [0.5, 0.2]])
def p15():
    b = moon(820, 190, 70) + forest(540, "#1e2c44", 7, 120) + rect(0, 560, 1600, 340, "#c8d2e6") + hills(700, "#dde4f2", 5, 20) + izba(160, 620, .8, True)
    wolf = ell(0, -90, 130, 56, "#6a6a72") + path("M80 -110 Q130 -220 170 -240 L200 -262 L196 -214 Q170 -150 130 -70 Z", "#6a6a72") + path("M170 -242 L162 -282 L196 -254 Z", "#4a4a52")
    wolf += "".join(path(f"M{x} -70 L{x+d} 0", "none", "#5a5a62", 20) for x, d in ((-90, -14), (-40, 6), (60, -4), (100, 16))) + path("M-120 -100 Q-200 -90 -210 -30", "none", "#5a5a62", 28) + circ(172, -226, 6, "#ffd25a")
    b += at(1150, 760, 1.3, wolf)
    b += woman(440, 860, 1.25, dress="#8a3a40", shawl="#e8dcc0", arms=((-60, -100), (-90, -90))) + man(320, 860, .65, coat="#8a7a5a", cap="peak", hair="#c9a46a")
    return svg(b, "#1a2444", "#56689a")


@art("16_hungry", "The hungry year: a bare grey field under a heavy sky, a thin peasant among empty ears, and a mother dividing a last loaf among her children", [[0.3, 0.6], [0.7, 0.65], [0.5, 0.2]])
def p16():
    r = R(43)
    b = clouds(43, "#6a6a70", 12, 20, 340) + hills(560, "#6a6458", 3) + rect(0, 600, 1600, 300, "#8a7c5c")
    b += "".join(path(f"M{(x := r.uniform(0, 1600)):.0f} {(y := r.uniform(620, 880)):.0f} l{r.uniform(-20,20):.0f} -46", "none", "#b8a878", 4) for _ in range(120))
    b += man(420, 850, 1.2, coat="#6a6a5a", hair="#6a5a48", beard="#7a6a58", mood="pale", ragged=True, arms=((-50, -80), (50, -80)), tilt=10)
    b += woman(1080, 830, 1.2, dress="#5a5a68", shawl="#3a3a48", arms=((20, -110), (90, -120)), mood="sad") + ell(1190, 690, 34, 20, "#a87a40")
    b += man(1260, 850, .6, coat="#7a6a5a", hair="#c9a46a", arms=((-90, -200), (-30, -150))) + woman(1360, 855, .55, dress="#8a6a6a")
    return svg(b, "#7a7c88", "#c8bca0")


@art("17_governor", "Through the frosty night Matrona walks to the town, where the lamps of the governor's house shine above the snowbound street", [[0.3, 0.65], [0.7, 0.4], [0.5, 0.15]])
def p17():
    b = moon(300, 170, 48) + rect(0, 600, 1600, 300, "#cfd8ea") + building(850, 660, 620, 360, "#d8c08a", lit=.55, seed=9, columns=True) + building(80, 640, 260, 190, "#8a8aa0", lit=.2, seed=3)
    b += path("M760 640 Q640 760 300 900 H900 Q960 740 900 640 Z", "#b8c2d8")
    b += woman(520, 850, 1.3, dress="#6a3a40", shawl="#d8a84a", arms=((-40, -120), (50, -110)), mood="sad")
    r = R(47)
    b += "".join(circ(r.uniform(0, 1600), r.uniform(0, 880), r.uniform(2, 6), "#fff", .8) for _ in range(220))
    return svg(b, "#182448", "#4a5c90")


@art("18_keys", "A parable: the keys to women's happiness lie lost at the bottom of the deep blue sea, where a great fish swims past them", [[0.45, 0.75], [0.7, 0.35], [0.3, 0.25]])
def p18():
    b = waves(140, 330, "#3a7a9a", "#447f9e", "#e8f4f8", 30, 5) + rect(0, 330, 1600, 570, "#245a78") + rect(0, 560, 1600, 340, "#1a4460") + path("M0 800 Q400 750 800 800 T1600 790 V900 H0 Z", "#c8b080")
    fish = ell(0, 0, 190, 80, "#7ab0b0") + path("M170 0 L290 -80 V80 Z", "#7ab0b0") + circ(-110, -20, 16, WHITE) + circ(-114, -20, 8, INK) + path("M-186 20 q40 18 76 0", "none", INK, 7)
    b += at(1100, 420, 1.2, fish)
    for x, rot in ((560, -20), (700, 14), (830, 50)):
        b += at(x, 790, 1.3, circ(-60, 0, 30, "none") + path("M-60 -28 a28 28 0 1 0 .1 0 M-32 0 H60 M36 0 V26 M56 0 V20", "none", GOLD, 13), 1, rot)
    b += "".join(path(f"M{x} 830 q-40 -90 10 -160 q40 -70 0 -150", "none", "#3f8a5a", 18) for x in (120, 210, 1380, 1480))
    return svg(b, "#f0c8a0", "#f8e4c0")


@art("19_willow", "Under an old willow at the edge of the village the men sit on logs and feast, and the deacon's sons come to join them", [[0.45, 0.6], [0.78, 0.7], [0.2, 0.3]])
def p19():
    b = clouds(53, "#f4d0a8", 4) + hills(500, "#6a8a78", 8) + rect(0, 520, 1600, 80, "#6a9ac0") + rect(0, 590, 1600, 310, "#8a9a50") + willow(620, 780, 2.2) + izba(1420, 600, .6, True)
    b += rect(300, 800, 620, 46, WOOD, 22) + barrel(1060, 830, .9)
    for i, x in enumerate((370, 500, 640, 780)):
        b += peasant(x, 850, .85, i, ((-50, -110), (70, -170) if i % 2 else (50, -110)))
    b += man(1240, 870, 1.05, coat="#2e2a3a", hair="#8a5a30", cap=None) + man(1360, 865, .95, coat="#3a3a4a", hair="#a85a30", cap=None)
    return svg(b, "#7a96c8", "#f8cc98")


@art("20_bitter_songs", "The peasants sing their bitter songs: a bent serf toils past the landlord's white house under a red evening sky", [[0.3, 0.65], [0.75, 0.45], [0.5, 0.2]])
def p20():
    b = clouds(59, "#c8605a", 7) + hills(540, "#5a4a58", 6) + manor_(1200, 600, .8) + rect(0, 600, 1600, 300, "#6a5a40")
    b += man(480, 850, 1.35, coat="#8a7a5a", hair="#4a3020", beard="#4a3020", ragged=True, mood="pale", rot=16, arms=((-20, -90), (70, -80)), tilt=14)
    b += ell(455, 560, 110, 70, "#a89068", 1, 16) + path("M560 700 L520 850", "none", DWOOD, 10) + birch(100, 720, 1.0, "#8a7040")
    return svg(b, "#5a3a58", "#e87a5a")


def manor_(x, y, s=1.0):
    g = rect(-260, -170, 520, 170, "#e6d8b0") + path("M-280 -170 L0 -270 L280 -170 Z", "#5f7a5a") + "".join(rect(-102 + i * 40, -160, 16, 160, "#f6f0e0") for i in range(6))
    g += "".join(rect(a, -128, 34, 56, "#ffd37a") for a in (-230, -180, 146, 196))
    return at(x, y, s, g)


@art("21_pilgrims", "The pilgrim's tale of two great sinners: the old robber Kudeyar saws at a giant oak with a knife", [[0.4, 0.6], [0.65, 0.3], [0.2, 0.3]])
def p21():
    b = moon(1360, 160, 46) + forest(560, "#2a3c48", 11, 190) + rect(0, 600, 1600, 300, "#3e4a36") + oak(1000, 830, 1.75, "#3f6040")
    b += man(720, 850, 1.3, coat="#2e2a30", trim="#6a5a4a", hair="#c8c4bc", beard="#d8d4cc", arms=((60, -150), (150, -160)), ragged=True, mood="sad", rot=6)
    b += path("M915 648 L1000 640", "none", "#dfe6f0", 14) + path("M895 650 L916 648", "none", "#4a3628", 18) + glow(960, 640, 110, .35)
    return svg(b, "#26345a", "#8a86a0")


@art("22_old_new", "A wounded old soldier with a cross on his chest and his niece Justinushka by the Volga play on wooden spoons before the gathered village", [[0.5, 0.55], [0.2, 0.65], [0.8, 0.65]])
def p22():
    b = clouds(61, "#fff", 4) + hills(490, "#7f9c7a", 9) + rect(0, 510, 1600, 90, "#6a9ac0") + rect(0, 590, 1600, 310, "#a89a60") + willow(1500, 700, 1.2) + boat(300, 580, .8)
    b += man(780, 830, 1.35, coat="#5a6a4a", trim="#c8b070", cap="peak", capc="#3a4a3a", hair="#b8b4ac", beard="#b8b4ac", arms=((-90, -170), (20, -150)), ragged=True)
    b += circ(803, 610, 12, GOLD) + ell(660, 590, 24, 14, "#c89050") + ell(815, 612, 0, 0, GOLD) + woman(970, 830, 1.1, dress="#b8566a", arms=((-80, -130), (54, -116)))
    for i, x in enumerate((230, 370, 500, 1200, 1330)):
        b += peasant(x, 870, .9, i, flip=1 if x < 800 else -1)
    return svg(b, "#88b4dc", "#f6e8c8")


@art("23_dawn", "At sunrise young Grisha Dobrosklonov walks above the Volga composing his song, while barge haulers far below pull their load", [[0.35, 0.5], [0.72, 0.65], [0.6, 0.25]])
def p23():
    b = glow(1100, 420, 500, .45, "#ffe8a0") + circ(1100, 430, 90, "#fff2c0") + hills(470, "#8a90a8", 5) + rect(0, 490, 1600, 300, "#7aa0c4") + waves(500, 760, "#7aa0c4", "#86acca", "#fff0d0", 14, 9)
    b += ship(1300, 620, .5, sails="#e8d8b8") + path("M1220 600 Q1050 690 860 700", "none", "#4a3628", 4)
    b += "".join(man(x, 745, .36, coat="#3a3240", cap=None, rot=24, arms=((-20, -130), (30, -140))) for x in (800, 850, 900))
    b += path("M0 560 Q300 560 520 700 Q660 800 760 900 H0 Z", "#66824a") + rect(0, 740, 1600, 30, "#b8a878", 0, .0)
    b += man(330, 690, 1.3, coat="#3a3a5a", hair="#a8582e", cap=None, arms=((-80, -110), (100, -240))) + birch(90, 720, 1.1) + church(1470, 480, .35)
    return svg(b, "#8098c8", "#fcd8a0")


def cover(ru=False):
    b = glow(1500, 1500, 1100, .45, "#ffe6a0") + circ(1500, 1520, 300, "#f8eecc")
    b += at(0, 640, 1.875, hills(700, "#6a8070", 5, 60) + church(1250, 690, .5) + izba(300, 690, .5) + izba(450, 680, .4))
    b += rect(0, 1900, 3000, 1100, "#b89a48") + path("M1380 1900 Q1600 2300 900 3000 H2400 Q1900 2300 1470 1900 Z", "#e0c890")
    b += at(420, 2780, 1.0, pole(0, 0))
    for i, x in enumerate((560, 870, 1180, 1500, 1820, 2130, 2440)):
        up = ((-90, -250), (60, -110)) if i % 3 == 0 else ((-70, -120), (96, -220)) if i % 3 == 1 else ((-60, -100), (60, -120))
        b += peasant(x, 2620 + (i % 2) * 120, 2.1, i, up, 1 if i < 4 else -1)
    author = "НИКОЛАЙ НЕКРАСОВ" if ru else "NIKOLAI NEKRASOV"
    b += f'<text x="1500" y="300" text-anchor="middle" font-family="Georgia, serif" font-size="112" letter-spacing="24" fill="#ffe08a">{author}</text><path d="M1180 390 H1820" stroke="#e0ac3c" stroke-width="8"/>'
    lines = ["Кому на Руси", "жить хорошо"] if ru else ["Who Is Happy", "in Russia?"]
    b += "".join(f'<text x="1500" y="{720+i*330}" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="300" fill="#fff8e8">{t}</text>' for i, t in enumerate(lines))
    return svg(b, "#1c2448", "#e89c6c", 3000, 3000)


def write():
    os.makedirs("art", exist_ok=True)
    for n, (fn, *_) in REG.items():
        open(f"art/{n}.svg", "w", encoding="utf-8").write(fn())
    open("art/cover.svg", "w", encoding="utf-8").write(cover())
    open("art/cover_ru.svg", "w", encoding="utf-8").write(cover(True))


if __name__ == "__main__":
    write()
    print("wrote", len(REG), "pictures and 2 covers")

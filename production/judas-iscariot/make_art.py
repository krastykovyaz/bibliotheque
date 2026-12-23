#!/usr/bin/env python3
"""The illustrations of «Judas Iscariot»: art/*.svg (1600x900) and the two covers (3000x3000). Flat colours; the same people look the same everywhere:
Jesus in a cream robe with a brown mantle, long dark hair and beard; Judas red-haired, thin, in a dull ochre robe, one pale blind eye; Peter broad, black-bearded, bare arms;
John young, fair-haired, in pale blue-grey; Thomas tall, grey-bearded; Matthew stout, bald; Mary Magdalene with long golden hair; Annas old, white-bearded, in a dark cap;
Caiaphas in plum and gold; Pilate in white with a crimson mantle. The crucifixion and the death of Judas are only suggested (a far cross, a tree, a rope never seen).
Run in this folder: it writes art/*.svg (render.py makes the PNGs)."""
import math, os, sys
import artlib
from artlib import *
from jart import *


def ground(y, col="#4a3328", col2=None):
    return rect(0, y, W, H - y, col) + (vgrad(0, y, W, H - y, col, col2) if col2 else "")


def dusk():
    return sky("#2c2442", "#a4503a", "#f0a458")


def day():
    return sky("#8cb4d8", "#cfe0e8", "#f3ead0")


def night():
    return sky("#0a0c20", "#1c2448", "#34406a")


# ================================================================ I
def sunset_gathering():
    b = dusk() + sun(1010, 560, 58) + hills_far(560) + jerusalem(1120, 640, .95, "#8a3c30") + hill(640, "#5a3430", 4, 18) + ground(700, "#3e2a26")
    b += jesus(760, 840, 1.45, 1, sit=True, arm=[(30, 40), (60, 20)]) + peter(500, 850, 1.35, 1, sit=True) + john(630, 870, 1.25, 1, sit=True) + thomas(330, 850, 1.3, 1, sit=True)
    b += apostle(190, 880, 1.2, 1, col="#8a6a56", sit=True) + apostle(1000, 890, 1.15, -1, col="#6a7a8a", hair="#5a3a2a", sit=True) + olive(1450, 700, 300, 7)
    b += mist(640, 80, "#f0a458", .15)
    return b


def judas_arrives():
    b = dusk() + sun(1250, 520, 50) + hills_far(540) + ground(660, "#43302a") + rect(0, 560, 460, 140, "#8d6a52") + rect(0, 540, 480, 24, "#6a4a3a")
    b += jesus(980, 840, 1.45, -1, sit=True) + john(780, 850, 1.3, -1, sit=True, tilt=-6) + peter(1190, 860, 1.3, -1, sit=True) + thomas(1340, 860, 1.2, -1, sit=True)
    b += judas(420, 850, 1.55, 1, tilt=18, arm=[(10, 52), (20, 96)], arm2=[(-6, 56), (-2, 100)])
    return b


def peter_octopus():
    b = interior("#7a5a42", "#3e2c22", 650, True, ("#2a3258", "#6a6aa0"), False)
    b += sky("#000000", "#000000") * 0 + lampx(560, 220, 1.3) + octopus(560, 840, 1.3) + rect(380, 800, 360, 14, "#8a5a38", 3)
    b += peter(300, 860, 1.6, 1, arm=[(60, 0), (110, -50)], arm2=[(-50, 10), (-90, -50)], tilt=-8)
    b += judas(780, 860, 1.4, -1, sit=True, tilt=10) + jesus(1060, 870, 1.4, -1, sit=True) + john(1230, 870, 1.2, -1, sit=True) + thomas(1390, 870, 1.2, -1, sit=True)
    return b


def thomas_studies():
    b = dusk() + hills_far(560) + ground(680, "#43302a") + rect(0, 580, 1600, 18, "#6a4a3a")
    ghost = "".join(path(f"M{1050+k*30} 820 C{1050+k*60} 880 {1000+k*70} 880 {960+k*80} 850", "none", RED, 10, op(.22)) for k in range(-3, 4))
    b += jesus(1100, 850, 1.5, -1, sit=True) + ghost + judas(1330, 860, 1.4, -1, sit=True, tilt=8)
    b += thomas(380, 880, 1.7, 1, tilt=6, arm=[(26, 40), (50, -30)]) + john(760, 880, 1.2, 1, sit=True)
    b += path("M540 420 L610 400", "none", INK, 4)
    return b


def moon_roof():
    b = night() + stars(8, 60, 500) + moon(1180, 190, 60) + jerusalem(700, 700, 1.1, "#241a30", "#ffc873") + rect(0, 700, W, 200, "#1c1620") + rect(-20, 720, 1640, 50, "#2c2230")
    b += "".join(robe(x, 690, .38, 1, col="#e8e8f0", hair="#202030", style="short") for x in (880, 960, 1030, 1110)) + "".join(ell(x - 24, 698, 28, 4, "#000", op(.4)) for x in (880, 960, 1030, 1110))
    b += judas(300, 900, 1.9, 1, sit=True, arm=[(30, 20), (14, -40)], arm2=[(-4, 50), (24, -80)], col="#6a5a3c")
    b += bird(1250, 100, 1.4, "#c8c8d8")
    return b


# ================================================================ II
def judas_tales():
    b = night() + stars(2, 40, 380) + hill(560, "#1c1620", 2, 16) + ground(640, "#2a1c18") + fire(800, 760, 1.5) + glow(800, 700, 520, "#ff9a3a", .35)
    b += peter(420, 860, 1.5, 1, sit=True, tilt=-10) + john(600, 880, 1.25, 1, sit=True, tilt=-6) + thomas(1180, 870, 1.3, -1, sit=True) + apostle(1340, 880, 1.2, -1, col="#7a8a9a", sit=True, tilt=8)
    b += judas(980, 870, 1.55, -1, arm=[(34, 20), (80, -50)], arm2=[(-30, 30), (-70, -20)], tilt=-6) + chest(1120, 880, 1.2)
    b += robe(240, 880, 1.2, 1, col="#6a6a8a", hair="#3a2a1c", beard=("#3a2a1c", 24), style="short", sit=True, tilt=8)
    return b


def peter_aside():
    b = day() + hills_far(520, ("#9a8a7a", "#b0a08a")) + ground(650, "#b09a7a", "#8a7658") + rect(0, 380, 560, 280, "#c9b08a") + rect(0, 360, 580, 26, "#a8906a") + olive(1300, 680, 260, 3)
    b += jesus(1380, 690, .55, -1, sit=True) + peter(480, 880, 1.7, 1, tilt=22, arm=[(30, 40), (70, 30)]) + judas(820, 880, 1.5, -1, tilt=-6)
    return b


def thomas_questions():
    b = dusk() + hills_far(600) + ground(700, "#3a2a24") + rect(0, 520, W, 24, "#8a6a52") + rect(0, 544, W, 160, "#a8866a")
    b += donkey(1250, 700, 1.15, -1, "#8a7a6a") + thomas(880, 880, 1.7, -1, sit=False, arm=[(20, 60), (36, 110)]) + judas(430, 880, 1.5, 1, sit=True, tilt=12) + lampx(200, 330, .8)
    return b


def village_goat():
    b = day() + hill(520, "#b2a47c", 3, 20) + ground(640, "#b8a47a", "#8a7658") + hut(260, 640, 1.3) + hut(640, 600, 1.0, "#d8c4a0") + palm(120, 620, 280)
    b += tufts(4, 640, 740, 10, "#6a7a44") + goat(1000, 780, 1.4, -1) + olive(1100, 760, 160, 5) + woman(820, 860, 1.5, 1, dress="#4a3a50", hair="#8a8a86", style="scarf", arm=[(40, -10), (90, -50)])
    b += apostle(1380, 700, .5, 1, col="#e8e0d0") + jesus(1450, 710, .55, 1) + judas(1220, 880, 1.2, -1) + thomas(1350, 880, 1.2, -1)
    return b


def crowd_stones():
    b = day() + hill(520, "#b8a888", 3, 22) + ground(660, "#a48e6e", "#7a6648") + hut(300, 640, 1.3, "#d2bc94") + hut(1280, 620, 1.1)
    for i, x in enumerate((90, 230, 370, 520)):
        b += robe(x, 840 + (i % 2) * 30, 1.35, 1, col=("#7a4a3a", "#3a5a6a", "#6a6a3a", "#8a5a6a")[i], hair="#2a1c14", beard=("#2a1c14", 24), style="short", arm=[(20, -20), (30, -110)]) + rock(x + 10, 560 + (i % 2) * 30, 34, 26, "#7a6d5f", i)
    b += judas(900, 900, 1.9, -1, arm=[(30, -20), (60, -130)], arm2=[(-40, 20), (-90, -40)], tilt=-8) + chest(780, 800, .8)
    b += jesus(1380, 770, .55, 1) + john(1450, 780, .5, 1) + peter(1300, 780, .55, 1)
    return b


def road_thomas():
    b = dusk() + sun(1200, 560, 44) + hills_far(580) + ground(640, "#8a7054") + road(600, 900, "#b09474")
    b += "".join(robe(900 + k * 44, 640 + k * 4, .26, 1, col=c, hair="#2a1c14", style="short") for k, c in enumerate(("#ece4d2", "#a0794c", "#c4ccd4", "#7c8288", "#9a8a6a"))) + dust(3, 20, 560, 660)
    b += thomas(560, 900, 1.8, 1, tilt=-8, arm=[(20, 50), (30, 100)]) + judas(780, 900, 1.9, -1, tilt=-14, arm=[(-20, 30), (-50, 20)], arm2=[(-10, 40), (-40, 60)])
    return b


def ravine_stones():
    b = sky("#24203a", "#6a4a52", "#c8785a") + path("M0 0 L520 0 L420 900 L0 900 Z", "#40382f") + path("M1600 0 L1100 0 L1220 900 L1600 900 Z", "#4a4034") + ground(700, "#5a4e42")
    b += boulders(5, 14, 640, 880, 70, 190) + judas(780, 840, 1.9, 1, sit=True, tilt=6, arm=[(30, 20), (62, 8)], arm2=[(20, 30), (60, 4)], col="#7a6848") + scorpion(1100, 860, 1.3)
    b += rock(660, 760, 280, 280, "#6d6256", 9) + mist(700, 200, "#24203a", .25)
    return b


# ================================================================ III
def noon_tent():
    b = day() + hill(430, "#b8a888", 2, 40) + hill(560, "#a89a76", 6, 30) + ground(700, "#b4a07c", "#8a7658") + boulders(4, 8, 640, 780, 80, 200, ["#b0a08a", "#9a8a76"])
    b += rock(250, 700, 280, 380, "#9a8a76", 3) + rock(940, 700, 300, 340, "#a39482", 5) + path("M330 330 L1050 330 L1130 400 L250 400 Z", "#b8484a") + path("M250 400 L1130 400 L1110 700 L270 700 Z", "#d4a35a", e=op(.35))
    b += jesus(690, 820, 1.35, 1, sit=True, tilt=0, arm=[(24, 50), (40, 70)]) + john(1180, 840, 1.25, -1, arm=[(20, 60), (40, 90)], tilt=14)
    b += ell(1240, 775, 20, 6, "#4a7aa8") + path("M1250 775 C1270 770 1280 776 1290 770", "none", "#4a7aa8", 5)
    b += apostle(220, 560, .5, 1, col="#9a8a6a") + apostle(1450, 520, .5, -1, col="#8a9aa6", hair="#4a3a2a") + dust(3, 12, 300, 700)
    return b


def stone_throwing():
    b = day() + hill(400, "#b0a07c", 2, 40) + hill(540, "#9c8c6a", 8, 40) + path("M0 600 L1600 760 L1600 900 L0 900 Z", "#a89478") + boulders(9, 8, 700, 880, 50, 140, ["#b0a08a", "#8d7f6f"])
    b += peter(600, 820, 1.8, 1, tilt=-14, arm=[(70, 10), (110, -30)], arm2=[(-40, 20), (-70, -20)]) + rock(640, 520, 130, 100, "#7a6d5f", 4) + apostle(330, 860, 1.5, 1, col="#8a6a56", tilt=10, arm=[(50, 10), (70, -40)])
    b += rock(900, 560, 70, 56, "#7a6d5f", 7) + rock(1080, 640, 60, 50, "#7a6d5f", 8) + rock(1260, 740, 56, 46, "#7a6d5f", 2) + path("M860 480 C1000 520 1160 600 1260 700", "none", "#00000026", 5)
    b += jesus(1330, 760, .9, -1, sit=True) + john(1470, 790, .8, -1, sit=True)
    return b


def judas_throws():
    b = day() + hill(430, "#b0a07c", 2, 40) + hill(560, "#9c8c6a", 8, 40) + ground(660, "#a89478", "#7a6648") + boulders(2, 7, 700, 880, 50, 130, ["#b0a08a", "#8d7f6f"])
    b += rock(560, 760, 360, 300, "#8d7f6f", 12) + peter(430, 880, 1.7, 1, tilt=10, arm=[(30, 0), (80, -20)]) + judas(960, 880, 1.8, -1, tilt=-18, arm=[(-40, 20), (-100, 30)], arm2=[(-20, 30), (-80, 50)])
    b += john(1240, 880, 1.3, -1) + thomas(1420, 880, 1.35, -1) + apostle(160, 860, 1.4, 1, col="#6a7a8a", hair="#2a2018") + dust(5, 14, 640, 800)
    return b


def bethany_house():
    b = interior("#8a6a4c", "#4a3226", 660, True, ("#2a2a50", "#6a5a8a"), True) + lampx(520, 230, 1.6) + lampx(900, 250, 1.3) + rug(700, 820, 560, "#7a3a34")
    b += jesus(720, 860, 1.5, -1, sit=True, arm=[(30, 20), (60, -30)]) + mary(520, 880, 1.35, 1, sit=True, tilt=-14) + john(960, 880, 1.3, -1, sit=True, tilt=8) + peter(1060, 880, 1.4, -1, sit=True)
    b += shade(.0) + path("M60 900 L60 330 C60 250 240 250 240 330 L240 900 Z", "#05030a") + judas(150, 900, 1.5, 1, col="#201820", hair="#3a1810", blind=False)
    return b


def night_groans():
    b = night() + stars(12, 70, 500) + moon(280, 190, 50) + rect(0, 640, W, 260, "#241c28") + rect(0, 620, W, 30, "#322638") + rect(80, 690, 760, 70, "#7a6a50", 8) + rect(100, 700, 740, 50, "#9a8a6a", 6)
    b += robe(450, 760, 1.5, 1, col="#6a5a3c", hair=RED, style="short", sit=True, tilt=70, blind=True, wide=1.2) + thomas(1060, 900, 1.8, -1, sit=True, tilt=6)
    b += glow(450, 700, 260, "#403058", .3)
    return b


# ================================================================ IV
def theft_discovered():
    b = interior("#8a6a4c", "#4a3226", 660, False) + path("M1060 660 L1060 280 C1060 160 1360 160 1360 280 L1360 660 Z", "#f3d9a0") + glow(1210, 450, 420, "#ffd890", .6)
    b += jesus(1210, 800, 1.45, -1, sit=True, arm=[(20, 40), (40, 70)]) + peter(560, 900, 1.8, 1, tilt=8, arm=[(30, 30), (90, 10)]) + judas(860, 900, 1.6, -1, tilt=10, arm=[(-30, 30), (-70, 20)], arm2=[(-20, 40), (-40, 70)])
    b += apostle(200, 880, 1.4, 1, col="#6a7a8a") + thomas(380, 880, 1.5, 1) + lampx(700, 200, 1.1)
    return b


def counting_coins():
    b = interior("#6a5440", "#3a2a20", 650, False) + lampx(800, 190, 1.5) + rug(800, 820, 600, "#5a2c2c")
    b += coins(740, 790, 26, 3, 120) + chest(960, 850, 1.3) + "".join(rect(600 + k * 30, 770 - k * 4, 22, 8 + k, GOLD, 2) for k in range(5))
    b += judas(640, 870, 1.5, 1, sit=True, tilt=10, arm=[(30, 50), (70, 60)]) + thomas(1180, 900, 1.8, -1, arm=[(20, 60), (40, 100)]) + glow(800, 800, 300, "#ffc873", .3)
    return b


def judas_quiet():
    b = interior("#7a6048", "#3e2c22", 660, True, ("#241f4a", "#5a4a80"), False) + lampx(520, 210, 1.4)
    b += jesus(640, 880, 1.5, 1, sit=True, arm=[(30, 20), (64, -10)]) + matthew(960, 900, 1.5, -1, arm=[(30, 20), (50, -80)]) + peter(1220, 900, 1.5, -1, sit=True) + john(1400, 900, 1.2, -1, sit=True)
    b += judas(230, 900, 1.2, 1, sit=True, tilt=4, arm=[(10, 60), (20, 40)], arm2=[(-4, 60), (10, 40)])
    return b


def who_is_first():
    b = day() + hills_far(500, ("#9a8a7a", "#b0a08a")) + ground(660, "#b09a7a", "#8a7658") + rect(0, 300, 760, 380, "#d2bc94") + rect(0, 276, 780, 26, "#a8906a") + rect(1100, 360, 500, 320, "#c9b08a")
    b += peter(540, 880, 1.8, 1, arm=[(30, 40), (100, 10)], tilt=8) + judas(900, 880, 1.6, -1, tilt=-6, arm=[(-20, 40), (-30, 80)]) + john(1350, 880, 1.3, -1) + tufts(5, 700, 860, 8, "#6a7a44")
    return b


def judas_thinks():
    b = night() + stars(4, 50, 420) + moon(1300, 170, 40) + rect(0, 700, W, 200, "#1e1622") + rect(0, 680, W, 30, "#2e2234")
    dome = path("M360 560 C360 160 1000 160 1000 560 Z", "#0c0812", op(.85))
    for k, (x, y, w, h) in enumerate(((420, 470, 180, 70), (640, 400, 210, 80), (500, 330, 200, 70), (700, 300, 160, 70), (590, 230, 170, 60))):
        dome += rect(x, y, w, h, ("#1a1426", "#241c32", "#150f20", "#2a2038", "#1e1730")[k], 12)
    b += dome + judas(680, 780, 1.9, 1, sit=True, tilt=-4, arm=[(20, 50), (50, 20)], col="#6a5a3c") + peter(1260, 830, 1.2, -1, col="#6a5238", tilt=10)
    return b


# ================================================================ V
def annas_house():
    b = interior("#5a4048", "#2e2226", 680, False) + path("M120 680 L120 260 C120 140 420 140 420 260 L420 680 Z", "#2a1a28") + rect(1000, 100, 24, 580, "#8a6a42") + rect(1200, 100, 24, 580, "#8a6a42")
    b += lampx(620, 200, 1.4) + lampx(1100, 200, 1.4) + rect(900, 660, 420, 220, "#4a2c3c", 6)
    b += annas(1130, 880, 1.9, -1, sit=True, arm=[(20, 40), (50, 60)]) + judas(520, 900, 1.9, 1, tilt=28, arm=[(10, 70), (20, 120)], arm2=[(-10, 70), (-6, 120)])
    return b


def annas_waits():
    b = night() + stars(9, 40, 300) + rect(0, 560, W, 340, "#2a2230") + rect(300, 160, 1000, 440, "#6a5a50") + rect(300, 140, 1000, 26, "#4a3a34")
    b += path("M700 600 L700 330 C700 260 900 260 900 330 L900 600 Z", "#3a2418") + rect(880, 450, 14, 14, GOLD) + lampx(560, 360, 1.0) + lampx(1040, 360, 1.0)
    b += rect(430, 220, 80, 100, "#f3d9a0") + rect(1090, 220, 80, 100, "#f3d9a0") + glow(470, 270, 200, "#ffc873", .4)
    b += judas(800, 880, 1.7, -1, tilt=-8, arm=[(14, 40), (50, 10)]) + path("M0 780 C400 760 1200 790 1600 770 L1600 900 L0 900 Z", "#1a141c", op(.5))
    return b


def haggling():
    b = interior("#5a4048", "#2e2226", 680, False) + lampx(800, 180, 1.5) + table_low(800, 760, 420, "#6a4a34") + coins(800, 745, 6, 2, 60)
    b += annas(1130, 880, 1.9, -1, sit=True, arm=[(20, 50), (70, 50)]) + judas(470, 880, 1.8, 1, tilt=8, arm=[(30, 30), (90, 10)], arm2=[(-10, 50), (-30, 90)])
    return b


def the_frenzy():
    b = interior("#5a4048", "#2e2226", 680, False) + lampx(800, 180, 1.5)
    b += annas(1250, 880, 1.6, -1, sit=True, tilt=-12, arm=[(0, 30), (-10, 20)]) + judas(600, 900, 2.0, 1, tilt=18, arm=[(50, 30), (130, 0)], arm2=[(-40, 20), (-110, -10)])
    r = R(7)
    b += "".join(coin(r.uniform(300, 1300), r.uniform(150, 620), 13) for _ in range(12)) + path("M0 0", "none")
    return b


def jesus_sleeps():
    b = interior("#6a5444", "#3a2a22", 700, False) + path("M1060 700 L1060 250 C1060 130 1380 130 1380 250 L1380 700 Z", "#f0b070") + jerusalem(1220, 640, .55, "#6a3a34") + glow(1220, 450, 400, "#ffb070", .4)
    b += rect(0, 0, 80, H, "#3a2a22") + jesus(640, 900, 1.8, 1, sit=True, tilt=-18) + judas(300, 900, 1.9, 1, tilt=28, arm=[(40, 20), (90, -10)], arm2=[(10, 40), (60, -30)], col="#7a6440")
    b += peter(1450, 820, .9, 1, col="#6a5238") + shade(.18, "#1a0c0c")
    return b


def judas_tenderness():
    b = day() + hill(520, "#b8a888", 3, 22) + ground(700, "#b09a7a", "#8a7658") + hut(240, 680, 1.4, "#d2bc94") + palm(1450, 700, 300)
    b += jesus(1060, 870, 1.6, -1, sit=True, arm=[(30, 40), (50, 70)]) + child(1230, 880, 1.8, -1, col="#c8584a") + mary(560, 880, 1.5, 1, dress="#8a3a4a", arm=[(30, 40), (60, 20)])
    b += judas(820, 890, 1.7, 1, tilt=8, arm=[(20, 50), (90, 30)], arm2=[(-4, 30), (60, 0)]) + "".join(circ(870 + k * 12, 600 + (k % 2) * 14, 11, c) for k, c in enumerate(("#e84a6a", "#f4e04a", "#f4f4f4", "#e84a6a")))
    b += tufts(3, 760, 880, 14, "#6a7a44")
    return b


# ================================================================ VI
def judas_warns():
    b = day() + hills_far(500, ("#9a8a7a", "#b0a08a")) + ground(660, "#b09a7a", "#8a7658") + rect(0, 400, 620, 270, "#d2bc94") + rect(0, 380, 640, 24, "#a8906a")
    b += sword(300, 860, -20, 150, 1.3) + sword(380, 870, 24, 150, 1.3)
    b += judas(760, 900, 1.9, 1, arm=[(30, 30), (60, -40)], tilt=6, arm2=[(-20, 50), (-10, 100)]) + john(1160, 900, 1.4, -1, tilt=-6) + apostle(1320, 900, 1.45, -1, col="#6a7a8a") + peter(1470, 900, 1.5, -1)
    return b


def judas_and_mary():
    b = dusk() + hills_far(580) + ground(690, "#3e2a26") + rect(0, 560, W, 22, "#8a6a52") + palm(1480, 700, 320)
    b += mary(520, 890, 1.6, 1, sit=True, tilt=-18, dress="#8a3a4a") + judas(900, 890, 1.6, -1, sit=True, tilt=8) + rect(716, 760, 22, 46, "#7a5a3a", 4) + path("M727 760 C727 700 727 690 727 660", "none", "#4a7a3a", 6) + circ(727, 650, 18, "#f4f0e8") + circ(727, 650, 7, "#f0d060")
    return b


def hosanna():
    b = day() + sky("#9ec4e0", "#f0e0b0") * 0 + hills_far(430, ("#b8a888", "#a89878")) + jerusalem(1160, 560, 1.15, "#b06a4a") + ground(620, "#c8b088", "#9a8660") + road(620, 900, "#d8c4a0")
    b += palm(160, 700, 380) + palm(1480, 700, 360) + palm(1320, 640, 280)
    for k in range(12):
        b += robe(120 + k * 130, 760 + (k % 3) * 40, .7, 1 if k % 2 else -1, col=("#a86a4a", "#4a6a8a", "#8a8a4a", "#aa6a7a")[k % 4], hair="#2a1c14", style="short", arm=[(20, -10), (36, -80)])
    b += donkey(760, 840, 1.3, 1, "#9a8a7a") + jesus(740, 700, 1.1, 1, arm=[(30, 40), (60, 20)]) + rect(900, 820, 220, 14, "#c04a4a", 6) + rect(300, 830, 220, 14, "#4a7ac0", 6)
    b += judas(1260, 900, 1.5, -1, col="#7a6440", tilt=-8)
    return b


def peter_exults():
    b = interior("#7a5a42", "#3e2c22", 660, False) + lampx(520, 200, 1.5) + lampx(1060, 200, 1.4) + rug(700, 830, 800, "#6a2a2a")
    b += peter(520, 900, 2.0, 1, arm=[(70, 10), (120, -50)], arm2=[(-60, 10), (-110, -40)], tilt=-10) + john(300, 900, 1.35, 1, sit=True)
    b += thomas(1260, 900, 1.8, -1, tilt=-6) + judas(1100, 900, 1.9, 1, tilt=16, arm=[(40, 30), (110, 10)]) + shade(.1)
    return b


def before_the_feast():
    b = interior("#5a4838", "#2e2018", 680, True, ("#141a3a", "#3a3a6a")) + lampx(560, 210, 1.5) + table_low(560, 770, 700, "#6a4a34")
    b += bread(400, 780, 1.4) + bread(540, 784, 1.4) + cup_(680, 780, 1.6) + cup_(800, 780, 1.6) + cup_(260, 780, 1.6)
    b += thomas(1100, 900, 1.9, -1, tilt=-4) + judas(1330, 900, 1.7, -1, tilt=-8, col="#6a5a3c")
    return b


def evening_farewell():
    b = dusk() + sun(220, 600, 54) + hills_far(600) + ground(700, "#3a2a26")
    b += "".join(path(f"M{x} 830 L{x+700} 880 L{x+660} 900 L{x-20} 870 Z", "#00000028") for x in (380, 640)) + jesus(1080, 880, 1.7, -1, sit=True, tilt=4) + judas(430, 900, 1.9, -1, tilt=-6, arm=[(-30, 40), (-60, 30)], arm2=[(10, 50), (24, 98)])
    b += olive(1450, 720, 300, 6) + mist(700, 120, "#f0a458", .1)
    return b


# ================================================================ VII
def moonlit_streets():
    b = night() + stars(6, 30, 200) + moon(1320, 130, 44) + rect(0, 0, 560, H, "#3a3a4e") + rect(1040, 0, 560, H, "#2e2e42") + rect(560, 520, 480, 380, "#5a5a6a") + path("M560 520 L1040 520 L1040 480 L560 480 Z", "#4a4a5a")
    b += path("M600 900 L1000 900 L860 520 L740 520 Z", "#9a9aa6", op(.5)) + path("M0 0 L560 120 L560 900 L0 900 Z", "#464658") + glow(1000, 600, 500, "#c8d0ff", .18)
    for k, x in enumerate((780, 860, 940, 1020)):
        b += robe(x - 340, 720 + k * 4, .5, 1, col="#e8e8f0", hair="#202030", style="short") if False else ""
    b += jesus(660, 900, 1.3, 1) + peter(480, 880, 1.45, 1, col="#8a6a44") + john(330, 880, 1.2, 1, col="#b4bcc8") + thomas(160, 880, 1.3, 1)
    b += "".join(path(f"M{x} {y} l36 -150 l30 150 z", "#0a0a14", op(.55)) for x, y in ((90, 720), (240, 700), (410, 690), (570, 700)))
    return b


def gethsemane_sleep():
    b = night() + stars(3, 60, 400) + moon(1340, 150, 40) + hill(560, "#16202a", 3, 20) + ground(640, "#1c2a24") + olive(260, 640, 440, 4) + olive(900, 620, 480, 5) + olive(1420, 660, 380, 6)
    b += "".join(path(f"M{x} {y} q60 -70 150 -20 q40 30 60 20 l0 30 l-210 0 z", c) for x, y, c in ((300, 840, "#a0794c"), (560, 860, "#c4ccd4"), (800, 840, "#7c8288")))
    b += robe(700, 700, .7, 1, col="#e8e0d0", hair="#4a2f20", beard=("#4a2f20", 30), style="long", sit=True, tilt=20) + glow(700, 600, 220, "#c8d0ff", .22) + shade(.1)
    return b


def the_kiss():
    b = night() + stars(2, 30, 300) + hill(500, "#16202a", 3, 20) + ground(650, "#1c2a24") + olive(1480, 660, 420, 4) + olive(120, 700, 440, 5)
    b += "".join(torch(x, 330 + (k % 2) * 40, 1.6) for k, x in enumerate((300, 520, 1120, 1320))) + glow(800, 520, 640, "#ff9a3a", .22)
    b += "".join(soldier(x, 900, 1.25, 1 if x < 800 else -1) for x in (180, 300, 1330, 1470)) + jesus(840, 900, 1.8, -1, arm=[(20, 60), (36, 110)]) + judas(600, 900, 1.9, 1, tilt=-12, arm=[(30, 40), (60, 0)], col="#7a6440")
    return b


def flight_in_garden():
    b = night() + stars(8, 40, 300) + moon(260, 140, 40) + hill(560, "#16202a", 3, 20) + ground(650, "#1c2a24") + olive(1400, 640, 440, 5)
    b += sword(780, 880, 80, 120, 1.0) + glow(1000, 500, 700, "#ff9a3a", .18) + torch(1060, 360, 1.6) + torch(1200, 420, 1.4)
    b += soldier(1060, 900, 1.3, -1) + soldier(1220, 900, 1.3, -1) + jesus(1150, 900, 1.5, -1)
    for k, (x, c) in enumerate(((220, "#a0794c"), (420, "#c4ccd4"), (560, "#7c8288"), (680, "#6a7a8a"))):
        b += robe(x, 880 - (k % 2) * 40, 1.45, 1, col=c, hair="#2a2018", beard=("#2a2018", 24), style="short", tilt=-14, arm=[(30, -20), (70, -50)], arm2=[(-30, -10), (-70, -30)]) + path(f"M{x-110} {800-(k%2)*40} q-50 -40 -110 -10", "none", "#c8c4b8", 10, op(.6))
    return b


def courtyard_fires():
    b = night() + stars(5, 30, 260) + rect(0, 380, W, 520, "#2a2230") + rect(0, 360, W, 30, "#463a48") + path("M1200 380 L1200 160 L1560 160 L1560 380 Z", "#3a3040") + rect(1260, 220, 60, 90, "#f3d9a0") + glow(1290, 270, 240, "#ffc873", .3)
    b += glow(560, 760, 620, "#ff9a3a", .35) + fire(560, 800, 2.0)
    b += judas(380, 900, 1.9, 1, tilt=10, arm=[(60, 30), (120, 10)], arm2=[(40, 40), (110, 24)], col="#7a6440") + soldier(800, 900, 1.3, -1) + soldier(1000, 900, 1.3, -1)
    b += peter(1400, 760, .8, 1, col="#5a4430", tilt=14) + path("M1380 700 L1480 700", "none", "#00000000", 1)
    return b


def guardroom_window():
    b = night() + stars(7, 20, 200) + rect(0, 0, W, H, "#241c26") + rect(500, 160, 600, 700, "#3a2e3a") + rect(500, 140, 600, 40, "#2e2430") + rect(640, 300, 320, 200, "#ffc060") + glow(800, 400, 700, "#ffb040", .4)
    b += "".join(rect(660 + k * 60, 300, 12, 200, "#1a141a") for k in range(5)) + rect(640, 396, 320, 12, "#1a141a")
    b += rect(0, 700, W, 200, "#1a1420") + judas(380, 900, 2.1, 1, tilt=12, arm=[(50, 20), (110, -30)], arm2=[(40, 20), (100, -20)], col="#6a5a3c") + glow(560, 560, 400, "#ffb040", .2)
    b += rect(1180, 540, 120, 18, "#2a2030") + torch(1300, 300, 1.4)
    return b


def dawn_over_courtyard():
    b = sky("#3a3a6a", "#e8887a", "#ffd890") + sun(1180, 520, 70, "#ffe0a0") + rect(0, 460, W, 440, "#4a3a40") + rect(0, 440, W, 30, "#6a5258") + path("M0 440 L500 440 L500 260 L300 200 L0 260 Z", "#5a4650")
    b += rect(560, 740, 200, 30, "#2a2024", 10) + path("M600 740 C580 640 640 600 620 520 C660 600 700 640 680 740 Z", "#e8a8a8", op(.4))
    b += judas(820, 900, 2.0, 1, tilt=-6, arm=[(10, 60), (20, 110)], arm2=[(0, 60), (10, 110)], col="#7a6440") + mist(620, 200, "#ffd890", .12)
    return b


# ================================================================ VIII
def judas_the_betrayer():
    b = day() + sky("#c8a888", "#e8c8a0") * 0 + rect(0, 0, W, H, "#b8946a") + rect(0, 0, 340, H, "#a8845c") + rect(1260, 0, 340, H, "#a8845c") + path("M340 900 L1260 900 L1000 360 L600 360 Z", "#d8bc90")
    b += rect(560, 80, 480, 280, "#e8d2a8") + glow(800, 240, 300, "#fff0c8", .35)
    b += judas(800, 900, 1.9, 1, arm=[(10, 60), (20, 110)], arm2=[(0, 60), (10, 110)], col="#7a6440")
    for k, (x, y, f) in enumerate(((330, 860, 1), (230, 900, 1), (1330, 870, -1), (1450, 900, -1), (540, 760, 1), (1130, 770, -1))):
        b += robe(x, y, 1.3 - k * .05, f, col=("#6a4a3a", "#3a5a6a", "#6a6a3a", "#7a4a6a", "#8a6a4a", "#4a4a6a")[k], hair="#2a1c14", beard=("#2a1c14", 24), style="short", arm=[(30, 0), (90, -20)], arm2=[(-10, 40), (0, 90)])
    return b


def thomas_in_alley():
    b = rect(0, 0, W, H, "#a8845c") + rect(0, 0, 420, H, "#8a6a48") + rect(1180, 0, 420, H, "#7a5c3e") + path("M420 900 L1180 900 L920 300 L680 300 Z", "#d8bc90") + rect(680, 0, 240, 300, "#e8d2a8") + path("M0 0 L420 100 L420 900 L0 900 Z", "#6a5238", op(.4))
    b += thomas(560, 900, 1.9, -1, arm=[(30, 40), (90, 0)], arm2=[(-10, 60), (60, 20)]) + judas(1000, 900, 1.9, -1, tilt=-10, arm=[(-30, 40), (-60, 30)])
    b += "".join(robe(780 + k * 40, 480, .3, -1, col="#9a8a6a", hair="#2a1c14", style="short") for k in range(3))
    return b


def pilate_balcony():
    b = day() + sky("#d8b878", "#f8e8b8") * 0 + rect(0, 0, W, H, "#c8ae82") + rect(0, 560, W, 340, "#9a8260")
    b += "".join(rect(x, 80, 60, 500, "#e8dcc0") + rect(x - 8, 70, 76, 20, "#d0c4a4") for x in (100, 500, 1100, 1440)) + rect(0, 560, W, 26, "#d8c8a4") + rect(0, 580, W, 320, "#6a5238")
    r = R(8)
    for k in range(26):
        x = 40 + k * 62
        b += robe(x, 900 + (k % 3) * 8, .85, 1, col=("#4a3a30", "#3a3040", "#5a4636", "#2e2a3a")[k % 4], hair="#1c1410", style="short", arm=[(24, -20), (30, -100)] if k % 2 else [(16, 66), (34, 112)])
    b += pilate(1020, 620, 1.35, 1, arm=[(30, 20), (70, 10)], arm2=[(-10, 30), (30, 40)]) + rect(1100, 560, 80, 20, "#b8b4a8", 6) + jesus(520, 620, 1.25, 1, mantle="#a83a3a", arm=[(10, 70), (16, 110)])
    b += soldier(340, 620, 1.3, 1) + soldier(700, 620, 1.3, -1) + shade(.0)
    return b


def road_to_golgotha():
    b = dusk() + sun(1250, 520, 50, "#ffd070") + hills_far(520) + ground(620, "#8a7054") + path("M0 900 C400 800 800 700 1500 560 L1600 570 L1600 640 C900 780 500 900 200 900 Z", "#b09474") + boulders(4, 8, 700, 880, 40, 100)
    b += "".join(robe(900 + k * 60, 590 - k * 6, .34, 1, col=c, hair="#201810", style="short") for k, c in enumerate(("#9a2a22", "#ece4d2", "#9a2a22", "#8a8a8a", "#9a2a22")))
    b += "".join(line(900 + k * 60 + 14, 590 - k * 6, 900 + k * 60 + 14, 470 - k * 6, "#4a2c18", 3) for k in (0, 2, 4))
    b += mary(300, 900, 1.6, 1, tilt=-14, dress="#8a3a4a", arm=[(20, 30), (30, -20)]) + woman(500, 900, 1.5, 1, dress="#4a5a7a", hair="#3a2a20", style="scarf", tilt=-12, arm=[(20, 30), (36, -10)])
    b += judas(780, 900, 1.8, 1, tilt=8, arm=[(30, 40), (60, 30)], col="#7a6440")
    return b


def cross_on_hilltop():
    b = sky("#2a2040", "#b0503a", "#f09a50") + sun(1180, 600, 70, "#ffc060") + hill(560, "#5a2c2a", 5, 20) + path("M0 900 L0 640 C300 600 700 540 1000 520 C1300 500 1500 540 1600 560 L1600 900 Z", "#3a2024")
    b += cross(1000, 540, 260) + cross(900, 546, 210) + cross(1100, 546, 210) + "".join(robe(760 + k * 40, 700 + k * 6, .3, 1, col="#2a1c20", hair="#100808", style="short") for k in range(8)) + mist(500, 160, "#f09a50", .12)
    b += judas(360, 900, 2.0, -1, tilt=-4, arm=[(10, 60), (20, 110)], arm2=[(0, 60), (30, 20)], col="#3a2a22", hair="#5a2a14", blind=False)
    return b


def judas_alone_on_hill():
    b = sky("#3a2a58", "#e8785a", "#ffc070") + sun(260, 640, 70, "#ffd890") + hills_far(600, ("#7a3a3e", "#9a4a40")) + path("M0 900 L0 700 C400 660 800 700 1600 640 L1600 900 Z", "#3a2226")
    b += judas(900, 900, 2.4, 1, arm=[(30, 60), (60, 90)], arm2=[(-10, 60), (10, 110)], col="#6a5430") + bird(1300, 200, 1.6) + bird(1400, 260, 1.2) + mist(660, 200, "#ffc070", .1)
    return b


# ================================================================ IX
def before_sanhedrin():
    b = rect(0, 0, W, H, "#6a5048") + rect(0, 640, W, 260, "#3a2a2c") + "".join(rect(x, 60, 70, 600, "#9a8268") + rect(x - 8, 50, 86, 24, "#b8a284") for x in (60, 480, 1060, 1480)) + lampx(800, 180, 1.4)
    for k, (x, c) in enumerate(((330, "#e6e0d0"), (520, "#2c3c64"), (720, "#5a2a5a"), (920, "#e0d8c8"), (1120, "#3a2c4a"), (1300, "#6a5a3a"))):
        b += robe(x, 700 + (k % 2) * 12, 1.2, -1 if x > 800 else 1, col=c, mantle="#c8a850" if k % 2 else None, hair="#d0d0c8" if k % 2 == 0 else "#2a2020", beard=("#d0d0c8", 36), style="bald" if k % 2 == 0 else "short", hat="cap" if k < 3 else None, sit=True)
    b += robe(970, 760, .8, -1, col="#4a4a5a", hair="#2a2020", style="short", sit=True) + judas(150, 900, 2.0, 1, tilt=26, arm=[(10, 70), (16, 120)], arm2=[(-10, 70), (-4, 120)], col="#7a6440")
    return b


def silver_thrown():
    b = interior("#5a4048", "#2e2226", 700, False) + lampx(800, 170, 1.5) + table_low(1000, 770, 560, "#6a4a34")
    b += annas(1080, 900, 1.8, -1, sit=True, tilt=-14, arm=[(-30, 30), (-40, -40)]) + caiaphas(1340, 900, 1.5, -1, sit=True, tilt=-10, arm=[(-30, 30), (-30, -40)])
    r = R(5)
    b += "".join(coin(r.uniform(420, 1300), 300 + (x_ := r.uniform(0, 1)) * 440, 14) for _ in range(28))
    b += "".join(path(f"M{r.uniform(300, 700):.0f} {r.uniform(300, 500):.0f} l{r.uniform(160, 300):.0f} {r.uniform(80, 200):.0f}", "none", GOLD, 3, op(.5)) for _ in range(10))
    b += judas(320, 900, 2.0, 1, tilt=-14, arm=[(60, 20), (130, -10)], arm2=[(-10, 30), (60, -60)], col="#7a6440")
    return b


def disciples_hiding():
    b = interior("#4a3a34", "#2a1e1a", 680, False) + rect(120, 160, 160, 380, "#2a1e1a") + "".join(rect(120, 160 + k * 76, 160, 10, "#3a2c26") for k in range(5)) + lampx(900, 220, 1.0) + rug(760, 820, 700, "#4a2428")
    b += john(660, 900, 1.5, 1, sit=True, tilt=22) + mary(480, 900, 1.45, 1, sit=True, tilt=-12) + matthew(880, 900, 1.5, -1, sit=True) + peter(1130, 900, 1.5, -1, sit=True, tilt=16) + thomas(1350, 900, 1.5, -1, sit=True)
    b += shade(.18)
    return b


def judas_accuses():
    b = interior("#5a4a40", "#2e221c", 690, False) + path("M1260 690 L1260 280 C1260 170 1540 170 1540 280 L1540 690 Z", "#f0c890") + glow(1400, 460, 400, "#ffd890", .45) + lampx(600, 220, 1.2)
    b += judas(1350, 900, 2.2, -1, arm=[(-30, 20), (-110, -60)], arm2=[(0, 60), (-10, 110)], col="#7a6440") + peter(560, 900, 1.6, 1, tilt=-6, arm=[(30, 0), (70, -80)]) + john(380, 900, 1.35, 1, tilt=-8)
    b += thomas(830, 900, 1.7, 1, tilt=-4, arm=[(30, 10), (80, -10)]) + matthew(190, 900, 1.5, 1) + mary(1010, 900, 1.5, 1, tilt=-12)
    return b


def remains_of_supper():
    b = interior("#5a4838", "#2e2018", 690, False) + lampx(800, 200, 1.5) + table_low(800, 770, 700, "#6a4a34")
    b += bread(600, 780, 1.4) + cup_(760, 780, 1.6) + cup_(900, 780, 1.6) + bread(1000, 784, 1.2) + ell(800, 774, 60, 8, "#8a6a4a")
    b += judas(400, 900, 1.9, 1, tilt=18, arm=[(30, 50), (80, 30)], col="#7a6440") + peter(1230, 900, 1.6, -1, tilt=14, arm=[(10, 70), (20, 110)])
    return b


def climb_to_the_tree():
    b = dusk() + hills_far(520, ("#6a4a46", "#7e5a4c")) + jerusalem(300, 640, .8, "#6a3a34") + path("M0 900 L0 720 C300 700 700 560 1100 360 C1300 270 1500 220 1600 210 L1600 900 Z", "#4a3228")
    b += boulders(6, 10, 700, 880, 50, 140) + path("M1450 214 C1440 180 1470 150 1450 110 C1480 140 1510 110 1520 70 M1470 160 C1500 150 1530 120 1560 130", "none", "#1c1214", 10)
    b += judas(760, 780, 1.6, 1, tilt=16, arm=[(30, 60), (50, 90)], arm2=[(0, 50), (20, 90)], col="#6a5a3c")
    return b


def tree_above_the_city():
    b = sky("#2a2040", "#c0584a", "#f0a060") + jerusalem(520, 720, 1.3, "#5a2c30") + hill(700, "#3a2024", 4, 16) + path("M700 900 L700 700 C900 650 1100 560 1250 500 C1400 440 1500 420 1600 400 L1600 900 Z", "#2a161a")
    b += path("M1330 470 C1320 400 1370 340 1340 260 C1380 300 1400 330 1450 250 M1350 360 C1400 360 1470 330 1530 340 M1410 300 C1440 250 1480 220 1500 180", "none", "#120a0c", 16) + path("M1530 340 C1560 350 1580 390 1570 420", "none", "#120a0c", 7)
    b += glow(1400, 330, 260, "#ffb070", .2) + bird(520, 160, 1.6, "#2a1a20") + "".join(path(f"M{1250 + k * 18} {330 + k * 30} q40 -10 80 6", "none", "#f0c898", 3, op(.4)) for k in range(5))
    return b


def word_goes_out():
    b = sky("#5a5a8a", "#f0a888", "#ffe0a8") + sun(800, 560, 80, "#fff0c0") + hills_far(560, ("#8a6a6a", "#a07a6a")) + path("M0 650 C400 600 1200 600 1600 650 L1600 720 L0 720 Z", "#6a8aa8", op(.7)) + ground(740, "#6a4a40", "#3a2a2c")
    b += jerusalem(560, 740, .8, "#7a3c34") + path("M560 760 C500 820 300 860 0 880 M640 760 C720 830 1100 860 1600 880 M600 760 C600 820 760 860 800 900", "none", "#c8a880", 16, op(.55))
    b += "".join(bird(200 + k * 130, 120 + (k % 3) * 50, 1.4 + (k % 2) * .4, "#3a2a38") for k in range(10))
    return b


NAMES = {"01_sunset_gathering": sunset_gathering, "02_judas_arrives": judas_arrives, "03_peter_octopus": peter_octopus, "04_thomas_studies": thomas_studies, "05_moon_roof": moon_roof,
         "06_judas_tales": judas_tales, "08_peter_aside": peter_aside, "09_thomas_questions": thomas_questions, "11_village_goat": village_goat, "13_crowd_stones": crowd_stones,
         "14_road_thomas": road_thomas, "15_ravine_stones": ravine_stones, "16_noon_tent": noon_tent, "17_stone_throwing": stone_throwing, "18_judas_throws": judas_throws,
         "20_bethany_house": bethany_house, "22_night_groans": night_groans, "23_theft_discovered": theft_discovered, "25_counting_coins": counting_coins, "26_judas_quiet": judas_quiet,
         "27_who_is_first": who_is_first, "28_judas_thinks": judas_thinks, "32_annas_house": annas_house, "33_annas_waits": annas_waits, "34_haggling": haggling, "34b_the_frenzy": the_frenzy,
         "35_jesus_sleeps": jesus_sleeps, "36_judas_tenderness": judas_tenderness, "38_judas_warns": judas_warns, "40_judas_and_mary": judas_and_mary, "41_hosanna": hosanna,
         "42_peter_exults": peter_exults, "44_before_the_feast": before_the_feast, "45_evening_farewell": evening_farewell, "47_moonlit_streets": moonlit_streets,
         "48_gethsemane_sleep": gethsemane_sleep, "50_the_kiss": the_kiss, "51_flight_in_garden": flight_in_garden, "52_courtyard_fires": courtyard_fires,
         "53_guardroom_window": guardroom_window, "54_dawn_over_courtyard": dawn_over_courtyard, "55_judas_the_betrayer": judas_the_betrayer, "56_thomas_in_alley": thomas_in_alley,
         "57_pilate_balcony": pilate_balcony, "59_road_to_golgotha": road_to_golgotha, "61_cross_on_hilltop": cross_on_hilltop, "62_judas_alone_on_hill": judas_alone_on_hill,
         "63_before_sanhedrin": before_sanhedrin, "64_the_silver_thrown": silver_thrown, "65_disciples_hiding": disciples_hiding, "66_judas_accuses": judas_accuses,
         "67_remains_of_supper": remains_of_supper, "68_climb_to_the_tree": climb_to_the_tree, "69_tree_above_the_city": tree_above_the_city, "71_the_word_goes_out": word_goes_out}


# ---------------------------------------------------------------- covers (3000x3000)
def cover(lang="en"):
    S = 3000
    b = rect(0, 0, S, S, "#14080c") + vgrad(0, 0, S, 2300, "#12081c", "#4a1428", "#b8502e")
    r = R(301)
    b += "".join(circ(r.uniform(0, S), r.uniform(0, 1300), r.uniform(2, 5), "#f4e8d8", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(80))
    b += glow(1500, 1750, 900, "#ffb060", .35) + circ(1500, 1750, 190, "#ffc878")
    b += g(jerusalem(0, 0, 1.0, "#3a1420"), 1500, 2300, 3.0) + path("M0 2280 C600 2200 1200 2260 1800 2220 C2300 2190 2700 2250 3000 2230 L3000 3000 L0 3000 Z", "#1c0a10")
    b += g(path("M0 0 C-30 -300 40 -560 -10 -900 M-10 -900 C-300 -1000 -500 -1060 -700 -1000 M0 -600 C240 -700 520 -740 700 -700 M-10 -900 C40 -1040 140 -1120 260 -1160", "none", "#0a0408", 70), 2380, 2300, 1.0)
    b += g(judas(0, 0, 1, 1, tilt=-4, arm=[(10, 60), (20, 110)], arm2=[(0, 60), (10, 110)], col="#3a2a22", hair="#8a3a14", blind=True), 720, 3000, 4.0)
    if lang == "ru":
        a, t, sub = "ЛЕОНИД АНДРЕЕВ", [("Иуда", 400), ("Искариот", 400)], ["ПОВЕСТЬ · 1907"]
    else:
        a, t, sub = "LEONID ANDREYEV", [("Judas", 400), ("Iscariot", 400)], ["A NOVELLA · 1907"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="250" font-size="100" letter-spacing="30" fill="{GOLD}">{a}</text>'
    y = 600
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y + 130 + k * 120}" font-size="78" letter-spacing="14" fill="{CREAM}" opacity=".88">{w}</text>'
    return svg(b + txt + "</g>", S, S, False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for n, fn in NAMES.items():
        if len(sys.argv) > 1 and n not in sys.argv[1:] and "covers" not in sys.argv[1:]:
            continue
        if "covers" in sys.argv[1:] and n not in sys.argv[1:]:
            continue
        artlib._ids[0] = 0
        open(f"art/{n}.svg", "w").write(svg(fn()))
    if len(sys.argv) == 1 or "covers" in sys.argv:
        artlib._ids[0] = 0
        open("art/cover.svg", "w").write(cover("en"))
        artlib._ids[0] = 0
        open("art/cover_ru.svg", "w").write(cover("ru"))
    print(len(NAMES), "pictures + covers")

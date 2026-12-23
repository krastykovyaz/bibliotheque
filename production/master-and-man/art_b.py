#!/usr/bin/env python3
"""Pictures of chapters IV-VI."""
from art2 import *


def cottage_room(seed=1, lamp_x=800, wall="#c9a878"):
    """The big cottage of Taras: plastered walls, the corner of icons, the stove, a hanging lamp, a plank floor."""
    b = rect(0, 0, W, 650, wall) + rect(0, 0, W, 650, "#7a5a3a", 0, op(.18)) + "".join(rect(x, 0, 5, 650, "#8a6a48", 0, op(.3)) for x in range(40, W, 110))
    b += plank_floor(650, "#6a4a2c", "#2a1a10") + icon_corner(1250, 200, 1.5) + stove(190, 650, 1.1)
    return b


def tea_table(x, y, w=760, cloth="#efe8d8", items=True, samovar_=False):
    b = table(x, y, w, 190, cloth)
    if items:
        for k in range(5):
            b += cup(x - w * .36 + k * w * .17, y + 8, .8)
        b += rect(x - 40, y - 70, 26, 70, "#9ab8a0", 4) + rect(x - 33, y - 84, 12, 16, "#9ab8a0", 2) + ell(x + 160, y - 6, 50, 12, "#c89a4a") + ell(x + 160, y - 18, 40, 18, "#d8aa5a")
    if samovar_:
        b += samovar(x + w * .3, y + 4, .8)
    return b


def taras_cottage():
    b = cottage_room() + hanging_lamp(800, 0, 1.2)
    b += "".join(child(210 + k * 62, 350, .8, 1, "#8a4a4a", FAIR) for k in range(3))                          # children on the stove
    b += grandma(420, 780, .95, 1, arm=[(20, 60), (50, 90)]) + woman(1480, 880, 1.0, -1, dress="#6a5a8a", hair="#7a5a38", style="scarf", arm=[(14, 60), (30, 100)])
    b += taras(560, 790, .92, 1, sit=True) + vasily(800, 790, .98, 1, sit=True, coat="#2a2220", hat=None, collar="#6a5a50", arm=[(40, 60), (90, 56)])
    b += peasant(1030, 790, .95, -1, sit=True, hat=None, coat="#cfc6b4") + peasant(1180, 790, .95, -1, sit=True, hat=None, coat="#8a6a50")
    b += tea_table(860, 640, 840) + glow(860, 560, 300, "#ffd890", .4)
    return b


def no_vodka():
    b = cottage_room(2) + hanging_lamp(500, 0, 1.0)
    b += taras(270, 860, 1.05, 1, sit=True) + vasily(520, 840, 1.0, 1, sit=True, coat="#2a2220", hat=None, collar="#6a5a50", arm=[(60, 40), (112, 4)])
    b += rect(60, 640, 620, 14, "#6a4a2a") + cup(560, 656, .9) + rect(130, 590, 30, 66, "#9ab8a0", 4)
    b += nikita(1000, 900, 1.4, -1, arm=[(30, 60), (60, 70)], arm2=[(20, 40), (50, 90)], hat=None) + ell(990, 460, 42, 22, "#ffffff", op(.9))
    b += grandma(1360, 900, 1.2, 1, arm=[(50, 30), (100, 50)], arm2=[(30, 60), (60, 70)]) + rect(1424, 590, 22, 34, "#e8f0f0", 3) + rect(1428, 574, 14, 14, "#c8d8d8", 2)
    return b


def samovar_talk():
    b = cottage_room(3) + hanging_lamp(800, 0, 1.1)
    b += vasily(760, 800, 1.05, 1, sit=True, coat="#2a2220", hat=None, collar="#6a5a50", arm=[(60, 10), (116, -50)], arm2=[(30, 50), (70, 80)])
    b += taras(1010, 800, .95, -1, sit=True, arm=[(40, 60), (80, 90)]) + peasant(580, 800, .95, 1, sit=True, hat=None, coat="#8a6a50")
    b += tea_table(820, 650, 860, samovar_=True)
    b += bench(1220, 600, 360) + nikita(1330, 820, 1.0, -1, sit=True, hat=None, arm=[(46, 60), (80, 62)]) + ell(1230, 640, 24, 6, "#e8e8e0") + glow(820, 560, 260, "#ffd890", .35)
    return b


def division_quarrel():
    b = cottage_room(4) + hanging_lamp(800, 0, 1.1)
    b += taras(560, 900, 1.25, 1, arm=[(30, 20), (70, 0)], arm2=[(10, 80), (20, 130)]) + ell(600, 600, 4, 10, "#9ab8d8", op(.9)) + ell(582, 560, 5, 12, "#9ab8d8", op(.9))
    b += peasant(980, 900, 1.15, -1, hat=None, coat="#8a6a50", arm=[(40, 40), (20, 20)], arm2=[(30, 50), (46, 20)])       # the second son, arms folded
    b += vasily(1260, 900, 1.15, -1, coat="#2a2220", hat=None, collar="#6a5a50", arm=[(40, 20), (90, -10)])
    b += petrukha(1480, 900, .95, -1, hat=None, coat="#a8744a") + g("".join(line(-20 + k * 10, 0, -20 + k * 10 + (k % 3 - 1) * 5, -64, "#8a6a40", 4) for k in range(7)), 1400, 700, 1.0)
    return b


def yard_lantern():
    b = vgrad(0, 0, W, 560, "#0e1426", "#2a3454") + stars(41, 30, 300) + snow_hills(500, 42, "#3a4668", 12) + snow_ground(540, 43, ("#5a6888", "#3a4668"), 7, "#2a3858")
    b += brick_house(1230, 640, 1.2, True, 460, 220) + glow(1230, 600, 380, "#ffc873", .3) + rect(1130, 640, 220, 14, "#e8ecf4", 0, op(.0))
    b += rect(1160, 520, 80, 120, "#ffd890", 4, op(.8)) + taras(1200, 650, .88, -1, arm=[(20, 50), (50, 60)]) + g(path("M-16 -30 L16 -30 L22 10 L-22 10 Z", "#3a2a1c") + rect(-12, -22, 24, 26, "#4a4448") + line(-14, -34, 14, -34, "#2a1c14", 3), 1130, 540, 1.0)
    b += horse(560, 840, .78, 1, "#6a5a4a") + petrukha(840, 860, .95, -1, hat=("cap", "#6a3a2a", "#2a1c14"), arm=[(50, 20), (90, 0)], coat="#9a7048")
    b += nikita(300, 860, 1.0, 1, arm=[(30, 50), (60, 70)], arm2=[(30, 40), (46, 90)]) + vasily(150, 750, .8, 1, arm=[(30, 40), (60, 60)])
    b += streaks(44, 40, .5, 1.0, "#d8e0f4", 0, 900) + flakes(45, 80, .8)
    return b


def petrukha_leads():
    b = vgrad(0, 0, W, 540, "#1c2240", "#4a5478") + snow_hills(500, 46, "#5a6684", 12) + snow_ground(540, 47, ("#8a96b0", "#5a6684"), 8, "#4a5674")
    b += sleigh(1120, 760, .78, 1, True) + horse(1400, 760, .66, 1, "#7a5a40") + petrukha(1090, 720, .52, 1, sit=True, arm=[(30, 20), (60, 10)])
    b += team(380, 880, 1.0, 1, ("V", "N"), {"sweat": True})
    b += stake(1500, 650, 120) + stake(900, 620, 90) + blizzard(48, 100, .65, .12, "#e6ecf8")
    return b


def driving_stakes():
    b = vgrad(0, 0, W, 560, "#141a30", "#3a4468") + snow_hills(520, 49, "#4a5678", 12) + snow_ground(560, 50, ("#6a7898", "#4a5678"), 8, "#3a4668")
    # a view from behind the sleigh: the rump of the horse with its tied tail blowing aside, and the straight lines of the shafts
    b += team(520, 860, 1.4, 1, ("V", "N"), {"sweat": True, "frost": True})
    b += stake(1300, 700, 120) + stake(1500, 640, 80) + blizzard(51, 120, .7, .15, "#dfe6f6")
    return b


def nikita_falls():
    b = vgrad(0, 0, W, 520, "#141a30", "#3a4468") + stars(52, 12, 300)
    b += path("M0 520 L760 520 L900 900 L0 900 Z", SNOW2) + path("M1600 560 L1000 540 L900 900 L1600 900 Z", SNOW3) + path("M740 520 Q860 640 900 900 L1010 900 Q990 640 1020 540 Z", "#26304c")
    b += path("M600 520 Q700 480 780 540 Q760 600 640 560 Z", SNOW1)
    b += team(330, 640, .78, 1, ("V",), {"frost": True}) + nikita(930, 780, 1.1, 1, arm=[(30, -50), (60, -90)], arm2=[(40, -40), (70, -60)], tilt=-25)
    b += ell(900, 700, 120, 70, "#ffffff", op(.7)) + ell(1000, 760, 70, 40, "#ffffff", op(.6))
    b += blizzard(53, 90, .6, .1, "#dfe6f6")
    return b


def horse_in_drift():
    b = vgrad(0, 0, W, 540, "#141a30", "#3a4468") + snow_hills(500, 54, "#4a5678", 12) + snow_ground(540, 55, ("#6a7898", "#4a5678"), 8, "#3a4668")
    b += sleigh(300, 800, .95, 1, True) + vasily(430, 800, .8, 1, arm=[(40, 20), (90, 40)], coat="#5a4232")
    b += harness_horse(940, 800, 1.0, 1, bow=True, sweat=True) + ell(930, 780, 280, 58, "#e6ecf4") + ell(1030, 790, 200, 40, "#f4f8fc", op(.9)) + ell(820, 770, 140, 30, "#ffffff", op(.8))
    b += nikita(1270, 880, 1.15, -1, arm=[(30, 40), (66, 10)], arm2=[(30, 50), (50, 90)]) + line(1180, 740, 1080, 660, "#4a3424", 9)
    b += blizzard(56, 90, .6, .12, "#dfe6f6")
    return b


def unharnessing():
    b = vgrad(0, 0, W, 520, "#141a30", "#3a4468") + stars(57, 12, 280) + path("M0 540 L1000 540 Q1100 560 1180 640 L1180 900 L0 900 Z", SNOW2) + path("M1180 640 Q1300 600 1600 640 L1600 900 L1180 900 Z", SNOW3)
    b += path("M1000 540 Q1100 560 1180 640 Q1300 660 1600 640 L1600 700 Q1300 740 1180 720 Q1100 640 1000 600 Z", "#26304c")
    b += sleigh(260, 800, .9, 1, True) + harness_horse(800, 840, .95, 1, bow=True, sweat=True, blanket=False)
    b += nikita(1090, 880, 1.15, 1, arm=[(20, 60), (50, 30)], arm2=[(40, 50), (70, 20)]) + vasily(1420, 880, 1.1, -1, arm=[(30, 20), (60, 0)], tilt=10)
    b += ell(760, 640, 60, 26, "#c8d0e0", op(.35)) + blizzard(58, 100, .65, .16, "#dfe6f6")
    return b


def matches_flag():
    b = vgrad(0, 0, W, 540, "#0c1228", "#2a3454") + snow_hills(500, 59, "#3a4668", 12) + snow_ground(540, 60, ("#5a6888", "#3a4668"), 8, "#2a3858")
    b += sleigh(560, 830, 1.3, 1, True, back=True)
    b += line(700, 600, 640, 270, "#4a3424", 12) + line(740, 640, 690, 280, "#5a4430", 12) + path("M690 276 Q760 250 840 290 Q790 330 720 316 Z", "#d03a30") + path("M690 276 Q760 250 840 290", "none", "#ff8a7a", 4)
    b += vasily(540, 760, .85, 1, sit=True, arm=[(30, 40), (60, 20)], arm2=[(40, 40), (74, 30)]) + glow(640, 660, 160, "#ffb040", .55) + path("M630 640 q8 -22 0 -40 q16 14 8 40 Z", "#ffd04a")
    b += harness_horse(1230, 850, 1.0, -1, blanket=True, bow=False, frost=True) + nikita(1000, 880, 1.0, 1, arm=[(40, 30), (74, 10)], arm2=[(30, 50), (46, 90)])
    b += blizzard(61, 90, .6, .1, "#dfe6f6")
    return b


def nikita_hole():
    b = vgrad(0, 0, W, 540, "#0c1228", "#2a3454") + snow_hills(500, 62, "#3a4668", 12) + snow_ground(540, 63, ("#5a6888", "#3a4668"), 8, "#2a3858")
    b += sleigh(660, 830, 1.5, 1, True, back=True, snow=.3) + vasily(740, 700, .9, 1, sit=True, arm=[(30, 50), (50, 80)])
    b += ell(380, 800, 130, 50, "#26304c") + nikita(380, 790, .85, 1, sit=True, hat=("cap", "#4a3c30", "#2a1c14")) + path("M290 700 Q380 650 480 700 L500 800 L270 800 Z", "#8a7a5c", e=op(.85))
    b += harness_horse(1330, 840, 1.0, -1, blanket=True, bow=False, frost=True) + blizzard(64, 80, .6, .1, "#dfe6f6")
    return b


def abacus(x, y, s=1.0):
    b = rect(0, 0, 300, 180, "#8a6a40", 6) + rect(10, 10, 280, 160, "#c8a870", 4)
    for k in range(5):
        b += line(20, 28 + k * 32, 280, 28 + k * 32, "#4a3424", 3)
        for j in range(7):
            b += ell(40 + j * 20 + (k % 2) * 90, 28 + k * 32, 9, 12, "#c0392b" if j % 2 else "#2a1c14")
    return g(b, x, y, s)


def counting_grove():
    b = vgrad(0, 0, W, 540, "#0c1228", "#2a3454") + snow_hills(520, 65, "#3a4668", 12) + snow_ground(560, 66, ("#5a6888", "#3a4668"), 8, "#2a3858")
    b += sleigh(480, 850, 1.7, 1, True, back=True, snow=.2) + vasily(560, 780, 1.05, 1, sit=True, arm=[(30, 40), (60, 20)], arm2=[(30, 60), (46, 90)])
    b += ell(1000, 330, 520, 290, "#e8e0cc", op(.14)) + ell(1000, 330, 480, 260, "#b8c8e0", op(.1)) + circ(700, 520, 22, "#e8e0cc", op(.25)) + circ(660, 580, 14, "#e8e0cc", op(.25))
    r = R(67)
    for k in range(9):
        b += tree(720 + k * 70, 380 + r.uniform(-30, 40), 160, "#3a2a20", ("#7a6a2e", "#9a8638", "#6a5a28"), 70 + k)
    b += abacus(1160, 380, 1.4) + g("".join(circ(40 + k * 14, 0 - (k % 2) * 6, 12, "#d8b050") for k in range(6)), 980, 520)
    b += blizzard(68, 60, .45, .0, "#dfe6f6")
    return b


def millionaire_thoughts():
    b = vgrad(0, 0, W, 540, "#0c1228", "#2a3454") + snow_hills(520, 69, "#3a4668", 12) + snow_ground(560, 70, ("#5a6888", "#3a4668"), 8, "#2a3858")
    b += sleigh(480, 850, 1.7, 1, True, back=True, snow=.2) + vasily(560, 780, 1.05, 1, sit=True, arm=[(40, -10), (86, -60)], arm2=[(30, 60), (46, 90)])
    b += ell(1020, 320, 540, 290, "#e8e0cc", op(.14))
    b += brick_house(880, 470, .7, True, 360, 170) + barn(1180, 470, .62) + g(rect(0, 0, 90, 60, "#8a6a40", 3) + rect(10, -40, 70, 46, "#a8844a", 3), 1370, 470, 1.0)
    b += "".join(rect(640 + k * 22, 470 - k * 18, 54, 18, "#d8b050", 3, 'stroke="#8a6a20" stroke-width="2"') for k in range(5)) + glow(1000, 340, 360, "#ffd890", .18)
    b += blizzard(71, 60, .45, .0, "#dfe6f6")
    return b


def moon_snowed():
    b = vgrad(0, 0, W, 540, "#16224a", "#4a5a88") + moon(1180, 190, 70) + "".join(ell(300 + k * 260, 150 + (k % 2) * 90, 220, 36, "#2a3458", op(.7)) for k in range(6))
    b += snow_hills(520, 72, "#6a78a0", 14) + snow_ground(560, 73, ("#9aa6c6", "#6a78a0"), 8, "#5a6890")
    b += sleigh(560, 830, 1.5, 1, True, back=True, snow=.5) + vasily(640, 690, .9, 1, sit=True, tilt=-6, arm=[(30, 40), (46, 70)])
    b += path("M300 760 Q380 700 470 760 L480 830 L280 830 Z", "#f2f6fc") + circ(360, 744, 24, "#d8dde8")                 # Nikita under the snow
    b += harness_horse(1150, 850, 1.0, -1, blanket=True, bow=False, frost=True)
    b += blizzard(74, 50, .45, .05, "#e6ecf8")
    return b


def watch_midnight():
    b = rect(0, 0, W, 900, "#080c1c") + glow(800, 430, 760, "#ffb040", .35)
    b += circ(900, 440, 250, "#3a3a44") + circ(900, 440, 230, "#c8ccd4") + circ(900, 440, 212, "#f4efe0") + circ(900, 440, 218, "none", 'stroke="#8a8a96" stroke-width="6"')
    for k in range(12):
        a = k * math.pi / 6
        b += line(900 + 190 * math.sin(a), 440 - 190 * math.cos(a), 900 + 168 * math.sin(a), 440 - 168 * math.cos(a), "#2a2a3a", 8 if k % 3 == 0 else 4)
    for k in range(6):
        a = k * math.pi / 3 + .3
        b += circ(900 + 100 * math.sin(a), 440 - 100 * math.cos(a), 16, "#d86a8a", op(.8)) + circ(900 + 100 * math.sin(a), 440 - 100 * math.cos(a), 6, "#e8c050")
    b += line(900, 440, 900, 270, "#1a1a2a", 10) + line(900, 440, 900 + 120 * math.sin(math.pi / 6 * 2.0 + .02) , 440 - 120 * math.cos(math.pi / 6 * 2.0 + .02), "#1a1a2a", 14) + circ(900, 440, 14, "#c79a4a")
    b += path("M1180 640 Q1240 560 1320 520 Q1330 600 1290 700 Z", "#e4b89a")
    b += glow(1160, 600, 120, "#ffd04a", .8) + path("M1146 640 q10 -34 0 -56 q22 20 10 56 Z", "#ffd04a") + path("M1210 650 L1150 636 L1146 660 Z", "#6a4a30")
    b += g(vasily(0, 0, 1, 1, hat=("fur", "#3a2a22", "#6a5242"), arm=[(60, 70), (110, 60)]), 300, 1230, 2.6)
    return b


def wolf_howls():
    b = vgrad(0, 0, W, 540, "#0c1230", "#2c3860") + stars(75, 40, 360) + moon(1280, 170, 62)
    b += snow_hills(480, 76, "#3a4668", 20) + snow_ground(540, 77, ("#5a6a8a", "#3a4668"), 8, "#2a3858")
    b += wolf(1180, 500, 1.5, -1, "#14161e")
    b += sleigh(480, 850, 1.5, 1, True, back=True, snow=.3) + vasily(560, 720, .9, 1, sit=True, arm=[(40, 20), (66, 0)], hat=("fur", "#3a2a22", "#6a5242")) + harness_horse(940, 850, 1.0, 1, blanket=True, bow=False, frost=True)
    b += blizzard(78, 40, .4, .0, "#e6ecf8")
    return b


def mounting():
    b = vgrad(0, 0, W, 540, "#16224a", "#4a5a88") + moon(300, 190, 56) + snow_hills(520, 79, "#6a78a0", 14) + snow_ground(560, 80, ("#9aa6c6", "#6a78a0"), 8, "#5a6890")
    b += sleigh(420, 840, 1.3, 1, True, back=True, snow=.4) + nikita(470, 700, .8, 1, sit=True, arm=[(30, 20), (60, -30)], arm2=[(30, 50), (46, 80)]) + path("M360 700 Q420 660 520 700 L520 770 L360 770 Z", "#f2f6fc", e=op(.8))
    b += harness_horse(1000, 850, 1.1, 1, blanket=False, bow=False, frost=True)
    b += vasily(1000, 640, .8, 1, sit=True, arm=[(30, 10), (70, 20)], arm2=[(10, 40), (40, 80)])
    b += blizzard(81, 50, .5, .06, "#e6ecf8")
    return b


NAMES = {"17_taras_cottage": taras_cottage, "18_no_vodka": no_vodka, "19_samovar_talk": samovar_talk, "20_division_quarrel": division_quarrel, "21_yard_lantern": yard_lantern,
         "22_petrukha_leads": petrukha_leads, "23_driving_stakes": driving_stakes, "24_nikita_falls": nikita_falls, "25_horse_in_drift": horse_in_drift, "26_unharnessing": unharnessing,
         "27_matches_flag": matches_flag, "28_nikita_hole": nikita_hole, "29_counting_grove": counting_grove, "30_millionaire_thoughts": millionaire_thoughts,
         "31_moon_nikita_snowed": moon_snowed, "32_watch_midnight": watch_midnight, "33_wolf_howls": wolf_howls, "34_mounting": mounting}

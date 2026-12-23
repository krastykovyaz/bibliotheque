#!/usr/bin/env python3
"""Pictures of chapters I-III."""
from art2 import *


def notes(x, y, n=4, s=1.0):
    b = ""
    for k in range(n):
        b += rect(x + k * 6, y - k * 11, 70 * s, 28 * s, "#c8d2a0" if k % 2 else "#d8c890", 2, 'stroke="#6a6a3a" stroke-width="2"') + rect(x + k * 6 + 28 * s, y - k * 11 + 4, 14 * s, 20 * s, "#8a9a60", 2)
    return b


def money_chest():
    b = log_wall(640, "#7a5634") + plank_floor(640)
    b += icon_corner(250, 190, 1.3) + window(1050, 130, 330, 300, ("#aab4c0", "#d8dee6"), False, 5, "#9a4a3a", False)
    b += table(760, 560, 880, 190, "#e4d8bc") + lamp(1100, 560, 1.05, "#c8683c")
    b += rect(160, 470, 300, 170, "#5a3a24", 6) + rect(160, 470, 300, 22, "#3a2616", 4) + path("M160 470 L170 400 L450 400 L460 470 Z", "#6a4630") + rect(300, 480, 22, 36, GOLD, 3)
    b += notes(210, 454, 3, 1.2)
    b += notes(560, 556, 5, 1.1) + notes(700, 552, 4, 1.0) + "".join(circ(860 + k * 20, 552 - (k % 2) * 4, 10, "#d8b050") for k in range(5))
    b += rect(620, 520, 120, 36, "#2a1e16", 3) + rect(640, 528, 80, 12, "#e8e0cc")                        # the pocketbook
    b += vasily(660, 690, 1.0, 1, sit=True, seat="#4a3020", arm=[(60, 80), (112, 130)], arm2=[(40, 70), (90, 122)], coat="#4a3a2c", hat=None)
    return b


def nikita_axe():
    b = sky(520, "#aab2bc", "#d6dce2") + snow_hills(470, 4, SNOW2, 18) + snow_ground(520, 5)
    b += izba(430, 560, 1.15, True, 340, 160, smoke=True) + fence(60, 700, 640, 60)
    b += rect(980, 560, 230, 92, "#6a4a30", 6) + ell(1095, 560, 115, 16, "#8a6a48")                      # the chopping block
    cols = ["#b8403a", "#3a6a9a", "#c8a040", "#8a4a8a", "#cf8a50", "#5a8a5a"]
    r = R(8)
    for k in range(18):
        b += path(f"M{980 + r.uniform(-70, 330):.0f} {560 + r.uniform(60, 250):.0f} q{r.uniform(10, 40):.0f} {-r.uniform(20, 50):.0f} {r.uniform(30, 70):.0f} {r.uniform(-10, 10):.0f} l{r.uniform(-10, 10):.0f} 12 q-30 10 -50 -4 Z", r.choice(cols), e=op(.95))
    b += nikita(1010, 880, 1.05, -1, arm=[(46, 20), (84, -30)], arm2=[(40, 10), (80, -34)], coat="#9a8a72") + line(1000, 720, 1090, 600, "#4a3424", 9) + path("M1082 590 l26 -22 l14 26 l-22 14 Z", "#aab0b8")
    b += mistress(1380, 780, .9, 1, arm=[(18, 40), (30, 64)]) + flakes(11, 40, .6)
    return b


def yard_well():
    b = sky(500, "#a8b0ba", "#d4dae0") + snow_hills(430, 6, SNOW2, 14) + snow_ground(500, 7)
    b += brick_house(1100, 560, .9) + barn(330, 600, 1.0) + well(760, 640, 1.0) + fence(0, 1600, 700, 52, "#6a5238", 3)
    b += harness_horse(830, 840, .72, -1, bow=False) + nikita(1010, 860, .78, 1, arm=[(30, 40), (60, 70)], arm2=[(30, 50), (46, 90)]) + line(930, 690, 1010, 660, "#2a1c14", 3)
    b += vasily(1330, 720, .62, 1, arm=[(30, 40), (60, 60)]) + boy(1440, 724, .5, -1) + flakes(2, 35, .7)
    return b


def harnessing():
    b = sky(500, "#a8b0ba", "#d4dae0") + snow_hills(440, 6, SNOW2, 14) + snow_ground(500, 7)
    b += barn(800, 620, 1.55, 500, 220) + rect(420, 440, 380, 24, "#6a5238")
    b += sleigh(560, 790, 1.0, 1, True) + harness_horse(980, 850, .95, -1, bow=True)
    b += nikita(1290, 880, 1.1, -1, arm=[(30, 20), (64, 0)], arm2=[(40, 30), (74, 40)], hat=("cap", "#4a3c30", "#2a2018"))
    b += peasant(260, 880, .95, 1, arm=[(30, 40), (58, 70)], coat="#8a6a50", hat=("cap", "#3a3030", "#1a1010")) + flakes(5, 40, .6)
    return b


def porch_departure():
    b = sky(520, "#7e8896", "#bcc2ca") + haze(.0) + snow_hills(450, 6, "#c8d0da", 20) + snow_ground(520, 8)
    b += rect(0, 0, W, 520, "#3a3a46", 0, op(.25))
    b += brick_house(430, 600, 1.2, True, 460, 200)
    b += rect(250, 590, 200, 26, "#6a5238") + rect(260, 616, 14, 40, "#4a3828") + rect(430, 616, 14, 40, "#4a3828")
    b += mistress(300, 590, .78, 1, arm=[(18, 40), (34, 66)]) + vasily(470, 600, .8, 1, arm=[(30, 40), (60, 50)])
    b += team(1180, 800, 1.0, -1, ("N",), {"frost": False}) + boy(1000, 800, .75, -1)
    b += streaks(3, 40, .5, 1.0, "#ffffff", 400, 800) + flakes(4, 40, .7)
    return b


def cook_cottage():
    b = log_wall(640, "#7a5230", 2) + plank_floor(640) + stove(260, 640, 1.3)
    b += bench(820, 520, 700) + window(1000, 120, 300, 260, ("#6a7488", "#9aa2b0"), False, 3, None, False) + hanging_lamp(800, 0, 1.0)
    b += cook(560, 840, 1.2, 1, arm=[(26, 50), (50, 84)], arm2=[(20, 50), (40, 90)])
    b += nikita(940, 870, 1.15, -1, arm=[(46, 40), (74, 46)], arm2=[(30, 34), (60, 40)], coat="#6f6a5e", hat=None)
    b += rect(1180, 560, 180, 40, "#8a6a40", 6) + path("M1190 600 l-10 80 l20 0 l8 -80 Z", "#8a6a40")
    return b


def leaving_kresty():
    b = sky(480, "#8a949f", "#c2c8d0") + snow_hills(420, 5, "#c2ccd8", 24) + snow_ground(480, 6)
    b += izba(250, 560, .8, True, 280, 140, smoke=True) + izba(620, 540, .55, True, 280, 140) + izba(1450, 580, .85, True, 300, 150) + brick_house(1000, 560, .55, True)
    b += fence(60, 520, 640, 50)
    b += team(930, 800, 1.05, 1, ("V", "N"), {"sweat": False}) + boy(500, 800, .68, 1)
    b += streaks(6, 30, .45, 1.0, "#ffffff", 420, 800) + flakes(7, 35, .6)
    return b


def sleigh_talk():
    b = sky(520, "#7f8896", "#b9bfc8") + snow_hills(470, 9, "#c2ccd8", 28) + snow_ground(520, 10)
    b += tree(300, 520, 160, "#3a2e26", ("#cfd6df", "#e0e6ee", "#bcc6d2"), 4) + stake(1300, 640, 130) + stake(1040, 580, 90) + stake(760, 540, 60) + stake(520, 520, 40)
    b += team(520, 850, 1.12, 1, ("V", "N"))
    b += blizzard(9, 28, .5)
    return b


def lost_stakes():
    b = sky(520, "#6e7684", "#a2a9b4") + snow_hills(480, 11, "#b8c2d0", 20) + snow_ground(520, 12, (SNOW2, SNOW3))
    b += team(560, 760, .85, 1, ("V",), {"sweat": True}) + nikita(1050, 830, 1.05, -1, arm=[(30, 40), (60, 60)], arm2=[(30, 30), (74, 24)], hat=("cap", "#4a3c30", "#2a1c14"))
    b += line(1020, 700, 1010, 840, "#2a1c14", 5)
    b += blizzard(12, 80, .6, .22)
    return b


def potato_field():
    b = sky(520, "#6a7280", "#9ea6b2") + snow_hills(470, 13, "#b0bac8", 14) + snow_ground(520, 14, (SNOW2, SNOW3))
    r = R(15)
    for k in range(22):
        x, y = r.uniform(40, 1560), r.uniform(560, 860)
        b += path(f"M{x:.0f} {y:.0f} l{r.uniform(-14, 14):.0f} -{r.uniform(26, 56):.0f} M{x:.0f} {y:.0f} l{r.uniform(10, 30):.0f} -{r.uniform(18, 40):.0f} M{x:.0f} {y:.0f} l{r.uniform(-30, -8):.0f} -{r.uniform(14, 36):.0f}", "none", "#2a2a22", 4)
    b += ell(1080, 640, 160, 36, "#5a5448", op(.7)) + ell(1100, 620, 110, 22, "#6a6458", op(.7)) + ell(300, 700, 130, 28, "#5a5448", op(.6))
    b += team(540, 860, 1.2, 1, ("V",), {"frost": True}) + nikita(1240, 880, 1.1, -1, arm=[(30, 50), (46, 90)], arm2=[(50, 20), (96, 8)])
    b += blizzard(16, 70, .55, .18)
    return b


def willows_washing():
    b = sky(520, "#5a6272", "#8a92a2") + snow_hills(490, 17, "#a8b2c0", 10) + snow_ground(530, 18, (SNOW2, SNOW3))
    b += barn(260, 600, 1.0, 360, 160) + frozen_laundry(760, 470, 1.35)
    b += willow(1160, 620, 380, 2) + willow(1280, 640, 320, 3) + willow(60, 640, 360, 4)
    b += izba(1440, 690, .8, True, 300, 150)
    b += team(520, 850, .95, 1, ("V", "N"), {"frost": True})
    b += blizzard(19, 70, .6, .15)
    return b


def grishkino_isay():
    b = sky(470, "#8a92a0", "#c4c8d0") + snow_hills(440, 20, "#c2cad6", 12) + snow_ground(490, 21)
    b += izba(180, 560, .85, True, 300, 160, smoke=True) + izba(1000, 540, .8, True, 300, 160) + izba(1430, 600, .9, True, 300, 160, smoke=True) + fence(1200, 1600, 640, 54)
    b += glow(300, 690, 160, "#ffc873", .25)
    b += team(560, 830, 1.0, 1, ("V", "N")) + isay(1000, 850, 1.0, -1, arm=[(30, 40), (70, 50)])
    b += flakes(22, 60, .8) + streaks(23, 14, .4, 1.0, "#ffffff", 400, 700)
    return b


def overtaking():
    b = sky(520, "#6a7282", "#a0a8b4") + snow_hills(480, 24, "#b2bcc8", 20) + snow_ground(520, 25, (SNOW2, SNOW3))
    # the peasants' little sleigh, in front and to the left, with a thin shaggy horse
    b += sleigh(330, 800, .75, 1, True) + horse(640, 800, .62, 1, "#5a4a3a")
    b += peasant(240, 750, .5, 1, sit=True) + peasant(310, 750, .5, 1, sit=True, hat=("fur", "#5a4a3a", "#9a8a78")) + peasant(420, 752, .5, 1, sit=True, arm=[(40, -50), (80, -100)]) + line(420, 640, 590, 700, "#6a5030", 4)
    b += team(880, 880, 1.0, 1, ("V", "N"))
    b += blizzard(26, 90, .6, .12)
    return b


def trust_horse():
    b = vgrad(0, 0, W, 560, "#2a3050", "#5a6486", "#8a90a8") + snow_hills(520, 27, "#8a96b0", 16) + snow_ground(560, 28, ("#aab4cc", "#8a96b0"), 8, "#7a88a6")
    b += stake(1180, 640, 120) + stake(900, 590, 80) + stake(1380, 700, 150)
    b += team(560, 860, 1.25, 1, ("V", "N"), {"sweat": True})
    b += blizzard(29, 70, .55, .1, "#e6ecf8")
    return b


def taras_door():
    b = sky(500, "#1c2038", "#3a4262") + stars(30, 24, 360) + snow_hills(470, 31, "#7a88a8", 10) + snow_ground(500, 32, ("#9aa6c0", "#7a88a6"), 7, "#6a7894")
    b += brick_house(800, 640, 1.55, True, 520, 230) + glow(800, 520, 520, "#ffc873", .25)
    b += nikita(560, 840, 1.05, 1, arm=[(46, 10), (90, -10)], arm2=[(30, 40), (50, 80)]) + taras(1010, 700, .85, -1, arm=[(30, 30), (60, 20)]) + petrukha(1160, 720, .8, -1)
    b += team(1400, 880, .7, -1, ("V",))
    b += flakes(33, 70, .8) + streaks(34, 18, .4, 1.0, "#e8ecf8", 0, 700)
    return b


def shed_animals():
    b = rect(0, 0, W, 900, "#2a2018") + vgrad(0, 0, W, 520, "#3a2c20", "#241a12")
    b += rect(0, 440, W, 12, "#5a4430") + "".join(rect(x, 0, 18, 740, "#4a382a") for x in (120, 700, 1300))
    b += rect(0, 700, W, 200, "#4a3a28") + ell(800, 720, 800, 40, "#5a4a34", op(.6))
    b += rect(560, 380, 520, 30, "#6a5238", 4) + hen(640, 380, 1.1, 1) + hen(780, 380, 1.1, -1, "#e0d0b0") + hen(910, 380, 1.1, 1, "#a8703a")
    b += harness_horse(430, 830, .85, 1, bow=True, frost=True)
    b += sheep(1200, 850, 1.1, -1) + sheep(1320, 830, 1.0, 1) + sheep(1060, 800, .9, 1)
    b += nikita(860, 880, 1.0, 1, arm=[(30, 30), (66, 10)], arm2=[(30, 40), (60, 70)], hat=None) + dog(1000, 800, 1.0, -1)
    b += glow(200, 100, 260, "#ffc873", .18)
    b += petrukha(1500, 890, .75, -1)
    return b


NAMES = {"01_money_chest": money_chest, "02_nikita_axe": nikita_axe, "03_yard_well": yard_well, "04_harnessing": harnessing, "05_porch_departure": porch_departure,
         "06_cook_cottage": cook_cottage, "07_leaving_kresty": leaving_kresty, "08_sleigh_talk": sleigh_talk, "09_lost_stakes": lost_stakes, "10_potato_field": potato_field,
         "11_willows_washing": willows_washing, "12_grishkino_isay": grishkino_isay, "13_overtaking_peasants": overtaking, "14_trust_the_horse": trust_horse,
         "15_taras_door": taras_door, "16_shed_animals": shed_animals}

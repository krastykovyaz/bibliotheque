#!/usr/bin/env python3
"""Illustrations and covers for "What Men Live By". REG: name -> (drawing function, alt text, camera focus points, fx)."""
import math, os
from kit import *
from kit import _mhead

REG = {}


def art(name, alt, focus, fx=None):
    def deco(fn):
        REG[name] = (fn, alt, focus, fx)
        return fn
    return deco


def hut(night=False, win=(660, 130), moon=True, snow=False, sky=None):
    """The family's hut: log walls, a window. Returns body without the figures."""
    b = logwall(660, "#8a6a74", "#755866", "#6a4e56", "#584048") if night else logwall()
    b += window(win[0], win[1], 230, 250, sky or ("#2c3a6e" if night else "#bfe0f8"), night and moon, snow, False, "#e8c898" if not night else "#c8a888")
    return b


def hsvg(b):
    return svg(b, "#c89260", "#9c6c46")


def autumn(sky_y=600):
    return cloud(300, 150, 1.1, "#fff8ee") + cloud(1250, 110, .8, "#fff8ee") + hills(sky_y)


def leaves(seed, n=40):
    r = R(seed)
    return "".join(ell(r.uniform(0, 1600), r.uniform(80, 880), 13, 7, r.choice(("#e8903c", "#f0c050", "#d8683c"))) for _ in range(n))


# ---------------------------------------------------------------- I
@art("01_cobbler", "The shoemaker Semyon at work on a boot in the peasant's hut, his wife Matryona beside him and their two children on the bench", [[.4, .55], [.72, .55], [.15, .5]], "flicker")
def a01():
    b = hut(win=(690, 110)) + stove(40, 780, .95)
    b += bench(1330, 800, 420) + child(1260, 690, .95, "#d8685a", "#c9862f") + child(1430, 690, .85, "#5aa878", "#8a5230", True)
    b += matryona(1030, 830, 1.35, "smile", lh=(-70, -130), rh=(-20, -130))
    b += semyon(610, 850, 1.4, "shirt", "smile", lh=(-40, -128), rh=(70, -150), cap=False, hold=boot(10, -80, .7))
    b += path("M708 640 L760 590", "none", "#7a5234", 16) + rect(740, 566, 52, 30, "#8a8a9a", 8) + stool(610, 860, 1.5)
    b += boot(330, 850, .9) + boot(420, 860, .9, "#4a3a3a", -1)
    return hsvg(b)


@art("02_village", "Semyon with his cap in his hand at a peasant's door in the autumn village, while the woman spreads her empty hands", [[.35, .6], [.65, .55], [.85, .35]], "leaves")
def a02():
    b = autumn(560) + izba(520, 700, 1.55) + izba(1360, 640, .95, "#a8704a") + tree(1060, 690, 1.15) + tree(90, 700, 1.0)
    b += road(660, "#c9a880", True, 4) + fence(1100, 780, 9)
    b += matryona(480, 800, 1.2, "sad", lh=(-96, -170), rh=(96, -170), scarf="#d8a040")
    b += semyon(800, 850, 1.3, "kaftan", "smile", lh=(-110, -180), rh=(60, -90), flip=1, hold=stick(60, -90, .5))
    b += semyon(1240, 830, 1.05, "shirt", "stern", lh=(-70, -110), rh=(70, -110), cap=True) + leather(1360, 770, 170, 100, "#e8d8b8")
    return svg(b + leaves(3, 26), "#9ec8e8", "#fbe8c8")


@art("03_road", "In the frosty dusk Semyon strides home along the road, tapping the ground with his stick, swinging the old felt boots and talking to himself", [[.45, .55], [.8, .6], [.15, .35]])
def a03():
    b = circ(1320, 200, 70, "#ffe0a0") + glow(1320, 200, 220, .6) + hills(590, "#b8925c", "#a07a48")
    b += tree(180, 700, 1.1) + tree(330, 660, .75) + tree(1480, 690, 1.0) + izba(1180, 590, .38) + izba(1030, 600, .3) + road(650)
    b += semyon(720, 850, 1.5, "jacket", "open", lh=(-130, -150), rh=(120, -120), hold=felt_boots(-130, -150, .95, 14) + stick(120, -120, .62, -18), rot=-4)
    b += path("M880 330 q40 -24 70 -4 M890 380 q50 -10 80 18", "none", "#fff6e0", 9)
    return svg(b + leaves(5, 14), "#6a78b0", "#f8c8a0")


@art("04_chapel", "Dusk by the little chapel: Semyon stops on the road and peers at something white behind it, a young man sitting curled up in the cold", [[.62, .65], [.28, .6], [.48, .3]])
def a04():
    b = sparkles(8, 14, 0, 1600, 20, 300) + hills(590, "#8a7a78", "#76686c") + fir(1430, 660, 1.2) + fir(1530, 700, .9) + tree(120, 690, 1.0, snow=True)
    b += road(660, "#a89488", True, 6) + chapel(830, 760, 1.1)
    b += huddle(1120, 790, 1.05, "shut", tint=True)
    b += semyon(360, 860, 1.35, "jacket", "open", lh=(-100, -110), rh=(100, -230), hold=felt_boots(-100, -110, .8))
    return svg(b + snowflakes(4, 22), "#3c4678", "#d8a8a8")


@art("05_turnback", "Semyon has stopped in the road with his hand on his heart, and turns back towards the chapel where the young man sits", [[.35, .55], [.72, .65], [.65, .3]])
def a05():
    b = sparkles(9, 18, 0, 1600, 20, 320) + hills(590, "#8a7a78", "#76686c") + fir(1500, 660, 1.1) + road(660, "#a89488", True, 7)
    b += chapel(1200, 700, .85) + huddle(1380, 730, .65, "shut", tint=True)
    b += glow(560, 520, 260, .45) + semyon(560, 870, 1.7, "jacket", "sad", lh=(-110, -110), rh=(-6, -186), hold=felt_boots(-110, -110, .8))
    return svg(b + snowflakes(5, 26), "#38426e", "#c898a8")


# ---------------------------------------------------------------- II
@art("06_coat", "Semyon puts his own kaftan round the young man's shoulders beside the chapel; the young man looks up at him gently", [[.45, .5], [.65, .4], [.15, .55]], "snow")
def a06():
    b = sparkles(11, 16, 0, 1600, 20, 300) + hills(600, "#8a7a78", "#76686c") + chapel(250, 760, 1.05) + fir(1470, 700, 1.25) + road(660, "#a89488", True, 9)
    b += glow(860, 520, 380, .55)
    b += mikhail(960, 860, 1.4, "kaftan", "smile", lh=(-60, -130), rh=(60, -130))
    b += semyon(660, 860, 1.4, "jacket", "smile", lh=(40, -190), rh=(176, -206), cap=True)
    return svg(b + snowflakes(6, 60), "#343e6a", "#b890ac")


@art("07_walking", "The two walk home side by side in the windy evening: Semyon in his wife's short jacket, the stranger in the kaftan and felt boots", [[.5, .55], [.82, .5], [.2, .35]], "snow")
def a07():
    b = circ(260, 170, 52, "#fff3b0") + glow(260, 170, 160, .7) + sparkles(12, 20, 0, 1600, 20, 340) + hills(590, "#7c7084", "#6a6076")
    b += izba(1330, 650, .6) + izba(1500, 640, .45) + tree(120, 700, 1.0, snow=True) + fir(960, 620, .6) + road(650, "#9c8c8c", True, 11)
    b += semyon(560, 850, 1.38, "jacket", "sad", lh=(-30, -160), rh=(20, -150), rot=5)
    b += mikhail(860, 860, 1.38, "kaftan", "smile", lh=(-80, -110), rh=(100, -150), hold=stick(100, -150, .7, -10), rot=3)
    b += path("M80 420 q150 -30 280 0 M130 480 q120 -20 220 8 M1150 360 q140 -34 270 -4", "none", "#e8ecff", 8, 'opacity=".6"')
    return svg(b + snowflakes(7, 40), "#2c3466", "#9a82b0")


# ---------------------------------------------------------------- III
@art("08_bread", "Matryona sits at the table turning over the last piece of the loaf, while the children play on the floor by the warm stove", [[.55, .6], [.82, .6], [.18, .5]], "flicker")
def a08():
    b = hut(win=(1120, 120), sky="#e8b89c") + stove(60, 770, .95)
    b += matryona(830, 800, 1.35, "sad", lh=(-60, -150), rh=(50, -150)) + table(840, 880, 640, 200) + bread(830, 668, 1.15) + pot(1060, 668, .9)
    b += child(1300, 860, .95, "#d8685a", "#c9862f") + child(1460, 870, .85, "#5aa878", "#8a5230", True)
    return hsvg(b)


@art("09_sewing", "By candle-light Matryona patches her husband's shirt and wonders when he will come home", [[.45, .55], [.68, .6], [.8, .3]], "flicker")
def a09():
    b = hut(True, win=(1150, 140)) + stove(40, 770, .9) + glow(990, 520, 460, .7)
    b += matryona(720, 800, 1.45, "smile", lh=(-20, -130), rh=(70, -150))
    b += table(850, 880, 700, 200)
    b += path("M660 668 Q700 590 800 610 Q880 586 940 640 L920 678 Q800 690 660 668 Z", "#e8dcc0", "#b8a888", 5) + rect(780, 622, 56, 40, "#c8786a", 6, 'stroke="#fff" stroke-width="3" stroke-dasharray="7 6"')
    b += path("M820 586 L870 552", "none", "#e8ecf8", 7) + path("M870 552 q50 -6 60 50", "none", "#e8506a", 4) + candle(1070, 668, 2.0, "#a8744a")
    return svg(b, "#6a5a70", "#584048")


@art("10_doorway", "The door opens and Matryona sees her husband without his kaftan, and behind him a thin young stranger who will not raise his eyes", [[.3, .55], [.65, .5], [.82, .35]], "flicker")
def a10():
    b = logwall()
    b += rect(930, 80, 470, 620, "#7a5030", 14) + rect(960, 110, 410, 590, "#44508a", 6) + sparkles(13, 12, 990, 1340, 130, 420) + rect(960, 600, 410, 100, "#e8eefa")
    b += path("M1370 110 L1500 150 L1500 760 L1370 700 Z", "#b07c48", "#7a5030", 8) + circ(1405, 430, 14, "#4a3a3a")
    b += mikhail(1220, 830, 1.28, "kaftan", "shut")
    b += semyon(930, 860, 1.35, "jacket", "sad", lh=(-60, -110), rh=(40, -110), cap=True)
    b += matryona(370, 860, 1.45, "open", lh=(-60, -130), rh=(110, -230))
    b += candle(110, 640, 1.4, "#a8744a") + bench(110, 700, 220, 100)
    return hsvg(b)


@art("11_scolding", "Matryona scolds with her hands on her hips while Semyon spreads his arms and the stranger sits quietly on the bench", [[.3, .45], [.62, .55], [.86, .65]], "flicker")
def a11():
    b = hut(win=(780, 100), sky="#44508a") + stove(30, 760, .85)
    b += bench(1330, 820, 420) + mikhail(1340, 860, 1.2, "kaftan", "shut", lh=(-26, -110), rh=(26, -110))
    b += matryona(520, 860, 1.5, "stern", lh=(-62, -140), rh=(130, -280))
    b += semyon(920, 860, 1.38, "jacket", "sad", lh=(-140, -170), rh=(120, -150), cap=False)
    b += path("M640 280 l30 -34 M690 330 l44 -14 M630 230 l8 -42", "none", "#c8505a", 11)
    return hsvg(b)


# ---------------------------------------------------------------- IV
@art("12_stranger", "The stranger sits very still on the edge of the bench with his head bowed; Matryona, by the door with her jacket over her head, stops and looks at him", [[.62, .55], [.2, .55], [.4, .65]], "flicker")
def a12():
    b = hut(win=(600, 110), sky="#44508a") + rect(80, 110, 300, 570, "#7a5030", 14) + rect(104, 134, 252, 546, "#b07c48", 6) + circ(320, 420, 14, "#4a3a3a")
    b += matryona(330, 860, 1.4, "smile", lh=(-20, -200), rh=(50, -130), scarf="#a86a86")
    b += bench(1120, 840, 560) + glow(1120, 460, 300, .45) + mikhail(1130, 860, 1.4, "kaftan", "sad", lh=(-26, -108), rh=(26, -108))
    b += semyon(700, 860, 1.25, "jacket", "sad", lh=(-80, -130), rh=(120, -190), cap=False)
    return hsvg(b)


@art("13_supper", "Supper of bread and kvass: Matryona leans her head on her hand and looks kindly at the stranger, and for the first time he smiles", [[.7, .45], [.3, .5], [.5, .7]], "flicker")
def a13():
    b = hut(win=(690, 90), sky="#34427a") + stove(20, 740, .8) + glow(1120, 400, 330, .75)
    b += matryona(420, 800, 1.35, "smile", lh=(-30, -170), rh=(34, -232))
    b += semyon(770, 780, 1.25, "jacket", "smile", lh=(-60, -150), rh=(80, -170), cap=False)
    b += mikhail(1140, 800, 1.4, "kaftan", "smile", lh=(-80, -160), rh=(50, -150))
    b += table(790, 880, 1060, 220) + bread(620, 648, 1.1) + bowl(880, 656, 1.15) + pot(1040, 648, .85) + candle(440, 648, 1.6, "#a8744a")
    return hsvg(b)


@art("14_night", "Night in the hut: Semyon and Matryona lie awake under the kaftan on top of the stove, while the stranger sleeps on the shelf under the roof", [[.28, .55], [.72, .32], [.5, .75]])
def a14():
    b = hut(True, win=(700, 360)) + moonbeam(900, 450) + stove(60, 900, 1.05, False)
    b += rect(40, 420, 400, 50, "#c8b8a0", 20)
    b += g(circ(0, 0, 54, SKIN) + path("M-56 -4 Q-60 -62 0 -56 Q60 -62 56 -4 Q30 -34 0 -32 Q-30 -34 -56 -4 Z", "#c8505a") + face(0, 4, 48, "smile"), 140, 362)
    b += g(circ(0, 0, 56, SKIN) + path("M-56 4 Q-60 66 0 66 Q60 66 56 4 Q30 28 0 26 Q-30 28 -56 4 Z", "#a4663a") + face(0, -4, 48, "smile"), 330, 362)
    b += path("M40 440 Q60 380 140 400 Q240 370 330 404 Q430 390 450 450 L430 480 H50 Z", KAFTAN)
    b += polati(900, 330, 640) + rect(930, 282, 560, 50, "#e8dcc0", 22)
    b += g(_mhead("sleep"), 1030, 530) + path("M1070 300 Q1160 220 1300 250 Q1440 240 1470 320 L1080 330 Z", "#8aa8c8")
    b += bench(1200, 860, 520)
    b += path("M980 748 Q1100 690 1240 716 Q1380 700 1440 750 Z", "#c8687a") + g(circ(0, 0, 40, SKIN) + path("M-42 -2 Q-44 -48 0 -44 Q44 -48 42 -2 Q22 -26 0 -24 Q-22 -26 -42 -2 Z", "#c9862f") + face(0, 4, 36, "sleep"), 990, 722)
    return svg(b, "#6a5a70", "#584048")


# ---------------------------------------------------------------- V
@art("15_morning", "In the morning light the stranger sits on the bench in Semyon's old shirt, looking upward with a brighter face; the children are still asleep", [[.55, .45], [.82, .65], [.2, .4]])
def a15():
    b = hut(win=(250, 120), sky="#ffe8b8") + path("M260 140 L480 360 L1150 900 L700 900 Z", "#fff4c8", extra='opacity=".3"') + circ(420, 200, 34, "#fff6c0")
    b += bench(820, 840, 560) + glow(830, 420, 280, .7) + mikhail(820, 860, 1.45, "shirt", "smile", lh=(-30, -108), rh=(30, -108))
    b += bench(1340, 820, 440) + path("M1130 700 Q1290 620 1440 664 Q1530 660 1540 712 L1140 714 Z", "#c8687a")
    b += g(circ(0, 0, 44, SKIN) + path("M-46 -2 Q-48 -52 0 -48 Q48 -52 46 -2 Q24 -28 0 -26 Q-24 -28 -46 -2 Z", "#c9862f") + face(0, 4, 40, "sleep"), 1170, 668)
    b += semyon(260, 860, 1.3, "shirt", "smile", lh=(-70, -110), rh=(120, -190), cap=False)
    return hsvg(b)


@art("16_thread", "Semyon winds the yarn on his fingers to show how a shoemaker's thread is made, and Mikhaila does the same beside him", [[.35, .55], [.68, .55], [.5, .75]])
def a16():
    b = hut(win=(680, 100)) + stove(20, 740, .75)
    b += semyon(520, 850, 1.45, "shirt", "smile", lh=(-30, -150), rh=(110, -170), cap=False) + stool(520, 866, 1.5)
    b += mikhail(1070, 850, 1.45, "shirt", "smile", lh=(-110, -170), rh=(30, -150), apron=True) + stool(1070, 866, 1.5)
    b += path("M680 604 Q800 700 912 604", "none", "#fff2c8", 7) + path("M680 604 Q800 640 912 604", "none", "#fff2c8", 5)
    b += table(1400, 890, 340, 170) + boot(1350, 708, .75) + boot(1450, 708, .75, "#4a3a3a") + pot(190, 860, .9)
    return hsvg(b)


# ---------------------------------------------------------------- VI
@art("17_sleigh", "A winter day: a covered sleigh behind three horses with jingling bells draws up to the shoemaker's hut", [[.62, .65], [.25, .5], [.85, .3]], "snow")
def a17():
    b = cloud(260, 140, 1.0) + cloud(1200, 100, .7) + fir(1500, 640, 1.0) + fir(1400, 610, .7) + izba(290, 690, 1.35, snow=True) + snow_ground(660)
    b += horse(1330, 760, .86, "#8a6a60", "#4a3028", -1) + horse(1230, 800, .95, "#d8c0a0", "#8a6a4a", -1) + horse(1120, 850, 1.05, "#b87a48", "#6a4028", -1)
    b += path("M860 700 Q900 560 970 660", "none", "#c0503c", 16) + bell(914, 618, 1.2) + bell(1140, 640, 1.0) + bell(1252, 600, .9)
    b += path("M780 760 Q880 780 990 720", "none", "#6a4028", 9) + sleigh_box(660, 850, 1.1, 1) + lad(430, 860, .95, "smile", lh=(-90, -120), rh=(110, -190))
    return svg(b + snowflakes(9, 40), "#a8d0f0", "#f4f8ff")


@art("18_gentleman", "The enormous red-faced gentleman fills the hut; Semyon bows, Matryona stares and Mikhaila sits at his work", [[.55, .45], [.22, .55], [.85, .6]])
def a18():
    b = hut(win=(1160, 120), snow=True)
    b += gentleman(800, 870, 1.75, "proud", lh=(-170, -130), rh=(170, -130))
    b += semyon(330, 870, 1.25, "shirt", "open", lh=(-30, -120), rh=(30, -120), cap=False, rot=12)
    b += mikhail(1330, 850, 1.15, "shirt", "smile", lh=(-80, -120), rh=(20, -130), apron=True) + stool(1330, 862, 1.2)
    b += matryona(110, 800, 1.05, "open", lh=(-30, -180), rh=(30, -180))
    return hsvg(b)


@art("19_measure", "Semyon kneels with a long paper strip to measure the gentleman's foot, which is as thick as a log, while the gentleman sits on the bench and the leather lies on the table", [[.55, .65], [.4, .35], [.85, .55]])
def a19():
    b = hut(win=(180, 110), snow=True)
    b += table(1330, 880, 420, 210) + leather(1320, 640, 300, 140)
    b += bench(560, 830, 520, 130) + gentleman(540, 830, 1.35, "proud", lh=(-150, -110), rh=(130, -150))
    b += path("M600 740 Q760 720 900 770", "none", "#3c3850", 86) + ell(936, 778, 62, 40, "#f4ead8")
    b += g(semyon(0, 0, 1.0, "shirt", "smile", lh=(-110, -140), rh=(-60, -80), cap=False), 1110, 900, 1.2)
    b += path("M975 726 Q930 700 920 760 Q915 830 962 826", "none", "#fffaf0", 15)
    b += boot(300, 880, 1.15, "#4a2a20", -1)
    return hsvg(b)


@art("20_corner", "Mikhaila looks past the gentleman into the corner, where only he sees a quiet, shining angel standing, and he smiles", [[.25, .5], [.78, .35], [.55, .55]], "flicker")
def a20():
    b = hut(win=(640, 90), snow=True)
    b += f'<g opacity=".62">{glow(1360, 380, 330, 1)}{angel(1360, 760, 1.3, "shut", lh=(-7, -150), rh=(7, -150), spread=.8, halo=False)}</g>'
    b += gentleman(1000, 880, 1.45, "proud", lh=(-150, -140), rh=(150, -140), hat=False)
    b += mikhail(330, 860, 1.45, "shirt", "smile", lh=(-60, -120), rh=(80, -140), apron=True) + stool(330, 874, 1.5) + glow(330, 440, 230, .6)
    return hsvg(b)


@art("21_bump", "Leaving, the gentleman forgets to stoop and bumps his head on the low doorway; Semyon and Matryona watch", [[.62, .35], [.25, .6], [.62, .7]])
def a21():
    b = logwall() + rect(780, 200, 520, 500, "#7a5030", 14) + rect(808, 262, 464, 438, "#bfe0f8", 6) + rect(808, 610, 464, 90, "#f4f8ff") + fir(1180, 640, .7)
    b += gentleman(1030, 880, 1.55, "open", lh=(-170, -170), rh=(168, -190))
    b += rect(780, 190, 520, 74, "#8a5a38", 12)
    b += star(940, 215, 36, "#ffd84a") + star(1130, 205, 28, "#fff6c0") + star(1040, 170, 22, "#ffd84a")
    b += semyon(350, 860, 1.3, "shirt", "open", lh=(-80, -120), rh=(80, -120), cap=False) + matryona(120, 860, 1.25, "smile", lh=(-40, -110), rh=(20, -232))
    return hsvg(b)


# ---------------------------------------------------------------- VII
@art("22_cutting", "Mikhaila cuts the gentleman's fine leather into rounded pieces, and Matryona watches in surprise", [[.45, .65], [.78, .45], [.35, .4]])
def a22():
    b = hut(win=(180, 100), snow=True) + stove(1290, 760, .85)
    b += mikhail(640, 810, 1.45, "shirt", "smile", lh=(-30, -150), rh=(100, -140), apron=True)
    b += matryona(1120, 850, 1.3, "open", lh=(-60, -130), rh=(-10, -230))
    b += table(700, 880, 800, 210) + leather(660, 666, 420, 110) + slipper(940, 650, 1.0) + path("M560 646 q40 -36 96 -6 q-20 34 -96 6 Z", "#c88a5c", "#6a3a28", 4)
    b += path("M772 618 L846 660", "none", "#7a5234", 15) + path("M828 646 L880 672 L836 674 Z", "#d8dde8")
    return hsvg(b)


@art("23_lad", "The gentleman's lad stands at the open door with sad news, and Mikhaila hands him the soft slippers already made", [[.62, .55], [.3, .55], [.85, .4]], "snow")
def a23():
    b = logwall() + rect(1050, 90, 420, 610, "#7a5030", 14) + rect(1078, 118, 364, 582, "#b8d8f0", 6) + rect(1078, 600, 364, 100, "#f4f8ff") + fir(1340, 630, .8)
    b += lad(1190, 860, 1.4, "sad", lh=(-110, -140), rh=(60, -100))
    b += mikhail(720, 860, 1.4, "shirt", "smile", lh=(-80, -110), rh=(160, -164), apron=True) + slipper(982, 628, 1.0) + slipper(1000, 650, 1.0, -1, "#98603c")
    b += semyon(330, 860, 1.3, "shirt", "open", lh=(-110, -190), rh=(100, -180), cap=False)
    return hsvg(b)


# ---------------------------------------------------------------- VIII
@art("24_window", "A little boy leans on Mikhaila's shoulder and points out of the window at a woman coming with two girls; Mikhaila drops his work and gazes", [[.62, .35], [.3, .55], [.1, .55]])
def a24():
    b = logwall() + rect(776, 86, 668, 488, "#e8c898", 18) + rect(800, 110, 620, 440, "#c4e4fa", 6)
    view = path("M800 420 Q1000 380 1180 420 T1420 410 V550 H800 Z", "#a8cc80") + tree(870, 460, .48, "#8ac060")
    view += marya(1180, 540, .72, "smile", lh=(-90, -110), rh=(90, -110)) + child(1100, 545, .6, "#a85a4a", girl=True, shawl="#d8586a", coat=True) + child(1270, 545, .6, "#a85a4a", girl=True, shawl="#d8586a", coat=True, lame=True, rot=5)
    b += view + path("M1000 110 V550 M800 220 H1420", "none", "#e8c898", 9) + bench(900, 800, 1100, 130)
    b += mikhail(480, 860, 1.5, "shirt", "open", lh=(-60, -130), rh=(130, -190), apron=True)
    b += child(240, 700, 1.15, "#d8685a", "#c9862f", rh=(160, -170), lh=(120, -120), mood="open")
    b += boot(1080, 880, .8) + semyon(1360, 870, 1.05, "shirt", "open", lh=(-90, -140), rh=(60, -100), cap=False)
    return hsvg(b)


@art("25_girls", "On a bright spring day the woman walks up the yard holding the hands of two little twin girls in fur coats and flowered shawls, one of them limping", [[.5, .6], [.15, .4], [.85, .4]], "leaves")
def a25():
    b = circ(1330, 170, 64, "#fff0a0") + glow(1330, 170, 200, .7) + cloud(420, 130, 1.0) + hills(560, "#a8cc78", "#94bc68") + izba(230, 690, 1.15) + tree(1420, 700, 1.15, "#a8d070") + fence(1010, 700, 10)
    b += path("M300 700 Q560 740 700 900 H1100 Q900 720 380 690 Z", "#d8bc90")
    r = R(31)
    b += "".join(circ(r.uniform(0, 1600), r.uniform(730, 890), 9, r.choice(("#fff", "#ffd36b", "#ff9cb0"))) for _ in range(46))
    b += marya(830, 850, 1.45, "smile", lh=(-136, -120), rh=(136, -120))
    b += child(610, 860, 1.12, "#a85a4a", girl=True, shawl="#d8586a", coat=True, rh=(84, -130)) + child(1050, 865, 1.12, "#a85a4a", girl=True, shawl="#d8586a", coat=True, lame=True, lh=(-84, -130), rot=6)
    return svg(b, "#a8d8f8", "#f4fbff")


@art("26_fitting", "The woman lifts the lame little girl on to her knee, and Semyon measures her small foot with a strip of paper", [[.45, .55], [.78, .6], [.2, .55]])
def a26():
    b = hut(win=(1150, 100)) + stove(20, 740, .75)
    b += bench(720, 830, 520, 130) + marya(660, 850, 1.4, "smile", lh=(-30, -130), rh=(90, -130))
    b += child(780, 780, 1.05, "#a85a4a", girl=True, shawl="#d8586a", coat=True, lame=True)
    b += g(semyon(0, 0, 1.0, "shirt", "smile", lh=(-130, -130), rh=(-80, -90), cap=False), 1060, 900, 1.2) + path("M908 744 Q880 720 868 772", "none", "#fffaf0", 13)
    b += child(1390, 860, 1.1, "#a85a4a", girl=True, shawl="#d8586a", coat=True) + mikhail(290, 880, 1.25, "shirt", "smile", lh=(-50, -110), rh=(50, -110), apron=True)
    return hsvg(b)


# ---------------------------------------------------------------- IX
@art("27_marya", "The woman holds both little girls close as she tells their story, wiping a tear, and Matryona listens with her hand on her heart", [[.5, .5], [.82, .55], [.18, .55]], "flicker")
def a27():
    b = hut(win=(1150, 100), sky="#f4c8a0") + glow(700, 480, 420, .6)
    b += bench(700, 820, 640, 130) + marya(700, 850, 1.55, "smile", lh=(-140, -150), rh=(60, -256))
    b += child(500, 860, 1.15, "#a85a4a", girl=True, shawl="#d8586a", coat=True, lame=True, rh=(80, -110)) + child(900, 860, 1.15, "#a85a4a", girl=True, shawl="#d8586a", coat=True, lh=(-80, -110))
    b += matryona(1260, 860, 1.35, "sad", lh=(-6, -190), rh=(60, -110)) + pot(120, 860, 1.0) + stove(30, 740, .7)
    return hsvg(b)


@art("28_neighbour", "Years before: the young neighbour Marya sits by the cradle with two tiny babies in her arms, while her own little boy sleeps beside her", [[.45, .5], [.75, .65], [.2, .35]], "flicker")
def a28():
    b = hut(win=(220, 110), sky="#ffd8b0") + stove(1270, 760, .85) + glow(720, 430, 440, .75)
    b += marya(700, 860, 1.6, "smile", lh=(40, -150), rh=(-40, -150), shawl=False) + baby(630, 570, 1.7, "#f4c8c0", -24) + baby(780, 570, 1.7, "#c8d8f4", 24)
    b += circ(640, 622, 18, SKIN) + circ(766, 622, 18, SKIN)
    b += path("M930 760 Q940 860 1080 868 Q1220 860 1230 760 Z", "#b07c48", "#7a5030", 7) + path("M920 884 Q1080 920 1240 884", "none", "#7a5030", 16) + baby(1080, 752, 1.5, "#d8e8b8", 62)
    b += path("M980 772 Q1090 724 1224 764 L1218 790 H990 Z", "#c8687a")
    return hsvg(b)


# ---------------------------------------------------------------- X
@art("29_light", "Mikhaila stands up from his bench shining with a soft light, and Semyon bows to him while Matryona and the children look on in wonder", [[.5, .4], [.2, .6], [.82, .6]], "flicker")
def a29():
    b = hut(True, win=(1220, 120)) + glow(780, 430, 640, 1) + glow(780, 430, 380, .9) + sparkles(15, 16, 520, 1060, 80, 600)
    b += mikhail(780, 860, 1.65, "shirt", "smile", lh=(-8, -168), rh=(8, -168))
    b += semyon(380, 860, 1.35, "shirt", "open", lh=(-30, -120), rh=(40, -170), cap=False, rot=14)
    b += matryona(1180, 860, 1.35, "open", lh=(-10, -190), rh=(20, -190)) + child(1360, 870, 1.0, "#d8685a", "#c9862f", mood="open") + child(1500, 870, .9, "#5aa878", "#8a5230", True, mood="open")
    return svg(b, "#6a5a70", "#584048")


@art("30_angel", "Long before: the angel in heaven among golden clouds, bowing to the great light as he is sent down to the earth below", [[.4, .4], [.75, .2], [.5, .8]])
def a30():
    b = glow(1180, 80, 620, 1) + "".join(path(f"M1180 80 L{x} 900 L{x+110} 900 Z", "#fff8d8", extra='opacity=".18"') for x in (-100, 260, 620, 980, 1340))
    b += cloud(220, 220, 1.5, "#fff4e0") + cloud(1420, 380, 1.3, "#fff4e0") + sparkles(17, 30, 0, 1600, 10, 460)
    b += angel(660, 660, 1.35, "smile", lh=(-7, -168), rh=(7, -168), spread=1.05, rot=6)
    b += hills(830, "#8ac080", "#78b070") + izba(300, 860, .3) + izba(420, 880, .34) + izba(1150, 870, .3) + fir(1260, 880, .35, snow=False)
    b += cloud(660, 700, 2.2, "#fff") + cloud(420, 720, 1.4, "#fff") + cloud(930, 724, 1.5, "#fff")
    return svg(b, "#7ab0e8", "#ffe8c0")


@art("31_mother", "The young mother rests in bed with her two babies and asks the angel to let her stay with them; the angel bends to listen in the soft light", [[.4, .6], [.75, .4], [.25, .3]], "flicker")
def a31():
    b = hut(True, win=(180, 110)) + glow(1180, 420, 560, .95) + glow(560, 560, 330, .55)
    b += angel(1240, 840, 1.4, "sad", lh=(-150, -170), rh=(30, -170), spread=.85, rot=-5)
    b += rect(150, 520, 60, 320, "#8a5a34", 16) + rect(180, 700, 900, 80, "#8a5a34", 18) + rect(210, 770, 40, 90, "#7a4c2c", 8) + rect(1010, 770, 40, 90, "#7a4c2c", 8)
    b += ell(330, 640, 130, 60, "#fffaf0")
    b += g(circ(0, 0, 66, SKIN) + path("M-68 20 Q-88 -76 0 -74 Q88 -76 68 20 Q70 -30 20 -40 Q-10 -18 -50 -26 Q-68 -4 -68 20 Z", "#8a5230") + face(0, 4, 58, "smile"), 340, 580)
    b += path("M380 660 Q560 590 760 640 Q940 620 1070 700 L1070 736 H300 Z", "#c8687a") + "".join(rect(i, 668, 54, 44, c, 9, 'opacity=".75"') for i, c in ((470, "#ffd36b"), (610, "#7ab0c8"), (750, "#9ac878"), (890, "#ffd36b")))
    b += path("M410 630 Q500 700 610 640", "none", "#f4ead8", 34) + circ(612, 638, 20, SKIN)
    b += baby(520, 618, 1.45, "#f4c8c0", -16) + baby(680, 604, 1.45, "#c8d8f4", 14)
    return svg(b, "#6a5a70", "#584048")


@art("32_wings", "Above the sleeping village a wind catches the angel: his wings drift away, a small light rises to heaven, and he comes down beside the road", [[.5, .65], [.72, .2], [.28, .28]])
def a32():
    b = sparkles(19, 40, 0, 1600, 20, 520) + glow(1230, 130, 190, 1) + circ(1230, 130, 22, "#fffbe0")
    b += path("M1100 300 Q1180 240 1200 180", "none", "#fff6c0", 9, 'opacity=".7"')
    b += f'<g opacity=".9">{g(wings(0, 0, .95, spread=.8), 440, 270, 1.0, rot=-24)}</g>'
    b += "".join(feather(x, y, s, r) for x, y, s, r in ((610, 360, 1.2, 40), (330, 420, .9, -50), (720, 470, 1.0, 100), (560, 540, .8, -20), (900, 380, .9, 60)))
    b += path("M180 220 q240 -80 460 20 q120 60 260 10 M240 480 q200 -60 380 10", "none", "#e8ecff", 10, 'opacity=".55"')
    b += hills(660, "#5c6a78", "#505e6e") + izba(220, 730, .45) + izba(380, 700, .36) + izba(1440, 720, .4) + road(670, "#8a8088", False, 13)
    b += glow(900, 700, 220, .6) + huddle(880, 850, 1.1, "shut", tint=True)
    return svg(b, "#232a58", "#8a78ac")


# ---------------------------------------------------------------- XI
@art("33_coldchapel", "The fallen angel, now a man, sits behind the locked chapel out of the wind and hears a man coming along the road, carrying felt boots", [[.62, .65], [.2, .5], [.45, .35]], "snow")
def a33():
    b = sparkles(21, 20, 0, 1600, 20, 320) + hills(590, "#7c7084", "#6a6076") + fir(1500, 680, 1.1) + road(660, "#9c8c8c", True, 15)
    b += semyon(260, 780, .95, "jacket", "open", lh=(-100, -120), rh=(90, -190), hold=felt_boots(-100, -120, .8))
    b += chapel(790, 800, 1.2) + huddle(1120, 840, 1.2, "sad", tint=True)
    return svg(b + snowflakes(12, 50), "#2c3466", "#a888a8")


@art("34_twins", "The two little sisters, grown rosy and happy, run to the woman who nursed them, and love shines all round them", [[.5, .55], [.2, .55], [.8, .55]], "leaves")
def a34():
    b = glow(800, 480, 640, .9) + cloud(300, 120, .9) + cloud(1300, 150, 1.1) + hills(580, "#a8cc78", "#94bc68") + tree(160, 700, 1.15, "#a8d070") + tree(1450, 690, 1.0, "#f0a8b8")
    r = R(33)
    b += "".join(circ(r.uniform(0, 1600), r.uniform(700, 890), 10, r.choice(("#fff", "#ffd36b", "#ff9cb0", "#9ac8f4"))) for _ in range(70))
    b += marya(800, 850, 1.55, "smile", lh=(-150, -140), rh=(150, -140), shawl=True)
    b += child(520, 855, 1.2, "#d8685a", "#6a4030", True, rh=(100, -140), lh=(-80, -190), rot=8) + child(1080, 855, 1.2, "#5a8ac8", "#6a4030", True, lh=(-100, -140), rh=(80, -190), lame=True, rot=-8)
    return svg(b, "#a8d8f8", "#fff4d8")


# ---------------------------------------------------------------- XII
@art("35_ascend", "The roof opens, a pillar of light rises from earth to heaven, and the angel with great white wings goes up while Semyon, Matryona and the children kneel", [[.5, .3], [.2, .75], [.8, .75]])
def a35():
    b = logwall(660, "#8a6a74", "#755866", "#6a4e56", "#584048")
    b += path("M300 -20 L1300 -20 L1140 190 L460 190 Z", "#38427e") + sparkles(23, 26, 420, 1180, 0, 160) + path("M280 -20 L460 190 H1140 L1320 -20", "none", "#a8744a", 34)
    b += path("M600 0 H1000 L1100 900 H500 Z", "#ffe9a0", extra='opacity=".55"') + path("M690 0 H910 L960 900 H640 Z", "#fffbe0", extra='opacity=".6"') + glow(800, 330, 520, .95)
    b += angel(800, 600, 1.3, "smile", lh=(-110, -270), rh=(110, -270), spread=1.2)
    b += g(semyon(0, 0, 1.0, "shirt", "open", lh=(-40, -150), rh=(40, -150), cap=False), 300, 920, 1.05, rot=6) + g(child(0, 0, 1.0, "#d8685a", "#c9862f", mood="open"), 480, 910, .9)
    b += g(matryona(0, 0, 1.0, "open", lh=(-20, -180), rh=(20, -180)), 1300, 920, 1.05, rot=-6) + g(child(0, 0, 1.0, "#5aa878", "#8a5230", True, mood="open"), 1120, 910, .9)
    b += "".join(feather(x, y, s, r) for x, y, s, r in ((560, 640, .9, 30), (1050, 560, .8, -40), (700, 760, 1.0, 70)))
    return svg(b, "#6a5a70", "#584048")


@art("36_after", "The hut is quiet again: Semyon, Matryona and the two children sit close together at the table, and one white feather lies beside the bread", [[.45, .5], [.68, .65], [.82, .3]], "flicker")
def a36():
    b = hut(True, win=(1150, 110)) + stove(20, 760, .85) + glow(800, 520, 560, .85)
    b += semyon(520, 800, 1.3, "shirt", "smile", lh=(-70, -140), rh=(130, -150), cap=False)
    b += matryona(900, 800, 1.3, "smile", lh=(-120, -150), rh=(90, -150))
    b += child(700, 760, 1.0, "#d8685a", "#c9862f") + child(1140, 790, 1.05, "#5aa878", "#8a5230", True)
    b += table(820, 880, 940, 220) + bread(660, 648, 1.1) + bowl(860, 656, 1.0, False) + candle(1010, 648, 1.7, "#a8744a") + feather(1170, 636, 1.4, 80)
    b += bench(1430, 860, 260) + slipper(1430, 744, .9) + boot(310, 880, .75)
    return svg(b, "#6a5a70", "#584048")


# ---------------------------------------------------------------- covers
def cover(ru=False):
    b = sparkles(41, 24, 0, 3000, 1150, 1600, kmax=30) + sparkles(43, 10, 0, 560, 40, 1100, kmax=30) + sparkles(44, 10, 2440, 3000, 40, 1100, kmax=30) + circ(2560, 1180, 110, "#fff3b0") + glow(2560, 1180, 320, .6)
    b += g(hills(590, "#8a7a90", "#766a82"), 0, 900, 1.875) + g(fir(0, 0, 1.0), 2780, 2250, 2.2) + g(fir(0, 0, 1.0), 2560, 2160, 1.4) + izba(2270, 2130, .9, snow=True)
    b += path("M0 2500 Q700 2410 1500 2490 T3000 2450 V3000 H0 Z", "#e8ecfa") + path("M0 2800 Q900 2700 1700 2820 T3000 2740 V3000 H0 Z", "#cfd8f4")
    b += chapel(560, 2560, 2.0, snow=True) + glow(1760, 1900, 850, .8)
    b += g(wings(0, 0, 1.0), 1990, 1840, 2.2, rot=0).replace('<g opacity="1.0">', '<g opacity=".4">')
    b += mikhail(1990, 2760, 3.5, "kaftan", "smile", lh=(-60, -130), rh=(60, -130))
    b += semyon(1330, 2760, 3.5, "jacket", "smile", lh=(40, -190), rh=(150, -208), cap=True)
    r = R(77)
    flakes = [(r.uniform(0, 3000), r.uniform(0, 2900), r.uniform(7, 16)) for _ in range(170)]
    b += "".join(circ(x, y, k, "#fff", 'opacity=".85"') for x, y, k in flakes if not (330 < x < 2670 and 150 < y < 1150))      # none behind the lettering
    font = "Lora, 'Times New Roman', Georgia, serif"
    author = "ЛЕВ ТОЛСТОЙ" if ru else "LEO TOLSTOY"
    t = f'<text x="1500" y="300" text-anchor="middle" font-family="{font}" font-size="130" letter-spacing="30" fill="#ffe39a">{author}</text>'
    t += path("M1180 400 H1820", "none", "#ffd36b", 9)
    lines = ("ЧЕМ ЛЮДИ", "ЖИВЫ") if ru else ("WHAT MEN", "LIVE BY")
    for k, (line, w) in enumerate(zip(lines, (2150, 1300) if ru else (2200, 1700))):
        t += f'<text x="1500" y="{710 + k * 360}" text-anchor="middle" font-family="{font}" font-size="340" font-weight="700" fill="#fff8e4" textLength="{w}" lengthAdjust="spacingAndGlyphs">{line}</text>'
    return svg(b + t, "#232a5c", "#c89aac", 3000, 3000)


FILES = {n: v[0] for n, v in REG.items()}
FILES.update({"cover": cover, "cover_ru": lambda: cover(True)})
if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for n, fn in FILES.items():
        open(f"art/{n}.svg", "w", encoding="utf-8").write(fn())
    print(len(FILES), "svg files")

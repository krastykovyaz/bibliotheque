#!/usr/bin/env python3
"""Illustrations and covers for "Mumu". REG: name -> (drawing function, alt text, camera focus points, fx).
A story children read: soft bright colours and rounded shapes. The drowning is not drawn: only the boat, the water and Gerasim's back."""
import math, os
from kit import *

REG = {}


def art(name, alt, focus, fx=None):
    def deco(fn):
        REG[name] = (fn, alt, focus, fx)
        return fn
    return deco


def scarf_red(x, y, s=1.0):
    return g(path("M-34 0 L34 -6 L40 56 L0 40 L-28 62 Z", "#e0443c") + circ(-8, 18, 5, "#ffd36b") + circ(14, 30, 5, "#ffd36b"), x, y, s)


def cockerel(x, y, s=1.0):
    b = ell(0, 0, 34, 28, "#c8843c") + circ(24, -30, 18, "#c8843c") + path("M-28 -6 Q-70 -50 -34 -62 Q-30 -30 -8 -18 Z", GOLD) + path("M-8 -4 Q14 -22 22 6 Q4 18 -8 -4 Z", GOLD)
    b += path("M16 -46 q6 -16 12 0 q8 -14 10 4 Z", "#d8485a") + path("M40 -32 l18 4 l-18 8 Z", GOLD) + circ(28, -34, 4, INK) + rect(-5, 24, 10, 34, "#e8d0a0", 4)
    return g(b, x, y, s)


# ---------------------------------------------------------------- I
@art("01_house", "A grey house with white columns and a crooked balcony in a quiet Moscow street, an old lady at an upper window and the yard-keeper with his broom at the gate", [[.5, .45], [.2, .7], [.82, .72]])
def a01():
    b = cloud(260, 120) + cloud(1300, 170, .8) + city(560, 4)
    b += rect(0, 560, 1600, 340, "#b8d890") + tree(150, 700, 1.05) + tree(1450, 690, 1.0, "#8cc470")
    b += mansion(800, 720, 1.05) + head(800, 210, .75, "#d8d4dc", "#8a5a9a", "stern", "scarf")
    b += rect(0, 718, 1600, 182, "#dcc8a4") + fence(0, 360, 760, 130) + fence(1240, 1600, 760, 130)
    b += gerasim(1160, 870, .82, "smock", "calm", lh=(-70, -190), rh=(104, -190), hold=broom(112, -10, 1.05))
    return svg(b, *SUMMER)


@art("02_plough", "Gerasim ploughing his field in the village with a small horse, the dark earth turning behind him", [[.35, .5], [.72, .62], [.5, .25]])
def a02():
    b = circ(1350, 150, 70, "#ffe48a") + glow(1350, 150, 190, .8) + cloud(420, 140) + izba(180, 520, .55) + izba(430, 505, .42) + tree(60, 530, .6) + tree(1500, 540, .7, birch=True)
    b += meadow(520, "#b4da7c", "#a07048") + "".join(path(f"M0 {690+i*52} Q800 {668+i*52} 1600 {690+i*52}", "none", "#86582f", 14) for i in range(4))
    b += tufts(3, 26, 540, 640) + horse(1060, 780, 1.12, "#c89058", "#6a4028")
    plough = path("M-20 -190 L170 -60 L250 -80", "none", "#7a4a28", 24) + path("M60 -140 L120 -190", "none", "#7a4a28", 18) + path("M140 -78 L236 4 L120 -6 Z", "#8a90a0")
    b += g(plough, 660, 800) + path("M860 718 Q940 700 1000 660", "none", "#6a4028", 8)
    b += gerasim(570, 830, 1.2, "red", "smile", lh=(60, -196), rh=(116, -218), rot=6)
    return svg(b, *SUMMER)


@art("03_yard", "Gerasim sweeping the courtyard clean, the water barrel and a neat pile of logs beside him", [[.45, .55], [.8, .7], [.2, .35]])
def a03():
    b = yard() + barrel(1010, 800, 1.0)
    for row, n in enumerate((6, 5, 4)):
        b += "".join(circ(120 + row * 33 + i * 66, 800 - row * 58, 34, "#c89460", 'stroke="#8a5c34" stroke-width="9"') + circ(120 + row * 33 + i * 66, 800 - row * 58, 12, "#e0b880") for i in range(n))
    b += gerasim(700, 850, 1.22, "smock", "calm", lh=(40, -190), rh=(120, -230), hold=broom(110, -40, 1.05, -28))
    b += "".join(path(f"M{x} {y} l22 -10", "none", "#a8864c", 7) for x, y in ((900, 850), (935, 828), (962, 862)))
    return svg(b, *DAY)


@art("49_chores", "Gerasim chopping firewood so strongly that the logs fly apart, while the old water-cart horse watches", [[.45, .55], [.8, .6], [.2, .75]])
def a49():
    b = yard() + horse(280, 800, 1.15, "#b0a498", "#7a6e66") + barrel(110, 810, .8)
    b += ell(900, 840, 96, 26, "#8a5c34") + rect(804, 760, 192, 80, "#a8744a") + ell(900, 760, 96, 26, "#d8a86c")
    axe = path("M0 0 L128 -70", "none", "#9a6a40", 20) + path("M100 -92 Q160 -120 176 -48 L128 -50 Z", "#aab4c8", "#6a7488", 5)
    b += gerasim(700, 860, 1.24, "smock", "smile", lh=(70, -330), rh=(104, -360), hold=g(axe, 86, -346))
    for x, y, r in ((1060, 600, 30), (1150, 690, -45), (740, 330, 18)):
        b += g(rect(-60, -22, 120, 44, "#c89460", 14) + ell(60, 0, 12, 22, "#e0b880"), x, y, rot=r)
    return svg(b, *DAY)


@art("04_geese", "Gerasim feeding the geese in the yard, as grave and steady as an old gander himself", [[.45, .55], [.72, .75], [.2, .8]])
def a04():
    b = yard()
    b += gerasim(640, 840, 1.25, "smock", "smile", lh=(-60, -190), rh=(130, -190), hold=bowl(-60, -180, .8, "#e8c860", False, "#c89460"))
    b += goose(880, 850, 1.2, -1) + goose(1100, 820, 1.0, -1) + goose(320, 860, 1.1) + goose(150, 800, .85)
    r = R(8)
    b += "".join(ell(r.uniform(700, 980), r.uniform(780, 870), 7, 5, "#e8b848") for _ in range(26))
    return svg(b, *DAY)


@art("05_room", "Gerasim's little room over the kitchen: the huge oak bed, the stout chest, the small table and the three-legged stool", [[.35, .6], [.75, .6], [.15, .3]])
def a05():
    b = room_w("#eccb98", sky="#bfe3ff", win=(120, 110))
    b += "".join(path(f"M{i} 0 V650", "none", "#d8b078", 5) for i in range(80, 1600, 120)) + window(120, 110, 240, 290, "#bfe3ff", False)
    b += bed(640, 800, 1.05) + chest(640, 805, .8) + table(1230, 790, .95, 250) + candle(1230, 586, 1.1) + stool(1450, 840, 1.1)
    b += path("M1050 190 v70", "none", "#7a4a28", 10) + path("M1008 262 h84 v70 q-42 26 -84 0 Z", "#3a3844") + path("M1026 262 q0 -46 24 -46 q24 0 24 46", "none", "#3a3844", 12) + path("M1190 200 h210", "none", "#8a5a34", 16)
    b += rect(1215, 130, 52, 66, "#c9604a", 14) + rect(1300, 146, 60, 50, "#7a9a78", 14)
    return svg(b)


# ---------------------------------------------------------------- II
@art("06_mistress", "The old lady in her armchair, taking a pinch of snuff and talking to her head butler Gavrila", [[.35, .5], [.72, .45], [.5, .75]])
def a06():
    b = parlour() + armchair(560, 840, 1.5, "#c8788a")
    snuff = rect(-24, -14, 48, 28, GOLD, 8) + ell(0, -14, 24, 7, "#fff0b0")
    b += mistress(560, 830, 1.35, "proud", lh=(-90, -140), rh=(30, -208), sit=True, hold=g(snuff, -92, -146))
    b += gavrila(1130, 850, 1.38, "smile", lh=(-30, -140), rh=(30, -136), flip=-1)
    return svg(b)


@art("07_laundry", "Tatyana, the quiet laundress, ironing the fine linen in the wash-house", [[.45, .5], [.75, .65], [.2, .35]])
def a07():
    b = room_w("#cfe0ec", "#b89878", sky="#bfe3ff", win=(130, 110))
    b += path("M440 120 Q800 200 1500 110", "none", "#8a7a6a", 6)
    for x, y, w, c in ((540, 140, 150, "#fff8f0"), (760, 158, 120, "#ffe4ec"), (940, 158, 170, "#fff8f0"), (1180, 146, 110, "#e4f0ff"), (1340, 130, 130, "#fff8f0")):
        b += path(f"M{x} {y} h{w} l-8 190 q{-w/2+8} 20 {-w+16} 0 Z", c, "#c8c0d0", 4) + rect(x + 8, y - 14, 14, 30, "#b8824e", 5) + rect(x + w - 22, y - 14, 14, 30, "#b8824e", 5)
    iron = path("M-60 0 H60 Q40 -46 -50 -40 Z", "#6a7088") + path("M-36 -40 q30 -40 60 -2", "none", "#8a5a34", 14)
    b += tatyana(720, 850, 1.4, "calm", lh=(-20, -120), rh=(92, -150))
    b += table(900, 860, 1.15, 620, "#fff4e4") + g(iron, 836, 610) + "".join(rect(1020, 590 - i * 24, 190, 22, c, 8) for i, c in enumerate(("#fff8f0", "#e4f0ff", "#ffe4ec")))
    b += path("M180 800 Q190 880 290 880 Q390 880 400 800 Z", "#b87a48") + ell(290, 800, 110, 24, "#cfe8ff") + circ(250, 790, 24, "#fff") + circ(310, 776, 34, "#fff") + circ(350, 794, 20, "#fff")
    return svg(b)


@art("08_gingerbread", "Gerasim, smiling, holds out a gingerbread cockerel with gold on its wings to the startled Tatyana in the yard", [[.52, .55], [.3, .45], [.75, .55]])
def a08():
    b = yard() + goose(180, 850, .9)
    cloth = path("M-40 -6 Q0 -30 40 -6 L34 60 Q0 48 -34 60 Z", "#fff8f0", "#c8c0d0", 4)
    b += tatyana(1030, 850, 1.3, "open", lh=(-90, -180), rh=(50, -226), flip=1, hold=g(cloth, 60, -238))
    b += gerasim(610, 860, 1.3, "red", "smile", lh=(-100, -180), rh=(170, -250), hold=cockerel(192, -268, 1.05))
    return svg(b + sparkles(4, 6, 700, 920, 440, 600), *DAY)


@art("09_table", "At the servants' dinner table Gerasim rises, stern, beside Tatyana, and the scolding wardrobe keeper ducks her head in surprise", [[.45, .4], [.75, .6], [.2, .6]])
def a09():
    b = room_w("#e8c8a0", sky="#bfe3ff", win=(1240, 90))
    b += gerasim(620, 800, 1.2, "red", "stern", lh=(-120, -200), rh=(200, -230))
    b += companion(940, 800, 1.05, "#a8685a", "open", lh=(-60, -120), rh=(60, -120)) + tatyana(330, 790, 1.15, "sad")
    b += stepan(1200, 790, 1.02, "open") + uncle(1430, 790, 1.0, "open") + person(110, 800, 1.05, "#7a8ab0", "none", "open")
    b += table(800, 900, 1.35, 1100, "#f4ead8") + "".join(bowl(x, 612, .9) for x in (260, 480, 760, 1060, 1320))
    b += rect(150, 588, 70, 26, "#c8883c", 12)
    return svg(b)


# ---------------------------------------------------------------- III
@art("10_butler", "Gavrila sitting by his window among the iron-bound chests, rubbing his chin and wondering what to do", [[.45, .45], [.8, .65], [.2, .35]])
def a10():
    b = room_w("#d8c8e0", sky="#ffe4c0", win=(190, 100))
    b += chest(1180, 760, 1.5) + chest(1190, 596, 1.2) + chest(1440, 800, 1.1) + chest(160, 800, 1.2)
    b += armchair(700, 850, 1.1, "#8a7ab0") + gavrila(700, 850, 1.38, "stern", lh=(-90, -110), rh=(24, -240))
    b += table(430, 860, .8, 260) + samovar(430, 690, .9)
    b += "".join(circ(x, y, r, "#fdf4ff") for x, y, r in ((850, 330, 16), (900, 270, 24))) + ell(1010, 170, 130, 90, "#fdf4ff") + '<text x="1010" y="212" text-anchor="middle" font-family="Georgia, serif" font-size="130" fill="#8a5a9a">?</text>'
    return svg(b)


@art("11_kapiton", "Kapiton the shoemaker leaning jauntily against the doorpost in his patched coat and boots full of holes", [[.35, .55], [.75, .5], [.4, .85]])
def a11():
    b = room_w("#d8c8e0", sky="#ffe4c0", win=(1240, 110))
    b += rect(240, 90, 270, 570, "#8a5a38", 12) + rect(262, 112, 226, 548, "#a8744a", 8) + circ(462, 390, 12, GOLD)
    b += kapiton(560, 860, 1.45, "proud", lh=(-30, -130), rh=(26, -128), rot=-7)
    b += gavrila(1090, 850, 1.38, "stern", lh=(-110, -180), rh=(40, -150))
    return svg(b + chest(1450, 800, 1.2))


@art("12_plea", "Kapiton waving his hands and pleading with Gavrila, while he imagines the huge yard-keeper's fist", [[.3, .55], [.75, .3], [.65, .75]])
def a12():
    b = room_w("#d8c8e0", sky="#ffe4c0", win=None)
    dream = gerasim(0, 0, .74, "red", "stern", lh=(-90, -150), rh=(140, -300))
    b += bubble(g(dream, 1000, 405), 1030, 220, 300, 160, ((700, 360), (640, 420)))
    b += kapiton(480, 850, 1.45, "open", lh=(-130, -290), rh=(130, -280))
    b += gavrila(1220, 860, 1.3, "calm", lh=(-84, -190), rh=(84, -110))
    return svg(b + chest(150, 800, 1.1))


@art("13_threshold", "Tatyana standing quietly at the door with lowered eyes while Gavrila speaks to her", [[.3, .5], [.7, .5], [.5, .75]])
def a13():
    b = room_w("#d8c8e0", sky="#ffe4c0", win=(1230, 110))
    b += rect(220, 90, 300, 570, "#8a5a38", 12) + rect(246, 116, 248, 544, "#ffe9c8", 6)
    b += tatyana(380, 800, 1.35, "shut", lh=(-6, -120), rh=(8, -118))
    b += table(1180, 860, 1.0, 380) + samovar(1250, 646, 1.0) + gavrila(900, 850, 1.38, "calm", lh=(-130, -180), rh=(60, -120))
    return svg(b)


# ---------------------------------------------------------------- IV
@art("14_council", "The servants gathered round a table in the morning, heads together, thinking hard about what to do", [[.5, .45], [.2, .55], [.8, .55]])
def a14():
    b = room_w("#c8b0c8", sky="#d8ecff", win=(130, 90))
    b += uncle(340, 790, 1.15, "calm") + companion(600, 780, 1.05, "#7a9a78", "calm") + gavrila(850, 790, 1.2, "stern", rh=(20, -240))
    b += stepan(1090, 790, 1.12, "calm") + person(1330, 790, 1.1, "#b8785a", "cap", "calm")
    b += table(820, 900, 1.35, 1060, "#e8d8c0") + samovar(210, 612, .8)
    return svg(b)


@art("15_gate", "Gerasim waits by the post at the gate, poking the ground with his shovel, while the household peeps out from every window", [[.65, .6], [.3, .45], [.9, .35]])
def a15():
    b = yard()
    b += head(390, 395, .55, "#c9862f", "#c8687a", "open") + head(652, 395, .55, "#6a4030", "#7aa880", "open") + head(1510, 352, .6, "#d8c8b0", "#7a8ac0", "open") + g(head(0, 0, .8, "#d8782c", "#6a62a8", "open"), 960, 465)
    b += fence(940, 1180, 620, 170)
    b += rect(1040, 740, 90, 130, "#9a8a7a", 26)
    shovel = path("M0 -190 L40 40", "none", "#9a6a40", 18) + path("M14 30 L74 22 L68 100 Q40 112 22 96 Z", "#8a90a0")
    b += gerasim(1090, 880, 1.15, "red", "calm", lh=(60, -150), rh=(130, -190), hold=g(shovel, 110, -150))
    return svg(b, *DAY)


@art("16_pushed", "Gerasim turns away with a sad wave of his hand, leaving Tatyana beside the astonished Kapiton", [[.28, .5], [.68, .55], [.88, .5]])
def a16():
    b = room_w("#c8b0c8", sky="#bfe3ff", win=(1250, 100))
    b += rect(70, 70, 270, 590, "#8a5a38", 12) + rect(92, 92, 226, 568, "#ffe9c8", 6)
    b += gerasim(330, 860, 1.3, "red", "sad", lh=(-110, -160), rh=(150, -250), flip=-1)
    b += tatyana(900, 850, 1.3, "sad") + kapiton(1140, 850, 1.35, "open", lh=(-70, -190), rh=(90, -180))
    return svg(b)


@art("17_alone", "Gerasim sitting alone on his great bed, cheek on his hand, rocking to a silent song by the evening window", [[.45, .55], [.18, .3], [.75, .6]])
def a17():
    b = room_w("#8a86b4", "#8a6a72", sky="#35427a", win=(150, 100), moon=True)
    b += bed(780, 830, 1.2, "#8a5a8a") + gerasim(700, 880, 1.2, "red", "sleep", lh=(-70, -130), rh=(40, -330), rot=-4)
    b += candle(1300, 650, 1.4) + table(1300, 880, 1.2, 220) + stool(1480, 860, 1.0)
    return svg(b)


# ---------------------------------------------------------------- V
@art("18_farewell", "Gerasim gives Tatyana a red kerchief as she sits in the cart that will take her to a far village", [[.45, .45], [.75, .6], [.15, .55]])
def a18():
    b = cloud(300, 130) + city(520, 6) + meadow(520) + path("M520 900 Q900 640 1600 560 V700 Q1100 720 960 900 Z", "#dcc294")
    b += horse(1360, 760, 1.05, "#a87850", "#5a3a28") + path("M1100 640 L1300 650", "none", "#7a4a28", 12)
    b += g(tatyana(0, 0, 1.0, "cry", lh=(-90, -180), rh=(50, -130)), 880, 700, 1.1) + g(kapiton(0, 0, 1.0, "sleep"), 1040, 720, 1.0) + cart(960, 780, 1.2)
    b += gerasim(500, 860, 1.25, "coat", "sad", lh=(-100, -150), rh=(180, -250), hold=scarf_red(196, -272, 1.3))
    return svg(b + tufts(9, 20, 760, 890, x1=500), *EVE)


@art("19_rescue", "By the river in the evening Gerasim stoops and lifts a shivering little white puppy out of the mud", [[.45, .65], [.6, .7], [.8, .3]])
def a19():
    b = circ(1280, 200, 80, "#ffb45a") + glow(1280, 200, 260, .8) + city(430, 5, .55) + rect(0, 430, 1600, 40, "#8cc070") + water(465, "#8ab0d8", "#6a90c4")
    b += path("M0 640 Q300 600 640 680 Q860 730 940 900 H0 Z", "#a8cc74") + path("M640 680 Q860 730 940 900 H1130 Q1000 720 640 680 Z", "#9a7450")
    b += gerasim(560, 850, 1.22, "coat", "smile", lh=(40, -170), rh=(200, -140), rot=24)
    b += mumu(950, 770, 1.0, "puppy", "sad", flip=-1) + ell(950, 772, 96, 22, "#8a6444") + "".join(circ(x, y, 7, "#cfe8ff") for x, y in ((1040, 680), (1062, 712), (880, 668)))
    return svg(b + tufts(2, 30, 700, 880, x1=420), *DUSK)


@art("20_milk", "On Gerasim's bed the puppy laps milk from a little cup while Gerasim, bending close, laughs with joy", [[.55, .65], [.3, .4], [.8, .3]])
def a20():
    b = room_w("#eccb98", sky="#35427a", win=(1250, 90), moon=True)
    b += gerasim(420, 900, 1.35, "red", "open", lh=(-60, -150), rh=(250, -150))
    b += rect(560, 700, 900, 70, "#a8703c", 14) + rect(600, 770, 80, 130, "#7a4a28", 10) + rect(1340, 770, 80, 130, "#7a4a28", 10) + rect(580, 660, 860, 56, "#b8586a", 24)
    r = R(6)
    b += "".join(path(f"M{r.uniform(760,1240):.0f} {r.uniform(662,694):.0f} l{r.uniform(20,60):.0f} {r.uniform(-14,14):.0f}", "none", "#f0cc60", 7) for _ in range(40))
    b += mumu(900, 690, 1.35, "puppy", "happy") + bowl(1040, 690, 1.0, "#fffdf8", False, "#9ac0e0") + candle(1330, 660, 1.5)
    return svg(b)


@art("21_grown", "Mumu, now a handsome little spaniel, trots proudly beside Gerasim and the water-cart horse on the way to the river", [[.1, .7], [.4, .75], [.75, .55]])
def a21():
    b = circ(250, 160, 66, "#ffe48a") + glow(250, 160, 180, .8) + cloud(900, 130) + city(470, 7) + water(465, seed=5, n=24) + meadow(620) + path("M0 760 Q800 690 1600 740 V850 Q800 800 0 880 Z", "#dcc294")
    b += tufts(7, 24, 650, 700) + horse(1180, 790, 1.15, "#b0a498", "#7a6e66") + barrel(880, 700, .85) + path("M760 718 H1040", "none", "#7a4a28", 16) + wheel(820, 760, 62) + wheel(960, 760, 62)
    b += gerasim(380, 840, 1.2, "smock", "smile", lh=(-110, -180), rh=(110, -150))
    b += mumu(650, 860, 1.05, "run", "happy")
    return svg(b, *SUMMER)


@art("22_watch", "At night Mumu keeps watch by the brooms and shovels, ears pricked, while the old yellow dog Volchok dozes in his kennel", [[.35, .7], [.75, .65], [.55, .2]])
def a22():
    b = sparkles(11, 24, 0, 1600, 20, 260, kmax=12) + circ(1050, 130, 56, "#fff3b0") + glow(1050, 130, 160, .6) + yard(False, "#8a7e8e")
    b += broom(300, 800, 1.3, 8) + broom(380, 800, 1.2, 14) + path("M160 440 L210 770", "none", "#9a6a40", 16) + path("M186 760 L240 752 L234 830 Q214 842 194 828 Z", "#8a90a0")
    b += mumu(580, 850, 1.45, "sit", "smile")
    kennel = rect(-130, -170, 260, 170, "#b87a48", 8) + path("M-165 -160 L0 -290 L165 -160 Z", "#a85a48") + path("M-62 0 V-80 Q0 -150 62 -80 V0 Z", "#4a3024")
    dog = ell(0, -26, 66, 28, "#e0b458") + circ(52, -44, 34, "#e0b458") + ell(80, -34, 24, 18, "#e0b458") + path("M34 -70 Q8 -54 22 -18 Q42 -28 50 -58 Z", "#a8743c") + path("M52 -52 q10 9 20 0", "none", INK, 5) + ell(100, -36, 9, 8, INK) + circ(-24, -34, 10, "#a8743c") + circ(8, -18, 7, "#a8743c")
    b += g(kennel, 1230, 800, 1.15) + g(dog, 1240, 800, 1.1)
    b += '<text x="1370" y="640" font-family="Georgia, serif" font-size="56" fill="#fff8e4">z z</text>'
    return svg(b, *NIGHT)


# ---------------------------------------------------------------- VI
@art("23_roses", "Mumu lies under a rose bush in the middle flower bed, happily gnawing a bone, as the old lady looks out of the window", [[.76, .5], [.45, .7], [.2, .55]])
def a23():
    b = rect(0, 0, 1600, 560, "#c4c4cc") + "".join(rect(i, 0, 46, 560, "#fffdf8", 10) for i in (60, 640))
    b += window(1080, 80, 300, 380, "#8aa0c4", False) + path("M1066 66 H1190 Q1130 220 1080 400 L1066 400 Z M1394 66 H1280 Q1340 220 1390 400 L1394 400 Z", "#c8586a") + mistress(1230, 548, .98, "open")
    b += rect(1040, 454, 380, 106, "#c4c4cc") + rect(1056, 450, 348, 30, "#fff8ee", 10) + window(200, 90, 240, 320, "#8aa0c4", False)
    b += rect(0, 560, 1600, 340, "#b8d888") + ell(640, 800, 460, 90, "#9a6a46")
    r = R(31)
    bush = "".join(circ(r.uniform(300, 640), r.uniform(520, 700), r.uniform(46, 80), "#6aa850") for _ in range(26))
    bush += "".join(circ(x, y, 30, "#e85a7a") + circ(x, y, 17, "#ff8aa0") + circ(x, y, 7, "#e85a7a") for x, y in ((330, 560), (430, 500), (540, 580), (610, 520), (380, 650), (500, 680)))
    b += bush + mumu(760, 820, 1.35, "lie", "happy")
    bone = rect(-54, -11, 108, 22, "#fff8e4", 10) + "".join(circ(sx * 54, sy * 12, 15, "#fff8e4") for sx in (-1, 1) for sy in (-1, 1))
    b += g(bone, 984, 790, rot=-8) + fence(0, 220, 880, 110, "#e8e0d0") + fence(1220, 1600, 880, 110, "#e8e0d0") + tufts(5, 18, 830, 890, x0=240, x1=1200)
    return svg(b, *SUMMER)


@art("50_window", "The lady at the drawing-room window asks whose dog that is, and her companions crowd round her in a flutter", [[.4, .5], [.7, .5], [.12, .35]])
def a50():
    b = parlour()
    b += mistress(470, 860, 1.38, "open", lh=(-150, -250), rh=(80, -128))
    b += companion(860, 840, 1.2, "#7a9a78", "open", lh=(-40, -200), rh=(40, -200)) + companion(1100, 830, 1.12, "#6a8aa8", "smile") + companion(1330, 845, 1.18, "#b8806a", "open", flip=-1)
    return svg(b)


@art("51_chase", "The footman Stepan tries to catch Mumu, who slips between his fingers and runs to Gerasim with her tail in the air", [[.55, .65], [.25, .45], [.85, .5]])
def a51():
    b = yard() + barrel(330, 640, .9, -62)
    b += gerasim(290, 850, 1.25, "smock", "smile", lh=(-90, -230), rh=(80, -280))
    b += stepan(1180, 840, 1.3, "open", lh=(-170, -90), rh=(-110, -140), rot=-22)
    b += mumu(720, 850, 1.2, "run", "happy", flip=-1) + path("M900 760 h70 M920 800 h96 M896 840 h60", "none", "#fff", 10, 'opacity=".85"')
    return svg(b, *DAY)


@art("24_parlour", "Little Mumu stands on the shining parquet of the drawing room, shy and frightened, while the lady calls her", [[.5, .7], [.2, .5], [.82, .5]])
def a24():
    b = parlour() + armchair(300, 800, 1.2, "#c8788a")
    b += mistress(310, 800, 1.22, "smile", lh=(-70, -128), rh=(170, -150), sit=True)
    b += stepan(1380, 830, 1.18, "smile", lh=(-110, -120)) + companion(1110, 760, .95, "#7a9a78", "smile") + companion(560, 740, .9, "#6a8aa8", "smile")
    b += mumu(840, 850, 1.15, "stand", "sad", flip=-1, tail="low")
    return svg(b)


@art("25_shy", "Mumu draws back and shows her little teeth, and the lady quickly pulls her hand away while the companions throw up their hands", [[.45, .65], [.25, .4], [.8, .45]])
def a25():
    b = parlour()
    b += companion(1180, 810, 1.1, "#7a9a78", "open", lh=(-80, -300), rh=(80, -300)) + companion(1400, 830, 1.14, "#6a8aa8", "open", lh=(-90, -290), rh=(70, -310))
    b += mistress(420, 860, 1.38, "open", lh=(-90, -128), rh=(130, -260))
    b += mumu(840, 850, 1.25, "sit", "growl", flip=-1)
    b += bowl(690, 862, .8, "#fffdf8", False, "#9ac0e0")
    return svg(b)


@art("26_sofa", "The lady sits cross and gloomy on her sofa in the candlelight, a handkerchief to her forehead", [[.45, .5], [.8, .55], [.15, .35]])
def a26():
    b = parlour(True) + sofa(700, 800, 1.25, "#a86a8a")
    b += mistress(700, 800, 1.35, "stern", lh=(-90, -140), rh=(34, -294), sit=True, hold=path("M10 -312 q30 -16 52 4 l-12 36 q-24 -4 -40 -40 Z", "#fff8ee"))
    b += table(1260, 850, .95, 240) + candle(1230, 646, 1.7) + rect(1290, 590, 34, 56, "#9ac8e0", 12) + rect(1298, 568, 18, 26, "#e8b848", 6)
    b += companion(190, 860, 1.12, "#6a7a8a", "sad", lh=(-30, -190), rh=(30, -190))
    return svg(b)


@art("27_order", "The next morning the lady tells Gavrila that the dog must be gone that very day, and he bows his head", [[.35, .45], [.72, .45], [.5, .75]])
def a27():
    b = parlour() + armchair(480, 850, 1.5, "#c8788a")
    b += mistress(480, 840, 1.38, "stern", lh=(-90, -140), rh=(160, -250), sit=True)
    b += g(gavrila(0, 0, 1.38, "sad", lh=(-20, -130), rh=(26, -126)), 1100, 850, rot=-6)
    b += table(800, 870, .7, 280) + samovar(800, 722, .7)
    return svg(b)


# ---------------------------------------------------------------- VII
@art("28_cab", "Stepan drives away in a cab with Mumu held in his arms, and she looks back over his shoulder", [[.45, .4], [.75, .6], [.15, .4]])
def a28():
    b = cloud(260, 120) + city(600, 8, .8) + rect(0, 600, 1600, 300, "#d8c4a4") + "".join(ell(x, y, 34, 13, "#c0aa88") for x in range(60, 1600, 130) for y in (700, 790, 870))
    b += horse(1130, 800, 1.2, "#8a6450", "#4a3028") + path("M770 650 L1060 660", "none", "#6a4028", 12)
    b += g(person(0, 0, 1.0, "#5a6a9a", "top", "calm", lh=(70, -150), rh=(110, -160)), 900, 720, .95)
    b += g(stepan(0, 0, 1.0, "calm", lh=(-20, -170), rh=(30, -150)), 520, 760, 1.2) + mumu(480, 570, .72, "puppy", "sad", flip=-1)
    b += path("M300 660 Q320 790 520 790 H820 V620 H760 V690 H420 Q380 690 372 600 Z", "#a84a52") + wheel(440, 800, 82) + wheel(760, 810, 72)
    b += path("M60 600 h140 M90 660 h100 M40 720 h130", "none", "#fff", 11, 'opacity=".8"')
    return svg(b, *DAY)


@art("29_search", "Gerasim searches the Moscow streets at dusk, showing passers-by with his hand how small his dog is", [[.45, .55], [.2, .45], [.8, .45]])
def a29():
    b = circ(1330, 190, 70, "#ffb45a") + glow(1330, 190, 230, .7) + city(600, 9, 1.0) + rect(0, 600, 1600, 300, "#c4b0a4") + path("M0 720 H1600", "none", "#a89488", 10)
    b += person(220, 800, 1.15, "#6a5a8a", "top", "calm") + person(1330, 800, 1.1, "#5a7a7a", "scarf", "sad", flip=-1, skirt=True) + person(1080, 730, .8, "#8a6a5a", "cap", "calm")
    b += gerasim(660, 860, 1.28, "smock", "sad", lh=(-140, -260), rh=(150, -120))
    b += path("M900 706 q30 -22 62 0", "none", "#fff", 8, 'stroke-dasharray="14 14"')
    b += bubble(g(mumu(0, 0, .72, "sit", "smile"), 925, 245), 950, 170, 170, 100, ((760, 300), (722, 336)))
    return svg(b, *EVE)


@art("30_return", "In the moonlit hayloft Mumu has come back, a piece of broken cord on her neck, and Gerasim gathers her joyfully in his arms", [[.52, .45], [.2, .25], [.8, .7]])
def a30():
    b = rect(0, 0, 1600, 900, "#5a4a70") + "".join(path(f"M{i} 0 V900", "none", "#4c3e62", 8) for i in range(60, 1600, 140))
    b += rect(1180, 90, 280, 260, "#c8b498", 14) + rect(1200, 110, 240, 220, "#2c3a6e", 8) + circ(1350, 180, 44, "#fff3b0") + glow(1350, 180, 150, .7) + star(1240, 160, 12) + moonbeam(1200, 220)
    r = R(13)
    b += path("M0 660 Q300 560 700 640 Q1100 560 1600 650 V900 H0 Z", "#d8ac54")
    b += "".join(path(f"M{r.uniform(0,1600):.0f} {r.uniform(650,890):.0f} l{r.uniform(-34,34):.0f} {r.uniform(-30,10):.0f}", "none", r.choice(("#f4d47a", "#b8903c")), 6) for _ in range(200))
    b += gerasim(740, 860, 1.3, "smock", "open", lh=(-20, -170), rh=(110, -180))
    b += mumu(750, 700, 1.15, "puppy", "happy") + path("M806 640 q16 30 -4 58 l12 8 l-18 8", "none", "#a8804c", 7)
    b += arm(660, 500, 690, 650, "#7a92b0", 56)
    return svg(b + sparkles(14, 10, 520, 1040, 220, 440))


@art("31_hidden", "Gerasim hides Mumu in his little room, feeding her bread, with the hole in the door stuffed up with his old coat", [[.4, .65], [.78, .45], [.2, .3]])
def a31():
    b = room_w("#eccb98", sky="#bfe3ff", win=(110, 100))
    b += rect(1130, 90, 300, 570, "#8a5a38", 10) + rect(1156, 116, 248, 544, "#a8744a", 6) + "".join(path(f"M{i} 118 V658", "none", "#8a5a38", 6) for i in (1218, 1280, 1342))
    b += ell(1280, 570, 86, 72, "#4a3024") + path("M1200 558 q40 -50 90 -34 q60 -10 70 40 q-10 56 -70 44 q-30 30 -64 2 q-40 -10 -26 -52 Z", "#9a7a5a") + circ(1260, 560, 7, "#6a4a34")
    b += bed(480, 780, .95) + gerasim(620, 870, 1.18, "red", "smile", lh=(-80, -140), rh=(150, -140))
    b += rect(790, 686, 62, 34, "#c8883c", 15) + mumu(930, 860, 1.25, "sit", "happy", flip=-1)
    return svg(b)


@art("32_barking", "In the night yard Mumu barks loudly at the fence, and Gerasim hurries to call her away", [[.55, .7], [.3, .5], [.8, .25]])
def a32():
    b = sparkles(21, 26, 0, 1600, 20, 300, kmax=12) + circ(210, 130, 56, "#fff3b0") + glow(210, 130, 160, .6)
    b += mansion(250, 610, .7) + rect(0, 610, 1600, 290, "#8a7e8e") + fence(820, 1620, 740, 360, "#8a6a60")
    b += gerasim(440, 860, 1.22, "red", "open", lh=(-90, -150), rh=(190, -190))
    b += mumu(900, 850, 1.35, "stand", "bark", rot=-8)
    b += path("M1130 600 q40 -30 40 -72 M1170 640 q70 -40 76 -110 M1104 556 q22 -22 22 -48", "none", "#fff", 11)
    return svg(b, *NIGHT)


@art("48_drops", "The household doctor in soft-soled boots brings the fainting lady her drops on a little silver tray while the maids fuss", [[.4, .5], [.75, .5], [.15, .5]])
def a48():
    b = parlour(True) + sofa(520, 810, 1.2, "#a86a8a")
    b += mistress(520, 810, 1.3, "sleep", lh=(-140, -190), rh=(30, -290), sit=True)
    tray = ell(0, 0, 70, 14, "#d8dde8") + path("M-16 -48 L16 -48 L8 -20 L-8 -20 Z", "#cfe8ff") + rect(-3, -22, 6, 20, "#cfe8ff") + path("M-11 -38 H11 L8 -28 H-8 Z", "#e8a03c")
    b += person(970, 850, 1.3, "#5a6a7a", "none", "calm", flip=1, lh=(-140, -170), rh=(40, -130)) + g(tray, 790, 616)
    b += companion(1270, 840, 1.12, "#b8806a", "open", lh=(-40, -260), rh=(40, -260)) + candle(1440, 650, 1.8) + table(1440, 870, 1.1, 180)
    return svg(b)


# ---------------------------------------------------------------- VIII
@art("33_lights", "Lights spring up in all the windows of the house, and Gerasim runs to his room with Mumu safe under his arm", [[.65, .55], [.3, .35], [.85, .4]], "flicker")
def a33():
    b = sparkles(23, 20, 0, 1600, 20, 240, kmax=11) + yard(True, "#8a7e8e")
    b += head(300, 392, .6, "#c9862f", "#c8687a", "open") + head(745, 392, .6, "#6a4030", "#7aa880", "open")
    b += gerasim(980, 860, 1.22, "red", "open", lh=(-110, -200), rh=(60, -170), rot=9)
    b += mumu(1030, 700, .78, "puppy", "smile") + arm(1070, 530, 1060, 690, RED, 56)
    b += path("M640 700 h110 M600 770 h140 M660 840 h90", "none", "#fff", 11, 'opacity=".75"')
    return svg(b, *NIGHT)


@art("34_stairs", "The butler holds on his cap and leads footmen, cooks and small boys up the narrow stair to Gerasim's door", [[.65, .4], [.4, .6], [.2, .75]])
def a34():
    b = rect(0, 0, 1600, 640, "#bfe3ff") + cloud(240, 130) + mansion(220, 640, .62) + rect(0, 640, 1600, 260, "#d8c4a0")
    b += rect(900, 60, 700, 660, "#c89a68") + "".join(path(f"M900 {i} H1600", "none", "#a87a4c", 5) for i in range(110, 700, 52)) + path("M860 80 L960 0 H1600 V80 Z", "#a85a48")
    b += rect(1360, 130, 180, 280, "#8a5a38", 10) + circ(1510, 280, 10, GOLD) + ell(1448, 350, 34, 28, "#5a3a28")
    b += window(1050, 130, 150, 170, "#7a9ac0", False) + uncle(1125, 320, .5, "calm", lh=(-120, -170), rh=(120, -170)) + rect(1036, 304, 178, 26, "#f4e6cc", 6)
    for i in range(7):
        b += rect(660 + i * 112, 760 - i * 58, 130, 24, "#9a6a42", 6) + rect(668 + i * 112, 782 - i * 58, 16, 120 + i * 58, "#8a5a38")
    b += rect(1340, 410, 260, 26, "#9a6a42", 6)
    b += gavrila(1290, 470, .92, "stern", lh=(60, -190), rh=(30, -340), cap=True) + stepan(1070, 586, .9, "smile") + person(850, 702, .9, "#e8e0d8", "none", "calm")
    b += person(630, 840, .95, "#b8785a", "cap", "open") + person(420, 860, .62, "#6aa080", "cap", "open") + person(250, 880, .58, "#c8687a", "none", "smile") + person(110, 860, .6, "#7a8ac0", "cap", "open")
    return svg(b)


@art("35_doorway", "Gerasim stands in his doorway in his red shirt, a giant above the little people who have tumbled down the stairs", [[.55, .3], [.3, .75], [.8, .75]])
def a35():
    b = rect(0, 0, 1600, 900, "#c89a68") + "".join(path(f"M0 {i} H1600", "none", "#a87a4c", 5) for i in range(60, 700, 58))
    b += rect(630, 30, 380, 560, "#8a5a38", 10) + rect(656, 56, 328, 534, "#4a3a4a", 6) + mumu(900, 590, .62, "sit", "smile", flip=-1)
    b += gerasim(780, 590, 1.2, "red", "stern", lh=(-90, -170), rh=(90, -170))
    b += rect(560, 586, 520, 32, "#9a6a42", 8) + "".join(rect(600 + i * 10, 616 + i * 48, 440 - i * 20, 30, "#9a6a42", 8) for i in range(1, 6)) + rect(0, 840, 1600, 60, "#d8c4a0")
    b += gavrila(300, 870, .92, "open", lh=(-100, -230), rh=(100, -240), cap=True) + stepan(1260, 868, .88, "open", lh=(-90, -220), rh=(110, -200), rot=12)
    b += person(110, 880, .8, "#e8e0d8", "none", "open") + uncle(1470, 880, .8, "open")
    return svg(b)


@art("36_promise", "Gerasim strikes his own breast to promise, while Mumu stands beside him wagging her tail and Gavrila looks up doubtfully", [[.4, .35], [.55, .75], [.78, .55]])
def a36():
    b = yard()
    b += gerasim(560, 860, 1.4, "red", "sad", lh=(-110, -150), rh=(0, -250))
    b += mumu(840, 860, 1.05, "stand", "happy", tail="wag")
    b += gavrila(1200, 860, 1.15, "calm", lh=(-130, -190), rh=(60, -110), flip=1, cap=True)
    return svg(b, *DAY)


# ---------------------------------------------------------------- IX
@art("37_walk", "Gerasim in his holiday coat walks slowly out of the gate, leading Mumu on a string", [[.45, .5], [.65, .75], [.2, .35]])
def a37():
    b = yard() + rect(0, 610, 1600, 290, "#d8c4a0")
    b += gerasim(620, 860, 1.32, "coat", "sad", lh=(-90, -150), rh=(140, -170))
    b += path("M808 636 Q900 720 965 706", "none", "#8a6a44", 8) + mumu(920, 860, 1.15, "stand", "happy", tail="up")
    b += person(1420, 740, .7, "#b8785a", "cap", "sad") + person(240, 730, .65, "#6aa080", "cap", "sad")
    return svg(b, *EVE)


@art("38_soup", "In the eating house Gerasim sets a plate of soup on the floor for Mumu and watches her tenderly", [[.55, .7], [.35, .4], [.8, .3]])
def a38():
    b = room_w("#e8c090", sky="#ffe4c0", win=(120, 100))
    b += path("M1150 220 h350", "none", "#8a5a34", 18) + samovar(1230, 212, .9) + bowl(1370, 212, .9, "#c8486a", False) + bowl(1460, 212, .7, "#6a8ac0", False)
    b += stool(480, 850, 1.7) + gerasim(520, 840, 1.15, "coat", "sad", lh=(40, -190), rh=(170, -200))
    b += table(760, 850, 1.1, 380) + bowl(800, 614, .9, "#e89040", False) + rect(690, 586, 60, 28, "#c8883c", 12)
    b += mumu(1120, 860, 1.25, "stand", "smile", flip=-1) + bowl(940, 866, 1.15, "#e89040", True)
    return svg(b)


def bank(y=470, seed=4):
    """The far bank with meadows, birches and village roofs."""
    return (path(f"M0 {y} Q300 {y-80} 700 {y-30} T1600 {y-50} V{y+14} H0 Z", "#a8d078") + izba(1150, y - 40, .34) + izba(1280, y - 34, .28)
            + "".join(tree(x, y - 20, s, c, b) for x, s, c, b in ((110, .5, "#7ab868", False), (210, .42, "#8cc470", True), (560, .36, "#7ab868", False), (1450, .52, "#8cc470", True), (1010, .3, "#7ab868", False))))


def oar(x0, y0, x1, y1):
    return path(f"M{x0} {y0} L{x1} {y1}", "none", "#9a6a40", 16) + ell(x1, y1, 46, 14, "#9a6a40", f'transform="rotate({math.degrees(math.atan2(y1-y0, x1-x0)):.0f} {x1} {y1})"')


@art("39_boat", "A little boat goes up the river away from the city, and we see Gerasim's broad back as he rows", [[.45, .65], [.15, .4], [.8, .4]])
def a39():
    b = cloud(900, 130, .8) + city(470, 5, .6) + water(465, "#8ab4dc", "#6a94c8", 7)
    rider = gerasim_back(-30, -20, .72, "coat", seated=True, arms=((-150, -190), (150, -190)))
    b += boat(760, 730, 1.15, rider) + oar(620, 590, 380, 790) + oar(868, 590, 1120, 790)
    b += path("M1100 760 q140 20 330 -14 M1080 800 q170 34 400 8", "none", "#d8f0ff", 9)
    return svg(b, *EVE)


@art("40_stillboat", "Far from the city, among quiet meadows, the boat rests on the evening river; Gerasim sits with his back to us and his head bowed", [[.5, .55], [.2, .35], [.8, .4]])
def a40():
    b = circ(1180, 250, 76, "#ffb45a") + glow(1180, 250, 300, .8) + bank(470) + water(470, "#92b4dc", "#7094c6", 9, 44)
    rider = gerasim_back(0, -20, .82, "coat", bowed=True, seated=True, arms=((-90, -130), (90, -130)))
    b += boat(780, 700, 1.15, rider)
    b += path("M600 760 q180 26 360 0 M650 808 q130 20 260 0", "none", "#d8f0ff", 8, 'opacity=".8"')
    return svg(b, *DUSK)


@art("41_water", "Wide rings spread slowly over the water towards the bank, and Gerasim sits alone in the boat with his back to us", [[.3, .65], [.7, .5], [.5, .2]])
def a41():
    b = sparkles(41, 8, 60, 1540, 30, 200, kmax=11) + bank(430) + water(430, "#7e9ccc", "#6482b4", 12, 28)
    b += "".join(ell(520, 700, r, r * .24, "none", f'stroke="#e4f4ff" stroke-width="{w}" opacity="{op}"') for r, w, op in ((90, 10, .95), (200, 8, .75), (330, 7, .55), (470, 6, .35)))
    rider = gerasim_back(0, -20, .74, "coat", bowed=True, seated=True, arms=((-80, -120), (80, -120)))
    b += boat(1200, 650, .98, rider)
    return svg(b, "#6a72a8", "#f0b8a8")


@art("42_supper", "At supper Stepan rubs the back of his neck and tells the others that Gerasim has been and gone", [[.4, .45], [.75, .55], [.15, .55]])
def a42():
    b = room_w("#c8b0c8", sky="#35427a", win=(1250, 90), moon=True)
    b += stepan(620, 800, 1.25, "open", lh=(-120, -170), rh=(44, -330))
    b += companion(920, 790, 1.08, "#a8685a", "open") + uncle(1160, 790, 1.05, "open") + gavrila(350, 790, 1.1, "calm") + person(1400, 790, 1.05, "#e8e0d8", "none", "calm", skirt=True)
    b += table(820, 900, 1.35, 1100, "#f4ead8") + "".join(bowl(x, 612, .9, "#d8b070") for x in (320, 620, 940, 1180, 1380)) + candle(780, 612, 1.8)
    return svg(b)


# ---------------------------------------------------------------- X
def road(col="#e4d4b0"):
    return path("M760 520 L840 520 L1220 900 H380 Z", col) + path("M800 540 L800 590 M800 630 L800 700 M800 760 L800 860", "none", "#cdb98e", 9)


@art("43_road", "Gerasim strides along the highway with a bundle on his shoulder and a long stick, going home", [[.45, .5], [.75, .55], [.2, .25]])
def a43():
    b = circ(220, 330, 70, "#ffc07a") + glow(220, 330, 260, .8) + meadow(540, "#a0c470", "#e0bc60") + road() + tree(1420, 640, .9, "#6a9a60", True) + tree(1520, 600, .7, "#6a9a60", True)
    bundle = ell(0, 0, 84, 66, "#b8906a") + path("M-30 -54 q30 -30 60 0", "none", "#8a6444", 14) + path("M-70 -10 q70 40 140 0", "none", "#8a6444", 8)
    stick = path("M0 -190 L40 200", "none", "#8a5a34", 18)
    b += g(bundle, 440, 460, 1.3) + gerasim(650, 860, 1.28, "coat", "calm", lh=(-110, -300), rh=(130, -190), rot=5, hold=g(stick, 118, -196))
    return svg(b + tufts(15, 40, 620, 880, "#c09a3c", 0, 460, False) + tufts(16, 40, 620, 880, "#c09a3c", 1140, 1600, False), *DUSK)


@art("44_nightfields", "A warm summer night: stars over the ripening rye, and Gerasim walks on along the pale straight road towards home", [[.5, .6], [.5, .2], [.2, .7]])
def a44():
    b = sparkles(44, 70, 0, 1600, 10, 470, kmax=15) + path("M0 520 Q400 470 800 520 T1600 510 V900 H0 Z", "#5a6a74") + road("#c4bcc8")
    r = R(45)
    for x0, x1 in ((0, 520), (1080, 1600)):
        for _ in range(130):
            x, y = r.uniform(x0, x1), r.uniform(600, 900)
            b += path(f"M{x:.0f} {y:.0f} q6 -36 {r.uniform(-10,22):.0f} -70", "none", "#c8a850", 6) + ell(x + 8, y - 74, 7, 17, "#e0c468", f'transform="rotate(20 {x+8:.0f} {y-74:.0f})"')
    bundle = ell(0, 0, 70, 56, "#8a6c60") + path("M-30 -46 q30 -30 60 0", "none", "#6a4c44", 12)
    b += gerasim_back(800, 790, .82, "coat") + g(bundle, 726, 540) + path("M866 640 L900 800", "none", "#8a5a34", 14)
    return svg(b, "#1f2a58", "#8a7ab0")


@art("45_mowing", "At home in the village Gerasim mows the hay with great sweeping strokes while the other peasants look on in wonder", [[.4, .55], [.78, .55], [.15, .35]])
def a45():
    b = circ(1380, 150, 70, "#ffe48a") + glow(1380, 150, 190, .8) + cloud(500, 130) + izba(160, 520, .55) + izba(390, 500, .4) + tree(30, 540, .6, birch=True) + meadow(520)
    b += person(1220, 700, .85, "#c8786a", "cap", "open") + person(1380, 720, .9, "#6a90b0", "none", "open") + person(1100, 690, .75, "#d8a050", "scarf", "open", skirt=True)
    scythe = path("M-40 -90 L190 90", "none", "#9a6a40", 18) + path("M188 90 Q330 110 360 20 Q300 66 180 62 Z", "#aab4c8", "#6a7488", 5)
    b += gerasim(560, 850, 1.3, "red", "smile", lh=(40, -210), rh=(130, -150), hold=g(scythe, 90, -180))
    b += path("M720 800 Q940 880 1060 760", "none", "#fff", 10, 'opacity=".7"') + tufts(18, 90, 700, 890, "#5a9a40", 820, 1600) + tufts(19, 24, 840, 890, "#c8b050", 100, 760, False)
    return svg(b, *SUMMER)


@art("46_news", "Back in Moscow the lady dabs her eyes and scolds Gavrila, who shakes his head, while old Uncle Tail looks in", [[.3, .45], [.65, .45], [.88, .5]])
def a46():
    b = parlour() + armchair(420, 850, 1.5, "#c8788a")
    b += mistress(420, 840, 1.38, "cry", lh=(-150, -230), rh=(40, -250), sit=True, hold=path("M28 -266 q30 -10 44 10 l-16 32 q-24 -8 -28 -42 Z", "#fff8ee"))
    b += gavrila(1030, 850, 1.38, "sad", lh=(-40, -130), rh=(40, -128)) + uncle(1400, 840, 1.15, "calm")
    return svg(b)


@art("47_hut", "Gerasim sits quietly on the bench by his own little hut in the village as the sun goes down over the fields", [[.4, .6], [.75, .35], [.15, .75]])
def a47():
    b = circ(1250, 380, 100, "#ffb45a") + glow(1250, 380, 360, .85) + meadow(540, "#a8c470", "#8cb058") + path("M900 560 Q1200 520 1600 560 V660 Q1200 620 900 660 Z", "#e0bc60")
    b += tree(120, 620, 1.1, birch=True) + izba(520, 760, 1.6, True)
    b += rect(780, 760, 360, 34, "#a8744a", 10) + rect(806, 790, 30, 80, "#8a5a34", 6) + rect(1080, 790, 30, 80, "#8a5a34", 6)
    b += gerasim(950, 880, 1.05, "red", "calm", lh=(-60, -150), rh=(60, -150))
    return svg(b + tufts(20, 36, 800, 890, x0=0, x1=1600), *EVE)


# ---------------------------------------------------------------- covers
def cover(ru=False):
    b = circ(2420, 1180, 190, "#ffd88a") + glow(2420, 1180, 700, .8) + g(city(0, 5, .6), 0, 1780, 1.875)
    b += g(water(0, "#8ab4dc", "#6a94c8", 4, 70), 0, 1770, 1.875)
    b += path("M0 2420 Q700 2260 1500 2420 Q2300 2560 3000 2440 V3000 H0 Z", "#a8cc74") + g(tufts(5, 90, 0, 330, "#6aa84c", 0, 1600), 0, 2380, 1.875)
    b += gerasim(1220, 2860, 3.4, "red", "smile", lh=(-120, -170), rh=(120, -190))
    b += mumu(2130, 2830, 3.3, "sit", "happy", flip=-1)
    author, title, size = ("ИВАН ТУРГЕНЕВ", "МУМУ", 620) if ru else ("IVAN TURGENEV", "MUMU", 620)
    font = "Lora, 'Times New Roman', Georgia, serif"
    t = f'<text x="1500" y="330" text-anchor="middle" font-family="{font}" font-size="130" letter-spacing="30" fill="#ffe39a">{author}</text>'
    t += path("M1180 430 H1820", "none", "#ffd36b", 9)
    t += f'<text x="1500" y="1010" text-anchor="middle" font-family="{font}" font-size="{size}" font-weight="700" fill="#fff8e4" textLength="1900" lengthAdjust="spacingAndGlyphs">{title}</text>'
    return svg(b + t, "#2c3a72", "#e8a890", 3000, 3000)


FILES = {n: v[0] for n, v in REG.items()}
FILES.update({"cover": cover, "cover_ru": lambda: cover(True)})
if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for n, fn in FILES.items():
        open(f"art/{n}.svg", "w", encoding="utf-8").write(fn())
    print(len(FILES), "svg files")

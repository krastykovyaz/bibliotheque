#!/usr/bin/env python3
"""Notes from the House of the Dead, block 3 (I.3): the illustrations (people scenes here, no-people scenes in art_3h)."""
from dead_common import *
try:
    import art_3h as HK
except ImportError:
    HK = None


def b3_room(night=True, fy=640):
    b = barrack_wall("#7a6a54" if night else "#a09078", fy)
    b = b + vgrad(0, 0, W, H, "#00000000", "#00000055") if night else b
    return b


def b3_bench(x, y, w=300):
    return rect(x - w / 2, y - 60, w, 14, "#6a4a2a") + rect(x - w / 2 + 14, y - 46, 14, 46, "#4a3220") + rect(x + w / 2 - 28, y - 46, 14, 46, "#4a3220")


def b3_kitchen(day=True):
    b = barrack_wall("#9a8a70", 640) + stove(250, 640, 1.3) + window_barred(1100, 170, 230, 160, night=not day)
    b += rect(0, 640, W, 260, "#4a382a") + "".join(line(800 + (x - 800) * .5, 640, x, H, "#00000040", 3) for x in range(-400, 2100, 160))
    b += rect(560, 520, 760, 18, "#8a6a40") + rect(590, 538, 18, 110, "#4a3220") + rect(1260, 538, 18, 110, "#4a3220")
    b += tallow(900, 520, 1.1)
    return b


def gazin_staggers():
    b = b3_kitchen(True)
    b += rect(1240, 300, 300, 340, "#d8e2ee") + rect(1228, 290, 20, 360, "#3a2c22") + rect(1538, 290, 20, 360, "#3a2c22") + rect(1228, 280, 330, 20, "#3a2c22")
    b += glow(1390, 420, 360, "#ffffff", .35)
    b += convict(760, 640, 1.0, 1, coat="#8a7a5a") + convict(960, 645, 1.0, -1, hair="#5a3a22")
    b += cup(850, 520) + cup(940, 520)
    b += gazin(1180, 760, 1.35, -1, arm=[(-40, 40), (-90, 20)], arm2=[(60, 50), (90, 90)], tilt=-8)
    return b


def old_believer():
    b = barrack_wall("#6a5a46", 640) + rect(0, 640, W, 260, "#3a2c22")
    b += plank_bed(1100, 700, 700) + window_barred(200, 160, 200, 140, night=True)
    b += glow(800, 420, 620, "#ffc873", .45)
    b += rect(560, 560, 380, 16, "#8a6a3c") + rect(580, 576, 16, 124, "#5a3e22") + rect(900, 576, 16, 124, "#5a3e22")
    b += rect(640, 520, 130, 40, "#4a2a20", 4) + rect(646, 526, 118, 28, "#e8d8a8") + path("M640 520 L705 500 L770 520", "none", "#4a2a20", 6)
    b += tallow(850, 560, 1.3)
    b += convict(540, 700, 1.0, 1, sit=True, seat="#5a3e22", hair="#a8a8a0", beard=("#b8b8b0", 42), coat="#7a7068",
                 arm=[(70, 50), (120, 40)], arm2=[(50, 60), (110, 45)], tilt=6, chained=False)
    b += irons(540, 700)
    b += path("M1340 300 L1380 250 L1420 300 M1360 300 L1360 380", "none", "#c8a060", 6) + line(1360, 250, 1360, 440, "#a07840", 4)
    return b


def dressed_up():
    b = barrack_wall("#8a7a62", 640) + rect(0, 640, W, 260, "#3a2c22") + plank_bed(250, 560, 520) + plank_bed(1380, 560, 520)
    b += glow(800, 300, 700, "#ffc873", .35) + tallow(800, 220, 1.2)
    b += convict(560, 780, 1.05, 1, coat="#a8483a", trousers="#2a2a34", shirt="#d8503a", hair="#d0b070", style="short", chained=True, arm=[(30, 40), (60, 20)], arm2=[(-30, 50), (-20, 90)], wide=1.1)
    b += rect(520, 560, 80, 12, "#e8c040") + convict(1020, 760, 1.0, -1, hair="#5a3a22", moust="#5a3a22") + convict(1180, 740, .95, -1, hair="#241a14")
    b += convict(300, 740, .9, 1, sit=True, seat="#5a3e22", chained=False) + irons(300, 740, .9)
    return b


def b3_snowyard(sky="#9aa8bc"):
    b = sky_winter("#8a98b0", "#c9d0dc", "#ece4d6", 560) + snow_ground(600, 4)
    return b


def guts_carrier():
    b = sky_winter("#9aa6b8", "#cdd2dc", "#e8e0d2", 560) + snow_ground(560, 6, ("#d8e0ea", "#b8c4d4"))
    b += palisade(900, 1600, 600, 240) + ell(1200, 610, 300, 18, "#c0ccdc")
    for i, x in enumerate(range(200, 700, 60)):
        b += rect(x, 470 + (i % 2) * 6, 56, 150, "#6a4a30", 6) + ell(x + 28, 470 + (i % 2) * 6, 28, 8, "#8a6a48")
    for i, x in enumerate(range(230, 650, 60)):
        b += rect(x, 340 + (i % 2) * 6, 56, 130, "#7a5a3a", 6) + ell(x + 28, 340 + (i % 2) * 6, 28, 8, "#9a7a58")
    b += rect(150, 600, 640, 20, "#3a2a20") + ell(480, 625, 340, 18, "#9fb0c8", op(.5))
    b += soldier(1380, 560, .55, -1)
    b += convict(930, 880, 1.45, 1, coat="#8a7a68", chained=True, arm=[(20, 70), (60, 120)], arm2=[(40, 50), (70, 100)], tilt=8)
    b += path("M880 640 Q930 700 990 650 Q960 720 900 725", "none", "#d8b890", 14) + path("M910 700 Q950 740 1000 700", "none", "#c8a070", 12)
    b += snowfall(3, 50, .5)
    return b


def watering_vodka():
    b = barrack_wall("#6a5a48", 640) + rect(0, 640, W, 260, "#32261e") + glow(800, 470, 600, "#ffc873", .5)
    b += plank_bed(1280, 700, 520)
    b += rect(560, 620, 480, 18, "#7a5a34") + rect(580, 638, 18, 80, "#4a3220") + rect(1000, 638, 18, 80, "#4a3220")
    b += path("M640 620 L680 520 L760 520 L800 620 Z", "#6a4a2a") + ell(720, 520, 40, 9, "#2a1a10") + ell(720, 523, 34, 6, "#8aa8c0", op(.6))
    b += rect(880, 500, 34, 120, "#3a5a40", 6) + rect(890, 468, 14, 38, "#3a5a40") + rect(870, 560, 54, 40, "#e8e0c8", 2)
    b += tallow(990, 610, 1.1)
    b += convict(470, 780, 1.1, 1, coat="#6a5a50", hair="#3a2a1a", moust="#3a2a1a", wide=1.2, arm=[(60, 40), (100, 70)], arm2=[(70, 50), (110, 60)], tilt=5)
    b += convict(1180, 780, 1.0, -1, hair="#6a4a2a", beard=("#6a4a2a", 30), arm=[(10, 70), (20, 110)], arm2=[(-40, 70), (-40, 100)])
    return b


def revel():
    b = barrack_wall("#7a6a52", 620) + rect(0, 620, W, 280, "#3a2a20") + glow(800, 360, 800, "#ffc873", .55)
    b += plank_bed(200, 520, 440) + plank_bed(1420, 520, 440)
    b += tallow(500, 330, 1.2) + tallow(1100, 330, 1.2)
    b += convict(520, 780, 1.0, 1, sit=True, seat="#5a3e22", hair="#3a2a1a", beard=("#2a1a10", 26), chained=False) + irons(520, 780)
    b += convict(1100, 800, 1.0, -1, hair="#b0602a", moust="#b0602a", arm=[(40, 20), (60, -40)], arm2=[(-10, 70), (0, 110)], tilt=-6)
    b += convict(800, 860, 1.25, 1, coat="#a8483a", shirt="#e0c060", hair="#d0b070", arm=[(70, -10), (110, -80)], arm2=[(-70, -20), (-100, -90)], tilt=8)
    # the little Pole with the fiddle
    b += pole(1320, 760, .85, -1, arm=[(-60, 30), (-90, 0)], arm2=[(-30, 60), (-120, 20)]) + path("M1240 560 q30 -30 56 -2 q-6 40 -28 36 q-26 -4 -28 -34 Z", "#8a4a22") + line(1236, 556, 1290, 520, "#2a1a10", 4)
    b += circ(660, 520, 8, "#d8d0c0") + rect(640, 520, 30, 60, "#3a5a40", 4)
    return b


def b3_close_face_bg(night=False):
    return barrack_wall("#8a7a62", 640) + rect(0, 640, W, 260, "#3a2c22")


def sirotkin_portrait():
    b = b3_snowyard()
    b += palisade(0, 1600, 560, 250, seed=5) + snow_ground(560, 8)
    b += house(1300, 580, 1.4, "#9a8a70", "#4a3a2c")
    b += snowfall(9, 40, .5)
    b += sirotkin(680, 860, 1.9, 1, coat="#8a7a68", hair="#d8c070", arm=[(10, 60), (20, 110)], arm2=[(-10, 60), (-6, 108)], tilt=4)
    b += goryanchikov(1150, 800, 1.55, -1, arm=[(-10, 70), (-20, 110)], arm2=[(-5, 62), (0, 100)])
    return b


def sirotkin_confession():
    b = barrack_wall("#7a6a54", 640) + rect(0, 640, W, 260, "#3a2c22") + plank_bed(800, 560, 1000)
    b += glow(800, 400, 700, "#ffc873", .4) + tallow(800, 440, 1.1)
    b += sirotkin(540, 800, 1.7, 1, sit=True, seat="#5a3e22", coat="#8a7a68", hair="#d8c070", chained=False, tilt=-8, arm=[(30, 80), (60, 120)], arm2=[(30, 80), (70, 118)]) + irons(540, 800, 1.7)
    b += goryanchikov(1080, 820, 1.55, -1, arm=[(-20, 70), (-40, 100)], arm2=[(-5, 62), (0, 110)], tilt=3)
    return b


def gazin_portrait():
    b = b3_snowyard() + palisade(0, 1600, 580, 260, seed=7) + snow_ground(580, 9)
    b += snowfall(11, 60, .6)
    for x, f in ((300, 1), (520, -1), (1280, -1), (1450, -1)):
        b += convict(x, 800, 1.0, f, chained=True, hair="#3a2a1a") if x != 520 else akim(x, 800, 1.0, f)
    b += gazin(860, 880, 1.6, -1, arm=[(-50, 60), (-60, 60)], arm2=[(60, 60), (80, 110)], tilt=-5)
    return b


def gazin_in_kitchen():
    b = b3_kitchen(True)
    b += convict(640, 650, 1.0, 1, sit=True, seat="#5a3e22", chained=False) + convict(980, 650, 1.0, -1, sit=True, seat="#5a3e22", chained=False, hair="#6a4a2a") + goryanchikov(1260, 800, 1.2, -1, sit=False)
    b += cup(700, 520) + cup(1000, 520) + samovar(780, 520, .9)
    b += gazin(420, 880, 1.6, 1, arm=[(30, 60), (60, 100)], arm2=[(-20, 70), (-30, 110)])
    b += pole(190, 850, .8, 1, arm=[(30, 40), (70, 20)], arm2=[(40, 50), (90, 10)], tilt=-4) + line(170, 470, 270, 430, "#2a1a10", 4)
    return b


def gazin_tray():
    b = b3_kitchen(True)
    b += rect(520, 640, 560, 110, "#6a4a2a", 10) + rect(540, 650, 520, 70, "#3a2a1c") + "".join(rect(560 + i * 60, 625, 50, 24, "#4a3020", 6) for i in range(8))
    b += goryanchikov(1200, 820, 1.35, -1, sit=False, arm=[(-10, 70), (-10, 110)], arm2=[(-5, 62), (0, 100)])
    b += pole(1400, 820, 1.0, -1)
    b += gazin(330, 880, 1.5, 1, arm=[(70, 30), (120, 70)], arm2=[(60, 20), (110, 60)], tilt=10)
    b += rect(1500, 280, 4, 4, "none")
    return b


SCENES_3 = [
    ("I.3", 1, "301_gazin_staggers", gazin_staggers),
    ("I.3", 3, "302_money_box", HK.money_box if HK else None),
    ("I.3", 4, "303_old_believer", old_believer),
    ("I.3", 5, "304_dressed_up", dressed_up),
    ("I.3", 6, "305_hiding_place", HK.hiding_place if HK else None),
    ("I.3", 7, "306_guts_carrier", guts_carrier),
    ("I.3", 8, "307_watering_vodka", watering_vodka),
    ("I.3", 9, "308_revel", revel),
    ("I.3", 10, "309_sirotkin_portrait", sirotkin_portrait),
    ("I.3", 12, "310_sirotkin_confession", sirotkin_confession),
    ("I.3", 18, "311_gazin_portrait", gazin_portrait),
    ("I.3", 19, "312_gazin_in_kitchen", gazin_in_kitchen),
    ("I.3", 23, "313_gazin_tray", gazin_tray),
    ("I.3", 25, "314_tray_on_floor", HK.tray_on_floor if HK else None),
    ("I.3", 28, "315_palisade_dusk", HK.palisade_dusk if HK else None),
]
PART_ART_3 = {"I.3": "311_gazin_portrait"}
FIGURES_3 = [
    {"part": "I.3", "after": 4, "art": "303_old_believer", "caption": "The old Old Believer who kept the convicts' money", "caption_ru": "Старик-раскольник, хранивший деньги арестантов"},
    {"part": "I.3", "after": 8, "art": "307_watering_vodka", "caption": "The vodka-seller waters his wares", "caption_ru": "Целовальник разбавляет вино водой"},
    {"part": "I.3", "after": 11, "art": "310_sirotkin_confession", "caption": "Sirotkin: 'It had got very hard for me'", "caption_ru": "Сироткин: «Уж очень мне тяжело стало»"},
    {"part": "I.3", "after": 23, "art": "313_gazin_tray", "caption": "Gazin in the kitchen", "caption_ru": "Газин на кухне"},
]

#!/usr/bin/env python3
"""Block 8 (chapter I.10, the Christmas holiday): people scenes; no-people scenes are in art_8h.py."""
from dead_common import *
try:
    import art_8h as H
except ImportError:
    H = None

SHEEP, SHEEP2 = "#a8895c", "#8a6e46"


def b8_goose(x, y, s=1.0, flip=1):
    return g(ell(0, -20, 34, 20, "#efe9dc") + path("M24 -30 C46 -52 40 -70 52 -74", "none", "#efe9dc", 10) + ell(56, -74, 9, 6, "#efe9dc") + path("M62 -73 l14 4 l-14 3 Z", "#d08a30") + circ(55, -76, 2, INK), x, y, s, flip)


def b8_pig(x, y, s=1.0, flip=1):
    return g(ell(0, -22, 62, 30, "#b8602c") + ell(-8, -34, 44, 14, "#d88a44", op(.6)) + ell(60, -26, 26, 22, "#a8501e") + circ(70, -34, 3, INK) + path("M52 -44 l6 -14 l8 12 Z", "#a8501e")
             + "".join(rect(a, -6, 10, 14, "#8a4018") for a in (-44, -20, 22, 40)), x, y, s, flip)


def b8_sheep(x, y, s=1.0, flip=1, **k):
    """convict with a sheepskin coat"""
    return convict(x, y, s, flip, **{**dict(coat=SHEEP), **k})


def b8_indoors(night=True, fy=620):
    b = barrack_wall("#7d6d56", fy) + vgrad(0, 120, W, fy - 120, "#00000000", "#00000050")
    b += window_barred(90, 190, 190, 130, night) + window_barred(1320, 190, 190, 130, night)
    b += plank_bed(520, 700, 700) + plank_bed(1180, 700, 640)
    return b


# 801 ------------------------------------------------------------
def provisions_at_gate():
    b = sky_winter("#7a86a4", "#c2b8b4", "#e8c8a0", 520) + glow(1200, 470, 420, "#ffb870", .5)
    b += snow_ground(560, 5, ("#d7dfeb", "#b9c4d6")) + palisade(-20, 1640, 580, 280, "#4a3a2c", 4)
    b += gate(800, 640, 1.15)
    b += b8_sheep(300, 800, 1.1, 1, arm=[(18, 62), (40, 100)], arm2=[(10, 60), (20, 108)])
    b += man(560, 830, 1.15, -1, coat="#5a5a52", trousers="#3a3c36", hair="#9a9a92", style="short", beard=("#9a9a92", 40),
             arm=[(20, 66), (40, 40)], arm2=[(16, 70), (36, 52)]) + b8_goose(590, 640, 1.0, -1) + b8_goose(620, 700, .9, -1)
    b += man(1010, 850, 1.2, 1, coat="#5a5a52", trousers="#3a3c36", hair="#8a8a82", style="short", moust="#8a8a82",
             arm=[(20, 66), (60, 90)], arm2=[(10, 70), (44, 96)]) + rect(1030, 742, 150, 12, "#6a4a2a") + rect(1020, 752, 170, 8, "#3a2a1c") + b8_pig(1110, 742, .9, 1)
    b += convict(1250, 780, 1.0, -1, coat=SHEEP, arm=[(12, 60), (30, 100)]) + convict(1400, 800, 1.05, -1, coat=SHEEP2, hair="#6a4a2a")
    b += b8_sheep(1340, 700, .85, -1)
    b += snowfall(8, 90, .6)
    return b


# 803 ------------------------------------------------------------
def akim_prepares():
    b = b8_indoors(True) + stove(1400, 640, 1.2)
    # icon on the wall with a candle
    b += rect(760, 200, 90, 120, "#3a2a1c", 4) + rect(770, 210, 70, 100, "#b8902c", 3) + circ(805, 245, 20, "#e8c8a0") + rect(782, 270, 46, 36, "#7a2a2a")
    b += tallow(805, 380, 1.6) + rect(740, 380, 130, 12, "#5a3e22")
    b += glow(805, 300, 360, "#ffc873", .35)
    b += plank_bed(800, 800, 900)
    # Akim standing neatly before the icon, hands folded
    b += akim(620, 790, 1.2, 1, arm=[(10, 60), (30, 40)], arm2=[(6, 56), (24, 38)], tilt=0)
    # folded clothes and a mug laid out
    b += rect(980, 690, 120, 24, "#c8c0b0", 3) + rect(1000, 716, 90, 18, "#8a7a62", 3) + rect(1130, 700, 36, 36, "#9a9a9e", 4)
    b += tallow(430, 700, .9) + glow(805, 600, 500, "#ffc873", .15)
    return b


# 804 ------------------------------------------------------------
def dawn_kitchen_run():
    b = sky_winter("#1a2238", "#33405e", "#6a7094", 560) + "".join(circ(x, y, 2, "#fff", op(.7)) for x, y in ((200, 80), (480, 140), (900, 60), (1250, 120), (1450, 70)))
    b += snow_ground(520, 7, ("#8a98b8", "#6a7898"))
    # kitchen building with glowing windows
    b += rect(980, 250, 620, 300, "#3a2c24") + path("M960 260 L1280 160 L1620 260 Z", "#d8dce8") + rect(980, 235, 620, 26, "#e4e8f0")
    for x in (1030, 1200, 1370):
        b += glow(x + 40, 400, 150, "#ffa040", .6) + rect(x, 350, 80, 90, "#ffb04a") + rect(x + 36, 350, 8, 90, "#3a2c24") + rect(x, 390, 80, 7, "#3a2c24")
    b += rect(1450, 380, 70, 170, "#2a1e18") + glow(1450, 560, 200, "#ffa040", .35)
    b += path("M1100 160 q-20 -60 20 -110 q30 -40 70 -60", "none", "#8a90a8", 24, op(.4))
    b += palisade(-20, 960, 520, 230, "#2a2420", 3) + palisade(-20, 960, 520, 230, "#2a2420", 3)
    r = R(9)
    xs = [(260, 760, 1.15, 1), (520, 800, 1.0, 1), (700, 840, 1.25, 1), (850, 770, 1.0, 1), (380, 880, 1.3, 1), (1020, 850, 1.3, 1), (1190, 790, 1.1, -1)]
    for i, (x, y, s, f) in enumerate(xs):
        c = SHEEP if i % 2 == 0 else SHEEP2
        b += convict(x, y, s, f, coat=c, hair=r.choice(["#2a1e16", "#5a3a22", "#b89a6a"]), arm=[(14, 60), (26, 90)], arm2=[(14, 66), (40, 96)])
    b += akim(940, 830, 1.2, 1, coat=SHEEP, arm=[(14, 60), (24, 84)])
    b += snowfall(4, 50, .5)
    return b


# 805 ------------------------------------------------------------
def young_convict_greets():
    b = sky_winter("#9aa8c4", "#d4d8e2", "#f0e6d4", 520) + snow_ground(500, 11)
    b += rect(520, 150, 1200, 340, "#8a7a62") + path("M500 160 L900 70 L1700 160 Z", "#e4e8f0") + rect(540, 340, 90, 80, "#ffc070") + rect(760, 340, 90, 80, "#ffc070") + rect(1000, 330, 120, 160, "#2a1e18")
    b += glow(1060, 480, 260, "#ffa040", .35) + palisade(-20, 560, 500, 240, "#4a3a2c", 6)
    b += snowfall(3, 70, .6)
    # narrator left, young convict right with round face and big smile
    b += goryanchikov(560, 860, 1.5, 1, coat=SHEEP2, arm=[(10, 64), (20, 106)])
    b += convict(1030, 860, 1.5, -1, coat=SHEEP, hair="#6a4a2a", wide=.95, arm=[(-4, 70), (-20, 40)], arm2=[(8, 66), (20, 40)])
    # extra: an extra convict hurrying in background
    b += convict(1400, 600, .75, -1, coat=SHEEP, hair="#3a2a1a")
    return b


# 807 ------------------------------------------------------------
def holiday_dinner():
    b = b8_indoors(True)
    b += glow(800, 400, 600, "#ffc873", .3) + stove(180, 640, 1.2)
    # long table
    b += rect(260, 560, 1100, 26, "#8a6a3c") + rect(300, 586, 18, 160, "#4a3220") + rect(1300, 586, 18, 160, "#4a3220") + rect(260, 580, 1100, 8, "#00000040")
    b += b8_pig(760, 560, 1.2, 1) + plate(520, 560, "#c89048", .8) + plate(1050, 560, "#c8a050", .8) + cup(960, 556, .8) + cup(620, 556, .8)
    b += tallow(380, 560, 1.0) + tallow(1230, 560, 1.0)
    # diners behind the table
    cols = [("#2a1e16", None), ("#b0602a", "#b0602a"), ("#0e0c0c", "#0e0c0c"), ("#5a3a22", None)]
    for i, (hr, m) in enumerate(cols):
        b += convict(420 + i * 250, 600, 1.1, 1 if i % 2 == 0 else -1, hair=hr, moust=m, chained=False, sit=False,
                     arm=[(14, 60), (40, 70)], arm2=[(10, 62), (30, 80)]) if False else ""
    b += convict(420, 560, 1.15, 1, hair="#b0602a", moust="#b0602a", chained=False, arm=[(20, 70), (60, 76)])
    b += akim(640, 560, 1.15, 1, chained=False, arm=[(20, 70), (70, 88)])
    b += convict(940, 560, 1.2, -1, hair="#0e0c0c", moust="#0e0c0c", chained=False, wide=1.3, arm=[(20, 60), (40, 30)])
    b += convict(1160, 560, 1.15, -1, hair="#6a4a2a", chained=False, arm=[(20, 70), (50, 80)])
    # standing: small pole with fiddle, drunk dancing convict with balalaika
    b += pole(1360, 800, 1.35, -1, hair="#2a1e16", arm=[(26, 40), (60, 8)], arm2=[(-10, 50), (-40, 20)])
    b += line(1310, 640, 1390, 560, "#7a4a22", 10) + line(1300, 560, 1400, 600, "#d8d0c0", 3)
    b += baklushin(200, 820, 1.4, 1, arm=[(20, 70), (70, 60)], arm2=[(20, 40), (80, 20)])
    b += ell(260, 700, 24, 30, "#c8903c") + line(260, 700, 340, 640, "#7a4a22", 8)
    return b


# 808 ------------------------------------------------------------
def songs_chorus():
    b = b8_indoors(True) + glow(800, 500, 500, "#ffc873", .3) + stove(1420, 640, 1.2)
    b += tallow(800, 560, 1.4) + rect(740, 560, 120, 90, "#5a3e22") + ell(800, 560, 60, 10, "#6a4a2a")
    b += plank_bed(300, 760, 600) + plank_bed(1260, 760, 520)
    # ring around the candle
    b += convict(480, 840, 1.35, 1, hair="#0e0c0c", chained=True, arm=[(18, 66), (46, 60)], arm2=[(10, 70), (30, 76)])
    b += baklushin(640, 880, 1.35, 1, arm=[(20, 70), (70, 60)], arm2=[(40, 40), (90, 10)])
    b += ell(740, 750, 26, 32, "#c8903c") + line(740, 750, 830, 690, "#7a4a22", 8)
    b += orlov(1000, 880, 1.35, -1, arm=[(20, 70), (40, 60)])
    b += skuratov(1190, 840, 1.3, -1, arm=[(20, 60), (50, 30)])
    b += sirotkin(900, 800, 1.1, -1, arm=[(14, 60), (26, 90)])
    # far listeners on bed
    b += convict(300, 785, .95, 1, chained=False, sit=True, hair="#5a3a22") + convict(1330, 785, .95, -1, chained=False, sit=True, hair="#2a1e16")
    return b


# 809 ------------------------------------------------------------
def lone_singer_porch():
    b = vgrad(0, 0, W, 560, "#1c2848", "#3a4a76", "#d89a60") + "".join(circ(x, y, 2, "#fff", op(.6)) for x, y in ((300, 60), (700, 110), (1100, 50), (1400, 130)))
    b += snow_ground(560, 3, ("#aab4cc", "#8a96b4"))
    b += rect(260, 180, 1340, 390, "#5a4a3a") + path("M220 190 L700 70 L1640 190 Z", "#dfe5f0")
    b += rect(1040, 280, 160, 290, "#2a1e18") + glow(1120, 470, 240, "#ffa040", .55) + rect(1050, 290, 140, 270, "#ffb04a", 0, op(.45))
    b += rect(360, 300, 110, 90, "#ffc070") + rect(560, 300, 110, 90, "#ffc070") + rect(766, 300, 110, 90, "#ffc070")
    for x in (360, 560, 766):
        b += glow(x + 55, 345, 120, "#ffa040", .35)
    # porch steps
    b += rect(960, 600, 250, 150, "#6a4a2a") + rect(950, 592, 270, 16, "#8a6a3a") + rect(960, 740, 250, 10, "#00000040")
    b += convict(1090, 745, 1.5, 1, sit=True, coat=SHEEP2, hair="#3a2a1a", chained=False, tilt=-6, arm=[(26, 70), (56, 24)])
    b += snow_ground(700, 5, ("#aab4cc", "#8a96b4")) if False else ""
    b += palisade(-20, 260, 560, 220, "#2a2420", 5) + snowfall(5, 60, .5)
    return b


# 811 ------------------------------------------------------------
def stepka_and_vodka_seller():
    b = b8_indoors(True) + glow(800, 420, 500, "#ffc873", .3) + stove(1430, 640, 1.2)
    b += rect(560, 500, 480, 200, "#6a4a2a") + rect(560, 500, 480, 16, "#8a6a3c")
    b += cup(700, 500, 1.0) + rect(880, 440, 60, 60, "#2a4a3a", 6) + rect(896, 410, 28, 34, "#2a4a3a", 4) + rect(980, 450, 30, 50, "#cfe0e0", 6)
    b += tallow(640, 500, .9) + glow(800, 500, 300, "#ffc873", .2)
    b += convict(780, 720, 1.4, -1, chained=False, hair="#2a1e16", moust="#2a1e16", apron=True, wide=1.1, arm=[(20, 60), (50, 30)], arm2=[(-10, 30), (-50, 0)])
    # the effusive friend holds a cup, bowing; Stepka turned away
    b += convict(330, 860, 1.5, 1, hair="#b0602a", tilt=8, arm=[(20, 60), (60, 20)], arm2=[(10, 60), (36, 40)]) + cup(440, 590, .9)
    b += convict(1230, 860, 1.5, -1, hair="#0e0c0c", moust="#0e0c0c", wide=1.2, tilt=-4, arm=[(-10, 60), (-30, 30)], arm2=[(6, 60), (24, 90)])
    b += convict(120, 760, 1.0, 1, hair="#5a3a22", chained=False)
    b += convict(1480, 790, 1.05, -1, hair="#6a4a2a", chained=False)
    return b


# 812 ------------------------------------------------------------
def friends_plank_beds():
    b = b8_indoors(True) + glow(800, 500, 600, "#ffc873", .25) + plank_bed(560, 700, 760)
    b += rect(1000, 290, 20, 20, "#000", 0, op(0))
    # fat ex-sergeant, red, tall, big
    b += convict(450, 780, 1.5, 1, sit=True, seat=None, hair="#c04a3a", wide=1.6, chained=False, arm=[(40, 20), (90, 0)], arm2=[(30, 50), (80, -10)], tilt=0)
    b += convict(760, 755, 1.25, -1, sit=True, hair="#3a2a1a", wide=.7, chained=False, tilt=-12, arm=[(10, 60), (30, 90)])
    # the clerk lying under the plank-beds: dark gap and boots
    b += rect(1020, 640, 440, 70, "#140e0c") + rect(1010, 628, 460, 16, "#8a6a3c") + ell(1190, 690, 52, 18, "#77716a") + ell(1300, 696, 60, 16, "#5a5650") + ell(1400, 696, 22, 10, INK)
    b += convict(1330, 860, 1.5, -1, hair="#3a2a1a", tilt=0, chained=False, arm=[(16, 60), (30, 100)]) if False else ""
    b += convict(1000, 850, 1.25, -1, hair="#3a2a1a", wide=1.0, arm=[(16, 60), (30, 100)]) + convict(1480, 800, 1.1, -1, hair="#6a4a2a", chained=False)
    b += tallow(1180, 600, .8)
    return b


# 813 ------------------------------------------------------------
def varlamov_balalaika():
    b = b8_indoors(True) + stove(260, 640, 1.4) + glow(400, 560, 420, "#ff9a3a", .3) + plank_bed(520, 760, 700)
    b += goryanchikov(500, 830, 1.4, 1, sit=True, coat=CONV, chained=False, arm=[(10, 66), (36, 100)])
    b += convict(1000, 880, 1.6, -1, hair="#2a1e16", wide=1.15, tilt=-10, coat="#7a6a54", arm=[(-30, 40), (-80, 40)], arm2=[(-10, 60), (-40, 80)], chained=True)
    b += ell(910, 820, 36, 46, "#c8903c") + line(910, 820, 800, 740, "#7a4a22", 10) + circ(912, 824, 10, "#2a1a10")
    b += convict(1300, 880, .95, -1, hair="#1a1612", wide=1.0, tilt=-6, arm=[(10, 70), (30, 40)])
    b += convict(1460, 800, 1.0, -1, hair="#5a3a22", chained=False)
    b += tallow(760, 530, .9)
    return b


# 814 ------------------------------------------------------------
def bulkin_cries_he_lies():
    b = b8_indoors(True) + glow(800, 480, 600, "#ffc873", .25) + plank_bed(420, 770, 700)
    b += convict(1000, 880, 1.6, -1, hair="#2a1e16", wide=1.15, tilt=-6, coat="#7a6a54", arm=[(-30, 50), (-60, 20)], arm2=[(-10, 70), (-30, 56)])
    b += convict(420, 700, 1.0, 1, sit=True, hair="#1a1612", wide=.55, tilt=6, chained=False, arm=[(40, 20), (100, 60)]) if False else ""
    # Bulkin: small, big head, pounding
    b += convict(520, 830, .78, 1, hair="#1a1612", wide=.75, tilt=12, arm=[(30, 40), (70, 80)], arm2=[(30, 30), (66, -20)], chained=True)
    b += circ(520, 560, 0, "#000")
    # roaring crowd
    b += convict(1330, 830, 1.35, -1, hair="#b0602a", moust="#b0602a", tilt=-12, arm=[(10, 40), (20, 10)]) + orlov(1480, 790, 1.2, -1, tilt=10)
    b += convict(260, 800, 1.2, 1, hair="#0e0c0c", moust="#0e0c0c", tilt=-10) + goryanchikov(720, 830, 1.3, -1, sit=True, chained=False, arm=[(10, 66), (30, 90)])
    b += tallow(740, 560, .8) + tallow(1180, 520, .7)
    return b


SCENES_8 = [
    ("I.10", 1, "801_provisions_at_gate", provisions_at_gate),
    ("I.10", 2, "802_barrack_eve_waiting", H.barrack_eve_waiting if H else None),
    ("I.10", 3, "803_akim_prepares", akim_prepares),
    ("I.10", 4, "804_dawn_kitchen_run", dawn_kitchen_run),
    ("I.10", 5, "805_young_convict_greets", young_convict_greets),
    ("I.10", 9, "806_gifts_of_kalachi", H.gifts_of_kalachi if H else None),
    ("I.10", 10, "807_holiday_dinner", holiday_dinner),
    ("I.10", 11, "808_songs_chorus", songs_chorus),
    ("I.10", 22, "809_lone_singer_porch", lone_singer_porch),
    ("I.10", 23, "810_twilight_yard", H.twilight_yard if H else None),
    ("I.10", 24, "811_stepka_and_vodka_seller", stepka_and_vodka_seller),
    ("I.10", 42, "812_friends_plank_beds", friends_plank_beds),
    ("I.10", 48, "813_varlamov_balalaika", varlamov_balalaika),
    ("I.10", 59, "814_bulkin_cries_he_lies", bulkin_cries_he_lies),
    ("I.10", 82, "815_night_after_feast", H.night_after_feast if H else None),
]

PART_ART_8 = {"I.10": "807_holiday_dinner"}

FIGURES_8 = [
    {"part": "I.10", "after": 4, "art": "804_dawn_kitchen_run", "caption": "Christmas morning: before daylight the convicts hurry to the kitchens", "caption_ru": "Рождественское утро: еще до свету арестанты спешат на кухню"},
    {"part": "I.10", "after": 22, "art": "809_lone_singer_porch", "caption": "A lone singer on the barrack porch in the twilight", "caption_ru": "Одинокий певец на крыльце казармы в сумерках"},
    {"part": "I.10", "after": 52, "art": "813_varlamov_balalaika", "caption": "Varlamov with his balalaika", "caption_ru": "Варламов с балалайкой"},
]

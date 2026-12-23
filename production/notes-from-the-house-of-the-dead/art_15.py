#!/usr/bin/env python3
"""Notes from the House of the Dead, block 15 (II.7): the convicts' complaint about the food. People scenes by hand; no-people scenes in art_15h (Haiku)."""
from dead_common import *

try:
    import art_15h as H
except ImportError:
    H = None

DUST, DUST2 = "#d9bf8c", "#c4a56e"


# ---------------------------------------------------------------- helpers
def b15_yard(sun=True, sky=("#9fc0dc", "#dbe6ee", "#f4ecd2"), seed=4):
    b = vgrad(0, 0, W, 520, *sky) + rect(0, 520, W, 380, DUST) + ell(800, 700, 900, 160, DUST2, op(.5))
    if sun:
        b += glow(1250, 120, 260, "#fff6d0", .7)
    r = R(seed)
    b += "".join(ell(r.uniform(0, W), r.uniform(600, 890), r.uniform(30, 90), r.uniform(4, 9), "#a8885a", op(.35)) for _ in range(16))
    return b


def b15_barrack_outside(x, y, w=620, h=250, flip=1):
    b = rect(x, y - h, w, h, "#b9a47c") + path(f"M{x-20} {y-h} L{x+w/2} {y-h-70} L{x+w+20} {y-h} Z", "#5a4632")
    b += rect(x, y - 24, w, 24, "#6a553c")
    for i in range(3):
        b += window_barred(x + 50 + i * 190, y - h + 70, 110, 80)
    b += rect(x + w - 90, y - 150, 60, 150, "#2a2018")
    return b


def b15_pal_back(y=560, h=230):
    return palisade(0, W, y, h, "#5a4632", 3) + rect(0, y, W, 14, "#00000030")


def b15_interior(night=False):
    b = barrack_wall("#a89478", 640)
    b += rect(0, 0, W, 0, "#000")
    return b


def b15_bowl(x, y, s=1.0):
    return g(ell(0, 0, 44, 12, "#2a2420") + path("M-44 -2 C-40 20 40 20 44 -2 Z", "#8a8a90") + ell(0, -2, 44, 10, "#8a8a90") + ell(0, -2, 36, 7, "#9aa070"), x, y, s)


def b15_cap(x, y, s=1.0):
    return g(ell(0, 0, 26, 9, "#4a4036") + path("M-24 0 C-20 -22 20 -22 24 0 Z", "#5a4e42"), x, y, s)


def b15_table_plain(x, y, w, s=1.0):
    return rect(x - w / 2, y, w, 16, "#7a5c38", 3) + rect(x - w / 2 + 14, y + 16, 14, 90 * s, "#4a3622") + rect(x + w / 2 - 28, y + 16, 14, 90 * s, "#4a3622")


# ---------------------------------------------------------------- 1502
def grown_used_barrack():
    b = barrack_wall("#a89478", 660)
    b += window_barred(1180, 150, 170, 120) + glow(1265, 210, 260, "#fff0c0", .35)
    b += plank_bed(330, 700, 640) + plank_bed(1250, 720, 560, 1, -1)
    b += tallow(800, 420, 1.1)
    b += g(rect(-12, -420, 24, 420, "#4a3622"), 780, 660)   # a post
    # convicts of the barrack, various
    b += orlov(150, 620, .95, 1, sit=False) if False else ""
    b += sirotkin(640, 720, .95, -1)
    b += akim(960, 705, 1.0, 1, sit=True, seat="#6a5030") if False else akim(990, 705, 1.0, -1)
    b += isai(1430, 690, .95, -1)
    b += skuratov(120, 690, 1.0, 1)
    b += baklushin(1130, 715, 1.0, -1)
    # narrator sits on the bed, looking at them
    b += goryanchikov(430, 728, 1.0, 1, sit=True, arm=[(20, 70), (50, 90)])
    b += rect(250, 600, 360, 16, "#8a6a3c") if False else ""
    b += glow(800, 360, 520, "#ffcc66", .22)
    return b


# ---------------------------------------------------------------- 1504
def newcomer_at_home():
    b = barrack_wall("#a89478", 650)
    b += rect(0, 150, W, 0, "#000") + tallow(360, 400, 1.1) + tallow(1240, 410, 1.1)
    b += plank_bed(380, 700, 700) + plank_bed(1220, 700, 600, 1, -1)
    b += window_barred(700, 150, 190, 130) + glow(795, 215, 200, "#e8f0ff", .3)
    b += gazin(180, 690, 1.0, 1) if False else ""
    b += baklushin(260, 700, 1.0, 1, arm=[(30, 60), (70, 40)])
    b += skuratov(1020, 700, 1.0, -1)
    b += sirotkin(1400, 700, .95, -1)
    # the newcomer in the middle, new dark jacket, laughing, hand raised, chains new
    b += convict(780, 740, 1.15, 1, coat="#8a8a82", hair="#3a2a1a", arm=[(40, 20), (70, -10)])
    b += petrov(580, 730, 1.05, 1, arm=[(30, 50), (60, 70)])
    b += orlov(1000, 760, 1.1, -1)
    b += glow(780, 520, 380, "#ffcc66", .22)
    return b


# ---------------------------------------------------------------- 1505
def alone_in_summer_yard():
    b = b15_yard()
    b += b15_pal_back(540, 240) + b15_barrack_outside(60, 540, 620, 230) + b15_barrack_outside(1000, 560, 560, 210)
    # shade strip under the barrack where convicts doze
    b += rect(60, 540, 620, 20, "#00000030")
    for x, fl in ((180, 1), (330, -1), (520, 1)):
        b += ell(x + 50, 575, 60, 8, "#00000030")
    b += rect(120, 526, 480, 8, "#6a4a2a") + rect(1080, 546, 400, 8, "#6a4a2a")
    b += convict(200, 592, .62, 1, sit=True) + convict(340, 592, .62, -1, sit=True) + convict(520, 592, .6, 1, sit=True)
    b += convict(1150, 612, .6, -1, sit=True) + convict(1300, 612, .6, 1, sit=True)
    b += ell(780, 840, 90, 12, "#00000040")
    b += goryanchikov(760, 835, 1.5, 1, arm=[(10, 70), (14, 118)], arm2=[(-8, 62), (6, 112)])
    return b


# ---------------------------------------------------------------- 1506
def b15_kitchen_room():
    b = barrack_wall("#a89478", 640)
    b += window_barred(180, 140, 220, 150) + glow(290, 215, 300, "#fff0c0", .4)
    b += stove(1330, 640, 1.5)
    b += g(path("M-70 0 C-90 -60 -90 -110 -60 -130 L60 -130 C90 -110 90 -60 70 0 Z", "#2a2a30") + ell(0, -130, 60, 14, "#4a4a50"), 1050, 540)
    return b


def kitchen_grumble():
    b = b15_kitchen_room()
    b += b15_table_plain(640, 560, 760, 1.2)
    b += tallow(900, 560, .8)
    for x in (430, 640, 850):
        b += b15_bowl(x, 560, .9)
    b += convict(380, 700, 1.15, 1, sit=True, seat="#5a4630", arm=[(14, 60), (60, 70)])
    b += orlov(640, 710, 1.2, 1, sit=True, seat="#5a4630", arm=[(30, 50), (60, 55)])
    b += skuratov(940, 700, 1.15, -1, sit=True, seat="#5a4630", arm=[(30, 20), (70, -10)])
    b += baklushin(1180, 760, 1.1, -1, arm=[(30, 40), (60, 30)])
    b += petrov(150, 780, 1.1, 1)
    b += glow(640, 450, 500, "#ffcc66", .18)
    return b


# ---------------------------------------------------------------- 1507
def barrack_claim_talk():
    b = barrack_wall("#9a8668", 660)
    b += plank_bed(300, 690, 600) + plank_bed(1320, 690, 560, 1, -1)
    b += tallow(800, 520, 1.3) + glow(800, 420, 640, "#ffcc66", .3)
    # a close circle around the candle
    b += convict(560, 780, 1.25, 1, arm=[(30, 40), (70, 10)], hair="#6a3a22")
    b += skuratov(680, 800, 1.3, 1, arm=[(26, 56), (50, 62)])
    b += gazin(1030, 800, 1.3, -1, arm=[(26, 50), (40, 70)])
    b += orlov(1160, 780, 1.2, -1, arm=[(30, 50), (60, 40)])
    b += petrov(930, 830, 1.25, -1, arm=[(30, 20), (90, -20)])
    b += sirotkin(780, 850, 1.0, 1)
    b += akim(210, 700, 1.0, 1)
    b += isai(1460, 700, .9, -1)
    return b


# ---------------------------------------------------------------- 1509
def ringleaders_listen():
    b = b15_yard(seed=8)
    b += b15_pal_back(480, 200) + b15_barrack_outside(120, 560, 700, 260) + b15_barrack_outside(1000, 580, 560, 210)
    b += ell(800, 650, 700, 40, "#00000020")
    # knots of men
    for x, y, sc in ((250, 760, 1.15), (380, 790, 1.1), (470, 750, 1.0)):
        b += convict(x, y, sc, 1 if x < 400 else -1)
    for x, y, sc in ((1130, 770, 1.1), (1260, 800, 1.15), (1390, 760, 1.0)):
        b += convict(x, y, sc, -1 if x > 1200 else 1, hair="#6a3a22")
    b += baklushin(300, 830, 1.2, 1, arm=[(30, 30), (70, 0)]) if False else ""
    b += convict(720, 820, 1.3, 1, hair="#241a14", moust="#241a14", arm=[(30, 40), (80, 10)], coat="#7a6a50")   # Martynov, hussar
    b += convict(930, 810, 1.3, -1, hair="#6a5a3a", arm=[(20, 50), (50, 60)], coat="#6e6c68")   # Antonov, sarcastic
    b += petrov(1000, 770, .95, -1)
    return b


# ---------------------------------------------------------------- 1510
def ranks_in_yard():
    b = b15_yard(seed=9)
    b += b15_pal_back(430, 190) + gate(1400, 450, .8)
    b += b15_barrack_outside(40, 480, 520, 220)
    # two rows of convicts bareheaded facing right (toward us/left?) -- ranks face the viewer
    y1 = 700
    for i in range(10):
        x = 330 + i * 105
        b += convict(x, y1 + (i % 2) * 6, .85, 1 if i < 5 else -1, hair="#3a2a1a")
    for i in range(10):
        x = 280 + i * 118
        b += convict(x, 820 + (i % 2) * 5, 1.05, 1 if i < 5 else -1, hair="#5a3a22" if i % 3 else "#2a1e16")
    # invalids opposite (left foreground group) and sergeant hurrying off to the right
    b += soldier(110, 880, 1.1, 1, coat="#6a6a60") if False else ""
    b += sergeant(1330, 650, 1.0, 1, arm=[(20, 60), (50, 90)])
    b += soldier(100, 700, .8, 1)
    return b


# ---------------------------------------------------------------- 1511
def kulikov_leads_out():
    b = b15_yard(seed=10)
    b += b15_pal_back(500, 200)
    # the ranks behind, shouting men
    for i in range(9):
        x = 100 + i * 180
        b += convict(x, 700 + (i % 2) * 12, .9, 1 if i < 5 else -1, hair="#3a2a1a" if i % 2 else "#6a4a2a")
    b += convict(1320, 700, .95, -1, arm=[(30, 20), (70, -30)])   # jeering, raised arm
    b += convict(230, 710, .95, 1, arm=[(30, 20), (70, -40)])
    # foreground: Kulikov leads G by the hand
    b += ell(740, 880, 150, 14, "#00000040")
    b += goryanchikov(660, 870, 1.45, 1, arm=[(20, 30), (60, 20)], arm2=[(10, 60), (40, 70)])
    b += convict(860, 870, 1.5, -1, hair="#141010", moust="#141010", coat="#8a7a5a", arm=[(40, 50), (-30, 40)], arm2=[(30, 50), (-20, 20)])
    return b


# ---------------------------------------------------------------- 1512
def nobles_in_kitchen():
    b = b15_kitchen_room()
    b += rect(560, 120, 560, 330, "#c8d6e4") + rect(560, 120, 560, 330, "none", 0) if False else ""
    # raised window onto the sunny yard
    b += rect(520, 130, 600, 300, "#3a2c22") + rect(540, 150, 560, 260, "#f2e6c0") + rect(540, 150, 560, 90, "#b8d0e6")
    b += rect(540, 330, 560, 80, DUST) + "".join(rect(560 + i * 58, 250, 22, 80, "#6a553c") for i in range(9))
    b += rect(520, 130, 600, 16, "#2a2018") + rect(520, 414, 600, 16, "#2a2018")
    b += glow(820, 280, 460, "#fff0c0", .25)
    b += b15_table_plain(250, 600, 360) 
    # at the window: Goryanchikov and two Poles looking out
    b += goryanchikov(700, 740, 1.4, 1, arm=[(20, 70), (40, 100)])
    b += pole(870, 745, 1.4, 1, moust="#1a1612", arm=[(30, 40), (50, 20)])
    b += pole(1010, 745, 1.35, 1, hair="#7a5a3a")
    b += akim(1230, 730, 1.3, -1)
    b += isai(380, 760, 1.3, 1, arm=[(20, 50), (50, 30)])
    b += pole(120, 740, 1.25, 1, hair="#5a4a3a")
    b += convict(1450, 740, 1.2, -1, hair="#6a4a2a")
    return b


# ---------------------------------------------------------------- 1513
def major_arrives():
    b = b15_yard(sun=True, seed=11)
    b += b15_pal_back(430, 190) + b15_barrack_outside(1060, 470, 520, 220)
    # ranks in distance, bareheaded and drawn together
    for i in range(14):
        x = 60 + i * 72 + (i % 2) * 8
        b += convict(x, 600 + (i % 2) * 8, .62, 1 if i < 7 else -1, hair="#3a2a1a")
    # the Major and followers in the foreground, Major first, charging left
    b += ell(900, 868, 360, 18, "#00000035")
    b += major(760, 860, 1.55, -1, arm=[(-30, 40), (-70, 20)], arm2=[(-10, 60), (-30, 100)])
    b += convict(1030, 840, 1.3, -1, coat="#3a3a48", trousers="#2a2a34", hair="#2a2018", chained=False, arm=[(20, 70), (30, 100)])   # clerk Dyatlov
    b += sergeant(1210, 830, 1.3, -1, arm=[(20, 70), (30, 40)])
    b += soldier(1380, 830, 1.2, -1)
    b += soldier(1500, 840, 1.15, -1)
    return b


# ---------------------------------------------------------------- 1514
def to_the_guardhouse():
    b = b15_yard(seed=12)
    b += b15_pal_back(430, 190)
    # guardhouse right
    b += rect(1050, 330, 450, 250, "#a8946c") + path("M1030 330 L1275 250 L1520 330 Z", "#4a3a2c") + rect(1180, 400, 120, 180, "#1a1410") + rect(1180, 400, 120, 180, "none", 0)
    b += "".join(line(1190 + i * 24, 400, 1190 + i * 24, 580, "#5a5a60", 4) for i in range(5))
    b += soldier(1380, 590, .85, -1)
    # crowd bunched on the left, silent
    for i in range(8):
        b += convict(60 + i * 90, 640 + (i % 3) * 14, .78, 1, hair="#3a2a1a" if i % 2 else "#6a4a2a")
    b += major(430, 850, 1.55, 1, arm=[(30, 30), (90, 0)], arm2=[(20, 60), (60, 90)])
    # Rastorguyev, tall, puffy-faced, walking slowly right, coat grey
    b += ell(870, 868, 70, 10, "#00000040")
    b += convict(860, 860, 1.55, 1, hair="#8a6a3a", wide=1.35, tall=1.1, arm=[(10, 70), (10, 118)])
    b += convict(1090, 830, 1.0, 1, hair="#3a2a1a")
    return b


# ---------------------------------------------------------------- 1516
def petrov_behind_barracks():
    b = vgrad(0, 0, W, 560, "#4a5a88", "#d29a78", "#f2c488") + rect(0, 560, W, 340, "#8a7852") + glow(500, 520, 520, "#ffb060", .5)
    b += b15_pal_back(540, 200) if False else palisade(0, W, 560, 210, "#3a2c22", 5)
    b += rect(560, 250, 1040, 360, "#7a6648") + path("M540 250 L1080 170 L1620 250 Z", "#3a2c22") + rect(560, 560, 1040, 50, "#5a4a34")
    b += window_barred(700, 330, 130, 90) + window_barred(1000, 330, 130, 90) + window_barred(1300, 330, 130, 90)
    b += glow(765, 375, 120, "#ffcc66", .5) + glow(1065, 375, 120, "#ffcc66", .5)
    b += ell(780, 870, 380, 18, "#00000040")
    b += goryanchikov(560, 860, 1.5, 1, arm=[(30, 60), (60, 80)])
    b += petrov(900, 860, 1.5, -1, arm=[(10, 60), (20, 108)])
    # distant men with logs? small figures returning
    b += convict(1250, 700, .7, -1) + convict(1360, 710, .7, -1)
    return b


SCENES_15 = [
    ("II.7", 1, "1501_publishers_desk", H.publishers_desk if H else None),
    ("II.7", 2, "1502_grown_used_barrack", grown_used_barrack),
    ("II.7", 10, "1503_cabbage_bowl", H.cabbage_bowl if H else None),
    ("II.7", 12, "1504_newcomer_at_home", newcomer_at_home),
    ("II.7", 13, "1505_alone_in_summer_yard", alone_in_summer_yard),
    ("II.7", 14, "1506_kitchen_grumble", kitchen_grumble),
    ("II.7", 29, "1507_barrack_claim_talk", barrack_claim_talk),
    ("II.7", 46, "1508_hot_yard_anguish", H.hot_yard_anguish if H else None),
    ("II.7", 47, "1509_ringleaders_listen", ringleaders_listen),
    ("II.7", 48, "1510_ranks_in_yard", ranks_in_yard),
    ("II.7", 60, "1511_kulikov_leads_out", kulikov_leads_out),
    ("II.7", 72, "1512_nobles_in_kitchen", nobles_in_kitchen),
    ("II.7", 79, "1513_major_arrives", major_arrives),
    ("II.7", 95, "1514_to_the_guardhouse", to_the_guardhouse),
    ("II.7", 99, "1515_yard_after_the_drum", H.yard_after_the_drum if H else None),
    ("II.7", 112, "1516_petrov_behind_barracks", petrov_behind_barracks),
]

PART_ART_15 = {"II.7": "1510_ranks_in_yard"}

FIGURES_15 = [
    {"part": "II.7", "after": 13, "art": "1505_alone_in_summer_yard", "caption": "In that first summer I wandered about the prison almost entirely alone.", "caption_ru": "В то первое лето я бродил по острогу почти совсем один."},
    {"part": "II.7", "after": 29, "art": "1507_barrack_claim_talk", "caption": "If we all went together and put in a claim, there would be some result.", "caption_ru": "Если б мы все пошли вместе и подали жалобу, что-нибудь вышло бы."},
    {"part": "II.7", "after": 60, "art": "1511_kulikov_leads_out", "caption": "Kulikov led me out of the ranks.", "caption_ru": "Куликов вывел меня из рядов."},
    {"part": "II.7", "after": 80, "art": "1513_major_arrives", "caption": "The Major flew in, angry, furious, red, in spectacles.", "caption_ru": "Майор влетел сердитый, взбешённый, красный, в очках."},
    {"part": "II.7", "after": 112, "art": "1516_petrov_behind_barracks", "caption": "What sort of comrade are you to us?", "caption_ru": "Какой же ты нам товарищ?"},
]

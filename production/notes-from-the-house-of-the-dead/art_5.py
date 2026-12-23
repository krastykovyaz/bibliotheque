#!/usr/bin/env python3
"""Notes from the House of the Dead, block 5 (I.5): the pictures with people (the no-people ones are in art_5h.py)."""
from dead_common import *

try:
    import art_5h as H5
except ImportError:
    H5 = None


def b5_sun(x, y, r=90, col="#ffd9a0", o=.8):
    return glow(x, y, r * 3, col, o) + circ(x, y, r * .35, "#fff1d0")


def b5_footprints(seed, y0, y1, n=16):
    r = R(seed)
    return "".join(ell(r.uniform(60, 1540), r.uniform(y0, y1), r.uniform(10, 18), 4, "#9aa6b8", op(.55)) for _ in range(n))


def b5_table(x, y, w=420, h=90):
    return rect(x - w / 2, y - h, w, 14, "#7a5a36", 3) + rect(x - w / 2 + 20, y - h + 14, 14, h - 14, "#5a3e22") + rect(x + w / 2 - 34, y - h + 14, 14, h - 14, "#5a3e22")


def b5_log_hut(x, y, w=520, h=260):
    b = rect(x, y - h, w, h, "#6a4c30") + "".join(line(x, y - h + k * 26, x + w, y - h + k * 26, "#3a2a1a", 3) for k in range(1, 10))
    b += path(f"M{x-30} {y-h} L{x+w/2} {y-h-100} L{x+w+30} {y-h} Z", "#4a3a2c") + rect(x + w * .1, y - h * .55, 70, 60, "#1a2236") + glow(x + w * .1 + 35, y - h * .55 + 30, 90, "#ffc873", .4)
    b += rect(x + w * .62, y - 170, 90, 170, "#3a2a1c")
    return b


# 501 ----------------------------------------------------------------
def first_morning_muster():
    b = sky_winter("#7a89a8", "#e2c9b4", "#f4dcc0") + b5_sun(1180, 470, 90, "#ffd6a0", .85) + snow_ground(600, 4, ("#e4e4ec", "#c6cfdf"))
    b += palisade(0, 1600, 560, 250, seed=5) + gate(260, 570, .9) + b5_footprints(7, 650, 880)
    b += snowfall(3, 40, .5)
    for i, (f, kw) in enumerate([(convict, {}), (petrov, {}), (sirotkin, {}), (convict, dict(hair="#6a5a40", beard=("#6a5a40", 30))), (orlov, {})]):
        b += f(560 + i * 130, 780 + (i % 2) * 24, 1.0, 1, **kw)
    b += sergeant(430, 690, .95, 1, arm=[(30, 40), (60, 20)])
    b += akim(1370, 850, 1.12, -1) + goryanchikov(1240, 870, 1.15, 1, arm=[(10, 60), (14, 100)])
    return b


# 502 ----------------------------------------------------------------
def kitchen_osip_beef():
    b = barrack_wall("#9a8a70", 640) + window_barred(120, 190, 190, 130) + window_barred(1260, 190, 190, 130)
    b += stove(1180, 650, 1.35) + glow(1180, 520, 330, "#ff9a3a", .35)
    # cauldron on a brick hearth
    b += rect(560, 560, 340, 110, "#6a5a4a", 8) + path("M560 560 Q730 420 900 560 Z", "#2a2a30") + ell(730, 560, 170, 28, "#4a3a2e") + ell(730, 556, 150, 18, "#c8a05a")
    b += "".join(circ(690 + k * 40, 540 - (k % 2) * 6, 7, "#ffffff", op(.5)) for k in range(3))
    b += path("M660 500 C650 440 690 430 670 370 C700 420 720 440 710 500", "none", "#ffffff", 8, op(.25))
    b += b5_table(300, 700, 460, 110) + ell(300, 588, 80, 18, "#7a3a2a") + ell(290, 580, 48, 12, "#a04a38") + rect(330, 564, 70, 10, "#cfcfd4", 3)
    b += tallow(360, 590, 1.1) + tallow(1030, 700, 1.0)
    b += convict(790, 800, 1.18, -1, hair="#4a3a2a", chained=False, apron=True, wide=1.1, arm=[(40, 50), (90, 30)], coat="#8a8478", moust="#4a3a2a")
    b += akim(150, 840, 1.1, 1) + goryanchikov(470, 850, 1.1, -1, arm=[(20, 50), (50, 70)])
    return b


# 504 ----------------------------------------------------------------
def halting_place_vodka():
    b = rect(0, 0, W, 700, "#4a3a2c") + "".join(line(0, 40 + k * 56, W, 40 + k * 56, "#2e2218", 4) for k in range(12)) + rect(0, 700, W, 200, "#2a2018")
    b += plank_bed(300, 720, 560) + plank_bed(1260, 720, 560)
    b += convict(150, 735, 1.0, 1, sit=True, chained=False, wide=1.0) + convict(420, 735, 1.0, -1, sit=True, chained=False, hair="#8a6a40")
    b += glow(800, 400, 600, "#ffb040", .3)
    b += b5_table(800, 780, 460, 220)
    b += rect(700, 628, 40, 62, "#2a5a3a", 6) + rect(712, 600, 16, 30, "#2a5a3a") + circ(900, 650, 12, "#8a8a92") + circ(940, 654, 12, "#8a8a92") + tallow(840, 692, 1.2)
    b += convict(560, 860, 1.25, 1, moust="#241a14", hair="#241a14", wide=1.25, chained=True, arm=[(30, 70), (90, 90)], arm2=[(-10, 60), (60, 112)])
    b += convict(1060, 860, 1.12, -1, hair="#7a6a50", wide=.8, tall=.98, chained=True, arm=[(-4, 60), (-20, 110)])
    return b


# 506 ----------------------------------------------------------------
def roll_call_swap():
    b = sky_winter("#6a7aa0", "#e0c2b0", "#f0d4b4") + b5_sun(300, 520, 80, "#ffc890", .8) + snow_ground(620, 9, ("#dde2ec", "#c0c9da"))
    b += b5_log_hut(1000, 600, 520, 250) + rect(0, 560, 900, 14, "#5a4a3a") + "".join(rect(40 + k * 150, 500, 12, 80, "#4a3a2c") for k in range(6))
    for i in range(6):
        b += convict(120 + i * 140, 700 + (i % 2) * 20, .85, 1, chained=True, hair=["#3a2a1a", "#6a5a3a", "#241a14", "#8a7a5a", "#3a2a1a", "#241a14"][i])
    b += soldier(80, 880, 1.1, 1) + soldier(1500, 880, 1.1, -1)
    b += officer(980, 840, 1.15, -1, arm=[(30, 50), (70, 20)]) + rect(1035, 590, 34, 44, "#efe6d2", 2)
    b += convict(780, 880, 1.2, 1, hair="#7a6a50", wide=.8, arm=[(30, 50), (60, 30)]) + convict(640, 890, 1.25, -1, moust="#241a14", hair="#241a14", wide=1.25, arm=[(30, 50), (60, 30)])
    return b


# 507 ----------------------------------------------------------------
def sushilov_weeps_palisade():
    b = sky_winter("#8090a8", "#cfd2dc", "#e6dcd0") + snow_ground(640, 6, ("#dde3ec", "#c2ccdc"))
    b += palisade(0, 1600, 700, 420, seed=11) + rect(0, 700, W, 200, "#d4dbe8") + ell(800, 780, 800, 60, "#ffffff", op(.4))
    b += b5_footprints(5, 740, 880, 10) + snowfall(8, 60, .5)
    b += rect(1180, 300, 420, 400, "#8a7a62") + window_barred(1260, 380, 120, 90) + rect(1180, 290, 420, 20, "#5a4a3a")
    b += convict(520, 880, 1.45, -1, hair="#8a7a5a", wide=.78, tall=.95, tilt=-8, arm=[(30, -10), (62, -70)], arm2=[(0, 50), (10, 90)])
    b += goryanchikov(800, 890, 1.45, -1, arm=[(40, 50), (90, 50)], arm2=[(-4, 50), (-10, 90)])
    return b


# 509 ----------------------------------------------------------------
def av_the_informer():
    b = barrack_wall("#8a7a62", 620) + barrack_beds(700, 1) + window_barred(660, 190, 190, 120, night=True)
    b += glow(800, 400, 700, "#ffb040", .28) + tallow(300, 640, 1.3) + tallow(1330, 640, 1.3)
    b += convict(330, 840, 1.15, -1, chained=True, wide=1.1, tilt=-4) + convict(520, 860, 1.1, -1, hair="#3a2a1a", beard=("#3a2a1a", 28), arm=[(-10, 70), (-30, 60)])
    b += convict(1360, 840, 1.15, 1, hair="#241a14", moust="#241a14", wide=1.2) + convict(1170, 880, 1.1, 1, hair="#6a5a3a")
    b += man(800, 880, 1.35, 1, coat="#6a3a3a", trousers="#2a2630", hair="#e0c890", style="short", moust="#e0c890", shirt="#f2eee0", wide=.9, tall=1.0, arm=[(20, 60), (70, 70)], arm2=[(-10, 60), (10, 100)]) + irons(800, 880, 1.35)
    return b


# 510 ----------------------------------------------------------------
def akim_sews_blanket():
    b = barrack_wall("#8f7e64", 650) + window_barred(150, 200, 200, 130, night=True) + window_barred(1220, 200, 200, 130, night=True)
    b += plank_bed(520, 800, 760) + plank_bed(1260, 700, 480)
    b += rect(250, 700, 230, 18, "#d8d0bc", 6) + ell(240, 690, 40, 12, "#a89a84")      # thin mattress and pillow
    b += tallow(800, 640, 1.4) + glow(800, 560, 600, "#ffb040", .3)
    b += goryanchikov(1260, 700, 1.15, -1, sit=True, arm=[(30, 60), (60, 80)], chained=True)
    b += akim(780, 830, 1.1, 1, sit=True, arm=[(40, 40), (80, 70)], arm2=[(20, 70), (70, 110)], seat="#5a4028")
    cols = ["#5a5a52", "#7a6a50", "#6a5a4c", "#8a8478", "#4e4a46", "#9a8a6a"]
    for i in range(12):
        b += rect(880 + (i % 4) * 56, 690 + (i // 4) * 40, 56, 40, cols[(i * 5) % 6], 0, 'stroke="#2a2018" stroke-width="2"')
    b += line(910, 710, 970, 740, "#e0d0a0", 3)
    return b


# 512 ----------------------------------------------------------------
def the_outburst():
    b = barrack_wall("#7a6a54", 640) + barrack_beds(700, 1) + rect(1380, 200, 160, 440, "#2a1e16") + glow(1460, 400, 300, "#ffb070", .35)
    b += glow(700, 420, 700, "#ffa030", .28) + tallow(300, 640, 1.2) + tallow(1100, 650, 1.2)
    b += convict(220, 700, 1.0, 1, sit=True, chained=True) + convict(520, 700, 1.0, -1, sit=True, hair="#6a5a3a", chained=True)
    b += convict(1080, 700, 1.0, -1, sit=True, hair="#241a14", chained=True)
    b += convict(770, 900, 1.45, 1, hair="#3a2a1a", wide=1.15, tilt=-10, arm=[(50, -30), (80, -120)], arm2=[(-50, -10), (-90, -80)], shirt="#c04a3a")
    b += sergeant(1440, 870, 1.15, -1, arm=[(-10, 60), (0, 20)]) + circ(1380, 700, 14, "#ffc040") + glow(1380, 700, 120, "#ffc040", .5)
    return b


# ---------------------------------------------------------------- the list
SCENES_5 = [
    ("I.5", 1, "501_first_morning_muster", first_morning_muster),
    ("I.5", 2, "502_kitchen_osip_beef", kitchen_osip_beef),
    ("I.5", 3, "503_slop_pit_washing", H5.slop_pit_washing if H5 else None),
    ("I.5", 4, "504_halting_place_vodka", halting_place_vodka),
    ("I.5", 5, "505_special_category_law", H5.special_category_law if H5 else None),
    ("I.5", 6, "506_roll_call_swap", roll_call_swap),
    ("I.5", 7, "507_sushilov_weeps_palisade", sushilov_weeps_palisade),
    ("I.5", 8, "508_petersburg_pastry_street", H5.petersburg_pastry_street if H5 else None),
    ("I.5", 9, "509_av_the_informer", av_the_informer),
    ("I.5", 10, "510_akim_sews_blanket", akim_sews_blanket),
    ("I.5", 11, "511_convict_kopeks", H5.convict_kopeks if H5 else None),
    ("I.5", 12, "512_the_outburst", the_outburst),
    ("I.5", 13, "513_night_over_palisade", H5.night_over_palisade if H5 else None),
]

PART_ART_5 = {"I.5": "507_sushilov_weeps_palisade"}

FIGURES_5 = [
    {"part": "I.5", "after": 3, "art": "502_kitchen_osip_beef", "caption": "Osip, the cook, and the separate dish for thirty kopeks a month", "caption_ru": "Осип, повар, и отдельное кушанье за тридцать копеек в месяц"},
    {"part": "I.5", "after": 7, "art": "507_sushilov_weeps_palisade", "caption": "Sushilov at the palisade: the first man I saw weep in penal servitude", "caption_ru": "Сушилов у палей: первый плачущий человек, которого я увидел на каторге"},
    {"part": "I.5", "after": 10, "art": "510_akim_sews_blanket", "caption": "Akim Akimych sews a blanket from scraps of old cloth", "caption_ru": "Аким Акимыч шьёт одеяло из лоскутов старого сукна"},
]

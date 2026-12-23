#!/usr/bin/env python3
"""Notes from the House of the Dead, block 16 (II.8, Comrades): the illustrations."""
from dead_common import *
try:
    import art_16h as H
except ImportError:
    H = None

COAT_G = "#8a8a8e"   # grey cloak with yellow circle (arrivals)


def b16_rot(inner, deg, cx, cy):
    return f'<g transform="rotate({deg} {cx} {cy})">{inner}</g>'


def b16_barrack(night=True):
    b = barrack_wall("#7a6c58") + rect(0, 560, W, 40, "#4a3a2c")
    b += window_barred(1180, 190, 180, 130, night=night)
    return b


def b16_yard(seed=3, sky=("#8a98b0", "#c9d0dc", "#ece4d6")):
    return sky_winter(*sky) + snow_ground(600, seed) + rect(0, 560, W, 40, "#d3dae6")


def b16_cloak(x, y, s=1.0, flip=1, **k):
    """arrival in a grey Tobolsk cloak with a yellow circle on the back (flip=-1 shows the back side visually only as a circle)"""
    return pole(x, y, s, flip, **{**dict(coat=COAT_G), **k})


# ---------------------------------------------------------------- scenes
def akim_snug_corner():
    b = b16_barrack(False) + plank_bed(520, 650, 760)
    # Akim's tidy corner: folded mattress, pillows, a shelf with utensils, a neat jug
    b += rect(150, 360, 330, 12, "#5a3e22") + rect(170, 300, 36, 60, "#9a8a70", 6) + rect(220, 312, 44, 48, "#b0a080", 6) + rect(280, 306, 34, 54, "#8a7a62", 6) + circ(350, 340, 20, "#6a5a48") + rect(390, 320, 40, 40, "#a89a80", 4)
    b += rect(150, 400, 300, 24, "#b8a888", 8) + rect(160, 424, 280, 16, "#a09070", 6)   # mattress
    b += glow(1000, 330, 300, "#ffcc66", .35) + tallow(1010, 520, 1.0)
    b += akim(430, 640, 1.55, 1, sit=True, seat="#6a4a2a", arm=[(40, 60), (110, 62)])
    b += goryanchikov(820, 700, 1.55, -1, sit=True, seat="#5a3e22", arm=[(30, 70), (70, 120)])
    b += plank_bed(1180, 700, 520)
    return b


def tsky_carries_bsky():
    b = sky_winter("#9aa6bc", "#d6d8e0", "#f0e2cc") + glow(1200, 360, 420, "#fff0d0", .5)
    b += hill(470, "#b8c0d0", 5, 30) + snow_ground(560, 4) + rect(0, 560, W, 40, "#e2e8f2")
    b += path("M0 800 Q600 700 1600 640 L1600 760 Q700 820 0 900 Z", "#c8d0de") + path("M0 840 Q700 740 1600 690", "none", "#a8b4c8", 10)
    b += "".join(path(f"M{x} {y} l0 -90 l-6 -30 M{x} {y-60} l20 -24", "none", "#3a2e28", 5) for x, y in ((150, 600), (320, 580), (1450, 590)))
    b += snowfall(7, 90, .7)
    # T-sky carries B-sky in his arms
    bsky = b16_rot(pole(0, 0, 1, 1, coat="#7a7a82", hair="#3a2a1a", wide=.75, arm=[(40, 60), (60, 100)]), -82, 0, -150)
    b += g(bsky, 800, 620, 1.5)
    b += pole(740, 740, 1.65, 1, hair="#3a2a1a", wide=.95, coat=COAT_G, arm=[(60, 62), (150, 80)], arm2=[(50, 70), (140, 100)], chained=False)
    b += soldier(1150, 700, 1.4, -1) + soldier(450, 680, 1.3, 1)
    return b


def zhsky_prays():
    b = b16_barrack(True) + plank_bed(540, 640, 800)
    b += glow(560, 420, 380, "#ffcc66", .5) + tallow(640, 560, 1.4)
    # Zh-sky kneeling, old man grey hair & beard, bent in prayer
    z = pole(0, 0, 1, 1, hair="#bdb8b0", beard=("#cfcac2", 36), moust="#cfcac2", wide=1.0, sit=True, arm=[(50, 60), (80, 90)], tilt=8, chained=False)
    b += g(z, 420, 670, 1.6)
    b += rect(600, 590, 90, 8, "#5a3e22") + rect(630, 620, 20, 4, "#e8d8a8")
    b += convict(1160, 730, 1.5, -1, sit=True, chained=False) + convict(1330, 730, 1.5, -1, sit=True, chained=False, hair="#6a4a2a")
    b += plank_bed(1250, 700, 600)
    return b


def major_roars_at_gate():
    b = b16_yard(5) + palisade(0, 1600, 560, 300, seed=4) + gate(1000, 650, 1.35)
    b += snowfall(3, 70, .6)
    b += major(1250, 840, 1.55, -1, arm=[(40, 20), (120, -40)], tilt=-5)
    b += b16_cloak(480, 840, 1.55, 1, hair="#1a1612", arm=[(10, 60), (22, 110)]) + b16_cloak(650, 850, 1.55, 1, hair="#3a2a1a", wide=.85) + b16_cloak(810, 860, 1.55, 1, hair="#bdb8b0", beard=("#cfcac2", 34))
    b += sergeant(1450, 780, 1.2, -1) + soldier(180, 740, 1.2, 1)
    return b


def gate_embrace():
    b = sky_winter("#a0a8c0", "#d8c8c0", "#f0c8a0") + snow_ground(620, 6) + palisade(0, 1600, 600, 300, seed=2) + gate(800, 700, 1.3)
    b += glow(200, 400, 400, "#ffb070", .4)
    b += pole(560, 830, 1.6, 1, wide=.9, arm=[(40, 50), (90, 20)], arm2=[(50, 60), (100, 30)]) + b16_cloak(690, 840, 1.6, -1, hair="#1a1612", arm=[(40, 50), (90, 20)], arm2=[(40, 60), (90, 30)])
    b += b16_cloak(1150, 850, 1.5, -1, hair="#bdb8b0", beard=("#cfcac2", 34), moust="#cfcac2", arm=[(10, 70), (20, 120)])
    b += petrov(1330, 780, 1.4, -1) + sirotkin(1430, 800, 1.3, -1) + akim(1500, 760, 1.3, -1)
    b += soldier(250, 760, 1.3, 1)
    return b


def tobolsk_transit_yard():
    b = sky_winter("#a8b0c0", "#d4d8e0", "#ece0cc") + snow_ground(590, 8)
    b += rect(0, 380, W, 220, "#8a7a62") + rect(0, 360, W, 30, "#5a4a3a") + "".join(rect(x, 400, 60, 110, "#2a3040") + rect(x + 28, 400, 4, 110, "#6a6a70") for x in (140, 520, 900, 1280))
    b += palisade(0, 1600, 380, 150, seed=9)
    b += pole(520, 800, 1.55, 1, hair="#bdb8b0", beard=("#cfcac2", 36), coat="#6a5a48", chained=False, arm=[(40, 60), (80, 30)])
    b += pole(380, 820, 1.5, 1, hair="#9a9a9a", moust="#9a9a9a", coat="#5a5a60", chained=False)
    b += goryanchikov(860, 810, 1.55, -1, coat=COAT_G, arm=[(30, 60), (60, 60)]) + pole(1040, 800, 1.5, -1, coat=COAT_G, hair="#3a2a1a")
    b += soldier(1380, 780, 1.3, -1)
    b += snowfall(11, 60, .6)
    return b


def major_antechamber():
    b = rect(0, 0, W, 660, "#a89a7e") + rect(0, 660, W, 240, "#4a3a2c") + rect(0, 560, W, 14, "#6a5a40")
    b += rect(1050, 130, 200, 440, "#4a3424") + rect(1062, 142, 176, 416, "#6a4a30") + circ(1090, 360, 8, "#c8a048")
    b += glow(1150, 300, 420, "#ffd890", .4) + window(180, 150, 220, 300, ("#9aa8b8", "#c0c8d0"), rain=False, curtain="#6e2a34", garden=False) if False else ""
    b += rect(150, 160, 220, 280, "#5a4a3a") + rect(162, 172, 196, 256, "#b8c8d8") + rect(256, 172, 8, 256, "#5a4a3a") + rect(162, 292, 196, 8, "#5a4a3a")
    b += rect(0, 520, W, 14, "#3a2a1c")
    b += major(900, 860, 1.8, -1, arm=[(50, 40), (100, 20)], arm2=[(50, 60), (130, 30)])
    b += goryanchikov(300, 850, 1.7, 1, coat=COAT_G, chained=False) + pole(480, 860, 1.7, 1, coat=COAT_G, chained=False, hair="#3a2a1a")
    b += sergeant(1330, 850, 1.7, -1) + soldier(1500, 860, 1.5, -1)
    return b


def engineers_office():
    b = rect(0, 0, W, 640, "#b8a888") + rect(0, 640, W, 260, "#4a3a2c") + window_barred(1200, 120, 240, 220)[0:0]
    b += rect(1180, 110, 260, 240, "#4a3a2c") + rect(1194, 124, 232, 212, "#cfdbe8") + rect(1306, 124, 8, 212, "#4a3a2c") + rect(1194, 226, 232, 8, "#4a3a2c")
    b += glow(1310, 240, 340, "#fff4d8", .35)
    # high clerks' desks
    for x in (260, 780):
        b += rect(x - 190, 440, 380, 24, "#6a4a2a") + rect(x - 170, 464, 20, 180, "#4a3220") + rect(x + 150, 464, 20, 180, "#4a3220") + rect(x - 120, 420, 80, 20, "#f4f0e4", 3) + rect(x + 20, 424, 90, 16, "#e8e2d0", 3)
        b += rect(x + 100, 396, 8, 30, "#5a3018") + path(f"M{x+104} 396 l30 -30", "none", "#d8d8d0", 3)
    b += goryanchikov(260, 780, 1.6, 1, sit=True, seat="#6a4a2a", arm=[(60, 40), (110, 30)], chained=False)
    b += pole(780, 780, 1.6, 1, sit=True, seat="#6a4a2a", hair="#3a2a1a", arm=[(60, 40), (110, 30)], chained=False)
    b += officer(1200, 850, 1.7, -1, arm=[(30, 70), (40, 100)]) + sergeant(1450, 860, 1.5, -1)
    b += lamp(520, 440, .6, halo=False)
    return b


def gkov_eagle():
    b = sky_winter("#9ab0d0", "#d8dcd8", "#f4e6c8") + snow_ground(520, 12) + glow(800, 380, 500, "#fff0c8", .5)
    b += rect(0, 380, 500, 150, "#8a6a4a") + path("M-20 380 L250 300 L520 380 Z", "#5a4838") + rect(1100, 400, 500, 130, "#7a6a52") + path("M1080 400 L1350 330 L1620 400 Z", "#4a3a2c")
    b += rect(560, 540, 480, 50, "#9a7a4a") + "".join(rect(x, 520, 60, 24, "#a88858") for x in (580, 700, 820, 940))
    b += officer(780, 820, 1.7, -1, coat="#3a4a62", wide=1.1, tall=.92, arm=[(30, 50), (80, 20)], arm2=[(40, 70), (50, 110)])
    for x, fl, hr in ((420, 1, "#3a2a20"), (260, 1, "#b0602a"), (1150, -1, "#d0b070"), (1330, -1, "#241a14"), (1480, -1, "#3a2a20")):
        b += convict(x, 800 + (x % 40), 1.5, fl, hair=hr, arm=[(30, 40), (50, 10)], chained=False)
    b += petrov(1050, 850, 1.55, -1, arm=[(10, 70), (10, 110)]) + orlov(560, 860, 1.6, 1)
    b += snowfall(5, 50, .5)
    return b


def commandant_dream():
    b = rect(0, 0, W, 680, "#b2a384") + rect(0, 680, W, 220, "#4a3a2c") + rect(0, 560, W, 14, "#7a6a4a")
    b += rect(560, 120, 480, 20, "#4a3a2c") + frame(640, 160, 160, 200, "#6a5a48") + frame(860, 160, 140, 190, "#5a6a58")
    b += rect(1090, 150, 280, 340, "#4a3a2c") + rect(1104, 164, 252, 312, "#c8d8e8") + rect(1226, 164, 8, 312, "#4a3a2c") + glow(1230, 320, 360, "#fff4d8", .4)
    b += table(740, 560, 520, 150, "#7a3a38") + rect(660, 520, 150, 10, "#f2eee0") + rect(840, 524, 110, 8, "#f0ece0") + circ(950, 520, 12, "#a02a2a")
    b += officer(1060, 880, 1.75, -1, coat="#2c3a52", beard=None, arm=[(40, 40), (130, 20)], arm2=[(50, 40), (120, 4)])
    b += pole(380, 880, 1.7, 1, hair="#1a1612", coat=COAT_G, chained=True, tilt=-3, arm=[(10, 70), (20, 110)])
    return b


def major_apologises():
    b = rect(0, 0, W, 660, "#7ca08a") + rect(0, 0, W, 90, "#4a7ab0") + rect(0, 90, W, 12, "#d8b048") + rect(0, 650, W, 14, "#d8b048") + rect(0, 664, W, 236, "#6a4a30")
    b += "".join(circ(x, 46, 20, "#e8c868") for x in range(100, W, 200))
    b += rect(1160, 170, 260, 340, "#5a4a3a") + rect(1174, 184, 232, 312, "#cdd8e4") + rect(1286, 184, 8, 312, "#5a4a3a") + glow(1290, 340, 350, "#fff0d0", .35)
    b += table(540, 600, 360, 120, "#a02a30") + rect(480, 560, 30, 44, "#7a8a5a", 6) + ell(580, 582, 18, 10, "#d8e0e4")
    b += major(1000, 880, 1.8, -1, arm=[(50, 40), (110, -10)], arm2=[(10, 80), (20, 120)], tilt=-4)
    b += b16_cloak(330, 880, 1.7, 1, hair="#bdb8b0", beard=("#cfcac2", 36), moust="#cfcac2", chained=True, arm=[(8, 70), (14, 118)])
    b += soldier(100, 850, 1.3, 1)
    return b


# ---------------------------------------------------------------- no-people scenes (Haiku module)
fortress_ramparts = (lambda: H.fortress_ramparts())
palisade_footprints = (lambda: H.palisade_footprints())
painted_rooms = (lambda: H.painted_rooms())

SCENES_16 = [
    ("II.8", 1, "1601_akim_snug_corner", akim_snug_corner),
    ("II.8", 2, "1602_tsky_carries_bsky", tsky_carries_bsky),
    ("II.8", 3, "1603_zhsky_prays", zhsky_prays),
    ("II.8", 4, "1604_major_roars_at_gate", major_roars_at_gate),
    ("II.8", 8, "1605_gate_embrace", gate_embrace),
    ("II.8", 9, "1606_fortress_ramparts", fortress_ramparts),
    ("II.8", 9, "1607_tobolsk_transit_yard", tobolsk_transit_yard),
    ("II.8", 10, "1608_major_antechamber", major_antechamber),
    ("II.8", 18, "1609_engineers_office", engineers_office),
    ("II.8", 18, "1610_gkov_eagle", gkov_eagle),
    ("II.8", 19, "1611_palisade_footprints", palisade_footprints),
    ("II.8", 20, "1612_commandant_dream", commandant_dream),
    ("II.8", 26, "1613_painted_rooms", painted_rooms),
    ("II.8", 27, "1614_major_apologises", major_apologises),
]

PART_ART_16 = {"II.8": "1601_akim_snug_corner"}

FIGURES_16 = [
    {"part": "II.8", "after": 2, "art": "1602_tsky_carries_bsky", "caption": "T-sky carries the sick B-sky in his arms along the winter road", "caption_ru": "Т-кий несёт на руках больного Б-кого по зимней дороге"},
    {"part": "II.8", "after": 9, "art": "1608_major_antechamber", "caption": "The Major looks over the new arrivals in his antechamber", "caption_ru": "Майор осматривает новоприбывших в передней"},
    {"part": "II.8", "after": 18, "art": "1610_gkov_eagle", "caption": "G-kov, the convicts' “eagle”, among a work gang", "caption_ru": "Г-ков, «орёл» каторжных, среди рабочей партии"},
]

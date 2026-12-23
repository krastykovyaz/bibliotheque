#!/usr/bin/env python3
"""Notes from the House of the Dead, block 2 (I.2): illustrations with people (the no-people ones are in art_2h.py)."""
from dead_common import *

try:
    import art_2h as H2
except ImportError:
    H2 = None


# ---------------------------------------------------------------- helpers
def b2_bucket(x, y, s=1.0):
    return g(path("M-30 -64 L30 -64 L24 0 L-24 0 Z", "#6a4a2c") + rect(-31, -46, 62, 6, "#2a2018") + rect(-27, -20, 54, 6, "#2a2018") + ell(0, -64, 30, 7, "#3a5a6a") + path("M-30 -64 Q0 -110 30 -64", "none", "#2a2018", 3), x, y, s)


def b2_steam(x, y, n=5, s=1.0):
    r = R(int(x) + 3)
    return "".join(ell(x + r.uniform(-60, 60) * s, y - i * 34 * s, r.uniform(30, 55) * s, r.uniform(14, 26) * s, "#ffffff", op(f"{.28 - i*.04:.2f}")) for i in range(n))


def b2_bowl(x, y, s=1.0, kv="#c8b890"):
    return g(path("M-26 -26 L26 -26 L18 0 L-18 0 Z", "#9a7040") + ell(0, -26, 26, 7, kv), x, y, s)


def b2_chest(x, y, s=1.0):
    return g(rect(-60, -70, 120, 70, "#6a4a2a", 6) + path("M-60 -70 Q0 -104 60 -70 Z", "#7a5632") + rect(-6, -68, 12, 22, "#c8a050") + rect(-60, -40, 120, 6, "#3a2a1a"), x, y, s)


def b2_kettle(x, y, s=1.0):
    return g(path("M-34 -6 C-40 -60 -20 -78 0 -78 C22 -78 40 -60 34 -6 Z", "#b8a070") + path("M30 -50 L62 -74 L58 -64 L36 -36 Z", "#b8a070") + path("M-30 -66 Q0 -108 30 -66", "none", "#5a4a2a", 5) + ell(0, -78, 14, 5, "#8a7a4a"), x, y, s)


def b2_room_night(lights=((300, 230), (1180, 230))):
    b = barrack_wall("#8a7a62", 620)
    b += rect(0, 0, W, H, "#1a1020", op(".2"))
    for lx, ly in lights:
        b += tallow(lx, ly + 100, 1.4)
    return b


# ---------------------------------------------------------------- 203: first morning in the barrack
def morning_barrack():
    b = barrack_wall("#8a7a62", 640)
    b += rect(0, 0, W, H, "#10162a", 0, op(".28"))
    b += window_barred(640, 150, 150, 110, True) + window_barred(1000, 150, 150, 110, False)
    b += plank_bed(380, 700, 700) + plank_bed(1280, 700, 560)
    # open door on the right letting in cold air
    b += rect(1420, 190, 180, 450, "#c7d6e6") + rect(1420, 190, 16, 450, "#3a2c22") + ell(1480, 650, 150, 40, "#e6eef6", op(.6))
    b += b2_steam(1420, 640, 6, 1.6)
    b += tallow(260, 400, 1.3) + tallow(900, 420, 1.2)
    # sleepers and wakers
    b += convict(240, 735, .95, 1, chained=False, sit=True, seat=None, arm=[(20, 60), (40, 40)]) 
    b += convict(520, 735, 1.0, -1, chained=False, sit=True, arm=[(10, 70), (30, 120)])
    b += goryanchikov(700, 810, 1.15, 1, arm=[(18, 62), (38, 100)])
    b += convict(1050, 780, 1.1, -1, arm=[(20, -40), (14, -110)], arm2=[(-20, -40), (-10, -110)])  # stretching
    b += orlov(1230, 800, 1.0, -1)
    b += b2_bucket(1380, 730, 1.0) + b2_bucket(1330, 760, .9) + glow(1200, 400, 420, "#ffe8b0", .15)
    b += invalid_cot()
    return b


def invalid_cot():
    return rect(60, 690, 220, 14, "#6a4a2a") + rect(70, 700, 10, 60, "#3a2a1a") + rect(250, 700, 10, 60, "#3a2a1a")


# ---------------------------------------------------------------- 204: the quarrel by the buckets
def kagan_quarrel():
    b = barrack_wall("#8e7e66", 600)
    b += rect(0, 0, W, H, "#10162a", 0, op(".2"))
    b += window_barred(180, 150, 150, 110, True) + window_barred(1300, 150, 150, 110, True)
    b += plank_bed(250, 600, 520) + plank_bed(1400, 600, 520)
    b += tallow(800, 360, 1.5)
    b += b2_bucket(800, 780, 1.4) + glow(800, 700, 260, "#ffd890", .25)
    # tall swarthy convict (left) vs the stout jester (right)
    b += convict(560, 840, 1.28, 1, hair="#1a1410", wide=.85, tall=1.12, arm=[(30, 40), (40, 90)], arm2=[(-14, 60), (-10, 120)])
    b += convict(1050, 840, 1.1, -1, hair="#6a4a2a", wide=1.55, tall=.9, arm=[(40, -20), (60, -60)], arm2=[(10, -20), (30, -60)])
    # audience
    b += convict(330, 700, .8, 1, arm=[(10, 60), (20, 110)]) + convict(1260, 700, .8, -1, hair="#b89a6a") + convict(1420, 720, .78, -1)
    b += convict(160, 700, .78, 1, hair="#241a14", moust="#241a14")
    return b


# ---------------------------------------------------------------- 205: breakfast crowd, the bread
def kitchen_bread():
    b = rect(0, 0, W, 640, "#9a8a70") + rect(0, 640, W, 260, "#3a2c22") + rect(0, 0, W, 90, "#5a4c3a")
    b += window_barred(640, 130, 260, 150, False) + glow(770, 200, 420, "#cfe0f0", .3)
    b += stove(220, 600, 1.1) + tallow(1250, 330, 1.2)
    # long table with the bread being cut
    b += rect(450, 560, 760, 22, "#8a6a3c") + rect(480, 580, 16, 120, "#4a3220") + rect(1150, 580, 16, 120, "#4a3220")
    b += "".join(ell(560 + i * 80, 556, 36, 16, "#b88a4a") for i in range(7))
    b += b2_bowl(1100, 556, .9, "#e8e0c8") + b2_bowl(1000, 556, .9) + b2_bowl(900, 556, .9, "#e8e0c8")
    b += convict(830, 700, 1.15, -1, hair="#8a8a86", beard=("#aaa8a0", 40), arm=[(30, -10), (48, -30)])  # cook with knife
    b += line(868, 448, 910, 424, "#c8c8cc", 6)
    # Antonych toothless old convict and the young one
    b += convict(300, 800, 1.1, 1, hair="#8a8a86", wide=.85, tall=.96, tilt=8)
    b += convict(470, 820, 1.18, -1, hair="#c8a860", wide=.85, arm=[(26, 54), (44, 90)])
    b += convict(1330, 800, 1.1, -1) + convict(1470, 780, 1.0, -1, hair="#3a2a20", moust="#3a2a20") + convict(1080, 840, 1.2, 1, hair="#241a14", arm=[(24, 50), (46, 80)])
    b += convict(660, 880, 1.2, 1, hair="#5a3a24")
    return b


# ---------------------------------------------------------------- 206: swearing for pleasure
def abuse_in_kitchen():
    b = rect(0, 0, W, 620, "#92826a") + rect(0, 620, W, 280, "#3a2c22") + rect(0, 0, W, 80, "#5a4c3a")
    b += window_barred(1000, 120, 220, 140, False) + glow(1110, 190, 380, "#cfe0f0", .25) + tallow(250, 300, 1.2)
    # table with the narrator seated at the near end
    b += rect(80, 560, 1000, 22, "#8a6a3c") + rect(120, 580, 16, 130, "#4a3220") + rect(1000, 580, 16, 130, "#4a3220")
    b += b2_bowl(520, 556, .9) + b2_bowl(620, 556, .9, "#e8e0c8")
    b += goryanchikov(260, 700, 1.1, 1, sit=True, chained=False, seat="#5a3e22") if False else goryanchikov(220, 720, 1.1, 1, sit=True, chained=False, seat="#5a3e22", arm=[(22, 60), (60, 70)])
    # two sedate convicts bristling at each other
    b += convict(760, 850, 1.3, 1, hair="#3a2a20", beard=("#3a2a20", 38), arm=[(40, 20), (70, -10)], arm2=[(-10, 60), (-6, 118)])
    b += convict(1000, 850, 1.3, -1, hair="#1a1410", moust="#1a1410", arm=[(40, 20), (70, -10)], arm2=[(-10, 60), (-6, 118)])
    # onlookers
    b += convict(1330, 800, 1.1, -1, hair="#6a4a2a", arm=[(20, 0), (10, -70)]) + convict(1480, 770, 1.0, -1, hair="#b0602a")
    b += convict(480, 780, 1.1, 1, hair="#241a14", moust="#241a14")
    return b


# ---------------------------------------------------------------- 207: askance looks, the chest, the teapot
def askance_chest():
    b = barrack_wall("#8a7a62", 640)
    b += rect(0, 0, W, H, "#10162a", 0, op(".18"))
    b += window_barred(1200, 150, 160, 120, False) + tallow(420, 330, 1.3) + tallow(1050, 350, 1.2)
    b += plank_bed(1280, 640, 560)
    b += goryanchikov(560, 830, 1.28, 1, arm=[(18, 62), (36, 108)], arm2=[(-14, 50), (-6, 104)])
    # eager helpers around him
    b += b2_chest(1010, 880, 1.4) + b2_kettle(1150, 880, 1.3)
    b += convict(800, 830, 1.12, -1, hair="#b0602a", moust="#b0602a", arm=[(28, 40), (34, 80)])
    b += convict(1330, 800, 1.1, -1, hair="#241a14", moust="#241a14", arm=[(30, 40), (50, 86)])
    # gloomy onlookers in the dark behind
    b += convict(260, 700, 1.0, 1, hair="#2a1e16", tilt=-6) + convict(150, 690, .9, 1, hair="#8a8a86")
    b += convict(1460, 720, .95, -1, hair="#1a1410", beard=("#1a1410", 40))
    b += ell(260, 560, 24, 14, "#000", op(.0))
    return b


# ---------------------------------------------------------------- 208: Akim Akimych
def akim_akimych():
    b = barrack_wall("#8a7a62", 650)
    b += rect(0, 0, W, H, "#10162a", 0, op(".16"))
    b += window_barred(1080, 150, 170, 120, False) + glow(1165, 210, 360, "#cfe0f0", .25)
    b += plank_bed(300, 650, 640) + tallow(820, 330, 1.3)
    # the faint memory: a fortress and a prince fallen (silhouettes in a pale circle)
    b += circ(1380, 350, 120, "#e8e0cc", op(.22)) + path("M1300 440 L1300 360 L1330 360 L1330 330 L1360 330 L1360 360 L1460 360 L1460 440 Z", "#3a2c22", None, 0, op(.5)) + path("M1400 330 Q1420 290 1440 330", "none", "#ff9a3a", 6, op(.6))
    b += akim(760, 850, 1.34, 1, arm=[(30, 30), (40, 60)], arm2=[(-10, 60), (-6, 120)])
    b += goryanchikov(1130, 850, 1.22, 1, flip=1) if False else goryanchikov(1110, 850, 1.2, -1, arm=[(18, 62), (36, 108)])
    b += convict(300, 700, .85, 1, hair="#241a14") + convict(430, 710, .8, 1, hair="#6a4a2a", beard=("#6a4a2a", 30))
    return b


# ---------------------------------------------------------------- 209: engineers' workshop, the fetters
def workshop_fetters():
    b = rect(0, 0, W, 640, "#7a6a56") + rect(0, 640, W, 260, "#4a3a2c") + rect(0, 0, W, 70, "#3a2c22")
    b += rect(60, 170, 280, 260, "#241a14") + glow(200, 360, 260, "#ff8a30", .5) + ell(200, 400, 80, 30, "#ff9a3a")   # forge
    b += rect(60, 150, 280, 24, "#3a2c22")
    b += window_barred(900, 130, 220, 150, False) + glow(1010, 205, 380, "#cfe0f0", .3)
    # painted furniture to the right
    b += rect(1230, 520, 260, 14, "#7a4a28") + rect(1244, 534, 12, 120, "#5a3418") + rect(1464, 534, 12, 120, "#5a3418") + rect(1260, 400, 200, 120, "#8a5a30", 4)
    # the anvil and the smith changing the fetters
    b += path("M480 640 L700 640 L680 610 L720 590 L460 590 L500 610 Z", "#2a2a30") + rect(540, 640, 100, 60, "#3a2c22")
    b += irons(600, 590, 1.2) + path("M520 590 L680 590", "none", "#3a3a40", 8)
    b += convict(380, 800, 1.2, 1, chained=False, hair="#241a14", moust="#241a14", wide=1.3, arm=[(34, 40), (80, 30)], apron=True)
    b += line(480, 490, 560, 560, "#4a4a50", 10) + circ(480, 490, 18, "#2a2a30")
    b += goryanchikov(860, 800, 1.2, -1, sit=True, chained=False, seat="#5a3e22") if False else goryanchikov(840, 800, 1.2, -1)
    b += akim(1130, 820, 1.25, -1, arm=[(20, 60), (60, 70)])
    b += soldier(1530, 800, 1.1, -1)
    return b


# ---------------------------------------------------------------- 210: the Major and Trezorka
def major_trezorka():
    b = rect(0, 0, W, 650, "#7a5a44") + rect(0, 650, W, 250, "#3a2418")
    b += "".join(rect(x, 0, 6, 650, "#00000012") for x in range(40, W, 90))
    b += window(1150, 150, 280, 300, ("#8a98b0", "#c9d0dc"), False, 7, "#5a2a34", False)
    b += lamp(330, 470, 1.0, "#c8603c") + rect(250, 470, 160, 14, "#4a2e1c") + rect(270, 484, 14, 170, "#3a2214") + rect(380, 484, 14, 170, "#3a2214")
    # sofa with the white pillow and the dog
    b += rect(560, 540, 560, 110, "#6a2a34", 12) + rect(560, 460, 560, 90, "#5a2230", 14) + rect(540, 500, 40, 150, "#5a2230", 10) + rect(1100, 500, 40, 150, "#5a2230", 10)
    b += ell(850, 548, 130, 30, "#f4f0e6") + ell(850, 522, 100, 30, "#eaeaf0") + ell(900, 508, 52, 24, "#f2ece0") + circ(792, 500, 22, "#f2ece0") + circ(784, 496, 4, INK) + path("M770 494 Q748 520 770 530", "none", "#d8d0c0", 10)
    b += major(520, 830, 1.36, 1, arm=[(30, 50), (80, 90)], arm2=[(-8, 60), (0, 110)])
    b += peasant(1230, 830, 1.25, -1, hair="#5a3a22", beard=("#5a3a22", 52), arm=[(20, 60), (50, 70)])
    return b


# ---------------------------------------------------------------- 212: the kalach-women
def kalach_women():
    b = rect(0, 0, W, 640, "#7a6a56") + rect(0, 640, W, 260, "#4a3a2c") + rect(0, 0, W, 70, "#3a2c22")
    b += window_barred(180, 130, 240, 150, False) + glow(300, 205, 400, "#cfe0f0", .3)
    # joiner's bench
    b += rect(820, 560, 520, 24, "#8a6a3c") + rect(850, 584, 18, 120, "#4a3220") + rect(1290, 584, 18, 120, "#4a3220")
    b += rect(1000, 540, 220, 20, "#b08a58", 4) + path("M1020 540 L1200 540", "none", "#5a3a1a", 4)
    # tray of kalachi
    b += rect(930, 548, 150, 12, "#6a4a2a") + "".join(ell(960 + i * 38, 540, 18, 11, "#c8923a") + ell(960 + i * 38, 538, 7, 4, "#8a5a1a") for i in range(4))
    b += convict(1170, 820, 1.25, -1, hair="#c8c0b0", wide=1.1, arm=[(30, 40), (52, 70)]) 
    b += path("M1160 488 q10 18 28 4 l-4 22 q-14 8 -26 -2 Z", "#c02a2a")   # red kerchief at the neck
    b += peasantwoman(850, 830, 1.28, 1, dress="#7a5a4a", wide=1.3, arm=[(30, 40), (50, 70)])
    b += child(560, 830, 1.3, 1, col="#6a5a48", hair="#5a3a22", arm=[(20, 60), (30, 90)])
    b += goryanchikov(1480, 840, 1.15, -1, arm=[(18, 62), (36, 108)])
    b += akim(1330, 840, 1.2, -1, tilt=-4)
    return b


# ---------------------------------------------------------------- 213: the shed on the Irtysh bank (summer)
def irtysh_shed():
    b = vgrad(0, 0, W, 520, "#8ab4d8", "#cfe0ea", "#f6ead0") + glow(1250, 160, 380, "#fff4d0", .5)
    b += hill(480, "#6a8a58", 2, 20) + rect(0, 560, W, 340, "#9aa478")
    b += vgrad(0, 440, W, 120, "#6a98b8", "#4a7898") + "".join(line(100 + i * 190, 470 + (i % 3) * 30, 190 + i * 190, 470 + (i % 3) * 30, "#e8f0f6", 3, op(.4)) for i in range(8))
    b += tufts(4, 600, 880, 60, "#6a7a44")
    # the shed with the kiln glowing
    b += rect(60, 300, 560, 330, "#5a4028") + path("M30 306 L340 190 L650 306 Z", "#3a2a1c") + rect(180, 380, 240, 250, "#1a0e0a") + glow(300, 540, 260, "#ff8a30", .6) + ell(300, 560, 90, 50, "#ff9a3a") + ell(300, 570, 60, 28, "#ffd070")
    b += b2_steam(300, 330, 5, 1.0)
    # kiln-heating convict, soldier (escort), the two girls arriving
    b += convict(720, 850, 1.22, -1, hair="#c8c0b0", arm=[(30, 40), (50, 70)])
    b += soldier(980, 780, 1.0, 1, hair="#3a2a1a")
    b += peasantwoman(1180, 850, 1.2, 1, dress="#8a5a4a", arm=[(20, 60), (36, 96)]) + peasantwoman(1330, 830, 1.2, 1, dress="#4a5a7a", wide=1.2, arm=[(14, 60), (40, 70)])
    b += convict(520, 860, 1.15, 1, hair="#3a2a1a", moust="#3a2a1a", arm=[(20, 60), (30, 100)])
    return b


# ---------------------------------------------------------------- 215: kalachi seller, talk of Gazin
def gazin_talk():
    b = rect(0, 0, W, 620, "#92826a") + rect(0, 620, W, 280, "#3a2c22") + rect(0, 0, W, 80, "#5a4c3a")
    b += window_barred(1120, 120, 220, 140, False) + glow(1230, 190, 380, "#cfe0f0", .25) + tallow(240, 320, 1.2)
    b += rect(260, 560, 880, 22, "#8a6a3c") + rect(300, 580, 16, 130, "#4a3220") + rect(1060, 580, 16, 130, "#4a3220")
    b += b2_bowl(640, 556, .9) + b2_bowl(740, 556, .9, "#e8e0c8")
    # a glass of tea before the narrator
    b += rect(430, 536, 20, 24, "#e6eef4", 0, op(.85)) + rect(432, 544, 16, 14, "#a0501c")
    b += goryanchikov(470, 720, 1.1, 1, sit=True, chained=False, seat="#5a3e22", arm=[(22, 60), (60, 70)])
    b += pole(640, 720, 1.1, 1, sit=True, chained=False, seat="#5a3e22", moust="#1a1612", arm=[(20, 60), (50, 70)])
    # the lad with the string of kalachi
    b += convict(980, 850, 1.22, -1, hair="#c8a860", wide=.8, arm=[(30, 20), (50, -20)], arm2=[(-10, 60), (-6, 120)])
    b += "".join(ell(1040 + (i % 2) * 12, 560 + i * 30, 20, 12, "#c8923a") for i in range(3))
    b += convict(1330, 800, 1.1, -1, hair="#3a2a20", beard=("#3a2a20", 34), tilt=4) + convict(1470, 780, 1.0, -1, hair="#1a1410", moust="#1a1410")
    b += convict(1190, 830, 1.1, -1, hair="#b0602a")
    return b


# ---------------------------------------------------------------- the list for the master
SCENES_2 = [
    ("I.2", 1, "201_gate_december", (lambda: H2.gate_december())),
    ("I.2", 5, "202_irtysh_barges", (lambda: H2.irtysh_barges())),
    ("I.2", 8, "203_morning_barrack", morning_barrack),
    ("I.2", 9, "204_kagan_quarrel", kagan_quarrel),
    ("I.2", 34, "205_kitchen_bread", kitchen_bread),
    ("I.2", 40, "206_abuse_in_kitchen", abuse_in_kitchen),
    ("I.2", 57, "207_askance_chest", askance_chest),
    ("I.2", 65, "208_akim_akimych", akim_akimych),
    ("I.2", 69, "209_workshop_fetters", workshop_fetters),
    ("I.2", 74, "210_major_trezorka", major_trezorka),
    ("I.2", 79, "211_bible_night", (lambda: H2.bible_night())),
    ("I.2", 80, "212_kalach_women", kalach_women),
    ("I.2", 89, "213_irtysh_shed", irtysh_shed),
    ("I.2", 100, "214_tea_table", (lambda: H2.tea_table())),
    ("I.2", 121, "215_gazin_talk", gazin_talk),
]

PART_ART_2 = {"I.2": "201_gate_december"}

FIGURES_2 = [
    {"part": "I.2", "after": 3, "art": "201_gate_december", "caption": "The prison gate in December", "caption_ru": "Острожные ворота в декабре"},
    {"part": "I.2", "after": 9, "art": "203_morning_barrack", "caption": "The first morning in the barrack", "caption_ru": "Первое утро в казарме"},
    {"part": "I.2", "after": 31, "art": "204_kagan_quarrel", "caption": "“A kagan!”", "caption_ru": "«Каган!»"},
    {"part": "I.2", "after": 66, "art": "208_akim_akimych", "caption": "Akim Akimych tells his story", "caption_ru": "Аким Акимыч рассказывает свою историю"},
    {"part": "I.2", "after": 75, "art": "210_major_trezorka", "caption": "The Major and his poodle Trezorka", "caption_ru": "Майор и его пудель Трезорка"},
    {"part": "I.2", "after": 100, "art": "212_kalach_women", "caption": "The kalach-women in the workshop", "caption_ru": "Калачницы в мастерской"},
    {"part": "I.2", "after": 115, "art": "214_tea_table", "caption": "Tea in the convict kitchen", "caption_ru": "Чай в острожной кухне"},
]

#!/usr/bin/env python3
"""Cathedral Folk, block 8 (II.9 - III.3): Termosesov at Bizyukina's, the night talk with the prince, Danilka's petition, the rout at the police chief's: the illustrations."""
from leskov_common import *

try:
    import art_8h as H
except ImportError:
    H = None

NIGHTWIN = ("#0e1230", "#2a2c58")
ROBE = "#6a3a56"       # Termosesov's dressing-jacket
PRINCE_JACKET = "#efe9dc"


# ---------------------------------------------------------------- helpers
def b8_lean(inner, x, y, deg):
    return f'<g transform="rotate({deg} {x} {y})">{inner}</g>'


def b8_room(day=True, lit=False, seed=3, col="#9a8e70", stripe="#8a7e60", wx=1180, curtain="#6a3040", rugcol="#5a2a3c"):
    b = wall(col, stripe, "#3a251c", 660)
    b += window(wx, 110, 260, 340, ("#aebcc8", "#dce0dc") if day else NIGHTWIN, rain=False, seed=seed, curtain=curtain, garden=day)
    b += frame(150, 160, 190, 150, "#5a4a60") + frame(400, 180, 140, 110, "#4a5a50") + rug(760, 830, 700, rugcol)
    if lit:
        b += glow(800, 430, 700, "#ffc873", .3)
    return b


def b8_bedroom_night(seed=21):
    b = wall("#4a4258", "#40384e", "#2a1c18", 660) + window(1230, 110, 250, 330, NIGHTWIN, rain=False, seed=seed, curtain="#3a2a3a", garden=False)
    b += rug(800, 840, 700, "#3a2430") + glow(900, 480, 700, "#ffc873", .28)
    return b


def b8_door(x, y=170, w=200, h=490, col="#4a3024", open_=False):
    b = rect(x - 14, y - 14, w + 28, h + 14, "#2a1a14", 4)
    b += rect(x, y, w, h, "#1a1014") if open_ else rect(x, y, w, h, col) + rect(x + 22, y + 24, w - 44, h * .4, "#00000030") + rect(x + 22, y + h * .5, w - 44, h * .42, "#00000030") + circ(x + w - 24, y + h * .55, 8, GOLD)
    return b


def b8_plodomasov(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * 1.0, flip, **{**dict(coat="#4a5a48", hair="#e0dcd0", style="short", wide=1.2, tall=1.02), **k})


def b8_ermoshka(x, y, s=1.0, flip=1, **k):
    return child(x, y, s * 1.5, flip, col="#7a4a3a", hair="#8a6a3a", **k)


def b8_prince(x, y, s=1.0, flip=1, **k):
    """the tousle-headed prince seen from a distance in the study (Bornovolokov)."""
    return bornovolokov(x, y, s, flip, **k)


def b8_towel(x, y, s=1.0, flip=1):
    b = rect(-8, 0, 36, 190, "#f1ece0", 3) + rect(-8, 0, 36, 22, "#c8362c") + rect(-8, 150, 36, 22, "#c8362c")
    return g(b, x, y, s, flip)


def b8_chair(x, y, s=1.0, flip=1, col="#4a2e1c"):
    return chair(x, y, s, col, flip)


def b8_candle_stand(x, y, s=1.0):
    return g(rect(-44, -12, 88, 12, "#4a2e1c") + rect(-34, -130, 68, 120, "#5a3a24") , x, y, s) + candle(x, y - 128 * s, s * .9)


def b8_glasses(x, y, n=1, s=1.0):
    out = ""
    for i in range(n):
        out += g(rect(-9, -34, 18, 34, "#c8d8e0", 3) + rect(-11, -40, 22, 8, "#8a6a3a", 2), x + i * 36, y, s, 1)
    return out


# ================================================================ SCENES
def study_door_towel():
    b = b8_room(True, seed=5, col="#9a8e70", wx=1260)
    # the study door, open: the prince seen far inside
    b += b8_door(700, 160, 210, 500, open_=True) + rect(700, 160, 210, 500, "#6a5a48") + rect(715, 200, 180, 120, "#a8b8c4") + rect(700, 600, 210, 60, "#3a251c")
    b += b8_prince(805, 650, .62, -1, coat=PRINCE_JACKET, trousers="#8a8070", style="long", hair="#c8a860")
    b += rect(910, 150, 14, 510, "#2a1a14")
    # Bizyukina at the door, ear to it, now turned
    b += bizyukina(360, 820, 1.5, 1, arm=[(30, 30), (24, -34)])
    b += glow(1000, 500, 460, "#ffc873", .18)
    # Termosesov, open dressing-jacket, towel, shoving Ermoshka out by the ear
    b += termosesov(1000, 820, 1.5, 1, coat=ROBE, arm=[(60, 60), (128, 74)], arm2=[(-14, 66), (-24, 118)], shirt="#f1ece0")
    b += b8_towel(950, 590, .75, 1)
    b += b8_lean(b8_ermoshka(1260, 820, 1.2, 1, arm=[(10, 40), (26, 60)]), 1260, 820, -8)
    return b


def yes_on_the_sofa():
    b = b8_room(True, seed=7, col="#9a8e70", wx=1230)
    b += sofa(800, 740, 560, "#5a2e34")
    b += termosesov(610, 770, 1.35, 1, sit=True, coat=ROBE, arm=[(46, 54), (128, 44)], shirt="#f1ece0")
    b += bizyukina(1000, 770, 1.35, -1, sit=True, arm=[(20, 60), (84, 50)], arm2=[(0, 50), (30, 70)])
    b += g(table(0, 0, 220, 120, "#7a5a3a"), 1320, 760, 1) + lamp(1320, 665, .7, "#e0a04a", halo=False) + cup(1250, 668, 1.0)
    return b


def hanging_portraits():
    b = b8_room(True, seed=9, col="#a29a7c", stripe="#92896c", wx=1280)
    # wall with a row of hooks and framed portraits
    for i, fx in enumerate((590, 760, 930, 1090)):
        b += rect(fx, 130, 100, 130, GOLD, 4) + rect(fx + 8, 138, 84, 114, "#d8d0bc") + ell(fx + 50, 182, 24, 30, "#8a7a68") + path(f"M{fx+14} 250 Q{fx+50} 200 {fx+86} 250 Z", "#4a4a52")
        b += line(fx + 50, 130, fx + 50, 80, "#3a2a1c", 3)
    # a table with a pile of frames
    b += g(table(0, 0, 360, 130, "#7a5a3a"), 1280, 690, 1)
    for i in range(3):
        b += rect(1140 + i * 8, 640 - i * 18, 120, 24, GOLD, 3) + rect(1146 + i * 8, 644 - i * 18, 108, 16, "#d8d0bc")
    # Termosesov holds a portrait to his face, Bizyukina watches
    b += termosesov(700, 820, 1.55, 1, coat=ROBE, arm=[(26, 20), (44, -66)], arm2=[(10, 50), (20, 100)], shirt="#f1ece0")
    b += rect(722, 330, 90, 112, GOLD, 4) + rect(730, 338, 74, 96, "#d8d0bc") + ell(767, 376, 20, 26, "#8a7a68") + path("M734 430 Q767 392 800 430 Z", "#4a4a52")
    b += bizyukina(1000, 820, 1.5, -1, arm=[(30, 56), (70, 30)])
    return b


def name_the_enemies():
    b = b8_room(False, lit=True, seed=11, col="#6e5a54", stripe="#5e4a46", wx=1260, curtain="#5a2a34", rugcol="#4a2230")
    b += lamp(380, 650, .9, "#d8904a", halo=True)
    b += g(table(0, 0, 320, 120, "#6a4a30"), 380, 700, 1)
    b += bizyukina(760, 830, 1.55, 1, arm=[(26, 50), (56, 0)], arm2=[(10, 46), (36, 18)], dress="#b0384a")
    b += termosesov(1090, 830, 1.55, -1, coat=ROBE, arm=[(-18, 36), (-26, -52)], arm2=[(12, 60), (22, 108)], shirt="#f1ece0")
    b += circ(1052, 395, 14, SKIN)
    return b


def guest_room_night():
    b = b8_bedroom_night()
    # bed with the prince under a plaid
    inner = bed(0, 0, 1.0, "#5a4a66", "#e6dfcf") + ell(-100, -162, 54, 22, "#f4efe2")
    inner += head(-92, -192, "#c8a860", "short") + ell(-118, -150, 50, 22, PRINCE_JACKET)
    inner += path("M-60 -140 C-20 -170 140 -170 170 -140 L170 -86 L-60 -86 Z", "#5a4a66")
    b += g(inner, 480, 790, 1.7, 1)
    b += g(sofa(0, 0, 360, "#4a3a2a"), 1250, 800, 1) + g(rect(-160, -150, 320, 10, "#e6dfcf") , 1250, 800, 1)
    b += g(table(0, 0, 150, 100, "#5a4a3a"), 990, 750, 1) + candle(990, 676, 1.1)
    b += b8_lean(termosesov(740, 830, 1.55, -1, coat="#1a1a22", arm=[(-20, 70), (-34, 110)], arm2=[(-12, 66), (4, 110)], tilt=14, shirt="#f1ece0"), 740, 830, -14)
    return b


def b8_bed_back():
    return rect(420, 430, 30, 370, "#4a2e1c") + rect(450, 640, 680, 160, "#e6dfcf", 14) + ell(540, 520, 100, 40, "#f4efe2") + rect(1100, 560, 28, 240, "#4a2e1c")


def b8_bed_quilt(x0=560):
    return path(f"M{x0-40} 590 C{x0-20} 520 {x0+80} 500 {x0+250} 504 C{x0+450} 508 {x0+520} 530 {x0+545} 600 L{x0+545} 800 L{x0-40} 800 Z", "#5a4a66") + rect(x0 - 40, 590, 585, 14, "#7a6a88", 4)


def grey_wolf():
    b = b8_bedroom_night(23)
    b += b8_bed_back()
    b += man(580, 650, 1.35, 1, sit=True, coat=PRINCE_JACKET, trousers="#d8d0c0", hair="#c8a860", style="short", wide=.8, arm=[(26, 70), (60, 100)], arm2=[(8, 64), (22, 108)])
    b += b8_bed_quilt(560)
    b += termosesov(1010, 760, 1.35, -1, sit=True, coat=ROBE, arm=[(-60, 50), (-130, 52)], arm2=[(-30, 66), (-76, 90)], shirt="#f1ece0")
    b += g(table(0, 0, 130, 100, "#5a4a3a"), 1400, 760, 1) + candle(1400, 686, 1.2)
    return b


def lowing_cattle():
    b = b8_bedroom_night(25)
    b += b8_bed_back()
    b += man(580, 650, 1.35, 1, sit=True, coat=PRINCE_JACKET, trousers="#d8d0c0", hair="#c8a860", style="short", wide=.8, arm=[(14, -30), (14, -78)], arm2=[(-6, -20), (6, -70)], tilt=-6)
    b += b8_bed_quilt(560)
    b += g(sofa(0, 0, 420, "#4a3a2a"), 1260, 800, 1)
    b += g(table(0, 0, 110, 100, "#5a4a3a"), 1540, 780, 1) + candle(1540, 706, 1.2)
    b += termosesov(1280, 810, 1.4, -1, sit=True, coat="#1a1a22", arm=[(-20, -10), (-8, -70)], arm2=[(-14, 4), (-4, -64)], tilt=-16, shirt="#f1ece0")
    return b


def varnava_shoved_out():
    b = b8_room(True, seed=13, col="#a49a7c", stripe="#948a6c", wx=1250, curtain="#e8e0e0")
    b += rect(200, 100, 190, 160, "#c8b8c0") + rect(220, 120, 150, 120, "#7a8a6a")
    b += g(rect(-60, -190, 120, 190, "#7a4a3a", 4) + rect(-50, -180, 100, 170, "#c88a4a"), 300, 700, 1)
    b += b8_chair(1150, 790, 1.5, -1)
    b += g(table(0, 0, 220, 120, "#7a5a3a"), 1420, 700, 1) + lamp(1420, 606, .6, "#e0a04a", halo=False)
    b += bizyukina(680, 830, 1.6, 1, arm=[(52, 40), (96, 56)], arm2=[(44, 60), (88, 82)], dress="#a8283a")
    b += b8_lean(varnava(1000, 830, 1.5, 1, arm=[(-30, 20), (-60, -30)], arm2=[(-20, 30), (-50, 0)], tilt=10), 1000, 830, 10)
    return b


def reconciling_varnava():
    b = b8_room(True, seed=15, col="#9a8e70", wx=1260)
    b += sofa(780, 740, 560, "#5a2e34")
    b += termosesov(640, 770, 1.35, 1, sit=True, coat=ROBE, arm=[(46, 54), (120, 50)], arm2=[(30, 66), (110, 90)], shirt="#f1ece0", tilt=4)
    b += varnava(960, 770, 1.35, -1, sit=True, arm=[(24, 54), (60, 70)], arm2=[(6, 60), (40, 80)])
    b += b8_door(1360, 160, 200, 500, open_=False)
    b += bizyukina(1250, 830, 1.45, 1, arm=[(24, 50), (50, 40)])
    return b


def danilka_petition():
    b = wall("#6a6250", "#5e5644", "#2a1c12", 660) + window(150, 140, 220, 280, ("#aebcc8", "#dce0dc"), rain=False, seed=17, curtain=None, garden=True)
    b += g(rect(-40, -120, 80, 120, "#4a3420") + rect(-30, -150, 60, 30, "#6a5a40"), 1450, 660, 1.2)
    b += danilka(900, 770, 1.9, 1, arm=[(-4, 40), (-8, 80)], arm2=[(-4, 40), (-6, 76)])
    b += g(table(0, 0, 420, 140, "#7a5a3a"), 880, 640, 1) + paper_sheet(860, 625, 130, 70, -3) + g(rect(-6, -40, 12, 40, "#2a1a14") + rect(0, -60, 3, 24, "#f1ece0"), 930, 636, 1)
    b += b8_chair(560, 770, 1.3, 1)
    b += varnava(560, 770, 1.3, 1, sit=True, arm=[(40, 60), (80, 70)], arm2=[(20, 50), (60, 80)], tilt=6)
    b += termosesov(1200, 830, 1.6, -1, coat="#22222a", arm=[(-30, 50), (-100, 80)], arm2=[(-14, 56), (-60, 24)], tilt=-4)
    return b


def danilka_kicked_out():
    b = sky("day") + hill(520, "#7a8a6a", 31, 20) + grass(560, ("#6a8a48", "#4e7a30"), 5, 60)
    # the porch on the left, with the open door
    b += rect(0, 220, 520, 440, "#c8b88c") + rect(0, 200, 540, 40, "#8a5a3a") + rect(0, 640, 560, 30, "#9a7a54") + rect(60, 360, 130, 150, "#2a2430") + rect(220, 270, 150, 370, "#2a1a14") + rect(230, 280, 130, 360, "#e8b050", e=op(.75))
    b += rect(540, 600, 20, 120, "#6a5236") + rect(0, 660, 640, 18, "#7a5a3a")
    # hen-coop built against the porch
    b += rect(560, 560, 200, 130, "#9a7a4a") + path("M545 565 L660 505 L775 565 Z", "#5a4430") + rect(610, 620, 54, 70, "#2a1a14") + rect(556, 690, 210, 10, "#4a3420")
    b += fence(800, 1600, 700)
    b += termosesov(330, 700, 1.4, 1, coat="#22222a", arm=[(40, 40), (90, 90)], arm2=[(-8, 60), (4, 112)], shirt="#efe9dc")
    b += varnava(120, 700, 1.2, 1, arm=[(30, 20), (50, -40)], arm2=[(18, 30), (40, -20)])
    # Danilka flies over the coop, then lands in the grass
    b += b8_lean(danilka(930, 540, 1.1, 1), 930, 540, 70)
    b += danilka(1240, 830, 1.3, 1, arm=[(20, 40), (44, 76)])
    b += "".join(ell(600 + i * 70, 520 + (i * 53) % 40, 22, 8, "#f6f0e0", op(.7)) for i in range(5))
    b += ell(980, 800, 28, 18, "#c8a070") + ell(1000, 790, 14, 10, "#c8a070")
    return b


def tuberozov_tuganov():
    b = b8_room(False, lit=True, seed=19, col="#8e8266", stripe="#7e7258", wx=1300, curtain="#5a3a30", rugcol="#4a2a34")
    b += sofa(780, 735, 600, "#4a2a30")
    b += tuberozov(540, 790, 1.3, 1, sit=True, arm=[(60, 56), (110, 40)], arm2=[(30, 70), (70, 80)], tilt=0)
    b += tuganov(1050, 790, 1.3, -1, sit=True, arm=[(30, 50), (50, 20)], arm2=[(10, 70), (60, 90)], tilt=-5)
    b += g(table(0, 0, 240, 120, "#7a5a3a"), 780, 770, 1) + b8_glasses(720, 770, 2) + lamp(1440, 690, .9, "#e0a04a", halo=True)
    return b


def rout_blessing():
    b = b8_room(False, lit=True, seed=21, col="#928264", stripe="#827254", wx=1330, curtain="#5a3a30", rugcol="#4a2a34")
    b += rect(0, 0, 0, 0, "none")
    # sofa with Tuganov and Tuberozov, small table
    b += sofa(380, 740, 520, "#4a2a30")
    b += tuganov(300, 790, 1.15, 1, sit=True, arm=[(20, 70), (40, 100)])
    b += tuberozov(470, 790, 1.2, 1, sit=True, arm=[(50, 40), (96, 4)], arm2=[(20, 70), (50, 90)])
    b += g(table(0, 0, 200, 110, "#7a5a3a"), 380, 780, 1)
    # the others on chairs
    b += b8_chair(1090, 790, 1.4, -1) + zakhary(1090, 790, 1.4, -1, sit=True, arm=[(-20, 60), (-30, 100)])
    b += b8_chair(1250, 790, 1.4, -1) + daryanov(1250, 790, 1.25, -1, sit=True)
    b += b8_chair(1410, 790, 1.4, -1) + b8_plodomasov(1410, 790, 1.2, -1, sit=True)
    b += g(chair(0, 0, 1.4, "#6a3a30", 1), 1190, 0, 1) if False else ""
    b += g(rect(-50, -120, 100, 20, "#6a3a30", 8) + rect(-50, -220, 100, 100, "#6a3a30", 10), 930, 760, 1.2)
    b += akhilla(930, 830, 1.15, -1, arm=[(-10, 40), (-20, 60)])
    b += b8_lean(termosesov(720, 830, 1.35, -1, arm=[(-54, 80), (-92, 90)], arm2=[(-30, 70), (-70, 90)], tilt=8), 720, 830, -16)
    b += varnava(1540, 830, 1.0, -1) + bizyukina(1450, 830, 0.001, -1) if False else ""
    return b


def pure_russian_blood():
    b = b8_room(False, lit=True, seed=23, col="#8e8266", stripe="#7e7258", wx=1300, curtain="#5a3a30", rugcol="#4a2a34")
    b += sofa(760, 740, 560, "#4a2a30")
    b += tuganov(620, 790, 1.35, 1, sit=True, arm=[(50, 50), (90, 20)], arm2=[(20, 70), (60, 80)])
    b += tuberozov(900, 790, 1.3, -1, sit=True, arm=[(-20, 70), (-40, 90)], arm2=[(-10, 60), (-30, 100)], tilt=-3)
    b += b8_chair(1200, 790, 1.4, -1) + zakhary(1200, 790, 1.5, -1, sit=True, arm=[(-30, 40), (-50, 14)], tilt=-12)
    b += akhilla(1450, 830, 1.2, -1, arm=[(-30, 40), (-50, 14)])
    b += g(table(0, 0, 200, 110, "#7a5a3a"), 760, 780, 1) + lamp(1050, 700, .8, "#e0a04a", halo=True)
    b += circ(1148, 505, 6, "#e8e0d0", op(.8))
    return b


def faith_a_luxury():
    b = b8_room(False, lit=True, seed=25, col="#8a7e62", stripe="#7a6e54", wx=1300, curtain="#5a3a30", rugcol="#4a2a34")
    b += sofa(1080, 735, 560, "#4a2a30")
    b += varnava(380, 830, 1.5, 1, arm=[(50, 20), (90, -50)], arm2=[(10, 70), (22, 112)])
    b += tuberozov(800, 800, 1.45, -1, sit=True, arm=[(-20, 70), (-60, 56)], arm2=[(-26, 50), (-44, 12)], tilt=4)
    b += tuganov(1200, 800, 1.3, -1, sit=True, arm=[(-10, 60), (-30, 80)], arm2=[(0, 70), (-20, 96)])
    b += akhilla(1500, 830, 1.2, -1, arm=[(-30, 20), (-60, -40)])
    b += circ(852, 480, 20, "#c0603c", op(.25))
    return b


# ---------------------------------------------------------------- Haiku (no people)
_NOP = ["archpriest_house_night", "bizyukina_rooms_dressed", "pen_on_the_floor", "dusk_to_police_chief", "bishop_dinner_table"]
if H is not None:
    for _n in _NOP:
        globals()[_n] = getattr(H, _n)


_SC = [
    ("II.9", 1, "801_study_door_towel", "study_door_towel"),
    ("II.9", 6, "802_yes_on_the_sofa", "yes_on_the_sofa"),
    ("II.9", 25, "803_hanging_portraits", "hanging_portraits"),
    ("II.9", 52, "804_name_the_enemies", "name_the_enemies"),
    ("II.10", 1, "805_guest_room_night", "guest_room_night"),
    ("II.10", 30, "806_grey_wolf", "grey_wolf"),
    ("II.10", 48, "807_archpriest_house_night", "archpriest_house_night"),
    ("II.10", 66, "808_lowing_cattle", "lowing_cattle"),
    ("II.11", 1, "809_bizyukina_rooms_dressed", "bizyukina_rooms_dressed"),
    ("II.11", 25, "810_varnava_shoved_out", "varnava_shoved_out"),
    ("II.12", 10, "811_reconciling_varnava", "reconciling_varnava"),
    ("II.12", 36, "812_danilka_petition", "danilka_petition"),
    ("II.12", 65, "813_pen_on_the_floor", "pen_on_the_floor"),
    ("II.12", 82, "814_danilka_kicked_out", "danilka_kicked_out"),
    ("II.13", 1, "815_dusk_to_police_chief", "dusk_to_police_chief"),
    ("III.1", 1, "816_tuberozov_tuganov", "tuberozov_tuganov"),
    ("III.2", 1, "817_rout_blessing", "rout_blessing"),
    ("III.3", 1, "818_pure_russian_blood", "pure_russian_blood"),
    ("III.3", 19, "819_bishop_dinner_table", "bishop_dinner_table"),
    ("III.3", 40, "820_faith_a_luxury", "faith_a_luxury"),
]
SCENES_8 = [(p, q, n, globals()[f]) for p, q, n, f in _SC if f not in _NOP or H is not None]

PART_ART_8 = {"II.9": "803_hanging_portraits", "II.10": "806_grey_wolf", "II.11": "809_bizyukina_rooms_dressed", "II.12": "812_danilka_petition",
              "II.13": "815_dusk_to_police_chief", "III.1": "816_tuberozov_tuganov", "III.2": "817_rout_blessing", "III.3": "818_pure_russian_blood"}

FIGURES_8 = [
    {"part": "II.9", "after": 30, "art": "803_hanging_portraits", "caption": "Termosesov hangs the ministers' portraits on Bizyukina's wall", "caption_ru": "Термосесов развешивает портреты министров на стене у Бизюкиной"},
    {"part": "II.10", "after": 36, "art": "806_grey_wolf", "caption": "The Grey Wolf whispers to his Ivan Tsarevich", "caption_ru": "Серый Волк нашёптывает своему Иван-царевичу"},
    {"part": "II.12", "after": 56, "art": "812_danilka_petition", "caption": "Danilka is made to sign the petition", "caption_ru": "Данилку заставляют подписать жалобу"},
    {"part": "III.2", "after": 8, "art": "817_rout_blessing", "caption": "Termosesov asks the archpriest's blessing at the police chief's party", "caption_ru": "Термосесов просит благословения у протопопа на вечере у исправника"},
    {"part": "III.3", "after": 49, "art": "820_faith_a_luxury", "caption": "Tuberozov and the teacher quarrel about faith", "caption_ru": "Спор Туберозова с учителем о вере"},
]

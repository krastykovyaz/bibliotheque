#!/usr/bin/env python3
"""Notes from the House of the Dead, block 11 (II.2, the hospital continued): the pictures with people (the Haiku module art_11h has the empty places)."""
import json, os
from dead_common import *
try:
    import art_11h as HK
except ImportError:
    HK = None

GOWN, GOWN2 = "#cfcabd", "#b9b4a6"


def b11_ward(night=False, win=True, seed=4):
    """hospital ward back wall: whitewash, green dado, barred windows, floor"""
    wall_c = "#2a2a38" if night else "#e4ddcc"
    b = rect(0, 0, W, 640, wall_c) + rect(0, 0, W, 90, "#00000018") + rect(0, 470, W, 170, "#5f7566" if not night else "#222c2c")
    b += rect(0, 466, W, 6, "#00000030") + vgrad(0, 640, W, 260, "#6a5238" if not night else "#2a1e18", "#2c2018")
    b += "".join(line(800 + (x - 800) * .5, 640, x, 900, "#00000030", 3) for x in range(-400, 2100, 150))
    if win:
        for x in (150, 700, 1250):
            b += window_barred(x, 130, 200, 170, night)
            if not night:
                b += g(path("M0 0 L260 560 L-60 560 Z", "#fff6d8", None, 0, op(.16)), x + 100, 300)
    return b


def b11_bed(x, y, w=420, blanket="#8a8c86", flip=1):
    """an iron hospital bed seen from the side, its mattress and a blanket; (x, y) = floor"""
    return g(rect(-w / 2, -60, 12, 60, "#3a3a40") + rect(w / 2 - 12, -60, 12, 60, "#3a3a40") + rect(-w / 2, -92, w, 34, "#e8e2d2", 8) + rect(-w / 2 + 30, -100, w - 60, 32, blanket, 10) +
             ell(-w / 2 + 60, -112, 52, 16, "#f2eee2") + rect(-w / 2 - 6, -150, 12, 96, "#3a3a40") + rect(-w / 2 - 6, -150, 60, 8, "#3a3a40"), x, y, 1, flip)


def b11_patient_sit(x, y, s=1.0, flip=1, **k):
    return convict(x, y, s, flip, chained=False, **{**dict(coat=GOWN, trousers=GOWN2, sit=True), **k})


def b11_patient_lie(x, y, w=300, face=1):
    """a man lying in bed under a blanket; (x, y) = top of the mattress; head at left"""
    b = ell(0, -6, w / 2, 26, "#8a8c86") + ell(-w / 2 + 40, -34, 44, 14, "#f2eee2")
    b += circ(-w / 2 + 40, -48, 30, SKIN) + path(f"M{-w/2+14} -58 Q{-w/2+40} -92 {-w/2+68} -60 Z", "#3a2a1a") + circ(-w / 2 + 30, -48, 3, "#2a1a14") + circ(-w / 2 + 50, -48, 3, "#2a1a14")
    return g(b, x, y, 1, face)


def b11_vignette_warm(c="#ffcc66", o=.25):
    return rect(0, 0, W, H, c, 0, op(o))


# ---------------------------------------------------------------- 1101 the house-doctor on his rounds
def doctor_rounds():
    b = b11_ward()
    b += glow(560, 450, 500, "#fff4d0", .25)
    b += b11_bed(220, 700, 380) + b11_bed(1330, 700, 380, flip=-1) + b11_bed(780, 590, 300)
    b += b11_patient_sit(260, 735, 1.1, 1, hair="#3a2a1a")
    b += b11_patient_sit(1280, 735, 1.1, -1, hair="#5a4020", beard=("#5a4020", 30))
    # centre: the doctor bends toward a patient sitting on a bed
    b += b11_bed(800, 800, 460, "#7a8470")
    b += b11_patient_sit(740, 830, 1.2, 1, hair="#2a1e16", arm=[(10, 60), (40, 100)])
    b += doctor(1030, 890, 1.35, -1, arm=[(-10, 70), (-60, 104)], arm2=[(-8, 62), (4, 112)], tilt=-4)
    b += feldsher_note()
    return b


def feldsher_note():
    # a stool with a medicine bottle and the sick-sheet board
    return rect(1250, 800, 70, 70, "#5a3e22", 4) + rect(1262, 770, 20, 32, "#3a6a50", 4) + rect(1292, 780, 18, 22, "#d8c8a0", 3)


# ---------------------------------------------------------------- 1103 "isn't it time, eh?"
def spare_stitches():
    b = b11_ward()
    b += b11_bed(260, 690, 400) + b11_patient_lie(260, 590, 300) + b11_bed(1400, 690, 380, flip=-1)
    b += b11_bed(790, 800, 520, "#7a8470") + b11_patient_lie(790, 705, 340)
    # the lying convict has one hand under the cheek, the doctor leans over shyly, blushing
    b += doctor(1140, 880, 1.4, -1, arm=[(-30, 60), (-70, 98)], tilt=-8)
    b += glow(1050, 450, 260, "#ffd890", .18)
    b += b11_patient_sit(1420, 750, 1.1, -1, hair="#3a2a1a") + convict(150, 880, .9, 1, chained=False, coat=GOWN, trousers=GOWN2)
    # the sick-sheet on the wall
    b += rect(930, 340, 90, 120, "#f1ead6", 4) + "".join(line(942, 360 + i * 18, 1008, 360 + i * 18, "#8a8272", 3) for i in range(5))
    return b


# ---------------------------------------------------------------- 1104 the chief doctor's round
def chief_doctor_round():
    b = b11_ward()
    b += b11_bed(300, 720, 440) + b11_bed(1300, 720, 440, flip=-1)
    b += b11_patient_lie(300, 622, 320) + b11_patient_sit(1340, 750, 1.12, -1, hair="#2a2a2a", beard=("#2a2a2a", 28))
    b += b11_bed(800, 820, 460, "#7a8470") + b11_patient_lie(800, 722, 330)
    b += doctor(1130, 890, 1.45, -1, beard=("#6a6a6a", 28), hair="#6a6a6a", arm=[(-14, 74), (-72, 94)])
    b += doctor(1320, 890, 1.3, -1, hair="#3a2a1a", beard=None) + doctor(1460, 890, 1.25, -1, hair="#7a5a3a", beard=("#7a5a3a", 20))
    b += sergeant(1540, 890, 1.1, -1, coat="#e0dccf", trousers="#4a4a50", moust=None)
    b += glow(1130, 450, 300, "#fff0c0", .2)
    return b


# ---------------------------------------------------------------- 1105 the lime at night
def lime_at_night():
    b = b11_ward(night=True, win=False)
    b += rect(220, 130, 200, 170, "#1a2236", 0) + window_barred(220, 130, 200, 170, True) + window_barred(1240, 130, 200, 170, True)
    b += tallow(800, 640, 1.5) + rect(780, 640, 40, 120, "#4a3828") + rect(740, 748, 120, 10, "#3a2c20")
    b += b11_bed(300, 800, 480, "#4a4a50") + b11_patient_lie(300, 700, 340)
    b += b11_bed(1330, 800, 480, "#4a4a50", flip=-1) + b11_patient_lie(1330, 700, 340, -1)
    # the young soldier sits up, rubbing his eyes with a lime-white finger, lit from below by the candle
    b += b11_bed(790, 800, 360, "#555058")
    b += b11_patient_sit(800, 815, 1.15, 1, hair="#3a2a1a", arm=[(30, 70), (34, 14)])
    b += glow(800, 560, 280, "#ffbf5a", .3)
    # a watchful neighbour with half-open eyes
    b += convict(1010, 890, 1.0, -1, chained=False, coat="#3a3a40", trousers="#2a2a30", sit=False, tilt=6) if False else ""
    b += circ(1000, 520, 18, "#ffcc99", op(.0))
    return b


# ---------------------------------------------------------------- 1107 Alexander laughing on the plank-bed
def alexandra_tale():
    b = barrack_wall("#7a6a52", 640) + window_barred(1180, 160, 170, 130, True)
    b += plank_bed(800, 700, 1100) + plank_bed(260, 540, 520) + plank_bed(1380, 560, 400)
    b += tallow(1240, 520, 1.3) + tallow(400, 420, 1.0) + glow(900, 450, 600, "#ffc060", .22)
    # the narrator (sitting on his plank-bed, listening) and Alexander, a small merry Kalmyk of 45
    b += goryanchikov(1050, 730, 1.25, -1, sit=True, chained=True, arm=[(-30, 70), (-50, 110)])
    b += tatar(560, 746, 1.15, 1, sit=True, hair="#0e0c0c", moust="#0e0c0c", wide=1.1, tall=.92, arm=[(30, 54), (70, 20)], arm2=[(-10, 60), (14, 100)])
    # eyes squeezed: nothing more to do; others in the background asleep or playing
    b += convict(1470, 880, 1.0, -1, sit=False, hair="#3a2a1a") + convict(190, 880, 1.0, 1, hair="#5a4020", beard=("#5a4020", 24))
    b += rect(0, 0, W, H, "#1a1030", 0, op(.12))
    return b


# ---------------------------------------------------------------- 1108 M-tsky
def mtsky_hatred():
    b = b11_ward(win=False)
    b += rect(620, 100, 360, 300, "#c8d6e4") + rect(620, 100, 360, 300, "none", 0, 'stroke="#4a3a2c" stroke-width="14"') + "".join(rect(620 + 90 * k - 3, 100, 6, 300, "#1a1a1e") for k in (1, 2, 3)) + rect(620, 244, 360, 6, "#1a1a1e")
    b += rect(0, 0, W, H, "#1a1818", 0, op(.16))
    # M-tsky (a Polish nobleman) shown close, from the chest up, face red, eyes hard; the narrator turned away in profile
    b += pole(1100, 1250, 2.6, -1, hair="#1a1612", moust="#1a1612", arm=[(24, 80), (60, 130)])
    b += goryanchikov(330, 1150, 2.2, 1, arm=[(10, 70), (20, 110)], tilt=4)
    b += glow(1000, 420, 220, "#ff6a40", .16)
    return b


# ---------------------------------------------------------------- 1109 the lieutenant along the ranks
def zherebyatnikov_ranks():
    b = sky_winter(h=520) + rect(0, 380, W, 40, "#9aa0ac", 0, op(.5))
    b += palisade(0, W, 470, 230, "#4a3a2c", 5) + snow_ground(470)
    b += rect(0, 470, W, 430, "#d8e0ea", 0, op(.0))
    # two rows of soldiers with rods, receding; seen from the side
    for k, (x, s, y) in enumerate(((140, .7, 560), (300, .78, 600), (470, .86, 640), (660, .95, 690), (880, 1.04, 740), (1120, 1.14, 800), (1400, 1.26, 870))):
        b += soldier(x, y, s, 1, coat="#6a6a60") + g(line(30, -330, 90, -250, "#5a3a22", 8), x, y, s)
    for k, (x, s, y) in enumerate(((90, .66, 530), (250, .73, 570), (420, .8, 612), (610, .88, 660), (820, .98, 708), (1060, 1.08, 770), (1330, 1.2, 840))):
        pass
    # the stout rosy lieutenant strolls, hands behind back, smug, in the foreground
    b += man(1080, 900, 1.5, -1, coat="#2a3450", trousers="#1e2236", hair="#7a5a3a", style="short", moust="#7a5a3a", wide=1.9, tall=.98, chain=True, arm=[(-10, 60), (-24, 98)])
    b += circ(1068, 540, 6, "#e88a7a", op(.0))
    b += convict(300, 900, 1.45, 1, chained=True, sit=False, hair="#3a2a1a") + convict(120, 880, 1.3, 1, chained=True, hair="#5a4020")
    b += snowfall(6, 60, .6)
    return b


# ---------------------------------------------------------------- 1110 "have mercy, be a father to me"
def have_mercy():
    b = sky_winter(h=560) + palisade(0, W, 520, 210, "#4a3a2c", 7) + snow_ground(520)
    b += g(rect(-70, -120, 140, 120, "#4a3828") + rect(-90, -130, 180, 14, "#3a2c20"), 1400, 700)
    # soldiers with rifles at the back, the supplicant in the foreground, shirt open, hands tied before him, kneeling-bowed
    b += soldier(240, 640, .9, 1) + soldier(420, 650, .92, 1)
    b += convict(520, 890, 1.45, 1, chained=True, coat="#c8c2b4", trousers=CONVT, hair="#3a2a1a", beard=("#3a2a1a", 22), tilt=-8, arm=[(60, 40), (30, 110)], arm2=[(40, 50), (24, 100)])
    # the lieutenant: fat, sentimental, hand on heart
    b += man(1030, 890, 1.55, -1, coat="#2a3450", trousers="#1e2236", hair="#7a5a3a", style="short", moust="#7a5a3a", wide=1.9, tall=.98, chain=True, arm=[(-30, 54), (-6, 22)], arm2=[(-10, 70), (-14, 120)], tilt=6)
    b += sergeant(1330, 890, 1.2, -1) + soldier(1500, 880, 1.2, -1)
    b += snowfall(9, 50, .5)
    return b


# ---------------------------------------------------------------- 1112 Lieutenant Smekalov at the window
def smekalov_window():
    b = rect(0, 0, W, H, "#c9b690")
    # the lieutenant's wooden house wall with a window, he sits within; the convict goes by in the yard
    b += rect(0, 0, W, 700, "#a88a5a") + "".join(rect(0, 40 + 80 * i, W, 5, "#00000028") for i in range(9))
    b += rect(380, 150, 520, 390, "#3a2c22", 6) + rect(400, 170, 480, 350, "#ffe2a0") + rect(634, 170, 12, 350, "#5a4a3a") + rect(400, 340, 480, 12, "#5a4a3a")
    b += glow(640, 380, 360, "#ffcc66", .35)
    b += man(640, 600, 1.55, 1, sit=True, seat="#6a4a2a", coat="#7a2a3a", trousers="#4a3030", hair="#9a7a4a", moust="#9a7a4a", wide=1.35, arm=[(40, 20), (50, 4)], arm2=[(30, 30), (60, 0)]) if False else ""
    b += man(660, 700, 1.4, 1, coat="#7a2a3a", trousers="#4a3030", hair="#9a7a4a", style="short", moust="#9a7a4a", wide=1.35, arm=[(40, 40), (60, -6)], arm2=[(30, 70), (60, 38)])
    b += rect(560, 520, 240, 40, "#5a3e22") + samovar(480, 520, .8) + cup(720, 520, 1.1)
    b += path("M706 330 C720 300 700 280 720 250", "none", "#ffffff", 5, op(.5))
    b += rect(350, 540, 580, 26, "#6a4a2a") + rect(0, 700, W, 200, "#d8dee6") + ell(800, 780, 900, 70, "#c4cedc", op(.5))
    b += convict(1230, 880, 1.45, -1, chained=True, arm=[(14, 60), (20, 30)], hair="#3a2a1a") + convict(1470, 860, 1.25, -1, chained=True, hair="#5a4020")
    b += g(ell(0, 0, 36, 10, "#5a5650"), 1070, 830)
    b += snowfall(12, 40, .5)
    return b


# ---------------------------------------------------------------- 1113 "a soul of a man!"
def good_old_lieutenant():
    b = barrack_wall("#7a6a52", 640) + window_barred(80, 150, 170, 130, True) + window_barred(1350, 150, 170, 130, True)
    b += plank_bed(300, 700, 700) + plank_bed(1300, 700, 700)
    b += tallow(800, 640, 1.8) + rect(760, 640, 80, 180, "#4a3828") + rect(700, 800, 200, 14, "#3a2c20") + glow(800, 560, 700, "#ffc060", .22)
    b += akim(430, 735, 1.2, 1, sit=True, arm=[(30, 54), (50, 30)]) + petrov(1170, 745, 1.25, -1, sit=True, arm=[(-30, 70), (-30, 30)])
    b += baklushin(620, 890, 1.35, 1, arm=[(30, 60), (60, 30)], arm2=[(-14, 40), (6, 12)]) + sirotkin(960, 890, 1.35, -1, arm=[(18, 70), (30, 112)])
    b += convict(1420, 880, 1.15, -1, hair="#5a4020", beard=("#5a4020", 30)) + convict(190, 880, 1.15, 1, hair="#3a2a1a")
    b += rect(0, 0, W, H, "#1a1030", 0, op(.1))
    return b


_PLAN = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "plan_11.json")))


def _fn(p):
    if p["people"]:
        return globals()[p["func"]]
    return getattr(HK, p["func"], None) if HK else None


SCENES_11 = [(p["part"], p["paragraph"], p["name"], _fn(p)) for p in _PLAN if _fn(p) is not None]

PART_ART_11 = {"II.2": "1107_alexandra_tale"}

FIGURES_11 = [
    {"part": "II.2", "after": 1, "art": "1101_doctor_rounds", "caption": "The young house-doctor on his morning round of the ward", "caption_ru": "Молодой ординатор на утреннем обходе палаты"},
    {"part": "II.2", "after": 2, "art": "1105_lime_at_night", "caption": "At night he rubbed his eyes with lime", "caption_ru": "Ночью он тер глаза известкой"},
    {"part": "II.2", "after": 3, "art": "1107_alexandra_tale", "caption": "Alexander tells of his four thousand sticks", "caption_ru": "Александр рассказывает о своих четырех тысячах"},
    {"part": "II.2", "after": 5, "art": "1110_have_mercy", "caption": "“Your honour, be a father to me!”", "caption_ru": "«Ваше благородие, будьте отцом родным!»"},
    {"part": "II.2", "after": 27, "art": "1112_smekalov_window", "caption": "The kind Lieutenant Smekalov at his window", "caption_ru": "Добрейший поручик Смекалов у своего окна"},
]

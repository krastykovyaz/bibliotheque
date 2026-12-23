#!/usr/bin/env python3
"""Notes from the House of the Dead, block 17 (II.9-II.10): the escape of Kulikov and A-v, the release."""
from dead_common import *
try:
    import art_17h as H
except ImportError:
    H = None

CAP = "#5a5650"


def b17_a(x, y, s=1.0, flip=1, **k):      # A-v: young, sly, dark, moustached
    return convict(x, y, s, flip, **{**dict(hair="#2a1c14", moust="#2a1c14", wide=.9, tall=1.0), **k})


def b17_kulikov(x, y, s=1.0, flip=1, **k):   # Kulikov: strong, middle-aged, grey-streaked beard
    return convict(x, y, s * 1.02, flip, **{**dict(hair="#4a3a2a", beard=("#6a5a48", 22), wide=1.25, tall=1.02), **k})


def b17_shilkin(x, y, s=1.0, flip=1, **k):   # Shilkin: puny, haggard
    return convict(x, y, s * .94, flip, **{**dict(hair="#7a6a54", wide=.7, tall=.97, apron=True), **k})


def b17_koller(x, y, s=1.0, flip=1, **k):
    return soldier(x, y, s, flip, **{**dict(hair="#1a1612", moust="#1a1612", wide=1.05, tall=1.05, coat="#5a5a52"), **k})


def b17_mametka(x, y, s=1.0, flip=1, **k):
    return tatar(x, y, s * .86, flip, **{**dict(hair="#0e0c0c", wide=.9, tall=.9, coat="#8a6a4a"), **k})


def b17_sushilov(x, y, s=1.0, flip=1, **k):
    return convict(x, y, s * .94, flip, **{**dict(hair="#6a5236", wide=.8, tall=.96), **k})


def b17_ground(y, a="#d4dbe6", b="#b9c4d4"):
    return rect(0, y, W, 900 - y, a) + ell(800, y + 90, 950, 110, b, op(.5))


def b17_shadow(x, y, w=60):
    return ell(x, y, w, 9, "#000", op(.22))


def b17_pal(y=650, col="#4a3a2c", h=330, seed=4):
    return palisade(-20, W + 30, y, h, col, seed)


# ---------------------------------------------------------------- 1702 snow work party
def snow_work_party():
    b = sky_winter() + b17_pal(560, h=300) + snow_ground(560, 7)
    b += rect(80, 330, 440, 240, "#8a7a62") + path("M60 336 L300 250 L540 336 Z", "#5a4a3a") + "".join(rect(x, 400, 50, 56, "#2a2a32") for x in (130, 260, 390))
    b += snowfall(3, 50, .6)
    for i, (x, y, f) in enumerate(((420, 760, 1), (700, 700, -1), (950, 790, 1), (1180, 720, -1), (1380, 780, 1))):
        c = (convict, akim, petrov, sirotkin, convict)[i]
        shov = line(x + 40 * f, y - 40, x + 100 * f, y - 150, "#6a4a2a", 8) + path(f"M{x+88*f} {y-150} l{34*f} -8 l6 30 l{-34*f} 6 Z", "#9a9aa2")
        b += b17_shadow(x, y + 4) + c(x, y, 1.15, f, arm=[(24 * f, 50), (60 * f, 96)], coat=CONV2 if i == 4 else CONV) + shov
    b += b17_shadow(300, 620, 40) + soldier(250, 630, .9, 1)
    b += ell(1000, 760, 120, 18, "#fff", op(.5)) + ell(560, 800, 140, 20, "#fff", op(.6))
    return b


# ---------------------------------------------------------------- 1704 whisper
def kulikov_av_whisper():
    b = sky_winter("#9bb0c8", "#dce2e8", "#f2e8d4", 520)
    b += rect(0, 360, W, 300, "#a89a82") + rect(0, 330, W, 40, "#7a6a52")
    for x in (120, 520, 920, 1320):
        b += rect(x, 400, 140, 190, "#4a3a2c") + rect(x + 10, 410, 120, 170, "#6a5238") + line(x + 70, 410, x + 70, 580, "#2a1a10", 4)
    b += rect(0, 640, W, 260, "#c9b896") + ell(800, 700, 800, 70, "#b5a584", op(.5))
    b += "".join(rect(x, 640 - 28, 90, 28, "#7a6a54") for x in (1250,)) + rect(1220, 590, 150, 52, "#5a4a36") + path("M1210 590 L1295 540 L1380 590 Z", "#3a2c20")
    b += b17_shadow(620, 800, 90) + b17_shadow(780, 800, 80)
    b += b17_kulikov(610, 800, 1.5, 1, arm=[(26, 70), (60, 38)]) + b17_a(790, 800, 1.45, -1, arm=[(26, 72), (50, 40)])
    b += b17_shadow(1100, 640, 40) + sergeant(1120, 650, .75, -1)
    return b


# ---------------------------------------------------------------- 1705 Koller on the rampart
def koller_rampart():
    b = vgrad(0, 0, W, 560, "#7fb0dc", "#bfd8ea", "#f4ead0") + glow(1250, 200, 380, "#fff4c8", .55)
    b += hill(470, "#a8b88a", 3, 14) + hill(540, "#8aa070", 5, 20)
    # the town on the hill
    b += path("M300 560 Q700 400 1100 560 Z", "#a89870")
    for hx, hy, hs in ((560, 470, .5), (700, 440, .55), (840, 470, .5), (930, 500, .4)):
        b += house(hx, hy, hs, wall_="#e4d8b8", roof="#6a4a3a")
    b += rect(740, 330, 30, 100, "#f0e8d0") + path("M732 334 L755 290 L778 334 Z", "#3f7a5a") + circ(755, 280, 6, "#d8b048")
    # earthen rampart + parapet
    b += path("M0 640 L0 600 Q500 560 1000 600 L1600 620 L1600 900 L0 900 Z", "#8a7a56") + path("M0 640 Q500 600 1000 640 L1600 660 L1600 900 L0 900 Z", "#a89868")
    b += tufts(3, 640, 880, 40, "#6a7a44") + rect(0, 760, W, 140, "#7a6a48")
    b += rect(1300, 540, 14, 160, "#4a3a2c") + rect(1180, 540, 14, 160, "#4a3a2c") + rect(1170, 520, 160, 22, "#5a4636")
    b += b17_shadow(880, 790, 70) + b17_koller(860, 800, 1.7, 1, arm=[(30, 60), (40, 10)])
    b += b17_shadow(480, 800, 70) + akim(460, 800, 1.25, 1, chained=True) if False else ""
    b += b17_shadow(430, 800, 60) + b17_kulikov(400, 805, 1.45, 1, arm=[(18, 70), (30, 100)])
    return b


# ---------------------------------------------------------------- 1706 workshop morning
def shilkin_morning():
    b = rect(0, 0, W, 640, "#a09078") + rect(0, 640, W, 260, "#4a3a2c") + path(f"M0 0 L{W} 0 L{W} 90 Q800 30 0 90 Z", "#6a5c48")
    b += window_barred(220, 150, 240, 190) + glow(340, 245, 300, "#ffe0a0", .45) + window_barred(1120, 150, 240, 190)
    b += stove(820, 640, 1.2)
    b += rect(60, 520, 400, 24, "#7a5a36") + rect(80, 544, 16, 100, "#4a3420") + rect(420, 544, 16, 100, "#4a3420")
    b += "".join(rect(120 + i * 70, 480, 18, 40, c) for i, c in enumerate(("#8a8a92", "#6a4a2a", "#8a8a92")))
    b += path("M1150 600 L1200 540 L1450 540 L1500 600 Z", "#5a4630") + rect(1160, 600, 330, 20, "#4a3822")
    b += glow(1000, 500, 500, "#ffe0a0", .2)
    # Kulikov and A-v leaving to the door, Shilkin and recruit remain
    b += rect(1380, 280, 150, 360, "#2a1e16") + rect(1396, 296, 118, 344, "#d6c8a4") + glow(1455, 460, 260, "#fff2c0", .6)
    b += b17_shadow(1250, 790, 60) + b17_kulikov(1230, 800, 1.45, -1, arm=[(-20, 70), (-48, 90)]) + b17_shadow(1380, 790, 60) + b17_a(1360, 800, 1.4, -1)
    b += b17_shadow(520, 800, 60) + b17_shilkin(500, 810, 1.45, 1, arm=[(20, 70), (50, 40)], arm2=[(-10, 70), (-10, 120)])
    b += b17_shadow(300, 800, 50) + sirotkin(280, 805, 1.25, 1, coat=CONV)
    return b


# ---------------------------------------------------------------- 1707 major
def major_sergeant_major():
    b = rect(0, 0, W, 600, "#c8b896") + rect(0, 600, W, 300, "#6a4a30") + path(f"M0 0 L{W} 0 L{W} 90 Q800 40 0 90 Z", "#a89a78")
    b += rect(520, 150, 200, 280, "#3a2c22") + rect(534, 164, 172, 252, "#6a8aaa") + line(620, 164, 620, 416, "#3a2c22", 6) + line(534, 290, 706, 290, "#3a2c22", 6)
    b += rect(900, 360, 460, 28, "#5a3a22") + rect(920, 388, 24, 220, "#4a2e1a") + rect(1320, 388, 24, 220, "#4a2e1a")
    b += rect(1000, 330, 90, 30, "#e8e0cc") + rect(1160, 320, 30, 40, "#2a2a2a") + candle(1280, 360, .6)
    b += rect(1200, 120, 240, 170, "#4a5a46") + rect(1210, 130, 220, 150, "#6a7a60")  # map/frame
    b += glow(620, 290, 400, "#fff0c8", .3)
    b += b17_shadow(1100, 780, 90) + major(1080, 790, 1.7, -1, arm=[(-40, 60), (-80, 20)], arm2=[(-10, 70), (-30, 110)])
    b += b17_shadow(470, 790, 60) + sergeant(450, 800, 1.55, 1, arm=[(20, 50), (60, -10)])
    return b


# ---------------------------------------------------------------- 1708 kitchen debate
def kitchen_debate():
    b = barrack_wall("#8a7a62", 650) + window_barred(1150, 190, 220, 160, True) + stove(260, 650, 1.1)
    b += glow(800, 330, 700, "#ffcc66", .35)
    b += table(800, 560, 640, 210, "#9a7a4a")
    b += tallow(650, 560, 1.1) + tallow(930, 560, 1.1) + cup(760, 575, .9) + plate(860, 570, "#c8a060", .9)
    people = [(430, 820, 1, orlov, True), (640, 830, 1, baklushin, False), (1100, 825, -1, petrov, False), (1300, 820, -1, convict, True), (880, 760, -1, b17_a, False)]
    b += b17_shadow(430, 840, 70) + b17_shadow(1200, 840, 70)
    b += orlov(480, 850, 1.55, 1, arm=[(30, 80), (20, 30)])
    b += convict(1230, 850, 1.55, -1, hair="#3a2a20", beard=("#3a2a20", 26), arm=[(-10, 60), (-30, 20)])
    b += baklushin(640, 700, 1.1, 1, arm=[(30, 50), (50, -10)]) if False else ""
    b += petrov(1000, 700, 1.1, -1, arm=[(-20, 60), (-50, 30)]) + b17_a(620, 700, 1.1, 1, arm=[(30, 50), (60, 20)])
    b += rect(0, 780, W, 120, "#2a1e16", 0, op(.25))
    return b


# ---------------------------------------------------------------- 1709 Skuratov and Mametka
def skuratov_mametka():
    b = barrack_wall("#8a7a62", 640) + window_barred(190, 190, 200, 150, True) + window_barred(1200, 190, 200, 150, True)
    b += glow(800, 320, 800, "#ffcc66", .3) + tallow(800, 420, 1.2)
    b += barrack_beds(520, 1) if False else plank_bed(1250, 640, 560) + plank_bed(260, 640, 520)
    b += rect(0, 640, W, 260, "#3a2c22")
    # crowd of old convicts in back
    for i, x in enumerate((560, 700, 900, 1040)):
        b += b17_shadow(x, 700, 40) + convict(x, 705, .95, 1 if x < 800 else -1, hair=("#3a2a1a", "#6a5a48")[i % 2], beard=("#6a5a48", 24) if i % 2 else None)
    b += b17_shadow(520, 850, 80) + skuratov(500, 860, 1.7, 1, arm=[(30, 60), (70, 20)], arm2=[(-10, 60), (-30, 100)])
    b += b17_shadow(1050, 850, 80) + b17_mametka(1060, 860, 1.7, -1, arm=[(-30, 60), (-60, 10)], arm2=[(10, 70), (30, 110)])
    return b


# ---------------------------------------------------------------- 1711 brought back
def brought_back_palisade():
    b = sky_winter("#7a8aa8", "#d8c8b8", "#f0c890", 560) + glow(1250, 520, 420, "#ffb060", .5)
    b += hill(470, "#7a7a8a", 2, 12) + rect(0, 520, W, 140, "#8a8274")
    # guard-house and carriages
    b += rect(980, 440, 300, 140, "#e4dcc8") + path("M960 444 L1130 360 L1300 444 Z", "#6a4a3a") + rect(1100, 500, 50, 80, "#3a2c22") + rect(1000, 480, 50, 40, "#8a9ab0")
    for cx, col in ((1330, "#2a2c36"), (1450, "#3a2a22")):
        b += rect(cx - 50, 520, 110, 60, col, 8) + circ(cx - 30, 590, 28, "#1a1a1e") + circ(cx + 40, 590, 28, "#1a1a1e") + path(f"M{cx-60} 522 Q{cx} 470 {cx+70} 522 Z", col)
    b += horse(1180, 640, .5, -1)
    b += b17_ground(640, "#cbbfa8", "#b0a48a")
    # palisade nearest, convicts pressed to it
    b += palisade(-20, W + 30, 760, 190, "#3a2c20", 6) + rect(0, 760, W, 140, "#a89c86")
    xs = (180, 340, 470, 620, 780, 900, 1040)
    for i, x in enumerate(xs):
        c = (akim, goryanchikov, petrov, sirotkin, convict, isai, orlov)[i]
        b += b17_shadow(x, 850, 50) + c(x, 856 - (i % 2) * 20, 1.12 - (i % 3) * .05, -1 if x < 700 else -1, arm=[(-10, 50), (-20, 20)]) if i != 1 else ""
    b += b17_shadow(340, 850, 50) + goryanchikov(340, 856, 1.12, -1)
    b += soldier(1450, 850, .95, -1)
    return b


# ---------------------------------------------------------------- 1712 first book at night
def first_book_night():
    b = barrack_wall("#6a5c48", 640) + rect(0, 0, W, 900, "#000", 0, op(.35))
    b += window_barred(1250, 190, 200, 150, True) + plank_bed(560, 700, 880)
    b += glow(560, 470, 650, "#ffcc66", .55) + tallow(430, 560, 1.4)
    # sleeping convicts on plank bed behind
    for x in (900, 1200):
        b += ell(x, 560, 90, 24, "#4a4540") + ell(x + 80, 548, 24, 18, "#d0a888")
    b += b17_shadow(560, 716, 100) + goryanchikov(560, 730, 1.7, 1, chained=False, sit=True, arm=[(60, 60), (110, 70)], arm2=[(40, 70), (100, 80)])
    # the magazine
    b += path("M620 560 L700 548 L740 600 L660 614 Z", "#efe6d2") + line(680, 556, 700, 604, "#8a7a5a", 3)
    b += rect(0, 0, W, 900, "#10101a", 0, op(.12))
    return b


# ---------------------------------------------------------------- 1714 last walk
def last_walk_palisade():
    b = vgrad(0, 0, W, 600, "#4a5278", "#c88a8a", "#f2b878") + glow(300, 560, 500, "#ffb868", .5)
    b += b17_pal(600, "#2e2218", 360, 8) + rect(0, 600, W, 300, "#b8b0b8") + ell(800, 700, 900, 80, "#a49ca8", op(.5))
    b += rect(1180, 300, 170, 300, "#3a2c22") + path("M1160 304 L1265 240 L1370 304 Z", "#4a3a2c") + rect(1210, 400, 40, 50, "#ffc873")
    b += b17_shadow(660, 810, 80) + goryanchikov(640, 820, 1.7, -1, arm=[(10, 70), (30, 110)])
    b += b17_shadow(900, 820, 90) + petrov(880, 830, 1.7, 1, arm=[(10, 70), (20, 110)])
    return b


# ---------------------------------------------------------------- 1715 Sushilov farewell
def sushilov_farewell():
    b = barrack_wall("#8a7a62", 640) + window_barred(1180, 160, 220, 170) + glow(1290, 250, 400, "#c8dcf0", .45)
    b += stove(250, 640, 1.0) + glow(250, 560, 280, "#ff9a3a", .25)
    b += table(790, 540, 520, 190, "#9a7a4a") + samovar(790, 520, 1.1) + cup(640, 545, .9) + cup(940, 545, .9)
    b += rect(0, 640, W, 260, "#3a2c22")
    b += b17_shadow(1010, 830, 70) + goryanchikov(1010, 840, 1.7, -1, arm=[(-30, 70), (-70, 90)])
    b += b17_shadow(600, 830, 60) + b17_sushilov(600, 840, 1.6, 1, arm=[(30, 60), (70, 90)], arm2=[(10, 60), (50, 30)])
    b += b17_shadow(1330, 830, 60) + akim(1330, 840, 1.45, -1)
    return b


# ---------------------------------------------------------------- 1716 smithy
def smithy_fetters():
    b = rect(0, 0, W, 640, "#4a4038") + rect(0, 640, W, 260, "#2a2018") + path(f"M0 0 L{W} 0 L{W} 100 Q800 40 0 100 Z", "#2a2018")
    b += glow(300, 520, 520, "#ff8a30", .55) + rect(120, 400, 360, 240, "#5a4a3c") + rect(180, 470, 240, 110, "#1a0e08") + ell(300, 540, 90, 36, "#ff9a3a") + ell(300, 540, 40, 16, "#ffe08a")
    b += window_barred(1150, 150, 220, 160) + glow(1260, 240, 400, "#d8e8f8", .4)
    # anvil
    b += path("M760 640 L760 600 L700 586 L700 560 L900 560 L930 574 L860 590 L840 600 L840 640 Z", "#2a2a30") + rect(740, 640, 120, 30, "#4a3420")
    # narrator, leg up on the anvil, smiths bending
    b += b17_shadow(1000, 820, 80) + goryanchikov(980, 830, 1.7, -1, arm=[(-20, 70), (-60, 100)], coat=CONV)
    b += irons(840, 556, .8, 1)
    b += b17_shadow(620, 830, 70) + convict(590, 840, 1.6, 1, chained=False, hair="#2a1a14", beard=("#2a1a14", 26), wide=1.3, arm=[(30, 60), (70, -20)])
    b += line(670, 640, 690, 520, "#6a4a2a", 10) + rect(670, 504, 70, 34, "#5a5a62", 4)
    b += b17_shadow(1300, 830, 60) + sergeant(1320, 840, 1.45, -1)
    b += b17_shadow(1180, 845, 40) + convict(1160, 855, 1.2, -1, chained=False, hair="#6a5a48", beard=("#6a5a48", 24))
    return b


# ---------------------------------------------------------------- 1717 dawn of freedom
def dawn_of_freedom():
    b = vgrad(0, 0, W, 620, "#4a6a9a", "#e8b8a0", "#fff0c0") + glow(800, 560, 700, "#fff4c0", .75) + circ(800, 560, 70, "#fff8dc")
    for i, (x, w) in enumerate(((200, 380), (700, 500), (1250, 340))):
        b += ell(x, 190 + i * 40, w, 28, "#f8c8b0", op(.5))
    b += hill(560, "#8a7a9a", 4, 10) + rect(0, 560, W, 90, "#c8d0e0")
    # the Irtysh with the sunrise path
    b += rect(0, 560, W, 250, "#8ab0d4") + path("M560 560 L1040 560 L1120 810 L480 810 Z", "#ffe8a8", None, 0, op(.6)) + "".join(line(300 + i * 140, 600 + (i % 4) * 50, 420 + i * 140, 600 + (i % 4) * 50, "#fff4d0", 4, op(.5)) for i in range(8))
    # bank
    b += path("M0 760 Q500 700 900 760 Q1300 800 1600 740 L1600 900 L0 900 Z", "#9a9484") + path("M0 800 Q700 770 1600 810 L1600 900 L0 900 Z", "#6a6a5a") + tufts(5, 780, 880, 24, "#4a5a34")
    b += rect(1330, 600, 8, 160, "#3a2c20") + path("M1334 608 L1420 640 L1334 660 Z", "#c8c0b0")
    b += b17_shadow(660, 850, 80) + goryanchikov(660, 860, 1.8, 1, chained=False, arm=[(40, 70), (80, 20)], arm2=[(0, 80), (24, 140)])
    b += b17_shadow(880, 850, 70) + convict(880, 860, 1.7, 1, chained=False, hair="#6a4a2a", beard=("#6a4a2a", 20), arm=[(10, 70), (28, 130)])
    # fetters on the ground
    b += g(rect(-22, -10, 30, 14, "#2a2a30", 5) + rect(24, -6, 30, 14, "#2a2a30", 5) + path("M-4 -2 Q20 14 40 -2", "none", "#2a2a30", 4), 1130, 860, 1.1)
    b += glow(800, 560, 900, "#fff0c0", .15)
    return b


def _h(name):
    return getattr(H, name, None) if H else None


SCENES_17 = [
    ("II.9", 1, "1701_gate_new_company", _h("gate_new_company")),
    ("II.9", 2, "1702_snow_work_party", snow_work_party),
    ("II.9", 4, "1703_steppe_beyond_palisade", _h("steppe_beyond_palisade")),
    ("II.9", 6, "1704_kulikov_av_whisper", kulikov_av_whisper),
    ("II.9", 7, "1705_koller_rampart", koller_rampart),
    ("II.9", 8, "1706_shilkin_morning", shilkin_morning),
    ("II.9", 10, "1707_major_sergeant_major", major_sergeant_major),
    ("II.9", 12, "1708_kitchen_debate", kitchen_debate),
    ("II.9", 35, "1709_skuratov_mametka", skuratov_mametka),
    ("II.9", 54, "1710_search_ravine", _h("search_ravine")),
    ("II.9", 63, "1711_brought_back_palisade", brought_back_palisade),
    ("II.10", 1, "1712_first_book_night", first_book_night),
    ("II.10", 2, "1713_prison_first_snow", _h("prison_first_snow")),
    ("II.10", 8, "1714_last_walk_palisade", last_walk_palisade),
    ("II.10", 10, "1715_sushilov_farewell", sushilov_farewell),
    ("II.10", 14, "1716_smithy_fetters", smithy_fetters),
    ("II.10", 16, "1717_dawn_of_freedom", dawn_of_freedom),
]
PART_ART_17 = {"II.9": "1708_kitchen_debate", "II.10": "1717_dawn_of_freedom"}
FIGURES_17 = [
    {"part": "II.9", "after": 1, "art": "1701_gate_new_company", "caption": "The gate: the penal servitude becomes a convict company", "caption_ru": "Ворота острога: каторгу заменяют арестантской ротой"},
    {"part": "II.9", "after": 7, "art": "1705_koller_rampart", "caption": "The Pole Koller, the escort who agrees to run", "caption_ru": "Поляк Коллер, конвойный, согласившийся бежать"},
    {"part": "II.9", "after": 12, "art": "1708_kitchen_debate", "caption": "In the kitchen: where have they got to?", "caption_ru": "В кухне: далеко ли они ушли?"},
    {"part": "II.9", "after": 46, "art": "1709_skuratov_mametka", "caption": "Skuratov and Mametka", "caption_ru": "Скуратов и Маметка"},
    {"part": "II.9", "after": 63, "art": "1711_brought_back_palisade", "caption": "The fugitives are brought back", "caption_ru": "Беглецов привели обратно"},
    {"part": "II.10", "after": 8, "art": "1714_last_walk_palisade", "caption": "The last walk along the palisade", "caption_ru": "Последний обход вдоль частокола"},
    {"part": "II.10", "after": 16, "art": "1717_dawn_of_freedom", "caption": "Freedom: the irons struck off", "caption_ru": "Свобода: оковы сбиты"},
]

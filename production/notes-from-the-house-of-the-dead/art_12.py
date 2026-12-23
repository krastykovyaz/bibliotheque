#!/usr/bin/env python3
"""Notes from the House of the Dead, block 12 (II.3): punishments, the hospital, Shapkin's tale. People scenes here; no-people scenes in art_12h.py."""
from dead_common import *
try:
    import art_12h as HM
except ImportError:
    HM = None

GOWN, GOWN2 = "#a9a89c", "#8c8f86"       # hospital grey gown / linen


def b12_patient(x, y, s=1.0, flip=1, **k):
    d = dict(coat=GOWN, trousers="#cfc9bc", shirt="#e8e4d6", hair="#3a2a1a", wide=1.0)
    d.update(k)
    return man(x, y, s, flip, **d)


def b12_ward(night=False, light="#d8dde0", fy=600, beds=True, win=True):
    b = rect(0, 0, W, fy, "#a9a493") + path(f"M0 0 L{W} 0 L{W} 110 Q800 36 0 110 Z", "#7a7260")
    b += "".join(rect(x, 110, 8, fy - 110, "#00000014") for x in range(60, W, 140))
    b += rect(0, fy - 90, W, 90, "#00000022")
    b += vgrad(0, fy, W, 900 - fy, "#5a4630", "#2a1e16") + "".join(line(x, fy, x + (x - 800) * .3, 900, "#00000040", 3) for x in range(-200, 1900, 160))
    if win:
        b += window_barred(1100, 170, 190, 170, night) + window_barred(300, 170, 190, 170, night)
        if not night:
            b += path("M1100 340 L1290 340 L1400 620 L1010 620 Z", "#ffffff", e=op(.10)) + path("M300 340 L490 340 L560 620 L230 620 Z", "#ffffff", e=op(.10))
    if beds:
        b += b12_bed(250, fy + 30) + b12_bed(1150, fy + 30)
    return b


def b12_bed(x, y, w=420, s=1.0, flip=1, blanket="#7d7a6c"):
    return g(rect(-w / 2, -90, w, 16, "#8a6a3c") + rect(-w / 2 + 8, -74, 14, 74, "#4a3420") + rect(w / 2 - 22, -74, 14, 74, "#4a3420") +
             rect(-w / 2, -108, w, 20, blanket, 8) + ell(-w / 2 + 62, -122, 54, 16, "#e8e4d6") + path(f"M{-w/2+110} -108 Q0 -126 {w/2} -106", "none", "#00000030", 4), x, y, s, flip)


def b12_shadow(x, y, rx):
    return ell(x, y, rx, rx * .12, "#000", op(.3))


# ------------------------------------------------------------------ 1201
def b12_ward_newcomer():
    b = b12_ward()
    b += rect(700, 300, 200, 320, "#2a1e16", 4) + rect(710, 310, 180, 310, "#150f0c")      # doorway
    b += glow(800, 460, 300, "#c8d6e4", .35)
    # stretcher borne in by two soldiers, the man under a grey sheet, face down
    b += b12_shadow(800, 610, 220)
    b += soldier(630, 640, 1.1, 1) + soldier(980, 640, 1.1, -1, ) if False else ""
    b += man(640, 655, 1.15, 1, coat="#6a6a60", trousers="#4a4c44", moust="#3a2a1a", arm=[(30, 70), (70, 100)], arm2=[(30, 70), (70, 100)])
    b += man(990, 655, 1.15, -1, coat="#6a6a60", trousers="#4a4c44", moust="#3a2a1a", arm=[(30, 70), (70, 100)], arm2=[(30, 70), (70, 100)])
    b += path("M680 505 L950 505 L940 540 L690 540 Z", "#6a4e30") + path("M690 470 C760 440 860 440 945 480 L940 515 L690 515 Z", "#c9c4b4") + path("M700 480 C770 462 850 462 930 490", "none", "#9c9788", 4)
    b += ell(956, 478, 22, 16, "#2a1e16")
    # patients watch from the beds; narrator at left bed
    b += b12_patient(1150, 640, 1.0, -1, sit=True, seat=None, beard=("#3a2a1a", 30)) if False else ""
    b += goryanchikov(270, 630, 1.1, 1, sit=True, coat=GOWN, trousers="#cfc9bc", chained=False, arm=[(20, 60), (40, 70)])
    b += b12_patient(1170, 630, 1.05, -1, sit=True, hair="#7a5a3a", moust="#7a5a3a")
    b += b12_patient(1320, 630, 1.0, -1, sit=True, hair="#c0c0b4", style="bald", beard=("#a8a8a0", 30))
    return b


# ------------------------------------------------------------------ 1202
def b12_burns_like_fire():
    b = rect(0, 0, W, 640, "#6e6658") + path(f"M0 0 L{W} 0 L{W} 100 Q800 30 0 100 Z", "#4a443a") + vgrad(0, 640, W, 260, "#3e2e22", "#1c130e")
    b += stove(1400, 640, 1.1) + glow(1400, 560, 520, "#ff9a3a", .35)
    b += b12_bed(560, 700, 760, 1.0, 1, "#706c5e")
    b += tallow(820, 520, 1.3) + rect(790, 520, 60, 14, "#5a4630")
    # M-m sits on the bed, narrator on a stool facing him
    b += pole(900, 700, 1.25, -1, sit=True, coat=GOWN, trousers="#cfc9bc", chained=False, arm=[(-20, 70), (-50, 80)], arm2=[(-10, 70), (-40, 90)])
    b += rect(280, 560, 110, 14, "#6a4e30") + rect(290, 574, 12, 66, "#4a3420") + rect(368, 574, 12, 66, "#4a3420")
    b += goryanchikov(360, 660, 1.25, 1, sit=True, coat="#77716a", chained=False, arm=[(40, 70), (80, 60)], arm2=[(10, 70), (40, 90)])
    b += glow(820, 460, 380, "#ffc873", .35)
    return b


# ------------------------------------------------------------------ 1203
def b12_gauntlet_far():
    b = sky_winter("#8a98b0", "#d6c8c0", "#f0d8c0", 560) + glow(1100, 470, 420, "#fff0d0", .5)
    b += hill(520, "#b8c2d0", 4, 12) + snow_ground(520, 5)
    # far fortress wall and barrack roofs
    b += palisade(0, 1600, 520, 90, "#7a6a5c", 9) + "".join(rect(x, 400, 140, 40, "#8a7a6a") + path(f"M{x-8} 402 L{x+70} 366 L{x+148} 402 Z", "#d8dce4") for x in (160, 640, 1180))
    # two ranks of tiny soldiers with sticks making a lane
    for row, yy in ((0, 600), (1, 660)):
        for i in range(24):
            x = 260 + i * 46 + row * 6
            b += man(x, yy, .13, 1, coat="#4a4e44", trousers="#3a3c36", arm=[(10, 40), (14, 100)]) + line(x + 4, yy - 55, x + 12, yy - 8, "#3a2a1c", 2)
    # the lone figure between the rows (dark silhouette) and officers, a drummer
    b += man(700, 636, .13, 1, coat="#2a2224", trousers="#2a2224", tall=1.0) + man(1370, 640, .14, -1, coat="#2c3a52", trousers="#22283a") + man(1420, 650, .14, -1, coat="#4a4e44", trousers="#3a3c36")
    b += "".join(man(1480 + i * 40, 520 + (i % 2) * 14, .1, -1, coat="#6a5a44", trousers="#4a4036") for i in range(4))
    b += snowfall(3, 40, .5)
    # the barred hospital window around the view
    b += rect(0, 0, W, 900, "none", e='stroke="#2a1e16" stroke-width="150"') + rect(0, 0, W, 90, "#3a2c22") + rect(0, 810, W, 90, "#3a2c22") + rect(0, 0, 90, 900, "#3a2c22") + rect(1510, 0, 90, 900, "#3a2c22")
    b += "".join(rect(x - 9, 90, 18, 720, "#16161a") for x in (420, 800, 1180)) + rect(90, 440, 1420, 16, "#16161a")
    b += rect(90, 90, 1420, 720, "none", e='stroke="#1a1410" stroke-width="12"')
    return b


# ------------------------------------------------------------------ 1204
def b12_executioner_dogs():
    b = vgrad(0, 0, W, 560, "#9ec6e8", "#dcecf4", "#f6ecd2") + glow(1300, 160, 380, "#fff4c8", .6)
    b += hill(520, "#8aa070", 6, 14) + rect(0, 540, W, 360, "#c9b88e") + ell(800, 700, 900, 80, "#b8a678", op(.5))
    # row of wooden houses
    b += house(260, 540, .9, "#b49a72", "#5a4a3a") + house(1050, 540, .8, "#c0aa80", "#6a4a38") + house(1480, 540, .75, "#a88e68", "#4a4a3a")
    b += tree(640, 545, 260, leaf=("#6a8a4a", "#5a7a3a", "#7a9a58"), seed=4)
    # frightened women and children shrinking to the right
    b += peasantwoman(1180, 700, 1.0, -1, arm=[(-10, 50), (-20, 80)]) + lad(1260, 700, 1.0, -1) + peasantwoman(1400, 690, .9, -1)
    # dogs
    for dx, dy, fl in ((150, 800, 1), (640, 760, -1), (1040, 830, -1)):
        b += b12_dog(dx, dy, 1.0, fl)
    # the executioner with a long thin pole, and the weary escort
    b += b12_shadow(760, 820, 90) + b12_shadow(380, 850, 80)
    b += man(760, 820, 1.35, 1, coat="#5a3a3a", trousers="#2c2a30", hair="#2a1c14", style="short", wide=.95, arm=[(30, 80), (70, 40)], arm2=[(20, 70), (60, 50)])
    b += line(800, 800, 1120, 330, "#5a3a22", 6) + path("M1120 330 l24 -22", "none", "#5a3a22", 4)
    b += soldier(380, 850, 1.25, 1)
    return b


def b12_dog(x, y, s=1.0, flip=1):
    return g(ell(0, -44, 48, 22, "#8a6a44") + circ(52, -62, 20, "#8a6a44") + path("M64 -76 l22 6 l-8 14 Z", "#6a4a2c") + path("M44 -80 l4 -22 l12 14 Z", "#6a4a2c") +
             "".join(line(a, -34, a, 0, "#6a4a2c", 8) for a in (-30, -14, 22, 36)) + path("M-46 -50 q-26 -6 -30 -34", "none", "#6a4a2c", 8) + circ(60, -66, 3, INK), x, y, s, flip)


# ------------------------------------------------------------------ 1205
def b12_bribe_haggle():
    b = vgrad(0, 0, W, 560, "#a8b4c4", "#d8d4ce", "#ecdcc0")
    b += hill(540, "#9aa08a", 8, 12) + rect(0, 540, W, 360, "#c8c2b4") + tufts(3, 640, 880, 30, "#7a8a58")
    # the executioner's separate hut with porch
    b += rect(840, 220, 620, 320, "#b49a72") + path("M810 226 L1150 90 L1490 226 Z", "#5a4a3a") + rect(1140, 330, 130, 210, "#4a3024") + rect(900, 300, 120, 100, "#2a2a30") + rect(1330, 300, 100, 100, "#2a2a30") + rect(840, 520, 620, 24, "#6a5030")
    b += rect(840, 540, 620, 70, "#8a7a5a") + rect(860, 540, 24, 60, "#4a3420") + rect(1420, 540, 24, 60, "#4a3420")
    b += man(1080, 560, 1.3, -1, coat="#5a3a3a", trousers="#2c2a30", hair="#2a1c14", wide=.95, arm=[(-30, 40), (-60, 70)], arm2=[(-30, 40), (-60, 70)])
    # relatives bowing: an old peasant woman in a deep bow, a young man cap in hands, a girl
    b += peasantwoman(560, 800, 1.3, 1, tilt=25, arm=[(30, 60), (60, 110)]) if False else peasantwoman(560, 800, 1.3, 1, arm=[(34, 62), (64, 94)], tilt=14)
    b += peasant(380, 810, 1.25, 1, coat="#7a6a50", arm=[(30, 70), (62, 100)], tilt=16, beard=("#6a4a2a", 30))
    b += peasantwoman(720, 820, 1.1, 1, arm=[(30, 60), (60, 70)])
    b += circ(700, 640, 9, "#d6b24a") + circ(720, 650, 9, "#d6b24a")
    b += b12_shadow(560, 800, 80) + b12_shadow(380, 810, 70)
    return b


# ------------------------------------------------------------------ 1207
def b12_portions_trade():
    b = b12_ward(light="#e0e4e6", beds=False)
    b += b12_bed(200, 660, 380) + b12_bed(760, 700, 440) + b12_bed(1330, 660, 380)
    # attendant brings the bowls on a board; patients trade
    b += man(500, 780, 1.25, 1, coat="#8a8478", trousers="#4a4036", apron=True, hair="#4a3a28", moust="#4a3a28", arm=[(40, 60), (90, 80)], arm2=[(40, 60), (90, 80)])
    b += rect(560, 640, 150, 12, "#6a4e30") + "".join(ell(590 + i * 55, 636, 24, 8, "#e8e4d6") + ell(590 + i * 55, 634, 18, 5, c) for i, c in enumerate(("#b8602c", "#d8c890", "#c89048")))
    b += b12_patient(660, 700, 1.15, 1, sit=True, hair="#7a5a3a", beard=("#7a5a3a", 24), arm=[(30, 50), (70, 50)]) + circ(750, 610, 8, "#d6b24a")
    b += b12_patient(900, 700, 1.1, -1, sit=True, hair="#3a2a1a", moust="#3a2a1a", arm=[(-30, 60), (-60, 50)]) + ell(830, 610, 24, 10, "#a8502a")
    b += b12_patient(200, 660, 1.1, 1, sit=True, hair="#b09050", arm=[(30, 60), (60, 70)])
    b += ell(270, 575, 34, 16, "#c89048") + ell(270, 566, 24, 8, "#e0b868")
    b += b12_patient(1330, 660, 1.05, -1, sit=True, style="bald", hair="#9a9a90", arm=[(-20, 60), (-60, 60)])
    return b


# ------------------------------------------------------------------ 1208
def b12_madman_dances():
    b = b12_ward(beds=False)
    b += b12_bed(190, 660, 380) + b12_bed(1400, 660, 380) + b12_bed(1000, 590, 300) + b12_bed(1250, 780, 300)
    # Ostrozhsky: tall, lean, grey-haired, in a fever-shirt with long tied sleeves, dancing
    b += b12_shadow(700, 800, 120)
    b += man(700, 800, 1.45, 1, coat="#e4dfd0", trousers="#cfc9bc", hair="#c8c8c0", moust="#c8c8c0", beard=("#c8c8c0", 20), tall=1.12, wide=.8, shirt="#e4dfd0",
             arm=[(90, -20), (130, -90)], arm2=[(-90, -10), (-120, -80)], tilt=-8)
    b += line(660, 560, 720, 600, "#a8a498", 5)
    # laughing convicts on beds
    b += b12_patient(1000, 590, 1.0, -1, sit=True, hair="#3a2a1a", moust="#3a2a1a", arm=[(-30, 60), (-50, 30)])
    b += b12_patient(1400, 660, 1.0, -1, sit=True, hair="#b0602a", moust="#b0602a", arm=[(-20, 60), (-50, 40)])
    b += b12_patient(1250, 780, 1.0, -1, sit=True, hair="#c0b080", arm=[(-30, 60), (-40, 70)])
    b += b12_patient(200, 660, 1.0, 1, sit=True, hair="#2a1e16", moust="#2a1e16", arm=[(30, 60), (50, 30)])
    # the sad narrator at the left foreground
    b += goryanchikov(400, 880, 1.2, 1, coat=GOWN, trousers="#cfc9bc", chained=False, tilt=-6)
    return b


# ------------------------------------------------------------------ 1209
def b12_colonels_daughter():
    b = rect(0, 0, W, 620, "#615c52") + path(f"M0 0 L{W} 0 L{W} 100 Q800 30 0 100 Z", "#3e3a32") + vgrad(0, 620, W, 280, "#3a2c22", "#1a120e")
    b += rect(1050, 150, 190, 190, "#2a2a30") + rect(1058, 158, 174, 174, "#3a4668") + vgrad(1058, 158, 174, 174, "#d88a5a", "#6a5a78", "#26304a")
    b += "".join(rect(1058 + 174 * k / 4 - 3, 158, 6, 174, "#16161a") for k in (1, 2, 3)) + rect(1058, 242, 174, 6, "#16161a")
    b += b12_bed(480, 700, 800, 1.0, 1, "#706c5e")
    b += tallow(760, 520, 1.1) + rect(740, 520, 40, 14, "#5a4630") + glow(760, 440, 360, "#ffc873", .3)
    # the pockmarked soldier, heavy, red swollen eyes, leaning confidentially to the narrator
    b += man(930, 700, 1.35, -1, sit=True, coat=GOWN2, trousers="#cfc9bc", hair="#2a2018", moust="#2a2018", wide=1.4, arm=[(-20, 60), (-60, 40)], arm2=[(-10, 70), (-40, 90)], tilt=-6)
    b += goryanchikov(330, 700, 1.2, 1, sit=True, coat=GOWN, trousers="#cfc9bc", chained=False, arm=[(40, 70), (60, 100)], tilt=4)
    return b


# ------------------------------------------------------------------ 1211
def b12_ustyantsev_lectures():
    b = b12_ward(beds=False)
    b += b12_bed(150, 650, 360) + b12_bed(1450, 650, 360) + b12_bed(820, 590, 360)
    # thin consumptive Ustyantsev lecturing a big pampered patient
    b += b12_shadow(600, 830, 110) + b12_shadow(1010, 830, 130)
    b += man(600, 830, 1.35, 1, coat=GOWN2, trousers="#cfc9bc", hair="#5a4a3a", beard=("#5a4a3a", 24), wide=.7, tall=1.02, arm=[(60, 40), (110, 10)], arm2=[(10, 70), (30, 100)], tilt=4)
    b += man(1020, 830, 1.3, -1, coat=GOWN, trousers="#cfc9bc", hair="#3a2a1a", moust="#3a2a1a", wide=1.55, arm=[(-30, 60), (-50, 90)], arm2=[(-30, 70), (-40, 110)], tilt=6)
    b += b12_patient(820, 590, 1.0, 1, sit=True, hair="#7a5a3a", arm=[(20, 60), (60, 60)]) + b12_patient(1450, 650, 1.0, -1, sit=True, hair="#d0b070", arm=[(-20, 60), (-50, 40)])
    b += b12_patient(150, 650, 1.0, 1, sit=True, hair="#2a1e16", moust="#2a1e16", arm=[(30, 50), (60, 30)])
    return b


# ------------------------------------------------------------------ 1212
def b12_shapkin_ears():
    b = rect(0, 0, W, 620, "#a29d8c") + path(f"M0 0 L{W} 0 L{W} 100 Q800 30 0 100 Z", "#756d5a") + vgrad(0, 620, W, 280, "#5a4630", "#2a1e16") + window_barred(120, 170, 190, 170)
    b += b12_bed(800, 720, 1100, 1.0, 1, "#7d7a6c")
    # Shapkin with ears sticking out
    sx, sy = 780, 720
    b += b12_patient(sx, sy, 1.5, 1, sit=True, hair="#6a4a2a", arm=[(20, 70), (50, 90)], arm2=[(10, 70), (40, 100)])
    hx, hy = sx + 6 * 1.5, sy - (100 + 122 + 40) * 1.5
    b += ell(hx - 30, hy + 8, 17, 30, "#e4b89a", "") + ell(hx + 30, hy + 4, 17, 30, "#e4b89a") if False else ""
    b += ell(sx - 28, sy - 388, 17, 38, "#e4b89a") + ell(sx - 28, sy - 388, 8, 24, "#d29c80")
    # laughing audience, indignant Ustyantsev at the right
    b += b12_patient(1180, 720, 1.2, -1, sit=True, hair="#2a1e16", moust="#2a1e16", arm=[(-20, 60), (-40, 40)])
    b += man(1440, 830, 1.35, -1, coat=GOWN2, trousers="#cfc9bc", hair="#5a4a3a", beard=("#5a4a3a", 24), wide=.7, arm=[(-60, 40), (-110, 0)], arm2=[(-10, 70), (-30, 100)])
    b += b12_patient(480, 720, 1.1, 1, sit=True, hair="#b0602a", moust="#b0602a", arm=[(30, 60), (40, 30)])
    return b


# ------------------------------------------------------------------ 1213
def b12_tavern_in_K():
    b = rect(0, 0, W, 600, "#4a3626") + "".join(rect(x, 0, 6, 600, "#00000030") for x in range(0, W, 110)) + vgrad(0, 600, W, 300, "#3a2818", "#1a100a")
    b += glow(800, 200, 640, "#ffb050", .45) + rect(40, 140, 150, 120, "#1a2236") + rect(1380, 150, 160, 120, "#1a2236")
    b += rect(700, 100, 200, 8, "#2a1a10") + line(800, 100, 800, 200, "#2a1a10", 4) + path("M770 200 L830 200 L840 250 L760 250 Z", "#c8a040") + glow(800, 236, 120, "#ffd070", .8)
    # shelf with bottles behind a counter
    b += rect(1000, 330, 500, 12, "#3a2418") + "".join(rect(1030 + i * 60, 270, 22, 60, c) for i, c in enumerate(("#4a6a3a", "#6a4a2a", "#4a6a3a", "#6a4a2a", "#4a6a3a", "#6a4a2a", "#4a6a3a")))
    b += rect(980, 520, 560, 50, "#5a3c22") + rect(980, 560, 560, 340, "#3a2418")
    # table with half-stoup, cups, bread
    b += table(700, 660, 640, 220, "#6a4a2c") + ell(640, 650, 22, 8, "#e8e4d6") if False else ""
    b += rect(380, 650, 640, 26, "#7a5a36") + rect(420, 676, 24, 190, "#4a3420") + rect(960, 676, 24, 190, "#4a3420")
    b += rect(650, 570, 26, 80, "#4a6a3a", 6) + rect(650, 560, 26, 14, "#3a2a1a") + cup(540, 650, .9) + cup(760, 650, .9) + ell(860, 645, 38, 10, "#c89048")
    # Shapkin and Yefim on the left, the shabby fellow in a German coat across the table
    b += man(300, 790, 1.2, 1, sit=True, coat="#6a5a44", trousers="#4a4036", hair="#6a4a2a", wide=.9, arm=[(30, 70), (70, 80)], seat="#4a3420")
    b += man(520, 800, 1.2, 1, sit=True, coat="#7a6a50", trousers="#4a4036", hair="#2a1e16", beard=("#2a1e16", 30), wide=1.0, arm=[(30, 70), (70, 80)], seat="#4a3420")
    b += man(1100, 800, 1.25, -1, sit=True, coat="#3a3a40", trousers="#2a2a30", hair="#8a8a80", moust="#8a8a80", wide=.8, arm=[(-30, 70), (-70, 60)], seat="#4a3420")
    b += circ(1100, 700, 12, SKIN2) if False else ""
    return b


# ------------------------------------------------------------------ 1215
def b12_police_chief_questions():
    b = vgrad(0, 0, W, 520, "#a9c0d8", "#dcd8cc", "#ecdcc0") + rect(0, 520, W, 380, "#b8aa88") + ell(800, 760, 900, 90, "#a8987a", op(.5))
    # the police house with a porch, left; steps
    b += rect(0, 180, 760, 360, "#d2c6a8") + path("M-30 184 L380 40 L790 184 Z", "#5a6a4a") + rect(60, 280, 130, 120, "#3a4660") + rect(300, 280, 130, 120, "#3a4660") + rect(540, 280, 130, 120, "#3a4660")
    b += rect(0, 520, 780, 30, "#6a5030") + rect(0, 550, 780, 40, "#5a4428") + "".join(rect(x, 400, 22, 120, "#4a3420") for x in (50, 330, 680))
    # chief: big, side-whiskers, pipe, standing on the porch; a clerk carrying tea behind
    b += man(480, 540, 1.6, 1, coat="#2c3a52", trousers="#22283a", hair="#5a3c22", style="short", moust="#5a3c22", wide=1.6, chain=True, arm=[(40, 80), (90, 40)], arm2=[(10, 70), (30, 100)])
    b += rect(560, 205, 40, 8, "#3a2a1c") + path("M598 207 q20 -20 40 -30", "none", "#d8d8d8", 8, op(.5))
    b += man(260, 540, 1.1, 1, coat="#6a6a60", trousers="#3a3c36", hair="#3a2a1a", arm=[(30, 60), (70, 60)], arm2=[(30, 60), (70, 60)]) + ell(335, 460, 30, 8, "#c0c0c8") + rect(322, 430, 28, 28, "#f8f6ee", 4)
    # the vagrants in a line below, in rags, with a soldier guard
    for x, c, hair, lean in ((960, "#6a5a44", "#2a1e16", 0), (1120, "#5a4a3a", "#6a4a2a", 4), (1280, "#6a5a50", "#b09050", -4), (1440, "#5a5040", "#3a2a1a", 0)):
        b += b12_shadow(x, 850, 70) + man(x, 850, 1.35, 1 if x < 1100 else -1, coat=c, trousers="#4a4036", hair=hair, beard=("#3a2a1a", 22) if x == 1280 else None, tilt=lean, arm=[(14, 70), (30, 110)])
    b += soldier(820, 860, 1.3, 1)
    return b


# ------------------------------------------------------------------ 1216
def b12_ear_pulling():
    b = rect(0, 0, W, 620, "#bdb090") + rect(0, 0, W, 90, "#8a7a5a") + vgrad(0, 620, W, 280, "#5a4228", "#2a1c10")
    b += rect(1050, 150, 240, 280, "#3a4660") + rect(1050, 280, 240, 8, "#16161a") + rect(1166, 150, 8, 280, "#16161a") + glow(1170, 290, 340, "#fff0d0", .4)
    b += frame(260, 130, 160, 220, "#6a6a4a")
    # table with paper, pen, inkpot
    b += rect(380, 560, 760, 30, "#6a4a2c") + rect(420, 590, 26, 260, "#4a3420") + rect(1070, 590, 26, 260, "#4a3420")
    b += rect(620, 548, 130, 12, "#f6f1e4") + line(780, 548, 860, 520, "#e8e4d6", 4) + rect(900, 535, 24, 25, "#2a2a30", 4)
    b += rect(560, 640, 120, 18, "#4a3420") if False else ""
    # Shapkin seated on a chair, head tilted, pen in hand; the chief bent over pulling the ear
    b += rect(600, 640, 120, 18, "#5a3c22") + rect(610, 658, 12, 130, "#4a3420") + rect(700, 658, 12, 130, "#4a3420") + rect(595, 460, 14, 190, "#4a3420")
    b += man(650, 740, 1.35, 1, sit=True, coat="#6a5a44", trousers="#4a4036", hair="#6a4a2a", arm=[(40, 90), (100, 130)], tilt=-12, wide=.9)
    b += ell(600, 410, 14, 30, "#d29c80") if False else ""
    b += man(385, 880, 1.7, 1, coat="#2c3a52", trousers="#22283a", hair="#5a3c22", moust="#5a3c22", wide=1.6, chain=True, arm=[(60, 10), (130, -60)], arm2=[(-10, 70), (-20, 110)], tilt=6)
    b += man(1300, 880, 1.2, -1, coat="#6a6a60", trousers="#3a3c36", hair="#3a2a1a", arm=[(-20, 60), (-40, 70)])
    return b


# ------------------------------------------------------------------ master lists
def _h(n):
    return getattr(HM, n) if HM is not None and hasattr(HM, n) else (lambda: "")


SCENES_12 = [
    ("II.3", 3, "1201_ward_newcomer", b12_ward_newcomer),
    ("II.3", 4, "1202_burns_like_fire", b12_burns_like_fire),
    ("II.3", 5, "1203_gauntlet_far", b12_gauntlet_far),
    ("II.3", 6, "1204_executioner_dogs", b12_executioner_dogs),
    ("II.3", 6, "1205_bribe_haggle", b12_bribe_haggle),
    ("II.3", 6, "1206_scaffold_morning", _h("b12_scaffold_morning")),
    ("II.3", 7, "1207_portions_trade", b12_portions_trade),
    ("II.3", 8, "1208_madman_dances", b12_madman_dances),
    ("II.3", 9, "1209_colonels_daughter", b12_colonels_daughter),
    ("II.3", 10, "1210_cupping_still_life", _h("b12_cupping_still_life")),
    ("II.3", 11, "1211_ustyantsev_lectures", b12_ustyantsev_lectures),
    ("II.3", 20, "1212_shapkin_ears", b12_shapkin_ears),
    ("II.3", 23, "1213_tavern_in_K", b12_tavern_in_K),
    ("II.3", 27, "1214_house_edge_of_town", _h("b12_house_edge_of_town")),
    ("II.3", 28, "1215_police_chief_questions", b12_police_chief_questions),
    ("II.3", 59, "1216_ear_pulling", b12_ear_pulling),
    ("II.3", 69, "1217_night_lamp_ward", _h("b12_night_lamp_ward")),
]

PART_ART_12 = {"II.3": "1201_ward_newcomer"}

FIGURES_12 = [
    {"part": "II.3", "after": 4, "art": "1202_burns_like_fire", "caption": "“It burns, as if one's back were roasted over a fire.”", "caption_ru": "«Жжёт, как огнём; точно спину жарят на самом сильном огне»."},
    {"part": "II.3", "after": 6, "art": "1204_executioner_dogs", "caption": "The executioner on his walk through the town with the pole for the dogs.", "caption_ru": "Палач идёт по городу с длинным шестом бить собак."},
    {"part": "II.3", "after": 9, "art": "1209_colonels_daughter", "caption": "“The colonel's daughter is working on my behalf.”", "caption_ru": "«Полковникова дочь хлопочет за меня»."},
    {"part": "II.3", "after": 28, "art": "1215_police_chief_questions", "caption": "“Take-to-your-heels, your Honour.”", "caption_ru": "«Бери-ноги-в-руки, ваше высокоблагородие»."},
]

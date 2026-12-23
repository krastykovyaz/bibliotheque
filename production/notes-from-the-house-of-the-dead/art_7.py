#!/usr/bin/env python3
"""Notes from the House of the Dead, block 7 (I.8-I.9): the illustrations with people (the no-people ones are in art_7h.py, imported as H)."""
from dead_common import *

try:
    import art_7h as H7
except ImportError:
    H7 = None

NAVY = "#26304a"


# ---------------------------------------------------------------- helpers
def b7_barrack(night=True, beds=True, windows=(1180,), stove_x=None):
    b = barrack_wall("#8a7a62")
    for wx in windows:
        b += window_barred(wx, 200, 170, 120, night=night)
    if stove_x:
        b += stove(stove_x, 640, 1.0)
    if beds:
        b += plank_bed(330, 660, 620) + plank_bed(1260, 660, 560)
    if night:
        b += rect(0, 0, W, H, "#0e1426", 0, op(.38))
    return b


def b7_candles(*pts):
    return "".join(tallow(x, y, s) for x, y, s in pts)


def b7_audience(xs, y, sc, seed=1, night=True):
    r = R(seed)
    cols = [CONV, "#6e665a", "#7c6e56", "#645e56"]
    hairs = ["#2a1c14", "#5a4028", "#1a1410", "#8a6a3a"]
    b = ""
    for i, x in enumerate(xs):
        b += convict(x, y + r.uniform(-12, 12), sc * r.uniform(.92, 1.06), r.choice([1, -1]), coat=r.choice(cols), hair=r.choice(hairs), wide=r.uniform(.85, 1.2))
    return b


def b7_head_box(x, y, sc, flip=1):
    """the little tefillin box on the forehead of isai(x, y, s) (sc = s*.86)"""
    return g(rect(16, -320, 16, 14, "#161214", 3) + line(14, -308, 2, -300, "#161214", 2), x, y, sc, flip)


def b7_bather(x, y, s=1.0, pose=0, col="#d8a888"):
    """a steam-faded silhouette of a washing man, seen at a distance"""
    b = circ(0, -150, 18, col) + path("M-26 -128 C-30 -80 -28 -50 -20 -20 L20 -20 C28 -50 30 -80 26 -128 C10 -138 -10 -138 -26 -128 Z", col)
    if pose == 0:
        b += limb("M-24 -120 L-44 -80 L-30 -150", col, 14) + limb("M24 -120 L40 -90 L34 -60", col, 14)
    elif pose == 1:
        b += limb("M-24 -120 L-50 -150 L-40 -190", col, 14) + limb("M24 -120 L50 -150 L40 -190", col, 14)
    else:
        b += limb("M-24 -120 L-40 -70 L-10 -50", col, 14) + limb("M24 -120 L42 -70 L16 -50", col, 14)
    return g(b, x, y, s)


def b7_tub(x, y, s=1.0):
    return g(ell(0, -46, 50, 12, "#7a5a3a") + path("M-50 -46 L-42 0 L42 0 L50 -46 Z", "#6a4a2c") + ell(0, -46, 44, 9, "#b8c4cc") + rect(-46, -26, 92, 5, "#3a2a1a"), x, y, s)


def b7_pistol(x, y, s=1.0, flip=1):
    return g(path("M0 0 L50 -6 L52 4 L22 8 L16 26 L4 24 Z", "#1e1e22") + rect(46, -8, 14, 6, "#3a3a40"), x, y, s, flip)


def b7_german_room():
    b = rect(0, 0, W, 640, "#c9b58e") + rect(0, 0, W, 90, "#b09870") + vgrad(0, 640, W, 260, "#6a4a30", "#2e1c12")
    b += "".join(rect(x, 90, 6, 550, "#b0996e", 0, op(.5)) for x in range(40, W, 90))
    b += rect(1140, 140, 300, 340, "#4a3a2c", 6) + rect(1154, 154, 272, 312, "#a8c0d4") + line(1290, 154, 1290, 466, "#4a3a2c", 8) + line(1154, 310, 1426, 310, "#4a3a2c", 8)
    b += path("M1130 130 L1210 130 L1180 480 L1130 480 Z", "#e8e0cc") + path("M1450 130 L1370 130 L1400 480 L1450 480 Z", "#e8e0cc")
    b += rect(760, 220, 150, 190, "#7a5a3a", 6) + rect(772, 232, 126, 166, "#8aa07a")
    return b


def b7_coffee_table(x, y):
    return rect(x - 190, y, 380, 14, "#e9e2d0", 4) + path(f"M{x-170} {y+14} L{x-150} {y+160} L{x+150} {y+160} L{x+170} {y+14} Z", "#d8cfb8") + \
        g(path("M-20 -4 C-24 -50 -18 -70 -4 -76 L24 -76 C38 -70 44 -50 40 -4 Z", "#c8c4c0") + rect(-6, -90, 20, 14, "#8a8a90") + path("M40 -50 q22 6 4 30", "none", "#c8c4c0", 6), x - 60, y, 1) + \
        "".join(ell(x + 60 + i * 50, y + 2, 20, 5, "#f4efe2") for i in range(2)) + ell(x + 20, y - 2, 40, 8, "#e0c890")


# ---------------------------------------------------------------- I.8
def lucka_sewing():
    b = b7_barrack(True, True, (1200,)) + plank_bed(760, 800, 1000)
    b += glow(800, 560, 420, "#ffcc66", .35)
    b += b7_audience([240, 330, 1330, 1420], 640, 1.0, 3)
    b += convict(560, 800 - 0 + 0 - 0, 1.55, 1, sit=True, hair="#3a2a1a", wide=1.45, tall=1.04, arm=[(26, 70), (70, 120)], arm2=[(24, 60), (80, 100)]) * 0 if False else ""
    # Kobylin (left, knitting), Lucka (right, sewing a shirt, facing left)
    b += convict(520, 880, 1.5, 1, sit=True, hair="#6a5030", wide=1.45, tall=1.04, chained=False, arm=[(30, 66), (58, 112)], arm2=[(26, 60), (64, 100)])
    b += convict(1010, 880, 1.5, -1, sit=True, hair="#1e1610", wide=.8, chained=False, arm=[(30, 70), (70, 112)], arm2=[(10, 80), (40, 120)])
    b += path("M930 665 L1020 740 L960 800 L890 750 Z", "#e8e0d0") + line(956, 740, 990, 706, "#c8c0b0", 3)
    b += path("M600 700 L650 680 L690 720 L650 740 Z", "#7a6a58") + line(630, 670, 700, 730, "#c8b890", 3)
    b += b7_candles((780, 735, 1.4), (230, 640, 1.0))
    return b


def lucka_and_the_major():
    b = b7_barrack(False, False, (1260,)) + rect(0, 0, W, H, "#1a1a28", 0, op(.22))
    b += plank_bed(250, 700, 560) + plank_bed(1330, 720, 400)
    b += glow(1220, 300, 520, "#c8d8f0", .35)
    b += b7_audience([160, 280, 380, 470], 680, 1.1, 5)
    b += major(1050, 840, 1.75, -1, arm=[(18, 60), (30, 90)], arm2=[(-30, 40), (-40, 76)])
    b += convict(640, 840, 1.75, 1, hair="#241a12", wide=.8, arm=[(14, 70), (28, 120)], arm2=[(-4, 30), (6, 40)], chained=True)
    b += path("M708 520 L742 470 L752 480 L720 535 Z", "#8a8a96") * 0
    b += line(716, 560, 760, 524, "#b8b8c4", 5)
    return b


def roasted_barrack():
    b = b7_barrack(True, True, (700,), stove_x=1400)
    b += b7_audience([160, 260, 1100, 1180], 650, 1.0, 7)
    b += glow(800, 520, 500, "#ffcc66", .35)
    b += plank_bed(800, 800, 1100)
    b += convict(780, 880, 1.5, 1, sit=True, hair="#1e1610", wide=.8, chained=False, arm=[(40, 40), (80, 4)], arm2=[(10, 80), (40, 120)])
    b += aley(1040, 860, 1.5, -1, arm=[(22, 60), (60, 70)], arm2=[(20, 70), (50, 40)]) + line(1000, 640, 1030, 590, "#c8c8d0", 5)
    b += convict(520, 880, 1.5, 1, sit=True, hair="#6a5030", wide=1.45, chained=False)
    b += convict(300, 850, 1.45, 1, hair="#5a4028", arm=[(30, 50), (46, 100)])
    b += b7_candles((900, 735, 1.3))
    return b


def hundred_and_five():
    b = b7_barrack(True, True, (200,)) + rect(0, 0, W, H, "#0a0e1a", 0, op(.15))
    b += glow(900, 480, 560, "#ffcc66", .4) + plank_bed(800, 800, 1200)
    b += b7_audience([140, 1450], 650, 1.0, 9)
    b += convict(1040, 880, 1.5, -1, sit=True, hair="#1e1610", wide=.8, chained=False, arm=[(40, 20), (90, -10)], arm2=[(10, 70), (40, 110)], tilt=-6)
    b += convict(540, 880, 1.5, 1, sit=True, hair="#6a5030", wide=1.45, chained=False, tilt=3)
    b += convict(300, 880, 1.5, 1, hair="#8a6a3a", wide=1.0, tilt=-8, arm=[(20, 50), (30, 40)])
    b += convict(1330, 880, 1.5, -1, hair="#2a1c14", wide=1.1, arm=[(10, 80), (30, 120)])
    b += b7_candles((800, 735, 1.5))
    return b


# ---------------------------------------------------------------- I.9
def pledger_and_isai():
    b = b7_barrack(False, False, (200, 1230)) + glow(400, 300, 500, "#dfe8f0", .4)
    b += isais_nook()
    b += isai(560, 850, 1.4, 1, sit=True, arm=[(40, 50), (70, 90)], arm2=[(30, 70), (60, 100)])
    b += convict(980, 860, 1.7, -1, hair="#1a1410", moust="#1a1410", wide=1.2, arm=[(30, 50), (60, 90)], arm2=[(10, 70), (30, 110)])
    b += path("M780 600 L860 590 L880 640 L830 660 L790 640 Z", "#8a6a5a") + path("M800 640 L880 650 L860 690 L810 680 Z", "#6a7a8a")
    b += b7_audience([1250, 1350, 1450, 130, 250], 640, 1.0, 11)
    return b


def isais_nook():
    return plank_bed(560, 800, 700) + samovar(300, 730, 1.0) + plank_bed(1300, 800, 500)


def but_im_in_siberia():
    b = b7_barrack(True, True, (700,), stove_x=1380) + glow(700, 520, 520, "#ffcc66", .3)
    b += isai(800, 860, 1.7, 1, arm=[(26, 40), (52, 70)], arm2=[(-10, 60), (12, 116)])
    b += skuratov(500, 870, 1.6, 1, arm=[(30, 20), (70, 10)], arm2=[(10, 70), (30, 112)])
    b += convict(1130, 880, 1.6, -1, hair="#2a1c14", wide=1.2, moust="#2a1c14", arm=[(40, 40), (60, 20)], arm2=[(0, 70), (20, 110)])
    b += b7_audience([160, 280, 1450], 660, 1.0, 12)
    b += b7_candles((820, 680, 1.0))
    return b


def isais_sabbath():
    b = b7_barrack(True, True, (1260,)) + rect(0, 0, W, H, "#0a0814", 0, op(.2))
    b += glow(620, 560, 520, "#ffcc66", .5)
    b += rect(430, 640, 360, 24, "#8a6a40", 4) + rect(446, 664, 18, 170, "#5a3e22") + rect(756, 664, 18, 170, "#5a3e22") + rect(440, 640, 340, 10, "#f2ecdc")
    b += rect(560, 610, 130, 30, "#e8e0c8", 3) + line(625, 612, 625, 640, "#7a6a50", 3)
    b += "".join(g(path("M0 0 L0 -70", "none", "#f4efe2", 14) + path("M0 -70 C10 -88 6 -96 0 -98 C-6 -96 -8 -88 0 -70 Z", "#ffc83a"), x, 640, 1) + glow(x, 560, 130, "#ffd27a", .5) for x in (480, 740))
    b += isai(620, 880, 1.9, 1, coat="#c8b890", arm=[(30, 40), (50, 8)], arm2=[(0, 60), (40, 60)], tilt=-8)
    b += g(rect(16, -318, 16, 14, "#161214", 3), 620, 880, 1.9 * .86, 1)
    b += b7_audience([160, 250, 330, 1000, 1100, 1210, 1330], 780, 1.35, 14)
    return b


def march_to_the_bath():
    b = sky_winter(h=600) + glow(1250, 160, 380, "#fff4d8", .5) + hill(520, "#b8c4d4", 4, 20)
    b += house(180, 560, .9, "#d8cdb0", "#6a4a3a") + house(620, 540, .8, "#c8d4b8", "#5a4a5a") + house(1400, 560, .85, "#d8bfa4", "#3f6a4a")
    b += snow_ground(560, 4) + path("M0 760 L1600 640 L1600 900 L0 900 Z", "#cdd6e2")
    for i, (x, y) in enumerate(((380, 720), (620, 745), (860, 770), (1100, 800))):
        b += convict(x, y, 1.1 + i * .08, 1, hair="#2a1c14", wide=1.0 + (i % 2) * .2, arm=[(20, 60), (30, 110)]) + convict(x - 110, y + 14, 1.14 + i * .08, 1, hair="#8a6a3a", coat=CONV2)
    b += soldier(300, 790, 1.2, 1) + soldier(1180, 880, 1.45, -1)
    b += peasant(1470, 640, .8, -1) + peasantwoman(110, 620, .8, 1)
    b += snowfall(5, 60, .5)
    return b


def bath_hell():
    b = rect(0, 0, W, H, "#5a3e2a") + vgrad(0, 0, W, H, "#3a2a1e", "#8a6a48", "#4a3220")
    b += rect(0, 380, W, 40, "#6a4a30") + rect(0, 520, W, 36, "#6a4a30") + rect(0, 660, W, 30, "#6a4a30")
    b += window_barred(1300, 120, 150, 100) + glow(1370, 170, 300, "#ffd8a0", .45) + glow(300, 260, 380, "#ffc060", .3)
    r = R(21)
    for y, n, sc in ((380, 12, .72), (520, 11, .86), (660, 9, 1.0)):
        for i in range(n):
            b += b7_bather(60 + i * (1500 / n) + r.uniform(-30, 30), y, sc, r.choice([0, 2, 2, 1]), r.choice(["#d8a888", "#c89878", "#e0b494"]))
    b += b7_tub(300, 800, 1.2) + b7_tub(900, 830, 1.3) + b7_tub(1300, 790, 1.1)
    b += b7_bather(560, 870, 1.5, 2, "#d0a080") + b7_bather(1100, 880, 1.4, 1, "#c89878")
    b += "".join(ell(r.uniform(0, W), r.uniform(100, 800), r.uniform(120, 300), r.uniform(40, 90), "#f4eee4", op(f"{r.uniform(.1, .26):.2f}")) for _ in range(16))
    b += rect(0, 0, W, H, "#e8e0d0", 0, op(.12))
    return b


def petrov_washes():
    b = rect(0, 0, W, H, "#7a5a3c") + vgrad(0, 0, W, H, "#4a3624", "#a07a52", "#4a3220") + rect(0, 560, W, 40, "#6a4a30") + rect(0, 700, W, 200, "#4a3222")
    b += glow(800, 300, 600, "#ffd8a0", .45)
    r = R(8)
    for i in range(10):
        b += b7_bather(60 + i * 160, 560, .75, r.choice([0, 1, 2]), "#d0a484")
    b += rect(520, 560, 560, 30, "#8a6a40", 4)
    b += goryanchikov(760, 730, 1.7, 1, sit=True, coat="#e8e2d4", trousers="#d8d0c0", chained=False, arm=[(20, 50), (40, 90)], arm2=[(10, 70), (30, 110)])
    b += petrov(900, 860, 1.7, -1, sit=True, seat="#6a4a2c", coat="#d8c0a0", chained=False, arm=[(40, 30), (80, 60)], arm2=[(10, 70), (30, 110)]) 
    b += b7_tub(700, 850, 1.5) + baklushin(1250, 850, 1.7, -1, coat="#e0d6c0", chained=False, arm=[(20, 50), (40, 100)])
    b += ell(800, 500, 700, 160, "#f4eee4", op(.14)) + rect(0, 0, W, H, "#f0e8d8", 0, op(.1))
    return b


def tea_for_petrov():
    b = b7_barrack(True, True, (1240,), stove_x=240) + glow(760, 520, 520, "#ffcc66", .5)
    b += rect(560, 640, 440, 18, "#8a6a40", 4) + rect(580, 658, 18, 180, "#5a3e22") + rect(960, 658, 18, 180, "#5a3e22")
    b += samovar(780, 640, 1.2) + cup(640, 640, 1.2) + cup(900, 640, 1.2)
    b += goryanchikov(480, 880, 1.6, 1, sit=True, seat="#5a3e22", chained=False, arm=[(40, 30), (74, 4)], arm2=[(10, 70), (30, 110)])
    b += petrov(1100, 880, 1.6, -1, sit=True, seat="#5a3e22", chained=False, arm=[(40, 30), (74, 6)], arm2=[(10, 70), (30, 110)])
    b += b7_candles((1000, 640, 1.0))
    return b


def baklushin_jester():
    b = b7_barrack(True, True, (1260,), stove_x=1380) + glow(700, 520, 520, "#ffcc66", .45)
    b += baklushin(760, 880, 1.8, 1, arm=[(50, 20), (88, -22)], arm2=[(-20, 60), (-30, 110)], tilt=-10)
    b += goryanchikov(1130, 880, 1.6, -1, sit=True, seat="#5a3e22", chained=False, arm=[(30, 40), (60, 40)])
    b += cup(1010, 760, 1.1)
    b += b7_audience([250, 340, 1450, 520], 700, 1.15, 17)
    b += b7_candles((600, 640, 1.0))
    return b


def door_kicked_in():
    b = b7_german_room() + b7_coffee_table(820, 640)
    b += rect(980, 480, 400, 40, "#6a2a2a", 8) + rect(1000, 440, 360, 60, "#7a3a3a", 14) + rect(980, 520, 400, 120, "#5a2222", 8)
    b += woman(1130, 640, 1.7, -1, sit=True, dress="#4f6f9c", hair="#e2b45c", style="bun", wide=.7, tilt=-4)
    b += woman(1270, 640, 1.6, -1, sit=True, dress="#4a3a4a", hair="#8a8a86", style="bun", wide=.7, arm=[(10, 60), (-20, 70)])
    b += man(560, 860, 1.65, 1, sit=True, seat="#5a3a24", coat="#2a2230", trousers="#1e1a24", hair="#7a5a3a", moust="#7a5a3a", wide=.9, shirt="#fff")
    b += man(380, 860, 1.8, 1, sit=True, seat="#5a3a24", coat="#5a5a5a", trousers="#3a3a3a", hair="#8a8a86", wide=1.5)
    b += rect(40, 140, 220, 520, "#4a3a2c", 6) + path("M200 140 L270 160 L268 650 L190 640 Z", "#6a4a30")
    b += man(200, 880, 1.9, 1, coat="#4a5a50", trousers="#3a3a40", hair="#d0b070", style="short", arm=[(30, 20), (50, -30)], arm2=[(-10, 60), (10, 110)])
    return b


def pistol_at_german():
    b = b7_german_room() + rect(0, 0, W, H, "#201408", 0, op(.18))
    b += woman(1280, 660, 1.7, -1, sit=True, dress="#4f6f9c", hair="#e2b45c", style="bun", wide=.7, arm=[(20, 20), (20, -50)], arm2=[(10, 30), (20, -60)])
    b += woman(1440, 660, 1.5, -1, sit=True, dress="#4a3a4a", hair="#8a8a86", style="bun", wide=.7, arm=[(10, 30), (14, -40)])
    b += man(960, 880, 1.9, -1, sit=True, seat="#5a3a24", coat="#2a2230", trousers="#1e1a24", hair="#7a5a3a", moust="#7a5a3a", wide=.9, shirt="#fff", tilt=-6, arm2=[(-20, 80), (-30, 40)])
    b += man(420, 880, 2.0, 1, coat="#4a5a50", trousers="#3a3a40", hair="#d0b070", arm=[(70, 10), (140, 0)], arm2=[(-10, 70), (0, 118)])
    sh = (-262) * 2.0
    b += b7_pistol(420 + 140 * 2.0, 880 + (sh + 0) + 0, 2.0)
    b += rect(0, 0, W, H, "#1a0c04", 0, op(.08))
    return b


def louisa_at_dusk():
    b = vgrad(0, 0, W, 600, "#20284a", "#5a4a68", "#d89a6a")
    b += hill(470, "#2a2a3a", 3, 10) + house(300, 640, 1.0, "#a89878", "#4a3a3a", lit=True) + house(1250, 640, 1.1, "#b0a088", "#3a3a4a", lit=True)
    b += vgrad(0, 640, W, 260, "#4a4036", "#1c1612") + path("M500 640 L1100 640 L1500 900 L100 900 Z", "#5a4e42")
    b += glow(800, 400, 460, "#ffc873", .25)
    b += tree(80, 700, 380, leaf=("#2a3a2c", "#344a34", "#223022"), seed=4)
    b += woman(760, 880, 1.9, 1, dress="#4f6f9c", hair="#e2b45c", style="bun", arm=[(40, 40), (70, 30)], arm2=[(30, 50), (62, 70)], tilt=6)
    b += man(930, 880, 1.9, -1, coat="#4a5a50", trousers="#3a3a40", hair="#d0b070", arm=[(30, 40), (40, 20)], arm2=[(20, 50), (-30, 40)], tilt=-8)
    b += rect(1380, 560, 10, 140, "#2a1a10") + glow(1385, 560, 150, "#ffc873", .6) + rect(1374, 540, 22, 28, "#ffe8a0")
    return b


def green_street():
    b = sky_winter("#9aa8bc", "#d0d6de", "#ece4d6", 520) + hill(500, "#a8b4c4", 5, 18) + palisade(0, 1600, 470, 150, "#5a4a3a", 4) + snow_ground(480, 6)
    b += rect(0, 470, W, 430, "#d6dde8", 0, op(.85))
    for k, x in enumerate(range(60, 1560, 90)):
        s = .62
        b += soldier(x, 560, s, 1) if k % 2 == 0 else soldier(x, 560, s, 1, coat="#5e5e56")
    for k, x in enumerate(range(100, 1560, 90)):
        b += soldier(x, 650, .8, -1)
    b += path("M0 590 L1600 590 L1600 622 L0 622 Z", "#c9d0dc")
    b += convict(800, 606, .55, 1, hair="#d0b070", chained=False, coat="#a89a86") 
    b += officer(560, 880, 1.9, 1, coat="#3c4258", chain=False, tilt=14, arm=[(10, 70), (16, 120)], arm2=[(0, 70), (-6, 110)])
    b += soldier(1000, 880, 1.8, -1) + line(300, 820, 340, 840, GOLD, 6) + path("M280 830 l40 -6 l8 14 l-40 8 Z", GOLD)
    b += snowfall(9, 50, .4)
    return b


# ---------------------------------------------------------------- lists
_H = lambda n: getattr(H7, n) if H7 else None
SCENES_7 = [
    ("I.8", 1, "701_knife_in_the_beam", _H("knife_in_the_beam")),
    ("I.8", 4, "702_lucka_sewing", lucka_sewing),
    ("I.8", 15, "703_lucka_and_the_major", lucka_and_the_major),
    ("I.8", 23, "704_majors_empty_study", _H("majors_empty_study")),
    ("I.8", 26, "705_roasted_barrack", roasted_barrack),
    ("I.8", 30, "706_hundred_and_five", hundred_and_five),
    ("I.9", 1, "707_christmas_eve_yard", _H("christmas_eve_yard")),
    ("I.9", 2, "708_pledger_and_isai", pledger_and_isai),
    ("I.9", 16, "709_isais_corner", _H("isais_corner")),
    ("I.9", 17, "710_but_im_in_siberia", but_im_in_siberia),
    ("I.9", 33, "711_isais_sabbath", isais_sabbath),
    ("I.9", 40, "712_gate_in_frost", _H("gate_in_frost")),
    ("I.9", 41, "713_march_to_the_bath", march_to_the_bath),
    ("I.9", 42, "714_the_bath_hell", bath_hell),
    ("I.9", 43, "715_petrov_washes", petrov_washes),
    ("I.9", 45, "716_tea_for_petrov", tea_for_petrov),
    ("I.9", 46, "717_baklushin_the_jester", baklushin_jester),
    ("I.9", 57, "718_german_town_street", _H("german_town_street")),
    ("I.9", 59, "719_the_door_kicked_in", door_kicked_in),
    ("I.9", 75, "720_pistol_at_the_german", pistol_at_german),
    ("I.9", 89, "721_louisa_at_dusk", louisa_at_dusk),
    ("I.9", 91, "722_the_green_street", green_street),
]
PART_ART_7 = {"I.8": "702_lucka_sewing", "I.9": "707_christmas_eve_yard"}
FIGURES_7 = [
    {"part": "I.8", "after": 5, "art": "702_lucka_sewing", "caption": "Lucka sews a shirt on the plank-bed and tells his tale", "caption_ru": "Лучка шьёт рубашку на нарах и рассказывает"},
    {"part": "I.9", "after": 3, "art": "708_pledger_and_isai", "caption": "Isai Fomich takes a pledge", "caption_ru": "Исай Фомич принимает заклад"},
    {"part": "I.9", "after": 34, "art": "711_isais_sabbath", "caption": "Isai Fomich keeps his Sabbath", "caption_ru": "Исай Фомич встречает субботу"},
    {"part": "I.9", "after": 43, "art": "714_the_bath_hell", "caption": "The convicts' bath", "caption_ru": "Арестантская баня"},
    {"part": "I.9", "after": 76, "art": "720_pistol_at_the_german", "caption": "Baklushin and the German", "caption_ru": "Баклушин и немец"},
]

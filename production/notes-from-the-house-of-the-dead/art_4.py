#!/usr/bin/env python3
"""Notes from the House of the Dead, block 4 (chapter I.4): the pictures with people (the no-people ones are in art_4h.py)."""
from dead_common import *
try:
    import art_4h as H
except ImportError:
    H = None

FL = 790
HT = 900


# ---------------------------------------------------------------- helpers
def b4_lie(fn, x, y, s=1.0, head="L", prone=False, **k):
    """a figure lying on a bed: feet at (x, y), the head to the left (L) or right (R); face up unless prone"""
    if head == "L":
        rot, fl = (-90, -1) if prone else (-90, 1)
    else:
        rot, fl = (90, 1) if prone else (90, -1)
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot}) scale({s})">{fn(0, 0, 1, fl, **k)}</g>'


def b4_room(night=True, light=None, vault=True):
    b = barrack_wall("#8a7a62", FL - 130)
    b += rect(0, FL - 130, W, 20, "#2a1e16") + vgrad(0, FL - 110, W, HT - FL + 110, "#3a2c22", "#1a1210")
    b += "".join(line(800 + (x - 800) * .5, FL - 110, x, HT, "#000", 3, op(.25)) for x in range(-400, 2000, 160))
    if night:
        b += rect(0, 0, W, HT, "#120a18", 0, op(.42))
    return b


def b4_haze(seed, n=7, col="#d8c8a0", o=.05):
    r = R(seed)
    return "".join(ell(r.uniform(100, 1500), r.uniform(120, 520), r.uniform(120, 260), r.uniform(24, 50), col, op(o)) for _ in range(n))


def b4_bed(x, y, w=620, s=1.0, flip=1):
    return plank_bed(x, y, w, s, flip)


def b4_hosp_bed(x, y, w=420, blanket="#e8e4da"):
    """hospital bed seen from the side: (x, y) = floor under the middle"""
    b = rect(x - w / 2, y - 70, 12, 70, "#4a3a2c") + rect(x + w / 2 - 12, y - 70, 12, 70, "#4a3a2c") + rect(x - w / 2 - 6, y - 112, 14, 42, "#5a4a3a") + rect(x + w / 2 - 8, y - 96, 14, 26, "#5a4a3a")
    b += rect(x - w / 2, y - 86, w, 22, "#d8d2c0", 8) + ell(x - w / 2 + 56, y - 98, 48, 14, "#f0ece0")
    return b


def b4_knife(x, y, ang=-30, L=70):
    a = math.radians(ang)
    return line(x, y, x + L * math.cos(a), y + L * math.sin(a), "#dfe3ea", 7) + line(x, y, x - 14 * math.cos(a), y - 14 * math.sin(a), "#3a2a20", 10)


def b4_cap(x, y, col="#7a2a2a", s=1.0):
    return g(path("M-22 0 C-22 -28 22 -28 22 0 Z", col) + rect(-24, -2, 48, 8, "#4a1818", 3), x, y, s)


def b4_boot(x, y, s=1.0):
    return g(path("M0 0 L0 -50 L30 -50 L34 -14 L70 -8 L70 8 L0 8 Z", "#3a2418") + rect(-2, 8, 74, 8, "#2a1810"), x, y, s)


def b4_lantern(x, y, s=1.0):
    """a many-coloured paper lantern, glowing"""
    b = glow(0, -50, 170, "#ffb860", .55) + ell(0, -50, 52, 62, "#e8b04a")
    cols = ["#c8423a", "#3a8a5a", "#4a6aaa", "#e8c84a"]
    for i, c in enumerate(cols):
        b += path(f"M{-52+i*26} -50 C{-52+i*26} -92 {-26+i*26} -108 {-26+i*26} -108 L{-26+i*26} 8 C{-26+i*26} 8 {-52+i*26} -8 {-52+i*26} -50 Z", c, None, 0, op(.75))
    b += rect(-30, -116, 60, 10, "#3a2418", 3) + rect(-30, 6, 60, 10, "#3a2418", 3) + line(0, -116, 0, -150, "#3a2418", 3)
    return g(b, x, y, s)


# ---------------------------------------------------------------- 401: the last roll-call
def roll_call():
    b = b4_room()
    b += window_barred(1120, 190, 170, 120, True) + window_barred(260, 190, 170, 120, True)
    b += b4_bed(260, FL - 20, 560) + b4_bed(1420, FL - 20, 520)
    b += stove(800, FL - 150, .8)
    # the invalid on his cot stitching boots (right)
    b += man(1400, FL - 20, 1.0, -1, coat="#5a5648", trousers="#3a3830", hair="#8a8a86", style="short", moust="#8a8a86", sit=True, arm=[(30, 60), (64, 108)], arm2=[(10, 70), (54, 100)]) + b4_boot(1300, FL - 140, 1.0)
    # prisoners drawn up, being counted
    xs = [540, 650, 760, 870, 980, 1080]
    for i, x in enumerate(xs):
        fn = [akim, convict, petrov, goryanchikov, convict, sirotkin][i]
        k = {"hair": "#3a2a1a"} if fn is convict else {}
        b += fn(x, FL + (i % 2) * 24, .94 + (i % 2) * .05, 1 if i < 3 else 1, **k)
    # the sergeant counting with a pointing hand, two soldiers behind him
    b += soldier(150, FL + 8, 1.0, 1) + soldier(260, FL - 6, .96, 1)
    b += sergeant(400, FL + 22, 1.04, 1, arm=[(46, 40), (96, 0)])
    b += tallow(70, 600, 1.2) + tallow(1230, 520, 1.1) + tallow(850, 330, 1.0)
    b += b4_haze(4)
    return b


# ---------------------------------------------------------------- 403: Dutov flies at the officer (silhouettes)
def dutov_knife():
    b = rect(0, 0, W, HT, "#241a24") + vgrad(0, 0, W, HT, "#2a2030", "#150e16")
    b += barrack_wall("#4a3e38", 640)[0:0]
    b += rect(0, 640, W, 260, "#1a1210") + rect(0, 0, W, 640, "#2c2228")
    b += "".join(rect(x, 60, 8, 580, "#00000030") for x in range(60, W, 140))
    # the open door on the right with the cold light of the yard
    b += glow(1280, 380, 520, "#cfe0f0", .5) + rect(1160, 140, 260, 520, "#b9cfe6") + rect(1160, 140, 260, 520, "#e6eef8", 0, op(.4)) + rect(1150, 130, 16, 540, "#1a1210") + rect(1414, 130, 16, 540, "#1a1210")
    b += path("M1160 660 L1420 660 L1560 900 L1000 900 Z", "#c8d6e6", None, 0, op(.55))
    S = dict(coat="#0f0d14", trousers="#0f0d14", shirt="#0f0d14")
    # watching convicts on the beds, dim
    b += b4_bed(300, 700, 560) + b4_bed(760, 640, 420)
    for x, st in ((200, 0), (320, 1), (450, 0), (700, 0), (830, 1)):
        b += convict(x, 700 if x < 600 else 640, .9, 1, chained=False, sit=True, coat="#3a3640", trousers="#2a2830", **({"arm": [(20, 60), (50, 90)]}))
    # the officer of the guard in the doorway, startled
    b += officer(1290, 690, 1.15, -1, coat="#0f0d14", trousers="#0f0d14", hair="#0f0d14", moust="#0f0d14", shirt="#1a1a22", arm=[(40, 20), (80, -10)], chain=False)
    b += man(1400, 690, 1.0, -1, coat="#0f0d14", trousers="#0f0d14", hair="#0f0d14", moust="#0f0d14", shirt="#1a1a22", wide=1.0) if False else ""
    b += soldier(1450, 700, 1.0, -1, coat="#0f0d14", trousers="#0f0d14", hair="#0f0d14", moust="#0f0d14", shirt="#1a1a22")
    # Dutov lunging with the knife
    k = dict(coat="#0f0d14", trousers="#0f0d14", hair="#0f0d14", shirt="#0f0d14")
    b += convict(930, 720, 1.1, 1, chained=False, arm=[(56, -20), (96, -70)], arm2=[(40, 50), (70, 20)], **k)
    hx, hy = 930 + 96 * 1.1, 720 + 1.1 * (-262 * 1.0 - 70)
    b += b4_knife(hx, hy, -50, 80)
    b += ell(930, 726, 90, 14, "#000", op(.4))
    return b


# ---------------------------------------------------------------- 404: the hospital, a condemned man and the doctor
def hospital_condemned():
    b = vgrad(0, 0, W, 640, "#d6d8d4", "#bfc4c6") + rect(0, 640, W, 260, "#8a7a68") + vgrad(0, 640, W, 260, "#8a7a68", "#4a3a30")
    b += rect(0, 620, W, 22, "#6a5c4c")
    # tall window with morning light
    b += rect(1090, 90, 300, 400, "#4a3a2c") + rect(1104, 104, 272, 372, "#dfeaf4") + line(1240, 104, 1240, 476, "#4a3a2c", 8) + line(1104, 290, 1376, 290, "#4a3a2c", 8)
    b += "".join(rect(1104 + 66 * k, 104, 6, 372, "#1a1a1e") for k in (1, 2, 3)) + path("M1104 476 L1376 476 L1180 900 L-200 900 Z", "#fff6e0", None, 0, op(.18))
    b += path("M1104 104 L1376 104 L1000 640 L540 640 Z", "#fff6e0", None, 0, op(.10))
    # far beds with a sleeper
    b += b4_hosp_bed(300, 640, 440) + b4_lie(convict, 480, 548, .72, "L", chained=False, coat="#d8d4c8", trousers="#c8c4b8", shirt="#f0ece0")
    b += path("M170 520 L470 520 L470 560 L170 560 Z", "#e8e4da")
    b += rect(40, 120, 12, 500, "#b8b8b2") + rect(0, 0, 0, 0, "#000")
    # near bed: the condemned man sits on the edge, the doctor stands by him
    b += b4_hosp_bed(620, 800, 560)
    b += convict(540, 800, 1.18, 1, chained=False, sit=True, coat="#d8d4c8", trousers="#c8c4b8", shirt="#f0ece0", hair="#241a14", moust="#241a14",
                 arm=[(20, 70), (70, 120)], arm2=[(10, 80), (50, 150)], tilt=10)
    b += doctor(900, 830, 1.2, -1, arm=[(50, 40), (96, 10)])
    b += rect(0, 0, 0, 0, "#000")
    b += b4_haze(8, 4, "#ffffff", .08)
    return b


# ---------------------------------------------------------------- 405: Orlov brought in
def orlov_brought_in():
    b = b4_room(True)
    b += window_barred(1230, 160, 170, 120, True)
    # candles
    b += b4_bed(560, FL + 10, 820) + b4_bed(1390, FL - 40, 380)
    # Orlov lying prone, head to the right, back covered with a cloth
    b += b4_lie(orlov, 360, FL - 112, 1.0, "R", prone=True, chained=False, coat="#cfc8b8", trousers="#6a6456", shirt="#cfc8b8", hair="#0a0808")
    b += path("M440 " + str(FL - 150) + " C520 " + str(FL - 178) + " 660 " + str(FL - 170) + " 700 " + str(FL - 134) + " L690 " + str(FL - 108) + " L450 " + str(FL - 104) + " Z", "#e8e2d2", None, 0, op(.9))
    # convicts tending him
    b += goryanchikov(930, FL + 10, 1.05, -1, arm=[(50, 70), (90, 110)], coat="#6a655e")
    b += baklushin(1090, FL + 22, 1.05, -1, arm=[(50, 50), (80, 90)])
    b += sirotkin(1240, FL + 20, .98, -1)
    # one with the water bowl and one at the foot with a candle
    b += ell(850, FL - 30, 44, 12, "#7a5a3a") + ell(850, FL - 36, 38, 8, "#8ab0cc")
    b += petrov(130, FL + 20, 1.05, 1, arm=[(30, 70), (70, 100)])
    b += candle(700, FL - 130, 1.4) + tallow(1180, 470, 1.2) + tallow(180, 430, 1.0)
    b += b4_haze(11)
    return b


# ---------------------------------------------------------------- 406: the maidan
def maidan():
    b = b4_room(True)
    b += window_barred(700, 150, 170, 120, True)
    b += b4_bed(260, FL - 30, 560) + b4_bed(1380, FL - 30, 560)
    # background workers: boots and sewing on the beds, each with a candle
    b += convict(200, FL - 30, .92, 1, chained=False, sit=True, arm=[(40, 60), (70, 108)]) + b4_boot(300, FL - 130, .9) + tallow(340, FL - 70, 1.0)
    b += isai(420, FL - 30, 1.0, 1, sit=True, arm=[(40, 50), (66, 100)])
    b += tallow(530, FL - 76, .9)
    b += convict(1400, FL - 30, .92, -1, chained=False, sit=True, arm=[(40, 60), (70, 108)]) + tallow(1250, FL - 76, 1.0)
    b += akim(1250, FL - 30, .98, -1, sit=True, arm=[(30, 60), (66, 100)])
    # the gamblers in a ring around the spread carpet
    b += ell(820, FL + 62, 270, 46, "#5a1e22") + ell(820, FL + 62, 232, 36, "none", f'stroke="{GOLD}" stroke-width="3" opacity=".5"')
    for cx, cy in ((750, FL + 56), (800, FL + 76), (860, FL + 60), (900, FL + 74), (820, FL + 50), (700, FL + 70)):
        b += ell(cx, cy, 11, 6, "#b88a4a") + ell(cx, cy - 2, 11, 4, "#d8a860")
    b += skuratov(600, FL + 70, 1.0, 1, sit=True, arm=[(40, 50), (92, 90)])
    b += baklushin(1040, FL + 70, 1.0, -1, sit=True, arm=[(40, 60), (90, 96)])
    b += gazin(820, FL - 20, 1.0, 1, sit=True, arm=[(40, 40), (70, 70)], arm2=[(40, 50), (80, 90)])
    b += convict(930, FL - 6, .9, -1, chained=False, sit=True, hair="#3a2a1a")
    b += candle(820, FL + 100, 1.5)
    b += b4_haze(5, 10, "#d8c8a0", .07)
    return b


# ---------------------------------------------------------------- 407: Akim Akimych and the lantern
def akim_lantern():
    b = b4_room(True)
    # the door by which the narrator lies
    b += rect(1360, 170, 200, FL - 190, "#3a2c22") + rect(1366, 176, 188, FL - 202, "#4a3828") + rect(1360, 340, 200, 10, "#1a1410") + circ(1380, 480, 8, "#8a8a92")
    b += rect(1500, 400, 36, 50, "#2a2a30", 4) + path("M1510 400 Q1518 372 1526 400", "none", "#2a2a30", 6)
    b += window_barred(560, 170, 170, 120, True)
    b += b4_bed(560, FL + 6, 760) + b4_bed(1180, FL + 6, 600)
    # Akim sits on his bed, lantern on his knees, paste pot and strips of paper
    b += akim(620, FL + 6, 1.15, 1, sit=True, arm=[(40, 60), (96, 96)], arm2=[(20, 80), (84, 100)], tilt=6)
    b += b4_lantern(790, FL - 100, 1.0)
    b += rect(930, FL - 112, 40, 40, "#8a6a3a", 4) + rect(918, FL - 120, 64, 10, "#6a4a2a", 3) + path("M980 " + str(FL - 90) + " L1030 " + str(FL - 120) + " L1030 " + str(FL - 100) + " L980 " + str(FL - 70) + " Z", "#c8423a")
    b += tallow(450, FL - 130, 1.2)
    # the narrator lying head to head on the other bed, by the door
    b += b4_lie(goryanchikov, 1470, FL - 100, 1.0, "L", chained=False, coat="#77716a")
    b += tallow(1230, FL - 90, .9)
    b += b4_haze(7)
    return b


# ---------------------------------------------------------------- 408: the highlanders
def highlanders():
    b = b4_room(True)
    b += window_barred(1150, 170, 170, 120, True) + b4_bed(760, FL + 6, 1500)
    S = dict(sit=True)
    # the gloomy Chechen, arms crossed, looking from under his brows
    b += tatar(270, FL + 6, 1.1, 1, wide=1.2, hair="#1a1210", moust="#1a1210", arm=[(26, 60), (-10, 90)], arm2=[(0, 70), (30, 80)], tilt=-6, sit=True)
    # the old Lezgin
    b += tatar(560, FL + 6, 1.0, 1, hair="#5a5a58", beard=("#8a8a86", 26), tall=1.0, wide=.9, sit=True, arm=[(30, 60), (76, 100)])
    # Nurra: short, Hercules-built, blond, cheerful
    b += tatar(870, FL + 6, 1.0, -1, hair="#e8d080", wide=1.5, tall=.88, sit=True, arm=[(40, 60), (84, 96)])
    # the three Dagestan brothers: elder two and Aley
    b += tatar(1110, FL + 6, 1.0, -1, hair="#0e0c0c", moust="#0e0c0c", wide=1.1, sit=True)
    b += aley(1330, FL + 6, .98, -1, sit=True, arm=[(30, 60), (70, 98)])
    b += b4_cap(1330 + 6, FL - 400, "#a82a2a", 1.0)[0:0]
    b += tallow(720, FL - 90, 1.2) + tallow(1020, FL - 90, 1.0) + tallow(150, FL - 90, 1.0)
    b += b4_haze(9)
    return b


# ---------------------------------------------------------------- 410: Aley and the narrator talk
def aley_talk():
    b = b4_room(True)
    b += window_barred(1250, 170, 170, 120, True) + window_barred(320, 170, 170, 120, True)
    b += b4_bed(800, 670, 1500)
    b += b4_lie(aley, 1450, 556, 1.1, "L", chained=False, arm=[(40, -14), (12, -64)], arm2=[(40, -14), (12, -64)])
    b += b4_bed(800, FL - 10, 1500)
    b += b4_lie(goryanchikov, 1450, 660, 1.25, "L", chained=False)
    b += tallow(500, FL - 110, 1.2) + tallow(1050, FL - 200, 1.0)
    b += glow(560, 300, 340, "#ffc873", .25)
    b += b4_haze(13, 5)
    return b


# ---------------------------------------------------------------- 411: Aley serves the narrator
def aley_helps():
    b = b4_room(True)
    b += window_barred(800, 170, 170, 120, True)
    b += b4_bed(420, FL - 6, 780) + b4_bed(1240, FL - 6, 520)
    b += goryanchikov(420, FL - 6, 1.15, 1, sit=True, coat="#77716a", arm=[(30, 60), (70, 100)], tilt=-4)
    # Aley holds out a cup of tea and has a kettle on a stool
    b += aley(850, FL + 14, 1.0, -1, arm=[(-50, 54), (-92, 44)], arm2=[(-10, 60), (10, 100)])
    b += cup(758, FL - 142 + 0, .9)
    b += rect(980, FL - 90, 70, 18, "#4a3624", 4) + rect(990, FL - 72, 8, 72, "#4a3624") + rect(1030, FL - 72, 8, 72, "#4a3624")
    b += path("M985 " + str(FL - 90) + " C975 " + str(FL - 150) + " 1050 " + str(FL - 150) + " 1045 " + str(FL - 90) + " Z", "#9a6a30") + path("M1045 " + str(FL - 120) + " q30 -10 36 -34", "none", "#9a6a30", 8)
    b += path("M1010 " + str(FL - 150) + " q-14 -30 4 -60 q14 -30 -4 -50", "none", "#ffffff", 5, op(.4))
    # a sleeper behind
    b += b4_lie(convict, 1500, FL - 100, .9, "L", chained=False)
    b += tallow(640, FL - 120, 1.3) + tallow(1100, FL - 150, 1.0)
    b += glow(700, 560, 360, "#ffc873", .2)
    b += b4_haze(3, 4)
    return b


# ---------------------------------------------------------------- 412: the reading lesson
def reading_lesson():
    b = b4_room(True)
    b += rect(0, 0, W, HT, "#120a18", 0, op(.15))
    b += b4_bed(800, FL - 20, 1500)
    # a box between them with the New Testament
    b += rect(700, FL - 118, 200, 120, "#6a4a2a", 4) + rect(690, FL - 128, 220, 16, "#8a6a3a", 4)
    b += path(f"M730 {FL-132} L800 {FL-146} L870 {FL-132} L870 {FL-124} L800 {FL-136} L730 {FL-124} Z", "#efe6d2") + path(f"M800 {FL-146} L800 {FL-136}", "none", "#6a5a42", 3) + rect(726, FL - 134, 148, 5, "#1a1210")
    b += goryanchikov(530, FL + 4, 1.12, 1, sit=True, coat="#77716a", arm=[(40, 40), (90, 90)], tilt=14)
    b += aley(1070, FL + 4, 1.04, -1, sit=True, arm=[(30, 40), (-20, 90)], arm2=[(40, 50), (-60, 96)], tilt=16)
    b += candle(884, FL - 128, 1.4)
    b += glow(850, 520, 520, "#ffc873", .3)
    # a sleeper behind, others in shadow
    b += b4_lie(convict, 1500, FL - 140, .8, "L", chained=False, coat="#4a4640") + tallow(240, FL - 120, 1.0)
    return b


# ---------------------------------------------------------------- 413: Aley tells his brothers
def aley_tells_brothers():
    b = b4_room(True)
    b += window_barred(700, 170, 170, 120, True)
    b += b4_bed(500, FL, 900) + b4_bed(1280, FL, 600)
    b += tatar(300, FL + 4, 1.05, 1, hair="#0e0c0c", moust="#0e0c0c", wide=1.2, sit=True, arm=[(30, 40), (-6, 80)], arm2=[(0, 70), (40, 80)])
    b += tatar(520, FL + 4, 1.0, 1, hair="#3a3a38", moust="#3a3a38", wide=1.0, sit=True, arm=[(30, 60), (60, 100)])
    # Aley standing, his hands raised, speaking with passion
    b += aley(820, FL + 14, 1.08, -1, arm=[(-50, 30), (-96, -20)], arm2=[(-30, 40), (-70, 20)])
    b += tatar(1130, FL + 4, 1.0, -1, hair="#0e0c0c", moust="#0e0c0c", sit=True, arm=[(30, 60), (60, 100)])
    b += goryanchikov(1330, FL + 4, .98, -1, sit=True, coat="#77716a", arm=[(30, 60), (60, 100)], tilt=-6)
    b += tallow(700, FL - 150, 1.0) + tallow(1050, FL - 150, 1.0) + tallow(200, FL - 90, 1.0)
    b += glow(820, 420, 380, "#ffc873", .22)
    b += b4_haze(6)
    return b


# ---------------------------------------------------------------- 415: the Poles and Isai Fomich
def poles_and_isai():
    b = b4_room(True)
    b += window_barred(1200, 170, 170, 120, True) + b4_bed(450, FL - 6, 900)
    # the six Poles together in their corner
    pl = [(130, 1.0, 1), (260, 1.04, 1), (390, 1.0, -1), (520, 1.02, 1), (650, .98, -1), (780, 1.0, -1)]
    for i, (x, s, fl) in enumerate(pl):
        b += pole(x, FL - 4, s, fl, sit=True, hair=["#1a1612", "#4a3a28", "#1a1612", "#6a6a60", "#2a2018", "#1a1612"][i], arm=[(30, 56), (60, 96)], tilt=(i - 2) * 3)
    b += candle(450, FL - 112, 1.3) + tallow(900, FL - 110, 1.0)
    # little Isai Fomich in front, comic, hands lifted; two Poles smile at him
    b += isai(1100, FL + 40, 1.12, -1, arm=[(-40, 50), (-80, 20)], arm2=[(-30, 40), (-60, 0)], tilt=-8)
    b += convict(1420, FL + 22, 1.0, -1, hair="#3a2a1a", moust="#3a2a1a", sit=True, arm=[(30, 60), (60, 100)])
    b += convict(1330, FL + 30, 1.0, -1, hair="#6a4a2a", sit=True)
    b += tallow(1280, FL - 70, 1.0)
    b += b4_haze(15, 6)
    return b


# ---------------------------------------------------------------- 416: the first night
def first_night():
    b = b4_room(True)
    b += rect(0, 0, W, HT, "#0a0a1a", 0, op(.3))
    # moonlit window
    b += window_barred(1180, 150, 200, 150, True) + path("M1180 300 L1380 300 L1120 900 L700 900 Z", "#b8cce8", None, 0, op(.12))
    # sleeping rows on far beds
    b += b4_bed(420, 610, 740, .8) + b4_bed(1160, 610, 740, .8)
    for x, c in ((650, 1), (480, 2), (1300, 3), (1130, 4), (900, 5)):
        b += b4_lie(convict, x, 560, .62, "L", chained=False, coat=["#4a4640", "#5a5650"][c % 2])
    # an old believer sitting up reading by a candle
    b += peasant(190, 580, .8, 1, sit=True, hair="#9a9a96", beard=("#aaa8a2", 60), arm=[(30, 50), (60, 80)])
    b += tallow(300, 440, 1.0)
    # the narrator, sleepless, on the bare plank-bed, under the sheepskin
    b += b4_bed(760, FL + 40, 1400)
    b += b4_lie(goryanchikov, 1360, FL - 70, 1.12, "L", chained=False, coat="#77716a")
    b += path("M1150 704 C1190 676 1350 676 1392 704 L1396 772 L1150 772 Z", "#8a6a4a") + path("M1150 704 C1190 676 1350 676 1392 704", "none", "#e8dcc0", 10, op(.8))
    b += b4_haze(21, 4, "#9ab0d0", .08)
    return b


try:
    SCENES_4 = [
        ("I.4", 1, "401_roll_call", roll_call),
        ("I.4", 4, "402_locked_barrack_dusk", H.locked_barrack_dusk),
        ("I.4", 5, "403_dutov_knife", dutov_knife),
        ("I.4", 6, "404_hospital_condemned", hospital_condemned),
        ("I.4", 7, "405_orlov_brought_in", orlov_brought_in),
        ("I.4", 8, "406_maidan", maidan),
        ("I.4", 9, "407_akim_lantern", akim_lantern),
        ("I.4", 10, "408_highlanders", highlanders),
        ("I.4", 11, "409_dagestan_road", H.dagestan_road),
        ("I.4", 12, "410_aley_talk", aley_talk),
        ("I.4", 28, "411_aley_helps", aley_helps),
        ("I.4", 33, "412_reading_lesson", reading_lesson),
        ("I.4", 40, "413_aley_tells_brothers", aley_tells_brothers),
        ("I.4", 41, "414_paper_and_testament", H.paper_and_testament),
        ("I.4", 43, "415_poles_and_isai", poles_and_isai),
        ("I.4", 45, "416_first_night", first_night),
    ]
except AttributeError:
    SCENES_4 = []

PART_ART_4 = {"I.4": "406_maidan"}

FIGURES_4 = [
    {"part": "I.4", "after": 6, "art": "404_hospital_condemned", "caption": "In the hospital ward, a doctor with a man who awaits his punishment", "caption_ru": "В госпитале: доктор у арестанта накануне наказания"},
    {"part": "I.4", "after": 10, "art": "408_highlanders", "caption": "The highlanders on the plank-beds, with Nurra and Aley", "caption_ru": "Горцы на нарах: Нурра и Алей"},
    {"part": "I.4", "after": 27, "art": "410_aley_talk", "caption": "Aley thinks of Dagestan on the festival day", "caption_ru": "Алей думает о Дагестане в праздник"},
    {"part": "I.4", "after": 44, "art": "415_poles_and_isai", "caption": "The Poles in their corner, and little Isai Fomich", "caption_ru": "Поляки в своём углу и Исай Фомич"},
]

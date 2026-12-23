#!/usr/bin/env python3
"""Block 10 (II.1, the hospital) of Notes from the House of the Dead: people pictures here, no-people pictures in art_10h.py."""
from dead_common import *
try:
    import art_10h as HM
except ImportError:
    HM = None

GOWN, GOWNT, GREENB = "#6a4a30", "#d2cbb8", "#5a7a4a"


def b10_room(fy=640, tone=("#cdc7b2", "#a89f88"), dusk=False, wins=(200, 640, 1080), ww=200, wh=190, wy=130, floor=("#7a5a3c", "#33261a")):
    b = rect(0, 0, W, fy, tone[0]) + vgrad(0, 0, W, fy, tone[1], tone[0], tone[0]) + rect(0, fy - 90, W, 90, "#7b8a6a") + rect(0, fy - 94, W, 6, "#4a5a42")
    b += rect(0, 0, W, 40, "#00000022")
    b += vgrad(0, fy, W, H - fy, *floor)
    b += "".join(line(0, y, W, y, "#00000030", 2) for y in range(fy + 40, H, 55))
    for x in wins:
        sky = "#16203a" if dusk else "#bfd0c4"
        b += rect(x - 12, wy - 12, ww + 24, wh + 24, "#d8d2c0", 4) + rect(x, wy, ww, wh, sky)
        if not dusk:
            b += rect(x, wy, ww, wh, "#a8c8b0", 0, op(.35))
        b += line(x + ww / 2, wy, x + ww / 2, wy + wh, "#d8d2c0", 8) + line(x, wy + wh * .5, x + ww, wy + wh * .5, "#d8d2c0", 8)
        b += "".join(rect(x + ww * k / 4 - 2, wy, 4, wh, "#1a1a1e") for k in (1, 3))
    return b


def b10_bed(x, y, w=340, s=1.0, flip=1, cover="#8a8f86", legs=True):
    b = rect(-w / 2 - 8, -158, 14, 150, GREENB) + rect(w / 2 - 6, -120, 12, 112, GREENB) + rect(-w / 2, -100, w, 18, GREENB, 3)
    b += rect(-w / 2 + 4, -112, w - 8, 16, "#c9b98e", 6) + rect(-w / 2 + 4, -82, w - 8, 10, "#44522f")
    return g(b, x, y, s, flip)


def b10_lying(x, y, s=1.0, flip=1, w=340, cover="#8a8f86", hair="#2a1e16", pillow="#e8e2d2", pale=False, chained=False, beard=None, moust=None, hspot=None):
    b = b10_bed(0, 0, w, 1.0, 1, cover)
    b += ell(-w / 2 + 56, -122, 52, 16, pillow)
    hx = -w / 2 + 62
    b += head(hx, -150, hair, "short", beard, moust, tilt=-80)
    b += path(f"M{-w/2+98} -112 C{-w/2+130} -178 {w/2-150} -172 {w/2-60} -136 C{w/2-40} -130 {w/2-26} -120 {w/2-30} -108 L{-w/2+98} -108 Z", cover)
    b += path(f"M{-w/2+98} -112 C{-w/2+130} -178 {w/2-150} -172 {w/2-60} -136", "none", "#00000030", 4)
    if chained:
        b += rect(w / 2 - 44, -128, 22, 14, "#3a3a40", 4)
    return g(b, x, y, s, flip)


def b10_pat(fn, x, y, s=1.0, flip=1, **k):
    return fn(x, y, s, flip, **{**dict(coat=GOWN, trousers=GOWNT, chained=False), **k})


def b10_old(x, y, s=1.0, flip=1, **k):
    return convict(x, y, s, flip, **{**dict(coat=GOWN, trousers=GOWNT, chained=False, hair="#a6a39a", moust="#a6a39a", wide=.95), **k})


def b10_helmet(x, y, s=1.0):
    return g(path("M-30 0 C-30 -40 30 -40 30 0 Z", "#2f343a") + rect(-34, -4, 68, 8, "#1c1f23", 3) + rect(-3, -58, 6, 22, "#b8b0a0") + circ(0, -34, 4, "#c9b84a"), x, y, s)


def b10_shaft(x0, y0, x1, y1, wd, col="#ffe6a0", o=.35):
    return path(f"M{x0} {y0} L{x0+wd} {y0} L{x1+wd*1.6:.0f} {y1} L{x1-wd*.2:.0f} {y1} Z", col, e=op(o))


def b10_steam(x, y, n=3):
    return "".join(path(f"M{x+i*10-10} {y} q-10 -22 4 -40 q12 -16 0 -34", "none", "#ffffff", 4, op(.55)) for i in range(n))


# ------------------------------------------------------------ 1002 reception
def reception_baths():
    b = b10_room(600, ("#c9c4b0", "#9a9680"), wins=(1050,), ww=260, wh=210, wy=120)
    # benches with folded gowns
    b += rect(80, 560, 360, 18, "#6a4a30", 3) + rect(100, 578, 14, 70, "#4a3220") + rect(406, 578, 14, 70, "#4a3220")
    b += rect(110, 520, 90, 40, GOWN, 6) + rect(210, 524, 80, 36, "#d2cbb8", 6) + rect(300, 528, 90, 32, GOWN, 6)
    # copper baths
    for cx in (330, 640):
        b += ell(cx, 700, 150, 36, "#00000040") + path(f"M{cx-150} 590 L{cx+150} 590 L{cx+120} 700 Q{cx} 730 {cx-120} 700 Z", "#b8683a") + ell(cx, 590, 150, 22, "#8a4a26") + ell(cx, 592, 134, 16, "#4a6a74")
        b += rect(cx - 160, 584, 14, 10, "#d98e50", 3) + rect(cx + 146, 584, 14, 10, "#d98e50", 3)
    # people
    b += soldier(1010, 800, 1.2, -1) if False else ""
    b += soldier(180, 820, 1.25)
    b += goryanchikov(420, 830, 1.35)
    b += man(980, 810, 1.3, -1, coat="#5e6a5a", trousers="#3a3c36", hair="#4a3a28", style="short", moust="#4a3a28", wide=1.1, arm=[(14, 70), (34, 120)])  # lazy feldsher
    b += doctor(1330, 830, 1.38, -1, arm=[(10, 64), (-24, 100)])
    b += rect(1218, 580, 70, 90, "#f2ecda", 3, 'transform="rotate(-8 1250 620)"')   # sick-sheet
    b += soldier(1500, 790, .95, -1)
    return b


# ------------------------------------------------------------ 1004 tea
def chekunov_tea():
    b = b10_room(600, wins=(160, 560), ww=220, wh=190)
    b += b10_lying(1000, 640, .75, -1, 300, "#8a8f86", hair="#d0d0c8", pale=True)                       # Ustyantsev far, opposite
    b += b10_bed(300, 760, 380, 1.0, 1)
    b += b10_pat(goryanchikov, 270, 760, 1.35, 1, sit=True, arm=[(20, 70), (60, 110)], arm2=[(-10, 70), (20, 120)])
    b += rect(520, 600, 120, 14, "#6a4a30") + rect(530, 614, 10, 120, "#4a3220") + rect(620, 614, 10, 120, "#4a3220")
    b += path("M560 600 L560 566 L610 566 L614 600 Z", "#3a3a40") + rect(572, 556, 40, 10, "#555") + ell(590, 566, 26, 6, "#222") + rect(640, 580, 30, 20, "#f4efe2", 3)
    b += b10_steam(588, 560, 2)
    b += b10_old(760, 830, 1.4, -1, arm=[(30, 70), (-10, 120)], arm2=[(30, 66), (-34, 100)])
    b += path("M708 650 L724 650 L726 690 L706 690 Z", "#3a3a40") + ell(716, 650, 12, 4, "#222")
    b += b10_bed(1250, 820, 380, 1.15, -1)
    b += b10_pat(convict, 1260, 820, 1.4, -1, sit=True, hair="#3a2a1a", wide=1.35, tall=1.0, arm=[(14, 66), (-6, 100)])
    return b


# ------------------------------------------------------------ 1005 quarrel
def lackey_quarrel():
    b = b10_room(620, wins=(140, 560, 980), ww=200, wh=180)
    b += b10_bed(1350, 600, 300, .7, -1) + b10_pat(convict, 1360, 600, .9, -1, sit=True, hair="#3a2a1a", arm=[(14, 60), (6, 100)])
    b += b10_lying(700, 590, .72, 1, 300, "#8a8f86", hair="#4a3a2a")
    b += b10_bed(300, 800, 400, 1.15, 1)
    b += b10_pat(convict, 290, 800, 1.5, 1, sit=True, hair="#4a463c", wide=.78, tall=1.0, tilt=-6, arm=[(60, 40), (130, 20)], arm2=[(-8, 70), (20, 120)])
    b += b10_old(1000, 840, 1.5, -1, arm=[(60, 30), (-30, 30)], arm2=[(30, 70), (-24, 110)], tilt=4)
    b += b10_pat(goryanchikov, 1400, 840, 1.1, -1, sit=False)
    return b


# ------------------------------------------------------------ 1006 cough
def ustyantsev_cough():
    b = b10_room(600, wins=(120, 1180), ww=240, wh=190)
    b += glow(500, 520, 600, "#d8e8dc", .25)
    b += b10_bed(560, 820, 560, 1.4, 1)
    b += b10_pat(convict, 540, 820, 1.7, 1, sit=True, hair="#4a463c", wide=.72, tilt=14, arm=[(30, 56), (22, -12)], arm2=[(-8, 70), (10, 120)])
    b += path("M600 400 q10 22 0 46", "none", "#8ab0d0", 4, op(.8)) + circ(572, 372, 4, "#b8d0e8", op(.8)) + circ(592, 376, 4, "#b8d0e8", op(.8))
    b += rect(618, 404, 26, 18, "#e8e2d2", 3) + circ(632, 410, 5, "#a8302a")
    b += b10_old(1230, 800, 1.3, 1, tilt=0)
    b += b10_pat(goryanchikov, 1000, 850, 1.45, -1, sit=False, arm=[(8, 70), (-6, 118)])
    return b


# ------------------------------------------------------------ 1008 sneezing old soldier
def sneezing_old_soldier():
    b = b10_room(620, wins=(100, 520, 940, 1360), ww=170, wh=170)
    b += b10_lying(1330, 640, .8, -1, 320, "#8a8f86", hair="#4a3a2a") + b10_lying(520, 650, .75, 1, 300, "#8a8f86", hair="#4a3a2a")
    # Mikhailov, pale and beautiful, lying near right foreground
    b += b10_lying(1220, 860, 1.05, -1, 380, "#a6aca0", hair="#2a1e16", pale=True)
    b += b10_bed(430, 820, 380, 1.3, 1)
    b += b10_old(410, 820, 1.55, 1, sit=True, arm=[(14, -6), (30, -40)], arm2=[(-4, 66), (20, 120)], tilt=10)
    b += rect(470, 380, 48, 36, "#f2f0ea", 3) + "".join(line(470 + i * 12, 380, 470 + i * 12, 416, "#6a8ab0", 2) for i in range(5)) + "".join(line(470, 380 + i * 12, 518, 380 + i * 12, "#6a8ab0", 2) for i in range(4))
    b += b10_pat(goryanchikov, 930, 830, 1.45, -1, arm=[(30, 60), (60, 56)], arm2=[(30, 70), (70, 100)])
    b += b10_pat(convict, 120, 780, 1.1, 1, sit=True, hair="#4a3a2a", arm=[(14, 60), (6, 100)])
    b += rect(66, 560, 70, 30, "#e8e2d2", 6)  # eye bandage
    return b


# ------------------------------------------------------------ 1009 punished soldier takes the tea
def punished_soldier_tea():
    b = b10_room(620, wins=(520, 1000), ww=200, wh=180)
    b += b10_bed(1250, 790, 440, 1.2, -1)
    b += b10_pat(goryanchikov, 1230, 790, 1.4, -1, sit=True, arm=[(-20, 66), (-80, 80)], arm2=[(-8, 70), (-60, 100)])
    b += cup(1100, 640, 1.2) if False else ""
    b += man(560, 840, 1.6, 1, coat="#cfd2d6", trousers=GOWNT, hair="#1e1812", style="short", wide=1.05, tilt=-4, arm=[(30, 40), (46, -6)], arm2=[(10, 60), (40, -8)])
    b += g(path("M-30 0 L30 0 L24 -40 L-24 -40 Z", "#f4f1e8") + ell(0, -40, 24, 5, "#7a4a24"), 632, 420, .75)
    b += b10_steam(636, 372, 2)
    b += path("M500 470 q-20 160 -10 340", "none", "#c4c8cc", 10, op(.5))
    b += b10_old(260, 820, 1.35, 1, tilt=8) + b10_pat(convict, 880, 830, 1.3, 1, hair="#4a3a2a", wide=1.1)
    b += soldier(80, 810, 1.1) + soldier(1500, 790, 1.0, -1)
    return b


# ------------------------------------------------------------ 1010 night ward locked
def night_ward_locked():
    b = b10_room(600, ("#252c40", "#10152a"), dusk=True, wins=(360, 1100), ww=190, wh=170, floor=("#2a2018", "#0e0a08"))
    b += glow(800, 120, 700, "#ffcc66", .35) + path("M800 0 L800 90", "none", "#3a2a1a", 3) + ell(800, 100, 16, 10, "#ffd27a")
    b += rect(0, 0, W, H, "#0a0e22", 0, op(.25))
    for bx, s in ((260, 1.0), (680, 1.0), (1160, 1.0)):
        b += b10_lying(bx, 760, 1.0, 1, 340, "#4a5060", hair="#2a1e16", pillow="#aaa8a0")
    b += b10_lying(1440, 790, 1.0, -1, 340, "#4a5060", hair="#2a1e16", pillow="#aaa8a0")
    b += tallow(430, 636, 1.0) + tallow(980, 650, 1.0)
    b += rect(40, 220, 190, 440, "#2a1e16") + rect(46, 226, 178, 428, "#3a2a1e") + rect(190, 400, 34, 14, "#8a8a92") + rect(180, 395, 52, 5, "#222")
    b += soldier(120, 790, 1.35) + glow(150, 520, 300, "#ffcc66", .15)
    b += sergeant(700, 840, 1.6, 1, arm=[(20, 70), (64, 40)], arm2=[(-8, 60), (30, 100)])
    b += rect(780, 500, 40, 54, "#e4dcc4", 3) + glow(790, 520, 200, "#ffcc66", .3)
    b += man(1050, 830, 1.15, -1, coat=GOWN, trousers=GOWNT, hair="#3a2a1a", arm=[(10, 70), (0, 110)]) if False else ""
    return b


# ------------------------------------------------------------ 1012 Mikhailov dying
def mikhailov_dying():
    b = b10_room(620, ("#d8d4c0", "#b4ac94"), wins=(260, 700), ww=240, wh=220, wy=100)
    b += rect(260, 100, 240, 220, "#b8dcc0", 0, op(.5))
    b += b10_shaft(260, 120, 680, 760, 200, "#fff0b0", .2) + b10_shaft(700, 120, 880, 760, 220, "#fff0b0", .16)
    b += b10_lying(820, 790, 1.5, 1, 480, "#d8d4c8", hair="#2a1e16", pillow="#f0ead8", pale=True)
    b += glow(840, 600, 360, "#fff0b0", .35)
    b += g(path("M0 -30 L0 30 M-14 -12 L14 -12", "none", "#6a4a24", 5), 610, 660, 1.3)
    b += b10_pat(goryanchikov, 1230, 850, 1.45, -1, arm=[(0, 70), (-6, 112)], tilt=10)
    b += b10_old(1450, 840, 1.35, -1, tilt=8)
    b += b10_pat(convict, 360, 840, 1.3, 1, hair="#3a2a1a", tilt=12, arm=[(0, 70), (4, 112)])
    return b


# ------------------------------------------------------------ 1013 sergeant, helmet off
def sergeant_helmet_off():
    b = b10_room(620, ("#cfc8b2", "#a8a088"), wins=(300, 1000), ww=220, wh=200)
    b += b10_shaft(300, 130, 560, 760, 120, "#ffd890", .25)
    # the bed with the covered body and fetters showing at the end
    b += b10_bed(760, 700, 540, 1.0, 1)
    b += path("M500 592 C560 520 940 516 1030 572 L1030 600 L500 600 Z", "#e8e4da") + path("M500 592 C560 520 940 516 1030 572", "none", "#00000030", 4)
    b += rect(1010, 566, 34, 24, "#3a3a40", 5) + rect(1040, 570, 22, 14, "#3a3a40", 4) + path("M1044 584 Q1060 606 1056 624", "none", "#2a2a30", 5)
    b += sergeant(420, 860, 1.65, 1, arm=[(0, 70), (22, 118)], arm2=[(10, 90), (44, 70)])
    b += b10_helmet(500, 566, 1.1)
    b += b10_old(1300, 860, 1.6, -1, arm=[(0, 70), (-8, 112)], arm2=[(30, 60), (-24, 40)], tilt=-6)
    b += b10_pat(convict, 1530, 830, 1.1, -1, hair="#3a2a1a", arm=[(0, 70), (-6, 112)])
    b += soldier(100, 800, 1.05)
    return b


SCENES_10 = [
    ("II.1", 1, "1001_hospital_yellow", getattr(HM, "hospital_yellow", None)),
    ("II.1", 2, "1002_reception_baths", reception_baths),
    ("II.1", 3, "1003_ward_green_beds", getattr(HM, "ward_green_beds", None)),
    ("II.1", 4, "1004_chekunov_tea", chekunov_tea),
    ("II.1", 5, "1005_lackey_quarrel", lackey_quarrel),
    ("II.1", 19, "1006_ustyantsev_cough", ustyantsev_cough),
    ("II.1", 20, "1007_tea_table", getattr(HM, "tea_table", None)),
    ("II.1", 21, "1008_sneezing_old_soldier", sneezing_old_soldier),
    ("II.1", 22, "1009_punished_soldier_tea", punished_soldier_tea),
    ("II.1", 23, "1010_night_ward_locked", night_ward_locked),
    ("II.1", 24, "1011_fetters_on_floor", getattr(HM, "fetters_on_floor", None)),
    ("II.1", 25, "1012_mikhailov_dying", mikhailov_dying),
    ("II.1", 26, "1013_sergeant_helmet_off", sergeant_helmet_off),
    ("II.1", 27, "1014_empty_cot_straw", getattr(HM, "empty_cot_straw", None)),
]

PART_ART_10 = {"II.1": "1003_ward_green_beds"}

FIGURES_10 = [
    {"part": "II.1", "after": 3, "art": "1003_ward_green_beds", "caption": "The convict ward of the hospital", "caption_ru": "Арестантская палата госпиталя"},
    {"part": "II.1", "after": 18, "art": "1005_lackey_quarrel", "caption": "Ustyantsev and Chekunov quarrel", "caption_ru": "Ссора Устьянцева с Чекуновым"},
    {"part": "II.1", "after": 22, "art": "1009_punished_soldier_tea", "caption": "The punished soldier drinks the tea", "caption_ru": "Наказанный солдатик пьёт чай"},
    {"part": "II.1", "after": 25, "art": "1012_mikhailov_dying", "caption": "Mikhailov dying in the winter sun", "caption_ru": "Умирающий Михайлов в зимнем солнце"},
]

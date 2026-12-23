#!/usr/bin/env python3
"""Notes from the House of the Dead, block 9 (I.11, the Christmas theatre): people pictures; no-people ones are in art_9h.py."""
from dead_common import *
try:
    import art_9h as H
except ImportError:
    H = None

CAP = "#4a4a4e"


def b9_heads(seed, y, n, x0=0, x1=W, s=1.0, col="#1a1416", cap=False):
    """a row of backs of heads and shoulders of spectators (silhouettes), bottom of picture"""
    r = R(seed)
    b = ""
    for i in range(n):
        x = x0 + (x1 - x0) * (i + r.uniform(.1, .9)) / n
        yy = y + r.uniform(-14, 14)
        b += path(f"M{x-70*s:.0f} {H_} L{x-60*s:.0f} {yy+60*s:.0f} Q{x:.0f} {yy+30*s:.0f} {x+60*s:.0f} {yy+60*s:.0f} L{x+70*s:.0f} {H_} Z", r.choice(["#2a2420", "#332a24", "#26211e"]))
        b += ell(x, yy, 30 * s, 36 * s, col) + ell(x, yy - 6 * s, 26 * s, 26 * s, "#3a3030", op(.5))
    return b


H_ = 900


def b9_stage(candles=True, cloth="#7a5a46"):
    """the stage end of the barrack: horse-cloth backdrop, screens, plank floor, footlight candles"""
    b = barrack_wall("#6a5a46", 640)
    b += rect(260, 90, 1000, 470, cloth) + "".join(rect(260, 90 + k * 40, 1000, 3, "#00000030") for k in range(12))
    b += rect(250, 80, 1020, 18, "#4a3826") + path("M260 90 L1260 90 L1260 130 Q760 170 260 130 Z", "#00000030")
    b += rect(0, 560, W, 340, "#4a3524") + "".join(line(0, 560 + k * 38, W, 560 + k * 38, "#00000040", 3) for k in range(9))
    b += plank_bed(130, 520, 380) + rect(1260, 100, 240, 460, "#5a4634") + rect(1290, 130, 180, 420, "#6a5440") + line(1380, 130, 1380, 550, "#3a2a1a", 4)
    if candles:
        for x in (200, 520, 840, 1160, 1420):
            b += tallow(x, 800, 1.5)
    return b


def b9_back_man(x, y, s=1.0, coat="#7a746c"):
    return man(x, y, s, 1, coat=coat, trousers="#4a4640", style="short", hair="#2a2018", wide=1.1)


# ------------------------------------------------------------------ 901
def costumes_yard():
    b = sky_winter("#6c7a98", "#b8bccb", "#e8cfa8") + hill(520, "#9aa6ba", 4, 14) + snow_ground(600, 5)
    b += palisade(0, W, 560, 250, "#4a3a2c") + rect(980, 360, 640, 200, "#9a8a70") + path("M960 370 L1620 370 L1620 330 L1000 330 Z", "#e8e8ee")
    b += window_barred(1060, 430, 130, 90) + window_barred(1260, 430, 130, 90) + glow(1125, 475, 90, "#ffc873", .4) + glow(1325, 475, 90, "#ffc873", .4)
    b += rect(1440, 450, 90, 110, "#4a3828") + glow(1485, 520, 130, "#ffc873", .3)
    b += ell(500, 840, 700, 40, "#c0cad8", op(.6))
    # actors with bundles
    b += convict(260, 800, 1.0, 1, coat=CONV2, arm=[(20, 70), (50, 120)]) + ell(330, 700, 55, 38, "#9a5a4a") + ell(345, 690, 35, 24, "#c8b078")
    b += sirotkin(1210, 790, .95, -1, arm2=[(20, 60), (50, 110)]) + ell(1150, 700, 48, 34, "#b8a888")
    b += orlov(1400, 770, .9, -1)
    b += baklushin(640, 830, 1.12, 1, arm=[(60, 20), (96, -40)], arm2=[(-8, 62), (4, 112)]) + path("M742 522 q14 -16 20 -34 M760 534 q18 -8 30 -26", "none", GOLD, 5)
    b += goryanchikov(950, 820, 1.08, -1, arm=[(18, 66), (26, 110)])
    b += ell(780, 700, 110, 12, "#fff", op(.15)) + snowfall(9, 40, .6)
    return b


# ------------------------------------------------------------------ 902 (no people) -> H
# ------------------------------------------------------------------ 905
def guardhouse_officer():
    b = vgrad(0, 0, W, 560, "#2a3a60", "#6a6a8a", "#d8a878") + hill(500, "#4a5470", 3, 14) + snow_ground(620, 6, ("#cfd6e6", "#aab6cc"))
    b += rect(80, 280, 700, 360, "#8a7a62") + path("M50 290 L430 190 L810 290 Z", "#e6e8f0") + rect(300, 400, 160, 240, "#4a3828") + glow(380, 480, 200, "#ffc873", .45)
    b += rect(120, 380, 130, 100, "#ffd890") + line(185, 380, 185, 480, "#3a2a1a", 6) + line(120, 430, 250, 430, "#3a2a1a", 6)
    b += rect(840, 300, 18, 340, "#3a2c20") + rect(826, 270, 46, 62, "#2a2018") + glow(849, 300, 170, "#ffc060", .55) + rect(832, 276, 34, 48, "#ffd070")
    b += palisade(900, W, 660, 280, "#3e3024")
    b += officer(1040, 820, 1.1, -1, arm=[(30, 56), (60, 20)]) + soldier(1330, 810, 1.0, -1)
    b += officer(560, 830, 1.0, 1, coat="#34455e", arm=[(24, 60), (54, 88)]) if False else ""
    b += ell(700, 860, 500, 30, "#ffffff", op(.2))
    return b


# ------------------------------------------------------------------ 906
def walk_to_theatre():
    b = vgrad(0, 0, W, 600, "#10182c", "#1f2c4a", "#3a4a66") + "".join(circ((i * 197) % 1600, (i * 83) % 360 + 20, 2, "#fff", op(.7)) for i in range(26))
    b += hill(470, "#2a3450", 2, 10) + snow_ground(580, 4, ("#7a8aaa", "#5a6a8a"))
    b += rect(760, 250, 760, 340, "#5a4a3a") + path("M730 260 L1140 160 L1550 260 Z", "#8a98b0")
    for x in (820, 980, 1140, 1300):
        b += rect(x, 340, 90, 100, "#ffd070") + glow(x + 45, 390, 140, "#ffc060", .5) + line(x + 45, 340, x + 45, 440, "#3a2a1a", 5)
    b += rect(1400, 400, 90, 190, "#3a2a1c") + glow(1445, 500, 220, "#ffc060", .5) + path("M1400 590 L1490 590 L1560 900 L1330 900 Z", "#ffd890", e=op(.35))
    b += petrov(520, 830, 1.12, 1, arm=[(40, 40), (80, 10)]) + goryanchikov(760, 820, 1.08, 1, coat="#6a645c")
    b += convict(1000, 700, .72, 1) + convict(1130, 690, .7, 1, coat=CONV2) + convict(1240, 700, .72, 1)
    b += ell(700, 870, 600, 26, "#9aa8c8", op(.25)) + snowfall(5, 60, .7)
    return b


# ------------------------------------------------------------------ 908
def packed_hall():
    b = barrack_wall("#66563f", 620) + rect(0, 0, W, 130, "#2a2018")
    b += glow(800, 300, 900, "#ffb850", .3)
    b += rect(300, 150, 1000, 150, "#8a6a8a") + rect(300, 150, 1000, 150, "#5a8a6a", e=op(.4)) + circ(520, 220, 60, "#3f6a3a") + circ(800, 210, 40, "#e8d070") + ell(1060, 240, 120, 40, "#4f7aa0")
    b += rect(250, 300, 1100, 16, "#3a2a1c")
    for x in (400, 800, 1200):
        b += tallow(x, 330, 1.6)
    # crowd rows
    r = R(8)
    for row, (yy, sc) in enumerate(((480, .62), (560, .7), (660, .8))):
        for i in range(12):
            x = 60 + i * 135 + r.uniform(-20, 20) + row * 40
            b += convict(x, yy + 150 * sc, sc, 1, chained=False, coat=r.choice([CONV, CONV2, "#6a645c"]), hair="#3a2a1a")
    b += rect(0, 700, W, 200, "#3a2a1c") + rect(150, 690, 520, 22, "#8a6a3c") + rect(150, 700, 14, 90, "#5a3e22") + rect(640, 700, 14, 90, "#5a3e22")
    b += petrov(380, 900, 1.15, 1, chained=False, arm=[(30, 56), (46, 100)]) + goryanchikov(560, 900, 1.15, 1, chained=False)
    b += baklushin(1100, 900, 1.15, -1, chained=False, arm=[(20, 60), (50, 40)], hat="") if False else ""
    b += convict(1150, 900, 1.2, -1, chained=False, coat=CONV2, arm=[(20, 62), (-20, 110)]) + ell(1050, 760, 80, 14, "#d0d4dc") + circ(1020, 748, 7, "#b88a4a") + circ(1050, 750, 7, "#b88a4a") + circ(1080, 748, 7, "#b88a4a")
    return b + "<!--plate-->"


# ------------------------------------------------------------------ 909
def orchestra_plankbeds():
    b = barrack_wall("#6a5a44", 650) + glow(800, 360, 1000, "#ffb850", .3)
    b += rect(0, 520, W, 380, "#3a2a1e")
    b += plank_bed(520, 650, 900) + plank_bed(1180, 650, 600) + rect(60, 380, 260, 240, "#d8d0c0") + rect(60, 370, 260, 20, "#c0b6a2")
    # crowd on stove
    for x in (110, 190, 270):
        b += convict(x, 420, .5, 1, chained=False)
    # musicians seated
    for x, c in ((260, CONV), (430, CONV2), (600, CONV), (770, "#6a645c"), (940, CONV2)):
        b += convict(x, 640, .9, -1 if x > 700 else 1, chained=False, sit=False, coat=c, hair="#2a1e16") if False else ""
    b += orlov(250, 640, .95, 1, chained=False, arm=[(40, 50), (70, 80)]) + g(ell(60, 0, 80, 14, "#7a4a2a"), 280, 570, .01)
    b += convict(480, 650, .95, 1, chained=False, coat=CONV2, arm=[(30, 40), (66, 90)]) + path("M545 560 L640 520", "none", "#6a3a1a", 8)
    b += convict(720, 650, .95, 1, chained=False, arm=[(36, 56), (84, 74)]) + path("M790 590 l60 -20", "none", "#c08a3a", 7)
    b += pole(960, 650, .95, 1, chained=False, arm=[(26, 56), (70, 86)]) + ell(1030, 590, 30, 18, "#b88a4a") + path("M1010 590 l60 6", "none", "#6a3a1a", 6)
    b += sirotkin(1180, 650, .95, -1, chained=False, arm=[(30, 40), (66, 80)]) + circ(1090, 590, 28, "#e8d8b0") + circ(1090, 590, 18, "#c8b890")
    # crowd in front
    r = R(3)
    for i in range(8):
        b += convict(120 + i * 200 + r.uniform(-30, 30), 900 + r.uniform(0, 30), 1.15, 1, chained=False, coat=r.choice([CONV, CONV2]))
    b += "".join(rect(1400, 400 + k * 50, 120, 36, "#6a5a3a") for k in range(3)) + convict(1480, 400, .6, 1, chained=False) + convict(1400, 450, .6, 1, chained=False)
    return b


# ------------------------------------------------------------------ 910
def filatka_miroshka():
    b = b9_stage()
    b += baklushin(560, 640, 1.5, 1, coat="#a8484a", trousers="#3a3a40", chained=False, arm=[(50, 40), (96, -10)], arm2=[(-30, 60), (-50, 100)])
    b += convict(1000, 640, 1.4, -1, chained=False, coat="#4f6f9c", beard=("#6a4a2a", 50), hair="#6a4a2a", arm=[(-20, 60), (-60, 20)])
    b += path("M760 400 q30 -40 60 0", "none", GOLD, 5) + path("M720 340 l-24 -26 M800 330 l12 -34", "none", GOLD, 5)
    b += b9_heads(4, 770, 7, 300, 1600, 1.6)
    b += aley(210, 900, 1.45, 1, chained=False, coat=CONV, arm=[(18, 64), (24, 110)]) + path("M230 540 q30 14 56 0", "none", "#a8484a", 0)
    b += glow(210, 640, 220, "#ffd890", .25)
    return b


# ------------------------------------------------------------------ 911
def kedril_master_supper():
    b = b9_stage()
    b += convict(1000, 650, 1.45, -1, chained=False, coat="#5a4a3a", trousers="#3a2e24", hair="#3a2a1a", arm=[(-40, 60), (-80, 90)], arm2=[(-20, 70), (-30, 120)]) + ell(930, 450, 60, 26, "#4a3a2c")
    b += ell(1050, 540, 56, 34, "#d8c8a8")
    b += convict(540, 650, 1.5, 1, chained=False, coat="#34344a", trousers="#2a2a32", hair="#2a2018", moust="#2a2018", arm=[(46, 56), (30, 20)], arm2=[(30, 50), (60, 96)])
    b += ell(500, 410, 50, 12, "#2a2a2a")
    b += convict(820, 660, 1.2, 1, coat="#7a5a34", trousers="#4a3a2c", chained=False, hair="#c0a060", arm=[(30, 80), (80, 120)]) + rect(900, 500, 60, 40, "#6a4a2a", 6) + path("M870 540 l30 -50 l30 50 Z", "#5a8ad0")
    b += rect(700, 640, 150, 18, "#5a4430") + path("M700 660 L710 780 M850 660 L840 780", "none", "#3a2a1c", 12)
    b += ell(780, 620, 40, 16, "#d8b060") + path("M760 612 l-14 -24 l28 6 Z", "#6a8ad0") + circ(820, 610, 12, "#2a5a3a")
    b += b9_heads(9, 790, 7, 300, 1600, 1.6)
    return b


# ------------------------------------------------------------------ 912
def kedril_alone_bottle():
    b = b9_stage()
    b += rect(660, 540, 340, 20, "#5a4430") + path("M690 560 L700 760 M970 560 L960 760", "none", "#3a2a1c", 14)
    b += ell(780, 530, 70, 20, "#d8e0e8") + ell(780, 525, 56, 14, "#f8f6ee") + ell(770, 515, 38, 20, "#c8884a") + path("M860 500 l40 -40", "none", "#e8c88a", 12)
    b += rect(890, 420, 28, 110, "#2a5a3a", 6) + rect(898, 390, 12, 38, "#2a5a3a") + path("M940 500 l-14 28 l36 0 Z", "#cfe0e8")
    b += convict(560, 700, 1.65, 1, coat="#8a6a40", trousers="#4a3a2c", chained=False, hair="#2a2018", arm=[(46, 48), (90, 20)], arm2=[(40, 40), (80, 60)], tilt=-6)
    b += path("M560 330 l24 -30 l24 30 Z", "#3a2a1a") + circ(640, 380, 3, "#fff")
    b += b9_heads(11, 790, 7, 300, 1600, 1.6)
    return b


# ------------------------------------------------------------------ 913
def audience_laughs_aley():
    b = barrack_wall("#66563f", 700) + glow(800, 300, 900, "#ffb850", .32) + rect(0, 700, W, 200, "#2a2018")
    r = R(13)
    for i in range(9):
        b += convict(60 + i * 180 + r.uniform(-20, 20), 640, .95, 1 if i % 2 else -1, chained=False, coat=r.choice([CONV, CONV2, "#6a645c"]), hair="#2a1e16")
    b += tallow(700, 330, 1.6) + tallow(1100, 330, 1.4)
    b += convict(150, 900, 1.35, 1, chained=False, coat=CONV2, beard=("#3a2a1a", 40), hair="#2a1a10", tilt=-6)
    b += aley(560, 900, 1.8, 1, chained=False, coat=CONV, arm=[(14, 60), (22, 100)], hair="#0e0c0c") + path("M522 352 q50 -66 98 -14 l-2 14 q-44 -28 -94 8 Z", "#b03030")
    b += isai(900, 900, 1.5, 1, arm=[(30, 40), (40, 10)], arm2=[(10, 50), (30, 20)]) + path("M884 430 q20 -30 50 -10 l-6 14 q-20 -10 -44 -4 Z", "#1a1a1e")
    b += convict(1250, 900, 1.45, -1, chained=False, coat="#6a645c", beard=("#4a3a2a", 34), tilt=5) + convict(1480, 900, 1.3, -1, chained=False, hair="#8a8a8a", beard=("#8a8a8a", 30), coat=CONV)
    return b


# ------------------------------------------------------------------ 915
def devils_seize_kedril():
    b = b9_stage()
    b += glow(1000, 400, 400, "#ff6a30", .4)
    b += convict(760, 640, 1.6, 1, coat="#8a6a40", trousers="#4a3a2c", chained=False, hair="#2a2018", arm=[(46, 30), (70, 0)], arm2=[(30, 40), (60, 20)], tilt=8)
    b += rect(840, 360, 26, 90, "#2a5a3a", 6) + path("M920 380 l-16 30 l40 0 Z", "#cfe0e8")
    for x, fl in ((480, 1), (1050, -1)):
        d = "#2a1a1e"
        b += man(x, 650, 1.5, fl, coat=d, trousers=d, hair="#1a1214", style="short", arm=[(30, 60), (70, 80)], arm2=[(40, 60), (90, 70)], wide=1.0) + path(f"M{x-14} 280 L{x-30} 230 L{x} 260 Z M{x+24} 280 L{x+40} 232 L{x+8} 262 Z", "#c0302a")
    b += b9_heads(13, 790, 7, 300, 1600, 1.6)
    return b


# ------------------------------------------------------------------ 916
def kamarinskaya_miller():
    b = b9_stage(cloth="#8a6a50")
    b += rect(1000, 420, 150, 160, "#6a4a2a") + path("M1000 420 L1150 420 L1075 360 Z", "#8a6a3a") + glow(500, 430, 300, "#ffc060", .2)
    b += convict(1100, 660, 1.55, -1, coat="#6a4a34", trousers="#3a2e24", chained=False, beard=("#4a3a2a", 46), hair="#3a2a1a", arm=[(-40, 70), (-70, 96)], arm2=[(-30, 80), (-40, 130)])
    b += path("M1020 540 l-60 20 l-30 40", "none", "#2a1a10", 7)
    b += sirotkin(500, 660, 1.5, 1, coat="#a8484a", trousers="#7a2a30", chained=False, hair="#d0b070", style="scarf", arm=[(30, 60), (60, 100)], arm2=[(20, 70), (50, 90)])
    b += path("M600 520 L690 440", "none", "#e8d8a8", 6) + circ(698, 436, 12, "#e8d8a8")
    b += ell(980, 700, 36, 12, "#5a3a1a")
    b += path("M640 360 q12 -14 24 0 q12 14 24 0 M760 330 q12 -14 24 0", "none", "#e8c060", 4)
    b += b9_heads(15, 790, 7, 300, 1600, 1.6)
    b += convict(150, 900, 1.7, 1, chained=False, coat="#6a645c") + convict(1480, 900, 1.7, -1, chained=False)
    return b


# ------------------------------------------------------------------ 917
def sirotkin_neighbour_table():
    b = b9_stage(cloth="#8a6a50")
    b += rect(520, 520, 520, 20, "#5a4430") + path("M540 540 L550 760 M1020 540 L1010 760", "none", "#3a2a1c", 14) + rect(600, 640, 360, 120, "#3a2a1c", 6)
    b += convict(780, 740, .9, 1, chained=False, coat="#7a5a3a", beard=("#6a4a2a", 44), hair="#6a4a2a", sit=True)
    b += path("M650 600 l60 -24 l-6 -34 l-56 18 Z", "#d03a30", op(.9)) if False else ""
    b += sirotkin(430, 700, 1.55, 1, coat="#a8484a", trousers="#7a2a30", chained=False, hair="#d0b070", style="scarf", arm=[(20, 60), (60, 70)], arm2=[(30, 50), (48, 20)])
    b += rect(470, 480, 20, 60, "#c8a860") + path("M60 0", "none")
    b += convict(1170, 700, 1.55, -1, chained=False, coat="#6a4a34", beard=("#4a3a2a", 46), hair="#3a2a1a", arm=[(-30, 60), (-50, 40)], arm2=[(-10, 60), (-30, 100)])
    b += rect(1090, 540, 60, 44, "#d03a30") + path("M1090 540 q30 -26 60 0", "#d03a30")
    b += b9_heads(17, 790, 7, 300, 1600, 1.6)
    return b


# ------------------------------------------------------------------ 918
def brahmin_finale():
    b = b9_stage()
    b += glow(780, 420, 400, "#ffc060", .3)
    b += rect(620, 640, 360, 56, "#5a3a22", 6) + rect(620, 628, 360, 18, "#7a5030") + path("M620 640 h360", "none", GOLD, 4)
    b += convict(780, 636, .55, 1, chained=False, coat="#e8e0d0") if False else ""
    b += convict(800, 636, 1.0, -1, chained=False, coat="#e8e0d0", trousers="#d8d0c0", tilt=-70, sit=False) if False else ""
    b += convict(1100, 680, 1.6, -1, chained=False, coat="#e8c050", trousers="#d8a040", hair="#1a1214", beard=("#1a1214", 40), arm=[(-10, 0), (-30, -60)], arm2=[(-30, 10), (-60, -40)])
    b += convict(480, 690, 1.5, 1, chained=False, coat="#e8c050", trousers="#d8a040", hair="#1a1214", arm=[(14, 0), (34, -60)], arm2=[(-10, 10), (-40, -30)])
    b += rect(320, 640, 120, 70, "#6a4a2a", 6) + path("M330 640 l100 0 l-12 -22 l-78 0 Z", "#8a6a3a") + circ(360, 612, 22, SKIN) + rect(344, 580, 40, 16, "#2a2a4a")
    b += convict(280, 690, 1.0, 1, chained=False, coat="#5a4a3a", arm=[(20, 20), (50, -30)])
    b += path("M700 580 l40 -30 l40 30", "none", "#e8c060", 5)
    b += b9_heads(19, 790, 7, 300, 1600, 1.6)
    return b


# ------------------------------------------------------------------ 919
def night_barrack_prayer():
    b = barrack_wall("#4a3f34", 640) + rect(0, 0, W, 900, "#0a0610", e=op(.35))
    b += stove(1330, 600, 1.2) + glow(1330, 380, 250, "#ffb050", .18)
    b += convict(1360, 360, .5, -1, chained=False, sit=True, hair="#9a9a9a", beard=("#9a9a9a", 40), arm=[(0, 40), (10, 20)]) if False else ""
    b += convict(1330, 400, .6, -1, chained=False, hair="#9a9a9a", beard=("#9a9a9a", 50), arm=[(8, 40), (20, 60)], arm2=[(-6, 40), (6, 80)]) if False else ""
    b += g(man(0, 0, 1, -1, coat="#6a645c", trousers="#4a4640", hair="#aaa", beard=("#aaaaaa", 50), sit=True, arm=[(30, 60), (40, 20)], arm2=[(20, 60), (30, 30)]), 1330, 345, .68)
    b += plank_bed(400, 780, 760) + plank_bed(1000, 840, 600)
    # sleepers
    for x, y, c in ((220, 700, CONV), (420, 705, CONV2), (640, 700, "#6a645c")):
        b += ell(x, y, 100, 30, c) + circ(x - 90, y - 4, 24, SKIN2, op(.7)) + ell(x + 20, y + 12, 120, 14, "#00000040")
    b += ell(1080, 770, 90, 28, CONV) + circ(990, 764, 24, "#0e0c0c") + ell(980, 790, 100, 12, "#00000040")
    b += aley(840, 830, .6, 1, chained=False) if False else ""
    # narrator sitting up
    b += g(man(0, 0, 1, 1, coat="#6a645c", trousers="#4a4640", hair="#2a1e16", beard=("#2a1e16", 30), sit=True, tilt=-4, arm=[(18, 70), (40, 100)], arm2=[(10, 70), (30, 100)]), 560, 630, .62)
    b += tallow(760, 620, 2.0) + glow(760, 560, 500, "#ffc060", .22)
    b += window_barred(120, 160, 190, 130, True) + window_barred(700, 150, 190, 130, True)
    return b


# ------------------------------------------------------------------ 903/902/904/907/914 from H
SCENES_9 = [
    ("I.11", 1, "901_costumes_yard", costumes_yard),
    ("I.11", 2, "902_holiday_yard_calm", getattr(H, "holiday_yard_calm", None)),
    ("I.11", 3, "903_playbill_table", getattr(H, "playbill_table", None)),
    ("I.11", 4, "904_gate_evening_glow", getattr(H, "gate_evening_glow", None)),
    ("I.11", 5, "905_guardhouse_officer", guardhouse_officer),
    ("I.11", 6, "906_walk_to_theatre", walk_to_theatre),
    ("I.11", 7, "907_painted_curtain", getattr(H, "painted_curtain", None)),
    ("I.11", 8, "908_packed_hall", packed_hall),
    ("I.11", 9, "909_orchestra_plankbeds", orchestra_plankbeds),
    ("I.11", 10, "910_filatka_miroshka", filatka_miroshka),
    ("I.11", 11, "911_kedril_master_supper", kedril_master_supper),
    ("I.11", 12, "912_kedril_alone_bottle", kedril_alone_bottle),
    ("I.11", 13, "913_audience_laughs_aley", audience_laughs_aley),
    ("I.11", 14, "914_kedril_props_still", getattr(H, "kedril_props_still", None)),
    ("I.11", 15, "915_devils_seize_kedril", devils_seize_kedril),
    ("I.11", 16, "916_kamarinskaya_miller", kamarinskaya_miller),
    ("I.11", 17, "917_sirotkin_neighbour_table", sirotkin_neighbour_table),
    ("I.11", 18, "918_brahmin_finale", brahmin_finale),
    ("I.11", 19, "919_night_barrack_prayer", night_barrack_prayer),
]

PART_ART_9 = {"I.11": "907_painted_curtain"}

FIGURES_9 = [
    {"part": "I.11", "after": 3, "art": "903_playbill_table", "caption": "The playbill, written by Baklushin", "caption_ru": "Афиша, написанная Баклушиным"},
    {"part": "I.11", "after": 7, "art": "907_painted_curtain", "caption": "The home-made curtain of the convicts' theatre", "caption_ru": "Самодельный занавес арестантского театра"},
    {"part": "I.11", "after": 10, "art": "910_filatka_miroshka", "caption": "Baklushin as Filatka", "caption_ru": "Баклушин в роли Филатки"},
    {"part": "I.11", "after": 15, "art": "915_devils_seize_kedril", "caption": "The devils carry off Kedril", "caption_ru": "Черти уносят Кедрила"},
    {"part": "I.11", "after": 17, "art": "917_sirotkin_neighbour_table", "caption": "The pantomime of the miller's wife", "caption_ru": "Пантомима о мельничихе"},
    {"part": "I.11", "after": 19, "art": "919_night_barrack_prayer", "caption": "Night in the barrack after the play", "caption_ru": "Ночь в казарме после представления"},
]

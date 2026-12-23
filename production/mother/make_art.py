#!/usr/bin/env python3
"""The illustrations of Mother: art/*.svg (1600x900) and the two covers (3000x3000). Flat colour figures, same style as the other books.
People look the same everywhere: Pelageya Nilovna Vlasova (the mother) stout-ish, grey hair under a dark head-scarf, dark dress; Pavel her son, slim, dark hair, dark blue-grey coat;
Andrey (the Khokhol) tall, long fair hair, moustache; Rybin black-bearded peasant in a long coat; Nikolay Ivanovich in a grey jacket; Sofya a dark-haired woman in a plum dress;
gendarmes in dark blue with caps; soldiers in grey-green with bayonets; the banner is red. Violence is never drawn in detail: the arrest at the end is a crowd at the station seen from a distance.
Run in this folder: writes art/*.svg (render.py makes the PNGs)."""
import math, os
import artlib
from artlib import *

RED = "#b3202c"

def mother(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#3f3a4c")
    return woman(x, y, s, flip, hair="#9a9490", style="scarf", wide=1.12, **k)

def pavel(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2c3a50")
    return man(x, y, s, flip, hair="#241812", style="short", wide=.9, **k)

def andrey(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#5a4a3a")
    return man(x, y, s, flip, hair="#c8a460", style="long", moust="#b89450", tall=1.08, wide=.92, **k)

def rybin(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3a2e22")
    return man(x, y, s, flip, hair="#16100c", style="short", beard=("#16100c", 84), wide=1.35, **k)

def nikolay(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#5c6470")
    return man(x, y, s, flip, hair="#7a6a58", style="short", beard=("#8a7a68", 40), wide=.95, **k)

def sofya(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#6a3048")
    return woman(x, y, s, flip, hair="#241812", style="bun", **k)

def worker(x, y, s=1.0, flip=1, coat="#4a4238", hair="#3a2a1c", **k):
    return man(x, y, s, flip, coat=coat, hair=hair, style="short", **k)

def gendarme(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#1e2a4a")
    b = man(0, 0, 1, 1, hair="#241812", style="short", moust="#241812", wide=1.05, **k)
    cap = rect(-16, -352, 50, 16, "#1e2a4a", 3) + rect(-20, -338, 58, 8, "#0e1424", 2) + circ(8, -346, 4, GOLD)
    return g(b + cap, x, y, s, flip)

def soldier(x, y, s=1.0, flip=1, **k):
    b = man(0, 0, 1, 1, coat="#5e6a50", trousers="#4a5440", hair="#3a2a1c", style="short", wide=.95, arm=[(22, 40), (40, -20)], arm2=[(10, 50), (30, 10)])
    rifle = line(46, -40, 46, -420, "#2a1a10", 8) + path("M46 -420 L40 -470 L52 -420 Z", "#cfd3d8")
    cap = rect(-16, -350, 44, 16, "#3c4630", 3) + rect(-20, -338, 52, 6, "#1a1a14", 2)
    return g(b + rifle + cap, x, y, s, flip)

def banner(x, y, h=420, w=300, flip=1, text=None):
    wave = f"M0 0 C{w*.3:.0f} -30 {w*.6:.0f} 30 {w} 0 L{w} {h*.55:.0f} C{w*.6:.0f} {h*.55+30:.0f} {w*.3:.0f} {h*.55-30:.0f} 0 {h*.55:.0f} Z"
    return g(line(0, -20, 0, h + 220, "#2a1a10", 10) + path(wave, RED) + path(wave, "none", "#7a121c", 4), x, y, 1, flip)

def smoke(x, y, n=5, s=1.0, seed=1):
    r = R(seed)
    return "".join(ell(x + i * 36 * s + r.uniform(-10, 10), y - i * 46 * s, (34 + i * 12) * s, (22 + i * 8) * s, "#6a6672", op(f"{.55 - i * .08:.2f}")) for i in range(n))

def factory(x, y, s=1.0, lit=True, chimneys=3):
    b = rect(0, -230, 640, 230, "#3a2c2a") + path("M-20 -230 L120 -300 L320 -230 L520 -300 L660 -230 Z", "#2a2020")
    for i in range(10):
        for j in range(2):
            b += rect(30 + i * 60, -190 + j * 86, 34, 54, "#ffc873" if lit else "#2a2c40", 2)
    for i in range(chimneys):
        b += rect(90 + i * 190, -620, 44, 400, "#2a2020") + rect(82 + i * 190, -632, 60, 16, "#1a1414")
    return g(b, x, y, s)

def small_houses(y, seed=3, n=9, col="#6a5a48", roof="#2a2420", lit=False):
    r = R(seed)
    b = ""
    for i in range(n):
        x = i * (W / n) - 20 + r.uniform(-10, 10); w = r.uniform(110, 150); h = r.uniform(70, 100)
        b += rect(x, y - h, w, h, col) + path(f"M{x-8:.0f} {y-h:.0f} L{x+w/2:.0f} {y-h-48:.0f} L{x+w+8:.0f} {y-h:.0f} Z", roof) + rect(x + 22, y - h + 24, 24, 30, "#ffc873" if lit and i % 2 == 0 else "#3a3640")
    return b

def street(y, col="#3a3028"):
    return vgrad(0, y, W, H - y, col, "#1a1412") + "".join(line(800 + (x - 800) * .5, y, x, H, "#000", 3, op(.25)) for x in range(-600, 2300, 150))

def kitchen(lit=True):
    b = wall("#4a3a30", "#42342a", "#2a1c14", 650)
    b += rect(60, 250, 260, 400, "#3a2a22") + rect(80, 270, 220, 150, "#1a1210", 6) + glow(190, 350, 200, "#ff9a40", .4 if lit else .1)
    return b

def icon_corner(x, y):
    return rect(x, y, 90, 120, GOLD, 4) + rect(x + 8, y + 8, 74, 104, "#5a3a24") + circ(x + 45, y + 50, 22, "#d8b090") + glow(x + 45, y + 140, 70, "#ff7a40", .5) + circ(x + 45, y + 142, 6, "#ffcc60")

# ------------------------------------------------------------------ pictures
def settlement_dawn():
    b = vgrad(0, 0, W, 560, "#22202e", "#5a4a58", "#c08a5c") + glow(1100, 520, 520, "#ffb070", .55) + circ(1100, 520, 70, "#ffd8a0")
    b += factory(900, 640, 1.25, True, 3)
    for i, c in enumerate((0, 1, 2)):
        b += smoke(1020 + i * 240, 0 + 100 + i * 4, 5, 1.6, i + 4)
    b += rect(0, 600, W, 300, "#2a2024") + small_houses(640, 5, 8, "#54483c", "#1e1a1c")
    b += street(640, "#34281f")
    for i, x in enumerate((220, 340, 470, 600, 730, 520)):
        b += worker(x, 800 + (i % 3) * 22, 1.35 + (i % 3) * .08, 1, coat=["#4a4238", "#3a3a44", "#4e3e34"][i % 3], arm=[(10, 60), (14, 100)])
    b += mother(1250, 880, 1.7, -1, arm=[(16, 60), (30, 100)])
    return b

def kitchen_lamp():
    b = kitchen() + rug(780, 860, 640, "#4a2a30")
    b += table(780, 640, 460, 190, "#c8b89a") + lamp(900, 628, .9, "#c8603c") + plate(660, 624, "#b8802c", .9) + cup(800, 626, .9) + icon_corner(1300, 220)
    b += pavel(1040, 900, 2.0, -1, sit=True, seat="#4a2e1c", tilt=6, arm=[(20, 50), (46, 30)])
    b += mother(430, 900, 1.9, 1, arm=[(12, 60), (26, 96)], tilt=-2)
    b += glow(900, 540, 560, "#ffc873", .28)
    return b

def khokhol_arrives():
    b = wall("#3f3a34", "#38342e", "#241c16", 640) + window(1130, 140, 260, 360, ("#1c2040", "#3a3c68"), rain=False, seed=7, curtain="#4a2a34", garden=False) + rug(700, 850, 760, "#3a2630")
    b += table(760, 660, 420, 190, "#cdbf9f") + lamp(840, 648, .9, "#c8603c") + samovar(640, 650, .75) + glow(850, 540, 540, "#ffc873", .3)
    b += pavel(1060, 900, 2.0, -1, arm=[(18, 62), (24, 108)]) + andrey(330, 900, 2.05, 1, arm=[(20, 62), (60, 90)], arm2=[(-4, 64), (-2, 112)])
    b += mother(620, 900, 1.8, 1, tilt=3)
    return b

def evening_songs():
    b = wall("#3a3430", "#322e2a", "#221a14", 640) + rug(780, 860, 760, "#3a2a2c") + table(780, 660, 560, 200, "#d4c8a8") + samovar(780, 655, .95) + lamp(560, 646, .85, "#c8603c") + lamp(1020, 646, .85, "#c8603c")
    b += glow(780, 520, 760, "#ffc873", .3)
    xs = [(260, 1, "#3e4a5a"), (1280, -1, "#4a3a36"), (400, 1, "#364a40")]
    b += andrey(300, 900, 2.0, 1, sit=True, seat="#4a2e1c", arm=[(30, 60), (60, 90)]) + pavel(1280, 900, 2.0, -1, sit=True, seat="#4a2e1c", arm=[(20, 60), (36, 90)])
    b += sofya(520, 900, 1.9, 1, sit=True, seat="#4a2e1c") if False else woman(1050, 900, 1.9, -1, dress="#4a6a58", hair="#c8a060", style="long", sit=True, seat="#4a2e1c")
    b += mother(780, 900, 1.8, 1, tilt=2) if False else ""
    b += mother(1450, 900, 1.8, -1)
    return b

def night_search():
    b = wall("#34302e", "#2e2a28", "#1e1612", 640) + lamp(1250, 600, .9, "#c8603c") + glow(1250, 480, 520, "#ffc873", .28) + rug(780, 860, 760, "#3a2428")
    b += rect(940, 560, 330, 40, "#3a2a1c") + rect(900, 420, 300, 120, "#55402c", 3)
    for i in range(7):
        b += rect(930 + i * 36, 442, 26, 76, ["#6a3a2c", "#2c4a5a", "#7a6a3a", "#4a3a5c"][i % 4], 3) + path(f"M{300 + i*30} 770 l30 22 l-20 40", "none", "#e8e2d4", 5, op(.7)) if False else ""
    b += g("".join(rect(-70 + i * 22, 0, 18, 50, ["#6a3a2c", "#2c4a5a", "#7a6a3a", "#4a3a5c"][i % 4]) for i in range(6)), 940, 740, 1)
    b += gendarme(380, 900, 2.05, 1, arm=[(26, 60), (58, 70)]) + gendarme(620, 900, 1.9, 1, arm=[(18, 60), (30, 108)])
    b += pavel(1200, 900, 2.0, -1, tilt=0, arm=[(10, 64), (14, 108)]) + mother(1460, 900, 1.8, -1, arm=[(6, 58), (8, 100)])
    return b

def factory_crowd():
    b = vgrad(0, 0, W, 520, "#56606e", "#9aa2aa") + rect(0, 520, W, 380, "#4a4238") + factory(80, 560, 1.15, False, 3) + street(560, "#3c3228")
    b += smoke(240, 0 + 140, 5, 1.5, 11) + smoke(430, 150, 5, 1.5, 12)
    for i in range(18):
        r = R(i + 40)
        x = 620 + (i % 9) * 100 + r.uniform(-20, 20); y = 700 + (i // 9) * 120
        b += worker(x, y, 1.2 + (i // 9) * .35, 1, coat=r.choice(["#4a4238", "#3a3a44", "#4e3e34", "#3c4a3c"]), hair=r.choice(["#3a2a1c", "#1c1410", "#8a7a5a"]))
    b += pavel(1250, 900, 2.1, -1, arm=[(20, 60), (60, 20)]) + banner(1250, 360, 130, 110) if False else pavel(1250, 900, 2.1, -1, arm=[(20, 60), (60, 20)])
    return b

def leaflets_night():
    b = rect(0, 0, W, H, "#10121e") + vgrad(0, 0, W, 560, "#10121e", "#2a2c48") + circ(1280, 160, 60, "#f2e6cc") + glow(1280, 160, 340, "#f2e6cc", .22)
    b += small_houses(560, 8, 8, "#3a3440", "#16141c", True) + street(560, "#26202c")
    b += g(rect(-5, -180, 10, 180, "#2a2a30") + path("M-34 -190 L34 -190 L22 -228 L-22 -228 Z", "#2a2a30") + rect(-20, -220, 40, 28, "#ffe0a0"), 960, 580, 2.4) + glow(960, 400, 340, "#ffc873", .3)
    b += mother(700, 900, 2.0, 1, arm=[(18, 60), (44, 64)], arm2=[(-4, 60), (10, 100)])
    b += path("M760 640 l50 -16 l30 -4 l-6 34 l-52 10 Z", "#f2ede0") + path("M1040 700 l46 -12 l8 30 l-44 12 Z", "#f2ede0") + path("M1160 640 l40 -10 l8 28 l-40 10 Z", "#f2ede0")
    return b

def may_day():
    b = vgrad(0, 0, W, 520, "#8fb4d8", "#e8dcc0") + small_houses(540, 9, 9, "#c8b896", "#6a3a2c") + street(540, "#8a7a64")
    r = R(5)
    for i in range(30):
        x = r.uniform(80, 1500); y = r.uniform(640, 880)
        b += worker(x, y, 0.9 + (y - 640) / 700, r.choice([1, -1]), coat=r.choice(["#4a4238", "#3a3a44", "#4e3e34", "#6a4a3a", "#3c4a3c"]), hair=r.choice(["#3a2a1c", "#1c1410", "#8a7a5a"]))
    b += pavel(780, 900, 2.35, 1, arm=[(30, 56), (56, 14)], arm2=[(20, 50), (50, 20)]) + banner(836, 330, 260, 320)
    b += mother(1250, 880, 1.9, -1, arm=[(10, 60), (26, 100)])
    return b

def soldiers_square():
    b = vgrad(0, 0, W, 480, "#9ac0e0", "#e8e0c8") + small_houses(500, 12, 9, "#b8a888", "#5a3a30") + street(500, "#8a7a68")
    for i in range(10):
        b += soldier(120 + i * 150, 640 + (i % 2) * 6, 1.25, 1)
    b += pavel(780, 900, 2.2, 1, arm=[(30, 56), (56, 14)], arm2=[(20, 50), (50, 20)]) + banner(832, 400, 220, 280) + mother(1000, 900, 1.9, 1, arm=[(10, 60), (26, 100)])
    b += worker(560, 900, 2.0, 1, arm=[(10, 60), (14, 100)]) + worker(1240, 900, 2.0, -1, coat="#3a3a44")
    return b

def nikolay_piano():
    b = wall("#4e5a4a", "#465244", "#2c2018", 640) + window(1150, 100, 280, 420, ("#9aa8b8", "#d4dae0"), rain=False, seed=9, curtain="#5a3a44", garden=True) + rug(740, 860, 760, "#4a2a34")
    b += piano(520, 660, 1.4) + shelves(1180, 140, 330, 400, 6) if False else piano(560, 660, 1.4)
    b += sofya(700, 900, 1.9, 1, sit=True, seat="#4a2e1c", arm=[(30, 30), (60, 10)]) if False else sofya(920, 900, 1.9, -1, arm=[(12, 60), (26, 100)])
    b += mother(1160, 900, 1.8, -1, arm=[(14, 60), (28, 100)]) + nikolay(300, 900, 2.0, 1, arm=[(14, 62), (24, 106)])
    b += glow(700, 540, 560, "#ffd8a0", .18) + lamp(1330, 600, .8, "#c8603c") if False else glow(700, 540, 560, "#ffd8a0", .18)
    return b

def village_hut():
    b = wall("#3a2e22", "#32281e", "#20160e", 640) + rect(60, 280, 300, 360, "#4a3a2e") + rect(90, 320, 240, 150, "#161010", 6) + glow(210, 400, 200, "#ff9a40", .35)
    b += table(790, 660, 440, 180, "#a8946c") + lamp(900, 648, .8, "#a8602c") + samovar(650, 652, .75) + glow(840, 540, 560, "#ffc873", .28) + icon_corner(1260, 200)
    b += man(1070, 900, 2.05, -1, coat="#5a4a36", hair="#6a4a28", style="short", beard=("#6a4a28", 60), wide=1.1, sit=True, seat="#4a2e1c", arm=[(24, 54), (50, 40)]) + mother(480, 900, 1.9, 1, sit=True, seat="#4a2e1c", arm=[(24, 54), (50, 44)])
    b += woman(1330, 900, 1.7, -1, dress="#6a4a3a", hair="#c8a060", style="scarf")
    return b

def village_fair():
    b = vgrad(0, 0, W, 520, "#a8c4e0", "#eadfc4") + hill(520, "#6a8a54", 3, 20) + small_houses(560, 4, 7, "#a8946c", "#5a4a32") + rect(0, 560, W, 340, "#a89870") + tufts(7, 600, 880, 30, "#6a7a44")
    b += g(rect(0, 0, 8, 150, "#3a2a1c") + path("M0 0 L180 0 L180 60 L0 60 Z", "#6a8a9a"), 300, 640, 1.6)
    r = R(2)
    for i in range(16):
        b += worker(r.uniform(100, 1500), r.uniform(650, 880), r.uniform(1.0, 1.7), r.choice([1, -1]), coat=r.choice(["#6a5a48", "#5a4a3a", "#4a5a4c", "#7a6a58"]), hair=r.choice(["#3a2a1c", "#a89060", "#1c1410"]))
    b += rybin(820, 900, 2.3, 1, arm=[(22, 40), (50, -30)], arm2=[(8, 40), (20, -50)])
    b += horse(1350, 800, 1.0, -1, "#6a4a30") + g(rect(-10, -150, 20, 150, "#3a2a1c") + rect(-120, -140, 240, 20, "#3a2a1c") , 1200, 780, 1) if False else horse(1380, 800, 1.0, -1, "#6a4a30")
    return b

def egors_funeral():
    b = vgrad(0, 0, W, 520, "#7a8490", "#b0b4b6") + rect(0, 520, W, 380, "#6a6458") + hill(520, "#4e5a48", 8, 20) + street(540, "#5a5448")
    for i in range(5):
        b += g(rect(-5, -120, 10, 120, "#2a2018") + rect(-30, -100, 60, 8, "#2a2018"), 1000 + i * 120, 600 + i * 6, 1.1)
    b += g(rect(-120, -42, 240, 50, "#4a3a2c", 4) + rect(-130, -50, 260, 14, "#6a4a30", 3) + path("M-100 -50 L100 -50 L90 -76 L-90 -76 Z", "#e8e0d0"), 780, 740, 1.4)
    for i, x in enumerate((540, 640, 940, 1040)):
        b += worker(x, 880, 1.8, 1, coat="#2a2a30", hair=["#3a2a1c", "#8a7a5a", "#1c1410", "#6a5a3a"][i % 4])
    b += mother(1250, 900, 1.9, -1, arm=[(10, 60), (24, 100)], dress="#2a2a30") + andrey(200, 900, 2.0, 1, coat="#2a2a30", arm=[(30, 56), (56, 14)], arm2=[(20, 50), (50, 20)]) + banner(256, 330, 200, 230)
    return b

def station_crowd():
    b = vgrad(0, 0, W, 560, "#7a8aa0", "#c0c4c4") + rect(0, 560, W, 340, "#5a5448") + rect(0, 520, W, 40, "#3a3430")
    b += g(rect(0, 0, 900, 40, "#2a2420") + "".join(rect(i * 150 + 20, 40, 14, 240, "#2a2420") for i in range(6)), 40, 200, 1.4) + g(rect(0, 0, 80, 40, "#e8dcc0", 4) + rect(8, 8, 64, 24, "#2a2420"), 760, 140, 1.4)
    for k in range(2):
        b += line(0, 640 + k * 90, W, 620 + k * 80, "#2a2420", 12) + "".join(line(i * 120 + k * 40, 620 + k * 90, i * 120 + k * 40 + 40, 660 + k * 90, "#3a3028", 24) for i in range(14)) if False else ""
    b += rect(0, 700, W, 14, "#3a342c") + rect(0, 780, W, 14, "#3a342c")
    r = R(8)
    for i in range(14):
        b += worker(r.uniform(80, 1500), r.uniform(640, 800), r.uniform(1.0, 1.4), r.choice([1, -1]), coat=r.choice(["#4a4238", "#3a3a44", "#4e3e34", "#2a3a4c"]))
    b += mother(800, 900, 2.0, 1, arm=[(14, 60), (30, 100)]) + gendarme(1100, 900, 2.0, -1, arm=[(18, 60), (30, 100)]) + gendarme(470, 900, 1.9, 1)
    b += g(rect(-60, -80, 120, 80, "#6a4a30", 6) + rect(-8, -92, 16, 14, "#3a2a1c"), 640, 920, 1.5)
    return b

def courtroom():
    b = wall("#5a4a3a", "#4e4032", "#2c1e14", 600) + rect(560, 100, 480, 150, "#3a2a1c") + path("M740 40 L860 40 L900 100 L700 100 Z", GOLD) + rect(580, 270, 440, 120, "#2a1c14") + rect(600, 280, 400, 12, GOLD)
    for i, x in enumerate((650, 760, 870)):
        b += man(x, 400, .8, 1, coat="#2a2a40", hair="#8a8a88", style="bald" if i == 1 else "short", beard=("#8a8a88", 40) if i == 0 else None, sit=True)
    b += rect(80, 650, 1440, 24, "#3a2a1c") + "".join(rect(100 + i * 90, 560, 14, 100, "#3a2a1c") for i in range(16))
    for i in range(3):
        b += soldier(300 + i * 90, 880, 1.2, 1)
    b += pavel(780, 900, 2.2, 1, arm=[(18, 60), (60, 10)]) + andrey(560, 900, 2.05, 1) + mother(1300, 900, 1.8, -1, sit=True, seat="#3a2a1c", arm=[(10, 40), (14, 70)])
    b += glow(780, 380, 700, "#ffe0a0", .15)
    return b

def mother_leaflets_bag():
    b = vgrad(0, 0, W, 560, "#34425a", "#7a8aa0") + rect(0, 560, W, 340, "#4a4238") + small_houses(580, 12, 8, "#6a5a48", "#2a2420") + street(580, "#3c3228")
    b += mother(760, 900, 2.2, 1, arm=[(18, 58), (46, 80)], arm2=[(4, 54), (14, 100)]) + g(rect(-50, -80, 100, 80, "#7a5a38", 6) + rect(-10, -92, 20, 14, "#3a2a1c") + path("M-46 -60 L46 -60", "none", "#4a3a28", 4), 880, 900, 1.9)
    return b

def gate_pots():
    b = vgrad(0, 0, W, 560, "#7a8494", "#b8bcc0") + rect(0, 560, W, 340, "#4a4238") + street(560, "#3c3228")
    b += rect(980, 200, 40, 460, "#2a2420") + rect(1480, 200, 40, 460, "#2a2420") + rect(970, 190, 560, 40, "#2a2420") + "".join(line(1040 + i * 36, 230, 1040 + i * 36, 660, "#2a2420", 8) for i in range(12))
    b += factory(1040, 200, .8, False, 2) if False else ""
    b += g(factory(0, 0, 1, False, 3), 80, 600, 1.0)
    for i, x in enumerate((1100, 1230, 1360)):
        b += worker(x, 700 + i * 10, 1.1, 1, coat=["#4a4238", "#3a3a44", "#4e3e34"][i])
    b += gendarme(1300, 900, 2.0, 1, arm=[(26, 60), (58, 70)])
    b += mother(620, 900, 2.0, -1, arm=[(30, 46), (46, 60)], arm2=[(-30, 46), (-46, 60)])
    b += g(ell(0, 0, 36, 12, "#cfa070") + path("M-36 0 C-40 -60 -30 -96 0 -96 C30 -96 40 -60 36 0 Z", "#9a5a38") + ell(0, -96, 28, 8, "#6a3a24"), 560, 790, 2.0) + g(ell(0, 0, 36, 12, "#cfa070") + path("M-36 0 C-40 -60 -30 -96 0 -96 C30 -96 40 -60 36 0 Z", "#9a5a38") + ell(0, -96, 28, 8, "#6a3a24"), 700, 790, 2.0)
    return b


def pilgrims_road():
    b = vgrad(0, 0, W, 520, "#9cc0e0", "#f0e4c4") + hill(500, "#7a9a5c", 4, 24) + hill(560, "#5a7a46", 6, 20) + rect(0, 600, W, 300, "#9a8458")
    b += path("M300 900 C500 760 700 700 800 600 C860 560 900 540 900 520 L960 520 C960 560 1000 640 1200 760 C1400 860 1600 900 1600 900 Z", "#b8a070") + tree(240, 640, 300, seed=2) + tree(1380, 620, 260, seed=5)
    b += sofya(640, 900, 1.9, 1, dress="#5a4a42", arm=[(20, 60), (40, 70)]) + g(path("M-4 -20 L-4 -230", "none", "#4a3220", 10), 700, 760, 1.0)
    b += mother(860, 900, 1.9, 1, dress="#4a4440", arm=[(20, 60), (40, 70)])
    b += g(rect(-34, -70, 68, 70, "#7a5a38", 8) + rect(-8, -84, 16, 18, "#3a2a1c"), 580, 760, 1.2) if False else ""
    return b


def tar_works():
    b = vgrad(0, 0, W, 520, "#7a9a7a", "#cfd8b8") + rect(0, 520, W, 380, "#3a4a34")
    for i in range(9):
        b += tree(i * 200 + 60, 640 + (i % 3) * 20, 420, "#2e2018", ("#2f4a2c", "#3e5a34", "#27401f"), i + 3)
    b += rect(0, 700, W, 200, "#4a4030") + g(rect(-120, -80, 240, 80, "#5a3a24", 4) + path("M-140 -80 L0 -150 L140 -80 Z", "#6a4a2c"), 260, 800, 1.6)
    b += g(ell(0, 0, 80, 26, "#2a2018") + path("M-80 0 C-90 -70 -70 -100 0 -100 C70 -100 90 -70 80 0 Z", "#3a2a1c") + smoke(0, -120, 4, 1.0, 9), 1220, 840, 1.5)
    b += worker(900, 900, 2.0, 1, coat="#5a4a3a", hair="#1c1410", arm=[(22, 60), (60, 70)]) + worker(1050, 900, 2.0, -1, coat="#4a3c2c", hair="#8a7a5a")
    b += mother(560, 900, 1.9, 1, dress="#4a4440", arm=[(20, 60), (40, 70)])
    return b


NAMES = {"01_settlement_dawn": settlement_dawn, "02_kitchen_lamp": kitchen_lamp, "03_khokhol_arrives": khokhol_arrives, "04_evening_songs": evening_songs,
         "05_night_search": night_search, "06_factory_crowd": factory_crowd, "07_gate_pots": gate_pots, "08_may_day": may_day, "09_soldiers_square": soldiers_square,
         "10_nikolay_piano": nikolay_piano, "11_pilgrims_road": pilgrims_road, "12_tar_works": tar_works, "13_egors_funeral": egors_funeral, "14_village_fair": village_fair,
         "15_village_hut": village_hut, "16_courtroom": courtroom, "17_mother_with_bag": mother_leaflets_bag, "18_station_crowd": station_crowd}


def cover(lang="en"):
    S = 3000
    b = f'<rect width="{S}" height="{S}" fill="#2a0e12"/>' + vgrad(0, 0, S, 2500, "#2a0c10", "#6a1c22", "#c0583a")
    b += glow(1500, 1500, 1300, "#ffb070", .35)
    r = R(77)
    for i in range(18):
        b += rect(r.uniform(0, S), 1650 + r.uniform(-60, 40), r.uniform(80, 200), r.uniform(200, 440), "#1c0c10", e=op(.9)) if False else ""
    b += rect(0, 1780, S, 700, "#1a0a0e") + "".join(rect(i * 220 + 30, 1500 - (i % 3) * 60, 70, 300 + (i % 3) * 60, "#26101a") for i in range(14))
    b += g(factory(0, 0, 1, False, 3), 820, 1900, 2.0)
    b += g(smoke(0, 0, 5, 2.4, 3), 1080, 900, 1.0)
    b += g(banner(0, 0, 360, 460), 1700, 1400, 1.9)
    b += g(mother(0, 0, 1, 1, arm=[(20, 60), (40, 40)], arm2=[(-4, 54), (10, 100)]), 1450, 2600, 3.8)
    b += path("M0 2640 C700 2590 1400 2650 3000 2600 L3000 3000 L0 3000 Z", "#0e0608")
    if lang == "ru":
        a, t, sub = "МАКСИМ ГОРЬКИЙ", [("Мать", 520)], ["РОМАН · 1906–1907"]
    else:
        a, t, sub = "MAXIM GORKY", [("Mother", 480)], ["A NOVEL · 1906–1907"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="230" font-size="100" letter-spacing="24" fill="{GOLD}">{a}</text>'
    y = 640
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{2850 + k * 110}" font-size="74" letter-spacing="12" fill="{CREAM}" opacity=".88">{w}</text>'
    return svg(b + txt + "</g>", S, S, False)


if __name__ == "__main__":
    import sys
    os.makedirs("art", exist_ok=True)
    for n, fn in NAMES.items():
        if len(sys.argv) > 1 and n not in sys.argv[1:]:
            continue
        artlib._ids[0] = 0
        open(f"art/{n}.svg", "w").write(svg(fn()))
    if len(sys.argv) == 1 or "covers" in sys.argv:
        artlib._ids[0] = 0
        open("art/cover.svg", "w").write(cover("en"))
        artlib._ids[0] = 0
        open("art/cover_ru.svg", "w").write(cover("ru"))
    print(len(NAMES), "pictures + covers")

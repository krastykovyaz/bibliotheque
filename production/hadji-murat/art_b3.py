#!/usr/bin/env python3
"""Block 3 of Hadji Murat: chapters VIII-XI (the Avdeev family's winter, the dinner at Vorontsov's, the first audience, the story told to Loris-Melikov)."""
import math
from artlib import *
from hmlib import *

SHEEP, SHEEP2 = "#b8966a", "#8a6a44"


# ------------------------------------------------------------------ local helpers
def epaul(sh, hw=36, col=GOLD):
    return rect(-hw - 4, sh + 4, 22, 8, col) + rect(hw - 18, sh + 4, 22, 8, col)


def peasant(x, y, s=1.0, flip=1, coat=SHEEP, hat="#4a3a2a", beard=None, hair="#6a4a2a", **k):
    return man(x, y, s, flip, **{**dict(coat=coat, trousers="#5a4a3a", hair=hair, beard=beard, wide=1.1), **k}) + g(fur_hat(1.0, hat), x, y, s, flip)


def baba(x, y, s=1.0, flip=1, dress="#7a4a3a", kerchief="#c8b8a0", **k):
    return woman(x, y, s, flip, **{**dict(dress=dress, hair=kerchief, style="scarf", wide=1.05), **k})


def flail(x, y, s, flip, up, sh=-262):
    """A flail in the hand of a man made with arm=ARM_UP or ARM_DOWN."""
    if up:
        b = line(40, sh - 20, 120, sh - 150, "#6a4a2a", 7) + path("M120 -412 L150 -360 L168 -330", "none", "#4a3220", 9)
    else:
        b = line(54, sh + 120, 130, -60, "#6a4a2a", 7) + path("M130 -60 L200 -26", "none", "#4a3220", 9)
    return g(b, x, y, s, flip)


ARM_UP = [(26, 30), (44, -22)]
ARM_DOWN = [(30, 70), (56, 118)]


def snow_roof(x, y, w, h, snow="#eef1f5"):
    return path(f"M{x-24} {y} L{x+w*.5:.0f} {y-h} L{x+w+24} {y} Z", "#6a5238") + path(f"M{x-14} {y-4} L{x+w*.5:.0f} {y-h-8} L{x+w+14} {y-4} L{x+w+6} {y-16} L{x+w*.5:.0f} {y-h-18} L{x-6} {y-16} Z", snow)


def izba(x, y, w=220, h=110, lit=True, snow=True, door=True):
    """A log hut with a snowy roof; (x, y) = bottom left."""
    b = rect(x, y - h, w, h, "#7a5a3a") + "".join(rect(x, y - h + k * 18, w, 3, "#00000030") for k in range(1, int(h // 18) + 1))
    b += snow_roof(x, y - h, w, h * .55, "#eef1f5" if snow else "#7a6a4a")
    b += rect(x + w * .62, y - h * .68, 38, 36, "#ffc873" if lit else "#2a2018") + rect(x + w * .62 - 5, y - h * .68 - 5, 48, 5, "#3a2a1c") + line(x + w * .62 + 19, y - h * .68, x + w * .62 + 19, y - h * .68 + 36, "#3a2a1c", 3)
    if door:
        b += rect(x + w * .14, y - h * .62, 36, h * .62, "#3a2a1e")
    return b


def sheaves(x, y, n=8, w=62, col="#c8a458"):
    return "".join(path(f"M{x+k*w:.0f} {y} L{x+k*w+8:.0f} {y-18} L{x+k*w+w-8:.0f} {y-18} L{x+k*w+w:.0f} {y} Z", col) + line(x + k * w + 8, y - 12, x + k * w + w - 8, y - 12, "#8a6a30", 2) for k in range(n))


def bare_tree(x, base, h, seed=1, col="#4a3a30", snow=True):
    r = R(seed)
    b = path(f"M{x-8} {base} L{x-3} {base-h*.5:.0f} L{x+4} {base-h*.5:.0f} L{x+9} {base} Z", col)
    for k in range(7):
        a = r.uniform(-1.1, 1.1)
        y0 = base - h * (.35 + .09 * k)
        b += path(f"M{x} {y0:.0f} Q{x+a*h*.12:.0f} {y0-h*.1:.0f} {x+a*h*.26:.0f} {y0-h*.2:.0f}", "none", col, 5) + (path(f"M{x+a*h*.05:.0f} {y0-h*.04:.0f} L{x+a*h*.24:.0f} {y0-h*.19:.0f}", "none", "#eef1f5", 3, op(.8)) if snow else "")
    return b


def moon(x, y, r=46, col="#f2e8d0"):
    return glow(x, y, r * 4, col, .25) + circ(x, y, r, col)


# ================================================================== CHAPTER VIII
def threshing_floor():
    b = vgrad(0, 0, W, H, "#141c38", "#4a5078", "#d89a8a") + moon(250, 470, 54, "#f4ead2")
    b += hill(560, "#b8c2d4", 3, 20) + hill(590, "#cdd5e2", 7, 14)
    b += "".join(izba(x, 590 + dy, w, h, lit=(i % 2 == 0)) for i, (x, dy, w, h) in enumerate([(930, 0, 190, 90), (1190, 20, 230, 100), (1400, -8, 170, 80)]))
    b += "".join(bare_tree(x, 600 + d, h, s) for x, d, h, s in [(780, 0, 190, 2), (1130, 10, 160, 4), (1530, 0, 210, 5)])
    b += vgrad(0, 610, W, H - 610, "#e6eaf0", "#aab4c8") + hill(640, "#dde3ec", 5, 10)
    # the barn and the threshing floor
    b += rect(40, 330, 420, 280, "#6a4e34") + "".join(rect(40, 330 + k * 22, 420, 3, "#00000030") for k in range(1, 13)) + path("M10 332 L250 220 L490 332 Z", "#5a4630") + path("M30 326 L250 232 L470 326 L460 314 L250 218 L40 314 Z", "#eef1f5") + rect(170, 440, 130, 170, "#1e1610") + glow(235, 520, 180, "#ffc873", .4)
    b += ell(760, 730, 560, 90, "#f4f6fa") + ell(760, 730, 560, 90, "none", 'stroke="#c8d0dc" stroke-width="3"')
    b += sheaves(380, 700, 6, 64) + sheaves(300, 752, 7, 64)
    # people: old man, daughter-in-law, girl and Akim coming
    b += peasant(560, 790, 1.12, 1, beard=("#d8d4cc", 48), arm=ARM_UP, arm2=[(10, 60), (40, 30)]) + flail(560, 790, 1.12, 1, True)
    b += baba(790, 790, 1.08, -1, dress="#7a3a34", arm=ARM_DOWN) + flail(790, 790, 1.08, -1, False)
    b += baba(1000, 780, 1.0, -1, dress="#4a5a7a", kerchief="#d8c8b0", arm=ARM_UP) + flail(1000, 780, 1.0, -1, True)
    b += peasant(1250, 745, .82, -1, coat="#9a7a54", hat="#3a2a1c", hair="#4a3220")
    b += mist(660, 90, .22, 2)
    return b


def old_woman_comes():
    b = vgrad(0, 0, W, H, "#7a86ae", "#f0b898", "#fbe2b8") + circ(1180, 380, 70, "#fff0c8") + glow(1180, 380, 380, "#ffd89a", .5)
    b += hill(470, "#c4ccdc", 3, 18) + hill(540, "#dbe1ea", 6, 14)
    b += izba(70, 560, 250, 120, True) + izba(380, 540, 210, 100, False) + izba(1250, 560, 260, 120, True) + izba(1030, 530, 190, 90, False)
    b += smoke(190, 456, 6, 3, "#e8e4e0", .55) + smoke(1380, 456, 6, 5, "#e8e4e0", .55)
    b += bare_tree(660, 590, 240, 3) + bare_tree(960, 580, 200, 6) + bare_tree(1520, 640, 260, 8)
    b += vgrad(0, 590, W, H - 590, "#f0f2f6", "#b8c2d4") + hill(620, "#e6ebf2", 9, 10)
    # the path trodden in the snow
    b += path("M1500 900 C1250 780 1000 760 760 700 C640 670 560 650 520 640", "none", "#b8c0d0", 46, op(.55))
    # the heap of grain with men and women
    b += path("M360 730 C400 650 520 640 640 650 C760 660 860 700 900 740 Z", "#d8b868") + path("M400 720 C470 664 600 664 700 680", "none", "#f0d890", 6, op(.7))
    b += peasant(480, 760, 1.0, 1, beard=("#d8d4cc", 48), arm=[(20, 50), (60, 100)]) + line(560, 640, 520, 740, "#5a4a3a", 7)
    b += peasant(280, 770, .96, 1, coat="#9a7a54", hat="#3a2a1c", hair="#4a3220", arm=[(20, 50), (50, 100)])
    b += baba(820, 790, 1.0, -1, dress="#7a3a34", arm=[(24, 60), (60, 120)]) + line(860, 700, 900, 790, "#5a4a3a", 6) + baba(960, 780, .98, -1, dress="#4a5a7a", kerchief="#d8c8b0", arm=[(24, 60), (60, 120)])
    # the old woman in new bast shoes
    b += baba(1290, 800, 1.18, -1, dress="#5a4a58", kerchief="#e8e0d0", arm=[(20, 50), (50, 90)]) + g(path("M-40 -52 L50 -52 L58 0 L-48 0 Z", "#e8e0d0") + rect(-22, -20, 56, 18, "#a0803c", 6), 1290, 800, 1.18, -1)
    return b


def sledge_to_town():
    b = vgrad(0, 0, W, H, "#a8b4c8", "#e6dcd4", "#f6e8d4") + glow(1300, 340, 420, "#ffe2b0", .5)
    # town on the horizon with a church
    b += hill(470, "#c6cede", 2, 14)
    b += "".join(rect(1050 + k * 70, 420 - (k % 3) * 14, 56, 56 + (k % 3) * 14, ["#cfc7b8", "#b8a898", "#d8cfc0"][k % 3]) + path(f"M{1044+k*70} {420-(k%3)*14} L{1078+k*70} {392-(k%3)*14} L{1112+k*70} {420-(k%3)*14} Z", "#8a5a48") for k in range(7))
    b += rect(1130, 300, 40, 130, "#f0ece0") + path("M1120 300 L1150 246 L1180 300 Z", "#3a5a4a") + circ(1150, 232, 10, GOLD) + line(1150, 214, 1150, 190, GOLD, 4)
    b += "".join(pine(x, 520 + d, h, s, snow=True) for x, d, h, s in [(80, 0, 220, 3), (240, 20, 170, 4), (420, 10, 190, 5)])
    b += vgrad(0, 500, W, H - 500, "#f2f4f8", "#c4cede") + hill(540, "#e8edf4", 4, 12)
    b += path("M-40 700 C300 640 800 620 1650 560 L1650 640 C900 700 400 770 -40 800 Z", "#dcc8b4", e=op(.7))
    b += "".join(bare_tree(x, y, h, s) for x, y, h, s in [(1480, 600, 250, 1), (1300, 580, 190, 2), (150, 640, 270, 5)])
    # second sledge with the grandson, first sledge with the old man (moving left to right)
    def sledge(x, y, s, rider_fn):
        r = path("M-210 0 C-232 0 -236 -34 -214 -36 L110 -36", "none", "#2a1c12", 10) + rect(-190, -62, 300, 30, "#7a5a38") + rect(-190, -96, 300, 12, "#5a4228") + path("M-196 -62 L-176 -108 L90 -108 L110 -62 Z", "#c8a458")
        return g(horse(160, 0, .8, 1, "#6a4a30") + path("M60 -60 L-60 -52", "none", "#2a1c12", 5) + rider_fn() + r, x, y, s)
    b += sledge(560, 760, .86, lambda: boy(-30, -64, 1.0, 1, "#7a4a3a") + g(fur_hat(1.0, "#5a4a3a"), -30, -64 + 20, .52 * 1.3, 1))
    b += sledge(1120, 790, 1.05, lambda: man(-40, -94, 1, 1, coat=SHEEP2, sit=True, hair="#d8d4cc", beard=("#d8d4cc", 48), arm=[(40, 66), (80, 24)], arm2=[(30, 50), (70, 20)]) + g(fur_hat(1.0, "#3a2a1c"), -40, -94, 1, 1))
    return b


# ================================================================== CHAPTER IX
def tiflis_palace_dusk():
    b = sky("dusk") + stars(3, 24, 260)
    b += mountains(560, ("#6a5a82", "#554a72", "#3e3a5c"), 4, False, 130)
    # hills of Tiflis with small houses and a church
    b += hill(560, "#3a3450", 3, 20) + "".join(rect(60 + k * 130, 540 - (k * 37) % 50, 70, 46, "#4a4258") + rect(78 + k * 130, 556 - (k * 37) % 50, 12, 14, "#ffc873", e=op(.8)) for k in range(12))
    # the palace
    b += rect(260, 330, 1080, 310, "#e8dcc0") + rect(260, 330, 1080, 26, "#c8bc9c") + rect(600, 290, 400, 60, "#d8ccae") + path("M580 292 L800 214 L1020 292 Z", "#cfc3a4") + circ(800, 262, 22, "#b8ac8c")
    b += "".join(rect(640 + k * 76, 350, 24, 290, "#f4ecd8") + rect(634 + k * 76, 340, 36, 14, "#d8ccae") for k in range(5))
    b += "".join(rect(x, 400 + dy, 56, 100, "#ffc873") + line(x + 28, 400 + dy, x + 28, 500 + dy, "#8a6a40", 3) + path(f"M{x-6} {400+dy} L{x+28} {378+dy} L{x+62} {400+dy} Z", "#c8bc9c") + glow(x + 28, 450 + dy, 90, "#ffc873", .3) for x, dy in [(310, 0), (410, 0), (510, 0), (1070, 0), (1170, 0), (1270, 0)])
    b += rect(760, 520, 80, 120, "#8a5a30") + glow(800, 560, 160, "#ffc873", .4)
    b += rect(220, 636, 1160, 30, "#b8ac90") + rect(200, 660, 1200, 26, "#a49878") + rect(180, 684, 1240, 24, "#908468")
    b += vgrad(0, 700, W, H - 700, "#4e4454", "#2a2430")
    # lamps and sentries
    for x in (180, 1420):
        b += rect(x - 4, 520, 8, 200, "#1e1a22") + glow(x, 510, 90, "#ffc873", .7) + rect(x - 12, 490, 24, 32, "#ffe2a0")
    b += soldier(660, 722, .9, 1) + soldier(940, 722, .9, -1)
    # the courier troika arriving from the right, dust behind
    def dusthorse(x, y, s, col): return horse(x, y, s, -1, col)
    b += ell(1440, 790, 260, 40, "#8a7a78", op(.35)) + ell(1520, 770, 200, 50, "#9a8a88", op(.3))
    b += dusthorse(1060, 790, .62, "#3a2a24") + dusthorse(1160, 770, .56, "#6a4a30") + dusthorse(1250, 790, .6, "#2a2220")
    b += path("M1300 740 L1460 740 L1480 700 L1330 690 Z", "#5a3a2a") + rect(1320, 690, 140, 14, "#3a2418") + circ(1340, 790, 30, "#2a1c14") + circ(1340, 790, 20, "none", 'stroke="#8a6a40" stroke-width="5"') + circ(1450, 790, 30, "#2a1c14")
    b += g(man(0, 0, 1, -1, coat="#4a4a54", hair="#6a4a2a", sit=True, arm=[(20, 40), (40, 0)]) + g(forage_cap(1.0, "#8a8478", "#3a3a40")), 1390, 700, .55, 1)
    return b


def dinner_room(extra_light=True):
    b = rect(0, 0, W, 680, "#7a2c36") + "".join(rect(x, 0, 16, 680, "#00000018") for x in range(0, W, 120)) + rect(0, 560, W, 120, "#5a1c28") + rect(0, 556, W, 10, GOLD)
    b += vgrad(0, 680, W, H - 680, "#4a2a22", "#1c100e")
    b += window(120, 90, 200, 300, ("#3a4468", "#7a7a98"), rain=False, garden=False, curtain="#d8b868") + window(1280, 90, 200, 300, ("#3a4468", "#7a7a98"), rain=False, garden=False, curtain="#d8b868")
    b += frame(520, 90, 220, 270, "#4a5a50") + frame(860, 90, 220, 270, "#5a4a3a")
    for x in (420, 800, 1180):
        b += line(x, 0, x, 120, "#b58a42", 4) + path(f"M{x-70} 120 L{x+70} 120 L{x+40} 156 L{x-40} 156 Z", GOLD) + glow(x, 140, 200, "#ffd89a", .5) + "".join(candle(x + dx, 138, .22) for dx in (-56, -28, 0, 28, 56))
    return b


def seated(fn_kind, x, y, s, flip, **k):
    if fn_kind == "w":
        return woman(x, y, s, flip, sit=True, **k)
    return man(x, y, s, flip, sit=True, **k)


def table_set(x, y, w, h=300, glasses=True):
    """A long dinner table: top edge at y, covered with a white cloth, candlesticks, plates."""
    b = rect(x - w / 2, y, w, h, "#f2ece0") + rect(x - w / 2, y, w, 18, "#fffaf0") + rect(x - w / 2, y + 18, w, 6, "#00000018")
    b += "".join(path(f"M{xx} {y+30} Q{xx+20} {y+120} {xx+8} {y+h}", "none", "#00000010", 10) for xx in range(int(x - w / 2) + 40, int(x + w / 2), 90))
    return b


def dinner_wide():
    b = dinner_room()
    ty = 640
    # the people (behind the table)
    b += seated("w", 250, 706, 1.0, 1, dress="#2a3a5a", hair="#2a1c20", style="bun") 
    b += seated("w", 430, 710, 1.0, 1, dress="#7a2a4a", hair="#1a1214", style="bun")
    b += seated("m", 660, 700, 1.0, 1, coat="#1c1c22", hair="#e8e6e0", moust="#e8e6e0", wide=.82, tall=1.02, arm=[(20, 70), (50, 100)]) + circ(676, 468, 8, "#f4f0e4")
    b += seated("m", 960, 702, 1.05, -1, coat="#3a4a60", hair="#c26a34", moust="#c26a34", wide=1.05, arm=[(24, 40), (60, -30)], arm2=[(-10, 60), (10, 110)]) + g(epaul(-222), 960, 702, 1.05, -1)
    b += seated("m", 1200, 704, 1.0, -1, coat="#6a2a3a", hair="#1c1410", moust="#1c1410", wide=.95, arm=[(10, 70), (-10, 110)])
    b += seated("w", 1400, 708, 1.0, -1, dress="#4a3a58", hair="#6a5a5a", style="bun", wide=.95)
    b += table_set(W / 2, ty, 1700, 300)
    b += "".join(plate(x, ty + 60, "#c89048", .7) + cup(x + 60, ty + 52, .8) for x in range(140, 1500, 170))
    b += "".join(g(rect(-5, -90, 10, 90, "#c79a4a") + rect(-26, -96, 52, 8, "#c79a4a") + "".join(rect(dx - 2, -118, 4, 24, "#f4efe2") + path(f"M{dx} -134 C{dx+6} -124 {dx+3} -118 {dx} -118 C{dx-3} -118 {dx-6} -124 {dx} -134 Z", "#ffd04a") for dx in (-22, 0, 22)) + glow(0, -120, 120, "#ffd89a", .45), x, ty + 14) for x in (480, 800, 1120))
    # servants at the back
    b += man(110, 600, .9, 1, coat="#8a2a2a", trousers="#e8e4d8", hair="#3a2a20", arm2=[(-8, 62), (4, 112)]) + man(1500, 600, .9, -1, coat="#8a2a2a", trousers="#e8e4d8", hair="#3a2a20")
    return b


def dinner_close():
    b = rect(0, 0, W, 700, "#5a1c28") + "".join(rect(x, 0, 24, 700, "#00000016") for x in range(0, W, 160)) + vgrad(0, 700, W, H - 700, "#3a2220", "#150c0c")
    b += frame(630, 80, 340, 260, "#5a4a3a") + glow(800, 400, 700, "#ffd89a", .22)
    b += seated("w", 300, 800, 1.45, 1, dress="#2a2a3a", hair="#bfb8b0", style="bun", wide=1.0, arm=[(12, 64), (40, 20)], arm2=[(10, 40), (30, -34)]) 
    b += seated("w", 560, 770, 1.3, 1, dress="#cdb89a", hair="#1a1214", style="bun", wide=1.0)
    b += seated("m", 840, 800, 1.45, 1, coat="#1c1c22", hair="#e8e6e0", moust="#e8e6e0", wide=.82, tall=1.02, arm=[(20, 70), (50, 100)]) + circ(840 + 16, 800 - 262 * 1.45 + 20, 10, "#f4f0e4")
    b += seated("m", 1230, 810, 1.45, -1, coat="#5a2a4a", hair="#1c1410", moust="#1c1410", wide=.95, arm=[(24, 30), (60, -26)], arm2=[(-8, 62), (10, 110)]) + g(rect(-18, -240, 36, 6, GOLD), 1230, 810, 1.45, -1)
    b += table_set(W / 2, 650, 1800, 300)
    b += "".join(plate(x, 700, "#b8602c", .9) for x in (250, 700, 1150)) + "".join(cup(x, 690, 1.1) for x in (420, 980, 1380))
    b += g(rect(-6, -110, 12, 110, "#c79a4a") + rect(-34, -118, 68, 10, "#c79a4a") + "".join(rect(dx - 3, -150, 6, 32, "#f4efe2") + path(f"M{dx} -172 C{dx+8} -160 {dx+4} -150 {dx} -150 C{dx-4} -150 {dx-8} -160 {dx} -172 Z", "#ffd04a") for dx in (-28, 0, 28)) + glow(0, -150, 160, "#ffd89a", .6), 540, 690, 1.2)
    return b


def card_table():
    b = rect(0, 0, W, 700, "#2a3a34") + "".join(rect(x, 0, 12, 700, "#00000020") for x in range(0, W, 110)) + rect(0, 590, W, 110, "#1e2a26") + rect(0, 586, W, 8, GOLD)
    b += vgrad(0, 700, W, H - 700, "#3a2418", "#150c0a")
    b += window(120, 80, 190, 330, ("#0e1426", "#2a3558"), rain=False, garden=False, curtain="#7a2a34") + circ(215, 200, 24, "#f2e8d0")
    b += frame(560, 70, 190, 240, "#4a3a2a") + frame(1250, 90, 200, 250, "#3a4a50")
    # the doorway on the right with the footman and the courier's letter
    b += rect(1360, 380, 200, 330, "#120c0a") + rect(1350, 370, 220, 14, GOLD) + glow(1460, 560, 260, "#ffc873", .18)
    b += man(1470, 720, .95, -1, coat="#8a2a2a", trousers="#e8e4d8", hair="#3a2a20", arm=[(20, 60), (50, 70)], arm2=[(-6, 60), (14, 70)]) + g(rect(48, -250, 40, 6, "#c8c0b0") + rect(56, -258, 26, 8, "#f6f2e8"), 1470, 720, .95, -1)
    # the round table
    b += ell(760, 700, 360, 70, "#1e5a3a") + ell(760, 700, 360, 70, "none", 'stroke="#c79a4a" stroke-width="6"') + path("M400 704 C400 780 460 800 760 800 C1060 800 1120 780 1120 704 C1100 760 1000 774 760 774 C520 774 420 760 400 704 Z", "#3a2418")
    # players (hips at 100 above their y; legs under the table)
    b += seated("m", 470, 770, 1.1, 1, coat="#1a1a1e", hair="#e8e6e0", moust="#e8e6e0", wide=.82, tall=1.02, arm=[(20, 50), (46, -52)], arm2=[(10, 60), (50, 90)]) + circ(470 + 54 * 1.1, 770 - 262 * 1.1 + 18, 5, "#d8d0b8")
    b += seated("m", 1070, 772, 1.1, -1, coat="#5a2a4a", hair="#1c1410", moust="#1c1410", wide=.95, arm=[(24, 60), (50, 100)], arm2=[(-8, 62), (10, 106)])
    b += seated("m", 760, 626, .8, 1, coat="#3a3a48", hair="#9a9a96", moust="#9a9a96", wide=1.0, arm=[(20, 50), (40, 90)])
    # cards, snuffbox and the lamp
    b += "".join(path(f"M{x} {y} l34 -6 l8 40 l-34 6 Z", "#f6f1e4", e=f'transform="rotate({r} {x} {y})"') for x, y, r in [(640, 690, -8), (700, 700, 6), (850, 700, -3), (900, 690, 9)])
    b += g(rect(-26, -14, 52, 14, "#d8a838", 3) + rect(-18, -10, 36, 6, "#a8782a"), 740, 716) + lamp(780, 700, .8, "#6a8a5a") + glow(760, 560, 560, "#ffc873", .25)
    return b


# ================================================================== CHAPTER X
def parquet(y0, col1="#8a5a30", col2="#5a3a20"):
    b = vgrad(0, y0, W, H - y0, col1, col2)
    b += "".join(line(800 + (x - 800) * .3, y0, x, H, "#00000028", 3) for x in range(-800, 2400, 200))
    b += "".join(line(0, y0 + 20 + k * k * 4 + k * 18, W, y0 + 20 + k * k * 4 + k * 18, "#00000020", 2) for k in range(9))
    return b


def hadji_white(x, y, s=1.0, flip=1, sit=False, **k):
    b = man(x, y, s, flip, **{**dict(coat="#efe9dc", trousers="#1e1a1a", hair="#5a3a22", beard=("#8a4a26", 32), style="short", wide=1.0, tall=.98, shirt="#8a6a40", sit=sit), **k})
    sh = (-222 if sit else -262) * .98
    b += g("".join(rect(-24 + j * 7, sh + 28, 5, 34, "#5a4a3a", 2) + rect(2 + j * 7, sh + 28, 5, 34, "#5a4a3a", 2) for j in range(3)), x, y, s, flip)
    b += g(papakha(.98, "#6a6560") + turban(.98, "#f1ede2"), x, y, s, flip)
    return b


def window_blind(x, y, w, h):
    return rect(x - 12, y - 12, w + 24, h + 24, "#3a2a1c") + rect(x, y, w, h, "#e8f0e4") + "".join(rect(x, y + k * 16, w, 10, "#5a7a4a") for k in range(int(h // 16))) + rect(x, y, w, h, "#fff6d0", 0, op(.18))


def reception():
    b = rect(0, 0, W, 560, "#d8d0bc") + "".join(rect(x, 0, 6, 560, "#00000012") for x in range(0, W, 200)) + rect(0, 500, W, 70, "#b8ac90") + rect(0, 494, W, 8, GOLD)
    b += parquet(560, "#9a6a3a", "#4a2c18")
    b += "".join(window_blind(x, 70, 130, 330) for x in (150, 450, 1020, 1320))
    b += rect(740, 140, 120, 360, "#5a3a22") + rect(754, 154, 92, 150, "#7a5a3a") + rect(754, 316, 92, 170, "#7a5a3a") + circ(836, 330, 6, GOLD)  # the study door
    for x in (300, 1300):
        b += rect(x - 30, 440, 60, 60, "#c8bca0") + rect(x - 12, 280, 24, 160, "#ece4d0") + rect(x - 28, 266, 56, 18, "#c8bca0")
    # the waiting crowd (left and right of the aisle)
    b += kamenev(150, 760, 1.0, 1, coat="#2a3a58", hair="#c8c0b0", moust="#c8c0b0", cap=False) + g(epaul(-262), 150, 760, 1.0, 1) + soldier(250, 735, .86, 1, coat="#3a4458")
    b += baba(380, 745, .9, 1, dress="#1a1a1e", kerchief="#1a1a1e", style="scarf") 
    b += man(1210, 740, .95, -1, coat="#7a2a3a", hair="#1c1410", moust="#1c1410", wide=1.0) + g(fur_hat(1.0, "#2a1c14"), 1210, 740, .95, -1)
    b += kamenev(1360, 770, 1.0, -1, coat="#2e3a30", hair="#c26a34", moust="#c26a34", cap=False) + g(epaul(-262), 1360, 770, 1.0, -1) + g(circ(-6, -208, 7, "#c8d0e0") + circ(-20, -190, 5, "#c8d0e0"), 1360, 770, 1.0, -1)
    b += man(1480, 745, .9, -1, coat="#5a5a66", hair="#6a5a4a", moust="#6a5a4a", wide=1.1)
    # the adjutant at the study door
    b += officer(940, 570, .5, -1, coat="#2e4034", hair="#e0c888", moust="#e0c888", cap=False)
    # Hadji Murat enters, limping, hand on the dagger
    b += hadji_white(700, 800, 1.18, 1, arm=[(30, 60), (50, 92)], arm2=[(-10, 40), (18, 38)]) + g(path("M20 -134 L110 -146 L112 -128 L24 -118 Z", "#cfd4d8") + rect(0, -142, 30, 18, "#5a3a22", 4), 700, 800, 1.18, 1)
    return b


def study_standing():
    b = rect(0, 0, W, 600, "#c8c0a8") + "".join(rect(x, 0, 8, 600, "#00000012") for x in range(0, W, 160)) + rect(0, 520, W, 80, "#a89c80")
    b += "".join(window_blind(x, 70, 160, 380) for x in (180, 1230)) + glow(260, 260, 420, "#fff2c0", .4) + glow(1310, 260, 420, "#fff2c0", .4)
    b += frame(660, 70, 300, 200, "#5a6a58") + rect(560, 300, 100, 200, "#8a7a64") 
    b += parquet(600, "#8a5a30", "#3a2214") + rug(800, 800, 520, "#5a2a2c")
    # the huge table, maps and a ink-stand
    b += rect(560, 560, 520, 18, "#3a2418") + rect(580, 578, 480, 150, "#4a2e1c") + rect(600, 548, 460, 14, "#d8d0b8") + "".join(path(f"M{600+k*90} 550 l60 -6 l4 -14 l-62 8 Z", "#f0ead8") for k in range(4)) + rect(980, 520, 18, 30, "#2a2a30")
    b += line(1030, 520, 1060, 470, "#e8e4d8", 4)
    # Vorontsov standing at the table edge (right), Hadji on the left, prince Tarkhanov in the middle behind
    b += vorontsov(1180, 790, 1.15, -1, arm=[(10, 60), (-20, 100)], arm2=[(-8, 62), (-4, 70)])
    b += poltoratsky(820, 640, .8, 1, coat="#3a3a50", hair="#2a1c14", moust="#2a1c14", cap=False)
    b += hadji_white(430, 800, 1.2, 1, arm=[(26, 60), (44, 104)], arm2=[(8, 70), (36, 100)], tilt=4)
    return b


def study_seated():
    b = rect(0, 0, W, 620, "#bcb49a") + "".join(rect(x, 0, 8, 620, "#00000012") for x in range(0, W, 140)) + rect(0, 540, W, 80, "#a09478")
    b += window_blind(640, 80, 300, 300) + glow(790, 230, 480, "#fff2c0", .35)
    b += rect(60, 90, 360, 260, "#e8e0c8", 4) + "".join(path(f"M{100+k*60} 130 q20 40 -10 90 q30 30 20 100", "none", ["#6a8a9a", "#8a6a4a", "#7a8a5a"][k % 3], 4, op(.6)) for k in range(5))  # a map
    b += parquet(620, "#946434", "#3e2616") + rug(780, 790, 640, "#4a2a34")
    # low divan with cushions, left
    b += rect(80, 640, 560, 100, "#7a2a2a", 8) + rect(90, 650, 540, 30, "#a8483a") + rect(80, 580, 40, 80, "#5a2020", 8) + "".join(path(f"M{110+k*120} 650 l50 0 l-25 40 Z", "#d8b868", e=op(.5)) for k in range(4)) + rect(120, 740, 60, 40, "#2a1810") + rect(540, 740, 60, 40, "#2a1810")
    b += hadji_white(300, 730, 1.12, 1, sit=True, arm=[(24, 60), (60, 24)], arm2=[(12, 54), (40, 78)])
    # armchair on the right with Vorontsov
    b += rect(1120, 690, 270, 60, "#2a1c1a", 8) + rect(1330, 520, 60, 200, "#2a1c1a", 12) + rect(1130, 740, 40, 60, "#1a100e") + rect(1340, 740, 40, 60, "#1a100e")
    b += man(1280, 740, 1.1, -1, coat="#1c1c22", hair="#e8e6e0", moust="#e8e6e0", sit=True, wide=.82, tall=1.02, arm=[(14, 66), (-10, 100)], arm2=[(-8, 62), (-4, 100)])
    b += poltoratsky(790, 780, .98, 1, coat="#3a3a50", hair="#2a1c14", moust="#2a1c14", cap=False, arm=[(18, 60), (30, 28)])
    b += rect(710, 690, 140, 14, "#4a2e1c") 
    return b


def ballroom():
    b = rect(0, 0, W, 600, "#ece0c4") + "".join(rect(x, 0, 14, 600, "#d8c8a0") for x in range(40, W, 160)) + rect(0, 520, W, 80, "#d0c098") + rect(0, 514, W, 8, GOLD)
    for x in (260, 800, 1340):
        b += line(x, 0, x, 110, "#b58a42", 4) + path(f"M{x-130} 110 L{x+130} 110 L{x+90} 170 L{x-90} 170 Z", GOLD) + glow(x, 150, 360, "#fff0c0", .55) + "".join(circ(x + dx, 100, 7, "#fff6d8") for dx in range(-110, 111, 36))
    b += "".join(rect(x, 190, 120, 280, "#3a2a44", 4) + rect(x + 10, 200, 100, 260, "#0e1426") for x in (60, 1420)) + "".join(path(f"M{x} 520 q-30 -90 -80 -130 q60 10 100 -20 q-20 70 -20 150 Z", "#2a5a3a") for x in (170, 1470))
    b += vgrad(0, 600, W, H - 600, "#d8b878", "#8a6a3a") + "".join(line(0, 640 + k * 34, W, 640 + k * 34, "#00000010", 2) for k in range(7))
    # dancing couples (small, distant, then nearer)
    cols = [("#8a2a3a", "#e8a8b8"), ("#2a4a7a", "#c8d8f0"), ("#1c4a3a", "#e8e0b0"), ("#6a2a5a", "#f0c8d8")]
    for i, (x, y, s) in enumerate([(330, 660, .62), (600, 650, .6), (1000, 660, .62), (1250, 650, .6), (470, 720, .84), (1130, 730, .86)]):
        c1, c2 = cols[i % 4]
        fl = 1 if i % 2 == 0 else -1
        b += man(x + 30 * fl, y, s, -fl, coat=c1, trousers="#d8d4c8", hair=["#3a2a20", "#c9a468", "#6a4a2a"][i % 3], moust="#3a2a20", arm=[(18, 60), (46, 100)], arm2=[(-10, 70), (-30, 90)]) + g(epaul(-262), x + 30 * fl, y, s, -fl)
        b += woman(x - 20 * fl, y, s, fl, dress=c2, hair=["#2a1c20", "#e2b45c", "#5a3a24"][i % 3], style="bun", wide=1.9, arm=[(14, 60), (36, 70)])
    b += glow(800, 600, 900, "#fff0c0", .14)
    # Hadji Murat and Loris-Melikov by the column, watching
    b += hadji_white(190, 800, 1.3, 1, arm=[(26, 60), (44, 100)], arm2=[(-8, 62), (4, 100)]) + g(path("M20 -134 L100 -146 L100 -128 L24 -118 Z", "#cfd4d8") + rect(0, -142, 28, 18, "#5a3a22", 4), 190, 800, 1.3, 1)
    b += poltoratsky(1380, 790, 1.12, -1, coat="#2a3a52", hair="#1c1410", moust="#1c1410", cap=False) + g(epaul(-262), 1380, 790, 1.12, -1)
    b += man(1490, 600, .7, -1, coat="#8a2a2a", trousers="#e8e4d8", hair="#3a2a20")
    return b


# ================================================================== CHAPTER XI
def tiflis_room(sit_whittle=True, close=False):
    b = rect(0, 0, W, 640, "#a89478") + "".join(rect(x, 0, 10, 640, "#00000012") for x in range(0, W, 130)) + rect(0, 560, W, 80, "#8a7860")
    b += vgrad(0, 640, W, H - 640, "#6a2a2a", "#2a1214") + "".join(rect(60 + k * 220, 670, 160, 200, ["#8a3a34", "#3a4a6a", "#8a6a34"][k % 3], 6, op(.5)) for k in range(7))
    b += window(1140, 90, 280, 340, ("#a8b4c8", "#e0d8cc"), rain=False, garden=False, curtain="#4a5a6a") + glow(1280, 260, 480, "#fff2d0", .35)
    b += carpet_wall(90, 110, 330, 240) + kinzhal_on_wall(500, 200) + rect(470, 250, 110, 8, "#5a3a22") + path("M520 330 L610 280 L620 290 L530 340 Z", "#3a2a22")
    # low divan along the wall, with Hadji
    b += rect(430, 620, 520, 90, "#7a3a2a", 8) + rect(440, 626, 500, 26, "#a8583c") + rect(430, 560, 40, 80, "#5a2a1c", 8) + rect(470, 700, 50, 40, "#2a1810") + rect(860, 700, 50, 40, "#2a1810")
    b += hadji(680, 726, 1.1, 1, burka=False, sit=True, arm=[(26, 70), (56, 34)], arm2=[(0, 66), (30, 70)]) 
    b += g(rect(70, -122, 10, 40, "#7a5a3a") , 680, 726, 1.1, 1) + line(780, 600, 836, 570, "#d8b878", 5)
    # Loris-Melikov at the table with his notebook
    b += rect(1010, 610, 240, 14, "#4a2e1c") + rect(1030, 624, 16, 110, "#3a2214") + rect(1214, 624, 16, 110, "#3a2214") + rect(1100, 596, 70, 14, "#f0ead8") + rect(1180, 586, 8, 24, "#2a2a30")
    b += rect(1300, 700, 150, 30, "#2a1c1a", 8) + rect(1420, 590, 40, 130, "#2a1c1a", 8)
    b += man(1360, 730, 1.0, -1, coat="#2a3a52", hair="#1c1410", moust="#1c1410", sit=True, arm=[(14, 70), (-34, 60)], arm2=[(-4, 60), (-40, 70)]) + g(epaul(-222), 1360, 730, 1.0, -1)
    return b


def tselmes_flashback():
    b = vgrad(0, 0, W, H, "#88aedc", "#e8e0c8", "#f2dcb0")
    b += mountains(540, ("#7a8aa8", "#617090", "#4a5876"), 6, True, 190)
    b += hill(560, "#8a8460", 3, 22) + aul(420, 700, .85, False, 3, 5)
    # Hunzakh: the khans' house on a rock on the right
    b += path("M1050 700 L1100 470 L1560 440 L1620 700 Z", "#7a6a58") + rect(1180, 340, 280, 130, "#d8ceb8") + rect(1150, 330, 340, 22, "#6a5a48") + "".join(rect(1210 + k * 64, 380, 26, 44, "#2a2018") for k in range(4)) + rect(1280, 250, 60, 90, "#cfc7b4") + path("M1270 250 L1310 200 L1350 250 Z", "#8a6a4a")
    b += ground(690, "#9a9468", "#5a5636") + tufts(5, 700, 820, 16, "#4a5a30")
    # a big boulder; the murids strike it with wooden swords, villagers watch
    b += path("M620 760 C600 650 700 600 800 610 C900 616 980 670 960 760 Z", "#8a8478") + path("M690 640 C740 620 820 624 880 640", "none", "#aaa49a", 8, op(.6))
    sticks = ""
    for x, fl, a in [(560, 1, 0), (1020, -1, 0)]:
        b += murid(x, 790, 1.2, fl, arm=[(26, 20), (52, -40)], hatcol="#e8e4d8") + g(line(52, -272, 106, -352, "#c8a468", 8), x, 790, 1.2, fl)
    b += murid(800, 700, .9, 1, arm=[(26, 20), (52, -40)], hatcol="#e8e4d8", beard=("#7a4a2a", 30)) + g(line(52, -272, 104, -348, "#c8a468", 8), 800, 700, .9, 1)
    b += old_mountaineer(260, 800, 1.0, 1) + mountain_woman(150, 790, .96, 1)
    b += boy(1370, 800, 1.0, -1) + boy(1470, 790, .9, -1, "#4a5a7a")
    b += "".join(circ(x, y, 3, "#f0e8d0", op(.8)) for x, y in [(700, 590), (860, 598), (940, 640)])
    return b


def hunzakh_flight():
    b = vgrad(0, 0, W, H, "#3a3a6a", "#b8707a", "#f0b878") + circ(1100, 470, 66, "#ffe0a0") + glow(1100, 470, 440, "#ffc880", .5)
    b += mountains(620, ("#7a6a8a", "#5a4e74", "#3e3658"), 8, True, 220)
    # the khans' town of Hunzakh on the far ridge
    b += path("M1000 600 L1060 540 L1540 520 L1600 620 Z", "#3a3250") + "".join(rect(1060 + k * 70, 480 - (k % 2) * 16, 54, 60 + (k % 2) * 16, "#4a4262") + rect(1076 + k * 70, 504 - (k % 2) * 16, 10, 14, "#ffc873") for k in range(7)) + rect(1380, 400, 24, 100, "#5a5272") + path("M1372 400 L1392 360 L1412 400 Z", "#6a6282")
    # the murid host with a green banner on the middle ridge
    b += path("M180 620 C400 590 700 640 980 600 L980 640 C700 700 400 650 180 680 Z", "#3a3250")
    for k in range(20):
        x = 250 + k * 34 + (k % 3) * 8
        y = 636 - (k % 4) * 6 + (k * 3) % 18
        b += rect(x, y - 44, 9, 34, "#1c1a2a") + circ(x + 4, y - 50, 6, "#1c1a2a") + line(x + 4, y - 56, x + 4, y - 30, "#1c1a2a", 2)
    b += line(330, 650, 330, 520, "#2a2030", 4) + path("M332 522 L420 534 L332 556 Z", "#3a8a4a")
    # the foreground cliff and a lone rider galloping away along the track
    b += path("M-40 900 L-40 780 C200 760 420 800 700 780 C1000 760 1250 800 1650 760 L1650 900 Z", "#2a2438") + path("M-40 780 C200 760 420 800 700 780 C1000 760 1250 800 1650 760", "none", "#8a6a6a", 6, op(.5))
    b += ell(500, 770, 160, 26, "#b89a88", op(.4)) + ell(380, 760, 120, 30, "#b89a88", op(.3))
    b += f'<g transform="rotate(-5 760 770)">' + rider(760, 770, 1.1, 1, hadji, "#3a2418", burka=True) + '</g>'
    b += ell(900, 770, 140, 20, "#b89a88", op(.35))
    return b


# ================================================================== extra figures for the PDF
def church_prosphora():
    b = rect(0, 0, W, 900, "#3a2a1e") + vgrad(0, 0, W, 560, "#2a1e16", "#4a3626") + vgrad(0, 640, W, 260, "#5a4632", "#2a2018")
    # the iconostasis
    b += rect(260, 90, 1080, 540, "#6a4a24") + "".join(rect(290 + k * 134, 130 + (k % 2) * 8, 110, 210, "#c79a4a", 6) + rect(300 + k * 134, 142 + (k % 2) * 8, 90, 186, ["#4a5a7a", "#7a3a34", "#3a5a4a", "#6a4a7a"][k % 4], 4) + circ(345 + k * 134, 210 + (k % 2) * 8, 22, "#e0b890") + rect(320 + k * 134, 236 + (k % 2) * 8, 50, 80, "#2a2030") for k in range(8))
    b += rect(560, 380, 480, 250, "#8a6a30") + rect(580, 396, 190, 220, "#2a1c14") + rect(830, 396, 190, 220, "#2a1c14") + path("M780 396 L800 380 L820 396 L820 620 L780 620 Z", "#b58a42")
    b += "".join(rect(x, 470, 8, 20, "#f4efe2") + path(f"M{x+4} 440 C{x+12} 456 {x+8} 468 {x+4} 470 C{x} 468 {x-4} 456 {x+4} 440 Z", "#ffd04a") + glow(x + 4, 450, 100, "#ffd89a", .5) for x in (300, 460, 1140, 1300))
    b += "".join(rect(x - 3, 520, 6, 120, "#c79a4a") for x in (300, 460, 1140, 1300))
    # the old woman gives bits of bread; two women and an old man take them
    b += baba(520, 800, 1.2, 1, dress="#5a4a58", kerchief="#e8e0d0", arm=[(20, 60), (70, 80)]) + g(rect(70, -178, 40, 26, "#e8dcc0", 4), 520, 800, 1.2, 1)
    b += baba(780, 790, 1.1, -1, dress="#4a5a7a", kerchief="#d8c8b0", arm=[(20, 60), (60, 70)]) + peasant(980, 790, 1.1, -1, beard=("#d8d4cc", 48), arm=[(20, 70), (40, 108)]) + baba(1160, 800, 1.0, -1, dress="#7a3a34", kerchief="#c8b8a0", arm=[(14, 70), (24, 100)])
    return b


def opera_stalls():
    b = vgrad(0, 0, W, 900, "#2a1420", "#3a1c28") + rect(0, 0, W, 900, "#00000030")
    # the stage with a red curtain
    b += rect(300, 170, 1000, 400, "#8a1e2a") + "".join(path(f"M{300+k*100} 170 Q{320+k*100} 380 {300+k*100} 570 L{340+k*100} 570 Q{360+k*100} 380 {340+k*100} 170 Z", "#6a1420") for k in range(10)) + rect(280, 150, 1040, 34, GOLD) + glow(800, 300, 600, "#ffd89a", .22)
    # boxes at the sides (gold balconies with ladies)
    for x in (0, 1400):
        b += rect(x, 120, 200, 600, "#4a2430") + "".join(rect(x + 20, 160 + k * 150, 160, 120, "#1a0c12") + rect(x + 10, 262 + k * 150, 180, 18, GOLD) + glow(x + 100, 200 + k * 150, 120, "#ffd89a", .35) for k in range(4))
    b += woman(1500, 420, .55, -1, dress="#a9c0dc", hair="#2a1c20") + man(1560, 420, .5, -1, coat="#1c1c22", hair="#e8e6e0", moust="#e8e6e0", wide=.82)
    b += line(800, 0, 800, 80, "#b58a42", 4) + path("M640 80 L960 80 L900 150 L700 150 Z", GOLD) + glow(800, 120, 400, "#fff0c0", .5)
    # the pit with the first row of stalls; Hadji in a white cherkeska with Loris-Melikov
    b += vgrad(0, 640, W, 260, "#4a2018", "#1a0c0c") + rect(0, 640, W, 14, GOLD)
    b += "".join(rect(x, 700, 130, 110, "#6a1a2a", 14) for x in range(80, 1500, 190))
    b += hadji_white(640, 800, 1.25, 1, sit=True, arm=[(24, 60), (50, 80)]) + g(rect(-70, -100, 0, 0, "#000"), 0, 0)
    b += poltoratsky(900, 800, 1.2, 1, coat="#2a3a52", hair="#1c1410", moust="#1c1410", sit=True, cap=False)
    b += man(300, 805, 1.0, 1, coat="#3a2a4a", hair="#2a1c14", sit=True, wide=1.05) + woman(1220, 805, 1.0, -1, dress="#7a2a4a", hair="#1a1214", sit=True, wide=1.0)
    return b


def hadji_ashamed():
    b = rect(0, 0, W, 640, "#a89478") + "".join(rect(x, 0, 10, 640, "#00000012") for x in range(0, W, 130)) + vgrad(0, 640, W, 260, "#5a2020", "#240e10")
    b += window(1180, 80, 260, 340, ("#a8b4c8", "#e0d8cc"), rain=False, garden=False, curtain="#4a5a6a") + glow(1300, 260, 520, "#fff2d0", .4)
    b += hadji(560, 1050, 2.3, 1, burka=False, arm=[(28, 66), (36, 126)], arm2=[(12, 60), (30, 100)], tilt=6)
    # flushed face, closed eye
    hx, hy = 560 + 6 * 2.3, 1050 + (-262 * .98 - 40) * 2.3
    b += ell(hx + 14, hy + 16, 52, 64, "#c8402e", op(.28)) + ell(hx + 14 + 26, hy + 8, 10, 4, "#4a3020")
    b += man(1180, 1040, 2.0, -1, coat="#2a3a52", hair="#1c1410", moust="#1c1410", arm=[(14, 70), (-10, 110)]) + g(epaul(-262), 1180, 1040, 2.0, -1)
    return b


# ================================================================== registry
FUNCS = {
    "301_threshing_dawn": threshing_floor,
    "302_old_woman_comes": old_woman_comes,
    "303_sledge_to_town": sledge_to_town,
    "304_tiflis_palace_dusk": tiflis_palace_dusk,
    "305_dinner_table": dinner_wide,
    "306_dinner_countess": dinner_close,
    "307_card_table": card_table,
    "308_reception_room": reception,
    "309_study_standing": study_standing,
    "310_study_seated": study_seated,
    "311_ball": ballroom,
    "312_loris_melikov_room": tiflis_room,
    "313_tselmes_childhood": tselmes_flashback,
    "314_hunzakh_flight": hunzakh_flight,
    "315_church_bread": church_prosphora,
    "316_opera_first_row": opera_stalls,
    "317_hadji_ashamed": hadji_ashamed,
}

SCENES = [
    ("VIII", 1, "301_threshing_dawn"), ("VIII", 14, "302_old_woman_comes"), ("VIII", 24, "303_sledge_to_town"),
    ("IX", 1, "304_tiflis_palace_dusk"), ("IX", 6, "305_dinner_table"), ("IX", 16, "306_dinner_countess"), ("IX", 33, "307_card_table"),
    ("X", 1, "308_reception_room"), ("X", 7, "309_study_standing"), ("X", 14, "310_study_seated"), ("X", 27, "311_ball"),
    ("XI", 1, "312_loris_melikov_room"), ("XI", 13, "313_tselmes_childhood"), ("XI", 20, "314_hunzakh_flight"),
]

ALT = {
    "301_threshing_dawn": "Before dawn on a snowy threshing floor, an old peasant and two women swing flails over rows of oat sheaves while the moon sets behind the village huts.",
    "302_old_woman_comes": "Winter morning in a Russian village: men and women pile up threshed grain while an old woman in new bast shoes walks toward them along a trodden path in the snow.",
    "303_sledge_to_town": "An old peasant in a sheepskin coat drives a sledge along a snowy road toward a town with a church, while his grandson follows on a second sledge.",
    "304_tiflis_palace_dusk": "At dusk a courier's troika, trailing dust, arrives at the lit palace of the viceroy in Tiflis while sentries stand before the colonnaded entrance.",
    "305_dinner_table": "A long candlelit dinner table in the viceroy's palace: ladies and officers sit around Vorontsov while a red-haired general tells a story and the old prince grows quiet.",
    "306_dinner_countess": "Close view of the dinner: a grey-haired countess raises her hand in horror, Vorontsov smiles politely, and a Georgian prince in a plum coat speaks warmly.",
    "307_card_table": "Late evening around a green card table lit by a lamp: white-haired Vorontsov takes snuff while players look on and a footman waits in the doorway with a letter.",
    "308_reception_room": "In a crowded reception hall of officers, petitioners and a widow in black, Hadji Murat in a white cherkeska and turban limps forward, one hand on his dagger.",
    "309_study_standing": "In a bright study with green blinds, Hadji Murat stands with his hands pressed to his chest before the white-haired Vorontsov at a big table with maps; an interpreter waits between them.",
    "310_study_seated": "Hadji Murat sits on a low divan and speaks earnestly to Vorontsov in his armchair, while the interpreter stands between them before a window and a wall map.",
    "311_ball": "A brilliant ballroom with chandeliers and waltzing couples; Hadji Murat in his white cherkeska stands calmly aside and watches, with a young adjutant near him.",
    "312_loris_melikov_room": "In Hadji Murat's rented room in Tiflis he sits on a low divan, whittling a stick, while Loris-Melikov at a small table is ready to write his story in a notebook.",
    "313_tselmes_childhood": "A memory of the mountain village of Tselmes: murids strike a boulder with wooden swords, old villagers and boys watch, and the khans' house stands on a rock behind.",
    "314_hunzakh_flight": "At sunset a lone rider in a black burka gallops away along a cliff track, while a host of murids with a green banner gathers on the ridge before the khans' town.",
    "315_church_bread": "In a village church an old woman hands out small pieces of blessed bread in memory of her dead son, to neighbours standing before the golden icon screen.",
    "316_opera_first_row": "In the front row of a theatre, Hadji Murat in a white cherkeska and turban sits calmly beside an adjutant, with the red stage curtain and gilded boxes behind.",
    "317_hadji_ashamed": "Close view of Hadji Murat, his face flushed and eyes lowered in shame as he tells his story, while Loris-Melikov listens attentively.",
}

PART_ART = {"VIII": "301_threshing_dawn", "IX": "305_dinner_table", "X": "309_study_standing", "XI": "313_tselmes_childhood"}

FIGS = [
    ("315_church_bread", "The old mother gives out blessed bread in memory of her son.", "Старуха раздает просвирки на помин души сына."),
    ("316_opera_first_row", "Hadji Murat in the first row at the Italian opera.", "Хаджи-Мурат в первом ряду на итальянской опере."),
    ("317_hadji_ashamed", "\"Fear came over me, and I ran.\"", "«На меня нашел страх, и я убежал.»"),
]

FX = {"305_dinner_table": "flicker", "306_dinner_countess": "flicker", "307_card_table": "flicker", "315_church_bread": "flicker", "311_ball": "flicker"}

FOCUS = {
    "301_threshing_dawn": [[0.4, 0.78], [0.2, 0.55], [0.8, 0.8]],
    "309_study_standing": [[0.27, 0.7], [0.74, 0.7], [0.5, 0.65]],
}

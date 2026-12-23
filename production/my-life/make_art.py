#!/usr/bin/env python3
"""Illustrations of «My Life»: art/<name>.svg (1600x900), one for each of the 20 chapters, and the covers art/cover.svg, art/cover_ru.svg (3000x3000).
Flat-colour figures after artlib.py (the house style of the other books). The people look the same everywhere: Misail (Little Profit), a lean young workman, brown hair,
a grey blouse and a rope belt; Masha (Maria Viktorovna), dark-haired, in a fine dress; Cleopatra, his sister, fair, in a plain dress; their father, the architect, tall, grey, in a long
dark coat with a top hat and umbrella; Dr Blagovo in a white summer tunic; Radish, a pale thin painter in a brown overcoat; the engineer Dolzhikov, stout and bearded. Run in this folder."""
import os, math
import artlib
from artlib import *


def misail(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#6d7078")
    return man(x, y, s, flip, hair="#4a3424", style="short", tall=1.0, wide=.9, **k)

def masha(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#7a3c52"); k.setdefault("hair", "#2a1c1c"); k.setdefault("style", "bun")
    return woman(x, y, s, flip, **k)

def sister(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#7d8a7a")
    return woman(x, y, s * .96, flip, hair="#cdb27a", style="long", **k)

def father(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#222028")
    return man(x, y, s, flip, hair="#b8b8b2", style="bald", beard=None, tall=1.08, wide=.95, **k)

def blagovo(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#e4e0d2")
    return man(x, y, s, flip, hair="#3a2a20", style="short", moust="#3a2a20", **k)

def radish(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#6a4a30")
    return man(x, y, s, flip, hair="#7a6a5a", style="bald", tall=1.05, wide=.78, **k)

def engineer(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3a3a48")
    return man(x, y, s, flip, hair="#6a5a4a", style="short", beard=("#6a5a4a", 64), wide=1.45, chain=True, **k)

def butcher(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#7a2a2a")
    return man(x, y, s, flip, hair="#a85a2a", style="short", moust="#a85a2a", wide=1.6, apron=True, **k)

def peasant(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#8a7a5a")
    return man(x, y, s, flip, hair="#5a4030", style="short", beard=("#5a4030", 52), **k)

def lady(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#4a4a5a")
    return woman(x, y, s, flip, hair="#8a8a88", style="bun", wide=.95, **k)

def ladder(x, y, h, s=1.0):
    return g(line(0, 0, 30, -h, "#6a4a2c", 12) + line(60, 0, 84, -h, "#6a4a2c", 12) + "".join(line(8 + k * 3, -k * h / 9, 66 + k * 3, -k * h / 9 - 2, "#6a4a2c", 8) for k in range(1, 9)), x, y, s)

def bedc(x, y, s=1.0, flip=1, quilt="#6a6a7a", sheet="#cfc9bc"):
    b = rect(-160, -110, 320, 24, "#2a2a30") + rect(-170, -170, 10, 170, "#2a2a30") + rect(160, -150, 10, 150, "#2a2a30") + rect(-150, -130, 300, 40, sheet, 10)
    b += path("M-40 -138 C0 -158 120 -158 150 -134 L150 -92 L-40 -92 Z", quilt) + ell(-110, -142, 42, 16, "#efe9dc")
    return g(b, x, y, s, flip)


def street(night=True):
    b = vgrad(0, 0, W, 560, "#161a30", "#3a3450") if night else vgrad(0, 0, W, 560, "#8aa0b8", "#e0d8c4")
    for i, (x, w, h, c) in enumerate(((0, 330, 520, "#2c2a36"), (330, 260, 420, "#3a3040"), (590, 350, 500, "#2a2e3a"), (940, 300, 440, "#3a3438"), (1240, 400, 540, "#2c2a36"))):
        b += rect(x, 560 - h, w, h, c)
        for j in range(int(h // 100)):
            for k in range(int(w // 90)):
                b += rect(x + 24 + k * 90, 560 - h + 30 + j * 100, 40, 56, "#ffc873" if night and (i + j + k) % 3 == 0 else "#14141c")
    b += rect(0, 560, W, 340, "#26222a") + path("M0 700 L1600 700", "none", "#00000040", 4)
    return b

def lamppost(x, y, s=1.0):
    return glow(x, y - 300 * s, 260 * s, "#ffc873", .55) + g(rect(-6, -300, 12, 300, "#1c1820") + rect(-24, -340, 48, 44, "#ffd890", 4) + path("M-30 -340 L30 -340 L0 -366 Z", "#1c1820"), x, y, s)

def sky_day(c=("#9bb8d0", "#e8e0c8")): return vgrad(0, 0, W, 620, *c)

def cloud(x, y, s=1.0, col="#f0ece0"):
    return g(ell(0, 0, 90, 30, col) + ell(-50, 8, 60, 24, col) + ell(56, 10, 66, 22, col), x, y, s, 1, op(.9))

def field(y, c1="#8a9a54", c2="#6a7e44"):
    return vgrad(0, y, W, H - y, c1, c2) + tufts(5, y + 20, H, 70, "#5a6e3a")


# ---------------------------------------------------------------- the 20 chapters
def c01_father():
    b = rect(0, 0, W, H, "#3a2c30") + wall("#6a5a46", "#5e4e3c", "#3a2418", 650)
    b += window(1100, 120, 300, 380, ("#7d8794", "#a9b0b8"), rain=True, seed=7, curtain="#4a2a2e", garden=False)
    b += frame(160, 150, 240, 300) + rug(760, 810, 560, "#5a2428")
    b += father(560, 820, 2.05, 1, arm=[(34, 60), (50, 20)], arm2=[(-14, 50), (-20, 90)], tilt=-4)
    b += g(path("M0 0 L0 -250", "none", "#2a2420", 8) + path("M-70 -250 C-70 -330 70 -330 70 -250 Z", "#2a2e3a") + path("M0 0 q18 12 8 26", "none", "#2a2420", 8), 700, 570, 1.2)
    b += misail(1000, 840, 1.9, -1, arm=[(-10, 70), (-24, 110)], tilt=6)
    b += lamp(330, 640, 1.2, "#6a2a2a") + glow(330, 520, 520, "#ffc873", .25)
    return b

def c02_rehearsal():
    b = rect(0, 0, W, H, "#1c1620") + vgrad(0, 0, W, 640, "#2a2230", "#4a3a40")
    b += rect(260, 120, 1080, 540, "#d8cfae") + path("M300 560 C500 360 700 480 900 380 C1100 300 1200 440 1300 400 L1300 640 L300 640 Z", "#6a8a54") + path("M300 200 C480 160 600 240 780 190", "none", "#a8b8c0", 30, op(.7))
    b += circ(1140, 230, 50, "#f0d890") + rect(240, 100, 40, 580, "#4a2430") + rect(1320, 100, 40, 580, "#4a2430") + rect(240, 80, 1120, 50, "#6a2a38")
    b += rect(0, 650, W, 250, "#4a3020") + ladder(1100, 660, 380, 1.0)
    b += radish(1080, 380, 1.15, -1, arm=[(30, 40), (60, 10)], arm2=[(10, 40), (20, 0)]) if False else ""
    b += radish(420, 850, 1.9, 1, arm=[(40, 60), (90, 40)], tilt=3) + misail(860, 850, 1.9, 1, arm=[(30, 60), (80, 20)])
    b += g(rect(0, 0, 120, 140, "#a8a8a0", 4) + circ(60, 40, 30, "#c8b890"), 1300, 790, 1.0)
    b += lamp(1450, 700, 1.2, "#c8603c") + glow(800, 400, 700, "#ffd890", .18)
    return b

def c03_railway():
    b = sky_day(("#a8b0b8", "#e6dcc8")) + cloud(300, 150, 1.4) + cloud(1200, 110, 1.2) + hill(520, "#8a9a64", 2) + field(560, "#7a8a54", "#58683c")
    b += path("M0 600 L1600 540 L1600 700 L0 780 Z", "#5a4a3a") + path("M0 640 L1600 580", "none", "#2a2420", 10) + path("M0 720 L1600 650", "none", "#2a2420", 10)
    b += "".join(line(x, 640 - x * .04 + 30, x + 40, 700 - x * .04 + 40, "#3a2a1c", 10) for x in range(0, 1600, 70))
    b += house(1250, 560, .7, "#d8cdb0", "#6a3a32")
    b += g(peasant(0, 0, 1, 1, coat="#6a5a4a", arm=[(30, 40), (60, 70)]), 300, 860, 1.7) + g(peasant(0, 0, 1, -1, coat="#8a5a4a"), 520, 880, 1.75) + g(peasant(0, 0, 1, 1, coat="#5a6a5a", arm=[(20, 60), (50, 100)]), 760, 870, 1.7)
    b += misail(1060, 870, 1.8, -1, arm=[(-10, 60), (-30, 90)]) + man(1250, 870, 1.8, -1, coat="#4a4a3a", hair="#6a4a30", style="short", wide=1.0)
    return b

def c04_dolzhikov():
    b = sky_day(("#c8b898", "#f0e4c8")) + cloud(1200, 130, 1.3, "#fff4e0") + hill(560, "#9aa064", 3) + field(600, "#a8a468", "#8a8a50")
    b += house(1150, 620, .9, "#d0c0a0", "#8a4a3a") + rect(0, 700, W, 40, "#b8a888", e=op(.5))
    b += g(rect(-80, -60, 160, 60, "#3a2a24", 8) + circ(-50, 0, 36, "#2a2018") + circ(50, 0, 36, "#2a2018") + rect(-70, -120, 140, 60, "#4a3a30", 8), 420, 780, 1.5) + horse(150, 800, 1.0, -1, "#4a3020")
    b += engineer(700, 860, 1.95, 1, arm=[(30, 60), (70, 70)]) + radish(900, 860, 1.9, -1) + misail(1030, 870, 1.85, -1)
    return b

def c05_little_profit():
    b = sky_day(("#a8c0d0", "#ece4d0")) + cloud(500, 140, 1.2) + rect(0, 560, W, 340, "#8a7e68")
    b += rect(980, 90, 480, 650, "#e8e0cc") + path("M980 90 L1220 -60 L1460 90 Z", "#3a6a4a") + rect(1180, 260, 80, 160, "#7a9ab8") + path("M1180 260 Q1220 200 1260 260 Z", "#7a9ab8") + circ(1220, -60, 24, GOLD)
    b += ladder(1090, 740, 640, 1.0) + misail(1130, 340, 1.0, 1, arm=[(30, 40), (60, 0)]) if False else ""
    b += g(ladder(0, 0, 560), 1000, 740, 1.0) + g(misail(0, 0, 1, 1, arm=[(40, 20), (84, -50)], coat="#6d7078"), 1090, 430, .9)
    b += "".join(g(man(0, 0, 1, 1, coat=c, hair="#6a4a30", style="short") if i % 2 else child(0, 0, 1.9, 1, "#8a4a4a"), x, 880, 1.45) for i, (x, c) in enumerate(((180, "#4a5a6a"), (360, "#6a4a4a"), (540, "#4a6a4a"), (730, "#5a5a4a"))))
    b += "".join(g(path("M0 0 l60 -40", "none", "#c8c0b0", 5), x, 700, 1) for x in (260, 450))
    return b

def c06_blagovo_visit():
    b = wall("#6a6a58", "#5e5e4c", "#3a2a1c", 640) + window(1080, 130, 320, 380, ("#8a98a8", "#c0c8cc"), rain=True, seed=12, curtain=None, garden=True)
    b += g(rect(-160, -70, 320, 40, "#4a3a2c", 6) + rect(-150, -100, 300, 40, "#cfc7b4", 10) + rect(-150, -30, 14, 30, "#2a1c14") + rect(136, -30, 14, 30, "#2a1c14"), 420, 800, 1.7)
    b += blagovo(800, 840, 2.0, -1, sit=True, seat="#4a3020", arm=[(30, 50), (60, 70)]) if False else ""
    b += blagovo(620, 870, 2.0, 1, sit=True, seat="#5a3a24", arm=[(30, 60), (80, 50)], tilt=-3) + misail(1180, 880, 2.0, -1, arm=[(-20, 70), (-50, 80)], tilt=4)
    b += table(930, 700, 240, 130, "#cfc2a0") + cup(900, 696, 1.3) + cup(980, 696, 1.3) + lamp(1280, 680, 1.0, "#9a5a3a")
    return b

def c07_cemetery_church():
    b = rect(0, 0, W, H, "#1c1814") + vgrad(0, 0, W, 700, "#2a241c", "#4a3c2c")
    b += rect(520, 110, 560, 640, "#8a6a30", 8) + rect(550, 140, 500, 580, "#c8a048") + "".join(rect(570 + c * 120, 160 + r * 190, 100, 160, "#3a2a1c") + circ(620 + c * 120, 220 + r * 190, 26, "#d8b878") for r in range(3) for c in range(4))
    b += glow(800, 420, 640, "#ffd070", .35) + rect(0, 750, W, 150, "#2a2018")
    b += g(ladder(0, 0, 460), 380, 760, 1.0) + g(radish(0, 0, 1, 1, arm=[(40, 20), (80, -40)]), 700, 840, 1.9) + g(misail(0, 0, 1, -1, arm=[(-30, 20), (-70, -30)], coat="#6d7078"), 1130, 850, 1.9)
    b += candle(1380, 740, 1.4) + candle(240, 740, 1.2) + g(path("M0 0 L0 -140 M-40 -100 L40 -100", "none", "#b88a3a", 8), 1450, 840, 1.0)
    return b

def c08_slaughterhouse():
    b = vgrad(0, 0, W, 700, "#2a3048", "#8a8298") + "".join(circ(x, y, 3, "#e8e8f0", op(".6")) for x, y in ((120, 80), (400, 120), (900, 60), (1300, 100))) + rect(0, 640, W, 260, "#c8c8d0") + rect(0, 760, W, 140, "#a8a8b4")
    b += rect(960, 260, 560, 400, "#6a4a36") + path("M940 270 L1240 150 L1540 270 Z", "#4a3426") + rect(1180, 420, 120, 240, "#2a1c14") + glow(1240, 540, 260, "#ffb060", .4)
    b += g(rect(-120, -70, 240, 70, "#5a3a24", 6) + rect(-100, -150, 200, 80, "#c8b098", 4) + circ(-70, 0, 26, "#2a1c14") + circ(70, 0, 26, "#2a1c14") + path("M120 -40 L260 -80", "none", "#4a3020", 8), 400, 820, 1.6)
    b += butcher(760, 860, 2.0, 1, arm=[(30, 40), (60, -10)]) + misail(1000, 860, 1.9, -1, coat="#5a4a3a", arm=[(-10, 70), (-20, 100)]) + g(path("M0 0 L8 -150", "none", "#6a4a2c", 10) + path("M-10 -150 L50 -170 L40 -110 Z", "#c0c4cc"), 860, 740, 1.2)
    b += lamppost(210, 790, 1.2)
    return b

def c09_green_parrot():
    b = wall("#4a6a58", "#40604e", "#3a2418", 650) + window(1050, 100, 340, 420, ("#9ab4c8", "#d8e0d0"), rain=False, seed=4, curtain="#7a3c52", garden=True)
    b += rect(150, 160, 400, 420, "#3a281c") + "".join(rect(170 + (k % 5) * 76, 180 + (k // 5) * 100, 60, 82, ["#8a3a3a", "#3a5a8a", "#6a6a3a", "#7a5a3a", "#4a4a5a"][k % 5]) for k in range(20))
    b += masha(560, 860, 2.0, 1, arm=[(30, 60), (70, 30)]) + misail(1000, 880, 2.0, -1, arm=[(-20, 70), (-40, 100)])
    b += g(ell(0, 0, 30, 16, "#3a9a4a") + circ(30, -10, 16, "#4ab05a") + path("M44 -10 l18 6 l-16 6 Z", "#e8a040") + path("M-30 0 L-110 30 L-40 14 Z", "#2a7a3a") + circ(36, -14, 3, INK) + path("M-6 12 L-6 40 M10 12 L10 40", "none", "#8a6a30", 5), 780, 640, 1.8)
    b += path("M600 660 L1000 660", "none", "#7a5a30", 10) + lamp(430, 700, 1.0, "#c0603c")
    return b

def c10_mill():
    b = sky_day(("#a8c8e0", "#f2ecd8")) + cloud(300, 160, 1.4) + cloud(1100, 100, 1.1) + hill(500, "#9ab26a", 6) + field(560, "#8ab05a", "#5e8a40") + tree(120, 600, 420, seed=3) + tree(1500, 620, 380, seed=9)
    b += vgrad(0, 640, W, 260, "#5a88a8", "#2e5a7a") + "".join(path(f"M{x} {y} q30 -10 60 0 t60 0", "none", "#e8f4fa", 3, op(".6")) for x, y in ((100, 700), (400, 760), (760, 720), (1100, 800), (1350, 740)))
    b += rect(560, 300, 440, 350, "#a88a60") + path("M530 310 L780 190 L1030 310 Z", "#6a3a2a") + rect(740, 400, 80, 120, "#3a281c") + g(circ(0, 0, 150, "#5a3a24") + circ(0, 0, 118, "#a88a60") + "".join(line(0, 0, 150 * math.cos(k * .785), 150 * math.sin(k * .785), "#5a3a24", 14) for k in range(8)) + circ(0, 0, 22, "#2a1c14"), 600, 600, 1.0)
    b += masha(1250, 830, 1.9, -1, dress="#e8e0d0", arm=[(-30, 50), (-50, 20)]) + misail(1390, 840, 1.9, -1, arm=[(-10, 70), (-20, 100)])
    return b

def c11_estate_rain():
    b = vgrad(0, 0, W, 620, "#58606c", "#8a929c") + hill(580, "#5a6a54", 8) + rect(0, 600, W, 300, "#4a4838") + house(800, 660, 1.5, "#bdb09a", "#4a5a52")
    b += tree(160, 700, 520, seed=2) + tree(1480, 700, 480, seed=5) + rain(33, 240, .55)
    b += engineer(480, 880, 2.0, 1, arm=[(30, 60), (70, 40)]) + man(1010, 890, 1.85, -1, coat="#6a5a4a", hair="#3a2a20", style="short", arm=[(-10, 70), (-20, 100)]) + rain(34, 90, .55)
    return b

def c12_peasants():
    b = vgrad(0, 0, W, 520, "#a8a098", "#d8c8a8") + rect(0, 520, W, 380, "#7a6a4a") + rect(0, 560, W, 8, "#00000030") + g(house(0, 0, 1, "#a88a60", "#6a4a38"), 1250, 560, 1.4)
    b += g(rect(-170, -90, 340, 50, "#6a4a2c", 5) + rect(-150, -40, 20, 40, "#3a281c") + rect(120, -40, 20, 40, "#3a281c") + circ(-120, 0, 48, "#4a3220") + circ(120, 0, 48, "#4a3220") + rect(-150, -170, 300, 80, "#a07a48"), 340, 790, 1.4)
    b += "".join(g(peasant(0, 0, 1, 1 if i % 2 else -1, coat=c, arm=[(30, 40), (70, -20)] if i % 3 == 0 else None), x, 880 - (i % 2) * 20, 1.7 + (i % 2) * .1) for i, (x, c) in enumerate(((620, "#8a6a4a"), (780, "#5a6a7a"), (930, "#7a4a3a"), (1080, "#6a7a5a"))))
    b += masha(1420, 880, 1.8, -1, dress="#7a3c52", arm=[(-20, 50), (-40, 20)])
    return b

def c13_mill_talk():
    b = vgrad(0, 0, W, 520, "#8aa8c0", "#e8d0a0") + circ(1200, 440, 96, "#ffd890") + glow(1200, 440, 480, "#ffd890", .4) + hill(560, "#6a8a5a", 4) + field(600, "#7a9a50", "#4a7038")
    b += vgrad(0, 700, W, 200, "#5a88a8", "#2e5a7a") + path("M0 700 C400 680 1000 720 1600 690", "none", "#e8f4fa", 4, op(".5"))
    b += g(peasant(0, 0, 1, 1, coat="#7a6a5a", sit=True, seat=None, arm=[(30, 50), (50, 90)], tilt=-8), 520, 800, 1.9)
    b += g(g(ell(0, 0, 54, 20, "#8a6a4a") + circ(46, -16, 18, "#8a6a4a") + path("M40 -30 l8 -22 l8 24 Z", "#6a4a30") + line(-40, 4, -52, 40, "#6a4a30", 8) + line(30, 6, 36, 40, "#6a4a30", 8), 0, 0, 1), 760, 850, 1.3)
    b += masha(1020, 870, 2.0, 1, dress="#e0d4c0", arm=[(20, 60), (40, 100)]) + misail(1180, 880, 1.9, -1, arm=[(-10, 70), (-20, 100)])
    return b

def c14_rendezvous():
    b = vgrad(0, 0, W, 700, "#3a3a5a", "#d8a878") + circ(300, 540, 70, "#f0d090") + glow(300, 540, 380, "#f0c880", .4) + hill(620, "#3a5040", 11) + field(700, "#4a6040", "#2a4030")
    b += "".join(tree(x, 820, 520, trunk="#3a281e", leaf=("#5a7a48", "#6a8a56", "#fff0f0", "#f0d8d8"), seed=s) for x, s in ((340, 3), (1250, 5), (1500, 8)))
    b += sister(780, 880, 2.0, 1, dress="#9aa088", arm=[(30, 50), (50, 20)]) + blagovo(1000, 890, 2.1, -1, arm=[(-30, 60), (-50, 90)])
    b += g(misail(0, 0, 1, 1, coat="#4a4c58"), 130, 890, 1.5)
    return b

def c15_school():
    b = sky_day(("#78a8d8", "#f2ecd8")) + cloud(300, 150, 1.3) + cloud(1200, 120, 1.0) + hill(500, "#9ab26a", 7) + field(580, "#88a850", "#5a8a3a")
    b += rect(520, 330, 560, 330, "#e0d8c0") + path("M490 340 L800 190 L1110 340 Z", "#3f9a5a") + "".join(rect(560 + k * 130, 400, 80, 110, "#7aa0c0") + line(600 + k * 130, 400, 600 + k * 130, 510, "#e0d8c0", 4) for k in range(4)) + rect(770, 540, 60, 120, "#5a3a24")
    b += g(rect(-34, -90, 68, 90, "#c8a048", 4) + circ(0, -48, 18, "#d8b890"), 1250, 720, 1.2) + g(path("M0 0 L0 -300", "none", "#6a4a2c", 8) + path("M0 -300 L110 -280 L0 -250 Z", "#c0302c"), 360, 700, 1.0)
    b += "".join(g(child(0, 0, 1.9, 1, c, "#c8a060"), x, 880, 1.15) for x, c in ((140, "#b04a4a"), (240, "#4a7ab0"), (1000, "#b0903a"), (1100, "#4ab07a")))
    b += masha(760, 885, 1.9, 1, dress="#e8d8c8") + misail(930, 890, 1.9, -1, arm=[(-20, 70), (-40, 40)]) + peasant(1380, 890, 1.8, -1, coat="#6a5a4a") + peasant(1500, 890, 1.8, -1, coat="#5a6a5a")
    return b

def c16_night_cry():
    b = rect(0, 0, W, H, "#0a0c18") + vgrad(0, 0, W, 520, "#0a1020", "#26304a") + circ(1180, 180, 56, "#e8e4d0") + glow(1180, 180, 340, "#e8e4d0", .25)
    b += path("M0 680 L1600 640 L1600 900 L0 900 Z", "#1a1a22") + g(house(0, 0, 1, "#3a3a46", "#22222c"), 520, 700, 2.1) + rect(740, 470, 70, 90, "#ffc873") + glow(775, 515, 220, "#ffc873", .5)
    b += "".join(path(f"M{x} 640 C{x+10} 520 {x-20} 420 {x+6} 320", "none", "#0e1018", 12) for x in (140, 1260, 1420)) + rain(21, 160, .4, "#aab8d0")
    b += masha(1000, 890, 2.0, -1, dress="#d8d0e0", hair="#2a1c1c", style="long", arm=[(-30, 50), (-50, 10)]) + misail(1260, 890, 1.9, -1, coat="#5a5c68", arm=[(-20, 70), (-30, 20)]) + candle(1100, 700, 1.4)
    return b

def c17_stage():
    b = rect(0, 0, W, H, "#1a1218") + vgrad(0, 0, W, 600, "#3a1c28", "#6a3040") + path("M0 0 L240 0 C200 300 160 500 220 640 L0 640 Z", "#7a2c3a") + path("M1600 0 L1360 0 C1400 300 1440 500 1380 640 L1600 640 Z", "#7a2c3a")
    b += rect(0, 640, W, 260, "#5a3a24") + rect(300, 160, 1000, 440, "#d8d0b0") + path("M300 450 C500 380 700 460 900 400 C1100 350 1200 440 1300 410 L1300 600 L300 600 Z", "#6a8a56") + rect(300, 160, 1000, 440, "none", 0, 'stroke="#c79a4a" stroke-width="12"')
    b += sister(620, 860, 2.2, 1, dress="#c8a04a", arm=[(30, 50), (50, 20)]) + lady(1050, 860, 2.0, -1, arm=[(-20, 60), (-30, 20)]) + lady(1230, 860, 1.9, -1, dress="#5a4a5a") + lady(1390, 860, 1.9, -1, dress="#4a5a5a")
    b += "".join(line(x, 920, x, 880, GOLD, 5) for x in range(60, 1540, 120)) + "".join(glow(x, 900, 90, "#ffd890", .5) for x in (100, 700, 1500))
    return b

def c18_flight():
    b = street(True) + lamppost(300, 740, 1.5) + lamppost(1300, 740, 1.4) + rain(51, 120, .4)
    b += sister(820, 890, 2.2, 1, dress="#6a7a6a", arm=[(20, 60), (40, 100)], tilt=6) + misail(980, 900, 2.1, 1, coat="#5a5c68", arm=[(-30, 70), (-10, 30)], arm2=[(30, 70), (20, 20)], tilt=-3)
    b += path("M860 540 C900 640 940 700 1100 760 L900 850 C860 780 800 700 860 540 Z", "#5a5c68", e=op(.9))
    return b

def c19_letter():
    b = wall("#58584a", "#4e4e40", "#2e2018", 650) + window(1180, 120, 260, 340, ("#26304a", "#3a4a68"), rain=False, seed=19, curtain=None, garden=False) + lamp(1000, 650, 1.4, "#c8603c") + glow(800, 520, 800, "#ffc873", .2)
    b += g(bedc(0, 0, 1.0, 1, "#5a4a3a", "#c8c0b0"), 420, 830, 1.6) + g(radish(0, 0, 1, 1, sit=True, seat=None, arm=[(30, 60), (60, 100)], coat="#c8c0b0", tilt=-10), 330, 700, 1.0) if False else ""
    b += g(bedc(0, 0, 1.0, 1, "#5a4a3a", "#c8c0b0"), 400, 830, 1.7) + g(ell(0, 0, 40, 28, "#e4b89a") + ell(0, -4, 44, 20, "#a8a8a0"), 280, 640, 1.2)
    b += sister(820, 880, 2.0, 1, sit=True, seat="#4a3020", arm=[(40, 50), (90, 40)]) + misail(1180, 890, 1.9, -1, arm=[(-30, 60), (-60, 50)])
    b += g(rect(0, 0, 110, 80, "#f0ead8", 3) + "".join(line(14, 18 + k * 14, 96, 18 + k * 14, "#8a7a6a", 2) for k in range(4)), 930, 690, 1.3, 1, 'transform-origin="center"')
    return b

def c20_ring():
    b = sky_day(("#8ab0d0", "#f4ecd0")) + cloud(300, 130, 1.3) + cloud(1220, 100, 1.1) + hill(520, "#a0b46a", 3) + field(570, "#a8b868", "#7a9a4c")
    b += "".join(g(rect(-16, -150, 32, 150, "#a8a498", 3) + rect(-34, -110, 68, 18, "#a8a498", 3) + rect(-6, -192, 12, 42, "#a8a498", 2), x, y, s) for x, y, s in ((200, 650, 1.1), (360, 700, 1.3), (1400, 660, 1.1), (1250, 720, 1.4)))
    b += tree(120, 700, 520, seed=1) + tree(1500, 700, 500, seed=5)
    b += path("M600 900 C700 760 760 700 800 640 C830 600 900 580 960 560", "none", "#d8c8a0", 80, op(".5"))
    b += g(woman(0, 0, 1, 1, dress="#5a6a8a", hair="#5a3a28", style="bun", arm=[(20, 60), (60, 90)]), 700, 880, 2.1) + misail(900, 890, 2.0, 1, arm=[(30, 60), (60, 90)]) + g(child(0, 0, 1.9, -1, "#c85a5a", "#d8b878"), 1100, 890, 1.5)
    return b


NAMES = {"01_dismissed": c01_father, "02_rehearsal": c02_rehearsal, "03_railway": c03_railway, "04_the_engineer": c04_dolzhikov, "05_little_profit": c05_little_profit,
         "06_doctor_blagovo": c06_blagovo_visit, "07_cemetery_church": c07_cemetery_church, "08_slaughterhouse": c08_slaughterhouse, "09_green_parrot": c09_green_parrot,
         "10_the_mill": c10_mill, "11_rain_at_the_estate": c11_estate_rain, "12_peasants_and_carts": c12_peasants, "13_by_the_mill": c13_mill_talk, "14_under_the_apple_trees": c14_rendezvous,
         "15_the_school": c15_school, "16_night_cry": c16_night_cry, "17_cleopatra_on_stage": c17_stage, "18_the_flight": c18_flight, "19_the_letter": c19_letter, "20_nothing_passes": c20_ring}


def cover(lang="en"):
    S = 3000
    b = f'<rect width="{S}" height="{S}" fill="#1a1c2c"/>' + vgrad(0, 0, S, 2300, "#1a2038", "#4a4a6a", "#d8a878")
    r = R(8)
    b += "".join(circ(r.uniform(0, S), r.uniform(0, 900), r.uniform(2, 5), "#f4e8d8", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(70)) + circ(2300, 1380, 170, "#f6dca0") + glow(2300, 1380, 700, "#f6dca0", .35)
    b += path("M0 1850 C500 1750 1100 1840 1600 1780 C2100 1720 2600 1800 3000 1760 L3000 3000 L0 3000 Z", "#3a4a3a") + path("M0 2150 C600 2060 1300 2140 1900 2080 C2400 2030 2700 2090 3000 2060 L3000 3000 L0 3000 Z", "#2a3a2c")
    b += path("M1100 3000 C1250 2700 1420 2480 1560 2330 C1640 2250 1760 2210 1900 2190", "none", "#c8b088", 140, op(".6"))
    b += artlib.g(house(0, 0, 1, "#d8cdb0", "#6a3a32"), 700, 2250, 3.4)
    b += artlib.g(misail(0, 0, 1, 1, coat="#6d7078", arm=[(34, 60), (70, 50)]), 1500, 2760, 4.0) + artlib.g(masha(0, 0, 1, -1, dress="#8a3c58", arm=[(-30, 60), (-50, 30)]), 1900, 2780, 4.0)
    if lang == "ru":
        a, t, sub = "АНТОН ЧЕХОВ", [("Моя жизнь", 380)], ["РАССКАЗ ПРОВИНЦИАЛА · 1896"]
    else:
        a, t, sub = "ANTON CHEKHOV", [("My Life", 400)], ["THE STORY OF A PROVINCIAL · 1896"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="230" font-size="100" letter-spacing="24" fill="{GOLD}">{a}</text>'
    y = 560
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y + 110 + k * 110}" font-size="70" letter-spacing="10" fill="{CREAM}" opacity=".9">{w}</text>'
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
        artlib._ids[0] = 0; open("art/cover.svg", "w").write(cover("en"))
        artlib._ids[0] = 0; open("art/cover_ru.svg", "w").write(cover("ru"))
    print(len(NAMES), "pictures + covers")

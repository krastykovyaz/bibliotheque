#!/usr/bin/env python3
"""Illustrations for «Virgin Soil» (Новь): art/<name>.svg 1600x900, covers art/cover.svg and art/cover_ru.svg 3000x3000. Flat house style after artlib.py (from My Life).
Recurring figures: Nejdanov (slim, dark long hair, student's dark coat); Mariana (dark hair in a bun, plain dark dress); Solomin (tall, fair, moustache, brown jacket);
Markelov (stocky, black hair, black beard, grey coat); Paklin (small, lame, light summer suit); Sipiagin (elegant, grey hair, side-whiskers, frock coat); Valentina Mihailovna (fair, light dress);
Kollomietzev (dandy, red hair, light coat); Mashurina (short dark hair, dark dress); Tatiana (plump, brown hair, print dress); Golushkin (stout, pock-marked). Run in this folder."""
import os, sys
import artlib
from artlib import *

def nejdanov(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#34323f"); return man(x, y, s, flip, hair="#2a1e1a", style="long", wide=.85, **k)
def mariana(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#4a4a5a"); k.setdefault("hair", "#2a1c1c"); k.setdefault("style", "bun"); return woman(x, y, s, flip, **k)
def solomin(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#7a6a4a"); return man(x, y, s, flip, hair="#c9a96a", style="short", moust="#c9a96a", tall=1.07, wide=1.05, **k)
def markelov(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#4a4a50"); return man(x, y, s, flip, hair="#16121a", style="short", beard=("#16121a", 50), wide=1.2, **k)
def paklin(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#cfc7b0"); return man(x, y, s * .76, flip, hair="#1c141a", style="short", wide=.9, **k)
def sipiagin(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3a3a46"); return man(x, y, s, flip, hair="#9a9a98", style="short", moust="#9a9a98", chain=True, **k)
def valentina(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#c9b6c4"); return woman(x, y, s, flip, hair="#d6b070", style="bun", **k)
def kollo(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#b9b0a0"); return man(x, y, s, flip, hair="#a85a2a", style="short", moust="#a85a2a", **k)
def mashurina(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#2f2f36"); return woman(x, y, s, flip, hair="#2a2020", style="short", wide=.95, **k)
def tatiana(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#a8584a"); return woman(x, y, s, flip, hair="#6a4a30", style="bun", wide=1.25, **k)
def golushkin(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2a3a2e"); return man(x, y, s, flip, hair="#4a3a2a", style="bald", wide=1.6, chain=True, **k)
def ostrodumov(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3a3028"); return man(x, y, s, flip, hair="#2a2018", style="short", wide=1.15, **k)
def peasant(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#8a7a5a"); return man(x, y, s, flip, hair="#5a4030", style="short", beard=("#5a4030", 52), **k)
def gov(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#5a2a4a"); return man(x, y, s, flip, hair="#bdbdb6", style="bald", wide=1.3, **k)

def room(col="#6a5a46", stripe="#5e4e3c", fy=650, floor="#3a2418", win=None, night=False):
    b = rect(0, 0, W, H, "#2a2024") + wall(col, stripe, floor, fy)
    if win:
        sk = ("#141a30", "#2a3450") if night else ("#9bb0c8", "#d8d4c0")
        b += window(win[0], win[1], win[2], win[3], sk, rain=False, curtain=win[4] if len(win) > 4 else "#6e2a34", garden=not night)
    return b
def outdoors(sky=("#9bb8d0", "#e8e0c8"), hy=520, gr=("#8a9a54", "#6a7e44"), seed=1):
    return vgrad(0, 0, W, hy + 80, *sky) + hill(hy, "#7e9a74", seed, 30) + hill(hy + 60, "#5e7e54", seed + 1, 22) + vgrad(0, hy + 100, W, H - hy - 100, *gr) + tufts(seed + 2, hy + 120, H, 60, "#52683a")
def nightsky(seed=3):
    r = R(seed); return vgrad(0, 0, W, H, "#10142a", "#2a3050") + "".join(circ(r.uniform(0, W), r.uniform(0, 380), r.uniform(1, 2.6), "#f1e6cc", op(f"{r.uniform(.4,.9):.2f}")) for _ in range(60))
def lamppost(x, y, s=1.0):
    return glow(x, y - 300 * s, 260 * s, "#ffc873", .55) + g(rect(-6, -300, 12, 300, "#1c1820") + rect(-24, -340, 48, 44, "#ffd890", 4) + path("M-30 -340 L30 -340 L0 -366 Z", "#1c1820"), x, y, s)
def bench(x, y, w=260): return rect(x - w / 2, y - 70, w, 16, "#6a4a30", 4) + rect(x - w / 2 + 14, y - 54, 14, 54, "#4a3020") + rect(x + w / 2 - 28, y - 54, 14, 54, "#4a3020")
def chair(x, y, col="#7a5a3a"): return rect(x - 34, y - 90, 70, 12, col, 4) + rect(x - 30, y - 80, 10, 80, col) + rect(x + 22, y - 80, 10, 80, col) + rect(x - 36, y - 190, 10, 104, col)
def stove(x, y): return rect(x, y - 300, 130, 300, "#e8e2d4") + rect(x + 20, y - 250, 90, 70, "#2a2a2a")

# ------------------------------------------------------------------ the pictures
def p01_attic():  # I
    b = room("#6a7a5e", "#5e6e52", 640, win=(1120, 140, 280, 340, "#4a3a2e")) + rect(0, 0, 0, 0, "#000")
    b += rect(150, 480, 330, 70, "#3a3a3a") + rect(150, 540, 12, 110, "#2a2a2a") + rect(468, 540, 12, 110, "#2a2a2a") + rect(160, 470, 310, 24, "#8a8a92", 6)
    b += table(760, 560, 430, 170, "#cdbf98") + cup(700, 565, 1) + cup(840, 568, 1)
    b += mashurina(620, 810, 1.7, 1, sit=True, seat="#6a4a30", arm=[(30, 60), (60, 40)]) + ostrodumov(980, 840, 1.9, -1, arm=[(-14, 60), (-30, 40)])
    b += paklin(1500, 800, 1.7, -1)
    b += "".join(circ(560 + i * 40, 420 - i * 36, 22 + i * 7, "#d8d4cc", op(f"{.4 - i * .06:.2f}")) for i in range(5))
    return b
def p02_paper():  # II
    b = room("#6a7a5e", "#5e6e52", 640) + rect(120, 470, 340, 60, "#3a3a3a") + rect(140, 450, 300, 26, "#8a8a92", 6) + rect(150, 530, 12, 120, "#2a2a2a") + rect(420, 530, 12, 120, "#2a2a2a")
    b += nejdanov(300, 700, 1.85, 1, sit=True, arm=[(26, 70), (48, 120)]) + ostrodumov(780, 850, 2.0, 1, arm=[(30, 60), (70, 40)])
    b += glow(870, 560, 140, "#ffc873", .8) + path("M850 600 q12 -26 4 -48 q22 14 18 48 Z", "#ffb23a") + rect(820, 610, 70, 8, "#d8d4cc") + mashurina(1250, 840, 1.9, -1)
    return b
def p03_post():  # III
    b = room("#5a5a66", "#4e4e5a", 650, win=(1120, 130, 280, 340, "#3e3a46"))
    b += chair(480, 820, "#c9a96a") + sipiagin(520, 820, 1.95, 1, sit=True, arm=[(30, 60), (80, 40)]) + nejdanov(1000, 850, 1.85, -1, arm=[(-20, 70), (-34, 110)], tilt=8)
    b += paklin(1380, 830, 1.5, -1) + rug(800, 840, 520, "#5a3a3a")
    return b
def p04_drawing():  # V
    b = room("#d8cdb6", "#cdbf9c", 660, "#5a3a28", win=(150, 120, 340, 400, "#b8566a")) + window(1120, 120, 340, 400, ("#9bb0c8", "#e8e0c8"), False, 4, "#b8566a")
    b += glow(800, 400, 500, "#fff0c0", .25)
    b += rect(740, 380, 120, 12, "#c79a4a") + path("M760 392 L760 520 M840 392 L840 520", "none", "#c79a4a", 6) + rect(745, 470, 110, 70, "none", 0, 'stroke="#c79a4a" stroke-width="6"') + circ(800, 430, 16, "#5a9a4a") + path("M788 430 q12 -30 24 0", "none", "#d6c04a", 6)
    b += valentina(520, 870, 2.0, 1, sit=True, seat="#7a3a4a", arm=[(30, 50), (50, 20)]) + kollo(1100, 870, 1.95, -1, arm=[(-30, 60), (-60, 50)])
    b += "".join(circ(1250 + i * 20, 560 + (i % 2) * 20, 14, "#f4efe2") for i in range(5)) + rect(1230, 640, 140, 20, "#6a4a30")
    return b
def p05_dinner():  # VII
    b = room("#6a5240", "#5a4434", 660, win=(650, 110, 300, 330, "#3a2a2e"))
    b += rect(150, 590, 1300, 26, "#e8e2d4") + rect(200, 616, 1200, 220, "#cfc8b8", 0, op(.35))
    b += "".join(plate(260 + i * 160, 590, "#b8602c", .8) for i in range(8)) + samovar(800, 590, .9)
    b += valentina(400, 830, 1.7, 1, sit=True) + nejdanov(760, 850, 1.7, 1, sit=True) + kollo(1180, 850, 1.7, -1, sit=True) + mariana(1380, 850, 1.7, -1, sit=True)
    return b
def p06_church():  # VIII
    b = rect(0, 0, W, H, "#3a2c2a") + vgrad(0, 0, W, 640, "#4a3a38", "#8a6a4a") + rect(0, 640, W, 260, "#6a5240")
    b += "".join(rect(60 + i * 260, 80, 90, 300, "#e8d8a0", 0, op(.5)) for i in range(6))
    b += rect(560, 150, 480, 430, "#c79a4a") + rect(580, 170, 440, 390, "#8a2a2a") + "".join(rect(600 + i * 100, 200, 70, 150, "#d9b856") for i in range(4)) + rect(780, 380, 40, 170, "#6a1a1a")
    b += "".join(candle(620 + i * 90, 640 + (i % 2) * 6, .8) for i in range(5))
    b += valentina(300, 870, 1.8, 1, dress="#3a4a6a") + sipiagin(500, 880, 1.8, 1) + peasant(1100, 880, 1.8, -1) + woman(1260, 880, 1.7, -1, dress="#a8584a", hair="#5a3a28", style="scarf") + child(1380, 880, 2.0, -1)
    b += man(800, 880, 1.8, 1, coat="#c79a4a", hair="#a8a8a0", style="bald", beard=("#a8a8a0", 70))
    return b
def p07_birch():  # IX
    b = outdoors(("#b8d0d8", "#f0e8d0"), 480, ("#9aae6a", "#6a8248"), 3)
    for i, x in enumerate((90, 330, 1180, 1420, 1540)): b += rect(x, 100, 36, 700, "#e8e6de") + "".join(rect(x + 4, 160 + j * 90, 28, 8, "#2a2a2a") for j in range(6)) + ell(x + 18, 120, 150, 90, "#7ea05a", op(.85))
    b += rect(600, 700, 120, 60, "#8a6a40", 6) + nejdanov(660, 700, 1.7, 1, sit=True, seat=None, arm=[(20, 60), (40, 70)])
    b += mariana(1000, 860, 1.9, -1, dress="#3a3a46") + markelov(1220, 870, 1.9, -1, coat="#5a5a52")
    return b
def p08_drive():  # X
    b = nightsky(5) + rect(0, 560, W, 340, "#26222a")
    for i, (x, w, h) in enumerate(((0, 380, 360), (380, 300, 300), (1060, 320, 380), (1380, 260, 330))):
        b += rect(x, 560 - h, w, h, "#2c2a36") + "".join(rect(x + 30 + k * 80, 560 - h + 40 + j * 90, 36, 50, "#ffc873" if (i + j + k) % 2 == 0 else "#14141c") for j in range(int(h // 100)) for k in range(int(w // 80)))
    b += rect(520, 650, 520, 120, "#2a1c1a", 12) + rect(540, 620, 300, 60, "#3a2a24", 8) + circ(610, 780, 62, "#1a1210") + circ(960, 780, 62, "#1a1210") + circ(610, 780, 22, "#6a5a40") + circ(960, 780, 22, "#6a5a40")
    b += horse(1200, 760, 1.2, -1, "#d8d0c0") + horse(1330, 760, 1.1, -1, "#6a4a30")
    b += nejdanov(700, 700, 1.1, 1, sit=True, arm=[(20, 60), (40, 80)]) + markelov(800, 700, 1.1, 1, sit=True) + lamppost(300, 800, 1.0) if False else ""
    b += nejdanov(700, 680, 1.1, 1, sit=True) + markelov(800, 680, 1.1, 1, sit=True) + lamppost(300, 800, 1.0)
    return b
def p09_farm():  # XI
    b = room("#6a5a46", "#5a4a3a", 660, "#3a2a1c", win=(1150, 140, 260, 330, "#3a2a2e"), night=True)
    b += table(700, 600, 520, 160, "#9a8a6a") + "".join(cup(540 + i * 120, 605, .8) for i in range(4)) + lamp(700, 592, 1.0, "#c8603c")
    b += markelov(380, 850, 2.0, 1, arm=[(30, 40), (70, 60)]) + nejdanov(1000, 850, 1.9, -1, arm=[(-30, 50), (-60, 40)]) + ostrodumov(1380, 880, 1.7, -1, sit=True, seat="#6a4a30") + mashurina(1480, 880, 1.6, -1)
    return b
def p10_boudoir():  # XII
    b = room("#d8c0c8", "#c8aab6", 670, "#6a4a3a", win=(1150, 140, 260, 330, "#b8566a")) + frame(180, 150, 220, 280, "#6a7a60")
    b += rug(760, 830, 500, "#9a4a5a") + "".join(circ(280 + i * 24, 600 + (i % 3) * 8, 20, c) for i, c in enumerate(["#e8a0b8", "#f4efe2", "#e8a0b8", "#d86a8a"])) + rect(250, 640, 180, 18, "#6a4a30")
    b += valentina(560, 870, 2.1, 1, sit=True, seat="#9a4a5a", dress="#e8dcd4", arm=[(30, 50), (60, 30)]) + nejdanov(1050, 870, 1.9, -1, sit=True, seat="#6a4a30", tilt=6)
    return b
def p11_firs():  # XIII
    b = vgrad(0, 0, W, 900, "#8aa890", "#d8d8b8") + "".join(g(path("M0 -520 L-90 -120 L90 -120 Z", "#2e4a38") + path("M0 -380 L-120 -40 L120 -40 Z", "#355a40") + rect(-10, -40, 20, 60, "#3a2418"), x, 780, s) for x, s in ((90, 1.6), (300, 1.2), (1320, 1.5), (1500, 1.7), (1120, 1.1)))
    b += rect(0, 740, W, 160, "#6a7e44") + tufts(4, 760, 900, 50, "#52683a")
    b += g(path("M-80 0 C-110 -200 -60 -330 -20 -380 L20 -380 C60 -330 110 -200 80 0 Z", "#e8e6de") + path("M-60 -380 C-200 -460 -200 -560 -40 -560 C100 -560 180 -460 60 -380", "#7ea05a"), 800, 820, 1.2)
    b += ell(800, 840, 190, 30, "#5a4a30") + mariana(690, 840, 1.8, 1, sit=True, dress="#3a3a46", arm=[(24, 50), (40, 40)]) + nejdanov(930, 840, 1.8, -1, sit=True, seat=None)
    b += "".join(circ(300 + i * 90, 840 + (i % 2) * 20, 9, "#f4efe2") + path(f"M{300+i*90} 840 l-10 18", "none", "#5a8a4a", 5) for i in range(9))
    return b
def p12_dinner_quarrel():  # XIV
    b = room("#6a5240", "#5a4434", 660, win=(650, 110, 300, 330, "#3a2a2e")) + rect(150, 590, 1300, 26, "#e8e2d4")
    b += "".join(plate(260 + i * 170, 590, "#b8602c", .8) for i in range(7))
    b += kollo(430, 850, 1.9, 1, sit=True, arm=[(30, 60), (60, 70)]) + nejdanov(1010, 850, 1.9, -1, sit=True, arm=[(-20, 30), (-40, 10)]) + sipiagin(800, 850, 1.8, 1, sit=True, arm=[(20, 20), (30, -30)]) + valentina(1230, 850, 1.7, -1, sit=True) + mariana(1420, 850, 1.7, -1, sit=True)
    return b
def p13_yard():  # XVI
    b = vgrad(0, 0, W, 520, "#b0b8bc", "#d8d4c8") + rect(0, 520, W, 380, "#6a6458") + tufts(5, 560, 900, 20, "#4a4a3a")
    b += rect(200, 180, 360, 380, "#8a5a44") + "".join(rect(230 + (i % 3) * 110, 230 + (i // 3) * 130, 60, 80, "#2a2a30") for i in range(6)) + rect(500, 20, 40, 220, "#4a3a34")
    b += "".join(circ(520 + i * 40, 20 - i * 6, 30 + i * 10, "#6a6a6e", op(.5)) for i in range(5))
    b += rect(900, 380, 560, 190, "#a89a7a") + rect(1000, 440, 80, 130, "#3a2a20") + "".join(rect(1120 + i * 90, 420, 50, 60, "#2a2a30") for i in range(3))
    b += ell(800, 800, 160, 24, "#4a5a64") + g(ell(0, 0, 60, 30, "#d8b4b0") + circ(52, -8, 18, "#d8b4b0") + "".join(circ(-30 + i * 20, 26, 8, "#d8b4b0") for i in range(4)), 1180, 760, 1.2)
    b += solomin(1250, 880, 2.1, -1, coat="#4a4a44", arm=[(-10, 60), (-14, 100)]) + markelov(470, 870, 1.9, 1) + nejdanov(660, 870, 1.8, 1)
    return b
def p14_golushkin():  # XVII
    b = room("#6a3a32", "#5a2e2a", 670, "#3a2a1c", win=(1150, 140, 260, 330, "#4a2a2e"))
    b += table(700, 590, 700, 170, "#e8e2d4") + "".join(plate(430 + i * 150, 590, "#b8602c", .6) for i in range(5)) + "".join(rect(600 + i * 70, 520, 24, 70, "#2a4a2a", 4) for i in range(3)) + "".join(cup(640 + i * 90, 595, .5) for i in range(3))
    b += golushkin(300, 880, 2.0, 1, arm=[(30, 40), (60, 20)]) + markelov(1020, 880, 1.9, -1, sit=True, seat="#6a4a30") + solomin(1160, 880, 1.9, -1, sit=True, seat="#6a4a30") + nejdanov(1300, 880, 1.8, -1, sit=True, seat="#6a4a30")
    return b
def p15_garden():  # XVIII
    b = outdoors(("#a8c4d8", "#f0ece0"), 460, ("#8aa05a", "#6a8248"), 6) + house(1300, 560, 1.4, "#e8e0c4", "#5a4a40", True)
    b += tree(150, 780, 560, seed=3) + tree(1450, 800, 520, seed=4) + bench(700, 780, 600)
    b += paklin(520, 760, 1.9, 1, arm=[(30, 40), (70, 30)], coat="#e8e2d0") + nejdanov(660, 780, 1.8, 1, sit=True) + markelov(790, 780, 1.8, 1, sit=True) + solomin(930, 780, 1.8, -1, sit=True)
    return b
def p16_subotchev():  # XIX
    b = room("#a89a76", "#9a8c68", 660, "#4a3020", win=(1140, 130, 280, 340, "#8a5a44")) + frame(200, 150, 200, 260, "#5a6a60")
    b += rect(600, 560, 340, 60, "#6a3a24", 8) + "".join(rect(620 + i * 22, 500, 14, 60, "#f4efe2") for i in range(12)) + rect(620, 620, 12, 90, "#4a2a18") + rect(910, 620, 12, 90, "#4a2a18")
    b += tatiana(1100, 830, 1.7, -1, dress="#6a6a7a", sit=True, seat="#6a4a30") if False else woman(600, 850, 1.6, 1, dress="#6a5a7a", hair="#2a2a2a", style="bun", sit=True, seat="#6a4a30", wide=.9)
    b += man(780, 870, 1.9, 1, coat="#8a8a96", hair="#d8d8d0", style="bald", wide=1.5, apron=False) + woman(980, 870, 1.8, 1, dress="#8a8a96", hair="#d8d8d0", style="bun", wide=1.6)
    b += nejdanov(1300, 880, 1.8, -1) + paklin(1450, 880, 1.7, -1)
    return b
def p17_drunk():  # XX
    b = room("#6a3a32", "#5a2e2a", 670, "#3a2a1c") + table(700, 600, 740, 170, "#e8d8d0") + "".join(rect(380 + i * 150, 540, 24, 60, "#8a2a2a", 4) for i in range(4))
    b += "".join(path(f"M{560+i*70} {590-i%2*12} l50 -22 l26 24 l-52 22 Z", "#a8c48a") for i in range(6))
    b += golushkin(420, 890, 2.1, 1, arm=[(40, 50), (80, 30)]) + paklin(1000, 870, 1.9, -1, arm=[(-30, 20), (-40, -20)], arm2=[(30, 20), (40, -20)]) + nejdanov(1230, 880, 1.8, -1) + markelov(1400, 880, 1.8, -1)
    return b
def p18_portrait():  # XXI
    b = room("#5a4a3a", "#4a3a2c", 660, "#2a1c14", win=(1150, 140, 260, 330, "#3a2a2e"), night=True)
    b += table(660, 590, 480, 160, "#7a5a3a") + lamp(640, 590, 1.1, "#c8603c") + rect(740, 520, 100, 130, "#6a4a30", 4) + rect(752, 532, 76, 106, "#e8e2d4") + circ(790, 574, 22, "#9a7a6a") + path("M768 640 Q790 596 812 640 Z", "#2a2a30")
    b += markelov(380, 870, 2.0, 1, arm=[(30, 50), (70, 60)]) + nejdanov(1000, 870, 1.9, -1, arm=[(-20, 50), (-40, 60)]) + peasant(1430, 880, 1.6, -1)
    return b
def p19_grove():  # XXII
    b = outdoors(("#b8d0d8", "#f0e8d0"), 470, ("#9aae6a", "#6a8248"), 7)
    for x in (60, 280, 1250, 1430, 1550): b += rect(x, 60, 40, 760, "#e8e6de") + "".join(rect(x + 4, 140 + j * 90, 32, 9, "#2a2a2a") for j in range(7)) + ell(x + 20, 80, 160, 100, "#7ea05a", op(.85))
    b += path("M300 840 L1300 840 L1250 780 L360 780 Z", "#8a6a40", 0) + rect(560, 740, 460, 54, "#e8e6de", 24) + "".join(rect(600 + i * 70, 756, 30, 6, "#2a2a2a") for i in range(5))
    b += mariana(720, 760, 1.8, 1, sit=True, dress="#3a3a46", arm=[(24, 50), (40, 40)]) + nejdanov(900, 760, 1.8, -1, sit=True)
    b += "".join(ell(300 + i * 160, 880, 90, 14, "#7ea05a", op(.35)) for i in range(7))
    return b
def p20_mill():  # XXIII
    b = outdoors(("#b0c0cc", "#e8e4d4"), 440, ("#8a9a64", "#6a7e50"), 8) + rect(500, 220, 560, 360, "#a89a7a") + path("M470 224 L780 120 L1090 224 Z", "#5a3a34") + "".join(rect(540 + i * 100, 300 + (i // 5) * 120, 54, 70, "#2a2a30") for i in range(5)) + rect(1010, 60, 40, 220, "#6a4a3a")
    b += "".join(circ(1030 + i * 36, 60 - i * 10, 30 + i * 12, "#b8b8b8", op(.6)) for i in range(5)) + rect(300, 600, 1000, 200, "#6a5e4a") + rect(0, 640, W, 260, "#6a6458")
    b += rect(430, 600, 700, 14, "#4a3a2c") + rect(620, 650, 330, 12, "#4a3a2c") + "".join(rect(470 + i * 130, 520, 40, 80, "#d8c8a8") for i in range(5))
    b += solomin(1080, 860, 2.0, -1, coat="#1c1c22", arm=[(-10, 60), (-14, 100)]) + sipiagin(620, 860, 1.9, 1, arm=[(30, 50), (60, 30)]) + kollo(380, 860, 1.8, 1)
    return b
def p21_dinner_arjanov():  # XXIV
    b = room("#5a4a54", "#4a3a44", 660, win=(650, 110, 300, 330, "#3a2a3a")) + rect(120, 600, 1360, 26, "#f0ece0")
    b += "".join(plate(220 + i * 150, 600, "#c89048", .75) for i in range(9)) + "".join(rect(240 + i * 150, 540, 18, 60, "#e8e2d4") for i in range(0, 9, 3))
    b += valentina(760, 850, 1.7, 1, sit=True) + solomin(560, 850, 1.7, 1, sit=True) + kollo(980, 850, 1.7, -1, sit=True) + sipiagin(1200, 850, 1.7, -1, sit=True) + mariana(400, 850, 1.6, 1, sit=True) + nejdanov(1380, 850, 1.6, -1, sit=True)
    return b
def p22_night_solomin():  # XXV
    b = room("#4a4048", "#3e343c", 660, "#2a1c14", win=(1150, 140, 260, 330, "#2a2030"), night=True) + glow(700, 480, 480, "#ffc873", .45)
    b += rect(150, 520, 400, 50, "#6a6a7a") + rect(160, 570, 12, 90, "#2a2a30") + rect(530, 570, 12, 90, "#2a2a30") + candle(840, 640, 1.2) + rect(640, 640, 300, 12, "#5a3a24")
    b += solomin(800, 880, 2.0, 1, sit=True, seat="#6a4a30", arm=[(30, 60), (60, 70)]) + mariana(1220, 880, 1.9, -1, sit=True, dress="#6a7a6a", seat="#6a4a30") + nejdanov(1420, 880, 1.8, -1, sit=True, seat="#6a4a30")
    return b
def p23_flight():  # XXVI
    b = vgrad(0, 0, W, 560, "#3a3a5a", "#e8b890") + hill(500, "#4a4a62", 4, 30) + hill(580, "#3a3a4a", 5, 20) + rect(0, 620, W, 280, "#4a5238") + tufts(6, 650, 900, 40, "#3a4a2a")
    for x in (180, 420, 1250, 1480): b += rect(x, 120, 34, 560, "#d8d6ce") + ell(x + 17, 120, 130, 80, "#5a7a50", op(.9))
    b += rect(700, 520, 12, 240, "#3a2a1c") + rect(880, 520, 12, 240, "#3a2a1c") + rect(690, 520, 210, 18, "#3a2a1c") + rect(715, 540, 160, 200, "none", 0, 'stroke="#3a2a1c" stroke-width="8"')
    b += mariana(800, 880, 2.1, 1, dress="#4a4a5a", arm=[(30, 40), (50, 60)]) + g(rect(0, 0, 60, 46, "#8a7a5a", 6), 910, 800, 1.2) + nejdanov(1050, 880, 2.0, -1, arm=[(-30, 30), (-50, 20)])
    b += g(rect(-120, -90, 240, 70, "#2a1c1a", 12) + circ(-80, 0, 40, "#1a1210") + circ(80, 0, 40, "#1a1210"), 1380, 840, 1.0)
    return b
def p24_arrival():  # XXVII
    b = room("#d0c4a8", "#c4b894", 660, "#6a4a2a", win=(1130, 130, 300, 360, "#b8a090")) + rect(160, 500, 380, 150, "#8a6a4a") + rect(180, 470, 340, 40, "#e8e2d4") + rect(180, 650, 14, 80, "#4a3020") + rect(500, 650, 14, 80, "#4a3020")
    b += solomin(1000, 880, 2.1, -1, arm=[(-30, 50), (-60, 30)]) + mariana(560, 880, 1.9, 1, dress="#3a3a4a", arm=[(20, 50), (30, 70)]) + nejdanov(760, 880, 1.9, 1)
    b += g(samovar(0, 0, 1) , 1320, 740, .9) + tatiana(1380, 890, 1.7, -1)
    return b
def p25_disguise():  # XXIX
    b = room("#a89a76", "#9a8c68", 660, "#4a3020", win=(1130, 130, 300, 360, "#8a5a44")) + rug(780, 840, 500, "#7a4a3a")
    b += nejdanov(470, 880, 2.0, 1, coat="#b8a86a", arm=[(30, 50), (50, 60)]) + g(path("M-20 -140 L-20 -150 L24 -150", "none", "#3a5aa8", 10), 470, 880, 2.0) + mariana(780, 880, 2.0, 1, dress="#d8c0a8", hair="#2a1c1c", style="scarf", arm=[(20, 40), (40, 60)])
    b += solomin(1120, 880, 2.0, -1, sit=True, seat="#6a4a30") + tatiana(1330, 890, 1.8, -1, sit=True, seat="#6a4a30")
    return b
def p26_letter():  # XXX
    b = room("#4a4048", "#3e343c", 660, "#2a1c14", win=(1150, 140, 260, 330, "#2a2030"), night=True)
    b += "".join(line(1160 + i * 36, 160 + (i * 17) % 40, 1150 + i * 36, 210 + (i * 17) % 40, "#8ab0d8", 3, op(.5)) for i in range(7))
    b += table(640, 600, 460, 160, "#7a5a3a") + candle(700, 600, 1.4) + rect(520, 580, 150, 8, "#f4efe2") + nejdanov(540, 860, 2.0, 1, sit=True, seat="#6a4a30", arm=[(40, 70), (80, 120)], tilt=14)
    b += rect(1000, 650, 330, 70, "#6a4a30", 10) + path("M1040 650 q40 -50 90 -30 q50 -30 100 20 Z", "#3a3a40")
    return b
def p27_paklin_carriage():  # XXXIV
    b = outdoors(("#a8c4d8", "#f0ece0"), 480, ("#9aae6a", "#7a9858"), 9) + rect(0, 760, W, 140, "#a89a78")
    b += rect(380, 640, 620, 100, "#3a5aa8", 14) + rect(400, 600, 360, 60, "#4a6ac0", 10) + circ(500, 780, 70, "#1a1210") + circ(900, 780, 70, "#1a1210") + circ(500, 780, 26, "#c79a4a") + circ(900, 780, 26, "#c79a4a")
    b += horse(1280, 770, 1.3, -1, "#2a2220") + horse(1440, 770, 1.2, -1, "#d8d0c0")
    b += sipiagin(600, 720, 1.15, 1, sit=True, arm=[(20, 50), (40, 70)]) + paklin(730, 720, 1.4, 1, sit=True, arm=[(20, 50), (60, 40)], coat="#e8e2d0")
    b += glow(780, 640, 90, "#e8e2d4", .5) + "".join(circ(790 + i * 22, 600 - i * 24, 12 + i * 5, "#d8d4cc", op(f"{.6 - i * .1:.2f}")) for i in range(4))
    return b
def p28_governor():  # XXXV
    b = room("#5a4a54", "#4a3a44", 660, "#3a2a1c", win=(1130, 130, 300, 360, "#4a2a3a")) + table(640, 620, 560, 170, "#5a3a2a") + rect(520, 570, 120, 14, "#e8e2d4")
    b += gov(400, 880, 2.0, 1, arm=[(30, 50), (50, 40)]) + sipiagin(680, 890, 1.9, 1) + kollo(900, 890, 1.9, -1) + paklin(1470, 890, 1.6, -1)
    b += markelov(1180, 890, 2.0, -1, coat="#4a4a50", arm=[(-10, 60), (-14, 100)], tilt=10) + man(1330, 890, 1.9, -1, coat="#2a3a5a", hair="#d8b070", style="short", moust="#d8b070")
    return b
def p29_lasttalk():  # XXXVI
    b = room("#cfc4aa", "#c2b690", 660, "#6a4a2a", win=(1130, 130, 300, 360, "#b8a090"), night=False)
    b += rect(180, 540, 560, 80, "#6a4a30", 14) + rect(180, 480, 60, 160, "#5a3a24", 10) + rect(200, 620, 14, 100, "#3a2418") + rect(700, 620, 14, 100, "#3a2418")
    b += nejdanov(440, 700, 1.95, 1, sit=True, arm=[(20, 70), (30, 120)], tilt=8) + mariana(600, 700, 1.9, 1, sit=True, dress="#3a3a46", arm=[(-10, 70), (-40, 100)]) + solomin(1100, 880, 2.1, -1, coat="#4a4a44")
    return b
def p30_apple():  # XXXVII
    b = vgrad(0, 0, W, 900, "#a0a8a8", "#d0d0c4") + rect(0, 600, W, 300, "#6a7a54") + tufts(10, 640, 900, 50, "#52683a") + rain(11, 160, .28, "#d8e0e4")
    b += rect(980, 300, 40, 340, "#4a3a2c") + path("M1000 420 C860 380 760 300 700 320 M1000 480 C1140 420 1260 340 1330 360", "none", "#4a3a2c", 22) + "".join(ell(1000 + (i % 5 - 2) * 150, 240 + (i // 5) * 70, 130, 70, "#5a7448", op(.9)) for i in range(8)) + "".join(circ(860 + i * 70, 280 + (i % 3) * 40, 14, "#c04a3a") for i in range(5))
    b += rect(80, 280, 480, 330, "#a89a7a") + path("M60 284 L320 180 L580 284 Z", "#5a3a34") + rect(240, 420, 70, 190, "#4a3a2c") + rect(380, 380, 100, 90, "#2a2a30")
    b += ell(900, 770, 40, 12, "#2a2a30") + path("M870 756 q30 -34 64 -2 Z", "#3a3a46") + tatiana(300, 880, 2.0, -1, arm=[(30, 40), (60, 20)])
    b += ell(700, 860, 80, 12, "#3a4a2a", op(.5))
    return b
def p31_petersburg():  # XXXVIII
    b = room("#6a6a5e", "#5e5e52", 660, "#3a2a20", win=(1130, 130, 300, 360, "#5a5a6a")) + g(stove(0, 0), 150, 660, 1.0)
    b += table(720, 600, 460, 160, "#cdbf98") + samovar(860, 598, 1.0) + cup(620, 604, 1) + cup(740, 606, 1)
    b += paklin(520, 880, 2.3, 1, sit=True, seat="#6a4a30", coat="#8a8478") + mashurina(1060, 880, 2.0, -1, sit=True, seat="#6a4a30", dress="#2a2a34") + woman(1400, 890, 1.7, -1, dress="#6a5a4a", hair="#6a4a30", style="bun", arm=[(-10, 50), (-34, 60)])
    b += rect(1240, 30, 300, 10, "#3a3a42", 0, op(.4))
    return b
def p32_sermon():  # XXXII
    b = outdoors(("#b0c0cc", "#e8e4d4"), 470, ("#a8a068", "#8a8454"), 12) + rect(900, 330, 560, 330, "#8a6a40") + path("M880 336 L1180 220 L1480 336 Z", "#5a3a2a") + rect(1120, 520, 80, 140, "#3a2418")
    b += rect(200, 440, 340, 200, "#8a6a4a") + path("M180 444 L370 360 L560 444 Z", "#6a4a34")
    b += g(rect(-150, -80, 300, 80, "#8a6a40", 6) + circ(-90, 20, 44, "#2a1c14") + circ(90, 20, 44, "#2a1c14") + "".join(rect(-130 + i * 50, -150, 6, 70, "#c9a96a") for i in range(6)), 640, 800, 1.1)
    b += nejdanov(560, 700, 1.9, 1, arm=[(40, 20), (70, -30)]) if False else nejdanov(600, 740, 1.5, 1, arm=[(40, 20), (70, -30)], arm2=[(30, 20), (50, -20)])
    b += "".join(peasant(1000 + i * 120, 880, 1.7, 1, coat=["#8a7a5a", "#6a6a5a", "#7a5a4a"][i % 3]) for i in range(4)) + man(880, 880, 1.9, 1, coat="#e8e2d4", hair="#c0a070", style="bald", wide=1.7, apron=True)
    return b
def p33_news():  # XXXIII
    b = room("#cfc4aa", "#c2b690", 660, "#6a4a2a", win=(1130, 130, 300, 360, "#b8a090"))
    b += paklin(600, 880, 2.3, 1, arm=[(30, 30), (60, 10)], arm2=[(-10, 40), (10, 40)]) + solomin(900, 880, 2.1, -1) + mariana(1150, 880, 1.9, -1, dress="#3a3a46") + nejdanov(1420, 880, 1.8, -1, tilt=-14)
    b += rug(900, 850, 540, "#7a4a3a")
    return b
def p34_burning():  # same as II alt? (kept for the figure on XXI): night road
    b = nightsky(14) + rect(0, 620, W, 280, "#1c1c24") + path("M0 680 C400 640 1000 700 1600 650", "none", "#3a3a48", 90)
    b += g(rect(-180, -110, 360, 100, "#2a1c1a", 14) + path("M-180 -110 Q0 -260 180 -110 Z", "#3a2a24") + circ(-120, 0, 50, "#1a1210") + circ(120, 0, 50, "#1a1210"), 640, 780, 1.0)
    b += horse(1000, 780, 1.3, -1, "#4a3a30") + horse(1160, 780, 1.2, -1, "#d8d0c0") + horse(1320, 780, 1.2, -1, "#6a4a30")
    b += glow(380, 700, 200, "#ffc873", .5) + rect(374, 640, 12, 60, "#2a2a2a") + rect(362, 600, 36, 40, "#ffd890", 4)
    return b

ART = {  # name: (function, chapter, opener?)
 "attic_waiting": (p01_attic, "I", 1), "blue_paper": (p02_paper, "II", 0), "tutors_post": (p03_post, "III", 1), "lilies_drawing_room": (p04_drawing, "V", 1), "first_dinner": (p05_dinner, "VII", 0),
 "name_day_church": (p06_church, "VIII", 1), "birch_wood": (p07_birch, "IX", 1), "night_drive": (p08_drive, "X", 0), "markelov_farm": (p09_farm, "XI", 1), "boudoir": (p10_boudoir, "XII", 0),
 "fir_grove": (p11_firs, "XIII", 1), "dinner_quarrel": (p12_dinner_quarrel, "XIV", 0), "factory_yard": (p13_yard, "XVI", 1), "golushkin_zakuska": (p14_golushkin, "XVII", 0),
 "public_garden": (p15_garden, "XVIII", 0), "old_subotchevs": (p16_subotchev, "XIX", 1), "golushkin_banknotes": (p17_drunk, "XX", 0), "portrait": (p18_portrait, "XXI", 0),
 "birch_grove_bench": (p19_grove, "XXII", 0), "paper_mill": (p20_mill, "XXIII", 1), "dinner_arjanov": (p21_dinner_arjanov, "XXIV", 0), "night_with_solomin": (p22_night_solomin, "XXV", 1),
 "dawn_flight": (p23_flight, "XXVI", 1), "arrival_at_factory": (p24_arrival, "XXVII", 0), "going_to_the_people": (p25_disguise, "XXIX", 0), "letter_by_candle": (p26_letter, "XXX", 1),
 "sermon_at_granary": (p32_sermon, "XXXII", 0), "news_of_arrests": (p33_news, "XXXIII", 0), "carriage_to_sipiagin": (p27_paklin_carriage, "XXXIV", 1), "governors_study": (p28_governor, "XXXV", 0),
 "last_talk": (p29_lasttalk, "XXXVI", 0), "apple_tree": (p30_apple, "XXXVII", 1), "petersburg_flat": (p31_petersburg, "XXXVIII", 1),
}

def cover(lang="en"):
    S = 3000
    b = vgrad(0, 0, S, 2200, "#1c2038", "#5a4a5a", "#e0a878")
    r = R(8)
    b += "".join(circ(r.uniform(0, S), r.uniform(0, 700), r.uniform(2, 5), "#f4e8d8", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(50)) + circ(2200, 1500, 190, "#f6dca0") + glow(2200, 1500, 800, "#f6dca0", .35)
    b += path("M0 1800 C500 1720 1100 1790 1600 1740 C2100 1700 2600 1760 3000 1730 L3000 3000 L0 3000 Z", "#3a3a40")
    # ploughed furrows in perspective
    b += path("M0 1900 L3000 1900 L3000 3000 L0 3000 Z", "#3a2a22")
    for i in range(14):
        x0 = -600 + i * 330; b += path(f"M{1500 + (x0 - 1500) * .08:.0f} 1900 L{x0} 3000 L{x0 + 120} 3000 L{1500 + (x0 - 1500) * .08 + 8:.0f} 1900 Z", "#241812") + path(f"M{1500 + (x0 - 1500) * .08 + 8:.0f} 1900 L{x0 + 120} 3000 L{x0 + 210} 3000 L{1500 + (x0 - 1500) * .08 + 14:.0f} 1900 Z", "#5a4030")
    b += "".join(rect(x, 1500, 36, 420, "#d8d6ce") + ell(x + 18, 1500, 150, 100, "#4a6a48", op(.9)) for x in (240, 520, 2540, 2760))
    b += artlib.g(horse(0, 0, 1, 1, "#4a3a30"), 1100, 2500, 2.9) + artlib.g(path("M0 -160 L240 -60 L260 -40 L-40 -40 Z", "#2a2a30") + line(60, -120, 260, -30, "#2a2a30", 14), 1480, 2500, 2.9)
    b += nejdanov(1950, 2780, 4.2, 1, arm=[(30, 60), (40, 90)])
    if lang == "ru": a, t, sub = "ИВАН ТУРГЕНЕВ", [("Новь", 560)], "РОМАН · 1877"
    else: a, t, sub = "IVAN TURGENEV", [("Virgin", 400), ("Soil", 400)], "A NOVEL · 1877"
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="240" font-size="100" letter-spacing="24" fill="{GOLD}">{a}</text>'
    y = 760 if lang == "ru" else 560
    for w, fs in t: txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 20
    txt += f'<rect x="1270" y="{y-10}" width="460" height="6" fill="{GOLD}"/><text x="1500" y="{y+110}" font-size="70" letter-spacing="10" fill="{CREAM}" opacity=".9">{sub}</text>'
    return svg(b + txt + "</g>", S, S, False)

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    want = sys.argv[1:]
    for n, (fn, ch, op_) in ART.items():
        if want and n not in want: continue
        artlib._ids[0] = 0; open(f"art/{n}.svg", "w").write(svg(fn()))
    if not want or "covers" in want:
        artlib._ids[0] = 0; open("art/cover.svg", "w").write(cover("en")); artlib._ids[0] = 0; open("art/cover_ru.svg", "w").write(cover("ru"))
    print(len(ART), "pictures + covers")

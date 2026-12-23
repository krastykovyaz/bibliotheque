#!/usr/bin/env python3
"""The Precipice, segment 01: chapters 1.I - 1.XIV (Petersburg, school, the estate, the town)."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

# ------------------------------------------------------------ helpers
def stars(seed, n=60, y1=380):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, y1), r.uniform(.8, 2), "#fff6dc", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(n))

def armchair(x, y, s=1.0, col="#6a3a34", w=200):
    b = rect(-w / 2, -150, w, 110, col, 20) + rect(-w / 2 - 26, -110, 44, 80, col, 14) + rect(w / 2 - 18, -110, 44, 80, col, 14) + rect(-w / 2 + 10, -80, w - 20, 44, "#00000022", 10)
    b += rect(-w / 2 + 6, -40, 12, 40, "#2a1a14") + rect(w / 2 - 18, -40, 12, 40, "#2a1a14")
    return g(b, x, y, s)

def column(x, y0, y1, w=64, col="#e6e2da"):
    b = rect(x - w / 2, y0, w, y1 - y0, col) + rect(x - w / 2 - 12, y0 - 14, w + 24, 22, "#d4cfc4", 4) + rect(x - w / 2 - 12, y1 - 16, w + 24, 18, "#d4cfc4", 4)
    b += "".join(rect(x - w / 2 + 10 + k * 14, y0 + 8, 4, y1 - y0 - 24, "#00000012") for k in range(4))
    return b

def marble_floor(fy, c1="#e4e0d8", c2="#a8a39a"):
    b = vgrad(0, fy, W, H - fy, c1, c2)
    b += "".join(line(800 + (x - 800) * .5, fy, x, H, "#7a756c", 2, op(.35)) for x in range(-700, 2400, 160))
    b += "".join(line(0, fy + k * k * 9 + 20, W, fy + k * k * 9 + 20, "#7a756c", 2, op(.3)) for k in range(1, 9))
    return b

def pug(x, y, s=1.0):
    b = ell(0, -26, 36, 22, "#c8b48a") + circ(34, -40, 18, "#b09a70") + ell(46, -34, 10, 8, "#3a2a22") + path("M26 -56 l-6 -14 l16 8 Z", "#3a2a22") + rect(-24, -12, 8, 12, "#b09a70") + rect(16, -12, 8, 12, "#b09a70") + path("M-34 -36 q-14 -10 -6 -24", "none", "#b09a70", 6)
    return g(b, x, y, s)

def gaslamp(x, y, s=1.0, lit=True):
    b = rect(-5, -300, 10, 300, "#1e1a22") + rect(-12, -30, 24, 30, "#2a2430") + path("M-22 -300 L22 -300 L16 -352 L-16 -352 Z", "#3a3040") + rect(-14, -346, 28, 40, "#ffd890")
    b += path("M-22 -352 L0 -376 L22 -352 Z", "#1e1a22")
    return (glow(x, y - 320 * s, 260 * s, "#ffd27a", .55) if lit else "") + g(b, x, y, s)

def facade(x, y, w, h, wall_, win_lit, seed=1, floors=4, cols=5):
    b = rect(x, y - h, w, h, wall_) + rect(x - 8, y - h - 14, w + 16, 20, "#2a2430", 3)
    r = R(seed)
    fw = w / (cols + 1)
    fh = h / (floors + .6)
    for f in range(floors):
        for c in range(cols):
            wx = x + fw * (c + .55)
            wy = y - h + 26 + f * fh
            lit = r.random() < win_lit
            b += rect(wx, wy, fw * .5, fh * .62, "#ffcf7c" if lit else "#3a4254", 3)
            b += line(wx + fw * .25, wy, wx + fw * .25, wy + fh * .62, wall_, 3)
            if lit: b += glow(wx + fw * .25, wy + fh * .3, fw * .8, "#ffc873", .25)
    b += rect(x + w / 2 - 40, y - 110, 80, 110, "#3a2a22", 4) + rect(x + w / 2 - 50, y - 120, 100, 14, "#2a2430")
    return b

# ------------------------------------------------------------ 1. the flat in Petersburg (I,1)
def flat():
    b = wall("#8a7a62", "#7a6a54", "#4a3022", 640)
    b += window(1040, 120, 360, 380, ("#6a7690", "#a8aab4"), rain=False, seed=4, curtain="#5a3a3a", garden=False)
    b += facade(1060, 480, 320, 300, "#7a7488", .5, seed=3, floors=3, cols=3)[:0]
    # a snowy street seen in the window: far roofs
    b += rect(1040, 400, 360, 100, "#8a8a98") + "".join(rect(1050 + k * 70, 360 - (k % 3) * 20, 50, 60 + (k % 3) * 20, "#4a4658") for k in range(5))
    b += rect(1040, 120, 360, 6, "#2a1a14")
    # bookshelf with untidy books and a heap on the floor
    b += rect(120, 150, 300, 440, "#3a2216", 4) + "".join(rect(136, 168 + k * 100, 268, 8, "#241610") for k in range(4))
    r = R(5)
    for k in range(4):
        x0 = 140
        while x0 < 390:
            w_ = r.uniform(12, 24); h_ = r.uniform(52, 80)
            b += rect(x0, 168 + k * 100 - h_ + 2, w_, h_, r.choice(["#6a2a2c", "#2a4a5a", "#7a6a3a", "#4a3a5a", "#5a6a4a"]), 2, op(.95) if r.random() > .2 else 'transform="rotate(-8)"')
            x0 += w_ + 2
    b += rug(760, 790, 560, "#5a3a3a")
    # sofa with the sitting Raisky
    b += armchair(450, 700, 1.7, "#4a5a4a", 300)
    b += raisky(430, 700, 1.6, sit=True, coat="#8a8a92", arm=[(30, 54), (70, 70)], arm2=[(-4, 60), (30, 90)])
    # table with gloves, hat and cards, tea
    b += table(860, 600, 380, 130, "#6a2a2c")
    b += lamp(760, 604, .8, "#c8603c")
    b += cup(930, 592, .8) + ell(1010, 590, 36, 12, "#2a2a30") + rect(978, 540, 64, 52, "#2a2a30", 8) + ell(1010, 538, 36, 10, "#1e1e24")
    b += ell(900, 580, 26, 9, "#f4efe2") + ell(850, 584, 22, 8, "#f4efe2")
    # Ayanov in black on a chair
    b += armchair(1170, 730, 1.3, "#7a3a34", 190)
    b += ayanov(1130, 726, 1.6, -1, sit=True, coat="#17141c", arm=[(-18, 52), (-40, 68)])
    b += glow(1200, 300, 500, "#a8b4d8", .18)
    return b

# ------------------------------------------------------------ 2. the marble drawing room of Belovodova (III,4)
def marble_room():
    b = rect(0, 0, W, 600, "#d8d4cc") + vgrad(0, 0, W, 600, "#e4e0d8", "#c4c0b8")
    for k in range(5):
        b += column(120 + k * 340, 70, 600, 70)
    b += "".join(path(f"M{120+k*340} 70 Q{290+k*340} 10 {460+k*340} 70", "none", "#b8b2a6", 6) for k in range(4))
    b += marble_floor(600)
    # tall windows between columns with pale winter light
    for k in range(4):
        wx = 205 + k * 340
        b += rect(wx, 150, 200, 380, "#b8c2d4", 4) + rect(wx + 96, 150, 8, 380, "#e4e0d8") + rect(wx, 300, 200, 8, "#e4e0d8")
    # grand ornamental clock and urns, cold
    b += rect(740, 310, 120, 250, "#f0ece4", 6) + circ(800, 360, 40, "#f8f6ee") + circ(800, 360, 34, "#d8d4cc") + line(800, 360, 800, 336, INK, 3) + line(800, 360, 816, 366, INK, 3)
    b += rect(700, 560, 200, 40, "#d4cfc4", 4)
    # sofa and table with the old ladies
    b += table(640, 660, 360, 120, "#c8b898")
    b += woman(470, 790, 1.55, 1, sit=True, dress="#4a4a58", hair="#c8c4bc", style="bun", seat="#7a5a4a", arm=[(30, 40), (62, 66)])
    b += woman(780, 790, 1.55, -1, sit=True, dress="#5a4a58", hair="#d0ccc4", style="bun", seat="#7a5a4a", arm=[(30, 40), (60, 66)])
    b += pug(560, 850, 1.2)
    # Sofia standing, Raisky bowing, Ayanov behind
    b += sofia(1150, 840, 1.85, -1, arm=[(10, 56), (-10, 100)])
    b += raisky(1000, 850, 1.7, 1, coat="#17141c", arm=[(30, 40), (66, 50)])
    b += ayanov(1360, 830, 1.6, -1, coat="#17141c")
    b += glow(800, 300, 900, "#fff2dc", .15)
    return b

# ------------------------------------------------------------ 3. the dinner table, a father pleading for money (IV,19)
def dinner_table():
    b = wall("#4a2a34", "#5a3640", "#3a2418", 600)
    b += frame(180, 110, 250, 300, "#4a5a60") + frame(1170, 110, 250, 300, "#5a5040")
    b += rect(660, 60, 280, 210, "#3a1a22", 4) + glow(800, 170, 340, "#ffc873", .15)
    b += table(800, 560, 880, 190, "#f2ede0")
    for k, x in enumerate((420, 560, 760, 960, 1100)):
        b += plate(x, 604 + (k % 2) * 6, "#b8602c", .8) if k != 2 else plate(x, 604, "#9a6a38", .8)
    b += samovar(800, 540, 1.1)
    b += candle(580, 540, 1.1) + candle(1030, 540, 1.1)
    b += cup(700, 560, .7) + cup(900, 560, .7)
    # ladies at the table
    b += woman(330, 700, 1.5, 1, sit=True, dress="#3a3a4a", hair="#cfc9c0", style="bun", seat="#4a2a22", arm=[(30, 46), (62, 70)])
    b += woman(1270, 700, 1.5, -1, sit=True, dress="#5a3a4a", hair="#cfc9c0", style="bun", seat="#4a2a22", arm=[(30, 46), (60, 70)])
    b += sofia(800, 520, 1.5, 1, dress="#cfd4dc") if False else ""
    # the standing gentleman (Nikolai Vasilievich) bending to the elder sister
    b += gentleman(1090, 840, 1.9, -1, tilt=0, arm=[(16, 70), (-40, 104)])
    b += lady(900, 850, 1.7, 1) if False else ""
    b += glow(800, 400, 900, "#ffc873", .18)
    return b

# ------------------------------------------------------------ 4. two men walking down a Petersburg street (V,1)
def street():
    b = vgrad(0, 0, W, 560, "#24284a", "#6a5a78", "#c8906a") + stars(7, 40, 220)
    b += facade(-40, 640, 560, 520, "#4a4258", .55, seed=2, floors=5, cols=4)
    b += facade(1010, 640, 640, 560, "#5a4a50", .5, seed=9, floors=5, cols=4)
    b += facade(560, 560, 420, 300, "#6a5a68", .35, seed=11, floors=3, cols=3)
    b += path("M0 640 L1600 640 L1600 900 L0 900 Z", "#c8c4d0") + vgrad(0, 640, W, 260, "#cfcbd8", "#8a8698")
    b += path("M640 640 L960 640 L1500 900 L100 900 Z", "#7a7688", None, 0, op(.5))
    for k in range(40):
        b += ell(40 + k * 41 % 1600, 680 + (k * 53) % 200, 12 + k % 5 * 6, 3, "#e8e6f0", op(.4))
    b += gaslamp(300, 760, 1.2) + gaslamp(1320, 700, 1.0) + gaslamp(740, 680, .55)
    b += ayanov(740, 840, 1.9, 1, coat="#2a2630", arm=[(10, 60), (20, 108)])
    b += raisky(930, 850, 2.0, 1, coat="#3a3a48", arm=[(14, 56), (30, 100)])
    b += "".join(circ((37 * k) % 1600, (71 * k) % 640, 2, "#f4f0ff", op(.8)) for k in range(70))
    return b

# ------------------------------------------------------------ 5. the schoolroom (VI,22)
def school():
    b = wall("#b8a888", "#a89878", "#6a4a30", 600)
    b += window(1080, 110, 300, 330, ("#9ab4c8", "#d8e4ec"), rain=False, seed=2, curtain=None, garden=True)
    b += rect(200, 120, 460, 250, "#2a3a32", 4) + rect(190, 110, 480, 14, "#6a4a30") + rect(190, 370, 480, 14, "#6a4a30")
    b += path("M240 200 q50 -40 90 0 t90 10", "none", "#d8dcd0", 4, op(.5))
    # master's desk, master standing
    b += rect(260, 520, 320, 30, "#5a3a28", 4) + rect(280, 550, 280, 90, "#4a2e20") + rect(300, 440, 120, 80, "#e8e0cc", 2)
    b += gentleman(180, 640, 1.9, 1, coat="#3a3028", arm=[(10, 60), (50, 70)])
    # desks and boys in rows
    for k in range(3):
        y = 690 + k * 70
        b += rect(700, y - 80, 760, 16, "#6a4a30", 3) + rect(710, y - 64, 12, 64, "#3a2418") + rect(1440, y - 64, 12, 64, "#3a2418")
    b += child(900, 700, 3.0, 1, col="#3a4a5a", hair="#6a4a2a") + child(1200, 700, 3.0, 1, col="#6a3a3a", hair="#3a2a1a")
    b += child(1080, 770, 3.2, 1, col="#4a5a4a", hair="#2a2a30") + child(780, 840, 3.4, 1, col="#6a4a5a", hair="#caa05a")
    # the new boy on the front bench, staring up at the master
    b += rect(560, 790, 420, 24, "#7a5a38", 4) + rect(580, 814, 14, 80, "#3a2418") + rect(940, 814, 14, 80, "#3a2418")
    b += raisky_young(760, 790, 2.2, -1, sit=False, coat="#7a7a88", arm=[(14, 56), (30, 86)])
    b += glow(1230, 300, 420, "#fff0c8", .3)
    return b

# ------------------------------------------------------------ 6. the estate on the hill and the Volga (VII,2)
def estate():
    b = vgrad(0, 0, W, 560, "#7ab0d8", "#c8e0ec", "#f4ecd0")
    b += ell(1180, 160, 220, 40, "#fff", op(.7)) + ell(300, 120, 160, 28, "#fff", op(.6))
    b += hill(520, "#8aa890", 4, 20) + hill(580, "#6a9068", 7, 24)
    # Volga below the cliff on the right
    b += rect(980, 520, 700, 240, "#7aa8c8") + "".join(line(1000 + (k * 97) % 580, 560 + (k * 41) % 190, 1060 + (k * 97) % 580, 560 + (k * 41) % 190, "#e4f0f8", 3, op(.6)) for k in range(18))
    b += hill(620, "#9ab070", 2, 12)[:0]
    # the green plateau and cliff edge
    b += path("M0 900 L0 640 C300 620 700 640 960 600 C1060 596 1100 640 1020 700 C1040 760 1100 840 1160 900 Z", "#6a8e46")
    b += path("M960 600 C1060 596 1100 640 1020 700 C1040 760 1100 840 1160 900 L1260 900 C1200 800 1140 720 1120 660 C1100 610 1040 590 960 600 Z", "#4a5a3a")
    b += tufts(3, 700, 880, 60, "#4a6a30")
    # old manor
    b += house(380, 700, 1.15, "#d6c498", "#7a4a3a", lit=False)
    # small side house with garden of flowers
    b += rect(70, 590, 150, 90, "#e8dcb8") + path("M50 592 L145 520 L240 592 Z", "#8a5a3a") + rect(90, 620, 40, 40, "#4a5a6a") + rect(160, 620, 40, 40, "#4a5a6a")
    b += "".join(ell(60 + k * 36, 700 + (k % 3) * 18, 22, 12, c) for k, c in zip(range(10), ["#e86a8a", "#f4c84a", "#fff", "#c04a8a", "#e8884a"] * 2))
    # the big elm with a rotten bench, cherries, apple trees
    b += tree(740, 690, 380, leaf=("#4a7a3a", "#5a8a42", "#3a6a30"), seed=5)
    b += rect(670, 680, 130, 14, "#7a6a50", 3) + rect(676, 694, 8, 28, "#4a3a2a") + rect(786, 694, 8, 28, "#4a3a2a")
    b += tree(120, 800, 250, leaf=("#3f6a34", "#5a8a3a", "#4a7a3a"), seed=8) + tree(1000, 640, 200, leaf=("#3a5a34", "#4a6a38", "#2e4a2c"), seed=9)
    b += tree(900, 700, 150, leaf=("#4a6a30", "#6a8a3a", "#3f5a2c"), seed=11)
    # a little pair of figures: Raisky young and grandmother on the path
    b += tatiana(560, 850, 1.1, 1, arm=[(18, 60), (46, 80)]) + raisky_young(640, 860, 1.25, -1)
    b += glow(1400, 120, 280, "#fff3b8", .5)
    return b

# ------------------------------------------------------------ 7. the first walk by the Precipice (X,8)
def precipice():
    b = vgrad(0, 0, W, 540, "#4a5088", "#c8708a", "#f4b878")
    b += circ(1220, 340, 70, "#fff0c0", op(.9)) + glow(1220, 340, 340, "#ffd890", .5)
    # far bank, Volga broad
    b += hill(470, "#4a4a6a", 3, 10) + rect(0, 480, W, 220, "#c88a90") + vgrad(0, 480, W, 220, "#e8a888", "#7a6a8a")
    b += "".join(line(120 + (k * 131) % 1400, 510 + (k * 37) % 170, 220 + (k * 131) % 1400, 510 + (k * 37) % 170, "#ffe0b0", 3, op(.5)) for k in range(14))
    # a tiny ferry with sail
    b += path("M980 560 l60 0 l-8 14 l-44 0 Z", "#2a1e28") + path("M1010 560 L1010 520 L1040 556 Z", "#f4e8d0")
    # dark foreground thicket and slope
    b += path("M0 900 L0 560 C120 540 260 600 380 640 C520 690 640 780 700 900 Z", "#1a2a24")
    b += path("M1600 900 L1600 600 C1500 620 1420 700 1360 780 C1330 840 1320 880 1310 900 Z", "#1a2a24")
    r = R(3)
    for k in range(34):
        x = r.uniform(0, 640) if k % 2 == 0 else r.uniform(1320, 1600)
        yb = 640 + r.uniform(0, 250)
        b += ell(x, yb, r.uniform(34, 78), r.uniform(28, 56), r.choice(["#223a2e", "#1e3228", "#2e4a38", "#18281f"]))
    for x in (60, 220, 1420, 1540):
        b += tree(x, 760, 420, leaf=("#1e3a2a", "#2a4a34", "#16281f"), seed=int(x))
    # the old arbour, dark and ruined, half hidden in the thicket
    b += rect(1130, 610, 150, 120, "#2a2430", 4) + path("M1110 612 L1205 540 L1300 612 Z", "#241c26") + rect(1160, 640, 20, 90, "#3a3040") + rect(1240, 640, 20, 90, "#3a3040")
    b += rect(1180, 650, 60, 70, "#0e0a12")
    # the path to the brink and Raisky seen from behind, standing at the edge
    b += path("M700 900 C720 840 760 780 800 740 C840 700 880 680 900 660 L940 664 C920 700 900 760 940 820 C960 860 980 880 990 900 Z", "#6a5a42")
    b += raisky(840, 780, 1.35, 1, coat="#4a4e5c", arm=[(8, 60), (10, 106)])
    b += line(0, 0, 0, 0, "#000", 1)
    return b

# ------------------------------------------------------------ 8. the old carriage in the town (XI,1)
def carriage_town():
    b = vgrad(0, 0, W, 520, "#8ab4d0", "#d0e0e4", "#f0ead0")
    b += ell(400, 110, 200, 34, "#fff", op(.7)) + ell(1200, 150, 160, 24, "#fff", op(.6))
    # wooden shop rows (kupecheskie ryady) and a church on the hill
    b += rect(0, 400, 1600, 160, "#b8a078")
    for k in range(7):
        x = 40 + k * 230
        b += rect(x, 390, 200, 190, ["#c8a878", "#b89868", "#d0b888"][k % 3]) + path(f"M{x-10} 392 L{x+100} 340 L{x+210} 392 Z", "#6a4a38")
        b += rect(x + 30, 450, 60, 130, "#3a2a22") + rect(x + 112, 450, 60, 80, "#ffd890", 0, op(.7)) + rect(x + 20, 420, 160, 18, "#a83a3a", 0, op(.85))
    b += rect(1320, 160, 90, 250, "#f0ead8") + path("M1300 164 L1365 70 L1430 164 Z", "#3f6a8a") + circ(1365, 60, 10, GOLD) + rect(1340, 190, 50, 80, "#3f5a78")
    b += vgrad(0, 570, W, 330, "#b09a74", "#7a6a4a") + "".join(ell(60 + k * 120, 640 + (k * 47) % 200, 38, 7, "#8a7a5a", op(.6)) for k in range(14))
    # old high carriage with a pair of horses, the grandmother and Raisky inside, the footman on the box
    b += horse(560, 800, 1.0, 1, "#5a3a28") + horse(380, 810, .95, 1, "#8a6a48")
    b += rect(640, 560, 460, 200, "#2e3a58", 14) + rect(640, 540, 460, 20, "#241a2a", 6) + path("M650 560 L690 450 L1060 450 L1100 560 Z", "#2a3250")
    b += rect(700, 480, 150, 74, "#a8c0cc") + rect(890, 480, 150, 74, "#a8c0cc")
    b += circ(700, 790, 66, "#241a14") + circ(700, 790, 54, "#4a3a28") + circ(1040, 790, 66, "#241a14") + circ(1040, 790, 54, "#4a3a28")
    b += "".join(line(700, 790, 700 + 54 * math.cos(a * math.pi / 4), 790 + 54 * math.sin(a * math.pi / 4), "#241a14", 5) for a in range(8))
    b += "".join(line(1040, 790, 1040 + 54 * math.cos(a * math.pi / 4), 790 + 54 * math.sin(a * math.pi / 4), "#241a14", 5) for a in range(8))
    b += tatiana(840, 670, .95, 1, arm=[(10, 40), (30, 60)]) + raisky_young(940, 676, 1.0, -1)
    b += yakob(520, 560, .9, 1, coat="#3a2a50") if False else yakob(760, 480, .8, 1)
    # passers-by bowing
    b += peasant(1360, 830, 1.6, -1) + lady(1500, 850, 1.7, -1)
    return b

# ------------------------------------------------------------ 9. Belovodova's study before the theatre (XIV,1)
def study():
    b = wall("#6a5a68", "#5a4a58", "#3a2a30", 640)
    b += window(1040, 130, 320, 360, ("#2a2e50", "#4a4a78"), rain=False, seed=6, curtain="#4a2a3a", garden=False) + stars(11, 20, 480)[:0]
    b += rect(150, 130, 220, 340, "#3a2a24", 4) + circ(260, 300, 70, "#d8d0c0") + circ(260, 300, 60, "#f0ece4") + line(260, 300, 260, 252, INK, 4) + line(260, 300, 300, 318, INK, 4)
    b += rug(760, 800, 600, "#4a2a3a")
    # a small desk with a lamp and a closed book
    b += table(1100, 600, 300, 130, "#6a4a3a") + lamp(1060, 604, .9, "#d87a4a") + rect(1130, 586, 70, 14, "#3a5a6a", 2)
    # sofa, Sofia dressed for the theatre waiting, Raisky leaning forward on a chair
    b += armchair(500, 760, 1.5, "#7a4a5a", 260)
    b += sofia(500, 760, 1.6, 1, sit=True, dress="#cfd8e4", arm=[(20, 50), (46, 80)]) if False else sofia(520, 770, 1.7, 1, sit=True, dress="#d4dae8", arm=[(18, 54), (40, 84)])
    b += armchair(960, 780, 1.4, "#3a4a5a", 220)
    b += raisky(930, 780, 1.6, -1, sit=True, coat="#2a2630", arm=[(-24, 54), (-56, 76)])
    b += glow(1060, 480, 520, "#ffb878", .3)
    return b

ITEMS = [
  dict(name="s01_petersburg_flat", fn=flat, part="1.I", para=1, alt="Two men in an untidy Petersburg flat: Raisky sprawls on the sofa in a grey house coat, Ayanov sits dressed in black with his hat and white gloves on the table.",
       fig=None, art_part=True),
  dict(name="s01_marble_drawing_room", fn=marble_room, part="1.III", para=4, alt="A cold marble drawing room with columns: Sofia in pale grey stands before the visitors while two old aunts and a pug sit by the table.",
       fig={"caption": "The marble drawing room", "caption_ru": "Мраморная гостиная"}, art_part=False),
  dict(name="s01_dinner_table", fn=dinner_table, part="1.IV", para=19, alt="A candlelit dinner table with a samovar, where two old ladies sit and a gentleman standing beside them begs for money.",
       fig={"caption": "Dinner in the Belovodov house", "caption_ru": "Обед в доме Беловодовых"}, art_part=False),
  dict(name="s01_petersburg_street", fn=street, part="1.V", para=1, alt="Two men walk down a snowy Petersburg street at dusk under gas lamps, lit windows rising on both sides.",
       fig={"caption": "Walking home at dusk", "caption_ru": "Домой в сумерках"}, art_part=False),
  dict(name="s01_schoolroom", fn=school, part="1.VI", para=22, alt="In a schoolroom the new boy sits on the front bench and stares up at the master standing by the blackboard, while other boys sit behind desks.",
       fig={"caption": "The new boy at school", "caption_ru": "Новичок в школе"}, art_part=False),
  dict(name="s01_estate_on_the_hill", fn=estate, part="1.VII", para=2, alt="A sunny old estate on a hill above the Volga: the manor, a flower garden, a great elm with a rotten bench, and the grandmother walking with her grandson.",
       fig={"caption": "Malinovka above the Volga", "caption_ru": "Малиновка над Волгой"}, art_part=False),
  dict(name="s01_precipice_first_view", fn=precipice, part="1.X", para=8, alt="At sunset a man seen from behind stands at the edge of the wooded ravine above the broad Volga; a ruined arbour hides in the thicket.",
       fig={"caption": "At the edge of the Precipice", "caption_ru": "На краю обрыва"}, art_part=False),
  dict(name="s01_carriage_in_town", fn=carriage_town, part="1.XI", para=1, alt="The grandmother's old high carriage with a pair of horses rolls through the town past the wooden shop rows while passers-by bow.",
       fig={"caption": "The grandmother pays calls in town", "caption_ru": "Бабушка с визитами в городе"}, art_part=False),
  dict(name="s01_before_the_theatre", fn=study, part="1.XIV", para=1, alt="In a lamp-lit study Sofia waits in a pale evening gown before the theatre while Raisky sits facing her; a clock and a dark window behind.",
       fig={"caption": "Waiting for the theatre", "caption_ru": "Перед театром"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True); meta = []
    for it in ITEMS:
        artlib._ids[0] = 0; open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_s01.json", "w"), ensure_ascii=False, indent=1)

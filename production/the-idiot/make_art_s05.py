#!/usr/bin/env python3
"""The Idiot, segment 05 (2.X - 3.III): the pictures. Run: python3 make_art_s05.py"""
import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

# ------------------------------------------------------------ own helpers
def sky(top, mid, bot, y1=560):
    return vgrad(0, 0, W, y1, top, mid, bot) + rect(0, y1 - 2, W, H - y1 + 2, bot)

def treeline(seed, base, h, cols, n=14, x0=-60, x1=W + 60, trunk='#2a2018'):
    r = R(seed)
    b = ""
    for _ in range(n):
        x = r.uniform(x0, x1)
        hh = h * r.uniform(.7, 1.25)
        b += rect(x - 7, base - hh * .5, 14, hh * .5, trunk)
        for _ in range(7):
            b += ell(x + r.uniform(-.22, .22) * hh, base - hh * .66 + r.uniform(-.22, .22) * hh, r.uniform(.1, .18) * hh, r.uniform(.08, .13) * hh, r.choice(cols))
    return b

def planks(fy, col1="#8a6a46", col2="#4a3220", x0=0, x1=W):
    b = vgrad(x0, fy, x1 - x0, H - fy, col1, col2)
    for i in range(1, 9):
        y = fy + (H - fy) * (i / 9) ** 1.5
        b += line(x0, y, x1, y, "#00000055", 3)
    return b

def railing(y, x0, x1, col="#d8cfb8", post=90, step=110):
    b = rect(x0, y - post, x1 - x0, 12, col, 3) + rect(x0, y - 14, x1 - x0, 10, col, 3)
    for x in range(int(x0) + 10, int(x1), step):
        b += rect(x, y - post, 14, post, col, 3) + ell(x + 7, y - post + 20, 13, 9, col)
    return b

def bench(x, y, s=1.0, col="#4f7a4c", flip=1):
    b = rect(-120, -88, 240, 14, col, 4) + rect(-120, -150, 12, 60, col) + rect(-120, -176, 240, 12, col, 4) + rect(-120, -150, 240, 10, col, 3)
    b += rect(-104, -76, 12, 76, "#26261e") + rect(92, -76, 12, 76, "#26261e")
    return g(b, x, y, s, flip)

def chair2(x, y, s=1.0, col="#5a3a22", flip=1):
    return g(rect(-36, -86, 72, 12, col, 5) + rect(-34, -74, 9, 74, col) + rect(25, -74, 9, 74, col) + rect(-38, -190, 10, 110, col, 4), x, y, s, flip)

def lamppost(x, base, h, col="#1c1a22", gl=True):
    b = rect(x - 5, base - h, 10, h, col) + rect(x - 20, base - h - 34, 40, 34, "#ffd88a") + path(f"M{x-26} {base-h-34} L{x+26} {base-h-34} L{x} {base-h-54} Z", col) + rect(x - 14, base - 8, 28, 8, col)
    return (glow(x, base - h - 16, 150, "#ffc873", .7) if gl else "") + b

def shadow(x, y, rx, o=.35):
    return ell(x, y, rx, rx * .12, "#000", op(o))

def gravel_path(y0, y1, xl0, xr0, xl1, xr1, col="#b8a888", col2="#8f7f66"):
    return path(f"M{xl0} {y0} L{xr0} {y0} L{xr1} {y1} L{xl1} {y1} Z", col) + path(f"M{xl0} {y0} L{(xl0+xr0)/2:.0f} {y0} L{(xl1+xr1)/2:.0f} {y1} L{xl1} {y1} Z", col2, e=op(.25))

def flowers(seed, y0, y1, n, cols, x0=0, x1=W):
    r = R(seed)
    return "".join(circ(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(3, 6), r.choice(cols)) for _ in range(n))

def lilac(x, base, s=1.0, seed=2, cols=("#8a6aa8", "#a584c0", "#6e5290", "#4a6a3a")):
    r = R(seed)
    b = ""
    for _ in range(16):
        b += ell(x + r.uniform(-90, 90) * s, base - r.uniform(20, 150) * s, r.uniform(26, 50) * s, r.uniform(20, 36) * s, r.choice(cols))
    return b

def teaset(x, y, s=1.0):
    return samovar(x - 90 * s, y, s) + cup(x + 20 * s, y, s) + cup(x + 80 * s, y + 4, s) + plate(x + 160 * s, y + 2, "#c98a4a", s * .7)

# ============================================================ 1. 2.X para 1: Ippolit and the tea cup on Lebedev's terrace
def terrace_tea():
    b = sky("#3a3a62", "#a86a70", "#e8a070", 520)
    b += treeline(11, 560, 330, ("#27342c", "#2f4034", "#233028"), 16)
    b += treeline(12, 600, 250, ("#1d2a24", "#243428"), 12)
    b += glow(1250, 470, 420, "#ffb070", .35)
    fy = 640
    b += planks(fy, "#7e5e40", "#3a2616")
    b += railing(fy + 10, 0, 480) + railing(fy + 10, 1130, W)
    # lamp and table
    b += table(780, 560, 560, 250, "#efe8d6")
    b += teaset(780, 556, 1.45)
    b += lamp(985, 556, 1.2, "#c8603c")
    # people
    b += chair2(450, 800, 1.5)
    b += ippolit(440, 800, 1.55, sit=True, arm=[(30, 70), (86, 78)])
    b += cup(572, 600, 1.1)
    b += lizaveta(1160, 810, 1.55, sit=True, seat="#5a3a22")
    b += epanchin(1310, 840, 1.55, flip=-1)
    b += myshkin_town(660, 820, 1.55, flip=-1)
    b += lebedev(250, 840, 1.3)
    b += keller(1470, 860, 1.6, flip=-1)
    b += evgeny(1005, 790, 1.5, flip=-1)
    b += kolya(560, 870, 1.2)
    b += glow(985, 480, 380, "#ffc873", .45)
    return b

# ============================================================ 2. 2.X para 110: the carriage with white horses
def carriage_white_horses():
    b = sky("#40406a", "#b0708a", "#f0b078", 470)
    b += glow(1100, 440, 520, "#ffc890", .4)
    b += treeline(21, 520, 360, ("#2a3a30", "#334636", "#223028"), 14)
    b += treeline(22, 560, 300, ("#1f2c24", "#283a2c"), 12)
    b += rect(0, 540, W, 360, "#8a7a62") + path("M0 700 C400 640 1000 650 1600 600 L1600 900 L0 900 Z", "#a89878") + path("M0 760 C500 700 1000 720 1600 680 L1600 700 C1000 740 500 730 0 790 Z", "#6e6048", e=op(.5))
    # villa at the left with steps
    b += rect(-60, 250, 560, 380, "#d8c9a4") + path("M-80 260 L-20 180 L460 180 L520 260 Z", "#4a6a50")
    for i, x in enumerate((20, 150, 280, 400)):
        b += rect(x, 340, 70, 110, "#ffc873" if i % 2 == 0 else "#5a5468") + line(x + 35, 340, x + 35, 450, "#d8c9a4", 5)
    b += rect(30, 560, 380, 20, "#bcae88") + rect(10, 580, 420, 18, "#a89a76") + rect(-10, 598, 460, 18, "#8e8064")
    b += railing(560, 20, 400, "#cfc4a4", 70, 90)
    b += lizaveta(240, 580, 1.2, flip=1)
    b += evgeny(340, 590, 1.2, flip=1)
    b += epanchin(140, 580, 1.15)
    b += myshkin_town(60, 585, 1.2)
    # carriage
    cx, cy = 860, 790
    b += shadow(cx + 160, cy + 12, 560, .4)
    for hx, hy in ((1290, cy - 4), (1180, cy)):
        b += horse(hx, hy, 1.15, 1, "#ece7dc")
    b += path(f"M{cx-250} {cy-100} L{cx+180} {cy-100} L{cx+180} {cy-210} C{cx+120} {cy-250} {cx-50} {cy-240} {cx-90} {cy-200} Z", "#1e1c26")
    b += path(f"M{cx+180} {cy-210} L{cx+250} {cy-180} L{cx+250} {cy-100} L{cx+180} {cy-100} Z", "#272431")
    b += nastasya(cx - 20, cy - 70, 1.25, flip=-1, sit=True)
    b += woman(cx + 110, cy - 70, 1.25, flip=-1, sit=True, dress="#7a4a6a", hair="#4a3020")
    b += rect(cx - 250, cy - 130, 430, 50, "#16141c", 8) + path(f"M{cx-250} {cy-80} L{cx+180} {cy-80} L{cx+180} {cy-30} L{cx-250} {cy-30} Z", "#2a2634")
    b += line(cx - 250, cy - 128, cx + 180, cy - 128, "#7a2230", 6)
    for wx, wr in ((cx - 140, 66), (cx + 120, 56)):
        b += circ(wx, cy - 20, wr, "#14121a") + circ(wx, cy - 20, wr - 12, "none", 'stroke="#c79a4a" stroke-width="4"') + circ(wx, cy - 20, 8, GOLD)
        for a in range(8):
            import math
            b += line(wx, cy - 20, wx + (wr - 8) * math.cos(a * .785), cy - 20 + (wr - 8) * math.sin(a * .785), "#c79a4a", 3)
    return b

# ============================================================ 3. 2.XI para 29: Keller and the prince in the park
def keller_park():
    b = sky("#e8c890", "#f0d8a0", "#c0b890", 440)
    b += glow(900, 300, 600, "#ffe8a0", .5)
    b += treeline(31, 470, 380, ("#556a3a", "#6a7c44", "#46603a"), 12)
    b += rect(0, 450, W, 450, "#6f8a48")
    b += tufts(3, 470, 880, 70, "#4c6a34")
    b += gravel_path(450, 900, 740, 860, 300, 1160, "#c8b690", "#9a8a66")
    for x, bs, h, sd in ((120, 700, 640, 1), (1480, 720, 680, 2), (360, 520, 380, 3), (1260, 520, 400, 4)):
        b += tree(x, bs, h, "#3a2a1c", ("#3f6a34", "#4e7c3a", "#365a2c", "#5a8a40"), seed=sd)
    b += bench(1200, 760, 1.6)
    # long shadows
    b += path("M560 880 L1240 780 L1300 810 L640 900 Z", "#1c2a10", e=op(.18))
    b += keller(520, 840, 1.85, arm=[(30, 40), (60, 20)], arm2=[(40, 50), (70, 30)])
    b += myshkin_town(900, 810, 1.75, flip=-1, arm=[(10, 70), (40, 100)])
    b += glow(300, 220, 400, "#fff0b0", .3)
    return b

# ============================================================ 4. 2.XII para 1: Lizaveta on the terrace at seven
def lizaveta_terrace():
    b = sky("#d8c8a0", "#f0b878", "#e8a060", 500)
    b += glow(1300, 330, 500, "#ffd890", .6)
    b += treeline(41, 560, 420, ("#4a5c34", "#5a6e3c", "#3e5030"), 10)
    b += lilac(120, 640, 1.5, 5) + lilac(1500, 650, 1.6, 6)
    fy = 680
    b += planks(fy, "#9a7850", "#4a3220")
    b += railing(fy + 6, 200, 1400, "#e8dfc4", 100, 130)
    b += rect(0, 0, W, 90, "#6a4a30") + rect(0, 80, W, 14, "#3a2616")
    for x in (80, 800, 1520):
        b += rect(x - 22, 0, 44, fy + 40, "#c8b890") + rect(x - 28, 0, 56, 30, "#a89870")
    b += g(rect(-34, -120, 68, 120, "#a8503a", 8) + ell(0, -126, 40, 14, "#4a3a1c") + "".join(ell(dx, -170 - abs(dx) * .4, 26, 40, "#4a7a3a") for dx in (-40, 0, 40)), 1250, 800, 1.2)
    b += lizaveta(480, 860, 2.15, arm=[(40, 20), (80, 40)], arm2=[(30, 40), (70, 40)])
    b += myshkin_town(980, 850, 2.0, flip=-1, arm2=[(-6, 62), (4, 112)])
    b += shadow(480, 862, 200) + shadow(980, 852, 180)
    return b

# ============================================================ 5. 3.I para 1: the Epanchin dacha at Pavlovsk (opens Part Three)
def epanchin_dacha():
    b = sky("#8fb8dc", "#c8dcea", "#f0e8d0", 480)
    for cx, cy, rx in ((300, 150, 170), (700, 90, 130), (1200, 170, 190), (1450, 80, 110)):
        b += ell(cx, cy, rx, 34, "#ffffff", op(.75)) + ell(cx + 40, cy - 22, rx * .6, 28, "#ffffff", op(.8))
    b += treeline(51, 500, 360, ("#3f6a34", "#4e7c3a", "#365a2c"), 14)
    b += rect(0, 470, W, 430, "#7ba04c") + tufts(5, 500, 880, 80, "#5a8438")
    # the villa
    b += rect(330, 230, 940, 270, "#e8d8a8") + rect(330, 230, 940, 16, "#c8b888")
    b += path("M300 236 L420 140 L1180 140 L1300 236 Z", "#5a7a58") + rect(690, 80, 220, 90, "#e8d8a8") + path("M670 86 L800 20 L930 86 Z", "#5a7a58")
    b += rect(740, 100, 120, 60, "#3a3a4a") + rect(792, 100, 16, 60, "#e8d8a8")
    for i in range(7):
        x = 372 + i * 124
        if 690 < x < 880: continue
        b += rect(x, 280, 62, 120, "#ffd88a" if i % 2 == 0 else "#455062") + line(x + 31, 280, x + 31, 400, "#e8d8a8", 5) + rect(x - 8, 400, 78, 10, "#c8b888")
    # veranda with columns
    b += rect(640, 340, 320, 160, "#f0e4bc") + rect(620, 330, 360, 20, "#c8b888")
    for x in (650, 740, 840, 930):
        b += rect(x, 350, 22, 150, "#fffaf0")
    b += rect(660, 400, 280, 100, "#6a4a3a", e=op(.55)) + rect(590, 500, 420, 20, "#c8b888") + rect(570, 518, 460, 16, "#b0a078")
    b += gravel_path(534, 900, 740, 860, 520, 1100, "#d4c49a", "#a89870")
    b += flowers(8, 560, 880, 90, ("#e84a5a", "#f0c040", "#fff", "#c060c0"), 100, 520) + flowers(9, 560, 880, 90, ("#e84a5a", "#f0c040", "#fff", "#c060c0"), 1100, 1500)
    for x, bs, h, sd in ((120, 760, 700, 1), (1480, 780, 720, 2)):
        b += tree(x, bs, h, "#3a2a1c", ("#3f6a34", "#4e7c3a", "#365a2c", "#5a8a40"), seed=sd)
    b += lilac(290, 560, 1.0, 3) + lilac(1320, 560, 1.0, 4)
    b += lizaveta(700, 760, 1.05, flip=-1) + alexandra(800, 800, 1.05) + adelaida(880, 770, 1.0, flip=-1) + aglaya(1010, 820, 1.1, flip=-1) + epanchin(1120, 800, 1.1, flip=-1)
    return b

# ============================================================ 6. 3.I para 38: Evgenie Pavlovich holds forth on the veranda
def veranda_evening():
    b = sky("#1c2448", "#3a3e72", "#7a6a8a", 520)
    b += treeline(61, 560, 360, ("#1c2a2a", "#243432", "#18262a"), 14)
    b += rect(0, 0, W, 120, "#4a3426") + rect(0, 112, W, 14, "#2a1a10")
    for x in (60, 790, 1540):
        b += rect(x - 24, 0, 48, 780, "#d8cdae") + rect(x - 30, 100, 60, 18, "#b8aa88")
    fy = 700
    b += planks(fy, "#6a4a30", "#2a1a10")
    b += railing(fy + 8, 84, 766, "#cfc4a4", 90, 120) + railing(fy + 8, 814, 1516, "#cfc4a4", 90, 120)
    # hanging lamp
    b += glow(800, 180, 600, "#ffc873", .5) + line(800, 118, 800, 200, "#2a1a10", 4) + path("M770 200 L830 200 L850 250 L750 250 Z", "#c8603c") + ell(800, 252, 40, 8, "#ffe8a0")
    b += table(790, 600, 560, 230, "#efe8d6") + teaset(790, 596, 1.4) + lamp(1000, 596, 1.1)
    b += chair2(330, 830, 1.5) + chair2(1330, 830, 1.5, flip=-1)
    b += lizaveta(1260, 840, 1.5, flip=-1, sit=True) + alexandra(400, 840, 1.5, sit=True) + adelaida(560, 860, 1.45, sit=False, flip=1)
    b += prince_s(240, 870, 1.5) + epanchin(1450, 880, 1.5, flip=-1)
    b += aglaya(1090, 860, 1.5, flip=-1)
    b += evgeny(680, 880, 1.6, flip=1, arm=[(30, 40), (80, 20)], arm2=[(40, 20), (70, 50)])
    b += myshkin_town(960, 880, 1.55, flip=-1)
    return b

# ============================================================ 7. 3.II para 58: the vauxhall at Pavlovsk, Nastasya Filippovna appears
def vauxhall():
    b = sky("#5a4a82", "#d08a8a", "#f4c078", 470)
    b += glow(500, 440, 600, "#ffb878", .5)
    b += treeline(71, 500, 330, ("#2e4430", "#3a5438", "#26382a"), 14)
    b += rect(0, 500, W, 400, "#a89a78") + rect(0, 500, W, 400, "#7a6a50", e=op(.3))
    # the vauxhall hall, long gallery
    b += rect(-40, 250, 760, 280, "#e8dcc0") + path("M-60 256 L0 190 L700 190 L760 256 Z", "#5a7458") + rect(-40, 520, 760, 16, "#b0a078")
    for i in range(8):
        x = -10 + i * 90
        b += path(f"M{x} 520 L{x} 330 Q{x+36} 290 {x+72} 330 L{x+72} 520 Z", "#ffd88a") + rect(x + 34, 330, 4, 190, "#e8dcc0")
    b += glow(340, 420, 360, "#ffd88a", .35)
    # band stand
    b += rect(930, 400, 380, 120, "#d8cdb0") + path("M900 410 C960 260 1280 260 1340 410 Z", "#6a4a3a") + path("M920 410 C980 290 1260 290 1320 410 Z", "#8a6048") + rect(930, 400, 380, 12, "#a89870")
    for x in range(960, 1300, 44):
        b += rect(x, 410, 10, 110, "#efe4c4")
    for i in range(9):
        x = 970 + i * 40
        b += circ(x, 462 + (i % 2) * 6, 11, "#2a2630") + rect(x - 12, 472 + (i % 2) * 6, 24, 40, "#2a2630", 6) + rect(x - 3, 450, 6, 6, "#e8c050")
    b += rect(900, 520, 440, 22, "#b0a078") + rect(890, 540, 460, 16, "#9a8a68")
    # chairs and crowd
    r = R(7)
    for i in range(16):
        x, y = r.uniform(60, 1500), r.uniform(600, 690)
        cc = r.choice(["#7a2230", "#2a3a6a", "#e4d8c0", "#4a6a4a", "#8a6a3a", "#c88a9a"])
        b += rect(x - 8, y - 70, 16, 70, cc) + circ(x, y - 82, 11, "#d8b090")
    # steps and Nastasya's group (left/centre)
    for k in range(3):
        b += rect(650 - k * 20, 560 + k * 14, 220 + k * 40, 16, "#c8b890")
    b += nastasya(730, 600, 1.1, flip=1)
    for x, d, c in ((650, 1, "#6a5a8a"), (820, -1, "#8a4a52")):
        b += woman(x, 598, 1.0, d, dress=c, hair="#4a3020")
    b += gentleman(590, 596, 1.0, coat="#3a3a4a") + gentleman(880, 598, 1.0, flip=-1)
    # the Epanchins on chairs in the foreground, from behind-ish
    b += chair2(1090, 860, 1.5) + chair2(1240, 870, 1.5) + chair2(160, 860, 1.5) + chair2(90, 870, 1.5)
    b += lizaveta(1260, 880, 1.7, sit=True) + aglaya(1100, 870, 1.7, sit=True)
    b += myshkin_town(1000, 880, 1.7, flip=1)
    b += evgeny(330, 880, 1.7, flip=1) + alexandra(150, 880, 1.6, sit=True)
    b += lamppost(1470, 640, 300)
    return b

# ============================================================ 8. 3.III para 70: night in the park, the prince on the bench with Aglaya's note
def night_bench():
    b = sky("#0e1428", "#1e2a4a", "#3a4668", 520)
    b += circ(1230, 160, 56, "#e8ecf4") + glow(1230, 160, 280, "#b8c8e8", .35)
    for i in range(30):
        rr = R(i + 90)
        b += circ(rr.uniform(0, W), rr.uniform(0, 330), rr.uniform(1, 2.4), "#fff", op(.7))
    b += treeline(81, 600, 460, ("#0f1a1e", "#142228", "#0c1618"), 16)
    b += rect(0, 580, W, 320, "#1a2a2a") + tufts(9, 600, 880, 40, "#2a3e36")
    b += path("M600 580 L900 580 L1500 900 L-100 900 Z", "#38425a") + path("M720 580 L800 580 L420 900 L200 900 Z", "#2a3248", e=op(.4))
    for x, bs, h, sd in ((160, 720, 760, 1), (1440, 760, 800, 2)):
        b += tree(x, bs, h, "#0a1012", ("#101c1c", "#16262a", "#0c1618"), seed=sd)
    b += lamppost(960, 600, 230)
    b += glow(560, 780, 360, "#aab8d8", .22)
    b += bench(520, 790, 2.0)
    b += myshkin_town(500, 790, 1.9, sit=True, arm=[(10, 70), (60, 90)], arm2=[(30, 80), (70, 95)])
    # the note, a small pale rectangle in his hands
    b += rect(570, 612, 26, 18, "#f4efe2", 2) + glow(584, 620, 70, "#fff0c0", .5)
    # a dark figure approaches down the path (Rogozhin)
    b += shadow(1070, 704, 60, .35) + rogozhin(1070, 700, .85, flip=-1)
    return b

ITEMS = [
 dict(name="s05_terrace_tea", fn=terrace_tea, part="2.X", para=1, alt="Dusk on Lebedev's terrace: the sick Ippolit sets down a tea cup among the Epanchins and the prince, the samovar and lamp glowing.",
      focus=[[0.5, 0.55], [0.28, 0.72], [0.72, 0.5]], fx="flicker", fig=dict(caption="Tea on Lebedev's terrace", caption_ru="Чай на террасе Лебедева"), art_part=False),
 dict(name="s05_white_horses", fn=carriage_white_horses, part="2.X", para=110, alt="At dusk a smart carriage with two white horses stops beyond the prince's villa; the Epanchins stand on the steps and stare.",
      focus=[[0.5, 0.6], [0.7, 0.8], [0.15, 0.55]], fx=None, fig=dict(caption="The carriage with white horses", caption_ru="Коляска с белыми конями"), art_part=False),
 dict(name="s05_keller_park", fn=keller_park, part="2.XI", para=29, alt="In the golden evening park the broad boxer Keller makes his candid confession to the prince beside a green bench.",
      focus=[[0.5, 0.6], [0.33, 0.6], [0.58, 0.62]], fx="leaves", fig=dict(caption="Keller confesses", caption_ru="Исповедь Келлера"), art_part=False),
 dict(name="s05_lizaveta_terrace", fn=lizaveta_terrace, part="2.XII", para=1, alt="At seven in the evening Lizaveta Prokofievna, stout and furious, confronts the prince on his terrace among lilacs.",
      focus=[[0.5, 0.55], [0.3, 0.6], [0.62, 0.6]], fx=None, fig=dict(caption="Lizaveta Prokofievna comes calling", caption_ru="Лизавета Прокофьевна на террасе"), art_part=False),
 dict(name="s05_part3_dacha", fn=epanchin_dacha, part="3.I", para=1, alt="A bright summer day at the Epanchins' villa in Pavlovsk: a pale house with a veranda, flower beds, and the family on the lawn.",
      focus=[[0.5, 0.5], [0.5, 0.35], [0.62, 0.85]], fx=None, fig=None, art_part=True),
 dict(name="s05_veranda_evgeny", fn=veranda_evening, part="3.I", para=38, alt="Evening on the Epanchin veranda under a hanging lamp: Evgenie Pavlovich holds forth while the family listens and the prince answers.",
      focus=[[0.5, 0.55], [0.43, 0.75], [0.62, 0.72]], fx="flicker", fig=dict(caption="Evgenie holds forth", caption_ru="Спор на веранде"), art_part=False),
 dict(name="s05_vauxhall", fn=vauxhall, part="3.II", para=58, alt="At the Pavlovsk vauxhall at sunset the band plays and a bright group led by a woman in dark dress appears at the steps; the Epanchins sit before it.",
      focus=[[0.5, 0.6], [0.4, 0.68], [0.78, 0.75]], fx=None, fig=dict(caption="The vauxhall at Pavlovsk", caption_ru="Воксал в Павловске"), art_part=False),
 dict(name="s05_night_bench", fn=night_bench, part="3.III", para=70, alt="Night in the Pavlovsk park: the prince sits on a bench holding Aglaya's note while a dark figure walks toward him along the path.",
      focus=[[0.5, 0.65], [0.33, 0.8], [0.68, 0.78]], fx=None, fig=dict(caption="Night on the green bench", caption_ru="Ночью на зелёной скамье"), art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_s05.json", "w"), ensure_ascii=False, indent=1)

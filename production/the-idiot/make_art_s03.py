#!/usr/bin/env python3
"""The Idiot, segment 03: chapters 1.XIV - 2.III (the soiree, the fire, Part Two opens, Lebedev's villa, Rogozhin's house)."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

# ------------------------------------------------------------ helpers
def silh(inner, dark=.13):
    i = artlib._id()
    d = dark
    return (f'<defs><filter id="{i}" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="{d} 0 0 0 .02  0 {d} 0 0 .01  0 0 {d} 0 .01  0 0 0 1 0"/></filter></defs>'
            f'<g filter="url(#{i})">{inner}</g>')

def fireplace(x, y, w=380, h=380, fire=True):
    """x = centre, y = floor line."""
    b = rect(x - w / 2 - 40, y - h - 60, w + 80, 50, "#e4dccb", 4) + rect(x - w / 2 - 20, y - h - 14, w + 40, h + 14, "#d8cfbc", 4)
    b += rect(x - w / 2 + 20, y - h + 30, w - 40, h - 30, "#120a0a", 0)
    b += path(f"M{x-w/2+20} {y-h+30} Q{x} {y-h-20} {x+w/2-20} {y-h+30}", "#120a0a")
    if fire:
        b += glow(x, y - 90, w * 1.6, "#ff9a3c", .55)
        b += path(f"M{x-w/2+50} {y-12} C{x-w/2+40} {y-100} {x-60} {y-130} {x-40} {y-210} C{x-20} {y-150} {x} {y-190} {x+10} {y-250} C{x+40} {y-180} {x+90} {y-170} {x+60} {y-100} C{x+110} {y-120} {x+w/2-50} {y-90} {x+w/2-50} {y-12} Z", "#ff8a2a")
        b += path(f"M{x-100} {y-12} C{x-110} {y-80} {x-30} {y-110} {x-10} {y-170} C{x+20} {y-110} {x+80} {y-90} {x+90} {y-12} Z", "#ffc040")
        b += path(f"M{x-40} {y-12} C{x-50} {y-60} {x} {y-80} {x+10} {y-120} C{x+40} {y-70} {x+50} {y-50} {x+44} {y-12} Z", "#fff0a0")
    b += rect(x - w / 2 + 40, y - 18, w - 80, 14, "#3a2418", 4) + rect(x - w / 2 + 60, y - 30, w - 120, 14, "#2a1a12", 6)
    b += rect(x - w / 2 - 40, y - 8, w + 80, 8, "#bfb6a2")
    return b

def chandelier(x, y, s=1.0):
    b = line(0, -160, 0, 0, "#3a2a1a", 4) + ell(0, 6, 60, 12, GOLD) + path("M-60 6 Q-40 40 0 46 Q40 40 60 6", "none", GOLD, 5)
    for dx in (-52, -26, 0, 26, 52):
        b += rect(dx - 4, -26, 8, 30, "#f4efe2") + path(f"M{dx} -50 C{dx+8} -38 {dx+4} -32 {dx} -30 C{dx-5} -32 {dx-8} -40 {dx} -50 Z", "#ffd04a")
    return glow(x, y - 20 * s, 380 * s, "#ffd890", .45) + g(b, x, y, s)

def sofa(x, y, w=300, col="#5a2a3a", s=1.0):
    b = rect(-w / 2, -150, w, 100, col, 18) + rect(-w / 2 - 20, -110, 36, 80, col, 14) + rect(w / 2 - 16, -110, 36, 80, col, 14) + rect(-w / 2, -80, w, 50, "#00000022", 10)
    b += rect(-w / 2 + 10, -50, 14, 50, "#2a1a14") + rect(w / 2 - 24, -50, 14, 50, "#2a1a14")
    return g(b, x, y, s)

def door(x, y, w=170, h=360, col="#3a2216", open_light=None):
    b = rect(x - w / 2 - 14, y - h - 14, w + 28, h + 14, "#241610", 4)
    if open_light:
        b += rect(x - w / 2, y - h, w, h, open_light)
    else:
        b += rect(x - w / 2, y - h, w, h, col) + rect(x - w / 2 + 16, y - h + 18, w / 2 - 22, h / 2 - 30, "#00000025") + rect(x + 6, y - h + 18, w / 2 - 22, h / 2 - 30, "#00000025")
        b += rect(x - w / 2 + 16, y - h / 2 + 8, w / 2 - 22, h / 2 - 30, "#00000025") + rect(x + 6, y - h / 2 + 8, w / 2 - 22, h / 2 - 30, "#00000025") + circ(x + w / 2 - 20, y - h / 2, 7, GOLD)
    return b

def bottle(x, y, s=1.0, col="#2d4a30"):
    return g(rect(-10, -70, 20, 70, col, 4) + rect(-4, -92, 8, 24, col) + rect(-5, -96, 10, 6, GOLD) + rect(-8, -50, 16, 22, "#e8e0c8"), x, y, s)

def glass(x, y, s=1.0):
    return g(path("M-12 -34 L12 -34 L6 -12 L2 -10 L2 0 L8 0 L-8 0 L-2 0 L-2 -10 L-6 -12 Z", "#e6edf2", None, 0, op(.85)) + ell(0, -33, 12, 3, "#f6e8a8"), x, y, s)

def wooden(x, y, w=380, h=210, col="#c9b98a", roof="#6a4a38"):
    b = rect(0, -h, w, h, col)
    for k in range(0, w, 14): b += line(k, -h, k, 0, "#00000018", 2)
    b += path(f"M-30 {-h+4} L{w/2} {-h-110} L{w+30} {-h+4} Z", roof) + rect(-30, -h, w + 60, 12, "#4a3226")
    return g(b, x, y)

def locomotive(x, y, s=1.0, flip=1):
    b = rect(-260, -190, 380, 120, "#1d1d22", 14) + rect(60, -290, 70, 120, "#1d1d22") + rect(40, -306, 110, 24, "#2a2a30", 6)
    b += rect(-290, -250, 130, 180, "#26262c", 8) + rect(-280, -236, 110, 60, "#d6c58a", 3) + rect(-300, -266, 150, 18, "#14141a", 4)
    b += rect(-260, -92, 400, 26, "#8a2a24") + circ(150, -130, 38, "#2a2a30") + circ(150, -130, 24, "#f0e6b0") + path("M-320 -70 L-360 -30 L-260 -30 Z", "#3a3a40")
    for cx in (-200, -110, -20):
        b += circ(cx, -52, 54, "#2a2a30") + circ(cx, -52, 38, "#8a2a24") + circ(cx, -52, 8, "#d8c890")
    b += circ(100, -38, 30, "#2a2a30") + circ(100, -38, 18, "#8a2a24") + line(-200, -52, -20, -52, "#b9a860", 8)
    return g(b, x, y, s, flip)

def carriage(x, y, s=1.0, col="#2d5a44"):
    b = rect(0, -230, 520, 190, col, 10) + rect(-10, -46, 540, 14, "#14141a")
    for k in range(5):
        b += rect(24 + k * 98, -196, 70, 84, "#f0d79a" if k != 2 else "#2a3a50", 4) + rect(24 + k * 98, -196, 70, 8, "#1f3a2c")
    b += rect(0, -236, 520, 14, "#1f3a2c", 6)
    for cx in (80, 440):
        b += circ(cx, -26, 24, "#1d1d22") + circ(cx, -26, 9, "#9a9a90")
    return g(b, x, y, s)

def cloud_steam(seed, x, y, n, col="#e6e6ea", sc=1.0):
    r = R(seed); b = ""
    for k in range(n):
        b += circ(x + k * 38 * sc + r.uniform(-14, 14), y - k * 26 * sc + r.uniform(-14, 14), (30 + k * 7) * sc, col, op(f"{max(.25, .8 - k * .08):.2f}"))
    return b

def pavlovsk_trees(y, seed=4):
    return tree(130, y, 560, seed=seed) + tree(1470, y, 600, seed=seed + 1) + tree(1280, y + 6, 420, seed=seed + 2)

def flower_bed(x0, x1, y, seed, cols=("#e6c84a", "#d86a7a", "#f0e8d8", "#a47ac4")):
    r = R(seed); b = ""
    for _ in range(int((x1 - x0) / 9)):
        xx, yy = r.uniform(x0, x1), r.uniform(y - 12, y + 26)
        b += line(xx, yy, xx, yy + 16, "#3d6a38", 3) + circ(xx, yy - 3, r.uniform(5, 9), r.choice(cols))
    return b

# ------------------------------------------------------------ 1. the game at Nastasya's soiree
def soiree_game():
    b = wall("#4a2430", "#5a2c38", "#3a2418", 650)
    b += rect(0, 0, W, 14, "#2a1418")
    b += window(1190, 120, 220, 330, sky=("#10162a", "#1c2440"), rain=False, garden=False, curtain="#7a2a3a")
    b += frame(260, 150, 190, 250, "#4a4a58") + frame(560, 130, 160, 210, "#3a4a50")
    b += fireplace(210, 690, 340, 330)
    b += chandelier(800, 0, 1.0)
    b += rug(800, 780, 620, "#5a2a34")
    b += table(800, 520, 400, 190, "#e9e2d0")
    b += bottle(700, 520, 1.1) + bottle(930, 524, 1.0, "#2d4a30") + glass(770, 530, 1.1) + glass(860, 536, 1.1) + plate(820, 518, "#c89048", .7)
    b += g(rect(-34, -4, 28, 40, "#f4efe2", 2, op(.9)) + rect(2, -2, 28, 40, "#f4efe2", 2, op(.9)), 860, 505)
    b += sofa(1130, 690, 380, "#5a2a3a")
    b += nastasya(1160, 700, 1.5, -1, sit=True)
    b += totsky(1330, 700, 1.35, -1, sit=True, seat="#3a2418")
    b += ganya(1000, 780, 1.55, 1)
    b += epanchin(540, 780, 1.45, 1, sit=True, seat="#4a2e1c")
    b += myshkin_town(1440, 790, 1.6, -1)
    b += ferdyshchenko(690, 820, 1.7, 1, arm=[(50, 40), (96, -10)])
    b += lady(480, 700, 1.1, 1, sit=True, seat="#4a2e1c") if False else ""
    b += glow(800, 520, 520, "#ffc873", .25)
    return b

# ------------------------------------------------------------ 2. Nastasya tells them: "the prince is not to blame"
def nastasya_speaks():
    b = vgrad(0, 0, W, 640, "#2c1620", "#4a2630") + vgrad(0, 640, W, 260, "#3a2418", "#150b0b")
    b += rect(0, 580, W, 10, "#00000040")
    for xx in (80, 1520): b += rect(xx - 36, 0, 72, 640, "#6a2434", 0, op(.7)) + path(f"M{xx-36} 0 Q{xx} 300 {xx-36} 640", "none", "#00000030", 6)
    b += fireplace(1250, 650, 320, 300, fire=True)
    b += rect(1190, 200, 120, 160, "#3a3a46", 4) + rect(1196, 206, 108, 148, "#52606a")
    b += lamp(380, 560, 1.2) + table(380, 560, 220, 130, "#7a2a38")
    b += glow(800, 300, 700, "#ffcf8a", .22)
    b += rug(800, 800, 700, "#5a2a34")
    b += sofa(370, 700, 300, "#5a2a3a", .9)
    b += totsky(330, 700, 1.4, 1, sit=True)
    b += epanchin(520, 710, 1.35, 1, sit=True, seat="#4a2e1c")
    b += ganya(1380, 800, 1.7, -1, arm=[(0, 70), (-6, 120)], arm2=[(0, 70), (-6, 120)])
    b += myshkin_town(1100, 830, 1.9, 1)
    b += rogozhin(40, 900, .01, 1) if False else ""
    b += nastasya(780, 850, 2.35, 1, arm=[(34, 40), (76, -50)], arm2=[(-24, 60), (-10, 112)])
    b += glow(800, 450, 380, "#ffe0b0", .18)
    return b

# ------------------------------------------------------------ 3. Rogozhin and his crowd come in
def rogozhin_enters():
    b = wall("#3c2a34", "#4a3140", "#2e1c14", 650)
    b += rect(0, 0, W, 14, "#2a1418")
    # big doorway, light and crowd beyond
    b += rect(410, 60, 780, 600, "#1b0f12") + path("M410 130 Q800 -20 1190 130 L1190 60 L410 60 Z", "#3c2a34")
    b += rect(430, 90, 740, 570, "#4a2e22") + glow(800, 380, 520, "#ffcf8a", .35)
    b += path("M430 660 L1170 660 L1230 900 L370 900 Z", "#2a1810")
    b += chandelier(800, 0, .9)
    # crowd in the doorway: backs/silhouettes in the light
    cr = ""
    for k, (cx, sc, fl) in enumerate([(500, .78, 1), (580, .84, 1), (680, .8, 1), (900, .82, -1), (1010, .8, -1), (1090, .86, -1), (610, .7, 1), (1000, .7, -1)]):
        fn = [keller, gentleman, peasant, lebedev, ferdyshchenko, gentleman, peasant, keller][k]
        cr += fn(cx, 700 + (k > 5) * -26, sc * 1.1, fl)
    b += cr
    b += rogozhin(720, 860, 1.9, 1, arm=[(18, 70), (26, 118)])
    b += lebedev(890, 860, 1.5, -1, arm=[(30, 46), (56, 20)])
    b += nastasya(1380, 770, 1.55, -1, sit=False)
    b += lady(160, 740, 1.5, 1, dress="#3a5a6a")
    b += glow(800, 700, 600, "#ffc873", .15)
    return b

# ------------------------------------------------------------ 4. the packet in the fire
def banknotes_fire():
    b = vgrad(0, 0, W, 640, "#1a0d10", "#3a1a1a") + vgrad(0, 640, W, 260, "#2a1810", "#0f0707")
    b += fireplace(800, 650, 520, 440, fire=True)
    b += glow(800, 540, 900, "#ff8a30", .55)
    # the packet of notes and two tongs, flicker of paper
    for k in range(6):
        b += g(rect(-34, -14, 68, 28, "#d8d0a0" if k % 2 else "#b8b080", 2), 760 + k * 14, 560 - k * 16, 1.0, 1, f'transform-origin="0 0"') if False else ""
    b += g(rect(-38, -16, 76, 32, "#e2dab0", 3) + rect(-38, -4, 76, 8, "#8a3a2a") + line(-38, -16, 38, 16, "#00000022", 2), 810, 600, 1.1)
    # silhouettes of the crowd, darkened, seen from behind against the blaze
    cr = ""
    for cx, y, sc, fl in [(180, 860, 1.9, 1), (360, 840, 1.7, 1), (540, 870, 2.1, 1), (1060, 870, 2.1, -1), (1240, 840, 1.7, -1), (1420, 860, 1.9, -1), (90, 820, 1.4, 1), (1510, 820, 1.4, -1)]:
        fn = [lebedev, keller, gentleman, epanchin, totsky, ferdyshchenko, peasant, gentleman][len(cr) % 1]
        cr += lebedev(cx, y, sc, fl) if cx in (180,) else (keller(cx, y, sc, fl) if cx in (540, 1240) else gentleman(cx, y, sc, fl))
    b += silh(cr)
    # Nastasya at the hearth, side view, tongs
    b += nastasya(960, 860, 2.0, -1, arm=[(-20, 50), (-70, 72)], arm2=[(-10, 60), (-42, 110)])
    b += silh(myshkin_town(1130, 870, 1.7, -1), .22)
    b += glow(800, 400, 360, "#ffd890", .25)
    return b

# ------------------------------------------------------------ 5. Part Two opens: Myshkin leaves for Moscow
def train_leaves():
    b = vgrad(0, 0, W, 520, "#8a95a6", "#cdd0cf", "#e8ddc8")
    b += hill(470, "#7f8a94", 3, 14) + hill(500, "#6a7580", 5, 12)
    b += rect(0, 520, W, 380, "#6a625a") + vgrad(0, 520, W, 120, "#5a5650", "#4a4640")
    b += rect(0, 770, W, 130, "#8a8478")
    for k in range(0, W, 120): b += line(k, 770, k - 40, 900, "#00000026", 3)
    # rails and the train on the far track
    b += rect(0, 560, W, 14, "#2e2c2a") + rect(0, 600, W, 8, "#2e2c2a")
    for k in range(0, W, 40): b += rect(k, 566, 24, 36, "#3a2c20")
    b += carriage(700, 590, 1.0, "#2d5a44") + carriage(1230, 590, 1.0, "#6a4a2a")
    b += locomotive(560, 600, .95, -1) if False else locomotive(420, 600, .95, 1)
    b += cloud_steam(2, 480, 250, 8, "#f2f0ee", 1.5) + cloud_steam(7, 640, 300, 6, "#dcdcdc", 1.2)
    # platform lanterns
    for xx in (260, 760, 1300):
        b += rect(xx - 4, 410, 8, 400, "#2a2a30") + rect(xx - 20, 380, 40, 40, "#f6dd96") + glow(xx, 400, 160, "#ffe6a0", .45)
    b += rect(0, 760, W, 12, "#4a4640")
    # a trunk and a bundle
    b += rect(980, 760, 110, 70, "#6a4a2a", 6) + rect(980, 760, 110, 10, "#3a2a1a") + rect(1000, 780, 70, 8, GOLD)
    b += peasant(1160, 860, 1.3, -1, coat="#4a4440", arm=[(24, 50), (34, 96)]) + lady(1420, 880, 1.45, -1, dress="#5a4a5e")
    b += myshkin(760, 880, 1.75, 1, arm=[(18, 70), (30, 110)], arm2=[(10, 50), (12, 118)])
    b += g(rect(-20, 0, 40, 50, "#6a5a40", 8), 704, 830)
    return b

# ------------------------------------------------------------ 6. Lebedev's wooden villa, June, near the Nativity
def lebedev_villa():
    b = vgrad(0, 0, W, 560, "#7ab4dc", "#bcdcec", "#f0e8c8")
    b += ell(300, 120, 190, 40, "#fff", op(.85)) + ell(1180, 80, 230, 44, "#fff", op(.8)) + ell(1400, 190, 150, 30, "#fff", op(.7))
    b += hill(520, "#8ab07a", 2, 16) + rect(0, 560, W, 340, "#6c9a58")
    b += tufts(3, 600, 880, 70, "#4c7a40")
    # street and fence
    b += rect(0, 770, W, 130, "#b8a67e") + line(0, 770, W, 770, "#8a7a56", 4)
    b += pavlovsk_trees(620, 6)
    b += wooden(430, 640, 700, 300, "#d6c28a", "#7a4a3a")
    # windows open with white frames, lilac and flowers
    for k, wx in enumerate((470, 650, 830, 1010)):
        b += rect(wx, 440, 100, 130, "#fffaf0", 3) + rect(wx + 10, 450, 80, 110, "#2a3a40") + line(wx + 50, 450, wx + 50, 560, "#fffaf0", 5) + rect(wx - 8, 566, 116, 12, "#fffaf0")
        if k in (1, 2): b += path(f"M{wx+8} 450 Q{wx+30} 500 {wx+14} 560 L{wx+8} 560 Z", "#f0e0d0", None, 0, op(.9))
    # veranda with steps
    b += rect(740, 560, 280, 14, "#7a5a3a") + rect(740, 574, 280, 66, "#a8946a") + rect(1030, 540, 18, 100, "#fffaf0") + rect(740, 540, 18, 100, "#fffaf0") + rect(740, 528, 308, 14, "#fffaf0")
    b += rect(1050, 560, 60, 10, "#7a5a3a") + rect(1050, 600, 60, 40, "#a8946a")
    b += flower_bed(430, 1130, 664, 5) + flower_bed(560, 760, 700, 9, ("#f0e8d8", "#e6c84a"))
    b += rect(420, 730, 720, 12, "#e8dcc0") + "".join(rect(430 + k * 40, 690, 18, 52, "#e8dcc0", 3) for k in range(18))
    # people
    b += lebedev(900, 646, 1.15, -1, arm=[(30, 40), (50, 10)])
    b += child(820, 646, 1.7, 1, col="#a8484a") + child(990, 646, 1.55, -1, col="#6a8aa8", hair="#6a4a30")
    b += kolya(1180, 740, 1.2, -1) if False else ""
    b += horse(1280, 810, .62, -1, "#4a3020")
    b += g(rect(-70, -130, 140, 60, "#2a2a30", 12) + rect(-80, -74, 160, 18, "#2a2a30") + circ(-44, -34, 30, "#3a2a20") + circ(44, -34, 30, "#3a2a20") + circ(-44, -34, 12, "#a89a70") + circ(44, -34, 12, "#a89a70"), 1400, 880, 1.15)
    b += myshkin_town(470, 880, 1.8, 1, arm=[(18, 70), (26, 114)])
    b += peasant(240, 860, 1.4, 1, coat="#3a4a6a")
    return b

# ------------------------------------------------------------ 7. up the dull-red staircase to Rogozhin
def rogozhin_stairs():
    vx, vy = 800, 400  # vanishing point
    b = rect(0, 0, W, H, "#2a0e10")
    # corridor in one-point perspective: floor, ceiling, left wall, right wall
    b += path(f"M0 0 L{vx-150} {vy-130} L{vx+150} {vy-130} L{W} 0 Z", "#3a1214")
    b += path(f"M0 {H} L{vx-150} {vy+130} L{vx+150} {vy+130} L{W} {H} Z", "#2c1c14")
    b += path(f"M0 0 L{vx-150} {vy-130} L{vx-150} {vy+130} L0 {H} Z", "#6a1a1c")
    b += path(f"M{W} 0 L{vx+150} {vy-130} L{vx+150} {vy+130} L{W} {H} Z", "#5a1618")
    b += rect(vx - 150, vy - 130, 300, 260, "#1a0a0c")
    # doors in the walls
    for t in (.15, .5):
        x0 = 0 + (vx - 150) * t * 1.0; x1 = (vx - 150) * (t + .22)
        ya0 = (vy - 130) * t + (0) ; 
    for (xa, xb, tb, ta) in [(60, 300, 80, 780), (390, 540, 210, 600)]:
        b += path(f"M{xa} {tb} L{xb} {tb+ (400-tb)*((xb-xa)/ (vx-150-xa)) if False else tb+60} L{xb} {ta-70} L{xa} {ta} Z", "#2a1610")
    for (xa, xb, tb, ta) in [(1300, 1540, 80, 780), (1060, 1210, 210, 600)]:
        b += path(f"M{xa} {ta} L{xb} {ta-70} L{xb} {tb+60} L{xa} {tb} Z", "#2a1610")
    # wall sconces with candles
    for (xx, yy, sc) in [(120, 260, 1.0), (470, 330, .6), (1480, 260, 1.0), (1130, 330, .6)]:
        b += candle(xx, yy + 60, sc)
    # floor runner
    b += path(f"M{vx-40} {vy+130} L{vx+40} {vy+130} L{W-380} {H} L380 {H} Z", "#4a1a22")
    # Rogozhin's door at the end, open, white face
    b += rect(vx - 70, vy - 110, 140, 240, "#3a2216") + rect(vx - 40, vy - 100, 100, 230, "#0e0608") + glow(vx + 10, vy, 120, "#ffd890", .35)
    b += g(rogozhin(0, 0, 1.0, -1), vx + 10, vy + 130, .52)
    # servant with candle and the prince following
    b += servant(560, 880, 1.7, 1, arm=[(22, 80), (50, 90)])
    b += candle(668, 770, .9)
    b += myshkin_town(300, 900, 1.9, 1)
    b += glow(700, 650, 500, "#ffc873", .18)
    return b

# ------------------------------------------------------------ 8. Rogozhin's study: the dark room, the picture over the door, the garden knife
def holbein_room():
    b = rect(0, 0, W, 650, "#241a1e") + "".join(rect(x, 0, 12, 650, "#00000030") for x in range(40, W, 110))
    b += vgrad(0, 650, W, 250, "#2a1a12", "#0e0706")
    b += rect(0, 590, W, 60, "#00000030")
    # heavy cabinets and old pictures
    b += rect(30, 260, 270, 400, "#3a2a20", 6) + rect(50, 280, 230, 160, "#2a1c16") + rect(50, 470, 230, 170, "#2a1c16") + rect(120, 150, 90, 110, "#4a3a2a", 4)
    b += rect(1340, 280, 230, 380, "#3a2a20", 6) + rect(1360, 300, 190, 140, "#2a1c16") + rect(1360, 470, 190, 170, "#2a1c16")
    for xx, yy, ww, hh in [(360, 120, 150, 190), (1120, 110, 160, 200), (1290, 80, 90, 120)]:
        b += rect(xx, yy, ww, hh, "#6a5230") + rect(xx + 10, yy + 10, ww - 20, hh - 20, "#2c3030") + ell(xx + ww / 2, yy + hh * .42, ww * .22, hh * .2, "#8a6a58", op(.55)) + path(f"M{xx+20} {yy+hh-14} Q{xx+ww/2} {yy+hh*.55} {xx+ww-20} {yy+hh-14} Z", "#1a1c1c")
    # doorway with the long narrow picture above it
    b += door(800, 650, 190, 400, "#33241a")
    b += rect(560, 130, 480, 100, "#5a4426") + rect(572, 142, 456, 76, "#2a3434") + rect(590, 150, 420, 60, "#6a7a74") + path("M590 188 Q700 164 800 180 T1010 176 L1010 210 L590 210 Z", "#3a4a46") + ell(900, 176, 32, 14, "#a8b0a0", op(.5))
    b += glow(800, 180, 340, "#ffeab0", .2)
    # table with a book and the garden knife, lit by a single lamp
    b += table(1160, 600, 260, 160, "#4a2a30")
    b += g(rect(-60, -10, 120, 26, "#5a3a22", 3) + rect(-56, -4, 112, 6, "#d8cfa8"), 1160, 590)
    b += g(path("M-90 0 L-14 -6 L-14 6 Z", "#c8ccd0") + rect(-14, -8, 56, 14, "#3a2418", 4), 1196, 580, 1.0)
    b += lamp(1270, 594, .8, "#c8603c")
    b += rug(720, 810, 520, "#3a1a22")
    # the two men below the picture; the prince looks up
    b += rogozhin(520, 860, 1.85, 1, arm=[(20, 70), (30, 120)], arm2=[(8, 60), (14, 112)])
    b += myshkin_town(900, 860, 1.8, 1, arm=[(18, 70), (24, 116)], tilt=-6)
    b += glow(700, 520, 520, "#ffc873", .12)
    return b

ITEMS = [
    dict(name="s03_soiree_game", fn=soiree_game, part="1.XIV", para=1, alt="Nastasya Filippovna's guests sit around a table with champagne in a candlelit drawing room while a red-faced man talks and gestures.",
         focus=[[0.5, 0.55], [0.43, 0.78], [0.74, 0.62]], fx="flicker", fig=None, art_part=False),
    dict(name="s03_nastasya_speaks", fn=nastasya_speaks, part="1.XIV", para=37, alt="Tall pale Nastasya Filippovna stands in the middle of the room, her hand raised, while the prince, Ganya and the old gentlemen stare at her.",
         focus=[[0.5, 0.6], [0.49, 0.45], [0.69, 0.82]], fx="flicker", fig={"caption": "Nastasya Filippovna decides", "caption_ru": "Настасья Филипповна решает"}, art_part=False),
    dict(name="s03_rogozhin_enters", fn=rogozhin_enters, part="1.XV", para=13, alt="Rogozhin and his noisy crowd of followers burst through a wide doorway into the drawing room while the guests watch.",
         focus=[[0.5, 0.55], [0.45, 0.7], [0.86, 0.75]], fx="flicker", fig={"caption": "Rogozhin and his crowd", "caption_ru": "Рогожин и его компания"}, art_part=False),
    dict(name="s03_banknotes_fire", fn=banknotes_fire, part="1.XVI", para=52, alt="Against the blaze of a fireplace, dark figures crowd round while Nastasya Filippovna holds a packet of banknotes over the fire.",
         focus=[[0.5, 0.6], [0.5, 0.65], [0.6, 0.85]], fx="flicker", fig={"caption": "The hundred thousand in the fire", "caption_ru": "Сто тысяч в камине"}, art_part=False),
    dict(name="s03_part2_train", fn=train_leaves, part="2.I", para=1, alt="On a grey station platform Prince Myshkin stands in front of a waiting train with steam rising, about to leave Petersburg for Moscow.",
         focus=[[0.5, 0.55], [0.47, 0.82], [0.3, 0.45]], fx=None, fig=None, art_part=True),
    dict(name="s03_lebedev_villa", fn=lebedev_villa, part="2.II", para=4, alt="In June sunshine the prince walks up to Lebedev's small wooden villa with open windows, a flower garden and children on the veranda.",
         focus=[[0.5, 0.55], [0.3, 0.9], [0.56, 0.72]], fx=None, fig={"caption": "Lebedev's villa in June", "caption_ru": "Дача Лебедева в июне"}, art_part=False),
    dict(name="s03_rogozhin_stairs", fn=rogozhin_stairs, part="2.III", para=4, alt="A servant with a candle leads the prince along the dark red corridors of Rogozhin's house toward a door where a pale face waits.",
         focus=[[0.5, 0.45], [0.4, 0.85], [0.5, 0.45]], fx="flicker", fig=None, art_part=False),
    dict(name="s03_holbein_room", fn=holbein_room, part="2.III", para=39, alt="In Rogozhin's gloomy study, Rogozhin and the prince stand beneath a long dark painting over the door; a book and a garden knife lie on a table.",
         focus=[[0.5, 0.5], [0.5, 0.2], [0.72, 0.68]], fx="flicker", fig={"caption": "The picture over the door", "caption_ru": "Картина над дверью"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it["fn"]()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_s03.json", "w"), ensure_ascii=False, indent=1)
    print("ok", len(meta))

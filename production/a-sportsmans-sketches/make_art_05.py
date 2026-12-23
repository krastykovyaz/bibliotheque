#!/usr/bin/env python3
"""A Sportsman's Sketches, art group 05: XIX The Tryst, XX Hamlet of the Shchigry District, XXI Chertop-hanov and Nedopyuskin (9 pictures)."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *


# ---------------------------------------------------------------- recurring characters and helpers
def narrator(x, y, s=1.0, flip=1, sit=False, arm=None, arm2=None, gun=True, seat=None):
    """The Sportsman: green shooting coat, brown cap-less hair, gun slung."""
    b = man(0, 0, 1, 1, coat="#4d6a3c", trousers="#3b3328", hair="#6a4a2a", style="short", moust="#6a4a2a", sit=sit, arm=arm, arm2=arm2, seat=seat)
    if gun and not sit:
        b += line(-30, -250, 40, -40, "#3a2a1c", 7) + line(-30, -250, -34, -300, "#2a2a2e", 6)
    return g(b, x, y, s, flip)


def yermolai(x, y, s=1.0, flip=1, sit=False, arm=None, seat=None):
    return man(x, y, s, flip, coat="#7a5a3a", trousers="#4a3e32", hair="#5a2a1a", style="short", beard=("#5a2a1a", 36), sit=sit, arm=arm, seat=seat)


def dog(x, y, s=1.0, flip=1, col="#8a4a2a", white="#f0e8d8", lie=False):
    b = ""
    if lie:
        b += ell(0, -22, 46, 20, col) + ell(-6, -26, 18, 12, white) + ell(52, -26, 17, 14, col) + path("M60 -26 l22 6 l-4 10 l-20 -2 Z", col) + ell(40, -38, 9, 14, "#4a2a18")
        b += path("M-44 -18 C-70 -22 -78 -10 -70 0", "none", col, 8)
        return g(b, x, y, s, flip)
    for lx in (-30, -18, 24, 36):
        b += line(lx, -36, lx + 2, -2, col, 8)
    b += ell(0, -48, 44, 18, col) + ell(-6, -52, 16, 10, white) + path("M34 -50 L56 -72 L60 -62 L42 -42 Z", col)
    b += ell(62, -70, 17, 13, col) + path("M70 -70 l22 6 l-3 9 l-20 -2 Z", col) + path("M56 -78 q-10 18 -2 30", "none", "#4a2a18", 9) + circ(68, -74, 2.4, INK) + circ(92, -64, 3, INK)
    b += path("M-42 -52 C-66 -64 -72 -80 -64 -92", "none", col, 8)
    return g(b, x, y, s, flip)


def borzoi(x, y, s=1.0, flip=1, col="#d8d0c0"):
    b = ""
    for lx, d in ((-50, -6), (-34, 10), (40, -10), (56, 8)):
        b += line(lx, -50, lx + d, -2, col, 7)
    b += path("M-60 -70 C-40 -100 20 -90 50 -70 C30 -48 -30 -44 -60 -56 Z", col) + path("M44 -76 L70 -102 L80 -94 L56 -62 Z", col)
    b += ell(86, -102, 14, 9, col) + path("M92 -104 L128 -96 L92 -92 Z", col) + circ(94, -106, 2.2, INK) + path("M-58 -62 C-90 -60 -104 -42 -112 -30", "none", col, 6)
    return g(b, x, y, s, flip)


def birch(x, base, h, w=16, seed=1, leaves=True, lean=0, tone="#f1ede2"):
    r = R(seed)
    top = x + lean
    b = path(f"M{x-w/2:.0f} {base} L{top-w*.32:.0f} {base-h} L{top+w*.32:.0f} {base-h} L{x+w/2:.0f} {base} Z", tone)
    for k in range(int(h / 34)):
        yy = base - 20 - k * 34 - r.uniform(0, 14)
        xx = x + lean * (base - yy) / h
        b += rect(xx - w * .4, yy, w * r.uniform(.4, .9), 5, "#2a2624", 1, op(.8))
    if leaves:
        for _ in range(7):
            ang = r.uniform(-.9, .9)
            b += path(f"M{top:.0f} {base-h*.8:.0f} Q{top+ang*60:.0f} {base-h*.92:.0f} {top+ang*100:.0f} {base-h-20:.0f}", "none", "#4a3e34", 3)
    return b


def foliage(x, y, n, spread, seed, cols=("#6f8a3c", "#8a9a3a", "#c9a63a"), size=(26, 46)):
    r = R(seed)
    return "".join(ell(x + r.uniform(-spread, spread), y + r.uniform(-spread * .55, spread * .55), r.uniform(*size), r.uniform(*size) * .7, r.choice(cols), op(".92")) for _ in range(n))


def fern(x, y, s=1.0, seed=1, cols=("#8a3a4a", "#a8552e", "#b8803a")):
    r = R(seed)
    b = ""
    for _ in range(9):
        a = r.uniform(-1.1, 1.1)
        L = r.uniform(70, 130)
        ex, ey = math.sin(a) * L, -math.cos(a) * L
        c = r.choice(cols)
        b += path(f"M0 0 Q{ex*.3:.0f} {ey*.9:.0f} {ex:.0f} {ey:.0f}", "none", c, 6)
        for t in (.35, .55, .75):
            px, py = ex * t * .9, ey * t
            b += line(px, py, px + 22, py + 14, c, 4) + line(px, py, px - 22, py + 14, c, 4)
    return g(b, x, y, s)


def cornflowers(seed, y0, y1, n, x0=0, x1=W):
    r = R(seed)
    b = ""
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        b += line(x, y, x - 2, y + 22, "#4f6a34", 3) + circ(x, y, 6, "#5a7ac8") + circ(x, y, 2.4, "#c8d4f0")
    return b


def cloud(x, y, s, col="#f4f1ea", o=.95):
    return g(ell(0, 0, 150, 34, col) + ell(-60, -26, 80, 38, col) + ell(30, -40, 90, 46, col) + ell(90, -14, 70, 30, col), x, y, s, 1, op(o))


# ---------------------------------------------------------------- XIX The Tryst
def grove_back(seed, sunny=True, dense=7):
    """Sky with clouds and a blue patch, birch trunks and golden foliage; floor line at y~640."""
    b = vgrad(0, 0, W, 700, "#aab6bc", "#d6d8cc", "#ecdfb8")
    b += ell(1000, 120, 260, 90, "#86b2d0", op(.85)) + cloud(300, 150, 1.2, "#eef0ee") + cloud(1250, 260, 1.0, "#e4e6e4") + cloud(700, 80, .9, "#f2f2ee")
    r = R(seed)
    # far trunks (pale, hazy)
    for i in range(14):
        x = 40 + i * 118 + r.uniform(-30, 30)
        b += birch(x, 560, r.uniform(520, 700), 12, seed + i, lean=r.uniform(-14, 14), tone="#d9d9cc")
    b += foliage(800, 130, 120, 900, seed + 40, ("#8a9a5a", "#b8b268", "#c9b25a", "#7a8c58"), (30, 60))
    b += rect(0, 540, W, 360, "#9a9a48")
    b += vgrad(0, 540, W, 360, "#a8a648", "#8a7a3a", "#5a4a2c")
    b += rect(0, 540, W, 30, "#e0dcc0", 0, op(.35))
    # near trunks
    for i, x in enumerate((60, 330, 640, 1010, 1300, 1550)[:dense]):
        h = 780 + 60 * (i % 2)
        b += birch(x, 700 + 30 * (i % 3), h, 24 + 4 * (i % 3), seed + 100 + i, lean=(-1) ** i * 18)
    return b


def s19_grove():
    b = grove_back(5)
    b += foliage(120, 60, 24, 140, 71, ("#c9a63a", "#d8b84a", "#b8452c"), (30, 52)) + foliage(1330, 100, 26, 150, 72, ("#c9a63a", "#6f8a3c", "#d86a2a"), (30, 52))
    # one young tree burning red/gold in the sun
    b += birch(860, 640, 440, 14, 33, lean=6) + foliage(868, 220, 20, 90, 34, ("#c8402a", "#e08a2a", "#d8a830"), (24, 40))
    b += glow(860, 330, 260, "#ffe0a0", .45)
    # sun rays through the canopy
    for k, x in enumerate((420, 900, 1180)):
        b += path(f"M{x} 0 L{x+80} 0 L{x+330} 760 L{x+150} 760 Z", "#fff1c0", None, 0, op(.13))
    # ferns, grape coloured
    for x, y, s_, sd in ((120, 800, 1.5, 1), (520, 780, 1.1, 2), (1030, 820, 1.4, 3), (1450, 790, 1.6, 4), (780, 700, .8, 5)):
        b += fern(x, y, s_, sd)
    b += tufts(9, 700, 880, 30, "#7a6a30")
    # the narrator sits and listens, small, with his dog
    b += g(ell(0, 0, 60, 14, "#00000040"), 560, 752, 1)
    b += narrator(560, 752, .5, 1, sit=True, arm=[(24, 50), (60, 70)])
    b += dog(650, 752, .55, -1, lie=True)
    b += rooks_none()
    return b


def rooks_none():
    return ""


def reclining_viktor(x, y, s=1.0, flip=-1):
    b = limb("M40 -40 L190 -28", "#6a665a", 36) + ell(206, -26, 14, 26, INK, 'transform="rotate(8 206 -26)"')
    b += limb("M-52 -64 L50 -40", "#9a6a3a", 62)                              # bronze coat
    b += path("M-70 -90 L-30 -70 L-36 -48 Z", "#e8a8b8")                       # pink tie
    b += limb("M-40 -60 L-40 -30 L-20 -4", "#9a6a3a", 20) + circ(-20, -4, 10, SKIN)   # propped arm
    b += limb("M-30 -86 L10 -122 L-40 -128", "#9a6a3a", 20) + circ(-40, -128, 9, SKIN) + circ(-44, -134, 5, "#5a7ac8") + circ(-36, -136, 5, "#5a7ac8")  # cornflowers to his nose
    b += head(-72, -104, "#6a4a2a", "short", tilt=-10)
    b += ell(-70, -134, 34, 14, "#17121a") + rect(-102, -138, 64, 7, GOLD, 2)  # velvet cap with a gold band
    b += circ(8, -42, 7, GOLD)                                                # watch chain
    return g(b, x, y, s, flip)


def s19_akulina():
    b = grove_back(15, dense=6)
    b += glow(900, 420, 380, "#ffe0a8", .35)
    b += cornflowers(3, 700, 880, 40, 200, 1500)
    b += fern(1480, 820, 1.4, 6) + fern(90, 830, 1.5, 7) + fern(800, 660, .7, 8)
    # Akulina sits on the grass, holding out the flowers; the sportsman is hidden in the bushes at left
    b += g(ell(0, 0, 90, 16, "#00000035"), 560, 790, 1)
    b += woman(560, 790, 1.05, 1, dress="#a8503a", hair="#d8c9a0", style="scarf", sit=True, arm=[(36, 50), (80, 36)], arm2=[(20, 70), (40, 100)], tilt=-6)
    b += cornflowers(14, 780, 800, 5, 650, 700)
    b += g(ell(0, 0, 150, 16, "#00000035"), 1020, 790, 1)
    b += reclining_viktor(1130, 790, 1.15, -1)
    # leaves of the bush in front (the narrator's hiding place)
    b += foliage(60, 640, 14, 120, 77, ("#6f8a3c", "#4a6a30", "#8a9a3a"), (36, 60)) + foliage(60, 760, 10, 100, 78, ("#4a6a30", "#3a5a2c"), (36, 60))
    b += "".join(path(f"M{x} {y} q10 -16 20 0 q-10 16 -20 0 Z", c) for x, y, c in ((300, 150, "#c9a63a"), (700, 260, "#d8b84a"), (1150, 190, "#c8402a"), (1400, 330, "#d8a830"), (500, 420, "#c9a63a")))
    return b


# ---------------------------------------------------------------- XX Hamlet of the Shchigry District
def guest(x, y, s=1.0, flip=1, coat="#2b2a3a", hair=BROWN, **kw):
    return man(x, y, s, flip, coat=coat, trousers="#201d28", hair=hair, **kw)


def s20_manor():
    b = vgrad(0, 0, W, 640, "#6f7f9a", "#d8a874", "#f2cf94")
    b += glow(1250, 520, 420, "#ffd08a", .5) + cloud(300, 130, 1.2, "#e8c8a8", .8) + cloud(1100, 200, .9, "#f0d4ac", .85)
    b += hill(560, "#6a6a4a", 3, 18) + rect(0, 620, W, 280, "#7a8a48") + vgrad(0, 620, W, 280, "#8a9a50", "#5a6a38")
    b += path("M560 900 L720 640 L880 640 L1260 900 Z", "#c9b58a")                   # drive
    # the manor with a portico of columns
    b += rect(260, 380, 1080, 260, "#e8d9b0") + rect(260, 380, 1080, 16, "#cdbb90")
    b += path("M220 384 L800 250 L1380 384 Z", "#5a7a5a") + rect(560, 340, 480, 300, "#efe2bc")
    b += path("M540 346 L800 270 L1060 346 Z", "#efe2bc") + path("M580 340 L800 282 L1020 340 Z", "#cbb88c")
    for i in range(6):
        cx = 590 + i * 84
        b += rect(cx, 346, 30, 290, "#faf2d8") + rect(cx - 6, 346, 42, 12, "#e4d4a8") + rect(cx - 6, 626, 42, 12, "#e4d4a8")
    for i, wx in enumerate((300, 400, 1150, 1250)):
        b += rect(wx, 450, 56, 98, "#ffc873" if i != 1 else "#4a4450") + line(wx + 28, 450, wx + 28, 548, "#e8d9b0", 4) + glow(wx + 28, 500, 80, "#ffc873", .4)
    b += rect(560, 636, 480, 14, "#d8c8a0") + rect(520, 650, 560, 14, "#c8b890")
    b += rect(760, 520, 80, 116, "#4a3024") + rect(766, 526, 32, 104, "#6a4a30") + rect(802, 526, 32, 104, "#6a4a30")
    # old lime trees on both sides
    b += tree(120, 700, 520, "#2e2018", ("#4a6a34", "#5a7a3a", "#3a5a2c"), 11) + tree(1480, 710, 540, "#2e2018", ("#4a6a34", "#5a7a3a", "#3a5a2c"), 12)
    b += tree(40, 760, 300, "#2e2018", ("#5a7a3a", "#6a8a40"), 13)
    # carriage with horses at the left of the drive, guests in frock coats and uniforms
    b += horse(330, 790, .75, 1, "#3a2a22") + horse(180, 800, .75, 1, "#7a4a2a") + rect(380, 700, 12, 70, "#2a1a10", 0, op(.0))
    b += g(rect(-90, -150, 220, 110, "#2c3a48", 10) + circ(-60, -30, 44, "none", 'stroke="#1a1010" stroke-width="9"') + circ(90, -30, 44, "none", 'stroke="#1a1010" stroke-width="9"') + path("M-80 -150 C-80 -230 90 -230 90 -150 Z", "#1c1a1e"), 520, 810, 1)
    b += guest(700, 770, .8, 1, "#3a4a6a", style="bald") + guest(790, 745, .62, 1, "#7a2a2a", hair="#2a1a14", moust="#2a1a14") + guest(900, 740, .6, 1, "#2b2a3a", hair="#b8a888")
    b += guest(1030, 790, .85, -1, "#3a5a4a", hair="#5a3a24", beard=("#5a3a24", 34)) + guest(1130, 760, .7, -1, "#6a4a3a", style="bald")
    b += narrator(1280, 800, .88, -1, arm=[(10, 60), (24, 98)])
    return b


def lupikhin(x, y, s=1.0, flip=1):
    """Small, bilious wit: a high tuft of hair, moustache, brown frock coat, motley tie."""
    b = man(0, 0, 1, 1, coat="#7a4a2a", trousers="#2a2630", hair="#2a1a14", style="short", moust="#2a1a14", shirt="#c8453a",
            arm=[(40, 40), (74, 8)], arm2=[(-10, 60), (-40, 100)])
    b += path("M-8 -300 C6 -354 34 -350 44 -318 C30 -330 14 -320 10 -304 Z", "#2a1a14")   # tuft
    return g(b, x, y, s, flip)


def s20_lupikhin():
    b = wall("#6a5a3c", "#8a7448", "#4a3220", 640)
    b += rect(0, 330, W, 10, "#2a1a14") + rect(0, 70, W, 8, "#a8884a", 0, op(.5))
    for i, fx in enumerate((150, 700, 1450)):
        b += frame(fx, 130, 200 if i != 1 else 280, 160 if i != 1 else 190, ("#4a5a50", "#6a5a40", "#4a4a5a")[i])
    b += glow(800, 40, 520, "#ffc873", .4)
    # card tables with candles in the back
    for tx, ty, sc in ((300, 600, .8), (1320, 600, .8)):
        b += table(tx, ty, 260, 150, "#2f5a3a") + candle(tx - 30, ty, .8) + candle(tx + 60, ty - 4, .7)
        b += guest(tx - 140, ty + 150, .78 * 1, 1, "#2b2a3a", sit=True, seat="#5a3a24") if False else ""
        b += guest(tx - 190, ty + 58, .62, 1, "#7a2a2a", sit=True, seat="#5a3a24", hair="#2a1a14", moust="#2a1a14")
        b += guest(tx + 190, ty + 58, .62, -1, "#2b2a3a", sit=True, seat="#5a3a24", hair="#b8a888", style="bald")
    b += rug(800, 800, 560, "#5a2a2c")
    # the wit and the sweet one-eyed landowner
    b += lupikhin(780, 810, 1.0, 1)
    b += man(1010, 820, 1.18, -1, coat="#8aa07a", trousers="#4a4a52", hair="#c8b890", style="bald", wide=1.55, tall=.92, tilt=-8, arm=[(-30, 70), (-52, 100)], arm2=[(10, 60), (30, 90)])
    b += ell(1052, 635, 8, 3, INK, op(.7))
    b += guest(520, 830, .96, 1, "#4a5a3a", hair="#8a6a3a", moust="#8a6a3a", arm=[(12, 60), (6, 110)])    # Voinitsyn
    b += narrator(1330, 840, .98, -1, gun=False, arm=[(10, 56), (30, 90)])
    b += lamp(800, 560, 0, "#c8603c", False) if False else ""
    return b


def bed(x, y, w=380, flip=1, linen="#e6e0d0", blanket="#7a8a9a"):
    b = rect(-w / 2, -150, 20, 150, "#3a2a20") + rect(w / 2 - 20, -110, 20, 110, "#3a2a20") + rect(-w / 2, -70, w, 30, "#4a3a2c")
    b += rect(-w / 2 + 14, -96, w - 24, 34, linen, 8) + ell(-w / 2 + 70, -112, 56, 20, "#f4f0e4")
    return g(b, x, y, 1, flip)


def s20_night():
    b = rect(0, 0, W, 640, "#3c4a42") + "".join(rect(x, 0, 14, 640, "#4a5a50", 0, op(.5)) for x in range(30, W, 96))
    b += rect(0, 560, W, 14, "#2a2a22") + vgrad(0, 640, W, 260, "#241a14", "#0e0a0a")
    b += rect(0, 0, W, 900, "#0a1018", 0, op(.34))
    # window with moonlight in the middle
    b += rect(700, 110, 200, 300, "#1a2230", 4) + vgrad(710, 120, 180, 280, "#2a3a56", "#5a6e8a") + line(800, 120, 800, 400, "#1a1410", 8) + line(710, 230, 890, 230, "#1a1410", 8)
    b += ell(780, 190, 20, 20, "#e8ecf0") + glow(780, 190, 120, "#c8d8f0", .5)
    b += path("M710 400 L890 400 L1010 720 L560 720 Z", "#b8c8e8", None, 0, op(.08))
    # shadow of the nightcap thrown from the wall onto the ceiling
    b += path("M1090 190 C1060 230 1000 260 960 120 C930 60 900 30 880 0 L1020 0 C1060 50 1100 110 1090 190 Z", "#0a0a10", None, 0, op(.5))
    # beds: the narrator's on the left, the stranger's on the right
    b += bed(430, 760, 460, 1, "#dcd6c8", "#7a8a9a")
    b += g(head(0, 0, "#6a4a2a", "short", moust="#6a4a2a"), 330, 640, .8) + rect(300, 690, 340, 66, "#6a7a8a", 14) + ell(470, 696, 150, 22, "#7a8a9a")
    b += bed(1210, 760, 460, -1, "#dcd6c8", "#7a8a9a")
    ham = man(0, 0, 1, 1, coat="#e8e2d4", trousers="#e8e2d4", hair="#9a8a6a", style="short", sit=True, arm=[(-20, 90), (12, 124)], arm2=[(14, 92), (-14, 126)], shirt="#efe9dc")
    ham += path("M-24 -268 C-30 -332 4 -372 52 -390 C44 -350 38 -318 30 -272 Z", "#efe9dc") + circ(52, -390, 8, "#efe9dc")   # nightcap
    ham += path("M-100 -96 C-40 -128 60 -122 150 -100 L170 0 L-100 0 Z", "#7a8a9a") + path("M-100 -96 C-40 -128 60 -122 150 -100", "none", "#9aaaba", 6)                                            # blanket over his legs
    b += g(ham, 1220, 750, 1, -1)
    b += glow(800, 610, 360, "#ffc873", .3) + table(800, 600, 110, 120, "#2a1a14") + candle(800, 596, 1.0)
    return b


def s20_funeral():
    b = rect(0, 0, W, 700, "#4a3a2c") + vgrad(0, 0, W, 700, "#3a2c24", "#5a4636")
    # iconostasis: dark wall of golden icons, royal doors in the middle
    b += rect(330, 60, 940, 560, "#2a1c14") + rect(340, 70, 920, 540, "#4a3624")
    for r_, yy in enumerate((90, 270, 450)):
        for c, xx in enumerate(range(360, 1220, 150)):
            if r_ == 1 and 690 < xx < 900: continue
            b += rect(xx, yy, 120, 150 if r_ < 2 else 140, GOLD, 4) + rect(xx + 8, yy + 8, 104, 134 if r_ < 2 else 124, ("#5a3a2a", "#3a4a52", "#6a3a32", "#4a3a4a")[(c + r_) % 4]) + ell(xx + 60, yy + 56, 22, 26, "#c79a6a")
    b += rect(700, 280, 200, 340, GOLD, 6) + rect(712, 292, 176, 316, "#6a4a24") + line(800, 292, 800, 608, GOLD, 5)
    b += glow(800, 400, 360, "#ffc873", .35)
    b += vgrad(0, 640, W, 260, "#6a4a38", "#2a1a14") + "".join(line(0 + k * 90, 640, -300 + k * 220, 900, "#00000040", 3) for k in range(0, 14)) + line(0, 780, W, 780, "#00000040", 3)
    # open windows on both sides with young birch leaves, sunbeams across
    for wx in (20, 1330):
        b += rect(wx, 100, 250, 480, "#2a1c14", 6) + vgrad(wx + 14, 114, 222, 452, "#dfe8d0", "#f6ecc4")
        b += "".join(path(f"M{wx+20+30*i} {114+30*(i%5)} q10 40 22 70 q-6 -34 -22 -70 Z", "#7a9a3a") + ell(wx + 30 + 38 * i, 190 + 26 * (i % 4), 22, 10, "#8aaa44") for i in range(7))
        b += foliage(wx + 125, 140, 12, 110, wx, ("#8aaa44", "#6f8a3a", "#a8c050"), (22, 36))
    b += path("M20 100 L270 100 L760 900 L420 900 Z", "#fff0b8", None, 0, op(.16)) + path("M1330 100 L1580 100 L1180 900 L840 900 Z", "#fff0b8", None, 0, op(.14))
    # coffin before the royal doors on a trestle, under a faded lilac pall; three candlesticks
    b += rect(620, 690, 360, 50, "#2a1a14") + path("M600 640 L1000 640 L1040 700 L560 700 Z", "#7a6a8a") + rect(560, 700, 480, 24, "#6a5a7a") + line(800, 640, 800, 724, "#c8a84a", 5) + line(690, 670, 910, 670, "#c8a84a", 5)
    for cx in (500, 1100, 800):
        yy = 760 if cx != 800 else 560
        if cx == 800: continue
        b += rect(cx - 6, 590, 12, 170, "#b58a42") + rect(cx - 5, 560, 10, 36, "#f4efe2") + path(f"M{cx} 534 C{cx+11} 548 {cx+8} 556 {cx} 558 C{cx-8} 556 {cx-9} 546 {cx} 534 Z", "#ffd04a") + glow(cx, 550, 90, "#ffd27a", .5)
    b += rect(780, 580, 12, 140, "#b58a42", 0, op(0)) + rect(795, 586, 10, 60, "#f4efe2") + path("M800 556 C811 570 808 580 800 584 C792 580 791 570 800 556 Z", "#ffd04a") + glow(800, 575, 90, "#ffd27a", .5)
    # old clerk with a plait and a green sash, aged priest in lilac vestments
    b += man(1250, 830, 1.0, -1, coat="#5a6a58", trousers="#2a2a30", hair="#cfc9c0", style="short", arm=[(8, 60), (-20, 80)])
    b += man(470, 830, 1.04, 1, coat="#8a6aa0", trousers="#2a2a30", hair="#e8e4dc", style="bald", beard=("#e8e4dc", 40), arm=[(18, 54), (46, 60)], arm2=[(8, 64), (30, 96)])
    b += path("M450 570 C470 520 530 520 540 570 L540 740 L440 740 Z", "#e0c860", None, 0, op(.55))
    # the bereaved husband standing at her head, bowed
    b += guest(1000, 860, 1.1, 1, "#26242e", hair="#6a4a2a", tilt=14, arm=[(10, 56), (6, 100)])
    # peasants' fair heads in the sunbeam, bending
    for i, hx in enumerate((910, 1010, 1075, 330, 270)):
        b += g(head(0, 0, ("#c8a46a", "#a8845a", "#d8c08a")[i % 3], "short", beard=("#a8845a", 30) if i % 2 else None), hx, 806 + 6 * (i % 2), .8) + path(f"M{hx-34} 900 C{hx-30} 850 {hx+30} 850 {hx+34} 900 Z", ("#6a5a48", "#7a6a50", "#5a5040")[i % 3])
    b += "".join(path(f"M{x} {y} q8 -8 16 0 q-8 -2 -16 0 Z", "#1a1618", "#1a1618", 2) for x, y in ((600, 220), (1010, 180), (250, 330), (1400, 260)))   # sparrows and the swallow
    return b


# ---------------------------------------------------------------- XXI Chertop-hanov and Nedopyuskin
def chertopkhanov(x, y, s=1.0, flip=1, sit=False, **kw):
    """Little fair man, red upturned nose, long ginger moustache, Persian cap, yellow archaluk, dagger and horn."""
    b = man(0, 0, 1, 1, coat="#c9a43a", trousers="#6a5a8a", hair="#e0b86a", style="short", moust="#c8602a", sit=sit, tall=.82, **kw)
    b += path("M-26 -266 L-24 -306 L10 -332 L40 -306 L36 -270 Z" if not sit else "M-26 -250 L-24 -290 L10 -316 L40 -290 L36 -254 Z", "#9a1e3a")
    b += rect(-28, -277 if not sit else -261, 66, 12, "#2a1a14", 3)
    b += line(-20, -166, 34, -62, "#2a1a14", 4) + path("M-24 -150 q-20 40 0 70", "none", "#8a6a3a", 6)
    return g(b, x, y, s, flip)


def s21_meeting():
    b = vgrad(0, 0, W, 560, "#9ab8d0", "#d6e0d0", "#f4ecc8")
    b += cloud(1100, 130, 1.2, "#fbf8ee") + cloud(330, 210, .9, "#fbf8ee")
    b += hill(470, "#8aa060", 2, 16) + rect(0, 510, W, 390, "#a8a848") + vgrad(0, 510, W, 390, "#b8b050", "#7a7a3a")
    # the track of a dusty forest road at the left, the cart and horses
    b += path("M0 880 L0 720 C300 690 560 690 840 720 L1000 880 Z", "#d8cfa8") + tufts(4, 740, 880, 30, "#8a8238")
    # thickets: bushes on both sides, tall hazel and oak behind
    b += tree(80, 600, 520, "#2e2018", ("#4a6a34", "#5a7a3a", "#3a5a2c"), 21) + tree(1500, 610, 560, "#2e2018", ("#4a6a34", "#5a7a3a", "#3a5a2c"), 22) + tree(1330, 580, 420, "#2e2018", ("#5a7a3a", "#6a8a40"), 23)
    b += foliage(210, 640, 22, 190, 24, ("#4a6a34", "#5a7a3a", "#3a5a2c"), (36, 60)) + foliage(1360, 650, 24, 220, 25, ("#4a6a34", "#5a7a3a", "#3a5a2c"), (36, 60))
    # cart with a driver and a dozing Yermolai, dogs underfoot (left)
    cartx, carty = 330, 800
    b += g("".join(circ(wx, -46, 46, "none", 'stroke="#2a1a10" stroke-width="9"') + circ(wx, -46, 7, "#2a1a10") + line(wx, -92, wx, 0, "#2a1a10", 3) + line(wx - 46, -46, wx + 46, -46, "#2a1a10", 3) for wx in (-110, 130)) + rect(-170, -130, 380, 40, "#6a4a2c", 6) + rect(-170, -150, 380, 20, "#8a6a3c", 4), cartx, carty, 1)
    b += yermolai(cartx - 30, carty - 120, .7, 1, sit=True, arm=[(26, 60), (40, 80)]) + dog(cartx + 70, carty - 10, .6, 1, lie=True)
    b += horse(cartx + 410, carty - 10, .62, -1, "#5a3a24")
    # the sportsman has just fired, the gun is smoking; Chertop-hanov bursts in on a weedy red horse with two borzois
    b += narrator(780, 810, .96, 1, arm=[(30, 40), (58, 20)])
    b += dog(900, 810, .68, 1) + g(path("M-4 -280 q14 -26 4 -56 q-12 -26 6 -50", "none", "#ece8e0", 9, op(.5)), 780, 810, 1)
    b += borzoi(1030, 900, 1.05, -1) + borzoi(1300, 870, .95, -1, "#c8c0b0")
    hx, hy = 1160, 880
    b += horse(hx, hy, .86, -1, "#a85a2a")
    b += chertopkhanov(hx - 20, hy - 150, 1.0, -1, sit=True, arm=[(-18, 54), (-40, 76)], arm2=[(24, 40), (60, 44)])
    return b


def s21_hare():
    b = vgrad(0, 0, W, 520, "#a8c4d8", "#e0e4d0", "#f8eac0")
    b += glow(1180, 120, 520, "#fff0b8", .5) + circ(1180, 120, 50, "#fff8d8") + cloud(300, 150, 1.1, "#fbf8ee", .9)
    b += hill(450, "#7a9a5a", 6, 14) + hill(500, "#6a8a4a", 7, 12)
    # oats, rather tall already, trampled where the dogs ran
    b += rect(0, 500, W, 400, "#9aa850") + vgrad(0, 500, W, 400, "#b2b058", "#8a8e3c")
    r = R(31)
    for _ in range(420):
        x, y = r.uniform(-20, W + 20), r.uniform(520, 900)
        hh = 30 + (y - 500) * .12
        c = r.choice(["#c8bc58", "#a8a844", "#d8cc6a"])
        b += path(f"M{x:.0f} {y:.0f} Q{x+4:.0f} {y-hh/2:.0f} {x+r.uniform(-8,8):.0f} {y-hh:.0f}", "none", c, 3)
    b += path("M300 880 C500 800 800 760 1150 790 C1200 800 1180 840 1100 850 C800 860 560 880 400 900 Z", "#8a9446", None, 0, op(.7))
    b += tree(100, 540, 400, "#2e2018", ("#4a6a34", "#5a7a3a", "#3a5a2c"), 41) + foliage(150, 560, 12, 160, 42, ("#4a6a34", "#5a7a3a"), (30, 50))
    # Nedopyuskin at the forest edge on a small nag: "Go-go-go"
    b += horse(260, 600, .38, 1, "#8a8a82")
    b += man(256, 536, .32, 1, coat="#6a5a48", trousers="#4a4036", hair="#8a6a3a", style="short", sit=True, arm=[(12, 50), (24, 70)])
    # Chertop-hanov afoot among his dogs: the kill is out of the picture, he holds the trophy high
    b += borzoi(900, 790, 1.1, 1) + borzoi(1010, 860, 1.0, -1, "#c8c0b0") + dog(660, 840, .75, 1, "#5a3a24") + dog(720, 880, .7, -1, "#8a4a2a")
    b += chertopkhanov(820, 880, 1.05, 1, arm=[(18, 20), (30, -56)], arm2=[(-30, 50), (-60, 90)])
    b += ell(868, 530, 22, 10, "#c8b898", None) if False else ""
    b += horse(1360, 800, .78, -1, "#a85a2a")                                                  # his own mare, sweating, held aside
    b += narrator(1500, 740, .5, -1, gun=True)
    b += rect(0, 0, 0, 0, "none")
    return b


def poodle(x, y, s=1.0, flip=1):
    b = ""
    for lx in (-26, 24):
        b += line(lx, -34, lx, -2, "#e8e4d8", 9)
    b += ell(0, -56, 44, 30, "#f2eee4") + "".join(circ(cx, -56 + cy, 17, "#f2eee4") for cx, cy in ((-24, -6), (-4, 10), (18, -10), (30, 6), (-34, 8)))
    b += ell(54, -84, 24, 22, "#f2eee4") + ell(60, -64, 20, 12, "#ece4d4") + circ(74, -62, 6, INK) + circ(60, -92, 3, INK) + ell(36, -80, 12, 22, "#e0d8c8")
    b += circ(-48, -66, 12, "#f2eee4")
    return g(b, x, y, s, flip)


def s21_venzor():
    b = rect(0, 0, W, 680, "#d9d4c4") + rect(0, 0, W, 680, "#c8c0a8", 0, op(.3))
    # whitewash with faded blue stars, peeling in patches
    r = R(8)
    for _ in range(14):
        x, y = r.uniform(60, 1540), r.uniform(60, 560)
        b += path(f"M{x:.0f} {y-12:.0f} L{x+4:.0f} {y-3:.0f} L{x+13:.0f} {y-3:.0f} L{x+6:.0f} {y+3:.0f} L{x+9:.0f} {y+12:.0f} L{x:.0f} {y+7:.0f} L{x-9:.0f} {y+12:.0f} L{x-6:.0f} {y+3:.0f} L{x-13:.0f} {y-3:.0f} L{x-4:.0f} {y-3:.0f} Z", "#7a98c8", None, 0, op(.7))
    for _ in range(6):
        b += ell(r.uniform(100, 1500), r.uniform(80, 560), r.uniform(30, 70), r.uniform(20, 40), "#a89878", op(.6))
    # cobwebs hanging from the ceiling
    for wx in (180, 780, 1200, 1480):
        b += line(wx, 0, wx - 12, 110, "#2a2a2a", 3, op(.6)) + line(wx + 14, 0, wx + 20, 80, "#2a2a2a", 2, op(.5))
    b += vgrad(0, 680, W, 220, "#7a6a50", "#3a2c1e") + "".join(line(0, 700 + k * 36, W, 700 + k * 36, "#00000030", 3) for k in range(6))
    # window with sun, broken dim mirror in a mahogany frame, chibouks and guns in the corners
    b += rect(120, 140, 240, 320, "#2a1a14", 4) + vgrad(134, 154, 212, 292, "#cfe0e8", "#f4ecc8") + line(240, 154, 240, 446, "#2a1a14", 8) + line(134, 300, 346, 300, "#2a1a14", 8) + path("M134 446 L346 446 L720 900 L100 900 Z", "#fff0b8", None, 0, op(.16))
    b += rect(560, 150, 220, 300, "#6a2a1a", 6) + rect(574, 164, 192, 272, "#8a9a98") + path("M574 164 L660 164 L574 280 Z", "#b8c4c0", None, 0, op(.5)) + path("M640 436 L766 300 L766 436 Z", "#6a7a78", None, 0, op(.5)) + line(600, 200, 740, 400, "#444", 2)
    for gx in (1380, 1420, 1470):
        b += line(gx, 190, gx + 20, 640, "#2a1a14", 8) + line(gx - 2, 190, gx + 1, 120, "#5a3a28", 12)
    b += line(1340, 260, 1400, 640, "#6a4a24", 7) + ell(1340, 256, 14, 20, "#3a2418")
    # the table on thirteen unequal legs
    ty = 640
    b += ell(960, ty, 360, 54, "#7a5a3a") + ell(960, ty - 6, 350, 46, "#9a7448") + ell(960, ty + 28, 330, 22, "#00000030")
    for i, lx in enumerate(range(660, 1280, 48)):
        b += line(lx, ty + 28, lx + (i % 3 - 1) * 4, ty + 130 + (i % 4) * 10, "#4a3220", 8)
    b += plate(1180, ty - 6, "#b8602c", .8) + cup(760, ty - 4, .7)
    # Chertop-hanov in a greasy Bukhara robe, wide trousers and red skullcap, with his poodle Venzor
    b += poodle(560, 800, 1.5, 1)
    b += g(path("M-30 -110 L130 -110 L130 -150 L-30 -150 Z", "none"), 0, 0)
    b += g(
        man(0, 0, 1, 1, coat="#6a4a8a", trousers="#7a8a5a", hair="#e0b86a", moust="#c8602a", style="short", sit=True, tall=.9, seat="#8a6a3a", arm=[(48, 50), (88, 40)], arm2=[(40, 70), (70, 60)])
        + path("M-26 -256 C-24 -290 28 -290 30 -256 Z", "#c0202a") + rect(18, -142, 66, 8, "#c8a84a", 0, op(0)),
        900, 860, 1.05, -1)
    b += rect(652, 688, 34, 10, "#d8c08a", 3)                                    # bread on his poodle's nose
    b += narrator(250, 850, .98, 1, gun=False, arm=[(12, 58), (30, 92)])
    return b


ITEMS = [
    dict(name="s19_birch_grove", fn=s19_grove, part="XIX", para=1, alt="A September birch grove after rain, sun and cloud passing over white trunks and gold leaves; a hunter sits small among purple ferns with his dog.",
         focus=[[0.5, 0.45], [0.35, 0.75], [0.55, 0.3]], fx="leaves", fig=None, art_part=True),
    dict(name="s19_akulina_victor", fn=s19_akulina, part="XIX", para=22, alt="In the birch grove a peasant girl in a red kerchief offers cornflowers to a languid valet lying on the grass in a bronze coat and velvet cap.",
         focus=[[0.35, 0.7], [0.72, 0.7], [0.5, 0.45]], fx="leaves", fig={"caption": "Akulina and Victor in the grove", "caption_ru": "Акулина и Виктор в роще"}, art_part=False),
    dict(name="s20_manor_dinner", fn=s20_manor, part="XX", para=1, alt="Evening arrival at a rich landowner's columned manor; carriages in the drive and guests in frock coats and uniforms climbing to the portico.",
         focus=[[0.5, 0.45], [0.2, 0.85], [0.78, 0.85]], fx=None, fig=None, art_part=True),
    dict(name="s20_lupikhin", fn=s20_lupikhin, part="XX", para=7, alt="In a drawing room a small sharp-tongued man with a tuft of hair jests at a stout one-eyed landowner who shakes with laughter; card players behind.",
         focus=[[0.5, 0.65], [0.65, 0.65], [0.2, 0.55]], fx="flicker", fig={"caption": "Lupikhin the wit", "caption_ru": "Лупихин, остряк"}, art_part=False),
    dict(name="s20_night_talk", fn=s20_night, part="XX", para=51, alt="Night in a small green room with two beds: a man in a nightcap sits up and talks, his tall cap throwing a long shadow up the wall, while the narrator lies listening.",
         focus=[[0.76, 0.6], [0.5, 0.65], [0.3, 0.8]], fx="flicker", fig={"caption": "The nightcap at midnight", "caption_ru": "Колпак в полночь"}, art_part=False),
    dict(name="s20_funeral", fn=s20_funeral, part="XX", para=90, alt="A spring funeral in a small old church: coffin under a faded lilac pall before the dark icons, candles, an old priest, and open windows with young birch leaves.",
         focus=[[0.5, 0.78], [0.5, 0.35], [0.3, 0.7]], fx="flicker", fig={"caption": "Sophia's funeral in spring", "caption_ru": "Похороны Софьи весной"}, art_part=False),
    dict(name="s21_chertopkhanov_enters", fn=s21_meeting, part="XXI", para=1, alt="On a hot day in a thicket a mounted little man in a Persian cap on a gaunt red horse with two borzois bursts upon the hunters and their cart.",
         focus=[[0.74, 0.8], [0.5, 0.85], [0.22, 0.85]], fx=None, fig=None, art_part=True),
    dict(name="s21_hare_hunt", fn=s21_hare, part="XXI", para=20, alt="In the oat field Chertop-hanov, afoot among his hounds, raises his trophy and roars with triumph while his meek friend rides up on a small nag.",
         focus=[[0.52, 0.8], [0.17, 0.65], [0.85, 0.8]], fx=None, fig={"caption": "The hare in the oats", "caption_ru": "Заяц в овсах"}, art_part=False),
    dict(name="s21_venzor_lesson", fn=s21_venzor, part="XXI", para=78, alt="In a bare whitewashed room a landowner in a greasy robe and red skullcap holds a poodle's muzzle with a bread crust balanced on its nose.",
         focus=[[0.58, 0.78], [0.35, 0.8], [0.15, 0.4]], fx=None, fig={"caption": "Venzor and the bread", "caption_ru": "Вензор и корка хлеба"}, art_part=False),
]


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_05.json", "w"), ensure_ascii=False, indent=1)
    print(len(ITEMS), "pictures")

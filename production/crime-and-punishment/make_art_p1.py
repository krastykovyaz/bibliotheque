#!/usr/bin/env python3
"""Crime and Punishment, Part One: eleven pictures. Run in this folder: writes art/p1_*.svg and art_meta_p1.json."""
import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

STUCCO = ["#d9c27a", "#cdb98a", "#c9a96a", "#bfae94", "#d8c8a0"]


def hat(x, y, s=1.0, flip=1, tall=1.06, sit=False, col="#2c2824"):
    sh = (-100 - 122 * tall) if sit else (-262 * tall)
    hy = sh - 40 - 22
    return g(ell(6, hy + 4, 42, 8, col) + rect(-12, hy - 28, 36, 32, col, 6) + rect(-12, hy - 4, 36, 6, "#4a4036"), x, y, s, flip)


def tenement(x, base, w, h, col, floors=5, lit=(), seed=1, dark="#4a4450", cornice="#a8946a"):
    """a stucco house front; (x, base) = bottom-left corner."""
    r = R(seed)
    top = base - h
    b = rect(x, top, w, h, col) + rect(x - 8, top - 14, w + 16, 16, cornice) + rect(x, base - 36, w, 36, "#00000022")
    fh = (h - 60) / floors
    cols = max(2, int(w // 90))
    for f in range(floors):
        for c in range(cols):
            wx = x + (c + .5) * w / cols - 17
            wy = top + 26 + f * fh
            on = (f, c) in lit
            b += rect(wx - 4, wy - 4, 42, fh * .5 + 8, "#00000030") + rect(wx, wy, 34, fh * .5, "#ffc873" if on else dark)
            b += line(wx + 17, wy, wx + 17, wy + fh * .5, col, 3)
            if r.random() < .2:
                b += rect(wx - 6, wy + fh * .5 + 2, 46, 6, "#00000030")
    for _ in range(14):  # fallen plaster
        b += ell(x + r.uniform(10, w - 10), top + r.uniform(20, h - 50), r.uniform(8, 26), r.uniform(6, 18), "#b8a07a", op(.4))
    return b


def scaffold(x, base, w, h, col="#5a4030"):
    b = ""
    for px in range(0, int(w) + 1, 90):
        b += line(x + px, base, x + px, base - h, col, 7)
    for py in range(0, int(h), 110):
        b += line(x, base - py, x + w, base - py, col, 7) + rect(x, base - py - 8, w, 9, "#7a5a3a")
        for px in range(0, int(w) - 89, 90):
            b += line(x + px, base - py, x + px + 90, base - py - 110, col, 4)
    return b


def dust(seed, n, y0, y1, col="#e6cf9a", o=.28):
    r = R(seed)
    return "".join(ell(r.uniform(0, W), r.uniform(y0, y1), r.uniform(60, 220), r.uniform(10, 34), col, op(f"{r.uniform(.08, o):.2f}")) for _ in range(n))


def cobbles(y, seed=2, col="#7a6a5a", dark="#5a4c42"):
    r = R(seed)
    b = vgrad(0, y, W, H - y, col, dark)
    for _ in range(160):
        b += ell(r.uniform(0, W), r.uniform(y + 6, H), r.uniform(10, 26), r.uniform(3, 8), "#00000026")
    return b


def dome(x, base, s=1.0, col="#4a5a6a", gold="#e8c060"):
    b = rect(-60, -90, 120, 90, "#d0c4a8") + path("M-70 -90 C-80 -190 80 -190 70 -90 Z", col) + rect(-6, -224, 12, 40, gold) + rect(-22, -212, 44, 8, gold) + circ(0, -184, 8, gold)
    return g(b, x, base, s)


# ------------------------------------------------------------------ 1. the street in the heat
def pic_street():
    b = vgrad(0, 0, W, 560, "#e8cf94", "#f1dcae", "#f4e6c4")
    b += glow(1250, 250, 520, "#ffe9b0", .6)
    # far houses
    b += tenement(480, 600, 340, 380, STUCCO[1], 5, seed=3) + tenement(840, 600, 300, 330, STUCCO[3], 4, seed=4) + tenement(1140, 600, 460, 420, STUCCO[0], 5, seed=5)
    b += rect(0, 0, 0, 0, "none")
    b += cobbles(600)
    b += rect(0, 590, W, 14, "#8a7a62")
    # left: the tall tenement of the garret and scaffolding
    b += tenement(-40, 720, 540, 700, STUCCO[0], 5, lit=((0, 1), (2, 3)), seed=6) + scaffold(-40, 720, 420, 420) + rect(60, 540, 120, 180, "#3a281e") + rect(80, 560, 80, 160, "#241810")
    b += dust(11, 22, 380, 700) + dust(12, 8, 100, 400, "#f6e8c0", .2)
    # small figures on the street
    b += peasant(640, 640, .55, 1) + lady(720, 656, .6, -1) + clerk(930, 625, .5, -1, coat="#4a4440") + peasant(1060, 640, .55, 1, coat="#5a5a60")
    b += g(rect(-60, -50, 120, 40, "#8a6a42") + circ(-36, -6, 22, "#3a2a20") + circ(36, -6, 22, "#3a2a20") + rect(-60, -80, 120, 30, "#b8a070"), 1250, 640, .8)  # a hand-cart of bricks
    # Raskolnikov
    b += rodion(520, 800, 1.55, 1, arm=[(16, 70), (26, 118)], arm2=[(-8, 60), (0, 110)]) + hat(520, 800, 1.55, 1)
    b += ell(500, 806, 90, 10, "#00000030")
    return b


# ------------------------------------------------------------------ 2. the pawnbroker's flat from the doorway
def pic_flat():
    b = wall("#d6b24c", "#c29a34", "#7a5a3c", 640)
    b += window(1010, 160, 260, 300, ("#f6d890", "#fbe8b8"), rain=False, garden=False, curtain=None)
    # muslin curtains and geraniums
    b += path("M990 140 L1090 140 C1086 260 1070 320 1060 440 L990 440 Z", "#f4eedd", e=op(.85)) + path("M1190 140 L1290 140 L1290 440 L1210 440 C1200 320 1186 250 1190 140 Z", "#f4eedd", e=op(.85))
    for px in (1040, 1110, 1190, 1250):
        b += rect(px - 20, 440, 40, 36, "#a8503a", 3) + ell(px, 424, 30, 24, "#3f6a3a") + circ(px - 10, 410, 9, "#c8342c") + circ(px + 12, 414, 9, "#d8483c") + circ(px + 2, 396, 8, "#c8342c")
    b += glow(1140, 330, 520, "#fff0b8", .5)
    # chest of drawers, sofa, round table, icon corner
    b += rect(150, 360, 330, 300, "#7a4a2c", 6) + rect(160, 372, 310, 82, "#8a5a38", 4) + rect(160, 460, 310, 82, "#8a5a38", 4) + rect(160, 548, 310, 90, "#8a5a38", 4)
    for yy in (412, 500, 592):
        b += circ(315, yy, 8, GOLD)
    b += rect(190, 336, 250, 30, "#efe9dc", 3) + path("M240 220 L330 220 L330 330 L240 330 Z", "#4a3020") + rect(250, 230, 70, 90, "#c89a40")
    b += rect(560, 480, 380, 120, "#6a3a2a", 20) + rect(560, 400, 380, 90, "#7a4632", 18) + rect(580, 600, 20, 60, "#3a2018") + rect(900, 600, 20, 60, "#3a2018")
    b += table(1240, 520, 200, 110, "#8a5a38")
    b += rect(1160, 440, 120, 8, "#efe9dc") + ell(1210, 436, 24, 8, "#efe9dc")
    # the people: Alyona nearer the window, Rodion with the watch
    b += ell(760, 774, 140, 14, "#00000040") + alyona(820, 780, 1.95, -1, arm=[(18, 60), (44, 98)])
    b += rodion(440, 800, 1.8, 1, arm=[(30, 70), (70, 110)])
    b += hat(480, 800, 1.95, 1) if False else ""
    b += circ(540, 590, 10, "#d8d8d8") + circ(540, 590, 6, "#f0f0f0")
    # the doorway frame (we look from the door): dark jamb, lintel
    b += rect(0, 0, 70, H, "#1c110c") + rect(W - 90, 0, 90, H, "#1c110c") + rect(0, 0, W, 54, "#1c110c") + rect(70, 0, 14, H, "#4a3020", 0, op(.8)) + rect(W - 104, 0, 14, H, "#4a3020", 0, op(.8))
    b += rect(0, 840, W, 60, "#150c08")
    return b


# ------------------------------------------------------------------ 3. the tavern: Marmeladov and the student
def pic_tavern():
    b = wall("#6a4a34", "#5a3c2a", "#3a2418", 640)
    b += rect(0, 0, W, 120, "#2a1a14") + "".join(path(f"M{x} 120 Q{x+160} 40 {x+320} 120", "#241610") for x in range(-40, W, 320))
    # counter and barrels
    b += rect(980, 330, 600, 300, "#4a2e1e") + rect(980, 320, 600, 22, "#8a5a38") + "".join(rect(1000 + i * 80, 230, 56, 90, c) for i, c in enumerate(("#6a8a8a", "#a8884a", "#8a6a4a", "#7a8a70", "#a8884a", "#6a8a8a", "#8a6a4a")))
    b += ell(1100, 520, 90, 120, "#5a3a24") + ell(1100, 400, 90, 20, "#7a5232") + ell(1300, 520, 90, 120, "#5a3a24") + ell(1300, 400, 90, 20, "#7a5232")
    b += rect(1440, 330, 140, 330, "#3a2418")
    b += peasant(1410, 640, 1.05, -1, coat="#6a3a30", arm=[(14, 60), (36, 100)]) + clerk(1250, 640, 1.0, -1, coat="#5a5040")
    b += lamp(560, 250, .9) if False else glow(520, 190, 520, "#ffc873", .55) + rect(516, 100, 8, 70, "#2a1a14") + path("M480 190 L560 190 L584 250 L456 250 Z", "#c8603c") + ell(520, 252, 64, 8, "#fff0c0")
    # revellers at the left back
    b += clerk(110, 650, .95, 1, coat="#7a5a4a") + peasant(220, 650, .95, 1, coat="#4a5a50")
    b += table(250, 540, 150, 120, "#8a5a38") if False else ""
    # the central table
    b += table(700, 640, 520, 150, "#7a5230")
    b += cup(560, 634, 1.3) + cup(860, 640, 1.2)
    b += g(path("M-14 -62 L14 -62 L18 0 L-18 0 Z", "#6a8a62") + rect(-9, -86, 18, 26, "#6a8a62"), 700, 632, 1.4)  # a bottle
    b += g(ell(0, 0, 40, 10, "#d8d0b8") + path("M-34 0 C-30 -40 30 -40 34 0 Z", "#e8e0c8"), 640, 634, 1)  # a plate
    # Marmeladov (right) and Raskolnikov (left)
    b += marmeladov(1000, 850, 1.45, -1, sit=True, seat="#4a2e1e", arm=[(26, 60), (86, 82)], arm2=[(20, 60), (74, 92)])
    b += rodion(380, 850, 1.45, 1, sit=True, seat="#4a2e1e", arm=[(20, 70), (70, 98)], arm2=[(10, 62), (62, 94)])
    return b


# ------------------------------------------------------------------ 4. the Marmeladovs' room
def pic_marmeladov_room():
    b = wall("#8a7a5a", "#7a6a4c", "#3a2a20", 650)
    b += rect(0, 0, W, 70, "#4a3a2c")
    b += path("M0 0 L520 0 L440 220 L0 300 Z", "#9a8a68", e=op(.5))  # damp patch
    # a little window, night
    b += rect(1080, 150, 220, 250, "#2a1a14") + vgrad(1094, 164, 192, 222, "#1a2038", "#3a3a58") + line(1190, 164, 1190, 386, "#2a1a14", 8)
    # curtain on a string dividing the room, the inner door ajar
    b += rect(1360, 230, 170, 420, "#2a1a14") + rect(1372, 242, 146, 408, "#5a3a24") + path("M1372 242 L1440 262 L1440 650 L1372 650 Z", "#1a0e0a")
    # a chest, a tub
    b += rect(80, 480, 300, 180, "#6a4a30", 6) + rect(90, 470, 280, 18, "#8a6a42") + ell(480, 650, 80, 24, "#00000030") + rect(420, 560, 120, 92, "#7a5a3a") + ell(480, 560, 60, 14, "#4a3a28")
    # candle end on a table
    b += table(780, 560, 260, 130, "#b8a888") + candle(780, 556, 1.2) + glow(780, 460, 640, "#ffc873", .45)
    # Katerina: hands raised in despair; Marmeladov small by the door; the children huddled
    b += katerina(980, 810, 1.9, -1, arm=[(20, 20), (14, -40)], arm2=[(-4, 30), (-6, -30)])
    b += marmeladov(1250, 810, 1.5, -1, coat="#5a6050")
    b += polenka(420, 800, 1.9, 1, col="#8a7a8a") + kolya(560, 805, 1.8, 1) + lida(250, 805, 1.8, 1)
    b += rodion(150, 840, 1.0, 1) if False else ""
    b += rect(0, 840, W, 60, "#150c08")
    return b


# ------------------------------------------------------------------ 5. the garret: the letter
def pic_garret_letter():
    b = rect(0, 0, W, H, "#b89a44") + "".join(rect(x, 0, 10, H, "#a8883a", 0, op(.5)) for x in range(20, W, 80))
    # slanting ceiling
    b += path("M0 0 L1600 0 L1600 120 L0 330 Z", "#2e2018") + path("M0 330 L1600 120 L1600 140 L0 352 Z", "#00000040")
    # torn wallpaper patches and stains
    r = R(7)
    for _ in range(14):
        b += path(f"M{r.uniform(0,1500):.0f} {r.uniform(340,640):.0f} l{r.uniform(40,110):.0f} {r.uniform(-30,30):.0f} l{r.uniform(-20,20):.0f} {r.uniform(40,100):.0f} Z", "#8a6a40", e=op(.35))
    # floor
    b += vgrad(0, 700, W, 200, "#4a3220", "#1c1008") + "".join(line(x, 700, x - 120, H, "#00000050", 3) for x in range(0, W + 300, 150))
    # tiny window with grey morning light
    b += rect(1180, 270, 240, 270, "#2a1a14") + vgrad(1194, 284, 212, 242, "#c8ccd0", "#dcd8cc") + line(1300, 284, 1300, 526, "#2a1a14", 8) + line(1194, 400, 1406, 400, "#2a1a14", 8)
    b += glow(1300, 420, 560, "#fff4d8", .35)
    # the sofa (oilcloth, big, "the bed") and a little table
    b += rect(150, 520, 700, 150, "#3a2a20", 14) + rect(150, 430, 130, 110, "#4a3626", 12) + rect(170, 660, 24, 50, "#2a1a14") + rect(780, 660, 24, 50, "#2a1a14") + rect(190, 548, 620, 60, "#5a4636", 10)
    b += rect(900, 560, 200, 18, "#8a6a42") + rect(920, 578, 14, 120, "#5a3a24") + rect(1060, 578, 14, 120, "#5a3a24")
    b += g(ell(0, 0, 50, 10, "#e0dccd") + path("M-30 0 C-30 -30 30 -30 30 0 Z", "#e8e4d4"), 1000, 558, 1) + rect(1060, 534, 30, 26, "#e8e0c4") if False else ""
    b += cup(980, 560, 1.4) + rect(1040, 534, 26, 24, "#e8e0c4") + rect(1080, 536, 26, 20, "#e8e0c4")
    # a stack of dusty books in the corner
    b += rect(1450, 640, 110, 24, "#6a3a30") + rect(1460, 616, 96, 24, "#3a4a5a") + rect(1448, 592, 112, 24, "#7a6a3a")
    # Raskolnikov on the sofa, head bowed over a letter
    b += rodion(500, 700, 1.7, 1, sit=True, tilt=14, arm=[(26, 72), (92, 62)], arm2=[(20, 70), (84, 56)])
    b += path("M582 410 l56 -8 l8 62 l-60 8 Z", "#f4efe2") + line(592, 424, 630, 420, "#9a8a7a", 2) + line(594, 438, 632, 434, "#9a8a7a", 2)
    return b


# ------------------------------------------------------------------ 6. the boulevard: the girl on the bench
def pic_boulevard():
    b = vgrad(0, 0, W, 520, "#cfd6cc", "#eae6d2")
    b += hill(430, "#7a8a68", 3, 18) + hill(480, "#5e7352", 8, 22)
    for x, h, s in ((120, 640, 1), (420, 600, 2), (1050, 640, 3), (1400, 680, 4), (780, 500, 5)):
        b += tree(x, 640 if h > 620 else 600, h, seed=s, leaf=("#4c6a40", "#5a7a48", "#3c5a34"))
    b += vgrad(0, 600, W, 300, "#b8a67e", "#8a7858") + dust(21, 8, 560, 800, "#f0e0b0", .2)
    for x in range(120, W, 320):
        b += line(x, 640, x - 140, H, "#00000018", 3)
    # the bench
    b += rect(560, 560, 400, 26, "#6a4a30", 4) + rect(560, 500, 400, 20, "#6a4a30", 4) + rect(580, 584, 22, 90, "#3a2a20") + rect(920, 584, 22, 90, "#3a2a20") + rect(580, 500, 22, 84, "#3a2a20") + rect(920, 500, 22, 84, "#3a2a20")
    # the girl: slumped, tilted head, light dress, fair hair
    b += woman(790, 700, 1.15, -1, dress="#a8c0d4", hair="#e0c88a", style="long", sit=True, tilt=22, arm=[(10, 70), (4, 130)], arm2=[(0, 60), (-14, 120)])
    # the dandy behind a tree, watching
    b += tree(1240, 720, 520, seed=9, leaf=("#4c6a40", "#5a7a48", "#3c5a34"))
    b += man(1190, 700, 1.0, -1, coat="#6a6a78", trousers="#8a8a90", hair="#4a3a30", beard=("#4a3a30", 28), wide=1.2, arm=[(20, 60), (60, 110)])
    b += line(1150, 600, 1120, 690, "#2a1a14", 7)
    # the policeman and Raskolnikov
    b += officer(430, 800, 1.55, 1, arm=[(26, 70), (56, 102)])
    b += rodion(250, 820, 1.65, 1, arm=[(34, 60), (84, 96)])
    b += hat(250, 820, 1.65, 1)
    b += ell(360, 826, 200, 12, "#00000026")
    return b


# ------------------------------------------------------------------ 7. the dream: a village road (tactful, from far)
def axe(x, y, ang=0, s=1.0, col="#6a4a30", fl=1):
    """handle from (x,y) hand, up and a head at the top; ang rotates (deg)"""
    inner = line(0, 70, 0, -80, col, 9) + path("M-4 -84 L38 -96 L44 -60 L-4 -56 Z", "#8a8a90") + rect(-4, -84, 10, 28, "#5a5a60")
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({ang}) scale({s*fl} {s})">{inner}</g>'


def pic_mare_dream():
    b = vgrad(0, 0, W, 520, "#9fb2a8", "#d8d2ae", "#eed19a")
    b += glow(900, 360, 700, "#fff0c0", .45)
    b += hill(430, "#8aa070", 5, 30) + hill(500, "#6e8a5c", 9, 26)
    # white church on the hill, far, and the graveyard
    b += rect(1260, 330, 80, 100, "#e8dcc0") + path("M1250 332 L1300 282 L1350 332 Z", "#6a7a8a") + rect(1294, 256, 10, 30, "#e8c060") + circ(1299, 252, 11, "#e8c060")
    b += rect(1370, 372, 12, 60, "#c8bca0") + rect(1400, 388, 12, 44, "#c8bca0") + rect(1220, 388, 12, 44, "#c8bca0")
    # the tavern at the left: wooden, with an open door and a glow
    b += rect(40, 360, 460, 270, "#a8885a") + path("M20 366 L270 270 L520 366 Z", "#5a4a3a") + rect(90, 440, 70, 90, "#2a1a14") + rect(340, 440, 120, 100, "#2a1a14") + rect(220, 520, 56, 110, "#4a3020")
    b += glow(400, 500, 120, "#ffc873", .3)
    # the road
    b += path("M0 900 L1600 900 L1600 790 C1400 700 1100 660 1000 620 L0 700 Z", "#d8c08a") + path("M0 760 C400 720 800 700 1200 690", "none", "#c4a870", 36, op(.5))
    b += tufts(4, 700, 890, 40, "#4a6a3a")
    # the crowd: far backs, drunk and gaping, between tavern and cart
    cs = ["#a8483a", "#5a6a8a", "#7a8a4a", "#8a6a4a", "#6a4a5a"]
    for i, (dx, dy, f) in enumerate(((0, 0, 1), (46, 14, -1), (92, -6, 1), (130, 12, -1), (-48, 10, 1), (176, 4, 1), (214, 14, -1))):
        b += man(560 + dx, 716 + dy, .42, f, coat=cs[i % 5], arm=[(20, 50), (36, 20)] if i % 3 == 0 else None)
    b += peasant(470, 730, .46, 1)
    # the overloaded cart: a huge heap, wheels, a shaft; the little mare is down in the shafts (silhouettes only)
    b += rect(700, 600, 380, 60, "#7a5a3a", 4) + ell(890, 590, 220, 90, "#a8884a") + ell(870, 560, 160, 70, "#b89858")
    b += circ(760, 690, 54, "#3a2a20") + circ(760, 690, 24, "#6a4a30") + circ(1020, 690, 54, "#3a2a20") + circ(1020, 690, 24, "#6a4a30")
    b += line(1070, 640, 1250, 770, "#5a4028", 14)
    # the mare, down on her knees in the shafts, head low (dark silhouette)
    b += ell(1260, 830, 150, 12, "#00000040")
    b += f'<g transform="translate(1290 836) rotate(-16) scale(-.74 .74)">{horse(0, 0, 1, 1, "#7a6a58")}</g>'
    # Mikolka with the shaft raised, facing the mare; the red shirt
    b += man(1010, 836, 1.05, 1, coat="#a8483a", trousers="#2a2a30", beard=("#6a4a30", 40), wide=1.3, arm=[(30, -30), (50, -96)], arm2=[(20, -24), (44, -92)])
    b += line(1000, 560, 1160, 470, "#5a4028", 16)
    # the little boy running toward the mare, seen from behind, small
    b += kolya(1460, 880, 1.0, -1, col="#a8484a", arm=[(18, 40), (30, 6)])
    b += ell(1460, 884, 44, 7, "#00000030")
    b += clerk(1560, 790, .5, -1, coat="#5a5a6a", trousers="#3a3a40")
    return b


# ------------------------------------------------------------------ 8. the Haymarket at nine in the evening
def pic_haymarket():
    b = vgrad(0, 0, W, 500, "#4a4a72", "#c8788a", "#f0b468")
    b += tenement(0, 560, 380, 440, "#a8966e", 5, seed=21, lit=((1, 2), (3, 1), (2, 0))) + tenement(1220, 560, 380, 480, "#9a8a70", 5, seed=22, lit=((1, 1), (3, 3), (0, 2)))
    b += dome(800, 470, 1.4) + tenement(420, 560, 260, 300, "#b8a67e", 4, seed=23) + tenement(900, 560, 300, 330, "#aa9a76", 4, seed=24, lit=((0, 1), (2, 2)))
    b += vgrad(0, 540, W, 360, "#6a5a52", "#2e2420")
    r = R(5)
    for _ in range(100):
        b += ell(r.uniform(0, W), r.uniform(560, H), r.uniform(10, 26), r.uniform(3, 7), "#00000030")
    # stalls with awnings and lamps
    for x, c in ((220, "#a8483a"), (520, "#c8a050"), (1020, "#6a8a6a"), (1330, "#a8483a")):
        b += rect(x - 80, 560, 8, 110, "#3a2a20") + rect(x + 80, 560, 8, 110, "#3a2a20") + path(f"M{x-110} 560 L{x+110} 560 L{x+90} 520 L{x-90} 520 Z", c) + rect(x - 90, 640, 180, 40, "#6a4a30")
        b += glow(x, 600, 180, "#ffc873", .6) + circ(x, 592, 8, "#ffe9a0")
        for k in range(5):
            b += circ(x - 60 + k * 30, 632, 11, r.choice(["#c8483a", "#d8a040", "#8aa050"]))
    # barrows and onlookers, small
    for x in (350, 640, 880, 1180, 1480):
        b += peasant(x, 700 + (x % 3) * 10, .55, 1 if x % 2 else -1, coat=r.choice(["#6a6050", "#5a5a68", "#7a5a4a"])) + lady(x + 60, 712, .55, -1, dress=r.choice(["#8a4a52", "#4a5a7a", "#7a6a4a"]))
    # the huckster and his wife talk to Lizaveta; Rodion passes on the right
    b += peasant(560, 860, 1.5, 1, coat="#4a5a62", arm=[(30, 60), (70, 40)])
    b += lady(380, 860, 1.5, 1, dress="#8a5a62", arm=[(24, 60), (56, 78)])
    b += lizaveta(790, 870, 1.65, -1, arm=[(14, 70), (24, 108)])
    b += rodion(1250, 880, 1.55, 1, arm=[(10, 70), (16, 118)], arm2=[(-8, 60), (0, 110)]) + hat(1250, 880, 1.55, 1)
    return b


# ------------------------------------------------------------------ 9. the dusk gateway: the hay cart
def pic_gateway():
    b = vgrad(0, 0, W, 900, "#e8a068", "#8a6a82", "#2a2438")
    # the house front with the dark arched gateway
    b += rect(0, 0, W, H, "#b89a60") + "".join(rect(x, 40, 80, 120, "#4a4450") for x in (100, 300, 1180, 1380)) + "".join(rect(x, 260, 80, 120, "#ffc873" if x in (300, 1380) else "#4a4450") for x in (100, 300, 1180, 1380))
    b += rect(0, 0, W, 30, "#8a7648") + rect(0, 440, W, 20, "#a8946a")
    b += path("M440 900 L440 360 C440 140 1160 140 1160 360 L1160 900 Z", "#2a2028") + path("M500 900 L500 380 C500 220 1100 220 1100 380 L1100 900 Z", "#1a1218")
    # the street seen through the arch: a warm sunset
    b += path("M520 700 L520 400 C520 270 1080 270 1080 400 L1080 700 Z", "#f2a468") + glow(800, 560, 380, "#ffe0a0", .6) + rect(520, 620, 560, 80, "#6a4a42") + tenement(900, 650, 160, 200, "#7a6a7a", 3, seed=33)
    b += path("M440 900 L560 700 L1040 700 L1160 900 Z", "#7a6a5a")
    b += vgrad(0, 700, W, 200, "#6a5a4a", "#2a2018")
    b += dust(31, 8, 700, 860, "#f0d098", .22)
    # the hay cart passes through, silhouetted
    b += g(horse(0, 0, .8, 1, "#3a2418"), 980, 800, 1)
    b += g(path("M-200 -70 C-200 -230 200 -230 200 -70 Z", "#d8b858") + rect(-200, -80, 400, 40, "#8a6a3a") + circ(-120, -16, 40, "#2a1a14") + circ(120, -16, 40, "#2a1a14"), 760, 800, 1)
    b += peasant(500, 800, 1.2, 1, coat="#6a5a46")
    # Raskolnikov at the edge of the gate, going in the shadow (hat on)
    b += rodion(1260, 880, 1.6, -1, arm=[(10, 70), (16, 116)], arm2=[(-8, 60), (0, 110)]) + hat(1260, 880, 1.6, -1)
    return b


# ------------------------------------------------------------------ 10. the landing: the closed door and the bell
def room_dim():
    b = wall("#b8943c", "#a07c28", "#5a3a28", 700)
    b += rect(0, 700, W, 200, "#4a3020") + rect(0, 694, W, 10, "#2a1a10")
    return b


def pic_murder():
    b = room_dim()
    # the corner with the icon and the red lamp
    b += rect(150, 140, 150, 210, "#4a3020") + rect(165, 156, 120, 176, "#c89a40") + circ(225, 210, 30, "#7a2a20") + rect(190, 250, 70, 70, "#6a3a28")
    b += line(225, 350, 225, 380, "#3a2a20", 4) + path("M205 380 L245 380 L238 410 L212 410 Z", "#c8342c") + glow(225, 400, 240, "#ff6a3a", .55) + glow(225, 400, 80, "#ffd090", .6)
    # the chest of drawers and the bed with a coverlet
    b += rect(1180, 400, 340, 300, "#6a4028", 6) + rect(1194, 414, 312, 84, "#7a4c30", 4) + rect(1194, 508, 312, 84, "#7a4c30", 4) + rect(1194, 602, 312, 88, "#7a4c30", 4)
    b += rect(1010, 560, 160, 140, "#5a2a2a") + rect(1000, 540, 180, 40, "#7a3a38", 14)
    b += ell(800, 826, 380, 22, "#00000055")
    # Alyona: small, from behind, bowed head, in shadow
    b += alyona(700, 830, 2.15, -1, tilt=14, dress="#4a4a3c", arm=[(-8, 50), (-18, 96)], arm2=[(0, 50), (8, 96)])
    # Raskolnikov, tall, the axe raised with both arms over her
    hx, hy = 880, 330
    b += rodion(900, 860, 1.75, -1, arm=[(26, -50), (24, -120)], arm2=[(16, -40), (20, -118)])
    b += axe(857, 168, 0, 1.2, fl=-1)
    # darkness over the room and a cold light from the window
    b += rect(0, 0, W, H, "#1a0c10", 0, op(.38)) + glow(225, 400, 300, "#ff7a3a", .25)
    b += glow(1100, 200, 380, "#a8b8d0", .12)
    return b


def pic_lizaveta():
    b = room_dim()
    # the inner door frame at the back, open onto the lit stair; Lizaveta stands in the doorway
    b += rect(620, 120, 360, 590, "#e8c888") + glow(800, 420, 380, "#fff0c0", .7)
    b += rect(590, 100, 30, 610, "#2a1a14") + rect(980, 100, 30, 610, "#2a1a14") + rect(590, 80, 420, 36, "#2a1a14")
    b += rect(620, 680, 360, 20, "#7a6a50")
    b += lizaveta(800, 690, 1.5, 1, arm=[(24, 70), (50, 86)], arm2=[(10, 70), (44, 96)])
    # the big bundle in her arms
    b += ell(850, 480, 66, 54, "#a8987a") + path("M792 470 Q850 440 908 470", "none", "#7a6a50", 5)
    # the icon lamp, red glow, left
    b += rect(80, 130, 130, 190, "#4a3020") + rect(94, 146, 102, 158, "#c89a40") + circ(145, 196, 26, "#7a2a20")
    b += path("M126 330 L164 330 L158 358 L132 358 Z", "#c8342c") + glow(145, 350, 240, "#ff6a3a", .5)
    # a chair and furniture
    b += rect(1180, 420, 320, 280, "#6a4028", 6) + rect(1194, 434, 292, 120, "#7a4c30", 4) + rect(1194, 566, 292, 120, "#7a4c30", 4)
    # Raskolnikov at the left, back half to us, the axe hanging, frozen
    b += ell(380, 866, 160, 16, "#00000055")
    b += rodion(380, 860, 1.9, 1, arm=[(6, 70), (12, 130)], arm2=[(-4, 70), (6, 126)])
    b += axe(420, 700, 0, 1.0)[:0]
    b += line(404, 700, 434, 790, "#6a4a30", 9) + path("M424 780 L470 790 L462 826 L418 818 Z", "#8a8a90")
    b += ell(560, 850, 100, 10, "#00000045")
    b += rect(0, 0, W, H, "#1a0c10", 0, op(.3))
    return b


ITEMS = [
    dict(name="p1_street_heat", fn=pic_street, part="1.I", para=1, alt="A young man in a worn coat and round hat walks along a hot dusty Petersburg street past a scaffolded five-storey house at evening.",
         fig={"caption": "An exceptionally hot evening", "caption_ru": "Нестерпимая жара"}, art_part=True),
    dict(name="p1_pawnbroker_flat", fn=pic_flat, part="1.I", para=17, alt="Seen from the doorway: a small room with yellow wallpaper, geraniums and muslin curtains; the old pawnbroker faces the student holding a watch.",
         fig={"caption": "The old woman's yellow room", "caption_ru": "Жёлтая комнатка старухи"}, art_part=False),
    dict(name="p1_tavern", fn=pic_tavern, part="1.II", para=4, alt="In a low smoky tavern a drunken old clerk leans over a table talking to a thin young student; pots and a bottle between them.",
         fig={"caption": "The tavern: a chance meeting", "caption_ru": "В распивочной"}, art_part=False),
    dict(name="p1_marmeladov_room", fn=pic_marmeladov_room, part="1.II", para=47, alt="A poor bare room lit by a candle-end: a thin wife wrings her hands, three small children huddle, the drunken husband stands near the door.",
         fig={"caption": "The Marmeladovs' room", "caption_ru": "Комната Мармеладовых"}, art_part=False),
    dict(name="p1_garret_letter", fn=pic_garret_letter, part="1.III", para=38, alt="In a cupboard-like garret under a sloping ceiling with torn yellow wallpaper, a young man sits on an old sofa reading a letter by grey morning light.",
         fig={"caption": "The letter from his mother", "caption_ru": "Письмо от матери"}, art_part=False),
    dict(name="p1_boulevard", fn=pic_boulevard, part="1.IV", para=12, alt="On a sunny boulevard a drunk young girl slumps on a bench; a policeman and a student stand by, and a well-dressed man watches from behind a tree.",
         fig={"caption": "The girl on the boulevard", "caption_ru": "Девочка на бульваре"}, art_part=False),
    dict(name="p1_mare_dream", fn=pic_mare_dream, part="1.V", para=11, alt="A dream of childhood: on a village road by a tavern a crowd watches a big peasant raise a shaft over a fallen mare in an overloaded cart; a small boy runs toward her.",
         fig={"caption": "The dream of the mare", "caption_ru": "Сон о лошадке"}, art_part=False),
    dict(name="p1_haymarket", fn=pic_haymarket, part="1.V", para=66, alt="The Haymarket at dusk with lamplit stalls and a church dome; a huckster and his wife talk to tall Lizaveta while a thin student passes by.",
         fig={"caption": "The Haymarket at nine", "caption_ru": "Сенная в девять вечера"}, art_part=False),
    dict(name="p1_gateway", fn=pic_gateway, part="1.VI", para=58, alt="At sunset a thin young man in a round hat reaches a dark arched gateway as a cart heaped with hay passes through into the street's glow.",
         fig={"caption": "The gateway and the hay cart", "caption_ru": "Ворота и воз сена"}, art_part=False),
    dict(name="p1_murder", fn=pic_murder, part="1.VII", para=20, alt="In the dim yellow room by the red icon lamp the tall student raises an axe in both hands over the small old woman, who stands bowed with her back to us.",
         fig={"caption": "The blow", "caption_ru": "Удар"}, art_part=False),
    dict(name="p1_lizaveta", fn=pic_lizaveta, part="1.VII", para=26, alt="Tall gaunt Lizaveta stands in the lit open doorway with a big bundle in her arms, staring; the student stands frozen in the room with the axe hanging.",
         fig={"caption": "Lizaveta in the doorway", "caption_ru": "Лизавета в дверях"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it["fn"]()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_p1.json", "w"), ensure_ascii=False, indent=1)
    print("wrote", len(meta))

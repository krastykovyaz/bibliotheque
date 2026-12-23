#!/usr/bin/env python3
"""Yama, segment 02: chapters 1.IX - 2.I (the students at Anna Markovna's, Platonov's talk, the quarrel, the glass porch, the ruined quarter)."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

# ------------------------------------------------------------ helpers
def silh(inner, dark=.1):
    i = artlib._id(); d = dark
    return (f'<defs><filter id="{i}" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="{d} 0 0 0 .03  0 {d} 0 0 .01  0 0 {d} 0 .01  0 0 0 1 0"/></filter></defs>'
            f'<g filter="url(#{i})">{inner}</g>')

def lantern(x, y, s=1.0, lit=True):
    """A red street lantern hanging from a bracket; (x, y) = the top hook."""
    b = line(0, 0, 0, 26, "#2a1a14", 4) + rect(-24, 26, 48, 8, "#2a1a14", 3)
    b += path("M-22 34 L22 34 L28 84 L-28 84 Z", "#c0282a" if lit else "#6a3a36") + rect(-30, 84, 60, 8, "#2a1a14", 3)
    b += line(-14, 34, -18, 84, "#7a1218" if lit else "#4a2a28", 3) + line(14, 34, 18, 84, "#7a1218" if lit else "#4a2a28", 3)
    if lit: b += ell(0, 60, 10, 18, "#ffb060", op(.85))
    out = glow(x, y + 60 * s, 230 * s, "#ff4a30", .5) if lit else ""
    return out + g(b, x, y, s)

def fretwork(x0, x1, y, col, n_step=26, h=22):
    b = ""
    xx = x0
    while xx < x1 - n_step:
        b += path(f"M{xx} {y} L{xx+n_step/2:.0f} {y+h} L{xx+n_step} {y} Z", col)
        xx += n_step
    return b + rect(x0, y - 8, x1 - x0, 10, col)

def facade(x, y, w, h, wall_, trim, roof, lit_windows=(), nwin=3, shutters="#3a2a28", seed=1):
    """Low two-storey frame house, (x, y) = left foot. Windows on the upper floor."""
    b = rect(x, y - h, w, h, wall_)
    for k in range(0, w, 22): b += line(x + k, y - h, x + k, y, "#00000010", 2)
    b += path(f"M{x-24} {y-h+4} L{x+w+24} {y-h+4} L{x+w-30} {y-h-66} L{x+30} {y-h-66} Z", roof) + fretwork(x - 10, x + w + 10, y - h + 4, trim)
    gap = w / (nwin + 1)
    for i in range(nwin):
        cx = x + gap * (i + 1)
        lit = i in lit_windows
        b += rect(cx - 30, y - h + 46, 60, 74, trim) + rect(cx - 24, y - h + 52, 48, 62, "#ffc060" if lit else "#2c2a36")
        if lit: b += glow(cx, y - h + 84, 120, "#ffb050", .5)
        b += line(cx, y - h + 52, cx, y - h + 114, trim, 4) + rect(cx - 42, y - h + 50, 12, 70, shutters) + rect(cx + 30, y - h + 50, 12, 70, shutters)
    return b

def porch_steps(x, y, w=250, door_lit=True, h=230):
    """Carved porch with a canopy and three steps; x = centre, y = ground. The open door shows warm light."""
    b = rect(x - w / 2 - 20, y - 24, w + 40, 24, "#6a5a4a") + rect(x - w / 2 - 6, y - 48, w + 12, 24, "#7a6a58") + rect(x - w / 2 + 10, y - 70, w - 20, 22, "#8a7a64")
    b += rect(x - 70, y - h - 70, 140, h + 22, "#2a1a14") + rect(x - 58, y - h - 58, 116, h + 10, "#ffb858" if door_lit else "#3a2a22")
    if door_lit: b += glow(x, y - 120, 260, "#ffb050", .55)
    b += rect(x - w / 2, y - h - 90, 16, h + 66, "#4a2a24") + rect(x + w / 2 - 16, y - h - 90, 16, h + 66, "#4a2a24")
    b += path(f"M{x-w/2-30} {y-h-86} L{x+w/2+30} {y-h-86} L{x+w/2} {y-h-130} L{x-w/2} {y-h-130} Z", "#3a2a2e") + fretwork(x - w / 2, x + w / 2, y - h - 86, "#6a3a30", 22, 26)
    return b

def sky_dusk(h=520):
    return vgrad(0, 0, W, h, "#2c2850", "#8a4e66", "#e49a62")

def cobbles(y0, base="#4a3a36", seed=3):
    r = R(seed); b = vgrad(0, y0, W, H - y0, base, "#241a1c")
    for _ in range(90):
        b += ell(r.uniform(0, W), r.uniform(y0 + 10, H - 6), r.uniform(14, 44), r.uniform(4, 9), "#00000020")
    return b

def fence(x0, x1, y, h=70, col="#6a5238"):
    b = ""
    for xx in range(int(x0), int(x1), 26):
        b += path(f"M{xx} {y} L{xx} {y-h} L{xx+10} {y-h-12} L{xx+20} {y-h} L{xx+20} {y} Z", col)
    return b + rect(x0, y - h * .65, x1 - x0, 8, "#4a3826") + rect(x0, y - h * .25, x1 - x0, 8, "#4a3826")

def pane_window(x, y, w, h, sky_col):
    return rect(x, y, w, h, sky_col)

def pig(x, y, s=1.0, flip=1):
    b = ell(0, -40, 58, 34, "#d9a89a") + ell(52, -44, 26, 24, "#d9a89a") + ell(76, -38, 12, 9, "#c88a80") + path("M44 -64 L52 -84 L62 -62 Z", "#c88a80")
    for dx in (-36, -10, 22, 40): b += rect(dx - 5, -22, 10, 22, "#c88a80")
    b += path("M-58 -48 q-18 -4 -10 12", "none", "#c88a80", 5) + circ(60, -52, 3, INK)
    return g(b, x, y, s, flip)

def cat(x, y, s=1.0, flip=1, col="#3a3238"):
    b = ell(0, -20, 26, 20, col) + circ(26, -34, 14, col) + path("M18 -44 L20 -62 L28 -46 Z M30 -46 L38 -62 L40 -42 Z", col) + path("M-26 -14 q-30 -4 -22 -34", "none", col, 8)
    return g(b, x, y, s, flip)

def cart(x, y, s=1.0, flip=1):
    b = rect(-90, -90, 180, 46, "#8a6a40", 6) + rect(-100, -96, 200, 10, "#6a4a2a") + circ(-50, -28, 30, "#4a3020") + circ(-50, -28, 22, "#8a6a40") + circ(-50, -28, 6, "#4a3020")
    b += circ(50, -28, 30, "#4a3020") + circ(50, -28, 22, "#8a6a40") + circ(50, -28, 6, "#4a3020")
    b += ell(-20, -112, 40, 24, "#a8884a") + ell(30, -108, 34, 20, "#b89858") + line(90, -70, 170, -50, "#4a3020", 8)
    return g(b, x, y, s, flip)

def stool_seat(x, y, w=70, col="#4a2e1c"):
    return rect(x - w / 2, y, w, 16, col, 4) + rect(x - w / 2 + 6, y + 16, 10, 40, "#2a1a14") + rect(x + w / 2 - 16, y + 16, 10, 40, "#2a1a14")

def parlour_room(wallcol="#5a2430", stripe="#6c2e3a", floor="#2c1812"):
    b = wall(wallcol, stripe, floor, 640)
    b += rect(0, 0, W, 16, "#2a1418")
    return b

def couch(x, y, w=360, col="#5a2a3a", s=1.0):
    b = rect(-w / 2, -150, w, 100, col, 18) + rect(-w / 2 - 20, -112, 36, 82, col, 14) + rect(w / 2 - 16, -112, 36, 82, col, 14) + rect(-w / 2, -82, w, 50, "#00000022", 10)
    b += rect(-w / 2 + 10, -50, 14, 50, "#2a1a14") + rect(w / 2 - 24, -50, 14, 50, "#2a1a14")
    return g(b, x, y, s)

def round_table(x, y, w=420, cloth="#8a3a3e"):
    """y = table top."""
    return ell(x, y + 90, w * .32, 22, "#00000040") + rect(x - 18, y + 20, 36, 120, "#2a1a14") + path(f"M{x-w/2} {y} L{x+w/2} {y} L{x+w/2-6} {y+26} Q{x} {y+40} {x-w/2+6} {y+26} Z", cloth) + ell(x, y, w / 2, 24, "#a04a4a") + ell(x, y, w / 2 - 20, 17, "none", 'stroke="#d8a860" stroke-width="2" opacity=".6"')

def coffeepot(x, y, s=1.0):
    return g(path("M-22 0 L22 0 L18 -52 L-18 -52 Z", "#d9d2c2") + rect(-14, -64, 28, 12, "#cfc6b4", 3) + path("M22 -38 q26 -4 24 20 l-8 -2 q2 -12 -16 -10", "#d9d2c2") + path("M-18 -46 q-26 -8 -24 14", "none", "#d9d2c2", 6) + circ(0, -68, 5, "#a8a090"), x, y, s)

def decanter(x, y, s=1.0, col="#8a5a20"):
    return g(path("M-18 0 L18 0 L16 -50 L8 -62 L8 -86 L-8 -86 L-8 -62 L-16 -50 Z", col, None, 0, op(.9)) + rect(-10, -96, 20, 12, "#c79a4a", 3), x, y, s)

def tumbler(x, y, s=1.0, col="#e6edf2"):
    return g(path("M-12 -34 L12 -34 L9 0 L-9 0 Z", col, None, 0, op(.8)) + ell(0, -32, 12, 3, "#e8c070"), x, y, s)

# ------------------------------------------------------------ 1. 1.IX para 1: the students on Anna Markovna's porch
def porch_dusk():
    b = sky_dusk(520)
    b += hill(470, "#3a2c44", 4, 14) + ell(1260, 330, 160, 70, "#f0a874", op(.5))
    # far side of the street: low roofs and trees, lit windows
    b += tree(120, 520, 330, leaf=("#2e3a34", "#3a463a", "#27322e"), seed=4) + tree(1500, 520, 360, leaf=("#2e3a34", "#3a463a", "#27322e"), seed=5)
    b += facade(1130, 620, 420, 190, "#a48a68", "#5a3a2a", "#4a3236", lit_windows=(0, 1, 2), nwin=3, seed=2)
    b += lantern(1330, 410, .9) + lantern(1150, 430, .8)
    # Anna Markovna's house on the left
    b += facade(60, 650, 920, 250, "#c0a47c", "#5a3a2a", "#4a3032", lit_windows=(0, 2, 3), nwin=4, seed=1)
    b += lantern(110, 400, 1.0) + lantern(940, 410, .95)
    b += cobbles(640)
    b += rect(0, 640, W, 16, "#6a5a4e", 0, op(.7))
    b += porch_steps(520, 690, 250, True, 250)
    b += lantern(380, 420, 1.1)
    b += rect(1010, 360, 10, 300, "#2a2428") + rect(996, 340, 38, 30, "#ffd890") + glow(1015, 355, 200, "#ffd080", .4)
    b += simeon(520, 676, 1.12, 1)
    b += lichonin(400, 810, 1.25, 1, arm=[(30, 30), (64, -8)])
    b += yarchenko(640, 840, 1.25, -1, arm=[(10, 50), (-6, 96)])
    b += man(780, 870, 1.25, -1, coat="#3a3a42", trousers="#24242c", hair="#3a2a20", style="short", moust="#3a2a20", arm=[(10, 56), (4, 100)])
    b += glow(520, 600, 380, "#ffc070", .25)
    return b

# ------------------------------------------------------------ 2. 1.IX para 100: Platonov talks at the table
def platonov_talks():
    b = parlour_room()
    b += window(1240, 110, 190, 300, sky=("#10162a", "#262a48"), rain=False, garden=False, curtain="#6a2430")
    b += frame(240, 130, 180, 240, "#3a4a50") + frame(520, 110, 140, 180, "#4a3a40")
    b += lamp(800, 380, 1.5, "#c8603c") + line(800, 0, 800, 230, "#2a1a14", 3)
    b += rug(800, 800, 760, "#5a2a34")
    b += couch(280, 700, 320, "#5a2a3a", .95)
    b += round_table(800, 520, 520, "#6a2a34")
    b += coffeepot(900, 520, 1.3) + decanter(700, 524, 1.2) + tumbler(640, 530, 1.3) + tumbler(820, 534, 1.2, "#f0e0b0") + cup(960, 540, 1.4) + cup(740, 548, 1.3)
    b += tamara(220, 680, 1.55, 1, sit=True, seat="#5a2a3a")
    b += girl(340, 700, 1.45, 1, sit=True, seat="#5a2a3a", dress="#8a6a8a", hair="#c4944c")
    b += yarchenko(1120, 780, 1.6, -1, sit=True, seat="#4a2e1c")
    b += man(1320, 800, 1.55, -1, coat="#3a3a42", trousers="#24242c", hair="#3a2a20", style="short", moust="#3a2a20", sit=True, seat="#4a2e1c")
    b += lichonin(560, 800, 1.7, 1, sit=True, seat="#4a2e1c", arm=[(26, 40), (56, 24)])
    b += platonov(1000, 810, 1.85, -1, sit=True, seat="#4a2e1c", arm=[(-30, 50), (-70, 20)], arm2=[(-6, 70), (-34, 100)])
    b += glow(800, 480, 520, "#ffc873", .25)
    return b

# ------------------------------------------------------------ 3. 1.X para 61: Lichonin gets up to fetch the quarrellers back
def after_quarrel():
    b = parlour_room("#4a2028", "#5a2830", "#2a1612")
    b += rect(0, 0, W, 900, "#00000000")
    b += window(1260, 120, 180, 280, sky=("#0e1224", "#1e2440"), rain=False, garden=False, curtain="#5a1c28")
    # the open door to the dark corridor on the left
    b += rect(76, 220, 190, 430, "#1a0e10", 4) + rect(90, 234, 162, 416, "#0a0608")
    b += glow(170, 440, 160, "#ff8a5a", .12)
    b += lamp(1000, 420, 1.35, "#b8502c") + line(1000, 0, 1000, 280, "#2a1a14", 3)
    b += rug(820, 800, 700, "#4a2028")
    b += couch(1280, 700, 340, "#4a2030", .95)
    b += g(rect(-30, -22, 120, 44, "#efe6d2", 14) + rect(-30, -22, 120, 8, "#d8cdb6", 4), 1210, 560)
    b += round_table(700, 540, 460, "#6a2a34")
    b += decanter(630, 544, 1.2) + tumbler(780, 548, 1.3) + tumbler(700, 556, 1.2, "#f0e0b0") + cup(560, 556, 1.4) + coffeepot(840, 540, 1.2)
    b += zhenka(1300, 690, 1.5, -1, sit=True, seat="#4a2030", arm=[(0, 40), (-30, 80)])
    b += tamara(1190, 700, 1.4, -1, sit=True, seat="#4a2030")
    b += platonov(520, 800, 1.8, 1, sit=True, seat="#4a2e1c", arm=[(30, 56), (50, 90)])
    b += lichonin(330, 830, 1.85, -1, arm=[(0, 60), (-10, 110)], arm2=[(10, 60), (14, 108)])
    b += glow(800, 450, 540, "#ffb870", .2)
    return b

# ------------------------------------------------------------ 4. 1.XI para 88: through the orange glass, Yarchenko rings at Treppel's door
def glass_window_scene():
    b = rect(0, 0, W, H, "#1a0e10")
    # what lies beyond the glass: a pale dawn street, Treppel's house with its lantern, a small figure at the door
    gx0, gy0, gw, gh = 470, 70, 660, 660
    b += vgrad(gx0, gy0, gw, gh, "#f0b070", "#f6c488", "#d89860")
    b += rect(gx0, gy0 + gh - 200, gw, 200, "#c08a4c")
    b += facade(gx0 + 70, gy0 + gh - 120, 520, 220, "#d09a62", "#7a3a22", "#8a4a2c", lit_windows=(), nwin=3, shutters="#a05a30")
    b += porch_steps(gx0 + 330, gy0 + gh - 90, 200, True, 190)
    b += lantern(gx0 + 140, gy0 + 300, .9)
    b += yarchenko(gx0 + 330, gy0 + gh - 112, .55, 1)
    b += rect(gx0 - 40, gy0 + gh - 90, gw + 80, 120, "#a8763c", 0, op(.5))
    # the lead lattice of the coloured window
    for k in range(1, 4): b += line(gx0 + k * gw / 4, gy0, gx0 + k * gw / 4, gy0 + gh, "#2a1612", 10)
    for k in range(1, 5): b += line(gx0, gy0 + k * gh / 5, gx0 + gw, gy0 + k * gh / 5, "#2a1612", 10)
    cols = ["#e8802a", "#f09a3a", "#d8641e", "#f4ac4a"]
    r = R(8)
    for i in range(4):
        for j in range(5):
            b += rect(gx0 + i * gw / 4 + 6, gy0 + j * gh / 5 + 6, gw / 4 - 12, gh / 5 - 12, r.choice(cols), 0, op(f"{r.uniform(.18, .38):.2f}"))
    b += rect(gx0 - 22, gy0 - 22, gw + 44, gh + 44, "none", 0, 'stroke="#2a1612" stroke-width="30"')
    b += rect(gx0 - 60, gy0 + gh + 30, gw + 120, 22, "#3a2218")
    b += glow(gx0 + gw / 2, gy0 + gh / 2, 780, "#ff9a40", .22)
    # the hall floor, two dark figures in the foreground, one pointing
    b += rect(0, 770, W, 130, "#150a0c")
    b += silh(lichonin(380, 930, 2.1, 1, arm=[(10, 60), (14, 110)]) + platonov(1200, 940, 2.2, -1, arm=[(-34, 10), (-96, -34)], arm2=[(0, 60), (10, 110)]), .08)
    return b

# ------------------------------------------------------------ 5. 2.I para 1 (art_part): the quarter years later, a quiet outskirts
def ruined_quarter():
    b = vgrad(0, 0, W, 520, "#a9b5c0", "#d9d2c0", "#ecd9b0")
    b += hill(470, "#8a9a78", 6, 18) + hill(520, "#6e8460", 7, 14)
    # ruined house with boarded windows and a dead lantern
    b += facade(430, 690, 600, 250, "#a8946e", "#6a5a46", "#5a4a40", lit_windows=(), nwin=3, shutters="#6a5238")
    for cx in (430 + 150, 430 + 300, 430 + 450):
        b += rect(cx - 26, 690 - 250 + 50, 52, 66, "#6a4e34") + line(cx - 26, 690 - 250 + 62, cx + 26, 690 - 250 + 104, "#4a3622", 6) + line(cx - 26, 690 - 250 + 100, cx + 26, 690 - 250 + 70, "#4a3622", 6)
    b += path("M520 460 L560 440 L600 462 L590 478 L540 470 Z", "#2a2428", None, 0, op(.6))
    b += porch_steps(730, 700, 220, False, 190)
    b += rect(670, 520, 120, 130, "#3a2e28") + line(680, 530, 780, 640, "#6a5238", 8)
    b += lantern(870, 450, .95, False)
    b += path("M900 640 L960 620 L1000 700 L930 700 Z", "#8a7a64")
    # the road and kitchen gardens
    b += rect(0, 690, W, 210, "#b09468") + vgrad(0, 690, W, 210, "#b8a070", "#8a7048")
    b += path("M0 780 C500 740 1100 760 1600 730 L1600 800 C1100 840 500 800 0 840 Z", "#c8b080", None, 0, op(.5))
    b += rect(0, 650, 400, 60, "#5e7a46") + rect(1180, 650, 420, 60, "#5e7a46")
    for xx in range(20, 380, 46): b += ell(xx, 668, 20, 12, "#7a9a5a") + ell(xx + 10, 676, 16, 10, "#8aae66")
    for xx in range(1200, 1580, 52):
        b += line(xx, 700, xx, 600, "#4a6a30", 5) + circ(xx, 592, 22, "#d8a830") + circ(xx, 592, 10, "#5a3a20")
    b += fence(1060, 1600, 710, 70) + fence(0, 420, 712, 66)
    b += tree(1120, 700, 340, leaf=("#5a7a3a", "#6a8a46", "#4a6a30"), seed=9)
    b += tufts(3, 720, 880, 40, "#6a7a44")
    b += pig(560, 830, 1.3, 1) + cat(1060, 706, 1.0, -1) + cart(1400, 870, 1.5, -1)
    b += man(1200, 860, 1.6, -1, coat="#6a5a46", trousers="#3a3a3a", hair="#2a2018", style="short", moust="#2a2018", arm=[(20, 50), (40, 90)])
    b += woman(130, 860, 1.5, 1, dress="#7a6a58", hair="#5a4a40", style="bun", arm=[(20, 50), (30, 96)])
    b += glow(1250, 120, 300, "#fff0c0", .35)
    return b

ITEMS = [
    dict(name="s02_porch_dusk", fn=porch_dusk, part="1.IX", para=1, alt="At dusk the students arrive at the lit porch of Anna Markovna's house under red lanterns; the doorman waits in the doorway.",
         focus=[[0.5, 0.6], [0.2, 0.55], [0.3, 0.8]], fx=None, fig={"caption": "The students arrive at the house", "caption_ru": "Студенты у подъезда"}, art_part=False),
    dict(name="s02_platonov_talks", fn=platonov_talks, part="1.IX", para=100, alt="In a small parlour the reporter Platonov talks quietly at a table with coffee and liqueur while the students and two girls listen.",
         focus=[[0.5, 0.6], [0.62, 0.7], [0.35, 0.78]], fx="flicker", fig={"caption": "Platonov speaks at the table", "caption_ru": "Платонов говорит за столом"}, art_part=False),
    dict(name="s02_after_quarrel", fn=after_quarrel, part="1.X", para=61, alt="Late at night in the parlour Lichonin rises to go and bring back the quarrelling friends; Platonov sits dejected beside the glasses.",
         focus=[[0.5, 0.6], [0.2, 0.75], [0.35, 0.78]], fx="flicker", fig={"caption": "After the quarrel", "caption_ru": "После ссоры"}, art_part=False),
    dict(name="s02_orange_glass", fn=glass_window_scene, part="1.XI", para=88, alt="Two dark figures in the hall look through the orange stained-glass window at a small man ringing the neighbouring house's door in the dawn.",
         focus=[[0.5, 0.45], [0.5, 0.7], [0.25, 0.8]], fx=None, fig={"caption": "Through the orange glass", "caption_ru": "Сквозь оранжевое стекло"}, art_part=False),
    dict(name="s02_quarter_years_later", fn=ruined_quarter, part="2.I", para=1, alt="Years later the old Yamkas is a quiet outskirts: a shuttered house with an unlit lantern, kitchen gardens, a pig and a carter.",
         focus=[[0.5, 0.55], [0.5, 0.6], [0.8, 0.75]], fx=None, fig=None, art_part=True),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_s02.json", "w"), ensure_ascii=False, indent=1)

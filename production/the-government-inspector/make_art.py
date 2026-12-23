#!/usr/bin/env python3
"""The illustrations of The Government Inspector: art/*.svg (1600x900) and the two covers (3000x3000). Flat-colour figures (artlib), the same people look the same everywhere:
the Mayor stout, cropped grey hair, dark green uniform with a gold chain; Anna Andreyevna in rose silk; Marya Antonovna slim, fair-brown hair, white-lilac dress; Khlestakov thin, fair, a blue
fashionable coat; Osip grey-coated, dry; Bobchinsky (brown coat) and Dobchinsky (green coat) short, round, alike; the Judge heavy, dark; Zemlyanika very fat, bald; Luka Lukich thin and timid;
the Postmaster round, blue uniform; Korobkin in plum; policemen in dark blue; merchants bearded in long caftans; women of the people in head scarves.
SCENES (below) lists where every picture starts (part, unit number in tr/ = paragraph of the reading text) and is written to scenes_plan.json for build_inputs.py.
Run in this folder: it writes art/*.svg (render.py makes the PNGs)."""
import json, math, os, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *


# ---------------------------------------------------------------- the people
def mayor(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * 1.0, flip, **{**dict(coat="#2c4a3c", trousers="#23232a", hair="#8a8a86", style="short", moust="#6e6e6a", wide=1.32, tall=.98, chain=True, shirt="#efe9dc"), **k})


def anna(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s * 1.0, flip, **{**dict(dress="#c8587c", hair="#3a2a22", style="bun", wide=1.12), **k})


def marya(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s * .93, flip, **{**dict(dress="#d9d2ee", hair="#9a6a3a", style="bun"), **k})


def khlest(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * .97, flip, **{**dict(coat="#4a68a2", trousers="#cfc6b0", hair="#d8b46c", style="short", wide=.74, tall=.99, shirt="#ffffff"), **k})


def osip(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * .96, flip, **{**dict(coat="#6c6a64", trousers="#3a342e", hair="#5a4a3a", style="short", moust="#5a4a3a", wide=.95, tall=.98, shirt="#bdb59f"), **k})


def bobch(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * .8, flip, **{**dict(coat="#7a5230", trousers="#3a3028", hair="#3e2e22", style="short", wide=1.28, tall=.96), **k})


def dobch(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * .84, flip, **{**dict(coat="#4e6a46", trousers="#3a3028", hair="#6a5a40", style="short", wide=1.24, tall=.96), **k})


def judge(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * 1.03, flip, **{**dict(coat="#34344a", trousers="#222228", hair="#6a6a6a", style="short", moust="#555", wide=1.3, tall=1.03, chain=True), **k})


def zemly(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * .98, flip, **{**dict(coat="#4a3a2c", trousers="#2a2420", hair="#999", style="bald", wide=1.55, tall=.93), **k})


def khlopov(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * 1.0, flip, **{**dict(coat="#3c3c40", trousers="#2a2a2e", hair="#a89a88", style="short", wide=.68, tall=1.0, tilt=-3), **k})


def postm(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * .96, flip, **{**dict(coat="#2c3c66", trousers="#2a2a2e", hair="#cfc2a0", style="short", wide=1.2, tall=.96, chain=True), **k})


def gibner(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * 1.0, flip, **{**dict(coat="#1e1e22", trousers="#1a1a1e", hair="#8a8a8a", style="bald", wide=.8, tall=1.05), **k}) + specs(x, y, s * 1.0, flip, hy=-300, hx=17)


def korobkin(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, **{**dict(coat="#5e3a54", trousers="#26222a", hair="#5a4a40", style="short", wide=1.1, tall=1.0), **k})


def officer(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * 1.04, flip, **{**dict(coat="#2a3560", trousers="#1e1e28", hair="#3a2a22", style="short", moust="#3a2a22", wide=1.15, tall=1.02), **k})


def derzh(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * 1.12, flip, **{**dict(coat="#2a3560", trousers="#1e1e28", hair="#3a2a22", style="short", moust="#2a1c18", beard=("#2a1c18", 40), wide=1.3, tall=1.1), **k})


def merchant(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, **{**dict(coat="#4a3220", trousers="#2a2018", hair="#5a4838", style="short", beard=("#5a4838", 70), wide=1.15), **k})


def gendarme(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * 1.06, flip, **{**dict(coat="#2c5a9a", trousers="#e8e8f0", hair="#2a2018", style="short", moust="#2a2018", wide=1.0, tall=1.06), **k})


def servant(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, **{**dict(coat="#b0a898", trousers="#4a3a2e", hair="#7a5a3a", style="short", wide=.9, apron=True), **k})


def mishka(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * .8, flip, **{**dict(coat="#8a3030", trousers="#2a2420", hair="#9a7a4a", style="short", wide=.85), **k})


def peasant(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s * .94, flip, **{**dict(dress="#6e5a4a", hair="#7a6a58", style="scarf", wide=1.1), **k})


def lady(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s * .98, flip, **{**dict(dress="#6a8aa8", hair="#4a3a2a", style="bun"), **k})


def guest(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, **{**dict(coat="#3a3a4a", trousers="#2a2a30", hair="#4a3a2a", style="short", wide=1.05), **k})


UP = dict(arm=[(30, -20), (60, -90)])
UP2 = dict(arm=[(30, -20), (60, -90)], arm2=[(-30, -20), (-60, -90)])
POINT = dict(arm=[(40, 40), (100, 30)])
BREAST = dict(arm=[(18, 50), (8, 30)])
CLASP = dict(arm=[(16, 60), (44, 58)], arm2=[(-4, 60), (30, 62)])
BOW = dict(tilt=12)
SIDE = dict(arm=[(30, 56), (50, 100)])


# ---------------------------------------------------------------- things and places
def chair(x, y, s=1.0, col="#4a2e1c", flip=1):
    return g(rect(-40, -90, 80, 14, col, 5) + rect(-38, -76, 10, 76, col) + rect(28, -76, 10, 76, col) + rect(-42, -200, 12, 118, col, 5), x, y, s, flip)


def specs(x, y, s=1.0, flip=1, hy=-294, hx=17):
    return g(circ(hx, hy, 11, "none", 'stroke="#c8c8d0" stroke-width="3"') + circ(hx + 24, hy - 2, 11, "none", 'stroke="#c8c8d0" stroke-width="3"'), x, y, s, flip)


def bed(x, y, s=1.0, quilt="#7a4a3a", sheet="#d8d0be", flip=1):
    return g(rect(-180, -120, 360, 34, "#4a2e1c", 6) + rect(-190, -190, 16, 190, "#4a2e1c") + rect(174, -150, 16, 150, "#4a2e1c") + rect(-170, -150, 340, 70, sheet, 14)
             + path("M-60 -140 C-20 -170 140 -170 170 -140 L170 -86 L-60 -86 Z", quilt) + ell(-120, -154, 52, 20, "#e4dcc8"), x, y, s, flip)


def door(x, y, w, h, col="#5a3a24", open_=False):
    b = rect(x - 14, y - 14, w + 28, h + 14, "#3a2416", 4)
    if open_:
        return b + rect(x, y, w, h, "#1a1210") + path(f"M{x} {y} L{x - 70} {y + 24} L{x - 70} {y + h + 30} L{x} {y + h} Z", col)
    b += rect(x, y, w, h, col) + rect(x + 14, y + 16, w / 2 - 22, h / 2 - 26, "#00000022") + rect(x + w / 2 + 8, y + 16, w / 2 - 22, h / 2 - 26, "#00000022")
    b += rect(x + 14, y + h / 2 + 8, w / 2 - 22, h / 2 - 26, "#00000022") + rect(x + w / 2 + 8, y + h / 2 + 8, w / 2 - 22, h / 2 - 26, "#00000022") + circ(x + w - 20, y + h / 2, 7, GOLD)
    return b


def paper(x, y, w, h, rot=0, col="#f1ead6", seal=False):
    b = rect(-w / 2, -h / 2, w, h, col, 3) + "".join(line(-w / 2 + 10, -h / 2 + 14 + i * 12, w / 2 - 10 - (i % 3) * 14, -h / 2 + 14 + i * 12, "#6a5a3a", 2) for i in range(max(1, int(h / 12) - 1)))
    if seal:
        b += circ(0, h / 2 - 4, 12, "#a02828")
    return f'<g transform="translate({x} {y}) rotate({rot})">{b}</g>'


def bottle(x, y, col="#2a3a2a"):
    return g(rect(-12, -70, 24, 70, col, 4) + rect(-8, -94, 16, 28, col), x, y, 1)


def tray(x, y, s=1.0):
    return g(ell(0, 0, 80, 16, "#c9c9d2") + ell(0, -4, 66, 10, "#e4e4ec") + ell(-20, -14, 20, 10, "#b8602c") + ell(18, -14, 18, 9, "#c89048"), x, y, s)


def money(x, y, s=1.0):
    return g(rect(-30, -8, 60, 30, "#8aa070", 2) + rect(-22, -18, 60, 30, "#a8b888", 2, 'transform="rotate(-6)"') + circ(0, 4, 8, "#e8e0b0"), x, y, s)


def room(kind="mayor", lit=False, night=False, win=True, seed=1, wx=1180):
    """The Mayor's house (kind mayor), the inn room (inn), a bare passage (hall)."""
    if kind == "inn":
        b = wall("#7a6c52", "#6a5c44", "#3a2a1c", 640)
        b += window(1160, 120, 240, 300, ("#8a929a", "#b8bcbc"), rain=False, seed=seed, curtain=None, garden=False)
        b += rect(110, 540, 120, 110, "#4a3a2a") + glow(800, 430, 560, "#ffc873", .22 if lit else .12)
        return b
    sky_ = ("#0e1230", "#2a2c58") if night else ("#aebcc8", "#dce0dc")
    b = wall("#a8946c", "#947f58", "#4a3020", 650)
    if win:
        b += window(wx, 110, 280, 340, sky_, rain=False, seed=seed, curtain="#7a2c3a", garden=not night)
    b += frame(380, 150, 170, 210, "#5a4a60") + frame(640, 170, 130, 100, "#4a5a50") + rug(780, 850, 720, "#6a2a30")
    if lit or night:
        b += glow(780, 440, 650, "#ffc873", .32)
    return b


def curtain_drop():
    return ""


def S(fn, *a, **k):
    return lambda: fn(*a, **k)


def row(fns, x0, dx, y, s=1.5, flip=1):
    return "".join(f(x0 + i * dx, y, s, flip) for i, f in enumerate(fns))


# ---------------------------------------------------------------- the scenes
def mirror_scene():
    b = vgrad(0, 0, W, H, "#1e2236", "#32283a") + glow(800, 420, 700, "#e8c880", .28)
    b += g(path("M-210 0 C-250 -300 -230 -520 -110 -600 C-40 -640 40 -640 110 -600 C230 -520 250 -300 210 0 Z", GOLD) + path("M-176 -20 C-210 -300 -196 -496 -96 -566 C-40 -600 40 -600 96 -566 C196 -496 210 -300 176 -20 Z", "#b8c4d0")
           + path("M-176 -20 C-210 -300 -196 -496 -96 -566 C-40 -600 40 -600 96 -566 C196 -496 210 -300 176 -20 Z", "#6a7c90", e=op(.25)), 800, 800, 1.1)
    # the crooked face in the mirror
    b += g(ell(0, -300, 100, 130, "#e4b89a") + path("M-70 -330 L-30 -350", "none", INK, 8) + path("M30 -350 L80 -320", "none", INK, 8) + circ(-40, -318, 10, INK) + circ(52, -330, 10, INK)
           + path("M-10 -300 L-24 -250 L10 -246", "none", "#b88060", 6) + path("M-60 -220 Q0 -170 70 -250", "none", "#8a3030", 10) + path("M-100 -380 Q0 -460 100 -390", "none", "#5a3a24", 26), 800, 800, 1.1)
    b += rect(200, 780, 1200, 20, "#00000044") + candle(330, 800, 1.3) + candle(1270, 800, 1.3)
    return b


def actors_scene():
    b = vgrad(0, 0, W, H, "#241418", "#4a2230") + "".join(path(f"M{x} 0 C{x + 60} 300 {x - 40} 600 {x + 30} 900", "none", "#2a0e16", 40, op(.5)) for x in range(0, 1700, 120))
    b += rect(0, 0, 340, H, "#6a1c2c") + rect(1260, 0, 340, H, "#6a1c2c") + "".join(path(f"M{x} 0 C{x + 30} 300 {x - 20} 600 {x + 10} 900", "none", "#8a2c40", 14) for x in (40, 110, 180, 250, 1330, 1400, 1470, 1540))
    b += rect(0, 0, W, 90, "#8a2234") + rect(0, 80, W, 14, GOLD) + rect(0, 760, W, 140, "#3a2418") + glow(800, 780, 600, "#ffd890", .45)
    b += "".join(g(ell(0, 0, 14, 10, "#ffe8a8") + rect(-8, 0, 16, 30, "#8a6a30"), x, 770, 1) for x in range(380, 1250, 120))
    b += khlest(560, 770, 1.4, 1, **UP) + mayor(860, 770, 1.45, -1, **BREAST) + anna(1100, 770, 1.35, -1) + marya(360, 770, 1.35, 1)
    return b


def officials():
    b = room("mayor") + door(120, 330, 190, 340) + g(table(0, 0, 420, 150, "#7a5a3a"), 780, 640, 1.0)
    b += mayor(660, 900, 1.8, 1, **POINT) + judge(960, 900, 1.65, -1) + zemly(1130, 900, 1.6, -1) + khlopov(1290, 900, 1.6, -1) + gibner(1440, 900, 1.6, -1, ) + officer(480, 900, 1.6, 1)
    return b


def letter_read():
    b = room("mayor", lit=True) + mayor(640, 900, 1.9, 1, arm=[(30, 40), (60, 20)]) + paper(870, 560, 150, 190, -8) + zemly(1050, 900, 1.55, -1) + judge(1230, 900, 1.6, -1) + khlopov(1410, 900, 1.55, -1)
    return b


def hospital_caps():
    b = room("mayor") + mayor(560, 900, 1.8, 1, **POINT) + zemly(960, 900, 1.65, -1, tilt=5) + gibner(1230, 900, 1.65, -1) + g(
        path("M-34 0 Q0 -50 34 0 Z", "#f4f0e4") + rect(-34, -4, 68, 10, "#e0dccc"), 1000, 470, 1.4)
    return b


def court_geese():
    b = room("mayor") + mayor(560, 900, 1.8, 1, **POINT) + judge(960, 900, 1.7, -1, **BREAST)
    b += g(ell(0, -30, 54, 28, "#f2f2ee") + path("M40 -40 C70 -80 80 -110 60 -130 L50 -126 C60 -100 50 -80 30 -56 Z", "#f2f2ee") + path("M62 -128 L82 -122 L62 -118 Z", "#e0a030")
           + path("M-50 -40 L-90 -60 L-60 -20 Z", "#e6e6e0") + line(-14, -10, -14, 18, "#e0a030", 5) + line(14, -10, 14, 18, "#e0a030", 5), 1330, 880, 1.5)
    b += g(ell(0, -22, 40, 20, "#f2f2ee") + path("M30 -30 C52 -58 60 -80 44 -96 L36 -92 C44 -72 38 -58 22 -40 Z", "#f2f2ee"), 1440, 870, 1.2)
    return b


def teachers():
    b = room("mayor") + mayor(520, 900, 1.8, 1, **POINT) + khlopov(900, 900, 1.65, -1, **CLASP) + officer(1140, 900, 1.6, -1) + postm(1330, 900, 1.6, -1)
    b += g(path("M-30 0 L30 0 L18 -60 L-18 -60 Z", "#6a4a2a") + rect(-34, -66, 68, 14, "#8a6a3a"), 1080, 520, 1.2)
    return b


def postmaster_news():
    b = room("mayor") + postm(1100, 900, 1.8, -1, **UP) + mayor(600, 900, 1.8, 1, **BREAST) + judge(850, 900, 1.65, 1) + zemly(420, 900, 1.6, 1) + khlopov(1370, 900, 1.6, -1)
    return b


def twins_burst():
    b = room("mayor", lit=True) + door(120, 330, 190, 340, open_=True) + bobch(420, 900, 1.9, 1, **UP2) + dobch(600, 900, 1.9, 1, **UP2) + mayor(980, 900, 1.8, -1, arm=[(-30, 40), (-60, 20)]) + judge(1180, 900, 1.65, -1) + zemly(1360, 900, 1.6, -1)
    return b


def inspector_inn():
    b = room("mayor") + mayor(780, 900, 1.9, 1, arm=[(18, 20), (8, -40)], arm2=[(-18, 20), (-8, -40)], tilt=-6) + judge(480, 900, 1.65, 1) + zemly(1100, 900, 1.6, -1) + khlopov(1300, 900, 1.6, -1) + bobch(1450, 900, 1.5, -1)
    return b


def mayor_constable():
    b = room("mayor") + mayor(700, 900, 1.9, 1, arm=[(18, 20), (8, -40)]) + officer(1060, 900, 1.7, -1, coat="#3a4a5a") + bobch(1280, 900, 1.5, -1, **UP) + dobch(1440, 900, 1.5, -1)
    return b


def hat_box():
    b = room("mayor") + mayor(640, 900, 1.9, 1, **POINT) + officer(1000, 900, 1.7, -1, **BREAST)
    b += g(rect(-60, -50, 120, 50, "#e8dcc0", 4) + rect(-44, -64, 88, 14, "#d0c4a4", 3) + path("M-60 -50 L-60 -2", "none", "#b8a880", 3), 1250, 640, 1.2) + g(rect(-50, -30, 100, 30, "#2a2a30", 4) + ell(0, -34, 50, 8, "#1a1a20"), 1340, 770, 1.4)
    return b


def women_burst():
    b = room("mayor", lit=True) + door(120, 330, 190, 340, open_=True) + anna(420, 900, 1.85, 1, **UP2) + marya(640, 900, 1.8, 1, **UP) + mayor(1100, 900, 1.9, -1, arm=[(-18, 40), (-30, 60)])
    return b


def lying_osip(x, y):
    """Osip on his back across the bed: (x, y) = the middle of the bed top."""
    return (path(f"M{x-110} {y} C{x-60} {y-50} {x+60} {y-50} {x+120} {y-10} L{x+120} {y+20} L{x-110} {y+20} Z", "#6c6a64") + circ(x - 140, y - 12, 26, SKIN) + path(f"M{x-166} {y-20} Q{x-140} {y-60} {x-112} {y-24} Z", "#5a4a3a")
            + path(f"M{x+110} {y-8} L{x+170} {y-30} L{x+176} {y-6} L{x+116} {y+14} Z", "#3a342e") + ell(x + 184, y - 14, 18, 10, INK))


def inn_room_osip():
    b = room("inn") + bed(450, 800, 1.5) + lying_osip(450, 650) + g(table(0, 0, 360, 130, "#6a4a30"), 1050, 690, 1.0) + bottle(1110, 690, "#3a4a3a")
    b += g(rect(-60, -50, 120, 50, "#6a4a2a", 4) + rect(-60, -50, 120, 8, "#8a6a3a") + circ(0, -30, 6, GOLD), 1330, 880, 1.2) + g(ell(0, 0, 40, 10, "#2a2018") + path("M-30 0 L-26 -50 L30 -50 L38 0 Z", "#3a2a1c"), 880, 890, 1.3)
    return b


def inn_khlest_osip():
    b = room("inn", lit=True) + bed(300, 800, 1.4) + g(table(0, 0, 360, 130, "#6a4a30"), 1050, 690, 1.0) + bottle(1110, 690, "#3a4a3a") + khlest(760, 900, 1.9, 1, **UP) + osip(1180, 900, 1.8, -1, arm=[(-20, 50), (-40, 90)])
    return b


def inn_servant():
    b = room("inn") + g(table(0, 0, 360, 130, "#6a4a30"), 1000, 690, 1.0) + khlest(640, 900, 1.9, 1, **POINT) + servant(1120, 900, 1.8, -1) + osip(1400, 900, 1.6, -1, )
    return b


def dinner_soup():
    b = room("inn", lit=True) + g(table(0, 0, 440, 140, "#e9e2d0"), 760, 680, 1.0) + plate(700, 680, "#8a6a3a", .9) + plate(840, 680, "#6a5a3a", .9) + khlest(480, 900, 1.9, 1, arm=[(20, 20), (40, -50)], arm2=[(-10, 50), (10, 70)]) + servant(1180, 900, 1.8, -1, **POINT) + osip(1400, 900, 1.6, -1)
    return b


def khlest_afraid():
    b = room("inn") + door(1260, 360, 170, 320, open_=True) + khlest(520, 900, 1.9, 1, arm=[(20, 40), (4, 20)], tilt=-8) + g(table(0, 0, 360, 130, "#6a4a30"), 900, 690, 1.0) + glow(800, 400, 400, "#ffc873", .15)
    return b


def mayor_meets():
    b = room("inn", lit=True) + khlest(520, 900, 1.9, 1, arm=[(20, 40), (4, 20)], tilt=-6) + mayor(1000, 900, 1.9, -1, arm=[(-18, 50), (-8, 30)], tilt=6) + dobch(1250, 900, 1.6, -1, **BOW) + door(1450, 380, 130, 300, open_=True)
    return b


def mayor_money():
    b = room("inn", lit=True) + khlest(500, 900, 1.9, 1, **POINT) + mayor(940, 900, 1.9, -1, arm=[(-30, 30), (-60, 20)]) + money(780, 640, 1.4) + dobch(1250, 900, 1.6, -1) + door(1450, 380, 130, 300, open_=True)
    b += bobch(1480, 820, .9, -1)
    return b


def bill_osip():
    b = room("inn", lit=True) + khlest(480, 900, 1.9, 1, **BREAST) + servant(900, 900, 1.8, -1, arm=[(-20, 40), (-50, 20)]) + paper(740, 600, 90, 130, 6) + osip(1130, 900, 1.8, -1) + mayor(1380, 900, 1.6, -1)
    return b


def door_falls():
    b = room("inn", lit=True) + khlest(440, 900, 1.8, 1, **UP) + mayor(780, 900, 1.8, 1, arm=[(30, 40), (50, 30)]) + dobch(1000, 900, 1.7, -1, arm=[(-20, 50), (-40, 60)]) + g(door(0, 0, 170, 320, "#5a3a24", True), 1400, 380, 1.0)
    b += bobch(1280, 880, 1.7, -1, tilt=-70)
    return b


def women_window():
    b = room("mayor", lit=True) + anna(580, 900, 1.9, 1, arm=[(30, 40), (70, 20)]) + marya(820, 900, 1.8, 1, arm=[(26, 40), (60, 24)]) + window(1100, 110, 280, 340, ("#aebcc8", "#dce0dc"), rain=False)
    return b


def dobch_note():
    b = room("mayor", lit=True) + dobch(560, 900, 1.9, 1, arm=[(30, 40), (60, 20)]) + paper(790, 600, 90, 120, 8) + anna(980, 900, 1.8, -1, **BREAST) + marya(1220, 900, 1.7, -1) + chair(1420, 900, 1.2)
    return b


def mishka_sweeps():
    b = room("mayor") + mishka(520, 900, 1.9, 1, arm=[(20, 50), (40, 90)]) + g(line(-4, -130, 8, 0, "#8a6a3a", 8) + path("M-30 0 L22 0 L18 -20 L-26 -20 Z", "#c8b070"), 640, 900, 1.4) + osip(1000, 900, 1.8, -1) + g(rect(-60, -50, 120, 50, "#6a4a2a", 4) + circ(0, -30, 6, GOLD), 1260, 880, 1.2) + mishka(1200, 900, 1.6, -1)
    return b


def inspection_tour():
    b = room("mayor") + khlest(560, 900, 1.9, 1, arm=[(30, 40), (60, 30)]) + mayor(820, 900, 1.8, 1, **BOW) + zemly(1050, 900, 1.6, -1) + khlopov(1230, 900, 1.55, -1) + bobch(1380, 900, 1.4, -1) + dobch(1470, 900, 1.4, -1)
    return b


def ladies_meet():
    b = room("mayor", lit=True) + khlest(560, 900, 1.9, 1, tilt=10, arm=[(20, 50), (10, 30)]) + anna(780, 900, 1.8, -1, **BREAST) + marya(990, 900, 1.75, -1) + mayor(1280, 900, 1.75, -1)
    return b


def khlest_boasts():
    b = room("mayor", lit=True) + khlest(620, 900, 1.95, 1, **UP) + anna(960, 900, 1.8, -1, **BREAST) + marya(1160, 900, 1.7, -1) + mayor(1380, 900, 1.7, -1)
    b += g(rect(-40, -60, 80, 60, "#3a5a8a", 3) + path("M-40 -60 L0 -90 L40 -60 Z", "#4a6a9a"), 440, 640, 1.2)
    return b


def watermelon_boast():
    b = room("mayor", lit=True) + khlest(520, 900, 1.95, 1, arm=[(40, -10), (90, -90)], arm2=[(-30, -20), (-60, -70)]) + mayor(980, 900, 1.8, -1, tilt=-6, arm=[(-18, 50), (-8, 30)]) + zemly(1180, 900, 1.6, -1, tilt=-6) + khlopov(1340, 900, 1.55, -1, tilt=-6)
    b += g(ell(0, -80, 70, 60, "#4a8a3a") + path("M-60 -80 Q0 -140 60 -80", "none", "#2a5a2a", 8) + path("M-50 -50 Q0 -110 50 -50", "none", "#2a5a2a", 8) + rect(-6, -150, 12, 14, "#4a3a2a"), 760, 640, 1.3)
    return b


def twins_admire():
    b = room("mayor", lit=True) + bobch(500, 900, 1.9, 1, **UP) + dobch(720, 900, 1.85, 1) + anna(1030, 900, 1.75, -1) + marya(1230, 900, 1.65, -1)
    return b


def mayor_doubts():
    b = room("mayor", lit=True) + mayor(560, 900, 1.9, 1, arm=[(18, 20), (8, -40)], tilt=-6) + anna(900, 900, 1.8, -1, **BREAST) + marya(1120, 900, 1.7, -1) + bobch(1330, 900, 1.5, -1) + dobch(1460, 900, 1.5, -1)
    return b


def osip_asked():
    b = room("mayor", lit=True) + osip(520, 900, 1.9, 1, arm=[(20, 50), (30, 90)]) + anna(850, 900, 1.8, -1, **POINT) + mayor(1100, 900, 1.8, -1, arm=[(-18, 40), (-8, 30)]) + marya(1320, 900, 1.65, -1) + money(700, 620, 1.1)
    return b


def officials_tiptoe():
    b = room("mayor") + judge(520, 900, 1.65, 1, tilt=8) + zemly(760, 900, 1.6, 1, tilt=8) + postm(990, 900, 1.6, 1, tilt=8) + khlopov(1180, 900, 1.6, 1, tilt=8) + bobch(1330, 900, 1.35, 1, tilt=8) + dobch(1440, 900, 1.35, 1, tilt=8)
    b += door(120, 330, 190, 340)
    return b


def judge_bribe():
    b = room("mayor", lit=True) + khlest(560, 900, 1.9, 1, **POINT) + judge(980, 900, 1.8, -1, arm=[(-30, 30), (-70, 20)]) + g(table(0, 0, 340, 130, "#7a5a3a"), 800, 690, 1.0) + money(760, 600, 1.0)
    return b


def postmaster_bribe():
    b = room("mayor", lit=True) + khlest(520, 900, 1.9, 1, arm=[(30, 40), (60, 20)]) + postm(980, 900, 1.8, -1, **BOW) + g(table(0, 0, 340, 130, "#7a5a3a"), 800, 690, 1.0) + paper(830, 600, 100, 80, 4, seal=True)
    return b


def khlopov_cigar():
    b = room("mayor", lit=True) + khlest(520, 900, 1.9, 1, arm=[(30, 40), (60, 30)]) + khlopov(960, 900, 1.8, -1, **CLASP, tilt=6) + line(640, 430, 690, 420, "#e8dcc0", 6)
    return b


def zemly_bribe():
    b = room("mayor", lit=True) + khlest(520, 900, 1.9, 1, **POINT) + zemly(980, 900, 1.8, -1, **BOW) + g(table(0, 0, 340, 130, "#7a5a3a"), 800, 690, 1.0) + money(800, 600, 1.0)
    return b


def twins_request():
    b = room("mayor", lit=True) + khlest(480, 900, 1.9, 1, arm=[(30, 40), (60, 20)]) + bobch(900, 900, 1.8, -1, **UP) + dobch(1180, 900, 1.8, -1, **BREAST)
    return b


def khlest_writes():
    b = room("mayor", lit=True) + g(table(0, 0, 440, 150, "#7a5a3a"), 760, 700, 1.0) + khlest(560, 900, 1.9, 1, arm=[(30, 50), (60, 40)], sit=False) + paper(780, 620, 120, 150, -4) + osip(1100, 900, 1.8, -1, arm=[(-20, 40), (-40, 60)]) + candle(900, 650, 1.1)
    return b


def merchants_gifts():
    b = room("mayor", lit=True) + khlest(480, 900, 1.9, 1, arm=[(30, 40), (60, 20)]) + merchant(850, 900, 1.8, -1, **BOW, coat="#4a3220") + merchant(1060, 900, 1.8, -1, coat="#2e3a4a") + merchant(1260, 900, 1.8, -1, coat="#5a3a2a") + tray(700, 640, 1.0)
    b += g(rect(-34, -50, 68, 50, "#8a6a3a", 3) + rect(-34, -50, 68, 8, "#aa8a4a"), 1400, 900, 1.2)
    return b


def women_petition():
    b = room("mayor", lit=True) + khlest(500, 900, 1.9, 1, arm=[(30, 40), (60, 20)]) + peasant(900, 900, 1.8, -1, **UP) + peasant(1130, 900, 1.8, -1, dress="#5a6a5a", arm=[(-30, 40), (-60, 20)]) + window(1250, 110, 240, 300, ("#aebcc8", "#dce0dc"), rain=False)
    return b


def marya_khlest():
    b = room("mayor", lit=True) + khlest(600, 900, 1.95, 1, arm=[(30, 40), (70, 20)]) + marya(1000, 900, 1.9, -1, **BREAST) + window(1200, 110, 240, 300, ("#9cb4d0", "#dce0dc"), rain=False)
    return b


def anna_catches():
    b = room("mayor", lit=True) + khlest(560, 900, 1.9, 1, tilt=-4, arm=[(18, 50), (8, 30)]) + anna(960, 900, 1.9, -1, **POINT) + marya(1320, 900, 1.7, -1, arm=[(-20, 50), (-10, 30)])
    return b


def proposal():
    b = room("mayor", lit=True) + khlest(640, 900, 1.9, 1, arm=[(20, 50), (40, 70)], tilt=0) + marya(820, 900, 1.8, -1, **BREAST) + anna(1060, 900, 1.8, -1, **UP) + mayor(1330, 900, 1.8, -1, **BOW)
    return b


def departure_room():
    b = room("mayor", lit=True) + khlest(560, 900, 1.9, 1, arm=[(30, 40), (60, 30)]) + mayor(900, 900, 1.8, -1, arm=[(-30, 30), (-60, 20)]) + osip(1180, 900, 1.7, -1) + anna(1380, 900, 1.6, -1) + money(740, 640, 1.2)
    return b


def mayor_dreams():
    b = room("mayor", lit=True) + mayor(560, 900, 1.9, 1, arm=[(30, -10), (70, -70)]) + anna(920, 900, 1.85, -1, **UP) + marya(1200, 900, 1.7, -1)
    b += g(path("M-20 0 L20 0 L12 -40 L-12 -40 Z", "#c0a040") + rect(-30, -50, 60, 10, GOLD), 1400, 560, 1.6)
    return b


def merchants_cringe():
    b = room("mayor") + mayor(540, 900, 1.9, 1, **POINT) + merchant(960, 900, 1.8, -1, **BOW) + merchant(1160, 900, 1.8, -1, coat="#2e3a4a", **BOW) + merchant(1340, 900, 1.7, -1, coat="#5a3a2a", **BOW)
    return b


def guests_gather():
    b = room("mayor", lit=True) + anna(560, 900, 1.8, 1, **BREAST) + marya(760, 900, 1.7, 1) + guest(1000, 900, 1.7, -1, **BOW) + lady(1200, 900, 1.7, -1) + guest(1380, 900, 1.65, -1, coat="#5a3a3a", **BOW)
    return b


def congratulations():
    b = room("mayor", lit=True) + mayor(500, 900, 1.85, 1, **UP) + anna(780, 900, 1.8, 1, arm=[(30, 30), (60, 10)]) + officer(1000, 900, 1.65, -1, **BOW) + korobkin(1180, 900, 1.65, -1, **BOW) + lady(1350, 900, 1.65, -1) + guest(1480, 900, 1.5, -1)
    return b


def postmaster_letter():
    b = room("mayor", lit=True) + postm(1120, 900, 1.85, -1, arm=[(-30, 20), (-60, -40)]) + paper(950, 520, 100, 130, 10) + mayor(520, 900, 1.9, 1, arm=[(18, 20), (8, -40)]) + anna(780, 900, 1.8, 1, **BREAST) + judge(1360, 900, 1.6, -1)
    return b


def letter_reading():
    b = room("mayor", lit=True) + khlopov(740, 900, 1.8, 1, arm=[(30, 30), (60, -10)]) + paper(880, 560, 110, 150, -6) + mayor(540, 900, 1.8, 1, arm=[(18, 40), (10, 30)]) + judge(1060, 900, 1.65, -1) + zemly(1230, 900, 1.6, -1) + postm(1410, 900, 1.55, -1)
    return b


def mayor_rage():
    b = room("mayor", lit=True) + mayor(760, 900, 2.0, 1, arm=[(40, -20), (80, -100)], arm2=[(-30, -10), (-60, -70)]) + bobch(1160, 900, 1.5, -1, tilt=10) + dobch(1300, 900, 1.5, -1, tilt=10) + zemly(380, 900, 1.5, 1) + khlopov(240, 900, 1.5, 1)
    return b


def gendarme_scene():
    b = room("mayor", lit=True) + door(120, 330, 190, 340, open_=True) + gendarme(460, 900, 1.9, 1, **POINT) + mayor(900, 900, 1.8, -1, arm=[(-18, 40), (-8, 30)]) + anna(1130, 900, 1.7, -1) + marya(1300, 900, 1.6, -1)
    return b


def silent_scene():
    b = room("mayor", lit=True, win=False) + rect(0, 0, W, H, "#00000033")
    # the tableau: the Mayor in the middle like a pillar
    b += mayor(800, 900, 2.2, 1, arm=[(70, -10), (130, -30)], arm2=[(-70, -10), (-130, -30)], tilt=-12)
    b += anna(560, 900, 1.8, 1, arm=[(40, 20), (90, 0)], tilt=14) + marya(420, 900, 1.7, 1, arm=[(40, 20), (90, 0)], tilt=14) + postm(280, 900, 1.6, 1, tilt=22) + khlopov(160, 900, 1.5, 1, tilt=-4)
    b += zemly(1040, 900, 1.65, -1, tilt=-12) + judge(1230, 900, 1.5, -1, arm=[(-50, 20), (-100, 30)], arm2=[(50, 20), (100, 30)], tilt=8) + korobkin(1380, 900, 1.5, -1, tilt=4)
    b += bobch(1480, 900, 1.3, -1, **UP) + dobch(120, 900, 1.3, 1, **UP)
    return b


def mayor_pleads():
    b = room("inn", lit=True) + khlest(480, 900, 1.9, 1, arm=[(30, 40), (70, 30)], tilt=4) + mayor(940, 900, 1.9, -1, **BOW, arm=[(-18, 50), (-8, 30)]) + dobch(1250, 900, 1.6, -1, **BOW)
    return b


def assessor():
    b = room("mayor") + mayor(560, 900, 1.8, 1, **POINT) + judge(960, 900, 1.7, -1, **BREAST) + guest(1280, 900, 1.7, -1, coat="#6a5a4a", tilt=-8, arm=[(-10, 50), (-20, 20)]) + g(circ(0, 0, 26, "#e8e8f0", op(.5)), 1200, 640, 1)
    return b


def eyes_money():
    b = room("mayor", lit=True) + osip(560, 900, 1.9, 1, arm=[(20, 50), (40, 70)]) + anna(900, 900, 1.85, -1, arm=[(-30, 30), (-70, 40)]) + marya(1120, 900, 1.7, -1) + money(740, 640, 1.3) + mayor(1340, 900, 1.6, -1)
    return b


def noise_door():
    b = room("mayor", lit=True) + khlest(520, 900, 1.9, 1, arm=[(30, 40), (60, 20)]) + osip(780, 900, 1.8, 1, **POINT) + derzh(1180, 900, 1.9, -1, **UP) + peasant(1400, 900, 1.5, -1, **UP) + door(1300, 330, 190, 340, open_=True)
    return b


def letter_crowd():
    b = room("mayor", lit=True) + paper(800, 560, 110, 150, 4) + zemly(620, 900, 1.8, 1, arm=[(30, 30), (60, -10)]) + korobkin(980, 900, 1.8, -1, arm=[(-30, 40), (-60, 10)]) + mayor(380, 900, 1.7, 1, **BREAST) + judge(1200, 900, 1.65, -1) + postm(1380, 900, 1.6, -1) + khlopov(1500, 900, 1.4, -1)
    return b


def hubbub():
    b = room("mayor", lit=True) + mayor(560, 900, 1.9, 1, arm=[(30, -10), (70, -70)]) + anna(860, 900, 1.8, 1, **UP) + korobkin(1100, 900, 1.65, -1, **UP) + lady(1280, 900, 1.65, -1, **UP) + bobch(1420, 900, 1.4, -1, **UP2) + g(ell(0, 0, 700, 60, "#00000000"), 800, 800, 1)
    return b


def silent_stage():
    b = silent_scene()
    return b


# ---------------------------------------------------------------- the list: (part, unit, picture, function)
SCENES = [
    ("I", 1, "00_mirror", mirror_scene), ("I", 24, "00b_actors", actors_scene),
    ("I", 36, "01_officials", officials), ("I", 47, "02_letter", letter_read), ("I", 55, "03_hospital_caps", hospital_caps), ("I", 60, "04_court_geese", court_geese), ("I", 63, "04b_assessor", assessor), ("I", 73, "05_teachers", teachers),
    ("I", 78, "06_postmaster_news", postmaster_news), ("I", 103, "07_twins_burst", twins_burst), ("I", 126, "08_inspector_inn", inspector_inn),
    ("I", 150, "09_mayor_constable", mayor_constable), ("I", 163, "10_hat_box", hat_box), ("I", 178, "11_women_burst", women_burst),
    ("II", 1, "12_inn_osip", inn_room_osip), ("II", 6, "13_khlestakov_osip", inn_khlest_osip), ("II", 31, "14_inn_servant", inn_servant), ("II", 52, "15_dinner_soup", dinner_soup),
    ("II", 86, "16_khlestakov_afraid", khlest_afraid), ("II", 92, "17_mayor_meets", mayor_meets), ("II", 112, "18_mayor_money", mayor_money), ("II", 126, "18b_mayor_pleads", mayor_pleads), ("II", 144, "19_bill", bill_osip),
    ("II", 155, "20_door_falls", door_falls),
    ("III", 1, "21_women_window", women_window), ("III", 14, "22_dobchinsky_note", dobch_note), ("III", 41, "23_mishka_sweeps", mishka_sweeps), ("III", 74, "24_inspection_tour", inspection_tour),
    ("III", 95, "25_ladies_meet", ladies_meet), ("III", 119, "26_khlestakov_boasts", khlest_boasts), ("III", 133, "27_watermelon", watermelon_boast), ("III", 145, "28_twins_admire", twins_admire),
    ("III", 164, "29_mayor_doubts", mayor_doubts), ("III", 173, "30_osip_asked", osip_asked), ("III", 196, "30b_eyes_money", eyes_money),
    ("IV", 1, "31_officials_tiptoe", officials_tiptoe), ("IV", 26, "32_judge_bribe", judge_bribe), ("IV", 52, "33_postmaster_bribe", postmaster_bribe), ("IV", 72, "34_khlopov_cigar", khlopov_cigar),
    ("IV", 99, "35_zemlyanika_bribe", zemly_bribe), ("IV", 125, "36_twins_request", twins_request), ("IV", 160, "37_khlestakov_writes", khlest_writes), ("IV", 177, "37b_noise_door", noise_door), ("IV", 189, "38_merchants_gifts", merchants_gifts),
    ("IV", 217, "39_women_petition", women_petition), ("IV", 245, "40_marya_khlestakov", marya_khlest), ("IV", 285, "41_anna_catches", anna_catches), ("IV", 312, "42_proposal", proposal),
    ("IV", 337, "43_departure", departure_room),
    ("V", 1, "44_mayor_dreams", mayor_dreams), ("V", 21, "45_merchants_cringe", merchants_cringe), ("V", 35, "46_guests_gather", guests_gather), ("V", 61, "47_congratulations", congratulations), ("V", 86, "47b_hubbub", hubbub),
    ("V", 109, "48_postmaster_letter", postmaster_letter), ("V", 135, "49_letter_reading", letter_reading), ("V", 154, "49b_letter_crowd", letter_crowd), ("V", 181, "50_mayor_rage", mayor_rage), ("V", 197, "52_silent_scene", silent_stage),
]
NAMES = {}
for _p, _n, _name, _fn in SCENES:
    NAMES.setdefault(_name, _fn)


# ---------------------------------------------------------------- covers (3000x3000)
def cover(lang="en"):
    S_ = 3000
    b = vgrad(0, 0, S_, S_, "#14202a", "#1c3a3a", "#10181c")
    b += g(rect(0, 0, 700, 3000, "#6a1c2c") + "".join(path(f"M{x} 0 C{x + 60} 900 {x - 40} 1900 {x + 20} 3000", "none", "#8a2c40", 30) for x in (60, 190, 320, 450, 580)), 0, 0, 1)
    b += g(rect(0, 0, 700, 3000, "#6a1c2c") + "".join(path(f"M{x} 0 C{x + 60} 900 {x - 40} 1900 {x + 20} 3000", "none", "#8a2c40", 30) for x in (60, 190, 320, 450, 580)), 3000, 0, -1)
    b += rect(0, 0, S_, 220, "#8a2234") + rect(0, 200, S_, 24, GOLD)
    b += glow(1500, 1500, 1300, "#e8c880", .3)
    # the great mirror with the caricatured faces looking out of it
    b += g(path("M-420 0 C-500 -600 -460 -1040 -220 -1200 C-80 -1280 80 -1280 220 -1200 C460 -1040 500 -600 420 0 Z", GOLD) + path("M-360 -40 C-430 -600 -394 -1000 -190 -1140 C-70 -1210 70 -1210 190 -1140 C394 -1000 430 -600 360 -40 Z", "#a8b8c8"), 1500, 2850, 1.12)
    b += g(mayor(0, 0, 1, 1, arm=[(18, 20), (8, -40)]), 1500, 2780, 3.2)
    b += g(bobch(0, 0, 1, 1, **UP), 1020, 2800, 2.7) + g(dobch(0, 0, 1, -1, **UP), 1980, 2800, 2.7)
    b += g(paper(0, 0, 150, 190, -8, seal=True), 1900, 2860, 2.4)
    if lang == "ru":
        a, t, sub = "НИКОЛАЙ ГОГОЛЬ", [("Ревизор", 440)], ["КОМЕДИЯ В ПЯТИ ДЕЙСТВИЯХ · 1836"]
    else:
        a, t, sub = "NIKOLAI GOGOL", [("The Government", 270), ("Inspector", 330)], ["A COMEDY IN FIVE ACTS · 1836"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="420" font-size="100" letter-spacing="30" fill="{GOLD}">{a}</text>'
    y = 780
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y - 140}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y - 20 + k * 120}" font-size="74" letter-spacing="12" fill="{CREAM}" opacity=".9">{w}</text>'
    return svg(b + txt + "</g>", S_, S_, False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    json.dump([{"part": p, "unit": n, "art": name} for p, n, name, _ in SCENES], open("scenes_plan.json", "w"), indent=1)
    for n, fn in NAMES.items():
        if len(sys.argv) > 1 and n not in sys.argv[1:]:
            continue
        artlib._ids[0] = 0
        _new = svg(fn())
        if not os.path.exists(f"art/{n}.svg") or open(f"art/{n}.svg").read() != _new:
            open(f"art/{n}.svg", "w").write(_new)
    if len(sys.argv) == 1 or "covers" in sys.argv:
        for _f, _l in (("art/cover.svg", "en"), ("art/cover_ru.svg", "ru")):
            artlib._ids[0] = 0
            _new = cover(_l)
            if not os.path.exists(_f) or open(_f).read() != _new:
                open(_f, "w").write(_new)
    print(len(SCENES), "scenes,", len(NAMES), "pictures + covers")

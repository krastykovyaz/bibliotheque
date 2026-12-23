#!/usr/bin/env python3
"""Illustrations and covers for Boris Godunov: flat storybook-theatre style (Moscow chambers and cells, the Red Square crowd, the Lithuanian
border, Polish halls, battle fields). Nothing gory: the child Dimitri is never shown, the last scene is a closed door and silent people.
Run in this folder:  python3 make_art.py"""
import math, os, random
from artlib import *
from artlib import R

SKIN, PALE = "#e6bd97", "#e8d6cc"


# ---------------------------------------------------------------- Russian props and places
def dome(x, y, s=1.0, c=GOLD, w=70, body="#e8e2d0"):
    """an onion dome on a drum; (x, y) = foot of the drum"""
    g = rect(-w * .5, -80, w, 80, body) + path(f"M{-w*.62} -80 Q{-w*.7} -150 0 -210 Q{w*.7} -150 {w*.62} -80 Z", c) + path("M0 -210 V-262 M-14 -240 H14", "none", c, 7)
    return at(x, y, s, g)


def kremlin(base=620, sky_wall="#a8574a", domes=GOLD, seed=3, snow=False):
    """towers and walls with crenels, a cathedral with onion domes"""
    g = rect(0, base, 1600, 40, "#7a4036")
    for x in range(-20, 1620, 56):
        g += rect(x, base - 20, 38, 24, sky_wall)
    g += rect(0, base, 1600, 260, sky_wall)
    for x in range(0, 1600, 140):
        g += rect(x + 40, base + 70, 34, 70, "#5a2e2c", 0, .55)
    # cathedral
    g += rect(500, base - 260, 300, 260, "#e8e2d0") + rect(520, base - 190, 60, 120, "#c8b898") + rect(720, base - 190, 60, 120, "#c8b898")
    for dx, h in ((560, 1.0), (650, 1.35), (740, 1.0)):
        g += dome(dx, base - 260, h * .85, domes, 64)
    g += path("M480 -4 L650 -4", "none", "#000", 0)
    # towers
    for x, h in ((150, 300), (1230, 340), (1450, 240)):
        g += rect(x, base - h, 110, h, "#b0604e") + path(f"M{x-14} {base-h} L{x+55} {base-h-130} L{x+124} {base-h} Z", "#6a3a34") + rect(x + 36, base - h + 50, 38, 62, "#3a2020", 6)
    return g


def ground(y, c1="#8a7a5a", c2=None, seed=1, n=60):
    r = R(seed)
    g = rect(0, y, 1600, 900 - y, c1)
    if c2:
        g += "".join(path(f"M{r.uniform(0,1600):.0f} {r.uniform(y,900):.0f} q14 -10 30 0", "none", c2, 5) for _ in range(n))
    return g


def hall(wall="#7a3a34", panel="#a8553f", floor="#4a2e24", fy=700, windows=(230, 1170), arch="#d6a84a", sky="#b9cfe0"):
    """a vaulted painted chamber with arched windows"""
    b = rect(0, 0, 1600, 900, wall)
    b += rect(0, 0, 1600, 120, "#5a2a26") + "".join(path(f"M{x} 120 Q{x+100} 40 {x+200} 120", "none", arch, 8) for x in range(-40, 1620, 200))
    b += "".join(rect(x, 460, 120, 240, panel, 8, .55) + path(f"M{x+60} 470 q-26 40 0 80 q26 -40 0 -80", "none", arch, 5) for x in range(0, 1600, 200))
    for x in windows:
        b += archwin(x, 150, 200, 300, sky, "#d6c08a", False, 4, True)
    b += rect(0, 440, 1600, 14, arch, 0, .7)
    b += rect(0, fy, 1600, 900 - fy, floor) + "".join(path(f"M{800+(i-6)*150} {fy} L{800+(i-6)*300} 900", "none", "#33201a", 4) for i in range(13))
    return b


def cell(lamp=True):
    """a monk's cell: bare stone, one small arched window, an icon with a lamp, a desk"""
    b = stonewall("#5a5448", "#3e3a32", "#2c2a26", 4, 700)
    b += archwin(1180, 120, 150, 250, "#0f1630", "#7a756a", True, 2, False)
    b += rect(240, 210, 130, 190, "#8a6a30", 8) + rect(256, 226, 98, 158, "#2c3a58", 6) + circ(305, 280, 24, "#e8c070") + path("M283 340 Q305 300 327 340 V380 H283 Z", "#a8302c")
    if lamp:
        b += rect(296, 418, 18, 8, GOLD) + path("M305 422 q-10 14 0 20 q10 -6 0 -20", "#ffd25a") + glow(305, 436, 120, .22)
    return b


def desk(x0, x1, y):
    return rect(x0, y, x1 - x0, 24, "#6a4630", 4) + rect(x0 + 24, y + 24, 22, 900 - y, "#4a2e22") + rect(x1 - 46, y + 24, 22, 900 - y, "#4a2e22")


def mini(x, y, s=1.0, c="#7a3a34", hat=None, skin=SKIN, arms_up=False, flip=1):
    """a small crowd figure"""
    g = path("M-26 0 Q-30 -70 -14 -92 H14 Q30 -70 26 0 Z", c) + circ(0, -112, 20, skin)
    if hat:
        g += path("M-22 -118 Q-22 -152 0 -152 Q22 -152 22 -118 Z", hat)
    else:
        g += path("M-20 -112 Q-22 -136 0 -134 Q22 -136 20 -112 Q8 -126 0 -124 Q-8 -126 -20 -112 Z", "#3a2418")
    if arms_up:
        g += path("M-22 -80 L-44 -128 M22 -80 L44 -128", "none", c, 11) + circ(-44, -130, 8, skin) + circ(44, -130, 8, skin)
    g += circ(-7, -112, 2.6, INK) + circ(7, -112, 2.6, INK)
    return at(x, y, s, g, flip)


PEOPLE_C = ["#7a3a34", "#3f5a78", "#6a7a3c", "#8a5a30", "#5a4a78", "#a8902c", "#4a6a5a", "#8a3a58"]
HATS = [None, "#3a2a22", "#6a3a2a", "#4a4a5a", None, "#7a6a3a"]


def crowd(x0, x1, y0, y1, rows=3, per=9, seed=1, s=1.0, arms=0.0, kneel=False):
    r = R(seed)
    g = ""
    for k in range(rows):
        y = y0 + (y1 - y0) * k / max(1, rows - 1)
        sc = s * (0.8 + 0.3 * k / max(1, rows - 1))
        for i in range(per):
            x = x0 + (x1 - x0) * (i + .5 + .3 * r.uniform(-1, 1)) / per
            g += mini(x, y + (r.uniform(-8, 8)), sc * r.uniform(.92, 1.08), r.choice(PEOPLE_C), r.choice(HATS), arms_up=r.random() < arms)
    return g


def tree(x, y, h=300, c="#2c4a34", trunk="#4a3022", s=1.0):
    return (path(f"M{x-12} {y} V{y-h*.4} H{x+12} V{y} Z", trunk) + path(f"M{x-h*.34} {y-h*.3} Q{x} {y-h*1.15} {x+h*.34} {y-h*.3} Z", c) +
            path(f"M{x-h*.28} {y-h*.55} Q{x} {y-h*1.2} {x+h*.28} {y-h*.55} Z", c))


def pine(x, y, h=300, c="#1f3a2c"):
    return rect(x - 8, y - 40, 16, 40, "#3a2a20") + "".join(path(f"M{x-h*.22*(1-i*.22)} {y-40-i*h*.22} L{x} {y-h*.5-i*h*.22} L{x+h*.22*(1-i*.22)} {y-40-i*h*.22} Z", c) for i in range(4))


def icon(x, y, s=1.0):
    return at(x, y, s, rect(-60, -150, 120, 170, GOLD, 10) + rect(-48, -138, 96, 146, "#2c3a58", 6) + circ(0, -90, 26, "#e8c070") + path("M-34 -40 Q0 -90 34 -40 V0 H-34 Z", "#a8302c"))


def throne(x, y, s=1.0):
    return at(x, y, s, rect(-90, -150, 180, 150, "#7a2c34", 10) + path("M-100 -150 Q-100 -330 0 -360 Q100 -330 100 -150 Z", "#8a3038") + path("M-100 -150 Q-100 -330 0 -360 Q100 -330 100 -150", "none", GOLD, 12) +
              rect(-110, -176, 220, 32, GOLD, 8) + rect(-100, -20, 200, 20, "#4a1c22"))


def carpet(y=700, c="#8a2c34", edge=GOLD):
    return path(f"M560 {y} L1040 {y} L1300 900 L300 900 Z", c) + path(f"M560 {y} L1040 {y} L1300 900 L300 900 Z", "none", edge, 8)


def cross_orth(x, y, s=1.0, c=GOLD):
    return at(x, y, s, path("M0 0 V-130 M-30 -100 H30 M-18 -60 H18", "none", c, 9) + path("M-22 -34 L22 -14", "none", c, 7))


def horse(x, y, s=1.0, c="#7a4a2a", flip=1, rear=0, mane="#241a14"):
    g = "".join(path(d, "none", c, 24) for d in ("M-90 -110 L-110 -50 L-96 0", "M-50 -105 L-44 -50 L-60 0", "M60 -110 L82 -60 L124 -40", "M90 -120 L134 -90 L144 -40"))
    g += path("M-110 -140 Q-120 -230 -20 -240 Q100 -246 120 -150 Q130 -120 100 -118 H-100 Z", c)
    g += path("M90 -190 Q130 -250 170 -270 Q196 -280 202 -250 Q196 -216 150 -204 Q120 -170 100 -150 Z", c)
    g += path("M96 -196 Q70 -270 130 -270", "none", mane, 22) + circ(176, -256, 5, INK) + path("M-110 -150 Q-170 -140 -160 -60", "none", mane, 14)
    return at(x, y, s, g, flip, rear)


# ---------------------------------------------------------------- characters (Russian dress: long robes, tall fur hats)
def boyar(x, y, s, **kw):
    return person(x, y, s, **{"coat": "#2f5a78", "trim": GOLD, "cap": "gorlat", "capc": "#4a3a30", "hair": "#4a2c1c", "beard": "#4a2c1c", "robe": True, **kw})


def shuisky(x, y, s, **kw):
    return boyar(x, y, s, **{"coat": "#46624a", "trim": "#d8c070", "capc": "#3a3028", "beard": "#8a847c", "hair": "#8a847c", **kw})


def vorotynsky(x, y, s, **kw):
    return boyar(x, y, s, **{"coat": "#6a3a58", "trim": "#d8c070", "capc": "#5a4030", "beard": "#6a4a30", "hair": "#6a4a30", **kw})


def boris(x, y, s, **kw):
    return person(x, y, s, **{"coat": "#7a1e2c", "trim": GOLD, "cap": "mono", "hair": "#2a1a14", "beard": "#2a1a14", "robe": True, **kw})


def borisbare(x, y, s, **kw):
    return person(x, y, s, **{"coat": "#7a1e2c", "trim": GOLD, "hair": "#2a1a14", "beard": "#2a1a14", "robe": True, **kw})


def patriarch(x, y, s, **kw):
    return person(x, y, s, **{"coat": "#e6e0d0", "trim": GOLD, "cap": "kamilavka", "hair": "#d8d4cc", "beard": "#d8d4cc", "robe": True, **kw}) + at(x, y, s, path("M-30 -214 Q0 -170 30 -214", "none", GOLD, 9) + circ(0, -176, 10, GOLD))


def pimen(x, y, s, **kw):
    return person(x, y, s, **{"coat": "#2a2630", "trim": "#8a8470", "cap": "kamilavka", "hair": "#d8d4cc", "beard": "#e0dcd4", "robe": True, **kw})


def grigory(x, y, s, **kw):
    return person(x, y, s, **{"coat": "#2c2a34", "trim": "#8a8470", "hair": "#6a3a1e", "robe": True, **kw})


def monk(x, y, s, **kw):
    return person(x, y, s, **{"coat": "#3a3430", "trim": "#8a7a5a", "cap": "hood", "capc": "#2c2824", "hair": "#8a847c", "beard": "#8a847c", "robe": True, **kw})


def dmitri(x, y, s, **kw):
    return person(x, y, s, **{"coat": "#a8302c", "trim": GOLD, "cap": "polish", "capc": "#2a2a44", "hair": "#6a3a1e", "cape": "#2a2a44", **kw})


def marina(x, y, s, **kw):
    return woman(x, y, s, **{"dress": "#6a4a8a", "trim": "#f0e0b0", "hair": "#241610", "cap": "kokoshnik", "capc": "#e8dcc0", **kw})


def xenia(x, y, s, **kw):
    return woman(x, y, s, **{"dress": "#3f6a78", "trim": GOLD, "hair": "#3a2210", "cap": "kokoshnik", "capc": "#a8302c", **kw})


def fyodor(x, y, s, **kw):
    return person(x, y, s, **{"coat": "#3a5a8a", "trim": GOLD, "cap": "shapka", "capc": "#4a3a30", "hair": "#6a4a2c", "robe": True, **kw})


def nurse(x, y, s, **kw):
    return woman(x, y, s, **{"dress": "#5a4a58", "trim": "#c8b088", "hair": "#8a847c", "cap": "veil", "capc": "#d8d0c0", **kw})


def basmanov(x, y, s, **kw):
    return person(x, y, s, **{"coat": "#8a3a2a", "trim": SILVER, "cap": "helm", "capc": "#aeb6c0", "hair": "#2a1a14", "beard": "#2a1a14", "cape": "#4a2a2a", **kw})


def pushkin_g(x, y, s, **kw):
    return boyar(x, y, s, **{"coat": "#2a2c3a", "trim": "#c8b078", "capc": "#2a2018", "beard": "#3a2a1c", "hair": "#3a2a1c", **kw})


def pole(x, y, s, **kw):
    return person(x, y, s, **{"coat": "#2f5a78", "trim": GOLD, "cap": "polish", "capc": "#a8302c", "hair": "#8a5a30", "cape": "#a8302c", **kw})


def mnishek(x, y, s, **kw):
    return person(x, y, s, **{"coat": "#5a2a44", "trim": GOLD, "cap": "polish", "capc": "#2a1c30", "hair": "#8a847c", "beard": "#8a847c", "cape": "#2a1c30", **kw})


def cossack(x, y, s, **kw):
    return person(x, y, s, **{"coat": "#3a5a8a", "trim": "#e0d0a0", "cap": "shapka", "capc": "#2a2018", "hair": "#2a1a14", "beard": "#2a1a14", **kw})


def fool(x, y, s, **kw):
    return person(x, y, s, **{"coat": "#cfc8b8", "trim": "#8a847c", "cap": "helm", "capc": "#7a8088", "hair": "#6a4a30", "robe": True, **kw})


def hostess(x, y, s, **kw):
    return woman(x, y, s, **{"dress": "#a8553f", "trim": "#e0d0a0", "hair": "#5a3a20", "cap": "veil", "capc": "#e8e0d0", **kw})


def varlaam(x, y, s, **kw):
    return person(x, y, s, **{"coat": "#6a6a5a", "trim": "#8a847c", "cap": "hood", "capc": "#4a4a40", "hair": "#8a847c", "beard": "#a8a29a", "robe": True, **kw})


def misail(x, y, s, **kw):
    return person(x, y, s, **{"coat": "#5a4a3a", "trim": "#8a7a5a", "cap": "hood", "capc": "#3a2c22", "hair": "#6a4a30", "beard": "#6a4a30", "robe": True, **kw})


def bailiff(x, y, s, **kw):
    return person(x, y, s, **{"coat": "#8a3a2a", "trim": "#e0d0a0", "cap": "shapka", "capc": "#3a2a22", "hair": "#2a1a14", "beard": "#3a2a1c", **kw})


def streltsy(x, y, s, **kw):
    return person(x, y, s, **{"coat": "#a8302c", "trim": "#e8d8a0", "cap": "shapka", "capc": "#2a2a44", "hair": "#2a1a14", "beard": "#3a2a1c", "robe": True, **kw})


def spear(x, y, h=420, c="#8a847c"):
    return path(f"M{x} {y} V{y-h}", "none", "#6a4630", 8) + path(f"M{x-12} {y-h+6} L{x} {y-h-44} L{x+12} {y-h+6} Z", c)


def bell(x, y, s=1.0):
    return at(x, y, s, path("M-50 0 Q-56 -90 0 -120 Q56 -90 50 0 Z", GOLD) + rect(-60, -4, 120, 14, "#a07a2c", 6) + circ(0, 18, 12, "#7a5a20") + rect(-8, -150, 16, 34, "#4a3a2a"))


# ---------------------------------------------------------------- I. the Kremlin chambers, February 1598
@art("01_chambers", "In a vaulted Kremlin chamber the princes Shuisky and Vorotynsky stand talking quietly while the empty city waits beyond the windows", [[0.5, 0.55], [0.3, 0.5], [0.7, 0.5]])
def s01():
    b = hall()
    b += carpet(720, "#6a2a34") + throne(800, 700, .9)
    b += shuisky(520, 880, 1.55, arms=((-70, -120), (110, -150)), mood="calm") + vorotynsky(1090, 880, 1.55, arms=((-90, -120), (70, -120)), mood="sad", flip=-1)
    return svg(b, "#000", "#000")


@art("02_window", "The two princes look out of a high window at the crowd flowing back from the convent; one lays a finger to his lip", [[0.5, 0.5], [0.3, 0.55], [0.75, 0.5]])
def s02():
    b = hall(windows=(640,))
    b += archwin(640, 150, 320, 400, "#a8c0d8", "#d6c08a", False, 4, True)
    b += shuisky(430, 890, 1.6, arms=((-60, -120), (140, -190)), mood="calm") + vorotynsky(1170, 890, 1.6, arms=((-80, -120), (50, -200)), mood="sad", flip=-1)
    return svg(b, "#000", "#000")


@art("03_red_square", "On the Red Square a crowd gathers below the red porch where a secretary reads the Duma's decision; domes glint behind", [[0.5, 0.5], [0.55, 0.38], [0.4, 0.75]])
def s03():
    b = rect(0, 0, 1600, 900, "#c8d8e4") + kremlin(500, "#a8574a") + ground(560, "#9a8a70", "#7a6a50", 5)
    b += rect(980, 330, 260, 40, "#7a4a30") + rect(1000, 370, 220, 190, "#8a5a3a") + "".join(rect(x, 370, 14, 190, "#5a3a24") for x in (1000, 1080, 1160, 1206))
    b += boyar(1110, 372, .9, coat="#3a2a5a", arms=((-60, -120), (80, -200)), mood="calm")
    b += crowd(60, 1560, 700, 880, rows=4, per=14, seed=9, s=1.5, arms=.2)
    return svg(b, "#c8d8e4", "#e8e0d0")


@art("04_maidens_field", "Before the walls of the Novodevichy Convent a great crowd kneels in the field; a peasant woman with a child in her arms looks on", [[0.5, 0.5], [0.22, 0.7], [0.8, 0.4]])
def s04():
    b = rect(0, 0, 1600, 900, "#d8e0e8") + ground(560, "#8a9a5a", "#6a7a3a", 2, 90)
    b += rect(0, 380, 1600, 190, "#d8d0c0") + "".join(rect(x, 340, 40, 50, "#d8d0c0") for x in range(0, 1600, 80))
    for x, h in ((420, 1.0), (800, 1.5), (1180, 1.0)):
        b += rect(x - 80, 250, 160, 130, "#e8e2d0") + dome(x, 250, h, "#3f6aa8", 74, "#e8e2d0")
    b += crowd(40, 1560, 640, 880, rows=4, per=15, seed=4, s=1.6, arms=.5)
    b += nurse(250, 880, 1.8, dress="#6a4a40", cap="veil", arms=((-30, -150), (50, -180)))
    return svg(b, "#d8e0e8", "#f0e8d8")


@art("05_boris_accepts", "In a chamber of the Kremlin Boris Godunov, bareheaded, stands before the Patriarch and the boyars and says he will take the crown", [[0.5, 0.55], [0.5, 0.42], [0.2, 0.55]])
def s05():
    b = hall("#6a2c3a", "#8a4044") + carpet(710, "#5a1c28")
    b += patriarch(1180, 890, 1.55, arms=((-60, -120), (100, -180))) + boyar(1400, 880, 1.3, coat="#2f5a78") + boyar(230, 880, 1.3, coat="#6a3a58", flip=-1) + shuisky(400, 890, 1.45, flip=-1)
    b += borisbare(780, 890, 1.75, arms=((-90, -150), (100, -130)), mood="sad") + at(0, 0, 1, path("M780 230 V250", "none", GOLD, 0))
    b += icon(1000, 460, 1.3) + glow(1000, 340, 120, .18)
    return svg(b, "#000", "#000")


@art("06_pimen_lamp", "By the light of a small lamp the old monk Pimen writes the last page of his chronicle in a bare monastery cell at night", [[0.4, 0.62], [0.65, 0.55], [0.2, 0.3]], "flicker")
def s06():
    b = cell() + desk(560, 1100, 640) + paper(740, 636, 1.2, 0) + paper(930, 640, 1.0, 8) + candle(1040, 640, 70)
    b += pimen(840, 880, 1.7, arms=((-50, -190), (60, -150)), mood="calm", flip=1)
    b += rect(0, 0, 1600, 900, "#0a0a18", 0, .3)
    return svg(b, "#000", "#000")


@art("07_dream_tower", "Grigory wakes in the cell and tells of his dream: a steep stair up a tower, Moscow like an anthill below, the people laughing", [[0.3, 0.6], [0.7, 0.4], [0.82, 0.78]], "flicker")
def s07():
    b = cell() + desk(560, 1000, 660) + candle(640, 660, 60)
    b += grigory(380, 890, 1.7, arms=((-60, -160), (60, -150)), mood="fear") + pimen(850, 890, 1.6, arms=((-70, -120), (90, -160)), mood="calm", flip=-1)
    # the dream
    d = circ(1260, 330, 250, "#1c2448", .85) + rect(1190, 170, 150, 300, "#6a5a52") + path("M1170 170 L1265 90 L1360 170 Z", "#8a3a34")
    d += "".join(path(f"M{1190+i*8} {440-i*26} h50", "none", "#c8b8a0", 6) for i in range(10))
    d += "".join(mini(1110 + i * 52, 520 + (i % 2) * 14, .38, PEOPLE_C[i % 8]) for i in range(7))
    b += d
    return svg(b, "#000", "#000")


@art("08_terrible_in_cell", "In Pimen's memory Tsar Ivan the Terrible sits among the monks in this very cell, in a plain black habit, speaking quietly of repentance", [[0.5, 0.55], [0.5, 0.35], [0.82, 0.6]], "flicker")
def s08():
    b = cell(False) + rect(0, 0, 1600, 900, "#30203a", 0, .25)
    b += person(800, 890, 1.75, "#1c1a22", "#8a8470", "kamilavka", "#14121a", "#2a2018", "#2a2018", arms=((-60, -130), (70, -130)), mood="sad", robe=True)
    b += pimen(300, 890, 1.45, arms=((-60, -140), (60, -120)), mood="bowed") + monk(1250, 890, 1.45, arms=((-60, -140), (60, -120)), mood="bowed", flip=-1) + monk(1450, 890, 1.35, mood="bowed", flip=-1)
    b += icon(800, 460, 1.4) + glow(800, 350, 150, .2) + candle(560, 700, 90) + candle(1040, 700, 90)
    return svg(b, "#000", "#000")


@art("09_uglich_bell", "At Uglich the alarm bell rings and townspeople run to the tsarina's court, where a mother's cry is heard; the child is not shown", [[0.5, 0.5], [0.5, 0.2], [0.5, 0.78]])
def s09():
    b = rect(0, 0, 1600, 900, "#8c98b0") + ground(600, "#7a7a5a", "#5a5a3a", 8)
    b += rect(560, 310, 480, 290, "#c8b898") + path("M540 312 L800 180 L1060 312 Z", "#7a3a34") + rect(740, 420, 120, 180, "#3a2a24", 6) + "".join(rect(x, 380, 50, 70, "#2c3a58", 3) for x in (600, 960))
    b += rect(260, 170, 90, 430, "#e8e2d0") + path("M240 172 L305 40 L370 172 Z", "#3f6aa8") + rect(278, 240, 54, 90, "#2a2228", 4) + bell(305, 300, .45)
    b += path("M300 238 q-30 -20 -22 -50 M310 238 q30 -20 22 -50", "none", "#c8c8d8", 4)
    b += crowd(350, 1500, 740, 880, rows=3, per=11, seed=12, s=1.6, arms=.55)
    b += woman(1180, 700, 1.0, "#4a4a5a", "#8a847c", "#8a847c", "veil", "#d8d0c0", ((-50, -190), (50, -190)), mood="sad")
    b += rect(0, 0, 1600, 900, "#1a1a30", 0, .22)
    return svg(b, "#8c98b0", "#c8c0b0")


@art("10_patriarch", "The Patriarch in white robes questions the abbot of the Miracles Monastery about the runaway monk, his hand raised in anger", [[0.55, 0.5], [0.62, 0.38], [0.25, 0.55]])
def s10():
    b = hall("#2f3a4a", "#44546a", "#4a3a2a", 700, (240, 1160), "#c8b078", "#7090b0")
    b += patriarch(1030, 890, 1.75, arms=((-70, -130), (100, -240)), mood="angry") + monk(480, 890, 1.6, arms=((-60, -130), (40, -140)), mood="bowed", tilt=8)
    b += icon(800, 430, 1.1) + candle(800, 640, 60)
    return svg(b, "#000", "#000")


@art("11_boris_alone", "Boris sits alone in his chamber, the crown beside him, his face tormented as he speaks of his conscience; the shadow of a small boy hangs on the wall", [[0.45, 0.58], [0.45, 0.35], [0.8, 0.4]], "flicker")
def s11():
    b = hall("#4a2430", "#6a3040", "#2a1a1c", 710, (1180,), "#c8a860", "#101830") + rect(0, 0, 1600, 900, "#0c0a18", 0, .3)
    b += table(960, 1500, 650, "#5a1c28") + candle(1100, 650, 100) + candle(1360, 650, 100)
    b += at(1230, 640, 1, path("M-60 0 Q-60 -40 0 -60 Q60 -40 60 0 Z", GOLD) + path("M0 -60 V-90 M-10 -78 H10", "none", GOLD, 6) + circ(0, -34, 8, CRIM))
    b += borisbare(560, 890, 1.9, arms=((-30, -100), (70, -250)), mood="sad", tilt=-6)
    b += path("M170 240 Q150 340 170 440 Q230 440 250 340 Q240 270 210 240 Z", "#00000050") + circ(210, 220, 32, "#00000050")
    return svg(b, "#000", "#000")


def logroom(floor="#5a3a26", wall="#7a5230", fy=690):
    """a wooden inn room: logs, a small window, benches"""
    b = rect(0, 0, 1600, 900, wall)
    b += "".join(rect(0, y, 1600, 50, "#8a5e38", 0, .55) + path(f"M0 {y+50} H1600", "none", "#4a2e1c", 5) for y in range(0, fy, 90))
    return b + rect(0, fy, 1600, 900 - fy, floor) + "".join(path(f"M{800+(i-6)*150} {fy} L{800+(i-6)*300} 900", "none", "#3a2416", 4) for i in range(13))


def jug(x, y, s=1.0, c="#8a4a2c"):
    return at(x, y, s, path("M-20 0 Q-30 -40 -16 -66 V-84 H16 V-66 Q30 -40 20 0 Z", c) + path("M20 -60 Q46 -50 20 -26", "none", c, 8))


def fountain(x, y, s=1.0):
    g = path("M-170 0 Q-170 -50 0 -50 Q170 -50 170 0 Z", "#9a98a4") + oval(0, -52, 160, 26, "#6aa0c8") + rect(-18, -190, 36, 140, "#b0aeb8") + path("M-90 -140 Q0 -260 90 -140", "none", "#cfe8f6", 8)
    g += path("M-60 -170 Q0 -300 60 -170", "none", "#cfe8f6", 6) + oval(0, -194, 54, 16, "#b0aeb8")
    g += "".join(path(f"M{xx} -130 q{xx*.1:.0f} 80 {xx*.3:.0f} 90", "none", "#cfe8f6", 5) for xx in (-80, -40, 40, 80))
    return at(x, y, s, g)


def tent(x, y, s=1.0, c="#c8bca0", flag="#a8302c"):
    return at(x, y, s, path("M-200 0 L0 -260 L200 0 Z", c) + path("M0 -260 L0 -330", "none", "#4a3a2a", 6) + path("M0 -330 l70 20 l-70 20 Z", flag) + path("M-60 0 L0 -130 L60 0 Z", "#3a2a22"))


def ground_fx(y, c, seed=2):
    return ground(y, c, "#00000022", seed, 60)


def banner(x, y, c="#a8302c", h=260, s=1.0):
    return path(f"M{x} {y} V{y-h}", "none", "#4a3a2a", 7) + path(f"M{x} {y-h} h110 l-26 40 l26 40 h-110 Z", c) + circ(x + 46, y - h + 40, 10, GOLD)


def smoke(seed, n, y0, y1, c="#6a6a78", op=.5):
    r = R(seed)
    return "".join(circ(r.uniform(0, 1600), r.uniform(y0, y1), r.uniform(50, 130), c, op * r.uniform(.5, 1)) for _ in range(n))


# ---------------------------------------------------------------- the tavern, Shuisky's table, the tsar's family
@art("12_tavern", "In a roadside inn on the Lithuanian border the hostess brings wine to two tipsy wandering monks and a young man sitting apart in a plain coat", [[0.5, 0.6], [0.2, 0.55], [0.78, 0.55]], "flicker")
def s12():
    b = logroom() + archwin(1230, 130, 170, 250, "#a8c0d8", "#6a4a30", False, 2, True) + icon(260, 330, 1.2) + glow(260, 220, 100, .15)
    b += table(450, 1150, 650) + jug(660, 650, 1.4) + jug(820, 650, 1.2, "#6a6a5a") + candle(980, 650, 60)
    b += varlaam(560, 890, 1.55, arms=((-60, -110), (80, -190)), mood="joy") + misail(960, 890, 1.5, arms=((-60, -110), (60, -180)), mood="joy", flip=-1)
    b += grigory(1390, 890, 1.55, coat="#5a4a3a", trim="#3a2a1c", robe=False, arms=((-60, -100), (60, -100)), mood="sad", flip=-1) + hostess(240, 890, 1.6, arms=((-50, -120), (80, -150)), mood="calm")
    return svg(b, "#000", "#000")


@art("13_bailiffs", "Bailiffs with spears burst into the inn; the monks look up, the hostess wrings her hands and the young man edges toward the window", [[0.7, 0.55], [0.3, 0.55], [0.9, 0.35]], "flicker")
def s13():
    b = logroom() + archwin(1260, 130, 170, 250, "#a8c0d8", "#6a4a30", False, 3, True)
    b += table(380, 960, 650) + jug(560, 650, 1.3) + jug(760, 650, 1.1, "#6a6a5a")
    b += varlaam(480, 890, 1.55, arms=((-60, -110), (60, -160)), mood="fear") + misail(850, 890, 1.5, arms=((-60, -120), (60, -150)), mood="fear", flip=-1) + hostess(160, 890, 1.55, arms=((-40, -180), (60, -170)), mood="fear")
    b += bailiff(1120, 890, 1.6, arms=((-70, -140), (40, -200)), mood="angry", flip=-1) + spear(1230, 880, 540) + bailiff(1350, 890, 1.55, arms=((-80, -120), (60, -140)), mood="angry", flip=-1) + spear(1470, 880, 540)
    b += grigory(1010, 890, 1.45, coat="#5a4a3a", trim="#3a2a1c", robe=False, arms=((-40, -140), (60, -100)), mood="fear", flip=-1)
    return svg(b, "#000", "#000")


@art("14_decree", "Grigory, reading the tsar's decree aloud, keeps one hand inside his coat; Varlaam peers over at the paper and the bailiffs lean in", [[0.5, 0.5], [0.45, 0.35], [0.75, 0.6]], "flicker")
def s14():
    b = logroom() + candle(1180, 640, 70)
    b += table(560, 1240, 650) + paper(860, 640, 2.2, -4)
    b += grigory(780, 890, 1.75, coat="#5a4a3a", trim="#3a2a1c", robe=False, arms=((-50, -130), (-4, -150)), mood="calm") + varlaam(380, 890, 1.55, arms=((-60, -110), (60, -170)), mood="angry")
    b += bailiff(1160, 890, 1.6, arms=((-70, -130), (20, -190)), mood="calm", flip=-1) + bailiff(1420, 890, 1.55, arms=((-80, -120), (60, -140)), mood="calm", flip=-1) + spear(1520, 880, 520)
    return svg(b, "#000", "#000")


@art("15_shuisky_feast", "A boyar's feast ends: Shuisky's guests stand with their last cups while a boy reads the prayer for the sovereign", [[0.5, 0.5], [0.5, 0.3], [0.2, 0.6]], "flicker")
def s15():
    b = hall("#3a4a5a", "#56687a", "#4a3624", 700, (250, 1150), "#c8b078", "#101830") + rect(0, 0, 1600, 900, "#0c0a18", 0, .22)
    b += table(300, 1300, 640, "#e8dcc0") + "".join(goblet(x, 640, 1.0, "#8a2430") for x in (460, 620, 790, 960, 1120)) + candle(700, 640, 90) + candle(1060, 640, 90)
    b += shuisky(800, 890, 1.55, arms=((-60, -130), (90, -230)), mood="calm") + boyar(380, 890, 1.45, coat="#6a3a58", arms=((-60, -120), (80, -220)), mood="calm") + boyar(1260, 890, 1.45, coat="#2f5a78", arms=((-80, -120), (60, -220)), mood="calm", flip=-1)
    b += fyodor(1020, 890, .95, coat="#e8e0d0", cap=None, arms=((-50, -140), (50, -140)), mood="calm", hair="#c8a060")
    return svg(b, "#000", "#000")


@art("16_shuisky_pushkin", "After the guests have gone, Shuisky and Afanasy Pushkin talk in low voices by a single candle; one glances back toward the door", [[0.5, 0.55], [0.3, 0.5], [0.72, 0.5]], "flicker")
def s16():
    b = hall("#2a3442", "#3c4a5c", "#3a2a1c", 710, (1230,), "#a89060", "#080c1c") + rect(0, 0, 1600, 900, "#06060f", 0, .45)
    b += table(520, 1100, 660) + candle(800, 660, 100) + glow(800, 520, 260, .22)
    b += shuisky(420, 890, 1.65, arms=((-60, -130), (110, -170)), mood="calm") + pushkin_g(1190, 890, 1.65, arms=((-90, -130), (50, -190)), mood="sad", flip=-1)
    return svg(b, "#000", "#000")


@art("17_xenia_portrait", "Princess Xenia kisses the portrait of her dead bridegroom, a foreign prince; her nurse stands near and comforts her", [[0.4, 0.55], [0.35, 0.35], [0.72, 0.55]])
def s17():
    b = hall("#2f5a6a", "#44788a", "#5a4430", 700, (1150,), "#d6b858", "#b9cfe0") + carpet(710, "#a8553f")
    b += xenia(560, 890, 1.75, arms=((-40, -190), (60, -230)), mood="closed") + nurse(1000, 890, 1.65, arms=((-80, -130), (-20, -190)), mood="sad", flip=-1)
    b += rect(440, 330, 100, 130, GOLD, 6) + rect(450, 340, 80, 110, "#3a4a6a", 4) + circ(490, 385, 24, SKIN) + path("M462 450 Q490 410 518 450 Z", "#a8302c")
    return svg(b, "#000", "#000")


@art("18_map", "Boris and his son Fyodor bend over the young tsarevich's map of the Muscovite land, tracing the Volga with a finger", [[0.5, 0.58], [0.5, 0.65], [0.2, 0.5]])
def s18():
    b = hall("#6a3a3a", "#8a5a48", "#4a2e24", 700, (240, 1170), "#d6a84a", "#b9cfe0")
    b += table(380, 1220, 620, "#2f5a6a")
    b += path("M520 640 L720 560 L1140 560 L1100 640 Z", "#e8dcb8") + path("M560 620 Q700 590 760 610 Q840 580 1000 600 M600 640 Q800 600 900 625", "none", "#4a7aa8", 5) + circ(940, 592, 8, CRIM)
    b += borisbare(360, 890, 1.7, arms=((-60, -120), (150, -190)), mood="calm") + fyodor(1250, 890, 1.55, arms=((-120, -170), (60, -120)), mood="joy", flip=-1)
    return svg(b, "#000", "#000")


@art("19_boris_shuisky", "Boris fixes Shuisky with a hard stare and demands the truth about the child found dead at Uglich; Semyon Godunov looks on", [[0.35, 0.5], [0.75, 0.5], [0.5, 0.3]])
def s19():
    b = hall("#4a2430", "#6a3040", "#2a1a1c", 710, (230, 1170), "#c8a860", "#8aa0b8") + carpet(715, "#5a1c28") + throne(800, 700, .85)
    b += boris(360, 890, 1.85, arms=((-90, -150), (150, -200)), mood="angry") + shuisky(1010, 890, 1.6, arms=((-60, -120), (40, -150)), mood="fear", flip=-1) + boyar(1380, 890, 1.35, coat="#2a2c3a", flip=-1, mood="calm")
    return svg(b, "#000", "#000")


@art("20_monomakh", "Alone again, Boris takes the heavy cap of Monomakh in both hands and sighs under its weight; the room is dark around him", [[0.5, 0.5], [0.5, 0.3], [0.2, 0.7]], "flicker")
def s20():
    b = hall("#3a1c28", "#5a2a38", "#241418", 710, (1230,), "#b89850", "#0a1028") + rect(0, 0, 1600, 900, "#06060f", 0, .35)
    b += throne(1100, 720, .9) + candle(560, 700, 130) + candle(1360, 700, 130)
    b += borisbare(780, 890, 2.0, coat="#7a1e2c", arms=((-100, -230), (100, -230)), mood="sad", tilt=-4)
    b += at(780, 320, .9, path("M-60 0 Q-60 -40 0 -60 Q60 -40 60 0 Z", GOLD) + path("M0 -60 V-92 M-10 -80 H10", "none", GOLD, 6) + circ(0, -34, 8, CRIM) + path("M-62 4 Q0 20 62 4", "none", "#5a3a28", 12))
    return svg(b, "#000", "#000")


# ---------------------------------------------------------------- Cracow and Sambor
def gothic(x0=0, x1=1600):
    g = ""
    for x in range(x0 + 120, x1, 340):
        g += path(f"M{x-70} 120 V420 L{x} 480 L{x+70} 420 V120 Z", "#00000000")
    return g


@art("21_cracow", "In Prince Vishnevetsky's house in Cracow the Pretender, in a Polish coat, speaks with a black-robed Jesuit priest before a stone arch", [[0.5, 0.55], [0.3, 0.55], [0.72, 0.5]])
def s21():
    b = stonewall("#7a7068", "#5a544c", "#3a2a30", 6, 700) + "".join(archwin(x, 130, 190, 320, "#6a90b8", "#9a8e80", False, 7, True) for x in (230, 1180))
    b += rect(0, 0, 1600, 70, "#a8302c") + "".join(path(f"M{x} 70 l40 70 l40 -70 Z", GOLD) for x in range(0, 1600, 80))
    b += carpet(720, "#2f5a78", SILVER)
    b += dmitri(520, 890, 1.75, arms=((-70, -130), (110, -190)), mood="calm") + person(1080, 890, 1.65, "#14121a", "#8a8a98", None, None, "#6a5a4a", None, ((-80, -120), (60, -160)), mood="calm", robe=True, flip=-1)
    return svg(b, "#000", "#000")


@art("22_followers", "Russians fled from Moscow, Poles, a Cossack and a poet come to kneel to the Pretender, who receives them with his hand held out", [[0.35, 0.5], [0.7, 0.55], [0.5, 0.3]])
def s22():
    b = stonewall("#7a7068", "#5a544c", "#3a2a30", 6, 700) + rect(0, 0, 1600, 70, "#a8302c") + "".join(path(f"M{x} 70 l40 70 l40 -70 Z", GOLD) for x in range(0, 1600, 80))
    b += carpet(720, "#2f5a78", SILVER)
    b += dmitri(380, 890, 1.8, arms=((-70, -130), (140, -150)), mood="joy") + pole(800, 890, 1.5, arms=((-70, -130), (40, -150)), mood="joy", flip=-1) + cossack(1020, 890, 1.5, arms=((-70, -130), (60, -150)), mood="calm", flip=-1)
    b += boyar(1250, 890, 1.45, coat="#6a3a58", mood="bowed", tilt=10, flip=-1) + pole(1460, 890, 1.35, coat="#8a5a30", mood="joy", flip=-1)
    b += banner(1500, 700, "#a8302c", 360) + spear(130, 880, 480)
    return svg(b, "#000", "#000")


@art("23_sambor_ball", "In the lit halls of Mnishek's castle at Sambor couples dance a Polish polonaise; Marina and the Pretender lead, whispering", [[0.5, 0.55], [0.35, 0.55], [0.72, 0.55]], "flicker")
def s23():
    b = hall("#3a2c5a", "#5a4688", "#6a5030", 690, (200, 1200), "#e0c070", "#101830") + rect(0, 0, 1600, 900, "#06061a", 0, .2)
    b += "".join(candle(x, 330, 50) for x in (420, 800, 1180)) + path("M0 140 H1600", "none", "#e0c070", 6)
    b += mnishek(150, 880, 1.2, arms=((-60, -120), (50, -150)), mood="joy", flip=1)
    for i, (x, cd, cw) in enumerate(((1000, "#a8302c", "#6a4a8a"), (1260, "#2f5a78", "#a8553f"), (1480, "#2f5a48", "#4a7068"))):
        b += woman(x + 70, 840, 1.2, cw, GOLD, ("#8a5a30", "#24160f", "#e0b455")[i], None, BLACK, ((-40, -120), (60, -190)), mood="joy") + pole(x - 60, 840, 1.25, coat=cd, arms=((-60, -120), (60, -190)), mood="joy", flip=-1)
    b += marina(620, 890, 1.75, arms=((-50, -130), (80, -180)), mood="joy") + dmitri(380, 890, 1.75, arms=((-70, -130), (50, -180)), mood="calm", flip=1)
    return svg(b, "#000", "#000")


# ---------------------------------------------------------------- the fountain at night
def garden(moon=True, seed=3):
    b = stars(seed, 80) + (glow(1260, 150, 200, .22, "#fbf0c4") + circ(1260, 150, 56, "#fbf0c4") if moon else "")
    b += rect(0, 600, 1600, 300, "#1c2c3a") + path("M0 640 Q800 600 1600 650 V900 H0 Z", "#223648")
    b += "".join(tree(x, 640, h) for x, h in ((70, 520), (260, 400), (1380, 540), (1520, 400), (1170, 360)))
    b += "".join(tree(x, 620, h, "#1c3a2c") for x, h in ((470, 300), (1000, 320)))
    return b


@art("24_fountain_waiting", "Moonlit garden: the Pretender waits alone by the fountain in the lime avenue, tense and trembling, his cloak wrapped about him", [[0.45, 0.65], [0.27, 0.55], [0.63, 0.7]])
def s24():
    b = garden() + fountain(1010, 790, 1.5)
    b += dmitri(440, 880, 1.8, arms=((-40, -130), (70, -150)), mood="fear")
    b += rect(0, 0, 1600, 900, "#06061a", 0, .18)
    return svg(b, "#101830", "#2a3a58")


@art("25_marina_arrives", "Marina steps into the moonlight in a pale gown and tells the Pretender she has not come to hear sweet words but the truth", [[0.5, 0.55], [0.27, 0.5], [0.72, 0.5]])
def s25():
    b = garden(seed=9) + fountain(800, 790, 1.5)
    b += marina(1160, 890, 1.85, dress="#a8a8d8", arms=((-60, -130), (60, -150)), mood="calm", flip=-1) + dmitri(430, 880, 1.8, arms=((-60, -120), (130, -170)), mood="joy")
    b += rect(0, 0, 1600, 900, "#06061a", 0, .18)
    return svg(b, "#101830", "#2a3a58")


@art("26_confession", "The Pretender confesses he is only a runaway monk: he flings out his hands before the fountain, Marina stiff and stunned beside him", [[0.25, 0.5], [0.72, 0.5], [0.5, 0.3]])
def s26():
    b = garden(seed=11) + fountain(800, 790, 1.5)
    b += dmitri(450, 880, 1.9, arms=((-120, -230), (130, -220)), mood="angry") + marina(1150, 890, 1.85, dress="#a8a8d8", arms=((-40, -150), (40, -150)), mood="fear", flip=-1)
    b += rect(0, 0, 1600, 900, "#06061a", 0, .18)
    return svg(b, "#101830", "#2a3a58")


@art("27_marina_demands", "Marina, proud and cold, tells the kneeling Pretender to win Moscow first, then she will listen; he looks up at her from the ground", [[0.35, 0.65], [0.68, 0.4], [0.5, 0.2]])
def s27():
    b = garden(seed=13) + fountain(800, 790, 1.5)
    b += dmitri(520, 880, 1.7, arms=((-60, -110), (120, -150)), mood="sad", rot=0) 
    b += marina(1100, 890, 1.95, dress="#a8a8d8", arms=((-60, -130), (150, -200)), mood="angry", flip=-1)
    b += rect(0, 0, 1600, 900, "#06061a", 0, .18)
    return svg(b, "#101830", "#2a3a58")


# ---------------------------------------------------------------- the war
@art("28_border", "Dawn at the Lithuanian border: the Pretender and Kurbsky ride at the head of a column of riders, a striped border post at their side", [[0.4, 0.55], [0.3, 0.5], [0.8, 0.4]])
def s28():
    b = rect(0, 0, 1600, 900, "#f0d8b8") + glow(1180, 420, 300, .4, "#ffe8a8") + ground(560, "#8a9a5a", "#6a7a3a", 14, 80)
    b += path("M0 560 Q400 520 800 550 Q1200 520 1600 560 V600 H0 Z", "#6a8a5a") + "".join(pine(x, 560, h) for x, h in ((90, 220), (200, 170), (1450, 240), (1540, 190)))
    b += rect(1110, 380, 16, 260, "#e8e0d0") + "".join(path(f"M1110 {400+i*42} l16 -14 v22 l-16 14 Z", "#a8302c") for i in range(6))
    b += "".join(horse(1180 + i * 150, 770 + i * 18, .55, "#5a4a3a" if i % 2 else "#7a5a3a", 1) + spear(1160 + i * 150, 700 + i * 18, 280) for i in range(3))
    b += horse(520, 860, 1.05, "#8a5a3a") + dmitri(500, 670, .95, arms=((-60, -130), (60, -160)), mood="calm", flip=1)
    b += horse(920, 880, 1.05, "#3a3a44") + person(900, 690, .95, "#2f5a48", SILVER, "polish", "#2a2a44", "#2a1c14", "#2a1c14", arms=((-60, -130), (60, -190)), mood="joy", flip=1)
    return svg(b, "#f0d8b8", "#f6e8c8")


@art("29_duma", "Boris on the throne among the boyars and the Patriarch in the royal council, listening grimly as the Patriarch tells his tale; sweat on his brow", [[0.5, 0.45], [0.5, 0.28], [0.15, 0.6]])
def s29():
    b = hall("#6a2430", "#8a3a44", "#4a2428", 700, (260, 1140), "#d6a84a", "#9ab0c8") + carpet(715, "#3a1c28")
    b += throne(800, 720, 1.05) + boris(800, 700, 1.0, arms=((-50, -110), (40, -110)), mood="sad")
    b += patriarch(1160, 890, 1.55, arms=((-60, -120), (80, -190)), mood="calm", flip=-1) + shuisky(380, 890, 1.55, arms=((-60, -120), (60, -140)), mood="calm") + boyar(1420, 890, 1.35, coat="#6a3a58", flip=-1) + boyar(190, 890, 1.35, coat="#2f5a78")
    return svg(b, "#000", "#000")


@art("30_blind_shepherd", "In the Patriarch's tale a blind old shepherd, led by his small grandson, kneels at a child's grave in the cathedral at Uglich and his sight returns", [[0.5, 0.65], [0.5, 0.3], [0.75, 0.7]], "flicker")
def s30():
    b = stonewall("#5a5470", "#3e3a52", "#2c2630", 8, 700) + rect(0, 0, 1600, 900, "#100c20", 0, .3) + "".join(archwin(x, 120, 150, 300, "#e8c070", "#6a6478", False, 5, False) for x in (180, 1270))
    b += rect(560, 700, 480, 100, "#5a5668") + path("M580 700 H1020 V680 H580 Z", "#8a869a") + cross_orth(800, 700, 1.0, "#c8a860") + candle(660, 700, 60) + candle(940, 700, 60)
    b += person(450, 890, 1.55, "#6a5a48", "#8a7a5a", "shapka", "#4a3a2c", "#8a847c", "#c8c4bc", arms=((-60, -180), (80, -150)), mood="joy", robe=True) + person(260, 890, .85, "#8a5a30", "#c8b088", None, None, "#6a3a1e", None, ((-50, -100), (60, -120)), mood="calm", robe=True)
    b += glow(700, 560, 250, .15, "#fff4c0")
    return svg(b, "#000", "#000")


@art("31_battle", "A battle near Novgorod-Seversky: Russian soldiers flee in disorder while two foreign captains in plumed hats shout at them to turn back", [[0.5, 0.55], [0.25, 0.6], [0.8, 0.45]])
def s31():
    b = rect(0, 0, 1600, 900, "#a8a0a0") + glow(300, 300, 400, .18, "#fff0d0") + ground(560, "#7a7a5a", "#5a5a3a", 19, 70) + smoke(3, 18, 120, 520, "#8a8a98", .5)
    b += "".join(mini(x, y, 1.3, "#6a3a34", "#3a2a22", arms_up=(i % 2 == 0), flip=-1) for i, (x, y) in enumerate(((760, 740), (900, 780), (1040, 730), (1180, 790), (1340, 750), (840, 860), (1100, 870), (1280, 880))))
    b += person(300, 880, 1.55, "#2f3a5a", SILVER, "polish", "#2a2a44", "#8a5a30", "#8a5a30", arms=((-80, -190), (110, -150)), mood="angry", cape="#a8302c") + person(570, 880, 1.5, "#4a2a2a", GOLD, "polish", "#2a2a2a", "#d8c890", "#c8b070", arms=((-60, -130), (90, -170)), mood="angry", cape="#3a3a4a")
    b += banner(1480, 640, "#a8302c", 340) + spear(100, 700, 380)
    return svg(b, "#a8a0a0", "#c8b8a8")


@art("32_holy_fool", "On the cathedral square the holy fool in his iron cap sits singing, boys teasing him, as the tsar comes out of church", [[0.3, 0.62], [0.75, 0.45], [0.5, 0.25]])
def s32():
    b = rect(0, 0, 1600, 900, "#c8d8e4") + rect(300, 230, 800, 380, "#e8e2d0") + "".join(dome(x, 230, h, c, 70) for x, h, c in ((420, .9, GOLD), (700, 1.4, GOLD), (980, .9, GOLD)))
    b += rect(630, 380, 140, 230, "#4a2a2c", 8) + path("M620 380 Q700 290 780 380", "none", "#c8b078", 14) + ground(600, "#9a8a70", "#7a6a50", 5)
    b += fool(430, 880, 1.7, arms=((-50, -120), (60, -150)), mood="joy") + "".join(mini(x, 840 + (i % 2) * 20, 1.3, PEOPLE_C[i], arms_up=True) for i, x in enumerate((230, 640, 730, 560)))
    b += boris(1160, 880, 1.6, arms=((-60, -120), (60, -140)), mood="sad", flip=-1) + boyar(1400, 890, 1.45, coat="#6a3a58", flip=-1) + boyar(960, 890, 1.35, coat="#2f5a78", flip=-1)
    return svg(b, "#c8d8e4", "#e8e0d0")


@art("33_prisoner", "In the Pretender's camp at Sevsk a captured Russian nobleman stands before him, calm and plain-spoken, while Polish horsemen look on", [[0.35, 0.55], [0.7, 0.55], [0.5, 0.3]])
def s33():
    b = rect(0, 0, 1600, 900, "#d8c8a8") + ground(540, "#8a7a5a", "#6a5a3a", 20, 80) + tent(1120, 640, 1.3) + tent(240, 600, 1.0, "#c8c0b0", "#2f5a78")
    b += dmitri(780, 880, 1.8, arms=((-60, -130), (110, -150)), mood="calm", flip=-1) + person(430, 880, 1.6, "#6a5a48", "#8a7a5a", "shapka", "#3a2a22", "#4a3020", "#4a3020", arms=((-70, -110), (50, -120)), mood="calm", robe=True)
    b += pole(1130, 880, 1.45, arms=((-60, -120), (60, -140)), mood="angry", flip=-1) + cossack(1380, 880, 1.45, arms=((-60, -120), (60, -140)), mood="joy", flip=-1) + banner(1530, 760, "#a8302c", 380)
    return svg(b, "#d8c8a8", "#e8d8b8")


@art("34_forest_night", "Defeated and alone but cheerful, the Pretender sleeps in a night forest, his saddle under his head; beside him his dying horse and a watchful Pushkin", [[0.6, 0.68], [0.25, 0.6], [0.8, 0.5]], "flicker")
def s34():
    b = stars(21, 90, 380) + glow(1300, 150, 160, .18, "#fbf0c4") + circ(1300, 150, 44, "#fbf0c4") + rect(0, 560, 1600, 340, "#1c2c26")
    b += "".join(pine(x, 700, h) for x, h in ((60, 640), (220, 520), (380, 700), (1050, 620), (1220, 700), (1420, 560), (1540, 700)))
    b += horse(310, 830, 1.0, "#5a4a3a", 1, 70) if False else horse(280, 840, 1.0, "#5a4a3a", 1)
    b += path("M460 600 L560 560", "none", "#2a1c14", 6)
    b += rect(740, 820, 460, 30, "#2c1c1c", 0, .7) + dmitri(860, 800, 1.2, arms=((-60, -100), (60, -100)), mood="closed", rot=-88) 
    b += oval(1260, 790, 70, 30, "#6a4a30") + person(1080, 880, 1.25, "#2a2c3a", "#c8b078", "gorlat", "#2a2018", "#3a2a1c", "#3a2a1c", arms=((-60, -130), (60, -110)), mood="calm", robe=True) 
    b += glow(980, 800, 220, .2) + rect(0, 0, 1600, 900, "#04061a", 0, .28)
    return svg(b, "#0c1226", "#1c2c3a")


@art("35_boris_basmanov", "In the Kremlin Boris, worn but upright, tells Basmanov he will abolish the old rank-books of birth; Basmanov nods in agreement", [[0.35, 0.5], [0.72, 0.5], [0.5, 0.3]])
def s35():
    b = hall("#5a2a30", "#7a4044", "#3a2024", 700, (250, 1160), "#d6a84a", "#a8bcd0") + carpet(715, "#3a1c28")
    b += boris(430, 890, 1.8, arms=((-90, -130), (140, -170)), mood="sad") + basmanov(1130, 890, 1.65, arms=((-70, -130), (60, -150)), mood="joy", flip=-1)
    b += table(1330, 1600, 640, "#2f5a6a") + rect(1360, 600, 70, 40, "#e8dcb8") + rect(1450, 596, 70, 44, "#c8a860")
    return svg(b, "#000", "#000")


@art("36_boris_dying", "Boris falls ill on the throne; courtiers rush in alarm. He sends all away but his son, and his family and the Patriarch gather around him", [[0.4, 0.55], [0.6, 0.55], [0.8, 0.4]], "flicker")
def s36():
    b = hall("#3a1c28", "#5a2a38", "#241418", 700, (260, 1140), "#b89850", "#0a1028") + rect(0, 0, 1600, 900, "#06060f", 0, .25) + candle(300, 700, 100) + candle(1300, 700, 100)
    b += throne(700, 780, 1.1) + boris(700, 760, 1.0, arms=((-50, -90), (-10, -130)), mood="closed", tilt=10)
    b += fyodor(470, 890, 1.55, arms=((-50, -130), (70, -150)), mood="sad", flip=1) + patriarch(1010, 890, 1.55, arms=((-60, -120), (60, -180)), mood="calm", flip=-1) + xenia(1220, 890, 1.45, arms=((-40, -150), (60, -190)), mood="closed", flip=-1)
    b += boyar(180, 890, 1.35, coat="#2f5a78", mood="fear") + basmanov(1440, 890, 1.35, flip=-1, mood="sad")
    return svg(b, "#000", "#000")


@art("37_pushkin_basmanov", "In the army's headquarters Pushkin urges Basmanov to change sides; Basmanov listens, torn, his hand on his sword hilt", [[0.5, 0.5], [0.3, 0.55], [0.75, 0.5]])
def s37():
    b = rect(0, 0, 1600, 900, "#6a4a38") + "".join(path(f"M{x} 0 V900", "none", "#4a3022", 6) for x in range(0, 1600, 100)) + rect(0, 640, 1600, 260, "#3a2a1e")
    b += rect(560, 120, 480, 360, "#d8c898", 4) + path("M600 260 Q700 200 760 250 Q850 180 1000 240 M620 360 Q760 300 900 350 Q960 330 1010 380", "none", "#4a7aa8", 7) + "".join(circ(x, y, 9, CRIM) for x, y in ((700, 230), (880, 220), (760, 330), (960, 360)))
    b += banner(1360, 700, "#a8302c", 480) + banner(240, 700, "#2f5a78", 480)
    b += table(480, 1120, 650, "#3a2a1e") + paper(700, 640, 1.2) + candle(940, 650, 70)
    b += pushkin_g(360, 890, 1.65, arms=((-70, -130), (140, -190)), mood="calm") + basmanov(1180, 890, 1.65, arms=((-60, -110), (40, -140)), mood="sad", flip=-1)
    return svg(b, "#000", "#000")


@art("38_lobnoye", "On the round stone platform of the Lobnoye Mesto Pushkin addresses a huge Moscow crowd, who raise their caps and shout for Dimitri", [[0.5, 0.4], [0.5, 0.7], [0.15, 0.55]])
def s38():
    b = rect(0, 0, 1600, 900, "#c8d4e4") + kremlin(470, "#a8574a") + ground(540, "#9a8a70", "#7a6a50", 5)
    b += oval(800, 600, 200, 60, "#b8b0a0") + rect(600, 520, 400, 80, "#b8b0a0") + oval(800, 520, 200, 50, "#d0c8b8") + path("M690 520 Q800 560 910 520", "none", "#8a8070", 6)
    b += pushkin_g(800, 530, .8, arms=((-60, -120), (80, -210)), mood="joy")
    b += crowd(40, 1560, 700, 880, rows=4, per=15, seed=23, s=1.6, arms=.6)
    return svg(b, "#c8d4e4", "#e8e0d0")


@art("39_silent_people", "The last scene: the doors of the house stand shut, Mosalsky on the porch before silent Moscow people who do not cheer", [[0.5, 0.45], [0.5, 0.75], [0.3, 0.55]])
def s39():
    b = rect(0, 0, 1600, 900, "#a8b0c0") + ground(620, "#9a9484", "#7a7464", 7) + rect(380, 220, 840, 420, "#8a6a4a") + path("M350 222 L800 90 L1250 222 Z", "#5a3a34")
    b += "".join(archwin(x, 270, 120, 190, "#2c3a58", "#c8b078", False, 3, False) for x in (440, 1040)) + rect(700, 430, 200, 210, "#3a2a22", 6) + path("M800 430 V640", "none", "#c8b078", 6)
    b += rect(680, 636, 240, 22, "#6a5a4a") + boyar(800, 640, 0.9, coat="#2a2c3a", arms=((-70, -120), (50, -150)), mood="calm")
    b += crowd(40, 1560, 740, 890, rows=3, per=14, seed=31, s=1.7)
    b += rect(0, 0, 1600, 900, "#1a2030", 0, .18)
    return svg(b, "#a8b0c0", "#c8c0b0")


# ------------------------------------------------------------------ covers (3000 x 3000)
def cover(ru=False):
    b = stars(31, 170, 1900, 3000) + glow(1500, 1400, 1300, .22, "#ffd9a0")
    b += circ(2350, 520, 150, "#fbf0c4") + glow(2350, 520, 330, .2, "#fbf0c4")
    # Kremlin skyline, domes against the glow
    b += at(0, 0, 1, rect(0, 2100, 3000, 400, "#2a1424"))
    for x, h, c in ((320, 1.9, GOLD), (700, 1.4, GOLD), (1080, 2.4, GOLD), (1900, 2.1, GOLD), (2300, 1.5, GOLD), (2650, 1.9, GOLD)):
        b += dome(x, 2130, h * 1.3, c, 90, "#3a2034")
    b += "".join(rect(x, 2020, 60, 90, "#3a2034") for x in range(0, 3000, 120))
    # the cap of Monomakh, large, with a faint shadow of a small boy behind it
    cap = path("M-200 0 Q-210 -170 0 -240 Q210 -170 200 0 Z", GOLD) + path("M-206 8 Q0 -40 206 8 L190 70 Q0 20 -190 70 Z", "#6a4430") + path("M0 -240 V-330 M-34 -296 H34", "none", GOLD, 18)
    cap += circ(0, -120, 24, CRIM) + circ(-90, -80, 14, "#f6d268") + circ(90, -80, 14, "#f6d268") + path("M-150 -60 Q-100 -150 -40 -140", "none", "#f6d268", 8, .6)
    b += glow(1500, 1750, 700, .3, "#ffd070") + at(1500, 2180, 3.3, cap)
    b += path("M1140 2180 H1860 L2000 3000 H1000 Z", "#5a1c28") + path("M1140 2180 H1860", "none", GOLD, 14)
    b += boris(780, 2960, 3.1, arms=((-80, -130), (110, -170)), mood="sad", cap=None) + dmitri(2300, 2960, 3.1, arms=((-70, -130), (100, -120)), mood="calm", flip=-1)
    b += marina(1960, 2990, 2.4, arms=((-50, -130), (60, -130)), mood="calm", flip=-1) + xenia(1130, 2990, 2.3, arms=((-40, -130), (60, -140)), mood="sad")
    author = "АЛЕКСАНДР ПУШКИН" if ru else "ALEXANDER PUSHKIN"
    title = ["Борис", "Годунов"] if ru else ["Boris", "Godunov"]
    b += f'<text x="1500" y="260" text-anchor="middle" font-family="Georgia, serif" font-size="108" letter-spacing="24" fill="#ffe08a">{author}</text><path d="M1180 340 H1820" stroke="#e0ac3c" stroke-width="8"/>'
    b += "".join(f'<text x="1500" y="{640+i*330}" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="330" fill="#fff8e8">{t}</text>' for i, t in enumerate(title))
    return svg(b, "#1a1230", "#5a2030", 3000, 3000)


def write():
    os.makedirs("art", exist_ok=True)
    for n, (fn, *_) in REG.items():
        open(f"art/{n}.svg", "w", encoding="utf-8").write(fn())
    if "cover" in globals():
        open("art/cover.svg", "w", encoding="utf-8").write(cover())
        open("art/cover_ru.svg", "w", encoding="utf-8").write(cover(True))


if __name__ == "__main__":
    write()
    print("wrote", len(REG), "pictures")

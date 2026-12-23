#!/usr/bin/env python3
"""The illustrations of The Stationmaster: art/*.svg (1600x900) and the two covers (3000x3000). Flat storybook drawing in the house style (helpers in
artlib.py). Warm browns and greens for the post station, a cold grey Petersburg, an autumn dusk for the grave. Samson Vyrin is always the same:
a green long frock-coat with three medals on faded ribbons (grey and bent in the later pictures); Dunya a girl with a long brown braid and a blue
sarafan, later a lady in a hat; Minsky a hussar. The five pictures of the Prodigal Son (04-08) are drawn as hand-coloured German prints and appear
again, small, on the wall of the station room, and as one plate (plate_prodigal). Run in this folder."""
import math, os, random
from artlib import *
from artlib import _id, _ids


# ---------------------------------------------------------------- people
def vyrin(x, y, s=1.0, flip=1, age="mid", arms="down", mouth="calm", medals=True):
    coat = "#4f6e48"
    b = legs("#3a342c", "#1c140e")
    b += path("M-44 -266 C-20 -284 24 -284 48 -266 L60 -84 L-60 -84 Z", coat) + path("M2 -262 L4 -86", "none", "#2c3c2a", 5)
    if medals:
        for xx in (-24, 0, 24):
            b += rect(xx - 4, -262, 8, 30, "#b8a98a") + circ(xx, -226, 8, GOLD) + circ(xx, -226, 4, "#e8c870")
    b += path("M-40 -150 L-34 -90", "none", "#2c3c2a", 4)
    hair = {"mid": "#8a8478", "old": "#e4e0d8"}.get(age, "#8a8478")
    b += circ(4, -312, 31, "#dcae8c") + face("#dcae8c", hair, mouth)
    b += path("M-28 -312 C-36 -354 36 -360 36 -318 C18 -338 -8 -334 -28 -312 Z", hair)
    if age == "old":
        b += path("M-14 -296 q-4 14 2 22 M22 -298 q4 12 -2 20", "none", "#a8826a", 2.5) + "".join(circ(a, c, 1.6, "#9a9486") for a, c in ((-8, -286), (0, -282), (10, -285), (18, -288), (-2, -276), (8, -274)))
    if arms == "down":
        b += limb([(-38, -252), (-56, -190), (-50, -130)], coat, 24, "#dcae8c", 13) + limb([(38, -252), (58, -190), (54, -130)], coat, 24, "#dcae8c", 13)
    elif arms == "clasp":
        b += limb([(-38, -252), (-52, -192), (8, -176)], coat, 24, "#dcae8c", 13) + limb([(38, -252), (56, -190), (14, -174)], coat, 24, "#dcae8c", 13)
    elif arms == "plead":
        b += limb([(-38, -252), (-30, -200), (50, -226)], coat, 24, "#dcae8c", 13) + limb([(38, -252), (66, -204), (58, -232)], coat, 24, "#dcae8c", 13)
    elif arms == "wave":
        b += limb([(-38, -252), (-56, -190), (-50, -130)], coat, 24, "#dcae8c", 13) + limb([(38, -252), (92, -262), (104, -332)], coat, 24, "#dcae8c", 13)
    elif arms == "open":
        b += limb([(-38, -252), (-92, -224), (-120, -184)], coat, 24, "#dcae8c", 13) + limb([(38, -252), (96, -224), (128, -184)], coat, 24, "#dcae8c", 13)
    elif arms == "point":
        b += limb([(-38, -252), (-56, -190), (-50, -130)], coat, 24, "#dcae8c", 13) + limb([(38, -252), (92, -240), (140, -246)], coat, 24, "#dcae8c", 13)
    elif arms == "staff":
        b += limb([(-38, -252), (-56, -190), (-50, -130)], coat, 24, "#dcae8c", 13) + limb([(38, -252), (66, -196), (78, -176)], coat, 24, "#dcae8c", 13)
        b += line(80, -340, 92, 2, "#5a3a20", 9)
    if age == "old":
        b = rot(b, 5, 0, 0)
    return g(b, x, y, s, flip)


def dunya(x, y, s=1.0, flip=1, arms="down", mouth="smile", sew=False, apron=True):
    """The girl: a long brown braid, a red ribbon, a blue sarafan over a white blouse."""
    b = rect(-24, -30, 18, 30, INK) + rect(10, -30, 18, 30, INK)
    b += path("M-34 -176 L34 -176 L72 -12 Q0 8 -72 -12 Z", "#4f6f9a") + path("M-70 -34 Q0 -12 70 -34", "none", "#d9b45a", 5)
    if apron:
        b += path("M-26 -170 L26 -170 L44 -30 Q0 -18 -44 -30 Z", "#f1ebdd") + path("M-26 -170 L26 -170", "none", "#c9bba0", 3)
    b += path("M-40 -262 C-16 -278 20 -278 42 -262 L36 -176 L-36 -176 Z", "#f1ebdd") + path("M-34 -214 L-26 -176 L26 -176 L34 -214 Q0 -194 -34 -214 Z", "#4f6f9a")
    b += rect(-8, -290, 22, 22, SKIN) + circ(4, -314, 31, SKIN) + face(SKIN, "#3a2418", mouth, True)
    b += circ(-4, -314, 5.2, "#fff") + circ(19, -314, 5.2, "#fff") + circ(-4, -314, 3.8, "#3a6ab0") + circ(19, -314, 3.8, "#3a6ab0")
    b += path("M-30 -310 C-40 -362 40 -368 38 -316 C26 -338 10 -342 4 -332 C-6 -342 -22 -334 -30 -310 Z", "#5a3a22")
    b += path("M-30 -318 C-52 -290 -50 -230 -44 -170", "none", "#5a3a22", 15) + circ(-44, -166, 9, "#b8302e")
    b += path("M-28 -338 q30 -22 62 -2", "none", "#b8302e", 6)
    def arm(pts, hand=True):
        return limb(pts, "#f1ebdd", 24, SKIN if hand else None, 12)
    if arms == "down":
        b += arm([(-36, -252), (-52, -196), (-44, -150)]) + arm([(38, -252), (56, -196), (48, -150)])
    elif arms == "tray":
        b += arm([(-36, -252), (-30, -206), (40, -214)]) + arm([(38, -252), (60, -206), (70, -214)])
        b += ell(54, -218, 46, 10, "#b8b8c0") + path("M30 -228 h48 l-6 -26 h-36 Z", "#d9b45a")
    elif arms == "sew":
        b += arm([(-36, -252), (-52, -196), (20, -176)]) + arm([(38, -252), (60, -200), (30, -170)])
        b += path("M-4 -188 L54 -168 L40 -140 L-14 -160 Z", "#d8d0e0")
    elif arms == "raised":
        b += arm([(-36, -252), (-70, -214), (-50, -280)]) + arm([(38, -252), (80, -216), (70, -284)])
    elif arms == "offer":
        b += arm([(-36, -252), (-52, -196), (-44, -150)]) + arm([(38, -252), (86, -226), (130, -226)])
    return g(b, x, y, s, flip)


def hussar(x, y, s=1.0, flip=1, kind="hussar", mouth="calm", arms="down"):
    """Minsky. hussar: dark blue dolman with gold braid, red breeches; traveller: greatcoat and tall shaggy Circassian cap; gown: dressing-gown and red skullcap."""
    skin = "#e2b896"
    b = ""
    if kind == "gown":
        b += rect(-30, -30, 24, 30, "#2a1a14") + rect(8, -30, 24, 30, "#2a1a14")
        b += path("M-46 -266 C-22 -284 26 -284 50 -266 L70 -20 L-70 -20 Z", "#8a3a2a") + path("M-6 -270 L6 -22", "none", "#5a2018", 5) + path("M-44 -150 Q4 -134 48 -150", "none", GOLD, 7)
        b += path("M-14 -276 L4 -240 L22 -276 Z", "#efe6d2")
        b += circ(4, -312, 31, skin) + face(skin, "#1a120c", mouth) + path("M-4 -296 q16 -8 32 -2", "none", "#1a120c", 6)
        b += path("M-28 -318 C-30 -362 36 -366 38 -322 C20 -340 -8 -338 -28 -318 Z", "#1a120c") + path("M-26 -330 C-24 -362 30 -364 34 -334 Z", "#b02a2a")
    elif kind == "traveller":
        b += legs("#2c2a30", INK)
        b += path("M-50 -268 C-24 -288 28 -288 54 -268 L72 -40 L-72 -40 Z", "#5a5a50") + path("M2 -268 L4 -44", "none", "#3a3a32", 5)
        b += path("M-52 -266 C-30 -240 30 -240 56 -266 L50 -226 C20 -204 -20 -204 -48 -226 Z", "#c8b8a0")
        b += circ(4, -312, 31, skin) + face(skin, "#14100c", mouth) + path("M-6 -296 q16 -8 34 -2", "none", "#14100c", 6)
        b += path("M-34 -326 C-40 -392 46 -398 46 -326 C26 -344 -10 -342 -34 -326 Z", "#3a3028") + "".join(path(f"M{a} -330 l{d} -26", "none", "#5a4a3a", 3) for a, d in ((-24, -6), (-8, 4), (10, -4), (28, 6)))
    else:
        b += limb([(-18, -150), (-22, -14)], "#9a2a30", 28) + limb([(18, -150), (24, -14)], "#9a2a30", 28)
        for xx in (-22, 24):
            b += path(f"M{xx-16} -70 L{xx-16} 2 L{xx+32} 2 C{xx+36} -14 {xx+18} -20 {xx+16} -28 L{xx+16} -70 Z", "#14100c")
        b += path("M-44 -266 C-20 -284 24 -284 46 -266 L48 -140 L-48 -140 Z", "#26345a")
        b += "".join(path(f"M-34 {yy} L34 {yy}", "none", GOLD, 6) for yy in (-244, -222, -200, -178, -156)) + path("M2 -268 L4 -140", "none", GOLD, 5)
        b += path("M-52 -262 C-82 -230 -70 -170 -52 -150 L-44 -250 Z", "#5a3a30")
        b += circ(4, -312, 31, skin) + face(skin, "#14100c", mouth) + path("M-4 -296 q16 -8 32 -2", "none", "#14100c", 6)
        b += path("M-28 -318 C-30 -350 36 -352 38 -320 C20 -336 -8 -334 -28 -318 Z", "#1a120c")
        b += path("M-26 -338 L-22 -388 C0 -404 24 -396 34 -388 L38 -338 Z", "#1c1c28") + path("M-26 -346 L38 -346", "none", GOLD, 5) + path("M10 -388 q6 -30 16 -22", "none", "#e8e0d0", 6)
    col = {"gown": "#8a3a2a", "traveller": "#5a5a50"}.get(kind, "#26345a")
    if arms == "down":
        b += limb([(-38, -252), (-56, -194), (-50, -138)], col, 24, skin, 13) + limb([(38, -252), (58, -194), (54, -138)], col, 24, skin, 13)
    elif arms == "whip":
        b += limb([(-38, -252), (-56, -194), (-50, -138)], col, 24, skin, 13) + limb([(38, -252), (86, -250), (108, -312)], col, 24, skin, 13) + path("M108 -314 C150 -340 190 -300 214 -340", "none", "#3a2a1c", 5)
    elif arms == "hand":
        b += limb([(-38, -252), (-56, -194), (-50, -138)], col, 24, skin, 13) + limb([(38, -252), (80, -214), (124, -208)], col, 24, skin, 13)
    elif arms == "head":
        b += limb([(-38, -252), (-56, -194), (-50, -138)], col, 24, skin, 13) + limb([(38, -252), (70, -272), (30, -326)], col, 24, skin, 13)
    elif arms == "curls":
        b += limb([(-38, -252), (-56, -194), (-50, -138)], col, 24, skin, 13)
    elif arms == "grab":
        b += limb([(-38, -252), (20, -236), (110, -246)], col, 24, skin, 13) + limb([(38, -252), (92, -226), (130, -240)], col, 24, skin, 13)
    return g(b, x, y, s, flip)


def vanka(x, y, s=1.0, flip=1, arms="down", mouth="smile"):
    """A ragged red-haired boy with one eye."""
    b = limb([(-12, -90), (-14, -6)], "#7a6a52", 20) + limb([(14, -90), (18, -6)], "#7a6a52", 20) + ell(-14, 0, 16, 6, "#b88c6c") + ell(20, 0, 16, 6, "#b88c6c")
    b += path("M-34 -170 C-14 -186 24 -186 38 -170 L42 -84 L-38 -84 Z", "#a89a82") + path("M-18 -140 h18 v16 h-18 Z", "#7a6a52") + path("M12 -112 l16 4 l-4 14 l-14 -4 Z", "#8a5a42")
    b += circ(4, -214, 27, "#dcae8c") + circ(8, -214, 4, INK) + path("M-20 -214 q8 6 16 0", "none", INK, 4)
    b += path("M-26 -222 C-34 -258 24 -270 34 -236 C28 -232 22 -242 14 -240 C8 -250 -12 -244 -26 -222 Z", "#c4542a") + "".join(path(f"M{a} -246 l{d} -14", "none", "#c4542a", 6) for a, d in ((-16, -8), (-2, 4), (14, 8)))
    b += path("M-6 -196 q10 8 22 0" if mouth == "smile" else "M-6 -192 q10 -6 22 0", "none", "#7a3a30", 3)
    if arms == "down":
        b += limb([(-30, -164), (-38, -118), (-32, -78)], "#a89a82", 16, "#dcae8c", 9) + limb([(34, -164), (44, -118), (38, -78)], "#a89a82", 16, "#dcae8c", 9)
    elif arms == "point":
        b += limb([(-30, -164), (-38, -118), (-32, -78)], "#a89a82", 16, "#dcae8c", 9) + limb([(34, -164), (80, -150), (122, -158)], "#a89a82", 16, "#dcae8c", 9)
    elif arms == "run":
        b += limb([(-30, -164), (-66, -140), (-80, -176)], "#a89a82", 16, "#dcae8c", 9) + limb([(34, -164), (74, -134), (96, -170)], "#a89a82", 16, "#dcae8c", 9)
    return g(b, x, y, s, flip)


def elder(x, y, s=1.0, flip=1, robe="#8a4a3a", arms="bless"):
    """The father of the prodigal son: nightcap, dressing-gown, white hair."""
    b = man(0, 0, 1, 1, robe, "#d8d4cc", "#d8d4cc", "calm", "down")
    b += path("M-52 -112 L-66 -26 L70 -26 L52 -112 Z", robe) + path("M0 -250 L4 -30", "none", "#5a2a20", 4)
    b += path("M-30 -326 C-30 -388 40 -388 38 -326 Z", "#f4f0e6") + circ(24, -380, 7, "#f4f0e6") + path("M-32 -330 H40", "none", "#d8d0c0", 6)
    if arms == "bless":
        b += limb([(34, -252), (80, -240), (110, -290)], robe, 23, SKIN, 13)
    elif arms == "open":
        b += limb([(34, -252), (96, -240), (140, -262)], robe, 23, SKIN, 13) + limb([(-34, -252), (-80, -240), (-120, -262)], robe, 23, SKIN, 13)
    return g(b, x, y, s, flip)


def youth(x, y, s=1.0, flip=1, rags=False, mouth="calm", arms="down", hat=True):
    coat = "#6a5a48" if rags else "#2f3f78"
    b = man(0, 0, 1, 1, coat, "#4a3220", None, mouth, "down", False)
    if rags:
        b += path("M-40 -130 l10 14 l10 -12 l12 16 l10 -14", "none", "#3a2e22", 4) + path("M-30 -200 l12 8 l-6 14 Z", "#8a7a62")
    if hat:
        b += path("M-34 -334 L4 -392 L46 -334 Z", "#1c1a20") + path("M-34 -334 L46 -334", "none", GOLD if not rags else "#6a5a48", 4)
    if arms == "take":
        b += limb([(34, -252), (84, -226), (118, -206)], coat, 23, SKIN, 13) + circ(126, -196, 14, "#b9a24a") + rect(110, -190, 34, 30, "#8a6a30", 4)
    elif arms == "glass":
        b += limb([(34, -250), (66, -214), (94, -246)], coat, 23, SKIN, 13) + path("M88 -290 h26 l-8 34 h-10 Z", "#d94a4a")
    return g(b, x, y, s, flip)


def stout(x, y, s=1.0, flip=1):
    b = lady(0, 0, 1, 1, "#7a5a3a", "#6a4a30", "clasp", "calm") + path("M-70 -190 L70 -190 L96 -110 L-96 -110 Z", "#7a5a3a")
    b += path("M-34 -170 L34 -170 L56 -30 L-56 -30 Z", "#e8e0d0", 'opacity=".9"') + path("M-30 -334 C-26 -392 40 -392 38 -334 C20 -352 -10 -350 -30 -334 Z", "#b8302e")
    return g(b, x, y, s, flip)


def horse(x, y, s=1.0, flip=1, col="#6a4a32", mane="#24160e", head="up", legs_=0):
    b = ""
    for lx, d in ((-92, -6), (-60, 8), (70, -10), (100, 6)):
        b += limb([(lx, -130), (lx + d + legs_, -60), (lx + d * 1.4 + legs_, -6)], col, 20) + ell(lx + d * 1.4 + legs_, -2, 14, 8, "#1c120c")
    b += path("M-128 -196 C-140 -150 -120 -120 -80 -120 L90 -120 C130 -120 140 -190 120 -230 C60 -250 -60 -250 -128 -196 Z", col)
    b += path("M-126 -206 C-170 -190 -176 -140 -166 -70", "none", mane, 14) + path("M-130 -200 C-188 -180 -190 -120 -180 -56", "none", mane, 8)
    ny = -300 if head == "up" else -230
    b += path(f"M96 -226 C120 -262 132 {ny} 150 {ny-8} L192 {ny+16} C172 {ny+60} 152 -210 130 -170 Z", col)
    b += path(f"M146 {ny-6} C176 {ny-24} 220 {ny-6} 244 {ny+40} L232 {ny+54} C206 {ny+40} 184 {ny+38} 164 {ny+22} Z", col)
    b += path(f"M150 {ny-4} C140 {ny-40} 130 {ny-50} 120 {ny-60}", "none", mane, 12) + path(f"M152 {ny-8} l-4 -26 l16 12 Z", col) + circ(184, ny + 8, 4, INK)
    b += path(f"M124 -240 C128 {ny+20} 140 {ny} 150 {ny+4}", "none", "#8a2a2a", 8) + ell(104, -214, 24, 24, "none", 'stroke="#8a2a2a" stroke-width="8"')
    return g(b, x, y, s, flip)


def wheel(x, y, r, col="#6a4426"):
    b = circ(x, y, r, "none", f'stroke="{col}" stroke-width="{max(6, r*.12):.0f}"') + circ(x, y, r * .12, col)
    b += "".join(line(x, y, x + r * math.cos(a * math.pi / 6), y + r * math.sin(a * math.pi / 6), col, max(3, r * .05)) for a in range(12))
    return b


def kibitka(x, y, s=1.0, flip=1, hood=True):
    b = wheel(-70, -58, 58) + wheel(86, -58, 58)
    b += path("M-120 -90 L134 -90 L150 -150 L-124 -150 Z", "#8a5a2a") + path("M-124 -150 L150 -150", "none", "#5a3a1c", 8)
    if hood:
        b += path("M-100 -150 C-96 -290 70 -310 140 -150 Z", "#5a4030") + "".join(path(f"M{a} -156 C{a-8} -240 {a+20} -270 {a+40} -280", "none", "#3a281c", 4) for a in (-70, -30, 10, 50))
    b += line(150, -118, 330, -150, "#4a2c14", 10)
    return g(b, x, y, s, flip)


def droshky(x, y, s=1.0, flip=1):
    b = wheel(-60, -52, 52, "#2a2a30") + wheel(70, -52, 52, "#2a2a30")
    b += path("M-110 -110 C-110 -170 -20 -170 20 -120 L110 -120 L110 -88 L-110 -88 Z", "#1c2a48") + path("M-100 -122 L-4 -122", "none", "#5a6a98", 6)
    b += line(110, -104, 280, -130, "#1a1a20", 9)
    return g(b, x, y, s, flip)


def pig(x, y, s=1.0, flip=1):
    b = ell(0, -48, 62, 40, "#e4a8a0") + ell(66, -52, 28, 24, "#e4a8a0") + ell(92, -48, 12, 10, "#c8847c") + circ(70, -64, 3, INK) + path("M52 -78 l-8 -18 l22 8 Z", "#d4948c")
    b += "".join(limb([(a, -22), (a, -2)], "#d49890", 14) for a in (-40, -16, 24, 46)) + path("M-60 -60 q-20 -14 -10 -30 q10 -4 6 10", "none", "#d49890", 6)
    return g(b, x, y, s, flip)


def calf(x, y, s=1.0, flip=1):
    b = ell(0, -80, 80, 44, "#e6dcc8") + ell(84, -108, 30, 26, "#e6dcc8") + circ(96, -112, 3, INK) + ell(110, -100, 14, 10, "#d4a898") + path("M70 -128 l-12 -22 l26 8 Z", "#d4c8b0")
    b += "".join(limb([(a, -50), (a + 2, -4)], "#e6dcc8", 16) for a in (-56, -32, 36, 58)) + path("M-78 -94 q-26 10 -22 40", "none", "#e6dcc8", 8)
    return g(b, x, y, s, flip)


def pug(x, y, s=1.0, flip=1):
    b = ell(0, -34, 34, 24, "#14100e") + circ(34, -52, 20, "#14100e") + ell(48, -44, 9, 7, "#3a3028") + path("M22 -68 l-8 -14 l16 4 Z", "#0a0808") + circ(40, -56, 3, "#e8d8a0") + path("M-32 -44 q-14 -8 -6 -20", "none", "#14100e", 6)
    b += "".join(limb([(a, -14), (a, -1)], "#14100e", 9) for a in (-20, -6, 14, 26))
    return g(b, x, y, s, flip)


# ---------------------------------------------------------------- places
def cloudy(h=380, col="#9aa0a8", seed=3):
    r = R(seed)
    return "".join(ell(r.uniform(0, W), r.uniform(20, h), r.uniform(140, 300), r.uniform(26, 52), col, op(f"{r.uniform(.4, .8):.2f}")) for _ in range(9))


def verst_post(x, y, s=1.0):
    b = rect(-16, -170, 32, 170, "#efe6d2") + "".join(path(f"M-16 {-170+k*34} L16 {-170+k*34+22} L16 {-170+k*34+34} L-16 {-170+k*34+12} Z", "#1c1a20") for k in range(5))
    b += path("M-18 -170 C-18 -196 18 -196 18 -170 Z", "#c84a30")
    return g(b, x, y, s)


def eagle(x, y, s=1.0):
    b = ell(0, 0, 26, 18, "#1c1a20") + circ(-22, -16, 9, "#1c1a20") + circ(22, -16, 9, "#1c1a20") + path("M-26 -2 L-70 -26 L-52 4 Z M26 -2 L70 -26 L52 4 Z", "#1c1a20") + path("M-10 14 l-4 18 l14 -10 l14 10 l-4 -18 Z", "#1c1a20")
    b += path("M-34 -26 h8 l-4 -12 Z M26 -26 h8 l-4 -12 Z", GOLD)
    return g(b, x, y, s)


def post_house(x, y, s=1.0, worn=False, door=True):
    wall = "#7a6048" if not worn else "#6a5a4c"
    b = rect(-250, -190, 500, 190, wall) + "".join(line(-250, -190 + k * 32, 250, -190 + k * 32, "#4a3626", 3) for k in range(1, 6))
    b += path("M-290 -186 L-180 -300 L180 -300 L290 -186 Z", "#5a4640" if not worn else "#4a4440") + "".join(line(-260 + k * 40, -192, -190 + k * 34, -296, "#3a2c28", 3) for k in range(0, 14))
    b += rect(-50, -168, 100, 168, "#2c1c12") + rect(-66, -176, 132, 14, "#4a3424") + rect(-58, -100, 14, 100, "#4a3424") + rect(44, -100, 14, 100, "#4a3424")
    for xx in (-190, 120):
        b += rect(xx, -150, 70, 76, "#e8dcc0") + rect(xx + 8, -142, 54, 60, "#ffcf7a" if not worn else "#4a5a68") + line(xx + 35, -142, xx + 35, -82, "#e8dcc0", 5) + line(xx + 8, -112, xx + 62, -112, "#e8dcc0", 5)
        if not worn:
            b += "".join(circ(xx + 14 + k * 20, -66, 10, "#4f8a46") + circ(xx + 14 + k * 20, -76, 5, "#e07a8a") for k in range(3))
    b += rect(-80, -240, 160, 40, "#3a2c20", 4) + eagle(0, -222, .8)
    b += rect(-290, 0, 580, 14, "#4a3a2c", 0, op(.6))
    return g(b, x, y, s)


def grass_ground(y0, c1="#6a8a4a", c2="#3e5a30"):
    return vgrad(0, y0, W, H - y0, c1, c2)


def road(y0=560, col1="#b09870", col2="#8a7250", far=380):
    b = path(f"M{800-far*.12:.0f} {y0} L{800+far*.12:.0f} {y0} L1700 {H} L-100 {H} Z", col1)
    r = R(9)
    b += "".join(path(f"M{800-far*.12+k*40:.0f} {y0} L{k*130-100:.0f} {H}", "none", col2, 4, op(.5)) for k in range(0, 12, 3)) + "".join(ell(r.uniform(300, 1300), r.uniform(y0 + 40, H - 10), r.uniform(20, 60), r.uniform(5, 12), "#6a5a8a", op(.35)) for _ in range(5))
    return b


def interior(mood="day", worn=False, prints=True, bed=True, table_=True, patched=False):
    """The station room: plank wall, stove, window with balsam pots, a bed with a motley curtain, the five prints of the prodigal son."""
    dark = {"day": 0.0, "eve": 0.28, "night": 0.45}[mood]
    b = room("#a98a5a" if not worn else "#8f7a58", "#9c7d50" if not worn else "#86724f", "#5a3a22", 720)
    # stove
    b += rect(30, 330, 210, 390, "#e8e0d0") + path("M30 330 L240 330 L226 300 L44 300 Z", "#d2c8b4") + path("M70 560 Q135 470 200 560 L200 640 L70 640 Z", "#2a1c14") + rect(30, 700, 210, 20, "#b8ae9a")
    # prints
    if prints:
        for k in range(5):
            px = 285 + k * 232
            b += rect(px - 8, 62, 214, 128, "#3a2a1c") + g(print_body(k, False), px, 70, .134)
    # window
    sky = {"day": "#bfe0ee", "eve": "#e8b878", "night": "#1c2848"}[mood]
    b += window(1330, 220, 190, 250, sky, "#8a3a34" if not worn else "#6a4a44")
    if mood == "night":
        b += "".join(circ(1340 + (k * 47) % 180, 230 + (k * 61) % 230, 2.2, "#f4f6ff") for k in range(24))
    if not worn:
        b += "".join(circ(1348 + k * 56, 496, 22, "#4f8a46") + circ(1348 + k * 56, 478, 9, "#e07a8a") + rect(1338 + k * 56, 506, 22, 22, "#a8603a") for k in range(3))
    # bed with a motley curtain
    if bed:
        b += rect(1180, 560, 400, 160, "#5a3a22") + rect(1190, 520, 380, 60, "#d8cfba" if not worn else "#b8ae98") + ell(1280, 520, 70, 22, "#f1ebdd") + rect(1170, 700, 420, 30, "#4a2e1a")
        b += path("M1500 300 L1590 300 L1590 720 L1500 720 C1530 600 1490 460 1500 300 Z", "#a8483a") + "".join(rect(1500 + k * 22, 300, 8, 420, "#e8dcc0", 0, op(.55)) for k in range(4))
    # table with samovar
    if table_:
        b += table(330, 640, 420, "#6a4426", 90, "#efe6d2" if not worn else None)
        if not worn:
            b += ell(420, 600, 40, 10, "#c8a050") + path("M392 540 h56 l8 52 h-72 Z", "#d8a83a") + rect(412, 520, 16, 22, "#b88a30") + ell(420, 520, 36, 10, "#e8c860")
    if dark:
        b += rect(0, 0, W, H, "#0a0818", 0, op(dark))
    if worn:
        b += rect(0, 0, W, H, "#7a7468", 0, op(.14))
    return b


def print_paper(inner, k):
    b = rect(0, 0, W, H, "#e7dab6") + rect(70, 50, 1460, 800, "#efe4c4")
    i = _id()
    b += f'<defs><clipPath id="{i}"><rect x="110" y="86" width="1380" height="728"/></clipPath></defs><g clip-path="url(#{i})">{inner}</g>'
    b += rect(110, 86, 1380, 728, "none", 0, 'stroke="#3a2a1c" stroke-width="6"') + rect(96, 72, 1408, 756, "none", 0, 'stroke="#3a2a1c" stroke-width="2"')
    b += rect(0, 0, W, H, "#c8a050", 0, op(.14))
    numerals = ["I", "II", "III", "IV", "V"]
    b += f'<text x="800" y="868" font-family="Lora, Georgia, serif" font-size="34" text-anchor="middle" fill="#6a5238" letter-spacing="10">{numerals[k]}</text>'
    return b


def print_body(k, vignette=False):
    return PRINTS[k]()


def p_print1():
    b = vgrad(110, 86, 1380, 728, "#bcd4e0", "#eee4c0") + grass_ground(560, "#a2b678", "#7a9a58")
    b += path("M700 560 C900 600 1100 640 1500 620 L1500 720 C1100 700 900 680 600 640 Z", "#c8b080") + path("M1180 580 q40 -200 20 -340", "none", "#5a4026", 18) + ell(1200, 240, 110, 76, "#5a8a46")
    b += rect(190, 300, 300, 270, "#f4ecd8") + path("M170 300 L340 170 L510 300 Z", "#b8483a") + rect(300, 410, 80, 160, "#5a3a22") + rect(220, 340, 60, 60, "#6a7a9a") + rect(410, 340, 60, 60, "#6a7a9a") + rect(420, 170, 36, 80, "#b8a890")
    b += elder(520, 700, 1.25, 1, "#8a4a3a", "bless") + youth(840, 700, 1.25, -1, False, "calm", "take")
    b += rect(930, 560, 60, 40, "#8a6a42", 6) + path("M900 520 l60 -50", "none", "#5a3a22", 6)
    return print_paper(b, 0)


def p_print2():
    b = rect(110, 86, 1380, 728, "#7a3a38") + rect(110, 640, 1380, 174, "#5a3a28") + "".join(rect(a, 86, 30, 560, "#6a2e30") for a in range(130, 1490, 120))
    b += path("M600 86 L800 190 L1000 86", "none", GOLD, 6) + "".join(rect(a, 190, 6, 40, "#fff2c0") + circ(a + 3, 184, 8, "#ffc860") for a in (640, 720, 800, 880, 960))
    b += table(300, 620, 1000, "#4a2c1c", 160, "#efe6d2")
    for xx, col in ((420, "#2a5a3a"), (480, "#6a2030"), (1100, "#2a5a3a")):
        b += rect(xx, 540, 28, 80, col, 6) + rect(xx + 8, 510, 12, 34, col)
    b += "".join(path(f"M{xx} 600 h26 l-6 -34 h-14 Z", "#e6c8c8") for xx in (700, 780, 900, 1000))
    b += man(260, 790, .98, 1, "#2a4a3a", "#2a1a10", None, "smile", "glass") + youth(640, 800, 1.1, 1, False, "laugh", "glass", False)
    b += lady(900, 800, 1.0, -1, "#b83a5a", "#3a2418", "clasp", "smile", None) + man(1130, 800, 1.0, -1, "#5a2a5a", "#1a120c", "#1a120c", "smile", "down") + lady(1360, 800, .96, -1, "#2a6a8a", "#8a5a2a", "clasp", "smile", None)
    return print_paper(b, 1)


def p_print3():
    b = vgrad(110, 86, 1380, 728, "#9aa0a8", "#cfc8b0") + cloudy(300, "#7a8088", 4) + grass_ground(520, "#8a9a62", "#5a7040")
    b += "".join(rect(a, 440, 14, 130, "#5a4026") for a in range(130, 1490, 120)) + line(110, 470, 1490, 470, "#5a4026", 12) + line(110, 520, 1490, 520, "#5a4026", 12)
    b += path("M860 760 L1100 760 L1130 700 L830 700 Z", "#5a3a22") + ell(980, 704, 140, 14, "#8a6a42")
    b += pig(900, 780, 1.5, 1) + pig(1150, 800, 1.3, -1) + pig(1340, 770, 1.1, -1)
    b += youth(450, 800, 1.5, 1, True, "sad", "down")
    return print_paper(b, 2)


def p_print4():
    b = vgrad(110, 86, 1380, 728, "#c0d6e2", "#f0e6c4") + grass_ground(560, "#a2b678", "#7a9a58")
    b += rect(1050, 240, 380, 330, "#f4ecd8") + path("M1020 240 L1240 90 L1460 240 Z", "#b8483a") + rect(1200, 380, 90, 190, "#5a3a22") + rect(1090, 290, 70, 70, "#6a7a9a") + rect(1340, 290, 70, 70, "#6a7a9a")
    b += path("M200 600 C500 640 800 650 1250 580 L1250 640 C800 720 500 700 200 660 Z", "#c8b080")
    b += elder(980, 780, 1.55, -1, "#8a4a3a", "open")
    k = g(path("M-44 -210 C-20 -226 24 -226 46 -210 L60 -40 L-70 -40 Z", "#6a5a48") + ell(-40, -12, 76, 16, "#4a3e30") + circ(4, -250, 30, SKIN) + face(SKIN, "#4a3220", "sad").replace("-314", "-252").replace("-324", "-262").replace("-325", "-263").replace("-312", "-250").replace("-296", "-234").replace("-286", "-224").replace("-283", "-221") + limb([(30, -200), (90, -250), (110, -300)], "#6a5a48", 22, SKIN, 13) + limb([(-30, -200), (-60, -250), (-30, -310)], "#6a5a48", 22, SKIN, 13) + path("M-34 -270 L4 -328 L40 -270 Z", "#1c1a20"), 560, 760, 1.55)
    b += k
    return print_paper(b, 3)


def p_print5():
    b = vgrad(110, 86, 1380, 728, "#bccfdc", "#ecdfb8") + grass_ground(560, "#a2b678", "#7a9a58")
    b += rect(820, 200, 560, 380, "#f4ecd8") + path("M790 200 L1100 60 L1410 200 Z", "#b8483a") + "".join(rect(a, 260, 70, 90, "#ffd27a") + line(a + 35, 260, a + 35, 350, "#8a6a42", 4) for a in (870, 1000, 1130, 1260)) + rect(1050, 400, 100, 180, "#5a3a22")
    b += "".join(path(f"M{a} 190 q40 40 80 0", "none", "#d94a4a", 5) for a in range(840, 1380, 80)) + "".join(circ(a + 40, 214, 7, "#ffd860") for a in range(840, 1380, 80))
    b += rect(240, 640, 280, 24, "#6a4426") + rect(260, 664, 20, 80, "#6a4426") + rect(480, 664, 20, 80, "#6a4426") + calf(380, 640, 1.2, 1)
    b += man(160, 800, 1.15, 1, "#f4f0e6", "#8a6a4a", "#8a6a4a", "calm", "down") + path("M130 410 L120 330 L190 330 L180 410 Z", "#f4f0e6") + line(216, 540, 262, 640, "#b8b8c0", 8)
    b += man(660, 800, 1.2, 1, "#3a4a6a", "#2a1a10", None, "calm", "down") + man(780, 800, 1.1, -1, "#6a5a48", "#6a4a2a", None, "calm", "down")
    return print_paper(b, 4)


PRINTS = [p_print1, p_print2, p_print3, p_print4, p_print5]


# ---------------------------------------------------------------- the pictures
def p01_post_station():
    b = vgrad(0, 0, W, 560, "#d8a070", "#f0cc90", "#f4e4b8") + cloudy(260, "#e8c090", 11)
    b += path("M0 540 C300 500 700 560 1600 520 L1600 620 L0 620 Z", "#7a8a58") + grass_ground(560, "#8a9a58", "#5a6a3a")
    b += road(560, "#c0a878", "#9a8460", 1500)
    b += post_house(430, 640, 1.2) + verst_post(1000, 640, 1.05)
    b += rect(0, 0, W, H, "#ffb060", 0, op(.08))
    # the angry traveller and the stationmaster
    b += man(780, 830, 1.2, -1, "#3a4a5a", "#2a1a10", "#2a1a10", "shout", "down", False)
    b += limb([(742, 580), (700, 540), (660, 470)], "#3a4a5a", 28, SKIN, 15)
    b += vyrin(600, 760, .95, 1, "mid", "plead", "sad")
    b += line(650, 640, 700, 590, "#efe6d2", 4)
    # a general's coach drives off, a courier rides in
    b += horse(1170, 700, .56, -1, "#4a3a30") + horse(1310, 700, .56, -1, "#7a5a40") + horse(1450, 700, .56, -1, "#2a2420")
    b += ell(1250, 700, 330, 24, "#d8c090", op(.5))
    return b


def p02_road_rain():
    b = vgrad(0, 0, W, 520, "#6a727e", "#9aa0a8") + cloudy(300, "#5a626e", 5) + path("M0 500 C300 470 700 520 1600 480 L1600 560 L0 560 Z", "#5a6a50") + grass_ground(540, "#5a7048", "#34482c")
    b += road(540, "#8a7a62", "#6a5a46", 1400) + ell(400, 780, 160, 22, "#6a7a8a", op(.5)) + ell(1220, 700, 200, 20, "#6a7a8a", op(.5))
    b += post_house(1180, 590, .5, False) + verst_post(1000, 640, .6)
    b += horse(520, 730, .8, 1, "#5a4030", head="down") + kibitka(260, 750, 1.0, 1, True)
    b += man(250, 640, .9, 1, "#5a6a7a", "#3a2a1c", None, "sad", "down", False)
    r = R(21)
    b += "".join(line(x := r.uniform(0, 1700), y := r.uniform(-30, 900), x - 22, y + 56, "#e6edf4", 2.6, op(f"{r.uniform(.3, .7):.2f}")) for _ in range(420))
    return b


def p03_station_room():
    b = interior("day")
    b += table(900, 650, 220, "#6a4426", 80)
    b += vyrin(880, 700, 1.0, 1, "mid", "point", "calm") + dunya(560, 720, .95, 1, "down", "smile", False)
    b += man(1020, 760, 1.0, -1, "#6a5a48", "#3a2a1c", None, "calm", "down", False)
    return b


def p09_tea():
    b = interior("eve")
    b += man(380, 780, 1.1, 1, "#4a5a6a", "#3a2a1c", None, "smile", "glass", False) + vyrin(1010, 780, 1.1, -1, "mid", "down", "smile")
    b += dunya(690, 700, 1.05, 1, "tray", "smile")
    b += table(500, 640, 560, "#6a4426", 140, "#efe6d2")
    b += ell(620, 622, 42, 10, "#c8a050") + path("M592 560 h56 l8 56 h-72 Z", "#d8a83a") + ell(620, 560, 34, 10, "#e8c860")
    b += "".join(path(f"M{xx} 616 h24 l-4 -32 h-16 Z", "#e8e0c8") for xx in (700, 860, 930)) + path("M770 616 h60 l-8 -40 h-44 Z", "#3a5a8a")
    return b


def p10_entry_farewell():
    b = rect(0, 0, W, H, "#2c1e14") + "".join(line(a, 0, a, H, "#1c120c", 5) for a in range(0, W, 70))
    # the doorway onto the sunny yard
    b += rect(980, 120, 520, 700, "#f4dca0") + vgrad(990, 130, 500, 440, "#f6e2b0", "#cfe0e8") + rect(990, 570, 500, 240, "#8a9a58")
    b += path("M990 600 C1150 560 1300 640 1490 600 L1490 810 L990 810 Z", "#c0a878")
    b += kibitka(1330, 800, .62, -1, True) + horse(1130, 790, .5, 1, "#7a5a40") + ell(1300, 806, 160, 14, "#8a7a52", op(.5))
    b += rect(960, 100, 40, 740, "#4a3424") + rect(1480, 100, 40, 740, "#4a3424") + rect(960, 100, 560, 40, "#4a3424")
    b += glow(1000, 460, 420, "#ffe6a0", .5)
    b += dunya(790, 840, 1.25, -1, "down", "smile") + man(520, 850, 1.2, 1, "#4a5a6a", "#3a2a1c", None, "smile", "down", False)
    b += vyrin(210, 760, .95, 1, "mid", "wave", "smile")
    return b


def p11_vyrin_old():
    b = interior("day", worn=True)
    b += rect(260, 560, 600, 60, "#5a3a22") + rect(260, 600, 600, 20, "#3a2416") + path("M250 570 L880 570 L860 520 L270 520 Z", "#8a8478")
    b += path("M270 560 C300 470 420 450 520 520 C640 560 780 520 850 560 L850 600 L270 600 Z", "#a89478") + "".join(line(300 + k * 34, 520 + (k % 3) * 10, 306 + k * 34, 560, "#7a6648", 5) for k in range(14))
    b += circ(330, 528, 30, "#dcae8c") + path("M300 520 C296 490 360 486 358 520 C340 506 316 506 300 520 Z", "#e4e0d8")
    b += man(1130, 800, 1.1, -1, "#4a5a6a", "#3a2a1c", None, "sad", "down", False)
    return b


def p12_punch():
    b = interior("eve", worn=True)
    b += rect(0, 0, W, H, "#ffa040", 0, op(.08))
    b += table(430, 650, 720, "#6a4426", 140, "#d8cfba")
    b += vyrin(560, 790, 1.15, 1, "old", "open", "calm") + man(1070, 790, 1.15, -1, "#4a5a6a", "#3a2a1c", None, "calm", "down", False)
    b += "".join(path(f"M{xx} 640 h28 l-4 -38 h-20 Z", "#e8e0c8") for xx in (700, 820)) + rect(900, 570, 26, 70, "#2a5a3a", 6) + rect(907, 546, 12, 28, "#2a5a3a") + path("M740 640 h70 l-6 -46 h-58 Z", "#3a5a8a")
    b += glow(780, 560, 220, "#ffc860", .45) + rect(770, 520, 8, 60, "#efe6d2") + path("M774 520 q-8 -16 0 -26 q8 10 0 26", "#ffc040")
    return b


def p13_hussar_arrives():
    b = interior("night")
    b += ell(1420, 420, 80, 12, "#fff", op(.9)) + "".join(line(1330 + (k * 37) % 190, 230 + (k * 53) % 230, 1326 + (k * 37) % 190, 236 + (k * 53) % 230, "#fff", 4) for k in range(30))
    b += rect(250, 560, 440, 80, "#4a2c1c") + rect(270, 400, 200, 8, "#4a2c1c")
    b += dunya(300, 700, .9, 1, "sew", "calm")
    b += vyrin(900, 760, 1.0, 1, "mid", "plead", "sad") + hussar(1180, 800, 1.1, -1, "traveller", "shout", "whip")
    b += glow(620, 520, 260, "#ffc860", .4)
    return b


def p14_hussar_ill():
    b = interior("night")
    b += path("M300 700 L1000 700 L1020 650 L280 650 Z", "#6a4426") + path("M320 650 L980 650 L990 600 L310 600 Z", "#8a6234")
    b += rect(340, 560, 600, 60, "#9a7040")
    b += path("M360 600 C380 560 520 540 640 570 L860 580 C900 590 910 610 880 616 L380 626 Z", "#26345a") + circ(940, 580, 26, "#e2b896") + path("M914 566 C916 540 966 540 966 566 Z", "#1a120c") + path("M898 580 q-10 -10 -40 -4", "none", "#26345a", 20)
    b += vyrin(560, 800, 1.0, 1, "mid", "open", "sad") + dunya(260, 780, .95, 1, "raised", "calm")
    b += ell(1420, 440, 120, 40, "#fff", op(.5)) + glow(620, 460, 240, "#ffc860", .4)
    return b


def p15_sickbed():
    b = interior("day")
    b += rect(600, 470, 540, 230, "#5a3a22") + rect(610, 420, 520, 80, "#e8e0cc") + ell(700, 430, 70, 24, "#f1ebdd")
    b += circ(704, 418, 34, "#e2b896") + path("M668 410 C668 376 740 376 738 410 Z", "#1a120c") + rect(668, 392, 72, 20, "#f4f0e6") + path("M628 450 L1110 450 L1110 560 L628 560 Z", "#26345a", e=op(.9)) + "".join(rect(630 + k * 46, 452, 12, 100, "#d8b44a", 0, op(.8)) for k in range(10))
    b += dunya(460, 800, 1.1, 1, "sew", "calm") + man(1240, 800, 1.05, -1, "#2a2a30", "#7a7870", None, "calm", "down", True)
    b += path("M1150 560 l-80 -20", "none", "#2a2a30", 14) + circ(1070, 538, 12, SKIN) + circ(1070, 538, 6, "#efe6d2")
    b += vyrin(1480, 800, .9, -1, "mid", "clasp", "sad")
    return b


def p16_kibitka():
    b = vgrad(0, 0, W, 560, "#9ccce6", "#f0e8c8") + ell(1160, 150, 130, 40, "#fbf6e8", op(.8)) + grass_ground(540, "#82a456", "#4e7234")
    b += road(540, "#c0a878", "#9a8460", 1500) + post_house(330, 650, 1.0) + rect(1280, 380, 160, 160, "#f0e6cc") + path("M1260 380 L1360 300 L1460 380 Z", "#8a4a3a") + rect(1346, 240, 28, 60, "#f0e6cc") + circ(1360, 230, 14, GOLD)
    b += kibitka(860, 760, 1.0, 1, True) + horse(1260, 760, .85, 1, "#4a3a30") + horse(1450, 760, .85, 1, "#8a6a4a")
    b += hussar(730, 800, 1.0, 1, "hussar", "smile", "hand") + dunya(610, 810, 1.0, 1, "down", "calm")
    b += vyrin(210, 790, .95, 1, "mid", "wave", "smile")
    return b


def p17_church():
    b = vgrad(0, 0, W, H, "#2a2030", "#4a3a3a") + rect(0, 700, W, 200, "#5a4a42") + "".join(line(a, 700, a + (a - 800) * .5, H, "#3a2c28", 3) for a in range(0, 1700, 140))
    b += rect(380, 80, 840, 620, "#3a2a22") + "".join(rect(400 + k * 160, 100, 140, 600, "#6a4a2a" if k % 2 else "#7a5a30") + rect(412 + k * 160, 120, 116, 140, "#c8a458") + circ(470 + k * 160, 190, 38, "#d8b8a0") for k in range(5))
    b += rect(560, 300, 480, 24, "#c8a458") + "".join(rect(420 + k * 160, 330, 100, 180, "#4a3220") + circ(470 + k * 160, 400, 30, "#d8b8a0") for k in range(5))
    b += rect(700, 480, 200, 220, "#7a5a30") + path("M700 480 L800 410 L900 480 Z", "#c8a458")
    b += "".join(glow(x, 560, 90, "#ffc860", .6) + rect(x - 3, 560, 6, 50, "#efe6d2") for x in (300, 500, 700, 900, 1100, 1300))
    b += man(1180, 860, 1.15, -1, "#1c1a20", "#6a6458", "#6a6458", "calm", "down", False) + rect(1130, 380, 40, 6, "#c8a458") + path("M1120 520 L1090 430", "none", "#c8a458", 6)
    b += man(500, 850, 1.1, 1, "#4a3a5a", "#4a3a2a", None, "calm", "down", False) + path("M540 520 L560 470", "none", "#c8a458", 5)
    b += lady(160, 900, .75, 1, "#2a2a30", "#9a9488", "clasp", "sad") + lady(300, 900, .7, 1, "#3a2a2a", "#9a9488", "clasp", "sad")
    b += vyrin(1480, 900, 1.1, -1, "mid", "plead", "sad") + rect(0, 0, W, H, "#000", 0, op(.2))
    return b


def p17b_vyrin_bed():
    b = interior("night", worn=True, table_=False)
    b += rect(520, 480, 640, 220, "#5a3a22") + rect(530, 430, 620, 80, "#d8d0bc") + ell(640, 430, 76, 28, "#f1ebdd") + path("M560 470 L1130 470 L1130 600 L560 600 Z", "#8a6a50", e=op(.95))
    b += circ(650, 420, 36, "#dcae8c") + path("M614 410 C612 372 690 372 688 410 C666 398 638 398 614 410 Z", "#e4e0d8") + path("M634 438 q16 -9 32 0", "none", "#7a3a30", 3) + path("M630 408 q8 -6 16 0 M656 408 q8 -6 16 0", "none", "#3a2418", 3)
    b += rect(620, 380, 70, 18, "#e8e8f0", 0, op(.9))
    b += rect(1240, 560, 120, 160, "#5a3a22") + rect(1260, 520, 60, 40, "#d8c8a0") + rect(1270, 470, 12, 60, "#efe6d2") + glow(1276, 460, 220, "#ffc860", .55)
    b += rect(280, 640, 120, 80, "#5a3a22")
    return b


def skyline(x, y, s=1.0, col="#6a6a80"):
    b = rect(0, -60, 900, 60, col) + "".join(rect(60 + k * 110, -110 - (k % 3) * 24, 70, 110 + (k % 3) * 24, col) for k in range(7))
    b += path("M400 -110 L440 -110 L420 -250 Z", col) + rect(414, -330, 12, 90, col) + path("M410 -330 L420 -380 L430 -330 Z", "#c8a050") + circ(660, -170, 38, col) + path("M660 -208 l4 -36 h-8 Z", "#c8a050")
    return g(b, x, y, s)


def p18_on_foot():
    b = vgrad(0, 0, W, 520, "#4a5a8a", "#c88a68", "#f0c888") + cloudy(220, "#b8786a", 7)
    b += skyline(500, 520, 1.1, "#7a6070") + path("M0 520 C400 490 900 540 1600 510 L1600 600 L0 600 Z", "#7a7a50") + grass_ground(560, "#a08a48", "#5a4a28")
    b += road(540, "#b8a070", "#8a7650", 1300)
    for x, y, sc in ((120, 700, 1.4), (1480, 720, 1.6), (380, 600, .8), (1220, 610, .85)):
        b += rect(x - 6, y - 240 * sc, 12 * sc, 240 * sc, "#3a2a1c") + "".join(circ(x + (k * 31 % 90) - 45, y - 240 * sc - (k * 17 % 70), 44 * sc, ("#c8742a", "#b8442a", "#d8a03a")[k % 3]) for k in range(7))
    b += vyrin(760, 880, .95, 1, "old", "staff", "sad") + rect(700, 560, 40, 46, "#8a7a62", 6)
    r = R(31)
    b += "".join(path(f"M{x} {y} q10 -8 18 0 q-6 10 -18 0", "#c8742a", e=op(.8)) for x, y in ((r.uniform(0, 1600), r.uniform(560, 880)) for _ in range(40)))
    return b


def p19_antechamber():
    b = rect(0, 0, W, H, "#b8a888") + "".join(rect(a, 0, 14, 640, "#a89878") for a in range(40, W, 100)) + rect(0, 640, W, 260, "#4a4a52") + "".join(rect(a, 640 + (b_ % 2) * 0, 100, 130, "#6a6a72" if (a // 100 + b_) % 2 else "#2a2a32") for b_, a in ((0, a) for a in range(0, W, 100)))
    b += rect(560, 90, 480, 520, "#5a3a24") + rect(580, 110, 440, 480, "#6a4a30") + circ(980, 360, 14, GOLD) + rect(560, 70, 480, 30, "#3a2416")
    b += "".join(rect(a, 150, 14, 120, "#3a2a1c") + circ(a + 7, 150, 18, "#6a5a48") for a in (140, 220, 300)) + rect(100, 260, 280, 40, "#3a2a1c")
    b += man(1320, 800, 1.2, -1, "#4a5a3a", "#3a2a1c", "#3a2a1c", "calm", "down", False) + path("M1240 640 L1280 700 L1230 706 Z", "#14100c") + rect(1180, 680, 90, 24, "#6a4426") + path("M1150 700 L1190 720", "none", "#14100c", 14)
    b += vyrin(560, 860, 1.1, 1, "mid", "clasp", "sad") + path("M620 600 h40 l-6 -34 h-30 Z", "#3a2a22")
    return b


def p20_minsky_study():
    b = room("#6a4a3a", "#5a3e30", "#3a2418", 700) + rect(60, 100, 460, 560, "#3a2418") + "".join(rect(76 + (k % 4) * 110, 118 + (k // 4) * 160, 96, 140, c) for k, c in enumerate(("#8a3a2a", "#2a4a3a", "#c8a050", "#3a3a6a") * 3))
    b += window(1260, 170, 220, 330, "#9aa0a8", "#3a5a3a") + table(640, 620, 420, "#3a2418", 160, None)
    b += rect(740, 520, 130, 90, "#e8e0cc") + rect(900, 500, 14, 110, "#c8a050") + circ(907, 490, 14, "#ffc860")
    b += hussar(1020, 850, 1.15, -1, "gown", "calm", "hand") + vyrin(560, 860, 1.1, 1, "mid", "plead", "sad")
    return b


def p21_banknotes():
    b = vgrad(0, 0, W, 560, "#8a9098", "#c4c4bc") + cloudy(260, "#a0a4a8", 8)
    b += house(-40, 600, 460, 380, "#c8a878", "#5a6a62", 3) + house(460, 600, 380, 440, "#b8bcc4", "#6a4a40", 3, True) + house(900, 600, 440, 360, "#d0b888", "#4a5a62", 3) + house(1320, 600, 400, 330, "#a8a0a0", "#5a4a4a", 3)
    b += rect(0, 600, W, 300, "#7a7a76") + "".join(line(a, 600, a - (800 - a) * .7, H, "#5a5a56", 3) for a in range(-200, 1800, 130))
    r = R(41)
    b += "".join(rect(x := r.uniform(500, 960), y := r.uniform(720, 880), 30, 20, "#d8d4b0", 0, 'transform="rotate(%d %d %d)"' % (r.uniform(-60, 60), x, y)) for _ in range(9))
    b += vyrin(660, 860, 1.3, 1, "old", "down", "sad") + path("M680 770 l28 14", "none", "#14100c", 8)
    b += horse(1480, 850, .85, -1, "#4a3a2a") + droshky(1180, 850, .85, -1)
    b += man(1160, 830, .8, -1, "#2a3a5a", "#2a1a10", None, "shout", "down", False)
    return b


def p22_liteinaya():
    b = vgrad(0, 0, W, H, "#1c2040", "#3a3a5a", "#6a5a6a") + stars(22, 60, 300)
    b += house(-30, 640, 520, 520, "#6a6a7a", "#2a2a3a", 4) + house(520, 640, 560, 600, "#8a7a7a", "#3a2a2a", 4, True) + house(1120, 640, 560, 500, "#6a7a82", "#2a3a42", 4)
    b += "".join(rect(a, y, 56, 80, "#ffcf7a") for a, y in ((580, 190), (730, 190), (880, 190), (580, 340), (730, 340), (880, 340), (580, 490), (880, 490)))
    b += rect(0, 640, W, 260, "#3a3a44") + "".join(line(a, 640, a - (800 - a) * .6, H, "#2a2a32", 3) for a in range(-200, 1800, 140))
    for xx in (240, 1390):
        b += line(xx, 640, xx, 330, "#1a1a20", 10) + glow(xx, 320, 150, "#ffc860", .6) + rect(xx - 16, 296, 32, 44, "#ffe6a0")
    b += droshky(780, 760, 1.0, 1) + horse(1060, 760, .9, 1, "#3a2c24")
    b += man(300, 860, 1.1, 1, "#4a3a2a", "#6a6458", "#6a6458", "calm", "down", False)
    b += man(1330, 860, 1.1, -1, "#3a3a4a", "#2a1a10", "#2a1a10", "calm", "down", False)
    b += vyrin(480, 880, 1.15, 1, "old", "point", "calm")
    return b


def p23_dunya_room():
    b = room("#8a3a3a", "#7a3032", "#4a2a28", 700) + rect(0, 660, W, 240, "#6a2a30") + "".join(path(f"M{a} 740 q20 -20 40 0 q20 20 40 0", "none", "#d9b45a", 3, op(.5)) for a in range(100, 1500, 120))
    b += rect(60, 160, 200, 440, "#1c1218") + rect(80, 180, 160, 400, "#0c080c") + glow(1020, 330, 460, "#ffc860", .5)
    b += rect(1280, 100, 220, 380, "#c8a058") + rect(1292, 112, 196, 356, "#2a2438") + circ(1390, 250, 70, "#d8b89a") + path("M1330 450 q60 -140 120 0 Z", "#6a2a3a")
    b += path("M700 700 L940 700 L980 540 L660 540 Z", "#2a2438") + rect(660, 520, 320, 40, "#4a3a58", 20) + rect(680, 560, 28, 130, "#2a1c20") + rect(930, 560, 28, 130, "#2a1c20")
    b += hussar(870, 800, 1.15, 1, "hussar", "calm", "curls")
    b += lady(1000, 700, 1.0, -1, "#3a5a9a", "#2a1a10", "clasp", "smile", None) + limb([(962, 520), (930, 440), (890, 400)], "#3a5a9a", 22, SKIN, 12)
    b += vyrin(160, 880, 1.2, 1, "old", "open", "sad") + rect(0, 0, 330, H, "#0a0610", 0, op(.55))
    return b


def p24_vyrin_alone():
    b = interior("eve", worn=True)
    b += rect(0, 0, W, H, "#0a0818", 0, op(.2)) + table(520, 650, 520, "#6a4426", 130, None)
    b += path("M560 650 h30 l-4 -40 h-22 Z", "#e8e0c8") + path("M900 650 h30 l-4 -40 h-22 Z", "#e8e0c8") + glow(740, 580, 200, "#ffc860", .4) + rect(734, 560, 8, 50, "#efe6d2") + path("M738 560 q-8 -16 0 -24 q8 10 0 24", "#ffc040")
    b += vyrin(640, 800, 1.2, 1, "old", "clasp", "sad")
    b += rect(1060, 560, 90, 150, "#4a2e1c") + rect(1070, 500, 70, 66, "#5a3a22")
    return b


def p25_autumn_road():
    b = vgrad(0, 0, W, 540, "#8a98ac", "#e6c898", "#f0b068") + cloudy(300, "#a0a8b8", 13)
    b += path("M0 520 C400 480 900 540 1600 500 L1600 600 L0 600 Z", "#8a7a48") + grass_ground(560, "#a8903f", "#6a5a2a")
    b += road(560, "#b09870", "#8a7250", 1400)
    r = R(51)
    for x, y, sc in ((140, 740, 1.6), (420, 620, .9), (1460, 760, 1.8), (1200, 620, .8)):
        b += rect(x - 7, y - 240 * sc, 14 * sc, 240 * sc, "#3a2a1c") + "".join(circ(x + (k * 31 % 100) - 50, y - 240 * sc - (k * 19 % 80), 46 * sc, ("#c8742a", "#b8442a", "#d8a03a", "#8a9a3a")[k % 4]) for k in range(8))
    b += hut(980, 590, .5, "#a08a62", "#5a4030") + hut(1090, 600, .4, "#a08a62", "#5a4030") + post_house(1280, 610, .38)
    b += horse(700, 800, .9, 1, "#5a4030") + horse(880, 800, .9, 1, "#7a5a40", head="down") + kibitka(460, 810, 1.0, 1, True)
    b += man(430, 700, .9, 1, "#5a6a7a", "#3a2a1c", None, "calm", "down", False) + ell(700, 810, 300, 14, "#8a7a52", op(.4))
    b += "".join(path(f"M{x} {y} q10 -10 20 0 q-8 12 -20 0", ("#c8742a", "#b8442a", "#d8a03a")[k % 3], e=op(.9)) for k, (x, y) in enumerate((r.uniform(0, 1600), r.uniform(80, 880)) for _ in range(60)))
    return b


def p26_vanka():
    b = vgrad(0, 0, W, 560, "#9aa8b8", "#f0d0a0", "#f4b878") + cloudy(260, "#b8a8a0", 14) + grass_ground(520, "#a8903f", "#6a5a2a")
    b += path("M0 700 C500 640 1000 680 1600 600 L1600 700 C1000 800 500 780 0 840 Z", "#a89070")
    b += "".join(hut(x, y, sc, "#9a8062", "#5a4030", False) for x, y, sc in ((1300, 560, .75), (1500, 580, .6), (1140, 540, .5)))
    b += "".join(path(f"M{x} 560 q4 -30 6 -60 q4 30 6 60", "none", "#a89040", 5) for x in range(40, 1600, 90)) + "".join(rect(a, 560, 6, 60, "#6a5232") for a in range(100, 1600, 240))
    b += vanka(560, 860, 1.5, 1, "run", "smile") + man(300, 870, 1.25, 1, "#5a6a7a", "#3a2a1c", None, "calm", "down", False)
    return b


def p27_lady_carriage():
    b = vgrad(0, 0, W, 540, "#9ccce6", "#f0e6c8") + cloudy(220, "#fbf6e8", 17) + grass_ground(520, "#82a456", "#4e7234") + road(540, "#c0a878", "#9a8460", 1500)
    b += post_house(300, 640, .95)
    xs = (640, 800, 960, 1120, 1280, 1440)
    for k, xx in enumerate(xs):
        b += horse(xx, 780 - (k % 2) * 40, .52, -1, ("#2a2420", "#6a4a32", "#8a6a4a")[k % 3])
    b += path("M360 560 L880 560 L920 700 L340 700 Z", "#1c2a48") + rect(380, 440, 500, 130, "#2a3a5a", 12) + rect(410, 470, 120, 80, "#d8e0e8") + rect(580, 470, 120, 80, "#d8e0e8") + rect(720, 470, 120, 80, "#d8e0e8") + wheel(470, 740, 70, "#2a2a30") + wheel(790, 740, 70, "#2a2a30")
    b += lady(1010, 860, 1.05, -1, "#5a2e5a", "#3a2418", "clasp", "sad", "#14101a") + pug(1180, 870, 1.0, -1) + vanka(1440, 880, 1.0, -1, "down", "smile")
    b += circ(450, 500, 20, "#e2b896") + circ(640, 500, 20, "#e2b896") + circ(780, 500, 20, "#e2b896") + path("M420 486 q30 -30 60 0 M610 486 q30 -30 60 0 M750 486 q30 -30 60 0", "none", "#6a4a2a", 8)
    return b


def graveyard(sky=True):
    b = vgrad(0, 0, W, 560, "#7a808c", "#c0b8a8") + cloudy(300, "#6a707c", 19) + path("M0 540 C400 520 900 550 1600 530 L1600 640 L0 640 Z", "#8a8458") + grass_ground(580, "#8a8458", "#5a5238")
    r = R(61)
    for _ in range(24):
        x, y = r.uniform(0, 1600), r.uniform(600, 880)
        sc = .45 + (y - 600) / 360 * 1.0
        b += rect(x - 6 * sc, y - 120 * sc, 12 * sc, 120 * sc, "#4a3a2a") + rect(x - 34 * sc, y - 92 * sc, 68 * sc, 10 * sc, "#4a3a2a") + ell(x, y + 4, 40 * sc, 8 * sc, "#5a5030", op(.7))
    return b


def p28_graveyard():
    b = graveyard()
    b += ell(900, 850, 380, 70, "#9a8458") + path("M580 850 C640 740 760 700 900 700 C1060 700 1180 760 1240 850 Z", "#a08a5e")
    b += rect(890, 420, 24, 330, "#14100c") + rect(836, 500, 130, 24, "#14100c") + rect(880, 470, 44, 54, GOLD) + circ(902, 494, 14, "#b87a3a")
    b += vanka(1090, 760, 1.55, -1, "point", "calm") + man(400, 880, 1.45, 1, "#5a6a7a", "#3a2a1c", None, "sad", "down", False)
    return b


def p29_lady_on_grave():
    b = graveyard()
    b += rect(0, 0, W, 360, "#000", 0, op(.0))
    b += ell(1000, 640, 130, 24, "#9a8458") + rect(995, 520, 8, 120, "#14100c") + rect(970, 548, 60, 8, "#14100c")
    b += path("M880 650 C920 620 1060 618 1130 640 C1100 664 940 668 880 650 Z", "#2a1a30") + circ(870, 640, 22, "#e2b896") + path("M850 630 C850 606 892 604 892 636 Z", "#14101a")
    b += path("M1180 560 L1260 560 L1280 620 L1170 620 Z", "#1c2a48") + horse(1440, 600, .35, -1, "#4a3a30") + horse(1520, 600, .35, -1, "#6a4a32")
    b += vanka(250, 880, 1.7, 1, "down", "calm") + path("M0 830 L600 830", "none", "#5a4026", 12) + path("M0 800 L600 800", "none", "#5a4026", 10) + rect(540, 720, 16, 160, "#5a4026")
    b += rect(0, 0, W, H, "#e8a860", 0, op(.08))
    return b


def plate_prodigal():
    b = rect(0, 0, W, H, "#6a5238") + "".join(rect(a, 0, 20, H, "#5e4830", 0, op(.5)) for a in range(30, W, 100))
    pos = [(70, 70), (570, 70), (1070, 70), (320, 420), (820, 420)]
    for k, (x, y) in enumerate(pos):
        b += rect(x - 12, y - 12, 484, 296, "#3a2a1c") + rect(x - 4, y - 4, 468, 280, GOLD, 0, op(.5)) + g(PRINTS[k](), x, y, .292)
    b += rect(70, 770, 1460, 8, GOLD, 0, op(.5))
    return b


PICTURES = {
    "01_post_station": p01_post_station, "02_road_rain": p02_road_rain, "03_station_room": p03_station_room,
    "04_prodigal_1": p_print1, "05_prodigal_2": p_print2, "06_prodigal_3": p_print3, "07_prodigal_4": p_print4, "08_prodigal_5": p_print5,
    "09_tea": p09_tea, "10_entry_farewell": p10_entry_farewell, "11_vyrin_old": p11_vyrin_old, "12_punch": p12_punch,
    "13_hussar_arrives": p13_hussar_arrives, "14_hussar_ill": p14_hussar_ill, "15_sickbed": p15_sickbed, "16_kibitka": p16_kibitka,
    "17_church": p17_church, "17b_vyrin_bed": p17b_vyrin_bed, "18_on_foot": p18_on_foot, "19_antechamber": p19_antechamber,
    "20_minsky_study": p20_minsky_study, "21_banknotes": p21_banknotes, "22_liteinaya": p22_liteinaya, "23_dunya_room": p23_dunya_room,
    "24_vyrin_alone": p24_vyrin_alone, "25_autumn_road": p25_autumn_road, "26_vanka": p26_vanka, "27_lady_carriage": p27_lady_carriage,
    "28_graveyard": p28_graveyard, "29_lady_on_grave": p29_lady_on_grave, "plate_prodigal": plate_prodigal}


def cover(title_lines, size, author, sub):
    """3000x3000: the post station at dusk, Samson Vyrin in his doorway looking down the empty road, the verst post beside him."""
    b = vgrad(0, 0, 3000, 3000, "#1c2040", "#6a4a5a", "#e0a068", "#7a6a48")
    b += glow(2100, 1700, 900, "#ffd890", .8) + circ(2100, 1700, 140, "#ffe6a8")
    b += path("M0 1850 C600 1780 1400 1900 3000 1800 L3000 2100 L0 2100 Z", "#4a5a48")
    b += vgrad(0, 2000, 3000, 1000, "#6a6a42", "#2a2a1c")
    b += path("M1500 2000 L1700 2000 L3200 3000 L-200 3000 Z", "#b08a5c") + "".join(path(f"M{1560+k*30} 2000 L{k*330-200} 3000", "none", "#8a6a44", 8, op(.5)) for k in range(0, 10, 2))
    b += g(post_house(0, 0, 1.0), 640, 2300, 3.0)
    b += g(verst_post(0, 0, 1.0), 1940, 2500, 3.2)
    b += g(horse(0, 0, 1.0, 1, "#2a2420") + horse(190, 0, 1.0, 1, "#3a2c24") + kibitka(-300, 0, 1.0, 1, True), 2400, 2180, .38, -1)
    b += g(ell(0, 0, 500, 20, "#000", op(.35)), 1460, 2900)
    b += vyrin(1360, 2880, 3.7, 1, "mid", "plead", "sad")
    b += rect(0, 0, 3000, 1000, "#1c2040", 0, op(.0))
    b += ('<defs><linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c2040"/><stop offset="1" stop-color="#1c2040" stop-opacity="0"/></linearGradient></defs>'
          + rect(0, 0, 3000, 1500, "url(#fade)"))
    b += rect(110, 110, 2780, 2780, "none", 24, f'stroke="{GOLD}" stroke-width="10"') + rect(150, 150, 2700, 2700, "none", 16, f'stroke="{GOLD}" stroke-width="3"')
    t = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    t += f'<text x="1500" y="340" font-size="100" letter-spacing="30" fill="{GOLD}">{author}</text>'
    for k, line_ in enumerate(title_lines):
        t += f'<text x="1500" y="{640 + k * (size + 20)}" font-size="{size}" font-weight="700" fill="{CREAM}">{line_}</text>'
    t += rect(1270, 1050, 460, 7, GOLD) + rect(1370, 1082, 260, 3, GOLD) + f'<text x="1500" y="1210" font-size="80" letter-spacing="16" fill="{CREAM}" opacity=".85">{sub}</text></g>'
    return svg(b + t, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    for fn, a in (("cover", (["The", "Stationmaster"], 250, "ALEXANDER PUSHKIN", "A TALE · 1831")),
                  ("cover_ru", (["Станционный", "смотритель"], 230, "АЛЕКСАНДР ПУШКИН", "ПОВЕСТЬ · 1831"))):
        _ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")

#!/usr/bin/env python3
"""Illustrations of the Shchedrin tales: art/*.svg (18 pictures 1600x900) and the covers cover.svg / cover_ru.svg (3000x3000).
Flat-colour figures (artlib.py, props.py). Run in this folder, then render.py."""
import os
import artlib
from props import *


def E(x, y, rx, ry, f, a=0): return ell(x, y, rx, ry, f, f'transform="rotate({a} {x:.0f} {y:.0f})"' if a else "")
def poly(f, *pts): return path("M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + " Z", f)
def eye(x, y, r=12, look=3): return circ(x, y, r, "#f8f4e6") + circ(x + look, y, r * .5, INK) + circ(x + look - 2, y - 3, r * .16, "#fff")


# ---------------------------------------------------------------- animals (origin = feet or body centre; facing right)
def bear(x, y, s=1.0, flip=1, col="#6b4428", epaulettes=False, asleep=False):
    d = "#553420"
    b = E(-70, -40, 52, 46, d) + E(70, -40, 44, 44, d) + E(0, -140, 118, 130, col) + E(8, -108, 66, 86, "#8a6040")
    b += E(-84, -14, 56, 22, col) + E(96, -14, 56, 22, col)
    b += circ(-32, -330, 30, col) + circ(-32, -330, 15, "#a87a58") + circ(88, -330, 30, col) + circ(88, -330, 15, "#a87a58") + circ(30, -272, 80, col)
    b += E(68, -248, 46, 34, "#b08664") + E(100, -262, 18, 13, INK)
    b += path("M62 -232 Q82 -218 100 -234", "none", INK, 4)
    if asleep:
        b += path("M2 -296 q14 10 28 0 M58 -298 q14 10 28 0", "none", INK, 5)
    else:
        b += eye(18, -294, 10) + eye(70, -296, 10)
    if epaulettes:
        for ex in (-72, 88):
            b += E(ex, -214, 40, 16, GOLD) + "".join(line(ex - 32 + k * 13, -208, ex - 34 + k * 13, -180, GOLD, 5) for k in range(6))
        b += path("M-60 -200 L96 -92", "none", "#a82a2a", 24) + circ(52, -126, 17, GOLD) + circ(52, -126, 7, "#a82a2a")
    if asleep:
        b += path("M90 -150 C130 -170 120 -225 80 -238", "none", col, 46) + circ(82, -238, 26, d)
    else:
        b += path("M-86 -190 C-130 -140 -116 -90 -80 -80", "none", col, 46) + path("M96 -190 C146 -150 136 -100 104 -88", "none", col, 46)
    return g(b, x, y, s, flip)


def hare(x, y, s=1.0, flip=1, col="#c9bfae", run=False, scared=False):
    d = "#a89c8a"
    if run:
        b = path("M-70 -70 Q-130 -40 -150 -6", "none", d, 26) + path("M60 -74 Q120 -60 136 -22", "none", d, 18) + E(0, -84, 90, 44, col, -8) + circ(-90, -92, 22, "#f4efe2")
        b += path("M-60 -66 Q-90 -20 -130 -20", "none", col, 30) + path("M56 -66 Q100 -40 112 -6", "none", col, 20) + circ(92, -132, 40, col)
        b += E(58, -196, 14, 56, col, -38) + E(60, -194, 6, 40, "#d8a098", -38) + E(84, -206, 14, 56, col, -18) + eye(104, -138, 11) + circ(130, -122, 7, "#8a4a48")
    else:
        b = E(-8, -56, 66, 58, col) + E(-30, -14, 52, 17, d) + circ(-70, -48, 22, "#f4efe2") + E(22, -44, 32, 44, "#e6dece")
        b += path("M30 -60 L36 -6 M56 -62 L62 -6", "none", col, 18) + circ(34, -134, 44, col)
        b += E(8, -218, 15, 62, col, -16) + E(8, -218, 6, 46, "#d8a098", -16) + E(52, -220, 15, 62, col, 10) + E(52, -220, 6, 46, "#d8a098", 10)
        b += eye(48, -142, 17 if scared else 12) + circ(76, -122, 7, "#8a4a48") + path("M68 -114 l26 4 M68 -108 l24 12", "none", "#6a5a50", 2)
    return g(b, x, y, s, flip)


def wolf(x, y, s=1.0, flip=1, col="#6e7078"):
    d = "#55575f"
    b = path("M-90 -80 C-170 -60 -180 -10 -120 -6", "none", d, 34) + E(-44, -70, 70, 66, col) + poly(col, (-40, -120), (50, -190), (82, -60), (20, -20))
    b += path("M40 -100 L48 -8 M76 -110 L92 -8", "none", col, 24) + E(56, -8, 26, 11, d) + E(104, -8, 26, 11, d) + E(-30, -10, 48, 14, d)
    b += poly("#c8c6c4", (48, -160), (86, -80), (30, -80)) + circ(66, -202, 46, col) + poly(col, (86, -232), (180, -190), (92, -162)) + poly("#c8c6c4", (90, -182), (170, -184), (94, -162))
    b += circ(178, -192, 9, INK) + poly(d, (30, -232), (36, -300), (72, -244)) + poly(d, (68, -244), (92, -300), (104, -234))
    b += circ(92, -212, 9, "#e8c04a") + circ(94, -212, 4, INK) + path("M112 -172 l8 10 l8 -11 l9 10 l8 -12", "none", "#f4efe2", 4)
    return g(b, x, y, s, flip)


def fish(x, y, s=1.0, flip=1, col="#9aa86a", belly="#e0d8a8", fin="#c07a40", deep=1.0, mood="calm", tilt=0):
    h = 58 * deep
    b = poly(fin, (-92, 0), (-156, -54), (-138, 0), (-156, 54)) + poly(fin, (-30, -h + 8), (10, -h - 40), (44, -h + 6)) + poly(fin, (-30, h - 8), (-10, h + 30), (20, h - 6))
    b += path(f"M-100 0 C-60 {-h*1.3:.0f} 60 {-h*1.3:.0f} 126 -6 C130 0 130 6 122 10 C60 {h*1.3:.0f} -60 {h*1.3:.0f} -100 0 Z", col)
    b += path(f"M-70 {h*.35:.0f} C-30 {h*1.05:.0f} 60 {h*.95:.0f} 112 14 C50 {h*.45:.0f} -20 {h*.5:.0f} -70 {h*.35:.0f} Z", belly)
    b += "".join(path(f"M{a} {b_} q14 12 0 24", "none", "#00000030", 3) for a in (-50, -22, 6) for b_ in (-30, -2))
    b += path(f"M46 {-h*.6:.0f} q-22 {h*.6:.0f} 0 {h*1.2:.0f}", "none", "#00000040", 5) + eye(80, -14, 15) + poly(fin, (26, 14), (-10, 44), (44, 32))
    if mood == "scared":
        b += E(116, 16, 9, 11, INK) + path("M64 -38 q14 -12 30 -6", "none", INK, 4)
    elif mood == "sad":
        b += path("M100 22 q14 -10 24 0", "none", INK, 4)
    elif mood == "angry":
        b += path("M58 -40 L98 -26", "none", INK, 6) + path("M100 18 L126 10", "none", INK, 5)
    else:
        b += path("M98 16 q14 10 26 -4", "none", INK, 4)
    return g(f'<g transform="rotate({tilt})">{b}</g>', x, y, s, flip)


def pike(x, y, s=1.0, flip=1, open_=False, tilt=0):
    b = poly("#8a6a30", (-220, 0), (-310, -66), (-280, 0), (-310, 66)) + poly("#8a6a30", (-150, -40), (-100, -100), (-70, -44)) + poly("#8a6a30", (-150, 40), (-110, 94), (-70, 44))
    b += path("M-236 0 C-150 -78 40 -76 140 -40 L262 -10 L262 0 L150 12 L250 30 C170 66 -140 74 -236 0 Z", "#54703c") + path("M-190 18 C-80 70 80 62 220 34 C90 36 -60 36 -190 18 Z", "#c8c890")
    b += "".join(E(-170 + k * 44, -18 + (k % 3) * 16, 15, 8, "#a8b868") for k in range(7)) + eye(130, -26, 17) + path("M98 -54 L166 -38", "none", INK, 8)
    if open_:
        b += poly("#6a1c24", (150, 0), (272, -14), (254, 58), (150, 20))
    b += "".join(poly("#f4efe2", (164 + k * 17, 6 - k), (171 + k * 17, 22 - k), (178 + k * 17, 4 - k)) for k in range(5))
    return g(f'<g transform="rotate({tilt})">{b}</g>', x, y, s, flip)


def eagle(x, y, s=1.0, flip=1, col="#4a3424", wings=False, crown=False):
    b = ""
    if wings:
        for d in (-1, 1):
            b += path(f"M{d*30} -170 C{d*130} -300 {d*250} -280 {d*300} -250 L{d*262} -224 L{d*288} -196 L{d*236} -180 L{d*250} -148 L{d*190} -140 L{d*190} -110 C{d*110} -90 {d*60} -90 {d*30} -100 Z", "#3a281c")
    b += poly("#3a281c", (-40, -70), (-80, 30), (0, 6), (20, -60)) + E(0, -120, 62, 96, col) + E(12, -100, 36, 62, "#6a4a30")
    if not wings:
        b += path("M-44 -180 C-100 -120 -84 -30 -54 -6 L-20 -60 C-6 -120 -16 -170 -44 -180 Z", "#3a281c")
    b += path("M-22 -34 L-26 0 M28 -34 L32 0", "none", "#d9a23a", 14) + "".join(path(f"M{a} 0 l-18 8 M{a} 0 l2 12 M{a} 0 l18 8", "none", "#d9a23a", 7) for a in (-26, 32))
    b += circ(18, -228, 50, "#e8e0cc") + path("M54 -250 C104 -252 116 -222 104 -194 C98 -212 82 -214 58 -210 Z", "#d9a23a") + eye(36, -236, 12) + path("M10 -258 L62 -244", "none", INK, 7)
    if crown:
        b += poly(GOLD, (-18, -268), (-22, -320), (0, -292), (18, -326), (34, -292), (58, -318), (52, -268))
    return g(b, x, y, s, flip)


def owl(x, y, s=1.0, col="#8a6a48"):
    b = E(0, -70, 52, 70, col) + E(0, -54, 32, 46, "#d8c49a") + poly(col, (-48, -130), (-50, -184), (-14, -146)) + poly(col, (48, -130), (50, -184), (14, -146))
    b += circ(0, -122, 48, col) + eye(-19, -126, 18, 0) + eye(19, -126, 18, 0) + poly("#d9a23a", (-9, -110), (9, -110), (0, -90))
    b += "".join(path(f"M{a} -2 l0 10 M{a+12} -2 l0 10", "none", "#d9a23a", 6) for a in (-24, 12))
    return g(b, x, y, s)


def lionking(x, y, s=1.0, flip=1):
    b = E(-30, -90, 90, 80, "#c89448") + path("M-100 -60 C-180 -40 -170 -130 -140 -150", "none", "#c89448", 16) + circ(-140, -154, 18, "#7a4a20")
    b += path("M30 -80 L34 -8 M76 -80 L84 -8", "none", "#c89448", 30) + E(42, -8, 30, 12, "#a8782e") + E(96, -8, 30, 12, "#a8782e")
    b += "".join(circ(40 + 82 * math.cos(k * .524), -190 + 82 * math.sin(k * .524), 30, "#8a5424") for k in range(12)) + circ(40, -190, 84, "#8a5424") + circ(46, -186, 60, "#d8a858")
    b += E(66, -166, 30, 22, "#ecd098") + E(80, -176, 13, 9, INK) + eye(34, -204, 9) + eye(76, -206, 9) + path("M58 -152 q18 10 34 -2", "none", INK, 4)
    b += poly(GOLD, (0, -262), (-4, -316), (20, -290), (40, -326), (60, -290), (86, -316), (80, -262))
    return g(b, x, y, s, flip)


def smallbird(x, y, s=1.0, flip=1, breast="#d8c040", back="#6a7a3a", beak_open=True):
    b = bird(0, 0, 1.0, 1, breast, back) + path("M-4 12 l-4 18 M10 12 l2 18", "none", "#6a4a2a", 3)
    if beak_open:
        b += path("M28 -3 L40 4", "none", "#d9a23a", 4)
    return g(b, x, y, s, flip)


def vobla(x, y, s=1.0, rot=0, talk=False, col="#b89a68"):
    """Dried fish seen from the side, head up; (x, y) = where the string goes through the head."""
    b = poly("#8a6a40", (-6, 190), (-46, 252), (0, 232), (40, 254), (10, 190)) + path("M0 -22 C40 4 46 110 6 196 L-6 196 C-42 110 -38 4 0 -22 Z", col)
    b += path("M2 40 C24 60 28 120 4 180", "none", "#e8d8a8", 10) + "".join(path(f"M-24 {k} q18 12 36 0", "none", "#7a5a34", 3) for k in (70, 96, 122, 148))
    b += poly("#8a6a40", (-30, 60), (-60, 96), (-28, 100)) + eye(10, 22, 12) + path("M-10 -2 q10 8 22 4" if not talk else "M-14 -2 q14 22 28 4", "none", INK, 4) + circ(0, -8, 5, INK)
    return g(f'<g transform="rotate({rot})">{b}</g>', x, y, s)


def nag(x, y, s=1.0, flip=1, col="#7a6250", lying=False):
    """A thin working horse, ribs showing."""
    if lying:
        b = E(-20, -62, 150, 62, col) + path("M-130 -40 C-60 10 40 0 90 -20", "none", "#66503e", 30) + path("M80 -80 C130 -100 150 -60 196 -46", "none", col, 54)
        b += E(222, -40, 58, 30, col, 16) + poly(col, (186, -62), (190, -100), (212, -68)) + path("M188 -52 q14 10 28 2", "none", INK, 5) + circ(268, -26, 6, INK)
        b += path("M90 -34 C130 0 170 -6 200 -8", "none", "#66503e", 22) + E(204, -8, 18, 9, INK) + path("M-150 -80 C-200 -60 -200 -20 -230 -8", "none", "#2a1c18", 14)
        b += "".join(path(f"M{k} -104 q22 36 4 78", "none", "#5a4434", 6) for k in (-80, -48, -16, 16))
        return g(b, x, y, s, flip)
    b = ""
    for a, c in ((-92, -112), (-58, -40), (54, 42), (90, 112)):
        b += path(f"M{a} -140 L{(a+c)/2+8:.0f} -70 L{c} -2", "none", col, 17) + circ((a + c) / 2 + 8, -70, 11, col) + E(c, -3, 15, 8, INK)
    b += path("M-116 -176 C-90 -200 -40 -178 0 -176 C40 -178 70 -196 96 -204 L150 -190 L120 -120 C70 -100 -50 -96 -104 -130 Z", col)
    b += path("M92 -196 C130 -190 160 -160 186 -130", "none", col, 42) + E(206, -112, 56, 25, col, 36) + poly(col, (168, -142), (170, -186), (196, -146))
    b += circ(196, -130, 5, INK) + circ(246, -84, 5, INK) + path("M96 -212 C124 -190 140 -170 160 -150", "none", "#2a1c18", 12) + path("M-116 -176 C-146 -150 -140 -90 -150 -50", "none", "#2a1c18", 12)
    b += "".join(path(f"M{k} -170 q18 30 2 56", "none", "#5a4434", 5) for k in (-58, -30, -2, 26)) + E(92, -180, 18, 30, "#8a3a2a", 30)
    return g(b, x, y, s, flip)


# ---------------------------------------------------------------- people
def general(x, y, s=1.0, flip=1, hair=GREY, moust=True, shirt_col="#f1ede0", **k):
    """In a nightshirt, with a decoration round his neck."""
    b = man(0, 0, 1.0, 1, coat=shirt_col, trousers=shirt_col, hair=hair, style="bald", moust=GREY if moust else None, wide=1.3, shirt=shirt_col, **k)
    sit = k.get("sit", False)
    sh = (-100 if sit else -140) - 122
    b += path(f"M-12 {sh-4} L10 {sh+44} L24 {sh-2}", "none", "#b02a30", 7) + circ(10, sh + 52, 13, GOLD) + circ(10, sh + 52, 5, "#f4efe2")
    return g(b, x, y, s, flip)


def muzhik(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#a8503a")
    return man(x, y, s, flip, trousers="#3a4a6a", hair="#7a4a20", style="short", beard=("#8a5a28", 40), shirt="#a8503a", wide=1.15, **k)


def squire(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#7a2e3a")
    return man(x, y, s, flip, hair="#c89858", style="bald", moust="#a87838", wide=1.45, tall=.96, **k)


def gent(x, y, s=1.0, flip=1, coat="#23263a", hair=BROWN, **k):
    return man(x, y, s, flip, coat=coat, hair=hair, style="short", chain=True, **k)


def wild_man(x, y, s=1.0, flip=1):
    """On all fours, grown over with hair."""
    h = "#6a4224"
    b = path("M-90 -130 L-120 -8 M-50 -110 L-40 -8", "none", h, 34) + path("M60 -120 L48 -8 M100 -130 L130 -8", "none", h, 30)
    for fx in (-120, -40, 48, 130):
        b += E(fx, -8, 24, 10, SKIN2) + "".join(path(f"M{fx+d} -4 l8 10", "none", "#8a8a92", 5) for d in (4, 14))
    r = R(77)
    b += E(-10, -140, 130, 72, h) + "".join(circ(r.uniform(-130, 110), r.uniform(-200, -90), r.uniform(14, 26), r.choice([h, "#7a4e2c", "#5a361c"])) for _ in range(46))
    b += "".join(circ(130 + 52 * math.cos(k * .45), -200 + 56 * math.sin(k * .45), 24, "#7a4e2c") for k in range(14)) + E(136, -196, 34, 40, SKIN)
    b += eye(128, -208, 8) + eye(156, -208, 8) + path("M162 -200 L178 -186 L160 -180 Z", SKIN2) + path("M112 -170 C130 -130 164 -130 176 -168 C150 -160 130 -160 112 -170 Z", "#5a361c")
    return g(b, x, y, s, flip)


# ---------------------------------------------------------------- places
def sky(a="#9cc4dc", c="#f0e8cc", h=560): return vgrad(0, 0, W, h, a, c)


def water(seed=1, top="#5a98a0", bottom="#16343c", weed="#3a6a48"):
    b = vgrad(0, 0, W, H, top, bottom) + "".join(poly("#ffffff18", (x, 0), (x + 90, 0), (x - 110, 700), (x - 190, 700)) for x in (330, 760, 1270))
    b += path("M0 780 C300 740 520 830 820 790 C1100 750 1380 830 1600 780 L1600 900 L0 900 Z", "#6a5a3a")
    r = R(seed)
    for _ in range(26):
        x = r.uniform(0, W)
        if 520 < x < 1080:
            continue
        hh = r.uniform(120, 380)
        b += path(f"M{x:.0f} 840 q-40 {-hh*.35:.0f} 0 {-hh*.6:.0f} q36 {-hh*.2:.0f} 4 {-hh*.4:.0f}", "none", weed, r.uniform(10, 18))
    b += "".join(circ(r.uniform(40, W - 40), r.uniform(40, 700), r.uniform(4, 13), "none", 'stroke="#d8eef0" stroke-width="3" opacity=".55"') for _ in range(34))
    b += "".join(E(r.uniform(0, W), r.uniform(830, 890), r.uniform(12, 34), r.uniform(8, 18), "#8a7a5a") for _ in range(30))
    return b


def forest(seed=1, night=False):
    if night:
        b = sky("#111a38", "#3a4a70", 900) + "".join(circ(R(seed + i).uniform(0, W), R(seed * 7 + i).uniform(0, 300), 2.5, "#f4efe2") for i in range(60)) + circ(1280, 150, 62, "#f0e8c8") + glow(1280, 150, 260, "#d8e0f0", .35)
        leaf, ground = ("#14261e", "#1a3026", "#0f1e18"), "#243428"
    else:
        b = sky("#a8c8d0", "#e8e4c0", 900)
        leaf, ground = ("#3f5a34", "#4e6a3a", "#33482c"), "#6a7a42"
    r = R(seed)
    b += "".join(tree(x + r.uniform(-30, 30), 660, r.uniform(380, 520), leaf=leaf, seed=seed + i) for i, x in enumerate(range(40, 1700, 190)))
    b += hill(660, ground, seed + 3, 18) + tufts(seed + 4, 720, 890, 50, "#2a3a20" if night else "#4a5a2a")
    b += tree(40, 800, 700, leaf=leaf, seed=seed + 31) + tree(1580, 790, 640, leaf=leaf, seed=seed + 32)
    return b


def island(seed=1):
    b = sky("#86c0e0", "#f4e8c4", 430) + circ(1330, 130, 70, "#ffe08a") + glow(1330, 130, 300, "#ffe08a", .45) + vgrad(0, 420, W, 200, "#3a86a8", "#6ab4bc")
    b += "".join(path(f"M{R(seed+i).uniform(0, W):.0f} {440 + i * 13} q22 -9 44 0 q22 9 44 0", "none", "#e8f4f4", 4, op(.7)) for i in range(12))
    b += hill(610, "#d8bc7c", seed + 2, 20)
    return b


def apple_tree(x, base, h, seed=3):
    r = R(seed + 50)
    return tree(x, base, h, seed=seed) + "".join(circ(x + r.uniform(-.24, .24) * h, base - h * .68 + r.uniform(-.2, .2) * h, h * .024, "#c8342c") for _ in range(20))


def perch(x, y, w=240): return path(f"M{x} {y} q{w/2} -14 {w} -4", "none", "#3a281c", 18)


# ---------------------------------------------------------------- the eighteen pictures
def i_generals():
    b = island(1) + apple_tree(160, 700, 560, 4)
    b += E(820, 800, 420, 60, "#c4a460") + general(690, 800, 1.45, 1, sit=True, arm=[(40, 40), (20, -20)], arm2=[(30, 60), (70, 40)])
    b += general(1050, 800, 1.35, -1, hair="#b8a898", moust=False, sit=True, arm=[(30, 30), (60, -30)], arm2=[(50, 20), (90, -10)])
    b += path("M520 700 C640 660 780 700 860 680 C960 660 1140 690 1220 730 L1240 830 C1000 870 760 850 500 830 Z", "#a8404a") + "".join(line(560 + k * 90, 690, 540 + k * 96, 838, "#d8b060", 6) for k in range(8))
    b += "".join(smallbird(x, y, 1.0, -1) for x, y in ((1150, 300), (1240, 250), (980, 230))) + tufts(9, 830, 890, 30, "#8a7a3a")
    return b


def i_muzhik():
    b = island(5) + apple_tree(1330, 720, 640, 8)
    b += muzhik(820, 850, 1.55, -1, arm=[(30, 40), (80, 20)], arm2=[(20, 60), (70, 50)])
    b += glow(620, 700, 190, "#ffb050", .6) + path("M580 800 C560 740 610 720 610 690 C650 720 690 750 660 800 Z", "#ff9a2a") + "".join(line(540, 810 + k * 6, 700, 790 + k * 14, "#4a2e1c", 14) for k in (0, 1))
    b += path("M560 650 C560 720 700 720 700 650 Z", "#3a3a44") + ell(630, 650, 70, 14, "#55555f") + "".join(path(f"M{600+k*30} 630 q-24 -40 0 -70 q24 -30 0 -70", "none", "#f4efe2", 8, op(.5)) for k in range(3))
    b += general(270, 850, 1.3, 1, sit=True, arm=[(40, 40), (70, 0)]) + general(440, 880, 1.15, 1, hair="#b8a898", moust=False, sit=True, arm=[(40, 50), (80, 30)])
    b += plate(1060, 830, "#c8342c", 1.4) + "".join(circ(1010 + k * 34, 808 - (k % 2) * 14, 20, "#c8342c") for k in range(4)) + bird(1120, 740, 1.4, -1, "#a86a3a", "#6a4a30")
    return b


def ii_landowner():
    b = drawing_room(4, warm=True) + glow(700, 420, 560, "#ffc873", .3)
    b += squire(590, 850, 1.6, 1, sit=True, seat="#4a2e1c", arm=[(30, 60), (80, 40)]) + table(900, 640, 560, 170, "#2f5a44")
    b += "".join(rect(720 + (k % 5) * 78, 612 + (k // 5) * 2 - (k // 5) * 26, 46, 26, "#f4efe2", 4) + circ(743 + (k % 5) * 78, 625 - (k // 5) * 26, 6, "#b02a30" if k % 2 else INK) for k in range(10))
    b += candle(1150, 640, 1.2) + rect(640, 590, 90, 22, "#efe6d2", 3) + f'<text x="685" y="607" font-size="19" text-anchor="middle" font-family="Lora,serif" fill="{INK}">ВѢСТЬ</text>'
    b += plate(1000, 650, "#8a4a20") + rect(985, 622, 38, 22, "#a86a30", 4)
    return b


def ii_wild():
    b = forest(12) + house(1220, 660, 1.0)
    b += wild_man(620, 840, 1.6, 1) + bear(1240, 850, 1.05, -1) + hare(260, 850, .9, -1, run=True) + tufts(5, 800, 890, 70, "#3a4a1c")
    return b


def iii_gudgeon():
    b = water(3)
    b += path("M0 260 C260 250 470 380 500 560 C530 720 420 800 200 830 L0 850 Z", "#4a3c2c") + E(245, 600, 190, 125, "#1a140e")
    b += fish(250, 600, 1.05, 1, col="#b8a870", mood="scared") + pike(1120, 330, 1.45, -1, tilt=6) + fish(980, 700, .55, -1, col="#8a8a98") + fish(1220, 650, .4, -1, col="#8a8a98")
    return b


def iii_hook():
    b = water(8, "#6aa8ac", "#1a3c44")
    b += line(960, 0, 960, 430, "#e8e4d4", 4) + path("M960 430 L960 510 C960 560 890 556 896 506 l12 16", "none", "#b8bcc4", 12)
    b += path("M968 440 C1010 470 930 490 962 512 C1000 540 940 570 906 528", "none", "#c86a5a", 20) + glow(940, 500, 170, "#ffe08a", .35)
    b += "".join(line(1220 + k * 55, 0, 1150 + k * 75, 640, "#c8b890", 4) for k in range(7)) + "".join(path(f"M{1205 - k * 6} {90 + k * 90} q180 {40} 390 0", "none", "#c8b890", 4) for k in range(7))
    b += fish(480, 520, 1.7, 1, col="#b8a870", mood="scared") + fish(230, 330, .6, 1, col="#9a9a70") + fish(330, 720, .5, 1, col="#9a9a70", mood="sad")
    return b


def iv_run():
    b = forest(21, night=True) + path("M560 900 C700 790 940 740 1000 660 L1080 660 C1070 760 920 820 940 900 Z", "#6a6450")
    b += hare(760, 800, 1.9, 1, run=True) + "".join(line(330 - k * 30, 640 + k * 45, 530 - k * 30, 640 + k * 45, "#c8d0e0", 6, op(.55)) for k in range(4))
    return b


def iv_wolves():
    b = forest(27) + path("M780 690 C820 420 1220 380 1560 690 Z", "#6a5a44") + E(1150, 640, 150, 100, "#1a120e")
    b += wolf(1020, 830, 1.35, -1) + wolf(1420, 800, 1.1, -1, col="#857a74")
    b += "".join(E(x, y, 90, 56, c) for x, y, c in ((190, 770, "#4e6a3a"), (330, 750, "#3f5a34"), (450, 790, "#4e6a3a"))) + hare(340, 850, 1.25, 1, scared=True)
    b += E(240, 830, 100, 50, "#33482c") + E(450, 850, 90, 40, "#3f5a34")
    return b


def v_siskin():
    b = forest(33) + bear(800, 860, 1.65, 1, epaulettes=True)
    b += perch(130, 330) + smallbird(230, 300, 2.0, 1, "#3a3a44", "#22222c") + perch(1250, 270) + smallbird(1360, 240, 2.0, -1, "#4a4a58", "#30303a")
    b += smallbird(330, 560, 1.4, 1, "#c4a060", "#6a5a3a") + owl(1340, 620, 1.2) + perch(1270, 626, 160)
    b += "".join(path(f"M{x} {y} q14 -16 28 -2 q-10 14 6 24", "none", "#d8c040", 7) for x, y in ((960, 460), (1040, 520), (940, 570)))
    return b


def v_den():
    b = forest(38) + path("M520 800 C560 300 1280 280 1420 800 Z", "#5a4630") + path("M640 800 C660 440 1140 420 1240 800 Z", "#22160e")
    b += bear(900, 800, 1.2, 1, epaulettes=True, asleep=True)
    b += "".join(f'<text x="{1090 + k * 60}" y="{440 - k * 60}" font-size="{50 + k * 16}" font-family="Lora,serif" fill="#f4efe2">z</text>' for k in range(3))
    b += muzhik(230, 870, 1.25, 1, arm=[(40, 50), (90, 40)]) + plate(450, 735, "#e0a0a0", 1.3) + ell(450, 712, 46, 24, "#e8b0a8") + circ(496, 705, 16, "#e8b0a8")
    b += "".join(path(f"M{x-30} 850 C{x-44} 790 {x+44} 790 {x+30} 850 Z", "#c89038") + ell(x, 800, 20, 8, "#8a5a20") for x in (1350, 1430))
    b += bird(1270, 850, 1.6, -1, "#f4efe2", "#d8cfba")
    return b


def vi_court():
    b = sky("#7a9ac8", "#f0d8b0", 900) + hill(640, "#8a9a7a", 42, 40) + hill(760, "#5a6a48", 43, 30)
    b += poly("#6a5a58", (500, 900), (640, 560), (730, 520), (880, 510), (980, 590), (1130, 900)) + poly("#8a7a72", (640, 560), (730, 520), (760, 700), (690, 900), (500, 900))
    b += eagle(790, 510, 1.35, 1, wings=True, crown=True)
    b += owl(330, 820, 1.4) + smallbird(1240, 780, 2.6, -1, "#e8e4d8", "#2a2a34") + smallbird(1430, 840, 2.2, -1, "#c87040", "#5a3a2a") + smallbird(170, 850, 2.0, 1, "#8a8a98", "#4a4a58")
    b += smallbird(1180, 300, 1.2, -1) + smallbird(380, 330, 1.0, 1, "#c4503c", "#3a3a44")
    return b


def vi_lesson():
    b = wall("#8a6a58", "#7c5c4a", "#3a251c", 660) + window(1120, 90, 300, 340, ("#aebcc8", "#dce0dc"), rain=False, seed=6, curtain="#4a3a6a") + rug(760, 830, 620)
    b += desk(800, 640, 620) + eagle(470, 790, 1.5, 1, crown=True) + rect(690, 560, 220, 84, "#f4efe2", 6) + line(800, 560, 800, 644, "#8a7a68", 5)
    b += f'<text x="745" y="620" font-size="46" text-anchor="middle" font-family="Lora,serif" fill="{INK}">АЗ</text><text x="855" y="620" font-size="46" text-anchor="middle" font-family="Lora,serif" fill="{INK}">БУКИ</text>'
    b += owl(1020, 640, 1.35) + rect(975, 640, 100, 18, "#2a3a5a", 3) + line(940, 560, 870, 590, "#4a2e1c", 8) + smallbird(1360, 750, 2.3, -1, "#d8c040", "#6a7a3a") + candle(560, 640, 1.0)
    return b


def vii_dispute():
    b = water(13)
    b += fish(520, 470, 2.2, 1, col="#c8a048", belly="#f0d888", deep=1.35) + fish(1140, 430, 1.55, -1, col="#6a7a58", fin="#8a5a48", deep=.8, mood="angry")
    b += "".join(path(f"M{x} 770 q28 -34 56 0 Z", "#e8d0b0") + line(x + 28, 752, x + 28, 770, "#b89070", 3) for x in (600, 700, 940))
    return b


def vii_pike():
    b = water(17, "#3a6a74", "#0e222a")
    b += pike(1030, 430, 1.9, -1) + fish(260, 540, 1.3, 1, col="#c8a048", belly="#f0d888", deep=1.35)
    b += fish(1220, 720, .7, -1, col="#7a7a88", deep=.8) + fish(1410, 690, .6, -1, col="#7a7a88", deep=.8) + fish(150, 250, .5, 1, col="#8a8a70")
    return b


def vii_field():
    b = sky("#b8c4c8", "#eee0b8", 440) + circ(260, 150, 60, "#f8e0a0") + hill(420, "#8a8a5a", 51, 14) + vgrad(0, 460, W, 440, "#8a6a44", "#4a3422")
    b += "".join(path(f"M{-200 + k * 190} 900 Q{300 + k * 110} 640 {560 + k * 62} 470", "none", "#3a2816", 9, op(.6)) for k in range(12))
    r = R(52)
    b += "".join(E(r.uniform(0, W), r.uniform(600, 890), r.uniform(10, 34), r.uniform(8, 18), r.choice(["#8a8278", "#a89e90"])) for _ in range(46))
    b += nag(940, 790, 1.55, 1) + path("M700 560 L520 700 L470 790", "none", "#3a2a1a", 18) + path("M520 700 L400 650", "none", "#3a2a1a", 16) + poly("#6a6a70", (470, 780), (540, 800), (440, 830))
    b += muzhik(300, 830, 1.35, 1, coat="#c8c0a8", arm=[(50, 50), (100, 50)], tilt=14) + line(520, 680, 760, 540, "#2a1c10", 5) + "".join(bird(x, y, .8, 1, "#3a3a44", "#22222c") for x, y in ((1220, 220), (1310, 270)))
    return b


def viii_prancers():
    b = sky("#8ac0e4", "#f8ecb8", 470) + circ(800, 130, 90, "#ffd860") + glow(800, 130, 460, "#ffe08a", .55) + hill(440, "#c8b058", 61, 16) + vgrad(0, 500, W, 400, "#b89a50", "#7a5a30")
    b += path("M0 760 C500 720 1100 800 1600 740 L1600 900 L0 900 Z", "#a89070") + tufts(62, 640, 740, 60, "#8a7a2a") + nag(640, 790, 1.35, 1, lying=True)
    b += horse(1270, 660, 1.35, -1, col="#b05c2c") + gent(1020, 700, 1.0, -1, coat="#3a2a5a", arm=[(30, 40), (70, 10)]) + gent(230, 720, 1.05, 1, coat="#2a4a3a", hair=GREY, arm=[(30, 40), (60, 0)])
    return b


def ix_drying():
    b = sky("#86c0e0", "#f4e4b4", 900) + circ(1350, 140, 90, "#ffd860") + glow(1350, 140, 520, "#ffe08a", .6) + hill(700, "#9a9a5a", 71, 20) + house(230, 760, 1.0, roof="#8a4a30")
    b += rect(420, 190, 24, 620, "#5a3a24") + rect(1270, 190, 24, 620, "#5a3a24") + path("M430 210 Q860 300 1282 210", "none", "#3a2a1a", 6)
    for k, x in enumerate((560, 700, 1010, 1150)):
        yy = 210 + 90 * (1 - ((x - 857) / 427) ** 2) * .5 * 2 - 8
        b += line(x, yy, x, yy + 40, "#3a2a1a", 4) + vobla(x, yy + 60, .85, (-6, 4, -3, 7)[k], col="#a89070")
    b += line(857, 252, 857, 320, "#3a2a1a", 5) + vobla(857, 340, 1.6, 0, talk=True) + tufts(72, 760, 890, 60, "#6a6a2a")
    return b


def ix_chosen():
    b = wall("#6a3a40", "#5c3036", "#3a251c", 660) + "".join(rect(x, 60, 60, 600, "#d8cfba") + rect(x - 14, 50, 88, 24, "#c4b8a0") for x in (90, 1450)) + frame(660, 90, 280, 220, "#3a4a68")
    b += table(800, 640, 700, 180, "#2f5a44")
    b += line(800, 290, 800, 400, "#2a1a14", 4) + vobla(800, 410, 1.15, 0, talk=True) + rect(740, 628, 120, 16, "#2a1a14", 4) + line(800, 628, 800, 610, "#2a1a14", 6)
    for k, (x, fl, c, h) in enumerate(((270, 1, "#23263a", BROWN), (420, 1, "#2a3a30", GREY), (1180, -1, "#3a2a2a", DARK), (1340, -1, "#23263a", GREY))):
        b += gent(x, 870 - (k in (1, 2)) * 40, 1.35, fl, coat=c, hair=h, arm=[(30, 40), (50, -10)] if k % 2 else [(20, 60), (60, 60)])
    return b


PICS = {"01_generals_island": i_generals, "02_muzhik_cooks": i_muzhik, "03_patience": ii_landowner, "04_gone_wild": ii_wild, "05_gudgeon_hole": iii_gudgeon,
        "06_hook_and_net": iii_hook, "07_hare_runs": iv_run, "08_wolf_den": iv_wolves, "09_major_bear": v_siskin, "10_bear_den": v_den, "11_eagle_court": vi_court,
        "12_eagle_lesson": vi_lesson, "13_carp_and_ruff": vii_dispute, "14_the_pike": vii_pike, "15_konyaga_plough": vii_field, "16_idle_prancers": viii_prancers,
        "17_vobla_drying": ix_drying, "18_vobla_speaks": ix_chosen}


def cover(lang="en"):
    """3000x3000 square; on the A5 cover it sits between two bands of the colours of its top (#14304a) and bottom (#0c242c) edges."""
    S = 3000
    b = vgrad(0, 0, S, 1900, "#14304a", "#3a7a86", "#e8c488") + circ(2380, 1180, 190, "#ffe0a0") + glow(2380, 1180, 700, "#ffe08a", .45)
    b += g(hill(0, "#4a6a48", 81, 30, 1600, 260), 0, 1720, 1.9)
    b += g(tree(0, 0, 400, seed=82), 160, 2060, 2.2) + g(tree(0, 0, 400, seed=83), 2870, 2000, 1.9)
    b += g(bear(0, 0, 1.0, 1, epaulettes=True), 750, 2130, 1.9) + g(hare(0, 0, 1.0, 1), 1480, 2120, 1.75) + g(nag(0, 0, 1.0, -1), 2250, 2120, 1.9)
    b += g(eagle(0, 0, 1.0, -1, wings=True), 2520, 1660, .8)
    b += path("M0 2120 C500 2070 900 2170 1500 2110 C2100 2060 2500 2170 3000 2100 L3000 3000 L0 3000 Z", "#2c6a74") + vgrad(0, 2330, S, 670, "#2c6a74", "#0c242c")
    b += "".join(path(f"M{120 + k * 390} {2230 + (k % 3) * 40} q50 -18 100 0 q50 18 100 0", "none", "#c8e8e8", 8, op(.55)) for k in range(8))
    b += g(fish(0, 0, 1.0, 1, col="#c8a048", belly="#f0d888", deep=1.3), 820, 2600, 2.1) + g(pike(0, 0, 1.0, -1), 2060, 2650, 1.75)
    a, words, sub = (("М. Е. САЛТЫКОВ-ЩЕДРИН", [("Сказки", 430)], "ДЕВЯТЬ ИЗБРАННЫХ СКАЗОК") if lang == "ru"
                     else ("M. E. SALTYKOV-SHCHEDRIN", [("Tales", 430)], "A SELECTION OF NINE"))
    t = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="270" font-size="120" letter-spacing="18" fill="#e8c078">{a}</text>'
    y = 730
    for w, fs in words:
        t += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'
    t += f'<rect x="1270" y="850" width="460" height="6" fill="{GOLD}"/><text x="1500" y="1010" font-size="92" letter-spacing="14" fill="{CREAM}">{sub}</text>'
    return svg(b + t + "</g>", S, S, False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for n, fn in PICS.items():
        artlib._ids[0] = 0
        open(f"art/{n}.svg", "w", encoding="utf-8").write(svg(fn()))
    for lang, f in (("en", "cover"), ("ru", "cover_ru")):
        artlib._ids[0] = 0
        open(f"art/{f}.svg", "w", encoding="utf-8").write(cover(lang))
    print(len(PICS), "pictures + 2 covers")

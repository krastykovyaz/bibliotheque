#!/usr/bin/env python3
"""Illustrations (one per poem) and covers for Pushkin's Selected Poems: flat storybook style, helpers in lib_art.py (the house style of
Eugene Onegin). Run in this folder:  python3 make_art.py   -> art/*.svg (1600x900) and art/cover.svg, art/cover_ru.svg (3000x3000).
No violence or death is shown."""
import math, os
from lib_art import *
from lib_art import R

SCENES = {}


def scene(fn):
    SCENES[fn.__name__[1:]] = fn
    return fn


def hills(y, col, seed=1, amp=40, h=900):
    r = R(seed)
    d, x = f"M-20 {y}", -20
    while x < 1640:
        w = r.uniform(180, 340)
        d += f" Q{x+w/2:.0f} {y-r.uniform(.4, 1.0)*amp*2:.0f} {x+w:.0f} {y-r.uniform(-.3, .3)*amp:.0f}"
        x += w
    return path(d + f" V{h} H-20 Z", col)


def pine(x, y, s=1.0, col="#2f5a46", snow=False):
    g = rect(-8, -40, 16, 40, "#4a3628")
    for i in range(5):
        w = 100 - i * 17
        g += path(f"M{-w} {-40-i*58} L0 {-120-i*58} L{w} {-40-i*58} Z", col)
        if snow:
            g += path(f"M{-w*.6:.0f} {-62-i*58} L0 {-120-i*58} L{w*.6:.0f} {-62-i*58} Q0 {-84-i*58} {-w*.6:.0f} {-62-i*58} Z", "#f4f7fb", None, 0, .95)
    return at(x, y, s, g)


def birch(x, y, s=1.0, leaf="#d9a23a", seed=1):
    r = R(seed)
    g = path("M-9 0 Q-6 -160 -10 -300 L10 -300 Q6 -160 9 0 Z", "#e9e4d6") + "".join(path(f"M-9 {-30-i*52} h{r.choice([14, 12, 16])}", "none", INK, 5) for i in range(5))
    for _ in range(11):
        g += ell(r.uniform(-70, 70), r.uniform(-410, -240), r.uniform(34, 58), r.uniform(26, 40), leaf, .9)
    return at(x, y, s, g)


def oak(x, y, s=1.0, leaf="#5f8a46"):
    g = path("M-26 0 Q-14 -120 -34 -230 L34 -230 Q14 -120 26 0 Z", "#4a3628") + path("M0 -200 L-90 -290 M0 -190 L100 -280", "none", "#4a3628", 18)
    for dx, dy, rx in ((-90, -310, 86), (0, -370, 110), (100, -300, 90), (-30, -300, 80), (50, -320, 80)):
        g += ell(dx, dy, rx, rx * .68, leaf)
    return at(x, y, s, g)


def manor(x, y, s=1.0, wall="#e6cf8e", roof="#5f7a5a"):
    g = rect(-260, -170, 520, 170, wall) + rect(-290, -178, 580, 18, "#f1e8d0") + path("M-262 -176 L0 -214 L262 -176 Z", roof)
    g += rect(-120, -240, 240, 80, wall) + path("M-140 -240 L0 -318 L140 -240 Z", "#f1e8d0") + circ(0, -268, 18, "#c9b078")
    g += "".join(rect(-102 + i * 36, -160, 14, 160, "#f6f0e0") for i in range(6)) + rect(-122, -166, 244, 12, "#f6f0e0")
    g += "".join(rect(a, -128, 34, 56, "#ffd37a") + path(f"M{a+17} -128 v56 M{a} -100 h34", "none", "#f6f0e0", 4) for a in (-230, -184, 150, 196)) + rect(-22, -96, 44, 96, "#7a5a3a", 14)
    return at(x, y, s, g)


def table(x, y, w=520, h=150, cloth="#efe6d2", top="#7a5236"):
    return rect(x - w / 2, y - h, w, 18, top, 4) + path(f"M{x-w/2+6} {y-h+14} H{x+w/2-6} L{x+w/2-30} {y-h+60} H{x-w/2+30} Z", cloth) + \
        path(f"M{x-w/2+10} {y-h+18} L{x-w/2+40} {y} H{x-w/2+70} L{x-w/2+50} {y-h+18} Z M{x+w/2-10} {y-h+18} L{x+w/2-40} {y} H{x+w/2-70} L{x+w/2-50} {y-h+18} Z", "#5a3a26")


def stars(seed, n=90, y1=420):
    r = R(seed)
    return "".join(circ(r.uniform(0, 1600), r.uniform(10, y1), r.choice([2, 2, 3, 4]), "#f4f0d8", r.uniform(.4, .95)) for _ in range(n))


def snow(seed, n=240, w=1600, h=900, slant=0):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y, k = r.uniform(0, w), r.uniform(0, h), r.choice([3, 3, 4, 5, 7])
        out += path(f"M{x:.0f} {y:.0f} l{-slant} {slant*.35:.0f}", "none", "#f6f9ff", k, .8) if slant else circ(x, y, k * .8, "#f6f9ff", .85)
    return out


def snowground(y):
    return rect(0, y, 1600, 900 - y, "#dfe7f2") + path(f"M0 {y} Q300 {y-40} 640 {y} T1300 {y} T1600 {y-14} V{y+30} H0 Z", "#f5f8fd")


def poet(x, y, s=1.0, coat="#2c3458", arms=((-58, -110), (58, -110)), flip=1, mood="calm", rot=0, hat=False):
    """The poet: a dark coat, curly dark hair and side-whiskers."""
    hair = "#2e1e16"
    g = man(0, 0, 1.0, coat, "#d9b46a", "tall" if hat else None, "#1b1a26", hair, arms, 1, mood)
    curls = "".join(circ(a, b, r, hair) for a, b, r in ((-30, -278, 12), (-18, -291, 13), (0, -296, 13), (18, -291, 13), (30, -278, 12), (-34, -262, 9), (34, -262, 9)))
    if hat:
        curls = circ(-32, -270, 10, hair) + circ(32, -270, 10, hair)
    g += curls + path("M-31 -260 q2 22 12 30 M31 -260 q-2 22 -12 30", "none", hair, 8)
    g += path("M-20 -228 L0 -214 L20 -228 L12 -206 L0 -214 L-12 -206 Z", "#f4efe4")
    return at(x, y, s, g, flip, rot)


def horse(x, y, s=1.0, col="#6a3f2a", mane="#2a1a14", flip=1, run=False):
    legs = ("M-70 -90 L-120 -40 L-112 0 M-40 -80 L-20 -40 L-52 -6 M60 -90 L112 -52 L150 -46 M80 -100 L130 -92 L146 -62" if run else
            "M-70 -90 L-74 0 M-40 -84 L-38 0 M56 -84 L54 0 M84 -90 L88 0")
    g = path(legs, "none", col, 17)
    g += path("M-92 -124 Q-132 -112 -140 -50", "none", mane, 22)
    g += ell(0, -118, 104, 46, col)
    g += path("M62 -140 L112 -214 L142 -206 L104 -102 Z", col) + path("M108 -222 Q150 -224 176 -176 Q180 -160 162 -158 L122 -186 Z", col)
    g += path("M112 -214 L108 -244 L126 -218 Z", col) + path("M106 -216 Q80 -180 70 -138", "none", mane, 17) + circ(140, -200, 5, INK)
    g += path("M172 -170 Q120 -150 96 -124", "none", "#c8a45a", 5)
    return at(x, y, s, g, flip)


def sleigh(x, y, s=1.0, col="#7a2f2a", flip=1):
    g = path("M-130 -20 H96 Q150 -20 158 -74", "none", "#2a2024", 12) + path("M-90 -20 V-48 M60 -20 V-48", "none", "#2a2024", 10)
    g += path("M-124 -130 Q-104 -46 -60 -48 H72 Q104 -50 116 -102 L90 -90 H-70 Q-96 -96 -124 -130 Z", col) + path("M-100 -74 Q0 -56 96 -84", "none", GOLD, 6)
    return at(x, y, s, g, flip)


def bird(x, y, s=1.0, body="#c4562e", flip=1):
    g = path("M-10 -4 Q-52 -70 -96 -66 Q-66 -30 -40 6 Z", "#5a3a2e") + ell(0, 0, 40, 24, body) + circ(32, -16, 19, body)
    g += path("M48 -20 l24 4 l-24 8 Z", GOLD) + circ(38, -20, 4, INK) + path("M-36 2 l-44 26 l12 -28 Z", "#5a3a2e")
    g += path("M-6 -10 Q-10 -84 36 -100 Q26 -52 22 -8 Z", "#7a4a34")
    return at(x, y, s, g, flip)


def eagle(x, y, s=1.0, flip=1):
    d, m = "#3a2a22", "#54382a"
    g = path("M-10 -70 Q-90 -170 -170 -156 Q-140 -136 -150 -122 Q-116 -120 -122 -100 Q-90 -102 -90 -80 Q-60 -86 -30 -40 Z", d)
    g += ell(0, -56, 44, 62, m) + path("M-24 0 L-18 -20 M16 0 L12 -20", "none", GOLD, 9) + path("M-26 -8 Q-40 30 -18 40 L-4 -4 Z", d)
    g += circ(20, -130, 30, "#6a4a34") + path("M44 -140 Q80 -134 70 -106 Q64 -122 44 -118 Z", GOLD) + circ(30, -136, 6, "#ffd25a") + circ(31, -136, 3, INK)
    g += path("M18 -96 Q60 -40 20 0 Q10 -50 18 -96 Z", d)
    return at(x, y, s, g, flip)


def lyre(x, y, s=1.0, col=GOLD):
    g = path("M-40 0 Q-90 -40 -56 -110 Q-40 -136 -62 -156 M40 0 Q90 -40 56 -110 Q40 -136 62 -156", "none", col, 14)
    g += path("M-54 -128 H54 M-40 0 H40", "none", col, 11) + "".join(path(f"M{a} -126 V-4", "none", "#f6ead0", 3) for a in (-24, -8, 8, 24))
    return at(x, y, s, g)


def quill(x, y, s=1.0, rot=-30):
    g = path("M0 0 Q-44 -70 -10 -170 Q8 -210 34 -228 Q50 -150 26 -90 Q14 -50 0 0 Z", "#f4efe2") + path("M0 0 Q4 -110 30 -216", "none", "#b8a888", 4) + path("M0 0 L-4 22", "none", "#8a7450", 5)
    return at(x, y, s, g, 1, rot)


def inkwell(x, y, s=1.0):
    return at(x, y, s, path("M-34 0 Q-44 -44 -20 -52 H20 Q44 -44 34 0 Z", "#2a3450") + rect(-16, -66, 32, 16, GOLD, 3) + ell(-12, -30, 6, 14, "#5a6a98"))


def mountains(y, col, cap, peaks):
    g = ""
    for x, top, w in peaks:
        g += path(f"M{x-w} {y} L{x} {top} L{x+w} {y} Z", col)
        k = .28
        g += path(f"M{x-w*k:.0f} {top+(y-top)*k:.0f} L{x} {top} L{x+w*k:.0f} {top+(y-top)*k:.0f} L{x+w*k*.4:.0f} {top+(y-top)*k*.8:.0f} L{x} {top+(y-top)*k*1.15:.0f} L{x-w*k*.5:.0f} {top+(y-top)*k*.8:.0f} Z", cap)
    return g


def grass(y, seed, col, n=160):
    r = R(seed)
    return "".join(path(f"M{(x := r.uniform(0, 1600)):.0f} {(b := r.uniform(y + 20, 900)):.0f} q{r.uniform(-6, 6):.0f} -18 {r.uniform(-12, 12):.0f} -30", "none", col, 3, .7) for _ in range(n))


def blossom(x, y, s=1.0, seed=2):
    r = R(seed)
    g = path("M0 0 Q90 -20 160 -70 Q230 -96 300 -90 M120 -48 Q150 -110 200 -140", "none", "#5a4032", 12)
    for _ in range(48):
        a = r.uniform(30, 300)
        b = -a * .32 + r.uniform(-60, 26)
        g += "".join(circ(a + 11 * math.cos(k * 1.2566), b + 11 * math.sin(k * 1.2566), 9, "#fbeff0") for k in range(5)) + circ(a, b, 6, "#e8a83a")
    return at(x, y, s, g)


# ------------------------------------------------------------------ one picture per poem
@scene
def s01_chaadaev():
    b = glow(1150, 430, 420, .4, "#ffd9a0") + clouds(3, "#b87a86", 6, 80, 260, .55)
    star = "M1150 120 L1164 178 L1224 192 L1164 208 L1150 266 L1136 208 L1076 192 L1136 178 Z"
    b += glow(1150, 192, 130, .5, "#fff6d0") + path(star, "#fff8e0")
    b += at(0, 0, 1, skyline(590, 8, .12, ("#6a5670", "#5c4a68", "#73607a"), 0, 1600, 70, 130)) + fortress(1180, 590, .62, "#8a7086")
    b += rect(0, 590, 1600, 150, "#57628a") + waves(600, 730, "#4e5a84", "#596692", "#e8b89a", 14, 3) + embankment(730, 170) + railing(740, 0, 1600, 80)
    b += poet(500, 852, 1.45, "#2c3458", ((-50, -110), (130, -250))) + man(720, 852, 1.5, "#54384a", "#d9b46a", None, "#222", "#8a5a30", ((-66, -110), (58, -112)))
    return svg(b, "#2a2c58", "#f0a878")


@scene
def s02_prisoner():
    b = rect(0, 0, 1600, 900, "#3b3440")
    r = R(5)
    for j in range(12):
        for i in range(11):
            b += rect(i * 170 - (j % 2) * 85, j * 78, 162, 70, r.choice(["#4a4250", "#453e4b", "#504856"]), 8)
    wx, wy, ww, wh = 760, 90, 640, 470
    b += rect(wx - 30, wy - 30, ww + 60, wh + 60, "#2a2430", 16)
    inner = rect(wx, wy, ww, wh, "#8cc2e8") + clouds(4, "#f4f8fc", 3, 150, 230, .9).replace("<ellipse", '<ellipse clip-path="url(#w)"')
    inner += mountains(470, "#8a9ac0", "#f6f8fc", ((900, 260, 150), (1090, 210, 190), (1270, 300, 130))) + rect(wx, 450, ww, 110, "#2f6aa0") + waves(470, 500, "#2f6aa0", "#3a78ae", "#dfeaf6", 9, 2).replace("<path", '<path clip-path="url(#w)"')
    b += f'<clipPath id="w"><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}"/></clipPath><g clip-path="url(#w)">{inner}</g>'
    b += eagle(1190, 556, 1.75, -1)
    b += "".join(path(f"M{x} {wy} V{wy+wh}", "none", "#17131c", 18) for x in range(wx + 80, wx + ww, 120)) + path(f"M{wx} {wy+190} H{wx+ww}", "none", "#17131c", 16)
    b += rect(wx - 50, wy + wh + 28, ww + 100, 30, "#6a5e70", 6)
    b += path(f"M{wx} {wy+wh+60} L120 900 H900 L{wx+ww} {wy+wh+60} Z", "#ffe6b0", None, 0, .13)
    b += rect(0, 770, 1600, 130, "#2a242c") + rect(200, 700, 420, 26, "#5a4436") + path("M230 726 V800 M590 726 V800", "none", "#4a3428", 18)
    b += poet(430, 812, 1.35, "#39404e", ((-62, -112), (62, -112)), 1, "sad")
    return svg(b, "#3b3440", "#2a242c")


@scene
def s03_bird():
    b = rect(0, 0, 1600, 900, "#d8b98c") + "".join(rect(x, 0, 60, 900, "#d2b080") for x in range(0, 1600, 140))
    b += rect(560, 60, 900, 700, "#f4efe2", 8) + rect(590, 90, 840, 640, "#a9d6f2")
    b += clouds(9, "#ffffff", 4, 160, 260, .0)
    b += glow(1280, 210, 190, .7, "#fff6c8") + circ(1280, 210, 60, "#fff4c0")
    b += ell(760, 250, 130, 34, "#fff") + ell(860, 228, 80, 30, "#fff")
    b += path("M590 620 Q820 540 1060 610 T1430 580 V730 H590 Z", "#8cc066") + path("M590 680 Q900 620 1430 690 V730 H590 Z", "#6ea84e")
    b += at(590, 300, 1, blossom(0, 0, 1.15, 4))
    b += bird(1150, 300, 1.75) + path("M1010 420 q40 -16 62 -52", "none", "#ffffff", 5, .8)
    b += rect(540, 730, 940, 40, "#e9dfc8", 6) + path("M520 90 Q600 300 540 730 L470 760 L470 70 Z", "#a8483a")
    b += path("M1480 90 Q1420 300 1470 730 L1550 760 V70 Z", "#a8483a")
    b += poet(400, 1010, 2.0, "#2c3458", ((-60, -110), (184, -268)))
    b += circ(770, 472, 26, SKIN) + path("M770 462 q34 -26 56 -30 M778 474 q40 -14 62 -12", "none", SKIN, 13)
    return svg(b, "#d8b98c", "#d8b98c")


@scene
def s04_sea():
    b = clouds(12, "#8fa0c4", 7, 60, 300, .8) + glow(1200, 380, 300, .35, "#ffdca0")
    b += rect(0, 430, 1600, 470, "#1f4f78") + waves(440, 900, "#1f5882", "#2a6c94", "#e8f2f8", 30, 7)
    b += ship(1180, 520, .55, sails="#f2ead6")
    b += path("M-20 900 V560 L90 520 L190 560 L300 505 L430 540 L520 660 L600 700 L660 900 Z", "#3a3038") + path("M90 520 L190 560 L150 700 L40 720 Z", "#4a3e46") + path("M300 505 L430 540 L400 690 L310 640 Z", "#4a3e46")
    b += poet(330, 522, 1.0, "#1c2038", ((-40, -100), (70, -120)))
    b += path("M300 312 Q200 340 150 480 Q240 420 308 430 Z", "#2a2e4c")
    for x, y in ((620, 180), (700, 140), (990, 230), (1340, 150)):
        b += path(f"M{x-34} {y} q18 -20 34 0 q18 -20 34 0", "none", "#f4f6fa", 7)
    b += "".join(ell(x, 860, 90, 24, "#eef6fa", .8) for x in (640, 760))
    return svg(b, "#4a6090", "#e8b890")


@scene
def s05_moment():
    b = glow(1050, 430, 520, .45, "#fff0c8") + stars(6, 40, 220)
    b += hills(590, "#4a5a6a", 3, 40) + forest(610, "#33464c", 8, 170) + rect(0, 620, 1600, 280, "#4a6448")
    b += path("M680 900 Q980 760 1020 620 H1100 Q1130 770 1420 900 Z", "#c9b492")
    b += willow(200, 720, 1.5, "#6a8a5c", 4) + willow(1480, 700, 1.3, "#6a8a5c", 9)
    b += fence(260, 640, 680, 70, "#8a7a6a")
    b += glow(1060, 560, 330, .55, "#fffbe8")
    b += woman(1060, 790, 1.55, "#f2ecdc", "#c9a86a", "#6a3a20", ((-70, -120), (62, -130)), 1, "#dfe6f4")
    b += poet(480, 850, 1.5, "#26304e", ((-44, -105), (84, -190)))
    r = R(3)
    b += "".join(circ(r.uniform(850, 1300), r.uniform(250, 720), r.choice([3, 4, 5]), "#fff6cc", .85) for _ in range(50))
    for x in (90, 180, 1340, 1420, 1510, 760):
        b += "".join(circ(x + dx, 830 + dy, 13, "#e8909c") + circ(x + dx, 830 + dy, 5, "#fbe09a") for dx, dy in ((0, 0), (32, 18), (-26, 30)))
    return svg(b, "#2e3a66", "#c8a8b0")


@scene
def s06_album():
    b = rect(0, 0, 1600, 900, "#e6d3b0") + "".join(rect(x, 0, 18, 700, "#dcc49a") for x in range(40, 1600, 110))
    b += rect(560, 50, 940, 590, "#f4efe2", 8) + rect(590, 80, 880, 530, "#b8dcee")
    b += path("M590 80 H900 Q820 170 700 190 Q640 200 590 250 Z", "#8a96b0") + glow(1270, 200, 180, .7, "#fff4b8") + circ(1270, 200, 56, "#ffe88a")
    for i, c in enumerate(("#d86a5a", "#e8a04a", "#efd45a", "#7ab06a", "#5a90c0", "#8a70b0")):
        b += path(f"M640 {470+i*13} Q980 {90+i*13} {1420-i*4} {470+i*13}", "none", c, 13, .75)
    b += path("M590 480 Q800 420 1010 470 T1470 440 V610 H590 Z", "#86b862") + path("M590 540 Q900 490 1470 560 V610 H590 Z", "#659a48")
    b += house(800, 500, .42) + oak(1370, 560, .55) + birch(660, 590, .7, "#8ab456", 3)
    b += path("M1030 80 V610 M590 250 H1470", "none", "#f4efe2", 12) + rect(540, 610, 980, 40, "#cbb58c", 6)
    b += rect(0, 700, 1600, 200, "#8a6040")
    b += woman(400, 900, 2.0, "#7a8ab8", "#f2ecdc", "#8a5226", ((30, -112), (112, -128)))
    b += rect(470, 696, 720, 26, "#7a5236", 6) + path("M500 722 V900 M1150 722 V900", "none", "#6a4430", 30)
    b += path("M560 694 Q660 640 770 684 Q880 640 980 694 Z", "#fbf7ec") + path("M770 684 V694", "none", "#b8a888", 5)
    b += "".join(path(f"M{x} {y} q30 -10 60 0 t50 0", "none", "#5a5a78", 3) for x, y in ((610, 672), (618, 686), (820, 672), (830, 686)))
    b += quill(628, 660, .9, 16) + inkwell(1040, 696, 1.1) + candle(1140, 696, 80)
    return svg(b, "#e6d3b0", "#e6d3b0")


@scene
def s07_evening():
    b = rect(0, 0, 1600, 900, "#6a4a34") + "".join(rect(0, y, 1600, 62, "#7a5840", 30) for y in range(0, 700, 68))
    b += rect(0, 700, 1600, 200, "#4a3226") + "".join(path(f"M{x} 700 L{x*1.5-400:.0f} 900", "none", "#35231a", 5) for x in range(0, 1700, 170))
    b += window(640, 130, 330, 330, "#1c2848", "#3f2a22", False)
    b += "".join(circ(R(11).uniform(0, 1) * 0 + x, y, k, "#eef4ff", .85) for x, y, k in [(R(i).uniform(652, 955), R(i + 99).uniform(142, 448), R(i + 7).choice([3, 4, 6])) for i in range(60)])
    b += path("M660 420 Q780 330 960 380", "none", "#dfe8fa", 6, .6) + path("M650 300 Q800 230 950 250", "none", "#dfe8fa", 4, .5)
    b += rect(1240, 300, 360, 500, "#d8d0c0", 14) + rect(1300, 560, 170, 160, "#2a1c18", 70) + glow(1385, 660, 210, .5, "#ffa040") + path("M1350 710 Q1360 620 1390 650 Q1400 590 1424 710 Z", "#ffb040") + rect(1220, 280, 400, 34, "#ece6d8", 6)
    # the spinning wheel
    wx, wy = 1090, 660
    b += f'<circle cx="{wx}" cy="{wy}" r="118" fill="none" stroke="#c89a5a" stroke-width="16"/>' + "".join(path(f"M{wx} {wy} L{wx+110*math.cos(a*.785):.0f} {wy+110*math.sin(a*.785):.0f}", "none", "#c89a5a", 7) for a in range(8)) + circ(wx, wy, 18, "#8a5a30")
    b += path(f"M{wx-80} 840 L{wx} {wy} L{wx+80} 840 M{wx-150} 790 H{wx+40} M{wx-140} 790 V640", "none", "#8a5a30", 14) + ell(wx - 140, 626, 30, 44, "#e8e0cc")
    b += rect(760, 700, 200, 22, "#3f2a22", 6) + path("M780 722 V850 M940 722 V850", "none", "#3f2a22", 18)
    b += woman(850, 840, 1.45, "#7a4a52", "#d8c8a0", "#888", ((30, -122), (132, -128)), 1, "#a86a3a", True)
    b += path("M1040 660 L950 626", "none", "#f2ead6", 4)
    b += poet(330, 860, 1.5, "#2c3458", ((-20, -130), (92, -150)))
    b += table(560, 830, 250, 150) + candle(540, 680, 90) + rect(590, 644, 40, 36, "#b8c4cc", 6)
    return svg(b, "#6a4a34", "#6a4a34")


@scene
def s08_nurse():
    b = rect(0, 0, 1600, 900, "#5a4232") + "".join(rect(0, y, 1600, 68, "#6a4e3a", 32) for y in range(0, 900, 76))
    b += rect(560, 60, 960, 640, "#3f2a22", 10) + rect(595, 95, 890, 570, "#c8a0a0")
    b += rect(595, 95, 890, 190, "#8a86a8") + rect(595, 285, 890, 110, "#e8b890")
    b += path("M595 430 Q900 390 1485 440 V665 H595 Z", "#dfe6f0")
    r = R(21)
    for i in range(18):
        x = 620 + i * 50
        if abs(x - 1040) > 110:
            b += pine(x, 450 + abs(x - 1040) * .28, r.uniform(.5, .85), "#26463e", True)
    b += path("M1025 420 Q1060 480 1000 540 Q920 610 960 665 H1220 Q1090 600 1100 540 Q1120 470 1050 420 Z", "#4a4450")
    b += fence(595, 900, 650, 80, "#3a2c28") + fence(1250, 1484, 650, 80, "#3a2c28")
    b += path("M1040 95 V665 M595 300 H1485", "none", "#3f2a22", 14) + rect(540, 665, 1000, 36, "#8a664a", 6)
    b += path("M560 60 Q680 260 590 520 L520 560 V50 Z", "#b8503e") + path("M1520 60 Q1400 260 1490 520 L1560 560 V50 Z", "#b8503e")
    b += woman(420, 1010, 2.2, "#6a5a7a", "#d8c8a0", "#999", ((42, -126), (88, -130)), 1, "#a86a3a", True)
    hx, hy = 420 + 2.2 * 62, 1010 - 2.2 * 128
    b += path(f"M{hx-70} {hy-30} L{hx+60} {hy+14} M{hx-40} {hy+30} L{hx+50} {hy-46}", "none", "#e8e2d0", 6) + circ(hx + 70, hy + 90, 36, "#c8483a") + path(f"M{hx+10} {hy+10} Q{hx+40} {hy+80} {hx+70} {hy+90}", "none", "#c8483a", 7)
    b += path(f"M{hx-44} {hy} h90 l-10 62 h-70 Z", "#d8685a")
    b += candle(1380, 668, 70)
    return svg(b, "#5a4232", "#5a4232")


@scene
def s09_prophet():
    b = stars(9, 70, 300) + glow(1080, 340, 520, .4, "#ffe0a0")
    b += hills(620, "#8a5a50", 4, 50) + hills(700, "#a87058", 7, 34) + hills(790, "#7a5048", 11, 26)
    b += path("M760 900 L800 760 L420 640 M800 760 L1240 650", "none", "#d8b088", 34, .7)
    wing = lambda a, l, c: f'<g transform="translate(1080 360) rotate({a})"><path d="M0 0 Q{l*.45:.0f} {-l*.34:.0f} {l} {-l*.08:.0f} Q{l*.8:.0f} {l*.02:.0f} {l*.86:.0f} {l*.1:.0f} Q{l*.6:.0f} {l*.1:.0f} {l*.64:.0f} {l*.2:.0f} Q{l*.3:.0f} {l*.2:.0f} 0 {l*.12:.0f} Z" fill="{c}"/></g>'
    for a, l, c in ((-48, 340, "#f8e8c0"), (-6, 400, "#f4d890"), (38, 310, "#e8b868")):
        b += wing(a, l, c) + f'<g transform="translate(2160 0) scale(-1 1)">{wing(a, l, c)}</g>'
    b += glow(1080, 330, 230, .7, "#fff8d8") + path("M1040 340 Q1080 322 1120 340 L1164 600 Q1080 640 996 600 Z", "#fdf6e4")
    b += path("M1046 360 Q970 440 900 470 M1114 360 Q1150 430 1130 480", "none", "#fdf6e4", 26) + circ(898, 472, 14, SKIN)
    b += circ(1080, 288, 42, SKIN) + path("M1036 292 Q1026 226 1080 236 Q1134 226 1124 292 Q1118 250 1080 254 Q1042 250 1036 292 Z", "#c89040")
    b += path("M1064 290 q8 6 16 0 M1086 290 q8 6 16 0", "none", INK, 4) + f'<ellipse cx="1080" cy="222" rx="52" ry="13" fill="none" stroke="{GOLD}" stroke-width="8"/>'
    # the traveller, on his knees
    b += path("M560 770 Q540 660 600 590 Q640 560 670 596 L690 700 L770 760 L740 786 L650 750 L640 790 H540 Z", "#4a3a52")
    b += path("M630 640 Q700 640 740 580", "none", "#4a3a52", 28) + circ(744, 574, 15, SKIN)
    b += circ(640, 556, 38, SKIN) + path("M602 560 Q594 506 644 512 Q686 516 676 544 Q646 526 626 544 Q622 570 620 596 Q600 590 602 560 Z", "#5a3a28") + circ(660, 548, 5, INK) + path("M640 580 Q660 620 682 580", "#5a3a28")
    return svg(b, "#2a2448", "#c87860")


@scene
def s10_friend():
    b = clouds(31, "#8a94b4", 6, 50, 250, .7) + hills(560, "#aab8d0", 2, 30) + forest(590, "#3a5058", 6, 150)
    b += snowground(610) + manor(440, 650, .95, "#d8b878", "#5a5a7a") + pine(100, 700, 1.3, snow=True) + pine(1500, 660, 1.2, snow=True)
    b += fence(760, 1600, 660, 60, "#6a5a50")
    b += path("M1600 870 Q1100 800 900 830", "none", "#b8c6da", 20) + path("M1600 910 Q1100 850 860 884", "none", "#b8c6da", 20)
    b += horse(960, 830, 1.15, "#7a4a30", flip=-1) + sleigh(1280, 844, 1.25, flip=-1)
    b += man(1290, 750, .9, "#4a5a7a", "#d9b46a", "tall", "#3a2a2a", "#8a5a30", ((-80, -170), (70, -240)))
    bx, by = 826, 624
    b += path(f"M{bx} {by} q-26 6 -24 40 h48 q2 -34 -24 -40 Z", GOLD) + circ(bx, by + 46, 7, "#8a6a30") + path(f"M{bx-48} {by+20} q-14 18 0 36 M{bx+48} {by+20} q14 18 0 36", "none", "#fff6d0", 6)
    b += poet(640, 850, 1.35, "#2c3458", ((-88, -250), (100, -230)))
    b += snow(8, 170)
    return svg(b, "#5a6890", "#e8d0c0")


@scene
def s11_road():
    b = stars(4, 60, 260) + moon(1180, 190, 62) + clouds(14, "#4a5478", 7, 120, 300, .55)
    b += hills(560, "#7a88ac", 5, 30) + forest(590, "#28344c", 9, 110, 0, 620) + snowground(590)
    b += path("M360 900 Q760 720 900 640 T1000 592 H1060 Q1100 650 1140 720 Q1260 820 1420 900 Z", "#aebbd2")
    for x, y, s in ((1180, 690, .85), (1330, 800, 1.25), (1090, 615, .5)):
        g = rect(-14, -200, 28, 200, "#f2f4f8") + "".join(path(f"M-14 {-190+i*44} l28 22 v22 l-28 -22 Z", INK) for i in range(4)) + rect(-18, -212, 36, 16, INK)
        b += at(x, y, s, g)
    b += horse(470, 730, .9, "#4a2e24", flip=-1, run=True) + horse(540, 800, 1.05, "#7a4a30", flip=-1, run=True) + horse(420, 850, 1.0, "#2e2426", flip=-1, run=True)
    b += path("M300 540 Q400 420 520 560", "none", "#c8483a", 16) + circ(406, 494, 20, GOLD)
    b += sleigh(930, 812, 1.45, flip=-1)
    b += man(820, 760, .92, "#7a4a2e", "#d9b46a", "tall", "#3a2a22", "#8a5a30", ((-90, -150), (-70, -130)), beard="#8a5a30")
    b += poet(1000, 730, .85, "#2c3458", ((-30, -110), (30, -112)), hat=True)
    b += path("M760 640 Q640 660 600 660", "none", "#3a2a20", 6)
    b += "".join(ell(x, 862, 90, 26, "#f7f9fd", .85) for x in (1140, 1260)) + snow(15, 150)
    return svg(b, "#141c38", "#5a6894")


@scene
def s12_siberia():
    b = rect(0, 0, 1600, 900, "#1b1620")
    r = R(17)
    b += path("M0 0 H1600 V900 H1400 L1360 420 Q1240 150 800 130 Q360 150 240 420 L200 900 H0 Z", "#2e2630")
    for _ in range(90):
        x, y = r.uniform(0, 1600), r.uniform(0, 900)
        if not (250 < x < 1350 and y > 170):
            b += path(f"M{x:.0f} {y:.0f} l{r.uniform(30, 90):.0f} {r.uniform(-20, 20):.0f} l{r.uniform(-20, 20):.0f} {r.uniform(30, 60):.0f} l{r.uniform(-70, -30):.0f} {r.uniform(-10, 10):.0f} Z", r.choice(["#3c323e", "#342a36", "#463a46"]))
    b += path("M1080 0 H1280 L820 900 H320 Z", "#ffe0a0", None, 0, .17) + path("M1140 0 H1230 L700 900 H480 Z", "#ffeec0", None, 0, .18) + path("M1060 0 H1300 L1262 56 H1090 Z", "#fff0c0")
    b += path("M300 900 V360 Q800 150 1300 360 V900", "none", "#6a4a34", 40) + path("M380 340 V900 M1220 340 V900", "none", "#5a3e2c", 30)
    b += rect(0, 790, 1600, 110, "#3a2e2e")
    b += man(560, 830, 1.3, "#6a6470", "#8a8490", None, "#222", "#5a3a26", ((-50, -100), (84, -190)), 1, "calm", tilt=12, beard="#5a3a26")
    b += man(790, 850, 1.42, "#5a6070", "#8a8490", None, "#222", "#8a6a40", ((-60, -108), (58, -110)), 1, "calm", tilt=14)
    b += man(1020, 830, 1.28, "#706058", "#8a8490", None, "#222", "#9a9490", ((-80, -188), (50, -104)), 1, "calm", tilt=16, beard="#9a9490")
    b += path("M380 842 L486 690", "none", "#8a5a34", 14) + path("M436 668 Q500 672 536 724", "none", "#b4b0b8", 17)
    b += rect(1290, 640, 26, 44, "#2a2024") + glow(1303, 664, 120, .6, "#ffb860") + circ(1303, 664, 10, "#ffe0a0")
    return svg(b, "#1b1620", "#2a2026")


@scene
def s13_arion():
    b = glow(1150, 250, 420, .55, "#fff2b8") + circ(1150, 250, 78, "#fff0b0")
    b += "".join(ell(x, y, 190, 56, "#5a6488", .85) for x, y in ((80, 90), (260, 60), (420, 120)))
    b += rect(0, 500, 1600, 400, "#2f7096") + waves(505, 700, "#2f7096", "#3a82a8", "#f0f8fa", 22, 5)
    b += path("M-20 900 V180 L120 150 L230 260 L300 250 L370 420 L330 520 L420 640 L380 900 Z", "#5a4850") + path("M120 150 L230 260 L170 520 L60 500 Z", "#705a60")
    b += path("M200 900 Q600 640 1100 720 T1600 700 V900 Z", "#d8b888") + path("M520 790 Q800 720 1100 760", "none", "#f4f8f8", 16, .8)
    b += boat(1300, 700, 1.1, "#6a4830", 24) + path("M1390 650 l90 -130", "none", "#4a3428", 14) + path("M1180 746 q60 -26 130 0 t130 -4", "none", "#f4f8f8", 14, .9)
    b += ell(760, 800, 150, 50, "#8a7a70") + poet(750, 850, 1.3, "#e8e0d0", ((-70, -130), (90, -140)))
    b += path("M710 640 Q640 720 620 800 Q690 780 720 800 Z", "#c84a3a") + lyre(930, 812, 1.0)
    for x, y in ((560, 240), (640, 200), (860, 150)):
        b += path(f"M{x-34} {y} q18 -20 34 0 q18 -20 34 0", "none", "#fdfdf8", 7)
    return svg(b, "#6a86b4", "#f4cc98")


@scene
def s14_anchar():
    b = glow(330, 270, 380, .5, "#ffd070") + circ(330, 270, 110, "#f4a040")
    b += hills(600, "#c8783c", 3, 36) + hills(690, "#d89048", 8, 22) + rect(0, 730, 1600, 170, "#e0a458")
    r = R(4)
    for _ in range(46):
        x, y = r.uniform(0, 1600), r.uniform(700, 890)
        b += path(f"M{x:.0f} {y:.0f} l{r.uniform(20, 70):.0f} {r.uniform(-16, 16):.0f} l{r.uniform(10, 40):.0f} {r.uniform(0, 26):.0f}", "none", "#9a5a30", 4, .8)
    b += path("M1010 760 Q1040 560 990 430 Q970 340 1000 240 L1036 240 Q1040 360 1062 430 Q1110 580 1096 760 Z", "#241a20")
    b += path("M1010 760 Q930 780 860 800 M1090 760 Q1170 776 1250 806 M1000 420 Q880 330 760 340 M1040 380 Q1160 260 1300 290 M1010 300 Q940 180 840 170 M1030 260 Q1110 140 1200 130 M1018 250 Q1010 150 1030 80", "none", "#241a20", 22)
    for cx, cy in ((760, 350), (870, 320), (840, 180), (930, 200), (1030, 90), (1190, 136), (1100, 170), (1300, 296), (1190, 280), (1010, 210)):
        for _ in range(20):
            x, y = cx + r.uniform(-80, 80), cy + r.uniform(-30, 46)
            b += path(f"M{x:.0f} {y:.0f} q{r.uniform(-14, 4):.0f} 26 {r.uniform(-4, 4):.0f} {r.uniform(44, 70):.0f} q{r.uniform(8, 18):.0f} -30 {0} -{r.uniform(44, 60):.0f} Z", r.choice(["#3a4a30", "#4a5a34", "#2a3828"]))
    b += path("M1096 752 L1400 856 L1330 872 L1020 766 Z", "#8a5230", None, 0, .5)
    return svg(b, "#8a3a38", "#f0b060")


@scene
def s15_loved():
    b = glow(800, 440, 420, .4, "#ffd8a0") + clouds(17, "#9a6a80", 5, 60, 260, .6)
    b += forest(560, "#8a5a58", 12, 150) + rect(0, 560, 1600, 340, "#4a5a70") + waves(570, 760, "#4a5a70", "#566880", "#f0c8a0", 10, 6)
    for x, y, s, c, k in ((90, 660, 1.0, "#d8862e", 2), (250, 630, .8, "#c8602e", 6), (1360, 630, .85, "#e0a434", 3), (1520, 660, 1.1, "#c8602e", 8)):
        b += birch(x, y, s, c, k)
    b += bridge(700, -20, 1620, 3, "#6a5560") + rect(0, 694, 1600, 14, GRANITE_L)
    b += poet(520, 702, 1.25, "#26304e", ((-44, -105), (44, -105)), 1, "sad", hat=True)
    b += woman(1150, 702, 1.15, "#6a3a5a", "#e8dcc0", "#4a2a18", ((-24, -118), (30, -120)), 1, "#c8904a")
    b += path("M300 700 H1330 M300 640 H1330", "none", "#2a2430", 7, .0)
    r = R(9)
    for _ in range(90):
        x, y = r.uniform(0, 1600), r.uniform(120, 880)
        b += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="11" ry="6" fill="{r.choice(["#e0a434", "#c8602e", "#d8862e"])}" transform="rotate({r.uniform(0, 180):.0f} {x:.0f} {y:.0f})"/>'
    return svg(b, "#4a4468", "#e8a880")


@scene
def s16_georgia():
    b = stars(12, 120, 340) + moon(1250, 170, 48)
    b += mountains(640, "#3c4a74", "#cfd8f0", ((260, 250, 330), (700, 190, 380), (1180, 290, 340), (1520, 260, 260)))
    b += hills(620, "#2c3a5a", 6, 56) + hills(720, "#223048", 2, 44)
    b += "".join(ell(x, y, 260, 30, "#aab8dc", .3) for x, y in ((200, 600), (640, 640), (1180, 580), (1450, 660)))
    b += path("M780 620 Q860 660 800 700 Q700 750 860 800 Q1000 850 880 900 H1180 Q1240 840 1040 790 Q900 750 930 710 Q980 660 830 620 Z", "#7a98c8")
    b += path("M840 660 q-40 30 -20 50 M900 790 q60 20 70 50 M960 840 q20 20 0 40 M870 720 q10 20 40 30", "none", "#eef4ff", 6, .8)
    g = rect(-50, -90, 100, 90, "#4a4456") + path("M-62 -88 L0 -136 L62 -88 Z", "#2a2438") + rect(-18, -200, 36, 90, "#5a5468") + path("M-24 -200 L0 -240 L24 -200 Z", "#2a2438") + rect(-8, -60, 16, 26, "#ffd070")
    b += at(1290, 640, .95, g)
    b += path("M-20 900 V700 Q180 660 380 730 Q520 790 560 900 Z", "#141a2c")
    b += poet(300, 728, 1.15, "#1c2238", ((-50, -110), (64, -116)), hat=True) + path("M270 500 Q190 560 170 690 Q240 650 280 660 Z", "#232a44")
    b += path("M386 724 L420 530", "none", "#6a5a4a", 9)
    return svg(b, "#101734", "#57689a")


@scene
def s17_morning():
    b = rect(0, 0, 1600, 900, "#e8c48a") + "".join(rect(x, 0, 50, 900, "#e2b97a") for x in range(30, 1600, 130))
    b += rect(330, 40, 1200, 740, "#f4efe2", 8)
    view = rect(365, 75, 1130, 670, "#6ab0e8") + circ(1350, 180, 56, "#fff6c0") + glow(1350, 180, 200, .55, "#fff6c8")
    view += forest(440, "#7a94ac", 3, 110, 365, 1500) + rect(365, 440, 1130, 305, "#eef4fc") + path("M365 500 Q700 450 1000 500 T1495 480 V540 H365 Z", "#fbfdff")
    view += path("M365 560 Q760 520 1040 590 T1495 640 L1495 690 Q1100 640 900 600 T365 610 Z", "#9ac8ea") + path("M560 570 l90 6 M1150 624 l80 14", "none", "#f4fbff", 7)
    view += pine(470, 560, 1.35, "#2f6a4a", True) + pine(1420, 520, 1.0, "#2f6a4a", True) + birch(640, 520, .6, "#ffffff", 4)
    view += horse(900, 704, .9, "#8a5230", "#3a241a", flip=-1) + sleigh(1130, 716, .95, flip=-1) + path("M1002 636 L1056 664", "none", "#3a2a20", 6)
    r = R(2)
    view += "".join(circ(r.uniform(380, 1480), r.uniform(450, 730), r.choice([3, 4]), "#ffffff") for _ in range(80))
    b += f'<clipPath id="v"><rect x="365" y="75" width="1130" height="670"/></clipPath><g clip-path="url(#v)">{view}</g>'
    b += path("M930 75 V745 M365 290 H1495", "none", "#f4efe2", 14) + rect(290, 770, 1280, 44, "#c89a5a", 6)
    b += path("M330 40 Q440 300 340 700 L250 760 V30 Z", "#b8503e") + path("M1530 40 Q1430 300 1520 700 L1600 760 V30 Z", "#b8503e")
    b += woman(230, 920, 1.85, "#f2e8e0", "#c86a6a", "#7a4a26", ((-30, -120), (84, -150)))
    b += table(1330, 900, 300, 130) + path("M1300 766 q-6 -56 40 -56 t40 56 Z", "#e8ecf0") + path("M1380 726 q30 0 18 30", "none", "#e8ecf0", 9)
    return svg(b, "#e8c48a", "#e8c48a")


@scene
def s18_demons():
    b = clouds(51, "#5a6286", 10, 40, 380, .7) + glow(1240, 200, 260, .28, "#dfe8ff") + circ(1240, 200, 52, "#d8dcea", .75) + ell(1220, 226, 150, 30, "#5a6286", .85)
    r = R(8)
    for i in range(9):
        x, y = 140 + i * 165 + r.uniform(-30, 30), 210 + 110 * math.sin(i * 1.25) + r.uniform(-20, 20)
        s = r.uniform(.8, 1.3)
        g = path("M0 0 Q-46 -46 -8 -84 Q34 -110 62 -74 Q76 -48 52 -34 Q84 -6 150 -26 Q112 32 46 18 Q18 32 0 0 Z", "#cfd8f0", None, 0, .42)
        g += circ(6, -54, 7, "#fff6b0") + circ(36, -56, 7, "#fff6b0") + path("M6 -30 q14 12 30 -2", "none", "#3a4268", 5, .7)
        b += at(x, y, s, g, 1 if i % 2 else -1, r.uniform(-20, 20))
    for i in range(5):
        y = 180 + i * 95
        b += path(f"M-40 {y} Q300 {y-130} 640 {y} T1320 {y-20} T1700 {y-60}", "none", "#dfe6fa", 9, .28)
    b += hills(660, "#8a98bc", 4, 34) + snowground(690)
    b += horse(520, 820, 1.0, "#3a2824", flip=-1) + horse(590, 860, 1.1, "#5a3a2a", flip=-1) + sleigh(940, 858, 1.45, flip=-1)
    b += man(850, 806, .95, "#7a4a2e", "#d9b46a", "tall", "#3a2a22", "#8a5a30", ((-110, -120), (40, -250)), beard="#8a5a30")
    b += poet(1030, 772, .9, "#2c3458", ((-60, -160), (20, -120)), mood="wild", hat=True)
    b += "".join(ell(x, 888, 130, 30, "#f5f8fd", .9) for x in (380, 700, 1120)) + snow(19, 300, slant=26)
    return svg(b, "#10162e", "#48547e")


@scene
def s19_elegy():
    b = rect(0, 0, 1600, 900, "#4a3448") + rect(520, 60, 990, 660, "#3f2a22", 10)
    view = rect(555, 95, 920, 590, "#e8905a") + rect(555, 95, 920, 200, "#8a5a80") + rect(555, 290, 920, 90, "#d8706a")
    view += glow(1120, 430, 260, .7, "#ffe0a0") + circ(1120, 440, 72, "#ffd878") + rect(555, 440, 920, 245, "#4a4a78") + waves(448, 660, "#4a4a78", "#5c5688", "#ffc890", 20, 9)
    view += ship(880, 500, .32, sails="#f0d8c0") + "".join(path(f"M{1120-w} {y} h{2*w}", "none", "#ffd878", 7, .7) for y, w in ((462, 70), (488, 52), (518, 34), (552, 20)))
    b += f'<clipPath id="v"><rect x="555" y="95" width="920" height="590"/></clipPath><g clip-path="url(#v)">{view}</g>'
    b += path("M1015 95 V685 M555 270 H1475", "none", "#3f2a22", 13) + rect(500, 685, 1030, 34, "#8a664a", 6)
    b += path("M520 60 Q640 270 550 560 L480 600 V50 Z", "#7a3a4a") + path("M1510 60 Q1400 270 1490 560 L1570 600 V50 Z", "#7a3a4a")
    b += rect(0, 800, 1600, 100, "#32222c")
    b += poet(380, 960, 1.9, "#26304e", ((50, -118), (112, -130)), 1, "sad")
    b += rect(430, 726, 760, 28, "#7a5236", 6) + path("M460 754 V900 M1160 754 V900", "none", "#5a3a28", 32)
    b += path("M620 724 l180 -14 l20 14 Z", "#fbf7ec") + path("M820 724 l150 -8 l30 8 Z", "#efe8d6") + quill(720, 700, .95, 34) + inkwell(1010, 726, 1.2) + candle(1110, 726, 100)
    return svg(b, "#4a3448", "#4a3448")


@scene
def s20_cloud():
    b = glow(230, 170, 300, .55, "#fff6c0") + circ(230, 170, 70, "#fff2a8")
    g = "".join(ell(x, y, rx, ry, "#5a6484") for x, y, rx, ry in ((1140, 250, 190, 80), (1280, 210, 130, 80), (1390, 270, 130, 62), (1040, 290, 130, 52)))
    b += g + "".join(ell(x, y, rx, ry, "#8a94b4") for x, y, rx, ry in ((1110, 220, 130, 56), (1260, 182, 100, 56)))
    b += path("M880 250 H990 M800 296 H950 M900 340 H1000", "none", "#ffffff", 9, .75)
    b += hills(560, "#8ab8a0", 3, 40) + forest(580, "#4a7a5a", 7, 90, 0, 700) + hills(640, "#80b450", 9, 40) + rect(0, 660, 1600, 240, "#6aa040")
    b += path("M620 660 Q760 720 640 790 Q560 840 640 900 H900 Q760 830 850 790 Q960 720 760 660 Z", "#7ab8e0")
    b += oak(300, 760, 1.15, "#4f8a3a") + birch(1350, 750, 1.05, "#8cbc4a", 6) + house(1100, 640, .55) + grass(660, 3, "#3f7a2e", 220)
    r = R(5)
    for _ in range(70):
        x, y = r.uniform(0, 1600), r.uniform(720, 880)
        b += circ(x, y, 7, r.choice(["#f8e05a", "#fdfdf4", "#e86a7a"])) + circ(x, y, 3, "#d89030")
    for x, y in ((600, 200), (680, 150), (760, 220)):
        b += path(f"M{x-28} {y} q15 -18 28 0 q15 -18 28 0", "none", "#2a3448", 6)
    return svg(b, "#4a98e0", "#cfeaf8")


@scene
def s21_monument():
    b = stars(21, 90, 300) + glow(800, 300, 620, .4, "#ffd890")
    for a in range(-80, 81, 20):
        x1, y1 = 800 + 900 * math.sin(math.radians(a)), 330 - 900 * math.cos(math.radians(a))
        b += path(f"M800 330 L{x1-34:.0f} {y1:.0f} L{x1+34:.0f} {y1:.0f} Z", "#ffe6b0", None, 0, .13)
    b += skyline(690, 13, .35, ("#5a4a68", "#4c4062", "#665472"), 0, 1600, 60, 140) + admiralty(1400, 690, .6, "#a88868") + fortress(200, 690, .55, "#8a7086")
    # the column of the emperor, lower than the poet's monument
    b += rect(1110, 690 - 300, 46, 300, "#a8807a") + rect(1096, 372, 74, 20, "#c8a090") + path("M1133 372 v-44 M1116 342 h34", "none", GOLD, 9) + rect(1090, 672, 86, 20, "#c8a090")
    b += rect(0, 690, 1600, 210, "#3a3452")
    b += path("M640 760 L680 640 H920 L960 760 Z", "#8d7a78") + rect(690, 470, 220, 176, "#a89492") + rect(668, 452, 264, 26, "#c0aca8") + rect(620, 750, 360, 34, "#665559")
    b += lyre(800, 608, .72)
    b += glow(800, 300, 210, .6, "#fff4c8") + poet(800, 454, 1.0, "#c8963a", ((-60, -108), (84, -230))) + quill(890, 232, .5, 20)
    folk = [(150, "#4a5a7a", "#2a1a14"), (320, "#7a3a4a", "#888"), (480, "#3a6a5a", "#8a5a30"), (1100, "#6a4a7a", "#3a2418"), (1270, "#8a5a30", "#222"), (1440, "#3a5a6a", "#c89040")]
    for i, (x, c, h) in enumerate(folk):
        if i % 2:
            b += woman(x, 872, .9, c, "#e8dcc0", h, ((-30, -110), (60, -220) if x < 800 else (30, -110)), 1)
        else:
            b += man(x, 872, .95, c, "#d9b46a", "tall" if i == 4 else None, "#2a2030", h, ((-60, -104), (80, -210) if x < 800 else (60, -104)), 1 if x < 800 else -1)
    return svg(b, "#151a3c", "#b87068")


def cover(ru=False):
    b = stars(30, 0, 1) + "".join(circ(R(i).uniform(0, 3000), R(i + 500).uniform(0, 1500), R(i + 900).choice([3, 4, 6]), "#f4f0d8", .8) for i in range(170))
    b += glow(1500, 1900, 1150, .42, "#ffdca0") + moon(2440, 480, 110)
    b += rect(0, 2080, 3000, 920, "#1f4468") + at(0, 0, 1.875, waves(1120, 1600, "#20486c", "#2a5880", "#cfe0f0", 26, 4))
    b += path("M0 2620 Q900 2500 1600 2600 T3000 2560 V3000 H0 Z", "#2a1e28")
    # the desk: paper, inkwell, quill, candle
    b += rect(560, 2500, 1880, 80, "#7a5236", 16) + path("M660 2580 V3000 M2340 2580 V3000", "none", "#5a3a28", 90)
    b += path("M900 2496 L1520 2440 L1860 2496 Z", "#fbf7ec") + "".join(path(f"M{1140+i*30} {2478-i*11} q70 -16 140 0 t130 0", "none", "#5a5a78", 6) for i in range(3))
    b += inkwell(1980, 2500, 3.2) + quill(1990, 2330, 2.5, 24) + at(800, 2500, 3.4, candle(0, 0, 80))
    author = "АЛЕКСАНДР ПУШКИН" if ru else "ALEXANDER PUSHKIN"
    title = ["Избранные", "стихи"] if ru else ["Selected", "Poems"]
    sub = "1818 — 1836"
    b += f'<text x="1500" y="300" text-anchor="middle" font-family="Georgia, serif" font-size="104" letter-spacing="24" fill="#ffe08a">{author}</text><path d="M1180 390 H1820" stroke="#d9ab4a" stroke-width="8"/>'
    b += "".join(f'<text x="1500" y="{760+i*330}" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="300" fill="#fff8e8">{t}</text>' for i, t in enumerate(title))
    b += f'<text x="1500" y="1360" text-anchor="middle" font-family="Georgia, serif" font-style="italic" font-size="96" letter-spacing="14" fill="#f0d89a">{sub}</text>'
    return svg(b, "#111a3a", "#8a5a72", 3000, 3000)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, fn in SCENES.items():
        open(f"art/{name}.svg", "w", encoding="utf-8").write(fn())
    open("art/cover.svg", "w", encoding="utf-8").write(cover())
    open("art/cover_ru.svg", "w", encoding="utf-8").write(cover(True))
    print("wrote", len(SCENES), "pictures and 2 covers")

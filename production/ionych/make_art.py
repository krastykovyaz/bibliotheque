#!/usr/bin/env python3
"""The illustrations of Ionych: art/*.svg (1600x900) and the two covers (3000x3000). The town of S. from a spring evening to the autumn of the old
garden, the moonlit cemetery, and the doctor's troika. Startsev is lean with a short beard when young and very stout later; Turkin is dark with
side-whiskers; Ekaterina Ivanovna has her fair-brown hair up. Run in this folder."""
from art_base import *
from art_base import _ids

GREEN = ("#3f5a3c", "#4f6c44", "#345034")
AUTUMN = ("#a8552c", "#c27a30", "#8a3d28", "#b8913a")
COAT = "#2f3b4c"


def leaves(seed, x0, x1, y0, y1, n, cols=AUTUMN, k=1.0):
    r = R(seed)
    return "".join(g(path("M0 -9 L4 -3 L11 -5 L7 2 L10 8 L1 5 L-2 10 L-3 3 L-11 1 L-4 -2 Z", r.choice(cols)), r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(.6, 1.5) * k, e="") for _ in range(n))


def stars(seed, n=90, h=420, w=W):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, h), r.uniform(1, 2.6), "#f3ecd0", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(n))


def moon(x, y, r=46):
    return glow(x, y, r * 7, "#cfe0f0", .45) + circ(x, y, r, "#f1f0de") + circ(x - 12, y - 8, r * .2, "#d9dbcd") + circ(x + 14, y + 12, r * .14, "#d9dbcd")


def maple(x, y, s=1.0, seed=7, cols=AUTUMN):
    b = path("M-34 0 C-14 -60 -30 -150 -16 -250 L20 -248 C16 -160 18 -70 44 0 Z", "#3c2e26")
    b += path("M-6 -200 C-60 -270 -130 -280 -200 -300 M4 -220 C70 -290 140 -290 210 -330 M2 -240 C-10 -320 -40 -360 -50 -420", "none", "#3c2e26", 16)
    b += crown(0, -380, 300, 150, cols, seed, 150) + crown(-180, -310, 130, 80, cols, seed + 1, 45) + crown(200, -330, 140, 90, cols, seed + 2, 45)
    return g(b, x, y, s)


def bench(x, y, s=1.0, col="#6a4a30"):
    b = rect(-150, -86, 300, 18, col, 6) + rect(-146, -156, 292, 14, col, 6) + rect(-146, -126, 292, 14, col, 6)
    b += "".join(line(a, -156, a, 0, "#3a2a1c", 12) for a in (-134, 134)) + line(-120, -68, -124, 0, "#3a2a1c", 12) + line(120, -68, 124, 0, "#3a2a1c", 12)
    return g(b, x, y, s)


def lady_sit(x, y, s=1.0, flip=1, dress="#d9d3c4", hair="#7a4a28", old=False, col2=None):
    """A woman sitting, facing right; (x, y) on the floor under the seat."""
    b = path("M-34 -96 L44 -100 C70 -96 82 -50 92 0 L14 0 C16 -44 4 -66 -30 -68 Z", dress)
    b += path("M-24 -190 C-10 -206 16 -206 28 -188 L34 -92 L-32 -92 Z", col2 or dress)
    b += path("M-14 -234 C-40 -224 -40 -200 -30 -184", "none", hair, 16)
    b += circ(2, -224, 23, SKIN) + circ(24, -221, 4, SKIN) + circ(13, -228, 2.6, INK) + path("M12 -211 q6 3 11 -1", "none", "#a0503e", 3)
    b += path("M-22 -222 C-26 -258 26 -260 27 -236 C8 -236 -8 -230 -8 -208 Z", hair) + circ(-14, -244, 14, hair)
    if old:
        b += path("M6 -229 q8 -4 16 0", "none", "#6a5a50", 2) + circ(16, -228, 7, "none", 'stroke="#8a7a50" stroke-width="2"')
    b += path("M0 -180 L14 -134 L58 -126", "none", INK, 21, op(.25)) + path("M0 -180 L14 -134 L58 -126", "none", col2 or dress, 17) + circ(60, -126, 10, SKIN)
    return g(b, x, y, s, flip)


def coach(x, y, s=1.0, col="#2b2a30"):
    b = poly([(-130, -96), (96, -96), (70, -40), (-106, -40)], col) + path("M-130 -96 C-150 -200 -60 -224 -10 -212 L-4 -96 Z", "#1d1c22")
    for a, rr in ((-80, 48), (72, 36)):
        b += circ(a, -rr, rr, "none", 'stroke="#14120f" stroke-width="10"') + "".join(line(a, -rr, a + rr * math.cos(k), -rr + rr * math.sin(k), "#2e2118", 4) for k in (0, .8, 1.6, 2.4, 3.14, 3.9, 4.7, 5.5))
    return g(b, x, y, s)


def driver(x, y, s=1.0, fat=False, flip=1, arms=True):
    w = 46 if fat else 30
    b = path(f"M{-w} -110 C{-w} -140 {w-8} -140 {w-6} -110 L{w} 0 L{-w-6} 0 Z", "#24303e") + poly([(-8, -122), (18, -120), (10, -56), (-4, -56)], "#6a2f3a")
    b += head("fat" if fat else "peasant", 0, -152, "cap")
    if arms:
        b += path("M0 -94 L96 -82", "none", "#24303e", 24) + circ(100, -82, 12, SKIN)
    return g(b, x, y, s, flip)


def gate_house(x, y, s=1.0, lit=True):
    """The Turkins' stone house, two storeys, its windows alight."""
    b = rect(-330, -330, 660, 330, "#c9b795") + poly([(-356, -328), (-270, -412), (270, -412), (356, -328)], "#7d4436") + rect(-340, -180, 680, 12, "#e6dabd")
    for row in (-294, -138):
        for k in range(5):
            wx = -264 + k * 132
            if row == -138 and k == 2:
                b += rect(wx - 34, -148, 68, 148, "#4a2e1e", 30) + circ(wx + 18, -74, 5, GOLD)
                continue
            b += rect(wx - 30, row, 60, 92, "#ffd285" if lit else "#3d4750", 4) + line(wx, row, wx, row + 92, "#8a6a4a", 4) + line(wx - 30, row + 34, wx + 30, row + 34, "#8a6a4a", 4)
            b += rect(wx - 38, row + 92, 76, 9, "#e6dabd")
    return g(b, x, y, s)


def room(wall="#5b3a40", stripe="#6a454a", fl=640):
    b = rect(0, 0, W, H, wall) + "".join(rect(x, 0, 44, fl, stripe) for x in range(30, W, 128)) + rect(0, fl - 90, W, 90, "#38242a") + rect(0, fl - 96, W, 10, GOLD, e=op(.6))
    return b + floor(fl) + carpet(800, 790, 660, 120)


def piano(x, y, s=1.0):
    b = path("M0 -190 L250 -190 C300 -186 320 -150 300 -120 L250 -96 L0 -96 Z", "#1a1416") + path("M20 -190 L250 -330 L270 -316 L70 -190 Z", "#241b1e") + line(190, -296, 214, -190, "#8a6a2e", 4)
    b += rect(-60, -130, 70, 22, "#efe8da") + "".join(rect(-58 + k * 11, -130, 5, 12, INK) for k in range(6)) + rect(-62, -110, 76, 14, "#1a1416")
    b += "".join(line(a, -96, a, 0, "#1a1416", 18) for a in (20, 160, 270)) + poly([(-34, -188), (-2, -192), (6, -136), (-26, -134)], "#efe8da")
    return g(b, x, y, s)


# ---------------------------------------------------------------- pictures
def the_house():
    b = vgrad(0, 0, W, H, "#4a5a86", "#c98d80", "#f1c48c") + clouds(11, 10, 40, 280, cols=("#e8b7a0", "#b7889a", "#f3d0b0"))
    b += hill(640, "#66704f", 12) + gate_house(720, 720, 1.05)
    b += poplar(280, 730, 1.35, 3) + willow(1240, 730, 1.6, 4) + crown(1420, 610, 150, 110, GREEN, 13, 70) + rect(1412, 640, 16, 100, "#3a2e22")
    b += rect(0, 718, W, 182, "#8d7a5c") + rect(0, 718, W, 16, "#b5a47f") + "".join(rect(x, 650, 8, 70, "#4a3a2a") for x in range(1150, 1600, 34)) + rect(1145, 664, 460, 9, "#4a3a2a")
    b += man(430, 850, 1.05, 1, "doctor", COAT, walk=True, hat="hat", long=True)
    return b


def reading():
    b = room() + window(640, 90, 320, 380, vgrad(640, 90, 320, 380, "#2c3b62", "#c4846c") + crown(720, 430, 90, 60, GREEN, 21, 30), curtain="#8a3a3a")
    b += portrait(200, 140, 140, 180, "lady", 2) + portrait(1270, 130, 150, 200, "general", 3) + table(800, 770, 1.1) + lamp(800, 620, 1.0)
    b += armchair(470, 790, 1.15, 1, "#6a5030") + lady_sit(486, 790, 1.2, 1, "#4a5a6a", "#8a7a6a", True) + poly([(548, 624), (624, 604), (632, 634), (556, 656)], "#efe6d2")
    b += armchair(1190, 800, 1.15, -1, "#5a4a2c") + seated(1176, 800, 1.2, -1, "doctor", COAT, "#2d2b30", eyes="closed", slippers="#1d1a1c")
    b += man(1420, 800, 1.1, -1, "turkin", "#3a2f34", arm="down", shirt="#efe6d2", long=True)
    return b


def music():
    b = room("#43506a", "#4d5b76") + portrait(250, 130, 150, 200, "general", 5) + portrait(470, 170, 120, 160, "lady", 6) + lamp(1420, 560, 1.0) + table(1420, 720, .9, w=180)
    b += piano(780, 800, 1.3) + rect(610, 700, 90, 16, "#3a2414", 6) + line(625, 712, 620, 800, "#3a2414", 10) + line(685, 712, 690, 800, "#3a2414", 10)
    b += lady_sit(652, 802, 1.3, 1, "#e8e0d0", "#7a4a28")
    b += armchair(300, 800, 1.15, 1, "#7a3a34") + seated(318, 800, 1.2, 1, "doctor", COAT, "#2d2b30", slippers="#1d1a1c")
    r = R(31)
    b += "".join(text(r.uniform(560, 1100), r.uniform(120, 420), r.choice("♩♪♫♬"), r.uniform(40, 90), "#f0dca0", op(f"{r.uniform(.35, .85):.2f}")) for _ in range(34))
    return b


def autumn_bench():
    b = vgrad(0, 0, W, H, "#596078", "#b98d7c", "#d9b084") + hill(600, "#5d5540", 41) + gate_house(1280, 620, .55)
    b += poplar(130, 700, 1.2, 8, ("#8a6a2c", "#a07c30", "#75562a")) + rect(0, 660, W, 240, "#6d5638") + path("M700 660 L900 660 L1200 900 L380 900 Z", "#8f7650")
    b += maple(560, 790, 1.18, 42) + bench(640, 810, 1.15) + lady_sit(580, 812, 1.15, 1, "#c9b9a0") + seated(742, 812, 1.12, -1, "doctor", COAT, "#2d2b30", "up", slippers="#1d1a1c")
    b += leaves(43, 0, W, 700, 895, 420) + leaves(44, 100, 1500, 150, 640, 40)
    return b


def cemetery():
    b = vgrad(0, 0, W, H, "#0d1430", "#24365a", "#4a6078") + stars(51) + moon(1180, 170)
    b += hill(560, "#16222e", 52, 14) + "".join(poplar(x, 640, s, k, ("#101c22", "#17262a", "#0c161c")) for k, (x, s) in enumerate(((90, 1.4), (250, 1.1), (1330, 1.2), (1500, 1.45), (440, .8), (1170, .8))))
    b += rect(0, 620, W, 280, "#283440") + path("M740 620 L860 620 L1120 900 L480 900 Z", "#8d8a6a")

    def cross(x, y, s):
        return g(ell(30, 2, 60, 9, "#0e141c", op(.6)) + rect(-9, -130, 18, 130, "#dfe4e2") + rect(-42, -104, 84, 17, "#dfe4e2") + rect(-26, -10, 52, 14, "#b9c0c0"), x, y, s)

    def slab(x, y, s):
        return g(ell(30, 2, 66, 9, "#0e141c", op(.6)) + path("M-38 0 L-38 -84 C-38 -128 38 -128 38 -84 L38 0 Z", "#c3cac9") + line(-20, -72, 20, -72, "#8b9496", 5) + line(-20, -54, 20, -54, "#8b9496", 5), x, y, s)

    b += "".join(cross(x, y, s) for x, y, s in ((650, 660, .5), (940, 665, .55), (540, 720, .75), (340, 800, 1.05), (170, 700, .65), (1450, 810, 1.0)))
    b += "".join(slab(x, y, s) for x, y, s in ((980, 700, .62), (560, 655, .42), (260, 880, 1.2), (1520, 690, .6)))
    # the Demetti monument: a little chapel with an angel and a lamp
    m = rect(-100, -230, 200, 230, "#cdd2cf") + poly([(-124, -226), (0, -310), (124, -226)], "#b4bbbb") + path("M-44 0 L-44 -130 C-44 -190 44 -190 44 -130 L44 0 Z", "#1c2630")
    m += glow(0, -110, 120, "#ffc470", .8) + circ(0, -112, 11, "#ffd98a") + line(0, -170, 0, -122, "#7a6a3a", 3)
    m += path("M0 -402 C-70 -420 -86 -360 -58 -316 C-44 -346 -22 -350 -8 -348 Z M0 -402 C70 -420 86 -360 58 -316 C44 -346 22 -350 8 -348 Z", "#d9dedb")
    m += path("M-20 -370 C-6 -388 10 -388 20 -370 L30 -306 L-30 -306 Z", "#e6e9e5") + circ(0, -398, 17, "#e6e9e5")
    b += g(m, 1200, 790, .95)
    b += man(790, 815, 1.05, 1, "doctor", "#1b2230", "#161a24", hat="hat", arm="down")
    return b


def carriage_night():
    b = vgrad(0, 0, W, H, "#0b1020", "#1d2438", "#2c2c38") + clouds(61, 14, 0, 300, cols=("#1c2234", "#2a3044"))
    b += rect(980, 250, 560, 450, "#3a3442") + poly([(950, 252), (1260, 130), (1570, 252)], "#2a2430") + "".join(rect(x, 330, 80, 130, "#ffd285") + line(x + 40, 330, x + 40, 460, "#8a6a4a", 5) for x in (1040, 1170, 1320, 1430))
    b += rect(1215, 520, 100, 180, "#ffdc9a", 46) + glow(1265, 620, 340, "#ffc470", .5) + rect(0, 690, W, 210, "#1b1b24")
    b += "".join(ell(x, y, 90, 8, "#c99a5a", op(.3)) for x, y in ((1230, 740), (1330, 800), (1180, 860)))
    b += coach(440, 780, 1.55) + driver(570, 632, 1.0) + horse(900, 790, 1.05, col="#241a18", droop=False) + line(660, 560, 1010, 540, "#14100e", 4)
    b += g(seated(0, 0, 1.0, 1, "doctor", "#1b1a20", "#1b1a20", "up", slippers="#14120f"), 330, 718, .95)
    b += lady_sit(440, 716, .95, -1, "#e8e0d8", "#7a4a28")
    return b + rain(62, 420, col="#aab8d0")


def refusal():
    b = room("#4a2f3c", "#56384a") + portrait(240, 140, 140, 180, "lady", 4) + lamp(1260, 600, 1.1) + table(1260, 750, 1.0, w=200)
    b += rect(560, 130, 230, 510, "#2a1c20") + rect(580, 150, 190, 490, "#ffd285", e=op(.45))
    b += man(690, 830, 1.35, 1, "doctor", "#14141a", "#14141a", arm="out", shirt="#f3efe6")
    b += woman(1010, 830, 1.42, -1, "#d9dce4", None, None, "#7a4a28", "down")
    return b


def troika():
    b = vgrad(0, 0, W, H, "#6d8fb4", "#c9d4d6", "#eadfc4") + clouds(71, 12, 40, 260, cols=("#f2ede0", "#dbe0e0"))
    b += hill(560, "#8a9a78", 72) + "".join(house(x, 590, s, w, rf, c, False, 3) for x, s, w, rf, c in ((170, .8, "#c9b48c", "#8d4a3a", False), (480, .9, "#b9a0a0", "#5a6a4a", True), (1430, .85, "#c2b59a", "#7a4a3a", False)))
    b += fir(760, 590, .9) + poplar(1180, 600, .8, 9) + rect(0, 600, W, 300, "#a48c66") + rect(0, 600, W, 14, "#bfa982")
    for dx, dy, col, s in ((110, -34, "#3a2a20", .9), (40, -12, "#6a4228", .95), (-20, 14, "#2c201a", 1.0)):
        b += horse(1100 + dx, 800 + dy, s, 1, col, droop=False) + path(f"M{1180+dx} {570+dy} C{1210+dx} {520+dy} {1270+dx} {540+dy} {1270+dx} {590+dy}", "none", "#5a2a20", 8) + circ(1244 + dx, 600 + dy, 12, GOLD)
    b += coach(520, 800, 1.6) + seated(440, 728, 1.15, 1, "stout", "#2a2a36", "#24242c", "down", slippers="#14120f", hat="hat") + driver(670, 642, 1.1, True)
    b += line(780, 552, 1140, 560, "#2a1c14", 4)
    r = R(73)
    b += "".join(ell(r.uniform(0, 420), r.uniform(720, 850), r.uniform(30, 90), r.uniform(16, 40), "#d9caa6", op(f"{r.uniform(.2, .6):.2f}")) for _ in range(40))
    return b


def banknotes():
    b = room("#3b3430", "#463e38", 600) + lamp(1080, 560, 1.2) + rect(180, 600, 1240, 60, "#7a5434", 8) + rect(220, 660, 40, 240, "#5a3c24") + rect(1340, 660, 40, 240, "#5a3c24")
    r = R(81)
    for _ in range(46):
        x, y = r.gauss(780, 190), r.uniform(520, 590)
        c = r.choice(("#d9c46a", "#8fae72", "#c9b45a", "#7f9e68"))
        b += f'<g transform="translate({x:.0f} {y:.0f}) rotate({r.uniform(-20, 20):.0f})">' + rect(-58, -26, 116, 52, c, 4) + rect(-48, -18, 96, 36, "none", 3, 'stroke="#5a5030" stroke-width="3"') + circ(0, 0, 11, "#5a5030", op(.55)) + "</g>"
    b += "".join(rect(1190, 588 - k * 11, 110, 12, "#d8cfb4", 3) for k in range(4))
    b += g(seated(0, 0, 1.0, 1, "stout", "#2f3440", "#2d2b30", "up", slippers="#1d1a1c"), 360, 850, 1.7)
    return b + rect(520, 640, 900, 24, "#8a6038", 6)


def again_bench():
    b = vgrad(0, 0, W, H, "#10172e", "#2c3454", "#544a5c") + stars(91, 60, 300) + moon(260, 150, 34) + gate_house(1270, 660, .72) + glow(1270, 500, 380, "#ffc470", .3)
    b += hill(660, "#1d2320", 92, 10) + rect(0, 680, W, 220, "#2a2622") + maple(520, 800, 1.2, 93, ("#3a3428", "#4a3c2c", "#2e2a22"))
    b += bench(640, 830, 1.2) + lady_sit(570, 832, 1.2, 1, "#8f8a94", "#6a4028") + seated(752, 832, 1.22, 1, "stout", "#1c1e28", "#1c1e28", slippers="#100e10")
    return b + leaves(94, 0, W, 760, 895, 200, ("#5a3a28", "#6a5030", "#3e2c22"))


def ionych():
    b = room("#6d6450", "#776e58") + window(160, 110, 300, 360, vgrad(160, 110, 300, 360, "#8fa6b8", "#d8d0b8") + poplar(300, 470, .7, 3), curtain="#4a5a4a")
    b += portrait(1360, 150, 130, 170, "general", 7) + rect(1060, 170, 190, 470, "#4a3022") + rect(1076, 186, 158, 454, "#5e3e2a") + circ(1096, 420, 9, GOLD)
    b += man(640, 850, 1.9, 1, "stout", "#2a2b34", "#24232a", arm="front", shirt="#efe6d2")
    b += line(806, 560, 1070, 500, "#3a2414", 13) + circ(806, 560, 11, GOLD)
    b += woman(1300, 830, 1.0, -1, "#7a5a66", "#ece6d8", "#c9b06a", arm="down") + man(1420, 830, .62, -1, "boy", "#5a6a7a")
    return b


def club():
    b = room("#2f3b34", "#37453c") + portrait(230, 140, 150, 200, "general", 9) + lamp(520, 640, .9) + table(560, 800, 1.0, w=190)
    b += armchair(890, 810, 1.45, -1, "#4a2a22") + g(seated(0, 0, 1.0, -1, "stout", "#22232c", "#22232c", "down", slippers="#14120f"), 880, 810, 1.55)
    b += rect(470, 640, 380, 44, "#efe8da", 8) + rect(500, 684, 22, 170, "#5a3c24") + rect(800, 684, 22, 170, "#5a3c24")
    b += ell(640, 640, 84, 18, "#d8d4c8") + ell(640, 632, 46, 16, "#8a5a34") + glass(560, 642, 1.5) + rect(742, 556, 30, 86, "#4a1c24", 8) + rect(750, 528, 14, 32, "#4a1c24")
    b += man(1240, 840, 1.25, -1, "peasant", "#1c1c22", "#1c1c22", arm="front", shirt="#f3efe6")
    return b


def station():
    b = vgrad(0, 0, W, H, "#7a7f8c", "#b9aa9a", "#d9c29c") + clouds(101, 16, 0, 300, cols=("#a9a6a4", "#c8c0b4")) + hill(560, "#8a7a54", 102)
    b += rect(0, 620, W, 280, "#6a5a48")
    for k in range(3):
        x = 640 + k * 330
        b += rect(x, 300, 310, 300, "#3f5a48", 14) + rect(x - 6, 282, 322, 30, "#2c3a32", 12) + "".join(rect(x + 26 + j * 96, 340, 66, 96, "#d9d2bf", 6) for j in range(3))
        b += circ(x + 60, 618, 34, "#1d1a1c") + circ(x + 250, 618, 34, "#1d1a1c")
    for wx, hair, face in ((795, "#8d8a84", 1), (1121, "#7a4a28", 1)):     # mother and daughter at the carriage windows
        b += path(f"M{wx-30} 436 C{wx-26} 392 {wx+26} 392 {wx+30} 436 Z", "#4a4a5a" if hair == "#8d8a84" else "#8a8a92")
        b += circ(wx, 374, 21, SKIN) + circ(wx - 20, 377, 4, SKIN) + circ(wx - 10, 369, 2.6, INK) + path(f"M{wx+20} 374 C{wx+24} 340 {wx-24} 338 {wx-22} 364 C{wx-4} 364 {wx+10} 370 {wx+8} 390 Z", hair) + circ(wx + 16, 354, 12, hair)
    b += rect(0, 660, W, 240, "#9a8a70") + rect(0, 660, W, 18, "#c2b291")
    b += man(380, 860, 1.55, 1, "turkin", "#4a3a34", arm="up", shirt="#efe6d2")
    b += path("M494 530 C530 500 560 530 590 512 L580 572 C552 588 528 566 500 578 Z", "#f6f2e6")
    return b + leaves(103, 0, W, 690, 890, 90)


PICTURES = {"01_house": the_house, "02_reading": reading, "03_music": music, "04_garden": autumn_bench, "05_cemetery": cemetery,
            "06_carriage": carriage_night, "07_refusal": refusal, "08_troika": troika, "09_notes": banknotes, "10_bench": again_bench,
            "11_ionych": ionych, "12_club": club, "13_station": station}


def cover(title, author, sub, size):
    """3000x3000: a great moon, the old maple and the bench of the garden, and the lit house behind."""
    b = vgrad(0, 0, 3000, 3000, "#131a38", "#35406a", "#9a6a6a", "#d99a6a") + stars(111, 200, 1400, 3000) + glow(2420, 1500, 700, "#f3e6c0", .45) + circ(2420, 1500, 150, "#f6efd6")
    b += hill(2420, "#2c2a30", 112, 30, 3000, 3000) + gate_house(2080, 2520, 1.45) + glow(2080, 2200, 700, "#ffc470", .28)
    b += poplar(2740, 2540, 2.4, 5, ("#1c2028", "#242a30")) + hill(2540, "#221a18", 113, 20, 3000, 3000)
    b += maple(860, 2720, 2.55, 114) + bench(1330, 2760, 2.3, "#8a5c36") + leaves(115, 0, 3000, 2600, 2990, 420, AUTUMN, 2.2) + leaves(116, 100, 2900, 1300, 2500, 45, AUTUMN, 2.2)
    b += path("M1180 2572 l120 -10 l8 46 l-118 12 Z", "#8fb0cc") + path("M1180 2572 l64 34 l56 -44", "none", "#dbe8f0", 5)     # the note in a light blue envelope
    txt = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    txt += f'<text x="1500" y="300" font-size="100" letter-spacing="30" fill="#e3c27a">{author}</text>'
    txt += f'<text x="1500" y="720" font-size="{size}" font-weight="700" fill="{CREAM}">{title}</text>'
    txt += rect(1270, 830, 460, 7, GOLD) + rect(1370, 862, 260, 3, GOLD) + f'<text x="1500" y="1000" font-size="88" letter-spacing="18" fill="{CREAM}" opacity=".85">{sub}</text></g>'
    return svg(b + txt, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    for fn, a in (("cover", ("Ionych", "ANTON CHEKHOV", "A STORY · 1898", 420)), ("cover_ru", ("Ионыч", "АНТОН ЧЕХОВ", "РАССКАЗ · 1898", 440))):
        _ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")

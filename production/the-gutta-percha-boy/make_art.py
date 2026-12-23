#!/usr/bin/env python3
"""The illustrations of The Gutta-Percha Boy: art/*.svg (1600x900) and the two covers (3000x3000). Gentle pictures: the circus in the snow,
the river, the stable, the puppy, the nursery, the ring seen from the seats, the night lamp. Neither the fall nor the hurt child is shown,
and no beating or cruel exercise. Run in this folder."""
from art_base import *
from art_base import _ids

HEAD["clown"], BUILD["clown"] = 27, dict(sh=34, hip=30, leg=106, torso=104, belly=6)
HEAD["kid"], BUILD["kid"] = 27, dict(sh=24, hip=21, leg=70, torso=72, belly=4)


def snow(seed, n=420, w=W, h=H, k=1.0, o=(.35, .95)):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, h), r.uniform(1.5, 5) * k, "#f4f6fa", op(f"{r.uniform(*o):.2f}")) for _ in range(n))


def butterfly(x, y, s=1.0, c1="#e8b83a", c2="#c0392b"):
    b = ""
    for d in (-1, 1):
        b += path(f"M0 0 C{d*14} -30 {d*40} -28 {d*30} -4 C{d*40} 4 {d*30} 28 {d*12} 20 C{d*6} 14 {d*2} 8 0 0 Z", c1)
        b += circ(d * 22, -10, 6, c2) + circ(d * 16, 11, 4, "#3a5a9a")
    return g(b + line(0, -10, 0, 18, "#2a1f1a", 5), x, y, s)


def kid(x, y, s=1.0, flip=1, coat="#d9a58e", legs="#d9a58e", boots="#8a6a52", arm="down", hair="#dcb869", ribbon=True, cap=None, long=False):
    top = -(BUILD["kid"]["leg"] + BUILD["kid"]["torso"])
    hx, hy, r = 5, top - 23, 27
    b = man(0, 0, 1, 1, "kid", coat, legs, boots, arm, long=long)
    b += path(f"M{hx-r-3} {hy+10} C{hx-r-8} {hy-r-14} {hx+r+6} {hy-r-12} {hx+r*.9} {hy-r*.35} C{hx+6} {hy-r*.6} {hx-10} {hy-r*.2} {hx-13} {hy+r*.6} Z", hair)
    b += "".join(circ(hx + dx, hy + dy, 7, hair) for dx, dy in ((-24, 10), (-27, -4), (-18, -20), (-2, -26), (15, -22)))
    if ribbon:
        b += path(f"M{hx-27} {hy-9} Q{hx} {hy-24} {hx+26} {hy-12}", "none", "#5a86c8", 6)
    if cap:
        b += path(f"M{hx-r-2} {hy-8} C{hx-r} {hy-r-24} {hx+r} {hy-r-24} {hx+r+4} {hy-10} Z", cap)
    return g(b, x, y, s, flip)


def clown(x, y, s=1.0, flip=1, arm="down", back=False):
    top = -(BUILD["clown"]["leg"] + BUILD["clown"]["torso"])
    hx, hy = 5, top - 23
    b = man(0, 0, 1, 1, "clown", "#e9e1cd", "#e9e1cd", "#7a2e2a", arm, long=False)
    b += "".join(path(f"M{a} {top+18} L{a*1.1:.0f} {-BUILD['clown']['leg']+2}", "none", "#4a6aa0", 7, op(.8)) for a in (-22, -6, 12, 26))
    b += butterfly(2, top + 52, 1.0)
    b += path(f"M{hx-25} {hy-6} C{hx-34} {hy+2} {hx-30} {hy+20} {hx-18} {hy+18}", "none", "#c4622a", 11)
    if back:
        b += circ(hx, hy, 27, "#e2b49a") + path(f"M{hx-26} {hy+4} C{hx-20} {hy+34} {hx+20} {hy+34} {hx+26} {hy+4}", "none", "#c4622a", 11)
    else:
        b += circ(hx, hy, 26, "#f4efe6") + circ(hx + 25, hy + 3, 6, "#c0392b") + circ(hx + 13, hy - 5, 2.8, INK) + circ(hx + 8, hy + 9, 6, "#d7452f", op(.85))
        b += line(hx + 13, hy - 26, hx + 13, hy - 13, INK, 3) + path(f"M{hx+8} {hy+17} q9 2 16 -2", "none", "#a0322a", 3)
    return g(b, x, y, s, flip)


def performer(x, y, s=1.0, flip=1, arm="up"):
    """Petya in his circus costume: a rose tunic and tights with spangles."""
    b = kid(0, 0, 1, 1, "#b8456a", "#d98a9a", "#8a2c3a", arm)
    r = R(17)
    b += "".join(circ(r.uniform(-16, 18), r.uniform(-132, -48), 3, "#ffe08a") for _ in range(16))
    return g(b, x, y, s, flip)


def puppy(x, y, s=1.0):
    b = ell(0, 0, 30, 22, "#a8743e") + circ(22, -20, 19, "#b98448") + ell(10, -26, 8, 15, "#6a4426", 'transform="rotate(30 10 -26)"') + ell(36, -15, 10, 8, "#e8cfa6")
    b += circ(27, -24, 2.6, INK) + circ(44, -18, 4, "#d98a80") + path("M-26 -4 q-18 -6 -14 -22", "none", "#a8743e", 8) + ell(-6, 18, 9, 6, "#e8cfa6") + ell(16, 18, 9, 6, "#e8cfa6")
    return g(b, x, y, s)


def pony(x, y, s=1.0, flip=1, col="#8a5a34"):
    b = horse(0, 0, 1, 1, col, droop=False) + path("M66 -176 C78 -212 100 -238 124 -246", "none", "#e8d6ae", 14) + circ(146, -236, 4, INK)
    return g(b, x, y, s, flip)


def circus(x, y, s=1.0):
    """The wooden circus: a round drum with a tent roof and a flag, lit windows and a door."""
    b = rect(-460, -260, 920, 260, "#8a4a3c") + "".join(rect(a, -260, 8, 260, "#6e382e") for a in range(-440, 461, 74))
    b += path("M-500 -256 C-300 -330 -120 -380 0 -500 C120 -380 300 -330 500 -256 Z", "#59606e") + path("M-500 -256 C-300 -330 -120 -380 0 -500 C120 -380 300 -330 500 -256", "none", "#e6ebf2", 14)
    b += line(0, -500, 0, -590, "#3a2e22", 7) + path("M2 -590 L90 -566 L2 -542 Z", "#c0392b")
    b += rect(-480, -262, 960, 18, "#e8ddc2") + path("M-80 0 L-80 -110 C-80 -190 80 -190 80 -110 L80 0 Z", "#3a2418") + path("M-62 0 L-62 -110 C-62 -170 62 -170 62 -110 L62 0 Z", "#ffd285")
    b += "".join(rect(a, -190, 56, 92, "#ffd285", 26) + line(a + 28, -190, a + 28, -98, "#6e382e", 5) for a in (-390, -270, -170, 114, 214, 334))
    return g(b, x, y, s)


def snowy_square():
    b = vgrad(0, 0, W, H, "#46506a", "#7d879c", "#b9bfcb") + glow(800, 620, 520, "#ffca7a", .45) + circus(800, 700, 1.0)
    b += rect(0, 694, W, 206, "#dfe4ec") + path("M700 700 L900 700 L1120 900 L480 900 Z", "#c9d0dc")
    for x, sc, fl in ((300, .62, 1), (1310, .7, -1)):
        b += g(horse(0, 0, .62, 1, "#4a3528", droop=False) + cart(-170, 0, 1.0), x, 840, sc * 1.4, fl)
    r = R(4)
    for x in (130, 560, 640, 990, 1060, 1180, 1500):
        b += man(x, 800 + r.uniform(-10, 60), r.uniform(.42, .52), r.choice((1, -1)), r.choice(("burkin", "peasant", "nikolai")), r.choice(("#3b3f4e", "#4f3b38", "#2f3a34")), hat="cap", walk=True)
    return b + snow(5, 700) + snow(6, 90, k=1.9, o=(.5, .9))


def dressing_room():
    b = rect(0, 0, W, H, "#6e553e") + "".join(rect(x, 0, 6, 690, "#5c4632") for x in range(40, 1600, 120)) + floor(700, "#4a3424", "#2c1e14")
    b += glow(800, 260, 620, "#ffca7a", .5) + rect(700, 150, 180, 220, "#8a6438", 8) + rect(716, 166, 148, 188, "#b9c8cc") + path("M730 340 L850 180", "none", "#e8f0f0", 9, op(.6))
    b += line(1040, 150, 1180, 150, "#3a2414", 9) + path("M1076 160 L1150 160 L1140 300 L1158 470 L1128 470 L1112 330 L1094 470 L1064 470 L1084 300 Z", "#d9a58e") + butterfly(1112, 225, .8)
    b += line(1270, 190, 1300, 230, "#3a2414", 10) + path("M1262 232 L1300 130 L1346 232 Z", "#8d8a84") + path("M1300 160 C1330 90 1380 80 1390 60", "none", "#2f7a6a", 8) + circ(1388, 62, 13, "#3a5a9a")
    b += rect(520, 690, 180, 26, "#6a4628", 6) + line(540, 716, 532, 820, "#4a2e1c", 14) + line(680, 716, 688, 820, "#4a2e1c", 14)
    b += seated(590, 830, 1.3, 1, "fat", "#d9d2c2", "#4a4452", "down", slippers="#2a2024")
    b += rect(832, 728, 120, 22, "#6a4628", 6) + line(846, 750, 840, 830, "#4a2e1c", 12) + line(938, 750, 944, 830, "#4a2e1c", 12)
    b += kid(892, 838, 1.15, -1, "#eef0f2", "#5a6a8a")
    b += rect(1080, 640, 320, 26, "#8a6438", 6) + rect(1100, 666, 22, 170, "#5a3a22") + rect(1360, 666, 22, 170, "#5a3a22")
    b += rect(1150, 586, 46, 56, "#c98a3c", 6) + ell(1173, 586, 25, 9, "#f4ead2") + path("M1196 596 q26 8 0 34", "none", "#c9d0d4", 7)
    b += rect(52, 90, 250, 700, "#3a2a1e") + clown(190, 846, 1.35, 1)
    return b


def river():
    b = vgrad(0, 0, W, H, "#6a78a8", "#e8a98a", "#ffd9a0") + glow(1100, 430, 520, "#ffe0a0", .8) + circ(1100, 440, 60, "#fff0c4")
    b += hill(470, "#6d7a5a", 31) + house(300, 500, .9, "#b9ab8e", "#8d4a3a", lit=True) + rect(1330, 380, 40, 110, "#8a4a3c") + house(1430, 505, .8, "#a89a80", "#5f5550", win=4)
    b += vgrad(0, 490, W, 410, "#d9a890", "#8a90a8", "#4a5a74")
    r = R(32)
    b += "".join(line(x, y, x + r.uniform(30, 120), y, "#f6d8b0", 3, op(f"{r.uniform(.25, .7):.2f}")) for x, y in ((r.uniform(0, 1550), r.uniform(505, 700)) for _ in range(110)))
    b += willow(100, 640, 1.7, 33) + willow(1500, 640, 1.5, 34)
    b += poly([(330, 760), (1230, 760), (1330, 850), (240, 850)], "#8a6a46") + "".join(line(x, 760, x - (800 - x) * .11, 850, "#6a4e32", 4) for x in range(380, 1230, 90)) + rect(240, 850, 1090, 24, "#5a4230")
    b += rect(470, 730, 330, 22, "#5a3a22", 6) + rect(490, 750, 16, 60, "#4a2e1c") + rect(770, 750, 16, 60, "#4a2e1c")
    b += woman(560, 826, .78, 1, "#7a4a4a", "#e8e0cc", "#e8e0cc", arm="down") + woman(720, 826, .78, -1, "#4a5a7a", "#d8d0bc", "#b4452c", arm="down")
    b += woman(960, 832, .9, 1, "#5d6a4a", "#ece6d8", None, "#b9925a", arm="down") + kid(1050, 836, .82, -1, "#b4563c", "#4a4a5a", "#3a2a20", ribbon=False, long=True)
    b += "".join(circ(r.uniform(860, 1300), r.uniform(440, 640), 2.2, "#3a3040", op(.6)) for _ in range(60))
    return b


def yard():
    b = vgrad(0, 0, W, H, "#7d879c", "#b9bfcb")
    for x, wdt, c in ((0, 520, "#9a8a70"), (520, 620, "#b7a488"), (1140, 460, "#8a7a66")):
        b += rect(x, 90, wdt, 690, c) + rect(x - 6, 70, wdt + 12, 30, "#5f5550")
        for row in (150, 300, 450):
            for k in range(int(wdt // 150)):
                b += rect(x + 56 + k * 150, row, 62, 92, "#ffd285" if (k + row // 150) % 3 == 0 else "#46535f") + line(x + 87 + k * 150, row, x + 87 + k * 150, row + 92, "#e3d8bd", 4) + rect(x + 48 + k * 150, row + 92, 78, 9, "#eef1f5")
    b += path("M760 780 L760 640 C760 580 870 580 870 640 L870 780 Z", "#3a2a1e") + rect(0, 778, W, 122, "#e3e7ee")
    b += path("M80 620 Q300 660 520 610", "none", "#4a3a2a", 4) + "".join(rect(x, y, 54, 70, c) for x, y, c in ((150, 630, "#d9d2bf"), (250, 640, "#a5403a"), (350, 634, "#e8e4d8")))
    b += woman(960, 850, 1.05, -1, "#6a4a5a", "#d8d0bc", "#b4452c", arm="down") + kid(1070, 856, .95, -1, "#6a5440", "#4a4248", "#2a1f1a", ribbon=False, cap="#3a3a44", long=True)
    return b + snow(41, 220)


def stable():
    b = rect(0, 0, W, H, "#4a382c") + floor(720, "#8a6c3e", "#6a5030")
    for x in (80, 520, 960, 1400):
        b += path(f"M{x-220} 420 C{x-210} 60 {x+210} 60 {x+220} 420", "none", "#2e221a", 46) + rect(x + 196, 300, 48, 440, "#2e221a")
    b += glow(800, 170, 620, "#ffd080", .7) + line(800, 0, 800, 120, "#2a2018", 8) + ell(800, 160, 24, 40, "#ffe9b0") + rect(772, 116, 56, 14, "#a9812f")
    b += pony(330, 780, 1.15, 1, "#8a5a34") + pony(1290, 790, 1.2, -1, "#d8d0c2") + pony(1010, 690, .75, -1, "#3e2c22")
    for x0 in (60, 1150):
        b += rect(x0, 640, 420, 22, "#6a4628", 6) + "".join(rect(x0 + 20 + k * 90, 650, 20, 160, "#5a3a22") for k in range(5))
    r = R(51)
    b += "".join(line(x, y, x + r.uniform(-30, 30), y + r.uniform(-6, 10), "#d9b766", 3) for x, y in ((r.uniform(0, W), r.uniform(790, 895)) for _ in range(300)))
    return b + kid(720, 862, 1.25, 1, "#6a5440", "#4a4248", "#2a1f1a", arm="front", ribbon=False, long=True)


def puppy_gift():
    b = rect(0, 0, W, H, "#cbbf9e") + rect(0, 560, W, 150, "#8d7f62") + floor(710, "#7a5a3c", "#4a3422")
    b += glow(800, 250, 520, "#ffd285", .5)
    for x, c in ((180, "#b4452c"), (420, "#3a5a9a"), (1240, "#2f7a5a")):
        b += circ(x, 260, 110, "none", f'stroke="{c}" stroke-width="16"') + "".join(circ(x + 110 * math.cos(a), 260 + 110 * math.sin(a), 15, k) for a, k in zip((i * .63 for i in range(10)), ["#e8607a", "#f0d24a", "#efe6d2"] * 4))
    b += rect(900, 90, 190, 620, "#6a4a30", 6) + rect(922, 120, 146, 590, "#4a3020") + circ(1048, 420, 10, GOLD)
    b += clown(590, 862, 1.5, 1, "front") + kid(930, 866, 1.45, -1, "#6a5440", "#4a4248", "#2a1f1a", arm="out", ribbon=False, long=True)
    return b + puppy(782, 642, 1.5)


def nursery():
    b = rect(0, 0, W, H, "#d8d3c0") + "".join(rect(x, 0, 26, 620, "#cbd3cc") for x in range(30, 1600, 110)) + floor(640, "#5a7298", "#48607f")
    sky = vgrad(590, 70, 420, 370, "#8fb4d8", "#e8eef0") + clouds(61, 6, 120, 300, 1100, cols=("#ffffff", "#eef2f4")) + crown(660, 430, 120, 60, ("#e8eef2", "#cfd8e0"), 62, 30)
    b += window(590, 70, 420, 370, sky, "#f2ead6", "#5a86c8")
    b += rect(60, 300, 380, 24, "#8a6438") + rect(60, 450, 380, 24, "#8a6438") + rect(60, 300, 20, 340, "#8a6438") + rect(420, 300, 20, 340, "#8a6438")
    b += rect(110, 240, 60, 60, "#b4452c") + circ(240, 272, 30, "#f0d24a") + rect(300, 250, 80, 50, "#3a5a9a") + "".join(rect(100 + k * 40, 390, 16, 60, "#8a2c3a") + circ(108 + k * 40, 380, 10, SKIN) for k in range(8))
    b += g(ell(0, -50, 70, 38, "#f4f0e4") + circ(70, -90, 28, "#f4f0e4") + line(-40, -30, -44, 6, "#cfc8b4", 14) + line(40, -30, 44, 6, "#cfc8b4", 14) + path("M80 -115 q22 -20 30 4 M62 -116 q-20 -24 -32 0", "none", "#8a6a46", 6) + circ(80, -94, 4, INK), 1380, 720, 1.25)
    b += ell(800, 790, 460, 90, "#7d92b4")
    b += woman(1130, 800, 1.3, -1, "#26242a", None, None, "#2a1f1a", arm="down")
    b += kid(560, 815, 1.15, 1, "#e8d0d8", "#efe6d2", "#3a2a20", arm="up", hair="#bfa479", long=True) + kid(760, 830, .98, 1, "#e8d0d8", "#efe6d2", "#3a2a20", arm="out", hair="#8a6442", long=True)
    b += kid(940, 820, .86, -1, "#4a6aa0", "#efe6d2", "#3a2a20", arm="front", ribbon=False)
    return b


def reading_the_bill():
    b = rect(0, 0, W, H, "#cdbfa4") + rect(0, 540, W, 150, "#a8987a") + floor(690, "#5a7298", "#48607f")
    b += window(130, 90, 300, 340, vgrad(130, 90, 300, 340, "#8fa4c4", "#f0d8b0") + snow(71, 30, 430, 430), "#f2ead6", "#5a86c8") + glow(1200, 260, 500, "#ffd285", .45)
    b += woman(1210, 780, 1.35, -1, "#26242a", None, None, "#2a1f1a", arm="down")
    b += kid(640, 800, 1.3, 1, "#e8d0d8", "#efe6d2", "#3a2a20", arm="front", hair="#bfa479", long=True) + kid(430, 820, 1.12, 1, "#e8d0d8", "#efe6d2", "#3a2a20", arm="front", hair="#8a6442", long=True)
    b += kid(960, 815, 1.0, -1, "#4a6aa0", "#efe6d2", "#3a2a20", arm="front", ribbon=False)
    b += rect(330, 660, 800, 34, "#8a6438", 8) + rect(370, 694, 30, 160, "#5a3a22") + rect(1060, 694, 30, 160, "#5a3a22")
    b += g(rect(-150, -96, 300, 110, "#f4ead2", 4) + rect(-128, -82, 256, 16, "#b4452c") + "".join(rect(-120 + (k % 3) * 8, -56 + k * 15, 236 - (k % 2) * 40, 6, "#4a3a34") for k in range(4)) + butterfly(108, -20, .6), 700, 668, 1.0)
    return b


def carriage():
    b = vgrad(0, 0, W, H, "#141c36", "#2c3a5c", "#55627e") + rect(0, 80, 640, 680, "#b9a888") + rect(0, 60, 660, 34, "#6d6a66")
    for x in (60, 250, 440):
        for y in (130, 330):
            b += rect(x, y, 110, 140, "#ffd285") + line(x + 55, y, x + 55, y + 140, "#6a5a40", 6) + rect(x - 8, y + 140, 126, 12, "#eef1f5")
    b += path("M230 760 L230 560 C230 480 400 480 400 560 L400 760 Z", "#3a2418") + glow(315, 640, 260, "#ffd285", .6) + rect(0, 752, W, 148, "#dfe4ec")
    b += horse(1330, 830, 1.15, 1, "#3e2c22", droop=False) + line(1180, 700, 1270, 660, "#2a1c14", 9)
    b += path("M660 720 C640 600 660 470 700 460 L1120 460 C1170 480 1180 620 1160 720 Z", "#2a2430") + rect(690, 440, 450, 30, "#eef1f5", 14)
    b += "".join(rect(x, 500, 170, 140, "#ffd285", 16) for x in (712, 920)) + circ(800, 590, 38, SKIN) + path("M760 586 C756 530 842 530 842 586 Z", "#5a86c8") + circ(990, 570, 42, SKIN) + path("M946 570 C940 500 1042 500 1036 572 C1010 540 976 540 946 570 Z", "#2a1f1a") + circ(814, 590, 4, INK) + circ(978, 570, 4, INK)
    for x in (730, 1100):
        b += circ(x, 750, 92, "none", 'stroke="#1a1418" stroke-width="16"') + "".join(line(x, 750, x + 86 * math.cos(k * .785), 750 + 86 * math.sin(k * .785), "#1a1418", 7) for k in range(8)) + circ(x, 750, 14, GOLD)
    b += man(520, 850, .95, 1, "burkin", "#2f4a3a", arm="front", hat="hat", belt=GOLD)
    return b + glow(1150, 520, 140, "#ffe0a0", .8) + snow(81, 800) + snow(82, 110, k=2.0, o=(.5, .9))


def ring(cx, cy, rx, ry, seed, rows=3):
    r = R(seed)
    b = ""
    for row in range(rows, 0, -1):
        k = 1 + row * .2
        for i in range(34):
            a = math.pi + math.pi * (i + (row % 2) * .5) / 34
            x, y = cx + math.cos(a) * rx * k, cy + math.sin(a) * ry * k - row * 34
            b += ell(x, y + 30, 22, 28, r.choice(("#3a3048", "#6a3b46", "#2f4a5a", "#5a4a30"))) + circ(x, y, 14, r.choice(("#d9a982", "#c99a78", "#e2bc9c")))
    return b


def arena():
    b = vgrad(0, 0, W, H, "#1a1024", "#3a1e2e", "#4a2a2a")
    b += "".join(path(f"M800 -60 L{x} 330", "none", "#7a3242", 14, op(.55)) for x in range(-300, 1901, 200))
    b += glow(800, 120, 380, "#ffe2a0", .6) + ring(800, 660, 620, 230, 91)
    b += ell(800, 690, 660, 210, "#8a2430") + ell(800, 700, 610, 185, "#d9b877") + ell(800, 708, 470, 135, "#e6c98c")
    b += man(760, 792, .92, 1, "fat", "#8a3a62", "#c4788a", "#4a2a3a", "up", belt=GOLD, long=False)
    b += line(806, 640, 838, 128, "#e0b64a", 13) + line(808, 128, 872, 130, "#9aa0a8", 10)
    b += performer(848, 128, .5)
    b += clown(1150, 826, .7, -1) + "".join(man(x, 816, .6, f, "nikolai", "#a3242c", "#2d2b30", belt=GOLD) for x, f in ((330, 1), (420, 1), (1260, -1), (1350, -1)))
    r = R(92)
    b += "".join(circ(r.uniform(0, W), r.uniform(0, 330), r.uniform(1.5, 3.5), "#ffe9b0", op(f"{r.uniform(.2, .7):.2f}")) for _ in range(90))
    return b


def asleep():
    b = rect(0, 0, W, H, "#232a48") + floor(720, "#26304c", "#1a2036")
    b += window(120, 100, 300, 340, vgrad(120, 100, 300, 340, "#0c1430", "#33486e") + snow(101, 60, 420, 440, .8), "#8a8aa0", "#3a4a72")
    b += glow(1150, 420, 560, "#ffc470", .6)
    b += woman(1240, 880, 1.7, -1, "#26242a", None, None, "#2a1f1a", arm="down")
    b += line(1180, 560, 1130, 500, "#26242a", 30) + circ(1124, 494, 18, SKIN) + rect(1112, 430, 22, 66, "#efe6d2", 4) + path("M1123 428 C1106 408 1120 396 1123 378 C1128 398 1142 410 1123 428 Z", "#ffd060") + glow(1123, 404, 90, "#ffdf8a", .9)
    b += rect(350, 640, 720, 90, "#e8e4da", 34) + rect(336, 716, 750, 30, "#8a6438", 8) + "".join(rect(x, 530, 22, 310, "#8a6438", 8) for x in (322, 1076))
    b += ell(480, 630, 120, 48, "#f4f0e8") + path("M430 590 C380 640 380 670 430 668 C470 672 540 650 560 630", "#bfa479") + circ(495, 600, 40, SKIN) + path("M452 604 C446 548 532 540 538 588 C512 574 490 574 452 604 Z", "#bfa479")
    b += path("M500 602 q10 7 20 0", "none", INK, 4) + circ(504, 618, 8, "#e08a80", op(.6)) + path("M535 640 C640 590 800 604 1066 654 L1066 712 L530 716 Z", "#6a86b4")
    return b


def night_lamp():
    b = rect(0, 0, W, H, "#14111a") + floor(720, "#1f1a1e", "#100d10") + "".join(rect(x, y, 112, 42, "#241e26", 4) for y in range(60, 700, 52) for x in range((y // 52 % 2) * 60, 1600, 124))
    b += glow(800, 300, 660, "#ffb860", .55)
    b += rect(786, 210, 28, 40, "#7a5a26") + path("M778 250 C764 290 774 318 800 320 C826 318 836 290 822 250 Z", "#ffe6a8") + rect(772, 242, 56, 12, "#a9812f") + glow(800, 286, 110, "#fff0c0", .9)
    for x, y, c in ((520, 300, "#8a3a4a"), (1080, 330, "#3a5a7a"), (330, 420, "#4a6a4a")):
        b += circ(x, y, 112, "none", f'stroke="{c}" stroke-width="14"') + "".join(circ(x + 112 * math.cos(i * .524), y + 112 * math.sin(i * .524), 17, k, op(.85)) for i, k in zip(range(12), ["#c4687a", "#c8b060", "#b9ae9a"] * 4))
    b += path("M560 790 L1060 790 L1110 860 L510 860 Z", "#6a4a52") + "".join(line(x, 790, x + (x - 810) * .2, 860, "#4a303a", 6) for x in range(620, 1060, 90))
    b += path("M700 800 C750 770 800 830 860 796 C890 782 920 800 946 812", "none", "#5a86c8", 13)
    b += butterfly(1330, 700, 1.5, "#8a7434", "#6a2a2a") + line(1330, 728, 1330, 760, "#2a2018", 4)
    return b


PICTURES = {"01_square": snowy_square, "02_dressing": dressing_room, "03_river": river, "04_yard": yard, "05_stable": stable, "06_puppy": puppy_gift,
            "07_nursery": nursery, "08_bill": reading_the_bill, "09_carriage": carriage, "10_arena": arena, "11_asleep": asleep, "12_lamp": night_lamp}


def cover(lines, author, sub, size):
    """3000x3000: the dome of the circus, the light on the ring, a long golden pole and, at its top, the small boy waving."""
    b = vgrad(0, 0, 3000, 3000, "#131a36", "#24203e", "#4a2634", "#2a1a1e")
    b += "".join(path(f"M1500 -200 L{x} 2200", "none", "#8a3242", 26, op(.34)) for x in range(-900, 3901, 320))
    b += glow(1500, 1500, 900, "#ffd285", .6) + g(ring(800, 660, 620, 230, 93), -260, 1050, 2.2)
    b += ell(1500, 2790, 1560, 420, "#8a2430") + ell(1500, 2820, 1450, 370, "#d9b877") + ell(1500, 2850, 1000, 250, "#ecd095")
    b += line(1500, 2830, 1500, 1680, "#e0b64a", 30) + line(1440, 1680, 1640, 1680, "#c9d0d8", 24)
    b += performer(1560, 1676, 1.9, -1) + butterfly(760, 1520, 3.2) + butterfly(2280, 1880, 2.2, "#e8a23a")
    r = R(94)
    b += "".join(circ(r.uniform(0, 3000), r.uniform(1100, 2000), r.uniform(3, 8), "#ffe9b0", op(f"{r.uniform(.2, .7):.2f}")) for _ in range(170))
    txt = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    txt += f'<text x="1500" y="280" font-size="100" letter-spacing="28" fill="#e3c27a">{author}</text>'
    txt += "".join(f'<text x="1500" y="{560 + i * 270}" font-size="{size}" font-weight="700" fill="{CREAM}">{t}</text>' for i, t in enumerate(lines))
    txt += rect(1270, 930, 460, 7, GOLD) + rect(1370, 962, 260, 3, GOLD) + f'<text x="1500" y="1080" font-size="80" letter-spacing="18" fill="{CREAM}" opacity=".85">{sub}</text></g>'
    return svg(b + txt, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    for fn, a in (("cover", (("The Gutta-Percha", "Boy"), "DMITRY GRIGOROVICH", "A STORY · 1883", 250)), ("cover_ru", (("Гуттаперчевый", "мальчик"), "ДМИТРИЙ ГРИГОРОВИЧ", "ПОВЕСТЬ · 1883", 260))):
        _ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")

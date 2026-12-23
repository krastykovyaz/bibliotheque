#!/usr/bin/env python3
"""The illustrations of Antonov Apples: art/*.svg (1600x900) and the two covers (3000x3000). Run in this folder."""
from art_base import *
from art_base import _ids, _id

GREENS = ("#5f7040", "#748248", "#4f6038", "#8a8a3e")
GOLDS = ("#d9a437", "#c8862c", "#e4bc4a", "#a96a28", "#b9a040")


def stars(seed, n=120, h=420, w=W, k=1.0):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, h), r.uniform(1, 2.6) * k, "#f3ecd0", op(f"{r.uniform(.3, .95):.2f}")) for _ in range(n))


def apple(x, y, r, turn=0, leaf=False):
    """An Antonov apple: yellow-green, broad at the shoulders."""
    i = _id()
    b = (f'<defs><radialGradient id="{i}" cx=".36" cy=".34" r=".8"><stop offset="0" stop-color="#fbf1a0"/><stop offset=".55" stop-color="#d9c93e"/>'
         f'<stop offset="1" stop-color="#8d8a24"/></radialGradient></defs>')
    b += path(f"M0 {-r*.72} C{r*.55} {-r*1.12} {r*1.15} {-r*.55} {r*1.05} {r*.15} C{r*.95} {r*.8} {r*.5} {r*1.08} {r*.18} {r*.96} Q0 {r*.9} {-r*.18} {r*.96} "
              f"C{-r*.5} {r*1.08} {-r*.95} {r*.8} {-r*1.05} {r*.15} C{-r*1.15} {-r*.55} {-r*.55} {-r*1.12} 0 {-r*.72} Z", f"url(#{i})")
    b += path(f"M0 {-r*.7} q{r*.02} {-r*.32} {r*.2} {-r*.5}", "none", "#5a3c1c", max(1.5, r * .11))
    b += ell(-r * .48, -r * .34, r * .14, r * .22, "#fffbd8", op(.7))
    if leaf:
        b += path(f"M{r*.12} {-r*.95} C{r*.55} {-r*1.55} {r*1.05} {-r*1.4} {r*1.25} {-r*1.05} C{r*.8} {-r*.82} {r*.45} {-r*.8} {r*.12} {-r*.95} Z", "#5f7a34")
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({turn})">{b}</g>'


def heap(x, y, seed, n, rx, r=16):
    q = R(seed)
    out = ""
    pts = []
    for _ in range(n):
        dx = q.uniform(-rx, rx)
        pts.append((y - q.uniform(0, (1 - (dx / rx) ** 2) * rx * .45), x + dx, q.uniform(-30, 30)))
    for py, px, t in sorted(pts):
        out += apple(px, py, r, t)
    return out


def apple_tree(x, y, s=1.0, seed=1, fruit=26, cols=GREENS):
    b = path("M-20 0 C-8 -50 -18 -100 -6 -150 L16 -148 C8 -104 10 -50 26 0 Z", "#4a382a")
    b += path("M0 -120 C-40 -160 -70 -170 -110 -180 M6 -126 C40 -176 80 -180 120 -200", "none", "#4a382a", 11)
    b += crown(0, -230, 160, 110, cols, seed, 90)
    q = R(seed + 3)
    b += "".join(apple(q.uniform(-135, 135), q.uniform(-305, -160), 10) for _ in range(fruit))
    return g(b, x, y, s)


def leaves(seed, y0, y1, n, cols=GOLDS, w=W):
    q = R(seed)
    return "".join(f'<ellipse cx="{(x := q.uniform(0, w)):.0f}" cy="{(y := q.uniform(y0, y1)):.0f}" rx="{q.uniform(6, 13):.0f}" ry="{q.uniform(3, 6):.0f}" fill="{q.choice(cols)}" transform="rotate({q.uniform(0, 180):.0f} {x:.0f} {y:.0f})"/>' for _ in range(n))


def shalash(x, y, s=1.0):
    """The orchard watchmen's hut of straw and branches."""
    b = poly([(-150, 0), (0, -200), (150, 0)], "#a98a46") + poly([(-60, 0), (0, -110), (60, 0)], "#2a1e14")
    q = R(5)
    b += "".join(line(k * 12, -185 + abs(k) * 6, k * q.uniform(22, 25), q.uniform(-30, 0), "#c9a95c", 3, op(.7)) for k in range(-6, 7) if abs(k) > 2)
    b += line(-18, -176, 24, -222, "#4a3626", 8) + line(18, -176, -24, -222, "#4a3626", 8)
    return g(b, x, y, s)


def fire(x, y, s=1.0):
    b = glow(0, -50, 420, "#ff8a30", .8) + line(-60, 4, 40, -22, "#3a2416", 14) + line(60, 4, -40, -22, "#3a2416", 14)
    b += path("M-46 -8 C-60 -60 -20 -66 -18 -126 C14 -92 -2 -68 18 -68 C24 -92 40 -96 46 -116 C70 -74 58 -40 44 -8 Z", "#e8542a")
    b += path("M-24 -10 C-32 -44 -6 -52 -4 -86 C14 -60 10 -46 22 -46 C34 -40 30 -20 22 -10 Z", "#ffc048")
    return g(b, x, y, s)


def rider(x, y, s=1.0, flip=1, col="#6a4a32", coat="#3f4a3a", gun=False):
    b = horse(0, 0, 1, 1, col, droop=False)
    b += path("M-6 -176 L44 -150 L34 -102", "none", "#2d2b30", 26) + path("M24 -108 l30 4", "none", "#1d1a1c", 16)
    b += path("M-34 -178 C-30 -256 -14 -284 6 -282 C30 -278 30 -230 22 -178 Z", coat)
    b += head("peasant", 4, -304) + path("M-24 -314 C-22 -342 32 -342 32 -312 L40 -308 L-24 -310 Z", "#3a2c22")
    if gun:
        b += line(-44, -172, 8, -322, "#1d1a1c", 8)
    b += path("M0 -250 L38 -208 L84 -206", "none", coat, 17) + circ(86, -206, 9, SKIN) + line(88, -208, 132, -228, "#2a1c12", 4)
    return g(b, x, y, s, flip)


def man_head_beard(x, y, s=1.0, col="#d8d6cd"):
    return g(path("M-14 6 C-16 40 8 66 22 58 C34 40 34 18 26 8 C14 18 0 16 -14 6 Z", col), x, y, s)


# ---------------------------------------------------------------- pictures
def orchard():
    b = vgrad(0, 0, W, H, "#8fb6cc", "#dfe0c6", "#f4dca0") + clouds(2, 8, 30, 220, cols=("#fbf5e4", "#eef0e8")) + hill(500, "#9aa066", 3)
    for i, (x, y, s) in enumerate(((110, 560, .8), (420, 540, .7), (1180, 545, .75), (1500, 570, .85))):
        b += apple_tree(x, y, s, 10 + i, 16, ("#a89038", "#c09a3c", "#6f7c42", "#8a8a3e"))
    b += rect(0, 540, W, 360, "#a39656") + path("M640 540 L720 540 L1010 900 L330 900 Z", "#d7bc7e") + leaves(4, 560, 900, 360)
    b += apple_tree(210, 760, 1.5, 21) + apple_tree(1420, 780, 1.55, 22) + shalash(990, 690, 1.05)
    b += cart(560, 700, 1.2) + heap(560, 630, 31, 60, 96, 13) + horse(800, 732, .85, 1)
    b += man(385, 790, .95, 1, "peasant", "#d9cfb6", "#5a5648", arm="front", belt="#8a3a2a") + apple(462, 620, 13)
    b += woman(1180, 800, .95, -1, "#8a3440", "#e8c060", scarf="#b4452c", arm="down") + heap(1100, 850, 32, 55, 110, 17)
    b += dog(1300, 868, .8, "#8a7a5a", -1)
    return b


def night_fire():
    b = vgrad(0, 0, W, H, "#050917", "#111d3e", "#28344e") + stars(41, 230, 520)
    b += path("M-20 220 C380 40 940 60 1620 290", "none", "#cfd8f0", 70, op(.07))
    for k, (x, y) in enumerate(((1180, 120), (1205, 138), (1228, 126), (1222, 158), (1248, 150), (1196, 164), (1262, 176))):
        b += glow(x, y, 20, "#dfe8ff", .8) + circ(x, y, 3.6, "#ffffff")
    b += line(560, 90, 760, 170, "#f6efd4", 3, op(.7)) + circ(762, 171, 3.5, "#ffffff")
    b += hill(600, "#121a22", 42) + train(70, 590, .9, "#05070c") + "".join(circ(130 + k * 36, 574, 4, "#ffd27a") for k in range(6))
    for i, (x, y, s) in enumerate(((120, 760, 1.4), (1490, 780, 1.5), (430, 690, .8))):
        b += apple_tree(x, y, s, 43 + i, 0, ("#0c161c", "#121f26", "#18262a"))
    b += rect(0, 700, W, 200, "#1a1a1a") + shalash(1100, 760, 1.25) + glow(800, 800, 500, "#ff8a30", .35) + fire(760, 820, 1.2)
    b += seated(560, 868, 1.05, 1, "peasant", "#6a4630", "#2d2420", "down", slippers="#1d1a1c") + man(960, 880, 1.0, -1, "boy", "#3a4658", "#22222a", arm="front")
    b += leaves(44, 800, 900, 120, ("#5a3a1c", "#6a4a20", "#3a2a18"))
    return b


def morning_pond():
    b = vgrad(0, 0, W, H, "#7ab0c8", "#c4d8dc", "#f0e2c4") + glow(1180, 360, 300, "#fff2c0", .8) + hill(470, "#8c9270", 51)
    for x, w_, s in ((180, 190, 1.0), (380, 170, .85), (1330, 210, 1.0), (1500, 180, .9)):
        b += house(x, 520, s, "#8a6a48", "#c9a860", win=3, wdt=w_) + rect(x - 24, 366 + 60, 16, 30, "#6a5a4a") + "".join(ell(x - 14 + k * 8, 400 - k * 34, 20 + k * 6, 16 + k * 4, "#eeeae0", op(f"{.55 - k * .12:.2f}")) for k in range(4))
    b += rect(0, 520, W, 380, "#9a9a5e") + ell(640, 760, 620, 150, "#7fa8b8") + ell(640, 748, 570, 122, "#a6c8d0")
    q = R(52)
    b += "".join(line((x := q.uniform(180, 1100)), (y := q.uniform(690, 840)), x + q.uniform(30, 110), y, "#e8f2f0", 3, op(.6)) for _ in range(40))
    b += willow(150, 700, 1.7, 53) + willow(1010, 650, 1.25, 54) + ell(600, 500, 800, 50, "#d8cfe0", op(.4))
    b += man(1090, 876, 1.15, 1, "peasant", "#e6ddc6", "#4a4a58", arm="front", long=False) + horse(1400, 800, 1.15, -1, "#8a5a32", droop=False) + leaves(55, 830, 900, 90)
    return b


def old_woman():
    b = vgrad(0, 0, W, H, "#9ab8c4", "#e4dcc0") + rect(0, 620, W, 280, "#a08a5c")
    b += rect(80, 130, 900, 600, "#8a4a36")
    q = R(61)
    b += "".join(rect(x, y, 86, 30, q.choice(("#9a5640", "#7c4030", "#a86048")), 2) for row, y in enumerate(range(140, 720, 36)) for x in range(86 + (row % 2) * 46, 890, 92))
    b += poly([(30, 140), (170, 20), (900, 20), (1040, 140)], "#b99a52") + "".join(line(x, 28, x + q.uniform(-30, 30), 140, "#d4b86a", 3, op(.8)) for x in range(160, 920, 18))
    b += rect(560, 300, 200, 430, "#3a2618") + window(230, 320, 180, 200, rect(230, 320, 180, 200, "#3a4650"), "#e8ddc2")
    b += rect(470, 720, 520, 40, "#6a4a30") + rect(500, 760, 460, 36, "#5a3e28")
    b += rect(820, 640, 220, 24, "#5a3a22", 4) + rect(836, 660, 18, 64, "#4a2e1c") + rect(1006, 660, 18, 64, "#4a2e1c")
    b += woman(905, 748, .95, 1, "#3a3238", "#d9d2c0", scarf="#e8e2d2", arm="down", old=True)
    b += ell(1200, 790, 170, 74, "#8d8a84") + ell(1180, 764, 120, 40, "#a5a29a")
    b += man(1420, 850, 1.05, -1, "ivan", "#d9cfb6", "#6a6254", arm="down", belt="#6a3a2a") + man_head_beard(1415, 850 - 232 * 1.05, 1.05)
    b += leaves(62, 780, 900, 110) + apple_tree(1520, 690, 1.0, 63, 14)
    return b


def manor():
    b = vgrad(0, 0, W, H, "#4f9cc4", "#a8d4d8", "#e8e4c0") + clouds(71, 7, 30, 200, cols=("#ffffff", "#f2f0e6")) + hill(560, "#8f9458", 72)
    b += crown(230, 370, 220, 190, ("#b08a30", "#8a8a3a", "#c49a36"), 73, 110) + crown(1380, 360, 240, 200, ("#b07a2c", "#8a8a3a", "#c49a36"), 74, 120)
    b += rect(0, 640, W, 260, "#a8985a") + rect(420, 460, 760, 230, "#cbb795")
    b += path("M370 468 C470 300 600 214 800 208 C1000 214 1130 300 1230 468 Z", "#7a6238")
    q = R(75)
    b += "".join(line(x, 230 + abs(x - 800) * .45, x + (x - 800) * .12, 466, "#96794a", 3, op(.7)) for x in range(440, 1170, 14))
    b += rect(365, 458, 870, 18, "#5a4628")
    for x in (490, 610, 990, 1110):
        b += window(x - 34, 520, 68, 100, vgrad(x - 34, 520, 68, 100, "#b7a8cc", "#7aa8c0", "#cfd8d0"), "#efe6d2")
    b += rect(752, 520, 96, 170, "#4a3022", 8)
    for x in (690, 735, 865, 910):
        b += rect(x - 9, 476, 18, 214, "#efe8d6")
    b += poly([(668, 480), (800, 400), (932, 480)], "#e6dcc2") + rect(660, 690, 280, 26, "#b09a74")
    q = R(76)
    b += "".join(ell(x, 394 + abs(x - 800) * .62, 9, 7, "#8a92a0") + circ(x + 8, 386 + abs(x - 800) * .62, 4, "#8a92a0") for x in (700, 736, 848, 884))
    b += willow(150, 760, 1.5, 77) + apple_tree(1450, 770, 1.3, 78, 30)
    b += path("M740 716 L860 716 L1090 900 L470 900 Z", "#d7bc7e") + leaves(79, 720, 900, 220)
    b += woman(820, 716, .55, -1, "#3a4668", None, scarf="#c4443a", arm="down", old=True)
    b += horse(330, 872, .8, 1, "#6a4a32") + dog(590, 874, .85, "#d9d2c0") + dog(680, 884, .8, "#6a4a34")
    b += man(1180, 860, .85, -1, "peasant", "#4a4650", "#2d2b30", arm="down")
    return b


def the_hunt():
    b = vgrad(0, 0, W, H, "#59697c", "#97a4ac", "#d8cfae") + clouds(81, 20, 20, 300) + hill(520, "#7a7448", 82)
    for i, x in enumerate(range(40, 1640, 92)):
        q = R(830 + i)
        y = 560 + q.uniform(-24, 24)
        b += line(x, y, x + q.uniform(-10, 10), y - 190, "#3a3430", 8) + "".join(line(x, y - h, x + d, y - h - 50, "#3a3430", 4) for h, d in ((90, -38), (130, 34), (160, -24)))
        b += crown(x, y - 170, 50, 80, ("#8a5a28", "#a9762c", "#5a4630"), 840 + i, 9)
    b += rect(0, 556, W, 344, "#948450") + path("M0 700 C420 640 900 760 1600 660 L1600 900 L0 900 Z", "#7c8a48") + stubble(84, 600, 690, 120, "#c9b06a") + leaves(85, 700, 900, 160)
    b += rider(560, 800, 1.2, 1, "#5a3a26", "#6a2c28") + rider(250, 690, .72, 1, "#3a2c28", "#3f4a3a", True)
    b += dog(960, 818, 1.0, "#1d1a1c") + dog(1150, 790, .9, "#d9d2c0") + dog(1310, 752, .72, "#8a5a32") + dog(1060, 876, 1.0, "#a9815a")
    b += ell(1470, 704, 34, 18, "#a89c8c") + circ(1500, 690, 15, "#a89c8c") + path("M1496 680 l-8 -34 M1506 678 l8 -32", "none", "#a89c8c", 8)
    return b


def the_hall():
    b = rect(0, 0, W, H, "#7a5a44") + rect(0, 520, W, 170, "#5e422e") + floor(690, "#6a4628", "#3a2414")
    b += window(100, 90, 250, 360, vgrad(100, 90, 250, 360, "#c46a42", "#e8b46a") + crown(200, 440, 160, 100, ("#4a3626", "#6a4a2c"), 91, 40), "#e8ddc2", "#6a2a2a")
    b += portrait(1200, 110, 180, 230, "general", 2) + line(1420, 130, 1530, 330, "#3a2414", 12) + path("M1400 180 q60 -70 100 0 q30 60 -40 70", "none", "#b98a3e", 9)
    b += man(330, 800, 1.2, 1, "burkin", "#4a5238", "#2d2b30", arm="front", belt="#2a1c12") + man(1350, 810, 1.2, -1, "nikolai", "#5a4a3a", "#2d2b30", arm="pipe")
    b += rect(520, 610, 640, 34, "#e8e0cc", 8) + rect(540, 644, 600, 60, "#d8cfb8") + rect(570, 700, 24, 130, "#3a2414") + rect(1090, 700, 24, 130, "#3a2414")
    b += dog(770, 610, .95, "#141216", 1, "up") + ell(920, 602, 90, 14, "#d9d2bf") + ell(912, 590, 46, 18, "#8a4a26") + glass(1040, 610, 1.2) + glass(620, 610, 1.2) + rect(1076, 540, 28, 70, "#b8c8c0", 8)
    b += man(1240, 870, 1.45, -1, "alyokhin", "#a8242e", "#23232c", "#141014", arm="up")
    b += "".join(ell(1020 + k * 22, 280 - k * 46, 40 + k * 20, 26 + k * 10, "#e8e6e0", op(f"{.6 - k * .1:.2f}")) for k in range(5))
    b += "".join(ell(500 + k * 90, 190 + (k % 2) * 40, 130, 30, "#d8d2c4", op(.22)) for k in range(7))
    return b


def old_books():
    b = rect(0, 0, W, H, "#4a3a34") + floor(720, "#5a3a22", "#2e1d10")
    b += window(980, 80, 340, 420, vgrad(980, 80, 340, 420, "#aab6bc", "#d8d8cc") + crown(1080, 500, 200, 130, ("#8a6a34", "#a9842c", "#6a5630"), 101, 60), "#d9cdb2", "#5a3a4a")
    b += portrait(130, 100, 170, 220, "lady", 3) + portrait(340, 130, 140, 180, "general", 4)
    b += rect(560, 90, 130, 300, "#5a3418", 12) + circ(625, 170, 46, "#efe6d2") + line(625, 170, 625, 138, INK, 4) + line(625, 170, 650, 182, INK, 4) + path("M598 100 l27 -26 l27 26 Z", "#5a3418") + ell(668, 108, 18, 12, "#b9a060") + circ(682, 98, 9, "#b9a060")
    q = R(102)
    x = 130
    b += rect(110, 520, 560, 16, "#3a2414")
    while x < 640:
        w_ = q.randint(24, 44)
        h = q.randint(100, 140)
        b += rect(x, 520 - h, w_, h, q.choice(("#6a2c24", "#2f4038", "#5a3c24", "#3a3050")), 3) + line(x + 4, 520 - h + 20, x + w_ - 4, 520 - h + 20, GOLD, 3) + circ(x + w_ / 2, 470, 3.5, GOLD)
        x += w_ + 4
    b += armchair(760, 770, 1.5, 1, "#6a3038") + seated(750, 790, 1.35, 1, "ivan", "#3f4a5c", "#2d2b30", "up", slippers="#1d1a1c")
    b += poly([(852, 540), (930, 510), (934, 580), (856, 610)], "#efe2bc") + poly([(930, 510), (1004, 544), (1000, 612), (934, 580)], "#e4d4a8") + "".join(line(866, 556 + k * 12, 922, 534 + k * 12, "#7a6a50", 2) for k in range(4))
    b += rect(1090, 650, 360, 26, "#6a4628", 6) + rect(1110, 676, 20, 150, "#4a2e1c") + rect(1410, 676, 20, 150, "#4a2e1c")
    b += apple(1190, 628, 30, -8, True) + apple(1260, 632, 27, 14) + rect(1310, 618, 110, 30, "#5a2a22", 4) + lamp(1470, 650, .7, False)
    return b


def november_road():
    b = vgrad(0, 0, W, H, "#5c6670", "#98a0a2", "#c8c8c0") + clouds(111, 30, 0, 330) + hill(520, "#6a6450", 112)
    b += "".join(house(x, 540, s, "#6a5a48", "#8a7a52", win=2, wdt=130) for x, s in ((1130, .6), (1250, .7), (1390, .55)))
    b += rect(0, 540, W, 360, "#6e6248") + path("M1180 540 L1220 540 L900 900 L250 900 Z", "#8d7c5c") + ell(560, 830, 120, 18, "#a8b2b8") + ell(840, 690, 70, 10, "#a8b2b8")
    b += stubble(113, 580, 880, 150, "#a8946a")
    b += "".join(telegraph(x, y, s) for x, y, s in ((1520, 800, 1.9), (1330, 660, 1.2), (1240, 596, .8)))
    b += rider(480, 830, 1.15, 1, "#5a4434", "#4a4640", True) + dog(820, 850, 1.05, "#8a5a32", tail="up")
    b += "".join(line(x, y, x + 16, y + 3, "#f0f2f2", 3, op(.8)) for x, y in ((q.uniform(0, 1600), q.uniform(0, 900)) for q in [R(114)] for _ in range(240)))
    return b


def threshing():
    b = rect(0, 0, W, H, "#6a5238") + rect(0, 0, W, 120, "#3f2e1e") + poly([(0, 0), (800, -80), (1600, 0), (1600, 120), (800, 40), (0, 120)], "#8a7240")
    b += "".join(rect(x, 80, 34, 620, "#4a3422") for x in (60, 520, 1060, 1500)) + rect(1100, 180, 390, 520, "#c6ccd0") + crown(1300, 650, 220, 90, ("#8a7a52", "#a08c58"), 121, 40)
    b += rect(0, 700, W, 200, "#b9974e") + stubble(122, 720, 900, 260, "#e4c772")
    b += rect(560, 500, 380, 200, "#6a4a2c", 14) + circ(750, 540, 100, "#4a3626") + "".join(line(750, 540, 750 + 98 * math.cos(k * .524), 540 + 98 * math.sin(k * .524), "#b9b0a0", 9) for k in range(12)) + rect(520, 600, 460, 34, "#8a6438", 6)
    b += man(430, 860, 1.25, 1, "burkin", "#d9cfb6", "#5a5648", arm="front")
    b += woman(1090, 850, 1.1, -1, "#8a3440", "#efe6d2", scarf="#c8342c", arm="down") + woman(1320, 870, 1.15, -1, "#3f5a74", "#e8d9a8", scarf="#e0b040", arm="down") + woman(200, 840, 1.0, 1, "#5a6a3c", "#efe6d2", scarf="#b4452c", arm="down")
    b += line(1150, 720, 980, 590, "#6a4628", 9) + line(1260, 740, 1360, 600, "#6a4628", 9)
    q = R(123)
    b += "".join(line((x := q.uniform(560, 1100)), (y := q.uniform(300, 620)), x + q.uniform(-30, 30), y + q.uniform(-18, 18), "#ecd27c", 3, op(f"{q.uniform(.5, .95):.2f}")) for _ in range(380))
    b += "".join(ell(q.uniform(800, 1300), q.uniform(300, 600), q.uniform(60, 120), q.uniform(30, 60), "#dcc890", op(.18)) for _ in range(14))
    return b


def winter_evening():
    b = vgrad(0, 0, W, H, "#070c1c", "#1a2748", "#4a5a7a") + stars(131, 60, 300) + hill(600, "#9fb0c8", 132)
    b += "".join(fir(x, y, s, "#1a2c34") for x, y, s in ((120, 640, 1.6), (230, 650, 1.2), (1440, 650, 1.7), (1540, 640, 1.2)))
    b += rect(0, 640, W, 260, "#c6d2e2") + glow(800, 560, 560, "#ffc060", .55)
    b += rect(500, 400, 600, 300, "#5a4636") + poly([(450, 406), (560, 290), (1040, 290), (1150, 406)], "#e4ecf4") + rect(960, 240, 50, 80, "#4a3a32")
    b += "".join(ell(990 + k * 30, 220 - k * 40, 30 + k * 12, 20 + k * 8, "#c0c8d8", op(f"{.55 - k * .1:.2f}")) for k in range(4))
    for x in (550, 730, 910):
        out = rect(x, 470, 140, 150, "#ffd07a")
        out += circ(x + 46, 560, 22, "#5a3418") + path(f"M{x+12} 620 C{x+16} 570 {x+78} 570 {x+84} 620 Z", "#5a3418")
        if x == 730:
            out += ell(x + 96, 590, 22, 28, "#8a4a20") + line(x + 96, 566, x + 126, 510, "#8a4a20", 9)
        else:
            out += circ(x + 108, 548, 18, "#6a3c1c") + path(f"M{x+80} 620 C{x+84} 560 {x+132} 560 {x+138} 620 Z", "#6a3c1c")
        b += window(x, 470, 140, 150, out, "#e6dcc2")
    b += poly([(560, 700), (1060, 700), (1220, 900), (380, 900)], "#ffd890", op(.2))
    b += rect(180, 660, 260, 8, "#3a3430") + "".join(rect(x, 620, 12, 110, "#3a3430") for x in range(180, 450, 52))
    b += dog(330, 830, 1.0, "#3a2c24") + horse(1330, 800, .9, -1, "#3a2a22")
    q = R(133)
    b += "".join(circ(q.uniform(0, W), q.uniform(0, H), q.uniform(1.5, 4.5), "#ffffff", op(f"{q.uniform(.4, .95):.2f}")) for _ in range(420))
    return b


PICTURES = {"01_orchard": orchard, "02_night": night_fire, "03_pond": morning_pond, "04_old_woman": old_woman, "05_manor": manor,
            "06_hunt": the_hunt, "07_hall": the_hall, "08_books": old_books, "09_november": november_road, "10_threshing": threshing, "11_winter": winter_evening}


def cover(title, author, sub, size):
    """3000x3000: an apple bough with Antonov apples in the early autumn evening, the thatched manor below."""
    b = vgrad(0, 0, 3000, 3000, "#171c3a", "#3a3858", "#a8603c", "#e8a850")
    b += stars(141, 200, 1000, 3000, 2.0) + hill(2420, "#4a3a2a", 142, 26, 3000, 3000)
    b += g(path("M-300 0 C-200 -250 -100 -330 0 -334 C100 -330 200 -250 300 0 Z", "#2a1e18") + rect(-240, -10, 480, 130, "#8a7458") + "".join(rect(x, 24, 44, 66, "#ffd07a") for x in (-190, -106, 62, 146)) + rect(-28, 20, 56, 100, "#3a2418"), 1500, 2560, 1.35)
    b += rect(0, 2700, 3000, 300, "#3a2c1c") + crown(350, 2500, 420, 330, ("#4a3a20", "#5a4a24", "#3a3018"), 143, 90) + crown(2650, 2500, 420, 330, ("#4a3a20", "#5a4a24", "#3a3018"), 144, 90)
    b += leaves(145, 2720, 3000, 500, GOLDS, 3000) + glow(1500, 1750, 900, "#ffe070", .4)
    b += path("M-40 1180 C500 1300 900 1210 1380 1400 C1800 1560 2300 1360 3040 1250", "none", "#3a2818", 62)
    b += path("M1000 1270 C1060 1360 1040 1430 1040 1480 M1620 1460 C1600 1540 1620 1600 1600 1640 M2160 1400 C2180 1500 2160 1560 2180 1600", "none", "#3a2818", 30)
    q = R(146)
    b += "".join(f'<g transform="translate({(x := q.uniform(40, 2960)):.0f} {1220 + math.sin(x / 420) * 120 + q.uniform(-70, 190):.0f}) rotate({q.uniform(-70, 70):.0f})">' + path("M0 0 C50 -60 140 -50 170 0 C130 50 50 55 0 0 Z", q.choice(GREENS)) + "</g>" for _ in range(90))
    b += apple(1040, 1690, 230, -10, True) + apple(1600, 1900, 290, 6, True) + apple(2180, 1780, 210, 14, True)
    b += apple(560, 2620, 120, -20) + apple(2450, 2660, 110, 16)
    txt = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    txt += f'<text x="1500" y="300" font-size="100" letter-spacing="30" fill="#e3c27a">{author}</text>'
    txt += f'<text x="1500" y="700" font-size="{size}" font-weight="700" fill="{CREAM}">{title}</text>'
    txt += rect(1270, 800, 460, 7, GOLD) + rect(1370, 832, 260, 3, GOLD) + f'<text x="1500" y="970" font-size="88" letter-spacing="18" fill="{CREAM}" opacity=".85">{sub}</text></g>'
    return svg(b + txt, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    for fn, a in (("cover", ("Antonov Apples", "IVAN BUNIN", "A STORY · 1900", 330)), ("cover_ru", ("Антоновские яблоки", "ИВАН БУНИН", "РАССКАЗ · 1900", 232))):
        _ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")

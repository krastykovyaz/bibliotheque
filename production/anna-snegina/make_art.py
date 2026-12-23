#!/usr/bin/env python3
"""The illustrations of Anna Snegina: art/*.svg (1600x900) and the two covers (3000x3000). The Ryazan countryside, 1917-1923. Anna wears white,
the poet has fair curls, the miller a white beard. Run in this folder."""
from art_base import *
from art_base import _ids

WHITE_D = "#f1ede4"
BIRCH = ("#7f9a52", "#95ad62", "#6b8646")
GOLDEN = ("#c9982f", "#d9b04a", "#b07a28")
LILAC = ("#9a7ab4", "#b294c8", "#7f629c", "#c4aad6")


def sky(*c): return vgrad(0, 0, W, H, *c)


def moon(x, y, r=46):
    return glow(x, y, r * 7, "#f0dca0", .5) + circ(x, y, r, "#f6e6a8") + circ(x - 12, y - 8, r * .2, "#e4d290") + circ(x + 14, y + 12, r * .14, "#e4d290")


def stars(seed, n=90, h=420, w=W):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, h), r.uniform(1, 2.6), "#f3ecd0", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(n))


def birch(x, y, s=1.0, seed=1, cols=BIRCH):
    b = path("M-11 0 L-5 -300 L6 -300 L13 0 Z", "#e8e4d8")
    r = R(seed)
    b += "".join(line(-8, (a := -r.uniform(14, 280)), r.uniform(-1, 7), a - 2, "#3a3630", 3) for _ in range(16))
    b += crown(0, -330, 88, 120, cols, seed, 80) + crown(-40, -240, 40, 50, cols, seed + 3, 18)
    return g(b, x, y, s)


def meadow(seed, y0, y1, n=260, w=W, k=1.0, x0=0):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(x0, w), r.uniform(y0, y1)
        out += line(x, y, x + r.uniform(-5, 5), y - r.uniform(8, 18) * k, "#4f6c3a", 2 * k) + circ(x, y - 16 * k, r.uniform(2, 4) * k, r.choice(("#f4efdc", "#f0d060", "#c8647a", "#8aa0d8")))
    return out


def lilac(x, y, s=1.0, seed=1):
    r = R(seed)
    b = path("M0 0 C-10 -60 -50 -90 -70 -150 M0 0 C10 -80 40 -110 60 -170 M0 0 C0 -80 -5 -140 0 -200", "none", "#4a3628", 9)
    b += crown(0, -130, 120, 90, ("#3f6038", "#4f7244", "#35522f"), seed, 70)
    for _ in range(15):
        cx, cy = r.uniform(-110, 110), r.uniform(-220, -80)
        col = r.choice(LILAC)
        b += "".join(circ(cx + r.uniform(-16, 16) * (1 - k / 26), cy + k * 2.2 - 22 + r.uniform(-4, 4), r.uniform(4, 7), col) for k in range(24))
    return g(b, x, y, s)


def hut(x, y, s=1.0, lit=False, wall="#8a6440", roof="#a8894c"):
    b = rect(-200, -190, 400, 190, wall) + "".join(line(-200, a, 200, a, "#5a3e26", 5) for a in range(-168, 0, 28))
    b += poly([(-240, -184), (0, -340), (240, -184)], roof) + "".join(line(a, -200 - (240 - abs(a)) * .5, a * 1.12, -188, "#5e4a28", 4) for a in range(-180, 200, 36))
    for wx in (-130, 30):
        b += rect(wx, -130, 90, 74, "#ffd58a" if lit else "#2e3440", e='stroke="#d8e4e0" stroke-width="10"') + line(wx + 45, -130, wx + 45, -56, "#d8e4e0", 6)
    return g(b, x, y, s)


def iron_house(x, y, s=1.0, wall="#a8805a", roof="#8a3e34", shutter="#3a6a7a"):
    b = rect(-120, -110, 240, 110, wall) + poly([(-142, -106), (-70, -180), (70, -180), (142, -106)], roof)
    for wx in (-72, 40):
        b += rect(wx - 16, -82, 16, 46, shutter) + rect(wx + 34, -82, 16, 46, shutter) + rect(wx, -82, 34, 46, "#ffe0a0", e='stroke="#f4eedc" stroke-width="5"')
    return g(b, x, y, s)


def fence(x0, x1, y, h=70, col="#6a5034", gap=26):
    b = "".join(rect(x, y - h, 11, h, col) + poly([(x, y - h), (x + 5.5, y - h - 14), (x + 11, y - h)], col) for x in range(x0, x1, gap))
    return b + rect(x0, y - h * .78, x1 - x0, 7, col) + rect(x0, y - h * .3, x1 - x0, 7, col)


def wattle(x0, x1, y, h=90, seed=2):
    r = R(seed)
    b = "".join(rect(x, y - h - r.uniform(4, 18), 9, h + 14, "#4a3624") for x in range(x0, x1, 40))
    for j in range(6):
        yy = y - h + j * h / 6 + 6
        b += path(f"M{x0} {yy:.0f} " + " ".join(f"q20 {(-1) ** (j + k) * 9} 40 0" for k in range((x1 - x0) // 40)), "none", "#7a5c3a" if j % 2 else "#8e6e46", 8)
    return b


def gate(x, y, s=1.0):
    b = rect(-78, -170, 18, 170, "#5a422c") + rect(60, -170, 18, 170, "#5a422c")
    b += "".join(rect(a, -128, 14, 122, "#8a6a46") for a in range(-56, 52, 22)) + rect(-60, -104, 120, 9, "#6a5034") + rect(-60, -42, 120, 9, "#6a5034")
    return g(b, x, y, s)


def girl(x, y, s=1.0, flip=1, arm="down"):
    """The girl in the little white cape."""
    b = woman(0, 0, 1.0, 1, "#8a6a9c", None, None, "#6a4226", arm)
    b += path("M-30 -224 C-12 -240 18 -240 32 -222 L44 -168 C14 -156 -14 -156 -42 -170 Z", WHITE_D)
    return g(b, x, y, s, flip)


def anna(x, y, s=1.0, flip=1, arm="down", dress=WHITE_D, shawl="#c8b8c8"):
    b = woman(0, 0, 1.0, 1, dress, None, None, "#5a351e", arm)
    b += circ(-20, -262, 15, "#5a351e") + path("M-28 -220 C-12 -200 16 -198 32 -218 L38 -188 C10 -168 -14 -174 -34 -190 Z", shawl)
    return g(b, x, y, s, flip)


def poet(x, y, s=1.0, flip=1, arm="down", coat="#3c4a66", walk=False, hat=None):
    return man(x, y, s, flip, "poet", coat, "#2d2b30", "#1d1a1c", arm, hat, None, True, walk, shirt="#f4efe2")


def miller(x, y, s=1.0, flip=1, arm="down"):
    return man(x, y, s, flip, "miller", "#d8d0bc", "#5a5248", "#2e2420", arm, None, "#8a3a30", False)


def muzhik(x, y, s=1.0, flip=1, coat="#6a5a44", arm="down", hat="cap", who="peasant"):
    return man(x, y, s, flip, who, coat, "#3e3a36", "#2e2420", arm, hat, "#8a3a30", False)


def mill(x, y, s=1.0):
    b = rect(-170, -200, 340, 200, "#5e4430") + "".join(line(-170, a, 170, a, "#3e2c1e", 5) for a in range(-176, 0, 28)) + poly([(-200, -196), (0, -310), (200, -196)], "#4a3a2e")
    b += rect(-120, -130, 76, 66, "#ffd07a", e='stroke="#d8c8a0" stroke-width="9"') + rect(30, -130, 70, 130, "#2e2016")
    wheel = circ(0, 0, 110, "none", 'stroke="#3a281a" stroke-width="18"') + circ(0, 0, 78, "none", 'stroke="#3a281a" stroke-width="8"')
    wheel += "".join(line(0, 0, 128 * math.cos(k * .785), 128 * math.sin(k * .785), "#3a281a", 13) for k in range(8))
    return g(b + g(wheel, 214, -60), x, y, s)


def fireflies(seed, x0, x1, y0, y1, n=45):
    r = R(seed)
    out = ""
    for _ in range(n):
        a, c = r.uniform(x0, x1), r.uniform(y0, y1)
        out += glow(a, c, 16, "#d8f08a", .8) + circ(a, c, 2.6, "#f4ffc0")
    return out


def water(y, h, col="#4a6488", seed=9, n=50, shine="#e8eef0"):
    r = R(seed)
    out = rect(0, y, W, h, col)
    for _ in range(n):
        a, c = r.uniform(0, W), r.uniform(y + 8, y + h - 6)
        out += line(a, c, a + r.uniform(30, 110), c, shine, 3, op(f"{r.uniform(.2, .55):.2f}"))
    return out


# ---------------------------------------------------------------- pictures
def radovo():
    b = sky("#7aa6cc", "#cfe0e0", "#f0e6c4") + clouds(11, 9, 40, 220, cols=("#ffffff", "#e8eef2")) + hill(470, "#8aa06a", 12, 16)
    b += "".join(iron_house(x, 515, .55, w, rf) for x, w, rf in ((250, "#b08a62", "#6a7a80"), (420, "#9a7252", "#8a3e34"), (1180, "#b89a72", "#4a6a50"), (1370, "#a8805a", "#8a3e34")))
    b += "".join(poplar(x, 540, s, k) for k, (x, s) in enumerate(((110, .8), (560, 1.0), (640, .75), (1040, .9), (1500, 1.0))))
    b += hill(590, "#c9ac55", 13, 14) + stubble(14, 600, 720, 260, "#a88a34") + hill(720, "#6f8440", 15, 12)
    b += iron_house(800, 760, 1.55) + fence(330, 660, 800) + fence(950, 1300, 800) + birch(170, 850, 1.3, 16) + willow(1430, 850, 1.3, 17) + meadow(18, 815, 895, 200)
    return b


def moon_road():
    b = sky("#101a3c", "#2c3c6c", "#6a6c80") + stars(21) + moon(1240, 190, 66) + hill(530, "#2a3448", 22, 20)
    b += "".join(hut(x, 560, .28, True) for x in (210, 340, 1350)) + poplar(120, 570, .5, 3, ("#1c2a2c", "#243436", "#162224")) + hill(590, "#4a4c40", 23, 16) + hill(700, "#35402e", 24, 10)
    b += path("M680 590 C720 650 640 760 260 900 L1150 900 C900 760 800 660 730 590 Z", "#a8925c") + stubble(25, 720, 890, 90, "#8a7a3c", 420)
    b += horse(830, 790, 1.15, 1, "#2e201a", False) + cart(600, 800, 1.35)
    b += seated(640, 730, .8, 1, "peasant", "#5a4636", "#3e3a36", "down", hat="cap", slippers="#2e2420") + seated(520, 730, .8, 1, "poet", "#3c4a66", "#2d2b30", "down", slippers="#1d1a1c")
    return b


def mill_night():
    b = sky("#0c1430", "#22345c", "#40586c") + stars(31) + moon(330, 150, 44) + hill(560, "#16261f", 32, 20)
    b += "".join(fir(x, 650, s, "#14281e") for x, s in ((60, 1.6), (170, 2.1), (290, 1.4), (1330, 1.7), (1450, 2.3), (1560, 1.5)))
    b += hill(660, "#1e3022", 33, 10) + mill(900, 720, 1.25) + water(760, 140, "#24365a", 34, 30)
    b += path("M0 700 C200 690 480 720 640 790 L700 900 L0 900 Z", "#26381e") + fireflies(35, 30, 560, 420, 700) + fireflies(36, 1200, 1570, 430, 700, 30)
    b += miller(420, 840, 1.3, -1, "out") + poet(190, 845, 1.3, 1, "front", walk=True)
    return b


def cape_gate():
    b = sky("#5a5a90", "#c88a98", "#f4c8a0") + clouds(41, 10, 60, 260, cols=("#e8b0b8", "#b080a0", "#f4d0b8")) + hill(560, "#6a6a70", 42, 20)
    b += hill(660, "#566040", 43, 12) + lilac(260, 800, 1.7, 44) + lilac(1330, 800, 1.5, 45) + wattle(0, 640, 810, 100, 46) + wattle(880, 1600, 810, 100, 47) + gate(760, 812, 1.35)
    b += hill(810, "#4a5434", 48, 6) + girl(760, 835, 1.45, 1) + poet(1010, 845, 1.35, -1) + meadow(49, 830, 895, 220)
    return b


def orchard():
    b = sky("#a8cce0", "#e4eee4", "#f8ecc8") + glow(1320, 170, 420, "#fff0b0", .8) + circ(1320, 170, 60, "#fdf0c0") + hill(560, "#8aa86a", 51, 16) + hill(650, "#6f9048", 52, 10)
    r = R(53)
    for x, y, s in ((170, 700, 1.1), (480, 640, .75), (1120, 640, .8), (1420, 730, 1.15)):
        t = path("M-14 0 C-6 -50 -10 -90 -4 -130 L10 -128 C8 -80 12 -40 20 0 Z", "#5a4430") + crown(0, -190, 130, 90, ("#6f9050", "#82a45e", "#5c7c42"), int(x), 80)
        t += "".join(circ(r.uniform(-120, 120), r.uniform(-260, -130), r.uniform(6, 11), "#fbf6f0") + "" for _ in range(70))
        b += g(t, x, y, s)
    b += hut(800, 690, .85) + hill(760, "#5f8040", 54, 8) + table(700, 850, 1.25) + glass(660, 722, 1.2) + ell(750, 722, 44, 12, "#e8c070") + ell(750, 710, 40, 11, "#d8a850")
    b += woman(930, 860, 1.3, -1, "#4a5a7a", "#d8d2c4", "#e8e0d0", "#b7b6b0", "tray", True) + poet(500, 860, 1.35, 1, "front") + meadow(55, 800, 895, 220)
    return b


def porch():
    b = sky("#8a94b8", "#c8b4c4", "#e8d0b0") + hill(540, "#7a7a78", 61, 20) + "".join(hut(x, 600, .5, False, "#6a5844", "#7a6a4c") for x in (130, 1450))
    b += lilac(330, 720, .9, 62) + lilac(1310, 720, .8, 63) + hill(690, "#8a7a5c", 64, 8)
    b += hut(800, 700, 1.5, False, "#6e5438", "#8a7446") + rect(470, 690, 660, 34, "#5a422c") + rect(440, 724, 720, 30, "#4a3624") + rect(500, 420, 20, 280, "#4a3624") + rect(1080, 420, 20, 280, "#4a3624")
    b += muzhik(560, 726, 1.15, 1, "#6a5a44", "up") + muzhik(700, 720, 1.2, 1, "#4e5448", "front", "cap", "nikolai") + muzhik(1040, 726, 1.15, -1, "#7a4a38", "out")
    b += muzhik(330, 865, 1.35, 1, "#8a3e34", "up", None, "alyokhin") + muzhik(1270, 865, 1.3, -1, "#54606e", "pipe") + poet(890, 868, 1.35, -1)
    return b


def room(wall="#6a5a6a", floor_col="#4a3226"):
    b = vgrad(0, 0, W, 660, "#3a3044", wall) + floor(660, floor_col)
    return b


def sickbed():
    out = sky("#20305c", "#c87870", "#f0b880") + hill(330, "#2a3428", 71, 20) + birch(1210, 480, .7, 72)
    b = room() + window(1010, 100, 380, 360, out, curtain="#8a3a4a") + lamp(250, 470, 1.0) + table(250, 660, 1.2, "#cfc4ac", 200)
    couch = rect(330, 560, 760, 110, "#5a3040", 26) + rect(300, 470, 90, 200, "#6a3a4a", 30) + rect(1040, 540, 70, 130, "#6a3a4a", 24) + rect(350, 660, 20, 60, "#3a2418") + rect(1050, 660, 20, 60, "#3a2418")
    b += couch + ell(460, 530, 90, 42, "#e8e0d0") + g(head("poet", 0, 0, eyes="closed"), 475, 498, 1.5)
    b += path("M500 540 C640 488 800 520 900 530 C990 524 1040 550 1070 590 L1070 620 L450 620 Z", "#8a6a50") + path("M520 560 C700 540 880 570 1060 560", "none", "#a8866a", 10)
    b += anna(1230, 845, 1.75, -1, "tray") + miller(1470, 850, 1.45, -1)
    return b


def white_dawn():
    b = sky("#4a5484", "#b87a98", "#f0b090", "#f8d8a8") + clouds(81, 12, 60, 320, cols=("#e89aa0", "#a86a90", "#f4c0a0")) + hill(560, "#6a5a68", 82, 18)
    b += mill(1330, 640, .55) + hill(640, "#4e5a3c", 83, 10) + lilac(190, 810, 1.6, 84) + wattle(280, 760, 815, 90, 85) + gate(880, 815, 1.25) + wattle(980, 1600, 815, 90, 86)
    b += hill(815, "#3e482e", 87, 6) + anna(720, 850, 1.55, 1, "front") + poet(990, 852, 1.5, -1) + meadow(88, 835, 895, 200)
    return b


def mezzanine():
    b = sky("#90b0d0", "#d8e0d8", "#f0dcb0") + clouds(91, 9, 40, 200, cols=("#ffffff", "#e4e8ec")) + hill(560, "#7a9050", 92, 16) + poplar(130, 650, 1.2, 93) + poplar(1500, 660, 1.3, 94)
    h = rect(-300, -230, 600, 230, "#d8c49a") + poly([(-336, -224), (-200, -310), (200, -310), (336, -224)], "#6a7a6a")
    h += rect(-110, -400, 220, 110, "#d8c49a") + poly([(-140, -396), (0, -470), (140, -396)], "#6a7a6a") + rect(-34, -380, 68, 62, "#3d4a5a", 30, 'stroke="#f4eedc" stroke-width="8"')
    h += "".join(rect(x, -180, 70, 110, "#3d4a5a", 4, 'stroke="#f4eedc" stroke-width="8"') for x in (-260, -150, 80, 190)) + rect(-44, -170, 88, 170, "#5a3a26", 6)
    b += g(h, 860, 670, 1.05) + hill(690, "#a8925c", 95, 8)
    r = R(96)
    for x in (520, 1190):
        b += crown(x, 660, 90, 60, ("#3f6038", "#4f7244"), x, 60) + "".join(circ(x + r.uniform(-80, 80), 660 + r.uniform(-50, 40), 7, "#fbf8ee") for _ in range(34))
    b += wattle(420, 640, 730, 60, 97) + wattle(1100, 1320, 730, 60, 98)
    b += horse(450, 850, .95, 1, "#8a7a66", True) + cart(230, 855, 1.15) + muzhik(720, 865, 1.4, 1, "#8a3e34", "out", "cap", "alyokhin") + poet(910, 865, 1.35, 1)
    return b


def marsh():
    b = sky("#7a8498", "#b8b4ac", "#d8c8a0") + clouds(101, 20, 40, 300, cols=("#8a909c", "#a8aaac", "#c8c4bc")) + hill(520, "#7a6a50", 102, 16)
    b += "".join(birch(x, 600 + k % 3 * 14, .6 + (k % 3) * .12, 103 + k, GOLDEN) for k, x in enumerate((90, 230, 330, 1260, 1380, 1520)))
    b += hill(620, "#8a7a3e", 104, 10) + water(660, 240, "#7a8a90", 105, 60)
    r = R(106)
    for _ in range(170):
        x = r.choice((r.uniform(0, 520), r.uniform(1100, 1600)))
        y = r.uniform(690, 900)
        b += path(f"M{x:.0f} {y:.0f} q{r.uniform(-8, 8):.0f} -40 {r.uniform(-24, 24):.0f} {-r.uniform(60, 120):.0f}", "none", r.choice(("#7a6a30", "#9a8434", "#5e5a2c")), 4)
    for x, y, s in ((700, 190, 1.0), (790, 150, .8), (880, 205, .9), (960, 165, .65)):
        b += g(path("M-44 -6 Q-18 -30 0 0 Q18 -30 44 -6 Q18 -14 0 10 Q-18 -14 -44 -6 Z", "#3a3438"), x, y, s)
    b += path("M430 900 C520 760 900 740 1060 900 Z", "#6a5a30") + poet(760, 835, 1.45, 1, "up", "#4a4a3a", hat="cap") + line(838, 500, 1010, 370, "#2a1e18", 11) + line(832, 505, 872, 474, "#6a4a30", 18) + dog(930, 845, 1.2, "#8a5a34", 1, "up")
    return b


def gramophone():
    out = sky("#a8c0d4", "#e8d8b0") + hill(330, "#8a8a50", 111, 16) + iron_house(300, 420, .6)
    b = room("#8a6a50", "#5a3e2a") + "".join(line(0, y, W, y, "#5a4030", 6, op(.45)) for y in range(70, 660, 92))
    b += window(120, 120, 340, 300, out, curtain="#a8423a") + table(900, 850, 1.8, "#d8ccb0", 300)
    gm = rect(-90, -60, 180, 60, "#5a2e1c", 6) + rect(-100, -68, 200, 14, "#7a4428", 4) + ell(-10, -70, 66, 14, "#1c1a1e") + ell(-10, -70, 18, 5, "#a8423a")
    gm += path("M40 -74 C70 -130 40 -170 60 -200", "none", GOLD, 14) + path("M50 -196 C40 -260 90 -330 200 -350 C230 -300 220 -200 110 -160 Z", "#c79a4a") + ell(196, -268, 46, 92, "#8a6420", 'transform="rotate(34 196 -268)"')
    b += g(gm, 880, 668, 1.25) + seated(1290, 850, 1.7, -1, "peasant", "#7a4a38", "#3e3a36", "pipe", "closed", None, "#2e2420")
    for x, y, s in ((1140, 250, 1.0), (1240, 170, .8), (1050, 130, .65)):
        b += g(ell(0, 0, 18, 13, CREAM) + line(16, -2, 16, -66, CREAM, 6) + path("M16 -66 q30 8 26 40", "none", CREAM, 6), x, y, s)
    b += sack(520, 780, 1.6) + ell(560, 830, 120, 80, "#a8946a") + ell(400, 848, 90, 60, "#94825c")
    return b


def harbour():
    b = sky("#5c6478", "#9aa0a8", "#d0c4b0") + clouds(121, 20, 30, 300, cols=("#6a7284", "#8a909c", "#b8b8b4"))
    r = R(122)
    for k in range(18):
        x, h, w = k * 92 - 20, r.uniform(70, 170), r.uniform(56, 90)
        b += rect(x, 500 - h, w, h, "#5a5660") + (poly([(x, 500 - h), (x + w / 2, 500 - h - 40), (x + w, 500 - h)], "#5a5660") if k % 3 == 0 else "")
    b += rect(250, 190, 62, 310, "#56525c") + circ(281, 250, 22, "#d8d0b8") + poly([(244, 192), (281, 110), (318, 192)], "#56525c") + water(500, 400, "#5c6c80", 123, 110)
    ship = path("M-300 -90 L300 -90 L250 20 L-250 20 Z", "#2a2a32") + rect(-300, -90, 600, 20, "#8a2c28") + rect(-110, -170, 200, 80, "#cfc8ba") + rect(-30, -240, 44, 70, "#2a2a32") + rect(-30, -240, 44, 16, "#8a2c28")
    ship += line(190, -90, 190, -370, "#2a2a32", 9) + path("M194 -368 C240 -386 280 -350 330 -364 L330 -282 C280 -268 240 -304 194 -286 Z", "#c8352c") + line(-210, -90, -210, -300, "#2a2a32", 9)
    ship += "".join(circ(-32 + 6 * k, -270 - 24 * k, 20 + 7 * k, "#c8c4c0", op(f"{.75 - .12 * k:.2f}")) for k in range(5)) + "".join(circ(x, -40, 9, "#e8c878") for x in range(-200, 220, 70))
    b += g(ship, 1050, 620, 1.05) + rect(0, 740, 700, 160, "#6a5a4c") + rect(0, 740, 700, 18, "#85725e") + "".join(rect(x, 700, 30, 60, "#3a3028", 8) for x in (80, 380, 660))
    b += anna(500, 790, 1.75, 1, "down", "#3a4460", "#7a6a7a")
    return b


def lilac_night():
    b = sky("#0e1838", "#2c3a6c", "#6a6488") + stars(131) + moon(1200, 180, 58) + hill(550, "#24303c", 132, 18) + mill(330, 620, .5) + hill(630, "#223226", 133, 10)
    b += wattle(0, 620, 800, 100, 134) + wattle(900, 1600, 800, 100, 135) + gate(760, 805, 1.3) + lilac(230, 830, 1.9, 136) + lilac(1420, 830, 1.8, 137)
    b += hill(815, "#1c281c", 138, 6) + poet(980, 860, 1.5, -1, "down", "#4a3a2c", walk=True) + ell(930, 660, 52, 80, "#8a6a44") + ell(930, 610, 40, 30, "#e0d4bc")
    b += g(girl(0, 0, 1.0), 760, 830, 1.35, e=op(.34)) + fireflies(139, 320, 640, 520, 740, 18)
    return b


PICTURES = {"01_radovo": radovo, "02_road": moon_road, "03_mill": mill_night, "04_cape": cape_gate, "05_orchard": orchard, "06_porch": porch,
            "07_sickbed": sickbed, "08_dawn": white_dawn, "09_house": mezzanine, "10_marsh": marsh, "11_gramophone": gramophone, "12_harbour": harbour, "13_lilac": lilac_night}


def cover(title, author, sub, size):
    """3000x3000: the girl in the white cape at the wicket gate, lilac and a golden moon."""
    b = vgrad(0, 0, 3000, 3000, "#141c42", "#34457c", "#8a6c94", "#e0a890") + stars(141, 160, 1200, 3000) + moon(2320, 1360, 150)
    b += hill(2150, "#3c3c58", 142, 30, 3000, 3000) + "".join(poplar(x, 2220, s, k) for k, (x, s) in enumerate(((620, 1.7), (760, 1.3), (2250, 1.5)))) + hill(2350, "#2e3e30", 143, 20, 3000, 3000)
    b += lilac(330, 2830, 4.2, 144) + lilac(2700, 2830, 3.9, 145) + wattle(0, 1200, 2700, 260, 146) + wattle(1840, 3000, 2700, 260, 147) + gate(1520, 2710, 3.6)
    b += hill(2710, "#27331f", 148, 10, 3000, 3000) + girl(1500, 2870, 4.4) + meadow(149, 2740, 2990, 420, 3000, 2.4)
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
    for fn, a in (("cover", ("Anna Snegina", "SERGEI YESENIN", "A POEM · 1925", 340)), ("cover_ru", ("Анна Снегина", "СЕРГЕЙ ЕСЕНИН", "ПОЭМА · 1925", 340))):
        _ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")

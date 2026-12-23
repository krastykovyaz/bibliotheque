#!/usr/bin/env python3
"""The illustrations of Poor Liza: art/*.svg (1600x900) and the two covers (3000x3000). The fields under the Simonov monastery near Moscow in the
1790s. Liza has fair hair and wears a red sarafan; Erast is brown-haired, in a blue frock coat and a three-cornered hat. Run in this folder."""
from art_base import *
from art_base import _ids

HAIR = "#d9b46a"
RED, BLUE = "#9c3f38", "#2f4a78"
OAK = ("#2f4730", "#3d5838", "#263a2a")
BIRCH = ("#7f9a52", "#95ad62", "#6b8646")


def moon(x, y, r=46):
    return glow(x, y, r * 7, "#cfe0f0", .45) + circ(x, y, r, "#f1f0de") + circ(x - 12, y - 8, r * .2, "#d9dbcd") + circ(x + 14, y + 12, r * .14, "#d9dbcd")


def stars(seed, n=90, h=420, w=W):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, h), r.uniform(1, 2.6), "#f3ecd0", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(n))


def lily(x, y, s=1.0, flip=1):
    """A spray of lily of the valley."""
    b = path("M0 0 C-18 -20 -22 -50 -10 -70 C-2 -48 4 -24 0 0 Z", "#4f7a3a") + path("M0 0 C20 -18 30 -46 22 -66 C8 -46 0 -24 0 0 Z", "#5f8a46")
    b += path("M0 0 C2 -40 12 -68 38 -76", "none", "#4f7a3a", 3)
    b += "".join(circ(a, c, 5.5, "#fbf8ee") + circ(a + 1, c + 4, 2, "#d8d8c4") for a, c in ((7, -44), (13, -58), (22, -66), (31, -68), (40, -70)))
    return g(b, x, y, s, flip)


def meadow(seed, y0, y1, n=260, w=W, k=1.0):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(0, w), r.uniform(y0, y1)
        out += line(x, y, x + r.uniform(-5, 5), y - r.uniform(8, 18) * k, "#4f6c3a", 2 * k) + circ(x, y - 16 * k, r.uniform(2, 4) * k, r.choice(("#f4efdc", "#f0d060", "#c8647a", "#8aa0d8")))
    return out


def birch(x, y, s=1.0, seed=1):
    b = path("M-11 0 L-5 -300 L6 -300 L13 0 Z", "#e8e4d8")
    r = R(seed)
    b += "".join(line(-8, (a := -r.uniform(14, 280)), r.uniform(-1, 7), a - 2, "#3a3630", 3) for _ in range(16))
    b += crown(0, -330, 88, 120, BIRCH, seed, 80) + crown(-40, -240, 40, 50, BIRCH, seed + 3, 18)
    return g(b, x, y, s)


def oak(x, y, s=1.0, seed=7, cols=OAK):
    b = path("M-40 0 C-18 -60 -30 -140 -20 -230 L24 -228 C20 -150 24 -60 52 0 Z", "#3a2c22")
    b += path("M-6 -180 C-60 -240 -120 -250 -180 -280 M6 -200 C70 -260 130 -260 190 -300 M2 -210 C-10 -290 -30 -330 -40 -390", "none", "#3a2c22", 18)
    b += crown(0, -350, 270, 140, cols, seed, 150) + crown(-170, -290, 120, 76, cols, seed + 1, 45) + crown(180, -310, 130, 84, cols, seed + 2, 45)
    return g(b, x, y, s)


def dome(x, y, s=1.0):
    return g(rect(-16, -30, 32, 34, "#e8e2d2") + path("M-20 -30 C-40 -58 -14 -66 0 -92 C14 -66 40 -58 20 -30 Z", "#d9a93a") + line(0, -92, 0, -114, "#d9a93a", 4) + line(-9, -106, 9, -106, "#d9a93a", 4), x, y, s)


def monastery(x, y, s=1.0, wall="#e3dccb", roof="#4a4a52"):
    b = rect(-300, -90, 600, 90, wall) + "".join(rect(a, -104, 16, 16, wall) for a in range(-296, 290, 34))
    b += rect(-110, -220, 190, 140, "#efe9da") + dome(-70, -220, 1.0) + dome(-15, -250, 1.5) + rect(-31, -250, 32, 34, "#efe9da") + dome(42, -220, 1.0)
    b += rect(120, -270, 52, 190, "#efe9da") + rect(134, -250, 24, 36, "#4a4650", 12) + dome(146, -270, 1.1)
    for a, h in ((-300, 170), (-190, 130), (230, 140), (300, 180)):
        b += rect(a - 30, -h, 60, h, wall) + poly([(a - 38, -h), (a, -h - 110), (a + 38, -h)], roof) + rect(a - 6, -h + 24, 12, 28, "#4a4650", 6)
    return g(b, x, y, s)


def moscow(y, seed=3, col="#8a7486", x0=40, x1=700):
    r = R(seed)
    out = ""
    for _ in range(70):
        x, h, w = r.uniform(x0, x1), r.uniform(14, 52), r.uniform(18, 46)
        out += rect(x, y - h, w, h + 8, col)
        if r.random() < .3:
            out += dome(x + w / 2, y - h, r.uniform(.22, .42))
    return out


def river(y, h, col="#8fb0c4", seed=9, n=60, w=W):
    r = R(seed)
    out = rect(0, y, w, h, col)
    for _ in range(n):
        a, c = r.uniform(0, w), r.uniform(y + 10, y + h - 6)
        out += line(a, c, a + r.uniform(30, 110), c, "#e8eef0", 3, op(f"{r.uniform(.25, .6):.2f}"))
    return out


def hut(x, y, s=1.0, lit=False):
    b = rect(-200, -190, 400, 190, "#8a6440") + "".join(line(-200, a, 200, a, "#5a3e26", 5) for a in range(-168, 0, 28))
    b += poly([(-240, -184), (0, -340), (240, -184)], "#a8894c") + "".join(line(a, -200 - (240 - abs(a)) * .5, a * 1.12, -188, "#7a6030", 4) for a in range(-180, 200, 36))
    b += rect(-130, -130, 110, 80, "#ffd58a" if lit else "#2e3440", e='stroke="#e8dcc0" stroke-width="10"') + line(-75, -130, -75, -50, "#e8dcc0", 6)
    b += rect(70, -140, 80, 140, "#4a2e1e")
    return g(b, x, y, s)


def liza(x, y, s=1.0, flip=1, arm="down", dress=RED, flowers=False):
    b = woman(0, 0, 1.0, 1, dress, "#f2ead8", None, HAIR, arm if arm != "tray" else "down")
    b += path("M-24 -222 C-12 -234 16 -234 28 -220 L26 -196 L-24 -196 Z", "#f2ead8") + circ(13, -261, 2.8, "#3a5a9a")
    if flowers:
        b += lily(20, -126, .95)
    return g(b, x, y, s, flip)


def mother(x, y, s=1.0, flip=1):
    return woman(x, y, s, flip, "#4a4a5a", "#b9b2a4", "#d8d2c4", "#b7b6b0", "down", True)


def erast(x, y, s=1.0, flip=1, arm="down", walk=False, hat=True, coat=BLUE):
    b = man(0, 0, 1.0, 1, "nikolai", coat, "#d8cdb4", "#1d1a1c", arm, None, None, True, walk, shirt="#f4efe2")
    if hat:
        b += path("M-34 -250 Q5 -290 46 -250 Q26 -256 6 -252 Q-14 -256 -34 -250 Z", "#1c1a1e") + line(-30, -251, 42, -251, GOLD, 3)
    return g(b, x, y, s, flip)


def sky(*c):
    return vgrad(0, 0, W, H, *c)


# ---------------------------------------------------------------- pictures
def the_monastery():
    b = sky("#5a6c98", "#d99a80", "#f3cf98") + clouds(11, 10, 40, 250, cols=("#e8b7a0", "#b7889a", "#f3d0b0"))
    b += hill(450, "#8a8a9a", 12, 16) + moscow(455, 3) + river(470, 120, "#9ab4c4", 9, 34)
    b += hill(600, "#6f7c48", 13, 20) + monastery(1150, 610, 1.0) + birch(190, 800, 1.2, 4) + birch(320, 790, .9, 5) + hill(760, "#55682f", 14, 20) + meadow(15, 770, 895)
    return b


def the_hut():
    b = sky("#7aa6cc", "#cfe0e0", "#f0e6c4") + clouds(21, 9, 40, 220, cols=("#ffffff", "#e8eef2")) + hill(590, "#7d8c54", 22, 20) + monastery(1350, 590, .42)
    b += hill(660, "#63793a", 23, 14) + birch(170, 700, 1.1, 24) + birch(330, 690, .85, 25) + birch(1430, 720, 1.2, 26) + hut(780, 730, 1.25)
    b += meadow(27, 740, 895, 420) + mother(560, 820, 1.0) + liza(1100, 830, 1.05, -1, flowers=True)
    return b


def lilies():
    b = sky("#8fb0d0", "#e8d8c0") + moscow(420, 31, "#b09aa0", 0, 1600)
    for x, c, h in ((-20, "#c98f6a", 400), (330, "#d9c59a", 340), (900, "#b9a0a0", 380), (1260, "#c9b070", 430)):
        b += rect(x, 640 - h, 320, h, c) + poly([(x - 14, 642 - h), (x + 40, 592 - h), (x + 280, 592 - h), (x + 334, 642 - h)], "#7a4436")
        b += "".join(rect(x + 36 + k * 96, 670 - h + j * 110, 52, 70, "#3d4a5a", 4, 'stroke="#efe6d2" stroke-width="6"') for k in range(3) for j in range(2))
    b += rect(0, 640, W, 260, "#9a8a78") + "".join(ell(R(k).uniform(0, W), R(k + 99).uniform(660, 890), 34, 11, "#85766a") for k in range(70))
    b += liza(640, 850, 1.45, 1, flowers=True) + erast(960, 850, 1.45, -1, "front")
    b += rect(540, 800, 62, 40, "#a8824a", 8) + lily(552, 806, .7, -1) + lily(580, 806, .8)
    return b


def milk():
    b = sky("#7a8ab4", "#e0a888", "#f0cc98") + hill(620, "#6d7a44", 41, 16) + birch(1420, 730, 1.15, 42) + hill(720, "#55682f", 43, 10)
    b += hut(520, 790, 1.7) + rect(300, 560, 200, 150, "#3a2a20", e='stroke="#e8dcc0" stroke-width="14"')
    b += g(circ(0, 0, 34, SKIN) + path("M-34 4 C-44 -44 30 -52 36 -12 C10 -22 -8 -10 -8 26 Z", HAIR) + circ(16, -6, 3.6, "#3a5a9a") + path("M10 16 q8 4 14 -2", "none", "#a0503e", 4) + path("M-30 34 C-20 24 30 24 40 44 L46 90 L-46 90 Z", "#f2ead8"), 380, 620)
    b += path("M400 660 L480 650 L566 632", "none", "#f2ead8", 24) + circ(574, 630, 14, SKIN) + glass(590, 640, 1.3)
    b += erast(800, 850, 1.4, -1, "front") + meadow(44, 790, 895, 200) + mother(150, 860, 1.15)
    return b


def boat():
    b = sky("#8c9ec8", "#e8b8a0", "#f8e0b0") + circ(1180, 300, 66, "#fbe8b0") + glow(1180, 300, 420, "#ffe0a0", .6)
    b += hill(390, "#7c8a80", 51, 16) + monastery(330, 410, .55) + river(420, 330, "#93b0c0", 52, 90)
    b += g(path("M-200 -46 C-150 30 150 30 210 -56 C90 -26 -100 -26 -200 -46 Z", "#6a4428") + path("M-190 -40 C-90 -20 90 -20 200 -48", "none", "#c79a4a", 6), 1010, 650)
    b += erast(1010, 626, .95, -1, "out") + line(950, 540, 1150, 690, "#4a3220", 9) + ell(1160, 698, 34, 11, "#4a3220")
    b += path("M0 680 C220 650 420 700 640 790 L700 900 L0 900 Z", "#5d7038") + meadow(53, 720, 895, 220, 620) + birch(110, 770, 1.15, 54)
    b += liza(420, 800, 1.3, 1)
    return b


def oaks_moon():
    b = sky("#0e1636", "#26396a", "#566a8c") + stars(61) + moon(830, 180, 56) + hill(560, "#1a2630", 62, 16) + monastery(820, 570, .45, "#7c86a0", "#262c40")
    b += hill(620, "#1f3028", 63, 10) + ell(900, 770, 560, 110, "#2a4468") + "".join(line(820 - k * 6, 700 + k * 24, 880 + k * 6, 700 + k * 24, "#e8ecd8", 4, op(.55)) for k in range(6))
    b += oak(200, 800, 1.45, 64) + oak(1460, 760, 1.25, 65) + path("M0 800 C300 760 500 830 640 900 L0 900 Z", "#182820")
    b += liza(420, 830, 1.2, 1) + erast(545, 830, 1.2, -1, "front", hat=False)
    return b


def pond_evening():
    b = sky("#4a4a78", "#b07880", "#e8a878") + hill(540, "#3e4a44", 71, 20) + monastery(300, 545, .5, "#a89aa0", "#3a3444")
    b += hill(610, "#3f5434", 72, 14) + ell(1120, 740, 520, 100, "#6a6488") + "".join(line(900 + k * 60, 710 + k * 14, 990 + k * 60, 710 + k * 14, "#f0c8a8", 4, op(.6)) for k in range(6))
    b += oak(340, 820, 1.5, 73) + meadow(74, 800, 895, 160) + rect(470, 786, 330, 34, "#5a4230", 16)
    b += lady_sit(560, 830, 1.35, 1, RED, HAIR) + path("M558 560 q-4 14 2 16", "none", "#cfe0f0", 6) + seated(770, 832, 1.3, -1, "nikolai", BLUE, "#d8cdb4", "up", slippers="#1d1a1c")
    return b


def lady_sit(x, y, s=1.0, flip=1, dress=RED, hair=HAIR):
    b = path("M-34 -96 L44 -100 C70 -96 82 -50 92 0 L14 0 C16 -44 4 -66 -30 -68 Z", dress)
    b += path("M-24 -190 C-10 -206 16 -206 28 -188 L34 -92 L-32 -92 Z", dress) + path("M-24 -190 C-10 -204 16 -204 28 -188 L26 -166 L-24 -166 Z", "#f2ead8")
    b += path("M-14 -234 C-40 -224 -40 -200 -30 -150", "none", hair, 16)
    b += circ(2, -224, 23, SKIN) + circ(24, -221, 4, SKIN) + circ(13, -228, 2.6, "#3a5a9a") + path("M12 -211 q6 -3 11 1", "none", "#a0503e", 3)
    b += path("M-22 -222 C-26 -258 26 -260 27 -236 C8 -236 -8 -230 -8 -208 Z", hair)
    b += path("M0 -180 L14 -134 L58 -126", "none", INK, 21, op(.25)) + path("M0 -180 L14 -134 L58 -126", "none", dress, 17) + circ(60, -126, 10, SKIN)
    return g(b, x, y, s, flip)


def storm():
    b = sky("#0c0e1c", "#262a44", "#3c4052") + clouds(81, 34, 0, 330, cols=("#1e2234", "#2c3248", "#161a28"))
    bolt = "M1080 0 L1010 210 L1080 215 L975 440 L1025 445 L950 600"
    b += glow(1030, 250, 520, "#d8e4ff", .45) + path(bolt, "none", "#f4f6ff", 9) + path("M1035 330 L1130 430 L1115 500", "none", "#f4f6ff", 5)
    b += hill(640, "#1a241e", 82, 16) + hut(1340, 690, .65, True) + oak(260, 800, 1.35, 83, ("#16241c", "#1f3024", "#101c16"))
    b += hill(770, "#141c16", 84, 10) + liza(680, 840, 1.3, 1) + erast(800, 840, 1.3, -1, "front", hat=False) + rain(85, 560)
    return b


def farewell():
    b = sky("#5a5c90", "#c85a58", "#f0a060", "#f8d490") + clouds(91, 14, 60, 340, cols=("#d8707a", "#9a5a80", "#f0a080"))
    b += circ(1260, 560, 90, "#fbe0a0") + glow(1260, 560, 480, "#ffd080", .6) + hill(580, "#6a4a48", 92, 16) + hill(660, "#4a3e30", 93, 12)
    b += path("M900 660 L960 660 L760 900 L420 900 Z", "#8a6a4a") + erast(1100, 700, .62, 1, "down", True, coat="#1e2c48") + oak(250, 830, 1.5, 94, ("#3a3a28", "#4a4830", "#2c3022"))
    k = g(path("M-30 -100 L40 -104 C60 -60 80 -20 100 0 L-90 0 C-60 -20 -50 -60 -30 -100 Z", RED) + path("M-24 -180 C-8 -196 22 -194 32 -176 L38 -98 L-30 -96 Z", RED)
          + path("M-12 -220 C-44 -206 -40 -180 -36 -130", "none", HAIR, 16) + circ(8, -212, 23, SKIN) + path("M-16 -208 C-20 -246 34 -248 34 -222 C14 -224 0 -216 0 -196 Z", HAIR)
          + path("M14 -214 q6 4 12 0", "none", INK, 3) + path("M4 -170 L40 -190 L86 -232", "none", RED, 17) + circ(90, -236, 11, SKIN), 600, 850, 1.3)
    return b + k + meadow(95, 830, 895, 150)


def carriage():
    b = sky("#8a98b4", "#d8ccbc")
    b += rect(820, 110, 800, 530, "#d9c08a") + poly([(790, 112), (890, 40), (1600, 40), (1600, 112)], "#6a4a3a") + "".join(rect(880 + k * 130, 160 + j * 170, 66, 110, "#3d4a5a", 4, 'stroke="#f4eedc" stroke-width="8"') for k in range(5) for j in range(2))
    b += rect(1180, 470, 110, 170, "#4a2e1e", 40) + "".join(rect(a, 440, 22, 200, "#f4eedc") for a in (1150, 1300)) + rect(-20, 260, 760, 380, "#b89a92") + "".join(rect(40 + k * 140, 330, 70, 120, "#3d4a5a", 4) for k in range(5))
    b += rect(0, 640, W, 260, "#8a7c70") + "".join(ell(R(k).uniform(0, W), R(k + 7).uniform(660, 890), 34, 11, "#776a60") for k in range(80))
    b += horse(850, 800, 1.0, 1, "#4c3326", False) + horse(890, 815, 1.0, 1, "#6a4a34", False)
    c = path("M-170 -230 C-190 -110 -150 -80 -100 -80 L90 -80 C150 -90 160 -160 150 -240 C60 -270 -90 -270 -170 -230 Z", "#24304a", GOLD, 7) + rect(-90, -222, 130, 80, "#a8b8c8", 18, 'stroke="#c79a4a" stroke-width="7"')
    c += g(head("nikolai", 0, 0), -30, -176, 1.0) + rect(-60, -156, 66, 14, BLUE)
    for a, rr in ((-120, 70), (110, 56)):
        c += circ(a, -rr, rr, "none", 'stroke="#2a1c12" stroke-width="12"') + "".join(line(a, -rr, a + rr * math.cos(k), -rr + rr * math.sin(k), "#2a1c12", 5) for k in (0, .8, 1.6, 2.4, 3.14, 3.9, 4.7, 5.5))
    b += line(540, 720, 790, 690, "#2a1c12", 10) + g(c, 430, 830, 1.15)
    b += liza(1380, 860, 1.4, -1, "tray")
    return b


def grave():
    b = sky("#8a98b0", "#c8c0b8", "#e8d8b8") + hill(540, "#7a8478", 111, 16) + monastery(1240, 545, .55, "#d8d4cc", "#4a4a56")
    b += hill(620, "#687048", 112, 14) + ell(1050, 750, 600, 105, "#7890a0") + "".join(line(720 + k * 110, 720 + k % 3 * 26, 800 + k * 110, 720 + k % 3 * 26, "#e8eef0", 4, op(.6)) for k in range(6))
    b += oak(330, 810, 1.55, 113) + path("M330 830 C420 786 620 786 720 830 Z", "#566038")
    b += g(rect(-11, -190, 22, 190, "#7a5a38") + rect(-60, -156, 120, 20, "#7a5a38") + line(-30, -76, 30, -52, "#7a5a38", 14), 530, 815)
    b += lily(480, 822, 1.0, -1) + lily(585, 826, 1.1) + meadow(114, 820, 895, 180) + leaves(115, 100, 900, 320, 880, 36)
    return b


def leaves(seed, x0, x1, y0, y1, n, cols=("#a8752c", "#b8913a", "#8a5d28"), k=1.0):
    r = R(seed)
    return "".join(g(path("M0 -9 L4 -3 L11 -5 L7 2 L10 8 L1 5 L-2 10 L-3 3 L-11 1 L-4 -2 Z", r.choice(cols)), r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(.6, 1.5) * k) for _ in range(n))


PICTURES = {"01_monastery": the_monastery, "02_hut": the_hut, "03_lilies": lilies, "04_milk": milk, "05_boat": boat, "06_oaks": oaks_moon,
            "07_pond": pond_evening, "08_storm": storm, "09_farewell": farewell, "10_carriage": carriage, "11_grave": grave}


def cover(title, author, sub, size):
    """3000x3000: Liza with lilies of the valley on the river bank, the monastery beyond."""
    b = vgrad(0, 0, 3000, 3000, "#16203e", "#3a4a78", "#c07c78", "#f0c088") + stars(121, 160, 1100, 3000) + glow(2200, 1900, 800, "#ffe0a0", .6) + circ(2200, 1900, 130, "#fbe8b8")
    b += hill(2050, "#6a5a70", 122, 30, 3000, 3000) + monastery(1960, 2080, 1.6, "#e8dccc", "#3a3448") + rect(0, 2110, 3000, 330, "#8c8ca8")
    r = R(123)
    b += "".join(line(a := r.uniform(0, 3000), c := r.uniform(2130, 2420), a + r.uniform(60, 220), c, "#f4d8c0", 7, op(f"{r.uniform(.25, .65):.2f}")) for _ in range(80))
    b += path("M0 2350 C600 2290 1500 2430 3000 2620 L3000 3000 L0 3000 Z", "#3c4a2a") + birch(330, 2760, 3.5, 124) + birch(2740, 2860, 2.6, 125)
    b += meadow(126, 2460, 2990, 700, 3000, 2.4) + liza(1330, 2850, 3.7, 1, flowers=True)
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
    for fn, a in (("cover", ("Poor Liza", "NIKOLAI KARAMZIN", "A TALE · 1792", 400)), ("cover_ru", ("Бедная Лиза", "НИКОЛАЙ КАРАМЗИН", "ПОВЕСТЬ · 1792", 340))):
        _ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")

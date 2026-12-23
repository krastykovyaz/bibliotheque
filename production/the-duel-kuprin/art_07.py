"""The Duel, chapters XVI-XVII: the cutting, the night walk, Khlebnikov, the narcissi."""
from cast import *

NIGHT_TOP, NIGHT_BOT = "#0a0e26", "#27305a"


def shadow(x, y, rx, o=.35): return ell(x, y, rx, rx * .14, "#000", op(o))
def moon(x, y, r=46, o=.55):
    return glow(x, y, r * 6, "#b8c8ee", o * .5) + glow(x, y, r * 3, "#dce6ff", o * .6) + circ(x, y, r, "#f3f1e4") + circ(x - r * .3, y - r * .1, r * .22, "#e0ddcc", op(.6)) + circ(x + r * .25, y + r * .3, r * .16, "#e0ddcc", op(.6))
def night_sky(seed, n=60, h=560, moon_at=None):
    b = starsky(seed, n, h, NIGHT_TOP, NIGHT_BOT)
    r = R(seed + 9)
    for _ in range(5):
        b += ell(r.uniform(100, 1500), r.uniform(80, 360), r.uniform(120, 260), r.uniform(14, 26), "#7a88b8", op(.22))
    if moon_at: b += moon(*moon_at)
    return b
def poplar(x, base, h, col=("#2f4634", "#3a5440")):
    r = R(int(x) + int(h))
    b = rect(x - 4, base - h * .2, 8, h * .2, "#2a1c14")
    for i in range(7):
        t = i / 6
        b += ell(x + r.uniform(-6, 6), base - h * (.28 + .66 * t), h * (.08 - .035 * t), h * .12, r.choice(col))
    return b
def acacia(x, base, h, bloom="#f2f0e4", leaf=("#3a5440", "#2f4634")):
    r = R(int(x) + 7)
    b = path(f"M{x-10} {base} L{x-4} {base-h*.5:.0f} L{x+6} {base-h*.5:.0f} L{x+12} {base} Z", "#1e1612")
    for _ in range(18):
        b += ell(x + r.uniform(-.3, .3) * h, base - h * .66 + r.uniform(-.2, .2) * h, r.uniform(.08, .15) * h, r.uniform(.06, .1) * h, r.choice(leaf))
    for _ in range(26):
        b += circ(x + r.uniform(-.34, .34) * h, base - h * .66 + r.uniform(-.24, .24) * h, r.uniform(3, 7), bloom, op(f"{r.uniform(.6, 1):.2f}"))
    return b
def hand_cap(x, y, s, flip, tall=.98):
    return ell(x + 24 * s * flip, y - 140 * s, 16 * s, 8 * s, GREEN2) + rect(x + 24 * s * flip - 16 * s, y - 138 * s, 32 * s, 4 * s, RED)
def greatcoat(x, y, s=1.0, flip=1, col="#4a4c42"):
    """A greatcoat thrown over the shoulders (shape over man at x,y; shoulders ~ y-260*s)."""
    sh = -256
    return g(path(f"M-40 {sh+4} C-20 {sh-14} 30 {sh-14} 52 {sh+6} C64 {sh+60} 62 {sh+120} 66 {sh+170} L-52 {sh+170} C-50 {sh+110} -52 {sh+50} -40 {sh+4} Z", col, e=op(.96)), x, y, s, flip)
def lying_man(x, y, s=1.0, coat=GREEN, flip=1):
    b = ell(60, -26, 120, 30, coat) + ell(200, -22, 90, 22, TROUS) + ell(296, -14, 24, 12, INK) + ell(-62, -28, 40, 28, "#6a4a30") + circ(-98, -30, 26, "#6a4a30") + rect(-20, -44, 60, 12, "#00000030")
    b += path("M20 -48 q40 -30 80 -4", "none", coat, 24)
    return g(b, x, y, s, flip)
def tent(x, y, w, h, lit="#dcdfe6", dark="#8a91a8"):
    return path(f"M{x-w/2:.0f} {y:.0f} L{x:.0f} {y-h:.0f} L{x+w/2:.0f} {y:.0f} Z", lit) + path(f"M{x:.0f} {y-h:.0f} L{x+w/2:.0f} {y:.0f} L{x+w*.12:.0f} {y:.0f} Z", dark)
def pole(x, y, h): return line(x, y, x, y - h, "#2a2222", 5) + line(x - 22, y - h + 14, x + 22, y - h + 14, "#2a2222", 4)


# ============================================================ 16a
def p16a():
    b = vgrad(0, 0, W, 560, "#8a8f98", "#b2b3b0", "#c9c5b8")
    r = R(3)
    for _ in range(8): b += ell(r.uniform(0, 1600), r.uniform(40, 300), r.uniform(160, 300), r.uniform(18, 34), "#6c727c", op(.35))
    b += rect(0, 400, W, 200, "#9a9a84") + hill(420, "#8c9078", 4, 14)
    b += "".join(house(x, 440, .26, "#d8d2c0", "#8a4a3a") for x in (1120, 1250, 1400, 1520)) + tree(1320, 450, 90, seed=3)
    b += "".join(pole(x, 440, 70) for x in (200, 420, 640)) + line(200, 380, 640, 380, "#4a4040", 2) + line(640, 378, 1000, 430, "#4a4040", 2)
    # plateau left, cutting falls to the right
    b += path("M-10 900 L-10 585 C200 570 520 575 760 596 C860 606 900 650 940 720 C990 800 1060 860 1140 900 Z", "#6e6a52")
    b += path("M760 596 C860 606 900 650 940 720 C990 800 1060 860 1140 900 L1620 900 L1620 700 C1500 640 1400 610 1300 600 C1100 590 900 590 760 596 Z", "#58553f")
    b += tufts(5, 600, 800, 38, "#7a7a58", 1100)
    b += path("M1300 900 C1200 860 1250 820 1130 790 C1030 765 1090 720 980 700 C920 690 940 650 850 618", "none", "#b8a67e", 26, op(.9))
    b += path("M1300 900 C1200 860 1250 820 1130 790 C1030 765 1090 720 980 700 C920 690 940 650 850 618", "none", "#cdbc92", 12, op(.6))
    b += tufts(7, 610, 700, 14, "#8a8a62", 750)
    b += shadow(690, 592, 70, .3) + nikolaev(690, 592, 1.0, -1, hat=True) + greatcoat(690, 592, 1.0, -1) + cap(690, 592, 1.0, -1, 1.06)
    b += shadow(1000, 722, 60, .3) + romashov(1000, 722, .86, -1, arm2=[(-6, 62), (-6, 112)])
    return svg(b)


# ============================================================ 16b
def p16b():
    b = vgrad(0, 0, W, 420, "#7e8090", "#c8a88a", "#e8c8a0") + ell(1200, 330, 300, 30, "#f0d0a0", op(.5))
    b += rect(0, 380, W, 520, "#587040") + hill(390, "#6c7c58", 8, 8)
    for i, x in enumerate((520, 640, 720, 830, 930, 1040, 1150)):
        b += house(x, 400, .17, "#f2ece0", "#a8503a")
    b += tree(1260, 404, 70, seed=2) + tree(430, 404, 60, seed=5)
    # rows of beet
    vx, vy = 800, 380
    for x in range(-1600, 3300, 200):
        b += line(vx, vy, x, 900, "#3c5030", 5, op(.55))
    r = R(11)
    for _ in range(340):
        yy = r.uniform(400, 900); t = (yy - 380) / 520
        xx = r.uniform(0, 1600)
        b += ell(xx, yy, 8 + 46 * t * r.uniform(.6, 1), 4 + 20 * t, r.choice(["#4a7438", "#3c6430", "#56823f", "#35582c"]))
    b += path("M1240 900 C1000 820 1250 760 900 700 C700 660 920 620 760 560 C700 530 780 470 800 430", "none", "#b8a070", 70, op(.9))
    b += path("M1240 900 C1000 820 1250 760 900 700 C700 660 920 620 760 560 C700 530 780 470 800 430", "none", "#cdb88a", 30, op(.5))
    b += shadow(740, 750, 60) + nikolaev(740, 750, .72, 1, hat=True) + greatcoat(740, 750, .72, 1) + cap(740, 750, .72, 1, 1.06)
    b += shadow(950, 762, 60) + romashov(950, 762, .72, 1)
    b += ell(800, 880, 900, 80, "#1a2810", op(.3))
    return svg(b)


# ============================================================ 16d
def p16d():
    b = wall("#6a6850", "#5e5c46", "#33221a", 640)
    b += window(1000, 120, 300, 380, ("#2a3258", "#7a6a7a"), rain=False, garden=False, curtain="#4a2a34")
    b += glow(1150, 300, 300, "#b88aa0", .22)
    b += frame(190, 170, 180, 140, "#3a4a44")
    # chair with coat and sabre
    ch = rect(1170, 590, 110, 14, "#2a1a14", 4) + rect(1176, 604, 12, 120, "#2a1a14") + rect(1262, 604, 12, 120, "#2a1a14") + rect(1262, 380, 12, 214, "#2a1a14")
    ch += path("M1180 420 C1150 500 1150 580 1170 650 L1270 650 C1290 580 1280 480 1262 400 Z", "#4c4c40") + path("M1190 430 L1250 430 L1240 480 L1195 480 Z", "#5a5a4a")
    ch += line(1300, 410, 1290, 720, "#1c1c20", 12) + line(1298, 440, 1292, 700, "#9a9aa4", 3) + rect(1286, 396, 22, 20, GOLD, 4)
    b += ch + shadow(1250, 728, 100)
    b += bed(520, 780, 1.45)
    b += lying_man(480, 622, 1.0, GREEN)
    b += path("M450 580 C470 540 520 540 540 584", "none", "#1c1c1c", 4, op(.0))
    b += rect(0, 0, W, H, "#10142e", op(.34)) + glow(1150, 300, 420, "#6a78c0", .2)
    return svg(b)


# ============================================================ 16e
def p16e():
    b = vgrad(0, 0, W, H, "#04060f", "#0c1020", "#070810")
    b += rect(0, 0, W, 740, "#14182a")
    r = R(3)
    # building wall with bricks of light
    b += rect(0, 0, W, 730, "#1c2034") + "".join(rect(x, 0, 3, 730, "#10131f", 0, op(.5)) for x in range(0, W, 120))
    # two lit windows
    for wx, wy, ww, wh in ((600, 190, 260, 250), (980, 230, 220, 210)):
        b += glow(wx + ww / 2, wy + wh / 2, 380, "#ffc873", .38) + rect(wx - 12, wy - 12, ww + 24, wh + 24, "#0e0c12", 4) + vgrad(wx, wy, ww, wh, "#ffd890", "#e8a458")
    b += sliva(740, 438, .62, -1, hat=False) + rect(748, 390, 60, 52, "#e8a458", op(.0))
    b += officer(1080, 440, .5, 1, hair="#2a1c14", moust="#2a1c14", hat=False) + soldier(1140, 440, .46, -1, summer=True, hat=False)
    for wx, wy, ww, wh in ((600, 190, 260, 250), (980, 230, 220, 210)):
        b += line(wx + ww / 2, wy, wx + ww / 2, wy + wh, "#0e0c12", 8) + line(wx, wy + wh * .4, wx + ww, wy + wh * .4, "#0e0c12", 6) + rect(wx - 20, wy + wh + 10, ww + 40, 14, "#0e0c12")
    # porch
    b += rect(260, 440, 240, 290, "#0c0e18") + rect(250, 420, 260, 24, "#2a2230") + rect(300, 460, 140, 270, "#241c18") + glow(370, 560, 140, "#ffc873", .25)
    b += rect(240, 700, 280, 20, "#2a2228") + rect(270, 716, 220, 20, "#241c22")
    # ground
    b += vgrad(0, 730, W, 170, "#1a1822", "#06060a")
    b += path("M600 440 L860 440 L1000 900 L420 900 Z", "#ffc873", op(.1)) + path("M980 440 L1200 440 L1500 900 L1100 900 Z", "#ffc873", op(.08))
    # clutter: barrels, crates, cart, woodpile
    for bx in (1260, 1340):
        b += rect(bx, 640, 70, 90, "#2e2018", 8) + line(bx, 665, bx + 70, 665, "#10101a", 5) + line(bx, 705, bx + 70, 705, "#10101a", 5)
    b += rect(1450, 660, 110, 70, "#33241a") + rect(1470, 610, 90, 50, "#2c2018")
    b += "".join(rect(40 + i * 34, 680 + (i % 2) * 6, 30, 50, "#2a1c14", 4) for i in range(6))
    b += line(980, 780, 1180, 780, "#1a1218", 8) + circ(1000, 800, 34, "#14101a") + circ(1160, 800, 34, "#14101a") + rect(1000, 730, 160, 54, "#241a16")
    b += ell(700, 830, 120, 16, "#2a2a3a", op(.5))
    # Romashov pressed to the wall left of the porch, in greatcoat
    b += shadow(180, 800, 60, .5) + romashov(180, 800, .98, 1, coat="#3a3f3a", arm=[(6, 60), (-2, 110)], arm2=[(-6, 62), (-4, 112)], hat=True)
    b += rect(0, 0, W, H, "#0a0c20", op(.14))
    return svg(b)


# ============================================================ 16f
def p16f():
    b = night_sky(4, 90, 520, (1180, 150, 52))
    b += hill(470, "#10162a", 5, 12) + rect(0, 470, W, 430, "#141a30")
    # far houses
    b += "".join(house(x, 520, .3, "#4a5470", "#1c2a30") for x in (140, 330, 1480))
    # street
    b += path("M0 900 L0 560 L1600 540 L1600 900 Z", "#1a2038")
    b += path("M760 540 L1600 540 L1600 900 L520 900 Z", "#3c4a72")
    b += "".join(ell(560 + (i * 197) % 1000 + (j % 2) * 40, 575 + j * 36, 30 + j * 12, 5 + j * 2, "#5a6a96", op(.5)) for j in range(9) for i in range(5))
    b += path("M0 900 L0 640 C300 600 700 620 900 900 Z", "#05070f")  # black half
    # Nikolaev house
    b += rect(880, 300, 420, 240, "#aeb8cc") + path("M850 304 L1090 190 L1330 304 Z", "#3c6a5c") + path("M1090 190 L1330 304 L1230 304 Z", "#2c5448")
    b += rect(920, 360, 110, 130, "#201a22") + glow(975, 425, 190, "#ffb860", .45) + rect(924, 364, 102, 122, "#e8a050") + path("M924 364 L956 364 L944 486 L924 486 Z", "#8a1c26") + path("M1026 364 L994 364 L1006 486 L1026 486 Z", "#8a1c26")
    b += rect(1160, 360, 90, 130, "#10131f") + circ(1190, 400, 6, "#dfe6ff", op(.6)) + rect(1040, 300, 0, 0, "#000")
    b += rect(870, 530, 440, 20, "#7a8498") + path("M870 548 L1310 548 L1330 580 L850 580 Z", "#2a3250")
    # Nazansky's house, dark window
    b += rect(1360, 380, 240, 160, "#7a869c") + path("M1340 384 L1480 320 L1620 384 Z", "#2a3240") + rect(1420, 420, 70, 90, "#0a0c14") + line(1455, 420, 1455, 510, "#4a5470", 5)
    # fence in the shadow, foreground
    b += rect(0, 580, 760, 14, "#04050b") + "".join(rect(x, 520, 20, 190, "#04050b", 3) + path(f"M{x} 520 L{x+10} 500 L{x+20} 520 Z", "#04050b") for x in range(0, 700, 70))
    b += tree(1500, 630, 260, trunk="#0a0c14", leaf=("#10182a", "#0c1220"), seed=3)
    b += shadow(330, 800, 70, .5) + romashov(330, 800, .95, 1, arm=[(18, 50), (10, 24)], arm2=[(-4, 46), (8, 26)], coat="#2c342e")
    b += poplar(70, 760, 420, ("#0a1020", "#0c1424"))
    return svg(b)


# ============================================================ 16g
def p16g():
    b = night_sky(6, 120, 460, (1230, 130, 56))
    b += hill(430, "#16203a", 3, 14)
    # hillside + cemetery (left)
    b += path("M-10 900 L-10 360 C200 330 500 380 720 470 L820 900 Z", "#2a3a42")
    b += path("M-10 440 C200 410 460 450 640 520 L640 580 L-10 520 Z", "#34464c")
    b += path("M-10 520 L640 580 L660 600 L-10 560 Z", "#c4cad4")  # wall
    r = R(8)
    for i in range(16):
        x = 60 + i * 38 + r.uniform(-10, 10); y = 470 + i * 5 + r.uniform(-8, 8)
        h = r.uniform(26, 46)
        b += rect(x, y - h, 14, h, "#aab0bc", 2) + ell(x + 7, y - h, 7, 6, "#aab0bc") + line(x + 14, y, x + 40, y + 8, "#1a2a30", 5, op(.5))
    b += tufts(9, 480, 560, 30, "#58686a", 700)
    # river and dam
    b += rect(760, 470, 840, 430, "#24345c") + vgrad(760, 470, 840, 430, "#2f4272", "#1a2850")
    b += path("M1100 470 L1160 470 L1400 900 L900 900 Z", "#b8c8e8", op(.28))
    for j in range(30):
        b += ell(1130 + r.uniform(-120, 120) * (1 + j / 20), 480 + j * 13, r.uniform(30, 110), 2.4, "#d8e4ff", op(f"{r.uniform(.2, .6):.2f}"))
    b += path("M640 640 C900 600 1300 590 1620 560 L1620 620 C1300 660 900 690 660 720 Z", "#3a4254") + path("M640 640 C900 600 1300 590 1620 560 L1620 576 C1300 610 900 620 650 660 Z", "#5a6478")
    b += "".join(rect(700 + i * 150, 612 - i * 6, 8, 40, "#1a1c28") for i in range(7))
    # banks and acacia
    b += path("M600 900 L640 700 C900 680 1300 640 1620 620 L1620 900 Z", "#18221e")
    b += acacia(340, 900, 380, seed=1) if False else acacia(300, 900, 380) + acacia(1480, 900, 340) + acacia(1150, 700, 170) + acacia(70, 760, 260)
    b += shadow(900, 740, 40, .5) + romashov(900, 740, .52, 1, coat="#2c342e")
    return svg(b)


# ============================================================ 16h
def p16h():
    b = vgrad(0, 0, W, 560, "#d8c8d0", "#f0d4c4", "#f6e8c8")
    b += glow(800, 300, 800, "#fff2c8", .45)
    # street: low houses, poplars, blossoming trees
    b += rect(0, 380, W, 520, "#d6c4a4") + vgrad(0, 420, W, 480, "#d8c8a8", "#c4b090")
    b += "".join(house(x, 470, .5, c, "#9a7a62") for x, c in ((150, "#efe6d0"), (560, "#e8dcc4"), (980, "#efe6d0"), (1400, "#e6dcc8")))
    b += "".join(poplar(x, 480, 260, ("#7a9a6a", "#8aaa78")) for x in (360, 780, 1200, 1560))
    b += "".join(acacia(x, 500, 150, "#fff8f0", ("#8aaa78", "#7a9a6a")) for x in (30, 700, 1100))
    # followers (to the left): Sixth company small, then mourners
    b += soldiers_row(60, 600, 8, 52, .36, 4, summer=True)
    b += sliva(310, 740, .66, 1, hat=True) + vetkin(400, 750, .64, 1) + lbov(480, 752, .64, 1)
    b += shurochka(570, 760, .66, 1, dress="#7a8aa6") + lady(650, 748, .64, 1, dress="#8a7a9a") + raisa(720, 752, .64, 1, dress="#a2788a")
    # pallbearers: far row, pall, near row
    far = [(860 + i * 78, 690) for i in range(4)]
    near = [(880 + i * 78, 760) for i in range(4)]
    cols = ["#2a1c14", "#c8a870", "#6a4a30", "#16100e"]
    for i, (x, y) in enumerate(far): b += officer(x, y, .55, 1, hair=cols[i], moust=cols[(i + 1) % 4])
    b += path("M850 540 L1230 540 L1250 578 L830 578 Z", "#c89a40") + path("M850 540 L1230 540 L1224 552 L856 552 Z", "#e8c46a") + path("M840 562 L1240 562", "none", "#8a5a1c", 3)
    b += rect(1030, 540, 20, 38, "#8a5a1c", op(.5)) + rect(1000, 553, 80, 10, "#8a5a1c", op(.5))
    for i in range(8): b += circ(900 + i * 38, 538 - (i % 3) * 3, 5, "#6a3a90")
    for i, (x, y) in enumerate(near): b += officer(x, y, .6, 1, hair=cols[3 - i], moust=cols[i])
    b += line(1000, 540, 1200, 540, "#e8c46a", 0)
    b += shadow(1100, 765, 260, .18)
    b += ell(800, 450, 900, 460, "#ffffff", op(.08)) + rect(0, 0, W, H, "#f0d8e0", op(.12))
    return svg(b)


# ============================================================ 16i / 16j
def cutting_night(mode):
    b = night_sky(12 if mode == "lie" else 13, 100, 460, (420 if mode == "lie" else 1240, 130, 50))
    # far moonlit field with tents
    b += rect(0, 420, W, 120, "#2c3858") + glow(800, 440, 700, "#7a8ab8", .18)
    b += "".join(tent(60 + i * 60 + (j % 2) * 30, 440 + j * 10, 40 - j * 3, 34 - j * 3, "#b8c0d4", "#6a7694") for j in range(3) for i in range(26))
    # far slope of the cutting and rails
    b += path("M-10 560 C300 520 700 540 1000 600 C1200 640 1400 660 1610 650 L1610 900 L-10 900 Z", "#1c2a34")
    b += path("M-10 600 C400 560 900 600 1610 660 L1610 700 C1000 640 400 620 -10 650 Z", "#2c3c44", op(.6))
    b += path("M300 900 L700 690 L760 690 L1100 900 Z", "#10161e")
    b += line(560, 700, 330, 900, "#aab8d0", 4, op(.9)) + line(660, 700, 560, 900, "#aab8d0", 4, op(.9)) if False else ""
    b += line(690, 672, 430, 900, "#c0cce4", 4, op(.8)) + line(730, 672, 700, 900, "#c0cce4", 4, op(.8)) + line(760, 672, 960, 900, "#c0cce4", 4, op(.6))
    # ledge foreground
    b += path("M-10 900 L-10 700 C300 650 800 690 1610 740 L1610 900 Z", "#26342c")
    b += tufts(14, 720, 880, 90, "#5a7260", 1600) + "".join(circ(R(i).uniform(0, 1600), R(i + 5).uniform(720, 890), 3, "#d0e0f0", op(.5)) for i in range(60))
    if mode == "lie":
        b += shadow(700, 830, 220, .5) + lying_man(560, 830, 1.15, "#3a443c")
        b += ell(900, 650, 600, 28, "#c8d4f0", op(.05))
    else:
        b += shadow(360, 840, 70, .5) + romashov(360, 840, .98, 1, coat="#3a443c", hat=True, arm=[(24, 64), (50, 90)])
        b += shadow(900, 700, 30, .4) + khlebnikov(900, 700, .55, -1, hat=False, arm2=[(-8, 60), (-6, 118)])
        b += ell(900, 640, 80, 120, "#8a98c0", op(.10))
    return svg(b)


def p16i(): return cutting_night("lie")
def p16j(): return cutting_night("meet")


# ============================================================ 16l
def p16l():
    b = night_sky(15, 110, 420, (320, 120, 48))
    b += rect(0, 400, W, 500, "#2a3a46") + hill(410, "#1c2a38", 7, 10)
    b += path("M980 900 L1000 560 C1250 520 1450 500 1610 440 L1610 900 Z", "#14202a")
    # rows of tents converging
    for row, (y0, k) in enumerate(((500, .5), (580, .7), (680, 1.0), (810, 1.4))):
        for i in range(9):
            x = 60 + i * 170 * k - (row % 2) * 40 * k
            if x > 1000 or x < 0: continue
            b += tent(x, y0 + 40 * k, 150 * k, 120 * k, "#c8d0e0", "#6a7694") + ell(x + 80 * k, y0 + 42 * k, 70 * k, 8 * k, "#0a1018", op(.4))
    b += path("M1280 900 L1110 640 L1150 640 L1500 900 Z", "#34445a", op(.4))
    b += shadow(480, 880, 150, .35)
    b += romashov(430, 880, 1.0, 1, coat="#3a443c") + soldier(640, 880, .96, -1, summer=True, hat=False)
    # far figure on the slope, fists to the sky
    b += romashov(1380, 560, .36, 1, coat="#3a443c", hat=True, arm=[(24, -20), (30, -60)], arm2=[(-4, -20), (6, -64)])
    b += glow(1380, 480, 120, "#8a98c8", .15)
    b += rect(0, 0, W, H, "#0a1030", op(.1))
    return svg(b)


# ============================================================ 17a
def p17a():
    b = wall("#9a9470", "#8c8664", "#4a3022", 650)
    b += window(1040, 110, 340, 380, ("#9ec4e0", "#e8f0e0"), rain=False, seed=7, curtain="#7a8a6a")
    b += glow(1210, 300, 620, "#fff0c0", .35)
    b += frame(200, 170, 170, 130, "#6a5a48")
    b += path("M1060 650 L1360 650 L1500 900 L900 900 Z", "#fff2c8", op(.14))
    b += bed(330, 790, 1.2, "#5a6a58")
    b += table(1100, 640, 330, 170, "#8a6a48")
    b += cup(1050, 636, 1.0) + rect(1150, 610, 70, 20, "#efe9dc")
    b += rect(40, 250, 170, 520, "#4a3024", 4) + rect(60, 280, 130, 480, "#3a261c", 4) + circ(180, 530, 8, GOLD)
    b += shadow(560, 840, 80, .35) + shadow(240, 810, 70, .3)
    b += romashov(780, 840, 1.12, -1, hat=False, arm=[(40, 60), (70, 80)])
    b += khlebnikov(300, 810, 1.1, 1, hat=False, arm2=[(-4, 66), (4, 118)])
    b += ell(320, 590, 14, 11, "#a88aa0", op(.7))
    return svg(b)


# ============================================================ 17b
def p17b():
    b = vgrad(0, 0, W, 600, "#2a2c58", "#9a6a8a", "#e8a070", "#f0c488")
    r = R(5)
    b += "".join(circ(r.uniform(0, 1600), r.uniform(0, 240), r.uniform(1.2, 2.4), "#f4efe0", op(f"{r.uniform(.4, .9):.2f}")) for _ in range(24))
    b += ell(800, 560, 900, 60, "#f6c488", op(.4))
    b += hill(560, "#4a4a62", 2, 20) + hill(600, "#34384a", 5, 18)
    b += rect(0, 620, W, 280, "#2a3228") + vgrad(0, 610, W, 290, "#34402e", "#171d17")
    b += path("M700 900 C720 800 880 760 800 700 C750 660 900 640 860 612 L930 612 C980 650 900 700 960 740 C1040 790 1000 860 1160 900 Z", "#8a7a64", e=op(.75))
    # trees
    for x, h, s in ((120, 760, 1), (360, 700, 2), (1250, 740, 3), (1490, 800, 4)):
        b += tree(x, 760, h * .9, trunk="#14100e", leaf=("#1c2c20", "#223426", "#162418"), seed=s)
    b += "".join(ell(R(i).uniform(0, 1600), R(i + 3).uniform(120, 360), R(i + 5).uniform(80, 180), R(i + 7).uniform(40, 80), "#172418", op(.5)) for i in range(0)) 
    b += path("M-20 -10 C200 40 420 50 520 160 C300 120 100 190 -20 260 Z", "#14221a") + path("M1620 -10 C1400 60 1260 50 1100 170 C1300 140 1500 190 1620 280 Z", "#14221a")
    b += "".join(circ(R(i).uniform(600, 1200), R(i + 3).uniform(540, 760), 2, "#d8e8a0", op(.7)) for i in range(18))
    b += shadow(840, 790, 60, .35) + romashov(840, 790, .98, 1, hat=False, arm2=[(-8, 62), (-6, 112)])
    b += rect(0, 0, W, H, "#1a1030", op(.12))
    return svg(b)


# ============================================================ 17c
def p17c():
    b = wall("#3a3a48", "#34343f", "#2a1a14", 650)
    b += window(1170, 110, 290, 340, ("#080a1c", "#161a38"), rain=False, garden=False, curtain="#3a1c2a")
    b += circ(1250, 170, 4, "#fff", op(.6)) + circ(1360, 260, 3, "#fff", op(.5))
    b += frame(210, 160, 160, 130, "#3a4640") + rect(40, 250, 120, 480, "#241812", 4)
    b += rect(0, 0, W, H, "#0a0a20", op(.15))
    b += glow(1000, 600, 760, "#ffc873", .4)
    b += table(1000, 700, 560, 170, "#6a4a30") 
    # chair + Romashov
    b += rect(500, 760, 90, 12, "#2a1a14") 
    b += shadow(700, 850, 120, .5) + romashov(640, 860, 1.0, 1, sit=True, hat=False, seat="#4a2e22", arm=[(40, 40), (100, 62)], arm2=[(30, 30), (90, 58)])
    # open book and pages
    b += path("M880 690 L960 676 L1040 690 L1040 718 L960 704 L880 718 Z", "#f0e8d2") + line(960, 678, 960, 706, "#8a7a5a", 3)
    b += "".join(line(890, 694 + i * 5, 950, 684 + i * 5, "#8a7a68", 1.5) for i in range(3))
    b += path("M1090 700 L1200 688 L1214 716 L1100 730 Z", "#f4eedc") + path("M1130 690 L1240 684 L1250 710 L1140 718 Z", "#efe8d4")
    b += "".join(line(1108, 704 + i * 5, 1196, 694 + i * 5, "#4a3a3a", 1.5) for i in range(3))
    b += line(1260, 706, 1310, 690, "#1c1418", 5) + line(1260, 706, 1250, 710, GOLD, 5)
    b += lamp(1380, 700, 1.0, "#c8603c")
    b += glow(1000, 620, 400, "#ffc873", .15)
    return svg(b)


# ============================================================ 17e
def p17e():
    b = night_sky(20, 90, 420, (360, 120, 50))
    b += rect(0, 400, W, 500, "#141c30") + hill(420, "#0e1426", 3, 8)
    # house wall right with window
    b += rect(840, 200, 800, 440, "#8890a8") + rect(840, 600, 800, 40, "#5a6078") + path("M820 210 L1640 190 L1640 160 L820 180 Z", "#2c5248")
    b += rect(1030, 280, 200, 270, "#4a5068") + rect(1042, 292, 176, 246, "#06070e") + path("M1042 292 C1090 330 1100 420 1060 538 L1042 538 Z", "#2a1a2c", op(.8))
    b += line(1130, 292, 1130, 538, "#4a5068", 6) + rect(1016, 548, 228, 20, "#a8b0c4")
    b += rect(1360, 300, 200, 250, "#4a5068") + rect(1372, 312, 176, 226, "#10121c") + rect(1346, 548, 228, 20, "#a8b0c4")
    b += rect(840, 640, 800, 260, "#1a2030") + ell(1130, 700, 200, 28, "#2a3248", op(.5))
    # light of the moon on the sill, narcissi
    r = R(5)
    def narc(x, y, s=1.0):
        return line(x, y, x + 4 * s, y + 22 * s, "#4a6a48", 3) + "".join(ell(x + 9 * s * __import__("math").cos(a), y + 9 * s * __import__("math").sin(a), 6 * s, 3.4 * s, "#f4f2e8") if False else circ(x + 9 * s * __import__("math").cos(a), y + 9 * s * __import__("math").sin(a), 5 * s, "#f4f2e8") for a in [i * 1.047 for i in range(6)]) + circ(x, y, 4 * s, "#e8b440")
    b += "".join(narc(1030 + r.uniform(-30, 260), 664 + r.uniform(-6, 70), r.uniform(.8, 1.2)) for _ in range(16))
    b += "".join(narc(1090 + r.uniform(0, 100), 544, 1.0) for _ in range(3))
    b += "".join(narc(1050 + r.uniform(0, 120), 500 + r.uniform(0, 30), .8) for _ in range(2))
    # fence and gate left
    b += rect(0, 600, 560, 16, "#06080f") + "".join(rect(x, 480, 18, 220, "#06080f", 3) for x in range(0, 560, 56))
    b += rect(560, 460, 20, 270, "#06080f") + rect(700, 470, 20, 260, "#06080f") + path("M580 480 L690 520 L690 700 L580 700 Z", "#0a0c16") + "".join(line(582 + i * 22, 486 + i * 8, 582 + i * 22, 700, "#14182a", 4) for i in range(5))
    b += "".join(ell(1130 - 40 * k, 640 + 60 * k, 12 * k, 4, "#000", op(.3)) for k in range(0))
    b += path("M840 640 L1640 640 L1640 900 L700 900 Z", "#10162a", op(.5))
    b += shadow(600, 880, 80, .5) + romashov(560, 880, .95, -1, hat=False, coat="#2c342e") + hand_cap(560, 880, .95, -1)
    b += tree(1500, 700, 330, trunk="#080a12", leaf=("#10182a", "#0c1220"), seed=4)
    b += rect(0, 0, W, H, "#0a1030", op(.08))
    return svg(b)


PIC = {"16a_cutting_top": p16a, "16b_beet_field_path": p16b, "16d_romashov_room_dusk": p16d, "16e_club_back_yard": p16e,
       "16f_moonlit_street": p16f, "16g_cemetery_dam": p16g, "16h_dream_funeral": p16h, "16i_cutting_ledge_night": p16i,
       "16j_gray_soldier": p16j, "16l_tents_at_night": p16l, "17a_room_khlebnikov_visit": p17a, "17b_dusk_garden": p17b,
       "17c_desk_with_book": p17c, "17e_narcissus_window": p17e}
ALIAS = {"16c_road_to_town": "16b_beet_field_path", "16k_khlebnikov_weeps": "16j_gray_soldier", "17d_night_town_walk": "16f_moonlit_street"}

if __name__ == "__main__":
    import os, sys
    out = sys.argv[1] if len(sys.argv) > 1 else "art"
    os.makedirs(out, exist_ok=True)
    for k, f in PIC.items(): open(f"{out}/{k}.svg", "w", encoding="utf-8").write(f())

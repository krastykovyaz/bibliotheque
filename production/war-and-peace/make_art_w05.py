import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *


def birch(x, base, h, seed=1, crown=("#6a8a4a", "#7a9a52"), bare=False):
    r = R(seed)
    b = rect(x - 7, base - h, 14, h, "#e8e4da")
    for _ in range(int(h / 26)):
        b += rect(x - 7, base - r.uniform(10, h), r.uniform(6, 14), 5, "#2a2624")
    for _ in range(5):
        yy = base - h * r.uniform(.45, .95)
        d = r.choice([-1, 1])
        b += path(f"M{x} {yy:.0f} q{d*30} -30 {d*r.uniform(40, 80):.0f} {-r.uniform(30, 70):.0f}", "none", "#cfc8bc", 4)
    if crown:
        for _ in range(9):
            b += ell(x + r.uniform(-60, 60), base - h + r.uniform(-30, 40), r.uniform(26, 44), r.uniform(18, 30), r.choice(crown), op(.9))
    return b


def spire(x, base, h, col="#c79a4a"):
    return path(f"M{x-7} {base} L{x} {base-h} L{x+7} {base} Z", col)


# 1 -- Petersburg, the Neva, 1809
def w05_01():
    b = vgrad(0, 0, W, 520, "#9ab4cc", "#e8d8bc", "#f6dca8") + glow(900, 470, 520, "#fff0c0", .7)
    b += rect(0, 440, W, 120, "#b9aa92", 0, op(.5))
    # far bank: low line of palaces, fortress spire, Admiralty spire
    r = R(4)
    xx = 0
    cols = ["#d8c9a4", "#c6b98c", "#bfae94", "#d2c4a8", "#c8b69a"]
    while xx < W:
        w_ = r.uniform(90, 170)
        b += rect(xx, 450, w_, 70, cols[int(xx) % 5]) + "".join(rect(xx + 10 + i * 24, 466, 10, 18, "#6a5a58") for i in range(int(w_ / 24) - 1))
        xx += w_
    b += rect(420, 410, 60, 40, "#d8c9a4") + spire(450, 410, 120) + spire(450, 292, 30)
    b += rect(1040, 400, 50, 60, "#e0d4b4") + path("M1030 400 L1065 360 L1100 400 Z", "#4a6a5a") + spire(1065, 360, 90) + circ(1065, 268, 6, GOLD)
    b += path("M1170 450 L1230 450 L1230 420 L1200 380 L1170 420 Z", "#c8b69a") + spire(1200, 380, 70)
    # river
    b += vgrad(0, 520, W, 230, "#b2c4d0", "#7e9ab0") + path("M0 560 C300 548 600 574 900 556 C1200 540 1400 566 1600 552", "none", "#f6ecd0", 3, op(.6))
    b += path("M0 640 C400 628 800 650 1200 634 C1400 628 1500 640 1600 636", "none", "#e8efe8", 3, op(.4))
    # a boat with sail on the river
    b += path("M780 560 L860 560 L846 574 L794 574 Z", "#4a3a30") + line(820, 560, 820, 506, "#4a3a30", 3) + path("M824 508 L856 552 L824 552 Z", "#f4eee0")
    # granite embankment
    b += rect(0, 740, W, 160, "#8a8890") + rect(0, 724, W, 24, "#a6a4a8") + "".join(line(x, 748, x - 40, 900, "#6a6870", 3, op(.5)) for x in range(0, W + 80, 160))
    b += "".join(rect(x, 700, 18, 28, "#3a3640") + rect(x - 4, 696, 26, 8, "#3a3640") for x in range(100, W, 360))
    b += line(0, 706, W, 706, "#3a3640", 5)
    # a carriage and a walking officer
    b += horse(1150, 850, .72, -1, "#4a3a30") + rect(1190, 740, 150, 76, "#2a3a58", 8) + rect(1210, 756, 38, 34, "#ffd8a0") + circ(1214, 836, 28, "#1a161a") + circ(1330, 836, 28, "#1a161a")
    b += andrei(520, 860, 1.05) + man(640, 860, .95, -1, coat="#6a5a4a", trousers="#3a3436", style="short", hair="#3a2a20")
    return b


# 2 -- the old oak in leaf
def w05_02():
    b = vgrad(0, 0, W, 700, "#9cc0c8", "#e6e2b8", "#f6d890") + glow(1250, 300, 560, "#fff0b8", .8)
    for i, x in enumerate((60, 180, 330, 1400, 1520)):
        b += birch(x, 700 + (i % 2) * 20, 420 + 40 * (i % 3), 10 + i, ("#4a6e3a", "#5a7e44"))
    b += rect(0, 640, W, 260, "#4a6a3a") + vgrad(0, 700, W, 200, "#6a8a48", "#3a5430")
    b += path("M300 900 C560 800 760 760 900 720 C1060 690 1300 700 1620 690 L1620 740 C1300 750 1100 790 960 830 C840 870 760 900 700 900 Z", "#c9b48a") + tufts(5, 740, 890, 40, "#2e4a26")
    # the oak
    tr = path("M770 780 C790 700 770 620 740 560 C700 500 640 470 600 430 C660 450 720 470 760 500 C790 440 800 380 780 320 C830 380 860 450 850 530 C900 480 960 440 1030 420 C960 470 910 520 890 600 C880 680 900 740 930 780 Z", "#3a2a1e")
    b += tr
    r = R(31)
    for _ in range(64):
        a = r.uniform(0, 6.28)
        b += ell(840 + r.uniform(-300, 300), 330 + r.uniform(-130, 130), r.uniform(60, 110), r.uniform(40, 70), r.choice(["#2f5a2c", "#3e6a32", "#4e7c3a", "#5a8a40"]), op(.95))
    b += glow(1080, 300, 300, "#fff0b0", .35)
    b += andrei(430, 840, 1.25, 1, arm=[(18, 70), (38, 40)]) + tufts(8, 840, 890, 20, "#2e4a26")
    return b


# 3 -- the lodge
def w05_03():
    b = rect(0, 0, W, H, "#1c1a24") + "".join(rect(x, 0, 6, 640, "#2a2634") for x in range(0, W, 120))
    b += rect(0, 640, W, 260, "#14121a") + path("M0 640 L1600 640", "none", "#3a3444", 4)
    # black-draped table with a white edge and a skull-less symbols: compass, open book, three candles
    b += rect(380, 520, 840, 22, "#0e0c12") + path("M360 540 L1240 540 L1210 700 L390 700 Z", "#16121c") + line(360, 540, 1240, 540, "#d8d0c0", 4)
    b += rect(700, 488, 200, 34, "#efe8d4") + line(800, 490, 800, 520, "#a89a80", 3)
    b += path("M1020 520 L1052 470 L1084 520", "none", GOLD, 6) + circ(1052, 466, 5, GOLD)
    b += candle(560, 520, 1.5) + candle(800, 488, 1.5) + candle(1120, 520, 1.5)
    # brothers in white aprons along the sides
    for i, x in enumerate((220, 340, 1300, 1420)):
        b += man(x, 860 + (i % 2) * 14, 1.2, 1 if x < 800 else -1, coat=["#3a3440", "#2e3a44", "#443a34", "#36363c"][i], trousers="#16141a", apron=True, hair=["#4a3a2c", "#8a8478", "#2a2018", "#6a5a48"][i], style="short")
    b += man(640, 900, 1.3, 1, coat="#2e2a36", trousers="#16141a", apron=True, hair="#3a2a20", style="short", wide=1.1)
    b += man(980, 900, 1.3, -1, coat="#38303c", trousers="#16141a", apron=True, hair="#6a6458", style="short", beard=("#6a6458", 30))
    # Pierre reading at the head
    b += pierre(800, 840, 1.6, 1, arm=[(30, 60), (50, 20)]) + rect(836, 590, 56, 36, "#efe8d4", 2)
    b += glow(800, 420, 640, "#ffd27a", .25)
    return b


# 4 -- the ball on the English Quay, New Year's Eve 1809
def w05_04():
    b = vgrad(0, 0, W, 560, "#141c34", "#2c3658", "#4a4a6a") + glow(800, 380, 700, "#ffc873", .3)
    for x, y in ((120, 80), (400, 140), (1180, 60), (1480, 150), (700, 40)):
        b += circ(x, y, 3, "#f4efe0", op(.7))
    # the mansion
    b += rect(140, 220, 1320, 440, "#d8cdb2") + rect(140, 200, 1320, 30, "#b8aa8a") + rect(140, 640, 1320, 24, "#a09478")
    for row in (260, 420):
        for i in range(11):
            x = 180 + i * 116
            b += rect(x, row, 60, 110, "#ffd486") + rect(x - 6, row - 8, 72, 10, "#b8aa8a") + line(x + 30, row, x + 30, row + 110, "#8a7a5a", 4) + line(x, row + 52, x + 60, row + 52, "#8a7a5a", 4) + glow(x + 30, row + 55, 100, "#ffc873", .25)
    # portico
    b += path("M600 160 L1000 160 L1000 230 L600 230 Z", "#cdbfa0") + path("M580 232 L800 130 L1020 232 Z", "#e0d4b8")
    for x in (620, 720, 840, 940):
        b += rect(x, 232, 26, 440, "#f0e8d4") + rect(x - 6, 232, 38, 14, "#c8b894") + rect(x - 6, 656, 38, 16, "#c8b894")
    b += rect(660, 560, 280, 110, "#ffd486") + rect(740, 560, 120, 110, "#7a1e22")
    b += path("M740 670 L860 670 L960 900 L640 900 Z", "#8a1a22") + path("M770 670 L830 670 L850 900 L750 900 Z", "#a82a2c", None, 0, op(.5))
    # quay, snow, lanterns
    b += rect(0, 664, W, 236, "#cfd6e2") + path("M0 700 C400 690 1200 690 1600 700", "none", "#ffffff", 6, op(.5))
    for x in (90, 1510):
        b += rect(x - 4, 520, 8, 160, "#2a2430") + rect(x - 18, 490, 36, 36, "#ffe09a") + glow(x, 508, 160, "#ffc873", .5)
    # carriages with lanterns, crowd of caps
    for x, fl in ((300, 1), (1330, -1)):
        b += horse(x + 120 * fl, 860, .62, fl, "#2a2430") + rect(x - 70, 750, 150, 74, "#2a2a42", 8) + rect(x - 52, 764, 34, 30, "#ffd8a0") + circ(x - 40, 836, 26, "#14121a") + circ(x + 50, 836, 26, "#14121a") + glow(x - 74, 770, 70, "#ffc873", .6)
    r = R(9)
    for i in range(12):
        x = 490 + i * 56 + r.uniform(-10, 10)
        yy = 872 + (i % 2) * 14
        b += man(x, yy, .5, 1, coat=r.choice(["#3a3438", "#4a4040", "#2e3440", "#5a4a40"]), trousers="#1a161a", hair="#3a2a20", style="short")
    return b


# 5 -- Natasha, sleepless, with her mother
def w05_05():
    b = wall("#4a3a50", "#3a2c42", "#2a1a1c", 700)
    b += window(1240, 150, 220, 340, ("#141c34", "#2c3658"), False, 3, "#3a2438", False) + circ(1350, 240, 24, "#f4efe0", op(.9))
    # bed
    b += rect(140, 440, 900, 220, "#6a3a3c", 10) + rect(120, 470, 940, 26, "#8a5a44", 8) + rect(100, 650, 980, 40, "#4a2a2c", 6)
    b += rect(150, 560, 880, 150, "#e8e0d0", 8) + path("M150 612 C400 590 700 640 1030 600 L1030 700 L150 700 Z", "#cdbfd4")
    b += rect(170, 520, 220, 70, "#f4eee4", 14) + rect(440, 520, 200, 70, "#f4eee4", 14)
    b += natasha(330, 700, 1.3, 1, sit=True, dress="#efe6e2", arm=[(16, 40), (40, 20)]) + countess_rostov(580, 700, 1.3, -1, sit=True, dress="#5a3c52", arm=[(10, 40), (-8, 14)])
    b += candle(1120, 660, 1.8) + rect(1060, 660, 130, 20, "#4a2a22") + rect(1080, 680, 90, 140, "#4a2a22")
    b += glow(1120, 560, 560, "#ffc873", .3)
    return b


# 6 -- Otradnoe, September, before the hunt (opener of Book 7)
def w05_06():
    b = vgrad(0, 0, W, 560, "#a8b4b8", "#d6d0b4", "#eadcb0") + glow(1100, 330, 420, "#fff2c8", .5)
    b += hill(470, "#a4a67a", 3, 18) + hill(520, "#9a9a62", 6, 20) + rect(0, 580, W, 320, "#8a8a52")
    b += path("M-40 600 C300 590 600 616 900 604 C1200 592 1400 620 1700 604 L1700 900 L-40 900 Z", "#8c8654")
    b += "".join(path(f"M-40 {y} C300 {y-12} 600 {y+14} 900 {y} C1200 {y-12} 1500 {y+10} 1700 {y}", "none", "#6a5a3a", 5, op(.5)) for y in range(650, 900, 38))
    b += house(1120, 600, 1.25, "#e0d4b4", "#7a5a46", lit=False)
    yel = ("#c8982c", "#d8aa34", "#b8842a", "#a87226")
    for k, (x, y, h) in enumerate([(740, 590, 220), (820, 600, 260), (1420, 600, 250), (1500, 606, 290), (360, 640, 300), (160, 660, 340)]):
        b += tree(x, y, h, "#3a2a1e", yel, seed=40 + k)
    b += path("M-40 790 C400 740 800 700 1100 668 L1160 670 C860 730 520 800 100 900 L-40 900 Z", "#b79f78")
    # hunt: riders and hounds going down the track
    for i, x in enumerate((420, 560, 700)):
        b += horse(x, 760 - i * 28, .38 - i * .03, 1, ["#6a3c24", "#4a3024", "#8a5a34"][i])
    for i in range(8):
        b += ell(240 + i * 32, 800 + (i % 3) * 8 - i * 6, 18, 8, "#c8c0b0") + circ(256 + i * 32, 794 + (i % 3) * 8 - i * 6, 7, "#c8c0b0")
    b += nikolai(160, 880, .95, 1, coat="#3a4a5a", trousers="#6a5a48")
    b += "".join(path(f"M{x} {y} q10 -8 20 0 q10 -8 20 0", "none", "#2a2428", 3) for x, y in ((600, 220), (700, 190), (820, 240), (400, 280)))
    return b


# 7 -- the wolf
def dog(x, y, s=1.0, flip=1, col="#d8d0c0"):
    b = ell(0, -34, 52, 20, col) + ell(-52, -52, 22, 14, col) + path("M-70 -58 L-90 -42 L-62 -48 Z", "#a89a88") + path("M50 -44 C80 -60 96 -50 100 -76", "none", col, 8)
    for a in (-34, -14, 22, 40):
        b += line(a, -22, a + (10 if a > 0 else -8), 0, col, 9)
    return g(b, x, y, s, flip)


def w05_07():
    b = vgrad(0, 0, W, 540, "#b8c0be", "#dcd8c0", "#e8e2c6")
    b += hill(430, "#8a8a6a", 4, 18) + rect(0, 520, W, 380, "#b6a870")
    b += "".join(birch(x, 520 + (x % 3) * 12, 160 + (x % 5) * 14, x, ("#d8aa34", "#c8982c")) for x in (60, 140, 230, 330, 420))
    b += vgrad(0, 540, W, 360, "#c4b27c", "#8e7e50") + tufts(2, 560, 890, 90, "#7a6a3c")
    # field furrows
    b += "".join(path(f"M0 {y} C500 {y-6} 1100 {y+8} 1600 {y}", "none", "#9a8a58", 3, op(.5)) for y in range(600, 900, 36))
    # the wolf, gaunt, grey, running left to right along the field
    wolf = path("M-60 -50 C-30 -78 20 -76 60 -64 C90 -60 104 -56 130 -66 L150 -62 L128 -52 L100 -36 C60 -40 10 -34 -50 -34 Z", "#8a8a88") + path("M-60 -50 C-100 -50 -120 -36 -140 -20", "none", "#8a8a88", 12)
    wolf += "".join(line(a, -40, a + d, 0, "#6a6a6a", 8) for a, d in ((-40, -24), (-16, 12), (66, 24), (90, -14)))
    wolf += path("M120 -66 L126 -82 L134 -66", "#6a6a6a") + circ(136, -60, 2.5, INK)
    b += g(wolf, 900, 730, 1.0)
    # dogs pursuing from the left, Nikolai on horseback at the copse
    for i, (x, y) in enumerate(((560, 770), (640, 800), (440, 830))):
        b += dog(x, y, .9 - .08 * i, 1, ["#d8d0c0", "#b89a78", "#e8e0d0"][i])
    b += horse(1220, 860, .95, -1, "#6a3c24") + nikolai(1210, 764, 1.0, -1, sit=True, coat="#3a4a5a", trousers="#5a4a38")
    b += dog(1060, 850, .85, -1, "#8a7a68")
    b += horse(300, 640, .4, 1, "#4a3024") + glow(800, 460, 600, "#fff2c8", .15)
    return b


# 8 -- Uncle's house: the guitar and the dance
def w05_08():
    b = rect(0, 0, W, 660, "#a4784c") + "".join(rect(0, y, W, 4, "#6a4a2c", 0, op(.6)) for y in range(30, 660, 52))
    b += rect(0, 660, W, 240, "#5a3c28") + "".join(line(x, 660, x - 80, 900, "#3a2616", 3, op(.4)) for x in range(0, 1700, 140))
    b += rug(760, 790, 480, "#7a3a2c")
    # trophies on the wall: a rifle, a horn, a fox pelt
    b += line(1180, 140, 1420, 220, "#2a1a12", 8) + path("M1240 160 q90 -24 150 50", "none", "#c8b88a", 10) + ell(260, 200, 50, 24, "#c8782c") + path("M210 200 L170 240 L230 230 Z", "#c8782c")
    b += frame(560, 100, 130, 180, "#5a5a48")
    # sofa and Nikolai
    b += rect(1160, 520, 380, 150, "#6a3a30", 14) + rect(1160, 460, 380, 80, "#7a4a3a", 14) + rect(1150, 670, 400, 20, "#3a2018")
    b += nikolai(1380, 668, 1.15, -1, sit=True, coat="#3a4a5a", trousers="#5a4a38")
    # lamp and a table
    b += table(1010, 560, 200, 130, "#c8a888") + samovar(1010, 566, .55)
    b += lamp(1010, 440, 0.0001, halo=False) + glow(780, 300, 700, "#ffc873", .38)
    # Uncle seated with the guitar, grey moustache, Cossack coat
    b += man(300, 700, 1.2, 1, sit=True, seat="#6a4a30", coat="#2c3a58", trousers="#2c4a8a", hair="#c8c4bc", style="short", moust="#c8c4bc", arm=[(30, 60), (70, 50)])
    gtr = ell(0, 0, 40, 30, "#a8742c") + ell(0, 0, 12, 12, "#2a1a12") + line(40, -4, 130, -38, "#4a2a18", 9)
    b += g(gtr, 408, 520, 1.1)
    # Natasha dancing: shawl off, arms akimbo, with the handkerchief
    b += natasha(800, 840, 1.55, 1, dress="#efe6e2", arm=[(34, 26), (4, 56)], arm2=[(-34, 26), (-6, 56)])
    b += path("M700 520 q-26 40 -4 90 q30 -30 20 -70 Z", "#b86a44")
    b += g(circ(0, 0, 3, "#fff"), 0, 0)
    b += ell(660, 790, 6, 3, "#efe6e2") + path("M846 510 q26 6 30 34 q-26 -6 -30 -34 Z", "#efe8d8")
    # Anisya watching, plump, in a kerchief
    b += woman(1010, 880, 1.15, -1, dress="#4a6a58", hair="#c8b898", style="bun", wide=1.2)
    return b


ITEMS = [
    dict(name="w05_01_neva_1809", fn=w05_01, part="2.3.I", en=0, art_part=True,
         alt="Petersburg in the summer of 1809: the wide Neva, the gilded spires of the far bank, and a young officer walking on the granite embankment.",
         fig={"caption": "Petersburg, 1809", "caption_ru": "Петербург, 1809 год"}),
    dict(name="w05_02_the_oak", fn=w05_02, part="2.3.III", en=3, art_part=False,
         alt="Prince Andrei stands on a forest road in June sunlight and looks up at the old oak, now covered with fresh dark-green leaves.",
         fig={"caption": "The old oak in leaf", "caption_ru": "Старый дуб в листве"}),
    dict(name="w05_03_the_lodge", fn=w05_03, part="2.3.VII", en=10, art_part=False,
         alt="In a dim Masonic lodge, brothers in white aprons sit around a table draped in black with candles, while Pierre stands to read his speech.",
         fig={"caption": "Pierre addresses the lodge", "caption_ru": "Пьер говорит в ложе"}),
    dict(name="w05_04_the_ball", fn=w05_04, part="2.3.XIV", en=1, art_part=False,
         alt="On a snowy New Year's Eve a great mansion on the quay blazes with lights; carriages arrive and a crowd watches the red-carpeted entrance.",
         fig={"caption": "New Year's Eve ball", "caption_ru": "Новогодний бал"}),
    dict(name="w05_05_natasha_night", fn=w05_05, part="2.3.XXII", en=4, art_part=False,
         alt="Late at night Natasha sits up in her mother's bed, too happy and frightened to sleep, while a candle burns and the moon shows in the window.",
         fig={"caption": "Natasha cannot sleep", "caption_ru": "Наташе не спится"}),
    dict(name="w05_06_otradnoe_autumn", fn=w05_06, part="2.4.I", en=0, art_part=True,
         alt="An autumn morning at Otradnoe: yellow birches, ploughed fields, the manor house on the rise, and a hunt setting out with horses and hounds.",
         fig={"caption": "Autumn at Otradnoe", "caption_ru": "Осень в Отрадном"}),
    dict(name="w05_07_the_wolf", fn=w05_07, part="2.4.V", en=4, art_part=False,
         alt="A grey wolf runs across a stubble field toward Nicholas on horseback, while the borzoi hounds race after her.",
         fig={"caption": "The wolf comes out", "caption_ru": "Волк выходит"}),
    dict(name="w05_08_uncles_guitar", fn=w05_08, part="2.4.VII", en=44, art_part=False,
         alt="In Uncle's log house, Uncle plays the guitar by lamplight and Natasha, shawl thrown off, dances while her brother and the housekeeper watch.",
         fig={"caption": "Natasha dances at Uncle's", "caption_ru": "Наташа пляшет у дядюшки"}),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_w05.json", "w"), ensure_ascii=False, indent=1)

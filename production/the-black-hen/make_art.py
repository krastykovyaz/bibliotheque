#!/usr/bin/env python3
"""Illustrations and covers for "The Black Hen". REG: name -> (drawing function, alt text, camera focus points, fx)."""
import math, os
from kit import *

REG = {}


def art(name, alt, focus, fx=None):
    def deco(fn):
        REG[name] = (fn, alt, focus, fx)
        return fn
    return deco


HENS = (("#fff7ea", "#ecdcc0"), ("#d8985a", "#b8743c"), ("#f0c070", "#d89c4c"))


def yard(snowing=False, dusk=False):
    b = cloud(260, 130, 1.1) + cloud(1220, 190, .8)
    b += fence(660, 320) + snow_ground(650)
    return b


# ---------------------------------------------------------------- I
@art("01_city", "Old Saint Petersburg in winter: coloured houses on the river bank, a wooden bridge, a golden spire and a horseman statue", [[.3, .55], [.75, .45], [.55, .8]], "snow")
def a01():
    b = cloud(240, 140) + cloud(1300, 120, .9)
    b += path("M1010 380 V200 L1030 90 L1050 200 V380 Z", GOLD) + circ(1030, 84, 14, GOLD) + rect(940, 330, 180, 150, "#ffe39a", 8)
    r = R(1)
    x = 20
    for col in ("#ffb7a0", "#ffe08a", "#a8d8c0", "#c8b8f0", "#ffc8d8", None, "#a8d0f0", "#ffd0a0"):
        w, h = 170 + r.randint(-20, 20), 210 + r.randint(-50, 60)
        if col:
            b += rect(x, 520 - h, w, h, col, 8) + path(f"M{x-12} {524-h} L{x+w/2} {450-h} L{x+w+12} {524-h} Z", "#d8685a") + path(f"M{x-14} {524-h} L{x+w/2} {446-h} L{x+w+14} {524-h}", "none", "#fff", 14)
            for wy in range(int(550 - h), 490, 74):
                for wx in (x + 24, x + w - 66):
                    b += rect(wx, wy, 42, 52, "#fffaf0", 8) + rect(wx + 7, wy + 7, 28, 38, "#8fc0e8", 4)
        x += w + 28
    b += rect(0, 515, 1600, 40, "#d8c0b0") + rect(0, 550, 1600, 350, "#a8d4ee")
    b += "".join(path(f"M{x} {y} q30 -12 60 0 t60 0", "none", "#d8f0ff", 7) for x, y in ((120, 620), (430, 700), (260, 820), (900, 640), (1230, 760), (700, 850)))
    b += path("M600 900 L760 540 H900 L1180 900 Z", "#c99a6a") + "".join(path(f"M{760-(y-540)*.45:.0f} {y} H{900+(y-540)*.78:.0f}", "none", "#a8784c", 6) for y in range(570, 900, 42))
    b += path("M760 520 L600 880 M900 520 L1180 880", "none", "#8a5a3a", 16)
    horse = path("M-70 -90 Q-20 -128 50 -104 Q60 -150 100 -168 L130 -140 L104 -128 Q96 -80 56 -66 L70 -10 L50 -8 L28 -62 L-28 -62 L-52 -2 L-72 -6 L-62 -76 Q-110 -70 -106 -20 Q-128 -80 -70 -90 Z", "#7aa890")
    horse += circ(8, -164, 22, "#7aa890") + path("M-6 -142 Q-14 -108 -4 -92 L30 -96 Q34 -130 22 -142 Z M16 -130 L70 -156", "#7aa890", "#7aa890", 14)
    b += path("M1250 540 Q1290 440 1350 440 Q1450 430 1510 540 Z", "#b8a8b8") + g(horse, 1360, 452, 1.15)
    return svg(b + snow_ground(900) , "#bfe0ff", "#fff0e0")


@art("02_house", "The boarding school: a yellow two-floor house with a red tiled roof and a wooden porch, with two little old ladies at a window", [[.5, .55], [.25, .65], [.75, .7]], "snow")
def a02():
    b = cloud(220, 150) + cloud(1350, 130, .9) + snow_ground(750) + house(800, 770, 1.12)
    for x, dress in ((420, "#9a8ac0"), (1180, "#8ab0a0")):
        b += g(circ(0, 0, 24, SKIN) + path("M-28 0 Q-30 -34 0 -32 Q30 -34 28 0 Q12 -16 0 -14 Q-12 -16 -28 0 Z", "#fff") + face(0, 4, 22) + path("M-30 36 Q0 14 30 36 Z", dress), x if x < 800 else x - 3, 616, 1.0)
    b += boy(300, 860, .85, "#c0624a", lh=(-90, -190), flip=1) + alyosha(1330, 860, .85, "coat", rh=(96, -180))
    return svg(b, "#bfe3ff", "#fff6e6")


@art("03_schoolboys", "Alyosha and his schoolmates playing together in the bright classroom", [[.5, .6], [.22, .6], [.78, .6]])
def a03():
    b = schoolroom() + desk(240, 760, 300) + desk(1370, 760, 300) + book_open(240, 628, .9) + book_open(1370, 628, .9)
    b += boy(490, 840, 1.25, "#c0624a", "#4a3020", lh=(-90, -190), rh=(80, -130))
    b += alyosha(800, 850, 1.35, "day", lh=(-100, -150), rh=(100, -150))
    b += boy(1110, 840, 1.25, "#5a82c0", "#c08040", lh=(-80, -130), rh=(90, -190))
    b += g(circ(0, 0, 44, "#e8506a") + path("M-44 0 Q0 24 44 0 M0 -44 Q22 0 0 44", "none", "#ffd36b", 8), 640, 330)
    return svg(b)


@art("04_books", "Alyosha reading a big book while a knight, a castle and a forest rise out of its pages in his imagination", [[.25, .65], [.7, .35], [.55, .75]], "flicker")
def a04():
    b = night_room() + window(80, 130, 210, 280, shutters=False)
    cloudy = "".join(ell(x, y, rx, ry, "#fdf4ff") for x, y, rx, ry in ((1060, 300, 440, 240), (800, 380, 160, 120), (1340, 360, 190, 150), (1060, 180, 260, 130), (700, 520, 55, 40), (610, 590, 30, 22)))
    b += cloudy
    for x, h in ((1180, 190), (1270, 250), (1360, 190)):
        b += rect(x - 36, 430 - h, 72, h, "#c8b8e8", 6) + path(f"M{x-46} {434-h} L{x} {360-h} L{x+46} {434-h} Z", "#e8708a")
    b += rect(1160, 350, 220, 80, "#c8b8e8") + path("M1244 430 V390 Q1270 360 1296 390 V430 Z", "#8a70b0")
    b += "".join(path(f"M{x-50} 440 L{x} {300} L{x+50} 440 Z", "#5aa878") for x in (760, 850)) + knight(1010, 470, .66)
    b += rect(150, 640, 300, 40, "#c86a6a", 14) + rect(150, 480, 50, 200, "#c86a6a", 18) + rect(180, 670, 30, 90, "#8a4a4a") + rect(400, 670, 30, 90, "#8a4a4a")
    b += alyosha(360, 800, 1.2, "day", "smile", lh=(20, -130), rh=(120, -130)) + book_open(450, 650, 1.25)
    b += candle(580, 690, 1.5) + rect(540, 690, 80, 130, "#b57a4a", 10) + sparkles(4, 14, 500, 800, 380, 640)
    return svg(b)


@art("05_fence", "Alyosha standing on tiptoe in the snowy yard, peeping through a round hole in the wooden fence", [[.45, .6], [.3, .45], [.75, .7]], "snow")
def a05():
    b = cloud(300, 120) + fence(700, 200) + snow_ground(690) + circ(742, 540, 30, "#5a3a2a") + glow(742, 540, 90, .9)
    b += alyosha(640, 820, 1.35, "coat", "open", lh=(70, -190), rh=(76, -150))
    b += g(ell(0, 0, 90, 56, "#fdf4ff") + path("M-30 -8 L-14 -26 H34 V18 H-30 Z", "#fff", "#b04a5a", 6) + path("M-30 -8 L2 8 L34 -26", "none", "#b04a5a", 5), 1010, 300)
    b += circ(900, 380, 22, "#fdf4ff") + circ(850, 440, 14, "#fdf4ff") + sparkles(3, 14, 900, 1200, 200, 420, "#ffb43c")
    b += hen(1300, 820, 1.1, flip=-1)
    return svg(b)


@art("06_hens", "Alyosha feeding crumbs to the hens by the little hen house; Blackie, the black hen with a tuft, comes closest", [[.45, .65], [.68, .75], [.2, .6]], "snow")
def a06():
    b = yard() + henhouse(300, 690, 1.35)
    b += alyosha(700, 810, 1.45, "coat", rh=(120, -130), lh=(-70, -90))
    b += hen(1010, 800, 1.35, flip=-1) + hen(1260, 740, .95, *HENS[0], flip=-1, tuft=False) + hen(1420, 820, 1.0, *HENS[1], flip=-1, tuft=False) + hen(430, 850, .8, *HENS[2], tuft=False)
    b += "".join(circ(x, y, 7, "#c08a4a") for x, y in ((880, 690), (900, 730), (872, 760), (915, 790), (860, 800), (940, 815)))
    return svg(b)


# ---------------------------------------------------------------- II
@art("07_preparing", "Getting ready for the dinner: the teacher's wife with her tall powdered hair full of flowers, the teacher with a basket of food and Alyosha cutting paper decorations", [[.3, .4], [.72, .5], [.5, .75]])
def a07():
    b = room("#fbdce6", "#c89264", 690, "#f6cdda") + window(640, 130, 320, 300, "#cfe8ff", False, True)
    b += wife(300, 840, 1.35, lh=(-110, -160), rh=(100, -190))
    b += teacher(1300, 840, 1.35, lh=(-130, -130), rh=(70, -110))
    basket = ell(1124, 662, 80, 30, "#e0746a") + circ(1090, 640, 28, "#e0364a") + circ(1146, 636, 30, "#ffb43c") + path("M1044 662 Q1124 780 1204 662 Z", "#c8935a") + path("M1054 664 Q1124 570 1194 664", "none", "#a4743f", 12)
    b += basket + alyosha(800, 760, 1.05, "day", lh=(-30, -150), rh=(40, -150)) + table(800, 850, 520)
    b += path("M706 636 l50 -40 l30 34 l30 -34 l30 34 l50 -34 l-20 56 h-150 Z", "#fff", "#c8b8d8", 4) + path("M902 640 l50 -40 M902 606 l50 40", "none", "#8a98b8", 8)
    b += "".join(rect(x, 590, 18, 66, "#fff3c8", 6) + path(f"M{x-4} 628 h26", "none", "#e0749a", 8) for x in (600, 640, 962, 1000))
    return svg(b)


@art("08_cook", "The cook comes into the yard to catch a hen; the hens flutter away and Alyosha jumps up from his log in alarm", [[.25, .55], [.7, .65], [.5, .75]], "snow")
def a08():
    b = yard() + henhouse(1380, 690, 1.15) + cook(280, 810, 1.4, "stern", lh=(-110, -110), rh=(130, -150))
    b += rect(560, 760, 220, 60, "#a8744a", 30) + ell(780, 790, 20, 30, "#d8a878")
    b += alyosha(720, 760, 1.2, "coat", "open", lh=(-100, -190), rh=(100, -190))
    b += hen(1040, 800, 1.25, wings="up") + hen(1230, 700, .9, *HENS[0], wings="up", tuft=False) + hen(960, 620, .75, *HENS[1], wings="up", tuft=False, rot=-14)
    return svg(b)


@art("08b_rescue", "Alyosha hugging the cook and begging her to let Blackie go", [[.45, .55], [.7, .6], [.3, .65]], "snow")
def a08b():
    b = yard() + henhouse(240, 690, 1.0)
    b += cook(760, 840, 1.6, "open", lh=(-130, -120), rh=(150, -170)) + alyosha(610, 840, 1.45, "coat", "cry", lh=(40, -190), rh=(100, -140))
    b += hen(1110, 590, 1.35, wings="up", mood="smile", rot=-18)
    b += path("M1010 640 q-30 20 -26 50 M1060 670 q-14 26 0 48", "none", HEN2, 8)
    return svg(b)


@art("09_roof", "Blackie sitting safely on the snowy roof of the shed, clucking happily, while Alyosha holds the cook by her apron", [[.68, .3], [.3, .65], [.5, .55]], "snow")
def a09():
    b = yard()
    b += rect(920, 420, 520, 300, "#c98a5a", 12) + path("M880 440 L1180 300 L1480 440 Z", "#b8544c") + path("M876 440 L1180 296 L1484 440", "none", "#fff", 30) + rect(1120, 520, 130, 200, "#7a4a34", 10)
    b += hen(1180, 310, 1.2, wings="up", flip=-1)
    for x, y in ((960, 190), (920, 260), (1370, 170)):
        b += g(circ(0, 0, 10, "#6a5a8a") + path("M10 0 V-44 q20 4 22 18", "none", "#6a5a8a", 5), x, y, 1.2)
    b += cook(480, 830, 1.35, "stern", lh=(-110, -230), rh=(120, -240)) + alyosha(270, 840, 1.3, "coat", "sad", lh=(60, -120), rh=(112, -100))
    return svg(b)


@art("10_coin", "Alyosha holds out his shining gold coin, a present from his grandmother, to the cook", [[.5, .5], [.28, .55], [.72, .5]], "snow")
def a10():
    b = yard() + cook(1080, 850, 1.65, "smile", lh=(-150, -170), rh=(90, -100))
    b += alyosha(540, 850, 1.6, "coat", "sad", lh=(-70, -90), rh=(116, -140))
    b += coin(768, 600, 42) + sparkles(10, 12, 660, 900, 480, 700) + hen(1420, 420, .75, wings="down", flip=-1)
    return svg(b)


# ---------------------------------------------------------------- III
@art("11_follows", "Blackie follows Alyosha around the snowy yard like a little dog, flapping her wings and clucking merrily", [[.35, .6], [.7, .7], [.5, .75]], "snow")
def a11():
    b = yard() + henhouse(1370, 690, .9)
    b += alyosha(520, 830, 1.5, "coat", rh=(96, -120), lh=(-80, -160)) + hen(920, 820, 1.5, flip=-1, wings="up")
    b += "".join(ell(x, y, 12, 7, "#c8d8f4") for x, y in ((1100, 830), (1150, 800), (1200, 834), (1260, 806), (1320, 838), (200, 840), (140, 810), (80, 846)))
    b += g(path("M0 -20 C-30 -52 -62 -4 0 34 C62 -4 30 -52 0 -20 Z", "#ff8fa8"), 760, 400, 1.2) + g(path("M0 -20 C-30 -52 -62 -4 0 34 C62 -4 30 -52 0 -20 Z", "#ff8fa8"), 850, 320, .8)
    return svg(b)


@art("12_dressed", "Alyosha in his best clothes with a blue silk sash, practising his bow for the Director", [[.45, .5], [.72, .55], [.25, .6]])
def a12():
    b = room("#d8e4fb", "#c89264", 690, "#cbd9f6") + window(150, 140, 240, 300, "#cfe8ff", False, True)
    b += rect(1110, 140, 260, 520, GOLD, 120) + rect(1134, 164, 212, 472, "#d6f0ff", 100) + path("M1170 260 L1270 190 M1170 340 L1300 240", "none", "#fff", 12)
    b += alyosha(660, 860, 1.9, "best", "smile", lh=(-100, -110), rh=(72, -150))
    b += wife(1000, 850, 1.3, lh=(-150, -230), rh=(60, -130), dress="#8a7ac8")
    b += g(rect(-60, -16, 120, 32, "#d8a060", 12) + "".join(rect(x, 10, 8, 30, "#d8a060", 4) for x in range(-54, 52, 18)), 860, 556, 1.0, rot=-14)
    return svg(b)


@art("13_sleigh", "The Director arrives in an ordinary hired sleigh, while Alyosha watches from an upstairs window and imagines a knight on a fiery horse", [[.62, .7], [.23, .35], [.4, .6]], "snow")
def a13():
    b = snow_ground(740) + house(360, 770, .95) + rect(58, 388, 140, 150, "#fffaf0", 12) + rect(68, 398, 120, 130, "#ffe7a8", 8)
    b += path("M88 528 Q92 490 128 488 Q164 490 168 528 Z", "#fffaf0") + lying(128, 458, "open") + rect(52, 524, 152, 18, "#c99a6a", 6)
    b += path("M770 740 Q760 850 870 842 H1200 Q1300 840 1310 770", "none", "#7a4a34", 18)
    b += director(960, 760, .85) + path("M830 640 Q830 780 920 780 H1120 Q1200 772 1210 690 Q1080 740 830 640 Z", "#d8685a") + path("M880 780 V830 M1100 780 V830", "none", "#7a4a34", 14)
    horse = ell(0, -150, 110, 70, "#b8845a") + "".join(rect(x, -110, 30, 110, "#b8845a", 12) for x in (-80, -40, 30, 70)) + path("M60 -180 Q90 -290 150 -300 Q200 -270 196 -230 Q150 -220 130 -230 L100 -130 Z", "#b8845a") + path("M128 -300 L134 -340 L156 -304 Z", "#b8845a")
    horse += circ(158, -266, 8, INK) + path("M96 -280 Q60 -220 58 -176", "none", "#6a4030", 24) + path("M-106 -170 Q-160 -140 -140 -70", "none", "#6a4030", 24) + path("M90 -190 Q120 -150 100 -126", "none", "#d8485a", 12)
    b += g(horse, 1390, 820, 1.0) + path("M1090 660 Q1300 640 1500 590 M1200 760 L1370 690", "none", "#6a4030", 6)
    return svg(b)


@art("14_director", "The Director, a small friendly man with a powdered bald head and a grey tail-coat, is welcomed by a very low curtsy", [[.55, .5], [.3, .65], [.75, .55]])
def a14():
    b = room("#ffe9c0", "#c89264", 690, "#fbdfae") + brass_door(900, 700, 340, 580)
    b += director(900, 810, 1.35, "smile", lh=(-90, -110), rh=(90, -190))
    b += wife(520, 900, 1.25, "shut", lh=(-170, -120), rh=(150, -120))
    b += teacher(1220, 850, 1.3, lh=(-120, -180), rh=(60, -100)) + alyosha(240, 850, 1.15, "best", "open", rh=(70, -170))
    return svg(b)


@art("15_dinner", "The dinner table with jam, apples, pears and nuts; the grown-ups chat while Alyosha thinks about his black hen", [[.5, .6], [.25, .35], [.78, .5]], "flicker")
def a15():
    b = room("#f6d0c0", "#a8744a", 690, "#f0c2b0")
    b += director(800, 720, 1.1) + wife(1130, 760, 1.05, lh=(-80, -110), rh=(80, -110)) + teacher(1440, 760, 1.05) + alyosha(390, 750, 1.15, "best", "sad", lh=(-30, -130), rh=(40, -130))
    b += table(820, 860, 1380)
    for x, c in ((420, "#e0364a"), (640, "#8a4ab0"), (1210, "#e8902a")):
        b += rect(x - 28, 610, 56, 66, c, 18) + rect(x - 32, 600, 64, 18, "#fffaf0", 7)
    b += ell(830, 668, 130, 20, "#ffd76a") + "".join(circ(x, y, 30, c) for x, y, c in ((780, 636, "#e0364a"), (836, 640, "#9ccc50"), (886, 636, "#ffb43c"), (810, 596, "#f0d040"), (860, 598, "#e0364a")))
    b += ell(1040, 668, 80, 16, "#d6f0ff") + "".join(ell(x, 650, 18, 14, "#b8845a") for x in (1008, 1040, 1072))
    b += candle(540, 670, 2.0, GOLD) + candle(1340, 670, 2.0, GOLD)
    b += ell(190, 200, 150, 110, "#fdf4ff") + circ(300, 330, 24, "#fdf4ff") + circ(344, 384, 14, "#fdf4ff") + hen(196, 270, .85)
    return svg(b)


@art("16_evening", "In the blue evening Alyosha says good night at the hen house, and Blackie's eyes shine like little stars", [[.62, .65], [.33, .55], [.7, .25]], "snow")
def a16():
    b = circ(1340, 160, 70, "#fff3b0") + glow(1340, 160, 200, .7) + sparkles(16, 40, 0, 1600, 20, 300)
    b += fence(660, 340, col="#8a7a9a") + snow_ground(650) + henhouse(1080, 720, 1.9)
    b += rect(992, 500, 176, 220, "#4a3454", 40) + rect(980, 596, 200, 14, "#a8744a", 6) + hen(1066, 600, 1.0, flip=-1)
    b += glow(1010, 466, 55) + star(1010, 466, 20) + hen(1300, 640, .6, *HENS[0], flip=-1, tuft=False, sleep=True)
    b += alyosha(560, 850, 1.5, "coat", rh=(116, -150))
    return svg(b, "#4a56a0", "#b8a8e0")


# ---------------------------------------------------------------- IV
@art("17_moonlight", "A moonlit bedroom: Alyosha lies awake and sees the white sheet of the next bed gently stirring", [[.3, .6], [.72, .72], [.62, .25]])
def a17():
    b = night_room() + window(690, 100, 260, 320, shutters=True) + moonbeam(900, 280)
    b += bed(110, 790, 540, "#7ab0d8") + lying(206, 604, "open") + bed(950, 790, 540, "#c88ab0", hang=88)
    b += path("M1080 800 l-18 14 M1130 806 l-6 20 M1360 800 l18 14", "none", "#fff6c0", 7) + sparkles(17, 8, 1050, 1420, 640, 800)
    return svg(b)


@art("18_underbed", "The sheet lifts and out from under the bed comes Blackie, the black hen", [[.65, .7], [.28, .6], [.5, .5]])
def a18():
    b = night_room() + window(120, 100, 240, 300, shutters=True) + moonbeam(700, 250)
    b += bed(840, 780, 640, "#c88ab0", hang=96, lift=True) + glow(1070, 760, 190, .75) + hen(1040, 830, 1.5, flip=-1, wings="up")
    b += bed(100, 850, 520, "#7ab0d8") + alyosha(420, 800, 1.2, "night", "open", lh=(-90, -140), rh=(110, -160))
    b += path("M180 744 Q400 712 614 750 L614 790 Q400 812 180 784 Z", "#7ab0d8")
    return svg(b)


@art("19_candles", "Tiny candles in silver candlesticks light up the whole bedroom while Blackie hands Alyosha his clothes", [[.4, .55], [.75, .65], [.5, .25]], "flicker")
def a19():
    b = room("#ffe9c8", "#d8a878", 690, "#ffdfb4") + window(660, 120, 280, 320, shutters=True)
    b += bed(1080, 760, 440, "#c88ab0") + bed(60, 760, 420, "#7ab0d8")
    b += rect(520, 610, 90, 30, "#d6f0ff", 14) + ell(565, 606, 60, 16, "#fff") + rect(535, 636, 60, 110, "#a8744a", 8)
    for x, y, s in ((120, 540, 1.0), (330, 580, .8), (530, 596, .9), (665, 440, .8), (800, 440, .9), (940, 440, .8), (1200, 590, .9), (1450, 540, 1.0), (260, 840, 1.2), (520, 870, 1.1), (1130, 860, 1.2), (1400, 840, 1.0), (880, 740, .9), (420, 300, .9), (1180, 300, .9), (230, 190, .8), (1370, 190, .8)):
        b += candle(x, y, s * 1.25)
    b += alyosha(720, 850, 1.55, "night", "smile", lh=(-80, -100), rh=(124, -130)) + hen(1070, 790, 1.35, flip=-1, wings="up")
    b += g(path("M-60 -30 L-20 -48 Q0 -30 20 -48 L60 -30 L44 -4 L28 -12 L32 56 H-32 L-28 -12 L-44 -4 Z", "#58a878"), 936, 650, 1.1, rot=10)
    return svg(b + sparkles(19, 20, 0, 1600, 40, 640))


# ---------------------------------------------------------------- V
@art("20_corridor", "Alyosha in his green jacket follows Blackie along the dark passage; gentle rays of light shine from her eyes", [[.62, .65], [.35, .6], [.5, .35]], "flicker")
def a20():
    b = corridor("#b8a8d0")
    b += path("M1030 640 L1600 420 V860 Z", "#fff6c0", extra='opacity=".45"') + glow(1020, 645, 90)
    b += alyosha(530, 850, 1.55, "day", rh=(100, -140), lh=(-76, -100)) + hen(930, 830, 1.45)
    return svg(b + sparkles(20, 14, 1100, 1580, 480, 800))


@art("21_stove", "The old-fashioned room with carved chairs and a big stove bench of white tiles painted with blue people and animals", [[.55, .45], [.25, .65], [.8, .7]], "flicker")
def a21():
    b = room("#d8c4e0", "#b8845a", 690, "#cfb8d8")
    b += rect(620, 130, 460, 560, "#fdfcff", 24) + rect(590, 560, 520, 130, "#fdfcff", 14) + rect(600, 110, 500, 44, "#e8e4f4", 14)
    r = R(21)
    for i in range(5):
        for j in range(5):
            x, y = 640 + i*86, 170 + j*78
            b += rect(x, y, 78, 70, "#f4f8ff", 8, 'stroke="#a8c0e8" stroke-width="4"')
            k = (i + 2*j) % 4
            bl = "#4a78c8"
            if k == 0:
                b += circ(x + 39, y + 26, 11, bl) + path(f"M{x+39} {y+36} l-14 26 h28 Z", bl)
            elif k == 1:
                b += ell(x + 36, y + 42, 20, 13, bl) + circ(x + 56, y + 30, 10, bl) + path(f"M{x+24} {y+52} v10 M{x+46} {y+52} v10", "none", bl, 5)
            elif k == 2:
                b += circ(x + 39, y + 30, 18, bl) + path(f"M{x+39} {y+46} v18", "none", bl, 7)
            else:
                b += path(f"M{x+12} {y+50} q14 -26 28 0 t28 0", "none", bl, 6) + circ(x + 56, y + 22, 8, bl)
    for x in (260, 1320):
        chair = rect(-70, -300, 140, 190, "#8a5236", 50) + rect(-46, -276, 92, 130, "#d8486a", 36) + rect(-90, -130, 180, 44, "#d8486a", 16) + rect(-80, -90, 22, 90, "#8a5236", 9) + rect(58, -90, 22, 90, "#8a5236", 9) + circ(0, -312, 22, "#8a5236")
        b += g(chair, x, 780)
    b += alyosha(450, 850, 1.3, "day", "open", rh=(118, -190)) + hen(1140, 850, 1.25, mood="cross")
    return svg(b)


@art("22_parrot", "A big grey parrot with a red tail in a beautiful golden cage; Blackie reminds Alyosha not to touch anything", [[.52, .45], [.25, .65], [.75, .7]], "flicker")
def a22():
    b = night_room() + window(120, 120, 220, 290)
    b += bed(1060, 760, 460, "#a8a0d8") + lying(1156, 574, "sleep", "#f1ecf4", False)
    b += path("M1040 250 Q1300 200 1540 260 L1540 700 Q1480 520 1500 330 Q1300 280 1090 330 Q1110 520 1040 700 Z", "#fff", extra='opacity=".55"')
    b += glow(800, 400, 330, .7) + cage(800, 610, 1.35)
    b += alyosha(430, 850, 1.45, "day", "open", rh=(112, -170)) + hen(1090, 860, 1.3, flip=-1, mood="cross", wings="up")
    return svg(b)


@art("23_cat", "The grey cat miaows, the parrot screeches, and two old ladies in nightcaps sit up in their curtained beds", [[.5, .6], [.2, .5], [.8, .5]], "flicker")
def a23():
    b = night_room()
    for x, flip in ((60, 1), (1100, -1)):
        hx = x + 220
        lady = path("M-70 100 Q-60 -20 0 -20 Q60 -20 70 100 Z", "#f0e8ff") + circ(0, -62, 54, SKIN) + path("M-58 -64 Q-66 -136 0 -134 Q66 -136 58 -64 Q30 -100 0 -96 Q-30 -100 -58 -64 Z", "#fff", "#d8d0e8", 4) + face(0, -56, 50, "open")
        lady += arm(-46, 20, -96, -40, "#f0e8ff") + arm(46, 20, 96, -40, "#f0e8ff")
        b += g(lady, hx, 560) + bed(x, 760, 440, "#a8a0d8")
        b += path(f"M{x-20} 250 Q{x+220} 200 {x+460} 250 L{x+470} 700 Q{x+420} 500 {x+420} 300 Q{x+220} 260 {x+30} 300 Q{x+30} 500 {x-30} 700 Z", "#fff", extra='opacity=".5"')
    b += cage(800, 450, .95, "shout") + cat(660, 830, 1.2, "meow") + alyosha(930, 870, 1.2, "day", "open", lh=(-110, -170), rh=(100, -190))
    b += g(path("M-40 0 l-30 -18 M-36 26 l-36 4 M40 0 l30 -18 M36 26 l36 4", "none", "#fff6c0", 8), 660, 590) + sparkles(23, 8, 640, 960, 130, 260)
    return svg(b + hen(1330, 880, .9, wings="up"))


@art("24_knights", "The hall without windows, lit by three crystal chandeliers, with knights in shining armour along the walls and a brass door at the end", [[.5, .6], [.18, .45], [.82, .45]], "flicker")
def a24():
    b = crystal_hall() + brass_door(800, 690, 250, 400)
    for x, flip in ((140, 1), (400, 1), (1200, -1), (1460, -1)):
        b += rect(x - 70, 600, 140, 24, "#a890c8", 8) + knight(x, 600, .85, mood="shut", flip=flip, plume="#e8506a" if x in (140, 1460) else "#5aa8e0")
    b += chandelier(300, 150, .8) + chandelier(800, 130, .95) + chandelier(1300, 150, .8)
    b += hen(900, 850, .95, flip=-1) + alyosha(660, 860, 1.05, "day", "open", lh=(-90, -150))
    return svg(b)


@art("25_bighen", "Blackie grows as big as can be and flaps her great soft wings at two surprised knights, while Alyosha watches from behind her", [[.45, .45], [.75, .6], [.2, .7]], "flicker")
def a25():
    b = crystal_hall() + chandelier(220, 130, .8) + chandelier(1380, 130, .8)
    b += hen(650, 840, 4.0, wings="up")
    b += g(knight(0, 0, 1.05, mood="open", flip=-1), 1230, 830, rot=12) + g(knight(0, 0, .95, mood="open", flip=-1, plume="#5aa8e0"), 1450, 750, rot=22)
    b += alyosha(180, 860, 1.05, "day", "open", rh=(80, -200))
    r = R(25)
    for _ in range(9):
        x, y = r.uniform(950, 1150), r.uniform(220, 640)
        b += g(path("M0 0 q26 -20 56 -6 q-22 24 -56 6 Z", HEN2), x, y, 1.0, rot=r.randint(-40, 40))
    return svg(b)


# ---------------------------------------------------------------- VI
@art("26_snow", "Next day: Alyosha at the window watching the thick snow fall and wondering whether it was all a dream", [[.55, .4], [.3, .65], [.8, .4]], "snow")
def a26():
    b = room("#ffe3c8", "#c89264", 690, "#fbd6b4") + window(620, 90, 640, 520, "#bcd4f0", False, True)
    b += fence(606, 470, 640, 1240, holes=False) + henhouse(1100, 600, .45)
    r = R(26)
    b += "".join(circ(r.uniform(630, 1250), r.uniform(100, 590), r.uniform(5, 11), "#fff") for _ in range(70))
    b += alyosha(450, 860, 1.7, "day", "sad", rh=(104, -180), lh=(-70, -90))
    b += ell(210, 220, 150, 100, "#fdf4ff") + circ(300, 330, 22, "#fdf4ff") + circ(344, 372, 13, "#fdf4ff") + hen(196, 280, .75) + sparkles(5, 8, 90, 330, 140, 290, "#ffb43c")
    return svg(b)


@art("27_secondnight", "The second night: Alyosha sits up joyfully as Blackie flies up onto his blanket", [[.4, .55], [.75, .65], [.5, .3]])
def a27():
    b = night_room() + window(660, 100, 260, 310, shutters=True) + moonbeam(900, 260) + bed(1080, 780, 440, "#c88ab0", hang=70)
    b += alyosha(330, 710, 1.4, "night", "smile", lh=(-96, -150), rh=(110, -150))
    b += bed(160, 810, 760, "#7ab0d8")
    b += glow(730, 580, 170, .6) + hen(730, 668, 1.35, flip=-1, wings="up")
    return svg(b)


@art("28_dolls", "Two little china dolls hop down from the dressing table, nodding, and Alyosha cannot help giving them a bow", [[.62, .7], [.25, .55], [.75, .3]], "flicker")
def a28():
    b = night_room()
    b += rect(930, 130, 360, 380, GOLD, 170) + rect(954, 154, 312, 332, "#cfe4ff", 150) + path("M1010 260 L1130 180 M1010 340 L1160 240", "none", "#fff", 12)
    b += rect(860, 520, 500, 40, "#c86a6a", 14) + rect(890, 556, 30, 190, "#8a4a4a", 8) + rect(1300, 556, 30, 190, "#8a4a4a", 8) + candle(900, 520, 1.4, GOLD) + candle(1320, 520, 1.4, GOLD)
    b += doll(840, 840, 1.35, "#e8506a", tilt=-14) + doll(1080, 850, 1.35, "#4a90d0", tilt=14)
    b += g(alyosha(0, 0, 1.45, "day", "smile", lh=(30, -110), rh=(60, -90)), 420, 850, rot=14) + hen(1400, 870, 1.15, mood="cross", flip=-1)
    b += sparkles(28, 12, 740, 1200, 540, 700)
    return svg(b)


@art("29_armour", "Blackie taps the sleepy knights with her wing and they tumble apart: they were only empty suits of armour", [[.65, .65], [.3, .55], [.5, .3]], "flicker")
def a29():
    b = crystal_hall() + brass_door(800, 690, 260, 420) + chandelier(280, 130, .8) + chandelier(1320, 130, .8)
    metal, st = "#ccd6ea", 'stroke="#8a98b8" stroke-width="6"'
    def pile(x, y):
        p = path("M-90 -50 Q-100 -130 -20 -140 Q50 -130 40 -50 Z", metal, "#8a98b8", 6) + rect(20, -50, 150, 40, metal, 20, st) + rect(-170, -40, 130, 36, metal, 18, st)
        p += circ(90, -90, 56, metal, st) + rect(56, -100, 76, 22, "#55607e", 11) + path("M82 -142 Q60 -232 142 -212 Q114 -200 124 -180 Q150 -176 154 -158 Q118 -170 102 -140 Z", "#e8506a")
        p += path("M-170 -120 H-104 V-72 Q-108 -40 -137 -24 Q-166 -40 -170 -72 Z", "#7ab8e8", GOLD, 7) + path("M-60 -6 L200 -26", "none", "#a4743f", 12)
        return g(p, x, y)
    b += pile(1160, 800) + pile(1330, 690) + g(rect(-26, -50, 52, 100, metal, 24, st), 1000, 560, rot=40) + g(ell(0, 0, 34, 22, metal, st), 1420, 480, rot=-30)
    b += hen(640, 830, 2.0, wings="up") + alyosha(230, 860, 1.15, "day", "open", rh=(90, -190))
    return svg(b + sparkles(29, 16, 940, 1440, 420, 700))


@art("30_goldhall", "Alyosha alone in the little golden hall, where the ceiling is so low he can touch it and the golden armchair is as small as a doll's", [[.5, .6], [.22, .5], [.8, .6]], "flicker")
def a30():
    b = gold_hall() + rect(0, 0, 1600, 210, "#e8c070") + rect(0, 204, 1600, 20, "#c9952c") + "".join(star(x, 100, 30, "#fff3b0") for x in range(90, 1600, 190))
    b += "".join(candle(x, 640, 1.2, "#e8b030") for x in (80, 600, 1000, 1520)) + throne(800, 720, .62)
    b += alyosha(350, 870, 2.1, "day", "open", rh=(110, -318), lh=(-80, -90))
    b += hen(1280, 850, 1.3, flip=1)
    return svg(b)


# ---------------------------------------------------------------- VII
@art("31_people", "A side door opens and a crowd of little people in bright clothes and feathered hats walks in, chatting", [[.5, .65], [.2, .6], [.8, .6]], "flicker")
def a31():
    b = gold_hall() + brass_door(800, 690, 280, 450)
    cols = [("#4a90d0", "#7a4ab0", "#ff7a8a"), ("#e8685a", "#3f8a62", "#ffd36b"), ("#58a878", "#c0306a", "#8fb8ff"), ("#9a6ac0", "#3a6ab0", "#fff"), ("#e8a03c", "#8a4a4a", "#7ad0a0")]
    for i, x in enumerate((250, 520, 800, 1080, 1350)):
        c = cols[(i + 2) % 5]
        b += folk(x, 750, .82, *c, beard=i % 2 == 0)
    for i, x in enumerate((130, 390, 660, 940, 1210, 1470)):
        c = cols[i % 5]
        b += folk(x, 870, 1.02, *c, flip=1 if i % 2 == 0 else -1, beard=i in (1, 4), skirt=i in (2, 5), rh=(86, -140) if i % 2 == 0 else (62, -90))
    return svg(b)


@art("32_king", "The little king enters in a light green robe and a jewelled crown, with golden knights beside him and pages carrying his train", [[.5, .55], [.2, .65], [.8, .65]], "flicker")
def a32():
    b = gold_hall() + throne(800, 720, 1.05)
    for x, flip in ((210, 1), (400, 1), (1200, -1), (1390, -1)):
        b += knight(x, 800, .78, GOLD, "#d8284a", flip=flip, shield="#d8486a")
    b += folk(580, 840, .75, "#d8284a", "#d8284a", "#fff", rh=(86, -80)) + folk(1020, 840, .75, "#d8284a", "#d8284a", "#fff", lh=(-86, -80))
    b += king(800, 860, 1.4)
    return svg(b + sparkles(32, 22, 300, 1300, 230, 520))


@art("33_minister", "The minister, a little man in black with a raspberry cap and a starched neckcloth, bows to Alyosha: it is Blackie", [[.68, .55], [.28, .55], [.5, .3]], "flicker")
def a33():
    b = gold_hall() + folk(120, 760, .8, "#58a878", "#3a6ab0") + folk(1480, 760, .8, "#e8a03c", "#8a4a4a", skirt=True) + folk(800, 730, .7, "#9a6ac0", "#3f8a62", beard=True)
    b += alyosha(420, 860, 1.7, "day", "open", rh=(110, -150)) + minister(1080, 860, 1.65, rh=(34, -130), lh=(-110, -150))
    b += ell(790, 220, 170, 120, "#fff", 'stroke="#d8c8e8" stroke-width="6"') + hen(780, 290, .9) + circ(900, 360, 20, "#fff") + circ(940, 400, 12, "#fff")
    return svg(b)


@art("34_seed", "A little page brings forward a golden dish with a single hemp seed, as the king explains the one condition", [[.5, .55], [.22, .55], [.8, .55]], "flicker")
def a34():
    b = gold_hall() + throne(1260, 760, 1.0) + king(1260, 800, 1.15, "stern", lh=(-130, -190), rh=(80, -100))
    b += alyosha(330, 860, 1.7, "day", "smile", rh=(104, -140))
    b += folk(760, 860, 1.25, "#d8284a", "#d8284a", "#fff", lh=(-50, -150), rh=(50, -150))
    b += ell(760, 655, 120, 28, "#ffd76a", 'stroke="#c9952c" stroke-width="7"') + seed(760, 632, 1.15) + sparkles(34, 10, 660, 880, 500, 650)
    return svg(b)


# ---------------------------------------------------------------- VIII
@art("35_courtiers", "The courtiers crowd happily around Alyosha, thanking him and inviting him to see the garden, the animals and the hunt", [[.5, .6], [.2, .65], [.8, .65]], "flicker")
def a35():
    b = gold_hall() + alyosha(800, 830, 1.8, "day", "smile", lh=(-90, -110), rh=(90, -110))
    b += folk(300, 800, 1.0, "#9a6ac0", "#3a6ab0", rh=(110, -170)) + folk(1300, 800, 1.0, "#e8a03c", "#8a4a4a", lh=(-110, -170), skirt=True)
    b += folk(520, 880, 1.15, "#4a90d0", "#7a4ab0", rh=(100, -160), lh=(-60, -190)) + folk(1080, 880, 1.15, "#58a878", "#c0306a", lh=(-96, -150), beard=True) + minister(1470, 880, 1.1) + folk(130, 880, 1.05, "#e8685a", "#3f8a62", beard=True)
    for x, y in ((420, 300), (760, 250), (1180, 310)):
        b += g(path("M0 -20 C-30 -52 -62 -4 0 34 C62 -4 30 -52 0 -20 Z", "#ff8fa8"), x, y)
    return svg(b)


def garden_bg():
    b = rect(0, 0, 1600, 900, "url(#sky)")
    for x, y, h, c in ((90, 640, 400, "#e8788a"), (330, 590, 330, "#7ac890"), (560, 560, 280, "#b090e0"), (1050, 560, 290, "#80b8e8"), (1280, 600, 350, "#f4eef8"), (1500, 650, 420, "#c89468")):
        b += moss_tree(x, y, h, c) + horn_lamp(x - h*.16, y - h*.55) + horn_lamp(x + h*.2, y - h*.68, "#ffb8c8")
    b += path("M0 590 Q400 540 800 580 T1600 590 V900 H0 Z", "#7ac0a0")
    b += path("M760 570 Q640 700 360 900 H1180 Q960 700 840 570 Z", "#f0e0d0")
    r = R(36)
    for _ in range(90):
        t = r.random()
        y = 590 + t*300
        x = 800 + r.uniform(-1, 1) * (40 + t*330)
        b += gem(x, y, 7 + t*20, r.choice(("#ff6a7a", "#5ac880", "#7ab0ff", "#c088f0", "#e8f8ff", "#ffd36b")))
    return b


@art("36_garden", "The underground garden: paths of sparkling precious stones, trees made of coloured moss and countless little lamps", [[.5, .75], [.2, .4], [.8, .4]], "flicker")
def a36():
    b = garden_bg() + alyosha(600, 840, 1.3, "day", "open", lh=(-96, -190), rh=(80, -120)) + minister(1010, 840, 1.2, lh=(-100, -150))
    return svg(b + sparkles(37, 30, 100, 1500, 60, 520), "#4a4a90", "#a88ac8")


@art("37_menagerie", "The royal menagerie: a plump rat, a sleepy mole and a ferret wear shiny golden collars, to Alyosha's great amusement", [[.62, .7], [.25, .55], [.82, .65]], "flicker")
def a37():
    b = corridor("#c8b0c0")
    for x, y, kind in ((820, 760, "rat"), (1130, 800, "mole"), (1420, 750, "ferret")):
        b += ell(x, y + 14, 170, 40, "#e89aa8") + rect(x - 150, y - 90, 22, 100, "#c9952c", 8) + circ(x - 139, y - 100, 20, GOLD)
        b += "".join(ell(x - 126 + i*24, y - 66 + 34*math.sin(i/4*3.1), 13, 9, "none", f'stroke="{GOLD}" stroke-width="6"') for i in range(6))
        b += critter(x + 40, y, 1.5, kind, flip=1) + path(f"M{x+66} {y-60} q28 18 50 -6", "none", GOLD, 10)
    b += alyosha(240, 860, 1.5, "day", "smile", rh=(104, -190)) + minister(500, 860, 1.25, rh=(110, -140))
    return svg(b)


@art("38_feast", "A table laid with golden dishes of sweets, cakes and fruit, and glasses cut from diamonds, rubies and emeralds", [[.5, .65], [.22, .45], [.8, .45]], "flicker")
def a38():
    b = gold_hall() + alyosha(420, 760, 1.35, "day", "smile") + minister(1180, 760, 1.3, lh=(-120, -130)) + table(800, 880, 1300, "#fff3f8", trim="#d8486a")
    for x in (330, 640, 960, 1270):
        b += ell(x, 692, 112, 20, "#ffd76a", 'stroke="#c9952c" stroke-width="5"')
    b += rect(268, 622, 124, 68, "#f4c890", 16) + path("M262 632 Q330 570 398 632 Q364 656 330 636 Q296 656 262 632 Z", "#ff9cb0") + circ(330, 590, 16, "#e0364a")
    b += "".join(circ(x, y, 26, c) for x, y, c in ((600, 664, "#e0364a"), (650, 668, "#9ccc50"), (696, 662, "#ffb43c"), (624, 628, "#8a4ab0"), (672, 626, "#f0d040")))
    b += "".join(g(ell(0, 0, 22, 16, c) + path("M-20 0 l-18 -12 v24 Z M20 0 l18 -12 v24 Z", c), x, y) for x, y, c in ((926, 670, "#7ab0ff"), (990, 668, "#ff7a8a"), (958, 636, "#5ac880")))
    b += path("M1212 686 Q1190 620 1270 616 Q1350 620 1328 686 Z", "#e8a860") + path("M1230 646 l30 20 M1270 632 l30 24", "none", "#c8843c", 8)
    for x, c in ((490, "#ff6a7a"), (800, "#e8f8ff"), (1118, "#5ac880")):
        b += path(f"M{x-28} 600 H{x+28} L{x+18} 650 L{x} 660 L{x-18} 650 Z M{x-4} 658 h8 v32 h-8 Z M{x-22} 690 h44 v8 h-44 Z", c, "#8a98b8", 3) + star(x - 8, 618, 11, "#fff")
    return svg(b)


def stick_horse(x, y, s=1.0, col="#b8845a", rot=0):
    b = path("M-110 -10 L40 -130", "none", "#8a5a34", 20)
    b += path("M20 -126 Q30 -220 80 -240 Q150 -234 150 -188 Q118 -170 90 -184 Q86 -130 60 -112 Z", col) + path("M70 -234 L66 -282 L96 -240 Z", col)
    b += path("M52 -230 Q10 -200 22 -130", "none", "#5a3a28", 20) + circ(96, -212, 9, INK) + circ(99, -215, 3, "#fff") + path("M120 -180 Q100 -150 66 -148", "none", "#d8284a", 8)
    return g(b, x, y, s, 1, rot)


@art("39_stickhorses", "Grooms bring out hobby horses with carved wooden heads; the minister leaps onto his, and Alyosha's stick begins to prance", [[.4, .6], [.75, .65], [.2, .55]], "flicker")
def a39():
    b = gold_hall() + folk(180, 840, 1.1, "#58a878", "#8a4a4a", rh=(110, -130)) + stick_horse(330, 850, 1.0, "#d8a060")
    b += alyosha(720, 810, 1.4, "day", "open", lh=(30, -90), rh=(80, -110)) + stick_horse(770, 850, 1.6, "#b8845a", -6)
    b += minister(1210, 800, 1.25, lh=(20, -80), rh=(80, -170)) + stick_horse(1250, 850, 1.2, "#8a8a9a")
    b += path("M570 860 q-40 -10 -60 -40 M600 884 q-60 0 -90 -22", "none", "#c8a888", 8)
    return svg(b)


@art("40_hunt", "The hunt gallops along the underground passages on hobby horses, with horns blowing and a few rats scampering cheerfully ahead", [[.35, .6], [.75, .75], [.55, .4]], "flicker")
def a40():
    b = corridor("#c0aed0")
    def horn(x, y):
        return g(path("M0 0 Q50 10 80 -30", "none", GOLD, 14) + ell(84, -36, 14, 22, GOLD), x, y)
    b += folk(160, 700, .8, "#e8685a", "#3f8a62", rh=(70, -190)) + horn(216, 546) + stick_horse(190, 740, .9, "#8a8a9a", 4)
    b += minister(450, 790, 1.05, lh=(30, -90), rh=(90, -190)) + stick_horse(490, 840, 1.15, "#d8a060", -4)
    b += alyosha(790, 820, 1.2, "day", "smile", lh=(30, -90), rh=(96, -200)) + stick_horse(830, 870, 1.4, "#b8845a", -10)
    b += critter(1150, 720, 1.0, "rat") + critter(1360, 820, 1.2, "rat") + critter(1460, 660, .8, "rat")
    b += "".join(path(f"M{x} {y} h-70", "none", "#fff", 8) for x, y in ((90, 470), (320, 500), (680, 520), (1080, 640), (1270, 750)))
    return svg(b)


@art("41_chairs", "Back from the hunt, Alyosha and the minister sit side by side on little chairs and talk about the people under the ground", [[.35, .6], [.68, .6], [.5, .3]], "flicker")
def a41():
    b = gold_hall()
    for x in (560, 1040):
        b += rect(x - 120, 380, 240, 300, "#d8486a", 100, 'stroke="#ffd76a" stroke-width="18"') + rect(x - 130, 690, 260, 40, "#ffd76a", 16) + rect(x - 110, 724, 30, 100, "#c9952c", 9) + rect(x + 80, 724, 30, 100, "#c9952c", 9)
    b += alyosha(560, 790, 1.45, "day", "open", rh=(110, -130), lh=(-40, -90)) + minister(1040, 790, 1.4, lh=(-110, -160), rh=(40, -90))
    return svg(b + candle(200, 700, 2.0, "#e8b030") + candle(1400, 700, 2.0, "#e8b030"))


@art("42_cobbler", "Alyosha remembers a story about a cobbler who grew rich making tiny boots and shoes for the gnomes", [[.6, .45], [.22, .65], [.8, .65]], "flicker")
def a42():
    b = night_room()
    b += "".join(ell(x, y, rx, ry, "#fdf4ff") for x, y, rx, ry in ((980, 400, 540, 330), (600, 600, 60, 44), (510, 660, 30, 22)))
    cob = teacher(0, 0, 1.0, coat="#a8744a", lh=(-40, -130), rh=(60, -130))
    b += g(cob, 900, 620) + desk(940, 650, 380) + g(path("M-30 -50 H4 L10 -22 Q44 -20 44 0 H-30 Z", "#c0306a"), 900, 520, 1.2) + path("M960 450 l50 56", "none", "#8a98b8", 8)
    for x, y, c in ((620, 320, "#3f8a62"), (610, 430, "#c0306a"), (1300, 290, "#3a6ab0"), (1310, 410, "#d89030")):
        b += g(path("M-30 -50 H4 L10 -22 Q44 -20 44 0 H-30 Z", c) + rect(-32, -54, 40, 10, GOLD, 4), x, y, 1.3)
    b += folk(1220, 700, .65, "#58a878", "#c0306a", beard=True, lh=(-80, -130)) + folk(690, 700, .6, "#4a90d0", "#7a4ab0", rh=(80, -130))
    b += alyosha(220, 880, 1.3, "day", "smile", rh=(100, -170)) + minister(1470, 890, .95)
    return svg(b)


@art("43_asleep", "Alyosha's eyes close and he falls fast asleep while the minister is still telling his long story", [[.35, .6], [.7, .6], [.5, .3]], "flicker")
def a43():
    b = gold_hall()
    b += rect(430, 380, 280, 300, "#d8486a", 100, 'stroke="#ffd76a" stroke-width="18"') + rect(410, 690, 320, 40, "#ffd76a", 16) + rect(440, 724, 30, 100, "#c9952c", 9) + rect(670, 724, 30, 100, "#c9952c", 9)
    b += g(alyosha(0, 0, 1.45, "day", "sleep", lh=(-30, -90), rh=(40, -90)), 570, 790, rot=8) + minister(1050, 860, 1.4, lh=(-110, -170))
    b += "".join(f'<text x="{x}" y="{y}" font-family="Georgia, serif" font-weight="bold" font-size="{s}" fill="#7a6ab0">z</text>' for x, y, s in ((680, 330, 60), (740, 270, 80), (820, 200, 104)))
    return svg(b)


# ---------------------------------------------------------------- IX
@art("44_monday", "Monday morning: Alyosha recites the whole history lesson without a single mistake, the hemp seed safe in his pocket", [[.38, .55], [.75, .6], [.5, .25]])
def a44():
    b = schoolroom() + teacher(1250, 820, 1.4, "open", lh=(-120, -210), rh=(40, -150), hold=book_open(-110, -190, .9))
    b += alyosha(640, 850, 1.65, "day", "smile", lh=(-26, -100), rh=(100, -160)) + seed(610, 690, .55)
    b += desk(220, 880, 340) + boy(230, 800, .95, "#c0624a", mood="open") + desk(230, 880, 340)
    return svg(b + sparkles(44, 10, 760, 960, 380, 560, "#ffb43c"))


@art("45_praise", "Parents crowd into the school and the Director admires Alyosha, the famous pupil who knows every lesson", [[.5, .6], [.2, .55], [.8, .55]])
def a45():
    b = schoolroom("#ffe8c0")
    b += wife(180, 830, 1.0, tall=False, dress="#5a9a90", lh=(-70, -110), rh=(100, -190)) + teacher(390, 820, 1.1, coat="#7a5a3a", rh=(100, -180))
    b += wife(1420, 830, 1.0, tall=False, dress="#8a7ac8", lh=(-100, -190)) + boy(1280, 860, .75, "#58a878")
    b += director(590, 840, 1.25, lh=(-60, -100), rh=(110, -200)) + teacher(1060, 840, 1.3, lh=(-130, -180))
    b += alyosha(830, 860, 1.35, "day", "smile")
    return svg(b + sparkles(45, 20, 600, 1060, 260, 480, "#ffb43c"))


@art("46_proud", "Alyosha, grown proud, walks with his nose in the air while his schoolmates turn away", [[.45, .5], [.15, .65], [.82, .65]])
def a46():
    b = schoolroom("#e4dcf4") + boy(260, 830, 1.2, "#c0624a", "#4a3020", mood="sad") + boy(1200, 840, 1.2, "#5a82c0", "#c08040", mood="sad", flip=-1) + boy(1430, 800, 1.05, "#58a878", mood="stern")
    b += g(alyosha(0, 0, 1.75, "best", "proud", lh=(-60, -110), rh=(44, -104)), 760, 860, rot=-5)
    b += ell(1010, 240, 120, 90, "#fdf4ff") + circ(920, 340, 20, "#fdf4ff") + path("M960 280 L950 200 L990 236 L1010 180 L1030 236 L1070 200 L1060 280 Z", GOLD, "#e0a020", 6)
    return svg(b)


@art("47_pranks", "Alyosha folds paper birds and spins tops while the other boys are trying to study", [[.7, .55], [.25, .65], [.5, .3]])
def a47():
    b = schoolroom("#d8ecf6")
    b += boy(300, 790, 1.0, "#8a6ab8", mood="stern", lh=(-20, -120), rh=(30, -120)) + desk(300, 860, 360) + book_open(300, 730, .9)
    b += boy(690, 790, 1.0, "#58a878", "#c08040", mood="open", lh=(-20, -120), rh=(30, -120)) + desk(690, 860, 360) + book_open(690, 730, .9)
    b += alyosha(1200, 850, 1.55, "day", "smile", lh=(-120, -220), rh=(110, -190))
    plane = path("M0 0 L96 -22 L24 36 L26 12 Z", "#fff", "#8a98b8", 5)
    b += g(plane, 880, 430, 1.2) + g(plane, 560, 330, .9, -1) + g(plane, 1340, 260, 1.0, rot=-24) + path("M1000 470 q60 20 110 -10", "none", "#a8b8d8", 6, 'stroke-dasharray="14 14"')
    b += g(path("M-46 -50 Q0 -78 46 -50 L0 20 Z", "#e8506a") + rect(-7, -90, 14, 28, "#ffd36b", 6) + path("M-70 -20 q-16 16 -4 30 M70 -20 q16 16 4 30", "none", "#a8b8d8", 7), 1440, 850)
    return svg(b)


# ---------------------------------------------------------------- X
@art("48_silent", "Alyosha stands before the teacher and the class and cannot say a single word, because the seed is gone", [[.35, .55], [.75, .55], [.15, .7]])
def a48():
    b = schoolroom("#e8e4d0") + teacher(1160, 840, 1.45, "stern", lh=(-120, -200), rh=(40, -150), hold=book_open(-112, -180, .9))
    b += alyosha(640, 850, 1.7, "day", "cry", lh=(-26, -110), rh=(26, -110))
    b += boy(200, 860, 1.05, "#c0624a", mood="open") + boy(390, 880, .95, "#5a82c0", "#c08040", mood="open")
    b += ell(860, 280, 110, 80, "#fff", 'stroke="#c8c0d8" stroke-width="6"') + "".join(circ(x, 280, 14, "#8a80a8") for x in (820, 860, 900))
    return svg(b)


@art("49_search", "Locked in the bedroom, Alyosha searches everywhere for the little hemp seed, under the bed and among the pillows", [[.5, .75], [.2, .45], [.8, .5]])
def a49():
    b = room("#cfd8f0", "#c89264", 690, "#c2cdea") + window(660, 120, 280, 320, "#cfe8ff", False, True) + bed(60, 760, 480, "#7ab0d8", hang=70) + bed(1100, 760, 440, "#c88ab0")
    crawl = ell(0, -86, 130, 62, "#58a878") + path("M80 -50 L110 -6 M-60 -50 L-96 -8 L-150 -12", "none", "#6a7fb0", 36) + path("M70 -80 Q150 -50 168 -10", "none", "#58a878", 28) + circ(172, -6, 17, SKIN)
    crawl += path("M80 -190 Q40 -90 96 -80 L150 -110 Z", FAIR) + circ(140, -150, 58, SKIN) + path("M82 -150 Q82 -218 148 -212 Q200 -208 198 -158 Q170 -190 140 -184 Q108 -190 82 -150 Z", FAIR) + face(146, -144, 54, "sad")
    b += g(crawl, 700, 850, 1.25)
    b += g(ell(0, 0, 90, 46, "#fff", 'stroke="#d8d2e4" stroke-width="5"'), 360, 850, rot=-18) + g(book_open(0, 0, 1.2), 1300, 860, rot=12)
    return svg(b)


@art("50_bread", "Alyosha sits with the thick lesson book, a glass of water and a piece of rye bread, trying very hard to learn", [[.4, .6], [.72, .65], [.5, .25]], "flicker")
def a50():
    b = night_room() + window(680, 90, 260, 300) + bed(1130, 760, 420, "#c88ab0")
    b += rect(470, 420, 200, 300, "#8a5236", 40) + alyosha(570, 750, 1.5, "day", "sad", lh=(-50, -90), rh=(60, -90)) + table(720, 870, 760, "#e8d8c0", trim="#b8946a")
    b += book_open(580, 690, 1.35)
    b += path("M860 590 H940 L928 678 H872 Z", "#d6f0ff", "#8ab0d8", 6) + path("M866 620 H934", "none", "#8ab0d8", 5)
    b += path("M980 678 Q970 610 1030 608 Q1090 610 1080 678 Z", "#a87040") + path("M1000 636 l16 -12 M1034 634 l16 -12", "none", "#8a5230", 7) + candle(360, 678, 2.0, GOLD)
    return svg(b)


@art("51_alone", "At bedtime his schoolmates turn their backs and Alyosha sits alone on his bed, feeling very sorry", [[.35, .6], [.75, .6], [.5, .3]], "flicker")
def a51():
    b = night_room() + window(660, 100, 260, 300) + moonbeam(900, 260)
    b += bed(120, 810, 520, "#7ab0d8") + alyosha(400, 760, 1.35, "night", "cry", lh=(-20, -90), rh=(30, -90))
    b += path("M300 700 Q460 676 636 706 L636 760 Q460 780 300 750 Z", "#7ab0d8")
    for x, c, h, f in ((1060, "#a8d0b0", "#4a3020", 1), (1320, "#f0c0c8", "#c08040", -1)):
        b += boy(x, 860, 1.25, c, h, mood="shut", flip=f, lh=(-24, -100), rh=(24, -104))
    return svg(b)


@art("52_return", "Blackie has not forgotten him: in the night she flies up onto his bed with the lost hemp seed and speaks gently to him", [[.55, .55], [.25, .55], [.75, .7]])
def a52():
    b = night_room() + window(660, 90, 260, 300, shutters=True) + moonbeam(900, 240) + bed(1120, 780, 420, "#c88ab0", hang=70)
    b += alyosha(360, 720, 1.45, "night", "smile", lh=(-90, -100), rh=(120, -120)) + bed(150, 820, 860, "#7ab0d8")
    b += glow(760, 570, 220, .7) + hen(790, 680, 1.55, flip=-1) + seed(572, 548, .8)
    return svg(b + sparkles(52, 14, 480, 1000, 380, 620))


@art("53_seedback", "Daylight comes: Alyosha cradles the seed in his hands as Blackie warns him that faults are not so easy to lose", [[.35, .55], [.7, .55], [.5, .3]])
def a53():
    b = room("#ffd8c8", "#c89264", 690, "#fbcab8") + window(660, 90, 300, 340, "#ffe0b0", False) + circ(860, 330, 60, "#ffd36b") + bed(1120, 770, 420, "#c88ab0")
    b += alyosha(480, 860, 1.85, "night", "smile", lh=(-6, -104), rh=(40, -108)) + seed(512, 650, .85)
    b += hen(1060, 850, 1.7, flip=-1, wings="up", mood="cross")
    return svg(b)


# ---------------------------------------------------------------- XI
@art("54_recite", "Alyosha proudly rattles off all twenty pages while the teacher and the class stare in astonishment", [[.4, .5], [.75, .55], [.15, .7]])
def a54():
    b = schoolroom() + teacher(1200, 840, 1.45, "open", lh=(-120, -240), rh=(100, -220)) + boy(220, 860, 1.1, "#c0624a", mood="stern") + boy(1450, 880, .95, "#58a878", mood="open")
    b += boy(430, 880, 1.0, "#5a82c0", "#c08040", mood="open") + g(alyosha(0, 0, 1.7, "day", "proud", lh=(-60, -100), rh=(110, -230)), 760, 860, rot=-3)
    for x, y, a_ in ((620, 250, -16), (760, 190, 4), (900, 250, 18), (1000, 150, -6), (520, 160, 12)):
        b += g(rect(-34, -44, 68, 88, "#fffdf2", 8, 'stroke="#a8a0c0" stroke-width="4"') + path("M-20 -22 h40 M-20 -4 h40 M-20 14 h28", "none", "#a89a8a", 5), x, y, 1.0, rot=a_)
    return svg(b)


@art("55_teacher", "The teacher asks sternly when the lesson was learnt, the boys speak up, and Alyosha drops his eyes", [[.65, .45], [.38, .65], [.15, .65]])
def a55():
    b = schoolroom("#e4e0dc") + boy(170, 850, 1.15, "#c0624a", mood="stern", rh=(100, -150)) + boy(360, 870, 1.05, "#5a82c0", "#c08040", mood="open") + boy(1460, 860, 1.1, "#58a878", mood="sad")
    b += teacher(1130, 850, 1.55, "stern", lh=(-140, -170), rh=(80, -110)) + alyosha(690, 870, 1.55, "day", "sad", lh=(-20, -92), rh=(26, -92))
    return svg(b)


@art("56_ashamed", "Alyosha, in tears and very ashamed, begs to be forgiven, and his schoolmates feel sorry for him and plead for him", [[.45, .6], [.75, .5], [.18, .65]])
def a56():
    b = schoolroom("#dcd8e8") + teacher(1170, 850, 1.5, "sad", lh=(-130, -160), rh=(70, -110))
    b += boy(200, 850, 1.15, "#c0624a", mood="sad", rh=(96, -150), lh=(10, -130)) + boy(420, 870, 1.05, "#5a82c0", "#c08040", mood="sad", rh=(90, -160))
    b += alyosha(760, 870, 1.55, "day", "cry", lh=(20, -140), rh=(110, -140))
    return svg(b)


@art("57_telling", "Alyosha blurts out the secret, and pictures of the black hen, a knight and the little people appear above his head", [[.5, .65], [.3, .28], [.72, .28]])
def a57():
    b = schoolroom("#f0dcdc") + teacher(1270, 860, 1.4, "stern", lh=(-110, -200), rh=(80, -110)) + boy(190, 880, 1.0, "#c0624a", mood="open") + boy(380, 880, .95, "#58a878", mood="open")
    b += alyosha(720, 880, 1.45, "day", "open", lh=(-110, -190), rh=(110, -190))
    for x, y, rx, ry in ((420, 250, 190, 150), (800, 190, 170, 150), (1180, 230, 180, 150)):
        b += ell(x, y, rx, ry, "#fff", 'stroke="#d8c8e8" stroke-width="7"')
    b += circ(580, 420, 22, "#fff") + circ(760, 380, 18, "#fff") + circ(930, 390, 22, "#fff")
    b += hen(420, 330, 1.15) + knight(800, 316, .6) + folk(1120, 340, .72, "#4a90d0", "#7a4ab0") + king(1240, 340, .6)
    return svg(b)


# ---------------------------------------------------------------- XII
@art("58_sorrow", "That night Alyosha lies awake, sorry for what he has done and firmly making up his mind to be better", [[.35, .6], [.72, .7], [.6, .25]])
def a58():
    b = night_room() + window(690, 100, 260, 300, shutters=True) + moonbeam(900, 260)
    b += bed(110, 800, 640, "#7ab0d8") + lying(206, 614, "cry") + bed(1000, 800, 520, "#c88ab0", hang=88)
    return svg(b)


@art("59_minister", "The minister stands by the bed in his black suit and raspberry cap: he has come to say goodbye", [[.62, .55], [.28, .6], [.5, .35]], "flicker")
def a59():
    b = night_room() + window(120, 100, 240, 300, shutters=True) + moonbeam(700, 240)
    b += bed(1050, 780, 480, "#c88ab0", hang=70, lift=True) + glow(840, 600, 280, .7)
    b += alyosha(420, 720, 1.35, "night", "cry", lh=(-70, -110), rh=(120, -130)) + bed(130, 810, 520, "#7ab0d8")
    b += minister(860, 850, 1.55, "sad", lh=(-130, -160), rh=(60, -100))
    return svg(b)


@art("60_chain", "The minister shows the golden chain on his hands, and gently asks Alyosha to be as good a boy as before", [[.62, .55], [.32, .55], [.5, .75]], "flicker")
def a60():
    b = night_room() + window(660, 80, 280, 320, shutters=True) + moonbeam(900, 240) + glow(1000, 560, 330, .7)
    b += alyosha(520, 880, 1.75, "night", "cry", lh=(-70, -100), rh=(138, -112)) + minister(1020, 880, 1.8, "sad", chain=True)
    return svg(b)


@art("61_leaving", "Under the floor the little people set off with their carts and lanterns to find a new home far away; above, Alyosha listens with his ear to the boards", [[.4, .72], [.35, .25], [.75, .75]], "flicker")
def a61():
    b = rect(0, 0, 1600, 360, "#6d74ae") + window(1240, 60, 200, 230)
    b += rect(0, 360, 1600, 70, "#b37e52") + "".join(path(f"M{x} 360 v70", "none", "#8a5a38", 5) for x in range(90, 1600, 210))
    lie = ell(-20, -52, 170, 52, "#fdf6ff", 'stroke="#d9cdea" stroke-width="5"') + ell(-196, -30, 26, 16, SKIN) + path("M120 -70 Q200 -60 240 -6", "none", "#fdf6ff", 30) + circ(244, -2, 16, SKIN)
    lie += path("M100 -140 Q70 -40 130 -40 L180 -70 Z", FAIR) + circ(170, -64, 58, SKIN) + path("M114 -76 Q130 -136 190 -122 Q232 -106 228 -62 Q200 -100 172 -98 Q140 -104 114 -76 Z", FAIR) + face(174, -56, 52, "cry")
    b += g(lie, 540, 362, 1.1)
    b += rect(0, 430, 1600, 470, "#8a6a8a") + path("M0 520 Q400 470 800 520 T1600 500 V900 H0 Z", "#a888a8") + path("M0 790 Q500 750 900 790 T1600 770 V900 H0 Z", "#c8a8b0")
    def cart(x, y):
        c = rect(-90, -86, 180, 56, "#c8935a", 14) + ell(-30, -100, 50, 36, "#e8c890") + ell(34, -96, 44, 30, "#8fc8b8")
        c += "".join(circ(i, -20, 28, "#8a5a34") + circ(i, -20, 9, "#e8c890") for i in (-54, 54))
        return g(c, x, y)
    b += cart(560, 800) + cart(1180, 790)
    b += folk(160, 830, .85, "#9a6ac0", "#3a6ab0", mood="sad", rh=(90, -150)) + horn_lamp(238, 722)
    b += folk(360, 820, .8, "#58a878", "#c0306a", mood="sad", skirt=True) + folk(780, 840, .85, "#e8685a", "#3f8a62", mood="sad", beard=True, rh=(110, -80))
    b += folk(930, 850, .55, "#e8a03c", "#8a4a4a", mood="sad", skirt=True) + minister(1410, 850, 1.0, "sad", chain=True) + folk(1010, 850, .85, "#4a90d0", "#7a4ab0", mood="sad", rh=(100, -90))
    b += horn_lamp(1300, 640) + horn_lamp(660, 650)
    return svg(b)


@art("62_doctor", "Alyosha rests in bed with a cool cloth on his forehead while the kind doctor looks after him", [[.3, .6], [.7, .5], [.5, .3]])
def a62():
    b = room("#d8ecd8", "#c89264", 690, "#cae2ca") + window(640, 100, 300, 320, "#cfe8ff", False, True)
    b += bed(110, 810, 700, "#7ab0d8") + lying(206, 624, "sleep") + g(rect(-34, -12, 68, 24, "#d6f0ff", 10, 'stroke="#8ab0d8" stroke-width="4"'), 212, 592, rot=4)
    b += doctor(1020, 850, 1.45) + wife(1370, 840, 1.15, "sad", tall=False, dress="#8a7ac8", lh=(-50, -140), rh=(50, -140))
    return svg(b)


@art("63_good", "Spring has come: Alyosha is well again, kind and modest, studying happily among his friends", [[.5, .6], [.2, .35], [.8, .6]], "leaves")
def a63():
    b = room("#fff0c8", "#c89264", 690, "#fbe6b0")
    for x in (130, 1190):
        b += window(x, 120, 280, 340, "#bfe9ff", False) + circ(x + 70, 390, 70, "#7ac870") + circ(x + 160, 410, 60, "#9ad880") + "".join(circ(x + 30 + i*44, 380 + 30*(i % 2), 11, "#ff9cb8") for i in range(5)) + circ(x + 210, 200, 36, "#ffd36b")
    b += boy(470, 830, 1.2, "#c0624a", "#4a3020", rh=(100, -130)) + boy(1130, 830, 1.2, "#5a82c0", "#c08040", lh=(-100, -130))
    b += alyosha(800, 800, 1.45, "day", "smile", lh=(-50, -130), rh=(50, -130)) + table(800, 880, 760, "#fffaf0", trim="#58a878") + book_open(800, 718, 1.35)
    return svg(b)


# ---------------------------------------------------------------- covers
def cover(ru=False):
    b = sparkles(99, 55, 0, 3000, 1150, 2400, "#fff6c0", 40) + sparkles(98, 10, 0, 3000, 40, 200, "#fff6c0", 30) + glow(1500, 1900, 1200, .75) + circ(2560, 1300, 150, "#fff3b0")
    b += path("M0 2500 Q700 2380 1500 2480 T3000 2420 V3000 H0 Z", "#eef4ff") + path("M0 2760 Q900 2660 1700 2780 T3000 2700 V3000 H0 Z", "#d8e4fa")
    b += g(alyosha(0, 0, 1.0, "coat", "smile", lh=(-86, -160), rh=(100, -140)), 950, 2790, 4.4)
    b += g(hen(0, 0, 1.0, flip=-1, wings="up"), 2080, 2760, 5.0)
    b += g(seed(0, 0, 1.0), 1470, 2130, 1.6)
    for x, y, s in ((300, 2760, 2.4), (2760, 2780, 2.4), (1500, 2900, 2.0)):
        b += candle(x, y, s * 1.4, GOLD)
    text = lambda t, y, size, col, extra="": f'<text x="1500" y="{y}" text-anchor="middle" font-family="Georgia, serif" font-size="{size}" fill="{col}" {extra}>{t}</text>'
    if ru:
        b += text("АНТОНИЙ ПОГОРЕЛЬСКИЙ", 330, 100, "#ffe39a", 'letter-spacing="24"') + text("Чёрная курица", 700, 300, "#fff", 'font-weight="bold"') + text("или Подземные жители", 990, 170, "#fff3c8")
    else:
        b += text("ANTONY POGORELSKY", 330, 100, "#ffe39a", 'letter-spacing="30"') + text("The Black Hen", 700, 320, "#fff", 'font-weight="bold"') + text("or The Underground Dwellers", 990, 150, "#fff3c8")
    b += rect(1200, 1100, 600, 10, GOLD, 5)
    return svg(b, "#3a3f86", "#c88ab8", 3000, 3000)


FILES = {n: v[0] for n, v in REG.items()}
FILES.update({"cover": cover, "cover_ru": lambda: cover(True)})
if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for n, fn in FILES.items():
        open(f"art/{n}.svg", "w", encoding="utf-8").write(fn())
    print(len(FILES), "svg files")

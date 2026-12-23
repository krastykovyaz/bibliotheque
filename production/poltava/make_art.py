#!/usr/bin/env python3
"""Illustrations and covers for Poltava: flat storybook-epic style, Ukraine in the summer of 1709 and the night steppe. The executions and
the battle are shown with restraint (no blood, no axe, no falling man).  Run in this folder:  python3 make_art.py && python3 render.py"""
import os
from artlib import *

KHATA, THATCH = "#efe8d8", "#b98d46"
MAZ = dict(coat="#6c1f24", trim=GOLD, cap="sable", capc=CRIM, hair="#b9b4ae", beard="#d9d5ce")
KOCH = dict(coat="#2f5183", trim="#c8a878", cap="sable", capc=GREEN, hair="#8a837a", beard="#a39b90")
PETER = dict(coat="#2f6a4a", trim=GOLD, cap="tricorn", capc=GOLD, hair="#2a1c18", belt=CRIM)
CHARLES = dict(coat="#2f4f8f", trim="#e8d27a", cap="tricorn", capc="#e8d27a", hair="#c9a45a", belt="#e8d27a")


def khata(x, y, s=1.0, lit=True):
    f = "#ffd06a" if lit else "#3a4668"
    g = rect(-120, -130, 240, 130, KHATA) + path("M-160 -122 L-70 -238 Q0 -262 70 -238 L160 -122 Z", THATCH) + path("M-140 -140 H140 M-112 -176 H112", "none", "#8a6630", 7)
    g += rect(-22, -88, 44, 88, "#6a4026", 4) + rect(-92, -92, 42, 44, f) + rect(50, -92, 42, 44, f)
    return at(x, y, s, g)


def wattle(x0, x1, y):
    g = "".join(path(f"M{x} {y} V{y-90}", "none", DWOOD, 12) for x in range(x0, x1, 44))
    return g + "".join(path(f"M{x0} {y-22-i*22} Q{(x0+x1)/2} {y-6-i*22} {x1} {y-22-i*22}", "none", "#8a6238", 9) for i in range(3))


def ranks(x0, x1, y, col, s=.5, n=12, seed=1, flip=1):
    """A line of soldiers with bayonets."""
    r = R(seed)
    out = ""
    for i in range(n):
        x = x0 + (x1 - x0) * i / (n - 1)
        yy = y + r.randint(-8, 8)
        out += path(f"M{x+22*flip*s*2:.0f} {yy-60*s:.0f} l{66*flip*s:.0f} {-330*s:.0f}", "none", "#4a3226", 5) + path(f"M{x+88*flip*s:.0f} {yy-390*s:.0f} l{12*flip*s:.0f} {-58*s:.0f}", "none", SILVER, 4)
        out += person(round(x), yy, s, col, "#e8e0c8", "tricorn", "#e8e0c8", arms=((-40, -120), (50 * flip, -130)), mood="angry", flip=flip)
    return out


def flag(x, y, col, h=300, w=150, emblem=GOLD):
    return path(f"M{x} {y} V{y-h}", "none", DWOOD, 9) + path(f"M{x} {y-h} q{w*.5} -26 {w} 6 l-6 {w*.62} q{-w*.5} -26 {-w+6} 4 Z", col) + circ(x + w * .46, y - h + w * .3, 16, emblem) + circ(x, y - h - 8, 9, GOLD)


@art("1_kochubey", "Kochubey’s farm near Poltava: white thatched houses, orchards, wide meadows and horses grazing free", [[0.3, 0.6], [0.72, 0.7], [0.55, 0.3]], "leaves")
def s1():
    b = circ(1280, 190, 80, "#fff0c2") + cloud(350, 170, 1.4) + cloud(840, 110, 1.0, op=.8) + ground(520, "#8fae5a", 3) + forest(4, 540, 9, "#3f6b3a", "#5c8a47", .75)
    b += ground(600, "#a9bf60", 5) + khata(390, 650, 1.25) + khata(150, 620, .8) + wattle(40, 660, 700) + leafy(660, 660, 1.2) + ground(730, "#bfc86a", 8)
    b += horse(980, 760, .9, "#6a3c24") + horse(1270, 720, .72, "#2c2428", flip=-1) + horse(1430, 810, 1.0, "#a8744a", "#5a3a2a", flip=-1) + grass(2, 850, 90, "#7f9a44") + flowers(3, 800, 40, dy=70)
    return svg(b, "#8fc3e4", "#f4e6c0")


@art("2_maria", "Young Maria stands by a tall poplar at sunset, the lit windows of her father’s house behind her", [[0.42, 0.55], [0.75, 0.6], [0.2, 0.35]], "leaves")
def s2():
    b = glow(300, 420, 420, .35, "#ffd9a0") + circ(300, 420, 90, "#ffe7b0") + ground(600, "#6f8a52", 2) + khata(1150, 660, 1.35) + wattle(880, 1580, 710)
    b += poplar(820, 720, 600) + poplar(950, 690, 460) + poplar(1470, 700, 520) + ground(740, "#88a055", 6) + flowers(5, 750, 60, dy=110)
    b += woman(620, 820, 1.8, "#2f5183", GOLD, "#3a2418", "kokoshnik", CRIM, arms=((-20, -130), (30, -132)))
    return svg(b, "#5f6ea8", "#f2b98a")


@art("3_flight", "A moonlit night by the river: two riders gallop away from the sleeping house while a fisherman looks up from his boat", [[0.62, 0.55], [0.2, 0.75], [0.8, 0.2]])
def s3():
    b = stars(3, 120) + moon(1330, 170) + ground(560, "#1d2c46", 3) + khata(190, 590, .8) + poplar(330, 600, 300, "#13243a") + poplar(70, 590, 260, "#13243a")
    b += path("M0 660 Q500 620 900 700 T1600 690 V900 H0 Z", "#2c4a74") + "".join(path(f"M{x} {y} h90", "none", "#a9c4ee", 5, .5) for x, y in ((1230, 730), (1300, 770), (1180, 820), (700, 760)))
    b += ground(645, "#27405a", 9).replace("V900 H0 Z", "V680 Q900 690 0 650 Z")
    b += rider(1080, 660, 1.05, "#171016", "#08060a", coat="#6c1f24", trim=GOLD, cap="sable", beard="#d9d5ce")
    b += rider(820, 670, .95, "#3a2420", coat="#3d6a4c", cap="kerchief", capc=CRIM)
    b += path("M150 790 Q330 860 500 786 Z", "#3a2418") + person(310, 800, .7, "#5a5040", "#c8a878", None, arms=((-60, -130), (70, -160))) + path("M360 690 L520 830", "none", "#8a6238", 6)
    b += path("M0 850 Q600 830 1600 870 V900 H0 Z", "#16263c") + grass(7, 880, 60, "#20364a")
    return svg(b, "#0f1838", "#33548a")


@art("4_messenger", "A Cossack rides through the night steppe under the stars, carrying Kochubey’s letter sewn into his cap", [[0.5, 0.55], [0.75, 0.2], [0.2, 0.7]])
def s4():
    b = stars(9, 200, 520) + moon(260, 180, 54) + ground(640, "#2b3a52", 4) + ground(710, "#34465a", 11) + grass(11, 720, 90, "#56706a", 80)
    b += rider(800, 790, 1.55, "#5a3222", "#1c100c", coat="#2f5183", trim=GOLD, cap="sable", capc=CRIM, hair="#2a1c18", mood="angry")
    b += path("M560 560 h-190 M590 630 h-240 M540 700 h-150", "none", "#8fa6c8", 7, .5) + ground(840, "#22304a", 7) + grass(12, 870, 120, "#46605c", 90)
    return svg(b, "#101a3c", "#4a5f92")


@art("5_night", "The quiet Ukrainian night: the moon over Belaya Tserkov, silver poplars, the hetman’s garden and the old castle with one lit window", [[0.68, 0.45], [0.25, 0.25], [0.3, 0.75]])
def s5():
    b = stars(5, 170, 480) + moon(380, 190, 70) + ground(600, "#1b2c42", 2)
    wall = "#8a93ad"
    b += rect(900, 330, 420, 300, wall) + rect(1220, 330, 100, 300, "#6c7590") + "".join(rect(x, 298, 44, 40, wall) for x in range(904, 1300, 80))
    b += rect(1300, 230, 150, 400, "#79829c") + path("M1286 232 L1375 90 L1464 232 Z", "#2e3a55") + rect(830, 270, 130, 360, "#99a1ba") + path("M818 272 L895 150 L972 272 Z", "#2e3a55")
    b += rect(1356, 320, 38, 62, "#ffd06a", 19) + path("M1366 320 v62 M1384 320 v62", "none", "#3a2a20", 4) + rect(1060, 500, 100, 130, "#2a2c40", 50)
    b += "".join(rect(x, 420, 30, 52, "#3a4260", 15) for x in (940, 1020, 1180, 1250))
    b += ground(660, "#20384a", 6) + "".join(poplar(x, y, h, c) for x, y, h, c in ((110, 800, 560, "#5c8088"), (240, 770, 440, "#4a6c78"), (600, 760, 420, "#4a6c78"), (720, 800, 520, "#5c8088"), (1540, 800, 520, "#4a6c78")))
    b += path("M300 900 Q520 720 1110 640 L1150 650 Q640 760 620 900 Z", "#44566a") + flowers(8, 790, 40, 800, 1500, 80) + ground(850, "#14263a", 3)
    return svg(b, "#0c1434", "#2f4a80")


@art("6_prison", "Kochubey, in irons, sits in the tower cell by a small candle, looking up at the barred night sky", [[0.4, 0.55], [0.72, 0.3], [0.55, 0.8]], "flicker")
def s6():
    b = "".join(rect(x + (y // 90 % 2) * 80, y, 152, 82, "#39333f", 8) for y in range(0, 630, 90) for x in range(-80, 1600, 160)) + rect(0, 630, 1600, 270, "#2a242c")
    b += rect(1050, 120, 240, 300, "#1b2a58", 110) + stars(2, 0) + "".join(circ(x, y, 3, "#fff6d8") for x, y in ((1100, 190), (1210, 160), (1180, 280), (1090, 330))) + path("M1110 130 V420 M1170 120 V420 M1230 130 V420 M1050 270 H1290", "none", "#14101a", 14)
    b += path("M1050 420 L820 900 H1500 L1290 420 Z", "#8fa6d8", None, 0, .14)
    b += rect(300, 700, 560, 40, DWOOD, 8) + rect(330, 740, 26, 90, DWOOD) + rect(800, 740, 26, 90, DWOOD)
    b += person(580, 860, 2.0, "#4a4658", "#8a7a66", None, hair="#8a837a", beard="#a39b90", arms=((-20, -110), (20, -110)), mood="sad", tilt=8)
    b += path("M520 648 Q580 700 640 648", "none", "#9aa2b8", 10) + circ(530, 645, 22, "none") + path("M510 640 h44 M626 640 h44", "none", "#9aa2b8", 18)
    b += rect(1000, 700, 140, 18, DWOOD) + rect(1060, 718, 20, 130, DWOOD) + candle(1070, 700, 80)
    return svg(b, "#2a2430", "#1c1820")


@art("7_morning", "After the execution the field empties: mother and daughter hurry too late along the dusty road, while a priest in black prays", [[0.3, 0.65], [0.75, 0.55], [0.5, 0.25]])
def s7():
    b = cloud(300, 180, 1.6, "#d9b9a8", .8) + cloud(1100, 130, 1.2, "#d9b9a8", .7) + ground(540, "#8a8a62", 4) + forest(9, 545, 10, "#4f5e48", "#667052", .55)
    b += ground(600, "#a99a68", 2) + path("M0 900 Q500 760 900 660 Q1100 610 1600 590 L1600 625 Q1150 650 980 700 Q720 790 520 900 Z", "#c9b084")
    b += rect(1090, 560, 300, 26, "#5a4030") + "".join(rect(x, 586, 20, 60, "#4a3226") for x in (1100, 1230, 1360)) + person(1450, 700, .75, BLACK, "#8a8290", "skufia", hair="#8a837a", beard="#c8c0b8", arms=((-14, -150), (14, -150)), mood="bowed")
    b += woman(380, 830, 1.35, "#4a4658", "#8a8290", "#8a837a", "kerchief", "#2e2a38", arms=((20, -160), (70, -130)), mood="sad", braid=False)
    b += woman(560, 800, 1.3, "#6c3a48", "#c8a878", "#3a2418", "kerchief", "#8a2a2c", arms=((10, -150), (80, -160)), mood="pale") + grass(3, 850, 70, "#77704a", 60)
    return svg(b, "#8d86a0", "#e8b98a")


@art("8_battle", "Poltava: the Russian ranks in green and the Swedish ranks in blue meet across the plain amid cannon smoke and banners", [[0.25, 0.6], [0.75, 0.6], [0.5, 0.3]])
def s8():
    b = ground(470, "#9a8f60", 3) + forest(2, 480, 12, "#5a6040", "#6e7248", .45) + ground(530, "#a89a64", 8)
    b += smoke(620, 470, 1.7) + smoke(940, 430, 2.0, "#c9c4be") + smoke(800, 540, 1.6, "#e6e2dc") + flag(150, 660, "#f0ece0", 380, 170, "#2f5183") + flag(1450, 660, "#2f4f8f", 380, -170, "#e8d27a")
    b += ranks(90, 560, 660, "#2f6a4a", .62, 7, 2) + ranks(1040, 1510, 660, "#2f4f8f", .62, 7, 5, -1) + cannon(200, 850, 1.5) + cannon(1400, 850, 1.5, -1) + smoke(430, 770, 1.3) + smoke(1170, 770, 1.3)
    b += ranks(420, 700, 800, "#2f6a4a", .72, 4, 7) + ranks(900, 1180, 800, "#2f4f8f", .72, 4, 9, -1) + "".join(circ(x, y, 17, "#23222c") for x, y in ((700, 330), (900, 260), (820, 390)))
    b += grass(5, 870, 80, "#6e6a40", 60)
    return svg(b, "#7c88a0", "#e3c9a0")


@art("9_peter", "Peter, on horseback, rides before his regiments, his eyes shining, as their cheer rolls over the plain", [[0.47, 0.35], [0.2, 0.7], [0.8, 0.7]])
def s9():
    b = glow(820, 250, 520, .5, "#fff0b8") + ground(560, "#a89a64", 4) + ranks(40, 520, 650, "#2f6a4a", .5, 9, 3) + ranks(1090, 1560, 650, "#2f6a4a", .5, 9, 4)
    b += flag(130, 650, "#f0ece0", 330, 150, "#2f5183") + flag(1400, 650, "#a8302c", 330, 150)
    b += ground(690, "#b9a868", 9) + rider(780, 858, 1.75, "#ece6da", "#b9b0a0", arms=((-10, -130), (108, -250)), mood="angry", **PETER)
    b += path("M958 262 L1040 90", "none", SILVER, 13) + path("M944 276 l34 14", "none", GOLD, 12) + grass(8, 870, 90, "#7a7040", 60)
    return svg(b, "#6f92c4", "#f6dca0")


@art("10_flight", "In the twilight steppe the wounded king and the old hetman ride side by side toward the south", [[0.35, 0.6], [0.68, 0.6], [0.8, 0.25]])
def s10():
    b = circ(230, 560, 110, "#f4a05a") + glow(230, 560, 420, .35, "#ff9a5a") + ground(600, "#4e3a4a", 3) + ground(690, "#5a4650", 6) + grass(4, 700, 100, "#8a6a5a", 70)
    b += rider(1110, 770, 1.25, "#2c2428", mood="sad", arms=((-30, -120), (60, -120)), **CHARLES) + rider(640, 800, 1.35, "#6a4030", mood="sad", **MAZ)
    b += stars(6, 40, 200) + ground(850, "#3a2a3a", 2) + grass(5, 880, 90, "#6a4a50", 80)
    return svg(b, "#2b2f62", "#d97a58")


@art("11_maria", "By the dark Dnieper at night Maria appears, pale and in rags, before the sleeping camp of the fugitives", [[0.42, 0.5], [0.75, 0.72], [0.8, 0.2]])
def s11():
    b = stars(12, 150, 420) + moon(1290, 180, 66) + ground(520, "#1c2844", 6) + path("M0 560 Q500 530 1000 580 T1600 560 V700 H0 Z", "#2a477a") + "".join(path(f"M{x} {y} h100", "none", "#a9c4ee", 5, .5) for x, y in ((1190, 590), (1240, 630), (1160, 662)))
    b += ground(690, "#26344a", 4) + path("M0 700 Q120 540 300 690 Z", "#31405a") + path("M1380 720 Q1500 560 1620 700 Z", "#31405a")
    b += woman(640, 850, 1.85, "#8f8a9a", "#6a6478", "#4a3428", None, arms=((-40, -150), (72, -170)), mood="pale", loose=True)
    b += rect(930, 780, 420, 56, "#4a2c22", 26) + person(1000, 800, 1.0, "#6c1f24", GOLD, None, hair="#b9b4ae", beard="#d9d5ce", arms=((-60, -150), (60, -150)), rot=78, mood="angry").replace("rotate(78)", "rotate(78)")
    b += glow(1480, 790, 160, .6, "#ff9a3a") + path("M1480 790 q-34 30 0 46 q34 -16 0 -46", "#ffb040") + path("M1440 845 l90 -10 M1440 830 l90 18", "none", DWOOD, 11)
    return svg(b, "#0d1536", "#34508a")


@art("12_oaks", "A century later: the old row of oaks at Dikanka, the white church and a blind minstrel singing to the village girls", [[0.3, 0.65], [0.75, 0.45], [0.5, 0.3]], "leaves")
def s12():
    b = cloud(420, 150, 1.3) + cloud(1150, 210, 1.0, op=.8) + ground(560, "#8fae5a", 5) + church(1240, 620, 1.15) + forest(3, 600, 6, "#2f5a3c", "#48764a", 1.5).replace("", "")
    b += church(1240, 640, 1.2) + ground(660, "#a5ba62", 2) + leafy(100, 700, 1.7) + leafy(1520, 720, 1.6)
    b += person(430, 850, 1.5, "#6a5a40", "#c8a878", "sable", CRIM, hair="#c8c0b8", beard="#e0dcd4", arms=((-30, -120), (40, -140)), mood="closed") + gusli(445, 690, .75, -10)
    b += woman(700, 850, 1.25, "#a8302c", GOLD, "#3a2418", "kokoshnik", GREEN, arms=((-40, -130), (20, -130))) + woman(860, 835, 1.1, "#2f5183", GOLD, "#b98a45", "kerchief", CRIM)
    b += flowers(9, 800, 60, dy=90)
    return svg(b, "#8cbfe0", "#f6e2bc")


def cover(ru=False):
    b = glow(1500, 1750, 1200, .5, "#ffe2a0") + circ(1500, 1740, 360, "#ffedbc")
    b += path("M0 2150 Q800 2040 1500 2130 T3000 2100 V3000 H0 Z", "#8a6a3a") + smoke(460, 2080, 3.2, "#e8d8c0", .85) + smoke(2500, 2080, 3.4, "#e8d8c0", .85)
    b += ranks(160, 920, 2350, "#2f6a4a", 1.15, 6, 2) + ranks(2080, 2840, 2350, "#2f4f8f", 1.15, 6, 5, -1) + flag(230, 2350, "#f0ece0", 850, 340, "#2f5183") + flag(2770, 2350, "#2f4f8f", 850, -340, "#e8d27a")
    b += path("M0 2450 Q700 2360 1500 2470 T3000 2420 V3000 H0 Z", "#5a4428")
    b += rider(1440, 2760, 4.3, "#ece6da", "#b9b0a0", arms=((-10, -130), (108, -250)), mood="angry", **PETER) + path("M1918 1673 L2090 1270", "none", SILVER, 27) + path("M1888 1703 l72 29", "none", GOLD, 25)
    b += grass(3, 2900, 120, "#3a2c1a", 140, 0, 3000)
    author = "АЛЕКСАНДР ПУШКИН" if ru else "ALEXANDER PUSHKIN"
    title = "Полтава" if ru else "Poltava"
    b += f'<text x="1500" y="300" text-anchor="middle" font-family="Georgia, serif" font-size="112" letter-spacing="24" fill="#ffe08a">{author}</text><path d="M1180 390 H1820" stroke="#e0ac3c" stroke-width="8"/>'
    b += f'<text x="1500" y="840" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="440" fill="#fff8e8">{title}</text>'
    return svg(b, "#1c2650", "#e39a68", 3000, 3000)


def write():
    os.makedirs("art", exist_ok=True)
    for n, (fn, *_) in REG.items():
        open(f"art/{n}.svg", "w", encoding="utf-8").write(fn())
    open("art/cover.svg", "w", encoding="utf-8").write(cover())
    open("art/cover_ru.svg", "w", encoding="utf-8").write(cover(True))


if __name__ == "__main__":
    write()
    print("wrote", len(REG), "pictures and 2 covers")

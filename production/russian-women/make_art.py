#!/usr/bin/env python3
"""Illustrations and covers for Russian Women: flat storybook style (helpers in lib_art.py).  Run in this folder:  python3 make_art.py"""
import math, os
from lib_art import *
from lib_art import REG, R

SNOW, SNOW_D = "#e8eef6", "#c4d0e2"


def snowfall(seed, n=220, h=900, w=1600, r0=2, r1=6, op=.85):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, h), round(r.uniform(r0, r1)), "#ffffff", op) for _ in range(n))


def snowground(y=640, seed=4):
    return hills(y, SNOW, seed, 26) + hills(y + 110, SNOW_D, seed + 3, 22) + hills(y + 190, SNOW, seed + 5, 18)


def firs(y, n, seed, s0=.6, s1=1.1, col="#2c4a52", x0=0, x1=1600):
    r = R(seed)
    return "".join(pine(x0 + (x1 - x0) * (i + r.uniform(.1, .9)) / n, y + r.uniform(-14, 14), r.uniform(s0, s1), col) for i in range(n))


def kibitka(x, y, s=1.0, col="#3a2c34", flip=1):
    """A covered sledge-coach."""
    g = path("M-200 -16 H160 Q214 -20 222 -78", "none", "#2a1c18", 14) + path("M-140 -18 V-60 M100 -18 V-60", "none", "#2a1c18", 12)
    g += path("M-180 -60 H130 L122 -150 Q110 -232 -30 -234 Q-170 -232 -176 -150 Z", col) + rect(-60, -186, 96, 74, "#ffd37a", 18) + path("M-12 -186 v74", "none", col, 8)
    g += path("M-180 -92 H130", "none", GOLD, 7) + rect(122, -122, 48, 62, "#5a3a26", 6)
    return at(x, y, s, g, flip)


def troika(x, y, s=1.0, flip=1):
    g = horse(70, -26, .85, "#4a3020") + horse(130, -8, .9, "#8a5a36") + horse(36, 6, .95, "#5a3a26")
    g += path("M150 -250 Q215 -330 280 -240", "none", "#c2473a", 14) + circ(215, -290, 12, GOLD) + path("M-110 -110 L40 -150", "none", DWOOD, 8)
    return at(x, y, s, g, flip)


def floor(col="#5a3a2c", y=700):
    return rect(0, y, 1600, 900 - y, col) + "".join(path(f"M0 {y+k} H1600", "none", "#00000033", 3) for k in range(40, 200, 48))


def curtain(x, flip, col="#7a2a34"):
    return at(x, 0, 1, path("M0 0 H170 Q130 220 60 420 Q90 560 130 700 H0 Z", col) + path("M20 420 H92", "none", GOLD, 16), flip)


@art("1_departure", "At night in Petersburg a fine covered sledge-coach with a troika waits before a lit mansion; a young woman in black bids her old father farewell", [[0.35, 0.65], [0.7, 0.55], [0.5, 0.2]])
def p1():
    b = moon(1380, 160, 46) + skyline(590, 3, .5, ("#4a4a66", "#56506a", "#3e4660"), hmin=120, hmax=230) + rect(0, 590, 1600, 310, SNOW_D) + hills(760, SNOW, 6, 16)
    b += kibitka(640, 800, 1.35) + troika(880, 800, 1.0) + woman(300, 830, 1.15, "#23232e", "#8a8a9a", arms=((-54, -116), (60, -170)), mood="sad")
    b += man(170, 830, 1.2, coat="#2c3a5a", trim=GOLD, hair="#d8d4cc", beard=None, mood="sad", arms=((-60, -100), (64, -160)))
    return svg(b + snowfall(2, 150), "#141c3a", "#4a5478")


@art("2_station", "At a snowbound posting station an old governor in a fur coat bows before the young Princess beside her coach", [[0.5, 0.65], [0.2, 0.6], [0.8, 0.5]])
def p2():
    b = clouds(5, "#e8e4ec", 6, 60, 260, .7) + hills(560, "#b8c6dc", 8, 40) + snowground(600, 5) + house(280, 720, 1.5, "#8a6a52", "#4a3a3a") + rect(100, 468, 360, 16, SNOW)
    b += kibitka(1260, 800, 1.2, flip=-1) + man(640, 820, 1.35, coat="#4a3a2c", trim=GOLD, cap="tall", capc="#2c3048", hair="#c9c5c8", beard="#d8d4cc", tilt=10, arms=((-50, -130), (80, -150)))
    b += woman(920, 830, 1.4, "#23232e", "#b08a5a", arms=((-70, -150), (40, -130)), shawl="#8a6a4a")
    return svg(b + snowfall(8, 90), "#7488ac", "#e4d8dc")


@art("3_grandmother", "By the fire an old grandmother writes her memoirs at a table while her grandchildren gather round", [[0.35, 0.55], [0.7, 0.65], [0.8, 0.25]])
def p3():
    b = floor() + window(1180, 140, 240, 300, "#2a3452", seed=7) + curtain(0, 1) + curtain(1600, -1)
    b += rect(560, 180, 220, 280, GOLD, 8) + rect(578, 198, 184, 244, "#3a3044") + man(670, 470, .85, coat="#2c3a5a", trim=GOLD, hair="#2a1c18", arms=((-30, -100), (30, -100)))
    b += woman(420, 800, 1.45, "#3a3048", "#e8dcc0", arms=((30, -130), (92, -138)), shawl="#c9b89a", old=True)
    b += rect(480, 620, 420, 30, "#8a6244", 6) + path("M510 650 V780 M870 650 V780", "none", DWOOD, 26) + rect(540, 600, 150, 20, "#f4ecd8") + path("M560 608 H660", "none", "#6a5a4a", 3) + candle(820, 620, 80)
    b += woman(1010, 810, .85, "#8a5a76") + man(1150, 830, .8, coat="#41506e", hair="#c9a46a") + woman(1300, 850, .7, "#4a7a6a", hair="#2a1c18")
    return svg(b + glow(820, 520, 420, .2, "#ffcf70"), "#6a4650", "#3a2a30")


@art("4_prison", "In a gloomy vaulted room of the fortress a prisoner in a coarse coat meets his wife, while a general watches", [[0.45, 0.6], [0.8, 0.55], [0.2, 0.25]])
def p4():
    b = "".join(rect((i % 2) * 80 + k * 160 - 80, i * 70, 154, 64, "#5a5660", 4) for i in range(10) for k in range(11)) + floor("#34303a", 720)
    b += path("M180 420 V220 Q300 90 420 220 V420 Z", "#8fa6c8") + "".join(path(f"M{x} 140 V420", "none", INK, 14) for x in (240, 300, 360)) + path("M180 300 H420", "none", INK, 12)
    b += path("M300 180 L800 900 H300 Z", "#dfe8ff", op=.08)
    b += man(690, 840, 1.55, coat="#8a8272", trim="#6a6456", hair="#4a3020", beard="#5a4030", arms=((-50, -110), (90, -170)), mood="sad")
    b += woman(930, 840, 1.55, "#2a2a3c", "#e8dcc0", arms=((-90, -170), (30, -130)), mood="sad")
    b += man(1360, 830, 1.3, coat="#2c4a3a", trim=GOLD, hair="#c9c5c8", beard="#c9c5c8", arms=((-20, -130), (30, -130)))
    return svg(b, "#3a3844", "#24222c")


@art("5_cradle", "By candlelight a young mother bends over her baby's cradle, a letter with a great red seal in her hand", [[0.45, 0.6], [0.75, 0.4], [0.2, 0.3]])
def p5():
    b = floor() + window(1130, 140, 250, 320, "#1d2948", drops=False) + moon(1200, 220, 30) + curtain(0, 1, "#3a4a6a") + curtain(1600, -1, "#3a4a6a")
    b += woman(560, 840, 1.7, "#4a3a5a", "#e8dcc0", arms=((20, -130), (100, -120)), mood="sad")
    b += path("M680 660 H1000 Q990 790 840 794 Q690 790 680 660 Z", "#8a6244") + path("M660 800 Q840 860 1020 800", "none", DWOOD, 20) + ell(840, 662, 160, 30, "#f4ecd8") + circ(900, 640, 36, "#ecc7a4") + path("M710 668 Q780 610 868 660 Z", "#c9b89a")
    b += path("M886 638 q8 6 16 0 M914 638 q8 6 16 0", "none", INK, 3) + rect(736, 620, 76, 50, "#f4ecd8", 4) + circ(774, 646, 14, "#b0302a") + candle(330, 640, 100) + rect(250, 640, 160, 20, "#8a664a")
    return svg(b + glow(400, 480, 420, .22, "#ffcf70"), "#4a3a54", "#261e2c")


@art("6_crimea", "On the Crimean shore a barefooted girl in a white dress runs from the waves while a curly-haired poet laughs; cypresses and mountains behind", [[0.4, 0.65], [0.7, 0.6], [0.5, 0.25]])
def p6():
    b = glow(1180, 210, 300, .45) + circ(1180, 210, 70, "#fff2b0") + clouds(21, "#fff", 4, 60, 220)
    b += path("M-20 520 Q220 230 430 410 Q560 320 760 520 Z", "#7a7a9a") + waves(520, 760, "#2f7aa8", "#3a8cba", "#eef8ff", 18, 5) + path("M-20 620 Q200 600 420 700 Q900 820 1620 700 V900 H-20 Z", "#e8cfa0")
    b += "".join(ell(x, y, 34, h, "#2f5a3a") + rect(x - 7, y + h - 8, 14, 30, DWOOD) for x, y, h in ((110, 560, 150), (200, 600, 115), (1500, 540, 160)))
    b += woman(760, 840, 1.35, "#f4f0e6", "#c2476a", "#2a1a14", ((-100, -180), (80, -200)))
    b += man(1100, 840, 1.45, coat="#2a3048", hair="#2a1a14", mood="calm", arms=((-90, -160), (46, -110))) + "".join(circ(1100 + dx, 840 + dy, 17, "#2a1a14") for dx, dy in ((-40, -395), (-18, -420), (16, -424), (42, -398), (50, -370), (-48, -368)))
    return svg(b, "#5a9ad8", "#f8e8c0")


@art("7_road", "Through a night blizzard on the Siberian road a small covered sledge presses on past bonfires and dark forest", [[0.45, 0.65], [0.8, 0.55], [0.2, 0.3]])
def p7():
    b = firs(620, 20, 71, .7, 1.3, "#26405a") + snowground(640, 41) + kibitka(560, 800, 1.1) + troika(760, 800, .85) + man(820, 640, .55, coat="#7a5230", cap="tall", capc="#2a1c18", beard="#8a5a30")
    b += "".join(path(f"M{x} {y} q80 -26 200 6", "none", "#ffffff", 5, .45) for x, y in ((80, 260), (600, 160), (1100, 330), (300, 480), (1250, 620), (900, 440)))
    return svg(b + snowfall(19, 460, r1=7), "#0f1a34", "#5a6c94")


@art("8_mine", "Deep in the mine by torchlight a woman in a fur-trimmed dress kneels and kisses the fetters on her husband's feet; other prisoners stand still with their hammers", [[0.5, 0.65], [0.2, 0.55], [0.8, 0.55]])
def p8():
    r = R(91)
    b = "".join(ell(r.uniform(0, 1600), r.uniform(0, 260), r.uniform(120, 260), r.uniform(70, 130), "#2c2228") for _ in range(16))
    b += path("M0 0 H190 L130 900 H0 Z M1600 0 H1420 L1480 900 H1600 Z", "#1e171c") + "".join(rect(x, 140, 40, 660, "#5a3f2c") for x in (230, 1330)) + rect(200, 120, 1200, 46, "#6e4a34") + rect(0, 760, 1600, 140, "#322830")
    b += glow(330, 330, 320, .35, "#ffae50") + glow(1270, 330, 320, .35, "#ffae50") + "".join(rect(x - 8, 340, 16, 90, DWOOD) + path(f"M{x} 270 q-34 50 0 76 q34 -26 0 -76", "#ffc04a") for x in (330, 1270))
    b += man(860, 820, 1.5, coat="#8a8272", trim="#6a6456", beard="#5a4030", arms=((-84, -120), (70, -110)), mood="sad")
    b += path("M820 800 q20 26 40 0 q20 26 40 0", "none", "#aab4c4", 9) + circ(822, 794, 16, "none") + path("M806 792 h30 M884 792 h30", "none", "#cfd6e0", 14)
    b += at(690, 850, 1.4, path("M-30 -130 Q10 -146 40 -110 L96 0 Q10 20 -90 0 Z", "#2a2a3c") + path("M-90 -2 Q8 18 96 -2", "none", "#b08a5a", 14) + path("M20 -100 Q70 -60 100 -46", "none", "#2a2a3c", 22) + circ(104, -44, 11, "#ecc7a4") + circ(46, -140, 30, "#ecc7a4") + path("M16 -140 Q10 -184 50 -176 Q86 -170 74 -134 Q60 -164 16 -140 Z", "#7a4a26"))
    for x, s, fl in ((390, 1.15, 1), (1180, 1.2, -1), (1330, 1.05, -1)):
        b += man(x, 810, s, coat="#6a6050", trim="#4a4438", beard="#6a5a48", arms=((-40, -110), (60, -150)), flip=fl) + path(f"M{x+60*s*fl} {810-150*s} l{40*fl} 70", "none", DWOOD, 11) + rect(x + 60 * s * fl - 28, 810 - 150 * s - 18, 56, 28, "#8a94a4", 4)
    return svg(b, "#241c24", "#3a2a2c")


@art("square", "On a winter square in Petersburg ranks of soldiers stand before a bronze horseman, and cannon are trained on them", [[0.35, 0.65], [0.65, 0.4], [0.8, 0.7]])
def square():
    b = clouds(23, "#8a8ea4", 8, 40, 300) + skyline(580, 11, 0, ("#8f8a9a", "#9c8f96", "#a8a0a8"), hmin=80, hmax=150) + admiralty(1250, 580, .9) + rect(0, 580, 1600, 320, SNOW_D) + hills(780, SNOW, 9, 14)
    b += path("M520 600 L560 500 H700 L760 600 Z", GRANITE) + at(640, 500, .8, horse(0, 0, 1.0, BRONZE) + man(-20, -170, .65, coat=BRONZE, trim=BRONZE_L, hair=BRONZE_D, arms=((-60, -100), (90, -170))))
    for row, y in ((0, 660), (1, 710)):
        b += "".join(man(x + row * 30, y, .48, coat="#2c4a3a", trim="#e8e4da", cap="tall", capc=INK, arms=((-30, -110), (30, -130))) + path(f"M{x+row*30+18} {y-60} V{y-170}", "none", INK, 4) for x in range(140, 1100, 70))
    b += at(1320, 830, 1.2, path("M-150 -80 L30 -52", "none", "#23262e", 40) + circ(20, -36, 40, DWOOD) + circ(20, -36, 10, GOLD)) + man(1450, 850, .95, coat="#6a2a2a", trim=GOLD, cap="tall", capc=INK)
    return svg(b + snowfall(25, 90), "#565e7c", "#cfc4c8")


@art("italy", "A dream of Italy: a young couple walk by a blue sea among umbrella pines and old columns, under a warm sky", [[0.5, 0.65], [0.2, 0.4], [0.8, 0.5]])
def italy():
    b = glow(300, 200, 320, .45) + circ(300, 200, 66, "#fff2b0") + path("M900 520 Q1150 330 1280 430 Q1400 380 1620 520 Z", "#9a8ab0") + waves(520, 700, "#3a86b8", "#4a98c4", "#eef8ff", 14, 9) + rect(0, 660, 1600, 240, "#d8b87a")
    b += "".join(rect(x, 700 - h, 46, h, "#ece4d4") + rect(x - 10, 700 - h - 18, 66, 18, "#d8cdb8") for x, h in ((1180, 300), (1280, 300), (1380, 190)))
    b += "".join(path(f"M{x} 720 Q{x+20} 520 {x-6} 380", "none", "#5a3f2c", 20) + ell(x - 6, 360, 150, 56, "#3f6a44") + ell(x - 60, 384, 80, 36, "#3f6a44") for x in (190, 440))
    b += woman(720, 850, 1.3, "#e8b8c0", "#fff4e0", arms=((-54, -116), (70, -150))) + man(910, 850, 1.35, coat="#2c3a5a", trim=GOLD, hair="#2a1c18", arms=((-70, -140), (60, -100)))
    return svg(b, "#70a8e0", "#fde8c0")


@art("papers", "At night by the open stove a husband and wife hurriedly burn papers from the drawers", [[0.45, 0.65], [0.7, 0.5], [0.2, 0.3]])
def papers():
    b = floor("#4a3028") + window(180, 140, 230, 300, "#141c34", drops=False) + rect(1020, 260, 360, 440, "#d8cdbc", 8) + rect(1080, 480, 240, 220, "#2a1a14", 90)
    b += fire(1200, 690, 1.0) + rect(990, 240, 420, 30, "#b3a99f")
    b += man(860, 830, 1.4, coat="#2c4a3a", trim=GOLD, hair="#4a3020", arms=((-40, -130), (110, -150)), mood="sad") + rect(1002, 586, 60, 74, "#f4ecd8", 3)
    b += woman(580, 840, 1.35, "#e9e2d2", "#8a96b0", "#2a1a14", ((-40, -130), (80, -160)), mood="sad") + rect(668, 594, 70, 50, "#f4ecd8", 3)
    r = R(33)
    b += "".join(at(r.uniform(300, 1000), r.uniform(780, 870), 1, rect(-28, -18, 56, 36, "#f4ecd8", 2), 1, r.uniform(-30, 30)) for _ in range(12))
    return svg(b, "#3a2c40", "#241a22")


@art("evening", "A candle-lit Moscow drawing room: a singer by a piano, guests in evening dress, and the young Princess listening", [[0.3, 0.6], [0.7, 0.6], [0.5, 0.2]])
def evening():
    b = floor("#6a4434") + curtain(0, 1) + curtain(1600, -1) + window(690, 110, 220, 300, "#1d2948", drops=False)
    b += "".join(candle(x, 320, 60) + rect(x - 60, 320, 120, 12, GOLD) for x in (380, 1220))
    b += path("M1000 560 H1340 Q1420 580 1380 640 H1000 Z", "#1c1418") + path("M1030 640 V780 M1340 640 V780", "none", "#1c1418", 22) + rect(1000, 630, 240, 18, "#f1ecdc")
    b += woman(940, 830, 1.3, "#4a6a8a", arms=((-60, -130), (60, -130))) + man(300, 830, 1.25, coat="#2a3048", hair="#2a1a14") + woman(520, 840, 1.3, "#23232e", "#e8dcc0", mood="sad")
    b += man(150, 860, 1.15, coat="#4a3a44", hair="#c9c5c8", beard="#c9c5c8") + woman(1470, 850, 1.1, "#7a4a6a", old=True) + man(720, 790, 1.0, coat="#41506e", hair="#6a4428")
    return svg(b + glow(800, 300, 600, .12, "#ffcf70"), "#7a4a50", "#4a2e34")


def cover(ru=False):
    b = glow(1500, 1900, 1200, .4, "#ffe6b0")
    b += at(0, 1360, 1.875, firs(640, 14, 71, .7, 1.3, "#26405a")) + at(0, 1490, 1.875, snowground(640, 41))
    b += woman(1020, 2740, 3.3, "#23232e", "#c9a066", arms=((-54, -116), (40, -140)), shawl="#8a6a4a") + woman(1980, 2740, 3.3, "#5a2a3a", "#e8dcc0", "#2a1a14", ((-40, -140), (54, -116)), shawl="#c9b89a")
    b += snowfall(70, 420, 3000, 3000, 4, 13)
    author = "НИКОЛАЙ НЕКРАСОВ" if ru else "NIKOLAI NEKRASOV"
    b += f'<text x="1500" y="290" text-anchor="middle" font-family="Georgia, serif" font-size="112" letter-spacing="24" fill="#ffe8b0">{author}</text><path d="M1180 370 H1820" stroke="#e0ac3c" stroke-width="8"/>'
    lines = ["Русские", "женщины"] if ru else ["Russian", "Women"]
    b += "".join(f'<text x="1500" y="{660+i*310}" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="290" fill="#ffffff">{t}</text>' for i, t in enumerate(lines))
    b += f'<text x="1500" y="2920" text-anchor="middle" font-family="Georgia, serif" font-style="italic" font-size="92" fill="#2a3452">{"Княгиня Трубецкая · Княгиня Волконская" if ru else "Princess Trubetskaya · Princess Volkonskaya"}</text>'
    return svg(b, "#141c3a", "#8a7894", 3000, 3000)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for n, (fn, *_) in REG.items():
        open(f"art/{n}.svg", "w", encoding="utf-8").write(fn())
    open("art/cover.svg", "w", encoding="utf-8").write(cover())
    open("art/cover_ru.svg", "w", encoding="utf-8").write(cover(True))
    print("wrote", len(REG), "pictures and 2 covers")

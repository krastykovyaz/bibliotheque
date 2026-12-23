#!/usr/bin/env python3
"""Illustrations and covers for Frost the Red-Nosed: flat storybook style (helpers in lib_art.py).  Run in this folder:  python3 make_art.py"""
import os
from lib_art import *
from lib_art import REG, R

SNOW, SNOW_D, SNOW_B = "#e8eef6", "#c4d0e2", "#a9b9d3"


def snowfall(seed, n=220, h=900, w=1600, r0=2, r1=6, op=.85):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, h), round(r.uniform(r0, r1)), "#ffffff", op) for _ in range(n))


def snowground(y=640, seed=4):
    return hills(y, SNOW, seed, 26) + hills(y + 110, SNOW_D, seed + 3, 22) + hills(y + 190, SNOW, seed + 5, 18)


def firs(y, n, seed, s0=.6, s1=1.1, col="#2c4a52", x0=0, x1=1600):
    r = R(seed)
    out = ""
    for i in range(n):
        x, s = x0 + (x1 - x0) * (i + r.uniform(.1, .9)) / n, r.uniform(s0, s1)
        out += pine(x, y + r.uniform(-14, 14), s, col) + path(f"M{x-44*s:.0f} {y-268*s:.0f} q{44*s:.0f} {-40*s:.0f} {88*s:.0f} 0", "none", SNOW, 14 * s, .9)
    return out


def sledge(x, y, s=1.0, load="coffin", flip=1):
    g = path("M-190 -10 H150 Q200 -12 210 -62", "none", "#3f2a22", 14) + path("M-150 -12 V-52 M0 -12 V-52 M110 -12 V-52", "none", "#3f2a22", 12) + rect(-180, -72, 320, 22, WOOD, 6)
    if load == "coffin":
        g += path("M-170 -72 L-150 -136 H96 L122 -72 Z", "#b08a5a") + path("M-150 -136 H96", "none", "#d9b985", 14) + path("M-60 -140 H40 L56 -72 H-76 Z", "#7c6a4a")
    elif load == "wood":
        g += "".join(rect(-176 + (k % 2) * 18, -96 - k * 24, 290, 22, "#7a5238", 11) + circ(-168 + (k % 2) * 18, -85 - k * 24, 9, "#d9b985") for k in range(4))
    return at(x, y, s, g, flip)


def cross(x, y, s=1.0, col="#4a362a"):
    return at(x, y, s, path("M0 0 V-130 M-36 -96 H36 M-22 -62 L22 -46", "none", col, 14) + path("M-40 -134 L0 -156 L40 -134", "none", col, 9) + path("M-34 -104 H34", "none", SNOW, 7))


def frostman(x, y, s=1.0):
    coat, fur = "#5f86b8", "#eef4fc"
    g = path("M-70 -300 Q0 -330 70 -300 L150 0 Q0 30 -150 0 Z", coat) + path("M-146 -10 Q0 22 146 -10", "none", fur, 34) + path("M0 -300 V0", "none", fur, 26) + rect(-92, -176, 184, 24, "#c2476a", 8)
    g += path("M-58 -282 Q-160 -250 -150 -150", "none", coat, 52) + path("M58 -282 Q150 -300 176 -360", "none", coat, 52) + circ(-150, -146, 26, fur) + circ(180, -366, 26, fur)
    g += circ(0, -356, 50, "#e8b9a0") + circ(-22, -362, 7, INK) + circ(22, -362, 7, INK) + circ(0, -340, 14, "#d9605a") + path("M-36 -380 q16 -12 30 0 M6 -380 q14 -12 30 0", "none", fur, 9)
    g += path("M-62 -346 Q-96 -250 -40 -180 Q-20 -210 0 -160 Q20 -210 40 -180 Q96 -250 62 -346 Q34 -312 0 -330 Q-34 -312 -62 -346 Z", fur)
    g += path("M-60 -382 Q-56 -470 0 -474 Q56 -470 60 -382 Z", "#c2476a") + path("M-68 -386 H68", "none", fur, 30)
    g += path("M200 -470 L166 -90", "none", "#dfeaf8", 16) + circ(204, -496, 34, "#dff0ff") + "".join(path(f"M204 -496 l{dx} {dy}", "none", "#ffffff", 7) for dx, dy in ((0, -56), (50, -26), (-50, -26), (48, 28), (-48, 28)))
    return at(x, y, s, g)


@art("1_window", "A stormy night in the garden: an old oak and a willow bend beside a house with one lit window", [[0.3, 0.5], [0.7, 0.6], [0.5, 0.2]])
def p1():
    b = clouds(3, "#4a5070", 8, 40, 300) + hills(660, "#2a3348", 2) + rect(0, 700, 1600, 200, "#222a3c")
    b += oak(330, 780, 1.15, "#34503e") + willow(1290, 790, 1.5, "#5c7450", 5) + house(820, 760, 1.35) + glow(910, 660, 170, .3, "#ffcf70")
    return svg(b + rain(7, 240), "#171d34", "#3c4668")


@art("2_sledge", "A winter road at dusk: the horse Savraska draws a sledge with a coffin, and an old woman walks beside it", [[0.4, 0.65], [0.75, 0.6], [0.5, 0.2]])
def p2():
    b = clouds(5, "#e8d8e0", 6, 80, 300, .6) + firs(600, 14, 3, .4, .7, "#4a6070") + snowground(620) + izba(1380, 650, .5, True)
    b += sledge(520, 790, 1.1) + horse(880, 790, 1.15, "#8a5a36") + path("M700 660 L860 640", "none", DWOOD, 9)
    b += woman(1140, 800, .95, "#3a3440", "#8a8290", old=True) + snowfall(2, 130)
    return svg(b, "#5a6488", "#e8b9a0")


@art("3_road", "In the white frosty plain a young widow drives her sledge toward the dark forest", [[0.35, 0.65], [0.75, 0.5], [0.5, 0.2]])
def p3():
    b = glow(1250, 230, 260, .4) + circ(1250, 230, 56, "#fff6d0") + firs(590, 22, 9, .6, 1.1, "#33525c", 760, 1620) + snowground(600, 8)
    b += sledge(420, 780, .95, "none") + horse(740, 780, 1.0, "#8a5a36") + path("M590 690 L720 660", "none", DWOOD, 8) + woman(400, 712, .66, "#7a3a44", shawl="#b8a890")
    return svg(b + snowfall(8, 60), "#8fb4da", "#f2e6e0")


@art("beauty", "A tall peasant woman in a red-bordered dress stands with a sheaf in a ripe field under a summer sky", [[0.5, 0.45], [0.2, 0.7], [0.8, 0.3]])
def beauty():
    b = clouds(11, "#ffffff", 6, 60, 300) + hills(560, "#7f9c62", 3) + rect(0, 620, 1600, 280, "#d8b858")
    r = R(5)
    b += "".join(path(f"M{(x := r.uniform(0, 1600)):.0f} {(y := r.uniform(640, 900)):.0f} q{r.uniform(-8, 8):.0f} -34 {r.uniform(-16, 16):.0f} -62", "none", "#b08a34", 5) for _ in range(420))
    for x in (230, 1180, 1420):
        b += path(f"M{x-60} 760 L{x-14} 640 L{x-52} 560 L{x} 590 L{x+52} 560 L{x+14} 640 L{x+60} 760 Z", "#e8c870") + rect(x - 24, 632, 48, 14, "#8a5a36", 6)
    b += woman(760, 850, 1.75, "#e9e2d2", "#a8352f", "#8a6a34", ((-70, -130), (50, -190)), shawl="#a8352f")
    return svg(b, "#5f94d0", "#f6e6b8")


@art("grave", "In a snowy graveyard of leaning crosses an old man with a spade stands on a hillock beside a half-dug grave", [[0.45, 0.6], [0.8, 0.6], [0.3, 0.2]])
def grave():
    b = clouds(13, "#d8e0ec", 7, 60, 320, .7) + snowground(590, 12) + church(1360, 600, .55)
    for x, y, s in ((180, 700, .8), (320, 660, .6), (1080, 690, .7), (1230, 760, .95), (1470, 720, .7)):
        b += cross(x, y, s)
    b += ell(820, 790, 190, 42, "#8a6a4a") + ell(820, 786, 140, 26, "#3f2a22") + ell(1010, 790, 90, 36, "#b08a5a")
    b += man(600, 800, 1.25, coat="#5a4a3a", cap="tall", capc="#3a2c28", beard="#d8d4cc", arms=((20, -110), (70, -130)), mood="sad") + path("M690 620 L640 800", "none", DWOOD, 12) + path("M624 790 l44 14 l-16 46 l-36 -10 Z", "#8a94a4")
    b += at(520, 300, 1, path("M0 0 q24 -26 46 -4 q22 -22 46 4 q-24 -8 -46 10 q-22 -18 -46 -10 Z", INK))
    return svg(b + snowfall(4, 70), "#75849f", "#d8d2d8")


@art("lament", "In the hut by candlelight the family weeps around the dead man, who lies on a table under a white cloth", [[0.5, 0.6], [0.2, 0.55], [0.8, 0.55]])
def lament():
    b = "".join(rect(0, i * 82, 1600, 76, "#5c4030", 30) for i in range(9)) + rect(0, 700, 1600, 200, "#3a281f") + window(1180, 150, 220, 240, "#2a3452", drops=False)
    b += candle(250, 560, 90) + rect(200, 560, 100, 16, "#8a664a") + rect(420, 650, 740, 34, "#8a6244", 6) + path("M470 684 V820 M1110 684 V820", "none", DWOOD, 30)
    b += path("M500 650 Q520 570 640 590 Q900 560 1090 620 L1110 650 Z", "#e9e4d8") + circ(540, 590, 44, "#dcc3ae") + path("M512 604 q28 46 56 0", "#d8d4cc") + candle(440, 650, 70)
    b += woman(1270, 830, 1.35, "#4a4650", "#e8dcc0", arms=((-60, -180), (-20, -220)), shawl="#e9e4d8") + woman(150, 850, 1.1, "#2f2a36", old=True, arms=((20, -180), (50, -190)))
    b += man(350, 870, .66, coat="#7a5a4a") + woman(1450, 850, .6, "#7a5a76")
    return svg(b + glow(440, 560, 380, .22, "#ffcf70"), "#4a3428", "#2e2018")


@art("funeral", "Villagers in dark clothes stand with bowed heads in the snow around a new mound with a wooden cross", [[0.5, 0.6], [0.2, 0.6], [0.8, 0.6]])
def funeral():
    b = clouds(17, "#e6d8d8", 6, 60, 300, .6) + firs(590, 12, 21, .4, .7, "#4a6070", 0, 620) + church(1330, 600, .6) + snowground(600, 17)
    b += ell(800, 760, 170, 48, "#9a7a5a") + ell(800, 744, 120, 34, SNOW) + cross(800, 726, 1.5)
    for i, x in enumerate((270, 420, 1180, 1340)):
        b += man(x, 810 + i % 2 * 20, .95, coat=["#4a4038", "#33405a", "#5a3a30", "#3a4a44"][i], beard="#8a6a4a" if i % 2 else None, mood="closed", tilt=10 if x < 800 else -10)
    b += woman(560, 830, 1.0, "#3a3440", shawl="#e8e4dc", mood="closed") + woman(1040, 830, 1.0, "#2f2a36", old=True) + woman(650, 860, .55, "#7a4a5a") + man(960, 860, .55, coat="#6a5a4a")
    return svg(b + snowfall(6, 110), "#6e7898", "#e0c4bc")


@art("wood", "In the deep snowy forest a young widow swings an axe at a pine; her horse waits with the loaded sledge", [[0.35, 0.55], [0.75, 0.7], [0.5, 0.2]])
def wood():
    b = firs(640, 16, 31, .9, 1.7, "#6c8a9c") + firs(690, 9, 33, 1.3, 2.2, "#3a5864") + snowground(680, 25)
    b += rect(560, 0, 90, 780, "#5a3f30") + path("M562 640 L618 660 L562 690 Z", "#d9b985")
    b += woman(400, 830, 1.45, "#8a3a44", "#e8dcc0", shawl="#c9b89a", arms=((60, -170), (92, -186))) + path("M470 600 L580 560", "none", DWOOD, 13) + path("M560 530 l44 6 l-4 58 l-34 -20 Z", "#8a94a4")
    b += sledge(1090, 830, .8, "wood") + horse(1370, 830, .85, "#8a5a36")
    return svg(b + snowfall(12, 80), "#7fa2c8", "#dbe4f0")


@art("frost", "Frost the Commander, white-bearded, in a blue fur coat, strides among the frozen pines and raises his icy mace", [[0.5, 0.35], [0.5, 0.7], [0.2, 0.3]])
def frost():
    r = R(41)
    b = "".join(glow(r.uniform(0, 1600), r.uniform(0, 420), r.uniform(20, 60), .5, "#dff0ff") for _ in range(16))
    b += firs(720, 12, 43, .9, 1.6, "#4f7288", 0, 560) + firs(720, 12, 45, .9, 1.6, "#4f7288", 1040, 1600) + snowground(700, 29) + frostman(790, 820, 1.4)
    return svg(b + snowfall(14, 260), "#1f3a68", "#a8c8e6")


@art("harvest", "The widow's dream of summer: golden sheaves, a loaded cart, the father walking behind it and the children", [[0.3, 0.6], [0.7, 0.65], [0.5, 0.2]])
def harvest():
    b = glow(240, 200, 320, .5) + circ(240, 200, 70, "#fff2b0") + clouds(19, "#ffffff", 5, 60, 260) + hills(570, "#8aa860", 9) + rect(0, 640, 1600, 260, "#d8b858") + birch(1500, 700, 1.0, seed=3)
    b += horse(1120, 790, 1.05, "#8a5a36") + rect(660, 660, 320, 60, WOOD, 8) + path("M670 660 Q690 520 820 530 Q960 520 975 660 Z", "#e8c870") + "".join(path(f"M{x} 660 q-10 -60 8 -110", "none", "#b08a34", 7) for x in range(700, 960, 34))
    b += "".join(circ(x, 750, 52, "#3f2a22") + circ(x, 750, 34, "#c9a050") for x in (710, 930)) + path("M980 690 L1070 650", "none", DWOOD, 9)
    b += man(500, 830, 1.15, coat="#a8483a", hair="#c9a46a", beard="#b08a4a") + woman(300, 840, 1.1, "#e9e2d2", "#a8352f", shawl="#a8352f") + woman(160, 860, .65, "#4a6a8a", arms=((-54, -116), (40, -200))) + man(1380, 860, .65, coat="#e9e2d2", trim="#a8352f", hair="#1f1a18")
    return svg(b, "#66a0da", "#fbe8b0")


@art("frozen", "In the silent forest under a clear sky the widow stands motionless by a pine, silvered with frost, while a squirrel leaps above", [[0.5, 0.6], [0.65, 0.15], [0.2, 0.4]])
def frozen():
    b = firs(660, 14, 51, .8, 1.5, "#8aa6bc") + firs(700, 6, 53, 1.2, 1.9, "#557486", 0, 420) + firs(700, 6, 55, 1.2, 1.9, "#557486", 1180, 1600) + snowground(690, 33)
    b += rect(880, 0, 80, 800, "#5a4438") + woman(760, 840, 1.45, "#8fa0bc", "#f4f8ff", "#e8eef8", ((-20, -130), (20, -130)), shawl="#f4f8ff", mood="closed")
    b += path("M960 200 q120 -20 190 20", "none", "#5a4438", 22) + at(1080, 196, 1.1, ell(0, -24, 30, 22, "#b06a3a") + circ(30, -46, 17, "#b06a3a") + path("M-26 -26 Q-90 -40 -60 -110 Q-30 -130 -34 -80 Q-40 -50 -14 -36 Z", "#c07a44") + circ(36, -50, 3, INK))
    return svg(b + snowfall(16, 90, r1=4), "#3f6aa8", "#dce8f4")


def cover(ru=False):
    b = glow(1500, 1700, 1200, .45, "#dff0ff")
    b += at(0, 1250, 1.875, firs(720, 8, 61, .9, 1.5, "#2c4a62", 0, 560) + firs(720, 8, 63, .9, 1.5, "#2c4a62", 1040, 1600))
    b += at(0, 1490, 1.875, snowground(640, 40))
    b += frostman(1500, 2800, 3.3) + snowfall(70, 420, 3000, 3000, 4, 13)
    author = "НИКОЛАЙ НЕКРАСОВ" if ru else "NIKOLAI NEKRASOV"
    b += f'<text x="1500" y="290" text-anchor="middle" font-family="Georgia, serif" font-size="112" letter-spacing="24" fill="#ffe8b0">{author}</text><path d="M1180 370 H1820" stroke="#e0ac3c" stroke-width="8"/>'
    lines = ["Мороз,", "Красный нос"] if ru else ["Frost", "the Red-Nosed"]
    b += "".join(f'<text x="1500" y="{650+i*290}" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="270" fill="#ffffff">{t}</text>' for i, t in enumerate(lines))
    return svg(b, "#14264c", "#7fa8d4", 3000, 3000)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for n, (fn, *_) in REG.items():
        open(f"art/{n}.svg", "w", encoding="utf-8").write(fn())
    open("art/cover.svg", "w", encoding="utf-8").write(cover())
    open("art/cover_ru.svg", "w", encoding="utf-8").write(cover(True))
    print("wrote", len(REG), "pictures and 2 covers")

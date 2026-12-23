#!/usr/bin/env python3
"""Spring Torrents, block 5: chapters XXVII-XXXI (the garden, Frau Lenore's consent, Polozov in Frankfurt)."""
from make_art_base import *


# ---------------------------------------------------------------- helpers
def b5_tophat(x, y, s=1.0, flip=1, tall=1.0, col="#1e1e24"):
    hy = -262 * tall - 40
    return g(ell(6, hy - 24, 36, 8, col) + rect(-12, hy - 78, 36, 56, col) + rect(-12, hy - 38, 36, 8, "#6a5a3a"), x, y, s, flip)


def b5_gemma_hat(x, y, s=1.0, flip=1):
    s = s * .98
    return g(ell(6, -322, 38, 10, "#2a2430") + path("M-14 -322 C-10 -352 26 -352 30 -322 Z", "#2a2430") + path("M-14 -326 L30 -326", "none", "#7a4a5a", 5), x, y, s, flip)


def b5_gem_out(x, y, s=1.0, flip=1, **k):
    return gemma(x, y, s, flip, dress="#8e8e98", **k) + b5_gemma_hat(x, y, s, flip)


def b5_lilacs(x, y, s=1.0, seed=3):
    r = R(seed)
    b = "".join(ell(r.uniform(-150, 150), r.uniform(-130, -20), r.uniform(50, 90), r.uniform(40, 70), r.choice(["#4a6a3e", "#5a7a48", "#3e5a34"])) for _ in range(9))
    b += "".join(circ(r.uniform(-170, 170), r.uniform(-170, -40), r.uniform(10, 18), r.choice(["#a890c8", "#c0a8d8", "#8a70b0"])) for _ in range(34))
    return g(b, x, y, s)


def b5_gazebo(x, y, s=1.0):
    b = "".join(rect(px, -190, 12, 190, "#f0ead8") for px in (-110, -40, 30, 100)) + rect(-130, -200, 260, 12, "#d8d0b8") + path("M-150 -198 L0 -300 L150 -198 Z", "#6a8a64") + rect(-120, -40, 240, 10, "#d8d0b8")
    return g(b, x, y, s)


def b5_basin(x, y, s=1.0):
    return g(ell(0, 0, 140, 28, "#b8b8ae") + ell(0, -4, 124, 22, "#7aa0b0") + ell(-20, -4, 40, 7, "#a8c8d4", op(.7)) + circ(46, -14, 8, "#6a5a48") + circ(54, -18, 4, "#6a5a48"), x, y, s)


def b5_public_garden(seed=6, time="grey", bench=False):
    b = garden_alley(time, seed, bench=False) + rect(0, 500, W, 130, "#dfe4e0", 0, op(.22))
    b += b5_gazebo(330, 600, .85) + b5_basin(1010, 650) + b5_lilacs(1340, 640, 1.2, seed) + b5_lilacs(250, 680, 1.0, seed + 1)
    return b


def b5_bench(x, y, s=1.0, w=620, col="#5a3e26"):
    """y = the ground; seat at 100 above."""
    b = rect(-w / 2, -104, w, 16, col, 4) + rect(-w / 2, -190, w, 12, col, 4) + rect(-w / 2, -150, w, 12, col, 4)
    b += "".join(rect(px, -88, 14, 90, col) for px in (-w / 2 + 20, w / 2 - 34)) + "".join(rect(px, -190, 12, 90, col) for px in (-w / 2 + 20, w / 2 - 34))
    return g(b, x, y, s)


def b5_umbrella(x, y, s=1.0, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + line(-40, 0, 40, 0, "#3a3030", 5) + path("M30 -12 C50 -16 66 -2 60 8 C50 0 40 -4 30 4 Z", "#3a3030") + "</g>"


def b5_street(mood="grey", seed=12, shopx=None):
    r = R(seed)
    b = sky(mood) + rect(0, 560, W, 90, "#9a9488")
    x = -40
    pal = ["#e4d4b0", "#d8b898", "#c8d0b8", "#e8dcc8", "#d4c0a8", "#c0c8d0"]
    roofs = ["#7a4a3a", "#5a4a4a", "#6a4a3a"]
    while x < W:
        w = r.choice([260, 300, 340])
        h = r.choice([320, 380, 430])
        c = r.choice(pal)
        b += rect(x, 640 - h, w, h, c) + path(f"M{x-12} {640-h} L{x+w/2:.0f} {640-h-r.choice([60, 90]):.0f} L{x+w+12} {640-h} Z", r.choice(roofs)) + rect(x, 640 - h, w, 10, "#00000018")
        for yy in range(640 - h + 50, 520, 120):
            for xx in (x + 36, x + w - 86):
                b += rect(xx, yy, 50, 74, "#4a5666") + line(xx + 25, yy, xx + 25, yy + 74, c, 4) + rect(xx - 6, yy + 74, 62, 8, "#efe6d2")
        b += rect(x + w / 2 - 28, 640 - 100, 56, 100, "#5a3e2a")
        x += w + 8
    b += vgrad(0, 640, W, 260, "#a8a090", "#6a6458") + rect(0, 640, W, 24, "#c8c0b0")
    for k in range(0, 12):
        b += line(0, 700 + k * 20, W, 700 + k * 20, "#00000018", 3)
    for k in range(0, 40):
        b += line(k * 44, 664, k * 44 - 60 + (k % 3) * 30, H, "#00000012", 3)
    return b


def b5_shopfront(mood="grey"):
    b = b5_street(mood, 14)
    b += rect(430, 250, 740, 400, "#e8d4a8") + path("M410 250 L800 170 L1190 250 Z", "#8a4a3a") + rect(430, 250, 740, 14, "#00000020")
    b += rect(520, 330, 360, 250, "#2a1a14", 6) + rect(534, 344, 332, 222, "#f0d89c") + glow(700, 460, 240, "#ffc873", .3)
    for i in range(4):
        b += rect(546, 400 + i * 40, 310, 6, "#8a6a3a") + "".join(circ(570 + j * 56, 394 + i * 40, 14, ["#c0505a", "#e8b04a", "#6a9a5a", "#f4e8d0"][(i + j) % 4]) for j in range(5))
    b += rect(930, 330, 160, 280, "#5a3a24", 6) + rect(946, 350, 128, 150, "#d8c488", 4) + circ(1056, 480, 8, "#d8a84a")
    b += rect(520, 275, 360, 44, "#6a2a34", 8) + "".join(rect(540 + i * 36, 288, 20, 18, "#f0d89c", 3) for i in range(9))
    b += rect(930, 275, 160, 44, "#e8d4a8") + circ(1010, 297, 20, "#e8b04a")
    return b


def b5_jar(x, y, col, s=1.0):
    return g(rect(-22, -60, 44, 60, col + "", 8, op(.9)) + rect(-18, -72, 36, 14, "#8a6a3a", 4) + rect(-18, -50, 14, 36, "#ffffff", 4, op(.25)), x, y, s)


def b5_shop_in():
    b = wall("#d8c8a8", "#ccbc98", "#6a5038", 640)
    for yy in (200, 330, 460):
        b += rect(80, yy, 720, 12, "#5a3e26") + "".join(b5_jar(120 + i * 78, yy, ["#c0505a", "#e8b04a", "#6a9a5a", "#f4e8d0", "#b070a0"][(i + yy // 100) % 5]) for i in range(9))
    b += window(1150, 150, 280, 330, ("#aebcc8", "#dce0dc"), rain=False, curtain=None, garden=False) + glow(1200, 400, 500, "#fff0d0", .18)
    return b


def b5_counter():
    b = rect(180, 640, 920, 300, "#5a3a22") + rect(180, 640, 920, 18, "#7a5a38") + rect(200, 604, 880, 40, "#cfe0e4", 6, op(.6)) + rect(200, 664, 880, 6, "#00000030")
    b += "".join(rect(210 + i * 22, 678, 18, 200, "#4a2e1a", 0, op(.6)) for i in range(0, 40, 4))
    b += "".join(circ(240 + i * 78, 622, 14, ["#c0505a", "#e8b04a", "#f4e8d0"][i % 3]) for i in range(11))
    return b


def b5_parlor(night=False, seed=3, lit=None):
    lit = night if lit is None else lit
    b = wallroom("#9a8a68", "#8a7a5a", lit=lit, night=night, seed=seed, rugcol="#5a2a3c", curtain="#6a3a40", wx=1120)
    b += sofa(300, 760, 340, "#5a2e34")
    return b


def b5_table_set(x, ytop, w, items=True, cloth="#efe6d2"):
    b = table(x, ytop, w, 300, cloth)
    if items:
        b += plate(x - w * .3, ytop + 8, "#b8602c", .8) + plate(x + w * .3, ytop + 8, "#c89048", .8) + cup(x, ytop + 4, 1.0) + cup(x - w * .12, ytop + 6, .9)
    return b


# ---------------------------------------------------------------- XXVII
def b5_01_garden_wait():
    b = b5_public_garden(6)
    b += rect(0, 380, W, 220, "#e8e8e4", 0, op(.18))
    b += g(servant(0, 0, 1, 1, arm=[(20, 50), (60, 90)], arm2=[(10, 60), (30, 110)]), 1200, 700, .8) + line(1260, 660, 1310, 690, "#8a8a8a", 5)
    b += lady(560, 650, .62, 1, dress="#2a2a30", hair="#cfcfcf", style="scarf")
    b += sanin(820, 880, 1.75, -1, arm=[(10, 70), (-4, 126)], arm2=[(-10, 70), (-6, 120)])
    return b


def b5_02_gemma_passes():
    b = b5_public_garden(6) + rect(0, 380, W, 220, "#e8e8e4", 0, op(.15))
    b += b5_gem_out(1000, 880, 1.75, 1, arm=[(10, 70), (20, 124)], arm2=[(-4, 66), (6, 120)])
    b += sanin(600, 880, 1.75, 1, arm=[(10, 70), (4, 126)], arm2=[(-8, 62), (4, 118)], tilt=-4)
    return b


def b5_bench_bg(seed=8):
    b = b5_public_garden(seed) + b5_lilacs(800, 660, 1.9, seed) + b5_lilacs(300, 650, 1.3, seed + 2) + b5_lilacs(1330, 650, 1.4, seed + 3) + rect(0, 760, W, 140, "#bba982", 0, op(.8))
    return b


def b5_03_bench_silent():
    b = b5_bench_bg()
    b += sanin(660, 842, 1.7, 1, sit=True, arm=[(30, 90), (70, 140)], arm2=[(10, 80), (40, 120)], tilt=6)
    b += gemma(1040, 842, 1.7, -1, sit=True, dress="#8e8e98", arm=[(30, 80), (-4, 128)], arm2=[(40, 90), (10, 124)], tilt=6)
    b += b5_gemma_hat(1040, 842, 1.7, -1) + b5_bench(850, 842, 1.7, 560) + b5_umbrella(980, 700, 1.3, 10)
    b += circ(1010, 646, 7, "#7a6a54") + circ(1020, 642, 4, "#7a6a54")
    return b


def b5_04_bench_pleading():
    b = b5_bench_bg(9)
    b += g(man(0, 0, 1, 1, coat="#6a5a48", trousers="#4a3a30", hair="#6a5a48", wide=1.1), 1450, 640, .5) + g(rect(-14, -230, 26, 50, "#5a4a3a", 4), 1420, 640, .5)
    b += sanin(640, 842, 1.7, 1, sit=True, arm=[(60, 40), (110, 62)], arm2=[(40, 70), (96, 100)], tilt=-5)
    b += gemma(1000, 842, 1.7, -1, sit=True, dress="#8e8e98", arm=[(20, 90), (6, 134)], arm2=[(30, 94), (14, 128)], tilt=10)
    b += b5_gemma_hat(1000, 842, 1.7, -1) + b5_bench(820, 842, 1.7, 560)
    b += g(path("M0 0 L60 -20 L90 10 Z", "#3a3030"), 960, 712, 1.2)
    return b


def b5_05_hands_to_eyes():
    b = b5_bench_bg(10)
    b += glow(800, 400, 700, "#fff0d0", .22)
    b += sanin(650, 842, 1.7, 1, sit=True, arm=[(40, 20), (20, -34)], arm2=[(30, 30), (24, -26)], tilt=14)
    b += gemma(920, 842, 1.7, -1, sit=True, dress="#8e8e98", arm=[(80, 40), (150, -44)], arm2=[(84, 50), (160, -34)], tilt=-8)
    b += b5_gemma_hat(920, 842, 1.7, -1) + b5_bench(785, 842, 1.7, 560)
    b += "".join(path(f"M{x} {y} q10 -20 20 0 q-10 8 -20 0", "#f4a8b8") for x, y in ((520, 300), (1100, 340), (700, 220), (980, 260)))
    return b


def b5_06_leave_garden():
    b = b5_public_garden(11, "day") + rect(0, 760, W, 140, "#bba982", 0, op(.8))
    b += g(servant(0, 0, 1, 1, arm=[(20, 50), (60, 90)]), 380, 700, .9) + line(440, 660, 520, 700, "#8a8a8a", 5)
    b += rect(0, 0, W, H, "#ffe8b0", 0, op(.08))
    b += sanin(1000, 880, 1.75, 1, arm=[(14, 70), (70, 108)], arm2=[(-8, 62), (4, 118)]) + b5_gem_out(1340, 880, 1.7, 1, arm=[(10, 70), (-40, 110)])
    return b


# ---------------------------------------------------------------- XXVIII
def b5_07_pantaleone_street():
    b = b5_street("day", 15)
    b += g(pantaleone(0, 0, 1, 1) + rect(-26, -262, 52, 22, "#5a4a60") + g(rect(-6, -366, 36, 60, "#2a2630") + ell(8, -306, 36, 8, "#2a2630"), 0, 0), 330, 660, 1.1)
    b += sanin(920, 890, 1.8, 1, arm=[(10, 70), (30, 120)], arm2=[(30, 60), (70, 40)])
    b += b5_gem_out(1220, 890, 1.75, 1, arm=[(10, 70), (-10, 124)], arm2=[(-20, 56), (-48, 56)])
    b += glow(1100, 500, 700, "#ffe8b0", .15)
    return b


def b5_08_klueber():
    b = b5_street("grey", 16)
    b += kluber(380, 880, 1.8, 1, coat="#2a2a30", arm=[(14, 70), (30, 120)], arm2=[(-18, 40), (30, 30)], tilt=-4) + b5_tophat(380, 880, 1.8 * 1.04, 1, tall=1.1)
    b += sanin(1050, 880, 1.8, -1, arm=[(40, 40), (86, 10)], arm2=[(10, 70), (4, 120)], tilt=6)
    b += b5_gem_out(1330, 880, 1.75, -1, arm=[(46, 40), (100, 30)], arm2=[(10, 70), (4, 118)])
    b += line(1200, 560, 1400, 560, "none", 1)
    return b


def b5_09_shop_front():
    b = b5_shopfront("day")
    b += sanin(640, 890, 1.8, 1, arm=[(34, 60), (80, 70)], arm2=[(-6, 64), (6, 120)]) + b5_gem_out(930, 890, 1.75, -1, arm=[(26, 70), (50, 90)], arm2=[(10, 80), (60, 78)])
    return b


def b5_10_lenore_corner():
    b = b5_parlor()
    b += lenore(260, 890, 1.8, -1, sit=True, seat="#4a2e1c", arm=[(40, 20), (70, -70)], arm2=[(30, 30), (60, -60)], tilt=-12, dress="#5e3e5a")
    b += gemma(900, 890, 1.8, -1, arm=[(6, 70), (-4, 126)], arm2=[(-6, 70), (4, 126)]) + sanin(1220, 890, 1.8, -1, arm=[(30, 20), (50, -40)], arm2=[(10, 70), (4, 126)], tilt=8)
    b += g(chair(0, 0, 1), 1500, 780, 1.1)
    return b


def b5_11_lenore_softens():
    b = b5_parlor()
    b += lenore(820, 890, 1.8, 1, sit=True, seat="#4a2e1c", arm=[(30, 80), (-30, 120)], arm2=[(40, 70), (-20, 130)], tilt=2, dress="#5e3e5a")
    b += sanin(430, 890, 1.8, 1, sit=True, seat="#4a2e1c", arm=[(60, 40), (130, 90)], arm2=[(40, 70), (90, 110)], tilt=-6)
    b += gemma(1210, 890, 1.8, -1, sit=True, seat="#4a2e1c", arm=[(30, 80), (-20, 118)], arm2=[(40, 80), (6, 122)], tilt=6)
    b += g(pantaleone(0, 0, 1, -1, arm=[(10, 60), (20, 100)]), 1480, 760, 1.0) + g(rect(1440, 600, 120, 40, "#3a2a1c") + rect(1456, 620, 20, 150, "#3a2a1c"), 0, 0, 1)
    return b


# ---------------------------------------------------------------- XXX
def b5_12_practical_talk():
    b = b5_parlor()
    b += lenore(540, 892, 1.8, 1, sit=True, seat="#4a2e1c", arm=[(40, 70), (96, 40)], arm2=[(30, 70), (70, 100)], tilt=-2)
    b += sanin(1040, 892, 1.8, -1, sit=True, seat="#4a2e1c", arm=[(50, 70), (-6, 120)], arm2=[(30, 90), (-20, 100)], tilt=-2)
    b += b5_table_set(790, 600, 520, False, "#f0e6d0") + paper_sheet(780, 590, 130, 80, -6) + cup(660, 600) + cup(900, 602)
    b += gemma(1440, 890, 1.7, -1, arm=[(12, 70), (-10, 118)]) + emilio(180, 890, 1.7, 1, arm=[(10, 60), (30, 110)], tilt=10)
    return b


def b5_13_shop_counter():
    b = b5_shop_in()
    b += sanin(640, 800, 1.9, -1, arm=[(50, 60), (110, 100)], arm2=[(30, 80), (60, 120)], tilt=-4)
    b += b5_counter()
    b += child(890, 892, 1.9, -1, col="#a8484a", hair="#6a4a30", arm=[(30, 60), (60, 70)]) + child(1010, 892, 1.9, -1, col="#4a7aa8", hair="#d8b070", arm=[(30, 60), (60, 70)])
    b += g(rect(-40, -10, 80, 40, "#f6efdc", 4) + rect(-30, -26, 60, 20, "#c0505a", 6), 800, 620, 1.0)
    return b


def b5_14_dinner():
    b = b5_parlor(lit=False)
    b += sanin(430, 880, 1.5, 1, sit=True, seat="#4a2e1c", arm=[(30, 80), (70, 120)], arm2=[(20, 80), (50, 120)]) + gemma(660, 880, 1.5, 1, sit=True, seat="#4a2e1c", arm=[(30, 80), (70, 118)], arm2=[(20, 80), (50, 120)])
    b += lenore(1000, 880, 1.5, -1, sit=True, seat="#4a2e1c", arm=[(30, 80), (60, 120)], arm2=[(20, 80), (40, 120)]) + pantaleone(1210, 880, 1.7, -1, sit=True, seat="#4a2e1c", arm=[(30, 80), (60, 120)], tilt=-6) + emilio(1420, 880, 1.7, -1, sit=True, seat="#4a2e1c", tilt=-8, arm=[(30, 80), (60, 120)])
    b += b5_table_set(830, 640, 1250, True, "#f0e8d6") + samovar(830, 640, .9)
    return b


def b5_15_garnet_cross():
    b = garden_alley("day", 5, bench=True) + rect(0, 0, W, H, "#ffe8b0", 0, op(.07))
    b += tree(1420, 760, 520, seed=71, leaf=("#4a6a38", "#5a7a40", "#3a5a30")) + "".join(circ(1380 + (i * 37) % 120, 480 + (i * 53) % 120, 7, "#c0303a") for i in range(14))
    b += sanin(780, 890, 1.8, 1, arm=[(50, 40), (110, 30)], arm2=[(-6, 64), (6, 120)], tilt=6) + gemma(1120, 890, 1.8, -1, arm=[(46, 40), (112, 24)], arm2=[(10, 70), (4, 120)])
    b += circ(655 + 175, 552, 11, "#a02030") + path("M818 548 L880 540", "none", "#5a3a2a", 3)
    return b


def b5_16_trisette():
    b = b5_parlor(night=True, lit=True)
    b += gemma(300, 900, 1.6, 1, sit=True, seat="#4a2e1c", arm=[(40, 70), (96, 60)], arm2=[(30, 80), (70, 90)]) + sanin(540, 900, 1.6, 1, sit=True, seat="#4a2e1c", arm=[(40, 70), (96, 56)], arm2=[(30, 80), (60, 90)])
    b += lenore(1080, 900, 1.6, -1, sit=True, seat="#4a2e1c", arm=[(40, 70), (96, 60)], arm2=[(30, 80), (70, 90)]) + pantaleone(1330, 900, 1.8, -1, sit=True, seat="#4a2e1c", arm=[(40, 60), (90, 50)])
    b += g(table(0, 0, 640, 200, "#7a3a40"), 800, 620, 1.0)
    b += "".join(rect(660 + i * 46, 598, 26, 36, "#f6efdc", 3) for i in range(4)) + "".join(rect(700 + i * 60, 606, 22, 30, "#e8dcc0", 3) for i in range(2))
    b += lamp(800, 600, .8, "#d89a40")
    return b


# ---------------------------------------------------------------- XXXI
def b5_17_morning_street():
    b = b5_street("dawn", 18)
    b += glow(500, 560, 800, "#ffd8a0", .2)
    b += polozov(1180, 886, 1.75, 1, coat="#6a4a32", arm=[(0, 70), (-10, 128)], arm2=[(-8, 66), (-6, 124)])
    b += sanin(640, 886, 1.8, 1, arm=[(20, 60), (30, 20)], arm2=[(-6, 64), (6, 120)], tilt=-6)
    return b


def b5_18_meeting_polozov():
    b = b5_street("day", 19)
    b += polozov(1100, 890, 1.8, -1, coat="#6a4a32", arm=[(30, 70), (70, 100)], arm2=[(0, 60), (10, 120)])
    b += sanin(640, 890, 1.8, 1, arm=[(60, 50), (110, 80)], arm2=[(-6, 64), (6, 120)])
    b += glow(800, 400, 700, "#fff0d0", .16)
    return b


def b5_hotel_day():
    b = wallroom("#a8987a", "#988868", lit=False, night=False, seed=33, rugcol="#6a3a3a", curtain="#5a4a6a", wx=1130)
    boxes = ""
    for i, (x, y, w, h, c) in enumerate(((120, 700, 150, 90, "#c8a870"), (160, 620, 120, 80, "#8a6a8a"), (330, 740, 130, 70, "#7a9a8a"), (60, 790, 160, 70, "#b88a5a"), (1420, 760, 140, 80, "#c8a870"), (1450, 690, 100, 70, "#6a8aa0"))):
        boxes += rect(x, y, w, h, c, 4) + rect(x + w / 2 - 6, y, 12, h, "#f0e0c0", 0, op(.7))
    return b + boxes


def b5_19_hotel_breakfast():
    b = b5_hotel_day()
    b += polozov(400, 890, 1.8, 1, coat="#7a3a3c", sit=True, seat="#4a2e1c", arm=[(30, 80), (70, 110)], arm2=[(20, 80), (40, 118)], tilt=-8)
    b += g(table(0, 0, 360, 130, "#efe6d2"), 800, 660, 1.0) + plate(800, 664, "#b8602c", .8) + cup(720, 664)
    b += waiter(1200, 880, 1.8, -1, arm=[(30, 50), (80, 30)], arm2=[(10, 70), (20, 120)], tilt=10) + sanin(1480, 880, 1.7, -1, arm=[(10, 70), (4, 124)], arm2=[(-6, 64), (6, 120)])
    return b


def b5_20_breakfast_talk():
    b = b5_hotel_day()
    b += polozov(430, 892, 1.8, 1, coat="#7a3a3c", sit=True, seat="#4a2e1c", arm=[(40, 90), (100, 80)], arm2=[(30, 90), (70, 110)], tilt=6)
    b += sanin(1240, 892, 1.8, -1, sit=True, seat="#4a2e1c", arm=[(50, 40), (110, 20)], arm2=[(30, 90), (60, 120)], tilt=-4)
    b += b5_table_set(840, 600, 760, True, "#f6efdc") + circ(800, 584, 22, "#f0d890") + rect(640, 560, 18, 40, "#5a8a3a", 3) + rect(900, 570, 18, 30, "#8a2a2a", 3)
    return b


def b5_21_polozov_sleeps():
    b = b5_hotel_day()
    b += g(chair(0, 0, 1.4, "#6a3a30"), 640, 760, 1.5)
    b += polozov(620, 890, 1.8, 1, coat="#7a3a3c", sit=True, seat="#6a3a30", arm=[(20, 90), (60, 120)], arm2=[(10, 80), (40, 120)], tilt=-14)
    b += g(line(0, 0, 40, -6, "#e8e0d0", 7) + circ(46, -6, 4, "#d84a2a"), 740, 620, 1.2)
    b += "".join(path(f"M{x} {y} q18 -10 0 -22 q-18 -12 0 -24", "none", "#cfc8c0", 4, op(.5)) for x, y in ((796, 580), (812, 540)))
    b += sanin(1130, 890, 1.8, -1, arm=[(10, 70), (4, 124)], arm2=[(-8, 62), (4, 118)]) + g(ell(0, 0, 34, 8, "#2a2630") + rect(-14, -40, 28, 40, "#2a2630"), 1260, 640, 1.2)
    return b


SCENES = [
    ("XXVII", 1, "b5_01_garden_wait", b5_01_garden_wait),
    ("XXVII", 4, "b5_02_gemma_passes", b5_02_gemma_passes),
    ("XXVII", 9, "b5_03_bench_silent", b5_03_bench_silent),
    ("XXVII", 17, "b5_04_bench_pleading", b5_04_bench_pleading),
    ("XXVII", 33, "b5_05_hands_to_eyes", b5_05_hands_to_eyes),
    ("XXVII", 41, "b5_06_leave_garden", b5_06_leave_garden),
    ("XXVIII", 1, "b5_07_pantaleone_street", b5_07_pantaleone_street),
    ("XXVIII", 19, "b5_08_klueber", b5_08_klueber),
    ("XXVIII", 22, "b5_09_shop_front", b5_09_shop_front),
    ("XXVIII", 25, "b5_10_lenore_corner", b5_10_lenore_corner),
    ("XXIX", 3, "b5_11_lenore_softens", b5_11_lenore_softens),
    ("XXX", 1, "b5_12_practical_talk", b5_12_practical_talk),
    ("XXX", 30, "b5_13_shop_counter", b5_13_shop_counter),
    ("XXX", 31, "b5_14_dinner", b5_14_dinner),
    ("XXX", 32, "b5_15_garnet_cross", b5_15_garnet_cross),
    ("XXX", 40, "b5_16_trisette", b5_16_trisette),
    ("XXXI", 1, "b5_17_morning_street", b5_17_morning_street),
    ("XXXI", 4, "b5_18_meeting_polozov", b5_18_meeting_polozov),
    ("XXXI", 32, "b5_19_hotel_breakfast", b5_19_hotel_breakfast),
    ("XXXI", 37, "b5_20_breakfast_talk", b5_20_breakfast_talk),
    ("XXXI", 73, "b5_21_polozov_sleeps", b5_21_polozov_sleeps),
]

ALT = {
    "b5_01_garden_wait": "Sanin paces the grey, misty public garden near a small gazebo while a gardener scrapes the path and an old woman in black hobbles by.",
    "b5_02_gemma_passes": "In a grey mantilla and dark hat, Gemma walks past Sanin along the garden path without a word, and he follows her.",
    "b5_03_bench_silent": "Sanin and Gemma sit at opposite ends of a bench behind lilacs, silent; she holds a small umbrella and he stares at her folded hands.",
    "b5_04_bench_pleading": "Sanin pleads with outstretched hands on the garden bench while Gemma bows her head; a stout traveller with a satchel passes in the distance.",
    "b5_05_hands_to_eyes": "Gemma lets her hands rest in his, and Sanin presses them to his eyes, overcome with happiness, on the bench among lilacs.",
    "b5_06_leave_garden": "A gardener's spade scrapes nearby as Sanin and Gemma rise from the bench and walk out of the garden together toward home.",
    "b5_07_pantaleone_street": "Sanin and Gemma stroll a Frankfurt street, glowing with happiness, while far behind them old Pantaleone, muffled in a scarf, creeps along the wall.",
    "b5_08_klueber": "Klüber, curled and stiff in a new hat and coat, sneers at Sanin and Gemma, who stands calmly holding Sanin's hand.",
    "b5_09_shop_front": "Sanin and Gemma stop before the Roselli confectionery with its sweets in the window, holding hands before going in to face her mother.",
    "b5_10_lenore_corner": "Frau Lenore sits in the corner turned to the wall, weeping, while Gemma stands like a statue and Sanin stands lost beside her.",
    "b5_11_lenore_softens": "Calmer now, Frau Lenore sits between Sanin and Gemma and lets him take her hand, while Pantaleone peers in from the doorway.",
    "b5_12_practical_talk": "At the table in the parlour Frau Lenore questions Sanin about money and Russia while Gemma stands by and Emilio listens from the side.",
    "b5_13_shop_counter": "Happy Sanin stands behind the confectionery counter, handing two little girls far more sweets than they paid for.",
    "b5_14_dinner": "At dinner Sanin sits beside Gemma as her betrothed; Frau Lenore talks, Emilio laughs, and Pantaleone sulks at the far end.",
    "b5_15_garnet_cross": "In the garden by the cherry tree Gemma tears the garnet cross from her neck and gives it to Sanin, promising his faith will be hers.",
    "b5_16_trisette": "In the lamp-lit parlour in the evening the family plays cards, as if nothing had changed, around the table with a lamp.",
    "b5_17_morning_street": "Early the next morning Sanin walks a Frankfurt street, thinking how to sell his estate, behind a heavy, waddling figure.",
    "b5_18_meeting_polozov": "Sanin greets his old schoolmate Ippolit Sidorovich Polozov, a heavy, pale man with small eyes, whom he meets by chance in the street.",
    "b5_19_hotel_breakfast": "In a Frankfurt hotel Polozov slumps in an armchair among boxes of purchases for his wife while a waiter bows to take his breakfast order.",
    "b5_20_breakfast_talk": "Over a rich breakfast, Polozov chews with a napkin at his neck while Sanin tells him he needs money to marry.",
    "b5_21_polozov_sleeps": "Polozov dozes in his armchair with a cigar after agreeing that Sanin should come to Wiesbaden to meet his wife, and Sanin takes his hat.",
}
FX = {"b5_16_trisette": "flicker"}

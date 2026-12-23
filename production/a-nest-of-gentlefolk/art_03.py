#!/usr/bin/env python3
"""art_03.py: pictures of chapters XI-XVI of A Nest of Gentlefolk (Fedya's childhood, student years, the Korobyins, the wedding, Petersburg and Paris, the note)."""
import math
from artbase import *


# ---------------------------------------------------------------- small helpers
def shd(x, y, rx):
    return ell(x, y, rx, rx * .14, "#000", op(.3))


def sitkid(x, y, s=1.0, flip=1, col="#4a6a9a", hair="#4a3020", arm=None, tilt=0):
    return g(woman(0, 0, 1, 1, col, hair, "short", sit=True, arm=arm, tilt=tilt), x, y, s * .52, flip)


def boy(x, y, s=1.0, flip=1, col="#4a6a9a", hair="#4a3020", arm=None):
    return child(x, y, s * 1.3, flip, col, hair, arm)


def hat(x, y, s=1.0, flip=1, tall=1.0, w=1.04, col="#17121a"):
    """top hat on a man() figure drawn with the same x, y, s, flip."""
    sc = s * w
    hx = x + 6 * sc * flip
    hy = y - (140 * tall + 122 * tall + 40) * sc
    return rect(hx - 34 * sc, hy - 80 * sc, 68 * sc, 56 * sc, col, 4) + ell(hx, hy - 26 * sc, 52 * sc, 10 * sc, col)


def floorline(y, col="#00000055", n=9, x0=-200, x1=1800):
    return "".join(line(800 + (x - 800) * .3, y, x, H, "#000", 3, op(.25)) for x in range(x0, x1, 150))


def wallpaper(col, stripe, fy=660, floor="#3a251c", fl2="#180e0e"):
    b = rect(0, 0, W, fy, col) + "".join(rect(x, 0, 14, fy, stripe, 0, op(.5)) for x in range(30, W, 96))
    b += rect(0, fy - 70, W, 70, "#00000026") + rect(0, fy - 76, W, 8, "#00000040")
    b += vgrad(0, fy, W, H - fy, floor, fl2) + "".join(line(800 + (x - 800) * .55, fy, x, H, "#000", 3, op(.28)) for x in range(-600, 2300, 130))
    return b


def chandelier(x, y, s=1.0):
    b = line(0, -260, 0, 0, "#6a5a30", 4) + ell(0, 0, 120, 16, GOLD) + ell(0, 14, 80, 12, "#b58a42")
    for dx in (-100, -50, 0, 50, 100):
        b += rect(dx - 4, -30, 8, 30, "#f4efe2") + path(f"M{dx} -38 C{dx+8} -26 {dx+4} -30 {dx} -30 C{dx-4} -30 {dx-8} -26 {dx} -38 Z", "#ffd04a")
    return glow(x, y, 330 * s, "#ffd890", .5) + g(b, x, y, s)


def window_night(x, y, w, h, seed=3, curtain="#4a3040"):
    return window(x, y, w, h, ("#0e1230", "#2a2c58"), rain=False, seed=seed, curtain=curtain, garden=False)


def rope_pole(x, y0, y1):
    return rect(x - 9, y1, 18, y0 - y1, "#5a3e28") + ell(x, y1, 14, 6, "#7a5a3c") + rect(x - 40, y0 - 6, 80, 14, "#3a2a1c", 4)


def knit(x, y, s=1.0):
    return g(circ(0, 0, 16, "#a85a58") + path("M-14 -4 q14 10 28 0 M-12 6 q12 -8 26 -2", "none", "#7a3a3a", 3) + line(8, -4, 70, -44, "#d8c8a0", 4) + line(14, 4, 76, -26, "#d8c8a0", 4)
             + path("M16 -2 q30 -4 40 20 t30 -10", "none", "#a85a58", 3), x, y, s)


def blossom(x, base, h, seed):
    return tree(x, base, h, trunk="#4a3a30", leaf=("#f6dde0", "#fbeff0", "#ecc4cc", "#cfe0b0"), seed=seed)


# ---------------------------------------------------------------- XI
def emblems_book():
    b = wallpaper("#6a5a44", "#5c4c38", 660, "#3a2a1c")
    b += window(1010, 100, 300, 350, ("#8a909a", "#b8bcc0"), rain=False, seed=31, curtain="#4a3a34", garden=False) + frame(140, 130, 210, 150, "#4a4a40") + frame(430, 170, 120, 100, "#5a4a3a")
    b += rug(660, 850, 560, "#4a3028") + glow(1160, 420, 380, "#e8ecf0", .25)
    b += chair(1260, 800, 1.6, "#3a2418", -1) + shd(1260, 805, 120) + glafira(1250, 800, 1.6, -1, sit=True, arm=[(-30, 66), (-60, 70)], arm2=[(-26, 58), (-48, 66)])
    b += chair(600, 840, 1.5, "#4a2e1c") + shd(630, 845, 110) + sitkid(630, 840, 2.7, 1, col="#6a6e8a", arm=[(30, 56), (62, 66)], tilt=5)
    # the big book on his knees
    b += g(rect(-100, -66, 200, 130, "#6a2a2a", 6) + rect(-92, -58, 184, 114, "#e8dcc0") + line(0, -58, 0, 56, "#8a6a3a", 4) + ell(-46, -4, 24, 22, "#d8a888") + path("M-60 -22 q14 -26 28 0", "none", "#7a5a3a", 3)
           + circ(48, -8, 18, "none", 'stroke="#7a5a3a" stroke-width="3"') + path("M30 14 q18 -34 36 0", "none", "#7a5a3a", 3), 800, 620, 1.05, 1, 'transform-origin="0 0"') if False else ""
    b += g(rect(-100, -66, 200, 130, "#6a2a2a", 6) + rect(-92, -58, 184, 114, "#e8dcc0") + line(0, -58, 0, 56, "#8a6a3a", 4) + ell(-46, -2, 24, 22, "#d8a888") + path("M-60 -22 q14 -26 28 0", "none", "#7a5a3a", 3)
           + path("M30 14 q18 -34 36 0", "none", "#7a5a3a", 3) + circ(48, -14, 12, "none", 'stroke="#7a5a3a" stroke-width="3"'), 740, 660, 1.0)
    b += g(path("M0 -4 q-40 6 -80 40", "none", "#5a4a3a", 4), 0, 0, 1)
    return b


def childhood_room():
    b = wallpaper("#40342c", "#382c24", 660, "#2c1e16", "#100808") + rug(800, 850, 640, "#3a2428")
    b += window_night(1180, 120, 240, 300, 32, "#3a2a2a") + frame(170, 170, 150, 110, "#3a3a34")
    # trembling shadows of the women on the wall
    for sx, sy, sc in ((700, 300, 1.4), (1010, 270, 1.5), (1330, 330, 1.3)):
        b += g(ell(0, -300, 36, 44, "#000") + path("M-60 0 C-70 -100 -50 -250 0 -260 C50 -250 70 -100 60 0 Z", "#000"), sx, sy + 200, sc, 1, op(.3))
    b += glow(900, 560, 560, "#ffc873", .5)
    b += g(table(0, 0, 260, 130, "#4a3428"), 900, 640, 1.0) + candle(900, 636, 1.2)
    b += shd(620, 812, 130) + chair(620, 810, 1.6, "#3a2418") + glafira(620, 810, 1.5, 1, sit=True, arm=[(40, 62), (80, 80)], arm2=[(30, 52), (70, 74)]) + knit(720, 700, 1.1)
    b += shd(1250, 812, 130) + chair(1250, 810, 1.6, "#3a2418", -1) + maid(1250, 810, 1.5, -1, dress="#6a5a48", sit=True, arm=[(-40, 62), (-80, 80)], arm2=[(-30, 52), (-70, 74)]) + knit(1150, 700, 1.1)
    b += shd(1010, 700, 90) + woman(1010, 700, 1.1, -1, dress="#7a8a7a", hair="#d8d0b0", style="bun", sit=True, arm=[(-30, 58), (-60, 76)]) + knit(960, 610, .9)
    b += sitkid(240, 840, 2.5, 1, col="#6a6e8a", arm=[(30, 56), (60, 70)], tilt=6) + rect(270, 700, 100, 66, "#6a2a2a", 4) + rect(276, 704, 88, 58, "#e0d4b8")
    b += glow(900, 600, 260, "#ffc873", .25)
    return b


def spartan_boy():
    b = sky("dawn") + clouds(41, 4, 80, 240, "#fff4e0", .6) + hill(520, "#8a9a78", 42, 20) + grass(560, ("#5a7a48", "#2e4a28"), 43)
    b += house(1180, 600, 1.1, wall_="#cfc4a8", roof="#5a6a58") + tree(160, 700, 480, seed=44)
    sx, py = 860, 800
    b += shd(sx, py, 40) + rope_pole(sx, py, 250) + line(sx, 262, 1190, 578, "#8a6a3a", 5)
    # the running boy in Scotch dress, kilt-like skirt, bare legs, cap with feather
    bx, by, bs = 1100, 830, 1.9
    sc = bs * 1.3 * .52
    b += shd(bx, by, 70) + boy(bx, by, bs, -1, col="#9a3a3a", hair="#3a2418", arm=[(-26, 56), (-70, 58)])
    hx, hy = bx - 5 * sc, by - 292 * sc
    b += path(f"M{hx-22*sc:.0f} {hy-24*sc:.0f} C{hx-20*sc:.0f} {hy-52*sc:.0f} {hx+20*sc:.0f} {hy-52*sc:.0f} {hx+24*sc:.0f} {hy-22*sc:.0f} Z", "#2a3a5a") + path(f"M{hx:.0f} {hy-46*sc:.0f} q-10 -40 20 -62", "none", "#c8b070", 5)
    b += "".join(circ(bx + 30 + i * 30, by - 160 - (i % 3) * 40, 5, "#9ac8e8", op(.8)) for i in range(7))
    # arcs of motion
    b += path("M560 790 Q860 880 1160 800", "none", "#fff", 3, op(".25") + ' stroke-dasharray="14 12"')
    b += shd(420, 852, 90) + ivan_petrovich(420, 850, 1.55, 1, arm=[(10, 70), (-30, 52)], arm2=[(-12, 66), (26, 58)])
    b += shd(1420, 860, 80) + footman(1420, 860, 1.4, -1, coat="#4a3a2a", arm=[(-20, 80), (-30, 120)], arm2=[(-10, 70), (-20, 110)])
    b += rect(1290, 790, 60, 70, "#6a4a2a", 6) + ell(1320, 790, 30, 8, "#7ab0d0") + path("M1286 800 q-30 24 -10 50", "none", "#5a3a22", 5)
    return b


def ivan_petrovich_fallen():
    b = wallpaper("#7a7468", "#6c675c", 650, "#4a3a2c", "#241810") + window(130, 120, 300, 340, ("#a8aeb4", "#d8dce0"), rain=False, seed=51, curtain=None, garden=False)
    # snow behind the window panes
    b += "".join(circ(150 + (i * 53) % 270, 140 + (i * 37) % 280, 4, "#fff", op(.8)) for i in range(26)) + rect(130, 400, 300, 60, "#e6eaee")
    # the open door to the porch with Glafira and the peasants
    b += rect(1160, 130, 290, 520, "#d4d8dc") + rect(1160, 130, 290, 40, "#8a8a8a") + vgrad(1170, 170, 270, 480, "#c8ccd0", "#e8ecee")
    b += glafira(1290, 590, .62, 1, arm=[(18, 40), (40, 56)]) + oldman(1360, 612, .6, -1, coat="#6a5a48", arm=[(-10, 50), (-6, 70)]) + oldman(1230, 616, .58, 1, coat="#7a6a58", hair="#5a4a3a", beard=None)
    b += rect(1140, 120, 30, 540, "#4a3a2c") + rect(1440, 120, 30, 540, "#4a3a2c") + rug(700, 850, 520, "#5a3a2c")
    b += chair(520, 820, 1.9, "#4a2e1c") + shd(560, 826, 150) + ivan_petrovich(540, 820, 1.7, 1, sit=True, tilt=12, coat="#bdb4a0", arm=[(34, 70), (66, 70)], arm2=[(10, 62), (40, 82)])
    b += path("M500 640 C520 700 640 700 700 740 L700 790 L500 790 Z", "#6a6a74", e=op(.9))
    b += shd(900, 830, 100) + lavretsky(900, 830, 1.7, -1, coat="#3a463a", arm=[(-10, 76), (-34, 108)], arm2=[(-4, 70), (-20, 112)])
    return b


def blind_father():
    b = wallpaper("#5a5040", "#4e4436", 650, "#34241a", "#140c08") + window_night(1180, 120, 250, 320, 52, "#3a2a2a") + glow(780, 520, 640, "#ffc873", .4)
    b += rug(760, 850, 640, "#4a2830") + g(table(0, 0, 230, 110, "#5a4430"), 330, 700, 1.0) + lamp(330, 696, 1.1, "#d8803c")
    b += chair(800, 840, 2.1, "#3a2418") + shd(840, 846, 170) + ivan_petrovich(820, 840, 1.9, 1, sit=True, tilt=16, coat="#c0b8a0", arm=[(40, 60), (56, 20)], arm2=[(10, 64), (46, 84)])
    b += path("M780 600 C800 700 960 690 1000 760 L1000 820 L780 820 Z", "#7a5a5a", e=op(.85))
    b += shd(470, 870, 90) + glafira(470, 870, 1.5, 1, arm=[(20, 70), (46, 98)], arm2=[(10, 64), (30, 100)])
    b += shd(1150, 880, 90) + lavretsky(1150, 880, 1.65, -1, coat="#3a463a", tilt=-4, arm=[(-16, 72), (-30, 110)], arm2=[(-4, 72), (-12, 112)])
    b += shd(1400, 900, 80) + anton(1420, 900, 1.5, -1, arm=[(-10, 70), (-24, 110)], arm2=[(0, 70), (-6, 110)]) + shd(1020, 700, 60) + maid(1030, 700, .9, -1, arm=[(-10, 60), (-20, 96)])
    return b


def balcony_death():
    b = terrace_bg("day", 61) + clouds(62, 3, 60, 200, "#ffffff", .7)
    b += blossom(300, 600, 360, 63) + blossom(760, 560, 300, 64) + blossom(1250, 590, 330, 65)
    b += rect(0, 560, W, 14, "#e6dcc4") + "".join(rect(x, 574, 18, 70, "#efe8d4", 4) + ell(x + 9, 590, 14, 10, "#efe8d4") for x in range(0, W, 56))
    b += rect(0, 640, W, 24, "#cfc4a8") + glow(1300, 160, 380, "#fff0b0", .35)
    b += chair(560, 880, 2.1, "#4a2e1c") + shd(600, 886, 170) + ivan_petrovich(580, 880, 1.8, 1, sit=True, tilt=-20, coat="#c8c0a8", arm=[(30, 70), (60, 94)], arm2=[(10, 66), (40, 90)])
    b += shd(1000, 890, 100) + glafira(1000, 890, 1.7, -1, arm=[(-34, 40), (-76, 10)], arm2=[(-10, 70), (-8, 108)])
    b += g(ell(0, 6, 22, 6, "#cfd6e4") + path("M-16 -18 L16 -18 C14 0 8 4 0 4 C-8 4 -14 0 -16 -18 Z", "#f8f6ee") + ell(0, -18, 16, 4, "#a8782a"), 924, 790, 1.5)
    b += shd(1360, 900, 100) + lavretsky(1360, 900, 1.8, 1, coat="#3a463a", arm=[(26, 60), (70, 52)], arm2=[(10, 62), (60, 54)], tilt=-3)
    return b


# ---------------------------------------------------------------- XII
def moscow_lodging():
    b = wallpaper("#4a3e36", "#3e342c", 640, "#2c2018", "#100a08") + window_night(1150, 120, 250, 330, 71, "#2a2a3a")
    b += rect(80, 130, 340, 510, "#2e1e12") + "".join(rect(100 + (i % 4) * 78, 150 + (i // 4) * 96, 62, 80, ["#6a2a2a", "#2a4a5a", "#8a6a2a", "#3a3a5a", "#5a3a2a"][(i * 3) % 5]) for i in range(16))
    b += glow(760, 560, 560, "#ffc873", .4) + rug(780, 870, 600, "#3a2430")
    b += g(rect(-250, -22, 500, 24, "#4a2e1c") + rect(-230, 2, 22, 170, "#3a2418") + rect(208, 2, 22, 170, "#3a2418") + rect(-230, 28, 460, 18, "#3a2418"), 880, 640, 1.0)
    b += books(700, 618, 4) + books(1000, 618, 3) + paper_sheet(880, 614, 110, 14, -2) + lamp(840, 618, .9, "#3a8a5a")
    b += chair(620, 830, 1.9, "#4a2e1c") + shd(660, 836, 160) + lavretsky(640, 830, 1.6, 1, sit=True, coat="#2e3a2e", tilt=8, arm=[(60, 90), (96, 120)], arm2=[(30, 100), (80, 130)])
    return b


def student_lavretsky():
    b = sky("grey") + rect(0, 0, W, H, "#e8eef4", e=op(.15)) + rect(0, 560, W, 340, "#e6eaee") + vgrad(0, 640, W, 260, "#dfe4ea", "#b8c0ca")
    # the university building
    b += rect(60, 200, 1100, 360, "#d8c890") + rect(60, 180, 1100, 28, "#b8a870") + path("M300 200 L610 90 L920 200 Z", "#e6dcb0") + "".join(rect(380 + i * 85, 220, 34, 330, "#f2ecd0") for i in range(7))
    b += "".join(rect(100 + i * 160, 270, 56, 90, "#4a5060") for i in (0, 1, 7, 6)) + rect(560, 400, 100, 160, "#4a3a2a") + rect(0, 556, W, 14, "#a8a090")
    # snowfall
    r = R(72)
    b += "".join(circ(r.uniform(0, W), r.uniform(0, H), r.uniform(1.5, 3.4), "#fff", op(f"{r.uniform(.4, .9):.2f}")) for _ in range(120))
    # sledge with a pair of horses, right side
    b += horse(1420, 790, .85, -1, col="#3a2a22") + horse(1290, 800, .95, -1, col="#6a3c24") + line(1100, 740, 1230, 720, "#17121a", 6)
    b += g(path("M-150 -80 L150 -80 L170 -140 L-130 -140 Z", "#5a3a28") + rect(-150, -140, 20, 90, "#4a2e1c") + path("M-190 0 L170 0 C210 0 220 -30 190 -40 L-180 -40 Z", "#17121a") + rect(-120, -110, 250, 28, "#7a5a3a"), 1000, 820, 1.1)
    b += shd(920, 830, 80) + lavretsky(900, 840, 1.8, -1, coat="#2a3450", trousers="#2a2a34", arm=[(-30, 66), (-52, 90)], arm2=[(-4, 70), (-6, 110)])
    for i, (sx, c) in enumerate(((330, "#3a3a4a"), (470, "#4a3a3a"), (190, "#2e3e4e"))):
        b += shd(sx, 850 + i * 12, 60) + man(sx, 850 + i * 12, 1.5, 1, coat=c, trousers="#2a2a34", hair=["#c8a460", "#3a2a1a", "#7a5a38"][i], wide=.72, tall=1.0, arm=[(8, 70), (6, 112)], arm2=[(-6, 70), (-8, 110)])
    return b


def _box_interior():
    b = rect(0, 0, W, H, "#2a0e14") + vgrad(0, 0, W, 500, "#3a1018", "#5a1c22")
    b += "".join(rect(x, 0, 6, 520, "#c79a4a", 0, op(.35)) for x in range(20, W, 120))
    return b


def theatre_box():
    b = rect(0, 0, W, H, "#1c0a10") + vgrad(0, 0, 760, 560, "#3a2a2a", "#7a5a38") + glow(380, 330, 480, "#ffd890", .45)
    # the stage left, lit
    b += rect(0, 120, 720, 380, "#c8a068", e=op(.55)) + path("M0 80 C140 120 220 60 340 120 C460 60 580 120 720 80 L720 0 L0 0 Z", "#8a1c24") + g(man(0, 0, 1, 1, coat="#6a2030", hair="#2a1a14", style="long", arm=[(70, 20), (116, -20)]), 200, 500, 1.0)
    b += chandelier(1000, 120, 1.1) + glow(1000, 300, 500, "#ffd890", .2)
    # the dress-circle box
    b += rect(820, 160, 700, 420, "#4a1018") + rect(800, 120, 740, 60, "#c79a4a") + rect(800, 120, 40, 520, "#c79a4a") + rect(1500, 120, 40, 520, "#c79a4a")
    b += vgrad(840, 180, 660, 380, "#5a1820", "#3a0c14")
    b += shd(1200, 640, 90)
    b += mikhalevich(1420, 640, 1.2, -1, coat="#4a4a50", arm=[(-20, 60), (-26, 90)]) + man(1020, 640, 1.1, -1, coat="#2a2a30", hair="#d0d0cc", style="bald", wide=1.1, moust="#d0d0cc", chain=True, arm=[(-16, 66), (-22, 100)])
    b += woman(1190, 640, 1.1, -1, dress="#8a8a4a", hair="#2a2a2a", style="bun", wide=1.1, arm=[(-30, 80), (-50, 100)])
    b += varvara(1300, 650, 1.2, -1, dress="#7a2a4a", arm=[(-34, 70), (-62, 110)], arm2=[(-20, 78), (-40, 114)], tilt=-4)
    b += rect(780, 540, 780, 110, "#8a1c24") + rect(770, 530, 800, 24, "#c79a4a") + "".join(circ(800 + i * 52, 596, 14, "#c79a4a", op(.5)) for i in range(15))
    # the stalls: seat backs and heads, Lavretsky among them
    b += rect(0, 700, W, 200, "#1a0a10")
    r = R(73)
    b += "".join(ell(60 + i * 118 + r.uniform(-10, 10), 745 + r.uniform(-6, 12), 30, 36, "#0c0608") for i in range(14))
    b += lavretsky(560, 1020, 1.55, 1, coat="#2a3450", tilt=-10, arm=[(20, 70), (30, 100)])
    b += rect(0, 810, W, 100, "#2a0c12") + rect(0, 800, W, 14, "#c79a4a", 0, op(.6))
    return b


def theatre_eyes():
    b = rect(0, 0, W, H, "#241014") + vgrad(0, 0, W, 600, "#3a1018", "#5a1c22") + chandelier(600, 60, 1.5)
    b += rect(0, 0, 90, H, "#8a1c24") + path("M0 0 C60 200 80 400 0 600 Z", "#c79a4a", e=op(.35))
    b += mikhalevich(1300, 1000, 1.5, -1, coat="#4a4a50", arm=[(-16, 66), (-20, 90)]) + woman(1500, 1000, 1.4, -1, dress="#8a8a4a", hair="#2a2a2a", style="bun", wide=1.1, arm=[(-20, 60), (-30, 90)])
    b += glow(900, 500, 460, "#ffe0b0", .35) + varvara(940, 1180, 2.5, -1, dress="#7a2a4a", arm=[(-34, 64), (-80, 74)], arm2=[(-20, 70), (-60, 80)], tilt=-8)
    b += rect(0, 770, W, 130, "#8a1c24") + rect(0, 760, W, 26, "#c79a4a") + "".join(circ(40 + i * 72, 840, 18, "#c79a4a", op(.5)) for i in range(23))
    # a thread of looks: the stalls below on the left
    b += ell(190, 960, 190, 90, "#0c0608")
    b += path("M780 520 C640 600 420 700 300 760", "none", "#ffe0b0", 3, op(".35") + ' stroke-dasharray="8 10"')
    b += lavretsky(240, 1150, 1.4, 1, coat="#2a3450", tilt=-14, arm=[(20, 70), (30, 100)])
    b += rect(0, 880, W, 40, "#1a0a10")
    return b


def mikhalevich_praise():
    b = wallpaper("#6a5e4a", "#5e5240", 640, "#3a2a1c", "#1c1008") + window(1160, 120, 250, 330, ("#aebcc8", "#dce0dc"), rain=False, seed=74, curtain=None, garden=False)
    b += bed(250, 640, 1.0, "#4a3a3a", "#cfc8b8") + books(520, 640, 4) + g(table(0, 0, 300, 140, "#6a4a30"), 860, 700, 1.0) + books(780, 692, 3) + paper_sheet(900, 690, 90, 12, 4)
    b += rug(900, 860, 600, "#3a2c28") + chair(660, 850, 1.9, "#4a2e1c") + shd(700, 856, 150)
    b += lavretsky(670, 850, 1.7, 1, sit=True, coat="#3a463a", tilt=8, arm=[(30, 80), (50, 112)], arm2=[(10, 80), (30, 114)])
    b += circ(710, 520, 24, "#d86a5a", op(.35))
    b += shd(1120, 900, 100) + mikhalevich(1120, 900, 1.9, -1, coat="#4a4a50", arm=[(-80, 20), (-136, -40)], arm2=[(70, 30), (120, -10)])
    return b


# ---------------------------------------------------------------- XIII - XIV
def korobyin_house():
    b = sky("grey") + clouds(81, 4, 60, 220, "#ffffff", .5) + hill(480, "#6a7060", 82, 14) + rect(0, 560, W, 340, "#9a9486") + vgrad(0, 640, W, 260, "#8a8478", "#5a564e")
    b += rect(0, 540, 460, 120, "#b8a888") + rect(1180, 500, 420, 160, "#a8a080") + "".join(rect(30 + i * 100, 580, 40, 54, "#3a3a44") for i in range(4)) + "".join(rect(1210 + i * 100, 550, 40, 60, "#3a3a44") for i in range(4))
    # the low house with the huge coat of arms on its roof
    b += rect(430, 430, 740, 230, "#d8c898") + path("M400 436 L520 350 L1080 350 L1200 436 Z", "#7a4a3a") + rect(430, 640, 740, 26, "#a89870")
    b += "".join(rect(480 + i * 150, 480, 64, 90, "#ffc873" if i in (1, 3) else "#4a4a58") + line(512 + i * 150, 480, 512 + i * 150, 570, "#d8c898", 4) for i in range(5)) + rect(780, 520, 56, 120, "#4a3024")
    b += path("M640 360 L960 360 L960 250 C960 190 800 150 800 150 C800 150 640 190 640 250 Z", "#e6d8a0", "#8a6a2a", 8) + path("M670 350 L930 350 L930 262 C930 210 800 180 800 180 C800 180 670 210 670 262 Z", "#2a3a6a")
    b += path("M740 250 L800 200 L860 250 L800 330 Z", "#c0222a") + path("M755 205 L775 175 L800 195 L825 175 L845 205 Z", GOLD) + circ(800, 270, 20, GOLD)
    b += shd(1320, 880, 110) + man(1320, 880, 1.9, -1, coat="#3a3a44", trousers="#2a2a30", hair="#1a1418", style="bald", moust="#1a1418", wide=1.35, tall=.97, chain=True, arm=[(-24, 76), (-36, 108)], arm2=[(-4, 70), (6, 108)])
    b += path("M1246 540 L1268 620", "none", "#c0222a", 8) if False else ""
    b += tree(150, 700, 460, seed=83, leaf=("#4a5a38", "#5a6a40", "#3a4a2c"))
    return b


def general_ball():
    b = wallpaper("#b8a888", "#a89878", 650, "#6a4a30", "#2a1a10") + chandelier(450, 100, 1.1) + chandelier(1150, 100, 1.1) + rect(0, 0, W, 90, "#8a1c24", e=op(.0))
    b += rect(0, 640, W, 30, "#00000020") + glow(800, 400, 700, "#ffe0a0", .25)
    b += mirror(1160, 130, 300, 400) if False else ""
    # dancers at the back
    cols = ["#7a2a4a", "#3a6a8a", "#6a8a4a", "#8a6a3a"]
    for i, dx in enumerate((620, 780, 940, 1100, 1260, 1420)):
        b += shd(dx, 700, 60) + woman(dx, 700, .8, 1, dress=cols[i % 4], hair="#5a3a22", style="bun", arm=[(14, 50), (40, 62)]) + man(dx + 56, 700, .8, -1, coat=["#24304a", "#2a2a30", "#3a2a3a"][i % 3], trousers="#2a2a30", hair="#5a4a3a", wide=.8, arm=[(-20, 60), (-40, 70)])
    b += g(table(0, 0, 340, 150, "#3a6a4a"), 400, 700, 1.0) + g(rect(-6, -26, 12, 26, "#e8dcc0") + path("M0 -4 L24 -34", "none", "#e8dcc0", 4), 330, 692, 1.0) + rect(430, 686, 28, 18, "#f4efe2") + rect(464, 680, 28, 20, "#c04040")
    b += man(230, 860, 1.5, 1, coat="#2e2a3a", hair="#bdb9b2", style="bald", wide=.9, arm=[(20, 70), (50, 90)]) + shd(230, 862, 80)
    b += shd(780, 860, 120) + man(760, 860, 1.7, 1, coat="#3a3a44", trousers="#2a2a30", hair="#1a1418", style="bald", moust="#1a1418", wide=1.35, tall=.97, chain=True, arm=[(20, 70), (46, 90)], arm2=[(-10, 70), (-12, 108)])
    b += shd(1280, 860, 130) + chair(1280, 850, 1.5, "#6a3a2a", -1) + woman(1280, 850, 1.3, -1, dress="#2a5a3a", hair="#8a6a3a", style="bun", sit=True, wide=1.1, arm=[(-30, 60), (-18, 30)], arm2=[(-10, 60), (-30, 88)])
    b += g(path("M0 0 q-6 12 0 18 q6 -6 0 -18 Z", "#8ac0e8"), 1222, 530, 1.4) if False else ""
    b += path("M1244 546 q-8 16 0 24 q8 -8 0 -24 Z", "#8ac0e8")
    return b


def varvara_institute():
    b = wallpaper("#c4b896", "#b4a886", 650, "#6a4a30", "#2a1a10") + window(1100, 90, 320, 400, ("#aebcc8", "#e8ecea"), rain=False, seed=84, curtain="#8a6a5a", garden=True)
    b += frame(180, 130, 200, 160, "#6a5a70") + g(piano(0, 0, 1.2), 300, 700, 1.0) + books(560, 700, 4) + glow(1000, 560, 500, "#fff4d8", .3)
    b += shd(780, 900, 130) + varvara(780, 900, 2.0, 1, dress="#c9c4d8", hair="#5a3018", style="bun", arm=[(30, 70), (60, 84)], arm2=[(10, 62), (44, 94)], collar="#ffffff")
    b += g(rect(-30, -8, 60, 18, "#f1ead6", 8) + path("M-30 -4 L30 4", "none", "#8a7a5a", 2), 880, 705, 1.6) if False else ""
    b += g(rect(-50, -14, 100, 28, "#efe6cf", 12) + line(-44, -6, 44, -6, "#9a8a6a", 2) + line(-44, 4, 44, 4, "#9a8a6a", 2), 862, 668, 1.2)
    b += circ(660, 400, 20, GOLD, op(.0))
    return b


def korobyin_drawing_room():
    b = wallroom("#9a8a6a", "#8a7a5a", lit=False, night=False, seed=85, rugcol="#5a3a3c", curtain="#6a4a44", wx=1250)
    b += g(piano(0, 0, 1.3), 640, 740, 1.0) + glow(500, 560, 300, "#ffe8c0", .22)
    b += shd(370, 820, 100) + chair(370, 820, 1.4, "#4a2e1c") + varvara(370, 820, 1.55, 1, dress="#7a2a4a", sit=True, arm=[(60, 60), (120, 66)], arm2=[(50, 52), (110, 68)], tilt=-3)
    b += shd(960, 880, 100) + lavretsky(950, 880, 1.8, -1, coat="#3a463a", tilt=-6, arm=[(-10, 72), (-24, 104)], arm2=[(-4, 70), (-10, 110)])
    b += shd(1180, 880, 100) + mikhalevich(1180, 880, 1.7, -1, arm=[(-60, 40), (-110, 0)], arm2=[(-4, 70), (-6, 110)])
    b += chair(1450, 860, 1.8, "#6a3a2a", -1) + shd(1450, 866, 120) + man(1450, 860, 1.5, -1, sit=True, coat="#3a3a44", hair="#1a1418", style="bald", moust="#1a1418", wide=1.3, chain=True, arm=[(-20, 60), (-30, 80)], arm2=[(-10, 70), (-10, 90)])
    b += path("M190 380 q20 -26 40 0 M250 360 q20 -26 40 0", "none", "#3a2a22", 4, op(.0))
    return b


# ---------------------------------------------------------------- XV
def wedding():
    b = rect(0, 0, W, H, "#241812") + vgrad(0, 0, W, 660, "#3a2418", "#6a4624") + glow(800, 330, 700, "#ffc873", .3)
    # iconostasis
    for i in range(6):
        x = 200 + i * 220
        b += rect(x, 120, 190, 400, "#c79a4a", 4) + path(f"M{x+16} 500 L{x+16} 220 Q{x+95} 130 {x+174} 220 L{x+174} 500 Z", "#3a1c18") + ell(x + 95, 270, 34, 40, "#d8b080") + path(f"M{x+50} 500 C{x+50} 360 {x+140} 360 {x+140} 500 Z", "#8a2a2a") + circ(x + 95, 270, 52, "none", 'stroke="#ffd890" stroke-width="3"')
    b += rect(0, 100, W, 30, "#c79a4a") + vgrad(0, 660, W, 240, "#7a6a58", "#3a322a") + "".join(line(0, 700 + i * 50, W, 700 + i * 50, "#3a322a", 2, op(.5)) for i in range(5))
    b += rect(560, 640, 480, 12, "#8a1c24", e=op(.9)) + path("M580 650 L1020 650 L1120 900 L480 900 Z", "#9a1c28", e=op(.6))
    for cx in (130, 1470):
        b += g(rect(-4, -230, 8, 230, "#6a5a30") + ell(0, 0, 40, 8, "#6a5a30"), cx, 800, 1.0) + candle(cx, 570, 1.4) + candle(cx - 50, 600, 1.0) + candle(cx + 50, 600, 1.0)
    b += shd(700, 890, 110) + lavretsky(690, 890, 1.75, 1, coat="#1e2430", trousers="#17141c", arm=[(12, 72), (24, 108)], arm2=[(-4, 74), (6, 110)])
    b += shd(900, 890, 110) + varvara(900, 890, 1.75, 1, dress="#f4f0ea", hair="#5a3018", arm=[(10, 70), (26, 106)], arm2=[(-4, 70), (6, 108)], collar="#ffffff") + path("M870 420 Q840 640 760 880", "none", "#ffffff", 22, op(.4))
    b += shd(1110, 890, 100) + man(1110, 890, 1.75, -1, coat="#e0c068", trousers="#e0c068", hair="#8a8a86", style="long", beard=("#8a8a86", 80), wide=1.25, arm=[(-50, 20), (-76, -10)], arm2=[(-8, 70), (-6, 110)]) + path("M1010 540 q40 -30 80 0 l-10 14 l-60 0 Z", "#e8d070")
    for cx, cy in ((730, 282), (918, 322)):
        b += circ(cx, cy, 26, "none", 'stroke="#ffd04a" stroke-width="8"') + glow(cx, cy, 80, "#ffd890", .5)
    b += shd(380, 880, 80) + man(380, 880, 1.55, 1, coat="#3a3a44", hair="#1a1418", style="bald", moust="#1a1418", wide=1.35, chain=True, arm=[(12, 72), (24, 106)]) + shd(520, 890, 70) + woman(520, 890, 1.35, 1, dress="#4a2a4a", hair="#2a2a2a", style="bun", wide=1.1, arm=[(10, 60), (30, 90)])
    return b


def _calash(x, y, s=1.0, flip=1):
    b = rect(-180, -86, 360, 30, "#2a2218", 8) + path("M-180 -86 L-160 -190 L100 -190 L170 -86 Z", "#3a3e56") + path("M-176 -90 C-170 -130 -140 -150 -100 -150 L-100 -90 Z", "#17121a")
    b += carriage_wheel(-110, -52, 52, "#c8a448") + carriage_wheel(116, -52, 40, "#c8a448") + rect(160, -80, 80, 10, "#17121a") + rect(-20, -116, 190, 40, "#4a2e1c", 6)
    return g(b, x, y, s, flip)


def honeymoon_carriage():
    b = sky("day") + clouds(91, 4, 60, 240, "#ffffff", .7) + hill(500, "#9aa86a", 92, 20) + ryefield(500, 93) + path("M0 760 L1600 700 L1600 900 L0 900 Z", "#d8c8a0")
    b += tree(1450, 640, 440, seed=94) + horse(1190, 800, 1.1, 1, col="#6a3c24") + line(1200, 700, 1010, 760, "#17121a", 6)
    b += _calash(780, 840, 1.5, 1)
    b += lavretsky(640, 760, 1.35, 1, sit=True, coat="#44503f", tilt=-8, arm=[(20, 70), (40, 90)], arm2=[(10, 70), (24, 90)]) + varvara(800, 760, 1.3, 1, sit=True, dress="#c9a8b8", arm=[(50, 40), (74, -10)], arm2=[(20, 60), (50, 80)], tilt=-2)
    b += g(ell(0, 0, 16, 5, "#f0cc80") + rect(-12, -34, 24, 34, "#c8a448") + path("M12 -26 q14 4 0 18", "none", "#c8a448", 4), 880, 700, 1.2) if False else ""
    b += g(rect(-16, -34, 32, 34, "#d8b048", 4) + path("M16 -26 q14 4 0 18", "none", "#d8b048", 4) + rect(-20, -42, 40, 10, "#c89830"), 892, 640, 1.1)
    b += shd(780, 850, 220)
    return b


def lavriki_arrival():
    b = lawn_house(False, "day", 95) + rect(0, 0, W, H, "#8a8a80", e=op(.12))
    b += manor(800, 640, 1.7, False, "#b8ac90") if False else ""
    b += path("M780 640 L820 640 L1200 900 L400 900 Z", "#cdbb90", e=op(.0))
    b += _calash(300, 850, .85, -1) + horse(130, 840, .8, -1, col="#4a3022")
    b += shd(900, 880, 90) + varvara(900, 880, 1.7, -1, dress="#e8dcc8", hair="#5a3018", arm=[(-20, 70), (-34, 100)], arm2=[(-4, 72), (-6, 108)]) + path("M860 390 q40 -60 100 -16", "none", "#e8dcc8", 8, op(.0))
    b += shd(1040, 890, 100) + lavretsky(1040, 890, 1.75, -1, coat="#44503f", arm=[(-30, 70), (-60, 80)], arm2=[(-4, 72), (-6, 110)])
    b += shd(1230, 900, 70) + marfa(1230, 900, 1.6, 1, arm=[(30, 60), (60, 70)], arm2=[(-4, 64), (6, 100)]) if False else ""
    b += shd(520, 880, 70) + footman(520, 880, 1.5, 1, coat="#6a6a5a", arm=[(14, 70), (20, 110)]) + shd(640, 870, 60) + oldman(640, 870, 1.4, 1, coat="#6a5a48", arm=[(10, 70), (16, 100)]) + shd(740, 860, 60) + maid(740, 860, 1.3, 1, arm=[(10, 60), (16, 96)])
    b += shd(1360, 880, 100) + marfa(1360, 880, 1.7, -1, arm=[(-30, 60), (-60, 80)], arm2=[(4, 64), (6, 100)])
    return b


def honeymoon_lavriki():
    b = study(False, 96) + rect(0, 0, W, H, "#2a1810", e=op(.18)) + glow(840, 520, 560, "#ffc873", .25)
    b += rect(1140, 120, 260, 320, "#c06a40", e=op(.28)) + shd(840, 840, 400)
    b += shd(380, 900, 100) + glafira(380, 900, 1.9, 1, arm=[(70, 60), (140, 40)], arm2=[(10, 70), (-4, 106)])
    # keys flying onto the table
    b += g(circ(0, 0, 22, "none", 'stroke="#b58a42" stroke-width="6"') + "".join(path(f"M{dx} 16 L{dx+6} 70 l16 0 l0 -10 l10 0", "none", "#b58a42", 6) for dx in (-14, 4, 22)), 650, 560, 1.2, 1, op(1))
    b += shd(1060, 900, 100) + lavretsky(1060, 900, 1.8, -1, coat="#44503f", tilt=-4, arm=[(-20, 72), (-40, 100)], arm2=[(-4, 72), (-6, 112)])
    b += shd(1370, 890, 100) + varvara(1370, 890, 1.7, -1, dress="#7a2a4a", arm=[(-12, 70), (-16, 106)], arm2=[(-4, 70), (6, 108)])
    return b


def petersburg_salon():
    b = wallpaper("#d4c4a0", "#c4b490", 660, "#6a4a30", "#2a1a10") + chandelier(800, 60, 1.6) + frame(120, 130, 220, 180, "#6a5a70") + frame(1280, 140, 220, 170, "#5a6a58")
    b += glow(800, 450, 800, "#ffe0a0", .3)
    # musicians at the piano
    b += g(piano(0, 0, 1.0), 1380, 730, 1.0) + shd(1180, 740, 70) + woman(1180, 740, 1.0, 1, dress="#5a7a9a", hair="#2a1a14", style="bun", sit=True, arm=[(40, 40), (80, 56)])
    # dancing couples
    for dx, c1, c2 in ((300, "#3a6a8a", "#24304a"), (520, "#6a8a4a", "#3a2a3a")):
        b += shd(dx, 740, 90) + woman(dx, 740, .95, 1, dress=c1, hair="#7a5a38", style="bun", arm=[(20, 50), (50, 40)]) + man(dx + 70, 740, .95, -1, coat=c2, trousers="#2a2a30", hair="#4a3a2a", wide=.85, arm=[(-30, 50), (-50, 36)])
    b += shd(640, 800, 80) + man(640, 800, 1.2, 1, coat="#2a2a30", hair="#c8a460", wide=.8, arm=[(20, 60), (40, 70)])
    # Varvara among the guests
    for gx, hc in ((540, "#24304a"), (1040, "#3a3a44"), (1160, "#2a3a4a")):
        pass
    b += shd(1040, 900, 90) + man(1040, 900, 1.65, -1, coat="#24304a", hair="#7a5a38", wide=.85, arm=[(-30, 60), (-52, 66)]) + shd(1210, 880, 80) + man(1210, 880, 1.55, -1, coat="#3a2a3a", hair="#2a1a14", wide=.85, moust="#2a1a14", arm=[(-10, 70), (-14, 100)])
    b += shd(430, 890, 80) + man(430, 890, 1.6, 1, coat="#3a3a50", hair="#c8a460", wide=.85, arm=[(20, 60), (50, 56)])
    b += shd(780, 882, 120) + varvara(780, 880, 1.95, 1, dress="#7a2a4a", arm=[(40, 60), (90, 54)], arm2=[(10, 70), (30, 108)], tilt=-3)
    b += path("M690 420 q30 -50 90 -30", "none", "#f4e6a0", 3, op(".0"))
    return b


def petersburg_study():
    b = wallpaper("#52483a", "#46402e", 640, "#2c2018", "#100a08") + glow(840, 520, 600, "#ffc873", .38)
    b += rect(60, 110, 330, 530, "#2e1e12") + "".join(rect(80 + (i % 4) * 76, 130 + (i // 4) * 98, 60, 82, ["#6a2a2a", "#2a4a5a", "#8a6a2a", "#3a3a5a", "#5a3a2a"][(i * 3) % 5]) for i in range(16))
    # a door ajar on the right, bright slit with dancers beyond
    b += rect(1230, 100, 260, 540, "#ffe6b0") + rect(1230, 100, 260, 540, "#ffc873", e=op(.5)) + "".join(ell(1280 + i * 70, 560, 14, 40, "#3a2430", op(.55)) + circ(1280 + i * 70, 500, 14, "#3a2430", op(.55)) for i in range(3))
    b += rect(1370, 100, 120, 540, "#4a3a2c") + rect(1220, 90, 20, 560, "#2e2018") + rect(1490, 90, 20, 560, "#2e2018")
    b += g(rect(-300, -24, 600, 26, "#4a2e1c") + rect(-280, 2, 24, 190, "#3a2418") + rect(256, 2, 24, 190, "#3a2418"), 840, 700, 1.0)
    b += books(520, 676, 4) + g(rect(-50, -40, 100, 40, "#7a2a2a", 4) + rect(-44, -32, 88, 24, "#e8dcc0"), 760, 676, 1.2) + paper_sheet(900, 672, 140, 16, -3) + lamp(1050, 676, 1.0, "#3a8a5a")
    b += chair(520, 880, 2.3, "#4a2e1c") + shd(580, 886, 200) + lavretsky(580, 880, 2.0, 1, sit=True, coat="#44503f", tilt=14, arm=[(90, 100), (150, 140)], arm2=[(70, 110), (120, 150)])
    b += glow(1240, 400, 260, "#ffe6b0", .2)
    return b


def paris_street():
    b = vgrad(0, 0, W, 600, "#a8b0b8", "#e0e0d8") + clouds(101, 4, 40, 200, "#ffffff", .5)
    # tall cream houses with mansard roofs
    for i, (x, w, hh, c) in enumerate(((0, 330, 680, "#d8ccb0"), (330, 300, 600, "#cfc4a8"), (630, 340, 640, "#dcd0b4"), (970, 300, 590, "#d0c4a8"), (1270, 340, 700, "#d8ccb0"))):
        b += rect(x, 640 - hh, w, hh, c) + path(f"M{x-10} {640-hh} L{x+30} {640-hh-70} L{x+w-30} {640-hh-70} L{x+w+10} {640-hh} Z", "#5a6068")
        for fy in range(640 - hh + 30, 590, 120):
            for fx in range(x + 30, x + w - 50, 100):
                b += rect(fx, fy, 56, 92, "#4a5260") + rect(fx - 6, fy + 70, 68, 8, "#2a2a30") + line(fx + 28, fy, fx + 28, fy + 92, c, 3) + rect(fx - 12, fy + 4, 12, 84, "#6a7a68") + rect(fx + 56, fy + 4, 12, 84, "#6a7a68")
        b += rect(x, 560, w, 80, "#bfb298") + "".join(rect(x + 40 + k * 120, 576, 60, 64, "#7a5a3a") for k in range(max(1, w // 120)))
    b += vgrad(0, 640, W, 260, "#9a9890", "#6a6860") + "".join(path(f"M{x} 660 q40 -8 80 0", "none", "#7a786e", 3, op(.7)) for x in range(10, W, 120)) + "".join(path(f"M{x} 740 q50 -10 100 0", "none", "#7a786e", 3, op(.6)) for x in range(60, W, 160))
    b += rect(0, 636, W, 14, "#b8b4aa") + g(rect(-4, -240, 8, 240, "#17121a") + circ(0, -250, 22, "#f0e8c0", 'stroke="#17121a" stroke-width="5"') + line(0, -220, 30, -200, "#17121a", 4), 1180, 700, 1.0)
    b += g(_calash(0, 0, 1.0, -1), 1040, 690, .5) + horse(1180, 690, .5, -1, col="#3a2a22") if False else ""
    b += shd(1120, 740, 40) + horse(1360, 700, .5, -1, col="#3a2a22") + g(tarantass(0, 0, 1.0, -1), 1130, 704, .4)
    b += shd(620, 890, 110) + varvara(620, 890, 1.9, 1, dress="#7a2a4a", hair="#5a3018", arm=[(50, 40), (74, -20)], arm2=[(10, 70), (30, 108)], tilt=-3)
    b += ell(740, 420, 130, 40, "#b8a888") + path("M610 420 C610 330 870 330 870 420 Z", "#b8a888") + line(740, 380, 700, 570, "#3a2a1c", 5) + "".join(line(740, 340, 740 + 130 * math.cos(a), 420 - 0, "#8a7a5a", 2, op(.5)) for a in (0.4, 1.2, 1.9, 2.7))
    b += shd(360, 910, 90) + lavretsky(360, 910, 1.8, 1, coat="#2a2a34", trousers="#24242c", arm=[(20, 70), (40, 100)], arm2=[(-4, 70), (-6, 112)]) + hat(360, 910, 1.8, 1, 1.0, 1.04)
    return b


def _mirror(x, y, w, h):
    return rect(x - 14, y - 14, w + 28, h + 28, GOLD, 8) + vgrad(x, y, w, h, "#bfc8c8", "#7a8a94") + path(f"M{x} {y+h} L{x+w*.4:.0f} {y} L{x+w*.55:.0f} {y} L{x+w*.1:.0f} {y+h} Z", "#ffffff", e=op(.2))


def paris_salon():
    b = wallpaper("#e0d4b0", "#d4c4a0", 640, "#8a6a40", "#3a2a18") + chandelier(800, 70, 1.7) + _mirror(130, 100, 260, 420) + _mirror(1210, 100, 260, 420)
    b += glow(800, 480, 820, "#ffe6a0", .3) + ell(800, 830, 780, 80, "#6a4a28", op(.25))
    # background dancing pairs and guests
    for dx, c1, c2 in ((520, "#3a6a8a", "#24304a"), (1090, "#6a8a4a", "#2a2a30")):
        b += shd(dx, 740, 80) + woman(dx, 740, .9, 1, dress=c1, hair="#7a5a38", style="bun", arm=[(20, 50), (50, 40)]) + man(dx + 66, 740, .9, -1, coat=c2, trousers="#2a2a30", hair="#2a1a14", wide=.85, arm=[(-30, 50), (-50, 36)])
    for gx in (300, 1330):
        b += shd(gx, 720, 70) + man(gx, 720, 1.0, 1 if gx < 800 else -1, coat="#2a2a30", hair="#2a1a14", moust="#2a1a14", wide=.85, arm=[(14, 60), (30, 80)])
    # the waltz of Varvara Pavlovna
    b += shd(780, 900, 150) + varvara(760, 900, 2.0, 1, dress="#7a2a4a", arm=[(60, 40), (126, 30)], arm2=[(4, 80), (34, 70)], tilt=-6)
    b += shd(900, 900, 90) + man(900, 900, 2.0, -1, coat="#2a2a3a", trousers="#2a2a30", hair="#2a1a14", moust="#2a1a14", wide=.85, arm=[(-60, 50), (-106, 38)], arm2=[(-10, 70), (-30, 80)], tilt=5) + "".join(path(f"M{x} {y} q30 -14 70 0", "none", "#ffe6a0", 3, op(.3)) for x, y in ((560, 700), (620, 780)))
    # M. Jules in the corner, scribbling
    b += g(table(0, 0, 150, 120, "#6a4a30"), 1470, 800, 1.0) + paper_sheet(1470, 786, 80, 10, -4)
    b += shd(1370, 880, 70) + man(1370, 880, 1.3, 1, coat="#4a4640", hair="#3a2a1a", style="short", wide=.7, tall=.9, moust="#3a2a1a", arm=[(34, 50), (80, 56)], arm2=[(10, 66), (60, 66)])
    return b


def paris_reading():
    b = wallroom("#8a7a5a", "#7a6a4a", lit=True, night=True, seed=104, rugcol="#4a2a3a", curtain="#5a2a3a", wx=1160)
    b += rect(1160, 120, 300, 330, "#0e1230", e=op(.0)) + "".join(rect(1190 + i * 40, 300 + (i % 3) * 18, 28, 150, "#2a2c40") for i in range(7)) + "".join(circ(1210 + i * 70, 340 + (i % 2) * 40, 5, "#ffc873") for i in range(4)) + "".join(path(f"M{1160 + i * 60} 450 l30 -80 l30 80 Z", "#2a2c40") for i in range(5))
    b += g(table(0, 0, 440, 170, "#5a4a3a"), 560, 690, 1.0) + lamp(700, 686, 1.0, "#d89a40")
    b += g(rect(-100, -12, 200, 12, "#e8e4d4") + line(-90, -6, 90, -6, "#9a9a8a", 2), 480, 690, 1.0) + rect(560, 666, 80, 24, "#3a4a6a", 3) + rect(564, 656, 72, 12, "#e8dcc0")
    b += chair(380, 860, 2.0, "#4a2e1c") + shd(430, 866, 160) + lavretsky(400, 860, 1.7, 1, sit=True, coat="#44503f", tilt=8, arm=[(60, 90), (120, 124)], arm2=[(40, 100), (96, 130)])
    b += shd(1290, 900, 100) + varvara(1290, 900, 1.9, -1, dress="#7a2a4a", arm=[(-24, 70), (-30, 108)], arm2=[(-4, 70), (6, 108)]) + path("M1210 470 Q1180 700 1200 880 L1380 880 Q1400 700 1370 470 Z", "#3a2a3a", e=op(.85)) + ell(1290, 372, 46, 14, "#5a2a3a") + path("M1252 372 C1252 330 1330 330 1332 372 Z", "#5a2a3a")
    return b


# ---------------------------------------------------------------- XVI
def _paris_room(seed=110):
    b = wallpaper("#d4c8a4", "#c4b894", 640, "#6a4a38", "#2a1a14")
    b += window(1130, 100, 280, 360, ("#c0ccd8", "#e8ece8"), rain=False, seed=seed, curtain="#8a3a4a", garden=False) + "".join(rect(1150 + i * 50, 300 + (i % 3) * 20, 34, 150, "#9a9aa0") for i in range(5))
    b += frame(180, 120, 200, 160, "#6a5a70") + _mirror(470, 130, 150, 260)
    b += rug(760, 840, 620, "#7a3a44")
    b += g(piano(0, 0, .9), 1500, 700, 1.0) if False else ""
    return b


def note_on_floor():
    b = _paris_room(111)
    b += g(piano(0, 0, 1.0), 260, 720, 1.0) if False else ""
    # a pianino and the scattered shawl
    b += g(rect(0, -230, 260, 230, "#3a2018", 8) + rect(-10, -240, 280, 20, "#4a2a20", 4) + rect(-8, -140, 276, 16, "#f4efe2") + "".join(rect(i * 14, -140, 7, 9, INK) for i in range(1, 19)) + rect(30, -210, 200, 60, "#4a2a20", 4) + rect(16, -126, 16, 126, "#3a2018") + rect(230, -126, 16, 126, "#3a2018"), 220, 750, 1.0)
    b += path("M240 760 C300 740 380 790 460 770 C520 790 560 760 600 780 C560 830 500 840 440 826 C360 840 300 830 240 760 Z", "#c0585a") + path("M300 790 q60 20 120 4 M360 780 q40 20 80 10", "none", "#8a2a3a", 5)
    # the floor swims: bent boards
    b += "".join(path(f"M{x} 660 q40 120 {(x-800)*.4:.0f} 240", "none", "#00000040", 3) for x in range(0, W, 100))
    b += shd(900, 890, 120) + lavretsky(880, 880, 2.0, 1, coat="#44503f", tilt=10, arm=[(18, 72), (50, 110)], arm2=[(-8, 76), (6, 116)])
    b += g(rect(-14, -10, 28, 20, "#f1ead6", 2) + line(-8, -2, 8, -2, "#8a7a5a", 2), 1010, 880, 1.1) + circ(1010, 884, 40, "#fff", op(.0))
    b += path("M1040 910 l24 -4 l-6 14 Z", "#f1ead6")
    return b


def note_closeup():
    b = rect(0, 0, W, H, "#1a1218") + "".join(path(f"M800 450 m{r} 0 a{r} {r*.7:.0f} 0 1 1 -{r*1.4:.0f} {r*.5:.0f}", "none", "#5a4a5a", 3, op(.35)) for r in range(120, 900, 90))
    b += glow(800, 480, 600, "#c8c0e0", .22)
    # the face, pale, bent
    sc = 3.2
    b += g(head(0, 0, "#4a3020", "short", tilt=12), 880, 400, sc, 1)
    b += ell(850, 380, 150, 190, "#f4eee8", op(.22)) + path("M900 300 q60 -20 100 10", "none", "#17121a", 6, op(.0))
    # the paper held in two big hands
    b += g(rect(-190, -130, 380, 260, "#f1ead6", 4) + "".join(path(f"M-160 {-96 + i * 24} q{30 + (i % 3) * 20} -10 {70 + (i * 37) % 120} 4 t{60 + (i * 11) % 60} -2", "none", "#4a3a5a", 4) for i in range(8)) + path("M-160 -100 q12 -10 24 0", "none", "#8a2a3a", 4), 800, 700, 1.4, 1, 'transform="rotate(-4)"') if False else ""
    b += f'<g transform="translate(800 700) rotate(-5)">' + rect(-250, -150, 500, 300, "#f1ead6", 4) + "".join(path(f"M-210 {-100 + i * 36} q{40 + (i % 3) * 20} -12 {110 + (i * 53) % 160} 4 t{70 + (i * 17) % 60} -2", "none", "#3a2a4a", 5) for i in range(7)) + "</g>"
    b += ell(500, 780, 70, 50, SKIN, "transform='rotate(-30 500 780)'") + ell(1110, 740, 70, 50, SKIN, "transform='rotate(20 1110 740)'")
    b += "".join(path(f"M{500 + i * 14} {770 + i * 6} l50 -40 l12 14 l-50 50 Z", SKIN) for i in range(0)) + path("M450 840 L300 900 L480 900 Z", "#44503f") + path("M1170 800 L1330 900 L1130 900 Z", "#44503f")
    b += path("M520 740 l40 -30 M530 770 l40 -34 M540 800 l44 -24", "none", SKIN2, 18) + path("M1070 700 l-40 -24 M1080 730 l-44 -24 M1086 760 l-40 -20", "none", SKIN2, 18)
    return b


def ernest_note_shock():
    b = _paris_room(112)
    b += path("M1100 190 L1280 190 L1280 650 L1100 650 Z", "#5a3a2c", e=op(.0))
    # door on the right
    b += rect(1330, 110, 200, 540, "#6a4a38") + rect(1344, 126, 172, 244, "#7a5a44") + rect(1344, 390, 172, 240, "#7a5a44") + circ(1352, 400, 8, GOLD)
    b += g(rect(-40, -200, 80, 200, "#3a2018") + rect(-50, -210, 100, 14, "#4a2a20"), 140, 700, 1.0) if False else ""
    b += shd(500, 900, 130) + lavretsky(480, 900, 2.2, 1, coat="#44503f", tilt=16, arm=[(24, 80), (72, 128)], arm2=[(0, 80), (30, 138)])
    b += g(rect(-16, -12, 32, 24, "#f1ead6", 2) + line(-10, -4, 10, -4, "#8a7a5a", 2), 600, 686, 1.5) if False else ""
    b += g(rect(-16, -12, 32, 24, "#f1ead6", 2) + line(-10, -4, 10, -4, "#8a7a5a", 2), 566, 723, 1.2) if False else ""
    b += shd(1090, 900, 110) + varvara(1090, 900, 1.9, -1, dress="#7a2a4a", arm=[(-24, 70), (-50, 90)], arm2=[(-10, 70), (-30, 108)], tilt=-4)
    b += ell(1090, 428, 54, 16, "#5a2a3a") + path("M1048 426 C1048 376 1136 376 1136 426 Z", "#5a2a3a") + path("M1000 540 C960 600 1000 700 1030 760", "none", "#b03a4a", 40, op(.7))
    b += "".join(line(1250 + i * 12, 450 + i * 40, 1300 + i * 12, 450 + i * 40, "#17121a", 4, op(.2)) for i in range(5))
    b += g(rect(-14, -10, 28, 20, "#f1ead6", 2) + line(-8, -2, 8, -2, "#8a7a5a", 2), 624, 612, 1.4) if False else ""
    return b


def wandering_night():
    b = starsky(121, 90, 640, "#0a0e2a", "#2a2c58") + moon(1220, 160, 56) + clouds(122, 3, 80, 300, "#8a8ab0", .22)
    b += hill(560, "#14182a", 123, 20) + rect(0, 560, W, 340, "#10141c")
    # the glow of Paris on the horizon
    b += glow(200, 580, 380, "#ffc873", .5) + "".join(rect(60 + i * 36, 540 - (i * 29) % 50, 28, 40 + (i * 29) % 50, "#0a0a14") for i in range(10)) + "".join(rect(70 + i * 72, 560 - (i * 29) % 40, 5, 6, "#ffc873") for i in range(5))
    b += path("M600 580 L700 580 L1500 900 L-100 900 Z", "#2a2e3a") + path("M650 580 L660 580 L860 900 L440 900 Z", "#3a3e4a", e=op(.5))
    # poplars along the road
    for x, h in ((520, 360), (330, 460), (1010, 330), (1330, 470), (1450, 560)):
        b += path(f"M{x-12} 640 L{x} {640-h} L{x+12} 640 Z", "#0c1020") + ell(x, 640 - h * .6, 30 + h * .05, h * .4, "#0c1220")
    b += rect(1180, 640, 120, 90, "#2a2a38") + path("M1160 640 L1240 590 L1320 640 Z", "#1a1a26") + rect(1210, 664, 26, 30, "#ffc873") + glow(1223, 680, 90, "#ffc873", .5)
    b += shd(820, 880, 100) + lavretsky(820, 880, 1.95, -1, coat="#2a3430", trousers="#14181c", tilt=-8, arm=[(-10, 76), (-34, 100)], arm2=[(-6, 76), (-26, 104)])
    b += "".join(circ(x, y, 3, "#f4efe0", op(.5)) for x, y in ((100, 800), (300, 840), (1400, 820)))
    return b


def letter_to_wife():
    b = wallpaper("#40382e", "#363028", 640, "#2a1c14", "#100a08") + window_night(1120, 140, 220, 280, 131, "#2a2a3a")
    b += glow(840, 560, 540, "#ffc873", .45) + rug(800, 860, 600, "#2e2024")
    b += g(rect(-260, -22, 520, 22, "#5a3a24") + rect(-240, 0, 20, 190, "#4a2e1c") + rect(220, 0, 20, 190, "#4a2e1c"), 840, 680, 1.0)
    b += paper_sheet(780, 668, 170, 18, -4) + candle(960, 660, 1.5) + g(rect(-6, -34, 12, 34, "#3a2a22") + path("M0 -40 q20 -30 40 -60", "none", "#e8dcc0", 5), 700, 660, 1.0)
    b += chair(560, 880, 2.3, "#4a2e1c") + shd(620, 886, 200) + lavretsky(600, 880, 2.0, 1, sit=True, coat="#2e3a2e", tilt=14, arm=[(80, 100), (150, 134)], arm2=[(60, 110), (116, 138)])
    b += g(ell(0, -300, 36, 44, "#000") + path("M-70 0 C-80 -100 -60 -250 0 -260 C60 -250 80 -100 70 0 Z", "#000"), 360, 520, 1.6, 1, op(.35))
    return b


def italian_town():
    b = vgrad(0, 0, W, 520, "#4a8ad0", "#bfe0f0") + clouds(141, 3, 60, 180, "#ffffff", .6) + hill(470, "#8a9a68", 142, 24)
    # the town on the hill: terracotta roofs, a campanile
    for i in range(18):
        r = R(143 + i)
        x, w, hh = 120 + i * 82 + r.uniform(-10, 10), r.uniform(70, 110), r.uniform(70, 140)
        c = r.choice(["#e8d4a8", "#e0c490", "#f0e0c0", "#d8b888"])
        b += rect(x, 560 - hh - (i % 4) * 14, w, hh + (i % 4) * 14, c) + path(f"M{x-6} {560-hh-(i%4)*14} L{x+w/2} {560-hh-(i%4)*14-34} L{x+w+6} {560-hh-(i%4)*14} Z", "#b8603c") + rect(x + w * .3, 560 - hh * .6 - (i % 4) * 14, 16, 26, "#3a4a5a")
    b += rect(1180, 240, 70, 320, "#e8d4a8") + rect(1170, 230, 90, 24, "#d8b888") + path("M1170 230 L1215 150 L1260 230 Z", "#b8603c") + rect(1200, 260, 30, 40, "#3a4a5a")
    for x, h in ((70, 380), (1460, 440), (1380, 340)):
        b += path(f"M{x-22} 600 Q{x} {600-h} {x+22} 600 Z", "#2a4a2e")
    b += rect(0, 560, W, 340, "#d8c490") + vgrad(0, 640, W, 260, "#d0b880", "#a89460") + "".join(rect(x, 600, 70, 3, "#a89460", 0, op(.5)) for x in range(0, W, 140))
    b += g(rect(-200, -10, 400, 10, "#b8603c") + path("M-210 0 Q0 -140 210 0 Z", "#c8a050") + path("M-210 0 Q-100 -90 0 0 Q100 -90 210 0 Z", "#e8d8a0", e=op(.0)) + line(0, 0, 0, 400, "#4a3a2a", 8), 960, 340, 1.4) if False else ""
    b += g(table(0, 0, 250, 110, "#f0e8d4"), 940, 730, 1.0) + g(cup(0, 0, 1.0), 900, 722, 1.0) + g(rect(-8, -50, 16, 50, "#3a5a3a", 4) + rect(-5, -64, 10, 16, "#3a5a3a"), 1000, 726, 1.0)
    b += chair(640, 860, 2.0, "#6a4a30") + shd(690, 866, 180)
    b += lavretsky(660, 860, 1.85, 1, sit=True, coat="#4a5a42", beard=("#4a3020", 56), tilt=6, arm=[(30, 90), (70, 60)], arm2=[(20, 90), (70, 80)])
    b += g(rect(-60, -80, 120, 160, "#e8e4d8", 2) + "".join(line(-48, -62 + i * 20, 48, -62 + i * 20, "#6a6a62", 2) for i in range(8)) + line(0, -80, 0, 80, "#b8b4a8", 2), 800, 650, .9) if False else ""
    b += g(rect(-50, -66, 100, 130, "#e8e4d8", 2) + "".join(line(-40, -52 + i * 17, 40, -52 + i * 17, "#6a6a62", 2) for i in range(7)) + rect(-40, -58, 80, 18, "#9a9a92"), 790, 600, 1.0)
    b += path("M1060 620 C1080 560 1100 540 1140 560", "none", "#d8d4c8", 0)
    return b


def return_o():
    b = sky("dusk") + clouds(151, 4, 90, 260, "#fff0d0", .5) + hill(520, "#6a7a5a", 152, 20) + ryefield(540, 153, col=("#c8a840", "#8a6a28"))
    b += path("M700 540 L760 540 L1300 900 L100 900 Z", "#c8b48a", e=op(.85)) + glow(280, 480, 420, "#ffd890", .5)
    # a village church on the horizon
    b += rect(1260, 380, 50, 160, "#e8dcc0") + path("M1252 380 L1285 300 L1318 380 Z", "#3a4a3a") + circ(1285, 290, 7, GOLD) + rect(1210, 440, 60, 100, "#e8dcc0") + path("M1204 440 L1240 400 L1276 440 Z", "#3a4a3a")
    b += tree(1100, 600, 300, seed=154) + tree(1500, 640, 380, seed=155)
    # road dust
    b += "".join(ell(300 + i * 60, 800 + (i % 2) * 16, 80, 16, "#d8c8a0", op(.25)) for i in range(5))
    b += horse(1280, 820, 1.2, 1, col="#3a2a22") + horse(1130, 830, 1.3, 1, col="#6a3c24") + line(900, 720, 1100, 740, "#17121a", 6)
    b += tarantass(660, 850, 1.5, 1) + footman(900, 700, 1.0, 1, coat="#3a3a48") if False else ""
    b += tarantass(660, 850, 1.5, 1) + lavretsky(660, 790, 1.3, 1, sit=True, coat="#44503f", hair="#6a5a50", beard=("#5a4a3a", 40), tilt=-4, arm=[(30, 80), (60, 70)], arm2=[(10, 80), (40, 90)])
    b += rect(520, 720, 340, 70, "#2a2218", op(.0)) + footman(930, 700, 1.1, 1, coat="#5a4a3a", sit=True, arm=[(30, 60), (80, 40)]) if False else ""
    return b


PICS = {
    "03_emblems_book": emblems_book, "03_childhood_room": childhood_room, "03_spartan_boy": spartan_boy, "03_ivan_petrovich_fallen": ivan_petrovich_fallen,
    "03_blind_father": blind_father, "03_balcony_death": balcony_death, "03_moscow_lodging": moscow_lodging, "03_student_lavretsky": student_lavretsky,
    "03_theatre_box": theatre_box, "03_theatre_eyes": theatre_eyes, "03_mikhalevich_praise": mikhalevich_praise, "03_korobyin_house": korobyin_house,
    "03_general_ball": general_ball, "03_varvara_institute": varvara_institute, "03_korobyin_drawing_room": korobyin_drawing_room, "03_wedding": wedding,
    "03_honeymoon_carriage": honeymoon_carriage, "03_lavriki_arrival": lavriki_arrival, "03_honeymoon_lavriki": honeymoon_lavriki, "03_petersburg_salon": petersburg_salon,
    "03_petersburg_study": petersburg_study, "03_paris_street": paris_street, "03_paris_salon": paris_salon, "03_paris_reading": paris_reading,
    "03_note_on_floor": note_on_floor, "03_note_closeup": note_closeup, "03_ernest_note_shock": ernest_note_shock, "03_wandering_night": wandering_night,
    "03_letter_to_wife": letter_to_wife, "03_italian_town": italian_town, "03_return_o": return_o,
}

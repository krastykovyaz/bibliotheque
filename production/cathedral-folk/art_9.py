#!/usr/bin/env python3
"""Cathedral Folk, block 9 (III.4-III.13): the illustrations."""
from leskov_common import *

try:
    import art_9h as H
except ImportError:
    H = None


# ---------------------------------------------------------------- helpers
def b9_hand(x, y, s, flip, dx, dy, tall=1.0):
    """Absolute position of a hand drawn with arm [(.,.),(dx,dy)] on a man of scale s (shoulder at -262*tall)."""
    return x + flip * dx * s, y + (-262 * tall + dy) * s


def b9_mug(x, y, s=1.0, col="#d8c898"):
    return g(path("M-16 -34 L16 -34 L13 0 L-13 0 Z", col) + ell(0, -34, 16, 5, "#f4ecc8") + path("M16 -26 q14 4 0 18", "none", col, 5), x, y, s)


def b9_jug(x, y, s=1.0, col="#7a5030"):
    return g(path("M-26 0 C-34 -40 -28 -80 -12 -96 L12 -96 C28 -80 34 -40 26 0 Z", col) + rect(-14, -108, 28, 14, col) + path("M24 -80 q34 6 6 50", "none", col, 7), x, y, s)


def b9_bottle(x, y, s=1.0, col="#2e5a3a"):
    return g(path("M-14 0 L-14 -70 C-14 -90 -6 -92 -6 -112 L-6 -128 L6 -128 L6 -112 C6 -92 14 -90 14 -70 L14 0 Z", col) + rect(-8, -138, 16, 12, "#8a2a2a"), x, y, s)


def b9_pipe(x, y, s=1.0, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + line(0, 0, 150, 0, "#3a2418", 7) + path("M146 -4 L176 -4 L180 -34 L156 -40 Z", "#5a3418") + ell(168, -38, 14, 5, "#2a1a10") + "</g>"


def b9_door(x, y, w, h, col="#5a3c28"):
    return rect(x - 10, y - 10, w + 20, h + 10, "#2a1a14") + rect(x, y, w, h, col) + rect(x + 12, y + 14, w - 24, h * .38, "#00000028") + rect(x + 12, y + h * .5, w - 24, h * .42, "#00000028") + circ(x + w - 18, y + h * .55, 7, GOLD)


def b9_sheet(x, y, w, h, rot=0, col="#f1ead6"):
    return paper_sheet(x, y, w, h, rot, col)


def b9_smoke(x, y, n=5, o=.5):
    return "".join(path(f"M{x+i*3} {y-i*26} q{14 if i%2 else -14} -14 0 -26", "none", "#e8e4dc", 6 - i * .6, op(f"{o-i*.07:.2f}")) for i in range(n))


def b9_lit_overlay(o=.12):
    return rect(0, 0, 1600, 900, "#ffb050", e=op(o))


def b9_night_tint(o=.35):
    return rect(0, 0, 1600, 900, "#0c1444", e=op(o))


def b9_hall():
    b = wallroom("#9a8e70", "#8a7e60", lit=True, night=True, seed=3, rugcol="#5a2a3c", wx=1160)
    b += glow(800, 120, 700, "#ffc873", .35)
    return b


def b9_postmistress(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s * .98, flip, **{**dict(dress="#6a7a9a", hair="#a89888", style="bun", wide=1.3), **k})


def b9_daughter(x, y, s=1.0, flip=1, dress="#d89aa8", hair="#6a3a22", **k):
    return woman(x, y, s * .9, flip, **{**dict(dress=dress, hair=hair, style="bun", wide=.9), **k})


def b9_bizyukin(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * 1.04, flip, **{**dict(coat="#46505a", hair="#2a1e14", style="short", moust="#2a1e14", wide=1.0, tall=1.06), **k})


def b9_lantern(x, y, s=1.0):
    return glow(x, y - 40 * s, 200 * s, "#ffc873", .6) + g(rect(-14, -50, 28, 50, "#ffd070", 4, 'stroke="#3a2a1c" stroke-width="4"') + rect(-18, -58, 36, 8, "#3a2a1c") + path("M-8 -58 Q0 -86 8 -58", "none", "#3a2a1c", 4), x, y, s)


# ---------------------------------------------------------------- 901
def hall_argument():
    b = b9_hall()
    b += g(table(0, 0, 520, 150, "#efe8d6"), 1300, 640, 1.0)
    b += plate(1200, 636, "#b8602c", .8) + plate(1360, 640, "#c89048", .8) + b9_bottle(1290, 628, .8) + b9_bottle(1330, 626, .7, "#6a3a1a")
    b += zakhary(300, 790, 1.0)
    b += tuberozov(480, 800, 1.0)
    b += tuganov(760, 810, 1.0, -1, arm=[(10, 64), (-6, 60)])
    b += varnava(1040, 810, 1.0, -1, arm=[(34, -20), (56, -90)], arm2=[(26, 20), (70, -10)])
    b += akhilla(1500, 840, 1.0, -1, arm=[(24, 70), (40, 112)])
    b += termosesov(1190, 810, 1.0, -1, arm=[(40, 46), (84, 26)])
    return b


# ---------------------------------------------------------------- 902
def six_horses():
    b = sky("dusk") + glow(1200, 520, 600, "#ffb860", .35) + hill(520, "#5a6a58", 5, 20) + grass(560, ("#6a7a48", "#3a4a2a"), 6, 50)
    b += path("M0 700 L1600 640 L1600 900 L0 900 Z", "#bba982", e=op(.8))
    b += tree(80, 640, 440, seed=3, leaf=("#2e4a2a", "#3a5a30", "#264022"))
    b += house(250, 650, 1.1, "#d9cdb0", "#3f4a5a", True)
    b += rect(60, 650, 380, 24, "#b0a488") + rect(150, 640, 200, 16, "#a09478")
    b += tarantass(840, 810, 1.1)
    for row in (0, 1):
        for i in range(3):
            b += horse(1060 + i * 215 + row * 40, 740 + row * 52, .62, 1, ["#6a3c24", "#2a2420", "#8a5a34"][(i + row) % 3])
    for i, x in enumerate((1180, 1395, 1610)):
        b += circ(x - 130, 598, 4, GOLD)
    b += tuberozov(360, 700, .96, 1, arm=[(30, 60), (46, 108)])
    b += tuganov(620, 830, 1.0, 1, arm=[(26, 60), (48, 54)])
    b += varnava(500, 880, 1.0, 1, arm=[(34, 26), (92, 10)])
    b += akhilla(220, 780, .9, 1)
    return b


# ---------------------------------------------------------------- 903
def supper_toast():
    b = b9_hall()
    b += pugovkin(240, 800, 1.0, 1)
    b += daryanov(1450, 800, 1.0, -1)
    b += zakhary(520, 800, 1.0, 1)
    b += akhilla(1060, 840, 1.0, -1, arm=[(34, 20), (72, -20)])
    b += termosesov(720, 810, 1.0, 1, arm=[(34, 20), (70, -28)])
    b += g(table(0, 0, 1200, 170, "#efe8d6"), 800, 690, 1.0)
    for x in (360, 520, 680, 940, 1100, 1240):
        b += plate(x, 730, "#b8602c", .8)
    b += b9_bottle(800, 730, 1.0) + b9_bottle(880, 726, .9, "#6a3a1a") + b9_bottle(560, 730, .9) + samovar(1330, 726, .7)
    b += b9_mug(745, 560, 1.0, "#e8e0c0") + b9_mug(1010, 556, 1.0, "#e8e0c0")
    return b


# ---------------------------------------------------------------- arbor
def b9_arbor_bg(night=True):
    b = starsky(7, 70, 560, "#0a0e2a", "#2a2c58") + moon(1320, 140, 44, .9)
    b += hill(470, "#14202a", 3, 20) + vgrad(0, 540, W, 360, "#1e3020", "#0c1810") + tufts(8, 580, 900, 40, "#3a5a38")
    b += tree(120, 640, 520, seed=2, leaf=("#162a1e", "#1e3424", "#102014")) + tree(1500, 650, 540, seed=4, leaf=("#162a1e", "#1e3424", "#102014"))
    for x in (230, 1370):
        b += rect(x, 150, 26, 520, "#4a3220")
    b += path("M170 170 L800 60 L1430 170 Z", "#3a2818") + rect(170, 160, 1260, 24, "#4a3220")
    for x in range(260, 1380, 80):
        b += line(x, 184, x, 250, "#3a2818", 6)
    b += rect(256, 240, 1114, 14, "#4a3220")
    b += b9_lantern(800, 250, 1.0) + glow(800, 460, 700, "#ffc873", .25)
    b += rect(256, 660, 1114, 18, "#6a4a2a")
    return b


def lampopo_arbor():
    b = b9_arbor_bg()
    b += bizyukina(1360, 790, 1.0, -1, sit=True, arm=[(10, 60), (-40, 90)])
    b += akhilla(500, 800, 1.0, 1, sit=True, arm=[(30, 40), (60, 80)])
    b += varnava(1010, 800, 1.0, -1, sit=True)
    b += termosesov(800, 800, 1.0, -1, arm=[(46, 40), (96, 70)], arm2=[(10, 50), (-30, 90)])
    b += g(table(0, 0, 1000, 160, "#c8a870"), 800, 640, 1.0)
    jx, jy = b9_hand(800, 800, 1.0, -1, 96, 70, 1.04)
    b += b9_jug(jx - 6, 650, .9) + b9_mug(500, 646, 1.1) + b9_mug(640, 650, 1.0) + b9_mug(1080, 650, 1.0) + b9_jug(1230, 650, .8, "#4a6a4a") + b9_bottle(1160, 646, .8, "#6a3a1a")
    return b


# ---------------------------------------------------------------- 906
def varnava_out():
    b = b9_arbor_bg()
    b += bizyukina(1380, 790, 1.0, -1, sit=True, arm=[(20, 20), (-6, -10)], arm2=[(10, 30), (4, -20)])
    b += akhilla(1090, 810, 1.0, -1, arm=[(24, 40), (-20, 100)])
    b += hat_black(960, 820)
    b += termosesov(700, 810, 1.0, -1, arm=[(36, 40), (110, 30)], arm2=[(20, 60), (60, 100)])
    b += varnava(430, 800, 1.0, -1, arm=[(30, -40), (50, -110)], arm2=[(20, 0), (50, -60)], tilt=-10)
    b += g(table(0, 0, 440, 150, "#c8a870"), 1150, 660, 1.0)
    b += b9_mug(1060, 660, 1.0) + b9_mug(1250, 660, 1.0) + b9_jug(1150, 662, .8)
    return b


def hat_black(x, y):
    return ell(x, y - 4, 40, 10, "#17121a") + rect(x - 22, y - 34, 44, 30, "#17121a", 8)


# ---------------------------------------------------------------- 907
def garden_gate():
    b = starsky(9, 60, 560, "#0a0e2a", "#2a2c58") + moon(300, 150, 46, .9) + hill(480, "#14202a", 4, 20)
    b += vgrad(0, 540, W, 360, "#20301e", "#0c1810") + tufts(5, 600, 900, 50, "#3a5a38")
    b += tree(1480, 660, 560, seed=6, leaf=("#162a1e", "#1e3424", "#102014")) + tree(100, 680, 480, seed=7, leaf=("#162a1e", "#1e3424", "#102014"))
    b += rect(0, 590, 560, 14, "#4a3220") + rect(0, 650, 560, 14, "#4a3220") + "".join(rect(x, 560, 14, 150, "#4a3220") for x in range(10, 560, 56))
    b += rect(1040, 590, 560, 14, "#4a3220") + rect(1040, 650, 560, 14, "#4a3220") + "".join(rect(x, 560, 14, 150, "#4a3220") for x in range(1050, 1600, 56))
    b += rect(560, 520, 30, 230, "#5a3c26") + rect(1010, 520, 30, 230, "#5a3c26") + rect(550, 510, 50, 14, "#5a3c26") + rect(1000, 510, 50, 14, "#5a3c26")
    b += path("M600 600 L1010 600 L1010 740 L600 740 Z", "none") + rect(600, 740, 410, 10, "#00000030")
    b += path("M640 900 L960 900 L900 740 L700 740 Z", "#4a4a3a", e=op(.7))
    b += akhilla(800, 860, 1.0, 1, arm=[(30, 70), (40, 112)], arm2=[(30, 40), (-24, 40)])
    b += varnava(650, 870, .98, 1, arm=[(10, 70), (4, 100)], arm2=[(12, 20), (-26, -50)], tilt=14)
    b += b9_bizyukin(1250, 790, 1.0, -1, arm=[(30, 50), (60, 20)])
    b += b9_lantern(1330, 700, 1.0)
    return b


# ---------------------------------------------------------------- 909
def bedroom_talk():
    b = wall("#8a7a60", "#7a6a50", "#3a251c", 640)
    b += window(190, 130, 260, 340, ("#7a7aa0", "#f0c8a0"), rain=False, seed=4, curtain="#6a3a40", garden=True)
    b += rect(1180, 150, 160, 220, "#3a2a1c", 6) + rect(1190, 160, 140, 200, "#7a5a2a") + circ(1260, 250, 40, "#d8b868") + glow(1260, 400, 120, "#ff6a3a", .5) + ell(1260, 382, 6, 9, "#ff7a3a")
    b += rug(900, 800, 700, "#4a2a2c") + glow(330, 300, 500, "#f0b890", .3)
    b += chair(740, 770, 1.3, "#4a2e1c")
    b += tuberozov(720, 760, 1.0, 1, sit=True, arm=[(30, 40), (80, 70)], arm2=[(10, 60), (50, 110)])
    b += bed(1050, 790, 1.0)
    b += head(930, 574, "#e0dcd4", "bun") + ell(930, 546, 40, 14, "#f4f0e6") + path("M900 592 C920 640 980 640 1040 620", "#6a2c34", e="")
    b += path("M900 600 C940 560 1010 580 1080 640 L1080 660 L890 660 Z", "#6a2c34")
    b += candle(560, 700, .7) + b9_lit_overlay(.04)
    return b


# ---------------------------------------------------------------- 910
def study_dawn():
    b = study(night=False, seed=5)
    b += glow(1270, 300, 600, "#f8c0a0", .25)
    b += tuberozov(620, 760, 1.0, 1, sit=True, seat="#4a2e1c", arm=[(8, 50), (36, 80)], arm2=[(20, 36), (28, -22)], tilt=6)
    b += g(paper_sheet(0, 0, 90, 60, -6), 880, 640, 1.0) + candle(1010, 640, .6) + book_pile(1060, 640)
    b += icon_corner()
    return b


def book_pile(x, y):
    return books(x, y, 3)


def icon_corner():
    return rect(560, 150, 90, 120, "#c79a4a", 4) + rect(570, 160, 70, 100, "#6a3a2a") + circ(605, 200, 20, "#e4b89a") + glow(605, 300, 90, "#ff6a3a", .45) + ell(605, 292, 5, 8, "#ff7a3a")


# ---------------------------------------------------------------- 911
def window_pipes():
    b = study(night=False, seed=6)
    b += glow(1270, 280, 700, "#fff0b8", .3)
    b += chair(610, 790, 1.5, "#4a2e1c")
    b += tuberozov(630, 780, 1.0, 1, sit=True, arm=[(24, 56), (60, 20)], arm2=[(20, 70), (50, 100)])
    px, py = b9_hand(630, 780, 1.06, 1, 60, 20, 1.05)
    b += b9_pipe(px - 4, py - 4, .7, -30) + b9_smoke(px + 100, py - 80, 6) + b9_smoke(px + 40, py - 120, 5, .35)
    b += rect(80, 100, 380, 20, "#2a1a10", e=op(0)) + line(500, 150, 760, 150, "#3a2a1c", 8)
    for i in range(6):
        b += b9_pipe(520 + i * 40, 170 + i * 4, .6, 82 + i * 3)
    b += g(table(0, 0, 220, 100, "#6a4a30"), 1050, 640, 1.0) + ell(1060, 636, 28, 18, "#6a3a2a") + b9_smoke(1060, 620, 0)
    return b


# ---------------------------------------------------------------- 912
def gypsy_pipes():
    b = sky("day") + clouds(5, 3, 60, 200) + hill(470, "#7a9a64", 4, 20) + grass(520, ("#78a24c", "#3e6a30"), 4, 50)
    b += rect(0, 380, 420, 320, "#d9cdb0") + path("M-30 390 L120 280 L440 280 L470 390 Z", "#3f6a4a") + rect(60, 470, 120, 110, "#4a5a68") + line(120, 470, 120, 580, "#d9cdb0", 6)
    b += tree(1440, 700, 520, seed=7) + path("M0 780 L1600 740 L1600 900 L0 900 Z", "#cdb98e")
    b += rect(420, 590, 20, 140, "#6a5236") + fence(440, 760, 680) + fence(1040, 1600, 700)
    b += rect(740, 570, 24, 170, "#6a5236") + rect(1020, 570, 24, 170, "#6a5236")
    b += tuberozov(600, 850, 1.0, 1, arm=[(34, 40), (100, 30)], arm2=[(20, 60), (70, 90)])
    hx, hy = b9_hand(600, 850, 1.06, 1, 100, 30, 1.05)
    b += b9_pipe(hx - 10, hy - 4, .6, -10) + b9_pipe(hx - 10, hy + 6, .6, 8) + ell(hx + 40, hy + 70, 22, 30, "#d9c6a0")
    b += woman(1000, 860, 1.0, -1, dress="#c0502a", hair="#14100e", style="scarf", wide=1.2, arm=[(30, 20), (-90, -20)], arm2=[(0, 50), (30, 80)])
    b += child(1150, 870, 1.0, -1, col="#6a8a3a", hair="#14100e") + child(1240, 880, 1.0, -1, col="#c8a43a", hair="#14100e")
    b += ell(1030, 560, 26, 30, "#e0a070") + circ(1040, 545, 14, "#14100e")
    return b


# ---------------------------------------------------------------- 913
def the_paper():
    b = wallroom("#d8cfae", "#cfc4a0", lit=False, night=False, seed=8, rugcol="#8a3a3a", curtain="#a89a6a")
    b += rect(0, 0, 1600, 900, "#fff0c0", e=op(.08)) + glow(1240, 260, 600, "#fff0b8", .3)
    b += g(table(0, 0, 640, 150, "#8a6a4a"), 760, 600, 1.0)
    b += tuberozov(630, 800, 1.0, 1, sit=True, seat="#4a2e1c", arm=[(24, 54), (50, 60)], arm2=[(30, 60), (70, 108)])
    b += specs(630, 800, 1.06, 1, -272, 17)
    b += b9_sheet(700, 585, 160, 100, -6) + path("M840 590 L930 560", "none", "#17121a", 3) + ell(900, 590, 20, 8, "#2a2a30")
    b += soldier(1250, 840, 1.0, -1, arm=[(26, 50), (-10, 40)]) + rect(1156, 670, 70, 52, "#4a3a2a", 4, 'transform="rotate(-8 1190 700)"')
    return b


# ---------------------------------------------------------------- 914
def deacon_bruise():
    b = sky("day") + clouds(4, 3, 60, 200) + hill(450, "#7a9a64", 6, 20) + grass(500, ("#78a24c", "#3e6a30"), 4, 50)
    b += path("M0 740 L1600 700 L1600 900 L0 900 Z", "#cdb98e")
    b += rect(980, 380, 700, 330, "#d9cdb0") + path("M940 392 L1100 280 L1640 280 L1640 392 Z", "#3f6a4a") + rect(1100, 450, 110, 100, "#4a5a68") + rect(1360, 450, 110, 100, "#4a5a68") + rect(1260, 540, 70, 170, "#5a3c28")
    b += tree(120, 720, 500, seed=9)
    b += g(droshky(0, 0, 1.0), 130, 830, 1.0) + horse(330, 810, .5, 1, "#6a3c24")
    b += tuberozov(700, 850, 1.0, 1, arm=[(60, -30), (150, -86)], arm2=[(20, 60), (70, 90)])
    b += akhilla(860, 860, 1.0, -1, tilt=-10, arm=[(24, 70), (30, 110)], arm2=[(30, 30), (10, -40)])
    return b


# ---------------------------------------------------------------- 917
def post_parlour():
    b = wallroom("#a89870", "#988860", lit=False, night=False, seed=11, rugcol="#5a2a3c", wx=1160, curtain="#6a3a4a")
    b += glow(1300, 260, 600, "#fff0b8", .25)
    b += sofa(450, 800, 460, "#5a2e34")
    b += b9_postmistress(430, 800, 1.0, 1, sit=True, arm=[(20, 50), (60, 80)], arm2=[(6, 60), (30, 100)])
    b += termosesov(850, 810, 1.0, -1, arm=[(40, 40), (74, -10)], arm2=[(20, 60), (60, 100)])
    b += b9_sheet(1000, 640, 120, 80, 8) + g(table(0, 0, 220, 100, "#7a5a3a"), 1060, 700, 1.0)
    b += card(1030, 692) + card(1090, 686)
    b += b9_daughter(1330, 840, 1.0, -1, dress="#d89aa8") + b9_daughter(1460, 850, .95, -1, dress="#a8c0d8", hair="#c8a060")
    b += frame(560, 160, 140, 160, "#6a5a40") + frame(1000, 220, 120, 100, "#5a4a60")
    return b


def card(x, y):
    return rect(x - 18, y - 6, 36, 48, "#f4ecd2", 2, 'transform="rotate(-4 %d %d)"' % (x, y)) + rect(x - 11, y + 2, 22, 22, "#8a7a6a", 1, 'transform="rotate(-4 %d %d)"' % (x, y))


# ---------------------------------------------------------------- 918
def post_shame():
    b = wallroom("#9a8e70", "#8a7e60", lit=False, night=False, seed=12, rugcol="#5a2a3c", wx=1160, curtain="#6a3a4a")
    b += glow(1300, 260, 600, "#ffd8a8", .25)
    b += g(table(0, 0, 300, 120, "#7a5a3a"), 520, 700, 1.0) + samovar(480, 708, .7)
    b += b9_postmistress(780, 850, 1.0, 1, arm=[(26, 60), (110, 36)], arm2=[(0, 40), (30, 0)], tilt=10)
    b += termosesov(1060, 850, 1.0, -1, arm=[(30, 40), (-6, 28)], arm2=[(20, 60), (60, 100)])
    b += rect(888, 618, 60, 40, "#fffaf0", 2, 'transform="rotate(-8 918 638)"')
    return b


# ---------------------------------------------------------------- 919
def secret_letter():
    b = post_room(23)
    b += b9_door(30, 300, 130, 360) + circ(130, 480, 7, "#d9a850") + rect(130, 484, 6, 28, "#d9a850")
    b += glow(1100, 320, 600, "#ffd8a8", .25)
    b += b9_postmistress(380, 850, 1.0, 1, arm=[(0, 54), (20, 0)], arm2=[(24, 60), (-6, 64)], tilt=-8)
    b += termosesov(1300, 860, 1.0, -1, arm=[(40, 20), (20, -8)], arm2=[(26, 30), (56, -20)], tilt=6)
    b += b9_sheet(1320, 600, 90, 120, 4, "#fffaf0")
    return b


# ---------------------------------------------------------------- 921
def locked_door():
    b = study(night=True, seed=13)
    b += rect(0, 0, 1600, 900, "#1a0c04", e=op(.1))
    b += b9_bizyukin(1020, 810, 1.05, -1, sit=True, seat="#4a2e1c", coat="#cfc6a8", hair="#c8a860", moust=None, arm=[(30, 50), (-20, 20)], arm2=[(26, 50), (-26, 10)])
    b += termosesov(430, 880, 1.0, 1, arm=[(30, 40), (110, 10)], arm2=[(20, 60), (70, 100)])
    b += line(540, 700, 568, 720, GOLD, 5) + circ(572, 724, 8, GOLD, "")
    b += b9_sheet(780, 770, 70, 100, -20, "#f1ead6") + b9_sheet(840, 700, 50, 60, 24, "#f1ead6") + b9_sheet(710, 720, 40, 60, 40, "#f1ead6")
    return b


# ---------------------------------------------------------------- no-people scenes from the Haiku module
HF = ("night_street", "night_house", "cathedral_morning", "desk_letters", "evening_fields")

SCENES_9 = [
    ("III.4", 1, "901_hall_argument", hall_argument),
    ("III.4", 37, "902_six_horses", six_horses),
    ("III.5", 1, "903_supper_toast", supper_toast),
    ("III.5", 17, "904_night_street", getattr(H, "night_street", None)),
    ("III.6", 1, "905_lampopo_arbor", lampopo_arbor),
    ("III.6", 29, "906_varnava_out", varnava_out),
    ("III.6", 67, "907_garden_gate", garden_gate),
    ("III.7", 1, "908_night_house", getattr(H, "night_house", None)),
    ("III.7", 2, "909_bedroom_talk", bedroom_talk),
    ("III.7", 15, "910_study_dawn", study_dawn),
    ("III.8", 1, "911_window_pipes", window_pipes),
    ("III.8", 7, "912_gypsy_pipes", gypsy_pipes),
    ("III.9", 1, "913_the_paper", the_paper),
    ("III.9", 6, "914_deacon_bruise", deacon_bruise),
    ("III.9", 23, "915_cathedral_morning", getattr(H, "cathedral_morning", None)),
    ("III.10", 1, "916_desk_letters", getattr(H, "desk_letters", None)),
    ("III.11", 1, "917_post_parlour", post_parlour),
    ("III.12", 1, "918_post_shame", post_shame),
    ("III.13", 1, "919_secret_letter", secret_letter),
    ("III.13", 19, "920_evening_fields", getattr(H, "evening_fields", None)),
    ("III.13", 20, "921_locked_door", locked_door),
]
if H is None:
    SCENES_9 = [s for s in SCENES_9 if s[3] is not None]
else:
    SCENES_9 = [s for s in SCENES_9 if s[3] is not None] if not all(hasattr(H, f) for f in HF) else SCENES_9

PART_ART_9 = {"III.4": "901_hall_argument", "III.5": "903_supper_toast", "III.6": "905_lampopo_arbor", "III.7": "909_bedroom_talk", "III.8": "912_gypsy_pipes",
              "III.9": "914_deacon_bruise", "III.10": "916_desk_letters", "III.11": "917_post_parlour", "III.12": "918_post_shame", "III.13": "919_secret_letter"}

FIGURES_9 = [
    {"part": "III.4", "after": 20, "art": "901_hall_argument", "caption": "The teacher corners old Tuganov in the hall, and everyone talks at once.", "caption_ru": "Учитель налетает на Туганова, и все говорят разом."},
    {"part": "III.6", "after": 18, "art": "905_lampopo_arbor", "caption": "Termosesov brews his lampopo in the garden arbor.", "caption_ru": "Термосесов стряпает лампопо в беседке."},
    {"part": "III.8", "after": 13, "art": "912_gypsy_pipes", "caption": "The archpriest gives the gypsy woman what he does not need: his pipes.", "caption_ru": "Протопоп отдает цыганке то, что ему не надо: свои трубки."},
    {"part": "III.9", "after": 16, "art": "914_deacon_bruise", "caption": "Tuberozov lifts the deacon's hair to look for the bruise.", "caption_ru": "Туберозов приподнимает волосы дьякона, ища ушиб."},
    {"part": "III.13", "after": 13, "art": "919_secret_letter", "caption": "In the post room the postmistress hands over the letter.", "caption_ru": "В почтовой конторе почтмейстерша показывает письмо."},
]

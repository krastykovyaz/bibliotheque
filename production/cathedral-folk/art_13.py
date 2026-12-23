#!/usr/bin/env python3
"""Cathedral Folk, block 13 (V.9-V.20): Akhilla's grief, the pyramid, the 'devil', his illness and death; the finale. People scenes by hand; no-people scenes in art_13h (Haiku)."""
from leskov_common import *

try:
    import art_13h as HK
except ImportError:
    HK = None

SNOW = "#e6eaee"
HIDE = "#2a2018"


# ---------------------------------------------------------------- helpers
def b13_pt(x, y, s, flip, lx, ly):
    return x + s * flip * lx, y + s * ly


def b13_lying(fn, x, y, s=1.0, **k):
    """A man lying on his back, head to the left, feet at (x, y)."""
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate(-90) scale({s})">' + fn(0, 0, 1, 1, **k) + "</g>"


def b13_beams(col="#4a3a2c", edge="#3a2c20", fy=700, step=60):
    b = rect(0, 0, W, fy, col)
    for x in range(0, W, step):
        b += rect(x, 0, 4, fy, edge, 0, op(.6))
    b += rect(0, fy - 18, W, 18, "#00000030")
    b += vgrad(0, fy, W, H - fy, "#2e2218", "#140c0a")
    return b


def b13_plank_bed(x0, x1, ytop, col="#7a6040", leg="#4a3a28"):
    b = rect(x0, ytop, x1 - x0, 16, col, 3) + rect(x0, ytop + 16, x1 - x0, 6, "#00000040")
    for xx in (x0 + 20, x1 - 40):
        b += rect(xx, ytop + 16, 18, 700 - ytop + 60, leg)
    return b


def b13_ray(x0, y0, x1, y1, wdt=120, col="#fff0c0", o=.22):
    return path(f"M{x0} {y0} L{x0+60} {y0} L{x1+wdt} {y1} L{x1} {y1} Z", col, e=op(o))


def b13_cherub(x, y, s=1.0):
    b = ell(-46, -30, 40, 18, "#d9a850") + ell(46, -30, 40, 18, "#d9a850") + path("M-30 -10 L30 -10 L22 60 L-22 60 Z", "#c89a40")
    b += circ(0, -50, 30, "#e8c060") + path("M-30 -64 q-10 -26 14 -30 q10 -4 16 6 q14 -18 30 -2 q16 6 4 26 Z", "#c08a30") + circ(10, -50, 3, "#5a3a18") + circ(-10, -50, 3, "#5a3a18")
    b += path("M-8 -36 q8 6 16 0", "none", "#8a5a20", 3)
    return g(b, x, y, s)


def b13_barrel(x, y, s=1.0, straw=False):
    b = path("M-70 0 C-86 -50 -86 -110 -70 -150 L70 -150 C86 -110 86 -50 70 0 Z", "#8a5a30") + ell(0, -150, 70, 16, "#a8743c")
    for yy in (-124, -30):
        b += path(f"M{-82 if yy < -100 else -80} {yy} L{82 if yy < -100 else 80} {yy}", "none", "#2a2420", 6)
    if straw:
        b += path("M-4 -150 L-14 -188 M4 -150 L10 -190 M0 -150 L-2 -196", "none", "#d8c070", 4)
    return g(b, x, y, s)


def b13_sledge(x, y, s=1.0, flip=1, load=""):
    b = rect(-200, -90, 400, 22, "#6a4a2a", 4) + path("M-220 -30 C-240 -40 -240 -70 -210 -76 L-210 -66 L210 -66 L210 -48 C200 -30 180 -26 150 -26 L-210 -26 Z", "#2a2018")
    b += rect(-170, -68, 14, 40, "#3a2a1a") + rect(-20, -68, 14, 40, "#3a2a1a") + rect(130, -68, 14, 40, "#3a2a1a") + load
    return g(b, x, y, s, flip)


def b13_pyramid(x, y, s=1.0, gold=True):
    """Pyramid of grey-pink granite; (x, y) = ground at its centre; ~560 wide."""
    b = path("M-280 0 L-210 -70 L-130 -140 L-60 -210 L0 -250 L60 -210 L130 -140 L210 -70 L280 0 Z", "#9a8a84")
    b += path("M-210 -70 L210 -70 L190 -86 L-190 -86 Z", "#b0a09a") + path("M-130 -140 L130 -140 L112 -156 L-112 -156 Z", "#b0a09a") + path("M-60 -210 L60 -210 L44 -224 L-44 -224 Z", "#b0a09a")
    b += path("M0 -250 L60 -210 L130 -140 L210 -70 L280 0 L40 0 Z", "#00000030")
    b += rect(-6, -300, 12, 56, "#d9a850") + rect(-26, -282, 52, 10, "#d9a850") + path("M-40 -190 q40 20 80 0", "none", "#6a5a54", 4)
    if gold:
        for cx in (-250, 250):
            b += g(b13_cherub(0, 0, .5), cx, -2)
    return g(b, x, y, s)


def b13_tiny(x, y, s=1.0):
    return g(rect(-4, -6, 8, 6, INK), x, y, s)


def b13_paper_ledger(x, y, w=170, rot=-4):
    return paper_sheet(x, y, w, w * .66, rot)


def b13_gratsiansky(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * 1.03, flip, **{**dict(coat="#2c2438", hair="#7a5a3a", style="short", beard=("#7a5a3a", 62), wide=1.1, tall=1.02), **k})


def b13_golova(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, **{**dict(coat="#5a4638", hair="#3a2a1c", style="short", wide=1.6, tall=.88, chain=True), **k})


def b13_dusty(**k):
    return dict(coat="#b09a6a", trousers="#6a5a40", **k)


def b13_devil_costume(x, y, s=1.0, flip=1, cringe=False):
    """The 'devil' of the cemetery: a shaggy black bundle with horns and an icon on the chest; seated hunched."""
    b = path("M-70 0 C-96 -80 -70 -190 -10 -214 C40 -226 90 -190 96 -110 C100 -60 90 -20 80 0 Z", "#16120f")
    for i in range(14):
        a = -60 + i * 9
        b += path(f"M{a} {-30 - (i * 13) % 120} q-14 10 -22 4", "none", "#3a3028", 5)
    b += ell(8, -222, 36, 30, "#2a2018") + path("M-18 -240 L-30 -290 L-4 -250 Z", "#3a3028") + path("M24 -240 L40 -290 L34 -246 Z", "#3a3028")
    b += circ(26, -226, 4, "#e8c870") + circ(8, -228, 4, "#e8c870") + rect(8, -170, 22, 26, "#d9a850", 3)
    return g(b, x, y, s, flip)


# ---------------------------------------------------------------- places
def b13_closet(ray=True, night=False):
    b = b13_beams("#3e3226" if not night else "#2a2018", "#2e2418", 700)
    b += rect(980, 120, 150, 70, "#0a0810" if night else "#d9e0e6") + rect(970, 110, 170, 14, "#2a1a14") + rect(970, 190, 170, 14, "#2a1a14") + line(1055, 124, 1055, 190, "#2a1a14", 8)
    if ray and not night:
        b += b13_ray(1000, 196, 460, 700, 130, "#fff0c0", .2)
    return b


def b13_chancery(night=False):
    b = wall("#8a8264", "#7a7254", "#3a2a1c", 660) + window(120, 130, 280, 340, ("#aab4be", "#dce0e0"), rain=False, seed=4, curtain=None, garden=False)
    b += rect(1220, 100, 300, 560, "#4a3020", 4) + rect(1236, 116, 130, 528, "#5a3c28") + rect(1380, 116, 124, 528, "#5a3c28") + circ(1356, 400, 6, GOLD) + circ(1388, 400, 6, GOLD)
    b += frame(560, 150, 200, 150, "#5a4a60")
    return b


# ---------------------------------------------------------------- scenes
def plank_bed():
    b = b13_closet(True)
    b += b13_plank_bed(560, 1500, 668)
    b += ell(590, 650, 70, 24, "#e8e2d4")
    b += b13_lying(akhilla, 1380, 596, 1.0, coat="#e8e2d0", trousers="#9a9aa8", style="short")
    b += rect(0, 0, 420, 700, "#d9d0b0", e=op(.0))
    b += rect(60, 80, 250, 620, "#0a0608", e=op(.0))
    # door ajar, light from the corridor
    b += rect(80, 90, 300, 610, "#cdbf9a") + glow(230, 400, 380, "#fff0c0", .35) + rect(60, 70, 20, 640, "#2a1a14") + rect(380, 70, 20, 640, "#2a1a14") + rect(60, 70, 340, 20, "#2a1a14")
    b += zakhary(230, 700, 1.45, -1, arm=[(10, 40), (-8, 100)])
    b += path("M380 90 L560 130 L560 700 L380 700 Z", "#2e2418")
    return b


def forget():
    b = b13_closet(True)
    b += b13_plank_bed(300, 1060, 640)
    b += akhilla(760, 740, 1.0, 1, sit=True, coat="#e8e2d0", trousers="#9a9aa8", arm=[(30, 54), (24, 100)], tilt=6)
    b += rect(1100, 70, 20, 640, "#2a1a14") + rect(1100, 70, 360, 20, "#2a1a14") + rect(1440, 70, 20, 640, "#2a1a14") + rect(1120, 90, 320, 610, "#d4c8a4") + glow(1280, 400, 360, "#fff0c0", .3)
    b += zakhary(1250, 700, 1.5, -1, arm=[(20, 20), (60, -30)], arm2=[(-4, 60), (-6, 112)])
    b += specs(0, 0, 0)
    return b


def selling():
    b = wallroom("#8a7e58", "#7a6e4c", lit=True, win=True, seed=8, rugcol="#5a2a2a", curtain="#4a5a3a", wx=1100)
    b += g(table(0, 0, 440, 150, "#6a4a30"), 1050, 690, 1.0) + samovar(1180, 688, .9)
    b += cup(960, 690, 1.0)
    b += porokhontsev(1150, 700, 1.1, -1, sit=True, seat="#4a2e1c", arm=[(-30, 66), (-60, 110)], moust="#1a1210")
    b += akhilla(520, 760, 1.05, 1, coat="#b09a6a", trousers="#4a3a2a", arm=[(30, 56), (50, 24)], arm2=[(-10, 60), (-12, 112)])
    # a pipe in the captain's hand, a map-less wall: whip and sabre
    b += path("M180 220 L330 420", "none", "#6a5a44", 10) + path("M210 200 q40 -30 70 0", "none", GOLD, 6)
    return b


def altar_curtain():
    b = vgrad(0, 0, W, 700, "#2a1c14", "#1a100c") + rect(0, 700, W, 200, "#1a100c")
    b += rect(560, 80, 520, 640, "#c8962e", 6) + rect(590, 110, 460, 610, "#7a1e2a")
    # curtain folds
    for x in range(600, 1040, 46):
        b += path(f"M{x} 110 C{x+16} 300 {x-14} 500 {x+8} 720", "none", "#5a121c", 10, op(.7)) + path(f"M{x+22} 110 C{x+36} 300 {x+6} 500 {x+28} 720", "none", "#a02e3c", 8, op(.5))
    b += rect(590, 110, 460, 24, "#d9a850", 4) + glow(820, 420, 480, "#ffc873", .25)
    # light leaking from the church side at the edges
    b += rect(572, 120, 18, 600, "#f6dc9a", 0, op(.7)) + rect(1050, 120, 18, 600, "#f6dc9a", 0, op(.7))
    b += rect(60, 480, 300, 24, "#d8cfb4") + rect(100, 504, 220, 200, "#c8bfa4") + rect(120, 440, 14, 40, "#d9a850") + glow(127, 430, 130, "#ffd27a", .6) + path("M120 430 q7 -20 14 0 Z", "#ffd04a")
    b += rect(1300, 120, 160, 360, "#3a2616") + rect(1315, 140, 130, 150, "#6a4a2a") + line(1380, 120, 1380, 60, "#d9a850", 4) + circ(1380, 130, 12, "#b83a2a") + glow(1380, 130, 90, "#ff7a4a", .5)
    b += akhilla(540, 700, 1.25, 1, coat="#1e1c22", tilt=6, arm=[(14, 70), (40, 18)])
    b += zakhary(1130, 700, 1.55, -1, arm=[(10, 70), (-26, 24)], tilt=-4)
    return b


def subscription():
    b = wall("#8a8062", "#7a7052", "#3a2a1c", 640)
    b += rect(1180, 120, 200, 260, "#d9a850", 6) + rect(1196, 136, 168, 228, "#4a5a50") + circ(1280, 250, 40, "#e0d4a0") + glow(1280, 400, 120, "#ff7a4a", .4) + rect(1272, 400, 16, 16, "#b83a2a")
    b += g(table(0, 0, 620, 170, "#7a4a30"), 760, 640, 1.0)
    b += b13_paper_ledger(740, 640, 190, -6) + "".join(ell(900 + i * 26, 640 - (i % 2) * 6, 11, 4, "#c8b890") for i in range(5)) + candle(560, 640, 1.0)
    b += b13_gratsiansky(520, 700, 1.1, 1, sit=True, seat="#4a2e1c", arm=[(40, 60), (110, 76)], tilt=-4)
    b += zakhary(1060, 700, 1.45, -1, arm=[(10, 60), (-12, 108)])
    b += akhilla(1340, 720, 1.2, -1, arm=[(-40, 70), (-14, 100)], arm2=[(-20, 74), (-28, 110)], tilt=-8)
    return b


def eaten_bills():
    b = study(False, 5)
    b += g(rect(-220, -20, 440, 22, "#4a2e1c"), 1000, 650, 1.0) + rect(1100, 690, 12, 40, "#4a2e1c") + books(1070, 622, 3) + paper_sheet(900, 626, 120, 80, -5)
    k = 1.05 * 1.18
    b += akhilla(520, 790, 1.05, 1, coat="#b09a6a", trousers="#6a5a40", arm=[(54, -12), (100, -52)], arm2=[(-8, 70), (-10, 114)], tilt=-4)
    hx, hy = b13_pt(520, 790, k, 1, 100, -272 - 52)
    b += g(ell(0, 0, 60, 30, "#c8a060") + path("M-30 -4 L-6 -10 L-4 8 L-28 10 Z", "#7aa860") + ell(4, 4, 30, 14, "#a8803c"), hx + 10, hy - 6, 1.0, 1, 'transform-origin="0 0"')
    b += tuganov(1180, 740, 1.15, -1, arm=[(0, 60), (-10, 110)], arm2=[(-4, 50), (-30, 20)], tilt=3)
    return b


def cherub_crowd():
    b = sky("grey") + hill(450, "#9aa0a4", 3, 16) + rect(0, 520, W, 380, "#d6dadc") + vgrad(0, 520, W, 380, "#cfd4d8", "#b8bec2")
    for i, x in enumerate((140, 560, 1000, 1420)):
        b += house(x, 560, .8 + (i % 2) * .1, wall_=["#d9cdb0", "#c8c0a0", "#d4c8a8", "#c4b896"][i], roof=["#4a5a4a", "#6a4a3a", "#4a5a4a", "#5a4a3a"][i])
    b += ell(800, 800, 700, 50, "#00000014")
    # sledges with the dismantled pyramid
    b += b13_sledge(880, 740, 1.15, 1, "".join(rect(-170 + i * 120, -170, 110, 90, ["#9a8a84", "#a89892", "#8a7a74"][i % 3]) for i in range(3)))
    b += g(b13_cherub(0, 0, 1.15), 780, 596) + g(b13_cherub(0, 0, 1.15), 1000, 592) + g(b13_cherub(0, 0, 1.05), 1110, 598)
    b += peasant(280, 800, 1.1, 1, arm=[(40, 20), (70, -30)]) + townswoman(430, 810, 1.1, 1, arm=[(30, 30), (60, -8)]) + townsman(560, 790, 1.0, 1, arm=[(40, 10), (70, -34)])
    b += peasantwoman(1280, 810, 1.1, -1, arm=[(40, 30), (66, -10)]) + townsman(1410, 800, 1.1, -1, coat="#5a4a3a") + peasant(1190, 790, 1.0, -1, arm=[(30, 14), (64, -30)])
    b += akhilla(700, 880, 1.2, -1, coat="#1e1c22", arm=[(50, 14), (90, -20)], arm2=[(40, 30), (84, 16)])
    b += tuberozov(0, 0, 0, 1) if False else ""
    return b


def melancholy():
    b = b13_closet(False, True)
    b += rect(980, 120, 150, 70, "#0a0810") + circ(1030, 150, 3, "#f4efe0") + circ(1090, 170, 2, "#f4efe0")
    b += b13_plank_bed(360, 1160, 646, "#6a5438")
    b += g(rect(-40, -80, 80, 80, "#4a3420") + rect(-30, -90, 60, 12, "#5a4430"), 1260, 700, 1.0) + candle(1260, 612, 1.1) + glow(1000, 480, 600, "#ffc873", .22)
    b += akhilla(820, 744, 1.15, 1, sit=True, coat="#e8e2d0", trousers="#9a9aa8", tilt=18, arm=[(44, 50), (40, -20)], arm2=[(30, 56), (50, 4)])
    b += ell(480, 640, 90, 20, "#e0d8c8", op(.0))
    b += path("M300 700 C330 520 420 440 520 470", "none", "#00000040", 70, op(.0))
    return b


def dwarf_funeral():
    b = sky("grey") + hill(470, "#8a8c88", 6, 20) + vgrad(0, 520, W, 380, "#d4d6d4", "#aab0ae")
    b += fence(0, 1600, 560, "#6a5a40")
    for x in (180, 440, 1180, 1420):
        b += rect(x, 520, 8, 80, "#4a3a2a") + rect(x - 22, 540, 52, 8, "#4a3a2a")
    b += tree(1500, 560, 520, trunk="#3a2c22", leaf=("#6a5a4a", "#5a4a3a", "#7a6a58"), seed=3) + tree(60, 580, 460, trunk="#3a2c22", leaf=("#6a5a4a", "#5a4a3a", "#7a6a58"), seed=5)
    b += rect(0, 700, W, 200, "#c4c8c8", e=op(.5)) + path("M0 760 C500 740 1100 770 1600 750", "none", "#9aa0a0", 4, op(.4))
    # the tiny coffin carried by Akhilla
    ax, ay = 640, 810
    b += akhilla(ax, ay, 1.15, 1, arm=[(40, 38), (84, 54)], arm2=[(30, 40), (70, 60)], tilt=4)
    cx, cy = b13_pt(ax, ay, 1.15 * 1.18, 1, 80, -272 + 54)
    b += g(rect(-60, -14, 120, 28, "#6a4a30", 4) + rect(-60, -14, 120, 6, "#8a6a44") + rect(-4, -30, 8, 16, "#d9a850") + rect(-14, -26, 28, 6, "#d9a850"), cx, cy - 14, 1.0)
    b += zakhary(1000, 800, 1.3, -1, coat="#6a5a50", arm=[(20, 50), (40, 20)], arm2=[(10, 60), (24, 40)])
    b += g(line(0, 0, 0, -180, "#d9a850", 6) + rect(-24, -176, 48, 8, "#d9a850"), 1120, 800, 1.0)
    b += peasantwoman(1240, 820, 1.0, -1, dress="#3a3236") + townsman(1360, 830, 1.0, -1, coat="#3a3a42") + peasantwoman(380, 830, 1.0, 1, dress="#3a3236")
    return b


def thaw_river():
    b = sky("dawn") + hill(380, "#8a9a88", 7, 18) + glow(1200, 300, 520, "#fff0c0", .35)
    b += vgrad(0, 420, W, 200, "#9ac0d8", "#5e8aaa")
    for i, (x, y, w, h) in enumerate(((120, 460, 360, 50), (560, 500, 300, 44), (960, 450, 380, 50), (1300, 520, 260, 40), (300, 560, 280, 36))):
        b += ell(x + w / 2, y, w / 2, h / 2, "#e8f0f4") + ell(x + w / 2, y + 6, w / 2 - 14, h / 2 - 8, "#d0dee6")
    b += vgrad(0, 620, W, 280, "#8a7a56", "#5e4e36") + tufts(5, 640, 900, 24, "#a09a60")
    # half-built barges on the bank (ribs)
    for bx, by, sc in ((420, 760, 1.0), (1160, 740, .85)):
        b += g(path("M-260 0 L-300 -90 L300 -90 L260 0 Z", "#8a6a3a") + "".join(rect(-250 + i * 50, -230, 12, 150, "#a0804a") for i in range(11)) + rect(-290, -100, 580, 12, "#a0804a") + rect(-250, -240, 500, 10, "#a0804a"), bx, by, sc)
    # peasants in bast shoes and white felt caps, hungry, waiting
    for x, f in ((700, 1), (790, 1), (880, -1), (980, -1), (1060, 1)):
        b += peasant(x, 840 + (x % 3) * 12, 1.0, f, coat=["#8a7a64", "#6a5a48", "#7a6a54"][x % 3], hair="#e8e0d0", beard=("#8a7a6a", 40), arm=[(20, 50), (30, 100)])
    b += peasantwoman(620, 850, 1.0, 1, dress="#6a5a48")
    b += b13_gratsiansky(0, 0, 0) if False else ""
    b += townsman(1260, 830, 1.1, -1, coat="#3a3a42", hair="#3a2a1c", arm=[(-30, 40), (-60, 20)])
    return b


def cemetery_gate():
    b = starsky(4, 80, 560, "#10163a", "#2a3a6a") + moon(1220, 170, 54) + clouds(3, 4, 60, 240, "#c8d0e0", .25)
    b += hill(520, "#2a3250", 5, 18)
    b += vgrad(0, 540, W, 360, "#c4cce0", "#6a7a9a")
    b += path("M0 700 C300 660 800 690 1600 650 L1600 900 L0 900 Z", "#e8eef8", e=op(.35))
    # the cemetery fence, crosses, the pyramid
    b += rect(420, 470, 1180, 110, "#1a1c2e") + "".join(rect(x, 440, 12, 150, "#12142a") for x in range(430, 1600, 70)) + rect(420, 500, 1180, 10, "#12142a")
    b += b13_pyramid(1180, 520, .85, gold=False) + "".join(rect(x, 400 + (x % 3) * 16, 8, 80, "#1a1c2e") + rect(x - 14, 420 + (x % 3) * 16, 36, 8, "#1a1c2e") for x in (560, 700, 860, 1480))
    b += rect(200, 440, 14, 170, "#12142a") + rect(300, 440, 14, 170, "#12142a") + rect(190, 430, 134, 14, "#12142a")
    # the trench
    b += path("M0 700 C400 690 800 720 1600 690 L1600 740 C800 780 400 750 0 750 Z", "#1a2238")
    b += akhilla(380, 840, 1.1, 1, coat="#1e1c22", arm=[(30, 20), (30, -40)], arm2=[(20, 28), (34, 0)])
    hx, hy = b13_pt(380, 840, 1.1 * 1.18, 1, 34, -272 - 8)
    b += line(hx, hy - 330, hx + 40, hy + 380, "#6a5030", 9) + path(f"M{hx} {hy+40} q26 30 4 56 q-30 -4 -22 -40", "none", "#c8b88a", 6)
    return b


def devil_struggle():
    b = vgrad(0, 0, W, 560, "#3a3a5a", "#c8a890", "#f0d0a8") + glow(980, 560, 520, "#ffd8a0", .5)
    b += hill(540, "#4a4458", 9, 16) + vgrad(0, 560, W, 340, "#9a9aa8", "#4a4a5a")
    b += path("M0 690 C500 680 1000 710 1600 690 L1600 770 C1000 790 500 760 0 770 Z", "#2a3248")
    b += rect(0, 470, 360, 120, "#1a1c2e", e=op(.8)) + "".join(rect(x, 440, 12, 150, "#1a1c2e", e=op(.8)) for x in range(10, 360, 60))
    # the devil on Akhilla's back (behind), then Akhilla stooped
    b += b13_devil_costume(760, 700, 1.9, 1)
    b += path("M600 440 C650 400 760 410 840 450 L840 520 C760 470 660 480 600 520 Z", "#16120f")
    b += akhilla(690, 800, 1.15, 1, coat="#14121a", trousers="#12101a", tilt=14, arm=[(60, -90), (90, -190)], arm2=[(40, -60), (78, -170)])
    b += path("M760 340 L800 270 L830 350 Z", "#16120f") + path("M850 340 L900 280 L880 360 Z", "#16120f")
    b += "".join(path(f"M{x} {y} q-10 14 -2 28", "none", "#c8d0e0", 3, op(.4)) for x, y in ((420, 700), (520, 730), (980, 710), (1100, 740)))
    return b


def spirit_wagons():
    b = sky("grey") + hill(430, "#8a8c88", 12, 18) + vgrad(0, 520, W, 380, "#c8c4b8", "#8a8478")
    b += fence(900, 1600, 560, "#5a4a36") + b13_pyramid(1380, 560, .55, gold=False)
    b += path("M0 660 C500 640 1100 670 1600 650 L1600 900 L0 900 Z", "#a89a80") + tufts(3, 700, 900, 20, "#7a7a50")
    # a sledge with barrels, Akhilla propped by a barrel with a straw, the devil bundle in front
    b += b13_sledge(1000, 720, 1.2, 1, "")
    b += b13_barrel(920, 650, .9) + b13_barrel(1140, 650, .9, True)
    b += b13_devil_costume(1260, 640, .7, -1)
    b += akhilla(1160, 740, 1.0, -1, coat="#9a9a9a", trousers="#a8a8b0", sit=True, arm=[(30, 54), (30, 100)], tilt=-8)
    b += rect(1040, 520, 30, 10, "#d8c070", e=op(0))
    b += g(b13_sledge(0, 0, .7, 1, b13_barrel(-60, -60, .6) + b13_barrel(60, -60, .6)), 330, 640, 1.0)
    b += peasant(560, 820, 1.1, 1, arm=[(50, 40), (100, 10)]) + peasant(700, 840, 1.15, 1, coat="#6a5a50", arm=[(54, 30), (110, -10)]) + peasant(840, 830, 1.0, 1, coat="#7a6a58")
    return b


def devil_in_office():
    b = b13_chancery()
    b += rug(760, 840, 800, "#5a2a2a")
    b += b13_devil_costume(780, 820, 1.35, 1)
    b += porokhontsev(330, 800, 1.1, 1, coat="#c8b890", trousers="#d8d0b8", arm=[(50, 30), (96, -4)], chain=False)
    b += b13_gratsiansky(1000, 790, 1.1, -1, arm=[(-40, 54), (-80, 90)], tilt=-3)
    b += zakhary(620, 860, 1.4, 1, arm=[(30, 30), (60, 10)], tilt=8)
    b += b13_golova(1210, 780, 1.0, -1, arm=[(-40, 30), (-60, 10)], tilt=5)
    b += pugovkin(1380, 790, 1.0, -1) + bornovolokov(180, 800, 1.0, 1)
    return b


def stones_window():
    b = b13_chancery()
    b += rect(60, 110, 360, 400, "#1a1c24", e=op(.0))
    b += "".join(path(f"M{x} {y} l{dx} {dy} l{-dx*.5:.0f} {dy*.8:.0f} Z", "#cfe0ea", e=op(.9)) for x, y, dx, dy in ((140, 400, 30, 40), (220, 440, 24, 30), (300, 410, 18, 36), (360, 380, 26, 28)))
    # flying stones: dark blobs with streaks
    for x, y in ((460, 300), (620, 240), (540, 470), (760, 340), (900, 230)):
        b += ell(x, y, 22, 16, "#4a4440") + line(x - 100, y - 38, x - 24, y - 6, "#e8e0d0", 4, op(.5))
    b += "".join(circ(x, 650, r, "#4a4440") for x, r in ((420, 14), (520, 12), (700, 16), (900, 12)))
    b += b13_devil_costume(740, 810, 1.25, 1)
    b += rect(1236, 116, 130, 528, "#2a1a10") + b13_golova(1290, 780, .9, -1, arm=[(-30, 40), (-50, 70)], arm2=[(-20, 50), (-50, 80)], tilt=-12)
    b += porokhontsev(1100, 760, 1.1, 1, coat="#c8b890", trousers="#d8d0b8", arm=[(60, -60), (60, -150)], arm2=[(50, -50), (70, -120)], tilt=10)
    b += zakhary(560, 850, 1.4, 1, arm=[(10, 60), (20, 20)], arm2=[(10, 50), (30, 10)], tilt=-14) + b13_gratsiansky(960, 790, 1.1, -1, arm=[(-30, 20), (-58, -30)], arm2=[(-20, 40), (-40, -10)], tilt=-10)
    return b


def unmasking():
    b = b13_chancery()
    # scattered furs on the floor
    b += "".join(ell(x, y, 120, 26, c) for x, y, c in ((360, 800, "#4a3a2a"), (520, 850, "#3a2c20"), (1150, 830, "#5a4838")))
    b += rect(1090, 100, 360, 400, "#c0d0dc", e=op(.0))
    b += glow(220, 280, 360, "#fff0c0", .25)
    b += akhilla(760, 820, 1.2, 1, coat="#e0dccc", trousers="#d8d4c4", arm=[(70, -20), (110, 10)], arm2=[(30, 10), (80, -20)])
    px, py = b13_pt(760, 820, 1.2 * 1.18, 1, 112, -272 + 10)
    b += danilka(px - 10, py + 190, 1.0, -1) + g(path("M0 0 L30 -40 L20 0 Z", "#3a3028") + path("M-40 0 L-70 -36 L-52 4 Z", "#3a3028"), px - 100, 800, 1.0)
    b += rect(1190, 100, 14, 2, "#000", e=op(0))
    b += "".join(path(f"M{x} {y} l12 -26 l12 26 Z", "#16120f") for x, y in ((380, 780), (1240, 800)))
    return b


def danilka_questioned():
    b = b13_chancery()
    b += g(table(0, 0, 560, 170, "#6a4a30"), 1060, 640, 1.0) + b13_paper_ledger(1000, 640, 200, 3) + candle(1230, 640, .8)
    b += porokhontsev(1280, 770, 1.1, -1, sit=True, seat="#4a2e1c", arm=[(-30, 64), (-70, 90)])
    b += rect(260, 640, 380, 22, "#6a4a30") + rect(280, 662, 16, 100, "#4a3420") + rect(600, 662, 16, 100, "#4a3420")
    b += danilka(440, 640, 1.9, 1, ) if False else ""
    b += g(child(0, 0, 1.0, 1, "#8a8a8a", "#5a3a22", arm=[(14, 56), (20, 70)]), 450, 640, 1.9)
    b += b13_gratsiansky(740, 800, 1.1, -1, arm=[(-40, 50), (-80, 20)], arm2=[(-10, 60), (-12, 112)], tilt=-3)
    b += zakhary(180, 840, 1.35, 1, arm=[(30, 40), (60, 20)])
    b += akhilla(110, 0, 0) if False else ""
    b += akhilla(900, 860, 1.05, -1, coat="#6a6a58", trousers="#8a8a7a", arm=[(-30, 10), (-34, -40)], tilt=-5) if False else ""
    return b


def doorposts():
    b = b13_chancery()
    b += rect(880, 40, 640, 700, "#1a1210") + glow(1200, 400, 400, "#e8d8b0", .1)
    b += rect(860, 40, 30, 700, "#4a3020") + rect(1500, 40, 30, 700, "#4a3020") + rect(860, 30, 670, 30, "#4a3020")
    b += g(child(0, 0, 1.0, 1, "#7a5a3a", "#5a3a22"), 1330, 720, 1.2) if False else ""
    b += akhilla(1190, 800, 1.35, -1, coat="#7a7a6a", trousers="#8a8a7a", arm=[(-100, -50), (-150, -120)], arm2=[(60, -30), (90, -130)], tilt=-4)
    b += b13_gratsiansky(560, 790, 1.1, 1, arm=[(50, 40), (96, 10)])
    b += zakhary(400, 850, 1.4, 1, arm=[(30, 30), (60, 0)])
    b += porokhontsev(210, 780, 1.1, 1, coat="#c8b890", trousers="#d8d0b8") + b13_golova(740, 800, .95, 1)
    return b


def hospital_ward():
    b = wall("#b8b4a0", "#aaa690", "#3a2c20", 640)
    for x in (170, 1250):
        b += window(x, 140, 200, 300, ("#1a2038", "#3a4466"), rain=False, seed=3, curtain=None, garden=False)
    for i, cy in enumerate((690, 700)):
        pass
    b += rect(260, 690, 1080, 18, "#6a5a44") + rect(280, 708, 16, 140, "#4a3a28") + rect(1300, 708, 16, 140, "#4a3a28") + rect(250, 640, 1100, 52, "#9a9a90", 8)
    b += ell(330, 650, 80, 26, "#ece6d6")
    b += b13_lying(akhilla, 1240, 624, 1.0, coat="#e8e2d0", trousers="#c0c0b8")
    b += rect(250, 680, 1100, 10, "#b8b4a0", e=op(.0))
    b += "".join(rect(x, 560 - (x % 3) * 0, 150, 70, "#b4b0a0", 8, op(.0)) for x in (0,))
    b += glow(700, 420, 700, "#ffc873", .25)
    b += pugovkin(700, 850, 1.15, 1, sit=True, seat="#6a4a2a", arm=[(60, 56), (100, 70)])
    b += zakhary(430, 860, 1.4, 1, arm=[(10, 60), (14, 100)]) + b13_golova(1450, 840, 1.0, -1) + porokhontsev(1120, 860, 1.05, -1)
    return b


def confession():
    b = b13_beams("#4a4034", "#3a3228", 700)
    b += rect(980, 100, 160, 260, "#0a0c18") + circ(1060, 200, 3, "#f4efe0") + rect(970, 90, 180, 14, "#2a1a14") + line(1060, 100, 1060, 360, "#2a1a14", 8)
    b += rect(200, 720, 1000, 40, "#6a5a44", 6) + rect(220, 700, 960, 22, "#a8a49a", 8) + ell(1010, 680, 90, 22, "#ece6d6") + glow(760, 480, 700, "#ffc873", .25)
    b += candle(1330, 700, 1.2) + g(rect(-44, -80, 88, 80, "#4a3420"), 1330, 760, 1.0)
    b += akhilla(980, 760, 1.15, -1, sit=True, coat="#e8e2d0", trousers="#c0c0b8", tilt=-22, arm=[(-50, 30), (-110, 20)], arm2=[(-10, 70), (0, 110)])
    b += b13_gratsiansky(520, 820, 1.2, 1, arm=[(50, 20), (100, -20)], arm2=[(30, 80), (50, 120)])
    b += zakhary(330, 840, 1.4, 1, arm=[(20, 50), (40, 30)], arm2=[(10, 56), (30, 40)])
    b += glow(580, 520, 130, "#ffd27a", .3)
    return b


def last_night():
    b = vgrad(0, 0, W, 900, "#1a1824", "#0e0c14")
    b += rect(0, 700, W, 200, "#0c0a10") + "".join(rect(x, 0, 4, 700, "#241e2c") for x in range(0, W, 70))
    # the far bed, a huge dark shape with raised arms, golden unearthly light on the wall behind
    b += glow(560, 380, 520, "#e8b860", .45) + glow(560, 380, 280, "#fff0c0", .35)
    b += rect(200, 590, 760, 120, "#2a2430", 8) + rect(190, 560, 20, 220, "#14101a") + rect(950, 590, 20, 190, "#14101a")
    b += akhilla(700, 600, 1.0, 1, coat="#12101a", trousers="#12101a", sit=True, tilt=-10, arm=[(20, -60), (30, -140)], arm2=[(14, -50), (50, -150)])
    b += path("M80 260 L120 700 M130 200 L150 560", "none", "#08060c", 3, op(.7))
    # Zakhary in the doorway, near, frozen
    b += rect(1130, 90, 460, 810, "#0a0810") + glow(1380, 520, 400, "#ffc873", .3)
    b += rect(1110, 80, 30, 820, "#241a16") + rect(1580, 80, 20, 820, "#241a16") + rect(1110, 70, 490, 30, "#241a16")
    b += zakhary(1360, 900, 2.2, -1, arm=[(-30, -30), (-50, -90)], arm2=[(-10, -30), (-20, -90)], tilt=-6)
    b += rect(1210, 130, 200, 28, "#2a1c14", e=op(.0))
    return b


# ---------------------------------------------------------------- the master lists
_ALL = [
    ("V.9", 1, "1301_empty_house", "empty_house"),
    ("V.9", 10, "1302_plank_bed", "plank_bed"),
    ("V.9", 38, "1303_forget", "forget"),
    ("V.9", 76, "1304_selling", "selling"),
    ("V.10", 1, "1305_altar_curtain", "altar_curtain"),
    ("V.10", 9, "1306_subscription", "subscription"),
    ("V.11", 1, "1307_october_road", "october_road"),
    ("V.11", 8, "1308_eaten_bills", "eaten_bills"),
    ("V.12", 1, "1309_stoneyard", "stoneyard"),
    ("V.12", 8, "1310_cherub_crowd", "cherub_crowd"),
    ("V.12", 25, "1311_melancholy", "melancholy"),
    ("V.12", 42, "1312_dwarf_funeral", "dwarf_funeral"),
    ("V.13", 1, "1313_thaw_river", "thaw_river"),
    ("V.13", 3, "1314_night_street", "night_street"),
    ("V.14", 1, "1315_cemetery_gate", "cemetery_gate"),
    ("V.15", 1, "1316_devil_struggle", "devil_struggle"),
    ("V.15", 5, "1317_spirit_wagons", "spirit_wagons"),
    ("V.16", 1, "1318_devil_in_office", "devil_in_office"),
    ("V.16", 11, "1319_stones_window", "stones_window"),
    ("V.17", 1, "1320_unmasking", "unmasking"),
    ("V.18", 1, "1321_danilka_questioned", "danilka_questioned"),
    ("V.18", 15, "1322_doorposts", "doorposts"),
    ("V.19", 1, "1323_hospital_ward", "hospital_ward"),
    ("V.19", 20, "1324_confession", "confession"),
    ("V.19", 31, "1325_last_night", "last_night"),
    ("V.20", 1, "1326_easter_graves", "easter_graves"),
]
_NOPPL = {"empty_house", "october_road", "stoneyard", "night_street", "easter_graves"}
SCENES_13 = [(p, n, nm, getattr(HK, f) if f in _NOPPL else globals()[f]) for p, n, nm, f in _ALL if (f not in _NOPPL) or HK is not None]

PART_ART_13 = {"V.9": "1302_plank_bed", "V.10": "1305_altar_curtain", "V.11": "1308_eaten_bills", "V.12": "1310_cherub_crowd", "V.13": "1313_thaw_river",
               "V.14": "1315_cemetery_gate", "V.15": "1317_spirit_wagons", "V.16": "1318_devil_in_office", "V.17": "1320_unmasking", "V.18": "1321_danilka_questioned",
               "V.19": "1324_confession", "V.20": "1326_easter_graves"}

FIGURES_13 = [
    {"part": "V.9", "after": 17, "art": "1302_plank_bed", "caption": "Akhilla lies in the dark closet: wounded by the death of the archpriest", "caption_ru": "Ахилла лежит в тёмном чуланчике: уязвлён кончиной протопопа"},
    {"part": "V.10", "after": 2, "art": "1305_altar_curtain", "caption": "Ears to the altar curtain: Akhilla and Zakhary listen to the new archpriest", "caption_ru": "Ухо к завесе: Ахилла и Захария слушают нового протопопа"},
    {"part": "V.11", "after": 18, "art": "1308_eaten_bills", "caption": "I ate them! Akhilla and the flatbread with the banknote", "caption_ru": "Я их съел! Ахилла и лепёшка с ассигнацией"},
    {"part": "V.12", "after": 9, "art": "1310_cherub_crowd", "caption": "The pyramid for Savely comes to town on nine sledges", "caption_ru": "Пирамида для Савелия приехала в город на девяти санях"},
    {"part": "V.12", "after": 44, "art": "1312_dwarf_funeral", "caption": "The last burial of the dwarf Nikolai Afanasyevich", "caption_ru": "Похороны карлика Николая Афанасьевича"},
    {"part": "V.14", "after": 4, "art": "1315_cemetery_gate", "caption": "Night at the cemetery trench", "caption_ru": "Ночью у кладбищенского рва"},
    {"part": "V.15", "after": 6, "art": "1317_spirit_wagons", "caption": "The carters pull the deacon and the 'devil' out of the ditch", "caption_ru": "Обозчики вытаскивают дьякона и «черта» изо рва"},
    {"part": "V.16", "after": 2, "art": "1318_devil_in_office", "caption": "The gentry of Starogorod over the shivering devil", "caption_ru": "Старогородская аристократия над дрожащим чертом"},
    {"part": "V.17", "after": 4, "art": "1320_unmasking", "caption": "Strip, and show who you are", "caption_ru": "Раздевайся и покажи, кто ты такой"},
    {"part": "V.19", "after": 23, "art": "1324_confession", "caption": "Forgive me, for Christ's sake", "caption_ru": "Простите меня, Христа ради"},
    {"part": "V.20", "after": 3, "art": "1326_easter_graves", "caption": "Easter morning at the old cemetery", "caption_ru": "Светлое утро на старом кладбище"},
]

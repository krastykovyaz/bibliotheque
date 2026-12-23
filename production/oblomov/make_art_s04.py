#!/usr/bin/env python3
"""Oblomov, segment 04 (2.VI-2.XII): eight illustrations."""
import os, json, sys, math
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import artlib
from artlib import *
from chars import *

def birch(x, base, h, seed=1, leaf=("#6f9a48", "#82ad54", "#5c8a3e")):
    r = R(seed)
    b = path(f"M{x-h*.03:.0f} {base} L{x-h*.018:.0f} {base-h*.8:.0f} L{x+h*.018:.0f} {base-h*.8:.0f} L{x+h*.03:.0f} {base} Z", "#e9e5da")
    for i in range(6):
        yy = base - h * (.1 + i * .12)
        b += rect(x - h * .026, yy, h * .052, h * .018, "#2c2a28", 0, op(.7))
    for _ in range(18):
        b += ell(x + r.uniform(-.2, .2) * h, base - h * .82 + r.uniform(-.2, .12) * h, r.uniform(.07, .12) * h, r.uniform(.05, .09) * h, r.choice(leaf), op(.92))
    return b

def fir(x, base, h, col="#23402f"):
    b = rect(x - 6, base - h * .15, 12, h * .15, "#3a2a1c")
    for i in range(5):
        w = h * (.34 - i * .05)
        yy = base - h * .1 - i * h * .18
        b += path(f"M{x-w:.0f} {yy:.0f} L{x:.0f} {yy-h*.3:.0f} L{x+w:.0f} {yy:.0f} Z", col)
    return b

def lilac(x, base, s=1.0, col="#a07cc0", dead=False, seed=3):
    r = R(seed)
    b = ""
    for _ in range(14):
        b += ell(x + r.uniform(-90, 90) * s, base - r.uniform(40, 170) * s, r.uniform(34, 56) * s, r.uniform(28, 44) * s, r.choice(["#3f6a3a", "#4e7a40", "#375a34"]))
    cols = ["#8a7a5a", "#9a8460", "#7a6a50"] if dead else [col, "#b894d4", "#8e68b0"]
    for _ in range(16):
        px, py = x + r.uniform(-100, 100) * s, base - r.uniform(70, 190) * s
        b += path(f"M{px:.0f} {py:.0f} q{6*s:.0f} {26*s:.0f} 0 {52*s:.0f} q{-10*s:.0f} {-26*s:.0f} 0 {-52*s:.0f}", r.choice(cols), None, 0)
        b += ell(px, py + 24 * s, 12 * s, 28 * s, r.choice(cols))
    return b

def lilac_sprig(x, y, s=1.0, rot=0, dead=False):
    c = ["#8a7a5a", "#9a8460"] if dead else ["#a07cc0", "#b894d4"]
    b = path("M0 0 L60 -26", "none", "#3f6a3a", 5) + ell(30, -26, 22, 9, "#4e7a40") + ell(44, -6, 20, 8, "#4e7a40")
    b += ell(72, -34, 14, 24, c[0]) + ell(88, -28, 11, 20, c[1]) + ell(60, -44, 11, 20, c[1])
    return g(b, x, y, s, 1, f'transform-origin="0 0"') if False else g(b, x, y, s)

def lilies(x, y, s=1.0):
    b = ""
    for dx, dh in ((0, 40), (10, 52), (20, 34)):
        b += path(f"M{dx} 0 Q{dx+8} {-dh*.7:.0f} {dx+14} {-dh}", "none", "#4e7a40", 3)
        for k in range(4):
            b += circ(dx + 12 + k * 1.5, -dh + 6 + k * 8 + 4, 3.6, "#f6f3ea")
    b += ell(-6, 0, 22, 8, "#4e7a40") + ell(30, 0, 22, 8, "#3f6a3a")
    return g(b, x, y, s)

def park_ground(y0, c1="#6a9a48", c2="#3f6a34", seed=4):
    b = vgrad(0, y0, W, H - y0, c1, c2)
    b += tufts(seed, y0 + 20, H, 60, "#2f5a2c")
    return b

def sandpath(pts_y=(560, 900), col="#c9b484"):
    return path(f"M560 {pts_y[0]} L1040 {pts_y[0]} L1500 {pts_y[1]} L100 {pts_y[1]} Z", col) + path(f"M600 {pts_y[0]+6} L1000 {pts_y[0]+6} L1380 {pts_y[1]} L220 {pts_y[1]} Z", "#d8c696", None, 0, op(.5))

def bench(x, y, w=240, col="#6a4a2c"):
    return rect(x, y - 96, w, 16, col, 5) + rect(x, y - 150, w, 12, col, 4) + rect(x + 10, y - 150, 10, 150, "#3a281a") + rect(x + w - 20, y - 150, 10, 150, "#3a281a") + rect(x + 8, y - 80, 12, 80, "#3a281a") + rect(x + w - 20, y - 80, 12, 80, "#3a281a")

# 1 ------------------------------------------------ 2.VI: the lilac and the lilies in the side alley
def lilies_alley():
    b = vgrad(0, 0, W, 560, "#bcd8e8", "#e6ead8", "#f0e6c8")
    b += glow(1150, 140, 380, "#fff2c0", .5)
    b += hill(470, "#7aa05a", 3, 22) + hill(520, "#5f8c48", 5, 18)
    for i, (x, h) in enumerate(((100, 560), (330, 520), (1250, 580), (1480, 540))):
        b += birch(x, 580, h, 10 + i)
    b += park_ground(540, "#78a850", "#3d6a32")
    b += sandpath((560, 900))
    b += lilac(190, 650, 1.5, seed=5) + lilac(1430, 640, 1.5, seed=6)
    b += birch(760, 570, 360, 21) + birch(900, 570, 300, 22)
    b += lilies(300, 840, 1.6) + lilies(1190, 820, 1.4) + lilies(1020, 870, 1.2)
    b += olga(600, 820, 1.75, 1, arm=[(26, 34), (34, -30)])
    b += lilac_sprig(668, 464, 1.0)
    b += oblomov_town(1000, 850, 1.75, -1, arm=[(-4, 70), (-18, 150)], tilt=4)
    b += lilies(930, 850, 1.1)
    return b

# 2 ------------------------------------------------ 2.VII: Oblomov before the mirror, the happy morning
def mirror_room():
    b = wall("#d9cba6", "#c7b88e", "#6a4a30", 640)
    b += window(140, 130, 320, 380, ("#bfe0f0", "#f4efd8"), rain=False, curtain="#a58a8a", garden=True)
    b += glow(300, 330, 460, "#fff0b8", .5)
    b += path("M140 510 L460 510 L860 880 L-100 880 Z", "#fff0b8", None, 0, op(.16))
    # the mirror
    b += rect(1020, 120, 340, 480, "#b58a42", 14) + rect(1040, 140, 300, 440, "#aebcc0", 6) + path("M1040 140 L1340 140 L1040 420 Z", "#d6e2e4", None, 0, op(.35))
    b += rect(1010, 600, 360, 18, "#8a6a30", 4) + rect(1060, 618, 260, 20, "#6a4a28", 4)
    # reflection of his face (small, simple)
    b += circ(1190, 330, 62, SKIN) + path("M1130 300 Q1190 230 1250 300 Q1230 270 1190 268 Q1150 270 1130 300 Z", "#3a2a22") + circ(1170, 332, 4, INK) + circ(1210, 332, 4, INK) + path("M1170 366 Q1190 378 1210 366", "none", "#8a4a40", 4)
    b += path("M1090 560 Q1190 400 1290 560 Z", "#7a3a3e")
    # sofa and table with a lilac glass
    b += rect(520, 470, 300, 140, "#4a5a4a", 18) + rect(500, 560, 340, 100, "#5b6c5a", 18) + rect(510, 660, 14, 30, "#2a1a14") + rect(816, 660, 14, 30, "#2a1a14")
    b += table(250, 700, 280, 150)
    b += rect(220, 654, 30, 46, "#dfeaf0", 5) + path("M235 656 q-26 -20 -30 -36 M235 656 q20 -24 34 -30", "none", "#4e7a40", 5) + ell(206, 620, 12, 20, "#a07cc0") + ell(268, 628, 12, 20, "#b894d4")
    b += oblomov(850, 840, 1.9, 1, arm=[(10, 70), (60, 20)], arm2=[(-14, 56), (-10, 100)])
    return b

# 3 ------------------------------------------------ 2.VIII: Zakhar drags out the suitcase
def suitcase_room():
    b = wall("#8a7658", "#7a664a", "#3a251c", 640)
    b += window(1100, 150, 300, 340, ("#33405a", "#6a5a6a"), rain=False, curtain="#6e2a34", garden=False)
    b += circ(1250, 260, 26, "#f4efd6", op(.8))
    # sofa
    b += rect(230, 470, 330, 130, "#6a4a3a", 18) + rect(210, 570, 370, 90, "#7a5a46", 18)
    b += table(900, 650, 320, 150, "#d8c8a0") + plate(860, 636, "#b8602c", .8) + cup(960, 640, .9)
    b += lamp(790, 622, .8)
    b += oblomov(430, 800, 1.9, 1, sit=True, arm=[(20, 62), (60, 90)], arm2=[(-4, 56), (20, 96)], seat="#4a301c")
    # suitcase and bag
    b += rect(1010, 770, 240, 110, "#7a4a28", 10) + rect(1010, 800, 240, 14, "#4a2a18") + circ(1130, 826, 10, GOLD) + path("M1100 770 q30 -34 60 0", "none", "#3a2010", 8)
    b += ell(1300, 860, 70, 40, "#8a7a5a")
    b += zakhar(1130, 740, 1.75, -1, arm=[(-30, 56), (-60, 130)], arm2=[(10, 70), (-20, 120)])
    b += glow(790, 520, 420, "#ffc873", .3)
    return b

# 4 ------------------------------------------------ 2.VIII: "Colour of life, and my vexation"
def lilac_gift():
    b = vgrad(0, 0, W, 600, "#a9cbe0", "#e8e6d0", "#f4e2b4")
    b += glow(300, 200, 400, "#fff0b0", .5)
    b += hill(580, "#6f9a4c", 7, 18)
    b += rect(0, 560, W, 340, "#73a04c") + vgrad(0, 560, W, 340, "#78a850", "#355f2e") + tufts(8, 580, 900, 70, "#2f5a2c")
    b += path("M700 580 L900 580 L1200 900 L300 900 Z", "#d2bc8a")
    for i, x in enumerate((60, 260, 480, 1130, 1360, 1530)):
        b += birch(x, 650 + (i % 2) * 40, 640 - (i % 3) * 40, 40 + i)
    b += lilac(1250, 760, 1.2, seed=9) + lilac(150, 780, 1.0, seed=10)
    # basket and embroidery
    b += ell(980, 880, 62, 14, "#000", op(.2)) + path("M930 880 L940 820 L1030 820 L1040 880 Z", "#a5783c") + path("M936 822 Q985 770 1034 822", "none", "#8a5a2c", 6) + rect(950, 810, 70, 10, "#e8d6e0")
    b += olga(650, 880, 2.2, 1, arm=[(30, 40), (70, 30)], arm2=[(10, 90), (0, 130)])
    b += lilac_sprig(800, 392, 1.5)
    b += oblomov_town(1120, 890, 2.2, -1, arm=[(-30, 60), (-60, 20)], arm2=[(-6, 90), (4, 138)], tilt=-3)
    # parasol on her arm
    b += path("M610 640 Q650 520 760 600 Z", "#efe9dc") + line(610, 640, 640, 840, "#6a4a2c", 5)
    return b

# 5 ------------------------------------------------ 2.IX: on the bench on the hill, "I love, I love, I love"
def hill_bench():
    b = vgrad(0, 0, W, 620, "#4a5a8a", "#d88a6a", "#f6c88a")
    b += glow(900, 520, 560, "#ffd890", .6) + circ(900, 540, 66, "#fff0c0", op(.9))
    b += hill(520, "#8a6a68", 11, 26) + hill(570, "#5e5060", 12, 22)
    for x, h in ((1250, 280), (1340, 340), (1430, 260), (1530, 320)):
        b += fir(x, 640, h, "#1d3228")
    b += ell(500, 620, 260, 22, "#e6b09a", op(.6)) + ell(560, 626, 180, 12, "#f3d0a8", op(.5))   # the lake / mist in the valley
    b += rect(0, 640, W, 260, "#3c5638") + vgrad(0, 640, W, 260, "#4a6a3e", "#1f3322") + tufts(13, 660, 900, 60, "#2a4a2a")
    b += birch(150, 700, 600, 31, ("#5a7a40", "#6a8a4a", "#4a6a38")) + birch(1480, 760, 500, 32, ("#5a7a40", "#6a8a4a", "#4a6a38"))
    b += bench(700, 840, 360)
    b += oblomov_town(960, 840, 1.7, -1, sit=True, arm=[(-4, 60), (-30, 100)], arm2=[(10, 70), (0, 110)])
    b += olga(600, 850, 1.75, 1, arm=[(18, 62), (40, 100)], arm2=[(-8, 60), (-20, 100)], tilt=-3)
    b += rect(0, 0, W, H, "#ff8a40", 0, op(.05))
    return b

# 6 ------------------------------------------------ 2.X: the night, the letter
def night_letter():
    b = wall("#4a4658", "#3e3a4c", "#2a1c16", 640)
    b += window(1150, 120, 280, 380, ("#10162a", "#28304a"), rain=False, curtain="#4a2a34", garden=False)
    b += circ(1330, 230, 30, "#e8ecf4") + circ(1342, 224, 28, "#10162a") + "".join(circ(1180 + i * 53 % 230, 160 + i * 41 % 180, 2, "#f0f0ff") for i in range(9))
    b += table(660, 640, 520, 180, "#5a3a28")
    # paper, inkwell, pen
    b += path("M520 618 L760 614 L780 656 L540 664 Z", "#efe9dc") + "".join(line(550 + i * 6, 628 + i * 7, 740 + i * 4, 625 + i * 7, "#6a6a70", 2, op(.7)) for i in range(4))
    b += rect(800, 610, 26, 30, "#1c1c24", 5) + line(810, 612, 880, 540, "#e8e0d0", 3)
    b += candle(930, 640, 1.3)
    b += oblomov(500, 860, 2.0, 1, sit=True, seat="#4a301c", arm=[(20, 56), (74, 96)], arm2=[(-4, 54), (20, 96)], tilt=6)
    # the sofa with the dressing gown thrown behind
    b += rect(60, 480, 220, 130, "#3a3a4a", 14) + path("M80 470 C120 520 160 600 120 650 L200 650 C220 580 210 520 180 470 Z", "#6a2a30")
    b += glow(930, 560, 460, "#ffc873", .38)
    return b

# 7 ------------------------------------------------ 2.X: "Never!" the faded lilac
def never_alley():
    b = vgrad(0, 0, W, 600, "#6a7488", "#a8a8a8", "#c8baa0")
    b += ell(400, 150, 420, 80, "#4a5268", op(.6)) + ell(1200, 100, 400, 70, "#58607a", op(.5))
    b += hill(500, "#5a7248", 14, 20)
    b += rect(0, 560, W, 340, "#5c7a48") + vgrad(0, 560, W, 340, "#6a8a54", "#2f4a2c") + tufts(15, 580, 900, 60, "#2a4a2a")
    b += path("M640 560 L960 560 L1300 900 L260 900 Z", "#b8a67c")
    for i, x in enumerate((90, 330, 1270, 1500)):
        b += birch(x, 620 + 20 * (i % 2), 600, 50 + i, ("#5a7a40", "#6a8a4a", "#4a6a38"))
    b += lilac(160, 790, 1.5, dead=True, seed=16) + lilac(1480, 790, 1.5, dead=True, seed=17)
    b += olga(1130, 860, 2.15, -1, arm=[(-30, 40), (-90, 40)], arm2=[(0, 90), (10, 130)])
    b += line(1050, 560, 800, 540, "#2a2430", 5) + path("M740 548 Q820 470 900 548 Z", "#3a2f44") if False else ""
    b += path("M1335 410 L860 450", "none", "#3a2f44", 7) + path("M860 450 L760 462 L830 424 Z", "#3a2f44")
    b += oblomov_town(520, 880, 2.15, 1, arm=[(0, 76), (-8, 150)], arm2=[(-6, 82), (-4, 140)], tilt=-8)
    b += lilac_sprig(430, 700, .9, 0, True)
    return b

# 8 ------------------------------------------------ 2.XII: she runs up the hill, he follows
def hill_chase():
    b = vgrad(0, 0, W, 600, "#79b8e0", "#c8e2ea", "#f6efcf")
    b += ell(300, 130, 220, 40, "#fff", op(.7)) + ell(1050, 90, 260, 36, "#fff", op(.6)) + ell(1300, 200, 180, 28, "#fff", op(.5))
    b += hill(390, "#6f9a58", 21, 16) + hill(450, "#5a8a46", 22, 20)
    for x, h in ((1100, 330), (1190, 400), (1290, 300), (1390, 380), (1480, 320)):
        b += fir(x, 450, h, "#25432e")
    b += path("M-100 900 L-100 560 C200 470 600 440 1000 430 L1800 440 L1800 900 Z", "#7cac56") + vgrad(0, 520, W, 380, "#7cac56", "#3c6a34")
    b += tufts(23, 480, 900, 80, "#2f5a2c")
    b += path("M300 900 C500 760 700 600 1000 450", "none", "#d2bc8a", 70, op(.8))
    for i, (x, y) in enumerate(((120, 780), (460, 860), (1240, 760), (1450, 830), (1000, 700))):
        b += lilies(x, y, .9) if i % 2 else ""
    # Olga at the top, light and small
    b += olga(1010, 470, .78, -1, arm=[(-14, 40), (-40, 24)], arm2=[(6, 56), (20, 70)])
    b += ell(1010, 468, 24, 5, "#000", op(.2))
    b += oblomov_town(520, 870, 1.55, 1, arm=[(30, 50), (80, 20)], arm2=[(-30, 60), (-50, 110)], tilt=-4)
    b += ell(520, 866, 44, 8, "#000", op(.25))
    return b

ITEMS = [
 dict(name="s04_lilies_alley", fn=lilies_alley, part="2.VI", para=73, alt="Olga smells a sprig of lilac in a sunny park alley while Oblomov bends to pick lilies of the valley for her.",
      focus=[[0.5, 0.55], [0.38, 0.5], [0.62, 0.7]], fx=None, fig={"caption": "Lilac and lilies of the valley", "caption_ru": "Сирень и ландыши"}, art_part=False),
 dict(name="s04_mirror_dacha", fn=mirror_room, part="2.VII", para=68, alt="In the sunny dacha room Oblomov studies himself in a gilt mirror, a glass of lilac on the table by the window.",
      focus=[[0.5, 0.5], [0.75, 0.4], [0.2, 0.7]], fx=None, fig={"caption": "Oblomov before the mirror", "caption_ru": "Обломов перед зеркалом"}, art_part=False),
 dict(name="s04_zakhar_suitcase", fn=suitcase_room, part="2.VIII", para=106, alt="By lamplight Zakhar drags a battered suitcase into the room while Oblomov sits on the sofa and frowns.",
      focus=[[0.5, 0.6], [0.72, 0.85], [0.27, 0.65]], fx="flicker", fig=None, art_part=False),
 dict(name="s04_lilac_branch", fn=lilac_gift, part="2.VIII", para=220, alt="Olga gives Oblomov a lilac branch on a birch-grove path, her parasol on her arm and a work basket at her feet.",
      focus=[[0.5, 0.55], [0.5, 0.45], [0.7, 0.55]], fx="leaves", fig={"caption": "The sprig of lilac", "caption_ru": "Ветка сирени"}, art_part=False),
 dict(name="s04_hill_bench", fn=hill_bench, part="2.IX", para=116, alt="At sunset on a hillside bench Olga stands and Oblomov sits, with fir trees and a misty valley below.",
      focus=[[0.5, 0.6], [0.55, 0.9], [0.55, 0.35]], fx=None, fig={"caption": "Sunset on the hill", "caption_ru": "Закат на горе"}, art_part=False),
 dict(name="s04_night_letter", fn=night_letter, part="2.X", para=16, alt="At night Oblomov sits writing a letter by one candle, the moon in the window and the sofa behind him.",
      focus=[[0.45, 0.65], [0.58, 0.7], [0.85, 0.3]], fx="flicker", fig=None, art_part=False),
 dict(name="s04_never_alley", fn=never_alley, part="2.X", para=205, alt="Olga holds her parasol out between them and says never; Oblomov shrinks back among the faded lilac bushes under a grey sky.",
      focus=[[0.5, 0.6], [0.7, 0.65], [0.33, 0.65]], fx=None, fig={"caption": "Never!", "caption_ru": "Никогда!"}, art_part=False),
 dict(name="s04_hill_chase", fn=hill_chase, part="2.XII", para=1, alt="Olga runs lightly up a green hill toward a fir wood and laughs while Oblomov toils after her in the bright sun.",
      focus=[[0.5, 0.55], [0.63, 0.5], [0.33, 0.85]], fx=None, fig={"caption": "She runs up the hill", "caption_ru": "Она бежит на гору"}, art_part=False),
]
if __name__ == "__main__":
    meta = [{k: v for k, v in it.items() if k != "fn"} for it in ITEMS]
    for it in ITEMS: artlib._ids[0] = 0; open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
    json.dump(meta, open("art_meta_s04.json", "w"), ensure_ascii=False, indent=1)

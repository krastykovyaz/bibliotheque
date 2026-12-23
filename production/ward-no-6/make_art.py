#!/usr/bin/env python3
"""The illustrations of Ward No. 6: art/*.svg (1600x900) and the two covers (3000x3000). See art_base.py for the people. Run in this folder:
it writes art/*.svg (render.py makes the PNGs). The beating of Gromov and Ragin and Ragin's death are never drawn: only a barred door, a net of moon-shadow, a herd of deer."""
import math, os, sys
import artlib
from art_base import *

DAY = ("#a8bccc", "#e4e2d4")


def yard_sky(h=520, dusk=False):
    return vgrad(0, 0, W, h, "#6a78a8", "#e8a878", "#f6d890") if dusk else vgrad(0, 0, W, h, "#b4c8d8", "#ecebe0")


# ================================================================ chapter I
def annex_yard():
    b = yard_sky(560) + hill(560, "#7a8a68", 3, 18) + vgrad(0, 560, W, 340, "#6a7a54", "#3e4a34") + fence_nails(0, 1600, 470, 150)
    b += burdock(5, 0, 1600, 640, 870, 46) + annex(800, 700, 1.5) + tufts(7, 700, 880, 40, "#2e4a2c") + burdock(9, 0, 1600, 760, 900, 24)
    b += "".join(path(f"M{x} {y} q8 -22 6 -40", "none", "#6a4a8a", 3) + circ(x + 6, y - 42, 6, "#b868b8") for x, y in ((220, 760), (1300, 770), (1450, 830), (120, 840)))
    b += path("M800 900 C780 820 860 780 800 720", "none", "#8a7a5a", 26, op(.6))
    return b


def ward_inside():
    b = ward() + sorter(300, 790, 1.3, 1, sit=False, arm=[(14, 60), (30, 90)]) + peasant(940, 800, 1.2, -1) + gromov(1160, 880, 1.45, -1, arm=[(-14, 60), (-20, 100)]) + moiseika(640, 880, 1.3, 1, arm=[(14, 60), (40, 40)])
    b += rect(0, 0, W, H, "#000", e=op(.08)) + nikita(120, 900, 1.35, 1, arm=[(14, 60), (30, 90)]) + pipe(190, 560, 1.0)
    return b


def gromov_ward():
    b = ward(night=True, moonwin=True, beds=False) + glow(1270, 270, 520, "#fff0c0", .15) + cot(300, 820, 1.2, "#7a7a84") + cot(660, 810, 1.1, "#6a6a74")
    b += gromov(900, 900, 1.9, 1, tilt=-8, arm=[(30, 40), (70, 20)], arm2=[(10, 70), (50, 90)])
    b += path("M1290 590 L1540 880 L1000 900 Z", "#d8e4f4", e=op(.07)) + "".join(rect(1130 + (i + 1) * 280 / 5 - 4, 640 + i * 0, 8, 0, "#000") for i in range(0))
    return b


def gromov_youth():
    b = vgrad(0, 0, W, 560, "#7a8ab0", "#d8c0a0") + rect(0, 560, W, 340, "#4a4038") + town_house(280, 640, 1.5, "#bfae8e", "#6a4034", floors=2) + town_house(1230, 640, 1.4, "#d0c2a0", "#5a3a34", floors=2)
    b += rect(700, 300, 320, 340, "#cfc4a8") + path("M680 304 L860 200 L1040 304 Z", "#6a4034") + rect(790, 440, 140, 200, "#4a3428") + rect(740, 340, 56, 70, "#e8d8a0") + rect(924, 340, 56, 70, "#e8d8a0")
    b += gromov(550, 880, 1.6, 1, coat="#2a2a36", arm=[(14, 60), (30, 90)]) + man(1100, 880, 1.5, -1, coat="#3a2a2a", hair="#8a8a86", style="bald", arm=[(14, 60), (30, 90)])
    b += paperlet(930, 700, 90, 60, -8) + "".join(path(f"M{x} {y} q9 -12 18 0", "none", "#2a2a30", 3, op(.5)) for x, y in ((400, 120), (900, 160), (1300, 100)))
    return b


def gromov_convicts():
    b = vgrad(0, 0, W, 500, "#8a8a92", "#bcbab2") + rect(0, 500, W, 400, "#5a5048") + vgrad(0, 640, W, 260, "#4a4038", "#2e2822") + "".join(ell(x, 800 + (x % 90), 130, 18, "#3a322a", op(.8)) for x in range(100, 1600, 280))
    b += rect(0, 330, 420, 230, "#8a7a6a") + rect(1240, 320, 360, 250, "#7a6a5a") + "".join(rect(x, 400, 50, 70, "#2a2a30") for x in (40, 150, 290)) + rect(1300, 400, 54, 64, "#2a2a30")
    for x, flip in ((560, 1), (760, 1)):
        b += man(x, 880, 1.45, flip, coat="#6a6a62", hair="#2a2a2a", style="short", arm=[(14, 60), (30, 90)], trousers="#4a4a46") + path(f"M{x - 30} 860 l60 0", "none", "#2a2a2a", 8)
    b += "".join(man(x, 860, 1.25, fl, coat="#2c3a3c", hair="#222", style="short", arm=[(24, 50), (60, 20)]) + line(x + 20, 640, x + 60, 450, "#3a3a3a", 7) for x, fl in ((430, 1), (900, -1), (990, -1), (1070, -1)))
    b += gromov(1330, 905, 1.6, -1, coat="#4a3a3a", tilt=6, arm=[(-14, 60), (-30, 90)])
    b += "".join(line(x, 100, x + 10, 140, "#cfd4dc", 2, op(.5)) for x in range(40, 1600, 90))
    return b


def gromov_fear():
    b = room("#6a6050", "#5c5242", lit=False, night=True, seed=31, rugcol="#3a2a2a", curtain="#3a2a32") + rect(0, 0, W, H, "#0a0a14", e=op(.35))
    b += table(500, 640, 360, 150, "#5a4630") + lamp(500, 640, .8, "#c8603c", halo=False) + gromov(1000, 880, 1.7, -1, coat="#3a3a48", tilt=-6, arm=[(-10, 60), (-30, 40)], arm2=[(-8, 62), (-20, 80)])
    b += path("M1210 150 L1380 200 L1390 440 L1210 440 Z", "#14141c") + g(man(0, 0, 1, 1, coat="#101018", hair=DARK, style="short"), 1300, 440, .75) + g(man(0, 0, 1, 1, coat="#101018", hair=DARK, style="short"), 1370, 440, .7)
    return b


def gromov_runs():
    b = yard_sky(480, True) + vgrad(0, 480, W, 420, "#5a6048", "#3a4030") + "".join(town_house(x, 520, .8, "#a89c84", "#5a3a34") for x in (180, 520, 1250)) + rect(0, 760, W, 140, "#6a5a48") + vgrad(0, 760, W, 140, "#6a5a48", "#3a3028")
    b += gromov(760, 890, 1.75, 1, coat="#2a2a30", tilt=14, arm=[(40, 40), (90, 20)], arm2=[(-10, 60), (-60, 50)]) + pug(1000, 890, 1.0, -1) + pug(1120, 895, .9, -1) + pug(240, 890, 1.0, 1)
    b += "".join(line(x, y, x - 60, y, "#f0e8d8", 4, op(.5)) for x, y in ((540, 700), (560, 760), (520, 820)))
    b += g(man(0, 0, 1, -1, coat="#4a3a2a", hair="#6a5a4a", style="short", arm=[(-40, 40), (-70, 10)]), 1400, 860, 1.1) + g(man(0, 0, 1, 1, coat="#3a3a30", hair="#222", style="short"), 140, 800, 1.0)
    return b


def sorter_medal():
    b = ward() + sorter(780, 905, 2.0, -1, arm=[(-14, 50), (-30, 70)], arm2=[(10, 70), (20, 100)]) + glow(660, 430, 100, "#ffe080", .5)
    b += g(path("M0 0 L-20 -50 L20 -50 Z", "#d8d8e8") + circ(0, 10, 28, "#e8c040") + circ(0, 10, 18, "#c8342c") + path("M-8 -6 l8 -12 l8 12 Z", "#fff"), 640, 460, 1.0)
    b += gromov(1200, 900, 1.5, -1, arm=[(-14, 60), (-30, 90)]) + cot(330, 820, 1.2) + bars(130, 150, 200, 280, DAY, 3)
    return b


# ================================================================ chapter V - VI
def ragin_portrait():
    b = wall("#b8b098", "#aaa28a", "#5a4a3a", 650) + rect(0, 0, W, 70, "#5a4a3a") + rect(0, 560, W, 30, "#00000020")
    b += "".join(rect(x, 140, 150, 440, "#cfc4a8", 4) + rect(x + 14, 154, 122, 412, "#c0b498") for x in (60, 1390)) + rect(500, 120, 600, 520, "#d4cdb8") + rect(500, 100, 600, 24, "#7a6a54")
    b += rect(620, 640, 360, 8, "#00000030") + ragin(800, 900, 2.0, 1, arm=[(10, 70), (20, 110)], arm2=[(-6, 70), (-8, 110)], tilt=3)
    b += sergei(1380, 880, 1.25, -1, arm=[(-10, 60), (-30, 70)]) + dariushka(220, 880, 1.2, 1)
    return b


def hospital_squalor():
    b = wall("#8a8a74", "#7a7a66", "#4a4036", 600) + rect(0, 0, W, 60, "#2e2824")
    b += "".join(cot(x, 790, .95, c) for x, c in ((260, "#7a6a6a"), (720, "#6a6a72"), (1180, "#7a7a6a")))
    b += peasant(260, 780, .9, 1, sit=False) + dariushka(1180, 820, .9, -1, dress="#6a6a62") + "".join(ell(x, y, 12, 5, "#2a2018") + line(x - 14, y, x - 24, y - 8, "#2a2018", 2) for x, y in ((600, 880), (1000, 860), (1420, 890), (140, 860)))
    b += nikita(960, 900, 1.35, -1, coat="#5a5a48") + "".join(ell(x, 840 + (x % 30), 30, 8, "#3a2e26", op(.6)) for x in (400, 840, 1300))
    return b


def ragin_reception():
    b = wall("#b8b098", "#aaa28a", "#5a4a3a", 640) + rect(600, 150, 400, 300, "#cfc4a8") + desk(800, 560, 520) + paperlet(700, 540, 90, 50, 4)
    b += ragin(790, 880, 1.75, 1, sit=False, tilt=8, arm=[(20, 70), (30, 40)], arm2=[(20, 80), (60, 70)]) + sergei(1120, 880, 1.35, -1, arm=[(-10, 60), (-20, 80)])
    for i, (x, fl) in enumerate(((240, 1), (380, 1), (1330, -1), (1450, -1))):
        b += man(x, 890, 1.15, fl, coat="#6a5a4a", hair="#2a2a2a", style="short", arm=[(14, 60), (20, 90)]) if i % 2 == 0 else woman(x, 890, 1.15, fl, dress="#8a6a5a", hair="#5a4a3a", style="scarf")
    b += rect(120, 580, 24, 40, "#c8c0a8")
    return b


def hospital_corridor():
    b = vgrad(0, 0, W, H, "#8a8a78", "#4a4438") + path("M0 0 L520 230 L1080 230 L1600 0 Z", "#a8a690") + path("M0 900 L520 640 L1080 640 L1600 900 Z", "#5a4e40") + rect(520, 230, 560, 410, "#b8b49e")
    b += "".join(rect(x, 240, 120, 380, "#7a6a54", 3) + rect(x + 14, 256, 92, 350, "#6a5a46") for x in (60,)) + rect(640, 300, 320, 340, "#cfc8b0", 2) + glow(800, 420, 300, "#fff8d8", .35)
    b += icon_corner(1360, 700, 1.7) + "".join(line(1210 + i * 8, 600, 1210 + i * 8, 700, "#d8d4c4", 2) for i in range(3))
    b += sergei(560, 900, 1.9, 1, arm=[(30, 50), (60, 30)]) + "".join(woman(x, 790, .95, 1, dress="#6a5a5a", hair="#5a4a3a", style="scarf") for x in (880,)) + man(1010, 780, .95, 1, coat="#5a5a52", hair="#3a3a3a", style="short")
    b += man(740, 760, .9, 1, coat=GOWN2, hair="#5a4a3a", style="short", arm=[(10, 60), (20, 90)])
    return b


def ragin_study():
    b = study() + desk(800, 640, 900) + green_lamp(1000, 640, 1.1) + decanter(540, 640, 1.2) + ell(640, 626, 22, 7, "#8a9a50") + rect(740, 620, 150, 18, "#e8e0cc", 2)
    b += ragin(760, 900, 1.85, 1, sit=True, tilt=14, seat="#4a2e1c", arm=[(40, 70), (80, 100)], arm2=[(20, 80), (60, 110)])
    b += books(1130, 650, 4, 9, 300)
    return b


def postmaster_arrives():
    b = room("#7a6a50", "#6c5c44", lit=True, night=True, seed=61, rugcol="#4a2a2a") + sofa(540, 800, 520, "#5a3a2a") + glow(700, 440, 600, "#ffc873", .3)
    b += mikhail(1180, 900, 1.8, -1, arm=[(-20, 60), (-40, 40)], arm2=[(-8, 62), (-10, 100)]) + dariushka(260, 880, 1.4, 1, arm=[(10, 60), (30, 80)])
    b += g(table(0, 0, 220, 120, "#4a3626"), 540, 720, 1.0) + decanter(500, 720, 1.0) + mug(580, 720, 1.2)
    return b


def ragin_postmaster_talk():
    b = room("#7a6a50", "#6c5c44", lit=True, night=True, seed=62, rugcol="#4a2a2a") + glow(780, 420, 640, "#ffc873", .3) + sofa(780, 810, 620, "#5a3a2a")
    b += ragin(620, 800, 1.55, 1, sit=True, tilt=8, arm=[(30, 70), (60, 90)]) + mikhail(940, 800, 1.5, -1, sit=True, tilt=-4, arm=[(-30, 70), (-50, 90)])
    b += g(table(0, 0, 340, 120, "#4a3626"), 780, 750, 1.0) + "".join(decanter(x, 750, 1.1) for x in (730, 830)) + mug(790, 750, 1.2) + dariushka(1380, 890, 1.4, -1, arm=[(-10, 60), (-30, 70)], tilt=4)
    return b


def caucasus_tale():
    b = vgrad(0, 0, W, 560, "#f0b878", "#e8d8a8", "#c8c8c8") + path("M0 560 L240 260 L460 420 L760 180 L1040 400 L1300 240 L1600 440 L1600 900 L0 900 Z", "#6a7a90") + path("M0 640 L300 460 L640 600 L980 480 L1300 600 L1600 520 L1600 900 L0 900 Z", "#4a5a68") + vgrad(0, 700, W, 200, "#4a5a48", "#2a3a2c")
    b += horse(800, 850, 1.5, 1, col="#4a3020")
    b += g(woman(0, 0, 1, 1, dress="#4a5a3a", hair="#2a1c14", style="short", sit=False, arm=[(20, 50), (60, 20)]), 790, 640, 1.0)
    b += g(path("M0 0 L60 -10 L120 0 L120 20 L0 20 Z", "#cfc8b0"), 1180, 760, 1.0) + "".join(circ(x, y, 4, "#f4efe0", op(.8)) for x, y in ((200, 120), (420, 80), (1000, 100), (1380, 140)))
    return b


# ================================================================ chapter VII - IX
def ragin_night_study():
    b = study() + desk(800, 640, 900) + green_lamp(900, 640, 1.3) + rect(700, 616, 170, 22, "#e8e0cc", 2) + rect(610, 600, 60, 40, "#7a2a2a", 2)
    b += ragin(640, 900, 1.9, 1, sit=True, tilt=22, seat="#4a2e1c", arm=[(40, 90), (90, 110)], arm2=[(20, 80), (70, 120)])
    b += glow(900, 480, 360, "#a8e0a0", .12) + "".join(circ(1100 + (i * 83) % 240, 160 + (i * 61) % 280, 2.2, "#f0ecd8") for i in range(0))
    return b


def hospital_night():
    b = vgrad(0, 0, W, H, "#0c1230", "#1c2448") + "".join(circ((i * 197) % 1600, (i * 71) % 380, 2, "#f0ecd8", op(.8)) for i in range(40)) + rect(0, 520, W, 380, "#14181e")
    b += rect(200, 300, 1200, 280, "#3a3a44") + path("M170 304 L800 200 L1430 304 Z", "#26262e") + "".join(rect(240 + i * 124, 360, 70, 100, "#ffc873" if i % 3 != 1 else "#1c1c24") for i in range(9))
    b += "".join(line(240 + i * 124 + 35, 360, 240 + i * 124 + 35, 460, "#16110f", 4) for i in range(9)) + annex(1330, 760, .8, True) + fence_nails(0, 1600, 640, 120)
    b += glow(500, 410, 120, "#ffc873", .4) + "".join(circ(x, y, 3, "#ffe090", op(.8)) for x, y in ((300, 380), (760, 420)))
    b += g(ell(0, 0, 50, 14, "#241c18"), 300, 720, 1) + g(path("M-40 0 L0 -60 L40 0 Z", "#1c1814"), 700, 840, 1)
    return b


def khobotov_arrives():
    b = vgrad(0, 0, W, 560, "#9ab0c4", "#d8d8cc") + rect(0, 560, W, 340, "#6a5a48") + town_house(1180, 640, 1.5, "#c8b896", "#6a4034", floors=2) + town_house(300, 640, 1.2, "#bfae8e", "#5a3a34")
    b += khobotov(780, 880, 1.8, 1, arm=[(14, 70), (24, 100)], arm2=[(-6, 70), (4, 120)]) + g(rect(-60, -40, 120, 70, "#6a4a2a", 6) + rect(-50, -50, 100, 12, "#4a3018"), 640, 900, 1.2)
    b += g(woman(0, 0, 1, 1, dress="#6a5a5a", hair="#4a3a2a", style="scarf", arm=[(14, 60), (30, 90)]), 1010, 890, 1.35) + g(ell(0, 0, 20, 12, "#f0d8c0") + rect(-16, 0, 32, 22, "#e8e0d0", 6), 1050, 740, 1.0)
    return b


def moiseika_yard():
    b = yard_sky(500, True) + hill(500, "#5a6a58", 11, 14) + vgrad(0, 500, W, 400, "#6a7048", "#3a4030") + fence_nails(0, 1600, 440, 120) + annex(1130, 700, 1.1)
    b += "".join(g(path("M0 0 L0 -140 M0 -80 L-50 -130 M0 -90 L40 -140", "none", "#3a2a1c", 8) + "".join(circ(dx, dy, 5, "#f0d0d8") for dx, dy in ((-50, -134), (40, -144), (0, -146), (-20, -110))), x, 620, 1.0) for x in (200, 420))
    b += moiseika(660, 900, 1.9, 1, arm=[(30, 60), (50, 70)], arm2=[(-8, 62), (-20, 100)]) + g(rect(-20, -34, 40, 34, "#a8946a", 6), 700, 800, 1.0)
    b += ragin(1000, 900, 1.9, -1, arm=[(-20, 70), (-50, 80)]) + "".join(circ(x, y, 3, "#f4efe0", op(.8)) for x, y in ((300, 120), (900, 80), (1300, 160)))
    b += "".join(path(f"M{x} {y} q8 -10 18 0 q-8 12 -18 0 Z", "#2a2a2a", e=op(.8)) for x, y in ((240, 200), (500, 160), (780, 220)))
    return b


def gromov_shouts():
    b = ward() + glow(800, 460, 600, "#fff0c0", .12) + gromov(900, 900, 2.1, -1, tilt=-10, arm=[(-80, 20), (-120, -30)], arm2=[(-60, 20), (-110, -10)])
    b += path("M0 0 L260 0 L260 900 L0 900 Z", "#000", e=op(.0)) + rect(100, 200, 260, 700, "#14100e") + rect(120, 220, 220, 660, "#e8d8b0", e=op(.9)) + ragin(240, 900, 1.5, 1, arm=[(14, 60), (30, 90)])
    b += moiseika(620, 900, 1.2, 1) + sorter(1400, 900, 1.2, -1)
    return b


def ragin_gromov_talk():
    b = ward() + glow(800, 520, 700, "#f0d8a0", .1) + cot(800, 830, 1.8, "#7a7a84")
    b += ragin(690, 840, 1.7, 1, sit=True, tilt=8, arm=[(40, 80), (80, 100)]) + gromov(960, 850, 1.7, -1, sit=True, tilt=-6, arm=[(-30, 70), (-50, 80)])
    b += moiseika(280, 900, 1.2, 1, arm=[(10, 60), (30, 90)]) + nikita(1380, 900, 1.2, -1)
    return b


def gromov_dawn():
    b = ward(win=False, beds=False) + bars(480, 100, 640, 520, ("#e8b078", "#f6e4b0", "#d8e8f0"), 7, moon=None) + glow(800, 480, 520, "#ffd890", .45)
    b += gromov(800, 900, 2.2, 1, arm=[(30, 20), (50, -80)], arm2=[(-10, 20), (-34, -90)], tilt=-4) + ragin(1240, 900, 1.55, -1, arm=[(-14, 70), (-30, 90)])
    return b


def ragin_homeward():
    b = vgrad(0, 0, W, 600, "#0c1230", "#3a3a6a", "#7a6a8a") + "".join(circ((i * 233) % 1600, (i * 59) % 340, 2.2, "#f0ecd8", op(.8)) for i in range(40)) + vgrad(0, 600, W, 300, "#4a5048", "#2a2e2a")
    b += town_house(300, 680, 1.4, "#8a8070", "#3a2a2a", lit=True) + town_house(1300, 680, 1.4, "#7a7468", "#3a2a2a", lit=True) + lamp_post(900, 760, 1.2) + lamp_post(500, 740, 1.0)
    b += ragin(760, 900, 2.0, 1, arm=[(30, 70), (60, 80)], arm2=[(-8, 70), (-10, 110)]) + "".join(ell(x, 880 + y, 100, 14, "#3a4234") for x, y in ((300, 10), (900, 14), (1400, 6)))
    return b


# ================================================================ chapter X - XII
def gromov_pillow():
    b = ward(win=True) + cot(900, 830, 1.9, "#7a7a84") + lying(gromov, 1090, 690, 1.15, 1, arm=[(-20, 50), (-40, 30)], arm2=[(10, 40), (20, 60)]) + ragin(450, 900, 1.8, 1, arm=[(30, 60), (50, 80)], tilt=6)
    b += rect(290, 800, 80, 12, "#3a2a1c") + glow(1270, 290, 260, "#fff8d8", .25)
    return b


def spring_window():
    b = ward(win=False, beds=False) + bars(1000, 120, 420, 400, ("#9ccbe8", "#f4f0d8"), 5) + "".join(circ(1040 + (i * 71) % 340, 440 + (i % 5) * 4, 14, "#5a8a4a") for i in range(8)) + rect(1000, 450, 420, 70, "#5a7a4a", e=op(.8))
    b += glow(1210, 320, 360, "#fff8d8", .3) + gromov(720, 880, 1.85, 1, tilt=-6, arm=[(30, 50), (60, 20)], arm2=[(14, 60), (40, 40)]) + ragin(1180, 900, 1.7, -1, sit=False, arm=[(-14, 70), (-30, 90)])
    b += g(path("M0 0 q10 -26 20 0 q10 -26 20 0", "none", "#2a2a2a", 3), 1200, 230, 1.5)
    return b


def gromov_stoics():
    b = ward() + gromov(740, 900, 2.0, 1, arm=[(60, 20), (130, -60)], arm2=[(10, 70), (30, 100)], tilt=-4) + peasant(1340, 880, 1.2, -1, sit=False) + ragin(1100, 900, 1.5, -1, sit=True, seat="#5a4630", arm=[(-30, 70), (-50, 90)], tilt=4)
    b += glow(1000, 340, 360, "#fff0c0", .12)
    return b


def gromov_accuses():
    b = ward() + glow(900, 440, 600, "#f0d8a0", .1) + gromov(620, 900, 2.2, 1, arm=[(60, 30), (130, 20)], arm2=[(30, 60), (60, 20)], tilt=-6) + ragin(1180, 900, 1.8, -1, sit=True, seat="#5a4630", tilt=-4, arm=[(-30, 70), (-40, 90)])
    b += g(ell(0, 0, 10, 8, "#c0505a"), 1060, 462, 1.0)
    return b


def khobotov_door():
    b = ward(win=False) + rect(1180, 140, 300, 580, "#2a2018") + rect(1196, 156, 268, 548, "#3a2a1c") + g(rect(0, 0, 60, 560, "#e4dcc8", e=op(.9)), 1300, 160, 1.0)
    b += gromov(560, 880, 1.6, 1, sit=True, tilt=4, arm=[(30, 70), (50, 90)]) + ragin(280, 880, 1.6, 1, sit=True, tilt=12, arm=[(40, 70), (60, 80)]) + khobotov(1330, 905, 1.6, 1, arm=[(14, 70), (24, 90)]) + nikita(1480, 905, 1.3, -1)
    b += glow(1300, 400, 300, "#fff8d8", .25)
    return b


def town_board():
    b = wall("#7a6a54", "#6a5a46", "#3a2a1c", 640) + rect(0, 0, W, 80, "#3a2a1c") + rect(520, 90, 560, 420, "#2a3a4a", 6) + g(frame(0, 0, 200, 150, "#6a5a4a"), 130, 160, 1.0)
    b += g(table(0, 0, 1100, 190, "#2c5a3c"), 800, 640, 1.0) + g(rect(-40, -10, 80, 30, "#e8e0d0", 3), 500, 650, 1.0) + g(rect(-40, -10, 80, 30, "#e8e0d0", 3), 1100, 650, 1.0)
    b += official(300, 780, 1.4, 1, coat="#3a3a4a", sit=True, seat="#4a2e1c") + man(560, 780, 1.4, 1, coat="#2c3a3c", hair="#8a7a6a", style="short", sit=True, seat="#4a2e1c", wide=1.1) + khobotov(1330, 790, 1.45, -1, sit=True, seat="#4a2e1c")
    b += man(1100, 790, 1.4, -1, coat="#4a4a50", hair="#dcc27e", style="short", sit=True, seat="#4a2e1c", wide=1.2) + ragin(800, 840, 1.6, 1, sit=True, seat="#4a2e1c", tilt=8, arm=[(40, 70), (70, 90)])
    return b


def commission_exam():
    b = wall("#7a6a54", "#6a5a46", "#3a2a1c", 640) + rect(0, 0, W, 80, "#3a2a1c") + glow(800, 400, 700, "#ffc873", .18)
    b += g(table(0, 0, 900, 190, "#2c5a3c"), 760, 640, 1.0) + g(path("M0 0 L8 -26 L16 0 Z M-30 0 L-22 -26 L-14 0 Z", "#cfc8b0"), 480, 640, 1.2)
    b += ragin(520, 880, 1.9, 1, tilt=10, arm=[(20, 60), (40, 90)]) + khobotov(1040, 900, 1.75, -1, arm=[(-30, 60), (-60, 50)]) + man(1280, 900, 1.6, -1, coat="#4a4a50", hair="#dcc27e", style="short", wide=1.2, arm=[(-30, 60), (-60, 60)])
    b += path("M1090 540 q30 -50 80 -40", "none", "#e8d8a0", 4, op(.6))
    return b


def mikhail_pleads():
    b = study() + desk(1300, 700, 500) + green_lamp(1380, 700, 1.1) + glow(800, 400, 600, "#ffc873", .15)
    b += ragin(520, 900, 1.9, 1, tilt=4, arm=[(30, 60), (60, 80)], arm2=[(10, 70), (30, 110)]) + mikhail(920, 900, 1.85, -1, tilt=-8, arm=[(-60, 50), (-100, 70)], arm2=[(-50, 60), (-90, 90)])
    return b


# ================================================================ chapter XIII - XIV
def tarantass_road():
    b = vgrad(0, 0, W, 520, "#7ab0e0", "#e8f0f0") + path("M0 520 C400 480 900 540 1600 500 L1600 900 L0 900 Z", "#7a8a58") + vgrad(0, 640, W, 260, "#8a7a5a", "#5a4c34") + path("M0 760 L1600 700 L1600 780 L0 860 Z", "#9a8a68", e=op(.6))
    b += "".join(path(f"M{x} 600 l4 -60 l8 60 Z", "#4a5a3a") for x in range(60, 1600, 160)) + horse(520, 830, 1.1, 1, col="#4a3020") + horse(740, 840, 1.1, 1, col="#6a3c24")
    b += g(rect(-150, -130, 300, 40, "#3a2a1c", 6) + rect(-130, -190, 260, 60, "#4a3a2a", 8) + "".join(circ(cx, -30, 44, "#17121a") + circ(cx, -30, 30, "#7a5a34") for cx in (-90, 90)), 1060, 850, 1.1)
    b += mikhail(1010, 760, 1.0, 1, arm=[(30, 40), (60, 20)]) + ragin(1120, 760, 1.0, 1, tilt=6) + man(1190, 740, .8, 1, coat="#2a2a30", hair="#222", style="short", sit=False)
    return b


def moscow_iverskaya():
    b = vgrad(0, 0, W, 560, "#8a98b8", "#d8c8b0") + rect(0, 560, W, 340, "#5a5048") + rect(200, 300, 1200, 300, "#b83a3a") + path("M180 304 L800 180 L1420 304 Z", "#6a2a2a") + "".join(rect(240 + i * 140, 360, 70, 120, "#2a2a38") for i in range(8))
    b += g(rect(-60, -300, 120, 300, "#a82a2a") + path("M-60 -300 L0 -400 L60 -300 Z", "#e8c040") + circ(0, -420, 14, "#e8c040"), 800, 600, 1.3) + glow(800, 420, 160, "#ffd890", .6)
    b += mikhail(520, 900, 1.8, 1, tilt=-6, arm=[(30, 50), (60, 30)]) + ragin(1100, 900, 1.8, -1, arm=[(-30, 60), (-60, 50)]) + "".join(g(path("M0 0 L0 -22 L8 -34 L12 -22 L12 0 Z", "#2a2a2a"), x, 880, 1.0) for x in (330, 1400))
    return b


def hotel_sofa():
    b = room("#6a6a54", "#5c5c46", lit=True, night=False, win=True, seed=91, rugcol="#4a3a2a") + sofa(560, 810, 600, "#4a3a3a") + glow(560, 500, 500, "#ffe8b0", .15)
    b += lying(ragin, 820, 700, 1.0, 1, arm=[(-20, 50), (-40, 30)], arm2=[(10, 40), (20, 60)]) + mikhail(1180, 900, 1.9, -1, tilt=-6, arm=[(-60, 50), (-100, 30)], arm2=[(-50, 70), (-90, 80)])
    b += g(rect(-30, -90, 60, 90, "#6a4a2a", 6) + rect(-24, -110, 48, 24, "#3a2a1c", 4), 1450, 880, 1.0)
    return b


def warsaw_lost():
    b = room("#6a5a54", "#5c4c46", lit=True, night=True, win=True, seed=95, rugcol="#3a2a2a") + rect(0, 0, W, H, "#0a0a14", e=op(.3)) + g(table(0, 0, 520, 160, "#4a3626"), 540, 700, 1.0)
    b += "".join(rect(x, 684 - k * 4, 54, 8, c, 2) for k, (x, c) in enumerate(((400, "#e8c040"), (410, "#cfc8b0"), (480, "#e8c040"), (520, "#cfc8b0")))) + lamp(700, 700, .9, "#c8603c", halo=False)
    b += mikhail(1100, 900, 1.9, -1, tilt=12, arm=[(-60, 20), (-110, -20)], arm2=[(-40, 70), (-60, 100)]) + ragin(380, 900, 1.9, 1, tilt=6, arm=[(30, 60), (70, 70)])
    return b


def return_snow():
    b = vgrad(0, 0, W, 560, "#9aa4b8", "#d0d4dc") + snowground(560) + town_house(260, 700, 1.5, "#a89c84", "#6a4a4a") + town_house(1300, 700, 1.5, "#bfae8e", "#6a4a4a") + snowfall(77, 140)
    b += g(path("M-30 0 C-24 -16 -14 -20 0 -36 L24 -20 Z", "#fff", e=op(.9)), 260, 520, 1.0) + ragin(780, 900, 1.8, 1, coat="#3a3a40", arm=[(14, 60), (20, 90)]) + mikhail(1040, 900, 1.75, 1, coat="#4a4a48", arm=[(14, 60), (40, 40)])
    b += g(rect(-70, -60, 140, 70, "#6a4a2a", 6) + rect(-60, -80, 120, 24, "#e8e8f0", 6), 640, 900, 1.3) + "".join(ell(x, 900, 80, 10, "#cfd6e4") for x in (420, 900, 1380))
    return b


# ================================================================ chapter XV - XVI
def belova_house():
    b = room("#7a6a50", "#6c5c44", lit=True, night=False, win=True, seed=121, rugcol="#4a2a2a") + rect(0, 0, W, H, "#0a0a14", e=op(.12))
    b += "".join(child(x, 900, 1.9, 1, col=c, hair=h) for x, c, h in ((600, "#a8484a", "#6a4a2a"), (740, "#5a7a8a", "#3a2a1a"))) + ragin(1000, 880, 1.8, -1, sit=True, seat="#5a4630", tilt=8, arm=[(-30, 70), (-50, 90)])
    b += dariushka(1380, 900, 1.5, -1, arm=[(-10, 60), (-30, 80)]) + g(ell(0, 0, 60, 14, "#c8c0a8") + ell(0, -10, 40, 14, "#9a8a60"), 1300, 900, 1.0) + g(rect(-28, -150, 56, 150, "#4a3626"), 180, 880, 1.0)
    return b


def ragin_sofa_gloom():
    b = room("#6a6050", "#5c5242", lit=False, night=False, win=True, seed=131, rugcol="#3a2a2a") + rect(0, 0, W, H, "#0a0a14", e=op(.22)) + sofa(800, 830, 760, "#4a3a3a")
    b += lying(ragin, 1020, 700, 1.0, 1, arm=[(-20, 50), (-40, 30)], arm2=[(10, 40), (20, 60)]) + books(1180, 880, 6, 5, 300) + "".join(rect(60 + i * 40, 840 - i * 6, 46, 10, c, 2) for i, c in enumerate(("#6a2a2a", "#2a4a6a", "#3a5a3a")))
    b += g(rect(-4, -60, 8, 60, "#2a2a2a"), 1500, 700, 1.0)
    return b


def khobotov_visits():
    b = room("#6a6050", "#5c5242", lit=True, night=False, win=True, seed=141, rugcol="#3a2a2a") + sofa(500, 830, 640, "#4a3a3a")
    b += ragin(500, 800, 1.5, 1, sit=True, tilt=6, arm=[(40, 70), (60, 80)]) + khobotov(1140, 900, 1.85, -1, arm=[(-40, 60), (-60, 40)], arm2=[(-8, 70), (-20, 110)]) + g(rect(-14, -60, 28, 60, "#3a6a3a", 4) + rect(-8, -76, 16, 18, "#3a6a3a"), 1020, 770, 1.3)
    b += g(table(0, 0, 220, 100, "#4a3626"), 860, 780, 1.0)
    return b


def ragin_outburst():
    b = room("#6a6050", "#5c5242", lit=True, night=False, win=True, seed=151, rugcol="#3a2a2a") + glow(800, 420, 600, "#ffc873", .15)
    b += ragin(520, 900, 2.2, 1, arm=[(70, -10), (110, -80)], arm2=[(50, 0), (90, -80)], tilt=-4) + mikhail(1180, 900, 1.6, -1, tilt=10, arm=[(-30, 50), (-50, 70)]) + khobotov(1450, 900, 1.55, -1, tilt=8)
    b += g(path("M0 0 L8 -18 L16 0 Z M-8 -6 L4 -14 L10 -2 Z", "#cfe0e8", e=op(.85)), 900, 820, 1.4) + "".join(path(f"M{x} {y} l16 -14", "none", "#cfe0e8", 3, op(.7)) for x, y in ((860, 860), (940, 850), (990, 830)))
    return b


def post_office_apology():
    b = wall("#8a8266", "#7a7258", "#5a4a3a", 640) + rect(0, 0, W, 70, "#3a2a1c") + rect(0, 500, W, 120, "#6a5a40") + rect(0, 480, W, 24, "#3a2a1c") + "".join(rect(i * 128 + 18, 440, 8, 160, "#2a2018") for i in range(12))
    b += g(rect(-60, -50, 120, 50, "#8a3a3a", 6) + rect(-40, -80, 80, 30, "#e8e0d0", 3), 280, 600, 1.2) + g(woman(0, 0, 1, -1, dress="#6a5a5a", hair="#5a4a3a", style="scarf", arm=[(-30, 50), (-80, 30)]), 1500, 900, 1.4)
    b += mikhail(900, 900, 1.9, -1, arm=[(-60, 50), (-100, 40)], arm2=[(-40, 70), (-60, 100)]) + ragin(540, 900, 1.8, 1, tilt=10, arm=[(30, 60), (60, 70)]) + man(1200, 900, 1.3, -1, coat="#3a4a3a", hair="#222", style="short")
    return b


def khobotov_invites():
    b = vgrad(0, 0, W, 520, "#a8b4c8", "#d8d8d4") + snowground(520) + town_house(250, 640, 1.4, "#bfae8e", "#6a4a4a") + snowfall(88, 60) + fence_nails(900, 1600, 420, 100) + annex(1300, 700, .9) + glow(1300, 600, 220, "#fff8d8", .12)
    b += khobotov(540, 900, 1.9, 1, coat="#6a5a46", arm=[(14, 70), (30, 90)], arm2=[(-6, 70), (4, 120)]) + ragin(880, 900, 1.9, 1, coat="#3a3a40", tilt=-2, arm=[(14, 60), (20, 90)])
    return b


# ================================================================ chapter XVII - XIX
def ward_dusk():
    b = ward(night=True) + rect(0, 0, W, H, "#1a1030", e=op(.25)) + nikita(260, 900, 1.5, 1, arm=[(30, 60), (60, 70)], arm2=[(-8, 62), (-20, 100)]) + g(path("M-60 0 L60 0 L50 -60 L-50 -60 Z", "#5a6a8a", e=op(.9)), 420, 740, 1.0)
    b += ragin(900, 900, 1.9, -1, coat="#4a6a96", tilt=-4, arm=[(-14, 60), (-20, 90)]) + gromov(1320, 800, 1.2, -1, tilt=80, arm=[(-30, 50), (-20, 20)]) + glow(1270, 270, 300, "#e8d8b0", .1)
    return b


def gromov_gloats():
    b = ward(night=True) + rect(0, 0, W, H, "#1a1030", e=op(.22)) + gromov(760, 880, 1.9, -1, tilt=-8, arm=[(-30, 40), (-60, 20)], arm2=[(-14, 60), (-20, 100)]) + cot(1250, 830, 1.4)
    b += ragin(1220, 880, 1.7, -1, coat="#4a6a96", tilt=6, arm=[(-14, 60), (-20, 90)]) + moiseika(300, 905, 1.2, 1, arm=[(30, 60), (60, 60)])
    return b


def prison_window():
    b = vgrad(0, 0, W, 560, "#14183a", "#7a5a6a", "#d8805a") + circ(1200, 330, 90, "#d85a4a") + glow(1200, 330, 380, "#d8604a", .35) + rect(0, 560, W, 340, "#1c1c1a")
    b += rect(380, 380, 320, 200, "#d8d0c0") + rect(380, 360, 320, 24, "#a8a090") + "".join(rect(400 + i * 60, 440, 20, 40, "#24242c") for i in range(5)) + rect(300, 520, 480, 60, "#4a4a44") + "".join(rect(310 + i * 40, 520, 12, 60, "#3a3a34") for i in range(12))
    b += glow(1500, 740, 160, "#ff8a3a", .5) + "".join(path(f"M{x} 560 l-9 -22 l18 0 Z", "#0a0a0a") for x in range(0, 1600, 44)) + rect(0, 560, W, 8, "#0a0a0a")
    b += rect(0, 0, 190, H, "#16110f") + rect(1410, 0, 190, H, "#16110f") + rect(0, 0, W, 70, "#16110f") + rect(0, 780, W, 120, "#16110f") + "".join(rect(190 + (i + 1) * 1220 / 8 - 6, 70, 12, 710, "#0a0806") for i in range(7))
    b += ragin(800, 900, 1.5, -1, coat="#4a6a96", tilt=-4, arm=[(-60, 20), (-80, -40)], arm2=[(-70, 10), (-90, -50)])
    return b


def door_blocked():
    b = rect(0, 0, W, H, "#2a2218") + wall("#4a4034", "#3e362c", "#2a2018", 640) + rect(560, 100, 480, 640, "#5a4028") + rect(580, 120, 440, 600, "#6a4a30") + rect(700, 160, 200, 220, "#2a1c14") + "".join(rect(715 + i * 40, 160, 8, 220, "#0a0806") for i in range(4)) + circ(960, 460, 14, "#c8a050")
    b += glow(800, 600, 700, "#ffd890", .1) + "".join(path(f"M{x} 150 l8 40", "none", "#0a0806", 0) for x in range(0))
    b += silhouette(nikita, 800, 900, 2.5, 1, arm=[(50, 40), (90, 20)], arm2=[(-50, 40), (-90, 20)]) + ragin(300, 900, 2.0, 1, coat="#4a6a96", tilt=-6, arm=[(60, 40), (110, 20)])
    b += gromov(1330, 900, 1.9, -1, tilt=-4, arm=[(-60, 20), (-90, -40)], arm2=[(-50, 30), (-80, -20)]) + rect(0, 0, W, H, "#000", e=op(.18))
    return b


def moon_shadows():
    b = rect(0, 0, W, H, "#0c1020") + path("M0 640 L1600 640 L1600 900 L0 900 Z", "#1a1c26") + rect(0, 0, W, 70, "#0a0c14") + bars(1100, 130, 300, 340, ("#10163a", "#2a3260"), 4, moon=(180, 100)) + rect(0, 0, W, H, "#080a14", e=op(.25))
    b += path("M1080 470 L1420 470 L1100 900 L420 900 Z", "#c8d4f0", e=op(.12))
    for i in range(6):
        b += path(f"M{420 + i * 150} 900 L{880 + i * 90} 640", "none", "#0a0c14", 9, op(.55))
    for j in range(4):
        b += path(f"M{350 + j * 100} {860 - j * 60} L{1180 + j * 20} {760 - j * 60}", "none", "#0a0c14", 9, op(.55))
    b += cot(280, 810, 1.3, "#2a3050") + cot(640, 800, 1.1, "#2a3050") + silhouette(lying, ragin, 460, 690, .9, 1) + glow(1250, 280, 260, "#e8d8b0", .15)
    b += g(ell(0, 0, 160, 18, "#050610"), 760, 860, 1.0, 1, op(.8))
    return b


def morning_after():
    b = ward(night=False) + rect(0, 0, W, H, "#1a1c2a", e=op(.25)) + cot(780, 830, 1.9, "#7a7a84") + lying(ragin, 1020, 700, 1.0, 1, coat="#4a6a96", arm=[(-20, 50), (-40, 30)], arm2=[(10, 40), (20, 60)])
    b += dariushka(220, 900, 1.5, 1, arm=[(10, 60), (30, 80)]) + mikhail(1400, 900, 1.5, -1, arm=[(-14, 60), (-30, 80)]) + g(rect(-40, -34, 80, 34, "#d8c8a0", 4) + rect(-20, -54, 40, 22, "#a83a3a", 4), 1180, 900, 1.2)
    return b


def ragin_deer():
    b = vgrad(0, 0, W, 560, "#2a3a5a", "#8a6a7a", "#e8b890") + path("M0 540 L300 440 L640 520 L980 420 L1300 510 L1600 450 L1600 900 L0 900 Z", "#3a4a5a") + vgrad(0, 600, W, 300, "#4a5a48", "#1e2a24")
    def deer(x, y, s, fl=1):
        return g(path("M-70 0 L-66 -70 C-30 -96 40 -96 70 -76 L96 -134 L112 -142 L108 -118 L124 -108 L108 -100 L102 -76 L74 -66 L70 0 M-40 -4 L-36 -70 M40 -4 L38 -70", "none", "#c8a070", 14) + ell(0, -86, 82, 38, "#d2a878") + circ(114, -150, 22, "#d2a878") + path("M106 -168 L94 -210 L82 -200 M106 -168 L124 -214 L136 -204 M94 -196 L72 -196 M124 -204 L146 -208", "none", "#6a4a2a", 5), x, y, s, fl)
    b += "".join(deer(x, y, s, fl) for x, y, s, fl in ((420, 760, 1.0, 1), (700, 800, 1.2, 1), (1000, 740, .95, 1), (1260, 820, 1.25, 1), (180, 800, .9, 1)))
    b += glow(1200, 320, 380, "#ffd8a0", .25) + circ(1200, 320, 54, "#f8e4b8") + "".join(circ((i * 211) % 1600, (i * 53) % 260, 2, "#f0ecd8", op(.7)) for i in range(20))
    b += g(ell(0, 0, 200, 18, "#14181a"), 860, 900, 1.0, 1, op(.5))
    return b


def funeral_snow():
    b = vgrad(0, 0, W, 520, "#8a94a8", "#d8dce4") + snowground(520) + snowfall(99, 120) + path("M0 540 C300 520 700 560 1000 540 L1000 600 L0 600 Z", "#d0d8e4", e=op(.6))
    b += g(rect(-4, -240, 8, 240, "#5a4a3a") + rect(-60, -190, 120, 8, "#5a4a3a") + path("M-5 -240 l0 -30", "none", "#5a4a3a", 4), 1330, 700, 1.6) + "".join(g(path("M0 0 L0 -90 M-20 -60 L20 -60", "none", "#4a3a2a", 6), x, y, 1.0) for x, y in ((1120, 640), (1220, 660), (1450, 640)))
    b += g(rect(-80, -26, 160, 50, "#6a4a2a", 4) + rect(-70, -40, 140, 18, "#4a3220", 4), 760, 800, 1.4) + g(rect(-100, 0, 200, 10, "#14181a"), 1050, 850, 1.0, 1, op(.0))
    b += mikhail(520, 900, 1.8, 1, coat="#2a2a30", arm=[(14, 60), (20, 90)]) + dariushka(380, 900, 1.6, 1, dress="#2a2a30", arm=[(14, 60), (20, 80)]) + g(ell(0, 0, 300, 20, "#9aa6bc"), 800, 900, 1.0, 1, op(.6))
    return b


# ---------------------------------------------------------------- covers (3000x3000)
def cover(lang="en"):
    S = 3000
    b = f'<rect width="{S}" height="{S}" fill="#0c1020"/>' + vgrad(0, 0, S, 2100, "#0a0e22", "#1e2a50", "#4a4a6a")
    r = R(601)
    b += "".join(circ(r.uniform(0, S), r.uniform(0, 1500), r.uniform(2, 5), "#f4e8d8", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(120))
    b += circ(2300, 760, 190, "#f2e6cc") + glow(2300, 760, 760, "#f0e0b0", .2)
    b += path("M0 2100 C600 2050 1200 2100 1800 2060 C2300 2030 2700 2080 3000 2050 L3000 3000 L0 3000 Z", "#12161a") + vgrad(0, 2300, S, 700, "#1a1e22", "#0a0c10")
    b += g(annex(0, 0, 1.0, True), 1500, 2250, 4.2) + g(fence_nails(-700, 700, -180, 160), 1500, 2250, 3.0)
    b += g(glow(0, -150, 300, "#ffc873", .6), 1500, 2250, 4.0) + g(burdock(3, -800, 800, -60, 160, 40), 1500, 2350, 3.0) + g(burdock(4, -800, 800, 80, 300, 40), 1500, 2500, 2.6)
    b += g(silhouette(ragin, 0, 0, 1.0, 1, arm=[(14, 60), (20, 90)]), 700, 3000, 3.4) + g(silhouette(gromov, 0, 0, 1.0, -1, arm=[(14, 60), (20, 90)]), 2300, 3000, 3.2)
    if lang == "ru":
        a, t, sub = "АНТОН ЧЕХОВ", [("Палата", 340), ("№ 6", 340)], ["ПОВЕСТЬ · 1892"]
    else:
        a, t, sub = "ANTON CHEKHOV", [("Ward", 340), ("No. 6", 340)], ["A STORY · 1892"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="250" font-size="100" letter-spacing="30" fill="{GOLD}">{a}</text>'
    y = 560
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y + 130 + k * 120}" font-size="78" letter-spacing="14" fill="{CREAM}" opacity=".88">{w}</text>'
    return svg(b + txt + "</g>", S, S, False)


NAMES = {n: globals()[n] for n in "annex_yard ward_inside gromov_ward gromov_youth gromov_convicts gromov_fear gromov_runs sorter_medal ragin_portrait hospital_squalor ragin_reception hospital_corridor ragin_study postmaster_arrives ragin_postmaster_talk caucasus_tale ragin_night_study hospital_night khobotov_arrives moiseika_yard gromov_shouts ragin_gromov_talk gromov_dawn ragin_homeward gromov_pillow spring_window gromov_stoics gromov_accuses khobotov_door town_board commission_exam mikhail_pleads tarantass_road moscow_iverskaya hotel_sofa warsaw_lost return_snow belova_house ragin_sofa_gloom khobotov_visits ragin_outburst post_office_apology khobotov_invites ward_dusk gromov_gloats prison_window door_blocked moon_shadows morning_after ragin_deer funeral_snow".split()}
if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for n, fn in NAMES.items():
        if len(sys.argv) > 1 and n not in sys.argv[1:]:
            continue
        artlib._ids[0] = 0
        open(f"art/{n}.svg", "w").write(svg(fn()))
    if len(sys.argv) == 1 or "covers" in sys.argv:
        artlib._ids[0] = 0
        open("art/cover.svg", "w").write(cover("en"))
        artlib._ids[0] = 0
        open("art/cover_ru.svg", "w").write(cover("ru"))
    print(len(NAMES), "pictures + covers")

#!/usr/bin/env python3
"""On the Eve, block 5 (chapters XXI-XXV): the suitor Kurnatovsky, Elena in Insarov's room, the plan, Insarov's illness."""
from eve_common import *


# ---------------------------------------------------------------- helpers (b5_)
def b5_hat(x, y, s=1.0, flip=1, tall=1.0, col="#1a1a1e"):
    top = -140 * tall - 122 * tall - 40 - 28
    return g(rect(-20, top - 26, 52, 32, col, 6) + ell(6, top + 4, 38, 8, col), x, y, s, flip)


def b5_door(x, y, w=190, h=470, col="#4a3024", open_=False, light=True):
    b = rect(x - 14, y - h - 14, w + 28, h + 14, "#2a1a14")
    if open_:
        b += rect(x, y - h, w, h, "#e8dcb8" if light else "#120e12") + path(f"M{x} {y-h} L{x-80} {y-h+30} L{x-80} {y+30} L{x} {y} Z", col) + rect(x - 60, y - h * .6, 8, 40, GOLD)
    else:
        b += rect(x, y - h, w, h, col) + rect(x + 20, y - h + 24, w - 40, h * .4, "#5a4034", 4) + rect(x + 20, y - h * .5, w - 40, h * .42, "#5a4034", 4) + circ(x + w - 24, y - h * .45, 8, GOLD)
    return b


def b5_poor_room(night=False, dusk=False, wx=1130, seed=31):
    """Insarov's little dark room: plain wall, small window, shelf of books, a narrow sofa."""
    sk = ("#101428", "#2c2e58") if night else (("#7a7aa8", "#e8b890") if dusk else ("#a8b4c0", "#dcdcd4"))
    b = wall("#51493a", "#463e30", "#2a1c14", 640) + window(wx, 120, 240, 300, sk, rain=False, seed=seed, curtain=None, garden=not night)
    b += rect(90, 150, 330, 8, "#3a2616") + rect(90, 290, 330, 8, "#3a2616") + books(110, 150, 8) + books(110, 290, 8) + "".join(rect(100 + i * 34, 230 - (i % 3) * 6, 28, 60, ["#5a3a2a", "#3a4a5a", "#6a5a3a"][i % 3]) for i in range(8))
    b += rug(760, 840, 620, "#4a2a2c")
    if night:
        b += rect(0, 0, W, H, "#0a0a20", 0, op(.22))
    return b


def b5_sickroom(night=False, seed=33, bedx=1300, with_bed=True):
    b = b5_poor_room(night=night, wx=640, seed=seed)
    b = b.replace(window(640, 120, 240, 300, ("#101428", "#2c2e58"), rain=False, seed=seed, curtain=None, garden=False), window(640, 120, 240, 300, ("#101428", "#2c2e58"), rain=False, seed=seed, curtain=None, garden=False)) if night else b
    if with_bed:
        b += bed(bedx, 760, 1.0, quilt="#5a3030", sheet="#d8d0be")
        b += ell(bedx - 120, 600, 26, 30, SKIN) + path(f"M{bedx-150} 596 C{bedx-150} 566 {bedx-96} 568 {bedx-92} 596 C{bedx-110} 584 {bedx-130} 584 {bedx-150} 600 Z", "#14100e")
    return b


def b5_sick_head(x, y):
    """Insarov's head on a pillow (only the head and the white bandage), for the bed scenes."""
    return ell(x, y, 28, 32, SKIN) + path(f"M{x-30} {y+2} C{x-32} {y-36} {x+26} {y-38} {x+28} {y-8} C{x+8} {y-18} {x-12} {y-10} {x-16} {y+14} Z", "#14100e") + path(f"M{x-14} {y+6} q14 8 30 0", "none", "#6a4a3a", 3)


def b5_mignonette(x, y, s=1.0):
    b = rect(-18, -44, 36, 44, "#7a8a9a", 8) + ell(0, -46, 20, 5, "#5a6a7a")
    for i, dx in enumerate((-14, -6, 4, 12)):
        b += path(f"M{dx} -46 C{dx*2} -70 {dx*3} -90 {dx*2} -{100+i*8}", "none", "#4a7a3a", 4)
        b += "".join(circ(dx * 2 + (j % 2 - .5) * 6, -(100 + i * 8) + j * 9, 4.5, "#e8dca0") for j in range(5))
    return g(b, x, y, s)


def b5_wood_house(x, y, s=1.0):
    wallc = "#cdb98a"
    b = rect(-340, -200, 680, 200, wallc) + path("M-370 -196 L-300 -330 L300 -330 L370 -196 Z", "#7a4a3a") + rect(-110, -300, 220, 110, wallc) + path("M-130 -296 L0 -360 L130 -296 Z", "#7a4a3a")
    for dx in (-290, -200, -110, 80, 170, 260):
        b += rect(dx, -160, 44, 84, "#4a5060") + rect(dx - 6, -170, 56, 10, "#f6f0e0") + circ(dx + 22, -190, 8, "none", 'stroke="#f6f0e0" stroke-width="3"')
    b += "".join(rect(dx, -200, 18, 200, "#f6f0e0") for dx in (-60, -20, 20, 60)) + rect(-76, -214, 152, 14, "#f6f0e0") + rect(-30, -110, 60, 110, "#4a3024") + rect(-88, 0, 176, 12, "#bfb59e")
    b += rect(-30, -280, 60, 50, "#4a5060") + rect(-36, -288, 72, 8, "#f6f0e0")
    return g(b, x, y, s)


def b5_well(x, y, s=1.0):
    return g(ell(0, 0, 52, 14, "#6a5a48") + rect(-52, -60, 104, 60, "#8a7a64") + ell(0, -60, 52, 14, "#4a3e32") + rect(-56, -150, 8, 92, "#4a3020") + rect(48, -150, 8, 92, "#4a3020")
             + path("M-70 -148 L0 -200 L70 -148 Z", "#6a4a3a") + line(0, -148, 0, -90, "#2a1c14", 3) + rect(-8, -92, 16, 20, "#5a4a3a"), x, y, s)


def b5_kennel(x, y, s=1.0):
    dog = ell(40, -22, 24, 14, "#b87a3a") + circ(66, -34, 12, "#b87a3a") + path("M70 -44 l8 -10 l2 12 Z", "#7a4a22")
    return g(rect(-50, -90, 100, 90, "#8a6a44") + path("M-60 -88 L0 -140 L60 -88 Z", "#5a3a28") + ell(0, -34, 26, 34, "#1a1210") + dog, x, y, s)


def b5_screen(x, y, h=420, pw=110, col="#7a5a3a"):
    b = ""
    for i in range(3):
        b += rect(x + i * (pw + 4), y - h, pw, h, col, 4) + rect(x + i * (pw + 4) + 14, y - h + 20, pw - 28, h - 60, "#8a6a48", 4) + path(f"M{x+i*(pw+4)+30} {y-h+60} q26 -30 52 0 q-20 60 -52 0", "none", "#4a7a5a", 4)
    return b


def b5_bench(x, y, w=240):
    return rect(x, y - 60, w, 14, "#4a2e1c") + rect(x, y - 110, w, 10, "#4a2e1c") + rect(x + 10, y - 100, 10, 40, "#4a2e1c") + rect(x + w - 20, y - 100, 10, 40, "#4a2e1c") + rect(x + 14, y - 46, 10, 46, "#4a2e1c") + rect(x + w - 24, y - 46, 10, 46, "#4a2e1c")


def b5_letters(x, y, n=5):
    return "".join(paper_sheet(x + i * 44 - 90, y - (i % 2) * 8, 70, 92, -18 + i * 9) for i in range(n))


# ---------------------------------------------------------------- XXI
def elena_window():
    b = wallroom("#a39a7e", "#948a6e", lit=False, night=False, seed=61, wx=1120, curtain="#7a8a9a") + g(table(0, 0, 360, 140, "#7a5a3a"), 760, 690, 1.0)
    b += rect(700, 668, 70, 14, "#2a2a30", 2) + paper_sheet(830, 664, 90, 56, -6) + paper_sheet(900, 672, 60, 40, 14, "#e8dfc8")
    b += elena(560, 890, 1.55, 1, sit=True, seat="#4a2e1c", arm=[(40, 50), (112, 84)], tilt=6)
    b += glow(1250, 320, 360, "#fff0c8", .22) + ell(1230, 690, 130, 24, "#f2e8c8", op(.25))
    return b


# ---------------------------------------------------------------- XXII
def nikolai_mirror():
    b = drawing_room(False, 62)
    b += rect(470, 100, 220, 420, GOLD, 10) + rect(486, 116, 188, 388, "#d6e0e4", 6) + path("M486 400 L674 220 L674 300 L486 504 Z", "#ffffff", e=op(.35)) + rect(560, 520, 40, 40, GOLD, 4)
    b += nikolai(760, 900, 1.6, -1, arm=[(10, 70), (-10, 100)]) + b5_hat(760, 900, 1.6, -1, tall=.96)
    b += anna(1130, 900, 1.5, -1, arm=[(-10, 40), (-30, 25)], arm2=[(-10, 40), (-20, 24)], tilt=-3)
    b += elena(1330, 900, 1.5, -1, arm=[(20, 50), (10, 90)]) + uvar(1500, 900, 1.45, -1)
    return b


def anna_nikolai_alone():
    b = wallroom("#9a8e70", "#8a7e60", lit=False, night=False, seed=63, wx=1220, rugcol="#5a2a3c") + b5_door(120, 640, 190, 450, open_=False)
    b += sofa(620, 780, 360, "#5a2e34") + g(table(0, 0, 220, 110, "#7a5a3a"), 1000, 700, 1.0)
    b += anna(540, 880, 1.7, 1, sit=True, seat=None, arm=[(30, 50), (62, 20)], arm2=[(10, 40), (50, 24)], tilt=4)
    b += nikolai(1100, 900, 1.65, -1, arm=[(-30, 40), (-70, 20)]) + b5_hat(1100, 900, 1.65, -1, tall=.96)
    return b


def nikolai_speech():
    b = wallroom("#8e8a70", "#7e7a60", lit=False, night=False, seed=64, wx=1180, rugcol="#4a2a3c", curtain="#5a4a60")
    b += elena(1330, 462, .46, -1, dress="#aab6c8") + zoya(1400, 470, .42, -1)
    b += g(chair(0, 0, 1.0, "#4a2e1c", -1), 1330, 860, 1.5) + anna(1300, 880, 1.5, -1, sit=True, seat=None, arm=[(-10, 50), (-30, 40)])
    b += nikolai(620, 900, 1.8, 1, arm=[(40, 20), (100, -40)], arm2=[(-10, 70), (-5, 90)]) + paper_sheet(900, 780, 0, 0)
    b += g(path("M0 0 L50 -30 L100 0 Z", "none"), 0, 0)
    return b


def chaise_porch():
    b = lawn_house(False, "day", 65) + tarantass(380, 880, 1.5, 1) + horse(150, 860, 1.0, 1, col="#5a3a28") + footman(930, 900, 1.5, 1, arm=[(10, 60), (20, 100)])
    b += kurnatovsky(1190, 900, 1.6, -1, arm=[(-10, 60), (-30, 80)]) + g(rect(-24, -30, 48, 30, "#4a3a2a", 4), 240, 880, 1.3)
    return b


def letter_grove():
    b = garden_alley("day", 66, bench=False)
    b += b5_bench(960, 790, 300) + elena(1110, 830, 1.5, 1, sit=True, seat=None, arm=[(30, 50), (70, 70)], arm2=[(10, 40), (50, 56)], tilt=8)
    b += paper_sheet(1230, 668, 80, 56, -10) + glow(900, 300, 500, "#fff4c8", .18) + spots(66, 22, 80, 520, ["#f8f0b0", "#e8e8a0"], 2, 5)
    return b


def dinner_kurnatovsky():
    b = wallroom("#9a8e70", "#8a7e60", lit=True, night=False, seed=67, wx=1220, rugcol="#5a2a3c")
    b += elena(660, 870, 1.35, 1, arm=[(10, 60), (20, 100)]) + shubin(900, 870, 1.35, -1) + bersenev(1110, 880, 1.3, -1)
    b += g(table(0, 0, 820, 200, "#f0e8d8"), 800, 640, 1.0) + "".join(plate(x, 668, "#b8602c", .8) for x in (560, 700, 900, 1040)) + samovar(800, 650, .8)
    b += kurnatovsky(380, 900, 1.5, 1, sit=True, seat="#4a2e1c", arm=[(30, 60), (70, 70)]) + nikolai(1260, 900, 1.5, -1, sit=True, seat="#4a2e1c", arm=[(-30, 60), (-70, 76)])
    return b


# ---------------------------------------------------------------- XXIII
def moscow_house():
    b = sky("grey") + clouds(68, 4, 60, 240, "#ffffff", .5) + hill(520, "#8a9a78", 68, 14) + grass(560, ("#6a8a48", "#4a6a38"), 68) + path("M680 640 L820 640 L1100 900 L420 900 Z", "#cdbb90")
    b += tree(120, 640, 400, seed=69) + tree(1500, 650, 440, seed=70) + b5_wood_house(800, 640, 1.5) + fence(0, 300, 700) + b5_well(1230, 760, 1.2) + b5_kennel(1420, 780, 1.0)
    b += tarantass(380, 850, 1.3, 1) + footman(640, 900, 1.5, 1, arm=[(10, 60), (20, 100)]) + anna(900, 900, 1.5, 1, arm=[(30, 60), (40, 40)]) + elena(1060, 900, 1.5, 1)
    return b


def insarov_letters():
    b = b5_poor_room(night=False, dusk=True, seed=71) + g(table(0, 0, 440, 150, "#5a4630"), 860, 700, 1.0) + lamp(1000, 700, .75, "#c8603c") + b5_letters(800, 692, 5)
    b += insarov(560, 900, 1.65, 1, sit=True, seat="#4a2e1c", arm=[(30, 60), (90, 82)], arm2=[(10, 60), (60, 90)], tilt=6)
    b += sofa(1380, 820, 300, "#4a3a2a")
    return b


def elena_enters():
    b = b5_poor_room(night=False, dusk=True, wx=1160, seed=72) + b5_door(160, 640, 200, 460, open_=True) + g(table(0, 0, 260, 120, "#5a4630"), 1000, 720, 1.0) + b5_letters(1000, 712, 3)
    b += elena(440, 900, 1.6, 1, arm=[(20, 50), (30, 90)])
    b += insarov(800, 900, 1.7, -1, arm=[(-50, 20), (-110, 20)], arm2=[(-40, 60), (-90, 40)], tilt=-4)
    return b


def letters_table():
    b = b5_poor_room(night=False, dusk=True, wx=1180, seed=73) + g(table(0, 0, 460, 160, "#5a4630"), 800, 700, 1.0) + b5_letters(800, 692, 6) + lamp(960, 700, .7, "#c8603c", halo=False)
    b += elena(560, 900, 1.65, 1, arm=[(30, 50), (80, 62)], arm2=[(10, 56), (50, 80)]) + insarov(1130, 900, 1.7, -1, arm=[(-30, 60), (-60, 88)])
    return b


def embrace_take_me():
    b = b5_poor_room(night=False, dusk=True, wx=1080, seed=74) + glow(1200, 360, 520, "#f6c890", .3) + sofa(1340, 820, 280, "#4a3a2a")
    b += insarov(740, 900, 1.8, 1, arm=[(40, 70), (90, 50)], arm2=[(30, 70), (84, 52)], tilt=-2)
    b += elena(900, 900, 1.7, -1, arm=[(34, -6), (22, -40)], arm2=[(30, 4), (16, -26)], tilt=-4)
    return b


def passport_talk():
    b = b5_poor_room(night=False, dusk=True, wx=1150, seed=75) + g(table(0, 0, 400, 140, "#5a4630"), 800, 700, 1.0)
    b += "".join(circ(720 + i * 26, 690 - (i % 2) * 4, 12, "#c8c8d0", op(.9)) + circ(720 + i * 26, 690 - (i % 2) * 4, 7, "#e8e8f0") for i in range(5)) + path("M900 684 q30 -20 50 0", "none", GOLD, 4) + circ(960, 690, 12, GOLD)
    b += elena(480, 900, 1.65, 1, arm=[(20, 60), (50, 90)]) + insarov(1150, 900, 1.7, -1, arm=[(-30, 60), (-60, 80)], tilt=3)
    return b


def hair_gay():
    b = b5_poor_room(night=False, dusk=True, wx=900, seed=76) + glow(1000, 400, 520, "#f6c890", .3) + g(table(0, 0, 220, 100, "#5a4630"), 1260, 720, 1.0) + b5_mignonette(1260, 700, 1.0)
    b += insarov(660, 900, 1.8, 1, arm=[(30, 60), (60, 90)], tilt=-2) + elena(820, 900, 1.7, -1, arm=[(30, -4), (16, -50)], tilt=4)
    return b


def mignonette_alone():
    b = b5_poor_room(night=False, dusk=True, wx=1200, seed=77) + rect(0, 0, W, H, "#1a1840", 0, op(.18)) + sofa(760, 800, 380, "#4a3a2a")
    b += insarov(740, 810, 1.55, 1, sit=True, seat=None, arm=[(35, -4), (18, -36)], arm2=[(10, 50), (40, 70)], tilt=14)
    b += g(table(0, 0, 220, 100, "#5a4630"), 1180, 720, 1.0) + glow(1180, 600, 260, "#f8ecb8", .28) + b5_mignonette(1180, 700, 1.1)
    b += spots(78, 14, 300, 700, ["#f8f0c0"], 2, 4)
    return b


# ---------------------------------------------------------------- XXIV
def prosecutor():
    b = study(False, 79)
    b += insarov(520, 900, 1.65, 1, arm=[(30, 60), (40, 100)], tilt=4)
    b += oldman(1130, 900, 1.5, -1, sit=True, seat="#4a2e1c", coat="#6a4a3a", arm=[(-30, 60), (-80, 66)], arm2=[(0, 60), (-40, 80)]) + g(rect(-18, -10, 36, 22, "#d8b060", 3) + rect(-18, -10, 36, 6, "#8a6a30", 2), 1010, 780, 1.0)
    b += glow(1000, 400, 500, "#ffe0a0", .18)
    return b


def tea_evening():
    b = drawing_room(True, 80)
    b += samovar(1010, 690, .85) + cup(1100, 690, .9) + cup(920, 692, .9)
    b += elena(1200, 900, 1.65, -1, arm=[(-30, 54), (-72, 70)]) + insarov(520, 900, 1.65, 1, tilt=4, arm=[(10, 60), (20, 100)])
    b += shubin(1430, 900, 1.55, -1, arm=[(-6, 60), (-12, 100)]) + anna(790, 820, 1.4, 1, sit=True, seat=None, arm=[(20, 50), (50, 70)])
    return b


def piano_signal():
    b = drawing_room(True, 81)
    b += zoya(60, 880, 1.45, 1, sit=True, seat=None, arm=[(30, 40), (88, 20)])
    b += elena(1020, 900, 1.65, -1, arm=[(-30, 54), (-60, 70)]) + insarov(620, 900, 1.65, 1, tilt=4, arm=[(10, 60), (14, 100)])
    b += kurnatovsky(1480, 900, 1.5, -1, arm=[(-10, 60), (-20, 100)]) + nikolai(1330, 900, 1.45, -1, arm=[(-40, -20), (-76, -60)])
    return b


def fever_night():
    b = b5_poor_room(night=True, seed=82) + rect(0, 0, W, H, "#10182c", 0, op(.28))
    b += sofa(780, 800, 440, "#4a3a2a") + g(rect(-10, -3, 330, 24, "#2a2830", 12) + rect(-10, -26, 360, 36, "#5a2c30", 14), 640, 740, 1.0)
    b += ell(610, 700, 30, 34, SKIN) + path("M580 706 C578 664 632 664 636 694 C618 684 598 688 592 716 Z", "#14100e") + ell(570, 730, 56, 14, "#e8e0d0", op(.9))
    b += g(table(0, 0, 220, 100, "#4a3a2a"), 1220, 700, 1.0) + candle(1220, 692, .8) + glow(1220, 600, 260, "#ffb050", .22)
    b += g(oldman(0, 0, 1, 1, coat="#6a3a2a"), 1370, 880, 1.7, -1, op(.22))
    return b


# ---------------------------------------------------------------- XXV
def tailor_visits():
    b = study(True, 83)
    b += bersenev(560, 900, 1.6, 1, sit=True, seat="#4a2e1c", arm=[(30, 60), (70, 84)]) + paper_sheet(820, 640, 90, 60, -4, "#f1ead6") + books(900, 650, 3)
    b += peasant(1130, 900, 1.5, -1, coat="#3a3a44", arm=[(-20, 70), (-10, 100)]) + footman(1420, 900, 1.5, -1, arm=[(-5, 60), (-10, 100)])
    return b


def doctor_bed():
    b = b5_sickroom(False, 84, 1220) + glow(1000, 500, 600, "#ffe0a0", .16)
    b += man(640, 900, 1.6, 1, coat="#3a3a42", hair="#8a5a2a", style="short", moust="#8a5a2a", wide=.9, arm=[(40, 50), (96, 36)]) + specs(640, 900, 1.6, 1)
    b += bersenev(400, 900, 1.65, 1, tilt=6, arm=[(10, 60), (14, 100)]) + peasantwoman(1000, 900, 1.45, -1, arm=[(-20, 50), (-30, 80)])
    return b


def vigil_night():
    b = b5_poor_room(night=True, wx=1260, seed=85) + rect(0, 0, W, H, "#0c1024", 0, op(.3))
    b += bed(1250, 780, 1.1, quilt="#4a2c34", sheet="#c8c0b0") + b5_screen(940, 760, 440, 120, "#6a4a30")
    b += sofa(380, 800, 300, "#4a3a2a") + g(table(0, 0, 220, 100, "#4a3a2a"), 760, 720, 1.0)
    b += glow(700, 560, 460, "#ffc873", .35) + g(rect(-6, -48, 12, 48, "#f4efe2") + path("M-30 -52 L30 -52 L20 -110 L-20 -110 Z", "#5a8a5a") + path("M0 -112 C8 -140 4 -150 0 -150 C-4 -150 -8 -134 0 -112 Z", "#ffd04a"), 700, 700, 1.1)
    b += bersenev(540, 820, 1.55, 1, sit=True, seat=None, arm=[(30, 50), (90, 74)], arm2=[(10, 50), (70, 64)], tilt=8) + g(rect(0, -6, 60, 40, "#4a3a2a", 3) + rect(4, -2, 52, 32, "#e8e0c8", 2), 640, 668, 1.0)
    return b


def doorway_elena():
    b = b5_poor_room(night=False, wx=500, seed=86) + b5_door(1180, 720, 270, 520, open_=True) + rug(760, 840, 620, "#4a2a2c")
    b += elena(1330, 900, 1.6, -1, arm=[(10, 60), (-10, 96)]) + peasantwoman(1240, 920, 1.25, -1, arm=[(-4, 60), (-6, 100)])
    b += bersenev(580, 900, 1.7, 1, arm=[(30, -20), (50, -70)], arm2=[(30, -10), (60, -60)], tilt=-6) + sofa(200, 820, 300, "#4a3a2a")
    return b


def sofa_weeping():
    b = b5_sickroom(False, 87, 1330) + glow(700, 500, 560, "#ffe0a0", .16) + sofa(640, 840, 340, "#4a3a2a")
    b += elena(620, 850, 1.6, 1, sit=True, seat=None, arm=[(30, 14), (20, -28)], arm2=[(8, 30), (28, 40)], tilt=16) + bersenev(1010, 900, 1.65, -1, tilt=-6, arm=[(-30, 60), (-60, 76)])
    return b


def elena_screen():
    b = b5_sickroom(True, 88, 1280) + rect(0, 0, W, H, "#0c1024", 0, op(.22)) + b5_screen(390, 760, 430, 110, "#6a4a30") + glow(1000, 560, 520, "#ffc873", .2)
    b += elena(900, 900, 1.7, 1, tilt=14, arm=[(34, 22), (22, -26)], arm2=[(0, 70), (10, 110)]) + g(ell(0, 0, 60, 14, "#e8d8b0") + path("M-30 0 Q0 -50 30 0 Z", "#e8d8b0"), 300, 880, .9)
    return b


def bedside_mignonette():
    b = b5_sickroom(True, 89, 1300) + rect(0, 0, W, H, "#0c1024", 0, op(.25))
    b += g(table(0, 0, 200, 90, "#4a3a2a"), 600, 700, 1.0) + b5_mignonette(600, 690, 1.15) + glow(600, 600, 280, "#f8ecb8", .22) + candle(800, 700, .7)
    b += g(chair(0, 0, 1.0, "#4a2e1c", 1), 1010, 880, 1.45) + bersenev(960, 880, 1.6, 1, sit=True, seat=None, arm=[(30, 40), (92, 40)], tilt=10)
    return b


# ---------------------------------------------------------------- exports
SCENES_5 = [
    ("XXI", 1, "501_elena_window", elena_window),
    ("XXII", 1, "502_nikolai_mirror", nikolai_mirror),
    ("XXII", 2, "503_anna_nikolai_alone", anna_nikolai_alone),
    ("XXII", 15, "504_nikolai_speech", nikolai_speech),
    ("XXII", 24, "503_anna_nikolai_alone", anna_nikolai_alone),
    ("XXII", 32, "505_chaise_porch", chaise_porch),
    ("XXII", 33, "506_letter_grove", letter_grove),
    ("XXII", 35, "507_dinner_kurnatovsky", dinner_kurnatovsky),
    ("XXIII", 1, "508_moscow_house", moscow_house),
    ("XXIII", 2, "509_insarov_letters", insarov_letters),
    ("XXIII", 3, "510_elena_enters", elena_enters),
    ("XXIII", 14, "511_letters_table", letters_table),
    ("XXIII", 24, "512_embrace_take_me", embrace_take_me),
    ("XXIII", 37, "513_passport_talk", passport_talk),
    ("XXIII", 49, "514_hair_gay", hair_gay),
    ("XXIII", 63, "515_mignonette_alone", mignonette_alone),
    ("XXIV", 1, "516_prosecutor", prosecutor),
    ("XXIV", 3, "517_tea_evening", tea_evening),
    ("XXIV", 9, "518_piano_signal", piano_signal),
    ("XXIV", 10, "519_fever_night", fever_night),
    ("XXV", 1, "520_tailor_visits", tailor_visits),
    ("XXV", 9, "521_doctor_bed", doctor_bed),
    ("XXV", 14, "522_vigil_night", vigil_night),
    ("XXV", 21, "523_doorway_elena", doorway_elena),
    ("XXV", 26, "524_sofa_weeping", sofa_weeping),
    ("XXV", 46, "524_sofa_weeping", sofa_weeping),
    ("XXV", 63, "525_elena_screen", elena_screen),
    ("XXV", 71, "526_bedside_mignonette", bedside_mignonette),
]

PART_ART_5 = {"XXI": "501_elena_window", "XXII": "502_nikolai_mirror", "XXIII": "512_embrace_take_me", "XXIV": "518_piano_signal", "XXV": "523_doorway_elena"}

FIGURES_5 = [
    {"part": "XXII", "after": 33, "art": "506_letter_grove", "caption": "Elena writes to Insarov of her suitor", "caption_ru": "Елена пишет Инсарову о своём женихе"},
    {"part": "XXIII", "after": 8, "art": "510_elena_enters", "caption": "Elena comes to Insarov's room", "caption_ru": "Елена приходит в комнату Инсарова"},
    {"part": "XXIII", "after": 40, "art": "513_passport_talk", "caption": "The passport and the money", "caption_ru": "Паспорт и деньги"},
    {"part": "XXIV", "after": 3, "art": "517_tea_evening", "caption": "Tea at the Stakhovs'", "caption_ru": "Чай у Стаховых"},
    {"part": "XXV", "after": 14, "art": "522_vigil_night", "caption": "Bersenev keeps watch", "caption_ru": "Берсенев у постели больного"},
    {"part": "XXV", "after": 33, "art": "524_sofa_weeping", "caption": "Elena at the sick man's door", "caption_ru": "Елена у постели Инсарова"},
]

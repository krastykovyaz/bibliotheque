#!/usr/bin/env python3
"""Pictures 76-91 of The Captain's Daughter: the road with Masha, Zurin's quarters, the arrest and the commission, the Grinyov house, Tsarskoye Selo and the Empress."""
import math
from artlib import *
from scenelib import *
from cast import *


# ================================================================ shared pieces (all prefixed f)
def f_winter(sky_kind="pale", seed=5, horizon=540, firs=True, snowy=True):
    b = snow_sky(sky_kind) + hills_far(seed, horizon - 20) + snow_ground(horizon, seed)
    if firs:
        for i, (x, h) in enumerate(((90, 230), (210, 170), (1420, 210), (1530, 260), (1300, 150))):
            b += snowy_fir(x, horizon + 30 + (i % 2) * 14, h, seed + i)
    return b


def f_ruts(y0=700):
    return path(f"M0 {y0+60} C500 {y0+30} 1000 {y0+50} 1600 {y0+10}", "none", "#9fb0c4", 12, op(.5)) + path(f"M0 {y0+110} C500 {y0+80} 1000 {y0+100} 1600 {y0+60}", "none", "#9fb0c4", 12, op(.5))


def f_kib(x, y, s=1.0, rug="#7a3a2a", hood=True):
    """A wheeled kibitka (side view, opening to the right). Returns (back, front): draw the people between them."""
    back = ""
    if hood:
        back = g(path("M-168 -170 Q-150 -392 0 -382 Q150 -372 166 -170 Z", "#5a3a22") + path("M-148 -176 Q-132 -366 0 -356 Q132 -348 146 -176 Z", "#8a7a62")
                 + "".join(path(f"M{a} -180 Q{a*.9:.0f} -380 {a*.8:.0f} -372", "none", "#3a2616", 6) for a in (-100, 0, 100)), x, y, s)
    front = g(carriage_wheel(-110, -54, 54) + carriage_wheel(120, -54, 54) + path("M-180 -78 L-165 -200 L155 -200 L176 -78 Z", "#8a5a30")
              + rect(-156, -216, 308, 34, rug, 8) + line(-180, -80, 176, -80, "#3a2616", 8) + line(176, -100, 280, -90, "#17121a", 9), x, y, s)
    return back, front


def f_sky_autumn():
    return vgrad(0, 0, W, 560, "#9bb0c4", "#e8e0c8", "#f6e4b8")


def f_autumn_tree(x, base, h, seed=1):
    return tree(x, base, h, leaf=("#c8782a", "#d8a03a", "#a8502a", "#b88a30"), seed=seed)


def f_quarters(night=False, seed=2):
    """Zurin's hussar quarters: log walls, frosted window, stove, sabre and pelisse on the wall, a hussar's bed roll."""
    b = planked_room(night, seed, "#7a5a3a") + window_frost(1180, 130, 220, 260, night)
    b += stove(210, 660, 1.5) + rect(130, 160, 24, 20, "#3a2a20")
    b += g(line(0, 0, 0, 160, "#c8c8d0", 8) + rect(-9, -8, 18, 24, GOLD) + path("M-14 -12 L14 -12 L10 -26 L-10 -26 Z", "#6a4a2c"), 640, 190, 1.0, 1, 'transform-origin="0 0"') if False else ""
    b += line(560, 150, 760, 410, "#c8c8d0", 8) + rect(540, 134, 30, 24, GOLD) + rect(546, 138, 18, 14, "#6a4a2c")
    b += path("M860 160 L1000 160 L1020 400 L840 400 Z", "#2a4a8a") + "".join(circ(930, 190 + k * 36, 6, GOLD) for k in range(5)) + path("M840 160 Q930 120 1020 160", "none", "#8a8a90", 16)
    b += icon_corner(1440, 300, 1.0)
    b += rect(1300, 560, 220, 50, "#4a3220") + rect(1310, 610, 14, 110, "#4a3220") + rect(1496, 610, 14, 110, "#4a3220")
    return b


def f_pipe(x, y, s, flip, sh):
    """Pipe, in the local coordinates of a seated Zurin (head at sh-40), plus a little smoke."""
    b = line(30, sh - 18, 96, sh + 40, "#3a2616", 6) + path("M90 " + str(sh + 30) + " l22 6 l-4 24 l-22 -6 Z", "#5a3a22") + circ(104, sh + 28, 6, "#ff8a30", op(.8))
    b += "".join(ell(106 + k * 14, sh + 4 - k * 30, 14 + k * 4, 9 + k * 2, "#ffffff", op(f"{.4 - k * .08:.2f}")) for k in range(4))
    return g(b, x, y, s, flip)


def f_goblet(x, y, s, flip, hx, hy, wine="#8a1a2a"):
    return g(path("M-10 -26 L10 -26 L6 -6 L-6 -6 Z", "#e8eef4", e=op(.9)) + path("M-9 -24 L9 -24 L6 -12 L-6 -12 Z", wine) + line(0, -6, 0, 8, "#e8eef4", 3) + line(-8, 8, 8, 8, "#e8eef4", 3), x + flip * hx * s, y + hy * s, 1.1, 1)


def f_bottle(x, y, s=1.0, col="#2a5a3a"):
    return g(path("M-14 0 L-14 -70 L-6 -90 L-6 -118 L6 -118 L6 -90 L14 -70 L14 0 Z", col) + rect(-4, -122, 8, 8, "#c8a850") + rect(-14, -50, 28, 24, "#e8dcc0"), x, y, s)


def f_table_stuff(x, top, lampit=True):
    b = f_bottle(x - 130, top + 4, 1.0) + plate(x + 80, top + 4, "#b8602c", .9) + cup(x - 30, top + 4, .9)
    if lampit:
        b += lamp(x, top + 4, .75, "#d89a40")
    return b


def f_hall(night=False, seed=1):
    """A spacious hall of the commission: marble-coloured wall, three tall arched windows, columns, a portrait, a chequered floor."""
    b = rect(0, 0, W, 640, "#d6cdb6") + rect(0, 0, W, 640, "#6a5a44", e=op(.1))
    for x in (180, 640, 1100, 1480):
        b += rect(x, 90, 180, 410, "#4a3a28", 4) + vgrad(x + 14, 104, 152, 396, "#b8cce0", "#eef2f4") + path(f"M{x+14} 130 Q{x+90} 40 {x+166} 130 Z", "#b8cce0")
        b += line(x + 90, 104, x + 90, 500, "#4a3a28", 6) + line(x + 14, 290, x + 166, 290, "#4a3a28", 6)
    for x in (30, 440, 910, 1370, 1540):
        b += rect(x, 40, 34, 600, "#ece6d4") + rect(x - 8, 30, 50, 18, "#c8c0a8") + rect(x - 8, 628, 50, 20, "#c8c0a8")
    b += rect(0, 0, W, 38, "#c8b890") + rect(0, 640, W, 14, "#a89878")
    b += vgrad(0, 654, W, H - 654, "#8a7a64", "#4a3c30")
    for k in range(-8, 10):
        b += line(800 + k * 90, 654, 800 + k * 280, H, "#00000030", 3)
    for k in range(1, 6):
        yy = 654 + (H - 654) * (k / 6) ** 1.6
        b += line(0, yy, W, yy, "#00000028", 3)
    return b


def f_judges_table(x, top, w=760):
    b = table(x, top, w, H - top - 30, "#2e5a3e")
    b += paper_sheet(x - 220, top + 6, 120, 60, -6) + paper_sheet(x - 90, top + 14, 100, 56, 4) + paper_sheet(x + 150, top + 6, 130, 62, 8) + paper_sheet(x + 280, top + 12, 90, 50, -3)
    b += g(rect(-12, -26, 24, 26, "#17121a", 4) + path("M0 -26 Q20 -80 50 -100", "none", "#efe6d2", 4), x + 40, top + 14, 1)
    b += candle(x - 300, top + 8, .8)
    return b


def f_paper(x, y, w, h, rot=0):
    return paper_sheet(x, y, w, h, rot)


def f_cap(x, y, s=1.0, flip=1):
    """A white morning cap with a frill, on a woman's head (drawn in her local coordinates)."""
    return g(path("M-26 -280 C-34 -334 24 -344 34 -298 C12 -310 -10 -304 -16 -274 Z", "#fbf8f0") + path("M-30 -276 Q-20 -296 -6 -274 Q-12 -266 -26 -266 Z", "#ffffff") + path("M-28 -270 Q-34 -250 -20 -240", "none", "#e8e2d4", 6), x, y, s, flip)


def f_dog(x, y, s=1.0, flip=1):
    return g(ell(0, -30, 34, 20, "#fbf8f2") + ell(30, -48, 15, 14, "#fbf8f2") + path("M38 -60 l12 -14 l4 16 Z", "#e4ded0") + circ(36, -50, 2.5, INK) + circ(46, -46, 3, INK)
             + rect(-20, -22, 8, 22, "#fbf8f2") + rect(14, -22, 8, 22, "#fbf8f2") + path("M-32 -36 Q-52 -60 -40 -62", "none", "#fbf8f2", 8), x, y, s, flip)


def f_carriage(x, y, s=1.0, flip=1):
    b = carriage_wheel(-120, -70, 70, "#d8b050") + carriage_wheel(130, -60, 58, "#d8b050")
    b += path("M-200 -130 L-200 -310 Q-200 -346 -164 -346 L150 -346 Q186 -346 186 -310 L186 -130 Q0 -92 -200 -130 Z", "#2a4a7a")
    b += rect(-170, -320, 130, 110, "#c8dce8", 8) + rect(-10, -320, 130, 110, "#c8dce8", 8) + line(-210, -150, 190, -150, GOLD, 6) + path("M-210 -346 Q-10 -400 196 -346", "none", GOLD, 10)
    b += rect(190, -250, 110, 18, "#6a2a2a", 6) + rect(190, -234, 20, 80, "#6a2a2a") + path("M200 -346 L300 -346 L300 -300", "none", GOLD, 6) + line(190, -110, 360, -120, "#17121a", 8)
    return g(b, x, y, s, flip)


def f_palace(night=False):
    b = rect(0, 0, W, 650, "#d4d2d0") + rect(0, 0, W, 650, "#7a8aa8", e=op(.12))
    for x in range(40, W, 200):
        b += rect(x, 110, 150, 420, "#e8e4d8", 6) + rect(x + 14, 124, 122, 392, "#cfd2d4", 4) + rect(x - 4, 104, 158, 8, GOLD) + rect(x - 4, 528, 158, 8, GOLD)
    b += rect(0, 0, W, 60, "#e8e0c8") + rect(0, 60, W, 12, GOLD) + rect(0, 640, W, 12, GOLD) + rect(0, 530, W, 110, "#bfc0c2")
    b += vgrad(0, 652, W, H - 652, "#9a7a5a", "#4a3626")
    for k in range(-10, 12):
        b += line(800 + k * 80, 652, 800 + k * 260, H, "#00000030", 3)
    for k in range(1, 6):
        yy = 652 + (H - 652) * (k / 6) ** 1.6
        b += line(0, yy, W, yy, "#00000028", 3)
    return b


def f_chandelier(x, y, s=1.0):
    b = line(0, -200, 0, 0, "#5a4a2a", 5) + ell(0, 0, 90, 14, GOLD) + path("M-90 0 Q0 90 90 0", "none", GOLD, 7) + "".join(line(dx, 0, dx, -26, "#f4efe2", 8) + path(f"M{dx} -52 q8 12 0 26 q-8 -14 0 -26", "#ffd04a") for dx in (-80, -40, 0, 40, 80))
    return glow(x, y, 260 * s, "#ffd89a", .45) + g(b, x, y, s)


# ================================================================ 76
def f_76_travelling_masha():
    b = f_winter("pale", 11, 520)
    b += f_ruts(720) + snowfall(76, 70, .7)
    kb, kf = f_kib(620, 790, 2.0, "#7a3a2a", hood=False)
    b += g(horse(0, 0, 1, 1, "#6a3c24"), 1360, 810, 1.25)
    b += path("M1050 630 L1260 590", "none", "#17121a", 8) + path("M1050 700 L1250 650", "none", "#17121a", 6)
    b += kb
    b += rect(930, 620, 120, 120, "#6a4a2c", 6) + rect(930, 620, 120, 14, "#8a6a40", 6)
    b += masha(450, 760, 1.5, 1, sit=True, style="scarf", hair="#b8484a", dress="#d9a8b4", tilt=-4, arm=[(14, 60), (44, 96)], arm2=[(-6, 58), (30, 80)])
    b += grinyov_fur(700, 760, 1.5, 1, sit=True, arm=[(24, 70), (60, 100)], tilt=-5) + hat("fur", 700, 760, 1.5 * .98, 1, "#5a4a3a", sit=True)
    b += savelich(985, 740, 1.3, 1, sit=True, arm=[(36, 56), (110, 66)]) + hat("fur", 985, 740, 1.3 * .95, 1, "#3a2a1c", sit=True)
    b += path("M1124 556 Q1280 570 1410 548", "none", "#17121a", 3)
    b += kf
    # shawl over Masha's shoulders and a blanket over knees
    b += snowfall(77, 60, .8, 300, 900)
    return b


# ================================================================ 77
def f_77_zurin_recognised():
    b = f_quarters(False, 2)
    # door at the left, flung open
    b += rect(60, 280, 250, 380, "#1c1410") + glow(190, 480, 260, "#e8f0f8", .35) + path("M310 280 L400 300 L400 660 L310 660 Z", "#4a3220") + circ(380, 480, 8, GOLD)
    zy = 800
    b += zurin(1200, zy, 1.5, -1, sit=True, seat="#4a2e1c", arm=[(28, 40), (38, -15)], arm2=[(-8, 62), (10, 90)])
    b += f_pipe(1200, zy, 1.5 * 1.05, -1, -100 - 122 * 1.04)
    b += grinyov(520, zy, 1.65, 1, arm=[(50, 20), (104, -6)], arm2=[(34, 36), (84, 50)], tilt=-4) + hat("fur", 520, zy, 1.65 * .98, 1, "#5a4a3a")
    b += g(table(0, 0, 520, 215, "#8a6a44"), 920, zy - 215, 1) + f_table_stuff(920, zy - 215, False) + candle(1040, zy - 211, .9)
    b += g(rect(-15, -2, 30, 4, "#000") , 0, 0) if False else ""
    b += glow(1000, 480, 500, "#ffc873", .18)
    return b


# ================================================================ 78
def f_78_zurin_supper():
    b = f_quarters(True, 3)
    zy = 800
    b += zurin(1210, zy, 1.5, -1, sit=True, seat="#4a2e1c", arm=[(26, 36), (50, -4)], arm2=[(-8, 62), (10, 90)], tilt=2)
    b += grinyov(600, zy, 1.5, 1, sit=True, seat="#4a2e1c", arm=[(34, 20), (72, -38)], arm2=[(10, 60), (30, 100)], tilt=-3)
    b += g(table(0, 0, 560, 215, "#e9e2d0"), 900, zy - 215, 1) + f_table_stuff(900, zy - 215, True)
    b += f_goblet(1210, zy, 1.5 * 1.05, -1, 50, -226.9 - 4, "#8a1a2a")
    b += glow(900, 520, 700, "#ffc873", .3)
    return b


# ================================================================ 79
def f_79_parting_masha():
    b = f_winter("dawn", 21, 540, firs=False)
    b += log_wall(0, 520, 650, 150) + log_wall(1180, 1600, 650, 150) + fortress_gate(330, 700, 1.3, True) + snow_cap(0, 520, 520, 20) + snow_ground(650, 22, n=30)
    b += snowy_fir(1500, 690, 240, 3) + snowy_fir(80, 700, 180, 4)
    b += g(horse(0, 0, 1, 1, "#7a4a2a"), 1420, 790, 1.0)
    b += sledge(1080, 790, 1.15, 1, hood=True)
    b += path("M1280 700 L1390 660", "none", "#17121a", 6)
    b += grinyov_fur(560, 830, 1.7, 1, arm=[(30, 50), (76, 92)], arm2=[(-6, 62), (4, 112)], tilt=4) + hat("fur", 560, 830, 1.7 * .98, 1, "#5a4a3a")
    b += masha(820, 830, 1.7, -1, style="scarf", hair="#b8484a", dress="#d9a8b4", arm=[(26, 54), (74, 90)], arm2=[(-6, 58), (14, 98)], tilt=-3)
    b += savelich(1010, 840, 1.5, -1, arm=[(10, 60), (-30, 100)]) + hat("fur", 1010, 840, 1.5 * .95, -1, "#3a2a1c")
    b += snowfall(79, 60, .6)
    return b


# ================================================================ 80
def f_80_arrest_order():
    b = f_winter("grey", 31, 500, firs=False)
    # camp: tents, isbas, a fire
    for x, y, w, h, c in ((140, 600, 300, 200, "#cfc7b0"), (440, 580, 240, 160, "#bdb59c")):
        b += path(f"M{x-w/2} {y} L{x} {y-h} L{x+w/2} {y} Z", c) + path(f"M{x-24} {y} L{x} {y-h*.4:.0f} L{x+24} {y} Z", "#3a2a1c") + path(f"M{x-w/2} {y} L{x} {y-h} L{x+10} {y-h} L{x-w/2+30} {y} Z", "#ffffff", e=op(.35))
    b += isba(1420, 640, 1.2, 1, lit=True) + isba(1180, 600, .9, -1, lit=False)
    b += snowy_fir(780, 590, 190, 6)
    b += circ(740, 660, 24, "#3a2a1c") + glow(740, 650, 120, "#ffa040", .5) + path("M730 660 q10 -50 20 0 q-4 -16 -10 -4 Z", "#ffb040") + path("M742 540 q-30 -50 10 -100 q-20 50 22 100", "none", "#8a8a90", 16, op(.5))
    b += "".join(line(60 + k * 14, 770, 90 + k * 14, 700, "#3a3a3e", 4) for k in range(4))
    b += snow_ground(700, 33, ("#e8eef4", "#c4d0dc"), 40)
    zy = 820
    b += zurin(1010, zy, 1.65, -1, arm=[(20, 62), (44, 40)], arm2=[(-8, 62), (4, 112)]) + hat("fur", 1010, zy, 1.65 * 1.05, -1, "#2a2a2e")
    b += f_paper(912, 412, 70, 90, -6)
    b += grinyov(600, zy, 1.65, 1, arm=[(10, 70), (6, 126)], arm2=[(-8, 70), (-6, 124)], tilt=-5) + hat("fur", 600, zy, 1.65 * .98, 1, "#5a4a3a")
    b += hussar(1280, 860, 1.5, -1, arm=[(10, 70), (4, 120)]) + hat("fur", 1280, 860, 1.5 * 1.02, -1, "#2a2a2e", 1.03)
    b += soldier(1430, 880, 1.45, -1, coat="#2a4a8a", trousers="#e8e4d8", arm=[(10, 70), (4, 120)]) + hat("tricorn", 1430, 880, 1.45 * .96, -1, "#2a2a2e", .97)
    b += snowfall(80, 90, .7)
    return b


# ================================================================ 81
def f_81_under_guard():
    b = vgrad(0, 0, W, 600, "#9ea4a6", "#cfd0c8") + clouds(81, 5, 60, 240, "#ffffff", .35)
    b += hill(500, "#a8a690", 8, 20) + hill(540, "#8e8a74", 9, 16)
    b += vgrad(520, 0, 0, 0, "#000") if False else ""
    b += vgrad(540, W, 0, 0, "#000") if False else ""
    b += rect(0, 540, W, 360, "#8a7a5c") + vgrad(0, 560, W, 340, "#8c7c5e", "#4e4030")
    r = R(8)
    for _ in range(14):
        b += ell(r.uniform(0, W), r.uniform(560, 890), r.uniform(60, 190), r.uniform(8, 20), "#f0f4f6", op(.8))
    for _ in range(6):
        b += ell(r.uniform(100, W - 100), r.uniform(700, 880), r.uniform(70, 150), r.uniform(10, 18), "#8aa0ac", op(.8))
    b += path("M0 720 C400 700 900 740 1600 700", "none", "#5a4a34", 22, op(.5)) + path("M0 790 C400 770 900 810 1600 770", "none", "#5a4a34", 22, op(.5))
    b += tufts(9, 580, 890, 30, "#7a7a44") + bare_tree(150, 590, 300, 1) + bare_tree(1500, 580, 260, 2, ) + bare_tree(1400, 560, 200, 3)
    kb, kf = f_kib(700, 850, 1.9, "#4a4a52", True)
    b += g(horse(0, 0, 1, 1, "#5a3a24"), 1340, 820, 1.15) + path("M1050 700 L1250 640", "none", "#17121a", 6)
    b += kb
    fy = 850 - 216 * 1.9 + 125 + 2
    b += soldier(560, fy, 1.25, 1, sit=True, arm=[(16, 56), (30, 20)]) + line(560 + 30 * 1.2, fy - 20 * 1.2 - 222 * 1.2 + 30, 560 + 30 * 1.2, fy - 720 * 0.0 - 520, "#2a2a2e", 5)
    b += grinyov(710, fy, 1.25, 1, sit=True, arm=[(14, 70), (30, 112)], arm2=[(-4, 64), (10, 100)], tilt=8)
    b += soldier(870, fy, 1.25, 1, sit=True, arm=[(16, 56), (30, 20)]) + line(870 + 30 * 1.2, fy - 20 * 1.2 - 222 * 1.2 + 30, 870 + 30 * 1.2, fy - 520, "#2a2a2e", 5)
    b += kf
    b += snowfall(81, 20, .5, 0, 600)
    return b


# ================================================================ 82
def f_82_commission_hall():
    b = f_hall()
    # portrait of the Empress
    b += g(rect(-60, -80, 120, 160, GOLD, 6) + rect(-50, -70, 100, 140, "#3a2a3a") + ell(0, -20, 22, 28, "#e4b89a") + path("M-40 70 Q0 10 40 70 Z", "#6a2a3a"), 800, 220, 1.0)
    zy = 810
    b += judge_old(1230, zy, 1.5, -1, sit=True, seat="#4a2e1c", arm=[(20, 70), (-4, 96)]) + general(1230, zy, 0, -1) if False else ""
    b += general(1260, zy, 1.5, -1, sit=True, seat="#5a2e34", arm=[(20, 70), (-4, 92)])
    b += judge_young(1010, zy, 1.5, -1, coat="#2a5a3a", sit=True, seat="#5a2e34", arm=[(20, 70), (-6, 92)], arm2=[(-8, 62), (10, 90)])
    b += clerk(770, zy + 4, 1.45, -1, sit=True, seat="#5a2e34", arm=[(12, 80), (-24, 102)], arm2=[(-8, 62), (-30, 100)], tilt=6)
    b += f_judges_table(1000, 600, 820)
    b += grinyov(400, 830, 1.65, 1, arm=[(10, 70), (4, 126)], arm2=[(-8, 70), (-6, 124)], tilt=2)
    b += soldier(240, 840, 1.5, 1, arm=[(18, 40), (24, -20)]) + line(264, 560, 264, 800, "#2a2a2e", 5)
    return b


# ================================================================ 83
def f_83_judgement():
    b = f_hall(seed=2)
    b += g(rect(-60, -80, 120, 160, GOLD, 6) + rect(-50, -70, 100, 140, "#3a2a3a") + ell(0, -20, 22, 28, "#e4b89a") + path("M-40 70 Q0 10 40 70 Z", "#6a2a3a"), 800, 220, 1.0)
    zy = 810
    b += general(430, zy, 1.5, 1, sit=True, seat="#5a2e34", arm=[(20, 70), (10, 94)], tilt=6)
    b += judge_old(660, zy, 1.5, -1, sit=True, seat="#5a2e34", arm=[(20, 70), (4, 92)], tilt=4)
    b += judge_young(870, zy, 1.5, -1, coat="#2a5a3a", sit=True, seat="#5a2e34", arm=[(20, 70), (4, 92)])
    b += f_judges_table(660, 600, 900)
    b += grinyov(1260, 840, 1.7, -1, arm=[(10, 70), (4, 126)], arm2=[(-8, 70), (-6, 124)], tilt=14)
    b += soldier(1450, 850, 1.5, -1, arm=[(18, 40), (24, -20)]) + line(1424, 570, 1424, 810, "#2a2a2e", 5)
    return b


# ================================================================ Grinyov house
def f_house_room(night=False, seed=3):
    b = wall("#8a7c5c", "#7a6c4c", "#4a3020", 650)
    b += rect(0, 440, W, 14, "#5a4a30") + rect(0, 0, W, 30, "#6a5a3a")
    b += window(1120, 110, 260, 330, ("#0e1230", "#2a2c58") if night else ("#aebcc8", "#eef0ee"), rain=False, seed=seed, curtain="#6a3040", garden=False)
    if not night:
        b += "".join(circ(1130 + (k * 61) % 240, 130 + (k * 47) % 280, 3, "#fff", op(.8)) for k in range(14))
    else:
        b += "".join(circ(1130 + (k * 61) % 240, 130 + (k * 47) % 200, 2.2, "#f4ecd0") for k in range(10))
    b += rug(800, 840, 760, "#5a2a3c")
    return b


# ================================================================ 84
def f_84_masha_with_parents():
    b = f_house_room(False, 4) + icon_corner(300, 330, 1.5) + path("M180 160 L420 160 L400 200 L200 200 Z", "#e8e0cc", e=op(.9))
    b += g(frame(0, 0, 150, 120, "#4a5a50"), 520, 190, 1.0) + g(frame(0, 0, 100, 130, "#5a4a60"), 1020, 220, 1.0)
    zy = 830
    b += mother(620, zy, 1.7, 1, arm=[(34, 40), (66, 12)], arm2=[(30, 70), (56, 96)], tilt=-3)
    b += masha(850, zy, 1.7, 1, arm=[(26, 54), (66, 92)], arm2=[(-6, 58), (14, 98)], tilt=-4, dress="#d9a8b4")
    b += father(1090, zy, 1.7, -1, arm=[(30, 50), (62, 92)], arm2=[(-8, 62), (10, 104)])
    b += sofa(1290, 780, 230, "#5a2e34") if False else ""
    b += lamp(1450, 700, .7, "#d89a40", halo=False) + g(table(0, 0, 150, 120, "#7a5a3a"), 1450, 710, 1.0)
    b += glow(500, 400, 500, "#ffc873", .15)
    return b


# ================================================================ 85
def f_85_court_calendar():
    b = f_house_room(True, 5) + icon_corner(330, 330, 1.4)
    b += glow(800, 480, 760, "#ffc873", .33)
    b += g(sofa(0, 0, 400, "#5a2e34"), 1180, 760, 1.5)
    fy = 840
    b += father(1180, fy, 1.5, -1, sit=True, arm=[(20, 70), (-34, 96)], arm2=[(-8, 64), (-30, 100)], tilt=-6)
    # book in his hand
    b += g(rect(-4, -22, 54, 38, "#7a3a2a", 3) + rect(0, -18, 46, 30, "#efe6d2", 2) + line(23, -18, 23, 12, "#7a3a2a", 3), 1180 - 12 * 1.5 - 4, fy - 138 * 1.5 + 10, 1.5, -1)
    b += mother(420, fy, 1.5, 1, sit=True, seat="#4a2e1c", arm=[(10, 60), (36, 92)], arm2=[(-6, 58), (14, 98)])
    b += masha(660, fy + 4, 1.45, 1, sit=True, seat="#4a2e1c", arm=[(10, 60), (36, 92)], arm2=[(-6, 58), (14, 98)], tilt=-4)
    b += g(table(0, 0, 300, 170, "#7a5a3a"), 940, 700, 1.0) + lamp(940, 700, .85, "#e0a04a") + book_stack(1010, 700) if False else ""
    b += g(table(0, 0, 300, 170, "#7a5a3a"), 940, 700, 1.0) + lamp(940, 700, .85, "#e0a04a")
    return b


# ================================================================ 86
def f_86_sofia_station():
    b = f_sky_autumn() + hill(470, "#a89a6a", 14, 20) + hill(520, "#8a7a4a", 15, 16)
    for i, x in enumerate((120, 300, 460, 1440, 1540)):
        b += f_autumn_tree(x, 600 + (i % 2) * 40, 330 + (i % 3) * 50, 20 + i)
    b += vgrad(540, 0, 0, 0, "#000") if False else ""
    b += rect(0, 560, W, 340, "#9a8a52") + vgrad(0, 560, W, 340, "#9a8a54", "#5e5030") + tufts(16, 600, 890, 40, "#c8a850")
    b += path("M0 780 C400 700 800 700 1100 640 L1240 660 C900 740 500 840 0 900 Z", "#c8b48a", e=op(.9))
    # the house with a porch
    hx = 1220
    b += g(house(0, 0, 1, "#e4d4a8", "#6a3a2a", False), hx, 660, 1.45)
    b += g(rect(-60, -110, 120, 110, "#4a3024") + path("M-84 -110 L0 -176 L84 -110 Z", "#6a3a2a") + rect(-84, -118, 168, 10, "#f4eedc") + rect(-86, 0, 172, 14, "#cfc6b0") + rect(-70, -110, 10, 110, "#f4eedc") + rect(60, -110, 10, 110, "#f4eedc"), hx + 8, 700, 1.0) if False else ""
    b += anna(hx + 6, 700, 1.0, -1, arm=[(20, 50), (44, 40)]) if False else ""
    # mail coach
    b += g(carriage_wheel(-110, -54, 54) + carriage_wheel(120, -54, 54) + rect(-170, -130, 340, 50, "#2a3a2a", 10) + path("M-170 -130 L-150 -250 L120 -250 L170 -130 Z", "#3a4a3a") + rect(-130, -230, 220, 70, "#d8c8a0", 4) + rect(150, -180, 60, 40, "#3a2a1a") + line(170, -110, 270, -80, "#17121a", 10), 340, 800, 1.5)
    b += g(horse(0, 0, 1, 1, "#6a3c24"), 880, 800, .9) + g(horse(0, 0, 1, 1, "#8a8a82"), 760, 780, .85)
    b += man(0, 0, 0) if False else ""
    b += soldier(1020, 820, 1.35, -1, coat="#3a4a6a", trousers="#2a2420", arm=[(20, 50), (-20, 90)], moust="#4a3a2a") if False else ""
    b += savelich(1030, 830, 1.0, 1) if False else ""
    b += masha(1040, 850, 1.5, 1, dress="#7a8aa8", hair="#b8905a", arm=[(18, 62), (34, 100)], arm2=[(-10, 60), (4, 104)], tilt=3)
    b += hat("fur", 1040, 850, 1.5 * .94, 1, "#5a4a3a") if False else ""
    b += footman(560, 840, 1.4, 1, coat="#3a4a6a", arm=[(20, 50), (60, 70)], arm2=[(-8, 62), (-4, 104)])
    b += g(rect(-40, -34, 80, 34, "#8a5a30", 4) + rect(-40, -34, 80, 6, "#5a3a1c"), 620, 856, 1.0)
    # falling leaves
    r = R(86)
    b += "".join(ell(r.uniform(0, W), r.uniform(100, 880), 9, 5, r.choice(["#d8a03a", "#c8782a", "#a8502a"]), op(.8)) for _ in range(26))
    return b


# ================================================================ 87
def f_87_garden_lady():
    b = vgrad(0, 0, W, 600, "#a8bcd0", "#f0e6cc", "#f8e6b8") + glow(300, 300, 700, "#ffe6a0", .3)
    b += hill(470, "#9a9a68", 31, 18) + hill(520, "#7a8a50", 32, 18)
    # obelisk monument behind
    b += rect(1190, 470, 130, 40, "#cfc8b4") + rect(1214, 450, 82, 30, "#e0dac8") + path("M1226 450 L1244 130 L1268 130 L1286 450 Z", "#d8d0bc") + path("M1244 130 L1256 90 L1268 130 Z", "#d8d0bc") + circ(1256, 270, 10, GOLD)
    for i, x in enumerate((60, 220, 420, 1000, 1480, 1560)):
        b += f_autumn_tree(x, 570 + (i % 3) * 50, 360 + (i % 3) * 80, 40 + i)
    b += rect(0, 540, W, 360, "#8a8a50") + vgrad(0, 540, W, 360, "#8a8a50", "#4e5a30") + tufts(31, 580, 890, 36, "#c8a850")
    b += path("M640 540 L900 540 L1500 900 L0 900 Z".replace("1500", "1400"), "#cdbb90", e=op(.9))
    b += path("M0 880 C300 800 600 700 760 560 L860 560 C1000 700 1300 800 1600 860", "none", "#f0e6cc", 4, op(.3))
    b += rect(930, 700, 240, 16, "#4a2e1c") + rect(930, 664, 240, 10, "#4a2e1c") + rect(944, 716, 12, 50, "#4a2e1c") + rect(1144, 716, 12, 50, "#4a2e1c")
    b += masha(560, 850, 1.7, 1, dress="#d9a8b4", hair="#b8905a", arm=[(22, 56), (56, 88)], arm2=[(-6, 58), (14, 98)], tilt=2)
    b += catherine(940, 850, 1.7, -1, arm=[(20, 60), (50, 100)], arm2=[(-8, 62), (4, 100)]) + f_cap(940, 850, 1.7 * .98, -1)
    b += f_dog(1130, 850, 1.3, -1)
    r = R(87)
    b += "".join(ell(r.uniform(0, W), r.uniform(100, 880), 9, 5, r.choice(["#d8a03a", "#c8782a", "#a8502a"]), op(.8)) for _ in range(22))
    return b


# ================================================================ 88
def f_88_court_carriage():
    b = f_sky_autumn() + hill(480, "#a89a6a", 41, 18)
    for i, x in enumerate((100, 1500, 1570)):
        b += f_autumn_tree(x, 600, 360, 50 + i)
    b += rect(0, 580, W, 320, "#9a8a52") + vgrad(0, 580, W, 320, "#8e8a58", "#5a5434") + tufts(41, 620, 890, 30, "#c8a850")
    # the house front with door and a window
    b += rect(840, 300, 700, 340, "#e0d0a8") + path("M810 304 L1190 190 L1570 304 Z", "#6a3a2a") + rect(840, 630, 700, 24, "#bfb090")
    for k in range(6):
        b += line(840, 330 + k * 56, 1540, 330 + k * 56, "#00000010", 2)
    # doorway (dark), Anna inside
    b += rect(930, 380, 160, 252, "#2a1c16") + path("M930 380 Q1010 318 1090 380 Z", "#2a1c16") + glow(1010, 520, 140, "#ffc873", .35)
    b += anna(1010, 630, 1.3, -1, arm=[(30, 20), (50, -40)], arm2=[(10, 30), (30, -10)], tilt=-4)
    b += rect(920, 626, 180, 22, "#cfc6b0")
    # window with Masha looking out
    b += rect(1270, 340, 170, 190, "#2a1c16") + masha(1356, 620, 1.2, -1, arm=[(26, 56), (50, 40)], arm2=[(-4, 50), (10, 40)], tilt=-4) + rect(1250, 300, 210, 40, "#e0d0a8") + rect(1250, 530, 210, 110, "#e0d0a8") + rect(1250, 340, 20, 190, "#e0d0a8") + rect(1440, 340, 20, 190, "#e0d0a8")
    b += rect(1262, 332, 186, 8, "#4a3220") + rect(1262, 530, 186, 14, "#4a3220") + line(1262, 340, 1262, 530, "#4a3220", 8) + line(1448, 340, 1448, 530, "#4a3220", 8) + line(1355, 340, 1355, 530, "#4a3220", 6)
    b += path("M1250 330 L1345 330 L1250 640 Z", "#7a2a34", e=op(.0))
    # court carriage and white horses facing left
    b += g(horse(0, 0, 1, -1, "#f0ece2"), 270, 800, 1.0) + g(horse(0, 0, 1, -1, "#e4e0d4"), 380, 780, .95)
    b += f_carriage(800, 850, 1.1, -1)
    b += footman(1100, 860, 1.5, -1, arm=[(20, 60), (-20, 94)], arm2=[(-8, 62), (4, 104)]) + hat("wig", 1100, 860, 1.5, -1, "#e8e4dc")
    r = R(88)
    b += "".join(ell(r.uniform(0, W), r.uniform(100, 880), 9, 5, r.choice(["#d8a03a", "#c8782a", "#a8502a"]), op(.8)) for _ in range(14))
    return b


# ================================================================ 89
def f_89_empress_toilette():
    b = f_palace() + f_chandelier(800, 260, 1.0)
    # draped door at the left
    b += rect(40, 140, 220, 500, "#2a1c20") + path("M20 120 L280 120 L280 160 Q150 200 20 160 Z", "#7a2a34") + path("M20 120 L110 120 L90 640 L20 640 Z", "#7a2a34") + path("M190 120 L280 120 L280 640 L210 640 Z", "#7a2a34")
    zy = 820
    # mirror on the toilet-table
    tx, ttop = 1300, zy - 210
    b += catherine(1000, zy, 1.5, 1, sit=True, seat="#7a2a3a", dress="#e4e0ec", arm=[(30, 60), (80, 40)], arm2=[(-8, 62), (30, 90)]) + f_cap(1000, zy, 1.5 * .98, 1)
    b += g(table(0, 0, 400, 210, "#d8b8c0"), tx, ttop, 1)
    b += rect(tx - 14, ttop - 120, 28, 120, "#8a6a30") + ell(tx, ttop - 260, 120, 160, GOLD) + ell(tx, ttop - 260, 104, 144, "#d4e2ec") + path(f"M{tx-60} {ttop-340} Q{tx-10} {ttop-380} {tx+60} {ttop-330}", "none", "#ffffff", 10, op(.5))
    b += ell(tx - 28, ttop - 280, 22, 28, "#e4b89a", op(.8)) + path(f"M{tx-52} {ttop-290} Q{tx-28} {ttop-330} {tx} {ttop-286} Z", "#fbf8f0", e=op(.85))
    b += candle(tx + 130, ttop + 4, .9) + candle(tx - 150, ttop + 4, .9) + g(rect(-30, -18, 60, 18, "#c79a4a", 4) + ell(0, -20, 24, 8, "#e8dcc0"), tx + 20, ttop + 2, 1)
    # courtiers at the back
    b += courtier(1520, 800, 1.35, -1) + hat("wig", 1520, 800, 1.35, -1, "#f0ece4")
    b += courtier(760, 790, 1.35, 1, coat="#3a5a7a") + hat("wig", 760, 790, 1.35, 1, "#f0ece4")
    b += palashka(870, 790, 1.35, 1, dress="#7a6a9a", hair="#cfc4b4", style="bun") if False else ""
    # Masha led in
    b += footman(480, 830, 1.5, 1, arm=[(-20, 50), (-70, 80)], arm2=[(-8, 62), (4, 104)]) + hat("wig", 480, 830, 1.5, 1, "#f0ece4")
    b += masha(340, 840, 1.55, 1, arm=[(20, 55), (74, 86)], arm2=[(-6, 58), (14, 98)], tilt=4, dress="#d9a8b4")
    return b


# ================================================================ 90
def f_90_masha_at_feet():
    b = f_palace()
    b += window(1100, 150, 280, 330, ("#9bb0c4", "#f0e6cc"), rain=False, seed=9, curtain="#7a2a34", garden=True) + f_chandelier(780, 240, .9)
    zy = 830
    b += masha(640, zy, 1.7, 1, sit=True, dress="#d9a8b4", arm=[(24, 50), (70, 10)], arm2=[(10, 60), (50, 30)], tilt=-8)
    b += f_paper(640 + 78 * 1.6, zy - 220 * 1.6 + 6, 60, 78, 12)
    b += catherine(1020, zy, 1.7, -1, arm=[(20, 60), (60, 114)], arm2=[(-8, 62), (4, 100)], tilt=-4) + f_cap(1020, zy, 1.7 * .98, -1)
    b += courtier(1450, 800, 1.3, -1) + hat("wig", 1450, 800, 1.3, -1, "#f0ece4")
    b += rect(60, 580, 160, 90, "#7a2a34", 10) if False else ""
    return b


# ================================================================ 91
def f_91_framed_letter():
    b = wall("#6a5238", "#5e462e", "#3a2616", 650)
    b += rect(0, 440, W, 12, "#4a3220") + rect(0, 0, W, 28, "#4a3220")
    # evening window light from the left
    b += window(110, 130, 250, 320, ("#e07a4a", "#f6c878"), rain=False, seed=12, curtain="#5a2a34", garden=False)
    b += glow(235, 290, 600, "#ffb868", .35)
    b += path("M110 450 L360 450 L620 900 L-20 900 Z", "#ffcf80", e=op(.22))
    b += g(rect(0, 0, 150, 220, "#4a3220", 4), 1380, 430, 1.0) if False else ""
    # the framed letter
    fx, fy = 1100, 190
    b += glow(fx + 100, fy + 130, 360, "#ffc873", .3)
    b += rect(fx - 22, fy - 22, 244, 304, "#8a6a30", 6) + rect(fx - 10, fy - 10, 220, 280, "#e8d8b0", 3) + rect(fx, fy, 200, 260, "#f1e6c4")
    for k in range(13):
        b += line(fx + 22, fy + 30 + k * 16, fx + 178 - (k % 4) * 18, fy + 30 + k * 16, "#5a4a3a", 2)
    b += path(f"M{fx+22} {fy+14} q20 -10 40 4 q20 10 40 -4", "none", "#5a4a3a", 3) + circ(fx + 150, fy + 238, 14, "#a82a2a") + line(fx + 20, fy + 232, fx + 100, fy + 224, "#5a4a3a", 3)
    b += path(f"M{fx} {fy} L{fx+60} {fy} L{fx} {fy+90} Z", "#ffffff", e=op(.14)) + path(f"M{fx+200} {fy+170} L{fx+200} {fy+260} L{fx+130} {fy+260} Z", "#ffffff", e=op(.1))
    # furniture: old cabinet, chair, candle on a side table
    b += rect(1400, 330, 170, 330, "#4a2e1c", 6) + rect(1412, 344, 146, 150, "#6a4a30") + rect(1412, 506, 146, 140, "#6a4a30") + circ(1486, 500, 6, GOLD)
    b += books(1420, 330, 4) if False else ""
    b += chair(500, 720, 1.2, "#4a2e1c", 1)
    # floor
    b += vgrad(0, 650, W, 250, "#4a3624", "#241608") + "".join(line(800 + (x - 800) * .5, 650, x, H, "#000", 3, op(.25)) for x in range(-500, 2300, 150)) + rug(800, 850, 700, "#5a2a3c")
    # descendants
    b += grinyov(780, 840, 1.6, 1, coat="#3a3a4a", hair="#7a5a36", arm=[(10, 70), (30, 120)], arm2=[(-8, 62), (4, 112)], tilt=-4)
    b += masha(960, 840, 1.55, 1, dress="#8a98b8", hair="#6a4a2a", arm=[(14, 60), (30, 100)], arm2=[(-6, 58), (14, 98)], tilt=-3)
    b += child(640, 840, 2.4, 1, col="#a8484a", hair="#b8905a", arm=[(14, 60), (30, 100)])
    b += glow(1050, 460, 500, "#ffc873", .15) + rect(0, 0, W, H, "#ff9a40", e=op(.05))
    return b


PICS = {
    "76_travelling_masha": f_76_travelling_masha,
    "77_zurin_recognised": f_77_zurin_recognised,
    "78_zurin_supper": f_78_zurin_supper,
    "79_parting_masha": f_79_parting_masha,
    "80_arrest_order": f_80_arrest_order,
    "81_under_guard": f_81_under_guard,
    "82_commission_hall": f_82_commission_hall,
    "83_judgement": f_83_judgement,
    "84_masha_with_parents": f_84_masha_with_parents,
    "85_court_calendar": f_85_court_calendar,
    "86_sofia_station": f_86_sofia_station,
    "87_garden_lady": f_87_garden_lady,
    "88_court_carriage": f_88_court_carriage,
    "89_empress_toilette": f_89_empress_toilette,
    "90_masha_at_feet": f_90_masha_at_feet,
    "91_framed_letter": f_91_framed_letter,
}

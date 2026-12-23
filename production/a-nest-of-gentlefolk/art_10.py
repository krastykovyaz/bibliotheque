#!/usr/bin/env python3
"""art_10.py: the extra pictures for the pieces cut out of over-long scenes (blocks 04-09) of A Nest of Gentlefolk."""
from artbase import *
import math
from art_04 import lean, clip, armchair, stool, open_window, portrait, nettles, swallow, sunbeams, dust, apraksey, smoke, bee, cage
from art_07 import icon, door, lying_man
from art_08 import room_night, room_day
from art_09 import hp, hand_at, kneel, veil, church_in, candle_stand, gs


def rider(hx, hy, s_h, flip, who, s_m=1.0, **k):
    """man sitting on a horse drawn by horse(hx, hy, s_h, flip): the saddle is at the horse's back."""
    return who(hx + flip * 10 * s_h, hy - 190 * s_h + 96 * s_m, s_m, flip, sit=True, **k)


def ribbons(x, y, s=1.0):
    return g(ell(0, 0, 40, 18, "#e8dcc4") + ell(0, -12, 28, 18, "#f2e8d0") + path("M-30 -4 Q-60 20 -48 50 M30 -4 Q60 20 48 50", "none", "#b8582a", 7) + path("M-24 -20 Q0 -34 24 -20", "none", "#b8582a", 6), x, y, s)


def pastel(x, y, s, who):
    """an oval pastel portrait: who = 'father' or 'mother'."""
    b = ell(0, 0, 128, 156, "#c9a24a") + ell(0, 0, 114, 142, "#e6dcc4")
    if who == "father":
        b += path("M-70 120 C-60 60 60 60 70 120 Z", "#8a8aa6") + rect(-14, 40, 28, 34, "#e8c8a8") + ell(0, -8, 44, 54, "#ecccae") + path("M-48 -20 C-60 -70 56 -76 50 -20 C40 -52 -30 -56 -48 -20 Z", "#5a4030")
        b += "".join(circ(-52 + k * 8, -24 + (k % 2) * 18, 9, "#5a4030") for k in range(3)) + path("M-18 -14 q8 -6 14 0 M8 -14 q8 -6 14 0", "none", "#3a2a22", 3) + path("M-10 24 q10 6 22 0", "none", "#a8584a", 4)
    else:
        b += path("M-80 120 C-66 56 66 56 80 120 Z", "#f4f0e6") + rect(-12, 40, 24, 30, "#f0d6c0") + ell(0, -8, 38, 50, "#f2dcc8") + path("M-42 -10 C-50 -70 50 -70 42 -10 C30 -44 -30 -44 -42 -10 Z", "#7a5a3a")
        b += path("M-16 -12 q7 -5 12 0 M6 -12 q7 -5 12 0", "none", "#6a5a52", 3) + path("M-8 24 q8 5 18 0", "none", "#b8685a", 4) + circ(36, 74, 13, "#fbf8f0") + circ(36, 74, 6, "#e8c8c8")
    return g(b, x, y, s)


def window_dusk(x, y, w, h, seed):
    inner = vgrad(x, y, w, h, "#5a6aa8", "#f0a890", "#f8dcb0") + tree(x + w * .3, y + h, h * .6, seed=seed, leaf=("#2e4a38", "#3a5a40", "#264030")) + circ(x + w * .8, y + h * .3, 3, "#fff", op(.9))
    return window(x, y, w, h, ("#5a6aa8", "#f0a890"), rain=False, curtain="#6a3040", seed=seed, garden=True)


# ------------------------------------------------------------------ 04
def old_garden_pond():
    b = sky("day") + clouds(201, 4, 60, 220, "#ffffff", .6) + hill(400, "#6a8a5a", 202, 16) + grass(430, ("#6a8a48", "#3e5a30"), 203, 70)
    b += vgrad(660, 470, 940, 170, "#8ab0c8", "#5a7e90") + "".join(line(780 + k * 90, 500 + (k * 37) % 100, 860 + k * 90, 500 + (k * 37) % 100, "#cfe4ee", 3, op(.5)) for k in range(8))
    r = R(204)
    for _ in range(46):
        rx = r.uniform(640, 1560)
        ry = r.choice([470, 480, 640, 650]) + r.uniform(-8, 10)
        b += line(rx, ry, rx + r.uniform(-8, 8), ry - r.uniform(70, 140), "#b0583a", 4) + ell(rx, ry - 130, 5, 18, "#7a3a28")
    for i, (tx, tb, th) in enumerate(((80, 640, 560), (320, 560, 420), (560, 520, 360), (1470, 600, 480))):
        b += tree(tx, tb, th, "#2a1e16", ("#3a5a2c", "#486a36", "#2e4a26"), seed=205 + i)
    b += rect(0, 650, W, 250, "#5a7a3a", e=op(.35)) + path("M300 900 C500 760 760 700 1020 690 L1090 710 C860 740 700 800 620 900 Z", "#bfa978", e=op(.85))
    b += nettles(206, 700, 900, 50) + "".join(path(f"M{x} 700 q-6 -50 {k*6-12} -90", "none", "#4a6a30", 5) for k, x in enumerate(range(100, 1500, 90))) if False else nettles(206, 700, 900, 50)
    b += lavretsky(720, 870, 1.45, 1, arm=[(14, 66), (40, 100)], arm2=[(-4, 60), (-6, 108)], tilt=-2)
    b += apraksey(1260, 800, 1.1)
    b += nettles(207, 860, 900, 30)
    return b


def hen_dinner_anton():
    b = wall("#8a7a58", "#7a6a4a", "#3a2616", 660) + rug(800, 850, 760, "#5a3a3a")
    out = vgrad(120, 140, 260, 330, "#e8c898", "#f6e2b8") + tree(210, 470, 250, seed=211)
    b += open_window(120, 140, 260, 330, out, "#3a2618", leaf=False) + glow(250, 300, 420, "#ffd8a0", .3)
    b += g(table(0, 0, 560, 190, "#ece4d0"), 760, 620, 1.0)
    b += g(plate(0, 0, "#c89048", 1.1), 770, 640, 1.0) + g(rect(-12, -50, 24, 50, "#d8e4ea", 6) + rect(-5, -64, 10, 16, "#d8e4ea"), 600, 636, 1.0)
    b += g(rect(-14, -22, 28, 22, "#7a7a82", 3) + rect(-18, 0, 36, 5, "#5a5a62"), 920, 640, 1.0) + g(cup(0, 0, 1.6), 900, 640, 1.0) + samovar(560, 620, .9)
    b += chair(1120, 820, 1.5, "#4a2e1c", -1)
    b += lavretsky(1100, 820, 1.5, -1, sit=True, arm=[(-40, 52), (-90, 18)], arm2=[(-8, 60), (-30, 100)])
    ax, ay = hand_at(1330, 880, 1.4 * .92, -1, -14, 54, .96)
    b += anton(1330, 880, 1.4, -1, arm=[(-12, 62), (-8, 56)], arm2=[(-4, 62), (-14, 108)], tilt=-3)
    b += g(ell(0, 0, 18, 12, "#f4f0e6") + path("M-14 -4 q14 10 28 0", "none", "#c8c4b8", 3), ax, ay + 4, 1.0)
    b += glow(900, 520, 600, "#ffc873", .15)
    return b


def anton_sleeps_yard():
    b = starsky(221, 100, 560, "#0a0e2c", "#2a3060") + moon(1260, 150, 50) + hill(470, "#161c2c", 222, 12)
    b += vgrad(0, 520, W, 380, "#1e2a24", "#10161a") + tufts(223, 560, 880, 40, "#2e4a38")
    b += g(rect(-260, -190, 520, 190, "#6a6252") + path("M-290 -186 L-200 -290 L200 -290 L290 -186 Z", "#2a3a34") + rect(-210, -150, 56, 76, "#2a2a38") + rect(-120, -150, 56, 76, "#2a2a38") + rect(100, -150, 56, 76, "#ffc873", e=op(.45)) + rect(190, -150, 56, 76, "#2a2a38") + rect(-40, -120, 60, 120, "#2a1e16"), 380, 640, 1.2)
    b += glow(560, 560, 200, "#ffc873", .18)
    b += tree(1500, 700, 540, "#16120e", ("#1e3028", "#264036", "#18281e"), seed=224)
    # granary with the hanging board
    b += rect(1000, 440, 270, 220, "#4a3a2c") + path("M980 450 L1135 350 L1290 450 Z", "#2a2420") + rect(1090, 560, 90, 100, "#1c1612") + line(1060, 470, 1060, 520, "#6a5a40", 4) + rect(1020, 520, 90, 20, "#8a7a5a") + rect(0, 640, W, 14, "#00000040")
    b += path("M200 900 C400 800 700 760 900 770 C1000 780 1200 800 1500 900 Z", "#2a3a2e", e=op(.7))
    b += lying_man(1100, 830, 1.5, coat="#3a3a48", hair="#b8b4ac", style="bald", beard=("#c8c4bc", 50), wide=.85, tall=.96, arm=[(10, 60), (-6, 100)], arm2=[(10, 50), (20, 90)])
    b += line(1300, 880, 1480, 860, "#4a3a28", 8)
    b += rect(0, 0, W, H, "#0a1030", e=op(.14))
    return b


def swallows_river_thought():
    b = wall("#6a5a42", "#5a4a34", "#3a2818", 700) + rect(0, 0, W, 60, "#3a2c1c")
    out = vgrad(640, 110, 820, 520, "#6eaee4", "#eaf4f0") + clouds(231, 4, 150, 330, "#ffffff", .7) + hill(480, "#7a9a64", 232, 10) + rect(640, 520, 820, 120, "#5a7a40") + nettles(233, 540, 640, 50, 1460, 640)
    out += "".join(swallow(780 + k * 130, 220 + (k * 83) % 220, 1.8 + (k % 2) * .6, 1 if k % 2 else -1) for k in range(6))
    b += open_window(640, 110, 820, 520, out, "#3a2618", leaf=False) + glow(1050, 380, 800, "#fff4d0", .16)
    b += rect(620, 636, 860, 24, "#4a3222")
    b += chair(380, 880, 1.9, "#4a2e1c")
    b += lavretsky(340, 880, 1.9, 1, sit=True, tilt=4, arm=[(42, 40), (50, -20)], arm2=[(10, 60), (40, 100)])
    b += rect(0, 0, W, H, "#0a0606", e=op(.1))
    return b


def old_papers_almanacs():
    b = wall("#8a7a58", "#7a6a4a", "#3a2616", 660) + rug(780, 850, 760, "#5a3a3a")
    out = vgrad(1230, 140, 250, 330, "#b8d8f0", "#f0f4ea") + tree(1330, 460, 250, seed=241)
    b += open_window(1230, 140, 250, 330, out, "#3a2618", leaf=False) + sunbeams(["M1230 470 L1480 470 L1380 900 L900 900 Z"], .14) + dust(242, 22, 1100, 300, 1500, 800)
    # cabinet with cap and yellow dress
    b += rect(70, 150, 280, 510, "#4a3220") + rect(86, 166, 248, 478, "#6a4a30") + line(210, 166, 210, 644, "#4a3220", 6)
    b += ribbons(150, 330, 1.3) + path("M270 230 L300 230 L360 480 L220 480 Z", "#d8b030") + path("M270 230 Q285 214 300 230", "none", "#8a6a20", 6) + rect(236, 470, 108, 10, "#b8901c")
    b += g(table(0, 0, 640, 190, "#7a5a3a"), 760, 620, 1.0)
    b += g(rect(-52, -12, 104, 14, "#f0e8d2", 3) + path("M0 -12 L-4 2 M0 -12 L4 2", "none", "#c8bca0", 3), 650, 640, 1.0)
    b += g(rect(-60, -10, 120, 90, "#efe4c8", 3, 'transform="skewX(-14)"'), 700, 575, 1.0)
    b += "".join(g(rect(-52, -20, 104, 22, c, 3), 960, 632 - k * 22, 1.0) for k, c in enumerate(["#6a2a2a", "#2a4a5a", "#8a6a2a"]))
    b += g(rect(-34, -86, 68, 12, "#8a6a2a", 2), 960, 574, 1.0) if False else ""
    b += lamp(1040, 640, .6, "#c8603c", halo=False)
    b += chair(520, 840, 1.5, "#4a2e1c")
    b += lavretsky(500, 840, 1.5, 1, sit=True, tilt=8, arm=[(46, 60), (104, 34)], arm2=[(10, 64), (60, 70)])
    return b


def parents_portraits():
    b = wall("#9a8e72", "#8a7e62", "#4a3424", 660) + glow(600, 340, 700, "#ffe8c0", .25)
    b += rug(560, 850, 620, "#6a4a3a")
    out = vgrad(1130, 120, 230, 300, "#b8d8f0", "#f0f4ea")
    b += open_window(1130, 120, 230, 300, out, "#3a2618", leaf=False)
    # dressing table with a crooked mirror
    b += rect(1020, 640, 420, 20, "#5a3a24") + rect(1040, 660, 14, 220, "#5a3a24") + rect(1406, 660, 14, 220, "#5a3a24") + rect(1060, 670, 340, 70, "#6a4a2a") + circ(1230, 706, 8, GOLD)
    b += g(ell(0, 0, 70, 90, "#8a7a52") + ell(0, 0, 58, 78, "#a8b8bc") + path("M-30 -40 L10 -60 M-34 -10 L20 -50", "none", "#e0eaec", 6), 1240, 460, 1.0, 1, 'transform="rotate(8)"') if False else lean(g(ell(0, 0, 76, 98, "#8a7a52") + ell(0, 0, 62, 84, "#a8b8bc") + path("M-30 -40 L10 -60 M-34 -10 L20 -50", "none", "#e0eaec", 6), 1240, 520, 1.0), 1240, 520, 9)
    b += g(rect(-60, -14, 120, 14, "#1c1a1e") + rect(-60, -50, 120, 36, "#2a2022") + line(-60, -32, 60, -32, "#1c1a1e", 6), 1120, 640, 1.0) + g(ell(0, 0, 30, 8, "#f4ecd8") + path("M-20 -4 L20 4", "none", "#1c1a1e", 5), 1330, 636, 1.0)
    # the two pastels enlarged
    b += glow(460, 280, 380, "#fff0c8", .3) + pastel(330, 250, .9, "father") + pastel(590, 270, .85, "mother")
    b += lavretsky(780, 880, 1.7, 1, tilt=5, arm=[(10, 60), (10, 36)], arm2=[(6, 60), (22, 38)])
    b += anton(1010, 890, 1.35, -1, arm=[(-6, 62), (-14, 108)], arm2=[(8, 60), (24, 66)])
    return b


# ------------------------------------------------------------------ 04 / 05
def lemm_second_evening():
    b = room_night(251, 1240) + g(table(0, 0, 240, 150, "#7a5a3a"), 1160, 650, 1.0) + lamp(1160, 640, .75, "#e0a04a")
    b += stool(150, 880, 1.5, "#4a2e1c") + lemm(190, 880, 1.5, 1, sit=True, tilt=8, arm=[(26, 70), (60, 60)], arm2=[(0, 60), (50, 70)], coat="#5a4630")
    b += sofa(1000, 860, 360, "#5a2e34")
    b += lavretsky(1000, 830, 1.5, -1, sit=True, tilt=-6, arm=[(-30, 66), (-10, 90)], arm2=[(-6, 60), (-26, 100)])
    b += panshin(560, 890, 1.9, 1, tilt=8, arm=[(70, 30), (120, 90)], arm2=[(-30, 40), (-60, 96)])
    b += marya(1440, 880, 1.4, -1, sit=True, seat="#5a2e34", arm=[(-20, 64), (-40, 50)])
    return b


def night_ride_alone():
    b = starsky(261, 140, 620, "#080c24", "#2a3262") + hill(560, "#101a2a", 262, 20) + vgrad(0, 590, W, 310, "#1c2a2a", "#0e1618")
    b += "".join(ell(r_x, 640 + k * 6, 360, 36, "#c8d2e0", op(.09)) for k, r_x in enumerate((300, 800, 1300, 600)))
    b += tufts(263, 640, 880, 50, "#2e4a38")
    b += path("M-100 900 C400 780 900 740 1700 700 L1700 780 C1000 800 500 860 200 900 Z", "#3a3a40", e=op(.8))
    b += tree(110, 700, 520, "#10100e", ("#16241e", "#1c2e26", "#101a16"), seed=264)
    b += horse(780, 850, 1.55, 1, "#4a2a1c")
    b += rider(780, 850, 1.55, 1, lavretsky, 1.35, tilt=10, arm=[(24, 70), (44, 96)], arm2=[(4, 64), (20, 100)])
    b += rect(0, 0, W, H, "#0a1030", e=op(.12))
    return b


def panshin_charm():
    b = room_day(271, 1130)
    b += g(table(0, 0, 230, 140, "#7a5a3a"), 330, 690, 1.0) + vase_lilac_(330, 580)
    b += armchair(1230, 880, 1.7, "#5a3a34", -1)
    b += lavretsky(1230, 880, 1.7, -1, sit=True, tilt=2, arm=[(-34, 60), (-70, 66)], arm2=[(-6, 62), (-20, 100)])
    b += panshin(640, 900, 2.1, 1, tilt=-4, arm=[(40, 56), (96, 20)], arm2=[(-8, 64), (-12, 112)])
    return b


def vase_lilac_(x, y):
    r = R(272)
    b = path("M-18 0 L-26 -60 L26 -60 L18 0 Z", "#9ab0c8") + rect(-6, -90, 12, 34, "#4a6a3a")
    for _ in range(14):
        b += ell(r.uniform(-34, 34), r.uniform(-130, -86), r.uniform(12, 20), r.uniform(10, 16), r.choice(["#a07ac0", "#b896d4", "#8a64ae"]))
    return g(b, x, y, 1.0)


def kalitin_soiree():
    b = room_night(281, 1250)
    b += g(table(0, 0, 250, 130, "#4a6a40"), 230, 700, 1.0) + candle(200, 696, .9) + candle(280, 696, .9)
    b += marfa(120, 910, 1.3, 1, sit=True, seat="#4a2e1c", arm=[(30, 60), (60, 56)]) + nastasya(360, 910, 1.3, -1, sit=True, seat="#4a2e1c", arm=[(-20, 60), (-50, 56)])
    b += sofa(800, 860, 380, "#5a2e34")
    b += marya(700, 840, 1.45, 1, sit=True, arm=[(30, 60), (50, 80)])
    bx, by = hp(900, 840, 1.4, -1, sit=True, woman_=True)
    b += woman(900, 840, 1.4, -1, sit=True, dress="#9ab04a", hair="#1c1410", style="bun", tilt=-6, arm=[(-30, 60), (-52, 36)])
    b += circ(bx - 32, by + 6, 12, "none", 'stroke="#c8c8d0" stroke-width="3"') + line(bx - 28, by + 16, bx - 20, by + 70, "#c8c8d0", 2)
    b += gedeon(1130, 900, 1.55, -1, tilt=6, arm=[(-30, 50), (-40, 80)])
    b += woman(1330, 900, 1.5, -1, sit=True, seat="#4a2e1c", dress="#8c8aa0", hair="#2e1c12", style="bun", wide=.92, arm=[(-4, 60), (6, 96)]) if False else liza(1330, 900, 1.5, -1, sit=True, seat="#4a2e1c", arm=[(-4, 62), (6, 98)])
    b += lavretsky(1500, 900, 1.45, -1, arm=[(-6, 66), (-8, 108)])
    b += man(560, 900, 1.4, 1, coat="#6a4a3a", hair="#8a8a86", style="short", wide=1.1, tilt=3, arm=[(20, 60), (40, 70)])
    return b


# ------------------------------------------------------------------ 06
def debate_standoff():
    b = wall("#8a7e62", "#7a6e52", "#3a251c", 700) + rug(800, 860, 900, "#5a2a3c")
    b += window_dusk(560, 90, 480, 450, 291) + glow(800, 400, 700, "#f0a890", .2)
    b += g(table(0, 0, 200, 110, "#7a5a3a"), 220, 760, 1.0) + lamp(220, 750, .7, "#c8603c", halo=False)
    b += liza(240, 880, 1.2, 1, sit=True, seat="#4a2e1c", arm=[(14, 62), (30, 100)])
    b += sofa(1420, 860, 340, "#5a2e34") + marya(1420, 820, 1.35, -1, sit=True, tilt=14, arm=[(-10, 64), (-6, 96)])
    b += panshin(660, 910, 2.35, 1, tilt=-4, arm=[(50, 50), (96, 24)], arm2=[(-10, 70), (0, 114)])
    b += lavretsky(1010, 910, 2.35, -1, arm=[(-20, 70), (-36, 96)], arm2=[(-4, 66), (-8, 112)])
    return b


# ------------------------------------------------------------------ 07
def agafya_teaches_prayer():
    b = wall("#6a5e54", "#5a4e44", "#3a2a22", 660) + rug(700, 850, 700, "#4a3a3a")
    out = vgrad(130, 130, 220, 300, "#8a8aa8", "#f0c8a8", "#f8e0b8") + hill(380, "#3a4a4a", 301, 8)
    b += window(130, 130, 220, 300, ("#8a8aa8", "#f0c8a8"), rain=False, curtain=None, garden=False, seed=302) + glow(240, 300, 420, "#f8d8b0", .3)
    b += bed(250, 780, .9, quilt="#8a8aa0") if False else g(bed(0, 0, 1.0, "#8a8aa0", "#e6dfcf"), 480, 700, .8)
    b += icon(1230, 600, 1.9) + rect(1100, 600, 260, 22, "#4a2e1c")
    b += kneel(800, 880, 1.7, 1, dress="#1c1a1c", hair="#2a2428", style="scarf")
    b += kneel(1020, 880, 1.15, 1, dress="#c8b8c8", hair="#2e1c12", style="short")
    b += glow(1230, 500, 500, "#ffc873", .2)
    return b


# ------------------------------------------------------------------ 08
def varvara_eyes():
    b = room_night(311, 1180)
    b += g(table(0, 0, 200, 120, "#7a5a3a"), 1380, 700, 1.0) + lamp(1380, 690, .7, "#e0a04a") + g(rect(-30, -8, 60, 8, "#e8e0d0") + rect(-28, -16, 56, 8, "#8a2a2a"), 1330, 690, 1.0)
    b += armchair(560, 900, 2.1, "#6a2a34", 1)
    b += varvara(540, 900, 2.1, 1, sit=True, dress="#7a2a4a", tilt=-4, arm=[(40, 60), (74, 36)], arm2=[(10, 70), (36, 100)])
    b += panshin(1020, 900, 2.0, -1, tilt=-10, arm=[(-20, 70), (-60, 52)], arm2=[(-6, 70), (-16, 112)])
    return b


def tea_evening_talk():
    b = room_night(321, 1250) + piano(1380, 700, 1.0)
    b += g(table(0, 0, 420, 160, "#ece4d0"), 700, 640, 1.0) + samovar(640, 640, 1.0)
    b += cup(800, 646, 1.1) + cup(860, 650, 1.1) + g(plate(0, 0, "#c89048", .9), 740, 644, 1.0)
    b += armchair(330, 900, 1.6, "#6a2a34", 1) + marya(300, 900, 1.5, 1, sit=True, arm=[(30, 60), (50, 70)])
    b += panshin(1020, 900, 1.95, -1, tilt=4, arm=[(-50, 20), (-100, -30)], arm2=[(-6, 70), (-14, 112)])
    vx, vy = 1180, 900
    b += chair(vx, vy, 1.5, "#4a2e1c") if False else ""
    b += varvara(1150, 900, 1.6, 1, sit=True, seat="#4a2e1c", dress="#6a2e50", tilt=6, arm=[(40, 40), (40, -10)], arm2=[(10, 60), (30, 90)])
    hx, hy = hp(1150, 900, 1.6, 1, sit=True, woman_=True)
    b += g(rect(-34, -26, 68, 52, "#efe4c8", 3) + line(0, -26, 0, 26, "#8a7a5a", 3) + "".join(line(-26, -16 + i * 10, -6, -16 + i * 10, "#6a5a42", 2) for i in range(4)), hx + 40, hy + 4, 1.0)
    b += page(1480, 890, 1.6, -1)
    return b


def anton_worried_portrait():
    b = wall("#5a4a38", "#4e3e2e", "#2e2018", 660) + rug(780, 850, 760, "#4a2a30") + glow(820, 400, 640, "#ffc873", .22)
    b += g(portrait(0, 0, 360, 470, wreath=False), 460, 80, 1.0) + glow(640, 340, 300, "#8a7a5a", .1)
    b += g(table(0, 0, 220, 130, "#6a4a2a"), 1400, 700, 1.0) + lamp(1400, 690, .7, "#c8603c", halo=False)
    b += door(120, 190, 190, 470, "#3a2618", True)
    b += anton(240, 900, 1.4, 1, tilt=-4, arm=[(14, 62), (40, 76)], arm2=[(-4, 62), (-10, 108)])
    b += g(ell(0, 0, 40, 9, "#cfd6e4") + path("M-22 0 L-18 -26 L18 -26 L22 0 Z", "#f8f6ee"), hand_at(240, 900, 1.4 * .92, 1, 40, 76, .96)[0], hand_at(240, 900, 1.4 * .92, 1, 40, 76, .96)[1] + 14, 1.2)
    b += lavretsky(1010, 900, 1.8, -1, tilt=-4, arm=[(10, 60), (-14, 40)], arm2=[(0, 60), (24, 36)])
    b += rect(0, 0, W, H, "#0a0606", e=op(.15))
    return b


# ------------------------------------------------------------------ 09
def liza_in_church():
    b = church_in(331, .55) + candle_stand(1380, 800, 1.3, 7, 4) + candle_stand(480, 790, 1.15, 5, 5)
    b += rect(0, 0, 230, 700, "#2a2018") + rect(230, 0, 18, 700, "#3a2e24") + rect(0, 690, 250, 40, "#241a14")
    b += maid(1020, 900, 1.5, 1, dress="#6a5a6a", arm=[(10, 60), (0, 96)])
    b += liza(800, 900, 1.85, 1, dress="#8c8aa0", tilt=3, arm=[(14, 70), (30, 60)], arm2=[(4, 70), (24, 64)])
    b += lavretsky(150, 910, 1.4, 1, tilt=5, arm=[(10, 68), (6, 120)], arm2=[(8, 66), (10, 116)])
    b += rect(0, 0, W, H, "#0a0606", e=op(.2))
    return b


PICS = {
    "04_old_garden_pond": old_garden_pond,
    "04_hen_dinner_anton": hen_dinner_anton,
    "04_anton_sleeps_yard": anton_sleeps_yard,
    "04_swallows_river_thought": swallows_river_thought,
    "04_old_papers_almanacs": old_papers_almanacs,
    "04_parents_portraits": parents_portraits,
    "04_lemm_second_evening": lemm_second_evening,
    "05_night_ride_alone": night_ride_alone,
    "05_panshin_charm": panshin_charm,
    "05_kalitin_soiree": kalitin_soiree,
    "06_debate_standoff": debate_standoff,
    "07_agafya_teaches_prayer": agafya_teaches_prayer,
    "08_varvara_eyes": varvara_eyes,
    "08_tea_evening_talk": tea_evening_talk,
    "08_anton_worried_portrait": anton_worried_portrait,
    "09_liza_in_church": liza_in_church,
}

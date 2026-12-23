#!/usr/bin/env python3
"""art_09.py: pictures of block 09 (chapters XLIII-XLVI, the Epilogue) of A Nest of Gentlefolk."""
from artbase import *


# ------------------------------------------------------------------ small helpers
def gs(inner, x, y, s=1.0, flip=1, rot=0, piv=(0, 0)):
    """group with translate, scale and an optional rotation around a pivot (local coords)."""
    r = f' rotate({rot} {piv[0]} {piv[1]})' if rot else ""
    return f'<g transform="translate({x:.0f} {y:.0f}) scale({s*flip:.3f} {s:.3f}){r}">{inner}</g>'


def hp(x, y, s, flip, tall=1.0, sit=False, woman_=False):
    """world position of the head centre of a man()/woman() drawn with effective scale s."""
    if woman_:
        hip = -108 if sit else -140
        sh = hip - 112
        return x + flip * s * 5, y + s * (sh - 38)
    hip = -100 if sit else -140 * tall
    sh = hip - 122 * tall
    return x + flip * s * 6, y + s * (sh - 40)


def hand_at(x, y, s, flip, dx, dy, tall=1.0, sit=False, woman_=False):
    if woman_:
        hip = -108 if sit else -140
        sh = hip - 112
    else:
        hip = -100 if sit else -140 * tall
        sh = hip - 122 * tall
    return x + flip * s * dx, y + s * (sh + dy)


def hat(x, y, s=1.0, flip=1, col="#2a2018", kind="top"):
    """a hat on a head centre (x, y)."""
    if kind == "low":      # pulled over the nose
        b = path("M-30 6 C-34 -34 -14 -48 6 -48 C30 -48 34 -30 32 6 Z", col) + ell(2, 4, 40, 8, col)
    elif kind == "round":
        b = ell(0, -30, 44, 10, col) + path("M-26 -30 C-26 -66 26 -66 26 -30 Z", col)
    else:
        b = ell(0, -34, 40, 9, col) + rect(-24, -78, 48, 46, col, 4)
    return g(b, x, y, s, flip)


def veil(x, y, s=1.0, flip=1, col="#3a3450", o=.75):
    return g(path("M-32 -26 C-36 -64 34 -70 36 -24 L46 84 L-40 84 Z", col, e=op(o)) + path("M-32 -26 C-8 -40 20 -40 36 -24", "none", "#00000030", 5), x, y, s, flip)


def blush(x, y, s=1.0, flip=1, o=.5):
    return g(ell(14, 8, 9, 7, "#d86a60", op(o)), x, y, s, flip)


def tears(x, y, s=1.0, flip=1, n=3):
    return g("".join(path(f"M{10+i*4} {10+i*10} q-5 8 0 12 q5 -4 0 -12 Z", "#bfe0f4", e=op(.9)) for i in range(n)), x, y, s, flip)


def kneel(x, y, s=1.0, flip=1, dress="#6a5a48", hair="#7a6a58", style="scarf", beard=None, lean=0, pray=True, bald=False):
    sk = path("M-74 0 C-74 -50 -44 -92 -28 -102 L32 -102 C52 -72 82 -40 88 0 Z", dress) + ell(70, -6, 30, 9, INK)
    up = path("M-26 -216 C-14 -236 20 -236 30 -214 C42 -170 28 -130 26 -92 L-24 -92 C-24 -130 -38 -170 -26 -216 Z", dress)
    up += head(6, -268, hair, "bald" if bald else style, beard)
    if pray:
        up += limb("M2 -204 L30 -160 L52 -196", dress, 19) + hand(52, -196) + hand(46, -190)
    else:
        up += limb("M2 -204 L30 -160 L40 -118", dress, 19) + hand(40, -118)
    return g(sk + gs(up, 0, 0, 1, 1, lean, (0, -92)), x, y, s, flip)


def dog(x, y, s=1.0, flip=1, col="#9a3e1e", ear="#6a2a14"):
    b = ""
    for lx in (-50, -34, 38, 54):
        b += line(lx, -54, lx + (lx > 0) * 4, 0, col, 12)
    b += ell(0, -72, 70, 30, col) + path("M-62 -80 C-100 -92 -110 -60 -118 -50", "none", col, 14)
    b += path("M50 -84 L82 -118 C96 -128 118 -120 122 -104 L98 -90 L60 -64 Z", col) + ell(70, -100, 14, 24, ear) + circ(104, -108, 3, INK) + circ(122, -104, 5, INK)
    b += path("M-60 -60 q8 -14 16 0", "none", ear, 5)
    return g(b, x, y, s, flip)


def cage(x, y, s=1.0):
    b = line(0, -30, 0, -5, "#b8903a", 3) + ell(0, 60, 46, 8, "#b8903a") + "".join(line(-44 + i * 11, 60, -30 + i * 7, 6, "#b8903a", 2) for i in range(9))
    b += path("M-34 6 C-24 -26 24 -26 34 6", "none", "#b8903a", 3) + ell(0, 44, 11, 8, "#f2d24a") + circ(8, 38, 6, "#f2d24a") + path("M14 38 l8 2 l-8 2 Z", "#d88a2a")
    return g(b, x, y, s)


def slabs(x, y, w, col="#6a5a3a", e=""):
    return "".join(rect(x + i * (w // 5), y, w // 5 + 1, 14, col, 0, op(.5)) for i in range(5))


def bow(inner, x, y, deg, s=1.0, flip=1, py=-140):
    return gs(inner, x, y, 1, 1, deg * flip, (0, py * s)) if False else f'<g transform="translate({x:.0f} {y:.0f}) rotate({deg*flip} 0 {py*s:.0f})">{inner}</g>'


def smoke(seed, x, y, h=300, n=6, col="#e8e0d0", o=.18):
    r = R(seed)
    b = ""
    for i in range(n):
        cx = x + r.uniform(-30, 30)
        b += path(f"M{cx:.0f} {y} C{cx+60:.0f} {y-h*.3:.0f} {cx-60:.0f} {y-h*.6:.0f} {cx+r.uniform(-40,40):.0f} {y-h:.0f}", "none", col, r.uniform(10, 22), op(o))
    return b


def young(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * .96, flip, **{**dict(coat="#4a6078", hair="#a07a48", style="short", wide=.82, tall=1.0, trousers="#3a3a46"), **k})


def girl(x, y, s=1.0, flip=1, col="#c8788a", hair="#7a4a2a", arm=None, arm2=None, tilt=0):
    return woman(x, y, s * .84, flip, dress=col, hair=hair, style="bun", wide=.8, arm=arm, arm2=arm2, tilt=tilt)


def lav_old(x, y, s=1.0, flip=1, **k):
    return lavretsky(x, y, s, flip, **{**dict(coat="#555a4a", hair="#8a8478"), **k})


def lav_travel(x, y, s=1.0, flip=1, **k):
    return lavretsky(x, y, s, flip, **{**dict(coat="#6e6a58", hair="#7a7468"), **k})


# ------------------------------------------------------------------ places
def study_dim(seed=2, lamp_on=False):
    """a shuttered drawing-room study of Marya Dmitrievna."""
    b = wall("#8a6a62", "#7a5a52", "#35241c", 650)
    # shuttered window: slats of light
    b += rect(1130, 110, 300, 400, "#2a1a14", 4) + rect(1144, 124, 272, 372, "#4a3a34")
    for i in range(14):
        b += rect(1144, 130 + i * 26, 272, 8, "#caa878" if not lamp_on else "#5a4a40", 0, op(.8))
    b += rect(1090, 80, 20, 460, "#d8c8b0", 8, op(.55)) + rect(1450, 80, 20, 460, "#d8c8b0", 8, op(.55))
    b += frame(180, 150, 190, 150, "#5a4a60") + frame(430, 190, 130, 100, "#4a5a50")
    b += rug(800, 840, 760, "#5a2a3c")
    if lamp_on:
        b += glow(800, 420, 660, "#ffc873", .3)
    else:
        b += g(path("M-10 0 L520 0 L380 420 L100 420 Z", "#f2d8a8", e=op(.1)), 960, 160, 1)
    return b


def voltaire(x, y, s=1.0, flip=1, col="#6a3a4a"):
    return g(rect(-70, -120, 130, 40, col, 14) + rect(-86, -240, 36, 160, col, 16) + rect(-96, -150, 22, 80, "#52303a", 8) + rect(40, -150, 22, 80, "#52303a", 8)
             + rect(-60, -86, 10, 86, "#2a1a14") + rect(40, -86, 10, 86, "#2a1a14"), x, y, s, flip)


def screen(x, y, s=1.0):
    b = ""
    for i in range(3):
        b += rect(i * 110, -440, 106, 440, "#8aa08a", 6) + rect(i * 110 + 12, -420, 82, 400, "#a8bca0", 4) + path(f"M{i*110+53} -330 q-26 -30 0 -60 q26 30 0 60 Z", "#d8c068") + path(f"M{i*110+53} -250 q-20 40 0 90", "none", "#587858", 5)
    return g(b, x, y, s)


def church_in(seed=3, glowc=.55, dark=.0):
    r = R(seed)
    b = vgrad(0, 0, W, 660, "#1c1618", "#4a3a34") + vgrad(0, 640, W, 260, "#3a3028", "#18110e")
    # vault arches
    for i, ax in enumerate((-100, 360, 800, 1240, 1700)):
        b += path(f"M{ax-300} 660 C{ax-300} 100 {ax+300} 100 {ax+300} 660", "none", "#5a4a40", 26, op(.5))
    # iconostasis
    b += rect(260, 130, 1080, 520, "#c8963a") + rect(280, 150, 1040, 480, "#8a5a24")
    for row in range(3):
        for col in range(8):
            ix, iy = 296 + col * 128, 164 + row * 150
            b += rect(ix, iy, 112, 138, "#3a2418", 4) + circ(ix + 56, iy + 46, 26, "#d9a850") + path(f"M{ix+22} {iy+132} C{ix+22} {iy+80} {ix+90} {iy+80} {ix+90} {iy+132} Z", r.choice(["#6a2a2a", "#2a4a6a", "#3a5a3a", "#7a5a2a"]))
    b += rect(740, 420, 120, 230, "#17100c", 4) + rect(750, 430, 100, 210, "#b8863a") + line(800, 430, 800, 640, "#17100c", 4)
    b += glow(800, 400, 700, "#ffc873", glowc)
    b += rect(0, 636, W, 20, "#7a5a30")
    return b


def candle_stand(x, y, s=1.0, n=7, seed=1):
    r = R(seed)
    b = rect(-60, -110, 120, 10, "#8a6a30") + rect(-8, -100, 16, 100, "#8a6a30") + rect(-40, -6, 80, 8, "#8a6a30")
    for i in range(n):
        cx = -52 + i * 17
        b += rect(cx - 3, -134 - r.uniform(0, 10), 7, 26, "#f4efe2") + path(f"M{cx} -154 q8 14 0 22 q-8 -8 0 -22 Z", "#ffd04a")
    return glow(x, y - 140 * s, 220 * s, "#ffd27a", .5) + g(b, x, y, s)


def street(seed=4, sky_="day", sunny=True):
    b = sky(sky_) + hill(430, "#8a9a78", seed, 14)
    b += rect(0, 560, W, 340, "#c8b890") + rect(0, 560, W, 14, "#a89a78")
    # houses
    for i, (hx, hw, hh, col) in enumerate(((-40, 420, 330, "#e0d0a8"), (400, 360, 280, "#b8c8c0"), (1080, 380, 360, "#d8b8a0"), (1440, 300, 300, "#c8d0b0"))):
        b += rect(hx, 560 - hh, hw, hh, col) + rect(hx - 10, 560 - hh - 18, hw + 20, 22, "#7a4a3a")
        for k in range(3):
            b += rect(hx + 36 + k * (hw - 90) / 2.4, 560 - hh + 60, 46, 76, "#4a5060") + rect(hx + 30 + k * (hw - 90) / 2.4, 560 - hh + 52, 58, 8, "#f6f0e0")
    b += rect(0, 590, W, 300, "#d4c49a") + "".join(line(800 + (x - 800) * .3, 590, x, H, "#a89868", 3, op(.25)) for x in range(-400, 2000, 220))
    b += path("M0 590 L1600 590", "none", "#a89868", 6)
    return b


def stone_floor_room(col="#e8e0cc", stripe="#d8d0bc", seed=1):
    return wall(col, stripe, "#6a5038", 650)


# ------------------------------------------------------------------ XLIII: the study
def marya_study():
    b = study_dim(2)
    b += voltaire(520, 760, 1.2) + table_small(800, 690)
    b += marya(540, 760, 1.15, sit=True, tilt=-4, arm=[(30, 50), (24, 22)], arm2=[(0, 60), (30, 90)])
    hx, hy = hand_at(540, 760, 1.15, 1, 24, 22, sit=True, woman_=True)
    b += circ(hx + 4, hy - 8, 9, "#8ab4d8") + rect(hx - 1, hy - 24, 10, 14, "#bcd4e4")
    b += lavretsky(1000, 800, 1.1, -1, arm=[(10, 70), (-10, 124)], arm2=[(6, 66), (-20, 120)])
    hx, hy = hand_at(1000, 800, 1.04 * 1.1, -1, -10, 124)
    b += hat(hx, hy - 10, .5, 1, "#2a2420", "round")
    return b


def table_small(x, y):
    return rect(x - 70, y - 30, 140, 12, "#4a2e1c", 4) + rect(x - 54, y - 18, 10, 90, "#4a2e1c") + rect(x + 44, y - 18, 10, 90, "#4a2e1c") + \
        path(f"M{x-18} {y-30} L{x+18} {y-30} L{x+14} {y-76} L{x-14} {y-76} Z", "#bcd4e4", e=op(.8)) + circ(x + 40, y - 40, 11, "#8ab4d8")


def marya_pleads():
    b = study_dim(3)
    b += voltaire(470, 790, 1.5)
    b += marya(480, 790, 1.4, sit=True, tilt=-10, arm=[(34, 54), (14, 30)], arm2=[(10, 70), (40, 100)])
    hx, hy = hp(480, 790, 1.4, 1, sit=True, woman_=True)
    b += tears(hx, hy, 1.4)
    b += gs(chair(0, 0, 1.0, "#4a2e1c"), 1130, 800, 1.35, -1)
    b += lavretsky(1120, 800, 1.2, -1, sit=True, arm=[(-30, 62), (-60, 96)], arm2=[(-24, 72), (-50, 100)], tilt=-4)
    hx, hy = hand_at(1120, 800, 1.04 * 1.2, -1, -55, 98, sit=True)
    b += ell(hx, hy - 4, 28, 9, "#2a2420") + rect(hx - 18, hy - 22, 36, 18, "#2a2420", 6)
    return b


def marya_weeps():
    b = study_dim(4, lamp_on=False)
    b += voltaire(380, 1000, 2.0)
    b += marya(400, 1010, 2.0, sit=True, tilt=-6, arm=[(40, 60), (34, 30)], arm2=[(10, 70), (30, 100)])
    hx, hy = hp(400, 1010, 2.0, 1, sit=True, woman_=True)
    b += tears(hx + 4, hy + 4, 2.0, 1, 4) + tears(hx - 6, hy + 2, 2.0, 1, 3)
    # eau de Cologne bottle
    ax, ay = hand_at(400, 1010, 2.0, 1, 34, 30, sit=True, woman_=True)
    b += rect(ax - 6, ay - 44, 24, 40, "#bcd4e4", 6, op(.9)) + rect(ax, ay - 56, 12, 14, "#d9b050")
    b += gs(chair(0, 0, 1.0, "#4a2e1c"), 1240, 810, 1.1, -1)
    b += lavretsky(1230, 810, 1.1, -1, sit=True, arm=[(-10, 70), (-30, 110)], arm2=[(-10, 70), (-30, 110)], tilt=-4)
    return b


def behind_the_screen():
    b = study_dim(5)
    b += screen(120, 760, 1.35)
    b += marya(560, 800, 1.1, flip=1, arm=[(30, 80), (60, 70)], arm2=[(14, 60), (70, 76)])
    b += varvara(740, 800, 1.05, 1, dress="#4a2a3a", tilt=14, arm=[(-10, 70), (-14, 120)], arm2=[(-28, 50), (-50, 68)])
    b += bow(lavretsky(0, 0, 1.15, -1, arm=[(10, 40), (-20, 20)], arm2=[(-20, 50), (-60, 30)], tilt=-8), 1180, 800, -9, 1.15, -1)
    return b


def lavretsky_cuts_short():
    b = study_dim(6)
    b += lavretsky(540, 880, 1.6, 1, arm=[(30, 60), (100, 50)], arm2=[(-4, 70), (10, 130)], tilt=-2)
    b += varvara(1150, 880, 1.6, -1, dress="#5a2a40", tilt=16, arm=[(-12, 70), (-6, 110)], arm2=[(-20, 66), (-4, 106)])
    b += gs(voltaire(0, 0, 1), 1450, 860, .9, -1)
    return b


def the_bargain():
    b = study_dim(7)
    b += voltaire(340, 780, 1.1)
    b += marya(350, 780, 1.05, sit=True, arm=[(30, 50), (36, 8)], arm2=[(10, 60), (30, 96)])
    ax, ay = hand_at(350, 780, 1.05, 1, 36, 8, sit=True, woman_=True)
    b += rect(ax - 6, ay - 4, 30, 22, "#f6f2e8", 4)
    b += lavretsky(800, 830, 1.3, 1, arm=[(30, 40), (60, 70)], arm2=[(-4, 66), (6, 120)], tilt=0)
    b += varvara(1200, 830, 1.1, -1, dress="#5a2a40", tilt=10, arm=[(-10, 60), (4, 92)], arm2=[(-14, 56), (-2, 88)])
    hx, hy = hp(1200, 830, 1.1, -1, woman_=True)
    # a hidden glint of triumph
    b += path(f"M{hx-6} {hy-6} l4 -12 l4 12 l12 4 l-12 4 l-4 12 l-4 -12 l-12 -4 Z", "#fff0b0", e=op(.9))
    return b


def wife_on_her_knees():
    b = study_dim(8, lamp_on=True) + rect(0, 0, W, H, "#1a1020", e=op(.25))
    b += lamp(1280, 640, .8, "#c8603c") + table_small(1280, 640)
    b += voltaire(1000, 830, 1.5, -1)
    b += marya(1020, 830, 1.35, -1, sit=True, tilt=8, arm=[(40, 66), (80, 110)], arm2=[(10, 70), (40, 100)])
    hx, hy = hp(1020, 830, 1.35, -1, sit=True, woman_=True)
    b += tears(hx, hy, 1.35, -1, 3)
    # Varvara kneeling, bent over, face hidden in the lap
    b += kneel(700, 830, 1.35, 1, dress="#6a2644", hair="#5a3018", style="bun", lean=78, pray=False)
    return b


def valet_closet_night():
    b = wall("#4a4034", "#40362a", "#241810", 660) + rect(0, 0, W, 110, "#2a2018")
    for x in range(60, 1600, 140):
        b += line(x, 0, x - 40, 110, "#1a120c", 8, op(.5))
    # coats on pegs, boots
    for i, (px, c) in enumerate(((120, "#2a2a3a"), (260, "#4a3a2a"), (1300, "#3a3a2a"), (1440, "#2a3a4a"))):
        b += rect(px - 40, 170, 80, 10, "#2a1a10") + path(f"M{px-34} 180 L{px+34} 180 L{px+44} 520 L{px-44} 520 Z", c)
    b += rect(1180, 300, 150, 4, "#2a1a10") + rect(40, 560, 220, 80, "#32261c") + "".join(rect(60 + i * 60, 520, 36, 70, "#17100c", 8) for i in range(3))
    # narrow sofa
    b += rect(380, 560, 760, 50, "#6a2c34", 12) + rect(360, 520, 40, 130, "#52222a", 14) + rect(1120, 540, 34, 110, "#52222a", 14) + rect(390, 610, 14, 70, "#2a1a10") + rect(1100, 610, 14, 70, "#2a1a10")
    b += rect(400, 530, 140, 40, "#e6dfcf", 14)
    # Lavretsky lying on his back, fully dressed, head to the left
    b += f'<g transform="translate(1040 560) rotate(-90)">' + man(0, 0, 1.0, 1, coat="#44503f", wide=1.25, arm=[(10, 60), (-20, 100)], arm2=[(-4, 40), (-30, 76)]) + '</g>'
    # candle stool
    b += rect(1180, 540, 90, 12, "#4a2e1c") + rect(1190, 552, 12, 110, "#4a2e1c") + rect(1250, 552, 12, 110, "#4a2e1c")
    b += glow(1228, 480, 480, "#ffc873", .6) + candle(1228, 540, .8)
    b += rect(0, 0, W, H, "#0a0610", e=op(.34))
    b += glow(1228, 500, 520, "#ffb860", .25)
    return b


# ------------------------------------------------------------------ XLIV
def church_sunday():
    b = church_in(3, .5) + candle_stand(300, 760, 1.3, 7, 1) + candle_stand(1300, 740, 1.2, 6, 2)
    # Liza hidden in the corner by the choir, far left, small
    b += rect(60, 380, 150, 280, "#2a1c16", 6) + liza(150, 700, .6, 1, arm=[(10, 50), (24, 76)], arm2=[(8, 50), (22, 78)])
    b += veil(*hp(150, 700, .6 * .96, 1, woman_=True), .55)
    # old woman kneeling in a hooded cloak and a bearded peasant
    b += kneel(1080, 860, 1.25, -1, dress="#6a5a48", hair="#7a6a58", style="scarf")
    b += kneel(1360, 880, 1.3, -1, dress="#5a4a3a", hair="#3a2a1a", style="short", beard=("#3a2a1a", 56), lean=24, pray=False)
    b += lavretsky(640, 880, 1.3, 1, arm=[(8, 70), (6, 126)], arm2=[(8, 66), (10, 116)], tilt=4)
    b += rect(0, 0, W, H, "#0a0606", e=op(.18))
    return b


def street_farewell():
    b = street(11, "day")
    b += liza(900, 840, 1.45, 1, dress="#7a7890", arm=[(22, 60), (40, 100)], arm2=[(10, 64), (24, 100)], tilt=6)
    b += veil(*hp(900, 840, 1.45 * .96, 1, woman_=True), 1.45 * .96, 1, "#3a3450", .8)
    b += maid(1300, 800, 1.1, 1, arm=[(16, 60), (30, 100)])
    b += lavretsky(540, 850, 1.5, 1, arm=[(46, 40), (100, 20)], arm2=[(-4, 70), (6, 126)], tilt=-4)
    return b


def lemm_meeting():
    b = street(12, "grey")
    b += rect(0, 0, W, H, "#4a4a5a", e=op(.12))
    b += lavretsky(430, 860, 1.5, 1, arm=[(8, 70), (6, 126)], arm2=[(6, 70), (4, 124)], tilt=6)
    b += lemm(1130, 860, 1.6, -1, arm=[(10, 60), (0, 80)], arm2=[(4, 60), (-6, 78)], tilt=8)
    hx, hy = hp(1130, 860, 1.6 * .9, -1, tall=.95)
    b += hat(hx, hy, 1.6 * .9, -1, "#2a2018", "low")
    return b


def road_to_lavriki():
    b = sky("day") + clouds(5, 6, 60, 240) + hill(430, "#8a9a78", 21, 18) + ryefield(470, 6, ("#b8b05a", "#d8b24a"))
    # road winding into the distance
    b += path("M760 470 L840 470 L1500 900 L-100 900 Z", "#c8b48a", e=op(.95)) + path("M800 470 L1040 900", "none", "#a89868", 4, op(.5)) + path("M770 470 L40 900", "none", "#a89868", 4, op(.5))
    b += tufts(6, 520, 900, 50, "#e8cc6a")
    b += tree(180, 600, 420, seed=3) + tree(1440, 640, 460, seed=5)
    # rooks
    r = R(9)
    for _ in range(16):
        rx, ry = r.uniform(80, 1500), r.uniform(120, 360)
        b += path(f"M{rx:.0f} {ry:.0f} q14 -14 28 0 q14 -14 28 0 q-14 4 -28 8 q-14 -4 -28 -8 Z", INK)
    # carriage ahead (small), horses
    cx, cy = 980, 560
    b += horse(cx + 150, cy, .55, 1, "#4a2a1c") + horse(cx + 230, cy + 4, .5, 1, "#2a2220")
    b += rect(cx - 150, cy - 140, 280, 100, "#2a3a52", 8) + rect(cx - 130, cy - 120, 56, 56, "#cfe0ea", 4) + rect(cx - 56, cy - 120, 56, 56, "#cfe0ea", 4) + rect(cx + 16, cy - 120, 56, 56, "#cfe0ea", 4)
    b += g(head(0, 0, "#7a5030", "short"), cx - 102, cy - 90, .5) + g(head(0, 0, "#2a1c18", "bun"), cx - 28, cy - 88, .5) + g(head(0, 0, "#5a3018", "bun"), cx + 44, cy - 88, .5)
    b += carriage_wheel(cx - 100, cy - 24, 38) + carriage_wheel(cx + 70, cy - 24, 38)
    # tarantass behind, in front of us
    tx, ty = 480, 800
    b += tarantass(tx, ty, 1.15, 1)
    b += lavretsky(tx - 20, ty - 30, .85, 1, sit=True, arm=[(30, 50), (60, 70)], arm2=[(20, 60), (40, 90)])
    b += horse(tx + 360, ty - 6, 1.0, 1, "#3a2a1e")
    return b


def the_explanation():
    b = wallroom("#9a8a70", "#8a7a60", lit=False, night=False, seed=9, rugcol="#4a3028", curtain="#4a3a3a", wx=1160)
    # luggage
    b += rect(220, 600, 220, 110, "#6a4a2a", 8) + rect(260, 580, 140, 30, "#8a6a3a", 6) + rect(240, 700, 18, 20, "#2a1a10") + rect(400, 700, 18, 20, "#2a1a10")
    b += varvara(560, 840, 1.45, 1, dress="#5a3a4a", arm=[(10, 70), (60, 80)], arm2=[(-4, 66), (14, 108)], tilt=-4)
    hx, hy = hp(560, 840, 1.45, 1, woman_=True)
    b += gs(ell(0, -44, 56, 12, "#2a1a28") + path("M-34 -42 C-36 -86 34 -86 34 -42 Z", "#2a1a28") + path("M-34 -48 q36 -10 68 0", "none", "#c8a060", 6), hx, hy, 1.45)
    b += bow(lavretsky(0, 0, 1.4, -1, arm=[(10, 70), (-8, 126)], arm2=[(6, 66), (-8, 118)], tilt=-6), 1130, 850, -16, 1.4, -1)
    return b


def lavriki_music_night():
    b = wallroom("#8a7e68", "#7a6e58", lit=True, night=True, seed=14, rugcol="#5a2a3c", curtain="#6a3040", wx=1180)
    b += window(130, 140, 240, 340, ("#0e1230", "#2a2c58"), rain=False, seed=3, curtain="#6a3040", garden=False)
    b += moon(260, 220, 36)
    b += piano(960, 700, 1.25)
    b += candle(1080, 330, 1.0) + candle(1180, 330, .9)
    b += varvara(740, 760, 1.15, 1, dress="#7a2a4a", sit=True, seat="#4a2e1c", tilt=-6, arm=[(30, 56), (100, 70)], arm2=[(20, 60), (96, 74)])
    hx, hy = hp(740, 760, 1.15, 1, sit=True, woman_=True)
    b += g(path("M10 40 q8 6 16 0", "none", "#a05a50", 3), hx + 14, hy + 4, 1.0)
    b += panshin(540, 800, 1.2, 1, arm=[(20, 60), (50, 30)], arm2=[(10, 70), (20, 110)], tilt=12)
    b += glow(900, 450, 520, "#ffc873", .3)
    return b


# ------------------------------------------------------------------ XLV
def white_room(seed=1, time="day"):
    b = rect(0, 0, W, 660, "#ece6da") + path("M0 0 L1600 0 L1600 120 L0 280 Z", "#d8d0c2") + rect(0, 560, W, 100, "#e0d8c8")
    b += vgrad(0, 660, W, 240, "#b89a72", "#6a4a30") + "".join(line(800 + (x - 800) * .5, 660, x, H, "#3a2418", 3, op(.25)) for x in range(-400, 2200, 160))
    b += rect(0, 636, W, 14, "#c8c0b0")
    return b


def window_flowers(x, y, w=280, h=330, seed=3):
    b = rect(x - 14, y - 14, w + 28, h + 28, "#b8b0a0", 4) + vgrad(x, y, w, h, "#a8c8e8", "#e8f0f4")
    b += ell(x + 70, y + h - 40, 110, 50, "#7a9a6a") + ell(x + 200, y + h - 30, 120, 40, "#6a8a5a")
    b += line(x + w / 2, y, x + w / 2, y + h, "#b8b0a0", 8) + line(x, y + h * .5, x + w, y + h * .5, "#b8b0a0", 8) + rect(x - 24, y + h + 8, w + 48, 16, "#c8c0b0")
    for i, fx in enumerate((x + 20, x + 100, x + 190)):
        b += rect(fx, y + h - 36, 56, 44, "#b0603a", 6) + ell(fx + 28, y + h - 52, 36, 24, "#4a8a4a") + circ(fx + 18, y + h - 62, 8, "#e87a8a") + circ(fx + 40, y + h - 66, 8, "#f0c8d0")
    return b


def crucifix(x, y, s=1.0):
    return g(rect(-8, -80, 16, 160, "#3a2a1c") + rect(-44, -44, 88, 14, "#3a2a1c") + rect(-3, -66, 6, 120, "#d9b050") + rect(-34, -40, 68, 6, "#d9b050"), x, y, s)


def lizas_room():
    b = white_room() + window_flowers(170, 160) + crucifix(1190, 300, 1.4)
    b += rect(1090, 456, 200, 14, "#7a5a3a") + frame(560, 170, 140, 110, "#8a9a88")
    b += bed(1450, 740, 1.0, "#d8d0e0", "#f4f0e8") + rect(560, 590, 240, 16, "#7a5a3a") + rect(580, 606, 12, 80, "#7a5a3a") + rect(770, 606, 12, 80, "#7a5a3a") + books(600, 590, 4)
    # a little prie-dieu / chair; Liza kneeling with her head on clasped hands
    b += rect(850, 640, 150, 18, "#7a5a3a", 4) + rect(1000, 560, 18, 100, "#7a5a3a")
    b += kneel(880, 790, 1.7, 1, dress="#8c8aa0", hair="#2e1c12", style="bun", lean=44, pray=True)
    b += glow(1080, 400, 360, "#fff0c0", .25)
    return b


def aunt_and_rose():
    b = white_room() + window_flowers(1130, 150, 300, 340, 8)
    b += table(560, 640, 300, 150, "#b89a72") + rect(0, 0, 0, 0, "#000")
    b += rect(470, 540, 70, 70, "#b0603a", 8) + ell(505, 520, 46, 34, "#4a8a4a") + circ(490, 500, 10, "#e87a8a") + circ(520, 508, 9, "#f4b4c0") + circ(508, 486, 8, "#e87a8a")
    b += marfa(700, 850, 1.55, -1, tilt=-24, arm=[(-30, 70), (-60, 80)], arm2=[(-10, 70), (-20, 106)])
    b += liza(1000, 850, 1.55, -1, arm=[(10, 70), (-4, 100)], arm2=[(10, 70), (-2, 106)], tilt=4)
    return b


def aunt_on_the_bed():
    b = white_room() + window_flowers(1170, 170, 260, 310, 5) + crucifix(280, 280, 1.2)
    b += bed(740, 800, 1.55, "#d8d0e0", "#f4f0e8")
    b += liza(820, 830, 1.45, -1, sit=True, dress="#8c8aa0", tilt=16, arm=[(-30, 60), (-60, 76)], arm2=[(-10, 60), (-40, 80)])
    b += marfa(560, 830, 1.5, 1, sit=True, tilt=-10, arm=[(34, 54), (80, 50)], arm2=[(16, 70), (64, 78)])
    hx, hy = hp(820, 830, 1.45 * .96, -1, sit=True, woman_=True)
    b += tears(hx - 12, hy, 1.3, -1)
    b += ell(380, 880, 40, 14, "#f6f4ee") + path("M350 880 q30 -26 60 0", "#f6f4ee")
    return b


def liza_resolve():
    b = white_room() + window_flowers(1100, 140, 300, 360, 6) + crucifix(240, 300, 1.3)
    b += bed(1250, 880, 1.3, "#d8d0e0", "#f4f0e8")
    b += liza(560, 900, 1.75, 1, arm=[(24, 70), (30, 90)], arm2=[(20, 70), (30, 92)], tilt=-2)
    hx, hy = hp(560, 900, 1.75 * .96, 1, woman_=True)
    b += blush(hx, hy, 1.75, 1, .55)
    b += marfa(1180, 830, 1.5, -1, sit=True, tilt=-16, arm=[(-20, 60), (-8, 14)], arm2=[(-30, 60), (-14, 24)])
    b += glow(560, 440, 380, "#fff0c0", .22)
    return b


def aunt_pleads():
    b = white_room() + window_flowers(660, 120, 280, 340, 12)
    b += marfa(480, 920, 1.85, 1, sit=True, seat="#7a5a3a", tilt=-8, arm=[(50, 60), (120, 80)], arm2=[(40, 70), (120, 90)])
    b += liza(1160, 920, 1.7, -1, sit=True, seat="#7a5a3a", dress="#8c8aa0", tilt=6, arm=[(-30, 60), (-110, 82)], arm2=[(-24, 66), (-106, 90)])
    hx, hy = hp(480, 920, 1.85 * .86, 1, sit=True, woman_=True)
    b += tears(hx, hy, 1.8, 1, 4)
    b += circ(808, 920 - 108 * 1.8 - 112 * 1.8 + 90, 11, SKIN)
    return b


def petersburg_flat():
    b = rect(0, 0, W, 660, "#d8c8c0") + "".join(rect(x, 0, 12, 660, "#c8b4ac", 0, op(.6)) for x in range(40, W, 90)) + rect(0, 590, W, 70, "#b8a49c")
    b += vgrad(0, 660, W, 240, "#7a5a44", "#2e1c14") + rug(800, 810, 700, "#5a2a44")
    # window onto a grey autumn Petersburg: Admiralty-like spire, roofs, yellow leaves
    b += rect(1060, 90, 380, 430, "#d8cfc4", 4) + vgrad(1080, 110, 340, 390, "#8a96a4", "#c8ccd0") + rect(1080, 380, 340, 120, "#6a727c")
    b += rect(1090, 400, 100, 100, "#8a8478") + rect(1210, 390, 90, 110, "#7a7468") + line(1330, 400, 1330, 220, "#5a5a62", 6) + path("M1318 230 L1330 160 L1342 230 Z", "#d9b050") + circ(1390, 330, 20, "#d9b050", op(.8)) + circ(1360, 300, 16, "#c88a30", op(.8))
    b += line(1250, 110, 1250, 500, "#d8cfc4", 10) + line(1080, 300, 1420, 300, "#d8cfc4", 8)
    b += path("M1030 70 L1130 70 C1110 280 1090 400 1030 560 Z", "#7a3a4a") + path("M1470 70 L1370 70 C1390 280 1410 400 1470 560 Z", "#7a3a4a")
    # stove (tiled) with a glow and a vase
    b += rect(80, 190, 220, 440, "#e8e2d8", 6) + rect(110, 330, 160, 90, "#2a1c18", 10) + glow(190, 380, 220, "#ffc873", .4) + rect(150, 150, 100, 44, "#d9b050", 6)
    b += g(table(0, 0, 220, 110, "#7a5a3a"), 500, 700, 1.0) + g(ell(0, -10, 24, 8, "#cfd6e4") + path("M-12 -12 q-8 -50 6 -70 h12 q14 20 6 70 Z", "#e8e8f0") + circ(0, -90, 12, "#c04050") + circ(-12, -80, 9, "#e0a050"), 500, 698, 1.0)
    b += varvara(980, 810, 1.35, -1, dress="#7a2a4a", sit=True, seat="#6a3040", arm=[(-30, 56), (-76, 40)], arm2=[(-20, 66), (-60, 96)], tilt=4)
    hx, hy = hand_at(980, 810, 1.35, -1, -76, 40, sit=True, woman_=True)
    b += path(f"M{hx} {hy} q-20 -40 -50 -50 q-6 20 10 54 Z", "#f0e0e0", e=op(.9))
    b += panshin(560, 830, 1.35, 1, arm=[(34, 60), (90, 64)], arm2=[(8, 70), (24, 108)], tilt=14)
    return b


def moscow_news():
    b = rect(0, 0, W, 660, "#bba88a") + "".join(rect(x, 0, 14, 660, "#aa9878", 0, op(.5)) for x in range(20, W, 100)) + rect(0, 590, W, 70, "#9a8868")
    b += vgrad(0, 660, W, 240, "#6a4a30", "#2a1a10")
    # open window: Moscow spring, blossoming branch
    b += rect(520, 60, 560, 520, "#d8cfc4", 4) + vgrad(540, 80, 520, 480, "#a8d0ec", "#f0f4ec")
    b += rect(540, 400, 520, 160, "#c89a78") + "".join(rect(560 + i * 90, 360 + (i % 3) * 14, 76, 60, ["#d8a888", "#c88a68", "#e0b898"][i % 3]) for i in range(6))
    b += circ(660, 330, 34, "#e4b848") + rect(656, 330, 8, 70, "#e4b848") + circ(900, 300, 28, "#4a7a9a") + rect(896, 300, 8, 100, "#c88a68") + circ(1000, 360, 22, "#e4b848")
    b += line(800, 80, 800, 560, "#d8cfc4", 10)
    r = R(30)
    b += path("M1090 160 C960 180 880 130 760 150", "none", "#5a3a28", 8)
    b += "".join(circ(780 + r.uniform(0, 300), 120 + r.uniform(0, 80), r.uniform(8, 14), r.choice(["#f8e0e8", "#fff0f4", "#f0c0d0"])) for _ in range(40))
    b += rect(490, 590, 620, 20, "#c8c0b0")
    b += lav_old(300, 850, 1.7, 1, arm=[(30, 80), (80, 60)], arm2=[(10, 80), (20, 120)], tilt=18)
    ax, ay = hand_at(300, 850, 1.04 * 1.7, 1, 80, 60)
    b += g(rect(-22, -14, 44, 30, "#f6f2e8", 2) + line(-14, -2, 14, -2, "#8a7a5a", 2) + line(-14, 6, 8, 6, "#8a7a5a", 2), ax + 6, ay, 1.4)
    b += glow(800, 300, 600, "#fff0c0", .22)
    return b


# ------------------------------------------------------------------ XLVI
def epilogue_panshin():
    b = wall("#aaa48c", "#9a947c", "#4a3a2a", 650)
    b += window(1100, 100, 300, 360, ("#aebcc8", "#dce0dc"), rain=False, seed=4, curtain=None, garden=True)
    b += rect(90, 180, 340, 450, "#5a4a36") + books(110, 240, 8) + books(110, 340, 8) + books(110, 440, 8)
    # door with Mikhalevich and boys
    b += rect(520, 220, 200, 420, "#3a2a1c", 6)
    b += mikhalevich(640, 650, 1.0, 1, style="long", arm=[(20, 60), (50, 40)])
    b += kid(560, 660, 1.0, 1, "#4a4a5a") + kid(700, 666, .95, -1, "#4a4a5a")
    # desk and Panshin, yellowed and bent
    b += rect(780, 640, 560, 28, "#4a2e1c", 6) + rect(800, 668, 16, 160, "#4a2e1c") + rect(1300, 668, 16, 160, "#4a2e1c") + rect(790, 668, 140, 120, "#3a2416")
    b += chair(1080, 860, 1.2, "#3a2416", -1)
    b += panshin(1050, 850, 1.2, 1, sit=True, chain=True, coat="#2a3040", tilt=14, arm=[(40, 60), (110, 70)], arm2=[(30, 70), (100, 80)], seat=None)
    hx, hy = hp(1050, 850, 1.2 * .98, 1, sit=True)
    b += ell(hx + 4, hy + 4, 24, 30, "#d8c050", op(.3))
    b += rect(780, 640, 560, 28, "#4a2e1c", 6)
    b += rect(930, 600, 220, 40, "#e8e0cc", 3) + rect(960, 580, 180, 24, "#d8d0bc", 3) + paper_sheet(1180, 630, 100, 20, -3) + rect(1250, 560, 12, 80, "#2a1a10")
    b += g(rect(0, -50, 50, 50, "#6a4a2a") + rect(8, -86, 34, 36, "#d8d0bc"), 880, 640, 1.0)
    return b


def paris_salon():
    b = rect(0, 0, W, 650, "#d8c8a8") + "".join(rect(x, 0, 18, 650, "#c8b490", 0, op(.5)) for x in range(30, W, 120)) + rect(0, 560, W, 90, "#b8a47c")
    b += vgrad(0, 650, W, 250, "#8a6a44", "#3a2818")
    b += rect(560, 80, 460, 360, "#d9b050", 12) + rect(580, 100, 420, 320, "#bcd4dc", 8) + path("M600 400 L760 150 L1000 420 Z", "#e4f0f4", e=op(.5))
    b += path("M800 0 L800 90", "none", "#8a6a30", 8) + g("".join(circ(-80 + i * 40, 0, 12, "#ffe8a0") for i in range(5)) + path("M-100 -20 Q0 40 100 -20", "none", "#d9b050", 8), 800, 90, 1.2) + glow(800, 100, 360, "#ffe8a0", .25)
    b += rug(800, 840, 760, "#7a2a44")
    b += sofa(1180, 780, 460, "#8a2a3a")
    b += varvara(1210, 790, 1.35, -1, dress="#7a2a4a", sit=True, wide=1.35, arm=[(-30, 60), (-80, 40)], arm2=[(-10, 70), (-60, 100)])
    b += woman(780, 850, 1.3, 1, dress="#d9c8d0", hair="#3a2418", style="short", wide=.7, arm=[(10, 70), (18, 120)], arm2=[(6, 70), (14, 118)], tilt=-8)
    hx, hy = hp(780, 850, 1.3, 1, woman_=True)
    b += ell(hx + 4, hy + 6, 22, 28, "#f0e4e0", op(.3))
    b += chair(330, 860, 1.5, "#7a2a3a", 1)
    b += man(330, 800, 1.45, 1, sit=True, coat="#c8c0a8", trousers="#7a7a82", hair="#2a2018", moust="#2a2018", wide=1.8, tall=1.1, tilt=14, arm=[(20, 80), (50, 110)], arm2=[(10, 80), (40, 114)])
    return b


def spring_house_bg(seed=6, sunset=True):
    b = vgrad(0, 0, W, 560, "#7a88b8", "#f0a870", "#f8d890") + glow(1250, 520, 560, "#ffd890", .55) + hill(520, "#6a7a6a", seed, 16)
    b += tree(110, 700, 460, seed=seed) + tree(1500, 700, 480, seed=seed + 1)
    b += rect(0, 700, W, 200, "#6a8250") + tufts(seed, 730, 900, 60, "#a0c070") + path("M700 700 L900 700 L1200 900 L420 900 Z", "#c8b48a", e=op(.85))
    return b


def epilogue_spring_house():
    b = spring_house_bg(6)
    wx = 300
    # facade, newly whitewashed, rosy in the setting sun
    b += rect(wx, 270, 1000, 400, "#f4ece0") + path(f"M{wx-30} 275 L{wx+120} 150 L{wx+880} 150 L{wx+1030} 275 Z", "#8a4a3a") + rect(wx, 270, 1000, 400, "#ffd0a0", e=op(.18))
    b += rect(wx, 640, 1000, 30, "#d8c8a8")
    for i in range(6):
        fx = wx + 40 + i * 160
        b += rect(fx - 6, 330, 112, 190, "#d8c8a8") + rect(fx, 336, 100, 178, "#e8a860") + glow(fx + 50, 430, 130, "#ffd890", .6) + line(fx + 50, 336, fx + 50, 514, "#f4ece0", 5) + rect(fx - 12, 520, 124, 12, "#d8c8a8")
        if i in (0, 2, 3, 5):
            b += g(head(0, 0, ["#5a3018", "#a07a48", "#2a1c18", "#c8a468"][[0, 2, 3, 5].index(i)], "short" if i % 2 == 0 else "bun"), fx + 50, 460, .8)
            b += g(rect(-10, 24, 20, 30, "#c8788a"), fx + 50, 460, .8)
    b += cage(wx + 230 + 40, 322, 1.0) + cage(wx + 870, 322, .9)
    b += rect(wx + 440 + 60, 560, 120, 90, "#6a4a3a") + rect(wx + 480, 580, 40, 70, "#3a2418")
    b += fence(0, 1600, 760, "#8a7a5a") + path("M0 770 L1600 770", "none", "#6a5a3a", 6)
    b += rect(0, 0, W, H, "#ff9060", e=op(.06))
    return b


def cemetery_graves():
    b = vgrad(0, 0, W, 600, "#6a78a8", "#f0a870", "#f8d890") + glow(300, 470, 500, "#ffd890", .5) + hill(520, "#5a6a58", 31, 14)
    b += rect(0, 560, W, 340, "#6a8250") + tufts(8, 600, 900, 80, "#a0c070")
    b += fence(0, 1600, 600, "#6a5a3a") + tree(1300, 640, 520, seed=14, leaf=("#4a6a3a", "#5a7a44", "#3a5a30")) + tree(160, 620, 460, seed=15, leaf=("#4a6a3a", "#5a7a44", "#3a5a30"))
    # distant little church
    b += rect(1030, 380, 120, 140, "#e8e0d0") + path("M1018 380 L1090 320 L1162 380 Z", "#7a4a3a") + rect(1076, 270, 28, 56, "#e8e0d0") + circ(1090, 258, 14, "#d9b050")
    # blossoming lilac
    r = R(20)
    b += "".join(circ(1380 + r.uniform(-120, 120), 690 + r.uniform(-60, 40), r.uniform(18, 34), r.choice(["#b88ac8", "#c8a0d8", "#a878b8"]), op(.9)) for _ in range(26))
    # two graves side by side
    for gx in (560, 880):
        b += ell(gx, 770, 130, 24, "#4a6a3a") + rect(gx - 100, 740, 200, 36, "#5a7a44", 18) + rect(gx - 100, 744, 200, 8, "#cfc9c0")
        b += rect(gx - 16, 520, 32, 250, "#e8e0d0", 4) + rect(gx - 60, 580, 120, 30, "#e8e0d0", 4)
        b += rect(gx - 5, 540, 10, 210, "#d8d0bc") + circ(gx - 60, 790, 12, "#f4b4c0") + circ(gx - 40, 800, 10, "#f8e0e8") + circ(gx + 70, 796, 12, "#f8e0e8")
    b += kneel(1130, 860, 1.4, -1, dress="#5a5448", hair="#cfcbc4", style="scarf", lean=18)
    return b


def epilogue_house_young():
    b = rect(0, 0, W, 650, "#e8dcc0") + "".join(rect(x, 0, 18, 650, "#d8c8a4", 0, op(.55)) for x in range(20, W, 110)) + rect(0, 580, W, 70, "#c8b890")
    b += vgrad(0, 650, W, 250, "#a08060", "#4a3020") + rug(800, 820, 760, "#6a8aa8")
    b += window(1100, 120, 340, 380, ("#f0b880", "#f8e0a0"), rain=False, seed=5, curtain="#e0a0a0", garden=True) + cage(1180, 70, 1.3) + cage(1360, 60, 1.2)
    b += glow(1270, 300, 500, "#ffd890", .35)
    # a guitar on the wall; pictures
    b += frame(150, 140, 200, 150, "#6a7a60") + g(ell(0, 0, 50, 56, "#c88a40") + circ(0, 0, 14, "#2a1a10") + rect(-8, -130, 16, 80, "#5a3a22"), 520, 340, .9, 1, 'transform="rotate(14)"') if False else frame(150, 140, 200, 150, "#6a7a60")
    b += sofa(600, 800, 560, "#6a8aa8")
    b += young(590, 770, 1.15, 1, sit=True, coat="#8a5a4a", tilt=-12, arm=[(40, 60), (80, 80)], arm2=[(20, 80), (60, 100)])
    b += dog(380, 790, 1.15, 1, "#9a3e1e") + dog(860, 830, 1.1, -1, "#a84a24")
    b += g(ell(0, 0, 54, 60, "#c88a40") + circ(0, 0, 15, "#2a1a10") + rect(-8, -150, 16, 100, "#5a3a22"), 640, 700, .85)
    b += girl(1000, 850, 1.5, -1, col="#c8788a", tilt=-8, arm=[(-20, 60), (-30, 20)], arm2=[(-10, 70), (-30, 100)])
    b += girl(1250, 860, 1.4, -1, col="#88a8d0", hair="#c8a468", tilt=-12, arm=[(-30, 60), (-50, 30)], arm2=[(-10, 70), (-30, 100)])
    return b


def game_in_the_house():
    b = rect(0, 0, W, 640, "#eee4cc") + "".join(rect(x, 0, 18, 640, "#e0d4b8", 0, op(.6)) for x in range(10, W, 100))
    b += vgrad(0, 640, W, 260, "#b09068", "#4a3020") + "".join(line(800 + (x - 800) * .5, 640, x, H, "#3a2418", 3, op(.22)) for x in range(-600, 2400, 150))
    # long hall with tall windows and light shafts, cages
    for i, fx in enumerate((100, 520, 940, 1360)):
        b += rect(fx, 120, 160, 400, "#d8c8a4", 4) + vgrad(fx + 10, 130, 140, 380, "#a8d0ec", "#fff0d0") + line(fx + 80, 130, fx + 80, 510, "#d8c8a4", 6)
        b += path(f"M{fx+10} 510 L{fx+150} 510 L{fx+280} 900 L{fx-120} 900 Z", "#fff0c0", e=op(.18))
        b += cage(fx + 80, 90, 1.1) if i % 2 == 0 else cage(fx + 80, 80, .9)
    b += girl(380, 830, 1.5, 1, col="#6a8ab8", hair="#c8a468", arm=[(30, 40), (60, 20)], arm2=[(-20, 40), (-40, 8)], tilt=-10)
    b += child(820, 840, 1.6, -1, "#f0d6de", "#7a5030", arm=[(-26, 40), (-60, 20)])
    b += young(1180, 850, 1.3, -1, coat="#8a6a4a", tilt=8, arm=[(-50, 20), (-90, 0)], arm2=[(-30, 40), (-70, 20)])
    b += dog(570, 880, 1.0, 1) + dog(1000, 880, .9, -1, "#a84a24") + dog(1450, 860, .8, -1)
    b += kid(1500, 850, 1.2, -1, "#8ab07a")
    return b


def lavretsky_returns():
    b = rect(0, 0, W, 640, "#eee4cc") + "".join(rect(x, 0, 18, 640, "#e0d4b8", 0, op(.6)) for x in range(10, W, 100))
    b += vgrad(0, 640, W, 260, "#b09068", "#4a3020") + "".join(line(800 + (x - 800) * .5, 640, x, H, "#3a2418", 3, op(.22)) for x in range(-600, 2400, 150))
    # open door at left with the courtyard, a mud-spattered tarantass outside
    b += rect(40, 100, 360, 600, "#4a3020", 6) + vgrad(60, 120, 320, 560, "#a8d0ec", "#f0e4c0") + rect(60, 520, 320, 160, "#9a8a60")
    b += gs(tarantass(0, 0, 1), 250, 600, .5, 1) + path("M80 640 L380 640", "none", "#5a4a30", 8, op(.5))
    b += lav_travel(330, 880, 1.5, 1, arm=[(10, 70), (4, 128)], arm2=[(6, 66), (8, 120)], tilt=2)
    b += child(780, 860, 1.7, -1, "#f0d6de", "#7a5030", arm=[(-30, 30), (-50, 10)])
    b += girl(1000, 870, 1.35, -1, col="#6a8ab8", hair="#c8a468", arm=[(-20, 50), (-30, 90)], arm2=[(-14, 56), (-20, 96)])
    b += young(1220, 880, 1.25, -1, arm=[(-10, 70), (-14, 120)], arm2=[(-8, 70), (-10, 118)])
    b += girl(1400, 890, 1.2, -1, col="#c8788a", hair="#5a3018", arm=[(-4, 60), (-10, 100)], arm2=[(-4, 60), (-10, 100)])
    b += kid(1520, 880, 1.0, -1, "#8ab07a")
    return b


def old_drawing_room():
    b = wallroom("#b0a078", "#a09068", lit=False, night=False, seed=7, rugcol="#5a2a3c", curtain="#c0a0a0", wx=1130)
    b += glow(1280, 300, 500, "#fff0c0", .3)
    b += piano(330, 700, 1.15)
    b += embroidery_frame(880, 420) + rect(874, 464, 12, 200, "#5a3a22") + rect(820, 654, 120, 10, "#5a3a22")
    b += voltaire(760, 840, 1.5, 1, "#6a3a4a") if False else ""
    b += lavretsky(780, 850, 1.45, 1, sit=True, seat="#6a3a4a", arm=[(40, 60), (90, 90)], arm2=[(20, 70), (60, 100)], tilt=-4)
    b += girl(1180, 850, 1.3, -1, col="#6a8ab8", hair="#c8a468", arm=[(-20, 60), (-30, 100)], arm2=[(-14, 60), (-22, 100)])
    b += young(1430, 860, 1.2, -1, arm=[(-20, 60), (-30, 100)], arm2=[(-10, 70), (-14, 118)])
    b += child(520, 870, 1.6, 1, "#f0d6de", "#7a5030", arm=[(30, 30), (50, 40)])
    b += kid(1020, 880, 1.2, -1, "#8ab07a")
    return b


def news_of_lemm():
    b = wallroom("#8a7e68", "#7a6e58", lit=False, night=False, seed=8, rugcol="#3a2a3c", curtain="#6a5a60", wx=1190)
    b += rect(0, 0, W, H, "#1a1a2a", e=op(.18))
    b += piano(250, 700, 1.4)
    b += lav_old(760, 900, 1.7, 1, sit=True, seat="#6a3a4a", tilt=6, arm=[(30, 60), (70, 40)], arm2=[(10, 70), (40, 100)])
    b += young(1220, 870, 1.5, -1, coat="#3a4a62", arm=[(-30, 60), (-60, 50)], arm2=[(-10, 70), (-14, 118)], tilt=4)
    b += girl(1480, 870, 1.3, -1, col="#6a8ab8", hair="#c8a468", arm=[(-4, 70), (-8, 104)], arm2=[(-4, 70), (-8, 104)], tilt=8)
    # a little cloud of sadness: a cool dim patch over the group
    b += ell(1120, 400, 420, 220, "#5a6a88", op(.18))
    return b


def gedeon_laughter():
    b = wallroom("#b0a078", "#a09068", lit=False, night=False, seed=9, rugcol="#5a2a3c", curtain="#c0a0a0", wx=1180)
    b += glow(1000, 330, 600, "#fff0c0", .22)
    b += girl(420, 800, 1.9, 1, col="#6a8ab8", hair="#c8a468", tilt=-22, arm=[(20, 70), (40, 110)], arm2=[(30, 70), (60, 20)])
    b += girl(850, 810, 1.7, 1, col="#c8788a", hair="#5a3018", tilt=-26, arm=[(30, 56), (40, 20)], arm2=[(10, 70), (20, 110)])
    b += young(1260, 830, 1.5, -1, coat="#4a6078", tilt=-16, arm=[(-30, 50), (-80, 30)], arm2=[(-14, 70), (-24, 118)])
    b += lav_old(1500, 860, 1.2, -1, arm=[(0, 70), (-6, 124)], arm2=[(0, 70), (-6, 120)])
    # table with an open snuff-box in the foreground, pepper puffing out
    b += rect(280, 790, 1100, 40, "#6a4a2a", 8) + rect(280, 820, 1100, 100, "#4a2e1c")
    b += g(rect(-60, -30, 120, 36, "#d9b050", 6) + rect(-52, -26, 104, 22, "#6a3a1a", 4) + path("M-60 -30 L-50 -80 L70 -80 L60 -30 Z", "#c8963a", e=op(.9)), 800, 800, 1.0)
    r = R(21)
    b += "".join(circ(780 + r.uniform(-90, 90), 700 + r.uniform(-90, 20), r.uniform(3, 8), "#c86a3a", op(f"{r.uniform(.3, .8):.2f}")) for _ in range(50))
    return b


def news_of_liza():
    b = wallroom("#8a7e68", "#7a6e58", lit=False, night=False, seed=10, rugcol="#3a2a3c", curtain="#6a5a60", wx=1050)
    b += rect(0, 0, W, H, "#1a1a2a", e=op(.12))
    # a quiet pale light between them, like a passing wing
    b += path("M800 80 C700 200 740 360 800 520 C860 360 900 200 800 80 Z", "#fff6dc", e=op(.14)) + path("M800 140 C740 220 770 340 800 440", "none", "#fff6dc", 4, op(.35)) + path("M800 140 C860 220 830 340 800 440", "none", "#fff6dc", 4, op(.35))
    b += lav_old(480, 890, 1.9, 1, arm=[(30, 60), (50, 40)], arm2=[(0, 70), (14, 128)], tilt=-2)
    b += young(1100, 880, 1.8, -1, coat="#3a4a62", tilt=-2, arm=[(-20, 70), (-30, 110)], arm2=[(-10, 70), (-14, 118)])
    b += girl(1430, 870, 1.2, -1, col="#6a8ab8", hair="#c8a468", arm=[(-4, 70), (-8, 104)], arm2=[(-4, 70), (-8, 104)], tilt=8)
    return b


def lilac(x, y, s=1.0, seed=1):
    r = R(seed)
    b = ""
    for _ in range(18):
        b += ell(x + r.uniform(-90, 90) * s, y + r.uniform(-90, 10) * s, r.uniform(30, 50) * s, r.uniform(26, 40) * s, r.choice(["#4a6a3a", "#3a5a30", "#5a7a44"]))
    for _ in range(26):
        b += ell(x + r.uniform(-100, 100) * s, y + r.uniform(-120, -10) * s, 12 * s, 20 * s, r.choice(["#b88ac8", "#c8a0d8", "#a878b8"]), op(.9))
    return b


def garden_alley_eight_years():
    b = garden_alley("day", 33)
    b += lilac(190, 690, 1.3, 2) + lilac(1470, 720, 1.4, 3)
    # raspberry thicket right
    r = R(40)
    b += "".join(ell(1210 + r.uniform(-130, 130), 690 + r.uniform(-50, 40), 36, 26, r.choice(["#5a7a3a", "#4a6a30"])) for _ in range(14)) + "".join(circ(1210 + r.uniform(-130, 130), 690 + r.uniform(-30, 40), 5, "#c0304a") for _ in range(10))
    # old black bench, warped, at the end of the alley
    b += rect(780, 540, 120, 10, "#1a1410") + rect(780, 520, 120, 8, "#1a1410") + rect(790, 550, 8, 30, "#1a1410") + rect(882, 550, 8, 30, "#1a1410")
    b += lav_old(520, 880, 1.45, 1, arm=[(10, 70), (4, 126)], arm2=[(10, 70), (20, 124)], tilt=4)
    b += girl(840, 770, .7, 1, col="#c8788a") + young(960, 770, .68, 1) + girl(1050, 780, .66, 1, col="#6a8ab8", hair="#c8a468")
    return b


def garden_game():
    b = sky("day") + clouds(12, 4, 60, 200) + hill(380, "#5a7a54", 51, 16) + grass(430, ("#78a050", "#34502a"), 52, 80)
    # glade ringed with limes
    for i, (tx, tb, th) in enumerate(((220, 640, 520), (560, 540, 400), (1050, 540, 420), (1380, 650, 540), (800, 480, 300))):
        b += tree(tx, tb, th, seed=60 + i, leaf=("#3a6a30", "#4a7a38", "#2a5a28"))
    b += ell(800, 760, 520, 90, "#88b45a", op(.7))
    # four players by the trees, one in the middle
    b += girl(330, 700, 1.0, 1, col="#6a8ab8", hair="#c8a468", arm=[(10, 60), (40, 20)])
    b += young(660, 640, .9, -1, arm=[(-10, 60), (-30, 24)])
    b += girl(1120, 650, .9, 1, col="#c8788a", hair="#5a3018", arm=[(10, 60), (36, 20)])
    b += young(1440, 720, 1.05, -1, coat="#8a6a4a", arm=[(-10, 60), (-34, 24)])
    b += child(820, 790, 1.6, 1, "#f0d6de", "#7a5030", arm=[(30, 40), (60, 20)])
    # Lavretsky aside with a gentle smile
    b += lav_old(1480, 880, 1.2, -1, arm=[(0, 70), (-6, 124)], arm2=[(0, 70), (-6, 122)])
    return b


def piano_key():
    b = rect(0, 0, W, 660, "#8a806a") + "".join(rect(x, 0, 14, 660, "#7a705a", 0, op(.5)) for x in range(10, W, 96))
    b += vgrad(0, 660, W, 240, "#6a5038", "#2a1a10")
    b += rect(1000, 90, 340, 420, "#3a2a1c", 4) + vgrad(1014, 104, 312, 392, "#f0d8a0", "#fff0c8") + line(1170, 104, 1170, 496, "#3a2a1c", 8) + line(1014, 270, 1326, 270, "#3a2a1c", 8)
    b += path("M1010 480 L1330 480 L1100 900 L-200 900 Z", "#fff0c0", e=op(.16))
    r = R(77)
    b += "".join(circ(r.uniform(300, 1200), r.uniform(200, 800), r.uniform(1.5, 3.5), "#fff6d8", op(f"{r.uniform(.3, .8):.2f}")) for _ in range(60))
    b += piano(930, 860, 2.0)
    b += lav_old(330, 880, 1.7, 1, arm=[(80, 90), (230, 170)], arm2=[(10, 70), (20, 124)], tilt=8)
    # the note hanging in the air
    for k in range(4):
        b += ell(780, 580 - k * 6, 40 + k * 46, 20 + k * 24, "none", f'stroke="#fff0c0" stroke-width="3" opacity="{0.55 - k * .12:.2f}"')
    b += rect(0, 0, W, H, "#20160c", e=op(.18))
    return b


def liza_vision():
    b = wallroom("#7a6e58", "#6a5e48", lit=False, night=False, seed=11, rugcol="#3a2a3c", curtain="#5a4a50", wx=240)
    b += rect(0, 0, W, H, "#201830", e=op(.35))
    b += piano(1450, 700, 1.0) if False else ""
    b += lav_old(420, 900, 1.8, 1, sit=True, seat="#6a3a4a", tilt=10, arm=[(34, 60), (50, 90)], arm2=[(10, 70), (30, 104)])
    # the vision: a convent arch of dim stone, incense smoke, Liza in a nun's habit, faint
    v = path("M880 700 L880 220 C880 40 1480 40 1480 220 L1480 700 Z", "#2a2432", e=op(.7))
    v += glow(1180, 300, 380, "#ffc873", .35)
    v += liza(1180, 790, 1.5, 1, dress="#16141a", hair="#16141a", style="scarf", arm=[(20, 70), (40, 100)], arm2=[(16, 76), (34, 100)], tilt=10)
    hx, hy = hp(1180, 790, 1.5 * .96, 1, woman_=True)
    v += ell(hx + 8, hy + 10, 24, 30, "#e8e0e0", op(.35))
    v += smoke(5, 1000, 760, 520, 7, "#e8e0d0", .22) + smoke(6, 1330, 780, 500, 6, "#e8e0d0", .18)
    b += f'<g opacity=".7">{v}</g>'
    b += path("M880 700 L880 220 C880 40 1480 40 1480 220 L1480 700", "none", "#ffd890", 3, op(.4))
    return b


def lavretsky_master():
    b = vgrad(0, 0, W, 520, "#7a88b8", "#f0a870", "#f8d890") + glow(300, 480, 560, "#ffd890", .6) + hill(470, "#7a7a6a", 71, 18)
    # village with church and the manor, fields
    b += hill(520, "#6a7a58", 72, 14)
    for i, hx in enumerate((900, 1060, 1210, 1340, 1470)):
        b += thatch_hut(hx, 560 + (i % 2) * 10, .32, 1)
    b += rect(1010, 380, 60, 150, "#e8e0d0") + path("M1000 380 L1040 330 L1080 380 Z", "#7a4a3a") + circ(1040, 318, 10, "#d9b050")
    b += manor(520, 540, .5)
    b += vgrad(0, 560, W, 340, "#6a5238", "#3a281a")
    for k in range(10):
        yy = 590 + k * 34
        b += path(f"M0 {yy} C500 {yy-14} 1100 {yy+14} 1600 {yy}", "none", "#4a3624", 6 + k * 1.4, op(.7)) + path(f"M0 {yy+16} C500 {yy+2} 1100 {yy+30} 1600 {yy+16}", "none", "#7a5c3a", 3, op(.5))
    # haystack
    b += ell(1360, 640, 90, 40, "#d8b050") + path("M1280 640 C1290 560 1430 560 1440 640 Z", "#d8b050")
    # peasants at work and a plough-horse
    b += oldman(1050, 760, .85, -1, arm=[(-24, 60), (-40, 100)], arm2=[(-10, 70), (-20, 116)])
    b += peasantwoman(1240, 800, .95, -1, arm=[(-20, 60), (-40, 100)], arm2=[(-10, 70), (-20, 114)])
    b += horse(520, 720, .6, 1, "#5a3a24")
    b += lav_old(740, 880, 1.7, 1, arm=[(26, 60), (48, 96)], arm2=[(6, 70), (8, 124)], tilt=-4)
    return b


def bench_farewell():
    b = vgrad(0, 0, W, 560, "#202448", "#5a5a88", "#c88a70") + "".join(circ(x, y, 2, "#f4efe0", op(.6)) for x, y in ((200, 80), (480, 140), (700, 60), (1000, 120), (1300, 70), (1500, 160), (350, 220))) + moon(1240, 160, 36)
    b += hill(470, "#2a3a3a", 81, 14) + vgrad(0, 520, W, 380, "#3a5438", "#1a2a1a") + tufts(9, 560, 900, 50, "#6a8a5a")
    # lit house on the right
    b += rect(900, 280, 640, 340, "#3a3a50") + path("M870 290 L1000 180 L1440 180 L1570 290 Z", "#2a2a38")
    for i in range(5):
        b += rect(940 + i * 120, 340, 70, 130, "#ffc873") + glow(975 + i * 120, 400, 110, "#ffc873", .5) + line(975 + i * 120, 340, 975 + i * 120, 470, "#3a3a50", 4)
    b += rect(0, 0, W, 0, "#000")
    b += tree(120, 700, 560, seed=82, leaf=("#26402a", "#2e4a32", "#1e3822")) + tree(820, 620, 380, seed=83, leaf=("#26402a", "#2e4a32", "#1e3822")) + tree(1560, 700, 540, seed=84, leaf=("#26402a", "#2e4a32", "#1e3822"))
    # old black bench
    b += rect(260, 650, 520, 22, "#120e0c", 4) + rect(260, 600, 520, 14, "#120e0c") + rect(280, 672, 18, 100, "#120e0c") + rect(740, 672, 18, 100, "#120e0c") + rect(280, 560, 14, 100, "#120e0c") + rect(740, 560, 14, 100, "#120e0c")
    b += lav_old(520, 780, 1.55, 1, sit=True, hair="#a8a498", arm=[(30, 60), (70, 110)], arm2=[(20, 70), (50, 118)], tilt=6)
    b += glow(1200, 400, 560, "#ffc873", .2)
    b += rect(0, 0, W, H, "#10143a", e=op(.1))
    return b


def tarantass_leaving():
    b = vgrad(0, 0, W, 560, "#1a2650", "#4a5a98", "#a8a4c0") + "".join(circ(x, y, 2, "#f4efe0", op(.7)) for x, y in ((220, 80), (520, 140), (760, 60), (1100, 120), (1400, 70))) + hill(480, "#26364a", 91, 14)
    b += vgrad(0, 540, W, 360, "#2a4a3a", "#14281c")
    # white house with a light burning in the windows, left
    b += rect(60, 250, 600, 330, "#d8d8e0") + path("M30 260 L170 150 L550 150 L690 260 Z", "#3a3a54") + rect(60, 250, 600, 330, "#4a5a98", e=op(.35))
    for i in range(4):
        b += rect(110 + i * 140, 320, 70, 120, "#ffc873") + glow(145 + i * 140, 380, 100, "#ffc873", .55) + line(145 + i * 140, 320, 145 + i * 140, 440, "#d8d8e0", 4)
    b += fence(0, 700, 650, "#6a6a82")
    # gate posts
    b += rect(700, 480, 50, 200, "#d8d8e0") + rect(690, 470, 70, 16, "#c8c8d4") + rect(990, 480, 50, 200, "#d8d8e0") + rect(980, 470, 70, 16, "#c8c8d4")
    b += path("M780 700 L960 700 L1500 900 L300 900 Z", "#6a6a82", e=op(.7))
    b += tree(1500, 680, 520, seed=92, leaf=("#26402a", "#2e4a32", "#1e3822"))
    # tarantass pulling away to the right, lavretsky inside
    b += horse(1300, 800, .9, 1, "#3a2a2a") + tarantass(920, 810, 1.0, 1)
    b += lav_old(900, 770, .85, 1, sit=True, arm=[(20, 60), (50, 80)], arm2=[(10, 70), (30, 100)])
    b += man(1060, 700, .6, 1, coat="#2a2a3a", style="short", hair="#3a2a1a", sit=True)
    b += rect(0, 0, W, H, "#10203a", e=op(.12))
    return b


def convent_choir():
    b = church_in(5, .35) + rect(0, 0, W, H, "#0a0608", e=op(.32))
    b += candle_stand(1180, 780, 1.4, 7, 3) + candle_stand(260, 760, 1.1, 5, 4)
    b += smoke(3, 500, 700, 600, 8, "#e8e0d0", .12) + smoke(4, 1000, 700, 640, 8, "#e8e0d0", .12)
    # other nuns, small, singing at the choir
    for nx in (1330, 1420, 1500):
        b += woman(nx, 760, .8, -1, dress="#141218", hair="#141218", style="scarf", wide=.9, collar="#141218", arm=[(10, 60), (20, 80)], arm2=[(6, 60), (16, 80)])
    # Lavretsky in the shadows
    b += lav_old(300, 880, 1.5, 1, arm=[(10, 70), (6, 126)], arm2=[(10, 66), (16, 118)], tilt=6, coat="#34382e")
    b += rect(150, 300, 360, 640, "#0a0608", e=op(.28))
    # Liza as a nun: thin face, lowered eyes, rosary in clasped hands
    b += liza(900, 880, 1.7, 1, dress="#141218", hair="#141218", style="scarf", collar="#d8d4c8", arm=[(30, 74), (62, 96)], arm2=[(22, 78), (54, 100)], tilt=18)
    hx, hy = hp(900, 880, 1.7 * .96, 1, woman_=True)
    b += ell(hx + 8, hy + 8, 22, 28, "#f0ecec", op(.3))
    ax, ay = hand_at(900, 880, 1.7 * .96, 1, 60, 98, woman_=True)
    b += path(f"M{ax-14} {ay} q-4 40 8 70", "none", "#8a6a30", 3) + "".join(circ(ax - 12 + (i % 2) * 4, ay + 6 + i * 11, 4, "#5a3a22") for i in range(6))
    b += glow(960, 420, 360, "#ffc873", .2)
    return b


PICS = {
    "09_marya_study": marya_study, "09_marya_pleads": marya_pleads, "09_marya_weeps": marya_weeps, "09_behind_the_screen": behind_the_screen,
    "09_lavretsky_cuts_short": lavretsky_cuts_short, "09_the_bargain": the_bargain, "09_wife_on_her_knees": wife_on_her_knees,
    "09_valet_closet_night": valet_closet_night, "09_church_sunday": church_sunday, "09_street_farewell": street_farewell,
    "09_lemm_meeting": lemm_meeting, "09_road_to_lavriki": road_to_lavriki, "09_the_explanation": the_explanation,
    "09_lavriki_music_night": lavriki_music_night, "09_lizas_room": lizas_room, "09_aunt_and_rose": aunt_and_rose,
    "09_aunt_on_the_bed": aunt_on_the_bed, "09_liza_resolve": liza_resolve, "09_aunt_pleads": aunt_pleads,
    "09_petersburg_flat": petersburg_flat, "09_moscow_news": moscow_news, "09_epilogue_panshin": epilogue_panshin,
    "09_paris_salon": paris_salon, "09_epilogue_spring_house": epilogue_spring_house, "09_cemetery_graves": cemetery_graves,
    "09_epilogue_house_young": epilogue_house_young, "09_game_in_the_house": game_in_the_house, "09_lavretsky_returns": lavretsky_returns,
    "09_old_drawing_room": old_drawing_room, "09_news_of_lemm": news_of_lemm, "09_gedeon_laughter": gedeon_laughter,
    "09_news_of_liza": news_of_liza, "09_garden_alley_eight_years": garden_alley_eight_years, "09_garden_game": garden_game,
    "09_piano_key": piano_key, "09_liza_vision": liza_vision, "09_lavretsky_master": lavretsky_master,
    "09_bench_farewell": bench_farewell, "09_tarantass_leaving": tarantass_leaving, "09_convent_choir": convent_choir,
}

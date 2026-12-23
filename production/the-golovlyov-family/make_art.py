#!/usr/bin/env python3
"""Pictures of The Golovlyov Family: 7 part openings, 8 figures, art_meta.json."""
import json, os, sys
sys.dont_write_bytecode = True
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [".", "../history-of-a-town"]
import artlib
from artlib import *
from props import chair, icons, stove, bed, snowfall, bookshelf

WOOD = "#4a2e1c"
GOWN, GOWN2 = "#6a3a44", "#4e3a34"


# ---------------------------------------------------------------- recurring people (feet at 0,0)
def arina(x, y, s=1.0, flip=1, sit=False, arm=None, arm2=None, seat=WOOD, tilt=0):
    sh = -220 if sit else -252
    b = woman(0, 0, 1, 1, "#30263a", GREY, "bun", sit=sit, arm=arm, arm2=arm2, seat=seat if sit else None, wide=1.3, tilt=tilt)
    cap = path(f"M-32 {sh-40} C-46 {sh-92} 34 {sh-100} 34 {sh-58} C12 {sh-70} -12 {sh-62} -32 {sh-40} Z", "#f1ece0")
    cap += path(f"M-32 {sh-40} q8 8 12 -3 q8 7 13 -6 q10 5 14 -8 q10 4 15 -6 q8 6 12 1", "none", "#d8d0be", 5) + path(f"M-20 {sh-38} L-14 {sh-6}", "none", "#f1ece0", 6)
    return g(b + (f'<g transform="rotate({tilt} 5 {sh-18})">{cap}</g>'), x, y, s, flip)


def iudushka(x, y, s=1.0, flip=1, sit=False, arm=None, arm2=None, grey=False, unkempt=False, gown=GOWN, seat=WOOD):
    hair = GREY if grey else "#6a4a30"
    hip = -100 if sit else -140
    sh = hip - 122
    b = man(0, 0, 1, 1, gown, "#2c2430", hair, "short", sit=sit, seat=seat if sit else None, arm=arm, arm2=arm2,
            beard=("#b4aea6", 46) if unkempt else None)
    if sit:
        b += path(f"M-36 {hip-20} L44 {hip-20} C80 {hip-22} 108 {hip-12} 106 {hip+12} L104 -34 L66 -34 L60 {hip+20} L-38 {hip+16} Z", gown)
    else:
        b += path(f"M-38 {hip} L34 {hip} L50 -30 L-48 -30 Z", gown) + line(6, hip + 8, 12, -32, "#00000040", 4)
    b += line(-36, hip - 8, 36, hip - 8, GOLD, 9) + path(f"M26 {hip-6} q10 24 2 48", "none", GOLD, 6)
    a = arm or [(14, 66), (22, 116)]
    b += limb(f"M0 {sh+16} L{a[0][0]} {sh+a[0][1]} L{a[1][0]} {sh+a[1][1]}", gown, 25) + hand(a[1][0], sh + a[1][1])
    b += path(f"M14 {sh-22} q8 4 16 -3", "none", "#7a3a30", 3)
    if unkempt:
        b += path(f"M-18 {sh-62} l-12 -5 l12 -2 l-2 -10 l13 7 l5 -11 l8 11 l13 -5 l-5 12", hair)
    return g(b, x, y, s, flip)


def stepan(x, y, s=1.0, flip=1, sit=False, arm=None, arm2=None, coat="#6e6c66", cap=False, seat=WOOD):
    hip = -100 if sit else -140 * 1.06
    sh = hip - 122 * 1.06
    b = man(0, 0, 1, 1, coat, "#403830", "#4a3424", "short", beard=("#5a4434", 44), sit=sit, seat=seat if sit else None, arm=arm, arm2=arm2, wide=1.3, tall=1.06, shirt="#b8ac98")
    if not sit:
        b += path(f"M-44 {hip:.0f} L42 {hip:.0f} L56 -46 L-58 -46 Z", coat) + line(4, hip + 8, 8, -48, "#00000040", 5)
    if cap:
        b += path(f"M-22 {sh-58:.0f} C-22 {sh-92:.0f} 34 {sh-92:.0f} 34 {sh-58:.0f} Z", "#55534e") + line(20, sh - 60, 46, sh - 56, "#3a3834", 8)
    return g(b, x, y, s, flip)


def pavel(x, y, s=1.0, flip=1, sit=True, arm=None, arm2=None):
    sh = -222 if sit else -262
    b = man(0, 0, 1, 1, "#3c4438", "#2a2a26", DARK, "short", moust="#1c141a", sit=sit, seat=WOOD if sit else None, arm=arm, arm2=arm2, wide=.9)
    b += path(f"M12 {sh-20} q9 -5 18 2", "none", "#6a3028", 3) + line(8, sh - 52, 28, sh - 47, DARK, 4)
    return g(b, x, y, s, flip)


def anninka(x, y, s=1.0, flip=1, sit=False, arm=None, arm2=None, dress="#2f5a66", hat=True, tilt=0, seat=WOOD):
    sh = -220 if sit else -252
    b = woman(0, 0, 1, 1, dress, "#7a4a28", "bun", sit=sit, arm=arm, arm2=arm2, seat=seat if sit else None, tilt=tilt, wide=.95)
    if hat:
        b += ell(2, sh - 66, 42, 9, "#2a1c24") + path(f"M-20 {sh-68} C-18 {sh-100} 22 {sh-100} 24 {sh-68} Z", "#2a1c24") + path(f"M-16 {sh-84} q-30 -18 -34 8 q14 -8 30 4 Z", "#a8484a")
    return g(b, x, y, s, flip)


def yevpraksia(x, y, s=1.0, flip=1, sit=False, arm=None, arm2=None, dress="#a85a48"):
    hip = -108 if sit else -140
    b = woman(0, 0, 1, 1, dress, "#8a5a28", "bun", sit=sit, arm=arm, arm2=arm2, seat=WOOD if sit else None, wide=1.2)
    b += ell(2, hip - 34, 34, 46, dress)
    if not sit:
        b += path(f"M-4 {hip-58} L32 {hip-58} L50 -44 L-18 -44 Z", "#e8e3d6")
    a = arm or [(14, 60), (30, 100)]
    sh = hip - 112
    b += limb(f"M0 {sh+14} L{a[0][0]} {sh+a[0][1]} L{a[1][0]} {sh+a[1][1]}", dress, 22) + hand(a[1][0], sh + a[1][1]) + circ(14, sh - 36, 6, "#d8786a", op(.5))
    return g(b, x, y, s, flip)


# ---------------------------------------------------------------- settings
def room(col="#6a4a3a", stripe="#5c3e32", floor="#3a251c", fy=640, seed=3):
    return wall(col, stripe, floor, fy, seed)


def winter_window(x, y, w=300, h=380, night=False, curtain="#4a2a3a", snow=True, seed=4):
    sky = ("#1c2238", "#3a4260") if night else ("#98a2ac", "#d4d6d4")
    b = window(x, y, w, h, sky, rain=False, seed=seed, curtain=curtain, garden=False)
    gy = y + h - 90
    b += rect(x, gy, w, 90, "#59617a" if night else "#e4e6e6") + line(x + w * .2, gy + 4, x + w * .2, gy - 80, "#2e2a30", 6)
    b += path(f"M{x+w*.2} {gy-50} l-26 -30 M{x+w*.2} {gy-62} l24 -30", "none", "#2e2a30", 4)
    b += line(x + w / 2, y, x + w / 2, y + h, "#2a1a14", 10) + line(x, y + h * .36, x + w, y + h * .36, "#2a1a14", 8)
    if snow:
        b += snowfall(seed, int(w * h / 3000), .9, x + 6, x + w - 6, y + 6, y + h - 10)
    return b


def manor(x, y, s=1.0, lit=(), wall_="#b9a888", roof="#4a3a34", snow=False):
    """y = ground."""
    b = rect(-330, -250, 660, 250, wall_) + path("M-356 -246 L-270 -350 L270 -350 L356 -246 Z", "#e4e6e8" if snow else roof)
    b += rect(-120, -330, 240, 90, wall_) + path("M-146 -326 L0 -400 L146 -326 Z", "#d4d8dc" if snow else roof)
    b += rect(-230, -386, 36, 60, "#5a3a30") + rect(196, -386, 36, 60, "#5a3a30")
    i = 0
    for yy in (-214, -110):
        for dx in (-290, -212, -134, 98, 176, 254):
            on = i in lit
            b += rect(dx - 6, yy - 6, 48, 72, "#e4dccb") + rect(dx, yy, 36, 60, "#ffc873" if on else "#3a3444") + line(dx + 18, yy, dx + 18, yy + 60, "#6a5a4a", 3) + line(dx, yy + 24, dx + 36, yy + 24, "#6a5a4a", 3)
            i += 1
    b += "".join(rect(dx, -240, 18, 240, "#e4dccb") for dx in (-78, -34, 16, 60)) + rect(-92, -256, 184, 18, "#e4dccb") + rect(-26, -130, 52, 130, "#3a261c")
    return g(b, x, y, s)


def bare_tree(x, base, h, col="#2a2026", seed=1, w=16):
    r = R(seed)
    b = path(f"M{x-w} {base} L{x-w*.3:.0f} {base-h*.8:.0f} L{x+w*.3:.0f} {base-h*.8:.0f} L{x+w} {base} Z", col) + line(x, base - h * .75, x + r.uniform(-20, 20), base - h, col, 6)
    for i in range(7):
        yy = base - h * (.35 + i * .08)
        d = 1 if i % 2 else -1
        ex, ey = x + d * r.uniform(.12, .3) * h, yy - r.uniform(.1, .22) * h
        b += path(f"M{x} {yy:.0f} Q{(x+ex)/2:.0f} {yy-20:.0f} {ex:.0f} {ey:.0f}", "none", col, 7) + line((x + ex) / 2, (yy + ey) / 2 - 8, (x + ex) / 2 + d * 14, ey - 30, col, 4)
    return b


def bell_tower(x, base, s=1.0):
    b = rect(-30, -150, 60, 150, "#e4ddcc") + rect(-22, -220, 44, 70, "#e4ddcc") + path("M-30 -218 Q0 -262 30 -218 Z", "#4a6a5a") + line(0, -238, 0, -300, GOLD, 5) + line(-11, -286, 11, -286, GOLD, 4)
    b += rect(-10, -206, 20, 36, "#3a2c3a") + rect(-8, -110, 16, 30, "#3a2c3a")
    return g(b, x, base, s)


def wheel(x, y, r):
    return circ(x, y, r, "none", 'stroke="#241810" stroke-width="12"') + "".join(line(x - r * a, y - r * c, x + r * a, y + r * c, "#3a261c", 6) for a, c in ((1, 0), (0, 1), (.7, .7), (.7, -.7))) + circ(x, y, 12, "#241810")


def carriage(x, y, s=1.0, flip=1, hood=True, matting=False, rider=""):
    """Tarantass / kibitka with horse to the right; y = ground."""
    body, top = ("#8a7448", "#a89060") if matting else ("#4a2e22", "#241c22")
    b = horse(250, 0, 1.0) + line(20, -110, 250, -150, "#3a261c", 10) + path("M338 -250 C300 -330 260 -270 262 -160", "none", "#7a2c28", 10)
    if hood:
        b += path("M-190 -130 C-200 -320 -40 -320 -20 -240 L-20 -130 Z", top) + "".join(path(f"M{-170+i*40} -140 Q{-160+i*36} -290 {-80+i*14} -282", "none", "#00000045", 4) for i in range(4))
    b += rider + path("M-200 -150 L60 -150 L40 -80 L-180 -80 Z", body) + line(-190, -132, 52, -132, GOLD if not matting else "#5a4428", 5) + line(-240, -70, 110, -70, "#3a261c", 12)
    b += wheel(-140, -58, 58) + wheel(40, -48, 48)
    return g(b, x, y, s, flip)


def decanter(x, y, s=1.0):
    return g(path("M-24 0 C-34 -30 -28 -52 -8 -62 L-8 -88 L8 -88 L8 -62 C28 -52 34 -30 24 0 Z", "#9ab4bc", e=op(.85)) + path("M-25 -20 L25 -20 L24 0 L-24 0 Z", "#d8e4e4") + circ(0, -96, 10, "#b8ccd0"), x, y, s)


def shot(x, y):
    return path(f"M{x-12} {y-28} L{x+12} {y-28} L{x+8} {y} L{x-8} {y} Z", "#c4d4d8", e=op(.9))


def abacus(x, y, s=1.0):
    b = rect(-60, -76, 120, 76, "#6a4a2a", 4) + rect(-50, -66, 100, 56, "#2a1a14")
    r = R(9)
    for k in range(4):
        yy = -58 + k * 14
        b += line(-50, yy, 50, yy, "#b8a888", 2)
        n = r.randrange(3, 7)
        b += "".join(circ(-44 + i * 9 + (40 if i > n / 2 else 0), yy, 5, "#e8dcc0") for i in range(n))
    return g(b, x, y, s)


def sheet(x, y, a=0):
    return f'<g transform="translate({x} {y}) rotate({a})">' + rect(-42, -12, 84, 24, "#efe6d2", 2) + "".join(line(-32, -4 + i * 8, 30, -4 + i * 8, "#8a7458", 2) for i in range(2)) + "</g>"


def cards(x, y, n=3):
    return "".join(f'<g transform="translate({x+i*16} {y}) rotate({-15+i*15})">' + rect(-10, -30, 22, 32, "#f4efe2", 3) + circ(1, -15, 4, "#a83a34") + "</g>" for i in range(n))


# ---------------------------------------------------------------- pictures
def p01():
    b = room("#5e4a40", "#524038") + winter_window(1180, 100, 260, 340, snow=False, curtain="#5a2a34") + icons(120, 230, 1.3) + frame(330, 130, 190, 150) + glow(800, 300, 560, "#ffc873", .3)
    b += rug(800, 830, 640)
    b += iudushka(360, 800, 1.35, sit=True, arm=[(30, 52), (78, 40)], arm2=[(24, 62), (70, 46)])
    b += arina(820, 760, 1.4, sit=True, arm=[(36, 58), (76, 60)], arm2=[(-30, 60), (-52, 62)])
    b += pavel(1260, 800, 1.35, -1, arm=[(20, 66), (46, 92)])
    b += table(820, 600, 620, 220, "#6e3a34")
    b += lamp(640, 600, .9) + sheet(820, 596, -6) + sheet(910, 604, 8) + cup(1010, 594)
    return svg(b)


def f01a():
    b = vgrad(0, 0, W, 560, "#8fa6ba", "#dcd8c4") + hill(520, "#6a6a4a", 11, 18) + bell_tower(1150, 520, .95)
    r = R(5)
    b += "".join(tree(x, 540, r.uniform(120, 190), leaf=("#4a5a34", "#5a6a3a", "#3a4a2c"), seed=20 + i) for i, x in enumerate((760, 850, 960, 1060, 1250, 1340, 1420, 1520)))
    b += manor(1020, 556, .34)
    b += vgrad(0, 540, W, 360, "#a08a52", "#5a4428") + path("M300 900 C520 760 800 640 1080 552 L1140 552 C1000 660 880 770 800 900 Z", "#b8a276")
    b += tufts(6, 570, 660, 60, "#6a5a30") + tufts(7, 780, 890, 40, "#3a3420")
    b += ell(505, 838, 120, 18, "#00000038")
    b += stepan(500, 835, 1.4, arm=[(58, 14), (44, -54)], arm2=[(22, 58), (28, 22)], cap=True)
    b += path("M400 462 L544 500", "none", "#3a2a1c", 9) + path("M400 456 C360 450 340 492 356 524 C374 552 424 546 432 512 C436 488 424 464 400 456 Z", "#7a5a3a") + hand(528, 496)
    return svg(b)


def f01b():
    b = room("#4a4038", "#40372f", "#2a1c16", 640)
    b += window(1060, 110, 320, 380, ("#141a2c", "#262e48"), rain=True, seed=8, curtain=None, garden=False)
    b += path("M140 90 l90 40 l-26 90 l-50 -20 Z M620 60 l70 30 l-30 60 Z", "#6a5c48") + rect(120, 360, 200, 16, WOOD) + "".join(rect(140 + i * 42, 300 - i % 2 * 14, 34, 60 + i % 2 * 14, c) for i, c in enumerate(("#5a3a30", "#3a4a44", "#6a5a3a")))
    b += frame(380, 170, 120, 100, "#3a3a30")
    b += ell(720, 830, 420, 34, "#00000040")
    b += stepan(640, 820, 1.5, sit=True, coat="#5e5048", arm=[(40, 56), (100, 46)], arm2=[(30, 64), (80, 62)])
    b += table(860, 650, 440, 190, "#5a4230")
    b += candle(990, 646, 1.4) + decanter(840, 648, 1.2) + shot(760, 650) + rect(890, 628, 76, 22, "#3a2a1c", 8) + "".join(circ(900 + i * 12, 630, 2, "#f4efe2") for i in range(5))
    return svg(b)


def p02():
    b = vgrad(0, 0, W, 600, "#7f95aa", "#e6d4b4") + hill(560, "#6e7048", 31, 20)
    b += manor(520, 640, .95)
    b += "".join(tree(x, 660, h, seed=s) for x, h, s in ((110, 420, 2), (900, 300, 4), (1000, 260, 5), (1540, 380, 6)))
    b += vgrad(0, 630, W, 270, "#8a7a4a", "#4a3a24") + path("M0 760 C500 700 1100 710 1600 690 L1600 850 C1000 830 500 870 0 900 Z", "#b09a70") + tufts(8, 650, 700, 50, "#5a5030")
    b += ell(1100, 826, 340, 20, "#00000038")
    b += carriage(1080, 825, .95, rider=iudushka(-80, -80, .68, sit=True, gown="#2e2a3a", arm=[(24, 54), (60, 62)], seat=None))
    b += arina(400, 830, 1.0, arm=[(30, 50), (50, 30)])
    return svg(b)


def f02():
    b = room("#6a5a44", "#5e503c", "#33231a", 640)
    b += path("M0 0 L520 0 L0 230 Z", "#3a2a22") + path("M1600 0 L1080 0 L1600 230 Z", "#3a2a22") + window(1220, 230, 200, 240, ("#b0a890", "#e0cca0"), rain=False, curtain="#6a5236", garden=True)
    b += icons(520, 230, 1.5) + glow(520, 340, 260, "#ffc873", .45)
    b += bed(1000, 800, 1.6, quilt="#4a5a50", flip=1)
    b += f'<g transform="rotate(-22 816 556)">' + head(816, 516, DARK, "short", beard=("#5a4a44", 36)) + "</g>"
    b += rect(752, 552, 130, 44, "#f4efe2", 16) + path("M850 578 C930 560 1100 560 1270 578 L1272 660 L850 660 Z", "#4a5a50") + limb("M860 580 L930 604 L996 600", "#e6dfcf", 26) + hand(1008, 600)
    b += rect(1310, 640, 130, 20, WOOD) + rect(1320, 660, 14, 130, WOOD) + rect(1416, 660, 14, 130, WOOD) + decanter(1350, 640, 1.0) + shot(1410, 640)
    b += iudushka(430, 830, 1.4, gown="#2e2a3a", arm=[(34, 46), (54, 6)], arm2=[(30, 58), (60, 16)])
    return svg(b)


def p03():
    b = room("#5a3c34", "#4e342e") + winter_window(660, 90, 300, 330, night=True) + icons(130, 220, 1.3) + stove(1430, 720, 1.15, True)
    b += rug(800, 830, 600)
    b += arina(440, 800, 1.45, sit=True, arm=[(36, 50), (84, 24)], arm2=[(30, 60), (74, 38)])
    b += iudushka(1160, 800, 1.45, -1, sit=True, arm=[(36, 50), (84, 26)], arm2=[(30, 62), (68, 50)])
    b += table(800, 620, 500, 210, "#3e5a46")
    b += cards(590, 600) + cards(975, 602) + sheet(800, 622, 10) + samovar(720, 606, .8) + candle(900, 618, 1.2)
    return svg(b)


def f03():
    b = room("#56343a", "#4a2c32") + icons(1440, 220, 1.3) + winter_window(90, 100, 250, 340, night=True, snow=False) + glow(800, 360, 560, "#ffb860", .35)
    b += rug(800, 830, 660)
    b += g(rect(-40, -90, 80, 14, WOOD, 5) + rect(-38, -76, 10, 76, WOOD) + rect(28, -76, 10, 76, WOOD) + rect(-42, -200, 12, 118, WOOD, 5), 300, 830, 1.4, 1, 'transform-origin="0 0"')
    b += arina(560, 820, 1.55, arm=[(48, -6), (86, -70)], arm2=[(-24, 50), (-10, 92)], tilt=-6)
    b += iudushka(1120, 800, 1.35, -1, sit=True, arm=[(-4, 40), (30, -10)], arm2=[(-30, 40), (-52, 4)])
    b += table(1010, 640, 300, 180, "#e9e2d0") + samovar(1010, 626, .9) + cup(920, 636) + path("M1080 636 l34 -10 l6 16 Z", "#f8f6ee")
    b += man(1420, 815, 1.25, -1, "#2f3f52", "#242430", FAIR, "short", arm=[(20, 30), (30, -34)], arm2=[(10, 60), (26, 44)], tilt=14)
    return svg(b)


def p04():
    b = vgrad(0, 0, W, 560, "#8d99ab", "#e8d8c4") + hill(520, "#c2c8d0", 41, 22) + bell_tower(250, 530, .8)
    b += manor(1200, 600, .55, lit=(7, 8), wall_="#8a7460", snow=True)
    b += "".join(bare_tree(x, 620, h, seed=s) for x, h, s in ((880, 300, 1), (1470, 360, 2), (90, 420, 3)))
    b += vgrad(0, 590, W, 310, "#e8eaee", "#a8b0c0") + path("M0 830 C500 760 900 700 1200 604 L1260 608 C1100 740 800 850 500 900 L0 900 Z", "#c4c6ce")
    b += ell(640, 822, 360, 22, "#00000028")
    b += carriage(620, 820, 1.05, matting=True, rider=anninka(-90, -82, .75, sit=True, seat=None))
    b += snowfall(42, 110, .8)
    return svg(b)


def f04():
    b = vgrad(0, 0, W, 600, "#2c3050", "#b07c78") + hill(560, "#7e86a4", 51, 18)
    b += rect(1130, 380, 260, 200, "#d0cabc") + path("M1110 384 L1260 290 L1410 384 Z", "#5a6a70") + bell_tower(1100, 580, 1.15) + rect(1190, 440, 34, 60, "#ffc873") + rect(1290, 440, 34, 60, "#ffc873") + glow(1260, 470, 160, "#ffc873", .45)
    b += "".join(bare_tree(x, 620, h, seed=s) for x, h, s in ((130, 500, 7), (340, 360, 8), (1500, 420, 9)))
    b += vgrad(0, 570, W, 330, "#b8c0d8", "#5a6284") + path("M200 900 C420 830 700 800 940 800 L1000 830 C800 850 620 870 560 900 Z", "#8a92b0")
    for x, y, s in ((380, 700, .6), (1190, 720, .7), (1360, 660, .5)):
        b += g(rect(-7, -150, 14, 150, "#2a2228") + rect(-46, -116, 92, 13, "#2a2228") + ell(0, -2, 60, 14, "#e4e8f2"), x, y, s)
    b += ell(900, 820, 150, 30, "#e4e8f2") + rect(888, 520, 30, 300, "#3a2a22") + rect(826, 580, 154, 28, "#3a2a22") + rect(862, 650, 82, 14, "#3a2a22") + path("M880 518 q23 -18 46 0 Z", "#f4f6fa")
    b += anninka(700, 830, 1.35, arm=[(50, 26), (118, 10)], arm2=[(-10, 60), (6, 104)], dress="#241e2c", tilt=14)
    b += snowfall(52, 60, .7)
    return svg(b)


def p05():
    b = room("#7a5238", "#6c4830") + winter_window(1150, 100, 280, 350) + icons(130, 220, 1.2) + glow(720, 340, 560, "#ffc873", .4) + frame(330, 130, 170, 140, "#5a6a5a")
    b += rug(800, 830, 600)
    b += iudushka(480, 800, 1.45, sit=True, arm=[(40, 52), (92, 36)])
    b += yevpraksia(1070, 815, 1.4, -1, arm=[(40, 58), (94, 48)])
    b += table(780, 630, 480, 200)
    b += samovar(810, 614, 1.15) + cup(640, 624) + cup(930, 636) + plate(720, 650, "#8a2a3a", .9)
    return svg(b)


def f05():
    b = room("#66503e", "#5a4636") + glow(900, 300, 500, "#e8eef6", .25)
    b += winter_window(820, 80, 480, 470, snow=False, curtain="#6a2e34")
    b += g(carriage(0, 0, .42, matting=True), 1000, 520)
    b += icons(140, 220, 1.2) + stove(1470, 730, 1.0, False) + rug(700, 840, 500)
    b += iudushka(600, 835, 1.6, arm=[(46, 40), (78, -4)], arm2=[(-14, 62), (8, 92)])
    return svg(b)


def p06():
    b = vgrad(0, 0, W, 640, "#4a4e5e", "#9a9490") + hill(580, "#4a443c", 61, 20)
    b += manor(800, 660, 1.0, lit=(9,), wall_="#85786a", roof="#2e2628") + glow(914, 580, 120, "#ffc873", .5)
    b += "".join(bare_tree(x, y, h, seed=s) for x, y, h, s in ((150, 720, 540, 11), (330, 670, 320, 12), (1290, 680, 380, 13), (1470, 730, 520, 14)))
    b += vgrad(0, 650, W, 250, "#5a5040", "#2a221c") + path("M720 660 L880 660 L1100 900 L500 900 Z", "#786a54") + ell(640, 800, 130, 14, "#8a8e98", op(.7)) + ell(1010, 860, 170, 16, "#8a8e98", op(.6)) + tufts(62, 690, 880, 70, "#8a7a50")
    r = R(63)
    for x, y in ((420, 190), (500, 150), (560, 210), (1150, 130), (1210, 180)):
        b += path(f"M{x-22} {y} q11 -14 22 0 q11 -14 22 0", "none", "#1c141a", 5)
    b += rain(64, 130, .3)
    return svg(b)


def f06():
    b = room("#4c4438", "#423b30", "#2a1c16", 640) + bookshelf(130, 720) + winter_window(1120, 110, 280, 320, night=True, snow=False) + icons(470, 220, 1.2) + glow(880, 400, 480, "#ffc873", .4)
    b += iudushka(560, 830, 1.55, sit=True, grey=True, unkempt=True, gown=GOWN2, arm=[(40, 50), (100, 34)], arm2=[(34, 60), (80, 46)])
    b += table(910, 630, 660, 190, "#4a3a2a")
    b += abacus(800, 632, 1.2) + sheet(950, 628, -5) + sheet(1050, 640, 12) + sheet(690, 646, -14) + candle(1180, 628, 1.5) + cup(1090, 624)
    for x, y, a in ((300, 850, 18), (1340, 860, -24), (1180, 880, 8), (430, 875, -8)):
        b += sheet(x, y, a)
    return svg(b)


def p07():
    b = room("#46343a", "#3c2c32", "#241814") + winter_window(690, 80, 260, 320, night=True) + icons(1450, 220, 1.2) + frame(200, 140, 180, 140, "#3a4038") + glow(800, 480, 480, "#ffb050", .45)
    b += iudushka(450, 810, 1.45, sit=True, grey=True, unkempt=True, gown=GOWN2, arm=[(40, 54), (86, 40)])
    b += anninka(1150, 810, 1.45, -1, sit=True, hat=False, dress="#3a3448", arm=[(34, 42), (22, -4)], arm2=[(30, 60), (76, 56)], tilt=10)
    b += table(800, 630, 520, 200, "#6a5a4a")
    b += candle(800, 626, 1.7) + decanter(900, 634, 1.3) + shot(690, 640) + shot(975, 646) + plate(720, 660, "#5a7a4a", .7)
    return svg(b)


def f07():
    b = vgrad(0, 0, W, 620, "#161a2c", "#4a5270") + hill(560, "#59607a", 81, 22)
    b += bell_tower(1330, 560, .9) + rect(1180, 500, 100, 70, "#8a8c9a") + path("M1170 502 L1230 462 L1290 502 Z", "#3a404e")
    b += "".join(bare_tree(x, y, h, "#14121c", s) for x, y, h, s in ((130, 700, 480, 21), (330, 620, 280, 22), (1520, 660, 360, 23)))
    b += vgrad(0, 580, W, 320, "#8a92ac", "#3e4460") + path("M0 900 C400 800 900 660 1270 570 L1330 574 C1180 700 900 830 760 900 Z", "#565a70")
    for x, y, rx in ((420, 860, 110), (700, 770, 80), (950, 690, 56), (520, 810, 60)):
        b += ell(x, y, rx, rx * .13, "#2e3450", op(.85))
    for x, y in ((150, 850), (215, 880), (300, 830), (365, 866)):
        b += ell(x, y, 22, 7, "#3a405a")
    b += ell(640, 832, 100, 14, "#00000040")
    b += path("M612 640 C540 660 500 720 470 750 C540 750 590 760 620 772 Z", "#3e2e2a")
    b += g(iudushka(0, 0, 1.0, grey=True, unkempt=True, gown=GOWN2, arm=[(30, 56), (26, 40)], arm2=[(22, 66), (30, 52)]), 620, 830, 1.35, 1)
    r = R(82)
    for _ in range(170):
        x, y = r.uniform(0, W + 80), r.uniform(0, H)
        b += line(x, y, x - r.uniform(20, 46), y + r.uniform(6, 16), "#e8eef8", r.uniform(2, 4), op(f"{r.uniform(.2, .7):.2f}"))
    b += snowfall(83, 160, .85)
    return svg(b)


PICS = [
    ("01_family_court", p01, "I", 1, False, "Arina Petrovna sits in judgement at a lamp-lit table between two of her sons.", "The family court", "Семейный суд"),
    ("01a_return_home", f01a, "I", 206, True, "Stepan, in a shabby grey coat, shades his eyes at the sight of the Golovlyovo bell tower.", "Stepan comes home", "Возвращение Степана"),
    ("01b_office_night", f01b, "I", 364, True, "Stepan sits alone at night in the dirty office room with a candle and a bottle.", "Nights in the office", "Ночи в конторе"),
    ("02_dubrovino", p02, "II", 1, False, "A tarantass draws up to a country house where an elderly lady waits.", "A visit among relatives", "По-родственному"),
    ("02a_bedside", f02, "II", 240, True, "Iudushka prays with folded hands beside the bed of his dying brother Pavel.", "At Pavel's bedside", "У постели Павла"),
    ("03_cards", p03, "III", 1, False, "Arina Petrovna and Iudushka play cards by a samovar on a winter evening.", "Cards on winter evenings", "Зимний вечер за картами"),
    ("03a_curse", f03, "III", 359, True, "Arina Petrovna rises with an arm raised to curse Iudushka, while Petenka weeps.", "The curse", "Проклятие"),
    ("04_arrival", p04, "IV", 1, False, "A young woman in a town hat rides a covered sledge-cart through late winter snow.", "The niece returns", "Племяннушка"),
    ("04a_grave", f04, "IV", 130, True, "Anninka stands at dusk by the church, holding the cross on her grandmother's grave.", "At grandmother's grave", "У бабушкиной могилы"),
    ("05_tea", p05, "V", 1, False, "Iudushka takes tea while the plump young housekeeper Yevpraksia waits at the samovar.", "Cosy family pleasures", "Семейные радости"),
    ("05a_window", f05, "V", 207, True, "Iudushka makes the sign of the cross at the window as a cart carries the baby away.", "The child is taken away", "Володьку увозят"),
    ("06_escheat", p06, "VI", 1, False, "The Golovlyovo manor stands among bare trees with a single lit window.", "A house dying out", "Выморочный дом"),
    ("06a_accounts", f06, "VI", 191, True, "Grey and unkempt, Iudushka pores over an abacus and papers by candlelight.", "Imaginary accounts", "Воображаемые расчёты"),
    ("07_night_talk", p07, "VII", 1, False, "Iudushka and a weary Anninka sit up at night over a candle and a decanter.", "The reckoning", "Расчёт"),
    ("07a_blizzard", f07, "VII", 233, True, "In a wet March blizzard Iudushka walks in his dressing gown towards the churchyard.", "The last road", "Последняя дорога"),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for name, fn, part, para, fig, alt, cap, ru in PICS:
        artlib._ids[0] = 0
        open(f"art/{name}.svg", "w").write(fn())
        assert len(alt) <= 170 and len(cap.split()) <= 6
        meta.append({"name": name, "part": part, "para": para, "figure": fig, "alt": alt, "caption": cap, "caption_ru": ru})
    json.dump(meta, open("art_meta.json", "w"), ensure_ascii=False, indent=1)
    print(len(meta), "pictures")

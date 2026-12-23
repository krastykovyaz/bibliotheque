#!/usr/bin/env python3
"""The illustrations of Scarlet Sails: art/*.svg (1600x900) and the two covers (3000x3000). Longren is grey-bearded in a dark sea jacket;
Assol has long dark hair, a white dress with pink flowers as a young woman; Grey is fair-haired in a captain's blue coat and cap.
Run in this folder."""
import math, os
from art_base import *
from art_base import _ids

SCARLET, DEEP, HOT = "#d3202c", "#96101f", "#f2483c"


def person(x, y, s=1.0, flip=1, coat="#2f3d55", legs="#26262c", hair="#3a2618", hat=None, beard=None, long_hair=False, dress=None,
           arm="down", kid=1.0, flowers=False, sit=False):
    """Feet at (x, y), facing right. arm: down, front, up, out."""
    b = ""
    drop = 62 if sit else 0
    if dress:
        b += path(f"M-28 {-152+drop} L28 {-152+drop} C44 {-96+drop} 54 {-46+drop*.4} 62 0 L-58 0 C-52 {-60+drop} -42 {-112+drop} -28 {-152+drop} Z", dress)
        b += path(f"M-25 {-222+drop} C-10 {-236+drop} 14 {-236+drop} 27 {-220+drop} L28 {-148+drop} L-28 {-148+drop} Z", dress)
        if flowers:
            r = R(int(abs(x) + abs(y)) + 3)
            b += "".join(circ(r.uniform(-36, 38), r.uniform(-135, -12) + drop * .5, 4, "#e58a9b") for _ in range(16))
    else:
        if sit:
            b += path("M-14 -62 L52 -66 L60 -8", "none", legs, 32) + path("M48 -14 L68 -14 L90 0 L46 0 Z", "#17161a")
        else:
            b += line(-12, -110, -20, -8, legs, 24) + line(12, -110, 20, -8, legs, 24) + path("M-34 -14 L-10 -14 L4 0 L-34 0 Z M8 -14 L32 -14 L48 0 L8 0 Z", "#17161a")
        b += path(f"M-32 {-212+drop} C-20 {-236+drop} 22 {-236+drop} 34 {-212+drop} L{36} {-96+drop*.6} L-36 {-96+drop*.6} Z", coat)
    hy = -256 + drop
    if long_hair:
        b += path(f"M-4 {hy-22} C-44 {hy-18} -34 {hy+30} -50 {hy+86} C-20 {hy+78} -4 {hy+52} 0 {hy+22} Z", hair)
    b += circ(2, hy, 24, SKIN) + circ(25, hy + 3, 4, SKIN) + circ(14, hy - 5, 2.6, INK) + path(f"M13 {hy+12} q6 3 11 -1", "none", "#a0503e", 3)
    b += path(f"M-23 {hy+4} C-29 {hy-36} 28 {hy-38} 26 {hy-12} C8 {hy-14} -8 {hy-6} -10 {hy+14} Z", hair)
    if beard:
        b += path(f"M-6 {hy+8} C4 {hy+20} 18 {hy+12} 26 {hy+8} C30 {hy+34} 16 {hy+48} 2 {hy+44} C-8 {hy+34} -10 {hy+20} -6 {hy+8} Z", beard)
    if hat == "cap":
        b += path(f"M-27 {hy-12} C-24 {hy-46} 24 {hy-48} 28 {hy-16} L46 {hy-12} L-27 {hy-12} Z", "#1f2740") + rect(-8, hy - 30, 16, 5, GOLD)
    elif hat == "straw":
        b += ell(0, hy - 16, 48, 9, "#c9a45c") + path(f"M-22 {hy-18} C-20 {hy-52} 22 {hy-52} 24 {hy-18} Z", "#d8b56c")
    col = dress or coat
    sy = -206 + drop
    d, hx, hhy = {"down": (f"M0 {sy} C12 {sy+28} 18 {sy+50} 16 {sy+80}", 16, sy + 82),
                  "front": (f"M0 {sy} L30 {sy+48} L76 {sy+36}", 78, sy + 36),
                  "up": (f"M0 {sy} L44 {sy+8} L74 {sy-44}", 76, sy - 46),
                  "out": (f"M0 {sy} L46 {sy+20} L94 {sy}", 96, sy)}[arm]
    b += path(d, "none", INK, 21, op(.22)) + path(d, "none", col, 17) + circ(hx, hhy + 2, 10, SKIN)
    return g(b, x, y, s * kid, flip)


def sea(y, seed, cols=("#2c5a78", "#1d415e"), h=H, w=W, glint="#d8eaf0", n=140, k=1.0):
    r = R(seed)
    b = vgrad(0, y, w, h - y, *cols)
    for _ in range(n):
        yy = r.uniform(y + 6, h)
        x = r.uniform(-40, w)
        L = (20 + 90 * (yy - y) / (h - y)) * k
        b += path(f"M{x:.0f} {yy:.0f} q{L/2:.0f} {-7*k:.0f} {L:.0f} 0", "none", glint, 2.4 * k, op(f"{r.uniform(.12, .4):.2f}"))
    return b


def ship(x, y, s=1.0, sails=SCARLET, hull="#2b1b17", furled=False):
    """A three-masted galliot seen from the side, bow to the right; (x, y) on the waterline."""
    b = ""
    for mx, mh in ((-130, 330), (20, 400), (160, 300)):
        b += line(mx, -40, mx, -mh - 40, "#3a2a1e", 9)
        yy = -mh - 28
        for i, (wd, ht) in enumerate(((78, .2), (104, .26), (128, .3))):
            h_ = mh * ht
            b += line(mx - wd / 2 - 6, yy, mx + wd / 2 + 6, yy, "#3a2a1e", 5)
            if furled:
                b += path(f"M{mx-wd/2} {yy+3} q{wd/4} 20 {wd/2} 2 q{wd/4} 20 {wd/2} -2 z", sails)
            else:
                b += path(f"M{mx-wd/2} {yy+2} L{mx+wd/2} {yy+2} C{mx+wd/2+34} {yy+h_*.45} {mx+wd/2+26} {yy+h_*.8} {mx+wd/2+6} {yy+h_-4} "
                          f"Q{mx+16} {yy+h_-20} {mx-wd/2+4} {yy+h_-4} C{mx-wd/2+28} {yy+h_*.6} {mx-wd/2+28} {yy+h_*.3} {mx-wd/2} {yy+2} Z", sails)
                b += path(f"M{mx+wd*.2} {yy+6} C{mx+wd*.45} {yy+h_*.4} {mx+wd*.42} {yy+h_*.7} {mx+wd*.22} {yy+h_-14}", "none", HOT if sails == SCARLET else CREAM, 9, op(.55))
                b += path(f"M{mx-wd*.28} {yy+8} C{mx-wd*.08} {yy+h_*.4} {mx-wd*.1} {yy+h_*.7} {mx-wd*.26} {yy+h_-12}", "none", DEEP if sails == SCARLET else "#999", 7, op(.5))
            yy += h_ + 8
    if not furled:
        b += path("M172 -320 L318 -74 Q250 -76 196 -98 Z", sails) + path("M168 -240 L266 -74 Q214 -70 180 -82 Z", DEEP if sails == SCARLET else "#ccc")
        b += path("M-140 -240 L-232 -84 L-142 -100 Z", sails)
    b += line(210, -52, 326, -82, "#3a2a1e", 9)
    b += path("M-236 -86 L-150 -60 L200 -52 L252 -62 C236 -30 208 -6 180 6 L-176 6 C-208 -14 -228 -46 -236 -86 Z", hull)
    b += path("M-222 -56 L-150 -36 L230 -34", "none", GOLD, 5) + "".join(circ(a, -20, 6, "#e8c77a") for a in range(-150, 180, 56))
    return g(b, x, y, s)


def boat(x, y, s=1.0, col="#4a2f20"):
    b = path("M-150 -34 L150 -34 C132 -4 104 10 76 12 L-92 12 C-122 4 -140 -12 -150 -34 Z", col) + line(-146, -34, 148, -34, "#8a6238", 8)
    return g(b, x, y, s)


def toy_yacht(x, y, s=1.0):
    b = path("M-70 -14 L72 -14 L48 12 L-46 12 Z", "#f2ead8") + line(0, -14, 0, -138, "#7a5a32", 5)
    b += path("M4 -136 C44 -96 58 -60 62 -26 L4 -26 Z", SCARLET) + path("M-4 -124 C-30 -94 -46 -62 -54 -28 L-4 -28 Z", HOT) + path("M0 -138 l26 7 -26 8 z", DEEP)
    return g(b, x, y, s)


def izba(x, y, s=1.0, wall="#8a7a68", roof="#4a4a52", lit=True):
    b = rect(-90, -104, 180, 104, wall) + poly([(-108, -100), (0, -176), (108, -100)], roof)
    for wx in (-52, 24):
        b += rect(wx, -78, 30, 36, "#ffd07a" if lit else "#3d4750") + line(wx + 15, -78, wx + 15, -42, CREAM, 2)
    b += rect(40, -176, 16, 34, "#3a3438")
    return g(b, x, y, s)


def flowers(seed, x0, x1, y0, y1, n, cols=("#e8e27a", "#f2efe4", "#c76a9a", "#7a86d0", "#e06a4a")):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        k = .6 + (y - y0) / max(1, y1 - y0)
        out += line(x, y + 26 * k, x + r.uniform(-8, 8), y, "#41602e", 3) + circ(x, y, r.uniform(4, 8) * k, r.choice(cols))
    return out


def grass(seed, x0, x1, y0, y1, n, cols=("#4f7236", "#64873f", "#3f5f2c", "#7b9a48")):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        out += path(f"M{x:.0f} {y:.0f} q{r.uniform(-14, 14):.0f} -30 {r.uniform(-30, 30):.0f} {-r.uniform(30, 70):.0f}", "none", r.choice(cols), 4)
    return out


def trunks(seed, n, x0, x1, base, col="#2f3d2a"):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, wd = r.uniform(x0, x1), r.uniform(18, 46)
        out += poly([(x - wd / 2, base), (x - wd / 4, -20), (x + wd / 4, -20), (x + wd / 2, base)], col, op(f"{r.uniform(.55, .95):.2f}"))
    return out


def p01_workshop():
    b = rect(0, 0, W, H, "#3d3030") + window(1130, 150, 330, 330, vgrad(1130, 150, 330, 330, "#1a2546", "#4a5a80") + sea(380, 3, h=480, w=1460, n=40), "#8a6a48")
    b += floor(700) + glow(760, 380, 640, "#ffc36a", .5)
    for x, y in ((150, 250), (330, 250), (520, 250)):
        b += toy_yacht(x, y, .8)
    b += rect(70, 262, 540, 16, "#6a4a30")
    b += person(470, 790, 1.55, 1, "#27354a", hair="#8d8a84", beard="#b9b6ae", arm="front", sit=True)
    b += rect(560, 620, 620, 34, "#8a5c36", 6) + line(600, 650, 600, 830, "#4a2e1a", 30) + line(1140, 650, 1140, 830, "#4a2e1a", 30)
    b += toy_yacht(700, 604, 1.0) + lamp(920, 620, 1.1, False) + rect(1020, 590, 60, 30, "#6a7a82", 6)
    b += person(1270, 800, 1.35, -1, dress="#8a4a52", hair="#2e1c12", long_hair=True, arm="front", kid=.78)
    return b


def p02_stream():
    b = vgrad(0, 0, W, H, "#8fb8a0", "#4a7050") + trunks(5, 26, 0, W, 620) + crown(200, 90, 330, 160, ("#4f7a3c", "#63904a", "#3f6432"), 6, 90) + crown(1300, 80, 380, 170, ("#4f7a3c", "#73a052", "#3f6432"), 7, 90)
    b += poly([(800, 0), (940, 0), (1160, 640), (880, 660)], "#fff2bc", op(.22))
    b += hill(590, "#5a7c3a", 8) + path("M520 900 C640 760 420 700 700 620 C820 585 760 560 850 540 L920 545 C870 585 1010 600 930 660 C820 740 1100 790 1140 900 Z", "#5d9db4")
    b += "".join(path(f"M{x} {y} q30 -8 60 0", "none", "#dff2f2", 3, op(.7)) for x, y in ((700, 800), (860, 850), (760, 690), (840, 620), (900, 740)))
    b += ell(825, 716, 100, 12, "#f28a80", op(.45)) + toy_yacht(825, 700, 1.25)
    b += person(360, 800, 1.45, 1, dress="#b8655a", hair="#2e1c12", long_hair=True, arm="out", kid=.8)
    b += grass(9, 0, 520, 780, 900, 160) + grass(10, 1120, W, 720, 900, 170) + flowers(11, 40, 480, 800, 880, 26) + flowers(12, 1180, 1560, 760, 880, 30)
    return b


def p03_egle():
    b = vgrad(0, 0, W, 520, "#7fb0d8", "#f4e2bc") + clouds(13, 9, 40, 220, cols=("#ffffff", "#f7eede"), k=.7) + sea(470, 14, ("#4d8fae", "#245875"))
    b += path("M0 900 L0 650 C260 610 520 700 820 700 C1100 700 1300 640 1600 690 L1600 900 Z", "#d9b574") + poly([(0, 650), (0, 330), (150, 400), (250, 660)], "#a8854e")
    b += path("M880 760 C880 660 1180 650 1200 760 Z", "#8b8a82")
    b += person(1030, 742, 1.45, -1, "#8a8f96", "#2c4a70", "#d8d6cd", "straw", "#e8e6de", arm="front", sit=True)
    b += toy_yacht(890, 596, .9)
    b += person(560, 830, 1.5, 1, dress="#b8655a", hair="#2e1c12", long_hair=True, arm="front", kid=.8)
    b += g(path("M-30 -40 L30 -40 L22 0 L-22 0 Z", "#9a6c3c") + path("M-26 -40 C-20 -80 20 -80 26 -40", "none", "#9a6c3c", 6), 660, 832, 1.2)
    return b


def p04_library():
    b = rect(0, 0, W, H, "#332621") + floor(760, "#3f2a1c")
    r = R(15)
    for x0 in (20, 1230):
        b += rect(x0, 60, 350, 710, "#4a2e1c")
        for row in range(5):
            y = 200 + row * 132
            x = x0 + 16
            while x < x0 + 320:
                wd = r.uniform(16, 34); ht = r.uniform(70, 108)
                b += rect(x, y - ht, wd - 3, ht, r.choice(["#7a2e2a", "#2f4a5a", "#6a5a2e", "#4a3a5a", "#8a6a3e", "#2e4a34"]))
                x += wd
            b += rect(x0, y, 350, 12, "#6a4528")
    b += rect(430, 70, 740, 500, "#a9812f", 10) + rect(456, 96, 688, 448, "#20202a")
    b += f'<svg x="456" y="96" width="688" height="448" viewBox="456 96 688 448">' + vgrad(456, 96, 688, 448, "#2a3450", "#8a8f98") + clouds(16, 16, 100, 260, 1600, ("#3a4258", "#59627a"), .5)
    b += sea(440, 17, ("#2e5a6a", "#0f2a38"), h=544, w=1144, n=50) + ship(790, 450, .72, "#e8e2d0")
    b += path("M456 470 C560 380 640 520 760 455 C850 405 900 520 1000 450 C1060 410 1110 440 1144 420 L1144 544 L456 544 Z", "#1f4a5c") + path("M560 430 q50 -40 110 10 M900 436 q60 -30 130 0", "none", "#dfeef0", 12) + "</svg>"
    b += glow(300, 300, 420, "#ffd79a", .28)
    b += g(ell(0, -10, 70, 14, "#6a4528") + line(0, -10, 0, -60, "#6a4528", 12) + circ(0, -130, 74, "#8aa0a8") + path("M-40 -170 q30 20 10 50 t40 60 M20 -190 q40 30 20 70", "none", "#6a7a4a", 16) + ell(0, -130, 90, 20, "none", 'stroke="#c79a4a" stroke-width="5"'), 1050, 800, 1.1)
    b += person(700, 830, 1.4, 1, "#3a5a7a", "#2a2a34", "#c9a45c", kid=.78, arm="down")
    return b


def p05_cellar():
    b = rect(0, 0, W, H, "#2a2422") + rect(0, 740, W, 160, "#3a302a")
    for x in (80, 620, 1160):
        b += path(f"M{x} 740 L{x} 300 C{x+80} 40 {x+300} 40 {x+380} 300 L{x+380} 740", "none", "#57493c", 46)
    b += window(1310, 190, 90, 190, vgrad(1310, 190, 90, 190, "#d8c27a", "#8a7a4a"), "#4a4038") + poly([(1310, 190), (1400, 190), (1080, 760), (900, 760)], "#ffdf9a", op(.14))
    b += circ(560, 480, 270, "#5a3620") + circ(560, 480, 232, "#6f4628") + circ(560, 480, 270, "none", 'stroke="#b0653a" stroke-width="20"') + circ(560, 480, 205, "none", 'stroke="#b0653a" stroke-width="12"')
    b += "".join(line(560 + d, 480 - math.sqrt(232 ** 2 - d * d), 560 + d, 480 + math.sqrt(232 ** 2 - d * d), "#4a2c18", 4) for d in range(-180, 200, 60))
    b += rect(548, 640, 24, 40, "#c79a4a") + rect(536, 672, 48, 12, "#c79a4a") + text(560, 470, "GREY", 62, GOLD, 'text-anchor="middle" letter-spacing="10"')
    b += rect(380, 730, 90, 60, "#3a2414") + rect(650, 730, 90, 60, "#3a2414")
    b += person(1080, 800, 1.5, -1, "#5a4a3a", hair="#9a968c", beard="#b0aca2", arm="front", sit=True) + rect(1040, 710, 100, 90, "#6a4a30", 6)
    b += person(860, 830, 1.35, 1, "#3a5a7a", "#2a2a34", "#c9a45c", kid=.75, arm="up")
    b += "".join(g(ell(0, -40, 26, 40, "#2f5a44") + rect(-7, -104, 14, 30, "#2f5a44"), x, 840) for x in (90, 150, 215, 1440, 1505))
    return b


def p06_night():
    b = vgrad(0, 0, W, 560, "#0b1028", "#26345a") + "".join(circ(R(i).uniform(0, W), R(i + 999).uniform(0, 430), R(i + 5).uniform(1, 2.8), "#f3ecd0", op(.8)) for i in range(150))
    b += sea(540, 18, ("#16294a", "#070e22"), glint="#8aa6c8") + ship(1230, 600, .55, "#59607a", "#0c0e1a", True) + circ(1262, 372, 7, "#ffd07a") + glow(1262, 372, 60)
    b += path("M0 900 L0 420 C120 410 260 470 360 560 C460 640 620 660 740 720 L820 900 Z", "#15120f") + trunks(19, 9, 0, 240, 470, "#0f160f")
    b += glow(420, 590, 420, "#ff9a3a", .75)
    b += poly([(380, 660), (404, 556), (424, 612), (446, 528), (462, 660)], "#ff8a2a") + poly([(398, 660), (422, 592), (444, 660)], "#ffd35a") + line(360, 668, 484, 650, "#4a2c18", 14) + line(364, 648, 480, 672, "#4a2c18", 14)
    b += person(260, 694, 1.1, 1, "#22355c", "#1c1c24", "#c9a45c", "cap", sit=True, arm="front")
    b += person(600, 724, 1.05, -1, "#6a5240", "#2a2420", "#6a3c20", sit=True, arm="front") + line(528, 612, 800, 520, "#3a2a1e", 6) + line(800, 520, 800, 800, "#aab4c4", 2)
    b += boat(960, 800, .9, "#2a1c14")
    return b


def p07_sleeping():
    b = vgrad(0, 0, W, 430, "#a8d0e4", "#fbe9c0") + sea(330, 20, ("#7cb4c8", "#4c8ca8")) + hill(470, "#7d9c4a", 21, 30) + hill(620, "#64883a", 22, 30)
    b += crown(120, 180, 300, 190, ("#4f7a3c", "#63904a", "#3f6432"), 23, 100) + rect(90, 260, 44, 400, "#4a3a28")
    b += g(path("M-200 -30 C-170 -100 -60 -96 20 -76 C90 -58 150 -52 200 -12 L-190 -4 Z", "#f4eee4") + "".join(circ(R(i).uniform(-170, 150), R(i + 40).uniform(-62, -16), 6, "#e58a9b") for i in range(26))
           + path("M-240 -20 C-290 -70 -240 -130 -176 -110 C-140 -96 -150 -50 -170 -34 C-190 -20 -220 4 -280 6 Z", "#2e1c12") + circ(-192, -66, 34, SKIN) + path("M-214 -84 C-196 -112 -160 -98 -158 -72 C-172 -90 -196 -90 -214 -84 Z", "#2e1c12")
           + path("M-206 -64 q8 6 16 0", "none", INK, 3) + path("M-196 -48 q6 3 11 -1", "none", "#a0503e", 3) + path("M-150 -58 C-170 -20 -200 -20 -236 -28", "none", SKIN, 17)
           + circ(-240, -28, 9, SKIN) + circ(-247, -28, 7, "none", 'stroke="#f0c14a" stroke-width="4"'), 720, 760, 1.35)
    b += glow(392, 722, 70, "#ffe9a0", .9)
    b += grass(24, 300, 1200, 760, 900, 260) + flowers(25, 40, 1560, 770, 880, 80)
    b += person(1270, 790, 1.45, -1, "#22355c", "#1c1c24", "#c9a45c", "cap", sit=True, arm="down")
    return b


def p08_dawn():
    b = vgrad(0, 0, W, 560, "#38507e", "#b98a9a", "#ffd9a0") + glow(1100, 520, 560, "#ffd27a", .8) + circ(1100, 540, 70, "#fff0c0")
    b += clouds(26, 12, 60, 300, cols=("#d9a0a4", "#f0c4a8", "#8a7a9a"), k=.8) + sea(520, 27, ("#8a7f96", "#2a3f62"), glint="#ffe0b0")
    b += line(0, 522, W, 522, "#ffd77a", 4)
    r = R(28)
    b += "".join(line(1100 - r.uniform(10, 90), y, 1100 + r.uniform(10, 90), y, "#ff6a52", 5, op(f"{r.uniform(.35, .8):.2f}")) for y in range(540, 900, 22))
    b += g(ship(0, 0, .42), 1100, 522) + path("M0 900 L0 600 C160 580 330 610 470 650 L540 700 L500 900 Z", "#2c3424") + grass(29, 0, 460, 640, 720, 120, ("#3f5a2c", "#56703a", "#8a8a4a"))
    b += person(330, 690, 1.35, 1, dress="#efe6d8", hair="#2e1c12", long_hair=True, flowers=True, sit=True, arm="front")
    b += g(ell(0, -30, 58, 28, "#1c1a1e") + circ(52, -62, 24, "#1c1a1e") + poly([(36, -78), (42, -106), (58, -82)], "#1c1a1e") + ell(44, -26, 18, 22, "#e8e2d4") + path("M-54 -34 C-90 -40 -92 -70 -76 -86", "none", "#1c1a1e", 12), 180, 660, 1.0)
    return b


def p09_silk():
    b = rect(0, 0, W, H, "#5a4636") + floor(760, "#4a3020")
    r = R(30)
    for row in range(3):
        y = 190 + row * 150
        b += rect(60, y, 900, 18, "#7a5432")
        x = 90
        while x < 920:
            b += rect(x, y - 110, 56, 110, r.choice(["#b8404a", "#c2693a", "#7a3450", "#d89aa4", "#8a3226", "#c9a24a", "#4a6a7a"]), 18)
            x += 70
    b += window(1120, 130, 340, 420, vgrad(1120, 130, 340, 420, "#a8d0e4", "#f6e6c0") + izba(1290, 540, 1.1, "#d8c8a8", "#8a4a3a", False), "#d9cdb2")
    b += rect(40, 640, 1010, 50, "#8a5c36", 8) + rect(70, 690, 950, 150, "#6a4528")
    b += person(330, 800, 1.5, 1, "#3a3a42", hair="#2e241c", arm="up")
    b += path("M430 560 C600 520 700 700 880 620 C1000 570 1080 600 1150 640 C1260 700 1200 790 1330 830 C1420 860 1500 820 1600 870 L1600 900 L900 900 C900 800 760 700 620 690 L420 660 Z", SCARLET)
    b += path("M450 580 C620 560 700 690 900 645 C1030 610 1100 650 1180 700 C1230 760 1220 830 1360 868", "none", HOT, 18, op(.75)) + path("M470 640 C640 640 760 690 860 690 C1000 700 1040 760 1080 860", "none", DEEP, 24, op(.7))
    b += glow(850, 640, 300, "#ff6a5a", .35)
    b += person(1260, 780, 1.55, -1, "#22355c", "#1c1c24", "#c9a45c", "cap", sit=True, arm="front")
    return b


def p10_music():
    b = vgrad(0, 0, W, 560, "#8cc0e0", "#f6e2b8") + sea(480, 31, ("#4d8fae", "#245875")) + hill(470, "#5a7c4a", 32, 26, W, 500)
    b += line(520, 0, 520, 640, "#4a3422", 26) + line(1180, 0, 1180, 640, "#4a3422", 22) + line(220, 90, 820, 90, "#4a3422", 14) + line(920, 120, 1450, 120, "#4a3422", 12)
    b += path("M240 96 L800 96 C850 240 840 340 790 430 Q520 370 250 430 C310 320 310 210 240 96 Z", SCARLET) + path("M640 110 C720 230 710 330 660 400", "none", HOT, 26, op(.6))
    b += path("M930 126 L1440 126 C1480 240 1470 320 1430 380 Q1180 330 940 380 C990 290 990 200 930 126 Z", DEEP)
    b += rect(0, 640, W, 260, "#a8784a") + "".join(line(0, y, W, y, "#6a4528", 4) for y in range(680, 900, 48)) + line(0, 612, W, 612, "#4a3422", 16) + "".join(line(x, 612, x, 650, "#4a3422", 10) for x in range(20, 1600, 80))
    b += person(360, 840, 1.3, 1, "#6a3a3a", hair="#1c1410", arm="front") + g(ell(0, 0, 22, 34, "#9a5a2a") + line(8, -20, 40, -66, "#3a2414", 9) + line(-34, 26, 54, -30, "#eee6d0", 4), 446, 628)
    b += person(700, 852, 1.35, 1, "#4a5a3a", hair="#c9a45c", beard="#d8b878", arm="front") + line(770, 620, 890, 604, "#d8c27a", 10)
    b += person(1000, 846, 1.3, -1, "#2f4a5a", hair="#3a2618", arm="front") + g(ell(0, 0, 52, 66, "#b83a2a") + ell(0, -30, 52, 18, "#efe6d2") + line(-20, -90, 20, -34, "#d9c49a", 7), 904, 660)
    b += person(1330, 830, 1.4, -1, "#22355c", "#1c1c24", "#c9a45c", "cap", arm="down")
    return b


def p11_road():
    b = vgrad(0, 0, W, 520, "#c99aa0", "#f6d8a0") + glow(1150, 470, 480, "#ffd27a", .7) + sea(500, 33, ("#8a8aa0", "#4a5a7a"), h=640, n=40) + hill(580, "#77804a", 34, 24) + hill(720, "#5c6c38", 35, 20)
    b += path("M300 900 C560 780 500 720 860 660 C1020 630 1180 610 1330 590 L1360 600 C1140 660 940 700 900 760 C860 820 900 860 960 900 Z", "#c9a878")
    b += g(willow(0, 0, 2.6, 36), 220, 720)
    b += g(rect(-130, -130, 260, 70, "#5a4332", 8) + "".join(circ(a, -40, 40, "none", 'stroke="#2e2118" stroke-width="10"') + "".join(line(a, -40, a + 40 * math.cos(k), -40 + 40 * math.sin(k), "#2e2118", 4) for k in (0, 1.05, 2.1, 3.14, 4.2, 5.25)) for a in (-80, 80)) + ell(0, -138, 110, 30, "#1c1a1e"), 1220, 720, 1.0)
    b += person(1030, 790, 1.3, -1, "#2e2a2a", "#1c1a1e", "#1c1a1e", "straw", "#1f1a18", arm="front")
    b += person(770, 810, 1.4, 1, dress="#efe6d8", hair="#2e1c12", long_hair=True, flowers=True, arm="front")
    b += grass(37, 0, 420, 800, 900, 120) + flowers(38, 1250, 1580, 800, 880, 30)
    return b


def p12_arrival():
    b = vgrad(0, 0, W, 520, "#5f9fd0", "#cfe4ee", "#ffe8c0") + clouds(39, 10, 40, 200, cols=("#ffffff", "#f4ece0"), k=.8) + sea(500, 40, ("#3f8fb8", "#1d5a80"))
    b += glow(930, 300, 520, "#ff9a7a", .35) + ship(930, 620, 1.12)
    b += path("M0 900 L0 640 C200 620 380 690 520 760 C640 820 720 860 760 900 Z", "#d9b574")
    b += izba(70, 650, .9, lit=False) + izba(210, 610, .66, "#9a8a70", "#5a3a34", False)
    r = R(41)
    for i in range(13):
        x = 40 + i * 31 + r.uniform(-8, 8)
        b += person(x, 735 + i * 8 + r.uniform(-12, 12), .62, 1, r.choice(["#4a4a52", "#6a4a34", "#3a4a5a", "#5a3a3a"]), hair=r.choice(["#2e1c12", "#8a6a3a", "#555"]),
                    dress=(r.choice(["#7a5a6a", "#5a6a5a"]) if i % 3 == 0 else None), arm=r.choice(["up", "down", "out"]))
    b += person(660, 868, 1.05, 1, dress="#efe6d8", hair="#2e1c12", long_hair=True, flowers=True, arm="up")
    b += person(1290, 790, .8, -1, "#22355c", "#1c1c24", "#c9a45c", "cap", arm="out")
    b += boat(1250, 800, 1.15) + "".join(person(x, 800, .55, -1, "#e8e2d4", hair="#3a2618", arm="front", sit=True) for x in (1310, 1370))
    b += sea(806, 42, ("#2f789e", "#1d5a80"), n=40)
    return b


def p13_boat():
    b = vgrad(0, 0, W, 560, "#f0a080", "#ffd9a8") + sea(520, 43, ("#c87a78", "#2f4a70"), glint="#ffe6c0")
    b += g(ship(0, 0, 1.25), 1180, 610)
    b += glow(520, 560, 420, "#ffe0a0", .45) + boat(520, 800, 2.1)
    b += person(390, 752, 1.45, 1, "#22355c", "#1c1c24", "#c9a45c", "cap", sit=False, arm="front")
    b += person(580, 752, 1.38, -1, dress="#efe6d8", hair="#2e1c12", long_hair=True, flowers=True, arm="front")
    b += boat(520, 802, 2.1) + sea(806, 44, ("#3f5a80", "#1f3458"), glint="#ffd0b0", n=60)
    return b


PICTURES = {"01_workshop": p01_workshop, "02_stream": p02_stream, "03_egle": p03_egle, "04_library": p04_library, "05_cellar": p05_cellar,
            "06_night": p06_night, "07_sleeping": p07_sleeping, "08_dawn": p08_dawn, "09_silk": p09_silk, "10_music": p10_music,
            "11_road": p11_road, "12_arrival": p12_arrival, "13_boat": p13_boat}


def cover(title, author, sub, size):
    """3000x3000: the scarlet sails on a morning sea, a girl on the sand."""
    b = vgrad(0, 0, 3000, 2150, "#141d42", "#3b5688", "#d98a86", "#ffd9a0") + glow(1500, 2100, 1200, "#ffd27a", .8)
    b += sea(2100, 45, ("#7d7896", "#1a2f55"), 3000, 3000, "#ffe0b0", 240, 2.2)
    b += ship(1480, 2330, 2.55)
    r = R(46)
    b += "".join(line(1500 - r.uniform(30, 420), y, 1500 + r.uniform(30, 420), y, "#e0363a", 12, op(f"{r.uniform(.3, .65):.2f}")) for y in range(2370, 2840, 46))
    b += path("M0 3000 L0 2660 C260 2620 520 2700 760 2800 C900 2860 1000 2920 1060 3000 Z", "#2a201c")
    b += person(430, 2800, 2.1, 1, dress="#f2ebe0", hair="#2e1c12", long_hair=True, flowers=True, arm="up")
    txt = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    txt += f'<text x="1500" y="270" font-size="100" letter-spacing="30" fill="#f0d08a">{author}</text>'
    txt += f'<text x="1500" y="640" font-size="{size}" font-weight="700" fill="{CREAM}">{title}</text>'
    txt += rect(1270, 750, 460, 7, GOLD) + rect(1370, 782, 260, 3, GOLD) + f'<text x="1500" y="920" font-size="84" letter-spacing="16" fill="{CREAM}" opacity=".9">{sub}</text></g>'
    return svg(b + txt, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    for fn, a in (("cover", ("Scarlet Sails", "ALEXANDER GRIN", "A FÉERIE · 1923", 330)), ("cover_ru", ("Алые паруса", "АЛЕКСАНДР ГРИН", "ФЕЕРИЯ · 1923", 340))):
        _ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")

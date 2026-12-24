#!/usr/bin/env python3
"""The illustrations of Peter and Fevronia: art/*.svg (1600x900) and the two covers (3000x3000). Flat painted shapes in the manner of the
other books; the drawing helpers come from ../gooseberries/make_art.py. Peter wears a red cloak and a fur-edged cap; Fevronia a blue-green
dress, a long fair braid as a maiden, a white veil as princess, black as a nun. Run in this folder."""
import os, math, importlib.util
_s = importlib.util.spec_from_file_location("gb", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gooseberries", "make_art.py"))
gb = importlib.util.module_from_spec(_s); _s.loader.exec_module(gb)
from random import Random
rect, circ, ell, path, poly, line, g, op, vgrad, glow, svg = gb.rect, gb.circ, gb.ell, gb.path, gb.poly, gb.line, gb.g, gb.op, gb.vgrad, gb.glow, gb.svg
W, H, INK, CREAM, GOLD, SKIN = gb.W, gb.H, gb.INK, gb.CREAM, gb.GOLD, gb.SKIN
RED, FUR, WHITE, TEAL, HAIR, FAIR = "#9a2f2a", "#5a3a26", "#eee8da", "#2f6b6a", "#5a3820", "#d2a24a"
WOOD, WOOD_D, STONE = "#8a6038", "#5a3c24", "#b7a993"


def person(x, y, s=1.0, flip=1, robe="#4a4a52", hat=None, beard=None, hair=HAIR, cloak=None, arms=None, trim=GOLD, sit=False, eyes="open", braid=False):
    """Feet at (0, 0), facing right, about 290 high (sitting: about 235). arms: list of (elbow, hand), shoulder at (-4, top+40)."""
    top = -186 if sit else -240
    sh = top + 40
    hx, hy = 6, top - 20
    b = ""
    if cloak:
        b += path(f"M-30 {top+14} C-70 {top+70} -86 {-90} -92 {-8} L-20 {-8} L-6 {top+20} Z", cloak)
    if braid:
        b += path(f"M-16 {hy+4} C-42 {hy+40} -34 {hy+92} -40 {hy+128}", "none", FAIR, 17) + circ(-40, hy + 132, 9, RED)
    if sit:
        b += path(f"M-38 {top+20} C-30 {top-6} 30 {top-6} 38 {top+20} L46 -96 L104 -92 C112 -80 108 -40 110 0 L40 0 L36 -62 L-46 -62 Z", robe)
    else:
        b += path(f"M-32 {top+20} C-26 {top-8} 26 {top-8} 32 {top+20} C40 {top+100} 56 -70 66 0 L-62 0 C-52 -70 -40 {top+100} -32 {top+20} Z", robe)
        b += path("M-60 -12 L64 -12", "none", trim, 9) + ell(20, 1, 22, 8, INK)
    b += path(f"M2 {top+10} L8 {(-70 if sit else -16)}", "none", trim, 6, op(.85)) + path(f"M-34 {top+92} Q0 {top+106} 40 {top+90}", "none", trim, 7)
    b += circ(hx, hy, 27, SKIN) + circ(hx + 27, hy + 3, 4.6, SKIN)
    if eyes == "open":
        b += circ(hx + 13, hy - 4, 2.9, INK) + path(f"M{hx+7} {hy-12} q7 -4 14 0", "none", "#6a4428", 2.4)
    else:
        b += path(f"M{hx+8} {hy-3} q5 4 11 0", "none", INK, 2.6)
    b += path(f"M{hx+13} {hy+13} q6 3 11 -1", "none", "#a0503e", 3)
    if beard:
        b += path(f"M{hx-16} {hy+4} C{hx-6} {hy+52} {hx+22} {hy+56} {hx+28} {hy+10} C{hx+18} {hy+22} {hx+4} {hy+20} {hx-16} {hy+4} Z", beard)
    if hat in ("prince", "bare"):
        b += path(f"M{hx-28} {hy+2} C{hx-36} {hy-34} {hx+22} {hy-42} {hx+27} {hy-12} C{hx+6} {hy-18} {hx-8} {hy-10} {hx-10} {hy+24} L{hx-28} {hy+26} Z", hair)
    if hat == "prince":
        b += path(f"M{hx-26} {hy-20} C{hx-20} {hy-66} {hx+24} {hy-66} {hx+29} {hy-20} Z", RED) + rect(hx - 30, hy - 28, 62, 14, FUR, 6) + circ(hx + 2, hy - 55, 6, GOLD)
    elif hat == "crown":          # a princess's headdress over a white veil
        b += path(f"M{hx-24} {hy-18} C{hx-46} {hy+10} {hx-40} {hy+66} {hx-52} {hy+104} L{hx-16} {hy+90} C{hx-14} {hy+40} {hx-18} {hy+4} {hx+28} {hy-16} Z", WHITE)
        b += path(f"M{hx-28} {hy-16} C{hx-24} {hy-60} {hx+28} {hy-60} {hx+30} {hy-16} Z", RED) + path(f"M{hx-28} {hy-17} L{hx+30} {hy-17}", "none", GOLD, 9) + "".join(circ(hx - 18 + k * 12, hy - 27, 3.4, CREAM) for k in range(5))
    elif hat == "maiden":
        b += path(f"M{hx-28} {hy+10} C{hx-34} {hy-36} {hx+24} {hy-40} {hx+28} {hy-10} C{hx+2} {hy-22} {hx-10} {hy-6} {hx-12} {hy+22} Z", FAIR) + path(f"M{hx-24} {hy-20} Q{hx+4} {hy-36} {hx+28} {hy-16}", "none", RED, 7)
    elif hat == "nun":
        b += path(f"M{hx-26} {hy-14} C{hx-22} {hy-58} {hx+28} {hy-58} {hx+30} {hy-14} C{hx+4} {hy-24} {hx-8} {hy-8} {hx-10} {hy+36} C{hx-14} {hy+70} {hx-30} {hy+92} {hx-56} {hy+112} C{hx-40} {hy+60} {hx-46} {hy+10} {hx-26} {hy-14} Z", "#1f1d22")
        b += path(f"M{hx+2} {hy-44} v18 m-8 -12 h16", "none", CREAM, 3)
    elif hat is None:
        b += path(f"M{hx-28} {hy+8} C{hx-36} {hy-36} {hx+24} {hy-42} {hx+28} {hy-10} C{hx+4} {hy-20} {hx-8} {hy-8} {hx-10} {hy+22} Z", hair)
    for e, h in (arms if arms is not None else [((14, sh + 52), (22, sh + 100))]):
        d = f"M-4 {sh} L{e[0]} {e[1]} L{h[0]} {h[1]}"
        b += path(d, "none", INK, 27, op(.28)) + path(d, "none", robe, 22) + circ(h[0], h[1], 11, SKIN)
    return g(b, x, y, s, flip)


def shadow(x, y, rx=80): return ell(x, y + 2, rx, 14, "#1a120c", op(.3))


def sword(x, y, ang, s=1.0):
    b = poly([(-7, 0), (7, 0), (5, -176), (0, -196), (-5, -176)], "#dfe6ea") + line(0, -6, 0, -168, "#9aa8b2", 3)
    b += rect(-30, -2, 60, 10, GOLD, 4) + rect(-6, 8, 12, 40, WOOD_D, 3) + circ(0, 56, 11, GOLD)
    return f'<g transform="translate({x} {y}) rotate({ang}) scale({s})">{b}</g>'


def bricks(x, y, w, h, cols=("#a8674a", "#98583e", "#b2755a"), seed=3, bw=92, bh=38):
    r = Random(seed)
    b = rect(x, y, w, h, "#7b5240")
    for row in range(int(h // bh) + 1):
        for k in range(-1, int(w // bw) + 1):
            x0 = x + k * bw + (row % 2) * bw / 2
            a, z = max(x0 + 3, x), min(x0 + bw - 3, x + w)
            if z > a:
                b += rect(a, y + row * bh + 3, z - a, min(bh - 6, h - row * bh - 3), r.choice(cols), 3)
    return b


def floor(y, col="#6e4c30", line_="#543822"):
    return rect(0, y, W, H - y, col) + "".join(line(0, y + d, W, y + d, line_, 3) for d in (34, 82, 146)) + "".join(line(800 + (x - 800) * 1.0, y, 800 + (x - 800) * 1.45, H, line_, 2) for x in range(-200, 1900, 190))


def arch_window(x, y, w, h, sky="#24365c", star=True):
    d = f"M{x} {y+h} L{x} {y+w/2} A{w/2} {w/2} 0 0 1 {x+w} {y+w/2} L{x+w} {y+h} Z"
    b = path(d, sky, "#e0d2b4", 14) + line(x + w / 2, y, x + w / 2, y + h, "#e0d2b4", 6) + line(x, y + h * .55, x + w, y + h * .55, "#e0d2b4", 6)
    if star:
        b += circ(x + w * .72, y + h * .3, 4, CREAM) + circ(x + w * .26, y + h * .42, 3, CREAM)
    return b


def candle(x, y, s=1.0):
    b = rect(-22, -6, 44, 8, GOLD, 3) + rect(-5, -78, 10, 74, "#eadcae", 3) + ell(0, -92, 7, 15, "#ffb13c") + ell(0, -89, 3, 8, "#fff2c0")
    return glow(x, y - 90 * s, 190 * s, "#ffcf7a", .5) + g(b, x, y, s)


def serpent(x, y, s=1.0):
    """A winged serpent rearing up, head to the left."""
    G, D, B = "#4f7a45", "#2f4f30", "#c9b45e"
    body = "M330 -10 C200 40 20 20 40 -80 C56 -160 190 -130 180 -220 C172 -300 60 -320 -40 -300"
    wing = lambda dx, col: path(f"M{90+dx} -190 C{120+dx} -360 {230+dx} -420 {330+dx} -430 C{300+dx} -380 {320+dx} -340 {350+dx} -310 C{300+dx} -310 {290+dx} -270 {300+dx} -230 C{250+dx} -250 {220+dx} -220 {210+dx} -180 C{180+dx} -210 {140+dx} -200 {90+dx} -190 Z", col, D, 5)
    b = wing(30, "#6b4a52") + path(body, "none", D, 70) + path(body, "none", G, 58) + path(body, "none", B, 16, op(.8)) + wing(-20, "#8a4f54")
    b += path("M330 -10 C380 -30 390 -80 366 -100", "none", G, 22) + poly([(352, -116), (384, -130), (372, -92)], D)
    b += path("M-28 -332 C-80 -350 -130 -320 -186 -316 L-120 -296 L-176 -262 C-120 -262 -74 -268 -22 -270 C6 -280 8 -320 -28 -332 Z", G, D, 5)
    b += path("M-120 -296 L-186 -290 m0 0 l-22 -12 m22 12 l-20 14", "none", "#c83c2c", 6)
    b += "".join(poly([(a, -313), (a + 8, -296), (a + 15, -312)], CREAM) for a in (-168, -146)) + circ(-58, -312, 11, "#ffd23c") + ell(-60, -312, 3, 9, INK)
    b += poly([(-20, -326), (6, -372), (6, -318)], D) + poly([(-50, -332), (-36, -368), (-24, -330)], D)
    return g(b, x, y, s)


def room(wall="#7a3f36", trim=GOLD, fy=700):
    b = vgrad(0, 0, W, fy, "#4a2430", wall, "#9a5a3e")
    b += "".join(path(f"M{x} {fy} L{x} 190 A150 150 0 0 1 {x+300} 190 L{x+300} {fy}", "none", "#c08a52", 12, op(.55)) for x in (20, 350, 1250))
    b += rect(0, fy - 66, W, 20, trim, 0, op(.6))
    return b + floor(fy)


def s_serpent():
    b = room() + arch_window(720, 110, 180, 300)
    b += candle(130, 600, 1.2) + rect(80, 600, 100, 110, WOOD_D, 6)
    b += shadow(1190, 800, 200) + serpent(1100, 790, 1.25)
    b += shadow(520, 820, 110) + person(520, 820, 1.55, robe="#2f4a6a", hat="prince", beard="#5a3820", cloak=RED, arms=[((46, -186), (86, -232))]) + sword(653, 460, 52, 1.1)
    b += shadow(280, 800, 80) + person(270, 800, 1.3, robe="#6a3b62", hat="crown", arms=[((34, -150), (22, -172))])
    return b


def s_sword():
    b = rect(0, 0, W, H, "#3a2a2a") + bricks(0, 0, W, 760, ("#8c5a46", "#7d4c3a", "#97654e"), 5)
    b += "".join(path(f"M{x} 0 L{x} 190 C{x+40} 90 {x+200} 90 {x+240} 190 L{x+240} 0 Z", "#2c1f22") for x in (0, 240, 1120, 1360))
    b += arch_window(90, 250, 150, 340, "#5a7aa0", False) + floor(760, "#5c4a3c", "#43342a")
    b += rect(790, 330, 420, 130, "#1a1014", 6) + glow(1000, 395, 330, "#ffe2a0", .75)
    b += sword(850, 396, 90, 1.45)
    b += shadow(560, 840, 110) + person(560, 840, 1.6, robe="#2f4a6a", hat="prince", beard=None, cloak=RED, arms=[((44, -170), (82, -196))])
    b += glow(1310, 580, 260, "#fff4cc", .6) + shadow(1310, 830, 70) + person(1310, 830, 1.2, -1, robe=WHITE, hat="bare", hair=FAIR, arms=[((50, -200), (104, -268))])
    b += candle(1500, 830, 1.5) + candle(120, 840, 1.3)
    return b


def hare(x, y, s=1.0, flip=1):
    C, D = "#b09a7c", "#8a745a"
    b = ell(-30, -30, 42, 32, C) + ell(10, -52, 46, 28, C, 'transform="rotate(-24 10 -52)"') + circ(52, -84, 25, C)
    b += ell(38, -130, 9, 36, C, 'transform="rotate(-22 38 -130)"') + ell(62, -132, 9, 36, D, 'transform="rotate(2 62 -132)"') + ell(39, -130, 4, 24, "#d9a9a0", 'transform="rotate(-22 39 -130)"')
    b += circ(61, -90, 4, INK) + circ(77, -80, 4, "#6a3a30") + line(34, -40, 70, -16, C, 13) + line(-42, -14, -4, 8, D, 18) + circ(-72, -36, 13, CREAM)
    return g(b, x, y, s, flip)


def izba():
    b = rect(0, 0, W, 690, "#8a6440")
    for k, y in enumerate(range(0, 690, 74)):
        b += rect(0, y, W, 70, "#94683f" if k % 2 else "#86603a", 30)
    return b + floor(690, "#a47a4a", "#83603a")


def loom(x, y, s=1.0):
    b = "".join(rect(a, -300, 22, 300, WOOD_D, 4) for a in (-130, 190)) + rect(-140, -306, 364, 22, WOOD, 6) + rect(-140, -70, 364, 18, WOOD_D, 4)
    b += "".join(line(a, -284, a * .9 + 6, -150, "#efe6d2", 2, op(.9)) for a in range(-96, 184, 11))
    b += rect(-104, -156, 290, 78, "#e8ddc0", 4) + "".join(line(-104, -140 + k * 17, 186, -140 + k * 17, "#b7433a" if k == 1 else "#cfc1a0", 4) for k in range(4))
    b += rect(-112, -180, 306, 16, WOOD, 5)
    return g(b, x, y, s)


def s_loom():
    b = izba() + arch_window(120, 150, 170, 250, "#a9cbe0", False)
    b += rect(1260, 130, 240, 600, "#3a2818") + rect(1282, 152, 196, 578, "#a9cbe0") + gb.hill(520, "#6f8a52", 4, 20, 196, 210).replace("<path ", '<path transform="translate(1282 152) scale(1 1)" ', 1) if False else ""
    b += rect(1260, 130, 250, 620, "#3a2818") + rect(1284, 154, 202, 596, "#b9d6e4") + rect(1284, 560, 202, 190, "#7d9a58") + gb.poplar(1420, 600, .7, 3)
    b += rect(120, 640, 330, 34, WOOD, 6) + "".join(rect(a, 670, 22, 90, WOOD_D) for a in (140, 408))
    b += ell(240, 610, 54, 40, "#a8643c") + rect(208, 562, 64, 16, "#8a4f30", 5)
    b += shadow(560, 810, 120) + person(520, 810, 1.45, robe=TEAL, hat="maiden", braid=True, sit=True, arms=[((48, -108), (112, -122))])
    b += loom(790, 812, 1.15)
    b += shadow(1060, 830, 70) + hare(1060, 790, 1.15, -1) + path("M1110 840 q-20 14 -56 8 M1130 812 q10 8 30 4", "none", "#6a4a2a", 4, op(.5))
    b += shadow(1350, 800, 80) + person(1360, 800, 1.35, -1, robe="#6a5a3a", hat=None, hair="#8a5a2a", trim=RED, arms=[((34, -150), (52, -186))])
    return b


def s_flax():
    b = izba()
    b += rect(70, 250, 420, 520, "#e3dccb", 26) + rect(50, 230, 460, 46, "#cfc6b2", 10) + rect(190, 500, 180, 190, "#2b1c14", 80) + glow(280, 640, 170, "#ff9a3c", .8) + ell(280, 668, 66, 22, "#e0642c")
    b += "".join(line(a, 170, a + 40, 170, WOOD, 16) for a in (80, 190, 300)) + line(60, 150, 520, 150, WOOD_D, 10)
    b += shadow(690, 820, 100) + person(690, 820, 1.55, robe=TEAL, hat="maiden", braid=True, arms=[((44, -160), (100, -166))])
    b += shadow(1110, 820, 100) + person(1110, 820, 1.5, -1, robe="#6a5a3a", hat=None, hair="#8a5a2a", trim=RED, arms=[((44, -160), (100, -164))])
    b += g(rect(-60, -17, 120, 34, "#9a6c3c", 10) + ell(60, 0, 10, 17, "#d8b47c") + circ(60, 0, 5, "#a87c4a") + line(-40, -6, 30, -6, "#6a4a2a", 3), 900, 560, 1.0)
    b += rect(1260, 690, 290, 30, WOOD, 6) + "".join(rect(a, 716, 20, 80, WOOD_D) for a in (1280, 1510))
    r = Random(9)
    b += "".join(path(f"M1310 {668+r.uniform(-6,6):.0f} C1370 {650+r.uniform(-10,22):.0f} 1440 {690+r.uniform(-22,10):.0f} {1500+r.uniform(-8,18):.0f} {672+r.uniform(-16,20):.0f}", "none", r.choice(("#d9c48a", "#c9b06e", "#e8d8a4")), 3) for _ in range(40)) + rect(1356, 652, 16, 40, RED, 4)
    return b


def s_crumbs():
    b = room("#6e3440") + arch_window(1280, 100, 170, 300, "#8fb0c8", False)
    b += shadow(330, 800) + person(330, 800, 1.5, robe="#2f4a6a", hat="prince", beard="#5a3820", cloak=RED, arms=[((66, -150), (150, -174))])
    b += shadow(1110, 800) + person(1110, 800, 1.5, -1, robe=TEAL, hat="crown", arms=[((66, -148), (176, -176))])
    b += rect(300, 650, 1000, 46, "#e9e1cd", 8) + path("M320 694 L1280 694 L1240 850 L360 850 Z", "#d9cfb6") + "".join(line(x, 700, x + (x - 800) * .06, 846, "#b7433a", 6) for x in range(420, 1240, 130))
    b += "".join(ell(x, 644, 62, 15, "#c9ced4") + ell(x, 634, 42, 17, "#b8863c") for x in (450, 1140)) + candle(640, 650, 1.1)
    # the open hand with the incense
    cx, cy = 790, 520
    b += glow(cx, cy - 60, 250, "#fff0c0", .85)
    for d, col, w in (("M", "#a8785a", 7), ("M", SKIN, 0)):
        for x1, y1, x2, y2 in ((806, 540, 728, 520), (806, 546, 718, 538), (810, 552, 724, 558), (814, 558, 744, 576)):
            b += line(x1, y1, x2, y2, col, 17 + w)
        b += path("M822 538 C814 508 796 494 776 498", "none", col, 18 + w) + ell(818, 546, 40 + w / 2, 22 + w / 2, col)
    b += line(852, 540, 828, 546, SKIN, 24)
    r = Random(4)
    b += "".join(circ(cx + r.uniform(-30, 34), cy + r.uniform(12, 30), r.uniform(6, 11), r.choice(("#f3d98a", "#e8c060", "#fff0bc", "#d9a84a"))) for _ in range(30))
    b += "".join(path(f"M{cx+d} {cy-20} C{cx+d-50} {cy-90} {cx+d+60} {cy-130} {cx+d+4} {cy-230}", "none", "#f4efe4", 9, op(.55)) for d in (-32, 8, 44))
    return b


def cauldron(x, y, s=1.0):
    return g(path("M-46 -6 C-46 62 46 62 46 -6 Z", "#2b2b30") + ell(0, -6, 48, 10, "#4a4a52") + path("M-42 -10 C-30 -62 30 -62 42 -10", "none", "#2b2b30", 4), x, y, s)


def boat(x, y, s=1.0):
    b = path("M-170 -20 C-120 46 120 46 180 -34 C130 -16 -110 -8 -170 -20 Z", WOOD_D) + path("M-150 -2 C-80 22 90 22 156 -10", "none", WOOD, 7)
    b += line(10, -16, 10, -190, WOOD_D, 8) + path("M16 -180 C80 -160 80 -100 16 -76 Z", "#e6dcc2")
    return g(b, x, y, s)


def tree(x, y, s, seed):
    b = path("M-12 0 C-6 -90 -10 -200 -4 -300 L8 -300 C10 -200 6 -90 14 0 Z", "#6a4a30") + line(0, -200, -60, -286, "#6a4a30", 9) + line(0, -230, 58, -316, "#6a4a30", 9)
    b += gb.crown(0, -340, 130, 100, ("#5f8a46", "#78a352", "#4c7440", "#92b660"), seed, 110)
    return g(b, x, y, s)


def s_trees():
    b = vgrad(0, 0, W, 520, "#7d9ac0", "#f0c9a0", "#fbe3a8") + glow(1220, 470, 380, "#fff2c0", .9) + circ(1220, 480, 66, "#fdeab0")
    b += gb.hill(470, "#7f9a78", 6, 24) + rect(0, 500, W, 190, "#7ba2b8") + "".join(line(x, y, x + 110, y, "#dbe8ec", 4, op(.6)) for x, y in ((60, 540), (340, 600), (900, 560), (1180, 530), (1330, 640), (640, 520)))
    b += boat(1220, 620, 1.0) + boat(1470, 570, .6)
    b += path("M0 660 C300 610 640 700 960 690 C1200 684 1400 720 1600 700 L1600 900 L0 900 Z", "#8a9a50")
    b += tree(150, 760, 1.25, 3) + tree(560, 740, 1.15, 8)
    b += line(150, 560, 560, 560, WOOD_D, 12) + cauldron(290, 620, 1.1) + cauldron(430, 620, .95) + line(290, 560, 290, 560, INK, 3)
    b += ell(360, 790, 70, 14, "#3a2a20") + "".join(path(f"M{x} 790 q-12 -26 6 -42 q4 18 14 22 q6 8 -2 20 Z", c) for x, c in ((334, "#e0642c"), (360, "#f0a03c"), (384, "#d04a2c")))
    b += shadow(890, 850, 90) + person(890, 850, 1.45, -1, robe=TEAL, hat="crown", arms=[((46, -190), (92, -216))])
    b += shadow(1120, 860, 90) + person(1120, 860, 1.5, -1, robe="#2f4a6a", hat="prince", beard="#5a3820", cloak=RED, arms=[((20, -148), (48, -176))])
    return b


def s_veil():
    b = rect(0, 0, W, H, "#2b2436") + vgrad(0, 0, W, 700, "#1e1a2c", "#3a2c3c", "#5a3c3a") + floor(700, "#4a3428", "#332318")
    b += arch_window(260, 90, 190, 340) + rect(1260, 150, 230, 600, "#1a1210", 8) + rect(1284, 174, 182, 576, "#24365c")
    b += rect(560, 120, 130, 170, GOLD, 8) + rect(572, 132, 106, 146, "#6a3040") + circ(625, 185, 30, GOLD) + circ(625, 187, 19, SKIN) + path("M596 278 C596 224 654 224 654 278 Z", "#2f4a6a")
    b += glow(900, 560, 520, "#ffcf7a", .35)
    b += shadow(620, 810, 130) + person(600, 810, 1.6, robe="#1f1d22", hat="nun", trim="#6a6070", sit=True, arms=[((50, -106), (124, -122))])
    # the frame with the veil: two saints finished, the robe of the third not yet
    b += line(780, 660, 760, 810, WOOD_D, 14) + line(1140, 660, 1160, 810, WOOD_D, 14) + rect(720, 560, 460, 130, WOOD, 8) + rect(736, 572, 428, 106, "#8a2f3a", 4)
    for k, x in enumerate((820, 950, 1080)):
        b += circ(x, 605, 26, GOLD) + circ(x, 607, 15, SKIN)
        b += path(f"M{x-28} 670 C{x-26} 612 {x+26} 612 {x+28} 670 Z", ("#2f6b6a", "#d9c48a", "none")[k], None if k < 2 else CREAM, 0 if k < 2 else 2.5)
    b += path("M800 690 L1100 690", "none", GOLD, 6) + line(880, 596, 846, 640, "#dfe6ea", 3) + path("M846 640 C836 668 868 662 872 682", "none", GOLD, 2.5)
    b += candle(1230, 640, 1.4) + rect(1205, 640, 50, 170, WOOD_D, 4)
    b += shadow(1390, 790, 70) + person(1390, 790, 1.3, -1, robe="#5a5048", hat=None, hair="#6a4a30", trim=STONE, arms=[((34, -150), (38, -184))])
    return b


def s_coffin():
    b = vgrad(0, 0, W, 700, "#171a30", "#343050", "#6a5050") + floor(700, "#6a6058", "#4a423c")
    b += "".join(rect(x, 80, 60, 640, "#9a8a78") + rect(x - 16, 80, 92, 34, "#b7a993") + rect(x - 16, 690, 92, 34, "#b7a993") for x in (120, 1420))
    b += "".join(path(f"M{x} 420 L{x} 240 A100 100 0 0 1 {x+200} 240 L{x+200} 420 Z", "#24365c", GOLD, 9) for x in (290, 1110))
    b += glow(800, 330, 520, "#ffe8ac", .75) + path("M800 90 v210 M730 160 h140", "none", GOLD, 20)
    b += path("M300 520 L1300 520 L1250 760 L350 760 Z", "#a89a84") + rect(280, 492, 1040, 40, "#c9bca4", 8) + rect(360, 560, 880, 5, "#877a66") + rect(380, 724, 840, 5, "#877a66")
    # two places in one stone, with only a partition between them
    b += rect(330, 370, 940, 126, "#5a4c40", 16) + rect(792, 370, 16, 126, "#c9bca4")
    for x, flip, robe in ((420, 1, "#2a272e"), (1180, -1, "#1f1d22")):
        f = 1 if flip > 0 else -1
        b += path(f"M{x+f*50} 488 C{x+f*40} 420 {x+f*120} 410 {x+f*340} 440 L{x+f*352} 488 Z", robe)
        b += circ(x + f * 20, 440, 46, GOLD, op(.85)) + circ(x + f * 22, 444, 29, SKIN) + path(f"M{x+f*8} 438 q6 5 12 0 M{x+f*28} 438 q6 5 12 0", "none", INK, 2.6)
        b += path(f"M{x+f*22-30} 436 C{x+f*22-28} 402 {x+f*22+28} 402 {x+f*22+30} 436 C{x+f*22+10} 424 {x+f*22-10} 424 {x+f*22-30} 436 Z", "#141318")
        if flip < 0:      # her white wimple under the black hood
            b += path(f"M{x+f*22-27} 440 Q{x+f*22} 414 {x+f*22+27} 440", "none", WHITE, 8) + path(f"M{x+f*22-30} 462 Q{x+f*22} 486 {x+f*22+30} 462", "none", WHITE, 12)
        if flip > 0:
            b += path(f"M{x+f*4} 456 q18 40 40 4 q-20 8 -40 -4 Z", "#8a7a6a")
    b += "".join(candle(x, 800, 1.5) for x in (240, 560, 1040, 1360))
    return b


def peter(x, y, s): return person(x, y, s, 1, robe="#2f4a6a", hat="prince", beard="#5a3820", cloak=RED, arms=[((40, -150), (64, -150))])
def fevronia(x, y, s): return person(x, y, s, -1, robe=TEAL, hat="crown", arms=[((40, -150), (64, -150))])


def cover(title_lines, author, sub, size):
    b = vgrad(0, 0, 3000, 3000, "#1f3450", "#2c4a68", "#e0b878", "#8a9a50", "#3c4a2a")
    b += glow(1500, 1800, 1150, "#ffe2a0", .75) + circ(1500, 1720, 330, "#fbe6ac", op(.9))
    b += g(gb.hill(470, "#6f8a68", 6, 24), 0, 690, 1.9) + rect(0, 2130, 3000, 250, "#6f97b0") + "".join(line(x, y, x + 260, y, "#dbe8ec", 9, op(.6)) for x, y in ((180, 2200), (900, 2300), (1900, 2220), (2400, 2320)))
    b += path("M0 2360 C700 2250 1900 2480 3000 2340 L3000 3000 L0 3000 Z", "#6d7c3c")
    b += tree(300, 2560, 3.0, 3) + tree(2730, 2540, 2.8, 8)
    b += ell(1500, 2730, 700, 60, "#2a2a18", op(.35)) + peter(1210, 2720, 4.4) + fevronia(1790, 2720, 4.4) + hare(2160, 2780, 2.2, -1)
    t = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    t += f'<text x="1500" y="270" font-size="96" letter-spacing="30" fill="#e3c27a">{author}</text>'
    for k, ln in enumerate(title_lines):
        t += f'<text x="1500" y="{590 + k * 280}" font-size="{size}" font-weight="700" fill="{CREAM}">{ln}</text>'
    y = 590 + (len(title_lines) - 1) * 280 + 100
    t += rect(1270, y, 460, 7, GOLD) + rect(1370, y + 32, 260, 3, GOLD) + f'<text x="1500" y="{y+160}" font-size="80" letter-spacing="14" fill="{CREAM}">{sub}</text></g>'
    return svg(b + t, 3000, 3000, vignette=False)


PICTURES = {"1_serpent": s_serpent, "2_sword": s_sword, "3_loom": s_loom, "4_flax": s_flax, "5_crumbs": s_crumbs, "6_trees": s_trees, "7_veil": s_veil, "8_coffin": s_coffin}
if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        gb._ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    for fn, a in (("cover", (("Peter and", "Fevronia"), "YERMOLAI-ERAZM", "OF MUROM · 16TH CENTURY", 280)), ("cover_ru", (("Петр", "и Феврония"), "ЕРМОЛАЙ-ЕРАЗМ", "МУРОМСКИЕ · XVI ВЕК", 290))):
        gb._ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")

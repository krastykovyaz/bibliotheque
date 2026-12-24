#!/usr/bin/env python3
"""The illustrations of Fet, Selected Poems: art/*.svg (1600x900), one for every poem, and the two covers (3000x3000). Run in this folder."""
import math, os
from art_base import *
from art_base import _ids
from art_people import *


def bare_birch(x, y, s=1.0, seed=1, bark="#efece4", twig="#e8edf4", hang=True):
    """A winter birch: white trunk, limbs and hanging frosted twigs."""
    r = R(seed)
    b = path("M-26 0 C-14 -160 -20 -330 -6 -520 L8 -520 C16 -330 14 -160 30 0 Z", bark)
    b += "".join(line(-14, (a := -r.uniform(20, 400)), r.uniform(-2, 14), a - 4, "#34343a", r.uniform(3, 7)) for _ in range(26))
    for k in range(9):
        y0 = -200 - k * 36
        d = -1 if k % 2 else 1
        ex, ey = d * r.uniform(90, 230), y0 - r.uniform(50, 120)
        b += path(f"M0 {y0} Q{ex*.5:.0f} {ey-30:.0f} {ex:.0f} {ey:.0f}", "none", "#c9c6c0", 10 - k * .5)
        if hang:
            for j in range(9):
                t = (j + 1) / 9
                px, py = ex * t, y0 + (ey - y0) * t - 40 * t * (1 - t) * 2
                ln = r.uniform(50, 160)
                b += path(f"M{px:.0f} {py:.0f} q{d*10} {ln*.3:.0f} {d*r.uniform(-4, 14):.0f} {ln:.0f}", "none", twig, 2.6)
                b += "".join(circ(px + r.uniform(-8, 12), py + ln * r.uniform(.3, 1.05), r.uniform(2, 5.5), "#ffffff", op(f"{r.uniform(.6, 1):.2f}")) for _ in range(5))
    return g(b, x, y, s)


def snowflakes(seed, n=200, x0=0, x1=W, y0=0, y1=H, r0=1.5, r1=5):
    r = R(seed)
    return "".join(circ(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(r0, r1), "#ffffff", op(f"{r.uniform(.35, .95):.2f}")) for _ in range(n))


def bird(x, y, s=1.0, col="#2c2a30", up=True):
    d = "M-44 -18 Q-16 -30 0 0 Q16 -30 44 -18 Q16 -14 0 12 Q-16 -14 -44 -18 Z" if up else "M-44 8 Q-18 -18 0 0 Q18 -18 44 8 Q18 -2 0 12 Q-18 -2 -44 8 Z"
    return g(path(d, col), x, y, s)


def crane(x, y, s=1.0, col="#3a3a44", up=True):
    w = "M-6 0 C-30 -40 -60 -62 -110 -66 C-70 -40 -48 -10 -20 10 Z M8 0 C24 -48 50 -76 98 -90 C66 -54 46 -16 24 10 Z" if up else "M-6 0 C-40 4 -72 24 -104 54 C-62 42 -34 30 -4 16 Z M8 0 C40 6 66 28 92 62 C54 46 32 30 10 16 Z"
    b = path(w, col) + ell(2, 8, 44, 13, col) + path("M38 6 C66 -2 80 -14 100 -16", "none", col, 8) + circ(102, -17, 8, col) + line(108, -18, 132, -15, col, 4) + line(-38, 12, -106, 24, col, 4)
    return g(b, x, y, s)


def nightingale(x, y, s=1.0, col="#7a5a3e"):
    b = path("M-58 8 L-104 34 L-56 -6 Z", "#5e432e") + ell(-8, -4, 56, 34, col, 'transform="rotate(-14 -8 -4)"') + ell(2, 6, 36, 20, "#c8a882", 'transform="rotate(-14 2 6)"')
    b += circ(38, -32, 25, col) + poly([(56, -44), (92, -56), (60, -30)], "#3a2a1c") + poly([(58, -32), (84, -24), (56, -24)], "#3a2a1c") + circ(44, -38, 4.5, INK)
    b += path("M-40 -14 C-12 -34 16 -20 24 0 C0 2 -24 2 -40 -14 Z", "#6a4a32") + line(-10, 28, -12, 48, "#4a3424", 5) + line(14, 24, 16, 46, "#4a3424", 5)
    return g(b, x, y, s)


def notes(x, y, s=1.0, col="#f4e6b0"):
    b = ""
    for dx, dy, k in ((0, 0, 1.0), (60, -54, .8), (126, -30, .65), (150, -104, .55)):
        b += g(ell(0, 0, 15, 11, col) + line(13, -2, 13, -56, col, 5) + path("M13 -56 q26 6 22 34", "none", col, 5), dx, dy, k)
    return g(b, x, y, s)


def cat(x, y, s=1.0, col="#8a6a4c", eyes="closed"):
    b = path("M62 -20 C132 -8 128 -70 96 -76", "none", col, 22) + ell(8, -46, 66, 50, col) + ell(-24, -26, 24, 26, col)
    b += poly([(-78, -130), (-70, -176), (-40, -146)], col) + poly([(-22, -146), (8, -176), (14, -128)], col) + circ(-32, -112, 46, col)
    b += "".join(path(f"M{a} -156 l6 24", "none", "#6a4c34", 6) for a in (-46, -32, -18)) + "".join(path(f"M{a} -60 q14 12 8 34", "none", "#6a4c34", 8) for a in (10, 34, 54))
    if eyes == "closed":
        b += path("M-60 -116 q12 10 24 0 M-28 -116 q12 10 24 0", "none", INK, 4.5)
    else:
        b += ell(-48, -116, 8, 9, "#d8d060") + ell(-16, -116, 8, 9, "#d8d060") + ell(-46, -116, 3, 8, INK) + ell(-14, -116, 3, 8, INK)
    b += poly([(-38, -102), (-26, -102), (-32, -94)], "#c87a70") + path("M-32 -94 q-8 14 -18 6 M-32 -94 q8 14 18 6", "none", INK, 3)
    b += "".join(line(-32 + d * 18, -96 + k, -32 + d * 78, -102 + k * 3, "#f0e8da", 2) for d in (-1, 1) for k in (0, 8))
    b += ell(-44, -6, 20, 12, "#e8ddc8") + ell(-4, -4, 20, 12, "#e8ddc8")
    return g(b, x, y, s)


def rider(x, y, s=1.0, col="#2a2226"):
    """A rider on a galloping horse, heading right; (x, y) on the ground under the horse."""
    b = "".join(path(d, "none", col, 15) for d in ("M-70 -110 L-120 -66 L-150 -24", "M-50 -100 L-70 -52 L-108 -12", "M56 -106 L112 -84 L150 -38", "M50 -100 L86 -54 L84 -6"))
    b += ell(0, -126, 96, 40, col) + path("M60 -144 L112 -214", "none", col, 36) + ell(128, -214, 34, 18, col, 'transform="rotate(28 128 -214)"') + poly([(102, -224), (104, -252), (118, -228)], col)
    b += path("M-90 -138 C-140 -160 -168 -130 -196 -138", "none", col, 18) + path("M64 -168 C40 -186 36 -200 8 -200", "none", col, 12)
    b += path("M-18 -158 L14 -124 L34 -96", "none", "#2f3a52", 17) + path("M-22 -156 C-18 -200 -6 -224 14 -238", "none", "#8a3430", 34) + circ(24, -256, 17, SKIN) + ell(24, -268, 24, 9, col)
    b += path("M8 -228 L48 -204 L90 -198", "none", "#8a3430", 11) + path("M-6 -224 C-40 -220 -60 -196 -92 -204 C-60 -224 -40 -238 4 -238 Z", "#a8453a")
    return g(b, x, y, s)


def dust(seed, x, y, rx, ry, n=60, col=("#e8d4a8", "#d8c090", "#f0e2c0")):
    r = R(seed)
    return "".join(circ(x + r.gauss(0, rx * .45), y - abs(r.gauss(0, ry * .5)), r.uniform(ry * .18, ry * .55), r.choice(col), op(f"{r.uniform(.3, .75):.2f}")) for _ in range(n))


def petals(seed, n, x0, x1, y0, y1, col="#fbf6f0", rr=(3, 7)):
    r = R(seed)
    return "".join(circ(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(*rr), col, op(f"{r.uniform(.6, 1):.2f}")) for _ in range(n))


def young_birch(x, y, s=1.0, seed=1, cols=("#a8c878", "#bcd890", "#90b468")):
    r = R(seed)
    b = path("M-12 0 L-5 -380 L6 -380 L14 0 Z", "#e6e6e0") + "".join(line(-8, (a := -r.uniform(14, 340)), r.uniform(-1, 7), a - 2, "#3a3a38", 3) for _ in range(18))
    for _ in range(170):
        a, d = r.uniform(0, 6.283), math.sqrt(r.random())
        px, py = math.cos(a) * d * 120, -350 + math.sin(a) * d * 160
        b += ell(px, py, r.uniform(6, 11), r.uniform(4, 8), r.choice(cols), f'transform="rotate({r.uniform(-60, 60):.0f} {px:.0f} {py:.0f})" opacity=".85"')
    return g(b, x, y, s)


def stream(seed, d, col="#9ab4cc"):
    r = R(seed)
    return path(d, col)


def leaf(x, y, s, col, a):
    return g(path("M-20 0 Q0 -16 22 0 Q0 16 -20 0 Z", col) + line(-28, 0, 16, 0, "#6a4a24", 2.5), x, y, s, e=f'data-a="{a:.0f}"').replace(f'scale({s:.3f} {s:.3f})', f'rotate({a:.0f}) scale({s:.3f} {s:.3f})')


# ---------------------------------------------------------------- the twenty pictures
def birch_window():
    out = vgrad(0, 0, W, H, "#7a8cb8", "#d8a8bc", "#f6d4c0") + circ(1050, 520, 70, "#ffe6c0") + glow(1050, 520, 420, "#ffdcb0", .7)
    out += hill(640, "#c8cce0", 11, 20) + "".join(fir(x, 660, s, "#6a7894") for x, s in ((420, .9), (500, .7), (1180, 1.0))) + hill(740, "#e8ecf6", 12, 14)
    out += bare_birch(640, 830, 1.35, 13) + snowflakes(14, 90, 200, 1400, 0, 800)
    b = vgrad(0, 0, W, H, "#4a3448", "#3a2a38") + window(230, 60, 1140, 720, out, "#e8ddc8")
    b += "".join(path(f"M{x} {y} q{dx} {dy*.1} {dx*.6} {dy*.55} q{-dx*.2} {dy*.1} {-dx*.6} {dy*.45} Z", "#ffffff", e=op(.35)) for x, y, dx, dy in ((238, 68, 130, 120), (1362, 68, -150, 150), (238, 772, 120, -90), (1362, 772, -110, -130)))
    for a, d in ((150, 1), (1450, -1)):
        b += path(f"M{a-d*40} 0 L{a+d*150} 0 C{a+d*110} 360 {a+d*20} 470 {a+d*70} 900 L{a-d*200} 900 L{a-d*200} 0 Z", "#8a3a46")
        b += path(f"M{a+d*40} 0 C{a+d*30} 340 {a-d*30} 520 {a} 900", "none", "#6e2a38", 14, op(.7))
    return b + rect(0, 798, W, 102, "#5a3e2a") + ell(430, 808, 70, 12, "#2a1c14", op(.5)) + rect(400, 732, 62, 72, "#e8e0d0", 10) + path("M462 748 q34 4 0 36", "none", "#e8e0d0", 9)


def cat_boy():
    out = vgrad(0, 0, W, H, "#1a2444", "#4a5a80") + hill(400, "#aab4cc", 21, 20) + fir(1090, 440, 1.2, "#2a3450") + fir(1180, 450, .8, "#2a3450") + snowflakes(22, 260, 960, 1420, 90, 440, 2, 7)
    out += "".join(path(f"M960 {y} q180 -40 440 {d}", "none", "#e8eef8", 5, op(.35)) for y, d in ((170, 20), (240, -10), (330, 30)))
    b = vgrad(0, 0, W, 640, "#3a2a34", "#6a4a40") + floor(640, "#5a3a26") + window(980, 120, 380, 330, out, curtain="#7a3444")
    stove = rect(60, 130, 340, 620, "#d8d0c0", 20) + "".join(line(60, y, 400, y, "#b4aa96", 4) for y in range(190, 750, 70)) + rect(40, 110, 380, 40, "#c8bea8", 10)
    stove += rect(140, 470, 180, 160, "#2a1a14", 70) + path("M190 615 C160 560 205 545 200 505 C240 540 225 560 250 530 C290 580 265 615 190 615 Z", "#ff9a30") + path("M210 615 C195 580 230 570 228 548 C255 575 250 605 235 615 Z", "#ffe070")
    b += glow(230, 560, 560, "#ffae50", .6) + stove + carpet(800, 800, 560, 92)
    # the boy, lying asleep on a cushion
    b += ell(520, 745, 112, 54, "#d8c8a8") + path("M610 748 C700 700 840 718 930 760 C965 778 960 815 920 818 L600 810 C570 790 575 765 610 748 Z", "#3f5a7a")
    b += path("M900 780 C960 770 1000 790 1040 800", "none", "#4a3a3a", 40) + ell(1058, 802, 34, 22, "#7a2e2a") + g(head("boy", 0, 0, eyes="closed"), 560, 718, 2.0) + path("M640 758 C680 790 700 802 740 800", "none", "#34506e", 30) + circ(748, 800, 17, SKIN)
    b += cat(1180, 815, 1.25) + notes(1070, 610, .9)
    b += ell(330, 830, 34, 30, "#a8423a") + rect(380, 818, 52, 34, "#c79a4a", 6) + rect(446, 828, 30, 24, "#4a7a5a", 4)
    return b


def moon_plain():
    b = vgrad(0, 0, W, 520, "#0c1438", "#2c4078", "#6a80b0") + stars(31, 150, 430) + moon(1150, 190, 84)
    b += hill(500, "#8c9cc4", 32, 14) + "".join(fir(x, 512, s, "#33456c") for x, s in ((90, .45), (130, .6), (170, .4), (1500, .5), (1540, .35)))
    b += vgrad(0, 510, W, 390, "#aebbdc", "#e8eef8")
    r = R(33)
    for y in (560, 620, 700, 800):
        b += path(f"M-20 {y} C300 {y-24} 560 {y+18} 900 {y-6} C1200 {y-28} 1400 {y+10} 1620 {y-8}", "none", "#ffffff", 6, op(.55))
    b += "".join(circ(r.uniform(0, W), r.uniform(520, 880), r.uniform(1.5, 3.5), "#ffffff", op(f"{r.uniform(.5, 1):.2f}")) for _ in range(220))
    b += path("M-20 870 C240 760 420 700 570 632 M20 905 C280 790 450 720 596 640", "none", "#8494bc", 5, op(.7))
    sl = path("M-60 -6 C-20 6 40 6 66 -10 L74 -28", "none", "#1c1e30", 6) + poly([(-44, -40), (40, -40), (30, -12), (-36, -12)], "#1c1e30") + circ(-10, -56, 13, "#1c1e30") + rect(-22, -52, 24, 24, "#1c1e30", 6)
    sl += g(horse(0, 0, 1.0, 1, "#1c1e30", False), 168, 0, .36) + line(40, -34, 130, -44, "#1c1e30", 3)
    return b + ell(700, 620, 150, 12, "#8494bc", op(.6)) + g(sl, 660, 618, 1.15)


def asleep():
    out = vgrad(0, 0, W, H, "#8a9ac8", "#f0b8b0", "#ffe0b0") + circ(1240, 380, 52, "#fff0c8") + glow(1240, 380, 340, "#ffdc9a", .8) + hill(430, "#8a7a90", 41, 16) + poplar(1090, 470, .9, 42) + hill(470, "#5c6a54", 43, 10)
    b = vgrad(0, 0, W, H, "#6a5470", "#8a6a78") + window(1010, 90, 420, 340, out, "#e8ddc8", "#c87888")
    b += rect(60, 300, 90, 600, "#5a3a2a", 34) + rect(110, 540, 1400, 360, "#8a6a60", 30)
    b += ell(480, 530, 330, 130, "#f4f0e8") + ell(470, 500, 280, 90, "#fbf8f2")
    hair = "#5a351e"
    b += path("M430 440 C350 480 330 560 380 640 C420 690 520 690 560 650 L600 520 C560 430 490 420 430 440 Z", hair)
    face = ell(0, 0, 100, 122, "#e8b890") + path("M-108 -10 C-112 -130 40 -170 112 -60 C60 -90 10 -92 -30 -60 C-70 -30 -84 20 -92 66 C-106 44 -108 18 -108 -10 Z", hair)
    face += path("M-52 4 q22 18 46 2 M30 -2 q20 16 42 -2", "none", INK, 6) + "".join(line(x, y, x - 4, y + 12, INK, 3) for x, y in ((-44, 13), (-28, 17), (-12, 13), (40, 8), (56, 10), (68, 3)))
    face += path("M-56 -20 q24 -12 46 -2 M28 -24 q22 -10 42 2", "none", "#6a4226", 6) + path("M14 0 q12 36 -6 40", "none", "#c08a68", 6) + path("M-18 68 q24 14 48 -2", "none", "#b0504a", 8)
    face += ell(-52, 42, 26, 17, "#e8847a", op(.55)) + ell(58, 36, 24, 16, "#e8847a", op(.55)) + circ(-44, 44, 5, "#c87468") + circ(52, 39, 5, "#c87468")
    b += g(face, 548, 540, 1.0, e="")
    braid = ""
    for pts in (((480, 650), (500, 720), (600, 770), (720, 790)), ((650, 600), (740, 640), (760, 700), (860, 740))):
        for k in range(17):
            t = k / 16
            x = sum(c * p[0] for c, p in zip(((1-t)**3, 3*t*(1-t)**2, 3*t*t*(1-t), t**3), pts))
            y = sum(c * p[1] for c, p in zip(((1-t)**3, 3*t*(1-t)**2, 3*t*t*(1-t), t**3), pts))
            braid += ell(x, y, 27 - k * .8, 18 - k * .5, hair if k % 2 else "#6e4426", f'transform="rotate({35 if k % 2 else -35} {x:.0f} {y:.0f})"')
        braid += path(f"M{x:.0f} {y:.0f} l44 8 m-44 -8 l34 30", "none", "#c8506a", 11)
    blanket = path("M330 720 C520 640 640 690 800 660 C1080 610 1300 650 1520 700 L1520 900 L300 900 Z", "#c8788a") + path("M330 720 C520 640 640 690 800 660 C1080 610 1300 650 1520 700", "none", "#f4f0e8", 46)
    blanket += "".join(path(f"M{x} 740 q40 70 0 160", "none", "#b0647a", 9, op(.7)) for x in range(520, 1500, 160))
    b += path("M500 660 C540 640 620 650 660 700 L520 760 Z", "#f4f0e8") + blanket + braid
    b += path("M250 90 L1010 90 L560 620 L120 520 Z", "#ffe6b8", e=op(.0)) + path("M1010 100 L1430 430 L720 700 L420 470 Z", "#ffe6b8", e=op(.13))
    return b


def far_rider():
    b = vgrad(0, 0, W, 560, "#5a86c0", "#a8c8e0", "#f4e4bc") + clouds(51, 10, 40, 240, cols=("#ffffff", "#eef2f4")) + hill(520, "#8a9ab0", 52, 18) + hill(580, "#b0a860", 53, 14)
    b += windmill(220, 590, .8, "#5a5a60") + hill(640, "#c8a848", 54, 10) + stubble(55, 650, 900, 420, "#9a7a2c")
    b += path("M760 605 C800 660 700 720 520 900 L1180 900 C980 740 880 650 800 605 Z", "#d8c090")
    b += dust(56, 660, 720, 240, 160, 130) + dust(57, 450, 730, 260, 120, 60) + rider(930, 730, 1.25) + dust(58, 820, 740, 90, 50, 30)
    b += "".join(line(x, 900, x + dx, 900 - h, "#6a5a24", 5) + ell(x + dx, 900 - h, 8, 22, "#8a6a28") for x, dx, h in ((60, -14, 150), (100, 10, 190), (150, 24, 130), (1450, -20, 170), (1500, 6, 210), (1550, 20, 140)))
    return b


def sunrise_greeting():
    b = vgrad(0, 0, W, 660, "#7ab0dc", "#c8e0e8", "#ffe4a8") + glow(1180, 330, 520, "#ffe090", .95) + circ(1180, 330, 92, "#fff2b8")
    b += "".join(line(1180 + 130 * math.cos(a), 330 + 130 * math.sin(a), 1180 + 260 * math.cos(a), 330 + 260 * math.sin(a), "#fff0b0", 9, op(.55)) for a in [k * .5236 for k in range(12)])
    r = R(61)
    for x in range(640, 1700, 74):
        b += g(rect(-7, -60, 14, 60, "#4a3a28") + crown(0, -130, 58, 92, ("#6a9448", "#82ac58", "#557c3c"), x, 40), x, 640 + r.uniform(-20, 30), r.uniform(.9, 1.35))
    b += hill(640, "#7aa04c", 62, 12) + hill(730, "#8cb458", 63, 8)
    b += "".join(bird(x, y, s, "#3a3a40", u) for x, y, s, u in ((760, 190, .7, True), (880, 130, .5, False), (1420, 140, .65, True), (1500, 240, .45, False)))
    house_ = rect(0, 60, 560, 840, "#b8865a") + "".join(line(0, y, 560, y, "#8a6038", 7) for y in range(118, 900, 58)) + poly([(0, 70), (600, 70), (560, 20), (0, -40)], "#8a3e34")
    b += house_ + rect(150, 200, 270, 330, "#3a2a2c") + path("M150 200 L250 200 C230 320 190 380 150 420 Z", "#f4f0e4") + path("M420 200 L320 200 C340 320 380 380 420 420 Z", "#f4f0e4")
    b += rect(150, 200, 270, 330, "none", 0, 'stroke="#f4eedc" stroke-width="18"') + poly([(420, 196), (540, 172), (540, 510), (420, 534)], "#cfe4ee") + path("M420 196 L540 172 L540 510 L420 534 Z M480 184 L480 522 M420 310 L540 292", "none", "#f4eedc", 11) + rect(130, 540, 320, 26, "#f4eedc")
    b += rect(190, 500, 190, 42, "#8a4a30", 6) + petals(64, 60, 190, 380, 462, 505, "#d85a6a", (6, 13)) + petals(65, 30, 190, 380, 470, 510, "#5c8a44", (5, 10))
    b += meadow(66, 740, 895, 320, 1600, 1.3, 560)
    b += man(760, 880, 1.6, -1, "poet", "#3c4a66", "#4a4048", "#241e20", "out", None, None, True, False, shirt="#f4efe2")
    r = R(67)
    b += "".join(line(590, 615, (fx := 560 + r.uniform(-52, 46)), (fy := 510 + r.uniform(-36, 44)), "#4f7a38", 5) + circ(fx, fy, r.uniform(11, 17), r.choice(("#f4efdc", "#f0c848", "#c8647a", "#7a92d8"))) for _ in range(20))
    return b


def night_stream():
    b = vgrad(0, 0, W, 620, "#1c2458", "#56508c", "#b0708c", "#f0a888") + stars(71, 70, 260) + moon(1330, 150, 36)
    b += "".join(ell(x, y, rx, ry, "#c8607a", op(.75)) for x, y, rx, ry in ((760, 300, 230, 24), (900, 330, 170, 18), (1230, 270, 190, 20), (540, 380, 150, 15))) + ell(900, 352, 200, 9, "#f0b050", op(.9))
    b += hill(520, "#3c3a60", 72, 22) + hill(590, "#283048", 73, 14) + vgrad(0, 600, W, 300, "#2a3a34", "#182420")
    b += path("M880 598 C960 640 700 690 780 750 C880 810 640 850 520 900 L1230 900 C1250 820 1010 790 1000 740 C990 690 1130 640 930 598 Z", "#8c86b0")
    r = R(74)
    b += "".join(line((x := r.uniform(720, 1060)), (y := r.uniform(640, 890)), x + r.uniform(30, 90), y + r.uniform(-4, 4), r.choice(("#e8ecf8", "#f4c8b8", "#cfd8ee")), 4, op(f"{r.uniform(.4, .9):.2f}")) for _ in range(70))
    b += willow(1420, 800, 2.0, 75) + meadow(76, 700, 890, 90, 520, 1.3) + meadow(77, 700, 890, 90, 1600, 1.3, 1220)
    b += path("M-20 300 C140 330 300 310 520 250", "none", "#2a1c18", 26) + path("M200 316 C260 270 300 250 360 236 M380 292 C430 320 470 340 520 344", "none", "#2a1c18", 12)
    r = R(78)
    b += "".join(ell((x := r.uniform(20, 540)), (y := r.uniform(200, 380)), 26, 13, r.choice(("#3f5c44", "#54744c", "#2e4a38")), f'transform="rotate({r.uniform(-50, 50):.0f} {x:.0f} {y:.0f})"') for _ in range(64))
    b += nightingale(330, 252, 1.45) + notes(470, 176, .95)
    return b


def cranes_field():
    b = vgrad(0, 0, W, 560, "#3c4254", "#6c7488", "#c8b098") + clouds(81, 24, 30, 320, cols=("#4c5468", "#667084", "#8a8c94"))
    for x, y, s, u in ((1090, 150, 1.15, True), (940, 215, .95, False), (1240, 225, .95, False), (790, 285, .8, True), (1390, 305, .8, True), (650, 340, .65, False), (1500, 370, .6, False)):
        b += crane(x, y, s, "#22222c", u)
    b += hill(520, "#4a4a4c", 82, 30) + path("M-40 640 C200 440 420 430 720 640 Z", "#5a5246") + hill(620, "#6a5a40", 83, 12) + stubble(84, 640, 900, 340, "#3e3220")
    b += "".join(bird(x, y, s, "#1c1a20") for x, y, s in ((230, 410, .4), (280, 440, .34), (340, 418, .38), (392, 455, .3), (185, 452, .3), (322, 472, .28), (430, 425, .26)))
    b += birch(170, 790, 1.0, 85, GOLDEN)
    r = R(86)
    weed = "".join(path(f"M{(a := r.uniform(0, 6.28)) and 0 or 90*math.cos(a):.0f} {90*math.sin(a):.0f} Q{r.uniform(-70, 70):.0f} {r.uniform(-70, 70):.0f} {90*math.cos(a + r.uniform(2, 4)):.0f} {90*math.sin(a + r.uniform(2, 4)):.0f}", "none", r.choice(("#c8a868", "#a88c50", "#e0c488")), 3.5) for _ in range(75))
    b += ell(960, 835, 100, 14, "#1c160e", op(.5)) + g(weed, 960, 720, 1.0) + path("M1110 790 q-30 -40 -56 -18 M1230 830 q-50 -80 -120 -40", "none", "#d8c498", 4, op(.6))
    b += "".join(leaf(r.uniform(60, 1540), r.uniform(440, 870), r.uniform(.6, 1.1), r.choice(GOLDEN), r.uniform(0, 360)) for _ in range(46))
    return b + wattle(1240, 1600, 860, 90, 87)


def evening_river():
    b = vgrad(0, 0, W, 560, "#243868", "#5a6a9c", "#d88a6c", "#ffc870") + glow(820, 510, 420, "#ffd078", .9)
    for x, y, rx in ((560, 250, 210), (900, 190, 170), (1100, 300, 240), (690, 360, 180)):
        b += ell(x, y, rx, 24, "#4c4470", op(.85)) + path(f"M{x-rx*.9} {y+16} Q{x} {y+36} {x+rx*.9} {y+16}", "none", "#ffc45a", 7)
    b += glow(1400, 190, 260, "#a8f0d8", .75) + path("M1430 70 L1376 190 L1420 188 L1360 330", "none", "#d8fff0", 6, op(.75))
    b += hill(520, "#4a4668", 91, 24) + "".join(crown(x, 500 + k % 3 * 10, 62, 58, ("#1e3038", "#2a3e40", "#182830"), 92 + k, 36) for k, x in enumerate(range(1120, 1660, 66)))
    b += vgrad(0, 540, W, 360, "#40603c", "#1e3024")
    river = "M760 540 C900 550 1010 580 900 620 C780 660 480 640 520 710 C560 780 1140 760 1100 900 L330 900 C420 820 180 770 260 690 C340 620 700 640 780 600 C840 570 720 552 700 540 Z"
    b += path(river, "#e8a868") + path("M730 545 C830 556 930 578 860 610 C760 646 420 640 420 700 C420 740 640 760 760 800 C860 836 860 868 820 900 L520 900 C600 830 300 770 330 700 C370 630 690 640 760 600 C820 570 720 555 700 545 Z", "#8a86b0", e=op(.85))
    r = R(93)
    b += "".join(line((x := r.uniform(470, 900)), (y := r.uniform(660, 890)), x + r.uniform(30, 80), y, "#ffe0a0", 4, op(.55)) for _ in range(34))
    b += meadow(94, 720, 895, 120, 300, 1.3) + meadow(95, 760, 895, 130, 1600, 1.3, 1150) + willow(130, 720, 1.3, 96)
    return b


def spring_rain():
    b = vgrad(0, 0, W, 640, "#8ab0d0", "#c8dce4", "#f4ecc0") + ell(420, 130, 330, 80, "#8a98ac") + ell(700, 90, 260, 70, "#9aa8ba") + ell(1420, 120, 300, 90, "#8a98ac")
    b += glow(1100, 160, 460, "#fff0a8", .95) + circ(1100, 160, 58, "#fff8d0")
    b += "".join(poly([(1100, 160), (x, 700), (x + 90, 700)], "#fff4b8", op(.22)) for x in (620, 860, 1180, 1420))
    b += "".join(crown(x, 540 + (x % 5) * 6, 80, 100, ("#5c8c4c", "#74a45c", "#487440"), x, 46) for x in range(40, 1660, 110)) + hill(610, "#6c9a4a", 101, 10) + hill(690, "#c8b078", 102, 8)
    b += rain(103, 330, W, 800, "#fff6d0", 14, (.35, .85))
    b += young_birch(240, 760, 1.15, 104, ("#8ec060", "#a8d478", "#74a84c"))
    # the sparrow bathing in the sand
    sp = ell(0, -30, 62, 46, "#8a6440") + ell(14, -18, 38, 26, "#d8c4a0") + circ(52, -68, 32, "#8a6440") + path("M30 -92 Q54 -112 78 -88 Q56 -90 30 -92 Z", "#5a3a26") + circ(64, -74, 5, INK) + poly([(80, -72), (108, -64), (80, -56)], "#d89a40")
    sp += ell(62, -56, 16, 12, "#e8dcc0") + path("M-20 -46 C-70 -110 -104 -110 -118 -96 C-88 -84 -86 -64 -40 -20 Z", "#6a4a30") + path("M-56 -26 L-118 -36 L-108 -8 Z", "#5a3a26")
    sand = ell(860, 795, 210, 46, "#d8b878") + g(sp, 850, 790, 1.35) + ell(865, 800, 150, 22, "#d8b878")
    r = R(105)
    sand += "".join(circ(860 + r.uniform(-200, 200), 790 - r.uniform(0, 110) * r.random(), r.uniform(2.5, 6), "#c8a460") for _ in range(70))
    b += sand
    # window frame of the room we look from
    b += rect(0, 846, W, 54, "#6a4a32") + rect(0, 836, W, 16, "#8a6444") + rect(0, 0, 70, 900, "#6a4a32") + rect(1530, 0, 70, 900, "#6a4a32") + rect(0, 0, W, 46, "#6a4a32")
    b += path("M70 46 L300 46 C270 260 170 360 70 420 Z", "#f4f0e4", e=op(.9)) + path("M1530 46 L1300 46 C1330 260 1430 360 1530 420 Z", "#f4f0e4", e=op(.9))
    b += "".join(ell(x, y, 9, 13, "#e8f4fc", op(.85)) + line(x, y - 40, x, y - 12, "#e8f4fc", 3, op(.6)) for x, y in ((520, 220), (1340, 520)))
    return b


def may_night():
    b = vgrad(0, 0, W, 640, "#0a1234", "#1e3468", "#4a6e98", "#9abcb4") + stars(111, 260, 520) + moon(1360, 130, 34)
    b += "".join(glow(x, y, 34, "#f8f0c0", .9) + circ(x, y, 4.5, "#fffbe0") for x, y in ((260, 110), (540, 200), (800, 90), (1010, 230), (1180, 70), (420, 330), (900, 380)))
    b += hill(580, "#24445c", 112, 26) + hill(650, "#1e3a40", 113, 14) + hill(740, "#1c3428", 114, 10)
    b += young_birch(240, 830, 1.45, 115) + young_birch(430, 760, 1.0, 116) + young_birch(1290, 800, 1.25, 117) + young_birch(1470, 860, 1.55, 118) + young_birch(1090, 720, .75, 119)
    b += meadow(120, 760, 895, 210) + fireflies(121, 480, 1160, 660, 850, 26)
    b += path("M300 420 C420 440 520 420 640 380", "none", "#d8d8d0", 11) + nightingale(570, 364, .95, "#8a6a4a") + notes(660, 300, .85)
    return b


def rye_field():
    b = vgrad(0, 0, W, 520, "#27386c", "#7a6c9c", "#e89470", "#ffcc70") + stars(131, 40, 150) + glow(260, 470, 420, "#ffc060", .95) + circ(260, 480, 74, "#ff9a48")
    b += path("M1340 100 A74 74 0 1 0 1390 224 A60 60 0 1 1 1340 100 Z", "#f8f0c8") + glow(1340, 170, 200, "#f0e8c0", .4)
    b += hill(510, "#8a5a60", 132, 12) + vgrad(0, 500, W, 400, "#e0a840", "#b07820")
    r = R(133)
    for y in range(540, 860, 62):
        b += path(f"M-20 {y} C280 {y-44} 520 {y+30} 860 {y-18} C1160 {y-56} 1380 {y+24} 1620 {y-20}", "none", "#ffd870", 16, op(.55))
    for k in range(1100):
        y = 510 + 390 * r.random() ** .9
        x = r.uniform(-20, 1620)
        s = .25 + (y - 500) / 400
        lean = 26 * s + 10 * math.sin(x / 140)
        b += line(x, y + 26 * s, x + lean * .6, y - 34 * s, "#a87820", 2.6 * s) + ell(x + lean, y - 46 * s, 5 * s, 17 * s, r.choice(("#f4cc60", "#e8b848", "#ffdc80")), f'transform="rotate(28 {x + lean:.0f} {y - 46 * s:.0f})"')
    b += path("M700 505 C760 600 640 700 720 900 L860 900 C760 720 830 590 730 505 Z", "#8a5c24", e=op(.6))
    return b


def piano_night():
    out = vgrad(0, 0, W, H, "#10183c", "#3c5488") + stars(141, 40, 300) + moon(1250, 180, 56) + hill(560, "#1c3440", 142, 24) + lilac(1090, 700, .9, 143) + lilac(1400, 700, 1.0, 144) + hill(690, "#24382c", 145, 8)
    b = vgrad(0, 0, W, 660, "#221c34", "#3a2e48") + floor(660, "#38241e")
    b += window(1030, 80, 390, 580, out, "#c8bca0", "#5a2c48")
    b += path("M1030 662 L1420 662 L1060 900 L420 900 Z", "#b8c8f0", e=op(.3)) + path("M1225 662 L1100 900 M1030 700 L1340 700", "none", "#38241e", 12, op(.5))
    # grand piano, lid raised
    black = "#141018"
    p = path("M230 560 L860 560 C900 560 900 600 870 610 C760 640 700 640 660 690 L230 690 Z", black) + rect(230, 690, 30, 180, black) + rect(800, 610, 30, 250, black) + rect(560, 690, 26, 170, black)
    p += path("M240 556 L800 300 C880 300 905 420 862 556 Z", "#221a26") + line(720, 340, 760, 556, "#8a6a2e", 8) + path("M300 540 L780 325", "none", "#8a86a0", 4, op(.5))
    p += "".join(line(330 + k * 34, 548, 820, 340 + k * 16, "#c79a4a", 2, op(.45)) for k in range(14))
    p += rect(160, 610, 90, 34, "#f4efe2") + "".join(rect(166 + k * 14, 610, 7, 20, black) for k in range(6)) + rect(150, 644, 110, 18, black) + rect(236, 500, 16, 56, "#221a26") + rect(214, 486, 56, 70, "#f4efe2", 4, 'transform="rotate(-8 242 521)"')
    b += glow(330, 470, 380, "#ffc878", .45) + p
    b += rect(300, 540, 10, 24, "#c79a4a") + rect(302, 494, 7, 48, "#f4efe2") + ell(306, 484, 7, 13, "#ffd060")
    b += woman(1010, 870, 1.75, -1, "#cfc8e0", None, None, "#4a2c1c", "down") + notes(920, 330, 1.1, "#e8d8a0")
    b += seated(130, 850, 1.45, 1, "poet", "#3c4a66", "#2d2b30", "down", "closed", None, "#1d1a1c") + rect(70, 690, 26, 160, "#4a2c22", 8) + rect(70, 728, 120, 20, "#4a2c22", 6)
    return b


def spring_day():
    b = vgrad(0, 0, W, 560, "#2c6cc0", "#70a8e0", "#d8ecf4") + circ(1360, 140, 62, "#fff6c0") + glow(1360, 140, 360, "#fff2b0", .8) + clouds(151, 8, 60, 280, cols=("#ffffff", "#eef4fa"))
    for x0, y0, n, s in ((420, 120, 7, .6), (880, 210, 5, .5)):
        b += "".join(bird(x0 + d * 58 * k, y0 + 34 * k, s, "#2c3040", (k + d) % 2 == 0) for k in range(n) for d in ((1,) if k == 0 else (-1, 1)))
    b += hill(500, "#7a9ac0", 152, 30) + hill(560, "#7fb070", 153, 26) + hill(640, "#8cc05c", 154, 14)
    b += water(690, 210, "#5c9cd0", 155, 70, "#ffffff")
    b += path("M-20 690 C200 700 360 740 520 900 L-20 900 Z", "#74ac48") + path("M1620 690 C1400 700 1240 760 1120 900 L1620 900 Z", "#74ac48")
    b += young_birch(1280, 760, 1.2, 156, ("#b4dc70", "#cce890", "#98c858")) + young_birch(1440, 800, 1.4, 157, ("#b4dc70", "#cce890", "#98c858")) + willow(220, 750, 1.8, 158)
    b += meadow(159, 760, 895, 150, 430, 1.4) + meadow(160, 780, 895, 120, 1600, 1.4, 1220)
    r = R(161)
    for x, y in ((330, 735), (470, 800), (540, 660), (1130, 690), (1200, 790), (420, 620)):
        bee = ell(x - 7, y - 10, 11, 7, "#eef6fc", op(.9)) + ell(x + 9, y - 11, 11, 7, "#eef6fc", op(.9)) + ell(x, y, 17, 12, "#f0b830") + line(x - 4, y - 11, x - 4, y + 11, INK, 5) + line(x + 6, y - 10, x + 6, y + 10, INK, 5) + circ(x + 17, y, 7, INK)
        b += f'<g transform="translate({x} {y}) scale(.62) translate({-x} {-y})">{bee}</g>'
    b += petals(162, 70, 0, 1600, 60, 700, "#ffffff", (3, 6))
    return b


def winter_oak():
    b = vgrad(0, 0, W, 660, "#424c60", "#7a8498", "#c4ccd8") + glow(1420, 380, 340, "#ffe8b8", .75) + clouds(171, 22, 20, 300, cols=("#4c5668", "#6a7488", "#98a2b4"))
    b += hill(600, "#aab4c8", 172, 24) + hill(690, "#d4dcea", 173, 14)
    r = R(174)
    def limb(x, y, a, ln, w, depth):
        ex, ey = x + ln * math.cos(a), y + ln * math.sin(a)
        s = path(f"M{x:.0f} {y:.0f} Q{(x+ex)/2 + r.uniform(-20, 20):.0f} {(y+ey)/2 + r.uniform(-20, 20):.0f} {ex:.0f} {ey:.0f}", "none", "#2c2420", w)
        if depth > 0:
            for da in (-.6, .1, .65):
                s += limb(ex, ey, a + da + r.uniform(-.2, .2), ln * r.uniform(.6, .78), w * .55, depth - 1)
        return s
    oak = path("M430 800 C500 760 500 640 488 470 L590 470 C580 640 590 760 670 800 Z", "#2c2420")
    oak += "".join(limb(540, y, a, ln, w, 3) for y, a, ln, w in ((490, -2.5, 180, 40), (480, -1.65, 190, 44), (490, -.75, 180, 40), (560, -2.95, 140, 24), (570, -.25, 140, 24)))
    oak += path("M510 520 C530 600 505 660 525 750", "none", "#d8d0c0", 7, op(.55)) + "".join(leaf(540 + r.uniform(-280, 320), r.uniform(150, 470), r.uniform(.6, .9), "#8a5a2a", r.uniform(0, 360)) for _ in range(16))
    b += oak + bare_birch(1090, 810, .95, 175, "#e8e6de", "#dce2ec")
    b += vgrad(0, 790, W, 110, "#dce4f0", "#f4f8fc") + "".join(path(f"M-40 {y} C300 {y-70} 700 {y+20} 1000 {y-60} C1250 {y-110} 1450 {y-60} 1640 {y-120}", "none", "#ffffff", 9, op(.5)) for y in (250, 420, 560, 700, 830)) + snowflakes(176, 420)
    return b


def night_flowers():
    b = vgrad(0, 0, W, 620, "#161e4c", "#3c3c78", "#9c5c88", "#f09868") + stars(181, 70, 250) + glow(1090, 560, 420, "#ffb070", .85)
    b += "".join(crown(x, 540 - (x % 7) * 9, 100, 110, ("#141c34", "#1c2640", "#10162a"), x, 46) + rect(x - 8, 560, 16, 70, "#10162a") for x in range(580, 1680, 92))
    b += vgrad(0, 600, W, 300, "#1c3034", "#0c181c")
    r = R(182)
    def flower(x, y, s):
        out = path(f"M{x} {y + 200*s:.0f} q{r.uniform(-30, 30):.0f} {-100*s:.0f} 0 {-200*s:.0f}", "none", "#3c6448", 9 * s)
        out += "".join(ell(x + d * 36 * s, y + h * s, 40 * s, 13 * s, "#34583e", f'transform="rotate({d * -28} {x + d * 36 * s:.0f} {y + h * s:.0f})"') for d, h in ((-1, 120), (1, 80)))
        out += glow(x, y, 110 * s, "#e8e0ff", .55)
        out += "".join(f'<g transform="translate({x} {y}) scale({s:.2f}) rotate({k * 72 + r.uniform(-8, 8):.0f})">' + path("M0 0 C-34 -18 -30 -66 0 -74 C30 -66 34 -18 0 0 Z", "#f4f0ff") + line(0, -8, 0, -52, "#c8b8e8", 4) + "</g>" for k in range(5))
        return out + circ(x, y, 13 * s, "#f8d860")
    for x, y, s in ((150, 660, 1.0), (330, 750, 1.35), (520, 690, .85), (660, 800, 1.1), (90, 800, 1.0), (1330, 730, 1.15), (1490, 650, .8), (870, 760, .7), (1150, 820, .9), (470, 830, .9)):
        b += flower(x, y, s)
    b += "".join(ell(r.uniform(0, W), r.uniform(590, 640), r.uniform(120, 260), r.uniform(10, 22), "#b8a8d0", op(.22)) for _ in range(12))
    return b + meadow(183, 830, 895, 130) + fireflies(184, 700, 1300, 620, 760, 14)


def autumn_rose():
    b = vgrad(0, 0, W, 560, "#5c6478", "#949cac", "#d8c4b0") + clouds(191, 18, 30, 260, cols=("#747c8e", "#8e96a4", "#c4bcb8"))
    b += "".join(poplar(x, 600, s, k, ("#8a6428", "#a47c30", "#70501e")) for k, (x, s) in enumerate(((90, 1.1), (210, .8), (1400, .9), (1520, 1.2))))
    r = R(192)
    for x in (380, 640, 980, 1220):
        b += path(f"M{x} 600 L{x} 420 M{x} 500 L{x-70} 420 M{x} 480 L{x+80} 390 M{x} 440 L{x-30} 370", "none", "#4a3c34", 8)
    b += hill(590, "#7a6a4a", 193, 10) + wattle(0, 1600, 660, 80, 194) + vgrad(0, 660, W, 240, "#5c4c34", "#342a1e")
    def dead(x, y, s):
        out = path("M0 0 Q14 -90 44 -130 Q60 -148 66 -118", "none", "#3a3020", 8) + circ(68, -108, 28, "#3a2624") + "".join(ell(68 + 24 * math.cos(k), -108 + 24 * math.sin(k), 11, 17, "#4a2c28", f'transform="rotate({k * 57:.0f} {68 + 24 * math.cos(k):.0f} {-108 + 24 * math.sin(k):.0f})"') for k in (0, .9, 1.7, 2.6))
        out += path("M8 -50 C-30 -70 -54 -40 -64 -8 C-40 -20 -14 -30 8 -50 Z", "#4a4024")
        return g(out, x, y, s, r.choice((1, -1)))
    for x, y, s in ((180, 780, 1.3), (300, 850, 1.6), (460, 770, 1.1), (560, 860, 1.4), (1060, 790, 1.2), (1180, 870, 1.5), (1340, 780, 1.3), (1470, 860, 1.4)):
        b += dead(x, y, s)
    stem = path("M800 880 C790 700 820 560 800 420", "none", "#3c6434", 17)
    for x, y, a in ((730, 640, -30), (880, 560, 32), (722, 520, -40), (878, 720, 24)):
        stem += path(f"M800 {y + 30} Q{(800 + x) / 2} {y + 10} {x} {y}", "none", "#3c6434", 9) + ell(x, y, 62, 28, "#4c7c3c", f'transform="rotate({a} {x} {y})"') + line(x - 36, y, x + 36, y, "#2c5028", 3, f'transform="rotate({a} {x} {y})"')
    stem += "".join(poly([(800, y), (800 + d * 22, y - 12), (800, y - 18)], "#3c6434") for y, d in ((800, 1), (690, -1), (470, 1)))
    head_ = glow(800, 340, 280, "#ffc8c0", .6)
    for n, rx, ry, col, off in ((7, 66, 56, "#c8406a", 92), (6, 56, 46, "#dc5a7c", 58), (5, 44, 36, "#e87890", 30)):
        for k in range(n):
            a = k * 6.283 / n + n
            head_ += ell(800 + off * math.cos(a), 340 + off * .78 * math.sin(a), rx, ry, col, 'stroke="#8c2448" stroke-width="3"')
    head_ += circ(800, 340, 36, "#d0486c") + path("M780 340 q20 -30 40 -4 q-12 28 -32 12 q4 -22 24 -12", "none", "#8c2448", 7)
    b += stem + head_
    b += "".join(leaf(r.uniform(40, 1560), r.uniform(680, 890), r.uniform(.7, 1.2), r.choice(GOLDEN), r.uniform(0, 360)) for _ in range(50))
    return b + petals(195, 90, 0, 1600, 660, 900, "#e8eef4", (1.5, 3.5))


def living_boat():
    b = vgrad(0, 0, W, 470, "#4c8cc8", "#a8d0e4", "#ffe4b8") + glow(1240, 330, 380, "#ffe8a0", .9) + circ(1240, 330, 50, "#fff6cc") + clouds(201, 8, 40, 220, cols=("#ffffff", "#fbe8e0"))
    b += hill(430, "#8aa8c0", 202, 26)
    r = R(203)
    for x in range(760, 1700, 80):
        b += rect(x - 4, 430, 8, 40, "#5a4a34") + crown(x, 410 + r.uniform(-14, 14), 54, 46, ("#f4c0cc", "#fbe0e4", "#8cb868", "#e8a0b4"), x, 40)
    b += path("M660 462 C900 448 1200 468 1620 446 L1620 490 L660 490 Z", "#80b060") + water(470, 430, "#4a8cc0", 204, 110, "#f4fbff")
    b += "".join(line((x := 1240 + r.uniform(-70, 70)), (y := r.uniform(490, 660)), x + r.uniform(30, 90), y, "#ffe8a0", 4, op(.7)) for _ in range(34))
    b += path("M-20 640 C200 650 420 720 640 900 L-20 900 Z", "#d8c08c") + "".join(path(f"M0 {y} q60 -14 120 0 t120 8 t100 14", "none", "#bca06c", 5, op(.7)) for y in (720, 770, 825, 872))
    b += path("M-20 630 C200 640 430 712 660 900", "none", "#ffffff", 9, op(.8)) + path("M150 760 C300 750 400 780 470 790", "none", "#a88c5c", 26, op(.7))
    boat = path("M-240 -60 C-160 -40 140 -40 270 -112 C230 -20 170 20 90 24 L-170 24 C-214 14 -232 -20 -240 -60 Z", "#7a4a28") + path("M-240 -60 C-160 -40 140 -40 270 -112", "none", "#d8a860", 13) + path("M-214 -20 C-80 0 110 -4 230 -52", "none", "#5a341c", 7)
    b += ell(700, 790, 260, 20, "#2c5c88", op(.55)) + g(boat, 680, 762, 1.15)
    b += man(330, 800, 1.45, 1, "poet", "#8a3e34", "#3c3a48", "#241e20", "out", None, None, False, True, shirt="#f4efe2")
    b += "".join(path(f"M{x} {y} q34 -16 68 0", "none", "#ffffff", 6, op(.85)) for x, y in ((990, 750), (1030, 782), (930, 822), (420, 700)))
    b += petals(205, 60, 500, 1600, 100, 640, "#fbd8e0", (4, 8)) + "".join(bird(x, y, s, "#ffffff", u) for x, y, s, u in ((700, 220, .8, True), (850, 160, .55, False)))
    return b


def mama_window():
    out = vgrad(0, 0, W, H, "#7cb0e0", "#cfe6f6", "#f6f4f4") + circ(1190, 190, 40, "#fff8d8") + glow(1190, 190, 220, "#fff4c8", .7)
    out += hill(470, "#dce8f4", 211, 16) + hut(1110, 520, .55, False, "#8a6440", "#e8eef8") + fir(1270, 540, 1.3, "#5a8a8a") + hill(560, "#f4f8fc", 212, 8)
    r = R(213)
    for x, y, rx in ((590, 600, 120), (810, 650, 90), (1180, 640, 130)):
        out += "".join(path(f"M{x} {y+40} q{(d := r.uniform(-rx, rx))*.3:.0f} -60 {d:.0f} {-r.uniform(60, 140):.0f}", "none", "#8a8a98", 4) for _ in range(14))
        out += "".join(circ(x + r.gauss(0, rx * .45), y - 40 + r.gauss(0, 36), r.uniform(9, 24), r.choice(("#ffffff", "#e8f2fc", "#d4e6f8"))) for _ in range(60))
    out += bare_birch(1330, 660, .8, 214) + snowflakes(215, 40, 500, 1360, 80, 600, 1.5, 3.5)
    out += poly([(880, 642), (960, 642), (975, 660), (870, 660)], "#a8503a") + path("M862 672 C900 680 970 680 992 664", "none", "#6a3a28", 7) + line(960, 650, 1010, 610, "#8a6a4a", 3)
    b = vgrad(0, 0, W, H, "#d8a878", "#b87c5c") + "".join(line(x, 0, x, 900, "#c8906c", 16, op(.45)) for x in range(40, 1600, 130)) + window(500, 70, 880, 620, out, "#f4eedc", "#c85a50")
    b += rect(460, 696, 960, 40, "#f4eedc") + cat(1260, 700, .95, "#d8905c")
    b += woman(250, 900, 2.35, 1, "#4a6a5a", "#ece6d8", None, "#6a4226", "down")
    # the child, seen from behind and in profile, pointing at the yard
    child = path("M-56 0 C-52 -110 -34 -150 0 -154 C34 -150 52 -110 56 0 Z", "#c8453c") + g(head("boy", 0, 0), 4, -192, 1.75)
    child += path("M20 -126 L84 -150 L136 -204", "none", "#a8352e", 26) + circ(142, -210, 14, SKIN)
    b += g(child, 640, 880, 1.6)
    return b


def fir_path():
    b = vgrad(0, 0, W, H, "#4a5668", "#8c94a0", "#c8b89c") + clouds(221, 18, 20, 260, cols=("#5c6678", "#7a8494", "#a8a8ac"))
    r = R(222)
    b += "".join(fir(x, 620 + r.uniform(-20, 20), r.uniform(1.6, 2.8), r.choice(("#3c5450", "#48605a", "#34484a"))) for x in range(0, 1700, 76))
    b += vgrad(0, 600, W, 300, "#5c5034", "#30281c") + path("M880 600 C840 660 760 740 540 900 L1180 900 C1010 760 930 660 920 600 Z", "#b89868")
    b += birch(1310, 760, 1.25, 223, GOLDEN) + birch(1470, 840, 1.5, 224, GOLDEN)
    b += man(900, 790, 1.15, 1, "poet", "#4a3a2c", "#2d2b30", "#1d1a1c", "down", "hat", None, True, True)
    # the fir's sleeve across the path
    def sleeve(x0, y0, x1, y1, sag, n, seed):
        rr = R(seed)
        out = path(f"M{x0} {y0} Q{(x0+x1)/2} {(y0+y1)/2 + sag} {x1} {y1}", "none", "#2c2018", 30)
        for k in range(n):
            t = k / n
            x = (1-t)**2 * x0 + 2*t*(1-t) * (x0+x1)/2 + t*t * x1
            y = (1-t)**2 * y0 + 2*t*(1-t) * ((y0+y1)/2 + sag) + t*t * y1
            ln = 190 * (1 - t * .65)
            for d in (-1, 1):
                ex, ey = x + d * ln * .35 + ln * .25, y + ln * (.75 if d > 0 else -.3)
                out += line(x, y, ex, ey, "#1c3a2c", 9)
                out += "".join(line(x + (ex - x) * q, y + (ey - y) * q, x + (ex - x) * q + rr.uniform(8, 30), y + (ey - y) * q + rr.uniform(14, 44), rr.choice(("#1c4030", "#2c5840", "#24483a")), 6) for q in (.1, .25, .4, .55, .7, .85, 1.0))
        return out
    b += rect(-20, 0, 90, 900, "#2c2018") + sleeve(40, 120, 900, 400, -60, 17, 225) + sleeve(30, 620, 380, 760, -30, 8, 226)
    b += "".join(path(f"M{x} {y} q160 -90 330 -20 q90 34 170 -30", "none", "#e8ecf0", 6, op(.4)) for x, y in ((600, 210), (1000, 520), (240, 560)))
    b += "".join(leaf(r.uniform(300, 1580), r.uniform(150, 890), r.uniform(.7, 1.5), r.choice(("#d8a030", "#b86a28", "#c8842c", "#9a4a24")), r.uniform(0, 360)) for _ in range(90))
    return b


PICTURES = {"01_birch": birch_window, "02_cat": cat_boy, "03_plain": moon_plain, "04_sleep": asleep, "05_rider": far_rider, "06_sunrise": sunrise_greeting,
            "07_stream": night_stream, "08_cranes": cranes_field, "09_evening": evening_river, "10_rain": spring_rain, "11_maynight": may_night,
            "12_rye": rye_field, "13_piano": piano_night, "14_spring": spring_day, "15_oak": winter_oak, "16_nightflowers": night_flowers,
            "17_rose": autumn_rose, "18_boat": living_boat, "19_mama": mama_window, "20_fir": fir_path}


def cover(title, author, sub, size):
    """3000x3000: a May night, young birches, a nightingale on a branch and a golden moon over a silver stream."""
    b = vgrad(0, 0, 3000, 3000, "#121a40", "#2c4078", "#8c6c98", "#e8a488") + stars(231, 220, 1300, 3000) + moon(2250, 1430, 165)
    b += hill(2000, "#3c3c64", 232, 40, 3000, 3000) + hill(2200, "#2a3850", 233, 30, 3000, 3000) + hill(2420, "#22301f", 234, 16, 3000, 3000)
    b += path("M1660 2420 C1780 2520 1320 2600 1420 2720 C1540 2840 1180 2920 1040 3000 L2160 3000 C2180 2860 1760 2820 1740 2710 C1720 2600 1980 2520 1730 2420 Z", "#8c86b0")
    r = R(235)
    b += "".join(line((x := r.uniform(1360, 1900)), (y := r.uniform(2520, 2980)), x + r.uniform(50, 160), y, r.choice(("#e8ecf8", "#f4c8b8")), 8, op(f"{r.uniform(.4, .9):.2f}")) for _ in range(60))
    b += young_birch(330, 2860, 3.3, 236, ("#8cac68", "#a4c480", "#749458")) + young_birch(2720, 2850, 3.1, 237, ("#8cac68", "#a4c480", "#749458")) + young_birch(640, 2560, 1.7, 238) + young_birch(2420, 2540, 1.6, 239)
    b += path("M520 2030 C820 2110 1120 2060 1500 1900", "none", "#e8e6de", 40) + path("M880 2070 C960 1990 1040 1970 1100 1960", "none", "#e8e6de", 18)
    b += nightingale(1290, 1850, 3.4) + notes(1640, 1650, 2.6) + meadow(240, 2700, 2990, 380, 1100, 2.6) + meadow(241, 2700, 2990, 380, 3000, 2.6, 2100)
    txt = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    txt += f'<text x="1500" y="310" font-size="110" letter-spacing="30" fill="#e3c27a">{author}</text>'
    txt += f'<text x="1500" y="730" font-size="{size}" font-weight="700" fill="{CREAM}">{title}</text>'
    txt += rect(1270, 850, 460, 7, GOLD) + rect(1370, 882, 260, 3, GOLD) + f'<text x="1500" y="1030" font-size="90" letter-spacing="18" fill="{CREAM}" opacity=".85">{sub}</text></g>'
    return svg(b + txt, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    for fn, a in (("cover", ("Selected Poems", "AFANASY FET", "LYRICS · 1842–1891", 300)), ("cover_ru", ("Избранные стихи", "АФАНАСИЙ ФЕТ", "ЛИРИКА · 1842–1891", 290))):
        _ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")

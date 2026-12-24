#!/usr/bin/env python3
"""The illustrations of The White Guard: art/*.svg (1600x900) and the two covers (3000x3000). Winter night blues, warm lamp light,
small silhouettes; no gore. Run in this folder, then render.py."""
import math
from art_base import *

NIGHT, DEEP, SNOW, SHADE = "#0e1530", "#1b2647", "#e8ecf2", "#aab6cc"
WARM, TILE, BLUE = "#ffc869", "#e9e2d0", "#2f5080"


def sky(h=900, c=(NIGHT, DEEP, "#3b4a6e")): return vgrad(0, 0, W, h, *c)


def stars(seed, n, y1, k=1.0, w=W):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, y1), r.uniform(.8, 2.4) * k, "#fdf3d0", op(f"{r.uniform(.3, .95):.2f}")) for _ in range(n))


def snow(seed, n=260, w=W, h=H, k=1.0):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, h), r.uniform(1.2, 4) * k, "#f4f7ff", op(f"{r.uniform(.25, .8):.2f}")) for _ in range(n))


def star5(x, y, r, f, e=""):
    pts = [(x + (r if k % 2 == 0 else r * .42) * math.sin(k * math.pi / 5), y - (r if k % 2 == 0 else r * .42) * math.cos(k * math.pi / 5)) for k in range(10)]
    return path("M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts) + " Z", f, e=e)


def cross(x, y, s=1.0, lit=True):
    """Saint Vladimir with the lit cross; (x, y) is the foot of the pedestal."""
    out = glow(x + 34 * s, y - 330 * s, 190 * s, "#fff1c4", .7) if lit else ""
    b = poly([(-52, 0), (-34, -90), (34, -90), (52, 0)], "#141a2e") + rect(-26, -126, 52, 38, "#161d33")
    b += path("M-18 -126 C-22 -180 -14 -214 0 -226 C16 -214 22 -178 20 -126 Z", "#10162a") + circ(0, -238, 15, "#10162a")
    b += line(32, -150, 34, -400, "#fff3cf" if lit else "#10162a", 9) + line(2, -344, 66, -344, "#fff3cf" if lit else "#10162a", 9)
    return out + g(b, x, y, s)


def block(x, y, w, h, col, seed, lit=.18, roof=True):
    r = R(seed)
    b = rect(x, y - h, w, h, col)
    if roof:
        b += poly([(x - 6, y - h), (x + 14, y - h - 24), (x + w - 14, y - h - 24), (x + w + 6, y - h)], SHADE)
    for yy in range(int(y - h + 16), int(y - 24), 36):
        for xx in range(int(x + 12), int(x + w - 16), 30):
            b += rect(xx, yy, 11, 17, WARM if r.random() < lit else "#0d1226")
    return b


def dome(x, y, s=1.0, col="#c79a4a", wall="#c9cfdc"):
    b = rect(-28, -70, 56, 70, wall) + "".join(rect(a, -56, 8, 34, "#2b3250", 4) for a in (-18, -4, 10))
    b += path("M-34 -70 C-54 -108 -20 -126 0 -152 C20 -126 54 -108 34 -70 Z", col) + line(0, -150, 0, -184, col, 5) + line(-11, -173, 11, -173, col, 5)
    return g(b, x, y, s)


def fig(x, y, s=1.0, col="#12131a", hat="cap", rifle=False, flip=1, coat=True):
    """A small figure in a greatcoat, feet at (x, y)."""
    b = line(-9, -40, -13, 0, col, 13) + line(9, -40, 13, 0, col, 13)
    b += path("M-18 -118 C-8 -128 8 -128 18 -118 L30 -34 L-30 -34 Z" if coat else "M-18 -118 C-8 -128 8 -128 18 -118 L18 -40 L-18 -40 Z", col)
    b += circ(0, -138, 14, col)
    if hat == "papakha":
        b += rect(-17, -168, 34, 24, col, 9)
    elif hat == "cap":
        b += path("M-16 -144 C-14 -164 14 -164 16 -146 L28 -142 L-16 -142 Z", col)
    elif hat == "hood":
        b += path("M-19 -128 C-22 -156 -4 -166 0 -190 C6 -166 22 -156 19 -128 Z", col)
    if rifle:
        b += line(26, -30, -14, -180, col, 6) + line(-14, -180, -19, -202, "#8d97ab", 3)
    return g(b, x, y, s, flip)


def rider(x, y, s=1.0, col="#141620", flip=1):
    b = horse(0, 0, 1.0, 1, col, droop=False)
    b += path("M-30 -180 C-20 -240 24 -244 30 -186 Z", col) + circ(2, -250, 16, col) + rect(-17, -284, 38, 26, col, 9) + line(6, -190, 26, -130, col, 15)
    b += line(-28, -140, 4, -330, col, 6)
    return g(b, x, y, s, flip)


def lit_window(x, y, w, h, c=WARM):
    return rect(x, y, w, h, c, 3) + line(x + w / 2, y, x + w / 2, y + h, "#4a3420", 5) + line(x, y + h * .38, x + w, y + h * .38, "#4a3420", 5)


def home(x, y, s=1.0, lit=True):
    """The house on the slope: two storeys, a deep white cap of snow, lit upper windows."""
    b = rect(-200, -210, 400, 210, "#3a3348") + rect(230, -100, 90, 100, "#2c2840")
    b += path("M-232 -204 C-190 -262 -120 -300 -40 -306 C60 -312 170 -270 232 -204 C150 -222 80 -196 0 -212 C-90 -226 -150 -198 -232 -204 Z", SNOW)
    b += rect(90, -320, 30, 60, "#2c2840") + ell(105, -322, 24, 9, SNOW)
    for k, xx in enumerate((-160, -60, 40, 120)):
        b += lit_window(xx, -176, 46, 62, WARM if lit and k < 3 else "#161a2c")
        b += lit_window(xx, -82, 46, 52, "#c8873e" if lit and k == 3 else "#161a2c")
    b += path("M232 -100 C260 -128 300 -128 334 -100 Z", SNOW)
    return (glow(x - 60 * s, y - 145 * s, 330 * s, "#ffb858", .38) if lit else "") + g(b, x, y, s)


# ------------------------------------------------------------------ the pictures
def stove():
    b = vgrad(0, 0, W, 900, "#2a2230", "#4a3228")
    b += window(120, 140, 300, 420, rect(120, 140, 300, 420, NIGHT) + snow(3, 90, 420, 560) , "#d9cdb2", "#8a5a3a")
    # the tiled stove
    b += rect(980, 60, 440, 760, TILE, 6) + rect(955, 40, 490, 46, "#cfc6b0", 8) + rect(955, 790, 490, 40, "#cfc6b0", 8)
    for k in range(4):
        b += line(980 + 110 * k, 86, 980 + 110 * k, 790, "#bdb39c", 4)
    for k in range(7):
        b += line(980, 100 + 100 * k, 1420, 100 + 100 * k, "#bdb39c", 4)
    r = R(8)
    for i in range(4):
        for j in range(3):
            cx, cy = 1035 + 110 * i, 150 + 100 * j
            b += path(f"M{cx-30} {cy+16} L{cx+30} {cy+16} C{cx+18} {cy+30} {cx-18} {cy+30} {cx-30} {cy+16} M{cx} {cy+14} L{cx} {cy-28} L{cx+24} {cy+4} Z", "none", BLUE, 3.5, op(f"{r.uniform(.5, .9):.2f}"))
    b += rect(1130, 620, 140, 120, "#241a16", 10) + glow(1200, 690, 260, "#ff9a3c", .75) + rect(1146, 636, 108, 88, "#e8782c", 6) + "".join(line(1146, yy, 1254, yy, "#241a16", 7) for yy in (652, 674, 696, 714))
    # wall clock
    b += circ(660, 210, 74, "#14100e") + circ(660, 210, 56, "#efe6d2") + line(660, 210, 660, 170, INK, 6) + line(660, 210, 694, 222, INK, 6) + rect(636, 278, 48, 120, "#14100e", 6) + line(660, 290, 674, 370, GOLD, 4) + circ(674, 372, 16, GOLD)
    b += floor(820)
    b += table(640, 850, 1.45, "#e6ddc6", 300) + lamp(640, 704, 1.25)
    return svg(b)


def departure():
    b = sky(900, ("#0b1026", "#182242", "#34405e")) + stars(5, 70, 300)
    for k, (x, w, h) in enumerate([(0, 180, 210), (170, 130, 160), (1330, 170, 190), (1480, 140, 240)]):
        b += block(x, 620, w, h, "#232a44", 20 + k, .1)
    b += rect(0, 610, W, 290, "#8f9ab4") + snow(9, 120, W, 600)
    # carriages
    for k in range(4):
        x = 300 + k * 330
        b += rect(x, 390, 312, 220, "#2b3142", 22) + rect(x + 6, 380, 300, 30, "#cfd6e4", 14)
        for j in range(5):
            b += rect(x + 24 + j * 56, 440, 38, 62, WARM if (k + j) % 3 == 0 else "#10162a", 5)
        b += circ(x + 60, 622, 30, "#171a24") + circ(x + 250, 622, 30, "#171a24")
    b += rect(40, 430, 230, 180, "#171a24", 40) + rect(80, 340, 46, 100, "#171a24") + circ(120, 626, 40, "#171a24") + circ(220, 626, 40, "#171a24")
    b += "".join(ell(150 + k * 90, 300 - k * 30, 80 + k * 24, 40 + k * 8, "#c4ccda", op(f"{.6 - k*.09:.2f}")) for k in range(6))
    b += line(0, 660, W, 660, "#3a4054", 8)
    b += g(path("M0 0 L0 -250", "none", "#1a1e2c", 9) + ell(0, -256, 20, 14, "#1a1e2c"), 1240, 790) + glow(1240, 540, 180, "#ffd48a", .7) + circ(1240, 540, 10, "#ffe7b0")
    # she on the platform, his window passing
    b += g(path("M-30 0 C-24 -70 -20 -130 -12 -160 C0 -176 16 -172 22 -158 C34 -110 42 -52 52 0 Z", "#1c1a28") + circ(4, -186, 20, "#1c1a28"), 1130, 840, 1.15)
    return svg(b + snow(11, 160))


def city():
    b = sky(900, ("#0e1736", "#28406a", "#8a93ac")) + stars(2, 110, 330)
    b += cross(1210, 420, 1.05)
    b += hill(470, "#c3ccdd", 4, 40)
    r = R(12)
    for k in range(16):
        x = k * 104 - 20 + r.uniform(-14, 14)
        b += block(x, 520 + r.uniform(-20, 24), r.uniform(62, 100), r.uniform(70, 150), r.choice(("#343c5c", "#414968", "#2c3452")), 40 + k, .22)
    for x, s in ((250, 1.15), (330, .8), (175, .8), (720, .95), (790, .65), (1450, .85)):
        b += dome(x, 440 + (18 if s < 1 else -6), s)
    b += hill(580, "#d9e0ec", 6, 26)
    for k in range(20):
        b += block(k * 84 - 30, 640 + R(k).uniform(-12, 20), 62, R(k + 3).uniform(40, 90), "#3b405c", 70 + k, .25)
    b += hill(660, "#eef2f8", 8, 14)
    b += path("M-20 740 C300 700 520 790 800 760 C1100 730 1300 800 1620 750 L1620 900 L-20 900 Z", "#44577c")
    b += "".join(line(x, 800 + (x % 7) * 9, x + 130, 800 + (x % 7) * 9, "#aebcd8", 3, op(.4)) for x in range(40, 1500, 190))
    r = R(31)
    b += "".join(g(line(0, 0, 0, -36, "#2b2d40", 6) + crown(0, -60, 26, 34, ("#dfe6f1", "#c5cede", "#59607a"), k, 24), r.uniform(0, W), r.uniform(690, 735), .9) for k in range(34))
    return svg(b + snow(13, 90))


def school():
    b = sky(900, ("#3a4766", "#7d88a2", "#c3c9d6"))
    b += rect(110, 190, 1380, 470, "#b9a983") + rect(90, 170, 1420, 30, SNOW) + poly([(650, 172), (800, 96), (950, 172)], "#d8cda9") + path("M640 170 L800 88 L960 170", "none", SNOW, 14)
    for j, yy in enumerate((240, 390, 530)):
        for k in range(17):
            x = 150 + k * 77
            if not (650 < x < 900 and j > 0):
                b += rect(x, yy, 40, 92 if j < 2 else 74, "#2c3348", 18 if j == 1 else 3)
    b += "".join(rect(x, 370, 26, 290, "#e2d8ba") for x in (668, 726, 848, 906)) + rect(650, 350, 300, 24, "#e2d8ba") + rect(764, 500, 72, 160, "#3a2a1c", 30)
    b += rect(0, 660, W, 240, "#e6eaf2")
    for j, (yy, s) in enumerate(((740, .8), (850, 1.05))):
        for k in range(13 if j == 0 else 10):
            b += fig(200 + k * (98 if j == 0 else 128) + j * 40, yy, s, "#2a2d3c" if j else "#3b4054", "papakha" if (k + j) % 3 else "cap", rifle=True)
    b += fig(110, 862, 1.2, "#14151d", "papakha")
    return svg(b + snow(17, 200))


def hill_night():
    b = sky(900, ("#070b1c", "#111a38", "#2c3a60")) + stars(7, 150, 520)
    b += cross(1080, 640, 1.5)
    b += "".join(rect(x, 700 + R(x).uniform(-30, 30), 40, 30, "#1a2140") + circ(x + 20, 708 + R(x).uniform(-30, 30), 3, WARM) for x in range(20, 900, 52))
    b += path("M-20 760 C300 720 560 800 900 700 C1000 660 1020 640 1080 636 C1190 640 1360 720 1620 700 L1620 900 L-20 900 Z", "#c6cfe2")
    b += path("M-20 830 C340 790 700 880 1100 820 C1340 790 1500 840 1620 830 L1620 900 L-20 900 Z", "#e8edf6")
    r = R(9)
    for x, y, s in ((110, 770, 1.3), (270, 800, .9), (1400, 760, 1.2), (1520, 800, 1.6)):
        b += g(line(0, 0, 0, -150, "#161a2c", 14) + "".join(path(f"M0 {-r.uniform(70, 150):.0f} q{(a := r.uniform(-90, 90)) * .5:.0f} {-20} {a:.0f} {-r.uniform(30, 90):.0f}", "none", "#161a2c", 5) for _ in range(11)), x, y, s)
    b += g(rect(-70, -40, 140, 10, "#1d2034") + rect(-70, -76, 140, 9, "#1d2034") + "".join(line(a, -40, a, 0, "#1d2034", 7) for a in (-60, 60)) + ell(0, -80, 76, 8, "#f1f4fa"), 480, 852, 1.2)
    return svg(b + snow(19, 90))


def column():
    b = sky(900, ("#5b6580", "#99a2b5", "#d3d6dd"))
    b += hill(520, "#b9c1d2", 3, 30) + "".join(fir(x, 540 + R(x).uniform(-12, 12), R(x + 1).uniform(.5, .9), "#3d4a5c") for x in range(30, 1600, 66))
    b += hill(580, "#e3e7ef", 5, 18)
    for k in range(9):
        b += rider(160 + k * 70, 600 + k * 2, .3, "#3b4054")
    for k, (x, y, s) in enumerate(((560, 700, .72), (850, 752, .9), (1190, 820, 1.12))):
        b += rider(x, y, s, "#181a26")
    b += path("M1225 600 L1225 420", "none", "#181a26", 8) + path("M1225 420 C1290 400 1330 450 1400 428 L1400 500 C1330 522 1290 474 1225 494 Z", "#2f5080")
    b += path("M-20 852 C400 800 900 900 1620 850 L1620 900 L-20 900 Z", "#f4f6fa")
    return svg(b + snow(23, 420, k=1.1))


def crossroads():
    b = sky(900, ("#47506b", "#8991a6", "#c9ccd4"))
    for k, (x, w, h) in enumerate([(-20, 230, 520), (200, 190, 420), (380, 150, 330), (1060, 150, 330), (1200, 190, 430), (1380, 260, 540)]):
        b += block(x, 640, w, h, ("#4a4f66", "#5a5668", "#3f455c")[k % 3], 90 + k, .04)
    b += block(540, 600, 190, 210, "#6b6e84", 7, 0) + block(880, 600, 180, 190, "#656880", 8, 0)
    b += poly([(0, 900), (640, 580), (960, 580), (1600, 900)], "#dfe3ec") + poly([(0, 640), (640, 580), (0, 900)], "#cfd4e0") + poly([(1600, 640), (960, 580), (1600, 900)], "#cfd4e0")
    r = R(4)
    b += "".join(ell(r.uniform(420, 1180), r.uniform(640, 880), 14, 6, "#9aa3b8", op(.7)) for _ in range(70))
    b += fig(800, 790, 1.45, "#171923", "cap", rifle=False)
    b += fig(930, 660, .55, "#2a2e40", "papakha") + fig(690, 655, .5, "#2a2e40", "papakha")
    for x, y in ((560, 850), (1050, 820)):
        b += g(path("M-44 0 L44 0 L30 -14 L-30 -14 Z", "#7d5a44") + rect(-26, -20, 52, 6, "#c79a4a"), x, y)
    return svg(b + snow(29, 260))


def garden():
    b = sky(900, ("#090f26", "#1a2750", "#3d4d76")) + stars(15, 90, 330) + glow(1330, 150, 190, "#cfe0ff", .5) + circ(1330, 150, 36, "#f4f1de")
    b += hill(560, "#232d4c", 2, 30)
    b += g(rect(-190, -190, 380, 190, "#353049") + poly([(-222, -186), (-120, -282), (120, -282), (222, -186)], SNOW)
           + lit_window(-130, -150, 80, 90) + lit_window(50, -150, 80, 90, "#141a30") + rect(-26, -140, 52, 140, "#231c2a"), 900, 660, 1.1)
    b += glow(790, 530, 230, "#ffb858", .5)
    b += rect(0, 650, W, 250, "#c9d1e3") + path("M560 900 C700 800 850 760 880 662 L930 662 C930 770 900 830 860 900 Z", "#aeb8d0")
    r = R(6)
    for x, y, s in ((180, 720, 1.7), (400, 660, 1.1), (1220, 690, 1.5), (1470, 760, 1.9), (600, 690, .9)):
        b += g(line(0, 0, 0, -130, "#151a2e", 13) + "".join(path(f"M0 {-r.uniform(50, 130):.0f} q{(a := r.uniform(-100, 100)) * .4:.0f} -26 {a:.0f} {-r.uniform(20, 90):.0f}", "none", "#151a2e", 5) for _ in range(13))
               + "".join(ell(r.uniform(-60, 60), r.uniform(-200, -90), r.uniform(14, 30), 7, SNOW, op(.85)) for _ in range(9)), x, y, s)
    for x in range(0, 1601, 62):
        if not 700 < x < 1000:
            b += line(x, 850, x, 760, "#1a1c2c", 11) + ell(x, 756, 12, 6, SNOW)
    b += line(0, 790, 700, 790, "#1a1c2c", 9) + line(1000, 790, 1600, 790, "#1a1c2c", 9)
    return svg(b + snow(33, 130))


def sophia():
    b = sky(900, ("#6f87b4", "#b4c3dc", "#e9e6dc"))
    b += rect(170, 320, 380, 300, "#dfe2ea")
    for x, y, s, c in ((250, 320, 1.0, "#3f6a5a"), (360, 290, 1.55, "#c79a4a"), (470, 320, 1.0, "#3f6a5a"), (200, 330, .65, "#3f6a5a"), (522, 330, .65, "#3f6a5a")):
        b += dome(x, y, s, c)
    b += "".join(rect(x, 420, 34, 130, "#5c6482", 17) for x in range(205, 520, 72))
    b += rect(1090, 250, 210, 370, "#e8e2d2") + rect(1112, 150, 166, 110, "#ded7c4") + "".join(rect(1096 + k * 0, 0, 0, 0, "#000") for k in range(1)) + "".join(rect(x, y, 34, 66, "#4a5270", 17) for y in (180, 300, 440) for x in (1138, 1218))
    b += dome(1195, 156, 1.0, "#c79a4a")
    b += rect(0, 600, W, 300, "#e3e6ee")
    r = R(44)
    for j in range(5):
        for k in range(46):
            x, y, s = k * 36 + r.uniform(-14, 14), 648 + j * 58 + r.uniform(-10, 10), .42 + j * .1
            b += fig(x, y + 20, s, r.choice(("#23273a", "#343a52", "#4a3b3b", "#2d3b34", "#5a4a3a")), r.choice(("papakha", "cap", "hood")))
    # the horseman on his rock
    b += poly([(720, 690), (750, 560), (810, 540), (880, 570), (905, 690)], "#6b6878") + rider(805, 556, .86, "#22252f")
    for x, c in ((470, "#2f5080"), (640, "#d8b13c"), (1000, "#2f5080"), (1420, "#d8b13c")):
        b += line(x, 760, x, 470, "#2a2a34", 8) + path(f"M{x} 470 C{x+60} 452 {x+100} 500 {x+160} 482 L{x+160} 546 C{x+100} 566 {x+60} 516 {x} 536 Z", c)
    return svg(b + snow(47, 110))


def icon():
    b = vgrad(0, 0, W, 900, "#15121c", "#2c1f24")
    b += window(120, 160, 300, 430, rect(120, 160, 300, 430, NIGHT) + snow(51, 90, 420, 600), "#8d8270")
    b += glow(1090, 300, 520, "#ffae4a", .55)
    b += rect(940, 100, 300, 380, "#7a5a26", 10) + rect(962, 122, 256, 336, "#c79a4a", 6) + rect(984, 144, 212, 292, "#2a1d18", 4)
    b += circ(1090, 244, 82, "none", 'stroke="#e8c77a" stroke-width="10"') + path("M1024 420 C1024 300 1050 196 1090 196 C1134 196 1160 300 1160 420 Z", "#5a2730") + ell(1090, 252, 30, 40, "#b98a62")
    b += line(1090, 480, 1090, 560, "#8a6a2e", 5) + path("M1052 560 C1056 606 1124 606 1128 560 Z", "#a9262a") + ell(1090, 560, 38, 9, GOLD) + glow(1090, 540, 110, "#ffd27a", .95) + path("M1090 556 C1074 536 1090 522 1090 506 C1094 522 1108 538 1090 556 Z", "#fff0b8")
    b += floor(760, "#2e1e18", "#1c120e")
    # a woman on her knees, seen from behind
    b += g(path("M-170 0 C-150 -70 -90 -90 -54 -110 C-50 -200 -30 -262 10 -270 C52 -262 64 -200 62 -130 C80 -70 120 -30 130 0 Z", "#221a2a")
           + path("M-52 -112 C-40 -190 -26 -250 10 -268 C-10 -200 -8 -150 -6 -112 Z", "#3a2c40", e=op(.8)) + circ(14, -300, 36, "#6a3f24") + circ(-8, -282, 22, "#6a3f24"), 790, 848, 1.35)
    return svg(b)


def final():
    b = sky(900, ("#060a1a", "#101a38", "#27345a")) + stars(61, 260, 640)
    b += glow(300, 190, 120, "#ff6a4a", .8) + star5(300, 190, 26, "#ff8a66")
    b += cross(1220, 640, 1.45)
    b += path("M780 700 C940 660 1080 640 1220 636 C1380 642 1500 690 1620 680 L1620 900 L780 900 Z", "#9aa6c2")
    b += rect(0, 690, W, 210, "#bcc6da")
    # the armoured train and its sentry
    for k in range(3):
        x = 40 + k * 250
        b += poly([(x, 760), (x + 26, 640), (x + 214, 640), (x + 236, 760)], "#2a3048") + rect(x + 60, 602, 110, 40, "#333a55", 12)
        b += "".join(rect(x + 44 + j * 58, 682, 34, 12, "#0b0f1e") for j in range(3)) + "".join(circ(x + 40 + j * 52, 764, 20, "#12162a") for j in range(4))
    b += line(690, 618, 850, 540, "#1c2136", 22) + path("M10 700 L40 640", "none", "#2a3048", 1)
    b += line(0, 788, W, 788, "#4a5270", 8) + line(0, 810, W, 810, "#4a5270", 5)
    b += fig(880, 850, 1.15, "#10131f", "hood", rifle=True)
    return svg(b + snow(63, 80))


PICTURES = {"01_stove": stove, "02_departure": departure, "03_city": city, "04_school": school, "05_hill": hill_night, "06_column": column,
            "07_crossroads": crossroads, "08_garden": garden, "09_sophia": sophia, "10_icon": icon, "11_train": final}


def cover(lines, author, sub, size):
    C = 3000
    b = vgrad(0, 0, C, C, "#070b1d", "#15214a", "#41517c") + stars(71, 520, 2100, 2.2, C)
    b += glow(560, 640, 260, "#ff6a4a", .7) + star5(560, 640, 34, "#ff8a66")
    b += cross(2330, 1900, 2.1)
    b += g(hill(0, "#aab6d2", 14, 26, C, 400), 0, 1900)
    r = R(5)
    b += "".join(block(k * 150 - 40, 2060 + r.uniform(-30, 30), r.uniform(90, 130), r.uniform(80, 150), "#2c3454", 100 + k, .2) for k in range(21))
    b += path(f"M-20 2120 C500 2060 900 2180 1500 2100 C2100 2030 2500 2170 3020 2100 L3020 {C} L-20 {C} Z", "#cdd5e6")
    b += home(1300, 2560, 2.0)
    b += path(f"M-20 2540 C500 2500 1000 2620 1700 2560 C2300 2520 2700 2620 3020 2560 L3020 {C} L-20 {C} Z", "#e9eef7")
    for x, y, s in ((300, 2560, 1.3), (2720, 2660, 1.35)):
        b += poplar(x, y, s * 2, int(x), ("#1b2238", "#252d47", "#11172a"))
    b += snow(73, 700, C, C, 2.0)
    t = lambda y, s, sz, f, e="": text(C / 2, y, s, sz, f, f'text-anchor="middle" {e}')
    b += t(330, author, 104, "#e8c77a", 'letter-spacing="26"')
    for k, l in enumerate(lines):
        b += t(640 + k * size * 1.04, l, size, "#f6f1e4", 'font-weight="700"')
    y = 640 + len(lines) * size * 1.04 - size * .55
    b += line(1220, y, 1780, y, GOLD, 8) + t(y + 130, sub, 76, "#cfd6e6", 'letter-spacing="14"')
    # the picture fades into the two plain bands the PDF page puts above and below it (book.json cover_bg)
    fades = ""
    for k, y, h, top, bottom, col in (("fadetop", 0, 260, 1, 0, "#070b1d"), ("fadefoot", 2640, 360, 0, 1, "#c4c9d6")):
        fades += (f'<defs><linearGradient id="{k}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{col}" stop-opacity="{top}"/>'
                  f'<stop offset="1" stop-color="{col}" stop-opacity="{bottom}"/></linearGradient></defs>' + rect(0, y, C, h, f"url(#{k})"))
    return svg(b, C, C).replace("</svg>", fades + "</svg>")


if __name__ == "__main__":
    for n, f in PICTURES.items():
        open(f"art/{n}.svg", "w", encoding="utf-8").write(f())
    for fn, a in (("cover", (("The White", "Guard"), "MIKHAIL BULGAKOV", "A NOVEL · 1925–1929", 290)), ("cover_ru", (("Белая", "гвардия"), "МИХАИЛ БУЛГАКОВ", "РОМАН · 1925–1929", 340))):
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")

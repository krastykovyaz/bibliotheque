#!/usr/bin/env python3
"""The illustrations of The Red Flower: art/*.svg (1600x900) and the two covers (3000x3000). Gentle pictures: the old hospital, the barred window
at night, the doctor's round, the garden with its dahlia mound, the poppies, the stars. No restraint or treatment is shown. Run in this folder."""
from art_base import *
from art_base import _ids

# the figures of this story: no hair from art_base, it is drawn here over the figure
for k, r, b in (("patient", 26, dict(sh=32, hip=26, leg=118, torso=108, belly=0)), ("medic", 26, dict(sh=38, hip=30, leg=124, torso=110, belly=0))):
    HEAD[k], BUILD[k] = r, b


def stars(seed, n=90, h=420, w=W, k=1.0):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, h), r.uniform(1, 2.6) * k, "#f3ecd0", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(n))


def star(x, y, s=1.0):
    return glow(x, y, 34 * s, "#fff1bd", .7) + path(f"M{x} {y-16*s} L{x+3*s} {y-3*s} L{x+16*s} {y} L{x+3*s} {y+3*s} L{x} {y+16*s} L{x-3*s} {y+3*s} L{x-16*s} {y} L{x-3*s} {y-3*s} Z", "#fdf6d8")


def moon(x, y, r=46):
    return glow(x, y, r * 7, "#cfe0f0", .45) + circ(x, y, r, "#f1f0de") + circ(x - 12, y - 8, r * .2, "#d9dbcd") + circ(x + 14, y + 12, r * .14, "#d9dbcd")


def poppy(x, y, s=1.0, turn=0, stem=150, closed=False):
    """A small scarlet poppy; (x, y) is the middle of the blossom, the stem runs down from it."""
    b = path(f"M0 6 C-10 {stem*.4:.0f} 14 {stem*.7:.0f} 2 {stem}", "none", "#4f6b38", 7)
    b += path(f"M4 {stem*.62:.0f} c30 -26 52 -14 66 -34 c-6 34 -30 48 -64 46 Z", "#5c7a40") + path(f"M0 {stem*.78:.0f} c-30 -18 -48 -6 -66 -22 c8 30 30 40 66 34 Z", "#4f6b38")
    if closed:
        head_ = path("M0 -40 C30 -30 34 6 0 16 C-34 6 -30 -30 0 -40 Z", "#b4151c") + path("M0 -40 C10 -16 8 2 0 16", "none", "#7d0c12", 4)
    else:
        head_ = "".join(path("M0 0 C-42 -18 -44 -62 -12 -64 C-4 -70 8 -70 16 -62 C46 -56 40 -16 0 0 Z", c, e=f'transform="rotate({a})"')
                        for a, c in ((-74, "#b8141b"), (74, "#c4181d"), (180, "#a91017"), (0, "#e0261f")))
        head_ += circ(0, -2, 13, "#2a1210") + "".join(circ(16 * math.cos(k / 2), -2 + 16 * math.sin(k / 2), 2.6, "#2a1210") for k in range(13))
        head_ += path("M-20 -40 q20 -14 40 -2", "none", "#ff6a4a", 5, op(.6))
    return g(b + g(head_, 0, 0, 1, e=""), x, y, s, e=f'data-t="{turn}"') if not turn else f'<g transform="translate({x:.0f} {y:.0f}) rotate({turn}) scale({s:.3f})">{b}{head_}</g>'


def curls(x, y, r=26, col="#2a1f1a"):
    b = "".join(circ(x + dx * r, y + dy * r, r * .3, col) for dx, dy in ((-.9, .1), (-.92, -.38), (-.66, -.74), (-.24, -.98), (.24, -1.0), (.62, -.8), (.86, -.5), (-.74, .5), (-.45, -.66), (.05, -.74), (.45, -.66), (-.62, -.24)))
    return b


def top_of(who):
    return -(BUILD[who]["leg"] + BUILD[who]["torso"])


def patient(x, y, s=1.0, flip=1, arm="down", gown=True, cap=False, walk=False, back=False):
    """The patient: lean, dark curly hair; in the hospital's striped dressing gown with large flowers."""
    top = top_of("patient")
    b = man(0, 0, 1, 1, "patient", "#c9bda2" if gown else "#8d8f92", "#6c6862", "#5a3b28", arm, long=True, walk=walk)
    if gown:
        st = "".join(path(f"M{a} {top+14} L{a*1.35:.0f} -86", "none", "#a5403a", 9, op(.85)) for a in (-22, -4, 15))
        r = R(7)
        st += "".join(circ(r.uniform(-26, 24), r.uniform(top + 40, -100), 7, "#7d5a8a", op(.8)) for _ in range(9))
        b += st
    hx, hy = 5, top - HEAD["patient"] + 4
    if back:
        b += circ(hx, hy, 27, "#2a1f1a")
    b += curls(hx, hy, 26)
    if cap:
        b += path(f"M{hx-28} {hy-14} C{hx-26} {hy-58} {hx+30} {hy-58} {hx+28} {hy-14} Z", "#efece2") + rect(hx + 8, hy - 36, 16, 5, "#b3201f") + rect(hx + 13.5, hy - 42, 5, 16, "#b3201f")
    return g(b, x, y, s, flip)


def warder(x, y, s=1.0, flip=1, arm="down"):
    b = man(0, 0, 1, 1, "peasant", "#5d6470", "#33363c", "#1d1a1c", arm, long=True)
    b += path("M-6 -186 L40 -186 L46 -82 L-10 -82 Z", "#d6d0c0", e=op(.92))
    return g(b, x, y, s, flip)


def doctor_head(hx, hy):
    b = path(f"M{hx-26} {hy-2} C{hx-26} {hy-37} {hx+18} {hy-37} {hx+23} {hy-14} C{hx} {hy-22} {hx-14} {hy-8} {hx-16} {hy+12} Z", "#b98a3e")
    b += path(f"M{hx-6} {hy+11} C{hx+2} {hy+46} {hx+30} {hy+44} {hx+26} {hy+10} C{hx+16} {hy+18} {hx+6} {hy+17} {hx-6} {hy+11} Z", "#d3a44e")
    b += circ(hx + 13, hy - 5, 9, "none", 'stroke="#e0b64a" stroke-width="3"') + line(hx + 4, hy - 6, hx - 22, hy - 4, "#e0b64a", 3)
    return b


def doctor_sit(x, y, s=1.0, flip=1):
    top = -92 - BUILD["medic"]["torso"]
    b = seated(0, 0, 1, 1, "medic", "#2f3b4c", "#2d2b30", "down", slippers="#1d1a1c")
    b += poly([(6, top + 4), (30, top + 12), (20, top + 52)], "#efe6d2") + doctor_head(6, top - 26 + 6)
    return g(b, x, y, s, flip)


def medic(x, y, s=1.0, flip=1, coat="#4a5248", hair="#6b4a32", arm="down"):
    top = top_of("medic")
    hx, hy = 5, top - 22
    b = man(0, 0, 1, 1, "medic", coat, "#2d2b30", "#1d1a1c", arm)
    b += path(f"M{hx-26} {hy-2} C{hx-26} {hy-37} {hx+18} {hy-37} {hx+23} {hy-14} C{hx} {hy-22} {hx-14} {hy-8} {hx-16} {hy+12} Z", hair)
    b += path(f"M{hx+14} {hy+13} q10 -5 16 1", "none", hair, 5)
    return g(b, x, y, s, flip)


def barred(x, y, w, h, lit=True, n=3, col="#3a3430"):
    b = rect(x, y, w, h, "#ffd285" if lit else "#2b3440", 4)
    b += "".join(line(x + w * k / (n + 1), y, x + w * k / (n + 1), y + h, col, max(3, w * .05)) for k in range(1, n + 1))
    return b + line(x, y + h * .45, x + w, y + h * .45, col, max(3, w * .05)) + rect(x - 8, y + h, w + 16, 10, "#e3d8bd")


def hospital(x, y, s=1.0, lit=True, wall="#d2c3a0"):
    """The old government building: two storeys, a long front, barred windows, a porch with a glass door."""
    b = rect(-520, -340, 1040, 340, wall) + poly([(-548, -338), (-470, -420), (470, -420), (548, -338)], "#5f6a70") + rect(-528, -186, 1056, 14, "#e8ddc2")
    b += poly([(-130, -338), (0, -440), (130, -338)], "#e8ddc2") + circ(0, -378, 20, "#5f6a70")
    for row in (-304, -148):
        for k in range(9):
            wx = -460 + k * 115
            if row == -148 and k == 4:
                b += rect(wx - 42, -156, 84, 156, "#4a3626", 36) + rect(wx - 26, -136, 52, 82, "#ffd285" if lit else "#46535f", 20) + line(wx, -136, wx, -54, "#4a3626", 5)
                continue
            b += barred(wx - 30, row, 60, 88, lit and k % 3 != 1)
    return g(b, x, y, s)


def elm(x, y, s=1.0, seed=3, cols=("#3f5a3c", "#4f6c44", "#345034", "#5d7a4a")):
    b = path("M-26 0 C-12 -60 -22 -150 -10 -240 L14 -238 C10 -150 14 -70 32 0 Z", "#43342a") + path("M-4 -190 C-40 -250 -80 -260 -120 -290 M4 -200 C50 -260 90 -270 130 -310", "none", "#43342a", 13)
    return g(b + crown(0, -360, 180, 150, cols, seed, 120), x, y, s)


def weeds(seed, x0, x1, y, n, h=(40, 100), cols=("#647a46", "#7d8f55", "#4d6238")):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, ht, c = r.uniform(x0, x1), r.uniform(*h), r.choice(cols)
        out += path(f"M{x:.0f} {y+r.uniform(-8, 14):.0f} q{r.uniform(-20, 20):.0f} {-ht*.6:.0f} {r.uniform(-30, 30):.0f} {-ht:.0f}", "none", c, 5)
        out += ell(x + r.uniform(-18, 18), y - r.uniform(10, ht), r.uniform(8, 17), r.uniform(5, 9), c)
    return out


def flowers(seed, x0, x1, y0, y1, n, cols=("#e8607a", "#e8a23a", "#f0d24a", "#b45aa8", "#efe6d2", "#d7452f")):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y, k, c = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(.6, 1.2), r.choice(cols)
        out += line(x, y, x, y + 24 * k, "#4f6c44", 3) + ell(x - 9 * k, y + 14 * k, 10 * k, 4 * k, "#4f6c44")
        out += "".join(circ(x + 8 * k * math.cos(a * 1.257), y + 8 * k * math.sin(a * 1.257), 6 * k, c) for a in range(5)) + circ(x, y, 4.5 * k, "#8a5a1e")
    return out


def dahlia(x, y, s=1.0):
    b = path("M0 6 C-6 60 8 100 0 150", "none", "#3f5a34", 9)
    for n, rr, c in ((16, 58, "#e3b020"), (13, 42, "#f0c530"), (9, 26, "#f8d84a")):
        b += "".join(ell(rr * .72, 0, rr * .46, rr * .17, c, f'transform="rotate({k * 360 / n:.0f})"') for k in range(n))
    r = R(9)
    b += "".join(circ(r.uniform(-40, 40), r.uniform(-40, 40), r.uniform(2.5, 4.5), "#c0392b") for _ in range(22)) + circ(0, 0, 10, "#a9702a")
    return g(b, x, y, s)


def porch(x, y, s=1.0):
    b = rect(-190, -34, 380, 34, "#b9ab8e") + rect(-160, -66, 320, 32, "#c9bb9c") + rect(-130, -96, 260, 30, "#d6c9aa")
    return g(b, x, y, s)


def floor_planks(y):
    return floor(y, "#7a5a3c", "#4a3422")


# ---------------------------------------------------------------- pictures
def the_hospital():
    b = vgrad(0, 0, W, H, "#4a5a86", "#c98d80", "#f1c48c") + clouds(3, 10, 40, 260, cols=("#e8b7a0", "#b7889a", "#f3d0b0"))
    b += hill(640, "#6a7050", 4) + hospital(820, 700, 1.0) + elm(150, 730, 1.25, 5) + elm(1480, 730, 1.1, 6) + poplar(1340, 700, .9, 7)
    b += rect(0, 698, W, 202, "#a08a66") + path("M700 700 L940 700 L1150 900 L450 900 Z", "#c2ad84")
    b += "".join(rect(x, 710, 9, 70, "#3a3430") for x in list(range(0, 560, 36)) + list(range(1090, 1600, 36))) + rect(0, 722, 560, 9, "#3a3430") + rect(1090, 722, 510, 9, "#3a3430")
    b += medic(560, 866, .82, 1, "#6a5a48") + patient(690, 872, .82, 1, gown=False, walk=True) + medic(820, 866, .82, 1, "#3f4a5a", "#2a1f1a")
    return b


def night_window():
    out = vgrad(470, 60, 660, 620, "#101a3a", "#2a4068", "#53708a") + stars(21, 70, 380, 1100) + moon(960, 170, 40)
    out += rect(470, 420, 660, 260, "#26303a") + "".join(rect(x, 420, 4, 260, "#1a222b") for x in range(500, 1130, 60))
    out += crown(640, 340, 130, 110, ("#1d3038", "#28404a", "#16262e"), 22, 70) + crown(820, 380, 110, 90, ("#22363c", "#2e4a50"), 23, 50)
    out += rect(1000, 300, 130, 380, "#cfd6dc") + poly([(980, 302), (1065, 258), (1150, 302)], "#7d8a94")
    r = R(24)
    for _ in range(120):
        x, y = r.uniform(470, 800), r.uniform(500, 670)
        out += "".join(circ(x + r.uniform(-14, 14), y + r.uniform(-24, 8), 6, r.choice(("#9a86c4", "#b6a0d8", "#7f6cae"))) for _ in range(4))
    out += crown(720, 660, 260, 60, ("#22383a", "#1a2c30"), 25, 40)
    b = rect(0, 0, W, H, "#27293a") + floor(720, "#2e2a30", "#1c1a20")
    b += window(470, 60, 660, 620, out, "#8a8070")
    b += "".join(line(x, 60, x, 680, "#15151a", 14) for x in (580, 690, 800, 910, 1020)) + line(470, 300, 1130, 300, "#15151a", 14) + line(470, 520, 1130, 520, "#15151a", 14)
    b += poly([(560, 720), (980, 720), (1240, 900), (640, 900)], "#cfe0f0", op(.16))
    b += rect(1050, 700, 480, 70, "#d9d6cc", 26) + rect(1040, 760, 500, 26, "#3a3f4a", 8) + "".join(rect(x, 650, 16, 210, "#3a3f4a", 6) for x in (1030, 1530))
    b += ell(1450, 690, 70, 32, "#efece2") + circ(1440, 672, 30, SKIN) + curls(1440, 672, 30) + path("M1430 674 q7 6 14 0", "none", INK, 3)
    b += path("M1060 744 C1120 660 1300 672 1420 708 L1420 752 L1060 756 Z", "#7a8092")
    return b


def the_round():
    b = rect(0, 0, W, H, "#cbbf9e") + rect(0, 520, W, 170, "#8d7f62") + rect(0, 512, W, 12, "#6a5c44") + floor_planks(690)
    sky = vgrad(1130, 90, 300, 360, "#8f9aa6", "#cfd3cf") + rain(31, 90, 1600, 500, o=(.3, .7)) + crown(1200, 440, 100, 70, ("#4f6c44", "#3f5a3c"), 32, 30)
    b += window(1130, 90, 300, 360, sky, "#efe6d2") + "".join(line(x, 90, x, 450, "#3a3430", 8) for x in (1190, 1250, 1310, 1370))
    b += rect(90, 640, 380, 70, "#d9d6cc", 24) + rect(84, 700, 400, 24, "#3a3f4a", 6) + rect(80, 560, 16, 240, "#3a3f4a", 5) + rect(472, 620, 16, 180, "#3a3f4a", 5) + ell(150, 640, 60, 26, "#efece2")
    b += line(560, 700, 552, 810, "#4a2e1c", 14) + line(700, 710, 706, 810, "#4a2e1c", 14) + rect(548, 560, 16, 160, "#4a2e1c", 5) + rect(550, 708, 170, 18, "#6a4228", 6)
    b += doctor_sit(628, 814, 1.25, 1)
    b += patient(1020, 850, 1.3, -1, "up", walk=True)
    b += medic(230, 870, 1.05, 1, "#5a5a62", "#2a1f1a") + medic(110, 870, 1.05, 1, "#4a3f36", "#8a8278")
    return b


def the_garden():
    b = vgrad(0, 0, W, H, "#6fa0c8", "#bcd8dc", "#efe6c8") + clouds(41, 8, 30, 220, cols=("#f6f2e6", "#e6ecec", "#ffffff"))
    b += hill(470, "#7a9260", 42) + hospital(330, 500, .5, False) + elm(960, 540, .9, 43) + elm(1210, 560, 1.05, 44) + elm(1470, 560, 1.0, 45)
    b += rect(0, 520, W, 380, "#8aa060") + path("M-20 760 C300 640 520 900 800 830 C1080 900 1300 640 1620 760 L1620 830 C1300 720 1100 960 800 900 C500 960 300 720 -20 830 Z", "#d9c493")
    b += ell(800, 700, 320, 96, "#6d8748") + ell(800, 660, 250, 66, "#7d9a54") + flowers(46, 560, 1040, 640, 700, 90) + flowers(47, 500, 1100, 700, 760, 60)
    b += dahlia(800, 540, 1.15) + flowers(48, 40, 420, 600, 700, 45) + flowers(49, 1180, 1580, 600, 700, 45)
    b += patient(230, 870, .95, 1, "front", cap=True) + patient(1380, 868, .95, -1, "front", cap=True) + line(1300, 760, 1230, 870, "#6a4a30", 8) + path("M1208 872 l44 -8 l6 16 l-46 8 Z", "#8a8f94")
    b += warder(1530, 880, .95, -1)
    b += weeds(50, 0, 240, 896, 40) + poppy(120, 800, .7, stem=130) + poppy(64, 826, .55, -14, 120)
    return b


def two_poppies():
    b = vgrad(0, 0, W, H, "#8fb4c4", "#cfdcc4", "#8aa060") + crown(200, 230, 260, 160, ("#7a9a66", "#8fae74", "#6a8a58"), 51, 80) + crown(1420, 260, 260, 170, ("#7a9a66", "#8fae74", "#6a8a58"), 52, 80)
    b += rect(0, 600, W, 300, "#7a6240") + porch(1330, 700, 1.6) + rect(1190, 260, 260, 340, "#4a3626", 14) + rect(1208, 280, 224, 320, "#a8c4cc") + "".join(line(x, 280, x, 600, "#4a3626", 10) for x in (1282, 1356)) + line(1208, 400, 1432, 400, "#4a3626", 10)
    b += weeds(53, 80, 1100, 780, 190, (60, 260)) + glow(640, 420, 420, "#ff6a4a", .34)
    b += poppy(560, 390, 2.2, -8, 180) + poppy(790, 500, 1.8, 14, 150) + weeds(54, 0, 1600, 900, 210, (50, 190), ("#546a3a", "#6d8248", "#425530"))
    return b


def glass_door():
    out = vgrad(520, 60, 560, 720, "#78848e", "#aab2b4", "#8f9a82") + crown(640, 330, 170, 130, ("#5d7350", "#6d8460"), 61, 70) + crown(1000, 360, 160, 120, ("#5d7350", "#4d6344"), 62, 60)
    out += rect(520, 540, 560, 240, "#7d8f62") + path("M740 780 L860 780 L830 540 L780 540 Z", "#b9a87e") + flowers(63, 540, 760, 570, 660, 26, ("#b98a9a", "#c4ab74", "#e8e0d0")) + flowers(64, 850, 1060, 610, 700, 22, ("#b98a9a", "#c4ab74"))
    out += poppy(948, 590, .62, -6, 130) + poppy(1004, 620, .5, 10, 110) + glow(970, 596, 110, "#ff5a3a", .5) + rain(65, 200, 1600, 800, o=(.25, .65))
    i_ = f'<defs><clipPath id="door"><rect x="520" y="60" width="560" height="720"/></clipPath></defs><g clip-path="url(#door)">{out}</g>'
    b = rect(0, 0, W, H, "#4a4038") + floor(780, "#5a4230", "#332418") + rect(480, 30, 640, 750, "#5a3a24", 10) + i_
    b += "".join(line(x, 60, x, 780, "#5a3a24", 16) for x in (800,)) + "".join(line(520, y, 1080, y, "#5a3a24", 12) for y in (300, 540)) + circ(826, 440, 11, GOLD)
    b += poly([(520, 780), (1080, 780), (1220, 900), (400, 900)], "#cfd8d8", op(.18))
    b += patient(660, 872, 2.0, 1, "down", back=True)
    return b


def supper():
    b = rect(0, 0, W, H, "#6a5540") + rect(0, 500, W, 190, "#54412f") + floor(690, "#3f2e1f", "#261a10")
    for x in (170, 1190):
        b += window(x, 90, 240, 300, vgrad(x, 90, 240, 300, "#1c2448", "#5a5a7a") + stars(71 + x, 16, 300, 1500), "#c9b795") + "".join(line(x + d, 90, x + d, 390, "#2a2420", 8) for d in (60, 120, 180))
    b += lamp(800, 600, 1.2)
    b += man(330, 740, 1.0, 1, "burkin", "#7d7a70", arm="front") + patient(560, 748, 1.0, 1, "front") + man(1040, 740, 1.0, -1, "nikolai", "#8a8478", arm="front") + patient(1270, 748, 1.0, -1, "front")
    b += rect(150, 600, 1300, 34, "#8a6438", 8) + rect(170, 634, 1260, 46, "#6e4e2c") + "".join(rect(x, 676, 26, 150, "#4a3018") for x in (200, 560, 1010, 1380))
    for x in (380, 640, 960, 1210):
        b += path(f"M{x-62} 578 C{x-52} 622 {x+52} 622 {x+62} 578 Z", "#b4452c") + ell(x, 578, 62, 13, GOLD) + ell(x, 578, 46, 9, "#e5cc7a") + line(x + 30, 570, x + 78, 540, "#a9803c", 9)
    b += "".join(rect(x, 578, 54, 24, "#4a2e1c", 8) for x in (490, 800, 1090))
    b += rect(130, 790, 1340, 30, "#6a4628", 8)
    return b


def quiet_room():
    b = rect(0, 0, W, H, "#1e2033") + floor(720, "#241f27", "#141118")
    b += window(1010, 110, 320, 340, vgrad(1010, 110, 320, 340, "#0c1430", "#2c4468") + stars(81, 40, 420, 1400), "#6a6458") + "".join(line(x, 110, x, 450, "#111116", 10) for x in (1074, 1138, 1202, 1266))
    b += poly([(1040, 720), (1290, 720), (1180, 900), (760, 900)], "#cfe0f0", op(.1))
    b += rect(250, 640, 850, 80, "#c9c6bd", 30) + rect(236, 706, 880, 30, "#30343f", 8) + "".join(rect(x, 540, 20, 300, "#30343f", 8) for x in (222, 1104))
    b += ell(360, 626, 100, 44, "#e3e0d6") + circ(380, 600, 38, SKIN) + curls(380, 600, 38) + path("M370 598 q9 0 16 0 M402 596 q6 0 10 0", "none", INK, 4)
    b += path("M410 640 C520 586 700 598 1088 652 L1088 710 L410 712 Z", "#5d6478") + glow(560, 610, 230, "#ff5a3a", .62)
    b += path("M470 640 C500 606 540 598 566 608 M660 636 C630 604 596 598 564 608", "none", "#5d6478", 30) + circ(566, 610, 16, SKIN) + circ(548, 618, 14, SKIN) + poppy(562, 586, .5, -20, 60, closed=True)
    r = R(82)
    for k in range(9):
        x, y = 562, 570
        dx = r.uniform(-300, 340)
        b += path(f"M{x} {y} C{x+dx*.2:.0f} {y-110} {x+dx*.8:.0f} {y-r.uniform(60, 180):.0f} {x+dx:.0f} {y-r.uniform(220, 420):.0f}", "none", "#c0392b", r.uniform(4, 9), op(f"{r.uniform(.16, .4):.2f}"))
    return b


def the_stove():
    b = rect(0, 0, W, H, "#4a2626") + path("M0 0 L1600 0 L1600 420 C1400 130 1050 80 800 80 C550 80 200 130 0 420 Z", "#38191c") + floor(760, "#3a3230", "#211c1c")
    b += rect(560, 160, 480, 620, "#8a5230", 60) + rect(590, 190, 420, 560, "#a4653a", 44) + "".join(rect(560, y, 480, 14, "#c98a4e") for y in (250, 420, 700))
    b += rect(760, 0, 80, 170, "#8a5230") + path("M1040 300 C1180 300 1200 420 1200 620 L1200 760 M560 320 C420 320 390 430 390 600", "none", "#a4653a", 26) + circ(1200, 560, 20, GOLD) + circ(390, 540, 20, GOLD)
    b += rect(690, 470, 220, 190, "#241512", 30) + glow(800, 590, 280, "#ffb04a", .85) + "".join(circ(x, 630, 24, c) for x, c in ((728, "#d7452f"), (770, "#f0892a"), (812, "#f6b23a"), (858, "#e8602a")))
    b += path("M742 630 C730 560 776 556 776 500 C808 540 796 566 816 566 C820 540 836 532 844 514 C888 566 874 600 862 632 Z", "#ffc048", e=op(.85))
    b += circ(800, 600, 24, "#fbf7ee") + circ(786, 594, 13, "#ffffff") + circ(814, 606, 12, "#efe9df") + glow(800, 600, 60, "#ffffff", .7)
    r = R(91)
    b += "".join(circ(r.uniform(700, 900), r.uniform(330, 560), r.uniform(2, 6), "#fbf2e2", op(f"{r.uniform(.3, .8):.2f}")) for _ in range(36))
    b += patient(250, 870, 1.6, 1, "down")
    return b


def the_stars():
    b = vgrad(0, 0, W, H, "#070b20", "#132048", "#2e4470") + stars(101, 260, 560) + "".join(star(x, y, s) for x, y, s in ((300, 140, 1.3), (520, 90, .8), (700, 190, 1.1), (905, 120, 1.5), (1120, 220, .9), (1300, 90, 1.2), (430, 280, .7)))
    b += elm(1340, 700, 1.3, 102, ("#10212a", "#162c34", "#0c1a22")) + hospital(230, 720, .62, False, "#5a6076") + glow(230, 620, 120, "#ffc470", .35)
    b += rect(560, 560, 760, 190, "#59606e") + rect(550, 546, 780, 22, "#767e8c")
    r = R(103)
    for row in range(5):
        for x in range(570 + (row % 2) * 34, 1280, 70):
            b += rect(x, 576 + row * 34, 62, 28, r.choice(("#666d7c", "#545b69", "#5e6574")), 3)
    b += rect(1320, 500, 280, 250, "#cfd6dc") + poly([(1290, 502), (1460, 420), (1630, 502)], "#6d7a86") + rect(1420, 590, 60, 70, "#2a3440")
    b += rect(0, 748, W, 152, "#1c2a2c") + weeds(104, 0, 1600, 860, 190, (30, 110), ("#243a34", "#2e483c", "#1a2c2a")) + patient(720, 862, 1.05, 1, "up", gown=False)
    return b


def dawn_garden():
    b = vgrad(0, 0, W, H, "#8aa4cc", "#f0c0b0", "#ffe6b0") + glow(800, 520, 620, "#fff0c0", .8) + circ(800, 540, 90, "#fff4d0")
    b += hill(560, "#8a9a78", 111) + elm(170, 640, 1.2, 112) + elm(1430, 660, 1.25, 113) + rect(0, 620, W, 280, "#93a868") + path("M720 620 L880 620 L1150 900 L450 900 Z", "#dcc796")
    b += ell(330, 760, 250, 70, "#7a9452") + flowers(114, 110, 550, 690, 770, 80) + ell(1280, 760, 250, 70, "#7a9452") + flowers(115, 1060, 1500, 690, 770, 80) + dahlia(330, 640, .8)
    for x, y, s in ((600, 250, 1.0), (680, 210, .8), (980, 280, .9), (1060, 230, .65), (890, 180, .7)):
        b += path(f"M{x-30*s} {y} q{15*s} {-18*s} {30*s} 0 q{15*s} {-18*s} {30*s} 0", "none", "#4a4458", 5 * s)
    return b


PICTURES = {"01_hospital": the_hospital, "02_window": night_window, "03_round": the_round, "04_door": glass_door, "05_garden": the_garden,
            "06_poppies": two_poppies, "07_supper": supper, "08_struggle": quiet_room, "09_stove": the_stove, "10_stars": the_stars, "11_dawn": dawn_garden}


def cover(title, author, sub, size):
    """3000x3000: one scarlet poppy under the night stars, above the wall and the lit windows of the old hospital."""
    b = vgrad(0, 0, 3000, 3000, "#0d1230", "#1f2c58", "#3a3c66", "#2a1c2c") + stars(121, 320, 1900, 3000, 2.0)
    b += "".join(star(x, y, s) for x, y, s in ((190, 1100, 3), (2640, 420, 3.4), (2350, 1180, 2.2), (540, 1420, 2.4), (2700, 1700, 2)))
    b += hill(2560, "#1a2028", 122, 26, 3000, 3000) + hospital(1500, 2640, 2.3, True, "#59566a") + rect(0, 2620, 3000, 380, "#2a1c22")
    b += weeds(123, 0, 3000, 2900, 320, (80, 300), ("#2c4434", "#38543c", "#22382c")) + glow(1500, 1780, 950, "#ff4a30", .55)
    b += poppy(1500, 1800, 7.2, 0, 165) + weeds(124, 0, 3000, 3040, 260, (80, 250), ("#243a2e", "#1c2e26"))
    txt = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    txt += f'<text x="1500" y="300" font-size="100" letter-spacing="30" fill="#e3c27a">{author}</text>'
    txt += f'<text x="1500" y="720" font-size="{size}" font-weight="700" fill="{CREAM}">{title}</text>'
    txt += rect(1270, 830, 460, 7, GOLD) + rect(1370, 862, 260, 3, GOLD) + f'<text x="1500" y="1000" font-size="88" letter-spacing="18" fill="{CREAM}" opacity=".85">{sub}</text></g>'
    return svg(b + txt, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    for fn, a in (("cover", ("The Red Flower", "VSEVOLOD GARSHIN", "A STORY · 1883", 330)), ("cover_ru", ("Красный цветок", "ВСЕВОЛОД ГАРШИН", "РАССКАЗ · 1883", 320))):
        _ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")

#!/usr/bin/env python3
"""The Frigate Pallada, block 12 (IV.177-221: Wellington, Mr Ben, the mountain pass): the illustrations WITHOUT people (art_12.py imports this module as H12).
Every function returns the SVG body (1600x900, no people)."""
from fp_common import *
import math


# ---------------------------------------------------------------- common helpers
def _b12_poly(pts, f, e=""):
    return path("M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + " Z", f, None, 0, e)


def _b12_stroke(pts, col, w, e=""):
    return path("M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts), "none", col, w, e)


def _b12_oak(x, y, s=1.0, col="#3e5a34"):
    b = rect(-4, -6, 8, 40, "#4a3424") + ell(0, -30, 46, 34, col) + ell(-26, -14, 26, 22, col) + ell(28, -16, 26, 22, col)
    return g(b, x, y, s)


def _b12_bush(x, y, s=1.0, col="#5a6a3a"):
    b = ell(0, 0, 36, 18, col) + ell(-22, 4, 20, 12, col) + ell(24, 4, 18, 12, col)
    b += "".join(line(dx, -4, dx + 10, -18, "#3a4424", 2) for dx in (-16, -4, 10, 22))
    return g(b, x, y, s)


def _b12_farm(x, y, s=1.0):
    """A white Cape-Dutch farm with a gable, in a clump of oaks."""
    b = ell(0, 2, 120, 16, "#000", op(.18))
    b += rect(-60, -70, 120, 70, "#f4f0e6") + _b12_poly([(-72, -66), (0, -116), (72, -66)], "#5a3a2a")
    b += rect(-12, -40, 24, 40, "#6a4a3a") + rect(-42, -56, 16, 16, "#3a4a5a") + rect(26, -56, 16, 16, "#3a4a5a")
    b += _b12_oak(-110, 6, 1.1) + _b12_oak(118, 0, 1.0) + _b12_oak(-4, 12, .8)
    return g(b, x, y, s)


def _b12_cottage(x, y, w, h, roof="#7a4a3a", lit=False):
    b = rect(0, -h, w, h, "#f0e8dc") + _b12_poly([(-3, -h + 2), (w / 2, -h - w * .42), (w + 3, -h + 2)], roof)
    if lit:
        b += rect(w * .3, -h * .62, max(3, w * .22), max(3, h * .3), "#ffd260")
    return b


def _b12_cactus_pear(x, y, s=1.0, col="#4f7f72"):
    b = ell(0, -30, 26, 34, col) + ell(-22, -56, 16, 24, "#5a8e80") + ell(20, -58, 16, 24, "#5a8e80") + ell(0, -86, 14, 20, col)
    b += "".join(line(dx, dy, dx + 4, dy - 6, "#e8e0a0", 2) for dx, dy in ((-8, -40), (8, -20), (-18, -62), (16, -66)))
    return g(b, x, y, s)


def _b12_aloe(x, y, s=1.0, col="#5f8f6a"):
    b = "".join(path(f"M0 0 Q{dx*.5:.0f} {-h*.5:.0f} {dx:.0f} {-h:.0f}", "none", col, 7) for dx, h in ((-30, 70), (-10, 96), (10, 92), (30, 66)))
    return g(b, x, y, s)


def _b12_rhino(x, y, s=1.0, flip=1, col="#77777e"):
    """A rhinoceros seen in profile, facing right (flip -1 faces left)."""
    b = ell(0, -62, 118, 48, col) + ell(-106, -60, 46, 38, "#6a6a72") + ell(-40, -26, 22, 10, "#66666e", op(.5))
    b += _b12_poly([(-132, -74), (-160, -104), (-122, -86)], "#dcd6c8")
    b += rect(-84, -36, 24, 36, "#66666e") + rect(-34, -36, 24, 36, "#66666e") + rect(38, -36, 24, 36, "#66666e") + rect(78, -36, 24, 36, "#66666e")
    b += circ(-112, -70, 3, INK) + _b12_stroke([(110, -74), (136, -60), (146, -48)], "#55555c", 6)
    return g(b, x, y, s, flip)


def _b12_lion(x, y, s=1.0, flip=1, col="#c8904a", mane="#8a5a2a"):
    """A lion lying on the ground, head up, facing left with flip 1."""
    b = ell(10, -22, 80, 24, col) + ell(-62, -44, 46, 40, mane, op(.85)) + ell(-62, -44, 32, 28, col)
    b += circ(-74, -74, 8, mane) + ell(-78, -36, 22, 13, "#e8c890") + ell(-86, -38, 5, 4, INK) + circ(-68, -52, 3, INK)
    b += rect(-30, -10, 18, 12, mane) + rect(4, -8, 18, 12, mane) + ell(-22, 2, 12, 6, mane) + ell(12, 4, 12, 6, mane)
    b += _b12_stroke([(86, -20), (118, -30), (110, 8)], mane, 8)
    return g(b, x, y, s, flip)


def _b12_boulder(x, y, w, h, f):
    """A blocky boulder centred on (x, y), w wide and h high, with a flat top."""
    return _b12_poly([(x - w / 2, y + h * .2), (x - w * .3, y - h * .4), (x + w * .2, y - h * .5), (x + w * .5, y + h * .1),
                      (x + w * .25, y + h * .5), (x - w * .3, y + h * .45)], f)


# ---------------------------------------------------------------- 1201: the guesthouse rooms near Paarl
def b12_guesthouse_rooms():
    b = rect(0, 0, W, 660, "#ead9b8") + rect(880, 0, 720, 660, "#d7c09a")
    b += "".join(rect(x, 0, 10, 660, "#c8b08a", 0, op(.35)) for x in range(20, 880, 110))
    b += rect(876, 0, 16, 660, "#6a4a2c") + rect(1580, 0, 20, 660, "#6a4a2c", 0)
    b += vgrad(0, 660, W, 240, "#8a6038", "#4a2e1a")
    for x in range(-500, W + 500, 140):
        b += line(800 + (x - 800) * .5, 660, x, H, "#2e1a10", 3, op(.4))
    b += rect(0, 652, W, 10, "#3a2418")
    # the window with half-closed jalousies at left
    b += rect(30, 50, 280, 360, "#6a4a2c", 6) + rect(46, 66, 248, 326, "#c9d6dc")
    for y in range(72, 380, 26):
        b += rect(50, y, 240, 15, "#9a7444", 2)
    # warm stripes of light from the window
    b += _b12_poly([(60, 400), (300, 400), (560, 900), (250, 900)], "#ffd27a", op(.16))
    b += _b12_poly([(330, 300), (360, 300), (520, 880), (420, 880)], "#ffe6a0", op(.12))
    # hunting equipment on the left wall
    b += line(520, 70, 760, 300, "#2a1e18", 9) + line(760, 70, 520, 300, "#2a1e18", 9)
    b += rect(500, 40, 36, 18, "#3a2a20", 3) + rect(732, 40, 36, 18, "#3a2a20", 3)
    b += rect(470, 220, 90, 110, "#8a5a34", 14) + line(470, 240, 560, 260, "#4a2e1a", 6) + rect(500, 200, 30, 20, "#4a2e1a", 4)
    b += path("M700 150 C720 120 740 110 760 118 M760 118 C790 84 826 90 840 120", "none", "#e8dcc4", 9)
    b += path("M800 210 C820 180 850 180 870 210", "none", "#e8dcc4", 8)
    b += _b12_poly([(810, 320), (840, 300), (870, 330), (840, 360)], "#7a7a84") + line(810, 320, 868, 340, "#c8c8d0", 3)
    b += path("M790 110 C780 230 800 380 760 540", "none", "#3a2418", 5) + rect(748, 530, 26, 16, "#3a2418", 3)
    b += line(800, 390, 860, 460, "#c8c8d0", 4)
    # sofa, armchair and table in front
    b += rect(380, 430, 340, 100, "#6a2e2e", 14) + rect(390, 510, 350, 60, "#7a3a36", 12)
    b += rect(380, 470, 28, 110, "#5a2424", 12) + rect(712, 470, 28, 110, "#5a2424", 12)
    b += rect(440, 480, 120, 40, "#8a4a40", 10) + rect(580, 480, 120, 40, "#8a4a40", 10)
    b += rect(400, 570, 10, 40, "#2a1a10") + rect(716, 570, 10, 40, "#2a1a10")
    b += rect(40, 450, 30, 180, "#5a3c26", 12) + rect(200, 450, 30, 180, "#5a3c26", 12) + rect(60, 520, 160, 110, "#6a4a30", 16)
    b += rect(80, 560, 120, 44, "#8a6040", 10)
    b += rect(430, 612, 290, 14, "#5a3a24", 4) + rect(440, 626, 12, 50, "#2a1a10") + rect(700, 626, 12, 50, "#2a1a10")
    b += ell(560, 606, 30, 8, "#f4f0e6") + circ(552, 598, 8, "#b8282e") + circ(568, 598, 8, "#b8282e")
    b += rug(560, 720, 330, "#7a3a30")
    # sunlit stripes across the floor and the rug
    for x0, x1 in ((260, 360), (480, 530), (700, 780)):
        b += _b12_poly([(x0, 660), (x1, 660), (x1 + 120, H), (x0 + 110, H)], "#ffe0a0", op(.16))
    # the second room through the doorway
    b += frame(960, 110, 150, 110, "#4a6a5a") + frame(1150, 80, 120, 100, "#6a7a8a") + frame(1330, 120, 160, 120, "#5a7a4a")
    b += rect(1310, 300, 130, 6, "#6a4a2c")
    b += piano(1180, 660, .85)
    b += ell(1440, 600, 130, 26, "#3f6a4a") + path("M1310 600 L1310 660 Q1440 690 1570 660 L1570 600", "#34583e")
    trinkets = [(1370, 586, 8, "#c8a040"), (1392, 580, 6, "#b8282e"), (1410, 590, 9, "#5a7ab0"), (1436, 578, 7, "#e8e0c0"),
                (1458, 588, 8, "#b8782e"), (1482, 582, 6, "#d8a0b0"), (1500, 592, 7, "#78a0a0"), (1350, 596, 5, "#e0c060")]
    for x, y, rr, c in trinkets:
        b += circ(x, y, rr, c) + rect(x - 2, y - 14, 4, 8, c)
    b += rect(1420, 556, 14, 22, "#8a5a2a", 3) + ell(1427, 552, 12, 6, "#e8e0c0")
    b += rect(1520, 560, 16, 24, "#2a4a7a", 3) + circ(1528, 556, 6, "#2a4a7a")
    return b


# ---------------------------------------------------------------- 1204: the Paarl valley without villages
def b12_valley_farms():
    b = vgrad(0, 0, W, 470, "#b8c8cc", "#e8dcb8", "#f0e2b8")
    b += glow(60, 300, 380, "#ffe0a0", .55)
    b += cloud(330, 110, 1.1, "#ffffff", .55) + cloud(1220, 90, .9, "#ffffff", .5) + cloud(760, 160, .6, "#ffffff", .45)
    # the enclosing bare mountains, one behind another
    r = R(3)
    pts = [(x, 170 + r.uniform(-70, 30)) for x in range(-60, 1700, 70)]
    b += _b12_poly([(-60, 440)] + pts + [(1700, 440)], "#9aa6b6")
    r = R(4)
    pts = [(x, 290 + r.uniform(-50, 30)) for x in range(-60, 1700, 90)]
    b += _b12_poly([(-60, 440)] + pts + [(1700, 440)], "#6f7d92")
    b += _b12_poly([(900, 250), (1700, 250), (1700, 440), (1100, 440)], "#4a5a70", op(.25))
    # the valley floor: silvery scrub
    b += rect(0, 420, W, 480, "#a8a88a") + vgrad(0, 420, W, 480, "#b0b096", "#8e9078")
    b += tufts(8, 430, 900, 180, "#c8c8b0")
    r = R(9)
    for _ in range(140):
        x, y = r.uniform(0, W), r.uniform(440, 900)
        b += line(x, y, x + r.uniform(6, 14), y - r.uniform(4, 9), "#7a7e68", 2, op(f"{r.uniform(.3, .6):.2f}"))
    # the dusty red road through the middle toward the town
    b += _b12_poly([(640, H), (920, H), (830, 470), (790, 470)], "#b07050")
    b += _b12_stroke([(780, H), (860, 620), (808, 470)], "#d89a70", 4, op(.5))
    b += rect(780, 430, 44, 26, "#e8dcc4") + rect(830, 438, 30, 18, "#d8ccb0") + _b12_poly([(776, 432), (802, 412), (828, 432)], "#8a5a40")
    b += rect(872, 440, 22, 14, "#e8dcc4")
    # the isolated farms, each in its clump of oaks
    b += _b12_farm(260, 540, .8) + _b12_farm(1000, 500, .55) + _b12_farm(1390, 650, 1.15) + _b12_farm(520, 770, 1.35)
    # long soft shadows from the left
    b += _b12_poly([(0, 640), (250, 600), (380, 700), (0, 760)], "#000000", op(.08))
    b += _b12_poly([(1100, 700), (1300, 680), (1600, 760), (1600, 880), (1150, 880)], "#000000", op(.06))
    return b


# ---------------------------------------------------------------- 1206: Wellington at sunset
def b12_wellington_sunset():
    b = vgrad(0, 0, W, 520, "#8f8cc0", "#c99bc0", "#f2b8b8")
    r = R(2)
    b += "".join(circ(r.uniform(0, W), r.uniform(10, 170), r.uniform(1.2, 2.2), "#fff8e8", op(f"{r.uniform(.5, .9):.2f}")) for _ in range(18))
    b += circ(1400, 60, 3, "#fff8e8") + glow(1400, 60, 70, "#fff8e8", .4)
    # the bowl of dark mountains
    b += hill(330, "#5a5470", 9, 28) + hill(390, "#4a4a64", 11, 24)
    # the field and oak patches of the valley bottom
    b += rect(0, 470, W, 140, "#6e7a50") + vgrad(0, 470, W, 140, "#7e8a5a", "#5a6640")
    r = R(31)
    for _ in range(14):
        b += ell(r.uniform(0, W), r.uniform(460, 540), r.uniform(60, 120), r.uniform(10, 18), "#8a9a60", op(.6))
    # about a hundred cottages between the oaks
    r = R(12)
    cottages = []
    for _ in range(96):
        x, y = r.uniform(40, 1560), r.uniform(430, 560)
        cottages.append((y, x))
    for y, x in sorted(cottages):
        s = (y - 380) / 180 * .4 + .6
        w, h = 34 * s, 24 * s
        b += g(_b12_cottage(0, 0, w, h, r.choice(["#7a4a3a", "#6a4a3e", "#8a5a48"]), lit=r.random() < .22), x - w / 2, y)
    for _ in range(22):
        b += _b12_oak(r.uniform(20, 1580), r.uniform(440, 560), r.uniform(.5, .8), r.choice(["#3a5a36", "#4a6a3e", "#2e4a2c"]))
    # the foreground lane fenced with wattle and cactus
    b += vgrad(0, 600, W, 300, "#a08464", "#6a5040")
    b += _b12_poly([(560, H), (1040, H), (880, 600), (720, 600)], "#c4a478")
    b += _b12_stroke([(520, H), (700, 600)], "#8a6a40", 14) + _b12_stroke([(1080, H), (900, 600)], "#8a6a40", 14)
    for i in range(0, 14):
        t = i / 14
        y = 600 + t * 300
        b += _b12_stroke([(700 - t * 190 + 0, y), (708 - t * 190, y + 16)], "#6a4a2c", 5)
        b += _b12_stroke([(900 + t * 180, y), (892 + t * 180, y + 16)], "#6a4a2c", 5)
    for x, y, s in ((120, 760, 1.2), (250, 840, 1.6), (420, 700, .9), (1240, 800, 1.5), (1420, 720, 1.0)):
        b += _b12_cactus_pear(x, y, s)
    for x, y, s in ((60, 880, 1.3), (1560, 880, 1.2), (1150, 820, .9)):
        b += _b12_aloe(x, y, s)
    # the veranda house at the corner, with two empty cane chairs
    b += rect(1200, 470, 300, 130, "#f0e6d4") + _b12_poly([(1180, 472), (1350, 420), (1520, 472)], "#6a4a3a")
    b += rect(1200, 596, 300, 12, "#6a4a3a")
    for x in range(1210, 1500, 46):
        b += rect(x, 600, 8, 60, "#7a5a3a")
    b += rect(1216, 500, 44, 40, "#ffd260") + rect(1420, 500, 44, 40, "#ffd260") + rect(1296, 530, 40, 46, "#4a3424")
    for cx in (1280, 1400):
        b += path(f"M{cx-20} 690 L{cx-20} 650 L{cx+20} 650 L{cx+20} 690", "none", "#b89a6a", 6)
        b += rect(cx - 26, 680, 52, 8, "#b89a6a", 3) + rect(cx - 24, 688, 6, 40, "#b89a6a") + rect(cx + 18, 688, 6, 40, "#b89a6a")
    return b


# ---------------------------------------------------------------- 1209: the lions watch the rhinoceros
def b12_lions_rhino():
    b = vgrad(0, 0, W, 430, "#f6e6bc", "#f8d890", "#f2c888")
    b += glow(900, 120, 420, "#fff6d6", .5)
    b += _b12_poly([(0, 350), (240, 300), (520, 340), (820, 300), (1100, 336), (1380, 292), (1600, 330), (1600, 430), (0, 430)], "#8a9ab8")
    b += _b12_poly([(0, 380), (300, 352), (640, 384), (1000, 356), (1400, 386), (1600, 362), (1600, 430), (0, 430)], "#a8b2c8")
    # the dry veld
    b += rect(0, 420, W, 480, "#c8a050") + vgrad(0, 420, W, 480, "#d8b464", "#b08440")
    r = R(11)
    for _ in range(14):
        b += ell(r.uniform(0, W), r.uniform(440, 900), r.uniform(60, 140), r.uniform(8, 16), "#a8603a", op(.3))
    b += tufts(12, 440, 900, 240, "#8a7040")
    for x, y in ((120, 620), (300, 760), (640, 700), (860, 620), (1500, 780), (1420, 640)):
        b += _b12_bush(x, y, 1.0 + (y - 600) / 600)
    # the flat-topped acacia on the right, and its shade
    b += ell(1180, 572, 280, 30, "#6a4a20", op(.35))
    b += path("M1176 572 Q1186 470 1196 380 L1206 380 Q1200 470 1192 572 Z", "#5a3c24")
    b += _b12_stroke([(1196, 470), (1150, 430), (1120, 410)], "#5a3c24", 7) + _b12_stroke([(1200, 440), (1250, 420)], "#5a3c24", 6)
    b += ell(1200, 352, 220, 24, "#5a6a3a") + ell(1120, 366, 110, 14, "#6a7a44") + ell(1290, 362, 110, 14, "#6a7a44")
    # two lions lying in the shade, heads raised, watching
    b += _b12_lion(1080, 586, 1.0, 1, "#c8904a", "#8a5a2a")
    b += _b12_lion(1280, 600, .9, -1, "#d09a56", "#9a6a34")
    # the rhinoceros running away to the left, a cloud of dust behind it
    for x, y, rr, o in ((560, 526, 40, .30), (620, 520, 34, .24), (680, 512, 28, .18), (720, 506, 22, .14)):
        b += circ(x, y, rr, "#b88a5a", op(o))
    b += _b12_rhino(440, 630, 1.0, 1)
    # a hawk in the pale sky
    b += _b12_stroke([(980, 140), (1000, 124), (1020, 140)], INK, 4) + _b12_stroke([(1020, 140), (1040, 124), (1060, 140)], INK, 4)
    return b


# ---------------------------------------------------------------- 1212: the wall of mountains
def b12_mountain_wall():
    b = vgrad(0, 0, W, 560, "#d8e6ee", "#f4f0e4")
    r = R(5)
    back = [(x, 90 + r.uniform(-50, 60)) for x in range(-60, 1700, 60)]
    b += _b12_poly([(-60, 560)] + back + [(1700, 560)], "#6a5e6e")
    r = R(6)
    mid = [(x, 170 + r.uniform(-60, 60)) for x in range(-60, 1700, 90)]
    b += _b12_poly([(-60, 560)] + mid + [(1700, 560)], "#7a6a70")
    # purple shadow faces on the right of some peaks
    for i in range(0, len(mid) - 1, 2):
        x0, y0 = mid[i]
        x1, y1 = mid[i + 1]
        b += _b12_poly([(x0, y0), (x1, y1), (x1 - 20, 560), (x0 + 30, 560)], "#4a3a54", op(.35))
    r = R(7)
    front = [(x, 260 + r.uniform(-30, 40)) for x in range(-60, 1700, 130)]
    b += _b12_poly([(-60, 600)] + front + [(1700, 600)], "#5a4a52")
    # the rounded green Groenberg on the left
    b += path("M-40 520 C120 380 300 360 470 410 C560 440 600 520 620 560 L-40 560 Z", "#6a8a5a")
    b += path("M-40 540 C100 470 260 450 380 480 C300 520 160 540 -40 560 Z", "#4a6a40", None, 0, op(.6))
    # the scrub at the foot of the mountains
    b += rect(0, 560, W, 340, "#9aa888") + vgrad(0, 560, W, 340, "#a8b490", "#7a8a68")
    b += tufts(14, 580, 880, 150, "#5a7050")
    r = R(15)
    for _ in range(90):
        x, y = r.uniform(0, W), r.uniform(570, 900)
        b += line(x, y, x + r.uniform(8, 16), y - r.uniform(6, 12), "#c0c8a8", 2, op(f"{r.uniform(.3, .6):.2f}"))
    # the fresh pale road, looping up the flank out of sight
    road = [(800, H), (760, 800), (840, 720), (640, 660), (880, 610), (700, 566), (800, 530), (760, 500)]
    b += _b12_stroke(road, "#e6dccb", 11) + _b12_stroke(road, "#f8f2e4", 4, op(.6))
    # cool light from the right
    b += _b12_poly([(1600, 0), (1200, 0), (1000, 560), (1600, 560)], "#ffffff", op(.08))
    return b


# ---------------------------------------------------------------- 1216: the gorge closes in
def b12_gorge():
    b = vgrad(0, 0, W, 130, "#dce8f0", "#a8c0d8")
    # the black walls of rock on both sides, closing in
    b += _b12_poly([(0, 0), (560, 0), (600, 150), (520, 300), (610, 440), (560, 620), (640, 760), (620, 900), (0, 900)], "#2a2a34")
    b += _b12_poly([(1600, 0), (1040, 0), (1000, 160), (1100, 300), (1020, 470), (1080, 600), (980, 760), (1000, 900), (1600, 900)], "#34343e")
    # the gap between them: deep shadow
    b += _b12_poly([(560, 0), (1040, 0), (1000, 160), (1100, 300), (1020, 470), (1080, 600), (980, 760), (1000, 900), (620, 900), (640, 760), (560, 620), (610, 440), (520, 300), (600, 150)], "#1c1e28")
    # the rock faces, slate and charcoal lines
    for x0, y0, x1, y1 in ((20, 40, 300, 380), (40, 420, 280, 820), (1300, 60, 1560, 380), (1320, 420, 1580, 840)):
        b += line(x0, y0, x1, y1, "#4a4a58", 3, op(.5))
    r = R(17)
    for _ in range(12):
        x, y = r.uniform(20, 500), r.uniform(60, 700)
        b += _b12_stroke([(x, y), (x + r.uniform(20, 60), y + r.uniform(40, 90))], "#60606c", 2, op(.4))
    # giant broken boulders hanging on the slopes, like fallen towers
    for x, y, w, h, c in ((140, 150, 170, 110, "#4a4850"), (330, 300, 140, 170, "#5a5860"), (120, 540, 200, 130, "#44444e"),
                          (380, 690, 170, 90, "#56565e"), (1260, 230, 180, 140, "#50505a"), (1400, 520, 150, 180, "#44444e")):
        b += _b12_boulder(x, y, w, h, c)
    # a rock balanced on one corner above the abyss
    b += _b12_poly([(900, 380), (950, 300), (1010, 330), (980, 396)], "#5e5e68")
    b += _b12_poly([(890, 390), (960, 384), (975, 398), (900, 398)], "#3a3a44")
    # the deep ravine with the muddy torrent
    b += vgrad(0, 760, W, 140, "#2a2e34", "#1c1e24")
    b += _b12_stroke([(0, 860), (240, 840), (420, 878), (640, 846), (900, 872), (1200, 840), (1600, 866)], "#b89a4a", 16)
    b += _b12_stroke([(0, 860), (240, 840), (420, 878), (640, 846), (900, 872), (1200, 840), (1600, 866)], "#d8ba70", 4, op(.5))
    for x, y, rr in ((180, 806, 16), (520, 800, 12), (760, 812, 18), (1100, 800, 14), (1420, 836, 16)):
        b += ell(x, y, rr, rr * .7, "#6a6a70")
    # the narrow road with kerb stones along its outer edge, winding along the rim
    b += _b12_poly([(40, H), (320, H), (480, 740), (420, 728), (180, 820)], "#b8b4aa")
    b += _b12_stroke([(60, 900), (300, 900), (440, 748)], "#d8d4c8", 3, op(.7))
    for i in range(10):
        t = i / 10
        x = 40 + t * 120 + t * 300 * t
        y = H - t * 130
        b += rect(x, y, 16, 10, "#8a8680")
    return b


# ---------------------------------------------------------------- 1218: the stone bridge and the cascade
def b12_stone_bridge():
    b = vgrad(0, 0, W, 480, "#7fb8e0", "#bfe0f0", "#e4f2ee")
    # the cliffs on both sides of the cleft
    b += _b12_poly([(0, 0), (400, 0), (390, 300), (420, 520), (380, 900), (0, 900)], "#7a6a58")
    b += _b12_poly([(1600, 0), (1190, 0), (1210, 280), (1180, 500), (1230, 900), (1600, 900)], "#6a5a4a")
    # sunlight down the cleft
    b += _b12_poly([(560, 0), (1040, 0), (1080, 900), (520, 900)], "#ffe6a0", op(.14))
    # the sandstone strata of the cliffs
    for y in range(60, 900, 70):
        b += _b12_stroke([(0, y), (380, y + 12)], "#9a8a70", 3, op(.5)) + _b12_stroke([(1220, y + 10), (1600, y)], "#8a7a64", 3, op(.5))
    # powder-blast marks on the rock
    for x, y in ((1260, 200), (1290, 230), (1300, 260), (300, 150)):
        b += path(f"M{x} {y} q14 -8 26 4", "none", "#2a2018", 3, op(.6))
    # the stone bridge: a deck and a masonry wall going down into the ravine
    b += rect(360, 470, 880, 36, "#d8c498", 4)
    b += rect(380, 506, 840, 254, "#c8b088")
    for row, y in enumerate(range(506, 760, 32)):
        off = 0 if row % 2 == 0 else 60
        b += _b12_stroke([(380, y), (1220, y)], "#8a7050", 3)
        for x in range(380 + off, 1220, 120):
            b += _b12_stroke([(x, y), (x, y + 32)], "#8a7050", 3)
    b += rect(360, 466, 880, 6, "#f0e4c4", 0, op(.7))
    b += rect(360, 500, 880, 10, "#a89070", 0, op(.5))
    # the masonry on the cliffs of the ravine
    b += rect(340, 470, 40, 300, "#b8a078") + rect(1220, 470, 40, 300, "#b8a078")
    # the ravine bottom with grass and bushes
    b += _b12_poly([(0, 760), (1600, 760), (1600, 900), (0, 900)], "#4a6a38")
    b += vgrad(0, 760, W, 140, "#5a7a40", "#2a4a28")
    b += tufts(18, 770, 880, 120, "#8ab060")
    b += _b12_bush(180, 800, 1.2, "#3a6a3a") + _b12_bush(1400, 800, 1.1, "#3a6a3a") + _b12_bush(700, 790, .9, "#4a7a40")
    b += _b12_stroke([(520, 900), (640, 820), (760, 900)], "#6a8a58", 14, op(.5))
    # the small waterfall to the left, in its green ravine
    b += _b12_poly([(80, 0), (320, 0), (300, 700), (120, 700)], "#2e5a3a", op(.6))
    b += _b12_stroke([(190, 40), (210, 160), (160, 260), (230, 380), (200, 500), (250, 620), (250, 680)], "#e0f0f8", 12, op(.85))
    b += _b12_stroke([(190, 40), (210, 160), (160, 260), (230, 380), (200, 500), (250, 620), (250, 680)], "#ffffff", 4, op(.6))
    b += ell(252, 700, 60, 16, "#d8f0f8", op(.7))
    # ferns and bright flowers on the slopes
    r = R(20)
    for _ in range(40):
        x, y = r.uniform(80, 320), r.uniform(500, 760)
        b += ell(x, y, 12, 5, "#4a9a4a", op(.9))
    for _ in range(26):
        x, y = r.uniform(60, 380), r.uniform(120, 880)
        b += circ(x, y, 3, r.choice(["#e86a8a", "#f0d050", "#ffffff"]))
    # dry stone retaining walls
    for x in range(40, 320, 64):
        b += rect(x, 740, 56, 22, "#9a8a70", 2) + rect(x + 6, 716, 44, 22, "#a89a80", 2)
    # the lizard in many colours, sunning itself in the foreground
    b += ell(1340, 830, 50, 14, "#3aa070") + ell(1340, 830, 46, 9, "#b8d040", op(.6))
    b += circ(1388, 818, 16, "#3aa070") + circ(1394, 814, 3, INK) + _b12_stroke([(1292, 824), (1250, 806), (1200, 812)], "#3aa070", 10)
    b += _b12_stroke([(1320, 846), (1300, 874)], "#2a8060", 4) + _b12_stroke([(1360, 846), (1376, 874)], "#2a8060", 4)
    return b

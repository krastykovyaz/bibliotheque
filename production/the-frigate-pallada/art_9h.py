#!/usr/bin/env python3
"""The Frigate Pallada, block 9 (IV.59-101: South Africa, the Cape and the Kat River): the illustrations WITHOUT people (art_9.py imports this module as H9)."""
import math
from fp_common import *


# ---------------------------------------------------------------- common helpers
def _b9_stars(seed, n, h):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, h), r.uniform(1, 2.6), "#fff8e8", op(f"{r.uniform(.4, 1):.2f}")) for _ in range(n))


def _b9_wave(x0, x1, base, amp, col):
    """A row of rolling sea arches from x0 to x1 (filled down to the bottom of the picture)."""
    n = max(2, int((x1 - x0) / 180))
    st = (x1 - x0) / n
    d = f"M{x0:.0f} {base + amp:.0f} "
    for i in range(n):
        xa = x0 + i * st
        d += f"Q{xa + st * .5:.0f} {base - amp:.0f} {xa + st:.0f} {base + amp * .2:.0f} "
    d += f"L{x1:.0f} {base + amp + 90:.0f} L{x0:.0f} {base + amp + 90:.0f} Z"
    return path(d, col)


def _b9_crest(x0, x1, base, amp, col="#f2f6f4", o=.85, sw=8):
    """White foam along the crests of _b9_wave."""
    n = max(2, int((x1 - x0) / 180))
    st = (x1 - x0) / n
    return "".join(path(f"M{x0 + i * st + st * .3:.0f} {base - amp * .45:.0f} Q{x0 + i * st + st * .5:.0f} {base - amp * 1.02:.0f} "
                        f"{x0 + i * st + st * .78:.0f} {base - amp * .3:.0f}", "none", col, sw, op(o)) for i in range(n))


def _b9_bush(x, y, s=1.0, cols=("#4f7a3e", "#6a9a4e", "#3e6234")):
    """A big juicy roadside bush, base at (x, y)."""
    r = R(int(x * 7 + y))
    b = "".join(ell(r.uniform(-48, 48), r.uniform(-44, -6), r.uniform(18, 34), r.uniform(14, 26), r.choice(cols)) for _ in range(9))
    return g(b, x, y, s)


def _b9_aloe(x, y, s=1.0, col="#6e8a4a"):
    """An aloe: a rosette of thick curved leaves standing on (x, y)."""
    b = ""
    for a in (-70, -40, -12, 16, 44, 72):
        ra = math.radians(a)
        dx, dy = math.sin(ra) * 62, -math.cos(ra) * 62
        b += path(f"M0 0 Q{dx * .3:.0f} {dy * .5 - 14:.0f} {dx:.0f} {dy:.0f}", "none", col, 9)
    return g(b, x, y, s)


def _b9_tuft(x, y, s=1.0, col="#a89466"):
    """A small tuft of dry grass."""
    return g("".join(path(f"M{d * 1.6:.0f} 0 q{d * .6:.0f} -18 {d:.0f} {-24 - abs(d) * .4:.0f}", "none", col, 3) for d in (-12, -5, 3, 10)), x, y, s)


def _b9_scrub(x, base, h, col="#5a4a2a"):
    """A thorny bush of the dry Karoo: thin arching branches fanning out from one root."""
    b = ""
    for k, a in enumerate((-60, -35, -10, 15, 40, 62)):
        ra = math.radians(a)
        dx, dy = math.sin(ra) * h * .9, -math.cos(ra) * h
        b += path(f"M{x} {base} Q{x + dx * .2:.0f} {base + dy * .5:.0f} {x + dx:.0f} {base + dy:.0f}", "none", col, 3)
    return b


def _b9_thatch_house(x, y, s=1.0, wall_="#f2efe6", thatch="#b89a5a"):
    """A small white house with a thatched roof, base at (x, y)."""
    b = rect(-60, -70, 120, 70, wall_) + path("M-74 -66 L0 -118 L74 -66 Z", thatch) + path("M-74 -66 L0 -118 L74 -66", "none", "#8a6a3a", 3)
    b += rect(-14, -40, 26, 40, "#4a3024") + rect(26, -48, 22, 20, "#4a4450")
    return g(b, x, y, s)


# ---------------------------------------------------------------- 903: the hunters' halting place at noon (India)
def b9_indian_hunt_noon():
    b = vgrad(0, 0, W, 560, "#8cb6d2", "#d8e4e8", "#f0e6cc")
    b += glow(1280, 150, 320, "#fff8e0", .8) + circ(1280, 150, 56, "#fffbe8")
    # heat haze over the plain and purple hills far away
    b += hill(470, "#8a7aa0", 11, 20, W, 560) + hill(500, "#6e5e88", 12, 14, W, 560)
    b += rect(0, 505, W, 40, "#f4ead0", 0, op(.35))
    # the plain: pale yellow-brown, baked
    b += vgrad(0, 520, W, 380, "#dcc088", "#b88a52", "#8a6238")
    r = R(5)
    for _ in range(18):
        x = r.uniform(0, W)
        b += _b9_scrub(x, r.uniform(560, 620), r.uniform(20, 36), "#8a7a4a")
    for _ in range(40):
        b += _b9_tuft(r.uniform(0, W), r.uniform(700, 890), r.uniform(.8, 1.4), "#b09a60")
    # the big banyan: pillar trunks and a wide canopy
    for tx in (360, 500, 640, 780, 920):
        b += rect(tx - 13, 390, 26, 310, "#4a3426") + ell(tx, 700, 30, 8, "#3a2820", op(.6))
    ca = []
    for _ in range(90):
        dx, dy = r.uniform(-440, 440), r.uniform(-130, 130)
        if (dx / 440) ** 2 + (dy / 130) ** 2 <= 1:
            ca.append(ell(640 + dx, 380 + dy, r.uniform(44, 84), r.uniform(28, 50), r.choice(["#3a5a2c", "#2e4a24", "#4a6a34", "#3f5f30"])))
    b += "".join(ca)
    for _ in range(26):
        x = r.uniform(230, 1050)
        b += line(x, 430, x + r.uniform(-6, 6), r.uniform(560, 630), "#5a4030", 4, op(.8))
    # violet shadow under the tree
    b += ell(640, 712, 540, 70, "#3a2a48", op(.42)) + ell(640, 716, 300, 36, "#2a1c36", op(.35))
    # the camp table with a white cloth
    b += table(640, 650, 330, 150, cloth="#f6f2e6")
    for x, col in ((540, "#2a4a2a"), (575, "#3a5a32"), (606, "#1f3a20")):
        b += rect(x - 9, 560, 18, 90, col, 4) + rect(x - 4, 540, 8, 22, col)
    for x in (680, 716):
        b += rect(x - 9, 572, 18, 78, "#4a6a3a", 4) + rect(x - 4, 552, 8, 22, "#4a6a3a")
    b += rect(752, 580, 24, 70, "#b89a4a", 5) + rect(754, 566, 20, 16, "#b89a4a")
    b += rect(600, 616, 24, 36, "#c8c4b8", 3) + ell(612, 616, 12, 3, "#8a867c")  # tin mug
    b += rect(470, 630, 26, 26, "#c8c4b8", 3) + ell(483, 630, 13, 3, "#8a867c")
    b += ell(672, 636, 28, 20, "#4a4a50") + path("M700 630 Q722 610 730 606", "none", "#4a4a50", 7) + circ(672, 610, 5, "#3a3a40")  # kettle
    b += ell(500, 638, 22, 17, "#8a5a3a") + circ(500, 618, 5, "#6a4a2a") + path("M520 634 Q534 626 540 616", "none", "#8a5a3a", 5)  # teapot
    b += rect(738, 596, 18, 40, "#b8a060", 4)  # spirits bottle
    # bucket of bottles on the ground in the shade
    b += path("M780 760 L840 760 L832 830 L788 830 Z", "#6a5a3a") + rect(792, 710, 10, 56, "#2a4a2a", 3) + rect(810, 716, 10, 50, "#3a5a30", 3) + rect(826, 706, 10, 60, "#2a4a2a", 3)
    # empty bottles on their sides and the bottles on the table
    b += g(rect(-34, -9, 68, 18, "#2a4a2a", 8) + rect(-42, -7, 10, 12, "#2a4a2a"), 880, 800, 1.0, 1)
    b += g(rect(-34, -9, 68, 18, "#4a3420", 8) + rect(-42, -7, 10, 12, "#4a3420"), 960, 790, 1.0, 1)
    # the hunting gun leaning against the trunk, the pith helmet and the riding crops on the grass
    b += line(370, 700, 420, 420, "#2a2420", 9) + path("M408 430 L440 416 L444 428 L414 446 Z", "#3a2a1c")
    b += ell(1010, 800, 36, 14, "#e8dcb8") + path("M976 796 Q1010 740 1044 796 Z", "#e8dcb8") + line(1010, 790, 1010, 800, "#b8a880", 2)
    b += line(930, 830, 1060, 818, "#3a2a20", 5) + circ(1060, 818, 6, "#3a2a20") + line(930, 840, 1040, 836, "#3a2a20", 4, op(.9))
    # two saddled horses tied in the shade, and the hound lying panting
    b += horse(260, 780, .56, 1, "#6a3c24") + horse(1290, 770, .54, -1, "#4a3020")
    b += ell(1140, 818, 78, 22, "#a8804e") + ell(1202, 800, 30, 22, "#a8804e") + path("M1080 812 Q1040 790 1060 770", "none", "#a8804e", 8)
    b += ell(1222, 792, 9, 6, "#3a2820")
    return b


# ---------------------------------------------------------------- 908: the wet road out of Cape Town
def b9_road_table_mountain():
    b = vgrad(0, 0, W, 600, "#7f8a92", "#b0b9bf", "#d6dcd8")
    b += glow(1300, 560, 420, "#f4f4ea", .45)
    # the bay on the right: grey-blue water, a few far ships
    b += rect(0, 500, W, 100, "#6f8fa0") + vgrad(0, 500, W, 100, "#8ca4ae", "#4e6e80")
    b += distant_ship(1420, 530, .3) + distant_ship(1240, 528, .22)
    # Devil's Peak, jagged, at the left
    b += path("M-20 560 L-20 330 L60 262 L120 300 L170 196 L226 300 L268 560 Z", "#5d6260")
    b += path("M170 196 L226 300 L200 420 L150 330 Z", "#4a4e4e", e=op(.6))
    # Table Mountain, flat-topped, with its tablecloth of cloud
    b += path("M240 560 L240 250 C240 232 260 226 290 224 L700 218 C740 218 760 232 770 260 L790 560 Z", "#6e6a60")
    b += path("M440 560 L470 300 L700 224 L790 560 Z", "#5a564e", e=op(.5))
    b += path("M240 560 L240 430 C300 420 380 440 430 470 L520 520 L790 560 Z", "#56683e", e=op(.9))
    b += ell(500, 210, 230, 24, "#f4f6f8", op(.92)) + ell(370, 226, 130, 16, "#ffffff", op(.8)) + ell(660, 214, 120, 14, "#ffffff", op(.85))
    # the meadow and the shore
    b += path("M0 600 C300 560 700 560 900 575 C1100 588 1300 585 1600 590 L1600 900 L0 900 Z", "#7d8c52")
    b += path("M0 640 C400 620 700 612 1000 620 C1200 626 1400 630 1600 640 L1600 660 C1400 650 1200 646 1000 640 C700 632 400 640 0 662 Z", "#6a7a46", e=op(.7))
    # the white domed observatory on the meadow by the bay
    b += rect(940, 548, 84, 40, "#f4f2ea") + path("M940 548 A42 42 0 0 1 1024 548 Z", "#ffffff") + rect(978, 528, 6, 20, "#c8c4b8")
    b += rect(1010, 540, 4, 40, "#c8c4b8", 0, op(.7))
    # far Cape houses, white-washed
    for x, y in ((1180, 540), (1262, 548), (1330, 536)):
        b += rect(x, y, 40, 26, "#f2efe6") + path(f"M{x-6} {y} L{x+20} {y-16} L{x+46} {y} Z", "#8a5a48")
    # the road: reddish-brown, wet, running from the lower left into the distance
    b += path("M-10 700 C300 640 600 610 880 596 L900 602 C640 622 380 662 220 900 L-10 900 Z", "#9a6446")
    b += path("M-10 716 C300 660 600 630 880 604", "none", "#b48060", 4, op(.6))
    for x, y, rx in ((180, 790, 60), (420, 720, 36), (640, 648, 22), (80, 860, 44)):
        b += ell(x, y, rx, rx * .14, "#8fa8b4", op(.85)) + ell(x - rx * .3, y - 1, rx * .4, 2, "#e8f2f6", op(.6))
    # roadside: juicy bushes, aloes, brooms of dry grass
    for x, y, s in ((50, 780, 1.3), (290, 700, 1.0), (560, 610, .9), (1010, 630, .8), (1400, 610, .6)):
        b += _b9_bush(x, y, s)
    for x, y, s in ((120, 860, 1.2), (400, 648, .8), (720, 596, .6), (1100, 610, .7)):
        b += _b9_aloe(x, y, s)
    r = R(8)
    for _ in range(14):
        b += _b9_tuft(r.uniform(0, 1600), r.uniform(560, 890), r.uniform(.8, 1.3), "#a09060")
    # the drizzle and the low grey light
    b += rain(31, 170, .34, "#e6ecf0")
    return b


# ---------------------------------------------------------------- 909: the Cape Colony from a height
def b9_colony_panorama():
    b = vgrad(0, 0, W, 560, "#4f8ad0", "#8fb8e0", "#e6eee8")
    b += glow(1200, 300, 500, "#fff4d0", .5)
    for x, y, s in ((300, 180, 1.1), (820, 120, 1.3), (1320, 210, .95), (1010, 280, .7), (120, 330, .6)):
        b += cloud(x, y, s, "#ffffff", .92)
    # Table Mountain far to the left, flat-topped, bluish
    b += path("M-20 540 L-20 300 L40 292 L60 276 L250 272 L280 298 L300 540 Z", "#7d8ca6")
    # blue-lilac ranks of mountains on the right, one behind another
    b += path("M700 560 C800 470 880 420 960 430 C1040 390 1120 350 1220 380 C1320 330 1420 370 1600 330 L1600 560 Z", "#8a98b8")
    b += path("M860 560 C940 500 1000 480 1080 490 C1160 460 1240 440 1340 470 C1420 440 1520 470 1600 450 L1600 560 Z", "#6e7ea4")
    b += path("M1040 560 C1120 520 1200 512 1280 530 C1360 512 1460 520 1600 506 L1600 560 Z", "#5a6a92")
    # the wide plain with a thin winding river
    b += vgrad(0, 540, W, 160, "#c8b27a", "#a0944e")
    b += path("M0 548 C200 530 500 532 800 546 L1600 560 L1600 556 C1200 546 900 530 0 540 Z", "#8a9a5c", e=op(.5))
    b += path("M260 700 C360 650 460 640 560 628 C660 616 720 610 800 590 C880 572 960 566 1040 568", "none", "#7fb0c8", 10)
    b += path("M260 700 C360 650 460 640 560 628 C660 616 720 610 800 590 C880 572 960 566 1040 568", "none", "#bfe0ea", 3, op(.7))
    # green fields in patches
    for x, y, rx, ry, col in ((560, 640, 80, 18, "#7e9a52"), (900, 600, 60, 12, "#8aa460"), (1180, 560, 70, 12, "#6e8c4c"), (400, 596, 50, 10, "#6e8c4c"), (1400, 620, 90, 18, "#76964e")):
        b += ell(x, y, rx, ry, col, op(.9))
    # white gabled farmhouses with dark oaks
    for x, y, s in ((600, 592, .42), (760, 622, .5), (1110, 548, .34)):
        b += house(x, y, s, wall_="#f2efe6", roof="#6a4a3a")
        b += tree(x + 150 * s, y + 6, 190 * s, "#2e2018", ("#2f4a2a", "#3a5a30", "#26401e"), seed=int(x))
    # a far town on the bay, left
    b += "".join(rect(x, 548 - h, w, h, "#e8e2d2") for x, w, h in ((70, 30, 26), (104, 22, 18), (132, 36, 30), (174, 26, 20), (206, 40, 24)))
    b += path("M60 548 L120 518 L180 548 Z", "#9a5a48", e=op(.85))
    # foreground: sun-burnt hills, protea bushes, aloes, long shadows
    b += rect(0, 620, W, H - 620, "#9a6a3a")
    b += hill(700, "#b08a52", 21, 40, W, H) + hill(790, "#9a6a3a", 22, 30, W, H) + hill(850, "#7a6a3a", 23, 24, W, H)
    for x, y, s in ((140, 720, 1.3), (460, 760, 1.6), (980, 790, 1.4), (1300, 730, 1.2), (1520, 840, 1.5)):
        b += g("".join(ell(d, -22 - abs(d) * .15, 30, 24, "#b8604a" if d % 3 else "#c8785a") for d in (-38, -14, 10, 34)), x, y, s)
    for x, y, s in ((60, 830, 1.2), (760, 860, 1.0), (1180, 850, 1.1)):
        b += _b9_aloe(x, y, s, "#6a7c44")
    b += rect(0, 0, W, H, "#e8a048", 0, op(.08))
    return b


# ---------------------------------------------------------------- 910: the burnt veld and the lonely farm
def b9_burnt_veld():
    b = vgrad(0, 0, W, 450, "#d8cdb8", "#ece2cc", "#f4ead4")
    b += glow(1250, 120, 360, "#fff6d8", .85) + circ(1250, 120, 58, "#fffae8")
    # violet and brown rocky mountains behind, pale hot sky
    b += path("M-20 430 L-20 300 L120 230 L220 280 L380 200 L520 300 L640 250 L760 330 L900 280 L1060 350 L1200 300 L1400 340 L1600 290 L1600 430 Z", "#8a7a9a")
    b += path("M-20 430 L-20 350 L160 300 L300 340 L480 290 L640 360 L820 330 L1000 380 L1200 350 L1420 380 L1600 360 L1600 430 Z", "#6e5a6a")
    b += path("M300 340 L330 400 L280 430 Z M1200 350 L1230 420 L1180 430 Z", "#4a3e52", e=op(.6))
    # the plain: reddish-yellow, burnt
    b += vgrad(0, 430, W, 470, "#c8a070", "#b07a4e", "#8a5a3a")
    r = R(14)
    for _ in range(46):
        x, y = r.uniform(0, W), r.uniform(460, 620)
        b += _b9_scrub(x, y, r.uniform(16, 34), "#7a6a3a")
    for _ in range(60):
        b += line(r.uniform(0, W), r.uniform(440, 620), r.uniform(0, W), r.uniform(440, 620), "#6a4a2a", 2, op(f"{r.uniform(.2, .5):.2f}"))
    # the farmhouse with thatch, a few dark trees and a green strip of irrigation
    b += ell(870, 528, 130, 16, "#6a8a48", op(.9)) + ell(870, 530, 80, 9, "#88a85c", op(.8))
    b += tree(790, 520, 110, "#2e2018", ("#34502e", "#3f5e34", "#2a4424"), seed=3) + tree(930, 514, 90, "#2e2018", ("#34502e", "#3f5e34", "#2a4424"), seed=4)
    b += _b9_thatch_house(860, 540, .8, wall_="#f4f0e4", thatch="#c4a46a")
    # the thin plume of smoke from its chimney
    b += path("M906 470 C890 440 930 410 914 378 C902 350 936 326 922 292", "none", "#e0dad0", 9, op(.6))
    b += path("M906 470 C890 440 930 410 914 378 C902 350 936 326 922 292", "none", "#f8f4ec", 3, op(.8))
    # foreground: cracked ground, a dry gully, granite boulders
    b += path("M0 780 C300 760 520 790 760 810 C960 826 1200 800 1600 790 L1600 900 L0 900 Z", "#b88a5a")
    b += path("M0 830 C260 812 420 836 620 860 C840 884 1060 850 1600 846 L1600 900 L0 900 Z", "#8a5e3a")
    b += path("M1100 900 C1160 870 1260 862 1340 880 C1400 894 1440 900 1480 900 Z", "#6a4a2c")
    for _ in range(28):
        x, y = r.uniform(0, 1600), r.uniform(790, 900)
        l = r.uniform(30, 90)
        b += line(x, y, x + l, y + r.uniform(-8, 8), "#5a3c22", 2, op(f"{r.uniform(.4, .8):.2f}"))
    for x, y, rx, col in ((420, 860, 60, "#7d6a5e"), (1420, 830, 80, "#8a7a6a"), (1200, 890, 46, "#6e5e54")):
        b += ell(x, y, rx, rx * .55, col) + ell(x - rx * .25, y - rx * .2, rx * .42, rx * .18, "#a09080", op(.6))
    # a rough fence of thorny branches and a lone wagon wheel half sunk in the soil
    for x in range(40, 380, 46):
        b += line(x, 700, x + 6, 610, "#4a3a22", 4) + line(x + 6, 640, x + 22, 620, "#4a3a22", 2)
    b += line(20, 650, 400, 630, "#5a4628", 5) + line(20, 690, 400, 672, "#5a4628", 5)
    wx, wy = 1000, 760
    b += circ(wx, wy, 100, "none", 'stroke="#4a3018" stroke-width="16"')
    for a in range(0, 360, 45):
        ra = math.radians(a)
        b += line(wx, wy, wx + math.cos(ra) * 92, wy + math.sin(ra) * 92, "#5a3c20", 6)
    b += circ(wx, wy, 12, "#4a3018")
    b += ell(wx, wy + 92, 140, 34, "#a0704a") + ell(wx, wy + 84, 120, 22, "#b88a5a", op(.8))
    return b


# ---------------------------------------------------------------- 913: the Portuguese caravel at the Cape of Storms
def _b9_caravel(x, y, s=1.0):
    b = path("M-120 -22 L120 -22 L86 22 L-96 22 Z", "#2a1e18") + path("M-120 -22 L-138 -66 L-100 -56 Z", "#2a1e18")
    b += line(-100, -24, 100, -24, "#8a6a40", 2, op(.6))
    b += line(0, -22, 0, -300, "#3a2a1c", 6) + line(-96, -22, -96, -230, "#3a2a1c", 5)
    b += rect(-92, -252, 184, 8, "#4a3a2a") + rect(-80, -250, 160, 120, "#f1e8d4", 2)
    b += rect(-7, -250, 14, 120, "#b8282e") + rect(-80, -200, 160, 12, "#b8282e")
    b += path("M-96 -226 L-96 -40 L-168 -112 Z", "#e6dccb") + path("M-96 -226 L-96 -40", "none", "#4a3a2a", 3)
    b += line(-4, -300, 14, -300, "#3a2a1c", 3)
    return g(b, x, y, s)


def b9_diaz_caravel():
    b = vgrad(0, 0, W, 520, "#2a2e3c", "#4e5262", "#8a7a6a")
    # low violet storm clouds and a break of warm light at the left horizon
    for x, y, rx, col in ((240, 90, 260, "#3a3450"), (900, 60, 320, "#2e2a40"), (1400, 130, 260, "#4a4058"), (600, 200, 280, "#3e3a50")):
        b += ell(x, y, rx, 46, col, op(.8))
    b += rect(0, 452, 620, 24, "#e8b060", 0, op(.5)) + glow(120, 470, 420, "#f0c070", .7)
    # the bare steep cape of black-brown rock and the rounded mountain
    b += path("M0 560 L0 420 C120 380 200 300 300 230 C360 280 380 380 430 470 L470 560 Z", "#1f1a1a")
    b += path("M700 560 C740 430 820 360 900 340 C980 360 1040 440 1080 560 Z", "#2e2622")
    b += path("M300 230 C360 280 380 380 430 470 L440 560 L330 560 C340 420 320 300 300 230 Z", "#2a2220", e=op(.8))
    # the sea: dark green-grey, rolling, with a faint gold on the crests
    b += vgrad(0, 500, W, 400, "#2d4a4a", "#1a3436", "#0e1e26")
    b += _b9_wave(-100, 900, 560, 50, "#26403e") + _b9_crest(-100, 900, 560, 50, "#d8e4e0", .7, 6)
    b += _b9_wave(-200, 1800, 620, 80, "#1e3634") + _b9_crest(-200, 1800, 620, 80, "#eef4f2", .85, 10)
    b += _b9_wave(-200, 1800, 740, 90, "#152a2a") + _b9_crest(-200, 1800, 740, 90, "#f2f6f4", .9, 12)
    b += _b9_wave(-200, 1800, 800, 100, "#10222a") + _b9_crest(-200, 1800, 800, 100, "#f6f9f8", .85, 12)
    r = R(21)
    for _ in range(40):
        x, y = r.uniform(0, W), r.uniform(520, 820)
        b += ell(x, y, r.uniform(8, 22), 2.2, "#f4d07a", op(f"{r.uniform(.2, .5):.2f}"))
    # the caravel at the middle right, heeled over, flying spray
    b += f'<g transform="rotate(-6 1120 640)">{g(_b9_caravel(0, 0, 1.0), 1120, 640, 1.0, 1)}</g>'
    r = R(33)
    for _ in range(50):
        x, y = r.uniform(1010, 1220), r.uniform(560, 660)
        b += circ(x, y, r.uniform(2, 7), "#f2f6f4", op(f"{r.uniform(.4, .9):.2f}"))
    return b


# ---------------------------------------------------------------- 914: the Dutch ship and the first fort, 1652
def b9_dutch_fort_1652():
    b = vgrad(0, 0, W, 640, "#f0d8a6", "#f6e6c4", "#f8d0c0")
    # Table Mountain with a soft cloud trailing over its top, Lion's Head at the side
    b += path("M250 640 L250 270 C250 252 270 246 300 244 L700 238 L1000 240 L1040 262 L1040 640 Z", "#7a7e5e")
    b += path("M1040 640 C1060 520 1090 400 1110 340 C1130 316 1160 344 1184 430 L1200 640 Z", "#6a7050")
    b += path("M250 640 L250 420 C360 380 460 410 560 470 L640 640 Z", "#5e6a48", e=op(.8))
    b += ell(520, 240, 220, 22, "#ffffff", op(.85)) + ell(780, 236, 180, 16, "#fbfaf4", op(.7)) + ell(700, 252, 110, 10, "#ffffff", op(.6))
    b += cloud(300, 130, .8, "#f2c4c8", .8) + cloud(1280, 110, .9, "#f4cad0", .8) + cloud(820, 60, .6, "#f6d6d8", .7)
    # calm turquoise water
    b += vgrad(0, 640, W, 260, "#4ab0b4", "#2a8a96", "#1e6a7a")
    b += rect(0, 640, W, 4, "#8ad0cc", 0, op(.6))
    # the Dutch East India ship at anchor, high stern at the right
    ship = path("M-175 -36 L-130 14 L140 14 L172 -52 L200 -150 L150 -150 L140 -96 Z", "#4a2e22")
    ship += path("M-170 -26 L140 -22 L145 -14 L-168 -20 Z", "#d8b25a")
    ship += rect(150, -170, 62, 22, "#c9a24a") + rect(158, -160, 14, 10, "#2a2018") + rect(182, -160, 14, 10, "#2a2018")
    ship += rect(-30, -76, 4, 60, "#2a2018") + rect(60, -76, 4, 60, "#2a2018")
    ship += line(-4, -40, -4, -400, "#3a2a1c", 5) + line(-110, -40, -110, -380, "#3a2a1c", 5) + line(116, -40, 116, -340, "#3a2a1c", 5)
    for mx, top in ((-4, -400), (-110, -380), (116, -340)):
        for k in range(3):
            yy = top + 60 + k * 90
            ship += rect(mx - 40, yy, 80, 18, "#d8cfb8", 2) + rect(mx - 40, yy + 18, 80, 4, "#8a7a5a")
    ship += line(180, -150, 180, -270, "#3a2a1c", 3) + rect(182, -270, 40, 12, "#b82a2a") + rect(182, -258, 40, 12, "#f4f4f6") + rect(182, -246, 40, 12, "#2a4aa0")
    b += g(ship, 1140, 640, 1.0, 1)
    # the small rowing boat tied beside the hull
    b += g(path("M-40 0 L40 0 L30 12 L-30 12 Z", "#6a4a2c") + line(-34, -4, 34, -4, "#8a6a40", 2), 1020, 690, 1.0, 1)
    b += line(1020, 690, 1080, 650, "#c8b48a", 2)
    # the shore at the left: a half-built earthen star fort with timber stakes, barrels, a tent
    b += path("M0 560 C120 600 300 630 470 650 L470 900 L0 900 Z", "#b89868")
    b += path("M60 650 L140 600 L210 640 L300 604 L380 652 L330 700 L150 712 Z", "#c8a878")
    b += path("M60 650 L140 600 L210 640 L300 604 L380 652", "none", "#8a6a44", 6)
    for x in range(100, 370, 14):
        b += line(x, 600 + abs(x - 230) * .05, x, 640 + (x % 3) * 4, "#5a3e24", 5)
    b += rect(230, 668, 90, 12, "#8a6a44", 2) + rect(240, 652, 80, 12, "#9a7a54", 2)
    b += circ(300, 690, 16, "#7a5a3a") + rect(284, 690, 32, 20, "#6a4a2e", 2) + rect(284, 698, 32, 3, "#c8a878")
    b += path("M104 686 L134 634 L164 686 Z", "#f4f0e6") + path("M134 634 L134 686", "none", "#8a8070", 2)
    b += line(60, 630, 60, 478, "#3a2a1a", 5) + rect(62, 478, 44, 12, "#b82a2a") + rect(62, 490, 44, 12, "#f4f4f6") + rect(62, 502, 44, 12, "#2a4aa0")
    for x, y in ((18, 716), (410, 686)):
        b += _b9_thatch_house(x, y, .38, "#e8dcc4", "#a88a50")
    # the broken planks and barrels on the beach
    b += rect(400, 760, 110, 10, "#8a6a44", 2) + rect(410, 772, 100, 8, "#7a5a3a", 2)
    for bx, by in ((452, 800), (512, 806)):
        b += rect(bx - 22, by - 30, 44, 60, "#7a5a36", 8) + rect(bx - 22, by - 18, 44, 5, "#4a3420") + rect(bx - 22, by + 8, 44, 5, "#4a3420")
    return b


# ---------------------------------------------------------------- 920: the frontier outpost at dusk
def b9_frontier_outpost():
    b = sky_dusk(560) + _b9_stars(7, 40, 300)
    # distant rolling hills in layers, very far smoke on the ridge at the right
    b += hill(520, "#4a5a6e", 1, 24, W, H) + hill(560, "#34483e", 2, 22, W, H) + hill(620, "#2a3e30", 3, 18, W, H)
    b += path("M1380 560 C1400 500 1400 470 1420 430", "none", "#8a8a9a", 5, op(.5))
    b += path("M1420 560 C1446 490 1430 440 1452 380 C1462 350 1446 330 1460 300", "none", "#8a8a9a", 4, op(.4))
    # the green hill where the outpost stands, the Kat River below it
    b += path("M300 900 C360 720 560 660 760 668 C920 676 1000 770 1100 900 Z", "#4a6a3a")
    b += path("M0 780 C300 740 600 760 900 790 C1200 820 1400 800 1600 780 L1600 830 L0 830 Z", "#2e4a34")
    b += path("M-10 830 C300 800 700 820 1000 818 C1260 816 1450 830 1610 850", "none", "#5a7a8a", 14)
    b += path("M-10 830 C300 800 700 820 1000 818 C1260 816 1450 830 1610 850", "none", "#a8c8d4", 3, op(.55))
    # the campfire glow behind the palisade
    b += glow(820, 640, 220, "#ff9a3a", .75)
    # the palisade of timber stakes with the whitewashed low buildings inside
    b += rect(500, 600, 480, 8, "#3a2a1c") + rect(500, 690, 480, 8, "#3a2a1c")
    for x in range(506, 990, 16):
        top = 598 if (x // 16) % 3 else 586
        b += path(f"M{x} 700 L{x} {top} L{x + 7} {top - 10} L{x + 13} {top} L{x + 13} 700 Z", "#4a3420")
    b += rect(560, 640, 120, 60, "#e8e0cc") + path("M552 642 L620 606 L688 642 Z", "#3a3430")
    b += rect(700, 650, 96, 50, "#e8e0cc") + path("M692 652 L748 618 L804 652 Z", "#3a3430")
    b += rect(590, 660, 16, 18, "#ffd27a") + rect(630, 660, 16, 18, "#ffd27a") + rect(730, 664, 16, 18, "#ffd27a") + rect(768, 664, 16, 18, "#ffd27a")
    b += rect(620, 676, 14, 24, "#4a3420")
    # campfire in front of the huts, with flames
    b += ell(900, 698, 26, 6, "#3a2a1c") + path("M890 694 Q896 670 900 660 Q906 676 916 690 Z", "#ffb040") + path("M896 692 Q900 680 904 674 Q908 686 910 692 Z", "#fff0a0")
    # the flagpole with the British red, white and blue flag
    b += line(740, 600, 740, 452, "#2a2018", 5) + rect(742, 452, 60, 12, "#b82a2a") + rect(742, 464, 60, 12, "#f4f4f6") + rect(742, 476, 60, 12, "#2a4aa0")
    # a few thatched huts of the settlers round the outpost, with a few lit windows
    for x, y, s in ((1060, 760, .6), (1200, 730, .48), (1330, 752, .54)):
        b += _b9_thatch_house(x, y, s, "#e0d6bc", "#7a6040")
        b += rect(x - 4 * s, y - 40 * s, 14 * s, 14 * s, "#ffd27a")
    # a covered ox wagon parked outside the palisade
    b += rect(340, 760, 200, 26, "#6a4a2c") + rect(340, 752, 200, 10, "#8a6a40")
    b += path("M356 752 Q360 680 440 676 Q520 680 524 752 Z", "#eee6d2") + path("M356 752 Q360 680 440 676 Q520 680 524 752", "none", "#8a8070", 3)
    b += line(344, 786, 280, 810, "#4a3018", 6) + circ(440, 804, 34, "none", 'stroke="#3a2818" stroke-width="10"') + circ(440, 804, 6, "#3a2818")
    b += circ(536, 808, 30, "none", 'stroke="#3a2818" stroke-width="9"') + circ(536, 808, 5, "#3a2818")
    for x in range(430, 452, 6):
        b += line(x, 804, x + 1, 836, "#3a2818", 3)
    # two yoked oxen in front of the wagon, dark and low
    b += ell(210, 820, 52, 24, "#5a3a22") + ell(160, 806, 26, 20, "#6a4628") + line(236, 836, 232, 860, "#3a2818", 6) + line(190, 836, 186, 860, "#3a2818", 6)
    return b

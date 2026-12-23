#!/usr/bin/env python3
"""Cathedral Folk, block 4 (Haiku part): the no-people pictures 406, 407, 410, 414, 422. Each function returns the svg body (flat colour, 1600x900)."""
from leskov_common import *


def b4_birch(x, base, h, seed=1):
    """A white-trunked birch with a light, airy crown."""
    r = R(seed)
    b = path(f"M{x-7} {base} L{x-4} {base-h:.0f} L{x+4} {base-h:.0f} L{x+7} {base} Z", "#e6e0d2")
    for t in (.15, .35, .55, .75):
        b += line(x - 2, base - h * t, x + 3, base - h * t + 12, "#3a3a40", 3)
    for _ in range(14):
        b += ell(x + r.uniform(-.22, .22) * h, base - h + r.uniform(-.1, .2) * h, r.uniform(.07, .12) * h, r.uniform(.06, .1) * h,
                 r.choice(["#9ac06a", "#b4d07a", "#7aa452", "#c4dc8a"]))
    return b


def b4_pine(x, base, h, col="#1e3a2e"):
    """A dark spruce-like pine, a single tapered shape."""
    return path(f"M{x:.0f} {base-h:.0f} L{x-h*.16:.0f} {base-h*.5:.0f} L{x-h*.26:.0f} {base:.0f} L{x+h*.26:.0f} {base:.0f} L{x+h*.16:.0f} {base-h*.5:.0f} Z", col)


# ---------------------------------------------------------------- 406: the postmaster's office in the evening
def postmaster_kettle():
    b = wall("#5c4a34", "#4e3e2a", "#2e2014", 640)
    b += window(1080, 90, 280, 300, ("#2a3458", "#7a7e9a"), rain=False, seed=3, curtain=None, garden=False)
    # pigeon-hole shelf of letters on the wall behind the desk
    b += rect(120, 110, 400, 330, "#3a2616", 4)
    for row in range(5):
        for k in range(6):
            x = 136 + k * 64
            y = 126 + row * 62
            b += rect(x, y, 56, 50, "#241610", 2)
            b += rect(x + 8, y + 10 + ((row * k) % 3) * 4, 40, 26, "#e8dfc8" if (row + k) % 3 else "#d8cfb4", 1)
    # the desk and its legs
    b += rect(190, 630, 26, 270, "#4a2e1c") + rect(984, 630, 26, 270, "#4a2e1c")
    b += rect(170, 600, 860, 34, "#6a4428", 6) + rect(170, 600, 860, 6, "#8a6038")
    # stack of newspapers at the left end
    b += rect(230, 548, 170, 52, "#d8cdb0", 2) + rect(240, 524, 160, 24, "#c8bc9c", 2)
    b += "".join(line(248, 556 + i * 10, 390, 556 + i * 10, "#8a7a5a", 2) for i in range(4))
    # copper kettle on the desk, lid, spout and handle, steam rising
    b += path("M650 566 Q690 540 712 500 L722 506 Q700 556 650 586 Z", "#a86030")
    b += path("M548 530 Q500 480 546 470", "none", "#5a3418", 10)
    b += ell(600, 556, 58, 44, "#b8703a") + ell(580, 545, 12, 22, "#f0b070", op(.5))
    b += ell(600, 512, 30, 8, "#d88a4a") + circ(600, 504, 8, "#4a3020")
    b += path("M600 490 C590 460 616 440 602 410 C592 390 610 380 602 350", "none", "#f4f0e8", 10, op(.55))
    b += path("M622 486 C612 456 640 436 624 404 C614 384 632 372 624 344", "none", "#f4f0e8", 7, op(.4))
    # envelopes with broken seals, held over the steam
    for ex, ey, rot in ((400, 470, -18), (450, 440, 8), (360, 500, 24)):
        b += (f'<g transform="translate({ex} {ey}) rotate({rot})">' + rect(-60, -36, 120, 72, "#efe6d2", 3)
              + line(-60, -36, 0, 8, "#c8b89a", 2) + line(60, -36, 0, 8, "#c8b89a", 2) + circ(0, 8, 9, "#a8282e") + circ(-2, 6, 3, "#e0a040") + "</g>")
    # a half-opened letter and a folded one
    b += paper_sheet(790, 566, 150, 100, -10)
    b += paper_sheet(700, 584, 90, 50, 14, "#e6dcc4")
    # sealing wax, an inkwell and a quill
    b += rect(872, 580, 56, 12, "#a02a2a", 5) + circ(938, 586, 8, "#a02a2a")
    b += ell(858, 592, 16, 10, "#1a1418") + rect(846, 580, 24, 12, "#3a2e28", 2)
    b += line(820, 560, 860, 520, "#e8e0d0", 3) + path("M860 520 L872 506 L866 524 Z", "#4a3a2a")
    # the candle stub, with its warm glow
    b += candle(1000, 600, 1.05)
    b += glow(900, 470, 520, "#ffc873", .3)
    return b


# ---------------------------------------------------------------- 407: the porch of the church at Blagodukhovo
def fresco_porch():
    b = sky("day") + clouds(12, 4, 60, 200, "#ffffff", .7)
    b += glow(330, 150, 300, "#fff4c0", .5)
    b += hill(540, "#9ab882", 41, 14)
    b += b4_birch(120, 600, 440, 1) + b4_birch(1490, 610, 470, 2) + b4_birch(1390, 600, 300, 3)
    b += grass(620, ("#7ab24a", "#3e7a30"), 8, 90)
    # the church: whitewashed body, green roof, a small onion dome
    b += rect(560, 400, 380, 240, "#efe6d0")
    b += path("M530 402 L750 300 L970 402 Z", "#3f7a52")
    b += rect(700, 250, 100, 60, "#efe6d0") + path("M690 262 L710 262 L750 206 L790 262 L810 262 L800 250 Z", "#3f7a52")
    b += path("M700 250 C690 210 730 190 750 150 C770 190 810 210 800 250 Z", "#3f7a52")
    b += line(750, 150, 750, 118, "#6a5a30", 5) + line(738, 132, 762, 132, "#6a5a30", 5) + circ(750, 150, 6, GOLD)
    # small windows of the body
    for wx in (600, 860):
        b += path(f"M{wx} 500 L{wx} 460 Q{wx+20} 440 {wx+40} 460 L{wx+40} 500 Z", "#6a8ea0")
        b += line(wx + 20, 440, wx + 20, 500, "#efe6d0", 3)
    # the porch: projecting roof, dark arched doorway with a freshly painted wall inside
    b += path("M670 480 L750 440 L830 480 Z", "#3f7a52") + rect(676, 478, 148, 12, "#d8ceb4")
    b += rect(684, 490, 132, 150, "#e6dcc4")
    b += path("M700 640 L700 522 Q750 474 800 522 L800 640 Z", "#2a1e18")
    b += path("M712 640 L712 528 Q750 490 788 528 L788 640 Z", "#e4c890")
    b += rect(718, 606, 64, 34, "#8a2a2a", 4) + rect(718, 596, 64, 12, "#a84040", 4)
    b += path("M724 598 Q742 560 770 592 L772 602 L724 602 Z", "#3a5ab0")
    b += ell(760, 540, 14, 9, "#f0e8c8", op(.6)) + path("M718 530 Q740 512 780 520", "none", "#c06a3a", 4)
    b += rect(690, 640, 120, 14, "#b8ac94")
    # the road and the foreground grass
    b += path("M-40 900 L470 700 L560 700 L170 900 Z", "#c8a878")
    b += line(60, 900, 470, 712, "#a88858", 3, op(.6))
    b += spots(9, 40, 680, 880, ["#f4f0a0", "#f8e0f0", "#ffffff"], 2, 4)
    b += tufts(8, 690, 900, 30, "#9ccc6a")
    return b


# ---------------------------------------------------------------- 410: the icon of the warrior saint in the dim church
def icon_warrior():
    b = vgrad(0, 0, W, H, "#1a1830", "#0c0a18")
    # the dark vault and the stone pillars
    b += path("M0 260 Q800 90 1600 260 L1600 0 L0 0 Z", "#14122a")
    b += path("M320 80 Q620 -40 900 80", "none", "#33314a", 18)
    b += rect(280, 60, 90, 760, "#262438") + rect(280, 60, 12, 760, "#3c3a54")
    b += rect(260, 56, 130, 22, "#33314a")
    b += rect(560, 60, 80, 700, "#20203a") + rect(560, 60, 10, 700, "#34324c")
    b += rect(0, 0, 230, H, "#05040c", 0, op(.55))
    # the floor of worn flagstones
    b += path("M0 760 L1600 760 L1600 900 L0 900 Z", "#2a2630")
    b += "".join(line(x, 760, x + (x - 800) * .3, 900, "#14121a", 3) for x in range(-200, 1800, 200))
    b += line(0, 800, W, 800, "#14121a", 3) + line(0, 850, W, 850, "#14121a", 3)
    # the red hanging lamp
    b += line(900, 0, 900, 150, "#4a3a2a", 4) + path("M872 150 L928 150 L950 200 L850 200 Z", "#a02228")
    b += ell(900, 210, 30, 10, "#c8302a") + glow(900, 220, 260, "#ff6a4a", .5)
    # the wonder-working icon in its gilded frame (oklad) at the right
    b += rect(960, 130, 400, 640, "#b8a060", 12)
    b += rect(980, 150, 360, 600, "#8a2a2a", 6)
    b += "".join(circ(x, y, 5, "#f0d878") for x in (972, 1368) for y in (142, 740))
    b += "".join(circ(x, y, 4, "#f0d878") for x in (1064, 1160, 1256, 1352) for y in (140,))
    b += path("M1000 170 L1320 170 L1320 730 L1000 730 Z", "none", "#5a1a1a", 4)
    # the spear and the shield of the saint (no figure: only his attributes)
    b += line(1160, 200, 1340, 720, "#c8c8d8", 8) + path("M1340 720 L1352 694 L1360 728 Z", "#e0e4ec")
    b += path("M1100 360 L1150 440 L1140 540 L1080 540 L1070 440 Z", "#9aa0b0") + path("M1100 360 L1150 440 L1080 440 Z", "#c8ccd8", None, 0, op(.7))
    # the empty place above the brow where the small crown was taken away
    b += path("M1088 220 A72 72 0 1 1 1232 220", "none", "#e0b850", 9, op(.65))
    b += ell(1160, 232, 30, 12, "#6a1a1a", op(.6))
    # a few lit candles in the brass stand below the icon
    b += rect(640, 700, 200, 16, "#b08a3a", 4) + rect(730, 716, 20, 100, "#b08a3a") + rect(650, 806, 180, 20, "#b08a3a", 6)
    for cx in (664, 704, 744, 784, 824):
        b += rect(cx - 5, 632, 10, 70, "#f4efe2") + circ(cx, 622, 6, "#ffd04a") + glow(cx, 612, 60, "#ffc873", .6)
    b += glow(1160, 500, 380, "#ffc873", .18)
    return b


# ---------------------------------------------------------------- 414: the old town by the river at dawn after rain
def dawn_after_rain():
    b = vgrad(0, 0, W, 610, "#56606e", "#8c96a0", "#c8ccd0", "#e8d8c8")
    b += glow(1420, 420, 520, "#f8d8a8", .55) + ell(1400, 380, 500, 22, "#f4e4c8", op(.35))
    b += clouds(22, 4, 40, 230, "#c8ced4", .5)
    # the water: a wide river across the bottom, with the sky in it
    b += vgrad(0, 600, W, 300, "#5a6e7e", "#2a3a48")
    b += "".join(line(0, y, W, y, "#e8d8c0", 2, op(f"{(y % 7) / 20 + .1:.2f}")) for y in range(620, 900, 16))
    # the dark pine forest on the horizon, mist over it
    r = R(31)
    b += "".join(b4_pine(x, 610, r.uniform(90, 170), "#2a4a3a") for x in range(-20, 820, 46))
    b += "".join(ell(r.uniform(0, 800), r.uniform(500, 540), r.uniform(120, 200), 14, "#f4f2f0", op(.4)) for _ in range(6))
    # the high steep bank at the right with the white cathedral
    b += path("M840 900 L860 610 C930 560 980 480 1010 440 L1600 380 L1600 900 Z", "#66754f")
    b += path("M1010 440 L1600 380 L1600 420 L1010 480 Z", "#8a9a6a", None, 0, op(.5))
    b += b4_birch(960, 540, 170, 7) + b4_birch(1060, 470, 220, 5) + b4_birch(1520, 420, 260, 6) + b4_birch(1585, 500, 200, 8)
    # cathedral: body, drum, green domes, golden cupola, side wings
    b += rect(1110, 320, 170, 120, "#f4f0e6") + rect(1155, 230, 80, 100, "#f4f0e6")
    b += path("M1100 322 L1195 250 L1290 322 Z", "#2c6a48") + path("M1150 232 C1150 190 1170 160 1195 140 C1220 160 1240 190 1240 232 Z", "#2c6a48")
    b += circ(1195, 130, 12, "#e8c060") + line(1195, 118, 1195, 96, "#d8a840", 3)
    b += rect(1040, 350, 70, 90, "#f4f0e6") + path("M1030 352 L1075 318 L1120 352 Z", "#2c6a48")
    b += rect(1280, 350, 80, 90, "#f4f0e6") + path("M1270 352 L1320 316 L1370 352 Z", "#2c6a48")
    b += "".join(path(f"M{x} {y+26} L{x} {y} Q{x+7} {y-8} {x+14} {y} L{x+14} {y+26} Z", "#3a3a4a") for x, y in ((1132, 360), (1222, 360), (1186, 250)))
    # the openwork fence along the edge of the bank
    b += "".join(rect(x, 430, 6, 40, "#e8e0cc") for x in range(1000, 1600, 22)) + rect(1000, 426, 600, 6, "#e8e0cc")
    # small wooden houses below the bank
    for hx, hw in ((1000, 110), (1180, 120), (1370, 130)):
        b += rect(hx, 520, hw, 80, "#6a4e36") + path(f"M{hx-8} 522 L{hx+hw/2:.0f} 470 L{hx+hw+8} 522 Z", "#4a3424")
        b += rect(hx + hw * .3, 548, 18, 24, "#2a2024") + rect(hx + hw * .62, 540, 14, 16, "#2a2024")
    # the dark wooden bridge on black piles at the left
    b += rect(0, 620, 700, 26, "#4a3420") + rect(0, 620, 700, 6, "#6a4a2e")
    for px in range(40, 680, 120):
        b += rect(px, 646, 16, 120, "#15100c") + ell(px + 8, 766, 12, 6, "#15100c", op(.6))
        b += line(px + 8, 700, px + 8, 740, "#e8d8c0", 2, op(.3))
    b += "".join(line(x, 640, x + 40, 640, "#2a1e16", 2) for x in range(20, 700, 60))
    # mist rising from the water and light on the wet surface
    r2 = R(44)
    b += "".join(ell(r2.uniform(0, 860), r2.uniform(630, 720), r2.uniform(80, 160), 10, "#f4f2f0", op(.25)) for _ in range(9))
    b += "".join(ell(r2.uniform(0, 800), r2.uniform(780, 880), r2.uniform(20, 46), 3, "#f4e8d0", op(.45)) for _ in range(12))
    return b


# ---------------------------------------------------------------- 422: the yard by the barn after rain
def bones_yard():
    b = vgrad(0, 0, W, 420, "#b8b4c4", "#e8c8c0", "#f2e0d4")
    b += glow(1200, 260, 360, "#fff0e0", .4)
    b += clouds(51, 3, 40, 160, "#f4ece8", .45)
    # the low barn wall and the worn fence behind
    b += rect(0, 300, W, 300, "#7a6a56") + "".join(line(x, 300, x, 600, "#5a4a3a", 4, op(.5)) for x in range(0, W, 84))
    b += rect(0, 296, W, 10, "#5a4a3a")
    b += fence(0, W, 500, "#6a5236")
    # an old broom and a currycomb on a nail on the wall
    b += circ(1130, 360, 5, "#2a2018") + line(1132, 360, 1200, 430, "#8a6a3a", 7)
    b += path("M1190 420 L1222 440 L1224 476 L1194 470 Z", "#c8a058") + line(1196, 448, 1220, 452, "#6a4a2a", 3)
    b += rect(1130, 440, 60, 14, "#9a7a4a", 3) + "".join(rect(1134 + i * 12, 454, 4, 22, "#4a3a2a") for i in range(4))
    # wet grass and the yard
    b += grass(590, ("#6a8a4a", "#3a5a30"), 9, 60)
    # puddles reflecting the pale sky
    b += ell(360, 780, 180, 30, "#c8d4da", op(.85)) + ell(1260, 820, 220, 36, "#c8d4da", op(.8))
    b += ell(330, 778, 90, 8, "#e8f0f4", op(.6)) + ell(1200, 816, 120, 8, "#e8f0f4", op(.5))
    # the empty two-wheeled hand cart, tipped slightly
    b += (f'<g transform="rotate(-6 760 600)">' + rect(640, 520, 320, 70, "#8a6a44", 6)
          + rect(640, 500, 320, 12, "#6a4a2e", 4) + rect(640, 520, 12, 70, "#5a3e24") + rect(948, 520, 12, 70, "#5a3e24") + "</g>")
    b += line(640, 580, 410, 650, "#6a4a2e", 14) + line(948, 580, 1080, 610, "#6a4a2e", 12)
    b += carriage_wheel(800, 650, 62, "#8a6a44")
    # the few pale bone fragments caught in a corner of the cart
    b += ell(900, 524, 24, 8, "#ece6d6") + ell(930, 520, 18, 6, "#e0d8c4") + path("M872 528 Q884 512 896 520", "none", "#e8e2d2", 6)
    b += ell(956, 528, 12, 5, "#ece6d6")
    # the scatter of wet straw
    r = R(60)
    b += "".join(line(x, y, x + r.uniform(-14, 14), y - r.uniform(2, 8), r.choice(["#c8a858", "#b89448", "#d8b868"]), 3)
                 for x, y in [(r.uniform(300, 1400), r.uniform(700, 880)) for _ in range(40)])
    # cool misty air over the whole yard (before the dog)
    b += "".join(ell(r.uniform(0, W), r.uniform(560, 760), r.uniform(160, 280), 26, "#e8eef0", op(.18)) for _ in range(8))
    # a stray dog sniffing at the far end of the yard
    b += (g(ell(0, -30, 38, 18, "#8a7660") + ell(40, -52, 18, 14, "#8a7660") + path("M-30 -36 L-44 -10 L-36 -10 L-22 -30 Z", "#6a5a48")
            + path("M18 -40 L30 -78 L38 -36 Z", "#6a5a48") + line(-30, -16, -36, 0, "#6a5a48", 9) + line(-10, -16, -12, 0, "#6a5a48", 9)
            + line(20, -16, 22, 0, "#6a5a48", 9) + line(36, -18, 42, 0, "#6a5a48", 9) + line(56, -54, 66, -40, "#5a4a3a", 5), 1420, 640, 1.3))
    # a leafy apple tree at the left, wet and dark
    b += tree(160, 640, 480, trunk="#4a3424", leaf=("#4a7a3a", "#5a8a44", "#3a6a30"), seed=12)
    b += "".join(circ(r.uniform(60, 280), r.uniform(200, 430), 6, "#f4e4e0", op(.8)) for _ in range(10))
    return b

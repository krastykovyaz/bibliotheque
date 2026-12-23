#!/usr/bin/env python3
"""The Frigate Pallada, block 14 (IV.1-IV.20 at the Cape): the illustrations WITHOUT people (plan_14.json, entries with "people": false).
Each function returns the SVG body (1600x900); artlib.svg() wraps it."""
from fp_common import *
import math


def _b14_wave(x0, x1, base, amp, col, skew=.5):
    """A rolling sea wave: crest at skew of its width, filled down to the bottom of the picture."""
    w = x1 - x0
    xm = x0 + w * skew
    d = (f"M{x0:.0f} {base:.0f} C{x0+w*.2:.0f} {base-amp*.25:.0f} {xm-w*.14:.0f} {base-amp:.0f} {xm:.0f} {base-amp:.0f} "
         f"C{xm+w*.16:.0f} {base-amp:.0f} {x1-w*.18:.0f} {base-amp*.3:.0f} {x1:.0f} {base:.0f} L{x1+w*.5:.0f} {H} L{x0-w*.5:.0f} {H} Z")
    return path(d, col)


def _b14_foam(x0, x1, base, amp, skew=.5, col="#f2f6f4", o=.9, sw=9):
    """White foam along the crest of a wave made by _b14_wave with the same arguments."""
    w = x1 - x0
    xm = x0 + w * skew
    return path(f"M{xm-w*.16:.0f} {base-amp*.95:.0f} Q{xm:.0f} {base-amp*1.1:.0f} {xm+w*.14:.0f} {base-amp*.9:.0f}", "none", col, sw, op(o))


def _b14_boulder(x, y, rx, ry, col):
    """A big rounded grey boulder, its base at y, with a faint highlight."""
    d = (f"M{x-rx:.0f} {y:.0f} C{x-rx:.0f} {y-ry*1.2:.0f} {x-rx*.2:.0f} {y-ry*1.25:.0f} {x+rx*.3:.0f} {y-ry*1.0:.0f} "
         f"C{x+rx*1.05:.0f} {y-ry*1.0:.0f} {x+rx*1.15:.0f} {y+ry*.2:.0f} {x+rx*.9:.0f} {y+ry*.5:.0f} L{x-rx*.8:.0f} {y+ry*.5:.0f} Z")
    return path(d, col) + path(f"M{x-rx*.7:.0f} {y-ry*.5:.0f} Q{x-rx*.2:.0f} {y-ry*1.0:.0f} {x+rx*.2:.0f} {y-ry*.9:.0f}", "none", "#9a9aa2", max(2.0, ry*.12), op(.55))


def _b14_flame(x, base, h, w, col):
    """One tongue of fire standing on base, pointed at the top."""
    return path(f"M{x-w/2:.0f} {base:.0f} C{x-w*.6:.0f} {base-h*.4:.0f} {x-w*.1:.0f} {base-h*.6:.0f} {x+w*.05:.0f} {base-h:.0f} "
                f"C{x+w*.4:.0f} {base-h*.6:.0f} {x+w*.6:.0f} {base-h*.3:.0f} {x+w/2:.0f} {base:.0f} Z", col)


def _b14_cow(x, y, s=1.0, flip=1, col="#5a4636"):
    """A cow seen from the side, hooves at y, running (legs spread)."""
    b = ell(0, 0, 60, 30, col) + ell(56, -18, 18, 14, col) + path("M-58 -6 L-70 18", "none", col, 6)
    b += line(-30, 20, -40, 50, col, 9) + line(-14, 20, -8, 52, col, 9) + line(18, 20, 26, 52, col, 9) + line(34, 20, 44, 50, col, 9)
    return g(b, x, y, s, flip)


def _b14_bird(x, y, s=1.0, col="#1e2a1e"):
    """A tiny sunbird hovering: body, a wing up, a thin beak."""
    return g(ell(0, 0, 7, 4, col) + path("M-2 0 Q-14 -18 -24 -8 Q-10 -4 -2 0", col) + path("M6 -1 L18 -4", "none", col, 2), x, y, s)


def _b14_gull(x, y, s=1.0):
    """A distant gull: two white strokes like a check mark."""
    return path(f"M{x-10*s:.0f} {y:.0f} q{5*s:.0f} {-6*s:.0f} {10*s:.0f} 0 q{5*s:.0f} {-6*s:.0f} {10*s:.0f} 0", "none", "#ffffff", 2.5 * s, op(.9))


# ------------------------------------------------------------------ IV.3: the window of room No. 8, without glass
def b14_window_without_glass():
    r = R(5)
    b = rect(0, 0, W, 660, "#9b9386")
    b += "".join(rect(x, 0, 10, 660, "#8a8377", 0, op(.35)) for x in range(60, W, 140))
    b += ell(230, 150, 130, 70, "#7d7568", op(.35)) + ell(1260, 260, 150, 80, "#7d7568", op(.3))
    b += rect(0, 600, W, 60, "#5f574c", 0, op(.5)) + rect(0, 596, W, 8, "#4a4238")
    # the floor, with boards running towards the window
    b += vgrad(0, 660, W, 240, "#6a4a34", "#33221a")
    for x in range(-600, 2200, 120):
        b += line(800 + (x - 800) * .55, 660, x, H, "#24180f", 3, op(.4))
    for k in range(6):
        yy = 674 + k * k * 7
        b += line(0, yy, W, yy, "#24180f", 2, op(.3))
    # the view through the empty frame: grey sky, the flat-topped mountain under cloud, Cape-Dutch houses
    view = vgrad(430, 90, 560, 470, "#9aa4aa", "#c4cacc")
    view += path("M430 560 L430 300 C470 280 520 250 580 246 L860 246 C920 248 960 270 990 300 L990 560 Z", "#5e7266")
    view += path("M430 420 L990 420 L990 560 L430 560 Z", "#4a5c52", None, 0, op(.45))
    view += hill(470, "#6f8074", 9, 14, 1600, 900) + hill(520, "#5a6c60", 11, 10, 1600, 900)
    for x, base in ((560, 520), (700, 512), (850, 524)):
        view += rect(x - 22, base - 44, 44, 44, "#ece6d6") + path(f"M{x-26} {base-44} C{x-12} {base-60} {x-4} {base-62} {x} {base-74} C{x+4} {base-62} {x+12} {base-60} {x+26} {base-44} Z", "#ece6d6")
    view += rect(430, 512, 560, 48, "#55684f")
    for _ in range(90):
        a, c = r.uniform(430, 990), r.uniform(90, 560)
        view += line(a, c, a - 9, c + r.uniform(18, 36), "#e8eef2", 2, op(f"{r.uniform(.25, .6):.2f}"))
    b += f'<clipPath id="b14_win"><rect x="430" y="90" width="560" height="470"/></clipPath><g clip-path="url(#b14_win)">{view}</g>'
    # low rain cloud lying across the top of the mountain
    b += ell(560, 252, 190, 34, "#b4bcbe", op(.92)) + ell(860, 236, 170, 30, "#c0c6c8", op(.9)) + ell(700, 290, 260, 24, "#a8b0b2", op(.8))
    # the frame: no glass, shutters half open, a thin curtain pushed in by the wind
    b += rect(400, 60, 600, 34, "#4a3424") + rect(400, 60, 32, 520, "#4a3424") + rect(968, 60, 32, 520, "#4a3424")
    b += rect(432, 300, 536, 12, "#4a3424") + rect(700, 94, 12, 466, "#4a3424")
    b += path("M400 70 L330 100 L330 540 L400 560 Z", "#5a6a58") + "".join(line(340, 140 + k * 56, 396, 150 + k * 56, "#44543f", 3) for k in range(6))
    b += path("M1000 70 L1050 96 L1050 532 L1000 560 Z", "#4f5f50") + "".join(line(1008, 130 + k * 56, 1044, 138 + k * 56, "#3e4e3e", 3) for k in range(6))
    b += path("M436 92 C380 160 350 260 372 360 C390 440 330 520 340 600 L436 600 C430 520 470 440 455 350 C440 250 480 170 436 92 Z", "#d6cfc0", None, 0, op(.92))
    b += path("M400 240 C420 320 404 420 420 520", "none", "#a9a294", 3, op(.5)) + path("M372 380 C396 430 380 500 392 560", "none", "#a9a294", 3, op(.5))
    # the wet sill and the drips
    b += rect(380, 586, 640, 10, "#2e2620") + rect(390, 580, 620, 4, "#8a9298", 0, op(.5))
    b += "".join(ell(x, 606 + r.uniform(0, 10), 2.5, 6, "#8a9298", op(.6)) for x in range(420, 1000, 36))
    # the bed (iron, narrow), its grey blanket and white pillow
    b += rect(40, 500, 8, 116, "#2e2e34") + circ(44, 492, 10, "#2e2e34") + rect(40, 500, 70, 8, "#2e2e34")
    b += rect(60, 548, 60, 22, "#d8d4cc", 8) + rect(60, 566, 250, 36, "#8a8a8e", 8) + rect(40, 600, 300, 16, "#2e2e34")
    b += rect(44, 616, 10, 60, "#2e2e34") + rect(326, 616, 10, 60, "#2e2e34")
    # the writing desk, papers, the inkwell and one unlit wax candle
    b += rect(1080, 600, 320, 18, "#6a4a30", 4) + rect(1080, 618, 320, 12, "#4a321f") + rect(1090, 630, 14, 130, "#4a321f") + rect(1378, 630, 14, 130, "#4a321f")
    for x, ang, w, h, col in ((1120, -4, 100, 60, "#fbf8ee"), (1190, 6, 90, 56, "#f1ead8"), (1250, -9, 100, 60, "#fbf8ee")):
        b += f'<g transform="translate({x} 596) rotate({ang})">' + rect(-w / 2, -h / 2, w, h, col, 2) + "".join(line(-w * .38, -h * .3 + i * h * .12, w * .25, -h * .3 + i * h * .12, "#7a7068", 2, op(.55)) for i in range(5)) + "</g>"
    b += ell(1320, 598, 22, 8, "#2a2a32") + path("M1306 598 L1308 566 L1342 566 L1344 598 Z", "#1c3a4e")
    b += ell(1385, 600, 22, 6, "#b58a42") + rect(1373, 540, 24, 60, "#e8e2d2", 2)
    b += line(1385, 540, 1385, 532, "#2a2a2a", 2) + path("M1373 556 Q1366 574 1374 590", "none", "#d8d2c2", 4, op(.8))
    # the chair with the coat thrown over its back
    b += rect(1424, 676, 96, 16, "#5a3a24", 4) + rect(1430, 690, 8, 90, "#5a3a24") + rect(1506, 690, 8, 90, "#5a3a24")
    b += rect(1514, 540, 12, 150, "#5a3a24", 4)
    b += path("M1500 560 L1540 556 L1546 640 L1530 700 L1506 690 L1510 620 Z", "#3e3e48")
    # a mosquito on the wall
    b += circ(1200, 360, 4, "#120c10") + line(1200, 360, 1192, 352, "#120c10", 1.5) + line(1200, 360, 1208, 352, "#120c10", 1.5)
    # the puddle on the boards under the window
    b += ell(700, 772, 230, 36, "#1d1612") + ell(640, 760, 120, 12, "#3a3028", op(.6)) + ell(790, 790, 60, 8, "#2a2220", op(.7))
    # the rain and the drops coming in
    b += "".join(line(x, y, x - 10, y + r.uniform(16, 30), "#e8eef2", 2, op(f"{r.uniform(.2, .5):.2f}")) for x, y in ((r.uniform(440, 980), r.uniform(600, 660)) for _ in range(14)))
    return b


# ------------------------------------------------------------------ IV.7: the breakers at Green Point
def b14_breakers():
    r = R(31)
    b = rect(0, 0, W, 900, "#4b5a64", 0)
    b += vgrad(0, 0, W, 300, "#5a6066", "#7a7e80")
    b += path("M0 0 L1600 0 L1600 250 C1500 300 1420 270 1340 290 C1240 310 1160 250 1060 270 C960 290 880 240 780 262 C680 286 600 230 500 258 C400 286 300 236 200 262 C120 282 60 250 0 262 Z", "#5f6468")
    b += ell(260, 230, 280, 26, "#6f7478", op(.6)) + ell(1200, 220, 260, 24, "#6f7478", op(.5))
    # the only hint of the mountains: a dark green lower slope under the cloud, at the right
    b += path("M1320 300 C1400 262 1500 258 1600 268 L1600 310 C1500 290 1420 300 1320 300 Z", "#2e4234", None, 0, op(.7))
    # the sea: a charge of huge rollers
    b += vgrad(0, 290, W, 330, "#4b5a64", "#2a3a46")
    rollers = ((-100, 700, 420, 46, "#3e4f5a", .45), (300, 1000, 470, 70, "#34444f", .5), (700, 1400, 520, 80, "#2e3d48", .55), (1100, 1700, 470, 56, "#3a4a55", .4))
    for x0, x1, base, amp, col, sk in rollers:
        b += _b14_wave(x0, x1, base, amp, col, sk) + _b14_foam(x0, x1, base, amp, sk, "#cfd6d4", .75, 7)
    # the left bank with bent scrubby bushes
    b += path("M0 520 C100 500 220 540 330 600 L330 900 L0 900 Z", "#5e6444")
    for _ in range(10):
        bx, by = r.uniform(20, 300), r.uniform(560, 640)
        for j in range(4):
            b += path(f"M{bx:.0f} {by:.0f} Q{bx+30:.0f} {by-30-j*4:.0f} {bx+r.uniform(50, 80):.0f} {by-r.uniform(30, 60):.0f}", "none", "#3a4428", 4)
        b += ell(bx + 40, by - 40, 22, 10, "#44502e", op(.8))
    # the shore of enormous grey boulders, some half in the water
    boulders = ((560, 610, 60, 42), (640, 560, 70, 46), (780, 528, 90, 60), (930, 575, 110, 70), (1080, 520, 95, 62), (1230, 585, 120, 80), (1400, 540, 100, 70), (1540, 600, 130, 84))
    cols = ("#5c5c62", "#4a4a50", "#6a6a70")
    for i, (x, y, rx, ry) in enumerate(boulders):
        b += _b14_boulder(x, y, rx, ry, cols[i % 3])
    # the spray thrown up by the boulders, and the yellow-brown foam
    for x, y, rx, ry in boulders:
        for _ in range(14):
            sx, sy = x + r.uniform(-rx, rx), y - ry * .8 - r.uniform(0, 140)
            b += circ(sx, sy, r.uniform(4, 13), r.choice(["#e6e0cc", "#d8cfb0", "#b8a46a"]), op(f"{r.uniform(.45, .8):.2f}"))
    # the foreground: dark wet sand, foam torn in rags
    b += vgrad(0, 680, W, 220, "#4a4238", "#2a2520")
    b += "".join(line(r.uniform(0, W), r.uniform(700, 880), r.uniform(0, W), r.uniform(700, 880), "#6a6460", 3, op(f"{r.uniform(.15, .35):.2f}")) for _ in range(20))
    for _ in range(12):
        ex, ey = r.uniform(180, 1450), r.uniform(700, 840)
        b += ell(ex, ey, r.uniform(60, 140), r.uniform(8, 16), "#c8b680", op(f"{r.uniform(.5, .75):.2f}"))
        b += path(f"M{ex-60:.0f} {ey:.0f} q{r.uniform(20, 60):.0f} -{r.uniform(10, 20):.0f} {r.uniform(60, 120):.0f} 0", "none", "#8a7a50", 3, op(.7))
    return b


# ------------------------------------------------------------------ IV.11: Table Mountain uncovered
def b14_mountain_unveiled():
    r = R(12)
    b = vgrad(0, 0, W, 620, "#8fbfe0", "#d8ecf0", "#f7f1dc")
    b += glow(1240, 160, 380, "#ffe0a0", .5)
    # Lion's Head at the far left, Devil's Peak at the right, the flat-topped mountain between them
    b += path("M-20 470 C-10 360 40 300 100 290 C130 286 150 250 180 260 C220 272 240 300 280 330 C300 360 310 420 320 470 Z", "#5a6a7a")
    b += path("M1290 470 C1300 330 1330 260 1380 250 C1420 244 1460 300 1490 470 Z", "#5a6a7a")
    b += path("M330 470 L330 300 C340 250 380 230 430 200 L500 168 L1080 150 C1140 150 1180 180 1220 220 L1260 300 L1300 470 Z", "#6a7a8e")
    # the cliff face catching the golden sun, and the darker shade below it
    b += path("M360 300 C420 260 1180 240 1240 280 L1230 340 L380 360 Z", "#e8c070", None, 0, op(.6))
    b += path("M330 380 L1300 380 L1300 470 L330 470 Z", "#4c5c70", None, 0, op(.45))
    # the last rags of white cloud sliding off the top
    b += ell(600, 140, 160, 14, "#f4f8f8", op(.85)) + ell(900, 118, 140, 12, "#f4f8f8", op(.8)) + ell(760, 176, 120, 9, "#ffffff", op(.7))
    b += path("M1080 150 C1140 170 1170 200 1200 230 C1180 236 1150 220 1120 200 Z", "#f4f8f8", None, 0, op(.6))
    # the white town at the foot of the mountain, the bay behind it
    b += vgrad(0, 470, W, 130, "#5e90b0", "#3f6e90")
    b += quay_houses(400, 1200, 560, 8, cols=("#f4f0e6", "#ece6d8", "#f8f4ea"), roofs=("#b25a40", "#c06a4a"))
    b += distant_ship(980, 548, .6, "#f4f0e6") + distant_ship(700, 532, .45, "#f4f0e6")
    # the garden: sunlit grass, gravel path, oaks, red and orange flowers
    b += vgrad(0, 600, W, 300, "#8ab868", "#4c7a3c")
    b += "".join(ell(r.uniform(0, W), r.uniform(620, 880), r.uniform(40, 90), r.uniform(10, 20), "#a8cc7c", op(.4)) for _ in range(12))
    b += path("M720 900 C700 820 800 760 780 660 L830 660 C860 760 790 820 830 900 Z", "#d8c9a4")
    b += tree(90, 700, 420, "#2e2018", ("#5e8a40", "#6f9a4a", "#4a7434"), 3) + tree(1530, 690, 380, "#2e2018", ("#5e8a40", "#6f9a4a", "#4a7434"), 5)
    b += tree(1260, 640, 240, "#2e2018", ("#5e8a40", "#6f9a4a", "#4a7434"), 8)
    for cx, cy in ((300, 760), (480, 700), (1180, 690), (1360, 760)):
        b += ell(cx, cy + 8, 80, 24, "#3e6a34", op(.8))
        for _ in range(14):
            fx, fy = cx + r.uniform(-70, 70), cy + r.uniform(-24, 16)
            b += circ(fx, fy, r.uniform(8, 14), r.choice(["#d8402c", "#f0782c", "#f2a03a", "#c02a2a"]))
    # the wet leaves glittering after rain
    for _ in range(40):
        b += circ(r.uniform(0, W), r.uniform(600, 880), r.uniform(1.5, 3), "#f4ffe0", op(f"{r.uniform(.5, .9):.2f}"))
    # sunbirds hovering over the flowers
    b += _b14_bird(560, 600, 1.0) + _b14_bird(980, 620, 1.1) + _b14_bird(1100, 560, .9)
    return b


# ------------------------------------------------------------------ IV.16: the farm on the frontier burning at dusk
def b14_farm_on_fire():
    r = R(16)
    b = vgrad(0, 0, W, 620, "#2c2756", "#5a3a66", "#c8604e", "#f4904e")
    b += glow(800, 560, 700, "#ffb060", .35)
    b += "".join(circ(r.uniform(0, W), r.uniform(0, 300), r.uniform(1, 2.4), "#f4efe0", op(f"{r.uniform(.5, 1):.2f}")) for _ in range(40))
    # layered blue-grey ridges of the frontier
    b += hill(430, "#5a5e7a", 2, 30) + hill(480, "#40466a", 3, 30) + hill(530, "#2e3452", 4, 20)
    # the dark valley floor with the dry river bed and thornbushes
    b += vgrad(0, 570, W, 330, "#3a3040", "#1a141c")
    b += path("M0 900 C200 820 300 740 420 680 C520 630 600 610 700 600 L710 612 C620 630 540 650 450 700 C340 760 240 830 60 900 Z", "#7a6a58", None, 0, op(.6))
    b += "".join(circ(r.uniform(60, 640), r.uniform(700, 880), r.uniform(3, 6), "#9a8a78", op(.5)) for _ in range(12))
    for _ in range(18):
        bx, by = r.uniform(0, 620), r.uniform(640, 760)
        b += ell(bx, by, r.uniform(16, 30), r.uniform(8, 14), "#1e1a20") + line(bx - 14, by, bx - 20, by - 12, "#1e1a20", 2)
    for _ in range(14):
        bx, by = r.uniform(1000, 1600), r.uniform(620, 720)
        b += ell(bx, by, r.uniform(14, 26), r.uniform(7, 12), "#1e1a20") + line(bx + 12, by, bx + 18, by - 10, "#1e1a20", 2)
    # the scattered cattle running off along the dusty trail
    b += path("M1000 600 C1100 596 1250 590 1600 580", "none", "#7a6450", 14, op(.35))
    for x, y, s in ((1220, 610, .6), (1330, 600, .5), (1420, 590, .42), (1500, 582, .35)):
        b += ell(x - 46, y - 8, 46, 14, "#8a7060", op(.25)) + _b14_cow(x, y, s, 1, "#4a3828")
    # the thick black smoke column, leaning in the wind, rising from behind the roof
    for x, y, rr in ((820, 430, 70), (850, 350, 90), (900, 270, 110), (960, 190, 130), (1030, 110, 150), (1100, 40, 170), (1160, -20, 190)):
        b += ell(x, y, rr, rr * .8, "#1c181e", op(.6)) + ell(x + rr * .2, y - rr * .2, rr * .7, rr * .5, "#3a3238", op(.35))
    # the farm: white Cape-Dutch house, thatched roof, curved gable, burning
    b += rect(640, 520, 320, 80, "#e8dcc4") + rect(640, 520, 320, 80, "#ff8a3a", 0, op(.35))
    b += path("M620 520 L980 520 L940 470 L660 470 Z", "#7a4a1e") + path("M760 470 C760 420 780 400 800 380 C820 400 840 420 840 470 Z", "#e8dcc4")
    b += rect(700, 540, 30, 40, "#241a1a") + rect(860, 540, 30, 40, "#241a1a") + rect(780, 550, 40, 70, "#3a2418")
    # flames on the thatch, the gable and the walls
    for i, x in enumerate(range(650, 960, 24)):
        col = ("#ff7a1a", "#ffb030", "#ffd860", "#e8401e")[i % 4]
        b += _b14_flame(x, 484, r.uniform(60, 130), r.uniform(26, 40), col)
    b += _b14_flame(800, 420, 90, 40, "#ffb030") + _b14_flame(784, 410, 60, 22, "#ffd860") + _b14_flame(820, 412, 70, 24, "#ff7a1a")
    b += _b14_flame(700, 540, 70, 30, "#e8401e") + _b14_flame(900, 540, 60, 26, "#e8401e")
    # the broken wagon and the fence in the foreground
    b += f'<g transform="rotate(-10 200 780)">' + rect(110, 740, 230, 40, "#4a3322", 3) + rect(110, 712, 230, 10, "#3a2818") + line(120, 712, 110, 690, "#3a2818", 6) + "</g>"
    b += circ(170, 820, 60, "none", 'stroke="#2a1c12" stroke-width="10"') + "".join(line(170, 820, 170 + 60 * math.cos(a), 820 + 60 * math.sin(a), "#2a1c12", 5) for a in (0.3, 1.2, 2.1, 3.0, 3.9, 4.8, 5.7))
    b += line(340, 770, 470, 820, "#3a2818", 12)
    b += rect(480, 800, 320, 8, "#2e2018") + rect(480, 840, 320, 8, "#2e2018")
    for x in (490, 570, 650, 730, 790):
        b += rect(x, 780, 8, 100, "#2e2018")
    return b


# ------------------------------------------------------------------ IV.18: the Pallada puts to sea from Simon's Bay
def b14_pallada_sails():
    b = vgrad(0, 0, W, 480, "#c8b8dc", "#f1cbd4", "#fbe2cc")
    b += glow(220, 420, 420, "#ffd6d0", .35)
    b += path("M0 470 L0 380 C60 350 110 330 170 340 C230 300 300 300 360 330 C420 290 480 300 540 340 C600 320 680 350 760 380 C820 400 880 430 920 470 Z", "#8c7a6c")
    b += path("M0 470 L0 420 C80 400 140 396 220 410 C320 392 420 400 520 430 C640 420 740 440 820 470 Z", "#a8968a", None, 0, op(.9))
    b += lighthouse(200, 470, .32, lit=False) + "".join(rect(x, 458 + (x % 3) * 2, 14, 14, "#f6f2ea") for x in range(70, 300, 20))
    # the calm pale-blue sea, a long soft swell
    b += sea(470, "#b4d4e6", "#5a8fb8", seed=9, waves=26, foam="#f6fbff")
    b += '<g opacity=".45">' + hill(560, "#7fa9c8", 31, 10) + '</g>'
    b += rect(0, 466, W, 10, "#ffffff", 0, op(.2))
    # the wake and the frigate itself
    b += path("M500 606 L760 604", "none", "#ffffff", 4, op(.5))
    b += frigate(780, 610, .9, 1, True)
    # the distant schooner with a small smoke trail, far ahead
    b += distant_ship(1290, 560, .45, "#f4f0e6")
    b += path("M1270 520 C1240 500 1250 480 1220 462", "none", "#8a8a94", 3, op(.7)) + ell(1215, 458, 12, 6, "#9a9aa4", op(.5)) + ell(1200, 448, 14, 7, "#9a9aa4", op(.4))
    # dark purple-grey cloud banks gathering at the right horizon
    b += ell(1400, 420, 230, 42, "#4a4658", op(.85)) + ell(1260, 440, 130, 30, "#5a5468", op(.8)) + ell(1530, 400, 160, 46, "#3e3a50", op(.85))
    b += ell(1420, 378, 120, 34, "#5a5468", op(.8)) + ell(1520, 360, 80, 26, "#6a6478", op(.7))
    # gulls in the sky
    b += _b14_gull(430, 180) + _b14_gull(520, 130, .8) + _b14_gull(640, 220, .7) + _b14_gull(760, 160) + _b14_gull(1040, 200) + _b14_gull(1100, 120, .8)
    return b

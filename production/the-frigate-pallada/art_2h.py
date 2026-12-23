#!/usr/bin/env python3
"""The Frigate Pallada, block 2 (I.37-I.76): the illustrations WITHOUT people (art_2.py imports this module as HK)."""
from fp_common import *
import math

WATER_DARK = "#0c1a1e"


def b2h_fog(cx, cy, rx, ry, col, o=.5):
    """A soft elliptical bank of fog or haze: the colour fades to nothing at the edge."""
    i = f"fog{cx:.0f}_{cy:.0f}_{rx:.0f}_{ry:.0f}"
    return (f'<defs><radialGradient id="{i}"><stop offset="0" stop-color="{col}" stop-opacity="{o}"/>'
            f'<stop offset=".6" stop-color="{col}" stop-opacity="{o*.6:.2f}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs>'
            + ell(cx, cy, rx, ry, f"url(#{i})"))


def b2h_arc(x, y, l, col, w=3, o=.5):
    """A short wave crest or foam streak."""
    return path(f"M{x:.0f} {y:.0f} q{l/2:.0f} -{l*.3:.0f} {l:.0f} 0", "none", col, w, op(f"{o:.2f}"))


def b2h_swell(seed, y0, y1, n, foam, o_lo=.2, o_hi=.55):
    r = R(seed)
    b = ""
    for _ in range(n):
        x, yy = r.uniform(-40, W), r.uniform(y0, y1)
        b += b2h_arc(x, yy, 40 + (yy - y0) * .35, foam, 3, r.uniform(o_lo, o_hi))
    return b


def b2h_skyline(seed, base, amp, col, step=22, o=1.0):
    """Ragged line of far roofs, filled down to the bottom of the picture."""
    r = R(seed)
    d = f"M0 {H} L0 {base - r.uniform(0, amp):.0f}"
    x = step
    while x < W + step:
        d += f" L{x} {base - r.uniform(0, amp):.0f}"
        x += step
    return path(d + f" L{W} {H} Z", col, e=op(o) if o < 1 else "")


def b2h_cottage(x, y, s=1.0, wall="#efe6d4", roof="#7a4a3a", lit=False):
    """A small cottage standing on y (its base)."""
    b = rect(-22, -44, 44, 44, wall) + path("M-28 -42 L0 -66 L28 -42 Z", roof) + rect(-6, -26, 12, 26, "#4a3024")
    b += rect(-17, -34, 9, 9, "#ffd978" if lit else "#4a4450") + rect(9, -34, 9, 9, "#4a4450") + rect(15, -62, 7, 16, "#4a3a34")
    return g(b, x, y, s)


def b2h_boat(x, y, s=1.0, col="#5a3c26"):
    """An empty rowing boat."""
    return g(path("M-44 -6 L44 -6 L30 12 L-30 12 Z", col) + line(-40, -6, 40, -6, "#2a1c12", 3) + line(-34, -6, -4, -22, "#8a6a40", 3), x, y, s)


def b2h_gull(x, y, s=1.0, col="#3a3a3a"):
    return path(f"M{x-14*s:.0f} {y:.0f} C{x-7*s:.0f} {y-10*s:.0f} {x-2*s:.0f} {y-6*s:.0f} {x:.0f} {y-1*s:.0f} C{x+2*s:.0f} {y-6*s:.0f} {x+7*s:.0f} {y-10*s:.0f} {x+14*s:.0f} {y:.0f}", "none", col, 3)


def b2h_ship_silhouette(x, y, s, col="#060a14", lights=True):
    """A distant anchored ship of the line in black silhouette, with riding lights. Returns (svg, [light points])."""
    b = path(f"M{x-110*s:.0f} {y-22*s:.0f} L{x+118*s:.0f} {y-22*s:.0f} L{x+96*s:.0f} {y+6*s:.0f} L{x-88*s:.0f} {y+6*s:.0f} Z", col)
    b += rect(x - 80 * s, y - 40 * s, 150 * s, 18 * s, col)
    for mx, mh in ((-70, 170), (0, 210), (66, 150)):
        b += line(x + mx * s, y - 40 * s, x + mx * s, y - (40 + mh) * s, col, max(2, 5 * s))
        for k in range(3):
            yy = y - (60 + mh * .2 + k * mh * .22) * s
            b += line(x + (mx - 36) * s, yy, x + (mx + 36) * s, yy, col, max(1.5, 3 * s))
            b += path(f"M{x+(mx-30)*s:.0f} {yy:.0f} L{x+(mx+30)*s:.0f} {yy:.0f} L{x+(mx+24)*s:.0f} {yy+mh*.14*s:.0f} L{x+(mx-24)*s:.0f} {yy+mh*.14*s:.0f} Z", col, e=op(.9))
    pts = [(x - 96 * s, y - 60 * s), (x + 110 * s, y - 60 * s), (x + 4 * s, y - 30 * s)] if lights else []
    return b, pts


# ---------------------------------------------------------------- I.37 (202): the derelict brig in the North Sea
def b2_derelict_ship():
    b = vgrad(0, 0, W, 480, "#4d5862", "#8d979c", "#c9c4b0")
    b += glow(220, 452, 520, "#fff0b0", .75) + circ(220, 440, 58, "#fff3c4")
    for cx, cy, s, col in ((560, 150, 1.3, "#5e6870"), (1080, 120, 1.1, "#6a747a"), (1420, 240, 1.0, "#59636b"), (330, 240, .9, "#74808a")):
        b += cloud(cx, cy, s, col, .8)
    b += path("M900 290 C1000 260 1080 300 1150 280", "none", "#6a747a", 14, op(.35))
    b += path("M300 360 C420 340 520 380 640 350", "none", "#7a858c", 10, op(.4))
    b += sea(470, "#4f6d70", "#1c3638", seed=202, waves=40, foam="#dfe9e4")
    # the brig: bow low in the water, stern lifted, nobody aboard
    b += ell(820, 530, 170, 12, "#16292c", op(.6))
    b += path("M662 432 L668 404 L704 416 L706 478 Z", "#3a302a")
    b += path("M662 432 L952 498 C942 520 912 524 884 520 L706 478 C684 474 664 456 662 432 Z", "#2c2622")
    b += line(668, 440, 930, 500, "#7a6248", 4, op(.7))
    for k in range(7):
        b += rect(700 + k * 34, 452 + k * 5, 12, 7, "#0c0a0a")
    b += line(764, 170, 752, 440, "#2a221e", 9) + line(764, 170, 771, 150, "#2a221e", 6) + path("M764 170 L771 150 L759 146", "none", "#2a221e", 3)
    b += line(888, 500, 906, 250, "#2a221e", 8) + line(676, 432, 672, 258, "#2a221e", 7)
    b += line(730, 262, 826, 250, "#2a221e", 6) + line(850, 300, 935, 282, "#2a221e", 6) + line(690, 300, 740, 292, "#2a221e", 5)
    b += path("M738 260 C760 264 812 256 826 252 L820 300 L806 292 L802 340 L786 318 L770 332 L750 300 L742 296 Z", "#b2aa94", e=op(.9))
    b += path("M846 300 L900 262 L922 300 L902 340 L884 336 L862 380 Z", "#aaa28a", e=op(.85))
    b += path("M690 300 L724 294 L716 350 L700 336 L692 366 Z", "#9e9680", e=op(.8))
    b += line(764, 170, 668, 420, "#2a221e", 2, op(.6)) + line(764, 170, 880, 492, "#2a221e", 2, op(.6)) + line(676, 258, 664, 420, "#2a221e", 2, op(.6))
    b += ell(900, 512, 50, 10, "#e6eef0", op(.7)) + ell(858, 522, 40, 8, "#e6eef0", op(.6)) + ell(700, 486, 30, 6, "#dfe9e4", op(.5))
    # foreground: dark rolling water, thin gold light, wreckage
    b += vgrad(0, 610, W, 290, "#1f3b40", WATER_DARK)
    b += line(60, 492, 600, 494, GOLD, 6, op(.7)) + line(120, 522, 480, 524, "#e6c26a", 3, op(.5))
    b += b2h_swell(203, 620, 880, 60, "#8aa6a4", .25, .6)
    b += path("M400 742 L560 704 L568 722 L408 760 Z", "#8c6a46") + line(420, 748, 556, 716, "#5a4430", 2, op(.6))
    b += rect(1100, 712, 96, 120, "#7a5a38", 14) + ell(1148, 712, 48, 14, "#a88858") + rect(1098, 740, 100, 10, "#3a2a1c") + rect(1098, 792, 100, 10, "#3a2a1c")
    b += ell(1000, 850, 70, 26, "none", 'stroke="#c8b48a" stroke-width="12"') + ell(1000, 850, 40, 14, "none", 'stroke="#c8b48a" stroke-width="10"')
    b += line(1260, 880, 1480, 830, "#6a4a30", 14) + b2h_arc(1300, 878, 60, "#dfe9e4", 3, .6)
    return svg(b)


# ---------------------------------------------------------------- I.39 (207): the first sight of England, the Channel
def b2_english_cliffs():
    b = vgrad(0, 0, W, 600, "#aab4be", "#dfe2e2", "#f2dcd6")
    b += glow(420, 180, 380, "#ffd8d0", .45)
    for cx, cy, s in ((260, 110, 1.4), (700, 60, 1.2), (1120, 150, 1.6), (1480, 70, 1.1)):
        b += cloud(cx, cy, s, "#eef0f2", .7)
    b += b2h_fog(800, 290, 1000, 90, "#e4e8ec", .5) + b2h_fog(600, 430, 1000, 60, "#e4e8ec", .4)
    # the coast of France, a faint line on the left horizon
    b += path("M0 548 C140 530 300 536 440 548 C520 556 560 560 600 562 L600 580 L0 580 Z", "#7d8c9a", e=op(.7))
    b += sea(560, "#4f7f8c", "#1d4050", seed=207, waves=34, foam="#eef6f6")
    # the chalk cliffs, with the valley where the houses are
    cliff = "M860 628 C900 640 930 650 960 660 C1100 650 1350 672 1600 700 L1600 330 L1520 318 C1480 300 1420 300 1380 340 C1330 400 1300 440 1270 412 C1230 386 1200 370 1160 372 C1090 380 1030 410 990 470 C960 530 920 600 880 652 Z"
    b += path(cliff, "#f1eee4")
    b += path("M900 652 C940 600 975 560 990 470 C1010 520 1030 560 1040 600 C1000 630 960 650 920 660 Z", "#cfccc0", e=op(.7))
    b += path("M1080 600 C1200 610 1300 640 1420 662 C1300 690 1180 676 1080 660 Z", "#d8d4c8", e=op(.6))
    b += path("M1220 470 C1260 450 1300 470 1340 520 C1300 560 1240 560 1200 520 Z", "#d8d4c8", e=op(.6))
    b += path("M1000 500 C1040 420 1090 390 1160 380 C1200 378 1230 394 1270 420 C1300 446 1330 410 1380 352 C1420 312 1480 310 1520 326 L1600 338 L1600 354 C1520 340 1470 326 1420 358 C1370 394 1330 462 1280 438 C1240 410 1210 392 1160 392 C1100 394 1060 428 1030 500 Z", "#6e8f58")
    b += b2h_cottage(1236, 424, .8, "#efe8d8", "#8a4a3a") + b2h_cottage(1276, 428, .7, "#e6dcc8", "#6a3a30", lit=True) + b2h_cottage(1312, 420, .6, "#f2ece0", "#7a4a3a")
    b += ell(1380, 330, 260, 46, "#e8ecef", op(.55)) + ell(1000, 480, 140, 30, "#e8ecef", op(.5)) + ell(1450, 280, 130, 26, "#eef1f4", op(.5))
    for x in range(860, 1600, 30):
        b += ell(x + (x % 7), 640 + (x - 860) * .08 + (x % 5) * 2, 24, 6, "#f5fafa", op(.7))
    # middle distance: two small ships on the horizon
    b += distant_ship(640, 556, .35) + distant_ship(770, 566, .25)
    # foreground: the pilot cutter rolling, bow to the right, sails dark brown
    b += ell(500, 800, 190, 14, "#1f3a44", op(.45))
    b += path("M340 770 L650 748 C640 786 606 796 560 796 L384 796 C360 792 346 782 340 770 Z", "#2a2420")
    b += line(360, 772, 630, 758, "#c8b48a", 3, op(.6))
    b += line(498, 760, 500, 420, "#2a2420", 6)
    b += path("M506 430 C540 540 580 660 616 748 L506 752 Z", "#4a3424")
    b += path("M494 470 L494 748 L372 752 Z", "#5a4030")
    b += b2h_arc(600, 800, 90, "#eef6f6", 4, .7) + b2h_arc(380, 806, 70, "#eef6f6", 3, .5)
    return svg(b)


# ---------------------------------------------------------------- I.40 (208): Spithead at night
def b2_spithead_night():
    b = sky_night(h=560, seed=208, n=80)
    b += moon(1180, 170, 50)
    b += cloud(1160, 200, 1.1, "#243058", .35) + cloud(1020, 110, 1.0, "#243058", .45)
    # calm night water
    b += sea(540, "#152340", "#060a18", seed=209, waves=0)
    r = R(210)
    for _ in range(40):
        x, yy = r.uniform(0, W), r.uniform(560, 900)
        b += line(x, yy, x + r.uniform(30, 70), yy, "#3a4a7a", 2, op(f"{r.uniform(.2, .5):.2f}"))
    # the Isle of Wight on the left: a low dark wooded shore
    b += path("M0 470 C120 440 240 452 340 478 C420 500 470 520 520 548 L520 566 L0 566 Z", "#0c1222")
    b += tree(40, 500, 120, "#080c16", ("#0c1424", "#101a2c", "#0a1020"), 3) + tree(180, 484, 90, "#080c16", ("#0c1424", "#101a2c", "#0a1020"), 4)
    b += tree(300, 496, 100, "#080c16", ("#0c1424", "#101a2c", "#0a1020"), 5)
    # Portsmouth on the right: walls, ramparts and the lighthouse
    b += path("M940 566 L940 468 L1000 468 L1000 452 L1030 452 L1030 468 L1090 468 L1090 446 L1120 446 L1120 468 L1600 468 L1600 566 Z", "#161c30")
    b += rect(940, 486, 660, 80, "#1d2440")
    b += quay_houses(1140, 1600, 486, 208, cols=("#202640", "#232a46"), roofs=("#1a1e32",))
    r = R(211)
    for _ in range(26):
        b += rect(r.uniform(1140, 1590), r.uniform(496, 520), 9, 12, "#ffcf70", 0, op(f"{r.uniform(.5, .9):.2f}"))
    b += lighthouse(1060, 486, .8, lit=True)
    # the riding ships of the anchorage
    lights = []
    for x, y, s in ((740, 582, 1.5), (560, 566, .8), (920, 606, .9), (430, 556, .55)):
        sil, pts = b2h_ship_silhouette(x, y, s)
        b += sil
        lights += [(px, py + 40 * s) for px, py in pts]
    for lx, ly in lights:
        b += glow(lx, ly, 26, "#ffd76a", .6) + circ(lx, ly, 3, "#ffe38a")
        b += line(lx, ly, lx, ly + 36, "#ffd76a", 2, op(.35))
    # the frigate at anchor in the foreground, stern on the right, a swinging lantern
    b += frigate(1250, 900, .95, flip=-1, sails=False, flag=False, stripe="#262634")
    b += line(1478, 770, 1478, 800, "#2e2418", 3) + lantern(1478, 806, 1.0)
    return svg(b)


# ---------------------------------------------------------------- I.41 (212): the old hulk at Portsmouth
def b2_hulk():
    b = vgrad(0, 0, W, 560, "#8e9aa2", "#cfd0c6", "#e6e0cc")
    b += cloud(300, 140, 1.4, "#b8bcc0", .7) + cloud(1020, 110, 1.2, "#c0c4c6", .7) + cloud(1450, 220, 1.0, "#c8ccce", .6)
    b += sea(560, "#7c7c62", "#4a4e3e", seed=212, waves=20, foam="#c8ccb8")
    # the far frigate lifted at the quay, with its scaffolding
    b += line(1160, 470, 1400, 470, "#3a3a3a", 2, op(.5)) + line(1200, 470, 1200, 540, "#3a3a3a", 2, op(.6)) + line(1370, 470, 1370, 540, "#3a3a3a", 2, op(.6))
    b += frigate(1250, 532, .36, sails=False, flag=False, stripe="#a0a090", hull="#3a3a40")
    b += quay_houses(1420, 1600, 560, 213, cols=("#d8604a", "#e8c860", "#f0e6d0", "#c84a3a"), roofs=("#5a3a2a", "#6a4a3a"))
    # the hulk: a big old line-of-battle ship with stumps, a plank shed over the upper deck
    b += path("M110 388 L990 388 C1010 430 1004 560 966 610 L140 610 C112 560 104 450 110 388 Z", "#6a5440")
    for y in range(400, 600, 22):
        b += line(120, y, 990, y, "#4a3a2c", 2, op(.35))
    b += rect(120, 452, 870, 8, "#ece6d6")
    for x in range(150, 960, 58):
        b += rect(x, 470, 30, 22, "#15110e")
    b += rect(170, 262, 740, 126, "#8e7a62")
    for x in range(190, 900, 46):
        b += line(x, 262, x, 388, "#6a5440", 3, op(.6))
    b += path("M150 266 L560 212 L980 268 L980 282 L150 282 Z", "#4a3c34")
    for x in range(230, 900, 80):
        b += rect(x, 306, 30, 26, "#2a221c")
    b += rect(330, 170, 22, 50, "#5a4638") + rect(680, 176, 20, 44, "#5a4638")
    b += ell(342, 150, 28, 14, "#c8c8c0", op(.5)) + ell(360, 120, 36, 18, "#c8c8c0", op(.35)) + ell(690, 150, 26, 12, "#c8c8c0", op(.45))
    b += rect(440, 150, 14, 62, "#4a3a2c") + rect(860, 160, 14, 52, "#4a3a2c") + rect(560, 186, 12, 26, "#4a3a2c")
    # washing on lines strung from the shed (clothes only)
    b += line(210, 300, 520, 292, "#2a221c", 2) + line(560, 292, 900, 300, "#2a221c", 2)
    for x, y, c in ((260, 300, "#e8e4dc"), (300, 298, "#c8b8a8"), (640, 294, "#e4e0d6"), (690, 296, "#a8b8c8"), (830, 300, "#e8e4dc")):
        b += rect(x, y, 24, 36, c)
    # the boats, the water, the gulls
    b += b2h_boat(480, 690, 1.3) + b2h_boat(720, 760, 1.6) + b2h_boat(1120, 690, .9)
    b += b2h_swell(214, 620, 880, 40, "#dfe6d6", .15, .4)
    b += rect(0, 606, W, 4, "#3a3a2c", 0, op(.5))
    b += b2h_gull(640, 190) + b2h_gull(700, 150, .8) + b2h_gull(980, 200, .9) + b2h_gull(1300, 140, .7)
    return svg(b)


# ---------------------------------------------------------------- I.42 (213): the English fields seen from the train
def b2_train_fields():
    b = vgrad(0, 0, W, 470, "#8fa6b6", "#d6e2e6", "#f0eedb")
    b += path("M780 330 Q1020 60 1300 300", "none", "#e8786a", 10, op(.25)) + path("M790 330 Q1020 80 1290 300", "none", "#f6d26a", 8, op(.25)) + path("M800 330 Q1020 100 1280 300", "none", "#8ad0a0", 8, op(.22))
    for cx, cy, s in ((250, 120, 1.4), (640, 90, 1.1), (1150, 150, 1.5), (1480, 80, 1.0)):
        b += cloud(cx, cy, s, "#f6f8f8", .85)
    # the ruled strips of fields, hedges between them
    bands = [(396, 430, "#88a864"), (430, 462, "#6e9a4e"), (462, 500, "#9ab86c"), (500, 548, "#7aa058"), (548, 606, "#a6bc74"), (606, 690, "#6f9250"), (690, 900, "#8aa862")]
    for y0, y1, col in bands:
        b += rect(0, y0, W, y1 - y0 + 2, col)
    for y in (430, 462, 500, 548, 606, 690):
        b += path(f"M0 {y} Q400 {y-6} 800 {y+2} T1600 {y}", "none", "#3e5232", 8, op(.8))
    for x0, y0, y1 in ((120, 396, 430), (560, 430, 462), (900, 462, 500), (1300, 396, 430), (1180, 500, 548), (240, 548, 606)):
        b += line(x0, y0, x0 + 14, y1, "#3e5232", 6, op(.7))
    # the farm: a red-brick house and a barn
    b += rect(330, 430, 110, 70, "#a4543a") + path("M322 432 L385 384 L448 432 Z", "#4a3a34") + rect(360, 455, 18, 18, "#f4e4b0") + rect(396, 455, 18, 18, "#f4e4b0")
    b += rect(462, 452, 80, 52, "#8a3a2c") + path("M454 454 L502 420 L550 454 Z", "#3c322c")
    b += tree(600, 470, 80, "#2e2018", ("#4e6a3a", "#5a7a46", "#3f5a34"), 7)
    # the church tower far off and a hamlet of cottages
    b += rect(1000, 350, 40, 80, "#8e8a82") + path("M996 350 L1020 292 L1044 350 Z", "#6a6862") + rect(984, 344, 72, 10, "#7a7670")
    b += b2h_cottage(1180, 470, .8, "#e8dcc4", "#7a4a3a") + b2h_cottage(1240, 466, .7, "#efe4cc", "#6a3a30") + b2h_cottage(1300, 472, .9, "#e2d6bc", "#8a5040")
    b += line(1196, 420, 1196, 440, "#8a8a8a", 3) + ell(1200, 400, 18, 10, "#e8e8e8", op(.6)) + ell(1248, 390, 22, 12, "#e8e8e8", op(.5))
    # telegraph poles with their wires
    for px in (1420, 1520):
        b += rect(px, 420, 10, 300, "#3a2a20") + rect(px - 26, 436, 62, 10, "#3a2a20")
    for wy in (440, 452, 466):
        b += path(f"M1425 {wy} Q1470 {wy-30} 1525 {wy}", "none", "#2a2420", 2)
    # the railway in the foreground, wet and shining
    b += path("M-100 900 L1700 900 L840 650 L780 650 Z", "#5a4e44")
    b += line(40, 900, 800, 652, "#c4c8cc", 7) + line(1560, 900, 830, 652, "#c4c8cc", 7)
    b += line(60, 900, 790, 650, "#ffffff", 2, op(.6)) + line(1540, 900, 840, 650, "#ffffff", 2, op(.5))
    for k in range(10):
        y = 652 + 248 * ((k + 1) / 11) ** 1.6
        f = (y - 652) / 248
        b += line(800 - 760 * f, y, 830 + 730 * f, y, "#3a2a20", 4, op(.5))
    # the locomotive and its carriages, plume of steam trailing back
    b += ell(560, 552, 90, 48, "#ece8e0", op(.7)) + ell(640, 524, 110, 50, "#f6f4ee", op(.8)) + ell(720, 500, 70, 36, "#f6f4ee", op(.75))
    b += rect(420, 640, 96, 80, "#6a4a2a", 6) + rect(528, 640, 96, 80, "#6a4a2a", 6)
    for wx in (436, 470, 540, 576):
        b += rect(wx, 658, 18, 22, "#ffd978")
    for wx in (430, 470, 530, 570):
        b += circ(wx, 722, 10, "#2a1c12")
    b += rect(640, 616, 170, 104, "#1c1c22", 8) + rect(690, 592, 86, 66, "#1c1c22", 16) + rect(760, 576, 64, 120, "#1c1c22", 6)
    b += rect(650, 572, 18, 44, "#1c1c22") + rect(644, 566, 30, 8, "#1c1c22") + rect(762, 610, 36, 30, "#ffd978", 0, op(.6))
    for wx in (664, 718, 790):
        b += circ(wx, 724, 20, "#8a2a2a") + circ(wx, 724, 6, "#c8b48a")
    b += line(680, 724, 808, 724, "#5a1c1c", 4)
    return svg(b)


# ---------------------------------------------------------------- I.44 (214): London seen from the viaduct at dusk
def b2_london_gaslight():
    b = vgrad(0, 0, W, 620, "#2a1e40", "#5a3e5c", "#b8704e")
    b += b2h_fog(800, 470, 950, 110, "#8a5a5a", .5) + b2h_fog(300, 240, 640, 110, "#3a2a4a", .45)
    b += b2h_skyline(221, 520, 40, "#6e5470", 26, .6)
    # St Paul's dome far away, with spires
    b += glow(1000, 470, 260, "#ffb070", .25)
    b += rect(1030, 430, 36, 130, "#2e2440") + path("M1020 430 L1048 360 L1076 430 Z", "#2e2440") + rect(900, 440, 36, 120, "#2e2440") + path("M892 440 L918 380 L944 440 Z", "#2e2440")
    b += rect(950, 500, 100, 60, "#2e2440") + ell(1000, 470, 70, 60, "#2e2440") + path("M930 470 C948 420 1052 420 1070 470", "none", "#f0a060", 2, op(.35))
    b += circ(1000, 412, 18, "#2e2440") + line(1000, 396, 1000, 360, "#2e2440", 4) + line(990, 372, 1010, 372, "#2e2440", 3)
    for sx, sy, sh in ((300, 500, 120), (580, 510, 90), (1420, 490, 130)):
        b += path(f"M{sx-14} {sy} L{sx} {sy-sh} L{sx+14} {sy} Z", "#2e2440", e=op(.8))
    b += b2h_skyline(222, 600, 60, "#3e2e4c", 20)
    # the gas lamps, thousands of them, glittering in the streets
    r = R(224)
    for _ in range(420):
        b += circ(r.uniform(0, W), r.uniform(500, 600), r.uniform(1.0, 2.0), "#ffc35a", op(f"{r.uniform(.5, .9):.2f}"))
    b += b2h_skyline(223, 650, 40, "#241a34", 28)
    for _ in range(520):
        b += circ(r.uniform(0, W), r.uniform(600, 690), r.uniform(1.6, 3.0), "#ffc35a", op(f"{r.uniform(.5, .95):.2f}"))
    for _ in range(90):
        x, yy = r.uniform(0, W), r.uniform(600, 700)
        b += line(x, yy, x + r.uniform(12, 30), yy + r.uniform(4, 10), "#ffd27a", 2, op(f"{r.uniform(.3, .6):.2f}"))
    # smoke over the city
    b += b2h_fog(420, 540, 260, 46, "#5a4a60", .5) + b2h_fog(1200, 500, 280, 50, "#5a4a60", .45)
    # a locomotive plume at the edge of the viaduct
    b += rect(-30, 600, 200, 88, "#1c1c22", 8) + rect(40, 560, 40, 40, "#1c1c22", 6) + rect(40, 552, 16, 14, "#1c1c22")
    b += ell(250, 560, 70, 40, "#f2eee8", op(.8)) + ell(330, 520, 90, 50, "#f2eee8", op(.6)) + ell(410, 486, 70, 36, "#f2eee8", op(.4))
    # the viaduct: parapet, arches and bricks in the foreground
    b += rect(0, 710, W, 190, "#4a2a22")
    for x in range(-80, W + 160, 160):
        b += path(f"M{x} 900 L{x} 790 Q{x+80} 740 {x+160} 790 L{x+160} 900 Z", "#3a2018")
    for y in range(730, 900, 24):
        b += line(0, y, W, y, "#5a3628", 2, op(.5))
    b += rect(0, 688, W, 26, "#6a4032") + rect(0, 680, W, 10, "#7a4a38")
    for x in range(20, W, 120):
        b += rect(x, 652, 26, 30, "#6a4032")
    b += rect(0, 658, W, 4, "#8a5a44", 0, op(.6))
    return svg(b)


# ---------------------------------------------------------------- I.46 (219): a deserted street in London fog
def b2h_facade(side, xs, col, win_col="#1a1410", lit=(), curtain="#4a2a24"):
    """Windows on one brick wall in perspective: side=-1 the left wall, side=+1 the right wall. xs = distances from the near edge."""
    b = ""
    for k, xn in enumerate(xs):
        if side < 0:
            x = xn
            t = 250 * x / 640
            bt = 900 - 290 * x / 640
        else:
            x = 1600 - xn
            t = 250 * xn / 640
            bt = 900 - 290 * xn / 640
        h = bt - t
        w = 58 * (1 - xn / 760) + 10
        y0 = t + h * .26
        hh = h * .2
        b += rect(x, y0, w, hh, "#f0c46a" if k in lit else win_col, 0, op(.9 if k in lit else 1))
        b += rect(x - 5, y0 + hh, w + 10, 6, "#5a4a40")
        b += rect(x - 4, y0 - 6, w + 8, 6, "#5a4a40")
        b += rect(x + w * .5 - 3, y0 + 2, 6, hh - 4, curtain, 0, op(.6))
        d0 = t + h * .62
        b += rect(x + w * .15, d0, w * .7, bt - d0 - 6, "#2a1a14")
    return b


def b2_london_evening():
    b = vgrad(0, 0, W, 600, "#4a4236", "#9a8456", "#c8ab6c")
    # the far end of the street
    b += rect(640, 250, 320, 360, "#4a3b33")
    for x in range(660, 960, 40):
        for y in range(280, 590, 40):
            b += rect(x, y, 16, 22, "#3a2c26")
    # the church spire vanishing in the fog
    b += rect(1030, 130, 40, 160, "#3a2e2a") + path("M1030 130 L1050 60 L1070 130 Z", "#3a2e2a")
    # the two walls, the street and its wet cobbles
    b += path("M0 0 L640 250 L640 610 L0 900 Z", "#3c2c26")
    b += path("M1600 0 L960 250 L960 610 L1600 900 Z", "#2a2024")
    b += path("M0 900 L640 610 L960 610 L1600 900 Z", "#2e2420")
    b += rect(0, 610, W, 290, "#5a4a3a", 0, op(.25))
    b += line(0, 900, 640, 610, "#17110e", 6) + line(1600, 900, 960, 610, "#17110e", 6)
    b += b2h_facade(-1, [40, 150, 260, 360, 450, 525, 590], "#2a1a14", lit=(3,))
    b += b2h_facade(1, [40, 150, 260, 360, 450, 525, 590], "#1e1518", lit=(2, 5))
    # a lit window with a warm curtain on the right, a lit pub sign with no text
    b += rect(1420, 380, 52, 70, "#ffc860") + path("M1420 380 L1436 380 L1436 450 L1420 430 Z", "#7a2a2a") + path("M1472 380 L1456 380 L1456 450 L1472 430 Z", "#7a2a2a")
    b += line(1360, 430, 1360, 468, "#2a1a14", 3) + rect(1340, 468, 40, 30, "#ffb040", 0, op(.95)) + rect(1350, 476, 20, 14, "#7a3a10")
    # the lone hansom cab far down the street, its lamp lit, nobody visible
    cab = path("M-40 0 L40 0 L44 -30 L-44 -30 Z", "#1a1412") + path("M-44 -30 L-26 -56 L40 -54 L44 -30 Z", "#1a1412") + circ(-28, 4, 10, "#0a0806") + circ(28, 4, 10, "#0a0806")
    b += g(cab, 760, 612, .4) + glow(748, 596, 40, "#ffd070", .9)
    # iron lamp-posts with halos
    for x, base, s in ((120, 892, 1.2), (330, 806, .9), (560, 672, .6), (1050, 690, .6), (1270, 800, .9), (1490, 890, 1.2)):
        b += lamp(x, base, s, shade="#2e2418", halo=True)
        b += path(f"M{x} {base} L{x} {base + 60 * s:.0f}", "none", "#ffc873", 8 * s, op(.25))
    # the thick fog: a bank at the far end, bands over the street
    b += b2h_fog(800, 560, 900, 90, "#d8c08a", .35) + b2h_fog(800, 430, 560, 200, "#e0c894", .75) + b2h_fog(1050, 200, 300, 150, "#c8ab6c", .7)
    b += b2h_fog(260, 700, 420, 110, "#d8c08a", .45) + b2h_fog(1340, 660, 420, 120, "#d8c08a", .4)
    return svg(b)

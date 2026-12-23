#!/usr/bin/env python3
"""The Frigate Pallada, block 6 (III.1-40: the Atlantic, the tropics, St Jago): the illustrations WITHOUT people (the functions named in plan_6.json with "people": false)."""
from fp_common import *


# ---------------------------------------------------------------- common helpers
def _b6_swells(y0, y1, seed, n, foam, base_op=.5):
    """Long gentle swell lines between y0 and y1 (thicker and brighter nearer the viewer)."""
    r = R(seed)
    out = ""
    for _ in range(n):
        y = r.uniform(y0, y1)
        t = (y - y0) / max(1, y1 - y0)
        x = r.uniform(-240, W)
        L = 120 + t * 260 + r.uniform(0, 120)
        amp = 3 + t * 14
        out += path(f"M{x:.0f} {y:.0f} q{L / 2:.0f} {-amp:.0f} {L:.0f} 0", "none", foam, 1.5 + t * 3.5, op(f"{r.uniform(.15, base_op):.2f}"))
    return out


def _b6_palm(x, base, h, lean=0, col="#3f7a3a"):
    tx, ty = x + lean, base - h
    b = path(f"M{x} {base} Q{x + lean * .35:.0f} {base - h * .5:.0f} {tx:.0f} {ty:.0f}", "none", "#6a5238", max(4, h * .05))
    for ang in (-172, -140, -108, -72, -40, -8):
        a = math.radians(ang)
        L = h * .42
        ex, ey = tx + math.cos(a) * L, ty + math.sin(a) * L * .5 + L * .35
        b += path(f"M{tx:.0f} {ty:.0f} Q{tx + math.cos(a) * L * .5:.0f} {ty + math.sin(a) * L * .5 - L * .25:.0f} {ex:.0f} {ey:.0f}", "none", col, max(4, h * .045))
    b += circ(tx - 5, ty + 10, max(4, h * .03), "#6a4a22") + circ(tx + 6, ty + 12, max(4, h * .03), "#6a4a22")
    return b


def _b6_round_tree(x, base, r, cols=("#2f5a2e", "#3e6e36", "#4a7a3e"), trunk="#4a3020", seed=1):
    rr = R(seed)
    b = rect(x - r * .07, base - r * .9, r * .14, r * .9, trunk)
    for _ in range(14):
        b += ell(x + rr.uniform(-.7, .7) * r, base - r * 1.25 + rr.uniform(-.5, .5) * r, r * rr.uniform(.3, .45), r * rr.uniform(.22, .32), rr.choice(cols))
    return b


def _b6_banana(x, base, h, seed=2):
    rr = R(seed)
    b = ""
    for k in range(6):
        ang = math.radians(-160 + k * 30 + rr.uniform(-6, 6))
        L = h * rr.uniform(.6, .9)
        tx, ty = x + math.cos(ang) * L, base + math.sin(ang) * L * .6 - L * .15
        b += path(f"M{x} {base} Q{x + math.cos(ang) * L * .3:.0f} {base + math.sin(ang) * L * .3 - L * .5:.0f} {tx:.0f} {ty:.0f}", "none", "#4a8a3a", 26, op(.95))
        b += path(f"M{x} {base} Q{x + math.cos(ang) * L * .3:.0f} {base + math.sin(ang) * L * .3 - L * .5:.0f} {tx:.0f} {ty:.0f}", "none", "#7ab85a", 3, op(.6))
    b += rect(x - 6, base - h * .45, 12, h * .45, "#6a7a2a")
    for k in range(3):
        b += circ(x - 14 + k * 14, base - h * .4, 9, "#e8c83a")
    return b


def _b6_stream_stones(seed, y0, y1, n, cols=("#8a8078", "#a09488", "#6a625a")):
    rr = R(seed)
    return "".join(ell(rr.uniform(300, 1300), rr.uniform(y0, y1), rr.uniform(14, 34), rr.uniform(8, 16), rr.choice(cols)) for _ in range(n))


# ---------------------------------------------------------------- III.14-ish, the cabin
def b6_chart_table_and_globe():
    b = vgrad(0, 0, W, 580, "#2e1c10", "#1a100a")
    for x in range(0, W, 160):
        b += line(x, 0, x, 580, "#120a06", 5) + rect(x + 14, 40, 132, 500, "#3a2414", 6, op(.55))
    # porthole in the back wall, night sea outside, a few stars
    b += circ(300, 230, 122, "#b58a42") + circ(300, 230, 106, "#0c1838")
    r = R(71)
    b += "".join(circ(300 + r.uniform(-90, 90), 230 + r.uniform(-90, 90), r.uniform(1, 2.4), "#f4efe0", op(f"{r.uniform(.5, 1):.2f}")) for _ in range(14))
    b += path("M220 180 Q270 140 330 150", "none", "#ffffff", 6, op(.25))
    # the brass oil lamp hanging at the top centre
    b += line(800, 0, 800, 118, "#8a6a30", 4)
    b += glow(800, 210, 780, "#ffc873", .55)
    b += path("M738 150 L862 150 L904 210 L696 210 Z", "#b58a42") + rect(696, 206, 208, 8, GOLD) + ell(800, 150, 62, 10, "#fff0c0")
    b += ell(800, 186, 22, 12, "#fff6d0")
    # the dark floor under the table
    b += vgrad(0, 580, W, 320, "#3a2414", "#140c08") + rect(0, 896, W, 4, "#0a0604")
    # the table, seen a little from above
    b += path("M120 575 L1320 575 L1366 614 L74 614 Z", "#7a4c2c") + path("M120 575 L1320 575 L1320 582 L120 582 Z", "#9a6a40", e=op(.6))
    b += rect(74, 614, 1292, 26, "#3a2214") + rect(110, 640, 26, 240, "#3a2214") + rect(1290, 640, 26, 240, "#3a2214")
    # the spread sea chart with pencilled course lines
    b += path("M420 586 L1010 580 L1036 644 L404 648 Z", "#c8b88a") + path("M436 596 L990 592 L1010 634 L424 636 Z", "#4a6f98")
    b += ell(560, 610, 60, 12, "#d8c08a", op(.9)) + ell(780, 620, 90, 10, "#d8c08a", op(.9)) + ell(930, 603, 40, 8, "#d8c08a", op(.9))
    b += path("M520 636 Q600 606 700 620 T960 606", "none", "#2a2a2a", 2, "stroke-dasharray='6 5'") + line(640, 596, 700, 640, "#2a2a2a", 2, op(.7))
    # brass dividers and the parallel ruler
    b += line(1040, 612, 1100, 580, "#d9b24c", 5) + line(1040, 612, 1090, 646, "#d9b24c", 5) + circ(1040, 612, 6, "#d9b24c")
    b += path("M690 622 L1010 616 L1012 632 L692 638 Z", "#c8a050") + line(700, 627, 1000, 622, "#6a4a2a", 1)
    # the open atlas with a red ribbon, the sextant box
    b += path("M1050 600 Q1110 586 1150 596 L1150 644 Q1110 634 1050 646 Z", "#f0e4c8") + path("M1150 596 Q1190 586 1250 600 L1250 646 Q1190 634 1150 644 Z", "#ebdcb8")
    b += line(1150, 596, 1150, 644, "#6a4a2a", 3) + line(1160, 644, 1176, 664, "#9a2a2a", 4)
    b += rect(1290, 596, 74, 42, "#6a4a2a", 4) + path("M1300 618 A18 18 0 0 1 1336 618", "none", "#d9b24c", 4) + rect(1282, 634, 4, 4, "#d9b24c")
    # the ink-well, the quill and the letter sheets
    b += path("M286 620 L286 598 L326 598 L326 620 Z", "#1a2a3a") + ell(306, 598, 20, 5, "#3a4a5a") + line(308, 596, 340, 540, "#f4efe2", 3)
    b += path("M210 600 L324 592 L328 616 L214 626 Z", "#f8f4ea") + path("M220 608 L300 603", "none", "#8a8a9a", 1)
    # pile of travel books
    b += rect(1322, 578, 92, 18, "#6a2a2a", 2) + rect(1332, 560, 80, 18, "#3a5a3a", 2) + rect(1318, 544, 86, 16, "#8a6a2a", 2)
    # the terrestrial globe on its stand, to the right of the table, pale sea and cream land
    b += rect(1444, 560, 12, 180, "#4a2c18") + ell(1450, 750, 112, 22, "#4a2c18") + ell(1450, 748, 90, 14, "#5a3620")
    b += circ(1450, 430, 132, "#9fc8e4")
    for lx, ly, lr in ((1410, 400, 38), (1480, 440, 30), (1440, 470, 22), (1510, 400, 16), (1400, 455, 14)):
        b += ell(lx, ly, lr, lr * .7, "#efe0b0", op(.95)) + ell(lx + 6, ly - 4, lr * .5, lr * .35, "#c89a50", op(.8))
    b += ell(1450, 430, 132, 36, "none", f'stroke="#6a4226" stroke-width="16" transform="rotate(-18 1450 430)"')
    b += ell(1450, 430, 132, 132, "none", f'stroke="#6a4226" stroke-width="10"')
    b += circ(1450, 300, 5, "#6a4226")
    return b


# ---------------------------------------------------------------- III.7, the trade wind
def b6_trade_wind_madeira_astern():
    b = sky_day("#2a78d0", "#bfe4f8", h=600)
    b += sun(200, 120, 56, "#fff8dc")
    for x, s in ((220, .7), (480, .6), (740, .75), (1000, .55), (1240, .65), (1500, .7)):
        b += cloud(x, 548 + (x % 3) * 6, s, "#ffffff", .92)
    # the haze of Madeira, almost dissolved, far left on the horizon
    b += path("M-20 600 C60 566 120 546 200 556 C262 564 330 582 430 600 Z", "#c4b8e0", e=op(.42))
    b += ell(120, 592, 120, 9, "#d8d0ee", op(.35))
    b += sea(600, "#1a5aa8", "#0a2a68", seed=9, waves=0)
    b += _b6_swells(606, 900, 9, 70, "#e8f4ff", .55)
    # the frigate in full sail, bow to the right, a small bow wave
    b += frigate(1000, 662, s=.82, sails=True)
    b += path("M1196 666 Q1236 652 1278 640 Q1262 676 1196 680 Z", "#ffffff", e=op(.85))
    b += path("M1196 672 Q1100 680 960 686", "none", "#ffffff", 3, op(.5))
    b += path("M300 760 Q360 740 420 756", "none", "#ffffff", 3, op(.25))
    return b


# ---------------------------------------------------------------- III.12, the grey tropic
def b6_grey_tropic_sea_squall():
    b = vgrad(0, 0, W, 530, "#aaa8bc", "#d4cdd8", "#efd9c8")
    b += glow(1000, 470, 520, "#ffb8a0", .45)
    b += rect(0, 486, W, 44, "#d9e6a8", 0, op(.8))  # yellow-green clear strip at the horizon
    b += cloud(180, 300, 1.8, "#d8cfe0", .85) + cloud(700, 360, 2.2, "#e8d8dc", .85) + cloud(1120, 330, 2.0, "#f4dcc4", .85) + cloud(1500, 250, 1.4, "#e0d4e4", .85)
    b += ell(1420, 180, 260, 70, "#6e7284", op(.6)) + ell(1300, 140, 160, 40, "#7a7e90", op(.55))
    # the rain curtain falling on the sea in the distance
    r = R(12)
    for _ in range(70):
        x = r.uniform(1200, 1520)
        y0 = r.uniform(230, 300)
        L = r.uniform(150, 220)
        b += line(x, y0, x - L * .18, min(y0 + L, 520), "#8c92a0", 2, op(f"{r.uniform(.25, .45):.2f}"))
    # a faint rainbow piece beside the rain
    b += path("M1380 520 A180 180 0 0 1 1560 340", "none", "#f08a8a", 4, op(.3))
    b += path("M1372 520 A194 194 0 0 1 1566 326", "none", "#f0d47a", 4, op(.3))
    b += path("M1364 520 A208 208 0 0 1 1572 312", "none", "#8ad8a0", 4, op(.3))
    b += sea(530, "#8ab8b8", "#4f8a92", seed=21, waves=0, foam="#f4fbfb")
    b += ell(700, 560, 260, 12, "#f0d8d0", op(.35)) + ell(1150, 556, 220, 10, "#f2dcc8", op(.35))
    b += _b6_swells(540, 900, 21, 60, "#f0f8f8", .35)
    b += distant_ship(360, 528, .9, "#efe6d0")
    b += rect(0, 528, W, 3, "#f4f8f0", 0, op(.6))
    return b


# ---------------------------------------------------------------- III.17, the flying fish
def _b6_flying_fish(x, y, ang, s=1.0):
    """A flying fish leaving the water: silver body, long translucent wing-fins, a splash trail; bow to the right, tilted by ang degrees."""
    body = ell(0, 0, 24, 7, "#d8dee6") + ell(-4, -2, 14, 3, "#ffffff", op(.8))
    body += path("M-6 -2 L-34 -30 L-30 -2 Z", "#e6f2ff", e=op(.6)) + path("M4 -2 L40 -32 L36 -4 Z", "#e6f2ff", e=op(.6))
    body += path("M-6 0 L-18 26 L-14 2 Z", "#c8d2dc") + path("M26 0 L38 -10", "none", "#c8d2dc", 3)
    body += path("M-30 4 Q-50 6 -70 14", "none", "#ffffff", 3, op(.5)) + circ(-72, 14, 3, "#ffffff", op(.4))
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({ang})">' + g(body, 0, 0, s) + "</g>"


def b6_flying_fish_sapphire_sea():
    b = vgrad(0, 0, W, 306, "#3a8ae0", "#9fd0f4")
    b += cloud(300, 120, .7, "#ffffff", .9) + cloud(1100, 70, .6, "#ffffff", .85)
    b += vgrad(0, 300, W, 600, "#2a5ec8", "#0b2a78", "#0a1f60")
    b += _b6_swells(310, 900, 33, 90, "#7fb0f0", .5)
    r = R(34)
    for _ in range(40):
        x, y = r.uniform(0, W), r.uniform(340, 900)
        t = (y - 300) / 600
        b += path(f"M{x:.0f} {y:.0f} q{10 + t * 30:.0f} {-4 - t * 8:.0f} {18 + t * 40:.0f} 0", "none", "#ffffff", 2 + t * 3, op(f"{r.uniform(.3, .7):.2f}"))
    # five flying fish leaving a wave in the middle distance
    b += path("M520 520 Q560 490 610 500 Q640 506 660 520 Q630 530 590 528 Q550 530 520 520 Z", "#4a8ee0", e=op(.7))
    fish = [(560, 470, -22, .8), (640, 430, -18, .75), (716, 404, -12, .7), (792, 420, -6, .72), (862, 452, 4, .78)]
    for fx, fy, fa, fs in fish:
        b += _b6_flying_fish(fx, fy, fa, fs)
        b += circ(fx - 40, fy + 18, 4, "#ffffff", op(.6)) + circ(fx - 58, fy + 22, 3, "#ffffff", op(.45))
    # a dark shark fin in the right foreground, a pale wake
    b += path("M1300 880 C1312 800 1330 740 1348 700 C1352 744 1374 800 1402 860 Z", "#0a1028")
    b += path("M1402 860 Q1450 830 1600 800", "none", "#ffffff", 3, op(.5)) + path("M1348 700 Q1372 620 1420 560", "none", "#ffffff", 2, op(.35))
    return b


# ---------------------------------------------------------------- III.19, Porto Praya
def b6_porto_praya_cliffs():
    b = vgrad(0, 0, W, 470, "#8fbee6", "#d8ecf6", "#fbf6e6")
    # the red clay island: tiers of cliffs on both sides, the dry valley between
    b += path("M0 70 L240 52 L320 170 L400 260 L380 470 L0 470 Z", "#a8553a")
    b += path("M0 150 L300 140 L340 230 L260 300 L0 300 Z", "#b8653e", e=op(.8))
    b += path("M0 330 L260 330 L290 400 L0 410 Z", "#c0764a", e=op(.8))
    b += path("M1600 110 L1280 118 L1200 230 L1140 380 L1200 470 L1600 470 Z", "#b5603e")
    b += path("M1600 260 L1360 260 L1300 340 L1600 360 Z", "#c8784c", e=op(.7))
    b += path("M1190 470 L1240 430 L1200 392 L1260 344 L1220 304 L1290 254 L1250 214 L1310 166 L1296 118", "none", "#e8dcc0", 7)
    b += rect(1260, 66, 150, 52, "#f4efe2") + rect(1300, 38, 60, 30, "#f4efe2") + rect(1420, 74, 60, 44, "#f4efe2")
    b += rect(1292, 80, 22, 20, "#b8483a") + rect(1372, 80, 22, 20, "#b8483a")
    # the valley floor and the dark trees in a cleft
    b += path("M560 460 L640 300 L760 270 L840 280 L960 340 L1020 460 Z", "#c9a06a")
    b += path("M560 460 L640 300 L760 270 L840 280 L960 340 L1020 460 Z", "none", "#7a5a3a", 2, op(.5))
    b += ell(1010, 316, 56, 30, "#2e5a34") + ell(1060, 340, 40, 22, "#3a6a3c") + ell(950, 340, 36, 20, "#2e5a34")
    # a faint row of distant islands on the horizon
    b += path("M1000 470 C1040 452 1080 448 1120 470 Z", "#4a5a8a", e=op(.6)) + path("M1440 470 C1470 456 1520 452 1560 470 Z", "#4a5a8a", e=op(.6))
    # the sea: turquoise near the shore, deeper out
    b += vgrad(0, 470, W, 330, "#5cc8c4", "#2a9ab8", "#1a5a98")
    b += _b6_swells(490, 800, 44, 36, "#c8f0f0", .45)
    # a tiny empty rocky islet at the left, in the sea
    b += ell(330, 520, 70, 16, "#5a4a3c") + ell(300, 512, 26, 12, "#6a5a4a")
    # the sandy shore and the surf
    b += path("M560 466 L1020 466 L1000 484 L580 484 Z", "#e8dcc0")
    b += path("M560 478 Q640 468 720 478 T880 478 T1040 478", "none", "#ffffff", 9, op(.85))
    # the lean palms, the reed huts and the white building
    for px, ph, lean in ((620, 130, 14), (690, 150, -10), (760, 120, 8), (860, 140, -12), (940, 118, 10)):
        b += _b6_palm(px, 470, ph, lean, "#4a6a30")
    b += path("M640 470 L672 436 L704 470 Z", "#9a7448") + path("M720 470 L748 440 L776 470 Z", "#8a6a40")
    b += rect(1030, 410, 60, 60, "#f8f4ea") + path("M1024 412 L1060 384 L1096 412 Z", "#c8c0a8")
    # the frigate's bulwark in the foreground
    b += rect(0, 800, W, 100, "#e6dccb") + rect(0, 796, W, 8, "#d9c07a") + rect(0, 896, W, 4, "#b8a888")
    b += "".join(rect(x, 818, 46, 30, "#2a2622") for x in range(120, W, 220))
    b += _b6_coil(120, 862, 60)
    return b


def _b6_coil(x, y, r, col="#b88a4a"):
    """A coil of rope lying on the deck."""
    b = ""
    for i in range(5):
        k = 1 - i * .16
        b += ell(x, y, r * k, r * .28 * k, "none", f'stroke="{col}" stroke-width="7"')
    return b


# ---------------------------------------------------------------- III.29, the oasis valley
def b6_oasis_valley():
    b = vgrad(0, 0, W, 520, "#7ab8e6", "#cfe8f6", "#f4ecd2")
    # tawny rock walls on both sides, the green valley between them
    b += path("M-20 0 L-20 560 L120 540 L260 420 L380 360 L520 300 L560 260 L540 0 Z", "#b8925a")
    b += path("M0 300 L180 260 L300 350 L220 470 L0 480 Z", "#9a7444", e=op(.7))
    b += path("M1620 0 L1620 560 L1480 530 L1340 430 L1220 360 L1080 300 L1040 260 L1060 0 Z", "#c49a60")
    b += path("M1600 280 L1420 240 L1300 340 L1400 470 L1600 470 Z", "#a8844e", e=op(.7))
    b += path("M560 260 L1040 260 L1120 520 L500 520 Z", "#4f7a3a")
    # distant tawny plateaus between the cliffs and the valley
    b += path("M0 470 L300 440 L560 470 L560 560 L0 560 Z", "#d8b880", e=op(.85))
    b += path("M1600 470 L1300 440 L1040 470 L1040 560 L1600 560 Z", "#d8b880", e=op(.85))
    b += path("M300 600 L560 560 L1040 560 L1300 600 L1600 620 L1600 900 L0 900 L0 620 Z", "#3f6a30")
    # sunbeams cutting through the leaves
    for x0, x1, o in ((620, 760, .10), (900, 1000, .08), (1180, 1260, .07)):
        b += path(f"M{x0} 0 L{x0 + 70} 0 L{x1 + 180} 900 L{x1} 900 Z", "#ffe9a0", e=op(o))
    # the rear row of trees (smaller)
    for x, base, h in ((600, 520, 170), (700, 512, 140), (820, 518, 190), (940, 512, 150), (1020, 520, 160)):
        b += _b6_palm(x, base, h, lean=-8 if x < 800 else 10, col="#3e7a3a")
    b += _b6_round_tree(660, 548, 70, ("#2a5a2c", "#3a6e36"), seed=5)
    b += _b6_round_tree(980, 552, 80, ("#2a5a2c", "#3a6e36", "#4c7e3e"), seed=6)
    # the middle row: banana plants, a fig, a mango
    b += _b6_banana(560, 650, 220, seed=3) + _b6_banana(1080, 660, 230, seed=4)
    b += _b6_round_tree(860, 640, 110, ("#3a6e34", "#4a8040", "#2e5a2c"), seed=7)
    b += _b6_round_tree(1220, 620, 90, ("#2e5a2c", "#406e3a"), seed=8)
    # the front row: palms with nut clusters, a papaya, a tamarind, flowers
    b += _b6_palm(240, 790, 360, lean=24, col="#2e6a34") + _b6_palm(1400, 800, 340, lean=-30, col="#2e6a34")
    for cx in (238, 1398):
        b += circ(cx + 4, 470, 10, "#6a4a22") + circ(cx + 14, 476, 10, "#6a4a22")
    b += _b6_round_tree(170, 760, 120, ("#4a7a3a", "#5a8a44"), seed=9)  # a fig with wide leaves
    b += rect(1280, 640, 10, 170, "#7a5a3a") + ell(1290, 640, 56, 22, "#4a7a3a") + ell(1306, 620, 40, 18, "#5a8a44") + circ(1300, 690, 9, "#e8a040") + circ(1318, 700, 8, "#f0b050")
    for fx, fy in ((120, 620), (300, 660), (700, 720), (1160, 760), (1480, 690), (430, 820), (1000, 780)):
        b += circ(fx, fy, 9, "#e04a3a") + circ(fx + 14, fy + 6, 8, "#f07a3a") + circ(fx - 8, fy + 10, 6, "#e8a040")
    # the dusty path winding up from the front
    b += path("M860 900 C820 860 900 820 840 780 C800 740 860 690 820 650", "none", "#d8b888", 44, op(.9))
    b += path("M860 900 C820 860 900 820 840 780 C800 740 860 690 820 650", "none", "#f0d8a8", 6, op(.6))
    # the stream bed in the foreground with a trickle of water and wet stones
    b += path("M300 900 C420 880 520 860 640 880 C760 900 880 870 1000 890 C1120 900 1200 896 1300 900 L1300 900 L300 900 Z", "#7ab8c8")
    b += path("M300 900 C420 880 520 860 640 880 C760 900 880 870 1000 890", "none", "#c8ecf0", 4, op(.8))
    b += _b6_stream_stones(77, 880, 900, 16)
    return b


# ---------------------------------------------------------------- III.34, the doldrums
def b6_becalmed_equator():
    b = vgrad(0, 0, W, 560, "#b8cfdc", "#f2ecc8", "#fff8e0")
    b += glow(1250, 140, 500, "#fff6d0", .9) + sun(1250, 140, 70, "#fffbe8")
    # thin motionless cirrus streaks
    for y, x0, x1, o in ((260, 200, 760, .5), (320, 560, 1200, .45), (200, 900, 1400, .4), (400, 80, 480, .35)):
        b += path(f"M{x0} {y} Q{(x0 + x1) / 2:.0f} {y - 10} {x1} {y + 2}", "none", "#ffffff", 4, op(o))
    # the hot haze at the horizon, with no clear edge
    b += rect(0, 500, W, 70, "#fbf6dc", 0, op(.55))
    b += sea(560, "#e8dcb0", "#8a9aa8", seed=5, waves=0)
    b += rect(0, 556, W, 26, "#fbf6dc", 0, op(.4))
    # the mirror of the ship in the still water, then the ship itself
    # mirror about the waterline y=600
    b += f'<g transform="translate(0 1200) scale(1 -1)" opacity=".28">{frigate(920, 600, s=.9, sails=True)}</g>'
    b += frigate(920, 600, s=.9, sails=True)
    # the faintest long ripples, no splashes
    b += "".join(path(f"M{x:.0f} {y:.0f} q60 -2 120 0", "none", "#8a9aa8", 1.5, op(".25")) for x, y in ((140, 740), (420, 780), (1260, 800), (1100, 840), (300, 860), (720, 880)))
    return b

#!/usr/bin/env python3
"""Notes from the House of the Dead, block 10: the illustrations WITHOUT people (1600x900 flat-colour SVG bodies; artlib.svg wraps them).
hospital_yellow: the military hospital from the road; ward_green_beds: the green beds in one-point perspective; tea_table: the bedside still life;
fetters_on_floor: the leg-irons by a bed; empty_cot_straw: the bare cot in the last light."""
import math
from dead_common import *

ZF = 9.6                       # depth of the far wall of the ward (Z = 1 is the near edge of the picture)
BED_H, HEAD_H = 120, 230       # frame height and headboard height of a ward bed (picture units)


def _p(X, Z, hgt=0.0):
    """Ward point: X from -1 (left wall) to 1 (right wall), Z depth, hgt above the floor. Vanishing point at (800, 420)."""
    return (800 + X * 800 / Z, 420 + (480 - hgt) / Z)


def _poly(pts, f, e=""):
    return path("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z", f, None, 0, e)


def _pl(pts, col, w, e=""):
    return path("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts), "none", col, w, e)


def _stain(X, Z, hgt, r, col="#6a5a40", o=.12):
    x, y = _p(X, Z, hgt)
    return ell(x, y, r / Z, r * 1.2 / Z, col, op(o))


def _shell(ceil, wl, wr, far, floor):
    """ceiling, left wall, right wall, far wall and floor of the ward"""
    b = _poly([_p(-1, 1, 860), _p(1, 1, 860), _p(1, ZF, 860), _p(-1, ZF, 860)], ceil)
    b += _poly([_p(-1, 1, 860), _p(-1, ZF, 860), _p(-1, ZF, 0), _p(-1, 1, 0)], wl)
    b += _poly([_p(1, 1, 860), _p(1, ZF, 860), _p(1, ZF, 0), _p(1, 1, 0)], wr)
    b += _poly([_p(-1, ZF, 860), _p(1, ZF, 860), _p(1, ZF, 0), _p(-1, ZF, 0)], far)
    b += _poly([_p(-1, 1, 0), _p(1, 1, 0), _p(1, ZF, 0), _p(-1, ZF, 0)], floor)
    return b


def _ward_window(z0, z1, frost="#eef4f7", clear="#9fb7c6"):
    """tall window on the left wall: frosted upper panes, clear lower panes, iron grating lines"""
    b = _poly([_p(-1, z0 - .04, 712), _p(-1, z1 + .04, 712), _p(-1, z1 + .04, 292), _p(-1, z0 - .04, 292)], "#f1efe6")
    b += _poly([_p(-1, z0, 690), _p(-1, z1, 690), _p(-1, z1, 520), _p(-1, z0, 520)], frost)
    b += _poly([_p(-1, z0, 508), _p(-1, z1, 508), _p(-1, z1, 306), _p(-1, z0, 306)], clear)
    zm = (z0 + z1) / 2
    b += _pl([_p(-1, zm, 690), _p(-1, zm, 306)], "#f1efe6", 5)
    for f in (.2, .8):
        zx = z0 + (z1 - z0) * f
        b += _pl([_p(-1, zx, 690), _p(-1, zx, 306)], "#3c4048", 2, op(.55))
    return b


def _bed(side, z0, z1, top, side_col, stripes=False):
    """one ward bed: head against the wall (side -1 left, +1 right), foot towards the aisle; z0..z1 = its depth span"""
    xw, xa = side * .98, side * .42
    b = _poly([_p(xw, z0, 0), _p(xa, z0, 0), _p(xa, z1, 0), _p(xw, z1, 0)], "#000000", op(.3))
    b += _poly([_p(xw, z0, 0), _p(xw, z1, 0), _p(xw, z1, HEAD_H), _p(xw, z0, HEAD_H)], side_col)
    b += _poly([_p(xa, z0, 0), _p(xa, z1, 0), _p(xa, z1, BED_H), _p(xa, z0, BED_H)], side_col)
    b += _poly([_p(xw, z0, 0), _p(xa, z0, 0), _p(xa, z0, BED_H), _p(xw, z0, BED_H)], side_col)
    b += _poly([_p(xw, z0, BED_H), _p(xa, z0, BED_H), _p(xa, z1, BED_H), _p(xw, z1, BED_H)], top)
    if stripes:
        for k in (1, 2, 3):
            zs = z0 + (z1 - z0) * k / 4
            b += _pl([_p(xw, zs, BED_H), _p(xa, zs, BED_H)], "#e8ecf0", 3, op(.55))
    b += _poly([_p(side * .95, z0 + .05, BED_H + 10), _p(side * .8, z0 + .05, BED_H + 10),
                _p(side * .8, z1 - .05, BED_H + 10), _p(side * .95, z1 - .05, BED_H + 10)], "#efebe0")
    return b


def _night_table(side, z):
    """small bedside table in the aisle with a pewter bowl and a mug under a white towel"""
    xa, xb = side * .36, side * .27
    b = _poly([_p(xa, z, 0), _p(xb, z, 0), _p(xb, z, 96), _p(xa, z, 96)], "#7a5a36")
    b += _poly([_p(xa, z, 96), _p(xb, z, 96), _p(xb, z + .16, 96), _p(xa, z + .16, 96)], "#9a7444")
    cx, cy = _p(side * .32, z + .08, 100)
    s = 1 / z
    b += ell(cx, cy, 16 * s, 5 * s, "#c8ccd2") + ell(cx, cy - 4 * s, 13 * s, 3.6 * s, "#e8ecf0")
    mx, my = _p(side * .3, z + .13, 100)
    b += rect(mx - 6 * s, my - 16 * s, 12 * s, 16 * s, "#b8bcc2", 2) + rect(mx - 7 * s, my - 19 * s, 14 * s, 5 * s, "#f6f4ee", 1)
    return b


def _birch(x, base, h, lean, seed, col="#262220"):
    """bare birch: dark trunk with pale bark patches and bare branches"""
    r = R(seed)
    k_ = h / 500
    b = line(x, base, x + lean, base - h, col, 14)
    for k in range(8):
        t = .22 + k * .09
        bx, by = x + lean * t, base - h * t
        sd = 1 if k % 2 else -1
        b += line(bx, by, bx + sd * r.uniform(40, 120) * k_, by - r.uniform(50, 130) * k_, col, 6 + 4 * (1 - t))
        b += line(bx - 3, by + 10, bx + 2, by - 10, "#e0dacd", 5, op(.65))
    b += line(x + lean, base - h, x + lean + 30, base - h - 70, col, 6) + line(x + lean, base - h, x + lean - 40, base - h - 60, col, 5)
    return b


# ---------------------------------------------------------------- the military hospital from the road
def hospital_yellow():
    b = vgrad(0, 0, W, 480, "#868b90", "#b8bcb9", "#dcd3b0")          # low overcast, warmer near the horizon
    b += glow(820, 470, 820, "#f2e4b2", .32)
    b += ell(330, 110, 640, 30, "#ffffff", op(.14)) + ell(1140, 180, 780, 36, "#ffffff", op(.12)) + ell(640, 290, 980, 26, "#ffffff", op(.10))
    b += hill(452, "#8c8a74", 4, 12) + hill(486, "#7b7a66", 9, 10)                   # bare steppe
    b += ell(200, 486, 170, 10, "#e4e6e2", op(.8)) + ell(1260, 470, 140, 8, "#e4e6e2", op(.7))
    b += tufts(3, 470, 520, 30, "#6e6a58")
    b += palisade(20, 200, 500, h=36, col="#5e5040", seed=7)                          # the fortress palisade, far away
    # chimneys (one with smoke), then the long iron-roofed building
    b += rect(1010, 344, 26, 52, "#6a5244") + rect(1004, 336, 38, 8, "#3a2e28")
    b += rect(330, 340, 26, 58, "#6a5244") + rect(324, 332, 38, 8, "#3a2e28")
    b += ell(343, 320, 16, 9, "#d0d0cc", op(.55)) + ell(356, 300, 22, 11, "#d4d4d0", op(.45)) + ell(372, 276, 28, 13, "#d8d8d4", op(.3))
    b += vgrad(120, 430, 1360, 130, "#d4ac5c", "#b58a40")
    b += rect(120, 430, 1360, 8, "#00000040") + rect(120, 520, 1360, 32, "#000000", 0, op(.08))
    b += _poly([(96, 432), (120, 396), (1480, 396), (1504, 432)], "#3d4a3a")
    for x in range(140, 1480, 46):
        b += line(x, 398, x + (x - 800) * .02, 430, "#26302a", 2, op(.5))
    b += line(120, 398, 1480, 398, "#6c7a66", 3, op(.6))
    for x in range(150, 1440, 62):
        if 700 < x < 880:
            continue
        b += rect(x - 4, 458, 42, 52, "#f4f1e8", 2) + rect(x, 462, 34, 44, "#6e7e86")
        b += rect(x, 462, 34, 20, "#8a9aa2", 0, op(.5)) + rect(x, 483, 34, 2, "#f4f1e8") + line(x + 17, 462, x + 17, 506, "#f4f1e8", 2)
        b += rect(x - 8, 508, 50, 6, "#f4f1e8")
    b += rect(776, 470, 56, 82, "#6e4e34") + rect(776, 462, 56, 8, "#f4f1e8")          # the entrance in the middle
    # doctor's house at the far right, and a low outbuilding in front of the wall
    b += rect(1498, 470, 130, 90, "#d8c08e") + _poly([(1488, 470), (1550, 424), (1636, 470)], "#4a5044")
    b += rect(1516, 492, 22, 30, "#6e7e86") + rect(1566, 492, 22, 30, "#6e7e86")
    b += rect(1380, 510, 96, 50, "#7a6a58") + _poly([(1370, 512), (1428, 486), (1486, 512)], "#3a3e36")
    # ground: half-melted snow over dark earth
    b += vgrad(0, 552, W, 348, "#7d6b53", "#3c3026")
    for x, y, rx, ry in ((180, 640, 110, 22), (470, 700, 70, 16), (1300, 700, 120, 24), (1020, 780, 90, 18), (360, 840, 130, 26)):
        b += ell(x, y, rx, ry, "#e4e7e6", op(.9)) + ell(x + 10, y + 4, rx * .6, ry * .5, "#f6f8f8", op(.8)) + ell(x - 40, y - 6, rx * .25, ry * .2, "#4a3c30", op(.45))
    b += _poly([(260, 900), (1340, 900), (900, 618), (700, 618)], "#5e4c3a", op(.5))            # the trodden road
    b += _pl([(560, 900), (782, 604)], "#2a1e14", 12, op(.55)) + _pl([(1040, 900), (818, 604)], "#2a1e14", 12, op(.55))
    b += _pl([(566, 900), (788, 604)], "#9a8468", 3, op(.4)) + _pl([(1046, 900), (824, 604)], "#9a8468", 3, op(.4))
    for x, y, rx, ry in ((360, 760, 170, 26), (1180, 830, 200, 30), (900, 668, 86, 12)):
        b += ell(x, y, rx, ry, "#a9b6bc") + ell(x, y - 3, rx * .8, ry * .6, "#d8e0e2", op(.7)) + line(x - rx * .5, y + 2, x + rx * .4, y + 2, "#f2f6f6", 2, op(.7))
    b += tufts(5, 700, 890, 16, "#8a8266")
    # the grey board fence in front, with the open gate in the middle
    for x0, x1 in ((120, 728), (872, 1480)):
        b += rect(x0, 548, x1 - x0, 34, "#8d8f8a")
        for x in range(x0, x1, 14):
            b += rect(x, 548, 9, 36, "#7b7d77") + rect(x + 9, 548, 2, 36, "#5e605b")
        b += rect(x0, 562, x1 - x0, 4, "#5e605a")
        for x in range(x0, x1 + 1, 124):
            b += rect(x - 4, 534, 12, 56, "#5a4e42")
    b += _poly([(742, 548), (786, 552), (770, 628), (738, 616)], "#7f8078") + _poly([(858, 548), (814, 552), (830, 628), (862, 616)], "#7f8078")
    b += _pl([(760, 552), (750, 616)], "#5e605a", 2) + _pl([(836, 552), (846, 616)], "#5e605a", 2)
    b += rect(732, 520, 14, 70, "#5a4e42") + rect(856, 520, 14, 70, "#5a4e42")
    # bare birches
    b += _birch(70, 900, 640, 40, 11) + _birch(250, 640, 330, 18, 12) + _birch(1560, 900, 600, -34, 13) + _birch(1452, 600, 260, 12, 14)
    return b


# ---------------------------------------------------------------- the ward of green beds, one-point perspective
def ward_green_beds():
    b = _shell("#dadbd0", "#cbcfc0", "#b4b8aa", "#c6c9bb", "#9c7448")
    # worn plank floor: the aisle is darkest
    b += _poly([_p(-.42, 1, 0), _p(.42, 1, 0), _p(.42, ZF, 0), _p(-.42, ZF, 0)], "#4a2e18", op(.3))
    for X in (-.75, -.5, -.25, 0, .25, .5, .75):
        b += _pl([_p(X, 1, 0), _p(X, ZF, 0)], "#4a2e18", 2, op(.35))
    for z in (1.3, 1.9, 2.7, 3.8, 5.1, 6.6, 8.2):
        b += _pl([_p(-1, z, 0), _p(1, z, 0)], "#4a2e18", 2, op(.3))
    for X in (-.5, 0, .5):
        b += _pl([_p(X, 1, 860), _p(X, ZF, 860)], "#7e7e74", 6, op(.6))
    # green wainscot and whitewash stains
    b += _poly([_p(-1, 1, 0), _p(-1, ZF, 0), _p(-1, ZF, 170), _p(-1, 1, 170)], "#6f8d6a")
    b += _pl([_p(-1, 1, 170), _p(-1, ZF, 170)], "#4c6a4a", 4)
    b += _poly([_p(1, 1, 0), _p(1, ZF, 0), _p(1, ZF, 170), _p(1, 1, 170)], "#5e7a5c")
    b += _stain(-1, 4.1, 420, 120) + _stain(-1, 7.4, 300, 90) + _stain(1, 2.8, 520, 110) + _stain(1, 6.2, 260, 100) + _stain(0, 9.4, 600, 70)
    # light from the tall windows on the left wall, falling across the floor
    wins = [(1.7, 2.5), (3.1, 3.9), (4.6, 5.4), (6.2, 7.0)]
    for z0, z1 in wins:
        b += _poly([_p(-1, z0, 0), _p(-.4, z0 + .6, 0), _p(-.4, z1 + .6, 0), _p(-1, z1, 0)], "#dfe9f2", op(.16))
    for z0, z1 in wins:
        b += _ward_window(z0, z1)
    # the stove in the far corner, with its pipe to the ceiling
    b += rect(729, 378, 5, 44, "#8a8478")
    b += stove(*_p(-.88, 9.4, 0), 0.2)
    # the heavy iron-bolted door at the near right edge
    b += _poly([_p(1, 1.02, 0), _p(1, 1.42, 0), _p(1, 1.42, 760), _p(1, 1.02, 760)], "#4f4c48")
    b += _poly([_p(1, 1.0, 0), _p(1, 1.44, 0), _p(1, 1.44, 772), _p(1, 1.0, 772)], "#2e2a28", op(.5))
    b += circ(*_p(1, 1.22, 400), 5, "#9a9aa0") + _pl([_p(1, 1.1, 300), _p(1, 1.34, 300)], "#2a2a2a", 6)
    # the lamp hanging from the ceiling, not yet lit
    cx, cy = _p(0, 3.4, 700)
    b += line(cx, 308, cx, cy - 22, "#3a3430", 2)
    b += path(f"M{cx-30:.0f} {cy:.0f} L{cx+30:.0f} {cy:.0f} L{cx+18:.0f} {cy-22:.0f} L{cx-18:.0f} {cy-22:.0f} Z", "#6e6c64")
    # the beds, back to front: green frames, grey cloth, some unmade, each with its night table
    rows = [(1.5 + .7 * k, side, k) for side in (-1, 1) for k in range(11)]
    for z0, side, k in sorted(rows, reverse=True):
        unmade = k in (2, 6)
        if unmade:
            top = "#8e9088"
        elif k % 3 == 1:
            top = "#8fa0a8"
        else:
            top = "#a9aca0"
        b += _bed(side, z0, z0 + .4, top, "#6a8f66", stripes=(k % 3 == 1 and not unmade))
        b += _night_table(side, z0 + .02)
    return b


# ---------------------------------------------------------------- the bedside tea table
def tea_table():
    b = vgrad(0, 0, W, 742, "#dcdad0", "#b9b6a6")                    # whitewash wall
    b += ell(600, 220, 140, 40, "#8a7a60", op(.08)) + ell(1200, 150, 160, 50, "#8a7a60", op(.08)) + ell(760, 560, 120, 30, "#8a7a60", op(.08))
    b += glow(230, 210, 440, "#fff6e0", .35)
    # the window at the left, with its grating shadows thrown on the wall
    b += rect(78, 78, 304, 270, "#6e5e4c", 4) + vgrad(92, 92, 276, 244, "#f0f4ea", "#c4d6cc")
    b += rect(224, 92, 10, 244, "#6e5e4c") + rect(92, 206, 276, 10, "#6e5e4c")
    for xb in (120, 210, 300):
        b += line(xb + 210, 86, xb + 232, 360, "#2a2420", 10, op(.16))
    for yb in (150, 260):
        b += line(300, yb + 60, 690, yb + 80, "#2a2420", 10, op(.14))
    # the floor of dark worn planks, and the skirting
    b += vgrad(0, 742, W, 158, "#5a4030", "#2a1e16") + rect(0, 726, W, 16, "#9c9078")
    for y in (770, 800, 835, 870):
        b += line(0, y, W, y + 2, "#1e140e", 3, op(.4))
    b += ell(230, 740, 150, 20, "#fff4d8", op(.12))
    # the green-painted bed at the right, its striped cover thrown back over the canvas blanket
    b += rect(1110, 560, 500, 130, "#9ec49a") + rect(1110, 560, 500, 10, "#6f9a6a")
    b += rect(1120, 690, 22, 70, "#6f9a6a") + rect(1560, 690, 22, 70, "#6f9a6a")
    b += _poly([(1290, 560), (1600, 520), (1600, 556), (1310, 590)], "#b9ad92")
    b += _pl([(1320, 572), (1600, 536)], "#9a8e74", 2, op(.6))
    b += _poly([(1110, 420), (1600, 380), (1600, 520), (1290, 560), (1190, 548), (1110, 470)], "#7f93a8")
    for k in range(5):
        y0 = 418 + k * 28
        b += _pl([(1110, y0), (1600, y0 - 40)], "#a8b8c8", 6, op(.55))
    # the table: top, legs, shelf
    b += rect(372, 610, 26, 150, "#4a3018") + rect(1000, 610, 26, 150, "#4a3018")
    b += _poly([(380, 540), (1020, 540), (1060, 590), (340, 590)], "#8a5a30")
    for k in range(6):
        b += line(360 + k * 110, 548, 400 + k * 110, 584, "#5a3a1e", 2, op(.3))
    b += rect(340, 590, 720, 20, "#6a4220") + rect(386, 686, 640, 14, "#6a4a2a")
    # on the shelf: a tin mug and a jug of kvass
    b += rect(486, 630, 30, 56, "#b8bcc0", 3) + ell(501, 630, 15, 4, "#8a9096") + path("M516 644 q14 0 10 16 q-4 10 -12 8", "none", "#8a9096", 4)
    b += path("M812 686 L812 640 Q812 616 840 614 Q868 616 868 640 L868 686 Z", "#5a2a12") + ell(840, 614, 12, 4, "#3a1c0a")
    b += line(820, 650, 820, 680, "#a0603a", 3, op(.5)) + path("M868 636 q20 4 16 22 q-4 14 -18 14", "none", "#5a2a12", 6)
    # on the table top
    b += ell(560, 558, 58, 9, "#2a1a0c", op(.4))
    b += path("M518 500 L602 500 Q612 530 606 556 Q560 572 514 556 Q508 530 518 500 Z", "#44444a")       # dented iron pot
    b += ell(560, 500, 46, 8, "#5c5c62") + ell(580, 528, 9, 5, "#2a2a2e") + path("M530 512 Q526 532 534 546", "none", "#8a8a92", 4, op(.6))
    b += path("M604 508 C640 480 664 496 648 512", "none", "#3a3a3e", 8)
    b += ell(740, 556, 22, 5, "#9a8a70", op(.4))
    b += path("M716 500 L764 500 L760 552 Q740 562 720 552 Z", "#f4f0e4")                              # thick white cup
    b += ell(740, 552, 20, 4, "#d8d0bc") + ell(740, 500, 24, 6.5, "#6a3a1a") + ell(740, 500, 24, 6.5, "none", 'stroke="#e8e2d2" stroke-width="3"')
    b += _poly([(762, 500), (768, 504), (762, 507)], "#c8bfa8") + path("M762 512 q22 -4 14 14 q-6 8 -16 6", "none", "#f4f0e4", 5)
    b += path("M735 486 C726 466 746 456 736 436 C728 418 746 410 738 388", "none", "#ffffff", 3, op(.55))
    b += path("M750 486 C744 472 758 462 752 446", "none", "#ffffff", 3, op(.4))
    b += _poly([(796, 558), (850, 558), (846, 520), (800, 520)], "#d8b870") + _poly([(800, 520), (846, 520), (838, 506), (804, 506)], "#b89050")
    b += rect(806, 528, 30, 14, "#f4f0e4", 2) + circ(818, 512, 2, "#3a2a14") + circ(832, 510, 2, "#3a2a14")   # opened tea packet
    b += _poly([(872, 556), (936, 556), (930, 540), (878, 540)], "#f4f0e4")                              # sugar on paper
    b += rect(884, 530, 16, 10, "#fbfbf6", 3) + rect(906, 526, 14, 10, "#fbfbf6", 3) + rect(896, 542, 14, 9, "#fbfbf6", 3)
    b += path("M956 556 L1008 556 Q1004 584 982 586 Q960 584 956 556 Z", "#9aa0a8") + ell(982, 556, 26, 7, "#c4c8ce") + ell(982, 558, 20, 5, "#5a6068")
    b += _pl([(964, 566), (972, 580)], "#e0e4e8", 3, op(.6))                                              # pewter bowl
    b += _poly([(1022, 548), (1054, 540), (1058, 556), (1026, 566)], "#e8e4d8") + _pl([(1030, 552), (1050, 547)], "#b8b4a8", 2)   # folded towel
    b += path("M420 552 L462 538 L488 540", "none", "#d8c0a0", 7) + ell(494, 532, 11, 10, "#a86a40")     # clay pipe
    b += path("M440 566 q30 -20 56 4 q-4 26 -40 22 q-18 -4 -16 -26 Z", "#6a4a2a") + path("M462 568 q14 -4 22 6", "none", "#b8905a", 3)   # pouch
    # the steam from the cup is in the picture above; a thin shine on the table edge
    b += _pl([(380, 541), (1020, 541)], "#c8a070", 2, op(.5))
    # light falling from the window onto the table and the floor
    b += _poly([(90, 340), (370, 340), (520, 740), (220, 740)], "#fff4d8", op(.12))
    return b


# ---------------------------------------------------------------- the fetters on the floor
def _cubic(p0, p1, p2, p3, t):
    u = 1 - t
    x = u ** 3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t ** 3 * p3[0]
    y = u ** 3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t ** 3 * p3[1]
    dx = 3 * u * u * (p1[0] - p0[0]) + 6 * u * t * (p2[0] - p1[0]) + 3 * t * t * (p3[0] - p2[0])
    dy = 3 * u * u * (p1[1] - p0[1]) + 6 * u * t * (p2[1] - p1[1]) + 3 * t * t * (p3[1] - p2[1])
    return x, y, math.degrees(math.atan2(dy, dx))


def _fetter_ring(cx, cy, rx, ry):
    b = ell(cx + 8, cy + 18, rx + 4, ry + 4, "#000000", op(.35))
    b += ell(cx, cy, rx, ry, "none", 'stroke="#262b34" stroke-width="22"')
    b += path(f"M{cx - rx * .86:.0f} {cy - ry * .5:.0f} A{rx} {ry} 0 0 1 {cx + rx * .86:.0f} {cy - ry * .5:.0f}", "none", "#b8c6d8", 4, op(.8))
    b += circ(cx - rx, cy, 7, "#4a505c") + circ(cx + rx, cy, 7, "#4a505c") + circ(cx - rx, cy, 3, "#8a94a2")
    return b


def fetters_on_floor():
    b = '<defs><filter id="fz10" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="5"/></filter></defs>'
    b += vgrad(0, 0, W, 560, "#1b2432", "#2e3a4e")                         # dusk-blue wall
    b += "".join(line(x, 0, x, 560, "#0c1420", 4, op(.35)) for x in range(160, W, 260))
    b += glow(275, 200, 280, "#8ab0e0", .25)
    b += window_barred(110, 70, 330, 260, night=True) + rect(118, 78, 314, 244, "#5f86b8", 0, op(.3))
    b += rect(100, 330, 350, 14, "#4a3a2c", 4)
    b += glow(1450, 350, 90, "#ffb860", .5) + circ(1450, 350, 6, "#ffd08a")                  # the tiny night-light
    # the bed foot far behind, out of focus
    bed = (rect(860, 420, 740, 28, "#4f7a5a", 6) + rect(860, 448, 740, 200, "#8e8e8a", 12)
           + rect(860, 630, 740, 22, "#6f6f6c") + rect(846, 420, 24, 232, "#466c52", 4) + rect(1586, 420, 24, 232, "#466c52", 4))
    b += f'<g filter="url(#fz10)">{bed}</g>'
    # the floor of dark ochre planks
    b += vgrad(0, 560, W, 340, "#4c3622", "#170f0a") + line(0, 560, W, 560, "#0e0806", 4, op(.5))
    for y, sl in ((600, 4), (640, 6), (690, 8), (750, 10), (820, 14)):
        b += line(0, y, W, y + sl, "#0e0806", 3, op(.45))
    # the cold blue light from the barred window and the bar shadows on the floor
    b += _poly([(95, 560), (564, 560), (760, 900), (60, 900)], "#8aa8d0", op(.26))
    for f in (.25, .5, .75):
        xs, xb = 95 + 469 * f, 60 + 700 * f
        b += line(xs, 560, xb, 900, "#0a0c14", 14, op(.5))
    # the brown padded gown hanging over the bed edge
    b += path("M866 456 C930 440 978 470 986 504 L1002 700 L936 710 L926 520 C914 498 890 490 866 482 Z", "#6b4a2c")
    b += path("M866 456 C900 448 930 456 944 470 L936 560 C920 520 890 500 866 482 Z", "#7d5836")
    b += path("M958 512 L972 694", "none", "#8a6440", 3, op(.7)) + path("M904 500 L918 660", "none", "#4a301c", 3, op(.5))
    # the leg-irons: two rings joined by a chain in a loose S
    P0, P1, P2, P3 = (706, 790), (780, 920), (850, 700), (928, 838)
    samples = [_cubic(P0, P1, P2, P3, i / 40) for i in range(41)]
    b += _pl([(x, y) for x, y, _a in samples], "#1e2228", 4)
    for i in range(16):
        t = .04 + i * (.92 / 15)
        x, y, ang = _cubic(P0, P1, P2, P3, t)
        rot = ang + (90 if i % 2 else 0)
        b += ell(x, y, 13, 8, "none", f'stroke="#2b3038" stroke-width="6" transform="rotate({rot:.0f} {x:.1f} {y:.1f})"')
        b += ell(x, y - 2, 11, 5, "none", f'stroke="#9aa8b8" stroke-width="2" opacity=".55" transform="rotate({rot:.0f} {x:.1f} {y:.1f})"')
    b += _fetter_ring(630, 786, 74, 46) + _fetter_ring(1004, 842, 74, 46)
    # two worn felt hospital slippers on the boards
    for x, y, rot in ((170, 830, -10), (290, 780, 14)):
        b += (f'<g transform="translate({x} {y}) rotate({rot})">'
              + path("M-44 4 Q-48 -30 -12 -36 L26 -32 Q50 -24 48 4 Q46 14 22 13 L-32 13 Q-42 13 -44 4 Z", "#6a6258")
              + path("M-40 10 L44 10", "none", "#2a241e", 5) + ell(12, -20, 16, 8, "#7d7568", op(.7)) + "</g>")
    return b


# ---------------------------------------------------------------- the empty cot in the last light
def empty_cot_straw():
    b = _shell("#9aa8b8", "#a6b4c3", "#7e8ea2", "#8496aa", "#5a6472")
    b += _poly([_p(-1, 1, 0), _p(1, 1, 0), _p(1, ZF, 0), _p(-1, ZF, 0)], "#2e3e5a", op(.35))     # blue shadow over the floor
    for X in (-.75, -.5, -.25, 0, .25, .5, .75):
        b += _pl([_p(X, 1, 0), _p(X, ZF, 0)], "#262e40", 2, op(.35))
    for z in (1.3, 1.9, 2.7, 3.8, 5.1, 6.6, 8.2):
        b += _pl([_p(-1, z, 0), _p(1, z, 0)], "#262e40", 2, op(.3))
    b += _poly([_p(-1, 1, 0), _p(-1, ZF, 0), _p(-1, ZF, 170), _p(-1, 1, 170)], "#56708a")
    b += _poly([_p(1, 1, 0), _p(1, ZF, 0), _p(1, ZF, 170), _p(1, 1, 170)], "#46596e")
    # the frost-green window on the left wall and the door ajar at the right
    b += _ward_window(2.0, 3.3, frost="#c4dccb", clear="#9cc2a8")
    b += _poly([_p(1, 1.1, 0), _p(1, 1.45, 0), _p(1, 1.45, 740), _p(1, 1.1, 740)], "#7e8286")
    b += _poly([_p(1, 1.45, 0), _p(1, 1.52, 0), _p(1, 1.52, 740), _p(1, 1.45, 740)], "#ffd870", op(.85))
    b += glow(*_p(1, 1.5, 380), 120, "#ffd070", .4)
    # the whitewashed stove at the far end
    b += rect(801, 378, 5, 44, "#8a8478") + stove(*_p(.05, 9.3, 0), 0.2)
    # the rows of beds in blue shadow, receding to the stove
    rows = [(3.4 + .7 * k, side) for side in (-1, 1) for k in range(8)]
    for z0, side in sorted(rows, reverse=True):
        b += _bed(side, z0, z0 + .4, "#5e7086", "#4a6072")
    # the bare cot in the foreground left: rails, straw, the hollow where a body lay, the pillow and the cross
    x0, x1, z0, z1 = -.74, -.2, 1.0, 2.1
    b += _poly([_p(x0 - .04, z0 - .05, 0), _p(x1 + .06, z0 - .05, 0), _p(x1 + .06, z1 + .08, 0), _p(x0 - .04, z1 + .08, 0)], "#000000", op(.35))
    for X, Z in ((x0, z0), (x1, z0), (x0, z1), (x1, z1)):
        b += _pl([_p(X, Z, 0), _p(X, Z, 96)], "#3c5a40", 10)
    b += _poly([_p(x0, z0, 96), _p(x1, z0, 96), _p(x1, z0, 120), _p(x0, z0, 120)], "#4e7454")
    b += _poly([_p(x1, z0, 96), _p(x1, z1, 96), _p(x1, z1, 120), _p(x1, z0, 120)], "#3f6044")
    b += _poly([_p(x0, z0, 96), _p(x0, z1, 96), _p(x0, z1, 120), _p(x0, z0, 120)], "#4e7454")
    b += _poly([_p(x0 + .06, z0 + .06, 120), _p(x1 - .06, z0 + .06, 120), _p(x1 - .06, z1 - .06, 120), _p(x0 + .06, z1 - .06, 120)], "#c4a060")
    for k in range(9):
        zz = z0 + .16 + k * .1
        b += _pl([_p(x0 + .08, zz, 120), _p(x1 - .08, zz, 120)], "#9a7a40", 2, op(.35))
    b += _poly([_p(x0 + .12, z0 + .2, 121), _p(x1 - .14, z0 + .25, 121), _p(x1 - .16, z1 - .3, 121), _p(x0 + .14, z1 - .32, 121)], "#b89a58", op(.5))
    # the flat grey cloth pillow at the far end, with the small cross lying on it
    b += _poly([_p(x0 + .08, z1 - .3, 134), _p(x1 - .08, z1 - .3, 134), _p(x1 - .08, z1 - .06, 134), _p(x0 + .08, z1 - .06, 134)], "#9b9a92")
    cx, cy = _p((x0 + x1) / 2, z1 - .18, 138)
    b += line(cx - 10, cy - 2, cx + 10, cy - 2, "#5a3a20", 4) + line(cx, cy - 12, cx, cy + 8, "#5a3a20", 4)
    b += path(f"M{cx - 14:.0f} {cy + 10:.0f} Q{cx:.0f} {cy + 16:.0f} {cx + 14:.0f} {cy + 8:.0f}", "none", "#c8b48a", 2)
    # the thin wool blanket thrown aside in a heap on the floor
    hx, hy = _p(.02, 1.45, 8)
    b += ell(hx, hy + 4, 46, 14, "#3a3a40", op(.3))
    b += ell(hx - 10, hy, 36, 13, "#8a847a") + ell(hx + 16, hy - 4, 28, 10, "#9a948a") + ell(hx - 30, hy + 6, 16, 7, "#7a746a")
    b += _pl([(hx - 40, hy + 2), (hx + 6, hy - 6)], "#5a544a", 3, op(.6)) + _pl([(hx - 8, hy + 8), (hx + 34, hy - 2)], "#6a645a", 2, op(.5))
    # straw wisps on the planks
    r = R(21)
    for _ in range(16):
        X, Z = r.uniform(-.9, .2), r.uniform(.9, 2.5)
        x, y = _p(X, Z, 0)
        b += line(x, y, x + 14, y - 4, "#e2c67a", 2, op(.85))
    # the low gold sunset light from the window across the cot and the floor, with the dust in it
    b += _poly([_p(-1, 2.0, 500), _p(-1, 3.3, 500), _p(.3, 3.5, 0), _p(-.2, 1.2, 0)], "#ffb868", op(.22))
    b += _poly([_p(-1, 2.0, 470), _p(-1, 3.3, 470), _p(.05, 3.2, 0), _p(-.45, 1.5, 0)], "#ffe0a0", op(.12))
    r = R(33)
    for _ in range(50):
        t = r.uniform(0, 1)
        x = 479 + (768 - 479) * t + r.uniform(-30, 30)
        y = 412 + (690 - 412) * t + r.uniform(-25, 25)
        b += circ(x, y, r.uniform(1.5, 3), "#fff1c8", op(f"{r.uniform(.4, .8):.2f}"))
    return b

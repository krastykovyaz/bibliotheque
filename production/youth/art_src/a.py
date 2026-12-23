#!/usr/bin/env python3
"""Tolstoy, "Youth", chapters 1-15: flat vector scenes in the style of "Childhood". Run from the book folder: python3 art_src/a.py"""
import os, sys, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "childhood", "art_src"))
os.chdir(os.path.join(HERE, ".."))
from ep1 import svg, sky, walls, window, beam, chair, armchair, tree, birch, horse, ground, clouds, shelf, glow, GOLD, PAPER, INK, DWOOD, WOOD
from ep4 import rect, circ, flame, cand, table_cloth

SKIN = "#e8c4a0"
NHAIR, VHAIR, DHAIR, PHAIR = "#9a6c3e", "#2e1e16", "#c47e44", "#4a362a"
UNI, BOYCOAT = "#2f4f8a", "#6a7a5a"


def ell(x, y, rx, ry, c, extra=""): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" {extra}/>'
def path(d, c="none", extra=""): return f'<path d="{d}" fill="{c}" {extra}/>'
def line(d, c, w, extra=""): return f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def man(x, y, s=2.0, coat=BOYCOAT, hair=NHAIR, trou="#3a3440", flip=1, sit=False, arms=None, buttons=None, collar=PAPER,
        bald=False, stache=False, beard=None, long=False, epaul=False, tails=True, nod=0, legs=True, op=1):
    """flat figure, (x, y) = floor under feet. Faces +x when flip=1. arms: list of 2 lists of points (local units, shoulder at y=-134 standing, -102 sitting)."""
    hip = -54 if sit else -84
    sh = hip - 56
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})" opacity="{op}">'
    if legs:
        if sit:
            g += line(f"M-4 {hip-4} H32 V-6", trou, 15) + line(f"M2 {hip} H40 V-6", trou, 15) + rect(26, -7, 24, 7, "#14100e") + rect(36, -5, 20, 6, "#14100e")
        else:
            g += rect(-17, hip, 14, -hip, trou) + rect(3, hip, 14, -hip, trou) + rect(-19, -6, 19, 7, "#14100e") + rect(2, -6, 19, 7, "#14100e")
    arms = arms or ([[(-20, sh + 8), (-29, sh + 32), (-27, sh + 58)], [(20, sh + 8), (29, sh + 32), (27, sh + 58)]] if not sit else
                    [[(-18, sh + 8), (-20, sh + 36), (8, sh + 48)], [(18, sh + 8), (24, sh + 36), (38, sh + 46)]])

    def arm(pts):
        d = "M" + " L".join(f"{a} {b}" for a, b in pts)
        return line(d, coat, 13) + line(d, "#000", 13, 'opacity=".12"') + circ(pts[-1][0], pts[-1][1], 6.5, SKIN)
    g += arm(arms[0])
    g += path(f"M-24 {hip+4} L-21 {sh+4} Q0 {sh-8} 21 {sh+4} L24 {hip+4} Z", coat)
    if tails and not sit: g += path(f"M-24 {hip} L-26 {hip+30} L-6 {hip+22} L0 {hip} L6 {hip+22} L26 {hip+30} L24 {hip} Z", coat)
    if collar: g += path(f"M-9 {sh-2} L0 {sh+16} L9 {sh-2} Z", collar)
    if buttons: g += "".join(circ(k, sh + 18 + i * 11, 2.6, buttons) for i in range(4) for k in (-8, 8))
    if epaul: g += ell(-20, sh + 4, 10, 5, GOLD) + ell(20, sh + 4, 10, 5, GOLD)
    hy = sh - 22
    g += f'<g transform="rotate({nod} 0 {sh})">' + rect(-6, sh - 10, 12, 10, SKIN)
    if long: g += path(f"M-19 {hy} Q-24 {hy+18} -17 {hy+24} L17 {hy+24} Q24 {hy+18} 19 {hy} Z", hair)
    g += circ(0, hy, 17, SKIN)
    if bald:
        g += path(f"M-17 {hy+4} Q-21 {hy-10} -10 {hy-13} Q-12 {hy-4} -11 {hy+6} Z M17 {hy+2} Q20 {hy-8} 11 {hy-14} Q14 {hy-6} 12 {hy} Z", hair)
    else:
        g += path(f"M-18 {hy+1} Q-21 {hy-22} 1 {hy-21} Q21 {hy-20} 18 {hy-1} Q12 {hy-11} 3 {hy-9} Q-10 {hy-9} -12 {hy+6} Z", hair)
    if stache: g += line(f"M-3 {hy+7} Q5 {hy+3} 14 {hy+10}", "#3a2618", 4)
    if beard: g += path(f"M-13 {hy+2} Q4 {hy+16} 17 {hy+2} Q18 {hy+34} 4 {hy+38} Q-12 {hy+30} -13 {hy+2}Z", beard)
    g += '</g>' + arm(arms[1])
    return g + '</g>'


def lady(x, y, s=2.0, col="#d9a0a0", hair="#3a2418", flip=1, arms=None, op=1):
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})" opacity="{op}">'
    g += path("M-18 -92 L-15 -130 Q0 -138 15 -130 L18 -92 Q34 -40 42 0 H-42 Q-34 -40 -18 -92Z", col) + rect(-6, -144, 12, 12, SKIN)
    g += circ(0, -154, 16, SKIN) + path("M-17 -150 Q-22 -174 0 -173 Q22 -174 17 -150 Q10 -165 0 -163 Q-10 -165 -17 -150Z", hair) + circ(-10, -172, 8, hair)
    for pts in (arms or [[(-14, -126), (-24, -104), (-14, -88)], [(14, -126), (24, -104), (14, -88)]]):
        g += line("M" + " L".join(f"{a} {b}" for a, b in pts), col, 10) + circ(pts[-1][0], pts[-1][1], 5.5, SKIN)
    return g + '</g>'


def volodya(x, y, s=2.05, **k): return man(x, y, s, **{"coat": "#23304a", "hair": VHAIR, "buttons": GOLD, **k})
def dmitry(x, y, s=2.2, **k): return man(x, y, s, **{"coat": "#2a3a54", "hair": DHAIR, "buttons": GOLD, **k})
def papa(x, y, s=2.1, **k): return man(x, y, s, **{"coat": "#6a6a34", "hair": PHAIR, "bald": True, "stache": True, "trou": "#8a7a62", **k})


def table(x0, x1, y, floor, col="#6a4430"):
    return rect(x0, y, x1 - x0, 24, col) + rect(x0 + 20, y + 24, 20, floor - y - 24, DWOOD) + rect(x1 - 40, y + 24, 20, floor - y - 24, DWOOD)


def seat(x, y, s, flip=1, col="#6a4a34"):
    """side chair matching man(sit=True): back is behind the figure"""
    return f'<g transform="translate({x} {y}) scale({s*flip} {s})">' + rect(-30, -122, 9, 122, col) + rect(-30, -52, 54, 9, col) + rect(15, -46, 8, 46, col) + '</g>'


def domes(x, y, s=1.0, wall="#efe6d0", gold="#e2b445"):
    g = f'<g transform="translate({x} {y}) scale({s})">' + rect(-120, -110, 240, 110, wall)
    for dx, h, r in ((-78, 140, 28), (0, 195, 42), (78, 140, 28)):
        g += rect(dx - r * .6, -h, r * 1.2, h - 100, wall) + path(f"M{dx-r} {-h} Q{dx-r*1.2} {-h-r} {dx} {-h-r*1.9} Q{dx+r*1.2} {-h-r} {dx+r} {-h} Z", gold)
        g += line(f"M{dx} {-h-r*1.9} v-22 M{dx-7} {-h-r*1.9-15} h14", gold, 4)
    g += "".join(path(f"M{k} -30 v-34 q9 -16 18 0 v34z", "#5a4a5a") for k in (-95, -50, 30, 75))
    return g + '</g>'


def books(x, y, cols=("#6a3a32", "#3a4a6a", "#4a6a4a")):
    return "".join(rect(x + i * 6, y - (i + 1) * 16, 110 - i * 12, 16, c) for i, c in enumerate(cols))


# ------------------------------------------------------------------------------------------------------------------- 1
def c01():  # the mirror: sixteen-year-old Nikolenka studies his face, dumbbells on the floor
    d, b = sky("#000", "#000"); b = walls("#e4d2a6", "#8a6444", 700)
    b += window(110, 130, 320, 380, "#c8e0f0") + beam(120, 140, 300, 620, .6, .26)
    b += rect(900, 90, 330, 620, "#6a4430", 'rx="150"') + rect(924, 116, 282, 572, "#b8ccd0", 'rx="128"')
    b += man(1080, 650, 2.3, flip=-1, op=.62, nod=-12) + path("M950 260 L1060 130 L1100 130 L950 330Z", "#fff", 'opacity=".25"')
    b += rect(940, 710, 24, 60, "#4a2f20") + rect(1166, 710, 24, 60, "#4a2f20")
    b += man(720, 780, 2.6, nod=12, arms=[[(-20, -132), (-32, -108), (-28, -82)], [(20, -132), (36, -114), (20, -146)]])
    for x, y in ((300, 800), (460, 838)):
        b += rect(x - 45, y - 7, 90, 14, "#2a2a30") + circ(x - 55, y, 27, "#3a3a42") + circ(x + 55, y, 27, "#3a3a42")
    b += rect(1360, 520, 170, 190, "#6a4430") + rect(1374, 536, 142, 70, "#7a5440") + books(1384, 520)
    return svg(b, d)


# ------------------------------------------------------------------------------------------------------------------- 2
def c02():  # spring: the double window frame taken out, Nikolai carries it, Nikolenka leans to the air
    d, b = sky("#000", "#000"); b = walls("#e6d8b4", "#8a6444", 680)
    b += rect(560, 90, 620, 500, "#f4ead0") + rect(585, 115, 570, 450, "#a9d4f2")
    r = random.Random(2)
    b += '<g>' + clouds(random.Random(5), 0) + ell(720, 200, 90, 24, "#fff") + ell(1010, 170, 120, 22, "#fff", 'opacity=".8"') + '</g>'
    b += path("M585 420 L700 340 L820 420 V565 H585Z", "#b9785a") + rect(820, 450, 335, 115, "#8a8478") + "".join(rect(x, 440, 10, 125, "#6a655c") for x in range(840, 1150, 42))
    for x0 in (950, 1040, 1100):
        for _ in range(5):
            x1, y1 = x0 + r.randint(-70, 60), r.randint(330, 440)
            b += line(f"M{x0} 565 Q{x0} 470 {x1} {y1}", "#8a4a3a", 6) + circ(x1, y1, 9, "#7aa84a") + circ((x0 + x1) // 2, (565 + y1) // 2, 7, "#8a5a7a")
    for x, y in ((990, 370), (1080, 410), (770, 540)):
        b += ell(x, y, 17, 12, "#8a6a4a") + circ(x + 13, y - 8, 8, "#6a4a34") + path(f"M{x+20} {y-9} l10 3 l-10 4z", GOLD) + path(f"M{x-12} {y} l-20 -8 l6 14z", "#5a3a28")
    b += path("M1155 115 L1270 150 L1270 590 L1155 565Z", "#f4ead0") + path("M1172 140 L1253 164 L1253 565 L1172 546Z", "#cfe4f4")
    b += rect(545, 565, 650, 34, "#fbf4e0") + beam(600, 130, 500, 640, -.5, .22)
    b += man(690, 790, 2.5, nod=14, arms=[[(-20, -132), (-6, -108), (10, -124)], [(20, -132), (44, -118), (60, -134)]])
    b += man(300, 790, 2.4, coat="#d8d0c0", hair="#8a8078", trou="#4a4238", tails=False, collar=None,
             arms=[[(-20, -132), (-8, -104), (30, -92)], [(20, -132), (30, -120), (38, -128)]])
    b += rect(392, 380, 190, 300, "none", 'stroke="#f4ead0" stroke-width="16"') + line("M487 380 V680 M392 500 H582", "#f4ead0", 10)
    b += circ(392, round(790 - 128 * 2.4), 15, SKIN) + circ(392, round(790 - 92 * 2.4), 15, SKIN)
    b += rect(60, 100, 250, 180, "#2a2a30", 'stroke="#8a6a44" stroke-width="12"') + line("M90 160 h60 m20 0 h40 M100 210 h110 M225 195 v30", "#e8e8e0", 5)
    return svg(b, d)


# ------------------------------------------------------------------------------------------------------------------- 3
def c03():  # dreams: a tree on the Sparrow Hills, Moscow below, an imagined girl in white
    d, b = sky("#8ec4ea", "#fbe6bc"); r = random.Random(3)
    b += clouds(r, 6, 230)
    b += path("M0 520 Q300 480 700 530 T1600 500 V900 H0Z", "#9ab488")
    for i in range(46):
        x, y = r.randint(560, 1580), r.randint(515, 590)
        b += rect(x, y, r.randint(26, 60), r.randint(18, 40), r.choice(["#efe6d0", "#d9b890", "#c9866a"])) + rect(x - 3, y - 8, 44, 9, r.choice(["#8a4a34", "#5a7a5a"]))
    b += domes(1020, 560, .7) + domes(1420, 540, .45)
    b += line("M560 620 Q850 585 1100 640 T1600 620", "#b8d8ee", 30)
    b += path("M0 660 Q260 590 620 670 Q980 760 1600 690 V900 H0Z", "#6f9a4a")
    b += tree(270, 730, 1.35, "#5a8a3a", r=140)
    b += man(430, 800, 2.1, sit=False, legs=False, tails=False, arms=[[(0, 0), (0, 0)], [(0, 0), (0, 0)]], op=0)
    b += path("M290 868 Q286 744 350 738 L420 742 Q452 790 446 868Z", "#8a8a80")
    b += f'<g>' + man(380, 868, 2.3, sit=True, arms=[[(-16, -102), (-14, -74), (24, -76)], [(18, -102), (26, -76), (46, -82)]], nod=-6) + '</g>'
    b += path("M430 660 L482 650 L486 692 L434 702Z", PAPER) + path("M482 650 L532 664 L530 704 L486 692Z", "#e8dcc0")
    b += circ(1100, 640, 190, "#fff", .22) + lady(1100, 790, 2.0, "#fbf8f0", "#5a3a22", flip=-1, op=.85,
                                              arms=[[(-14, -126), (-22, -104), (-10, -90)], [(14, -126), (36, -112), (56, -118)]])
    b += "".join(circ(1093 + k * 7, 790 - 2.0 * 138 + abs(k) * -2 + 6, 4.5, "#fff") for k in range(-3, 4))
    b += "".join(circ(x, y, 6, c) for x, y, c in ((r.randint(20, 1580), r.randint(810, 890), r.choice(["#fff", "#f4d27a"])) for _ in range(50)))
    return svg(b, d)


# ------------------------------------------------------------------------------------------------------------------- 4
def c04():  # the family circle: papa strums the piano, Lyubochka gazes, Katenka reads
    d, b = sky("#000", "#000"); b = walls("#efdcb6", "#946a48", 660)
    b += window(100, 110, 320, 380, "#f4d8b0") + window(1180, 110, 320, 380, "#f4d8b0")
    b += rect(640, 140, 320, 210, "#cdbb8a", f'stroke="{DWOOD}" stroke-width="10"') + path("M660 340 Q730 210 800 290 T940 220 V340Z", "#6a8a5a")
    b += seat(450, 790, 2.1) + papa(450, 790, 2.2, sit=True, nod=-8, arms=[[(-18, -102), (6, -78), (48, -84)], [(18, -102), (34, -80), (66, -86)]])
    b += rect(590, 470, 420, 250, "#2a211e") + rect(568, 598, 120, 24, "#3a3028") + "".join(rect(574 + i * 14, 586, 12, 14, PAPER) for i in range(8))
    b += rect(580, 450, 450, 26, "#3a3028") + rect(970, 720, 24, 70, "#2a211e") + rect(610, 720, 24, 70, "#2a211e")
    b += path("M740 450 L752 380 L860 380 L872 450Z", "#4a3428") + rect(762, 390, 88, 56, PAPER) + line("M772 405 h68 M772 418 h68 M772 431 h68", "#8a7a60", 3)
    b += rect(930, 392, 14, 58, "#c9a04a") + cand(937, 394, 30)
    b += lady(1110, 790, 1.85, "#e8e0d0", "#4a2a18", flip=-1, arms=[[(-14, -126), (-22, -104), (10, -120)], [(14, -126), (26, -106), (14, -124)]])
    b += armchair(1360, 790, 1.35, "#7a3a34") + lady(1360, 790, 1.75, "#d9a0a0", "#8a5a30", flip=-1)
    b += rect(1310, 610, 52, 36, "#3a4a6a", 'transform="rotate(-10 1336 628)"')
    return svg(b, d)


# ------------------------------------------------------------------------------------------------------------------- 5
def c05():  # the rules of life: ruled sheets, the Latin dictionary, an ink puddle
    d, b = sky("#000", "#000"); b = walls("#d9c79c", "#6a4a34", 640, "#8a6a44")
    b += window(1100, 100, 330, 380, "#c4daf0") + shelf(110, 180, 360, 2, 5) + beam(1110, 110, 310, 640, -.8, .2)
    b += seat(560, 850, 2.6) + man(560, 850, 2.7, sit=True, nod=16, arms=[[(-18, -102), (6, -74), (52, -80)], [(18, -102), (30, -122), (10, -133)]])
    b += table(640, 1360, 640, 880)
    b += path("M700 640 L740 598 L1010 598 L1040 640Z", PAPER) + line("M742 610 H990 M734 620 H998 M726 630 H1004", "#b0a080", 3)
    b += ell(960, 622, 58, 12, "#23233a") + ell(1014, 632, 22, 6, "#23233a") + line("M752 606 Q880 604 1000 634", "#23233a", 6)
    b += rect(1060, 590, 180, 50, "#6a2f28", 'rx="5"') + rect(1066, 600, 172, 30, "#e8dcc0") + rect(1060, 590, 180, 12, "#6a2f28")
    b += rect(1265, 596, 40, 44, "#2a2a30", 'rx="8"') + line("M1286 596 Q1310 540 1350 520", PAPER, 9)
    b += "".join(ell(x, y, 30, 18, "#ece0c0", f'transform="rotate({a} {x} {y})"') for x, y, a in ((880, 835, 20), (1080, 855, -15), (1190, 815, 40)))
    return svg(b, d)


# ------------------------------------------------------------------------------------------------------------------- 6
def c06():  # confession: the half-lit grandmother's room, the grey monk at the lectern
    d, b = sky("#000", "#000"); b = walls("#5a4640", "#33241e", 680, "#3f2e28")
    b += window(110, 120, 270, 360, "#4a5a86", False, "#5a3440")
    for x, y, w, h in ((900, 120, 150, 190), (1075, 90, 180, 230), (1280, 140, 130, 170)):
        b += rect(x, y, w, h, "#c49a3a") + rect(x + 12, y + 12, w - 24, h - 24, "#6a3428") + circ(x + w / 2, y + h * .38, w * .22, "#f4d27a", .9) + circ(x + w / 2, y + h * .4, w * .12, SKIN) + path(f"M{x+w*.28} {y+h-12} Q{x+w/2} {y+h*.4} {x+w*.72} {y+h-12}Z", "#3a4a6a")
    b += glow(1150, 420, 560, .24)
    b += line("M1165 330 V380", "#c49a3a", 3) + path("M1140 380 H1190 L1178 410 H1152Z", "#a8382a") + flame(1165, 384, .8)
    b += path("M930 540 L1090 500 L1110 530 L950 575Z", "#8a5a34") + rect(1005, 550, 26, 210, DWOOD) + rect(965, 755, 110, 18, DWOOD)
    b += path("M945 535 L1062 505 L1074 525 L958 556Z", "#c49a3a") + line("M1000 526 l36 -9 M1016 510 l8 30", "#6a3428", 5)
    b += rect(1215, 440, 16, 320, "#c49a3a") + cand(1223, 440, 80) + glow(1223, 340, 150, .3)
    priest = man(780, 800, 2.55, coat="#14121a", hair="#b8b4b0", trou="#14121a", beard="#cfccc8", long=True, collar=None, tails=False,
                 arms=[[(-20, -132), (0, -106), (22, -112)], [(20, -132), (40, -116), (58, -132)]])
    b += path("M780 540 L702 800 H862Z", "#14121a") + priest + line("M780 480 V540", "#e2b445", 3) + line("M780 530 v34 M768 540 h24", "#e2b445", 7)
    b += man(540, 800, 2.3, nod=24, coat="#4a5a4a", arms=[[(-20, -132), (-8, -106), (16, -100)], [(20, -132), (30, -106), (20, -100)]])
    return svg(b, d)


# ------------------------------------------------------------------------------------------------------------------- 7
def c07():  # dawn ride: astride the shabby blue drozhki with the old cabman toward the monastery
    d, b = sky("#7a8ab8", "#f4b48a"); r = random.Random(7)
    b += circ(1330, 400, 110, "#ffdca0", .9) + clouds(r, 4, 200, "#e8c8c0", .7)
    b += rect(0, 500, 1600, 90, "#6a5a70") + domes(1360, 590, 1.05)
    b += "".join(rect(x, y, w, 600 - y, c) + path(f"M{x-12} {y} L{x+w/2} {y-50} L{x+w+12} {y}Z", "#4a7a5a") for x, y, w, c in ((30, 420, 190, "#b9785a"), (250, 460, 150, "#d9c49a"), (430, 440, 170, "#a8786a")))
    b += "".join(win(x, 490) for x in (70, 140, 290, 470, 530))
    b += rect(0, 590, 1600, 310, "#6e6270") + "".join(ell(x, y, rx, 10, "#c8d4ee", 'opacity=".7"') for x, y, rx in ((200, 780, 130), (1150, 800, 170), (880, 868, 120), (1430, 700, 90), (420, 870, 90)))
    b += horse(1100, 760, 1.35, "#8a6a4a", 1, mane="#4a3a30")
    b += line("M760 640 Q900 610 1010 600", "#2a1d1a", 8)
    for x in (440, 800):
        b += circ(x, 710, 70, "none") + f'<circle cx="{x}" cy="710" r="68" fill="none" stroke="#2a1d1a" stroke-width="14"/>' + line(f"M{x-64} 710 H{x+64} M{x} 646 V774 M{x-46} 664 L{x+46} 756 M{x+46} 664 L{x-46} 756", "#2a1d1a", 5)
    b += rect(400, 620, 440, 44, "#5a7a9a", 'rx="20"') + rect(400, 600, 260, 28, "#7a9a8a", 'rx="14"') + rect(520, 652, 50, 26, "#8a9a6a")
    seated_legs = lambda x, c: line(f"M{x} 610 L{x+44} 640 L{x+36} 708", c, 30) + rect(x + 16, 700, 52, 20, "#14100e", 'rx="6"')
    b += man(750, 718, 2.1, sit=True, legs=False, coat="#5a6a4a", hair="#c8c4c0", beard="#cfccc8", long=True, collar=None, nod=6,
             arms=[[(-16, -102), (0, -78), (32, -78)], [(18, -102), (30, -78), (50, -72)]]) + seated_legs(750, "#4a4a5a")
    b += rect(720, 392, 60, 38, "#2a2a30", 'rx="8"') + rect(708, 424, 86, 10, "#2a2a30")
    b += man(590, 718, 2.15, sit=True, legs=False, nod=-4, arms=[[(-16, -102), (10, -84), (44, -90)], [(18, -102), (36, -86), (60, -92)]]) + seated_legs(590, "#3a3440")
    return svg(b, d)


def win(x, y): return rect(x, y, 40, 56, "#3a3a5a", 'stroke="#efe6d0" stroke-width="5"')


# ------------------------------------------------------------------------------------------------------------------- 8
def c08():  # the monk's cell: two little windows with geraniums, the clock; the monk blesses the kneeling boy
    d, b = sky("#000", "#000"); b = walls("#eae2cc", "#9a7a54", 690, "#c4b494")
    for x in (260, 660):
        b += rect(x - 14, 176, 268, 328, "#8a6a44") + rect(x, 190, 240, 300, "#e8e8e4") + circ(x + 60, 440, 46, "#7a9a5a") + circ(x + 100, 460, 36, "#8a7aa8")
        b += line(f"M{x+120} 190 V490 M{x} 320 H{x+240}", "#8a6a44", 10) + rect(x - 20, 490, 280, 22, "#a8865a")
        b += path(f"M{x+86} 448 H{x+156} L{x+146} 490 H{x+96}Z", "#b5653c") + "".join(circ(x + 121 + dx, 420 + dy, 17, "#5a8a4a") for dx, dy in ((-30, 14), (0, 0), (30, 12), (0, 24))) + circ(x + 108, 400, 11, "#c4432e") + circ(x + 138, 406, 11, "#c4432e")
    b += rect(70, 170, 100, 130, "#6a4430") + rect(82, 182, 76, 106, "#c49a3a") + circ(120, 222, 22, SKIN) + path("M96 288 Q120 225 144 288Z", "#6a3428") + path("M100 320 H140 L132 344 H108Z", "#a8382a") + flame(120, 322, .6)
    b += rect(1020, 130, 110, 150, "#6a4430", 'rx="10"') + circ(1075, 195, 42, PAPER) + line("M1075 195 V166 M1075 195 L1096 205", INK, 5) + "".join(circ(1075 + 30 * math.cos(a), 250 + 14 * math.sin(a), 6, "#c4432e") for a in (0, 1.1, 2.0, 3.14))
    b += line("M1045 280 V470 M1105 280 V420 M1075 280 L1100 540", "#4a3a2a", 3) + rect(1032, 470, 26, 56, "#c49a3a", 'rx="10"') + rect(1092, 420, 26, 56, "#c49a3a", 'rx="10"') + circ(1100, 552, 20, "#c49a3a")
    b += rect(1240, 120, 320, 14, "#8a6a44")
    for x in (1310, 1470):
        b += circ(x, 140, 8, "#4a3a2a") + path(f"M{x} 140 L{x-34} 190 L{x-84} 300 L{x-52} 312 L{x-40} 280 L{x-60} 560 H{x+60} L{x+40} 280 L{x+52} 312 L{x+84} 300 L{x+34} 190Z", "#6a5a4a" if x < 1400 else "#22202a")
    b += man(640, 830, 2.7, coat="#1a1820", hair="#b8b4b0", trou="#1a1820", beard="#d8d4ce", long=True, collar=None, tails=False,
             arms=[[(-20, -132), (6, -112), (44, -112)], [(20, -132), (50, -108), (69, -97)]])
    b += path("M640 560 L556 830 H724Z", "#1a1820") + rect(598, 560, 84, 140, "#1a1820")
    # kneeling boy
    b += line("M852 770 L806 826 H914", "#3a3440", 36) + rect(904, 810, 42, 28, "#14100e", 'rx="6"')
    b += man(850, 966, 2.3, flip=-1, legs=False, tails=False, nod=22, coat="#4a5a4a", arms=[[(-18, -132), (-4, -104), (22, -104)], [(18, -132), (30, -104), (24, -106)]])
    b += circ(826, 572, 17, SKIN)
    return svg(b, d)


# ------------------------------------------------------------------------------------------------------------------- 9
def c09():  # preparing for exams: moonlit window, the book forgotten, roof and bell tower
    d, b = sky("#000", "#000"); b = walls("#3a3a58", "#2a2028", 700, "#34304a")
    b += rect(380, 70, 900, 580, "#6a5a5a") + rect(405, 95, 850, 530, "#1f2c55")
    r = random.Random(9)
    b += "".join(circ(r.randint(420, 1240), r.randint(105, 330), r.uniform(1.5, 3), PAPER, .8) for _ in range(40))
    b += circ(1120, 200, 58, "#f4ead0") + circ(1120, 200, 120, "#f4ead0", .12)
    b += rect(930, 250, 80, 380, "#cfd0dc") + rect(942, 215, 56, 40, "#cfd0dc") + path("M930 250 Q970 180 1010 250Z", "#7a8ab0") + line("M970 215 V140 M958 158 H982", "#e2d4a0", 5) + path("M955 330 v-40 q15 -22 30 0 v40z", "#1f2c55")
    b += path("M405 470 L560 390 L880 400 L900 480 L900 625 H405Z", "#56607e") + path("M405 470 L560 390 L880 400 L780 470Z", "#8a96b8") + "".join(rect(x, 520, 40, 56, "#f4d27a" if x == 640 else "#2a3050") for x in (470, 560, 640, 730, 820))
    b += "".join(circ(x, y, rr, "#1c2a30") for x, y, rr in ((1080, 570, 70), (1160, 540, 80), (1230, 590, 60))) + "".join(rect(x, 560, 14, 65, "#141c24") for x in range(1010, 1250, 30))
    b += line("M830 95 V625", "#6a5a5a", 12) + path("M405 95 L300 130 V640 L405 625Z", "#8a7a70")
    b += path("M405 625 L1255 625 L1500 900 L760 900Z", "#cfd8ff", 'opacity=".12"')
    b += rect(360, 625, 940, 36, "#8a7a70")
    # sitting sideways on the sill, knees up
    b += line("M560 606 L690 500 L760 600", "#3a3440", 36) + rect(742, 596, 58, 28, "#14100e", 'rx="8"')
    b += path("M505 625 L520 462 Q565 440 606 468 L604 625Z", "#d8d4cc") + circ(580, 418, 38, SKIN) + path("M541 424 Q532 372 582 370 Q628 372 620 406 Q598 390 580 398 Q562 400 560 438Z", NHAIR)
    b += line("M556 492 L640 560 L716 522", "#c8c4bc", 28) + circ(722, 518, 14, SKIN)
    b += table(1310, 1560, 700, 880) + cand(1500, 700, 46) + glow(1500, 640, 150, .22) + rect(1330, 668, 120, 32, "#6a3a32") + rect(1340, 654, 100, 14, PAPER)
    return svg(b, d)


# ------------------------------------------------------------------------------------------------------------------- 10-12
def hall(seed):
    b = walls("#e8dcc0", "#b0824e", 620, "#c4ac80")
    for x in (90, 600, 1110):
        b += rect(x, 90, 250, 390, "#f8f0dc") + path(f"M{x+16} 464 V180 Q{x+125} 60 {x+234} 180 V464Z", "#c4ddf0") + line(f"M{x+125} 125 V464 M{x+16} 240 H{x+234} M{x+16} 350 H{x+234}", "#f8f0dc", 9)
    for x in (440, 950, 1460):
        b += rect(x, 60, 60, 570, "#f4ecd8") + rect(x - 10, 50, 80, 24, "#d8c8a0") + rect(x - 10, 610, 80, 24, "#d8c8a0")
    b += "".join(line(f"M{x} 640 L{x-160 + (x-800)*.3} 900", "#8a623a", 3) for x in range(0, 1800, 110))
    return b


FRAC = "#1c1a24"


def c10():  # history: three professors, Ikonin walks off silent, Nikolenka with his ticket
    d, b = sky("#000", "#000"); b = hall(10)
    for x, coat, hair, kw in ((880, "#3a3a46", "#2a1a14", {}), (1100, "#22304a", "#8a8a90", {}), (1320, "#2a2a30", "#d8d4cc", {"bald": True})):
        b += man(x, 752, 2.2, coat=coat, hair=hair, sit=True, legs=False, flip=-1, arms=[[(-16, -102), (4, -76), (36, -78)], [(18, -102), (34, -78), (46, -76)]], **kw)
    b += circ(1052, 752 - 2.2 * 132, 0, GOLD) + f'<g fill="none" stroke="#2a2a30" stroke-width="4"><circle cx="1309" cy="{752-2.2*132}" r="11"/><circle cx="1281" cy="{752-2.2*132}" r="11"/></g>' + circ(1098, 540, 12, GOLD)
    b += rect(740, 590, 720, 24, "#2f5a44") + rect(750, 614, 700, 170, "#3f6a50") + "".join(line(f"M{x} 618 V780", "#2f5a44", 5) for x in range(820, 1440, 90))
    b += "".join(rect(x, 578, 42, 12, PAPER, f'transform="rotate({a} {x} 584)"') for x, a in ((790, -6), (840, 8), (900, -3), (1010, 5), (1180, -4), (1240, 3)))
    b += man(600, 800, 2.3, coat=FRAC, trou="#24222a", buttons=None, arms=[[(-20, -132), (-30, -106), (-28, -82)], [(20, -132), (40, -116), (56, -130)]])
    b += rect(718, 488, 44, 30, PAPER, 'transform="rotate(-12 740 503)"')
    b += man(230, 830, 2.45, flip=-1, coat="#6a6a34", hair="#e2c878", long=True, collar="#2f4f9a", trou="#4a4438",
             arms=[[(-20, -132), (-44, -116), (-52, -92)], [(20, -132), (42, -112), (52, -88)]])
    return svg(b, d)


def c11():  # mathematics: at the blackboard Ikonin snatches the ticket and gives his own
    d, b = sky("#000", "#000"); b = hall(11)
    b += rect(560, 230, 470, 340, "#8a6a44") + rect(578, 248, 434, 304, "#24342c") + line("M620 300 l40 40 m0 -40 l-40 40 M680 320 h40 M740 300 v40 m-20 -20 h40 M800 320 h40 M800 305 h40 M620 420 h150 M660 450 l30 40 l30 -40 M830 400 q60 -40 90 20 t60 30", "#e8e8e0", 5)
    b += line("M600 570 L570 800 M990 570 L1020 800", DWOOD, 16)
    b += man(560, 820, 2.3, coat=FRAC, trou="#24222a", arms=[[(-20, -132), (-30, -106), (-28, -82)], [(20, -132), (44, -114), (66, -118)]])
    b += man(850, 820, 2.45, flip=-1, coat="#6a6a34", hair="#e2c878", long=True, collar="#2f4f9a", trou="#4a4438",
             arms=[[(-20, -132), (-30, -108), (-20, -84)], [(20, -132), (44, -118), (68, -124)]])
    b += rect(690, 533, 40, 28, PAPER, 'transform="rotate(14 710 547)"') + rect(694, 488, 40, 28, "#fff8e0", 'transform="rotate(-16 714 502)"')
    b += man(1360, 792, 2.2, coat="#22304a", hair="#4a3524", sit=True, legs=False, flip=-1, bald=False, arms=[[(-16, -102), (4, -76), (36, -78)], [(18, -102), (36, -96), (52, -104)]])
    b += rect(1180, 630, 370, 24, "#2f5a44") + rect(1192, 654, 346, 160, "#3f6a50") + "".join(rect(x, 618, 42, 12, PAPER) for x in (1210, 1270, 1450))
    return svg(b, d)


def c12():  # Latin: the small yellow professor alone at a little table, the boy's trembling lips
    d, b = sky("#000", "#000"); b = hall(12)
    b += rect(0, 0, 1600, 900, "#3a3450", 'opacity=".28"')
    b += seat(1180, 810, 2.3, -1, "#4a2a24") + man(1180, 810, 2.05, coat="#2a3040", hair="#4a3a24", long=True, sit=True, flip=-1, trou="#22222c", nod=-6,
                                                    arms=[[(-16, -102), (6, -80), (42, -86)], [(18, -102), (34, -88), (52, -112)]])
    b += table(820, 1090, 620, 830, "#4a2a24") + rect(850, 596, 110, 24, "#6a2f28") + rect(970, 606, 90, 14, "#3a4a6a") + rect(862, 586, 80, 10, PAPER)
    b += circ(1074, 810 - 2.05 * 112 - 6, 5, GOLD)
    b += man(560, 830, 2.45, coat=FRAC, trou="#24222a", nod=20)
    b += path("M603 446 q9 17 0 22 q-9 -5 0 -22", "#a8d0f0")
    return svg(b, d)


# ------------------------------------------------------------------------------------------------------------------ 13
def c13():  # grown up: the first pipe; dizzy on the sofa in a cloud of smoke
    d, b = sky("#000", "#000"); b = walls("#c9b894", "#7a5438", 660, "#9a7a54")
    b += window(100, 110, 300, 350, "#cfe4f4")
    b += rect(620, 130, 240, 190, "#f4ead0", f'stroke="{DWOOD}" stroke-width="12"') + path("M660 280 q10 -90 70 -80 q10 -40 50 -44 l-6 36 q40 30 30 44 l-44 -14 q-10 40 -30 58Z", "#6a4430")
    b += rect(980, 120, 150, 330, "#6a4430", 'rx="70"') + rect(996, 136, 118, 298, "#b8ccd0", 'rx="56"')
    b += rect(400, 500, 850, 200, "#7a3a34", 'rx="30"') + rect(380, 620, 900, 90, "#9a4a42", 'rx="24"') + rect(360, 540, 90, 180, "#6a2f2a", 'rx="34"') + rect(1210, 540, 90, 180, "#6a2f2a", 'rx="34"')
    b += rect(420, 708, 26, 60, DWOOD) + rect(1210, 708, 26, 60, DWOOD)
    # sprawled: head on a cushion at the left, one arm hanging
    b += ell(515, 590, 90, 48, "#e8c870")
    b += line("M760 620 L920 610 L1000 640", "#24222c", 50) + line("M760 650 L960 645 L1140 640", "#2c2a36", 46) + rect(1125, 600, 34, 66, "#14100e", 'rx="8"') + rect(990, 615, 62, 40, "#14100e", 'rx="8"')
    b += path("M560 570 Q660 550 780 600 L780 668 L570 650Z", "#e8e4dc") + path("M660 578 L780 604 L780 668 L660 658Z", "#3a3448")
    b += circ(528, 556, 46, "#dfe0c0") + path("M482 566 Q468 502 528 508 Q572 506 574 540 Q550 524 530 532 Q500 534 508 588Z", NHAIR) + line("M540 556 l18 6 M548 578 q10 -6 18 2", "#6a5a40", 4)
    b += line("M620 625 L650 700 L690 752", "#d8d4cc", 24) + circ(694, 762, 13, "#dfe0c0")
    # pipe and ash on the floor, pastry box on the little table
    b += line("M560 812 L800 780", "#c47e5a", 11) + path("M795 764 L832 758 L840 790 Q818 802 802 790Z", "#8a3a2a") + "".join(circ(x, y, 5, "#4a3a30") for x, y in ((850, 800), (868, 808), (882, 796)))
    b += table(1340, 1540, 640, 820) + path("M1365 640 L1385 590 H1455 L1475 640Z", "#e8d4a0") + rect(1390, 604, 60, 14, "#6a7a9a") + ell(1505, 634, 30, 9, "#c4914a")
    for x, y, rr, o in ((700, 440, 60, .5), (780, 400, 80, .45), (880, 420, 66, .4), (660, 350, 46, .35), (900, 300, 100, .28), (760, 250, 70, .25), (1100, 250, 120, .2), (400, 290, 90, .2)):
        b += ell(x, y, rr * 1.5, rr * .7, "#e4ecf4", f'opacity="{o}"')
    return svg(b, d)


# ------------------------------------------------------------------------------------------------------------------ 14
def c14():  # at Dubkov's: piquet, carpets and pistols; Nikolenka in his new uniform, Dmitry
    d, b = sky("#000", "#000"); b = walls("#8a5a5a", "#6a3a32", 660, "#7a4a4a")
    b += "".join(rect(x, 0, 30, 620, "#7a4a4a") for x in range(40, 1600, 130))
    b += rect(180, 100, 440, 300, "#a8382a") + rect(210, 130, 380, 240, "none", 'stroke="#e8c870" stroke-width="10" stroke-dasharray="24 12"') + path("M400 160 L500 250 L400 340 L300 250Z", "#3a4a6a")
    b += line("M250 200 L520 290", "#3a2a20", 16) + line("M300 217 L560 303", "#8a8a90", 7) + line("M560 200 L300 290", "#3a2a20", 16) + line("M500 221 L250 307", "#8a8a90", 7)
    b += rect(760, 140, 140, 170, "#c49a3a") + rect(774, 154, 112, 142, "#e8dcc0") + circ(830, 205, 26, SKIN) + path("M794 296 Q830 205 866 296Z", "#3a4a6a")
    b += circ(1010, 200, 44, "#8a6a44") + line("M985 170 Q940 140 950 100 M1035 170 Q1080 140 1070 100 M955 128 L930 115 M1065 128 L1090 115", "#d8c8a0", 9) + ell(1010, 228, 22, 16, "#c4a878")
    b += window(1250, 120, 250, 330, "#f4d0a0", False, "#3a4a3a")
    b += ell(800, 815, 720, 80, "#8a2e28") + ell(800, 815, 600, 62, "none", 'stroke="#e8c870" stroke-width="8"')
    # Volodya on the sofa (without coat), Dubkov in a silk gown
    b += rect(350, 520, 260, 180, "#4a5a3a", 'rx="26"') + rect(340, 640, 300, 80, "#5a6a44", 'rx="18"') + rect(356, 716, 20, 76, DWOOD) + rect(600, 716, 20, 76, DWOOD)
    b += man(470, 790, 2.2, coat="#e8e4dc", hair=VHAIR, sit=True, collar="#cfc8bc", arms=[[(-16, -102), (2, -76), (42, -82)], [(18, -102), (34, -80), (56, -90)]])
    b += seat(860, 790, 2.2, -1) + man(860, 790, 2.15, coat="#8a5a8a", hair="#5a3a22", stache=True, sit=True, flip=-1, trou="#8a5a8a", collar="#e8c870", arms=[[(-16, -102), (2, -76), (42, -82)], [(18, -102), (34, -80), (54, -92)]])
    b += table(560, 780, 610, 800, "#2f5a44")
    for x, y, a in ((610, 590, -25), (624, 586, -5), (638, 590, 18), (712, 584, -18), (726, 582, 2), (740, 586, 24)):
        b += rect(x, y - 30, 24, 36, "#fff8ea", f'stroke="#8a6a50" stroke-width="2" transform="rotate({a} {x+12} {y})"')
    b += man(1160, 830, 2.3, coat=UNI, buttons=GOLD, flip=-1, trou="#2a2a3a")
    b += dmitry(1360, 835, 2.5, flip=-1, nod=8)
    return svg(b, d)


# ------------------------------------------------------------------------------------------------------------------ 15
def c15():  # the dinner at Yar: champagne, everyone congratulates the new student
    d, b = sky("#000", "#000"); b = walls("#8a3f3a", "#6a4430", 660, "#c49a3a")
    for x in (90, 1210):
        b += rect(x, 100, 300, 400, "#c49a3a") + rect(x + 16, 116, 268, 368, "#2a3458") + path(f"M{x+16} 116 h90 q-20 180 -90 250Z M{x+284} 116 h-90 q20 180 90 250Z", "#3f6a50") + line(f"M{x+150} 116 V484", "#c49a3a", 8)
    b += glow(800, 200, 520, .25) + line("M800 0 V90", "#c49a3a", 6) + line("M660 130 Q800 200 940 130", "#e2b445", 12) + "".join(cand(x, y, 44, .8) for x, y in ((660, 130), (730, 156), (800, 164), (870, 156), (940, 130)))
    g = lambda x, y: path(f"M{x-13} {y-40} H{x+13} Q{x+12} {y-14} {x} {y-12} Q{x-12} {y-14} {x-13} {y-40}Z", "#f8e8a0", 'stroke="#fff" stroke-width="3"') + line(f"M{x} {y-12} V{y+6} M{x-10} {y+6} H{x+10}", "#fff", 3)
    up = lambda dx, dy: [(20, -132), (38, -112), (dx, dy)]
    rest = [(-20, -132), (-28, -106), (-22, -84)]
    b += dmitry(320, 830, 2.45, arms=[rest, up(58, -138)]) + volodya(1340, 830, 2.3, flip=-1, arms=[rest, up(56, -132)])
    b += man(600, 800, 2.2, coat="#3a5a3a", hair="#5a3a22", stache=True, epaul=True, buttons=GOLD, arms=[rest, up(52, -142)])
    b += man(960, 800, 2.3, coat=UNI, buttons=GOLD, flip=-1, arms=[rest, up(58, -142)])
    for x, y in ((320 + 58 * 2.45, 830 - 138 * 2.45), (600 + 52 * 2.2, 800 - 142 * 2.2), (960 - 58 * 2.3, 800 - 142 * 2.3), (1340 - 56 * 2.3, 830 - 132 * 2.3)):
        b += g(round(x), round(y) + 6) + circ(round(x), round(y), 12, SKIN)
    b += table_cloth(380, 1220, 610, 190)
    for x in (470, 640, 960, 1110):
        b += ell(x, 604, 48, 10, "#fff", 'stroke="#c4a060" stroke-width="3"')
    b += rect(770, 530, 70, 76, "#c9ced8", 'rx="8"') + path("M790 540 V470 L798 450 V420 H812 V450 L820 470 V540Z", "#2f5a3a") + rect(796, 416, 18, 16, GOLD) + rect(792, 488, 26, 30, PAPER)
    b += ell(550, 588, 34, 16, "#c4432e") + circ(540, 574, 14, "#e8a04a") + circ(1040, 578, 16, "#7a9a4a") + circ(1062, 586, 14, "#8a4a7a") + ell(1045, 602, 40, 9, "#e2b445")
    return svg(b, d)


SCENES = [
    ("01a_mirror", c01, "Sixteen-year-old Nikolenka studies his face in a tall mirror, with his gymnastic dumbbells on the floor."),
    ("02a_spring_window", c02, "Nikolai takes out the winter window frame while Nikolenka stands at the open window in the spring air, with sparrows and budding lilac outside."),
    ("03a_sparrow_hills", c03, "In a daydream Nikolenka reads under a tree on the Sparrow Hills above Moscow as an imagined young woman in white approaches."),
    ("04a_papa_piano", c04, "Papa plays the piano in high spirits while Lyubochka watches him and Katenka sits with a book."),
    ("05a_rules_of_life", c05, "Nikolenka ponders over his notebook of rules of life, ruled with the Latin dictionary and spoiled by an ink puddle."),
    ("06a_confession", c06, "In a dim room with icons and candles Nikolenka bows his head before the grey-bearded monk at confession."),
    ("07a_dawn_drozhki", c07, "At a frosty dawn Nikolenka rides an old cabman's shabby drozhki to the monastery with its golden domes."),
    ("08a_monks_cell", c08, "In a small clean cell with geraniums and a pendulum clock the monk lays his hand on the kneeling Nikolenka's head."),
    ("09a_moon_window", c09, "Forgetting his exam books, Nikolenka sits on the windowsill in the moonlight looking at the roofs and the bell tower."),
    ("10a_history_exam", c10, "Nikolenka holds his ticket before three professors in the university hall as the silent Ikonin walks away."),
    ("11a_swapped_tickets", c11, "At the blackboard in the mathematics exam Ikonin swaps his ticket for Nikolenka's."),
    ("12a_latin_exam", c12, "Nikolenka stands with bowed head and tears before the small, sallow Latin professor at his table."),
    ("13a_first_pipe", c13, "Sick and dizzy after his first pipe, Nikolenka lies on the sofa in a cloud of tobacco smoke."),
    ("14a_piquet_at_dubkovs", c14, "Volodya and Dubkov play piquet in Dubkov's richly furnished rooms as Nikolenka, in his new uniform, and Dmitri look on."),
    ("15a_dinner_at_yar", c15, "At Yar's restaurant Dmitri, Dubkov and Volodya raise champagne glasses with the new student Nikolenka."),
]

if __name__ == "__main__":
    import json
    os.makedirs("art", exist_ok=True)
    for name, fn, _ in SCENES:
        open(f"art/{name}.svg", "w", encoding="utf-8").write(fn()); print("wrote", name)
    json.dump([{"ch": int(n[:2]), "art": n, "alt": a} for n, _, a in SCENES], open("art_src/meta_a.json", "w"), ensure_ascii=False, indent=1)

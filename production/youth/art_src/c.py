#!/usr/bin/env python3
"""Tolstoy, "Youth", chapters 31-45: flat vector scenes in the style of production/childhood.
Run from the book folder: python3 art_src/c.py"""
import os, sys, random
CH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "childhood", "art_src")
sys.path.insert(0, CH)
from ep4 import (svg, sky, rect, circ, halo, flame, cand, holder, wall, pane, human, bust, table_cloth, tableware,
                 goblets, paper, birch, icon_corner, bed, chandelier, parquet, leaves)
from ep1 import dog, horse, armchair, tree, clouds, ground, shelf, beam

OUT = "art"; os.makedirs(OUT, exist_ok=True)
SKIN, INK, GOLD, PAPER = "#efcfaa", "#2a1d1a", "#eab94e", "#f1e6cc"
UNI, LIGHT = "#253a68", "#d2c29a"                    # student's uniform; the summer coat
NHAIR, VHAIR, DHAIR, FAIR = "#a2784a", "#2a1c16", "#c47e42", "#e2be74"


def R(s): return random.Random(s)
def path(d, fill="none", extra=""): return f'<path d="{d}" fill="{fill}" {extra}/>'
def line(x1, y1, x2, y2, c, w=6): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
def ell(x, y, rx, ry, c, extra=""): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" {extra}/>'
def shadow(x, y, w): return ell(x, y, w, w * .16, "#000", 'opacity=".18"')
def g(x, y, s, inner, turn=0): return f'<g transform="translate({x} {y}) scale({-s if turn else s} {s})">{inner}</g>'


def buttons(y0, y1):
    n = 4
    return "".join(circ(dx, y0 + (y1 - y0) * i / (n - 1), 2.8, GOLD) for i in range(n) for dx in (-7, 7))


# ---------------------------------------------------------------- the recurring people (standing: feet at x,y)
def man(x, y, s=1.0, col="#3a3a4a", hair="#4a3524", turn=0, arms=None, trou="#2a2a34", uni=False, moust=None, bald=False, tufts=False, shirt=None):
    b = shadow(x, y, 40 * s) + human(x, y, s, "man", col, hair=SKIN if bald else hair, turn=turn, trou=trou, arms=arms)
    o = ""
    if uni: o += buttons(-130, -96) + path("M-12 -143 L0 -130 L12 -143", "none", f'stroke="{GOLD}" stroke-width="3"')
    else: o += path("M-9 -144 L0 -126 L9 -144Z", shirt or PAPER)
    if bald: o += path("M-18 -158 Q-21 -174 -10 -175 Q-15 -164 -12 -154Z M18 -158 Q21 -174 10 -175 Q15 -164 12 -154Z", hair)
    if moust: o += path("M-10 -153 Q0 -160 10 -153 Q0 -154 -10 -153Z", moust, f'stroke="{moust}" stroke-width="3"')
    if tufts: o += path("M-7 -183 l-4 -10 l9 7 l4 -11 l4 12", "none", f'stroke="{hair}" stroke-width="5"')
    return b + g(x, y, s, o, turn)


def niko(x, y, s=1.0, col=UNI, **k):
    return man(x, y, s, col, NHAIR, uni=(col == UNI), tufts=k.pop("tufts", True), **k)
def volodya(x, y, s=1.0, col=UNI, **k): return man(x, y, s, col, VHAIR, uni=(col == UNI), **k)
def dmitri(x, y, s=1.1, col=UNI, **k): return man(x, y, s, col, DHAIR, uni=(col == UNI), **k)
def papa(x, y, s=1.05, col="#66703e", **k): return man(x, y, s, col, "#6a5040", bald=True, moust="#5a4030", **k)


def lady(x, y, s=1.0, col="#a8485a", hair=FAIR, turn=0, arms=None, apron=None):
    b = shadow(x, y, 46 * s) + human(x, y, s, "lady", col, hair=hair, turn=turn, arms=arms)
    o = path("M-12 -138 Q0 -128 12 -138", "none", f'stroke="{PAPER}" stroke-width="5"')
    if apron: o += path("M-22 -82 H22 L32 -8 H-32Z", apron)
    return b + g(x, y, s, o, turn)


def sit(x, y, s=1.0, col=UNI, hair=NHAIR, turn=0, arms=None, trou="#2a2a34", seat=68, dress=False, uni=False, lean=0, bald=False, beard=None, head=0):
    """seated figure in three-quarter view, feet at (x,y), knees toward +x (turn=1 mirrors)"""
    hy = -seat
    o = ""
    if dress:
        o += path(f"M-24 {hy-8} Q30 {hy-22} 58 {hy+2} L66 0 H-30 Z", col)
    else:
        o += line(30, hy, 46, -8, trou, 16) + line(-4, hy - 2, 44, hy + 2, trou, 22) + rect(38, -10, 30, 10, "#14100e")
        o += line(6, hy + 6, 16, -8, trou, 16) + rect(8, -10, 28, 10, "#14100e")
    t = f'<g transform="rotate({lean} 0 {hy})">'
    t += path(f"M-24 {hy+8} L-20 {hy-62} Q0 {hy-76} 20 {hy-62} L22 {hy+8}Z", col)
    if uni: t += buttons(hy - 56, hy - 18)
    elif not dress: t += path(f"M-8 {hy-70} L0 {hy-52} L8 {hy-70}Z", PAPER)
    t += rect(-5, hy - 82, 10, 14, SKIN) + circ(head, hy - 94, 18, SKIN)
    cy = hy - 94
    if bald: t += path(f"M{head-19} {cy+3} Q{head-22} {cy-15} {head-10} {cy-16} Q{head-15} {cy-4} {head-12} {cy+6}Z", hair)
    else: t += path(f"M{head-20} {cy+2} Q{head-20} {cy-24} {head} {cy-23} Q{head+21} {cy-22} {head+19} {cy-2} Q{head+8} {cy-12} {head-2} {cy-10} Q{head-12} {cy-10} {head-14} {cy+6}Z", hair)
    if dress: t += circ(head - 4, cy - 24, 9, hair)
    if beard: t += path(f"M{head-16} {cy+4} Q{head} {cy+30} {head+17} {cy+4} Q{head} {cy+14} {head-16} {cy+4}Z", beard)
    for x1, y1, ex, ey, x2, y2 in (arms or ((-14, hy - 58, -16, hy - 24, 14, hy - 8), (16, hy - 58, 28, hy - 26, 44, hy - 12))):
        t += path(f"M{x1} {y1} Q{ex} {ey} {x2} {y2}", "none", f'stroke="{col}" stroke-width="13" stroke-linecap="round"') + circ(x2, y2, 7, SKIN)
    return g(x, y, s, o + t + '</g>', turn)


def chair(x, y, s=1.0, col="#5a3a28", seat=68, turn=0):
    """side chair matching sit(): same x,y"""
    o = rect(-36, -seat - 80, 10, seat + 80, col) + rect(-36, -seat + 4, 66, 12, col) + rect(20, -seat + 10, 9, seat - 10, col) + rect(-36, -seat - 80, 18, 40, col)
    return g(x, y, s, o, turn)


def table(x0, x1, y, floor, top="#6a4430", leg="#4a2e22"):
    return rect(x0 + 20, y, 20, floor - y, leg) + rect(x1 - 40, y, 20, floor - y, leg) + rect(x0, y, x1 - x0, 24, top)


def book(x, y, w=110, c="#d8b848"): return rect(x, y - 22, w, 22, c) + rect(x + 6, y - 17, w - 6, 12, PAPER)
def bottle(x, y, c="#4a7a5a", h=90): return rect(x - 18, y - h * .65, 36, h * .65, c, 'rx="8"') + rect(x - 6, y - h, 12, h * .4, c)
def glass(x, y, c="#c8862e"): return rect(x - 11, y - 32, 22, 32, "#cfe6ef", 'opacity=".7"') + rect(x - 9, y - 22, 18, 20, c)


# ============================================================ 31  Comme il faut
def a31():
    d, b = wall("#d8c49c", "#e6d4ac", 660, "#7a5434", wains="#a8885c")
    b += pane(100, 100, 280, 380, "#bcd8ee", "#f4ead0", curtain="#b06a54") + beam(110, 120, 260, 640, .7, .22)
    b += rect(1240, 160, 260, 500, "#5a3a28") + rect(1256, 176, 116, 470, "#6e4a32") + rect(1384, 176, 100, 470, "#6e4a32")
    b += path("M1270 230 H1350 L1360 420 L1330 420 L1320 300 L1300 420 H1270Z", "#3a3a46")
    # the dressing table with a mirror
    b += ell(900, 330, 118, 160, "#c9a050") + ell(900, 330, 102, 144, "#cfe0e6") + path("M840 250 L890 210 M850 300 L930 230", "none", 'stroke="#fff" stroke-width="8" opacity=".6"')
    b += rect(888, 486, 24, 62, "#c9a050")
    b += chair(590, 790, 1.7) + sit(590, 790, 1.7, "#efe8da", NHAIR, arms=((-12, -126, 8, -94, 52, -112), (16, -126, 40, -100, 70, -116)))
    b += table(700, 1100, 548, 790)
    b += cand(1050, 548, 70) + halo(1050, 470, 130, .18)
    b += bottle(760, 548, "#8aa8c0", 70) + bottle(806, 548, "#c88a9a", 52) + book(890, 548, 120) + rect(720, 536, 34, 12, "#c9a050")
    # the little scissors at his finger tips
    b += g(722, 590, 1.0, line(-8, -6, 30, 12, "#8a8e98", 5) + line(-8, 12, 30, -6, "#8a8e98", 5) + '<circle cx="38" cy="16" r="9" fill="none" stroke="#8a8e98" stroke-width="5"/><circle cx="38" cy="-10" r="9" fill="none" stroke="#8a8e98" stroke-width="5"/>')
    # patent boots with narrow toes and straps
    for x in (1130, 1185):
        b += path(f"M{x} 690 H{x+30} L{x+32} 772 Q{x+70} 776 {x+74} 794 H{x} Z", "#17121a") + rect(x + 4, 696, 5, 70, "#fff", 'opacity=".35"')
    return svg(b, d)


# ============================================================ 32  Youth: the moonlit night on the gallery
def a32():
    r = R(32); d, b = sky("#141c3c", "#3c5480")
    b += "".join(circ(r.randint(0, 1600), r.randint(20, 330), r.uniform(1, 2.6), PAPER, .7) for _ in range(50))
    b += halo(820, 190, 260, .22, "#f4f0d0") + circ(820, 190, 74, "#f6f2d8") + circ(796, 170, 12, "#e4dfc0") + circ(842, 208, 17, "#e4dfc0")
    b += path("M0 470 Q200 400 420 450 T880 440 T1300 420 T1600 440 V900 H0Z", "#1c2c38")
    b += path("M0 520 Q600 490 1600 520 V900 H0Z", "#24383c")
    b += ell(850, 600, 420, 66, "#4a6a92") + "".join(rect(820 - w / 2, y, w, 6, "#f4f0d0", 'opacity=".55" rx="3"') for y, w in ((556, 40), (574, 90), (592, 130), (612, 100), (630, 60)))
    for x, h, l in ((150, 470, 1), (300, 390, -1), (1340, 480, -1)):
        b += path(f"M{x-13} 700 L{x-6} {700-h} H{x+6} L{x+13} 700Z", "#cfd4d8") + "".join(rect(x - 9, 700 - k * h / 7, 14, 6, "#2a2a30") for k in range(1, 7))
        b += ell(x, 700 - h, 120, 70, "#1e3438") + "".join(path(f"M{x-100+i*28} {710-h} q{l*14} {90} {-l*6} {150+(i%3)*40}", "none", 'stroke="#2c4a48" stroke-width="12" stroke-linecap="round"') for i in range(8))
    # the gallery: floor, posts, rail
    b += rect(0, 700, 1600, 200, "#4a382e") + "".join(line(0, y, 1600, y, "#372820", 4) for y in (750, 810, 870))
    b += "".join(rect(x, 620, 14, 90, "#b8b0a0") for x in range(40, 1600, 90) if not 560 < x < 1060) + rect(0, 612, 600, 18, "#d8d0bc") + rect(1070, 612, 530, 18, "#d8d0bc")
    b += rect(470, 0, 46, 720, "#c8c0b0") + rect(1500, 0, 46, 720, "#c8c0b0") + rect(0, 0, 1600, 44, "#2a2028")
    # the mattress with a blanket, the youth sitting up, looking at the moon
    b += path("M560 790 Q560 760 600 760 H1130 Q1170 760 1170 800 V830 H560Z", "#d8d0c0") + path("M800 766 Q960 726 1150 772 L1166 826 H820Z", "#7a5a6a")
    b += g(690, 790, 1.7, path("M-30 0 Q-34 -70 -6 -86 Q26 -88 30 -46 L96 -44 Q108 -20 90 0Z", "#e8e4dc") + rect(-4, -98, 11, 16, SKIN) + circ(6, -110, 19, SKIN)
                 + path("M-14 -108 Q-20 -136 6 -132 Q28 -130 26 -114 Q14 -124 4 -120 Q-4 -118 -4 -100Z", NHAIR)
                 + path("M0 -70 Q20 -30 74 -40", "none", 'stroke="#f6f2ea" stroke-width="14" stroke-linecap="round"') + circ(78, -40, 7, SKIN))
    b += cand(1330, 830, 46, .9) + halo(1330, 770, 90, .14)
    b += ell(420, 870, 26, 14, "#5a8a58") + circ(408, 858, 7, "#8ab870") + circ(430, 858, 7, "#8ab870")
    return svg(b, d)


# ============================================================ 33  The neighbours
def a33():
    d, b = wall("#e8d8c0", "#f2e6d0", 660, "#a87c50", wains="#d8b8a0")
    b += "".join(circ(x, y, 5, "#d8a0a0", .5) for x in range(40, 1600, 80) for y in range(40, 500, 80))
    b += pane(620, 100, 360, 370, "#c4e0f0", "#f8f2e0")
    # through the window: the son in his father's old bekesha coming from the field
    b += rect(624, 380, 352, 86, "#d8b858") + human(890, 448, .62, "man", "#6a5a3a", hair="#8a6a3a", turn=1)
    b += path("M606 94 h90 q-20 180 -40 396 h-50Z M994 94 h-90 q20 180 40 396 h50Z", "#c8706a")
    for x, c in ((650, "#c4485a"), (730, "#e8a0b0"), (880, "#c4485a"), (950, "#e8c04a")):
        b += rect(x - 22, 470, 44, 34, "#b0643a") + "".join(circ(x + dx, 448 + dy, 13, c) for dx, dy in ((-14, 6), (0, -8), (14, 8))) + ell(x, 468, 26, 9, "#5a7a42")
    b += rect(596, 504, 408, 12, "#f8f2e0")
    # canary in a cage
    b += line(300, 0, 300, 130, "#8a6a40", 4) + path("M230 250 Q230 130 300 130 Q370 130 370 250Z", "none", 'stroke="#a8803a" stroke-width="6"') + "".join(line(x, 148 if x in (250, 350) else 134, x, 250, "#a8803a", 3) for x in (250, 275, 300, 325, 350)) + rect(226, 250, 148, 14, "#a8803a")
    b += ell(302, 214, 24, 16, "#f4d040") + circ(322, 200, 11, "#f4d040") + path("M332 198 l14 3 l-14 5Z", "#c87030")
    b += rect(1250, 190, 200, 150, "#c9a050") + rect(1264, 204, 172, 122, "#8ab0a0") + path("M1270 320 q50 -90 90 -30 t70 -20", "none", 'stroke="#5a7a42" stroke-width="10"')
    # Papa bows to the merry little widow; the handsome daughter stands apart
    b += papa(420, 800, 1.55, turn=0, arms=((-24, -135, -36, -96), (24, -135, 62, -112)))
    b += lady(690, 790, 1.22, "#8a5a8a", "#b8a890", turn=1, arms=((-24, -122, -38, -96), (24, -122, 52, -104)))
    b += path("M666 588 q24 -20 50 0", "none", 'stroke="#f8f2e0" stroke-width="10"')
    b += lady(1130, 800, 1.55, "#5a7ab0", FAIR, arms=((-24, -122, -20, -76), (24, -122, 20, -76)))
    b += rect(1300, 640, 180, 18, "#7a4a30") + rect(1320, 658, 14, 100, "#5a3420") + rect(1446, 658, 14, 100, "#5a3420") + bottle(1390, 640, "#e8e0f0", 70) + "".join(circ(1390 + dx, 562 + dy, 14, c) for dx, dy, c in ((-20, 4, "#e8a0b0"), (0, -12, "#c4485a"), (20, 6, "#f8f2e0")))
    return svg(b, d)


# ============================================================ 34  Father's marriage: courting in the garden
def a34():
    r = R(34); d, b = sky("#9cc4e4", "#f4e8c4"); b += clouds(r, 5, 200)
    b += path("M0 520 Q400 470 800 500 T1600 490 V900 H0Z", "#7a9a52") + path("M0 640 Q500 610 1000 650 T1600 630 V900 H0Z", "#668844")
    b += tree(150, 600, 1.0, "#4f7a3a") + tree(1500, 580, .85, "#5c8442")
    b += birch(1240, 640, 390, 150, 1.2, 34)
    b += path("M620 900 Q700 720 960 640 L1060 640 Q960 740 1000 900Z", "#d8bc88")
    # flower beds
    for _ in range(70):
        x = r.choice((r.randint(60, 460), r.randint(1100, 1540))); y = r.randint(780, 880)
        b += line(x, y, x, y + 16, "#466a30", 4) + circ(x, y, r.randint(8, 13), r.choice(("#c4485a", "#f4eee0", "#e8a0b0", "#e8c04a")))
    # bench
    b += rect(550, 656, 440, 22, "#e8e0cc") + rect(560, 560, 420, 18, "#e8e0cc") + rect(560, 602, 420, 18, "#e8e0cc") + "".join(rect(x, 550, 16, 220, "#c8c0a8") for x in (566, 958))
    b += sit(660, 770, 1.65, "#66703e", "#6a5040", bald=True, lean=14, head=6, arms=((-14, -126, -10, -92, 30, -78), (16, -126, 44, -104, 66, -92)))
    b += g(660, 770, 1.65, path("M20 -156 q10 -5 20 2", "none", 'stroke="#5a4030" stroke-width="4"'))
    b += sit(890, 770, 1.6, "#f4ece0", FAIR, turn=1, dress=True, lean=-3, arms=((-14, -126, -18, -96, 14, -84), (16, -126, 30, -96, 30, -82)))
    b += circ(872, 577, 7, "#e89a90", .6) + circ(827, 632, 13, "#c4485a") + line(827, 640, 838, 664, "#466a30", 4)
    # the son, far off, suspecting nothing
    b += niko(420, 660, .8, LIGHT, arms=((-24, -135, -6, -102), (24, -135, 14, -102))) + rect(408, 562, 26, 20, "#d8b848")
    return svg(b, d)


# ============================================================ 35  How we took the news
def a35():
    r = R(35); d, b = wall("#aaa696", "#bdb8a6", 650, "#6a5442", wains="#8a7a66")
    b += rect(80, 90, 420, 590, "#f0e8d4") + rect(100, 110, 380, 560, "#8e9ca8")
    b += "".join(path(f"M{x} 670 Q{x+30} 440 {x+10} 260", "none", 'stroke="#d8d4c8" stroke-width="16"') + line(x + 14, 300, x + 70, 200, "#5a5048", 6) + line(x + 18, 360, x - 40, 270, "#5a5048", 5) for x in (180, 370))
    b += rect(100, 560, 380, 110, "#5a6450")
    b += "".join(ell(r.randint(120, 460), r.randint(140, 650), 10, 6, r.choice(("#d8b030", "#c89028", "#e0c050")), f'transform="rotate({r.randint(-60,60)} 290 380)"') for _ in range(20))
    b += rect(284, 110, 12, 560, "#f0e8d4")
    b += pane(1190, 110, 300, 360, "#8e9ca8", "#f0e8d4", curtain="#7a6a78")
    # the grand piano
    b += path("M560 520 H980 Q1000 450 900 440 Q820 440 800 480 Q760 500 560 490Z", "#231a1c") + rect(560, 500, 440, 64, "#2e2226") + rect(580, 564, 22, 190, "#231a1c") + rect(952, 564, 22, 190, "#231a1c") + rect(590, 488, 200, 20, "#f4eee0") + "".join(rect(600 + i * 19, 488, 8, 12, "#231a1c") for i in range(10))
    # Papa holds out his hands: the younger son takes one and kisses it; Lyubochka at his side; Volodya paces with the pipe
    b += papa(830, 830, 1.65, "#4a4458", arms=((-24, -135, -40, -92), (24, -135, 66, -112)))
    b += shadow(1000, 830, 62) + g(1000, 830, 1.55, rect(-15, -76, 13, 76, "#2a2a34") + rect(5, -76, 13, 76, "#2a2a34") + rect(-21, -7, 24, 8, "#14100e") + rect(1, -7, 24, 8, "#14100e")
                 + path("M-30 -124 Q-14 -146 8 -132 L24 -66 L14 -46 L0 -68 L-12 -58 L-18 -66Z", UNI) + buttons(-112, -82) + circ(-28, -144, 17, SKIN)
                 + path("M-42 -150 Q-34 -170 -16 -164 Q-4 -156 -12 -138 Q-18 -152 -30 -152 Q-38 -152 -42 -150Z", NHAIR)
                 + path("M-18 -128 Q-22 -100 -44 -116", "none", f'stroke="{UNI}" stroke-width="12" stroke-linecap="round"') + circ(-45, -118, 6, SKIN))
    b += lady(690, 830, 1.2, "#c8788a", "#1e1612", arms=((-24, -122, -30, -86), (24, -122, 44, -118)))
    b += volodya(1360, 810, 1.55, turn=1, arms=((-24, -135, -16, -92), (24, -135, 36, -134)))
    b += line(1302, 601, 1248, 608, "#3a2418", 8) + rect(1232, 590, 22, 26, "#5a3420") + path("M1242 584 q-14 -24 2 -44 q14 -20 -4 -40", "none", 'stroke="#e4e0d8" stroke-width="7" opacity=".6"')
    return svg(b, d)


# ============================================================ 36  University: the lecture hall
def a36():
    d, b = wall("#e2d2a8", "#efe2bc", 660, "#8a6644")
    for x in (90, 420, 750): b += pane(x, 60, 190, 330, "#cce4f4", "#f8f0dc") + beam(x + 10, 70, 170, 600, .55, .18)
    # professor at the rostrum
    b += man(1360, 560, 1.15, "#2a3a6a", "#b0aaa0", arms=((-24, -135, -48, -116), (24, -135, 40, -100)))
    b += path("M1260 430 H1470 L1450 660 H1280Z", "#6a4430") + rect(1246, 420, 238, 22, "#82563a") + rect(1290, 470, 150, 150, "#5a3826") + paper(1330, 420, 80, 10, -4)
    b += rect(1030, 90, 180, 280, "#2f4a40", 'stroke="#6a4a38" stroke-width="12"') + path("M1060 150 q30 -30 50 0 t50 0 M1060 220 h110 M1070 260 h80", "none", 'stroke="#e8e8d8" stroke-width="5"')
    # back bench
    cols = (UNI, "#2e4474", "#22345c")
    for i, (x, hr) in enumerate(((150, "#4a3020"), (330, "#c8c4bc"), (510, "#2a1c14"), (690, "#8a6438"), (870, DHAIR), (1050, "#4a3524"))):
        b += bust(x, 470, .95, cols[i % 3], hr)
    b += path("M300 420 l8 -18 l8 12 l10 -18 l8 18 l12 -14 l6 22", "none", 'stroke="#c8c4bc" stroke-width="8"')
    b += rect(60, 540, 1120, 24, "#7a5434") + rect(70, 564, 1100, 60, "#5a3a24")
    # front bench: Niko among them, drawing faces instead of taking notes
    b += bust(200, 620, 1.45, "#22345c", "#2a1c14")
    b += bust(520, 610, 1.6, UNI, NHAIR) + g(520, 610, 1.6, buttons(36, 84) + path("M-7 -74 l-4 -9 l9 6 l4 -10 l4 11", "none", f'stroke="{NHAIR}" stroke-width="5"'))
    b += bust(880, 624, 1.4, "#2e4474", "#8a6438")
    b += rect(40, 750, 1180, 26, "#8a5e3a") + rect(60, 776, 1140, 124, "#66422a")
    b += path("M410 750 L440 692 H640 L660 750Z", PAPER)
    for a in range(9):
        import math
        t = a * math.tau / 9
        b += circ(round(540 + 46 * math.cos(t)), round(722 + 18 * math.sin(t)), 8, "none").replace('fill="none"', 'fill="none" stroke="#4a3a30" stroke-width="3"')
        b += line(round(540 + 46 * math.cos(t)) + 8, round(722 + 18 * math.sin(t)), round(540 + 46 * math.cos(t)) + 13, round(722 + 18 * math.sin(t)) + 2, "#4a3a30", 3)
    b += line(470, 710, 432, 672, "#e8e0d0", 6) + circ(470, 712, 15, SKIN) + circ(652, 738, 15, SKIN)
    b += book(160, 750, 120, "#3a5a4a") + paper(900, 750, 130, 14, 2)
    return svg(b, d)


# ============================================================ 37  Affairs of the heart: hiding at the riding school
def a37():
    d, b = wall("#b8a488", "#cbb89a", 610, "#c8a870")
    for x in (110, 450, 790, 1130): b += path(f"M{x} 420 V190 Q{x+110} 60 {x+220} 190 V420Z", "#cfe0ee", 'stroke="#7a6248" stroke-width="12"') + line(x + 110, 126, x + 110, 420, "#7a6248", 7) + line(x, 260, x + 220, 260, "#7a6248", 7)
    b += rect(0, 470, 1600, 150, "#8a6444") + "".join(rect(x, 470, 10, 150, "#6a4a30") for x in range(0, 1600, 110)) + rect(0, 462, 1600, 16, "#a07a50")
    b += "".join(ell(x, y, 30, 6, "#b08c58") for x, y in ((700, 800), (900, 860), (1300, 820), (1480, 760), (620, 860)))
    # the plump horsewoman, riding side-saddle
    b += shadow(1100, 780, 170) + horse(1100, 780, 1.85, "#6a3a24", 1)
    b += g(1085, 560, 1.55, path("M-34 -6 Q-30 40 -74 112 L44 110 Q52 40 36 -6Z", "#2f4a5a") + path("M-34 0 Q-42 -76 0 -80 Q42 -76 34 0Z", "#2f4a5a") + circ(0, -102, 21, SKIN)
                 + path("M-22 -104 Q-20 -130 2 -126 Q24 -124 22 -104 Q4 -118 -22 -104Z", "#5a3420") + rect(-20, -148, 40, 26, "#1a1418") + ell(0, -122, 32, 7, "#1a1418") + path("M18 -144 q34 -14 30 30", "none", 'stroke="#e8e0d0" stroke-width="7"')
                 + path("M14 -56 Q50 -30 66 -24", "none", 'stroke="#2f4a5a" stroke-width="17" stroke-linecap="round"') + circ(70, -22, 7, SKIN))
    b += path("M1194 527 Q1260 470 1330 450", "none", f'stroke="{INK}" stroke-width="4"')
    # footmen with fur coats, and behind them the timid admirer peeping out
    b += niko(292, 802, 1.5)
    for x, c in ((170, "#4a6a5a"), (350, "#6a4a5a")):
        b += man(x, 830, 1.55, c, "#8a7a6a", arms=((-24, -135, -40, -92), (24, -135, 30, -92)))
        b += g(x + 12, 830, 1.55, path("M-46 -116 Q-10 -134 30 -112 L42 -44 Q10 -30 -34 -40 Z", "#7a5638") + path("M-46 -116 Q-10 -96 30 -112", "none", 'stroke="#c8a878" stroke-width="12" stroke-linecap="round"') + circ(-30, -92, 7, SKIN) + circ(32, -84, 7, SKIN))
    return svg(b, d)


# ============================================================ 38  Society: alone at the ball
def a38():
    d, b = wall("#e6cc94", "#f0dcae", 580, "#8a5e36")
    b += parquet(580, "#9a6c40", "#7a5030")
    for x in (200, 560, 920): b += pane(x - 70, 110, 140, 330, "#263860", "#9a6a30", curtain="#a8484a")
    b += chandelier(380, 40, 300) + chandelier(920, 40, 300)
    for x, c, hr, dr in ((150, "#2a2a3a", VHAIR, "#a8c0d8"), (470, "#2a2a3a", "#6a4a30", "#e8d8b8"), (790, "#2a2a3a", "#1e1612", "#c88aa0")):
        a_m = ((-24, -135, -6, -96), (24, -135, 62, -120)); a_l = ((-22, -125, -58, -122), (22, -125, 30, -90))
        b += man(x, 700, 1.15, c, hr, arms=a_m) + lady(x + 90, 700, 1.15, dr, "#8a5a38" if x != 150 else FAIR, arms=a_l)
    # the young princess turns away, puzzled
    b += lady(1090, 830, 1.55, "#f4eee4", "#7a5434", turn=1, arms=((-22, -122, -28, -80), (22, -122, 8, -96)))
    b += rect(1310, 40, 40, 700, "#f4ecd8") + rect(1530, 40, 40, 700, "#f4ecd8") + rect(1296, 700, 68, 30, "#c8bca0") + rect(1516, 700, 68, 30, "#c8bca0")
    # Niko, curled, alone by the column with his smile
    b += niko(1440, 850, 1.65, arms=((-24, -135, -16, -86), (24, -135, 16, -86)))
    b += g(1440, 850, 1.65, "".join(circ(x, y, 7, NHAIR) for x, y in ((-17, -170), (-13, -181), (0, -186), (13, -181), (17, -170))) + path("M-6 -153 q6 5 12 0", "none", f'stroke="{INK}" stroke-width="2.5"') + circ(-6, -163, 2, INK) + circ(6, -163, 2, INK) + circ(-10, -156, 3, "#e89080") + circ(10, -156, 3, "#e89080"))
    return svg(b, d)


# ============================================================ 39  The students' party: the burning punch
def a39():
    d, b = wall("#141428", "#22223c", 690, "#1c161c")
    for x in (120, 1280): b += pane(x, 120, 200, 320, "#1c2850", "#2e2634", curtain="#3a2a44")
    b += halo(800, 500, 620, .14, "#6a9aff") + halo(800, 500, 300, .14, "#8ab8ff")
    # students along the walls, coats off
    for x, y, s, c, hr in ((250, 480, 1.25, "#c8d0e4", "#3a2a1a"), (470, 450, 1.3, UNI, FAIR), (1130, 450, 1.3, "#d8dcec", "#2a1c14"), (1350, 480, 1.25, UNI, "#8a6438")):
        b += bust(x, y, s, c, hr, collar="#e8ecf4")
    # Niko with a glass, not as merry as he pretends
    b += bust(640, 440, 1.45, "#dfe4f0", NHAIR, collar="#f8f8fc")
    # the Dorpat student in white shirt sleeves pours and holds the ladle
    b += bust(980, 420, 1.6, "#f0f2f8", "#c89858", collar="#c8485a")
    b += table_cloth(150, 1450, 620, 190, "#c4c4d4")
    # the tureen, three crossed swords and the sugar loaf in blue flame
    b += path("M660 540 Q680 640 800 640 Q920 640 940 540Z", "#d8dce8") + ell(800, 540, 140, 24, "#eef0f8") + ell(800, 540, 122, 17, "#4a2a3a") + rect(760, 634, 80, 14, "#b8bcc8")
    for x1, y1, x2, y2 in ((620, 512, 990, 524), (650, 560, 950, 470), (650, 470, 950, 560)):
        b += line(x1, y1, x2, y2, "#aab4c8", 7) + circ(x1, y1, 11, "#c9a050") + line(x1 - 4, y1 - 14, x1 + 4, y1 + 14, "#c9a050", 6)
    b += path("M765 512 L780 404 Q800 376 820 404 L835 512Z", "#f4f6ff")
    for x, y, s in ((800, 410, 2.3), (768, 480, 1.7), (834, 470, 1.9), (726, 540, 1.6), (874, 540, 1.8), (800, 546, 1.5)):
        b += path(f"M{x} {y-34*s} q{-14*s} {20*s} 0 {34*s} q{14*s} {-12*s} 0 {-34*s}", "#5a9cff", 'opacity=".85"') + path(f"M{x} {y-18*s} q{-6*s} {10*s} 0 {18*s} q{6*s} {-6*s} 0 {-18*s}", "#cfe4ff")
    b += path("M930 470 L1010 530", "none", 'stroke="#f0f2f8" stroke-width="22" stroke-linecap="round"') + circ(1016, 536, 11, SKIN)
    b += path("M620 500 Q600 580 590 600", "none", 'stroke="#dfe4f0" stroke-width="20" stroke-linecap="round"') + glass(586, 628)
    for x in (270, 420, 1060, 1200, 1330): b += glass(x, 640)
    b += "".join(bottle(x, 632, "#2e4a3a", 130) for x in (215, 1400)) + bottle(1140, 632, "#5a3a2a", 110)
    b += cand(340, 640, 30) + rect(326, 632, 28, 10, "#a8a8b8") + path("M340 596 q-8 -30 6 -56", "none", 'stroke="#9a9ab0" stroke-width="5" opacity=".6"')
    return svg(b, d)


# ============================================================ 40  Friendship with the Nekhlyudovs: an evening of music
def a40():
    d, b = wall("#5a4a52", "#7a6260", 660, "#6a4430", wains="#54404a")
    b += pane(90, 100, 240, 370, "#24305a", "#3a2a30", curtain="#8a4a50")
    b += rect(560, 130, 170, 210, "#c9a050") + rect(574, 144, 142, 182, "#6a5a4a") + circ(645, 210, 30, "#c8a888") + path("M600 326 q45 -90 90 0Z", "#3a2a30")
    b += halo(1020, 420, 460, .22) + halo(250, 500, 260, .2)
    # piano and Varenka singing beside it
    b += rect(150, 430, 250, 230, "#2e1e1c") + rect(140, 418, 270, 20, "#3e2a26") + rect(150, 560, 290, 24, "#3e2a26") + rect(402, 548, 40, 14, "#f4eee0") + rect(420, 584, 14, 150, "#2e1e1c") + rect(160, 660, 20, 74, "#2e1e1c")
    b += holder(200, 418, 60) + paper(320, 418, 90, 60, -3)
    b += lady(520, 800, 1.55, "#d8d0b8", "#8a5a38", arms=((-22, -122, -52, -104), (22, -122, -6, -96))) + paper(455, 648, 60, 46, -8)
    # sofa: the mother embroidering, the aunt beside her
    b += rect(760, 510, 460, 150, "#4a6a58", 'rx="30"') + rect(740, 640, 500, 66, "#5a7a66", 'rx="16"') + "".join(rect(x, 700, 18, 50, "#3a2418") for x in (770, 1190))
    b += sit(860, 750, 1.45, "#4a3458", "#4a3a34", dress=True, arms=((-14, -126, -10, -94, 24, -86), (16, -126, 36, -96, 50, -90)))
    b += circ(931, 620, 30, "none").replace('fill="none"', 'fill="#f4eee4" stroke="#a8803a" stroke-width="6"') + circ(931, 620, 8, "#c4485a")
    b += sit(1090, 750, 1.4, "#7a5a40", "#b0a49a", turn=1, dress=True)
    # Niko at ease in an armchair, listening
    b += armchair(1390, 790, 1.35, "#8a3a3a") + sit(1400, 790, 1.55, UNI, NHAIR, turn=1, uni=True, lean=-8, arms=((-14, -126, -20, -92, 12, -78), (16, -126, 26, -116, 20, -138)))
    b += rect(620, 640, 110, 14, "#5a3420") + rect(668, 654, 14, 100, "#5a3420") + holder(675, 640, 70)
    return svg(b, d)


# ============================================================ 41  The quarrel with Dmitri
def a41():
    d, b = wall("#4a5460", "#66707a", 650, "#5a4030", wains="#454c5a")
    b += pane(130, 100, 240, 350, "#20284a", "#2e2630", curtain="#5a4a4a")
    b += shelf(520, 160, 340, 3, 41)
    # the door into the next room
    b += rect(1290, 130, 230, 540, "#3a2a24") + rect(1310, 150, 190, 520, "#d8b470") + path("M1310 150 L1360 175 V650 L1310 670Z", "#6a4a32")
    b += halo(900, 470, 420, .22)
    b += table(720, 1040, 560, 760) + holder(800, 560, 90) + glass(900, 560, "#b86a28") + glass(960, 560, "#b86a28") + bottle(1005, 560, "#c9c6c0", 74) + paper(860, 560, 70, 10, 5)
    # the rocking chair, still swinging, empty
    rock = (path("M-90 -10 Q0 26 92 -14", "none", 'stroke="#4a2e1c" stroke-width="12" stroke-linecap="round"') + line(-52, 0, -60, -190, "#6a4228", 12) + line(46, -4, 40, -80, "#6a4228", 12)
            + rect(-62, -90, 116, 16, "#7a5030") + rect(-70, -196, 24, 70, "#7a5030") + line(-58, -132, 30, -128, "#6a4228", 10))
    b += f'<g transform="translate(280 790) rotate(-13) scale(1.3)">{rock}</g>' + path("M140 720 q-24 26 -10 60 M420 690 q26 20 20 56", "none", 'stroke="#d8d0c0" stroke-width="5" opacity=".6"')
    # Niko has jumped up, Dmitri stiffly turns toward the door
    b += niko(560, 830, 1.6, arms=((-24, -135, -44, -96), (24, -135, 66, -126)))
    b += dmitri(1250, 820, 1.72, turn=0, arms=((-24, -135, -18, -96), (24, -135, 8, -138)))
    return svg(b, d)


# ============================================================ 42  The stepmother waits for Papa
def a42():
    r = R(42); d, b = wall("#1e2238", "#30334e", 660, "#33261f", wains="#262944")
    b += pane(560, 110, 260, 370, "#3a4a78", "#2a2430", curtain="#4a3a58") + "".join(circ(r.randint(575, 805), r.randint(125, 465), r.uniform(2, 4.5), "#eef0f8", .85) for _ in range(40))
    b += rect(1180, 130, 260, 540, "#160e0e") + path("M1180 130 L1130 160 V700 L1180 670Z", "#5a3c28") + rect(1166, 116, 288, 18, "#4a3022")
    b += rect(380, 160, 90, 130, "#c9a050") + rect(392, 172, 66, 106, "#4a4a5a")
    b += circ(960, 200, 52, "#e8dcc0") + circ(960, 200, 52, "none").replace('fill="none"', 'fill="none" stroke="#6a4a30" stroke-width="10"') + line(960, 200, 988, 222, INK, 6) + line(960, 200, 960, 160, INK, 4)
    b += halo(620, 560, 480, .26)
    # armchair and the abandoned novel
    b += armchair(240, 760, 1.35, "#5a3a4a") + book(200, 700, 96, "#d8b848")
    # Dunechka in a grey blouse and white skirt, with a shawl and a candle
    b += lady(580, 830, 1.7, "#e8e4dc", FAIR, arms=((-22, -122, -20, -86), (22, -122, 54, -108)))
    b += g(580, 830, 1.7, path("M-18 -138 Q0 -130 18 -138 L26 -82 Q0 -70 -26 -82Z", "#8a8a96") + path("M-20 -138 Q-42 -110 -34 -66 L-16 -92 L0 -122 L18 -94 L34 -74 Q40 -114 20 -138 Q0 -126 -20 -138Z", "#7a4a54")
                 + path("M-14 -172 q-18 16 -10 40 M15 -172 q14 12 9 30", "none", f'stroke="{FAIR}" stroke-width="6"') + path("M22 -122 Q40 -104 54 -108", "none", 'stroke="#8a8a96" stroke-width="11" stroke-linecap="round"') + circ(56, -108, 6, SKIN))
    b += rect(664, 640, 30, 12, "#c9a050") + cand(679, 640, 46) + halo(679, 570, 130, .24)
    # Papa comes back from the club in his overcoat, hat in hand, ashamed
    b += man(1100, 830, 1.78, "#2e2a34", "#6a5040", bald=True, moust="#5a4030", turn=1, arms=((-24, -135, -28, -84), (24, -135, 30, -88)))
    b += g(1100, 830, 1.78, path("M-28 -112 L-36 -34 H36 L28 -112 L0 -98Z", "#2e2a34") + path("M-20 -140 L0 -112 L20 -140 L10 -144 L0 -126 L-10 -144Z", "#6a5040"), 1)
    b += rect(1024, 690, 66, 56, "#14100e") + ell(1057, 690, 50, 10, "#14100e")
    b += "".join(circ(1100 + dx, 560 + dy, 3.5, "#fff", .85) for dx, dy in ((-44, 0), (40, -6), (-30, 40), (46, 50), (8, 90)))
    return svg(b, d)


# ============================================================ 43  New comrades: Zukhin's room
def a43():
    d, b = wall("#8a7454", "#a48c66", 660, "#5a4230")
    b += "".join(path(f"M{x} 0 q14 200 -6 420", "none", 'stroke="#7a6448" stroke-width="4" opacity=".4"') for x in range(90, 1600, 170))
    b += rect(0, 120, 60, 540, "#6a4a32") + pane(150, 110, 210, 280, "#2a3458", "#4a3426")
    b += circ(1186, 180, 9, "#3a2418") + path("M1170 184 H1202 L1232 208 L1250 330 L1226 336 L1216 250 L1222 410 H1150 L1156 250 L1146 336 L1122 330 L1140 208Z", "#2e4474") + path("M1174 186 L1186 232 L1198 186", "none", 'stroke="#1c2c50" stroke-width="5"') + buttons(250, 330).replace('cx="-7"', 'cx="1176"').replace('cx="7"', 'cx="1196"') + rect(1300, 200, 190, 12, "#4a3020") + book(1310, 200, 90, "#6a3a32") + book(1400, 200, 70, "#3a5a4a")
    b += halo(760, 440, 440, .26)
    # Niko, without his coat, on the sofa at the side
    b += rect(1110, 530, 440, 150, "#6a3a34", 'rx="28"') + rect(1090, 660, 480, 70, "#7a4a40", 'rx="14"') + "".join(rect(x, 724, 18, 50, "#2e1c14") for x in (1120, 1520))
    b += sit(1360, 772, 1.65, "#f6f2ea", NHAIR, turn=1, trou=UNI, lean=-10, arms=((-14, -126, -22, -96, 0, -76), (16, -126, 30, -90, 46, -82)))
    # Zukhin, stocky and dark with stubble, reads the notebook aloud
    b += chair(330, 790, 1.6) + sit(330, 790, 1.6, "#d8909a", "#17100e", beard="#3a2e2a", lean=4, arms=((-14, -126, -6, -94, 42, -100), (16, -126, 40, -100, 64, -108)))
    b += path("M392 596 L446 576 L470 636 L416 656Z", PAPER) + "".join(line(410 + i * 5, 594 + i * 13, 448 + i * 5, 580 + i * 13, "#8a7a62", 3) for i in range(4))
    # Operov and another student behind the table
    b += bust(650, 480, 1.3, "#b8b4a0", "#c8a060", collar="#8a3a34") + bust(930, 490, 1.35, "#c87a84", "#5a3a22", collar="#f1e6cc")
    b += g(650, 480, 1.3, '<g fill="none" stroke="#3a3030" stroke-width="3"><circle cx="-10" cy="-48" r="7"/><circle cx="10" cy="-48" r="7"/><path d="M-3 -48 H3"/></g>')
    b += table(520, 1060, 590, 800, "#8a6a48", "#5a4030") + rect(560, 614, 460, 80, "#6a4c34")
    b += cand(600, 590, 74) + bottle(1000, 590, "#3a2a20", 40) + cand(1000, 554, 62) + halo(600, 500, 120, .2) + halo(1000, 470, 120, .2)
    b += bottle(700, 590, "#8ab4a8", 130) + glass(752, 590, "#dfe8e8") + ell(850, 582, 52, 12, "#a8683a") + path("M830 578 q10 -34 40 -20 l-8 24Z", "#c8865a") + line(866, 560, 896, 546, PAPER, 9) + ell(930, 582, 30, 10, "#fff") + paper(650, 590, 60, 12, -6)
    for x, y, s in ((470, 300, 1.0), (820, 240, 1.3), (1080, 330, .9)):
        b += path(f"M{x} {y} q{-60*s} {-30*s} 0 {-60*s} q{60*s} {-28*s} {10*s} {-66*s} M{x+60} {y+30} q{80*s} {-20*s} {40*s} {-60*s}", "none", 'stroke="#e8e0d0" stroke-width="18" stroke-linecap="round" opacity=".28"')
    return svg(b, d)


# ============================================================ 44  Farewell to Semyonov in the barracks
def recruit(x, y, s=1.0, turn=0):
    return sit(x, y, s, "#7a7a7e", "#6a5a4a", turn=turn, trou="#c8c4b8", seat=40)


def a44():
    d, b = wall("#18181c", "#2a2826", 660, "#2c241e")
    for x in (120, 500, 880, 1260): b += rect(x, 90, 130, 150, "#1e2844", 'stroke="#3a322a" stroke-width="10"') + line(x + 65, 90, x + 65, 240, "#3a322a", 7)
    b += rect(0, 270, 1600, 22, "#3a2e24")
    # the back row of plank beds with recruits
    b += rect(0, 480, 1600, 30, "#5a4432") + rect(0, 510, 1600, 60, "#3a2a20")
    for i, x in enumerate((90, 290, 470, 1150, 1370, 1520)): b += recruit(x, 510, .9, turn=i % 2)
    b += ell(670, 468, 90, 24, "#6a6a6e") + circ(580, 462, 20, "#d8b890") + ell(910, 466, 100, 26, "#5e5e64") + circ(1020, 462, 20, "#d0b088")
    b += halo(1300, 380, 180, .2) + halo(180, 370, 180, .2)
    for x in (180, 1300): b += rect(x - 3, 292, 6, 70, "#4a3a2a") + ell(x, 374, 26, 12, "#8a5a3a") + flame(x, 366, .8)
    # the front plank bed
    b += rect(760, 700, 840, 36, "#7a5a3e") + rect(770, 736, 820, 80, "#4a3626") + "".join(rect(x, 736, 22, 140, "#3a2a1e") for x in (790, 1160, 1550))
    b += halo(1120, 540, 340, .3) + halo(1420, 600, 180, .3)
    # Semyonov: cropped grey head, shaved blue forehead, greatcoat over his shoulders, feet up
    b += g(1140, 705, 1.75, path("M-44 0 Q-48 -92 -8 -102 Q32 -100 36 -30 L40 0Z", "#8a8a8e") + path("M-14 -96 L-8 -20 H18 L14 -96Z", "#e0dcd0")
                 + path("M-30 -4 Q30 -70 70 -40 L96 0Z", "#c8c4b8") + rect(-6, -114, 12, 16, SKIN) + circ(0, -126, 20, SKIN)
                 + path("M-20 -130 Q-18 -150 0 -148 Q19 -150 20 -130 Q0 -140 -20 -130Z", "#b8b8bc") + path("M-16 -134 Q0 -143 16 -134", "none", 'stroke="#8a9ab0" stroke-width="4"')
                 + circ(-7, -126, 2.4, INK) + circ(7, -126, 2.4, INK) + path("M-8 -116 Q0 -110 8 -116", "#fff", f'stroke="{INK}" stroke-width="1.5"')
                 + path("M-22 -80 Q-60 -54 -66 -50", "none", 'stroke="#8a8a8e" stroke-width="15" stroke-linecap="round"') + circ(-70, -48, 9, "#c89870"))
    b += recruit(1430, 700, 1.3, turn=1) + rect(1270, 668, 80, 32, "#8a5a3a", 'rx="12"') + ell(1310, 668, 40, 8, "#c8a060")
    # Zukhin reaches out; Niko and Operov stand back
    b += man(230, 850, 1.45, "#b8b4a0", "#c8a060", uni=False, arms=((-24, -135, -26, -86), (24, -135, 28, -90)))
    b += niko(420, 860, 1.65, arms=((-24, -135, -30, -88), (24, -135, 24, -90)))
    b += man(780, 850, 1.45, UNI, "#17100e", uni=True, moust="#3a2e2a", arms=((-24, -135, -32, -90), (24, -135, 108, -116)))
    return svg(b, d)


# ============================================================ 45  I fail
def a45():
    d, b = wall("#c8c4b4", "#dad4c2", 640, "#8a6644", wains="#a89878")
    for x in (80, 420): b += pane(x, 60, 210, 360, "#dce8f0", "#f4eee0")
    b += rect(1150, 60, 170, 250, "#c9a050") + rect(1164, 74, 142, 222, "#3a4a5a") + circ(1235, 140, 30, "#d8b890") + path("M1180 296 q55 -150 110 0Z", "#2a3a30")
    # students waiting on benches at the left
    for x, c, hr in ((110, UNI, "#2a1c14"), (260, "#2e4474", FAIR), (410, UNI, "#6a4a30")):
        b += bust(x, 520, 1.0, c, hr)
    b += rect(30, 600, 500, 26, "#7a5434") + rect(44, 626, 470, 70, "#5a3a24")
    # the examiners behind a table with green cloth
    b += sit(1180, 640, 1.55, "#26346a", "#b8b0a4", turn=1, bald=True, uni=True) + sit(1420, 640, 1.55, "#26346a", "#4a3524", turn=1, uni=True, arms=((-14, -126, -18, -92, 8, -80), (16, -126, 34, -94, 46, -92)))
    b += rect(900, 530, 640, 28, "#3a7a58") + rect(920, 558, 600, 230, "#2e6448") + "".join(line(x, 564, x, 786, "#265440", 6) for x in range(980, 1520, 90)) + rect(920, 776, 600, 14, "#c9a050")
    b += "".join(paper(x, 530 - 0, 56, 8, a) for x, a in ((950, -5), (1012, 4), (1072, -2))) + paper(1300, 530, 100, 12, 3) + rect(1420, 500, 36, 30, "#2a2a30") + line(1438, 500, 1466, 440, "#f4f4ee", 7)
    # Iconin pleading
    b += man(470, 850, 1.55, "#2e4474", "#c8a060", uni=True, trou="#7a9ac8", arms=((-24, -135, 14, -108), (24, -135, 30, -104)))
    # Niko walks away from the table, head bowed
    b += shadow(720, 850, 70) + g(720, 850, 1.75, line(-8, -84, -22, -6, "#2a2a34", 15) + line(8, -84, 20, -6, "#2a2a34", 15) + rect(-40, -10, 30, 10, "#14100e") + rect(6, -10, 30, 10, "#14100e")
                 + path("M-24 -68 L-24 -134 Q-4 -152 22 -138 L26 -68 L12 -54 L0 -72 L-14 -54Z", UNI) + buttons(-124, -88)
                 + circ(-10, -156, 18, SKIN) + path("M-30 -154 Q-32 -180 -8 -178 Q14 -176 10 -156 Q0 -170 -12 -164 Q-24 -160 -24 -146Z", NHAIR)
                 + line(-22, -130, -30, -78, UNI, 13) + circ(-30, -72, 7, SKIN) + line(18, -130, 22, -76, UNI, 13) + circ(23, -70, 7, SKIN))
    return svg(b, d)


FILES = {"31a_comme_il_faut": a31, "32a_moonlit_gallery": a32, "33a_the_epifanovs": a33, "34a_courting_in_the_garden": a34,
         "35a_the_news": a35, "36a_lecture_hall": a36, "37a_riding_school": a37, "38a_alone_at_the_ball": a38,
         "39a_burning_punch": a39, "40a_evening_at_nekhlyudovs": a40, "41a_the_quarrel": a41, "42a_waiting_up": a42,
         "43a_zukhins_room": a43, "44a_barracks_farewell": a44, "45a_failed_examination": a45}

if __name__ == "__main__":
    for n, fn in FILES.items():
        open(f"{OUT}/{n}.svg", "w", encoding="utf-8").write(fn()); print("wrote", n)

#!/usr/bin/env python3
"""Episode 02 of The Life of Arseniev: parts 1.IX-1.XV (Christmas-time mass, Senka in the Sinkhole, Easter, the mirror, Baskakov, the attic, the books, Pushkin and Gogol)."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

def rooks(seed, n, x0, x1, y0, y1, col="#14101a"):
    r = R(seed); b = ""
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        b += path(f"M{x-9:.0f} {y:.0f} Q{x-4:.0f} {y-8:.0f} {x:.0f} {y:.0f} Q{x+4:.0f} {y-8:.0f} {x+9:.0f} {y:.0f}", "none", col, 2.4)
    return b

def lantern(x, y, s=1.0):
    return glow(x, y - 20 * s, 150 * s, "#ffc060", .7) + g(rect(-9, -40, 18, 34, "#ffdf8a", 3) + rect(-11, -44, 22, 5, "#2a1a10") + rect(-11, -8, 22, 5, "#2a1a10") + path("M-8 -44 Q0 -64 8 -44", "none", "#2a1a10", 3), x, y, s)

def wheel(x, y, r, col="#8a5a2a"):
    b = circ(x, y, r, "none", f'stroke="{col}" stroke-width="9"') + circ(x, y, 9, "#3a2a1a")
    for k in range(8):
        a = k * math.pi / 4
        b += line(x, y, x + r * math.cos(a), y + r * math.sin(a), col, 4)
    return b

def rafters_cross(x, y, x2, y2, col="#2a1c14", w=26): return line(x, y, x2, y2, col, w)

# ---------------------------------------------------------------- 1. the tarantass to Mass
def tarantass_road():
    b = vgrad(0, 0, W, 560, "#7fb4d8", "#cfe3e8", "#f3e6b8")
    b += glow(1200, 160, 300, "#fff2b0", .6)
    b += hill(470, "#a9b88a", 2, 18) + hill(520, "#c9b25a", 4, 14)
    # standing wheat
    r = R(7)
    b += rect(0, 540, W, 360, "#c4a444")
    for i in range(70):
        x, y = r.uniform(0, W), r.uniform(540, 700)
        b += path(f"M{x:.0f} {y:.0f} q{r.uniform(-6,6):.0f} -30 {r.uniform(-4,4):.0f} -{r.uniform(56,90):.0f}", "none", r.choice(["#d9bd5a", "#b89a3a", "#e6cc70"]), 4)
    # dusty road
    b += path("M0 700 C400 690 1000 700 1600 692 L1600 810 C1000 826 400 818 0 826 Z", "#d6bf94")
    b += path("M0 760 L1600 756", "none", "#bfa57a", 3, op(.6))
    b += rect(0, 810, W, 90, "#c4a444") + "".join(path(f"M{x} 900 q4 -50 -2 -96", "none", "#d9bd5a", 6) for x in range(10, W, 60))
    # dust
    for i in range(14):
        b += ell(120 + i * 44, 740 - (i % 3) * 14, 90 + i * 4, 40, "#efe0bc", op(.22))
    # troika
    for hx, hy, sc, col in ((1290, 770, .66, "#5a3020"), (1180, 790, .68, "#8a6a40"), (1060, 770, .66, "#3a2a22")):
        b += horse(hx, hy, sc, 1, col)
    b += line(1000, 690, 1210, 700, "#2a1a10", 5) + line(1000, 700, 1330, 706, "#2a1a10", 3)
    # tarantass
    b += wheel(520, 760, 62) + wheel(800, 760, 70)
    b += path("M440 720 L920 710 L910 650 L880 640 L470 650 Z", "#2a2a38") + rect(420, 704, 520, 12, "#1a1a22")
    b += rect(470, 600, 300, 54, "#4a2e1c", 6) + rect(780, 600, 130, 50, "#4a2e1c", 6)
    b += path("M440 650 L920 640", "none", "#7a5a30", 5)
    # people (sitting on benches)
    b += alexei_child(560, 640, 1.0, 1, arm=None)
    b += mother(650, 650, .88, 1, sit=True, dress="#8a6a92")
    b += father(740, 650, .9, 1, sit=True, coat="#5a5a60")
    b += rect(500, 596, 300, 12, "#6a4a2a", 5)
    b += man(870, 640, .82, 1, sit=True, coat="#e0b030", trousers="#2a2030", hair="#6a4a2a", style="short", beard=("#6a4a2a", 50), arm=[(30, 40), (110, 20)])
    b += rooks(3, 8, 100, 700, 150, 330)
    return b

# ---------------------------------------------------------------- 2. the village, the river, the church
def village_church():
    b = vgrad(0, 0, W, 520, "#8cc0e0", "#dcecf0", "#fbeec6")
    b += glow(600, 120, 340, "#fff4c0", .55) + rect(0, 500, W, 400, "#6a8a4a")
    # right hill with church
    b += path("M760 900 L760 560 C900 470 1100 380 1250 360 C1420 350 1520 400 1700 470 L1700 900 Z", "#9ab266")
    b += path("M760 560 C900 470 1100 380 1250 360 C1420 350 1520 400 1700 470", "none", "#b8c87e", 6)
    # green yard in front of church
    b += path("M980 530 C1100 470 1300 450 1500 500 L1500 640 L980 640 Z", "#8ea85a")
    # church
    cx = 1220
    b += rect(cx - 90, 300, 180, 190, "#f4efe2") + rect(cx - 60, 190, 120, 120, "#f4efe2") + path(f"M{cx-70} 192 L{cx} 120 L{cx+70} 192 Z", "#3f6a4a") \
        + path(f"M{cx-14} 126 q14 -52 28 0", "#3f6a4a") + rect(cx - 2, 40, 4, 40, "#c79a4a") + circ(cx, 100, 14, "#d9aa3a") + rect(cx + 90, 356, 70, 134, "#f4efe2") + path(f"M{cx+86} 358 L{cx+125} 300 L{cx+164} 358 Z", "#3f6a4a")
    b += "".join(rect(cx - 70 + k * 56, 380, 22, 56, "#5a6a86", 10) for k in range(3)) + rect(cx - 24, 440, 48, 50, "#6a3a2a", 6)
    # crowd
    r = R(12)
    cols = ["#c0443a", "#e8e0c8", "#6a8ac0", "#d8a030", "#8a4a7a", "#4a4440", "#e8e0c8", "#b8584a"]
    for i in range(46):
        x, y = r.uniform(930, 1520), r.uniform(520, 640)
        h = 26 + (y - 520) * .18
        b += ell(x, y, 11, 4, "#00000030") + path(f"M{x-9:.0f} {y:.0f} L{x-6:.0f} {y-h:.0f} L{x+6:.0f} {y-h:.0f} L{x+9:.0f} {y:.0f} Z", r.choice(cols)) + circ(x, y - h - 6, 6.5, SKIN) + (path(f"M{x-7:.0f} {y-h-6:.0f} q7 -12 14 0", r.choice(["#d8d0b8", "#c0443a", "#4a3a30"]), None, 0))
    # river valley left with willows
    b += path("M0 900 L0 520 C200 540 380 600 560 700 C700 740 780 790 780 900 Z", "#7c9a58")
    b += path("M0 600 C200 640 440 760 640 900 L0 900 Z", "#566c3c")
    b += path("M-20 830 C260 770 560 790 1000 760 L1000 900 L-20 900 Z", "#1f2a2e")
    b += path("M-20 840 C260 790 560 810 1000 780", "none", "#5a7078", 4, op(.5))
    # stone bridge
    b += path("M360 800 L360 772 Q540 744 720 772 L720 800 Z", "#a09a8a") + path("M400 800 Q450 776 500 800 M560 800 Q610 776 660 800", "#1f2a2e") + rect(356, 764, 368, 12, "#b8b2a2", 3)
    # road from left hill down to the bridge and up
    b += path("M60 560 C220 620 330 700 370 770 L430 770 C330 690 220 590 120 540 Z", "#d6bf94") + path("M720 772 C800 740 860 700 930 620 L1000 616 C920 700 840 770 740 790 Z", "#d6bf94")
    # willows full of rooks
    for wx, wy, hh in ((200, 800, 270), (860, 790, 250), (940, 800, 200)):
        b += tree(wx, wy, hh, "#2e2418", ("#4a6a40", "#5a7a48", "#3a5a34"), seed=wx)
    b += rooks(9, 26, 120, 330, 560, 700) + rooks(11, 18, 800, 980, 560, 680) + rooks(2, 10, 300, 900, 380, 520)
    # an oak and hives
    b += tree(1500, 500, 220, "#3a2a1c", ("#2f4a28", "#3a5a30", "#27401f"), seed=33)
    b += "".join(rect(1450 + k * 24, 520, 18, 24, "#d8b868", 3) for k in range(4))
    b += alexei_child(1180, 836, .0, 1) if False else ""
    # the family carriage tiny on the road down
    b += g(rect(-26, -20, 52, 16, "#2a2a38") + circ(-14, -4, 9, "#6a4a2a") + circ(14, -4, 9, "#6a4a2a") + circ(-40, -16, 5, "#e0b030"), 262, 664, 1.0)
    return b

# ---------------------------------------------------------------- 3. the Sinkhole at dusk
def sinkhole_dusk():
    b = vgrad(0, 0, W, 600, "#2a2850", "#7a4a6a", "#e89458", "#f4c878")
    b += circ(1180, 340, 54, "#f8e4a8", op(.9)) if False else ""
    b += glow(1300, 520, 420, "#f4a858", .5)
    b += hill(540, "#4a3a4a", 5, 20) + hill(590, "#352b3c", 8, 24)
    # far estate with one lit window
    b += g(rect(-60, -46, 120, 46, "#1f1a24") + path("M-70 -44 L0 -80 L70 -44 Z", "#17121a") + rect(-8, -32, 14, 16, "#ffc873"), 1330, 596, 1.0) + glow(1330, 580, 90, "#ffc873", .5)
    # ravine: dark mass
    b += path("M0 560 C200 580 340 640 520 640 C700 640 820 600 1000 650 C1180 700 1400 690 1600 720 L1600 900 L0 900 Z", "#18141a")
    b += path("M0 700 C220 730 480 700 700 760 C900 820 1200 790 1600 840 L1600 900 L0 900 Z", "#0e0b10")
    r = R(5)
    for i in range(70):
        x, y = r.uniform(120, 1300), r.uniform(650, 860)
        b += ell(x, y, r.uniform(26, 60), r.uniform(18, 40), r.choice(["#202a24", "#17201c", "#26302a", "#1a1a20"]))
    for i in range(30):
        x, y = r.uniform(200, 1200), r.uniform(670, 850)
        b += path(f"M{x:.0f} {y:.0f} q8 -50 {r.uniform(-20,20):.0f} -{r.uniform(40,90):.0f}", "none", "#303a2a", 4)
    # mist
    b += ell(700, 760, 520, 50, "#8a8aa0", op(.12))
    # men with lanterns on the edge, seen from behind (facing the hole -> face left/down)
    for fx, fy, s_ in ((1060, 662, .62), (1140, 676, .6), (960, 650, .56)):
        b += peasant(fx, fy, s_, -1, coat="#4a4238")
    b += father(1220, 690, .72, -1, coat="#2a3328")
    for lx, ly in ((1030, 640), (1190, 655), (930, 628)):
        b += lantern(lx, ly, 1.2)
    # one lantern deep in the hole and a horse's silhouette would be too direct: just far lanterns
    b += lantern(420, 760, .8) + lantern(560, 800, .7)
    # the fence and the sky: crows
    b += rooks(21, 7, 100, 700, 120, 300, "#1a1420")
    return b

# ---------------------------------------------------------------- 4. Easter evening: the Christ-bearers
def easter_procession():
    b = vgrad(0, 0, W, 520, "#a8c0e0", "#f0c8d0", "#fbd8b0")
    b += glow(300, 470, 420, "#ffd8a0", .55)
    b += hill(480, "#9ab07a", 3, 16) + hill(530, "#7a9a5a", 6, 14)
    b += rect(0, 540, W, 360, "#7ea25a")
    r = R(9)
    for i in range(160):
        x, y = r.uniform(0, W), r.uniform(560, 900)
        b += path(f"M{x:.0f} {y:.0f} q3 -14 {r.uniform(-4,4):.0f} -{r.uniform(10,22):.0f}", "none", r.choice(["#5a8a40", "#8ab060", "#6a9a48"]), 3)
    # a path
    b += path("M1500 540 C1200 600 900 650 700 720 C560 770 380 820 200 900 L520 900 C700 830 900 770 1100 700 C1300 640 1560 570 1560 540 Z", "#d8c49a")
    # estate far in the distance with an orchard
    b += house(1380, 538, .42, "#e4d8bc", "#4a6a50") + tree(1180, 540, 120, "#3a2a2a", ("#e8c8d0", "#f0d8dc", "#d8b0c0"), seed=4) + tree(1250, 536, 100, "#3a2a2a", ("#e8c8d0", "#f0d8dc", "#d8b0c0"), seed=5)
    # procession (coming toward us, facing left = flip -1 as the path comes from the right? they walk toward the left-bottom)
    # cross-bearers
    def cross_(x, y, h):
        return rect(x - 5, y - h, 10, h, "#c79a4a") + rect(x - 22, y - h * .82, 44, 9, "#c79a4a") + circ(x, y - h, 6, "#e8d08a")
    pro = [(1040, 690, .78), (1110, 676, .74)]
    for x, y, s_ in ((880, 740, 1.0), (1000, 706, .9)):
        b += peasant(x, y, s_, -1, coat="#e8e0d0", trousers="#6a5a48", arm=[(20, 20), (50, -40)], arm2=[(20, 30), (46, -30)])
    b += cross_(892, 640, 440)
    # girls with icons wrapped in towels
    for i, (x, y, s_) in enumerate(((760, 780, 1.1), (1180, 656, .74), (1250, 640, .7), (1320, 626, .66), (1390, 612, .62))):
        b += baba(x, y, s_, -1, dress=["#c0443a", "#d8a030", "#6a8ac0", "#8a4a7a", "#c0443a"][i], arm=[(20, 20), (40, -40)])
    for x, y, s_ in ((1100, 680, .8), (1160, 670, .76), (1470, 590, .58), (1520, 580, .56)):
        b += peasant(x, y, s_, -1, coat="#e8e0d0", trousers="#6a5a48")
    b += rect(722, 540, 8, 160, "#6a5030") if False else ""
    b += g(rect(-18, -120, 36, 52, "#e8e0d0", 3) + rect(-12, -112, 24, 36, "#c79a4a", 2) + rect(-3, -106, 6, 24, "#e8d08a"), 770, 640, 1.0)
    # small boy and mother at the foreground (left), seen from behind, waiting at the gate
    b += alexei_child(210, 860, 1.0, 1) + mother(300, 870, 1.3, 1, dress="#7a6a86")
    b += rect(60, 700, 24, 170, "#6a5030") + rect(60, 700, 400, 12, "#6a5030") if False else ""
    b += rooks(14, 10, 200, 1200, 120, 340)
    return b

# ---------------------------------------------------------------- 5. the mirror
def mirror_room():
    b = wall("#8a7a6a", "#7a6a5a", "#4a2e20", 660, 4)
    b += rect(0, 0, W, 40, "#00000022")
    # window with last light
    b += window(1180, 190, 260, 340, sky=("#e8b88a", "#f4dcb0"), rain=False, curtain="#7a3a3a", garden=True)
    b += glow(1310, 400, 360, "#ffd8a0", .35)
    # door left
    b += rect(150, 220, 200, 440, "#5a3a24", 6) + rect(170, 244, 160, 170, "#6a4a30", 4) + rect(170, 436, 160, 200, "#6a4a30", 4) + circ(318, 450, 8, GOLD)
    # trumeau: oval mirror in a walnut frame, on a stand
    b += rect(700, 640, 240, 14, "#4a2e1c", 4) if False else ""
    b += ell(800, 400, 130, 190, "#5a3a22") + ell(800, 400, 108, 168, "#c8d4d8") + ell(800, 400, 108, 168, "none", f'stroke="{GOLD}" stroke-width="3" opacity=".6"')
    b += path("M720 300 Q800 240 880 300 L880 330 Q800 280 720 330 Z", "#ffffff", None, 0, op(.18))
    # the reflection: the boy's face from the front (small)
    inner = circ(800, 380, 46, SKIN) + path("M752 372 Q800 310 848 372 L848 352 Q800 300 752 352 Z", "#7a5a3a") + path("M740 480 Q800 420 860 480 L860 560 L740 560 Z", "#b84a42") + circ(785, 382, 4, INK) + circ(815, 382, 4, INK) + path("M788 404 Q800 408 812 404", "none", "#7a3a30", 3)
    b += f'<clipPath id="mc"><ellipse cx="800" cy="400" rx="106" ry="166"/></clipPath><g clip-path="url(#mc)">{inner}</g>'
    b += rect(768, 590, 64, 70, "#5a3a22") + rect(726, 650, 148, 16, "#4a2e1c", 4)
    # chest of drawers
    b += rect(650, 676, 300, 90, "#6a4428", 6) if False else ""
    # bed with a quilt, right
    b += g(rect(-180, -120, 360, 34, "#4a2e1c", 6) + rect(-190, -190, 16, 190, "#4a2e1c") + rect(174, -150, 16, 150, "#4a2e1c") + rect(-170, -150, 340, 70, "#efe9dc", 14) + path("M-60 -140 C-20 -170 140 -170 170 -140 L170 -86 L-60 -86 Z", "#8a3a3c") + ell(-120, -154, 52, 20, "#f4efe2"), 1060, 780, 1.0) if False else ""
    # icon corner with a lamp (the red glow and black icons)
    b += rect(430, 140, 130, 180, "#2a1a14", 4) + rect(440, 150, 110, 160, "#6a5a3a", 3) + path("M452 300 L452 190 Q495 140 538 190 L538 300 Z", "#2a2a24") + rect(444, 150, 8, 160, "#c79a4a") if False else ""
    b += rect(1020, 170, 100, 140, "#2a1a14", 4) if False else ""
    b += rect(436, 150, 120, 170, "#3a2418", 4) + path("M448 308 L448 190 Q496 140 544 190 L544 308 Z", "#1e1a18") + path("M448 190 Q496 140 544 190", "none", "#c79a4a", 6) + circ(496, 220, 20, "#a8844a")
    b += line(496, 90, 496, 130, "#c79a4a", 3) + glow(496, 150, 120, "#ff5a30", .45) + ell(496, 150, 14, 10, "#c0402a") + circ(496, 144, 4, "#ffd870")
    # the boy, facing the mirror (profile, right), from the side
    b += alexei_child(640, 790, 1.55, 1)
    b += rug(790, 800, 360, "#4a3a5a")
    # dressing table at left corner
    b += rect(60, 640, 120, 160, "#4a2e1c", 6) + rect(48, 628, 144, 18, "#6a4a2c", 4) + cup(110, 628, 1.0)
    return b

# ---------------------------------------------------------------- 6. the man in the frock coat appears in the yard
def stranger_yard():
    b = vgrad(0, 0, W, 560, "#8a929e", "#b8bcc4", "#d4d4d4")
    b += hill(520, "#8a8e80", 2, 16) + hill(570, "#6e7264", 5, 14)
    b += rect(0, 580, W, 320, "#5e5648")
    # snow patches and puddles
    r = R(8)
    for i in range(16):
        x, y = r.uniform(0, W), r.uniform(640, 880)
        b += ell(x, y, r.uniform(40, 120), r.uniform(8, 22), r.choice(["#e4e8ea", "#9aa6b0", "#7a8894"]), op(.8))
    for i in range(70):
        x, y = r.uniform(0, W), r.uniform(600, 880)
        b += path(f"M{x:.0f} {y:.0f} q3 -10 {r.uniform(-4,4):.0f} -{r.uniform(8,18):.0f}", "none", "#7a6a4a", 3)
    # bare trees and a fence
    for tx, tb, th in ((120, 640, 330), (330, 620, 260), (1500, 640, 340)):
        b += path(f"M{tx} {tb} L{tx} {tb-th*.5:.0f}", "none", "#2a2020", 16)
        rr = R(tx)
        for k in range(14):
            a = rr.uniform(-1.2, 1.2)
            b += path(f"M{tx} {tb-th*.5:.0f} l{math.sin(a)*th*.5:.0f} {-math.cos(a)*th*.5:.0f}", "none", "#2a2020", rr.choice([4, 6, 8]))
    b += rooks(31, 12, 100, 700, 120, 320)
    for x in range(900, 1500, 60):
        b += rect(x, 640, 8, 70, "#4a3a2c")
    b += rect(900, 660, 600, 8, "#4a3a2c") + rect(900, 690, 600, 8, "#4a3a2c")
    # the house with a porch (left-centre)
    b += rect(200, 400, 560, 250, "#c8bc9c") + path("M170 404 L270 310 L690 310 L790 404 Z", "#5a6a5a") + "".join(rect(240 + k * 110, 450, 56, 80, "#58606a", 3) + line(268 + k * 110, 450, 268 + k * 110, 530, "#c8bc9c", 4) for k in range(5) if k != 2)
    b += rect(430, 500, 120, 150, "#4a3024", 4) + path("M410 500 L490 444 L570 500 Z", "#5a6a5a") + rect(414, 640, 152, 20, "#6a5a48") + rect(400, 650, 180, 12, "#5a4a3c")
    # a lit window faintly
    b += rect(466, 462, 28, 30, "#ffc873", 2) if False else ""
    # father and mother on the porch watching
    b += father(500, 640, .72, 1, coat="#3c4a34", arm=[(14, 50), (50, 40)]) + mother(450, 640, .6, 1)
    # the stranger in a thin frock coat, standing in the mud
    b += man(890, 820, 1.05, -1, coat="#4a4a50", trousers="#34343a", hair="#3a2a20", style="short", moust="#3a2a20", beard=None, wide=.8, tall=1.05, arm=[(10, 60), (4, 112)], tilt=-3)
    # a thin knapsack
    b += rect(868, 640, 16, 90, "#6a4a30", 5) if False else ""
    b += rain(4, 120, .3, "#dde4ee")
    b += ell(900, 826, 150, 14, "#6a7a86", op(.6)) + ell(1000, 850, 90, 10, "#9aa6b0", op(.5))
    return b

# ---------------------------------------------------------------- 7. Baskakov reads aloud by the lamp
def baskakov_reads():
    b = wall("#6a5238", "#5a4228", "#3a2418", 640, 6)
    # stove in the corner (white tiles)
    b += rect(40, 220, 260, 420, "#d8d4c6", 6) + "".join(line(40, 220 + k * 70, 300, 220 + k * 70, "#b8b4a4", 3) for k in range(1, 6)) + "".join(line(40 + k * 65, 220, 40 + k * 65, 640, "#b8b4a4", 3) for k in range(1, 4))
    b += rect(30, 206, 280, 22, "#a8a496", 4) + rect(100, 520, 100, 70, "#2a1a14", 8) + glow(150, 560, 160, "#ff8a40", .5)
    # window, night
    b += window(1180, 150, 260, 340, sky=("#141a30", "#26304a"), rain=False, curtain="#4a2a34", garden=False)
    # picture on wall
    b += frame(660, 170, 190, 130)
    # table with lamp and samovar
    b += table(800, 560, 520, 190, "#8a2a2e")
    b += samovar(1000, 560, .9) + lamp(640, 560, 1.15) + cup(900, 566, 1.0)
    b += glow(800, 450, 520, "#ffc873", .3)
    # Baskakov reading, book held far off, squinting
    b += baskakov(880, 700, 1.15, -1, sit=True, seat="#4a2e1c", arm=[(30, 60), (116, 50)], arm2=[(10, 70), (90, 80)], tilt=2)
    b += rect(956, 372, 62, 76, "#efe6d2", 3) + rect(960, 376, 54, 68, "#f8f2e2", 2) + line(987, 376, 987, 444, "#b8a888", 2) if False else ""
    b += g(rect(-34, -42, 68, 84, "#7a3a2a", 4) + rect(-30, -38, 60, 76, "#f4eed8", 3) + line(0, -38, 0, 38, "#b8a888", 2), 770, 396, 1.0, 1, 'transform-origin="0 0"') if False else ""
    # the boy, listening, hands on knees
    b += alexei_child(650, 700, 1.5, 1, arm=[(10, 40), (30, 70)])
    b += rug(760, 790, 480, "#3a2a46")
    b += rooks(1, 0, 0, 1, 0, 1)
    return b

def baskakov_reads2():
    b = baskakov_reads_scene()
    return b

def baskakov_reads_scene():
    return baskakov_reads()

# ---------------------------------------------------------------- 8. the attic
def attic():
    b = rect(0, 0, W, H, "#1a1410")
    # roof slope boards on both sides
    b += path("M0 0 L1600 0 L1600 120 L800 280 L0 120 Z", "#24190f") if False else ""
    b += vgrad(0, 0, W, H, "#2a2018", "#1a120c", "#120c08")
    for k in range(-1, 18):
        b += line(k * 100, 0, 800 + (k * 100 - 800) * .5, 480, "#3a281a", 3, op(.7))
    # rafters (A frame)
    b += line(-40, 640, 800, 40, "#3a2818", 34) + line(1640, 640, 800, 40, "#3a2818", 34)
    b += line(-40, 640, 800, 40, "#00000040", 4) if False else ""
    b += rect(130, 440, 1340, 34, "#4a3220", 3)  # tie-beam (matitsa)
    b += line(800, 40, 800, 440, "#3a2818", 24)
    b += line(300, 540, 800, 120, "#33241a", 14) + line(1300, 540, 800, 120, "#33241a", 14)
    # floor: planks with dust and junk
    b += rect(0, 700, W, 200, "#251a12") + "".join(line(x, 700, x - 160, 900, "#150e0a", 3) for x in range(0, 1800, 150))
    b += rect(0, 690, W, 22, "#3a2a1c")
    # dormer window with light shaft
    b += path("M1160 150 L1340 150 L1340 330 L1160 330 Z", "#f4dca0") + path("M1160 150 L1340 150 L1340 330 L1160 330 Z", "none", "#2a1a10", 10) + line(1250, 150, 1250, 330, "#2a1a10", 7) + line(1160, 240, 1340, 240, "#2a1a10", 7)
    b += path("M1160 330 L1340 330 L1020 760 L660 760 Z", "#ffe8b0", None, 0, op(.16))
    b += path("M1160 150 L1160 330 L760 700 L560 640 Z", "#ffe8b0", None, 0, op(.08))
    b += glow(1250, 240, 260, "#ffe8b0", .35)
    r = R(6)
    for i in range(70):
        x, y = r.uniform(700, 1200), r.uniform(300, 700)
        b += circ(x, y, r.uniform(1.5, 3), "#fff4d0", op(f"{r.uniform(.3,.8):.2f}"))
    # cobwebs corner
    b += path("M0 0 L220 0 Q120 90 0 220 Z", "none", "#cfc8b8", 2, op(.35)) + path("M0 0 Q120 40 220 0 M0 0 Q60 120 0 220 M0 80 Q80 80 140 0", "none", "#cfc8b8", 2, op(.35))
    # junk: trunk, spinning wheel, chair, cradle
    b += rect(120, 610, 220, 100, "#5a3a24", 6) + rect(120, 640, 220, 10, "#c79a4a") + rect(210, 656, 40, 30, "#c79a4a", 3) + rect(130, 596, 200, 20, "#4a2e1c", 8)
    b += rect(360, 660, 150, 50, "#6a4a30", 4) + rect(380, 620, 110, 40, "#4a3020", 4)
    b += circ(1450, 620, 80, "none", f'stroke="#6a4a30" stroke-width="8"') + "".join(line(1450, 620, 1450 + 80 * math.cos(k * math.pi / 4), 620 + 80 * math.sin(k * math.pi / 4), "#6a4a30", 4) for k in range(8)) + line(1380, 700, 1450, 620, "#6a4a30", 8) + line(1520, 700, 1450, 620, "#6a4a30", 8)
    b += g(path("M-40 0 Q-50 -60 -20 -90 L50 -90 Q70 -50 60 0 Z", "#5a3a28") + rect(-46, -6, 110, 10, "#3a2418", 3), 640, 710, 1.2)
    # the sabre hanging in the shaft of light
    b += g(path("M0 0 Q80 -10 220 -60", "none", "#e8eef4", 8) + path("M0 0 Q80 -10 220 -60", "none", "#8a98a8", 3) + rect(-70, -12, 70, 14, "#6a3a22", 5) + rect(-14, -26, 10, 38, "#c79a4a", 3), 860, 520, 1.0) if False else ""
    b += line(150, 592, 330, 584, "#9aa8b4", 6) + line(150, 592, 330, 584, "#e8eef4", 2)
    b += rect(100, 584, 52, 14, "#6a3a22", 5) + glow(240, 588, 120, "#ffe8b0", .35)
    b += glow(700, 490, 90, "#ffe8b0", .45) if False else ""
    # Baskakov sitting on the beam with a cigarette; the boy at the window
    b += baskakov(430, 466, 1.0, 1, sit=True, seat=None, arm=[(24, 50), (50, 20)], tilt=-2) if False else ""
    b += baskakov(520, 540, 1.1, 1, sit=True, arm=[(20, 62), (60, 30)], arm2=[(8, 62), (34, 100)], tilt=-3)
    b += alexei_child(1110, 720, 1.5, 1, arm=[(18, 40), (60, 20)])
    b += glow(1110, 520, 220, "#ffe8b0", .22)
    return b

# ---------------------------------------------------------------- 9. books: castles, frigates, palms
def book_dreams():
    b = vgrad(0, 0, W, 900, "#e8d4ae", "#d4b88a", "#b89468")
    # warm room corner: window left, table in front
    b += rect(0, 640, W, 260, "#6a4a30") + "".join(line(x, 640, x - 120, 900, "#4a3020", 3) for x in range(0, 1800, 140))
    b += rect(0, 620, W, 24, "#8a6a44")
    # dream bubbles
    def bubble(cx, cy, rx, ry, sky, inner):
        i = artlib._id()
        return f'<defs><clipPath id="{i}"><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"/></clipPath></defs>' + ell(cx, cy, rx + 12, ry + 12, "#fff6dc", op(.6)) + f'<g clip-path="url(#{i})">{vgrad(cx-rx, cy-ry, 2*rx, 2*ry, *sky)}{inner}</g>' + ell(cx, cy, rx, ry, "none", f'stroke="#fff6dc" stroke-width="4"')
    # castle
    cx, cy = 300, 250
    castle = rect(cx - 150, cy + 40, 300, 150, "#8a8a98") + "".join(rect(cx - 150 + k * 40, cy + 14, 24, 30, "#8a8a98") for k in range(8)) \
        + rect(cx - 140, cy - 60, 70, 150, "#7a7a8a") + rect(cx + 70, cy - 60, 70, 150, "#7a7a8a") + path(f"M{cx-150} {cy-60} L{cx-105} {cy-130} L{cx-60} {cy-60} Z", "#a84a3a") + path(f"M{cx+60} {cy-60} L{cx+105} {cy-130} L{cx+150} {cy-60} Z", "#a84a3a") \
        + path(f"M{cx-30} {cy+190} L{cx-30} {cy+90} Q{cx} {cy+60} {cx+30} {cy+90} L{cx+30} {cy+190} Z", "#2a2030") + line(cx - 30, cy + 200, cx + 30, cy + 200, "#6a4a2a", 8) \
        + line(cx + 12, cy - 130, cx + 12, cy - 50, "#4a3a2a", 3) if False else ""
    castle = rect(cx - 150, cy + 40, 300, 150, "#8a8a98") + "".join(rect(cx - 150 + k * 40, cy + 14, 24, 30, "#8a8a98") for k in range(8)) \
        + rect(cx - 140, cy - 60, 70, 150, "#7a7a8a") + rect(cx + 70, cy - 60, 70, 150, "#7a7a8a") + path(f"M{cx-150} {cy-60} L{cx-105} {cy-130} L{cx-60} {cy-60} Z", "#a84a3a") + path(f"M{cx+60} {cy-60} L{cx+105} {cy-130} L{cx+150} {cy-60} Z", "#a84a3a") \
        + path(f"M{cx-30} {cy+190} L{cx-30} {cy+90} Q{cx} {cy+60} {cx+30} {cy+90} L{cx+30} {cy+190} Z", "#2a2030") + line(cx - 105, cy - 130, cx - 105, cy - 190, "#4a3a2a", 3) + path(f"M{cx-105} {cy-190} l40 12 l-40 12 Z", "#c0402a")
    b += bubble(cx, cy, 190, 160, ("#7aa8d8", "#c8dcec", "#e8d8a8"), castle + rect(cx - 190, cy + 150, 380, 60, "#5a7a4a"))
    # frigate on the sea
    sx, sy = 800, 230
    ship = rect(sx - 200, sy + 40, 400, 140, "#2a5a88") + "".join(path(f"M{sx-200+k*80} {sy+60} q40 -24 80 0", "none", "#d8ecf4", 3) for k in range(5)) \
        + path(f"M{sx-120} {sy+40} L{sx+120} {sy+40} L{sx+90} {sy+78} L{sx-90} {sy+78} Z", "#4a2a1a") + line(sx - 50, sy + 40, sx - 50, sy - 110, "#3a2a1a", 5) + line(sx + 40, sy + 40, sx + 40, sy - 130, "#3a2a1a", 5) \
        + path(f"M{sx-50} {sy-100} L{sx+30} {sy-100} L{sx+30} {sy+10} L{sx-50} {sy+10} Z", "#f4eed8") + path(f"M{sx+44} {sy-120} L{sx+110} {sy-110} L{sx+110} {sy-10} L{sx+44} {sy-10} Z", "#f4eed8") + path(f"M{sx-170} {sy+36} L{sx-120} {sy-20} L{sx-120} {sy+38} Z", "#e8dcc0")
    b += bubble(sx, sy, 230, 150, ("#a8d0e8", "#f0e0b0", "#6aa0c0"), ship)
    # palm, camel/giraffe
    px, py = 1290, 250
    pal = rect(px - 190, py + 90, 380, 80, "#e8c880") + line(px - 40, py + 150, px - 60, py - 70, "#6a4a2a", 14) + "".join(path(f"M{px-60} {py-70} q{d*60} -60 {d*130} {-8+abs(d)*50}", "none", "#4a8a3a", 12) for d in (-1, -.5, .5, 1, 1.5)) \
        + circ(px - 60, py - 56, 14, "#6a4a2a") + g(rect(-30, -90, 70, 60, "#c8903a", 14) + line(-18, -30, -18, 36, "#c8903a", 12) + line(26, -30, 26, 36, "#c8903a", 12) + path("M30 -80 Q64 -140 78 -170", "none", "#c8903a", 18) + ell(86, -176, 20, 12, "#c8903a") + circ(-6, -60, 7, "#8a5a20") + circ(18, -40, 7, "#8a5a20"), px + 80, py + 130, 1.0)
    b += bubble(px, py, 170, 170, ("#f4d890", "#fbe8b8", "#e8c880"), pal)
    # the boy lying on the floor on his belly with a huge book; table leg, map on the wall
    b += rug(800, 790, 560, "#6a3a3a")
    b += rect(560, 740, 350, 40, "#f4eed8", 6) + rect(560, 780, 350, 10, "#c8b898") + rect(560, 722, 160, 30, "#7a3a2a", 3) if False else ""
    b += g(alexei_child(0, 0, 1.0, 1, arm=[(30, 40), (60, 60)], sit=False), 700, 800, 1.0) if False else ""
    boy = alexei_child(0, 0, 1.0, 1, arm=[(40, 50), (90, 64)])
    b += f'<g transform="translate(700 810) rotate(-90) translate(0 0) scale(1.0)">{boy}</g>' if False else ""
    b += g(woman(0, 0, 1, 1, "#b84a42", "#7a5a3a", "short", sit=True, arm=[(30, 70), (88, 100)], arm2=[(20, 70), (80, 100)]), 600, 800, .86)
    b += g(rect(-120, -22, 240, 30, "#7a3a2a", 5) + rect(-110, -38, 105, 22, "#f4eed8", 3) + rect(5, -38, 105, 22, "#f8f2e2", 3) + line(0, -38, 0, -16, "#b8a888", 2), 930, 800, 1.0)
    b += glow(900, 560, 400, "#fff2c0", .25)
    return b

# ---------------------------------------------------------------- 10. Lukomorye
def lukomorye():
    b = vgrad(0, 0, W, 560, "#26385a", "#6a7aa0", "#f0b88a", "#fbe0b0")
    b += glow(500, 520, 380, "#ffe0a8", .6)
    # sea
    b += rect(0, 500, W, 220, "#28587e") + vgrad(0, 500, W, 220, "#4a7aa0", "#1f4668")
    r = R(14)
    for i in range(34):
        x, y = r.uniform(0, W), r.uniform(512, 700)
        L = r.uniform(40, 120)
        b += path(f"M{x:.0f} {y:.0f} q{L/4:.0f} -6 {L/2:.0f} 0 t{L/2:.0f} 0", "none", "#f0e8d0", 3, op(f"{r.uniform(.3,.8):.2f}"))
    b += rect(0, 500, W, 6, "#fff0c8", None) if False else ""
    # thirty knights rising from the waves
    for k in range(14):
        x = 120 + k * 46 + (k % 2) * 8
        y = 540 + (k % 3) * 16
        b += rect(x - 5, y - 28, 10, 24, "#b8c4d4", 2) + circ(x, y - 32, 6, "#c8d4e0") + path(f"M{x-7} {y-34} L{x} {y-46} L{x+7} {y-34} Z", "#e0c060") + line(x + 8, y - 32, x + 8, y - 4, "#6a5a3a", 2) + ell(x, y + 2, 14, 4, "#d8ecf4", op(.8))
    b += g(rect(-5, -30, 10, 26, "#c0c8d4", 2) + circ(0, -34, 7, SKIN) + path("M-8 -30 Q0 -16 8 -30 L8 -22 Q0 -4 -8 -22 Z", "#d8d8d0"), 880, 590, 1.0)
    # shore, sand
    b += path("M0 640 C300 610 700 650 1100 640 C1300 630 1500 650 1600 690 L1600 900 L0 900 Z", "#e0c890") + path("M0 640 C300 610 700 650 1100 640 C1300 630 1500 650 1600 690", "none", "#f6ecd0", 8)
    b += path("M0 730 C400 700 800 770 1200 740 C1400 730 1500 760 1600 780 L1600 900 L0 900 Z", "#6a8a46") + tufts(2, 760, 880, 40, "#4a6a30")
    # the great green oak
    ox = 1100
    b += path(f"M{ox-60} 790 C{ox-50} 640 {ox-30} 560 {ox-34} 420 L{ox+36} 420 C{ox+34} 560 {ox+60} 650 {ox+70} 790 Z", "#3a2a1c") + path(f"M{ox-110} 800 C{ox-80} 780 {ox-60} 770 {ox-60} 770 L{ox+70} 780 C{ox+100} 790 {ox+130} 800 {ox+160} 806 Z", "#3a2a1c")
    for br in ((-150, 420), (160, 440), (-60, 360), (80, 350)):
        b += path(f"M{ox} 470 Q{ox+br[0]*.5:.0f} {br[1]:.0f} {ox+br[0]} {br[1]-40}", "none", "#3a2a1c", 24)
    rr = R(21)
    for k in range(70):
        b += ell(ox + rr.uniform(-300, 300), 330 + rr.uniform(-140, 140) * (1 - abs(k % 5 - 2) * .1), rr.uniform(50, 100), rr.uniform(38, 70), rr.choice(["#2f5a2c", "#3f7034", "#4e8040", "#27481f"]))
    # golden chain coiled round the trunk
    for k in range(5):
        yy = 470 + k * 56
        b += path(f"M{ox-40} {yy} Q{ox} {yy+26} {ox+40} {yy+4}", "none", GOLD, 8) + path(f"M{ox-40} {yy} Q{ox} {yy+26} {ox+40} {yy+4}", "none", "#fff0b0", 2, op(.8))
    b += path(f"M{ox+40} 470 Q{ox+130} 520 {ox+150} 640 C{ox+152} 660 {ox+120} 680 {ox+110} 700", "none", GOLD, 8)
    # the learned cat walking on the chain
    b += g(path("M-30 0 Q-30 -26 0 -26 L30 -26 Q40 -26 40 -14 L40 0 Z", "#3a3a40") + circ(44, -34, 14, "#3a3a40") + path("M36 -44 L40 -58 L48 -46 Z M48 -46 L56 -56 L58 -40 Z", "#3a3a40") + path("M-30 -22 Q-60 -40 -52 -70", "none", "#3a3a40", 7) + circ(48, -36, 2.5, "#e8e040"), ox + 70, 508, 1.0) if False else ""
    b += g(path("M-30 0 Q-30 -26 0 -26 L30 -26 Q40 -26 40 -14 L40 0 Z", "#2a2a30") + circ(44, -34, 14, "#2a2a30") + path("M36 -44 L40 -58 L48 -46 Z M48 -46 L56 -56 L58 -40 Z", "#2a2a30") + path("M-30 -22 Q-60 -40 -52 -70", "none", "#2a2a30", 7) + circ(48, -36, 2.5, "#e8e040"), ox + 80, 506, 1.0)
    # the mermaid / hut on chicken legs, small: hut on the left of the oak
    b += g(rect(-40, -60, 80, 50, "#6a4a2a", 3) + path("M-52 -58 L0 -100 L52 -58 Z", "#8a6a3a") + rect(-8, -44, 16, 20, "#ffc873") + line(-22, -10, -22, 14, "#8a6a3a", 5) + line(22, -10, 22, 14, "#8a6a3a", 5), 700, 790, 1.0)
    b += rooks(41, 6, 300, 900, 120, 300, "#2a2840")
    return b

# ---------------------------------------------------------------- 11. the oak sails down the Dnieper by moonlight
def dnieper_moon():
    b = vgrad(0, 0, W, 560, "#0e1430", "#1e2c5a", "#4a5a88")
    b += glow(1000, 190, 380, "#dfe8ff", .5)
    b += circ(1000, 190, 70, "#f4f6ee") + circ(980, 176, 14, "#dcdfd6", op(.7)) + circ(1018, 210, 10, "#dcdfd6", op(.7))
    r = R(3)
    for i in range(60):
        b += circ(r.uniform(0, W), r.uniform(0, 330), r.uniform(1, 2.4), "#fff", op(f"{r.uniform(.4,.9):.2f}"))
    # far hilly bank with pines (right bank) and dark nearer bank (left)
    b += hill(470, "#222c4a", 3, 22) + path("M0 900 L0 540 C200 500 400 530 600 560 L600 900 Z", "#10162a")
    for k in range(18):
        x = 760 + k * 48 + (k % 3) * 9
        h_ = 80 + (k * 37) % 70
        b += path(f"M{x} 520 L{x-18} 520 L{x} {520-h_} L{x+18} 520 Z", "#141a30")
    # silvery river
    b += vgrad(0, 520, W, 380, "#3a4e7a", "#1c2848", "#0c1226")
    b += path("M1000 520 L1180 900 L840 900 Z", "#dfe8ff", None, 0, op(.28))
    for i in range(40):
        x, y = r.uniform(700, 1300), r.uniform(530, 890)
        b += line(x, y, x + r.uniform(30, 90) * (y - 500) / 300, y, "#e8f0ff", 3, op(f"{r.uniform(.2,.6):.2f}"))
    # mist over the water
    b += ell(500, 600, 500, 40, "#8a9ac0", op(.15)) + ell(1200, 560, 400, 30, "#8a9ac0", op(.12))
    # the floating oak with two lads in front
    ox, oy = 700, 770
    b += ell(ox, oy + 14, 300, 26, "#000", op(.3))
    b += path(f"M{ox-250} {oy} L{ox+250} {oy-10} L{ox+240} {oy+26} Q{ox} {oy+44} {ox-230} {oy+28} Z", "#2e2218") + path(f"M{ox-250} {oy} L{ox+250} {oy-10}", "none", "#4a3826", 5)
    for k in range(7):
        a = k * .9
        b += ell(ox + 40 + math.cos(a) * 90, oy - 150 + math.sin(a) * 60, 80, 54, "#1a3a28" if k % 2 == 0 else "#244a32")
    b += rect(ox + 22, oy - 130, 36, 130, "#2e2218") if False else ""
    b += path(f"M{ox-10} {oy-6} L{ox+10} {oy-110} L{ox+50} {oy-110} L{ox+70} {oy-8} Z", "#2e2218")
    # two lads at the front: black sheepskin caps, red coats, one sits with a rifle
    b += man(ox - 210, oy - 4, .58, 1, sit=True, coat="#8a2a2a", trousers="#2a2a38", hair="#2a1c18", style="short", arm=[(24, 54), (50, 40)])
    b += man(ox - 130, oy - 4, .58, 1, sit=True, coat="#5a2a4a", trousers="#2a2a38", hair="#2a1c18", style="short", arm=[(24, 54), (50, 40)])
    b += rooks(8, 5, 200, 500, 380, 480, "#1a2040")
    # reeds in the foreground
    for x in (60, 120, 190, 1450, 1520, 1570):
        b += path(f"M{x} 900 q{(x%40)-20} -170 {(x%60)-30} -{240 + x % 70}", "none", "#0a1020", 6) + ell(x + (x % 60) - 30, 900 - 240 - x % 70, 7, 28, "#2a1a20")
    return b

ITEMS = [
 dict(name="e02_tarantass_to_mass", fn=tarantass_road, part="1.IX", para=1, alt="A tarantass with a troika, a coachman in a yellow shirt, the father, the mother and the boy drive to Mass through tall wheat and road dust on a hot day.",
      focus=[[.5,.6],[.78,.78],[.45,.78]], fx=None, fig=None, art_part=False),
 dict(name="e02_village_church", fn=village_church, part="1.IX", para=3, alt="A stone bridge over a dark river under willows full of rooks, and on the far hill a white church with a crowd of villagers in bright clothes.",
      focus=[[.5,.5],[.77,.3],[.3,.8]], fx=None, fig={"caption": "The village church on the hill", "caption_ru": "Сельская церковь на горе"}, art_part=False),
 dict(name="e02_sinkhole_dusk", fn=sinkhole_dusk, part="1.IX", para=5, alt="At dusk men with lanterns stand on the edge of the dark, overgrown ravine called the Sinkhole, while the estate shows one lit window far away.",
      focus=[[.55,.65],[.7,.78],[.82,.65]], fx=None, fig=None, art_part=False),
 dict(name="e02_easter_christ_bearers", fn=easter_procession, part="1.X", para=4, alt="On Easter evening bareheaded young men carry a great cross, and girls carry icons in white towels, across spring fields; a mother and boy wait in the foreground.",
      focus=[[.5,.6],[.6,.45],[.2,.9]], fx=None, fig={"caption": "The Christ-bearers at Easter", "caption_ru": "Христоносцы на Пасху"}, art_part=False),
 dict(name="e02_the_mirror", fn=mirror_room, part="1.XI", para=2, alt="In his mother's bedroom a small boy stands before an oval walnut mirror and sees his own face; an icon with a red lamp glows in the corner.",
      focus=[[.5,.5],[.5,.45],[.31,.25]], fx="flicker", fig=None, art_part=False),
 dict(name="e02_stranger_in_the_yard", fn=stranger_yard, part="1.XII", para=1, alt="On a cold wet spring day a thin man in a worn frock coat stands in the muddy yard before the house, watched from the porch by the parents.",
      focus=[[.5,.6],[.56,.9],[.35,.4]], fx="rain", fig=None, art_part=False),
 dict(name="e02_baskakov_reads", fn=baskakov_reads, part="1.XII", para=3, alt="By lamplight Baskakov holds a book at arm's length, one eye narrowed, reading aloud to the boy; a samovar and a white stove stand nearby.",
      focus=[[.5,.6],[.38,.4],[.62,.78]], fx="flicker", fig=None, art_part=False),
 dict(name="e02_attic_search", fn=attic, part="1.XIII", para=2, alt="In the dim attic under the rafters Baskakov sits on a beam while the boy looks out of the dormer window; old trunks and a spinning wheel lie about and a sabre glints.",
      focus=[[.5,.55],[.72,.4],[.3,.65]], fx=None, fig={"caption": "The search for the sabre", "caption_ru": "Поиски сабли на чердаке"}, art_part=False),
 dict(name="e02_book_dreams", fn=book_dreams, part="1.XIV", para=1, alt="A boy lies reading a huge picture book, and above him bubbles show a knights' castle, a sailing frigate and a palm with a giraffe.",
      focus=[[.5,.5],[.18,.25],[.5,.85]], fx=None, fig=None, art_part=False),
 dict(name="e02_lukomorye", fn=lukomorye, part="1.XV", para=1, alt="A great green oak with a golden chain stands by the sea at sunset, a learned cat walks the chain, and thirty knights rise from the waves.",
      focus=[[.5,.5],[.69,.5],[.4,.6]], fx=None, fig={"caption": "By the curved shore: a green oak", "caption_ru": "У лукоморья дуб зелёный"}, art_part=False),
 dict(name="e02_dnieper_moon", fn=dnieper_moon, part="1.XV", para=9, alt="Under a full moon an oak floats down the broad Dnieper with two young Cossacks in black caps at its prow, between dark pine-covered banks.",
      focus=[[.5,.5],[.45,.85],[.62,.25]], fx=None, fig=None, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_02.json", "w"), ensure_ascii=False, indent=1)
    print(len(ITEMS), "pictures")

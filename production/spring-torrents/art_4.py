#!/usr/bin/env python3
"""Spring Torrents, chapters XXIII-XXVI (art_4): Lenore's plea, the garden, the letter, Emil, the walk to Hausen."""
from make_art_base import *


# ---------------------------------------------------------------- helpers
def b4_hp(x, y, s, flip, dx, dy, sh=-252, k=1.0):
    """Screen position of a hand: arm=[(..),(dx,dy)] of a figure drawn at x,y,s (k = the figure's own scale factor)."""
    return x + flip * dx * s * k, y + (sh + dy) * s * k


def b4_room(night=False, on=False, wx=1150, win=True, seed=21):
    return wallroom("#8a7a60", "#7a6a50", lit=on, night=night, win=win, seed=seed, rugcol="#4a3028", curtain="#4a3a3a", wx=wx)


def b4_bench(x, y, s=1.0, w=420):
    b = rect(x - w / 2 * s, y - 92 * s, w * s, 18 * s, "#7a5632", 4) + rect(x - w / 2 * s, y - 196 * s, w * s, 14 * s, "#7a5632", 4) + rect(x - w / 2 * s, y - 196 * s, 12 * s, 196 * s, "#5a3e24")
    b += rect(x + w / 2 * s - 12 * s, y - 196 * s, 12 * s, 196 * s, "#5a3e24") + rect(x - w / 2 * s + 24 * s, y - 74 * s, 12 * s, 74 * s, "#5a3e24") + rect(x + w / 2 * s - 36 * s, y - 74 * s, 12 * s, 74 * s, "#5a3e24")
    return b


def b4_hat(x, y, s, flip=1, sit=True, back=False, col="#d8b870"):
    """Gemma's straw hat (x,y,s as the woman is drawn, s already multiplied by .98)."""
    sh = -220 if sit else -252
    if back:
        b = ell(-28, sh - 6, 46, 12, col) + path(f"M-48 {sh-8} Q-28 {sh-40} -8 {sh-8} Z", col) + path(f"M-20 {sh} Q10 {sh+30} 12 {sh+4}", "none", "#c06070", 5)
    else:
        b = ell(4, sh - 62, 58, 13, col) + path(f"M-26 {sh-64} Q4 {sh-104} 34 {sh-64} Z", col) + rect(-26, sh - 72, 60, 8, "#c06070")
    return g(b, x, y, s, flip)


def b4_cherries(seed, n, x0, x1, y0, y1, r0=9):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        out += line(x, y - r0, x + 8, y - r0 - 16, "#4a6a30", 2) + circ(x, y, r0, r.choice(["#b01c2c", "#c42a38", "#8c1426"])) + circ(x - 3, y - 3, 2.5, "#f0a0a8")
    return out


def b4_basket(x, y, s=1.0, rot=0, full=True):
    b = path("M-70 -60 L70 -60 L52 0 L-52 0 Z", "#a87a3c") + "".join(line(-60 + i * 20, -58, -46 + i * 15, -2, "#7a5428", 3) for i in range(7)) + path("M-60 -60 C-60 -150 60 -150 60 -60", "none", "#7a5428", 7)
    if full:
        b += ell(0, -62, 68, 14, "#8c1426") + b4_cherries(3, 14, -56, 56, -78, -62, 10)
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{b}</g>'


def b4_sleeper(x, y, s=1.0, night=False):
    b = bed(x, y, s, quilt="#6a2c34", sheet="#e6dfcf")
    hx, hy = x - 118 * s, y - 176 * s
    b += ell(hx - 4 * s, hy + 18 * s, 30 * s, 22 * s, "#3a4a62") + ell(hx, hy, 27 * s, 28 * s, SKIN) + path(f"M{hx-30*s} {hy+4*s} C{hx-36*s} {hy-40*s} {hx+22*s} {hy-42*s} {hx+28*s} {hy-6*s} C{hx+8*s} {hx*0+hy-14*s} {hx-10*s} {hy-10*s} {hx-14*s} {hy+10*s} Z", "#7a5232")
    b += path(f"M{hx+4*s} {hy+2*s} q9 5 18 0", "none", INK, 2.5) + path(f"M{hx+8*s} {hy+16*s} q8 6 16 -2", "none", "#b06a5a", 2.5)
    return b


def b4_bubble(pts, cx, cy, rx, ry, col="#eeeaf8", o=.93):
    b = "".join(circ(a, c, r, col, op(o)) for a, c, r in pts)
    return b + ell(cx, cy, rx, ry, col, op(o))


def b4_butterfly(x, y, s=1.0):
    b = ell(-26, -18, 30, 20, "#e88a2c") + ell(26, -18, 30, 20, "#e88a2c") + ell(-20, 14, 20, 14, "#e8b030") + ell(20, 14, 20, 14, "#e8b030") + circ(-26, -18, 8, "#4a2a20") + circ(26, -18, 8, "#4a2a20") + rect(-3, -30, 6, 56, "#2a1c18", 3)
    b += line(0, -30, -10, -50, "#2a1c18", 2) + line(0, -30, 10, -50, "#2a1c18", 2)
    return g(b, x, y, s)


def b4_flower(x, y, s=1.0):
    b = line(0, 0, 0, 140, "#4a7a38", 8) + path("M0 100 q-50 -16 -60 -50 q40 6 60 50", "#5a8a40")
    b += "".join(ell(54 * math.cos(a), 54 * math.sin(a), 30, 16, "#f0d0e0", f'transform="rotate({math.degrees(a):.0f} {54*math.cos(a):.0f} {54*math.sin(a):.0f})"') for a in [i * math.pi / 3.5 for i in range(7)]) + circ(0, 0, 22, "#e8b838")
    return g(b, x, y, s)


def b4_street(seed=5, time="dusk"):
    b = sky(time) + hill(430, "#8a8a7a", seed, 14)
    b += house(250, 700, 1.7, "#d9c7a0", "#7a4a3a") + house(760, 690, 1.3, "#cdd2c0", "#5a5a6a") + house(1330, 710, 1.9, "#dccbb0", "#8a4a3a")
    b += rect(0, 700, W, 200, "#8a8478") + "".join(rect(40 + (i * 97) % 1560, 720 + (i * 53) % 170, 52, 14, "#7a746a", 4) for i in range(26)) + rect(0, 694, W, 14, "#aaa396")
    return b


def b4_streetlamp(x, y, s=1.0, glow_r=300):
    return glow(x, y - 330 * s, glow_r, "#ffd88a", .55) + g(rect(-6, -300, 12, 300, "#2a2a2e") + rect(-24, -350, 48, 52, "#ffe6a0", 4) + path("M-30 -350 L0 -380 L30 -350 Z", "#2a2a2e") + rect(-14, -8, 28, 8, "#2a2a2e"), x, y, s)


def b4_wallhouse():
    return rect(0, 0, 410, 700, "#d9cdb0") + rect(0, 0, 410, 40, "#6a4a3a") + rect(100, 220, 190, 480, "#5a3a28") + rect(116, 236, 158, 464, "#c89a50") + glow(195, 460, 230, "#ffc873", .45) + rect(104, 214, 182, 12, "#8a6a40")


# ---------------------------------------------------------------- XXIII
def b4_dream():
    b = wall("#8a7a60", "#7a6a50", "#3a251c", 640) + window(70, 140, 260, 320, ("#aebcc8", "#dce0dc"), rain=False, seed=3, curtain="#6a3040", garden=True) + rug(600, 840, 560, "#4a3028")
    b += b4_sleeper(560, 840, 1.7)
    b += b4_bubble([(470, 440, 14), (540, 390, 22), (630, 330, 32), (740, 270, 44)], 1180, 300, 380, 230, "#ece8f6")
    # the dream: a fir tree, the parrot-Pantaleone, Klüber with a pistol
    b += g(rect(-9, -60, 18, 60, "#4a3020") + path("M0 -330 L-90 -170 L-40 -170 L-120 -80 L-30 -80 L-130 -20 L130 -20 L30 -80 L120 -80 L40 -170 L90 -170 Z", "#2f5a3c"), 1380, 480, .95)
    px, py = 1300, 276
    b += ell(px, py, 20, 30, "#3a8a4a") + ell(px - 6, py + 16, 14, 22, "#7a3e2c") + path(f"M{px-6} {py+40} l-12 40 l22 -6 Z", "#c8362a") + circ(px + 12, py - 34, 19, "#e8e8e0") + circ(px + 2, py - 44, 11, "#f4f4ee") + circ(px - 8, py - 36, 9, "#f4f4ee")
    b += path(f"M{px+26} {py-36} q18 4 12 20 q-10 -4 -14 -8 Z", "#e8b030") + circ(px + 16, py - 38, 3.2, INK) + path(f"M{px-10} {py-8} q10 10 22 0 L{px+12} {py+8} Z", "#fff") + line(px - 30, py + 34, px + 40, py + 34, "#6a4a2a", 5)
    b += kluber(940, 520, .95, 1, arm=[(50, 30), (120, 12)])
    kx, ky = b4_hp(940, 520, .95, 1, 120, 12, -288, 1.04)
    b += g(path("M0 -6 L40 -8 L40 4 L12 6 L8 24 L-4 24 Z", "#222"), kx - 2, ky)
    b += "".join(path(f"M{1190+i*30} {450-i*6} q10 -20 20 0", "none", "#c8b8e0", 3) for i in range(3))
    return b


def b4_lenore_weeps():
    b = b4_room(False, False) + rect(0, 0, W, H, "#ffd8a0", e=op(.05))
    b += lenore(600, 850, 1.65, 1, sit=True, seat="#4a2e1c", tilt=6, arm=[(26, 50), (20, -38)], arm2=[(30, 50), (84, 62)])
    b += sanin(1010, 850, 1.65, -1, sit=True, seat="#4a2e1c", arm=[(30, 70), (112, 72)], tilt=-4)
    return b + g(path("M-14 0 q14 -24 28 0 q-14 8 -28 0 Z", "#f4f0e6"), *b4_hp(600, 850, 1.65, 1, 20, -38, -220), 1.2)


def b4_lenore_pleads():
    b = b4_room(False, False, wx=1180) + chair(380, 820, 1.7)
    b += lenore(660, 860, 1.75, 1, tilt=8, arm=[(46, 40), (104, 64)], arm2=[(40, 30), (98, 44)])
    b += sanin(1010, 860, 1.75, -1, arm=[(40, 46), (96, 72)], arm2=[(30, 30), (82, 48)])
    b += g(path("M-14 0 q14 -24 28 0 q-14 8 -28 0 Z", "#f4f0e6"), 520, 850, 1.1)
    b += "".join(circ(594 + i * 2, 312 + i * 26, 4, "#9ac4e8") for i in range(2))
    return b


def b4_sanin_alone():
    b = b4_room(False, False) + glow(1000, 360, 270, "#ffe2b0", .6) + circ(1000, 360, 200, "#f4e6d0", op(.4))
    b += g(gemma(0, 0, 1.12, 1, arm=[(14, 60), (40, 96)]), 1000, 545, 1, 1, op(.85))
    b += sanin(560, 860, 1.8, 1, tilt=-10, arm=[(50, 0), (44, -86)], arm2=[(-46, 4), (-38, -80)])
    b += "".join(path(f"M{760+i*26} {400+i*20} l14 -4", "none", "#f0c870", 4) for i in range(4))
    return b


# ---------------------------------------------------------------- XXIV
def b4_door():
    b = sky("day") + hill(420, "#8a9a7a", 4, 14) + house(1180, 720, 2.4, "#e0d0a8", "#7a4a3a") + rect(0, 720, W, 180, "#bdb398") + rect(0, 714, W, 12, "#d8d0b8")
    b += glow(300, 400, 600, "#ffd890", .3) + tree(110, 740, 520, seed=8) + rect(1060, 560, 300, 36, "#f4eedc", e=op(.0))
    b += sanin(700, 870, 1.7, 1, arm=[(46, 56), (118, 74)]) + lenore(1040, 870, 1.7, -1, tilt=-4, arm=[(30, 50), (76, 70)], arm2=[(20, 30), (46, 0)])
    return b


def b4_garden_arrive():
    b = garden_alley("dusk", 6) + glow(250, 480, 650, "#ffb860", .5) + b4_bench(1110, 850, 1.6, 400)
    b += gemma(1170, 850, 1.6, -1, sit=True, tilt=14, arm=[(30, 76), (66, 100)], arm2=[(24, 60), (54, 82)]) + b4_hat(1170, 850, 1.6 * .98, -1, True)
    b += b4_basket(1330, 700, .9) + b4_cherries(8, 5, 1000, 1080, 640, 668) + plate(1090, 690, "#b01c2c", 1.0)
    b += sanin(520, 860, 1.6, 1, tilt=3)
    return b


def b4_garden_talk():
    b = garden_alley("dusk", 6) + glow(250, 470, 650, "#ffb860", .5) + b4_bench(1020, 860, 1.5, 620)
    b += gemma(830, 860, 1.5, 1, sit=True, arm=[(30, 56), (84, 36)], arm2=[(10, 70), (44, 100)]) + b4_hat(830, 860, 1.5 * .98, 1, True, back=True)
    b += sanin(1210, 860, 1.5, -1, sit=True, arm=[(20, 70), (50, 100)], arm2=[(10, 80), (26, 110)])
    b += b4_basket(1020, 770, .85) + path("M960 540 q12 -14 24 0", "none", "#fff0c8", 4, op(.0))
    return b


def b4_garden_hands():
    b = garden_alley("dusk", 7) + glow(250, 470, 650, "#ffb860", .5) + b4_bench(1020, 870, 1.7, 640)
    b += gemma(860, 870, 1.7, 1, sit=True, tilt=16, arm=[(20, 70), (66, 100)], arm2=[(10, 78), (40, 108)]) + b4_hat(860, 870, 1.7 * .98, 1, True, back=True)
    b += sanin(1190, 870, 1.7, -1, sit=True, tilt=-6, arm=[(60, 70), (146, 102)], arm2=[(10, 80), (30, 110)])
    b += b4_basket(1010, 860, .8, 72, False) + b4_cherries(11, 11, 900, 1120, 836, 884, 9)
    return b


def b4_garden_flee():
    b = garden_alley("dusk", 6) + glow(1300, 470, 600, "#ffb860", .4) + b4_wallhouse() + b4_bench(1180, 850, 1.5, 400)
    b += lenore(235, 720, 1.25, 1, arm=[(30, 40), (70, 10)], arm2=[(10, 30), (24, -4)])
    b += gemma(1230, 850, 1.5, -1, sit=True, arm=[(20, 70), (60, 100)], arm2=[(14, 60), (40, 80)]) + b4_hat(1230, 850, 1.5 * .98, -1, True, back=True) + b4_basket(1330, 700, .8)
    b += sanin(760, 870, 1.65, -1, arm=[(40, 0), (30, -80)])
    hx, hy = b4_hp(760, 870, 1.65, -1, 30, -80, -272.5)
    b += g(ell(0, 0, 36, 8, "#1e1e24") + rect(-22, -34, 44, 34, "#1e1e24"), hx, hy - 4) + "".join(line(890 + i * 20, 640 + i * 36, 950 + i * 20, 640 + i * 36, "#e8d8b0", 4, op(.5)) for i in range(4))
    return b


def b4_embrace():
    b = garden_alley("dusk", 9) + glow(260, 460, 650, "#ffb860", .55) + b4_bench(1330, 850, 1.5, 360) + b4_basket(1330, 720, .9)
    b += lenore(650, 870, 1.8, 1, tilt=-4, arm=[(60, 50), (108, 20)], arm2=[(40, 70), (80, 60)])
    b += gemma(990, 870, 1.8, -1, tilt=6, arm=[(44, 40), (96, 12)], arm2=[(18, 80), (50, 60)])
    b += "".join(circ(990 - 22 * 1.76, 870 - (282 - i * -20) * 1.76 + i * 8, 4.5, "#9ac4e8") for i in range(2)) + b4_cherries(14, 6, 1000, 1200, 620, 700, 9)
    return b


# ---------------------------------------------------------------- XXV
def b4_letter():
    b = b4_room(True, True, wx=1250) + g(table(0, 670, 460, 160, "#6a4a30"), 800, 0) + lamp(960, 664, .85, "#d89a40") + paper_sheet(690, 658, 90, 60, -6)
    b += sanin(480, 850, 1.55, 1, sit=True, seat="#4a2e1c", tilt=8, arm=[(70, 60), (160, 112)], arm2=[(40, 80), (90, 120)])
    b += g(line(0, 0, 40, -30, "#e8e0d0", 3) + path("M0 0 l-6 8 l8 -4 Z", INK), 650, 664)
    b += "".join(circ(1180 + (i * 61) % 240, 140 + (i * 83) % 300, 2.2, "#f4efe0", op(.8)) for i in range(18))
    return b


def b4_note_emil():
    b = b4_street(5, "dusk") + b4_streetlamp(1450, 760, 1.2) + glow(800, 400, 700, "#ffb070", .22)
    b += sanin(640, 880, 1.8, 1, arm=[(50, 50), (110, 62)], arm2=[(-8, 62), (4, 112)])
    b += emilio(980, 880, 1.8, -1, arm=[(34, 54), (86, 62)], arm2=[(38, 8), (32, -28)])
    b += paper_sheet(*b4_hp(640, 880, 1.8, 1, 112, 62, -272.5), 44, 30, 10)
    return b


def b4_sofa_dream():
    b = b4_room(True, False, wx=1150) + glow(1300, 300, 500, "#9ab0e8", .25) + sofa(640, 800, 600, "#4a3a2a") + candle(1010, 666, 1.0)
    # Sanin lying on the sofa, hands behind his head
    b += path("M470 668 C530 640 700 640 760 670 L780 730 L450 730 Z", "#3a4a62") + limb("M740 690 L900 704", "#2a2a34", 40) + ell(930, 706, 24, 12, INK)
    b += ell(448, 650, 30, 33, SKIN) + path("M420 660 C410 610 470 608 478 640 C458 636 440 640 436 660 Z", "#7a5232") + path("M456 650 q7 4 14 0", "none", INK, 2.5) + limb("M470 690 L430 640 L458 612", "#3a4a62", 24) + circ(462, 612, 10, SKIN)
    b += b4_bubble([(560, 560, 12), (620, 500, 20), (700, 430, 30)], 860, 300, 270, 160, "#f0e8f0", .9)
    b += g(gemma(0, 0, .9, 1, arm=[(12, 60), (30, 96)]), 860, 420, 1, 1, op(.9)) + glow(860, 300, 260, "#ffe2b0", .35)
    return b


def b4_read_note():
    b = b4_room(True, False, wx=1000) + glow(1180, 330, 520, "#ffd88a", .35)
    b += glow(1140, 270, 150, "#ffe6a0", .85) + rect(1134, 300, 12, 160, "#2a2a2e") + rect(1118, 240, 44, 52, "#ffe6a0", 4) + path("M1112 240 L1140 214 L1168 240 Z", "#2a2a2e")
    b += sanin(780, 880, 1.8, 1, tilt=8, arm=[(30, 70), (62, 14)], arm2=[(20, 70), (48, 20)])
    b += paper_sheet(*b4_hp(780, 880, 1.8, 1, 74, 6, -272.5), 66, 90, -4)
    b += emilio(300, 880, 1.7, 1, arm=[(10, 70), (30, 108)])
    return b


def b4_stars():
    b = b4_room(True, False, wx=1000, win=False) + rect(0, 0, W, H, "#10143a", e=op(.2))
    b += window(980, 70, 500, 520, ("#0b0f2e", "#2a2c58"), rain=False, seed=3, curtain="#3a2a4a", garden=False)
    r = R(7)
    b += "".join(circ(r.uniform(996, 1464), r.uniform(84, 470), r.uniform(1.6, 3.6), "#f8f2dc", op(f"{r.uniform(.6, 1):.2f}")) for _ in range(60)) + circ(1370, 190, 44, "#f4ecd0") + glow(1370, 190, 180, "#f0e6c8", .35)
    b += rect(980, 590, 500, 10, "#3a261c") + glow(1200, 360, 420, "#9ab0e8", .18)
    b += sanin(720, 870, 1.9, 1, tilt=-6, arm=[(8, 74), (34, 28)], arm2=[(-8, 62), (4, 112)])
    return b


# ---------------------------------------------------------------- XXVI
def b4_morning():
    b = b4_room(False, False, wx=1180) + g(table(0, 650, 420, 150, "#e9e2d0"), 800, 0)
    b += g(cup(0, 0, 1.3), 740, 656) + g(cup(0, 0, 1.3), 880, 656) + g(plate(0, 0, "#c89048", .9), 810, 664) + g(rect(-18, -50, 36, 50, "#b8b0a0", 6) + rect(-8, -66, 16, 18, "#b8b0a0"), 800, 640)
    b += sanin(1180, 860, 1.65, -1, sit=True, seat="#4a2e1c", arm=[(40, 70), (96, 82)])
    b += emilio(450, 880, 1.85, 1, arm=[(30, 70), (70, 110)], arm2=[(-8, 62), (4, 112)])
    hx, hy = b4_hp(450, 880, 1.85, 1, 70, 110, -262, .8)
    b += line(hx, hy, 640, 840, "#8a2a2a", 3) + poodle(700, 880, 1.2)
    return b


def b4_hausen():
    b = sky("day") + clouds(5, 4, 80, 260) + hill(430, "#9ab08a", 3, 20) + grass(520, ("#7aa850", "#4a7a38"), 5, 60)
    b += "".join(house(x, y, s, "#e6d8b8", "#a8503c") for x, y, s in ((300, 500, .55), (440, 510, .45), (240, 520, .4)))
    b += pathway(660, 960, 520, "#d4c08e") + tree(160, 700, 460, seed=2, leaf=("#6a9a48", "#7aaa50", "#58883c")) + tree(1450, 680, 440, seed=3, leaf=("#6a9a48", "#7aaa50", "#58883c"))
    r = R(12)
    b += "".join(circ(r.uniform(0, W), r.uniform(560, 890), 4, r.choice(["#f8f4e0", "#f0d848", "#f0a8c0"])) for _ in range(50))
    b += sanin(640, 870, 1.5, 1, arm=[(30, 60), (70, 40)]) + emilio(900, 870, 1.5, -1, arm=[(40, 40), (86, 6)]) + poodle(1180, 890, 1.0, -1)
    return b


def b4_sleep_butterfly():
    b = wall("#4a4a60", "#3e3e54", "#20182a", 640) + window(80, 130, 280, 340, ("#0b0f2e", "#2a2c58"), rain=False, seed=3, curtain="#3a2a4a", garden=False)
    r = R(9)
    b += "".join(circ(r.uniform(96, 344), r.uniform(144, 360), 2.2, "#f8f2dc") for _ in range(16)) + circ(280, 220, 24, "#f4ecd0") + glow(220, 300, 400, "#9ab0e8", .2) + rug(700, 850, 600, "#3a2838")
    b += b4_sleeper(640, 850, 1.8)
    b += b4_bubble([(500, 470, 14), (570, 400, 22), (660, 330, 32)], 1100, 300, 320, 220, "#fff2c8", .95) + glow(1100, 300, 300, "#ffe08a", .5)
    b += b4_flower(1100, 330, 1.5) + b4_butterfly(1150, 250, 1.3)
    return b


SCENES = [
    ("XXIII", 1, "b4_01_dream", b4_dream),
    ("XXIII", 3, "b4_02_lenore_weeps", b4_lenore_weeps),
    ("XXIII", 26, "b4_03_lenore_pleads", b4_lenore_pleads),
    ("XXIII", 40, "b4_04_sanin_alone", b4_sanin_alone),
    ("XXIV", 1, "b4_05_at_the_door", b4_door),
    ("XXIV", 4, "b4_06_garden_cherries", b4_garden_arrive),
    ("XXIV", 12, "b4_07_gratitude", b4_garden_talk),
    ("XXIV", 39, "b4_08_hands", b4_garden_hands),
    ("XXIV", 60, "b4_09_flight", b4_garden_flee),
    ("XXIV", 63, "b4_10_mother_daughter", b4_embrace),
    ("XXV", 1, "b4_11_the_letter", b4_letter),
    ("XXV", 7, "b4_12_note_to_emil", b4_note_emil),
    ("XXV", 13, "b4_13_sofa_dream", b4_sofa_dream),
    ("XXV", 18, "b4_14_reply_at_window", b4_read_note),
    ("XXV", 36, "b4_15_night_of_stars", b4_stars),
    ("XXVI", 1, "b4_16_emil_and_tartaglia", b4_morning),
    ("XXVI", 2, "b4_17_walk_to_hausen", b4_hausen),
    ("XXVI", 7, "b4_18_happy_sleep", b4_sleep_butterfly),
]

ALT = {
    "b4_01_dream": "Sanin sleeps in a hotel bed; in his dream Klüber aims a pistol beneath a fir tree where a parrot with Pantaleone's white hair sits.",
    "b4_02_lenore_weeps": "Frau Lenore sits weeping into her handkerchief in Sanin's hotel room while he leans toward her and touches her hand.",
    "b4_03_lenore_pleads": "Frau Lenore, tearful, clutches Sanin's hands and almost falls to her knees, begging him to persuade Gemma, while he holds her up.",
    "b4_04_sanin_alone": "Alone in his room Sanin throws up his hands, dizzy with events, while Gemma's glowing image hovers in his thoughts.",
    "b4_05_at_the_door": "Outside the Rosselli house Frau Lenore anxiously holds Sanin's hand and whispers that Gemma is waiting in the garden.",
    "b4_06_garden_cherries": "Gemma sits on a garden bench in the low evening sun sorting ripe cherries into a plate as Sanin slowly approaches.",
    "b4_07_gratitude": "Sanin and Gemma sit side by side on the garden bench, her hat thrown back, as she thanks him for the duel.",
    "b4_08_hands": "The cherry basket has tipped over and fruit lies on the path; Sanin lays his hand on Gemma's trembling hand.",
    "b4_09_flight": "Sanin hurries away with his hat raised past Frau Lenore in the doorway, leaving Gemma alone on the bench.",
    "b4_10_mother_daughter": "In the evening garden Gemma embraces her mother, tears of happiness on her cheeks, and they gather cherries together.",
    "b4_11_the_letter": "By lamplight in his room Sanin writes his declaration of love to Gemma in one quick burst, pen on paper.",
    "b4_12_note_to_emil": "On a Frankfurt street at dusk Sanin hands a folded note to young Emil, who nods with a secretive finger to his lips.",
    "b4_13_sofa_dream": "In the dark room Sanin lies on the sofa with his hands behind his head, dreaming of Gemma, an unlit candle beside him.",
    "b4_14_reply_at_window": "Sanin reads Gemma's reply by the light of a street lamp at his window while Emil waits shyly behind him.",
    "b4_15_night_of_stars": "Late at night Sanin stands at his open window under a starry sky, a hand on his heart, thinking of Gemma.",
    "b4_16_emil_and_tartaglia": "Early in the morning Emil arrives at Sanin's room with the white poodle Tartaglia on a leash, ready for the day's outing.",
    "b4_17_walk_to_hausen": "On a sunny country road Sanin and Emil walk toward the village of Hausen, the poodle running along beside them.",
    "b4_18_happy_sleep": "Sanin sleeps happily at night; in his dream a butterfly rests on a flower in summer sunshine, like his light heart.",
}
FX = {"b4_11_the_letter": "flicker", "b4_14_reply_at_window": "flicker"}

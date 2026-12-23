#!/usr/bin/env python3
"""Episode 07 (3.I - 3.VIII) of The Life of Arseniev: the funeral at Vasilyevskoye, Anhen's parting, the summer at Baturino, Nadson and the girl of the piebald horses, Pushkin."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

def pth(d, f, e=""): return f'<path d="{d}" fill="{f}" {e}/>'

def stars(seed, n, ymax=520, w=W):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, ymax), r.choice([1.2, 1.6, 2.2]), "#f4f0e0", op(f"{r.uniform(.4, 1):.2f}")) for _ in range(n))

def anhen(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#d6c68c")
    return woman(x, y, s * .93, flip, hair="#8a5a3a", style="long", wide=.9, **k)

def girl15(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#a6a8a4")
    return woman(x, y, s * .8, flip, hair="#6a4a34", style="long", wide=.8, **k)

def church(x, y, s=1.0, wall_="#ece6d6", dome="#3f6a4a"):
    b = rect(-90, -150, 180, 150, wall_) + rect(-40, -230, 80, 90, wall_) + path("M-52 -226 Q0 -300 52 -226 Z", dome) + rect(-3, -330, 6, 40, "#caa84a") + rect(-14, -318, 28, 5, "#caa84a")
    b += rect(-30, -40, 60, 40, "#5a4030") + rect(-10, -200, 20, 40, "#4a4450") + rect(-72, -110, 24, 40, "#4a4450") + rect(48, -110, 24, 40, "#4a4450")
    b += rect(100, -120, 56, 120, wall_) + path("M96 -120 L128 -170 L160 -120 Z", dome)
    return g(b, x, y, s)

def bricks(x, y, w, rows):
    return "".join(rect(x + (j % 2) * 8, y - (j + 1) * 22, w, 21, "#a8472e" if j % 2 else "#b4553a", 2, 'stroke="#6a2a1c" stroke-width="2"') for j in range(rows))

def cartw(x, y, s=1.0, flip=1, load=True):
    b = ""
    for wx in (-70, 70):
        b += circ(wx, -46, 46, "none", 'stroke="#2a1a10" stroke-width="9"') + "".join(line(wx, -46, wx + 44 * math.cos(a * math.pi / 4), -46 + 44 * math.sin(a * math.pi / 4), "#2a1a10", 3) for a in range(8))
    b += rect(-110, -112, 220, 40, "#6a4a2c", 4)
    if load: b += bricks(-96, -112, 190, 4)
    b += line(110, -90, 190, -70, "#3a2a1c", 8)
    return g(b, x, y, s, flip)

def piebald(x, y, s=1.0, flip=1):
    return horse(x, y, s, flip, col="#5a3a28") + g(ell(-40, -168, 42, 26, "#f2eee4") + ell(60, -176, 30, 20, "#f2eee4") + ell(10, -130, 26, 14, "#f2eee4"), x, y, s, flip)

def shelf_books(x, y, w, h, seed=2):
    r = R(seed)
    b = rect(x, y, w, h, "#3a281c")
    rows = 4
    for k in range(rows):
        yy = y + (k + 1) * h / rows
        cx = x + 10
        while cx < x + w - 30:
            bw, bh = r.uniform(14, 26), r.uniform(h / rows * .55, h / rows * .85)
            b += rect(cx, yy - 10 - bh, bw, bh, r.choice(["#8a3a2c", "#4a5a7a", "#a89860", "#3a5a4a", "#6a4a38", "#b8a888"]), 2)
            cx += bw + 2
        b += rect(x, yy - 10, w, 10, "#6a4a2c")
    return b

def bedc(x, y, s=1.0, flip=1, quilt="#6a6a7a", sheet="#cfc9bc"):
    b = rect(-160, -110, 320, 24, "#2a2a30") + rect(-170, -170, 10, 170, "#2a2a30") + rect(160, -150, 10, 150, "#2a2a30") + rect(-150, -130, 300, 40, sheet, 10)
    b += path("M-40 -138 C0 -158 120 -158 150 -134 L150 -92 L-40 -92 Z", quilt) + ell(-110, -142, 42, 16, "#efe9dc")
    return g(b, x, y, s, flip)

# ---------------------------------------------------------------- 3.I
def night_house():
    b = vgrad(0, 0, W, 640, "#0a0e2c", "#1a2450", "#46507a") + stars(4, 160, 440)
    b += glow(150, 600, 520, "#8a9ac8", .25)
    b += hill(570, "#10142a", 3, 22) + vgrad(0, 610, W, 290, "#141828", "#07080f")
    b += tree(200, 640, 440, "#07070e", ("#0c1620", "#0e1c26", "#0a121a"), 2) + tree(1440, 650, 470, "#07070e", ("#0c1620", "#0e1c26", "#0a121a"), 6) + tree(1550, 640, 360, "#07070e", ("#0c1620", "#0e1c26", "#0a121a"), 9)
    b += house(780, 660, 1.75, "#252a48", "#12162a")
    b += glow(1010, 560, 130, "#ffd080", .35) + rect(930, 520, 50, 74, "#e8b860", 3) + line(955, 520, 955, 594, "#2a1a14", 4)
    b += pth("M1060 668 L1130 668 L1146 560 L1125 470 L1070 470 L1048 560 Z", "#3a2a20", 'stroke="#7a5a38" stroke-width="5"') + line(1097, 500, 1097, 640, "#7a5a38", 4) + line(1074, 540, 1120, 540, "#7a5a38", 4)
    b += tufts(8, 650, 880, 90, "#0d1018") + ell(1260, 840, 90, 12, "#05060a", op(.5))
    b += alexei_youth(1260, 830, .8) + ell(1250, 836, 40, 8, "#0a0a12", op(.6))
    return b

# ---------------------------------------------------------------- 3.II
def procession():
    b = vgrad(0, 0, W, 520, "#8fc0e6", "#f0f4ee") + hill(470, "#86a468", 5, 16) + church(1340, 500, 1.15) + vgrad(0, 500, W, 400, "#74a050", "#4a7040")
    b += tufts(11, 520, 880, 80, "#3d6234") + path("M0 840 C300 760 700 720 1600 700 L1600 780 C800 790 400 840 0 900 Z", "#b6a47c")
    b += house(160, 560, .85, "#e4dac0", "#3f6a4a") + tree(560, 540, 330, seed=4) + tree(1000, 520, 280, seed=7)
    for i, x in enumerate((570, 700, 860, 990)):
        b += peasant(x, 735, .85, coat="#cfc9b4" if i % 2 else "#b8c0cc", arm=[(20, 30), (36, -16)], arm2=[(20, 30), (36, -16)], flip=1)
    b += path("M495 498 L1048 498 L1048 454 L1016 436 L528 436 L495 454 Z", "#6a3a2c") + rect(520, 440, 500, 10, "#c8a050") + rect(505, 462, 530, 8, "#8a5a40", 2)
    b += "".join(rect(x - 10, 494, 22, 150 + (i % 2) * 8, "#f6f2e8", 3) for i, x in enumerate((540, 665, 825, 960, 1030)))
    b += priest(1180, 745, .88) + gentleman(1290, 740, .8, coat="#1e1e26")
    b += father(380, 770, .92, coat="#26262e") + lady(280, 770, .9, dress="#1e1e24") + alexei_youth(450, 780, .95, coat="#2c2c34") + georgy(170, 780, .85, coat="#26262c")
    return b

def church_inside():
    b = rect(0, 0, W, H, "#1a120e") + ell(800, 20, 700, 190, "#4c566c") + "".join(ell(300 + i * 190, 60 + (i % 3) * 22, 150, 44, c, op(.8)) for i, c in enumerate(("#6a7488", "#5a6478", "#7a8498", "#586278", "#6a7488", "#5c667c", "#7a8498", "#586278")))
    b += pth("M640 40 L960 40 L800 200 Z", "#2a3a8a", 'stroke="#c8a850" stroke-width="5"') + circ(800, 100, 26, "#e8d8a8") + ell(800, 100, 12, 8, "#2a3a8a")
    b += rect(240, 220, 1120, 400, "#4a3014") + rect(250, 230, 1100, 380, "#6a4a1c")
    for r_ in range(3):
        for c in range(8):
            if r_ == 2 and 3 <= c <= 4: continue
            xx, yy = 270 + c * 135, 245 + r_ * 125
            b += rect(xx, yy, 115, 110, "#caa44a", 4) + rect(xx + 8, yy + 8, 99, 94, "#3a2616") + circ(xx + 57, yy + 40, 18, "#d8b890") + circ(xx + 57, yy + 40, 25, "none", 'stroke="#e8c868" stroke-width="3"') + path(f"M{xx+20} {yy+100} C{xx+30} {yy+62} {xx+84} {yy+62} {xx+94} {yy+100} Z", ["#2a3a6a", "#7a2a2a", "#3a5a4a"][(r_ + c) % 3])
    b += rect(690, 490, 220, 130, "#e0b850", 6) + path("M700 610 L700 520 Q800 470 900 520 L900 610 Z", "#8a5a1c") + glow(800, 560, 200, "#ffd878", .5)
    b += vgrad(0, 620, W, 280, "#4a3626", "#110b08")
    b += rect(560, 700, 480, 12, "#3a2a1c") + rect(580, 712, 14, 100, "#3a2a1c") + rect(1006, 712, 14, 100, "#3a2a1c")
    b += path("M580 700 L1020 700 L1020 650 L990 632 L610 632 L580 650 Z", "#5a3a2c") + rect(600, 640, 400, 8, "#c8a050") + path("M580 700 L1020 700 L1010 730 L590 730 Z", "#efe9dc")
    for cx in (500, 620, 980, 1100, 800):
        b += candle(cx, 800 if cx != 800 else 640, 1.6 if cx != 800 else .9) + rect(cx - 5, (800 if cx != 800 else 640) + 4, 10, 90 if cx != 800 else 0, "#3a2a1c")
    b += baba(250, 860, 1.25) + baba(360, 880, 1.3, dress="#4a4a58") + peasant(1380, 870, 1.3) + alexei_youth(1210, 880, 1.15, flip=-1, coat="#2c2c34") + priest(1000, 860, 1.1, flip=-1)
    return b

def grave():
    b = vgrad(0, 0, W, 520, "#a8bcd0", "#e6ebe6") + rect(0, 300, W, 240, "#e4ddc8") + path("M0 300 L1600 300 L1600 270 L0 270 Z", "#4a6a50") + "".join(rect(100 + i * 260, 360, 60, 90, "#4a4450") for i in range(6))
    b += vgrad(0, 540, W, 360, "#6a7a44", "#3a4a28") + tufts(2, 560, 880, 100, "#4a5a30")
    for i, (x, y, h) in enumerate(((220, 640, 130), (360, 610, 100), (1150, 630, 140), (1380, 620, 110), (80, 600, 90))):
        b += rect(x, y - h, 60, h, "#8a8a84", 4) + rect(x + 10, y - h + 14, 40, 6, "#6a6a64") + rect(x + 14, y - h + 30, 32, 4, "#6a6a64") + ell(x + 30, y, 44, 8, "#2a3a20", op(.5))
    b += line(560, 600, 560, 520, "#4a3a28", 6) + line(540, 552, 580, 552, "#4a3a28", 6)
    b += tree(180, 560, 400, "#e4e0d0", ("#6a8a48", "#7a9a52", "#5a7a3c"), 3) + tree(1500, 570, 380, "#e4e0d0", ("#6a8a48", "#7a9a52", "#5a7a3c"), 8)
    b += path("M470 650 L1130 650 L1230 790 L370 790 Z", "#c4883a") + path("M510 664 L1090 664 L1170 776 L430 776 Z", "#14100c") + path("M510 664 L1090 664 L1085 690 L520 690 Z", "#2a1c10")
    b += path("M1180 760 C1230 690 1380 700 1450 770 C1480 810 1400 840 1260 830 C1190 830 1160 800 1180 760 Z", "#b8802c") + path("M1220 780 C1280 740 1380 760 1420 790", "none", "#d8a050", 5)
    b += alexei_youth(300, 870, 1.15, coat="#2c2c34") + father(1330, 790, .8, flip=-1, coat="#26262e") + lady(1250, 790, .78, flip=-1, dress="#1e1e24")
    return b

# ---------------------------------------------------------------- 3.IV
def spring_garden():
    b = vgrad(0, 0, W, 560, "#94c4ee", "#f0f4ec") + hill(480, "#8fb070", 6, 18) + house(1230, 540, 1.1, "#e8dec2", "#3f6a4a") + vgrad(0, 540, W, 360, "#82ae56", "#4e7a3c") + tufts(6, 560, 880, 70, "#3d6234")
    b += path("M0 880 C400 760 800 690 1300 600 L1360 620 C900 720 500 830 160 900 Z", "#d4c08c")
    bl = ("#f6e8ee", "#ecd0dc", "#fff6f4", "#f0dce8")
    for x, base, h, sd in ((160, 640, 420, 2), (470, 600, 340, 4), (1480, 650, 400, 7), (900, 580, 260, 9)):
        b += tree(x, base, h, "#3a2a22", bl, sd)
    for sd, (x0, y0) in enumerate(((60, 700), (1330, 780), (700, 640))):
        r = R(30 + sd)
        b += "".join(ell(x0 + r.uniform(-70, 70), y0 + r.uniform(-60, 20), r.uniform(26, 44), r.uniform(22, 36), r.choice(["#b890c8", "#a078b8", "#c8a8d8"])) for _ in range(16))
    b += rect(700, 724, 230, 16, "#5a3a24", 4) + rect(710, 740, 12, 50, "#3a2418") + rect(906, 740, 12, 50, "#3a2418") + rect(700, 660, 230, 10, "#5a3a24", 4)
    b += alexei_youth(660, 860, 1.25) + anhen(990, 860, 1.2, flip=-1)
    r = R(3)
    b += "".join(circ(r.uniform(0, W), r.uniform(60, 520), 3, "#f6e8ee", op(.8)) for _ in range(40))
    return b

def forest_walk():
    b = vgrad(0, 0, W, H, "#d0e8a0", "#eef2c4", "#a8c470")
    for k, (base, hmin, cols, sd) in enumerate(((560, 300, ("#a8c86a", "#b8d47a", "#98b85a"), 2), (620, 380, ("#8ab050", "#9cc062", "#7aa040"), 3))):
        for i in range(9):
            b += tree(60 + i * 190 + (k * 90), base, hmin + (i * 37) % 140, "#7a6a50" if k else "#9a8a6a", cols, sd * 10 + i)
    b += vgrad(0, 600, W, 300, "#7a9a44", "#3a5a28") + tufts(4, 620, 880, 100, "#3a5a28")
    b += path("M600 900 C700 800 760 740 820 680 C860 640 900 630 1000 610 L1030 622 C940 650 900 680 880 720 C840 790 820 840 960 900 Z", "#9a8458")
    r = R(5)
    for _ in range(140):
        x, y = r.uniform(0, W), r.uniform(640, 890)
        b += path(f"M{x:.0f} {y:.0f} q-14 -26 4 -30 q18 6 -4 30", "#5a8a38") + "".join(circ(x - 3 + j * 4, y - 26 + j * 3, 3, "#f6f4ec") for j in range(3))
    for x0 in (220, 560, 900, 1260):
        b += f'<polygon points="{x0},0 {x0+70},0 {x0+380},900 {x0+120},900" fill="#fffbe0" opacity=".13"/>'
    b += alexei_youth(780, 780, 1.05)
    return b

# ---------------------------------------------------------------- 3.V, 3.VI
def study():
    b = wall("#d6c29c", "#c8b088", "#5a3a24", 640)
    b += window(1080, 130, 320, 380, ("#8fc0ea", "#e6f0f0"), False, 3, None, True)
    b += shelf_books(100, 150, 380, 480, 4) + rug(760, 800, 380, "#5a2a2c")
    b += rect(540, 520, 560, 24, "#5a3a24", 4) + rect(560, 544, 16, 150, "#3a2418") + rect(1050, 544, 16, 150, "#3a2418") + rect(640, 544, 300, 90, "#4a2e1c", 3)
    b += rect(620, 506, 150, 16, "#efe6d2", 2) + rect(700, 496, 110, 12, "#e4d8ba", 2) + rect(900, 492, 90, 32, "#c8c0a8", 2) + rect(920, 478, 6, 20, "#2a2018")
    b += alexei_youth(760, 700, 1.2, sit=True, seat="#4a2e1c", arm=[(30, 54), (84, 92)], arm2=[(30, 54), (84, 92)])
    b += frame(520, 160, 130, 90, "#6a7a60")
    return b

def oak_room():
    b = rect(0, 0, W, 680, "#7a5634") + "".join(rect(x, 0, 6, 680, "#5a3c22", 0, op(.5)) for x in range(0, W, 120)) + rect(0, 0, W, 130, "#2a1a10") + "".join(rect(x, 0, 36, 140, "#3a2414") for x in range(60, W, 330))
    b += vgrad(0, 680, W, 220, "#5a3a20", "#1c110a")
    wx, wy, ww, wh = 150, 190, 440, 420
    b += rect(wx - 22, wy - 22, ww + 44, wh + 44, "#2a1a10", 4) + vgrad(wx, wy, ww, wh, "#a8d098", "#f0f4c8")
    r = R(8)
    b += "".join(ell(wx + r.uniform(20, ww - 20), wy + wh - r.uniform(0, 160), r.uniform(40, 80), r.uniform(30, 60), r.choice(["#4c7a38", "#5c8a40", "#3a6a30"])) for _ in range(16))
    b += path(f"M{wx+300} {wy+170} C{wx+340} {wy+160} {wx+380} {wy+150} {wx+420} {wy+120}", "none", "#4a3a28", 6) + ell(wx + 340, wy + 140, 26, 17, "#7a5a3a") + circ(wx + 362, wy + 128, 11, "#7a5a3a") + path(f"M{wx+372} {wy+126} l14 3 l-14 4", "#c8a050") + path(f"M{wx+318} {wy+146} l-30 14 l32 -4", "#6a4a30")
    b += "".join(line(wx + i * ww / 5, wy, wx + i * ww / 5, wy + wh, "#2a1a10", 7) for i in range(1, 5)) + "".join(line(wx, wy + j * wh / 6, wx + ww, wy + j * wh / 6, "#2a1a10", 7) for j in range(1, 6))
    b += rect(wx - 30, wy + wh + 6, ww + 60, 20, "#3a261c")
    b += f'<polygon points="{wx+60},{wy+wh} {wx+ww-60},{wy+wh} 1000,850 330,850" fill="#fff0b0" opacity=".1"/>'
    bx, by = 1080, 760
    b += rect(bx - 260, by - 190, 520, 40, "#4a2c18", 14) + rect(bx - 280, by - 330, 40, 330, "#4a2c18", 10) + rect(bx + 250, by - 250, 36, 250, "#4a2c18", 10) + rect(bx - 250, by - 150, 500, 80, "#e8e0cc", 22)
    b += path(f"M{bx-40} {by-170} C{bx+40} {by-200} {bx+180} {by-200} {bx+250} {by-170} L{bx+250} {by-84} L{bx-40} {by-84} Z", "#7a4a3a") + ell(bx - 190, by - 190, 70, 28, "#f4efe2")
    b += circ(bx - 180, by - 214, 28, SKIN) + path(f"M{bx-208} {by-216} C{bx-210} {by-250} {bx-160} {by-250} {bx-150} {by-222} C{bx-170} {by-232} {bx-190} {by-226} {bx-208} {by-216} Z", "#6a4a2c")
    b += path(f"M{bx-150} {by-196} L{bx-100} {by-210} L{bx-80} {by-190} L{bx-130} {by-176} Z", "#e8d8b0") + rect(bx - 120, by - 218, 3, 3, "#000")
    return b

def moon_garden():
    b = vgrad(0, 0, W, 560, "#0c1438", "#223468", "#5a6a98") + stars(5, 60, 300)
    b += glow(1150, 190, 380, "#c8d8f0", .45) + circ(1150, 190, 80, "#f6f2dc") + circ(1126, 176, 14, "#e4dcc0", op(.5)) + circ(1170, 212, 10, "#e4dcc0", op(.5))
    b += hill(540, "#1a2a44", 4, 14)
    b += vgrad(0, 540, W, 360, "#2a4a58", "#0e2230") + tufts(9, 600, 890, 120, "#6a9aa0")
    r = R(2)
    b += "".join(circ(r.uniform(0, W), r.uniform(580, 890), 2, "#e8f4f8", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(160))
    b += ell(820, 560, 280, 34, "#34527a") + ell(820, 566, 160, 12, "#98b4d4", op(.5)) + ell(820, 574, 100, 6, "#d8e4ee", op(.5))
    dk = ("#0c1c24", "#10242c", "#0a161c")
    for i, x in enumerate((60, 190, 330, 1330, 1460, 1560)):
        b += tree(x, 640 + (i % 3) * 30, 520 - (i % 3) * 50, "#080e12", dk, 20 + i)
    for i, x in enumerate((470, 1210)):
        b += tree(x, 560, 300, "#080e12", dk, 40 + i)
    b += ell(480, 850, 150, 12, "#06141a", op(.6)) + pth("M650 800 C500 810 400 840 300 870 C400 880 520 860 660 830 Z", "#06141a", op(.55))
    b += alexei_youth(680, 830, 1.0, coat="#3a3440")
    return b

# ---------------------------------------------------------------- 3.VII
def library():
    b = wall("#6a5238", "#5a4430", "#2e1e14", 660) + shelf_books(60, 90, 420, 560, 5) + shelf_books(1130, 90, 420, 560, 9)
    b += window(560, 130, 380, 300, ("#a8bcd0", "#e8eef0"), False, 4, None, False) + frame(990, 150, 90, 120, "#5a6a58") if False else window(560, 130, 380, 300, ("#a8bcd0", "#e8eef0"), False, 4, None, False)
    b += woman(930, 640, 1.05, 1, "#4a5a52", "#4a3a30", "bun") if False else lady(990, 650, 1.0, flip=-1, dress="#4a5a52")
    b += rect(380, 560, 840, 340, "#5a3a24") + rect(360, 540, 880, 34, "#7a5230") + "".join(rect(400 + i * 200, 600, 170, 240, "#4a2e1c", 4) + circ(485 + i * 200, 640, 8, GOLD) for i in range(4))
    b += rect(760, 520, 120, 22, "#a8472e", 2) + rect(768, 502, 104, 20, "#4a5a7a", 2) + rect(776, 484, 90, 18, "#6a4a38", 2) + lamp(520, 540, .7, halo=True)
    b += alexei_youth(300, 880, 1.3) + rect(200, 700, 30, 40, "#3a2a20", 0, "opacity='0'")
    b += rect(300, 560, 0, 0, "#000")
    return b

def street():
    b = vgrad(0, 0, W, 520, "#b4cce0", "#f0f0e6") + hill(430, "#9ab088", 3, 12)
    for i, x in enumerate((140, 440, 760, 1060, 1360)):
        b += house(x, 520, .7, ("#e0d4b8", "#d4c4a0", "#e8dcc4")[i % 3], ("#7a4a3a", "#4a6a5a", "#5a5a6a")[i % 3])
    b += tree(1000, 520, 260, seed=3)
    b += vgrad(0, 520, W, 380, "#9a8e78", "#5a5042") + "".join(line(800 + (x - 800) * .4, 520, x, 900, "#00000030", 3) for x in range(-400, 2200, 160))
    b += rect(0, 700, 700, 200, "#b8ae98") + rect(0, 696, 700, 8, "#8a8068")
    b += rect(150, 440, 130, 270, "#4a3a2c", 4) + rect(170, 460, 90, 240, "#6a4a30") + rect(120, 410, 190, 24, "#8a6a3a", 3)
    b += alexei_youth(380, 850, 1.1, arm=[(18, 54), (30, 90)]) + rect(396, 726, 22, 30, "#a8472e", 2) + girl15(520, 860, 1.25, flip=-1)
    b += g(path("M-10 -160 L240 -160 L260 -90 L250 -50 L-10 -50 Z", "#3a3a40") + path("M60 -160 Q130 -230 230 -160 Z", "#2a2a30") + rect(-14, -64, 270, 14, "#2a2228"), 840, 790, 1)
    b += g("".join(circ(wx, -46, 56, "none", 'stroke="#2a1a10" stroke-width="10"') + "".join(line(wx, -46, wx + 54 * math.cos(a * math.pi / 4), -46 + 54 * math.sin(a * math.pi / 4), "#2a1a10", 3) for a in range(8)) for wx in (40, 210)), 840, 810, 1)
    b += peasant(1020, 640, .75, sit=True, coat="#3a3028", style="short") if False else peasant(960, 655, .62, sit=True, coat="#3a3028")
    for x, y, s in ((1170, 780, .6), (1290, 825, .6), (1420, 780, .6)):
        b += piebald(x, y, s)
    return b

def storm_road():
    b = vgrad(0, 0, W, 560, "#0a0612", "#2a1428", "#8a2c34") + glow(260, 540, 600, "#ff5a40", .55) + glow(1180, 360, 420, "#c8a8e8", .3)
    b += path("M1100 40 L1060 220 L1110 220 L1030 420", "none", "#f6ecff", 7, op(.85))
    b += hill(540, "#14081a", 2, 18) + vgrad(0, 540, W, 360, "#20141c", "#08040a")
    b += path("M760 540 L880 540 L1500 900 L-100 900 Z", "#3a2a2c") + pth("M820 540 L830 540 L900 900 L700 900 Z", "#4a3a3c", op(.4))
    dk = ("#120a14", "#180e1a", "#0e0810")
    for i, (x, base, h) in enumerate(((640, 580, 190), (520, 640, 280), (330, 720, 400), (960, 580, 190), (1100, 640, 280), (1330, 720, 400))):
        b += tree(x, base, h, "#08040a", dk, 60 + i) + ""
    for i, (x, y, s) in enumerate(((820, 590, .35), (800, 640, .5), (760, 730, .75))):
        b += cartw(x, y, s, 1) + horse(x + 180 * s, y + 4, s * .42, 1, "#2a1a14")
    b += peasant(560, 850, .9, coat="#3a3030") + alexei_youth(430, 880, 1.0, coat="#2c2830")
    b += rain(3, 130, .35, "#c8c0e0")
    return b

# ---------------------------------------------------------------- 3.VIII
def winter_morning():
    b = rect(0, 0, W, 660, "#e4d2ac") + "".join(rect(x, 0, 14, 660, "#d6c298", 0, op(.5)) for x in range(30, W, 96)) + vgrad(0, 660, W, 240, "#9a6a40", "#4a2a18")
    wx, wy, ww, wh = 520, 90, 520, 470
    b += rect(wx - 20, wy - 20, ww + 40, wh + 40, "#6a4a30", 4) + vgrad(wx, wy, ww, wh, "#8cc4ee", "#f4f8fc")
    r = R(5)
    for i in range(3):
        x = wx + 90 + i * 170
        b += rect(x - 12, wy + 260, 24, 200, "#e8eef4") + "".join(ell(x + r.uniform(-60, 60), wy + 250 - r.uniform(0, 120), r.uniform(40, 70), r.uniform(24, 40), "#f4f8fc") for _ in range(9))
    b += rect(wx, wy + wh - 90, ww, 90, "#f4f8fc") + "".join(path(f"M{wx+x0} {wy+wh} q8 -50 30 -60 M{wx+x0+10} {wy+wh-20} q30 -30 50 -20", "none", "#f0f6fa", 4, op(.8)) for x0 in (0, 130, 330, 430)) + circ(wx + 80, wy + 70, 40, "#fff6c8") + glow(wx + 80, wy + 70, 160, "#fff6c8", .6)
    b += line(wx + ww / 2, wy, wx + ww / 2, wy + wh, "#6a4a30", 12) + line(wx, wy + wh * .4, wx + ww, wy + wh * .4, "#6a4a30", 10)
    b += "".join(ell(wx + dx, wy + dy, 70, 24, "#fff", op(.45)) for dx, dy in ((40, wh - 30), (ww - 40, 30), (ww - 60, wh - 40)))
    b += f'<polygon points="{wx},{wy+wh} {wx+ww},{wy+wh} 1300,880 120,880" fill="#fff4c0" opacity=".28"/>'
    b += g(rect(-90, -330, 180, 330, "#e0dcd0", 6) + rect(-90, -330, 180, 18, "#b8b4a4") + rect(-40, -200, 80, 90, "#3a3a3a", 8), 1360, 660, 1.1)
    b += bedc(260, 760, 1.0, 1, "#8a3a3a", "#e8e2d0")
    b += alexei_youth(780, 800, 1.2, flip=1, coat="#efe9dc", trousers="#d8d2c4", arm=[(20, 20), (40, -50)], arm2=[(20, 20), (40, -50)])
    return b

def candle_night():
    b = rect(0, 0, W, 680, "#2a2030") + "".join(rect(x, 0, 12, 680, "#342838", 0, op(.5)) for x in range(30, W, 96)) + vgrad(0, 680, W, 220, "#2a1a14", "#0c0806")
    wx, wy, ww, wh = 140, 120, 360, 420
    b += rect(wx - 18, wy - 18, ww + 36, wh + 36, "#1a1014", 4) + vgrad(wx, wy, ww, wh, "#16204a", "#3a4a7a", "#e8a668")
    b += circ(wx + 100, wy + 150, 11, "#ffe8a0") + glow(wx + 100, wy + 150, 90, "#ffe8a0", .6)
    r = R(7)
    b += "".join(ell(wx + r.uniform(0, ww), wy + wh - r.uniform(0, 70), r.uniform(40, 80), r.uniform(26, 44), r.choice(["#1a2c28", "#16241e", "#22362c"])) for _ in range(12))
    b += line(wx + ww / 2, wy, wx + ww / 2, wy + wh, "#1a1014", 10) + rect(wx - 26, wy + wh + 4, ww + 52, 18, "#2a1a14") + path(f"M{wx-30} {wy-30} L{wx+60} {wy-30} C{wx+50} {wy+200} {wx+20} {wy+300} {wx+40} {wy+wh+20} L{wx-40} {wy+wh+20} Z", "#4a2a36")
    b += stars(3, 12, 80, 0) if False else ""
    b += rect(780, 620, 640, 24, "#4a2e1c", 4) + rect(800, 644, 16, 190, "#2a1a10") + rect(1380, 644, 16, 190, "#2a1a10")
    b += glow(1000, 560, 480, "#ffc060", .55)
    b += path("M880 618 L1000 608 L1000 576 L890 584 Z", "#efe6d2") + path("M1000 608 L1120 618 L1110 584 L1000 576 Z", "#e8dcc0") + line(1000, 576, 1000, 608, "#b8a888", 2)
    b += rect(1190, 580, 14, 38, "#c8a050", 2) + rect(1180, 612, 34, 8, "#c8a050", 3) + rect(1192, 540, 10, 42, "#efe6d2") + glow(1197, 530, 70, "#ffd060", .9) + path("M1197 508 C1209 524 1204 534 1197 536 C1190 534 1186 524 1197 508 Z", "#ffd04a")
    b += alexei_youth(900, 800, 1.2, sit=True, seat="#4a2e1c", flip=1, arm=[(30, 54), (84, 76)], arm2=[(30, 54), (84, 76)])
    b += bedc(1450, 720, .9, -1, "#4a4a62", "#cfc9bc") if False else ""
    return b

ITEMS = [
    dict(name="e07_night_before_funeral", fn=night_house, part="3.I", para=1,
         alt="A starry spring night over the dark manor at Vasilyevskoye; a coffin lid leans by the porch, and a lone youth walks off into the black fields.",
         focus=[[0.5, 0.55], [0.7, 0.62], [0.78, 0.9]], fx=None, fig={"caption": "The night before the funeral", "caption_ru": "Ночь перед похоронами"}, art_part=True),
    dict(name="e07_funeral_procession", fn=procession, part="3.II", para=1,
         alt="In bright sun clean-dressed peasants carry the coffin on white cloths across the yard towards the church, the family following.",
         focus=[[0.5, 0.55], [0.5, 0.6], [0.2, 0.8]], fx=None, fig=None, art_part=False),
    dict(name="e07_church_candles", fn=church_inside, part="3.II", para=2,
         alt="Inside the village church the closed coffin stands before the royal doors under a dome painted with grey clouds; candles burn and mourners stand around.",
         focus=[[0.5, 0.5], [0.5, 0.78], [0.5, 0.15]], fx="flicker", fig={"caption": "Before the royal doors", "caption_ru": "Перед царскими вратами"}, art_part=False),
    dict(name="e07_open_grave", fn=grave, part="3.II", para=3,
         alt="In the old churchyard among grey brigadiers' slabs a narrow grave is dug in yellow clay; a youth stands by it, seen from behind.",
         focus=[[0.5, 0.6], [0.55, 0.78], [0.2, 0.9]], fx=None, fig=None, art_part=False),
    dict(name="e07_spring_with_anhen", fn=spring_garden, part="3.IV", para=1,
         alt="A blossoming spring garden by the manor; Alexei and the young Anhen stand close by a bench among lilacs and apple trees.",
         focus=[[0.5, 0.5], [0.5, 0.88], [0.15, 0.55]], fx=None, fig={"caption": "Spring after the funeral", "caption_ru": "Весна после похорон"}, art_part=False),
    dict(name="e07_forest_to_baturino", fn=forest_walk, part="3.IV", para=8,
         alt="A youth walks alone down a sunlit forest path green with spring leaves and lilies of the valley, on his way to Baturino.",
         focus=[[0.5, 0.5], [0.49, 0.85], [0.2, 0.4]], fx=None, fig=None, art_part=False),
    dict(name="e07_study_dreams", fn=study, part="3.V", para=1,
         alt="At his desk by a sunny window, shelves of books behind him, sixteen-year-old Alexei writes, sure that a grown man's life has begun.",
         focus=[[0.5, 0.55], [0.48, 0.78], [0.85, 0.35]], fx=None, fig=None, art_part=False),
    dict(name="e07_oak_room_nightingale", fn=oak_room, part="3.VI", para=1,
         alt="In his old oak-ceilinged room the window of small panes stands open on the garden; a nightingale sings on a branch while Alexei lies reading on the bed.",
         focus=[[0.5, 0.55], [0.25, 0.4], [0.72, 0.8]], fx=None, fig=None, art_part=False),
    dict(name="e07_moonlit_garden", fn=moon_garden, part="3.VI", para=2,
         alt="On a moonlit night a youth with a long shadow crosses the dewy glade towards the pond, the moon rolling through the black trees.",
         focus=[[0.5, 0.5], [0.72, 0.22], [0.43, 0.9]], fx=None, fig={"caption": "The moon followed me", "caption_ru": "Луна шла за мной"}, art_part=False),
    dict(name="e07_library_nadson", fn=library, part="3.VII", para=1,
         alt="In the town library Alexei asks the librarian across her counter for Nadson's poems among tall shelves of books.",
         focus=[[0.5, 0.55], [0.2, 0.75], [0.62, 0.45]], fx=None, fig=None, art_part=False),
    dict(name="e07_piebald_troika", fn=street, part="3.VII", para=9,
         alt="On a town street Alexei bursts out of the library with his book and nearly bumps a slim girl stepping from a tarantass drawn by three piebald horses.",
         focus=[[0.5, 0.65], [0.3, 0.85], [0.8, 0.9]], fx=None, fig=None, art_part=False),
    dict(name="e07_storm_road", fn=storm_road, part="3.VII", para=17,
         alt="At night a line of brick carts creeps along the highway under red lightning and wind; Alexei trudges beside them with a peasant.",
         focus=[[0.5, 0.6], [0.3, 0.3], [0.3, 0.95]], fx="rain", fig={"caption": "Night on the highway", "caption_ru": "Ночь на шоссе"}, art_part=False),
    dict(name="e07_pushkin_frost_morning", fn=winter_morning, part="3.VIII", para=6,
         alt="A bright frosty winter morning: sun streams through the window onto the floor while Alexei stretches awake beside his rumpled bed.",
         focus=[[0.5, 0.5], [0.5, 0.25], [0.5, 0.88]], fx=None, fig=None, art_part=False),
    dict(name="e07_pushkin_candle", fn=candle_night, part="3.VIII", para=14,
         alt="By the window open on a dusk with a golden evening star, Alexei sits at his table reading Pushkin by the light of a single candle.",
         focus=[[0.6, 0.65], [0.75, 0.75], [0.2, 0.3]], fx="flicker", fig=None, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it["fn"]()))
        meta.append({k: it[k] for k in ("name", "part", "para", "alt", "focus", "fx", "fig", "art_part")})
    json.dump(meta, open("art_meta_07.json", "w"), ensure_ascii=False, indent=1)

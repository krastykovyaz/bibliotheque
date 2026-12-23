#!/usr/bin/env python3
"""Episode 1 of The Life of Arseniev (parts 1.I - 1.VIII): the estate, the coat of arms, first memories, the trip to town, the childhood yard."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *


# ---------------------------------------------------------------- local helpers
def sky(top, mid, bot, h=620):
    return vgrad(0, 0, W, h, top, mid, bot)

def sun(x, y, r, col="#ffe6a0", halo="#ffc873"):
    return glow(x, y, r * 5, halo, .55) + circ(x, y, r, col)

def rooks(seed, n, x0=0, x1=W, y0=60, y1=260, col="#1a1618"):
    r = R(seed); b = ""
    for _ in range(n):
        x, y, s = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(.7, 1.3)
        b += path(f"M{x-14*s:.0f} {y:.0f} q{7*s:.0f} {-9*s:.0f} {14*s:.0f} 0 q{7*s:.0f} {-9*s:.0f} {14*s:.0f} 0", "none", col, 3)
    return b

def cloud(x, y, s, col="#fbf3e4", o=.95):
    return g(ell(0, 0, 150, 34, col) + ell(-60, -26, 80, 38, col) + ell(30, -40, 90, 46, col) + ell(90, -14, 70, 30, col), x, y, s, 1, op(o))

def rye(seed, y0, y1, n, cols=("#c9a24a", "#b88e3a", "#d8b45a"), h=(40, 90), ears=True):
    r = R(seed); b = ""
    for _ in range(n):
        x, y = r.uniform(-20, W + 20), r.uniform(y0, y1)
        hh = r.uniform(*h); c = r.choice(cols); lean = r.uniform(-8, 8)
        b += path(f"M{x:.0f} {y:.0f} Q{x+lean/2:.0f} {y-hh/2:.0f} {x+lean:.0f} {y-hh:.0f}", "none", c, 3)
        if ears:
            b += ell(x + lean, y - hh - 8, 4, 11, c)
    return b

def tarantass(x, y, s=1.0, flip=1, body="#3a4a5a", hood=True):
    b = ""
    for wx, wr in ((-80, 44), (86, 52)):
        b += circ(wx, -wr, wr, "none", f'stroke="#2a1a10" stroke-width="9"') + circ(wx, -wr, 7, "#2a1a10")
        b += "".join(line(wx, -wr, wx + wr * math.cos(a * math.pi / 4), -wr + wr * math.sin(a * math.pi / 4), "#2a1a10", 3) for a in range(4))
    b += path("M-130 -100 L-130 -118 L150 -118 L140 -86 L100 -80 L-110 -80 Z", body)
    b += rect(-120, -80, 250, 10, "#2a1a10") + rect(-130, -132, 280, 18, "#5a3a20", 5)
    b += path("M-110 -132 L-110 -190 L-40 -190 L-40 -132 Z", "#6a4a2c")  # seat back
    if hood:
        b += path("M-60 -132 C-70 -230 40 -250 70 -196 L70 -132 Z", "#2a2420")
    b += line(150, -100, 230, -70, "#2a1a10", 7)
    return g(b, x, y, s, flip)

def cow(x, y, s=1.0, flip=1, col="#8a5a3a", spot="#efe6d2"):
    b = ""
    for a in (-60, -36, 40, 62):
        b += path(f"M{a} -70 L{a+2} 0", "none", col, 15) + rect(a - 8, -6, 16, 8, INK)
    b += ell(0, -100, 86, 44, col) + ell(-28, -108, 24, 18, spot) + ell(34, -94, 18, 14, spot)
    b += path("M70 -120 C96 -140 112 -120 120 -96 C124 -78 110 -70 96 -78 Z", col) + path("M82 -130 l-8 -18 M104 -128 l8 -18", "none", "#efe6d2", 4)
    b += path("M-84 -112 C-100 -90 -96 -50 -100 -30", "none", INK, 5)
    return g(b, x, y, s, flip)

def sheep(x, y, s=1.0, flip=1, col="#cfc4ae"):
    b = path("M-24 -26 L-24 0 M18 -26 L18 0", "none", "#3a3028", 6)
    b += "".join(circ(cx, cy, r, col) for cx, cy, r in ((-24, -44, 22), (0, -52, 26), (26, -44, 22), (-6, -34, 24), (14, -36, 22)))
    b += ell(46, -50, 14, 11, "#3a3028")
    return g(b, x, y, s, flip)

def goose(x, y, s=1.0, flip=1):
    return g(ell(0, -22, 30, 18, "#f2eee2") + path("M22 -30 C36 -50 34 -66 42 -70", "none", "#f2eee2", 9) + circ(44, -72, 7, "#f2eee2") + path("M50 -72 l12 3 l-12 3 Z", "#e08a30") + line(-6, -6, -6, 0, "#e08a30", 4) + line(8, -6, 8, 0, "#e08a30", 4), x, y, s, flip)

def stone_trough(x, y, s=1.0):
    return g(path("M-110 -50 L110 -50 L96 0 L-96 0 Z", "#8a8478") + ell(0, -50, 110, 16, "#6a665c") + ell(0, -48, 92, 10, "#4a6a7a") + rect(-110, -52, 220, 6, "#a8a296"), x, y, s)

def burdock(x, y, s=1.0, seed=1):
    r = R(seed); b = ""
    for _ in range(6):
        a = r.uniform(-.9, .9)
        b += f'<g transform="rotate({a*40:.0f})">' + (path("M0 0 C-60 -20 -80 -90 -20 -120 C30 -140 90 -90 60 -30 C40 -10 20 -4 0 0 Z", r.choice(["#4a7a3a", "#3f6a34", "#5a8a44"])) + path("M0 0 L-10 -90", "none", "#2e5a28", 3)) + '</g>'
    return g(b, x, y, s)

def cherry_tree(x, base, h, seed=1, fruit=True):
    r = R(seed)
    b = tree(x, base, h, "#3a2a22", ("#4a7a3a", "#5a8a44", "#3d6a34"), seed)
    if fruit:
        for _ in range(18):
            b += circ(x + r.uniform(-.24, .24) * h, base - h * .68 + r.uniform(-.2, .2) * h, 5, "#a01830")
    return b

def thatch_barn(x, y, s=1.0, dark=False):
    b = path("M-300 0 L-300 -150 C-280 -300 -120 -380 0 -390 C120 -380 280 -300 300 -150 L300 0 Z", "#8a7a5a" if not dark else "#5a5040")
    for i in range(14):
        b += path(f"M{-290+i*42} -160 C{-280+i*40} -250 {-200+i*34} -320 {-120+i*20} -360", "none", "#6a5a40", 3, op(.5))
    b += path("M-90 0 L-90 -150 Q0 -190 90 -150 L90 0 Z", "#1c1612") + rect(-100, -165, 200, 12, "#6a5a40", 6)
    return g(b, x, y, s)

def figure_shadow(x, y, rx=60):
    return ell(x, y + 4, rx, rx * .16, "#000", op(.25))


# ---------------------------------------------------------------- 1. the estate in the fields (1.I p1)
def estate_fields():
    b = sky("#8aa8c8", "#f0d8a8", "#fbe8c0", 520)
    b += sun(1180, 420, 46, "#fff0c0", "#ffd890")
    b += cloud(300, 150, 1.0, "#fff4e0", .85) + cloud(1050, 110, .8, "#f8e6cc", .8) + rooks(4, 9, 250, 900, 150, 300)
    b += hill(470, "#9aa878", 3, 22) + hill(520, "#b8a860", 8, 26)
    b += rect(0, 560, W, 340, "#c8a850") + hill(560, "#d0b05a", 14, 18)
    for i, (y0, y1, c) in enumerate(((560, 640, ("#d8b45a", "#c9a24a")), (640, 760, ("#c9a24a", "#b88e3a")), (760, 900, ("#b88e3a", "#a87e30")))):
        b += rye(20 + i, y0, y1, 160 + i * 60, c, (30 + i * 20, 60 + i * 30))
    # estate: house among trees and a garden, far, small
    b += "".join(tree(x, 560, h, seed=s) for x, h, s in ((520, 150, 2), (590, 190, 5), (840, 170, 6), (900, 130, 9)))
    b += house(700, 566, .62, "#e8dcc0", "#6a7a58")
    b += "".join(tree(x, 566, h, seed=s) for x, h, s in ((640, 120, 12), (770, 140, 13)))
    b += rect(560, 560, 70, 16, "#6a5a40", 0, op(.3))
    # road through the rye
    b += path("M760 580 C700 640 560 700 420 790 C340 840 260 880 180 900 L420 900 C500 840 640 750 780 640 Z", "#c8b890")
    b += alexei_child(520, 730, .62) + figure_shadow(520, 730, 30)
    b += g(path("M-14 0 L0 -60 L14 0 Z", "#8a7a4a"), 1180, 640, 1)
    return b


# ---------------------------------------------------------------- 2. the coat of arms (1.I p7)
def coat_of_arms():
    b = rect(0, 0, W, H, "#241c20") + vgrad(0, 0, W, H, "#2a2024", "#150f14")
    b += glow(800, 440, 700, "#c79a4a", .22)
    # mantling
    for sx in (-1, 1):
        b += path(f"M{800+sx*150} 250 C{800+sx*340} 260 {800+sx*400} 460 {800+sx*300} 640 C{800+sx*250} 560 {800+sx*230} 460 {800+sx*150} 420 Z", "#3a4a78") + path(f"M{800+sx*160} 270 C{800+sx*320} 290 {800+sx*370} 440 {800+sx*300} 600", "none", GOLD, 4)
    # plumes
    for k, (dx, c) in enumerate(((-90, "#efe6d2"), (-30, "#d8d0bc"), (30, "#efe6d2"), (90, "#d8d0bc"))):
        b += path(f"M800 190 C{800+dx*1.6} 90 {800+dx*2.3} 60 {800+dx*2.2} 20 C{800+dx*3} 100 {800+dx*2} 150 800 200 Z", c, None, 0, op(.95))
    # helmet
    b += path("M700 330 C700 230 740 190 800 190 C860 190 900 230 900 330 L900 380 L700 380 Z", "#8a909c") + rect(716, 290, 168, 12, "#2a2a32", 4) + line(800, 290, 800, 380, "#2a2a32", 5)
    b += rect(700, 330, 200, 14, "#a8aeba", 3) + path("M706 380 L894 380 L880 400 L720 400 Z", "#6a7080")
    # shield
    b += path("M620 400 L980 400 L980 620 C980 740 880 800 800 840 C720 800 620 740 620 620 Z", "#c79a4a") + path("M634 412 L966 412 L966 618 C966 730 876 786 800 822 C724 786 634 730 634 618 Z", "#2e5aa0")
    b += glow(800, 600, 200, "#6a9ae0", .3)
    # ring, three rapiers meeting it
    b += circ(800, 610, 52, "none", f'stroke="{GOLD}" stroke-width="16"') + circ(800, 610, 52, "none", 'stroke="#f0d070" stroke-width="4"')
    for ang in (0, 128, 232):
        a = math.radians(ang - 90)
        x1, y1 = 800 + 58 * math.cos(a), 610 + 58 * math.sin(a)
        x2, y2 = 800 + 190 * math.cos(a), 610 + 190 * math.sin(a)
        b += line(x1, y1, x2, y2, "#e4e8f0", 7)
        gx, gy = 800 + 140 * math.cos(a), 610 + 140 * math.sin(a)
        px, py = -math.sin(a) * 22, math.cos(a) * 22
        b += line(gx - px, gy - py, gx + px, gy + py, GOLD, 7) + circ(x2, y2, 7, GOLD)
    b += candle(260, 880, 1.2) + candle(1360, 880, 1.2)
    return b


# ---------------------------------------------------------------- 3. the child in the rye with the beetle (1.II p4)
def rye_beetle():
    b = sky("#5f86b8", "#a8bcd0", "#f0cfa0", 560)
    b += cloud(480, 170, 1.9, "#fff6ea", .95) + cloud(1180, 300, 1.0, "#f6dcc0", .8)
    b += sun(160, 520, 40, "#fff0c0", "#ffb860")
    b += hill(520, "#8a9a6a", 5, 18) + rect(0, 560, W, 340, "#c4a048")
    for i, (y0, y1, c) in enumerate(((560, 620, ("#d4ae56", "#c29a42")), (620, 720, ("#c29a42", "#b08a38")), (720, 820, ("#a8802e", "#c29a42")))):
        b += rye(40 + i, y0, y1, 220 + i * 60, c, (50 + i * 30, 90 + i * 40))
    b += alexei_child(930, 740, 1.45, -1, arm=[(-30, 40), (-60, 12)]) 
    b += rye(70, 740, 900, 260, ("#b88e3a", "#d8b45a", "#a8802e"), (140, 260))
    b += circ(742, 560, 5, "#8a4a1a") + path("M736 560 q6 -12 12 0", "none", "#d8c090", 2)
    b += glow(800, 560, 120, "#ffd890", .3)
    return b


# ---------------------------------------------------------------- 4. the tarantass on the road to town (1.III p2)
def tarantass_road():
    b = sky("#6a88b8", "#d8c4a8", "#f4d49a", 560)
    b += sun(1260, 440, 40, "#fff0c0", "#ffb860") + cloud(380, 150, 1.1, "#f8e4cc", .8)
    b += hill(400, "#7a8a60", 3, 26) + hill(480, "#9a9a5a", 9, 30)
    # the far slope with oak scrub and the robber
    b += path("M900 900 L900 440 C1100 420 1400 400 1700 440 L1700 900 Z", "#35502c")
    r = R(31)
    for _ in range(42):
        b += ell(r.uniform(920, 1600), r.uniform(460, 640), r.uniform(30, 56), r.uniform(20, 36), r.choice(["#2c4626", "#3a5a2e", "#26401f", "#44683a"]))
    b += peasant(1190, 600, .42, -1, arm=[(10, 40), (30, 20)]) + line(1220, 500, 1236, 478, "#2a1a10", 5)
    # road at the bottom of the hollow
    b += rect(0, 640, W, 260, "#4a5a36") + tufts(5, 650, 890, 50, "#6a7a44")
    b += path("M0 800 C300 760 620 770 900 760 C1100 756 1400 740 1600 730 L1600 800 C1400 810 1100 826 900 836 C620 846 300 860 0 880 Z", "#b49a6a")
    b += horse(560, 810, .78, 1, "#5a3a26") + horse(700, 810, .78, 1, "#3a2a22")
    b += tarantass(300, 830, .95)
    b += father(285, 760, .62, 1, sit=True, seat="#6a4a2c") if False else ""
    b += mother(310, 760, .55, 1, sit=True) + father(250, 760, .55, 1, sit=True) + alexei_child(370, 770, .56, 1)
    b += peasant(430, 770, .52, 1, sit=True)
    b += rooks(8, 5, 200, 800, 240, 340)
    return b


# ---------------------------------------------------------------- 5. the prison house at sunset (1.III p4)
def prison_house():
    b = sky("#3a3a6a", "#c0643a", "#f4b060", 600)
    b += sun(1400, 560, 58, "#ffd890", "#ff8a40")
    b += hill(560, "#4a4a58", 7, 14) + rect(0, 600, W, 300, "#5a4a3c")
    # yellow house with barred windows
    b += rect(240, 220, 980, 400, "#d0b04a") + rect(240, 220, 980, 24, "#a88a34") + path("M220 220 L730 140 L1240 220 Z", "#6a5040")
    for row in range(3):
        for col in range(11):
            wx, wy = 276 + col * 86, 270 + row * 100
            lit = (row, col) == (1, 8)
            b += rect(wx, wy, 44, 64, "#26222a") + (rect(wx + 4, wy + 6, 36, 52, "#a8643a") if lit else "")
            b += "".join(line(wx + 9 * k, wy, wx + 9 * k, wy + 64, "#0a080a", 3) for k in range(1, 5)) + line(wx, wy + 32, wx + 44, wy + 32, "#0a080a", 3)
    # the man in the window
    b += circ(276 + 8 * 86 + 22, 270 + 100 + 28, 12, "#c8a078") + rect(276 + 8 * 86 + 6, 270 + 100 + 38, 32, 22, "#8a8a8a", 4)
    # wall and gate
    b += rect(150, 560, 1160, 120, "#6a5a4a") + "".join(line(150, 560 + k * 20, 1310, 560 + k * 20, "#4a3c30", 2, op(.5)) for k in range(6))
    b += rect(560, 540, 160, 140, "#2c2a2e", 8) + line(640, 540, 640, 680, "#0a080a", 5) + rect(150, 550, 1160, 14, "#8a7a68")
    # the road and the tarantass leaving west (to the right, toward the sun)
    b += path("M0 760 C400 730 900 740 1600 700 L1600 780 C900 800 400 820 0 860 Z", "#a8885a")
    b += tarantass(1060, 780, .5, 1) + horse(1210, 780, .46, 1, "#4a2e22") + father(1040, 718, .34, 1, sit=True) + mother(1076, 718, .32, 1, sit=True)
    b += rooks(11, 6, 300, 1000, 80, 200)
    return b


# ---------------------------------------------------------------- 6. the father at the open window (1.IV p3)
def father_window():
    b = wall("#d8c8a0", "#c4b088", "#6a4a30", 640) + rug(780, 790, 560, "#8a4a3a")
    # window open onto a bright slope (right)
    b += window(1000, 160, 340, 380, ("#9cc4e8", "#e8f0f4"), rain=False, curtain="#e8dcc0", garden=True)
    b += glow(1170, 360, 520, "#fff0c0", .35)
    # guitar on the wall
    b += g(ell(0, -30, 54, 62, "#a0602c") + ell(0, -120, 40, 48, "#a0602c") + circ(0, -62, 20, "#2a1810") + rect(-9, -280, 18, 170, "#4a2e1c") + rect(-14, -310, 28, 40, "#4a2e1c") + line(0, -300, 0, -50, "#e8dcc0", 1), 320, 470, 1, 1, 'transform="rotate(10)"') if False else ""
    b += g(ell(0, -30, 54, 62, "#a0602c") + ell(0, -118, 40, 48, "#a0602c") + circ(0, -62, 20, "#2a1810") + rect(-9, -290, 18, 180, "#4a2e1c") + rect(-15, -318, 30, 38, "#4a2e1c"), 300, 560, 1)
    b += frame(480, 190, 160, 200, "#5a6a58")
    # table with a glass and a bottle by the window; the father in an armchair
    b += table(1060, 590, 200, 150, "#efe6d0") + rect(1032, 530, 24, 60, "#3a6a4a", 4) + path("M1080 560 L1104 560 L1100 592 L1084 592 Z", "#dff0f4")
    b += father(900, 790, 1.55, 1, sit=True, seat="#5a3a24", arm=[(24, 60), (80, 90)])
    b += alexei_child(1010, 790, 1.2, -1)
    b += lamp(560, 640, .6, "#c8a050", False) if False else ""
    b += rect(90, 330, 180, 330, '#e4e0d0', 6) + rect(90, 330, 180, 16, '#bcb8a8') + rect(150, 480, 60, 80, '#4a4a4a', 8)
    return b


# ---------------------------------------------------------------- 7. the autumn moon in the window (1.V p1)
def autumn_moon():
    b = rect(0, 0, W, H, "#1c2030") + wall("#2c3040", "#262a38", "#14161e", 650)
    # big uncurtained window with the moon over the empty yard
    b += rect(560, 80, 560, 500, "#14100c", 4) + vgrad(580, 100, 520, 460, "#1c2a4a", "#38486a", "#5a6a88")
    b += glow(900, 230, 260, "#dfe8f4", .5) + circ(900, 230, 54, "#eef2f6") + circ(884, 218, 8, "#d0d8e4", op(.7)) + circ(920, 246, 12, "#d0d8e4", op(.6))
    b += rect(580, 480, 520, 80, "#2a3a2e") + path("M580 480 C700 470 900 490 1100 478 L1100 500 L580 500 Z", "#34443a") + tree(640, 480, 170, "#10100c", ("#1c2a22", "#16221c"), 3)
    b += rect(580, 100, 520, 460, "none") + line(840, 100, 840, 560, "#14100c", 12) + line(580, 300, 1100, 300, "#14100c", 12) + rect(540, 574, 600, 22, "#241a14")
    b += glow(850, 640, 600, "#8aa0c8", .16)
    # the father's study: desk with a candle-less shape, the child awake in a cot
    b += bedc(300, 790, 1.2, 1, "#4a4a62", "#9a96a0") if False else ""
    b += g(rect(-170, -100, 340, 60, "#3a2a22", 6) + rect(-180, -160, 16, 160, "#3a2a22") + rect(164, -130, 16, 130, "#3a2a22") + rect(-160, -130, 320, 40, "#9a96a0", 10) + ell(-110, -142, 46, 18, "#c8c8d0"), 330, 800, 1.1)
    b += alexei_child(470, 800, 1.5, 1, col="#c8c8d8") + figure_shadow(470, 800, 40)
    b += rect(1180, 400, 260, 20, "#3a2a22") + rect(1190, 420, 20, 330, "#3a2a22") + rect(1410, 420, 20, 330, "#3a2a22") + rect(1230, 350, 70, 50, "#2a2630")
    return b


# ---------------------------------------------------------------- 8. the blizzard, the house buried in snow (1.V p2)
def snow_blizzard():
    b = sky("#8a98b0", "#c8d0dc", "#e8ecf2", 640)
    b += hill(560, "#e4e8f0", 5, 30) + rect(0, 600, W, 300, "#eef0f6")
    # the house half buried
    b += house(560, 720, 1.5, "#cfc4a8", "#b8bcc4", False)
    b += rect(280, 520, 110, 80, "#ffd27a") + rect(420, 520, 110, 80, "#ffd27a") + glow(400, 560, 200, "#ffc873", .5)
    for sx, sy, w in ((300, 760, 700), (540, 700, 380), (200, 640, 280)):
        b += path(f"M{sx-w/2} 900 C{sx-w/3} {sy-60} {sx+w/3} {sy-120} {sx+w/2} 900 Z", "#f8fafd") + path(f"M{sx-w/3} {sy-30} C{sx} {sy-80} {sx+w/4} {sy-90} {sx+w/3} {sy-40}", "none", "#d4dae6", 4)
    b += path("M780 900 C900 640 1100 620 1300 700 C1440 760 1560 740 1600 780 L1600 900 Z", "#f8fafd")
    for x in (1000, 1120):
        b += peasant(x, 760, .8, 1, coat="#6a5a46", arm=[(24, 40), (60, 90)]) + line(x + 40, 700, x + 90, 770, "#4a3220", 6) + path(f"M{x+80} 770 l30 -10 l8 22 l-34 6 Z", "#8a8a92")
    # wind streaks and snow
    r = R(9)
    for _ in range(70):
        x, y = r.uniform(0, W), r.uniform(0, 600)
        b += path(f"M{x:.0f} {y:.0f} q{r.uniform(40,90):.0f} {r.uniform(-8,8):.0f} {r.uniform(100,200):.0f} {r.uniform(-6,6):.0f}", "none", "#ffffff", 3, op(f"{r.uniform(.25,.6):.2f}"))
    b += "".join(circ(r.uniform(0, W), r.uniform(0, H), r.uniform(2, 5), "#fff", op(f"{r.uniform(.4,.85):.2f}")) for _ in range(120))
    return b


# ---------------------------------------------------------------- 9. the yard: the old stone trough, burdocks, the shepherd boy (1.V p4)
def trough_yard():
    b = sky("#7aa8d8", "#bcd4e8", "#f0ecd0", 420)
    b += cloud(1100, 120, 1.0, "#ffffff", .9) + cloud(300, 200, .7, "#ffffff", .8)
    b += rect(0, 400, W, 500, "#7aa044") + vgrad(0, 400, W, 500, "#8ab04c", "#5e8838")
    # farm buildings behind: the people's hut, the cattle yard fence
    b += rect(1000, 250, 460, 170, "#a8845a") + path("M980 255 L1230 160 L1480 255 Z", "#8a7448") + rect(1070, 300, 70, 70, "#2c3a4a") + rect(1180, 300, 60, 120, "#4a3220")
    b += "".join(rect(60 + i * 90, 340, 14, 100, "#7a5a34") for i in range(10)) + rect(50, 360, 900, 10, "#8a6a3c") + rect(50, 400, 900, 10, "#8a6a3c")
    b += "".join(burdock(x, y, s, i) for i, (x, y, s) in enumerate(((1080, 440, 1.3), (1180, 450, 1.0), (1320, 440, 1.2), (130, 460, .9))))
    b += tufts(3, 470, 880, 90, "#5a8a34")
    b += stone_trough(980, 700, 1.7)
    b += alexei_child(740, 790, 1.5, 1, col="#b84a42") + olga(1190, 800, 1.5, -1)
    b += figure_shadow(740, 790, 40) + figure_shadow(1190, 800, 40)
    # ragged shepherd boy chewing a crust
    b += child(1400, 800, 1.45, -1, "#8a7a62", "#6a4a2a") + figure_shadow(1400, 800, 40)
    b += goose(380, 640, 1.2) + goose(450, 660, 1.1, -1)
    return b


# ---------------------------------------------------------------- 10. the carriage shed: tarantass, grandfather's sleigh, swallows (1.VII p3)
def carriage_shed():
    b = rect(0, 0, W, H, "#2a1e16") + vgrad(0, 0, W, 640, "#3a2a1e", "#2a1e16")
    # beams
    b += "".join(rect(0, y, W, 24, "#1a120e") for y in (160, 340)) + "".join(rect(x, 0, 30, 700, "#1a120e") for x in (30, 770, 1560))
    # bright opening to the sky on the right
    b += vgrad(800, 60, 740, 640, "#88b8e8", "#cde0ee", "#f2e4c0") + glow(1200, 400, 500, "#fff0c0", .35)
    b += rect(800, 60, 6, 640, "#1a120e") + rect(1534, 60, 6, 640, "#1a120e")
    b += hill(620, "#7a9a58", 4, 14, 1600, 700)
    b += rect(0, 700, W, 200, "#3a2a1e") + tufts(12, 710, 880, 40, "#6a5a38")
    b += glow(1000, 760, 500, "#ffe0a0", .22)
    b += tarantass(1020, 800, 1.5, 1, "#3a4a5a")
    # grandfather's old closed sleigh-carriage on the left
    b += g(path("M-170 -130 L-170 -230 C-170 -330 170 -330 170 -230 L170 -130 Z", "#5a3a24") + rect(-130, -250, 90, 90, "#1c1812", 10) + path("M-190 -30 L190 -30 M-170 -30 C-210 -30 -220 -80 -190 -100", "none", "#2a1a10", 12) + circ(-120, -60, 26, "none", 'stroke="#2a1a10" stroke-width="7"') + circ(120, -60, 26, "none", 'stroke="#2a1a10" stroke-width="7"'), 330, 820, 1.55)
    b += father(1330, 800, .01) if False else ""
    b += alexei_child(1360, 800, 1.2, -1) + olga(1440, 806, 1.2, -1)
    # swallows & nests
    r = R(5)
    for _ in range(8):
        x, y = r.uniform(840, 1500), r.uniform(120, 460)
        b += path(f"M{x-20:.0f} {y:.0f} q10 -14 20 0 q10 -14 20 0", "none", "#121018", 5) + path(f"M{x:.0f} {y:.0f} l-4 14 l8 -3 Z", "#121018")
    b += "".join(path(f"M{x} 184 q16 28 32 0 Z", "#b8a888") for x in (860, 1010, 1260))
    return b


# ---------------------------------------------------------------- 11. the threshing barn and the way to the Sinkhole (1.VII p5)
def barn_sinkhole():
    b = sky("#58506a", "#a07a7a", "#e0b080", 560)
    b += sun(260, 500, 34, "#ffd890", "#ff9a50") + rooks(2, 8, 800, 1500, 100, 250)
    b += hill(470, "#5a5a58", 6, 20) + rect(0, 520, W, 380, "#6a5a3c") + vgrad(0, 520, W, 380, "#6a5a3a", "#3a2e22")
    b += rye(60, 560, 700, 140, ("#a89048", "#8a7a3c"), (60, 100))
    b += thatch_barn(560, 760, 1.5) + figure_shadow(560, 770, 400)
    # the sacred plaque inside is just a hint: a tiny pale square in the gloom
    b += rect(560, 560, 22, 28, "#c8b080", 2, op(.5))
    # the Sinkhole beyond: a dark ravine edge with tall weeds
    b += path("M1060 700 C1200 650 1300 690 1400 730 C1500 770 1560 760 1600 800 L1600 900 L1000 900 Z", "#1c1814")
    r = R(8)
    for _ in range(60):
        x, y = r.uniform(1040, 1600), r.uniform(700, 860)
        h = r.uniform(80, 220)
        b += path(f"M{x:.0f} {y:.0f} q{r.uniform(-10,10):.0f} {-h/2:.0f} {r.uniform(-24,24):.0f} {-h:.0f}", "none", r.choice(["#2c3a22", "#34452a", "#46562c"]), 4)
        b += ell(x, y - h, 5, 12, "#5a4a30")
    b += alexei_child(960, 810, .9, -1) + olga(1030, 820, .9, -1)
    b += path("M0 800 C300 780 700 800 1000 840", "none", "#d8c8a0", 2, op(.4))
    return b


# ---------------------------------------------------------------- 12. sunrise in the yard: herds out through the gate, the cherry orchard (1.VIII p2)
def morning_yard():
    b = sky("#7aa0d0", "#f4c890", "#fff0c8", 560)
    b += sun(520, 470, 54, "#fff6d0", "#ffc070") + cloud(1160, 150, .9, "#fff0dc", .85) + rooks(14, 6, 900, 1500, 120, 280)
    b += hill(450, "#8a9a60", 4, 22) + rect(0, 520, W, 380, "#8aa850") + vgrad(0, 520, W, 380, "#9ab458", "#5e8236")
    # cherry orchard (left) and the cattle yard gate (right)
    b += "".join(cherry_tree(x, 560, h, i + 3) for i, (x, h) in enumerate(((120, 280), (300, 240), (60, 210))))
    b += rect(1180, 280, 18, 300, "#5a3a24") + rect(1440, 280, 18, 300, "#5a3a24") + rect(1170, 270, 300, 24, "#5a3a24") + rect(1198, 400, 242, 10, "#7a5a34")
    b += house(1100, 470, .7, "#d8cca8", "#6a7a58") if False else ""
    b += tufts(9, 560, 880, 80, "#4e7a2c")
    # herd streaming out
    b += "".join(sheep(x, y, s, 1) for x, y, s in ((760, 760, 1.2), (850, 800, 1.3), (960, 740, 1.1), (1060, 790, 1.3), (900, 860, 1.4), (1020, 850, 1.3), (1150, 820, 1.3)))
    b += cow(1250, 690, 1.0, -1) + cow(1330, 760, 1.1, -1, "#efe6d2", "#4a3226") + figure_shadow(1280, 700, 100)
    b += horse(720, 640, .62, 1, "#5a3a26")
    b += peasant(1530, 890, .9, -1, arm=[(30, 40), (70, 70)]) + path("M1560 790 C1620 760 1640 840 1600 880", "none", "#4a3220", 4)
    # children running to the cherries
    b += alexei_child(300, 840, 1.5, -1, arm=[(-20, 40), (-34, 10)]) + olga(430, 850, 1.5, -1)
    b += figure_shadow(300, 840, 40) + figure_shadow(430, 850, 40)
    return b


ITEMS = [
 dict(name="e01_estate_fields", fn=estate_fields, part="1.I", para=1, alt="A small manor house among trees in the vast golden rye fields of central Russia at dawn, a child on the road.",
      focus=[[0.5,0.55],[0.44,0.7],[0.72,0.42]], fx=None, fig={"caption": "The estate among the fields", "caption_ru": "Усадьба среди полей"}, art_part=True),
 dict(name="e01_coat_of_arms", fn=coat_of_arms, part="1.I", para=7, alt="The family coat of arms: a helmet with ostrich plumes over a blue shield with a gold ring and three rapiers.",
      focus=[[0.5,0.5],[0.5,0.7],[0.5,0.25]], fx=None, fig=None, art_part=False),
 dict(name="e01_rye_beetle", fn=rye_beetle, part="1.II", para=4, alt="A small child stands alone in tall rye at sunset, watching a red beetle fly up into the sky beneath a great white cloud.",
      focus=[[0.5,0.5],[0.58,0.78],[0.3,0.2]], fx=None, fig={"caption": "Alone in the rye", "caption_ru": "Один во ржи"}, art_part=False),
 dict(name="e01_tarantass_road", fn=tarantass_road, part="1.III", para=2, alt="A tarantass with two horses crosses a hollow at evening; on the far slope among oak scrub a man with an axe is walking.",
      focus=[[0.5,0.7],[0.25,0.82],[0.75,0.62]], fx=None, fig=None, art_part=False),
 dict(name="e01_prison_house", fn=prison_house, part="1.III", para=4, alt="A huge yellow barred house behind a stone wall at sunset; a man in grey stands at one window, a tarantass drives away toward the sun.",
      focus=[[0.5,0.5],[0.58,0.4],[0.72,0.85]], fx=None, fig={"caption": "The yellow house with bars", "caption_ru": "Желтый дом с решетками"}, art_part=False),
 dict(name="e01_father_window", fn=father_window, part="1.IV", para=3, alt="The father sits at an open sunny window with a glass of fizzy water, the little boy on his knee; a guitar hangs on the wall.",
      focus=[[0.55,0.62],[0.2,0.62],[0.7,0.4]], fx=None, fig=None, art_part=False),
 dict(name="e01_autumn_moon", fn=autumn_moon, part="1.V", para=1, alt="At night a child sits up in a cot, looking at a pale autumn moon over the empty yard in the uncurtained window.",
      focus=[[0.5,0.45],[0.56,0.28],[0.25,0.8]], fx=None, fig=None, art_part=False),
 dict(name="e01_snow_blizzard", fn=snow_blizzard, part="1.V", para=2, alt="The manor half buried in huge snowdrifts after a blizzard, its windows glowing; workers dig with shovels.",
      focus=[[0.4,0.6],[0.25,0.6],[0.7,0.82]], fx="snow", fig={"caption": "Buried in snow", "caption_ru": "Занесенные снегом"}, art_part=False),
 dict(name="e01_trough_yard", fn=trough_yard, part="1.V", para=4, alt="Summer yard with an old stone trough and burdocks; two small children and a ragged shepherd boy play barefoot in the grass.",
      focus=[[0.5,0.65],[0.38,0.8],[0.78,0.82]], fx=None, fig=None, art_part=False),
 dict(name="e01_carriage_shed", fn=carriage_shed, part="1.VII", para=3, alt="Inside the carriage shed: a tarantass, grandfather's old closed carriage, swallows with mud nests; two children look in wonder.",
      focus=[[0.55,0.6],[0.65,0.7],[0.25,0.7]], fx=None, fig=None, art_part=False),
 dict(name="e01_barn_sinkhole", fn=barn_sinkhole, part="1.VII", para=5, alt="A great grey thatched threshing barn at dusk with a dark open gate; beyond it the weedy Sinkhole ravine, two children small before it.",
      focus=[[0.4,0.6],[0.35,0.7],[0.75,0.82]], fx=None, fig=None, art_part=False),
 dict(name="e01_morning_yard", fn=morning_yard, part="1.VIII", para=2, alt="Sunrise on the estate: sheep, cows and horses stream out of the gate, children run toward the cherry orchard.",
      focus=[[0.55,0.7],[0.2,0.6],[0.8,0.6]], fx=None, fig={"caption": "Morning in the yard", "caption_ru": "Утро на дворе"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_e01.json", "w"), ensure_ascii=False, indent=1)
    print(len(ITEMS), "pictures")

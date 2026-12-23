#!/usr/bin/env python3
"""Art group 03 of A Sportsman's Sketches: X Burmister, XI The Counting-House, XII Biryuk, XIII Two Landowners, XIV Lebedyan."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *

# ------------------------------------------------------------ recurring characters and local helpers
def sportsman(x, y, s=1.0, flip=1, arm=None, arm2=None, sit=False, seat=None, tilt=0):
    """Narrator: green shooting coat, cap, gun on the back, game bag."""
    b = man(0, 0, 1, 1, coat="#4a5e3a", trousers="#3a3426", hair=BROWN, style="short", moust=None, sit=sit, seat=seat, arm=arm, arm2=arm2, tilt=tilt)
    sh = (-100 if sit else -140) - 122
    b += path(f"M-30 {sh+20} L40 {sh+130}", "none", "#6a4a2a", 6)                                   # bag strap
    b += ell(-26, sh + 128 if not sit else sh + 120, 26, 22, "#8a6a3a")                              # game bag
    b += path(f"M-34 {sh+10} L-40 {sh-110}", "none", "#2a2420", 8) + path(f"M-34 {sh+10} L-30 {sh+60}", "none", "#6a4a2a", 10)  # gun barrel up behind
    hy = sh - 40
    b += path(f"M-20 {hy-22} C-10 {hy-52} 24 {hy-52} 34 {hy-20} L38 {hy-12} L-22 {hy-14} Z", "#3a3a2a")  # cap
    return g(b, x, y, s, flip)

def dog(x, y, s=1.0, flip=1, col="#8a4a24"):
    b = ell(0, -48, 52, 22, col) + path("M-48 -56 C-70 -70 -74 -86 -66 -96", "none", col, 9)
    for a in (-34, -16, 22, 40):
        b += path(f"M{a} -40 L{a+2} 0", "none", col, 9)
    b += ell(54, -66, 20, 16, col) + path("M60 -60 L84 -56 L82 -50 L62 -50 Z", col) + ell(46, -62, 8, 20, "#5a2a14") + circ(64, -70, 3, INK) + circ(84, -57, 4, INK)
    return g(b, x, y, s, flip)

def sky(top, mid, bot, h=620): return vgrad(0, 0, W, h, top, mid, bot)

def cap_on_hand(): return ""

def kneeler(x, y, s=1.0, flip=1, coat="#8a7a62", trousers="#7a6a56", hair="#8a8a86", beard=None):
    """Peasant on his knees bowing, cap in outstretched hands (faces right)."""
    b = ell(0, 0, 80, 12, "#00000030")
    b += limb("M-70 -14 L10 -14", trousers, 26) + ell(-76, -14, 14, 10, "#3a2a20")
    b += limb("M10 -14 L14 -90", trousers, 36)
    b += limb("M14 -96 L66 -196", coat, 56)
    b += head(80, -228, hair, "short", beard, None, 18)
    b += limb("M60 -186 L118 -150 L150 -112", coat, 22) + hand(152, -110) + ell(160, -104, 22, 8, "#4a3a2a")
    return g(b, x, y, s, flip)

def thatch_roof(x, y, w, h, col="#a8884a"):
    return path(f"M{x-w/2-30} {y} L{x-w/2+40} {y-h} L{x+w/2-40} {y-h} L{x+w/2+30} {y} Z", col) + "".join(line(x - w/2 + i*(w/12) - 10, y - 4, x - w/2 + i*(w/12) + 20, y - h + 6, "#7a6234", 3, op(.5)) for i in range(13))

def izba(x, y, s=1.0, wall_="#8a6a44", lit=False):
    b = rect(-120, -110, 240, 110, wall_) + thatch_roof(0, -108, 240, 70) + rect(-30, -84, 44, 40, "#ffc873" if lit else "#3a3a44") + rect(60, -80, 36, 80, "#3a2a1e")
    b += "".join(line(-120, -110 + i * 22, 120, -110 + i * 22, "#00000030", 2) for i in range(1, 5))
    return g(b, x, y, s)

def pine(x, base, h, col="#1d2c24"):
    b = rect(x - 8, base - h * .3, 16, h * .3, "#1a1410")
    for i in range(5):
        wdt = h * (.34 - i * .05); yy = base - h * .22 - i * h * .17
        b += path(f"M{x-wdt:.0f} {yy:.0f} L{x:.0f} {yy-h*.3:.0f} L{x+wdt:.0f} {yy:.0f} Z", col)
    return b

def birch(x, base, h, seed=1, leaf=("#6a8a3a", "#7a9a44", "#5a7a34")):
    r = R(seed)
    b = path(f"M{x-8} {base} L{x-5} {base-h*.8:.0f} L{x+5} {base-h*.8:.0f} L{x+8} {base} Z", "#e8e4da")
    for _ in range(7):
        yy = base - r.uniform(.1, .7) * h
        b += rect(x - 7, yy, 14, 5, "#2a2420")
    for _ in range(16):
        b += ell(x + r.uniform(-.2, .2) * h, base - h * .85 + r.uniform(-.14, .14) * h, r.uniform(.05, .1) * h, r.uniform(.04, .07) * h, r.choice(leaf))
    return b

def cloud(x, y, s, col="#e9e2d2", o=.9):
    return g(ell(0, 0, 150, 34, col) + ell(-60, -26, 80, 38, col) + ell(30, -40, 90, 46, col) + ell(90, -14, 70, 30, col), x, y, s, 1, op(o))

def abacus(x, y, s=1.0):
    b = rect(-70, -50, 140, 100, "#2a1a10", 4) + rect(-60, -40, 120, 80, "#8a6a40")
    for i in range(5):
        b += line(-60, -28 + i * 18, 60, -28 + i * 18, "#2a1a10", 2)
        for k in range(5):
            b += ell(-48 + k * 22 + (i % 3) * 8, -28 + i * 18, 9, 7, "#e9e2d0")
    return g(b, x, y, s)

def ledger(x, y, s=1.0):
    return g(path("M-60 0 L-70 -14 L0 -22 L70 -14 L60 0 Z", "#6a2a2a") + path("M-56 -4 L-4 -14 L-4 -22 L-62 -14 Z M4 -14 L56 -4 L62 -14 L4 -22 Z", "#f1ead6"), x, y, s)

def wagon(x, y, s=1.0, flip=1, body="#8a6a3a", load="#c9a24a"):
    b = ""
    for wx in (-60, 60):
        b += circ(wx, -34, 34, "none", 'stroke="#2a1a10" stroke-width="7"') + circ(wx, -34, 5, "#2a1a10") + line(wx - 34, -34, wx + 34, -34, "#2a1a10", 3) + line(wx, -68, wx, 0, "#2a1a10", 3)
    b += path("M-90 -52 L-80 -96 L90 -96 L100 -52 Z", body) + ell(0, -100, 80, 22, load)
    return g(b, x, y, s, flip)

def stall_tent(x, y, w, col1="#b8483a", col2="#efe6d2"):
    b = rect(x - w/2 + 6, y - 90, 8, 90, "#3a2a1e") + rect(x + w/2 - 14, y - 90, 8, 90, "#3a2a1e")
    n = 6; sw = w / n
    for i in range(n):
        b += path(f"M{x-w/2+i*sw:.0f} {y-90} L{x-w/2+(i+1)*sw:.0f} {y-90} L{x-w/2+(i+1)*sw-6:.0f} {y-60} L{x-w/2+i*sw+6:.0f} {y-60} Z", col1 if i % 2 == 0 else col2)
    return b

def crowd(seed, n, x0, x1, y0, y1, s0=.28, s1=.4):
    r = R(seed); b = ""
    pts = sorted(((r.uniform(x0, x1), r.uniform(y0, y1)) for _ in range(n)), key=lambda p: p[1])
    for px, py in pts:
        sc = s0 + (s1 - s0) * (py - y0) / max(1, y1 - y0)
        coat = r.choice(["#7a5a44", "#4a5a7a", "#8a3a3a", "#5a6a4a", "#a89870", "#3a3a4a", "#c8b890"])
        if r.random() < .25:
            b += woman(px, py, sc, r.choice([1, -1]), dress=r.choice(["#b8483a", "#4f6f9c", "#d8c8a0", "#6a8a4a"]), hair=r.choice([FAIR, BROWN]), style="scarf")
        else:
            b += man(px, py, sc, r.choice([1, -1]), coat=coat, trousers="#2a2420", hair=r.choice([BROWN, DARK, "#a08a60"]), style="short")
    return b

# ------------------------------------------------------------ X. Burmister
def s10_dining():
    b = wall("#c9b88f", "#bba97c", "#5a3a28", 640)
    b += window(110, 120, 300, 330, ("#bcd4e8", "#f0e6c8"), rain=False, seed=4, curtain="#3f5a44")
    b += window(1190, 130, 260, 300, ("#bcd4e8", "#f0e6c8"), rain=False, seed=9, curtain="#3f5a44")
    b += frame(660, 90, 190, 240, "#6a7a60") + frame(900, 110, 170, 210, "#7a6a50")
    b += rug(800, 800, 620)
    # the big steward at the door on the left, the pale valet
    b += man(250, 840, .98, 1, coat="#1e1a22", trousers="#14101a", hair="#14101a", style="short", wide=1.5, arm=[(20, 70), (40, 110)])
    b += man(510, 830, .98, 1, coat="#7a2a30", trousers="#2a2024", hair=BROWN, style="short", tilt=-8, arm=[(14, 70), (34, 40)], arm2=[(-4, 66), (30, 62)])
    b += rect(528, 560, 56, 16, "#f4efe2", 4)  # napkin on the arm
    # table and the diners
    b += sportsman(870, 830, 1.0, 1, sit=True, seat="#5a3a24", arm=[(20, 70), (60, 98)])
    b += man(1240, 830, 1.0, -1, coat="#2e3a5a", trousers="#2a2630", hair="#2a1c14", moust="#2a1c14", style="short", sit=True, seat="#5a3a24", arm=[(20, 68), (70, 92)])
    b += table(1040, 690, 560, 150, "#f1ead6")
    b += plate(900, 690, "#b8602c", .9) + plate(1180, 694, "#c89048", .9) + cup(1040, 686, 1.0) + g(rect(-12, -64, 24, 64, "#2a5a3a", 6) + rect(-5, -90, 10, 28, "#2a5a3a"), 1090, 688, 1.0)
    b += glow(1040, 600, 520, "#ffe8b0", .22)
    return b

def s10_antip():
    b = sky("#a8c4d8", "#e8dcc0", "#f2e8d0", 560) + cloud(300, 130, 1.0) + cloud(1200, 180, .8, o=.7)
    b += hill(470, "#8a9a62", 11, 22) + hill(520, "#76884f", 12, 18)
    b += rect(0, 540, W, 360, "#8a7a4e") + vgrad(0, 540, W, 360, "#8a7a4e", "#5a4a30") + tufts(3, 600, 880, 40, "#6a7a3a")
    # barn with thatch and the open door
    b += rect(980, 330, 520, 230, "#7a5a38") + thatch_roof(1240, 340, 520, 140, "#b0904c") + rect(1180, 400, 130, 160, "#1e1612") + "".join(line(980, 360 + i * 24, 1500, 360 + i * 24, "#00000030", 2) for i in range(1, 9))
    b += izba(230, 560, 1.1, "#8a6a44")
    b += ell(560, 800, 190, 36, "#6a5a42") + ell(560, 800, 170, 28, "#7a8a8c") + ell(500, 794, 60, 8, "#aab6b8", op(.6))
    # the kneeling old man and his son
    b += kneeler(470, 810, 1.15, 1, "#8a7a62", "#7a6a56", "#c8c4b8", ("#c8c4b8", 70))
    b += kneeler(700, 830, 1.0, 1, "#7a6a52", "#6a5a46", "#6a4a2a")
    # bystander peasants at the barn
    b += man(1020, 600, .7, 1, coat="#8a8268", trousers="#5a4a36", hair=BROWN, style="short") + man(1100, 590, .66, -1, coat="#7a6a58", trousers="#5a4a36", hair="#9a8a60", style="short")
    # Sofron, grey and stout; Penochkin; the sportsman
    b += man(1220, 870, 1.06, -1, coat="#3a4a6a", trousers="#2a2a34", hair="#c8c4b8", style="short", wide=1.3, arm=[(20, 70), (36, 54)])
    b += man(960, 880, 1.15, -1, coat="#4a3a52", trousers="#2a2630", hair="#2a1c14", moust="#2a1c14", style="short", arm=[(16, 68), (40, 40)], arm2=[(-10, 64), (20, 100)])
    b += sportsman(1390, 860, 1.0, -1) + dog(1490, 880, .8, -1)
    return b

# ------------------------------------------------------------ XI. The counting-house
def s11_peas():
    b = sky("#6a727c", "#8a929a", "#a8aeb0", 520) + cloud(400, 120, 1.2, "#7a828c", .9) + cloud(1100, 170, 1.4, "#848c96", .9)
    b += hill(430, "#5a6a4a", 3, 20) + hill(470, "#4a5a3c", 5, 18)
    b += "".join(birch(x, 500, h, i) for i, (x, h) in enumerate(((140, 220), (260, 180), (1380, 240), (1500, 200))))
    b += rect(0, 500, W, 400, "#6f7a3c") + vgrad(0, 500, W, 400, "#7a8a3a", "#4e5a28")
    r = R(8)
    for k in range(9):
        yy = 560 + k * 38
        b += path(f"M-20 {yy} Q400 {yy-14} 800 {yy} T1620 {yy}", "none", "#8a9a44" if k % 2 else "#5a6a2c", 18, op(.6))
    for _ in range(90):
        px, py = r.uniform(0, W), r.uniform(560, 880)
        b += ell(px, py, r.uniform(10, 26), r.uniform(5, 12), r.choice(["#9aaa4a", "#aab852", "#7a8a38", "#c9b86a"]))
    # the old watchman, crouched on the ground chewing
    b += ell(900, 820, 150, 20, "#00000030")
    b += man(900, 810, 1.05, -1, coat="#7a6a54", trousers="#5a4a38", hair="#c8c4b8", moust="#d8d4c8", style="short", sit=True, arm=[(14, 60), (30, 90)])
    b += rect(840, 680, 40, 22, "#c9a870", 6)  # bread
    b += rect(1010, 670, 12, 140, "#5a4a30")  # staff
    # the sportsman bending to him, dog beside
    b += sportsman(560, 850, 1.1, 1, arm=[(30, 60), (80, 90)], tilt=6) + dog(430, 880, .9, 1)
    b += rain(5, 220, .5, "#dce4ee")
    return b

def s11_bargain():
    b = rect(0, 0, W, 640, "#8e7a58") + "".join(rect(x, 0, 6, 640, "#6a5a40", 0, op(.5)) for x in range(0, W, 80))
    b += vgrad(0, 640, W, 260, "#4a3424", "#22160e")
    b += window(1150, 140, 280, 300, ("#7d8794", "#a9b0b8"), rain=True, seed=7, curtain=None, garden=False)
    # icon corner with a little lamp
    b += rect(150, 130, 130, 170, "#c79a4a", 6) + rect(162, 142, 106, 146, "#6a3a2a") + circ(215, 200, 24, "#e4b89a") + lamp(215, 360, .35, "#c8603c", True) + line(215, 300, 215, 330, "#2a1a10", 3)
    # desk with ledger and abacus, the big clerk seated behind, seen half from the back
    b += rect(560, 540, 600, 40, "#5a3a24") + rect(580, 580, 30, 260, "#4a2e1c") + rect(1100, 580, 30, 260, "#4a2e1c")
    b += man(980, 800, 1.05, -1, coat="#6a5a3a", trousers="#2a2420", hair="#2a1c14", style="short", wide=1.45, sit=True, seat="#3a2a1e", arm=[(-30, 70), (-80, 96)])
    b += rect(560, 530, 600, 24, "#7a5030") + ledger(660, 534, 1.2) + abacus(790, 520, .8) + g(rect(-10, -34, 20, 34, "#2a1a10") + line(0, -34, 8, -80, "#e9e2d0", 4), 1070, 534, 1)
    # the merchant on the left: thin, in a long blue coat, cap held in two fingers
    b += man(430, 860, 1.1, 1, coat="#2f3a5a", trousers="#1e1a22", hair="#3a2a1c", beard=("#3a2a1c", 40), style="short", tilt=-6, arm=[(20, 70), (44, 62)], arm2=[(-6, 66), (14, 100)], tall=1.02)
    b += ell(486, 640, 22, 8, "#2a2420") + circ(478, 628, 4, "#e4b89a")
    # standing clerk with the book in the back
    b += man(1320, 700, .55, -1, coat="#5a5a6a", trousers="#2a2630", hair=BROWN, style="short")
    b += glow(1000, 520, 480, "#ffd89a", .18)
    # the planks of the partition in the foreground (we are peeking through the crack)
    b += rect(0, 0, 180, H, "#2a1c12") + rect(210, 0, 70, H, "#2a1c12") + line(180, 0, 180, H, "#4a3424", 4) + line(210, 0, 210, H, "#4a3424", 4)
    b += rect(1500, 0, 100, H, "#2a1c12") + "".join(path(f"M{x} 0 L{x+6} {H}", "none", "#00000050", 3) for x in (70, 340))
    return b

# ------------------------------------------------------------ XII. Biryuk
def s12_storm():
    b = vgrad(0, 0, W, 900, "#0e1218", "#1e2a30", "#0c100e")
    b += glow(1040, 160, 520, "#d8e8ff", .5)
    b += path("M1040 0 L1000 150 L1060 170 L980 330 L1050 345 L960 520", "none", "#f8fbff", 9) + path("M1040 0 L1000 150 L1060 170 L980 330 L1050 345 L960 520", "none", "#bcd4ff", 22, op(.35))
    b += hill(430, "#16221e", 4, 30)
    for i, x in enumerate(range(-20, 1700, 120)):
        b += pine(x + (i % 3) * 20, 560 + (i % 2) * 30, 330 + (i * 37) % 120, "#142420")
    b += path("M-40 900 L-40 700 C300 640 800 600 1100 560 C1300 540 1500 540 1660 548 L1660 900 Z", "#2a2418") + path("M-40 780 C400 700 900 640 1660 620", "none", "#4a4030", 30, op(.4))
    for k in range(7):
        b += ell(300 + k * 190, 800 + (k % 3) * 20, 110, 12, "#5a6a78", op(.35))
    b += "".join(pine(x, 900, 480, "#0c1612") for x in (60, 1540))
    # Biryuk on the road, lit by the lightning: tall, in a dark coat, gun on his shoulder
    b += man(1130, 700, .78, -1, coat="#4a3a2a", trousers="#2a2018", hair="#1c141a", beard=("#1c141a", 56), style="short", tall=1.12, wide=1.1, arm=[(20, 60), (38, 40)])
    b += path("M1100 440 L1160 560", "none", "#2a2420", 7)
    b += glow(1120, 520, 160, "#bcd4ff", .25)
    # the droshky: the mare, the little cart, the sportsman hunched in it
    b += horse(520, 840, .92, 1, "#4a3426")
    b += g(circ(0, -52, 52, "none", 'stroke="#1a1410" stroke-width="8"') + circ(0, -52, 6, "#1a1410") + "".join(line(0, -52, 52 * math.cos(a * math.pi / 3), -52 + 52 * math.sin(a * math.pi / 3), "#1a1410", 3) for a in range(6)), 250, 850, 1.0)
    b += path("M110 -150 L250 -150 L230 -98 L130 -98 Z", "#3a2a1e") if False else ""
    b += path("M170 810 L420 800", "none", "#1a1410", 7) + path("M190 740 L320 742 L330 790 L190 796 Z", "#3a2a1e") + line(320, 760, 450, 770, "#1a1410", 6)
    b += sportsman(272, 770, .72, 1, sit=True, tilt=8)
    b += path("M214 574 C250 540 330 540 360 586 L330 600 L226 600 Z", "#2a3a2a")  # leather apron over the head
    b += dog(150, 880, .6, -1, "#3a2a1e") if False else ""
    b += rain(2, 650, .55, "#b8c8d8") + rain(3, 300, .35, "#e8f0ff")
    return b

# ------------------------------------------------------------ XIII. Two landowners
def s13_pair():
    b = sky("#a8cce4", "#d8e6ea", "#f4eed8", 520) + cloud(260, 120, 1.0) + cloud(1300, 100, .8, o=.7)
    b += hill(450, "#8aa266", 21, 22) + rect(0, 520, W, 380, "#7a9a4a") + vgrad(0, 520, W, 380, "#86a252", "#4f6a30")
    b += house(1050, 560, 1.5, "#e0c88a", "#8a3a2a") + "".join(rect(850 + i * 56, 360, 14, 124, "#f2ead6") for i in range(8)) if False else house(1060, 540, 1.4, "#e2cc8e", "#8a3a2a")
    b += tree(260, 600, 360, "#3a2a1e", ("#4a7a3a", "#5a8a44", "#3d6a34"), 3) + tree(1450, 590, 320, "#3a2a1e", ("#4a7a3a", "#5a8a44", "#3d6a34"), 6)
    b += path("M300 900 C500 760 800 640 980 600 L1100 600 C900 680 760 800 700 900 Z", "#c9b38a") + tufts(7, 700, 880, 36, "#5f7a38")
    # the tall, stooped general with a ribbon, a cane; the little round Mardary
    b += man(560, 840, 1.2, 1, coat="#2e3a2e", trousers="#2a2a2e", hair="#c8c4b8", moust="#c8c4b8", style="short", tall=1.12, chain=True, arm=[(24, 74), (74, 130)])
    b += line(640, 600, 650, 840, "#3a2a1e", 8)
    b += man(980, 850, .88, -1, coat="#9a7a56", trousers="#5a4a38", hair=BROWN, style="bald", wide=1.55, arm=[(20, 66), (40, 54)], tall=.95)
    b += dog(1180, 880, .6, -1, "#3a2a1e")
    return b

def s13_balcony():
    b = sky("#f0b878", "#f6d8a0", "#f6e8c8", 560) + glow(300, 400, 400, "#ffd890", .6) + circ(300, 420, 56, "#fff0c0")
    b += hill(480, "#6a7a4a", 31, 20)
    b += "".join(tree(x, 590, h, "#3a2a1e", ("#4a6a34", "#5a7a3e", "#3d5a2c"), i) for i, (x, h) in enumerate(((120, 260), (420, 300), (760, 250), (1100, 280), (1420, 270))))
    b += rect(0, 570, W, 120, "#58783a") + tufts(9, 580, 680, 30, "#486a2c")
    # hens and the girl scolded by the housekeeper, in the garden
    for hx, hy, fl in ((1130, 650, 1), (1210, 668, -1), (1050, 660, 1)):
        b += g(ell(0, -22, 22, 16, "#8a5a38" if hx != 1210 else "#efe6d2") + circ(18 * fl, -36, 9, "#efe6d2") + path("M24 -38 l10 4 l-10 2 Z", "#e08a30") + line(-4, -6, -4, 0, "#e08a30", 3) + line(8, -6, 8, 0, "#e08a30", 3), hx, hy, 1.3, fl)
    b += child(1300, 700, 1.0, -1, col="#b8483a", hair=BROWN) + woman(1400, 710, .46, -1, dress="#4a5a7a", hair="#3a2a1c", style="scarf", arm=[(-20, 40), (-34, 20)])
    # balcony: floor, rail, posts
    b += rect(0, 700, W, 200, "#6a4a2e") + "".join(line(0, 740 + i * 40, W, 740 + i * 40, "#00000030", 3) for i in range(5))
    b += rect(0, 690, W, 22, "#8a6a40") + rect(0, 590, W, 16, "#8a6a40")
    b += "".join(rect(x, 600, 14, 92, "#7a5a38") for x in range(10, W, 70))
    # table with the samovar and tea, Mardary pointing down at the garden, the sportsman
    b += man(520, 860, 1.0, 1, coat="#9a7a56", trousers="#5a4a38", hair=BROWN, style="bald", wide=1.5, sit=True, seat="#5a3a24", arm=[(30, 64), (96, 22)])
    b += sportsman(1010, 860, 1.0, -1, sit=True, seat="#5a3a24", arm=[(20, 70), (50, 96)])
    b += table(770, 700, 360, 170, "#efe6d0") + samovar(790, 692, .9) + cup(670, 696, .9) + cup(890, 700, .9)
    b += glow(790, 640, 330, "#ffd890", .25)
    return b

# ------------------------------------------------------------ XIV. Lebedyan
def s14_fair():
    b = sky("#8cb4d4", "#d8dccb", "#f2e6c4", 480) + cloud(300, 110, 1.1) + cloud(1200, 150, .9, o=.8)
    # church with a green dome and a gold cross in the distance, low roofs
    b += rect(700, 270, 120, 190, "#f2ead8") + path("M690 270 L760 190 L830 270 Z", "#3f7a5a") + circ(760, 172, 24, "#d9b04a") + line(760, 148, 760, 112, "#d9b04a", 5) + line(746, 126, 774, 126, "#d9b04a", 4)
    b += rect(560, 330, 150, 130, "#f2ead8") + path("M548 330 L635 280 L722 330 Z", "#8a3a2a") + rect(820, 340, 160, 120, "#e8dcc0") + path("M808 340 L900 290 L992 340 Z", "#8a3a2a")
    b += rect(0, 440, W, 460, "#c9a870") + vgrad(0, 440, W, 460, "#d6b67c", "#8a6a40")
    b += glow(800, 560, 700, "#ffe8b0", .3)
    # rows of wagons and tent stalls, back to front, with horses of every kind
    for k, (x, c) in enumerate(((120, "#6a3c24"), (380, "#2a2a30"), (640, "#b8905a"), (1160, "#7a7a80"), (1440, "#4a3426"))):
        b += horse(x, 580, .36, 1 if k % 2 == 0 else -1, c)
    b += stall_tent(320, 560, 180) + stall_tent(1260, 560, 200, "#3a6a8a", "#efe6d2")
    b += crowd(4, 22, 40, 1560, 520, 640, .2, .26)
    for k, x in enumerate((90, 300, 520, 1080, 1360, 1520)):
        b += wagon(x, 700 + (k % 2) * 16, .62, 1 if k % 2 else -1, "#8a6a3a", "#c9a24a")
    for k, (x, c) in enumerate(((220, "#6a3c24"), (700, "#c8b48a"), (940, "#3a2a2a"), (1240, "#8a5a34"))):
        b += horse(x, 760 + (k % 2) * 30, .6, 1 if k % 2 == 0 else -1, c)
    b += crowd(7, 12, 80, 1520, 760, 880, .42, .56)
    b += tufts(2, 780, 890, 20, "#9a8a52")
    # dust haze
    b += ell(800, 640, 900, 80, "#f2e6c4", op(.25))
    return b

def s14_yard():
    b = sky("#a8c8e0", "#e4e0c8", "#f0e6c8", 430)
    b += rect(0, 430, W, 470, "#d2b884") + vgrad(0, 430, W, 470, "#d8bc86", "#a8885a") + tufts(5, 700, 880, 20, "#8a7a42")
    # stable block with open doors, plank fence
    b += rect(960, 240, 560, 330, "#9a7a52") + path("M930 250 L1010 170 L1470 170 L1550 250 Z", "#6a4a32") + rect(1020, 330, 130, 240, "#2a1c14") + rect(1320, 330, 130, 240, "#2a1c14")
    b += "".join(line(960, 280 + i * 28, 1520, 280 + i * 28, "#00000030", 2) for i in range(1, 10))
    b += ell(1085, 520, 36, 30, "#c9b890") + ell(1380, 500, 26, 36, "#efe6d2") + path("M1366 470 l-6 -22 M1394 470 l6 -22", "none", "#efe6d2", 5) + path("M1380 540 q10 24 0 40", "none", "#c8c4b8", 6)  # goat in the doorway
    b += rect(0, 540, W, 20, "#8a6a40") + "".join(rect(x, 500, 14, 100, "#7a5a38") for x in range(0, 900, 90)) + rect(0, 520, 900, 12, "#8a6a40")
    b += g(rect(-40, -60, 80, 60, "#7a5a38", 6) + rect(-44, -66, 88, 10, "#5a4228"), 1250, 640, 1.2)  # bench
    # three white lap dogs
    for dx, dy in ((880, 790), (960, 812), (1030, 780)):
        b += g(ell(0, -22, 28, 18, "#f4efe2") + circ(26, -34, 13, "#f4efe2") + path("M28 -48 l6 -12 l4 14 Z", "#e4dccc") + circ(30, -34, 2.5, INK) + line(-14, -4, -14, 0, "#e4dccc", 5) + line(14, -4, 14, 0, "#e4dccc", 5), dx, dy, 1.0)
    # Sokol the black Dutch stallion, led by Petya, the dealer and the sportsman looking on
    b += horse(1010, 850, 1.1, 1, "#16161c")
    b += man(1290, 860, .98, -1, coat="#9a4a38", trousers="#2a2420", hair="#2a1c14", style="short", arm=[(-10, 70), (-60, 20)])
    b += man(640, 860, 1.06, 1, coat="#3a4a6a", trousers="#2a2a34", hair=BROWN, beard=("#5a3a24", 52), style="short", arm=[(20, 70), (60, 40)], wide=1.15)
    b += sportsman(380, 870, 1.02, 1, arm=[(20, 70), (40, 96)]) + dog(240, 890, .7, 1)
    return b

ITEMS = [
 dict(name="s10_dining_hall", fn=s10_dining, part="X", para=1, alt="In a bright dining room the landowner and the hunter breakfast at a table; a pale valet stands waiting, a heavy steward waits at the door.",
      focus=[[0.62,0.6],[0.33,0.62],[0.15,0.62]], fx=None, fig=None, art_part=True),
 dict(name="s10_antip_kneeling", fn=s10_antip, part="X", para=50, alt="Two peasants kneel in the mud before the barn; the landowner, the stout grey bailiff and the hunter stand over them.",
      focus=[[0.35,0.88],[0.62,0.85],[0.74,0.65]], fx=None, fig={"caption": "Antip and his son kneel", "caption_ru": "Антип с сыном на коленях"}, art_part=False),
 dict(name="s11_pea_watchman", fn=s11_peas, part="XI", para=1, alt="In autumn rain, a hunter with a dog bends over a very old, deaf watchman sitting in a pea field with his bread.",
      focus=[[0.57,0.88],[0.35,0.88],[0.5,0.3]], fx="rain", fig=None, art_part=True),
 dict(name="s11_bargaining", fn=s11_bargain, part="XI", para=112, alt="Through a crack in the partition: a thin merchant in a long coat bargains across a desk with the fat head clerk, who holds an abacus.",
      focus=[[0.35,0.7],[0.6,0.62],[0.8,0.25]], fx=None, fig={"caption": "Bargaining in the office", "caption_ru": "Торг в конторе"}, art_part=False),
 dict(name="s12_storm_forest", fn=s12_storm, part="XII", para=1, alt="Night storm in a dark forest; in a flash of lightning a tall forester with a gun stands on the road before a hunter huddled in his droshky.",
      focus=[[0.7,0.62],[0.64,0.15],[0.25,0.85]], fx="rain", fig=None, art_part=True),
 dict(name="s13_two_landowners", fn=s13_pair, part="XIII", para=1, alt="On a summer lawn before a manor stand the tall stooped general with his ribbon and cane and the small, round, bald old landowner.",
      focus=[[0.35,0.7],[0.62,0.78],[0.68,0.4]], fx=None, fig=None, art_part=True),
 dict(name="s13_balcony_tea", fn=s13_balcony, part="XIII", para=16, alt="At sunset on a balcony over an orchard, the round old landowner points angrily at hens and a scolded girl below, while the hunter has tea.",
      focus=[[0.45,0.8],[0.8,0.78],[0.18,0.45]], fx=None, fig={"caption": "Tea on the balcony", "caption_ru": "Чай на балконе"}, art_part=False),
 dict(name="s14_horse_fair", fn=s14_fair, part="XIV", para=1, alt="The great horse fair at Lebedyan: rows of carts, horses of every kind, stalls and crowds in the dust before a church with a green dome.",
      focus=[[0.5,0.75],[0.48,0.4],[0.2,0.78]], fx=None, fig=None, art_part=True),
 dict(name="s14_dealer_yard", fn=s14_yard, part="XIV", para=65, alt="In the dealer's sandy yard a boy leads out a black stallion; the bearded dealer and the hunter watch, white lap dogs and a goat nearby.",
      focus=[[0.65,0.65],[0.4,0.7],[0.82,0.5]], fx=None, fig={"caption": "The dealer shows his horses", "caption_ru": "Барышник показывает лошадей"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_03.json", "w"), ensure_ascii=False, indent=1)
    print(len(ITEMS), "pictures")

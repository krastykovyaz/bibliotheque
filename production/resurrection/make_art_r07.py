#!/usr/bin/env python3
"""Pictures r07 for Resurrection: 2.XXXVII - 3.XI (police yard, barred train, rain from the train, convoy road, night village, officer's room, political cell)."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *


# ---------------------------------------------------------------- local helpers
def sky(top, mid, bot, h=620):
    return vgrad(0, 0, W, h, top, mid, bot)

def cloud(x, y, s, col="#fbf3e4", o=.95):
    return g(ell(0, 0, 150, 34, col) + ell(-60, -26, 80, 38, col) + ell(30, -40, 90, 46, col) + ell(90, -14, 70, 30, col), x, y, s, 1, op(o))

def shadow(x, y, rx):
    return ell(x, y, rx, rx * .12, "#000", op(.3))

def prisoner(x, y, s=.4, flip=1, coat="#8a8a86", hair="#3a2a20"):
    return man(x, y, s, flip, coat=coat, trousers="#6c6c68", hair=hair, style="short")

def soldier(x, y, s=.4, flip=1):
    b = man(0, 0, 1, 1, coat="#5a6a50", trousers="#3a4438", hair="#4a3020", style="short")
    b += line(46, -40, 50, -420, "#2a2a2a", 7) + line(50, -420, 50, -440, "#b8b8c0", 4)
    return g(b, x, y, s, flip)

def kat(x, y, s=.4, flip=1, coat="#8a7a62"):
    return woman(x, y, s, flip, dress=coat, hair="#f2efe8", style="scarf")

def palisade(x0, x1, y, h, col="#7a6a50", dark="#3a3024"):
    b = ""
    for i, x in enumerate(range(int(x0), int(x1), 26)):
        hh = h + (i * 7 % 13) - 6
        b += path(f"M{x} {y} L{x} {y-hh} L{x+11} {y-hh-18} L{x+22} {y-hh} L{x+22} {y} Z", col if i % 2 else "#85755a") + line(x + 22, y - hh, x + 22, y, dark, 2)
    return b

def lantern(x, y, s=1.0, col="#ffb050"):
    return glow(x, y - 70 * s, 200 * s, col, .8) + g(rect(-3, -140, 6, 140, "#2a2018") + rect(-16, -170, 32, 36, "#3a2a1c") + rect(-10, -164, 20, 24, "#ffe08a"), x, y, s)

def train_wheels(x, y, n=2, s=1):
    return "".join(circ(x + k * 90 * s, y, 26 * s, "#1a1618") + circ(x + k * 90 * s, y, 9 * s, "#6a6a6a") for k in range(n))


# ---------------------------------------------------------------- 1. police yard
def police_yard():
    b = sky("#8f949a", "#b9b6a8", "#d4c9a8", 560)
    b += hill(520, "#9a9a8a", 3, 12)
    # yellow police building
    b += rect(560, 160, 900, 440, "#d6b25a") + rect(540, 140, 940, 36, "#a8862f") + rect(560, 580, 900, 24, "#8a7a5a")
    for i in range(7):
        for r in range(2):
            b += rect(600 + i * 125, 220 + r * 170, 66, 100, "#3a4450") + rect(596 + i * 125, 214 + r * 170, 74, 10, "#a8862f")
            b += line(633 + i * 125, 220 + r * 170, 633 + i * 125, 320 + r * 170, "#d6b25a", 3)
    # entrance with steps
    b += rect(1100, 360, 150, 240, "#7a5a34") + path("M1090 360 L1175 310 L1260 360 Z", "#a8862f") + rect(1060, 590, 230, 14, "#8a8a84") + rect(1080, 604, 190, 14, "#7a7a76")
    # watchtower of firemen
    b += rect(70, 120, 140, 480, "#a4543c") + path("M60 120 L140 40 L220 120 Z", "#6a2e22") + rect(116, 180, 48, 70, "#2a3038") + rect(100, 300, 80, 120, "#7a3a2a")
    b += rect(0, 600, W, 300, "#7c7468")
    r = R(4)
    for _ in range(260):
        x, y = r.uniform(0, W), r.uniform(610, 890)
        b += ell(x, y, r.uniform(10, 22), 5, r.choice(["#6a6258", "#8c8478", "#746c60"]), op(.55))
    # fireman washing a cart
    b += shadow(330, 760, 150) + rect(180, 600, 300, 20, "#2a2420") + rect(190, 620, 280, 100, "#2a2a2e", 6) + rect(200, 590, 260, 12, "#4a3a2a")
    b += circ(230, 730, 34, "#1a1618") + circ(430, 730, 34, "#1a1618") + circ(230, 730, 10, "#6a6a6a") + circ(430, 730, 10, "#6a6a6a")
    b += man(540, 780, .52, -1, coat="#6a7a8a", trousers="#2a2a3a", hair="#8a5a30", arm=[(30, 40), (70, 80)], arm2=[(30, 50), (80, 70)])
    b += path("M606 640 Q630 700 590 740", "none", "#9ec4e0", 5, op(.7))
    b += man(110, 800, .5, 1, coat="#6a7a8a", trousers="#2a2a3a", hair="#3a2a20")
    # droshky with the still body under a grey cloth
    dx, dy = 880, 790
    b += shadow(dx + 20, dy, 190)
    b += circ(dx - 90, dy - 44, 44, "none", 'stroke="#1a1410" stroke-width="9"') + circ(dx + 110, dy - 50, 50, "none", 'stroke="#1a1410" stroke-width="9"')
    b += circ(dx - 90, dy - 44, 8, "#1a1410") + circ(dx + 110, dy - 50, 8, "#1a1410")
    b += path(f"M{dx-170} {dy-100} L{dx+180} {dy-100} L{dx+160} {dy-72} L{dx-150} {dy-72} Z", "#2a2a30")
    b += path(f"M{dx-120} {dy-102} C{dx-110} {dy-150} {dx+40} {dy-156} {dx+150} {dy-108} L{dx+150} {dy-100} L{dx-120} {dy-100} Z", "#a8a8a4")
    b += path(f"M{dx-130} {dy-100} L{dx-100} {dy-80} L{dx-60} {dy-108}", "none", "#8a8a86", 3)
    b += ell(dx + 156, dy - 106, 22, 9, "#3a3a3a")
    b += man(dx - 250, dy + 6, .5, 1, coat="#3a3a50", trousers="#222230", hair="#4a3a28", arm=[(10, 50), (30, 70)])
    # watchman with a cap at the gate, Nekhludov in dark coat
    b += man(1010, 802, .55, -1, coat="#2b2a3a", trousers="#201d28", hair=BROWN, beard=("#4a3020", 52), moust="#4a3020")
    b += man(1330, 800, .5, -1, coat="#4a5a6a", trousers="#2a2a3a", hair="#5a3a24")
    b += man(1410, 806, .5, -1, coat="#4a5a6a", trousers="#2a2a3a", hair="#3a2a20")
    b += rain(7, 40, .2)
    return b


# ---------------------------------------------------------------- 2. barred train at the station
def barred_train():
    b = sky("#d89a58", "#e8b878", "#f4d49a", 560)
    b += glow(1250, 300, 520, "#ffd890", .6) + circ(1250, 300, 70, "#fff0c0")
    b += hill(470, "#a8885a", 5, 14)
    b += rect(0, 520, W, 380, "#7a6a58")
    # station roof on the left
    b += rect(0, 90, 560, 24, "#4a3a30") + path("M-20 100 L580 100 L520 150 L-20 150 Z", "#6a3a2a")
    for x in (60, 300, 520):
        b += rect(x, 120, 22, 410, "#3a2c24")
    b += rect(0, 500, 600, 26, "#9a8a76") + rect(0, 520, 600, 10, "#4a3a2a")
    # train: long green carriages, windows with bars
    for k, x0 in enumerate((130, 780)):
        w = 650
        b += rect(x0, 330, w, 200, "#3f5a44", 6) + rect(x0, 330, w, 22, "#2a3c2e") + rect(x0 - 6, 518, w + 12, 30, "#2a2420")
        b += train_wheels(x0 + 70, 560, 6, 1.0) if False else ""
        for i in range(5):
            wx = x0 + 34 + i * 122
            b += rect(wx, 380, 84, 80, "#2a2e34") + rect(wx - 6, 374, 96, 8, "#1e2a22")
            # faces: grey blurs
            fx = wx + 20 + (i * 17 % 40)
            if (i + k) % 2 == 0:
                b += circ(fx, 428, 15, "#c8a68a") + path(f"M{fx-20} 460 Q{fx} 436 {fx+20} 460 Z", "#8a8a86")
            for j in range(5):
                b += line(wx + 6 + j * 18, 380, wx + 6 + j * 18, 460, "#7a7a7a", 4)
        b += rect(x0 + 8, 540, w - 16, 10, "#1a1618")
    # Katusha at the barred window of third car (white kerchief)
    wx = 780 + 34 + 2 * 122
    b += rect(wx + 4, 384, 76, 72, "#2a2e34") + circ(wx + 42, 424, 17, "#e8d4c0") + path(f"M{wx+20} 420 C{wx+20} 396 {wx+64} 396 {wx+64} 420 L{wx+66} 440 L{wx+58} 430 L{wx+26} 430 L{wx+18} 440 Z", "#f2efe8")
    for j in range(5):
        b += line(wx + 10 + j * 16, 384, wx + 10 + j * 16, 456, "#8a8a8a", 4)
    # wheels
    for x in range(160, 1400, 130):
        b += circ(x, 580, 24, "#1a1618") + circ(x, 580, 8, "#6a6a6a")
    b += rect(0, 592, W, 8, "#3a3028")
    # platform foreground
    b += rect(0, 620, W, 280, "#8a7a68")
    b += "".join(line(x, 620, x - 160 + (x - 800) * .25, 900, "#6a5a48", 3, op(.5)) for x in range(0, 1700, 140))
    # soldiers with rifles pacing, Nekhludov looking up at the window
    b += shadow(1130, 820, 70) + soldier(1130, 820, .55, 1)
    b += shadow(1450, 840, 70) + soldier(1450, 840, .55, -1)
    b += shadow(760, 860, 80) + man(760, 860, .6, 1, coat="#2b2a3a", trousers="#201d28", hair=BROWN, beard=("#3a2818", 50), moust="#3a2818", tall=1.05, arm=[(20, 50), (40, 20)])
    b += shadow(300, 800, 60) + man(300, 800, .45, 1, coat="#3a3a4a", trousers="#222230", hair="#2a2018")
    b += rect(980, 700, 90, 56, "#5a4030", 4) + rect(990, 690, 70, 12, "#7a5a40", 3) + rect(1010, 760, 16, 20, "#2a1a14")
    return b


# ---------------------------------------------------------------- 3. rain over the fields seen from the carriage
def rain_from_train():
    b = vgrad(0, 0, W, 560, "#3e4a5e", "#7a8498", "#c9b99a")
    # dark cloud left, sun breaking at right
    b += ell(380, 130, 560, 150, "#2a3244") + ell(180, 210, 360, 110, "#2f384c") + ell(620, 230, 420, 90, "#38425a")
    b += glow(1240, 220, 520, "#ffe0a0", .75) + circ(1240, 220, 46, "#fff2c8")
    b += cloud(1120, 140, 1.0, "#dcd0c0", .75) + cloud(1400, 120, .8, "#e8dcc6", .8)
    # rain curtain over the left
    r = R(11)
    for _ in range(170):
        x = r.uniform(0, 780); y = r.uniform(180, 560)
        b += line(x, y, x - 22, y + r.uniform(60, 120), "#cfd8e6", 2, op(f"{r.uniform(.25,.6):.2f}"))
    b += hill(470, "#5e7a4a", 2, 16) + hill(520, "#4a6a3a", 6, 14)
    # rainbow arc faint
    for k, c in enumerate(("#d86a5a", "#e8b05a", "#a8c860", "#6aa8d0")):
        b += path("M820 520 C900 150 1260 150 1460 520", "none", c, 12, op(".35") + f' transform="translate(0 {k*14})"')
    b += rect(0, 520, W, 380, "#587a40")
    # fields & orchard, wet shine
    r = R(14)
    for i in range(9):
        y = 540 + i * 36
        b += path(f"M0 {y} Q800 {y-20+i*3} 1600 {y+6}", "none", ["#6a8a46", "#7a9a52", "#8aa65a"][i % 3], 30, op(.7))
    b += tree(300, 600, 150, leaf=("#3f5a34", "#4e6a3a", "#33482c"), seed=3) + tree(470, 590, 120, seed=5) + tree(1050, 600, 140, seed=7)
    b += house(700, 600, .5, wall_="#c9b890", roof="#5a4a3a") + rect(0, 600, W, 6, "#00000025")
    # foreground: carriage window frame (dark), Nekhludov seated in profile at left
    frame_path = "M0 0 H1600 V900 H0 Z M120 90 H1480 V690 H120 Z"
    b += f'<path d="{frame_path}" fill="#2a1c14" fill-rule="evenodd"/>'
    b += rect(104, 74, 1392, 16, "#4a3020") + rect(104, 690, 1392, 22, "#5a3a24") + rect(740, 90, 22, 600, "#2a1c14")
    b += rect(0, 712, W, 188, "#3a2418") + rect(0, 712, W, 10, "#6a4a2a")
    # bench and passengers (silhouettes)
    b += man(330, 900, .95, 1, coat="#2b2a3a", trousers="#201d28", hair=BROWN, beard=("#3a2818", 50), moust="#3a2818", sit=True, arm=[(20, 70), (60, 80)], seat="#4a2e1c")
    b += woman(1240, 900, .9, -1, dress="#6a5a4a", hair="#4a3a2a", style="scarf", sit=True, seat="#4a2e1c")
    b += man(1440, 900, .85, -1, coat="#4a4a3a", trousers="#2a2a2a", hair="#3a3a3a", beard=("#6a5a48", 70), style="short", sit=True, seat="#4a2e1c")
    b += glow(130, 90, 260, "#ffe0a0", .2)
    return b


# ---------------------------------------------------------------- 4. opener of Part Three: the convoy in autumn rain
def convoy_road():
    b = vgrad(0, 0, W, 560, "#7c8590", "#a4aab0", "#c2c0b6")
    b += cloud(300, 150, 1.5, "#8e949c", .8) + cloud(1100, 100, 1.8, "#979da4", .8) + cloud(1450, 220, 1.0, "#a2a8ae", .7)
    # snow-rain streaks
    r = R(21)
    for _ in range(140):
        x, y = r.uniform(0, W), r.uniform(0, 600)
        b += line(x, y, x - 30, y + 30, "#dfe5ea", 2, op(f"{r.uniform(.15,.4):.2f}"))
    b += hill(450, "#7a7a66", 4, 18) + hill(500, "#6a6a52", 8, 14)
    # distant birch/larch line
    for x in range(40, 1600, 90):
        b += line(x, 500, x, 440 - (x * 7 % 40), "#e8e4d8", 5) + ell(x, 430 - (x * 7 % 40), 22, 40, ["#b8903a", "#a88030", "#c8a040"][x // 90 % 3], op(.8))
    b += rect(0, 500, W, 400, "#6a604a")
    # road winding from front-left to far right
    b += path("M-100 900 C300 760 700 700 1000 620 C1250 560 1500 540 1700 530 L1700 580 C1500 600 1250 620 1050 690 C760 780 400 880 300 900 Z", "#8a7a5c")
    b += path("M-100 880 C300 745 700 690 1000 610 C1250 550 1500 530 1700 520", "none", "#5a4a34", 5, op(.6))
    # puddles
    for (x, y, rx) in ((420, 800, 90), (900, 700, 60), (1250, 600, 40)):
        b += ell(x, y, rx, rx * .16, "#b8c0c8", op(.7))
    # column of prisoners receding
    pts = [(1180, 600), (1130, 610), (1075, 622), (1015, 636), (950, 652), (880, 670), (810, 690), (740, 712), (668, 735), (595, 758), (520, 782)]
    for i, (x, y) in enumerate(pts):
        s = .15 + (i * .018)
        b += prisoner(x, y, s, 1, coat=["#8a8a86", "#7a7a76", "#96948a"][i % 3])
        if i % 3 == 0:
            b += prisoner(x + 30 * s * 4, y + 6, s, 1)
    # soldiers along the column and carts
    b += soldier(1050, 650, .2, 1) + soldier(740, 720, .27, -1) + soldier(430, 800, .33, 1)
    # cart with baggage and the sick
    cx, cy = 300, 870
    b += shadow(cx, cy, 160)
    b += circ(cx - 60, cy - 40, 40, "none", 'stroke="#2a1a10" stroke-width="8"') + circ(cx + 90, cy - 40, 40, "none", 'stroke="#2a1a10" stroke-width="8"')
    b += rect(cx - 150, cy - 96, 300, 38, "#6a4a2c", 4) + ell(cx - 20, cy - 130, 90, 34, "#8a7a62") + ell(cx + 80, cy - 120, 50, 26, "#7a6a4a")
    b += horse(cx + 280, cy - 10, .35, -1, col="#5a3a24") if False else ""
    # palisade of the stage yard, left foreground, with gate
    b += palisade(0, 520, 640, 150) + rect(520, 440, 30, 220, "#5a4a30") + path("M0 640 L520 640 L520 650 L0 650 Z", "#3a3024")
    # women traders sheltered by the north wall with wares
    for k in range(4):
        x = 90 + k * 120
        b += kat(x, 700, .42, 1, coat=["#6a5a4a", "#7a6a52", "#5a4a3c", "#8a7a62"][k]) if False else woman(x, 706, .42, 1, dress=["#6a5a4a", "#7a6a52", "#5a4a3c", "#8a7a62"][k], hair="#c8b8a0", style="scarf", sit=True)
        b += rect(x - 36, 674, 80, 22, "#d8c8a0", 4) + ell(x + 4, 672, 26, 8, "#e8d8b0")
    # Katyusha and Maria Pavlovna in short sheepskin and kerchiefs, foreground
    b += shadow(1330, 880, 70) + woman(1330, 880, .62, -1, dress="#8a7a5c", hair="#f2efe8", style="scarf", arm=[(14, 60), (40, 60)])
    b += shadow(1450, 890, 70) + woman(1450, 890, .66, -1, dress="#6a6a5c", hair="#e8e0d4", style="scarf", arm=[(14, 60), (30, 90)])
    b += rain(33, 60, .25)
    return b


# ---------------------------------------------------------------- 5. night village, fog and the red lights of the stage
def night_village():
    b = vgrad(0, 0, W, 900, "#16202e", "#2a3446", "#3e4658")
    b += glow(1250, 160, 330, "#cfd8e6", .15)
    # church silhouette left
    b += rect(70, 330, 180, 330, "#202a38") + path("M60 330 L160 230 L260 330 Z", "#1a2230") + rect(142, 160, 36, 90, "#202a38") + path("M130 164 L160 100 L190 164 Z", "#1a2230") + circ(160, 96, 7, "#c8a850")
    b += rect(130, 400, 60, 100, "#1a2230") + ell(160, 400, 30, 20, "#1a2230")
    # huts along the long street, lit windows
    huts = [(300, 620, 1.0), (560, 640, 1.15), (860, 660, 1.0)]
    for (x, y, s) in huts:
        bb = rect(-110, -150, 220, 150, "#2a2420") + path("M-130 -146 L0 -230 L130 -146 Z", "#14161e") + rect(-60, -110, 42, 46, "#ffc060") + rect(24, -110, 42, 46, "#ffb04a") + line(-39, -110, -39, -64, "#2a2420", 4) + line(45, -110, 45, -64, "#2a2420", 4)
        b += glow(x - 40 * s, y - 80 * s, 120 * s, "#ffb04a", .5) + g(bb, x, y, s)
    b += rect(0, 660, W, 240, "#262a2a")
    b += path("M-100 900 L1700 900 L1700 740 L-100 740 Z", "#2e302e", "", 0, op(.9))
    for x in (260, 760):
        b += lantern(x, 700, .5, "#ffd090")
    # stage palisade and lanterns, far right in fog, red spots
    b += rect(1050, 440, 560, 360, "#14181e") + palisade(1050, 1600, 700, 150, "#2a2a30", "#14181e")
    for (x, y) in ((1220, 560), (1420, 540), (1560, 580)):
        b += glow(x, y, 160, "#ff6a3a", .75) + circ(x, y, 18, "#ffb070")
    b += rect(1000, 700, 600, 200, "#2e302e")
    # fog layers over everything
    b += rect(0, 540, W, 360, "#8a96a4", "", op(.20)) if False else ""
    b += ell(900, 640, 900, 50, "#aab4c0", op(.18)) + ell(1300, 700, 500, 40, "#aab4c0", op(.22)) + ell(300, 760, 700, 40, "#aab4c0", op(.15))
    # Nekhludov and the broad-shouldered lad with lantern on the street
    b += shadow(1040, 880, 80) + man(1040, 880, .85, 1, coat="#2b2a3a", trousers="#201d28", hair=BROWN, beard=("#3a2818", 54), moust="#3a2818", tall=1.05)
    b += shadow(1170, 888, 90) + man(1170, 888, .9, 1, coat="#6a5a3a", trousers="#3a3426", hair="#5a4020", wide=1.35, arm=[(16, 60), (70, 40)])
    b += lantern(1300, 840, .4, "#ffd070")
    b += ell(1100, 820, 700, 60, "#aab4c0", op(.12))
    b += rain(41, 80, .22, "#c8d4e0")
    return b


# ---------------------------------------------------------------- 6. officer's room
def officer_room():
    b = wall("#7a5a3a", "#6a4a2c", "#3a251c", 680)
    # dark wooden wall planks, small window to the night
    b += window(1130, 170, 260, 300, sky=("#10151e", "#1e2838"), rain=False, curtain=None, garden=False)
    b += circ(1260, 250, 30, "#e8e6d8", op(.8))
    # stove corner
    b += rect(60, 150, 200, 530, "#c8bda8") + rect(60, 150, 200, 20, "#a89c84") + rect(110, 420, 100, 120, "#2a1a14") + circ(160, 480, 36, "#ffa040", op(.6))
    # hanging lamp
    b += line(700, 0, 700, 170, "#2a1a14", 4) + glow(700, 230, 520, "#ffc873", .6) + path("M650 170 L750 170 L790 240 L610 240 Z", "#c8a850") + ell(700, 244, 60, 10, "#fff0c0")
    # table with remains of dinner, two bottles
    b += table(760, 580, 760, 220, "#c8c0a4")
    b += plate(620, 590, "#a8643a", 1.0) + plate(930, 598, "#7a4a2a", .9) + cup(1040, 580, 1.0)
    for x, col in ((780, "#2a5a38"), (840, "#6a3a1c")):
        b += rect(x - 14, 480, 28, 100, col, 6) + rect(x - 6, 450, 12, 40, col) + rect(x - 8, 446, 16, 8, "#e8d8b0")
    b += samovar(1480, 640, .9) + rect(1360, 640, 220, 14, "#4a3020")
    # officer: stout, red face, moustache, sitting at the table with open tunic
    b += shadow(560, 840, 120) + man(520, 840, 1.05, 1, coat="#4a5440", trousers="#2a2a3a", hair="#4a3020", moust="#2a1a10", sit=True, arm=[(30, 70), (90, 40)], seat="#4a2e1c", wide=1.25, shirt="#d8d0bc")
    # soldier at the samovar (back right) and Nekhludov standing with cap in hand
    b += shadow(1330, 840, 80) + soldier(1340, 840, .8, -1)
    b += shadow(1000, 860, 90) + man(1000, 870, 1.0, -1, coat="#2b2a3a", trousers="#201d28", hair=BROWN, beard=("#3a2818", 54), moust="#3a2818", tall=1.05, arm=[(18, 56), (28, 100)])
    b += rect(0, 870, W, 30, "#00000040")
    return b


# ---------------------------------------------------------------- 7. the political cell with the stove
def political_cell():
    b = rect(0, 0, W, 640, "#6a5a48") + "".join(rect(x, 0, 18, 640, "#5a4a38", 0, op(.7)) for x in range(20, W, 120))
    b += vgrad(0, 640, W, 260, "#3a2a1c", "#1a100c")
    b += "".join(line(x, 640, x - 120 + (x - 800) * .3, 900, "#000", 3, op(.3)) for x in range(-200, 1900, 150))
    # high barred window, grey dusk
    b += rect(1120, 90, 240, 170, "#232a34") + vgrad(1130, 100, 220, 150, "#8a95a6", "#4a5466")
    for j in range(5):
        b += line(1150 + j * 44, 100, 1150 + j * 44, 250, "#14161c", 7)
    b += rect(1110, 80, 260, 14, "#2a1a14") + rect(1110, 254, 260, 14, "#2a1a14")
    b += glow(1240, 175, 280, "#a8b4c8", .2)
    # bunk platforms (nary) along the left and right walls, with bundles and a coat
    b += rect(0, 470, 540, 22, "#8a6a40") + rect(0, 492, 540, 150, "#5a4228") + rect(24, 440, 190, 30, "#a8a094") + rect(260, 424, 160, 46, "#6a5a4a", 8)
    b += rect(1250, 500, 350, 22, "#8a6a40") + rect(1250, 522, 350, 120, "#5a4228") + ell(1400, 490, 80, 20, "#7a6a50") + rect(1470, 460, 100, 40, "#9a8a70", 6)
    for x in (30, 500):
        b += rect(x, 520, 20, 120, "#3a2818")
    # stove (brick) with open door glowing
    b += rect(620, 380, 300, 260, "#a8503c") + "".join(line(620, y, 920, y, "#6a2e22", 3) for y in range(410, 640, 30)) + rect(610, 360, 320, 28, "#7a3a2a")
    b += rect(700, 500, 130, 110, "#1a0e0c") + glow(765, 560, 280, "#ff9a3a", .75) + rect(710, 540, 110, 60, "#ff8a30", 0, op(.8)) + ell(765, 560, 40, 30, "#ffd070", op(.8))
    b += rect(850, 220, 40, 150, "#4a4a4a")
    # Simonson crouched at the stove in a rubber jacket, rooted in his theory; Nekhludov at the door left
    b += shadow(560, 820, 140) + man(560, 830, .98, 1, coat="#4a5a5a", trousers="#2a2a30", hair="#2a2018", sit=True, arm=[(30, 80), (96, 60)], seat=None, moust="#3a2818", beard=("#3a2818", 50))
    b += shadow(1220, 880, 120) + man(1220, 880, 1.05, -1, coat="#2b2a3a", trousers="#201d28", hair=BROWN, beard=("#3a2818", 56), moust="#3a2818", tall=1.05, arm=[(14, 56), (30, 100)])
    # in the second doorway, bent figure with a broom (a prisoner woman)
    b += rect(960, 250, 150, 390, "#1e1814") + glow(1035, 450, 220, "#ffc873", .25)
    b += woman(1035, 640, .62, 1, dress="#7a6a5a", hair="#4a3a2a", style="bun", arm=[(30, 70), (60, 120)], tilt=10)
    b += line(1075, 540, 1090, 640, "#6a4a2c", 4)
    return b


ITEMS = [
 dict(name="r07_police_yard", fn=police_yard, part="2.XXXVII", para=1, alt="A rainy police station yard: a droshky with a body under a grey cloth, firemen washing a cart, a man in a dark coat waiting.",
      fig={"caption": "The police yard", "caption_ru": "Двор полицейской части"}, art_part=False),
 dict(name="r07_barred_train", fn=barred_train, part="2.XXXVIII", para=1, alt="A station platform at sunset: a long green train with barred windows, a woman in a white kerchief at one, soldiers and a man in a dark coat.",
      fig={"caption": "The barred carriages", "caption_ru": "Вагоны с решетками"}, art_part=False),
 dict(name="r07_rain_from_train", fn=rain_from_train, part="2.XL", para=3, alt="Seen through a train window: a storm cloud pouring over green fields while the sun breaks through, a rainbow rising; a man sits by the window.",
      fig={"caption": "Rain over the fields", "caption_ru": "Ливень над полями"}, art_part=False),
 dict(name="r07_convoy_road", fn=convoy_road, part="3.I", para=1, alt="A long column of grey prisoners and soldiers moves along a wet autumn road past a palisaded stage yard; two women in kerchiefs in the foreground.",
      fig=None, art_part=True),
 dict(name="r07_night_village", fn=night_village, part="3.VII", para=4, alt="A foggy Siberian village at night: lit windows, a church, and two men walking toward the red lanterns of the halting station.",
      fig={"caption": "To the halting station", "caption_ru": "К полуэтапу"}, art_part=False),
 dict(name="r07_officer_room", fn=officer_room, part="3.VIII", para=5, alt="A convoy officer sits at a table with dinner remains and two bottles under a hanging lamp, a soldier at the samovar, Nekhludov standing.",
      fig={"caption": "The officer's room", "caption_ru": "Комната офицера"}, art_part=False),
 dict(name="r07_political_cell", fn=political_cell, part="3.XI", para=1, alt="The cell of the political prisoners: bunks, a barred window, a brick stove with glowing fire and a man crouching at it, Nekhludov at the door.",
      fig={"caption": "The political prisoners' cell", "caption_ru": "Камера политических"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_r07.json", "w"), ensure_ascii=False, indent=1)
    print(len(ITEMS), "pictures")

"""Dark Avenues, illustrator 2: stories VII-XIV (Rusya, The Beauty, The Simpleton, Antigone, Smaragd, The Guest, Wolves, Visiting Cards)."""
import math
from cast import *
from artlib import _id

def fog(y, h, col="#aab8c0", o=.5, x=0, w=W):
    i = _id()
    return (f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{col}" stop-opacity="0"/><stop offset=".5" stop-color="{col}" stop-opacity="{o}"/>'
            f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></linearGradient></defs>' + rect(x, y, w, h, f"url(#{i})"))

def hgl(x, y, w, h, col, o=.5):
    """horizontal gradient fading to the right edge / soft light shaft base"""
    i = _id()
    return (f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{col}" stop-opacity="{o}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></linearGradient></defs>' + rect(x, y, w, h, f"url(#{i})"))

def shaft(pts, col="#ffe6a0", o=.35):
    """light shaft polygon fading from first edge to the last"""
    i = _id()
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    d = "M" + " L".join(f"{x} {y}" for x, y in pts) + " Z"
    return (f'<defs><linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="{pts[0][0]}" y1="{pts[0][1]}" x2="{pts[2][0]}" y2="{pts[2][1]}"><stop offset="0" stop-color="{col}" stop-opacity="{o}"/>'
            f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></linearGradient></defs>' + path(d, f"url(#{i})"))

def sil(x, y, s=1.0, col="#17151a", hat=None, flip=1, sack=False, skirt=False):
    """a crowd silhouette, feet at y"""
    b = path("M-22 0 L-18 -110 C-18 -140 18 -140 18 -110 L22 0 Z" if not skirt else "M-30 0 L-14 -120 C-14 -140 14 -140 14 -120 L30 0 Z", col)
    b += circ(0, -158, 15, col)
    if hat == "cap": b += path("M-16 -166 L16 -166 L22 -160 L-16 -158 Z", col)
    if hat == "scarf": b += path("M-17 -150 C-18 -182 18 -182 17 -150 L20 -128 L-20 -128 Z", col)
    if sack: b += ell(-26, -80, 22, 32, col)
    return g(b, x, y, s, flip)

def cloud(x, y, s=1.0, col="#fff", o=.9, seed=1):
    r = R(seed)
    b = "".join(ell(r.uniform(-90, 90), r.uniform(-18, 14), r.uniform(40, 80), r.uniform(20, 38), col) for _ in range(7))
    return g(b, x, y, s, 1, op(o))

def cap_white(cx, cy):
    return path(f"M{cx-26} {cy-8} C{cx-26} {cy-34} {cx+22} {cy-36} {cx+26} {cy-10} L{cx+44} {cy-4} L{cx+24} {cy} L{cx-26} {cy} Z", "#f2eee2") + rect(cx - 27, cy - 6, 52, 6, "#c8c2b0")

# ---------------------------------------------------------------------------- VII Rusya
def p07a():
    b = vgrad(0, 0, W, 560, "#0c1228", "#22345a", "#6f8296", "#d9c88e")
    b += glow(800, 545, 760, "#f0e0a0", .38) + stars(3, 50, 280)
    b += hill(505, "#141c22", 11, 16) + hill(540, "#0a0f12", 12, 10)
    b += "".join(path(f"M{x} 560 l10 -{h} l10 {h} Z", "#070b0e") for x, h in ((60, 70), (110, 50), (700, 60), (770, 80), (1180, 56), (1250, 76), (1470, 62)))
    b += fog(520, 90, "#c8c8a0", .25)
    b += vgrad(0, 560, W, 340, "#1c2226", "#0a0c0e")
    # station house (left)
    b += rect(40, 400, 400, 250, "#5a4030") + path("M20 402 L240 330 L460 402 Z", "#2a1c18") + rect(40, 640, 400, 18, "#3a2a22")
    for k, wx in enumerate((80, 170, 260, 350)):
        b += glow(wx + 26, 500, 90, "#ffc873", .45) + rect(wx, 450, 52, 78, "#ffcf70") + line(wx + 26, 450, wx + 26, 528, "#3a2418", 4) + line(wx, 489, wx + 52, 489, "#3a2418", 4)
    b += rect(206, 560, 56, 90, "#2a1810")
    # train, second track
    b += rect(470, 650, 1160, 16, "#0c0c0e")
    for k in range(3):
        x0 = 470 + k * 380
        b += rect(x0, 395, 366, 255, "#1c3a30", 10) + rect(x0 - 4, 380, 374, 24, "#0e1e1a", 6) + rect(x0, 600, 366, 14, "#14261f")
        for j in range(5):
            wx = x0 + 22 + j * 68
            lowered = (k == 1 and j == 2)
            b += rect(wx, 440, 52, 88, "#0a0c0e" if lowered else "#ffd070", 4)
            if not lowered: b += rect(wx, 440, 52, 22, "#d8a850", 4) + glow(wx + 26, 484, 70, "#ffc873", .25)
        b += "".join(circ(x0 + dx, 650, 16, "#0a0a0c") for dx in (50, 90, 276, 316))
        b += rect(x0 + 356, 600, 14, 30, "#0a0a0c")
    # lowered window: a pale face and an arm
    b += ell(470 + 380 + 22 + 68 * 2 + 26, 470, 15, 19, "#d8b08a") + path("M1054 520 C1048 492 1100 492 1096 520 Z", "#2a2a36")
    # platform
    b += vgrad(0, 665, W, 235, "#47433a", "#1c1a18") + rect(0, 660, W, 10, "#8a8678", 0, op(.6))
    b += shaft([(500, 530), (700, 530), (900, 900), (300, 900)], "#ffd890", .1)
    b += "".join(line(0, y, W, y + (y - 760) * .02, "#26252a", 4) for y in (810, 870))
    # lamp post
    b += rect(1280, 380, 8, 290, "#101214") + rect(1260, 360, 48, 26, "#e8c070") + glow(1284, 376, 160, "#ffd890", .55)
    # conductor with a red lantern
    b += glow(560, 480, 160, "#ff3020", .5)
    b += man(530, 790, 1.15, 1, coat="#232830", hair="#2a1c18", style="short", beard=("#2a1c18", 28), arm=[(26, 58), (44, 70)])
    b += path("M560 520 l30 0 l-4 44 l-22 0 Z", "#7a1a14") + rect(556, 506, 38, 8, "#101010") + glow(575, 548, 90, "#ff3828", .8) + rect(566, 530, 18, 22, "#ff5a40")
    return b

def p07b():
    b = rect(0, 0, W, H, "#0e1022") + vgrad(0, 0, W, 560, "#191830", "#0c0e1c")
    b += rect(0, 0, 90, H, "#1c1520") + rect(1510, 0, 90, H, "#1c1520")
    # panelled wall
    b += rect(90, 0, 1420, 640, "#22192a") + "".join(rect(120 + k * 180, 60, 150, 520, "#2a2030", 4, op(.7)) for k in range(8))
    # window with night
    b += rect(900, 120, 420, 300, "#05070f", 4) + stars(9, 14, 10) * 0 + "".join(circ(930 + (k * 97) % 360, 140 + (k * 53) % 250, 2, "#e8e0a0", op(.7)) for k in range(14))
    b += path("M900 380 C1000 340 1100 370 1320 350 L1320 420 L900 420 Z", "#07090e") + rect(886, 106, 448, 28, "#3a2a2a") + rect(886, 410, 448, 22, "#3a2a2a")
    # blind half down
    b += rect(900, 120, 420, 90, "#4a3a3e") + "".join(line(900, 120 + k * 18, 1320, 120 + k * 18, "#2a1c20", 2) for k in range(1, 5))
    # lamp over door (violet-blue)
    b += rect(200, 0, 260, 500, "#1a1220") + rect(240, 80, 180, 420, "#2e2036", 6) + rect(250, 90, 160, 400, "#241a2c", 6) + circ(390, 330, 8, "#b8964a")
    b += glow(330, 60, 380, "#7a6cff", .55) + glow(330, 60, 150, "#a89cff", .6) + ell(330, 56, 34, 22, "#b8a8ff") + ell(330, 52, 20, 12, "#efe9ff")
    b += shaft([(290, 70), (370, 70), (900, 700), (160, 700)], "#8878ff", .13)
    # berth with white linen
    b += rect(80, 640, 1440, 40, "#2a1a14", 6) + rect(70, 560, 1460, 90, "#cfd0dc", 24)
    b += path("M80 640 C300 560 800 540 1520 600 L1520 760 L80 760 Z", "#c4c6d8") + path("M80 640 C300 560 800 540 1520 600 L1520 620 C800 566 300 584 80 664 Z", "#e8e8f2")
    b += path("M500 640 C700 580 1100 590 1500 620 L1500 700 L500 700 Z", "#b8bace", e=op(.8))
    b += path("M650 640 C800 610 1000 616 1200 640", "none", "#9a9cb4", 4) + path("M560 700 C800 676 1100 690 1450 700", "none", "#9a9cb4", 3)
    b += rect(60, 740, 1480, 160, "#150f1a")
    # man lying propped on pillow
    b += ell(190, 596, 110, 38, "#e8e8f4") + ell(190, 584, 100, 24, "#f4f4fa")
    b += path("M236 594 C270 560 330 556 390 590 L640 636 L660 664 L240 650 Z", "#3a3548")        # shoulders under rug
    b += ell(236, 560, 44, 38, SKIN) + path("M196 548 C196 510 266 512 282 548 C262 536 224 534 196 548 Z", "#3a2a22") + path("M232 584 C240 596 262 596 270 584 L262 600 L238 600 Z", "#c89478")
    b += circ(252, 556, 3, INK) + path("M250 574 q10 4 20 0", "none", "#8a5a48", 3)
    b += limb("M300 590 L330 620 L368 568", "#f0eef4", 22) + hand(368, 568) + rect(368, 562, 28, 5, "#f4efe2") + circ(396, 564, 4, "#ff7a30") + glow(396, 564, 40, "#ff8a30", .7)
    b += path("M398 560 C410 520 380 500 400 460 C416 430 390 410 406 380", "none", "#b8b0d0", 4, op(.35))
    b += rect(0, 0, W, H, "none", e='stroke="none"')
    b += rect(900, 660, 600, 120, "#000", 0, op(.15))
    return b

def p07d():
    b = vgrad(0, 0, W, 470, "#6fb4e8", "#c8e4f4") + cloud(300, 150, 1.8, seed=2) + cloud(900, 110, 2.0, seed=3) + cloud(1350, 190, 1.5, seed=4) + cloud(640, 260, 1.2, o=.8, seed=5)
    b += hill(460, "#78a068", 21, 12) + "".join(tree(x, 468, h, leaf=("#4e8a40", "#5a9a48", "#3e7236"), seed=30 + i) for i, (x, h) in enumerate(((90, 190), (230, 150), (1380, 170), (1520, 210))))
    b += vgrad(0, 460, W, 440, "#7cb4c8", "#3a6a78")
    # reflected clouds
    b += cloud(320, 580, 1.8, "#dcf0f6", .45, 2) + cloud(920, 540, 2.0, "#dcf0f6", .4, 3) + cloud(1350, 630, 1.4, "#dcf0f6", .4, 4)
    r = R(7)
    b += "".join(line(r.uniform(0, W), y, r.uniform(0, W), y + 2, "#ffffff", 2, op(.25)) for y in range(480, 900, 22))
    # reeds
    for x in list(range(-10, 260, 24)) + list(range(1360, 1620, 22)):
        h = r.uniform(180, 330)
        b += path(f"M{x} 900 C{x+6} {900-h*.5} {x-10} {900-h*.8:.0f} {x+r.uniform(-16,16):.0f} {900-h:.0f}", "none", r.choice(["#3a5a2c", "#4a6c34", "#2e4a26"]), 6)
        if r.random() < .5: b += ell(x + 4, 900 - h, 5, 20, "#6a4a2a")
    # lilies
    for _ in range(46):
        x, y = r.uniform(0, W), r.uniform(520, 890)
        k = (y - 480) / 420
        b += ell(x, y, 40 * k + 10, 9 * k + 3, "#3e7a44")
        if r.random() < .45:
            b += ell(x + 4, y - 4 * k, 22 * k + 6, 8 * k + 3, "#fbfaf2") + ell(x + 4, y - 5 * k, 7 * k + 2, 4 * k + 1.5, "#f2c840")
    # boat
    b += ell(800, 668, 420, 26, "#000", op(.25))
    b += path("M360 600 L1260 596 C1290 600 1320 580 1370 560 L1330 640 C1200 668 520 670 420 640 C400 630 380 620 360 600 Z", "#6a4428") + path("M360 600 L1260 596 L1250 608 L380 612 Z", "#8a5c34")
    b += line(600, 640, 1200, 640, "#4a2c18", 3)
    # boatman with a pole at the bow (right)
    b += man(1150, 628, 1.0, 1, coat="#e8e2d0", hair="#5a3a24", style="short", moust="#5a3a24", arm=[(40, 40), (74, 8)], arm2=[(30, 56), (60, 20)])
    b += line(1210, 360, 1290, 860, "#8a6a40", 8) + ell(1292, 862, 14, 6, "#5a4a30")
    # girl in the stern (left), yellow sarafan, seen three-quarters, face turned to the water
    b += woman(520, 628, 1.0, 1, dress="#f0b830", hair="#7a4a2a", style="long", sit=True, collar="#fff", arm=[(8, 52), (30, 90)], arm2=[(-6, 56), (22, 94)], tilt=-6)
    b += path("M440 470 C450 440 520 440 548 470 C540 460 470 458 440 470 Z", "#fff", e=op(.0))
    b += glow(300, 130, 420, "#fff6c8", .22)
    return b

def p07e():
    b = vgrad(0, 0, W, 520, "#0a1224", "#1a3040", "#5a8a78", "#a8c8a0")
    b += glow(800, 500, 800, "#b8e0a8", .35) + stars(12, 70, 280)
    # forest silhouettes
    b += hill(470, "#0e1a1a", 41, 20) + "".join(path(f"M{x} 520 L{x+14} {520-h} L{x+28} 520 Z", "#060c0c") for x, h in ((20, 160), (60, 200), (100, 140), (1380, 210), (1420, 150), (1480, 230), (1540, 170), (1580, 190), (130, 120), (900, 70), (960, 90)))
    b += rect(0, 470, 700, 70, "#050909", 0, op(.7)) + rect(1100, 470, 500, 70, "#050909", 0, op(.7))
    # lake
    b += vgrad(0, 520, W, 380, "#3a5c58", "#0a1618")
    b += cloud(700, 640, 2.2, "#b8e0b0", .12, 5)
    b += fog(500, 120, "#b8d8c8", .35) + fog(560, 150, "#a0c4b8", .3) + fog(700, 100, "#90b0a8", .22)
    r = R(8)
    b += "".join(line(x, y, x + r.uniform(40, 120), y, "#cfeed0", 2, op(.15)) for x, y in ((r.uniform(0, 1400), r.uniform(540, 880)) for _ in range(26)))
    # fireflies / glow-worms in the woods and above water
    for _ in range(60):
        x, y = r.uniform(0, W), r.uniform(380, 560) if r.random() < .75 else r.uniform(560, 820)
        b += glow(x, y, 14, "#d8ff70", .9) + circ(x, y, 2.2, "#f4ffb0")
    # reeds at left
    for x in range(1300, 1600, 26):
        h = r.uniform(120, 260); b += path(f"M{x} 900 C{x+4} {900-h*.6:.0f} {x-8} {900-h*.8:.0f} {x} {900-h:.0f}", "none", "#0a1a14", 6)
    # boat
    b += ell(800, 730, 330, 20, "#000", op(.4))
    b += path("M430 640 L1130 640 C1200 640 1250 620 1280 600 L1230 710 C1100 740 560 744 480 716 C455 700 440 670 430 640 Z", "#2c1e18") + path("M430 640 L1130 640 L1122 652 L440 652 Z", "#4a3426")
    # plaid over the stern, red check
    b += path("M440 624 C480 596 580 600 640 626 L660 690 L470 700 Z", "#8a2a2e") + "".join(line(470 + k * 30, 604, 478 + k * 30, 696, "#2a0e12", 3, op(.5)) for k in range(6)) + "".join(line(450, 630 + k * 22, 650, 636 + k * 22, "#e8d8b0", 2, op(.5)) for k in range(3))
    # two figures from behind, close
    b += man(850, 656, .86, 1, coat="#2a3036", hair="#2a1c18", style="back", sit=True, arm=[(14, 56), (22, 90)], arm2=[(0, 50), (10, 90)])
    b += woman(960, 656, .8, 1, dress="#b8c0b8", hair="#5a3a22", style="back", sit=True, arm=[(8, 54), (18, 90)])
    # oars resting
    b += line(1000, 640, 1500, 560, "#4a3426", 8) + line(700, 660, 300, 560, "#4a3426", 8)
    # dragonflies
    for x, y in ((1050, 460), (1180, 520), (300, 430)):
        b += line(x - 18, y, x + 18, y + 2, "#cfeadd", 2) + ell(x - 4, y - 4, 12, 3, "#cfeadd", op(.6)) + ell(x + 6, y - 4, 12, 3, "#cfeadd", op(.6))
    return b

def p07f():
    b = wall("#7a6a4a", "#6c5c40", "#3a2a22", 660)
    # peeling patches and shabby wallpaper
    b += path("M120 80 L250 90 L220 230 L140 190 Z", "#9a8a68", e=op(.6)) + path("M1250 300 L1400 320 L1350 480 Z", "#5e4e36", e=op(.5))
    b += window(120, 110, 300, 380, ("#d8dccc", "#f4eed8"), rain=False, seed=4, curtain="#6a5058", garden=False)
    b += shaft([(160, 200), (380, 200), (1000, 700), (500, 800)], "#fff0c0", .22)
    # open door in the background, with a figure in a worn robe
    b += rect(1040, 150, 230, 500, "#0e0a0c") + rect(1030, 140, 250, 12, "#2a1a14") + rect(1030, 140, 12, 520, "#2a1a14") + rect(1268, 140, 12, 520, "#2a1a14")
    b += path("M1042 150 L1130 176 L1130 640 L1042 650 Z", "#4a3024")
    b += man(1180, 650, .98, 1, coat="#6a4a46", hair="#bfb8aa", style="short", beard=("#bfb8aa", 30), wide=1.2, arm=[(8, 70), (14, 112)], arm2=[(-6, 70), (4, 110)])
    b += rect(1126, 330, 36, 330, "#0e0a0c", 0, op(.0)) + glow(1160, 400, 160, "#000", .0)
    # picture frames, dim
    b += frame(580, 150, 200, 150, "#6a5a48") + frame(820, 190, 130, 100, "#5a5040")
    # rug, threadbare
    b += rug(800, 800, 640, "#6a3a3a") + path("M540 810 q30 -10 70 6", "none", "#a88a58", 4, op(.6))
    # sofa in side view
    b += rect(380, 500, 70, 160, "#4a2a28", 14) + rect(380, 590, 520, 80, "#5a3230", 20) + rect(900, 560, 50, 110, "#4a2a28", 14) + rect(400, 668, 20, 36, "#2a1a14") + rect(900, 668, 20, 36, "#2a1a14")
    b += path("M400 600 L880 600", "none", "#3a1c1c", 4)
    # two young people bent over a magazine
    b += woman(600, 650, 1.0, 1, dress="#c8d4e0", hair="#6a4a2a", style="bun", sit=True, tilt=14, arm=[(30, 60), (82, 84)], arm2=[(10, 56), (70, 90)])
    b += man(740, 650, 1.0, 1, coat="#3a3e54", hair="#4a3020", style="short", sit=True, tilt=16, arm=[(40, 64), (90, 84)], arm2=[(20, 60), (84, 92)], wide=.9)
    b += path("M640 512 L790 500 L810 556 L650 572 Z", "#f0e8d0") + line(722, 504, 730, 564, "#8a7a5a", 3) + path("M656 524 L712 520 L716 548 L660 554 Z", "#9a8a68") + path("M736 514 L792 512 L796 540 L742 548 Z", "#7a8a8a")
    b += "".join(line(660, 530 + k * 8, 704, 528 + k * 8, "#5a4a38", 1.5) for k in range(3))
    # small table with a samovar-less lamp
    b += rect(1010, 700, 240, 16, "#4a2e1c") + rect(1030, 716, 14, 130, "#4a2e1c") + rect(1210, 716, 14, 130, "#4a2e1c")
    return b

def p07h():
    b = rect(0, 0, W, H, "#2a1c18") + vgrad(0, 0, W, 130, "#5a3a2a", "#4a2e22")
    # big sunlit window: field, sky
    b += rect(150, 130, 1000, 500, "#4a2e1c", 6) + vgrad(170, 150, 960, 460, "#86c4ee", "#d8ecf0")
    b += cloud(420, 280, 1.6, seed=7) + cloud(900, 230, 1.3, seed=9)
    b += hill(470, "#a8b868", 55, 14, W, H) 
    b += path("M170 470 C420 430 700 460 1130 440 L1130 610 L170 610 Z", "#c8c070") + path("M170 520 C400 490 700 520 1130 500 L1130 610 L170 610 Z", "#e0c860")
    b += "".join(line(170 + k * 40, 610, 330 + k * 120, 470, "#a09040", 2, op(.35)) for k in range(0, 30)) + rect(170, 150, 960, 460, "none", e='stroke="none"')
    b += rect(1190, 130, 300, 500, "#4a2e1c", 6) + vgrad(1206, 150, 268, 460, "#9ccaf0", "#e4eef0") + hill(480, "#a6b468", 56, 10, 1500, H) * 0 + rect(1206, 470, 268, 140, "#c8c070") + cloud(1340, 250, 1.0, seed=8)
    b += rect(630, 130, 18, 500, "#4a2e1c") + rect(150, 630, 1340, 26, "#6a4630") + line(170, 540, 1130, 540, "#6a8a38", 0)
    # distant village
    b += "".join(rect(x, 462, 22, 14, c) + path(f"M{x-3} 462 L{x+11} 452 L{x+25} 462 Z", "#8a3a2a") for x, c in ((260, "#f0ead8"), (310, "#e8dcc0"), (860, "#f0ead8")))
    b += "".join(rect(x, 140, 12, 480, "#2a1a14", 0, op(.7)) for x in (1000,)) * 0
    b += shaft([(160, 150), (700, 150), (1500, 900), (400, 900)], "#fff2c0", .25)
    # curtain
    b += path("M140 110 L330 110 C320 300 280 420 300 650 L140 650 Z", "#8a2a34") + path("M1500 110 L1330 110 C1340 300 1390 420 1370 650 L1500 650 Z", "#8a2a34")
    # table with white cloth
    b += rect(0, 700, W, 200, "#e8e2d4") + path("M0 700 L1600 700 L1600 740 L0 740 Z", "#f6f2e6") + path("M0 740 C400 760 1200 760 1600 740 L1600 900 L0 900 Z", "#d8d2c0")
    b += shaft([(160, 700), (900, 700), (1500, 900), (300, 900)], "#fff6d0", .25)
    # woman by the window, looking out; seated at left of the table
    b += woman(400, 770, 1.35, 1, dress="#e8e4dc", hair="#3a2418", style="bun", sit=True, collar="#fff", tilt=-4, arm=[(10, 50), (60, 70)], arm2=[(-4, 52), (40, 80)], seat="#6a2e38")
    # coffee cup and cognac
    b += cup(860, 790, 2.2) + ell(860, 800, 90, 16, "#d8dce4") + g(path("M-14 0 L14 0 L10 -34 L-10 -34 Z", "#e8f0f4", e=op(.8)) + ell(0, -12, 11, 8, "#c8782c") + ell(0, 2, 18, 4, "#e8f0f4"), 1070, 790, 2.2)
    b += path("M860 750 C846 722 876 708 860 676", "none", "#fff", 5, op(.5))
    b += ell(1330, 810, 130, 26, "#f4efe2") + ell(1330, 804, 86, 14, "#fff") + path("M1270 800 C1290 770 1370 770 1390 800 Z", "#d8a85c")
    return b


# ---------------------------------------------------------------------------- VIII The Beauty
def p08a():
    b = wall("#8a8a68", "#7c7c5c", "#4a3226", 640)
    b += window(1000, 110, 340, 380, ("#b8c4cc", "#e8e8dc"), rain=False, seed=6, curtain="#c8c4a0", garden=False)
    b += shaft([(1020, 200), (1320, 200), (700, 900), (200, 780)], "#fff4cc", .2)
    b += frame(170, 160, 180, 220, "#6a5a48") + frame(430, 180, 150, 120, "#5a5040")
    # worn carpet
    b += rug(800, 790, 640, "#6a3a3a")
    # blue velvet furniture
    b += sofa(520, 660, 420, "#2e4a86") + rect(360, 520, 320, 60, "#3a5a9a", 20) + path("M360 530 L680 530", "none", "#1e3466", 4)
    b += chair(1000, 680, 1.15, "#2e4a86") + rect(960, 500, 90, 110, "#3a5a9a", 10)
    # palm in a tub
    b += rect(1300, 590, 120, 100, "#6a3a24", 6) + ell(1360, 590, 60, 10, "#3a2418")
    for a in (-60, -35, -10, 15, 40, 65):
        x2 = 1360 + a * 2.4; y2 = 380 - abs(a) * 1.4 + 60
        b += path(f"M1360 590 C1360 500 {1360+a*1.2:.0f} 420 {x2:.0f} {y2+40:.0f} C{1360+a*1.4:.0f} {y2+20:.0f} {1360+a:.0f} 500 1362 590 Z", "#3a6a38")
        b += path(f"M1360 590 C1360 500 {1360+a*1.2:.0f} 420 {x2:.0f} {y2+40:.0f}", "none", "#264a28", 3)
    # rolled mattress in the corner
    b += rect(150, 560, 220, 70, "#d8d0b4", 30, 'transform="rotate(-4 260 600)"') + ell(160, 596, 22, 36, "#b8b098") + line(220, 560, 220, 636, "#7a6a50", 5) + line(300, 556, 300, 632, "#7a6a50", 5)
    # the small boy with a slate on the floor
    b += g(ell(0, -60, 36, 44, "#6a5a8a") + circ(8, -118, 26, SKIN) + path("M-14 -126 C-16 -156 30 -156 34 -126 C20 -136 4 -134 -14 -126 Z", "#c8a04a") + circ(16, -118, 2.5, INK)
           + path("M30 -50 L120 -40 L116 -18 L30 -22 Z", "#2a2a3a") + ell(122, -26, 14, 10, INK) + path("M20 -80 L70 -56", "none", "#6a5a8a", 16)
           + rect(46, -66, 70, 52, "#3a3a44", 4, 'transform="rotate(-12 80 -40)"') + rect(52, -60, 58, 40, "#8a8c88", 2, 'transform="rotate(-12 80 -40)"') + path("M60 -50 l20 -4 l8 8", "none", "#e8e4da", 2), 330, 740, 1.4)
    b += ell(380, 748, 100, 16, "#000", op(.2))
    b += glow(300, 700, 280, "#ffe6a8", .15)
    return b

# ---------------------------------------------------------------------------- IX The Simpleton
def p09a():
    b = rect(0, 0, W, H, "#1a1410") + vgrad(0, 0, W, 660, "#3a2e26", "#1e1612")
    # log walls
    b += "".join(rect(0, y, W, 6, "#120c0a", 0, op(.7)) for y in range(30, 660, 52))
    b += vgrad(0, 660, W, 240, "#2a1c14", "#0e0a08") + "".join(line(0, y, W, y, "#0a0604", 3, op(.5)) for y in (700, 760, 830))
    # great whitewashed stove
    b += rect(420, 280, 520, 400, "#aab0b4", 6) + path("M420 280 C600 230 760 230 940 280 Z", "#9aa0a6") + rect(400, 670, 560, 24, "#8a9094")
    b += rect(560, 520, 180, 150, "#0a0606", 6) + path("M570 668 L730 668 L700 540 L600 540 Z", "#1a0c08") + glow(650, 620, 100, "#ff8a30", .25)
    b += rect(460, 290, 440, 12, "#c4cacc", 0, op(.5))
    # plank bunks in the dark
    b += rect(1020, 260, 520, 24, "#2c2018") + rect(1020, 300, 520, 360, "#0e0a08", 0, op(.8)) + rect(1530, 260, 24, 420, "#2c2018") + "".join(line(1030, 284, 1530, 284 + k * 0 + 0, "#000", 0) for k in range(1))
    b += "".join(line(1040 + k * 80, 262, 1040 + k * 80, 284, "#14100c", 3) for k in range(7))
    b += path("M1060 258 C1160 230 1320 236 1500 252 L1500 262 L1060 262 Z", "#3a2e34") + ell(1180, 244, 90, 14, "#4a3a3e")
    # window with moonlight
    b += rect(100, 150, 240, 300, "#1a120e") + rect(112, 162, 216, 276, "#6a88b8") + vgrad(112, 162, 216, 276, "#a8c0e0", "#4a6490") + circ(250, 250, 30, "#f4f0dc") + glow(250, 250, 120, "#e8f0ff", .5)
    b += rect(216, 162, 10, 276, "#1a120e") + rect(112, 296, 216, 10, "#1a120e")
    b += shaft([(112, 300), (328, 300), (900, 860), (200, 900)], "#9ab8ff", .3)
    b += path("M130 740 L560 740 L720 900 L60 900 Z", "#7a98d0", e=op(.18))
    # doorway on the right with a young man's shadow
    b += rect(1000, 330, 0, 0, "#000")
    # door opening in the near-left wall? put a doorway at the far right
    b += rect(1380, 300, 210, 420, "#32486a") + vgrad(1380, 300, 210, 420, "#5a78a8", "#2a3a5a")
    b += man(1488, 710, 1.28, 1, coat="#0c0a10", trousers="#0c0a10", shirt="#0c0a10", hair="#0c0a10", style="short", arm=[(18, 60), (24, 110)], arm2=[(-8, 62), (-2, 112)], wide=.9)
    b += rect(1360, 280, 20, 450, "#1a120e") + rect(1590, 280, 10, 450, "#1a120e") + rect(1360, 270, 240, 20, "#1a120e")
    # the long shadow from the door onto the floor
    b += path("M1420 720 L1040 900 L1300 900 L1500 724 Z", "#0a0a14", e=op(.55))
    b += glow(1486, 600, 400, "#6a88c0", .18)
    # a bench and a pail
    b += rect(520, 760, 300, 16, "#3a281c") + rect(540, 776, 12, 90, "#2a1c14") + rect(790, 776, 12, 90, "#2a1c14") + path("M900 800 L960 800 L952 860 L908 860 Z", "#4a3a2c") + ell(930, 800, 30, 7, "#1a120c")
    return b

def p09b():
    b = vgrad(0, 0, W, 460, "#7ab0dc", "#f0e6c4") + cloud(300, 130, 1.5, o=.8, seed=12) + cloud(1200, 100, 1.8, o=.8, seed=13) + glow(1350, 90, 300, "#fff4c0", .5)
    b += hill(430, "#a0a468", 61, 10)
    # road, dusty, in perspective
    b += vgrad(0, 440, W, 460, "#e0d0a0", "#b09a68")
    b += path("M0 560 C500 520 1100 520 1600 540 L1600 760 C1100 700 500 710 0 800 Z", "#d4c090") + path("M0 700 C500 650 1100 660 1600 690 L1600 900 L0 900 Z", "#c8b080")
    r = R(66)
    b += "".join(ell(r.uniform(0, W), r.uniform(560, 880), r.uniform(30, 90), 4, "#a88c58", op(.35)) for _ in range(30)) + tufts(67, 520, 560, 40, "#7a8a40") + tufts(68, 800, 890, 30, "#7a8a40")
    b += fog(560, 120, "#fff0c0", .35)
    # izbas left and right, wooden, thatched, with small windows
    def izba(x, y, s, flip=1, wall_="#7a5a3a", roof="#a89060"):
        body = rect(-150, -130, 300, 130, wall_) + "".join(rect(-150, -126 + k * 26, 300, 3, "#4a3220", 0, op(.7)) for k in range(5))
        body += path("M-176 -126 L0 -230 L176 -126 Z", roof) + path("M-176 -126 L0 -230 L176 -126 L150 -126 L0 -208 L-150 -126 Z", "#7a6840", e=op(.6))
        body += rect(-100, -96, 46, 46, "#2a2024") + rect(-96, -92, 38, 38, "#7a98b0") + rect(-102, -102, 50, 6, "#e8e0cc") + rect(60, -86, 40, 86, "#3a2618")
        return g(body, x, y, s, flip)
    b += izba(230, 640, 1.5) + izba(1380, 620, 1.4, -1, "#6a4a30", "#9a8450") + izba(640, 520, .6, 1, "#8a6a44") + izba(980, 510, .55, -1, "#6a4a30")
    b += tree(60, 700, 380, "#4a3624", ("#5a7a3a", "#6a8a44", "#4a6a30"), 71) + tree(1540, 690, 330, "#4a3624", ("#5a7a3a", "#6a8a44", "#4a6a30"), 72)
    b += rect(700, 470, 6, 60, "#4a3a28") + rect(960, 466, 6, 60, "#4a3a28") + line(704, 480, 964, 478, "#4a3a28", 4)
    # the woman and the boy
    b += ell(820, 842, 160, 16, "#7a6030", op(.4))
    b += woman(760, 840, 1.55, 1, dress="#6a5a4a", hair="#5a4a3a", style="scarf", arm=[(14, 50), (44, 100)], arm2=[(-6, 56), (-20, 108)])
    b += ell(738, 640, 40, 44, "#a89868") + path("M698 640 C700 600 770 596 778 640", "none", "#7a6a48", 4)
    b += line(842, 400, 860, 846, "#6a4a2a", 9)
    # boy in huge worn shoes
    b += child(1030, 842, 1.35, 1, col="#8a7a5a", hair="#d8b868", arm=[(6, 50), (12, 90)])
    b += ell(1004, 836, 28, 12, "#2a1c14") + ell(1052, 838, 28, 12, "#2a1c14")
    b += ell(1030, 852, 70, 12, "#7a6030", op(.4))
    return b

# ---------------------------------------------------------------------------- X Antigone
def p10a():
    b = rect(0, 0, W, H, "#5a4636")
    # window with passing landscape
    b += rect(200, 100, 960, 560, "#3a2a1e", 8) + vgrad(220, 120, 920, 520, "#8cc4ec", "#e4eef0")
    b += cloud(480, 240, 1.6, seed=21) + cloud(930, 200, 1.3, seed=22)
    b += hill(430, "#a6b46a", 81, 10) + vgrad(220, 450, 920, 190, "#7fa850", "#c8c870")
    b += "".join(line(220 + k * 46, 640, 400 + k * 90, 450, "#5e8a3a", 2, op(.4)) for k in range(0, 24))
    b += rect(220, 120, 920, 520, "none", e='stroke="none"')
    # telegraph poles with white insulators, passing
    for x in (320, 640, 960):
        b += rect(x, 150, 16, 500, "#3a2a22") + rect(x - 40, 190, 96, 10, "#3a2a22") + rect(x - 30, 230, 76, 8, "#3a2a22")
        for dx in (-34, -8, 24, 50):
            b += rect(x + dx + 3, 168 + (dx % 3) * 0, 8, 22, "#f6f6f0", 3)
        b += path(f"M{x-30} 188 C{x+100} 230 {x+200} 230 {x+290} 188", "none", "#2a2a2a", 2) * 0
    b += path("M220 200 C500 320 800 320 1140 200", "none", "#222", 2) + path("M220 236 C500 356 800 356 1140 236", "none", "#222", 2)
    b += rect(200, 100, 960, 20, "#4a3426") + rect(200, 640, 960, 40, "#5a4030") + rect(190, 100, 30, 580, "#4a3426") + rect(1140, 100, 30, 580, "#4a3426")
    b += shaft([(260, 130), (900, 130), (1500, 900), (480, 900)], "#fff4c8", .22)
    # lower wall, varnished wood, benches
    b += rect(0, 680, W, 220, "#4a2a1c") + rect(0, 680, W, 12, "#6a4030") + rect(1180, 0, 420, 900, "#6a4a32") + "".join(rect(1180 + k * 80, 0, 4, 900, "#3a2216", 0, op(.5)) for k in range(6))
    b += rect(1260, 160, 260, 360, "#3a2a22", 4) + path("M1280 190 L1500 190 L1500 500 L1280 500 Z", "#8a8a7a") + path("M1300 400 C1360 340 1440 360 1490 330 L1490 490 L1300 490 Z", "#6a7a6a")
    # bench seat (right) and the student on it, in side view
    b += rect(640, 690, 600, 56, "#7a3a2a", 14) + rect(1180, 440, 60, 260, "#7a3a2a", 14) + rect(640, 746, 600, 20, "#2a1810")
    b += man(930, 752, 1.3, 1, coat="#f0ece0", trousers="#f0ece0", hair="#4a3020", style="short", sit=True, shirt="#fff", arm=[(30, 50), (62, 40)], arm2=[(18, 60), (50, 56)], wide=.85)
    b += g(cap_white(0, 0), 930 + 8, 752 - 262 * 1.3 - 16, 1.3)
    b += g(path("M0 0 L60 -10 L66 40 L6 50 Z", "#7a2a2a") + path("M0 0 L60 -10 L58 -6 L2 6 Z", "#f0e8d0") + rect(8, 4, 52, 40, "#f0e8d0", 0, 'transform="skewY(-8)"'), 1000, 548, 1.2)
    # luggage rack above
    return b

def p10c():
    b = rect(0, 0, W, H, "#3a1e1a") + vgrad(0, 0, W, 640, "#4a2420", "#2e1814")
    b += "".join(rect(40 + k * 110, 0, 40, 640, "#5a2c26", 0, op(.35)) for k in range(15))
    b += vgrad(0, 640, W, 260, "#3a2218", "#120a08")
    # Turkestan rug carpets on the floor and wall with weapons
    b += rect(430, 120, 440, 400, "#6a1e22", 4) + rect(446, 136, 408, 368, "#9a3a2a", 2) + rect(470, 160, 360, 320, "#6a1e22")
    for k in range(5):
        for j in range(4): b += path(f"M{510+k*70} {200+j*70} l30 0 l0 30 l-30 0 Z", "#d8b058" if (k + j) % 2 else "#2a3a5a", e=op(.85))
    b += rect(430, 120, 440, 8, "#d8b058", 0, op(.6))
    # crossed oriental weapons
    b += line(470, 190, 830, 450, "#c4c8d0", 10) + path("M470 190 L830 450", "none", "#fff", 2) + rect(446, 170, 40, 14, "#b8903a", 4, 'transform="rotate(35 466 177)"')
    b += line(830, 190, 470, 450, "#c4c8d0", 10) + rect(814, 170, 40, 14, "#b8903a", 4, 'transform="rotate(-35 834 177)"')
    b += path("M600 320 l70 0 l-10 40 l-50 0 Z", "#6a4a24") + circ(634, 340, 10, "#c8b050")
    b += circ(520, 460, 36, "#9a8a60") + circ(520, 460, 26, "#6a2a22") + circ(520, 460, 10, "#d8b058")
    # fireplace with the framed photograph
    b += rect(1010, 250, 420, 390, "#5a4a3c", 8) + rect(1050, 400, 340, 240, "#120a08") + rect(990, 230, 460, 28, "#8a6a40", 6) + glow(1220, 560, 160, "#ff9a3a", .25)
    b += rect(1180, 120, 100, 120, "#d8b058", 4) + rect(1190, 130, 80, 100, "#c8c0a8") + ell(1230, 170, 22, 26, "#8a7a6a") + rect(1200, 200, 60, 30, "#5a5a6a")
    b += candlestick(1100, 236, 1.1) * 0 + rect(1070, 210, 30, 18, "#c8a040") + rect(1320, 204, 30, 24, "#a8a8b0")
    # divan with Turkestan fabrics
    b += rect(60, 560, 520, 130, "#7a2a2a", 20) + rect(60, 490, 520, 90, "#6a2224", 20)
    for k, c in enumerate(("#d8a848", "#2a4a6a", "#a8442a", "#3a6a4a")):
        b += path(f"M{110+k*110} 560 l80 0 l0 -60 l-80 0 Z", c) + "".join(line(110 + k * 110, 510 + j * 14, 190 + k * 110, 510 + j * 14, "#f4e8c0", 2, op(.5)) for j in range(4))
    b += rect(80, 690, 12, 60, "#2a1810") + rect(548, 690, 12, 60, "#2a1810")
    # enormous desk with a lamp, papers
    b += rect(600, 600, 760, 30, "#2a1810", 6) + rect(620, 630, 40, 230, "#2a1810") + rect(1300, 630, 40, 230, "#2a1810") + rect(660, 630, 640, 90, "#1e100a")
    b += rect(700, 590, 140, 10, "#e8e0cc", 2) + rect(720, 582, 120, 8, "#d8ccb0", 2) + rect(1000, 580, 80, 20, "#2a2a3a", 3)
    b += lamp(1200, 600, 1.0, "#2e6a4a")
    # inlaid smoking tables
    for x in (1460, 400):
        b += ell(x, 760, 70, 16, "#6a4a2a") + rect(x - 6, 760, 12, 100, "#4a2e1c") + ell(x, 862, 50, 10, "#2a1810") + circ(x, 754, 5, "#e8d8a0") + "".join(circ(x + k * 20, 760, 4, "#e8d8a0") for k in (-2, 2))
    b += shaft([(1100, 140), (1500, 560), (900, 900), (400, 900)], "#ffd890", .08)
    return b

def p10e():
    b = rect(0, 0, W, H, "#0e0e18") + vgrad(0, 0, W, 660, "#161426", "#0c0c16")
    # open window on a dark park
    b += rect(980, 80, 460, 560, "#0a0c0e") + rect(1000, 100, 420, 520, "#0a1018") + vgrad(1000, 100, 420, 520, "#101c2c", "#08100e")
    b += "".join(path(f"M{x} 620 C{x-10} {500+h} {x+60} {400+h} {x+90} 620 Z", "#050a08") for x, h in ((1010, 0), (1120, -60), (1230, 20), (1320, -30)))
    b += circ(1370, 190, 3, "#e8e0b0") + circ(1100, 160, 2, "#e8e0b0") + glow(1210, 340, 180, "#4a6a9a", .15)
    b += rect(980, 60, 460, 24, "#241a1a") + rect(980, 636, 460, 22, "#241a1a")
    b += path("M1000 80 C1060 200 1000 360 1040 640 L970 640 L970 80 Z", "#6a6a78", e=op(.7)) + path("M1420 80 C1400 180 1440 360 1380 640 L1460 640 L1460 80 Z", "#6a6a78", e=op(.6))
    b += shaft([(1000, 640), (1420, 640), (1100, 900), (600, 900)], "#4a6a9a", .12)
    # bed with white linen
    b += rect(60, 620, 760, 46, "#2a1c16", 6) + rect(50, 360, 30, 306, "#2a1c16") + rect(800, 460, 30, 206, "#2a1c16")
    b += path("M80 560 C100 480 700 470 800 540 L800 640 L80 640 Z", "#ccd0dc") + path("M80 560 C100 480 700 470 800 540 L800 556 C700 490 100 500 80 580 Z", "#eef0f6")
    b += ell(190, 500, 100, 36, "#f2f4fa") + path("M300 560 C400 520 640 520 780 580", "none", "#a8aec0", 3) + path("M250 600 C400 580 620 590 780 610", "none", "#a8aec0", 3)
    # the small door in the wall by the bedhead; a second door behind it, a line of lamplight
    b += rect(850, 250, 130, 400, "#1c1620", 0) + rect(850, 250, 8, 400, "#05050a") + rect(850, 640, 130, 14, "#05050a")
    b += rect(872, 290, 84, 360, "#0a0808") + rect(878, 296, 72, 354, "#2a2230") + rect(880, 300, 4, 340, "#ffd890") + glow(882, 460, 40, "#ffd890", .6) + rect(876, 296, 4, 350, "#ffe6a8")
    b += path("M850 250 L880 290 L880 650 L850 650 Z", "#3a2a2e") + circ(868, 470, 6, "#c8a050")
    b += shaft([(882, 400), (884, 640), (860, 900), (700, 880)], "#ffd890", .18) * 0
    b += path("M884 650 L960 650 L1020 900 L760 900 Z", "#ffd890", e=op(.1))
    # floor, a rug
    b += vgrad(0, 660, W, 240, "#2a1c1c", "#0a0608") + ell(500, 790, 440, 60, "#3a2a40") + ell(500, 790, 380, 44, "none", 'stroke="#8a7a50" stroke-width="3" opacity=".4"')
    # chair with clothes
    b += chair(1250, 760, 1.2, "#2a1c16", -1) + rect(1190, 590, 80, 160, "#2a3a2a", 8, op(.9))
    return b

def p10f():
    b = wall("#4a2e24", "#3e261e", "#2a1810", 650)
    # wall of books on left, leather sofas along three walls
    b += bookshelf(190, 650) * 0
    for x in (140, 330):
        b += g(bookshelf(0, 0), x, 650, 1.35) if False else ""
    b += rect(40, 60, 520, 590, "#3a2216", 6)
    r = R(91)
    for k in range(6):
        b += rect(50, 70 + k * 96, 500, 8, "#241408")
        cx = 56
        while cx < 540:
            w = r.uniform(14, 28); hh = r.uniform(68, 84)
            b += rect(cx, 70 + k * 96 + 90 - hh - 4, w - 3, hh, r.choice(["#7a2c34", "#3a4a6a", "#5a5a3a", "#8a6a3a", "#4a3a5a", "#2a4a3a"]))
            cx += w
    # glass door onto the stone steps and park, darkening sky, wind
    b += rect(700, 100, 360, 560, "#1a100c", 6) + vgrad(716, 116, 328, 528, "#4a5a70", "#6a7a70")
    b += hill(420, "#3a4a3a", 92, 20, 1060, H) * 0
    b += path("M716 460 C800 420 900 440 1044 400 L1044 644 L716 644 Z", "#2e4030")
    for x, lean in ((790, 70), (900, 90), (980, 60)):
        b += path(f"M{x} 560 C{x+10} 480 {x+lean*.6:.0f} 400 {x+lean} 330", "none", "#2a1e18", 8) + "".join(ell(x + lean + k * 6, 330 + k * 14, 40, 22, "#3a5a3a", 'transform="rotate(-20)"') for k in range(0)) + ell(x + lean, 320, 48, 30, "#3e6a3e") + ell(x + lean - 26, 350, 40, 24, "#34583a")
    b += "".join(line(730 + k * 44, 120, 718 + k * 44, 150 + (k % 3) * 30, "#e0e8f0", 2, op(.5)) for k in range(0, 8)) + "".join(line(x, y, x - 8, y + 26, "#e0e8f0", 2, op(.45)) for x, y in ((760, 300), (840, 380), (960, 250), (1000, 420), (800, 200), (900, 500)))
    b += rect(878, 116, 8, 528, "#1a100c") + rect(716, 300, 328, 8, "#1a100c") + rect(716, 470, 328, 8, "#1a100c")
    b += rect(680, 640, 400, 30, "#8a8a86") + rect(660, 660, 440, 30, "#76766f") + rect(640, 690, 480, 30, "#64645e")
    # sofas
    b += sofa(1300, 700, 440, "#6a3a22") + rect(1130, 530, 340, 60, "#7a4a2c", 20)
    b += sofa(330, 790, 420, "#5a3018") * 0
    b += rect(260, 690, 340, 130, "#6a3a22", 24) + rect(240, 740, 60, 110, "#5a2e18", 16) + rect(560, 740, 60, 110, "#5a2e18", 16) + rect(260, 700, 340, 30, "#7a4a2c", 14)
    b += path("M290 760 L570 760", "none", "#3a1c0c", 3)
    # low table with an ashtray, cigar smoke
    b += rect(760, 770, 280, 20, "#2a1810", 4) + rect(780, 790, 14, 90, "#2a1810") + rect(1010, 790, 14, 90, "#2a1810") + ell(900, 764, 40, 10, "#b8b8bc") + rect(890, 756, 40, 5, "#6a3a1a") + circ(932, 758, 3, "#ff7a30")
    b += path("M932 750 C960 700 900 660 940 600 C970 550 920 520 950 470", "none", "#d8d0c8", 7, op(.25)) + path("M936 752 C900 700 960 660 920 620", "none", "#d8d0c8", 5, op(.2))
    # lamp, warm
    b += lamp(1380, 540, .9, "#c86a34") + glow(1000, 450, 700, "#ffc873", .12)
    b += rect(0, 0, W, 300, "#000", 0, op(.12))
    b += path("M0 0 L1600 0 L1600 120 C1200 80 400 80 0 130 Z", "#2a1a18", e=op(.5))
    return b

def p10g():
    b = vgrad(0, 0, W, 660, "#e6d8b8", "#f6ebd0") + rect(0, 0, W, 660, "#f0e2c0", 0, op(.4))
    b += "".join(rect(x, 0, 12, 660, "#d8c8a0", 0, op(.5)) for x in range(20, W, 80))
    b += rect(0, 580, W, 80, "#c8b890") 
    b += vgrad(0, 660, W, 240, "#a0805a", "#6a4a34")
    # window with morning sun
    b += window(1080, 120, 300, 400, ("#f8e8b8", "#fff8e0"), rain=False, seed=7, curtain="#e8d0c4", garden=False)
    b += shaft([(1100, 200), (1360, 200), (700, 900), (100, 760)], "#fff0b8", .4)
    b += glow(1230, 300, 500, "#ffe8a0", .35)
    # bed, side view, with the sleeper's head to the left
    b += rect(150, 580, 900, 40, "#6a4a34", 6) + rect(130, 300, 30, 340, "#6a4a34", 6) + rect(1030, 470, 30, 170, "#6a4a34", 6) + rect(160, 620, 14, 90, "#4a2e1c") + rect(1020, 620, 14, 90, "#4a2e1c")
    b += path("M170 540 C260 470 700 470 1030 520 L1030 590 L170 590 Z", "#f4ecd8") + path("M240 540 C400 500 600 520 800 500 C900 520 980 520 1030 540 L1030 590 L240 590 Z", "#d8c8c0") + path("M300 560 C420 520 560 560 700 530 C800 520 900 560 1020 550", "none", "#b8a8a0", 4)
    b += path("M500 470 C560 440 660 460 720 500 C660 480 560 490 500 470 Z", "#fff", e=op(.0))
    b += ell(260, 480, 110, 40, "#fffaf0") + ell(250, 470, 96, 28, "#f4ecd8")
    # hair on the pillow, face turned away; one bare arm thrown behind the head
    b += path("M180 480 C170 430 260 410 300 450 C320 480 280 500 240 496 C210 500 190 494 180 480 Z", "#2a1c18")
    b += path("M300 500 C350 480 400 500 450 520 L470 560 L300 560 Z", "#fff4e4") * 0
    b += path("M290 500 C250 440 170 430 150 468 C140 480 160 480 170 470 C180 450 230 450 268 500 Z", SKIN) + path("M258 510 C220 440 150 430 144 462", "none", SKIN, 22) + circ(142, 468, 12, SKIN)
    b += path("M300 520 C340 500 420 520 480 540 L480 560 C400 560 340 540 300 530 Z", "#e8d8cc", e=op(.7))
    # rumpled linen folds
    b += path("M600 500 C650 460 700 480 740 510", "none", "#fff", 8, op(.6)) + path("M820 520 C860 490 920 500 960 530", "none", "#c8b8a8", 6)
    # men's slippers beside the bed on the floor
    b += ell(880, 790, 38, 14, "#2a2a3a") + path("M850 790 C850 770 900 770 916 790 Z", "#5a2a2a") + ell(960, 810, 38, 14, "#2a2a3a", 'transform="rotate(10 960 810)"') + path("M928 812 C928 790 978 792 994 812 Z", "#5a2a2a")
    b += ell(930, 826, 150, 14, "#000", op(.18))
    # rug
    b += ell(700, 800, 560, 70, "#8a5a50", op(.9)) + ell(700, 800, 480, 52, "none", 'stroke="#d8b878" stroke-width="3" opacity=".5"') 
    b += ell(880, 790, 38, 14, "#2a2a3a") + path("M850 790 C850 770 900 770 916 790 Z", "#5a2a2a") + ell(962, 812, 38, 14, "#2a2a3a") + path("M930 812 C930 790 980 792 996 812 Z", "#5a2a2a")
    # a locked door with a key and a bolt
    b += rect(1420, 190, 170, 470, "#c8b48c", 4) + rect(1440, 210, 130, 190, "#bba680", 0, op(.8)) + rect(1440, 420, 130, 210, "#bba680", 0, op(.8)) + rect(1556, 420, 18, 14, "#8a6a30", 3) 
    b += circ(1450, 410, 8, "#8a6a30") + rect(1448, 408, 4, 18, "#6a4a20") + rect(1470, 380, 64, 7, "#8a6a30", 3) + path("M1500 380 l0 -20 l14 0", "none", "#6a4a20", 3)
    b += shaft([(1430, 260), (1590, 260), (1590, 600), (1430, 600)], "#fff4cc", .0)
    return b

def p10h():
    b = vgrad(0, 0, W, 470, "#6ab0e8", "#f2ead0") + cloud(260, 150, 1.8, seed=31) + cloud(1100, 120, 1.7, seed=32) + glow(1250, 150, 360, "#fff2b8", .4)
    b += hill(470, "#7a9a58", 33, 12) + hill(500, "#5e8444", 34, 10)
    b += vgrad(0, 480, W, 420, "#6a9040", "#3a5a2a")
    # the drive: pale gravel curving away from the house
    b += path("M-100 700 C300 640 700 640 1000 700 C1250 750 1500 820 1700 900 L1700 960 L-100 960 Z", "#d4c08a") * 0
    b += path("M0 560 C300 560 700 600 1000 700 C1250 770 1450 830 1620 900 L1000 900 C700 760 300 700 0 700 Z", "#d8c690") + path("M0 640 C300 630 600 680 900 760 L400 800 L0 760 Z", "#c8b480", e=op(.6))
    b += tufts(41, 620, 880, 70, "#4a6a30")
    # lime tree alley
    for i, (x, h) in enumerate(((90, 420), (280, 340), (520, 270), (1480, 440), (1300, 340))):
        b += tree(x, 560 + (h - 270) * .3, h, "#3a281e", ("#3e6e30", "#4e8038", "#2e5a28"), 40 + i)
    # manor house with a porch (left), small
    b += house(420, 560, 1.05, "#e8dcb8", "#6a8a5a")
    b += rect(380, 470, 120, 90, "#c8bc98") + path("M360 470 L440 430 L520 470 Z", "#6a8a5a") + "".join(rect(380 + k * 40, 470, 8, 90, "#f4ecd0") for k in range(4))
    b += man(440, 560, .42, 1, coat="#2a2a3a", hair="#5a3a24", style="short", moust="#5a3a24", arm=[(24, -20), (40, -70)])
    # the troika: three horses, a light carriage, dust
    b += ell(1100, 830, 440, 22, "#000", op(.18))
    b += ell(1400, 840, 300, 40, "#e8d8a8", op(.4)) + ell(1500, 800, 160, 50, "#e8d8a8", op(.3))
    b += horse(1290, 800, 1.0, 1, "#3a2a20") + horse(1390, 840, 1.02, 1, "#8a8478") + horse(1480, 800, .98, 1, "#6a3a22")
    # the carriage (light, open) and wheels
    b += rect(740, 640, 340, 50, "#1c1824", 10) + path("M740 640 L720 590 C780 580 860 590 960 600 L1080 640 Z", "#2a2a3a") + rect(760, 690, 300, 12, "#6a5a4a")
    b += circ(800, 760, 62, "none", 'stroke="#1c1824" stroke-width="10"') + circ(990, 760, 62, "none", 'stroke="#1c1824" stroke-width="10"')
    b += "".join(line(800, 760, 800 + 62 * math.cos(a), 760 + 62 * math.sin(a), "#1c1824", 3) + line(990, 760, 990 + 62 * math.cos(a), 760 + 62 * math.sin(a), "#1c1824", 3) for a in [k * math.pi / 5 + .2 for k in range(10)])
    b += line(1080, 660, 1300, 640, "#1c1824", 6)
    b += man(1030, 668, .9, 1, coat="#3a2a26", hair="#3a2a20", style="short", beard=("#3a2a20", 26), sit=True, arm=[(30, 40), (70, 30)], arm2=[(30, 40), (70, 30)])
    # the young woman in a pretty hat waving a glove toward the porch
    b += woman(860, 672, 1.0, -1, dress="#d8b4a8", hair="#6a4a2a", style="bun", sit=True, collar="#fff", arm=[(30, -20), (50, -90)], arm2=[(-4, 44), (20, 64)])
    b += ell(872, 396, 66, 10, "#f0e8d8") + path("M820 396 C830 340 910 340 918 396 Z", "#f0e8d8") + path("M820 392 L918 392", "none", "#c85a6a", 8) + path("M910 364 q40 -30 6 -50", "none", "#c85a6a", 5)
    b += path("M828 454 C810 440 800 420 806 400", "none", "#fff", 6) * 0
    return b


# ---------------------------------------------------------------------------- XI Smaragd
def p11a():
    b = vgrad(0, 0, W, H, "#080e22", "#1a2c52", "#3a4e76")
    b += stars(51, 90, 520)
    # slow white clouds
    for x, y, sc, o, sd in ((300, 220, 2.6, .55, 5), (1080, 520, 2.8, .5, 6), (700, 600, 3.2, .4, 7), (1300, 170, 2.0, .6, 8), (160, 560, 2.2, .35, 9)):
        b += cloud(x, y, sc, "#cfd8ea", o, sd)
    # moon and a bright star beside it
    b += glow(960, 250, 420, "#dfe8ff", .45) + circ(960, 250, 64, "#f6f2dc") + circ(978, 238, 12, "#e8e2c8", op(.5)) + circ(944, 270, 8, "#e8e2c8", op(.4))
    b += glow(1130, 330, 60, "#fff", .8) + circ(1130, 330, 5, "#fff") + path("M1130 312 L1130 348 M1112 330 L1148 330", "none", "#fff", 1.5, op(.6))
    # distant garden treetops and a roof
    b += hill(790, "#0a1220", 77, 14) + "".join(ell(x, 800, r, 50, "#070c18") for x, r in ((300, 120), (520, 100), (1180, 150), (1360, 90)))
    # window frame: we look out from the dark room
    b += rect(0, 0, W, H, "none", e='stroke="none"')
    b += path("M0 0 L1600 0 L1600 900 L0 900 Z M230 70 L1370 70 L1370 810 L230 810 Z", "#0c0a10", e='fill-rule="evenodd"')
    b += rect(206, 46, 1188, 40, "#2a1c1c") + rect(206, 810, 1188, 70, "#3a2a24") + rect(206, 46, 40, 834, "#2a1c1c") + rect(1354, 46, 40, 834, "#2a1c1c")
    b += path("M246 90 C296 240 250 480 300 790 L240 790 Z", "#1a1620") + path("M1354 90 C1310 240 1350 480 1304 790 L1360 790 Z", "#1a1620")
    b += rect(206, 790, 1188, 24, "#4a362c") + rect(190, 810, 1220, 14, "#5a463a")
    # the girl sitting sideways on the sill, pale dress, lit by the moon; the young man standing close
    b += g(woman(0, 0, 1, 1, dress="#d8dcec", hair="#3a2a22", style="back", sit=True, collar="#f4f4fa", arm=[(10, 50), (40, 84)], arm2=[(-4, 56), (20, 90)]), 620, 810, 1.15)
    b += man(780, 810, 1.15, -1, coat="#2a3048", trousers="#1e2236", shirt="#cfd4e4", hair="#4a3020", style="back", arm=[(14, 66), (22, 114)], arm2=[(8, 68), (-30, 90)], wide=.9)
    b += rect(206, 690, 1188, 130, "#000", 0, op(.0))
    b += rect(0, 0, W, H, "#06060c", 0, op(.0))
    b += path("M246 810 L560 810 L600 760", "none", "#8a98c0", 3, op(.25))
    return b

# ---------------------------------------------------------------------------- XII The Guest
def p12a():
    b = rect(0, 0, W, H, "#3a1e1c") + vgrad(0, 0, W, 700, "#4a2a24", "#2e1a16")
    b += "".join(rect(x, 0, 6, 700, "#5a3430", 0, op(.5)) for x in range(24, W, 60))
    b += vgrad(0, 700, W, 200, "#4a2c1c", "#120a08") + "".join(line(0, y, W, y, "#2a160c", 3, op(.5)) for y in (750, 800, 860))
    # opening to the drawing-room on the left: sun falls in
    b += rect(90, 130, 640, 590, "#d8c8a0") + vgrad(100, 140, 620, 570, "#f0dca8", "#d4b878")
    b += rect(80, 120, 660, 20, "#2a1810") + rect(80, 120, 20, 600, "#2a1810") + rect(720, 120, 20, 600, "#2a1810")
    # portrait of Beethoven
    b += rect(300, 180, 190, 230, "#8a6a30", 6) + rect(314, 194, 162, 202, "#3a2a22") + ell(395, 290, 52, 66, "#d8b898") + path("M330 270 C310 200 480 200 462 270 C440 230 350 230 330 270 Z", "#d8d0c4") + path("M340 350 L450 350 L470 396 L320 396 Z", "#1a1820") + circ(376, 290, 4, INK) + circ(414, 290, 4, INK) + path("M384 320 q12 6 24 0", "none", "#6a4a3a", 3)
    # garnet velvet armchairs
    for x, fl in ((220, 1), (610, -1)):
        b += g(rect(-70, -150, 140, 110, "#7a1a2a", 24) + rect(-90, -110, 40, 110, "#6a1424", 14) + rect(50, -110, 40, 110, "#6a1424", 14) + rect(-60, -80, 120, 50, "#8a2234", 12) + rect(-70, -20, 10, 30, "#2a1810") + rect(60, -20, 10, 30, "#2a1810"), x, 710, 1.2, fl)
    b += rect(100, 710, 620, 10, "#8a6a3a", 0, op(.5))
    # sun falling on the floor of the hall in a long bright patch
    b += path("M100 720 L720 720 L900 900 L-40 900 Z", "#ffe8a0", e=op(.45)) + path("M240 740 L700 740 L820 900 L120 900 Z", "#fff4c8", e=op(.25))
    b += shaft([(110, 150), (720, 150), (1000, 880), (60, 880)], "#fff0b8", .15)
    # coat rack with coats, hats
    b += rect(930, 140, 12, 590, "#2a1810") + ell(936, 730, 54, 12, "#2a1810") + path("M930 170 L880 150 M942 170 L992 150 M930 230 L890 220 M942 230 L982 220", "none", "#2a1810", 8)
    b += path("M850 190 C840 300 850 420 860 520 L920 520 C930 400 930 300 920 190 Z", "#3a3a48") + path("M950 200 C950 300 950 420 960 540 L1030 540 C1030 400 1030 300 1010 200 Z", "#5a4a3a") + ell(990, 160, 32, 10, "#1e1a1a") + path("M968 160 C968 140 1012 140 1012 160 Z", "#1e1a1a")
    # wooden chest
    b += rect(1090, 640, 280, 100, "#6a4020", 6) + rect(1080, 626, 300, 22, "#7a4c28", 6) + rect(1090, 690, 280, 8, "#3a2010") + rect(1210, 650, 40, 36, "#c8a040", 4) + rect(1100, 740, 14, 18, "#2a1810") + rect(1346, 740, 14, 18, "#2a1810")
    # closed front door at the end, heavy, with chain and bolt
    b += rect(1260, 120, 340, 620, "#1e1008") + rect(1290, 150, 280, 560, "#4a2a18", 4) + rect(1310, 180, 110, 220, "#3a2010", 0, op(.8)) + rect(1440, 180, 110, 220, "#3a2010", 0, op(.8)) + rect(1310, 430, 110, 240, "#3a2010", 0, op(.8)) + rect(1440, 430, 110, 240, "#3a2010", 0, op(.8))
    b += circ(1300, 440, 9, "#c8a040") + rect(1380, 330, 80, 8, "#b0a090") + path("M1380 334 C1420 380 1440 380 1460 334", "none", "#b0a090", 4) + rect(1310, 420, 30, 20, "#c8a040", 3)
    b += glow(1000, 360, 500, "#ffc873", .1)
    return b

def p12b():
    b = rect(0, 0, W, H, "#cdbf98") + vgrad(0, 0, W, 660, "#d8cca4", "#bcae84")
    b += "".join(rect(x, 0, 4, 660, "#a89a70", 0, op(.5)) for x in range(20, W, 44))
    b += vgrad(0, 660, W, 240, "#8a6a48", "#3a2618") + "".join(line(0, y, W, y, "#5a3e28", 3, op(.4)) for y in (720, 790, 870))
    # large tiled stove, left
    b += rect(60, 220, 560, 460, "#e2dccb", 6) + "".join(rect(60 + k * 56, 220, 4, 460, "#c8c0a8", 0, op(.7)) for k in range(1, 10)) + "".join(rect(60, 220 + k * 58, 560, 4, "#c8c0a8", 0, op(.7)) for k in range(1, 8))
    b += rect(40, 200, 600, 30, "#b8b098", 6) + rect(40, 668, 600, 22, "#9a9078", 4)
    b += rect(150, 500, 200, 170, "#2a1a14", 8) + rect(160, 510, 180, 150, "#120a08", 6) + glow(250, 620, 160, "#ff8a30", .3) + path("M190 650 C200 600 230 590 240 570 C260 590 300 610 310 650 Z", "#ff9a3a")
    b += rect(410, 470, 150, 24, "#c8c0a8", 4) + rect(430, 450, 110, 20, "#8a8478", 4)
    b += ell(300, 190, 60, 12, "#8a8478") + rect(286, 150, 28, 40, "#8a8478")
    # shelf with paper frills and copper pans
    b += rect(700, 190, 800, 16, "#6a4a2a") + rect(700, 190, 800, 6, "#8a6a40") + rect(700, 380, 800, 16, "#6a4a2a")
    for k in range(10):
        b += path(f"M{720 + k * 80} 206 l60 0 l0 22 l-8 -6 l-8 6 l-8 -6 l-8 6 l-8 -6 l-8 6 l-8 -6 l-4 6 Z", "#f4f0e4") + path(f"M{720 + k * 80} 396 l60 0 l0 20 l-8 -6 l-8 6 l-8 -6 l-8 6 l-8 -6 l-8 6 l-8 -6 l-4 6 Z", "#f4f0e4")
    for k, rr in enumerate((46, 40, 34, 30, 52)):
        x = 760 + k * 150
        b += line(x, 80, x, 130, "#3a2a1a", 3) + circ(x, 176 - rr * .0 - 40 + 40, rr * .9, "#c8782c") * 0 + g(circ(0, 0, rr, "#d08a34") + circ(0, 0, rr * .78, "#b8742a") + circ(0, 0, rr * .3, "#e8a850") + rect(-rr - 22, -4, 30, 8, "#6a3a1a", 3), x, 130 + rr * .6, 1)
    b += "".join(ell(820 + k * 120, 360, 26, 14, c) + rect(820 + k * 120 - 26, 330, 52, 30, c) for k, c in enumerate(("#d8d0b8", "#6a8a9a", "#d8d0b8", "#8a6a4a", "#d8d0b8")))
    # table with a small lamp, the kitchen's own light
    b += rect(780, 640, 600, 26, "#d8c8a0", 4) + rect(800, 666, 20, 200, "#6a4a2a") + rect(1340, 666, 20, 200, "#6a4a2a") + rect(780, 636, 600, 8, "#efe6cc")
    b += lamp(1180, 636, .85, "#d8884a") + g(circ(0, 0, 30, "#e8e0d0") + rect(-20, -14, 40, 12, "#cfc8b8"), 900, 632, 1)
    b += ell(960, 612, 70, 14, "#e8e0d0") + ell(960, 604, 52, 9, "#c88a4a")
    b += glow(1180, 560, 380, "#ffc873", .35) + glow(250, 640, 360, "#ff8a30", .15)
    # the girl with her back to us at the stove, shoulders bowed
    b += woman(470, 730, 1.55, 1, dress="#4a4a6a", hair="#4a2e1c", style="back", tilt=6, arm=[(-10, 70), (30, 100)], arm2=[(-6, 70), (24, 108)])
    b += path("M430 560 L520 560 L560 730 L410 730 Z", "#f0ece0", e=op(.9)) * 0
    b += ell(480, 740, 120, 12, "#000", op(.25))
    return b

# ---------------------------------------------------------------------------- XIII Wolves
def p13a():
    b = vgrad(0, 0, W, 560, "#04060e", "#0e1428", "#2a2a44") + stars(61, 40, 300)
    # heat lightning, faint, behind clouds on the horizon
    b += glow(1100, 480, 520, "#9aa8d8", .35) + glow(380, 500, 420, "#8a98c8", .25)
    b += cloud(1050, 400, 2.6, "#4a5278", .6, 14) + cloud(400, 430, 2.2, "#3a4268", .6, 15) + cloud(760, 300, 2.8, "#262c4c", .8, 16)
    b += path("M1090 440 L1070 480 L1100 484 L1080 530", "none", "#e8ecff", 3, op(.5))
    b += hill(560, "#0a0e1a", 62, 10) + vgrad(0, 560, W, 340, "#14182a", "#060810")
    # field road, soft and dusty
    b += path("M-100 800 C300 700 800 660 1100 650 C1400 640 1600 660 1800 690 L1800 900 L-100 900 Z", "#1c2034") + path("M-100 850 C300 790 800 760 1100 760 C1400 750 1600 770 1800 800 L1800 900 L-100 900 Z", "#242840")
    b += tufts(63, 600, 680, 40, "#1a2a2a") + tufts(64, 760, 890, 20, "#222a38")
    b += "".join(ell(x, y, w, 3, "#3a3e5c", op(.4)) for x, y, w in ((300, 830, 140), (900, 790, 120), (1300, 760, 100)))
    # pair of horses lit faintly (silhouettes with rim light), the cart with its driver and the girl
    b += ell(800, 790, 520, 16, "#000", op(.4))
    b += horse(700, 780, 1.15, 1, "#0e0e18") + horse(840, 800, 1.2, 1, "#161624")
    b += path("M440 640 L700 650 L700 700 L440 700 Z", "#161620") * 0
    b += line(900, 640, 720, 700, "#0a0a12", 6)
    # cart: telega, the box and a wooden body
    b += path("M180 640 L640 640 L610 740 L210 740 Z", "#1c1814") + rect(170, 628, 480, 18, "#2a2018") + circ(270, 770, 56, "none", 'stroke="#0a0a10" stroke-width="10"') + circ(560, 770, 56, "none", 'stroke="#0a0a10" stroke-width="10"')
    b += "".join(line(270, 770, 270 + 56 * math.cos(a), 770 + 56 * math.sin(a), "#0a0a10", 3) + line(560, 770, 560 + 56 * math.cos(a), 770 + 56 * math.sin(a), "#0a0a10", 3) for a in [k * math.pi / 4 for k in range(8)])
    b += g(man(0, 0, 1, 1, coat="#14141c", trousers="#10101a", hair="#0a0a10", style="short", sit=True, shirt="#14141c", arm=[(30, 50), (70, 50)], arm2=[(30, 50), (70, 50)]), 520, 640, 1.05)
    b += g(woman(0, 0, 1, -1, dress="#1a1a28", hair="#0a0a10", style="scarf", sit=True, arm=[(20, -40), (50, -110)], arm2=[(-4, 52), (14, 90)]), 330, 640, 1.05)
    b += path("M286 360 C280 300 340 296 352 360 C336 346 304 346 286 360 Z", "#b82a24") * 0
    # girl's red kerchief shows in the glow of a match
    b += glow(345, 342, 140, "#ff9a40", .55) + circ(345, 344, 30, "none") + path("M300 360 C300 310 378 310 384 360 C360 346 330 346 300 360 Z", "#c82a24")
    # the lit match thrown into the dark, trailing an arc
    b += path("M390 300 C440 250 520 280 560 360", "none", "#ffa040", 3, op(.6)) + glow(560, 364, 34, "#ffb040", .9) + circ(560, 364, 5, "#ffe08a") + path("M556 358 C560 346 566 346 564 358 Z", "#ff7a20")
    return b

def wolf(x, y, s=1.0, flip=1, col="#8a8c92"):
    b = "".join(line(a, -62, a + d, -8, "#5a5c62" if k % 2 else col, 13) for k, (a, d) in enumerate(((-46, -10), (-24, 4), (34, 8), (54, 22))))
    b += path("M-68 -78 C-110 -84 -128 -60 -134 -30 C-112 -52 -92 -58 -66 -60 Z", col)
    b += path("M-70 -64 C-70 -104 30 -110 62 -92 L66 -62 C30 -48 -40 -42 -70 -64 Z", col) + path("M-50 -96 C-10 -108 30 -104 58 -92", "none", "#b8bac0", 8)
    b += path("M52 -98 C70 -112 100 -108 130 -84 L136 -78 L104 -70 C86 -66 66 -62 54 -64 Z", col) + path("M60 -102 L64 -126 L78 -106 Z", col) + path("M76 -106 L86 -126 L94 -104 Z", "#6a6c72")
    b += path("M104 -70 C118 -70 130 -76 136 -78 L134 -72 C122 -66 112 -64 100 -64 Z", "#d8d8dc") + circ(104, -88, 3.2, "#ffe070") + glow(104, -88, 18, "#ffe070", .9) + circ(136, -79, 4, "#14141a")
    return g(b, x, y, s, flip)

def p13b():
    b = vgrad(0, 0, W, 520, "#1a0a10", "#5a1a1a", "#d8602a", "#f09a3a")
    b += glow(560, 470, 760, "#ff7a30", .6) + glow(560, 500, 300, "#ffd070", .6)
    b += path("M500 470 C480 400 560 380 540 300 C600 360 650 400 620 470 Z", "#ff9a30", e=op(.5)) + path("M520 470 C510 420 560 400 550 350 C590 390 610 430 590 470 Z", "#ffd070", e=op(.6))
    b += "".join(path(f"M{x} 470 C{x-30} 360 {x+40} 300 {x+10} 190 C{x+120} 300 {x+100} 400 {x+60} 470 Z", "#8a3a30", e=op(.18)) for x in (440, 580))
    # black wood
    b += hill(470, "#12080a", 71, 14) + "".join(path(f"M{x} 520 L{x+14} {520-h} L{x+28} 520 Z", "#0a0406") for x, h in ((20, 220), (60, 160), (100, 240), (150, 190), (210, 150), (260, 230), (330, 170), (380, 130), (700, 150), (760, 220), (820, 180), (880, 240), (940, 160), (1000, 200), (1060, 140), (1120, 190)))
    b += rect(0, 440, 1200, 100, "#0a0406")
    # ploughed field with furrows toward the viewer
    b += vgrad(0, 520, W, 380, "#3a1a18", "#0e0608")
    for k in range(-8, 30):
        b += path(f"M{560 + k * 12} 520 L{-1400 + k * 220} 900", "none", "#6a2a22" if k % 2 else "#1a0a0c", 7, op(.55))
    b += glow(560, 540, 600, "#ff7a30", .2)
    # three grey wolves at the edge of the trees, in the glare
    b += wolf(200, 585, 1.0, 1) + wolf(560, 562, .84, -1, "#7a7c82") + wolf(880, 600, 1.1, -1, "#9a9ca2")
    b += ell(420, 590, 360, 12, "#000", op(.3))
    # the cart with startled horses galloping off across the field, at right, small and dark
    b += ell(1250, 800, 340, 12, "#000", op(.4))
    b += g(horse(0, 0, 1, 1, "#1a0e10") + g(horse(0, 0, 1, 1, "#2a1a18"), -70, 14, 1.0), 1330, 800, .85, 1)
    b += path("M960 700 L1160 700 L1130 780 L980 780 Z", "#1e1410") + rect(950, 690, 220, 14, "#2a1c14") + circ(1020, 800, 40, "none", 'stroke="#0a0608" stroke-width="8"') + circ(1120, 800, 40, "none", 'stroke="#0a0608" stroke-width="8"')
    b += line(1160, 730, 1290, 700, "#0a0608", 5)
    b += ell(900, 830, 120, 26, "#6a3a30", op(.35)) + ell(830, 800, 90, 30, "#6a3a30", op(.25))
    b += sil(1100, 700, .8, "#0c0808", "scarf", sack=False)
    return b

# ---------------------------------------------------------------------------- XIV Visiting Cards
def steamer(x, y, s=1.0, flip=1, lit=False, flag=True):
    """a Volga paddle steamer in side view, bow to the right; y = waterline"""
    b = path("M-420 0 L420 0 C470 -10 500 -40 520 -70 L-440 -70 Z", "#2a2a34") + path("M-440 -70 L520 -70 L510 -50 L-440 -50 Z", "#a82a2a")
    b += rect(-420, -150, 820, 82, "#efe8d8") + rect(-420, -156, 820, 10, "#c8c0a8")
    for k in range(14):
        b += rect(-396 + k * 58, -132, 34, 40, "#ffcf70" if lit else "#46606c", 3)
    b += rect(-340, -230, 600, 76, "#f2ecdc") + rect(-352, -238, 624, 10, "#c8c0a8")
    for k in range(9):
        b += rect(-320 + k * 64, -214, 36, 38, "#ffcf70" if lit else "#4a6674", 3)
    b += rect(-160, -290, 200, 56, "#f4eee0") + rect(-170, -298, 220, 10, "#d8d0b8") + rect(-140, -278, 160, 30, "#5a7684")
    b += rect(-30, -420, 56, 140, "#e6c050") + rect(-34, -450, 64, 30, "#1c1c22") + rect(-30, -352, 56, 20, "#a82a2a")
    b += path("M-420 -150 C-460 -150 -470 -80 -440 -70 L-420 -70 Z", "#d8d0b8") + line(-380, -230, -380, -360, "#2a2a30", 5) + line(220, -230, 220, -330, "#2a2a30", 5)
    # paddle box with its wheel arch
    b += path("M-200 -70 C-200 -170 -60 -170 -60 -70 Z", "#8a2a2a", e=op(.0))
    b += path("M-80 0 C-110 30 20 30 0 0 Z", "#cfd8dc", op(.6) and "")
    if flag:
        b += line(-440, -70, -440, -230, "#2a2a30", 5) + path("M-436 -226 C-400 -240 -350 -214 -310 -232 L-310 -198 C-350 -180 -400 -204 -436 -190 Z", "#d8c8a8") + path("M-436 -226 C-400 -240 -350 -214 -310 -232 L-310 -216 C-350 -198 -400 -222 -436 -208 Z", "#2a4a8a")
    return g(b, x, y, s, flip)

def p14a():
    b = vgrad(0, 0, W, 430, "#8a96a0", "#c8ccc8", "#e4dcc8") + cloud(300, 150, 2.4, "#d0d4d6", .7, 41) + cloud(1100, 110, 2.8, "#c8ccd0", .7, 42) + cloud(700, 270, 1.8, "#e0e0dc", .5, 43)
    # russet eastern bank (low, far) and the right bank with bluffs
    b += path("M0 430 C200 410 500 420 800 424 C1100 420 1400 410 1600 420 L1600 470 L0 470 Z", "#8a5a34") + path("M0 430 C200 400 500 420 800 410 C1100 420 1400 400 1600 410 L1600 440 L0 440 Z", "#a86a3a", e=op(.7))
    b += "".join(ell(x, 428, r, 14, c) for x, r, c in ((120, 90, "#b8742a"), (400, 120, "#9a5a28"), (800, 100, "#c8842c"), (1100, 130, "#a86a30"), (1450, 100, "#b8742a")))
    b += vgrad(0, 470, W, 430, "#8a9a9c", "#4a5a62")
    # river ripples
    r = R(44)
    b += "".join(path(f"M{x:.0f} {y:.0f} q30 -8 60 0 t60 0", "none", "#cfd8d8", 2, op(.35)) for x, y in ((r.uniform(-50, 1600), r.uniform(480, 880)) for _ in range(90)))
    b += cloud(500, 600, 2.5, "#c8d0d0", .22, 45)
    # steamer's wake, bow to the right
    b += path("M300 700 C700 720 1000 700 1200 690 L1200 700 C1000 740 700 760 300 760 Z", "#e8f0f0", e=op(.35)) + path("M150 706 C500 740 700 750 760 730", "none", "#fff", 5, op(.4)) + path("M120 750 C500 780 900 780 1100 740", "none", "#fff", 4, op(.3))
    b += ell(820, 710, 560, 24, "#000", op(.2))
    b += steamer(820, 706, 1.0, 1)
    # smoke from the funnel, trailing left
    b += path("M790 262 C700 230 640 250 560 220 C470 190 420 215 330 190 C420 240 500 250 580 260 C660 276 720 290 790 290 Z", "#5a5a64", e=op(.55)) + ell(520, 210, 120, 40, "#6a6a74", op(.4)) + ell(300, 180, 110, 34, "#7a7a84", op(.3))
    # a gull wheeling behind the wake
    b += path("M300 520 C330 490 360 500 380 520 C400 500 430 490 460 520 C430 508 410 514 380 534 C350 514 330 508 300 520 Z", "#f8f8f4") + path("M300 520 C330 500 360 510 380 530", "none", "#8a8a90", 2)
    return b

def saloon_bg(grey=True):
    b = rect(0, 0, W, H, "#3a2a22") + vgrad(0, 0, W, 640, "#5a4234", "#3a281e")
    b += "".join(rect(40 + k * 150, 0, 70, 640, "#6a4a36", 0, op(.35)) for k in range(11))
    b += rect(0, 560, W, 90, "#2e2018") + rect(0, 548, W, 14, "#8a6a40")
    # window onto the river
    b += rect(430, 90, 740, 420, "#2a1c14", 8) + vgrad(450, 110, 700, 380, "#c4ccd0", "#e4e2d6")
    b += path("M450 330 C600 320 900 326 1150 318 L1150 350 L450 350 Z", "#8a6a44") + vgrad(450, 350, 700, 140, "#8a9a9c", "#5a6a70")
    r = R(6)
    b += "".join(path(f"M{x:.0f} {y:.0f} q20 -6 40 0", "none", "#e0e8e8", 2, op(.4)) for x, y in ((r.uniform(460, 1100), r.uniform(360, 480)) for _ in range(16)))
    b += rect(792, 110, 14, 380, "#2a1c14") + rect(450, 296, 700, 10, "#2a1c14")
    b += path("M410 80 L520 80 C510 240 470 340 490 520 L410 520 Z", "#6a3a3a") + path("M1190 80 L1080 80 C1090 240 1130 340 1110 520 L1190 520 Z", "#6a3a3a")
    b += shaft([(460, 130), (1140, 130), (1500, 900), (180, 900)], "#e8eef0", .16)
    b += vgrad(0, 650, W, 250, "#4a3224", "#1a100c")
    return b

def p14c():
    b = saloon_bg()
    b += rect(0, 700, W, 200, "#e4ded0") + path("M0 700 L1600 700 L1600 740 L0 740 Z", "#f2eee2") + path("M0 740 C400 770 1200 770 1600 740 L1600 900 L0 900 Z", "#cfc8b4") + shaft([(300, 720), (1300, 720), (1500, 900), (100, 900)], "#fff", .08)
    # still life: decanter of vodka, small glasses, caviar dish, a hot white loaf
    b += g(path("M-30 0 C-46 -50 -30 -90 -14 -120 L-14 -170 L14 -170 L14 -120 C30 -90 46 -50 30 0 Z", "#dce8f0", e=op(.75)) + rect(-12, -182, 24, 14, "#c8d8e0") + circ(0, -192, 12, "#e8f0f6") + path("M-30 -6 C-36 -50 -20 -80 -8 -100 L8 -100 C20 -80 36 -50 30 -6 Z", "#cfe0e8", e=op(.6)) + path("M-20 -40 L20 -40", "none", "#fff", 3, op(.6)), 700, 790, 1.6)
    for k, x in enumerate((850, 940, 1030)):
        b += g(path("M-12 0 L12 0 L10 -40 L-10 -40 Z", "#e4eef4", e=op(.8)) + ell(0, -40, 10, 3, "#fff") + ell(0, 0, 18, 4, "#cfdce4") + path("M-8 -6 L8 -6 L7 -30 L-7 -30 Z", "#cfe4ee", e=op(.5)), x, 800 + k * 8, 1.7)
    b += ell(1180, 810, 130, 28, "#cfd4dc") + ell(1180, 804, 104, 20, "#f4f4f6") + ell(1180, 796, 86, 14, "#1c1c22") + "".join(circ(1180 + (k * 13 % 70) - 35, 794 + (k * 7 % 14) - 7, 4, "#2e3038") for k in range(24)) + ell(1170, 790, 40, 4, "#4a4c54", op(.5))
    b += path("M1300 806 L1346 760 L1362 790 Z", "#e8e0cc") * 0 + g(ell(0, 0, 40, 22, "#cdb88a") * 0 + path("M0 0 C0 -40 90 -52 120 -8 C120 14 80 22 0 22 Z", "#e8d8b4") + path("M20 -26 C40 -38 80 -38 100 -22", "none", "#f6eed4", 5), 1330, 820, 1.4)
    b += path("M1370 770 C1360 740 1384 730 1374 700", "none", "#fff", 5, op(.5)) + path("M1400 772 C1394 750 1410 742 1404 722", "none", "#fff", 4, op(.4))
    b += rect(260, 760, 120, 26, "#8a8a92", 4) + line(300, 770, 360, 774, "#d8d8e0", 3)
    b += line(1480, 760, 1520, 820, "#c8c8d0", 4)
    return b

def p14e():
    b = saloon_bg()
    b += rect(0, 720, W, 180, "#dcd4c4") + path("M0 720 L1600 720 L1600 756 L0 756 Z", "#ece6d6") + path("M0 756 C400 784 1200 784 1600 756 L1600 900 L0 900 Z", "#c4bca8")
    # chair beside her: black hat, grey coat
    b += rect(190, 470, 40, 300, "#4a2a20", 6) + rect(190, 470, 280, 40, "#4a2a20", 6)
    b += path("M200 520 C160 640 190 740 210 790 L420 790 C450 700 420 600 410 520 Z", "#8a8c94") + path("M270 520 C300 600 290 680 280 780 L340 780 C350 680 350 600 340 520 Z", "#6e7078")
    b += g(ell(0, 0, 90, 16, "#17141a") + path("M-44 0 C-44 -50 44 -50 44 0 Z", "#17141a") + rect(-44, -10, 88, 6, "#2a2428"), 290, 490, 1.0)
    # the woman, worn, thin, in a flannelette dress, smoking; the table hides her lap
    b += rect(1190, 330, 40, 420, "#4a2a20", 6)
    b += woman(1150, 925, 1.8, -1, dress="#8a8a9c", hair="#3a2a22", style="bun", sit=True, collar="#d8d4cc", arm=[(12, 60), (66, 104)], arm2=[(10, 50), (30, -14)], tilt=-3)
    b += line(1098, 500, 1076, 496, "#f4f0e4", 6) + circ(1072, 495, 4, "#ff7a30") + path("M1070 486 C1090 456 1060 430 1086 400 C1100 380 1090 360 1100 340", "none", "#e8e8ec", 6, op(.4))
    b += rect(0, 718, W, 182, "#dcd4c4") + path("M0 718 L1600 718 L1600 754 L0 754 Z", "#ece6d6") + path("M0 754 C400 782 1200 782 1600 754 L1600 900 L0 900 Z", "#c4bca8")
    b += glow(1000, 740, 220, "#fff", .15)
    # the man's large hand over her thin one; his dark sleeve comes in from the left
    b += path("M520 900 C700 820 820 770 940 724 L964 770 C850 820 760 870 700 900 Z", "#26263a") + rect(924, 722, 50, 52, "#efe9dc", 4, 'transform="rotate(-12 950 748)"')
    b += path("M1060 716 C1070 706 1090 706 1098 714 L1104 724 C1090 730 1070 730 1060 726 Z", "#e8c4a8")
    b += path("M968 724 C990 700 1040 700 1070 712 C1088 720 1086 742 1066 746 C1030 752 990 752 968 744 Z", "#d4a47e") + "".join(path(f"M{1010 + k * 16} 704 l2 40", "none", "#b88a68", 2) for k in range(4))
    b += ell(1016, 712, 40, 8, "#e8b896", op(.6))
    return b

def p14f():
    b = rect(0, 0, W, H, "#2a1c16") + vgrad(0, 0, W, 700, "#6a5040", "#3e2c22")
    b += "".join(rect(40 + k * 110, 0, 40, 700, "#7a5c48", 0, op(.3)) for k in range(15))
    b += vgrad(0, 700, W, 200, "#3a281c", "#150e0a") + "".join(line(0, y, W, y, "#1e140c", 3, op(.5)) for y in (760, 830))
    # window with the lowered slatted shade; the legs of strolling passengers beyond
    b += rect(980, 100, 470, 520, "#2a1810", 8) + vgrad(1000, 120, 430, 480, "#b8a078", "#d8c496")
    for k in range(24):
        b += rect(1000, 120 + k * 20, 430, 4, "#7a6444", 0, op(.8)) + rect(1000, 124 + k * 20, 430, 2, "#e8d8b0", 0, op(.5))
    for x, k, c in ((1060, 1, "#3a3a46"), (1100, -1, "#3a3a46"), (1210, 1, "#5a4a3a"), (1250, -1, "#2a2a32"), (1330, 1, "#4a3a44"), (1370, -1, "#3a3a46")):
        b += path(f"M{x} 440 L{x+k*4} 590 L{x+k*4+18} 590 L{x+18} 440 Z", c, e=op(.5)) + ell(x + k*4 + 12, 592, 20, 6, "#1a1618", op(.5))
    b += path("M1180 420 L1190 440 L1170 590 L1146 590 L1156 440 Z", "#4a4a5a", e=op(.35)) * 0
    b += rect(1000, 600, 430, 16, "#2a1810") + shaft([(1000, 140), (1430, 140), (800, 900), (100, 900)], "#ffe6b0", .2)
    # a narrow berth with a rumpled blanket
    b += rect(90, 540, 760, 50, "#3a2418", 6) + rect(70, 480, 60, 300, "#3a2418") + path("M130 520 C260 470 600 470 840 520 L840 570 L130 570 Z", "#c8c0b0") + path("M160 530 C300 500 500 520 700 506 L840 520 L840 570 L160 570 Z", "#9a8a7a") + ell(220, 500, 90, 26, "#e8e0d0")
    b += path("M330 548 C400 520 480 540 560 520", "none", "#8a7a68", 4) + rect(100, 590, 740, 70, "#2a1a12")
    # a black hat and a grey coat on a hook by the door
    b += rect(880, 110, 14, 30, "#8a6a30") + rect(860, 130, 60, 8, "#8a6a30", 4)
    b += g(ell(0, 0, 78, 14, "#14111a") + path("M-40 0 C-40 -54 40 -54 40 0 Z", "#14111a") + rect(-40, -8, 80, 6, "#2e2832") + path("M-10 -40 q20 -20 40 -8", "none", "#2e2832", 5), 760, 190, 1.0) * 0
    b += path("M780 150 C740 260 756 420 770 560 L880 560 C900 420 900 260 870 150 Z", "#7a7c86") + path("M820 160 C830 300 826 440 830 560", "none", "#5a5c66", 5) + ell(842, 150, 36, 10, "#8a8c96")
    b += g(ell(0, 0, 66, 12, "#14111a") + path("M-36 0 C-36 -46 36 -46 36 0 Z", "#14111a") + rect(-36, -8, 72, 6, "#2e2832"), 830, 134, 1.0)
    # a dress fallen on the floor
    b += path("M300 790 C340 760 460 770 500 800 C520 830 440 850 380 846 C320 842 280 820 300 790 Z", "#5a5a72") + path("M340 800 C380 790 440 796 470 812", "none", "#7a7a94", 5) + path("M300 800 C280 810 270 830 296 840", "none", "#5a5a72", 14)
    b += ell(420, 846, 150, 12, "#000", op(.35))
    b += glow(1215, 380, 420, "#ffd890", .25)
    return b

def p14g():
    b = vgrad(0, 0, W, 520, "#5a6a98", "#c88a70", "#f0b868") + glow(1200, 520, 700, "#ffc070", .5) + cloud(400, 160, 2.4, "#e8a888", .5, 71) + cloud(1000, 120, 2.0, "#f0b090", .45, 72)
    b += hill(520, "#4a3a44", 73, 12) + "".join(rect(x, 400, w, 120, "#3a2c34") + path(f"M{x-4} 400 l{w/2+4} -34 l{w/2+4} 34 Z", "#2a1e26") for x, w in ((1300, 60), (1380, 80), (1480, 50)))
    b += vgrad(0, 520, W, 380, "#8a6a58", "#2a2028") 
    # river water at left, the steamer berthed, large
    b += vgrad(0, 520, 820, 380, "#7a7a98", "#2a2a40") + "".join(path(f"M{x} {y} q20 -6 40 0", "none", "#f0c898", 2, op(.35)) for x, y in ((60, 760), (200, 820), (420, 790), (600, 850), (120, 860), (700, 780), (300, 730)))
    b += steamer(400, 760, .92, 1, lit=True) * 0
    b += g(steamer(0, 0, 1, 1, lit=True, flag=True), 400, 770, .92)
    b += glow(300, 600, 260, "#ffcf70", .25)
    # wooden landing stage and pilings, the quay at right
    b += rect(780, 740, 820, 40, "#4a3426") + rect(780, 770, 820, 130, "#3a2a22") + "".join(rect(x, 740, 16, 120, "#2a1c16") for x in (800, 940, 1080)) + "".join(line(780, 750 + k * 0, 1600, 750, "#2a1c16", 0) for k in range(1)) 
    b += "".join(rect(790 + k * 70, 742, 3, 36, "#2a1c16", 0, op(.5)) for k in range(12))
    b += path("M880 570 L880 740 L780 740 Z", "#2a2028") * 0
    # gangway sloping down from the steamer's deck to the stage
    b += path("M640 700 L880 744 L880 756 L640 714 Z", "#6a4a34") + line(640 + 8, 700 - 60, 880, 744 - 60, "#5a3a28", 3) + line(656, 640, 656, 700, "#5a3a28", 3) + line(880, 684, 880, 744, "#5a3a28", 3)
    # a coarse crowd on the quay (porters, peasants with sacks and baskets, a priest), dark against the sunset
    r = R(77)
    cols = ("#2a2028", "#3a2c30", "#4a3a3c", "#241c24", "#34283a")
    xs = [940 + k * 62 + r.uniform(-14, 14) for k in range(11)]
    for k, x in enumerate(xs):
        yy = 800 + (k % 3) * 22
        b += sil(x, yy, .78 + (k % 3) * .06, r.choice(cols), r.choice((None, "cap", "scarf", "cap")), flip=r.choice((1, -1)), sack=(k % 3 == 0), skirt=(k % 4 == 1))
    b += rect(1380, 760, 80, 70, "#6a4a2a", 3) + rect(1500, 780, 60, 50, "#5a3a22", 3) + circ(1270, 840, 26, "#7a5a34")
    # the small woman in a black hat hurrying down the gangway, seen from behind
    b += g(woman(0, 0, 1, 1, dress="#4a4854", hair="#14111a", style="back", arm=[(-6, 56), (10, 100)], arm2=[(-8, 56), (-4, 100)]), 800, 730, .62)
    b += g(ell(0, 0, 40, 8, "#14111a") + path("M-22 0 C-22 -28 22 -28 22 0 Z", "#14111a"), 802, 730 - 205 * .62 - 12, 1.0)
    # a man's figure at the rail of the upper deck
    b += man(540, 600, .75, -1, coat="#2a2a38", hair="#2a1c18", style="short", moust="#2a1c18", arm=[(14, 60), (40, 70)])
    return b


PICS = {
    "07a_night_station": p07a,
    "07b_sleeping_compartment": p07b,
    "07d_boat_among_lilies": p07d,
    "07e_night_boat_by_forest": p07e,
    "07f_old_magazines": p07f,
    "07h_dining_car": p07h,
    "08a_boy_on_the_floor": p08a,
    "09a_dark_kitchen": p09a,
    "09b_the_road_beggars": p09b,
    "10a_second_class_carriage": p10a,
    "10c_general_study": p10c,
    "10e_night_door": p10e,
    "10f_library_in_the_rain": p10f,
    "10g_morning_in_her_bed": p10g,
    "10h_troika_departure": p10h,
    "11a_window_and_moon": p11a,
    "12a_flat_door": p12a,
    "12b_kitchen_by_the_stove": p12b,
    "13a_cart_in_the_dark": p13a,
    "13b_fire_and_wolves": p13b,
    "14a_volga_in_autumn": p14a,
    "14c_dining_saloon": p14c,
    "14e_back_at_the_table": p14e,
    "14f_cabin_half_light": p14f,
    "14g_landing_at_dusk": p14g,
}

FX = {
    "10f_library_in_the_rain": "rain",
    "07b_sleeping_compartment": "flicker",
    "13b_fire_and_wolves": "flicker",
}

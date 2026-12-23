#!/usr/bin/env python3
"""Art group 01 of A Sportsman's Sketches: I Khor and Kalinitch, II Yermolai and the Miller's Wife, III Raspberry Water, IV The District Doctor, V My Neighbour Radilov."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *


# ---------------------------------------------------------------- local helpers
def sky(top, mid, bot, h=620):
    return vgrad(0, 0, W, h, top, mid, bot)

def sun(x, y, r, col="#ffe6a0", halo="#ffc873"):
    return glow(x, y, r * 5, halo, .55) + circ(x, y, r, col)

def cloud(x, y, s, col="#fbf3e4", o=.95):
    return g(ell(0, 0, 150, 34, col) + ell(-60, -26, 80, 38, col) + ell(30, -40, 90, 46, col) + ell(90, -14, 70, 30, col), x, y, s, 1, op(o))

def stars(seed, n, y1=400):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, y1), r.uniform(1, 2.4), "#f6f0d8", op(f"{r.uniform(.4, .95):.2f}")) for _ in range(n))

def shadow(x, y, rx=60, o=.28):
    return ell(x, y + 4, rx, rx * .16, "#000", op(o))

def pine(x, base, h, col=("#1f3a2c", "#2a4a34")):
    b = rect(x - 5, base - h * .16, 10, h * .16, "#3a2a1c")
    for i in range(5):
        w = h * .30 * (1 - i * .17)
        y = base - h * .1 - i * h * .18
        b += path(f"M{x-w:.0f} {y:.0f} L{x:.0f} {y-h*.3:.0f} L{x+w:.0f} {y:.0f} Z", col[i % 2])
    return b

def birch(x, base, h, leaf=("#c8a84a", "#d8b85a", "#b8984a"), seed=1, bare=False):
    r = R(seed)
    b = path(f"M{x-7} {base} L{x-4} {base-h} L{x+4} {base-h} L{x+7} {base} Z", "#ece6d8")
    for i in range(int(h / 34)):
        yy = base - 20 - i * 34 - r.uniform(0, 12)
        b += rect(x - 6 + r.uniform(-1, 2), yy, r.uniform(5, 8), 4, "#2a2420")
    b += path(f"M{x} {base-h*.7:.0f} q{-30} {-h*.12:.0f} {-46} {-h*.28:.0f} M{x} {base-h*.8:.0f} q{26} {-h*.1:.0f} {44} {-h*.25:.0f}", "none", "#ddd5c4", 4)
    if not bare:
        for _ in range(16):
            b += ell(x + r.uniform(-.2, .2) * h, base - h * .86 + r.uniform(-.14, .12) * h, r.uniform(.05, .09) * h, r.uniform(.03, .06) * h, r.choice(leaf), op(.92))
    return b

def log_hut(x, y, s=1.0, w=300, h=150, roof="#8a7a4a", door=True, win=True, lit=False):
    b = rect(-w / 2, -h, w, h, "#9a6a3a")
    for i in range(int(h / 22)):
        b += line(-w / 2, -h + i * 22 + 11, w / 2, -h + i * 22 + 11, "#6a4524", 4) + ell(-w / 2, -h + i * 22 + 11, 7, 10, "#8a5a2c") + ell(w / 2, -h + i * 22 + 11, 7, 10, "#8a5a2c")
    b += path(f"M{-w/2-34:.0f} {-h+8} L0 {-h-92} L{w/2+34:.0f} {-h+8} Z", roof)
    b += "".join(line(-w / 2 - 20 + k * (w / 6), -h + 2 - k * 0, 0, -h - 86, "#6a5a38", 3, op(.5)) for k in range(7))
    if door:
        b += rect(-w * .12, -h * .62, w * .2, h * .62, "#4a3020")
    if win:
        b += rect(w * .16, -h * .7, 44, 38, "#ffc873" if lit else "#4a5a6a") + rect(w * .16 - 5, -h * .7 - 5, 54, 5, "#e8dcc0") + rect(w * .16 - 5, -h * .7 + 38, 54, 5, "#e8dcc0")
    return g(b, x, y, s)

def fence(x0, x1, y, h=60, col="#7a5a34"):
    b = ""
    for xx in range(int(x0), int(x1), 46):
        b += rect(xx, y - h, 8, h, col)
    return b + rect(x0, y - h * .8, x1 - x0, 6, col) + rect(x0, y - h * .35, x1 - x0, 6, col)

def dog(x, y, s=1.0, flip=1, col="#8a4a2a", lie=False, tongue=False):
    b = ""
    if lie:
        b += ell(0, -22, 50, 20, col) + ell(-38, -14, 22, 14, col) + path("M-60 -16 C-84 -10 -84 -34 -74 -42", "none", col, 8)
        b += ell(50, -18, 24, 16, col) + ell(76, -14, 16, 9, col) + circ(84, -18, 3.5, INK) + ell(46, -4, 24, 8, col)
        b += path("M40 -34 C26 -20 30 -8 42 -8 Z", "#5a2a18")
        if tongue:
            b += path("M80 -8 q4 14 -2 18 q-8 -6 -4 -18 Z", "#e0607a")
    else:
        for a in (-34, -20, 24, 40):
            b += line(a, -38, a + 2, 0, col, 9)
        b += ell(0, -54, 50, 22, col) + path("M-44 -62 C-70 -64 -76 -92 -68 -100", "none", col, 8)
        b += ell(54, -76, 20, 17, col) + ell(76, -72, 17, 10, col) + circ(80, -75, 3.5, INK) + path("M52 -84 C40 -76 40 -58 52 -56 Z", "#5a2a18")
        if tongue:
            b += path("M80 -66 q4 12 -2 16 q-8 -6 -4 -16 Z", "#e0607a")
    return g(b, x, y, s, flip)

def sportsman(x, y, s=1.0, flip=1, sit=False, arm=None, arm2=None, gun=True, tilt=0):
    """The narrator: green shooting coat, cap, gun on the shoulder, game bag."""
    sh = -222 if sit else -262
    hip = -100 if sit else -140
    b = man(0, 0, 1, 1, coat="#4a6a3a", trousers="#5a4a3a", hair="#6a4428", style="short", sit=sit, arm=arm, arm2=arm2, tilt=tilt, moust="#6a4428")
    b += path(f"M-20 {sh-50} C-14 {sh-94} 26 {sh-94} 32 {sh-52} L40 {sh-48} L-20 {sh-44} Z", "#3a4a2c")
    b += path(f"M-30 {sh+10} L30 {hip+10}", "none", "#7a5a34", 6) + ell(-26, hip + 6, 26, 22, "#8a6a3c") + ell(-26, hip - 6, 22, 8, "#6a4a28")
    if gun and not sit:
        b += path(f"M-50 {sh+100} L-40 {sh+70}", "none", "#6a4426", 13) + path(f"M-40 {sh+70} L56 {sh-24}", "none", "#2a2a30", 7)
    return g(b, x, y, s, flip)

def yermolai(x, y, s=1.0, flip=1, arm=None, arm2=None, sit=False, gun=True):
    """Hunter Yermolai: long thin man, yellowish nankeen kaftan with a sash, blue trousers, sheepskin cap, long nose, two bags at the sash."""
    sh = -222 * 1.07 if sit else -262 * 1.07
    hip = -100 if sit else -140 * 1.07
    b = man(0, 0, 1, 1, coat="#c4ac62", trousers="#3a4f8a", hair="#3a2a20", style="short", sit=sit, arm=arm, arm2=arm2, tall=1.07, wide=.9)
    b += path(f"M-38 {hip-6} L40 {hip-6}", "none", "#b03a2c", 9)
    b += path(f"M46 {sh-40+14} L62 {sh-40+30} L46 {sh-40+30} Z", SKIN)  # long nose
    b += path(f"M-22 {sh-42} C-24 {sh-92} 30 {sh-96} 34 {sh-46} L36 {sh-34} L-20 {sh-30} Z", "#5a5048") + ell(6, sh - 54, 32, 10, "#6a6058")
    b += ell(-22, hip + 6, 14, 22, "#7a5a38") + ell(30, hip + 12, 14, 20, "#6a4a30")
    if gun and not sit:
        b += path(f"M-48 {sh+100} L-38 {sh+70}", "none", "#6a4426", 13) + path(f"M-38 {sh+70} L58 {sh-26}", "none", "#2a2a30", 7)
    return g(b, x, y, s, flip)

def peasant(x, y, s=1.0, flip=1, shirt="#8a4a3a", hair="#4a3424", style="short", beard=None, sit=False, arm=None, arm2=None, wide=1.0, tall=1.0, hat=None, trousers="#4a4440", seat=None, moust=None):
    sh = (-222 if sit else -262 * tall)
    b = man(0, 0, 1, 1, coat=shirt, trousers=trousers, hair=hair, style=style, beard=beard, sit=sit, arm=arm, arm2=arm2, wide=wide, tall=tall, shirt="#e8dcc0", seat=seat, moust=moust)
    if hat:
        b += path(f"M-20 {sh-50} C-14 {sh-90} 26 {sh-90} 32 {sh-52} L40 {sh-48} L-20 {sh-44} Z", hat)
    return g(b, x, y, s, flip)

def peasant_woman(x, y, s=1.0, flip=1, dress="#a8484a", sit=False, arm=None, arm2=None, seat=None, hair="#4a3a30", style="scarf", kerchief=None, wide=1.0):
    b = woman(0, 0, 1, 1, dress=dress, hair=kerchief or hair, style=style, sit=sit, arm=arm, arm2=arm2, seat=seat, wide=wide)
    return g(b, x, y, s, flip)

def rod(x, y, tipx, tipy, wx, wy, col="#6a4a2a"):
    return line(x, y, tipx, tipy, col, 5) + path(f"M{tipx} {tipy} L{wx} {wy}", "none", "#e8e0d0", 1.5) + ell(wx, wy + 2, 5, 3, "#c03a2a")


# ================================================================ I. Khor and Kalinitch
def khor_homestead():
    b = sky("#8fb0c8", "#e8dcb0", "#f6e4b8", 560)
    b += sun(1180, 230, 44, "#fff0c0", "#ffd890") + cloud(360, 150, 1.0, "#fff4e0", .85) + cloud(960, 100, .7, "#f8e6cc", .8)
    b += hill(430, "#3e5a40", 4, 20) + hill(480, "#2e4a34", 8, 20)
    b += "".join(pine(xx, 520 + (i % 3) * 8, hh) for i, (xx, hh) in enumerate(((40, 360), (140, 300), (260, 380), (360, 310), (1240, 360), (1350, 300), (1460, 400), (1560, 330), (1180, 280), (700, 250), (1000, 240))))
    b += rect(0, 520, W, 380, "#7a9a4a") + hill(520, "#86a653", 3, 14) + tufts(5, 540, 880, 90, "#5a7a38")
    # path through the clearing
    b += path("M-40 900 C200 800 420 740 640 650 C700 626 740 600 760 580 L800 580 C760 640 700 700 600 760 C400 860 200 900 140 900 Z", "#c8b080")
    # the homestead: several log buildings joined by fences, a long open shed on thin posts in front of the main hut
    b += log_hut(1000, 600, 1.0, 190, 120, "#6a5a38", door=False, win=False)
    b += fence(840, 1180, 612, 56) + fence(1060, 1400, 630, 58)
    b += log_hut(1260, 628, 1.0, 230, 140, "#8a7a4a", door=False, win=True)
    b += log_hut(740, 650, 1.15, 330, 170, "#9a8a54", door=True, win=True)
    # shed (navis) with thin posts
    b += path("M860 548 L1000 520 L1130 548 Z", "#7a6a40") + "".join(rect(xx, 548, 7, 90, "#7a5a34") for xx in (872, 940, 1010, 1080, 1120))
    b += rect(860, 636, 270, 6, "#5a3a20")
    b += figure_pair()
    return b

def figure_pair():
    b = shadow(300, 820, 40) + shadow(430, 830, 46)
    b += dog(160, 836, .75, 1, tongue=True)
    b += sportsman(300, 820, .52, 1)
    b += peasant(430, 830, .55, 1, shirt="#6a5a48", hair="#5a3a28", moust="#5a3a28", hat="#3a3028")  # Polutykin the squire
    # Fedya, the young man at the porch, smiling
    b += shadow(660, 745, 30) + peasant(660, 745, .46, -1, shirt="#9a3a3a", hair="#c89a50", tall=1.0)
    return b

def khor_kalinitch_song():
    b = wall("#7a5a3a", "#6a4a30", "#4a3020", 640)
    b += rect(0, 540, W, 6, "#00000040")
    # icon corner with a little red lamp
    b += rect(1180, 150, 120, 150, "#c79a4a", 4) + rect(1192, 162, 96, 126, "#6a3a2a") + circ(1240, 210, 26, "#e8c890") + path("M1210 290 L1270 290 L1262 250 L1218 250 Z", "#3a5a8a")
    b += glow(1240, 340, 90, "#ff6a40", .5) + circ(1240, 330, 7, "#ff7a50") + line(1240, 300, 1240, 324, "#7a5a30", 3)
    b += rect(60, 180, 190, 160, "#2a3a56") + rect(60, 258, 190, 7, "#3a2418") + rect(150, 180, 7, 160, "#3a2418") + glow(155, 260, 200, "#8a9ac8", .25)
    # bench along the wall and table
    b += rect(1020, 616, 400, 22, "#8a6a3c", 4) + rect(1040, 636, 14, 150, "#6a4a28") + rect(1380, 636, 14, 150, "#6a4a28")
    b += table(560, 600, 380, 190, "#d8c8a0")
    b += samovar(500, 596, .9) + cup(650, 600, .9) + plate(590, 606, "#7a8a4a", .6)
    b += lamp(790, 604, .72, "#c8603c")
    # Khor: thick-set, bald, beard, cheek on his hand, eyes shut
    b += shadow(330, 782, 70)
    b += peasant(330, 786, 1.0, 1, shirt="#8a5a3a", hair="#6a5a48", style="bald", beard=("#6a5646", 52), sit=True, wide=1.18, arm=[(40, 96), (26, -12)], arm2=[(10, 70), (54, 108)], seat=None)
    b += rect(250, 686, 200, 18, "#8a6a3c", 4) + rect(264, 704, 12, 82, "#6a4a28") + rect(420, 704, 12, 82, "#6a4a28")
    # Kalinitch with the balalaika (facing left)
    kb = peasant(0, 0, 1, 1, shirt="#5a7aa8", hair="#a07a50", beard=("#b8946a", 38), sit=True, arm=[(40, 70), (96, 40)], arm2=[(10, 80), (60, 110)], hat=None)
    kb += path("M24 -156 L82 -112 L20 -90 Z", "#c8944a") + circ(46, -124, 7, "#2a1a10") + line(46, -124, 140, -208, "#6a4a2a", 8) + circ(96, -182, 10, SKIN)
    b += shadow(1080, 782, 70) + g(kb, 1110, 786, 1, -1)
    # Fedya laughing at the door, a peasant woman with a pot
    b += peasant(1530, 790, .85, -1, shirt="#9a3a3a", hair="#c89a50", arm=[(20, 70), (30, 120)])
    b += peasant_woman(190, 790, .85, 1, dress="#7a3a4a", arm=[(30, 80), (50, 112)])
    b += g(rect(-5, 0, 10, 10, "#000"), 0, 0, 0) + glow(790, 520, 520, "#ffc873", .3)
    return b


# ================================================================ II. Yermolai and the Miller's Wife
def tyaga_dusk():
    b = sky("#47406a", "#e87a5a", "#ffc87a", 620) + stars(2, 14, 150)
    b += sun(1040, 580, 36, "#ffe6a0", "#ff9a5a")
    b += cloud(420, 190, .9, "#e8a090", .6) + cloud(1280, 260, 1.0, "#d88a80", .55)
    b += hill(600, "#3a3a52", 6, 20) + rect(0, 640, W, 260, "#2e3a30") + hill(640, "#2a362c", 2, 14)
    b += tufts(9, 680, 880, 90, "#3a4a38")
    # birch grove, trunks pale against the glowing sky, left and right and behind
    for i, (xx, hh) in enumerate(((60, 520), (170, 600), (330, 480), (470, 440), (620, 420), (1180, 440), (1300, 500), (1430, 620), (1550, 540), (1030, 380), (900, 360))):
        b += birch(xx, 690 + (i % 3) * 22, hh, ("#5a7a3e", "#6a8a46", "#4a6a38"), i + 3)
    # flying woodcock with long beak
    b += g(ell(0, 0, 18, 8, "#1a1618") + path("M16 -2 L48 -6 L16 2 Z", "#1a1618") + path("M-8 -2 C-18 -24 -2 -30 8 -4 Z", "#1a1618"), 760, 330, 1.0, 1) + g(path("M-8 -2 C-18 -24 -2 -30 8 -4 Z", "#1a1618"), 764, 332, 1.0, 1)
    b += g(ell(0, 0, 14, 6, "#1a1618") + path("M12 -2 L38 -5 L12 2 Z", "#1a1618"), 940, 250, .9, 1)
    # the two hunters at the edge, guns ready
    b += shadow(560, 800, 54) + sportsman(560, 800, .8, 1, arm=[(30, 40), (70, -10)], arm2=[(12, 64), (50, 48)], gun=False)
    b += path("M530 600 L650 480", "none", "#2a2a30", 7) + path("M530 600 L512 620", "none", "#6a4426", 12)
    b += shadow(740, 820, 56) + yermolai(740, 820, .84, 1, arm=[(30, 40), (70, -10)], arm2=[(12, 64), (50, 48)], gun=False)
    b += path("M700 620 L830 495", "none", "#2a2a30", 7) + path("M700 620 L682 640", "none", "#6a4426", 12)
    b += dog(880, 830, .6, 1, lie=True)
    b += rect(0, 0, W, H, "#ff8a40", 0, op(.06))
    return b

def mill_night_fire():
    b = sky("#0e1424", "#1a2238", "#2a3048", 620) + stars(7, 60, 420)
    b += glow(1250, 150, 140, "#d8e0f0", .25) + circ(1250, 150, 30, "#f0f0e0")
    b += hill(520, "#141c24", 4, 30) + rect(0, 560, W, 340, "#161e22")
    # the mill pond, water with reflections
    b += rect(0, 600, W, 90, "#1c2c44") + "".join(line(100 + k * 170, 616 + (k % 3) * 22, 180 + k * 170, 616 + (k % 3) * 22, "#3a5a7a", 3, op(.5)) for k in range(10))
    b += ell(1250, 650, 24, 4, "#f0f0e0", op(.35))
    # the mill: dark building, wheel, dam
    b += rect(980, 330, 320, 290, "#2a2420") + path("M950 340 L1140 240 L1330 340 Z", "#1e1a1a") + rect(1060, 440, 56, 70, "#ffc873", 0, op(.55))
    b += circ(960, 520, 100, "none", 'stroke="#3a2c20" stroke-width="16"') + "".join(line(960, 520, 960 + 100 * math.cos(a * math.pi / 4), 520 + 100 * math.sin(a * math.pi / 4), "#3a2c20", 8) for a in range(8))
    b += rect(780, 600, 180, 28, "#2a2218") + rect(780, 620, 180, 18, "#10202e")
    # trees round the pond (willows)
    b += "".join(tree(xx, 600, hh, "#1a1412", ("#18241c", "#1e2e22", "#14201a"), s) for xx, hh, s in ((90, 280, 3), (230, 220, 4), (1480, 300, 6), (1560, 240, 8)))
    # the shed with hay, dark at the left; the fire under its eave
    b += rect(80, 340, 700, 20, "#1a1210") + path("M40 360 L430 250 L820 360 Z", "#2e2418") + rect(120, 360, 10, 280, "#2a1c12") + rect(740, 360, 10, 280, "#2a1c12")
    b += rect(0, 700, W, 200, "#1c1a18") + ell(300, 720, 280, 60, "#6a5a30", op(.75))
    b += glow(520, 760, 460, "#ff9a40", .55) + glow(520, 790, 160, "#ffd070", .6)
    # sportsman asleep on the hay, dog beside
    b += g(path("M-60 0 C-60 -40 60 -40 70 0 Z", "#4a6a3a") + circ(-76, -14, 22, SKIN) + path("M-98 -20 C-94 -44 -60 -42 -58 -22 Z", "#3a4a2c"), 190, 760, 1.0, 1) + dog(300, 770, .6, 1, lie=True)
    # the fire
    b += shadow(560, 800, 50) + ell(560, 800, 50, 12, "#3a2a20")
    b += path("M530 800 C510 740 548 720 540 690 C566 716 590 744 586 800 Z", "#ff9a30") + path("M544 800 C540 760 556 748 556 730 C572 750 580 770 574 800 Z", "#ffe070")
    b += "".join(path(f"M{560+k*30:.0f} {690-k*20:.0f} q{k*10} -50 -6 -110", "none", "#9a9aa0", 12, op(.14)) for k in (0, 1, 2))
    # Yermolai tossing fir twigs, seated, lit from the side
    b += yermolai(380, 836, .95, 1, sit=True, arm=[(40, 80), (90, 90)], arm2=[(20, 70), (70, 100)], gun=False) + rect(300, 740, 200, 16, "#6a4a2c", 4) + rect(320, 756, 10, 80, "#4a3220")
    # Arina the miller's wife, sitting on an upturned tub, in a kerchief
    b += g(path("M-44 0 L-40 -86 L44 -86 L48 0 Z", "#7a5a34") + ell(0, -86, 44, 10, "#9a7a48") + line(-42, -52, 44, -52, "#3a2a18", 5), 770, 844, 1.0, 1)
    b += shadow(770, 820, 56) + peasant_woman(770, 756, .95, -1, dress="#8a7a68", sit=True, kerchief="#a8886a", arm=[(20, 90), (10, 110)], arm2=[(0, 70), (50, 100)])
    return b


# ================================================================ III. Raspberry Water
def august_heat():
    b = sky("#d8d8b0", "#f6eac0", "#fff4d0", 560)
    b += sun(1180, 120, 60, "#fffbe8", "#fff0c0") + cloud(300, 130, .8, "#fffbe8", .6)
    b += hill(440, "#c8c07a", 6, 22) + hill(500, "#b8b45a", 9, 24)
    # far oat field and haze
    b += rect(0, 500, W, 400, "#c9b25a") + "".join(rect(0, 520 + i * 36, W, 18, "#d8c26a" if i % 2 else "#bfa84c", 0, op(.55)) for i in range(7))
    b += tufts(3, 600, 880, 110, "#a89448")
    b += rect(0, 500, W, 60, "#fff4d0", 0, op(.35))
    # a crooked cut grove: stumps and one old willow in the middle distance
    b += tree(300, 560, 260, "#4a3a28", ("#8a9a4a", "#9aaa56", "#7a8a40"), 3) + tree(1340, 580, 300, "#4a3a28", ("#8a9a4a", "#9aaa56", "#7a8a40"), 8)
    for xx in (620, 700, 780):
        b += ell(xx, 600, 18, 7, "#8a6a40") + rect(xx - 18, 600, 36, 12, "#6a4a2c")
    # the sportsman resting in the shade bush on a hill, dog lying panting
    b += hill(700, "#9aa24c", 5, 14) + rect(0, 720, W, 180, "#9aa24c") + tufts(8, 740, 890, 80, "#7a8a3a")
    b += shadow(940, 790, 130, .22) + ell(940, 800, 220, 40, "#6a7a34", op(.5))
    b += ell(1060, 700, 140, 80, "#58722f") + ell(980, 660, 110, 74, "#4e6a2c") + ell(1130, 650, 100, 66, "#5c7a34")
    b += rect(900, 760, 130, 36, "#7a5a34", 8) + ell(900, 782, 8, 18, "#8a6a3c")
    b += sportsman(960, 774, .9, 1, sit=True, arm=[(30, 90), (44, 130)], arm2=[(10, 80), (20, 124)])
    b += path("M1040 790 L1076 600", "none", "#2a2a30", 7) + path("M1040 790 L1032 802", "none", "#6a4426", 12)
    b += dog(820, 840, .85, 1, lie=True, tongue=True)
    # the heat: quivering lines above the field
    b += "".join(path(f"M{100+k*220} 560 q30 -12 60 0 t60 0", "none", "#fff8d8", 3, op(.4)) for k in range(7))
    return b

def riverbank_fishers():
    b = sky("#a8c0d8", "#f2ecd0", "#fff4d0", 470)
    b += sun(300, 140, 48, "#fffbe8", "#fff0c0") + cloud(1000, 130, .9, "#fffbe8", .7)
    # the far bank: yellow oat field with wormwood, not an ear moving
    b += hill(330, "#bcb870", 3, 14) + rect(0, 340, W, 150, "#d4b84e") + "".join(rect(0, 350 + i * 30, W, 14, "#c6aa44" if i % 2 else "#dcc25a", 0, op(.6)) for i in range(5))
    b += "".join(path(f"M{xx} 440 l-6 -30 M{xx} 440 l8 -26", "none", "#8a9a68", 3) for xx in range(60, 1560, 130))
    # the river with a peasant horse standing knee-deep
    b += vgrad(0, 480, W, 190, "#7aa4b8", "#4a7a92") + "".join(line(60 + k * 150, 520 + (k * 37) % 120, 130 + k * 150, 520 + (k * 37) % 120, "#d8ecf0", 3, op(.45)) for k in range(11))
    b += g(horse(0, 0, .5, 1, "#8a6a4a"), 1180, 560, 1, -1) + ell(1180, 566, 100, 8, "#4a7a92", op(.7))
    b += ell(480, 600, 14, 10, "#e8e0c8") + path("M480 590 q6 -12 14 0", "none", "#c8d8e0", 2)
    # near bank: dark shade of a willow bush, grass
    b += rect(0, 670, W, 230, "#6a7a3a") + tufts(11, 690, 890, 90, "#4a6a30") + hill(670, "#5a7a34", 4, 10)
    # the shady bush behind the sitters
    b += "".join(ell(xx, yy, rx, ry, c) for xx, yy, rx, ry, c in ((420, 520, 170, 110, "#34522c"), (260, 560, 150, 100, "#2e4a28"), (560, 540, 150, 100, "#3a5a30"), (700, 500, 140, 90, "#34522c")))
    b += shadow(560, 790, 280, .3)
    # Tuman (older, grey, kaftan) and Stepushka (small, thin, with the wicker creel) fishing; the sportsman beside them
    b += rod(530, 650, 800, 560, 840, 700) + rod(640, 690, 900, 590, 940, 710, "#7a5a34")
    b += peasant(500, 792, 1.0, 1, shirt="#6a6a7a", hair="#a8a498", style="short", beard=("#b8b4a4", 44), sit=True, arm=[(40, 80), (80, 60)], arm2=[(10, 70), (60, 110)], hat="#4a4640")
    b += rect(450, 714, 130, 20, "#7a5a34", 4)
    b += peasant(690, 802, .72, 1, shirt="#9a8a5a", hair="#8a7a5a", sit=True, tall=1.0, arm=[(30, 80), (60, 70)], arm2=[(10, 70), (40, 110)], trousers="#5a5a50")
    b += ell(780, 790, 40, 24, "#b8944a") + ell(780, 776, 30, 8, "#8a6a30") + line(750, 790, 810, 790, "#7a5a28", 3)
    b += sportsman(240, 800, .95, 1, sit=True, arm=[(30, 90), (50, 124)], arm2=[(10, 80), (24, 124)]) + rect(190, 722, 130, 20, "#7a5a34", 4)
    b += dog(380, 850, .7, 1, lie=True)
    # Vlas, tiny, coming along the bank from the right
    b += shadow(1330, 690, 20) + peasant(1330, 692, .32, -1, shirt="#8a6a50", hair="#5a4a38", beard=("#6a5a4a", 24), hat="#4a4640") + path("M1316 540 q-10 -30 -3 -50", "none", "#8a7a5a", 2)
    return b


# ================================================================ IV. The District Doctor
def inn_room():
    b = wall("#6a5a44", "#5e4e3a", "#3a2418", 640)
    b += window(1010, 150, 220, 280, sky=("#3a4066", "#c88a60"), rain=True, seed=3, curtain="#5a3a3a", garden=False)
    b += frame(300, 170, 150, 190, "#4a5a50") + frame(520, 220, 100, 130, "#5a4a3a")
    # iron bed with the sick sportsman propped on pillows, a mustard plaster
    b += rect(1070, 520, 440, 50, "#b8a888", 8) + rect(1060, 440, 26, 340, "#3a3a44") + rect(1500, 480, 26, 300, "#3a3a44") + rect(1070, 570, 440, 18, "#2a2a30")
    b += ell(1130, 530, 70, 30, "#e8e0d0")
    b += g(head(0, 0, "#6a4428", "short", None, "#6a4428"), 1136, 468, 1.0, 1) + path("M1100 540 C1100 470 1170 470 1180 540 Z", "#d8d0e0")
    b += path("M1090 570 C1100 512 1200 508 1240 536 L1500 536 L1500 640 L1090 640 Z", "#8a3a3a") + path("M1090 560 L1500 560", "none", "#a85a50", 6)
    b += g(path("M-4 -60 L-4 0 M4 -60 L4 0", "none", "#fff", 0), 0, 0, 0)
    b += rect(0, 770, W, 130, "#2a1a14", 0, op(.4))
    # table with candle, teapot and glasses
    b += table(620, 580, 300, 190, "#cfc3a0") + candle(560, 586, 1.0) + cup(700, 584, .9) + cup(660, 590, .9)
    b += g(ell(0, -20, 34, 28, "#c8a860") + rect(-6, -62, 12, 12, "#9a7a38") + path("M30 -30 q30 -4 24 -30", "none", "#c8a860", 8), 760, 590, .9)
    # the district doctor: small, thin, black-haired, a dark frock coat, taking snuff
    b += shadow(300, 792, 60) + rect(214, 652, 160, 18, "#6a4a2c", 4) + rect(222, 670, 12, 120, "#4a3220") + rect(350, 670, 12, 120, "#4a3220")
    b += peasant(300, 796, .88, 1, shirt="#2a2a34", hair="#14101a", sit=True, arm=[(36, 70), (66, 16)], arm2=[(10, 80), (50, 112)], trousers="#2a2a34", wide=.85)
    b += glow(560, 500, 380, "#ffc873", .45)
    return b

def sickroom_night():
    b = wall("#3a3040", "#32283a", "#241a1a", 660)
    b += rect(0, 0, W, H, "#0a0814", 0, op(.2))
    b += window(120, 160, 190, 260, sky=("#0e1428", "#26324c"), rain=False, seed=4, curtain="#3a2a3a", garden=False)
    # icon with a small lamp in the corner
    b += rect(1360, 150, 100, 130, "#c79a4a", 4) + rect(1371, 161, 78, 108, "#5a2a22") + circ(1410, 205, 22, "#d8b880") + glow(1410, 300, 110, "#ff6a40", .55) + circ(1410, 296, 6, "#ff8a60")
    # the bed: pillow on the left, the girl on her back, face up, hair loose
    b += rect(700, 560, 520, 40, "#6a5a4a", 6) + rect(690, 520, 24, 260, "#3a2a22") + rect(1210, 560, 24, 220, "#3a2a22")
    b += ell(770, 548, 70, 24, "#e8e0d4")
    b += f'<g transform="translate(776 534) rotate(-90)">{head(0, 0, "#7a4a2a", "long")}</g>'
    b += path("M720 560 C760 520 820 536 840 560 L1210 560 L1210 600 L720 600 Z", "#c8c0d4") + path("M850 560 C900 536 1000 540 1210 560", "none", "#a8a0b8", 5)
    b += rect(690, 592, 540, 14, "#241a1a", 0, op(.4))
    # the doctor on a stool at her bedside, hand on her wrist, watching; the lamp glow on him
    b += rect(470, 686, 120, 16, "#6a4a2c", 4) + rect(480, 702, 10, 84, "#4a3220") + rect(570, 702, 10, 84, "#4a3220")
    b += shadow(530, 790, 56) + peasant(530, 790, 1.0, 1, shirt="#22222c", hair="#14101a", sit=True, arm=[(60, 88), (134, 46)], arm2=[(10, 90), (60, 112)], trousers="#22222c", wide=.88)
    # the mother standing at the door in shadow, hands clasped
    b += rect(1230, 220, 150, 560, "#14101a", 6) + rect(1244, 236, 122, 540, "#1c1820")
    b += peasant_woman(1500, 790, .98, -1, dress="#4a4056", kerchief="#6a5a5a", arm=[(10, 70), (-8, 100)], arm2=[(0, 60), (-14, 96)])
    # candle on a small table at the bed's foot
    b += rect(1010, 640, 8, 140, "#4a3220") + rect(970, 634, 96, 12, "#6a4a2c", 4) + candle(1018, 634, .8)
    b += glow(1018, 600, 560, "#ffb860", .42) + glow(660, 560, 260, "#ffc873", .25)
    return b


# ================================================================ V. My Neighbour Radilov
def linden_garden():
    b = sky("#9aa8b0", "#d8cfb0", "#efe0b8", 520)
    b += cloud(420, 130, 1.0, "#e8e4d8", .7) + cloud(1200, 90, .8, "#e8e4d8", .6)
    b += rect(0, 480, W, 420, "#8a8a4a") + hill(470, "#9a9a52", 4, 18)
    # the old estate, half gone: a stone outbuilding in ruins and the manor roof through the leaves
    b += house(1000, 540, .55, "#cfc4a8", "#7a5a40")
    b += path("M180 560 L180 440 L240 420 L300 450 L330 560 Z", "#a89a80") + path("M180 560 L180 500 L210 470 L260 500 L260 560 Z", "#4a4038") + rect(150, 556, 220, 14, "#7a6a50", 0, op(.5))
    # the alley of old lindens drawn in perspective toward a vanishing point
    for k, xx in enumerate((120, 330, 520, 660, 760)):
        s = .5 + (4 - k) * .12 if False else 1
    for xx, base, hh, sd in ((20, 880, 760, 1), (1580, 880, 760, 2), (250, 740, 520, 3), (1350, 740, 520, 4), (430, 650, 370, 5), (1190, 650, 370, 6), (560, 600, 270, 7), (1070, 600, 270, 8)):
        b += tree(xx, base, hh, "#3a2c22", ("#c8a03a", "#d8b44a", "#a8782a", "#b88a30"), sd)
    # fallen golden leaves and the avenue path
    b += path("M760 560 L880 560 L1180 900 L500 900 Z", "#b8a070", None, 0, op(.8))
    r = R(31)
    b += "".join(ell(r.uniform(0, W), r.uniform(600, 890), 9, 4, r.choice(["#d8a83a", "#c88a2a", "#b87a24"]), op(.85)) for _ in range(120))
    # the sportsman and Yermolai, small, with the dog; a woodcock bursting out of a bush
    b += ell(640, 746, 60, 30, "#6a5a2a") + ell(670, 730, 50, 30, "#7a6a30")
    b += g(ell(0, 0, 16, 8, "#4a3a28") + path("M14 -2 L40 -4 L14 2 Z", "#4a3a28"), 700, 650, 1.0, 1)
    b += shadow(900, 840, 56) + sportsman(900, 836, .66, -1, gun=False, arm=[(30, 40), (66, -6)], arm2=[(12, 64), (50, 48)])
    b += path("M880 650 L790 570", "none", "#2a2a30", 7)
    b += shadow(1040, 850, 56) + yermolai(1040, 850, .72, -1, arm=[(10, 70), (22, 118)], arm2=[(-8, 62), (4, 112)])
    b += dog(780, 850, .6, 1)
    return b

def fyodor_dance():
    b = wall("#8a6a48", "#7a5a3c", "#4a2c20", 640)
    b += window(100, 160, 210, 300, sky=("#4a4a70", "#c8905a"), rain=False, seed=6, curtain="#6a3a3a")
    b += frame(520, 140, 140, 170, "#4a5a50") + frame(1020, 150, 170, 120, "#5a4a3a") + frame(1260, 130, 110, 150, "#4a5a50")
    b += rug(760, 790, 420, "#6e2a2c")
    # the sofa with the old mother
    b += rect(350, 520, 340, 240, "#5a3a2c", 12) + rect(330, 640, 380, 130, "#6a4636", 14) + rect(310, 600, 50, 170, "#5a3a2c", 12) + rect(680, 600, 50, 170, "#5a3a2c", 12)
    b += peasant_woman(520, 700, 1.0, 1, dress="#6a4a34", sit=True, kerchief="#e8e4dc", style="short", arm=[(10, 80), (20, 108)], arm2=[(0, 70), (30, 104)])
    b += rect(460, 580, 80, 30, "#e8e4dc", 0, op(0))
    # Fyodor Mikheich the old dancer: small bald head, long nankeen coat, fiddle at the chest, bow held by the middle
    fb = peasant(0, 0, 1, 1, shirt="#b8a468", hair="#8a7a6a", style="bald", arm=[(40, 66), (90, 36)], arm2=[(0, 80), (50, 52)], trousers="#8a7a50", wide=.8)
    fb += path("M60 -230 C80 -240 100 -226 96 -202 C92 -180 70 -178 60 -192 Z", "#8a4a22") + line(76, -206, 104, -250, "#4a2a14", 5) + line(30, -200, 150, -182, "#d8c8a0", 3)
    fb += path("M-30 -150 L-44 -20 L14 -20 L26 -150 Z", "#b8a468", None, 0, op(.85))
    b += shadow(920, 790, 60) + g(fb, 920, 794, 1.0, 1)
    b += shadow(840, 790, 10, .0)
    # the master Radilov: tall, moustached, grave; seated, facing the dancer
    b += rect(1190, 690, 170, 16, "#5a3a2a", 6) + rect(1196, 704, 12, 90, "#3a2418") + rect(1344, 704, 12, 90, "#3a2418") + rect(1344, 540, 14, 160, "#5a3a2a", 6)
    b += shadow(1280, 792, 70) + peasant(1280, 796, 1.0, -1, shirt="#2e2e3a", hair="#2a2018", moust="#2a2018", sit=True, arm=[(20, 90), (50, 100)], arm2=[(10, 70), (40, 106)], trousers="#2a2830", tall=1.04)
    # a round table with a lamp and tea at right
    b += table(1480, 640, 200, 160, "#d0c4a0") + lamp(1480, 642, .7, "#c8603c") + cup(1420, 646, .8)
    b += glow(1480, 520, 560, "#ffc873", .3)
    return b


ITEMS = [
 dict(name="s01_khor_homestead", fn=khor_homestead, part="I", para=1, alt="Two hunters and a dog cross a sunny forest clearing toward Khor's lone homestead of log huts joined by fences, a young man smiling at the porch.",
      focus=[[0.5, 0.55], [0.25, 0.85], [0.62, 0.7]], fx=None, fig=None, art_part=True),
 dict(name="s01_khor_kalinitch_song", fn=khor_kalinitch_song, part="I", para=61, alt="In the lamplit hut Kalinitch plays the balalaika and sings while Khor, cheek on his hand and eyes shut, joins in sadly; Fedya laughs at the door.",
      focus=[[0.5, 0.6], [0.2, 0.62], [0.7, 0.6]], fx="flicker", fig={"caption": "Khor and Kalinitch sing", "caption_ru": "Хорь и Калиныч поют"}, art_part=False),
 dict(name="s02_tyaga_dusk", fn=tyaga_dusk, part="II", para=1, alt="At sunset on the edge of a birch grove the sportsman and Yermolai stand with guns ready, a woodcock flying across the glowing sky.",
      focus=[[0.5, 0.55], [0.4, 0.75], [0.55, 0.35]], fx=None, art_part=True, fig=None),
 dict(name="s02_mill_night_fire", fn=mill_night_fire, part="II", para=16, alt="Night at the mill pond: Yermolai tosses fir twigs on the fire while the miller's wife sits on a tub; the sportsman sleeps on the hay in the shed.",
      focus=[[0.4, 0.8], [0.25, 0.85], [0.7, 0.4]], fx="flicker", fig={"caption": "By the fire at the mill", "caption_ru": "У костра возле мельницы"}, art_part=False),
 dict(name="s03_august_heat", fn=august_heat, part="III", para=1, alt="A burning August noon: the sportsman rests in the bush shade with his gun leaning near, his dog lying with its tongue out, the oat fields shimmering.",
      focus=[[0.55, 0.65], [0.6, 0.85], [0.3, 0.45]], fx=None, art_part=True, fig=None),
 dict(name="s03_riverbank_fishers", fn=riverbank_fishers, part="III", para=29, alt="In the shade of a bush on a sultry day old Tuman and thin Stepushka fish beside the sportsman; across the river a yellow oat field, a horse knee-deep, and Vlas far off.",
      focus=[[0.45, 0.65], [0.3, 0.8], [0.8, 0.7]], fx=None, fig={"caption": "Fishing in the August heat", "caption_ru": "Рыбалка в августовский зной"}, art_part=False),
 dict(name="s04_inn_room", fn=inn_room, part="IV", para=1, alt="Autumn evening in a town inn: the feverish sportsman sits in bed under a red blanket; the thin little district doctor takes snuff by a candle and tea.",
      focus=[[0.5, 0.6], [0.2, 0.65], [0.8, 0.6]], fx="flicker", art_part=True, fig=None),
 dict(name="s04_sickroom_night", fn=sickroom_night, part="IV", para=7, alt="By night in a dim room the doctor sits by the bed where the sick girl lies, taking her wrist; her mother stands in the shadows near a candle and the icon lamp.",
      focus=[[0.5, 0.65], [0.35, 0.7], [0.88, 0.7]], fx="flicker", fig={"caption": "A night at the sick girl's bed", "caption_ru": "Ночь у постели больной"}, art_part=False),
 dict(name="s05_linden_garden", fn=linden_garden, part="V", para=1, alt="An old overgrown garden of golden lindens in autumn, a half-ruined outbuilding and a manor roof among them; the sportsman, Yermolai and the dog; a woodcock rises.",
      focus=[[0.5, 0.6], [0.6, 0.85], [0.42, 0.78]], fx="leaves", art_part=True, fig=None),
 dict(name="s05_fyodor_dance", fn=fyodor_dance, part="V", para=22, alt="In Radilov's lamplit drawing room old Fyodor Mikheich dances with his fiddle held at the chest; Radilov sits watching and the frail old mother nods on the sofa.",
      focus=[[0.5, 0.65], [0.58, 0.7], [0.82, 0.7]], fx="flicker", fig={"caption": "Fyodor Mikheich dances", "caption_ru": "Пляска Федора Михеича"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_01.json", "w"), ensure_ascii=False, indent=1)
    print(len(ITEMS), "pictures")

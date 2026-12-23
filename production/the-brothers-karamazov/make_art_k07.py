#!/usr/bin/env python3
"""The Brothers Karamazov, segment 07 (10.III-11.VI): nine illustrations."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

# ------------------------------------------------------------ helpers
def boy(x, y, s=1.0, flip=1, **k):   # a schoolboy drawn as a small man (chars.boy is a child in a dress)
    k.setdefault("coat", "#4a5260"); k.setdefault("trousers", "#26262e")
    return man(x, y, s * .66, flip, hair="#6a5a40", style="short", wide=.8, tall=.9, **k)

def fence(x0, x1, base, h=110, col="#6a5238", o=1):
    b = ""
    for x in range(int(x0), int(x1), 34):
        b += rect(x, base - h, 22, h, col, 3, op(o)) + path(f"M{x} {base-h} l11 -12 l11 12 Z", col, None, 0, op(o))
    return b + rect(x0, base - h * .72, x1 - x0, 12, "#4a3826", 0, op(o)) + rect(x0, base - h * .3, x1 - x0, 12, "#4a3826", 0, op(o))

def wood_house(x, y, w, h, wall_="#9a7a52", roof="#5a4030", lit=False, snow=True, doors=1):
    b = rect(x, y - h, w, h, wall_)
    for yy in range(int(y - h + 18), int(y), 22): b += line(x, yy, x + w, yy, "#00000025", 2)
    b += path(f"M{x-24} {y-h} L{x+w/2} {y-h-w*.28:.0f} L{x+w+24} {y-h} Z", roof)
    if snow: b += path(f"M{x-24} {y-h} L{x+w/2} {y-h-w*.28:.0f} L{x+w+24} {y-h} L{x+w+14} {y-h-6} L{x+w/2} {y-h-w*.28-8:.0f} L{x-14} {y-h-6} Z", "#e8ecf0", None, 0, op(.9))
    n = max(2, int(w // 110))
    for i in range(n):
        wx = x + 30 + i * (w - 60) / n
        b += rect(wx, y - h * .72, 40, 50, "#ffcf7a" if lit else "#3c4450", 3) + line(wx + 20, y - h * .72, wx + 20, y - h * .72 + 50, wall_, 4) + rect(wx - 6, y - h * .72 - 6, 52, 6, "#4a3826")
    return b

def smoke(x, y, n=7, col="#cfd4dc", o=.5, seed=2):
    r = R(seed); b = ""
    for i in range(n):
        b += ell(x + i * 14 + r.uniform(-8, 8), y - i * 30, 24 + i * 7, 18 + i * 4, col, op(f"{o*(1-i/n):.2f}"))
    return b

def snow_patches(seed, y0, y1, n, col="#e9eef2"):
    r = R(seed); b = ""
    for _ in range(n):
        b += ell(r.uniform(0, W), r.uniform(y0, y1), r.uniform(40, 130), r.uniform(5, 14), col, op(".8"))
    return b

def flakes(seed, n, col="#fff"):
    r = R(seed); b = ""
    for _ in range(n):
        b += circ(r.uniform(0, W), r.uniform(0, H), r.uniform(1.5, 3.5), col, op(f"{r.uniform(.4,.9):.2f}"))
    return b

def bare_tree(x, base, h, col="#3a2c24", seed=1):
    r = R(seed)
    b = path(f"M{x-8} {base} L{x-3} {base-h*.6:.0f} L{x+3} {base-h*.6:.0f} L{x+8} {base} Z", col)
    for i in range(9):
        a = r.uniform(-1.1, 1.1); L = h * r.uniform(.25, .45); y0 = base - h * r.uniform(.45, .95)
        b += path(f"M{x} {y0:.0f} q{math.sin(a)*L*.5:.0f} {-L*.5:.0f} {math.sin(a)*L:.0f} {-L*.8:.0f}", "none", col, 5 if i < 4 else 3)
    return b

def cart(x, y, s=1.0, flip=1, load="#c9a35a"):
    b = rect(-90, -86, 180, 30, "#6a4a2c", 4) + path("M-90 -86 L-80 -130 L80 -130 L90 -86 Z", load) + circ(-52, -30, 34, "#2e2018") + circ(-52, -30, 22, "#7a5a3a") + circ(56, -30, 34, "#2e2018") + circ(56, -30, 22, "#7a5a3a")
    b += line(90, -70, 170, -50, "#4a3220", 8)
    return g(b, x, y, s, flip)

def stall(x, y, w, col="#8a3a2c", goods=("#d9b25a", "#b7452e", "#8aa05a")):
    b = rect(x, y - 150, 8, 150, "#4a3220") + rect(x + w - 8, y - 150, 8, 150, "#4a3220") + rect(x - 10, y - 110, w + 20, 12, "#5a4028")
    b += path(f"M{x-14} {y-150} L{x+w+14} {y-150} L{x+w+30} {y-186} L{x-30} {y-186} Z", col)
    for i in range(int(w // 36)): b += circ(x + 20 + i * 36, y - 124, 14, goods[i % 3])
    b += rect(x, y - 98, w, 98, "#6a4a30", 0, op(.85))
    return b

def icon_corner(x, y, s=1.0, lamp_on=True):
    b = rect(-60, -140, 120, 160, "#5a3a24", 4) + rect(-46, -126, 92, 132, "#c79a4a", 3) + rect(-34, -112, 68, 100, "#6a3a2a") + circ(0, -86, 18, "#e8c08a") + path("M-26 -66 L26 -66 L22 -20 L-22 -20 Z", "#3a4a6a")
    b += path("M-60 -144 L60 -144 L40 -170 L-40 -170 Z", "#7a4a28") + line(0, -150, 0, -112, "#c79a4a", 0)
    out = g(b, x, y, s)
    if lamp_on: out = glow(x, y - 20 * s, 150 * s, "#ffc060", .5) + out + circ(x + 78 * s, y - 40 * s, 8 * s, "#ff9a3a") + line(x + 78 * s, y - 130 * s, x + 78 * s, y - 50 * s, "#3a2a1c", 2)
    return out

def iron_bed(x, y, w=380, h=130, blanket="#7a8aa0", pillow="#efe9dc"):
    b = rect(x, y - h - 40, 18, h + 40, "#2a2a30") + rect(x + w - 18, y - h, 18, h, "#2a2a30") + rect(x, y - h, w, 30, "#3a3a44", 6)
    b += rect(x + 12, y - h - 30, w - 24, 44, "#d6d2c6", 14) + ell(x + 80, y - h - 24, 64, 26, pillow) + path(f"M{x+120} {y-h-20} L{x+w-10} {y-h-14} L{x+w-10} {y-h+22} L{x+120} {y-h+22} Z", blanket)
    b += rect(x + 8, y - 12, 12, 12, "#2a2a30") + rect(x + w - 20, y - 12, 12, 12, "#2a2a30")
    return b

def stove_bench(x, y):
    return rect(x, y - 60, 220, 14, "#6a4a2c") + rect(x + 10, y - 46, 12, 46, "#4a3220") + rect(x + 198, y - 46, 12, 46, "#4a3220")

def gate_lamp(x, y, s=1.0):
    return glow(x, y - 150 * s, 220 * s, "#ffcf6a", .6) + g(rect(-4, -150, 8, 150, "#2a2622") + rect(-16, -192, 32, 44, "#ffe29a", 3) + path("M-22 -192 L22 -192 L0 -214 Z", "#2a2622"), x, y, s)

# ------------------------------------------------------------ 1  Kolya and Smurov cross the frosty market square
def market_frost():
    b = vgrad(0, 0, W, 520, "#b9c4d0", "#d7dde0", "#ece6d6")
    b += glow(1200, 300, 460, "#fff3d2", .4)
    b += hill(380, "#aeb9c4", 4, 14) + hill(420, "#9ca8b0", 7, 12)
    # far wooden houses and the cathedral
    b += wood_house(60, 470, 240, 120, "#8a6a48", "#6a5a52") + wood_house(1300, 470, 260, 130, "#a08258", "#5a4a44", lit=True)
    b += rect(700, 190, 110, 280, "#e8e0cc") + path("M690 190 L755 120 L820 190 Z", "#4a6a8a") + circ(755, 105, 26, "#d9b25a") + rect(748, 70, 14, 40, "#d9b25a") + rect(720, 270, 70, 90, "#8a9aaa", 4)
    b += rect(560, 330, 400, 140, "#e8e0cc") + rect(600, 360, 40, 70, "#8a9aaa", 4) + rect(880, 360, 40, 70, "#8a9aaa", 4)
    b += smoke(1420, 330, 7, "#d0d4da", .45) + smoke(180, 350, 6, "#d0d4da", .4, 5)
    b += rect(0, 470, W, 430, "#bcb6a6") + vgrad(0, 470, W, 430, "#c9c3b2", "#a59f8e")
    b += snow_patches(3, 490, 880, 24)
    b += tufts(9, 520, 860, 20, "#8a826a")
    # market arcade with stalls
    b += stall(180, 560, 150) + stall(380, 556, 140, "#3f6a58", ("#e8c050", "#c4502e", "#d89a3a")) + stall(1100, 560, 160, "#7a3a5a")
    b += cart(1000, 600, .9, -1) + horse(1210, 612, .55, -1)
    # market women under the booth
    for mx, col in ((240, "#9a3a3a"), (450, "#3a6a8a"), (1180, "#7a5a8a")):
        b += woman(mx, 560, .62, dress=col, hair="#3a2a20", style="bun")
    b += peasant(1300, 650, .9, -1)
    b += bare_tree(80, 760, 360, seed=3) + bare_tree(1520, 700, 300, seed=6)
    # the boys, foreground
    b += ell(660, 800, 130, 18, "#000", op(.2))
    b += kolya(600, 800, 1.55) + boy(740, 806, 1.4)
    b += flakes(11, 40)
    return b

# ------------------------------------------------------------ 2  Kolya waits at the fence for Alyosha
def fence_waiting():
    b = vgrad(0, 0, W, 560, "#aeb9c6", "#cdd4d8", "#e4dfd2")
    b += glow(300, 260, 380, "#fff0cc", .35)
    b += hill(430, "#a6b0b6", 3, 16)
    b += rect(0, 500, W, 400, "#cfc9ba") + vgrad(0, 500, W, 400, "#d4cebf", "#aaa493")
    b += snow_patches(5, 520, 880, 20)
    b += wood_house(980, 560, 460, 230, "#9a7a52", "#5a4034", lit=True) + smoke(1250, 260, 8, "#d0d4da", .5)
    b += fence(0, 980, 640, 120, "#7a5a3a") + fence(1440, 1600, 640, 120, "#7a5a3a")
    b += bare_tree(180, 640, 340, seed=2) + bare_tree(900, 640, 280, seed=8)
    # a gate in the fence
    b += rect(520, 520, 150, 120, "#5a4028", 4) + rect(530, 530, 130, 100, "#7a5a3a", 3)
    # Kolya leaning on the fence, small proud pose; a dog Perezvon at his feet
    b += kolya(420, 790, 1.6, arm=[(18, 62), (30, 110)], arm2=[(10, 66), (24, 112)])
    # shaggy dog
    b += ell(580, 780, 50, 22, "#7a6a5a") + circ(626, 756, 22, "#6a5a4a") + path("M638 740 l22 8 l-14 14 Z", "#3a2e26") + path("M545 770 q-30 -22 -20 -48", "none", "#6a5a4a", 9) + rect(552, 786, 8, 24, "#5a4a3c") + rect(596, 786, 8, 24, "#5a4a3c")
    # Alyosha, far, coming along the street
    b += alyosha(1140, 840, 1.0, -1)
    b += flakes(21, 30)
    return b

# ------------------------------------------------------------ 3  Ilyusha's room with the boys
def room_boys():
    b = wall("#7d6a4e", "#6a5640", "#4a3424", 640)
    b += rect(0, 0, W, 60, "#00000030")
    b += window(1160, 150, 280, 300, ("#aab4c0", "#d4d8da"), rain=False, curtain=None, garden=False)
    b += icon_corner(260, 330, 1.5)
    b += iron_bed(140, 700, 400, 110, "#6a7a96") + ilyusha(300, 640, 1.0, sit=True) if False else ""
    # Ilyusha's little bed under the icons
    b += rect(120, 560, 440, 40, "#4a3220", 6) + rect(120, 600, 18, 120, "#4a3220") + rect(542, 600, 18, 120, "#4a3220")
    b += rect(140, 520, 400, 44, "#8a96ac", 14) + ell(200, 512, 70, 26, "#efe9dc") + path("M260 520 L540 524 L540 560 L260 560 Z", "#6a7a96")
    b += ilyusha(212, 540, .9, sit=True, arm=[(14, 60), (40, 70)]) if False else ""
    b += ell(210, 480, 36, 32, SKIN) + path("M176 470 Q210 430 246 468 L246 456 Q210 420 176 456 Z", "#8a6a44")
    b += table(900, 640, 400, 150, "#d8cbb0") + samovar(1000, 650, .6) + cup(850, 655, .8)
    b += kolya(780, 800, 1.45, -1) + boy(980, 806, 1.3, -1) + boy(1100, 810, 1.25, -1) + alyosha(640, 810, 1.55)
    b += snegiryov(430, 820, 1.55, 1)
    b += glow(820, 380, 380, "#ffe0a0", .22)
    # the dog Perezvon on the floor
    b += ell(920, 840, 60, 22, "#7a6a5a") + circ(978, 818, 24, "#6a5a4a") + path("M990 800 l24 8 l-14 16 Z", "#3a2e26")
    return b

# ------------------------------------------------------------ 4  The Perezvon trick: meat on the nose
def perezvon_trick():
    b = wall("#8a7554", "#74603e", "#4a3424", 640)
    b += window(1250, 160, 240, 280, ("#b6bec8", "#dadcdc"), rain=False, curtain=None, garden=False)
    b += icon_corner(230, 320, 1.4)
    b += rect(70, 570, 400, 36, "#4a3220", 6) + rect(70, 606, 16, 110, "#4a3220") + rect(454, 606, 16, 110, "#4a3220")
    b += rect(90, 530, 360, 44, "#8a96ac", 14) + ell(150, 520, 64, 24, "#efe9dc") + path("M210 530 L450 534 L450 570 L210 570 Z", "#6a7a96")
    b += circ(168, 490, 34, SKIN) + path("M136 484 Q168 440 204 480 L204 466 Q168 430 136 470 Z", "#8a6a44")
    # the captain's wife in a chair with the toy cannon on her lap
    b += woman(1040, 800, 1.5, -1, dress="#6a5a74", hair="#8a8478", style="bun", sit=True, seat="#6a4a2c")
    b += rect(1005, 560, 70, 18, "#4a3a2c") + circ(1020, 578, 12, "#2a2622") + circ(1066, 578, 12, "#2a2622")
    # the dog standing still with a morsel on its nose
    b += rect(560, 760, 10, 40, "#5a4a3c") + rect(670, 760, 10, 40, "#5a4a3c") + rect(588, 764, 10, 40, "#6a5a4a") + rect(648, 764, 10, 40, "#6a5a4a")
    b += ell(620, 740, 78, 38, "#7a6a5a") + path("M690 726 L740 700 L760 722 L704 756 Z", "#6a5a4a") + circ(752, 716, 6, "#1a1210") + path("M700 708 l-20 -26 l32 8 Z", "#3a2e26")
    b += ell(764, 704, 9, 6, "#b8483a")
    b += path("M552 724 q-34 -30 -24 -62", "none", "#6a5a4a", 11)
    b += kolya(840, 810, 1.6, -1, arm=[(30, 62), (60, 50)]) + boy(500, 816, 1.2) + boy(420, 822, 1.2)
    b += alyosha(1180, 820, 1.55, -1) + snegiryov(930, 830, 1.5, -1)
    b += glow(780, 440, 340, "#ffe0a0", .2)
    return b

# ------------------------------------------------------------ 5  Alyosha and Kolya in the passage (the doctor's carriage waits outside)
def passage_doctor():
    b = rect(0, 0, W, 900, "#5a4630") + "".join(rect(x, 0, 8, 700, "#3e2e1e", 0, op(.5)) for x in range(0, W, 60))
    b += rect(0, 680, W, 220, "#3a2a1c") + rect(0, 660, W, 22, "#2a1c12")
    # open outer door onto the frosty yard with the doctor's carriage
    b += rect(1020, 120, 440, 560, "#2a1c12") + vgrad(1040, 140, 400, 540, "#c9d2da", "#e2dfd2")
    b += rect(1040, 520, 400, 160, "#d8d6cc") + "".join(ell(1100 + i * 110, 620 + (i % 2) * 20, 70, 8, "#eef1f4") for i in range(3))
    b += fence(1040, 1440, 560, 80, "#7a5a3a")
    # carriage, far
    b += rect(1160, 440, 150, 80, "#1e2230", 8) + rect(1176, 454, 50, 40, "#c9d2da", 3) + circ(1190, 534, 24, "#17121a") + circ(1290, 534, 24, "#17121a") + horse(1380, 556, .38, -1, "#4a3020")
    b += gate_lamp(180, 680, 1.2)
    b += window(300, 160, 230, 270, ("#aab4c0", "#d4d8da"), rain=False, curtain=None, garden=False)
    b += rect(620, 140, 220, 60, "#4a3220", 3) + rect(630, 150, 200, 40, "#6a4a2c")
    b += ell(700, 820, 280, 24, "#000", op(.22))
    b += kolya(640, 810, 1.65, 1) + alyosha(880, 816, 1.7, -1)
    b += fyodor(0, 0, 0.0001) if False else ""
    b += glow(640, 460, 360, "#ffe3a8", .18)
    return b

# ------------------------------------------------------------ 6  OPENER, Book XI: the cathedral square, the Morozov house
def cathedral_square():
    b = vgrad(0, 0, W, 520, "#8f9aa8", "#b8bec4", "#d7d2c4")
    b += glow(1250, 260, 420, "#fff0cf", .3)
    b += hill(430, "#8e99a2", 9, 12)
    # cathedral
    b += rect(520, 190, 330, 330, "#ece5d2") + rect(560, 150, 250, 60, "#ece5d2") + path("M520 190 L685 110 L850 190 Z", "#d9d0b8")
    for cx, r in ((580, 44), (685, 62), (790, 44)): b += rect(cx - 12, 120 if cx == 685 else 150, 24, 60, "#ece5d2") + circ(cx, 118 if cx == 685 else 146, r * .6, "#4a6a8a") + line(cx, 80 if cx == 685 else 112, cx, 60 if cx == 685 else 94, GOLD, 4)
    b += rect(640, 340, 90, 180, "#6a4a3a", 6) + path("M640 340 Q685 290 730 340 Z", "#7a5a46")
    for wx in (560, 780): b += rect(wx, 270, 40, 90, "#4a5a72", 4) + path(f"M{wx} 270 Q{wx+20} 236 {wx+40} 270 Z", "#4a5a72")
    b += rect(0, 500, W, 400, "#a9a392") + vgrad(0, 500, W, 400, "#b8b2a0", "#8e8878")
    b += snow_patches(8, 520, 880, 18, "#d8dce0") + tufts(4, 560, 860, 14, "#7a725a")
    # the Morozov house with its yard and fence, the widow's house
    b += wood_house(1000, 640, 460, 250, "#b0946a", "#6a3a34", lit=True) + smoke(1280, 280, 8, "#c9ced4", .5)
    b += rect(1190, 560, 70, 80, "#5a3a2a", 4) + rect(1170, 640, 110, 14, "#6a4a32")
    b += fence(900, 1000, 650, 100, "#7a5a3a") + fence(1460, 1600, 650, 100, "#7a5a3a")
    # a little street of wooden houses left
    b += wood_house(60, 600, 280, 140, "#8a6a48", "#5a4a44") + wood_house(360, 590, 200, 120, "#9a7a52", "#6a5a52", lit=True)
    b += bare_tree(940, 700, 300, seed=4) + bare_tree(1520, 690, 250, seed=11)
    # Alyosha in the middle of the square, small, walking to the house; a few townsfolk
    b += ell(780, 800, 70, 12, "#000", op(.18))
    b += alyosha(780, 800, 1.35, 1, coat="#1d1b24")
    b += peasant(420, 760, .9, 1) + peasant_woman(1120, 770, .9, -1) + peasant(240, 780, .8, -1)
    b += horse(300, 830, .5, 1, "#5a3a24") + cart(150, 830, .7, 1)
    b += flakes(31, 24)
    return b

# ------------------------------------------------------------ 7  Madame Khokhlakov with her bandaged foot
def khokhlakov_room():
    b = wall("#8f6a78", "#7a5666", "#4a2e28", 650)
    b += window(1120, 140, 290, 320, ("#a9b4c0", "#d4d8da"), rain=False, curtain="#5a3a4a", garden=False)
    b += frame(240, 150, 190, 250, "#5a6a58") + frame(470, 170, 130, 180, "#4a5a70")
    b += rug(760, 800, 520, "#7a3a44")
    b += table(1010, 660, 280, 120, "#e8dccb") + cup(950, 668, .8) + cup(1060, 670, .8) + candle(1130, 665, .6)
    # sofa and the lady, her foot bandaged on a stool
    b += rect(180, 520, 480, 170, "#6a3a5a", 22) + rect(170, 600, 500, 90, "#7a4a6a", 18) + rect(200, 690, 14, 40, "#3a2018") + rect(626, 690, 14, 40, "#3a2018")
    b += khokhlakova(470, 790, 1.7, 1, sit=True) if False else ""
    b += woman(420, 760, 1.5, 1, dress="#b6a4cc", hair="#3a2a20", style="bun", sit=True, arm=[(20, 70), (60, 80)])
    b += rect(560, 748, 120, 36, "#5a3a2c", 6) + ell(612, 740, 62, 16, "#efe9dc") + ell(660, 736, 26, 14, "#efe9dc")
    b += alyosha(820, 820, 1.7, -1)
    b += glow(1130, 640, 240, "#ffd89a", .35)
    return b

# ------------------------------------------------------------ 8  Lise in the invalid-chair
def lise_room():
    b = wall("#9a8aa0", "#8a7690", "#4a3430", 640)
    b += window(1200, 140, 260, 300, ("#c4ccd6", "#e4e0d4"), rain=False, curtain="#c9a0b0", garden=False)
    b += rect(80, 520, 300, 200, "#e8e2d8", 8) + rect(96, 536, 268, 40, "#d9cfc0", 6)
    b += rect(70, 330, 320, 160, "#6a4a38", 4) + "".join(rect(86 + i * 52, 346, 40, 128, c, 3) for i, c in enumerate(["#7a2a2c", "#2a4a6a", "#8a6a2a", "#3a5a3a", "#6a3a5a", "#5a5a68"]))
    b += rug(760, 810, 500, "#5a6a8a")
    # the invalid chair with big wheels
    b += circ(640, 800, 68, "#2a2622") + circ(640, 800, 54, "#c9b890") + circ(640, 800, 8, "#2a2622") + "".join(line(640, 800, 640 + 52 * math.cos(a * .785), 800 + 52 * math.sin(a * .785), "#2a2622", 3) for a in range(8))
    b += lise(560, 770, 1.55, 1, sit=True, seat="#7a5a3a")
    b += table(1000, 660, 240, 110, "#d8cdb8") + cup(960, 668, .7) + plate(1050, 666, "#b8602c", .6)
    b += alyosha(860, 830, 1.65, -1)
    b += glow(1200, 330, 360, "#fff0d0", .28)
    return b

# ------------------------------------------------------------ 9  The prison cell: Mitya and Alyosha
def prison_cell():
    b = rect(0, 0, W, 900, "#4a463e") + "".join(rect(0, y, W, 3, "#00000030") for y in range(60, 700, 46))
    for x in range(0, W, 120): b += line(x, 0, x, 690, "#00000018", 2)
    b += rect(0, 690, W, 210, "#2e2822") + rect(0, 676, W, 18, "#1e1a16")
    # barred high window with the dusk
    b += rect(640, 80, 300, 220, "#1e1a16", 6) + vgrad(656, 96, 268, 188, "#3a4a6a", "#c08a5a") + "".join(rect(690 + i * 62, 90, 10, 208, "#17141a") for i in range(4)) + rect(650, 190, 280, 10, "#17141a")
    # bed with straw, table with lamp
    b += iron_bed(100, 700, 420, 120, "#6a6a5a")
    b += table(1150, 660, 300, 130, "#8a7050") + lamp(1150, 664, .9, "#c8603c") + plate(1040, 668, "#b8602c", .6)
    b += stove_bench(1260, 760)
    b += glow(1150, 520, 440, "#ffc873", .38)
    b += ell(740, 840, 280, 28, "#000", op(.3))
    # the brothers embrace
    b += dmitri(690, 820, 1.75, 1, coat="#3a2e3a", arm=[(40, 50), (66, 20)])
    b += alyosha(830, 826, 1.7, -1, arm=[(-38, 56), (-62, 20)])
    return b

# ------------------------------------------------------------ 10  Ivan and Smerdyakov in the lodge
def smerdyakov_lodge():
    b = wall("#6a5a44", "#584a36", "#3a281c", 650)
    b += rect(0, 0, W, 60, "#00000030")
    b += window(160, 180, 220, 250, ("#2a3248", "#4a5a78"), rain=False, curtain=None, garden=False)
    b += rect(700, 120, 300, 8, "#2a1c12") + icon_corner(820, 330, 1.0)
    # the stove, wooden bed, bench
    b += rect(1260, 240, 230, 420, "#cdb690", 6) + rect(1290, 380, 120, 100, "#3a2a20", 40) + rect(1250, 230, 250, 24, "#a08a64")
    b += rect(500, 640, 380, 22, "#6a4a2c") + rect(520, 662, 14, 80, "#4a3220") + rect(846, 662, 14, 80, "#4a3220")
    b += table(1000, 660, 260, 120, "#8a6e4a") + lamp(1060, 668, .85, "#c8603c") + cup(930, 670, .8)
    b += glow(1060, 560, 420, "#ffc873", .4)
    b += ell(800, 840, 300, 24, "#000", op(.28))
    # Smerdyakov in a dressing gown, sitting; Ivan opposite, standing, grey coat
    b += smerdyakov(1180, 830, 1.6, -1, sit=True, seat="#5a4028", coat="#4a4a58")
    b += ivan(520, 830, 1.8, 1, coat="#2e3036", arm=[(20, 60), (40, 112)])
    return b

ITEMS = [
 dict(name="k07_market_frost", fn=market_frost, part="10.III", para=1, alt="Two schoolboys, Kolya and Smurov, cross the frosty market square past stalls, market women and a peasant cart.",
      focus=[[0.5,0.55],[0.38,0.78],[0.72,0.68]], fx="snow", fig={"caption": "Kolya crosses the market square", "caption_ru": "Коля идёт по рыночной площади"}, art_part=False),
 dict(name="k07_fence_waiting", fn=fence_waiting, part="10.IV", para=1, alt="Kolya with his shaggy dog waits by a wooden fence in the frost while Alyosha comes down the street.",
      focus=[[0.5,0.6],[0.27,0.85],[0.72,0.92]], fx="snow", fig=None, art_part=False),
 dict(name="k07_ilyusha_room", fn=room_boys, part="10.V", para=1, alt="In the poor room of the Snegiryovs the sick Ilyusha lies in bed under the icons, with the visiting schoolboys and Alyosha around.",
      focus=[[0.5,0.6],[0.2,0.62],[0.58,0.85]], fx=None, fig={"caption": "Ilyusha and the boys", "caption_ru": "Илюша и мальчики"}, art_part=False),
 dict(name="k07_perezvon_trick", fn=perezvon_trick, part="10.V", para=49, alt="Kolya's dog Perezvon stands still with a piece of meat on its nose while Ilyusha watches from his bed and the captain and Alyosha look on.",
      focus=[[0.5,0.6],[0.42,0.82],[0.12,0.6]], fx=None, fig={"caption": "Perezvon shows his trick", "caption_ru": "Фокус Перезвона"}, art_part=False),
 dict(name="k07_passage_doctor", fn=passage_doctor, part="10.VI", para=1, alt="Kolya and Alyosha talk in the dim passage of the Snegiryov flat while the doctor's carriage waits in the frosty yard.",
      focus=[[0.5,0.6],[0.4,0.88],[0.75,0.35]], fx=None, fig=None, art_part=False),
 dict(name="k07_cathedral_square", fn=cathedral_square, part="11.I", para=1, alt="Alyosha crosses the cathedral square on a grey November morning towards the wooden house of the widow Morozov.",
      focus=[[0.5,0.55],[0.49,0.88],[0.72,0.45]], fx="snow", fig=None, art_part=True),
 dict(name="k07_khokhlakov_foot", fn=khokhlakov_room, part="11.II", para=1, alt="Madame Khokhlakov, her bandaged foot raised on a stool, pours out her worries to Alyosha in her pink drawing-room.",
      focus=[[0.5,0.6],[0.28,0.85],[0.53,0.9]], fx=None, fig={"caption": "Madame Khokhlakov's confidences", "caption_ru": "Откровенность госпожи Хохлаковой"}, art_part=False),
 dict(name="k07_lise_chair", fn=lise_room, part="11.III", para=1, alt="Lise sits in her wheeled invalid chair and speaks earnestly to Alyosha in her bright room.",
      focus=[[0.5,0.6],[0.36,0.88],[0.54,0.9]], fx=None, fig={"caption": "Lise and Alyosha", "caption_ru": "Лиза и Алёша"}, art_part=False),
 dict(name="k07_prison_cell", fn=prison_cell, part="11.IV", para=57, alt="Dmitri and Alyosha embrace in a dim prison cell lit by one lamp, with a barred window and a narrow iron bed.",
      focus=[[0.5,0.6],[0.47,0.88],[0.72,0.62]], fx="flicker", fig={"caption": "Mitya and Alyosha in prison", "caption_ru": "Митя и Алёша в тюрьме"}, art_part=False),
 dict(name="k07_smerdyakov_lodge", fn=smerdyakov_lodge, part="11.VI", para=1, alt="Ivan stands before the sick Smerdyakov in the dim lodge, lit by a single lamp.",
      focus=[[0.5,0.6],[0.4,0.9],[0.74,0.9]], fx="flicker", fig={"caption": "Ivan and Smerdyakov in the lodge", "caption_ru": "Иван и Смердяков во флигеле"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_k07.json", "w"), ensure_ascii=False, indent=1)

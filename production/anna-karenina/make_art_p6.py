#!/usr/bin/env python3
"""Anna Karenina, Part 6: Pokrovskoe, mushrooms, the hunt, Dolly at Vozdvizhenskoe, the Kashin elections, Anna alone."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *

# ---------------------------------------------------------------- cast
def levin(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#7a6a4a")
    return man(x, y, s, flip, trousers="#3a3228", hair="#4a2e1e", style="short", beard=("#4a2e1e", 46), wide=1.12, tall=1.04, **k)
def kitty(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#d98aa0")
    return woman(x, y, s, flip, hair="#a07850", style="bun", wide=k.pop("wide", 1.12), **k)
def dolly(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#8a7a6a")
    return woman(x, y, s, flip, hair="#4a3020", style="bun", wide=k.pop("wide", 1.05), **k)
def anna(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#efe9dc")
    return woman(x, y, s * 1.04, flip, hair="#1c141a", style="long", wide=k.pop("wide", 1.1), **k)
def vronsky(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#c9bfa6")
    return man(x, y, s, flip, trousers="#5a4a3a", hair="#2a1c18", style="short", moust="#2a1c18", wide=1.1, **k)
def kozn(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#8a8a96")
    return man(x, y, s, flip, trousers="#3a3a44", hair="#8a7a6a", style="bald", wide=1.3, tall=1.08, **k)
def varenka(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#e0b84a")
    return woman(x, y, s, flip, hair="#f4f0e6", style="scarf", wide=k.pop("wide", .95), **k)
def stiva(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#7a6a48")
    return man(x, y, s, flip, trousers="#4a3a2a", hair="#6a4a30", style="short", beard=("#6a4a30", 22), wide=1.25, **k)
def veslov(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#cfc6ac")
    return man(x, y, s, flip, trousers="#8a7a5a", hair="#b08a5a", style="short", moust="#b08a5a", wide=.92, **k)
def agafya(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#6a5a4a")
    return woman(x, y, s * .92, flip, hair="#cfc9c0", style="scarf", wide=1.1, **k)
def old_princess(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#4a3e52")
    return woman(x, y, s, flip, hair="#c8c4bc", style="bun", wide=1.25, **k)
def varvara(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#5a4a5e")
    return woman(x, y, s, flip, hair="#b4b0aa", style="bun", wide=1.1, **k)
def peasant(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#d8d0bc")
    return man(x, y, s, flip, trousers="#6a5a4a", hair="#8a7a6a", style="short", beard=("#8a7a6a", 40), wide=1.0, **k)

def dog(x, y, s=1.0, flip=1, col="#9a4a24", point=False):
    b = ""
    for a in (-46, -30, 30, 46):
        b += path(f"M{a} -44 L{a+(2 if point else 6)} 0", "none", col, 12) + ell(a + 4, -2, 9, 5, INK)
    b += ell(0, -56, 62, 26, col) + path("M-58 -62 C-90 -66 -100 -92 -112 -108", "none", col, 11)
    hy = -78 if point else -86
    b += path(f"M44 -64 L66 {hy} L78 {hy-2}", "none", col, 18) + ell(86, hy, 24, 14, col) + ell(106, hy + 2, 8, 6, INK) + ell(70, hy + 14, 10, 24, "#7a3a1c") + circ(88, hy - 4, 2.6, INK)
    return g(b, x, y, s, flip)

def cloud_(x, y, s, col="#fbf6ea", o=.9):
    return g(ell(0, 0, 150, 30, col) + ell(-50, -24, 70, 34, col) + ell(40, -32, 80, 40, col) + ell(100, -10, 60, 26, col), x, y, s, 1, op(o))

def birch(x, base, h, seed=1, leaf=("#8dbb55", "#7aa84a", "#a6cc68"), canopy=True):
    r = R(seed)
    b = rect(x - h * .022, base - h, h * .044, h, "#e8e2d4")
    for i in range(7):
        b += rect(x - h * .022, base - h + 20 + i * h * .13 + r.uniform(0, 12), h * .044, 6, "#3a3430")
    if canopy:
        for _ in range(26):
            b += ell(x + r.uniform(-.24, .24) * h, base - h + r.uniform(-.06, .22) * h, r.uniform(.05, .1) * h, r.uniform(.03, .06) * h, r.choice(leaf), op(.92))
    return b

def linden(x, base, h, seed=2):
    return tree(x, base, h, "#2e2018", ("#4a6a34", "#5a7a3e", "#3a5a2c"), seed)

def mist(y, h, seed, col="#f2eadc", o=.4, n=9):
    r = R(seed); b = ""
    for _ in range(n):
        b += ell(r.uniform(-100, W + 100), y + r.uniform(0, h), r.uniform(220, 460), r.uniform(24, 56), col, op(f"{r.uniform(o * .5, o):.2f}"))
    return b

def basket(x, y, s=1.0, fill="#c9a060"):
    b = ell(0, 0, 40, 10, "#7a5230") + path("M-40 0 L-34 -40 L34 -40 L40 0 Z", "#a07040") + "".join(line(-34 + i * 10, -38, -38 + i * 12, -2, "#7a5230", 2) for i in range(7))
    b += ell(0, -40, 34, 9, fill) + path("M-34 -40 Q0 -110 34 -40", "none", "#7a5230", 5)
    return g(b, x, y, s)

def mushroom(x, y, s=1.0, cap="#b86a38"):
    return g(path("M-8 0 L-6 -30 L6 -30 L8 0 Z", "#efe4cc") + path("M-30 -28 C-28 -62 28 -62 30 -28 Z", cap) + ell(0, -28, 30, 6, "#8a4a24"), x, y, s)

def reeds(seed, y0, y1, n, cols=("#6a7a3a", "#8a8a48", "#5a6a34"), x0=0, x1=W):
    r = R(seed); b = ""
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        h = r.uniform(30, 70) * (.5 + (y - y0) / max(1, y1 - y0))
        b += path(f"M{x:.0f} {y:.0f} q{r.uniform(-8, 8):.0f} {-h*.6:.0f} {r.uniform(-14, 14):.0f} {-h:.0f}", "none", r.choice(cols), 3)
    return b

def stool(x, y, s=1.0, col="#6a4a2c"):
    return g(rect(-40, -60, 80, 12, col, 4) + rect(-34, -50, 8, 50, col) + rect(26, -50, 8, 50, col), x, y, s)

def sofa(x, y, w, col="#7a5a4a"):
    return rect(x, y - 200, w, 90, col, 18) + rect(x - 20, y - 150, w + 40, 80, col, 20) + rect(x - 10, y - 90, w + 20, 90, "#5a3e32", 12) + rect(x + 20, y - 130, w - 40, 36, "#00000020", 12)

def jar(x, y, s=1.0, col="#a82a3a"):
    return g(rect(-18, -50, 36, 50, "#e8e8e0", 6, op(.55)) + rect(-14, -40, 28, 38, col, 6) + rect(-18, -58, 36, 10, "#c8b080", 3), x, y, s)

def vignette_sky(a, b, c): return vgrad(0, 0, W, 560, a, b, c)

def uniformed(x, y, s, coat, flip=1, trim=GOLD, hair="#4a3a2a", bald=False):
    return man(x, y, s, flip, coat=coat, trousers="#2a2a34", hair=hair, style="bald" if bald else "short", beard=("#6a5a4a", 30) if (int(x) % 3 == 0) else None, wide=1.1 + (int(x) % 4) * .05)


# ---------------------------------------------------------------- 1. Pokrovskoe, the opener
def pokrovskoe():
    b = vgrad(0, 0, W, 600, "#8fc0dc", "#cfe2e0", "#f4e8c4")
    b += cloud_(280, 150, 1.2) + cloud_(1240, 110, 1.0) + cloud_(820, 230, .6)
    b += hill(470, "#9bb870", 3, 20) + hill(520, "#7fa458", 8, 18)
    b += rect(0, 560, W, 340, "#7aa84c") + vgrad(0, 640, W, 260, "#6a9a40", "#4a7a30")
    b += tufts(4, 600, 880, 90, "#9ac45a")
    b += linden(120, 640, 360, 4) + linden(1480, 650, 380, 5) + linden(340, 600, 250, 6) + linden(1250, 600, 260, 7)
    b += house(790, 610, 1.9, wall_="#e6d8b4", roof="#5a7a4a", lit=False)
    # gravel drive and flowerbed
    b += path("M700 900 C740 780 770 700 790 620 L850 620 C890 700 960 800 1100 900 Z", "#d9c9a0")
    b += "".join(ell(x, 690 + (x % 7), 26, 12, c) for x, c in ((560, "#d8607a"), (600, "#e8b84a"), (640, "#c8508a"), (960, "#e8b84a"), (1010, "#d8607a"), (1060, "#e8e0e0")))
    # children running to the wood with baskets
    for i, (cx, cy, sc) in enumerate(((520, 800, .62), (620, 830, .6), (430, 850, .68))):
        b += child(cx, cy, sc * 1.7, 1, ("#a8484a", "#4a6a9a", "#c89a3a")[i], hair=(FAIR, "#5a3a24", FAIR)[i])
    b += basket(560, 810, .6) + basket(380, 860, .7)
    b += varenka(1010, 800, .78, -1, arm=[(14, 56), (30, 90)]) + kozn(1110, 810, .74, -1)
    b += kitty(900, 700, .5, 1, dress="#d98aa0") + agafya(1180, 700, .46, -1)
    return b


# ---------------------------------------------------------------- 2. the terrace with the jam
def terrace_jam():
    b = vgrad(0, 0, W, 520, "#b8d4d8", "#e4ead8", "#f4e8c4")
    b += hill(340, "#a6bf78", 2, 18) + hill(400, "#86aa5c", 5, 14)
    b += linden(1380, 560, 520, 8) + linden(240, 560, 440, 9)
    b += rect(0, 560, W, 340, "#a8794a") + "".join(line(0, 600 + i * 70, W, 600 + i * 70, "#7a5030", 3, op(.5)) for i in range(5))
    # house wall, columns and balustrade
    b += rect(0, 0, 90, 700, "#e4d6b0") + rect(1510, 0, 90, 700, "#e4d6b0") + rect(0, 0, W, 70, "#d6c698") + rect(0, 54, W, 16, "#b8a678")
    b += rect(0, 540, W, 26, "#d6c698") + "".join(rect(x, 480, 18, 62, "#e4d6b0", 5) for x in range(80, 1560, 70))
    # the table with the jam basin on its spirit lamp
    b += table(790, 640, 560, 200, "#efe8d6")
    b += g(ell(0, 6, 90, 14, "#8a6a30") + path("M-92 -4 L-80 -52 L80 -52 L92 -4 C60 18 -60 18 -92 -4 Z", "#c88a42") + ell(0, -52, 80, 16, "#e8a8a8") + ell(-18, -54, 34, 8, "#f0c0c0") + path("M-92 -40 q-22 4 -10 22 M92 -40 q22 4 10 22", "none", "#a8702a", 6), 790, 640, 1.15)
    b += "".join(jar(x, 650, 1.0, c) for x, c in ((560, "#a82a3a"), (640, "#c8503a"), (1020, "#a82a3a"), (1100, "#8a2a4a")))
    b += g(rect(-4, -90, 8, 90, "#d8d0c0") + path("M-30 -92 L30 -92 L18 -130 L-18 -130 Z", "#e8e0d0"), 1230, 640, 1)
    b += g(path("M-2 0 C-10 -20 -8 -40 0 -52 C8 -40 10 -20 2 0 Z", "#e8a838") + ell(0, -2, 10, 4, "#7a5a20"), 790, 612, .8)
    # women: Agafya stirring by the basin, Dolly and the old princess at the sewing, Kitty on a chair, Varenka
    b += agafya(520, 790, 1.3, 1, arm=[(28, 40), (64, 20)], arm2=[(10, 56), (36, 70)])
    b += kitty(1060, 800, 1.3, -1, sit=True, seat="#5a3a24", wide=1.12, arm=[(18, 58), (40, 74)])
    b += old_princess(1260, 800, 1.28, -1, sit=True, seat="#5a3a24", arm=[(18, 58), (36, 76)])
    b += dolly(320, 800, 1.28, 1, sit=True, seat="#5a3a24", arm=[(20, 58), (44, 72)])
    b += varenka(920, 830, 1.1, 1, arm=[(18, 58), (34, 88)])
    b += child(700, 870, 1.5, 1, "#c89a3a", arm=[(10, 50), (24, 80)])
    b += glow(790, 560, 380, "#ffe0a0", .3)
    return b


# ---------------------------------------------------------------- 3. the mushroom wood
def mushroom_wood():
    b = vgrad(0, 0, W, H, "#c8dca0", "#a4c474", "#6a8a44")
    b += glow(1100, 120, 520, "#fff6c0", .55)
    r = R(21)
    for i in range(9):  # far birches pale
        b += birch(60 + i * 190 + r.uniform(-40, 40), 520, 380 + r.uniform(0, 80), 30 + i, canopy=False) + ""
    b += rect(0, 500, W, 400, "#5e7a38") + vgrad(0, 500, W, 400, "#7a9a48", "#3e5a2a")
    b += tufts(33, 560, 880, 120, "#9ac45a")
    # light rays
    for x in (700, 900, 1100, 1300):
        b += path(f"M{x} 0 L{x+60} 0 L{x-120} 900 L{x-230} 900 Z", "#fff6c0", None, 0, op(.07))
    for i in range(7):
        b += birch(100 + i * 240 + r.uniform(-30, 30), 880, 760 + r.uniform(-60, 60), 50 + i)
    b += mist(480, 120, 6, "#f8f4d8", .25, 5)
    # fallen leaves and mushrooms
    b += "".join(mushroom(x, y, s, c) for x, y, s, c in ((300, 840, 1.3, "#b86a38"), (360, 870, .9, "#c88848"), (1280, 850, 1.1, "#a8582c"), (1340, 880, .8, "#c88848")))
    # Koznyshev and Varenka a few steps apart, the children small in the distance
    b += varenka(1100, 800, 1.1, -1, arm=[(16, 54), (30, 84)]) + basket(1020, 806, .7)
    b += kozn(700, 790, 1.08, 1, arm=[(14, 58), (22, 108)])
    b += child(400, 640, 1.0, 1, "#4a6a9a", arm=[(10, 50), (26, 84)]) + child(500, 620, .9, -1, "#a8484a")
    return b


# ---------------------------------------------------------------- 4. the hunters at the porch
def hunt_departure():
    b = vgrad(0, 0, W, 560, "#f0b8a0", "#f4d6b0", "#f8ecc8")
    b += glow(1250, 330, 360, "#fff0c0", .7) + circ(1250, 330, 46, "#fff4d0")
    b += hill(410, "#a8b08a", 2, 16) + hill(450, "#8a9e6e", 6, 14)
    b += rect(0, 520, W, 380, "#9aa870") + vgrad(0, 520, W, 380, "#b8b080", "#7a7a50")
    b += path("M0 800 C400 700 1000 700 1600 780 L1600 900 L0 900 Z", "#cdb98a")
    b += house(330, 560, 1.7, wall_="#e8dcbc", roof="#5a7a4a")
    b += linden(1450, 560, 420, 12) + linden(60, 560, 360, 13)
    # the carriage (kolyaska) and the baggage cart, with horses
    b += horse(1060, 760, .52, -1, "#7a4a2a") + horse(1190, 770, .52, -1, "#4a3a30")
    b += rect(840, 690, 180, 26, "#6a3a22", 6) + rect(840, 650, 14, 40, "#6a3a22") + rect(1004, 640, 14, 50, "#6a3a22") + rect(850, 716, 160, 14, "#8a5a32", 4)
    b += circ(880, 758, 34, "#2a1a14") + circ(880, 758, 22, "#8a6a42") + circ(980, 758, 34, "#2a1a14") + circ(980, 758, 22, "#8a6a42")
    b += rect(620, 700, 150, 22, "#7a4a2c", 5) + circ(650, 748, 28, "#2a1a14") + circ(650, 748, 18, "#8a6a42") + circ(750, 748, 28, "#2a1a14") + circ(750, 748, 18, "#8a6a42")
    b += g("".join(ell(i * 30, 0, 30, 20, "#c8a850") for i in range(4)) + rect(-30, 0, 120, 8, "#7a5a2c"), 660, 700, 1)
    # hunters, gear, dogs
    b += levin(560, 840, 1.0, 1, coat="#8a7a52", arm=[(16, 60), (30, 80)])
    b += stiva(430, 860, .98, 1)
    b += veslov(700, 880, 1.04, 1, coat="#d0c8aa")
    b += line(660, 790, 680, 640, "#2a2018", 7) + line(530, 770, 560, 640, "#2a2018", 7)
    b += dog(480, 890, .8, 1) + dog(320, 880, .75, 1, "#7a3a1c")
    b += "".join(ell(x, 910, 40, 6, "#00000030") for x in (560, 430, 700))
    return b


# ---------------------------------------------------------------- 5. the marsh with the dogs
def marsh_dogs():
    b = vgrad(0, 0, W, 520, "#a8c8dc", "#dce6dc", "#f6ecc8")
    b += cloud_(300, 130, 1.3) + cloud_(1100, 90, 1.1) + cloud_(760, 180, .7) + cloud_(1450, 190, .8)
    b += hill(460, "#8a9e78", 4, 12) + hill(480, "#6e8a5a", 9, 10)
    # the marsh: pale reed ground, water patches and a pale sky reflection
    b += vgrad(0, 480, W, 420, "#9aa65a", "#6e8240", "#4a5a2c")
    r = R(31)
    for _ in range(12):
        x, y = r.uniform(0, W), r.uniform(560, 860)
        b += ell(x, y, r.uniform(80, 220) * (y / 700), r.uniform(10, 22) * (y / 700), "#a8c4d0", op(.75)) + ell(x, y + 3, r.uniform(60, 160) * (y / 700), 4, "#e8f0f0", op(.6))
    b += reeds(7, 520, 880, 240) + tufts(9, 600, 890, 60, "#c8c870")
    b += "".join(path(f"M{x} {y} q{d} {-h} {2*d} 0", "none", "#6a5a3a", 3) for x, y, d, h in ((620, 360, 12, 14), (680, 330, 10, 12), (1180, 300, 12, 14)))
    # the hunters: Levin with the pointing Laska, Stiva beyond, Veslovsky far right
    b += levin(520, 760, .74, 1, coat="#8a7a52", arm=[(18, 40), (34, 22)]) + dog(690, 770, .72, 1, point=True)
    b += stiva(1020, 640, .5, -1) + dog(920, 646, .4, -1, "#7a3a1c", True)
    b += veslov(1400, 700, .56, -1, coat="#d0c8aa")
    b += reeds(12, 760, 900, 70, x0=0, x1=W)
    return b


# ---------------------------------------------------------------- 6. dawn at the peasant hut
def dawn_hut():
    b = vgrad(0, 0, W, 640, "#6a7a9a", "#e8a890", "#f8dca0")
    b += glow(400, 520, 380, "#fff0b0", .8)
    b += hill(480, "#6a7a68", 3, 16) + hill(520, "#4e6a52", 7, 14)
    b += rect(0, 600, W, 300, "#6a8a4a") + vgrad(0, 600, W, 300, "#5a7a44", "#3a5a2e")
    b += mist(520, 180, 3, "#f6eadc", .55, 10) + tufts(5, 700, 880, 70, "#8ab45a")
    # the hut: thatched roof, whitewashed wall, small windows
    b += rect(820, 330, 540, 330, "#e8dcc2") + path("M780 350 L1090 190 L1400 350 L1360 380 L1090 250 L820 380 Z", "#8a7240") + path("M760 350 L1090 170 L1420 350 L1400 372 L1090 210 L780 372 Z", "#a8904e")
    b += rect(930, 440, 70, 80, "#4a4450") + rect(1180, 440, 70, 80, "#4a4450") + rect(1050, 500, 80, 160, "#5a3a24") + rect(820, 640, 540, 20, "#8a7a5a")
    b += rect(1020, 360, 130, 70, "#e8dcc2") 
    b += g(rect(-4, -100, 8, 100, "#5a4a30") + path("M-16 -100 L16 -100 L10 -130 L-10 -130 Z", "#7a5a30"), 900, 700, 1)
    # a hay cart and a haystack
    b += path("M1380 700 C1400 560 1560 560 1600 700 Z", "#c8a850") + rect(1400, 690, 200, 18, "#8a6a30")
    b += rect(220, 720, 220, 20, "#7a5230", 5) + circ(260, 756, 34, "#2a1a14") + circ(260, 756, 22, "#8a6a42") + circ(400, 756, 34, "#2a1a14") + circ(400, 756, 22, "#8a6a42") + line(440, 730, 560, 760, "#5a3a24", 8)
    # the old woman at the door, Levin in the yard with Laska, gun on his shoulder
    b += agafya(1090, 662, .72, 1, dress="#7a6a58")
    b += levin(620, 840, 1.06, 1, coat="#8a7a52", arm=[(16, 56), (34, 28)], arm2=[(10, 60), (26, 100)])
    b += line(666, 600, 600, 730, "#2a2018", 7)
    b += dog(780, 870, .8, 1)
    return b


# ---------------------------------------------------------------- 7. the dusty road through the rye
def rye_road():
    b = vgrad(0, 0, W, 460, "#98c0dc", "#e8e0c0", "#f6dc9c")
    b += cloud_(420, 130, 1.2, "#fbf2dc") + cloud_(1180, 100, 1.0, "#fbf2dc")
    b += hill(380, "#c4b060", 2, 16) + hill(420, "#b49a48", 5, 14)
    # rye in perspective: warm gold bands with ears
    b += vgrad(0, 420, W, 480, "#d6b052", "#c89a38", "#a07a28")
    r = R(8)
    for row in range(26):
        yy = 440 + row * row * .62 + row * 5
        sc = .3 + row * .055
        for _ in range(int(40 / (sc * 1.1))):
            x = r.uniform(-20, W)
            b += path(f"M{x:.0f} {yy:.0f} q{r.uniform(-6, 6)*sc:.0f} {-34*sc:.0f} {r.uniform(-12, 12)*sc:.0f} {-62*sc:.0f}", "none", r.choice(["#e0be5c", "#d0a844", "#e8cc70"]), max(2, 3 * sc))
    # the road: dusty pale ribbon curving to the horizon
    b += path("M640 440 C690 520 760 640 700 900 L1180 900 C1040 700 900 560 800 440 Z", "#e2d2a8")
    b += path("M700 900 C740 720 740 640 700 600 L720 600 C770 640 790 720 760 900 Z", "#cdb88a", None, 0, op(.5))
    # dust cloud behind the carriage
    b += "".join(ell(x, y, rr, rr * .5, "#eadcb4", op(.45)) for x, y, rr in ((1000, 760, 120), (1120, 800, 150), (880, 820, 110)))
    # the carriage with four horses, seen going into the picture, Dolly inside
    car = rect(1000, 680, 250, 30, "#3a2a24", 6) + rect(1010, 600, 14, 80, "#3a2a24") + rect(1230, 590, 14, 90, "#3a2a24") + path("M1000 590 L1250 580 L1270 520 L1020 520 Z", "#2a2028") + circ(1056, 724, 38, "#1a1214") + circ(1056, 724, 24, "#8a6a42") + circ(1200, 724, 38, "#1a1214") + circ(1200, 724, 24, "#8a6a42")
    car += dolly(1130, 706, .66, 1, dress="#8a7a6a", sit=True, arm=[(14, 56), (36, 80)]) + man(1210, 706, .6, 1, coat="#3a3a4a", sit=True, hair="#4a3a2a", style="short")
    b += g(car, -330, 0, 1)
    b += horse(940, 690, .3, 1, "#4a3a30") + horse(1010, 700, .3, 1, "#6a4a2a") + horse(1080, 712, .32, 1, "#4a3a30") + horse(1150, 724, .32, 1, "#7a4a2a")
    # peasants: the old man with a bast band by the carriage, others at the cart in the rye
    b += peasant(500, 790, 1.05, 1, arm=[(18, 56), (46, 70)]) + g(path("M-34 -170 Q0 -190 34 -170", "none", "#a8884a", 6), 500, 790, 1.05)
    b += rect(220, 640, 190, 22, "#7a5230", 5) + circ(250, 680, 30, "#2a1a14") + circ(250, 680, 18, "#8a6a42") + circ(380, 680, 30, "#2a1a14") + circ(380, 680, 18, "#8a6a42")
    b += peasant(190, 650, .5, 1, sit=True) + peasant(120, 660, .5, 1, coat="#c8b0a0") + woman(300, 660, .46, 1, dress="#a8484a", hair="#c8c0b8", style="scarf")
    b += "".join(path(f"M{x} {y} q8 -8 16 0 q8 -8 16 0", "none", "#2a2a32", 3) for x, y in ((880, 200), (940, 170), (1010, 230)))
    return b


# ---------------------------------------------------------------- 8. Anna and Dolly in the bright room
def anna_dolly():
    b = wall("#e8dcc2", "#dccfae", "#8a6a48", 640)
    b += window(1060, 120, 380, 400, sky=("#a8d0e4", "#f0ecd0"), rain=False, curtain="#8aa6b8", garden=True, seed=9)
    b += rect(140, 150, 200, 300, "#6a4a30", 6) + rect(152, 162, 176, 276, "#cfe0d8") + path("M152 400 Q220 260 330 330 L328 438 L152 438 Z", "#8aaa88")
    b += rug(640, 790, 520, "#a8706a")
    # a vase of roses and a small table
    b += rect(1250, 560, 20, 100, "#4a3020") + ell(1260, 560, 56, 14, "#e8dcc2") + path("M1236 560 L1284 560 L1274 520 L1246 520 Z", "#cfe0d8")
    b += "".join(circ(1260 + dx, 500 + dy, 20, c) for dx, dy, c in ((-20, 8, "#d86a7a"), (16, -4, "#e8909c"), (0, -28, "#c8506a"), (30, 18, "#e8b0b8")))
    b += sofa(260, 760, 700)
    b += anna(600, 800, 1.34, 1, sit=True, dress="#efe6d6", arm=[(26, 60), (92, 76)], arm2=[(16, 62), (52, 84)])
    b += dolly(420, 800, 1.34, 1, sit=True, dress="#8a7a6a", arm=[(26, 58), (48, 80)], tilt=3)
    b += glow(1250, 300, 360, "#fff6d0", .3)
    return b


# ---------------------------------------------------------------- 9. the walk to the hospital
def hospital_walk():
    b = vgrad(0, 0, W, 520, "#a8cce0", "#e4ead8", "#f6e8bc")
    b += cloud_(1280, 120, 1.1) + cloud_(380, 170, .9)
    b += hill(420, "#9ab870", 3, 20)
    b += rect(0, 440, W, 460, "#7aa44c") + vgrad(0, 440, W, 460, "#7aa44c", "#4a7a30")
    # the red hospital, nearly finished, on its rise with scaffolding
    b += path("M560 520 C700 470 1000 470 1180 520 L1180 560 L560 560 Z", "#8aa65a")
    b += rect(700, 300, 360, 200, "#b8503a") + path("M680 304 L880 220 L1080 304 Z", "#7a2a22") + rect(740, 196, 70, 110, "#b8503a") + path("M730 200 L775 140 L820 200 Z", "#7a2a22")
    b += rect(1020, 340, 160, 160, "#b8503a") + path("M1010 344 L1100 280 L1190 344 Z", "#7a2a22")
    b += "".join(rect(722 + i * 54, 350, 30, 50, "#efe4c8") + rect(722 + i * 54, 350, 30, 50, "none", 0, 'stroke="#5a2a22" stroke-width="3"') for i in range(6))
    b += "".join(line(1180, 330 + i * 40, 1230, 330 + i * 40, "#a8884a", 5) for i in range(4)) + line(1190, 330, 1190, 500, "#a8884a", 5) + line(1230, 330, 1230, 500, "#a8884a", 5)
    # lime alley at both sides, dappled shade, path in perspective
    b += path("M520 900 C640 760 760 640 860 520 L960 520 C1040 660 1160 780 1240 900 Z", "#e2d0a0")
    for i in range(4):
        b += linden(-60 + i * 180, 900 - i * 30, 640 - i * 60, 40 + i)
        b += linden(1660 - i * 180, 900 - i * 30, 640 - i * 60, 50 + i)
    # the walkers: Anna and Sviyazhsky ahead, Dolly and Vronsky nearer; parasols
    b += anna(860, 640, .46, 1, dress="#f0e8d8") + man(930, 640, .46, 1, coat="#9a9a8a", hair="#7a6a5a", style="bald", wide=1.15)
    b += g(path("M-40 0 Q0 -50 40 0 Z", "#efe6d6") + line(0, 0, 0, 60, "#5a4a3a", 4), 850, 460, 1)
    b += dolly(640, 860, 1.0, 1, dress="#8a7a6a", arm=[(12, 56), (28, 100)]) + vronsky(780, 870, 1.02, 1, coat="#c9bfa6", arm=[(16, 60), (24, 110)])
    b += g(path("M-56 0 Q0 -70 56 0 Z", "#8a7a6a") + line(0, 0, 0, 90, "#5a4a3a", 4), 676, 590, 1)
    return b


# ---------------------------------------------------------------- 10. the dinner at Vozdvizhenskoe
def dinner():
    b = rect(0, 0, W, 640, "#d8c8a0") + "".join(rect(x, 0, 14, 640, "#cab88a", 0, op(.6)) for x in range(30, W, 96))
    b += rect(0, 560, W, 80, "#00000030") + vgrad(0, 640, W, 260, "#6a4a30", "#2a1a14")
    b += frame(160, 140, 240, 300, "#5a6a58") + frame(1200, 150, 240, 280, "#6a5a48")
    b += rect(760, 80, 80, 14, "#b58a42") + line(800, 0, 800, 80, "#b58a42", 6) + "".join(rect(660 + i * 60, 120 + abs(i - 2) * 6, 22, 40, "#f4efe2") for i in range(5)) + path("M650 112 Q800 190 960 112", "none", "#b58a42", 8) + glow(800, 160, 440, "#ffe6a0", .45)
    # guests seated along the far side of the long table: Svyazhsky, Varvara, Anna, Dolly, Vronsky, the architect, Veslovsky
    xs = [250, 460, 680, 900, 1120, 1340]
    cast = [
        lambda x: man(x, 800, 1.1, 1, coat="#2a2a34", sit=True, hair="#7a6a5a", style="bald", wide=1.1, arm=[(16, 58), (50, 76)]),
        lambda x: varvara(x, 800, 1.12, 1, sit=True, dress="#5a4a5e", arm=[(16, 58), (44, 76)]),
        lambda x: anna(x, 800, 1.16, 1, sit=True, dress="#efe6d6", arm=[(20, 58), (56, 76)], arm2=[(16, 62), (44, 80)]),
        lambda x: dolly(x, 800, 1.12, -1, sit=True, dress="#7a8a8a", arm=[(16, 58), (44, 76)]),
        lambda x: vronsky(x, 800, 1.1, -1, sit=True, coat="#2a2a34", arm=[(16, 58), (50, 76)]),
        lambda x: man(x, 800, 1.1, -1, coat="#2a2a34", sit=True, hair="#4a3a2a", style="short", moust="#4a3a2a", arm=[(16, 58), (50, 76)]),
    ]
    for x, f in zip(xs, cast):
        b += f(x)
    # the table, cloth and silver cover their knees
    b += rect(80, 640, 1440, 40, "#f6f1e4") + path("M80 670 L1520 670 L1560 900 L40 900 Z", "#efe8d6") + path("M120 670 q40 60 80 0 q40 60 80 0 q40 60 80 0 q40 60 80 0 q40 60 80 0 q40 60 80 0 q40 60 80 0 q40 60 80 0 q40 60 80 0 q40 60 80 0 q40 60 80 0 q40 60 80 0 q40 60 80 0 q40 60 80 0 q40 60 80 0 q40 60 80 0 q40 60 80 0 q40 60 80 0", "#ddd4bc")
    b += "".join(plate(x, 668, "#b8602c", .75) for x in (250, 460, 680, 900, 1120, 1340))
    b += "".join(cup(x, 664, 1.0) for x in (330, 560, 780, 1000, 1220, 1440))
    b += g(rect(-16, -70, 32, 70, "#2a5a3a", 4) + rect(-6, -100, 12, 32, "#2a5a3a"), 1020, 668, 1) + g(path("M-30 0 L-18 -60 L18 -60 L30 0 Z", "#c0d8e8", None, 0, op(.7)) + ell(0, -60, 18, 6, "#e4f0f8") + path("M-4 -60 L0 -100 L4 -60 Z", "#d86a7a"), 800, 668, 1.1)
    # the stout butler in a white tie standing behind
    b += man(1500, 800, 1.1, -1, coat="#1c1c24", hair="#3a3a3a", style="bald", wide=1.2, apron=False) if False else ""
    return b


# ---------------------------------------------------------------- 11. night, one candle
def night_candle():
    b = rect(0, 0, W, 900, "#2a1e2a") + "".join(rect(x, 0, 14, 700, "#34243a", 0, op(.5)) for x in range(40, W, 96))
    b += vgrad(0, 640, W, 260, "#3a2418", "#120a0c")
    b += rect(1100, 150, 280, 360, "#1a2236", 4) + rect(1100, 150, 280, 360, "none", 0, 'stroke="#4a3a30" stroke-width="14"') + line(1240, 150, 1240, 510, "#4a3a30", 8) + line(1100, 330, 1380, 330, "#4a3a30", 8)
    b += "".join(circ(1130 + (i * 53) % 230, 190 + (i * 79) % 120, 2, "#f6f2e0", op(.7)) for i in range(10))
    # the bed with white linen behind the two women
    b += rect(130, 440, 560, 300, "#4a3224", 10) + rect(130, 360, 40, 400, "#4a3224") + rect(670, 400, 40, 360, "#4a3224")
    b += path("M170 540 C300 500 500 500 670 540 L670 760 L170 760 Z", "#e6e0d8") + path("M170 540 C300 480 500 480 670 540 C500 520 300 520 170 540 Z", "#f6f2ea") + ell(300, 540, 90, 30, "#f6f2ea")
    b += rug(850, 830, 600, "#5a2a2c")
    b += rect(900, 570, 180, 20, "#4a3020") + rect(960, 590, 14, 190, "#4a3020") + rect(1010, 590, 14, 190, "#4a3020")
    b += candle(990, 570, 1.5)
    b += glow(900, 520, 700, "#ffc873", .28)
    # Anna, hair down, in a white night gown, sitting on the bed edge facing Dolly in the chair
    b += anna(640, 820, 1.4, 1, sit=True, dress="#f0ece4", arm=[(20, 60), (70, 78)], arm2=[(18, 62), (46, 90)], tilt=4)
    b += dolly(1180, 820, 1.4, -1, sit=True, seat="#5a3a24", dress="#d8cfc4", arm=[(20, 60), (40, 84)], arm2=[(16, 62), (30, 90)])
    return b


# ---------------------------------------------------------------- 12. the nobles' hall at Kashin
def election_hall():
    b = vgrad(0, 0, W, 600, "#c8b890", "#d8c8a0", "#bfae84")
    b += rect(0, 460, W, 440, "#a89870") + vgrad(0, 520, W, 380, "#8a7a54", "#4a3e2a")
    # the high windows and white columns of the hall
    for i in range(7):
        x = 90 + i * 240
        b += rect(x, 60, 120, 320, "#e8f0f6") + rect(x, 60, 120, 320, "none", 0, 'stroke="#6a5a40" stroke-width="10"') + line(x + 60, 60, x + 60, 380, "#6a5a40", 6) + path(f"M{x} 380 Q{x+60} 330 {x+120} 380", "none", "#6a5a40", 6)
        b += rect(x + 140, 40, 40, 520, "#f2ecda") + rect(x + 134, 30, 52, 18, "#d6c8a4") + rect(x + 134, 550, 52, 16, "#d6c8a4")
    for x in (400, 800, 1200):
        b += line(x, 0, x, 130, "#8a7a4a", 4) + path(f"M{x-110} 140 L{x+110} 140 L{x+70} 190 L{x-70} 190 Z", "#c79a4a") + glow(x, 170, 260, "#ffe6a0", .35)
        b += "".join(rect(x - 100 + i * 40, 106, 10, 34, "#f4efe2") for i in range(6))
    # the dais with the green-clothed table and the Marshal
    b += rect(560, 470, 480, 50, "#6a4a2c") + rect(600, 420, 400, 56, "#2a5a3a") + rect(600, 470, 400, 10, "#1a3a28")
    b += rect(780, 290, 80, 130, "#c79a4a") + path("M770 296 L820 250 L870 296 Z", "#e8d8a0")
    b += uniformed(700, 460, .4, "#1e3a5a") + uniformed(820, 458, .4, "#2a2a30", bald=True) + uniformed(930, 460, .4, "#3a5a3a")
    # the crowd: rows of nobles in uniforms by perspective, clustered in camps
    r = R(77)
    cols = ["#1e3a5a", "#2a4a2e", "#2a2a30", "#4a2a3a", "#5a4a2a", "#3a3a54", "#6a2a2a"]
    for row in range(8):
        yy = 590 + row * 44
        sc = .38 + row * .085
        n = 12 + row * 2
        for k in range(n):
            x = 70 + k * (W - 140) / n + r.uniform(-24, 24)
            if 520 < x < 1080 and row < 2:
                continue
            b += uniformed(x, yy, sc, r.choice(cols), flip=r.choice([1, -1]), hair=r.choice(["#3a2a20", "#8a7a6a", "#c8c0b0", "#5a3a24"]), bald=r.random() < .2)
    # two figures stand out in front: Levin in his noble's coat and Koznyshev speaking
    b += levin(1150, 900, 1.1, -1, coat="#2a3a58", arm=[(14, 60), (24, 108)])
    b += kozn(420, 890, 1.1, 1, coat="#3a3a54", arm=[(26, 40), (50, 0)])
    return b


# ---------------------------------------------------------------- 13. Anna alone with the lamp
def anna_lamp():
    b = rect(0, 0, W, 660, "#3a2e3a") + "".join(rect(x, 0, 14, 660, "#463a4a", 0, op(.5)) for x in range(30, W, 96))
    b += rect(0, 600, W, 60, "#00000040") + vgrad(0, 660, W, 240, "#2a1a14", "#0e0808")
    # tall night window, trees bent by the wind, a dark drive
    b += rect(1060, 90, 340, 480, "#141a2a", 4) + line(1230, 90, 1230, 570, "#2a1a14", 12) + line(1060, 280, 1400, 280, "#2a1a14", 10) + rect(1040, 570, 380, 22, "#2a1a14")
    b += path("M1090 570 C1100 440 1150 380 1130 280 M1130 440 C1180 400 1210 380 1190 330", "none", "#0a0e18", 12) + "".join(ell(1090 + i * 30, 300 + (i % 3) * 40, 40, 16, "#0a0e18", 'transform="rotate(-24 1100 330)"') for i in range(3))
    b += path("M1300 570 C1330 470 1280 400 1340 300 M1330 450 C1370 410 1380 380 1370 340", "none", "#0a0e18", 12)
    b += path("M1100 130 q60 20 120 0 M1250 150 q60 30 120 -10", "none", "#3a4a6a", 4, op(.5))
    b += path("M980 90 L1040 90 L1010 570 L930 570 Z", "#5a3a5a") + path("M1420 90 L1480 90 L1520 570 L1440 570 Z", "#5a3a5a") + rect(1000, 70, 460, 14, GOLD, 6)
    # the table with the lamp and an open book, an empty chair opposite
    b += table(520, 640, 520, 200, "#6a4a5a") + lamp(620, 640, 1.2, "#c8603c") + glow(600, 560, 700, "#ffc873", .22)
    b += g(path("M-70 0 L0 -12 L70 0 L66 14 L0 4 L-66 14 Z", "#f4efe2") + path("M0 -12 L0 4", "none", "#8a7a6a", 3), 450, 640, 1.0)
    b += g(rect(-40, -90, 80, 14, "#4a2e1c", 5) + rect(-38, -76, 10, 76, "#4a2e1c") + rect(28, -76, 10, 76, "#4a2e1c") + rect(-42, -200, 12, 118, "#4a2e1c", 5), 880, 840, 1.5, -1)
    b += anna(330, 830, 1.38, 1, sit=True, seat="#4a2e1c", dress="#e8dcd0", arm=[(20, 60), (74, 78)], arm2=[(14, 62), (40, 86)], tilt=6)
    b += dog(1200, 870, .8, -1, "#7a7a82")
    return b


ITEMS = [
 dict(name="p6_pokrovskoe", fn=pokrovskoe, part="6.I", para=1, alt="A summer manor house at Pokrovskoe with lindens; children with baskets run toward the wood while a bald stout man and a girl in a yellow dress stand near.",
      fig=None, art_part=True),
 dict(name="p6_terrace_jam", fn=terrace_jam, part="6.II", para=1, alt="On a sunny terrace women sew and make jam in a copper basin over a spirit lamp, among jars; a pregnant young woman sits at ease.",
      fig={"caption": "Jam on the terrace", "caption_ru": "Варенье на террасе"}, art_part=False),
 dict(name="p6_mushroom_wood", fn=mushroom_wood, part="6.IV", para=1, alt="In a sunlit birch wood a stout bald man and a girl in a white kerchief stand apart with a basket of mushrooms; children play far among the trees.",
      fig={"caption": "Mushrooms in the birch wood", "caption_ru": "За грибами в берёзовой роще"}, art_part=False),
 dict(name="p6_hunt_departure", fn=hunt_departure, part="6.VIII", para=1, alt="At dawn at the porch a carriage and a baggage cart stand ready; three hunters with guns and two setters prepare to leave for the marshes.",
      fig={"caption": "Off to the marshes", "caption_ru": "Отъезд на охоту"}, art_part=False),
 dict(name="p6_marsh_dogs", fn=marsh_dogs, part="6.X", para=2, alt="A wide marsh under clouds with reeds and bright pools; a bearded hunter and a setter on point, other hunters tiny in the distance.",
      fig={"caption": "The snipe marsh", "caption_ru": "Бекасиное болото"}, art_part=False),
 dict(name="p6_dawn_hut", fn=dawn_hut, part="6.XII", para=1, alt="Dawn mist over a peasant yard: a thatched hut, a hay cart, an old woman in the doorway, and a bearded hunter with a gun and his setter.",
      fig={"caption": "Dawn at the peasant hut", "caption_ru": "Рассвет у крестьянской избы"}, art_part=False),
 dict(name="p6_rye_road", fn=rye_road, part="6.XVII", para=1, alt="A dusty road crosses golden rye; a carriage with four horses stops, peasants by a cart talk with the driver as a tired lady looks out.",
      fig={"caption": "The road to Vozdvizhenskoe", "caption_ru": "Дорога в Воздвиженское"}, art_part=False),
 dict(name="p6_anna_dolly", fn=anna_dolly, part="6.XVIII", para=2, alt="In a bright room Anna in a pale dress sits close beside Dolly on a sofa and talks; roses stand in a vase by the garden window.",
      fig={"caption": "Anna and Dolly", "caption_ru": "Анна и Долли"}, art_part=False),
 dict(name="p6_hospital_walk", fn=hospital_walk, part="6.XX", para=22, alt="Two couples walk down a lime alley, the women with parasols, toward a big red hospital building on a rise with scaffolding.",
      fig={"caption": "The walk to the hospital", "caption_ru": "Прогулка к больнице"}, art_part=False),
 dict(name="p6_dinner", fn=dinner, part="6.XXII", para=7, alt="A long dinner table with white cloth and glassware under a chandelier; the mistress, the count, Dolly and the guests sit in formal dress.",
      fig={"caption": "Dinner at the count's", "caption_ru": "Обед у графа"}, art_part=False),
 dict(name="p6_night_candle", fn=night_candle, part="6.XXIII", para=1, alt="By a single candle at night, a woman with loose dark hair in a white gown sits at a bed talking with another woman in a chair.",
      fig={"caption": "The night talk", "caption_ru": "Ночной разговор"}, art_part=False),
 dict(name="p6_election_hall", fn=election_hall, part="6.XXVII", para=1, alt="A tall hall with white columns and chandeliers is full of noblemen in uniforms gathered in groups before a green table on a dais.",
      fig={"caption": "The nobles' elections", "caption_ru": "Дворянские выборы"}, art_part=False),
 dict(name="p6_anna_lamp", fn=anna_lamp, part="6.XXXII", para=6, alt="Late at night Anna sits alone under a lamp with a book, listening to the wind; the window shows bent trees and an empty chair stands opposite.",
      fig={"caption": "Waiting under the lamp", "caption_ru": "Ожидание под лампой"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({"name": it["name"], "part": it["part"], "para": it["para"], "alt": it["alt"], "fig": it["fig"], "art_part": it["art_part"]})
    json.dump(meta, open("art_meta_p6.json", "w"), ensure_ascii=False, indent=1)
    print(len(ITEMS), "pictures")

import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *


# ------------------------------------------------------------ local helpers
def smoke(seed, x0, x1, y0, y1, n, cols=("#8a8590", "#a39ea6", "#6f6a76"), o=.55, rmax=90):
    r = R(seed)
    return "".join(ell(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(rmax * .5, rmax), r.uniform(rmax * .3, rmax * .6), r.choice(cols), op(f"{r.uniform(o*.6, o):.2f}")) for _ in range(n))


def cannon(x, y, s=1.0, flip=1, wood="#5a4028"):
    b = path("M-90 -52 L90 -64 L96 -80 L-84 -70 Z", "#2a2a2e") + rect(-96, -70, 22, 24, "#1c1c20", 6)
    b += rect(-80, -52, 120, 14, wood) + path("M-80 -40 L-150 -10 L-150 -2 L-60 -34 Z", wood)
    b += circ(-10, -34, 34, "none", f'stroke="{wood}" stroke-width="9"') + circ(-10, -34, 6, "#2a2a2e") + line(-10, -66, -10, -2, wood, 5) + line(-42, -34, 22, -34, wood, 5)
    return g(b, x, y, s, flip)


def wagon(x, y, s=1.0, flip=1, body="#7a5a3a", load=""):
    b = rect(-120, -90, 240, 34, body, 4) + rect(-124, -102, 248, 12, "#5a3e28")
    for dx in (-80, 80):
        b += circ(dx, -30, 32, "none", 'stroke="#3a2818" stroke-width="9"') + circ(dx, -30, 6, "#3a2818") + line(dx, -62, dx, 2, "#3a2818", 4) + line(dx - 32, -30, dx + 32, -30, "#3a2818", 4)
    return g(b + load, x, y, s, flip)


def rider(fn, x, y, hs=.8, ms=.46, flip=1, hcol="#6a3c24", **k):
    """a mounted man: man torso above the horse's back, legs hidden behind the horse"""
    sad = 190 * hs
    b = fn(x - flip * 4, y - sad * 1.1 + 140 * ms * .95, ms, flip, **k)
    b += horse(x, y, hs, flip, hcol)
    return b


def fire(x, y, s=1.0):
    b = glow(x, y - 30 * s, 260 * s, "#ff9a3c", .6)
    b += g(path("M-40 0 L40 -10 M-36 -12 L38 4", "none", "#3a2616", 10) + path("M0 -76 C22 -44 24 -22 12 -6 L-12 -6 C-26 -22 -22 -48 0 -76 Z", "#f08a2c") + path("M0 -52 C12 -34 12 -18 6 -6 L-6 -6 C-12 -18 -10 -34 0 -52 Z", "#ffd868"), x, y, s)
    return b


def dome(x, y, s=1.0, col="#d6a83c", wall_="#efe6d2", h=130):
    b = rect(-44, -h, 88, h, wall_) + path(f"M-52 {-h} C-72 {-h-70} -10 {-h-90} 0 {-h-140} C10 {-h-90} 72 {-h-70} 52 {-h} Z", col) + line(0, -h - 140, 0, -h - 176, col, 5) + line(-11, -h - 160, 11, -h - 160, col, 4)
    b += rect(-12, -h + 30, 24, 48, "#6a584a", 12)
    return g(b, x, y, s)


def kremlin_tower(x, y, s=1.0, wall_="#b8553c"):
    b = rect(-40, -200, 80, 200, wall_) + rect(-48, -214, 96, 22, "#9a432e") + "".join(rect(-48 + i * 26, -234, 16, 22, "#9a432e") for i in range(4))
    b += path("M-36 -214 L0 -330 L36 -214 Z", "#3f6a58") + rect(-8, -150, 16, 34, "#3a2a24", 8)
    return g(b, x, y, s)


def sky_dusk():
    return vgrad(0, 0, W, 640, "#43456a", "#a8728a", "#f0a870")


# ------------------------------------------------------------ 1. opener: the army leaves the field of Borodino
def w09_01():
    b = vgrad(0, 0, W, 600, "#9a96a4", "#d8b8a8", "#f2d2a0") + glow(1220, 400, 480, "#fff0c8", .6)
    b += hill(430, "#a4a0a0", 3, 18) + smoke(11, 0, W, 330, 470, 22, rmax=120, o=.5)
    b += hill(500, "#8a8c78", 5, 20)
    # the Raevsky redoubt, a low earth mound in the haze
    b += path("M980 560 L1080 500 L1260 500 L1360 560 Z", "#6a6652") + rect(1090, 486, 160, 20, "#57533f")
    b += smoke(12, 900, 1500, 380, 520, 14, rmax=90, o=.45)
    b += rect(0, 540, W, 360, "#6e7456")
    b += vgrad(0, 600, W, 300, "#6a7250", "#454a34") + tufts(7, 620, 890, 70, "#3e4a2e")
    # the road going out of the field toward the right, a column of the army
    b += path("M-40 760 C300 700 700 690 1100 650 C1300 632 1500 628 1700 630 L1700 700 C1450 700 1250 710 1000 740 C700 780 300 830 -40 880 Z", "#a89870")
    r = R(4)
    x = 40
    for i in range(14):
        xx = x + i * 62 + r.uniform(-8, 8)
        yy = 800 - i * 11 + r.uniform(-4, 4)
        b += soldier_ru(xx, yy, .5 - i * .004, 1, coat="#4a5e3a")
    for i in range(10):
        xx = 700 + i * 55
        yy = 718 - i * 5 + r.uniform(-4, 4)
        b += soldier_ru(xx, yy, .34, 1)
    b += cannon(560, 720, .5, 1) + g("", 0, 0)
    b += wagon(980, 690, .38, 1) + wagon(1260, 668, .32, 1)
    # the grey figure of Kutuzov at the roadside on his horse
    b += rider(kutuzov, 380, 880, hs=.7, ms=.62, flip=1, hcol="#8a8480")
    # fires and trampled field
    b += fire(120, 640, .5) + fire(1480, 596, .4)
    b += "".join(birch(x, 650, 150, 20 + i) for i, x in enumerate((1450, 1500)))
    return b


def birch(x, base, h, seed=1):
    r = R(seed)
    b = rect(x - 6, base - h, 12, h, "#e2ddd0")
    for _ in range(int(h / 26)):
        b += rect(x - 6, base - r.uniform(10, h), r.uniform(6, 12), 4, "#2a2624")
    for _ in range(6):
        yy = base - h * r.uniform(.5, .95)
        d = r.choice([-1, 1])
        b += ell(x + d * r.uniform(10, 40), yy - r.uniform(0, 30), r.uniform(20, 36), r.uniform(10, 18), r.choice(["#b8a050", "#c8a840", "#98a050"]))
    return b


# ------------------------------------------------------------ 2. the council in the Fili hut
def w09_02():
    b = rect(0, 0, W, 660, "#6a4a30") + "".join(rect(0, y, W, 5, "#00000040") for y in range(40, 660, 62))
    b += vgrad(0, 660, W, 240, "#4a3220", "#241408") + rect(0, 650, W, 14, "#2a1a10")
    # the stove, with the little girl on top
    b += rect(30, 280, 330, 380, "#d9d2c0", 4) + rect(30, 270, 330, 22, "#bdb4a0") + rect(100, 520, 130, 140, "#1c1410", 40)
    b += child(240, 272, 1.5, 1, "#a8484a", "#6a4a30") + glow(240, 140, 200, "#ffc873", .15)
    # icon corner with a small red lamp
    b += rect(1280, 120, 130, 160, "#8a6a30", 3) + rect(1292, 132, 106, 136, "#5a4228") + circ(1345, 190, 32, "#d9b050") + path("M1316 268 C1320 214 1370 214 1374 268 Z", "#b44a3a")
    b += glow(1345, 290, 90, "#ff7a3a", .5) + circ(1345, 292, 8, "#ff9a4a") + line(1345, 120, 1345, 280, "#3a2a18", 1)
    # the window, evening
    b += window(640, 130, 210, 260, ("#5a6290", "#e0a078"), rain=False, garden=False, curtain="#6e2a34") + rect(636, 252, 220, 8, "#2a1a14") + rect(742, 130, 8, 260, "#2a1a14")
    # generals behind the table (facing us), Kutuzov in the corner on a bench
    b += kutuzov(1440, 760, 1.6, -1)
    gens = [(520, "#3d5a40", "#4a3a2c", 1, 1.45), (690, "#3d5a40", "#2a2018", 1, 1.4), (860, "#3a5236", "#5a4632", -1, 1.5), (1010, "#3d5a40", "#2a2018", -1, 1.4), (1150, "#46583a", "#5a4632", -1, 1.45)]
    for x, coat, hair, fl, sc in gens:
        b += man(x, 680, sc, fl, coat=coat, trousers="#e8e4d8", hair=hair, style="short", moust=hair)
    # long deal table with maps, in front of them
    b += rect(400, 540, 820, 26, "#d8c8a0", 3) + rect(410, 566, 800, 120, "#7a5a38") + rect(430, 686, 20, 120, "#5a3e24") + rect(1170, 686, 20, 120, "#5a3e24")
    b += path("M520 538 L740 530 L890 538 L740 552 Z", "#e8dcb8") + path("M900 540 L1060 534 L1130 542 L980 554 Z", "#d8ccb0") + line(560, 542, 740, 536, "#8a6a40", 3)
    b += lamp(1040, 540, .5, "#c8603c") + candle(470, 540, .7)
    return b


# ------------------------------------------------------------ 3. Pierre by the soldiers' fire after Borodino
def w09_03():
    b = vgrad(0, 0, W, 560, "#0e1426", "#1e2846", "#4a3a4a")
    r = R(31)
    b += "".join(circ(r.uniform(0, W), r.uniform(0, 380), r.uniform(1, 2.3), "#f4f0dc", op(f"{r.uniform(.4, .9):.2f}")) for _ in range(90))
    b += hill(520, "#1a2030", 3, 20) + hill(560, "#10141e", 6, 14)
    # the line of distant fires on the field behind, and smoke
    b += "".join(glow(x, 548, 70, "#ff8a3a", .55) + circ(x, 548, 4, "#ffc060") for x in (130, 330, 520, 760, 1020, 1240, 1500))
    b += smoke(8, 0, W, 430, 520, 16, cols=("#2a2c3c", "#3a3c4c", "#222432"), o=.6, rmax=120)
    b += rect(0, 580, W, 320, "#1c2420") + vgrad(0, 640, W, 260, "#1e2822", "#0c1210") + tufts(5, 650, 890, 40, "#2a3a2a")
    b += path("M-40 760 C400 700 900 700 1700 740 L1700 800 C900 770 400 800 -40 830 Z", "#2a2a2a", "", 0, op(.5))
    # the fire with an iron pot, soldiers and Pierre
    b += glow(800, 700, 620, "#ff9a3c", .55)
    b += rect(752, 640, 8, 70, "#2a1a10") + rect(852, 640, 8, 70, "#2a1a10") + line(750, 644, 862, 644, "#2a1a10", 6)
    b += ell(806, 672, 44, 34, "#1c1c20") + ell(806, 650, 44, 10, "#3a3a40") + ell(806, 650, 38, 7, "#8a6a40")
    b += fire(806, 800, 1.2)
    b += soldier_ru(560, 800, 1.35, 1) + soldier_ru(430, 770, 1.2, 1, moust=None)
    b += soldier_ru(1080, 800, 1.35, -1) + soldier_ru(1230, 770, 1.2, -1)
    b += pierre(960, 860, 1.5, -1, arm=[(30, 62), (60, 84)])
    b += smoke(9, 700, 900, 690, 760, 4, cols=("#3a3040", "#4a3a44"), o=.35, rmax=40)
    return b


# ------------------------------------------------------------ 4. the Rostovs' yard: carts for the wounded
def w09_04():
    b = vgrad(0, 0, W, 520, "#a8c0d8", "#d8dcc8", "#f4e4b8") + glow(1300, 220, 380, "#fff4cc", .6)
    b += rect(0, 430, W, 470, "#b8a47a") + vgrad(0, 560, W, 340, "#b09a6c", "#8a7650")
    # the house, a long cream wall with columns and green roof
    b += rect(0, 150, 1100, 330, "#e8d8b0") + path("M-30 154 L120 60 L1000 60 L1130 154 Z", "#4a7a5a") + rect(0, 150, 1100, 16, "#c8b890")
    for i in range(7):
        b += rect(60 + i * 150, 220, 62, 110, "#4a4450") + rect(56 + i * 150, 214, 70, 8, "#c8b890") + line(91 + i * 150, 220, 91 + i * 150, 330, "#e8d8b0", 4)
    b += rect(470, 330, 170, 150, "#d8c8a0") + rect(500, 350, 110, 130, "#4a3024") + rect(450, 322, 210, 14, "#c8b890")
    # trees of the yard
    b += tree(1260, 500, 340, "#3a2a1e", ("#a0a040", "#c89a30", "#8a9a38"), seed=7) + tree(1500, 470, 280, "#3a2a1e", ("#b0a040", "#d0a030", "#98a038"), seed=8)
    # a cart with wounded officers lying under blankets, and the Rostov's carriage packed
    load = rect(-110, -150, 220, 62, "#c8c0a8", 6) + rect(-70, -170, 56, 36, "#efe6d2", 14) + rect(30, -166, 52, 34, "#efe6d2", 14) + path("M-110 -120 L110 -120", "none", "#8a8070", 3)
    load += rect(-40, -172, 14, 18, "#e4b89a", 6, op(.0))
    b += wagon(270, 740, 1.7, 1, "#8a6a40", load) + horse(640, 750, .85, 1, "#7a5030")
    b += wagon(1400, 760, 1.4, -1, "#6a5030", rect(-100, -190, 200, 90, "#8a3a30", 8) + rect(-96, -230, 192, 50, "#5a4430", 10))
    b += count_rostov(880, 830, 1.7, 1, arm=[(34, 50), (80, 62)])
    b += man(1040, 820, 1.5, -1, coat="#3d5a40", trousers="#e8e4d8", hair="#5a3a24", style="short", moust="#5a3a24", arm=[(14, 70), (30, 120)])
    b += natasha(1170, 860, 1.5, -1) + peasant(500, 850, 1.45, 1)
    b += g(rect(-20, -40, 40, 40, "#8a6a40") + rect(-14, -64, 28, 24, "#a8855a"), 760, 880, 1.2)
    return b


# ------------------------------------------------------------ 5. the army passes through Moscow, over the Moskva bridge
def w09_05():
    b = vgrad(0, 0, W, 520, "#a8b8c8", "#e8d8b8", "#f6dca8") + glow(1180, 260, 500, "#fff0c0", .55)
    # the Kremlin across the river
    b += rect(0, 380, W, 70, "#b8553c") + "".join(rect(i * 34, 366, 20, 18, "#b8553c") for i in range(48))
    for x, hh in ((300, 1.0), (700, 1.25), (1100, 1.1), (1480, 1.0)):
        b += kremlin_tower(x, 450, hh)
    b += dome(520, 380, 1.1) + dome(900, 380, 1.3, "#e0b440") + dome(1260, 380, .9, "#4a7a8a")
    # the river and the bridge
    b += vgrad(0, 450, W, 450, "#7a98b0", "#50708a") + path("M0 480 Q400 470 800 486 T1600 480", "none", "#d8ecf4", 3, op(.5))
    b += path("M0 560 L1600 540 L1600 640 L0 660 Z", "#a89870") + rect(0, 646, W, 16, "#6a5a40")
    for x in (200, 560, 920, 1280):
        b += rect(x, 662, 60, 160, "#7a6a58") + path(f"M{x-30} 820 Q{x+30} 780 {x+90} 820", "#7a98b0", "", 0, op(.0))
    b += rect(0, 790, W, 110, "#4a6a80", 0, op(.3))
    # soldiers crowding the bridge, carts of the townsfolk
    r = R(14)
    for i in range(22):
        xx = 40 + i * 72 + r.uniform(-14, 14)
        yy = 650 + (i % 3) * 12 + r.uniform(-6, 6)
        b += soldier_ru(xx, yy, r.uniform(.44, .54), -1 if i % 7 else 1)
    b += wagon(420, 640, .4, -1) + wagon(1040, 640, .4, -1)
    b += cannon(1280, 650, .48, -1)
    # near foreground: an officer on horse and a woman with bundle watching from the embankment
    b += rect(0, 720, W, 180, "#a89870") + vgrad(0, 730, W, 170, "#a89870", "#7a6a48")
    b += rider(lambda *a, **k: man(*a, coat="#3d5a40", trousers="#e8e4d8", hair="#3a2a20", style="short", moust="#3a2a20", **k), 1180, 880, hs=1.05, ms=.74, flip=-1, hcol="#5a3a24")
    b += rider(lambda *a, **k: man(*a, coat="#3d5a40", trousers="#e8e4d8", hair="#5a3a24", style="short", **k), 1420, 890, hs=1.0, ms=.7, flip=-1, hcol="#3a2a22")
    b += peasant(300, 880, 1.5, 1) + woman(180, 890, 1.45, 1, dress="#8a5a3a", hair="#6a4a30", style="scarf")
    b += g(rect(-34, -60, 68, 60, "#a8855a", 8) + rect(-24, -74, 48, 20, "#8a6a40", 6), 240, 892, 1.3)
    b += smoke(3, 0, W, 240, 340, 8, cols=("#e8d8c0", "#f0e0c8"), o=.4, rmax=100)
    return b


# ------------------------------------------------------------ 6. Murat's cavalry enters empty Moscow, the Arbat
def w09_06():
    b = vgrad(0, 0, W, 520, "#8a9ab8", "#d8c0a0", "#f2c890") + glow(1320, 300, 400, "#fff0c0", .5)
    # empty street between wooden and stone houses, a church with a green dome
    def hs(x, y, w_, h_, col, roof):
        return rect(x, y, w_, h_, col) + path(f"M{x-14} {y+2} L{x+w_/2:.0f} {y-60} L{x+w_+14} {y+2} Z", roof) + "".join(rect(x + 20 + i * 54, y + 40, 30, 46, "#4a4450") + rect(x + 20 + i * 54, y + 34, 30, 6, "#e8d8b0") for i in range(int((w_ - 20) / 54)))
    b += hs(0, 330, 420, 330, "#d8c498", "#6a4a3a") + hs(1180, 310, 440, 350, "#c8b48a", "#5a6a50")
    b += hs(430, 410, 260, 250, "#b89870", "#7a5a4a")
    b += dome(930, 600, 1.2, "#4a7a68", "#efe6d2", 150)
    b += rect(0, 640, W, 260, "#a49070") + path("M300 900 L700 640 L900 640 L1500 900 Z", "#bba682") + path("M470 900 L760 640 L820 640 L980 900 Z", "#cdb994", "", 0, op(.5))
    b += tufts(9, 760, 890, 20, "#7a7a50")
    # shutters closed, a lone dog? keep it empty: a few Russians (townspeople) on the left, bareheaded
    b += peasant(300, 800, 1.1, 1) + woman(200, 806, 1.05, 1, dress="#8a5a4a", hair="#6a4a30", style="scarf") + peasant(110, 790, .95, 1)
    # French column coming up the street toward us: cavalry in front with Murat in plumes
    r = R(2)
    for i, (x, y, s_) in enumerate([(930, 700, .5), (1000, 730, .58), (860, 730, .58)]):
        b += rider(soldier_fr, x, y, hs=s_ * .85, ms=s_ * .5, flip=-1 if i != 2 else 1, hcol="#5a3a24")
    for i in range(6):
        b += soldier_fr(780 + i * 36, 668 + i * 3, .34, 1)
    b += rider(lambda *a, **k: man(*a, coat="#3a6aa8", trousers="#f0e8d0", hair="#14101a", style="long", moust="#14101a", **k), 1140, 880, hs=1.3, ms=.9, flip=-1, hcol="#e8e4dc")
    b += path("M1086 566 q-40 -80 20 -90 q50 6 14 90", "none", "#f4f0e8", 10) + path("M1090 478 Q1100 440 1126 462", "none", "#c83a3a", 8)
    b += rider(soldier_fr, 1420, 890, hs=1.05, ms=.72, flip=-1, hcol="#3a2a22")
    # a small field gun being pushed in front of the church
    b += cannon(520, 720, .5, 1)
    return b


# ------------------------------------------------------------ 7. Pierre and Captain Ramballe at supper
def w09_07():
    b = wall("#7a5a3e", "#5a3e2a", "#3a2418", 650)
    b += window(1120, 120, 260, 340, ("#5a1e18", "#e86a2a"), rain=False, garden=False, curtain="#4a2a2a")
    b += glow(1250, 280, 380, "#ff7a30", .4) + rect(1245, 120, 10, 340, "#2a1a14")
    # distant tall dark houses against the glow in the window
    b += rect(1134, 380, 60, 80, "#2a1814") + rect(1300, 340, 70, 120, "#2a1814") + path("M1200 460 L1200 400 L1240 360 L1240 460 Z", "#2a1814")
    b += frame(160, 150, 240, 200, "#5a5a48") + frame(470, 170, 160, 120, "#4a5a50")
    # the table, a samovar, a candelabrum, bottle, omelette
    b += table(700, 560, 620, 230, "#e9e2d0")
    b += samovar(560, 556, .9) + plate(780, 556, "#d8b048", .9) + plate(880, 548, "#a8602c", .8) + cup(660, 560, .9) + cup(970, 548, .9)
    b += rect(830, 498, 22, 56, "#2a4a30", 4) + rect(836, 478, 10, 24, "#2a4a30") + candle(720, 552, .9)
    # Pierre (peasant coat, spectacles) at the left, the French captain facing him
    b += pierre(420, 880, 1.8, 1, sit=True, coat="#5a4a3c", arm=[(30, 64), (64, 88)], seat="#4a3220")
    b += man(1010, 880, 1.75, -1, coat="#2a3a68", trousers="#d8d4c8", hair="#3a2c22", style="short", moust="#3a2c22", sit=True, seat="#4a3220", arm=[(40, 20), (88, -18)], arm2=[(-8, 62), (30, 90)])
    b += rect(924, 372, 20, 12, "#c8b060", 2, op(.0))
    return b


ITEMS = [
    dict(name="w09_01", fn=w09_01, part="3.3.I", en=0,
         alt="The Russian army marches away from the smoke-hazed field of Borodino along a dusty road at dusk, Kutuzov on a grey horse by the roadside.",
         fig={"caption": "After Borodino, the army withdraws", "caption_ru": "После Бородина армия отходит"}, art_part=True),
    dict(name="w09_02", fn=w09_02, part="3.3.IV", en=1,
         alt="In a peasant hut at Fili generals in green coats stand round a deal table with maps, old Kutuzov in the corner, a little girl peeping from the stove.",
         fig={"caption": "The council of war at Fili", "caption_ru": "Военный совет в Филях"}, art_part=False),
    dict(name="w09_03", fn=w09_03, part="3.3.VIII", en=4,
         alt="At night Pierre sits with Russian soldiers round a bivouac fire and an iron pot of mash, the fires of the battlefield glowing behind.",
         fig={"caption": "Pierre at the soldiers' fire", "caption_ru": "Пьер у солдатского костра"}, art_part=False),
    dict(name="w09_04", fn=w09_04, part="3.3.XV", en=3,
         alt="In the sunny yard of the Rostovs' Moscow house, carts are loaded for departure and wounded officers are lifted into one of them.",
         fig={"caption": "Carts for the wounded", "caption_ru": "Подводы для раненых"}, art_part=False),
    dict(name="w09_05", fn=w09_05, part="3.3.XXI", en=2,
         alt="Russian troops, guns and carts crowd the bridge over the Moskva beneath the Kremlin walls as the army passes through Moscow.",
         fig={"caption": "The army crosses Moscow", "caption_ru": "Армия проходит через Москву"}, art_part=False),
    dict(name="w09_06", fn=w09_06, part="3.3.XXVI", en=1,
         alt="French cavalry with a plumed commander ride up an almost empty street in Moscow, a few townspeople watching from the side.",
         fig={"caption": "The French enter Moscow", "caption_ru": "Французы входят в Москву"}, art_part=False),
    dict(name="w09_07", fn=w09_07, part="3.3.XXIX", en=7,
         alt="Pierre and the French captain Ramballe sit at a table with a samovar and supper while the red glow of a fire shows in the window.",
         fig={"caption": "Supper with Captain Ramballe", "caption_ru": "Ужин с капитаном Рамбалем"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_w09.json", "w"), ensure_ascii=False, indent=1)

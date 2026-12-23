"""Pictures of parts I-II (second batch)."""
from tbart import *

PICS, INFO = {}, {}
pic = registry(PICS, INFO)

PLAIN = dict(hair="#2a1a12", moust="#2a1a12", style="short", coat="#2a2a30", baggy="#2a2a30")


def b_lying(x, y, s=1.0, coat="#a8322e", baggy="#2c4a8a", flip=1):
    b = path("M-150 -10 C-150 -50 -60 -60 -10 -52 L120 -48 L150 -10 Z", baggy) + path("M-170 -22 C-170 -70 -80 -80 -40 -60 L-40 -10 L-170 -6 Z", coat)
    b += ell(-190, -40, 30, 26, SKIN) + path("M-208 -56 C-200 -80 -178 -70 -170 -54 Z", "#2a1a12") + path("M-204 -26 q-24 8 -42 24", "none", "#2a1a12", 6)
    b += ell(150, -20, 30, 14, "#241410") + rect(-60, -70, 130, 14, "#c8a04a", 4)
    return g(b, x, y, s, flip)


def b_cassock(x, y, s, flip, who):
    d = dict(coat="#2a2a30", trousers="#2a2a30", hair="#2a1a12", moust="#2a1a12" if who == "ostap" else None, style="short", wide=1.15 if who == "ostap" else .9)
    return man(x, y, s, flip, **d)


def b_room_floor(night=False):
    return b_hut(640, night)


def b_hut(fy=640, night=False):
    b = rect(0, 0, W, fy, "#e6dcc0" if not night else "#5a4a3c") + rect(0, 0, W, 70, "#4a3220") + "".join(rect(x, 0, 18, 70, "#3a2616") for x in range(60, W, 300))
    b += rect(0, fy - 14, W, 14, "#8a6a44") + vgrad(0, fy, W, H - fy, "#6a4a2a", "#2a1a10")
    b += rect(1180, 190, 340, 450, "#efe8d6", 6) + path("M1180 190 L1520 190 L1480 150 L1220 150 Z", "#c8bda0") + rect(1260, 420, 180, 160, "#2a1a14", 12) + ell(1350, 500, 60, 50, "#6a2a18")
    b += rect(200, 140, 190, 130, "#6a4a2a", 4) + rect(212, 152, 166, 106, "#a8825a") + circ(295, 205, 28, "#d8b04a") + path("M270 250 L295 232 L320 250 Z", "#8a2a2a") + path("M120 150 L420 150", "none", "#f4f0e0", 14)
    b += "".join(path(f"M{x} 150 q8 40 0 90", "none", "#f4f0e0", 10) for x in (150, 440)) + glow(295, 300, 140, "#ffcf78", .5) + ell(295, 290, 8, 11, "#ffd868")
    b += rect(60, 560, 520, 28, "#6a4a2a", 5) + rect(80, 588, 24, 52, "#4a3018") + rect(530, 588, 24, 52, "#4a3018")
    return b


def b_mother(x, y, s=1.0, flip=1, tilt=3, **k):
    k.setdefault("dress", "#6a4a5a")
    return woman(x, y, s * .92, flip, hair="#cfcac0", style="scarf", wide=1.12, tilt=tilt, **k)


@pic("02_fistfight", "In the yard old Bulba and his elder son square up to wrestle while the mother rushes toward them with raised hands and the servants watch",
     [[0.5, 0.62], [0.22, 0.65], [0.8, 0.62]])
def fistfight():
    b = sky("day", 2, 500) + steppe(480, "summer", 6) + house(1250, 560, 1.15, "#f0e8d2", "#b89a4a") + tree(120, 620, 300, seed=4)
    b += taras(640, 830, 1.65, 1, arm=[(40, 40), (80, 0)], arm2=[(40, 50), (70, 10)])
    b += ostap(930, 830, 1.65, -1, arm=[(40, 40), (80, 0)], arm2=[(40, 50), (70, 10)])
    b += andriy(1160, 800, 1.3, -1, **{"style": "short"})
    b += b_mother(330, 800, 1.4, 1, arm=[(30, -40), (50, -110)], arm2=[(20, -30), (40, -100)])
    b += cossack(1420, 760, 1.2, -1, coat="#6a5a3a", baggy="#4a4a4a") + cossack(1500, 780, 1.15, -1, coat="#4a6a4a", baggy="#4a4a4a")
    b += dust_cloud(780, 840, 300, 3, "#d8c89a", .5, 8)
    return b


@pic("03_best_room", "Bulba leads his sons into the best room of the cottage while two serving-girls in red beads slip out past the laden table",
     [[0.5, 0.55], [0.2, 0.35], [0.8, 0.55]], "flicker")
def best_room():
    b = b_room_floor() + table(740, 560, 620, 170, "#f2ede0")
    b += plate(600, 548, "#b8602c", 1.1) + plate(740, 552, "#c89048", 1.1) + plate(880, 548, "#8a2a2a", 1.1) + cup(670, 546) + cup(820, 546)
    b += rug(800, 800, 520)
    b += taras(430, 830, 1.5, 1, arm=[(30, 50), (70, 40)]) + ostap(1030, 840, 1.5, -1, **{"style": "short"}) + andriy(1170, 850, 1.45, -1, style="short")
    b += woman(1460, 810, 1.3, -1, dress="#e8e0d0", hair="#3a2618", style="scarf") + woman(1530, 830, 1.25, -1, dress="#e8e0d0", hair="#6a4a2a", style="scarf")
    b += glow(1000, 200, 500, "#ffcf78", .25)
    return b


@pic("04_feast_captains", "Bulba stands at the head of a long table and presents his sons to the grey-moustached captains of hundreds and the chief men of the regiment",
     [[0.5, 0.45], [0.25, 0.6], [0.78, 0.6]], "flicker")
def feast_captains():
    b = b_room_floor(night=True) + table(780, 560, 1200, 150, "#f2ede0")
    cols = ["#2c4a8a", "#a8322e", "#2a6a4a", "#8a5a2a", "#6a3a6a", "#4a5a7a"]
    for i in range(6):
        x = 230 + i * 190
        b += cossack(x, 650 + (i % 2) * 8, 1.2, 1 if i < 3 else -1, coat=cols[i], hair="#cfcac0" if i % 2 else "#3a2618", moust="#cfcac0" if i % 2 else "#3a2618", sit=True, seat="#4a2e1c") if False else cossack(x, 670, 1.25, 1 if i < 3 else -1, coat=cols[i], hair="#cfcac0" if i % 2 else "#3a2618", moust="#cfcac0" if i % 2 else "#3a2618")
    for x in range(260, 1400, 160):
        b += cup(x, 552, 1.0) + plate(x + 60, 556, "#b8602c", .9)
    b += taras(790, 880, 1.7, 1, arm=[(30, 30), (60, -20)]) + ostap(560, 890, 1.45, 1) + andriy(1010, 890, 1.4, -1, style="short")
    b += candle(500, 548, 1.2) + candle(1100, 548, 1.2) + glow(800, 300, 600, "#ffcf78", .3)
    return b


@pic("05_bulba_porch", "Old Bulba, restless and stubborn, stands on the porch of his farmstead with a pipe at sunset, his horse at the post",
     [[0.42, 0.55], [0.75, 0.5], [0.15, 0.7]])
def bulba_porch():
    b = sky("dusk", 5, 520) + steppe(500, "dusk", 7) + tree(160, 620, 320, seed=11) + tree(1480, 600, 260, seed=12)
    b += house(900, 640, 1.5, "#e8dcc0", "#9a7a3a", True)
    b += rect(330, 610, 760, 24, "#5a3e24") + rect(340, 634, 20, 60, "#3a281a") + rect(1060, 634, 20, 60, "#3a281a")
    b += taras(650, 640, 1.6, 1, arm=[(20, 60), (60, 70)], arm2=[(30, 40), (70, -10)])
    b += line(1230, 760, 1230, 600, "#3a281a", 14) + horse(1330, 800, .9, -1, "#2a1a12")
    b += glow(660, 380, 180, "#ffb860", .25) + smoke(720, 430, 140, 3, "#cfcac0", .5, 18)
    return b


@pic("06_sech_dream", "Taras sits smoking by the window and in his thoughts, pale in the glow, Zaporozhian horsemen ride along the Dnieper toward the Sech",
     [[0.28, 0.6], [0.72, 0.4], [0.7, 0.65]], "flicker")
def sech_dream():
    b = b_room_floor(night=True) + window(980, 130, 460, 360, ("#2c3a6a", "#b0607a"), rain=False, garden=False, curtain="#6e2a34")
    b += rect(990, 380, 440, 100, "#26408a", 0, op(.8)) + river(420, 490, ("#6a90b0", "#3a5a7a"), 5, "#5a6a3a").replace('<rect x="0"', '<rect x="990"') if False else ""
    b += g(river(380, 490, ("#6a90b0", "#3a5a7a"), 5, "#5a6a3a"), 0, 0, 1, 1, 'opacity="0"')
    b += "".join(g(horse(0, 0, 1, 1, "#e8e0d0") + man(6, -118, .82, 1, coat="#e8e0d0", trousers="#e8e0d0", hair="#e8e0d0", style="cossack", sit=True), 1020 + i * 120, 470, .26, 1, op(.7)) for i in range(3))
    b += taras(400, 840, 1.7, 1, sit=True, seat="#4a2e1c", arm=[(20, 60), (60, 40)], arm2=[(30, 40), (70, 0)])
    b += smoke(520, 480, 220, 2, "#cfcac0", .45, 24) + candle(1250, 650, 1.1)
    return b


@pic("07_mother_night", "At night the mother bends over her two sleeping sons, stroking their hair, while Bulba sleeps sprawled on a bench in the moonlit cottage",
     [[0.4, 0.62], [0.68, 0.7], [0.15, 0.45]], "flicker")
def mother_night():
    b = b_room_floor(night=True) + window(180, 150, 300, 300, ("#0a0d2a", "#26305a"), rain=False, garden=False, curtain=None)
    b += circ(330, 250, 40, "#f2e8cc") + glow(330, 250, 420, "#cfd8f0", .3)
    b += rect(500, 640, 800, 40, "#7a5a3a", 6) + rect(520, 680, 20, 90, "#4a3018") + rect(1260, 680, 20, 90, "#4a3018")
    b += b_lying(780, 640, 1.5, "#2c3e6a", "#a8322e", 1) + b_lying(1130, 640, 1.5, "#6a2a3a", "#2c4a8a", 1)
    b += b_mother(900, 900, 1.9, 1, tilt=22, arm=[(40, 90), (100, 140)], arm2=[(30, 90), (70, 150)])
    b += b_lying(1130, 880, .8, "#5a3a24", "#27407a", -1) if False else ""
    b += candle(1420, 640, 1.2) + glow(930, 560, 420, "#ffc060", .25)
    return b


@pic("08_dawn_departure", "At dawn Bulba rouses the sons in the yard, the horses saddled and the servants bringing out bundles under a pink sky",
     [[0.5, 0.62], [0.22, 0.65], [0.8, 0.62]])
def dawn_departure():
    b = sky("dawn", 3, 520) + steppe(500, "dusk", 8) + house(260, 600, 1.1, "#e8dcc0", "#9a7a3a") + tree(1500, 590, 260, seed=3)
    b += horse(780, 770, 1.0, -1, "#2a1a12") + horse(1000, 800, 1.0, -1, "#8a6a40") + horse(1220, 790, 1.0, -1, "#c8c2b4")
    b += taras(560, 840, 1.6, 1, arm=[(40, 40), (80, 0)]) + ostap(1360, 850, 1.4, -1) + andriy(1470, 860, 1.35, -1)
    b += cossack(690, 700, 1.0, 1, coat="#6a5a3a", baggy="#4a4a4a", arm=[(30, 40), (70, 60)])
    return b


@pic("10_farewell_gate", "The mother rushes to her younger son's horse at the gate, clinging to the stirrup as the three riders set out",
     [[0.32, 0.62], [0.6, 0.55], [0.85, 0.6]])
def farewell_gate():
    b = sky("day", 9, 480) + steppe(470, "summer", 9)
    b += rect(60, 380, 20, 350, "#4a3018") + rect(560, 380, 20, 350, "#4a3018") + rect(40, 360, 560, 22, "#5a3e24") + house(140, 640, .8, "#e8dcc0", "#9a7a3a")
    b += rider(920, 800, 1.1, -1, "taras", "#2a1a12") + rider(1240, 800, 1.05, -1, "ostap", "#8a6a40") + rider(640, 840, 1.1, -1, "andriy", "#c8c2b4", arm=[(30, 90), (-10, 130)])
    b += b_mother(430, 840, 1.55, 1, tilt=-8, arm=[(60, -20), (100, -60)], arm2=[(50, -10), (80, -40)])
    b += cossack(160, 780, 1.1, 1, coat="#6a5a3a", baggy="#4a4a4a")
    return b


@pic("12_seminary_ostap", "In the Kiev seminary school pupils in long cassocks sit at benches under the master, and the sturdy Ostap holds his place in the back row",
     [[0.5, 0.55], [0.82, 0.62], [0.2, 0.55]])
def seminary_ostap():
    b = rect(0, 0, W, 640, "#d8cfb4") + rect(0, 0, W, 60, "#4a3220") + vgrad(0, 640, W, 260, "#7a5a3a", "#2a1a10")
    b += window(120, 120, 300, 300, ("#8aa8c8", "#c8d4d8"), rain=False, garden=False, curtain=None) + window(1180, 120, 300, 300, ("#8aa8c8", "#c8d4d8"), rain=False, garden=False, curtain=None)
    b += rect(560, 150, 480, 230, "#2a3a30", 6) + "".join(line(590, 190 + i * 38, 590 + 300 - i * 30, 190 + i * 38, "#e8e4d8", 4, op(.6)) for i in range(4))
    for row, yy in ((0, 720), (1, 840)):
        for i in range(6):
            x = 200 + i * 230 + row * 90
            b += rect(x - 80, yy - 70, 160, 14, "#6a4a2a", 4) + rect(x - 70, yy - 56, 12, 56, "#4a3018") + rect(x + 58, yy - 56, 12, 56, "#4a3018")
            b += b_cassock(x, yy - 70, 1.05 - row * 0.0, 1, "ostap" if (row == 0 and i == 3) else "andriy") if False else man(x, yy - 70, 1.0, 1, coat=["#2a2a30", "#3a2a24", "#2a3040"][i % 3], trousers="#2a2a30", hair="#3a2618", style="short", wide=1.15 if (row == 0 and i == 3) else .9, sit=True, seat="#4a3018") if False else man(x, yy - 20, 1.0, 1, coat=["#2a2a30", "#3a2a24", "#2a3040"][i % 3], trousers="#2a2a30", hair="#3a2618", style="short", wide=1.25 if (row == 1 and i == 3) else .9)
    b += man(1400, 700, 1.5, -1, coat="#3a2a4a", trousers="#2a2030", hair="#cfcac0", style="bald", moust="#cfcac0", arm=[(30, 60), (70, 40)]) + rect(1230, 520, 80, 56, "#8a2a2a", 3)
    return b


@pic("13_andriy_kiev", "In a Kiev street the young Andriy stands beneath a balcony and gazes up at a lady in white framed by flowers, the golden domes behind",
     [[0.68, 0.3], [0.3, 0.7], [0.5, 0.2]])
def andriy_kiev():
    b = sky("day", 5, 500)
    b += "".join(church(x, 560, s, "#e8e0cc", "#d8b04a") for x, s in ((250, .9), (480, .7), (1380, .8)))
    b += rect(0, 540, W, 360, "#a8946a") + vgrad(0, 640, W, 260, "#8a7650", "#3a2c1c")
    b += rect(900, 80, 700, 600, "#e4d6b4") + rect(900, 80, 700, 40, "#8a3a30") + rect(1060, 190, 180, 260, "#2a2a3a") + rect(1360, 190, 150, 260, "#2a2a3a")
    b += rect(1020, 420, 260, 30, "#3a2a1c") + "".join(rect(1030 + i * 50, 450, 8, 60, "#3a2a1c") for i in range(5)) + "".join(circ(1040 + i * 38, 410, 16, c) for i, c in enumerate(("#c84a6a", "#f4d848", "#c84a6a", "#f4f0e8", "#c84a6a", "#f4d848")))
    b += lady(1150, 450, .95, 1, arm=[(30, 40), (20, 80)])
    b += rect(40, 560, 500, 20, "#6a5a3a", 0, op(.0))
    b += andriy(520, 850, 1.8, 1, tilt=-10, arm=[(40, 50), (70, 10)]) + cossack(260, 840, 1.1, 1, coat="#6a5a3a", baggy="#4a4a4a") + cossack(1380, 840, 1.1, -1, coat="#4a5a7a", baggy="#2a2a30")
    return b


@pic("14_steppe_green", "The rich green sea of the steppe: three riders vanish into grass so tall that only the red top of a cap shows above it",
     [[0.5, 0.55], [0.7, 0.5], [0.3, 0.7]])
def steppe_green():
    b = sky("day", 7, 440) + steppe(430, "spring", 6)
    b += rect(0, 560, W, 20, "#6a9a3a", 0, op(.0))
    b += rider(900, 760, .85, -1, "taras", "#2a1a12") + rider(1120, 770, .8, -1, "ostap", "#5a3a22") + rider(690, 770, .8, -1, "andriy", "#c8c2b4")
    r = R(9)
    b += "".join(path(f"M{x:.0f} 900 q{r.uniform(-14, 14):.0f} -{r.uniform(60, 120):.0f} {r.uniform(-30, 30):.0f} -{r.uniform(90, 190):.0f}", "none", c, 6) for x in range(-20, W, 14) for c in [r.choice(["#5a8a2a", "#3e7a2a", "#78a038"])])
    b += flowers(9, 0, W, 560, 880, 120, ("#f4d848", "#c84a6a", "#8a60b0", "#f4f0e8", "#4a7ac8"))
    return b


@pic("15_steppe_rest", "At midday the three travellers rest in the grass beside a small fire and a pot of kulish, their horses grazing at the side",
     [[0.5, 0.65], [0.25, 0.6], [0.78, 0.6]], "flicker")
def steppe_rest():
    b = sky("day", 3, 480) + steppe(460, "summer", 11)
    b += horse(240, 760, .9, 1, "#2a1a12") + horse(1380, 740, .9, -1, "#8a6a40") + horse(1220, 700, .75, -1, "#c8c2b4")
    b += fire(800, 790, 1.2) + g(ell(0, 0, 60, 14, "#2a2a2a") + path("M-50 0 L-40 -50 L40 -50 L50 0 Z", "#3a3a3a") + ell(0, -50, 40, 10, "#6a4a2a"), 800, 780, 1.1)
    b += taras(560, 880, 1.5, 1, sit=True, arm=[(30, 50), (80, 70)]) + ostap(1020, 890, 1.4, -1, sit=True) + andriy(1160, 880, 1.35, -1, sit=True)
    b += smoke(800, 640, 200, 4, "#cfcac0", .4, 20)
    return b


@pic("16_dnieper_ferry", "A ferry crowded with carts and people lies at the bank of the broad Dnieper while the three travellers wait among quarrelling passengers",
     [[0.6, 0.55], [0.25, 0.7], [0.85, 0.5]])
def dnieper_ferry():
    b = sky("day", 8, 380) + river(380, 700, ("#5a8aa8", "#2a5472"), 4, "#6a7a4a") + reeds(0, 420, 700, 3, 40) + steppe(640, "summer", 12)[0:0]
    b += rect(0, 690, W, 210, "#a89860") + vgrad(0, 700, W, 200, "#8a7a4a", "#4a3a20") + reeds(1100, 1600, 720, 5, 30)
    b += rect(560, 540, 640, 36, "#6a4a2a", 6) + rect(540, 560, 680, 30, "#4a3018", 6) + line(880, 540, 880, 300, "#4a3018", 8) + path("M880 310 L1020 520 L880 520 Z", "#e8e0cc")
    b += wagon(700, 540, .9, 1) + wagon(1020, 550, .8, -1, "#a89870")
    b += cossack(820, 540, 1.0, 1, coat="#a8322e", baggy="#2c4a8a") + woman(1130, 540, .9, -1, dress="#6a4a5a", hair="#cfcac0", style="scarf")
    b += rider(330, 840, .95, 1, "taras", "#2a1a12") + rider(160, 860, .95, 1, "ostap", "#5a3a22") + rider(500, 880, .95, 1, "andriy", "#c8c2b4")
    b += cossack(1180, 860, 1.4, -1, coat="#2c4a8a") + yankel(1350, 870, 1.35, -1) + woman(1480, 870, 1.3, -1, dress="#8a3a4a", hair="#3a2618", style="scarf")
    return b


@pic("17_sleeping_zaporozhian", "A Zaporozhian in wide red trousers lies sprawled asleep across the road like a lion, and Taras and his sons pull up to look at him",
     [[0.45, 0.72], [0.75, 0.55], [0.2, 0.6]])
def sleeping_zaporozhian():
    b = sky("day", 4, 460) + steppe(450, "gold", 13) + rect(0, 700, W, 200, "#b8a470") + vgrad(0, 700, W, 200, "#b8a470", "#7a6a44")
    b += b_lying(520, 830, 2.0, "#2c4a8a", "#a8322e", 1)
    b += rider(1130, 760, 1.15, -1, "taras", "#2a1a12") + rider(1380, 780, 1.1, -1, "ostap", "#5a3a22") + rider(1520, 800, 1.0, -1, "andriy", "#c8c2b4")
    b += kuren(300, 520, .5, 1) + kuren(1000, 500, .4, 1)
    return b

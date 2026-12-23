"""Pictures of parts III-IV (Sech life, the rada, Kirdyaga elected, the ferry, the Jews, the departure)."""
from tbart import *

PICS, INFO = {}, {}
pic = registry(PICS, INFO)
COATS = ["#2c4a8a", "#a8322e", "#2a6a4a", "#8a5a2a", "#6a3a6a", "#3a6a8a", "#8a2a3a", "#5a5a2a"]
BAGS = ["#a8322e", "#2c4a8a", "#27407a", "#8a2a2a", "#2a4a6a"]


def c_crowd(x0, x1, y0, y1, n, seed=1, s0=1.0, s1=1.35, arms=True, hat=True):
    """Overlapping Cossacks in varied coats, back rows first."""
    r = R(seed)
    pts = sorted(((r.uniform(y0, y1), r.uniform(x0, x1)) for _ in range(n)))
    out = ""
    for i, (y, x) in enumerate(pts):
        t = (y - y0) / max(1, y1 - y0)
        s = s0 + (s1 - s0) * t
        ar = [(r.uniform(30, 60), r.uniform(-10, 30)), (r.uniform(50, 80), r.uniform(-60, -20))] if arms and r.random() < .3 else None
        out += cossack(x, y, s, r.choice((1, -1)), coat=r.choice(COATS), baggy=r.choice(BAGS), hair=r.choice(["#2a1a12", "#3a2618", "#c8c2b4", "#6a4a2a"]),
                       style=r.choice(["cossack", "cossack", "kolpak"]), arm=ar)
    return out


def c_ground(y0, col="#a8905a"):
    return vgrad(0, y0, W, H - y0, col, "#6a5836") + tufts(7, y0 + 20, H - 10, 40, "#7a6a3a")


@pic("19_kuren_morning", "Morning in the Sech: Ostap and Andriy, new in the camp, stand before a long turf-roofed kuren among Zaporozhians waking, washing and drinking",
     [[0.55, 0.62], [0.25, 0.55], [0.8, 0.65]])
def p19():
    b = sky("dawn", 3, 470) + steppe(470, "gold", 5) + sech_row(540, .9, 3, 180, 600) + c_ground(600)
    b += fire(1250, 640, .8) + smoke(1250, 520, 260, 3, "#6a6058", .5, 40)
    b += cossack(260, 790, 1.4, 1, coat="#8a5a2a", baggy="#2c4a8a", arm=[(30, 40), (46, 30)])
    b += cossack(430, 810, 1.35, -1, coat="#2a6a4a", baggy="#a8322e", sit=True, seat="#4a3018")
    b += ostap(760, 840, 1.55, -1) + andriy(930, 860, 1.5, -1)
    b += cossack(1100, 800, 1.35, -1, coat="#a8322e", baggy="#2c4a8a") + cossack(1420, 820, 1.4, -1, coat="#6a3a6a", baggy="#a8322e", sit=True, seat="#4a3018")
    return b


@pic("20_sech_church_revel", "Outside the wooden Sech church the host prays on the grass, while in the square beside it Cossacks dance the hopak and drink and sing",
     [[0.25, 0.5], [0.65, 0.65], [0.5, 0.8]])
def p20():
    b = sky("day", 5, 450) + steppe(440, "gold", 8) + c_ground(560)
    b += church(330, 600, 1.0, "#d8cfb0", "#c8a04a") + palisade(0, 700, 610, 60)
    b += c_crowd(120, 560, 650, 760, 9, 4, 1.0, 1.15, False)
    b += c_crowd(820, 1500, 640, 840, 11, 9, 1.05, 1.5)
    for x, y in ((1000, 800), (1180, 820)):
        b += cossack(x, y, 1.6, 1, coat="#a8322e", baggy="#2c4a8a", arm=[(40, -20), (70, -70)], arm2=[(-30, 30), (-70, 40)])
    b += g(rect(-40, -80, 80, 80, "#6a4a2a", 6) + ell(0, -80, 40, 10, "#3a2418"), 760, 860, 1.2)
    return b


@pic("21_taras_koshevoi", "Taras Bulba, impatient, argues with the stubborn old Koshevoi who sits smoking his little pipe in front of his kuren",
     [[0.7, 0.55], [0.3, 0.55], [0.5, 0.7]])
def p21():
    b = sky("day", 6, 480) + steppe(470, "gold", 2) + kuren(420, 600, 1.2) + c_ground(610)
    b += cossack(1020, 860, 1.8, 1, coat="#2a4a3a", baggy="#a8322e", sit=True, seat="#4a3018", hair="#c8c2b4", moust="#c8c2b4", style="kolpak", arm=[(20, 50), (50, 20)])
    b += smoke(1120, 560, 120, 4, "#c8c2b8", .5, 22)
    b += taras(560, 860, 1.9, 1, arm=[(40, 40), (80, 0)])
    b += cossack(1400, 800, 1.2, -1) + cossack(200, 790, 1.1, 1, coat="#6a3a6a")
    return b


@pic("22_kettledrums_rada", "At Taras's secret work the kettledrums boom and the drunken Cossacks pour into the square with their elders, the old Koshevoi standing before them",
     [[0.5, 0.55], [0.2, 0.7], [0.8, 0.7]])
def p22():
    b = sky("dusk", 3, 470) + steppe(470, "dusk", 4) + sech_row(520, .8, 3, 200, 560) + c_ground(600, "#7a6a46")
    b += c_crowd(100, 1500, 640, 880, 24, 12, 1.0, 1.6)
    b += g(ell(0, 0, 70, 20, "#1a1210") + rect(-62, -90, 124, 90, "#7a4a2a", 6) + ell(0, -90, 62, 18, "#e6d8b0") + rect(-46, -150, 8, 60, "#3a2418"), 800, 770, 1.5)
    b += cossack(800, 740, 1.6, 1, coat="#3a2a1a", baggy="#2c4a8a", hair="#c8c2b4", moust="#c8c2b4", arm=[(30, 30), (60, 0)]) if False else ""
    b += cossack(1000, 760, 1.7, -1, coat="#2a4a3a", baggy="#a8322e", hair="#c8c2b4", moust="#c8c2b4", style="kolpak", arm=[(40, 20), (50, -30)])
    b += banner(1480, 700, 1.1)
    return b


@pic("23_election_crowd", "Cossacks shout names for Koshevoi, men shoving and arguing with raised fists on the open square while Taras whispers to those nearby",
     [[0.5, 0.6], [0.25, 0.65], [0.78, 0.6]])
def p23():
    b = sky("day", 8, 450) + steppe(450, "gold", 6) + c_ground(560)
    b += c_crowd(60, 1540, 600, 880, 34, 21, .95, 1.7)
    for x in (380, 820, 1230):
        b += cossack(x, 700, 1.5, 1, coat="#a8322e", baggy="#2c4a8a", arm=[(40, -10), (60, -90)], arm2=[(-20, 30), (-40, 70)])
    b += taras(1020, 880, 1.8, -1, arm=[(30, 40), (60, 10)])
    return b


@pic("25_new_koshevoi", "Kirdyaga, a grey old Cossack, accepts the mace as new Koshevoi and bows to the four sides while the host cheers and caps fly up",
     [[0.5, 0.45], [0.25, 0.7], [0.8, 0.7]])
def p25():
    b = sky("day", 9, 450) + steppe(450, "gold", 3) + c_ground(560)
    b += c_crowd(60, 1540, 640, 880, 26, 33, 1.0, 1.55, True)
    b += rect(560, 620, 480, 40, "#5a3e24", 4) + rect(580, 660, 440, 50, "#4a3018")
    b += cossack(800, 640, 1.4, -1, coat="#a02a2a", baggy="#2c4a8a", hair="#cfcac0", moust="#cfcac0", style="cossack", arm=[(30, 40), (60, 10)], arm2=[(30, 20), (70, -40)])
    b += g(rect(-4, -140, 8, 140, "#4a3018") + circ(0, -150, 22, "#d8b04a") + rect(-10, -130, 20, 12, "#b8923a"), 860, 600, 1.0)
    r = R(5)
    b += "".join(ell(r.uniform(100, 1500), r.uniform(120, 420), 26, 12, "#2a2220", op(.9)) for _ in range(12))
    return b


@pic("26_taras_kirdyaga_plan", "Next morning in a kuren doorway Taras Bulba and the new Koshevoi Kirdyaga lean together over the question of how to break the peace without breaking the oath",
     [[0.4, 0.55], [0.7, 0.55], [0.5, 0.75]])
def p26():
    b = sky("dawn", 4, 480) + steppe(480, "gold", 7) + kuren(1100, 620, 1.5) + c_ground(620)
    b += cossack(500, 880, 1.9, 1, coat="#a02a2a", baggy="#2c4a8a", hair="#cfcac0", moust="#cfcac0", arm=[(30, 30), (70, 0)])
    b += taras(760, 890, 2.0, -1, arm=[(40, 40), (60, 20)])
    b += fire(1400, 760, .8) + g(rect(-4, -70, 8, 70, "#4a3018"), 200, 780, 1.4) + cossack(1330, 780, 1.1, -1, coat="#2a6a4a")
    return b


@pic("27_rada_orator", "A Cossack orator stands on the barrel before the whole assembled host and speaks of wasted strength, the elders listening at the front and Taras nodding",
     [[0.5, 0.5], [0.25, 0.7], [0.8, 0.7]])
def p27():
    b = sky("day", 2, 450) + steppe(450, "gold", 9) + c_ground(560)
    b += c_crowd(40, 1560, 620, 890, 30, 41, 1.0, 1.65)
    b += g(rect(-70, -110, 140, 110, "#6a4a2a", 6) + ell(0, -110, 70, 16, "#3a2418"), 800, 700, 1.4)
    b += cossack(800, 590, 1.35, -1, coat="#6a3a6a", baggy="#a8322e", hair="#2a1a12", arm=[(30, 20), (60, -70)], arm2=[(10, 40), (40, 10)])
    b += taras(300, 870, 1.8, 1) + banner(1450, 690, 1.1, "#2c4a8a")
    return b


@pic("28_ferry_refugees", "A big flat ferry crosses the Dnieper to the Sech landing, crowded with ragged Ukrainians and wounded Cossacks, their wagons and bundles piled up",
     [[0.5, 0.65], [0.25, 0.6], [0.75, 0.6]])
def p28():
    b = sky("day", 5, 380) + river(380, H, ("#4a7a9a", "#26485f"), 3, "#6a7a4a") + reeds(0, 500, 400, 4, 30) + reeds(1100, 1600, 400, 5, 30)
    b += path("M300 640 L1300 640 L1240 700 L360 700 Z", "#6a4a2a") + rect(300, 620, 1000, 24, "#8a6a40")
    b += wagon(560, 640, 1.0, 1) + c_crowd(360, 1240, 520, 640, 11, 52, 1.0, 1.2, True)
    for x, col in ((700, "#8a8478"), (900, "#7a6a60"), (1100, "#6a6a70")):
        b += mother(x, 650, 1.05, 1, dress=col)
    b += cossack(1230, 650, 1.1, -1, coat="#8a8478", baggy="#6a2a2a", arm=[(10, 60), (30, 90)])
    b += rect(0, 700, W, 200, "#26485f", 0, op(.35)) + "".join(path(f"M{x} {y} q40 -10 80 0", "none", "#e8f2f8", 3, op(.5)) for x, y in ((100, 760), (500, 820), (900, 780), (1300, 840)))
    return b


@pic("29_crowd_roars", "Cossacks crowd round a story of Polish wrongs against the Orthodox faith, their faces turned up, fists clenched and caps thrown down in anger",
     [[0.5, 0.55], [0.25, 0.65], [0.78, 0.65]])
def p29():
    b = sky("smoke", 5, 450) + steppe(450, "dusk", 4) + c_ground(560, "#6a5a3a")
    b += c_crowd(40, 1560, 600, 890, 32, 61, 1.0, 1.7)
    for x in (300, 700, 1100, 1450):
        b += cossack(x, 760, 1.6, 1 if x < 800 else -1, coat="#a8322e", baggy="#2c4a8a", arm=[(40, -30), (50, -90)])
    b += c_crowd(500, 1100, 780, 880, 3, 8, 1.5, 1.8, False) + glow(800, 560, 500, "#ff9a3a", .12)
    return b


@pic("30_jews_seized", "At the river bank an angry crowd of Cossacks rushes at the gathered Jews in black kaftans, gripping their shoulders in a cloud of dust, with Taras and Yankel in the middle",
     [[0.5, 0.65], [0.3, 0.65], [0.75, 0.65]])
def p30():
    b = sky("day", 4, 420) + river(420, H, ("#4a7a9a", "#26485f"), 2, "#6a7a4a") + rect(0, 620, W, 280, "#a8905a") + reeds(0, 400, 640, 3, 26)
    b += dust_cloud(800, 760, 1000, 3, "#d8c8a0", .7, 16)
    b += c_crowd(60, 700, 700, 880, 8, 71, 1.2, 1.6, True)
    b += c_crowd(900, 1540, 700, 880, 8, 72, 1.2, 1.6, True)
    b += yankel(640, 840, 1.7, 1) + yankel(780, 850, 1.55, -1, coat="#2a2024") + yankel(960, 840, 1.5, 1, coat="#14121a")
    b += cossack(520, 850, 1.7, -1, coat="#a8322e", baggy="#2c4a8a", arm=[(40, 20), (80, 10)]) + cossack(1090, 850, 1.7, 1, coat="#2a6a4a", baggy="#a8322e", arm=[(40, 20), (80, 10)])
    b += taras(1280, 880, 1.8, -1, arm=[(40, 40), (90, 20)])
    b += dust_cloud(800, 880, 1400, 9, "#d8c8a0", .5, 10)
    return b


@pic("31_koshevoi_speech_wagons", "The Koshevoi speaks to the host in the square, telling them to mend the wagons, grease the wheels, fill the powder and stores, while wagons stand ready behind",
     [[0.5, 0.5], [0.2, 0.65], [0.8, 0.65]])
def p31():
    b = sky("day", 3, 450) + steppe(450, "gold", 5) + c_ground(560)
    b += wagon(220, 700, 1.1, 1) + wagon(1380, 690, 1.0, -1) + c_crowd(60, 1540, 650, 890, 22, 81, 1.0, 1.6)
    b += rect(660, 640, 280, 80, "#5a3e24", 4)
    b += cossack(800, 650, 1.4, -1, coat="#a02a2a", baggy="#2c4a8a", hair="#cfcac0", moust="#cfcac0", arm=[(30, 40), (60, 0)], arm2=[(10, 30), (60, -60)])
    b += g(rect(-4, -140, 8, 140, "#4a3018") + circ(0, -150, 20, "#d8b04a"), 860, 640, 1.0) + banner(1230, 700, 1.1)
    return b


@pic("32_sech_empties", "The Sech empties at dusk: wagons and riders file out of the camp toward the open steppe while a few old men and women watch from the huts",
     [[0.6, 0.62], [0.25, 0.6], [0.85, 0.55]])
def p32():
    b = sky("dusk", 6, 480) + steppe(480, "dusk", 7) + sech_row(540, .7, 3, 160, 560)
    b += hill(620, "#44563a", 4, 14) + vgrad(0, 640, W, 260, "#3a4a30", "#1e2a1c")
    for i, x in enumerate((1450, 1180, 920, 700)):
        b += wagon(x, 700 + i * 22, .75 + .08 * i, -1)
    b += silhouette_riders(1500, 650, .6, 3, "#1c1620", -1, 5) + silhouette_riders(1000, 800, .85, 3, "#14101a", -1, 7)
    b += banner(560, 780, 1.2) + cossack(260, 850, 1.5, -1, coat="#8a8478", hair="#cfcac0", moust="#cfcac0") + mother(110, 860, 1.3, -1)
    b += dust_cloud(900, 800, 1300, 2, "#c8a878", .4, 12)
    return b

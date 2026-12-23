"""Pictures of parts VI-VII (Andriy in Dubno; the sortie). Restraint in battle scenes: dust, smoke, banners, silhouettes only."""
from tbart import *

PICS, INFO = {}, {}
pic = registry(PICS, INFO)
COATS = ["#2c4a8a", "#a8322e", "#2a6a4a", "#8a5a2a", "#4a5a7a", "#6a2a3a", "#3a6a7a"]
BAGS = ["#a8322e", "#2c4a8a", "#27407a", "#a8322e", "#2c4a8a", "#8a2a2a", "#a8322e"]


def d_crowd(xs, y, s=1.2, seed=1, flip=-1, jitter=14):
    r = R(seed)
    out = ""
    for i, x in enumerate(xs):
        k = (i + seed) % len(COATS)
        out += cossack(x, y + r.uniform(-jitter, jitter), s * r.uniform(.92, 1.06), flip if i % 3 else -flip, coat=COATS[k], baggy=BAGS[k], hair=r.choice(["#2a1a12", "#3a2618", "#8a8478", "#c8c2b4"]), moust=r.choice(["#2a1a12", "#8a8478", "#3a2618"]))
    return out


def cypress(x, base, h, col="#2f4a34"):
    return path(f"M{x} {base} C{x-h*.16:.0f} {base-h*.4:.0f} {x-h*.1:.0f} {base-h*.8:.0f} {x} {base-h} C{x+h*.1:.0f} {base-h*.8:.0f} {x+h*.16:.0f} {base-h*.4:.0f} {x} {base} Z", col)


def d_dark(col="#120c14"):
    return rect(0, 0, W, H, col)


def d_room(col="#4a2a34", stripe="#5a3640"):
    return wall(col, stripe, "#2a1a16", 650)


@pic("41_tunnel_light", "In a narrow earthen passage under the town wall a Tatar woman with a torch leads Andriy, who carries sacks of bread, toward a distant glimmer of light",
     [[0.5, 0.55], [0.35, 0.75], [0.62, 0.7]], "flicker")
def p41():
    b = tunnel(2)
    b += tatarka(900, 690, .85, 1) + torch(870, 560, .8)
    b += andriy(540, 800, 1.35, 1, arm=[(10, 70), (40, 100)])
    b += rect(430, 620, 70, 60, "#a88a5a", 8) + rect(470, 650, 60, 50, "#8a6a40", 8)
    return b


@pic("42_iron_door_church", "At the end of the passage a small iron door opens into a stone chapel lit by a single lamp, where Andriy and the Tatar woman stop",
     [[0.5, 0.5], [0.25, 0.7], [0.75, 0.6]], "flicker")
def p42():
    b = d_dark("#17101a") + rect(0, 0, W, 640, "#2c2430") + vgrad(0, 640, W, 260, "#3a3038", "#120c10")
    b += "".join(rect(x, 0, 14, 640, "#1e1822") for x in range(40, W, 200))
    b += path("M1060 640 L1060 300 Q1180 180 1300 300 L1300 640 Z", "#3a2e3a") + path("M1090 640 L1090 320 Q1180 230 1270 320 L1270 640 Z", "#6a6a74") + rect(1170, 440, 20, 24, "#2a2a30") + circ(1180, 560, 10, "#2a2a30")
    b += g(rect(-60, -90, 120, 90, "#4a3a44") + rect(-40, -150, 80, 70, "#6a4a58") + circ(0, -182, 30, "#e8c8a8") + path("M-34 -150 C-20 -230 20 -230 34 -150 Z", "#3a5a8a"), 330, 640, 1.5)
    b += glow(330, 300, 260, "#ffcf78", .55) + candle(250, 640, 1.2) + candle(420, 640, 1.2)
    b += tatarka(780, 800, 1.5, -1, arm=[(30, 50), (60, 60)]) + andriy(980, 830, 1.5, -1, arm=[(14, 60), (30, 90)])
    return b


@pic("43_church_night", "Inside a vast Catholic church at night Andriy and the Tatar woman slip past candle-lit altars and black-robed monks at the organ",
     [[0.5, 0.35], [0.25, 0.7], [0.78, 0.65]], "flicker")
def p43():
    b = d_dark("#100c18") + vgrad(0, 0, W, 900, "#14101e", "#2a2030")
    for x in (200, 520, 1080, 1400):
        b += rect(x - 30, 0, 60, 760, "#3a3046") + path(f"M{x-30} 0 Q{x+150} 220 {x+330} 0 Z", "#241c2c")
    b += path("M600 760 L600 300 Q800 120 1000 300 L1000 760 Z", "#3a2a3a") + glow(800, 520, 420, "#ffcf78", .5) + rect(700, 460, 200, 300, "#e8b858", 6, op(.8))
    b += rect(560, 700, 480, 50, "#4a3a4a") + g(rect(-4, -120, 8, 120, "#e6c060") + rect(-30, -96, 60, 8, "#e6c060"), 800, 700, 1.4)
    b += "".join(candle(x, 760, 1.0) for x in (640, 720, 880, 960))
    b += rect(0, 760, W, 140, "#241a22")
    for x, s in ((330, 1.5), (1300, 1.4)):
        b += g(path("M-40 0 L-30 -240 C-10 -280 10 -280 30 -240 L40 0 Z", "#0c0a10") + circ(0, -262, 26, "#0c0a10"), x, 830, s)
    b += tatarka(1050, 860, 1.3, -1) + andriy(1200, 880, 1.3, -1)
    return b


@pic("44_starving_town", "A hungry besieged town at dusk: thin grey townspeople sit and stand in a narrow street of timber houses while Andriy and the Tatar woman pass with sacks of bread",
     [[0.55, 0.6], [0.25, 0.75], [0.8, 0.7]])
def p44():
    b = sky("dusk", 5, 520) + rect(0, 520, W, 380, "#4a4238") + vgrad(0, 640, W, 260, "#5a4e40", "#2a2420")
    for x, s, wl in ((120, 1.2, "#8a7a62"), (520, 1.1, "#7a6e5a"), (1000, 1.25, "#8a7a62"), (1450, 1.1, "#7a6e5a")):
        b += house(x, 640, s, wl, "#4a3a30")
    b += cypress(760, 640, 300, "#2f3a30")
    for x, s, fl in ((330, 1.3, 1), (860, 1.25, -1), (1260, 1.3, 1)):
        b += man(x, 830, s, fl, coat="#6a6458", trousers="#4a463e", hair="#8a8478", style="short", sit=True, seat="#3a3028") if x == 860 else woman(x, 830, s, fl, dress="#6a6458", hair="#8a8478", style="scarf", sit=True, seat="#3a3028")
    b += tatarka(620, 870, 1.45, 1) + andriy(480, 880, 1.45, 1, arm=[(30, 60), (60, 90)])
    b += rect(540, 760, 90, 70, "#a88a5a", 8, op(.9))
    return b


@pic("45_ladys_house", "Evening in a street of Dubno: a fine house with a balcony and one lit window, and the Tatar woman leading Andriy to the door",
     [[0.5, 0.45], [0.3, 0.7], [0.72, 0.4]], "flicker")
def p45():
    b = sky("dusk", 7, 560) + rect(0, 560, W, 340, "#3e362e") + vgrad(0, 700, W, 200, "#4a4034", "#241c18")
    b += house(1080, 700, 2.2, "#d8c8a4", "#6a3a30", True) + rect(760, 470, 340, 24, "#4a3220") + "".join(rect(x, 400, 8, 72, "#4a3220") for x in range(764, 1100, 48))
    b += glow(1000, 520, 320, "#ffcf78", .45) + tree(260, 700, 340, seed=9) + tree(1500, 720, 300, seed=11)
    b += tatarka(520, 860, 1.5, 1) + andriy(380, 880, 1.5, 1, arm=[(30, 60), (50, 90)])
    return b


@pic("46_bread_tatar_woman", "In a lamplit chamber the Polish lady, pale and thin, takes a piece of bread from Andriy while the Tatar woman watches",
     [[0.5, 0.55], [0.3, 0.7], [0.72, 0.6]], "flicker")
def p46():
    b = d_room("#5a3a40", "#6a464c") + window(1200, 130, 240, 320, ("#26305a", "#46508a"), False, 5, "#4a2a3a") + rug(800, 800, 560, "#6a2a2c")
    b += table(780, 640, 420, 170, "#e6dcc4") + plate(780, 636, "#c89a5a", 1.3) + candle(640, 636, 1.2) + lamp(1000, 636, .9)
    b += lady(1000, 830, 1.65, -1, arm=[(10, 60), (-30, 70)]) + andriy(520, 850, 1.6, 1, arm=[(30, 40), (80, 30)])
    b += tatarka(300, 800, 1.45, 1)
    return b


@pic("47_andriy_declares", "Andriy kneels before the pale lady in her moonlit chamber and pours out his heart, a hand pressed to his chest",
     [[0.5, 0.45], [0.35, 0.65], [0.7, 0.5]], "flicker")
def p47():
    b = d_room("#3a2a3c", "#483448") + window(160, 110, 300, 400, ("#1a2050", "#3a4a88"), False, 8, "#5a2a3a") + circ(300, 260, 46, "#f2e8cc") + glow(300, 260, 220, "#f2e8cc", .3)
    b += rug(900, 810, 640, "#4a2a3a") + lamp(1350, 640, 1.0)
    b += lady(1020, 830, 1.7, -1, arm=[(10, 60), (-20, 90)], dress="#efe6d8")
    b += andriy(640, 850, 1.55, 1, arm=[(20, 50), (60, 20)], arm2=[(10, 50), (30, 30)])
    return b


@pic("48_lady_grief", "The lady, her long hair loose, sits and weeps over her lot while Andriy stands listening, deeply moved",
     [[0.55, 0.5], [0.3, 0.6], [0.78, 0.7]], "flicker")
def p48():
    b = d_room("#3a2a34", "#46323e") + candle(380, 640, 1.4) + candle(1400, 640, 1.2) + rug(820, 820, 600, "#5a2a34")
    b += lady(900, 850, 1.7, -1, sit=True, seat="#5a3a2a", tilt=14, arm=[(30, 40), (10, 10)], dress="#e8dcd0")
    b += andriy(520, 860, 1.6, 1, arm=[(20, 60), (40, 100)])
    b += glow(900, 450, 380, "#ffcf78", .25)
    return b


@pic("49_andriy_renounces", "Andriy stands tall by the window and declares that his homeland is wherever she is, the Cossack camp glowing far off beyond the town wall",
     [[0.4, 0.45], [0.75, 0.35], [0.5, 0.7]], "flicker")
def p49():
    b = d_room("#4a2e3a", "#5a3a46") + window(1050, 110, 360, 400, ("#2a2a58", "#a8506a"), False, 6, "#5a2a3a")
    b += rect(1064, 420, 332, 60, "#4a3a30") + "".join(rect(1090 + i * 64, 400, 12, 30, "#c8a04a") for i in range(5)) + "".join(banner(1100 + i * 90, 430, .25, "#b02a2a") for i in range(3))
    b += glow(1200, 440, 260, "#ff9a3a", .35) + rug(620, 820, 560, "#6a2a2c")
    b += andriy(760, 870, 1.8, -1, arm=[(20, 40), (70, 0)], arm2=[(10, 50), (40, 10)]) + lady(420, 850, 1.6, 1, dress="#efe6d8")
    return b


@pic("50_cossack_rada_morning", "At dawn the Zaporozhian camp is in uproar: crowds of Cossacks gather before the kurens to learn what happened in the night",
     [[0.5, 0.6], [0.25, 0.65], [0.78, 0.6]])
def p50():
    b = sky("dawn", 3, 520) + steppe(500, "gold", 4) + sech_row(560, .75, 3, 200, 600) + rect(0, 620, W, 280, "#a8905a", 0, op(.5))
    b += wagon(1450, 640, .6) + d_crowd(range(180, 1500, 120), 790, 1.15, 3, 1, 22) + banner(800, 700, 1.2)
    b += taras(1200, 880, 1.6, -1) + ostap(1380, 890, 1.5, -1)
    return b


@pic("51_koshevoi_orders", "The Koshevoi stands on a wagon with his mace before the assembled Zaporozhians, who bow to him to the waist as he gives his orders for the sortie",
     [[0.5, 0.35], [0.25, 0.75], [0.78, 0.75]])
def p51():
    b = sky("day", 9, 480) + steppe(450, "gold", 6) + palisade(0, 500, 520, 90) + kuren(1350, 560, .8)
    b += wagon(800, 600, 1.1, 1) + cossack(800, 480, 1.4, -1, coat="#8a2a2a", baggy="#2c4a8a", hair="#8a8478", moust="#8a8478", sash="#e6c060", arm=[(30, 30), (60, -10)])
    b += rect(880, 270, 8, 100, "#e6c060") + circ(884, 262, 14, "#e6c060")
    b += d_crowd(range(120, 1500, 100), 800, 1.35, 5, 1, 30)
    return b


@pic("52_taras_yankel_camp", "By a night fire in the camp wagons old Taras, grim and anxious, sits listening to the frightened Yankel",
     [[0.5, 0.65], [0.3, 0.7], [0.75, 0.6]], "flicker")
def p52():
    b = sky("night", 2, 560) + steppe(500, "night", 8) + "".join(wagon(x, 600, .8, 1) for x in (200, 1380)) + smoke(780, 620, 300, 4, "#2a2630", .4, 50)
    b += fire(780, 780, 1.5, True) + taras(1060, 860, 1.7, -1, sit=True, seat="#3a2a1c") + yankel(500, 870, 1.6, 1, arm=[(30, 40), (70, 20)])
    return b


@pic("53_yankel_tells", "In daylight Yankel, hands raised, tells Taras what he saw in the town, the white walls of Dubno and the camp wagons behind them",
     [[0.5, 0.55], [0.3, 0.7], [0.72, 0.6]])
def p53():
    b = sky("day", 3, 480) + steppe(450, "gold", 5) + rampart(430, 0, W, (300, 1000), False, "#b8aa90") + wagon(240, 780, .75) + wagon(1420, 760, .7, -1)
    b += yankel(620, 880, 1.9, 1, arm=[(30, 20), (70, -20)], arm2=[(10, 40), (40, 10)]) + taras(1060, 880, 1.8, -1)
    return b


@pic("54_ambush_wood", "At dawn Taras leads his regiment into a wood beside the road to the town and waits in ambush among the trunks",
     [[0.55, 0.65], [0.25, 0.6], [0.82, 0.55]])
def p54():
    b = sky("dawn", 5, 520) + steppe(520, "dusk", 3) + rampart(400, 900, 1600, (1250,), False, "#7a7a78")
    for i, x in enumerate((40, 220, 420, 1100, 1300, 1520)):
        b += tree(x, 760 + (i % 3) * 30, 520 - (i % 2) * 80, seed=20 + i, leaf=("#26442a", "#2f5230", "#1e3a24"), trunk="#1e140e")
    b += rider(780, 800, 1.2, 1, "taras", "#2a1a12") + silhouette_riders(560, 860, 1.0, 4, "#16101a", -1, 3) + silhouette_riders(930, 840, .9, 3, "#16101a", 1, 4)
    return b


@pic("55_town_rampart_crowd", "Crowds of Poles in bright coats and caps pour onto the rampart of Dubno to watch the Cossack ranks standing quietly below the walls",
     [[0.5, 0.35], [0.25, 0.4], [0.75, 0.8]])
def p55():
    b = sky("day", 4, 480) + rect(0, 480, W, 420, "#a8985a") + steppe(640, "gold", 8)
    b += rampart(380, 0, W, (220, 800, 1380), False, "#c8b898")
    cols = ["#a8322e", "#2c4a8a", "#2a6a4a", "#d8b04a", "#6a2a6a", "#e8e0d0"]
    for i, x in enumerate(range(80, 1560, 85)):
        b += pole(x, 400 + (i % 2) * 22, .75, 1 if i % 2 else -1, coat=cols[i % 6])
    b += silhouette_riders(200, 860, .75, 5, "#1e1822", 1, 5) + silhouette_riders(800, 860, .75, 5, "#1e1822", 1, 7)
    b += banner(560, 800, .9) + banner(1300, 800, .9, "#2c4a8a")
    return b


@pic("56_prisoners_rampart", "On the rampart Poles lead out captured Zaporozhians tied with ropes, the Cossack ranks watching in silence from below",
     [[0.5, 0.35], [0.8, 0.45], [0.3, 0.8]])
def p56():
    b = sky("day", 6, 480) + rect(0, 470, W, 430, "#a8985a") + steppe(640, "gold", 2) + rampart(400, 0, W, (180, 1420), False, "#c8b898")
    for i, x in enumerate(range(520, 1100, 95)):
        b += cossack(x, 410, .8, 1, coat=COATS[i % 7], baggy=BAGS[i % 7], arm=[(10, 60), (-20, 90)], arm2=[(-4, 70), (-20, 100)]) + line(x - 8, 330, x + 100, 338, "#8a7a5a", 4)
    for i, x in enumerate((380, 1180, 700)):
        b += hussar(x, 420, .75, -1)
    b += silhouette_riders(200, 860, .85, 6, "#1e1822", 1, 3) + silhouette_riders(1000, 880, .85, 4, "#1e1822", -1, 5) + banner(780, 800, 1.1)
    return b


@pic("57_grapeshot_smoke", "Cannon thunder from the rampart: clouds of smoke roll over the field and the Cossack riders scatter across the dust",
     [[0.5, 0.35], [0.2, 0.7], [0.82, 0.65]])
def p57():
    b = sky("smoke", 8, 520) + steppe(520, "gold", 9) + rampart(400, 0, W, (240, 1100), False, "#a89878")
    b += "".join(smoke(x, 410, 260, i, "#e8e0d4", .8, 70) for i, x in enumerate((300, 560, 820, 1180)))
    b += dust_cloud(800, 700, 1500, 3, "#b89a6a", .7, 20)
    b += silhouette_riders(150, 820, .9, 4, "#1c1620", 1, 1) + silhouette_riders(900, 860, 1.0, 4, "#1c1620", -1, 2) + banner(700, 780, 1.1)
    return b


@pic("58_sortie_melee", "The Cossacks strike from all sides at the Polish horsemen in a whirl of dust, smoke and banners seen from afar, Kukubenko's kuren in the thick of it",
     [[0.5, 0.65], [0.25, 0.6], [0.78, 0.6]])
def p58():
    b = battle_far(11, "smoke", 480, 5, 7, 1) + dust_cloud(800, 700, 1400, 12, "#c8a878", .8, 24)
    b += silhouette_riders(500, 860, 1.1, 3, "#120e16", 1, 9) + silhouette_riders(1100, 880, 1.15, 3, "#120e16", -1, 10)
    return b


@pic("59_borodaty_spoil", "Borodaty, a dark silhouette, bends from his saddle toward a gleaming suit of armour lying on the field while a lone Polish rider gallops in",
     [[0.4, 0.7], [0.8, 0.6], [0.25, 0.4]])
def p59():
    b = sky("smoke", 6, 500) + steppe(500, "gold", 7) + smoke(1250, 560, 360, 3, "#3a3036", .6, 60) + smoke(200, 540, 300, 4, "#4a3e40", .5, 50)
    b += glow(640, 780, 200, "#ffffff", .5) + ell(640, 800, 90, 22, "#e8eef4") + path("M580 800 Q640 730 700 800 Z", "#c8d0d8") + circ(640, 770, 8, "#f8fbff")
    b += g(horse(0, 0, 1, 1, "#14101a") + man(6, -118, .82, 1, coat="#14101a", trousers="#14101a", hair="#14101a", style="cossack", sit=True, shirt="#14101a", tilt=30), 500, 800, 1.3, 1)
    b += silhouette_riders(1350, 700, .6, 1, "#14101a", -1, 2) + dust_cloud(1250, 740, 300, 5, "#b89a6a", .5, 8)
    return b


@pic("60_ostap_thanks", "Ostap, cap in hand, bows to the ranks of Cossack comrades after being chosen kuren ataman, old Taras beaming at one side",
     [[0.5, 0.55], [0.25, 0.65], [0.8, 0.55]])
def p60():
    b = sky("day", 12, 480) + steppe(450, "gold", 12) + banner(800, 620, 1.3) + banner(560, 640, 1.1, "#2c4a8a") + banner(1050, 640, 1.1)
    b += d_crowd(list(range(120, 560, 110)) + list(range(1080, 1520, 110)), 800, 1.4, 6, 1, 26)
    b += ostap(800, 880, 2.0, 1, arm=[(30, 70), (40, 90)], style="cossack") + taras(1220, 880, 1.7, -1)
    b += cossack(560, 870, 1.8, 1, coat="#8a2a2a", baggy="#2c4a8a", sash="#e6c060", hair="#8a8478", moust="#8a8478")
    return b


@pic("61_supper_circles", "At dusk the kurens sit in circles on the grass round their fires at supper and recount the day's deeds, a bandura player among them",
     [[0.5, 0.65], [0.2, 0.7], [0.8, 0.7]], "flicker")
def p61():
    b = sky("dusk", 4, 520) + steppe(500, "dusk", 5) + "".join(wagon(x, 600, .7, 1) for x in (140, 1000)) + kuren(1400, 600, .6)
    for fx, y, sc in ((480, 800, 1.2), (1120, 770, 1.0)):
        for k, dx in enumerate((-190, -100, 120, 210)):
            cc = (k + fx // 100) % 7
            b += cossack(fx + dx, y + 60 - abs(dx) // 10, 1.2 * sc, 1 if dx < 0 else -1, coat=COATS[cc], baggy=BAGS[cc], sit=True, seat="#3a2a1c")
        b += fire(fx, y + 50, sc * 1.1)
    b += taras(800, 880, 1.5, -1, sit=True, seat="#3a2a1c") + smoke(480, 700, 260, 3, "#2a2630", .4, 40)
    b += g(ell(0, -30, 26, 34, "#8a5a2a") + rect(-4, -120, 8, 90, "#6a4a22") + "".join(line(-18 + i * 9, -30, 0, -120, "#e8dcb0", 1) for i in range(5)), 650, 870, 1.0)
    return b

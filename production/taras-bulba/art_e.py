"""Pictures of parts VIII-IX (62-80): the council, the parting, the battle before the town, Andriy's end. Battles only as dust, smoke, banners and silhouettes."""
from tbart import *

PICS, INFO = {}, {}
pic = registry(PICS, INFO)
COATS = ["#2c4a8a", "#a8322e", "#2a6a4a", "#8a5a2a", "#6a3a6a", "#3a6a7a"]
BAGGY = ["#a8322e", "#2c4a8a", "#a8322e", "#27407a", "#2a5a3a", "#8a3a2a"]


def e_crowd(xs, y, s=1.3, flip=1, seed=1, hats=True):
    r = R(seed)
    b = ""
    for i, x in enumerate(xs):
        k = i % 6
        b += cossack(x, y + r.uniform(-14, 14), s * r.uniform(.92, 1.06), flip, coat=COATS[k], baggy=BAGGY[k], style="kolpak" if hats and i % 3 == 0 else "cossack",
                     hair=["#2a1a12", "#6a5a4a", "#d0ccc4"][i % 3], moust=["#2a1a12", "#6a5a4a", "#d0ccc4"][i % 3])
    return b


def e_cannon(x, y, s=1.0, flip=1):
    b = rect(-70, -70, 140, 30, "#3a2a1c", 8) + path("M-60 -76 L90 -96 L90 -64 L-60 -56 Z", "#2a2a30") + ell(92, -80, 12, 17, "#14141a")
    b += circ(-30, -34, 38, "none", 'stroke="#2a1a10" stroke-width="10"') + circ(-30, -34, 7, "#2a1a10")
    return g(b, x, y, s, flip)


def e_ranks(x0, x1, y, rows=3, s=.5, col="#241c28", seed=1, flip=1):
    r = R(seed)
    return "".join(man(xx + r.uniform(-8, 8), y + k * 26, s, flip, coat=col, trousers=col, hair=col, style="short", shirt=col) for k in range(rows) for xx in range(int(x0 + k * 14), int(x1), int(70 * s * 1.6)))


@pic("62_rada_pursuit", "The Zaporozhian council in a ring on the Sech square: the Koshevoi with his mace speaks before the kettledrums while the kurens listen",
     [[0.5, 0.6], [0.3, 0.7], [0.75, 0.68]])
def p62():
    b = sky("day", 8, 440) + steppe(430, "gold", 6) + sech_row(500, .7, 3, 160, 600)
    b += rect(0, 640, W, 260, "#a8905a", 0, op(.5))
    b += e_crowd([180, 330, 470, 1130, 1280, 1430], 800, 1.35, 1, 3)
    b += e_crowd([260, 400, 1200, 1360], 740, 1.2, -1, 4)
    b += cossack(800, 840, 1.6, 1, coat="#6a2a2a", baggy="#2c4a8a", hair="#cfcac0", moust="#cfcac0", beard=("#cfcac0", 70), style="cossack", arm=[(30, 40), (60, -50)])
    b += g(rect(-4, -90, 8, 90, "#4a3018") + circ(0, -100, 18, "#e6c060"), 870, 760, 1.5)
    b += g(ell(0, 0, 60, 40, "#6a4a2a") + ell(0, -34, 54, 12, "#d8c8a0"), 560, 860, 1.0) + g(ell(0, 0, 60, 40, "#6a4a2a") + ell(0, -34, 54, 12, "#d8c8a0"), 1040, 860, 1.0)
    return b


@pic("63_taras_speaks", "Taras Bulba stands before the Cossacks with his arm raised, speaking to the council as they listen with bowed heads",
     [[0.55, 0.45], [0.25, 0.7], [0.8, 0.7]])
def p63():
    b = sky("day", 3, 460) + steppe(450, "gold", 9) + rect(0, 640, W, 260, "#a8905a", 0, op(.45))
    b += e_crowd([100, 250, 400, 540, 690], 840, 1.45, 1, 5) + e_crowd([1020, 1160, 1300, 1450], 850, 1.45, -1, 6)
    b += g(rect(-120, -60, 240, 60, "#6a4a2a", 6) + rect(-100, -80, 200, 24, "#8a6a40", 6), 860, 880, 1.2)
    b += taras(860, 810, 1.9, 1, arm=[(40, 20), (90, -60)], arm2=[(10, 60), (20, 110)])
    return b


@pic("64_army_divides", "The host divides: one half crosses to the right with banners to ride in pursuit, the other half stays on the left, a clear gap between them",
     [[0.25, 0.6], [0.75, 0.6], [0.5, 0.72]])
def p64():
    b = sky("day", 11, 430) + steppe(420, "summer", 12) + rect(560, 520, 480, 380, "#b8a070", 0, op(.5))
    b += e_crowd([60, 200, 340, 470], 760, 1.3, -1, 2) + e_crowd([120, 270, 410], 860, 1.45, -1, 3)
    b += e_crowd([1130, 1260, 1390, 1520], 760, 1.3, 1, 4) + e_crowd([1180, 1320, 1470], 860, 1.45, 1, 5)
    b += banner(300, 760, 1.4, "#b02a2a") + banner(1300, 760, 1.4, "#2c4a8a")
    b += cossack(800, 800, 1.5, -1, coat="#6a2a2a", baggy="#2c4a8a", beard=("#cfcac0", 70), hair="#cfcac0", moust="#cfcac0", arm=[(30, 40), (60, -20)])
    return b


@pic("65_parting_kisses", "The Cossacks who stay and those who ride away embrace and kiss each other in farewell beside the wagons in the evening light",
     [[0.4, 0.62], [0.65, 0.62], [0.5, 0.45]])
def p65():
    b = sky("dusk", 14, 470) + steppe(460, "dusk", 15) + wagon(1380, 700, 1.2, -1) + wagon(260, 690, 1.1, 1)
    for i, x in enumerate((560, 820, 1060)):
        b += cossack(x, 830, 1.65, 1, coat=COATS[i], baggy=BAGGY[i], arm=[(24, 30), (60, 20)], style="kolpak" if i == 1 else "cossack")
        b += cossack(x + 90, 836, 1.6, -1, coat=COATS[i + 2], baggy=BAGGY[i + 1], arm=[(24, 30), (60, 20)])
    b += rider(1420, 880, .9, -1, None, "#4a2c1c")
    return b


@pic("66_ladles_wagon", "Taras has his servants unpack a wagon: great barrels of old mead and wine stand in the grass while Cossacks gather round with ladles",
     [[0.5, 0.65], [0.3, 0.6], [0.75, 0.6]])
def p66():
    b = sky("day", 16, 460) + steppe(450, "gold", 17) + wagon(800, 640, 1.8, 1, cover=False)
    for i, x in enumerate((420, 560, 1130)):
        b += g(rect(-50, -90, 100, 90, "#7a4a24", 12) + rect(-50, -66, 100, 8, "#2a1a10") + rect(-50, -30, 100, 8, "#2a1a10") + ell(0, -90, 50, 12, "#9a6a34"), x, 800 + (i % 2) * 30, 1.3)
    b += taras(920, 850, 1.7, -1, arm=[(30, 40), (70, 0)]) + cossack(620, 860, 1.5, 1, coat="#8a5a2a", baggy="#27407a") + ostap(1260, 870, 1.5, -1) + andriy(1420, 880, 1.45, -1)
    b += e_crowd([100, 220], 880, 1.4, 1, 7)
    return b


@pic("67_ladles_toast", "Cossacks in a ring raise their ladles of old drink in a toast at evening, Taras in the middle, a camp fire and wagons behind",
     [[0.5, 0.5], [0.25, 0.62], [0.78, 0.62]], "flicker")
def p67():
    b = sky("dusk", 18, 470) + steppe(460, "dusk", 19) + wagon(200, 620, 1.1, 1) + wagon(1420, 630, 1.1, -1)
    b += fire(800, 780, 1.4, True)
    for i, x in enumerate((330, 500, 1100, 1270)):
        b += cossack(x, 850 + (i % 2) * 20, 1.55, 1 if x < 800 else -1, coat=COATS[i], baggy=BAGGY[i], arm=[(24, 20), (60, -70)], arm2=[(0, 50), (20, 90)])
    b += taras(680, 800, 1.7, 1, arm=[(24, 20), (70, -90)]) + g(path("M0 0 L36 -4 L30 22 L6 22 Z", "#c8a04a") + line(0, 0, -14, -30, "#5a3a22", 6), 740, 530, 1.2)
    return b


@pic("68_town_army_out", "The Polish town's walls stand quiet beyond the Cossack wagon camp while a dust cloud on the horizon marks the half of the host that has ridden away",
     [[0.5, 0.45], [0.2, 0.7], [0.8, 0.7]])
def p68():
    b = sky("day", 20, 420) + steppe(430, "gold", 21) + rampart(400, 300, 1300, (520, 1050), False, "#b0a088")
    b += dust_cloud(120, 460, 300, 3, "#b89a6a", .6, 8) + smoke(800, 330, 200, 4, "#8a8078", .45, 40)
    b += wagon(250, 800, 1.4, 1) + wagon(560, 760, 1.2, 1) + wagon(1250, 770, 1.3, -1) + e_crowd([760, 900], 880, 1.5, 1, 8) + fire(1020, 850, .8)
    return b


@pic("69_taras_comradeship", "Taras Bulba speaks of Cossack comradeship before his kurens, arm raised, among the wagons under a bright sky",
     [[0.5, 0.45], [0.25, 0.7], [0.8, 0.7]])
def p69():
    b = sky("day", 22, 440) + steppe(430, "summer", 23) + wagon(1400, 640, 1.3, -1) + wagon(160, 650, 1.2, 1)
    b += e_crowd([160, 320, 460, 600, 1020, 1160, 1300, 1440], 860, 1.5, 1, 9)
    b += taras(820, 840, 1.9, 1, arm=[(40, 30), (80, -80)])
    b += ostap(1000, 870, 1.55, -1) + andriy(620, 870, 1.5, 1)
    return b


@pic("70_polish_army_marches", "The Polish army marches out of the town gate with kettledrums, banners and cannon, a French engineer pointing the guns at the Cossack camp",
     [[0.3, 0.5], [0.7, 0.62], [0.5, 0.45]])
def p70():
    b = sky("day", 24, 400) + steppe(440, "gold", 25) + rampart(380, 0, W, (240, 1360), False, "#b0a088") + rect(700, 290, 200, 230, "#2a2020") + path("M690 290 Q800 220 910 290 Z", "#2a2020")
    b += e_ranks(250, 1350, 600, 3, .55, "#2c2434", 3) + banner(500, 680, 1.2, "#e8e0d0") + banner(1100, 680, 1.2, "#b02a2a") + banner(800, 700, 1.3, "#2c4a8a")
    b += e_cannon(1220, 850, 1.5, 1) + e_cannon(1420, 870, 1.3, 1)
    b += man(1050, 860, 1.5, 1, coat="#3a4a6a", trousers="#2a2a3a", hair="#4a3a2a", style="short", moust="#4a3a2a", hat=("cap", "#2a3a5a"), arm=[(30, 40), (80, -10)])
    b += smoke(1480, 760, 300, 5, "#7a7068", .5, 40)
    return b


@pic("71_cossacks_charge", "Cossack riders gallop out from behind the wagons, a wave of dust and banners rushing at the enemy ranks across the field",
     [[0.5, 0.65], [0.25, 0.7], [0.8, 0.6]])
def p71():
    b = sky("smoke", 26, 430) + steppe(440, "gold", 27) + dust_cloud(800, 640, 1500, 6, "#c8a878", .7, 24)
    b += silhouette_riders(150, 700, .8, 4, "#241a20", 1, 3) + silhouette_riders(380, 800, 1.05, 4, "#1a1218", 1, 5) + silhouette_riders(180, 880, 1.2, 4, "#14101a", 1, 7)
    b += banner(500, 700, 1.4, "#b02a2a") + banner(900, 760, 1.5, "#2c4a8a") + banner(1250, 720, 1.2, "#b02a2a")
    b += e_ranks(1250, 1550, 560, 2, .4, "#2c2434", 2, -1) + smoke(1380, 540, 260, 8, "#5a4e50", .6, 50)
    return b


@pic("72_mosiy_shilo", "Mosiy Shilo, a strong Cossack with a long moustache, steps forward before the ranks while dust and the melee rage far behind him",
     [[0.5, 0.45], [0.25, 0.7], [0.8, 0.7]])
def p72():
    b = battle_far(31, "smoke", 470, 2, 3)
    b += cossack(780, 880, 2.1, 1, coat="#7a3a2a", baggy="#2c4a8a", hair="#2a1a12", moust="#2a1a12", style="cossack", wide=1.4, arm=[(40, 40), (80, -40)])
    b += cossack(1130, 890, 1.6, -1, coat="#2a6a4a", baggy="#a8322e") + cossack(420, 890, 1.6, 1, coat="#8a5a2a", baggy="#27407a")
    return b


@pic("73_battle_dust", "The fight rages far across the steppe in a cloud of dust and smoke, riders in silhouette and banners above, seen from a mound",
     [[0.5, 0.6], [0.25, 0.65], [0.78, 0.6]])
def p73():
    b = battle_far(41, "smoke", 500, 4, 7)
    b += hill(800, "#3a4a26", 3, 20) + cossack(300, 900, 1.8, 1, coat="#2c4a8a", baggy="#a8322e", style="kolpak", hair="#d0ccc4", moust="#d0ccc4")
    return b


@pic("74_kurens_fall", "As the battle drags on at dusk the line of Cossack banners wavers in heavy smoke, one standard bowed low among the riders",
     [[0.5, 0.55], [0.25, 0.6], [0.8, 0.6]])
def p74():
    b = battle_far(51, "dusk", 500, 2, 5) + g(rect(-4, -240, 8, 240, "#4a3018") + path("M4 -236 L110 -214 L100 -176 L4 -164 Z", "#b02a2a"), 780, 770, 1.6, 1, 'transform-origin="0 0"')
    b += banner(450, 780, 1.5, "#2c4a8a") + banner(1180, 790, 1.5, "#b02a2a") + smoke(800, 700, 300, 9, "#2a2228", .6, 90)
    return b


@pic("75_fallen_flower", "At dusk at the edge of the field Cossacks stand with bowed heads round a still figure covered with a cloak beneath a lowered banner",
     [[0.5, 0.65], [0.3, 0.55], [0.75, 0.55]])
def p75():
    b = sky("dusk", 60, 480) + steppe(480, "dusk", 61)
    b += dust_cloud(1350, 520, 500, 4, "#8a6a5a", .4, 8) + silhouette_riders(1150, 520, .4, 4, "#1a1520", -1, 3)
    b += ell(800, 860, 190, 28, "#2a2a2a", op(.35)) + path("M600 860 C650 700 940 690 1000 860 Z", "#6a4a3a") + path("M630 855 C680 730 920 726 970 855 Z", "#8a6a4a") + path("M700 800 L900 790", "none", "#5a3a2a", 6)
    b += banner(1010, 830, 1.2, "#b02a2a", -1)
    for i, (x, fl, c) in enumerate(((470, 1, 0), (610, 1, 1), (1130, -1, 2), (1270, -1, 3), (330, 1, 4))):
        b += cossack(x, 880 - (i % 2) * 20, 1.7, fl, coat=COATS[c], baggy=BAGGY[c], tilt=14, arm=[(10, 60), (14, 100)])
    b += taras(1420, 890, 1.75, -1, tilt=12)
    return b


@pic("76_cossacks_surge", "The Cossacks surge forward again, raising their banners and sabres high above the dust as if no one had fallen",
     [[0.5, 0.55], [0.25, 0.65], [0.78, 0.65]])
def p76():
    b = battle_far(71, "day", 500, 3, 5)
    b += sabres(520, 820, 1.2) + sabres(1050, 840, 1.3) + rider(800, 880, 1.45, -1, "ostap", "#2a1a12") + rider(1200, 890, 1.35, -1, None, "#5a3a22")
    b += banner(300, 820, 1.7, "#b02a2a")
    return b


@pic("77_hussars_gate", "The town gate opens and a regiment of winged hussars in silver armour rides out in ranks, the pride of the Polish cavalry",
     [[0.5, 0.5], [0.25, 0.6], [0.8, 0.65]])
def p77():
    b = sky("day", 81, 400) + steppe(430, "gold", 82) + rampart(400, 0, W, (180, 1420), False, "#b0a088") + path("M640 460 L640 300 Q800 220 960 300 L960 460 Z", "#1c1418") + glow(800, 400, 200, "#ffe8a0", .3)
    b += rider_pole(560, 700, .95, 1, "#d8d4cc", True) + rider_pole(960, 700, .95, 1, "#8a8a92", True)
    b += rider_pole(300, 820, 1.25, 1, "#e0dcd4", True) + rider_pole(760, 840, 1.3, 1, "#3a2c24", True) + rider_pole(1180, 830, 1.25, 1, "#cfc8bc", True)
    b += dust_cloud(800, 880, 1500, 7, "#c8b890", .5, 10) + banner(1480, 660, 1.2, "#e8e0d0")
    return b


@pic("78_taras_andriy_forest", "In a forest clearing old Taras, a dark silhouette with a long gun at his shoulder, faces his son Andriy who stands with bowed head beside his horse",
     [[0.5, 0.6], [0.3, 0.65], [0.75, 0.6]])
def p78():
    b = vgrad(0, 0, W, 560, "#3a4a3a", "#8a9a6a", "#d8d0a0") + glow(900, 320, 600, "#fff0b0", .4)
    for i, x in enumerate((60, 220, 1380, 1530, 1000, 560)):
        b += tree(x, 560 + (i % 3) * 20, 480 - (i % 3) * 70, trunk="#1e1810", leaf=("#2a3e24", "#34502c", "#1e3018"), seed=i + 3)
    b += vgrad(0, 540, W, 360, "#4a5a30", "#222e18") + tufts(5, 560, 880, 60, "#2a3c1c") + path("M0 880 L1600 880", "none", "#14180c", 4)
    b += horse(980, 800, .95, -1, "#c8c2b4") + andriy(790, 830, 1.5, 1, tilt=8, arm=[(4, 60), (6, 110)])
    b += g(taras(0, 0, 1, 1, coat="#16101a", baggy="#16101a", sash="#16101a", hair="#16101a", moust="#16101a", shirt="#16101a", arm=[(30, 50), (70, 20)]), 440, 840, 1.55)
    b += line(500, 570, 700, 545, "#16101a", 8)
    return b


@pic("79_andriy_lies", "Taras stands alone and silent in the quiet clearing at dusk looking down, a dark low shape in the grass, Ostap riding up at the far edge of the trees",
     [[0.4, 0.5], [0.6, 0.85], [0.85, 0.6]])
def p79():
    b = vgrad(0, 0, W, 560, "#2a3248", "#8a6a6a", "#e0a870") + glow(1300, 400, 500, "#ffb070", .4)
    for i, x in enumerate((60, 240, 1500, 1360, 1000)):
        b += tree(x, 560 + (i % 3) * 20, 470 - (i % 2) * 90, trunk="#161008", leaf=("#1e2c1c", "#26381e", "#16220f"), seed=i + 9)
    b += vgrad(0, 540, W, 360, "#3a4a28", "#161e10") + tufts(8, 560, 880, 50, "#22301a")
    b += ell(900, 860, 190, 20, "#0a0a0a", op(.5)) + path("M740 840 C790 810 980 812 1040 846 Z", "#2a2220") + ell(1050, 832, 22, 14, "#2a2220")
    b += g(ell(0, 0, 160, 16, "#0a0806", op(.35)), 460, 880, 1.0)
    b += taras(470, 860, 1.9, 1, tilt=6, arm=[(8, 60), (10, 110)], arm2=[(-8, 62), (4, 112)])
    b += rider(1360, 640, .5, -1, "ostap", "#2a1a12")
    return b


@pic("80_forest_surrounded", "The enemy's force closes round the wood on all sides; Taras and Ostap fight on among the trees, silhouettes, sabres, smoke and dust between the trunks",
     [[0.4, 0.6], [0.65, 0.6], [0.5, 0.4]])
def p80():
    b = vgrad(0, 0, W, 580, "#2a2a30", "#6a5a50", "#c8985a")
    for i, x in enumerate((40, 200, 420, 1180, 1400, 1550, 800)):
        b += tree(x, 590 + (i % 3) * 18, 520 - (i % 3) * 80, trunk="#140e08", leaf=("#1e2c1c", "#26381e", "#16220f"), seed=i + 21)
    b += vgrad(0, 570, W, 330, "#3a3a24", "#14160c") + dust_cloud(800, 700, 1400, 12, "#8a7a62", .55, 22)
    b += silhouette_riders(100, 760, .9, 3, "#14101a", 1, 4) + silhouette_riders(1500, 760, .9, 3, "#14101a", -1, 6)
    b += rider(620, 860, 1.5, -1, "taras", "#2a1a12") + rider(980, 870, 1.4, -1, "ostap", "#3a2418") + sabres(800, 640, 1.0)
    b += smoke(300, 600, 260, 5, "#4a4044", .55, 50) + smoke(1300, 600, 260, 6, "#4a4044", .55, 50)
    return b

"""Pictures 33-40 (part V) and 99-105 (part XII), restrained: fire, smoke, silhouettes; no victims."""
from tbart import *

PICS, INFO = {}, {}
pic = registry(PICS, INFO)


def g_flames(x, y, s=1.0, seed=1, n=5):
    r = R(seed)
    b = glow(x, y - 80 * s, 300 * s, "#ff7a2a", .55)
    for i in range(n):
        dx = (i - n / 2) * 34 * s + r.uniform(-8, 8)
        h = r.uniform(90, 170) * s
        b += path(f"M{x+dx-26*s:.0f} {y:.0f} C{x+dx-30*s:.0f} {y-h*.5:.0f} {x+dx:.0f} {y-h*.7:.0f} {x+dx:.0f} {y-h:.0f} C{x+dx+30*s:.0f} {y-h*.6:.0f} {x+dx+34*s:.0f} {y-h*.3:.0f} {x+dx+26*s:.0f} {y:.0f} Z", "#f0802a")
        b += path(f"M{x+dx-12*s:.0f} {y:.0f} C{x+dx-14*s:.0f} {y-h*.3:.0f} {x+dx:.0f} {y-h*.45:.0f} {x+dx:.0f} {y-h*.6:.0f} C{x+dx+14*s:.0f} {y-h*.35:.0f} {x+dx+14*s:.0f} {y-h*.2:.0f} {x+dx+12*s:.0f} {y:.0f} Z", "#ffd868")
    return b


def g_burning_house(x, y, s=1.0, seed=1):
    b = g(rect(-110, -90, 220, 90, "#2a1c18") + path("M-130 -86 L0 -170 L130 -86 Z", "#1a1210") + rect(-20, -60, 40, 60, "#ffb050"), x, y, s)
    return b + g_flames(x, y - 90 * s, s * 1.3, seed, 5)


def g_silh_cart(x, y, s=1.0, flip=1):
    c = "#1a1214"
    b = rect(-70, -70, 140, 30, c, 4) + path("M-60 -70 C-50 -120 50 -120 60 -70 Z", c)
    b += "".join(circ(a, -30, 30, "none", f'stroke="{c}" stroke-width="8"') for a in (-42, 42)) + line(70, -50, 130, -30, c, 6)
    b += g(horse(0, 0, 1, 1, c), 190, 0, .55)
    return g(b, x, y, s, flip)


def g_tent(x, y, s=1.0, col="#e8dfc8", flag="#a8322e"):
    b = path("M-120 0 L0 -170 L120 0 Z", col) + path("M0 -170 L-30 0 L30 0 Z", "#cfc4a8") + rect(-2, -230, 4, 64, "#3a281a") + path("M2 -230 L50 -216 L2 -200 Z", flag)
    return g(b, x, y, s)


def g_moon(x, y, r=60):
    return glow(x, y, r * 5, "#f2e8cc", .22) + circ(x, y, r, "#f4ecd0")


def g_rock_cliff(x0, y0, x1, col="#6a5a4a"):
    return path(f"M{x0} 900 L{x0} {y0} C{x0+120} {y0-30} {x1-200} {y0+10} {x1} {y0-20} L{x1} 900 Z", col) + path(f"M{x0} {y0+40} L{x1} {y0+10} L{x1} {y0+60} L{x0} {y0+90} Z", "#4a3c30", None, 0, op(.5))


@pic("33_villages_burning", "The Cossack host sweeps through the Polish south-west: farmsteads burn under a red sky and small carts of fleeing villagers vanish into the smoke",
     [[0.3, 0.6], [0.62, 0.55], [0.85, 0.7]], "flicker")
def villages_burning():
    b = vgrad(0, 0, W, 560, "#4a1a1a", "#c0442a", "#f4a050") + glow(500, 520, 700, "#ff9a3a", .45)
    b += hill(520, "#2a1a1a", 3, 20) + hill(620, "#1e1214", 4, 24) + rect(0, 700, W, 200, "#150e10")
    b += g_burning_house(260, 600, .9, 1) + g_burning_house(720, 560, .7, 2) + g_burning_house(1180, 590, .85, 3)
    b += smoke(280, 450, 380, 1, "#2a1e1e", .8, 90) + smoke(740, 430, 380, 2, "#2a1e1e", .75, 80) + smoke(1200, 440, 380, 3, "#2a1e1e", .8, 90)
    b += g_silh_cart(1040, 790, 1.1, -1) + g_silh_cart(1380, 760, .8, -1)
    b += silhouette_riders(150, 830, 1.0, 3, "#120c0e", 1, 4)
    return b


@pic("34_abbey_fire", "A great Gothic abbey stands wrapped in flame and smoke against the night while small silhouettes of Cossacks ride before it",
     [[0.5, 0.45], [0.3, 0.7], [0.75, 0.65]], "flicker")
def abbey_fire():
    b = vgrad(0, 0, W, 760, "#1a0e18", "#6a2418", "#e0802a") + glow(800, 500, 800, "#ff7a2a", .5)
    ab = rect(-170, -260, 340, 260, "#2a1e22") + rect(-230, -190, 70, 190, "#2a1e22") + rect(160, -190, 70, 190, "#2a1e22")
    ab += path("M-60 -260 L-60 -440 L0 -540 L60 -440 L60 -260 Z", "#2a1e22") + path("M-230 -190 L-195 -330 L-160 -190 Z", "#2a1e22") + path("M160 -190 L195 -330 L230 -190 Z", "#2a1e22")
    ab += "".join(path(f"M{a-12} -150 L{a-12} -210 Q{a} -240 {a+12} -210 L{a+12} -150 Z", "#ffb050") for a in (-120, -60, 0, 60, 120)) + path("M-16 -420 L-16 -480 Q0 -500 16 -480 L16 -420 Z", "#ffb050")
    b += g(ab, 800, 740, 1.2)
    b += g_flames(640, 560, 1.4, 5, 6) + g_flames(960, 530, 1.5, 6, 6) + g_flames(800, 300, 1.3, 7, 4)
    b += smoke(800, 260, 300, 3, "#1e1418", .8, 110) + smoke(500, 400, 300, 4, "#1e1418", .7, 80)
    b += rect(0, 740, W, 160, "#120c0e") + silhouette_riders(150, 850, 1.1, 3, "#0a0608", 1, 8) + silhouette_riders(1000, 860, 1.1, 3, "#0a0608", -1, 9)
    return b


@pic("35_dubno_march", "The Cossack army marches across the open steppe toward the town of Dubno, banners flying over the long column",
     [[0.3, 0.55], [0.65, 0.6], [0.85, 0.5]])
def dubno_march():
    b = sky("day", 8, 470) + steppe(440, "gold", 9)
    b += rampart(430, 1000, 1600, (1250,), False, "#a89878") if False else ""
    b += dust_cloud(700, 640, 1200, 5, "#c8aa72", .6, 14)
    for i, (x, y, sc) in enumerate(((1000, 600, .5), (780, 650, .7), (520, 720, .9), (230, 810, 1.1))):
        b += rider(x, y, sc, -1, ["taras", "ostap", None, None][i], "#4a2c1c") if i < 2 else rider(x, y, sc, -1, None, "#5a3a22", coat=["#2c4a8a", "#2a6a4a"][i - 2])
    b += banner(1150, 600, .8, "#b02a2a") + banner(420, 700, 1.0, "#2c4a8a")
    b += rampart(450, 1250, 1600, (1450,)) if False else ""
    return b


@pic("36_dubno_camp", "The Cossacks lay siege to Dubno: wagons ring the camp, fires burn and the town ramparts rise in the dusk beyond the field",
     [[0.25, 0.7], [0.7, 0.45], [0.5, 0.75]], "flicker")
def dubno_camp():
    b = sky("dusk", 5, 520) + rampart(430, 560, 1600, (800, 1250), True, "#7a6a58") + hill(560, "#4a5a3a", 3, 18) + rect(0, 580, W, 320, "#3a4a30")
    b += tufts(3, 600, 880, 60, "#26382a")
    b += wagon(180, 730, .9, 1) + wagon(430, 700, .75, -1) + wagon(1400, 770, 1.0, -1)
    b += fire(760, 800, 1.1, True) + cossack(660, 840, 1.3, 1, who=None, coat="#2c4a8a") + cossack(880, 850, 1.3, -1, coat="#2a6a4a", baggy="#2c4a8a") + taras(1060, 860, 1.35, -1)
    b += banner(1000, 700, .8, "#b02a2a")
    return b


@pic("37_andriy_night_camp", "At night in the camp Andriy lies awake on a wagon heaped with straw, his sleepless face turned to the stars while the fires burn low and the Cossacks sleep",
     [[0.55, 0.6], [0.3, 0.75], [0.8, 0.45]], "flicker")
def andriy_night_camp():
    b = sky("night", 11, 560) + steppe(500, "night", 12) + rampart(470, 900, 1600, (1300,), True, "#3a3a46")
    b += wagon(560, 760, 1.5, 1, "#3a2a22", False) + g(ell(0, 0, 150, 26, "#b89a4a"), 560, 650, 1.0)
    b += andriy(560, 660, 1.1, 1, sit=True, arm=[(14, 60), (30, 20)])
    b += fire(200, 840, 1.0) + cossack(330, 870, 1.2, -1, coat="#2c3e5a", sit=False) + fire(1250, 850, .9)
    b += ell(1000, 800, 60, 18, "#14121a") + ell(1080, 820, 70, 16, "#14121a")
    return b


@pic("38_apparition_tatar_woman", "A figure with a torch appears out of the dark before Andriy: the Tatar servant of the Polish lady, her finger raised to her lips, a pale lady's face in the glow behind",
     [[0.55, 0.5], [0.4, 0.7], [0.75, 0.4]], "flicker")
def apparition_tatar_woman():
    b = sky("night", 14, 600) + steppe(560, "night", 15) + torch(620, 700, 2.6)
    b += tatarka(700, 880, 1.9, 1, arm=[(40, 40), (30, -10)]) + andriy(1150, 880, 1.7, -1, arm=[(-10, 60), (-30, 100)])
    b += glow(1000, 380, 200, "#ffe8c8", .2)
    return b


@pic("39_andriy_tells_wagons", "Beside the wagons of the kuren the Tatar woman whispers to Andriy that the lady asks for a piece of bread, while the camp sleeps beneath a starry sky",
     [[0.4, 0.6], [0.7, 0.62], [0.2, 0.75]], "flicker")
def andriy_tells_wagons():
    b = sky("night", 16, 560) + steppe(520, "night", 17)
    b += wagon(1250, 740, 1.3, -1, "#4a3a2e") + wagon(1480, 700, .9, -1, "#4a3a2e") + fire(220, 820, .9)
    b += tatarka(520, 860, 1.7, 1, arm=[(40, 50), (50, 20)]) + andriy(820, 870, 1.7, -1, arm=[(10, 60), (20, 100)])
    b += g(ell(0, 0, 70, 14, "#2a2020"), 260, 880, 1.0)
    return b


@pic("40_andriy_with_sacks", "Andriy heaves sacks of bread onto his back among the wagons and steps over the sleeping Cossacks, the Tatar woman beside him in the starlight",
     [[0.45, 0.55], [0.7, 0.65], [0.2, 0.75]], "flicker")
def andriy_with_sacks():
    b = sky("night", 18, 560) + steppe(520, "night", 19) + wagon(1200, 700, 1.2, -1, "#3a2c24") + wagon(1450, 690, .9, -1, "#3a2c24")
    for x, y in ((260, 830), (520, 850)):
        b += g(ell(0, 0, 100, 28, "#1c1620") + circ(70, -14, 22, "#1c1620"), x, y, 1.1)
    b += andriy(840, 870, 1.8, 1, coat="#6a2a3a", arm=[(20, 20), (40, -30)]) + g(path("M-50 0 C-60 -70 40 -80 50 0 Z", "#b8a068") + ell(0, 0, 50, 10, "#8a7a48"), 820, 560, 1.0)
    b += tatarka(1010, 880, 1.6, 1) + g(path("M-40 0 C-50 -60 30 -66 40 0 Z", "#b8a068"), 1010, 720, 1.0)
    return b


@pic("99_cossack_host", "A hundred and twenty thousand Cossacks appear on the borders of Ukraine: a great host of riders and banners spreads over the green steppe",
     [[0.3, 0.55], [0.6, 0.6], [0.85, 0.65]])
def cossack_host():
    b = sky("day", 21, 450) + steppe(420, "summer", 22) + dust_cloud(800, 560, 1500, 7, "#b8a070", .5, 18)
    b += silhouette_riders(60, 600, .6, 8, "#2a2630", 1, 31) + silhouette_riders(100, 680, .8, 7, "#1c1620", 1, 32)
    b += rider(1120, 800, 1.2, -1, "taras", "#2a1a12") + rider(860, 840, 1.1, -1, "ostap", "#5a3a22")
    b += banner(300, 640, .9, "#b02a2a") + banner(700, 620, .8, "#2c4a8a") + banner(1350, 740, 1.1, "#b02a2a")
    return b


@pic("100_potocki_camp", "Beside the river the hetman Potocki and his colonels stand grim and silent before a tent in the Polish camp",
     [[0.5, 0.55], [0.25, 0.65], [0.8, 0.5]])
def potocki_camp():
    b = sky("dusk", 24, 500) + steppe(470, "dusk", 25) + river(520, 620, ("#4a6a82", "#26485f"), 3, "#4a5a3a") + rect(0, 620, W, 280, "#3a4630")
    b += g_tent(300, 700, 1.4) + g_tent(1300, 690, 1.3, "#e8dfc8", "#d8d0c0") + g_tent(1520, 660, .9)
    b += tufts(4, 700, 880, 50, "#26382a")
    b += pole(700, 860, 1.7, 1, coat="#6a2a30", arm=[(30, 60), (50, 30)]) + pole(900, 870, 1.65, -1, coat="#2c3a5a") + pole(1060, 880, 1.6, -1, coat="#4a2a3a") + hussar(540, 880, 1.6, 1)
    b += banner(1180, 700, 1.0, "#d8d0c0")
    return b


@pic("101_taras_farewell", "Taras holds up a sabre and breaks his words over it as the Cossacks gather in a circle around him by a fire at the roadside",
     [[0.5, 0.5], [0.25, 0.7], [0.8, 0.7]], "flicker")
def taras_farewell():
    b = sky("dusk", 28, 540) + steppe(500, "dusk", 29)
    b += taras(800, 840, 1.7, 1, arm=[(30, 40), (60, -20)]) + fire(800, 890, .8, True)
    b += cossack(380, 880, 1.6, 1, coat="#2c4a8a") + cossack(560, 860, 1.5, 1, coat="#2a6a4a", baggy="#2c4a8a") + cossack(1060, 880, 1.6, -1, coat="#a8322e", baggy="#2c4a8a") + ostap(1280, 870, 1.5, -1)
    b += wagon(150, 760, .9, 1) + wagon(1480, 770, .9, -1)
    return b


@pic("102_taras_roams_fires", "Taras and his regiment ride across Poland in the dark while burning farms and monasteries glow on the horizon behind them",
     [[0.5, 0.6], [0.2, 0.5], [0.8, 0.4]], "flicker")
def taras_roams_fires():
    b = vgrad(0, 0, W, 580, "#1a1030", "#5a2228", "#d8702a") + hill(540, "#1a1214", 33, 20) + rect(0, 600, W, 300, "#120c0e")
    b += g_burning_house(260, 590, .6, 3) + g_burning_house(1280, 560, .6, 4) + g(church(0, 0, 1, "#2a1e22", "#2a1e22"), 1020, 570, .6) + g_flames(1020, 500, 1.2, 5, 4)
    b += smoke(280, 420, 340, 3, "#2a1e1e", .75, 70) + smoke(1030, 330, 300, 4, "#2a1e1e", .75, 80)
    b += rider(900, 840, 1.4, -1, "taras", "#14101a") + rider(650, 860, 1.3, -1, None, "#14101a", coat="#1c1830") + rider(1150, 870, 1.25, -1, None, "#14101a", coat="#1c1830")
    return b


@pic("103_fortress_cliff", "An old broken fortress stands on a steep cliff above the Dniester, its ruined wall lit by the last evening light, the Cossacks halted below",
     [[0.4, 0.45], [0.7, 0.6], [0.2, 0.7]])
def fortress_cliff():
    b = sky("dusk", 36, 720) + g_rock_cliff(300, 420, 1600, "#6a5848") + river(700, 900, ("#3a5470", "#16283a"), 4, "#4a5a3a")
    b += path("M360 430 L360 300 L420 300 L420 340 L500 340 L500 280 L560 280 L560 360 L700 360 L720 300 L780 300 L780 430 Z", "#5a4a3e")
    b += rect(560, 380, 60, 50, "#2a1e1a") + path("M900 430 L900 330 L960 300 L1000 360 L1000 430 Z", "#5a4a3e")
    b += tufts(5, 440, 520, 20, "#4a5a30")
    b += reeds(0, 300, 760, 2, 30, "#3a4a24") + reeds(1300, 1600, 780, 3, 30, "#3a4a24")
    b += rider(1150, 870, 1.2, -1, "taras", "#2a1a12") + rider(1380, 880, 1.1, -1, None, "#4a2c1c", coat="#2c4a8a") + rider(950, 880, 1.1, -1, None, "#5a3a22", coat="#a8322e")
    return b


@pic("104_cossack_leap", "At the cliff edge the Cossacks whistle and their horses leap out over the abyss, stretched like snakes against the dusk sky above the Dniester",
     [[0.5, 0.4], [0.3, 0.55], [0.75, 0.7]])
def cossack_leap():
    b = sky("dusk", 39, 780) + g_rock_cliff(0, 380, 560, "#4a3c34") + river(760, 900, ("#2a4460", "#101e30"), 5, "#2a3a2a")
    b += path("M0 380 C140 350 320 380 560 360 L560 400 C320 410 140 420 0 440 Z", "#5a4a3e")
    c = "#14101a"
    for x, y, rot in ((680, 330, 8), (900, 400, 22), (1120, 480, 34), (1320, 590, 45)):
        b += f'<g transform="rotate({rot} {x} {y})">' + horse(x, y, .9, 1, c) + man(x + 6, y - 106, .74, 1, coat=c, trousers=c, hair=c, style="cossack", sit=True, shirt=c) + "</g>"
    b += g(horse(0, 0, .8, 1, c) + man(6, -100, .66, 1, coat=c, trousers=c, hair=c, style="cossack", sit=True, shirt=c), 440, 380, 1.0)
    b += reeds(1250, 1600, 800, 4, 30, "#2a3a1c") + path("M760 780 q60 -10 120 0", "none", "#aac4d8", 3, op(.6)) + path("M1100 820 q70 -10 140 0", "none", "#aac4d8", 3, op(.6))
    return b


@pic("105_taras_pyre", "Under a full moon a tall pyre-post burns against the black sky, the old ataman a small dark silhouette on it, while far below the Cossacks row away in boats on the Dniester",
     [[0.4, 0.4], [0.7, 0.85], [0.55, 0.15]], "flicker")
def taras_pyre():
    b = starsky(44, 110, 720, "#05060f", "#1a2040") + g_moon(1250, 150, 70)
    b += g_rock_cliff(0, 560, 760, "#1a1620") + river(700, 900, ("#1c3050", "#0a1424"), 6, "#14202a")
    b += path("M20 690 q240 -16 480 0", "none", "#f2e8cc", 4, op(.3)) + path("M900 700 q300 -12 600 0", "none", "#f2e8cc", 4, op(.3))
    b += glow(300, 330, 620, "#ff7a2a", .45)
    b += rect(290, 230, 20, 360, "#0a0608") + rect(262, 380, 76, 12, "#0a0608") + g(man(0, 0, 1, 1, coat="#0a0608", trousers="#0a0608", hair="#0a0608", style="kolpak", shirt="#0a0608", baggy="#0a0608"), 300, 480, .36)
    b += g_flames(300, 590, 1.3, 9, 6) + g_flames(220, 585, .8, 10, 3) + g_flames(390, 588, .8, 11, 3)
    b += "".join(circ(300 + math.sin(i * 1.7) * 90 + i * 9 - 90, 560 - i * 18, 2.5, "#ffc060", op(.8)) for i in range(18))
    b += smoke(300, 160, 160, 7, "#2a2024", .5, 60)
    for x, y, s in ((1000, 760, 1.0), (1180, 790, .85), (1340, 820, .7)):
        b += g(path("M-90 0 L90 0 L70 24 L-70 24 Z", "#0a0608") + man(0, 0, .5, 1, coat="#0a0608", trousers="#0a0608", hair="#0a0608", style="cossack", sit=True, shirt="#0a0608"), x, y, s)
    b += rect(0, 840, W, 60, "#05070c") + reeds(0, 500, 900, 3, 40, "#05070c") + reeds(1000, 1600, 900, 4, 40, "#05070c")
    return b

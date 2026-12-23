"""Pictures of parts X-XI (81-98): Taras wakes, the ride to the Sech, the way to Warsaw, Yankel and the Jews, the disguise, the prison, and (with restraint) the square."""
from tbart import *

PICS, INFO = {}, {}
pic = registry(PICS, INFO)


def f_hut(*a, **k):
    # hut_inside() writes one invalid attribute (rx="stroke=...") for the stove outline; repaired here
    return hut_inside(*a, **k).replace('rx="stroke="#b8a888" stroke-width="3""', 'stroke="#b8a888" stroke-width="3"')


def f_haiduk(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#26365a")
    k.setdefault("moust", "#3a2a1c")
    return man(x, y, s, flip, hair="#3a2a1c", style="short", hat=("cap", "#1c2a44"), sash="#c8a04a", **k)


def f_town_houses(y, n=7, x0=-40, dx=250, hs=(300, 360), seed=3, cols=("#d8c8a8", "#c8a888", "#b8b4a0", "#d4b890"), roof="#7a3a30", lit=False):
    r = R(seed); b = ""
    for i in range(n):
        x = x0 + i * dx; h = r.uniform(*hs); c = cols[i % len(cols)]
        b += rect(x, y - h, dx - 6, h, c) + path(f"M{x-8} {y-h} L{x+dx/2-3} {y-h-70} L{x+dx-2} {y-h} Z", roof)
        for wy in range(int(y - h + 50), int(y - 60), 90):
            for wx in (x + 36, x + dx / 2 - 14, x + dx - 70):
                b += rect(wx, wy, 28, 46, "#ffc873" if lit and r.random() < .5 else "#4a4450") + rect(wx - 4, wy + 46, 36, 6, "#6a5a48")
    return b


def f_crowd(y, x0, x1, n, s=1.0, seed=1, col="#14101a", head_col=None):
    """Heads and shoulders from behind (silhouettes)."""
    r = R(seed); b = ""
    for _ in range(n):
        x = r.uniform(x0, x1); yy = y + r.uniform(-20, 40); k = s * r.uniform(.8, 1.15)
        c = r.choice([col, "#241a22", "#2a2030", "#1c1a26"])
        b += ell(x, yy + 70 * k, 52 * k, 70 * k, c) + circ(x, yy, 26 * k, head_col or c)
        if r.random() < .3: b += rect(x - 30 * k, yy - 30 * k, 60 * k, 16 * k, c, 5)
    return b


@pic("81_taras_wakes", "Taras wakes sitting in a wagon on the steppe at dawn, Tovkach beside him with a finger raised for silence, the Cossacks' camp behind",
     [[0.5, 0.6], [0.3, 0.55], [0.75, 0.62]])
def p81():
    b = sky("dawn", 5, 520) + steppe(500, "dusk", 5) + hill(520, "#344a30", 8, 20)
    b += fire(1350, 690, .9) + cossack(1250, 760, 1.2, 1, coat="#4a5a7a") + horse(1480, 790, .6, -1, "#3a2418")
    b += wagon(560, 790, 1.8, 1, "#c8b890")
    b += taras(560, 700, 1.5, 1, sit=True, arm=[(30, 50), (50, 80)])
    b += cossack(860, 830, 1.55, -1, coat="#6a4a2a", baggy="#2c4a8a", hair="#2a1a12", moust="#2a1a12", arm=[(36, 40), (50, -20)])
    return b


@pic("82_ride_to_sech", "Tovkach rides day and night across the steppe with the wounded Taras lying in a litter slung between horses toward the Sech",
     [[0.5, 0.65], [0.28, 0.6], [0.75, 0.55]])
def p82():
    b = sky("dusk", 7, 500) + steppe(480, "dusk", 9)
    b += f_town_houses(0, 0)
    b += rect(430, 640, 520, 30, "#6a4a2a", 6) + rect(460, 600, 460, 44, "#8a6a40", 8) + ell(690, 598, 220, 30, "#c8c2b4")
    b += taras(700, 660, 1.1, 1, sit=True, arm=[(20, 70), (40, 90)]) if False else ell(660, 585, 70, 26, "#d8d4cc") + circ(560, 585, 30, "#e4b89a") + path("M530 575 Q560 540 595 570", "#d8d4cc", "#d8d4cc", 6)
    b += horse(350, 860, 1.25, 1, "#5a3a22") + horse(1040, 860, 1.25, 1, "#3a2418") + cossack(1290, 700, 1.35, -1, sit=True, coat="#4a5a7a", hair="#2a1a12", moust="#2a1a12") + horse(1340, 840, 1.2, -1, "#8a6a40")
    b += smoke(1500, 520, 200, 3, "#5a4a52", .35, 40)
    return b


@pic("83_boats_gather", "On the Dnieper bank two hundred long Cossack boats are launched for the sea expedition while Taras sits apart, brooding, on a mound",
     [[0.45, 0.65], [0.15, 0.78], [0.8, 0.7]])
def p83():
    b = sky("day", 3, 420) + river(430, H, ("#4a7a9a", "#26485f"), 4, "#7a8a4a")
    for i, (x, y, s) in enumerate(((330, 560, 1.0), (760, 600, 1.15), (1200, 580, 1.05), (520, 700, 1.3))):
        b += path(f"M{x-170*s} {y} L{x+190*s} {y} L{x+150*s} {y+34*s} L{x-130*s} {y+34*s} Z", "#5a3a22") + path(f"M{x-170*s} {y} L{x-210*s} {y-24*s} L{x-150*s} {y} Z", "#5a3a22")
        for j in range(4):
            b += cossack(x - 120 * s + j * 80 * s, y + 6, .55 * s, 1, coat=["#2c4a8a", "#a8322e", "#2a6a4a", "#8a5a2a"][j], sit=True) if False else circ(x - 110 * s + j * 75 * s, y - 40 * s, 20 * s, "#e4b89a") + rect(x - 134 * s + j * 75 * s, y - 24 * s, 48 * s, 26 * s, ["#2c4a8a", "#a8322e", "#2a6a4a", "#8a5a2a"][j])
    b += rect(0, 770, W, 130, "#5a7a3a") + tufts(5, 780, 890, 40, "#365a28") + ell(330, 790, 320, 50, "#7a6a3a")
    b += taras(300, 800, 1.7, 1, sit=True, arm=[(14, 70), (30, 40)]) if False else taras(300, 840, 1.7, 1)
    b += reeds(1100, 1560, 760, 2, 26)
    return b


@pic("84_taras_resolves", "A week later armed Taras rides alone into the Ukrainian town of Uman and stops at a small dirty house with a tiny window",
     [[0.4, 0.62], [0.78, 0.55], [0.22, 0.4]])
def p84():
    b = sky("day", 8, 420) + rect(0, 420, W, 480, "#a8905a") + vgrad(0, 560, W, 340, "#9a8450", "#5a4a2c")
    b += f_town_houses(520, 4, 700, 230, (140, 200), 4, ("#c8bca0", "#b4a888"), "#6a4a38")
    b += rect(1080, 300, 360, 280, "#b8a888") + path("M1060 300 L1260 210 L1460 300 Z", "#5a4a38") + rect(1140, 380, 60, 50, "#2a2024") + rect(1320, 440, 70, 140, "#3a2a1c") + tree(1000, 590, 200, seed=2)
    b += rider(520, 800, 1.35, 1, "taras", "#2a1a12")
    b += g(line(0, 0, 0, -330, "#4a3018", 7) + path("M0 -330 L12 -356 L24 -330 Z", "#c8ccd4"), 640, 790, 1)
    return b


@pic("85_yankel_uman", "In a poor tavern room at Uman Taras and the tall Jew Yankel, now a leaseholder, talk with the door locked",
     [[0.55, 0.55], [0.3, 0.62], [0.72, 0.7]], "flicker")
def p85():
    b = f_hut(640, 4, True) + candle_light(300, 320, 520, .5)
    b += table(900, 640, 360, 170, "#6a4a2a") + cup(840, 645) + candle(960, 640, .9)
    b += taras(560, 840, 1.7, 1, arm=[(30, 60), (60, 40)]) + yankel(1260, 840, 1.7, -1, arm=[(18, 60), (-10, 70)])
    b += rect(1500, 480, 40, 300, "#3a2a1c")
    return b


@pic("86_yankel_coin", "Yankel turns a gold chervonets in his fingers by the light of a candle while Taras pours coins from a leather purse onto the table",
     [[0.55, 0.62], [0.35, 0.45], [0.75, 0.6]], "flicker")
def p86():
    b = rect(0, 0, W, H, "#1a120e") + glow(800, 540, 700, "#ffb050", .45) + rect(0, 700, W, 200, "#2a1a10")
    b += table(800, 640, 900, 190, "#5a3a22") + candle(800, 640, 1.4)
    b += "".join(ell(660 + i * 34, 646 - (i % 2) * 8, 20, 7, "#f2c850") for i in range(7))
    b += yankel(1200, 880, 1.9, -1, arm=[(30, 80), (-20, 110)]) + taras(380, 880, 1.9, 1, arm=[(40, 70), (100, 90)])
    b += ell(1010, 560, 16, 16, "#f2c850")
    return b


@pic("87_cart_bricks", "A cart loaded with bricks drives out of Uman behind two thin nags with Yankel walking beside it; Taras is hidden underneath the bricks",
     [[0.5, 0.65], [0.3, 0.7], [0.78, 0.55]])
def p87():
    b = sky("day", 9, 480) + rect(0, 480, W, 420, "#b09a60") + vgrad(0, 640, W, 260, "#a08a50", "#6a5a34")
    b += f_town_houses(540, 3, 40, 260, (160, 220), 5, ("#c8bca0", "#b4a888"), "#6a4a38") + tree(1250, 560, 200, seed=6)
    b += horse(900, 800, 1.1, -1, "#8a7a62") + horse(1120, 810, 1.05, -1, "#6a5a4a")
    b += rect(380, 600, 480, 50, "#6a4a2a", 6)
    b += "".join(rect(400 + i * 54, 530 - (j * 36), 50, 34, ["#a8503a", "#b8603a", "#9a4630"][(i + j) % 3], 2) for i in range(8) for j in range(2))
    b += circ(480, 780, 70, "none", 'stroke="#2a1a10" stroke-width="14"') + circ(760, 780, 70, "none", 'stroke="#2a1a10" stroke-width="14"')
    b += yankel(330, 850, 1.7, 1, arm=[(40, 70), (80, 50)])
    return b


@pic("88_road_to_warsaw", "The cart with bricks rolls along a road lined with new fortifications and carts of stone, toward the towers of Warsaw in the distance",
     [[0.5, 0.65], [0.85, 0.4], [0.2, 0.7]])
def p88():
    b = sky("day", 2, 480) + steppe(460, "gold", 4)
    b += f_town_houses(480, 4, 1000, 150, (140, 200), 6, ("#d8c8a8", "#c8b898"), "#6a3a30") + rampart(450, 1000, 1600, (1100, 1400))
    b += path("M300 900 L760 520 L860 520 L1240 900 Z", "#a89060")
    b += wagon(520, 820, 1.2, 1, "#a8503a", False) + horse(760, 830, .9, 1, "#6a5a4a") + yankel(280, 870, 1.6, 1)
    b += wagon(1100, 700, .7, -1, "#8a8478", False) + horse(960, 710, .5, -1, "#4a3a2a")
    return b


@pic("89_taras_jews_plead", "In a bare Jewish room Taras, an ecstatic look on his face, speaks to a group of Jews who whisper among themselves",
     [[0.3, 0.55], [0.7, 0.6], [0.5, 0.5]], "flicker")
def p89():
    b = f_hut(640, 6, True) + candle_light(800, 400, 700, .35)
    b += taras(420, 860, 1.9, 1, arm=[(40, 40), (90, -10)]) + yankel(860, 860, 1.65, -1) + yankel(1060, 870, 1.55, -1, coat="#2a2024") + yankel(1260, 860, 1.5, -1) + yankel(1430, 870, 1.45, -1, coat="#2a2024")
    return b


@pic("90_jewish_street", "Through a small window Taras looks out on a narrow, crowded Jewish street of Warsaw where men in black wait and murmur",
     [[0.5, 0.5], [0.22, 0.3], [0.75, 0.65]])
def p90():
    b = rect(0, 0, W, H, "#241a14")
    b += rect(260, 120, 1080, 660, "#8a7a62") + vgrad(300, 160, 1000, 580, "#a8a898", "#c8bea0")
    b += f_town_houses(640, 6, 300, 170, (260, 380), 2, ("#a89878", "#8a7a62", "#b8a888"), "#5a3a30")
    b += rect(300, 640, 1000, 100, "#7a6a48") + yankel(500, 735, .95, 1) + yankel(700, 745, .9, -1) + yankel(900, 740, 1.0, 1, coat="#2a2024") + yankel(1100, 748, .9, -1)
    b += rect(260, 120, 1080, 660, "none", 0, 'stroke="#3a2618" stroke-width="30"') + line(800, 120, 800, 780, "#3a2618", 18) + line(260, 360, 1340, 360, "#3a2618", 14)
    b += taras(1400, 900, 1.5, -1, arm=[(30, 60), (40, 30)]) if False else ell(120, 700, 120, 240, "#0a0806", op(.7)) + ell(1480, 700, 120, 240, "#0a0806", op(.7))
    return b


@pic("91_mardokhai", "The old Warsaw Jew Mardokhai, wise as Solomon, pats Taras on the shoulder while Yankel and the other Jews look on in a dim room",
     [[0.5, 0.5], [0.3, 0.6], [0.75, 0.6]], "flicker")
def p91():
    b = f_hut(640, 7, True) + candle_light(780, 350, 600, .4) + table(800, 640, 420, 170, "#5a3a22") + candle(800, 640, 1.0)
    b += taras(480, 870, 1.8, 1) + man(780, 870, 2.0, -1, coat="#1c1a20", trousers="#151318", hair="#cfcac0", style="short", beard=("#cfcac0", 90), wide=.8, tall=.96, hat=("round", "#14121a"), arm=[(-20, 70), (-60, 20)])
    b += yankel(1100, 880, 1.65, -1) + yankel(1280, 890, 1.55, -1, coat="#2a2024") + yankel(1440, 890, 1.5, -1)
    return b


@pic("92_count_disguise", "Taras, his moustache and brows blackened, stands dressed as a rich foreign count in gold-trimmed clothes and a small dark cap while Yankel looks on",
     [[0.4, 0.4], [0.7, 0.65], [0.25, 0.75]], "flicker")
def p92():
    b = f_hut(640, 8, True) + candle_light(300, 320, 520, .5)
    b += man(520, 880, 2.0, 1, coat="#6a2a3a", trousers="#2a1a22", hair="#1a1210", moust="#1a1210", style="short", baggy=None, sash="#d8b04a", hat=("cap", "#2a2430"), arm=[(30, 60), (60, 40)])
    b += path("M390 520 L510 560 M400 570 L520 600", "none", "#e6c060", 6, op(.8))
    b += yankel(1000, 880, 1.7, -1, arm=[(10, 60), (-20, 40)]) + cossack(1330, 890, 1.6, -1, coat="#4a5a7a", sit=False) + g(rect(0, -40, 120, 40, "#6a4a2a"), 1180, 890, 1)
    return b


@pic("93_warsaw_dawn", "Dawn in the still-sleeping streets of Warsaw: Taras and Yankel walk toward a huge dark building with a tower like a stork's neck",
     [[0.72, 0.4], [0.35, 0.7], [0.55, 0.6]])
def p93():
    b = sky("dawn", 6, 560) + rect(0, 520, W, 380, "#6a5a4a") + vgrad(0, 640, W, 260, "#5a4a3c", "#2a2018")
    b += f_town_houses(600, 4, -60, 260, (200, 300), 3, ("#9a8a78", "#8a7a68"), "#4a2a28")
    b += rect(820, 300, 740, 320, "#3a3030") + path("M800 300 L1190 230 L1580 300 Z", "#2a2224") + rect(1260, 90, 90, 260, "#3a3030") + path("M1250 90 L1305 40 L1360 90 Z", "#2a2224")
    b += "".join(rect(860 + i * 110, 400, 40, 60, "#ffc873" if i % 3 == 0 else "#1c1618") for i in range(6))
    b += man(380, 880, 1.7, 1, coat="#6a2a3a", trousers="#2a1a22", hair="#1a1210", moust="#1a1210", style="short", sash="#d8b04a", hat=("cap", "#2a2430")) + yankel(660, 890, 1.6, 1)
    return b


@pic("94_prison_gate", "At the iron-barred door of the prison building the count and Yankel speak to a haiduk guard with a long moustache",
     [[0.55, 0.5], [0.25, 0.65], [0.85, 0.5]], "flicker")
def p94():
    b = rect(0, 0, W, H, "#2a2224") + rect(560, 160, 560, 700, "#3a3032") + path("M560 160 Q840 40 1120 160 Z", "#2a2224")
    b += rect(680, 300, 320, 560, "#1c1618") + "".join(line(700 + i * 40, 300, 700 + i * 40, 860, "#5a5258", 8) for i in range(8)) + rect(680, 300, 320, 14, "#5a5258")
    b += torch(560, 520, 1.2) + torch(1120, 520, 1.2) + rect(0, 860, W, 40, "#4a3c34")
    b += man(300, 890, 1.8, 1, coat="#6a2a3a", trousers="#2a1a22", hair="#1a1210", moust="#1a1210", style="short", sash="#d8b04a", hat=("cap", "#2a2430")) + yankel(520, 900, 1.5, 1)
    b += f_haiduk(1250, 890, 1.9, -1, moust="#3a2a1c", arm=[(20, 60), (50, 40)]) + g(line(0, 0, 0, -330, "#4a3018", 7) + path("M0 -330 L14 -360 L28 -330 Z", "#c8ccd4"), 1400, 880)
    return b


@pic("95_yankel_pays", "Beside a dark wall Yankel counts gold coins into the haiduk's hand while Taras in his count's clothes insists impatiently",
     [[0.6, 0.6], [0.35, 0.6], [0.85, 0.5]], "flicker")
def p95():
    b = rect(0, 0, W, H, "#241c1e") + rect(0, 0, W, 700, "#3a3032") + "".join(rect(x, 0, 6, 700, "#2a2224") for x in range(0, W, 120)) + vgrad(0, 700, W, 200, "#4a3c34", "#1c1416")
    b += torch(800, 560, 1.3) + glow(800, 600, 500, "#ffb050", .3)
    b += man(330, 890, 1.9, 1, coat="#6a2a3a", trousers="#2a1a22", hair="#1a1210", moust="#1a1210", style="short", sash="#d8b04a", hat=("cap", "#2a2430"), arm=[(30, 40), (70, 0)])
    b += yankel(780, 900, 1.75, 1, arm=[(30, 70), (90, 60)]) + f_haiduk(1130, 900, 1.9, -1, arm=[(10, 70), (-30, 80)])
    b += "".join(ell(950 + i * 14, 630 - i * 3, 11, 5, "#f2c850") for i in range(4))
    return b


@pic("96_execution_square", "A crowded Warsaw square seen from behind the crowd: tall houses, soldiers in lines, a distant scaffold against the sky, old Taras's grey head in the foreground",
     [[0.5, 0.45], [0.25, 0.78], [0.8, 0.6]])
def p96():
    b = sky("day", 11, 480) + rect(0, 460, W, 440, "#8a7a62")
    b += f_town_houses(470, 8, -80, 220, (260, 400), 5, ("#d8c8a8", "#c8a888", "#b8b4a0"), "#7a3a30")
    b += rect(640, 380, 340, 40, "#5a4630") + "".join(rect(640 + i * 70, 340, 14, 40, "#3a2c1c") for i in range(5)) + rect(680, 300, 260, 12, "#3a2c1c") + rect(690, 250, 12, 60, "#3a2c1c") + rect(920, 250, 12, 60, "#3a2c1c")
    for i in range(14):
        b += rect(300 + i * 70, 500, 26, 60, "#26365a") + circ(313 + i * 70, 488, 12, "#d8b098") + line(313 + i * 70, 500, 313 + i * 70, 410, "#8a8a92", 4)
    b += f_crowd(660, 20, 1580, 44, 1.0, 2) + f_crowd(800, 20, 1580, 30, 1.4, 3, "#1c1620")
    b += taras(1080, 920, 2.6, 1, arm=[(10, 70), (20, 100)])
    return b


@pic("97_ostap_procession", "Captive Cossacks with bare heads and long forelocks walk in a slow file between two lines of halberdiers, Ostap upright at the head, seen from afar",
     [[0.3, 0.6], [0.5, 0.6], [0.78, 0.6]])
def p97():
    b = sky("smoke", 4, 440) + rect(0, 440, W, 460, "#8a7a62") + vgrad(0, 640, W, 260, "#7a6a52", "#4a3e30")
    b += f_town_houses(450, 8, -80, 220, (200, 300), 4, ("#c8b898", "#b8a888", "#a89878"), "#6a3a30")
    for side, y in ((-1, 600), (1, 800)):
        for i in range(11):
            x = 90 + i * 150
            b += man(x, y + (i % 2) * 6, .9, 1, coat="#26365a", trousers="#1c2438", hair="#3a2a1c", style="short", moust="#3a2a1c", hat=("cap", "#1c2a44"), shirt="#26365a") + line(x + 36, y - 180, x + 36, y - 330, "#8a8a92", 5) + path(f"M{x+24} {y-330} L{x+36} {y-362} L{x+48} {y-330} Z", "#c8ccd4")
    for i, x in enumerate((1180, 980, 800, 640, 500)):
        b += cossack(x, 760 + (i % 2) * 6, 1.05, -1, coat=["#2c3e6a", "#5a3a24", "#6a2a3a", "#4a5a7a", "#2a4a3a"][i], baggy="#8a8478", style="cossack", hair="#2a1a12", moust="#2a1a12", wide=1.05)
    b += ostap(1370, 770, 1.15, -1)
    return b


@pic("98_scaffold_smoke", "The scaffold stands in black silhouette against smoke and a dim sky above the heads of the crowd while old Taras, grave and grey-moustached, watches from the corner",
     [[0.5, 0.4], [0.2, 0.85], [0.75, 0.75]])
def p98():
    b = sky("smoke", 8, 640) + rect(0, 640, W, 260, "#241a1c")
    b += smoke(520, 560, 520, 2, "#3a2e30", .6, 90) + smoke(1100, 560, 480, 4, "#4a3e40", .55, 80) + glow(800, 520, 600, "#e08a40", .25)
    b += rect(560, 470, 480, 60, "#100c0e") + "".join(rect(580 + i * 110, 530, 16, 110, "#100c0e") for i in range(5)) + rect(760, 340, 14, 130, "#100c0e") + rect(840, 340, 14, 130, "#100c0e") + rect(740, 340, 140, 14, "#100c0e") + path("M600 470 L600 400 L640 400 L640 470 Z", "#100c0e") + path("M940 470 L940 410 L980 410 L980 470 Z", "#100c0e")
    b += f_crowd(700, 0, 1600, 40, 1.35, 5, "#0e0a0e") + f_crowd(820, 0, 1600, 24, 1.8, 6, "#0a080a")
    b += taras(210, 960, 3.0, 1, arm=[(10, 70), (20, 100)]) if False else g(ell(0, 0, 130, 150, "#0e0a0e") , 210, 900, 1) + g(taras(0, 330, 2.6, 1), 230, 900, 1) if False else taras(250, 1000, 3.3, 1)
    return b

#!/usr/bin/env python3
"""art_06.py: pictures of chapters XXIX-XXXIV of A Nest of Gentlefolk (block 06)."""
from artbase import *

NIGHTSKY = ("#0e1230", "#2a2c58")


# ------------------------------------------------------------------ small helpers
def flowerbed(x, y, w, seed, cols=("#d8506a", "#f0d050", "#f4efe2", "#b060c0", "#e88a3a")):
    r = R(seed)
    b = ell(x, y, w / 2, w * .08, "#4a3220") + ell(x, y - 6, w / 2 - 10, w * .07, "#3e6a34")
    for _ in range(int(w / 7)):
        px, py = x + r.uniform(-w * .46, w * .46), y + r.uniform(-w * .05, w * .04)
        b += line(px, py, px + r.uniform(-4, 4), py - r.uniform(26, 60), "#3a6a30", 3) + circ(px, py - r.uniform(28, 62), r.uniform(6, 11), r.choice(cols))
    return b


def bush(x, y, w, h, cols, seed):
    r = R(seed)
    b = ""
    for _ in range(int(w / 9)):
        b += ell(x + r.uniform(-w / 2, w / 2), y - r.uniform(0, h), r.uniform(26, 48), r.uniform(22, 38), r.choice(cols))
    return b


def sunrays(n, x0, y0, spread, length, col="#fff0b8", o=.18, seed=1):
    r = R(seed)
    b = ""
    for i in range(n):
        a = x0 + i * spread
        b += path(f"M{a} {y0} L{a+60} {y0} L{a+60+length*.5:.0f} {y0+length} L{a+length*.2:.0f} {y0+length} Z", col, e=op(f"{o+r.uniform(-.05, .05):.2f}"))
    return b


def dog(x, y, s=1.0, flip=1, col="#3a2a20"):
    b = ell(0, -40, 46, 24, col) + ell(54, -62, 22, 17, col) + path("M62 -78 L76 -100 L80 -74 Z", col) + ell(74, -58, 12, 8, INK)
    b += line(-34, -26, -34, 0, col, 10) + line(-8, -26, -8, 0, col, 10) + line(26, -26, 26, 0, col, 10) + line(40, -26, 42, 0, col, 10) + path("M-44 -52 q-24 -12 -30 -34", "none", col, 8)
    return g(b, x, y, s, flip)


def mirror(x, y, w, h):
    return ell(x, y, w / 2 + 14, h / 2 + 14, "#7a5a2a") + ell(x, y, w / 2, h / 2, "#8fa0ae") + path(f"M{x-w*.3:.0f} {y-h*.2:.0f} L{x-w*.1:.0f} {y-h*.4:.0f}", "none", "#dfe8ee", 8, op(.5))


def cardtable(x, y, w=380, h=150, cloth="#2e5a3a"):
    return g(table(0, 0, w, h, cloth), x, y, 1.0)


def cards(x, y, n=4):
    return "".join(rect(x + i * 18, y - 3 * (i % 2), 22, 32, "#f6f1e4", 2, 'stroke="#8a7a5a" stroke-width="1"') for i in range(n))


def lamp_room(night=True):
    return (glow(800, 380, 760, "#ffc873", .3)) if night else ""


def win_garden_dusk(x, y, w, h, seed, curtain="#6a3040"):
    b = window(x, y, w, h, ("#4a5a9a", "#e8a89a", "#f6d8b0"), rain=False, seed=seed, curtain=curtain, garden=True)
    return b


def icon(x, y, s=1.0):
    return g(rect(-26, -36, 52, 72, "#c79a4a", 5) + rect(-18, -28, 36, 56, "#7a4a2a") + circ(0, -8, 11, "#e4b89a") + circ(0, -8, 17, "none", 'stroke="#f0d070" stroke-width="3"'), x, y, s)


def icon_lamp(x, y, s=1.0):
    return glow(x, y + 10, 160 * s, "#ff6a40", .55) + g(circ(0, 0, 9, "#ff5030") + path("M-16 -2 L16 -2 L10 16 L-10 16 Z", "#a02a20") + line(0, -2, 0, -40, "#4a3a2a", 3), x, y, s)


def bonnet(x, y, s=1.0, flip=1):
    return g(path("M-30 -300 C-30 -352 20 -358 34 -312 C16 -322 -6 -312 -10 -286 Z", "#f1e8d0") + path("M20 -306 q14 6 8 22", "none", "#c04050", 4), x, y, s, flip)


def paper(x, y, w, h, rot=0):
    return paper_sheet(x, y, w, h, rot)


# ------------------------------------------------------------------ chapter XXIX: the garden
def garden_avenue_day():
    b = garden_alley("day", 61) + clouds(61, 4) + flowerbed(330, 640, 420, 62) + flowerbed(1330, 600, 300, 63)
    b += lenochka(250, 700, .9, 1) + ada(440, 720, .9, -1)
    b += liza(690, 880, 1.5, 1, arm=[(50, 50), (110, 40)]) + paper(838, 640, 70, 52, -12)
    b += lavretsky(1000, 880, 1.55, -1, arm=[(24, 60), (66, 52)])
    return b


def garden_liza_reproach():
    b = sky("day") + hill(430, "#6a8a5a", 64, 18) + grass(480, ("#5a7a44", "#2e4a28"), 64) + bush(1250, 560, 500, 260, ("#9a6ab0", "#b88ac8", "#7a4a98"), 65) + bush(180, 560, 380, 200, ("#4a6a38", "#3a5a30"), 66)
    b += path("M600 480 L900 480 L1500 H L100 H Z".replace("H", "900"), "#c4b088", e=op(.8)) + tree(780, 480, 330, seed=67)
    b += liza(560, 900, 2.0, 1, arm=[(10, 64), (40, 100)]) + lavretsky(1010, 900, 2.0, -1, tilt=-4, arm=[(-6, 70), (-4, 112)])
    return b


def garden_hands_clasped():
    b = garden_alley("day", 68) + sunrays(5, 300, 0, 240, 520, o=.16, seed=2)
    b += lavretsky(700, 880, 1.75, 1, arm=[(70, 50), (150, 80)]) + liza(980, 880, 1.65, -1, arm=[(-30, 60), (-60, 95)])
    b += tufts(69, 800, 900, 10, "#8aaa5a")
    return b


def garden_flowerbed_confession():
    b = sky("day") + hill(480, "#7a9a64", 70, 20) + grass(520, ("#6a8a48", "#3e5a30"), 71) + tree(150, 600, 460, seed=72) + tree(1480, 580, 430, seed=73)
    b += flowerbed(800, 700, 1000, 74) + flowerbed(300, 800, 500, 75) + flowerbed(1300, 790, 420, 76)
    b += liza(560, 900, 1.65, 1, tilt=-3, arm=[(20, 60), (40, 92)], arm2=[(10, 62), (34, 94)])
    b += lavretsky(1000, 880, 1.6, -1, arm=[(-30, 60), (-60, 80)])
    b += kid(1400, 600, .55, 1, "#4a6a9a") + ada(1230, 610, .6, -1)
    return b


def garden_plea():
    b = sky("day") + clouds(77, 3) + hill(470, "#6a8a5a", 77, 16) + grass(500, ("#5a7a44", "#2e4a28"), 78)
    b += rect(40, 0, 220, 900, "#2e2018") + ell(150, 100, 300, 150, "#3a5a30") + ell(1450, 80, 320, 140, "#33482c") + rect(1380, 100, 160, 800, "#33261c")
    b += path("M640 500 L900 500 L1300 900 L260 900 Z", "#c4b088", e=op(.8))
    b += lavretsky(640, 900, 1.9, 1, arm=[(70, 40), (120, -10)], arm2=[(30, 40), (90, 80)]) + liza(1030, 900, 1.8, -1, arm=[(-4, 62), (14, 100)])
    return b


def garden_hands_seized():
    b = garden_alley("day", 79) + flowerbed(1300, 620, 340, 80)
    b += lavretsky(760, 880, 1.8, 1, arm=[(70, 60), (140, 90)], arm2=[(50, 70), (130, 100)]) + liza(1040, 880, 1.65, -1, tilt=2, arm=[(-30, 64), (-70, 98)], arm2=[(-24, 70), (-70, 104)])
    b += lenochka(1260, 900, 1.0, -1) + ada(1350, 900, 1.0, -1)
    return b


# ------------------------------------------------------------------ chapter XXX: the evening rooms
def lavretsky_lodging_mirror():
    b = wall("#6a5a44", "#5c4c38", "#2a1c12", 660) + rect(1150, 140, 360, 400, "#2a2c58") + window(1190, 160, 280, 340, NIGHTSKY, rain=False, curtain=None, garden=False, seed=81)
    b += mirror(520, 380, 280, 400) + rect(470, 580, 100, 140, "#3a2616") + g(table(0, 0, 340, 130, "#5a4a3a"), 820, 700, 1.0)
    b += candle(760, 692, 1.2) + glow(520, 380, 380, "#ffc873", .28)
    b += g(bed(0, 0, .7, "#4a5a60"), 1340, 820, 1.0)
    b += lavretsky(600, 900, 1.95, 1, arm=[(34, 50), (30, 100)], arm2=[(-30, 40), (-40, 100)], tilt=-4)
    return b


def drawing_room_piquet():
    b = drawing_room(True, 82) + glow(800, 600, 600, "#ffc873", .4)
    b += cardtable(800, 680, 440, 160) + lamp(800, 682, .85, "#e0a04a") + cards(660, 670, 5) + cards(900, 666, 4)
    b += marya(540, 880, 1.45, 1, sit=True, seat="#5a2e34", arm=[(30, 70), (70, 60)]) + panshin(1070, 880, 1.5, -1, sit=True, seat="#4a2e1c", arm=[(-24, 66), (-60, 56)])
    b += lavretsky(1380, 880, 1.6, -1, arm=[(12, 70), (8, 110)])
    return b


def marfa_room_cards():
    b = wall("#8a7a5e", "#7c6c50", "#3a251c", 650) + rect(0, 0, W, 6, "#3a2a1c")
    b += icon(250, 300, 1.8) + icon(380, 320, 1.4) + icon_lamp(300, 460, 1.3)
    b += rug(800, 840, 640, "#3a5a4a") + g(table(0, 0, 440, 160, "#d8c8a8"), 820, 640, 1.0) + lamp(820, 640, .8, "#c8603c") + cards(700, 650, 4)
    b += marfa(570, 880, 1.65, 1, sit=True, seat="#4a2e1c", arm=[(40, 60), (90, 50)]) + nastasya(1040, 880, 1.65, -1, sit=True, seat="#4a2e1c", arm=[(-24, 66), (-60, 56)])
    b += dog(380, 890, 1.1, 1) + g(rect(-60, -330, 120, 330, "#2a1c12") + rect(-48, -318, 96, 316, "#14100c"), 1470, 650, 1.0)
    b += lavretsky(1470, 900, 1.5, -1, arm=[(-10, 70), (0, 110)]) + liza(1290, 900, 1.35, -1, tilt=-3, arm=[(-4, 62), (6, 100)])
    return b


def liza_chair_edge():
    b = wall("#8a7a5e", "#7c6c50", "#3a251c", 650) + icon_lamp(1250, 340, 1.3) + icon(1250, 250, 1.6) + glow(480, 420, 500, "#ffc873", .3)
    b += g(table(0, 0, 360, 140, "#d8c8a8"), 1000, 650, 1.0) + lamp(1000, 650, .75, "#c8603c") + cards(900, 660, 3)
    b += marfa(1320, 900, 1.3, -1, sit=True, seat="#4a2e1c", arm=[(-20, 66), (-50, 56)]) + dog(1120, 900, .8, -1)
    b += liza(500, 900, 1.9, 1, sit=True, seat="#4a2e1c", tilt=-4, arm=[(4, 64), (26, 98)]) + lavretsky(880, 900, 1.7, -1, arm=[(-10, 70), (-6, 110)])
    return b


def piano_evening():
    b = drawing_room(True, 83) + glow(480, 500, 520, "#ffc873", .3)
    b += cardtable(1250, 700, 300, 120) + lamp(1250, 700, .6, "#e0a04a") + marya(1130, 860, 1.0, -1, sit=True, seat="#5a2e34", arm=[(-20, 60), (-40, 56)]) + panshin(1420, 860, 1.0, -1, sit=True, seat="#4a2e1c", arm=[(-20, 60), (-50, 54)])
    b += piano(820, 880, 1.45)
    b += liza(560, 900, 1.65, 1, sit=True, seat="#4a2e1c", tilt=-3, arm=[(50, 60), (120, 74)]) + lavretsky(330, 900, 1.8, 1, tilt=3, arm=[(8, 70), (14, 110)])
    return b


# ------------------------------------------------------------------ chapter XXXI
def lavretsky_thinks_night():
    b = wall("#4a4034", "#3e3428", "#241810", 680) + window(1020, 110, 360, 440, NIGHTSKY, rain=False, curtain="#3a3a4a", garden=False, seed=85)
    b += starsky(85, 40, 500).replace('<svg', '<svg') if False else ""
    b += moon(1280, 220, 40) + g(table(0, 0, 640, 150, "#5a4a3a"), 640, 700, 1.0) + candle(560, 700, 1.4) + books(780, 700, 3) + paper(900, 670, 120, 80, -6)
    b += glow(560, 500, 540, "#ffc873", .4)
    b += chair(420, 900, 1.8, "#4a2e1c")
    b += lavretsky(430, 900, 1.9, 1, sit=True, tilt=-6, arm=[(50, 90), (86, 40)], arm2=[(20, 80), (60, 130)])
    return b


def liza_evening_parting():
    b = drawing_room(True, 86) + glow(900, 500, 700, "#ffc873", .35)
    b += liza(560, 900, 1.9, 1, tilt=-4, arm=[(50, 60), (120, 72)], arm2=[(-2, 62), (4, 104)]) + lavretsky(1000, 900, 1.9, -1, tilt=4, arm=[(-30, 66), (-86, 78)])
    return b


def church_mass_light():
    b = vgrad(0, 0, W, H, "#4a4254", "#241c26") + rect(500, 80, 600, 460, "#c79a4a") + "".join(rect(520 + i * 98, 100, 78, 420, "#8a4a3a" if i % 2 else "#5a3a2a", 4) + circ(559 + i * 98, 240, 22, "#e4b89a") for i in range(6))
    b += rect(480, 60, 640, 30, "#e0b860") + rect(780, 20, 40, 60, "#e0b860") + path("M770 30 L800 -6 L830 30 Z", "#e0b860")
    b += "".join(rect(x, 0, 90, 900, "#4a3a44") for x in (60, 1450)) + rect(0, 0, W, 90, "#3a2e3a")
    for x, d in ((300, 0), (1280, 1)):
        b += path(f"M{x} 40 L{x+80} 40 L{x+420-d*900} 900 L{x+120-d*900} 900 Z", "#ffe8a8", e=op(.2))
    b += sunrays(3, 560, 100, 260, 780, o=.12, seed=3)
    b += rect(0, 700, W, 200, "#3a2a2a") + path("M0 700 L1600 700", "none", "#2a1c1c", 4)
    for i, x in enumerate((180, 380, 1220, 1420)):
        b += (peasantwoman if i % 2 else oldman)(x, 780 + (i % 2) * 40, 1.1, 1 if x < 800 else -1, tilt=6)
    for x in (260, 1340):
        b += kid(x, 820, 1.0, 1 if x < 800 else -1)
    b += liza(700, 900, 1.8, 1, tilt=8, arm=[(14, 70), (30, 40)]) + bonnet(700, 900, 1.73) + lavretsky(1000, 900, 1.9, 1, tilt=5, arm=[(10, 70), (16, 110)])
    return b


def church_porch_spring():
    b = sky("day") + clouds(88, 4) + hill(480, "#8aaa6a", 88, 20) + grass(520, ("#7aaa58", "#4a7a38"), 88)
    b += tree(150, 620, 520, seed=89, leaf=("#6a9a48", "#8ab458", "#5a8a3c")) + tree(1480, 640, 480, seed=90, leaf=("#6a9a48", "#8ab458", "#5a8a3c"))
    b += rect(520, 160, 500, 400, "#f1ece0") + path("M500 170 L770 60 L1040 170 Z", "#6a8a5a") + rect(740, -20, 60, 90, "#f1ece0") + circ(770, -30, 30, "#e0b860") + rect(660, 360, 220, 200, "#5a3a2a") + path("M660 360 Q770 280 880 360 Z", "#5a3a2a")
    b += rect(600, 560, 340, 22, "#cfc6b0") + rect(560, 582, 420, 22, "#bfb69e") + rect(520, 604, 500, 24, "#afa68e")
    b += rect(0, 640, W, 260, "#cdbf98") + path("M520 628 L1020 628 L1300 900 L260 900 Z", "#d8ccaa")
    b += peasantwoman(280, 860, 1.25, 1, dress="#b84a4a", arm=[(20, 60), (40, 40)]) + oldman(180, 900, 1.2, 1, coat="#6a5a48", tilt=8, arm=[(30, 70), (70, 60)]) + peasantwoman(1360, 880, 1.25, -1, dress="#3a7aa0") + peasantwoman(1480, 900, 1.2, -1, dress="#c0a040")
    b += liza(830, 880, 1.6, -1, arm=[(-20, 62), (-50, 88)]) + bonnet(830, 880, 1.54, -1) + lenochka(960, 880, 1.0, -1) + lavretsky(520, 900, 1.65, 1, arm=[(10, 70), (16, 110)])
    return b


# ------------------------------------------------------------------ chapter XXXII
def post_office_waiting():
    b = post_room(87) + rect(900, 300, 700, 24, "#3a2a1c") + "".join(rect(920 + i * 80, 180, 62, 110, "#8a6a3a", 3) for i in range(7))
    b += footman(1220, 700, 1.3, -1, coat="#4a4a50", arm=[(-20, 66), (-40, 56)])
    b += rect(700, 640, 760, 40, "#4a3420") + rect(700, 680, 760, 220, "#3a281a") + paper(980, 636, 100, 70, 8)
    b += lavretsky(560, 900, 1.9, 1, tilt=5, arm=[(70, 80), (140, 70)], arm2=[(60, 90), (100, 60)]) + paper(710, 700, 110, 80, -18) + paper(770, 640, 90, 60, 10)
    return b


def vespers_dining_room():
    b = wall("#9a8a68", "#8a7a58", "#3a251c", 680) + window(120, 140, 240, 320, ("#a89aa0", "#e8d0b8"), rain=False, curtain="#6a3040", seed=91) + rug(800, 840, 760, "#4a2a30")
    b += g(table(0, 0, 400, 150, "#f1ece0"), 800, 660, 1.0)
    b += candle(690, 650, 1.2) + candle(910, 650, 1.2) + icon(800, 600, 1.1) + icon(750, 612, .8) + icon(850, 612, .8) + glow(800, 520, 520, "#ffc873", .3)
    b += man(800, 700, 1.5, 1, coat="#d8b860", hair="#b8b4ac", style="bald", beard=("#b8b4ac", 50), wide=1.5, tall=.95, arm=[(20, 70), (50, 60)], arm2=[(-20, 70), (-50, 40)]) if False else ""
    b += man(800, 900, 1.6, -1, coat="#d8b860", hair="#b8b4ac", style="bald", wide=1.4, tall=.95, arm=[(-30, 60), (-60, 20)], arm2=[(-4, 70), (6, 110)])
    b += man(1150, 900, 1.4, -1, coat="#2a2a38", hair="#4a3a2a", style="long", arm=[(-10, 60), (-14, 100)])
    b += marya(380, 900, 1.3, 1, tilt=12, arm=[(20, 64), (40, 40)]) + nastasya(560, 900, 1.3, 1, tilt=14, arm=[(20, 64), (40, 40)]) + marfa(240, 900, 1.3, 1, tilt=12, arm=[(20, 64), (40, 40)])
    b += liza(1000, 900, 1.7, -1, tilt=-2, arm=[(-10, 64), (-18, 100)]) + lavretsky(1450, 900, 1.65, -1, tilt=4, arm=[(-8, 70), (-4, 110)])
    return b


def vespers_tea_priest():
    b = drawing_room(True, 92) + glow(700, 520, 600, "#ffc873", .3)
    b += g(table(0, 0, 420, 150, "#f1ece0"), 740, 690, 1.0) + samovar(850, 688, .9) + cup(640, 672, 1.2) + cup(720, 676, 1.0) + plate(790, 690, "#b8602c", .9)
    b += man(540, 900, 1.7, 1, sit=True, seat="#5a2e34", coat="#2a2a38", hair="#b8b4ac", style="bald", wide=1.5, tall=.98, arm=[(30, 80), (60, 70)], arm2=[(40, 50), (30, -10)])
    b += marya(1000, 900, 1.5, -1, sit=True, seat="#5a2e34", arm=[(-20, 64), (-50, 56)]) + gedeon(1380, 900, 1.5, -1, arm=[(-20, 66), (-30, 70)])
    b += liza(1210, 900, 1.5, -1, sit=True, seat="#4a2e1c", tilt=4, arm=[(0, 60), (14, 98)]) + lavretsky(210, 900, 1.7, 1, arm=[(10, 70), (16, 110)])
    return b


def liza_deep_look():
    b = drawing_room(True, 93) + glow(1250, 430, 520, "#ffc873", .4)
    b += gedeon(360, 900, 2.0, 1, arm=[(80, 40), (150, 10)], arm2=[(30, 70), (40, 110)]) + lavretsky(760, 900, 2.0, 1, tilt=6, arm=[(10, 70), (16, 112)])
    b += liza(1300, 880, 1.55, -1, sit=True, seat="#4a2e1c", arm=[(-6, 60), (4, 98)])
    return b


# ------------------------------------------------------------------ chapter XXXIII
def summer_evening_debate():
    b = wall("#9a8e70", "#8a7e60", "#3a251c", 660) + rug(800, 850, 800, "#5a2a3c")
    for wx in (110, 560, 1010):
        b += window(wx, 90, 280, 380, ("#5a6aa8", "#f0a890", "#f8dcb0"), rain=False, curtain="#6a3040", seed=94 + wx // 100, garden=True)
        b += circ(wx + 100, 190, 2.5, "#fff", op(.9)) + circ(wx + 190, 150, 2.5, "#fff", op(.9))
    b += glow(800, 480, 700, "#ffc873", .25) + sofa(1330, 800, 340, "#5a2e34") + g(table(0, 0, 240, 100, "#7a5a3a"), 1300, 700, 1.0)
    b += g(table(0, 0, 260, 110, "#d8c8a8"), 220, 760, 1.0) + lamp(220, 760, .6, "#c8603c") + marfa(130, 900, 1.2, 1, sit=True, seat="#4a2e1c", arm=[(30, 60), (70, 50)]) + nastasya(340, 900, 1.2, -1, sit=True, seat="#4a2e1c", arm=[(-20, 60), (-50, 50)])
    b += marya(1280, 880, 1.45, -1, arm=[(-16, 66), (-30, 52)]) if False else ""
    b += marya(1330, 900, 1.5, -1, sit=True, seat="#5a2e34", arm=[(-20, 64), (-40, 50)])
    b += panshin(780, 900, 1.8, 1, arm=[(60, 40), (110, -10)], arm2=[(-10, 70), (0, 110)]) + lavretsky(1060, 900, 1.8, -1, arm=[(-30, 60), (-40, 80)])
    b += liza(610, 900, 1.5, 1, tilt=-3, arm=[(8, 62), (18, 100)])
    return b


def panshin_vexed():
    b = wall("#9a8e70", "#8a7e60", "#3a251c", 660) + window(1060, 100, 320, 400, ("#5a6aa8", "#f0a890", "#f8dcb0"), rain=False, curtain="#6a3040", seed=95) + rug(700, 850, 700, "#5a2a3c") + glow(700, 450, 600, "#ffc873", .25)
    b += panshin(520, 900, 2.0, 1, tilt=-4, arm=[(70, 50), (130, 20)], arm2=[(-14, 70), (-10, 112)]) + lavretsky(980, 900, 2.0, -1, arm=[(-12, 70), (-6, 112)])
    b += marya(1420, 900, 1.2, -1, sit=True, seat="#5a2e34", arm=[(-20, 64), (-34, 50)])
    return b


def beside_marfa_cards():
    b = wall("#8a7a5e", "#7c6c50", "#3a251c", 650) + window(1040, 100, 340, 400, ("#4a5a9a", "#e8a89a", "#f6d8b0"), rain=False, curtain="#6a3040", seed=96)
    b += path("M1200 460 C1260 440 1330 420 1390 440", "none", "#2e2018", 8) + ell(1330, 428, 22, 12, "#6a4a30") + circ(1350, 420, 8, "#6a4a30")
    b += g(table(0, 0, 460, 160, "#d8c8a8"), 600, 650, 1.0) + lamp(600, 650, .85, "#c8603c") + cards(480, 660, 4)
    b += marfa(430, 900, 1.7, 1, sit=True, seat="#4a2e1c", arm=[(80, 40), (150, -6)])
    b += lavretsky(800, 900, 1.8, -1, sit=True, seat="#4a2e1c", tilt=4, arm=[(-20, 70), (-40, 60)])
    b += liza(1010, 900, 1.6, -1, sit=True, seat="#4a2e1c", tilt=3, arm=[(-6, 60), (4, 98)])
    b += cardtable(1380, 840, 240, 90) + panshin(1500, 900, .9, -1, sit=True, seat="#4a2e1c")
    return b


# ------------------------------------------------------------------ chapter XXXIV
def nightingale_quiet_hearts():
    b = drawing_room(True, 97)
    b += window(1000, 120, 360, 420, NIGHTSKY, rain=False, curtain="#6a3040", garden=False, seed=98) + moon(1240, 240, 34)
    b += path("M1040 440 C1120 400 1200 420 1320 380", "none", "#2e2018", 8) + ell(1240, 376, 22, 12, "#a08a68") + circ(1262, 366, 8, "#a08a68") + path("M1262 366 l16 4 l-16 2 Z", "#d09a3a")
    b += glow(600, 560, 560, "#ffc873", .4) + sofa(640, 880, 520, "#5a2e34")
    b += liza(560, 900, 1.9, 1, sit=True, tilt=-2, arm=[(4, 64), (22, 100)]) if False else ""
    b += lavretsky(520, 840, 1.9, 1, sit=True, tilt=-3, arm=[(10, 80), (40, 110)])
    b += liza(800, 840, 1.8, -1, sit=True, tilt=3, arm=[(-4, 62), (4, 98)])
    b += g(table(0, 0, 260, 100, "#d8c8a8"), 1380, 780, 1.0) + candle(1380, 780, 1.3) + marfa(1500, 900, 1.2, -1, sit=True, seat="#4a2e1c", arm=[(-20, 60), (-40, 50)])
    return b


def night_field_gate():
    b = starsky(99, 120, 560, "#0a0e2a", "#2a2c58") + moon(1300, 150, 36, .9) + hill(520, "#1e2a2a", 99, 18) + vgrad(0, 540, W, 360, "#2a3a34", "#121c18")
    b += tufts(100, 560, 900, 90, "#5a7a64") + "".join(circ(x, y, 2.2, "#cfe8f0", op(.7)) for x, y in [(R(5).uniform(0, W), R(6).uniform(580, 900)) for _ in range(0)])
    r = R(101)
    b += "".join(circ(r.uniform(0, W), r.uniform(580, 890), 2.2, "#cfe8f0", op(f"{r.uniform(.3, .8):.2f}")) for _ in range(90))
    b += path("M1200 900 C900 800 760 700 640 620 C600 590 590 580 600 570 L690 570 C700 590 740 640 900 740 C1000 800 1120 860 1300 900 Z", "#6a6a5a", e=op(.75))
    b += fence(60, 760, 600, "#4a3a2a") + g(rect(-20, -84, 12, 84, "#3a2a1c") + rect(30, -84, 12, 84, "#3a2a1c") + rect(-20, -90, 62, 8, "#3a2a1c") + path("M-10 -80 L28 -10", "none", "#4a3a2a", 6), 640, 640, 1.2)
    b += tree(160, 580, 360, seed=102, leaf=("#1e3a2a", "#2a4a34", "#16301f")) + tree(1500, 600, 400, seed=103, leaf=("#1e3a2a", "#2a4a34", "#16301f"))
    b += lavretsky(1040, 820, 1.25, -1, arm=[(-10, 70), (-4, 110)])
    return b


def garden_bench_midnight():
    b = starsky(104, 70, 440, "#080a22", "#22244a") + hill(430, "#14201c", 104, 20) + vgrad(0, 440, W, 460, "#1a2a24", "#0a120e")
    b += rect(980, 160, 560, 360, "#2a2a3a") + path("M960 170 L1260 70 L1560 170 Z", "#1a1a26") + rect(1020, 230, 70, 100, "#ffc873") + glow(1055, 280, 220, "#ffc873", .5) + rect(1380, 230, 70, 100, "#ff6a40", 0, op(.8)) + glow(1415, 280, 160, "#ff6a40", .35)
    b += line(1055, 230, 1055, 330, "#2a2a3a", 4) + line(1415, 230, 1415, 330, "#2a2a3a", 4) + rect(1040, 520, 400, 10, "#22222e")
    b += tree(120, 700, 600, seed=105, leaf=("#16301f", "#1e3a2a", "#102518")) + tree(520, 600, 420, seed=106, leaf=("#16301f", "#1e3a2a", "#102518"))
    b += bush(760, 760, 480, 300, ("#1e3a28", "#2a4a34", "#16301f"), 107)
    b += rect(640, 740, 360, 20, "#3a2a1c") + rect(640, 690, 360, 12, "#3a2a1c") + rect(660, 760, 14, 80, "#3a2a1c") + rect(960, 760, 14, 80, "#3a2a1c") + rect(640, 650, 14, 100, "#3a2a1c") + rect(960, 650, 14, 100, "#3a2a1c")
    b += lavretsky(800, 760, 1.35, 1, sit=True, coat="#2e382c", arm=[(40, 80), (60, 70)]) if False else ""
    b += lavretsky(780, 855, 1.35, 1, sit=True, coat="#2e382c", arm=[(10, 80), (50, 70)])
    b += glow(1055, 280, 300, "#ffc873", .15)
    return b


def liza_white_doorway():
    b = starsky(108, 60, 380, "#080a22", "#22244a") + vgrad(0, 380, W, 520, "#1a2a24", "#0a120e")
    b += rect(560, 0, 900, 880, "#2e2e40") + rect(600, 130, 360, 740, "#14121a") + glow(780, 460, 560, "#ffc873", .55) + rect(620, 150, 320, 720, "#2a2230", e=op(.6))
    b += rect(560, 760, 900, 40, "#3a3a4a") + rect(540, 800, 940, 40, "#464658") + rect(500, 840, 1000, 60, "#50505e")
    b += "".join(rect(x, 100, 40, 700, "#d8d4e0", 0, op(.8)) for x in (1060, 1260, 1440))
    b += tree(90, 900, 820, seed=109, leaf=("#16301f", "#1e3a2a", "#102518")) + tree(1520, 900, 760, seed=110, leaf=("#16301f", "#1e3a2a", "#102518"))
    b += liza(780, 820, 2.1, 1, dress="#f1ecf0", hair="#2e1c12", style="long", arm=[(10, 70), (50, 80)]) + g(rect(-5, -40, 10, 40, "#f4efe2") + path("M0 -66 C12 -50 8 -42 0 -40 C-8 -42 -10 -52 0 -66 Z", "#ffd04a"), 885, 500, 1.2).replace('<g','<g',1) + glow(888, 452, 140, "#ffd27a", .7)
    b += lavretsky(300, 900, 1.75, 1, coat="#2e382c", arm=[(40, 66), (80, 60)])
    return b


def garden_bench_love():
    b = starsky(111, 140, 440, "#080a22", "#22244a") + moon(1250, 140, 38, .9) + hill(430, "#14201c", 111, 20) + vgrad(0, 440, W, 460, "#1a2a24", "#0a120e")
    b += tree(120, 800, 700, seed=112, leaf=("#16301f", "#1e3a2a", "#102518")) + tree(1500, 780, 660, seed=113, leaf=("#16301f", "#1e3a2a", "#102518")) + bush(800, 600, 900, 280, ("#1e3a28", "#2a4a34", "#16301f"), 114)
    b += glow(800, 560, 500, "#bcc8f0", .16)
    b += rect(560, 700, 520, 22, "#3a2a1c") + rect(560, 610, 520, 12, "#3a2a1c") + rect(580, 722, 16, 160, "#3a2a1c") + rect(1040, 722, 16, 160, "#3a2a1c") + rect(560, 570, 16, 140, "#3a2a1c") + rect(1040, 570, 16, 140, "#3a2a1c")
    b += liza(840, 700, 1.7, -1, sit=True, dress="#aaa6c0", tilt=6, arm=[(-4, 40), (-10, 18)], arm2=[(-8, 44), (-14, 20)]) if False else ""
    b += liza(900, 880, 1.7, -1, sit=True, tilt=6, arm=[(-4, 40), (-10, 14)], arm2=[(-8, 46), (-16, 20)])
    b += lavretsky(560, 900, 1.6, 1, coat="#2e382c", tall=.72, tilt=-6, arm=[(30, 56), (70, 20)], arm2=[(30, 62), (70, 34)])
    return b


def night_street_lemm_window():
    b = starsky(115, 80, 400, "#080a22", "#22244a") + moon(300, 130, 30, .8) + vgrad(0, 640, W, 260, "#2a2a34", "#14141c")
    b += rect(0, 400, 520, 260, "#2a2a3a") + rect(1180, 380, 420, 280, "#2e2e3e") + path("M0 400 L260 320 L520 400 Z", "#1a1a26") + path("M1160 380 L1380 300 L1600 380 Z", "#1a1a26")
    b += rect(560, 220, 560, 440, "#4a4440") + path("M530 230 L840 110 L1150 230 Z", "#2a2220") + rect(790, 90, 40, 60, "#3a3430")
    b += rect(620, 300, 160, 180, "#ffc873") + rect(860, 300, 160, 180, "#ffc873") + glow(700, 400, 360, "#ffc873", .5) + glow(940, 400, 360, "#ffc873", .4)
    b += line(700, 300, 700, 480, "#4a4440", 6) + line(940, 300, 940, 480, "#4a4440", 6) + rect(600, 478, 200, 14, "#3a3430") + rect(840, 478, 200, 14, "#3a3430")
    b += rect(780, 540, 80, 120, "#2a2220") + rect(560, 650, 560, 14, "#6a6460")
    b += lemm(940, 560, 1.3, 1, coat="#ece4d4", hair="#9a9a96", tilt=-8, arm=[(20, 70), (50, 56)]) + rect(840, 480, 200, 20, "#3a3430") + rect(840, 500, 200, 150, "#4a4440")
    b += lavretsky(430, 900, 1.8, 1, coat="#2e382c", tilt=-6, arm=[(10, 70), (16, 110)])
    b += rect(520, 650, 700, 16, "#6a6460", e=op(.0))
    return b


def lemm_room_moonlight():
    b = wall("#4a4238", "#3e362c", "#241810", 680) + window(1060, 100, 340, 430, ("#1a1e48", "#4a4a78"), rain=False, curtain=None, garden=False, seed=116) + moon(1260, 360, 50) + glow(1230, 320, 460, "#d8e0f8", .25)
    b += piano(520, 880, 1.7) + candle(700, 530, 1.1) + glow(700, 460, 380, "#ffc873", .3)
    b += lemm(300, 900, 1.9, 1, sit=True, seat="#4a2e1c", tilt=-8, arm=[(60, 60), (130, 80)], arm2=[(50, 70), (120, 94)])
    b += lavretsky(1080, 900, 1.9, -1, coat="#2e382c", arm=[(-30, 70), (-50, 40)])
    return b


def two_wakeful_night():
    b = rect(0, 0, 800, H, "#3a3028") + rect(800, 0, 800, H, "#3a3040") + vgrad(0, 640, W, 260, "#2a1c14", "#140e0c") + rect(790, 0, 20, H, "#14100c")
    b += window(110, 120, 220, 300, NIGHTSKY, rain=False, curtain=None, garden=False, seed=117) + moon(220, 220, 26) + candle(560, 560, 1.4) + g(table(0, 0, 200, 100, "#5a4a3a"), 560, 590, 1.0)
    b += bed(430, 880, 1.15, "#4a5a60") + lavretsky(410, 880, 1.7, 1, sit=True, coat="#e8e0d0", tilt=-6, arm=[(30, 90), (50, 60)], arm2=[(10, 80), (40, 120)]) if False else ""
    b += bed(400, 860, 1.2, "#4a5a60") + lavretsky(480, 800, 1.5, -1, sit=True, coat="#e8e0d0", trousers="#c8c0b0", tilt=-6, arm=[(10, 80), (30, 60)])
    b += icon(1180, 280, 2.4) + icon_lamp(1180, 480, 1.4) + glow(1200, 520, 600, "#ffc873", .3)
    b += candle(1380, 700, 1.1) + g(table(0, 0, 160, 80, "#6a5a4a"), 1380, 720, 1.0)
    b += liza(1030, 900, 1.8, 1, sit=True, dress="#f1ecf0", hair="#2e1c12", style="long", tilt=-4, arm=[(30, 50), (60, 20)], arm2=[(26, 56), (58, 26)])
    return b


PICS = {
    "06_garden_avenue_day": garden_avenue_day,
    "06_garden_liza_reproach": garden_liza_reproach,
    "06_garden_hands_clasped": garden_hands_clasped,
    "06_garden_flowerbed_confession": garden_flowerbed_confession,
    "06_garden_plea": garden_plea,
    "06_garden_hands_seized": garden_hands_seized,
    "06_lavretsky_lodging_mirror": lavretsky_lodging_mirror,
    "06_drawing_room_piquet": drawing_room_piquet,
    "06_marfa_room_cards": marfa_room_cards,
    "06_liza_chair_edge": liza_chair_edge,
    "06_piano_evening": piano_evening,
    "06_lavretsky_thinks_night": lavretsky_thinks_night,
    "06_liza_evening_parting": liza_evening_parting,
    "06_church_mass_light": church_mass_light,
    "06_church_porch_spring": church_porch_spring,
    "06_post_office_waiting": post_office_waiting,
    "06_vespers_dining_room": vespers_dining_room,
    "06_vespers_tea_priest": vespers_tea_priest,
    "06_liza_deep_look": liza_deep_look,
    "06_summer_evening_debate": summer_evening_debate,
    "06_panshin_vexed": panshin_vexed,
    "06_beside_marfa_cards": beside_marfa_cards,
    "06_nightingale_quiet_hearts": nightingale_quiet_hearts,
    "06_night_field_gate": night_field_gate,
    "06_garden_bench_midnight": garden_bench_midnight,
    "06_liza_white_doorway": liza_white_doorway,
    "06_garden_bench_love": garden_bench_love,
    "06_night_street_lemm_window": night_street_lemm_window,
    "06_lemm_room_moonlight": lemm_room_moonlight,
    "06_two_wakeful_night": two_wakeful_night,
}

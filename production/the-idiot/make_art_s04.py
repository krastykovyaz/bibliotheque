#!/usr/bin/env python3
"""The Idiot, segment 04 (2.IV - 2.IX): Rogozhin's house, the staircase, Lebedev's dacha at Pavlovsk, the Poor Knight, the young men."""
import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *


def sky_garden(x, y, w, h, top, bot, seed=3, leaf=("#3f5a34", "#4e6a3a", "#33482c")):
    b = vgrad(x, y, w, h, top, bot)
    for i, tx in enumerate(range(x + 40, x + w, 170)):
        b += tree(tx, y + h, h * .8 + (i % 3) * 20, "#2e2018", leaf, seed + i)
    return b


# ---------------------------------------------------------------- 1. Holbein's picture over the door
def holbein_hall():
    b = rect(0, 0, W, 640, "#3a3126") + "".join(rect(x, 0, 10, 640, "#2c241c", 0, op(.5)) for x in range(40, W, 110))
    b += rect(0, 600, W, 40, "#2a2018") + vgrad(0, 640, W, 260, "#4a3220", "#140c0a")
    b += "".join(line(800 + (x - 800) * .5, 640, x, H, "#000", 3, op(.3)) for x in range(-600, 2300, 150))
    # the door below the picture, dark
    b += rect(640, 300, 320, 340, "#1c1410", 6) + rect(660, 320, 130, 150, "#241a14") + rect(810, 320, 130, 150, "#241a14") + circ(930, 480, 9, GOLD)
    b += rect(620, 286, 360, 18, "#2e2218", 3)
    # the long narrow picture: a pale body laid out, in a dark frame (shown only as shapes)
    b += rect(470, 150, 660, 130, "#2a1c12", 6) + rect(484, 162, 632, 106, "#3c4638")
    b += path("M500 232 C580 208 660 214 760 224 C860 232 960 214 1090 220 L1090 256 L500 256 Z", "#9aa38a") + ell(560, 226, 34, 20, "#b7bda4")
    b += path("M500 256 L1100 256 L1100 262 L500 262 Z", "#1c1410", 0, 0, op(.5)) + rect(484, 162, 632, 106, "#14100a", 0, op(.28))
    # portraits of bishops and dim landscapes
    for x in (90, 250, 1260, 1420):
        b += rect(x, 190, 110, 150, "#2a1c12", 4) + rect(x + 10, 200, 90, 130, "#4a4034") + ell(x + 55, 250, 20, 24, "#b8a58a") + path(f"M{x+20} 330 L{x+30} 280 L{x+80} 280 L{x+90} 330 Z", "#1c1814")
    b += rect(1240, 380, 180, 30, "#2a1c12") + rect(1250, 410, 12, 100, "#2a1c12") + rect(1400, 410, 12, 100, "#2a1c12")
    b += glow(300, 360, 360, "#9aa0a8", .22) + glow(800, 210, 380, "#b8b8a0", .25)
    b += myshkin_town(560, 840, 1.55, 1, arm=[(24, 70), (50, 30)]) + rogozhin(1000, 850, 1.6, -1, arm=[(-14, 70), (-34, 110)])
    return b


# ---------------------------------------------------------------- 2. the exchange of crosses, the old mother's blessing
def crosses():
    b = wall("#4a3426", "#3a281c", "#2e1c14", 640)
    b += rect(0, 0, W, 640, "#000", 0, op(.18))
    # the icon corner with the red lamp
    b += rect(1160, 130, 300, 360, "#2a1a12", 6) + rect(1180, 150, 260, 320, "#6a4a2a") + ell(1310, 270, 70, 90, "#c8a15a") + ell(1310, 230, 30, 34, "#e4b89a") + path("M1240 330 Q1310 280 1380 330 L1390 450 L1230 450 Z", "#7a2a2a")
    b += rect(1160, 124, 300, 12, GOLD, 3) + path("M1310 130 L1310 60", "none", "#8a6a30", 3) + ell(1310, 120, 14, 6, "#8a6a30")
    b += glow(1310, 150, 240, "#ff5a3a", .55) + circ(1310, 106, 8, "#ff7a50") + glow(1310, 106, 60, "#ffb070", .8)
    b += rect(250, 190, 150, 250, "#2e2018", 6) + rect(264, 204, 122, 222, "#4a3a2c") + glow(325, 320, 150, "#d0a060", .15)
    b += rug(760, 760, 560, "#4a1e22")
    b += woman(700, 800, 2.0, 1, dress="#1e1e26", hair="#d8d4cc", style="scarf", sit=True, seat="#5a3420", wide=1.0, arm=[(40, 50), (80, 60)], arm2=[(30, 56), (70, 70)], collar="#b8b0a0")
    b += rogozhin(400, 880, 1.75, 1, tilt=10, arm=[(70, 54), (150, 0)])
    b += myshkin_town(1060, 880, 1.8, -1, arm=[(-10, 70), (-14, 100)])
    b += rect(1090, 700, 110, 14, "#2a1a14", 4) + rect(1060, 714, 10, 90, "#2a1a14")
    return b


# ---------------------------------------------------------------- 3. the eyes in the niche on the dark stairs
def eyes_in_niche():
    b = rect(0, 0, W, H, "#2a2824")
    b += vgrad(0, 0, W, H, "#3a3630", "#1a1816")
    # landing window, grey day light
    b += rect(1050, 90, 220, 330, "#14110e", 4) + vgrad(1064, 104, 192, 302, "#c4cbd0", "#8a929a") + line(1160, 104, 1160, 406, "#14110e", 8) + line(1064, 220, 1256, 220, "#14110e", 8)
    b += glow(1160, 270, 420, "#cfd6dc", .22)
    # brick-like wall stains
    for x in range(0, W, 120):
        b += rect(x, 0, 6, H, "#000", 0, op(.12))
    # the stair flight: steps going up to the right
    for i in range(11):
        x = 80 + i * 118
        y = 820 - i * 52
        b += rect(x, y, 130, 22, "#6a645a") + rect(x, y + 22, 130, 52, "#3e3a34") + rect(x, y, 130, 5, "#8a8478")
    b += path("M60 830 L1360 210", "none", "#1c1814", 14, op(.6))
    # the niche (arched) in the wall, a man's dark figure in it
    b += path("M300 520 L300 300 Q300 200 390 200 Q480 200 480 300 L480 520 Z", "#0e0b0a")
    b += path("M300 520 L300 300 Q300 200 390 200 Q480 200 480 300", "none", "#5a5248", 10)
    b += path("M345 520 L345 380 Q345 330 390 330 Q435 330 435 380 L435 520 Z", "#1c1514") + ell(390, 305, 30, 36, "#241a18")
    b += circ(378, 302, 4, "#f4f0e0") + circ(404, 302, 4, "#f4f0e0") + glow(391, 302, 36, "#ffe8b0", .5)
    b += path("M430 440 L470 384", "none", "#dfe3e8", 4) + glow(450, 412, 30, "#ffffff", .5)
    # the prince climbing, from the front-left, small and lit by the window
    b += myshkin_town(640, 780, 1.45, 1, arm=[(10, 60), (12, 100)])
    b += glow(520, 600, 240, "#d8d4c0", .1)
    return b


# ---------------------------------------------------------------- terrace pieces
def dacha_terrace(sunset=False):
    top, bot = (("#e9a67a", "#f4d49a") if sunset else ("#a9c8dc", "#e8efe6"))
    b = sky_garden(0, 0, W, 560, top, bot, 8, ("#4a6a3a", "#5a7a42", "#3a5530") if not sunset else ("#4a5a30", "#5a6a38", "#3a4a28"))
    b += rect(0, 540, W, 40, "#4a6038") + tufts(4, 545, 580, 30, "#2e4425")
    # the house wall with a door at the right and a window
    b += rect(1040, 0, 560, 600, "#d9c79a") + "".join(rect(1040, y, 560, 6, "#c4b284") for y in range(30, 600, 46))
    b += rect(1100, 130, 190, 280, "#2a1a14", 4) + vgrad(1112, 142, 166, 256, "#2a2824", "#403a34") + line(1195, 142, 1195, 398, "#2a1a14", 8)
    b += rect(1380, 150, 150, 420, "#4a3024", 6) + rect(1396, 166, 118, 180, "#5a3c2c") + rect(1396, 366, 118, 184, "#5a3c2c")
    # floorboards and a railing
    b += vgrad(0, 580, W, 320, "#b48a58", "#6a4a2c") + "".join(line(0, y, W, y, "#5a3c20", 3, op(.45)) for y in (640, 710, 790, 880))
    b += rect(0, 560, W, 14, "#8a6a40") + "".join(rect(x, 520, 14, 60, "#a07a4a") for x in range(20, 1040, 70)) + rect(0, 514, 1040, 12, "#c09a62")
    b += rect(0, 574, W, 26, "#000", 0, op(.12))
    return b


def lebedev_terrace():
    b = dacha_terrace()
    b += table(900, 700, 300, 150, "#efe8d4") + samovar(900, 690, .9) + cup(790, 700) + cup(1010, 702)
    b += lizaveta(300, 880, 1.7, 1, arm=[(20, 60), (50, 50)]) + epanchin(110, 850, 1.5, 1, arm=[(18, 62), (30, 110)])
    b += aglaya(560, 880, 1.6, 1, arm=[(10, 60), (20, 110)]) + alexandra(700, 830, 1.45, 1) + adelaida(450, 800, 1.35, 1)
    b += myshkin_town(1150, 880, 1.8, -1, arm=[(-10, 70), (-24, 100)]) + lebedev(800, 800, 1.3, 1, tilt=8, arm=[(24, 54), (40, 20)])
    b += prince_s(1260, 840, 1.65, -1)
    return b


def poor_knight():
    b = dacha_terrace(True)
    b += glow(1000, 300, 600, "#ffcf8a", .35)
    b += aglaya(760, 890, 2.3, 1, arm=[(16, 52), (30, 10)], arm2=[(10, 56), (-8, 100)])
    # a battered book on the table at the left
    b += table(290, 720, 250, 140, "#e8dcc0") + rect(220, 700, 70, 14, "#7a2a2a", 2) + rect(224, 692, 62, 10, "#efe6d2", 2)
    b += lizaveta(120, 880, 1.7, 1, sit=True, seat="#5a3420")
    b += alexandra(1180, 840, 1.55, -1) + adelaida(1320, 850, 1.5, -1) + prince_s(1450, 860, 1.6, -1) + myshkin_town(1050, 890, 1.75, -1, arm=[(-8, 70), (-12, 108)])
    b += epanchin(480, 870, 1.6, 1, arm=[(18, 62), (26, 110)])
    return b


# ---------------------------------------------------------------- 6. the young men come in
def nihilists_arrive():
    b = wall("#c9b88c", "#b8a578", "#5a3a28", 650)
    b += window(110, 130, 250, 340, ("#3a4a6a", "#d49a6a"), rain=False, garden=True, curtain="#6a3a3a")
    b += rect(1000, 90, 340, 520, "#1c1410", 4) + vgrad(1012, 102, 316, 496, "#e0a070", "#4a5a78") + tree(1100, 600, 360, "#2e2018", ("#3f5a34", "#4e6a3a"), 5) + tree(1260, 600, 300, "#2e2018", ("#3f5a34", "#4e6a3a"), 7)
    b += rect(990, 80, 360, 14, GOLD, 4) + rug(760, 790, 640, "#5a2a2a")
    b += table(420, 700, 300, 150, "#e9e2d0") + lamp(420, 690, .9, "#c8603c")
    b += lizaveta(250, 880, 1.7, 1, sit=True, seat="#5a3420") + aglaya(580, 860, 1.65, 1)
    b += myshkin_town(780, 890, 1.85, 1, arm=[(30, 56), (64, 30)])
    b += burdovsky(1020, 880, 1.7, -1, arm=[(-10, 60), (-14, 104)]) + keller(1230, 900, 1.8, -1) + gentleman(1380, 860, 1.5, -1, coat="#4a4a3a") + gentleman(1510, 850, 1.45, -1, coat="#3a3a4c")
    b += ippolit(1130, 800, 1.35, -1, arm=[(-10, 60), (-14, 100)])
    return b


# ---------------------------------------------------------------- 7. the Pavlishchev affair: the prince explains
def pavlishchev():
    b = wall("#b49a78", "#a28666", "#4a3022", 650)
    b += window(1180, 140, 260, 340, ("#243658", "#46547a"), rain=False, garden=False, curtain="#4a2a3a")
    b += rect(1240, 160, 20, 20, "#fff0c0", 0, op(.9))
    b += glow(560, 440, 560, "#ffc873", .3) + rug(740, 800, 700, "#4a2630")
    b += table(620, 650, 460, 190, "#d8cfb8") + lamp(620, 650, 1.1, "#c8603c") + rect(740, 628, 110, 8, "#f4f0e0") + rect(752, 620, 80, 8, "#e0dccc")
    b += myshkin_town(430, 880, 1.9, 1, arm=[(34, 54), (84, 24)], arm2=[(30, 70), (62, 104)])
    b += burdovsky(930, 880, 1.7, -1, sit=True, seat="#3a2a20", arm=[(-10, 70), (-10, 110)])
    b += ippolit(1100, 870, 1.55, -1, sit=True, seat="#3a2a20")
    b += keller(1330, 900, 1.8, -1) + lebedev(240, 860, 1.5, 1, tilt=8, arm=[(20, 56), (40, 20)])
    b += lizaveta(1480, 880, 1.6, -1) + kolya(780, 900, 1.6, -1, arm=[(-20, 60), (-52, 54)]) + ganya(130, 900, 1.6, 1)
    return b


# ---------------------------------------------------------------- 8. uproar at the end of the evening
def terrace_uproar():
    b = vgrad(0, 0, W, 620, "#1a2036", "#3a3a58")
    b += rect(0, 0, W, 590, "#000", 0, op(.1)) + "".join(circ(x, y, 3, "#ffffffb0") for x, y in ((120, 60), (400, 130), (700, 40), (1200, 80), (1480, 150)))
    b += tree(1500, 600, 460, "#1e2418", ("#2a3a28", "#33482c"), 4) + tree(90, 600, 380, "#1e2418", ("#2a3a28", "#33482c"), 6)
    b += vgrad(0, 590, W, 310, "#6a4a30", "#2a1a12") + "".join(line(0, y, W, y, "#1a0e08", 3, op(.4)) for y in (660, 740, 830))
    b += rect(0, 540, W, 16, "#7a5a38") + "".join(rect(x, 500, 12, 48, "#6a4c30") for x in range(30, W, 80))
    b += lamp(800, 700, 1.2, "#c8603c") + table(800, 700, 380, 170, "#e0d6bc") + cup(690, 704)
    b += glow(800, 520, 650, "#ffc873", .4)
    b += lizaveta(430, 880, 2.0, 1, arm=[(40, 20), (70, -20)], arm2=[(20, 70), (10, 100)], tilt=-6)
    b += epanchin(270, 860, 1.7, 1, arm=[(30, 40), (60, 60)]) + aglaya(620, 880, 1.8, 1, arm=[(14, 60), (20, 108)], tilt=4)
    b += ippolit(1030, 850, 1.7, -1, sit=True, seat="#3a2a20", arm=[(-8, 60), (-10, 100)])
    b += myshkin_town(1250, 880, 1.8, -1, arm=[(-18, 60), (-26, 98)]) + ganya(1430, 880, 1.7, -1, arm=[(-18, 60), (-36, 96)])
    b += lebedev(1500, 880, 1.45, -1, tilt=6, arm=[(-10, 56), (-20, 30)])
    return b


ITEMS = [
    dict(name="s04_holbein_hall", fn=holbein_hall, part="2.IV", para=1, alt="In Rogozhin's dim hall the prince and Rogozhin stand below a long dark picture of a dead Christ over a door.",
         focus=[[0.5, 0.5], [0.5, 0.25], [0.35, 0.8]], fx=None, fig=dict(caption="The Holbein over the door", caption_ru="Гольбейн над дверью"), art_part=False),
    dict(name="s04_crosses", fn=crosses, part="2.IV", para=31, alt="Rogozhin bends to kiss his old mother's hand beside the icon lamp while the prince waits, after their exchange of crosses.",
         focus=[[0.5, 0.6], [0.37, 0.7], [0.82, 0.4]], fx="flicker", fig=dict(caption="The exchange of crosses", caption_ru="Обмен крестами"), art_part=False),
    dict(name="s04_eyes_in_niche", fn=eyes_in_niche, part="2.V", para=21, alt="On a dark stair a pair of eyes and a pale glint of a blade show in a wall niche above the prince.",
         focus=[[0.5, 0.5], [0.25, 0.45], [0.32, 0.85]], fx=None, fig=dict(caption="The eyes in the niche", caption_ru="Глаза в нише"), art_part=False),
    dict(name="s04_lebedev_terrace", fn=lebedev_terrace, part="2.VI", para=45, alt="At Lebedev's dacha in Pavlovsk the Epanchin family sits with the prince on a sunny terrace with a samovar.",
         focus=[[0.5, 0.6], [0.25, 0.6], [0.72, 0.62]], fx=None, fig=dict(caption="The Epanchins at the dacha", caption_ru="Епанчины на даче"), art_part=False),
    dict(name="s04_poor_knight", fn=poor_knight, part="2.VII", para=3, alt="In the evening light Aglaya recites the poem of the Poor Knight on the terrace while the family listens.",
         focus=[[0.5, 0.55], [0.48, 0.45], [0.8, 0.75]], fx=None, fig=dict(caption="The Poor Knight", caption_ru="Бедный рыцарь"), art_part=False),
    dict(name="s04_nihilists_arrive", fn=nihilists_arrive, part="2.VII", para=89, alt="The young men of the Pavlishchev claim file into the dacha room towards the prince and the ladies in the evening light.",
         focus=[[0.5, 0.6], [0.78, 0.6], [0.38, 0.65]], fx=None, fig=None, art_part=False),
    dict(name="s04_pavlishchev", fn=pavlishchev, part="2.VIII", para=65, alt="The prince explains the matter of the inheritance by lamplight to Burdovsky and the sick Ippolit.",
         focus=[[0.5, 0.6], [0.28, 0.6], [0.7, 0.62]], fx="flicker", fig=dict(caption="The prince answers the claim", caption_ru="Князь отвечает на претензию"), art_part=False),
    dict(name="s04_terrace_uproar", fn=terrace_uproar, part="2.IX", para=31, alt="By lamplight on the terrace at night Lizaveta Prokofyevna cries out in the uproar while pale Ippolit sits apart.",
         focus=[[0.5, 0.6], [0.3, 0.6], [0.68, 0.6]], fx="flicker", fig=None, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_s04.json", "w"), ensure_ascii=False, indent=1)

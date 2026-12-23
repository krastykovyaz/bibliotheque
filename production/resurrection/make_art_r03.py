#!/usr/bin/env python3
"""Resurrection, pictures r03 (1.XXXIII - 1.L): the morning room, the prosecutor's study, the night station, the prison church, the gate, the visiting hall, the rods."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *

GREYC, KERCH = "#7d7f86", "#efece4"


def nekh(x, y, s=1.0, flip=1, **kw):
    return g(man(0, 0, 1, 1, coat="#25232e", hair="#3a2618", beard=("#3a2618", 36), moust="#3a2618", **kw), x, y, s, flip)

def prisoner_w(x, y, s=.8, flip=1, arm=None):
    return g(woman(0, 0, 1, 1, dress=GREYC, hair=KERCH, style="scarf", arm=arm, collar="#cfcdc8"), x, y, s, flip)

def prisoner_m(x, y, s=.8, flip=1):
    return g(man(0, 0, 1, 1, coat="#6c6e74", trousers="#55575c", hair="#2a2020", style="short"), x, y, s, flip)

def shawl_w(x, y, s=.8, flip=1, col="#5a3a3a"):
    return g(woman(0, 0, 1, 1, dress=col, hair="#6a5040", style="scarf", collar="#c8b8a0"), x, y, s, flip)

def bars(x0, x1, y0, y1, step, col="#1b1618", w=5):
    return "".join(line(x, y0, x, y1, col, w) for x in range(int(x0), int(x1) + 1, step)) + line(x0, y0, x1, y0, col, 9) + line(x0, y1, x1, y1, col, 9)

def mesh(x0, x1, y0, y1, step, col="#1b1618", w=3):
    return bars(x0, x1, y0, y1, step, col, w) + "".join(line(x0, y, x1, y, col, w) for y in range(int(y0), int(y1), step))


# 1 ---------------------------------------------------------------- morning room with the letter
def morning_room():
    b = wall("#c9b48c", "#bba37c", "#6a4a34", 640)
    b += window(300, 120, 360, 400, sky=("#bcd6e8", "#f3e6c0"), rain=False, curtain="#b49a6a", garden=True)
    b += glow(480, 330, 520, "#fff0b8", .5)
    b += rug(900, 800, 520, "#7a3a3a")
    b += table(1130, 560, 360, 190, "#d8c9a8") + rect(1060, 534, 100, 62, "#fbf7ec", 2, 'transform="rotate(-6 1110 565)"') + line(1075, 550, 1145, 540, "#a8a090", 3) + line(1078, 565, 1150, 555, "#a8a090", 3)
    b += rect(1210, 430, 70, 120, "#5a3a24") + frame(900, 140, 160, 220, "#6a7a68") + frame(1200, 160, 130, 170, "#7a6a58")
    b += cup(1250, 550, 1)
    b += nekh(760, 720, 1.5, 1, arm=[(30, 60), (70, 60)], arm2=[(10, 70), (30, 120)])
    b += g(woman(0, 0, 1, 1, dress="#3a3a46", hair="#c9c4bc", style="bun"), 1060, 880, 1.25, -1)
    b += rect(150, 560, 130, 110, "#6a4a30", 8) + rect(150, 600, 130, 12, "#b58a42") + rect(130, 668, 170, 14, "#4a3020")  # trunk by the wall
    return b


# 2 ---------------------------------------------------------------- the prosecutor's study
def prosecutor_study():
    b = wall("#4c5a4a", "#445244", "#3a2a22", 650)
    for i, x in enumerate((60, 330)):
        b += rect(x, 120, 230, 520, "#2a1e18", 4)
        for r in range(5):
            xx = x + 12
            for k in range(11):
                w_ = 14 + (k * 7 + r * 3) % 9
                if xx + w_ > x + 218: break
                b += rect(xx, 140 + r * 98, w_, 80 - (k * 5) % 18, ("#6a2a2a", "#2e4a6a", "#7a6a3a", "#3a3a3a")[(k + r) % 4])
                xx += w_ + 2
            b += rect(x + 6, 224 + r * 98 - 4, 218, 8, "#1a120e")
    b += window(1080, 150, 300, 340, sky=("#8c97a6", "#c3c9d0"), rain=False, curtain="#5a2a30", garden=True)
    b += frame(760, 130, 190, 250, "#5a4a3a")
    b += rect(840, 382, 60, 0, "#000")
    b += path("M845 260 a25 25 0 1 1 50 0 a25 25 0 1 1 -50 0 Z M822 330 C830 290 910 290 918 330 L918 360 L822 360 Z", "#1c2a20")
    b += rug(800, 790, 560, "#5a2430")
    b += g(man(0, 0, 1, 1, coat="#2a2f3a", hair="#6a6a6a", style="short", sit=True, seat="#4a2a1a", arm=[(30, 60), (60, 90)], moust="#4a4a4a"), 900, 700, 1.3, -1)
    # big desk
    b += rect(560, 560, 600, 36, "#3c2618", 4) + rect(580, 596, 560, 190, "#2e1c12") + rect(600, 610, 160, 150, "#3c2618", 4) + rect(980, 610, 140, 150, "#3c2618", 4)
    b += rect(600, 526, 90, 34, "#efe9dc", 2) + rect(700, 534, 60, 26, "#cfc4a8", 2) + circ(1050, 538, 20, "#b58a42") + rect(1030, 540, 40, 20, "#b58a42")
    b += glow(700, 420, 300, "#ffd88a", .25)
    b += nekh(430, 820, 1.55, 1, arm=[(20, 60), (40, 90)])
    b += lamp(1090, 560, .7, "#3a6a4a")
    return b


# 3 ---------------------------------------------------------------- the night station, rain, the lit train
def night_station():
    b = vgrad(0, 0, W, 520, "#0e1220", "#1e2438", "#2c3248")
    b += rain(7, 160, .35)
    b += hill(470, "#10141c", 3, 18)
    # the train, lit windows, moving off to the right
    b += rect(-40, 330, 1400, 190, "#1c1c26", 6) + rect(-40, 500, 1400, 30, "#101018")
    for i in range(11):
        x = 10 + i * 124
        b += glow(x + 50, 400, 90, "#ffc873", .45) + rect(x, 360, 100, 80, "#ffd27a", 6)
        if i in (3, 8): b += circ(x + 52, 392, 13, "#6a4a3a") + rect(x + 38, 404, 28, 36, "#2a3a5a")
        if i == 5: b += circ(x + 48, 388, 14, SKIN) + rect(x + 34, 400, 30, 40, "#8a2a3a")
    b += rect(1300, 300, 250, 220, "#0c0c12", 8) + rect(1380, 200, 70, 110, "#0c0c12") + ell(1415, 190, 60, 30, "#2a2a34", op(.7)) + ell(1440, 150, 80, 36, "#2a2a34", op(.5))
    b += circ(1540, 440, 22, "#fff0b8") + glow(1540, 440, 200, "#ffe9a0", .6)
    # platform, wet
    b += vgrad(0, 520, W, 380, "#1a1a22", "#0a0a10") + rect(0, 516, W, 10, "#58585c")
    b += "".join(ell(300 + k * 340, 700 + (k % 2) * 80, 140, 18, "#3a4660", op(.5)) for k in range(5))
    b += rain(11, 80, .3)
    # lantern and the two figures far from the train
    b += rect(940, 330, 12, 340, "#16161c") + path("M914 330 L978 330 L966 280 L926 280 Z", "#16161c") + rect(928, 292, 36, 36, "#ffd27a") + glow(946, 310, 360, "#ffc873", .55)
    b += shawl_w(560, 800, 1.05, 1, "#3a3040")
    b += child(660, 830, 1.15, 1, "#4a3a40")
    b += circ(1260, 700, 14, "#ffd27a", op(.5))
    return b


# 4 ---------------------------------------------------------------- the prison church
def prison_church():
    b = vgrad(0, 0, W, 900, "#2a1a14", "#5a3a22", "#2a1a14")
    # iconostasis
    b += rect(260, 100, 1080, 520, "#7a5420", 6)
    for r in range(3):
        for k in range(8 if r else 7):
            x = 290 + k * (132 if r else 148); y = 130 + r * 150
            b += rect(x, y, 100 if r == 0 else 90, 130, "#2a2236", 4) + circ(x + 50, y + 44, 26, "#d6a860") + ell(x + 50, y + 90, 32, 36, "#8a3a3a") + rect(x - 6, y - 6, 112, 6, "#d9b45a", 0, op(.7))
    b += rect(640, 400, 320, 220, "#d9b45a", 6) + rect(660, 420, 130, 190, "#4a2a1a") + rect(810, 420, 130, 190, "#4a2a1a") + circ(800, 360, 28, "#fff0b8")
    b += glow(800, 400, 700, "#ffc873", .45)
    # candle stands
    for x in (180, 1420):
        b += rect(x - 8, 520, 16, 280, "#16100c") + ell(x, 530, 70, 14, "#b58a42")
        for k in range(-2, 3): b += candle(x + k * 26, 528, .55)
    # floor
    b += vgrad(0, 640, W, 260, "#4a3020", "#1a1010")
    # the priest at the royal doors in gold vestments, from the back
    b += g(man(0, 0, 1, 1, coat="#d9b45a", trousers="#c8a448", hair="#6a5a4a", style="long", arm=[(30, 40), (60, 20)]), 800, 700, 1.25, 1)
    # the prisoners in rows, grey with white kerchiefs
    r = R(5)
    for row, (y, s) in enumerate(((775, .62), (860, .8))):
        n = 11 if row == 0 else 8
        for k in range(n):
            x = 130 + k * (1340 / n) + r.uniform(-14, 14)
            b += prisoner_w(x, y, s, 1)
    return b


# 5 ---------------------------------------------------------------- the gate of the prison, a spring morning
def prison_gate():
    b = vgrad(0, 0, W, 520, "#a8d0ea", "#d6e8ee", "#f6efd4")
    b += "".join(ell(200 + k * 420, 110 + (k % 2) * 60, 160, 36, "#fbf6ea", op(.9)) for k in range(4))
    b += rect(0, 300, W, 280, "#c9b46a") + rect(0, 300, W, 18, "#a89050") + rect(0, 560, W, 14, "#8a7a48")
    for x in range(40, W, 160): b += rect(x, 340, 90, 70, "#7a6a3c", 4) + bars(x, x + 90, 340, 410, 15, "#2a2418", 3)
    b += rect(240, 190, 340, 120, "#c9b46a") + path("M220 192 L410 110 L600 192 Z", "#6a4a3a") + rect(300, 238, 40, 50, "#3a3a44")
    b += path("M1020 570 L1020 380 Q1180 330 1340 380 L1340 570 Z", "#5a3a28") + rect(1030, 390, 300, 180, "#6a4a30") + "".join(line(x, 400, x, 570, "#3a2418", 4) for x in range(1060, 1330, 40))
    b += rect(1100, 440, 160, 130, "#4a2e20") + circ(1240, 510, 8, "#d9b45a")
    # ground, wet cobbles and the first grass
    b += vgrad(0, 574, W, 326, "#6a6660", "#3e3a38")
    b += "".join(ell(80 + k * 140, 640 + (k * 37) % 220, 60, 10, "#8aa0b0", op(.35)) for k in range(12))
    b += tufts(4, 600, 650, 30, "#6aa04a") + tufts(9, 580, 600, 20, "#7ab050")
    b += tree(110, 560, 360, "#3a2a1c", ("#7ab04a", "#8cc05a", "#68a03e"), 4)
    # sentry and the waiting people
    b += rect(940, 480, 40, 16, "#7a4a28") + g(man(0, 0, 1, 1, coat="#4a5a3a", trousers="#3a4430", hair="#4a3a28", style="short", arm=[(20, 40), (30, 90)]), 1000, 600, .7, -1) + line(1026, 440, 1026, 600, "#2a2a2a", 6) + path("M1026 440 l-3 -26", "none", "#c0c8d0", 4)
    cols = ["#5a3a3a", "#4a5a6a", "#6a5a3a", "#3a3a4a", "#7a4a4a"]
    r = R(8)
    for k in range(8):
        x = 470 + k * 80 + r.uniform(-12, 12); y = 690 + (k % 3) * 40
        if k % 3 == 1: b += prisoner_m(x, y, .62).replace("#6c6e74", cols[k % 5])
        else: b += shawl_w(x, y, .66, 1, cols[k % 5])
        b += ell(x + 20, y - 46, 16, 12, "#d9d0b8") if k % 2 == 0 else ""
    b += nekh(300, 800, 1.1, 1)
    b += g(man(0, 0, 1, 1, coat="#6a3a3a", trousers="#3a3030", hair="#3a2a20"), 1200, 840, .95, -1)
    return b


# 6 ---------------------------------------------------------------- the visiting hall, two grilles
def visiting_hall():
    b = rect(0, 0, W, 900, "#6c6a5c") + vgrad(0, 0, W, 560, "#48463c", "#8a8670")
    for x in range(0, W, 400): b += path(f"M{x} 230 Q{x+200} 40 {x+400} 230 L{x+400} 0 L{x} 0 Z", "#383630")
    b += rect(0, 560, W, 340, "#403a34") + "".join(line(800 + (x - 800) * .5, 560, x, 900, "#000", 3, op(.3)) for x in range(-400, 2200, 160))
    b += rect(60, 240, 150, 220, "#cdd6dc", 4) + bars(60, 210, 240, 460, 22, "#2a2a30", 4) + glow(135, 350, 330, "#e4eef4", .4)
    # far grille, with the prisoners behind it
    b += rect(80, 330, 1440, 280, "#26242a", 0, op(.45))
    r = R(3)
    for k in range(9):
        x = 160 + k * 150 + r.uniform(-14, 14)
        b += prisoner_w(x, 620, .72, 1) if k != 4 else prisoner_w(x, 620, .72, 1, arm=[(10, 40), (30, 30)])
    b += prisoner_m(1380, 620, .7, -1)
    b += mesh(80, 1520, 330, 620, 20, "#141214", 2.5) + line(80, 330, 80, 630, "#141214", 12) + line(1520, 330, 1520, 630, "#141214", 12)
    # the gap, the guard on his round
    b += g(man(0, 0, 1, 1, coat="#3a4a5a", trousers="#2a3040", hair="#4a3a28", style="short", arm=[(20, 40), (30, 90)]), 1080, 700, .95, -1)
    # near grille
    b += mesh(40, 1560, 700, 760, 20, "#141214", 2.5) + rect(40, 700, 1520, 8, "#141214") + rect(40, 756, 1520, 10, "#141214")
    b += rect(0, 770, W, 130, "#4a4238")
    # the visitors seen from behind, foreground
    cols = ["#5a3a3a", "#3a4a5a", "#6a5a3a", "#3a3a4a"]
    b += shawl_w(220, 900, 1.35, 1, cols[0]) + g(man(0, 0, 1, 1, coat="#7a6a4a", trousers="#3a3028", hair="#2a2018", style="short"), 520, 920, 1.5, 1)
    b += nekh(1000, 930, 1.75, -1, arm=[(30, 60), (60, 60)])
    b += shawl_w(1340, 900, 1.3, -1, cols[1]) + ell(1400, 770, 30, 24, "#d9d0b8")
    return b


# 7 ---------------------------------------------------------------- the rods on the floor (the flogging is only implied)
def rods_room():
    b = vgrad(0, 0, W, 640, "#2a2e3a", "#4a4e5a", "#6a6a6e")
    b += rect(0, 0, W, 640, "#00000020")
    b += rect(0, 620, W, 280, "#5a4a3a") + "".join(line(0, 640 + k * 38, W, 640 + k * 44, "#2a1e14", 3, op(.45)) for k in range(8))
    # barred window high on the wall, cold light falling across the floor
    b += rect(1020, 110, 330, 300, "#cfd8e2", 6) + bars(1020, 1350, 110, 410, 55, "#1a1a20", 10) + line(1020, 260, 1350, 260, "#1a1a20", 10) + rect(1006, 96, 358, 328, "none", 0, 'stroke="#2a2a30" stroke-width="16"')
    b += path("M1030 410 L1340 410 L1000 900 L420 900 Z", "#e4eef8", None, 0, op(.2))
    b += glow(1180, 300, 480, "#dfe9f4", .35)
    # bench along the wall, a bucket and a basin
    b += rect(180, 500, 700, 24, "#4a3626", 4) + rect(210, 524, 18, 120, "#2e2016") + rect(840, 524, 18, 120, "#2e2016") + rect(180, 380, 700, 12, "#3a2a1c", 3)
    b += rect(920, 560, 90, 90, "#6a6e74", 6) + ell(965, 560, 45, 10, "#2a2e34") + line(920, 580, 1010, 580, "#4a4e54", 4)
    # the rods bundled on the floor, a wooden stand beside
    for k in range(9):
        a = -8 + k * 2.2
        b += path(f"M{420 + k * 8} {790 + k * 6} L{1020 + k * 6} {704 + k * 14}", "none", ("#a87a3c", "#8a5e2a", "#b98a48")[k % 3], 7)
    b += rect(700, 760, 40, 24, "#2a1a10", 4, 'transform="rotate(-8 720 770)"') + path("M690 765 l60 -18", "none", "#d9b45a", 4)
    b += glow(1100, 700, 360, "#dfe9f4", .25)
    return b


ITEMS = [
 dict(name="r03_morning_room", fn=morning_room, part="1.XXXIII", para=1, alt="Morning in Nekhludov's sunny room: he stands by the window with a letter on the table, a packed trunk by the wall, the old housekeeper at the door.",
      fig={"caption": "The morning after the trial", "caption_ru": "Утро после суда"}, art_part=False),
 dict(name="r03_prosecutor_study", fn=prosecutor_study, part="1.XXXV", para=2, alt="In the prosecutor's green study with book shelves and a portrait, Nekhludov stands before a grey-haired official seated behind a broad desk.",
      fig={"caption": "At the prosecutor's desk", "caption_ru": "В кабинете прокурора"}, art_part=False),
 dict(name="r03_night_station", fn=night_station, part="1.XXXVII", para=5, alt="A dark rainy night at a country station: a lit train with glowing windows stands by the wet platform; a young woman and a little girl watch from the dark.",
      fig={"caption": "The train in the rain", "caption_ru": "Поезд в дождь"}, art_part=False),
 dict(name="r03_prison_church", fn=prison_church, part="1.XXXIX", para=1, alt="The prison church glowing gold with its iconostasis and candles; rows of women prisoners in grey and white kerchiefs stand before a priest in gold.",
      fig={"caption": "Service in the prison church", "caption_ru": "Служба в тюремной церкви"}, art_part=False),
 dict(name="r03_prison_gate", fn=prison_gate, part="1.XLI", para=7, alt="A spring morning before the yellow prison wall: a sentry at the gate, wet cobbles, and a crowd of visitors with bundles waiting for admission.",
      fig={"caption": "Waiting at the prison gate", "caption_ru": "У ворот острога"}, art_part=False),
 dict(name="r03_visiting_hall", fn=visiting_hall, part="1.XLIII", para=1, alt="The vaulted visiting hall with two iron grilles: prisoners behind the far one, a guard walking between, visitors crowding in the foreground.",
      fig={"caption": "Between two grilles", "caption_ru": "Между двух решеток"}, art_part=False),
 dict(name="r03_rods_room", fn=rods_room, part="1.XLVI", para=4, alt="An empty cold room with a barred window, a bench and a bundle of rods lying on the floor in a shaft of light.",
      fig={"caption": "The room of punishment", "caption_ru": "Комната наказания"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_r03.json", "w"), ensure_ascii=False, indent=1)
    print(len(ITEMS), "pictures")

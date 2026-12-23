#!/usr/bin/env python3
"""Crime and Punishment, Part Five (5.I-5.V): eight pictures. Run: python3 make_art_p5.py -> art/p5_*.svg + art_meta_p5.json.
Katerina Ivanovna's death is drawn (no blood: a pale face and a handkerchief)."""
import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *


# ---------------------------------------------------------------- local helpers
def notes(x, y, n=4, col="#8fb08a", s=1.0, seed=2):
    r = R(seed)
    b = ""
    for i in range(n):
        b += rect(x + r.uniform(-4, 4), y - 10 - i * 6, 64 * s, 30 * s, col, 2, 'stroke="#2a3a2a" stroke-width="1.5"') + rect(x + 8, y - 4 - i * 6, 48 * s, 3, "#ffffff55")
    return b


def abacus(x, y, s=1.0):
    b = rect(0, -70, 130, 70, "#7a4a2c", 4) + rect(8, -62, 114, 54, "#3a2418")
    for i in range(5):
        b += line(12, -54 + i * 11, 118, -54 + i * 11, "#b8a070", 2)
        for j in range(5):
            b += circ(20 + j * 9 + (i * 13) % 40, -54 + i * 11, 4.5, "#e8d8a8")
    return g(b, x, y, s)


def chair(x, y, s=1.0, col="#5a3a28", flip=1):
    b = rect(-34, -90, 68, 14, col, 4) + rect(-30, -76, 9, 76, col) + rect(21, -76, 9, 76, col) + rect(-34, -200, 11, 112, col, 4)
    return g(b, x, y, s, flip)


def door(x, y, w, h, col="#4a3024", lit="#caa86a"):
    return rect(x - 14, y - 14, w + 28, h + 14, "#2a1a14") + rect(x, y, w, h, lit) + vgrad(x, y, w, h, "#d8b878", "#8a6a3a")


def bottle(x, y, col="#3a5a40", s=1.0):
    return g(rect(-9, -60, 18, 60, col, 4) + rect(-4, -84, 8, 26, col) + rect(-3, -90, 6, 8, "#b8a070"), x, y, s)


def bowl(x, y, s=1.0, col="#e8e0cc"):
    return g(path("M-36 -22 L36 -22 C34 0 14 4 0 4 C-14 4 -34 0 -36 -22 Z", col) + ell(0, -22, 36, 8, "#f0e6c0") + ell(0, -24, 24, 5, "#d8b868"), x, y, s)


def wall_dull(col, stripe, floor="#4a3426", fy=660):
    return wall(col, stripe, floor, fy)


def crowd_figure(x, y, s, k, seed):
    r = R(seed)
    kind = r.choice(["clerk", "peasant", "lady", "lady", "clerk"])
    fl = r.choice([1, -1])
    if kind == "clerk":
        return clerk(x, y, s, fl, coat=r.choice(["#3a3a46", "#4a4034", "#2e3a40"]))
    if kind == "peasant":
        return peasant(x, y, s, fl)
    return lady(x, y, s, fl, dress=r.choice(["#6a4a52", "#4a5a6a", "#7a6a4a", "#5a4a6a"]))


# ---------------------------------------------------------------- 1. Luzhin counts his bonds
def pic_luzhin_bonds():
    b = wall_dull("#cbbd92", "#bfae7c", "#5a4030")
    b += window(1130, 120, 240, 330, sky=("#aab6c0", "#dfe2da"), rain=False, curtain=None, garden=False)
    b += glow(1250, 300, 380, "#fff0c8", .35)
    # a shabby sofa and shelf: the room of Lebeziatnikov
    b += rect(100, 470, 330, 150, "#6a5a48", 8) + rect(100, 420, 330, 60, "#7a6a54", 10) + rect(120, 620, 14, 40, "#2a1a14") + rect(396, 620, 14, 40, "#2a1a14")
    b += rect(150, 160, 220, 18, "#3a261c") + "".join(rect(160 + i * 34, 112, 26, 48, c) for i, c in enumerate(["#6a3a3a", "#3a4a6a", "#5a6a3a", "#7a5a3a", "#4a3a5a", "#6a3a3a"]))
    b += rug(800, 790, 560, "#5a3a3a")
    b += lebeziatnikov(1290, 780, 1.55, -1)
    b += luzhin(640, 790, 1.7, 1, sit=True, seat="#4a3024", arm=[(40, 60), (110, 94)], arm2=[(30, 70), (80, 112)])
    b += table(930, 590, 560, 190, "#3e5a46")
    b += notes(790, 596, 5, "#9ab894", 1.0, 3) + notes(880, 592, 4, "#c8a0a0", 1.0, 4) + notes(1090, 598, 3, "#9ab894", 1.0, 5)
    b += abacus(960, 600, 1.0)
    b += candle(1180, 596, .7)
    b += g(ell(0, 0, 40, 10, "#00000040"), 1290, 782, 1.4)
    return b


# ---------------------------------------------------------------- 2. Sonia comes to Luzhin
def pic_sonia_ten_roubles():
    b = wall_dull("#a9987a", "#9a8a6a", "#4a3226")
    b += door(190, 150, 270, 520, lit="#c8b078")
    b += glow(325, 420, 380, "#ffd89a", .35)
    b += rug(900, 800, 620, "#4a2a2e")
    b += sonia(360, 800, 1.95, 1, collar="#e8e0cc")
    # the green drap-de-dames shawl
    b += path("M300 436 C325 416 395 416 425 446 C428 480 418 520 408 545 L392 470 C350 450 325 460 312 520 C302 500 298 470 300 436 Z", "#4a7a52")
    b += luzhin(1030, 810, 1.75, -1, sit=True, seat="#4a3024", arm=[(40, 60), (110, 94)])
    b += table(780, 600, 560, 190, "#3e5a46")
    b += notes(700, 606, 2, "#c8a0a0", 1.0, 6)                    # a ten-rouble note drawn forward
    b += rect(780, 580, 62, 30, "#d8b0a0", 2, 'transform="rotate(-8 810 595)" stroke="#6a3a2a" stroke-width="1.5"')
    b += notes(880, 600, 4, "#9ab894", 1.0, 7) + abacus(600, 612, .8)
    b += lamp(560, 600, .9, "#c8603c")
    return b


# ---------------------------------------------------------------- 3. the funeral dinner
def pic_funeral_dinner():
    b = wall_dull("#a89a80", "#98896c", "#46301f")
    b += window(120, 130, 240, 300, sky=("#7d8794", "#a9b0b8"), rain=True, seed=9, curtain=None, garden=False)
    b += frame(1250, 160, 150, 190, "#4a5048")
    b += rug(800, 810, 700, "#4a2a2e")
    # guests behind the table, seated
    xs = [420, 540, 660, 780, 900, 1020, 1140, 1260]
    kinds = [lambda x: clerk(x, 700, 1.15, 1, sit=True, seat="#4a3024"), lambda x: lady(x, 700, 1.15, 1, sit=True, seat="#4a3024", dress="#5a4a6a"),
             lambda x: clerk(x, 700, 1.15, -1, sit=True, seat="#4a3024", coat="#4a4034"), lambda x: lady(x, 700, 1.1, 1, sit=True, seat="#4a3024", dress="#6a4a52"),
             lambda x: clerk(x, 700, 1.15, -1, sit=True, seat="#4a3024", coat="#2e3a40"), lambda x: lady(x, 700, 1.15, -1, sit=True, seat="#4a3024", dress="#4a5a6a"),
             lambda x: peasant(x, 700, 1.1, -1, sit=True, seat="#4a3024"), lambda x: lady(x, 700, 1.1, -1, sit=True, seat="#4a3024", dress="#7a6a4a")]
    for x, f in zip(xs, kinds):
        b += f(x)
    b += table(850, 560, 1180, 210, "#efe8d6")
    for i in range(7):
        b += plate(360 + i * 125, 590, "#b8602c" if i % 2 else "#c89048", .8)
    b += bowl(860, 560, 1.2) + bottle(500, 570, "#3a5a40", 1.0) + bottle(740, 572, "#6a3a30", 1.0) + bottle(1100, 570, "#3a5a40", 1.0)
    b += samovar(220, 620, 1.1) + samovar(1440, 620, 1.1)
    # the children at the end of the table
    b += polenka(560, 780, 2.0, 1) + kolya(690, 790, 1.7, 1) + lida(1040, 790, 1.5, -1)
    # Katerina Ivanovna, thin and flushed, on her feet at the head of the table
    b += katerina(250, 790, 1.55, 1, arm=[(30, 30), (60, 0)])
    b += amalia_stout(1400, 790, 1.5)
    b += candle(860, 556, .7)
    return b


def amalia_stout(x, y, s):
    return woman(x, y, s, -1, dress="#6a3a52", hair="#c8c0a0", style="bun", wide=1.6)


# ---------------------------------------------------------------- 4. Luzhin accuses Sonia
def pic_luzhin_accuses():
    b = wall_dull("#a89a80", "#98896c", "#46301f")
    b += window(120, 130, 240, 300, sky=("#6a7480", "#8a929a"), rain=True, seed=11, curtain=None, garden=False)
    b += rug(800, 830, 760, "#4a2a2e")
    b += g(table(0, 0, 900, 200, "#efe8d6"), 500, 600)
    b += plate(330, 622, "#b8602c", .8) + plate(500, 626, "#c89048", .8) + bottle(640, 630) + bowl(780, 624, 1.0)
    # onlookers at the back
    b += clerk(980, 700, 1.3, -1, coat="#4a4034") + lady(1120, 700, 1.3, -1, dress="#5a4a6a") + clerk(1250, 710, 1.3, -1, coat="#2e3a40") + peasant(1380, 720, 1.25, -1)
    b += rodion(210, 760, 1.5, 1, sit=True, seat="#4a3024")
    b += katerina(450, 810, 1.7, 1, arm=[(40, -40), (30, -110)])
    b += sonia(720, 820, 1.7, 1, tilt=-4, arm=[(10, 70), (40, 110)])
    b += amalia_stout(1090, 830, 1.65)
    b += luzhin(950, 830, 1.8, -1, arm=[(50, -20), (110, -50)])      # the accusing arm
    b += lebeziatnikov(1470, 830, 1.5, -1)
    return b


# ---------------------------------------------------------------- 5. Raskolnikov goes out into the dusk street
def pic_dusk_street():
    b = vgrad(0, 0, W, 520, "#3a3a5a", "#9a6a6a", "#e0a878")
    b += ell(1200, 380, 230, 40, "#ffd09a", op(.35))
    b += rect(0, 520, W, 380, "#6a5a58")
    # the row of houses on the right and left, in rough perspective
    b += path("M0 0 L520 140 L520 640 L0 760 Z", "#7a6a5a") + path("M1600 0 L1060 140 L1060 640 L1600 760 Z", "#8a7a64")
    for (x0, side) in ((0, 1), (1600, -1)):
        for i in range(4):
            for j in range(3):
                t = i / 4.0
                xx = x0 + side * (30 + t * 440)
                yy = 90 + j * 150 + t * 150 - (j * 150 * t * .5)
                lit = (i + j) % 3 == 0
                b += rect(xx - 22 if side == 1 else xx - 34, yy, 56 - t * 24, 90 - t * 36, "#ffc873" if lit else "#3a3040", 2)
    b += path("M520 640 L1060 640 L1600 900 L0 900 Z", "#5a5058")
    b += rect(520, 360, 540, 280, "#5a4a5a") + rect(560, 400, 60, 80, "#ffc873") + rect(700, 400, 60, 80, "#2a2030") + rect(840, 400, 60, 80, "#ffc873") + rect(960, 420, 50, 70, "#2a2030")
    b += path("M520 360 L790 290 L1060 360 Z", "#3a2a3a")
    b += line(520, 640, 0, 900, "#3a3238", 6, op(.5)) + line(1060, 640, 1600, 900, "#3a3238", 6, op(.5))
    # street lamps
    for x, y, s in ((200, 760, 1.0), (1440, 760, 1.0), (470, 650, .6), (1090, 650, .6)):
        b += glow(x, y - 340 * s, 150 * s, "#ffd89a", .55) + g(rect(-4, -330, 8, 330, "#2a2028") + rect(-16, -360, 32, 34, "#ffd89a") + path("M-22 -360 L0 -384 L22 -360 Z", "#2a2028"), x, y, s)
    # tiny figures
    b += rodion(790, 690, .55, 1, coat="#3a4438") + clerk(650, 652, .32, 1) + lady(910, 656, .32, -1, dress="#5a4a6a") + peasant(1090, 760, .5, -1) + clerk(480, 720, .5, 1)
    return b


# ---------------------------------------------------------------- 6. Sonia's room: "Guess"
def pic_sonia_candle():
    b = rect(0, 0, W, H, "#1c1620") + wall("#3a3040", "#342a38", "#1a1214", 680)
    b += window(1160, 150, 210, 300, sky=("#1c2a4a", "#4a5a7a"), rain=False, curtain=None, garden=False)
    b += g(rect(0, -60, 360, 60, "#4a3a34", 6) + rect(0, -130, 70, 70, "#4a3a34", 6) + rect(40, -48, 320, 24, "#5a4a44", 6), 60, 560)   # the narrow bed
    b += chair(1060, 740, 1.2, "#4a3024", -1) + path("M1000 620 C1020 570 1080 570 1100 620 L1090 680 L1010 680 Z", "#4a7a52")   # the shawl on a chair
    b += table(800, 560, 420, 220, "#3a2c28")
    b += glow(800, 480, 480, "#ffc873", .6)
    b += candle(800, 556, 1.4)
    b += rect(670, 548, 90, 16, "#e8dcb8", 3) + rect(676, 541, 80, 8, "#f4ecd0", 2) + line(716, 543, 716, 563, "#8a6a40", 2)  # the open Gospel
    b += rect(840, 548, 90, 16, "#e8dcb8", 3, 'transform="rotate(-4 885 556)"') + rect(842, 541, 80, 8, "#f4ecd0", 2, 'transform="rotate(-4 885 556)"')
    b += sonia(560, 800, 1.75, 1, sit=True, seat="#4a3024", tilt=-4)
    b += rodion(1040, 810, 1.6, -1, sit=True, seat="#4a3024", arm=[(30, 60), (20, 20)], tilt=6)
    b += frame(240, 200, 120, 160, "#2a2830") 
    b += rect(420, 160, 60, 80, "#c79a4a", 4) + rect(428, 168, 44, 64, "#7a5a30") + glow(450, 200, 120, "#ffd27a", .3)   # the icon corner
    b += g(candle(0, 0, .5), 450, 330)
    return b


# ---------------------------------------------------------------- 7. Katerina Ivanovna sings in the street, from afar
def pic_street_singing():
    b = vgrad(0, 0, W, 460, "#9aaabc", "#d8dcd0", "#f0e8d0")
    # a canal embankment with houses behind
    b += rect(0, 300, W, 260, "#c8b894") + "".join(rect(40 + i * 210, 250 + (i % 3) * 14, 180, 270, c) for i, c in enumerate(["#d8c8a0", "#b8a888", "#c8b08c", "#a8b0a0", "#d0bc94", "#b8a48a", "#c4b898", "#a89c84"]))
    r = R(4)
    for i in range(8):
        for j in range(3):
            b += rect(70 + i * 210, 290 + j * 70 + (i % 3) * 14, 34, 44, "#4a4450", 2) + rect(130 + i * 210, 290 + j * 70 + (i % 3) * 14, 34, 44, "#4a4450", 2)
    b += rect(0, 520, W, 380, "#9a8a74") + path("M0 520 L1600 520 L1600 560 L0 560 Z", "#7a6a58")
    b += tufts(3, 560, 880, 16, "#6a5a48")
    b += "".join(ell(r.uniform(0, W), r.uniform(580, 880), r.uniform(30, 80), 8, "#00000012") for _ in range(12))
    # the centre: Katerina Ivanovna, far off, with the children; a ring of onlookers closes round them
    b += katerina(800, 672, .5, 1, arm=[(30, -30), (40, -60)]) + polenka(748, 682, .8, 1) + kolya(850, 684, .7, -1) + lida(884, 688, .62, -1)
    for i, (x, y) in enumerate([(560, 650), (620, 690), (680, 640), (700, 712), (930, 650), (990, 700), (1040, 646), (1080, 690), (760, 626), (860, 628), (640, 740), (960, 742)]):
        b += crowd_figure(x, y, .4 + (y - 620) / 700, 0, 20 + i)
    b += officer(1000, 640, .42, 1)
    for i, x in enumerate([90, 300, 520, 1120, 1330, 1520]):
        b += crowd_figure(x, 830 + (i % 2) * 20, .62, 0, 60 + i)
    b += g(path("M0 0 C-10 -40 12 -60 0 -90", "none", "#8a7a6a", 5), 1250, 520)
    return b


# ---------------------------------------------------------------- 8. Katerina Ivanovna dies in Sonia's room, held up by Sonia, the children beside the bed
def pic_katerina_death():
    b = rect(0, 0, W, H, "#1e1a22") + wall("#4a3c3a", "#443634", "#1c1412", 700)
    b += window(110, 150, 220, 310, sky=("#243252", "#5a6a86"), rain=False, curtain=None, garden=False)
    b += glow(900, 480, 700, "#ffc873", .3)
    # a small icon with a red lamp in the corner
    b += rect(1380, 170, 90, 130, "#5a3a22", 4) + rect(1392, 182, 66, 106, "#c8a45a", 3) + circ(1425, 214, 14, "#e8d8b0") + g(circ(0, 0, 6, "#e0503a"), 1425, 318) + glow(1425, 318, 70, "#ff8a5a", .4)
    # the bed: headboard, mattress, pillow, a blanket over her legs
    b += rect(560, 430, 60, 360, "#3a2418", 6) + rect(560, 610, 840, 215, "#6a5a52", 8) + rect(570, 600, 820, 34, "#8a7a6c", 10) + rect(580, 820, 24, 30, "#2a1a14") + rect(1370, 820, 24, 30, "#2a1a14")
    b += ell(700, 590, 90, 40, "#d8d0c0") + ell(700, 600, 90, 20, "#b8b0a0")
    # table with the candle (the priest has been sent for; a doctor too)
    b += table(330, 600, 220, 190, "#3a2c28") + glow(330, 520, 360, "#ffc873", .55) + candle(330, 592, 1.3)
    # Sonia kneeling-standing behind and to the left, holding her up with both arms; Katerina half-sitting, head fallen back
    b += katerina(960, 810, 1.85, 1, sit=True, tilt=-18, arm=[(10, 50), (30, 90)], arm2=[(-6, 44), (10, 80)])
    b += path("M840 640 C960 600 1130 620 1330 640 L1360 800 L860 800 Z", "#7a6a8a") + path("M840 640 C960 600 1130 620 1330 640", "none", "#9a8aaa", 8)
    b += sonia(830, 830, 1.8, 1, tilt=12, arm=[(40, 40), (100, 70)], arm2=[(30, 50), (80, 90)])
    b += path("M1010 366 l26 -8 l10 22 l-26 10 z", "#f0ece0", "#c8c0b0", 2)  # the handkerchief
    # the children at the foot of the bed in their fancy dress: Polenka at her mother's feet, Kolya in the turban, Lida in the cap
    b += polenka(1420, 850, 2.1, -1, arm=[(10, 70), (-30, 100)]) + kolya(1260, 870, 2.3, -1, arm=[(10, 70), (30, 100)]) + lida(1130, 880, 2.1, -1, arm=[(10, 70), (30, 100)])
    b += ell(1252, 514, 30, 18, "#e8e0d0") + path("M1224 520 q28 -22 56 0", "none", "#c8503a", 8) + path("M1100 592 q22 -24 46 -2 z", "#d84a3a") + path("M1132 584 q8 -34 22 -34", "none", "#f0ece0", 6)
    return b


ITEMS = [
    dict(name="p5_luzhin_bonds", fn=pic_luzhin_bonds, part="5.I", para=1, alt="Pyotr Petrovitch Luzhin sits at a table in Lebeziatnikov's morning room, counting banknotes on an abacus while Lebeziatnikov stands by the window.",
         fig={"caption": "Luzhin counts his money", "caption_ru": "Лужин считает деньги"}, art_part=True),
    dict(name="p5_sonia_ten_roubles", fn=pic_sonia_ten_roubles, part="5.I", para=54, alt="Sonia in her green shawl stands timidly in the doorway as Luzhin sits behind a table of banknotes, a ten-rouble note pushed forward.",
         fig={"caption": "Sonia at Luzhin's table", "caption_ru": "Соня у стола Лужина"}, art_part=False),
    dict(name="p5_funeral_dinner", fn=pic_funeral_dinner, part="5.II", para=1, alt="The memorial dinner in the Marmeladovs' room: a long table with plates, bottles and two samovars, poor guests seated, Katerina Ivanovna on her feet at one end.",
         fig={"caption": "The funeral dinner", "caption_ru": "Поминки"}, art_part=False),
    dict(name="p5_luzhin_accuses", fn=pic_luzhin_accuses, part="5.III", para=2, alt="At the funeral dinner Luzhin points an accusing arm at Sonia while Katerina Ivanovna, Amalia Ivanovna and the guests crowd round and Raskolnikov watches from a chair.",
         fig={"caption": "Luzhin accuses Sonia", "caption_ru": "Лужин обвиняет Соню"}, art_part=False),
    dict(name="p5_dusk_street", fn=pic_dusk_street, part="5.III", para=74, alt="A dusky Petersburg street with lit windows and lamps; tiny Raskolnikov walks away toward Sonia's lodgings.",
         fig={"caption": "To Sonia's lodgings", "caption_ru": "К Соне"}, art_part=False),
    dict(name="p5_sonia_candle", fn=pic_sonia_candle, part="5.IV", para=56, alt="In Sonia's dim room, a candle and an open Gospel stand between Sonia and Raskolnikov, who hides his face as he struggles to tell her.",
         fig={"caption": "Sonia, the candle and the Gospel", "caption_ru": "Соня, свеча и Евангелие"}, art_part=False),
    dict(name="p5_street_singing", fn=pic_street_singing, part="5.V", para=48, alt="Far off along a canal street Katerina Ivanovna sings with her children while a crowd of passers-by, seen from behind, gathers around her.",
         fig={"caption": "In the street, a crowd", "caption_ru": "На улице, толпа"}, art_part=False),
    dict(name="p5_katerina_death", fn=pic_katerina_death, part="5.V", para=97, alt="In Sonia's room Katerina Ivanovna, half-sitting on the bed with her head fallen back, dies in Sonia's arms by candlelight while Polenka, Kolya and Lida stand frightened beside the bed.",
         fig={"caption": "The death of Katerina Ivanovna", "caption_ru": "Смерть Катерины Ивановны"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it["fn"]()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_p5.json", "w"), ensure_ascii=False, indent=1)
    print(len(meta), "pictures")

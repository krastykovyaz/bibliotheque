#!/usr/bin/env python3
"""Demons, pictures d03: 1.V (the drawing-room scandal) and 2.I (night town, Stepan, the study, the garden, Kirillov, Shatov). Run: python3 make_art_d03.py"""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

# ---------------------------------------------------------------- helpers
def narrator(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#5a5448")
    return man(x, y, s, flip, hair="#4a3624", style="short", moust="#4a3624", wide=.95, **k)

def priest_lamp_unused(): return ""

def armchair(x, y, s=1.0, col="#6a2a30"):
    b = rect(-70, -90, 140, 90, col, 14) + rect(-80, -190, 40, 190, col, 16) + rect(-60, -200, 120, 120, col, 18) + rect(40, -110, 36, 110, col, 14)
    return g(b, x, y, s)

def sofa(x, y, w, col="#4a3a52", s=1.0):
    b = rect(-w / 2, -80, w, 80, col, 14) + rect(-w / 2, -170, w, 100, col, 20) + rect(-w / 2 - 22, -110, 40, 110, col, 16) + rect(w / 2 - 18, -110, 40, 110, col, 16)
    b += rect(-w / 2 + 20, -76, w - 40, 6, "#00000030")
    return g(b, x, y, s)

def door(x, y, w, h, col="#4a3020", open_=False):
    b = rect(x - w / 2 - 10, y - h - 10, w + 20, h + 10, "#2a1a14") + rect(x - w / 2, y - h, w, h, col if not open_ else "#14090c")
    if not open_:
        b += rect(x - w / 2 + 14, y - h + 14, w / 2 - 22, h * .4, "#00000028") + rect(x + 8, y - h + 14, w / 2 - 22, h * .4, "#00000028") + circ(x + w / 2 - 16, y - h * .48, 6, GOLD)
    return b

def stars(seed, n, y1=480):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, y1), r.uniform(1, 2.4), "#f4efe0", op(f"{r.uniform(.4, .9):.2f}")) for _ in range(n))

def moon(x, y, r=46, col="#f1ead0"):
    return glow(x, y, r * 4, "#d8e0f0", .35) + circ(x, y, r, col)

def lit_window(x, y, w, h, col="#ffc873"):
    return rect(x, y, w, h, col) + line(x + w / 2, y, x + w / 2, y + h, "#2a1a14", 4) + line(x, y + h * .5, x + w, y + h * .5, "#2a1a14", 3) + glow(x + w / 2, y + h / 2, w * 1.6, "#ffb860", .35)

def wooden_house(x, y, s=1.0, wall_="#4a3a34", roof="#2a2630", windows=(True, False, True), upper=False):
    b = rect(-170, -150, 340, 150, wall_) + path("M-190 -148 L-120 -226 L120 -226 L190 -148 Z", roof)
    for i, lit in enumerate(windows):
        wx = -140 + i * 100
        b += lit_window(wx, -118, 56, 66) if lit else rect(wx, -118, 56, 66, "#1a1620") + (line(wx + 28, -118, wx + 28, -52, "#2a2630", 3) if not lit else "")
    b += rect(110, -96, 40, 96, "#2a1a14")
    if upper:
        b += rect(-70, -262, 140, 50, wall_) + path("M-86 -260 L0 -310 L86 -260 Z", roof) + lit_window(-24, -252, 48, 34)
    return g(b, x, y, s)

def fence(x0, x1, y, col="#2c2018", h=70):
    b = ""
    for x in range(int(x0), int(x1), 34):
        b += rect(x, y - h, 14, h, col) + path(f"M{x} {y-h} L{x+7} {y-h-14} L{x+14} {y-h} Z", col)
    return b + rect(x0, y - h * .7, x1 - x0, 8, col) + rect(x0, y - h * .3, x1 - x0, 8, col)

def lantern_post(x, y, s=1.0):
    b = rect(-5, -260, 10, 260, "#1a1618") + path("M-20 -260 L20 -260 L14 -306 L-14 -306 Z", "#1a1618") + rect(-14, -300, 28, 38, "#ffd480") + path("M-22 -306 L0 -326 L22 -306 Z", "#1a1618")
    return glow(x, y - 280 * s, 360 * s, "#ffc060", .55) + g(b, x, y, s)

def book_shelf(x, y, w, h, seed=1):
    r = R(seed); b = rect(x, y, w, h, "#2e1c14")
    rows = 4; rh = h / rows
    for i in range(rows):
        cx = x + 8
        while cx < x + w - 14:
            bw = r.uniform(12, 24); bh = rh - r.uniform(14, 34)
            b += rect(cx, y + (i + 1) * rh - 8 - bh, bw, bh, r.choice(["#7a2a2c", "#2c4a5a", "#6a5a2c", "#3a3a5a", "#5a3a22", "#8a6a3a"]))
            cx += bw + 2
        b += rect(x, y + (i + 1) * rh - 8, w, 8, "#1a0e0a")
    return b

def papers(x, y, s=1.0):
    return g(path("M-34 0 L30 -8 L36 6 L-26 12 Z", "#f1ead6") + path("M-20 -6 L40 -14 L44 0 L-14 6 Z", "#e6dec8") + rect(-40, -4, 80, 6, "#00000020"), x, y, s)

def paperweight(x, y, s=1.0):
    return g(path("M-24 0 C-24 -26 24 -26 24 0 Z", "#7a8aa0") + ell(0, 0, 24, 6, "#5a6a80"), x, y, s)

def clock_wall(x, y, s=1.0):
    return g(rect(-26, -130, 52, 160, "#3a2418", 10) + circ(0, -90, 18, "#efe6d2") + line(0, -90, 0, -102, INK, 3) + line(0, -90, 8, -86, INK, 3) + rect(-12, -50, 24, 60, "#8a6a30", 4) + circ(0, -10, 8, GOLD), x, y, s)

def floor_room(col_wall="#8a7a64", stripe="#7a6a54", floor="#4a3322", fy=640):
    return wall(col_wall, stripe, floor, fy)

# ---------------------------------------------------------------- pictures
def p_coffee():
    b = floor_room("#b8aa8c", "#a99a7a", "#5a3d2a", 640)
    b += window(110, 110, 300, 400, sky=("#b8c4d0", "#e4e0d0"), rain=False, seed=4, curtain="#5a2a34")
    b += rug(800, 800, 640, "#6e2a2c")
    b += table(800, 640, 340, 190, "#d8d0bc")
    b += cup(760, 646, 1.1) + cup(870, 650, .95)
    # Varvara in the armchair by the window, rigid
    b += armchair(250, 820, 1.35, "#6a2a30") + varvara(250, 840, 1.55, 1, sit=True)
    # Marya Timofyevna at the table, coffee in front of her
    b += marya(640, 830, 1.5, 1, sit=True, seat="#4a3020")
    # Stepan standing, helpless
    b += stepan(520, 770, 1.3, 1, arm=[(30, 40), (60, 20)])
    # Liza in the corner, Dasha not yet; Praskovya absent. Shatov with bowed head
    b += liza(1230, 830, 1.5, -1, sit=True, seat="#3a4a5a")
    b += shatov(1380, 800, 1.45, -1, sit=True, seat="#4a3020", tilt=14)
    b += mavriky(1090, 770, 1.3, -1)
    # the footman with the tray of coffee
    b += servant(980, 790, 1.4, -1, arm=[(20, 70), (60, 80)])
    b += rect(1010, 654, 70, 8, "#d8d8dc", 4) + cup(1030, 652, .8)
    return b

def p_lebyadkin():
    b = floor_room("#b8aa8c", "#a99a7a", "#5a3d2a", 640)
    b += door(1370, 640, 170, 380, "#4a3020") + frame(560, 120, 300, 200, "#4a5a50")
    b += rug(760, 800, 600, "#6e2a2c")
    b += armchair(260, 820, 1.35, "#6a2a30") + varvara(260, 840, 1.6, 1, sit=True)
    b += marya(540, 830, 1.35, 1, sit=True, seat="#4a3020")
    b += stepan(120, 800, 1.1, 1)
    b += liza(870, 700, 1.15, 1)
    b += mavriky(990, 720, 1.2, -1)
    # the captain on the chair by the door, notes in his fist
    b += lebyadkin(1240, 840, 1.65, -1, sit=True, seat="#4a3020", arm=[(30, 50), (-10, 70)])
    b += path("M1130 600 L1180 590 L1196 610 L1146 622 Z", "#d8d4c0") + path("M1150 596 L1194 586 L1204 604 L1160 614 Z", "#c8c4ac")
    return b

def p_pyotr_enters():
    b = floor_room("#c4b898", "#b3a684", "#6a4a30", 600)
    # a long room: back wall with a doorway, parquet
    b += door(1060, 600, 240, 380, "#14090c", open_=True) + glow(1060, 420, 260, "#ffe0a0", .35)
    b += window(130, 110, 280, 330, sky=("#b8c4d0", "#e4e0d0"), rain=False, seed=7, curtain="#5a2a34") + window(1380, 130, 160, 300, sky=("#b8c4d0", "#e4e0d0"), rain=False, seed=8, curtain=None)
    b += rug(640, 810, 560, "#6e2a2c")
    b += armchair(210, 790, 1.2, "#6a2a30") + varvara(210, 810, 1.4, 1, sit=True)
    b += marya(520, 800, 1.2, 1, sit=True, seat="#4a3020")
    b += stepan(400, 770, 1.2, 1)
    b += lebyadkin(880, 790, 1.2, -1, sit=True, seat="#4a3020")
    b += liza(340, 690, 1.0, 1)
    # the stranger runs in with little quick steps, arms flung out
    b += pyotr(1150, 860, 1.7, -1, arm=[(-50, 34), (-80, -20)], arm2=[(50, 40), (86, -8)])
    for i in range(4):
        b += path(f"M{1280+i*26} 868 q14 -6 28 0", "none", "#00000030", 5)
    return b

def p_marya_stavrogin():
    b = floor_room("#b8aa8c", "#a99a7a", "#5a3d2a", 620)
    b += window(1280, 100, 240, 380, sky=("#b8c4d0", "#e4e0d0"), rain=False, seed=3, curtain="#5a2a34")
    b += rug(800, 800, 640, "#6e2a2c")
    b += varvara(240, 840, 1.55, 1, arm=[(-10, 70), (-20, 120)])
    b += stepan(130, 830, 1.0, 1) + narrator(380, 800, 1.1, 1)
    b += liza(1130, 800, 1.45, -1) + mavriky(1250, 780, 1.4, -1)
    # Stavrogin tall, calm, goes up to Marya who rises with clasped hands
    b += stavrogin(700, 850, 1.75, 1, arm=[(20, 60), (50, 100)])
    b += marya(960, 850, 1.6, -1, arm=[(30, 40), (40, 10)], arm2=[(30, 40), (46, 10)])
    b += pyotr(1380, 780, 1.1, -1)
    return b

def p_shatov_crosses():
    b = floor_room("#b8aa8c", "#a99a7a", "#5a3d2a", 620)
    b += door(1370, 620, 170, 380, "#4a3020") + frame(660, 110, 260, 190, "#4a5a50") + frame(130, 120, 200, 160, "#5a4a3a")
    b += rug(800, 810, 640, "#6e2a2c")
    b += varvara(190, 830, 1.45, 1) + stepan(330, 790, 1.2, 1)
    b += liza(1000, 820, 1.4, -1) + mavriky(1130, 800, 1.45, -1)
    b += marya(520, 800, 1.1, 1, sit=True, seat="#4a3020")
    b += pyotr(1260, 780, 1.1, -1)
    # Shatov walks the length of the room, arm hanging; Stavrogin stands motionless
    b += shatov(450, 880, 1.7, 1, arm=[(10, 70), (14, 124)])
    b += stavrogin(850, 850, 1.75, -1)
    b += ell(650, 880, 360, 30, "#000", op(.12))
    return b

def p_night_town():
    b = vgrad(0, 0, W, 700, "#101830", "#27294a", "#4a3a56") + stars(5, 90, 420) + moon(1230, 160)
    b += hill(520, "#1c1a30", 3, 22) + hill(570, "#16142a", 4, 16)
    # far houses with lit windows and a church
    b += wooden_house(220, 640, .8, windows=(True, False, False), upper=True) + wooden_house(1180, 630, .8, windows=(False, True, True))
    b += wooden_house(600, 630, .65, windows=(False, False, True)) + wooden_house(920, 625, .6, windows=(True, True, False))
    b += rect(1420, 330, 40, 310, "#2a2430") + path("M1410 330 L1440 262 L1470 330 Z", "#2a2430") + circ(1440, 250, 8, GOLD) + rect(1432, 384, 16, 30, "#ffc873")
    # the muddy street
    b += vgrad(0, 640, W, 260, "#2a2024", "#120c10")
    b += path("M0 790 C300 760 500 810 800 800 C1100 790 1300 760 1600 790 L1600 900 L0 900 Z", "#1a1216") + ell(500, 850, 180, 14, "#4a4a68", op(.35)) + ell(1100, 830, 150, 12, "#4a4a68", op(.35))
    b += fence(20, 360, 760) + lantern_post(700, 790, 1.15)
    # two gossiping women at a gate, and Pyotr Stepanovitch hurrying past with his hat in hand
    b += baba(150, 800, 1.3, 1) + baba(340, 806, 1.25, -1)
    b += pyotr(1010, 850, 1.35, -1, arm=[(-30, 40), (-40, 10)], arm2=[(20, 70), (30, 110)])
    b += glow(1000, 870, 300, "#ffc060", .22)
    return b

def p_stepan_sofa():
    b = floor_room("#6a5a4a", "#5a4a3c", "#3a2418", 650)
    b += book_shelf(70, 90, 420, 480, 3) + window(1130, 120, 280, 360, sky=("#242a44", "#4a4258"), rain=False, seed=6, curtain="#4a2a34")
    b += rug(800, 830, 640, "#4a2a30")
    b += sofa(480, 770, 480, "#4a3a52")
    b += stepan(480, 760, 1.5, 1, sit=True, arm=[(20, 70), (10, 20)], tilt=6)
    b += table(1020, 660, 300, 190, "#c8b890") + lamp(1020, 660, 1.1, "#c8603c") + cup(900, 666, 1) + samovar(1140, 666, .9)
    b += narrator(1290, 820, 1.5, -1, sit=True, seat="#4a2e1c")
    b += glow(1020, 520, 500, "#ffb860", .3)
    return b

def p_study():
    b = floor_room("#5a4a54", "#4a3a44", "#3a2a22", 640)
    b += door(1370, 640, 150, 360, "#2a1a1e") + frame(210, 110, 260, 190, "#3a4a42") + clock_wall(1180, 330, 1.2)
    b += rug(760, 820, 620, "#3a2a40")
    b += sofa(300, 780, 460, "#4a3a52")
    # Stavrogin on the sofa in the corner, his eyes distant; Pyotr in the armchair, hands moving
    b += stavrogin(300, 770, 1.55, 1, sit=True, arm=[(10, 60), (40, 70)])
    b += table(700, 650, 360, 190, "#4a3626") + lamp(700, 650, 1.2, "#c8603c") + paperweight(800, 656, 1.0) + papers(780, 650)
    b += armchair(1050, 810, 1.25, "#2c4a3c") + pyotr(1030, 800, 1.55, -1, sit=True, arm=[(-50, 60), (-80, 10)], arm2=[(30, 60), (60, 20)])
    b += glow(700, 500, 560, "#ffb860", .3)
    # a narrow crack of light at the door, the mother listening
    b += rect(1328, 270, 6, 370, "#ffd480", 0, op(.8))
    return b

def p_garden():
    b = vgrad(0, 0, W, 700, "#0a1020", "#1a2440", "#2c3250") + stars(11, 70, 380) + moon(300, 150, 40)
    b += rect(0, 560, W, 340, "#10161a")
    for i, (x, h) in enumerate(((120, 520), (420, 600), (1280, 560), (1500, 620), (1020, 480))):
        b += tree(x, 640 + (i % 3) * 14, h, trunk="#1a1418", leaf=("#142a24", "#1c3a2c", "#102420"), seed=20 + i)
    # the stone wall with the little door in the far corner
    b += rect(560, 430, 760, 230, "#4a4a56") + rect(560, 420, 760, 20, "#5a5a68")
    for i in range(10):
        b += line(560 + i * 80, 440, 560 + i * 80, 660, "#38384a", 3)
    b += door(1180, 660, 78, 150, "#241a14") + glow(1180, 600, 140, "#ffd080", .25)
    # the winding path
    b += path("M300 900 C420 780 640 780 700 730 C760 690 960 700 1050 670 L1120 670 C1000 740 800 760 760 800 C700 850 560 860 520 900 Z", "#2c2e3a", None, 0, op(.9))
    b += tufts(4, 700, 880, 40, "#1c3a2c") + tufts(9, 720, 900, 25, "#254434")
    # the master and his man with a lantern
    b += stavrogin(840, 790, 1.2, 1) + servant(690, 800, 1.0, 1, arm=[(30, 70), (50, 110)])
    b += circ(735, 770, 9, "#ffd070") + glow(735, 770, 260, "#ffc060", .5)
    return b

def p_kirillov():
    b = floor_room("#4a4448", "#3c363c", "#33241c", 650)
    # a bare, half-furnished room: a window onto the night, a candle, the tea
    b += window(1140, 120, 260, 340, sky=("#141a30", "#2a2a46"), rain=False, seed=9, curtain=None, garden=False)
    b += table(560, 650, 460, 200, "#c8b890") + samovar(450, 656, 1.1) + cup(600, 662, 1) + cup(700, 664, .9)
    b += g(rect(-4, -26, 8, 26, "#f4e8c8") + path("M0 -48 C7 -36 4 -30 0 -28 C-4 -30 -6 -38 0 -48 Z", "#ffd04a"), 800, 660, 1.2) + glow(800, 620, 320, "#ffb860", .4)
    b += rug(520, 850, 460, "#5a3a3c")
    # Kirillov rising from the floor with an india-rubber ball in his hand, Stavrogin in the doorway, muddy
    b += kirillov(960, 850, 1.65, -1, arm=[(-20, 70), (-34, 120)])
    b += circ(1018, 652, 16, "#c8402e") + path("M1004 648 q14 -8 28 0", "none", "#ffffff60", 3)
    b += stavrogin(1330, 850, 1.7, -1)
    b += ell(1330, 868, 70, 10, "#000", op(.25)) + tufts(2, 860, 890, 5, "#33241c")
    b += door(220, 650, 140, 330, "#2a1c18")
    return b

def p_shatov_attic():
    b = floor_room("#3a3238", "#2e2830", "#2a1c18", 660)
    b += window(160, 110, 200, 300, sky=("#10162a", "#252846"), rain=False, seed=10, curtain=None, garden=False)
    b += book_shelf(1200, 130, 330, 420, 5) + rug(780, 850, 460, "#3a2a2c")
    b += table(780, 650, 380, 190, "#5a4026")
    b += g(rect(-5, -34, 10, 34, "#f4e8c8") + path("M0 -62 C8 -46 5 -38 0 -35 C-5 -38 -7 -48 0 -62 Z", "#ffd04a"), 780, 652, 1.5) + glow(780, 590, 420, "#ffb860", .45)
    b += papers(660, 654, 1.0)
    # Shatov, thin and feverish, and Stavrogin facing him across the table
    b += shatov(560, 840, 1.55, 1, sit=True, seat="#3a2a1c", arm=[(20, 70), (30, 20)])
    b += stavrogin(1020, 850, 1.65, -1, sit=True, seat="#3a2a1c")
    return b

ITEMS = [
    dict(name="d03_coffee_drawing_room", fn=p_coffee, part="1.V", en=1,
         alt="In the Stavrogin drawing room Varvara Petrovna sits rigid in an armchair while the lame Marya Timofyevna sits at a round table with her coffee; the others look on in silence.",
         fig={"caption": "Coffee for the lame woman", "caption_ru": "Кофе для хромой"}, art_part=False),
    dict(name="d03_captain_arrives", fn=p_lebyadkin, part="1.V", en=121,
         alt="Captain Lebyadkin, heavy and red-faced, sits stiffly on a chair by the door with a roll of notes in his hand before the stern Varvara Petrovna and the company.",
         fig={"caption": "Captain Lebyadkin is admitted", "caption_ru": "Входит капитан Лебядкин"}, art_part=False),
    dict(name="d03_pyotr_runs_in", fn=p_pyotr_enters, part="1.V", en=207,
         alt="A small quick young man runs into the long drawing room from the open doorway with his arms flung out, while the astonished company watches.",
         fig={"caption": "A stranger runs in", "caption_ru": "Вбегает незнакомец"}, art_part=False),
    dict(name="d03_stavrogin_and_marya", fn=p_marya_stavrogin, part="1.V", en=234,
         alt="Stavrogin, tall and calm, walks to the lame Marya Timofyevna, who stands with clasped hands, while his mother, Liza and the others watch in silence.",
         fig={"caption": "Stavrogin goes to Marya", "caption_ru": "Ставрогин идёт к Марье"}, art_part=False),
    dict(name="d03_shatov_crosses_room", fn=p_shatov_crosses, part="1.V", en=394,
         alt="Shatov walks slowly across the hushed drawing room toward the motionless Stavrogin; everyone stands frozen.",
         fig={"caption": "Shatov crosses the room", "caption_ru": "Шатов идёт через комнату"}, art_part=False),
    dict(name="d03_night_town", fn=p_night_town, part="2.I", en=0,
         alt="A night street in the provincial town: lit windows, a lantern, two women whispering at a gate and a small quick man hurrying past in the mud.",
         fig={"caption": "The town buzzes with rumour", "caption_ru": "Город полон слухов"}, art_part=True),
    dict(name="d03_stepan_on_sofa", fn=p_stepan_sofa, part="2.I", en=12,
         alt="In his lamplit room full of books Stepan Trofimovitch sits crushed on the sofa while the narrator listens at the tea table.",
         fig={"caption": "Stepan Trofimovitch in despair", "caption_ru": "Степан Трофимович в тоске"}, art_part=False),
    dict(name="d03_study_two_men", fn=p_study, part="2.I", en=41,
         alt="In the dim study Stavrogin sits on a sofa, silent and distant, while Pyotr Stepanovitch chatters in an armchair beside the lamp and a hidden letter.",
         fig={"caption": "Pyotr Stepanovitch in the study", "caption_ru": "Пётр Степанович в кабинете"}, art_part=False),
    dict(name="d03_night_garden", fn=p_garden, part="2.I", en=157,
         alt="Under a moon Stavrogin and his servant with a lantern cross the dark garden toward a little door in the stone wall.",
         fig={"caption": "Through the night garden", "caption_ru": "Ночью через сад"}, art_part=False),
    dict(name="d03_kirillov_room", fn=p_kirillov, part="2.I", en=172,
         alt="In a bare lamplit room Kirillov gets up from the floor with a rubber ball in his hand while Stavrogin, muddy from the road, stands in the doorway beside the samovar and tea.",
         fig={"caption": "Kirillov offers tea", "caption_ru": "Кириллов предлагает чай"}, art_part=False),
    dict(name="d03_shatov_attic", fn=p_shatov_attic, part="2.I", en=280,
         alt="By a single candle in Shatov's bare lodging Shatov and Stavrogin sit facing each other across the table, books and papers around them.",
         fig={"caption": "Night talk at Shatov's", "caption_ru": "Ночной разговор у Шатова"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_d03.json", "w"), ensure_ascii=False, indent=1)

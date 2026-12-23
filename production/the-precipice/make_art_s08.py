#!/usr/bin/env python3
"""The Precipice, segment 08: chapters 5.IX - 5.XXV (forgiveness, Mark's leaving, Tushin and Vera, the wedding, departure, Italy)."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

def sky_(*cols): return vgrad(0, 0, W, H, *cols)

def door_(x, y, w=170, h=360, col="#3a2216"):
    return rect(x - w/2 - 12, y - h - 12, w + 24, h + 12, "#241610", 4) + rect(x - w/2, y - h, w, h, col) + circ(x + w/2 - 18, y - h/2, 7, GOLD)

def dome(x, y, r, col="#3f6a4a"):
    return path(f"M{x-r} {y} C{x-r*1.3:.0f} {y-r*1.1:.0f} {x-r*.3:.0f} {y-r*1.4:.0f} {x} {y-r*2.2:.0f} C{x+r*.3:.0f} {y-r*1.4:.0f} {x+r*1.3:.0f} {y-r*1.1:.0f} {x+r} {y} Z", col)

def fence(x0, x1, y, seed=2, h=90):
    r = R(seed); b = ""
    for xx in range(int(x0), int(x1), 34):
        b += rect(xx, y - h - r.uniform(0, 14), 7, h + 20, "#4a3624", 2)
    for k in range(4):
        yy = y - h + 14 + k * 20
        b += path(f"M{x0} {yy} " + " ".join(f"q17 {-9 if i % 2 else 9} 34 0" for i in range(int((x1 - x0) / 34))), "none", "#7a5c3a", 7)
    return b

def bed(x, y, w=520):
    b = rect(x, y - 150, 24, 150, "#3a261c", 3) + rect(x + w - 24, y - 120, 24, 120, "#3a261c", 3)
    b += rect(x, y - 70, w, 26, "#4a3226", 4) + rect(x + 14, y - 100, w - 30, 40, "#e8dfce", 12)
    b += path(f"M{x+150} {y-100} C{x+200} {y-120} {x+w-40} {y-118} {x+w-26} {y-96} L{x+w-26} {y-58} L{x+150} {y-58} Z", "#6a4a68")
    b += ell(x + 90, y - 106, 66, 26, "#f4efe2") + circ(x + 100, y - 120, 24, SKIN) + path(f"M{x+70} {y-126} C{x+76} {y-156} {x+124} {y-152} {x+126} {y-120} C{x+110} {y-134} {x+90} {y-132} {x+70} {y-126} Z", "#3a2418") + path(f"M{x+60} {y-112} C{x+30} {y-100} {x+30} {y-80} {x+70} {y-88}", "none", "#3a2418", 12)
    return b

# ------------------------------------------------------------ 1. Vera like a shadow in the house
def vera_shadow():
    b = wall("#8a7a5c", "#9a8a68", "#4a3224", 640)
    b += window(1080, 110, 300, 360, sky=("#9aa4a8", "#c4c0a8"), rain=False, curtain="#5a3a3a")
    b += rug(640, 790, 420, "#5a3a3c")
    b += frame(180, 150, 190, 130, "#5a6a58")
    b += table(560, 560, 420, 190, "#6a4a3a")
    b += samovar(450, 548, .55) + cup(660, 548)
    b += tatiana(380, 820, 1.75, 1, sit=True, seat="#4a3226", arm=[(20, 62), (60, 96)])
    b += lamp(700, 556, .8)
    b += vera(1190, 820, 1.85, -1, arm2=[(-4, 56), (-2, 100)])
    b += marina(1480, 840, 1.5, -1)
    return b

# ------------------------------------------------------------ 2. the night confession
def night_confession():
    b = rect(0, 0, W, 700, "#2a1e2c") + "".join(rect(x, 0, 12, 700, "#33263a", 0, op(.6)) for x in range(30, W, 90))
    b += vgrad(0, 700, W, 200, "#2a1a16", "#0e0808")
    b += window(1180, 100, 240, 330, sky=("#0c1226", "#1a2240"), rain=False, curtain="#4a2a3a", garden=False)
    b += glow(560, 560, 640, "#ffb860", .5)
    b += rect(520, 480, 90, 220, "#3a261c", 4) + rect(500, 468, 130, 16, "#4a3226", 4)
    b += lamp(565, 468, .75)
    b += bed(180, 760, 640)
    b += rect(880, 640, 480, 40, "#4a2a3a", 14) + rect(860, 520, 40, 200, "#4a2a3a", 14) + rect(880, 676, 20, 70, "#2a1a14") + rect(1340, 676, 20, 70, "#2a1a14")
    b += tatiana(1080, 690, 1.7, -1, sit=True, arm=[(20, 62), (-10, 110)], arm2=[(-4, 60), (-4, 104)], dress="#3a3446")
    b += rect(0, 0, W, H, "#06040a", 0, op(.18))
    return b

# ------------------------------------------------------------ 3. two letters
def two_letters():
    b = wall("#6a6a5a", "#76766a", "#3a2a22", 640)
    b += window(240, 90, 520, 380, sky=("#aab0b0", "#d0d0c4"), rain=False, curtain="#4a5a46")
    b += glow(500, 380, 520, "#e8e8d8", .25)
    b += table(1040, 560, 560, 200, "#6a4a3a")
    b += rect(1010, 540, 110, 14, "#ecd6a0", 2)
    b += path("M880 560 L990 560 L990 590 L880 590 Z", "#5c78a8") + path("M880 560 L935 580 L990 560", "none", "#3a4e78", 3)
    b += path("M1060 566 L1170 566 L1170 596 L1060 596 Z", "#5c78a8") + path("M1060 566 L1115 586 L1170 566", "none", "#3a4e78", 3) + circ(1115, 584, 6, "#a02a2a")
    b += vera(930, 800, 1.9, 1, sit=True, seat="#4a3226", arm=[(40, 60), (40, 30)], arm2=[(30, 60), (46, 14)], tilt=8)
    b += cup(1330, 548) + candle(1240, 548, .7)
    return b

# ------------------------------------------------------------ 4. Tushin rides into the yard
def tushin_arrives():
    b = sky_("#a9bfd0", "#dcd8c0")
    b += hill(470, "#7a8a58", 3, 30) + hill(540, "#657a48", 5, 24)
    b += rect(0, 640, W, 260, "#9a8a5c") + "".join(ell(R(k).uniform(100, 1500), R(k + 9).uniform(700, 880), 140, 12, "#8a7a4c", op(.5)) for k in range(8))
    b += house(400, 600, 1.9, "#d8c8a0", "#6a4a3a")
    b += rect(220, 470, 70, 80, "#2a3a50") + rect(560, 330, 70, 80, "#2a3a50") + circ(595, 372, 4, "#e8e0c0")
    b += tree(90, 700, 480, leaf=("#b8903a", "#c8a248", "#a8782e"), seed=4) + tree(1530, 720, 520, leaf=("#b8903a", "#c07a30", "#a8782e"), seed=7)
    b += rect(880, 360, 30, 360, "#d8cfb8") + rect(1380, 360, 30, 360, "#d8cfb8") + rect(870, 350, 50, 16, "#b8ae98") + rect(1370, 350, 50, 16, "#b8ae98")
    b += horse(1080, 830, 1.5, 1, "#1c1618")
    b += tushin(1070, 700, 1.45, 1, sit=True, arm=[(30, 40), (70, 40)])
    b += savely(1480, 860, 1.3, -1)
    b += glow(300, 380, 120, "#fff0c0", .25)
    b += rect(0, 0, W, H, "#e8c880", 0, op(.08))
    return b

# ------------------------------------------------------------ 5. Mark on the fence
def mark_fence():
    b = sky_("#6a5a78", "#c8806a", "#f0b878")
    b += glow(1100, 560, 500, "#ffd890", .6)
    b += hill(520, "#6a5a68", 2, 20) + hill(600, "#4a4a58", 4, 22)
    b += path("M0 620 Q400 660 800 640 T1600 650 L1600 720 L0 720 Z", "#8a8ca8", None, 0, op(.8))
    b += path("M0 700 Q500 690 900 720 T1600 700 L1600 900 L0 900 Z", "#4a4a30")
    b += tufts(3, 720, 880, 30, "#7a7a44")
    b += tree(200, 760, 440, leaf=("#a8782e", "#8a5a2a", "#b89038"), seed=6)
    b += fence(380, 1250, 780, 3, 120)
    b += mark(840, 740, 1.55, -1, sit=True, arm=[(20, 70), (40, 40)], tilt=-10)
    b += path("M1300 820 L1380 800 L1370 840 Z", "#e8e0c8", None, 0, op(.8))
    b += rect(0, 0, W, H, "#1a0e24", 0, op(.14))
    return b

# ------------------------------------------------------------ 6. Tushin in the grandmother's study
def tushin_study():
    b = wall("#7a6a48", "#8a7a56", "#4a3224", 650)
    b += window(1150, 100, 260, 340, sky=("#b0b8bc", "#d8d4bc"), rain=False, curtain="#6a3a3a")
    b += rect(150, 120, 240, 140, "#3a2a1c", 3) + rect(170, 140, 90, 100, "#c8a048") + rect(280, 140, 90, 100, "#a88a48")
    b += glow(215, 190, 200, "#ffc060", .3)
    b += frame(420, 150, 170, 120, "#6a5a40")
    b += table(780, 560, 600, 210, "#5a3a2a")
    b += rect(560, 536, 150, 22, "#7a2a2a", 3) + rect(580, 514, 120, 22, "#2a4a5a", 3) + rect(900, 540, 90, 12, "#efe9dc", 2)
    for i in range(4): b += line(1040 + i * 26, 548, 1040 + i * 26, 548, GOLD, 12) + path(f"M{1030+i*26} 548 q8 14 16 0", "none", GOLD, 5)
    b += candle(770, 548, .8)
    b += tatiana(700, 840, 1.85, 1, sit=True, seat="#4a3226", arm=[(20, 60), (60, 90)])
    b += tushin(1250, 840, 1.9, -1, arm2=[(-6, 56), (-12, 100)], tilt=10)
    b += rug(900, 830, 520, "#5a3030")
    return b

# ------------------------------------------------------------ 7. the wedding at the village church
def wedding():
    b = sky_("#a8c8e8", "#e8e4d0")
    b += hill(560, "#8aa060", 3, 24) + rect(0, 700, W, 200, "#7a9a54") + tufts(5, 720, 880, 40, "#5a7a3a")
    b += tree(120, 760, 560, seed=3) + tree(1500, 770, 600, seed=8, leaf=("#4a6a38", "#5a7a40", "#3a5a30"))
    # church
    b += rect(560, 330, 480, 380, "#efe9d8") + path("M540 330 L800 220 L1060 330 Z", "#8a3a3a") + rect(740, 130, 120, 210, "#efe9d8")
    b += dome(800, 130, 70, "#2f5a8a") + line(800, 0, 800, 24, GOLD, 8) + line(780, 12, 820, 12, GOLD, 6)
    b += rect(690, 430, 220, 280, "#4a2a1c") + path("M690 430 Q800 340 910 430 Z", "#4a2a1c") + rect(790, 440, 20, 270, "#2a1810")
    for xx in (590, 980): b += path(f"M{xx} 440 L{xx+40} 440 L{xx+40} 520 Q{xx+20} 540 {xx} 520 Z", "#3a4a68")
    b += rect(640, 700, 320, 20, "#cfc6b0") + rect(670, 720, 260, 18, "#bdb49e")
    # people on the steps and below
    b += marfinka(790, 830, 1.9, 1, dress="#f4f0e6", arm=[(20, 50), (34, 90)])
    b += vikentev(900, 830, 1.9, -1)
    b += tatiana(600, 770, 1.35, 1)
    b += vera(1010, 780, 1.4, -1)
    b += tushin(1090, 790, 1.4, -1)
    b += raisky(520, 800, 1.5, 1)
    for i, (x, f) in enumerate(((250, 1), (350, 1), (1250, -1), (1350, -1), (1450, -1))):
        b += (peasant if i % 2 else marina)(x, 860 + (i % 2) * 10, 1.4, f)
    b += rect(0, 0, W, H, "#ffe8a8", 0, op(.07))
    return b

# ------------------------------------------------------------ 8. departure from the porch
def departure():
    b = sky_("#b4c0c8", "#e0d4b8")
    b += hill(440, "#8a8a58", 3, 26)
    b += house(420, 560, 2.0, "#d8c8a0", "#6a4a3a")
    b += rect(0, 700, W, 200, "#9a8a60") + rect(160, 560, 520, 24, "#bdb49e") + rect(200, 584, 440, 18, "#a89e88") + rect(180, 602, 480, 20, "#968c78")
    b += tree(1500, 740, 560, leaf=("#b8903a", "#c8a248", "#a8782e"), seed=9) + tree(60, 700, 380, leaf=("#a87830", "#c8a248", "#8a5a28"), seed=2)
    # carriage
    b += rect(1050, 560, 330, 24, "#2a1a14", 4) + path("M1060 560 L1070 450 Q1200 400 1360 450 L1380 560 Z", "#2a3a4a") + path("M1070 450 Q1200 380 1370 450 L1360 470 Q1200 420 1080 470 Z", "#1c2630")
    b += circ(1110, 600, 52, "#1d1d22") + circ(1110, 600, 38, "#6a4a2a") + circ(1330, 600, 52, "#1d1d22") + circ(1330, 600, 38, "#6a4a2a")
    b += rect(1300, 380, 10, 2, "#000") + horse(1500, 790, 1.2, -1, "#6a3c24") + horse(1580, 810, 1.1, -1, "#3a2a22")
    b += egorka(1330, 690, 1.3, -1)
    b += raisky(980, 740, 1.7, 1, coat="#4a4e5c", arm=[(24, 50), (60, 70)])
    b += tatiana(560, 700, 1.6, 1)
    b += vera(680, 700, 1.7, 1)
    b += tushin(790, 700, 1.7, 1)
    b += marfinka(300, 700, 1.6, 1)
    b += vikentev(400, 700, 1.6, 1)
    b += savely(880, 760, 1.2, 1) + marina(190, 720, 1.3, 1)
    return b

# ------------------------------------------------------------ 9. Rome and the faint thought of home
def rome():
    b = sky_("#4a5a88", "#c8789a", "#f4b878")
    b += glow(900, 640, 700, "#ffd890", .6)
    b += hill(620, "#6a5a6a", 5, 18)
    # ruined arches
    arch = ""
    for k in range(5):
        x = 150 + k * 190
        arch += rect(x, 360, 190, 360, "#b89870") + path(f"M{x+34} 720 L{x+34} 520 Q{x+95} 420 {x+156} 520 L{x+156} 720 Z", "#5a4a58")
    arch += rect(130, 340, 970, 36, "#a88a62") + rect(130, 200, 180, 150, "#a88a62") + rect(840, 250, 260, 100, "#a88a62")
    b += arch
    b += rect(0, 720, W, 180, "#8a7a52") + tufts(2, 740, 880, 24, "#5a6a38")
    # stone pine
    b += rect(1380, 440, 20, 300, "#3a2a1c") + ell(1390, 420, 190, 62, "#2f4a30") + ell(1360, 380, 130, 40, "#3a5a38") + ell(1430, 460, 100, 28, "#2a4228")
    # three faint figures above the distant horizon
    ghost = g(tatiana(0, 0, 1, 1), 1120, 520, 1.5, 1, op(.3)) + g(vera(0, 0, 1, 1), 1230, 530, 1.5, 1, op(.3)) + g(marfinka(0, 0, 1, 1), 1020, 530, 1.4, 1, op(.3))
    b += ghost
    b += raisky(1150, 860, 1.9, -1, sit=True, arm=[(20, 70), (50, 30)])
    b += rect(1090, 805, 140, 14, "#8a7a62", 4)
    b += kirilov_easel(460, 800)
    b += rect(0, 0, W, H, "#2a1020", 0, op(.1))
    return b

def kirilov_easel(x, y):
    return line(x - 60, y, x - 20, y - 220, "#4a3226", 10) + line(x + 60, y, x + 20, y - 220, "#4a3226", 10) + rect(x - 70, y - 300, 140, 100, "#ece4d0", 3) + rect(x - 40, y - 280, 40, 60, "#a85a3a") + circ(x + 30, y - 250, 18, "#7a8a68")

ITEMS = [
 dict(name="s08_vera_shadow", fn=vera_shadow, part="5.IX", para=32, alt="Pale Vera stands silently by the window of the sitting room while Grandmother sits at the lamplit table and watches her.", fig={"caption": "Vera moves through the house like a shadow", "caption_ru": "Вера ходит по дому как тень"}, art_part=False),
 dict(name="s08_night_confession", fn=night_confession, part="5.X", para=15, alt="At night a lamp burns behind Vera's bed while Grandmother sits quietly on the couch and keeps watch over her.", fig={"caption": "The grandmother's night vigil", "caption_ru": "Бабушка ночью у постели Веры"}, art_part=False),
 dict(name="s08_two_letters", fn=two_letters, part="5.XII", para=6, alt="Vera sits at her table with her face in her hands, two blue envelopes from Mark lying before her, one unopened, beside a misty autumn window.", fig={"caption": "Two letters from Mark", "caption_ru": "Два письма Марка"}, art_part=False),
 dict(name="s08_tushin_arrives", fn=tushin_arrives, part="5.XV", para=1, alt="Tushin rides a black horse through the gates into the autumn yard of the manor while an old servant looks on.", fig={"caption": "Tushin rides into the yard", "caption_ru": "Тушин въезжает во двор"}, art_part=False),
 dict(name="s08_mark_fence", fn=mark_fence, part="5.XVII", para=10, alt="Mark sits alone on a wattle fence at sunset above the Volga, bent over, thinking about what he has done.", fig={"caption": "Mark alone on the fence", "caption_ru": "Марк один на плетне"}, art_part=False),
 dict(name="s08_tushin_study", fn=tushin_study, part="5.XX", para=1, alt="In Grandmother's study, with account books and keys on the desk, Tushin stands with lowered eyes before Tatiana Markovna.", fig={"caption": "Tushin before the grandmother", "caption_ru": "Тушин перед бабушкой"}, art_part=False),
 dict(name="s08_wedding", fn=wedding, part="5.XXII", para=2, alt="Marfenka in white and Vikentev stand before the village church after their wedding, with the family and villagers gathered round.", fig={"caption": "Marfenka's wedding", "caption_ru": "Свадьба Марфеньки"}, art_part=False),
 dict(name="s08_departure", fn=departure, part="5.XXIV", para=37, alt="Raisky stands by the carriage in the autumn morning while the family gathers silently on the steps of the manor to see him off.", fig={"caption": "Raisky's departure", "caption_ru": "Отъезд Райского"}, art_part=False),
 dict(name="s08_rome", fn=rome, part="5.XXV", para=21, alt="At sunset among Roman ruins Raisky sits and looks toward home, where the faint figures of Vera, Marfenka and Grandmother seem to stand on the horizon.", fig={"caption": "Rome, and thoughts of Malinovka", "caption_ru": "Рим и мысли о Малиновке"}, art_part=False),
]
if __name__ == "__main__":
    os.makedirs("art", exist_ok=True); meta = []
    for it in ITEMS:
        artlib._ids[0] = 0; open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_s08.json", "w"), ensure_ascii=False, indent=1)

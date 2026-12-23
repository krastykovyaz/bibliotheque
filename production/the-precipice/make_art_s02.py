#!/usr/bin/env python3
"""The Precipice, segment 02: 1.XV - 2.VI."""
import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

def floor_shadow(x, y, rx): return ell(x, y, rx, rx * .1, "#00000040")

def cello_window():
    b = wall("#3a3a48", "#434456", "#2a1c18", 680)
    b += window(900, 90, 420, 440, sky=("#0e1428", "#26304e"), rain=False, garden=False, curtain="#5a2a34")
    # opposite wing, seen through window
    b += rect(930, 330, 360, 200, "#2a2630") + "".join(rect(950 + i * 90, 360 + (i % 2) * 70, 50, 60, "#1a1620") for i in range(4))
    b += rect(1040, 350, 60, 80, "#ffc873") + glow(1070, 390, 120, "#ffc873", .5)
    b += g(circ(8, -26, 11, "#1a1010") + path("M-14 -14 L-8 18 L22 18 L28 -14 Z", "#1a1010") + ell(30, 4, 14, 22, "#2a1608") + line(36, -12, 38, 26, "#2a1608", 4), 1075, 430, .9)
    b += rect(0, 0, 900, 40, "#00000030")
    b += piano(280, 720, 1.5) + lamp(560, 720, 1.1, "#c8603c") + ell(560, 720, 80, 9, "#2a1810")
    b += rug(760, 800, 520, "#4a2430")
    b += raisky(760, 760, 1.9, 1, arm=[(30, 40), (46, -4)])
    b += glow(1100, 330, 500, "#8aa0d8", .18)
    return b

def easel_studio():
    b = wall("#d8cdb4", "#cbbf9f", "#6a4a32", 650)
    b += window(130, 120, 330, 380, sky=("#bcd0e4", "#eaf0f4"), rain=False, garden=False, curtain=None)
    b += rect(540, 150, 300, 20, "#00000022")
    # easel and portrait
    b += line(930, 760, 1010, 200, "#4a3220", 14) + line(1190, 760, 1110, 200, "#4a3220", 14) + line(1060, 770, 1060, 260, "#4a3220", 12)
    b += rect(900, 560, 320, 16, "#4a3220")
    b += rect(920, 220, 280, 350, GOLD, 4) + rect(934, 234, 252, 322, "#32222a")
    b += g(sofia(0, 0, 1, 1, sit=False, dress="#f4efe6") if False else sofia(0, 0, 1.0, 1), 1060, 556, .9)
    b += glow(1060, 380, 260, "#ffe4b0", .25)
    b += table(300, 640, 360, 150, "#8a6a4a") + g(rect(0, -40, 36, 40, "#c8a860") + rect(44, -26, 24, 26, "#8a3a30"), 240, 640)
    b += raisky(780, 820, 2.0, 1, arm=[(34, 40), (62, 0)])
    b += ayanov(520, 840, 1.9, 1)
    b += rect(0, 810, 1600, 90, "#00000028")
    return b

def salon():
    b = wall("#e6dfd0", "#d8d0bc", "#8a7a64", 650)
    b += window(1180, 110, 260, 400, sky=("#c4d4e2", "#eef2f4"), rain=False, garden=True, seed=9, curtain="#8a98a8")
    b += frame(240, 150, 200, 260, "#6a7a8a") + frame(520, 190, 150, 190, "#7a8a78")
    b += rug(760, 820, 640, "#8a98a8")
    b += g(rect(-190, -150, 380, 100, "#8a98a8", 24) + rect(-206, -118, 40, 90, "#7a8898", 16) + rect(166, -118, 40, 90, "#7a8898", 16) + rect(-180, -50, 16, 50, "#3a2a20") + rect(164, -50, 16, 50, "#3a2a20"), 520, 790)
    # parcel: the wrapped portrait leaning against sofa
    b += g(rect(0, -230, 150, 230, "#b8a888", 3) + rect(14, -216, 122, 200, "#d6c8a4") + line(10, -140, 140, -140, "#7a6a4a", 4), 770, 800, 1.0)
    b += sofia(1030, 790, 2.05, -1, arm=[(10, 56), (44, 70)])
    b += raisky(380, 800, 2.0, 1, arm=[(30, 56), (56, 26)])
    return b

def volga_road():
    b = vgrad(0, 0, W, 560, "#f4b86a", "#f0cfa0", "#c8d0cc") + circ(1180, 440, 70, "#ffe6a8") + glow(1180, 440, 420, "#ffd890", .6)
    b += hill(520, "#9aa88a", 3, 22) + hill(570, "#7e9470", 7, 24)
    # town on the hill with church
    for i, x in enumerate((1100, 1210, 1310, 1420)):
        b += rect(x, 470 - (i % 2) * 14, 70, 50, "#d8c8a8") + path(f"M{x-6} {472-(i%2)*14} L{x+35} {440-(i%2)*14} L{x+76} {472-(i%2)*14} Z", "#a8553e")
    b += rect(1230, 330, 34, 110, "#f0e8d4") + path("M1224 332 Q1247 270 1270 332 Z", "#4a8a6a") + circ(1247, 270, 8, GOLD) + rect(1238, 380, 18, 30, "#8a7a64")
    b += rect(0, 590, W, 310, "#8a7a52") + tufts(2, 600, 880, 40, "#6a7a3a")
    b += path("M-100 880 C300 760 700 700 1000 620 C1200 580 1400 560 1700 548 L1700 600 C1400 624 1200 650 1000 690 C700 770 300 850 -100 900 Z", "#c8a878")
    b += tree(260, 660, 360, seed=5) + tree(1500, 660, 280, seed=8)
    # tarantass
    b += horse(840, 700, .5, 1, "#7a5a40") + horse(920, 690, .5, 1, "#5a4030") + horse(1000, 682, .5, 1, "#6a5a4a")
    b += g(rect(0, -70, 200, 60, "#6a4a30", 8) + path("M20 -70 Q100 -190 180 -70 Z", "#b89a60") + circ(40, -10, 28, "#3a2a1a") + circ(40, -10, 10, "#8a7a5a") + circ(170, -10, 28, "#3a2a1a") + circ(170, -10, 10, "#8a7a5a") + line(200, -40, 240, -40, "#3a2a1a", 5), 600, 696, 1.1)
    b += raisky(930, 640, 0.0001, 1) if False else ""
    b += glow(900, 640, 200, "#ffd890", .2)
    return b

def porch():
    b = vgrad(0, 0, W, 500, "#9ec6e4", "#d8e8ee") + hill(430, "#8aa26a", 4, 20)
    b += tree(120, 640, 520, seed=11) + tree(1480, 640, 560, seed=12)
    b += rect(0, 620, W, 280, "#7e9a58") + tufts(3, 640, 880, 50, "#5a7a3c")
    b += rect(260, 190, 1080, 450, "#c9b078") + "".join(line(260, 200 + k * 28, 1340, 200 + k * 28, "#00000012", 3) for k in range(16))
    b += path("M230 196 L800 40 L1370 196 Z", "#7a4a3a") + rect(230, 190, 1140, 14, "#4a2e22")
    for x in (330, 470, 1060, 1200):
        b += rect(x, 300, 90, 130, "#4a5a6a") + line(x + 45, 300, x + 45, 430, "#e8e0cc", 6) + line(x, 365, x + 90, 365, "#e8e0cc", 6) + rect(x - 8, 292, 106, 10, "#e8e0cc")
    b += rect(660, 420, 280, 220, "#a8905e") + rect(640, 400, 320, 24, "#e8e0cc") + rect(700, 350, 200, 60, "#a8905e", 0)
    b += rect(720, 450, 160, 190, "#4a2e22") + rect(640, 640, 320, 24, "#8a7a64") + rect(610, 664, 380, 24, "#8a7a64") + rect(580, 688, 440, 24, "#7a6a54")
    b += rect(0, 700, W, 200, "#b49a6a", e=op(.0)) + path("M500 900 L560 712 L1060 712 L1140 900 Z", "#c8b080")
    b += tatiana(760, 700, 2.0, 1, arm=[(30, 40), (66, 10)], arm2=[(40, 46), (70, 6)])
    b += raisky(930, 790, 2.1, -1, arm=[(30, 30), (-6, -6)])
    b += yakob(1180, 800, 1.6, -1)
    for i, x in enumerate((300, 380, 440)):
        b += g(ell(0, -28, 28, 18, "#f4f0e6") + path("M20 -34 Q36 -70 30 -52", "none", "#f4f0e6", 8) + circ(34, -64, 8, "#f4f0e6") + path("M40 -64 l12 3 l-12 3 Z", "#e09a3a"), x, 840 - i * 14, 1.1)
    return b

def study():
    b = wall("#8a7258", "#7a6248", "#4a3022", 660)
    b += window(1150, 110, 280, 340, sky=("#a8c0d8", "#e4ecf0"), rain=False, garden=True, seed=4, curtain="#4a6a52")
    b += frame(260, 140, 170, 230, "#5a6a58")
    # shelves with ledgers and keys
    b += rect(520, 120, 420, 400, "#4a3022") + "".join(rect(536, 150 + k * 120, 388, 12, "#2a1a12") + "".join(rect(540 + j * 36, 100 + k * 120 + 12, 28, 44, ["#6a2a2a", "#3a4a5a", "#8a6a30", "#4a5a3a"][(j + k) % 4]) for j in range(10)) for k in range(3))
    b += g(line(0, 0, 0, 40, "#8a6a30", 3) + circ(0, 50, 10, "#c79a4a") + rect(-3, 56, 6, 24, "#c79a4a"), 840, 410)
    b += table(560, 600, 640, 170, "#4a6a52")
    b += g(rect(0, -14, 150, 14, "#7a5a30") + "".join(line(14 + k * 22, -14, 14 + k * 22, -70, "#3a2a1a", 3) for k in range(6)) + "".join(circ(14 + k * 22, -30 - (k % 3) * 14, 8, "#e8dcb8") for k in range(6)), 640, 600)
    b += rect(840, 575, 130, 24, "#6a2a2a") + rect(850, 560, 110, 18, "#3a4a5a") + rect(380, 588, 110, 14, "#e8dcb8")
    b += tatiana(380, 800, 2.1, 1, arm=[(30, 40), (64, 0)])
    b += g(rect(0, -140, 190, 20, "#5a2a34", 8) + rect(-14, -120, 220, 110, "#6a2a38", 18) + rect(-18, -190, 40, 100, "#6a2a38", 14) + rect(10, -10, 14, 40, "#2a1a12") + rect(170, -10, 14, 40, "#2a1a12"), 1130, 800, 1.4)
    b += raisky(1250, 800, 1.7, -1, sit=True, arm=[(20, 50), (-20, 20)])
    b += lamp(960, 599, .0001, halo=False) if False else ""
    b += glow(1150, 280, 360, "#fff0c0", .25)
    return b

def cliff_view():
    b = vgrad(0, 0, W, 560, "#7eb4e0", "#cfe4f0", "#f0e8d4")
    b += "".join(ell(300 + k * 340, 120 + (k % 2) * 60, 140, 26, "#ffffff", op(.7)) for k in range(5))
    b += rect(0, 470, W, 14, "#6a8a5a") + hill(480, "#7a9a6a", 2, 12)
    b += rect(0, 484, W, 200, "#4a7aa8") + "".join(line(100 + k * 130, 520 + (k * 37) % 120, 190 + k * 130, 520 + (k * 37) % 120, "#9ac0dc", 4, op(.7)) for k in range(12))
    b += g(path("M-60 0 L-30 20 L60 20 L90 0 Z", "#3a2a1a") + line(0, 0, 0, -110, "#3a2a1a", 5) + path("M0 -104 L60 -10 L0 -10 Z", "#f0e8d4"), 880, 600, .9)
    # near ground, the edge of the cliff, wooded precipice on the left
    b += path("M0 560 C300 600 600 640 900 700 C1200 760 1450 820 1600 900 L0 900 Z", "#6a8a4a")
    b += path("M0 620 C300 650 500 700 640 780 C720 830 760 880 800 900 L0 900 Z", "#2a3a28")
    b += tree(120, 700, 440, leaf=("#2a4a2c", "#34562e", "#1e3a24"), seed=21) + tree(380, 770, 360, leaf=("#2a4a2c", "#34562e", "#1e3a24"), seed=22) + tree(600, 840, 280, leaf=("#2a4a2c", "#34562e", "#1e3a24"), seed=23)
    b += g(rect(-60, -120, 120, 120, "#6a4a30") + path("M-80 -118 L0 -170 L80 -118 Z", "#4a3224") + rect(-30, -90, 60, 90, "#1e1810") + line(-60, -60, 60, -60, "#3a2a1a", 5), 540, 780, .9)
    b += tufts(5, 760, 890, 40, "#4a6a30")
    b += raisky(1180, 840, 1.55, -1, arm=[(18, 50), (6, 76)])
    b += marfinka(1310, 850, 1.55, -1, arm=[(14, 56), (-4, 92)])
    return b

def kozlov_dinner():
    b = wall("#b8a47a", "#a8946a", "#5a3a28", 650)
    b += window(130, 130, 260, 320, sky=("#bcd0e4", "#eef2f4"), rain=False, garden=False, curtain="#8a3a3a")
    b += frame(1290, 170, 170, 220, "#4a5a50")
    b += rug(800, 830, 600, "#6a3a3a")
    b += table(800, 560, 700, 220, "#f0e8d4")
    b += samovar(560, 560, .9) + plate(780, 556, "#b8602c", .9) + plate(980, 560, "#c89048", .9) + cup(880, 566) + g(rect(-8, -70, 16, 70, "#3a4a30", 4), 700, 560)
    b += lamp(1130, 560, .8, "#c8603c", halo=False)
    b += kozlov(880, 790, 1.9, 1, sit=True, seat="#5a3a28", arm=[(30, 50), (80, 30)])
    b += ulyana(1220, 830, 1.9, -1, arm=[(20, 50), (-10, 20)])
    b += raisky(400, 830, 1.9, 1, sit=True, seat="#5a3a28")
    return b

ITEMS = [
 dict(name="s02_cello_window", fn=cello_window, part="1.XV", para=13, alt="Raisky at his open window at night listens to a cello playing from a lit window across the yard, and the music moves him.",
      fig={"caption": "The cello across the yard", "caption_ru": "Виолончель за окном"}, art_part=False),
 dict(name="s02_portrait_easel", fn=easel_studio, part="1.XVII", para=25, alt="In his studio Raisky shows the new portrait of Sofia on the easel to his plump friend Ayanov.",
      fig={"caption": "The portrait of Sofia", "caption_ru": "Портрет Софьи"}, art_part=False),
 dict(name="s02_sofia_salon", fn=salon, part="1.XVIII", para=19, alt="Raisky brings the wrapped portrait to Sofia in her pale drawing room, and the two stand apart in a tense talk.",
      fig={"caption": "Raisky brings the portrait", "caption_ru": "Райский привез портрет"}, art_part=False),
 dict(name="s02_volga_road", fn=volga_road, part="2.I", para=1, alt="At sunset a tarantass drawn by three thin horses rolls down a dusty road toward a Volga town with a white church.",
      fig=None, art_part=True),
 dict(name="s02_grandmother_porch", fn=porch, part="2.I", para=37, alt="On the porch of the old wooden manor the grandmother and Raisky meet at last, with geese in the yard and a footman watching.",
      fig={"caption": "Home at Malinovka", "caption_ru": "Дома, в Малиновке"}, art_part=False),
 dict(name="s02_grandmother_study", fn=study, part="2.II", para=1, alt="In her study with account books, an abacus and keys, the grandmother talks estate business with Raisky, who yawns on the sofa.",
      fig={"caption": "The grandmother's accounts", "caption_ru": "Бабушкины счёты"}, art_part=False),
 dict(name="s02_garden_cliff", fn=cliff_view, part="2.III", para=115, alt="Raisky and Marfenka walk to the cliff above the Volga, with the wooded Precipice and an old arbour beside them.",
      fig={"caption": "To the cliff above the Volga", "caption_ru": "К обрыву над Волгой"}, art_part=False),
 dict(name="s02_kozlov_dinner", fn=kozlov_dinner, part="2.VI", para=25, alt="At dinner in the small flat the absent-minded teacher Kozlov eats, while his quick young wife Ulyana looks at Raisky.",
      fig={"caption": "Dinner at the Kozlovs'", "caption_ru": "Обед у Козловых"}, art_part=False),
]
if __name__ == "__main__":
    os.makedirs("art", exist_ok=True); meta = []
    for it in ITEMS:
        artlib._ids[0] = 0; open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_s02.json", "w"), ensure_ascii=False, indent=1)

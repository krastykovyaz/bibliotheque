#!/usr/bin/env python3
"""Picture maker 04: War and Peace 2.1.V - 2.2.XX. Run: python3 make_art_w04.py"""
import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

def snow_ground(y, col1="#e8eef4", col2="#cfd9e6"):
    return vgrad(0, y, W, H - y, col1, col2)

def bare_tree(x, base, h, col="#3a3040", seed=1):
    r = R(seed)
    b = path(f"M{x-8} {base} L{x-3} {base-h} L{x+4} {base-h} L{x+9} {base} Z", col)
    for i in range(7):
        yy = base - h * r.uniform(.35, .95); d = r.choice([-1, 1])
        b += path(f"M{x} {yy:.0f} q{d*30} {-20} {d*r.uniform(40, 90):.0f} {-r.uniform(30, 80):.0f}", "none", col, 4)
    return b

def fir(x, base, h, col="#2e4a44", snow="#eef2f6"):
    b = rect(x - 5, base - 14, 10, 14, "#2a2018")
    for i in range(4):
        w = h * (.32 - i * .06); yy = base - 14 - i * h * .24
        b += path(f"M{x-w:.0f} {yy:.0f} L{x:.0f} {yy-h*.34:.0f} L{x+w:.0f} {yy:.0f} Z", col) + path(f"M{x-w*.6:.0f} {yy-h*.12:.0f} L{x:.0f} {yy-h*.34:.0f} L{x+w*.6:.0f} {yy-h*.12:.0f} Z", snow, e=op(.75))
    return b

def sleigh(x, y, s=1.0, flip=1, body="#6a3a2a"):
    b = path("M-90 -30 L90 -30 L100 -70 L-80 -70 Z", body) + path("M-80 -70 C-70 -110 -10 -110 0 -70 Z", "#3a2a24") + path("M-110 0 C-40 8 60 8 120 -26", "none", "#2a2024", 8) + line(-70, -30, -70, -4, "#2a2024", 6) + line(60, -30, 60, -8, "#2a2024", 6)
    return g(b, x, y, s, flip)

def snowfall(seed, n, y0=0, y1=H):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(y0, y1), r.uniform(1.5, 3.5), "#ffffff", op(f"{r.uniform(.4, .9):.2f}")) for _ in range(n))

# ---------------------------------------------------------------- 1. the duel in the snowy wood
def w04_duel():
    b = vgrad(0, 0, W, 520, "#b9c3d0", "#dcd8d8", "#f0dcc8") + glow(1150, 420, 380, "#fff0d0", .55)
    b += hill(470, "#c9d0dc", 4, 14) + snow_ground(500, "#e6ecf2", "#cdd8e4")
    for i, x in enumerate((60, 240, 420, 1000, 1180, 1360, 1520)):
        b += bare_tree(x, 500 + (i % 3) * 14, 260 + (i * 37) % 120, "#4a404c", seed=i + 3)
    b += "".join(fir(x, 520, 200 + (x % 60), "#3a5a54") for x in (110, 330, 1110, 1450))
    b += rect(0, 470, W, 70, "#f4efe8", 0, op(.35))   # mist
    # trodden tracks, barriers (sabres in snow)
    b += path("M420 780 C560 760 700 740 820 726", "none", "#b8c2d0", 14, op(.7)) + path("M1180 780 C1050 762 940 746 840 730", "none", "#b8c2d0", 14, op(.7))
    b += line(600, 770, 600, 700, "#7a7a86", 4) + line(1020, 760, 1020, 694, "#7a7a86", 4)
    b += pierre(430, 790, 1.0, 1, arm=[(26, 40), (60, 62)]) + dolokhov(1180, 780, .98, -1, arm=[(14, 50), (50, 56)])
    b += denisov(840, 640, .55, 1)
    b += sleigh(250, 640, .6) + sleigh(1400, 630, .6, -1, "#3a4a5a")
    b += snowfall(3, 60)
    return b

# ---------------------------------------------------------------- 2. Bald Hills, Lise and Marya
def w04_lise():
    b = wall("#b9a47e", "#a8926a", "#4a2e22", 640)
    b += window(1000, 120, 330, 330, ("#9aa6b4", "#c8ced4"), rain=False, curtain="#6a4a4a", garden=True, seed=7)
    b += rug(560, 790, 520, "#7a3a36")
    b += frame(220, 140, 200, 150, "#566456") + frame(1420, 180, 110, 150, "#4a5a60")
    b += rect(130, 450, 210, 190, "#4a3228", 8) + rect(150, 390, 170, 70, "#5a4036", 8)    # stove-ish cabinet
    # divan with Lise lying on pillows
    b += rect(470, 560, 430, 120, "#7a5a4a", 18) + rect(450, 480, 70, 200, "#6a4a3c", 20) + ell(560, 550, 70, 34, "#f4efe2") + ell(690, 556, 60, 30, "#efe6d2")
    lise = woman(700, 700, 1.15, 1, dress="#e8e0d0", hair="#2a1c18", style="bun", sit=True, seat=None, wide=1.15)
    b += lise
    b += marya(520, 840, 1.2, 1, sit=False, tilt=0)
    b += table(1180, 640, 260, 200, "#8a6a4a") + lamp(1180, 640, 1.0, "#c8603c")
    b += g(rect(-60, -120, 120, 6, "#6a5a40") + rect(-52, -112, 104, 70, "#e8e0d0") + path("M-30 -100 q20 20 40 0 M-10 -80 q20 14 36 -6", "none", "#c8503c", 4), 1040, 780, 1.0) # embroidery frame
    b += glow(1180, 500, 500, "#ffc873", .25)
    return b

# ---------------------------------------------------------------- 3. Iogel's ball
def w04_ball():
    b = wall("#d8d0b8", "#c8bea0", "#b88a52", 600)
    # parquet floor lighter
    b += vgrad(0, 600, W, 300, "#c89a5a", "#8a5e34")
    for x in (300, 800, 1300):
        b += rect(x - 3, 0, 6, 150, "#4a3a2a") + ell(x, 160, 120, 40, "#e8c06a", op(.35)) + ell(x, 150, 70, 22, "#c79a4a")
        b += "".join(candle(x + dx, 150, .45) for dx in (-80, -40, 0, 40, 80))
    for x in (120, 520, 1060, 1480):
        b += rect(x, 180, 70, 300, "#f2ecda", 4) + rect(x + 8, 188, 54, 284, "#a8b8c8", 3)
    b += glow(800, 300, 800, "#fff0c0", .35)
    # old ladies on chairs at the left, mothers
    b += rect(60, 620, 380, 30, "#6a3a3a", 8)
    b += countess_rostov(200, 690, .95, 1)
    b += anna_pavlovna(330, 690, .9, 1, dress="#6a7a58")
    # dancers
    b += denisov(780, 810, 1.25, 1, arm=[(30, 40), (70, 30)]) + natasha(930, 810, 1.15, -1, dress="#f4efe8", arm=[(-26, 40), (-62, 26)], girl=False)
    b += nikolai(1180, 760, 1.0, -1) + sonya(1290, 760, 1.0, 1, dress="#f4efe8")
    b += woman(560, 770, 1.0, 1, dress="#d8a8b8", hair="#3a2418") + man(640, 770, 1.0, -1, coat="#2a3a58", hair="#5a3a24")
    b += woman(1450, 760, .95, -1, dress="#a8c0d8", hair="#c8a468") + man(1380, 760, .95, 1, coat="#3a4a3a", hair="#2a1c14")
    return b

# ---------------------------------------------------------------- 4. Torzhok post station (Part opener)
def w04_torzhok():
    b = vgrad(0, 0, W, 620, "#3c4670", "#7a7aa0", "#e8b890") + glow(250, 560, 300, "#ffd8a0", .5)
    b += hill(540, "#6a6a8a", 5, 20) + snow_ground(580, "#dde4f0", "#a8b4cc")
    b += "".join(fir(x, 600 + (x % 40), 220 + (x % 70), "#26403c") for x in (60, 180, 1380, 1500, 1580))
    # the post house
    b += rect(560, 380, 560, 240, "#a88a62") + path("M530 384 L640 290 L1040 290 L1150 384 Z", "#f0f2f6") + path("M530 384 L1150 384 L1130 400 L550 400 Z", "#d4dae6")
    b += rect(880, 340, 40, 60, "#6a4a38")  # chimney
    b += "".join(rect(x, 450, 70, 80, "#ffc873") + line(x + 35, 450, x + 35, 530, "#5a4030", 4) + glow(x + 35, 490, 160, "#ffc873", .4) for x in (620, 760, 940))
    b += rect(1030, 470, 56, 150, "#4a3024") + rect(540, 610, 600, 12, "#e4eaf4")
    b += rect(700, 300, 6, 0, "#fff")
    # striped post barrier & sign post
    b += rect(1250, 460, 12, 160, "#5a4a42") + "".join(rect(1250, 460 + i * 28, 90, 14, "#efeadc" if i % 2 else "#2a2024") for i in range(0, 3)) 
    b += sleigh(300, 690, 1.3, 1, "#6a3a2a")
    b += horse(1330, 760, .8, -1, "#4a3224") + horse(1470, 790, .75, -1, "#7a6a58")
    b += peasant(1020, 770, 1.0, 1, coat="#7a6a5a") 
    b += pierre(820, 820, 1.2, 1)
    b += path("M0 800 C300 780 600 790 900 830 C1200 860 1400 850 1600 860 L1600 900 L0 900 Z", "#c8d0e0", e=op(.8)) + snowfall(9, 50)
    return b

# ---------------------------------------------------------------- 5. the lodge
def w04_lodge():
    b = vgrad(0, 0, W, H, "#1a1218", "#2a1c1e", "#0e0a0e")
    b += rect(0, 620, W, 280, "#1c1214") + glow(800, 380, 900, "#ffb860", .22)
    # banners / dark drapes
    b += path("M0 0 L260 0 L200 520 L0 520 Z", "#2a1a22") + path("M1600 0 L1340 0 L1400 520 L1600 520 Z", "#2a1a22")
    b += rect(700, 120, 200, 130, "#241a22", 4) + path("M720 240 L800 150 L880 240 Z", "none", GOLD, 5) + circ(800, 205, 14, "none", f'stroke="{GOLD}" stroke-width="4"')
    # long table with black cloth (perspective)
    b += path("M300 600 L1300 600 L1420 720 L180 720 Z", "#0e0a10") + ell(800, 600, 500, 26, "#1a1218") + path("M180 720 L1420 720 L1400 900 L200 900 Z", "#120c12")
    for x in (420, 640, 800, 960, 1180):
        b += candle(x, 600, .9)
    b += g(rect(-40, -34, 80, 34, "#d8d0b8") + rect(-50, -8, 100, 8, "#8a7a5a") + line(-14, -34, -14, -60, "#efe8d0", 6), 800, 560, 1.0)  # skull-free: a book and a trowel-ish lump
    # brothers in black with white aprons
    xs = [330, 470, 620, 980, 1130, 1270]
    for i, x in enumerate(xs):
        b += man(x, 700, 1.25, 1 if x < 800 else -1, coat="#14121a", trousers="#14121a", hair=["#6a6a6a", "#2a2018", "#a8a8a8"][i % 3], apron=True, beard=None)
    b += man(800, 560, 1.05, 1, coat="#14121a", trousers="#14121a", hair="#8a8478", apron=True, style="bald")  # the Grand Master beyond the table
    b += pierre(800, 840, 1.45, 1, coat="#c8c0b0", arm=[(-6, 50), (-24, 80)], arm2=[(0, 50), (10, 90)])
    return b

# ---------------------------------------------------------------- 6. the ferry
def w04_ferry():
    b = vgrad(0, 0, W, 520, "#6a86b8", "#e8a47a", "#f8d8a0") + glow(1150, 470, 520, "#ffe8b0", .75)
    b += path("M0 470 C200 440 400 470 600 450 C900 430 1200 470 1600 450 L1600 520 L0 520 Z", "#54703e") + "".join(tree(x, 480, 120 + (x % 50), "#2e2018", ("#3f5a34", "#4e6a3a", "#33482c"), seed=x % 17) for x in (60, 150, 1380, 1500))
    b += vgrad(0, 500, W, 400, "#a8c0d8", "#6e8aa8", "#4a6684")
    b += path("M0 560 C300 540 600 570 900 548 C1200 530 1400 560 1600 540", "none", "#f8e2b0", 4, op(.6)) + path("M300 650 C600 630 900 660 1300 630", "none", "#f8e2b0", 3, op(.4)) + path("M100 740 C500 720 900 748 1500 724", "none", "#d8e8f4", 3, op(.4))
    b += path("M300 640 L1200 640 L1260 790 L240 790 Z", "#7a5a3a") + path("M240 790 L1260 790 L1250 820 L250 820 Z", "#4a3426") + "".join(line(x, 640, x - 12, 790, "#4a3426", 4) for x in range(340, 1200, 120))
    b += rect(280, 600, 960, 22, "#4a3426")  # rail beam
    for x in (300, 1220): b += rect(x - 6, 560, 12, 80, "#3a2a20")
    # carriage with horses
    b += rect(800, 530, 170, 80, "#2c3a58", 14) + path("M790 530 C800 480 970 480 980 530 Z", "#1a1e2c") + circ(840, 620, 40, "#2a2024") + circ(940, 620, 40, "#2a2024") + circ(840, 620, 12, "#b58a42") + circ(940, 620, 12, "#b58a42")
    b += horse(1090, 650, .85, -1, "#5a3a28") + horse(1190, 650, .8, -1, "#8a6a4a")
    b += peasant(380, 790, 1.05, 1, coat="#6a6050", arm=[(20, 50), (60, 30)])
    b += andrei(560, 790, 1.25, 1, coat="#5a5a60", arm=[(14, 56), (50, 40)]) + pierre(660, 790, 1.2, 1, arm=[(30, 60), (60, 50)], arm2=[(-10, 60), (4, 100)])
    return b

# ---------------------------------------------------------------- 7. the hospital at Tilsit
def w04_hospital():
    b = rect(0, 0, W, 620, "#c8c4b0") + "".join(rect(x, 0, 6, 620, "#b8b4a0") for x in range(60, W, 190))
    b += vgrad(0, 620, W, 280, "#7a6a54", "#3a2e24") + rect(0, 570, W, 50, "#00000025")
    b += window(1100, 100, 320, 300, ("#c8d4e0", "#e8ece4"), rain=False, curtain=None, garden=False)
    b += window(130, 110, 240, 260, ("#c8d4e0", "#e8ece4"), rain=False, curtain=None, garden=False)
    b += glow(1260, 260, 420, "#fff6d8", .4)
    # iron beds in a row
    def bed(x, y, sleeper=True):
        out = rect(x - 130, y - 80, 260, 22, "#3a3a44") + rect(x - 130, y - 140, 14, 140, "#3a3a44") + rect(x + 116, y - 120, 14, 120, "#3a3a44")
        out += rect(x - 120, y - 66, 240, 50, "#e8e4d4", 10) + rect(x - 120, y - 40, 240, 30, "#7a8a9a", 8)
        out += ell(x - 90, y - 76, 38, 16, "#f4efe2")
        if sleeper: out += circ(x - 88, y - 88, 14, SKIN)
        return out
    b += bed(1330, 700) + bed(1110, 600, False)
    b += bed(400, 700, False) + bed(190, 610, True)
    # Denisov's bed centre: blanket over the head, sitting up
    b += bed(800, 760, False)
    b += ell(740, 676, 44, 34, "#6a6a70") + circ(742, 650, 26, SKIN) + path("M718 646 C722 618 764 618 768 646 Z", "#14101a") + path("M726 662 Q742 670 760 660", "none", "#14101a", 5)
    b += tushin(980, 810, 1.1, -1)
    b += nikolai(560, 830, 1.35, 1, arm=[(10, 60), (30, 110)])
    b += table(1230, 780, 160, 120, "#9a8a6a") + g(rect(-40, -30, 80, 8, "#efe8d0") + rect(-30, -22, 60, 10, "#e8e0c8"), 1230, 780, 1.0)
    return b

ITEMS = [
 dict(name="w04_duel", fn=w04_duel, part="2.1.V", en=4, alt="Two men walk toward each other through deep snow in a misty winter wood at dawn while a hussar stands between and sleighs wait aside.",
      fig={"caption": "The duel in the snow", "caption_ru": "Дуэль на снегу"}, art_part=False),
 dict(name="w04_lise", fn=w04_lise, part="2.1.VII", en=14, alt="In a quiet room at Bald Hills the young princess rests with her embroidery while Princess Marya stands near, hiding her grief.",
      fig={"caption": "Marya hides the news", "caption_ru": "Мари скрывает известие"}, art_part=False),
 dict(name="w04_ball", fn=w04_ball, part="2.1.XII", en=15, alt="A candlelit Moscow ballroom where a hussar dances the mazurka with a girl in white while mothers watch and young couples turn.",
      fig={"caption": "Iogel's ball: the mazurka", "caption_ru": "Мазурка на балу"}, art_part=False),
 dict(name="w04_torzhok", fn=w04_torzhok, part="2.2.I", en=0, alt="A snowy post station at dusk with lit windows, a sleigh and horses, and a large man in spectacles standing in the road.",
      fig={"caption": "The Torzhok post station", "caption_ru": "Торжокская станция"}, art_part=True),
 dict(name="w04_lodge", fn=w04_lodge, part="2.2.IV", en=2, alt="In a dark candlelit chamber a man in a pale shirt stands before a long black table where brethren in white aprons sit.",
      fig={"caption": "Initiation in the lodge", "caption_ru": "Посвящение в ложе"}, art_part=False),
 dict(name="w04_ferry", fn=w04_ferry, part="2.2.XII", en=10, alt="Two friends stand on a ferry raft crossing a flooded river at sunset, a carriage and horses beside them.",
      fig={"caption": "Crossing the flooded river", "caption_ru": "Переправа через разлив"}, art_part=False),
 dict(name="w04_hospital", fn=w04_hospital, part="2.2.XVIII", en=3, alt="In a crowded hospital ward a hussar officer stands by the bed of his wounded friend, who lies half hidden under a blanket.",
      fig={"caption": "Denisov in hospital", "caption_ru": "Денисов в госпитале"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it["fn"]()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_w04.json", "w"), ensure_ascii=False, indent=1)

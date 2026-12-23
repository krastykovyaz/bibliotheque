#!/usr/bin/env python3
"""Oblomov, segment 03 (2.I-2.V): six illustrations."""
import os, json, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import artlib
from artlib import *
from chars import *

def sofa(x, y, w=520, col="#6a5a3a", cush="#8a7448"):
    """(x, y) = floor under the middle of the sofa."""
    b = ell(x, y + 6, w * .56, 20, "#00000040")
    b += rect(x - w / 2, y - 190, w, 150, col, 14) + rect(x - w / 2 - 26, y - 150, 40, 140, col, 14) + rect(x + w / 2 - 14, y - 150, 40, 140, col, 14)
    b += rect(x - w / 2 + 14, y - 80, w - 28, 50, cush, 12) + rect(x - w / 2 + 10, y - 40, w - 20, 40, "#4a3c26", 6)
    b += rect(x - w / 2 + 40, y - 6, 20, 14, "#2a1c10") + rect(x + w / 2 - 60, y - 6, 20, 14, "#2a1c10")
    return b

def cobweb(x, y, s=1.0, flip=1):
    b = "".join(line(0, 0, flip * 90 * s, i * 30 * s, "#d8d4c8", 1.5, op(.55)) for i in range(0, 4))
    b += path(f"M{flip*30*s} 0 Q{flip*34*s} {34*s} 0 {34*s}", "none", "#d8d4c8", 1.5, op(.5)) + path(f"M{flip*60*s} 0 Q{flip*62*s} {62*s} 0 {64*s}", "none", "#d8d4c8", 1.5, op(.5))
    return g(b, x, y)

def slippers(x, y, flip=1):
    return g(ell(0, 0, 26, 9, "#4a2a22") + ell(46, 2, 24, 8, "#4a2a22"), x, y, 1, flip)

def chair(x, y, s=1.0, flip=1, col="#5a3a22"):
    return g(rect(-40, -100, 90, 14, col, 4) + rect(-36, -86, 10, 86, "#2a1a10") + rect(36, -86, 10, 86, "#2a1a10") + rect(-44, -230, 12, 134, col, 4) + rect(-44, -230, 70, 12, col, 4), x, y, s, flip)

def plain_man(x, y, s, flip, coat, hair, **k):
    return man(x, y, s, flip, coat=coat, hair=hair, trousers="#3a2a22", **k)

def peasant_m(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#7a6a50")
    return man(x, y, s, flip, trousers="#4a3e30", hair="#6a4a2a", style="short", beard=("#6a4a2a", 18), **k)

def peasant_w(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#a04a42")
    return woman(x, y, s, flip, hair="#8a6a4a", style="scarf", **k)

# 1 ------------------------------------------------ Verkhlevo, the boy brought home
def verkhlevo_garden():
    b = vgrad(0, 0, W, 520, "#a8cdea", "#dfe8e0", "#f2e6c0")
    b += glow(1250, 150, 380, "#fff2b8", .55)
    b += hill(470, "#9ab084", 3, 22) + hill(520, "#7e9a68", 7, 18)
    b += rect(0, 540, W, 360, "#6a8a4a") + vgrad(0, 540, W, 360, "#7c9a56", "#4e6c36")
    b += tufts(5, 560, 880, 60, "#8aa860")
    b += house(1200, 560, 1.45, "#e0d4b4", "#8a4a36")
    b += tree(160, 600, 400, "#3a2a1c", ("#3f6a34", "#52763a", "#355a2e"), 4) + tree(520, 560, 300, "#3a2a1c", ("#4a7438", "#5a8442", "#3a6030"), 9)
    # fence
    for x in range(0, 1000, 70): b += rect(x, 560, 12, 70, "#a88a58") 
    b += rect(0, 580, 1000, 10, "#a88a58") + rect(0, 612, 1000, 10, "#a88a58")
    # the father (German manager) with a pipe under the tree, the mother knitting
    b += chair(330, 740, 1.5, 1, "#8a6a3a")
    b += man(330, 740, 1.5, 1, coat="#3a4a5a", trousers="#4a4a50", hair="#c8a860", style="short", moust="#c8a860", sit=True, arm=[(20, 66), (46, 60)])
    b += path("M420 612 q24 -10 30 -34", "none", "#c8c8c8", 4, op(.6)) + circ(452, 572, 7, "#d8d8d0", op(.5)) + circ(462, 548, 11, "#d8d8d0", op(.4))
    b += chair(160, 760, 1.5, 1, "#8a6a3a")
    b += woman(160, 760, 1.5, 1, dress="#6a4a5a", hair="#6a4a34", style="scarf", sit=True, arm=[(10, 56), (50, 90)], arm2=[(0, 58), (40, 92)])
    b += ell(222, 640, 28, 16, "#d8d0b8") + line(206, 640, 244, 626, "#b8a888", 3)
    # the crowd bursts in with Andryusha
    b += peasant_m(820, 800, 1.5, 1) + peasant_w(930, 840, 1.55, 1, dress="#4a6a8a") + peasant_m(1010, 780, 1.4, 1, coat="#8a4a40")
    b += peasant_w(720, 870, 1.5, 1) + child(640, 880, 1.7, -1, col="#c8c0a8", hair="#c8a860", arm=[(14, 50), (50, 20)])
    b += child(1100, 870, 1.5, -1, col="#8a7a5a", hair="#6a4a2a")
    b += ell(640, 884, 26, 5, "#4a3a22", op(.4))
    b += ell(1200, 100, 150, 30, "#ffffff", op(.6)) + ell(1400, 150, 110, 24, "#ffffff", op(.5)) + ell(500, 90, 120, 24, "#ffffff", op(.5))
    return b

# 2 ------------------------------------------------ Andrei rides out to the town
def ride_out():
    b = vgrad(0, 0, W, 540, "#9cb4d4", "#e6c8a0", "#f6dfa8")
    b += glow(300, 420, 420, "#ffe2a0", .6)
    b += hill(420, "#8a8a6a", 11, 24) + hill(480, "#6a7e50", 5, 20)
    b += rect(0, 540, W, 360, "#6a7a46") + vgrad(0, 540, W, 360, "#8a8a52", "#4a5430")
    # the road, curving to the horizon
    b += path("M980 900 C900 760 1000 640 1150 580 C1250 540 1340 520 1600 500 L1600 540 C1380 570 1320 600 1250 640 C1180 700 1200 800 1320 900 Z", "#b89a66")
    b += path("M980 900 C900 760 1000 640 1150 580 C1250 540 1340 520 1600 500", "none", "#8a6e46", 5, op(.6))
    # village gate and fence at left
    b += rect(0, 560, 560, 12, "#a88a58") + rect(0, 600, 560, 12, "#a88a58") + "".join(rect(x, 520, 14, 110, "#8a6a3a") for x in range(20, 560, 80))
    b += rect(520, 480, 26, 200, "#6a4a28") + rect(760, 480, 26, 200, "#6a4a28") + rect(500, 470, 300, 26, "#6a4a28")
    b += house(210, 560, 1.1, "#e0d4b4", "#8a4a36")
    b += tree(1380, 560, 330, "#3a2a1c", ("#4a7438", "#5a8442", "#3a6030"), 14)
    # the group: father, mother, neighbours near the gate
    b += man(150, 800, 1.7, 1, coat="#3a4a5a", trousers="#4a4a50", hair="#c8a860", style="short", moust="#c8a860", arm=[(12, 60), (40, 40)])
    b += woman(300, 830, 1.7, 1, dress="#6a4a5a", hair="#6a4a34", style="scarf", arm=[(14, 54), (30, 20)], arm2=[(0, 50), (10, 24)])
    b += peasant_m(430, 800, 1.5, 1) + peasant_w(520, 850, 1.5, 1) + peasant_m(610, 790, 1.4, 1, coat="#8a4a40")
    # the horse and the boy
    b += horse(920, 850, 1.5, 1, "#6a3c24")
    b += g(rect(-4, -4, 66, 12, "#4a3020", 4) + rect(2, -34, 46, 32, "#8a6a3a", 6), 900, 850 - 205, 1.0)  # saddle bags
    b += vanya(930, 850 - 190, 1.8, 1, sit=True, arm=[(14, 40), (44, 30)])
    b += path("M1064 548 q40 -20 60 6", "none", "#2a2a2c", 3)
    return b

# 3 ------------------------------------------------ the dusty study, Stolz arrives
def study_room(dusk=False):
    sky = ("#d8c890", "#f0dca8") if not dusk else ("#c8703c", "#f0a860")
    b = wall("#8a7a58", "#7a6a48", "#4a3226", 640)
    b += window(1080, 130, 320, 330, sky, rain=False, curtain="#6a5a40", garden=False)
    b += glow(1240, 300, 520, "#fff0b8" if not dusk else "#ff9a58", .35)
    b += cobweb(1000, 70, 1.8, 1) + cobweb(0, 0, 2.0, 1)
    b += frame(240, 140, 140, 190, "#6a6a58") + frame(450, 160, 120, 150, "#5a6a58")
    b += rug(740, 800, 560, "#5a3a3c")
    return b

def study_one():
    b = study_room()
    b += sofa(380, 700, 560)
    b += oblomov(380, 690, 1.65, 1, sit=True, arm=[(14, 60), (50, 110)], arm2=[(-10, 60), (-30, 120)])
    b += slippers(250, 716)
    # the round dusty table, with plates and the empty inkwell
    b += table(800, 560, 280, 190, "#c9bfa6") + plate(740, 556, "#b09050", .8) + plate(860, 560, "#a08850", .8) + cup(800, 548, 1.0)
    b += rect(808, 536, 18, 18, "#2a2a2c") + line(820, 534, 840, 504, "#e8e0c8", 3)
    b += ell(800, 566, 120, 12, "#e8e2d2", op(.35))
    # Zakhar spreading his arms, Stolz
    b += zakhar(1010, 880, 1.75, -1, arm=[(30, 60), (50, 100)], arm2=[(-26, 60), (-40, 108)])
    b += stolz(1310, 880, 1.8, -1, arm=[(10, 70), (-10, 130)], arm2=[(-12, 62), (-34, 100)])
    return b

# 4 ------------------------------------------------ "Oblomovshchina": the evening talk
def study_two():
    b = study_room(True)
    b += rect(0, 0, W, 900, "#4a1a0a", 0, op(.12))
    b += sofa(1050, 700, 620, "#5a4a30", "#7a6640")
    b += oblomov(1060, 690, 1.8, -1, sit=True, arm=[(30, 40), (10, 80)], arm2=[(-20, 52), (-40, 100)], tilt=-4)
    b += rect(1230, 570, 120, 40, "#8a6a58", 14, op(.9))
    b += chair(520, 800, 1.7, 1, "#5a3a22")
    b += stolz(540, 800, 1.8, 1, sit=True, arm=[(20, 60), (70, 50)], arm2=[(-8, 64), (30, 110)])
    b += table(300, 500, 200, 150, "#a89a80") + g(path("M0 0 q14 -6 28 0 q-10 10 -28 0 Z", "#f4efe2"), 300, 484, 1) + candle(360, 500, .9)
    b += cobweb(1500, 300, 1.2, -1)
    b += slippers(900, 718, -1)
    return b

# 5 ------------------------------------------------ the dacha window, the bouquet
def dacha():
    b = vgrad(0, 0, W, 560, "#7ec0ee", "#c8e4f0", "#f0f0d8")
    b += glow(1320, 120, 380, "#fff6c0", .6) + ell(500, 120, 180, 30, "#fff", op(.7)) + ell(1000, 190, 130, 24, "#fff", op(.6))
    b += hill(430, "#4a6e4a", 8, 30) + hill(500, "#3a5e3c", 3, 26)
    # firs
    for x, h, sd in ((1380, 520, 2), (1500, 600, 3), (1260, 440, 4), (80, 560, 5), (210, 480, 6)):
        t = rect(x - 10, 560 - h * .15, 20, h * .15, "#3a2a1c")
        for i in range(6):
            wd = 150 - i * 20
            t += path(f"M{x - wd} {590 - h * .15 - i * h * .13:.0f} L{x} {520 - h * .15 - i * h * .13 - 70:.0f} L{x + wd} {590 - h * .15 - i * h * .13:.0f} Z", "#2c4a34" if i % 2 else "#2a4030")
        b += t
    b += rect(0, 590, W, 310, "#6a9a4a") + vgrad(0, 590, W, 310, "#7aa850", "#3e6a2e")
    b += tufts(9, 600, 880, 70, "#98b868")
    # the path with sand
    b += path("M1000 900 C960 780 900 700 860 640 L930 640 C990 700 1100 800 1260 900 Z", "#d2b88a")
    # the dacha, left, with its window in view
    b += rect(60, 250, 640, 400, "#d4b074") + rect(40, 230, 680, 36, "#6a3a2a") + path("M30 240 L380 90 L730 240 Z", "#7a3e2e")
    b += "".join(rect(60, 280 + i * 60, 640, 4, "#b8924e") for i in range(6))
    b += rect(250, 330, 300, 250, "#2a1a10", 4) + rect(264, 344, 272, 222, "#d9c890") + rect(264, 344, 272, 222, "#3a2a1c", 0, op(.35))
    b += line(400, 344, 400, 566, "#2a1a10", 8) + line(264, 450, 536, 450, "#2a1a10", 6)
    b += rect(230, 580, 340, 20, "#6a4a2c")
    b += glow(400, 460, 260, "#ffe9a8", .25)
    b += oblomov_town(330, 566, 1.35, 1, arm=[(18, 54), (60, 40)], arm2=[(-4, 60), (14, 100)])
    # bouquet in hand
    b += g(path("M0 0 L-10 40", "none", "#4a7a3a", 6) + circ(0, -6, 14, "#e8607a") + circ(-16, -2, 12, "#f4d44a") + circ(14, 0, 12, "#f4f0e8") + circ(2, -18, 11, "#c860b0") + circ(-10, -14, 10, "#f4a85a"), 410, 560, 1.0)
    b += rect(80, 600, 560, 24, "#7a5a32") + "".join(rect(100 + i * 100, 620, 12, 40, "#4a3420") for i in range(6))
    b += tree(150, 700, 280, "#3a2a1c", ("#e8b4c0", "#f0c8d0", "#d8a0b0"), 21) if False else ""
    # lilac bush
    r = R(30)
    for _ in range(24): b += ell(120 + r.uniform(-90, 90), 700 + r.uniform(-50, 50), r.uniform(26, 46), r.uniform(20, 34), r.choice(["#8a6aa8", "#a888c4", "#7a5a98", "#3e6a34"]))
    # Olga on the path, a light dress and a parasol
    b += olga(960, 760, 1.45, -1, dress="#e8e2d8", arm=[(14, 56), (28, 90)])
    b += path("M880 500 Q960 440 1040 500 Z", "#c8a0b8") + line(960, 470, 960, 600, "#6a4a38", 4)
    b += g(path("M0 0 Q80 -90 160 0 Z", "#c8a0b8") + line(80, -76, 80, 90, "#6a4a38", 4), 880, 540, 1) if False else ""
    return b

# 6 ------------------------------------------------ Olga sings
def singing():
    b = wall("#7a5a58", "#6a4a4a", "#3a2220", 660)
    b += window(110, 150, 260, 340, ("#2a3050", "#4a4a6a"), rain=False, curtain="#4a2a3a", garden=False)
    b += circ(300, 240, 22, "#f4efe2", op(.7)) + "".join(circ(160 + i * 34, 200 + (i * 53) % 150, 2.4, "#f4efe2", op(.8)) for i in range(7))
    b += glow(900, 340, 700, "#ffb868", .28)
    b += frame(1260, 140, 170, 200, "#4a5a50")
    b += rug(850, 790, 640, "#4a2a34")
    b += piano(980, 700, 1.9)
    b += candle(1130, 400, 1.1) if False else ""
    b += lamp(1250, 700, 1.0, "#c8603c") if False else ""
    # candle on the piano
    b += candle(1060, 410, 1.1)
    # Olga at the keyboard, facing the piano (right), seated on a stool
    b += rect(580, 650, 150, 18, "#3a2418", 6) + rect(595, 668, 14, 72, "#3a2418") + rect(700, 668, 14, 72, "#3a2418")
    b += olga(660, 650, 1.65, 1, sit=True, arm=[(30, 56), (92, 40)], arm2=[(16, 66), (80, 52)], tilt=-6)
    # Oblomov standing, tears, behind to the left of the piano, looking at her
    b += oblomov_town(420, 840, 1.9, 1, arm=[(6, 70), (14, 128)], arm2=[(-8, 64), (-6, 120)], tilt=-5)
    b += ell(540, 520, 2.2, 5, "#bfe0ff", op(.8)) if False else ""
    b += glow(680, 400, 240, "#ffd890", .2)
    return b

ITEMS = [
 dict(name="s03_verkhlevo_boy", fn=verkhlevo_garden, part="2.I", para=1,
      alt="In the garden at Verkhlevo the German steward smokes a pipe and the mother knits while villagers bring home muddy young Andrei.",
      focus=[[0.5, 0.55], [0.22, 0.75], [0.55, 0.88]], fx=None, fig=None, art_part=True),
 dict(name="s03_ride_out", fn=ride_out, part="2.I", para=72,
      alt="Young Andrei, on a horse with saddle bags, rides out of the village gate while his parents and neighbours watch him go.",
      focus=[[0.5, 0.6], [0.6, 0.62], [0.18, 0.9]], fx=None,
      fig={"caption": "Andrei rides out of Verkhlevo", "caption_ru": "Андрей уезжает из Верхлёва"}, art_part=False),
 dict(name="s03_dust_and_stolz", fn=study_one, part="2.III", para=63,
      alt="In the dusty study Stolz in his travelling coat stands by the table while Oblomov lies on the sofa and Zakhar spreads his hands.",
      focus=[[0.5, 0.6], [0.24, 0.75], [0.8, 0.8]], fx=None,
      fig={"caption": "Stolz in the dusty study", "caption_ru": "Штольц в пыльном кабинете"}, art_part=False),
 dict(name="s03_oblomovshchina", fn=study_two, part="2.IV", para=100,
      alt="In the red evening light Stolz sits by the sofa and speaks while Oblomov, propped on his elbow, listens.",
      focus=[[0.5, 0.6], [0.34, 0.7], [0.68, 0.7]], fx="flicker", fig=None, art_part=False),
 dict(name="s03_dacha_bouquet", fn=dacha, part="2.V", para=37,
      alt="At a dacha window Oblomov holds a bouquet and watches the sandy path where Olga walks with a parasol, under tall firs.",
      focus=[[0.5, 0.55], [0.25, 0.65], [0.6, 0.8]], fx=None,
      fig={"caption": "A bouquet at the window", "caption_ru": "Букет у окна"}, art_part=False),
 dict(name="s03_olga_sings", fn=singing, part="2.V", para=234,
      alt="By candlelight Olga sings at the piano while Oblomov stands moved beside her, tears in his eyes.",
      focus=[[0.5, 0.55], [0.42, 0.65], [0.26, 0.6]], fx="flicker",
      fig={"caption": "Olga sings for him", "caption_ru": "Ольга поёт для него"}, art_part=False),
]

if __name__ == "__main__":
    meta = [{k: v for k, v in it.items() if k != "fn"} for it in ITEMS]
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
    json.dump(meta, open("art_meta_s03.json", "w"), ensure_ascii=False, indent=1)

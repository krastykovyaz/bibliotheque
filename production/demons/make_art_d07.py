#!/usr/bin/env python3
"""Demons, pictures d07 (3.II, 3.III, 3.IV): Stepan's letter, Yulia and Pyotr, the ball, the fire, Liza at dawn, the road, the quintet, Kirillov's room."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

def sofa(x, y, w=380, col="#5a3624"):
    return rect(x - w/2, y - 150, w, 70, col, 18) + rect(x - w/2 - 20, y - 110, w + 40, 80, col, 20) + rect(x - w/2, y - 40, w, 40, "#2a1a14", 4) + "".join(circ(x - w/2 + 40 + i*(w-80)/5, y - 135, 5, "#2a1a14") for i in range(6))

def bookshelf(x, y, w, h, seed=2):
    r = R(seed); b = rect(x, y, w, h, "#3a2416", 4)
    rows = 4
    for k in range(rows):
        yy = y + 10 + k * (h - 20) / rows; rh = (h - 20) / rows - 6
        b += rect(x + 6, yy + rh + 2, w - 12, 6, "#24160e")
        xx = x + 10
        while xx < x + w - 24:
            bw = r.uniform(12, 24); bh = rh * r.uniform(.72, 1)
            b += rect(xx, yy + rh - bh, bw, bh, r.choice(["#7a2e2e", "#2e4a5a", "#8a6a2e", "#4a3a5a", "#5a6a3a"]), 2); xx += bw + 2
    return b

def chandelier(x, y, s=1.0):
    b = line(0, -200, 0, 0, "#8a6a30", 4) + ell(0, 0, 90, 14, "#c79a4a")
    for dx in (-80, -40, 0, 40, 80):
        b += rect(dx - 3, -20, 6, 20, "#f4efe2") + path(f"M{dx} -30 C{dx+7} -20 {dx+3} -14 {dx} -14 C{dx-4} -14 {dx-6} -22 {dx} -30 Z", "#ffd04a")
    return glow(x, y, 300*s, "#ffd27a", .5) + g(b, x, y, s)

def flame(x, y, s=1.0, seed=1):
    r = R(seed); b = ""
    for _ in range(5):
        dx = r.uniform(-30, 30); h = r.uniform(50, 120)
        b += path(f"M{dx-18:.0f} 0 C{dx-24:.0f} {-h*.5:.0f} {dx:.0f} {-h*.6:.0f} {dx+r.uniform(-8,8):.0f} {-h:.0f} C{dx+10:.0f} {-h*.5:.0f} {dx+28:.0f} {-h*.4:.0f} {dx+20:.0f} 0 Z", r.choice(["#e8541e", "#f08a28", "#ffb838"]))
    return g(b, x, y, s)

def person(x, y, s, flip=1, coat="#3a3a4a", hair=BROWN, **k):
    return man(x, y, s, flip, coat=coat, hair=hair, **k)

def silhouette(x, y, s, flip=1, col="#1a0f14"):
    return man(x, y, s, flip, coat=col, trousers=col, hair=col, shirt=col)

# ------------------------------------------------------------------ 1
def stepan_letter():
    b = wall("#4a3a2c", "#3e3024", "#2e1c14", 640)
    b += bookshelf(80, 120, 360, 480) + bookshelf(1160, 120, 340, 480, 7)
    # closed door in the middle-left, a thread of light under it
    b += rect(560, 160, 220, 480, "#3a2416", 8) + rect(580, 180, 80, 190, "#4a3020", 4) + rect(680, 180, 80, 190, "#4a3020", 4) + circ(750, 420, 9, GOLD)
    b += rect(570, 636, 200, 6, "#ffd27a", 0, op(.8)) + glow(670, 650, 200, "#ffc873", .4)
    b += table(1010, 520, 440, 200, "#6a4a30") + rug(900, 800, 520, "#5a2a30")
    b += lamp(1130, 520, 1.0, "#c8603c")
    b += path("M930 508 L1080 498 L1086 510 L936 520 Z", "#f4efe2") + rect(900, 490, 90, 8, "#e8e2d2")
    b += stepan(800, 880, 1.6, 1, sit=True, seat="#4a2e1c", arm=[(40, 70), (96, 120)], tilt=8)
    return b

# ------------------------------------------------------------------ 2
def yulia_pyotr():
    b = wall("#b8929a", "#a8828a", "#4a3028", 650)
    b += window(1000, 140, 330, 360, sky=("#8a94a0", "#b8bec6"), rain=False, curtain="#6e2a34")
    b += frame(240, 170, 190, 250, "#5a6a58") + frame(470, 210, 130, 180, "#6a5a4a")
    b += sofa(380, 700, 430, "#3a5a52") + rug(800, 810, 640, "#6e2a2c")
    b += table(1100, 640, 260, 150, "#6a4a30") + plate(1100, 636, "#b8602c", .8)
    b += yulia(700, 880, 1.7, 1, arm=[(20, 50), (-10, 20)], arm2=[(-6, 60), (-26, 30)], tilt=-6)
    b += pyotr(1000, 880, 1.55, -1, arm=[(-30, 60), (-60, 20)], tilt=4)
    return b

# ------------------------------------------------------------------ 3
def ball_hall():
    b = rect(0, 0, W, 900, "#e6dcc4") + rect(0, 0, W, 130, "#cfc2a2")
    for x in range(100, W, 260):
        b += rect(x - 24, 120, 48, 560, "#f0e8d4") + rect(x - 34, 120, 68, 20, "#d8cdb0") + rect(x - 34, 660, 68, 24, "#d8cdb0")
        b += rect(x + 40, 190, 130, 380, "#2c3a52", 40) + rect(x + 52, 202, 106, 356, "#46587a", 36)
    b += vgrad(0, 680, W, 220, "#9a6a3c", "#4a2c1c")
    for i in range(-5, 12): b += line(800 + (i * 150 - 800) * .6, 680, i * 150, 900, "#00000030", 3)
    b += chandelier(400, 140, 1.2) + chandelier(1200, 140, 1.2)
    # dancers: the quadrille
    pairs = [(420, 800, 1.1, "#6a3a5a", "#2b2a3a", 1), (700, 820, 1.2, "#3a6a8a", "#3a3030", 1), (1140, 800, 1.1, "#8a3a3a", "#2a3a2a", -1), (1420, 790, 1.0, "#5a8a5a", "#2b2a3a", -1)]
    for x, y, s, dr, ct, fl in pairs:
        b += woman(x, y, s, fl, dress=dr, hair=R(int(x)).choice([FAIR, BROWN, DARK]), arm=[(30, 40), (50, 20)]) + man(x + 110 * fl * s, y, s, -fl, coat=ct, hair=R(int(y)).choice([BROWN, DARK]), arm=[(-20, 50), (-40, 30)])
    # the governor and wife sitting at the side
    b += rect(40, 640, 210, 50, "#7a2a34", 12)
    b += yulia(90, 760, 1.15, 1, sit=True, arm=[(14, 50), (30, 40)]) + lembke(180, 750, 1.15, -1)
    return b

# ------------------------------------------------------------------ 4
def river_fire():
    b = vgrad(0, 0, W, 900, "#1a0f1e", "#5a1a1e", "#e8541e")
    b += glow(800, 520, 800, "#ff8a3a", .75) + glow(500, 560, 420, "#ffb838", .5)
    # smoke
    for i in range(10): b += ell(300 + i * 130, 230 + (i % 3) * 40, 150, 55, "#2a1a20", op(.5))
    # far bank: wooden houses with flames
    b += rect(0, 600, W, 120, "#2a1418")
    r = R(5)
    for x in range(40, 1560, 120):
        h = r.uniform(70, 120); w = r.uniform(80, 110)
        b += rect(x, 600 - h, w, h, "#1a0e12") + path(f"M{x-10} {600-h} L{x+w/2} {600-h-44} L{x+w+10} {600-h} Z", "#120a0e")
        b += rect(x + 14, 600 - h + 20, 16, 20, "#ffb838")
        if r.random() < .55: b += flame(x + w / 2, 600 - h, r.uniform(.8, 1.5), x)
    # the river, a reflection of the fire
    b += vgrad(0, 720, W, 180, "#5a1a1e", "#150a12")
    for i in range(14): b += ell(r.uniform(300, 1300), r.uniform(740, 880), r.uniform(90, 200), 6, "#ffa040", op(.35))
    # the bridge with tiny people and a lantern
    b += rect(0, 770, W, 18, "#120a0e") + "".join(rect(x, 770, 10, 40, "#120a0e") for x in range(0, W, 90))
    b += line(0, 740, W, 740, "#120a0e", 8)
    for x in (300, 520, 760, 1020, 1240): b += silhouette(x, 770, .38, 1 if x < 800 else -1)
    # foreground: the watching crowd and a lantern on the ground
    for x, s, fl in ((130, .8, 1), (330, .7, 1), (560, .85, -1), (1180, .8, 1), (1390, .9, -1)):
        b += silhouette(x, 900, s, fl)
    b += glow(900, 880, 160, "#ffd27a", .5) + rect(890, 850, 20, 30, "#c79a4a", 3)
    return b

# ------------------------------------------------------------------ 5
def liza_window():
    b = wall("#b8ab92", "#a89c82", "#5a3c28", 700)
    b += rect(0, 0, W, 90, "#d0c4a8")
    b += window(980, 100, 380, 520, sky=("#2e3a58", "#8a6a7a"), rain=False, curtain="#4a3a5a", garden=False)
    b += ell(1160, 560, 220, 40, "#c8503a", op(.7)) + glow(1160, 560, 260, "#ff8a3a", .5)
    b += rug(760, 840, 700, "#3a4a5a")
    b += table(260, 640, 240, 150, "#6a4a30") + lamp(260, 640, .8, "#c8603c")
    b += stavrogin(560, 880, 1.7, 1, arm=[(10, 70), (4, 110)], tilt=6)
    b += liza(840, 880, 1.7, 1, dress="#d8ccc0", arm=[(30, 50), (60, 20)], tilt=-4)
    return b

# ------------------------------------------------------------------ 6
def road_dawn():
    b = vgrad(0, 0, W, 560, "#59606e", "#9a8a8e", "#d8a88a")
    b += glow(1250, 480, 380, "#ff8a3a", .55)
    for i in range(7): b += ell(900 + i * 120, 440 - (i % 3) * 30, 140, 28, "#4a3a40", op(.5))
    b += hill(520, "#6a6a6a", 3, 14) + hill(580, "#56604a", 4, 18)
    # the town on the horizon
    for x in range(1000, 1560, 60): b += rect(x, 540 - (x * 7 % 40), 44, 40 + (x * 7 % 40), "#2a2428") + path(f"M{x-4} {540-(x*7%40)} L{x+22} {520-(x*7%40)} L{x+48} {540-(x*7%40)} Z", "#201a1e")
    b += rect(0, 580, W, 320, "#6a6a48") + tufts(4, 600, 880, 40, "#4a5a30")
    b += path("M-100 900 C200 800 500 700 900 600 L1000 604 C700 720 500 820 300 900 Z", "#7a6a50") + path("M200 900 C420 820 700 720 950 640 L980 644 C760 740 560 840 440 900 Z", "#5a4a38")
    b += tree(150, 700, 260, seed=3) + tree(1500, 650, 200, seed=8) + tree(1400, 640, 150, seed=9)
    b += liza(640, 770, 1.1, 1, dress="#d8ccc0", arm=[(40, 50), (60, 30)], tilt=-8) + mavriky(730, 770, 1.15, 1, arm=[(-20, 50), (-40, 30)])
    b += rain(7, 160, .3)
    return b

# ------------------------------------------------------------------ 7
def quintet():
    b = wall("#4a3a30", "#3e3026", "#2e1c14", 650)
    b += rect(150, 160, 150, 230, "#2a1a14") + circ(225, 260, 36, "#3a2a20")  # a stove
    b += frame(1250, 180, 200, 260, "#3a4a50") + rug(800, 820, 700, "#5a2a30")
    b += table(800, 600, 460, 200, "#e9e2d0") + lamp(800, 600, 1.1, "#c8603c")
    b += cup(660, 600, .8) + cup(930, 598, .8) + plate(740, 616, "#b8602c", .6)
    b += liputin(520, 860, 1.5, 1, sit=True, seat="#4a2e1c", arm=[(30, 50), (60, 30)])
    b += virginsky(1090, 860, 1.5, -1, sit=True, seat="#4a2e1c", arm=[(-30, 50), (-60, 30)])
    b += person(300, 860, 1.4, 1, coat="#5a5a3a", hair="#3a2a20", sit=True, seat="#4a2e1c", beard=("#3a2a20", 46), arm=[(30, 50), (50, 30)])
    b += person(1330, 860, 1.4, -1, coat="#4a3a3a", hair=FAIR, sit=True, seat="#4a2e1c", arm=[(-30, 50), (-50, 30)])
    b += pyotr(780, 870, 1.5, 1, arm=[(30, 50), (60, 10)])
    return b

# ------------------------------------------------------------------ 8
def kirillov_room():
    b = wall("#5a4a38", "#4e3e2e", "#3a2416", 650)
    b += frame(180, 170, 210, 280, "#2e3a4a") + window(1130, 190, 260, 300, sky=("#1a2238", "#2e3a58"), rain=False, curtain=None, garden=False)
    b += sofa(450, 760, 420, "#6a3a20") + table(940, 640, 400, 180, "#4a3020") + samovar(960, 630, 1.0) + cup(1060, 636, .8) + cup(860, 640, .8)
    b += rug(900, 850, 640, "#2a3a4a") + lamp(1290, 640, .7, "#c8603c", halo=False) + glow(1000, 560, 520, "#ffc873", .35)
    b += ell(820, 860, 34, 34, "#c8503a") + ell(812, 850, 12, 8, "#f08a6a", op(.7))   # the india-rubber ball
    b += kirillov(430, 800, 1.6, 1, sit=True, arm=[(30, 40), (70, 40)])
    b += pyotr(1200, 880, 1.55, -1, arm=[(-30, 60), (-60, 20)], tilt=4)
    b += liputin(600, 880, 1.4, 1, arm=[(10, 70), (4, 110)]) 
    return b

ITEMS = [
 dict(name="d07_stepan_letter", fn=stepan_letter, part="3.II", en=1, alt="Behind a closed door with a thread of lamplight beneath it, old Stepan Trofimovitch sits writing a long letter at his table among his books.",
      fig={"caption": "The letter behind the door", "caption_ru": "Письмо за закрытой дверью"}),
 dict(name="d07_yulia_pyotr", fn=yulia_pyotr, part="3.II", en=15, alt="In her pink drawing-room the governor's wife wrings her hands while Pyotr Stepanovitch stands before her, talking her round.",
      fig={"caption": "Yulia Mihailovna and Pyotr", "caption_ru": "Юлия Михайловна и Пётр"}),
 dict(name="d07_ball_hall", fn=ball_hall, part="3.II", en=79, alt="In the White Hall under blazing chandeliers a few thin quadrilles are danced while the governor and his wife sit uneasily at the side.",
      fig={"caption": "The ball in the White Hall", "caption_ru": "Бал в Белой зале"}),
 dict(name="d07_river_fire", fn=river_fire, part="3.II", en=144, alt="Night over the river: the wooden houses of the far bank burn under a red sky while small dark figures watch from the bridge.",
      fig={"caption": "Fire across the river", "caption_ru": "Пожар за рекой"}),
 dict(name="d07_liza_window", fn=liza_window, part="3.III", en=1, alt="In the great room at Skvoreshniki before dawn Liza stands at the window facing a red glow on the horizon, Stavrogin silent behind her.",
      fig={"caption": "Dawn at Skvoreshniki", "caption_ru": "Рассвет в Скворешниках"}),
 dict(name="d07_road_dawn", fn=road_dawn, part="3.III", en=180, alt="In the drizzle of early morning Liza and Mavriky Nikolaevitch hurry hand in hand along a muddy road towards the town and its smoke.",
      fig={"caption": "The road to the town", "caption_ru": "Дорога к городу"}),
 dict(name="d07_quintet", fn=quintet, part="3.IV", en=6, alt="By lamplight around a round table at Erkel's the five conspirators sit and wait while Pyotr Stepanovitch comes in.",
      fig={"caption": "The five at the round table", "caption_ru": "Пятёрка за круглым столом"}),
 dict(name="d07_kirillov_room", fn=kirillov_room, part="3.IV", en=130, alt="In Kirillov's bare room the engineer sits on his leather sofa with tea and his rubber ball, while Pyotr Stepanovitch and Liputin stand before him.",
      fig={"caption": "Kirillov's tea and ball", "caption_ru": "Чай и мяч Кириллова"}),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it["fn"]()))
        meta.append({k: v for k, v in it.items() if k != "fn"} | {"art_part": it.get("art_part", False)})
    json.dump(meta, open("art_meta_d07.json", "w"), ensure_ascii=False, indent=1)

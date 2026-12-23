import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *


def sofa_bed(x, y, w=360):
    b = rect(x - w / 2, y - 120, w, 40, "#6a4a3a", 8) + rect(x - w / 2, y - 80, w, 36, "#b9a58a", 8) + rect(x - w / 2 + 10, y - 44, 12, 44, "#2a1a14") + rect(x + w / 2 - 22, y - 44, 12, 44, "#2a1a14")
    b += rect(x - w / 2 - 6, y - 190, 18, 110, "#2a1a14", 4)
    return b


def door(x, y, w=150, h=330, col="#3a2216", light=None):
    b = rect(x - w / 2 - 12, y - h - 12, w + 24, h + 12, "#241610", 4)
    b += rect(x - w / 2, y - h, w, h, light or col)
    return b


# 1. Lichonin strides off from the little flat at the edge of town
def edge_flat():
    b = vgrad(0, 0, W, 560, "#9db0c0", "#e8d2b0", "#f2e2c0") + glow(1180, 420, 380, "#ffe3a0", .5)
    b += hill(520, "#8a9a78", 4, 20) + hill(580, "#6d8460", 7, 16)
    b += rect(0, 600, W, 300, "#a89468") + path("M0 760 C400 700 900 720 1600 640 L1600 900 L0 900 Z", "#8a7650")
    b += tufts(3, 640, 880, 40, "#5a6a3c")
    # cottage
    b += rect(250, 380, 420, 230, "#dcceaa") + path("M220 388 L460 260 L700 388 Z", "#8a4a34")
    b += rect(300, 450, 90, 90, "#4a4450") + line(345, 450, 345, 540, "#dcceaa", 5) + glow(345, 495, 120, "#ffc873", .4)
    b += rect(520, 470, 70, 140, "#4a3024") + rect(280, 540, 110, 16, "#3a261c")
    b += woman(560, 660, .5, 1, dress="#4f8ac0", style="bun") if False else ""
    b += lyuba(620, 690, .62, -1)
    # fence
    for i in range(0, 12):
        b += rect(110 + i * 62, 600, 14, 90, "#7a5a38") + path(f"M{110+i*62} 600 l7 -14 l7 14 Z", "#7a5a38")
    b += rect(100, 625, 760, 8, "#5a4028")
    b += tree(120, 640, 360, seed=3) + tree(1450, 700, 400, seed=9)
    # the road and Lichonin walking away
    b += path("M900 900 C1000 760 1100 680 1260 600 L1340 600 C1220 700 1200 780 1300 900 Z", "#c0aa80")
    b += lichonin(1000, 800, .95, 1, arm=[(30, 56), (62, 90)])
    b += rect(1480, 650, 10, 100, "#4a3626") + rect(1450, 640, 70, 30, "#6a5a48")
    return b


# 2. The chemistry lesson by the lamp
def chemistry():
    b = wall("#6a5a44", "#7a6a50", "#4a3224")
    b += window(180, 150, 260, 320, ("#2a3248", "#46506a"), True, 8, "#5a2a34", False)
    b += rug(800, 800, 520, "#5a2a2c")
    b += table(780, 540, 520, 180, "#cdb58a")
    b += lamp(780, 540, 1.3, "#d27a44")
    b += candle(1030, 540, .9)
    # glassware
    for gx, gc in ((560, "#bcd8cc"), (630, "#d8c8a8")):
        b += rect(gx - 18, 450, 36, 90, gc, 8, op(.7)) + rect(gx - 8, 424, 16, 28, gc, 3, op(.7))
    b += rect(920, 440, 44, 100, "#2d4a30", 6) + rect(932, 410, 20, 34, "#2d4a30", 3)
    b += lyuba(430, 800, 1.0, 1, sit=True) if False else ""
    b += lyuba(430, 820, 1.0, 1, arm=[(20, 70), (40, 20)], tilt=0)
    b += man(1180, 820, 1.05, -1, coat="#3c3c44", trousers="#26242c", hair="#2a1c14", style="short", arm=[(30, 70), (-30, 110)], arm2=[(-4, 80), (-60, 40)])
    b += glow(780, 340, 520, "#ffc873", .25)
    return b


# 3. Part Three opener: Lyuba weeps on Zhenka's shoulder
def weeping():
    b = wall("#5a3a40", "#6a4248", "#3a241c")
    b += window(1100, 150, 240, 320, ("#2a3248", "#3d4560"), True, 11, "#4a2430", False)
    b += sofa_bed(640, 760, 520)
    b += rect(150, 480, 160, 200, "#3a2218", 6) + rect(160, 490, 140, 100, "#6a8a9a", 3, op(.5))
    b += table(1130, 590, 240, 130, "#bda57a") + lamp(1130, 590, .9, "#c8603c")
    b += glow(1000, 450, 600, "#ffc873", .25)
    b += zhenka(700, 720, 1.12, -1, sit=True)
    b += lyuba(560, 720, 1.12, 1, sit=True, tilt=12)
    b += ell(800, 840, 320, 40, "#00000030")
    return b


# 4. The dance hall: Vanka-Vstanka the buffoon begs among the cadets
def vanka_hall():
    b = wall("#7a5a3a", "#8a6644", "#4a2e20", 640)
    b += window(110, 140, 220, 300, ("#2a3248", "#3d4560"), True, 3, "#5a2a34", False) + window(1270, 140, 220, 300, ("#2a3248", "#3d4560"), True, 4, "#5a2a34", False)
    b += glow(800, 120, 700, "#ffd890", .35)
    for cx in (500, 1100):
        b += line(cx, 0, cx, 170, "#3a2a1a", 4) + ell(cx, 176, 56, 14, GOLD) + "".join(rect(cx + d - 4, 140, 8, 34, "#f4efe2") + circ(cx + d, 132, 8, "#ffd04a") for d in (-40, -20, 0, 20, 40))
    b += piano(1400, 700, .9) + man(1290, 705, .95, 1, coat="#3a2f3a", sit=True, arm=[(20, 60), (50, 90)])
    # chairs along the wall
    for i, cx in enumerate((200, 330, 470)):
        b += rect(cx - 30, 600, 60, 12, "#5a3a24") + rect(cx - 28, 600, 6, 80, "#3a2418") + rect(cx + 22, 600, 6, 80, "#3a2418") + rect(cx - 30, 500, 8, 100, "#3a2418") + rect(cx - 30, 500, 60, 10, "#3a2418")
    b += girl(250, 690, 1.0, 1, sit=True) if False else ""
    b += girl(330, 700, 1.0, 1, dress="#8a4a5a", sit=True)
    b += tamara(520, 700, 1.0, 1, sit=True)
    # cadets
    b += man(740, 760, 1.0, 1, coat="#2c3a5c", trousers="#20283c", hair="#c4944c", moust=None)
    b += man(900, 770, 1.0, -1, coat="#2c3a5c", trousers="#20283c", hair="#2c2018")
    # the little buffoon, hat in hand, bowing before them
    b += man(820, 850, .7, 1, coat="#8a6a3a", trousers="#4a3a2a", hair="#8a6a4a", wide=1.1, arm=[(30, 40), (56, 100)], arm2=[(-8, 70), (-34, 30)])
    b += lyuba(1080, 780, 1.0, -1, dress="#a8484a", style="bun")
    b += rug(820, 840, 520, "#5a2a2c")
    return b


# 5. The back door at night, rain, Simeon with a lantern
def back_door():
    b = vgrad(0, 0, W, H, "#10121c", "#1c1e2c", "#0e0c14")
    b += rect(0, 300, W, 600, "#1a1620") + rect(0, 300, 620, 600, "#2a2230") + rect(980, 280, 620, 620, "#262030")
    b += rect(0, 700, W, 200, "#14121a")
    b += ell(800, 820, 600, 60, "#2a3040", op(.6)) + ell(800, 830, 400, 30, "#4a5a70", op(.3))
    # lit doorway
    b += door(800, 700, 190, 360, light="#e6a24c") + glow(800, 540, 560, "#ffc873", .5)
    b += path("M700 700 L900 700 L1060 900 L540 900 Z", "#e6a24c", None, 0, op(.25))
    b += simeon(790, 760, 1.25, 1)
    b += rect(920, 560, 8, 140, "#3a2a1a") + rect(906, 600, 36, 42, "#ffd04a") + glow(924, 622, 220, "#ffc873", .6)
    # a cart and two shadowy men at the gate
    b += rect(1180, 760, 300, 40, "#2a2018") + circ(1220, 820, 46, "#1a120e") + circ(1440, 820, 46, "#1a120e") + path("M1200 760 Q1330 690 1470 760 Z", "#3a3a40")
    b += man(1130, 830, 1.0, 1, coat="#1c1c24", trousers="#14141a", hair="#1c141a") + man(1380, 850, .95, -1, coat="#1e1e26", trousers="#14141a", hair="#1c141a")
    b += rain(5, 220, .5)
    return b


ITEMS = [
    dict(name="s05_edge_flat", fn=edge_flat, part="2.XVI", para=1, alt="At the sunny edge of town Lichonin strides off along a dirt road from a small cottage where Lyuba stands by the fence.",
         focus=[[0.5, 0.6], [0.3, 0.55], [0.65, 0.8]], fx=None, fig={"caption": "The little flat on the edge", "caption_ru": "Квартирка на окраине"}, art_part=False),
    dict(name="s05_chemistry", fn=chemistry, part="2.XVII", para=5, alt="By a lamp on a table of flasks and bottles, a serious young man lectures while Lyuba watches, puzzled, from the other side.",
         focus=[[0.5, 0.5], [0.27, 0.9], [0.74, 0.9]], fx="flicker", fig={"caption": "Lessons in chemistry", "caption_ru": "Уроки химии"}, art_part=False),
    dict(name="s05_weeping", fn=weeping, part="3.I", para=1, alt="In a small room lit by a lamp, Lyuba sits on a bed and weeps on Zhenka's shoulder.",
         focus=[[0.45, 0.65], [0.38, 0.8], [0.72, 0.6]], fx="flicker", fig=None, art_part=True),
    dict(name="s05_vanka_hall", fn=vanka_hall, part="3.III", para=36, alt="In the dance hall on a rainy evening, a little buffoon bows to two cadets while girls sit along the wall and the pianist waits.",
         focus=[[0.5, 0.5], [0.52, 0.85], [0.2, 0.8]], fx="flicker", fig={"caption": "The dance hall, a rainy evening", "caption_ru": "Зала в дождливый вечер"}, art_part=False),
    dict(name="s05_back_door", fn=back_door, part="3.III", para=232, alt="At night in the rain the doorman Simeon stands with a lantern at the lit back door; two men wait by a cart at the gate.",
         focus=[[0.5, 0.65], [0.5, 0.45], [0.85, 0.85]], fx="rain", fig={"caption": "The back door at night", "caption_ru": "Чёрный ход ночью"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it["fn"]()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_s05.json", "w"), ensure_ascii=False, indent=1)
    print("ok", len(meta))

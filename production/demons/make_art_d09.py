#!/usr/bin/env python3
"""Demons, pictures d09: 3.VII (Stepan Trofimovitch's last wandering) and 3.VIII (the end). Run: python3 make_art_d09.py"""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

def wheel(x, y, r, col="#3a2a1c"):
    b = circ(x, y, r, "none", f'stroke="{col}" stroke-width="8"')
    for i in range(8):
        a = i * math.pi / 4
        b += line(x, y, x + r * math.cos(a), y + r * math.sin(a), col, 4)
    return b + circ(x, y, 9, col)

def cow(x, y, s=1.0, flip=1):
    b = ""
    for a in (-60, -40, 40, 60):
        b += rect(a - 6, -70, 12, 70, "#6a4a36")
    b += ell(0, -100, 82, 40, "#8a5a3e") + ell(-20, -108, 28, 18, "#e8dcc8") + ell(84, -120, 30, 24, "#8a5a3e") + path("M100 -140 l10 -22 M78 -140 l-4 -22", "none", "#e8dcc8", 5)
    b += path("M-82 -110 C-110 -100 -106 -70 -100 -50", "none", "#6a4a36", 7) + circ(94, -122, 3, INK)
    return g(b, x, y, s, flip)

def birch(x, base, h, seed=1, leaf=("#b9b45a", "#98a444", "#cdbd62")):
    r = R(seed)
    b = path(f"M{x-8} {base} L{x-4} {base-h*.8:.0f} L{x+4} {base-h*.8:.0f} L{x+8} {base} Z", "#ece6d8")
    for _ in range(5):
        b += rect(x - 7, base - r.uniform(.1, .7) * h, r.uniform(8, 14), 5, "#2a2420")
    for _ in range(16):
        b += ell(x + r.uniform(-.2, .2) * h, base - h * .82 + r.uniform(-.2, .12) * h, r.uniform(.06, .12) * h, r.uniform(.04, .08) * h, r.choice(leaf), op(.9))
    return b

def cloud(x, y, s=1.0, col="#ffffff", o=.8, seed=1):
    r = R(seed)
    return "".join(ell(x + r.uniform(-90, 90) * s, y + r.uniform(-14, 12) * s, r.uniform(50, 100) * s, r.uniform(20, 36) * s, col, op(o)) for _ in range(8))

def high_road():
    b = vgrad(0, 0, W, 560, "#8aa8c8", "#d6cdb4", "#f0d9a6")
    b += cloud(300, 150, 1.4, seed=2) + cloud(1200, 100, 1.7, seed=3, o=.6)
    b += hill(520, "#a9b27a", 3, 14) + hill(570, "#b8aa5e", 4, 16)
    # the far railway line with smoke
    b += line(900, 560, 1500, 520, "#4a3a30", 3)
    b += "".join(ell(1180 + i * 42, 505 - i * 16, 26 + i * 9, 14 + i * 4, "#e6e2da", op(.75 - i * .1)) for i in range(5))
    b += rect(0, 590, W, 310, "#b5a456")
    b += tufts(5, 640, 880, 70, "#8f8240")
    # the road, widening toward the viewer
    b += path("M700 590 L840 590 L1250 900 L120 900 Z", "#a8895a") + path("M770 590 L800 590 L760 900 L560 900 Z", "#8d7048", e=op(.5))
    b += line(740, 600, 380, 900, "#7a5e3c", 5, op(.6)) + line(830, 600, 1180, 900, "#7a5e3c", 5, op(.6))
    # willows / birches along the road
    for i, (x, base, h) in enumerate(((560, 640, 150), (990, 640, 140), (440, 700, 220), (1130, 710, 230), (250, 820, 340), (1380, 830, 360))):
        b += birch(x, base, h, seed=10 + i)
    # Stepan with umbrella and bundle
    b += ell(760, 782, 110, 14, "#00000030")
    b += stepan(760, 780, .9, 1, arm=[(30, 44), (60, 10)], arm2=[(-8, 60), (-14, 104)])
    b += line(826, 600, 840, 700, "#2a2420", 6)
    b += path("M782 590 q50 -50 110 -6 q-14 -12 -30 0 q-16 -12 -30 0 q-16 -12 -30 0 Z", "#3a2c3a") + line(838, 590, 838, 706, "#2a2420", 4)
    b += g(rect(-26, -40, 52, 40, "#6a4a36", 8) + path("M-26 -26 L26 -26", "none", "#3a2a1c", 3), 700, 802, .9)
    return b

def peasant_cart():
    b = vgrad(0, 0, W, 560, "#9fb4cc", "#e0d6bc", "#f2d9a0")
    b += cloud(500, 130, 1.5, seed=7) + hill(500, "#9fae78", 5, 16) + hill(560, "#b6a95c", 6, 18)
    b += birch(150, 640, 260, 3) + birch(1480, 650, 280, 4) + birch(1330, 600, 190, 5)
    b += rect(0, 610, W, 290, "#b9a65a") + tufts(8, 650, 880, 60, "#8f8240")
    b += path("M0 700 L1600 690 L1600 800 L0 810 Z", "#a8895a") + line(0, 740, 1600, 735, "#8a6c44", 6, op(.5))
    # cow behind (left), tied to the cart
    b += cow(300, 800, 1.0, 1)
    b += line(380, 700, 560, 690, "#4a3020", 4)
    # cart
    b += ell(900, 820, 300, 16, "#00000028")
    b += wheel(740, 770, 62) + wheel(1010, 770, 62)
    b += path("M600 700 L1150 700 L1130 760 L620 760 Z", "#8a6a44") + rect(600, 690, 550, 14, "#6a4a2c")
    b += ell(850, 650, 120, 54, "#c9b88a") + path("M780 630 q70 -40 150 0", "none", "#a8966a", 4)
    # the horse pulling to the right
    b += line(1130, 720, 1290, 700, "#5a3a22", 8)
    b += horse(1360, 800, .9, 1, "#7a5230")
    # peasant driver on the front board, woman beside, Stepan on the sack
    b += peasant(1040, 718, .62, 1, sit=True)
    b += baba(930, 704, .6, 1, sit=True)
    b += stepan(830, 704, .6, 1, sit=True)
    return b

def cottage_gospel():
    b = wall("#8a6a4a", "#7a5a3c", "#4a2f20", 640)
    b += rect(0, 0, W, 80, "#3a2616") + "".join(rect(x, 80, 8, 560, "#6a4a30", 0, op(.35)) for x in range(0, W, 220))
    b += window(130, 150, 280, 300, ("#a9b8c8", "#e6d9b4"), rain=False, curtain="#a85a3a", garden=True, seed=9)
    # icon corner with the red lamp
    b += rect(1180, 150, 160, 190, "#3a2414", 6) + rect(1196, 166, 128, 158, "#b88a3a", 6) + rect(1206, 176, 108, 138, "#5a3a22") + circ(1260, 220, 22, "#d8b090") + path("M1224 310 C1230 260 1290 260 1296 310 Z", "#2a3a6a")
    b += glow(1260, 360, 180, "#ff7a40", .5) + line(1260, 336, 1260, 372, "#8a6a30", 3) + path("M1250 372 L1270 372 L1266 392 L1254 392 Z", "#b0262e") + circ(1260, 382, 5, "#ffd070")
    b += rug(640, 810, 520, "#6e3a2c")
    # table with samovar, plate of pancakes, glasses
    b += table(760, 590, 520, 190, "#e8dcc0")
    b += samovar(940, 590, .85) + plate(640, 582, "#d4a24a", 1.0) + plate(790, 588, "#d4a24a", .8) + cup(1020, 596, .9) + cup(560, 590, .9)
    b += glow(940, 480, 260, "#ffc873", .35)
    # Stepan Trofimovitch seated at the table, the gospel-woman standing with her books
    b += stepan(520, 760, 1.1, 1, sit=True, arm=[(20, 40), (70, 50)])
    b += woman(1130, 800, 1.15, -1, dress="#4a4a58", hair="#5a4034", style="bun", arm=[(-20, 40), (-60, 20)], arm2=[(-6, 60), (-34, 96)], collar="#e6e0d0")
    b += rect(1018, 700, 70, 52, "#7a3a2a", 4, e=f'transform="rotate(-8 1050 726)"') + rect(1030, 690, 60, 40, "#3a4a6a", 4, e=f'transform="rotate(5 1060 710)"')
    b += peasant(1480, 840, 1.0, -1, sit=False, coat="#7a5a42") + baba(250, 840, 1.0, 1, dress="#8a4a3a")
    return b

def varvara_arrives():
    b = vgrad(0, 0, W, 600, "#3a4468", "#a8726a", "#f0b878")
    b += hill(520, "#4a4a58", 3, 14) + hill(580, "#3a3a46", 4, 12)
    b += rect(0, 620, W, 280, "#4a4a3a") + tufts(4, 650, 880, 50, "#6a6a46")
    b += path("M0 740 L1600 720 L1600 830 L0 850 Z", "#6a5a46")
    # the peasant cottage, lit window, right
    b += rect(1020, 360, 480, 270, "#6a5036") + path("M980 372 L1260 250 L1540 372 Z", "#8a7650") + rect(1100, 440, 90, 90, "#ffc873") + rect(1260, 440, 90, 90, "#ffc873") + rect(1394, 470, 70, 160, "#3a2616")
    b += glow(1145, 485, 160, "#ffc873", .5) + glow(1305, 485, 160, "#ffc873", .5)
    b += line(1146, 440, 1146, 530, "#3a2616", 4) + line(1306, 440, 1306, 530, "#3a2616", 4)
    b += rect(1050, 624, 440, 14, "#4a3a2a") + rect(1070, 636, 150, 14, "#4a3a2a")
    b += tree(900, 660, 240, seed=5, leaf=("#4a4a3a", "#3a4036", "#56563e"))
    # the closed carriage with four horses (two pairs), left
    b += ell(560, 830, 360, 18, "#00000040")
    b += horse(280, 830, .72, -1, "#3a2a22") + horse(330, 806, .72, -1, "#5a3a2a")
    b += line(300, 700, 380, 700, "#2a1a14", 6)
    b += wheel(440, 770, 62, "#1c1814") + wheel(700, 770, 70, "#1c1814")
    b += path("M360 560 L760 560 L780 740 L360 740 Z", "#26222c") + path("M380 480 L740 480 L760 560 L360 560 Z", "#1c1a22") + rect(400, 580, 130, 100, "#3a3c58", 8) + rect(570, 580, 130, 100, "#3a3c58", 8)
    b += circ(380, 520, 10, "#ffd070") + glow(380, 520, 80, "#ffc873", .5) + rect(780, 580, 20, 160, "#1c1814")
    b += servant(790, 800, .62, 1) + servant(840, 810, .6, -1)
    b += varvara(900, 810, .68, 1, dress="#26222c") + dasha(960, 812, .62, 1)
    return b

def empty_wing():
    # the hall of Skvoreshniki, doors open, the stair up to the dark loft door
    b = wall("#b8a888", "#a8987a", "#5a4030", 640)
    b += rect(0, 0, W, 90, "#8a7a5c")
    b += window(180, 150, 260, 380, ("#b8c4d4", "#e8dcc0"), rain=False, curtain=None, garden=True, seed=12)
    b += rect(560, 220, 190, 420, "#3a2a22") + rect(574, 234, 162, 406, "#241a16")  # doorway standing open, dark beyond
    b += path("M560 220 L470 250 L470 640 L560 640 Z", "#6a4a34") + path("M750 220 L840 250 L840 640 L750 640 Z", "#6a4a34")
    b += glow(700, 560, 300, "#ffe2a0", .22)
    # long window light on the floor
    b += path("M180 700 L440 700 L620 880 L100 880 Z", "#f4e4b4", e=op(.25))
    # stair going up to the right, to a narrow door under the roof, ajar and dark
    b += path("M900 640 L1500 340 L1500 380 L930 660 Z", "#3a2a1e")
    for i in range(10):
        x = 920 + i * 58
        yy = 640 - i * 30
        b += rect(x, yy, 58, 30 + i * 30 + 10, "#7a5a3c") + rect(x, yy, 58, 8, "#a8845a")
    b += path("M880 640 L1500 330 L1500 300 L880 600 Z", "#4a3424") + line(900, 600, 1500, 300, "#3a2616", 10)
    b += path("M1400 260 L1600 260 L1600 640 L1400 640 Z", "#6a5a42") + rect(1450, 120, 150, 230, "#2a1a14") + rect(1470, 140, 112, 190, "#0e0a0c")
    b += path("M1470 140 L1540 150 L1540 330 L1470 330 Z", "#5a3c28")
    # an unlit lamp left on the stair-foot table; an empty chair
    b += table(1180, 700, 200, 120, "#8a6a4a") + g(rect(-6, -60, 12, 60, "#b58a42") + ell(0, -66, 22, 12, "#cfd6e4"), 1180, 700, 1)
    b += rect(300, 640, 110, 14, "#5a3a22") + rect(310, 560, 14, 80, "#5a3a22") + rect(396, 560, 14, 80, "#5a3a22") + rect(300, 548, 110, 14, "#5a3a22") + rect(300, 650, 14, 100, "#4a2e1c") + rect(396, 650, 14, 100, "#4a2e1c")
    b += rug(760, 800, 420, "#6e2a2c")
    return b

ITEMS = [
    dict(name="d09_high_road", fn=high_road, part="3.VII", en=3,
         alt="A plump old man with an umbrella and a bundle stands alone on a wide high road between birches; far away a train's smoke drifts over the fields.",
         fig={"caption": "On the high road", "caption_ru": "На большой дороге"}, art_part=False),
    dict(name="d09_peasant_cart", fn=peasant_cart, part="3.VII", en=9,
         alt="A peasant cart on the road with a bearded driver, a woman and the old gentleman on a sack, a cow tied behind.",
         fig={"caption": "A lift in the peasants' cart", "caption_ru": "В крестьянской телеге"}, art_part=False),
    dict(name="d09_gospel_woman", fn=cottage_gospel, part="3.VII", en=81,
         alt="In a peasant cottage the old gentleman sits at a table with a samovar and pancakes while a modest woman offers him her little books.",
         fig={"caption": "The gospel-woman at Hatovo", "caption_ru": "Евангелистка в Хатово"}, art_part=False),
    dict(name="d09_varvara_arrives", fn=varvara_arrives, part="3.VII", en=216,
         alt="At dusk a closed carriage and four horses stand before the lit village cottage; a stately lady in black steps down with her ward.",
         fig={"caption": "Varvara Petrovna arrives", "caption_ru": "Приезд Варвары Петровны"}, art_part=False),
    dict(name="d09_open_doors", fn=empty_wing, part="3.VIII", en=40,
         alt="In the Skvoreshniki house every door stands open and nobody is in sight; a stair climbs to a dark door under the roof.",
         fig={"caption": "Open doors, an empty house", "caption_ru": "Открытые двери, пустой дом"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_d09.json", "w"), ensure_ascii=False, indent=1)
    print(len(ITEMS), "pictures")

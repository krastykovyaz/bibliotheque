#!/usr/bin/env python3
"""Epilogue pictures of Crime and Punishment: the road to Siberia, the river bank with the alabaster kiln, Sonia and Rodion on the steppe."""
import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *


def birch(x, base, h, seed, leaf="#a8a060"):
    r = R(seed)
    b = rect(x - 6, base - h, 12, h, "#d8d4c4") + "".join(rect(x - 6, base - h + i * 40 + 14, 12, 5, "#2a2622") for i in range(int(h / 40)))
    b += "".join(ell(x + r.uniform(-34, 34), base - h + r.uniform(-20, 40), r.uniform(18, 34), r.uniform(12, 24), leaf, op(f"{r.uniform(.6, .9):.2f}")) for _ in range(6))
    return b


def cart(x, y, s=1.0):
    b = horse(-150, 0, .62, 1, "#5a4636")
    b += rect(-10, -92, 190, 46, "#6a5038", 4) + rect(-10, -96, 190, 8, "#4a3826")
    for cx in (20, 150):
        b += circ(cx, -34, 34, "none", 'stroke="#2a2018" stroke-width="7"') + circ(cx, -34, 6, "#2a2018")
    b += line(-40, -62, -10, -66, "#2a2018", 6)
    return g(b, x, y, s)


def pic_road():
    b = vgrad(0, 0, W, 560, "#8e8a96", "#b8b2b0", "#e0cfb0")
    b += "".join(ell(x, y, w, 20, "#d8d0cc", op(".55")) for x, y, w in ((260, 150, 220), (700, 100, 280), (1180, 190, 240), (1450, 90, 160)))
    b += hill(560, "#8c8a8a", 41, 14) + rect(0, 560, W, 340, "#9a8a64")
    b += vgrad(0, 560, W, 340, "#a89a6c", "#8a7650", "#6a5a3c")
    b += tufts(41, 600, 880, 70, "#6a5e3a")
    # the road, winding to the horizon
    b += path("M610 560 C640 580 700 600 650 650 C560 720 360 780 120 900 L1180 900 C1000 800 800 740 790 680 C780 630 760 590 730 560 Z", "#cdbd96", e=op(".9"))
    b += path("M690 560 C720 580 740 600 720 650 C690 720 560 790 470 900", "none", "#8a7a56", 3)
    # verst post, striped
    b += rect(1000, 720, 14, 90, "#e8e0d0") + "".join(rect(1000, 726 + i * 20, 14, 10, "#2a2622") for i in range(4)) + path("M996 720 L1007 706 L1018 720 Z", "#2a2622")
    # birches along the road
    for x, bs, h, sd in ((180, 760, 260, 1), (330, 700, 190, 2), (480, 650, 130, 3), (1220, 700, 220, 4), (1350, 760, 300, 5), (1090, 640, 120, 6)):
        b += birch(x, bs, h, sd)
    # the convoy: a cart and walkers with guards, tiny, far up the road
    b += cart(470, 700, .4)
    for i, x in enumerate((560, 592, 624)):
        b += convict(x, 704 - i * 3, .38, 1, arm=[(10, 56), (14, 100)])
    b += g(officer(0, 0, 1, 1, arm=[(18, 52), (24, 90)]), 664, 704, .38)
    b += g(officer(0, 0, 1, -1), 430, 722, .38)
    # far convoy
    b += "".join(rect(x, 624, 4, 11, "#2a2622") for x in (730, 740, 750, 760))
    # a distant church and a flock of crows
    b += rect(884, 530, 28, 30, "#cbb8a0") + path("M880 530 L898 506 L916 530 Z", "#6a5a50") + circ(898, 498, 6, "#d9b04a")
    for (x, y) in ((260, 380), (320, 350), (380, 395), (1050, 330), (1110, 360)):
        b += path(f"M{x-12} {y} Q{x-4} {y-9} {x} {y} Q{x+4} {y-9} {x+12} {y}", "none", "#2a2630", 3)
    return b


def pic_river_bank():
    b = vgrad(0, 0, W, 420, "#9ec2d8", "#d8e4e8", "#f4e8cc")
    b += "".join(ell(x, y, w, 16, "#ffffff", op(".6")) for x, y, w in ((300, 120, 200), (900, 80, 260), (1350, 160, 190)))
    b += hill(430, "#8aa08a", 52, 16) + hill(450, "#a8b890", 53, 10)
    b += vgrad(0, 440, W, 250, "#a8c0cc", "#7ea0b4", "#5a7c94")
    b += "".join(path(f"M{x} {y} q40 -6 80 0", "none", "#e8f0f4", 3, op(".7")) for x, y in ((120, 520), (420, 580), (700, 500), (1000, 600), (1280, 540), (220, 640), (900, 660)))
    # near bank
    b += path("M0 690 C300 668 700 700 1100 676 C1300 664 1500 680 1600 672 L1600 900 L0 900 Z", "#a88e62")
    b += vgrad(0, 700, W, 200, "#b49a6a", "#8a7248", "#5e4c30")
    b += tufts(52, 720, 880, 50, "#6a7a3c")
    # the shed with the kiln
    b += rect(940, 468, 400, 230, "#6a4a30") + path("M920 472 L1140 396 L1360 472 Z", "#4a3426")
    b += rect(980, 560, 120, 138, "#2a1a14") + glow(1040, 640, 160, "#ff9a48", .5) + rect(1180, 540, 110, 70, "#8a6a48") + line(1180, 575, 1290, 575, "#3a2a1c", 4)
    b += rect(1260, 330, 44, 110, "#8a5a44") + path("M1250 330 L1314 330 L1304 316 L1260 316 Z", "#3a2a24")
    b += ell(1290, 280, 50, 28, "#d8d8d8", op(".65")) + ell(1330, 226, 70, 34, "#e4e4e4", op(".5")) + ell(1380, 160, 84, 40, "#eeeeee", op(".35"))
    # alabaster heaps
    b += path("M780 700 C800 650 880 640 920 700 Z", "#f0ece0") + path("M1360 704 C1390 664 1470 656 1520 704 Z", "#e8e4d6") + path("M60 780 C100 720 220 716 260 790 Z", "#eee8d8")
    # logs on the bank
    b += rect(430, 776, 330, 34, "#6a4a30", 14) + ell(760, 793, 12, 17, "#c8a878") + rect(470, 744, 260, 34, "#5a3c28", 14) + ell(730, 761, 12, 17, "#c8a878")
    # convicts at work, a guard
    b += convict(250, 800, 1.2, 1, arm=[(34, 40), (60, 8)], arm2=[(26, 48), (50, 20)]) + path("M296 575 L336 715", "none", "#4a3624", 10) + rect(322, 708, 38, 28, "#6a6a68", 4)
    b += convict(1000, 760, .8, -1) + convict(1130, 780, .85, 1, arm=[(30, 60), (50, 90)])
    b += g(officer(0, 0, 1, -1), 1480, 820, 1.05)
    b += rodion(600, 812, 1.3, 1, coat="#6a6a68", sit=False, arm=[(20, 70), (30, 120)])
    b += ell(660, 440, 24, 5, "#5a7c94", op(".6"))
    return b


def pic_steppe():
    b = vgrad(0, 0, W, 540, "#7e9ec0", "#f0c8a0", "#fbe8b8")
    b += glow(1050, 480, 480, "#fff0c0", .65) + circ(1050, 480, 60, "#fff6d8")
    b += "".join(ell(x, y, w, 14, "#fbe4d0", op(".6")) for x, y, w in ((300, 150, 240), (800, 100, 200), (1330, 190, 230)))
    # the far bank and river
    b += rect(0, 470, W, 70, "#b8a888", e=op(".9")) + vgrad(0, 540, W, 120, "#d0c0a8", "#9ab0c0")
    b += "".join(path(f"M{x} {y} q50 -6 100 0", "none", "#fbf0d8", 3, op(".6")) for x, y in ((150, 590), (520, 620), (900, 580), (1300, 610)))
    # the steppe: pale gold grass, a far yurt
    b += vgrad(0, 640, W, 260, "#cdb878", "#a89050", "#7a6a3c")
    b += tufts(61, 660, 880, 90, "#e0cc88") + tufts(62, 700, 880, 50, "#6a5a30")
    b += path("M1250 630 C1250 590 1300 576 1320 576 C1340 576 1390 590 1390 630 Z", "#e8e0cc") + rect(1300, 604, 40, 26, "#4a3a2c") + line(1320, 576, 1320, 556, "#3a2a20", 3)
    b += path("M1420 640 C1420 610 1450 600 1465 600 C1480 600 1510 610 1510 640 Z", "#ddd4bc")
    # the log they sit on
    for i, (yy, c) in enumerate(((620, "#6a4a30"), (680, "#5a3c28"), (740, "#6a4a30"))):
        b += rect(380, yy, 760, 58, c, 24) + ell(380, yy + 29, 18, 28, "#c8a878") + line(420, yy + 12, 1100, yy + 12, "#00000030", 3)
    b += rect(500, 780, 500, 40, "#6a5a38", 0, op(".0"))
    b += g(rodion(0, 0, 1, 1, coat="#6a6a68", sit=True, arm=[(50, 60), (90, 84)]), 560, 770, 1.5)
    b += g(sonia(0, 0, 1, -1, sit=True, arm=[(50, 62), (92, 86)], arm2=[(-8, 62), (10, 104)]), 1000, 770, 1.5)
    b += path("M880 566 q18 -30 42 -16 q18 14 6 38 q-14 22 -38 10 z", "#4a6a4a", e=op("0"))
    return b


ITEMS = [
    dict(name="pe_road_to_siberia", fn=pic_road, part="E.I", para=1, alt="A long road across a pale autumn plain toward Siberia: a cart and a few convicts with a guard, birches, a striped verst post, a far church.",
         fig={"caption": "The road to Siberia", "caption_ru": "Дорога в Сибирь"}, art_part=True),
    dict(name="pe_river_bank", fn=pic_river_bank, part="E.II", para=22, alt="A broad Siberian river on a bright spring morning; convicts work by a shed with a kiln and heaps of white alabaster, Raskolnikov among them.",
         fig={"caption": "The river bank, the kiln", "caption_ru": "Берег реки, обжиговая печь"}, art_part=False),
    dict(name="pe_steppe", fn=pic_steppe, part="E.II", para=25, alt="Sonia and Raskolnikov sit facing each other on a log by the river, reaching toward each other's hands, the golden steppe stretching to a low sun.",
         fig={"caption": "Sonia and Rodion on the steppe", "caption_ru": "Соня и Родион в степи"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it["fn"]()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_pe.json", "w"), ensure_ascii=False, indent=1)
    print("written", len(meta))

import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

def rider(fn, x, y, hs=.7, ms=.6, flip=1, hcol="#6a3c24", **k):
    """a rider on a horse: horse feet at (x,y); the rider sits on the back"""
    b = horse(x, y, hs, flip, hcol)
    b += fn(x + 6 * flip, y - 170 * hs + 100 * ms - 8, ms, flip, sit=True, **k)
    return b

def tent(x, y, s=1.0, col="#e8e0cc"):
    return g(path("M-90 0 L0 -110 L90 0 Z", col) + path("M0 -110 L-30 0 L30 0 Z", "#00000018") + line(0, -110, 0, -128, "#6a5a48", 4), x, y, s)

def figs(fn, pts, **k):
    return "".join(fn(x, y, s, **k) for x, y, s in pts)

# ---------------------------------------------------------------- 1. Napoleon receives Balashev at Vilna
def w07_napoleon():
    b = wall("#cfc3a8", "#b8aa8a", floor="#4a3a30", fy=640)
    b += window(1100, 120, 260, 360, sky=("#bcd0e4", "#e8e2c8"), rain=False, curtain="#7a2a34", garden=False)
    b += frame(260, 150, 190, 250, "#5a6a58") + frame(520, 180, 120, 160, "#7a5a48")
    b += table(1330, 640, 420, 170, cloth="#6a2a34") + candle(1260, 560, 1.4) + glow(1260, 520, 140, "#ffd890", .5)
    b += rug(760, 800, 620, "#7a2a2c")
    b += figs(soldier_fr, [(1480, 700, 1.0)])
    b += napoleon(1040, 790, 2.0, flip=-1) + man(440, 800, 1.9, coat="#3a5238", trousers="#e8e4d8", hair="#3a2a20", style="short", moust="#3a2a20", tilt=10)
    b += figs(lambda x, y, s: man(x, y, s, coat="#2a3a68", trousers="#e2ded2", hair="#3a2c22", style="short"), [(1560, 760, 1.3)])
    return b

# ---------------------------------------------------------------- 2. The camp at Drissa
def w07_drissa():
    b = vgrad(0, 0, W, 520, "#a8c0d4", "#e6dcc0", "#f2dca8") + glow(1180, 300, 420, "#fff0c0", .6)
    b += hill(470, "#a4b088", 3, 18) + rect(0, 520, W, 380, "#8a9a62")
    b += path("M-40 600 C300 560 700 630 1000 590 C1300 560 1500 610 1700 580 L1700 690 C1400 720 1100 670 800 700 C500 730 200 690 -40 720 Z", "#86a8c0") + path("M0 640 C300 610 700 670 1000 630", "none", "#dceaf0", 3, op(.6))
    b += path("M0 530 L260 500 L520 530 L800 505 L1100 528 L1400 506 L1600 526 L1600 560 L0 560 Z", "#6a5a3a") + path("M0 548 L1600 548", "none", "#8a7a52", 4)
    for i, (x, y, s) in enumerate([(160, 540, .5), (330, 548, .55), (520, 540, .5), (760, 546, .55), (1010, 540, .5), (1250, 546, .55), (1470, 540, .5)]):
        b += tent(x, y, s)
    b += tufts(5, 700, 890, 60, "#5a7040")
    b += figs(soldier_ru, [(250, 700, .75), (330, 720, .75), (1280, 710, .8)])
    b += hussar(980, 700, .9, flip=-1)
    b += rider(lambda x, y, s, f, **k: man(x, y, s, f, coat="#3a5a3a", trousers="#e8e4d8", hair="#3a2a20", **k), 1380, 800, .8, .68, flip=-1, hcol="#3a3028")
    b += andrei(610, 840, 1.55) + man(840, 835, 1.5, coat="#3a5238", trousers="#e8e4d8", hair="#e0dccf", style="short", moust="#c8c0b0", wide=1.2, flip=-1)
    b += man(1130, 790, 1.2, coat="#8a8478", trousers="#e2ded2", hair="#4a3a2a", style="short", flip=-1)
    return b

# ---------------------------------------------------------------- 3. Rostov's charge at Ostrovna
def w07_charge():
    b = vgrad(0, 0, W, 560, "#9aa8bc", "#d8d4c0", "#efe0b0") + glow(300, 330, 380, "#fff0c0", .5)
    b += hill(430, "#a8b088", 4, 16) + hill(480, "#8a9a68", 6, 14) + rect(0, 530, W, 380, "#7e9060")
    b += "".join(tree(x, 490, 170, "#3a2a1e", ("#3f5a34", "#4e6a3a", "#33482c"), seed=60 + i) for i, x in enumerate((90, 200, 1480)))
    b += path("M0 700 C400 660 900 700 1600 640 L1600 900 L0 900 Z", "#7a8a54") + path("M200 900 C500 780 800 720 1200 690 L1260 698 C900 740 650 800 480 900 Z", "#c0aa80")
    b += tufts(8, 700, 890, 70, "#4a6034")
    # French dragoons (dark blue) fleeing/chasing at the back, small
    for i, (x, y) in enumerate([(560, 600), (680, 590), (820, 606), (940, 596)]):
        b += rider(soldier_fr, x, y, .34, .3, flip=1, hcol="#4a3020")
    # Russian hussars charging, large, leftwards-to-right
    for i, (x, y, s) in enumerate([(820, 840, .78), (1080, 880, .9), (1340, 860, .95)]):
        b += rider(hussar, x, y, s, s * .85, flip=-1, hcol=["#5a3a24", "#2e2420", "#7a4a2c"][i])
    b += rider(nikolai, 600, 800, .95, .85, flip=1, hcol="#3a2a22")
    b += rect(0, 0, W, 0, "none") + path("M200 560 q60 -50 120 -20 q70 -50 140 -10 q-40 40 -120 30 Z", "#d8d0bc", None, 0, op(.35))
    return b

# ---------------------------------------------------------------- 4. Natasha sings, Pierre comes in
def w07_music():
    b = wall("#d8cab0", "#c0b090", floor="#5a4030", fy=640)
    b += window(190, 110, 300, 400, sky=("#9fc0dc", "#ece4c8"), rain=False, curtain="#4a6a58", garden=True)
    b += frame(760, 130, 180, 230, "#6a5a48") + frame(1020, 150, 130, 170, "#587058")
    b += piano(780, 640, 1.5) + candle(700, 470, 1.3) + glow(700, 450, 150, "#ffd890", .45)
    b += rug(800, 800, 640, "#4a6a58")
    b += rect(1280, 150, 200, 500, "#4a3024", 6) + rect(1296, 166, 168, 468, "#3a2418", 4) + circ(1448, 410, 8, GOLD)
    b += natasha(560, 800, 1.7, flip=1) + pierre(1190, 810, 1.75, flip=-1)
    b += glow(1000, 460, 400, "#fff0c0", .22)
    return b

# ---------------------------------------------------------------- 5. Opener: 1812, the highroad east of Smolensk
def w07_road_1812():
    b = vgrad(0, 0, W, 560, "#7a6a8a", "#e69a6a", "#f4c880") + glow(1050, 480, 520, "#ffd890", .8)
    b += hill(470, "#8a7a78", 11, 18) + hill(520, "#6a6a58", 12, 18)
    # distant burning town
    for i in range(7):
        b += rect(980 + i * 34, 505 - (i % 3) * 8, 26, 30, "#3a2a30")
    b += glow(1100, 480, 200, "#ff9040", .8)
    b += path("M1030 500 C1000 400 1090 330 1040 230 C1120 300 1170 400 1130 500 Z", "#4a3a42", None, 0, op(.55)) + path("M1100 480 C1070 380 1170 300 1180 190 C1250 280 1270 380 1190 490 Z", "#5a4a50", None, 0, op(.45))
    b += path("M600 280 C700 240 840 270 920 230 C1040 190 1180 240 1360 200 C1260 270 1100 280 960 300 C820 320 700 300 600 280 Z", "#6a5a66", None, 0, op(.35))
    b += rect(0, 520, W, 380, "#7a7a4a") + vgrad(0, 560, W, 340, "#8a8a52", "#4a5430")
    # the highroad running to the horizon
    b += path("M640 900 C700 820 800 720 960 620 C1040 570 1080 540 1100 524 L1130 524 C1130 560 1110 600 1060 660 C980 740 900 820 880 900 Z", "#bba680")
    # rye fields
    for i in range(6):
        b += path(f"M{60+i*60} 900 L{300+i*80} 620 L{360+i*80} 620 L{140+i*70} 900 Z", "#c8b060", None, 0, op(.5))
    b += tufts(14, 700, 890, 60, "#4a5a32")
    # column of Russian soldiers on the road, receding
    for i in range(14):
        t = i / 13
        y = 880 - t * 340
        x = 770 + t * 330 - (1 - t) * 20
        s = .8 - t * .62
        b += soldier_ru(x, y, s)
    for i in range(5):
        t = i / 4
        y = 860 - t * 280
        b += soldier_ru(900 + t * 160 + 40 * (1 - t), y, .7 - t * .5, flip=1)
    b += g(path("M-30 0 L30 0 L24 -50 L-24 -50 Z", "#5a4a38") + circ(-22, 4, 14, "#2a2420") + circ(22, 4, 14, "#2a2420"), 560, 850, 1.1)
    b += cossack(480, 800, 1.2, flip=1)
    b += path("M0 880 C300 840 700 880 1000 900 L0 900 Z", "#2a3018", None, 0, op(.7))
    return b

# ---------------------------------------------------------------- 6. Alpatych leaves Bald Hills
def w07_alpatych():
    b = vgrad(0, 0, W, 520, "#a8c4dc", "#e4e0c4", "#f4e0b0") + glow(1300, 260, 380, "#fff0c0", .55)
    b += hill(430, "#a8b488", 3, 18) + hill(480, "#8aa066", 5, 16) + rect(0, 520, W, 380, "#7a9456")
    b += path("M0 560 C400 530 900 580 1600 540 L1600 700 C1000 690 400 710 0 690 Z", "#c8b060", None, 0, op(.8)) + path("M0 620 C500 600 1000 640 1600 610", "none", "#a8943c", 4, op(.5))
    b += house(380, 620, 1.1, "#efe3c4", "#5a6a50") + "".join(tree(x, 640, 220, "#3a2a1e", ("#3f5a34", "#4e6a3a", "#33482c"), seed=70 + i) for i, x in enumerate((70, 640, 720)))
    b += vgrad(0, 690, W, 210, "#7a9456", "#4a6a38") + path("M300 900 C500 800 800 760 1100 790 C1300 810 1500 780 1600 760 L1600 830 C1400 860 1250 850 1100 840 C800 820 600 880 500 900 Z", "#c9b48a")
    b += tufts(9, 720, 890, 50, "#3a5a2c")
    # the little trap with three roans
    for i, (dx, dy, c) in enumerate([(0, 0, "#8a5a44"), (-130, 20, "#7a4a38"), (-260, 0, "#935f48")]):
        b += horse(1180 + dx, 780 + dy, .6, 1, c)
    b += g(rect(0, -80, 220, 60, "#6a4a30", 6) + rect(10, -120, 200, 40, "#8a6a44", 6) + circ(50, -10, 32, "#2a2420") + circ(50, -10, 22, "#7a6a50") + circ(180, -10, 32, "#2a2420") + circ(180, -10, 22, "#7a6a50"), 1230, 800, 1.0)
    b += man(1310, 800, 1.3, coat="#4a5a7a", trousers="#2a2630", hair="#d8d4cc", style="short", sit=True, tilt=0)
    b += ell(1310, 604, 46, 12, "#efe9dc") + ell(1310, 592, 28, 22, "#efe9dc")
    # the family seeing him off
    b += woman(560, 850, 1.45, dress="#6a5a8a", hair="#4a3a2a") + woman(700, 860, 1.35, dress="#8a6a4a", hair="#9a968c", style="bun")
    b += child(650, 870, 1.2, col="#a8484a") + peasant(900, 830, 1.2, flip=-1)
    return b

# ---------------------------------------------------------------- 7. Andrei at the empty pond of Bald Hills
def w07_pond():
    b = vgrad(0, 0, W, 520, "#b8c4d0", "#e6dcc0", "#f2d8a0") + glow(1340, 200, 400, "#fff0c0", .5)
    b += hill(420, "#a8a888", 3, 14) + hill(480, "#90a068", 5, 14) + rect(0, 520, W, 380, "#8a9a5a")
    b += house(1220, 560, 1.0, "#e4d6b4", "#6a6a58") + glow(1220, 440, 240, "#fff0c0", .15)
    b += "".join(tree(x, 590, 240, "#3a2a1e", ("#4f6a3a", "#5e7a44", "#44603a"), seed=80 + i) for i, x in enumerate((780, 1520, 1010)))
    b += vgrad(0, 600, W, 300, "#a0a85c", "#7a8a4a")
    # the dried pond with the torn wharf
    b += ell(480, 700, 420, 110, "#b0a870") + ell(480, 706, 390, 90, "#7aa0b0") + ell(430, 700, 150, 28, "#a0c4d0", op(.6))
    b += g(f'<g transform="rotate(8)">' + rect(-90, -8, 180, 20, "#6a4a30") + line(-70, 12, -70, 40, "#4a3020", 6) + line(70, 12, 70, 40, "#4a3020", 6) + '</g>', 520, 710, 1.1)
    b += tufts(7, 740, 890, 60, "#6a7a3a") + path("M200 900 C500 840 900 800 1180 770 L1220 780 C960 830 700 880 560 900 Z", "#c0aa80")
    # fallen limes, a mare and a foal wandering
    b += horse(1000, 810, .6, -1, "#e0d8c8") + horse(1100, 830, .38, -1, "#c8b8a0")
    # Andrei riding up on his horse
    b += rider(andrei, 330, 880, 1.15, 1.05, flip=1, hcol="#3a2a22")
    b += peasant(1380, 880, 1.15, flip=-1, sit=True)
    return b

ITEMS = [
 dict(name="w07_napoleon", fn=w07_napoleon, part="3.1.VI", en=4,
      alt="Napoleon, short and stout in a grey greatcoat, faces the bowing Russian envoy Balashev in a lamplit study of the palace at Vilna.",
      fig={"caption": "Napoleon receives Balashev at Vilna", "caption_ru": "Наполеон принимает Балашева"}, art_part=False),
 dict(name="w07_drissa", fn=w07_drissa, part="3.1.IX", en=1,
      alt="Prince Andrei and a general by the river Drissa, with the white tents and earthworks of the fortified Russian camp behind them.",
      fig={"caption": "The camp at Drissa", "caption_ru": "Лагерь в Дриссе"}, art_part=False),
 dict(name="w07_charge", fn=w07_charge, part="3.1.XV", en=1,
      alt="Hussars gallop across a summer field after Nikolai Rostov, toward the blue French dragoons in the distance.",
      fig={"caption": "Rostov's charge", "caption_ru": "Атака Ростова"}, art_part=False),
 dict(name="w07_music", fn=w07_music, part="3.1.XX", en=4,
      alt="In a bright music room Natasha stands singing scales by the piano while stout Pierre comes in at the far side.",
      fig={"caption": "Natasha sings again", "caption_ru": "Наташа снова поёт"}, art_part=False),
 dict(name="w07_road_1812", fn=w07_road_1812, part="3.2.I", en=0,
      alt="At sunset a column of Russian soldiers marches along a highroad toward a burning town far on the horizon.",
      fig={"caption": "The road of 1812", "caption_ru": "Дорога двенадцатого года"}, art_part=True),
 dict(name="w07_alpatych", fn=w07_alpatych, part="3.2.IV", en=2,
      alt="The steward Alpatych, in a white hat, sets off from Bald Hills in a small trap with three roan horses, seen off by the household.",
      fig={"caption": "Alpatych leaves Bald Hills", "caption_ru": "Алпатыч уезжает из Лысых Гор"}, art_part=False),
 dict(name="w07_pond", fn=w07_pond, part="3.2.V", en=3,
      alt="Prince Andrei rides up to the deserted pond at Bald Hills, where the washing wharf floats broken and an old peasant sits by the garden.",
      fig={"caption": "Bald Hills, abandoned", "caption_ru": "Лысые Горы опустели"}, art_part=False),
]

if __name__ == "__main__":
    meta = []
    os.makedirs("art", exist_ok=True)
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_w07.json", "w"), ensure_ascii=False, indent=1)

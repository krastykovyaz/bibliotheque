import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *


def smoke(seed, x0, x1, y0, y1, n, col="#8a8680", o=.5):
    r = R(seed)
    return "".join(ell(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(50, 130), r.uniform(26, 60), col, op(r.uniform(.25, o))) for _ in range(n))


def cannon(x, y, s=1.0, flip=1):
    b = path("M-60 -34 L70 -52 L74 -40 L-56 -18 Z", "#2a2a2e") + circ(-20, -16, 24, "#5a3c26") + circ(-20, -16, 8, "#2a1c14") + path("M-44 -6 L-84 6", "none", "#3a2a1c", 8)
    return g(b, x, y, s, flip)


def tent(x, y, s=1.0, col="#d8d0b8"):
    return g(path("M-90 0 L0 -90 L90 0 Z", col) + path("M0 -90 L0 0", "none", "#00000030", 3), x, y, s)


def bonfire(x, y, s=1.0):
    b = glow(0, -30, 130, "#ffb050", .6) + path("M-24 0 L0 -64 L26 0 Z", "#e8782c") + path("M-12 0 L2 -40 L14 0 Z", "#ffd070")
    b += line(-34, 4, 34, -6, "#3a2418", 7) + line(-30, -6, 34, 6, "#3a2418", 7)
    return g(b, x, y, s)


def bed(x, y, s=1.0):
    b = rect(-200, -70, 400, 30, "#5a3a24") + rect(-210, -150, 20, 150, "#4a2e1c") + rect(190, -110, 20, 110, "#4a2e1c")
    b += path("M-190 -70 C-180 -110 150 -110 190 -70 Z", "#d8d2c2") + path("M-100 -72 C-60 -106 100 -102 190 -72 Z", "#8a9a8a")
    b += ell(-150, -100, 56, 24, "#efe9dc")
    return g(b, x, y, s)


def icon_lamp(x, y):
    return glow(x, y, 120, "#ffb050", .5) + line(x, y - 60, x, y - 14, "#8a6a30", 3) + path(f"M{x-12} {y-14} L{x+12} {y-14} L{x+8} {y+6} L{x-8} {y+6} Z", "#c04030") + path(f"M{x-4} {y-10} q4 -14 8 0 Z", "#ffe090")


# ---------- 1. the sick room at Bogucharovo: the lamp, the bed, Marya keeping watch
def w08_01():
    b = wall("#6e5a48", "#5a4838", "#3a251c", 650)
    b += glow(1100, 380, 700, "#ffb860", .25)
    b += window(1150, 140, 220, 330, sky=("#1c2238", "#3a3e58"), rain=False, curtain="#4a2a30", garden=False)
    b += icon_lamp(330, 250) + rect(290, 280, 80, 120, "#7a5a30") + rect(298, 288, 64, 104, "#c8a050")
    b += rug(800, 800, 560, "#5a2a2c")
    b += bed(560, 700, 1.5)
    b += table(1250, 700, 260, 150, cloth="#d8cfb8") + lamp(1250, 556, 1.2) + cup(1180, 548) + candle(1340, 548)
    b += ell(340, 548, 34, 28, SKIN2) + path("M306 540 C310 506 370 506 376 540 C360 524 330 524 306 540 Z", "#ece8e0")
    b += marya(960, 850, 1.55, flip=-1)
    return b


# ---------- 2. Marya speaks to the peasants at the barn
def w08_02():
    b = vgrad(0, 0, W, 560, "#9ab4c8", "#d8d8c0", "#f2dcb0") + glow(1300, 420, 400, "#fff0c0", .5)
    b += hill(470, "#a9b58c", 4, 20) + hill(520, "#86a06c", 6, 22)
    b += house(300, 600, 1.1, "#d9c9a4", "#5a6a50")
    b += rect(1150, 330, 380, 270, "#9a7a4e") + path("M1120 340 L1340 230 L1560 340 Z", "#6a5238") + rect(1290, 430, 110, 170, "#3a281c")
    b += vgrad(0, 600, W, 300, "#8aa060", "#4a6234") + tufts(5, 620, 890, 60, "#33502a")
    b += path("M300 900 C500 780 800 700 1000 640 L1060 650 C900 740 800 820 720 900 Z", "#c9b48a")
    for i, x in enumerate((60, 1500, 1580)):
        b += tree(x, 640 + i * 10, 260, "#3a2a1e", ("#3f5a34", "#4e6a3a", "#5a7a40"), seed=60 + i)
    r = R(8)
    xs = [(820, 700), (900, 720), (970, 690), (1060, 730), (1140, 700), (860, 770), (940, 790), (1030, 780), (1110, 800), (1190, 770), (780, 820), (1000, 850), (1180, 840), (900, 860)]
    for i, (x, y) in enumerate(xs):
        s = .9 + (y - 690) / 700
        b += peasant(x, y + 40, s, flip=-1, coat=r.choice(["#6a6050", "#7a6e58", "#5e5a4c", "#8a7a60"]))
    b += marya(520, 830, 1.5)
    b += woman(430, 830, 1.35, hair="#8a8680", dress="#6a5a68", style="bun")
    return b


# ---------- 3. Kutuzov rides into the village on a small sorrel horse
def w08_03():
    b = vgrad(0, 0, W, 560, "#8aa6c8", "#c8d4d8", "#f0e0bc") + hill(450, "#a9b58c", 14, 18) + hill(500, "#8aa070", 15, 20)
    b += house(250, 560, .9, "#d8c8a0", "#5a6a50") + rect(1280, 380, 200, 180, "#b89a68") + path("M1260 390 L1380 320 L1500 390 Z", "#6a5238")
    b += vgrad(0, 560, W, 340, "#a0a070", "#6a6a40") + path("M-40 700 C400 660 1000 700 1700 660 L1700 900 L-40 900 Z", "#b9a478")
    for i, x in enumerate((560, 760, 1060)):
        b += tree(x, 590, 230, "#3a2a1e", ("#4a6a3a", "#5e7e44", "#3f5a34"), seed=70 + i)
    for i, x in enumerate(range(1160, 1560, 60)):
        b += soldier_ru(x, 830 + (i % 2) * 30, 1.0, flip=-1)
    for i, x in enumerate(range(100, 420, 62)):
        b += soldier_ru(x, 850 + (i % 2) * 24, 1.05)
    b += horse(800, 800, 1.05, 1, col="#b0703a")
    b += kutuzov(790, 735, 1.0)
    b += andrei(1030, 850, 1.1, flip=-1)
    b += denisov(1180, 830, 1.1, flip=-1)
    return b


# ---------- 4. the hill at Mozhaisk: wounded carts, singing cavalry, the cathedral bells
def w08_04():
    b = vgrad(0, 0, W, 560, "#7ea8d0", "#bcd0dc", "#f4e4b8") + glow(1300, 250, 360, "#fff4d0", .6)
    b += hill(420, "#a3b088", 21, 20)
    b += rect(80, 280, 190, 190, "#efe6d2") + rect(140, 180, 70, 110, "#efe6d2") + path("M120 290 C100 220 150 180 175 120 C200 180 250 220 230 290 Z", "#4a7a6a") + line(175, 120, 175, 70, GOLD, 4) + line(165, 90, 185, 90, GOLD, 4)
    b += rect(120, 360, 22, 60, "#4a3a3a", 10) + rect(210, 360, 22, 60, "#4a3a3a", 10)
    b += path("M0 560 L0 900 L1600 900 L1600 460 C1300 470 900 520 520 640 C340 600 160 580 0 560 Z", "#a89870")
    b += path("M1600 460 C1300 470 900 520 520 640 L420 900 L1000 900 L1600 520 Z", "#c4b080")
    # the winding road down the slope
    b += path("M1500 440 C1200 480 900 560 700 680 C560 760 420 840 260 900 L760 900 C860 830 980 760 1140 680 C1300 600 1480 520 1600 490 Z", "#ceb890")
    b += tufts(3, 560, 890, 70, "#7a7040")
    # cavalry coming down with singers
    for i in range(6):
        t = i / 5
        x, y, s = 1380 - t * 780, 520 + t * 250, .5 + t * .6
        b += horse(x, y, s * .7, -1, col=["#6a3c24", "#2a2420", "#8a5a30"][i % 3]) + hussar(x - 8 * s, y - 50 * s, s * .9, flip=-1)
    # a cart of wounded in the foreground
    b += rect(1000, 700, 330, 40, "#7a5a38") + circ(1060, 760, 44, "#5a3c26") + circ(1060, 760, 14, "#2a1c14") + circ(1270, 760, 44, "#5a3c26") + circ(1270, 760, 14, "#2a1c14")
    b += soldier_ru(1100, 710, .9, sit=True, seat=True) + soldier_ru(1190, 710, .9, sit=True, seat=True, flip=-1)
    b += horse(920, 800, .8, 1, col="#4a3a2a")
    b += pierre(480, 860, 1.45, coat="#6a4a30") 
    b += soldier_ru(330, 880, 1.3, flip=1)
    return b


# ---------- 5. Prince Andrei in the shed at Knyazkovo, the eve of battle
def w08_05():
    b = vgrad(0, 0, W, 640, "#d8946a", "#f0b878", "#f6d8a0") + glow(1100, 560, 520, "#ffe0a0", .7)
    b += hill(560, "#9a8458", 31, 18) + vgrad(0, 640, W, 260, "#7a7a44", "#4a5030")
    b += tufts(9, 660, 890, 60, "#3a4a24")
    # oat shocks
    for x in range(700, 1500, 90):
        b += path(f"M{x} 700 L{x+22} 640 L{x+44} 700 Z", "#c8a850") + line(x + 22, 640, x + 22, 700, "#8a6a30", 2)
    # birches
    for i, x in enumerate((880, 960, 1040, 1120, 1200, 1280)):
        base = 700 + (i % 2) * 8
        b += rect(x - 6, base - 230, 12, 230, "#e8e4da") + "".join(rect(x - 6, base - 20 - k * 38, 12, 5, "#2a2624") for k in range(5)) + ell(x, base - 232, 26, 20, "#7a8a40", op(.8))
    # soldiers' fires in the distance
    for x, y in ((1180, 760), (1340, 780), (1450, 745)):
        b += bonfire(x, y, .55) + soldier_ru(x - 50, y + 20, .5) + soldier_ru(x + 50, y + 20, .5, flip=-1)
    # the broken shed in the foreground
    b += rect(60, 300, 560, 560, "#4a3a2c") + path("M20 310 L340 190 L660 310 Z", "#3a2c20") + rect(120, 440, 440, 420, "#8a6a40") + rect(120, 440, 440, 40, "#6a4c2c")
    b += vgrad(120, 480, 440, 380, "#c89a60", "#a0784a")
    b += path("M410 300 L560 420 L520 460 L400 360 Z", "#2a1e16", None, 0, op(.7)) + rect(480, 640, 160, 220, "#d8a45a", 0, op(.0))
    b += rect(150, 800, 380, 40, "#a8884a") + path("M170 800 C260 760 440 760 510 800 Z", "#7a5a38")
    b += andrei(330, 830, 1.15, flip=1) + path("M130 850 C150 720 520 720 540 850 Z", "#c8a050") + path("M170 840 C200 760 480 760 510 840", "none", "#8a6a30", 4)
    return b


# ---------- 6. Raevsky's battery: Pierre on the knoll, smoke, guns
def w08_06():
    b = vgrad(0, 0, W, 520, "#a8a8a0", "#c8c4b0", "#e8dcb8") + glow(900, 300, 500, "#fff0c0", .35)
    b += hill(400, "#8f9a74", 41, 16) + hill(450, "#7a8a5c", 42, 14)
    b += smoke(1, 100, 1500, 300, 560, 24, "#9a948a", .55) + smoke(2, 600, 1500, 260, 440, 12, "#6e6a66", .45)
    # far lines of men
    for i, x in enumerate(range(100, 1500, 70)):
        b += soldier_fr(x, 500 + (i % 3) * 8, .26, flip=1)
    for i, x in enumerate(range(260, 1000, 54)):
        b += soldier_ru(x, 590 + (i % 2) * 8, .3, flip=1)
    b += smoke(3, 0, 1600, 470, 620, 14, "#b8b2a4", .5)
    # the knoll with the earthwork
    b += path("M-40 900 L-40 700 C200 640 500 620 800 640 C1100 620 1400 650 1700 700 L1700 900 Z", "#8a7a52")
    b += path("M-40 700 C200 640 500 620 800 640 C1100 620 1400 650 1700 700 L1700 730 C1400 690 1100 670 800 690 C500 670 200 690 -40 740 Z", "#6a5a3a")
    b += "".join(rect(x, 700, 50, 40, "#9a8a60") + line(x, 700, x + 50, 700, "#5a4a2c", 3) for x in range(40, 1560, 110))
    b += tufts(11, 740, 890, 40, "#5a5a30")
    b += cannon(380, 790, 1.5, 1) + cannon(1020, 800, 1.6, 1) + cannon(1400, 790, 1.4, 1)
    b += soldier_ru(250, 800, .95, flip=1) + soldier_ru(480, 810, .95, flip=1) + soldier_ru(1150, 810, 1.0, flip=1) + soldier_ru(1290, 815, 1.0, flip=-1)
    b += pierre(780, 880, 1.45, flip=1)
    b += glow(600, 700, 120, "#ffd070", .45) + glow(1230, 710, 110, "#ffd070", .4)
    return b


# ---------- 7. Kutuzov on the rug-covered bench, listening
def w08_07():
    b = vgrad(0, 0, W, 560, "#aab0b4", "#cdc6b0", "#e6d4a8") + smoke(5, 0, 1600, 280, 520, 18, "#9a958c", .45)
    b += hill(480, "#8a9468", 51, 14) + smoke(6, 200, 1400, 440, 540, 10, "#7a7670", .5)
    b += vgrad(0, 540, W, 360, "#8a9060", "#5e6a3c") + tufts(13, 560, 890, 60, "#3f5028")
    b += path("M-40 900 L400 700 L1700 760 L1700 900 Z", "#a8946a", None, 0, op(.5))
    # a hut and trees behind
    b += rect(1180, 380, 300, 190, "#b89a68") + path("M1160 390 L1330 300 L1500 390 Z", "#6a5238") + rect(1300, 460, 60, 110, "#3a281c")
    b += tree(120, 600, 280, "#3a2a1e", ("#4a6a3a", "#5e7e44", "#3f5a34"), seed=81)
    # the bench with a rug
    b += kutuzov(800, 790, 1.55)
    b += rect(540, 640, 520, 160, "#6a3030") + rect(540, 636, 520, 14, "#c8a050") + rect(540, 650, 520, 150, "#00000020")
    b += path("M540 640 L1060 640 L1060 660 L540 660 Z", "#8a3a3a")
    for x, y, s, c in ((1240, 840, 1.3, "#41593a"), (1370, 860, 1.35, "#41593a"), (400, 850, 1.3, "#41593a")):
        b += man(x, y, s, flip=-1 if x > 800 else 1, coat=c, trousers="#e8e4d8", hair="#5a3a24", style="short")
    b += horse(1500, 870, 1.0, -1, col="#7a4a2c")
    b += smoke(7, 100, 1500, 120, 300, 8, "#7a766e", .5)
    return b


ITEMS = [
    dict(name="w08_01", fn=w08_01, part="3.2.VIII", en=8, alt="A night room by an icon lamp: the old prince lies stricken in bed while his daughter keeps watch beside him.",
         fig={"caption": "The sickroom at Bogucharovo", "caption_ru": "Комната больного в Богучарове"}, art_part=False),
    dict(name="w08_02", fn=w08_02, part="3.2.XI", en=12, alt="Princess Mary stands before a crowd of Bogucharovo peasants gathered in front of the barn on a summer day.",
         fig={"caption": "Marya before the peasants", "caption_ru": "Марья перед мужиками"}, art_part=False),
    dict(name="w08_03", fn=w08_03, part="3.2.XV", en=12, alt="Kutuzov, old and stout, rides a small sorrel horse into a village street between cheering soldiers.",
         fig={"caption": "Kutuzov takes command", "caption_ru": "Кутузов принимает армию"}, art_part=False),
    dict(name="w08_04", fn=w08_04, part="3.2.XX", en=0, alt="On the road below Mozhaisk, singing cavalry pass a cart of wounded soldiers while Pierre stands by his carriage under the cathedral.",
         fig={"caption": "The road below Mozhaisk", "caption_ru": "Дорога под Можайском"}, art_part=False),
    dict(name="w08_05", fn=w08_05, part="3.2.XXIV", en=0, alt="At sunset Prince Andrei sits in a broken shed looking out at birches, oat shocks and the distant fires of the regiment.",
         fig={"caption": "Andrei on the eve", "caption_ru": "Андрей накануне боя"}, art_part=False),
    dict(name="w08_06", fn=w08_06, part="3.2.XXXI", en=24, alt="Pierre stands among the guns on the earthwork knoll while smoke drifts over the lines of men below.",
         fig={"caption": "Pierre at the battery", "caption_ru": "Пьер на батарее"}, art_part=False),
    dict(name="w08_07", fn=w08_07, part="3.2.XXXV", en=0, alt="Kutuzov sits heavily on a rug-covered bench in the grey smoke of the battle while officers stand around him.",
         fig={"caption": "Kutuzov listens", "caption_ru": "Кутузов слушает"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_w08.json", "w"), ensure_ascii=False, indent=1)

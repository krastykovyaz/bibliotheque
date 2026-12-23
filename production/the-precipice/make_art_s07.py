#!/usr/bin/env python3
"""The Precipice, segment 07: chapters 4.X-5.VIII (the crisis and its aftermath)."""
import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *


# ------------------------------------------------------------------ local helpers
def starry(seed, n=70, y1=420):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, y1), r.uniform(.8, 2), "#fff6dc", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(n))

def mist(seed, y0, y1, n, col="#e8eee0", o=.22):
    r = R(seed)
    return "".join(ell(r.uniform(0, W), r.uniform(y0, y1), r.uniform(160, 340), r.uniform(14, 34), col, op(f"{r.uniform(.4, 1) * o:.2f}")) for _ in range(n))

def lit_window(x, y, w, h):
    return glow(x + w / 2, y + h / 2, w * 1.5, "#ffc873", .45) + rect(x - 8, y - 8, w + 16, h + 16, "#2a1a14", 3) + rect(x, y, w, h, "#ffd48a") + \
        line(x + w / 2, y, x + w / 2, y + h, "#2a1a14", 6) + line(x, y + h * .4, x + w, y + h * .4, "#2a1a14", 5)

def arbour(x, y, s=1.0, col="#4a3a2c", roof="#2e241c"):
    b = rect(-150, -20, 300, 20, col) + "".join(rect(px, -230, 14, 230, col) for px in (-150, 136))
    b += rect(-160, -250, 320, 20, roof) + path("M-180 -248 L0 -330 L180 -248 Z", roof)
    b += "".join(rect(-150 + i * 30, -190, 6, 190, col, 0, op(.6)) for i in range(1, 10)) + rect(-150, -110, 300, 10, col)
    b += rect(-120, -76, 240, 14, "#5a4630") + rect(-110, -62, 12, 62, col) + rect(98, -62, 12, 62, col)
    return g(b, x, y, s)

def bench(x, y, s=1.0, col="#5a4630"):
    b = rect(-100, -70, 210, 12, col, 3) + rect(-100, -130, 210, 10, col, 3) + rect(-90, -62, 10, 62, col) + rect(88, -62, 10, 62, col) + rect(-90, -130, 8, 70, col) + rect(96, -130, 8, 70, col)
    return g(b, x, y, s)

def shawl(x, y, s=1.0, col="#17151c"):
    return g(path("M-60 0 C-50 -30 -20 -44 10 -34 C40 -40 66 -24 60 0 C30 12 -30 12 -60 0 Z", col) + path("M-10 -30 C0 -18 14 -16 30 -30", "none", "#00000060", 4), x, y, s)

def volga(y0, y1, c1, c2):
    b = vgrad(0, y0, W, y1 - y0, c1, c2)
    r = R(9)
    for _ in range(26):
        b += line(r.uniform(0, W), r.uniform(y0 + 8, y1), r.uniform(0, W) * .0 + 0, 0, "none", 0) if False else ""
    return b

def ripples(seed, y0, y1, n, col, o=.35):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(0, W), r.uniform(y0, y1)
        out += line(x, y, x + r.uniform(40, 120), y, col, 2, op(f"{r.uniform(.15, o):.2f}"))
    return out

def candle_lamp(x, y, s=1.0):
    return candle(x, y, s)


# ------------------------------------------------------------------ 1. the chapel
def chapel():
    b = rect(0, 0, W, 700, "#3a2c26") + "".join(rect(x, 0, 18, 700, "#2e221d", 0, op(.7)) for x in range(20, W, 120))
    b += vgrad(0, 700, W, 200, "#4a3626", "#1c120e")
    b += "".join(line(0, 700 + i * 34, W, 700 + i * 34, "#00000055", 3) for i in range(1, 6))
    # icon on the right wall with a lamp
    b += glow(1150, 330, 520, "#ffc873", .35)
    b += rect(1030, 150, 240, 380, GOLD, 8) + rect(1046, 166, 208, 348, "#3a2a1c", 6)
    b += circ(1150, 290, 62, "#c8a070") + path("M1090 300 C1100 260 1200 260 1210 300 C1220 400 1080 400 1090 300 Z", "#2a1a14", "", 0, op(.5))
    b += circ(1150, 290, 62, "none", f'stroke="{GOLD}" stroke-width="4"') + path("M1100 420 C1120 360 1180 360 1200 420 L1210 510 L1090 510 Z", "#8a3a34")
    b += glow(1150, 290, 130, "#ffe0a0", .45)
    b += line(1150, 60, 1150, 130, "#2a1a14", 3) + glow(1150, 160, 120, "#ffc873", .6) + path("M1124 130 L1176 130 L1166 156 L1134 156 Z", "#c8603c") + circ(1150, 145, 8, "#ffe9a0")
    # window on the left, pale daylight at the open door
    b += rect(150, 120, 190, 340, "#2a1a14", 6) + vgrad(166, 136, 158, 308, "#8a96a2", "#b8c0c4") + line(245, 136, 245, 444, "#2a1a14", 8) + line(166, 260, 324, 260, "#2a1a14", 8)
    b += rect(420, 480, 8, 220, "#2a1a14")
    b += raisky(430, 880, 1.25, flip=1)
    b += vera(880, 850, 1.7, flip=1, arm=[(20, 70), (50, 54)])
    b += rect(980, 640, 40, 12, "#e8d8b0") + "".join(candle(x, 700, .7) for x in (1020,))
    return b


# ------------------------------------------------------------------ 2. the empty arbour at night
def arbour_night():
    b = vgrad(0, 0, W, 560, "#0e1226", "#1c2440", "#3a3a56") + starry(21, 90, 380)
    b += glow(1240, 150, 260, "#dfe6ff", .35) + circ(1240, 150, 54, "#f2f0dc")
    b += vgrad(0, 540, W, 360, "#2a3a4a", "#10161e")
    b += ripples(4, 570, 720, 36, "#cfd8f0", .4) + path("M0 600 L1600 600", "none", "#cfd8f0", 2, op(.15))
    b += glow(1240, 640, 200, "#dfe6ff", .18)
    b += hill(600, "#162028", 2, 22)
    # cliff edge ground
    b += path("M0 640 C300 620 700 700 1100 690 C1300 685 1500 640 1600 640 L1600 900 L0 900 Z", "#10181c")
    b += tufts(3, 700, 880, 30, "#1c2c26")
    for i, x in enumerate((60, 250, 1420, 1540)):
        b += tree(x, 760, 520, trunk="#0c0a0c", leaf=("#142018", "#1a2c22", "#101a14"), seed=40 + i)
    b += glow(800, 520, 360, "#ffc873", .38)
    b += arbour(800, 800, 2.0, "#3a2c22", "#241a14")
    b += bench(560, 840, 1.1, "#3a2c22") + shawl(540, 760, 1.1)
    b += glow(840, 600, 140, "#ffd88a", .55) + rect(836, 596, 8, 70, "#6a5a30") + path("M810 600 L870 600 L858 560 L822 560 Z", "#c8603c") + circ(840, 580, 9, "#fff0b0")
    b += mist(6, 640, 820, 6, "#c8d4e8", .2)
    return b


# ------------------------------------------------------------------ 3. the orangery and the dropped bouquet
def orangery():
    b = vgrad(0, 0, W, 600, "#c8d6c8", "#e8eedd") + "".join(rect(x, 0, 10, 600, "#3a4a3c") for x in range(0, W, 160)) + rect(0, 140, W, 10, "#3a4a3c") + rect(0, 380, W, 10, "#3a4a3c")
    b += glow(800, 120, 700, "#fff4d0", .5)
    for i, x in enumerate((180, 480, 1130, 1430)):
        b += rect(x - 70, 420, 140, 130, "#7a4a2c", 8) + rect(x - 76, 410, 152, 18, "#5a3320", 5) + tree(x, 440, 330, trunk="#3a2a1e", leaf=("#3a6a3a", "#4a7c40", "#2e5a30"), seed=50 + i)
        r = R(60 + i)
        for _ in range(8):
            b += circ(x + r.uniform(-90, 90), 300 + r.uniform(-60, 40), 9, "#f4f0e8") + circ(x + r.uniform(-90, 90), 300 + r.uniform(-40, 60), 7, "#f0b050")
    b += vgrad(0, 560, W, 340, "#b8a888", "#6a5a46")
    for i in range(1, 8):
        b += line(800 + (-800 + i * 200 - 800) * .0, 560, i * 230 - 120, 900, "#00000030", 3)
    b += "".join(line(0, 560 + k * 56, W, 560 + k * 56, "#00000030", 3) for k in range(1, 7))
    # the bouquet lying on the floor, big, in the foreground
    cx, cy = 820, 760
    b += ell(cx, cy + 40, 300, 46, "#00000040")
    b += path(f"M{cx-120} {cy+30} L{cx+190} {cy-10} L{cx+196} {cy+14} L{cx-120} {cy+50} Z", "#e8e2d0") + path(f"M{cx+90} {cy} L{cx+250} {cy-20}", "none", "#f4f0e8", 10)
    r = R(77)
    for k in range(34):
        x, y = cx - 150 + r.uniform(-150, 200), cy + r.uniform(-90, 50)
        b += circ(x, y, r.uniform(16, 26), r.choice(["#f8f4ea", "#efe9da", "#ffffff"])) + circ(x, y, 5, "#e8c870")
    for k in range(7):
        x, y = cx - 150 + r.uniform(-180, 240), cy + r.uniform(-60, 60)
        b += ell(x, y, 22, 9, "#4a7c40", f'transform="rotate({r.uniform(-30, 30):.0f} {x:.0f} {y:.0f})"')
    b += path(f"M{cx-140} {cy-30} C{cx-120} {cy-70} {cx-60} {cy-80} {cx-20} {cy-50}", "none", "#e8d890", 5, op(.7))
    # the open door and daylight
    b += glow(1560, 520, 260, "#fff4d0", .5)
    return b


# ------------------------------------------------------------------ 4. Part 5 opener: the village church
def church_morning():
    b = vgrad(0, 0, W, 600, "#7ab0d8", "#cfe4ee", "#f4ecd0")
    b += glow(300, 160, 380, "#fff0b8", .5) + circ(300, 160, 50, "#fff6d0")
    b += ell(900, 90, 160, 28, "#fff", op(.7)) + ell(1180, 130, 120, 22, "#fff", op(.6)) + ell(560, 60, 90, 18, "#fff", op(.5))
    b += hill(520, "#8aa86a", 3, 26) + hill(600, "#6e9a58", 5, 22)
    b += path("M0 880 C400 700 900 640 1300 640 C1500 640 1560 640 1600 640 L1600 900 L0 900 Z", "#7aa254")
    b += path("M560 900 C700 760 900 690 1020 650 C1040 690 920 760 820 900 Z", "#c8b48a")
    # church: white walls, green dome, bell tower
    cx = 1060
    b += rect(cx - 150, 420, 300, 230, "#f0e8d4") + path(f"M{cx-170} 424 L{cx} 340 L{cx+170} 424 Z", "#6a8a5a")
    b += rect(cx - 50, 200, 100, 224, "#f0e8d4") + path(f"M{cx-66} 206 C{cx-66} 120 {cx+66} 120 {cx+66} 206 Z", "#4a8a5e") + rect(cx - 6, 70, 12, 62, GOLD) + rect(cx - 22, 88, 44, 10, GOLD)
    b += rect(cx - 30, 230, 60, 70, "#2a1a14") + path(f"M{cx-30} 300 C{cx-30} 220 {cx+30} 220 {cx+30} 300 Z", "#3a2a22") + circ(cx, 262, 8, GOLD, op(.0))
    b += "".join(path(f"M{x-16} 600 L{x-16} 520 C{x-16} 490 {x+16} 490 {x+16} 520 L{x+16} 600 Z", "#6a7a8a") for x in (cx - 100, cx + 100))
    b += rect(cx - 36, 540, 72, 110, "#5a3a28") + path(f"M{cx-36} 540 C{cx-36} 500 {cx+36} 500 {cx+36} 540 Z", "#5a3a28")
    b += rect(cx - 150, 636, 300, 14, "#c8bda0")
    # trees and a fence
    for i, x in enumerate((760, 1300, 1480, 1560)):
        b += tree(x, 690, 380, trunk="#e0dccc" if i < 2 else "#3a2a1e", leaf=("#5a8a40", "#6e9a4a", "#4a7a38"), seed=70 + i)
    b += "".join(rect(x, 680, 8, 60, "#6a5a40") for x in range(1180, 1500, 40)) + rect(1180, 695, 320, 8, "#6a5a40") + rect(1180, 716, 320, 8, "#6a5a40")
    b += tufts(2, 740, 880, 24, "#5a8a40")
    # people going to church (small)
    for x, y, sc, fl, col in ((760, 830, .62, 1, "#b84a4a"), (840, 790, .55, 1, "#e8e0d0"), (930, 745, .46, 1, "#3a6a8a"), (700, 880, .7, 1, "#6a4a7a")):
        b += woman(x, y, sc, fl, dress=col, hair="#6a4a30", style="scarf")
    b += peasant(980, 730, .46, 1) + peasant(880, 770, .5, 1) + man(1000, 700, .4, 1, coat="#6a5a4a")
    b += carriage_dot()
    return b

def carriage_dot():
    return rect(560, 720, 80, 30, "#3a2a22", 4) + circ(580, 754, 14, "#1c1410") + circ(624, 754, 14, "#1c1410") + horse(520, 758, .28, 1)


# ------------------------------------------------------------------ 5. Tushin at the tea table
def tushin_tea():
    b = wall("#b89e74", "#a88e66", "#6a4a30", 640)
    b += window(1180, 160, 280, 340, ("#9ac0e0", "#dce8ec"), rain=False, curtain="#7a3a3a")
    b += frame(140, 150, 180, 230, "#6a7a60") + frame(380, 180, 110, 150, "#7a6a58")
    b += rug(800, 790, 560, "#7a3a34")
    b += tatiana(560, 800, 1.5, flip=1, arm=[(30, 40), (70, 30)])
    b += tushin(1010, 800, 1.55, flip=-1, sit=True, seat="#5a3a28", arm=[(26, 54), (60, 70)])
    b += marfinka(390, 800, 1.4, flip=1) + vikentev(210, 810, 1.4, flip=1)
    b += raisky(1330, 800, 1.45, flip=-1)
    b += table(800, 640, 520, 190, "#f0ead8")
    b += samovar(880, 640, 1.2) + cup(720, 636, 1.3) + cup(960, 640, 1.3) + plate(790, 646, "#c89048", .8)
    b += glow(800, 400, 500, "#ffe8b0", .22)
    return b


# ------------------------------------------------------------------ 6. at the cliff: Vera and Tushin
def cliff_dusk():
    b = vgrad(0, 0, W, 560, "#4a4a72", "#a8708a", "#f0b078")
    b += glow(1200, 520, 420, "#ffd090", .5) + circ(1200, 520, 46, "#ffe6b0")
    b += ell(500, 170, 220, 26, "#5a5a82", op(.7)) + ell(900, 240, 260, 22, "#c0809a", op(.6))
    b += vgrad(0, 540, W, 360, "#8a6a7a", "#2a2a3e")
    b += ripples(8, 560, 700, 30, "#ffe0b0", .5)
    b += hill(560, "#3a3a52", 7, 18)
    b += path("M0 700 C200 680 500 740 800 720 C1100 700 1400 660 1600 680 L1600 900 L0 900 Z", "#2a3a2c")
    b += tufts(5, 740, 880, 30, "#3a5030")
    for i, x in enumerate((90, 330, 1450)):
        b += tree(x, 760, 500, trunk="#1a1210", leaf=("#24382a", "#2e4634", "#1c2c22"), seed=90 + i)
    # the edge: a darker crack in the ground
    b += path("M1020 740 C1100 760 1200 780 1340 800 L1400 900 L1000 900 Z", "#10101a")
    b += bench(560, 800, 1.2, "#4a3a2c")
    b += vera(960, 800, 1.45, flip=1, arm=[(8, 70), (6, 100)], arm2=[(6, 70), (10, 110)])
    b += tushin(740, 800, 1.5, flip=1, arm=[(14, 70), (20, 110)])
    b += mist(3, 700, 860, 5, "#f0d0c0", .15)
    return b


# ------------------------------------------------------------------ 7. the grandmother at dawn
def grandmother_dawn():
    b = vgrad(0, 0, W, 560, "#7a7e96", "#c8a8a8", "#f4d8b0")
    b += glow(500, 540, 460, "#fff0c0", .5)
    b += vgrad(0, 500, W, 180, "#b8b0b8", "#8a8a9c") + ripples(11, 520, 660, 24, "#fff", .45)
    b += hill(560, "#6a7a7a", 2, 16) + path("M0 650 C400 640 900 690 1300 670 C1450 664 1550 660 1600 664 L1600 900 L0 900 Z", "#4a5c4a")
    b += tufts(4, 700, 880, 34, "#5a7050")
    for i, x in enumerate((100, 300, 1350, 1520)):
        b += tree(x, 720, 560, trunk="#2a2018", leaf=("#3a5a3a", "#4a6a42", "#2e4a30"), seed=100 + i)
    b += arbour(1080, 740, 1.2, "#5a4a3a", "#3a2e24")
    b += path("M300 900 C520 800 700 760 960 740", "none", "#8a7a5a", 90, op(.7))
    b += mist(2, 640, 820, 8, "#fff", .3)
    b += tatiana(780, 790, 1.7, flip=1, dress="#3a2e3c", arm=[(10, 70), (14, 100)], arm2=[(10, 70), (14, 100)])
    b += g(raisky(0, 0, 1, 1), 360, 700, .55)   # far behind the bushes
    b += "".join(ell(x, 700 + (x % 13), 70, 46, "#2e4a30") for x in (240, 300, 350))
    return b


# ------------------------------------------------------------------ 8. the bedside
def bedside():
    b = rect(0, 0, W, 640, "#4a3a3c") + "".join(rect(x, 0, 14, 640, "#3e2f32", 0, op(.6)) for x in range(30, W, 96))
    b += vgrad(0, 640, W, 260, "#3a281e", "#140c0a") + rug(900, 800, 560, "#4a2428")
    b += rect(1180, 130, 230, 340, "#2a1a14", 6) + vgrad(1194, 144, 202, 312, "#1c2438", "#3a4466") + line(1295, 144, 1295, 456, "#2a1a14", 8) + line(1194, 300, 1396, 300, "#2a1a14", 8)
    b += circ(1340, 220, 24, "#e8e8d8") + glow(1340, 220, 160, "#dfe6ff", .25)
    # bed (a side view), the bedclothes, the dark hair on the pillow
    b += rect(780, 540, 640, 40, "#2a1a14", 6) + rect(780, 580, 18, 100, "#2a1a14") + rect(1402, 580, 18, 100, "#2a1a14") + rect(1380, 400, 40, 200, "#2a1a14", 6)
    b += path("M800 560 C800 500 860 480 1000 484 C1200 490 1330 480 1388 520 L1388 560 Z", "#d8d0c0") + rect(800, 540, 590, 36, "#a85a4a", 6)
    b += ell(1310, 500, 80, 34, "#efe9dc") + path("M1250 500 C1240 470 1330 456 1350 490 C1370 520 1290 526 1250 500 Z", "#2a1c18") + circ(1300, 494, 24, "#d8b496")
    b += path("M1240 506 C1200 520 1180 560 1200 590", "none", "#2a1c18", 14)
    b += candle(1040, 540, 1.1) + rect(980, 560, 120, 12, "#5a4630") + rect(990, 570, 100, 108, "#4a3626") + glow(1040, 470, 420, "#ffc873", .3)
    # grandmother in an armchair at the bedside
    b += tatiana(640, 840, 1.7, flip=1, sit=True, seat="#5a3a34", dress="#3a2e3c", arm=[(40, 74), (86, 60)], arm2=[(30, 76), (80, 54)])
    b += rect(710, 700, 80, 14, "#d8d0c0")
    return b


ITEMS = [
    dict(name="s07_chapel", fn=chapel, part="4.X", para=8, alt="Inside the small garden chapel, Vera stands before the icon of Christ in lamp light while Raisky waits by the door.",
         fig={"caption": "Vera in the chapel", "caption_ru": "Вера в часовне"}, art_part=False),
    dict(name="s07_arbour_night", fn=arbour_night, part="4.XII", para=7, alt="The old ruined arbour above the Volga on a moonlit night: a lit lantern, a bench and a dark shawl, nobody in sight.",
         fig={"caption": "The arbour at night", "caption_ru": "Беседка ночью"}, art_part=False),
    dict(name="s07_orangery", fn=orangery, part="4.XIV", para=73, alt="In the sunny orangery, among tubs of orange trees, a bouquet of white orange blossoms lies dropped on the floor.",
         fig={"caption": "The dropped bouquet", "caption_ru": "Брошенный букет"}, art_part=False),
    dict(name="s07_church_morning", fn=church_morning, part="5.I", para=1, alt="A bright morning at the village church of Malinovka: white walls, a green dome, villagers walking up the path.",
         fig=None, art_part=True),
    dict(name="s07_tushin_tea", fn=tushin_tea, part="5.IV", para=37, alt="Tushin sits at the tea table with the grandmother, Marfinka, Vikentev and Raisky, asking after Vera.",
         fig={"caption": "Tushin at the tea table", "caption_ru": "Тушин за чайным столом"}, art_part=False),
    dict(name="s07_cliff_dusk", fn=cliff_dusk, part="5.V", para=61, alt="At dusk Vera and Tushin stand on the garden path above the Precipice, looking out over the Volga.",
         fig={"caption": "Vera and Tushin at dusk", "caption_ru": "Вера и Тушин в сумерках"}, art_part=False),
    dict(name="s07_grandmother_dawn", fn=grandmother_dawn, part="5.VII", para=43, alt="At dawn the grandmother stands alone in the misty garden near the arbour, while Raisky watches from afar among the bushes.",
         fig={"caption": "The grandmother at dawn", "caption_ru": "Бабушка на рассвете"}, art_part=False),
    dict(name="s07_bedside", fn=bedside, part="5.VIII", para=19, alt="By candlelight the grandmother sits at the bedside of the feverish Vera through the night.",
         fig={"caption": "The grandmother at Vera's bedside", "caption_ru": "Бабушка у постели Веры"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True); meta = []
    for it in ITEMS:
        artlib._ids[0] = 0; open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_s07.json", "w"), ensure_ascii=False, indent=1)

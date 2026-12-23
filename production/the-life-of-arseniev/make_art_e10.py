#!/usr/bin/env python3
"""Episode 10 of The Life of Arseniev: parts 4.XIII - 4.XXII (Kharkov circle, Ganski's music, the Crimea, Orel editorial, the funeral in the south). Five PDF key illustrations."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

def sky(*cols): return vgrad(0, 0, W, H, *cols)
def smoke(seed, x0, x1, y0, y1, n, o=.12):
    r = R(seed); b = ""
    for _ in range(n):
        b += ell(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(60, 160), r.uniform(18, 40), "#d8d0c0", op(o))
    return b
def bottle(x, y, s=1.0, col="#3a5a34"):
    return g(rect(-12, -70, 24, 70, col, 6) + rect(-5, -96, 10, 30, col, 3) + rect(-8, -50, 16, 20, "#e8dcc0"), x, y, s)
def cypress(x, base, h, col="#2c3e2c"):
    return path(f"M{x-h*.07:.0f} {base} C{x-h*.16:.0f} {base-h*.4:.0f} {x-h*.05:.0f} {base-h*.8:.0f} {x} {base-h:.0f} C{x+h*.05:.0f} {base-h*.8:.0f} {x+h*.16:.0f} {base-h*.4:.0f} {x+h*.07:.0f} {base} Z", col)
def palm(x, base, h, col="#2e4a34"):
    b = path(f"M{x-8} {base} Q{x+10} {base-h*.5:.0f} {x} {base-h}", "none", "#4a3a2a", 14)
    for a in (-160, -125, -90, -55, -20, 15, 195):
        r = math.radians(a)
        b += path(f"M{x} {base-h} q{math.cos(r)*70:.0f} {math.sin(r)*70-20:.0f} {math.cos(r)*130:.0f} {math.sin(r)*120+30:.0f}", "none", col, 9)
    return b
def kharkov_fighter(x, y, s=1.0, flip=1, **k):   # the old fighter: huge, shaggy, thick beard, a rumpled grey jacket
    k.setdefault("coat", "#5a5448")
    return man(x, y, s, flip, hair="#6a6458", style="long", beard=("#6a6458", 80), wide=1.25, tall=1.0, **k)

# ---------------------------------------------------------------- 1. the evening at the Bogdanovs
def student_party():
    b = wall("#7a6448", "#6a5438", "#3a2618", 650)
    b += rect(60, 120, 260, 380, "#2a1a16", 4) + vgrad(76, 136, 228, 348, "#1c2438", "#2c3a54") + line(190, 136, 190, 484, "#2a1a14", 8) + rect(40, 100, 300, 18, GOLD, 6)
    b += frame(1250, 120, 220, 160, "#5a4a3a") + frame(1010, 160, 150, 110, "#5a5a48")
    b += rug(800, 800, 640, "#5a2c2c")
    # table with samovar, glasses and empty bottles
    b += table(800, 560, 560, 170, "#d8cfb8") + samovar(790, 548, 1.05) + cup(660, 556, .8) + cup(930, 556, .8) + plate(1010, 556, "#b8602c", .7)
    b += bottle(580, 560, .9) + bottle(1060, 560, .9, "#5a4a2a")
    for xx, yy in ((200, 720), (1450, 740), (260, 780)): b += bottle(xx, yy, 1.1, "#3a5a34")
    # the old fighter, bearded, in the middle, speaking
    b += kharkov_fighter(520, 780, 1.85, 1, sit=True, seat="#4a3426", arm=[(40, 30), (84, -4)])
    # Bogdanova on the divan with a thin cigarette
    b += rect(1100, 560, 420, 150, "#5a3a3a", 14) + rect(1100, 480, 420, 100, "#6a4646", 14)
    b += woman(1320, 770, 1.8, -1, dress="#8a4a6a", hair="#8a6a4a", style="bun", sit=True, arm=[(30, 40), (70, 20)])
    b += line(1250, 640, 1214, 624, "#f4efe2", 4)
    # singing students at the back
    b += nikolai(960, 700, 1.15, -1, arm=[(26, 20), (50, -30)]) + georgy(1030, 700, 1.15, -1) + man(180, 720, 1.25, 1, coat="#5a4a5a", beard=("#4a3426", 56), arm=[(30, 20), (56, -40)])
    # Alexei at the edge, uneasy, lips pressed
    b += alexei_youth(1500, 840, 1.9, -1, sit=True, seat="#4a3426", arm=[(34, 54), (60, 60)])
    # Brailovskaya in the corner, watching
    b += woman(130, 840, 1.6, 1, dress="#4a5a6a", hair="#2a2020", style="long", sit=True, seat="#4a3426")
    b += lamp(1380, 470, .8, "#c8603c") + glow(790, 420, 460, "#ffc873", .28)
    b += smoke(7, 100, 1500, 120, 420, 16, .16)
    return b

# ---------------------------------------------------------------- 2. Ganski plays
def ganski_piano():
    b = wall("#4a3a42", "#3e2e36", "#2a1a18", 660)
    b += window(1180, 130, 260, 340, ("#161c34", "#2a3050"), rain=False, seed=9, curtain="#3a2230", garden=False)
    for xx, yy in ((1230, 190), (1330, 160), (1390, 250), (1260, 300)): b += circ(xx, yy, 3, "#f4efe2", op(.8))
    b += rug(760, 800, 600, "#4a2a34")
    b += piano(560, 690, 1.9)
    b += gentleman(240, 770, 1.65, 1, sit=True, seat="#2a1a14", coat="#2c3a46", arm=[(30, 20), (80, -14)])
    b += rect(650, 462, 190, 10, "#8a6a30", 3) + candle(700, 460, 1.1) + candle(790, 462, .9)
    b += glow(620, 500, 420, "#ffc873", .35)
    # sheet of music
    b += rect(580, 300, 70, 52, "#f4efe2", 2) + "".join(line(588, 312 + i * 9, 642, 312 + i * 9, "#6a5a52", 2) for i in range(4))
    # listeners: Alexei and his brother in the shadow
    b += alexei_youth(1000, 800, 1.8, -1, sit=True, seat="#3a2a22", arm=[(30, 50), (50, 56)]) + nikolai(1160, 780, 1.5, -1, sit=True, seat="#3a2a22", arm=[(24, 50), (44, 54)])
    # a little notes floating upward
    for i, (xx, yy) in enumerate(((200, 330), (300, 270), (150, 230), (270, 190))):
        b += ell(xx, yy, 13, 9, "#f0cc80", op(.8)) + line(xx + 11, yy, xx + 11, yy - 44, "#f0cc80", 4, op(.8))
    b += rect(0, 0, W, H, "#10080a", 0, op(.22))
    return b

# ---------------------------------------------------------------- 3. the road beyond Balaklava
def crimea_road():
    b = sky("#a8c0d0", "#d8dcd0", "#f0e4c4")
    b += glow(1250, 190, 280, "#fff0c0", .8)
    # the sea far below, a strip of blue
    b += rect(0, 400, W, 160, "#5a8ab0") + rect(0, 400, W, 14, "#9ac0d8", 0, op(.8))
    b += "".join(line(120 + i * 150, 440 + (i % 4) * 26, 200 + i * 150, 440 + (i % 4) * 26, "#d8eaf4", 3, op(.7)) for i in range(10))
    b += hill(540, "#a89a82", 32, 30)
    b += path("M-100 900 L-100 580 C200 520 420 580 640 550 C900 500 1100 450 1400 480 L1700 470 L1700 900 Z", "#9a8a6c")
    b += path("M-100 900 L-100 700 C300 640 600 700 900 640 C1200 580 1400 620 1700 580 L1700 900 Z", "#7a6a50")
    # the white highway winding upward
    b += path("M-60 880 C260 840 620 800 700 760 C800 710 520 690 700 650 C900 610 1200 590 1500 520 L1520 530 C1220 620 980 650 820 690 C700 720 900 770 780 810 C640 860 300 920 -60 930 Z", "#efe9dc")
    b += path("M-60 880 C260 840 620 800 700 760 C800 710 520 690 700 650", "none", "#d8d0bc", 5)
    b += tufts(41, 700, 880, 40, "#6a6a40") + tufts(42, 560, 680, 24, "#7a7a4a")
    # stones and a few bare shrubs
    r = R(5)
    for _ in range(18): b += ell(r.uniform(0, W), r.uniform(600, 880), r.uniform(10, 26), r.uniform(6, 12), r.choice(("#8a7a62", "#6a5a48", "#aa9a80")))
    b += cypress(1380, 600, 210) + cypress(1440, 590, 160)
    # the lone walker with a bundle
    b += alexei_youth(700, 712, .5, 1, arm=[(18, 54), (46, 80)]) + line(712, 628, 742, 620, "#6a5a3a", 4) + ell(748, 620, 16, 12, "#8a6a3a")
    b += rect(0, 0, W, H, "#3a2a14", 0, op(.06))
    return b

# ---------------------------------------------------------------- 4. the Orel editorial office, early morning
def orel_editorial():
    b = sky("#a8c4d8", "#e8e0c0", "#f4e8c8")
    b += glow(300, 200, 320, "#fff0b8", .6)
    b += rect(0, 560, W, 340, "#7a9448") + tufts(52, 600, 880, 90, "#5a7a34")
    # tall lush trees of the garden
    for xx, hh, sd in ((120, 520, 1), (260, 440, 2), (1400, 560, 3), (1530, 460, 4), (1180, 400, 5)):
        b += tree(xx, 640 + (sd % 3) * 30, hh, "#3a2a1c", ("#4a7a34", "#5a8a3a", "#3a6a2c"), sd)
    # the long grey house with open windows and the roar of the printing press
    b += rect(440, 330, 700, 280, "#8a8a86") + path("M410 332 L500 250 L1080 250 L1170 332 Z", "#5a4a40") + rect(440, 600, 700, 14, "#6a6a66")
    for i in range(6):
        xx = 480 + i * 108
        b += rect(xx, 400, 60, 100, "#2a2a30") + line(xx + 30, 400, xx + 30, 500, "#8a8a86", 5) + rect(xx - 6, 500, 72, 8, "#c8c4b8")
    b += rect(560, 530, 70, 84, "#4a3024") + rect(570, 540, 50, 74, "#2a1a14")
    # a vibrating dark patch of sound near the end window, shown as little lines
    for i in range(5): b += path(f"M{1010+i*16} {440-i*6} q8 -14 0 -28", "none", "#2a2a30", 3, op(.5))
    b += rect(940, 400, 60, 100, "#ffc873", 0, op(.6))
    # a grassy fence and the street
    b += rect(250, 610, 900, 12, "#9a8a6a") + "".join(rect(260 + i * 60, 560, 12, 60, "#9a8a6a") for i in range(15))
    b += path("M0 780 C500 740 1000 750 1600 720 L1600 900 L0 900 Z", "#c8b890") + tufts(53, 780, 880, 30, "#7a9448")
    # Alexei at the gate, the ragged boy with the cropped head runs toward him
    b += alexei_youth(1300, 840, 1.05, -1, arm=[(18, 54), (46, 80)]) + g(rect(-12, -34, 36, 40, "#8a6a3a", 4), 1340, 830, 1)
    b += child(1120, 850, 1.1, 1, col="#6a6a58", hair="#6a6a70", arm=[(20, 30), (40, 10)])
    b += rect(0, 0, W, H, "#fff0b0", 0, op(.05))
    return b

# ---------------------------------------------------------------- 5. the farewell in the salon
def funeral_salon():
    b = rect(0, 0, W, H, "#2a1e24")
    b += rect(0, 0, W, 640, "#5a4048") + "".join(rect(x, 0, 14, 640, "#4a3038", 0, op(.5)) for x in range(30, W, 110))
    b += vgrad(0, 640, W, 260, "#3a2820", "#150c0c")
    # tall windows with lowered blinds glowing red from the low sun
    for xx in (120, 1240):
        b += rect(xx, 80, 240, 500, "#2a1a14", 4) + vgrad(xx + 14, 94, 212, 472, "#c8482c", "#e87a3c", "#b83a28") + glow(xx + 120, 330, 320, "#ff7a3c", .45)
        b += "".join(line(xx + 14, 94 + i * 24, xx + 226, 94 + i * 24, "#8a2a1c", 2, op(.5)) for i in range(20))
    # pale pearly chandelier
    b += line(800, 0, 800, 120, "#8a7a6a", 4) + ell(800, 150, 120, 28, "#e8e4d8") + "".join(circ(710 + i * 36, 170 + (i % 2) * 14, 10, "#f4f0e4") for i in range(6)) + glow(800, 180, 300, "#fff4d8", .35)
    # coffin on its bier (scaled group)
    c = ""
    c += rect(520, 590, 560, 140, "#1a1214", 6) + path("M540 590 L1060 590 L1100 520 L500 520 Z", "#c8a050") + path("M520 590 L1080 590 L1100 520 L500 520 Z", "#b88a3c")
    c += path("M500 520 L1100 520 L1080 470 L520 470 Z", "#d4b468")
    c += path("M620 480 L980 480 L1010 560 L590 560 Z", "#f4f0ea") + path("M590 560 L1010 560 L1018 590 L582 590 Z", "#3a5aa0") + path("M582 590 L1018 590 L1026 620 L574 620 Z", "#b83a3a")
    b += g(c, 160, 130, .8)
    # tall church candlesticks with thin flames
    for xx in (500, 1100):
        b += rect(xx - 7, 360, 14, 330, "#8a6a30") + ell(xx, 690, 40, 10, "#6a4a20") + rect(xx - 18, 340, 36, 30, "#b58a42", 4)
        b += rect(xx - 6, 270, 12, 74, "#f4efe2") + path(f"M{xx} 226 C{xx+14} 250 {xx+8} 262 {xx} 268 C{xx-8} 262 {xx-12} 250 {xx} 226 Z", "#ffd04a") + glow(xx, 250, 150, "#ffd27a", .5)
    for xx in (240, 1360):
        b += rect(xx - 6, 420, 12, 270, "#8a6a30") + ell(xx, 690, 34, 9, "#6a4a20") + rect(xx - 5, 360, 10, 62, "#f4efe2") + path(f"M{xx} 322 C{xx+11} 342 {xx+7} 354 {xx} 358 C{xx-7} 354 {xx-9} 342 {xx} 322 Z", "#ffd04a") + glow(xx, 340, 110, "#ffd27a", .45)
    # a pomegranate-red wreath and flowers on the floor
    b += ell(800, 760, 140, 16, "#6a2a2a") + "".join(circ(710 + i * 30, 756 + (i % 2) * 6, 10, "#a02c34") for i in range(6))
    # mourners from behind, a silent dark crowd, the priest at the head, and Alexei at the doorway
    b += priest(330, 780, 1.45, 1, arm=[(30, 60), (50, 40)])
    cols = ("#16141a", "#1c1c24", "#241c20", "#14181c")
    for i, xx in enumerate((420, 1130, 1230, 1330)):
        b += man(xx, 850 + (i % 2) * 20, 1.5 + (i % 2) * .1, 1 if xx < 800 else -1, coat=cols[i % 4], trousers="#0e0e12", style="short", hair="#2a2428", arm=[(8, 60), (10, 100)])
    b += woman(230, 880, 1.5, 1, dress="#16141a", hair="#2a2020", style="scarf") + woman(1010, 890, 1.4, -1, dress="#1c1c24", hair="#2a2020", style="scarf")
    b += alexei_man(1420, 890, 1.9, -1, coat="#16161c", arm=[(10, 70), (16, 110)])
    b += rect(0, 0, W, H, "#10060a", 0, op(.2))
    return b

ITEMS = [
 dict(name="e10_student_evening", fn=student_party, part="4.XIII", para=1,
      alt="In a smoky small flat students and an old bearded revolutionary sing round a samovar and empty bottles while a young Alexei sits uneasily at the edge.",
      focus=[[0.5, 0.58], [0.34, 0.75], [0.88, 0.82]], fx="flicker", fig={"caption": "The student evening in Kharkov", "caption_ru": "Харьковская студенческая вечеринка"}, art_part=False),
 dict(name="e10_ganski_piano", fn=ganski_piano, part="4.XIV", para=4,
      alt="By candlelight Ganski plays the piano in a dim room while Alexei and his brother listen in the shadow under a starry window.",
      focus=[[0.5, 0.6], [0.36, 0.46], [0.7, 0.88]], fx="flicker", fig={"caption": "Ganski plays by candlelight", "caption_ru": "Ганский играет при свечах"}, art_part=False),
 dict(name="e10_crimea_road", fn=crimea_road, part="4.XV", para=14,
      alt="A lone young traveller with a bundle walks the white highway winding up bare Crimean mountains above the blue sea.",
      focus=[[0.5, 0.58], [0.42, 0.78], [0.78, 0.55]], fx=None, fig={"caption": "On foot above the sea", "caption_ru": "Пешком над морем"}, art_part=False),
 dict(name="e10_orel_editorial", fn=orel_editorial, part="4.XVII", para=8,
      alt="On a hot morning in Orel Alexei arrives at the long grey house in an overgrown garden where a ragged boy runs to lead him to the editorial office.",
      focus=[[0.5, 0.5], [0.78, 0.9], [0.6, 0.5]], fx=None, fig={"caption": "The editorial office in the garden", "caption_ru": "Редакция в саду"}, art_part=False),
 dict(name="e10_funeral_salon", fn=funeral_salon, part="4.XXI", para=10,
      alt="In a dim southern salon lit red by lowered blinds and tall candles, mourners stand in silence around a long coffin covered by a tricolour flag.",
      focus=[[0.5, 0.6], [0.5, 0.2], [0.3, 0.55]], fx="flicker", fig={"caption": "The farewell in the salon", "caption_ru": "Прощание в гостиной"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it["fn"]()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_e10.json", "w"), ensure_ascii=False, indent=1)
    print(len(meta), "pictures")
